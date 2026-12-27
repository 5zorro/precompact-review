---
name: precompact-review
description: Full review of the work since the last review, started before compacting. The session first writes every key detail into durable files, then starts two reviewers in the background, each blind to the other - a fork of itself (the author, who knows the intent) and a fresh subagent (who sees only the code) - so the user can compact and carry on. The fork compares the lists, checks the code against the user's decisions, and fixes and tests on a branch in its own worktree; the session merges it at its next stopping point. Runs in place in unattended runs, without git, or where the agent can't fork. Use when the user types /precompact-review, says they are about to compact, or a context-size note says their message mentions compacting; when a background review reports back or waits to be merged; in an unattended run, also at the first clean stopping point past the context threshold, and before ending a session whose committed code no review has covered.
---

# Pre-compaction review

Two standing questions. Answer both, fully. They are the point of this skill:

> Review your work since the last review for any gaps glossed over while
> writing the code: security and stability, maintainability, and performance.

> Review your context since the last compaction for any key details that are not
> in a durable file in the repository and would leave memory gaps if they are not
> written down.

This runs late in long sessions, when attention is thinnest. Do not shorten it
because the context is large. Anything you cannot cover is marked "not checked" with
the reason; never skip it silently.

Two reviewers, because each is blind to something different. The **author** knows why
each choice was made and what the user decided, but shares its own assumptions and reads
what it meant to write. The **fresh reviewer** sees only the code: it catches unclear
code, duplication and security or stability gaps, but it cannot know intent. Both use
the same checklist, **each blind to the other's findings**, so the two lists can be
compared: what both found, what only one found. Tallied over many reviews, that
comparison shows what each reviewer adds.

## Compact, or review first?

Before you say that `/compact` alone is enough, look at what was done since the reviewed
commit, plans and brainstorming included, not only code:

- only the review's own fixes, or a one-off clarification (a decision or two, written
  down): `/compact` is enough;
- code, or brainstorming that took up much of the session's context (many decisions, or a
  plan written): suggest this review first, even if no code was touched. By then real
  planning has happened, and what was written down may have drifted from what the user
  meant (the maintainer's judgement, 2026-12-26; not measured). The author's check of
  intent (step 9) is what finds that.

## Which way to run it

- **In the background** (the default when the user is present): only part 1 holds the
  user up. A fork of this session is the author: it starts with the whole conversation
  and has its own context, so this session's compaction doesn't stop it (seen, in few
  runs). Follow parts 1, 2 and 3.
- **In place** (this session does everything, and building stops meanwhile): in an
  unattended run, in a folder without git, when you may not commit, when the agent can't
  start a fork, or when the user asks for it. Follow "In place" near the end, and
  "Unattended runs" if no one is present.

| Part | Who | When |
|---|---|---|
| 1. Memory, setup, start | this session | before compaction |
| 2. The review | the fork (author) and the fresh reviewer | in the background |
| 3. Merge | this session, compacted or not | its next clean stopping point |

**One review at a time.** If one is still open when this skill is called again, merge it
first (part 3) if it has ended. If it hasn't, do steps 1-3 only and say so: the new work
is covered by the next review, because the last-reviewed mark (step 1) hasn't moved.
An unattended run that finds another session's review open does neither: see "Unattended
runs".

## What to call a review when you speak to the user

A **session-period** is the stretch of a session between two compactions. A review often
reports in a later session-period than the one it was started in, and then "the review is
done" makes the user wonder whether they forgot to compact. So never write just "the
review" or "the reviewers": the first time a message names one, say which session-period
it was started in, and what it covers.

| It was started | Say |
|---|---|
| since the last compaction | "this session-period's review (saved worlds)" |
| before the last compaction | "the review from the last session-period (saved worlds)" |
| before the last two or more | "the review from two session-periods ago (saved worlds)"; when you can't count them, "the review started on <date, time>, before the last compaction" |
| by another session | "another session's review" |

- **How to tell:** if your context opens with a compaction summary that says the review
  was already open, it is from an earlier session-period. If the review was started after
  that summary, or there is no summary, it is this session-period's. Work it out again
  each time you speak of the review: a compaction in between changes the answer.
  To count them, add a line to the "Review open" note ("compacted since: <date, time>")
  the first time you work after each compaction while the review is open. A summary that
  doesn't mention the review proves nothing: read the note.
- **Where:** everywhere the user reads it, namely progress lines, the closing message, a
  recap or status line, a question, a button. The same goes for its reviewers, its
  findings and its merge: "the reviewers from the last session-period have reported".
- **Whether to compact:** some users compact right after part 1, others wait for the
  merge. Once this session-period's review is merged, and part 3's point 4 is done, add
  that a bare `/compact` is safe, if they were waiting for it and "Compact, or review
  first?" (above) doesn't say otherwise. For a review from an earlier
  session-period, don't bring compacting up because of it.

## The last line says what to type next

A user who has to run a command wants to start it first and read the rest while it runs. So
when a message asks for one, the command stands at the very bottom, on a line of its own,
and not in the prose above. Only a question may stand below it.

| When | Last line |
|---|---|
| both reviewers have been started (step 5) | "**Run next: `/compact`** right away to save usage, as this session-period's review is running and everything is in files" |
| this session-period's review is merged (part 3) or was done in place, and "Whether to compact" above allows it | "**Run next: `/compact`**, as this session-period's review is merged" (in place: "is done") |
| only the review's own fixes or a clarification since ("Compact, or review first?") | "**Run next: `/compact`**, as nothing new needs a review" |

These count more than what the user's instructions say of the last line at a certain context
size: that suggests this review, which has just run. For a review from an earlier
session-period, running or merged, the table has no line: then what those instructions say
counts, about the work done since. Write a command as the user types it: a plugin's has the
plugin's name before it.

**"Everything is in files" has to be true each time it is said.** The user may go on talking
after the reviewers have started, and decide things. Write them down (step 2) before you
repeat the line.

# Part 1: before compaction (this session)

## 1. Inventory

- **Files changed** since the last review: from the commit marked by the local git tag
  `last-reviewed` to now. No tag yet: since the last compaction, or the session's start.
  For folders without git, list them and what changed in each from the conversation; no
  other record exists.
- **Decisions** the user made, measurements that justified a rule, tests run and not
  run, anything promised and not done, anything temporary (workarounds, debug flags,
  hardcoded values, prints left on).
- **Runs in progress** (tests, research code, probes still running): for each, the
  command, where its output goes, when it should finish, and what it touches.

Every later step works from this list.

## 2. Memory gaps

Only this session does this, and it can't wait: chat is lost at compaction; files are
not. Walk the conversation since the last compaction. For each inventory item, and any
other key detail (why a decision went the way it did, a measurement, a dead end ruled
out, how to resume), find its durable home and check that it is there: the project's
handoff notes, open-items list or decisions log; the README for behaviour; the agent's
memory only for facts that span projects or sessions. Write whatever is missing.

This is about the conversation, not the code. A code defect you notice here stays out of
the project's files, where the fresh reviewer could read it: say it in chat, and the
fork, which inherits this conversation, puts it on the author's list.

## 3. Runs in progress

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

## 4. Set up the review's own copy

1. **Commit the work**, by the project's rules. The review reads commits, so anything
   uncommitted is not covered.
2. **Make a git worktree** at that commit, on a new branch `review/<date-time>`, in a
   new folder **beside** the project (so relative paths to sibling folders still work).
   A branch alone is not enough: switching branches would swap files under the user.
   Several repositories changed: one worktree each, in the same review.
3. **Make two new folders outside the project and the worktree**, somewhere a restart
   doesn't clear if you have such a place (say where they are in the note of point 5):
   - the **handover folder**: the fresh reviewer's brief (`fresh-brief.md`), its report
     (`fresh.md`), and later the final `report.md`;
   - the **author's folder**: the author's list. Never name this folder to the fresh
     reviewer.
4. **Copy what git ignores and the review needs**, since the worktree doesn't have it:
   - into the handover folder, to read: from private notes, only the entries the changed
     files name (the measurement a comment cites, say), copied out into a file of their
     own. Never a whole log, nor the lists of open items and decisions: they hold the
     reasons and the defects already known, and a fresh reviewer who has read them is no
     longer fresh. Copy them **before** point 5.
   - into the worktree: build output or caches the tests need.

   Never copy passwords, keys or other secrets, which ignored files often hold. If a test
   needs them, leave that test for the merge.
5. **Write a "Review open" note** in the project's open-items list (or handoff notes):
   when it was started and what it covers, in a few words (the user is told both, see
   "What to call a review"), the commit reviewed, the branch, the worktree, both folders,
   both agents' ids (once they are started), and "when it ends, do part 3 of
   precompact-review". The compacted session works from this note. It names the author's
   folder, so the fresh reviewer must not meet it: that is why it gets copies made before
   the note, and stays out of the project's own folder.

## 5. Start both reviewers, then hand back

Start both from this session, in the background, one right after the other. Neither
starts the other.

**The fresh reviewer:** a new **general-purpose** subagent, at **high effort** (set it
when you start it). Never a fork: a fork inherits this conversation, reasons included.
Its brief holds only:
- the worktree and the copied notes, how to see the changes (the git command and commit
  range), where the project's conventions live, and the checklist of step 6 word for word;
- read only: it changes no project file, stays out of the project's own folder, and
  builds only in folders of its own; what the checklist sends to the open-items list, it
  lists apart in its report instead;
- report every file with a status, and each finding as one line (file and place,
  checklist area, what is wrong), numbered F1, F2...;
- before a heavy build or test, wait while a file named `hold` is in the handover folder,
  and keep a file `busy-1` there while it runs, removed even if it fails;
- no limit on its context: it reads whole files, and as many as it wants. Rules about
  keeping the context small, which it may have loaded with the user's instructions, don't
  apply to it. Nor does any rule or skill that says to outline or search first and then
  read only the part that matters: that picks what to read by what already looks relevant,
  and this reviewer is there for what nobody thought relevant. It reads the changed files
  whole, then widely around them (what calls them, what they call, their neighbours, the
  project's documents but for its lists of open items and decisions, if git keeps those,
  as whoever has read the known defects no longer looks with fresh eyes), until it
  understands how the change fits the project. An outline or a search may help it find more
  to read, never less;
- write the report to `fresh.md`, with `END OF REPORT` as the last line, written last.

Leave out the reasons behind the choices (what it can't understand from the code and
docs alone is itself a finding), and any mention that another review exists. If the
change is large, split it across several, each with its own report file and busy file
(`fresh-a.md` and `busy-1a`, and so on).

**The author:** a **fork** of this session. Tell it: you are the author; do part 2; the
worktree, both folders and the fresh report's file name(s); which shared things to stay
off (build folders, ports, a running app); which project checks must wait for part 3.

Then tell the user, in a few lines: what is being reviewed, that every key detail is in
a file, that **a bare `/compact` is safe now**, and that the app should stay open until
the review reports, because closing it will probably end both reviewers (not tried). The
last line is the command ("The last line says what to type next").

**Warn about usage in that message**, just above the last line, in one or two sentences:
compacting now saves usage, because until then every reply reads the whole context again,
while both reviewers draw on the same plan limit; and after a pause the context is no longer
cached (for some users after an hour, for others after minutes), so one reply, or the
compaction itself, costs many times more.
Add that they can still ask a few things first, while the details are fresh: best straight
away, not after a break. It is a warning, not a gate: answer what they ask. Later messages
before the compaction keep the last line and leave the warning out. What was measured is in
the repository's EVIDENCE.md ("Changes since the 14 reviews").

Don't write a tailored `/compact <instructions>` line: it only repeats what the files
already hold, and its benefit has never been measured. If, after compactions, the user
finds themselves re-explaining things, that is the evidence to reconsider.

Carry on with new work when the user says so. Before a playtest, a timing run or
anything else the review's tests would disturb, create an empty file `hold` in the
handover folder and wait until no `busy-...` file is there; delete `hold` afterwards. A
`busy-...` file whose agent has ended is a leftover: delete it.

# Part 2: the review (the fork, as author)

You work only in the worktree, the two folders and the review tally. The project's own
folder belongs to the session that is still building: never edit, commit or switch
branches there. Finish the whole part yourself; no one will answer a question.

Your context starts as full as that session's was. Before anything else, write the
inventory of step 1 with the user's decisions into the author's folder (`intent.md`), so
that step 9 survives if your own context is compacted.

## 6. The checklist (both reviewers)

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
  - size, as a prompt to look and not a limit: a code file the change took past about 800
    lines, or made longer beyond that, does one job, or is split by job (never by length
    alone); if it stays whole, the reason is written in the project's handoff. New or
    changed code lines stay under 120 characters. Generated files and data don't count

  A finding that only restates existing debt the change didn't touch goes to the
  project's open-items list, not into the fix list.

  <!-- If your global instructions carry the same list for use while writing, keep
  both copies, on purpose. A pointer from here to that section gets skipped at review
  time; only a list written into the skill reliably gets checked. Change them
  together. -->
- **Performance**: measured cost where it matters (time it, don't guess), and
  obvious waste.

## 7. The author's pass

Review the changed files against the checklist. Read the actual diff again; don't review
from memory of writing it. Write each finding as one line (file and place, checklist
area, what is wrong), numbered A1, A2..., into a file in the author's folder.

**Close the list before you open anything the fresh reviewer wrote**: finish it, end the
file with `LIST CLOSED` and the time, and only then go on. Something you notice only
after reading the fresh report is not added as an author finding (it would be anchored);
record it as "author, after" and leave it out of the comparison counts.

## 8. Collect the fresh report

The two reviewers meet in a file, so the session that started them takes no part. Wait
until `fresh.md` (every report, if there are several) ends with `END OF REPORT`. Use a
blocking wait command, and when it reaches its time limit, start the next one: shell
commands have a limit, or move to the background after a few minutes, and ending your
turn would end your part. **Change nothing in the worktree until then**: the fresh
reviewer is still reading it.

If no complete report has come 45 minutes after your list was closed, go on without it,
count the review as **not passed**, and say so in the report.

## 9. Match, sort, then check intent

**Match the two lists.** Two findings match when they name the same defect at the same
place, even in different words. Give each finding one **Found by**: both, fresh only, or
author only.

**Sort every finding**, from either list, after checking it against the code, into
one kind:

- **Real**: a defect. Fix it or log it (step 10).
- **Deliberate but undocumented**: the choice was intended, but the reason lives only
  in the conversation. Write the reason where the next reader will meet it (a code
  comment at the spot, or the project's handoff notes), so the next reviewer or
  maintainer doesn't trip on it.
- **False alarm**: the reason is already written down and the reviewer missed it, or
  the code is fine. Say where, or why.

Be as strict with your own list as with the other: an author finding that turns out to
be a false alarm counts as one.

**Then check intent**, which only the author can do: for each decision the user made
(your `intent.md`), confirm the code does what was decided. Also look for anything
the user stated in chat as a rule or constraint that the code breaks. Intent findings
are counted on their own, not as "author only": the fresh reviewer was never given what
it needs to find them.

## 10. Fix, log, or hand over

- **Fix** small defects now, on the review branch, and commit them there by the
  project's rules.
- **Hand over as a decision** anything that changes how the product behaves, a save
  format, a network or programming interface, a version number, or a choice the user
  made. Write it as a short card in the report: the question, the options, the measured
  facts, what each option costs.
- **Log** anything bigger. Files that git ignores, and files outside the repository, are
  not yours to edit: put the exact lines to add, and where, in the report.

**Never edit code, data or config that a run in progress uses.** Log the finding
instead; otherwise nobody can tell which version produced the results.

## 11. Test on the latest main

Bring the newest commit of the branch the work is on ("main" below; it may be a feature
branch) into the review branch, resolve any conflict (you know what both sides meant),
and run the project's tests on the combination.

- Before each heavy run, wait while a `hold` file is in the handover folder; then keep a
  file `busy-2` there while the run lasts, and remove it even if the run fails.
- Use build folders and ports of your own.
- Checks that need the user's screen, a quiet machine or the running app are not run
  here. List them in the report as "to run at the merge".

**The review passes when** both reviewers' lists are complete, every finding is fixed,
logged or handed over as a decision, and the tests pass on that combination. Otherwise it
has not passed: say what is missing.

## 12. Report and tally

Write `report.md` in the handover folder, and return a short version of it:

1. **Passed or not passed**, the review branch's last commit, and the main commit it was
   tested with.
2. **Decisions** for the user.
3. **At the merge:** checks still to run, and lines to add to private files.
4. **Coverage**: a table of every changed file and every inventory item with its
   **status** (OK, fixed, logged (where), handed over, pending run, or not checked (why))
   and **found by** (both, fresh only, author only, intent, or author, after), with the
   finding ids and the kind (real / deliberate but undocumented / false alarm).
5. **Comparison**, a few lines: the counts by found-by and kind, and the notable cases,
   namely a real defect only one reviewer caught and what kind it was (intent, security,
   a copied block...). Then what was not verified.

**Append one row to the review tally**, `review-tally.md` in the agent's user folder
(for Claude Code, its folder in the user's home directory) unless your instructions name
another place, so it builds up across projects. If the file doesn't exist, create it
with this header:

```markdown
# Review tally: fresh subagent vs author

One row per /precompact-review. Counts are of real findings unless marked FA.
Blind: "no" if either list reached the other reviewer before it was closed, or if one
list is missing (keep the row, leave it out of the comparison). Intent: real findings
from the author's intent check. Undoc: deliberate but undocumented choices. FA: false
alarms. Notable: a real defect only one reviewer caught, and its kind; then which
private notes the fresh reviewer was given.

| Date | Project | Blind | Both | Fresh only | Author only | Intent | Undoc | FA fresh | FA author | Notable |
|---|---|---|---|---|---|---|---|---|---|---|
```

A review that did not pass gets its row too, with "not passed" in Notable; whoever
finishes it corrects that row instead of adding one. The tally is the one place the
comparison builds up across reviews. In an older tally, whose header may not say so:
Notable also names the private notes the fresh reviewer was given.

# Part 3: the merge (the building session)

When the fork reports back, finish the step you are on. A notice that only the fresh
reviewer has ended needs nothing from you unless it failed. Then, at the next clean
stopping point, with the work committed:

1. Read `report.md` and the review branch's diff. The report is a claim; the diff is
   what gets merged.
2. **Passed:** merge the review branch. If the main branch moved after the commit the
   review was tested with, run the tests that cover what both sides touched. Run the
   checks listed "to run at the merge", and add the lines for private files. If a check
   fails, fix it or take the merge back before going on.
3. Move the `last-reviewed` tag to **the commit that was reviewed**, not to the merge:
   the review's own fixes and the work done meanwhile belong to the next review.
4. Look for memory gaps again (step 2), for what was said and decided since part 1, the
   merge included.
5. Work out which review it was ("What to call a review"): the "Review open" note holds the
   compactions since, and goes in the next point.
6. Remove the worktree, then the branch (with the safe delete, which refuses if it isn't
   merged), then the "Review open" note, any card asking whether this review is still open,
   and the two folders once everything in them has a home.
7. Tell the user which review it was, then the decisions, then a short table of the findings
   and what was not verified. If compacting comes next, that is the last line ("The last line
   says what to type next").

**Not passed:** merge nothing. Tell the user what is missing, and finish it or ask. If it
is given up, still do point 6, since the worktree and the folders hold copies of private
notes, and point 5 before it, since the note it reads goes in point 6. Its branch isn't
merged, so the safe delete refuses: ask the user whether to keep it (then write its name and
what it holds in the open-items list) or drop its fixes with a forced delete. The
`last-reviewed` tag stays where it was: the next review covers the work.

**While a review is open or not passed, nothing is pushed, released or exported.** If the
user asks for that, say that a review is open first. Giving a review up ends this: then say what
no review has covered, and the user decides whether to push, release or export it all the same.

**If an agent died** (the app closed, an error): the note, the briefs and the folders are
on disk. Resume the agent by its id if you can. Otherwise start a new fresh reviewer from
`fresh-brief.md`. The author can't be replaced once this session has compacted: if its
list was closed, carry on from step 8 yourself; if not, sort the fresh findings yourself,
and record that there was no author's list (tally: Blind "no").

# In place

This session is the author and does every step itself. Stop building while it runs. The
steps above hold, with these changes:

- **Order:** step 1, commit if you may, the checklist (6), the author's pass (7), then the
  fresh reviewer, then memory gaps and runs in progress (2, 3) while it works, then 9, 10,
  the tests, and 12.
- **Blindness comes from the order:** write the author's list, in chat, **before the
  fresh reviewer exists**, and keep it out of the project's files until that reviewer has
  reported. Its report comes back to you directly; no handover file is needed.
- **No worktree and no merge:** the fresh reviewer reads the project itself (for a folder
  without git, give it your list from step 1 of what changed), and you fix there.
- **The report goes in chat,** decisions first. Then, if the work was committed, move the
  `last-reviewed` tag to the commit that was reviewed. Confirm that everything the next
  context needs is in a durable file, and say that a bare `/compact` is enough.

# Unattended runs

A run is unattended when its prompt or the project's instructions say so: no one will
read the chat or answer a question until later. Without that, assume the user is
there. An unattended run reviews **in place**, with these further changes:

- **When to run it.** No one will type `/precompact-review`, so run it yourself, in
  full: when the context passes the threshold in your instructions at a clean stopping
  point (a finished, verified step, not the middle of a change), and before the session
  ends if it committed code that no review has covered, whatever the context size.
- **Leave another session's open review alone.** A "Review open" note that this run
  didn't write belongs to the session that wrote it. Don't merge, finish or give up that
  review, and don't touch its worktree, branch, folders or note. The one exception is the
  `hold` file of step 5, before a timing run or anything else its tests would disturb.
  Wait at most 30 minutes for its `busy-...` files, since a session that died leaves one
  behind; then go on, and say in the report that the timing may have been disturbed.
  Whether a review is open is what the note says, not a card about it.
  Review only the commits this run made, in place (when the run starts, write down the
  newest commit, so they can be told apart), and leave the `last-reviewed` tag where it
  is: moving it could mark work as reviewed that no one has reviewed. The cost is that a
  later review covers this run's commits again. Say in the report that a review was open,
  and write one card for the user, unless one is already there: is that review still
  running, or should it be finished or given up? If its session has ended, the tag waits
  until someone does.
- **End the session instead of compacting.** After the review, write where the work
  stands into the project's handoff notes, commit locally, and end the session. The
  next session starts fresh from the files alone, which also tests whether step 2
  left anything out. A compaction would summarise with no one there to check the
  summary.
- **Decisions go to a file, not to chat.** Write each decision the user must make as a
  card (step 10) in the file the user reads for them (the project's open items, or a
  decisions file named in its instructions), then carry on with work that doesn't depend
  on it. Never wait for an answer.
- **The report goes to a file too.** Put the coverage table and the comparison in the
  session's log or the handoff notes; no one reads the chat. Append the tally row as
  usual.
- **Fix only what needs no decision,** as in step 10. Anything that changes scope,
  deletes data, or reverses a choice the user made becomes a card.
- **Write to the project, not to the agent's own memory.** The user reviews the
  project's files; memory written in an unattended run goes unseen.
