---
title: Boundary tags and the buddy system
follows: "2.5"
nodes: [2.5-def-tags, Algorithm 2.5C, 2.5-def-buddy, Algorithm 2.5R, Algorithm 2.5S, 2.5-anal-compare]
sources: [Knu97]
reads_with: []
requires: [C2.2.3, C2.2.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Boundary tags and the buddy system

### Overview

Algorithm B of the first file finds the neighbours of a freed block by a search in a sorted list. This file shows two ways to find them in constant time. The first way puts a tag at each end of every block, so that the freed block can look at the words next to it, and it keeps the free blocks in a doubly linked list. This is Algorithm C. The second way limits the sizes to powers of 2, so that the address of the neighbour, the buddy, is a simple function of the address and of the size. These are Algorithms R and S. Both run by hand with a table of states, and a program checked every table.

### The ideas

**A free block can be found from the block next to it.** If every block has a tag in its first word and in its last word, then the word below a block is the last word of its lower neighbour, and the word above is the first word of its upper neighbour. The tag tells whether the neighbour is free. A free block keeps its size in both end words, so the freed block can go from the last word of a free neighbour to its first word.

**The free list is not ordered, and it must allow a removal from the middle.** The neighbour that joins the freed block is at any place in the list. A doubly linked list lets the program remove it in a fixed number of steps, with no search. The new area goes to the front of the list.

**The cost is two words for each block, and a larger minimum block.** Each block has a tag word at each end. A free block needs one word for each of its two links, so the smallest free block has 3 words. The overhead is small for large blocks and large for tiny ones.

**The buddy system trades space for a simple rule.** All blocks have the size $2^k$ and an address that is a multiple of $2^k$. A block of size $2^k$ at an address $x$ is one half of a block of size $2^{k+1}$, and the other half is its buddy. The program finds the buddy by one change of one bit of $x$. A request of $n$ words gets the block of size $2^k$ with $2^{k-1} < n \le 2^k$, so the block can be up to twice as large as the request.

**Free lists for each size.** The buddy system has one list for each $k$. A request for $2^k$ takes a block from the first non-empty list at $k$ or above, and it splits the block until the size is right. A liberation joins the block to its buddy while the buddy is free and has the same size.

### Definitions, results and proofs

**Definition C2.2.5.8 (blocks with boundary tags, TAOCP Section 2.5, formats (7) to (9)).** A block of $n$ words at the address $a$ has the words $a$ to $a + n - 1$. A *reserved* block holds, in its first word, the tag $+$ and the number $n$, and in its last word the tag $+$. The words between them belong to the program that owns the block. A *free* block holds the tag $-$ and the number $n$ in its first word and in its last word, the link NEXT to the next free block in its first word, and the link PREV to the previous free block in its second word. The free blocks form a circular list with a head. The word $-1$ below the pool and the word $W$ above it hold the tag $+$, so that the pool has no free neighbour at its ends. The state is *tagged* when each block has these words, and the lists NEXT and PREV agree: $\mathrm{PREV}(\mathrm{NEXT}(a)) = a = \mathrm{NEXT}(\mathrm{PREV}(a))$ for each free block $a$ and for the head. It is *maximal* when no two free blocks touch.

Node: 2.5-def-tags · Lean: not yet stated

*Explanation.* The sizes in this file count the two tag words. A request for $n$ words by the program asks for a block of $n + 2$ words, or the tolerance below gives a larger one. The first word of a reserved block also holds the size, so a liberation needs only the address of the block. The smallest free block has 3 words, one for each end and one in the middle for the two links, so a reservation that would leave a remainder of 1 or 2 words gives the whole area to the caller. Words 6 and 7 below are an example of a free block and its reserved neighbour: the lower block of 7 words has the words $(-, 7)$ at both ends, and the reserved block of 6 words that follows it has the word $(+, 6)$ at its start and $+$ at its end.

*Example.* The pool of 40 words below has the free blocks $(0, 7)$ and $(13, 20)$ and the reserved blocks $E = (7, 6)$ and $F = (33, 7)$. The picture shows the four end words of the blocks around $E$. A cell is a word, the sign is its tag, and the number is its size.

```text
word       0       6  7       12  13      32  33
         -,7 ... -,7  +,6 ... +  -,20 ... -,20  +,7 ... +
         [ free (0,7) ][ E reserved ][  free (13,20)  ][ F ]
```

### Algorithms and programs

**Algorithm C2.2.5.9 (liberation with boundary tags, TAOCP Algorithm 2.5C).** The input is the address $p_0$ of a reserved block of a tagged and maximal state. The output is a tagged and maximal state in which the block is free, and in which the block has joined each free neighbour.

Node: Algorithm 2.5C · Lean: not yet stated

*The idea.* Read the tag of the word below the block. If it is $-$, the word holds the size of the lower neighbour, and the neighbour begins that many words below. Take the neighbour out of the list and join it to the block. Do the same above the block, where the tag is the first word of the upper neighbour. Then write the end words of the new block and put it at the front of the list.

*The steps.* The operation "remove $b$" is $x := \mathrm{NEXT}(b)$, $y := \mathrm{PREV}(b)$, $\mathrm{PREV}(x) := y$, $\mathrm{NEXT}(y) := x$.

```text
C1: if TAG(p0 - 1) = '+': go to C3.
C2: p := p0 - SIZE(p0 - 1).      (the start of the free block below)
    remove p.   SIZE(p) := SIZE(p) + SIZE(p0).   p0 := p.
C3: u := p0 + SIZE(p0).          (the first word above the block)
    if TAG(u) = '+': go to C5.
C4: remove u.   SIZE(p0) := SIZE(p0) + SIZE(u).
C5: n := SIZE(p0).   TAG(p0) := TAG(p0 + n - 1) := '-'.
    SIZE(p0 + n - 1) := n.
    put p0 at the front of the list.
```

*Invariant.* At the start of C1 the state is tagged and maximal, and the block at $p_0$ is reserved. After C2 and C4 the block of $p_0$, with its size, is the union of the old block and of the neighbours that were free, and all of them are out of the list. At the start of C5, the words of the new block are in no free list and in no other block.

*Why it holds.* The word $p_0 - 1$ is the last word of the block just below, or it is the word $-1$ with the tag $+$. In a tagged state the last word of a free block holds $-$ and the size. So $p_0 - \mathrm{SIZE}(p_0 - 1)$ is the first word of this block, and C1 tests exactly whether the lower neighbour is free. The same holds above the block, where $u$ is the first word of the upper neighbour or it is the word $W$ with the tag $+$. Each removal keeps PREV and NEXT consistent. At most one free block lies directly below, and at most one directly above, because the old state was maximal. So after C5 the new block touches no free block, the end words are right, and the list has the new block once. The state is maximal and tagged again.

*Stop.* The algorithm has no loop, and it takes at most two removals and one insertion.

*Cost.* The number of steps is fixed. A removal makes 2 assignments to links, and an insertion makes 4, so a liberation makes at most $2 + 2 + 4 = 8$ link changes, and no step depends on the number of free blocks. Compare Algorithm B, whose search grows with the length of the list.

*A reservation for this layout.* The first-fit reservation of Algorithm A works on the list NEXT, with these changes (the book asks for them in Exercise 12). The search follows NEXT from the head until the head is reached again. If the free block of $s$ words has $s - n \ge 3$, the block of $n$ words is cut from its top, the free block keeps its address, and its end words and sizes are rewritten. If $s - n < 3$, the block is removed from the list and the whole $s$ words are reserved. The tolerance of the first file is thus 3 here, and it is no longer a choice. The check in the run below shows both cases: a request of 8 words on an area of 10 words gives all 10, and a request of 7 words on the same area gives the top 7 words.

*Run.* The pool has 40 words, and the free list starts as the block $(0, 40)$. The table shows 12 steps. In a reservation, Address is the address that the cut returns, and Searched is the number of free blocks examined. In a liberation, Address is the address of the block that the program frees, and the list does not need a search. The column AVAIL shows the list from the front, so that its order shows how the new blocks go to the front. The sizes count the tag words.

| Step | Request | Address | Searched | Merge | AVAIL after the step, front first (address, size) | Memory, words 0 to 39 |
|---|---|---|---|---|---|---|
| 1 | reserve 8 for A | 32 | 1 | - | (0,32) | `................................AAAAAAAA` |
| 2 | reserve 6 for B | 26 | 1 | - | (0,26) | `..........................BBBBBBAAAAAAAA` |
| 3 | reserve 8 for C | 18 | 1 | - | (0,18) | `..................CCCCCCCCBBBBBBAAAAAAAA` |
| 4 | reserve 5 for D | 13 | 1 | - | (0,13) | `.............DDDDDCCCCCCCCBBBBBBAAAAAAAA` |
| 5 | reserve 6 for E | 7 | 1 | - | (0,7) | `.......EEEEEEDDDDDCCCCCCCCBBBBBBAAAAAAAA` |
| 6 | free B | 26 | 0 | none | (26,6) (0,7) | `.......EEEEEEDDDDDCCCCCCCC......AAAAAAAA` |
| 7 | free A | 32 | 0 | lower | (26,14) (0,7) | `.......EEEEEEDDDDDCCCCCCCC..............` |
| 8 | reserve 7 for F | 33 | 1 | - | (26,7) (0,7) | `.......EEEEEEDDDDDCCCCCCCC.......FFFFFFF` |
| 9 | free C | 18 | 0 | upper | (18,15) (0,7) | `.......EEEEEEDDDDD...............FFFFFFF` |
| 10 | free D | 13 | 0 | upper | (13,20) (0,7) | `.......EEEEEE....................FFFFFFF` |
| 11 | free E | 7 | 0 | both | (0,33) | `.................................FFFFFFF` |
| 12 | free F | 33 | 0 | lower | (0,40) | `........................................` |

*The step with both neighbours.* In step 11 the program frees $E$, the block $(7, 6)$. C1 reads word 6, which holds $(-, 7)$, and so C2 takes $p = 7 - 7 = 0$, and the free block $(0, 7)$ leaves the list. C3 reads word 13, which holds the tag $-$, so C4 removes the block $(13, 20)$. The new block has $7 + 6 + 20 = 33$ words. C5 writes $(-, 33)$ in words 0 and 32, and the list holds $(0, 33)$ alone. The words that were end words inside the new block keep their values, but nothing reads them. The table shows the words that matter before and after the step.

| Word | 0 | 6 | 7 | 12 | 13 | 32 |
|---|---|---|---|---|---|---|
| before step 11 | $(-, 7)$ | $(-, 7)$ | $(+, 6)$ | $+$ | $(-, 20)$ | $(-, 20)$ |
| after step 11 | $(-, 33)$ | not read | not read | not read | not read | $(-, 33)$ |

The sequence of the cases is: step 6 (none: no neighbour is free), step 7 (lower), step 9 (upper), step 11 (both). Steps 7 and 12 join the block to the free block below. The block of step 7 ends at the top of the pool, and its upper neighbour is the sentinel word 40 with the tag $+$, so the step reads no word outside the pool. The order of the list is not the order of the addresses. In step 8 the request for 7 words finds $(26, 14)$ first, because the block of step 7 went to the front, and the small block $(0, 7)$ is examined only if the first is too small.

*A check.* A program ran the run above with a check of the state after each step: the tags, the sizes at both ends, PREV and NEXT, the owner of each word, and the maximal condition. It also ran the two reservations of the tolerance.

**Definition C2.2.5.10 (the buddy system, TAOCP Section 2.5, formulas (10) to (14)).** The pool has $2^m$ words with the addresses $0$ to $2^m - 1$. A *block of order $k$* has $2^k$ words and an address that is a multiple of $2^k$. The *buddy* of a block of order $k$ at the address $x$ is the block of order $k$ at the address $\mathrm{buddy}_k(x) = x \oplus 2^k$, that is, $x + 2^k$ if $x \bmod 2^{k+1} = 0$, and $x - 2^k$ otherwise, where $\oplus$ is the exclusive or of the two binary numbers. The state of the system has a list AVAIL$[k]$ of free blocks of order $k$ for $0 \le k \le m$, and each free block has a tag 1 and its order $k$ in its first word. The first word of each reserved block has the tag 0. The state is *valid* when each word is in exactly one block, free or reserved, each block has the right alignment, and no two free blocks of one order are buddies of each other.

Node: 2.5-def-buddy · Lean: not yet stated

*Explanation.* The block of order $k$ at $x$ and its buddy are the two halves of the block of order $k + 1$ at $\min(x, x \oplus 2^k)$. The buddy of the block of 8 words at the binary address $10110000$ is the block at $10111000$, and the two addresses differ in the bit of weight 8 only. The condition on buddies is the analogue of maximality: two free buddies would be one free block of the next order that the program did not join. The initial state has one free block of order $m$ at the address 0. The book makes the lists doubly linked so that a block can leave a list in constant time. The program that checked this chapter used a queue for each order, with a new free block put at the back, and a reservation takes the front block, the oldest.

*Example.* In a pool of 32 words ($m = 5$) the blocks of order 2 are at the addresses $0, 4, 8, \ldots, 28$. The buddy of the block at 8 is the block at 12, the buddy of the block at 12 is the block at 8, and the buddy of the block at 24 and order 3 is the block at 16. A block of order 5 has no buddy, since it is the whole pool.

**Algorithm C2.2.5.11 (reservation in the buddy system, TAOCP Algorithm 2.5R).** The input is an order $k$ with $0 \le k \le m$. The output is the address of a new reserved block of order $k$, or failure.

Node: Algorithm 2.5R · Lean: not yet stated

*The idea.* Find the smallest order $j \ge k$ with a free block. Take the block from its list. While $j > k$, split the block: keep the lower half, and put the upper half on the list of order $j - 1$. The list of that order is empty at that time, because $j$ was the smallest order with a free block.

*The steps.*

```text
R1: j := the least j with k <= j <= m and AVAIL[j] not empty.
    if there is none: stop with failure.
R2: L := the front block of AVAIL[j].   remove it.   TAG(L) := 0.
R3: if j = k: stop with the address L.
R4: j := j - 1.   P := L + 2^j.
    TAG(P) := 1.   ORDER(P) := j.   put P on AVAIL[j].
    go to R3.
```

*Invariant.* At the start of R3, the block of order $j$ at $L$ is reserved (so tag 0), it is out of all lists, and the state is valid if this block is counted as a reserved block of order $j$. Each pass of R4 replaces it by the block of order $j - 1$ at $L$ and the free block of order $j - 1$ at $L + 2^{j-1}$.

*Why it holds.* R2 takes a block of order $j$ out of a list, so it was free. After the split, the two halves are blocks of order $j - 1$ with the right alignment, since $L$ is a multiple of $2^j$ and so of $2^{j-1}$, and $L + 2^{j-1}$ is a multiple of $2^{j-1}$. The new free half is the buddy of the half that stays, and that half is not free, so no two free buddies of order $j - 1$ exist. No word is lost, and none has two owners. A split of the block of order $j$ into two halves does not change the other blocks.

*Stop.* Each pass of R4 lowers $j$ by 1, and $j = k$ is reached after at most $m - k$ passes.

*Cost.* A reservation makes $j - k$ splits, and the search for the list is a loop on at most $m + 1$ heads.

**Algorithm C2.2.5.12 (liberation in the buddy system, TAOCP Algorithm 2.5S).** The input is the address $L$ and the order $k$ of a reserved block. The output is a valid state with the block freed and joined to every free buddy.

Node: Algorithm 2.5S · Lean: not yet stated

*The idea.* Look at the first word of the buddy. The buddy can be joined only if it is the first word of a free block of the same order. If the buddy is free but split into smaller blocks, its first word is the first word of a free block of smaller order, and the test on the order catches this case. Join and repeat with the block that is one order larger.

*The steps.*

```text
S1: P := L xor 2^k.
    if k = m, or TAG(P) = 0, or (TAG(P) = 1 and ORDER(P) != k): go to S3.
S2: remove P from AVAIL[k].
    k := k + 1.   L := min(L, P).   go to S1.
S3: TAG(L) := 1.   ORDER(L) := k.   put L on AVAIL[k].
```

*Invariant.* At the start of S1, the block of order $k$ at $L$ is in no list, and all the words of the pool are in the blocks of the lists, the reserved blocks, and this block. At the start of S3, the buddy of this block is not a free block of order $k$.

*Why it holds.* The buddy of the block of order $k$ is a region of $2^k$ words with an aligned start, and its first word $P$ is the first word of a block. That block is reserved (tag 0), or it is free (tag 1) of order $k$ or of smaller order. It cannot have a larger order. If $P > L$, the address $P$ is not a multiple of $2^{k+1}$, so no block of order above $k$ begins there. If $P < L$, a block of order above $k$ at $P$ would contain the words of the block at $L$. If it is free of order $k$, the two buddies are the two halves of the block of order $k + 1$ at $\min(L, P)$, and S2 joins them. If it is free of smaller order, the region is split, and the buddy is not whole. Otherwise it is reserved. In both of these cases the block at $L$ goes to the list. When $k = m$ the block is the whole pool. The test that S1 makes is exactly the condition for the join, and S3 makes a state with no two free buddies, because the join repeated until the test fails.

*Stop.* Each S2 raises $k$ by 1, and $k = m$ ends the loop.

*Cost.* A liberation makes at most $m - k$ joins. The test and the address of the buddy take one exclusive or.

*Run.* The pool has $2^5 = 32$ words. The table shows 10 steps with the requests in words. A request of $n$ words has the order $k$ with $2^{k-1} < n \le 2^k$. In a reservation, the column Splits lists the free halves put on the lists, with size and address. In a liberation, the column Merges lists the buddies that were taken off the lists, with size and address. The lists show the blocks of each size in the order in which a reservation takes them, oldest first. A program checked the table.

| Step | Request | Size $2^k$ | Address | Splits | Merges | AVAIL lists after the step, oldest first | Memory, words 0 to 31 |
|---|---|---|---|---|---|---|---|
| 1 | reserve 5 for A | 8 | 0 | 16 at 16, 8 at 8 | - | 8: 8; 16: 16 | `AAAAAAAA........................` |
| 2 | reserve 3 for B | 4 | 8 | 4 at 12 | - | 4: 12; 16: 16 | `AAAAAAAABBBB....................` |
| 3 | reserve 2 for C | 2 | 12 | 2 at 14 | - | 2: 14; 16: 16 | `AAAAAAAABBBBCC..................` |
| 4 | reserve 7 for D | 8 | 16 | 8 at 24 | - | 2: 14; 8: 24 | `AAAAAAAABBBBCC..DDDDDDDD........` |
| 5 | free B | 4 | 8 | - | - | 2: 14; 4: 8; 8: 24 | `AAAAAAAA....CC..DDDDDDDD........` |
| 6 | free C | 2 | 12 | - | 2 at 14, 4 at 8 | 8: 24 8 | `AAAAAAAA........DDDDDDDD........` |
| 7 | reserve 1 for E | 1 | 24 | 4 at 28, 2 at 26, 1 at 25 | - | 1: 25; 2: 26; 4: 28; 8: 8 | `AAAAAAAA........DDDDDDDDE.......` |
| 8 | free A | 8 | 0 | - | 8 at 8 | 1: 25; 2: 26; 4: 28; 16: 0 | `................DDDDDDDDE.......` |
| 9 | free D | 8 | 16 | - | - | 1: 25; 2: 26; 4: 28; 8: 16; 16: 0 | `........................E.......` |
| 10 | free E | 1 | 24 | - | 1 at 25, 2 at 26, 4 at 28, 8 at 16, 16 at 0 | 32: 0 | `................................` |

Look at some steps. Step 1 asks for 5 words, so $k = 3$ and the first free block is the whole pool of order 5. R4 runs twice. It cuts the pool into $0$ to $15$ and $16$ to $31$ and keeps the first half, and then cuts it into $0$ to $7$ and $8$ to $15$. Step 6 frees $C$, the block of 2 words at 12. Its buddy is at 14, free and of order 1, so it joins. The new block of order 2 at 12 has the buddy at 8, free and of order 2, so it joins again, and the new block of order 3 at 8 has the buddy at 0. That is $A$, which is reserved, and the loop ends there. The list of order 3 has $24$ and $8$, and a reservation of 8 words would now take 24 first. Step 10 frees the last block, and the five joins make the whole pool one free block of order 5 again.

The five requests of the run ask for $5 + 3 + 2 + 7 = 17$ words, and the blocks that serve them have $8 + 4 + 2 + 8 = 22$ words. The 5 extra words are the price of the sizes $2^k$. The run makes 8 splits and 8 merges in all.

**Analysis C2.2.5.13 (comparing the methods, TAOCP Section 2.5, the end of the discussion of the buddy system).** In the sorted list of Algorithm B a liberation costs a search of about half the list. With boundary tags it costs 8 link changes at most. In the buddy system it costs at most $m - k$ joins, with one exclusive or in each, and a reservation costs at most $m - k$ splits. The buddy system has no end tags and one tag bit in each block, but a block can be twice as large as the request. The loss in space can be large. A request just above a power of 2 gets nearly twice its size. In the worst case over all sequences, the pool needs about $1 + r/2$ times the space in use, and it never needs more than $r + 1$ times, where $2^r$ is the largest size (Exercise 41).

Node: 2.5-anal-compare · Lean: not yet stated

### The exercises

The table has the exercises of Section 2.5 for boundary tags and for the buddy system, and two open problems. The Kind column is the kind that X1 gives to its solution, and the Markers column is as X1 gives it.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.5-12 | 20 | ▶ | K5 | not yet stated | X1, Exercise 2.5-12 |
| 2.5-13 | 21 |  | K6 | not yet stated | X1, Exercise 2.5-13 |
| 2.5-14 | 21 |  | informal | not yet stated | X1, Exercise 2.5-14 |
| 2.5-15 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.5-15 |
| 2.5-16 | 24 |  | K6 | not yet stated | X1, Exercise 2.5-16 |
| 2.5-17 | 10 |  | K3 | not yet stated | X1, Exercise 2.5-17 |
| 2.5-19 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.5-19 |
| 2.5-20 | 0 |  | informal | not yet stated | X1, Exercise 2.5-20 |
| 2.5-21 | 25 | HM | K4 | not yet stated | X1, Exercise 2.5-21 |
| 2.5-22 | 21 | ▶ | informal | not yet stated | X1, Exercise 2.5-22 |
| 2.5-23 | 5 |  | K8 | not yet stated | X1, Exercise 2.5-23 |
| 2.5-24 | 20 |  | K2 | not yet stated | X1, Exercise 2.5-24 |
| 2.5-25 | 22 | ▶ | informal | not yet stated | X1, Exercise 2.5-25 |
| 2.5-26 | 21 | ▶ | K5 | not yet stated | X1, Exercise 2.5-26 |
| 2.5-27 | 24 |  | K6 | not yet stated | X1, Exercise 2.5-27 |
| 2.5-28 | 25 |  | K6 | not yet stated | X1, Exercise 2.5-28 |
| 2.5-29 | 20 |  | K2 | not yet stated | X1, Exercise 2.5-29 |
| 2.5-30 | 48 | M | K9 | not yet stated | X1, Exercise 2.5-30 |
| 2.5-31 | 40 | M | K5 | not yet stated | X1, Exercise 2.5-31 |

Exercises 12 to 17 are on boundary tags: the reservation for the layout (Exercise 12, checked above), the MIX programs, the effect of a missing size field, a faster Algorithm C, and the head of an empty list. Exercise 19 asks for a layout with only one bit of overhead for each block. Exercises 20 to 29 are on the buddy system: the doubly linked lists, the waste of space, the address of the buddy, the whole pool as one block, a pool of a size other than $2^m$, the MIX program, the exclusive or, and the tag of a reserved block. Exercises 30 and 31 are open problems: an analysis of Algorithms R and S, and a system with Fibonacci sizes.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. The address of the buddy is a statement on binary numbers, and a Lean text would state the equality of $x \oplus 2^k$ with the two-case formula on the multiples of $2^k$, which `Nat.xor` and `Nat.testBit` express. No Mathlib name is claimed here.

### Notes and history

The book gives boundary tags as the way to make a liberation take a fixed time, and the buddy system as the way for binary computers to make both operations quick. The pool, the requests, and the tables of this file are made up, and a program ran each of them. The layout with one bit of overhead for each block is the subject of Exercise 19.
