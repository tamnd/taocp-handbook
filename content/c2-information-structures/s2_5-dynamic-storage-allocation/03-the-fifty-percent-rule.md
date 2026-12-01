---
title: The fifty percent rule and the cost of the methods
follows: "2.5"
nodes: [2.5-def-types, 2.5-thm-count, 2.5-anal-fifty, 2.5-anal-experiment, 2.5-thm-fraction]
sources: [Knu97]
reads_with: []
requires: [C2.2.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The fifty percent rule and the cost of the methods

### Overview

The earlier files give the algorithms for the free list. This file asks how long the free list is. A long list means a long search in Algorithm A and in Algorithm B. Section 2.5 of TAOCP proves a simple rule for this: in a steady state, the number of free areas is about one half of the number of reserved blocks, when almost every reservation leaves a free remainder. The file derives the rule, uses it to bound the part of memory that can be filled, and checks it with a program of the chapter on random requests. It then lists what the book learned from its own simulations, and it covers the exercises that remain.

### The ideas

**A reserved block has a type.** Look at the two neighbours of a reserved block. If both are free, a liberation of the block joins them with it, and the number of free areas falls by 1. If only one is free, the number of areas does not change. If none is free, the freed block makes a new area, and the number rises by 1. Call these types A, B and C.

**The number of free areas is counted from the types.** Each free area has two sides, and each side has a reserved block or the end of the pool next to it. A block of type A has two free sides, a block of type B has one, and a block of type C has none. So the number $M$ of free areas satisfies $2M = 2A + B + \epsilon$, where $\epsilon$ counts the ends of the pool that are free.

**A steady state has no net change.** If the number $N$ of reserved blocks is constant and a random reserved block is freed each time, the average change from the liberations is $(C - A)/N$. An average reservation changes $M$ by $-1 + p$, where $p$ is the chance that the cut leaves a free remainder. The two must cancel.

**The rule is a bound on what can be used.** A system in a steady state needs free areas that are at least as large as the average reserved block, or a request of average size can fail. This gives a bound on the part of the memory that holds data.

### Definitions, results and proofs

**Definition C2.2.5.14 (the types of a reserved block, TAOCP Section 2.5, formula (15)).** Let a state have $N$ reserved blocks and $M$ free areas, with the free areas maximal. A reserved block is of *type A* if both words next to it, below and above, are free. It is of *type B* if exactly one is free, and of *type C* if none is free. A word outside the pool counts as not free. Let $A$, $B$, $C$ be the numbers of blocks of each type, and let $\epsilon$ be the number of ends of the pool that are free, so $\epsilon \in \{0, 1, 2\}$.

Node: 2.5-def-types · Lean: not yet stated

*Explanation.* The type is what a liberation of this block does to the number of areas: type A gives $M - 1$, type B gives $M$, and type C gives $M + 1$.

*Example.* A pool of 29 words, with a dot for a free word and one letter for each reserved block.

```text
word    0         1         2
        01234567890123456789012345678
pool    ..pppqqqrr..sssstu.vvvvvv..ww
```

The free areas are $(0, 2)$, $(10, 2)$, $(18, 1)$ and $(25, 2)$, and so $M = 4$. The blocks are: $p$ is of type B (its lower side is free), $q$ is of type C, $r$ is of type B (its upper side is free), $s$ is of type B, $t$ is of type C, $u$ is of type B, $v$ is of type A (free on both sides), and $w$ is of type B. So $N = 8$, $A = 1$, $B = 5$, $C = 2$. The first word is free and the last is not, so $\epsilon = 1$. The count gives $2M = 2 \cdot 1 + 5 + 1 = 8$, and indeed $M = 4$.

**Theorem C2.2.5.15 (the count of free areas, TAOCP Section 2.5, formula (15)).** For each state with maximal free areas, $N = A + B + C$ and $2M = 2A + B + \epsilon$.

Node: 2.5-thm-count · Lean: not yet stated

*Proof.* The first equation counts the blocks by type. For the second, count the pairs of a free area and one of its two sides. There are $2M$ sides. A side next to a reserved block belongs to the pair with this block, and a side next to the end of the pool is counted by $\epsilon$. Since the areas are maximal, no side of an area is next to another area. A block of type A has two free sides, a block of type B has one, and a block of type C has none. So the sides that touch a block number $2A + B$, and the sides that touch an end of the pool number $\epsilon$. An area that touches both ends of the pool is the whole pool, and it has the two sides counted by $\epsilon = 2$. $\square$

A program tested the equation in 619 states of each of the runs below, and it never failed.

**Theorem C2.2.5.16 (the fifty percent rule, TAOCP Section 2.5).** Let Algorithms A and B run so long that the system tends to a steady state, with $N$ reserved blocks on average, each equally likely to be freed next. Let $p$ be the probability that the cut of a reservation leaves a free remainder. Then the average of $M$ is about $\frac12 pN$, with an error of the size of the average of $\epsilon / 2$.

Node: 2.5-anal-fifty · Lean: not yet stated

*Proof.* Take a steady state with a constant number $N$ of reserved blocks. A liberation of a random reserved block changes $M$ by $-1$, $0$ or $+1$ with the chances $A/N$, $B/N$ and $C/N$, so the average change is $(C - A)/N$. A reservation that uses a whole area removes one area, and a cut that leaves a remainder removes none, so a reservation changes $M$ by $-1$ with the chance $1 - p$ and by $0$ with the chance $p$. The average change is $-(1 - p) = p - 1$. In a steady state the two changes add to 0 on average:

$$
\frac{C - A}{N} + (p - 1) = 0, \qquad\text{so}\qquad C - A = (1 - p)N.
$$

By the theorem above, $2M = 2A + B + \epsilon = N + A - C + \epsilon$, since $N = A + B + C$. With $A - C = (p - 1)N$ in the average, this gives $2M = N + (p - 1)N + \epsilon = pN + \epsilon$. So the average of $M$ is $\frac12(pN + \bar\epsilon)$. $\square$

*Explanation.* The proof assumes that each reserved block is equally likely to be freed. This holds when the lifetimes follow an exponential law, and it does not hold when the blocks that came first leave first. In that second case the book reports that the list is shorter than the rule says. The rule says nothing about the sizes of the areas, only about how many there are.

*An experiment.* The program of the chapter keeps $N$ reserved blocks, with sizes uniform from 1 to a bound, in a pool that is large enough. In each round, one reserved block, chosen at random, is freed with Algorithm B, and a new block is reserved with Algorithm A. The program ran 63000 rounds for each row, with the first 3000 not counted. It computed the mean $M$ of the free areas after each round, the mean fraction $p$ of the reservations that left a free remainder, and the mean $\epsilon$.

| $N$ | largest size | pool | $p$ | mean $M$ | $\frac12 pN$ | mean $\epsilon$ | $\frac12(pN + \bar\epsilon)$ |
|---|---|---|---|---|---|---|---|
| 25 | 40 | 1500 | 0.911 | 12.14 | 11.39 | 1.42 | 12.10 |
| 50 | 40 | 3000 | 0.878 | 22.65 | 21.94 | 1.32 | 22.60 |
| 100 | 40 | 5500 | 0.843 | 42.74 | 42.17 | 1.16 | 42.75 |
| 200 | 40 | 10000 | 0.807 | 81.14 | 80.65 | 1.06 | 81.18 |
| 100 | 10 | 1300 | 0.587 | 29.92 | 29.36 | 0.96 | 29.84 |

The column $\frac12 pN$ is the value of the rule. The measured $M$ is a little higher, by about 0.5 to 0.75, which is about one half of the mean of $\epsilon$. The last column, $\frac12(pN + \bar\epsilon)$, is the value of the proof, and it agrees with $M$ within 0.1. The rule is exact in the steady state only in the form with $\bar\epsilon$, and the form without it is the approximation of the book.

**Analysis C2.2.5.17 (the cost of the searches, TAOCP Section 2.5).** The same program counted the entries that each search examined.

Node: 2.5-anal-experiment · Lean: not yet stated

| $N$ | mean $M$ | entries examined by a reservation | as a part of $M$ | entries examined by a liberation | as a part of $M$ |
|---|---|---|---|---|---|
| 25 | 12.14 | 6.12 | 0.50 | 6.83 | 0.56 |
| 50 | 22.65 | 11.01 | 0.49 | 11.69 | 0.52 |
| 100 | 42.74 | 20.16 | 0.47 | 20.81 | 0.49 |
| 200 | 81.14 | 37.21 | 0.46 | 37.86 | 0.47 |

A reservation with Algorithm A examines about one half of the list, and a liberation with Algorithm B does the same, a little more. The two numbers are near $M / 2$. The book gives this argument, which J. M. Robson found. In a steady state, the part of memory that holds the last half of the reserved blocks also holds the last half of the free areas. A liberation falls in that part half of the time, so a reservation must use it half of the time too, or the state would drift. The same holds for each other fraction in place of one half. So the unmodified Algorithm A has to walk past about half of the list, and with $M \approx pN/2$ the time of a search grows in proportion to $N$. This is the reason for the next-fit change of Exercise 6, for the tags of Algorithm C, and for the buddy system.

**Theorem C2.2.5.18 (the part of memory that can be used, TAOCP Section 2.5).** Let a pool have $C$ words, and let the system run in the steady state without an overflow. Let $r$ be the mean size of a reserved block and $f$ the mean size of a free area. Then, with $p$ near 1, the mean total of the reserved words is at most about $\frac23 C$.

Node: 2.5-thm-fraction · Lean: not yet stated

*Proof.* If $f < r$, a request of the mean size is likely to fail, unless a large area is kept for emergencies. A system that does not overflow therefore has $f \ge r$. The pool is full of reserved blocks and free areas, so $C = fM + rN \ge rM + rN \approx (p/2 + 1) rN$, by the rule. So $rN \le C / (p/2 + 1)$, and with $p = 1$ this is $\frac23 C$. $\square$

*Example.* A pool of $C = 3000$ words and $p = 1$ can hold about $2000$ words of reserved blocks when the system works at the edge. If the mean reserved block has 40 words, then $N$ is about 50 and $M$ about 25, so the free words are about $1000$ words in 25 areas of 40 words each. The runs above have a pool of 3000 words with $N = 50$ and a bound of 40 on the size, a mean size of 20.5 words, and so 1025 reserved words, and they never overflowed.

*Explanation.* The book adds an empirical rule from its experiments: the block sizes should not be larger than about one tenth of the pool, for the system to work well. A large block makes a large free area when it leaves, but the large block needs a large area to start with, and the system must keep it.

### Algorithms and programs

**The simulation of the book.** The book ran a program with a clock. In each tick, the program frees the blocks whose time has come, draws a size $S$ and a lifetime $T$ from the chosen laws, and reserves a block of size $S$ to be freed $T$ ticks later. The program printed statistics at the multiples of 200 ticks. The same sequence of $S$ and $T$ served each pair of methods that were compared. The chapter gives the loop here in its own words, with steps P1 to P4: advance the clock, free the blocks that are due, draw $S$ and $T$, reserve the block. The sizes were drawn from three laws: uniform from 100 to 2000, the powers of 2 from 1 to 32 with the chances $1/2, 1/4, 1/8, 1/16, 1/32, 1/32$, and a list of 22 sizes from 10 to 4000 with equal chances. The lifetimes were uniform from 1 to 10, 100 or 1000, or they were chosen to be a little longer than the time to the next scheduled liberation, which makes the system nearly a stack.

**What the book learned.** These are the results as the book states them, in the words of the chapter. When the expected reserved words $\bar S \bar T$ are more than about two thirds of the pool, an overflow is common. First fit was better than best fit in every comparison, and first fit stayed in action longer before an overflow. With a tolerance of 16 the probability $p$ falls to about 0.7 and there are fewer areas. The buddy system, with sizes rounded up to a power of 2, requested more than four thirds as much memory on average, and still filled about 95 percent of the memory at an overflow, and it seldom had to split or to merge. When the lifetimes were nearly last-in first-out, the free list rarely had more than two entries, with about 14 reserved blocks, and Algorithms A, B and C did well, while the buddy system split and merged more. The book gives approximate times, from its MIX programs of Exercises 12, 16, 27 and 28, for the two methods that it recommends: for boundary tags a reservation takes $33 + 7A$ time units, where $A$ is the number of areas examined, and a liberation takes 18, 29, 31 or 34 units; for the buddy system a reservation takes $19 + 25R$ units and a liberation $27 + 26S$ units, where $R$ and $S$ count the splits and the merges.

### The exercises

The table has the remaining exercises of Section 2.5. The Kind column is the kind that X1 gives to its solution, and the Markers column is as X1 gives it.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.5-32 | 46 | HM | K9 | not yet stated | X1, Exercise 2.5-32 |
| 2.5-33 | 28 | ▶ | K5 | not yet stated | X1, Exercise 2.5-33 |
| 2.5-34 | 29 |  | K6 | not yet stated | X1, Exercise 2.5-34 |
| 2.5-35 | 22 |  | informal | not yet stated | X1, Exercise 2.5-35 |
| 2.5-36 | 20 | ▶ | K1 | not yet stated | X1, Exercise 2.5-36 |
| 2.5-37 | 26 | ▶ | K1 | not yet stated | X1, Exercise 2.5-37 |
| 2.5-38 | 21 | M | K3 | not yet stated | X1, Exercise 2.5-38 |
| 2.5-39 | 23 | HM | K1 | not yet stated | X1, Exercise 2.5-39 |
| 2.5-40 | 50 | HM | K9 | not yet stated | X1, Exercise 2.5-40 |
| 2.5-41 | 27 | M | K1 | not yet stated | X1, Exercise 2.5-41 |
| 2.5-42 | 40 | M | K1 | not yet stated | X1, Exercise 2.5-42 |
| 2.5-43 | 35 | HM | K1 | not yet stated | X1, Exercise 2.5-43 |
| 2.5-44 | 21 | M | K3 | not yet stated | X1, Exercise 2.5-44 |

Exercise 32 is an open problem on the stack-like lifetimes that the book used in its experiments. Exercises 33 and 34 give an algorithm that does a garbage collection with a compaction on nodes of different sizes, and a MIX program for it, and they link to Section 2.3.5. Exercise 35 contrasts the methods of this section with the variable-size sequential lists of Section 2.2.2. Exercises 36 to 40 are on the worst case: the hostess of a lunch counter, and the general function $N(n, m)$ of J. M. Robson. Exercise 41 gives the worst case of the buddy system. Exercises 42 and 43 are on the worst case of best fit and of first fit. Exercise 44 asks for the slots of a distributed-fit method.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. The count $2M = 2A + B + \epsilon$ is a double count of pairs of a free area and one of its sides, and it can be stated for a finite pool as a function from words to owners. The steady-state argument is a statement on the mean of a stationary process, and a Lean text would need a model of the process first. No Mathlib name is claimed here.

### Notes and history

The book says that the fifty percent rule was noticed in the experiments before a proof was found. It cites D. J. M. Davies, C. M. Reeves and G. Ch. Pflug for the later work, and J. E. Shore for the case of lifetimes that are nearly equal, and J. M. Robson for the observation on the list that is searched. The pool, the sizes, the table of types and the random runs of this file are made up, and a program ran each of them.
