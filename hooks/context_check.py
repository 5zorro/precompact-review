#!/usr/bin/env python3
# Optional context hook for Claude Code (part of precompact-review).
#
# Register it in ~/.claude/settings.json on UserPromptSubmit (start of every turn);
# in the Claude desktop app, also on PostToolUse with matcher mcp__ccd_turn__wrap_up
# (end of turns that wrap up). See context-check.md.
# Hands Claude "Context tokens: N", the session's current context size, read from
# the last real main-thread assistant reply's usage in the transcript. Before any
# reply exists (a new session, or the first message after a compaction) it says
# "unknown" instead, so a missing line always means the hook failed. On
# UserPromptSubmit it also adds a note when the user's message mentions compacting.
# What Claude does with either lives in your CLAUDE.md (see context-check.md); the
# review itself is the precompact-review skill. The threshold is kept there, not
# here, so it has one home. Errors go to stderr and never block the user's message.
import json
import re
import sys

USAGE_KEYS = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
# Matches compact, compacting, compaction... A false alarm such as "soil compaction"
# is accepted on purpose: the note tells Claude to ignore it when compaction is only
# being discussed, and a missed announcement costs more than an ignored note.
MENTIONS_COMPACT = re.compile(r"\bcompact", re.IGNORECASE)
COMPACT_NOTE = (
    "The user's message mentions compacting. If they are announcing an upcoming "
    "compaction, run the precompact-review skill before any other work, even if they "
    "did not name it. If compaction is only being discussed, ignore this note."
)
UNKNOWN = "Context tokens: unknown (no reply yet in this session or since the last compaction)"


def context_tokens(transcript_path):
    """Last real main-thread context size, or None if there is none since the last compaction."""
    last = None
    with open(transcript_path, encoding="utf-8", errors="replace") as f:
        for line in f:
            # Cheap skip; only usage lines and compaction markers matter.
            if '"usage"' not in line and "compact_boundary" not in line:
                continue
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("isSidechain"):
                continue
            if e.get("type") == "system" and e.get("subtype") == "compact_boundary":
                last = None  # usage before a compaction describes the old context
                continue
            if e.get("type") != "assistant":
                continue
            u = (e.get("message") or {}).get("usage")
            if u:
                n = sum(u.get(k) or 0 for k in USAGE_KEYS)
                if n > 0:  # synthetic replies ("<synthetic>" model) report all zeros
                    last = n
    return last


def main():
    data = json.load(sys.stdin)
    event = data.get("hook_event_name", "PostToolUse")
    n = None
    try:
        n = context_tokens(data["transcript_path"])
    except OSError as e:  # no transcript yet on a session's very first message
        print(f"context_check: transcript not readable: {e}", file=sys.stderr)
    parts = [f"Context tokens: {n}" if n is not None else UNKNOWN]
    prompt = data.get("prompt")
    prompt = prompt.lstrip() if isinstance(prompt, str) else ""
    # Slash commands (/compact, /precompact-review) need no reminder.
    if event == "UserPromptSubmit" and not prompt.startswith("/") and MENTIONS_COMPACT.search(prompt):
        parts.append(COMPACT_NOTE)
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": event,
        "additionalContext": "\n".join(parts)}}))


try:
    main()
except Exception as e:  # never block the user's message; leave a trace for diagnosis
    print(f"context_check: {type(e).__name__}: {e}", file=sys.stderr)
    sys.exit(0)
