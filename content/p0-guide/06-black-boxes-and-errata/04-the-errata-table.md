---
title: The table of errata
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The table of errata

TAOCP is checked with great care, and Knuth fixes it in every printing. But the project checks about 5,360 answers in Lean, and a check of that size finds some errors that nobody saw before. The table of errata lists them, with the state of each one (spec 14.4).

### The states

Each possible error of the book goes through these states. The ledger of the project, `errata/ledger.yaml` in `tamnd/taocp`, has one entry for each.

| State | Meaning |
|---|---|
| candidate | a check found a disagreement between the book and the project, for example in check F3 |
| known | the error is already in Knuth's published errata; the node uses the corrected statement |
| confirmed | Lean proves that the printed claim is false, and two people of the project have read the case |
| sent | the confirmed error was sent to Knuth in a batch |
| posted | Knuth has posted the correction |

A candidate is not an error yet. Most candidates come from a mistake in a Lean statement, not in the book. That is why a candidate needs a Lean proof and two readers before it is confirmed.

**Example P0.6.8.** Check F3 finds that the `answer` of a node differs from the answer in the book. The node gets the flag `erratum-candidate`. A person first compares the statement with the book again. Suppose that the statement had used `Finset.range n` where the book sums from 1 to $n$. Then the error is in the statement. The statement is fixed, and the candidate is closed. The book was right.

**Example P0.6.9.** Suppose instead that the statement is right, and that Lean proves that the printed formula gives 13 for $n = 4$, while the true count is 14. Then a check of Knuth's errata files comes next. If the fix is already there, the state is "known". If not, and two people have read the case, the state is "confirmed". These numbers are invented, as an illustration.

### The rule of disclosure

Knuth receives far more mail than he can read. On 2026-11-25 he started a moratorium: reports sent after that date will not be read until he posts updated errata. The project respects this. It sends nothing while the moratorium lasts. When Knuth says that reports are welcome again for a volume, the owner of the project sends one batch for that volume, in the form that Knuth asks for.

The table on the site and in the handbook follows a rule of disclosure. An erratum is listed in full only after one of two events, whichever comes first:

1. it was sent to Knuth, and 90 days have passed;
2. Knuth has posted it.

Until then, the node shows only that a candidate is being checked, with no details. The table shows the count of items in each state, but not the items.

**Example P0.6.10.** Suppose that a batch is sent on 2027-03-01 (an invented date). Its errata can be listed in full from 2027-05-30, which is 90 days later. If Knuth posts one of them on 2027-04-15, that one can be listed from 2027-04-15.

**Example P0.6.11.** A listed erratum uses neutral words: what is printed, what Lean proves, and the smallest case. For instance: "the printed answer gives 13 for $n = 4$; the brute-force count is 14; the Lean proof of the corrected formula is linked here." It never comments on the author.

### Two more rules

Knuth asked readers to confirm about 35 specific exercises, from MPR-28 in Volume 4B to exercises of Section 7.2.2.3 in Volume 4 Fascicle 7. For these, the owner follows the instructions on Knuth's news page at the time, and nothing else.

The project does not ask for Knuth's reward checks. If he sends them, they go to the owner. At milestone S1, the ledger has no entries.
