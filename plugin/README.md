# precompact-review

A review to run just before a long Claude Code session compacts its context. Late in a
long session, an agent reviews from memory of what it meant to write; this skill makes
the review deliberate.

- **Two standing questions:** what gaps were glossed over in the work (security and
  stability, maintainability, performance), and which key details live only in the
  conversation and would be lost at compaction.
- **Two blind reviewers:** a fork of the session, which knows what was meant, and a
  fresh subagent, which sees only the code, review the same changes against the same
  checklist. Neither sees the other's list before its own is closed. The two lists are
  matched, checked against the code, and sorted into real defects, undocumented
  deliberate choices, and false alarms.
- **In the background:** once the memory check is done you can compact and carry on. The
  reviewers work in a git worktree of their own, and the session merges their fixes at
  its next stopping point. Without git, the review runs in place.
- **Durable files:** every key detail goes into the project's files before compaction,
  and a running tally shows over time what each reviewer adds.

Type `/precompact-review:precompact-review` (the plugin's name, then the skill's) when
you are about to compact, or just say so in a message.

## What it sends and stores

- Nothing leaves your machine except through your own Claude session: the review runs
  in that session and in the subagents it starts there: a fork, which carries the whole
  conversation, and a fresh one. Both count toward your usage.
- It writes to your project's own files (fixes, open items, handoff notes) and appends
  one row per review to a tally file, `review-tally.md` in your Claude user folder.
- In a git repository it commits your work before the review, adds a temporary branch, a
  worktree folder beside the project and two scratch folders, removes them after the
  merge, and keeps one local tag, `last-reviewed`. It copies into them what git ignores
  and the review needs: the entries of private notes that the changed files name, and
  build output. It is told never to copy secrets. If a review doesn't pass, the copies
  stay until you or the session removes them.

The evidence from 14 reviews and other ways to set it up are on the project's own page.

License: AGPL-3.0-or-later. Copyright (C) 2026 5zorro.
