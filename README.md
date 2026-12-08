# precompact-review

This is a skill that increases AI (LLM) precision and effectiveness. When combined with
a target of "find a clean architectural transition after 250k tokens", it can also
increase efficiency during the constant handoffs between sessions.

It is a [Claude Code](https://claude.com/claude-code) skill, run just before a long
session compacts its context. Late in a long session, an agent's attention is thinnest
and it reviews from memory of what it meant to write. This skill makes the review
deliberate:

1. **Two standing questions.** What gaps were glossed over in the code (security and
   stability, maintainability, performance)? And what key details live only in the
   conversation, and would be lost at compaction?
2. **Two blind reviewers.** The author (the session itself) writes its findings first.
   Only then does a fresh subagent, which never sees that list or the conversation,
   review the same changes against the same checklist.
3. **A comparison.** The findings are matched (both, fresh only, author only), checked
   against the code, and sorted into real defects, deliberate choices whose reason was
   never written down, and false alarms. The author also checks the code against the
   decisions the user made in chat, which only it can do.
4. **Durable files.** Every key detail goes into the project's files before compaction,
   so a bare `/compact` loses nothing. Runs still in progress get their predictions
   written before any result exists.
5. **A running tally**, one row per review, so you can see over time what each reviewer
   adds.
6. **Unattended runs.** In scheduled tasks or relays of sessions, where no one is there
   to answer, the session runs the review itself at a clean stopping point, writes its
   decisions as cards to a file instead of asking, and ends instead of compacting, so
   the next session starts fresh from the files. Say in the prompt that the run is
   unattended.

The full procedure is in [`SKILL.md`](skills/precompact-review/SKILL.md).

## What 14 reviews showed

Of 245 real defects, the fresh reviewer alone found 145 and the author alone 50 (plus 4
from the intent check); both found 46. The fresh reviewer tended to find bugs it could
reproduce by running the code. The author tended to find stale records and broken
decisions. Neither would have been enough alone. Details and caveats are in
[`EVIDENCE.md`](EVIDENCE.md).

## Install

As a Claude Code plugin (Claude Code 2.1.275 or later):

```
/plugin install precompact-review --marketplace 5zorro/precompact-review
```

Or clone this repository and link (or copy) the skill's folder,
`skills/precompact-review`, into your Claude Code skills directory:

```bash
git clone https://github.com/5zorro/precompact-review.git
ln -s "$PWD/precompact-review/skills/precompact-review" ~/.claude/skills/precompact-review
```

On Windows, a directory junction works without admin rights:

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\precompact-review" -Target "C:\path\to\precompact-review\skills\precompact-review"
```

Then type `/precompact-review` when you are about to compact, or say so in a message.

**Optional:** to have Claude tell you when the context is large, and suggest the next
clean stopping point for the review, add the context hook in
[`context-check.md`](context-check.md).

## What it sends and stores

- Nothing leaves your machine except through your own Claude session: the review runs
  in that session, plus one fresh subagent it starts there.
- It writes to your project's own files (fixes, open items, handoff notes) and appends
  one row per review to a tally file, by default `~/.claude/review-tally.md`.
- The optional context hook reads the session's transcript on your machine to count
  tokens, and sends nothing.

## Works with

- [slow-thinking](https://github.com/5zorro/slow-thinking): rules that make the agent
  predict before it tests and keep a predictions log. This skill writes the
  predictions for runs still in progress into that log.

## License

Copyright (C) 2026 5zorro

This work is free software: you can redistribute it and/or modify it under the terms
of the GNU Affero General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version
(`AGPL-3.0-or-later`). See [LICENSE](LICENSE).

It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
PURPOSE. See the GNU Affero General Public License for more details.
