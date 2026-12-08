# Agent conventions

Working rules for anyone changing this repo, human or coding agent.

- The maintainer (5zorro) does all git pushes. Agents may commit locally.
- No Co-Authored-By or other AI attribution lines in commits or PRs.

## What this is

A Claude Code plugin in `plugin/` holding one skill
(`plugin/skills/precompact-review/SKILL.md`), an optional context hook
(`hooks/context_check.py`, set up as in `context-check.md`; the plugin does not register
it), and the evidence behind the skill (`EVIDENCE.md`). The manifest is
`plugin/.claude-plugin/plugin.json`; raise its `version` with every release. The root
`.claude-plugin/marketplace.json` points GitHub installs at `plugin/`.

Only `plugin/` is submitted to the Claude directory, which refuses scripts and styled
SVGs from unverified publishers (source: the portal's validation of 79797d4..db96c52 on
2026-12-08, a blocking issue that begins "The directory accepts scripts, programs, and
other restricted files only from Verified organizations"; the public pre-submission
checklist only says such files are held for a reviewer): keep code, hooks and the icon's SVG
source outside it. `plugin/README.md` is the directory listing's text; when the README's
summary or "what it sends" changes, check it too.

## Rules

1. **One home per rule.** The procedure lives only in `SKILL.md`; the context threshold
   only in the instructions snippet in `context-check.md`. The README summarises and
   links; it never restates them in full.
2. **The checklist is the deliberate exception.** The maintainability list in step 2 of
   `SKILL.md` is meant to be copied into the user's global instructions too, because a
   pointer to it gets skipped at review time. Keep the copy in the skill.
3. **Evidence before changes.** A change to the procedure says what observation
   prompted it, in `EVIDENCE.md` or the commit message. A step changed on reasoning
   alone is marked as untested.
4. **Honest scope.** The evidence is a case study (one user, one model, one week). Don't
   write it up as a general result.
5. **No private material.** Counts and short paraphrases from the private tally are
   fine; its text, private project names, and anything about the maintainer's work or
   identity are not.
