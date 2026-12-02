---
title: The status table
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The status table

Before you start a chapter of TAOCP with the handbook, it helps to know how much of it the project can vouch for. The status table, the first item of the learner kit (spec 11.6), answers that: for each chapter it shows how many items the project has stated, checked and proved. The builder of the handbook writes it at each release from the records, and nobody types a number into it.

### The layout

The rows are the chapters of TAOCP. The columns are the theorems, the algorithms, the programs, the exercises by kind, and the levels G1 to G4 of the project (spec 12.2). Each cell holds counts of nodes by status.

At release v0.0.1 the map has 5,668 nodes, and all of them are `unstated`, so every cell of the real table would show a total and two zeros, and `thb` does not yet write the table. The row below shows the layout. Its numbers are invented, to show how to read a row; they are not data.

| Chapter | Theorems | Algorithms | Programs | Exercises K1 | Exercises K3 | Informal | G1 |
|---|---|---|---|---|---|---|---|
| 1 (invented) | 40 / 25 / 10 | 12 / 6 / 2 | 30 / 0 / 0 | 200 / 90 / 40 | 150 / 70 / 30 | 25 | 95% |

A cell of the form $a / b / c$ gives three counts: $a$ nodes in all, $b$ of them at least `faithful`, and $c$ of them `proved`. The real table has more columns: one for each kind K1 to K9, and separate counts for `proved-native`, `proved-mod` and `refuted`.

**Example P0.5.22.** Read the cell "200 / 90 / 40" of the column K1. Chapter 1 has 200 exercises of kind K1. For 90 of them the statement has passed the fidelity battery, and for 40 the proof is complete. So 110 statements still need their checks, and 50 checked statements still need a proof.

**Example P0.5.23.** The column G1 sums up the first level of the project for the chapter (spec 12.2): how far its nodes have come from `unclassified` to `faithful`. In the invented row it appears as one share, 95%. The column "Informal" counts the nodes that have no formal content. A high count there is not a goal, because an exercise is informal only when no faithful statement exists (Section 2.5).

### How to read the counts

1. Never add the proved columns. `proved`, `proved-native` and `proved-mod` are separate, and a sum hides what each proof trusts.
2. Look at the date. Each table gives the edition of the map that it was built from, and a table from an older release can be months behind the site.
3. Compare with the site. The page `/levels/` shows the same counts from the same records, and if the table of a release and the site differ, the site is newer.

**Example P0.5.24.** The first rule matters most in a summary of the whole book. The edition `c97f505` of the map has 5,372 exercise nodes, one for each exercise of Volumes 1 to 4B that its index found. Suppose that a table built from it shows 4,000 of them at least `faithful`, 3,000 `proved`, 200 `proved-native` and 100 `proved-mod` (invented numbers). The correct summary is "3,000 proved, 200 proved with compiled evaluation, 100 proved under named hypotheses, out of 5,372". The summary "3,300 proved" hides what 300 of the proofs trust, and so it is wrong.

### Things to try

1. Write the reference of Algorithm 1.1E and of equation (21) of Section 1.2.6, and their Lean names (Sections 5.1 and 4.2).
2. A node uses two nodes. One is `proved` and the other is `stated`. The proof of the node is complete and clean. What is its status? (Section 5.2.)
3. Draw the four nodes $A$ to $D$ of Section 5.3. Suppose that $C$ is refuted. Which nodes must change? P8 teaches graphs.
4. For the sum $\sum_{1 \le k \le n} k^2$, write the values for $n$ from 0 to 8 that check F2 would compute. Then check the closed form $n(n+1)(2n+1)/6$ against them. P2 Chapter 1 teaches this sum.
5. Find the page of exercise 1.2.6-5 on the site, and read its kind and status (Section 5.5).
6. Explain in two sentences why a proved statement can still be wrong, and which check is meant to catch that (Section 5.4).
