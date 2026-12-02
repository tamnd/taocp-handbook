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
reviewed_by: [auditor@claude-opus-5-5]
---
## Comparison and exercises

### Overview

Three structures answer the same question, so the question that remains is which of them to use. Their cost constants differ by a few bits at most, and the choice turns as much on space, on the order of the keys and on the number of whole keys compared as on speed; the same points decide between digital searching and the methods of Sections 6.2 and 6.4.

### The ideas

For random bits every method of the section reads $\lg N$ digits plus a constant, so the leading term cannot separate them. The constants differ by a few bits, and the oscillating terms have amplitudes between $1.7\cdot10^{-7}$ (the successful search in a digital search tree) and $1.5\cdot10^{-5}$ (the failing search in a trie), small enough to ignore in practice.

Space is the second axis. An $M$-ary trie uses about $N/\ln M$ nodes of $M$ cells, which is $1.4427N$ nodes for $M=2$, while the digital search tree and Patricia use $N$ and $N-1$ nodes of two links.

The third axis is the use of whole keys. In all three structures a digit and not a comparison chooses the branch. A trie and Patricia compare the argument with a whole key once, at the end, and a digital search tree tests the argument for equality with the key of each node on its path. The trie and Patricia keep the keys in lexicographic order, so range queries and prefix queries work. The digital search tree does not keep the order, and hashing loses it too.

### Definitions, results and proofs

The constants of the three structures are collected in one definition, so that the comparison reads off a table.

**Definition C6.6.3.30 (digital cost constants).** For $M=2$ the mean number of bits read by a successful search of $N$ random keys is $\lg N+c$, and by a failing search $\lg N+c'$, where $(c,c')$ is $(\kappa,\lambda)$ for the trie, $(s,s+1/\ln2)$ for the digital search tree and $(\kappa-1,-0.31875)$ for Patricia.

Node: 6.3-cmp-digital · Lean: not yet stated

Here $\kappa=1.33275$, $\lambda=-0.10995$ and $s=-1.71664$. The three structures store the same keys, and the constants are the proved or tabulated values of the fourth and fifth files.

For $N=1000$ the three successful searches read $11.30$, $8.26$ and $10.30$ bits (trie, digital search tree, Patricia), and the failing ones read $9.86$, $9.69$ and $9.65$.

A binary search tree of $1000$ random keys makes about $11.99$ comparisons for a successful search, by the formula $2(1+1/N)H_N-3$, and a perfectly balanced tree makes $8.99$. The digital search tree reads fewer bits than the random search tree compares, but each step is a bit test and not a comparison of a whole key.

| structure | successful | failing | space for $N$ keys |
|---|---|---|---|
| trie | $\lg N+1.33275$ | $\lg N-0.10995$ | $N/\ln M$ nodes of $M$ cells, $1.4427N$ for $M=2$ |
| digital search tree | $\lg N-1.71664$ | $\lg N-0.27395$ | $N$ nodes |
| Patricia | $\lg N+0.33275$ | $\lg N-0.31875$ | $N-1$ branch nodes, $N$ leaves |

In the row of the digital search tree the failing constant is $s+1/\ln2=-0.27395$.

### Algorithms and programs

The algorithms of the section are in the first three files, and the programs that compute the tables are the algorithms of the fourth and fifth files. A choice among the structures follows from the table.

If the keys are fixed and memory is large, the packed trie needs one table access per digit and one key comparison at the end. If the keys change and memory is tight, Patricia has $N-1$ branch nodes and handles prefix queries. If the code must stay short and the keys arrive in random order, the digital search tree needs no more code than an unbalanced binary search tree. Against 6.2.4, a B-tree reads about $\log_{m/2}N$ pages and keeps the keys in order, and the binary digital methods read about $\lg N$ bits, with one comparison of whole keys for the trie and Patricia and one equality test per node for the digital search tree. Against 6.4, hashing takes a small constant number of probes on average but gives no order.

### The exercises

Start with Exercise 6.3-6, which builds a digital search tree of fifteen keys by hand, and with 6.3-1 to 6.3-4 on the trie; they test the definitions before any analysis. Exercises 6.3-17 to 6.3-25 test the method of the fourth file, and 6.3-33 and 6.3-34 lead to the closed form and the asymptotic form of Theorem C6.6.3.27. The exercises follow the order of the section, so it helps to take a group at a time.

Exercises 6.3-1 to 6.3-4 concern the trie: its leaves, insertion, deletion and the packing of its table. Exercise 6.3-5 orders the families of the forest form for the fastest search. Exercises 6.3-6 to 6.3-9 study digital search trees, and 6.3-10 asks for the longest prefix of an argument that occurs in the file. Exercises 6.3-11 and 6.3-12 are on deletion from a digital search tree, and 6.3-13 combines the trie with the digital search tree for $M$-ary digits.

Exercises 6.3-14 to 6.3-16 are on Patricia: all the places of a key in the text, insertion, and why the keys must form a prefix-free set. The analysis starts at 6.3-17. Exercises 6.3-17 to 6.3-25 analyze tries, with a cutoff to sequential search, the levels, the failing search, the forest form and an elementary route to the main terms. Exercises 6.3-26 to 6.3-29 analyze digital search trees, and 6.3-30 to 6.3-35 analyze Patricia, with the closed form of the failing search in 6.3-33 and its asymptotic form in 6.3-34.

Exercise 6.3-36 compares how often the small tree shapes arise under different algorithms, 6.3-37 measures the failing search by a modified external path length, and 6.3-38 and 6.3-39 seek optimum trees. The rest are on periodic sequences, free groups, front and rear compression, the height of tries, ternary tries, and the shape of a Patricia tree built in random order.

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

The comparison of the constants has no Lean statement, but three exercises do: 6.3-6, 6.3-7 and 6.3-8. Exercise 6.3-6 builds the digital search tree of the fifteen 4-bit keys and gives its internal path length $37$, and Exercise 6.3-8 is the variant that shifts the argument along the path and is correct for keys of equal length. Both have complete proofs. Exercise 6.3-7, that the largest internal path length over all insertion orders of those keys is $38$, is stated without a proof. The first file of the section describes the rest of the Lean code.

### Notes and history

The constants of the table were derived in the first edition of the volume in 1973. P. Flajolet and R. Sedgewick treated the digital search tree again by the Mellin transform (SIAM J. Comput. 15 (1986), 748 to 767). The numbers of this chapter come from the recurrences, evaluated afresh.
