---
title: Entropy and the cost of a tree
follows: "6.2.2"
nodes: ["6.2.2-(18)", "6.2.2-(24)", "Lemma 6.2.2E", "Theorem 6.2.2B", "Theorem 6.2.2M", "6.2.2-alg-midpoint-tree"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Entropy and the cost of a tree

### Overview

The dynamic program of the last file finds the least cost of a tree, but it does not say how large that cost is, and for a table too big for a program of quadratic time one would like to know at least what to expect. Two bounds need only the weights. The entropy $H$ of the weights is a lower bound up to a correction term, and $H+2-P$ is an upper bound, where $P$ is the total weight of the keys. Both have full proofs here, and the proof of the upper bound builds a tree that costs at most this much and needs no table at all. The part uses the cost of a tree and the weights of the last file.

### The ideas

A search tree turns the weights into yes and no questions, and its cost is the mean number of questions asked. Information theory says that no scheme can use fewer questions on the mean than the entropy of the weights, which is why the entropy is the natural lower bound.

To turn this into a proof for search trees, two facts about sums over nodes are needed. The cost of a tree is the sum, over the internal nodes, of the weight of the subtree below the node: a weight on level $l$ is counted once for each internal node above it. And the entropy of the leaves of a tree is the sum, over the internal nodes, of the weight of the node times the entropy of the choice that the node makes, with nothing left over, because the logarithms of the inner weights cancel in pairs. So both quantities are sums over the same nodes, and they can be compared node by node.

The comparison needs one inequality. Each node of a search tree makes a three-way choice: left, stop, or right. A short inequality bounds the entropy of such a choice by its middle probability, and summed over the nodes it bounds $H$ by the cost.

For the upper bound the idea is geometric. Put the weights on a line of length $1$ and mark the middle of each gap weight. A key whose weight is large leaves a wide space around its neighbours, so a short binary string separates it from them and it stands near the root.

### Definitions, results and proofs

Entropy comes first, since both bounds are stated with it.

**Definition C6.6.2.2.19 (entropy, TAOCP eq. 6.2.2-(18)).** Let $\pi_1,\ldots,\pi_m$ be nonnegative numbers with $\pi_1+\cdots+\pi_m=1$. For nonnegative weights $w_1,\ldots,w_m$ with a positive sum $W$, $H$ of the weights means $H(\pi_1,\ldots,\pi_m)$ with $\pi_i=w_i/W$. A term with $\pi_i=0$ counts as $0$ in the sum below. The entropy is
$$H(\pi_1,\ldots,\pi_m)=\sum_{i=1}^m\pi_i\lg\frac1{\pi_i}.$$

Node: 6.2.2-(18) · Lean: not yet stated

The number $\lg(1/\pi_i)$ is the number of yes and no questions that an event of probability $\pi_i$ is worth, and the entropy is the mean of this number. The term $\pi\lg(1/\pi)$ tends to $0$ when $\pi\to0^+$, so the convention for $\pi_i=0$ keeps $H$ continuous. The entropy is largest, $\lg m$, when all $\pi_i=1/m$, and it is $0$ when one $\pi_i=1$. For $(\pi_1,\pi_2,\pi_3,\pi_4)=(\frac12,\frac14,\frac18,\frac18)$ one finds $H=\frac12\cdot1+\frac14\cdot2+\frac18\cdot3+\frac18\cdot3=1.75$, which is the mean length of the codes $0,10,110,111$. For the weights $(4,2,6,1,5;1,3,0,2,1,2)$ of the worked run in the last file the total is $27$, and $H=3.0558$ to four places; the weight $0$ adds nothing.

The next inequality is the one that links the entropy to the cost at a single node.

**Lemma C6.6.2.2.20 (a bound on a three-way choice, TAOCP eq. 6.2.2-(24)).** Let $p,q,r\ge0$ with $p+q+r=1$ and let $x>0$. Then
$$H(p,q,r)\le p\lg x+1+\lg\Bigl(1+\frac1{2x}\Bigr).$$

Node: 6.2.2-(24) · Lean: not yet stated

Here $p$ is the middle branch, the branch that stops at the key. The bound grows with $p$ only through $p\lg x$, and the parameter $x$ will be chosen at the end, once for the whole tree. For $(p,q,r)=(\frac12,\frac14,\frac14)$ and $x=\frac12$ one has $H=1.5$ and the bound is $\frac12\lg\frac12+1+\lg2=1.5$, so it is an equality; with $x=1$ the bound is $0+1+\lg1.5=1.585$, so a bad choice of $x$ loses a little. For $(p,q,r)=(\frac14,\frac34,0)$ and $x=\frac12$ the entropy is $0.8113$ and the bound is $\frac14\lg\frac12+1+\lg2=1.75$, which is far from tight when one branch is empty.

The proof uses the concavity of the logarithm. Writing each term of the entropy as a logarithm of a ratio $a_i/\pi_i$ lets Jensen's inequality absorb the probabilities, and the numbers $a_i$ can then be chosen to give the form of the bound.

*Proof.* The inequality of Jensen for the concave function $\lg$ says that, for $\pi_i>0$ with $\sum\pi_i=1$ and $t_i>0$, $\sum\pi_i\lg t_i\le\lg\sum\pi_it_i$. Let $(\pi_1,\pi_2,\pi_3)=(p,q,r)$ and keep only the indices with $\pi_i>0$. Take positive numbers $a_i$ and put $t_i=a_i/\pi_i$. Then
$$H(p,q,r)=\sum\pi_i\lg\frac{a_i}{\pi_i}-\sum\pi_i\lg a_i\le\lg\sum_ia_i-\sum_i\pi_i\lg a_i.$$
Choose $a_1=1/(2x)$ and $a_2=a_3=\frac12$. Then $\sum a_i\le\frac1{2x}+1$, and $-\sum\pi_i\lg a_i=p\lg(2x)+(q+r)=p\lg x+p+q+r=p\lg x+1$. So $H(p,q,r)\le\lg(1+\frac1{2x})+p\lg x+1$. If some $\pi_i=0$, its term is missing on both sides of the first line, and $\sum a_i$ is only smaller. $\square$

The second tool splits the entropy of the leaves along the internal nodes of a tree.

**Lemma C6.6.2.2.21 (the entropy of a tree, TAOCP Lemma 6.2.2E).** Let a rooted tree have nonnegative weights on its leaves with total $1$. Let $W(\alpha)$ be the sum of the weights of the leaves below a node $\alpha$. For an internal node $\alpha$ with $W(\alpha)>0$ let $H(\alpha)$ be the entropy of the choice of a child, that is $H(\alpha)=\sum_{c}\frac{W(c)}{W(\alpha)}\lg\frac{W(\alpha)}{W(c)}$ over the children $c$ of $\alpha$. Then
$$\sum_{\alpha\ \text{internal}}W(\alpha)H(\alpha)=H(\text{the weights of the leaves}).$$

Node: Lemma 6.2.2E · Lean: not yet stated

Each node pays for the information that it adds, and the sum over the whole tree is the information of the leaf that is reached. The terms for nodes of weight $0$ are $0$ and are left out. Take a root with a leaf of weight $\frac12$ and an internal node $B$. The node $B$ has a leaf of weight $\frac14$ and an internal node $C$ with two leaves of weight $\frac18$. Then $H(\text{root})=1$ with $W=1$, $H(B)=1$ with $W=\frac12$, $H(C)=1$ with $W=\frac14$, and the sum is $1+\frac12+\frac14=1.75$, the entropy of the leaf weights $(\frac12,\frac14,\frac18,\frac18)$. A root with three leaves of weight $\frac13$ has the single term $1\cdot\lg3=1.585$.

The proof is a telescoping sum: each node contributes $\phi(\alpha)$ minus the $\phi$ of its children, so the inner terms cancel in pairs.

*Proof.* For an internal node $\alpha$ with $W(\alpha)>0$,
$$W(\alpha)H(\alpha)=\sum_cW(c)\lg W(\alpha)-\sum_cW(c)\lg W(c)=W(\alpha)\lg W(\alpha)-\sum_cW(c)\lg W(c),$$
because the weights of the children add up to $W(\alpha)$. Put $\phi(\nu)=W(\nu)\lg W(\nu)$, with $\phi=0$ for $W=0$. Then $W(\alpha)H(\alpha)=\phi(\alpha)-\sum_c\phi(c)$. Sum over all internal nodes. A node that is not the root is a child exactly once, and an internal node appears once as $\alpha$. So the terms of the internal nodes other than the root cancel, and what is left is $\phi(\text{root})-\sum_{\text{leaves}}\phi(\ell)$. Here $W(\text{root})=1$ and $\phi(\text{root})=0$. So the sum is $-\sum_\ell W(\ell)\lg W(\ell)=\sum_\ell W(\ell)\lg\frac1{W(\ell)}$, which is the entropy of the leaf weights. $\square$

With the two tools, the lower bound can be proved.

**Theorem C6.6.2.2.22 (a lower bound, TAOCP Theorem 6.2.2B).** Let $p_1,\ldots,p_n,q_0,\ldots,q_n$ be nonnegative with total $1$, let $P=p_1+\cdots+p_n$, and let $H=H(p_1,\ldots,p_n,q_0,\ldots,q_n)$. Let $C$ be the cost of any binary search tree for these weights, in particular the least cost. For $P=0$ the claim is $C\ge H$. If $P>0$ and $H\ge2P/e$, then
$$C\ge H-P\lg\frac{eH}{2P}.$$

Node: Theorem 6.2.2B · Lean: not yet stated

The bound holds for every tree with these weights, in any left to right order of the weights, and it is useful when $H$ is large. When all weight is on the gaps, it says $C\ge H$, which is the bound of information theory. When the weight is on the keys, the bound is smaller by $P\lg(eH/2P)$, because a key stops the search at a node and a gap does not. For the weights of the worked run, $H=3.0558$, $P=\frac{18}{27}=\frac23$, and $2P/e=0.49\le H$. The bound is $3.0558-\frac23\lg(e\cdot3.0558\cdot\frac34)=1.2964$, while the least cost is $57/27=2.1111$. For the ten words of the experiment below, $P=1$, $H=3.0397$, and the bound is $3.0397-\lg(e\cdot3.0397/2)=0.9931$, while the least cost is $2.5$. So when all the weight is on the keys the bound is far from the truth, and the table at the end of this part shows how the gap grows.

The proof counts the cost and the entropy over the same nodes. Each internal node of the search tree is given a third, middle child for its key, so that the tree becomes ternary with the keys and the gaps as leaves, and Lemma 6.2.2E applies to it.

*Proof.* Fix a tree $T$ for the weights. Make a ternary tree from it. Each internal node $\alpha$ of $T$ holds a key $j$. Give $\alpha$ a third child between the left and the right child, a leaf of weight $p_j$. The gaps are the other leaves, with the weights $q_k$. The leaf weights sum to $1$. For an internal node $\alpha$ let $W(\alpha)$ be the weight of all the keys and gaps in the subtree of $T$ at $\alpha$. This is the weight below $\alpha$ in the ternary tree.

*Step 1: the cost is a sum over the nodes.* A key $k$ on level $l$ is in the subtree of $l+1$ nodes: its own node and the $l$ nodes above it. A gap on level $l$ is in the subtree of $l$ nodes. So
$$\sum_\alpha W(\alpha)=\sum_kp_k(l_k+1)+\sum_kq_kl'_k=C(T).$$

*Step 2: the entropy.* By the lemma on the entropy of a tree, $H=\sum_\alpha W(\alpha)H(\alpha)$. The choice at $\alpha$ has three probabilities: the left weight, the middle weight $p_j$ and the right weight, each divided by $W(\alpha)$. The middle one is $p_j/W(\alpha)$.

*Step 3: the three-way bound.* Let $x>0$. The lemma on the three-way choice gives
$$W(\alpha)H(\alpha)\le W(\alpha)\Bigl(\frac{p_j}{W(\alpha)}\lg x+1+\lg\bigl(1+\tfrac1{2x}\bigr)\Bigr)=p_j\lg x+W(\alpha)\bigl(1+\lg(1+\tfrac1{2x})\bigr).$$
Sum over $\alpha$. The keys $j$ are all distinct, so
$$H\le P\lg x+\bigl(1+\lg(1+\tfrac1{2x})\bigr)C(T).$$

*Step 4: the choice of $x$.* If $P=0$ then $H\le C(T)$ already, because the right side has $x$ only in the factor $1+\lg(1+1/(2x))$, and this tends to $1$ when $x\to\infty$. Let $P>0$ and $x=H/(2P)$. Then $\frac1{2x}=\frac PH$, and with $\lambda=\lg(1+P/H)$,
$$C(T)\ge\frac{H-P\lg\frac H{2P}}{1+\lambda}.$$
Put $g=\lg\frac{eH}{2P}$. The hypothesis $H\ge2P/e$ says $g\ge0$. Also $H-P\lg\frac H{2P}=H-Pg+P\lg e$. Put $D=H-Pg$, so $D\le H$ since $g\ge0$. If $D\le0$ the claim $C(T)\ge D$ is clear. Let $D>0$. Since $\ln(1+y)\le y$, $\lambda\le\frac PH\lg e$, so $\lambda D\le\lambda H\le P\lg e$. Then
$$\frac{D+P\lg e}{1+\lambda}\ge D\iff D+P\lg e\ge D+\lambda D\iff P\lg e\ge\lambda D,$$
which holds. So $C(T)\ge D=H-P\lg\frac{eH}{2P}$. $\square$

The lower bound says that a tree cannot be too good. The matching question is how bad the best tree can be, and the answer is a construction.

**Theorem C6.6.2.2.23 (an upper bound, TAOCP Theorem 6.2.2M).** Under the assumptions of the last theorem, the least cost satisfies
$$C\le H+2-P.$$

Node: Theorem 6.2.2M · Lean: not yet stated

The proof builds a tree that keeps the left to right order and has cost at most $H+2-P$, so the best tree can only be better. The tree is the one that the algorithm below computes. Together with the last theorem, the least cost lies in a band above the lower bound of width about $2-P+P\lg(eH/2P)$, and for $P=0$ the band is $H\le C\le H+2$. For the weights of the worked run, $H+2-P=3.0558+2-0.6667=4.3892$; the least cost is $2.1111$ and the tree of the algorithm below has cost $60/27=2.2222$. For $n=7$ with $p_k=0$ and eight gaps of weight $\frac18$, $H=3$ and the bound is $5$, while the least cost is $3$, so the bound is generous when the weights are equal.

The idea of the proof is to place the weights on a line, give each gap the point at its middle, and name each point by the shortest binary string whose cell contains it and no other point. The bits of the strings then give a tree, and the length of a string is controlled by the gap around its point.

*Proof.* *Step 1: the points.* Assume first that $q_0>0$, $q_n>0$ and that no triple $(q_{k-1},p_k,q_k)$ is zero. Put $s_k=q_0+p_1+q_1+\cdots+q_{k-1}+p_k+\frac12q_k$ for $0\le k\le n$, so that $s_0=\frac12q_0$. Then $s_k-s_{k-1}=\frac12q_{k-1}+p_k+\frac12q_k>0$, and $0<s_0<s_1<\cdots<s_n=1-\frac12q_n<1$. For a bit string $u$ of length $L$ let its cell be the interval $[(.u)_2,(.u)_2+2^{-L})$. For each $k$ let $\sigma_k$ be a shortest string whose cell holds $s_k$ and no other $s_j$. Such a string exists, because the cells of the first $L$ bits of $s_k$ shrink to $s_k$ and the points are distinct. No $\sigma_k$ is a prefix of $\sigma_j$ for $j\ne k$: otherwise the cell of $\sigma_j$ lies in the cell of $\sigma_k$ and holds $s_j$. So the cells of the $\sigma_k$ are disjoint, and since each holds its own point, the strings are in the lexicographic order of the points.

*Step 2: the tree.* Make the binary trie of $\sigma_0,\ldots,\sigma_n$, with these strings as leaves, and replace each node that has one child by that child. The result has $n+1$ leaves and every internal node has two children, so it has $n$ internal nodes. In symmetric order the leaves are $\sigma_0,\ldots,\sigma_n$. The internal node between the leaves $k-1$ and $k$ is the longest common prefix $\alpha_k$ of $\sigma_{k-1}$ and $\sigma_k$, and it is the key $k$. So the tree is a binary search tree for the keys $1,\ldots,n$. Removing the nodes with one child only lowers the depth, so the cost is at most
$$\sum_{k=1}^np_k(|\alpha_k|+1)+\sum_{k=0}^nq_k|\sigma_k|.$$

*Step 3: the keys.* Both $s_{k-1}$ and $s_k$ have the prefix $\alpha_k$, so they lie in one cell of length $2^{-|\alpha_k|}$, and $s_k-s_{k-1}<2^{-|\alpha_k|}$. Since $p_k\le s_k-s_{k-1}$, it follows that $|\alpha_k|<\lg(1/p_k)$ when $p_k>0$.

*Step 4: the gaps.* Let $q_k>0$ and let $t$ be the least integer with $q_k\ge2^{-t}$, so $t<\lg(1/q_k)+1$. The neighbours of $s_k$ are at distance at least $\frac12q_k\ge2^{-t-1}$ from $s_k$, and the other points are farther. A cell of length $2^{-t-1}$ that holds $s_k$ holds no point at distance $2^{-t-1}$ or more from $s_k$. So the cell of length $2^{-t-1}$ of $s_k$ holds no other point, and $|\sigma_k|\le t+1<\lg(1/q_k)+2$.

*Step 5: the sum.* Terms with a zero weight are zero on both sides. So the cost is less than
$$\sum_{p_k>0}p_k\Bigl(1+\lg\frac1{p_k}\Bigr)+\sum_{q_k>0}q_k\Bigl(2+\lg\frac1{q_k}\Bigr)=P+2(1-P)+H=H+2-P.$$

*Step 6: general weights.* For other weights replace each weight $w$ by $(w+\epsilon)/(1+(2n+1)\epsilon)$. These weights satisfy the assumption of Step 1, so $C_\epsilon\le H_\epsilon+2-P_\epsilon$. The cost of each of the finitely many trees depends continuously on $\epsilon$, so $C_\epsilon\to C$, and $H_\epsilon\to H$ and $P_\epsilon\to P$. $\square$

The limit of Step 6 also removes the need for distinct points, which Exercise 6.2.2-38 asks for.

### Algorithms and programs

The proof is constructive, so it is also an algorithm, and it needs no table of size $n^2$.

**Algorithm C6.6.2.2.24 (the midpoint tree, from the proof of TAOCP Theorem 6.2.2M).** Input: integer weights $p_1,\ldots,p_n\ge0$ and $q_0,\ldots,q_n\ge0$ with $q_0>0$, $q_n>0$ and no zero triple $(q_{k-1},p_k,q_k)$, with total $W$. Output: a binary search tree whose cost is less than $W(H+2-P)$ in weight units.

Node: 6.2.2-alg-midpoint-tree · Lean: not yet stated

The point $s_k$ is the middle of the gap $k$ on a line of length $W$, the bit string $\sigma_k$ names a cell that holds only this point, and the key $k$ sits where the strings of its two neighbours first differ.

```text
function midpoint_tree(p[1..n], q[0..n]):
    W <- sum(p) + sum(q);  acc <- 0
    for k <- 0 to n:
        s[k] <- (2*acc + q[k]) / (2*W)           # exact fraction
        acc <- acc + q[k] + (p[k+1] if k < n else 0)
    for k <- 0 to n:
        sigma[k] <- the shortest bit string whose cell holds s[k]
                    and holds neither s[k-1] nor s[k+1]
    for k <- 1 to n:
        alpha[k] <- length of the longest common prefix of sigma[k-1], sigma[k]
    return build(0, n)

function build(a, b):                             # leaves a..b, keys a+1..b
    if a = b: return gap(a)
    m <- the index k in a+1..b with the least alpha[k]
    return node(key m, build(a, m-1), build(m, b))
```

Each call build$(a,b)$ treats consecutive leaves whose strings share a prefix. The longest common prefix of $\sigma_a,\ldots,\sigma_b$ is as long as the shortest of $\alpha_{a+1},\ldots,\alpha_b$, because the strings are in lexicographic order. This least value is reached once. If $\alpha_k=\alpha_m=\alpha$ with $k<m$, then $\sigma_k$ would start with $\alpha1$ and $\sigma_{m-1}$ with $\alpha0$ although $k\le m-1$, which is against the order. The leaves $a,\ldots,m-1$ continue with the bit $0$ after the prefix and the leaves $m,\ldots,b$ with the bit $1$. So the recursion splits the range exactly where the trie of Step 2 splits. Only the two neighbours are tested for $\sigma_k$, because the points are sorted: a cell that holds a farther point also holds the neighbour between.

For a run, take $n=5$, $p=(4,2,6,1,5)$ and $q=(1,3,0,2,1,2)$, with $W=27$. Before the point $k$ the running sum $acc$ has the values $0,5,10,16,19,25$, so $2\,acc+q_k$ is $1,13,20,34,39,52$ and $s_k=\frac{1}{54},\frac{13}{54},\frac{20}{54},\frac{34}{54},\frac{39}{54},\frac{52}{54}$, which is about $0.019,0.241,0.370,0.630,0.722,0.963$. The shortest strings are found by testing the length $L=0,1,2,\ldots$ and the cell of the point:

| $k$ | $s_k$ | shortest string | cell | why shorter strings fail |
|---|---|---|---|---|
| 0 | 0.019 | 000 | $[0,\frac18)$ | $[0,\frac14)$ holds $s_1$ |
| 1 | 0.241 | 001 | $[\frac18,\frac14)$ | $[0,\frac12)$ and $[0,\frac14)$ hold $s_0$ |
| 2 | 0.370 | 01 | $[\frac14,\frac12)$ | $[0,\frac12)$ holds $s_0$ |
| 3 | 0.630 | 1010 | $[\frac{10}{16},\frac{11}{16})$ | $[\frac58,\frac34)$ holds $s_4$ |
| 4 | 0.722 | 1011 | $[\frac{11}{16},\frac34)$ | $[\frac58,\frac34)$ holds $s_3$ |
| 5 | 0.963 | 11 | $[\frac34,1)$ | $[\frac12,1)$ holds $s_3$ |

The common prefixes of neighbours give $\alpha_1=\mathtt{00}$ (length $2$), $\alpha_2=\mathtt{0}$ (length $1$), $\alpha_3$ empty (length $0$), $\alpha_4=\mathtt{101}$ (length $3$), $\alpha_5=\mathtt1$ (length $1$). The call build$(0,5)$ picks the key $3$ with the least length $0$. On the left, build$(0,2)$ picks key $2$ (length $1$, against $2$ for key $1$) and then build$(0,1)$ gives the key $1$. On the right, build$(3,5)$ picks the key $5$ (length $1$, against $3$) and then build$(3,4)$ gives the key $4$. The tree has the key $3$ at the root, the key $2$ and then the key $1$ on the left, and the key $5$ and then the key $4$ on the right. The keys on levels $0,1,2,1,2$ for $3,2,1,5,4$ cost $6\cdot1+2\cdot2+4\cdot3+5\cdot2+1\cdot3=35$. The gaps $0,\ldots,5$ are on levels $3,3,2,3,3,2$ and cost $1\cdot3+3\cdot3+0\cdot2+2\cdot3+1\cdot3+2\cdot2=25$. The total is $60$, so the cost is $60/27=2.2222$, against the least cost $57/27=2.1111$ and the bound $4.3892$. The tree is within $5.3$ percent of the optimum, and the optimum is not always reached.

For the time, the strings $\sigma_k$ need $|\sigma_k|$ tests of two neighbours each, so the work for the strings is $O(\sum_k|\sigma_k|)$. The calls of build cost $O(n)$ per level of the tree with a scan for the least $\alpha$, and a sparse table or a stack of the $\alpha$ values makes the whole build $O(n)$. The method needs no table of size $n^2$, and its tree is not always optimum, as the run shows.

**Experiment (ten words).** To see how the bounds behave on a natural input, take ten words in the order of the alphabet with their frequencies in a text of $100$ words: and 14, are 3, but 5, for 9, had 2, not 6, of 16, that 8, the 22, was 15. All weight is on the keys, $q_k=0$, so $P=1$. The table compares three trees, with the weighted cost per $100$ words.

| tree | levels of the keys (and, are, but, for, had, not, of, that, the, was) | cost | mean |
|---|---|---|---|
| optimum (the dynamic program) | 2, 4, 3, 1, 3, 2, 0, 2, 1, 2 | 250 | 2.50 |
| insertion in order of falling frequency | 2, 5, 4, 3, 5, 4, 1, 2, 0, 1 | 271 | 2.71 |
| middle key as the root of each range | 2, 1, 2, 3, 0, 2, 3, 1, 2, 3 | 325 | 3.25 |

The levels start at $0$ for the root and a key on level $l$ costs $l+1$ comparisons. The frequencies fall in the order the, of, was, and, for, that, not, but, are, had. The entropy of the weights is $H=3.0397$, so Theorem 6.2.2B gives $C\ge0.9931$ and Theorem 6.2.2M gives $C\le4.0397$. The three trees lie in this band, which is wide, because the lower bound is far below the true cost when all the weight is on the keys. The tree of falling frequency is $8.4$ percent above the optimum and the tree of middle keys is $30$ percent above it, so putting the frequent words near the root matters more than keeping the tree balanced.

**Table (the bounds for five sets of weights).** The table below collects the bounds for five sets of weights, to show how the band behaves. The columns: $W$ is the total weight, $C$ is the least cost in weight units, $C/W$ is the mean, $H$ is the entropy, $P$ is the probability of success, "low" is $H-P\lg(eH/2P)$ (and $H$ for $P=0$), "high" is $H+2-P$, and "mid" is the cost of the midpoint tree. Set A is the worked run. Set B is the ten words. Set C has eight gap weights $(6,2,3,9,4,1,5,8)$ and no key weights, which is the case of the next file. Set D has seven keys and eight gaps, all of weight $1$. Set E has the same eight gaps and no key weights.

| set | $n$ | $W$ | $C$ | $C/W$ | $H$ | $P$ | low | high | mid $/W$ |
|---|---|---|---|---|---|---|---|---|---|
| A | 5 | 27 | 57 | 2.1111 | 3.0558 | 0.6667 | 1.2964 | 4.3892 | 2.2222 |
| B | 10 | 100 | 250 | 2.5000 | 3.0397 | 1 | 0.9931 | 4.0397 | none |
| C | 7 | 38 | 107 | 2.8158 | 2.7636 | 0 | 2.7636 | 4.7636 | 2.9474 |
| D | 7 | 15 | 41 | 2.7333 | 3.9069 | 0.4667 | 2.2697 | 5.4402 | 2.7333 |
| E | 7 | 8 | 24 | 3.0000 | 3.0000 | 0 | 3.0000 | 5.0000 | 3.0000 |

The midpoint tree is not given for B, because $q_n=0$ puts the last point at $1$ and the cells are not defined there. In D and E the midpoint tree is the complete tree and is optimum. In C the optimum is $107/38=2.8158$, which is within $H+2=4.76$ and above $H=2.7636$ by $0.052$.

**Table (the uniform case and the asymptotic step).** How tight can the lower bound be made? The uniform case answers: the correction term cannot be dropped. Let $n=2^m-1$ keys have equal weight $1/n$ and no gap weight. The best tree is the complete tree. It has $2^l$ keys on level $l$ for $0\le l<m$, so
$$C=\frac1n\sum_{l=0}^{m-1}2^l(l+1)=\frac{(m-1)2^m+1}{2^m-1}=m-1+\frac m{2^m-1}.$$
The entropy is $H=\lg n=m+\lg(1-2^{-m})$, which is $m-\frac{\lg e}{2^m}+O(4^{-m})$. So $C-H\to-1$, and the bound of Theorem 6.2.2B, which is $H-\lg(eH/2)$, is below $C$ by about $\lg m-0.56$, which is $\lg\lg n-0.56$ and grows without limit.

| $m$ | $n$ | $C$ (exact) | $C$ | $H=\lg n$ | low | high $=H+1$ |
|---|---|---|---|---|---|---|
| 2 | 3 | 5/3 | 1.6667 | 1.5850 | 0.4778 | 2.5850 |
| 3 | 7 | 17/7 | 2.4286 | 2.8074 | 0.8754 | 3.8074 |
| 4 | 15 | 49/15 | 3.2667 | 3.9069 | 1.4982 | 4.9069 |
| 5 | 31 | 129/31 | 4.1613 | 4.9542 | 2.2029 | 5.9542 |
| 6 | 63 | 107/21 | 5.0952 | 5.9773 | 2.9551 | 6.9773 |
| 7 | 127 | 769/127 | 6.0551 | 6.9887 | 3.7410 | 7.9887 |
| 8 | 255 | 1793/255 | 7.0314 | 7.9944 | 4.5527 | 8.9944 |
| 9 | 511 | 4097/511 | 8.0176 | 8.9972 | 5.3850 | 9.9972 |
| 10 | 1023 | 9217/1023 | 9.0098 | 9.9986 | 6.2342 | 10.9986 |

For these weights the cost is below $H$ for every $m\ge3$, so Theorem 6.2.2B cannot be improved to $C\ge H$ when $P=1$: a search that can stop at a node costs about one comparison less than the information in the answer.

### The exercises

The table of all $49$ exercises of Section 6.2.2 is in the third file. Exercises 6.2.2-34 to 6.2.2-39 concern the entropy and the two theorems of this part. The solutions are in X3.

### Lean

The Lean file does not treat the entropy bounds. The entropy in base $2$, the two lemmas and the two theorems of this part are not stated in it, so the statements here rest on the proofs above and on the numerical tables, which can be recomputed with a short program.

### Notes and history

The lower bound is due to Paul J. Bayer (1975), who also proved a weaker form of the upper bound. The upper bound in the form of Theorem 6.2.2M is due to Kurt Mehlhorn (1977). Gilbert and Moore proved the upper bound for the case $P=0$ in 1959. The notes of Section 6.2.2 of TAOCP give the places.
