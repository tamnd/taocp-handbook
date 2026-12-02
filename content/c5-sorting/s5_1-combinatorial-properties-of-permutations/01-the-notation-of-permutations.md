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

The opening text of Section 5.1 is one page. It says that permutations are the input data of a sort, that earlier sections of the book met them in three places (their construction, their cycles and products, and their runs), and that this section adds more properties and then the case with equal elements. This chapter gives the exact terms that the later chapters use. It has no new idea of the book to explain, so it keeps to notation, one theorem on the sign, one algorithm and a table of four statistics.

### The ideas

**Two ways to write a permutation.** A permutation of $\{1,\ldots,n\}$ is a list of the numbers in some order, the one-line form $a_1a_2\ldots a_n$. The two-line form puts the positions above the values. It shows the permutation as a function $i\mapsto a_i$, so that the product and the inverse of functions apply.

**Four statistics.** A sort sees a permutation through numbers: the inversions (pairs out of order), the descents (neighbours out of order), the cycles (the loops of the function $i\mapsto a_i$) and whether the permutation is its own inverse. Each statistic is the cost of some sorting step: a straight insertion moves an element past its inversions, a pass of a bubble sort fixes descents, and a method that sorts in place by swaps works along the cycles.

**Sign and inversions.** The sign of a permutation is $+1$ or $-1$ by the parity of $n$ minus the number of cycles. It equals $(-1)^{\text{inversions}}$. This link joins the cycle view and the sorting view, and the proof uses the same bubble step that a sort uses.

### Definitions, results and proofs

**Definition C5.5.1.1 (permutation and its forms, TAOCP Section 5.1).** A permutation of the set $\{1,\ldots,n\}$ is a one-to-one map $a$ of the set onto itself. Its one-line form is $a_1a_2\ldots a_n$ with $a_i=a(i)$, and its two-line form has the positions $1,2,\ldots,n$ in the top row and $a_1,a_2,\ldots,a_n$ in the bottom row. There are $n!$ permutations of $n$ elements. The permutation $12\ldots n$ is the identity.

Node: 5.1-def-permutation · Lean: not yet stated

*Explanation.* The count $n!$ holds because there are $n$ choices for $a_1$, then $n-1$ for $a_2$, and so on. Section 1.2.5 of the book has two methods that list the permutations.

*Example 1.* The one-line form $3\,1\,4\,5\,2$ is the permutation with $a(1)=3$, $a(2)=1$, $a(3)=4$, $a(4)=5$, $a(5)=2$. Its two-line form has the top row $1\,2\,3\,4\,5$ and the bottom row $3\,1\,4\,5\,2$.

*Example 2.* There are $4!=24$ permutations of four elements. The list starts $1234$, $1243$, $1324$, $1342$, $1423$, $1432$, and each of the first elements $1,2,3,4$ starts $6=3!$ of the $24$.

**Definition C5.5.1.2 (inverse, product, cycles and sign, TAOCP Section 5.1, added by C5 as a block).** The inverse $a^{-1}$ of $a$ satisfies $a^{-1}(a(i))=i$ for all $i$. The product $a\circ b$ is the permutation $i\mapsto a(b(i))$. A cycle of $a$ is a list $(i_1\,i_2\ldots i_k)$ with $a(i_1)=i_2$, $a(i_2)=i_3$, $\ldots$, $a(i_k)=i_1$, where the elements are different. Each element lies in exactly one cycle, which has length $1$ for a fixed point. If $a$ has $c$ cycles, its sign is $\operatorname{sgn}(a)=(-1)^{n-c}$. A permutation with $a\circ a$ equal to the identity is an involution.

Node: 5.1-def-inverse-product · Lean: not yet stated

*Explanation.* The product applies $b$ first and then $a$, as in the composition of functions. The order matters: in general $a\circ b\ne b\circ a$. The cycles of a permutation can be found by following $i,a(i),a(a(i)),\ldots$ until the start returns. An involution has only cycles of length $1$ and $2$.

*Example 1.* Let $a=3\,1\,4\,5\,2$ and $b=2\,1\,4\,5\,3$. The inverse of $a$ is $2\,5\,1\,3\,4$, since $a(2)=1$ puts $a^{-1}(1)=2$, $a(5)=2$ puts $a^{-1}(2)=5$, $a(1)=3$ puts $a^{-1}(3)=1$, $a(3)=4$ puts $a^{-1}(4)=3$ and $a(4)=5$ puts $a^{-1}(5)=4$. The product $a\circ b$ has the entries $a(b(1))=a(2)=1$, $a(b(2))=a(1)=3$, $a(b(3))=a(4)=5$, $a(b(4))=a(5)=2$, $a(b(5))=a(3)=4$: it is $1\,3\,5\,2\,4$. The product $b\circ a$ is $4\,2\,5\,3\,1$, so the two products differ.

*Example 2.* The cycles of $a=3\,1\,4\,5\,2$ are found by $1\to3\to4\to5\to2\to1$: one cycle $(1\,3\,4\,5\,2)$ of length $5$, so $c=1$ and $\operatorname{sgn}(a)=(-1)^{4}=+1$. The permutation $b=2\,1\,4\,5\,3$ has the cycles $(1\,2)(3\,4\,5)$, so $c=2$ and $\operatorname{sgn}(b)=(-1)^{3}=-1$. The permutation $4\,3\,2\,1\,5\,6$ has the cycles $(1\,4)(2\,3)(5)(6)$, it is an involution, and its sign is $(-1)^{6-4}=+1$.

**Theorem C5.5.1.3 (the sign is the parity of the inversions, added by C5).** For every permutation $a$ of $\{1,\ldots,n\}$ with $c$ cycles and $\operatorname{inv}(a)$ inversions, $(-1)^{n-c}=(-1)^{\operatorname{inv}(a)}$. Here an inversion is a pair $i<j$ with $a_i>a_j$ (Section 5.1.1 studies the number of inversions).

Node: 5.1-thm-sign-inversions · Lean: not yet stated

*Explanation.* The theorem lets a reader count the cycles in place of the inversions to find the parity, and conversely. On $a=3\,1\,4\,5\,2$: the inversions are $(3,1)$, $(3,2)$, $(4,2)$ and $(5,2)$, so $\operatorname{inv}(a)=4$, even, and $\operatorname{sgn}(a)=+1$ as found by cycles. For $b=2\,1\,4\,5\,3$ the inversions are $(2,1)$, $(4,3)$ and $(5,3)$: three, odd, and $\operatorname{sgn}(b)=-1$.

*Example 1.* The product $a\circ b=1\,3\,5\,2\,4$ has the inversions $(3,2)$, $(5,2)$ and $(5,4)$, so $\operatorname{inv}=3$. Its cycles are $(1)(2\,3\,5\,4)$, so $c=2$ and $n-c=3$. Both parities are odd.

*Example 2.* The permutation $b\circ a=4\,2\,5\,3\,1$ has $\operatorname{inv}=7$ (the pairs $(4,2)$, $(4,3)$, $(4,1)$, $(2,1)$, $(5,3)$, $(5,1)$, $(3,1)$) and the cycles $(1\,4\,3\,5)(2)$, so $c=2$ and $n-c=3$. Both parities are odd, and $\operatorname{sgn}(a\circ b)=\operatorname{sgn}(b\circ a)=-1=\operatorname{sgn}(a)\operatorname{sgn}(b)$.

*Proof.* The proof compares what happens when two neighbours in the one-line form are exchanged. Let $a'$ be $a$ with $a_i$ and $a_{i+1}$ exchanged. Then $a'=a\circ t$, where $t$ exchanges the two numbers $i$ and $i+1$.

First, $\operatorname{inv}(a')=\operatorname{inv}(a)\pm1$. The two entries swap places next to each other, so no third entry lies between them, and the relative order of every other pair of entries is unchanged. Only the pair $(a_i,a_{i+1})$ changes its relative order, so it adds one inversion or removes one.

Second, the number of cycles changes by exactly one. Write $u=i$ and $v=i+1$, so that $a'(u)=a(v)$, $a'(v)=a(u)$ and $a'(x)=a(x)$ for the other $x$. Suppose $u$ and $v$ lie in one cycle of $a$, written $(u\,x_1\ldots x_r\,v\,y_1\ldots y_s)$ with $r,s\ge0$. Then in $a'$ the element $u$ goes to $y_1$ (or to $u$ if $s=0$), and $v$ goes to $x_1$ (or to $v$ if $r=0$). So $a'$ has the two cycles $(u\,y_1\ldots y_s)$ and $(v\,x_1\ldots x_r)$ in place of the one cycle, and $c$ grows by one. Suppose $u$ and $v$ lie in different cycles $(u\,x_1\ldots x_r)$ and $(v\,y_1\ldots y_s)$. Then in $a'$ the element $u$ goes to $y_1$, the last $y_s$ goes to $v$ (as in $a$), $v$ goes to $x_1$, and $x_r$ goes to $u$. The two cycles join into one, $(u\,y_1\ldots y_s\,v\,x_1\ldots x_r)$, and $c$ shrinks by one. In both cases $n-c$ changes by exactly one.

Let $d(a)$ be the parity of $\operatorname{inv}(a)+(n-c(a))$. By the two facts, $d$ does not change when two neighbours are exchanged. If $a$ is not the identity, it has a descent $a_i>a_{i+1}$, and exchanging that pair gives a permutation with one inversion less. After $\operatorname{inv}(a)$ such exchanges the identity is reached. The identity has $c=n$ and no inversion, so $d=0$. Hence $d(a)=0$ for every $a$, which says that $n-c$ and $\operatorname{inv}(a)$ have the same parity. $\blacksquare$

### Algorithms and programs

**Algorithm C5.5.1.4 (the cycles and the sign of a permutation, added by C5).** Input: a permutation $a_1\ldots a_n$. Output: its cycles and its sign.

Node: 5.1-alg-cycles · Lean: not yet stated

*The idea.* Mark each element when it is placed in a cycle. For each unmarked element start a new cycle and follow $a$ until the start is met again.

*The steps.*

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

*A worked run.* Take $a=4\,6\,2\,1\,5\,3$, so $n=6$. At $i=1$ the cycle starts: $1$, then $a_1=4$, then $a_4=1$ is seen, so the cycle is $(1\,4)$. At $i=2$: $2$, $a_2=6$, $a_6=3$, $a_3=2$ is seen, so $(2\,6\,3)$. At $i=3$, $i=4$ the elements are seen. At $i=5$: $5$, $a_5=5$ is seen, so $(5)$. The cycles are $(1\,4)(2\,6\,3)(5)$, so $c=3$ and the sign is $(-1)^{6-3}=-1$. The inversions of $4\,6\,2\,1\,5\,3$ are $(4,2)$, $(4,1)$, $(4,3)$, $(6,2)$, $(6,1)$, $(6,5)$, $(6,3)$, $(2,1)$, $(5,3)$: nine, odd, in agreement with the theorem.

*Correctness.* Invariant: at the start of each pass of the outer loop, the elements marked as seen are exactly the union of the cycles output so far. The inner loop follows $j\mapsto a_j$. All the elements on the way are unseen at first, because they belong to the cycle of $i$ and $i$ is unseen. The loop stops when $a_j$ returns to $i$, the first seen element on the path. The loops run a finite number of times, since each pass of the inner loop marks one new element.

*Cost.* The inner loop body runs once for each element, $n$ times in all. The outer loop tests each $i$ once, so the algorithm takes $n$ steps of the inner loop and $n$ tests, in total $O(n)$ operations and $n$ words for the marks.

*Table 1.* The numbers of permutations of $n$ elements with a given value of four statistics, computed by listing all $n!$ permutations. A descent is a position $i$ with $a_i>a_{i+1}$.

| $n$ | inversions $0,1,2,\ldots$ | descents $0,1,\ldots$ | cycles $1,2,\ldots$ | involutions | even permutations |
|---|---|---|---|---|---|
| 3 | 1, 2, 2, 1 | 1, 4, 1 | 2, 3, 1 | 4 | 3 |
| 4 | 1, 3, 5, 6, 5, 3, 1 | 1, 11, 11, 1 | 6, 11, 6, 1 | 10 | 12 |
| 5 | 1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1 | 1, 26, 66, 26, 1 | 24, 50, 35, 10, 1 | 26 | 60 |

Each row of the inversion column sums to $n!$, and its entries are symmetric. By the theorem, the even permutations are those with an even number of inversions, so the last column is the sum of the entries of the inversion column at even places: for $n=4$ it is $1+5+5+1=12$, and for $n=5$ it is $1+9+20+20+9+1=60$. The cycle column gives the same count as the entries with $n-c$ even: for $n=4$ the entries for $c=4$ and $c=2$ add to $1+11=12$.

### The exercises

The opening text of Section 5.1 has no exercise. The exercises of the section are printed after Sections 5.1.1 to 5.1.4 and are listed in those chapters.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has no file for the opening text of Section 5.1, so the items of this chapter are not stated in Lean yet. The next sections have files: `TAOCP/V3/S5_1_1.lean` for the inversions of a permutation, as `TAOCP.S5_1_1.inv`, and `TAOCP/V3/S5_1_2.lean`, `TAOCP/V3/S5_1_3.lean` and `TAOCP/V3/S5_1_4.lean`. They are described in the Lean paragraphs of those chapters. Mathlib has the permutations of a finite type as `Equiv.Perm`, the count `Fintype.card_perm`, the sign `Equiv.Perm.sign` with the rules `Equiv.Perm.sign_mul` and `Equiv.Perm.sign_inv`, and the cycle type `Equiv.Perm.cycleType`. The definition of the sign in Mathlib is not the formula $(-1)^{n-c}$ but a homomorphism to the units of the integers, so the theorem of this chapter is a statement about inversions that has to be proved as a bridge.

### Notes and history

The one-line and two-line forms and the cycle notation are classical. The concept of an inversion, used in Section 5.1.1, goes back to Cramer (1750), in his rule for determinants.
