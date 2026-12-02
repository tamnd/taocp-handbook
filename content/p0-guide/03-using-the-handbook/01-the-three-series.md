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

Section 1.6 introduced the three series: P for the background, C for the reading of each section of TAOCP, and X for the solutions of the exercises. No reader stays inside one of them for long, and moving between them is easy once you know how a page of one series points to the others.

### A companion section

A companion section follows one section of TAOCP, and its front matter already tells you how it connects to the rest: the key `follows` names the section of the book, `requires` names what to read first, and `reads_with` names a parallel text. Its body has seven parts, always in the same order (spec 11.3):

1. Overview: what the section of the book does and which earlier sections it uses.
2. The ideas: the key ideas in the handbook's words, with small examples that you can do by hand.
3. Definitions, results and proofs: each item of the section with a full proof and a worked example.
4. Algorithms and programs: each algorithm in the handbook's pseudocode, a run on a small input, its proof and its cost.
5. The exercises: a table of the exercises of the section with rating, markers, kind and status, and a guide to the order in which to work them.
6. Lean: the Lean statements of the main results, with their status.
7. Notes and history: where the results come from, other proofs, later work and errata.

**Example P0.3.1.** The first file of the companion chapter for Section 1.2.6 has `follows: "1.2.6"`, and its `requires` names P1 and P2 together with the chapters of C1 on Sections 1.2.1, 1.2.3 and 1.2.5. Before the first sentence, then, you know which section of the book you are reading and what you should already have read.

**Example P0.3.2.** Part 5 shows how an exercise is linked rather than repeated. The same chapter lists exercise 1.2.6-10 with its rating M25, the triangle, the kind K1 and its Lean status; the table carries no text of the exercise, and its number leads to the solution in X1.

### The links backward and forward

The series divide the work so that nothing is done twice. A companion section need not prove again a result that a P volume proves: it can cite it by number, for example "Theorem P2.6.35", the addition formula, and you follow the number back when you want the proof. Nor does a companion section solve an exercise in full; it gives the number of the exercise, and the solution is in the Solutions volume for that volume of TAOCP.

A reader therefore moves in three directions:
- back to a P volume for the mathematics,
- across to the book for the text,
- forward to an X volume for the solutions.

**Example P0.3.3.** The links back work through `requires` as well as through citations. A reader of the companion chapter on Section 5.1.3 meets the Eulerian numbers, which the chapter defines itself; but its `requires` names P3, because the analysis of runs uses generating functions, so a reader who is unsure of them reads P3 first. P2 Ch. 8 treats the Eulerian numbers at greater length for a reader who wants more.

### A section of a P volume

A P volume teaches mathematics in its own right, so its sections have a different shape: Statement, Proof, Examples, Exercises, Lean, and Notes and history. Each definition is followed by two examples, and each proof is complete. The exercises of a P volume are new exercises of the handbook, not exercises of TAOCP, and their solutions are at the end of the volume. Here the key `reads_with` names the chapter of the spine text that the section follows, for P2 a chapter of *Concrete Mathematics*.

**Example P0.3.4.** A section of P2 on sums has `reads_with: [GKP94:2.1]`, which points to Section 2.1 of *Concrete Mathematics*. The two texts teach the same topic in different words, and either can be read first.

**Example P0.3.5.** The P volumes also link forward to the book. At the end of each chapter of P2, a table lists the numbered equations of Section 1.2 of TAOCP that rest on the results of the chapter, so a reader of Section 1.2.3 can look up eq. 1.2.3(14) and find the result of P2 that proves it.
