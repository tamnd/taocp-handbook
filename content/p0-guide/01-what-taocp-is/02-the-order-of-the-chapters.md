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

Few readers go through TAOCP from the first page to the last, and they need not: a reader who wants sorting can go to Volume 3 without reading Chapter 2 in full. But the chapters are not independent either, because each one builds on some of the earlier ones. A route through the series has to respect those dependencies, and the main ones are few enough to keep in mind.

### Chapter 1 comes first

Everything rests on Chapter 1. Section 1.1 says what an algorithm is. Section 1.2, Mathematical Preliminaries, collects the mathematics that every later chapter uses without comment: sums, integer functions, binomial coefficients, harmonic and Fibonacci numbers, generating functions and asymptotic notation. Section 1.3 defines the machine MIX, and Section 1.4 the basic techniques of programming, such as subroutines and coroutines.

Section 1.2 deserves the most care, because later chapters cite it by equation number in the middle of an argument and expect the reader to know the result. A reader at ease with it reads the rest of the series far faster than one who has to stop and look each identity up. That is why the handbook spends more on Section 1.2 than on any other: P1 and P2 prepare it, C1 explains it, and X1 solves its exercises.

**Example P0.1.6.** Section 5.1.3 counts the runs of a permutation with the Eulerian numbers, and its analysis draws on two parts of Chapter 1 at once: binomial identities of Section 1.2.6 and generating functions of Section 1.2.9. With both familiar the section reads easily; with either missing it does not.

**Example P0.1.7.** Section 6.4 shows how much of Section 1.2 a single analysis can use. Its study of hashing needs the binomial theorem, the sums of Section 1.2.3 and the asymptotic methods of Section 1.2.11, so a reader of 6.4 goes back to Chapter 1 again and again.

### The main dependencies

Beyond Chapter 1 the dependencies are lighter, and the table gives them in a simple form. Each chapter also borrows single results from many other places; the map records each such use as an edge (Chapter 5).

| Chapter | Uses mostly |
|---|---|
| 2 Information Structures | 1.1, 1.2, 1.3, 1.4 |
| 3 Random Numbers | 1.2, with the number theory of 1.2.4 |
| 4 Arithmetic | 1.2; the methods of 1.4; Chapter 3 for the random methods of 4.5.4 |
| 5 Sorting | 1.2 in full; the trees of 2.3; the permutations of 1.3.3 |
| 6 Searching | 1.2; the trees of 2.3; parts of 5 |
| 7 Combinatorial Searching | 1.2; the trees of 2.3; parts of 5.1; MMIX |

Inside a chapter the book gives its own guidance: a star on a section marks a special topic that a first reading can omit. The handbook keeps that rule, and a companion chapter on a starred section says so in its first paragraph.

**Example P0.1.8.** Read down the row for Chapter 5 to get a route to sorting: Section 1.2, then Section 2.3 up to 2.3.4, then Chapter 5 itself. This is the core of the path "Sorting and searching" of spec 11.5.

**Example P0.1.9.** Some sections need far less than their place suggests. Section 7.1.3 uses little of Chapters 2 to 6, so a reader who wants only that section needs binary arithmetic, some of Section 1.2 and MMIX, and can start almost at once.

### The order of the handbook

The handbook follows the same logic. The P volumes come first because they teach the mathematics that the book assumes, each aimed at particular chapters: P2 prepares Section 1.2, P3, P4 and P5 prepare the analyses of Chapters 5 and 6, P6 prepares Chapters 3 and 4, P7 teaches MIX and MMIX, and P8 prepares Chapter 7.

**Example P0.1.10.** Consider a student who has finished a first year of calculus and discrete mathematics and wants to read Volume 1. The route is P0, P1, P2 and P7, then C1 together with X1, which is the start of the path "Full" of spec 11.5.

**Example P0.1.11.** What a reader already knows shortens the route. A student who knows *Concrete Mathematics* well can skip P2, and the path "Concrete Mathematics reader" goes from P0 and P7 straight to the companion volumes.
