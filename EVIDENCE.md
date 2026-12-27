# Evidence: 14 reviews, two reviewers

This skill ran before compaction in long Claude Code sessions (Claude Opus, high
effort) from 2026-11-27 to 2026-12-02: 14 reviews on three projects. Eleven were on an
artificial-life simulation ([tesseract-folk](https://github.com/5zorro/tesseract-folk)),
five of them run by unattended scheduled sessions on their own (the source of the
skill's "Unattended runs" section); two on a desktop business
app; one on a Claude configuration kit and the
[slow-thinking](https://github.com/5zorro/slow-thinking) rules. Every review kept the
blind order: the author's list was written before the subagent started.

Each review added one row to the tally (see step 12 of the skill). Everything below is
counted from those rows. It is one user, one model, one week: read it as a case study,
not a benchmark.

## 1. Each reviewer finds what the other misses

| Found by | Real defects | Share of 245 |
|---|---|---|
| Both | 46 | 19% |
| Fresh reviewer only | 145 | 59% |
| Author only | 50 | 20% |
| Author's intent check (code against the user's decisions) | 4 | 2% |

The fresh reviewer found 191 of the 245 defects (78%). The author found 100 (41%),
counting its intent check. Without the author, 54 defects would have gone unnoticed;
without the fresh reviewer, 145 would have.

In all 14 reviews the fresh reviewer alone found more than the author alone. In 7, its
notes say it *ran*, *reproduced* or *measured* the problem; the author mostly reasoned
about code it remembered writing.

## 2. They find different kinds of defect

- **Fresh only**, typically: stability bugs it reproduced by running the code (a file
  replace that crashed on Windows while another process held the file open; a
  one-dimensional world that crashed with an index error; two engines that should agree
  giving different results); numbers copied wrongly from a private log into public
  write-ups; failures that were silent; code paths with no test.
- **Author only**, typically: the project's records rather than its code. Stale
  docstrings, handoff lists and plan statuses; evidence left only in a scratch folder;
  the same fact kept in several places; a plan item neither built nor marked deferred.
  The author knows what the records were meant to say.
- **Intent** (4): code that broke a decision made in chat, for example a scheduled task
  still running at medium effort after the user chose high. The fresh reviewer is
  never given the decisions, so only the author can find these.

## 3. False alarms

The fresh reviewer raised 5 false alarms, the author 13. The fresh reviewer's were
mostly things defined in files it could not see (a private planning file) or a
project-wide convention it didn't know. The author's were mostly worries it had not
checked: in two reviews it flagged a cost that the fresh reviewer then measured (1-2%,
and about 6 ms a frame), and found harmless.

A further 12 findings were deliberate choices whose reason lived only in the
conversation. They were written down where the next reader meets them.

## Changes since the 14 reviews

**0.2.0 (2026-12-22): the review moved to the background.** What prompted it: in one
project, four reviews in a row kept the user waiting 17 to 26 minutes each (measured from
the session's transcript). The fresh reviewer took 6 to 10 minutes of that; sorting,
fixing, testing and committing took 11 to 14. The user asked for a review that doesn't
stop development.

First run (2026-12-22, a game's menus and this change itself; the user did not
compact in the middle):
- the two reviewers met in a file, with no part played by the parent session;
- memory gaps and setup took about 1 minute, the fresh reviewer 8, and everything up to
  the author's report about 20;
- it showed two flaws in 0.2.0 as first written, fixed before the merge: the note for the
  compacted session, which names the author's folder, sat where the fresh reviewer reads,
  and one wait command can't last as long as a review;
- the fresh reviewer knew the method, because its instructions were part of the change.

A second run (the same evening; the game's stall recorder and the fixes from the first):
- the user compacted about two minutes after the author's fork started, and the fork
  carried on: it finished its list, met the fresh report in the file, fixed and tested, and
  its report reached the compacted session, which had begun new work and merged it;
- the private notes copied for the fresh reviewer held the reasons for the choices and
  defects already known, so it was less blind than meant. Since then only the notes the
  changed files point to are copied.

Third run (the same night; the game's settings): one of those notes was the whole log of
predictions, 144 KB, and it gave reasons and past misses away just the same. Since then
only the entries the changed files name are copied.

On reasoning alone, with no case behind it: never copying secrets into the folders;
asking the user to keep the app open; three details of leaving another session's review
alone (the `hold` file and how long to wait, noting the newest commit at the start, and
what to do when that session has ended).

First unattended runs (2026-12-24, two legs of one project's relay, in place as the skill
says): each wrote its report to a file and its tally row, with the blind order kept. The
first met another session's open review: it reviewed only its own commits, left that
review and the `last-reviewed` tag alone, and wrote one card asking about it. The second
started after that review was merged and its note removed, but took it for open because the
card was still there, and left the tag alone too (safe, but needless). Since then the merge
also removes such a card, and the note decides, not the card.

Naming a review by its session-period (2026-12-24): the user usually compacts right after
starting the review and sometimes waits for the merge. Told only that "the reviewers are
done", in a session-period that hadn't started them, they searched the conversation to find
out whether they had forgotten to compact. Since then the skill says which session-period
a review is from. First used at a merge the same evening; whether it helps the user, only
they can say.

Reading widely (2026-12-26): the maintainer asked that fresh reviewers not be held to an
outline of the code first, as their own instructions had just told every session, for "a
wider search and better understanding of the code base". The fresh reviewer before it had
read whole files already, by its brief. In the first review with the new words it found 21
defects that the author hadn't, 13 of them in a tool that it tried on other people's code;
one review shows nothing about the words themselves.

That it leaves out the lists of open items and decisions, and that "Compact, or review
first?" stands before the ways to run a review: both come from a review's findings the same
evening (wide reading would have led to those lists; the question stood where nobody looks
who asks it). Reasoning alone: untested.

That the command to type next stands on the last line of a message (2026-12-27): the
maintainer found it buried in the prose each time, and starts the command before reading
the rest. One user's habit; untested on others.

The size line in the checklist (2026-12-26): asked for by the maintainer; 800 lines and
120 characters are judgement, not measured.

The usage warning when the reviewers have started (2026-12-27): asked for by the
maintainer, who saw a single prompt answered between the start and the compaction use about
10% of the 5-hour limit. Counted from the transcripts of five reviews that week, in one
long session (contexts of about 440,000 to 680,000 tokens). The unit is a million plain
input tokens, weighted by the public price ratios (cached read 0.1, cache write 1.25 or 2,
output 5); how a plan's limit weighs them isn't published.

| What | Cost |
|---|---|
| one prompt answered within the hour (two cases: 1 and 5 calls) | 0.07 and 0.24 |
| one prompt answered after a pause of two hours (one case: 442,000 tokens cached anew) | about 1.0 |
| both reviewers, in their first 15 minutes | 1.8 to 2.2 |
| both reviewers, whole review (three finished ones) | 5.0 to 6.4 |

So most of what is seen beside such a prompt is the reviewers' own use, which compacting
doesn't lower; what it saves is the reply's share, small at once and large after a pause.

Still untested: the app closing during a review.

What the change gives up: blindness used to follow from the order alone (the author's
list existed before the fresh reviewer did). In the background the two run side by side,
so it rests on separate contexts, a folder the fresh reviewer isn't told of, and the
author closing its list before opening the fresh report. All 14 reviews counted above
ran the old way, now called "in place".

## What is not shown

- **Who judged.** The author sorted every finding, its own included, into real, false
  alarm, or deliberate. The rule is to be as strict with one's own list as with the
  other's, but the sorting was not checked by a third party.
- **Effort.** The subagent ran at high effort from 2026-11-28; earlier reviews used
  the default. The rows are too few to compare the two.
- **Cost.** Neither the tokens nor the time a review takes were measured in these 14 (for
  tokens in later ones, see the usage warning above).
- **Missed defects.** Only defects that one of the two reviewers found are counted.
  How many neither found is unknown; planting known defects in a copy of a real change
  would measure it.
- **Transfer.** Whether the split holds for other models, other users, or short
  sessions. Every review here came late in a long session, when the author's attention
  is thinnest, which is the case the skill is built for.
