---
name: precompact-review
description: Full review of the work since the last compaction, done before compacting. Answers two standing review questions (code gaps, memory gaps); the author reviews the code first and writes its findings down, then a fresh subagent that never sees them reviews the same code; the findings are matched (both / fresh only / author only), sorted, and tallied across reviews; the author also checks the code against the user's decisions; checks that every key detail is in a durable file; handles runs still in progress; reports coverage item by item. Use when the user types /precompact-review, says they are about to compact, or a context hook reports that their message mentions compacting.
---

# Pre-compaction review

Two standing questions. Answer both, fully. They are the point of this skill:

> Review your work since the last compaction for any gaps glossed over while
> writing the code: security and stability, maintainability, and performance.

> Review your context since the last compaction for any key details that are not
> in a durable file in the repository and would leave memory gaps if they are not
> written down.

This runs late in long sessions, when attention is thinnest. Do not shorten it
because the context is large. Anything you cannot cover is marked "not checked" with
the reason; never skip it silently. Stop building while this runs.

Two reviewers, because each is blind to something different. The **author** (this
session) knows why each choice was made and what the user decided, but shares its own
assumptions and reads what it meant to write. The **fresh subagent** sees only the
code: it catches unclear code, duplication and security or stability gaps, but it
cannot know intent. Both review against the same checklist, **each blind to the
other's findings**, so the two lists can be compared: what both found, what only one
found. Tallied over many reviews, that comparison shows what each reviewer adds.

The order makes the blindness structural rather than a matter of discipline: the
author writes its list **before the subagent exists**, so the author cannot have seen
the subagent's report, and the subagent is never shown the author's list.

## 1. Inventory (main session)

Scope: since the last compaction, or since the session start if there was none.

- Files changed: `git status`, `git diff` and `git log` in git repositories. For
  folders without git, list them from the conversation; no other record exists.
- Decisions the user made, measurements that justified a rule, tests run and not
  run, anything promised and not done, anything temporary (workarounds, debug flags,
  hardcoded values, prints left on).
- **Runs in progress** (tests, research code, probes still running): for each, the
  command, where its output goes, when it should finish, and what it touches.

Every later step works from this list.

## 2. The checklist (both reviewers)

- **Security / stability**: untrusted input handled, secrets not exposed, errors
  handled rather than swallowed, a failure leaves a safe state, resources cleaned
  up, behaviour under real operating conditions.
- **Maintainability**, because tech debt costs at every revisit:
  - separation of concerns: each part does one job, no logic in the wrong layer
  - don't repeat yourself: no copied logic or constants
  - single source of truth: each fact, value or status lives in one place and
    everything else links to it
  - auditability and understandability, most of all in the implementation plans
    and the final UI, which the user reads and uses directly
  - temporary code, special cases and TODOs added

  A finding that only restates existing debt the change didn't touch goes to the
  project's open-items list, not into the fix list.

  <!-- If your global instructions carry the same list for use while writing, keep
  both copies, on purpose. A pointer from here to that section gets skipped at review
  time; only a list written into the skill reliably gets checked. Change them
  together. -->
- **Performance**: measured cost where it matters (time it, don't guess), and
  obvious waste.

## 3. Question 1, code gaps: author's pass first

Before starting any subagent, review the changed files against the checklist
yourself. Read the actual diff again; don't review from memory of writing it. Write
each finding as one line (file and place, checklist area, what is wrong), numbered
A1, A2..., **in chat**.

- **Keep the list out of the project** until the subagent has reported: not in
  open items, the handoff, a plan, or a scratch file inside the project folder. The
  subagent reads the project, so anything written there could reach it.
- **The list is closed once written.** Something you notice only after reading the
  subagent's report is not added as an author finding (it would be anchored); record
  it as "author, after" and leave it out of the comparison counts.

## 4. Fresh subagent (after the author's list is written)

Then hand the changed-file list to a **general-purpose** subagent, in the background,
at **high effort** (in Claude Code, the Agent tool's `effort: "high"`). The author
keeps the session's own effort: changing a session's effort reloads its whole context.
Never use a fork: a fork inherits this conversation, including your list and your
reasons. The subagent starts with an empty context, so it reviews with the discipline
a long session may have lost.

Its brief holds only: the files, how to see their changes (the git command, or the
before/after recorded for non-git files), where the project's conventions live, and
the checklist from step 2 word for word. Leave out the reasons behind the choices
(what it can't understand from the code and docs alone is itself a finding), and
leave out any mention of your findings or that another review exists. Tell it to
report every file with a status, and each finding as one line in the same form as
yours. Split the work across several subagents if the change is large.

Do step 6 (memory gaps) while it runs.

## 5. Match, sort, then check intent

**Match the two lists.** Number the subagent's findings F1, F2... Two findings match
when they name the same defect at the same place, even in different words. Give each
finding one **Found by**: both, fresh only, or author only.

**Sort every finding**, from either list, after checking it against the code, into
one kind:

- **Real**: a defect. Fix it or log it (step 7).
- **Deliberate but undocumented**: the choice was intended, but the reason lives only
  in this conversation. Write the reason where the next reader will meet it (a code
  comment at the spot, or the project's handoff notes), so the next reviewer or
  maintainer doesn't trip on it.
- **False alarm**: the reason is already written down and the reviewer missed it, or
  the code is fine. Say where, or why.

Be as strict with your own list as with the subagent's: an author finding that turns
out to be a false alarm counts as one.

**Then check intent**, which only the author can do: for each decision the user made
(from the inventory), confirm the code does what was decided. Also look for anything
the user stated in chat as a rule or constraint that the code breaks. Intent findings
are counted on their own, not as "author only": the subagent was never given what it
needs to find them.

## 6. Question 2, memory gaps: main session

Only this session has the conversation, so this part stays here. Walk the
conversation since the last compaction. For each inventory item, and any other key
detail (why a decision went the way it did, a measurement, a dead end ruled out, how
to resume), find its durable home and check that it is there: the project's handoff
notes, open-items list or decisions log; the README for behaviour; the agent's memory
only for facts that span projects or sessions. Write whatever is missing. Chat is
lost at compaction; files are not.

While the subagent is still running, don't write anything from your step 3 list into
the project (see step 3); the memory-gap writes are about the conversation, not the
review findings.

## 7. Fix or log

Make small fixes now and verify them by the project's rules (compile, run tests).
Anything bigger goes on the project's open-items list and is not started.

**Never edit code, data or config that a run in progress uses.** Log the finding
instead and fix it after the run ends; otherwise nobody can tell which version
produced the results.

## 8. Runs in progress

Compacting before a run finishes is fine, and often the best use of the wait, if the
run survives the summary. For each run in progress:

- **Write its prediction now**, before any result exists: the expected result, why,
  and what result would prove it wrong, in the project's predictions log (or its
  handoff notes if it keeps none). After compaction, an unwritten prediction gets
  reconstructed from the result, which proves nothing.
- **Write how to pick it up**: command, output location, expected finish, what to
  check. Put it in a durable file.
- **Mark every item that depends on it "pending run"** in the coverage table. A run
  that started, or shows no errors so far, has not passed.

When the results arrive (usually after compaction), compare them against the written
predictions, mark HIT or MISS, and close or reopen the "pending run" items.

## 9. Report and tally

Decisions first: what needs the user's call. Then a coverage table listing every
changed file and every inventory item with:

- **Status**: OK, fixed, logged (where), written (where), pending run, or not checked
  (why).
- **Found by**: both, fresh only, author only, intent (author), or author, after,
  with the finding ids, and the kind (real / deliberate but undocumented / false
  alarm).

Then the **comparison** in a few lines: the counts by Found by and kind, and the
notable cases, namely a real defect only one reviewer caught and what kind it was
(intent, security, a copied block...). Then what was not verified.

**Append one row to the review tally**, `review-tally.md` in the agent's user folder
(for Claude Code, `~/.claude/review-tally.md`), so it builds up across projects. If
the file doesn't exist, create it with this header:

```markdown
# Review tally: fresh subagent vs author

One row per /precompact-review. Counts are of real findings unless marked FA.
Blind: "no" if the author's list reached the subagent (keep the row, leave it out
of the comparison). Intent: real findings from the author's intent check. Undoc:
deliberate but undocumented choices. FA: false alarms. Notable: a real defect only
one reviewer caught, and its kind.

| Date | Project | Blind | Both | Fresh only | Author only | Intent | Undoc | FA fresh | FA author | Notable |
|---|---|---|---|---|---|---|---|---|---|---|
```

The tally is the one place the comparison builds up across reviews; the coverage
table itself stays in chat.

Last, confirm that everything the next context needs is in a durable file, so a bare
`/compact` is enough, and say so. Don't write a tailored `/compact <instructions>`
line: it only repeats what the files already hold, and its benefit has never been
measured. If, after compactions, the user finds themselves re-explaining things, that
is the evidence to reconsider.
