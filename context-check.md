# Optional: a context check that picks the moment

The review works best at a clean architectural transition (a finished, verified step,
not the middle of a change) once the context is large. This optional hook tells Claude
the context size every turn, so it can suggest that moment instead of compaction
arriving mid-change.

## 1. Register the hook

Copy or link `hooks/context_check.py` to `~/.claude/hooks/`, then add it to
`~/.claude/settings.json` (it needs Python 3 on the PATH; use `python3` or `python` as
your system names it):

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [ { "type": "command", "command": "python3 ~/.claude/hooks/context_check.py", "timeout": 10 } ] }
    ]
  }
}
```

Merge this into your existing `hooks` block rather than replacing it. On Windows,
give the full path in the command, for example
`python "C:/Users/<you>/.claude/hooks/context_check.py"`.

In the Claude desktop app you can also register it on `PostToolUse` with the matcher
`mcp__ccd_turn__wrap_up`, so the number is fresh at the end of each turn as well.

## 2. Add the rule to your global instructions

Add this section to `~/.claude/CLAUDE.md`. The threshold lives here and nowhere else;
250,000 tokens is the value used so far. Pick your own to suit your model's context
window.

```markdown
## Context size check

A hook (`~/.claude/hooks/context_check.py`) adds "Context tokens: N", the session's
current context size, at the start of every turn.

- Under 250,000, or "unknown" (no reply yet in the session or since the last
  compaction): say nothing about it.
- 250,000 or more: once per turn, at the very bottom of the closing message, give the
  context size and, on the last line, what to run next with the command first:
  "**Run next: `/precompact-review`**, as <step> is finished", or "**Nothing to run
  yet:** `/precompact-review` after <the next clean stopping point>" (a finished,
  verified step, not the middle of a change). While a review that was started since the
  last compaction runs, or when it has just been merged, the last line is the one that the
  skill gives instead. Installed as a plugin, the command is
  `/precompact-review:precompact-review`. Suggest only: do
  not compact, start the review, or begin wrap-down steps on your own. In an unattended
  run (no user present), run the review yourself at that stopping point instead, as
  the skill's "Unattended runs" section says.
- If the hook's note says the user's message mentions compacting, follow that note
  (the precompact-review skill).
- If no "Context tokens" line arrives at all at the start of a turn, say once that the
  context hook did not report, so it can be fixed.
```

The hook's compaction note catches messages such as "I'm about to compact", so the
review runs even when you forget to name it.
