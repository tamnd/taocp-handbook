---
title: Where the handbook fits
sources: [Knu97]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Where the handbook fits

The handbook is a companion to TAOCP and not a replacement for it, so you need the book on the desk next to it. The handbook has three series of volumes, and each series has one job.

### The three series

- The P series, P0 to P8, teaches the mathematics, the machines and the reasoning about programs that TAOCP assumes or teaches fast. P0 is this guide. P1 teaches proof and induction, and P2 teaches sums, integer functions, binomial coefficients and special numbers. P3 to P8 go on to generating functions, probability, asymptotics, algebra, machines and Boolean functions.
- The C series, C1 to C9, has one companion volume for each group of chapters of TAOCP. A companion volume goes through the sections of the book in order. It explains the ideas, gives every proof in full, runs each algorithm by hand on a small input, and guides you through the exercises.
- The X series, X1 to X5, has one Solutions volume for each volume of TAOCP: 1, 2, 3, 4A and 4B. It gives a full solution of every exercise that has an answer, with hints first, a check and a link to the Lean code.

| Series | Volumes | Pages (estimate) | Job |
|---|---|---|---|
| P | P0 to P8 | about 3,600 | the background |
| C | C1 to C9 | one volume per chapter group | the reading of each section |
| X | X1 to X5 | about 5,300 | the solutions of the exercises |

**Example P0.1.26.** Follow one identity through the series. A student meets eq. 1.2.6(21), Vandermonde's convolution, in Volume 1. P2 Ch. 7 teaches the identity with a full proof and its variants. The chapter of C1 on Section 1.2.6 explains how the book uses it and gives the item a number of C1, and the exercises of Section 1.2.6 that use it are solved in X1.

**Example P0.1.27.** A reader of Section 5.2.2 (quicksort) needs the harmonic numbers, a recurrence and an asymptotic step. P2 has the harmonic numbers, P3 the recurrences and P5 the asymptotics. The companion volume for Chapter 5 cites each of them by number and does not prove them again.

### The rule of own words

The handbook never copies the text of the book. It refers to each item by number: "Theorem 1.2.4A", "eq. 1.2.6(21)", "Algorithm 5.2.2Q", "exercise 1.2.6-42". It explains each idea in its own words and its own order, with its own examples and often its own proofs. Its algorithms are in its own pseudocode and in Lean, never in the step format of the book. A check called the leak guard runs on every change to the handbook and stops any run of words taken from the book (spec 08.6).

The handbook is therefore useful only with the book, and this is deliberate. The book is the source; the handbook is the teacher who sits next to you.

**Example P0.1.28.** C1 discusses Algorithm 1.1E without printing Knuth's steps. It gives the algorithm in its own pseudocode, runs it on an input of its own, such as $m = 255$ and $n = 105$, and shows the state after each step. You read the steps of the book and compare.

### Things to try

1. Find the copyright page of your copy of Volume 1. Write down the edition and the printing, and compare them with the edition that the handbook follows (Section 1.4).
2. Open your copy at the contents. Find Section 1.2.6 and Section 5.1.3, and count the pages between them. P2 and P3 prepare most of what lies between.
3. Pick one exercise of Section 1.2.3 rated 10 or less. Work it, then read its answer at the back of the book, and note how long the answer is (Section 1.5, and Chapter 2 of this volume).
4. Read the first page of Section 1.3.1 and find the range of byte sizes. P7 teaches MIX in full.
5. Choose a reading path from spec 11.5 that fits your goal. Chapter 3 helps you choose.
