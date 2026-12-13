# precompact-review

A review to run just before a long Claude Code session compacts its context. Late in a
long session, an agent reviews from memory of what it meant to write; this skill makes
the review deliberate.

- **Two standing questions:** what gaps were glossed over in the work (security and
  stability, maintainability, performance), and which key details live only in the
  conversation and would be lost at compaction.
- **Two blind reviewers:** the session writes its own findings first; only then does a
  fresh subagent, which never sees that list, review the same changes against the same
  checklist. The two lists are matched, checked against the code, and sorted into real
  defects, undocumented deliberate choices, and false alarms.
- **Durable files:** every key detail goes into the project's files before compaction,
  and a running tally shows over time what each reviewer adds.

Type `/precompact-review:precompact-review` (the plugin's name, then the skill's) when
you are about to compact, or just say so in a message.

## What it sends and stores

- Nothing leaves your machine except through your own Claude session: the review runs
  in that session, plus one fresh subagent it starts there.
- It writes to your project's own files (fixes, open items, handoff notes) and appends
  one row per review to a tally file, `review-tally.md` in your Claude user folder.

The evidence from 14 reviews and other ways to set it up are on the project's own page.

License: AGPL-3.0-or-later. Copyright (C) 2026 5zorro.
