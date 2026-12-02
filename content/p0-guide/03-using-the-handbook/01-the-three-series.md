---
title: The three series and their links
sources: [Knu97]
requires: [P0.1]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The three series and their links

Section 1.6 introduced the three series: P for the background, C for the reading of each section of TAOCP, X for the solutions of the exercises. A reader moves between them all the time, so it helps to know how a page of one series points to the others.

### A companion section

A companion section follows one section of TAOCP. Its front matter names the section of the book in the key `follows`, the P chapters it needs in `requires`, and the parallel reading in `reads_with`. Its text has seven parts, always in the same order (spec 11.3):

1. Overview: what the section of the book does and which earlier sections it uses.
2. The ideas: the key ideas in the handbook's words, with small examples that you can do by hand.
3. Definitions, results and proofs: each item of the section with a full proof and a worked example.
4. Algorithms and programs: each algorithm in the handbook's pseudocode, a run on a small input, its proof and its cost.
5. The exercises: a table of the exercises of the section with rating, markers, kind and status, and a guide to the order in which to work them.
6. Lean: the Lean statements of the main results, with their status.
7. Notes and history: where the results come from, other proofs, later work and errata.

**Example P0.3.1.** The companion chapter for Section 1.2.6 has `follows: "1.2.6"`. Its `requires` names P2 Ch. 6 and P2 Ch. 7, which teach binomial coefficients, and its `reads_with` names Chapter 5 of *Concrete Mathematics*. Its first lines thus tell you what to read before and beside it.

**Example P0.3.2.** Part 5 of the same chapter lists exercise 1.2.6-10 with its rating M25, the triangle, the kind K1 and its Lean status. The table has no text of the exercise, and the number links to the solution in X1.

### The links backward and forward

A companion section never proves again a result of a P volume. It cites the result by number, for example "Theorem P2.6.35", and you follow the number back when you need the proof. Nor does it solve an exercise in full: it gives the number of the exercise, and the solution is in the Solutions volume for that volume of TAOCP.

A reader therefore moves in three directions:
- back to a P volume for the mathematics,
- across to the book for the text,
- forward to an X volume for the solutions.

**Example P0.3.3.** A reader of the companion chapter on Section 5.1.3 meets the Eulerian numbers. The chapter cites their definition in P2 Ch. 8 and does not define them again, so the reader opens P2 Ch. 8, reads the definition and its two examples, and returns.

### A section of a P volume

A section of a P volume has its own parts: Statement, Proof, Examples, Exercises, Lean, and Notes and history. Each definition is followed by two examples, and each proof is complete. The exercises of a P volume are new exercises of the handbook, not exercises of TAOCP, and their solutions are at the end of the volume. The key `reads_with` names the chapter of the spine text that the section follows, for example a chapter of *Concrete Mathematics* for P2.

**Example P0.3.4.** A section of P2 on sums has `reads_with: [GKP94:2.1]`, which points to Section 2.1 of *Concrete Mathematics*. The two texts teach the same topic in different words, and you can read either first.

**Example P0.3.5.** At the end of each chapter of P2, a table lists the numbered equations of Section 1.2 of TAOCP that use the results of the chapter. A reader of Section 1.2.3 can look up eq. 1.2.3(14) and find the result of P2 that proves it.
