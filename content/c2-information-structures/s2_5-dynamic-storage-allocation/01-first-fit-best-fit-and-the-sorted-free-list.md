---
title: First fit, best fit and the sorted free list
follows: "2.5"
nodes: [2.5-(1), Algorithm 2.5A, 2.5-def-bestfit, 2.5-res-neither, 2.5-def-tolerance, Algorithm 2.5B, 2.5-anal-cost]
sources: [Knu97]
reads_with: []
requires: [C2.2.3, C2.2.5, C2.3.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## First fit, best fit and the sorted free list

### Overview

Section 2.5 of TAOCP asks how a program can reserve and free blocks of memory of different sizes, and in any order. The earlier sections used nodes of one size, so any free node was as good as any other. Here a request for $N$ words needs $N$ words side by side, and the free words may lie in many pieces. This file covers the free list, the first-fit and best-fit rules for a reservation, and the liberation that keeps the list sorted by address. Algorithm A reserves a block. Algorithm B returns a block and joins it to its free neighbours. Both run by hand on a pool of 32 words, and a program checked every table.

### The ideas

**The free words form a list of areas.** The pool is a row of words with the addresses 0 to $W - 1$. Each word is in a reserved block or in a free area. The free areas are kept in a linked list, called AVAIL, and each area has a SIZE and a LINK in its first word. A reserved block is no part of the list, and the program that owns it can use all its words.

**A reservation chooses one area and cuts a block from it.** Many areas may be large enough. The first-fit rule takes the first one on the list. The best-fit rule takes the smallest one that is large enough. Neither rule is always better, and the file shows a short request sequence for each case.

**A cut leaves a smaller area.** Algorithm A cuts the block from the top of the area. The address of the area, and so its place in the list, does not change, and only its SIZE gets smaller. If the cut uses the whole area, the area leaves the list.

**A liberation must join areas that touch.** Two free areas that touch are one large area that the program does not know about. If the program does not join them, a later request for a large block can fail although the words are free. Algorithm B finds the place of the freed block in a list sorted by address. The two entries next to that place are the only ones that can touch the block, so B tests them both.

**The price is the length of the search.** A reservation looks at areas of the list, and a liberation looks at all entries before the freed block. Section 2.5 later removes the search with boundary tags and with the buddy system. The next file covers them.

### Definitions, results and proofs

**Definition C2.2.5.1 (the pool and the free list, TAOCP Section 2.5, the free list of Algorithm A).** The pool has the addresses $0, 1, \ldots, W - 1$. A *free area* is a pair $(a, s)$ of an address and a size with $s \ge 1$, and it stands for the words $a, a + 1, \ldots, a + s - 1$. The list AVAIL is a list of free areas, and each entry holds its own SIZE and the LINK to the next entry in its first word. The list is *ordered* when the addresses grow along the list. It is *maximal* when no two entries touch, that is, $a + s < a'$ for each entry $(a, s)$ and the entry $(a', s')$ after it. A *reserved block* is a pair $(a, n)$ in the same way. The state is *valid* when each word of the pool is in exactly one entry of AVAIL or in exactly one reserved block.

Node: 2.5-(1) · Lean: not yet stated

*Explanation.* A valid state is the state of a pool in which no word is lost and no word has two owners. The list head is a cell outside the pool, with SIZE $= 0$ and with LINK to the first entry. The words $a$ to $a + s - 1$ of an area are free to use, so the program can put SIZE and LINK in the first word, and the area needs no space of its own. An area of one word needs one word that holds both fields. A maximal list is the aim of the liberation: when no two entries touch, each entry is as large as it can be.

*Example.* A pool of 32 words has the reserved blocks $E = (1, 3)$, $D = (4, 4)$, $C = (8, 8)$ and $A = (22, 10)$. The words 0 and 16 to 21 are free. The valid, ordered and maximal list is $(0, 1), (16, 6)$. The picture below shows the pool, with one letter for each reserved word and a dot for each free word.

```text
address  0         1         2         3
         01234567890123456789012345678901
pool     .EEEDDDDCCCCCCCC......AAAAAAAAAA

AVAIL -> (0,1) -> (16,6) -> end
```

### Algorithms and programs

**Algorithm C2.2.5.2 (first fit, TAOCP Algorithm 2.5A).** The input is a size $N \ge 1$ and the list AVAIL. The output is the address of a new reserved block of $N$ words, or failure when no area has $N$ words. The words of the block leave the free list.

Node: Algorithm 2.5A · Lean: not yet stated

*The idea.* Walk along the list from the front. Stop at the first area with at least $N$ words. Cut the block from the top of this area, so that the area keeps its address.

*The steps.* The pointer $q$ is the entry before $p$, and it starts at the list head.

```text
A1: q := head.
A2: p := LINK(q).   if p = null stop with failure.
A3: if SIZE(p) < N:  q := p;  go to A2.
A4: k := SIZE(p) - N.
    if k = 0:  LINK(q) := LINK(p)   (the area is used up)
    else       SIZE(p) := k.
    stop with the address p + k.
```

*Invariant.* At the start of each execution of A2, the entry $q$ is the head or an entry of the list, $p$ is the entry after $q$, and each entry from the front of the list up to and including $q$ has a SIZE less than $N$. The state is valid, and it is the state before the call. At the end of A4 the state is valid, and its reserved blocks are those of the start with the new block $(p + k, N)$.

*Why it holds.* After A1 the entries up to $q$ are only the head, and the claim on SIZE is empty. A3 moves $q$ to $p$ only when $\mathrm{SIZE}(p) < N$, and so the claim holds again for the new $q$. When A3 does not move, $p$ is the first entry with SIZE at least $N$, because all before it are smaller. A4 gives the top $N$ words of the area $(p, s)$ to the new block. The area becomes $(p, s - N)$, and its words are the words $p$ to $p + k - 1$, and the new block has the words $p + k$ to $p + s - 1$. The two parts do not overlap and they cover the old area. If $k = 0$, nothing is left, and the entry leaves the list. Each other entry is unchanged. The list stays ordered, because the address of $p$ is the same. The list stays maximal, because $(p, k)$ is not larger than $(p, s)$ and so it touches no entry that $(p, s)$ did not touch.

*Stop.* Each pass of A2 and A3 moves $q$ one entry forward, and the list is finite. The algorithm stops after at most $M + 1$ executions of A2, where $M$ is the number of entries.

*Cost.* The number of visits is the number of executions of A2 that find an entry, that is, the number of entries examined. It is $1$ when the first area is large enough, and it is at most $M$ for a success. A failure examines all $M$ entries.

*Run.* The pool has 32 words, and it starts as the single area $(0, 32)$. The table shows 12 requests. In a reservation, the column Address shows the address that A4 returns, and in a liberation it shows the address of the freed block. The column Visits is the number of entries that A2 or B2 examined. The column Merge is explained with Algorithm B below, and the table is the whole run of both algorithms. The pool uses the same names as the example above, with $F$ as a new block.

| Step | Request | Address | Visits | Merge | AVAIL after the step (address, size) | Memory, words 0 to 31 |
|---|---|---|---|---|---|---|
| 1 | reserve 10 for A | 22 | 1 | - | (0,22) | `......................AAAAAAAAAA` |
| 2 | reserve 6 for B | 16 | 1 | - | (0,16) | `................BBBBBBAAAAAAAAAA` |
| 3 | reserve 8 for C | 8 | 1 | - | (0,8) | `........CCCCCCCCBBBBBBAAAAAAAAAA` |
| 4 | reserve 4 for D | 4 | 1 | - | (0,4) | `....DDDDCCCCCCCCBBBBBBAAAAAAAAAA` |
| 5 | reserve 3 for E | 1 | 1 | - | (0,1) | `.EEEDDDDCCCCCCCCBBBBBBAAAAAAAAAA` |
| 6 | free B | 16 | 1 | none | (0,1) (16,6) | `.EEEDDDDCCCCCCCC......AAAAAAAAAA` |
| 7 | free A | 22 | 2 | lower | (0,1) (16,16) | `.EEEDDDDCCCCCCCC................` |
| 8 | reserve 5 for F | 27 | 2 | - | (0,1) (16,11) | `.EEEDDDDCCCCCCCC...........FFFFF` |
| 9 | free C | 8 | 2 | upper | (0,1) (8,19) | `.EEEDDDD...................FFFFF` |
| 10 | free D | 4 | 2 | upper | (0,1) (4,23) | `.EEE.......................FFFFF` |
| 11 | free E | 1 | 2 | both | (0,27) | `...........................FFFFF` |
| 12 | free F | 27 | 1 | lower | (0,32) | `................................` |

Look at step 8. After step 7 the list is $(0, 1), (16, 16)$, and the request for 5 words skips the area of one word, and takes the top five words of the area $(16, 16)$. The address of that area stays 16, and its size goes from 16 to 11. The request for $F$ has to pass the small area $(0, 1)$ at the front. After many requests, small areas gather at the front of the list, and each search must pass them. The next-fit rule of Exercise 6 is made for this case.

A reservation runs A2 for a total of $7$ visits in 6 requests, and a liberation runs B2 for $10$ visits in 6 requests.

**Definition C2.2.5.3 (best fit, TAOCP Section 2.5).** The *best-fit* rule chooses, among the areas with $\mathrm{SIZE} \ge N$, one with the least SIZE. The first of them on the list is taken if two have the same size.

Node: 2.5-def-bestfit · Lean: not yet stated

*Explanation.* Algorithm A becomes best fit with a small change. The algorithm walks along the whole list, and it remembers the smallest entry large enough that it has seen, together with the entry before it. It cuts the block after the walk. A walk can stop early when an entry has exactly $N$ words, because no area can be better than that. The book asks for this change in an exercise, and the statement above and the runs below were checked with a program that does so. A best-fit reservation looks at all $M$ entries in a failure and in most successes. A first-fit reservation can stop at the first success. So best fit costs more time for each request, and it has to win it back in the use of memory.

**Theorem C2.2.5.4 (neither rule always wins, TAOCP Section 2.5, example (1) and Exercise 7).** There are two request sequences on the same pool such that first fit serves all the requests and best fit fails, and the other way round.

Node: 2.5-res-neither · Lean: not yet stated

*Proof.* The two runs below are proofs, since each is a finite computation. Both use a pool of 32 words and the same two rules.

*First fit wins.* The requests are: reserve 11 for $A$, reserve 7 for $B$, free $A$, then reserve 7 for $C$, 9 for $D$ and 7 for $E$. Below are the two runs, first fit and then best fit.

| Step | Request | Address | Visits | Merge | AVAIL after the step (address, size) | Memory, words 0 to 31 |
|---|---|---|---|---|---|---|
| 1 | reserve 11 for A | 21 | 1 | - | (0,21) | `.....................AAAAAAAAAAA` |
| 2 | reserve 7 for B | 14 | 1 | - | (0,14) | `..............BBBBBBBAAAAAAAAAAA` |
| 3 | free A | 21 | 1 | none | (0,14) (21,11) | `..............BBBBBBB...........` |
| 4 | reserve 7 for C | 7 | 1 | - | (0,7) (21,11) | `.......CCCCCCCBBBBBBB...........` |
| 5 | reserve 9 for D | 23 | 2 | - | (0,7) (21,2) | `.......CCCCCCCBBBBBBB..DDDDDDDDD` |
| 6 | reserve 7 for E | 0 | 1 | - | (21,2) | `EEEEEEECCCCCCCBBBBBBB..DDDDDDDDD` |

| Step | Request | Address | Visits | Merge | AVAIL after the step (address, size) | Memory, words 0 to 31 |
|---|---|---|---|---|---|---|
| 1 | reserve 11 for A | 21 | 1 | - | (0,21) | `.....................AAAAAAAAAAA` |
| 2 | reserve 7 for B | 14 | 1 | - | (0,14) | `..............BBBBBBBAAAAAAAAAAA` |
| 3 | free A | 21 | 1 | none | (0,14) (21,11) | `..............BBBBBBB...........` |
| 4 | reserve 7 for C | 25 | 2 | - | (0,14) (21,4) | `..............BBBBBBB....CCCCCCC` |
| 5 | reserve 9 for D | 5 | 2 | - | (0,5) (21,4) | `.....DDDDDDDDDBBBBBBB....CCCCCCC` |
| 6 | reserve 7 for E | none | 2 | - | (0,5) (21,4) | `.....DDDDDDDDDBBBBBBB....CCCCCCC` |

After step 3 the areas are $(0, 14)$ and $(21, 11)$. First fit puts $C$ into the area of 14 words, and that leaves $(0, 7)$ and $(21, 11)$, and then 9 words and 7 words fit in the two parts. Best fit puts $C$ into the smaller area of 11 words, and that leaves $(0, 14)$ and $(21, 4)$, and then $D$ takes 9 of the 14 words and the 5 words that remain are too few for $E$. The request for 7 words fails, and the free words are 9 in total.

*Best fit wins.* The requests are: reserve 7 for $A$, 9 for $B$, 4 for $C$, free $B$, then reserve 9 for $D$ and 11 for $E$.

| Step | Request | Address | Visits | Merge | AVAIL after the step (address, size) | Memory, words 0 to 31 |
|---|---|---|---|---|---|---|
| 1 | reserve 7 for A | 25 | 1 | - | (0,25) | `.........................AAAAAAA` |
| 2 | reserve 9 for B | 16 | 1 | - | (0,16) | `................BBBBBBBBBAAAAAAA` |
| 3 | reserve 4 for C | 12 | 1 | - | (0,12) | `............CCCCBBBBBBBBBAAAAAAA` |
| 4 | free B | 16 | 1 | none | (0,12) (16,9) | `............CCCC.........AAAAAAA` |
| 5 | reserve 9 for D | 3 | 1 | - | (0,3) (16,9) | `...DDDDDDDDDCCCC.........AAAAAAA` |
| 6 | reserve 11 for E | none | 2 | - | (0,3) (16,9) | `...DDDDDDDDDCCCC.........AAAAAAA` |

| Step | Request | Address | Visits | Merge | AVAIL after the step (address, size) | Memory, words 0 to 31 |
|---|---|---|---|---|---|---|
| 1 | reserve 7 for A | 25 | 1 | - | (0,25) | `.........................AAAAAAA` |
| 2 | reserve 9 for B | 16 | 1 | - | (0,16) | `................BBBBBBBBBAAAAAAA` |
| 3 | reserve 4 for C | 12 | 1 | - | (0,12) | `............CCCCBBBBBBBBBAAAAAAA` |
| 4 | free B | 16 | 1 | none | (0,12) (16,9) | `............CCCC.........AAAAAAA` |
| 5 | reserve 9 for D | 16 | 2 | - | (0,12) | `............CCCCDDDDDDDDDAAAAAAA` |
| 6 | reserve 11 for E | 1 | 1 | - | (0,1) | `.EEEEEEEEEEECCCCDDDDDDDDDAAAAAAA` |

After step 4 the areas are $(0, 12)$ and $(16, 9)$. First fit gives $D$ the area of 12 words and leaves 3 words, so the later request for 11 words fails, though 12 words are free in all. Best fit gives $D$ the area of 9 words, which fits exactly, and the area of 12 words stays whole for $E$. $\square$

*Explanation.* The rule that saves the large areas is not always better, and the rule that is simple and fast is not always worse. The book concludes that the simpler first fit can be recommended. Best fit tends to leave many very small areas, because each cut takes the tightest fit and the rest is a small piece.

**Definition C2.2.5.5 (the tolerance, TAOCP Section 2.5, step A4').** Let $c$ be a small positive constant. A reservation of $N$ words that finds an area of $s$ words with $s - N < c$ gives the whole area to the caller. The first word of each reserved block then keeps the SIZE of the block, so that a later liberation knows the true size.

Node: 2.5-def-tolerance · Lean: not yet stated

*Explanation.* An area of $N + 1$ words is a bad case for Algorithm A. A cut leaves an area of one word, which is nearly useless and which every later search must pass. The tolerance gives the one word to the caller instead. For an area of 9 words and a request of 8 words, with $c = 2$, the caller receives all 9 words and the area leaves the list. The book suggests values of $c$ from 8 to 10 and says that there is little theory behind this advice.

**Algorithm C2.2.5.6 (liberation with a sorted list, TAOCP Algorithm 2.5B).** The input is the address $p_0$ and the size $N$ of a reserved block. The list AVAIL is ordered and maximal. The output is a valid state in which the block is free, and in which the list is ordered and maximal.

Node: Algorithm 2.5B · Lean: not yet stated

*The idea.* Find the first entry $p$ that lies above $p_0$, and the entry $q$ just before it. Only these two can touch the block, since the list is ordered and maximal. If $p_0 + N = p$, the block and $p$ become one area. If $q + \mathrm{SIZE}(q) = p_0$, the block, or the area that it made with $p$, joins $q$. In the two other cases the block is a new entry.

*The steps.*

```text
B1: q := head.        (SIZE of the head is 0, and the head lies outside the pool)
B2: p := LINK(q).
    if p is not null and p < p0:  q := p;  go to B2.
B3: if p is not null and p0 + N = p:
        N := N + SIZE(p);   LINK(p0) := LINK(p).
    else
        LINK(p0) := p.
B4: if q + SIZE(q) = p0:
        SIZE(q) := SIZE(q) + N;   LINK(q) := LINK(p0).
    else
        LINK(q) := p0;   SIZE(p0) := N.
```

*Invariant.* At the start of each execution of B2, $q$ is the head or an entry with an address below $p_0$, and each entry from the front up to $q$ has an address below $p_0$. At the start of B3, $q < p_0 < p$ or $p$ is null, and $q$ is the last entry below $p_0$.

*Why it holds.* The first claim is obvious after B1, and B2 only moves $q$ to $p$ when $p < p_0$. When B2 leaves the loop, $p$ is null or $p > p_0$. The address $p_0$ cannot be in the list, because the block is reserved and the state is valid. The list is ordered, so $q$ is the last entry below $p_0$ and $p$ is the first one above it. After B3 and B4 the new area is the union of the block and of those neighbours that touch it. The block has no word in common with any entry, so the union is a set of consecutive words. Each of the two tests is the exact test for touching, since the entries below $p_0$ end at $q + \mathrm{SIZE}(q) - 1$ at most, and the entries above begin at $p$ at least. The entries before $q$ and after $p$ do not touch the block, because the list was maximal. So the new list is ordered. It is maximal. The entry below the new area is $q$ if the test of B4 failed, and then $q$ does not touch the block. If the test passed, it is the entry before $q$, and that entry did not touch $q$. The entry above the new area is handled in the same way with $p$.

*Stop.* B2 moves $q$ one entry forward in each execution. B3 and B4 are single steps.

*Cost.* The number of executions of B2 that examine an entry is the number of entries below $p_0$ and one more if an entry above exists. If the block lies at a random place in a list of $M$ entries, the search examines about half of the list. Exercise 11 shows a change, of the same kind as the next-fit rule, that cuts the search to about one third of the list on average.

*Run.* The 12-step run above has all four cases. The column Merge shows which neighbours joined the block. In step 6 the freed block $B = (16, 6)$ has the entry $(0, 1)$ below it, and nothing above it, and it touches neither. In step 7 the block $A = (22, 10)$ touches the area $(16, 6)$ that is directly below it, and it joins that area. The two others: in step 9 the block $C = (8, 8)$ ends at 15, and the area $(16, 11)$ begins at 16, so $C$ joins the area above it. Step 11 frees $E = (1, 3)$, which fills the gap between the areas $(0, 1)$ and $(4, 23)$, so it joins both, and the list has one area of 27 words.

| Case | Merge | Example | Before | After |
|---|---|---|---|---|
| neither neighbour touches | none | step 6, free $B$ | $(0,1)$ | $(0,1), (16,6)$ |
| the lower neighbour touches | lower | step 7, free $A$ | $(0,1), (16,6)$ | $(0,1), (16,16)$ |
| the upper neighbour touches | upper | step 9, free $C$ | $(0,1), (16,11)$ | $(0,1), (8,19)$ |
| both touch | both | step 11, free $E$ | $(0,1), (4,23)$ | $(0,27)$ |

The last step frees $F = (27, 5)$ and joins it to the area $(0, 27)$ below it. The pool is one area $(0, 32)$ again, which is the state at the start.

*Why the joining matters.* Suppose that Algorithm B only inserted the entries and never joined them. When the blocks $A$ to $E$ are all free, the list would have the six areas $(0, 1), (1, 3), (4, 4), (8, 8), (16, 6), (22, 10)$. None is larger than 10 words, so a request for 11 words would fail although all 32 words are free.

*A check.* A program ran 3000 random sequences of 40 steps on a pool of 40 words, with both rules for the reservations. After each step the state was valid, and the list was ordered and maximal.

**Analysis C2.2.5.7 (what the list costs, TAOCP Section 2.5).** Let $M$ be the number of entries of AVAIL. A first-fit reservation examines at most $M$ entries. A best-fit reservation examines $M$ entries unless an exact fit ends the search. A liberation with the sorted list examines the entries below the block, and one more, about $M/2$ of them for a block at a random place. The 12 steps of the run examine $7$ entries for 6 reservations and $10$ entries for 6 liberations, with $M \le 2$ at all times. In the next file the fifty percent rule says that, in a steady state, $M$ is about half of $pN$, where $N$ is the number of reserved blocks and $p$ the chance that a cut leaves an area. Then the list is long when many blocks are reserved, and each search takes time in proportion to the list.

Node: 2.5-anal-cost · Lean: not yet stated

### The exercises

The table has the exercises of Section 2.5 that concern the free list, the rules of choice and the sorted liberation. The Kind column is the kind that X1 gives to its solution, and the Markers column is as X1 gives it. The exercises for boundary tags, the buddy system and the analysis are in the next file.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.5-1 | 20 |  | K5 | not yet stated | X1, Exercise 2.5-1 |
| 2.5-2 | 23 | HM | K3 | not yet stated | X1, Exercise 2.5-2 |
| 2.5-3 | 40 |  | K8 | not yet stated | X1, Exercise 2.5-3 |
| 2.5-4 | 22 |  | K6 | not yet stated | X1, Exercise 2.5-4 |
| 2.5-5 | 18 | ▶ | K2 | not yet stated | X1, Exercise 2.5-5 |
| 2.5-6 | 23 | ▶ | K5 | not yet stated | X1, Exercise 2.5-6 |
| 2.5-7 | 10 |  | K3 | not yet stated | X1, Exercise 2.5-7 |
| 2.5-8 | 21 |  | K5 | not yet stated | X1, Exercise 2.5-8 |
| 2.5-9 | 26 | ▶ | informal | not yet stated | X1, Exercise 2.5-9 |
| 2.5-10 | 22 |  | K5 | not yet stated | X1, Exercise 2.5-10 |
| 2.5-11 | 25 | M | K7 | not yet stated | X1, Exercise 2.5-11 |
| 2.5-18 | 20 | ▶ | informal | not yet stated | X1, Exercise 2.5-18 |

Exercise 1 is the case of stack-like requests, where the whole scheme collapses into a stack. Exercises 4 and 5 are on the program for Algorithm A and on the tolerance $c$. Exercise 6 asks for the next-fit rule, in which the search starts where the last one ended. Exercises 7 to 9 are on best fit: a case where it wins, the change of Algorithm A, and a way to avoid the whole walk. Exercises 10 and 11 change Algorithm B. Exercise 18 compares two figures of the book that differ only in the rule of choice. Exercises 2 and 3 are on the choice of a fixed node size and on a simulation of the rules.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. A model of this section needs a pool as a function from addresses to owners, and a free list as a list of pairs. The definition of a valid state is then a statement about this function. The proofs of A and B are the statements that a cut and a join keep the state valid, ordered and maximal. No Mathlib name is claimed here.

### Notes and history

The text of the book chooses first fit over best fit, and it shows the pair of sequences with the areas 1300 and 1200. The sequences of this file are made up, and a program checked each table. The tolerance $c$ of Definition C2.2.5.5 and the boundary tags of the next file are the changes that make the allocation of a real system fast.
