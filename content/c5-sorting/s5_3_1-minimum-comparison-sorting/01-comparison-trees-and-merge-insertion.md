---
title: Comparison trees, binary insertion, merge insertion and the efficiency of a partial order
follows: "5.3.1"
nodes: [5.3.1-def-tree, 5.3.1-def-efficiency, 5.3.1-(1), 5.3.1-(3), Algorithm 5.3.1M, 5.3.1-(13), 5.3.1-(19), 5.3.1-(22), 5.3.1-(25), 5.3.1-(34), 5.3.1-(20)]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.1, C5.5.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Comparison trees, binary insertion, merge insertion and the efficiency of a partial order

### Overview

Section 5.3.1 asks for the least number of comparisons that sorts $n$ distinct keys, when the only allowed act is to compare two keys. A comparison sort is then a binary tree, and the number of comparisons in the worst case is the height of the tree. The number of leaves of a binary tree of height $h$ is at most $2^h$, and this gives a lower bound. The methods of Chapter 5 that come close to the bound are binary insertion, two way merging and the merge insertion of Ford and Johnson.

This part of the chapter proves the information bound and the exact worst case of binary insertion. It gives merge insertion in its own pseudocode, with two hand runs, and it proves that its worst case is at most $F(n)=\sum_{k=1}^{n}\lceil\lg(3k/4)\rceil$. It computes the tables of $\lceil\lg n!\rceil$, $B(n)$ and $F(n)$ for $n\le33$, and it reads from them that $F(n)=\lceil\lg n!\rceil$ for $n\le11$ and for $n=20,21$, so that merge insertion is optimal there. It defines the efficiency of a partial order, proves its basic rules, and uses them on a small case. The last theorem finds the least external path length of a binary tree, which gives the lower bound for the mean number of comparisons, and the table compares this bound with the exact mean of merge insertion for $n\le8$. Results that the book takes from the papers of Wells, Peczarski, Manacher and others are stated with their source and are not proved.

### The ideas

**A sort is a tree.** Each internal node holds a test $i:j$, and the two subtrees say what to do after $K_i<K_j$ and after $K_i>K_j$. Each leaf names one order of the keys. A correct sorting tree has $n!$ leaves, one for each order, and the worst case is the height.

**Count the leaves.** A tree of height $h$ has at most $2^h$ leaves, so $2^h\ge n!$. The same count over the mean depth uses the external path length.

**Insert in a good order.** To insert one key into a sorted chain of $2^k-1$ keys costs $k$ comparisons, and a chain of $2^k$ keys costs $k+1$. Merge insertion sorts the larger keys of pairs first, and then inserts the smaller keys in an order chosen so that every insertion meets a chain of exactly $2^k-1$ keys or fewer.

**Knowledge is a graph.** After some comparisons, the facts known are a directed acyclic graph. If $T(G)$ orders agree with the graph and $k$ comparisons were made, then $n!/(2^kT(G))$ measures how much of the $2^k$ possible information has been used. A sorting procedure of height $K$ cannot pass through a graph with a value below $n!/2^K$.

### Definitions, results and proofs

**Definition C5.5.3.1.1 (comparison tree and S(n), TAOCP Section 5.3.1).** A comparison tree for $n$ distinct keys $K_1,\ldots,K_n$ is a finite binary tree in which each internal node holds a pair $i:j$ with $i\ne j$, and each leaf holds a permutation $a_1a_2\ldots a_n$ of $\{1,\ldots,n\}$. The left subtree of $i:j$ is for the case $K_i<K_j$ and the right subtree for $K_i>K_j$. The tree sorts if for every input order, the leaf reached holds the permutation with $K_{a_1}<\cdots<K_{a_n}$. The number of comparisons for an input is the depth of the leaf it reaches. $S(n)$ is the least height of a tree that sorts $n$ keys.

Node: 5.3.1-def-tree · Lean: `TAOCP.S5_3_1.CTree`, `TAOCP.S5_3_1.CTree.Sorts` (partial)

*Explanation.* Only the keys $K_i$ as given at the start are compared, never the keys that moved to a new place. A comparison already settled by earlier answers is redundant, and a tree with a redundant comparison has a subtree that no input reaches. Such a tree can be shortened, so $S(n)$ is also the least height without redundant comparisons.

*Example 1.* For $n=2$ the tree with the root $1:2$ and the two leaves $12$ and $21$ sorts, and $S(2)=1$.

*Example 2.* For $n=3$ take the root $1:2$. On $K_1<K_2$ compare $2:3$; if $K_2<K_3$ the leaf is $123$, else compare $1:3$ with leaves $132$ and $312$. On $K_1>K_2$ compare $1:3$; if $K_1<K_3$ the leaf is $213$, else compare $2:3$ with leaves $231$ and $321$. The leaves are at depths $2,3,3,3,3,2$, so the height is 3 and the mean depth is $16/6=8/3$. This tree has 6 leaves, one for each order.

**Theorem C5.5.3.1.2 (the information bound and binary insertion, TAOCP eq. 5.3.1(1) and (3)).** (a) $S(n)\ge\lceil\lg n!\rceil$. (b) Binary insertion, which inserts the $k$th key into the sorted first $k-1$ keys by binary search, makes at most $B(n)=\sum_{k=1}^{n}\lceil\lg k\rceil=n\lceil\lg n\rceil-2^{\lceil\lg n\rceil}+1$ comparisons, and this number is reached.

Node: 5.3.1-(1) · Lean: `TAOCP.S5_3_1.CTree.Sorts.factorial_le_two_pow_height`, `TAOCP.S5_3_1.CTree.Sorts.clog_factorial_le_height`, `TAOCP.S5_3_1.binaryInsertion_eq_sum`, `TAOCP.S5_3_1.binaryInsertion_add_pow` (partial)

*Plan.* Count the leaves for (a). Count the comparisons of one insertion and sum the geometric part for (b).

*Proof.* (a) A tree of height $h$ has at most $2^h$ leaves, by induction on $h$: a tree of height 0 is one leaf, and the two subtrees of the root have height at most $h-1$. A sorting tree has at least $n!$ leaves, since two inputs in different orders cannot reach the same leaf. So $2^{S(n)}\ge n!$, and $S(n)$ is an integer.

(b) The $k$th key is searched among $k$ places in the sorted chain of $k-1$ keys. A binary search over $k$ places needs at most $\lceil\lg k\rceil$ comparisons, and for some input it needs exactly that many, so the sum is the worst case. For the closed form let $q=\lceil\lg n\rceil$. For $1\le j<q$ exactly $2^{j-1}$ values of $k\le n$ have $\lceil\lg k\rceil=j$ (namely $2^{j-1}<k\le2^j$), and $n-2^{q-1}$ values have $\lceil\lg k\rceil=q$. With $\sum_{j=1}^{q-1}j2^{j-1}=(q-2)2^{q-1}+1$ (induction on $q$), the sum is $(q-2)2^{q-1}+1+q(n-2^{q-1})=qn-2^q+1$. $\square$

*Example 1.* $n=5$: $\lceil\lg120\rceil=7$ and $B(5)=0+1+2+2+3=8$. So binary insertion uses one comparison more than the bound.

*Example 2.* $n=8$: $B(8)=8\cdot3-8+1=17$, and $\lceil\lg8!\rceil=\lceil15.3\rceil=16$.

**Definition C5.5.3.1.3 (efficiency of a partial order, TAOCP eq. 5.3.1(22)).** Let $G$ be a directed acyclic graph on the $n$ keys, in which an arc $x\to y$ means that $K_x<K_y$ is known. $T(G)$ is the number of permutations of $\{1,\ldots,n\}$ assigned to the vertices so that the number of $x$ is below the number of $y$ for each arc. If $G$ was reached after $k$ comparisons, its efficiency is $E(G)=n!/(2^kT(G))$.

Node: 5.3.1-def-efficiency · Lean: not yet stated

*Explanation.* Without any comparison, $G$ has no arcs, $T(G)=n!$, $k=0$ and $E=1$. A final chain has $T=1$, and its efficiency is $n!/2^k$.

*Example 1.* Three disjoint pairs $a_i\to b_i$ on 6 keys after 3 comparisons: $T=720/2^3=90$, since each pair has half of its two orders, and $E=720/(2^3\cdot90)=1$.

*Example 2.* The chain on 5 keys reached after 7 comparisons has $T=1$ and $E=120/128=15/16$.

**Theorem C5.5.3.1.4 (rules for the efficiency, TAOCP eq. 5.3.1(23), (25) and (26)).** (a) If a comparison $i:j$ at a graph $G$ gives the graphs $G_1$ (for $K_i<K_j$) and $G_2$ (for $K_i>K_j$), then $T(G)=T(G_1)+T(G_2)$, and the child with the larger $T$ has efficiency at most $E(G)$. (b) If $G$ has no arc between two parts $G'$ with $n'$ vertices and $G''$ with $n''$ vertices, then $T(G)=\binom{n'+n''}{n'}T(G')T(G'')$ and $E(G)=E(G')E(G'')$, with the comparisons counted as $k=k'+k''$. (c) If a comparison tree for $n$ keys has height at most $K$, then every graph $G$ that the tree reaches has $E(G)\ge n!/2^K$.

Node: 5.3.1-(25) · Lean: not yet stated

*Plan.* Split the consistent permutations by the answer of one comparison for (a). Choose the places of $G'$ for (b). Follow the heavier child down to a leaf for (c).

*Proof.* (a) Each permutation consistent with $G$ has either $K_i<K_j$ or $K_i>K_j$, so it is counted in exactly one of $T(G_1)$ and $T(G_2)$. If $T(G_1)\ge T(G_2)$, then $T(G_1)\ge T(G)/2$, so $E(G_1)=n!/(2^{k+1}T(G_1))\le n!/(2^kT(G))=E(G)$.

(b) A consistent permutation of $G$ is made by choosing which $n'$ of the $n'+n''$ values go to $G'$, and then a consistent assignment of the chosen values in $G'$ and in $G''$, independently. The formula for $E$ follows from $(n'+n'')!/(n'!\,n''!)\cdot n'!\,n''!=(n'+n'')!$.

(c) Start at $G$ and follow the child with the larger $T$ at each node. By (a) the efficiency does not increase. The walk ends at a leaf of the tree, whose graph is a chain with $T=1$, at some depth $k'\le K$, with efficiency $n!/2^{k'}\ge n!/2^K$. So $E(G)\ge n!/2^{k'}\ge n!/2^K$. $\square$

*Example 1.* For $n=5$ and $K=7$ every graph reached must have $E\ge120/128=15/16$. The graph of two pairs $a<b$, $c<d$ on four of the keys plus a lone key has $T=120/4=30$ and $k=2$, and $E=120/(4\cdot30)=1$.

*Example 2.* For $n=6$ and $K=10$ the threshold is $720/1024=45/64\approx0.7031$. Table 4 shows that comparing the small key of one pair with the large key of another gives a child with efficiency $0.6$, which is below the threshold, so no ten step procedure may make that comparison after the three pairs.

**Theorem C5.5.3.1.5 (the sequence t and the cost of the insertion phase, TAOCP eq. 5.3.1(12) to (16)).** Let $t_0=t_1=1$ and $t_k=2^k-t_{k-1}$. Then $t_k=(2^{k+1}+(-1)^k)/3$, and $w_k=t_0+\cdots+t_{k-1}=\lfloor2^{k+1}/3\rfloor$. In Algorithm C5.5.3.1.9, when $h$ keys $b_j$ are inserted, the key $b_j$ with $t_{k-1}<j\le t_k$ meets at most $2^k-1$ keys in the part of the chain it searches, so it costs at most $k$ comparisons. The insertion phase costs at most $G(h)=kh-w_k$ comparisons, for $t_{k-1}\le h\le t_k$.

Node: 5.3.1-(13) · Lean: `TAOCP.S5_3_1.tSeq_eq`, `TAOCP.S5_3_1.wSeq_eq` (partial)

*Plan.* Solve the recurrence. Count the keys that can lie below $a_j$ for the chain bound. Sum by parts.

*Proof.* The closed form for $t_k$ holds for $k=0$ and $k=1$ (both are 1), and if it holds for $k-1$ then $2^k-(2^k+(-1)^{k-1})/3=(3\cdot2^k-2^k+(-1)^k)/3=(2^{k+1}+(-1)^k)/3$. For $w_k$: $w_0=0=\lfloor2/3\rfloor$, and $\lfloor2^{k+2}/3\rfloor-\lfloor2^{k+1}/3\rfloor=t_k$ by cases on the parity of $k$ (for $k$ even it is $(2^{k+2}-1)/3-(2^{k+1}-2)/3=(2^{k+1}+1)/3$, and for $k$ odd it is $(2^{k+2}-2)/3-(2^{k+1}-1)/3=(2^{k+1}-1)/3$).

For the chain bound: the keys inserted in the group $t_{k-1}<j\le t_k$ are taken in decreasing order of $j$. When $b_j$ is inserted, the keys before $a_j$ in the chain are among $a_1,\ldots,a_{j-1}$ (at most $j-1$ keys), $b_1,\ldots,b_{t_{k-1}}$ (all inserted earlier, and each below its $a_i\le a_j$), and the $b_i$ with $j<i\le t_k$ inserted earlier in the same group (at most $t_k-j$). That is at most $(j-1)+t_{k-1}+(t_k-j)=t_{k-1}+t_k-1=2^k-1$ keys, so at most $2^k$ places, and binary search needs at most $k$ comparisons. If $n$ is odd, the last key $b_h$ with $h=\lceil n/2\rceil=j$ has no $a_j$ and searches the whole chain, which holds $a_1,\ldots,a_{j-1}$ and $b_1,\ldots,b_{t_{k-1}}$, at most $2^k-1$ keys again.

For the sum, the keys $b_j$ with $2\le j\le h$ in the group $k$ number $t_k-t_{k-1}$ (the last group is cut at $h$), so for $t_{K-1}\le h\le t_K$ the cost is at most $\sum_{k=1}^{K-1}k(t_k-t_{k-1})+K(h-t_{K-1})$. Summing by parts, $\sum_{k=1}^{K-1}k(t_k-t_{k-1})=(K-1)t_{K-1}-(t_0+\cdots+t_{K-2})$, and the total is $Kh-(t_0+\cdots+t_{K-1})=Kh-w_K$. $\square$

*Example 1.* Table 2 lists $t_k=1,1,3,5,11,21,43,\ldots$ and $w_k=0,1,2,5,10,21,42,\ldots$.

*Example 2.* For $h=4$: $t_2=3\le4\le t_3=5$, so $G(4)=3\cdot4-w_3=12-5=7$. This is the cost of $b_3,b_2$ (two each) and $b_4$ (three): $2+2+3=7$.

**Theorem C5.5.3.1.6 (the bound F(n), TAOCP eq. 5.3.1(14) to (19)).** Define $F(0)=F(1)=0$ and $F(n)=\lfloor n/2\rfloor+F(\lfloor n/2\rfloor)+G(\lceil n/2\rceil)$. Algorithm C5.5.3.1.9 makes at most $F(n)$ comparisons, and $F(n)=\sum_{k=1}^{n}\lceil\lg(3k/4)\rceil$.

Node: 5.3.1-(19) · Lean: `TAOCP.S5_3_1.F`, `TAOCP.S5_3_1.F_eq_sum` (partial)

*Plan.* The recurrence counts the three phases. Then show by induction on $n$ that the difference $F(n)-F(n-1)$ is $f(n)=\lceil\lg(3n/4)\rceil$.

*Proof.* The count follows from Algorithm C5.5.3.1.9: $\lfloor n/2\rfloor$ comparisons of pairs, at most $F(\lfloor n/2\rfloor)$ for the recursive sort of the large keys, and at most $G(\lceil n/2\rceil)$ for the insertions (Theorem C5.5.3.1.5, with $h=\lceil n/2\rceil$).

For the sum, first note that $f(n)=k$ if and only if $2^{k-1}<3n/4\le2^k$, that is $2^{k+1}/3<n\le2^{k+2}/3$, that is (as $n$ is an integer, and $w_k=\lfloor2^{k+1}/3\rfloor$) $w_k<n\le w_{k+1}$. Now induct on $n$, with $F(1)=0=f(1)$. Let $n=2m$ be even. Then $\lfloor n/2\rfloor-\lfloor(n-1)/2\rfloor=1$, $F(m)-F(m-1)=f(m)$ by the hypothesis, and $G(m)-G(m)=0$. So $F(n)-F(n-1)=1+\lceil\lg(3m/4)\rceil=\lceil\lg(3\cdot2m/4)\rceil=f(n)$. Let $n=2m+1$ be odd. Then the first two differences are 0, and $G(m+1)-G(m)=k$, where $k$ is the index with $t_{k-1}\le m<t_k$ (the key $b_{m+1}$ is in the group $k$). It remains to show that $f(2m+1)=k$, that is $w_k<2m+1\le w_{k+1}$. From the formulas for $t$ and $w$: $w_{k+1}=2t_k-1$ if $k$ is even and $w_{k+1}=2t_k$ if $k$ is odd, and the same with $k-1$ for $w_k$. For both parities, since $2m+1$ is odd, $2m+1\le w_{k+1}$ is equivalent to $m\le t_k-1$, and $2m+1>w_k$ is equivalent to $m\ge t_{k-1}$. Both hold. So $F(n)-F(n-1)=f(n)$ for all $n\ge2$, and summing gives the claim. $\square$

*Example 1.* $F(5)=\lceil\lg\frac34\rceil+\lceil\lg\frac32\rceil+\lceil\lg\frac94\rceil+\lceil\lg3\rceil+\lceil\lg\frac{15}4\rceil=0+1+2+2+2=7$.

*Example 2.* $F(12)=F(11)+\lceil\lg9\rceil=26+4=30$, and the recurrence gives $6+F(6)+G(6)=6+10+14=30$, with $G(6)=4\cdot6-w_4=24-10=14$ since $t_3=5\le6\le t_4=11$.

**Theorem C5.5.3.1.7 (merge insertion is optimal for some n, TAOCP eq. 5.3.1(20)).** $S(n)=F(n)=\lceil\lg n!\rceil$ for $n=1,\ldots,11$ and for $n=20,21$. For the other $n\le33$ the bound $F(n)$ is larger than $\lceil\lg n!\rceil$, and these two bounds alone do not decide $S(n)$. Computer searches give $S(n)$ for $n=12,13,14,15$ and 22 (Table 1).

Node: 5.3.1-(20) · Lean: not yet stated

*Proof.* Theorem C5.5.3.1.2(a) gives $S(n)\ge\lceil\lg n!\rceil$, and Theorem C5.5.3.1.6 gives $S(n)\le F(n)$. For the listed $n$, Table 1 (computed by Python, with $\lceil\lg n!\rceil$ taken as the bit length of $n!-1$ and $F(n)$ from the sum) shows the two numbers equal. $\square$

*Example 1.* $S(5)=7$ and $S(11)=26$.

*Example 2.* $S(21)=66$ since $\lceil\lg21!\rceil=66=F(21)$, while binary insertion gives $B(21)=74$.

**Theorem C5.5.3.1.8 (least external path length and the mean, TAOCP eq. 5.3.1(34) to (36)).** (a) Among the binary trees with $N\ge2$ leaves in which each internal node has two children, the least sum of the depths of the leaves is $(q+1)N-2^q$ with $q=\lceil\lg N\rceil$, reached when $2^q-N$ leaves are at depth $q-1$ and $2N-2^q$ at depth $q$. (b) Hence every comparison sort of $n$ keys has a mean number of comparisons (over all $n!$ orders) of at least $\lg N+(1+\theta-2^\theta)$ with $N=n!$ and $\theta=\lceil\lg N\rceil-\lg N$, which is at least $\lg n!$ and at most $\lg n!+0.0861$.

Node: 5.3.1-(34) · Lean: `TAOCP.S5_3_1.BTree.epl_ge`, `TAOCP.S5_3_1.BTree.epl_bal`, `TAOCP.S5_3_1.CTree.Sorts.total_cost_ge` (partial)

*Plan.* An exchange argument gives two adjacent levels. Counting by the Kraft sum fixes the numbers on the levels. Then calculus on $\theta$.

*Proof.* (a) Suppose a tree has a leaf $x$ at depth $l$ and a leaf $y$ at depth $h\ge l+2$, and take $y$ to be a deepest leaf. The sibling $z$ of $y$ is also a leaf, since a deeper node under it would be deeper than $y$. Delete $y$ and $z$, so that their parent $p$ becomes a leaf at depth $h-1$, and give $x$ two leaf children at depth $l+1$. The number of leaves stays $N$. The sum of depths changes from $l+2h$ to $(h-1)+2(l+1)$, a change of $l-h+1\le-1$. So a tree of least sum has all leaves at two adjacent depths $l$ and $l+1$ (or one depth). If $x$ leaves are at depth $l$ and $y$ at depth $l+1$, then $x+y=N$ and $x2^{-l}+y2^{-l-1}=1$ (the Kraft equality for a full binary tree), so $2x+y=2^{l+1}$, hence $x=2^{l+1}-N$ and $y=2N-2^{l+1}$, both non negative, which gives $2^l\le N\le2^{l+1}$, so $l+1=q$ (or $l=q$ if $N=2^l$, when $y=0$). The sum is $(q-1)(2^q-N)+q(2N-2^q)=(q+1)N-2^q$.

(b) The mean number of comparisons of a tree with $N=n!$ leaves is the sum of depths divided by $N$, at least $q+1-2^q/N$. With $q=\lg N+\theta$ this is $\lg N+1+\theta-2^\theta$. The function $g(\theta)=1+\theta-2^\theta$ has $g(0)=g(1)=0$, and $g'(\theta)=1-2^\theta\ln2$ is zero at $2^\theta=1/\ln2$, where $g=1-(1+\ln\ln2)/\ln2=0.0860713\ldots$, the maximum. $\square$

*Example 1.* $n=3$: $N=6$, $q=3$, the least sum is $4\cdot6-8=16$, reached by Example 2 of Definition C5.5.3.1.1 (leaves at depths 2 and 3: $2+2+3\cdot4=16$).

*Example 2.* $n=4$: $N=24$, $q=5$, the least sum is $6\cdot24-32=112$, a mean of $112/24=4.667$ against $\lg24=4.585$.

### Algorithms and programs

**Algorithm C5.5.3.1.9 (merge insertion, TAOCP Section 5.3.1, due to Ford and Johnson).** Input: a list $X$ of $n$ distinct keys. Output: the sorted list.

Node: Algorithm 5.3.1M · Lean: not yet stated

*The idea.* Compare the keys in pairs, and sort the larger keys of the pairs by the same method. The larger keys, in order, with the smaller partner of the first one, form a sorted chain. The other smaller keys are inserted into the chain, in the order of Theorem C5.5.3.1.5.

*The steps.*

```text
procedure MergeInsert(X[1..n]):
    if n <= 1: return X
    m <- floor(n/2);  h <- ceil(n/2)
    for i <- 1 to m:
        compare X[2i-1] with X[2i]
        big[i] <- the larger;  small[big[i]] <- the smaller
    A[1..m] <- MergeInsert(big[1..m])               # a_1 < ... < a_m
    for i <- 1 to m:  b[i] <- small[A[i]]           # partner of a_i
    if n is odd:  b[h] <- X[n]                      # no partner
    chain <- [ b[1], A[1], ..., A[m] ]
    k <- 2
    while t[k-1] < h:
        for j <- min(t[k], h) downto t[k-1] + 1:
            if j <= m: stop <- position of A[j] in chain
            else:      stop <- length(chain) + 1
            insert b[j] into chain[1 .. stop-1] by binary search
        k <- k + 1
    return chain

binary search of x in c[lo .. hi]:     # x goes to one of hi-lo+2 places
    while lo <= hi:
        mid <- ceil((lo + hi) / 2)     # the higher middle key when their number is even
        compare x with c[mid]
        if x < c[mid]: hi <- mid - 1 else: lo <- mid + 1
    insert x just before position lo
```

with $t_1=1$, $t_2=3$, $t_3=5$, $t_4=11,\ldots$ from $t_k=2^k-t_{k-1}$. The search compares with the middle key, and with the higher of the two middle keys when their number is even. Over $s$ places it makes $\lfloor\lg s\rfloor$ or $\lceil\lg s\rceil$ comparisons, so at most $\lceil\lg s\rceil$. The counts of the hand runs below are for this choice of middle. The other choice gives the same worst case, but it can change the count of a single run.

*A worked run.* The input is $6,2,8,1,7,3,5,4$ ($n=8$). Pairs: $6{:}2$, $8{:}1$, $7{:}3$, $5{:}4$ (4 comparisons), so the large keys are $6,8,7,5$ and the small partners are $2,1,3,4$. The recursive call on $6,8,7,5$ compares $6{:}8$ and $7{:}5$ (2 comparisons), takes the large keys $8,7$ and compares them (1 comparison), which gives $7<8$ with partners $5,6$. The chain is $5,7,8$ and $b_2=6$ is inserted before $8$, among $5,7$ (2 comparisons), giving $5,6,7,8$. That call used 5 comparisons. Back at the top, the partners of $5,6,7,8$ are $b_1=4$, $b_2=2$, $b_3=3$, $b_4=1$, and the chain is $4,5,6,7,8$. Group $k=2$ is $j=3,2$: $b_3=3$ goes before $a_3=7$ among $4,5,6$ (2 comparisons), giving $3,4,5,6,7,8$; $b_2=2$ goes before $a_2=6$ among $3,4,5$ (2 comparisons), giving $2,3,4,5,6,7,8$. Group $k=3$ is $j=\min(5,4)=4$ down to 4: $b_4=1$ goes before $8$ among 6 keys $2,\ldots,7$ and $a_4$ is 8, so among $2,3,4,5,6,7$ (3 comparisons). The result is $1,2,\ldots,8$. The total is $4+5+2+2+3=16=F(8)$. (With the lower middle key, the last search compares $1$ with $4$ and then with $2$ and stops after 2 comparisons, so the total would be 15.)

A second run with an odd $n=5$ and the input $4,1,5,2,3$. Pairs: $4{:}1$ gives large $4$, small $1$; $5{:}2$ gives large $5$, small $2$ (2 comparisons). The key $3$ has no partner. The recursive call on $4,5$ makes 1 comparison and gives $4<5$. So $A=(4,5)$, $b_1=1$, $b_2=2$, $b_3=3$, and the chain is $1,4,5$. Here $h=3$, and the group $k=2$ is $j=3,2$. Key $b_3=3$ has no $a_3$, so it is inserted into the whole chain $1,4,5$ (2 comparisons), giving $1,3,4,5$. Then $b_2=2$ goes before $a_2=5$, among $1,3,4$ (2 comparisons), giving $1,2,3,4,5$. The total is $2+1+2+2=7=F(5)$.

*Correctness.* Invariant at the head of each pass of the `for j` loop: the chain is sorted, holds $b_1$, all of $A$, and every $b_i$ with $i$ in a group already done or with $i>j$ in the current group; and each such $b_i$ with $i\le m$ lies before $a_i$. The key $b_j$ is smaller than $a_j$, so it belongs before $a_j$, and the search among the keys before $a_j$ puts it in its place. When the loops end, every $b_j$ with $j\le h$ is in the chain. The groups cover $j=2,\ldots,h$ in the order $t_{k-1}<j\le t_k$ because $t_k$ grows until it reaches $h$.

*Cost.* At most $F(n)$ comparisons (Theorem C5.5.3.1.6). A computer check ran the algorithm over all $n!$ inputs for $n\le10$, and the largest number of comparisons found equals $F(n)$ in each case, which is $0,1,3,5,7,10,13,16,19,22$.

### Tables

#### Table 1: the information bound, binary insertion and merge insertion

$\lceil\lg n!\rceil$ is computed exactly as the bit length of $n!-1$. $B(n)$ is computed by the closed form of Theorem C5.5.3.1.2 and checked against the sum. $F(n)$ is the sum of Theorem C5.5.3.1.6, and the recurrence agrees with it for $n<3000$. The last column gives $S(n)$ where it is known: by Theorem C5.5.3.1.7 where it equals $F(n)$, by the computer search of Wells for $n=12$, and by the computer searches of Peczarski for $n=13,14,15,22$.

| $n$ | $\lceil\lg n!\rceil$ | $B(n)$ | $F(n)$ | what is known of $S(n)$ |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 2 | 1 | 1 | 1 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 3 | 3 | 3 | 3 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 4 | 5 | 5 | 5 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 5 | 7 | 8 | 7 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 6 | 10 | 11 | 10 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 7 | 13 | 14 | 13 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 8 | 16 | 17 | 16 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 9 | 19 | 21 | 19 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 10 | 22 | 25 | 22 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 11 | 26 | 29 | 26 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 12 | 29 | 33 | 30 | $S(n)=30$ (Wells, computer search) |
| 13 | 33 | 37 | 34 | $S(n)=34$ (Peczarski, computer search) |
| 14 | 37 | 41 | 38 | $S(n)=38$ (Peczarski, computer search) |
| 15 | 41 | 45 | 42 | $S(n)=42$ (Peczarski, computer search) |
| 16 | 45 | 49 | 46 | not settled in this chapter |
| 17 | 49 | 54 | 50 | not settled in this chapter |
| 18 | 53 | 59 | 54 | not settled in this chapter |
| 19 | 57 | 64 | 58 | not settled in this chapter |
| 20 | 62 | 69 | 62 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 21 | 66 | 74 | 66 | $S(n)=F(n)=\lceil\lg n!\rceil$ |
| 22 | 70 | 79 | 71 | $S(n)=71$ (Peczarski, computer search) |
| 23 | 75 | 84 | 76 | not settled in this chapter |
| 24 | 80 | 89 | 81 | not settled in this chapter |
| 25 | 84 | 94 | 86 | not settled in this chapter |
| 26 | 89 | 99 | 91 | not settled in this chapter |
| 27 | 94 | 104 | 96 | not settled in this chapter |
| 28 | 98 | 109 | 101 | not settled in this chapter |
| 29 | 103 | 114 | 106 | not settled in this chapter |
| 30 | 108 | 119 | 111 | not settled in this chapter |
| 31 | 113 | 124 | 116 | not settled in this chapter |
| 32 | 118 | 129 | 121 | not settled in this chapter |
| 33 | 123 | 135 | 126 | not settled in this chapter |

The first $n$ where $F(n)>\lceil\lg n!\rceil$ is 12, and from 22 on it holds for every $n$ in the table. The book states that $F(47)=201$ is beaten, since sorting 5 and 42 keys needs $F(5)+F(42)=7+171=178$ comparisons and a merge of the two lists needs 22 more, which gives 200 (the merging method is due to Schulte Mönting and is not shown here). The book also says that Manacher proved $S(n)<F(n)$ for infinitely many $n$, the first being 189.

#### Table 2: the sequence t and the groups of insertions

| $k$ | $t_k$ | $w_k=t_0+\cdots+t_{k-1}$ | $\lfloor 2^{k+1}/3\rfloor$ | $F(n)-F(n-1)=k$ for $n$ in |
|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 1 to 1 |
| 1 | 1 | 1 | 1 | 2 to 2 |
| 2 | 3 | 2 | 2 | 3 to 5 |
| 3 | 5 | 5 | 5 | 6 to 10 |
| 4 | 11 | 10 | 10 | 11 to 21 |
| 5 | 21 | 21 | 21 | 22 to 42 |
| 6 | 43 | 42 | 42 | 43 to 85 |
| 7 | 85 | 85 | 85 | 86 to 170 |
| 8 | 171 | 170 | 170 | 171 to 341 |
| 9 | 341 | 341 | 341 | 342 to 682 |

#### Table 3: the mean of merge insertion and the external path bound

$N=n!$. The column $n!\bar F(n)$ is the sum, over all $n!$ inputs, of the comparisons of Algorithm C5.5.3.1.9, computed by running the algorithm. The bound is $(q+1)N-2^q$ with $q=\lceil\lg N\rceil$.

| $n$ | $n!$ | bound (34) | $n!\bar F(n)$ | mean of merge insertion | bound divided by $n!$ |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0.0000 | 0.0000 |
| 2 | 2 | 2 | 2 | 1.0000 | 1.0000 |
| 3 | 6 | 16 | 16 | 2.6667 | 2.6667 |
| 4 | 24 | 112 | 112 | 4.6667 | 4.6667 |
| 5 | 120 | 832 | 832 | 6.9333 | 6.9333 |
| 6 | 720 | 6896 | 6912 | 9.6000 | 9.5778 |
| 7 | 5040 | 62368 | 62784 | 12.4571 | 12.3746 |
| 8 | 40320 | 619904 | 623232 | 15.4571 | 15.3746 |

Merge insertion reaches the bound for $n\le5$. For $n=6$ the sum is 6912 against 6896, because some inputs are sorted in 8 comparisons, which puts leaves on the three depths 8, 9 and 10, while the bound has them on the depths 9 and 10 only.

#### Table 4: the first comparison after three pairs on six keys

The graph has the arcs $a_1\to b_1$, $a_2\to b_2$, $a_3\to b_3$ (here written $0\to1$, $2\to3$, $4\to5$ with the smaller key first). For each new comparison the table gives $T$ for the two answers, and the efficiency $720/(2^4\max T)$ of the heavier child. A ten comparison sort needs efficiency at least $45/64\approx0.7031$.

| comparison | $T$ for the two answers | efficiency of the heavier child | allowed for 10 comparisons |
|---|---|---|---|
| smaller key of one pair with smaller key of another | 45 and 45 | 1 | yes |
| large key with large key of another pair | 45 and 45 | 1 | yes |
| smaller key of one pair with the large key of another | 75 and 15 | 0.6 | no |

There are 12 comparisons between keys of different pairs: 3 of a small key with a small key, 3 of a large key with a large key, and 6 of a small key with a large key. A comparison inside a pair is redundant.

### The exercises

The table lists the 36 exercises of Section 5.3.1. The ratings and markers come from the map, and the topic is given in one phrase. X3 has no solution of this section yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.3.1-1 | 20 |  | Comparison trees for four elements by binary insertion and by merging | not yet stated | not yet in X3 |
| 5.3.1-2 | 24 | M | B(n) is at most L(n), with the cases of equality | not yet stated | not yet in X3 |
| 5.3.1-3 | 22 | M | Weak orderings and the generating function 1/(2-e^z) | not yet stated | not yet in X3 |
| 5.3.1-4 | 27 | HM | Asymptotic value of the number of weak orderings (Gross) | not yet stated | not yet in X3 |
| 5.3.1-5 | 16 |  | A ternary tree for three elements with ties | not yet stated | not yet in X3 |
| 5.3.1-6 | 22 | ▶ M | S'(n) equals S(n) for ternary comparisons | not yet stated | not yet in X3 |
| 5.3.1-7 | 20 |  | Ternary tree for four keys that are 0 or 1 | not yet stated | not yet in X3 |
| 5.3.1-8 | 26 |  | Ternary tree for four keys from -1, 0, +1 | not yet stated | not yet in X3 |
| 5.3.1-9 | 20 | M | Worst case for keys that are 0 or 1 | not yet stated | not yet in X3 |
| 5.3.1-10 | 25 | ▶ M | Mean cost for keys that are 0 or 1 | not yet stated | not yet in X3 |
| 5.3.1-11 | 27 | HM | S_m(n) is n lg m + O(1) | not yet stated | not yet in X3 |
| 5.3.1-12 | 25 | ▶ M | Sorting with ties by comparison trees (Bouricius) | not yet stated | not yet in X3 |
| 5.3.1-13 | 28 | M | Proof of the difference formula (17) for F(n) | `TAOCP.S5_3_1.Ex13.solved` | not yet in X3 |
| 5.3.1-14 | 24 | M | Closed form for the sum (19) | `TAOCP.S5_3_1.Ex14.solved` | not yet in X3 |
| 5.3.1-15 | 21 | M | Asymptotic B(n) and F(n) up to O(log n) | not yet stated | not yet in X3 |
| 5.3.1-16 | 26 | HM | F(n) exceeds the information bound for n at least 22 (Hwang and Lin) | not yet stated | not yet in X3 |
| 5.3.1-17 | 20 | M | Proof of the two forms (29) | not yet stated | not yet in X3 |
| 5.3.1-18 | 20 |  | Whether an efficiency 12!/2^29 line would prove S(12)=29 | not yet stated | not yet in X3 |
| 5.3.1-19 | 40 |  | A heuristic rule for choosing the next comparison | not yet stated | not yet in X3 |
| 5.3.1-20 | 26 | ▶ M | Trees of least external path length have leaves on two levels | `TAOCP.S5_3_1.Ex20.solved` | not yet in X3 |
| 5.3.1-21 | 21 | M | Balance conditions on the subtree sizes of a tree | `TAOCP.S5_3_1.Ex21.solved` | not yet in X3 |
| 5.3.1-22 | 24 | M | Trees of least external path length from the subtree sizes | not yet stated | not yet in X3 |
| 5.3.1-23 | 10 |  | Multiple list insertion has O(n) mean time, and the lower bound | not yet stated | not yet in X3 |
| 5.3.1-24 | 27 |  | A six-element tree with leaves on levels 10 and 11 (Picard) | not yet stated | not yet in X3 |
| 5.3.1-25 | 11 |  | External nodes on level 13 for seven elements | `TAOCP.S5_3_1.Ex25.solved` | not yet in X3 |
| 5.3.1-26 | 42 | M | A seven-element procedure of least mean cost | not yet stated | not yet in X3 |
| 5.3.1-27 | 20 | ▶ | A tree for three keys with unequal probabilities | not yet stated | not yet in X3 |
| 5.3.1-28 | 40 |  | A MIX program that sorts five keys fastest | not yet stated | not yet in X3 |
| 5.3.1-29 | 25 | M | Parity of a permutation by comparisons (Chase) | not yet stated | not yet in X3 |
| 5.3.1-30 | 23 | M | Sorting by comparison-exchange trees (S_e(n) at most S(n)+n-1) | not yet stated | not yet in X3 |
| 5.3.1-31 | 38 | M | S_e(5) equals 8 | not yet stated | not yet in X3 |
| 5.3.1-32 | 42 | M | S_e(n) for small n greater than 5 | not yet stated | not yet in X3 |
| 5.3.1-33 | 30 | M | Real-valued search trees (Hibbard) | not yet stated | not yet in X3 |
| 5.3.1-34 | 50 | M | Exact S(n) for infinitely many n | not yet stated | not yet in X3 |
| 5.3.1-35 | 49 |  | The exact value of S(16) | not yet stated | not yet in X3 |
| 5.3.1-36 | 50 | M | Kislitsyn's conjecture on digraphs with two good arcs | not yet stated | not yet in X3 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_3_1.lean`, in the namespace `TAOCP.S5_3_1`. It has no `sorry`. A comparison tree on $n$ records is `TAOCP.S5_3_1.CTree`, the inputs are the permutations of `Fin n`, and `TAOCP.S5_3_1.CTree.Sorts` says that two different inputs reach different leaves. A tree that sorts has at least $n!$ leaves and height at least $\lceil\lg n!\rceil$ (`TAOCP.S5_3_1.CTree.Sorts.factorial_le_two_pow_height`, `TAOCP.S5_3_1.CTree.Sorts.clog_factorial_le_height`), and `TAOCP.S5_3_1.CTree.Sorts.total_cost_ge` is the bound on the total cost over all inputs. The worst case of binary insertion has the closed form of `TAOCP.S5_3_1.binaryInsertion_eq_sum` and `TAOCP.S5_3_1.binaryInsertion_add_pow`. The count $F(n)$ of merge insertion is defined by its recurrence as `TAOCP.S5_3_1.F`. The file proves the formulas for $t_k$ and $w_k$ (`TAOCP.S5_3_1.tSeq_eq`, `TAOCP.S5_3_1.wSeq_eq`), the sum $F(n)=\sum\lceil\lg(3k/4)\rceil$ (`TAOCP.S5_3_1.F_eq_sum`), and the closed form (`TAOCP.S5_3_1.F_succ_eq_iff`, `TAOCP.S5_3_1.F_closed`). For extended binary trees (`TAOCP.S5_3_1.BTree`) it proves the bound on the external path length (`TAOCP.S5_3_1.BTree.epl_ge`), the balanced tree that reaches it (`TAOCP.S5_3_1.BTree.bal`, `TAOCP.S5_3_1.BTree.epl_bal`), and the description of the minimal trees (`TAOCP.S5_3_1.BTree.minimal_iff`). The Node lines with "partial" are weaker than the item: merge insertion itself is not defined, only its comparison count, so nothing says that the algorithm sorts or makes at most $F(n)$ comparisons. Exercises 5.3.1-13, 14, 20, 21 and 25 are stated and proved (`TAOCP.S5_3_1.Ex13.solved`, `TAOCP.S5_3_1.Ex14.solved`, `TAOCP.S5_3_1.Ex20.solved`, `TAOCP.S5_3_1.Ex21.solved`, `TAOCP.S5_3_1.Ex25.solved`, files in `TAOCP/Solutions/S5_3_1/`). Left out: the efficiency of a partial order, the exact values of $S(n)$ for small $n$, Algorithm M, and the other exercises.

### Notes and history

H. B. Demuth's thesis (Stanford, 1956) has the seven comparison sort of five keys, which is the case $n=5$ of merge insertion. L. Ford Jr. and S. Johnson found the general method, and A. Hadian proved in 1969 that $F(n)-F(n-1)=\lceil\lg(3n/4)\rceil$, which gives the sum formula of Theorem C5.5.3.1.6. The sequence $t_k$ also appears in a gcd algorithm of Section 4.5.2. H. Steinhaus conjectured in 1950 that binary insertion is optimal, and S. Trybuła and P. Czen disproved this. M. Wells proved $S(12)=30$ by a computer search, and M. Peczarski extended it to $S(13)=34$, $S(14)=38$, $S(15)=42$ and $S(22)=71$. The efficiency of a partial order is due to F. Hwang and S. Lin, the bound on the mean number of comparisons to A. Gleason (1956), and the study of the trees that reach it for $n=9$ and 10 to Y. Césari (1968).

