---
title: The sorting problem
follows: "5"
nodes: [5-def-record, 5-def-order, 5-(1), 5-(2), 5-(3), 5-def-internal-external, 5-def-lexicographic, 5-thm-stable-unique, 5-thm-count-stable, 5-alg-rank, 5-note-cost]
sources: [Knu98]
reads_with: []
requires: [P3, P4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The sorting problem

### Overview

The opening text of Chapter 5 gives the reasons to study sorting, a short story of its use in a compiler, and the terms that every later section uses. It fixes records and keys, the two laws of a linear order, the sorting permutation with its stable form, and the extreme values at plus and minus infinity. It ends with the split into internal and external sorting and with a first remark on the cost of a sort. This chapter states these terms in an exact form, proves what the opening text leaves to the reader, and gives one method that works under all of them. The chapter needs only finite sets and counting from P3 and P4.

### The ideas

**A sort finds a permutation.** The aim of a sort is a list $p(1),\ldots,p(N)$ of the numbers of the records, in the order of their keys. Whether the records then move in memory is a second question. A program may move them, or it may keep the list $p$ as a table and read the records through it.

**Ties need a rule.** Two records with equal keys can stand in either order and the keys are still sorted. A stable sort removes the choice: records with equal keys keep the order they had in the input. This matters when a file is sorted twice, first on one key and then on another, because the second sort keeps the work of the first.

**Stability gives a formula.** Under a stable sort the place of a record is fixed by a count: the number of records that must stand before it. This count is the rank of the record. It leads at once to the proof that the stable answer exists and is unique, and it is the base of the method of sorting by counting, which Section 5.2 studies in detail.

**How many answers are there?** For a fixed list of keys, the stable answer is one permutation. Turned around, a given permutation is the stable answer for many lists of keys when ties are allowed. The count of these lists is a simple power of two, and the sum over all permutations is the number of weak orderings. This links sorting to the runs of Section 5.1.3.

### Definitions, results and proofs

**Definition C5.5.1 (record, key and file, TAOCP Section 5).** A file of $N$ records is a list $R_1,\ldots,R_N$. Each record $R_j$ has a key $K_j$, which governs the sorting. A record may carry more data, called satellite data, and the data travels with the record but has no effect on the order.

Node: 5-def-record · Lean: not yet stated

*Explanation.* The name "file" in this chapter means the whole list of records that one sort handles, and not a file of an operating system. The number $N$ is the size of the file. A key may be a number, a word or a pair of values. Only the order of the keys matters to a sort.

*Example 1.* An airline keeps records of flights. Each record has a flight number (the key) and the satellite data of origin, destination and time. A file of $N=3$ records is $R_1=(\text{412},\text{Oslo},\text{Rome},\text{07:40})$, $R_2=(\text{108},\text{Lima},\text{Quito},\text{11:05})$ and $R_3=(\text{255},\text{Rome},\text{Oslo},\text{16:20})$. The keys are $K_1=412$, $K_2=108$ and $K_3=255$.

*Example 2.* A file of $N=4$ words is sorted by the length of the word. The record $R_j$ is the word and the key $K_j$ is its length. For $R=(\text{pear},\text{fig},\text{plum},\text{kiwi})$ the keys are $K=(4,3,4,4)$. Three records have the key $4$. The data of a record (the letters) is not the key.

**Definition C5.5.2 (ordering of the keys, TAOCP Section 5).** An ordering relation $<$ on the keys must satisfy two laws for all key values $a$, $b$ and $c$. Trichotomy: exactly one of $a<b$, $a=b$ and $b<a$ holds. Transitivity: $a<b$ and $b<c$ imply $a<c$. A relation with both laws is a linear order. The relation $a\le b$ means $a<b$ or $a=b$.

Node: 5-def-order · Lean: not yet stated

*Explanation.* Most methods of the chapter need only these two laws. Some use more, for example the digits of a key (Section 5.2.5), and the text says so there. A relation that breaks transitivity can still be sorted in a weak sense (Exercise 5-3), but the proofs below use both laws.

*Example 1.* The usual order on integers is a linear order. So is the order of words by length with equal length counted as equal: trichotomy holds because two lengths are compared as numbers, and transitivity holds because it holds for numbers.

*Example 2.* The relation of the game rock, paper and scissors, where $a<b$ when $b$ beats $a$, satisfies trichotomy for pairs of different shapes but breaks transitivity: rock $<$ paper and paper $<$ scissors, yet scissors $<$ rock. It is not a linear order. Condition (1) below compares only neighbours, so it still holds for the list rock, paper, scissors and for its two rotations. A sorted list exists, but it is not unique (Exercise 5-3).

**Definition C5.5.3 (the sorting permutation, TAOCP eq. 5-(1)).** A sorting permutation of the file is a permutation $p(1)\,p(2)\ldots p(N)$ of $\{1,\ldots,N\}$ with $K_{p(1)}\le K_{p(2)}\le\cdots\le K_{p(N)}$.

Node: 5-(1) · Lean: not yet stated

*Explanation.* Condition (1) says that the keys read in the order $p$ do not decrease. The permutation $p$ lists the records of the output. The inverse permutation gives, for each input record, its position in the output. A program may move the records to the new order, or it may keep $p$ as a table and read the records through it.

*Example 1.* Let $K=(4,2,4,1)$. The permutation $p=(4,2,1,3)$ is a sorting permutation, because $K_4\le K_2\le K_1\le K_3$ reads $1\le2\le4\le4$. The permutation $(4,2,3,1)$ is another one.

*Example 2.* Let $K=(7,7,7)$. Every one of the six permutations of $\{1,2,3\}$ is a sorting permutation. For $K=(3,1,2)$ only $p=(2,3,1)$ is.

**Definition C5.5.4 (the stable sorting permutation, TAOCP eq. 5-(2)).** A sorting permutation $p$ is stable when $p(i)<p(j)$ whenever $i<j$ and $K_{p(i)}=K_{p(j)}$.

Node: 5-(2) · Lean: not yet stated

*Explanation.* Condition (2) says that records with equal keys keep their order of the input. This matters when a file is sorted twice, first on one key and then on another, since the second sort keeps the work of the first.

*Example 1.* For $K=(4,2,4,1)$ the permutation $p=(4,2,1,3)$ is stable: the two records with key $4$ appear as $1$ before $3$. The permutation $(4,2,3,1)$ is not stable, since it puts record $3$ before record $1$.

*Example 2.* For $K=(7,7,7)$ only $p=(1,2,3)$ is stable. For $K=(3,1,2)$ the sort is forced, and $p=(2,3,1)$ is stable.

**Definition C5.5.5 (the extreme values, TAOCP eq. 5-(3)).** Some methods use two values $-\infty$ and $\infty$ outside the keys, with $-\infty<K_j<\infty$ for $1\le j\le N$. They serve as artificial keys and as end markers of a list. The inequalities are strict, so an extreme value is never equal to a key.

Node: 5-(3) · Lean: not yet stated

*Explanation.* An extreme value saves a test of the end of a list inside a loop. A scan for the smallest key that starts with $-\infty$ in place of a first key needs no test for an empty list. If the keys can themselves be equal to the extreme value, an algorithm that uses it has to be changed, and that costs some of its simplicity.

*Example 1.* To find the first key that is at least $x$ in the list $3,8,12$, add $\infty$ at the end: the list $3,8,12,\infty$. A scan from the left always stops, at the key $12$ for $x=9$ and at $\infty$ for $x=13$, and the loop has no separate test for the end.

*Example 2.* With $-\infty$ at the front, the list $-\infty,5,9,14$ lets a scan to the left for the last key below $x$ stop at $-\infty$ when $x\le5$.

**Definition C5.5.6 (internal and external sorting, TAOCP Section 5).** Sorting is internal when all the records stay in the fast random-access memory of the computer during the sort. It is external when there are more records than the memory can hold, so that the records live on slower devices and the access to them is restricted.

Node: 5-def-internal-external · Lean: not yet stated

*Explanation.* An internal sort may read and write any record at any time. An external sort is limited by the device: a tape is read in order, and a disk has a seek cost. Sections 5.2 and 5.3 treat internal sorting, and Section 5.4 treats external sorting.

*Example 1.* A file of $10^4$ records of 10 words each fits in the memory of a modern machine. Sorting it is internal.

*Example 2.* A file of $10^{9}$ records of 100 bytes each fills 100 GB. Sorting it on a machine with 16 GB of memory is external. The method sorts pieces that fit in memory and then merges the sorted pieces.

**Definition C5.5.7 (lexicographic order on pairs, TAOCP Section 5).** When each record has a major key $K$ and a minor key $k$, the lexicographic order on the pair is $(K,k)<(K',k')$ if $K<K'$, or $K=K'$ and $k<k'$.

Node: 5-def-lexicographic · Lean: not yet stated

*Explanation.* The order on pairs is again a linear order when both the order of the major keys and the order of the minor keys are linear. Trichotomy follows from trichotomy on each part. Transitivity follows by cases on which parts are equal.

*Example 1.* With the pairs (day, hour): $(3,\,14)<(3,\,17)<(4,\,2)$. The first two have the same day and differ in the hour. The third has a later day, so the hour does not count.

*Example 2.* The pairs $(5,1)$ and $(5,1)$ are equal. The pair $(2,9)$ is less than $(3,0)$, although $9>0$.

**Theorem C5.5.8 (the stable sorting permutation exists and is unique, added by C5).** Let $K_1,\ldots,K_N$ be keys of a linear order. For $1\le j\le N$ let $\mathrm{pos}(j)$ be $1$ plus the number of $i$ with $K_i<K_j$ plus the number of $i<j$ with $K_i=K_j$. Then $\mathrm{pos}$ is a permutation of $\{1,\ldots,N\}$, its inverse $p$ is a stable sorting permutation, and every stable sorting permutation equals $p$.

Node: 5-thm-stable-unique · Lean: not yet stated

*Explanation.* The number $\mathrm{pos}(j)-1$ is the number of records that must stand before $R_j$: the records with a smaller key, and the records with an equal key that came earlier in the input. The theorem says that this count is exact and that it decides the output. Part of the proof is the content of Exercise 5-1.

*Example 1.* Let $K=(4,2,4,1)$. For $j=1$: the keys $2$ and $1$ are smaller than $4$ and no earlier record is equal, so $\mathrm{pos}(1)=1+2+0=3$. For $j=2$: only the key $1$ is smaller, so $\mathrm{pos}(2)=2$. For $j=3$: the keys $2$ and $1$ are smaller and $K_1=4$ is an equal earlier key, so $\mathrm{pos}(3)=1+2+1=4$. For $j=4$: nothing is smaller, so $\mathrm{pos}(4)=1$. The inverse is $p=(4,2,1,3)$.

*Example 2.* Let $K=(5,5,5)$. All keys are equal, so $\mathrm{pos}(j)=1+0+(j-1)=j$ and $p=(1,2,3)$. For $K=(1,2,3)$ also $\mathrm{pos}(j)=j$.

*Proof.* Write $i\prec j$ when $K_i<K_j$, or $K_i=K_j$ and $i<j$. The relation $\prec$ on the indices is a linear order. Trichotomy: for $i\ne j$, the keys satisfy exactly one of $K_i<K_j$, $K_i=K_j$, $K_j<K_i$. In the first and third case exactly one of $i\prec j$, $j\prec i$ holds. In the middle case it is decided by $i<j$ or $j<i$. For $i=j$ neither holds. Transitivity: let $i\prec j$ and $j\prec k$. If one of the two key relations is strict, then $K_i<K_k$ by transitivity of the keys (two equal keys count as equal). If both are equalities, then $K_i=K_k$ and $i<j<k$. In all cases $i\prec k$.

Now $\mathrm{pos}(j)=1+\#\{i : i\prec j\}$, by the definition of $\prec$. In a finite linear order, the element with exactly $m$ elements below it is unique for each $m=0,\ldots,N-1$: the elements can be listed as $x_1\prec x_2\prec\cdots\prec x_N$, and $x_t$ has $t-1$ elements below it. So $\mathrm{pos}$ is a bijection onto $\{1,\ldots,N\}$ and $p(t)=x_t$.

The permutation $p$ meets (1): for $t<N$ we have $p(t)\prec p(t+1)$, so $K_{p(t)}\le K_{p(t+1)}$, and (1) follows by transitivity of $\le$. It meets (2): if $s<t$ and $K_{p(s)}=K_{p(t)}$, then $p(s)\prec p(t)$ forces $p(s)<p(t)$.

For uniqueness, let $q$ be any stable sorting permutation. For $t<N$, (1) gives $K_{q(t)}\le K_{q(t+1)}$. If the two keys are different, then $q(t)\prec q(t+1)$. If they are equal, (2) gives $q(t)<q(t+1)$, so again $q(t)\prec q(t+1)$. Then $q(1)\prec q(2)\prec\cdots\prec q(N)$, and $q$ lists all the indices once. The listing of a finite linear order in increasing order is unique, so $q=p$. $\blacksquare$

**Theorem C5.5.9 (the number of key patterns of a permutation, added by C5).** Let $\operatorname{asc}(p)$ be the number of positions $t<N$ with $p(t)<p(t+1)$. Call two lists of keys equivalent when they agree on all comparisons $K_i<K_j$, $K_i=K_j$, $K_i>K_j$. The permutation $p$ is the stable sorting permutation of exactly $2^{\operatorname{asc}(p)}$ classes of lists. The number of classes over all lists of $N$ keys is $\sum_p 2^{\operatorname{asc}(p)}$, with the sum over all $N!$ permutations.

Node: 5-thm-count-stable · Lean: not yet stated

*Explanation.* A class of lists is a weak ordering of the $N$ records: the records are cut into blocks of equal keys and the blocks are ordered. The theorem counts the weak orderings by the permutation that sorts them stably. Table 2 below lists the sum for small $N$.

*Example 1.* Let $N=3$ and $p=(2,3,1)$. It has $\operatorname{asc}(p)=1$, since $2<3$ and $3>1$. So $2^1=2$ classes: $K_2<K_3<K_1$ and $K_2=K_3<K_1$. The third possibility $K_2<K_3=K_1$ is not a class for $p$, because the stable sort puts record $1$ before record $3$ then.

*Example 2.* For $p=(3,2,1)$ there is no ascent, so exactly one class remains: $K_3<K_2<K_1$.

*Proof.* A class is described by its stable sorting permutation $p$ (the theorem above) and by the vector $s_1,\ldots,s_{N-1}$ with $s_t\in\{<,=\}$, where $s_t$ is the relation between $K_{p(t)}$ and $K_{p(t+1)}$. This pair determines all comparisons, since $K_{p(a)}$ and $K_{p(b)}$ for $a<b$ are equal when $s_a=\cdots=s_{b-1}$ is the equality and smaller otherwise. By (2), $s_t$ is an equality only if $p(t)<p(t+1)$. So the pair $(p,s)$ has the condition: $s_t$ is $<$ at every descent $t$ of $p$.

Conversely, take a permutation $p$ and a vector $s$ with that condition. Let $k_{p(t)}=1+\#\{u<t : s_u\text{ is }<\}$. Then $k_{p(1)}\le\cdots\le k_{p(N)}$, so (1) holds. If $k_{p(a)}=k_{p(b)}$ with $a<b$, then all of $s_a,\ldots,s_{b-1}$ are equalities, so $p$ has no descent between $a$ and $b$, and $p(a)<p(b)$: (2) holds. By the theorem above, $p$ is the stable sorting permutation of the list $k$, and the class of $k$ has the vector $s$. So the map from classes to pairs is a bijection onto the allowed pairs. For a fixed $p$ the allowed vectors $s$ choose freely at each of the $\operatorname{asc}(p)$ ascents, which gives $2^{\operatorname{asc}(p)}$ vectors. Summing over $p$ counts all classes. $\blacksquare$

### Algorithms and programs

**Algorithm C5.5.10 (sorting by counting, added by C5).** Input: keys $K_1,\ldots,K_N$ of a linear order. Output: the stable sorting permutation $p(1)\ldots p(N)$.

Node: 5-alg-rank · Lean: not yet stated

*The idea.* Compute $\mathrm{pos}(j)-1$ for every $j$ in one pass over all pairs of records, with one three-way comparison per pair. For a pair $i<j$ exactly one of the two records stands first in the output. The pair $(i,j)$ adds $1$ to the count of the later one.

*The steps.*

```text
for j <- 1 to N:  c[j] <- 0
for j <- 2 to N:
    for i <- 1 to j - 1:
        if K[i] > K[j]:  c[i] <- c[i] + 1
        else:            c[j] <- c[j] + 1
for j <- 1 to N:  p[c[j] + 1] <- j
return p
```

*A worked run.* The file has $N=8$ keys $K=(31,15,42,15,8,31,15,27)$. The table shows $c[1..j]$ after the pass of each $j$. The test $K_i>K_j$ is strict, so a tie adds $1$ to $c[j]$, the later record.

| $j$ | $K_j$ | $c[1],\ldots,c[j]$ after the pass |
|---|---|---|
| 2 | 15 | 1, 0 |
| 3 | 42 | 1, 0, 2 |
| 4 | 15 | 2, 0, 3, 1 |
| 5 | 8 | 3, 1, 4, 2, 0 |
| 6 | 31 | 3, 1, 5, 2, 0, 4 |
| 7 | 15 | 4, 1, 6, 2, 0, 5, 3 |
| 8 | 27 | 5, 1, 7, 2, 0, 6, 3, 4 |

The final counts are $(5,1,7,2,0,6,3,4)$, so $p(c[j]+1)=j$ gives $p=(5,2,4,7,8,1,6,3)$. The keys in this order are $8,15,15,15,27,31,31,42$. They do not decrease, and the three records with key $15$ appear as $2,4,7$, and the two with key $31$ as $1,6$, so the order inside each tie is the input order.

*Correctness.* Invariant: after the pass of $j$, for each $m\le j$ the number $c[m]$ is the number of indices $i\le j$ with $i\prec m$. The pass of $j$ compares $j$ with every $i<j$. If $K_i>K_j$ then $j\prec i$, so $c[i]$ grows. Otherwise $K_i\le K_j$ with $i<j$, so $i\prec j$, and $c[j]$ grows. Both statements use the definition of $\prec$ in the proof above. After $j=N$ the invariant gives $c[m]=\mathrm{pos}(m)-1$, and the last loop writes $p$ as the inverse of $\mathrm{pos}$. The loops are finite.

*Cost.* The two nested loops run $\sum_{j=2}^{N}(j-1)=N(N-1)/2$ times, one comparison of keys each. The method needs $N$ words for $c$ and $N$ words for $p$. On the run above $N=8$, so it makes $28$ comparisons.

**Analysis C5.5.11 (the cost of sorting $N$ records, TAOCP Section 5).** A good general method that works by pairwise comparisons of keys takes a time near $N\log N$. Every such method needs at least $\lceil\lg N!\rceil$ comparisons in the worst case, as Section 5.3.1 shows. The counting method above uses $N(N-1)/2$ comparisons, which is more for $N\ge4$. If the keys are drawn at random from a continuous distribution, sorting in about $N$ steps on average is possible, as the book says in the opening text. Table 1 gives the two exact counts for small $N$.

Node: 5-note-cost · Lean: not yet stated

*Table 1.* The comparisons of the counting method against the lower bound.

| $N$ | $N(N-1)/2$ | $\lceil\lg N!\rceil$ |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 3 | 3 |
| 4 | 6 | 5 |
| 5 | 10 | 7 |
| 6 | 15 | 10 |
| 7 | 21 | 13 |
| 8 | 28 | 16 |
| 9 | 36 | 19 |
| 10 | 45 | 22 |

The two columns agree for $N\le3$. For $N=4$ the counting method uses $6$ comparisons and the bound is $5$. The gap grows: at $N=10$ it is $45$ against $22$.

*Table 2.* The number of weak orderings of $N$ records, computed as $\sum_p 2^{\operatorname{asc}(p)}$ over all permutations and checked by listing the classes of all lists with values in $\{0,\ldots,N-1\}$ for $N\le6$.

| $N$ | $N!$ | $\sum_p 2^{\operatorname{asc}(p)}$ | $2^{N-1}N!$ |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 3 | 4 |
| 3 | 6 | 13 | 24 |
| 4 | 24 | 75 | 192 |
| 5 | 120 | 541 | 1920 |
| 6 | 720 | 4683 | 23040 |
| 7 | 5040 | 47293 | 322560 |

The third column is the number of classes. The fourth column is the number of pairs of a class and a sorting permutation of that class, stable or not: without the stability condition the vector $s$ is free at all $N-1$ places, so each of the $N!$ permutations pairs with $2^{N-1}$ classes. The third column is smaller from $N=2$ on, because stability forbids an equality at each descent.

### The exercises

The table lists the 25 exercises of Section 5. The first set is Exercises 5-1 to 5-9 and the second set is Exercises 5-10 to 5-25. The ratings and markers come from the map and the book. The Topic column gives the subject in one phrase. The Solution column names the place of the solution in X3.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5-1 | 20 | M | the stable sorting permutation is unique | not yet stated | X3, Exercise 5-1 |
| 5-2 | 21 |  | two passes on two keys against one pass on the pair | not yet stated | X3, Exercise 5-2 |
| 5-3 | 25 | M | stable sorting without transitivity | not yet stated | X3, Exercise 5-3 |
| 5-4 | 21 | ▶ | dictionary order that interfiles cases | not yet stated | X3, Exercise 5-4 |
| 5-5 | 28 | ▶ M | a prefix-free code for integers that keeps their order | not yet stated | X3, Exercise 5-5 |
| 5-6 | 15 |  | a wrong comparison by subtraction in MIX | not yet stated | X3, Exercise 5-6 |
| 5-7 | 17 |  | multiprecision comparison in MIX | not yet stated | X3, Exercise 5-7 |
| 5-8 | 30 | ▶ | the minimum of two numbers in MIX with no jump | not yet stated | X3, Exercise 5-8 |
| 5-9 | 27 | M | the law of the $r$th smallest of $N$ random numbers | not yet stated | X3, Exercise 5-9 |
| 5-10 | 15 |  | the number of distinct words on a tape | not yet stated | X3, Exercise 5-10 |
| 5-11 | 18 |  | matching two kinds of forms by sorting | not yet stated | X3, Exercise 5-11 |
| 5-12 | 25 | M | the transpose of a matrix on tape | not yet stated | X3, Exercise 5-12 |
| 5-13 | 26 | M | a random shuffle of a large file | not yet stated | X3, Exercise 5-13 |
| 5-14 | 20 |  | two collating sequences | not yet stated | X3, Exercise 5-14 |
| 5-15 | 18 |  | counting people by state | not yet stated | X3, Exercise 5-15 |
| 5-16 | 20 |  | a cross-reference of identifiers | not yet stated | X3, Exercise 5-16 |
| 5-17 | 33 | ▶ | filing library catalog cards | not yet stated | X3, Exercise 5-17 |
| 5-18 | 25 | M | a search for sixth-power sums by sorting | not yet stated | X3, Exercise 5-18 |
| 5-19 | 24 | ▶ | pairs of complementary binary words | not yet stated | X3, Exercise 5-19 |
| 5-20 | 25 | ▶ | pairs of words that differ in at most two bits | not yet stated | X3, Exercise 5-20 |
| 5-21 | 22 |  | anagrams of five-letter words | not yet stated | X3, Exercise 5-21 |
| 5-22 | 28 | M | grouping isomorphic digraphs | not yet stated | X3, Exercise 5-22 |
| 5-23 | 30 |  | cliques in an acquaintance graph | not yet stated | X3, Exercise 5-23 |
| 5-24 | 30 | ▶ | the order of a chain from unordered neighbour pairs | not yet stated | X3, Exercise 5-24 |
| 5-25 | 21 | M | discrete logarithms | not yet stated | X3, Exercise 5-25 |

Exercises 5-1 to 5-3 study the laws and the stable sort of the definitions above. Exercise 5-2 compares two passes on the two keys with one pass on the pair, Exercise 5-4 asks how an order with mixed case is built, and Exercise 5-5 asks for a code that keeps order. Exercises 5-6 to 5-8 are about comparisons in MIX and need the MIX of Volume 1. Exercise 5-9 is a short exercise on the distribution of an order statistic and needs P4. Exercises 5-10 to 5-25 are problems of the form "design a good sort-based method" with a small memory and tapes: the solution says what to sort, on which keys, and how many passes. The recommended ones are 5-4, 5-5, 5-8, 5-17, 5-19, 5-20 and 5-24.

### Lean

The project tamnd/taocp-lean has no Volume 3 file yet, so no declaration of this chapter exists. The permutations of a finite type are in Mathlib as `Equiv.Perm`, and the count of them is `Fintype.card_perm`, which says that the number of permutations of a finite type equals the factorial of its size. The sign and the cycle type of a permutation are `Equiv.Perm.sign` and `Equiv.Perm.cycleType`, with `Equiv.Perm.sign_mul` and `Equiv.Perm.sign_inv` as rules. The definitions and theorems of this chapter are not stated in Lean yet.

### Notes and history

The opening text of Chapter 5 is the source of the terms. The rank formula of the stable sorting permutation and the count of the number of weak orderings by $2^{\operatorname{asc}(p)}$ are added by this handbook: the first is the form of the stability condition used in the counting sorts of Section 5.2, and the second connects the opening text to the Eulerian numbers of Section 5.1.3, since $\sum_p 2^{\operatorname{asc}(p)}=\sum_k\left\langle {N\atop k}\right\rangle 2^{k}$ by the symmetry of eq. 5.1.3(7).
