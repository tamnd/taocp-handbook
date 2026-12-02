---
title: The table of errata
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The table of errata

TAOCP is checked with great care, and Knuth corrects it in every printing. Still, the project sets out to state more than 5,000 exercises in Lean and to check their answers against computation, and a check of that size can turn up a disagreement that nobody noticed before. The table of errata records each such case and the state it has reached (spec 14.4).

### The states

Each possible error goes through the states below. The ledger of the project, `errata/ledger.yaml` in `tamnd/taocp`, has one entry for each.

| State | Meaning |
|---|---|
| candidate | a check found a disagreement between the book and the project, for example in check F3 |
| known | the error is already in Knuth's published errata; the node uses the corrected statement |
| confirmed | Lean proves that the printed claim is false, and two people of the project have read the case |
| sent | the confirmed error was sent to Knuth in a batch |
| posted | Knuth has posted the correction |

A candidate is not yet an error. Most candidates come from a mistake in a Lean statement, not from the book, which is why a candidate needs a Lean proof and two readers before it is confirmed.

The usual end of a candidate is a fault in the project's own statement.

**Example P0.6.8.** Check F3 finds that the `answer` of a node differs from the answer in the book, and the node gets the flag `erratum-candidate`. A person first compares the statement with the book again. Suppose that the statement had used `Finset.range n` where the book sums from 1 to $n$. Then the fault is in the statement; it is fixed, the candidate is closed, and the book stands.

**Example P0.6.9.** Suppose instead that the statement is right, and that Lean proves that a printed formula gives 13 for $n = 4$ while the true count is 14 (invented numbers, for illustration). The next step is a check of Knuth's errata files. If the correction is already there, the state is "known"; if not, and two people have read the case, the state is "confirmed".

### The rule of disclosure

Knuth receives far more mail than he can read. On 2026-11-25 he began a moratorium: reports sent after that date will not be read until he posts updated errata. The project respects this and sends nothing while it lasts. When Knuth says that reports are welcome again for a volume, the owner of the project sends one batch for that volume, in the form that Knuth asks for.

A confirmed error should reach Knuth before it reaches the public, so the table on the site and in the handbook follows a rule of disclosure. An erratum is listed in full only after one of two events, whichever comes first:

1. it was sent to Knuth, and 90 days have passed;
2. Knuth has posted it.

Until then, the node shows only that a candidate is being checked, with no details, and the table gives the count of items in each state but not the items.

**Example P0.6.10.** The earlier of the two events decides. Suppose that a batch is sent on 2027-03-01 (an invented date). Its errata can be listed in full from 2027-05-30, which is 90 days later. If Knuth posts one of them on 2027-04-15, that one can be listed from 2027-04-15.

**Example P0.6.11.** Once listed, an erratum is stated in neutral words: what is printed, what Lean proves, and the smallest case. An invented instance: "the printed answer gives 13 for $n = 4$; the brute-force count is 14; the Lean proof of the corrected formula is linked here." It never comments on the author.

### Two more rules

Knuth asked readers to confirm about 35 specific exercises, from MPR-28 in Volume 4B to exercises of Section 7.2.2.3 in Volume 4 Fascicle 7. For these the owner follows the instructions on Knuth's news page at the time, and does nothing else.

The project does not ask for Knuth's reward checks. If he sends any, they go to the owner. The ledger has no entries yet.
