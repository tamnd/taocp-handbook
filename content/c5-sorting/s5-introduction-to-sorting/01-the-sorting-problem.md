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

Everything in Chapter 5 rests on a few words: record, key, sorted, stable. Chapter 5 begins with the reasons for studying sorting and a short story of its use in a compiler, and then fixes these words so that every later section can use them without comment. This section gives them an exact form, proves what the opening text leaves to the reader, and ends with the simplest method that works under all the definitions. Only finite sets and counting are needed, as in P3 and P4.

### The ideas

**A sort finds a permutation.** The aim of a sort is a list $p(1),\ldots,p(N)$ of the numbers of the records, in the order of their keys. Whether the records then move in memory is a second question: a program may move them, or it may keep $p$ as a table and read the records through it.

**Ties need a rule.** Two records with equal keys can stand in either order and the keys are still sorted, so the answer is not unique. A stable sort removes the choice: records with equal keys keep the order they had in the input. This matters when a file is sorted twice, first on one key and then on another, because the second sort then keeps the work of the first.

**Stability gives a formula.** Under a stable sort the place of a record is fixed by a count, the number of records that must stand before it, called its rank. The count settles at once that the stable answer exists and is unique, and it is the basis of sorting by counting, which Section 5.2 studies in detail.

**How many ties are possible?** For a fixed list of keys the stable answer is one permutation. Turned around, a given permutation is the stable answer for many different patterns of ties. The number of such patterns is a power of two, and the sum over all permutations is the number of weak orderings, which ties the problem to the runs of Section 5.1.3.

### Definitions, results and proofs

The first task is to say what is being sorted. The definition is short, but it separates the key, which governs the order, from the data that merely travels with it.

**Definition C5.5.1 (record, key and file, TAOCP Section 5).** A file of $N$ records is a list $R_1,\ldots,R_N$. Each record $R_j$ has a key $K_j$, which governs the sorting. A record may carry more data, called satellite data, and the data travels with the record but has no effect on the order.

Node: 5-def-record · Lean: not yet stated

Here "file" means the whole list of records that one sort handles, not a file of an operating system, and $N$ is its size. A key may be a number, a word or a pair of values, since only the order of the keys matters to a sort.

An airline keeps a record for each flight, with the flight number as key and the origin, destination and time as satellite data. The file of $N=3$ records $R_1=(412,\text{Oslo},\text{Rome},\text{07:40})$, $R_2=(108,\text{Lima},\text{Quito},\text{11:05})$ and $R_3=(255,\text{Rome},\text{Oslo},\text{16:20})$ has the keys $K_1=412$, $K_2=108$ and $K_3=255$. When the key is chosen differently the same words give a different sorting problem: sorting $R=(\text{pear},\text{fig},\text{plum},\text{kiwi})$ by the length of the word has keys $K=(4,3,4,4)$, three of them equal, and the letters of a word are data, not key.

To speak of sorted keys, the keys need an order, and the next definition says how little is asked of it.

**Definition C5.5.2 (ordering of the keys, TAOCP Section 5).** An ordering relation $<$ on the keys must satisfy two laws for all key values $a$, $b$ and $c$. Trichotomy: exactly one of $a<b$, $a=b$ and $b<a$ holds. Transitivity: $a<b$ and $b<c$ imply $a<c$. A relation with both laws is a linear order. The relation $a\le b$ means $a<b$ or $a=b$.

Node: 5-def-order · Lean: not yet stated

Most methods of the chapter need only these two laws. Some use more, as the digits of a key do in Section 5.2.5, and the text says so there. The usual order on integers is a linear order, and so is the order of words by length, with equal lengths counted as equal: trichotomy holds because lengths are compared as numbers, and transitivity holds because it holds for numbers.

Transitivity is not a formality. In the game of rock, paper and scissors, let $a<b$ when $b$ beats $a$. Then trichotomy holds for two different shapes, but rock $<$ paper and paper $<$ scissors while scissors $<$ rock, so the relation is not a linear order. Condition (1) below compares only neighbours, so it holds for the list rock, paper, scissors and for its two rotations: a sorted list exists, but it is not unique (Exercise 5-3). The proofs below use both laws.

With an order on the keys, a sorted file can be described without moving anything, by saying which record goes where.

**Definition C5.5.3 (the sorting permutation, TAOCP eq. 5-(1)).** A sorting permutation of the file is a permutation $p(1)\,p(2)\ldots p(N)$ of $\{1,\ldots,N\}$ with $K_{p(1)}\le K_{p(2)}\le\cdots\le K_{p(N)}$.

Node: 5-(1) · Lean: not yet stated

Condition (1) says that the keys read in the order $p$ do not decrease, so $p$ lists the records of the output. Its inverse gives, for each input record, the position in the output.

Take $K=(4,2,4,1)$. The permutation $p=(4,2,1,3)$ is a sorting permutation, because $K_4\le K_2\le K_1\le K_3$ reads $1\le2\le4\le4$; so is $(4,2,3,1)$. The two differ only in the order of the tied records 1 and 3, and this is the freedom that stability will remove. At the extreme, $K=(7,7,7)$ has all six permutations of $\{1,2,3\}$ as sorting permutations, while $K=(3,1,2)$ has only $p=(2,3,1)$.

**Definition C5.5.4 (the stable sorting permutation, TAOCP eq. 5-(2)).** A sorting permutation $p$ is stable when $p(i)<p(j)$ whenever $i<j$ and $K_{p(i)}=K_{p(j)}$.

Node: 5-(2) · Lean: not yet stated

Condition (2) says that records with equal keys keep the order of the input, which is what a second sort on a new key needs from the first.

For $K=(4,2,4,1)$ the permutation $p=(4,2,1,3)$ is stable, since the two records with key $4$ appear as $1$ before $3$, and $(4,2,3,1)$ is not, since it puts record $3$ before record $1$. For $K=(7,7,7)$ only $p=(1,2,3)$ is stable. When all keys are different there are no ties, and the unique sorting permutation is automatically stable, as for $K=(3,1,2)$ and $p=(2,3,1)$.

Some methods need to place a key before every real key or after every real key, and for this they borrow two values from outside the set of keys.

**Definition C5.5.5 (the extreme values, TAOCP eq. 5-(3)).** Some methods use two values $-\infty$ and $\infty$ outside the keys, with $-\infty<K_j<\infty$ for $1\le j\le N$. They serve as artificial keys and as end markers of a list. The inequalities are strict, so an extreme value is never equal to a key.

Node: 5-(3) · Lean: not yet stated

An extreme value saves a test for the end of a list inside a loop. To find the first key that is at least $x$ in the list $3,8,12$, put $\infty$ after the last key: a scan from the left then always stops, at $12$ for $x=9$ and at $\infty$ for $x=13$, and the loop has no separate test for the end. Likewise a scan to the left for the last key below $x$ in $-\infty,5,9,14$ stops at $-\infty$ when $x\le5$. If keys may equal the extreme value, an algorithm that uses it has to be changed, and it loses some of its simplicity.

Methods differ most in what the machine lets them do with the records, and the next definition names the two cases.

**Definition C5.5.6 (internal and external sorting, TAOCP Section 5).** Sorting is internal when all the records stay in the fast random-access memory of the computer during the sort. It is external when there are more records than the memory can hold, so that the records live on slower devices and the access to them is restricted.

Node: 5-def-internal-external · Lean: not yet stated

An internal sort may read and write any record at any time. An external sort is limited by the device: a tape is read in order, and a disk has a seek cost. Sections 5.2 and 5.3 treat internal sorting and Section 5.4 external sorting. A file of $10^4$ records of 10 words each fits in the memory of a modern machine, so sorting it is internal. A file of $10^{9}$ records of 100 bytes fills 100 GB, and on a machine with 16 GB of memory the sort is external: it sorts pieces that fit in memory and then merges the sorted pieces.

Records often have two keys, and the usual rule for combining them is the one that a dictionary uses for words.

**Definition C5.5.7 (lexicographic order on pairs, TAOCP Section 5).** When each record has a major key $K$ and a minor key $k$, the lexicographic order on the pair is $(K,k)<(K',k')$ if $K<K'$, or $K=K'$ and $k<k'$.

Node: 5-def-lexicographic · Lean: not yet stated

The order on pairs is again a linear order when the orders of the major and of the minor keys are linear. Trichotomy for pairs follows from trichotomy on each part, and transitivity follows by cases on which parts are equal. With pairs (day, hour) one has $(3,14)<(3,17)<(4,2)$: the first two share the day and differ in the hour, while the third has a later day, so its hour does not count. In the same way $(2,9)<(3,0)$ although $9>0$.

This order is the key to the central theorem. Sorting stably is the same as sorting on the pair (key, position in the input), and the proof below makes that precise.

**Theorem C5.5.8 (the stable sorting permutation exists and is unique, added by C5).** Let $K_1,\ldots,K_N$ be keys of a linear order. For $1\le j\le N$ let $\mathrm{pos}(j)$ be $1$ plus the number of $i$ with $K_i<K_j$ plus the number of $i<j$ with $K_i=K_j$. Then $\mathrm{pos}$ is a permutation of $\{1,\ldots,N\}$, its inverse $p$ is a stable sorting permutation, and every stable sorting permutation equals $p$.

Node: 5-thm-stable-unique · Lean: not yet stated

The number $\mathrm{pos}(j)-1$ counts the records that must stand before $R_j$: those with a smaller key, and those with an equal key that came earlier in the input. The theorem says that this count is exact and that it decides the output. Part of the proof is Exercise 5-1.

For $K=(4,2,4,1)$ the counts are as follows. For $j=1$ the keys $2$ and $1$ are smaller and no earlier record is equal, so $\mathrm{pos}(1)=1+2+0=3$. For $j=2$ only the key $1$ is smaller, so $\mathrm{pos}(2)=2$. For $j=3$ the keys $2$ and $1$ are smaller and $K_1=4$ is an equal earlier key, so $\mathrm{pos}(3)=1+2+1=4$. For $j=4$ nothing is smaller, so $\mathrm{pos}(4)=1$. The inverse is $p=(4,2,1,3)$, the stable permutation found above. When all keys are equal, $\mathrm{pos}(j)=1+0+(j-1)=j$, so the stable sort leaves the file as it is.

The idea of the proof is to break every tie by the position in the input. Then the records form a linear order $\prec$, and the stable sorting permutation is nothing but the list of the records in that order.

*Proof.* Write $i\prec j$ when $K_i<K_j$, or $K_i=K_j$ and $i<j$. First, $\prec$ is a linear order on the indices. Trichotomy: for $i\ne j$ the keys satisfy exactly one of $K_i<K_j$, $K_i=K_j$, $K_j<K_i$. In the first and third case exactly one of $i\prec j$, $j\prec i$ holds. In the middle case it is decided by $i<j$ or $j<i$. For $i=j$ neither holds. Transitivity: let $i\prec j$ and $j\prec k$. If one of the two key relations is strict, then $K_i<K_k$ by transitivity of the keys (two equal keys count as equal). If both are equalities, then $K_i=K_k$ and $i<j<k$. In all cases $i\prec k$.

Now $\mathrm{pos}(j)=1+\#\{i : i\prec j\}$, by the definition of $\prec$. In a finite linear order, for each $m=0,\ldots,N-1$ exactly one element has $m$ elements below it: list the elements as $x_1\prec x_2\prec\cdots\prec x_N$, and $x_t$ has $t-1$ elements below it. So $\mathrm{pos}$ is a bijection onto $\{1,\ldots,N\}$ and $p(t)=x_t$.

The permutation $p$ meets (1): for $t<N$ the relation $p(t)\prec p(t+1)$ holds, so $K_{p(t)}\le K_{p(t+1)}$, and (1) follows by transitivity of $\le$. It meets (2): if $s<t$ and $K_{p(s)}=K_{p(t)}$, then $p(s)\prec p(t)$ forces $p(s)<p(t)$.

For uniqueness, let $q$ be any stable sorting permutation. For $t<N$, (1) gives $K_{q(t)}\le K_{q(t+1)}$. If the two keys differ, then $q(t)\prec q(t+1)$. If they are equal, (2) gives $q(t)<q(t+1)$, so again $q(t)\prec q(t+1)$. Hence $q(1)\prec q(2)\prec\cdots\prec q(N)$, and $q$ lists every index once. A finite linear order has only one increasing listing, so $q=p$. $\blacksquare$

The theorem answers the question for one list of keys. The next result turns it around and asks, for one permutation, how many patterns of ties it can be the stable answer to.

**Theorem C5.5.9 (the number of key patterns of a permutation, added by C5).** Let $\operatorname{asc}(p)$ be the number of positions $t<N$ with $p(t)<p(t+1)$. Call two lists of keys equivalent when they agree on all comparisons $K_i<K_j$, $K_i=K_j$, $K_i>K_j$. The permutation $p$ is the stable sorting permutation of exactly $2^{\operatorname{asc}(p)}$ classes of lists. The number of classes over all lists of $N$ keys is $\sum_p 2^{\operatorname{asc}(p)}$, with the sum over all $N!$ permutations.

Node: 5-thm-count-stable · Lean: not yet stated

A class of lists is a weak ordering of the $N$ records: the records are cut into blocks of equal keys, and the blocks are ordered. The theorem counts weak orderings by the permutation that sorts them stably, and Table 2 below gives the sum for small $N$.

The count has a reason that is easy to see: between two neighbours $p(t)$ and $p(t+1)$ the keys may be equal only if $p(t)<p(t+1)$, since otherwise stability would be violated, so each ascent offers a free choice between "equal" and "less". For $N=3$ and $p=(2,3,1)$ there is one ascent, since $2<3$ and $3>1$, hence $2^1=2$ classes: $K_2<K_3<K_1$ and $K_2=K_3<K_1$. The third possibility $K_2<K_3=K_1$ is not a class for $p$, because the stable sort would then put record $1$ before record $3$. For $p=(3,2,1)$ there is no ascent, and exactly one class remains, $K_3<K_2<K_1$.

*Proof.* The proof sets up a bijection between classes and pairs $(p,s)$, where $p$ is a permutation and $s$ records, at each of the $N-1$ neighbouring places, whether the keys are equal or the first is smaller. A class is described by its stable sorting permutation $p$ (by the theorem above) and by the vector $s_1,\ldots,s_{N-1}$ with $s_t\in\{<,=\}$, where $s_t$ is the relation between $K_{p(t)}$ and $K_{p(t+1)}$. This pair determines all comparisons, since for $a<b$ the keys $K_{p(a)}$ and $K_{p(b)}$ are equal when $s_a,\ldots,s_{b-1}$ are all equalities and $K_{p(a)}$ is smaller otherwise. By (2), $s_t$ is an equality only if $p(t)<p(t+1)$. So the pair $(p,s)$ satisfies the condition: $s_t$ is $<$ at every descent $t$ of $p$.

Conversely, take a permutation $p$ and a vector $s$ with that condition. Let $k_{p(t)}=1+\#\{u<t : s_u\text{ is }<\}$. Then $k_{p(1)}\le\cdots\le k_{p(N)}$, so (1) holds. If $k_{p(a)}=k_{p(b)}$ with $a<b$, then all of $s_a,\ldots,s_{b-1}$ are equalities, so $p$ has no descent between $a$ and $b$, and $p(a)<p(b)$: (2) holds. By the theorem above, $p$ is the stable sorting permutation of the list $k$, and the class of $k$ has the vector $s$. So the map from classes to pairs is a bijection onto the allowed pairs. For a fixed $p$ the allowed vectors $s$ choose freely at each of the $\operatorname{asc}(p)$ ascents, which gives $2^{\operatorname{asc}(p)}$ vectors. Summing over $p$ counts all classes. $\blacksquare$

### Algorithms and programs

The formula for $\mathrm{pos}$ is already a sorting method: compute every rank by comparing all pairs of records, then place each record at its rank.

**Algorithm C5.5.10 (sorting by counting, added by C5).** Input: keys $K_1,\ldots,K_N$ of a linear order. Output: the stable sorting permutation $p(1)\ldots p(N)$.

Node: 5-alg-rank · Lean: not yet stated

The algorithm computes $\mathrm{pos}(j)-1$ for every $j$ in one pass over all pairs of records, with one three-way comparison per pair. For a pair $i<j$ exactly one of the two records stands first in the output, and the pair adds $1$ to the count of the one that stands later.

```text
for j <- 1 to N:  c[j] <- 0
for j <- 2 to N:
    for i <- 1 to j - 1:
        if K[i] > K[j]:  c[i] <- c[i] + 1
        else:            c[j] <- c[j] + 1
for j <- 1 to N:  p[c[j] + 1] <- j
return p
```

Take the file of $N=8$ keys $K=(31,15,42,15,8,31,15,27)$. The table shows $c[1..j]$ after the pass of each $j$. The test $K_i>K_j$ is strict, so on a tie the later record $j$ gets the $1$.

| $j$ | $K_j$ | $c[1],\ldots,c[j]$ after the pass |
|---|---|---|
| 2 | 15 | 1, 0 |
| 3 | 42 | 1, 0, 2 |
| 4 | 15 | 2, 0, 3, 1 |
| 5 | 8 | 3, 1, 4, 2, 0 |
| 6 | 31 | 3, 1, 5, 2, 0, 4 |
| 7 | 15 | 4, 1, 6, 2, 0, 5, 3 |
| 8 | 27 | 5, 1, 7, 2, 0, 6, 3, 4 |

The final counts are $(5,1,7,2,0,6,3,4)$, so $p(c[j]+1)=j$ gives $p=(5,2,4,7,8,1,6,3)$. The keys in this order are $8,15,15,15,27,31,31,42$, which do not decrease. The three records with key $15$ appear as $2,4,7$ and the two with key $31$ as $1,6$, so each tie keeps the input order, as stability demands.

The correctness proof needs an invariant that says what the counters mean at every moment. After the pass of $j$, for each $m\le j$ the number $c[m]$ is the number of indices $i\le j$ with $i\prec m$. The pass of $j$ compares $j$ with every $i<j$. If $K_i>K_j$ then $j\prec i$, so $c[i]$ grows. Otherwise $K_i\le K_j$ with $i<j$, so $i\prec j$, and $c[j]$ grows. Both statements use the definition of $\prec$ in the proof above. After $j=N$ the invariant gives $c[m]=\mathrm{pos}(m)-1$, and the last loop writes $p$ as the inverse of $\mathrm{pos}$. All loops are finite, so the algorithm stops.

The two nested loops run $\sum_{j=2}^{N}(j-1)=N(N-1)/2$ times, one comparison of keys each. The method needs $N$ words for $c$ and $N$ words for $p$. On the run above $N=8$, so it makes $28$ comparisons. Is that a good price? The next analysis compares it with what any comparison method must pay.

**Analysis C5.5.11 (the cost of sorting $N$ records, TAOCP Section 5).** A good general method that works by pairwise comparisons of keys takes a time near $N\log N$. Every such method needs at least $\lceil\lg N!\rceil$ comparisons in the worst case, as Section 5.3.1 shows. The counting method above uses $N(N-1)/2$ comparisons, which is more for $N\ge4$. If the keys are drawn at random from a continuous distribution, sorting in about $N$ steps on average is possible, as the opening text of the chapter says. Table 1 gives the two exact counts for small $N$.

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

The two columns agree for $N\le3$, so for three records counting is as good as any method can be. At $N=4$ it uses $6$ comparisons where $5$ would do, and the gap widens, since one column grows like $N^2$ and the other like $N\log N$: at $N=10$ it is $45$ against $22$.

*Table 2.* The number of weak orderings of $N$ records, as $\sum_p 2^{\operatorname{asc}(p)}$ over all permutations. A reader can check the entries for $N\le4$ by listing the classes of all lists with values in $\{0,\ldots,N-1\}$.

| $N$ | $N!$ | $\sum_p 2^{\operatorname{asc}(p)}$ | $2^{N-1}N!$ |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 3 | 4 |
| 3 | 6 | 13 | 24 |
| 4 | 24 | 75 | 192 |
| 5 | 120 | 541 | 1920 |
| 6 | 720 | 4683 | 23040 |
| 7 | 5040 | 47293 | 322560 |

The third column is the number of classes. The fourth counts pairs of a class and a sorting permutation of that class, stable or not: without the stability condition the vector $s$ is free at all $N-1$ places, so each of the $N!$ permutations pairs with $2^{N-1}$ classes. The third column is smaller from $N=2$ on, because stability forbids an equality at each descent.

### The exercises

Exercises 5-1 to 5-3 test the definitions: 5-1 is the uniqueness half of Theorem C5.5.8, and 5-3 asks what survives when transitivity fails, which is the case of rock, paper and scissors above. Exercise 5-2 compares two passes on two keys with one pass on the pair, and so tests the idea behind stability; Exercise 5-4 asks how an order with mixed case is built, and Exercise 5-5 asks for a code that keeps order. Exercises 5-6 to 5-8 are about comparisons in MIX and need the MIX of Volume 1. Exercise 5-9 is a short exercise on the distribution of an order statistic and needs P4. Exercises 5-10 to 5-25 are problems of the form "design a good sort-based method" with a small memory and tapes: the solution says what to sort, on which keys, and how many passes. The recommended ones are 5-4, 5-5, 5-8, 5-17, 5-19, 5-20 and 5-24.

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

### Lean

None of the definitions and theorems of this chapter is stated in Lean yet, so nothing here is machine checked. The tools are ready in Mathlib: permutations of a finite type are `Equiv.Perm`, and `Fintype.card_perm` gives their number as the factorial of the size, which is the count behind the sums of Table 2. When the statements are written, Theorem C5.5.8 is the natural first one, since its proof uses nothing beyond finite orders.

### Notes and history

The opening text of Chapter 5 is the source of the terms. The rank formula of the stable sorting permutation and the count of weak orderings by $2^{\operatorname{asc}(p)}$ are additions of this handbook. The first is the form of the stability condition that the counting sorts of Section 5.2 use. The second connects the opening text to the Eulerian numbers of Section 5.1.3, since $\sum_p 2^{\operatorname{asc}(p)}=\sum_k\left\langle {N\atop k}\right\rangle 2^{k}$ by the symmetry of eq. 5.1.3(7).
