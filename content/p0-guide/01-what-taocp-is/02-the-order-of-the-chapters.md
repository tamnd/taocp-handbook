---
title: The order of the chapters
sources: [Knu97, Knu97b, Knu98, Knu11, Knu23]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The order of the chapters

The chapters of TAOCP can be read in several orders, but not in any order, because each one uses some of the earlier ones. Knowing what depends on what lets you plan a route and avoid a chapter that you are not yet ready for.

### Chapter 1 comes first

Chapter 1 is the base of the series. Section 1.1 defines an algorithm. Section 1.2, Mathematical Preliminaries, gives the mathematics that later chapters use without comment: sums, integer functions, binomial coefficients, harmonic and Fibonacci numbers, generating functions and asymptotic notation. Section 1.3 defines the machine MIX, and Section 1.4 gives basic methods of programming, such as subroutines and coroutines.

Every later chapter refers to Section 1.2 by equation number, so a reader who knows it well reads the rest of the series with much less effort. That is why the handbook gives Section 1.2 the most space: P1 and P2 prepare it, C1 explains it, and X1 solves its exercises.

**Example P0.1.6.** Section 5.1.3 counts runs in permutations with the Eulerian numbers. Its analysis uses binomial identities of Section 1.2.6 and generating functions of Section 1.2.9, and it is easy to read only when both are familiar.

**Example P0.1.7.** Section 6.4 analyses hashing with the binomial theorem, the sums of Section 1.2.3 and the asymptotic methods of Section 1.2.11. A reader of 6.4 goes back to Section 1.2 many times.

### The main dependencies

The table gives the main dependencies in a simple form. Each chapter also uses single results from many other places, and the map records these as edges (Chapter 5).

| Chapter | Uses mostly |
|---|---|
| 2 Information Structures | 1.1, 1.2, 1.3, 1.4 |
| 3 Random Numbers | 1.2, with the number theory of 1.2.4 |
| 4 Arithmetic | 1.2; the methods of 1.4; Chapter 3 for the random methods of 4.5.4 |
| 5 Sorting | 1.2 in full; the trees of 2.3; the permutations of 1.3.3 |
| 6 Searching | 1.2; the trees of 2.3; parts of 5 |
| 7 Combinatorial Searching | 1.2; the trees of 2.3; parts of 5.1; MMIX |

A star on a section of the book marks a special topic that a first reading can omit. The handbook keeps the rule: a companion chapter on a starred section says so in its first paragraph.

**Example P0.1.8.** A reader who wants only Chapter 5 reads Section 1.2, then Section 2.3 up to 2.3.4, then Chapter 5. This is the core of the path "Sorting and searching" of spec 11.5.

**Example P0.1.9.** A reader who wants only Section 7.1.3 needs binary arithmetic, some of Section 1.2 and MMIX, because that section uses little of Chapters 2 to 6.

### The order of the handbook

The handbook is ordered the same way. The P volumes come before the companion volumes because they teach the mathematics that the book assumes. P2 prepares Section 1.2, P3, P4 and P5 prepare the analyses of Chapters 5 and 6, P6 prepares Chapters 3 and 4, P7 teaches MIX and MMIX, and P8 prepares Chapter 7.

**Example P0.1.10.** A student who has finished a first year of calculus and discrete mathematics, and who wants Volume 1, reads P0, P1, P2 and P7 first, then C1 with X1. This is the start of the path "Full" of spec 11.5.

**Example P0.1.11.** A student who knows *Concrete Mathematics* well can skip P2. The path "Concrete Mathematics reader" goes from P0 and P7 directly to the companion volumes.
