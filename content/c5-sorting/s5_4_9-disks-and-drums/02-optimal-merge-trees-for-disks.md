---
title: Optimal merge trees for disks
follows: "5.4.9"
nodes: [5.4.9-def-degree-path, 5.4.9-thm-merge-tree-cost, 5.4.9-thm-dp-optimal-tree, 5.4.9-alg-optimal-tree, 5.4.9-lem-convex-split, 5.4.9-thm-ternary, 5.4.9-thm-degree-bound]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.7, C5.5.4.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Optimal merge trees for disks

### Overview

On a tape only some merge trees can be carried out, because the data must be read in the order in which it lies. On a disk every tree is a legal merge pattern as long as the order of each merge fits in memory. Theorem C5.5.4.9.3 prices one merge at $(\alpha P+\beta)L$, so the time of a whole pattern depends on two numbers of the tree: the external path length, which counts transmission, and a new number, the degree path length, which counts seeks. Which tree is best for given $\alpha$ and $\beta$? The time of a pattern on equal runs is a linear form in the two path lengths, a dynamic program finds the best tree, and two structure results narrow the search: for $\beta=0$ the best tree is ternary, and for all $\alpha$ and $\beta$ no optimal tree has a node of large degree.

### The ideas

A leaf pays for every internal node above it. The external path length charges $1$ for each such node, and the degree path length charges the degree of the node. If a node of degree $m$ has $\ell$ initial runs below it, it merges $\ell L_0$ characters in time $(\alpha m+\beta)\ell L_0$, so adding over the nodes gives $\alpha D+\beta E$ in units of $L_0$.

An optimal tree is built from optimal trees. If a subtree is replaced by a cheaper one with the same number of leaves, the whole tree gets cheaper, so the best tree for $n$ leaves has best trees for fewer leaves as its subtrees. That is the dynamic program, and its inner step is to split $n$ into parts.

The split is easy when the cost is convex. For a convex function of the size, the cheapest way to cut $n$ into $m$ parts is into equal parts. With $\beta=0$ this makes the best tree a balanced ternary tree.

### Definitions, results and proofs

The two path lengths come first, since every later statement is about them.

**Definition C5.5.4.9.5 (degree path length).** Let $T$ be a rooted tree with $n\ge1$ leaves, and let each internal node have at least $2$ children. The degree of an internal node is its number of children. The degree path length $D(T)$ is the sum, over the leaves, of the degrees of the internal nodes on the path from the root to the leaf. The external path length $E(T)$ is the sum of the depths of the leaves. For fixed $\alpha,\beta\ge0$ the tree $T$ is optimal if $\alpha D(T)+\beta E(T)$ is least among all trees with $n$ leaves. A tree of one leaf has $D=E=0$.

Node: 5.4.9-def-degree-path · Lean: not yet stated

A leaf at depth $d$ below nodes of degrees $m_1,\ldots,m_d$ adds $m_1+\cdots+m_d$ to $D$ and $d$ to $E$. Let $T$ have a root of degree $3$ whose children are two leaves and a node of degree $2$ with two leaves. The leaves at depth $1$ add $3$ each to $D$ and the leaves at depth $2$ add $3+2=5$ each, so $D=3+3+5+5=16$ and $E=1+1+2+2=6$.

Two other trees with four leaves show that $D$ alone does not choose between shapes. The complete binary tree has $D=4\cdot(2+2)=16$ and $E=8$, and the single node of degree $4$ has $D=4\cdot4=16$ and $E=4$. All three trees have $D=16$, but $E$ differs, and for $\alpha=1$, $\beta=2$ the values of $\alpha D+\beta E$ are $28$ for the first tree, $32$ for the binary tree and $24$ for the star. Both numbers are needed, because both enter the time.

That this is the right pair of numbers is the content of the next theorem.

**Theorem C5.5.4.9.6 (the time of a merge pattern; Theorem H of the book).** Let the time of a $P$-way merge of $L$ characters be $(\alpha P+\beta)L$, and let $S$ equal runs of length $L_0$ be merged by the pattern of a tree $T$ with $S$ leaves. The total merge time is $(\alpha D(T)+\beta E(T))L_0$. So the best pattern is an optimal tree.

Node: 5.4.9-thm-merge-tree-cost · Lean: not yet stated

The proof adds the time node by node and then swaps the order of summation, from nodes then leaves to leaves then nodes.

*Proof.* A node $v$ of degree $m_v$ with $\ell(v)$ leaves below it merges $\ell(v)L_0$ characters. Its time is $(\alpha m_v+\beta)\ell(v)L_0$. The sum over the internal nodes is $\alpha\sum_v m_v\ell(v)+\beta\sum_v\ell(v)$, times $L_0$. A leaf is counted in $\ell(v)$ for each internal node $v$ above it. So $\sum_v m_v\ell(v)=\sum_{\text{leaves}}\sum_{v\text{ above}}m_v=D(T)$ and $\sum_v\ell(v)=\sum_{\text{leaves}}(\text{depth})=E(T)$. $\square$

Check it on the first tree above with $\alpha=1$, $\beta=2$ and $L_0=1$. The node of degree $2$ merges $2$ units in $(2+2)\cdot2=8$, and the root merges $4$ units in $(3+2)\cdot4=20$, so the total is $28=D+2E=16+12$. The star merges $4$ units at once in $(4+2)\cdot4=24=16+2\cdot4$, so for these constants it beats the other two trees.

The next question is how to find an optimal tree. The cost splits over the children of the root, which suggests a table indexed by the number of leaves.

**Theorem C5.5.4.9.7 (the dynamic program for optimal trees; Theorem K of the book).** For $\alpha,\beta$ fixed define numbers $A_m(n)$ for $1\le m\le n$ by $A_1(1)=0$, $A_m(n)=\min_{1\le k\le n-m+1}\bigl(A_1(k)+A_{m-1}(n-k)\bigr)$ for $2\le m\le n$, and $A_1(n)=\min_{2\le m\le n}\bigl(\alpha mn+\beta n+A_m(n)\bigr)$ for $n\ge2$. Then $A_1(n)$ is the minimum of $\alpha D(T)+\beta E(T)$ for all trees with $n$ leaves, and $A_m(n)$ is the least value of $\sum_{i=1}^{m}A_1(n_i)$ over positive integers with $n_1+\cdots+n_m=n$.

Node: 5.4.9-thm-dp-optimal-tree · Lean: not yet stated

Here $A_m(n)$ is the best way to cut $n$ leaves into $m$ subtrees, and $A_1(n)$ chooses the degree of the root. The proof is an induction on $n$ that uses the fact that a subtree can be improved independently of the rest.

*Proof.* Let $c(n)$ be the least value of $\alpha D+\beta E$ for $n$ leaves. For $n=1$ it is $0=A_1(1)$. Let $n\ge2$ and assume $c(k)=A_1(k)$ for $k<n$. For $2\le m\le n$ the second statement holds by induction on $m$: for $m=2$ the recurrence is a min over splits $k+(n-k)$, and for larger $m$ the first part is $k$ and the rest is a split of $n-k$ into $m-1$ parts, which uses values $A_1(k)$ with $k<n$. A tree whose root has degree $m$ and subtrees $T_1,\ldots,T_m$ with $n_i$ leaves has $D=mn+\sum D(T_i)$ and $E=n+\sum E(T_i)$, because each of the $n$ leaves has the root above it. So its value is $\alpha mn+\beta n+\sum_i(\alpha D(T_i)+\beta E(T_i))$. For a fixed split the sum is least when each $T_i$ is optimal, and then it is $\sum c(n_i)=\sum A_1(n_i)$. Minimise over the split to get $A_m(n)$, and over $m$ to get $c(n)=A_1(n)$. $\square$

Take $\alpha=1$, $\beta=2$. The values $A_1(1),A_1(2),A_1(3),A_1(4)$ are $0,8,15,24$. For $n=2$ the only choice is $m=2$, so $A_1(2)=1\cdot2\cdot2+2\cdot2+A_2(2)=8$ with $A_2(2)=A_1(1)+A_1(1)=0$; for $n=4$ the choice $m=4$ gives $16+8+0=24$.

The case $n=8$ shows that the minimum need not be unique. First $A_2(8)=\min(A_1(1)+A_1(7),A_1(2)+A_1(6),A_1(3)+A_1(5),2A_1(4))=\min(63,56,50,48)=48$, then $A_3(8)=38$ and $A_4(8)=30$. The values $m=3$ and $m=4$ give $24+16+38=78$ and $32+16+30=78$, a tie, so $A_1(8)=78$, and two different root degrees give optimal trees.

The dynamic program takes cubic time, and for $\beta=0$ it can be bypassed. The key is a fact about convex functions, which says when equal parts are best.

**Lemma C5.5.4.9.8 (balanced splits; Lemma C of the book).** Call a function $g$ on the positive integers convex if $g(n+1)-g(n)\ge g(n)-g(n-1)$ for all $n\ge2$. Then $g$ is convex if and only if $\min_{1\le k<n}\bigl(g(k)+g(n-k)\bigr)=g(\lfloor n/2\rfloor)+g(\lceil n/2\rceil)$ for all $n\ge2$. If $g$ is convex, then for $1\le m\le n$ also $\min\sum_{i=1}^mg(n_i)=\sum_{j=0}^{m-1}g(\lfloor(n+j)/m\rfloor)$ over positive integers $n_1+\cdots+n_m=n$.

Node: 5.4.9-lem-convex-split · Lean: not yet stated

The idea is to push two unequal parts toward each other. Convexity says that the gain from lowering the larger part is at least the loss from raising the smaller one, so the sum cannot rise; the converse uses a failure of convexity as a split that beats the equal one.

*Proof.* Let $g$ be convex. For two parts $a\le b-2$, replace $(a,b)$ by $(a+1,b-1)$. The change is $\bigl(g(a+1)-g(a)\bigr)-\bigl(g(b)-g(b-1)\bigr)$. Convexity says the differences $g(j+1)-g(j)$ do not decrease with $j$, and $a<b-1$, so the change is at most $0$. Repeat while two parts differ by $2$ or more. The sum of squares of the parts falls at each step, so the process stops, with parts that differ by at most $1$. Such parts are $\lfloor(n+j)/m\rfloor$ for $j=0,\ldots,m-1$ in some order, and each step did not raise the sum. So the balanced split is a minimum. For $m=2$ this is the first equation. Conversely let $g(n+1)-g(n)<g(n)-g(n-1)$ for some $n\ge2$. Then $g(n+1)+g(n-1)<2g(n)$, so for $N=2n$ the split $(n-1,n+1)$ is cheaper than the balanced split $(n,n)$, and the first equation fails for $N$. $\square$

For $g(n)=n^2$, which is convex, the sums $g(k)+g(7-k)$ for $k=1,2,3$ are $37,29,25$, and the balanced split $(3,4)$ gives the least, $25$. For $m=3$ and $n=7$ the balanced parts are $2,2,3$ with sum $17$, while the split $1,1,5$ gives $27$.

The hypothesis cannot be dropped, and the dynamic program itself shows it. For $\alpha=1$, $\beta=2$ the values $A_1(1),\ldots,A_1(4)=0,8,15,24$ have differences $8,7,9$, so $A_1$ is not convex at $n=2$. For $N=4$ the split $(1,3)$ gives $0+15=15$ and the balanced split $(2,2)$ gives $16$, so the balanced split is not the best.

With $\beta=0$ the function turns out to be convex, and the best tree can be written down.

**Theorem C5.5.4.9.9 (the best tree for $\beta=0$ is ternary; Theorem L of the book).** Let $f(1)=0$ and, for $q\ge0$, $f(n)=3qn+4(n-3^q)$ when $3^q\le n\le2\cdot3^q$, and $f(n)=3qn+2(n-3^q)$ when $2\cdot3^{q-1}\le n\le3^q$ with $q\ge1$. Every tree with $n$ leaves has $D(T)\ge f(n)$. The tree $T_n$ with $T_1$ a leaf, $T_2$ a node of degree $2$ with two leaves, and for $n\ge3$ a root of degree $3$ with subtrees $T_{\lfloor n/3\rfloor},T_{\lfloor(n+1)/3\rfloor},T_{\lfloor(n+2)/3\rfloor}$, has $D(T_n)=f(n)$.

Node: 5.4.9-thm-ternary · Lean: not yet stated

The proof takes $\alpha=1$, $\beta=0$ in Theorem C5.5.4.9.7, so that $A_1(n)=\min_m(mn+A_m(n))$. It shows first that $f$ is convex, so that Lemma C5.5.4.9.8 gives $A_m$ in closed form when $f$ is plugged in, and then that the root degree $3$ is the best choice for $f$, by comparing it with degree $2$ directly and reducing every larger degree to a smaller one.

*Proof.* Step 1: $f$ is well defined and convex. The two formulas agree at $n=2\cdot3^q$, because $3q\cdot2\cdot3^q+4\cdot3^q=6q3^q+4\cdot3^q=3(q+1)\cdot2\cdot3^q+2(2\cdot3^q-3^{q+1})$. They agree at $n=3^q$ trivially. So $f$ is linear on each interval $[3^q,2\cdot3^q]$ with slope $3q+4$, and on each interval $[2\cdot3^q,3^{q+1}]$ with slope $3q+5$. The slopes $4,5,7,8,10,11,\ldots$ do not decrease, so $f$ is convex.

Step 2: scaling. For $x\ge1$, $f(3x)=3f(x)+9x$, and the slope of $f$ on $[3x,3x+1]$ is the slope on $[x,x+1]$ plus $3$. The breakpoints of $f$ for $n\ge3$ are $3^q$ and $2\cdot3^q$, which are three times the breakpoints one level down. On an interval $[3^q,2\cdot3^q]$ the identity reads $3f(x)+9x=3(3qx+4x-4\cdot3^q)+9x=9qx+21x-12\cdot3^q$ and $f(3x)=3(q+1)3x+4(3x-3^{q+1})=9qx+21x-12\cdot3^q$. The case of $[2\cdot3^{q-1},3^q]$ is the same with $2$ in place of $4$. For an integer $x\ge1$ the breakpoints $3^q$ and $2\cdot3^q$ with $q\ge1$ are multiples of 3, so $f$ is linear on $[x,x+1]$ and on $[3x,3x+3]$. The identity at $x$ and at $x+1$ gives $f(3x+3)-f(3x)=3\bigl(f(x+1)-f(x)\bigr)+9$, and dividing by 3 gives the slope statement.

Step 3: for $n\ge3$, $f(\lfloor n/3\rfloor)+f(\lfloor(n+1)/3\rfloor)+f(\lfloor(n+2)/3\rfloor)+3n=f(n)$. Write $n=3x+r$ with $r\in\{0,1,2\}$. For $r=0$ the three parts are $x$ and the sum is $3f(x)+9x=f(3x)$ by Step 2. For $r=1$ the parts are $x,x,x+1$. The sum is $3f(x)+9x+\delta+3$, where $\delta=f(x+1)-f(x)$. By Step 2 this is $f(3x)+\delta+3$, and $f(3x+1)-f(3x)=\delta+3$ by the slope statement. For $r=2$ the parts are $x,x+1,x+1$ and the sum is $f(3x)+2\delta+6=f(3x+2)$ by the same slope.

Step 4: let $n\ge3$ and $A_1(k)=f(k)$ for $k<n$, and let $V_m=mn+A_m(n)$ for $2\le m\le n$. Then $V_m\ge f(n)$ for every $m$. First $m=3$. By Lemma C5.5.4.9.8 with the convex $f$, $V_3$ is the sum of Step 3, which is $f(n)$. Next $m=2$. Extend $f$ to real $x\ge1$ by the same formulas. It is linear between consecutive integers, so $f(\lfloor n/2\rfloor)+f(\lceil n/2\rceil)=2f(n/2)$, and $V_2=2f(y)+4y$ with $y=n/2$. On $[1,3]$ the formulas are $f(y)=4y-4$ on $[1,2]$, $f(y)=5y-6$ on $[2,3]$ and $f(y)=7y-12$ on $[3,6]$. So $f(2y)=10y-6\le12y-8=2f(y)+4y$ on $[1,1.5]$, $f(2y)=14y-12\le12y-8$ on $[1.5,2]$, and $f(2y)=14y-12=2f(y)+4y$ on $[2,3]$. For $y=3z$ with $z\ge1$, Step 2 gives $f(2y)=3f(2z)+18z$ and $2f(y)+4y=3\bigl(2f(z)+4z\bigr)+18z$, so the inequality $f(2y)\le2f(y)+4y$ passes from $[1,3]$ to $[3,9]$ and on to every $y\ge1$. So $V_2\ge f(n)$, with equality exactly when $n=2$ or $4\cdot3^{q-1}\le n\le2\cdot3^q$ for some $q\ge1$. Last $m\ge4$. Take parts $n_1\le\cdots\le n_m$ with $A_m(n)=\sum_iA_1(n_i)$, and let $k=n_1+n_2\le2n/m\le n/2$. By the recursion of Theorem C5.5.4.9.7, $A_1(k)\le2k+A_2(k)\le2k+A_1(n_1)+A_1(n_2)$, so $A_{m-1}(n)\le A_1(k)+\sum_{i\ge3}A_1(n_i)\le A_m(n)+2k$. Then $V_{m-1}\le V_m-n+2k\le V_m$. This is the step that joins the two smallest subtrees of the root under a new node of degree 2. By induction on $m$, $V_m\ge\min(V_2,V_3)\ge f(n)$.

Step 5: induction on $n$. Let $A_1$ be the table of Theorem C5.5.4.9.7 for $\alpha=1,\beta=0$. Then $A_1(1)=0=f(1)$ and $A_1(2)=4=f(2)$. For $n\ge3$ assume $A_1(k)=f(k)$ for $k<n$. By Theorem C5.5.4.9.7 and Lemma C5.5.4.9.8 (with the convex function $f$), $A_1(n)=\min_{m}\bigl(mn+\sum_j f(\lfloor(n+j)/m\rfloor)\bigr)$. Step 4 says the value for each $m$ is at least $f(n)$, and Step 3 says that $m=3$ gives $f(n)$. So $A_1(n)=f(n)$. The tree $T_n$ has root degree $3$ and balanced subtrees, so $D(T_n)=3n+\sum_iD(T_{n_i})=3n+\sum_if(n_i)=f(n)$ by induction and Step 3. $\square$

For $n=9=3^2$ the formula gives $f=3\cdot2\cdot9=54$, which is the complete ternary tree of depth $2$ with $D=9\cdot6=54$. The case $n=11$ has $3^2\le11\le18$, so $f=3\cdot2\cdot11+4\cdot2=74$, and $T_{11}$ has parts $3,4,4$. The part of $3$ leaves is a star of degree $3$ with $D=9$, and each part of $4$ is $T_4$, a root of degree $3$ over parts $1,1,2$, with $D=16$. So $D=3\cdot11+9+2\cdot16=74$, as the formula says.

The small cases fit the picture. For $n=2$, $f(2)=4$ is the binary node. For $n=4$, $f(4)=3\cdot1\cdot4+4\cdot1=16$, and $T_4$ has parts $1,1,2$, the first tree of Definition C5.5.4.9.5. The star of degree $4$ also has $D=16$, so with $\beta=0$ the ternary tree is best but not always the only best one.

For general $\alpha$ and $\beta$ no such closed form is known, but the degree of a node cannot be arbitrarily large, and this is what keeps the dynamic program cheap.

**Theorem C5.5.4.9.10 (no node of large degree; Theorem M of the book).** Let $\alpha>0$, $\beta\ge0$, and $X=\min_{k\ge1}\bigl(k+1+(1+\tfrac1k)(1+\tfrac\beta\alpha)\bigr)$. Every optimal tree for $\alpha D+\beta E$ has all degrees at most $\lfloor X\rfloor$. So $m$ in Theorem C5.5.4.9.7 and Algorithm C5.5.4.9.11 may run over $2\le m\le\min(n,\lfloor X\rfloor)$.

Node: 5.4.9-thm-degree-bound · Lean: not yet stated

The proof is an exchange. A node of degree $m$ has so many children that the $k+1$ smallest ones can be gathered under a new node, and for large $m$ this saves more seek time at the old node than it costs the gathered leaves. Because the subtree at any node of an optimal tree is itself optimal, it is enough to treat the root.

*Proof.* Let $r=\beta/\alpha$. Let $T$ be optimal with a node $v$ of degree $m>X$. The subtree at $v$ is optimal for its number $n$ of leaves, so it suffices to show that the subtree at $v$ is not optimal. Choose $k\ge1$ with $m>X_k=k+1+(1+\tfrac1k)(1+r)$. Then $X_k>k+2$, so $m\ge k+3$. Let the subtrees at $v$ have $n_1\le\cdots\le n_m$ leaves. Make a new node $w$ of degree $k+1$, with the $k+1$ smallest subtrees as children, and make $w$ a child of $v$ in place of them. Now $v$ has degree $m-k\ge3$. The cost of the subtree changes in two ways. The root has degree $m-k$ instead of $m$, over all $n$ leaves, so the cost falls by $\alpha kn$. Each leaf below $w$ has one more node above it, of degree $k+1$, so the cost rises by $(\alpha(k+1)+\beta)(n_1+\cdots+n_{k+1})$. The $k+1$ smallest of $m$ numbers with sum $n$ have sum at most $(k+1)n/m$. So the cost changes by at most $(\alpha(k+1)+\beta)(k+1)n/m-\alpha kn$. This is negative if and only if $m>(k+1)(k+1+r)/k$, and $(k+1)(k+1+r)/k=k+1+(1+\tfrac1k)(1+r)=X_k$. The condition holds, so the new subtree is cheaper, a contradiction. $\square$

For $\beta=0$ the bound is $X=\min_k(k+2+\tfrac1k)$, which is $4$ at $k=1$ ($k=2$ gives $4.5$). So every optimal tree has degrees at most $4$, and Theorem C5.5.4.9.9 shows that $3$ is enough. For $\alpha=2$ and $\beta=17$, a ratio of $8.5$ close to the value $8.47$ of the disk of the previous part, $X=\min_k(k+1+9.5(1+\tfrac1k))=16.67$ at $k=3$, so no degree exceeds $16$. Table 1 shows that the best tree for $n=16$ is the star of degree $16$, so for this disk the bound is reached: a high fan-in is optimal when the fixed cost per character is large against the cost per file.

### Algorithms and programs

The theorems give the table, the recursion and a bound on the degree. The program that builds the table follows.

**Algorithm C5.5.4.9.11 (an optimal merge tree by the dynamic program).** Input: $\alpha,\beta\ge0$ and $N\ge1$. Output: for each $n\le N$ the value $A_1(n)$ and a root degree $m(n)$ of an optimal tree, and from these the optimal tree for $N$ leaves.

Node: 5.4.9-alg-optimal-tree · Lean: not yet stated

Fill the table in the order of $n$. For each $n$ compute $A_m(n)$ for all $m$ from the values for smaller arguments, and then $A_1(n)$. Keep the argument of each minimum, so that the tree can be rebuilt.

```text
procedure OptimalTree(alpha, beta, N):
    A1[1] <- 0
    for n <- 2 to N:
        for m <- 2 to n:
            best <- infinity
            for k <- 1 to n - m + 1:
                rest <- A1[n-k] if m = 2 else A[m-1][n-k]
                if A1[k] + rest < best: best <- A1[k] + rest; K[m][n] <- k
            A[m][n] <- best
        A1[n] <- min over 2 <= m <= n of (alpha*m*n + beta*n + A[m][n]); M[n] <- the m
    return build(N)

procedure build(n):                       # the optimal tree for n leaves
    if n = 1: return a leaf
    m <- M[n]; sizes <- []; rest <- n
    for j <- m downto 2:
        k <- K[j][rest]; append k to sizes; rest <- rest - k
    append rest to sizes
    return a node with the subtrees build(s) for s in sizes
```

Run it with $\alpha=1$, $\beta=2$ and $N=8$. The table of $A_1(n)$ for $n=1,\ldots,8$ is $0,8,15,24,35,48,63,78$, and $M(n)=n$ for $n\le7$. For $n=8$ the minimum $78$ is reached by $m=3$ and by $m=4$, and the program keeps the first, $m=3$. Then $K[3][8]=2$ (the first minimum, $8+A_2(6)=38$), so the first subtree has $2$ leaves. The rest is $6$ and $K[2][6]$ is the first $k$ with $A_1(k)+A_1(6-k)=A_2(6)=30$, which is $k=3$, because $A_1(1)+A_1(5)=35$ and $A_1(2)+A_1(4)=32$ are larger and $A_1(3)+A_1(3)=30$. The sizes are $2,3,3$. The tree has a root of degree $3$ and three stars below it with $2$, $3$ and $3$ leaves. Its degree path length is $3\cdot8+2\cdot2+2\cdot3\cdot3=46$ and its external path length is $8+8=16$, so $D+2E=46+32=78$, as the table says.

Correctness is Theorem C5.5.4.9.7: $A_1(n)$ is the least value, and the saved arguments give a tree that reaches it. The program runs three nested loops over $n$, $m$ and $k$, so it takes $O(N^3)$ steps and $O(N^2)$ cells. Theorem C5.5.4.9.10 shows that $m$ needs to run only up to a bound $d$, which cuts the work to $O(dN^2)$ steps and $O(dN)$ cells.

### Tables

#### Table 1: optimal trees for $\alpha=2$, $\beta=17$

The program of Algorithm C5.5.4.9.11, run with $\alpha=2$, $\beta=17$ and $N=60$ in exact integers, gives these values. The column "degrees" lists every root degree $m$ that gives the minimum $A_1(n)$. Up to $n=16$ the best tree is the star, and from $n=17$ on the root degree drops.

| $n$ | $A_1(n)$ | degrees |
|---|---|---|
| 2 | 42 | 2 |
| 4 | 100 | 4 |
| 8 | 264 | 8 |
| 15 | 705 | 15 |
| 16 | 784 | 16 |
| 17 | 859 | 5 |
| 18 | 920 | 4 |
| 20 | 1040 | 4, 5 |
| 30 | 1680 | 5, 6 |
| 36 | 2088 | 6 |
| 40 | 2376 | 6 |

#### Table 2: the best tree with a limit on the degree, $n=40$

The same program with $m\le P$ in the loop. The root of the best tree for $P\ge7$ has degree $6$, with subtrees of $6,6,7,7,7,7$ leaves, each a star, and $D=508$, $E=80$, $2D+17E=2376$. The cost stops falling at $P=7$, the size of the largest star in the best tree, so a limit on the fan-in costs nothing once it reaches that size.

| $P$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 12 | 40 |
|---|---|---|---|---|---|---|---|---|---|
| $\min(2D+17E)$ | 4536 | 3216 | 2800 | 2660 | 2455 | 2376 | 2376 | 2376 | 2376 |

#### Table 3: the least degree path length, $\beta=0$

The values $f(n)$ of Theorem C5.5.4.9.9 for $n=1,\ldots,30$, which the program of Algorithm C5.5.4.9.11 with $\alpha=1$, $\beta=0$ reproduces for every $n\le100$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $f(n)$ | 0 | 4 | 9 | 16 | 23 | 30 | 38 | 46 | 54 | 64 |

| $n$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| $f(n)$ | 74 | 84 | 94 | 104 | 114 | 124 | 134 | 144 | 155 | 166 |

| $n$ | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| $f(n)$ | 177 | 188 | 199 | 210 | 221 | 232 | 243 | 256 | 269 | 282 |

#### Table 4: the bound of Theorem C5.5.4.9.10 and the degree that is needed

For each pair, $\lfloor X\rfloor$ and the least $P$ such that the program with $m\le P$ gives the same $A_1(n)$ as the full program for all $n\le45$.

| $\alpha$ | $\beta$ | $X$ | $\lfloor X\rfloor$ | least $P$ for $n\le45$ |
|---|---|---|---|---|
| 1 | 0 | 4 | 4 | 3 |
| 1 | 1 | 6 | 6 | 5 |
| 1 | 3 | 9 | 9 | 8 |
| 3 | 1 | 4.67 | 4 | 4 |
| 1 | 8 | 16 | 16 | 15 |
| 2 | 17 | 16.67 | 16 | 16 |

The rows with $\beta/\alpha=8$ and $8.5$ show that the bound can exceed the needed degree by one and that it can also be reached. For $(1,0)$ the needed degree is $3$, as Theorem C5.5.4.9.9 says.

### The exercises

The table of the 31 exercises of Section 5.4.9 stands in the last file of this chapter. Exercises 5 to 7 apply the dynamic program to concrete cases, including the best tree for 23 runs under the two-disk rule in Exercise 6 and runs of unequal length in Exercise 7, and are the place to start. Exercises 11 to 13 test the proof of Theorem C5.5.4.9.9: Exercise 11 asks for the inequality of Step 4 with its cases of equality, Exercise 12 for a best tree with all leaves on one level, and Exercise 13 for the range of $n$ where the single $n$-way merge is the unique best pattern. Exercises 8 to 10, rated 39 to 49, ask for faster algorithms and for the growth of $A_1(n)$ and lead beyond the section, and Exercise 14 returns to the square-root buffers of the next part.

### Lean

The Lean code has nothing yet on merge trees or on the degree path length, so the definitions and Theorems C5.5.4.9.6 to C5.5.4.9.10 are not stated there. A statement of Lemma C5.5.4.9.8 would be the natural first step, since it is pure arithmetic on functions of the naturals.

### Notes and history

Schlumberger and Vuillemin studied the optimal trees for general $\alpha$ and $\beta$ and proved further properties of them, in a paper in Acta Informatica 3 (1973). The bound of Theorem C5.5.4.9.10 is written here in terms of the constant $X$.
