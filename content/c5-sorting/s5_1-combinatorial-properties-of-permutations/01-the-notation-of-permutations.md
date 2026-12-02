---
title: The notation of permutations
follows: "5.1"
nodes: [5.1-def-permutation, 5.1-def-inverse-product, 5.1-thm-sign-inversions, 5.1-alg-cycles]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The notation of permutations

### Overview

Earlier sections of the book met permutations in three places: when they were constructed, when their cycles and products were needed, and when their runs were studied. Section 5.1 begins by saying that permutations are the data of a sort, and it adds further properties before turning to files with equal elements. Its opening page has little new mathematics, so this chapter does the useful thing with it: it fixes the exact terms that the later chapters use, proves the one theorem that links two ways of looking at a permutation, and gives the cycle algorithm and the tables that the later counts can be checked against.

### The ideas

A permutation can be written as a list or as a function, and each view suits a different question. The list $a_1a_2\ldots a_n$ is what a sorting method sees; the function $i\mapsto a_i$ is what lets two permutations be multiplied and inverted. The two-line form, with positions above and values below, is the bridge between them.

A sort meets a permutation through numbers. The inversions are the pairs out of order, the descents are the neighbours out of order, the cycles are the loops of the function $i\mapsto a_i$, and one more question is whether the permutation is its own inverse. Each of these is the cost of some step of a sorting method: straight insertion moves an element past each of its inversions, a pass of a bubble sort repairs descents, and a method that rearranges a file in place by swaps works along the cycles.

The cycle view and the sorting view meet in the sign. Defined from the cycles, the sign is $(-1)^{n-c}$ for $c$ cycles; defined from the list, it is $(-1)^{\text{inversions}}$. That the two agree is the main result below, and the proof is a short argument about what one exchange of neighbours does to both numbers, the same exchange that a bubble sort performs.

### Definitions, results and proofs

The first need is a name for the objects, and a count of them.

**Definition C5.5.1.1 (permutation and its forms, TAOCP Section 5.1).** A permutation of the set $\{1,\ldots,n\}$ is a one-to-one map $a$ of the set onto itself. Its one-line form is $a_1a_2\ldots a_n$ with $a_i=a(i)$, and its two-line form has the positions $1,2,\ldots,n$ in the top row and $a_1,a_2,\ldots,a_n$ in the bottom row. There are $n!$ permutations of $n$ elements. The permutation $12\ldots n$ is the identity.

Node: 5.1-def-permutation · Lean: not yet stated

The count holds because $a_1$ can be chosen in $n$ ways, then $a_2$ in $n-1$ ways, and so on. For instance the one-line form $3\,1\,4\,5\,2$ is the map $a(1)=3$, $a(2)=1$, $a(3)=4$, $a(4)=5$, $a(5)=2$, and its two-line form has the top row $1\,2\,3\,4\,5$ and the bottom row $3\,1\,4\,5\,2$. For $n=4$ the $4!=24$ permutations, listed in dictionary order, begin $1234$, $1243$, $1324$, $1342$, $1423$, $1432$; each of the first elements $1,2,3,4$ begins $6=3!$ of them, which is the same count seen by the first choice.

Regarded as functions, permutations can be composed, undone and decomposed into loops, and these three operations need names before any statistic can be defined.

**Definition C5.5.1.2 (inverse, product, cycles and sign, TAOCP Section 5.1).** The inverse $a^{-1}$ of $a$ satisfies $a^{-1}(a(i))=i$ for all $i$. The product $a\circ b$ is the permutation $i\mapsto a(b(i))$. A cycle of $a$ is a list $(i_1\,i_2\ldots i_k)$ with $a(i_1)=i_2$, $a(i_2)=i_3$, $\ldots$, $a(i_k)=i_1$, where the elements are different. Each element lies in exactly one cycle, which has length $1$ for a fixed point. If $a$ has $c$ cycles, its sign is $\operatorname{sgn}(a)=(-1)^{n-c}$. A permutation with $a\circ a$ equal to the identity is an involution.

Node: 5.1-def-inverse-product · Lean: not yet stated

The product applies $b$ first and then $a$, as in the composition of functions, and the order matters: in general $a\circ b\ne b\circ a$. The cycles are found by following $i,a(i),a(a(i)),\ldots$ until the start returns. A cycle of length $2$ or more is a loop, and an involution is exactly a permutation whose cycles all have length $1$ or $2$.

Take $a=3\,1\,4\,5\,2$ and $b=2\,1\,4\,5\,3$. To invert $a$, read the definition backwards: $a(2)=1$ puts $a^{-1}(1)=2$, $a(5)=2$ puts $a^{-1}(2)=5$, $a(1)=3$ puts $a^{-1}(3)=1$, $a(3)=4$ puts $a^{-1}(4)=3$ and $a(4)=5$ puts $a^{-1}(5)=4$, so $a^{-1}=2\,5\,1\,3\,4$. The product $a\circ b$ has the entries $a(b(1))=a(2)=1$, $a(b(2))=a(1)=3$, $a(b(3))=a(4)=5$, $a(b(4))=a(5)=2$, $a(b(5))=a(3)=4$, so it is $1\,3\,5\,2\,4$. The product $b\circ a$ is $4\,2\,5\,3\,1$, and the two products differ.

The cycles show how the sign behaves. For $a$ the path is $1\to3\to4\to5\to2\to1$, one cycle $(1\,3\,4\,5\,2)$ of length $5$, so $c=1$ and $\operatorname{sgn}(a)=(-1)^{4}=+1$. The permutation $b$ has the cycles $(1\,2)(3\,4\,5)$, so $c=2$ and $\operatorname{sgn}(b)=(-1)^{3}=-1$. The permutation $4\,3\,2\,1\,5\,6$ has the cycles $(1\,4)(2\,3)(5)(6)$; it is an involution, and its sign is $(-1)^{6-4}=+1$.

The sign has been defined by cycles, but a sort never sees cycles; it sees pairs out of order. The next theorem says that the two descriptions give the same number.

**Theorem C5.5.1.3 (the sign is the parity of the inversions).** For every permutation $a$ of $\{1,\ldots,n\}$ with $c$ cycles and $\operatorname{inv}(a)$ inversions, $(-1)^{n-c}=(-1)^{\operatorname{inv}(a)}$. Here an inversion is a pair $i<j$ with $a_i>a_j$ (Section 5.1.1 studies the number of inversions).

Node: 5.1-thm-sign-inversions · Lean: not yet stated

So the parity of the inversions can be read from the cycles, and conversely, whichever is easier to count. On $a=3\,1\,4\,5\,2$ the inversions are $(3,1)$, $(3,2)$, $(4,2)$ and $(5,2)$, so $\operatorname{inv}(a)=4$ is even and $\operatorname{sgn}(a)=+1$, as the cycles gave. For $b=2\,1\,4\,5\,3$ the inversions are $(2,1)$, $(4,3)$ and $(5,3)$, three of them, odd, and $\operatorname{sgn}(b)=-1$.

The products of the example give a test of a different kind. The permutation $a\circ b=1\,3\,5\,2\,4$ has the inversions $(3,2)$, $(5,2)$ and $(5,4)$, so $\operatorname{inv}=3$, and its cycles $(1)(2\,3\,5\,4)$ give $c=2$ and $n-c=3$; both parities are odd. The permutation $b\circ a=4\,2\,5\,3\,1$ has $\operatorname{inv}=7$ (the pairs $(4,2)$, $(4,3)$, $(4,1)$, $(2,1)$, $(5,3)$, $(5,1)$, $(3,1)$) and the cycles $(1\,4\,3\,5)(2)$, so $n-c=3$ again. Both products have sign $-1$, which is $\operatorname{sgn}(a)\operatorname{sgn}(b)=(+1)(-1)$, as it must be when signs multiply.

*Proof.* The idea is to watch both numbers while two neighbouring entries of the one-line form are exchanged. Let $a'$ be $a$ with $a_i$ and $a_{i+1}$ exchanged. Then $a'=a\circ t$, where $t$ exchanges the two numbers $i$ and $i+1$.

First, $\operatorname{inv}(a')=\operatorname{inv}(a)\pm1$. The two entries swap places next to each other, so no third entry lies between them, and the relative order of every other pair of entries is unchanged. Only the pair $(a_i,a_{i+1})$ changes its relative order, so it adds one inversion or removes one.

Second, the number of cycles changes by exactly one. Write $u=i$ and $v=i+1$, so that $a'(u)=a(v)$, $a'(v)=a(u)$ and $a'(x)=a(x)$ for the other $x$. Suppose $u$ and $v$ lie in one cycle of $a$, written $(u\,x_1\ldots x_r\,v\,y_1\ldots y_s)$ with $r,s\ge0$. Then in $a'$ the element $u$ goes to $y_1$ (or to $u$ if $s=0$), and $v$ goes to $x_1$ (or to $v$ if $r=0$). So $a'$ has the two cycles $(u\,y_1\ldots y_s)$ and $(v\,x_1\ldots x_r)$ in place of the one cycle, and $c$ grows by one. Suppose instead that $u$ and $v$ lie in different cycles $(u\,x_1\ldots x_r)$ and $(v\,y_1\ldots y_s)$. Then in $a'$ the element $u$ goes to $y_1$, the last $y_s$ goes to $v$ (as in $a$), $v$ goes to $x_1$, and $x_r$ goes to $u$. The two cycles join into one, $(u\,y_1\ldots y_s\,v\,x_1\ldots x_r)$, and $c$ shrinks by one. In both cases $n-c$ changes by exactly one.

Let $d(a)$ be the parity of $\operatorname{inv}(a)+(n-c(a))$. By the two facts, $d$ does not change when two neighbours are exchanged. If $a$ is not the identity, it has a descent $a_i>a_{i+1}$, and exchanging that pair gives a permutation with one inversion less. After $\operatorname{inv}(a)$ such exchanges the identity is reached. The identity has $c=n$ and no inversion, so $d=0$. Hence $d(a)=0$ for every $a$, which says that $n-c$ and $\operatorname{inv}(a)$ have the same parity. $\blacksquare$

### Algorithms and programs

The cycles are cheap to find, and doing it once by hand gives the sign without counting a single inversion.

**Algorithm C5.5.1.4 (the cycles and the sign of a permutation).** Input: a permutation $a_1\ldots a_n$. Output: its cycles and its sign.

Node: 5.1-alg-cycles · Lean: not yet stated

The idea is to mark each element when it is placed in a cycle; then, for each unmarked element, start a new cycle and follow $a$ until the start is met again.

```text
for i <- 1 to n:  seen[i] <- false
c <- 0
for i <- 1 to n:
    if not seen[i]:
        c <- c + 1
        j <- i
        output "(" 
        while not seen[j]:
            seen[j] <- true
            output j
            j <- a[j]
        output ")"
sign <- (-1)^(n - c)
```

Run it on $a=4\,6\,2\,1\,5\,3$, so $n=6$. At $i=1$ a cycle starts: $1$, then $a_1=4$, then $a_4=1$ is seen, so the cycle is $(1\,4)$. At $i=2$ the path is $2$, $a_2=6$, $a_6=3$, and $a_3=2$ is seen, so the cycle is $(2\,6\,3)$. The values $i=3$ and $i=4$ are already seen and start nothing. At $i=5$ the path is $5$ and $a_5=5$ is seen, so $(5)$. The cycles are $(1\,4)(2\,6\,3)(5)$, so $c=3$ and the sign is $(-1)^{6-3}=-1$. As a check by the theorem, the inversions of $4\,6\,2\,1\,5\,3$ are $(4,2)$, $(4,1)$, $(4,3)$, $(6,2)$, $(6,1)$, $(6,5)$, $(6,3)$, $(2,1)$, $(5,3)$: nine, which is odd.

The invariant is that, at the start of each pass of the outer loop, the elements marked as seen are exactly the union of the cycles output so far. The inner loop follows $j\mapsto a_j$. All the elements on the way are unseen at first, because they belong to the cycle of $i$ and $i$ is unseen. The loop stops when $a_j$ returns to $i$, the first seen element on the path. Both loops terminate, since each pass of the inner loop marks one new element.

The cost follows from the same observation. The inner loop body runs once for each element, $n$ times in all, and the outer loop tests each $i$ once, so the algorithm takes $n$ steps of the inner loop and $n$ tests, in total $O(n)$ operations and $n$ words for the marks.

The tables below are what the later counts can be checked against. Each entry counts the permutations of $n$ elements with a given value of a statistic, found by listing all $n!$ permutations. A descent is a position $i$ with $a_i>a_{i+1}$.

| $n$ | inversions $0,1,2,\ldots$ | descents $0,1,\ldots$ | cycles $1,2,\ldots$ | involutions | even permutations |
|---|---|---|---|---|---|
| 3 | 1, 2, 2, 1 | 1, 4, 1 | 2, 3, 1 | 4 | 3 |
| 4 | 1, 3, 5, 6, 5, 3, 1 | 1, 11, 11, 1 | 6, 11, 6, 1 | 10 | 12 |
| 5 | 1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1 | 1, 26, 66, 26, 1 | 24, 50, 35, 10, 1 | 26 | 60 |

Each row of the inversion column sums to $n!$, and its entries are symmetric, because reversing a permutation turns each inversion into a non-inversion. By the theorem the even permutations are those with an even number of inversions, so the last column is the sum of the entries of the inversion column at even places: for $n=4$ it is $1+5+5+1=12$, and for $n=5$ it is $1+9+20+20+9+1=60$. The cycle column gives the same count from the other side, as the entries with $n-c$ even: for $n=4$ the entries for $c=4$ and $c=2$ add to $1+11=12$.

### The exercises

The opening page of Section 5.1 has no exercises of its own. The exercises of the section follow Sections 5.1.1 to 5.1.4, and each of those chapters has its guide.

### Lean

Nothing in this chapter has a Lean statement of its own. The neighbouring material has: the inversions of a permutation are defined in `TAOCP/V3/S5_1_1.lean` as `TAOCP.S5_1_1.inv`, and the files for Sections 5.1.2 to 5.1.4 follow it. Mathlib supplies the permutations of a finite type as `Equiv.Perm`, their count as `Fintype.card_perm`, the cycle type as `Equiv.Perm.cycleType`, and the sign as `Equiv.Perm.sign`. There the sign is a homomorphism to the units of the integers, not the formula $(-1)^{n-c}$, so Theorem C5.5.1.3 would have to be proved as a bridge between Mathlib's sign and the count of inversions.

### Notes and history

The one-line and two-line forms and the cycle notation are classical. The concept of an inversion, used in Section 5.1.1, goes back to Cramer (1750), in his rule for determinants.
