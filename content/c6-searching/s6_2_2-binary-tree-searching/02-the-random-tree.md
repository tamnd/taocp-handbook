---
title: The random binary search tree
follows: "6.2.2"
nodes: ["6.2.2-def-random-tree", "6.2.2-lem-root", "6.2.2-thm-mean", "6.2.2-table-average"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The random binary search tree

### Overview

The tree of the last file has a bad worst case. This part shows that the bad orders are rare. If the keys arrive in a random order, the mean number of comparisons of a search is $2(1+1/N)H_N-3$, about $2\ln N$. The proof needs only the relation $E=I+2N$ of 6.2 and a recurrence for the harmonic numbers. A table gives the exact means for $N\le30$ and compares them with the best tree.

### The ideas

**Equal chances for the orders.** Give the $N!$ orders of arrival the same probability. A tree is then more or less likely, and the balanced trees are the most likely ones.

**The cost of a key is fixed at its insertion.** The path to a node does not change after the insertion of the node. So a successful search for a key costs one more than the insertion of the key did.

**An insertion is a search of a gap.** The $j$-th key to arrive falls into a uniformly chosen gap of the tree of the first $j-1$ keys. So its cost is the mean cost $C'_{j-1}$ of a failed search.

**One recurrence.** The two facts give $C_N$ as an average of $C'_0,\ldots,C'_{N-1}$. The relation between $C_N$ and $C'_N$ turns this into a recurrence for $C'_N$ of the first order.

### Definitions, results and proofs

**Definition C6.6.2.2.7 (random tree).** Let $n\ge0$ and let a set of $n$ keys be given. A random tree on these keys is the binary search tree built by Algorithm T from a permutation of the keys, where all $n!$ permutations have the same probability. The tree of the empty permutation is the empty tree.

Node: 6.2.2-def-random-tree · Lean: `TAOCP.S6_2_2.BTree.ofList`

*Explanation.* The probability of a tree $T$ is the number of permutations that build $T$, divided by $n!$. The probabilities of different trees are not equal. The mean costs below are means over this probability, and over the choice of the key or the gap.

*Example.* For $n=2$ with the keys $1,2$: the order $1,2$ gives the tree with the root $1$ and the right child $2$, and the order $2,1$ gives the tree with the root $2$ and the left child $1$. Each tree has the probability $1/2$.

*Example.* For $n=3$ the six orders give five trees. The orders $2,1,3$ and $2,3,1$ build the same balanced tree, so its probability is $1/3$. Each of the other four orders $1,2,3$, $1,3,2$, $3,1,2$, $3,2,1$ builds its own tree, with the probability $1/6$.

**Lemma C6.6.2.2.8 (the root of a random tree).** In a random tree on the keys $1,\ldots,n$ with $n\ge1$, the root is the key $r$ with the probability $1/n$ for each $r$. Given that the root is $r$, the left subtree is a random tree on $1,\ldots,r-1$, the right subtree is a random tree on $r+1,\ldots,n$, and the two are independent. The probability of a tree is determined by these two facts: $P(T)=\frac1nP(L)P(R)$ when $T$ has the root $r$, the left subtree $L$ and the right subtree $R$.

Node: 6.2.2-lem-root · Lean: not yet stated

*Explanation.* This is the recursion of quicksort in the language of trees. The first key plays the part of the pivot.

*Example.* For $n=3$ and $r=2$: the left subtree is the random tree on $\{1\}$ and the right subtree is the random tree on $\{3\}$. Both are single nodes with the probability $1$, so the tree with the root $2$ has $P=\frac13\cdot1\cdot1=\frac13$, as the example for $n=3$ shows.

*Example.* For $n=3$ and $r=1$: the right subtree is a random tree on $\{2,3\}$, and each of its two trees has the probability $1/2$. So each of the two trees with the root $1$ has $P=\frac13\cdot\frac12=\frac16$.

*Proof.* The root is the first key of the permutation. So the root is $r$ for exactly $(n-1)!$ permutations, which is the fraction $1/n$. Take the permutations that start with $r$. The remaining $n-1$ places hold the $r-1$ smaller keys and the $n-r$ larger keys, mixed in any way. The left subtree depends only on the order of the smaller keys, and the right subtree depends only on the order of the larger keys, because a key smaller than $r$ goes into the left subtree and meets only nodes of that subtree. A permutation of the $n-1$ places is the same as the choice of the positions of the smaller keys, an order of the smaller keys and an order of the larger keys. All $\binom{n-1}{r-1}(r-1)!(n-r)!$ choices occur once and have the same probability. So the two orders are independent and uniform, and the two subtrees are independent random trees. The formula for $P(T)$ follows, and it fixes $P(T)$ by induction on $n$. $\square$

**Theorem C6.6.2.2.9 (the mean cost of a random tree).** Let $C_N$ be the mean number of comparisons of a successful search for a key chosen at random among the $N$ keys of a random tree, and $C'_N$ the mean number for an unsuccessful search for a gap chosen at random among the $N+1$ gaps. Then
$$C'_N=2H_{N+1}-2,\qquad C_N=2\Bigl(1+\frac1N\Bigr)H_N-3\quad(N\ge1),\qquad\text{where }H_n=1+\tfrac12+\cdots+\tfrac1n.$$

Node: 6.2.2-thm-mean · Lean: `TAOCP.S6_2_2.BTree.meanSuccessful_eq` (partial)

*Explanation.* The value $C'_N$ grows by $2/(N+1)$ when a key is added. So both means grow like $2\ln N$, which is $2\ln2\cdot\lg N\approx1.386\lg N$, not like $N$.

*Example.* For $N=3$: $C'_3=2H_4-2=2\cdot\frac{25}{12}-2=\frac{13}6$ and $C_3=2\cdot\frac43\cdot\frac{11}{6}-3=\frac{17}9$. Check from the five trees of the example for $n=3$. The balanced tree (probability $\frac13$) has the comparisons $1,2,2$ for its keys, mean $\frac53$. Each of the four path trees has $1,2,3$, mean $2$. The total mean is $\frac13\cdot\frac53+\frac23\cdot2=\frac{17}9$. This agrees.

*Example.* For $N=1$: $C'_1=2H_2-2=1$ and $C_1=2\cdot2\cdot1-3=1$. A tree of one key has two gaps, both need $1$ comparison.

*Proof.* Part 1: the cost of a key. Let a random tree on $N$ keys be built by the order $a_1,\ldots,a_N$. When $a_j$ is inserted, the tree holds $a_1,\ldots,a_{j-1}$, and these keys form a random tree on their set (their order is uniform). The rank of $a_j$ among the $j$ keys $a_1,\ldots,a_j$ is uniform and independent of the order of the first $j-1$, so $a_j$ falls into a uniformly chosen gap of that tree. By the theorem of the last file it takes as many comparisons as the level of the gap, so its mean cost is $C'_{j-1}$. The path from the root to a node never changes when later keys arrive, so a successful search for $a_j$ takes one comparison more than its insertion did. Averaging over the $N$ keys,
$$C_N=1+\frac{C'_0+C'_1+\cdots+C'_{N-1}}{N}.$$
Part 2: the relation. For a tree with the internal path length $I$ and the external path length $E=I+2N$ (the relation of 6.2), a key chosen at random takes $1+I/N$ comparisons on the mean and a gap chosen at random takes $E/(N+1)$. So $(1+\frac1N)\cdot\frac{E}{N+1}-1=\frac{I+2N}{N}-1=1+\frac IN$. Taking the mean over all trees gives $C_N=(1+\frac1N)C'_N-1$. Part 3: the recurrence. Put this into Part 1 and multiply by $N$:
$$(N+1)C'_N=2N+C'_0+C'_1+\cdots+C'_{N-1}.$$
The same equation for $N-1$ is $NC'_{N-1}=2(N-1)+C'_0+\cdots+C'_{N-2}$ when $N\ge2$. Subtract: $(N+1)C'_N-NC'_{N-1}=2+C'_{N-1}$, so $C'_N=C'_{N-1}+\frac2{N+1}$. Also $C'_0=0$, since the empty tree has one gap and no comparison. So $C'_N=2\sum_{j=1}^N\frac1{j+1}=2(H_{N+1}-1)$. Part 4: the successful search. By Part 2, $C_N=(1+\frac1N)\cdot2(H_{N+1}-1)-1$. Put $H_{N+1}=H_N+\frac1{N+1}$: the term $(1+\frac1N)\cdot\frac2{N+1}$ is $\frac2N$, so $C_N=2(1+\frac1N)H_N+\frac2N-2(1+\frac1N)-1=2(1+\frac1N)H_N-3$. $\square$

*The size of the numbers.* The harmonic number is $H_N=\ln N+\gamma+O(1/N)$ with $\gamma=0.5772\ldots$ (Section 1.2.7). So $C_N=2\ln N+2\gamma-3+O(\log N/N)$. Here $2\gamma-3\approx-1.846$. For $N=30$ the formula gives $2\ln30+2\gamma-3\approx4.957$, while the exact $C_{30}=5.2563$. The difference $0.30$ is of the size of $(2\ln N+2\gamma+1)/N\approx0.298$, the next term of the expansion. A tree built from a random order makes about $38.6\%$ more comparisons than $\lg N$ for large $N$, because $2\ln N/\lg N=2\ln2\approx1.386$.

*The table.* The table has the exact means for $N\le10$ as fractions and the decimals for the larger $N$, to $4$ places. The last column is the mean $C_N$ of the best tree, which is binary search of 6.2.1: $C_N=k+1-(2^{k+1}-k-2)/N$ with $k=\lfloor\lg N\rfloor$. For $N=30$ the random tree makes $5.2563/4.1333\approx1.27$ times the comparisons of the best tree. The values of the second and third column come from the closed forms of the theorem. The values of $C_N$ agree for $N\le7$ with the means over all $N!$ orders, computed by building the tree from every order.

| $N$ | $C'_N$ | $C_N$ | best tree, $C_N$ |
|---|---|---|---|
| 1 | 1 = 1.0000 | 1 = 1.0000 | 1.0000 |
| 2 | 5/3 = 1.6667 | 3/2 = 1.5000 | 1.5000 |
| 3 | 13/6 = 2.1667 | 17/9 = 1.8889 | 1.6667 |
| 4 | 77/30 = 2.5667 | 53/24 = 2.2083 | 2.0000 |
| 5 | 29/10 = 2.9000 | 62/25 = 2.4800 | 2.2000 |
| 6 | 223/70 = 3.1857 | 163/60 = 2.7167 | 2.3333 |
| 7 | 481/140 = 3.4357 | 717/245 = 2.9265 | 2.4286 |
| 8 | 4609/1260 = 3.6579 | 3489/1120 = 3.1152 | 2.6250 |
| 9 | 4861/1260 = 3.8579 | 3727/1134 = 3.2866 | 2.7778 |
| 10 | 55991/13860 = 4.0398 | 43391/12600 = 3.4437 | 2.9000 |
| 11 | 4.2064 | 3.5888 | 3.0000 |
| 12 | 4.3603 | 3.7236 | 3.0833 |
| 13 | 4.5031 | 3.8495 | 3.1538 |
| 14 | 4.6365 | 3.9676 | 3.2143 |
| 15 | 4.7615 | 4.0789 | 3.2667 |
| 16 | 4.8791 | 4.1840 | 3.3750 |
| 17 | 4.9902 | 4.2838 | 3.4706 |
| 18 | 5.0955 | 4.3786 | 3.5556 |
| 19 | 5.1955 | 4.4689 | 3.6316 |
| 20 | 5.2907 | 4.5553 | 3.7000 |
| 21 | 5.3816 | 4.6379 | 3.7619 |
| 22 | 5.4686 | 4.7172 | 3.8182 |
| 23 | 5.5519 | 4.7933 | 3.8696 |
| 24 | 5.6319 | 4.8666 | 3.9167 |
| 25 | 5.7088 | 4.9372 | 3.9600 |
| 26 | 5.7829 | 5.0053 | 4.0000 |
| 27 | 5.8543 | 5.0712 | 4.0370 |
| 28 | 5.9233 | 5.1349 | 4.0714 |
| 29 | 5.9900 | 5.1965 | 4.1034 |
| 30 | 6.0545 | 5.2563 | 4.1333 |

Node: 6.2.2-table-average · Lean: not yet stated

### Algorithms and programs

The algorithm of this part is Algorithm 6.2.2T of the first file. The cost in comparisons is the depth of the node, and the theorem above gives its mean. The mean number of comparisons to build a random tree of $N$ keys is the sum $C'_0+\cdots+C'_{N-1}=N(C_N-1)$ by Part 1 of the proof. The value for $N=30$ is $30\cdot4.2563\approx127.7$.

### The exercises

The table of all $49$ exercises of Section 6.2.2 is in the third file. Exercises 6.2.2-6 and 6.2.2-8 go beyond the mean and ask for the distribution of the cost of one insertion and of the path length. Exercise 6.2.2-7 asks for the mean cost of a search for the $m$th largest key.

### Lean

The file `TAOCP/V3/S6_2_2.lean` of tamnd/taocp-lean at main (commit 978c0ec) builds the random tree as `TAOCP.S6_2_2.BTree.ofList` applied to each order of the keys $0,\ldots,n-1$ in `TAOCP.S6_2_2.BTree.orders`. It proves that the sum of the internal path lengths over all $n!$ orders is $n!$ times the closed form of Section 5.2.2 (`TAOCP.S6_2_2.BTree.sum_ipl_orders`), and that the mean number of comparisons of a successful search is $C_N=2(1+1/N)H_N-3$ for $N\ge1$ (`TAOCP.S6_2_2.BTree.meanSuccessful_eq`, with the harmonic numbers `harmonic` of Mathlib). The Lean theorem covers $C_N$ only, not $C'_N$, so its Node line says "partial". The lemma on the root and the table are not stated. Exercise 6.2.2-7 is stated in `TAOCP/Problems/S6_2_2/Ex7.lean` without a proof.

### Notes and history

The proof makes no use of the shape of the trees. It uses only that the $j$-th key falls into a random gap. Random trees are not the whole story. The next file proves that one random deletion keeps a random tree random, and it notes that long runs of deletions and insertions can still leave the random class.
