---
title: Binary search
follows: "6.2.1"
nodes: ["6.2.1-def-binary-tree", "Algorithm 6.2.1B", "6.2.1-lem-tree", "Theorem 6.2.1B", "6.2.1-(3)", "6.2.1-(4)", "6.2.1-(5)", "Program 6.2.1B", "6.2.1-table-C"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Binary search

### Overview

When the keys are in order, one probe can cut the table in half, and that is the whole of binary search. What deserves proof is that nothing does better: among all methods that work by comparing the argument with keys, binary search has the least mean number of comparisons, for a successful search and for a failed one. The section makes this exact, gives the means for every table size up to $40$, and then asks what the method costs in time on MIX, where a comparison is only part of the price of a pass.

### The ideas

Keep a window. The search holds two numbers $l$ and $u$ with the property that the argument, if it is in the table at all, stands at a position from $l$ to $u$. It probes the middle position of the window; a "less" outcome moves $u$ to just below the probe, and a "greater" outcome moves $l$ to just above it.

Seen as a tree of the model of 6.2, the method has the middle key at the root and the trees of the two halves below it. Such a tree is as full as a binary tree can be: its external nodes lie on two adjacent levels. That is the property that makes it optimal, because the cost of a failed search is the depth of an external node, and the sum of the depths of $N+1$ external nodes is least when the nodes are as close to the root as possible. The sum then has a closed form, and Hibbard's relation of 6.2 turns the formula for failures into one for successes.

Comparisons are not time, however. A program for binary search does arithmetic on the window at every pass, and the MIX program below spends $19$ time units per comparison, so the arithmetic is the larger part of the cost. That is the reason for the methods of the next two files.

### Definitions, results and proofs

To talk about the comparisons of the method as a tree, the tree has to be defined from the size of the table alone.

**Definition C6.6.2.1.1 (the binary tree of order $N$).** The tree $T_N$ of binary search is built by the rule: $T_0$ is one external node. For $N\ge1$ the root of $T_N$ is the internal node $\lceil N/2\rceil$. Its left subtree is $T_{\lceil N/2\rceil-1}$. Its right subtree is $T_{\lfloor N/2\rfloor}$ with all internal labels increased by $\lceil N/2\rceil$.

Node: 6.2.1-def-binary-tree · Lean: `TAOCP.S6_2_1.bsTree`

The left half holds the keys below the middle and the right half the keys above it. The two halves have $\lceil N/2\rceil-1$ and $\lfloor N/2\rfloor$ keys, so they differ in size by at most one, and this balance at every node is what keeps the tree shallow.

For $N=5$ the root is $3$. The left subtree is $T_2$, the root $1$ with the right child $2$, and the right subtree is $T_2$ shifted by $3$, the root $4$ with the right child $5$. The internal depths are $0$ for $3$, $1$ for $1$ and $4$, and $2$ for $2$ and $5$. An even size shows the lopsidedness that remains: $T_4$ has the root $2$, the left subtree $T_1$ (the node $1$), and the right subtree $T_2$ shifted by $2$, the node $3$ with the right child $4$. Here the depths are $0$ for $2$, $1$ for $1$ and $3$, and $2$ for $4$, and the right side is one key larger than the left.

The next question is whether this tree is really the tree of the algorithm, so that theorems about trees apply to the program.

**Lemma C6.6.2.1.2 (the tree of binary search).** The comparisons of the algorithm on a table of $N$ keys follow the tree $T_N$. That is, the first probe is the root of $T_N$, and the later probes follow the subtrees.

Node: 6.2.1-lem-tree · Lean: `TAOCP.S6_2_1.sum_count_eq`

For the $11$ keys of the worked run of Algorithm C6.6.2.1.6 below, $T_{11}$ has the root $6$, with $T_5$ on the left and $T_5$ shifted by $6$ on the right. The search for $K=63$ goes to $6$, then to $9$ (the root of the shifted $T_5$ is $3+6$), then to $7$ (the left child of the root of $T_5$ is $1$, shifted to $1+6$). These are the probes of the run for $K=63$ below.

*Proof.* The idea is that a window is a smaller table, and the algorithm treats it as one. A pass with window $l..u$ on a table of $u-l+1=n$ keys probes $i=\lfloor(l+u)/2\rfloor=l-1+\lfloor(n+1)/2\rfloor=l-1+\lceil n/2\rceil$. For $l=1$ and $n=N$ this is $\lceil N/2\rceil$, the root of $T_N$. After a "less" outcome the window is $l..i-1$, a table of $\lceil n/2\rceil-1$ keys with the same $l$. After a "greater" outcome the window is $i+1..u$, a table of $n-\lceil n/2\rceil=\lfloor n/2\rfloor$ keys, with positions shifted by $i=l-1+\lceil n/2\rceil$. So the later probes are the probes of the same algorithm on the two smaller tables, with the shift, and this is the recursive definition of $T_N$. $\blacksquare$

With the tree in hand, the first thing to settle is the worst case.

**Theorem C6.6.2.1.3 (the number of comparisons of binary search).** Let $k$ be the integer with $2^{k-1}\le N<2^k$, that is $k=\lfloor\lg N\rfloor+1$. A successful search makes at least $1$ and at most $k=\lceil\lg(N+1)\rceil$ comparisons. If $N=2^k-1$, every failed search makes $k$ comparisons. If $2^{k-1}\le N<2^k-1$, a failed search makes $k-1$ or $k$ comparisons.

Node: Theorem 6.2.1B · Lean: `TAOCP.S6_2_1.count_le_log`

The worst case $\lfloor\lg N\rfloor+1$ equals $\lceil\lg(N+1)\rceil$, the lower bound of 6.2 for any method of comparisons, so binary search is best possible in the worst case.

For $N=11$, $k=4$ because $8\le11<16$. A success makes $1$ to $4$ comparisons and a failure $3$ or $4$, since the $12$ external nodes lie at the depths $\lfloor\lg12\rfloor=3$ and $\lceil\lg12\rceil=4$. For $N=7=2^3-1$ the tree is perfect: $k=3$, every failure makes $3$ comparisons and each success $1$ to $3$.

*Proof.* The key step is a statement about depths: in $T_N$ every external node has a depth $d$ with $\lfloor\lg n\rfloor\le d\le\lceil\lg n\rceil$, where $n=N+1$ is the number of external nodes. Induct on $n$. For $n=1$ the tree $T_0$ has one external node at depth $0=\lg1$. For $n\ge2$ the root has two subtrees with $\lfloor n/2\rfloor$ and $\lceil n/2\rceil$ external nodes, because $T_N$ has $\lceil N/2\rceil=\lfloor(N+1)/2\rfloor=\lfloor n/2\rfloor$ external nodes on the left and $\lfloor N/2\rfloor+1=\lceil n/2\rceil$ on the right. By the induction hypothesis the depths in a subtree with $m$ external nodes lie between $\lfloor\lg m\rfloor$ and $\lceil\lg m\rceil$. For $n\ge2$, $\lfloor\lg\lfloor n/2\rfloor\rfloor=\lfloor\lg n\rfloor-1$ and $\lceil\lg\lceil n/2\rceil\rceil=\lceil\lg n\rceil-1$, and also $\lfloor\lg\lfloor n/2\rfloor\rfloor\le\lfloor\lg\lceil n/2\rceil\rfloor$ and $\lceil\lg\lfloor n/2\rfloor\rceil\le\lceil\lg\lceil n/2\rceil\rceil$. So both subtrees have their depths between $\lfloor\lg n\rfloor-1$ and $\lceil\lg n\rceil-1$, and one more level for the root gives the claim.

A failed search ends at an external node, at a depth equal to the number of comparisons. With $n=N+1$: if $n$ is a power of $2$, that is $N=2^k-1$, then $\lfloor\lg n\rfloor=\lceil\lg n\rceil=k$. Otherwise $\lfloor\lg n\rfloor=k-1$ and $\lceil\lg n\rceil=k$ for $2^{k-1}<n<2^k$, and this is the case $2^{k-1}\le N<2^k-1$. For a success, the number of comparisons is the depth of the internal node plus $1$, and the root takes $1$ comparison. An internal node of depth $d$ has an external node below it at depth at least $d+1$. All external nodes have depth at most $\lceil\lg n\rceil=k$, because $2^{k-1}<N+1\le2^k$, so $d+1\le k$. $\blacksquare$

Worst cases say little about typical ones, so the next result gives the best possible mean, starting from the sum of the depths of the external nodes.

**Theorem C6.6.2.1.4 (least external path length).** Among all binary trees with $N$ internal nodes, the external path length $E$ is least when the external nodes lie on two adjacent levels. Then, with $m=\lfloor\lg(N+1)\rfloor$,
$$E_{\min}=(N+1)(m+2)-2^{m+1},\quad\text{and the tree }T_N\text{ has this length.}$$

Node: 6.2.1-(3) · Lean: not yet stated

This is the theorem that makes binary search optimal for failures, and with Hibbard's relation for successes as well: no other choice of probes gives a smaller mean when all outcomes are equally likely.

For $N=6$, $m=\lfloor\lg7\rfloor=2$, so $E_{\min}=7\cdot4-2^3=20$. In $T_6$ the root is $3$. Its left subtree $T_2$ has the external depths $2,3,3$ in the whole tree, and its right subtree is the shifted $T_3$ with four external nodes at depth $3$, so the sum is $2+3+3+3\cdot4=20$. For $N=1$, $m=1$ and $E_{\min}=2\cdot3-4=2$: the two external nodes at depth $1$.

*Proof.* Two facts do the work. A tree of least $E$ has no gap of more than one level between its external nodes, and in a tree with all external nodes on two levels the numbers of nodes on each are forced by $\sum2^{-d}=1$. Let a tree have $n=N+1$ external nodes and let $D$ be the largest depth of an external node. A deepest external node has an external sibling, because the sibling of a node at depth $D$ cannot be internal (its subtree would reach deeper than $D$). So some internal node of depth $D-1$ has two external children. Suppose that an external node $x$ of depth $d\le D-2$ exists. Remove the two external children of that internal node, so that it becomes external, and give $x$ two external children. The number of external nodes stays $n$. The old pair cost $2D$, and the new external node of depth $D-1$ costs $D-1$. The node $x$ cost $d$, and its two children cost $2(d+1)$. So $E$ changes by $(D-1)+2(d+1)-2D-d=d+1-D\le-1$, and a tree with such a node $x$ is not least.

Now let all external nodes be at the depths $D-1$ and $D$, with $a$ nodes at depth $D-1$ and $b$ at depth $D$, so $a+b=n$. In every binary tree where each internal node has two children, $\sum2^{-d}=1$ over the external nodes at depth $d$. This follows by induction: one external node has the sum $1$, and the sum of a tree is half the sum of its left subtree plus half the sum of its right subtree. So $a2^{-(D-1)}+b2^{-D}=1$, that is $2a+b=2^D$. Hence $a=2^D-n$ and $b=2n-2^D$, and $E=(D-1)a+Db=Dn-a=(D+1)n-2^D$. Let $m=\lfloor\lg n\rfloor$. The conditions $a,b\ge0$ give $2^{D-1}\le n\le2^D$. If $n$ is not a power of $2$, this forces $D=m+1$. If $n=2^m$, all external nodes are at one depth $m$, and both $D=m$ (with $a=0$) and $D=m+1$ (with $b=0$) describe the tree, with the same value, because $(m+1)2^m-2^m=(m+2)2^m-2^{m+1}$. So in every case $E_{\min}=(m+2)n-2^{m+1}$ with $m=\lfloor\lg(N+1)\rfloor$. The tree $T_N$ has its external nodes at the depths $\lfloor\lg n\rfloor$ and $\lceil\lg n\rceil$ by the proof of the previous theorem, and these are two adjacent levels or one level. By the computation above its external path length is $E_{\min}$. $\blacksquare$

Dividing by the number of external nodes gives the mean for failures, and Hibbard's relation then gives the mean for successes.

**Theorem C6.6.2.1.5 (the exact means of binary search).** Let $k=\lfloor\lg N\rfloor$. For binary search with all $N$ keys equally likely, and with all $N+1$ gaps equally likely,
$$C_N=k+1-\frac{2^{k+1}-k-2}{N},\qquad C'_N=k+2-\frac{2^{k+1}}{N+1},$$
$$\text{also }C'_N=\lg(N+1)+\epsilon'\text{ with }0\le\epsilon'<0.0861\text{, and no search by comparisons has a smaller mean, for success or for failure.}$$

Node: 6.2.1-(4) · Lean: not yet stated

So a success takes about $\lg N-1$ comparisons and a failure about $\lg(N+1)$. The mean for a success is one less than the mean for a failure, up to a small term, because most keys sit near the bottom of the tree, where the depth of an internal node is one less than the depth of the external nodes below it.

For $N=6$, $k=2$, $C_6=3-(8-4)/6=3-\frac23=\frac73$ and $C'_6=4-8/7=\frac{20}7$. As a check, the path length of $T_6$ is $E=7\cdot\frac{20}7=20=E_{\min}$. For $N=10$, $k=3$, $C_{10}=4-(16-5)/10=\frac{29}{10}$ and $C'_{10}=5-\frac{16}{11}=\frac{39}{11}$.

*Proof.* The formula for $C'_N$ is $E_{\min}$ divided by $N+1$, and the formula for $C_N$ follows from Hibbard's relation; the bound on $\epsilon'$ is a calculus exercise in one variable. By the theorem on the least external path length, with $m=\lfloor\lg(N+1)\rfloor$ and $E=E_{\min}$ (the tree $T_N$ attains it), $C'_N=E/(N+1)=m+2-2^{m+1}/(N+1)$. If $N+1$ is not a power of $2$, then $m=k$. If $N+1=2^{k+1}$, then $m=k+1$ and this formula gives $k+3-2^{k+2}/2^{k+1}=k+1$, and the formula with $k$ gives $k+2-2^{k+1}/2^{k+1}=k+1$, the same value. So $C'_N=k+2-2^{k+1}/(N+1)$ in every case. Hibbard's relation of 6.2 gives $C_N=(1+1/N)C'_N-1=\frac{N+1}{N}\bigl(k+2\bigr)-\frac{2^{k+1}}{N}-1=k+1+\frac{k+2-2^{k+1}}{N}$, which is the stated form. For the error, let $\theta=(N+1)/2^k$, so that $1<\theta\le2$ (because $2^k\le N<2^{k+1}$). Then $\lg(N+1)=k+\lg\theta$ and $\epsilon'=2-2/\theta-\lg\theta$. This is $0$ at $\theta=1$ and at $\theta=2$. Its derivative $2/\theta^2-1/(\theta\ln2)$ is zero at $\theta=2\ln2$, where $\epsilon'=2-1/\ln2-\lg(2\ln2)\approx0.08607<0.0861$. The function increases before that point and decreases after it, so $0\le\epsilon'<0.0861$. The last claim follows from the theorem on the least $E$ and from Hibbard's relation, which is increasing in $C'_N$. $\blacksquare$

The table gives the exact values. Each entry was obtained by running the algorithm on all $N$ keys for the successes and on all $N+1$ gaps for the failures, and each agrees with the formulas above.

| $N$ | $C_N$ | $C'_N$ | $C_N$ decimal | $C'_N$ decimal |
|---|---|---|---|---|
| 1 | 1 | 1 | 1.0000 | 1.0000 |
| 2 | 1 1/2 | 1 2/3 | 1.5000 | 1.6667 |
| 3 | 1 2/3 | 2 | 1.6667 | 2.0000 |
| 4 | 2 | 2 2/5 | 2.0000 | 2.4000 |
| 5 | 2 1/5 | 2 2/3 | 2.2000 | 2.6667 |
| 6 | 2 1/3 | 2 6/7 | 2.3333 | 2.8571 |
| 7 | 2 3/7 | 3 | 2.4286 | 3.0000 |
| 8 | 2 5/8 | 3 2/9 | 2.6250 | 3.2222 |
| 9 | 2 7/9 | 3 2/5 | 2.7778 | 3.4000 |
| 10 | 2 9/10 | 3 6/11 | 2.9000 | 3.5455 |
| 11 | 3 | 3 2/3 | 3.0000 | 3.6667 |
| 12 | 3 1/12 | 3 10/13 | 3.0833 | 3.7692 |
| 13 | 3 2/13 | 3 6/7 | 3.1538 | 3.8571 |
| 14 | 3 3/14 | 3 14/15 | 3.2143 | 3.9333 |
| 15 | 3 4/15 | 4 | 3.2667 | 4.0000 |
| 16 | 3 3/8 | 4 2/17 | 3.3750 | 4.1176 |
| 17 | 3 8/17 | 4 2/9 | 3.4706 | 4.2222 |
| 18 | 3 5/9 | 4 6/19 | 3.5556 | 4.3158 |
| 19 | 3 12/19 | 4 2/5 | 3.6316 | 4.4000 |
| 20 | 3 7/10 | 4 10/21 | 3.7000 | 4.4762 |
| 21 | 3 16/21 | 4 6/11 | 3.7619 | 4.5455 |
| 22 | 3 9/11 | 4 14/23 | 3.8182 | 4.6087 |
| 23 | 3 20/23 | 4 2/3 | 3.8696 | 4.6667 |
| 24 | 3 11/12 | 4 18/25 | 3.9167 | 4.7200 |
| 25 | 3 24/25 | 4 10/13 | 3.9600 | 4.7692 |
| 26 | 4 | 4 22/27 | 4.0000 | 4.8148 |
| 27 | 4 1/27 | 4 6/7 | 4.0370 | 4.8571 |
| 28 | 4 1/14 | 4 26/29 | 4.0714 | 4.8966 |
| 29 | 4 3/29 | 4 14/15 | 4.1034 | 4.9333 |
| 30 | 4 2/15 | 4 30/31 | 4.1333 | 4.9677 |
| 31 | 4 5/31 | 5 | 4.1613 | 5.0000 |
| 32 | 4 7/32 | 5 2/33 | 4.2188 | 5.0606 |
| 33 | 4 3/11 | 5 2/17 | 4.2727 | 5.1176 |
| 34 | 4 11/34 | 5 6/35 | 4.3235 | 5.1714 |
| 35 | 4 13/35 | 5 2/9 | 4.3714 | 5.2222 |
| 36 | 4 5/12 | 5 10/37 | 4.4167 | 5.2703 |
| 37 | 4 17/37 | 5 6/19 | 4.4595 | 5.3158 |
| 38 | 4 1/2 | 5 14/39 | 4.5000 | 5.3590 |
| 39 | 4 7/13 | 5 2/5 | 4.5385 | 5.4000 |
| 40 | 4 23/40 | 5 18/41 | 4.5750 | 5.4390 |

The table shows the jumps that the formulas predict: $C'_N$ is an integer exactly when $N=2^k-1$, where the tree is perfect, and $C_N$ is an integer only at $N=1,4,11,26$ in this range, so neither mean is a smooth function of $N$.

### Algorithms and programs

The algorithm itself is short; the proofs above carry the weight.

**Algorithm C6.6.2.1.6 (binary search).** Input: keys $K_1<\cdots<K_N$ in an array and an argument $K$. Output: the position $i$ with $K_i=K$, or failure.

Node: Algorithm 6.2.1B · Lean: `TAOCP.S6_2_1.search`

The window $l..u$ holds the positions that can still contain $K$; each pass probes its middle and discards the half that cannot.

```text
function binary_search(K, key[1..N]):
    l <- 1
    u <- N
    while l <= u:
        i <- floor((l + u) / 2)
        if K < key[i]:
            u <- i - 1
        else if K > key[i]:
            l <- i + 1
        else:
            return i
    return failure
```

The invariant is that at the top of each pass $1\le l$, $u\le N$, every key at a position below $l$ is less than $K$, and every key at a position above $u$ is greater than $K$ (unless the search has already stopped with success). So if $K$ is in the table, it is at a position in $l..u$. At the start the claim holds because there are no positions below $1$ or above $N$. A pass with $K<K_i$ sets $u\leftarrow i-1$. Every key at a position from $i$ to the old $u$ is at least $K_i>K$, and by the invariant the keys above the old $u$ are greater than $K$, so the claim holds for the new $u$, and $l$ does not change. A pass with $K>K_i$ is symmetric. The window shrinks each pass, because $l\le i\le u$ and the new window excludes $i$, so the loop ends. If it ends with $l>u$, the window is empty and $K$ is not in the table, so success returns the right position and failure means that no key equals $K$. The sharp form of the end state, $u=l-1$, is Exercise 6.2.1-1.

To see the window move, take the $N=11$ keys $12,19,27,34,41,58,63,70,86,92,97$ at the positions $1$ to $11$. For $K=63$ the window is $1..11$ and $i=6$, $K_6=58<63$, so $l\leftarrow7$. The window is $7..11$ and $i=9$, $K_9=86>63$, so $u\leftarrow8$. The window is $7..8$ and $i=7$, $K_7=63$, and the search ends with success at $7$ after $3$ comparisons.

A failure ends differently. For $K=30$ the window $1..11$ gives $i=6$, $K_6=58>30$, $u\leftarrow5$. The window $1..5$ gives $i=3$, $K_3=27<30$, $l\leftarrow4$. The window $4..5$ gives $i=4$, $K_4=34>30$, $u\leftarrow3$. Now $u<l$ ($3<4$) and the search ends with failure after $3$ comparisons, with the argument between $K_3=27$ and $K_4=34$, where the empty window points.

Each pass makes one probe, so the theorems above give the exact numbers. In time, however, the cost depends on the program.

**Program C6.6.2.1.7 (binary search in MIX).** The table of keys is at the locations $\mathrm{KEY}+1$ to $\mathrm{KEY}+N$, the argument $K$ is in location K, and TEMP is a scratch word. The program uses the binary instruction SRB. It uses $rI1=l$, $rI2=u$ and $rI3=i$.

Node: Program 6.2.1B · Lean: not yet stated

```text
START  ENT1  1          l <- 1
       ENT2  N          u <- N
LOOP   ENTA  0,2        rA <- u
       DECA  0,1        rA <- u - l
       JAN   FAILURE    to FAILURE if u < l
       ENTA  0,1        rA <- l
       INCA  0,2        rA <- l + u
       SRB   1          rA <- floor((l + u) / 2)
       STA   TEMP
       LD3   TEMP       i <- midpoint
       LDA   K
       CMPA  KEY,3
       JE    SUCCESS    to SUCCESS if K = K_i
       JL    LESS
       ENT1  1,3        K > K_i: l <- i + 1
       JMP   LOOP
LESS   ENT2  -1,3       K < K_i: u <- i - 1
       JMP   LOOP
```

The instructions LDA, STA, LD3, CMPA and the shift SRB take $2u$ each, and the others take $1u$. A pass that continues takes $19u$: the test of the window $3u$ (ENTA, DECA, JAN), the midpoint $2u$ (ENTA, INCA), SRB $2u$, STA $2u$, LD3 $2u$, LDA $2u$, CMPA $2u$, JE $1u$, JL $1u$, and the two instructions of the branch $2u$.

For $K=63$ in the $N=11$ table above there are $3$ comparisons and a success, so the time is $19\cdot3-6+5=56u$. For $K=30$ there are $3$ comparisons and a failure, so the time is $19\cdot3+5=62u$.

*Analysis.* Let $C$ be the number of comparisons and $S=1$ for a success, otherwise $0$. The set-up takes $2u$. Each of the $C-S$ passes that continue takes $19u$. A successful last pass takes $3+2+2+2+2+2+2+1=16u$, because the branch stops after JE. A failed search adds a last window test of $3u$. So the time is $2+19(C-S)+16S+3(1-S)=19C-6S+5$. With the means of the theorem, the mean time is $19C_N-1$ for a success and $19C'_N+5$ for a failure, about $19\lg N-20$ and $19\lg N+5$ units. For $N=11$ the means are $C_{11}=3$ and $C'_{11}=\frac{11}3$, so a success takes $19\cdot3-1=56u$ on the mean and a failure $19\cdot\frac{11}3+5=\frac{224}{3}u\approx74.7u$. A short simulation of the program on every argument for $1\le N\le40$ confirms the formula $19C-6S+5$.

The program of the book is a little tighter, and the comparison shows how much a rearrangement of the loop can save.

**Analysis C6.6.2.1.8 (the running time of the program of the book, TAOCP eq. 6.2.1-(5)).** The MIX program of the book for Algorithm 6.2.1B runs in $(18C-10S+12)u$. With all outcomes equally likely its mean time is about $(18\lg N-16)u$ for a success and $(18\lg N+12)u$ for a failure.

Node: 6.2.1-(5) · Lean: not yet stated

That program computes and stores the midpoint first, and it detects an empty window by comparing $l$ with the stored value, which exceeds $l$ exactly when $u<l$. It tests "greater or equal" with one jump and tests equality only on that branch. The update $l\leftarrow i+1$ sits just before the midpoint code, so the branch for "greater" runs into the next pass without a jump. A pass then costs $9u$ for the midpoint and the window test, $7u$ for loading $i$ and comparing $K$ with $K_i$, and $2u$ for either branch, $18u$ in all, one unit less than the program above.

*Derivation.* Let $C_1$ and $C_2$ be the numbers of outcomes "greater or equal" and "less", so $C=C_1+C_2$. The midpoint and the window test run $C+1-S$ times at $9u$, the comparison $C$ times at $7u$, the "less" branch $C_2$ times at $2u$, the equality test $C_1$ times at $1u$, the update of $l$ $C_1-S$ times at $1u$, and the set-up $3u$ once. The sum is $3+9(C+1-S)+7C+2C_2+C_1+(C_1-S)=18C-10S+12$. With $S=1$ and the mean $C_N\approx\lg N-1$ this is $18C_N+2\approx18\lg N-16$. With $S=0$ and $C'_N\approx\lg N$ it is $18C'_N+12\approx18\lg N+12$. On a MIX without the binary shift the shift becomes a multiplication by one half, which takes $8u$ more on each of the $C+1-S$ passes through the midpoint, so the time is then $(26C-18S+20)u$.

Compared with the program above, which takes $19C-6S+5$, the program of the book is faster for a success only when $19C_N-1>18C_N+2$, that is $C_N>3$, so it loses for $N\le10$ by the table. For a failure the comparison is $19C'_N+5$ against $18C'_N+12$, and the first is smaller while $C'_N<7$.

### The exercises

All $30$ exercises of Section 6.2.1 are in the table at the end of the third file. Exercises 1 to 6 are the ones that concern binary search itself. Exercise 1, on the sharp form of the end state of the window, is the first to try, since it tests the invariant above.

### Lean

The Lean file for this section proves the search itself and the link between comparisons and path length, but not the optimality of the tree. It defines Algorithm B on a table with a half-open range, returning the place found, the number of comparisons and the final range. It proves that the search finds the key exactly when the key is in the table (`TAOCP.S6_2_1.search_found_iff`), that a failed search ends with an empty range around the key (`TAOCP.S6_2_1.search_fail`), and that a search of $N$ keys makes at most $\lfloor\lg N\rfloor+1$ comparisons (`TAOCP.S6_2_1.count_le_log`). It also builds the tree $T_N$ and proves that the comparisons over all keys add up to the internal path length plus $N$, that the external path length is the internal one plus $2N$, and that the two means are tied together by Hibbard's relation. What is missing is the theorem on the least path length and the closed forms of the means, which is why those Node lines say "not yet stated", and the MIX programs are left out. A reader who wants the cost of the programs must rely on the calculations above, which were checked by simulation. The exercises stated in Lean are 6.2.1-1, 3, 8 (part a), 20 (part a), 25 and 28.

### Notes and history

The idea of binary search is simple, but the details at the ends of the window are easy to get wrong. The form with the two limits $l$ and $u$ and the test $u<l$ is the one that the invariant above proves, and Hibbard's relation is the reason why one closed form gives both means.

Tables sorted for lookup are much older than computers: a Babylonian table of reciprocals from about 200 B.C. is in numerical order, and Giovanni di Genoa's Catholicon (1286) is the first known text that spells out full alphabetic order. Binary search was first described for computers by John Mauchly in 1946, but for tables of size $2^n-1$ only. D. H. Lehmer (1960) seems to have been the first to publish a version that works for every $N$. H. Bottenbruch (1962) gave the variant that tests for equality only at the end, which finds the last of several equal keys (Exercise 6.2.1-23).
