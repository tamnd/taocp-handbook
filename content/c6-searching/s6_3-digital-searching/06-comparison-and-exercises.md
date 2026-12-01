---
title: Comparison and exercises
follows: "6.3"
nodes: ["6.3-cmp-digital"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Comparison and exercises

### Overview

This part puts the constants of the section side by side, compares digital searching with the methods of 6.2 and 6.4, and lists the exercises of Section 6.3.

### The ideas

**Same leading term, different constants.** For random bits every method of the section reads $\lg N$ digits plus a constant. The constants differ by a few bits, and the oscillating terms are of size $10^{-6}$ or less, so for practical purposes they can be ignored.

**Space is the other axis.** The trie uses about $N/\ln2$ nodes of $M$ cells. The digital search tree and Patricia use $N$ and $N-1$ nodes of two links.

**No comparison of keys.** The search reads digits, so the cost does not depend on the length of the keys beyond the digits that are read, and the order of the keys is kept, so range queries and prefix queries work. Hashing loses the order.

### Definitions, results and proofs

**Definition C6.6.3.30 (digital cost constants).** For $M=2$ the mean number of bits read by a successful search of $N$ random keys is $\lg N+c$, and by a failing search $\lg N+c'$, where $(c,c')$ is $(\kappa,\lambda)$ for the trie, $(s,s+1/\ln2)$ for the digital search tree and $(\kappa-1,-0.31875)$ for Patricia.

Node: 6.3-cmp-digital · Lean: not yet stated

*Explanation.* Here $\kappa=1.33275$, $\lambda=-0.10995$ and $s=-1.71664$. The three structures store the same keys, and the constants are the proved or tabulated values of the fourth and fifth files.

*Example.* For $N=1000$ the three successful searches read $11.30$, $8.26$ and $9.69$ bits (trie, digital search tree, Patricia), and the failing ones read $9.86$, $10.30$ and $9.65$.

*Example.* A binary search tree of $1000$ random keys makes about $11.99$ comparisons for a successful search, with $2(1+1/N)H_N-3$, and a perfectly balanced tree makes $8.99$. The digital search tree reads fewer bits than the random search tree compares, but each step is a bit test and not a comparison of a whole key.

| structure | successful | failing | space for $N$ keys |
|---|---|---|---|
| trie | $\lg N+1.33275$ | $\lg N-0.10995$ | $1.4427N$ nodes of $M$ cells |
| digital search tree | $\lg N-1.71664$ | $\lg N-0.27395$ | $N$ nodes |
| Patricia | $\lg N+0.33275$ | $\lg N-0.31875$ | $N-1$ branch nodes, $N$ leaves |

In the row of the digital search tree the failing constant is $s+1/\ln2=-0.27395$.

### Algorithms and programs

The algorithms of the section are in the first three files, and the programs that compute the tables are the algorithms of the fourth and fifth files. A choice among the structures follows from the table.

If keys are fixed and memory is large, the packed trie reads the least and has no comparison until the end. If keys change and memory is tight, Patricia has $N-1$ branch nodes and handles prefix queries. If the code must stay short and the keys arrive in random order, the digital search tree needs no more code than an unbalanced binary search tree. Compared with 6.2.4, a B-tree reads about $\log_{m/2}N$ pages and keeps the keys in order, and digital methods read about $\lg N$ bits but need no comparison of keys. Compared with 6.4, hashing takes one probe on average but gives no order.

### The exercises

The table lists the $45$ exercises of Section 6.3, with the ratings and the markers of the book. Exercises 6.3-1 to 6.3-4 concern the trie and its table. Exercises 6.3-5 and 6.3-6 to 6.3-10 are about forests and digital search trees, and 6.3-11 to 6.3-15 about deletion, M-ary digital search and the string search of Algorithm P. Exercises 6.3-16 to 6.3-29 are the analysis of tries and digital search trees, and 6.3-30 to 6.3-35 are the analysis of Patricia. The rest are on optimum digital trees, compression and the height of tries.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.3-1 | 00 |  | X3, Exercise 6.3-1 |
| 6.3-2 | 20 |  | X3, Exercise 6.3-2 |
| 6.3-3 | 21 |  | X3, Exercise 6.3-3 |
| 6.3-4 | 21 | ▶ | X3, Exercise 6.3-4 |
| 6.3-5 | 26 | ▶ M | X3, Exercise 6.3-5 |
| 6.3-6 | 15 |  | X3, Exercise 6.3-6 |
| 6.3-7 | 26 | ▶ M | X3, Exercise 6.3-7 |
| 6.3-8 | 20 |  | X3, Exercise 6.3-8 |
| 6.3-9 | 21 |  | X3, Exercise 6.3-9 |
| 6.3-10 | 23 |  | X3, Exercise 6.3-10 |
| 6.3-11 | 21 |  | X3, Exercise 6.3-11 |
| 6.3-12 | 25 |  | X3, Exercise 6.3-12 |
| 6.3-13 | 20 |  | X3, Exercise 6.3-13 |
| 6.3-14 | 25 | ▶ | X3, Exercise 6.3-14 |
| 6.3-15 | 28 |  | X3, Exercise 6.3-15 |
| 6.3-16 | 22 |  | X3, Exercise 6.3-16 |
| 6.3-17 | 25 | M | X3, Exercise 6.3-17 |
| 6.3-18 | 21 | M | X3, Exercise 6.3-18 |
| 6.3-19 | 23 | HM | X3, Exercise 6.3-19 |
| 6.3-20 | 30 | ▶ M | X3, Exercise 6.3-20 |
| 6.3-21 | 25 | M | X3, Exercise 6.3-21 |
| 6.3-22 | 25 | M | X3, Exercise 6.3-22 |
| 6.3-23 | 26 | M | X3, Exercise 6.3-23 |
| 6.3-24 | 30 | M | X3, Exercise 6.3-24 |
| 6.3-25 | 24 | ▶ M | X3, Exercise 6.3-25 |
| 6.3-26 | 23 |  | X3, Exercise 6.3-26 |
| 6.3-27 | 31 | HM | X3, Exercise 6.3-27 |
| 6.3-28 | 26 | HM | X3, Exercise 6.3-28 |
| 6.3-29 | 40 | HM | X3, Exercise 6.3-29 |
| 6.3-30 | 24 | M | X3, Exercise 6.3-30 |
| 6.3-31 | 21 | M | X3, Exercise 6.3-31 |
| 6.3-32 | 21 | M | X3, Exercise 6.3-32 |
| 6.3-33 | 30 | M | X3, Exercise 6.3-33 |
| 6.3-34 | 40 | HM | X3, Exercise 6.3-34 |
| 6.3-35 | 20 | ▶ M | X3, Exercise 6.3-35 |
| 6.3-36 | 25 | M | X3, Exercise 6.3-36 |
| 6.3-37 | 22 | ▶ M | X3, Exercise 6.3-37 |
| 6.3-38 | 40 | M | X3, Exercise 6.3-38 |
| 6.3-39 | 43 | M | X3, Exercise 6.3-39 |
| 6.3-40 | 25 | ▶ | X3, Exercise 6.3-40 |
| 6.3-41 | 28 | HM | X3, Exercise 6.3-41 |
| 6.3-42 | 23 |  | X3, Exercise 6.3-42 |
| 6.3-43 | 42 | HM | X3, Exercise 6.3-43 |
| 6.3-44 | 30 | ▶ | X3, Exercise 6.3-44 |
| 6.3-45 | 25 | ▶ M | X3, Exercise 6.3-45 |

### Lean

The comparison is not stated in Lean yet.

### Notes and history

The comparison of the structures with exact constants is due to the analysis of Knuth, Flajolet, Sedgewick and others. The numbers of this chapter are computed afresh from the recurrences.
