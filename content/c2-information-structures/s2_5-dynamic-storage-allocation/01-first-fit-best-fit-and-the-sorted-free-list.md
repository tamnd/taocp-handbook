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

With nodes of one size, a free node is as good as any other. A request for $N$ words side by side is different: the free words may lie in many pieces, none of them large enough, and which piece to cut from becomes a question with consequences. Every allocator must answer two questions. Which free area serves a request? And when a block comes back, how does the allocator avoid leaving two free areas side by side that could have been one? Algorithm A answers the first with the first-fit rule, and best fit is its rival; Algorithm B answers the second by gluing the returned block to its free neighbours. A pool of 32 words is enough to watch both algorithms run, and to see that neither rule of choice is always the better one.

### The ideas

The pool is a row of words with addresses $0$ to $W-1$, and each word belongs either to a reserved block or to a free area. The free areas form a linked list called AVAIL, and an area stores its SIZE and its LINK in its own first word, so the list costs no memory beyond the free words themselves. A reserved block is outside the list, and its owner may use every word of it.

Several areas may be large enough for a request. First fit takes the first one on the list; best fit takes the smallest one that is large enough. Best fit sounds more careful, since it saves the large areas for large requests, but it pays for the care with a longer search, and short request sequences exist on which each rule beats the other.

Once an area is chosen, Algorithm A cuts the block from its top. The area then keeps its address and only its SIZE shrinks, so its place in an address-ordered list does not change; if the cut takes the whole area, the area leaves the list.

The return of a block needs more thought, because two free areas that touch are really one large area that the program does not know about. If they are never joined, a request for a large block can fail although the words are free. In a list sorted by address, the only entries that can touch a freed block are the entry just before its place and the entry just after it, and Algorithm B tests exactly these two.

The price is the search: a reservation walks over areas of the list until one fits, and a liberation walks over every entry below the freed block. Boundary tags and the buddy system, which come next, are two ways to remove it.

### Definitions, results and proofs

A rule for cutting blocks is only as good as the state it works on, so the first task is to say what a legitimate state of the pool is.

**Definition C2.2.5.1 (the pool and the free list, TAOCP Section 2.5, the free list of Algorithm A).** The pool has the addresses $0, 1, \ldots, W - 1$. A *free area* is a pair $(a, s)$ of an address and a size with $s \ge 1$, and it stands for the words $a, a + 1, \ldots, a + s - 1$. The list AVAIL is a list of free areas, and each entry holds its own SIZE and the LINK to the next entry in its first word. The list is *ordered* when the addresses grow along the list. It is *maximal* when no two entries touch, that is, $a + s < a'$ for each entry $(a, s)$ and the entry $(a', s')$ after it. A *reserved block* is a pair $(a, n)$ in the same way. The state is *valid* when each word of the pool is in exactly one entry of AVAIL or in exactly one reserved block.

Node: 2.5-(1) · Lean: not yet stated

Validity says that no word is lost and no word has two owners; maximality is what the liberation aims at, because when no two entries touch, each entry is as large as it can be. The list head is a cell outside the pool, with SIZE $= 0$ and a LINK to the first entry. An area of one word is a special case, since its single word must hold both fields.

Take a pool of 32 words with the reserved blocks $E = (1, 3)$, $D = (4, 4)$, $C = (8, 8)$ and $A = (22, 10)$. The words 0 and 16 to 21 are free, and the valid, ordered and maximal list is $(0, 1), (16, 6)$. The picture shows one letter for each reserved word and a dot for each free word.

```text
address  0         1         2         3
         01234567890123456789012345678901
pool     .EEEDDDDCCCCCCCC......AAAAAAAAAA

AVAIL -> (0,1) -> (16,6) -> end
```

### Algorithms and programs

First fit is the simplest rule: walk down the list and stop at the first area that is large enough.

**Algorithm C2.2.5.2 (first fit, TAOCP Algorithm 2.5A).** The input is a size $N \ge 1$ and the list AVAIL. The output is the address of a new reserved block of $N$ words, or failure when no area has $N$ words. The words of the block leave the free list.

Node: Algorithm 2.5A · Lean: not yet stated

The algorithm walks along the list from the front, stops at the first area with at least $N$ words, and cuts the block from the top of that area, so that the area keeps its address. The pointer $q$ is the entry before $p$ and starts at the list head.

```text
A1: q := head.
A2: p := LINK(q).   if p = null stop with failure.
A3: if SIZE(p) < N:  q := p;  go to A2.
A4: k := SIZE(p) - N.
    if k = 0:  LINK(q) := LINK(p)   (the area is used up)
    else       SIZE(p) := k.
    stop with the address p + k.
```

Correctness rests on one invariant of the loop: at the start of each execution of A2, the entry $q$ is the head or an entry of the list, $p$ is the entry after $q$, and each entry from the front of the list up to and including $q$ has a SIZE less than $N$; throughout, the state is the state before the call. After A1 the entries up to $q$ are only the head, so the claim about SIZE is empty. A3 moves $q$ to $p$ only when $\mathrm{SIZE}(p) < N$, so the claim holds again for the new $q$. When A3 does not move, $p$ is the first entry with SIZE at least $N$, because all entries before it are smaller.

It remains to see that A4 leaves a valid state. It gives the top $N$ words of the area $(p, s)$ to the new block. The area becomes $(p, s - N)$ with the words $p$ to $p + k - 1$, and the new block has the words $p + k$ to $p + s - 1$, so the two parts do not overlap and together cover the old area. If $k = 0$ nothing is left and the entry leaves the list; every other entry is unchanged. The list stays ordered because the address of $p$ is the same, and it stays maximal because $(p, k)$ lies inside $(p, s)$ and so touches no entry that $(p, s)$ did not touch. At the end of A4 the reserved blocks are those of the start together with the new block $(p + k, N)$.

Each pass of A2 and A3 moves $q$ one entry forward and the list is finite, so the algorithm stops after at most $M + 1$ executions of A2, where $M$ is the number of entries. The cost is the number of entries examined: $1$ when the first area is large enough, at most $M$ for a success, and exactly $M$ for a failure.

The table runs the algorithm, together with Algorithm B below, on a pool of 32 words that starts as the single area $(0, 32)$. In a reservation, Address is the address that A4 returns; in a liberation it is the address of the freed block. Visits counts the entries that A2 or B2 examined, and Merge tells which neighbours of a freed block joined it. The pool uses the names of the example above, with $F$ as a new block.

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

Step 8 shows a weakness of first fit. After step 7 the list is $(0, 1), (16, 16)$, and the request for 5 words must walk past the area of one word before it reaches the area $(16, 16)$, from which it takes the top five words; that area keeps its address 16 and its size falls from 16 to 11. In a long run, small areas gather at the front of the list and every search passes them again. The next-fit rule of Exercise 6 is aimed at this. In the whole run, the 6 reservations make $7$ visits and the 6 liberations make $10$.

First fit takes what is first; the rival rule insists on the tightest fit.

**Definition C2.2.5.3 (best fit, TAOCP Section 2.5).** The *best-fit* rule chooses, among the areas with $\mathrm{SIZE} \ge N$, one with the least SIZE. The first of them on the list is taken if two have the same size.

Node: 2.5-def-bestfit · Lean: not yet stated

A small change turns Algorithm A into best fit. The walk covers the whole list and remembers the smallest entry that is large enough, together with the entry before it, and the cut is made after the walk. The walk can stop early on an entry of exactly $N$ words, since no area can be better. The runs below use this version. A best-fit reservation looks at all $M$ entries in a failure and in most successes, whereas first fit stops at the first success, so best fit costs more time for each request and has to win it back in the use of memory. It does not always do so.

**Theorem C2.2.5.4 (neither rule always wins, TAOCP Section 2.5, example (1) and Exercise 7).** There are two request sequences on the same pool such that first fit serves all the requests and best fit fails, and the other way round.

Node: 2.5-res-neither · Lean: not yet stated

*Proof.* A sequence of requests on a pool of fixed size is a finite computation, so the two runs below prove the statement. Each uses a pool of 32 words. The idea in both is to create two free areas and then make a request that goes to a different area under each rule, so that one rule leaves the pieces that suit the later requests and the other does not.

For the first sequence, reserve 11 for $A$, reserve 7 for $B$, free $A$, then reserve 7 for $C$, 9 for $D$ and 7 for $E$. The first table is first fit, the second is best fit.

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

After step 3 the areas are $(0, 14)$ and $(21, 11)$. First fit puts $C$ into the area of 14 words, which leaves $(0, 7)$ and $(21, 11)$, and then 9 words and 7 words fit in the two parts. Best fit puts $C$ into the smaller area of 11 words, which leaves $(0, 14)$ and $(21, 4)$; then $D$ takes 9 of the 14 words, and the 5 words that remain are too few for $E$. Altogether 9 words are free when the request for 7 fails, but they lie in two pieces.

For the second sequence, reserve 7 for $A$, 9 for $B$, 4 for $C$, free $B$, then reserve 9 for $D$ and 11 for $E$. Here best fit succeeds.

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

After step 4 the areas are $(0, 12)$ and $(16, 9)$. First fit gives $D$ the area of 12 words and leaves 3, so the later request for 11 words fails although 12 words are free. Best fit gives $D$ the area of 9 words, which fits exactly, and the area of 12 words stays whole for $E$. $\square$

So the rule that protects the large areas is not always better, and the simple and fast rule is not always worse. The book recommends the simpler first fit, and one reason is visible in the proof: best fit cuts every block from the tightest area, so it tends to leave behind many small remainders, which are too small to serve anyone and which every later search must pass. A small remainder is exactly what the next definition prevents.

**Definition C2.2.5.5 (the tolerance, TAOCP Section 2.5, step A4').** Let $c$ be a small positive constant. A reservation of $N$ words that finds an area of $s$ words with $s - N < c$ gives the whole area to the caller. The first word of each reserved block then keeps the SIZE of the block, so that a later liberation knows the true size.

Node: 2.5-def-tolerance · Lean: not yet stated

An area of $N + 1$ words is the worst case for Algorithm A, because the cut leaves an area of a single word; the tolerance gives that word to the caller instead. For an area of 9 words and a request of 8, with $c = 2$, the caller receives all 9 words and the area leaves the list. The book suggests values of $c$ from 8 to 10 and says that there is little theory behind this advice.

That settles the choice of an area; the second question is the return of a block, and there the order of the list by address does the work, because it puts the only two possible neighbours of a freed block next to its place in the list.

**Algorithm C2.2.5.6 (liberation with a sorted list, TAOCP Algorithm 2.5B).** The input is the address $p_0$ and the size $N$ of a reserved block. The list AVAIL is ordered and maximal. The output is a valid state in which the block is free, and in which the list is ordered and maximal.

Node: Algorithm 2.5B · Lean: not yet stated

The algorithm finds the first entry $p$ that lies above $p_0$, and the entry $q$ just before it; these are the two candidates. If $p_0 + N = p$, the block and $p$ become one area; if $q + \mathrm{SIZE}(q) = p_0$, the block, or the area that it made with $p$, joins $q$. In the two other cases the block becomes a new entry.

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

At the start of each execution of B2, $q$ is the head or an entry with an address below $p_0$, and each entry from the front up to $q$ has an address below $p_0$. This is clear after B1, and B2 moves $q$ to $p$ only when $p < p_0$. When B2 leaves the loop, $p$ is null or $p > p_0$; the address $p_0$ itself is not in the list, because the block is reserved and the state is valid. Since the list is ordered, $q$ is the last entry below $p_0$ and $p$ is the first one above it.

After B3 and B4 the new area is the union of the block and those neighbours that touch it. The block has no word in common with any entry, so the union is a set of consecutive words. Each of the two tests is the exact test for touching, since the entries below $p_0$ end at $q + \mathrm{SIZE}(q) - 1$ at most, and the entries above begin at $p$ at least. The entries before $q$ and after $p$ do not touch the block, because the list was maximal. So the new list is ordered, and it is maximal as well. Below the new area is $q$ if the test of B4 failed, and then $q$ does not touch the block; if the test passed, it is the entry before $q$, and that entry did not touch $q$. The entry above the new area is handled in the same way with $p$.

B2 moves $q$ one entry forward in each execution, and B3 and B4 are single steps, so the algorithm stops. B2 examines every entry below $p_0$ and one more if an entry above exists; for a block at a random place in a list of $M$ entries, that is about half of the list. Exercise 11 shows a change, of the same kind as the next-fit rule, that cuts the search to about one third of the list on average.

The 12-step run above contains all four cases of a liberation, and the column Merge names which neighbours joined the block. In step 6 the freed block $B = (16, 6)$ has the entry $(0, 1)$ below it and nothing above it, and it touches neither. In step 7 the block $A = (22, 10)$ touches the area $(16, 6)$ directly below it, and joins it. In step 9 the block $C = (8, 8)$ ends at 15 and the area $(16, 11)$ begins at 16, so $C$ joins the area above it. Step 11 frees $E = (1, 3)$, which fills the gap between the areas $(0, 1)$ and $(4, 23)$, so it joins both and the list has one area of 27 words.

| Case | Merge | Example | Before | After |
|---|---|---|---|---|
| neither neighbour touches | none | step 6, free $B$ | $(0,1)$ | $(0,1), (16,6)$ |
| the lower neighbour touches | lower | step 7, free $A$ | $(0,1), (16,6)$ | $(0,1), (16,16)$ |
| the upper neighbour touches | upper | step 9, free $C$ | $(0,1), (16,11)$ | $(0,1), (8,19)$ |
| both touch | both | step 11, free $E$ | $(0,1), (4,23)$ | $(0,27)$ |

The last step frees $F = (27, 5)$ and joins it to the area $(0, 27)$ below it, so the pool is one area $(0, 32)$ again, as at the start.

To see what the joining is worth, suppose that Algorithm B only inserted entries and never joined them. When the blocks $A$ to $E$ of the example are all free, the list would hold the six areas $(0, 1), (1, 3), (4, 4), (8, 8), (16, 6), (22, 10)$. None is larger than 10 words, so a request for 11 words would fail although all 32 words are free.

The proofs cover every case, and a random test agrees with them: in 3000 random sequences of 40 steps on a pool of 40 words, with first fit and with best fit for the reservations, every state after every step is valid, ordered and maximal.

**Analysis C2.2.5.7 (what the list costs, TAOCP Section 2.5).** Let $M$ be the number of entries of AVAIL. A first-fit reservation examines at most $M$ entries. A best-fit reservation examines $M$ entries unless an exact fit ends the search. A liberation with the sorted list examines the entries below the block, and one more, which is about $M/2$ entries for a block at a random place. The 12 steps of the run examine $7$ entries for 6 reservations and $10$ entries for 6 liberations, with $M \le 2$ at all times. The fifty percent rule of Section 2.5 says that, in a steady state, $M$ is about half of $pN$, where $N$ is the number of reserved blocks and $p$ the chance that a cut leaves an area. So the list is long when many blocks are reserved, and each search takes time in proportion to the list.

Node: 2.5-anal-cost · Lean: not yet stated

### The exercises

Exercise 1 is the case of stack-like requests, where the whole scheme collapses into a stack, and Exercises 5 and 7, both short, are good first tests of the ideas above: the tolerance $c$ and a case where best fit wins. Exercise 4 asks for the program of Algorithm A, and Exercise 6 for the next-fit rule, in which a search starts where the last one ended. Exercises 8 and 9 stay with best fit: the change of Algorithm A, and a way to avoid the whole walk. Exercises 10 and 11 change Algorithm B, and Exercise 18 compares two figures that differ only in the rule of choice. Exercises 2 and 3 lead further, to the choice of a fixed node size and to a simulation of the rules, and Exercise 3, rated 40, is a project.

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

### Lean

Nothing here is formalized in Lean. A formal model would take the pool as a function from addresses to owners and AVAIL as a list of pairs, so that validity becomes a statement about this function. The correctness of Algorithms A and B would then say that a cut and a join preserve a valid, ordered and maximal state, a finite case analysis like the one in the proofs above. The comparison of first fit with best fit and the counts of visits would need a model of the whole run, not only of one step.

### Notes and history

The book prefers first fit to best fit, and shows its pair of request sequences on areas of 1300 and 1200 words. The sequences here are smaller and invented, so that each run fits in a table. The tolerance $c$ of Definition C2.2.5.5 and the boundary tags of Algorithm 2.5C are the changes that make the allocation of a real system fast.
