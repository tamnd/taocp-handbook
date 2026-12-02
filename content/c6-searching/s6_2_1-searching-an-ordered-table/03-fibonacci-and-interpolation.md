---
title: Fibonacci search and interpolation search
follows: "6.2.1"
nodes: ["6.2.1-def-fibonacci-tree", "Algorithm 6.2.1F", "6.2.1-thm-fibonacci", "Program 6.2.1F", "6.2.1-(8)", "Algorithm 6.2.1I", "6.2.1-note-interpolation"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Fibonacci search and interpolation search

### Overview

On a machine where a shift or a division is slow, the halving of binary search is an expense. The Fibonacci search avoids it by cutting the table in the ratio of two consecutive Fibonacci numbers, so that the whole search needs only addition and subtraction. It makes more comparisons than binary search, and the section computes by how much. Interpolation search starts from a different observation: if the keys are spread evenly, their values say where the argument must be, and a probe can go there at once. This file treats the exact mean cost of the first method and the plain facts about the second.

### The ideas

Let a table have $F_{k+1}-1$ keys and probe at $F_k$. The left part has $F_{k-1}-1$ keys and the right part has $F_{k-2}-1$ keys, and both sizes are again of the form $F_{r+1}-1$, so the same rule applies to each part. The state of the search is small: the probe $i$ and the two Fibonacci numbers $p$ and $q$ that go with the current part are enough, and each step gives the next $i$, $p$ and $q$ by one addition or subtraction.

Interpolation works on values, not on positions. If the keys are spread evenly between $K_l$ and $K_u$, the key $K$ lies near the position $l+(u-l)\frac{K-K_l}{K_u-K_l}$, and the method probes there.

### Definitions, results and proofs

Let $F_0=0$, $F_1=1$ and $F_{r+2}=F_{r+1}+F_r$. The values $F_2,\ldots,F_{13}$ are $1,2,3,5,8,13,21,34,55,89,144,233$. The shape of the search is a tree, defined by the same recursion as the numbers.

**Definition C6.6.2.1.17 (Fibonacci tree).** The Fibonacci tree of order $k$ is a binary tree with internal nodes numbered in symmetric order. For $k=0$ and $k=1$ it is the empty tree, a single external node. For $k\ge2$ the root has the number $F_k$. The left subtree is the Fibonacci tree of order $k-1$. The right subtree is the Fibonacci tree of order $k-2$, with every number raised by $F_k$.

Node: 6.2.1-def-fibonacci-tree · Lean: not yet stated

The order $k$ tree has $F_{k+1}-1$ internal nodes, so the numbers run from $1$ to $F_{k+1}-1$. This follows by induction: the two subtrees have $F_k-1$ and $F_{k-1}-1$ nodes, and $(F_k-1)+(F_{k-1}-1)+1=F_{k+1}-1$. The numbers fit, because the left subtree takes $1,\ldots,F_{k-1}-1$, the root has $F_k=F_{k-1}+F_{k-2}$, and the right subtree has the numbers from $F_k+1$ up. A table with $N=F_{k+1}-1$ keys then has one external node for each of the $N+1=F_{k+1}$ gaps.

Order $4$ has $N=4$ nodes. The root is $F_4=3$, the left subtree is the order $3$ tree and the right subtree is the order $2$ tree shifted by $3$. The order $3$ tree has the root $F_3=2$ with the left child $1$ and no right child, and the order $2$ tree is the single node $1$, which becomes the node $4$. The whole tree has the root $3$, the left child $2$ with its own left child $1$, and the right child $4$. Order $5$ shows how the pattern grows. It has $N=7$ nodes and the root $F_5=5$. The left subtree is the order $4$ tree on $1,\ldots,4$, and the right subtree is the order $3$ tree shifted by $5$: the root $7$ with the left child $6$. So the node $5$ has the left child $3$, with the children $2$ and $4$ and the grandchild $1$ below $2$, and the right child $7$ with the left child $6$.

How good is this tree? The answer is a recurrence for its internal path length, which has a closed form.

**Theorem C6.6.2.1.18 (path length of the Fibonacci tree).** Let $I_k$ be the internal path length of the Fibonacci tree of order $k$, that is, the sum of the levels of its internal nodes (the root is at level $0$). Then $I_0=I_1=I_2=0$, and for $k\ge2$
$$I_k=I_{k-1}+I_{k-2}+F_{k+1}-2,\qquad I_k=\frac{(k-4)F_k+(3k-10)F_{k+1}}{5}+2.$$
$$\text{The height of the tree is }k-2\text{ for }k\ge2\text{: the largest level of an internal node is }k-2.$$

Node: 6.2.1-thm-fibonacci · Lean: not yet stated

A successful search that ends at a node on level $l$ makes $l+1$ comparisons, so the mean number of comparisons of a successful search is $C=1+I_k/N$ with $N=F_{k+1}-1$, and the largest number is $k-1$.

For $k=4$ the recurrence gives $I_4=I_3+I_2+F_5-2=1+0+3=4$. The tree of order $4$ has the nodes $3$ (level $0$), $2$ and $4$ (level $1$), $1$ (level $2$), so the sum is $0+1+1+2=4$ as well, and the formula gives $(0\cdot3+2\cdot5)/5+2=4$. For $k=5$, $I_5=4+1+F_6-2=11$ and the formula gives $(1\cdot5+5\cdot8)/5+2=11$.

*Proof.* The recurrence comes from the shape of the tree, and the closed form is checked by induction. The trees of order $0$, $1$ and $2$ have at most one node, at level $0$, so $I_0=I_1=I_2=0$. For $k\ge2$ every node of a subtree is one level deeper in the whole tree. The left subtree has $F_k-1$ nodes and the right one has $F_{k-1}-1$ nodes. So $I_k=I_{k-1}+(F_k-1)+I_{k-2}+(F_{k-1}-1)=I_{k-1}+I_{k-2}+F_{k+1}-2$.

For the closed form put $G_k=5(I_k-2)$ and claim $G_k=(k-4)F_k+(3k-10)F_{k+1}$. For $k=0$ the claim reads $-10=-10$, and for $k=1$ it reads $-3-7=-10$. Both agree with $I_0=I_1=0$. Let $k\ge2$ and let the claim hold for $k-1$ and $k-2$. The recurrence gives $G_k=G_{k-1}+G_{k-2}+5F_{k+1}$, because $I_k-2=(I_{k-1}-2)+(I_{k-2}-2)+F_{k+1}$. Insert the claim, and put $F_{k-2}=F_k-F_{k-1}$. Then $G_{k-1}+G_{k-2}=(3k-15)F_{k-1}+(4k-19)F_k$. Put $F_{k-1}=F_{k+1}-F_k$ to get $(3k-15)F_{k+1}+(k-4)F_k$. Adding $5F_{k+1}$ gives $(3k-10)F_{k+1}+(k-4)F_k=G_k$.

For the height, let $H_k$ be the largest level of a node of the order $k$ tree, with $H_0=H_1=-1$ for the empty trees. Then $H_2=0$ and $H_k=1+\max(H_{k-1},H_{k-2})$ for $k\ge2$. The sequence $H_0,H_1,H_2,\ldots=-1,-1,0,\ldots$ does not decrease, by induction, so $H_k=1+H_{k-1}$ and $H_k=k-2$. $\square$

Numbers show what the formulas mean. For $N=F_{k+1}-1$ the table gives the mean $C$ of a successful search with the Fibonacci tree and $C_N$ of binary search (the formula of 6.2.1 for the binary tree), the largest numbers of comparisons of both, and the mean of a failed search of the Fibonacci tree, which is $(I_k+2N)/(N+1)$ by the relation $E=I+2N$ of 6.2.

| $k$ | $N$ | $I_k$ | $C$, Fibonacci | $C_N$, binary | largest, Fibonacci | largest, binary | failure mean, Fibonacci |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 1 | 3/2 = 1.5000 | 3/2 = 1.5000 | 2 | 2 | 5/3 = 1.6667 |
| 4 | 4 | 4 | 2 = 2.0000 | 2 = 2.0000 | 3 | 3 | 12/5 = 2.4000 |
| 5 | 7 | 11 | 18/7 = 2.5714 | 17/7 = 2.4286 | 4 | 3 | 25/8 = 3.1250 |
| 6 | 12 | 26 | 19/6 = 3.1667 | 37/12 = 3.0833 | 5 | 4 | 50/13 = 3.8462 |
| 7 | 20 | 56 | 19/5 = 3.8000 | 37/10 = 3.7000 | 6 | 5 | 32/7 = 4.5714 |
| 8 | 33 | 114 | 49/11 = 4.4545 | 47/11 = 4.2727 | 7 | 6 | 90/17 = 5.2941 |
| 9 | 54 | 223 | 277/54 = 5.1296 | 89/18 = 4.9444 | 8 | 6 | 331/55 = 6.0182 |
| 10 | 88 | 424 | 64/11 = 5.8182 | 62/11 = 5.6364 | 9 | 7 | 600/89 = 6.7416 |
| 11 | 143 | 789 | 932/143 = 6.5175 | 69/11 = 6.2727 | 10 | 8 | 1075/144 = 7.4653 |
| 12 | 232 | 1444 | 419/58 = 7.2241 | 1609/232 = 6.9353 | 11 | 8 | 1908/233 = 8.1888 |

The two methods agree for $k\le4$, and from $k=5$ on the Fibonacci search makes more comparisons, both on the mean and in the worst case. Its gain is the loop without shifts. For large $k$ the gap is a fixed fraction of the work. Since $F_k/F_{k+1}\to1/\varphi$, the closed form gives $C/k\to(1/\varphi+3)/5=(\varphi+2)/5=\varphi/\sqrt5\approx0.7236$, while binary search has $C_N\approx\lg N=k\lg\varphi\approx0.6942\,k$. The step from the closed form to this limit uses $1/\varphi=\varphi-1$ and $\varphi^2=\varphi+1$.

### Algorithms and programs

The search walks down the tree just defined, and the point is that each move is one addition or subtraction.

**Algorithm C6.6.2.1.19 (Fibonacci search).** Input: keys $K_1<\cdots<K_N$ with $N+1=F_{k+1}$ and $k\ge2$, and an argument $K$. Output: the position of $K$, or failure.

Node: Algorithm 6.2.1F · Lean: not yet stated

Keep the number $i$ of the current node and the two Fibonacci numbers $p$ and $q$ of its subtree. After "less" go to the left child, and after "greater" to the right child.

```text
function fibonacci_search(K, key[1..N], k):
    i <- F[k]; p <- F[k-1]; q <- F[k-2]
    loop:
        if K = key[i]: return i
        if K < key[i]:
            if q = 0: return failure
            i <- i - q
            (p, q) <- (q, p - q)
        else:
            if p = 1: return failure
            i <- i + q
            p <- p - q
            q <- q - p
```

The loop stands at a node $i$ whose subtree has the order $r\ge2$, with $p=F_{r-1}$ and $q=F_{r-2}$. The subtree covers the positions $i-F_r+1,\ldots,i-F_r+F_{r+1}-1$, and $i-F_r$ is the number of the node above the subtree on the left, or $0$. If $K$ is in the table, it is in this range, and the moves keep that true. The left child has the order $r-1$ and the number $i-F_r+F_{r-1}=i-F_{r-2}=i-q$, and the new pair is $(F_{r-2},F_{r-3})=(q,p-q)$. The right child has the order $r-2$, and the base of its numbers is $i$, so its number is $i+F_{r-2}=i+q$. The new $p$ is $F_{r-3}=p-q$, and the new $q$ is $F_{r-4}=F_{r-2}-F_{r-3}=q-(p-q)$, which is $q-p$ with the new $p$. The left subtree is empty exactly when $r=2$, that is $q=F_0=0$, and the right subtree is empty exactly when $r\le3$, that is $p=F_1=F_2=1$. In both cases $K$ is not in the table, because the range has no position left.

A run on $k=6$, so $N=12$, with the keys $7,15,22,31,38,44,53,60,68,75,83,91$, starts at $i=F_6=8$, $p=F_5=5$, $q=F_4=3$. For $K=53$:

| step | $i$ | $K_i$ | $K$ | outcome | next $(i,p,q)$ |
|---|---|---|---|---|---|
| 1 | 8 | 60 | 53 | less | (5, 3, 2) |
| 2 | 5 | 38 | 53 | greater | (7, 1, 1) |
| 3 | 7 | 53 | 53 | found | |

For $K=31$ the steps are: $i=8$, less, to $(5,3,2)$; $i=5$ with $K_5=38$, less, to $(3,2,1)$; $i=3$ with $K_3=22$, greater, to $(4,1,0)$; $i=4$ with $K_4=31$, found, in $4$ comparisons. A failure shows the test $q=0$ at work. For $K=40$ the steps are: $i=8$, less, to $(5,3,2)$; $i=5$, greater, to $(7,1,1)$; $i=7$ with $K_7=53$, less, to $(6,1,0)$; $i=6$ with $K_6=44$, less, and $q=0$, so the search fails after $4$ comparisons.

The cost is one comparison per node on the path. By the theorem on the path length, the mean over the $N$ keys is $1+I_k/N$ and the largest number is $k-1$. A failed search ends at an external node, so its mean is $(I_k+2N)/(N+1)$. For $N=12$ the success mean is $19/6$ and the failure mean is $50/13$.

The algorithm needs $N+1=F_{k+1}$. For other $N$ the table can be padded with dummy keys larger than all keys, or the first probe can be changed. Exercise 6.2.1-14 asks for such an extension, and Exercise 6.2.1-19 for its running time.

**Program C6.6.2.1.20 (Fibonacci search in MIX, TAOCP Program 6.2.1F).** The program of the book keeps $i$ in an index register and $p-1$ and $q-1$ in two others, so the test $p=1$ becomes a test for zero. Its loop has two copies, one with $p-1$ in the first of the two registers and $q-1$ in the second, and one with the roles exchanged.

Node: Program 6.2.1F · Lean: not yet stated

A "less" outcome must replace $(p,q)$ by $(q,p-q)$. With two copies of the loop no exchange is needed: the program subtracts $q$ from $i$ and from $p$ and jumps to the other copy, where the registers play the opposite roles. A level costs $6u$ after "less" (the comparison $2u$, two jumps and two subtractions) and $8u$ after "greater" (the comparison $2u$, three jumps and three index updates).

The counts of the two outcomes give the running time.

**Analysis C6.6.2.1.21 (the counts and the running time of Fibonacci search, TAOCP Eqs. 6.2.1-(8) and 6.2.1-(9)).** Let $C$ be the number of comparisons, $C_1$ the number of "less" outcomes and $C_2-S$ the number of "greater" outcomes, with $S=1$ for a success. Over a successful search of the tree of order $k$ the means are $C\approx\varphi k/\sqrt5$, $C_1\approx k/\sqrt5$ and $C_2-S\approx k/(\varphi\sqrt5)$, each up to $O(1)$, and the largest values are $k-1$, $k-1$ and $\lfloor k/2\rfloor$. The program of the book has the mean time $\tfrac15\bigl((18+4\varphi)k+31-26\varphi\bigr)u\approx(7.050\lg N+1.08)u$ for a success, and about $(9-3\varphi)u\approx4.15u$ more for a failure.

Node: 6.2.1-(8) · Lean: not yet stated

A "less" outcome leaves a subtree of order $r-1$ out of order $r$, and a "greater" outcome one of order $r-2$, the smaller part. So "less" is about $\varphi\approx1.618$ times as frequent as "greater", and the sum of the two means is $k(1+1/\varphi)/\sqrt5=\varphi k/\sqrt5$, the slope of the theorem on the path length. The largest number of "greater" outcomes is $\lfloor k/2\rfloor$ because each of them lowers the order by $2$.

The slope of the time comes from the costs of a level, weighted by these frequencies. The mean time per $k$ is $6\cdot\frac1{\sqrt5}+8\cdot\frac1{\varphi\sqrt5}=\frac{6+8(\varphi-1)}{\sqrt5}=\frac{8\varphi-2}{\sqrt5}$. Since $\sqrt5=2\varphi-1$ and $\varphi^2=\varphi+1$, $(8\varphi-2)(2\varphi-1)=16\varphi^2-12\varphi+2=4\varphi+18$, so $\frac{8\varphi-2}{\sqrt5}=\frac{(8\varphi-2)\sqrt5}{5}=\frac{18+4\varphi}5\approx4.894$. With $N+1=F_{k+1}\approx\varphi^{k+1}/\sqrt5$, $k\approx\log_\varphi N+\log_\varphi\sqrt5-1$, and $\frac{18+4\varphi}{5\lg\varphi}\approx7.050$ is the coefficient of $\lg N$. The constant $\frac{31-26\varphi}5+\frac{18+4\varphi}5(\log_\varphi\sqrt5-1)\approx1.08$ follows. The worst case is a path of $k-1$ "less" outcomes, about $6k\approx8.64\lg N$ units, slightly slower than the uniform search, while the mean is faster than its $8.5\lg N$.

The last method leaves comparisons of positions behind.

**Algorithm C6.6.2.1.22 (interpolation search).** Input: keys $K_1<\cdots<K_N$ of numbers and an argument $K$. Output: the position of $K$, or failure.

Node: Algorithm 6.2.1I · Lean: not yet stated

Keep a window $l..u$. If $K$ is outside $[K_l,K_u]$, it is not in the table. Otherwise probe the position given by linear interpolation between the two end keys, and cut the window at the probe.

```text
function interpolation_search(K, key[1..N]):
    l <- 1; u <- N
    while l <= u and key[l] <= K and K <= key[u]:
        if l = u: i <- l
        else: i <- l + floor((K - key[l]) * (u - l) / (key[u] - key[l]))
        if K = key[i]: return i
        if K < key[i]: u <- i - 1
        else: l <- i + 1
    return failure
```

If $K$ is in the table, its position lies in $l..u$, and each pass removes at least the probed position from the window, so the loop ends. At the probe, $K_l\le K\le K_u$ gives $0\le(K-K_l)(u-l)/(K_u-K_l)\le u-l$, so $l\le i\le u$, and the division is by a positive number because $l<u$ and the keys increase.

Take the nine keys $3,8,12,13,20,29,41,66,94$ and $K=41$. First $l=1$, $u=9$, and $i=1+\lfloor38\cdot8/91\rfloor=1+3=4$. Since $K_4=13<41$, set $l=5$. Then $i=5+\lfloor21\cdot4/74\rfloor=5+1=6$ and $K_6=29<41$, so $l=7$. Then $i=7+\lfloor0\cdot2/53\rfloor=7$ and $K_7=41$: found after $3$ comparisons. For $K=15$ the probes are $i=2$ ($K_2=8<15$, so $l=3$), $i=3$ ($K_3=12<15$, so $l=4$), $i=4$ ($K_4=13<15$, so $l=5$). Now $K_5=20>15$, the loop test fails and the search ends after $3$ comparisons. For $K=2$ the first test fails, and the loop body makes no comparison with the table.

Each pass removes at least one position, so there are at most $N$ comparisons, and the bound is reached. For the ten keys $1,2,\ldots,9,10^6$ and $K=9$ every probe lands on the left end of the window, and the search needs $9$ comparisons. A single huge key spoils the estimate, because the interpolation assumes that the keys are spread evenly. For keys drawn independently from a uniform distribution the mean is much smaller. The result of Yao and Yao, quoted here without proof, is that a suitable form of the method makes about $\lg\lg N$ comparisons on the mean (Exercise 6.2.1-22). The heuristic reason is this. On random keys, one probe of binary search cuts an uncertainty of $n$ positions to about $n/2$, while one probe of interpolation search cuts it to about $\sqrt n$, the size of the random error of the estimate. After $t$ probes the uncertainty is about $N^{1/2^t}$, which falls to a constant when $t\approx\lg\lg N$. Exercise 6.2.1-22 makes this precise, and nothing is claimed here for the plain form above.

### The exercises

Exercises 1 to 6 concern binary search, 7 to 11 the uniform search, 12 and 13 Shar's search, 14 to 20 the Fibonacci search and the general split ratio, 21 and 22 interpolation search, and 23 to 30 variants: the two-way comparison, the search in a complete binary tree, the level counts of a tree, parallel search, Thue trees and searches in a permuted table. Exercise 1, on the invariant of binary search, is the place to start. Exercise 14 extends Fibonacci search to any $N$, and Exercise 19, on the running time of that extension, is the hardest in the section at rating 42. Exercise 22 turns the heuristic for interpolation search into a theorem.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.2.1-1 | 21 | ▶ | X3, Exercise 6.2.1-1 |
| 6.2.1-2 | 22 | ▶ | X3, Exercise 6.2.1-2 |
| 6.2.1-3 | 15 |  | X3, Exercise 6.2.1-3 |
| 6.2.1-4 | 20 |  | X3, Exercise 6.2.1-4 |
| 6.2.1-5 | 24 | M | X3, Exercise 6.2.1-5 |
| 6.2.1-6 | 28 |  | X3, Exercise 6.2.1-6 |
| 6.2.1-7 | 22 | ▶ M | X3, Exercise 6.2.1-7 |
| 6.2.1-8 | 20 | M | X3, Exercise 6.2.1-8 |
| 6.2.1-9 | 20 |  | X3, Exercise 6.2.1-9 |
| 6.2.1-10 | 21 |  | X3, Exercise 6.2.1-10 |
| 6.2.1-11 | 26 | M | X3, Exercise 6.2.1-11 |
| 6.2.1-12 | 20 |  | X3, Exercise 6.2.1-12 |
| 6.2.1-13 | 24 | M | X3, Exercise 6.2.1-13 |
| 6.2.1-14 | 21 |  | X3, Exercise 6.2.1-14 |
| 6.2.1-15 | 19 | M | X3, Exercise 6.2.1-15 |
| 6.2.1-16 | 21 |  | X3, Exercise 6.2.1-16 |
| 6.2.1-17 | 21 | M | X3, Exercise 6.2.1-17 |
| 6.2.1-18 | 30 | M | X3, Exercise 6.2.1-18 |
| 6.2.1-19 | 42 | M | X3, Exercise 6.2.1-19 |
| 6.2.1-20 | 22 | M | X3, Exercise 6.2.1-20 |
| 6.2.1-21 | 20 |  | X3, Exercise 6.2.1-21 |
| 6.2.1-22 | 41 | M | X3, Exercise 6.2.1-22 |
| 6.2.1-23 | 25 | ▶ | X3, Exercise 6.2.1-23 |
| 6.2.1-24 | 23 | ▶ | X3, Exercise 6.2.1-24 |
| 6.2.1-25 | 25 | ▶ M | X3, Exercise 6.2.1-25 |
| 6.2.1-26 | 22 |  | X3, Exercise 6.2.1-26 |
| 6.2.1-27 | 30 | M | X3, Exercise 6.2.1-27 |
| 6.2.1-28 | 23 | M | X3, Exercise 6.2.1-28 |
| 6.2.1-29 | 22 | ▶ | X3, Exercise 6.2.1-29 |
| 6.2.1-30 | 27 |  | X3, Exercise 6.2.1-30 |

### Lean

The Lean file for this section does not state Fibonacci search or interpolation search. It uses the Fibonacci numbers of Mathlib only to count the leaves of the Thue trees (Exercise 6.2.1-28, treated with the first file). The Fibonacci tree, the algorithms and the closed form of the path length of this file therefore rest on the proofs above. The table can be reproduced in two independent ways, by running the algorithm on every key and by evaluating the closed form.

### Notes and history

The Fibonacci search uses only addition and subtraction, which was an advantage on machines with a slow shift or division. The table shows its price: a mean that is $0.18$ to $0.29$ comparisons above that of binary search for $8\le k\le12$. Fibonacci search was published by D. E. Ferguson in 1960. It differs from the numerical method also called Fibonacci search, which locates the maximum of a unimodal function. Trees with the shape of the Fibonacci trees appear in the work of Axel Thue around 1910 (Exercise 6.2.1-28). The interpolation search is the method that a reader uses by hand on a dictionary. W. W. Peterson proposed it in 1957, and a correct analysis of its mean came much later, with the work of A. C. Yao and F. F. Yao (Exercise 6.2.1-22). Its worst case is as bad as that of sequential search, so a program that needs a safe bound should switch to binary search after a few passes.
