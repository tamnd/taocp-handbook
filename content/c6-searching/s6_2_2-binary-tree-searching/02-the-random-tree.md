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

The worst case of the last file is a path, and a path would make the tree useless. But the bad orders are rare. If the keys arrive in a random order, the mean number of comparisons of a successful search is $2(1+1/N)H_N-3$, about $2\ln N$, which is only $1.386$ times the $\lg N$ of the best tree. The proof needs two things: the relation $E=I+2N$ between the path lengths, from 6.2, and a first-order recurrence for the mean cost of a failed search. A table then gives the exact means for $N\le30$ beside the means of the best tree.

### The ideas

Give all $N!$ orders of arrival the same probability. Some trees are then more likely than others, and the balanced ones are the most likely.

Two facts about the cost drive the whole computation. First, the path to a node never changes after the node is inserted, so a successful search for a key costs one comparison more than the insertion of that key did. Second, the $j$-th key to arrive falls into a uniformly chosen gap of the tree of the first $j-1$ keys, so its insertion costs the mean $C'_{j-1}$ of a failed search in that tree. Together they express the mean $C_N$ of a successful search as an average of $C'_0,\ldots,C'_{N-1}$, and the relation between $C_N$ and $C'_N$ turns that average into a recurrence of the first order for $C'_N$.

### Definitions, results and proofs

The first need is to say what random means, since the trees are not equally likely and the probability has to be placed on the orders.

**Definition C6.6.2.2.7 (random tree).** Let $n\ge0$ and let a set of $n$ keys be given. A random tree on these keys is the binary search tree built by Algorithm T from a permutation of the keys, where all $n!$ permutations have the same probability. The tree of the empty permutation is the empty tree.

Node: 6.2.2-def-random-tree · Lean: `TAOCP.S6_2_2.BTree.ofList`

The probability of a tree $T$ is the number of permutations that build $T$, divided by $n!$, so it is not the same for all trees, and the mean costs below are means over this probability and over the choice of a key or a gap. For the keys $1,2$ the order $1,2$ gives the tree with the root $1$ and the right child $2$, and the order $2,1$ gives the tree with the root $2$ and the left child $1$; each tree has probability $1/2$. For three keys the six orders give only five trees, and that is where the inequality shows. The orders $2,1,3$ and $2,3,1$ build the same balanced tree, so its probability is $1/3$, while each of the other four orders $1,2,3$, $1,3,2$, $3,1,2$, $3,2,1$ builds its own tree, with probability $1/6$.

To compute with these probabilities, look at the root. The first key to arrive is the root, and it splits the others into those that go left and those that go right, which is the way quicksort splits on its pivot.

**Lemma C6.6.2.2.8 (the root of a random tree).** In a random tree on the keys $1,\ldots,n$ with $n\ge1$, the root is the key $r$ with the probability $1/n$ for each $r$. Given that the root is $r$, the left subtree is a random tree on $1,\ldots,r-1$, the right subtree is a random tree on $r+1,\ldots,n$, and the two are independent. The probability of a tree is determined by these two facts: $P(T)=\frac1nP(L)P(R)$ when $T$ has the root $r$, the left subtree $L$ and the right subtree $R$.

Node: 6.2.2-lem-root · Lean: not yet stated

Check it on $n=3$. For $r=2$ both subtrees are single nodes of probability $1$, so $P=\frac13\cdot1\cdot1=\frac13$, which is the balanced tree found above. For $r=1$ the right subtree is a random tree on $\{2,3\}$, whose two trees have probability $\frac12$ each, so each of the two trees with the root $1$ has $P=\frac13\cdot\frac12=\frac16$.

The proof rests on one observation: a key smaller than the root meets only nodes of the left subtree, so the shape of the left subtree depends only on the relative order of the smaller keys, and likewise on the right.

*Proof.* The root is the first key of the permutation. So the root is $r$ for exactly $(n-1)!$ permutations, which is the fraction $1/n$. Take the permutations that start with $r$. The remaining $n-1$ places hold the $r-1$ smaller keys and the $n-r$ larger keys, mixed in any way. The left subtree depends only on the order of the smaller keys, and the right subtree depends only on the order of the larger keys, because a key smaller than $r$ goes into the left subtree and meets only nodes of that subtree. A permutation of the $n-1$ places is the same as the choice of the positions of the smaller keys, an order of the smaller keys and an order of the larger keys. All $\binom{n-1}{r-1}(r-1)!(n-r)!$ choices occur once and have the same probability. So the two orders are independent and uniform, and the two subtrees are independent random trees. The formula for $P(T)$ follows, and it fixes $P(T)$ by induction on $n$. $\square$

Now the main computation. Let $C_N$ be the mean cost of a successful search and $C'_N$ that of a failed one.

**Theorem C6.6.2.2.9 (the mean cost of a random tree).** Let $C_N$ be the mean number of comparisons of a successful search for a key chosen at random among the $N$ keys of a random tree, and $C'_N$ the mean number for an unsuccessful search for a gap chosen at random among the $N+1$ gaps. Then
$$C'_N=2H_{N+1}-2,\qquad C_N=2\Bigl(1+\frac1N\Bigr)H_N-3\quad(N\ge1),\qquad\text{where }H_n=1+\tfrac12+\cdots+\tfrac1n.$$

Node: 6.2.2-thm-mean · Lean: `TAOCP.S6_2_2.BTree.meanSuccessful_eq`

The value $C'_N$ grows by $2/(N+1)$ when a key is added, so both means grow like $2\ln N=2\ln2\cdot\lg N\approx1.386\lg N$ and not like $N$. For $N=1$ the formulas give $C'_1=2H_2-2=1$ and $C_1=2\cdot2\cdot1-3=1$, as they should, since a tree of one key has two gaps, both reached with $1$ comparison. For $N=3$, $C'_3=2H_4-2=2\cdot\frac{25}{12}-2=\frac{13}6$ and $C_3=2\cdot\frac43\cdot\frac{11}{6}-3=\frac{17}9$. This can be checked from the five trees above. The balanced tree (probability $\frac13$) has the comparisons $1,2,2$ for its keys, mean $\frac53$. Each of the four path trees has $1,2,3$, mean $2$. The total mean is $\frac13\cdot\frac53+\frac23\cdot2=\frac{17}9$, in agreement.

The proof has four parts. The first two relate $C_N$ to $C'_j$ in two ways, by insertion and by path length; combining them gives a recurrence, and solving it gives the formulas.

*Proof.* Part 1: the cost of a key. Let a random tree on $N$ keys be built by the order $a_1,\ldots,a_N$. When $a_j$ is inserted, the tree holds $a_1,\ldots,a_{j-1}$, and these keys form a random tree on their set (their order is uniform). The rank of $a_j$ among the $j$ keys $a_1,\ldots,a_j$ is uniform and independent of the order of the first $j-1$, so $a_j$ falls into a uniformly chosen gap of that tree. By the theorem of the last file it takes as many comparisons as the level of the gap, so its mean cost is $C'_{j-1}$. The path from the root to a node never changes when later keys arrive, so a successful search for $a_j$ takes one comparison more than its insertion did. Averaging over the $N$ keys,
$$C_N=1+\frac{C'_0+C'_1+\cdots+C'_{N-1}}{N}.$$
Part 2: the relation. For a tree with the internal path length $I$ and the external path length $E=I+2N$ (the relation of 6.2), a key chosen at random takes $1+I/N$ comparisons on the mean and a gap chosen at random takes $E/(N+1)$. So $(1+\frac1N)\cdot\frac{E}{N+1}-1=\frac{I+2N}{N}-1=1+\frac IN$. Taking the mean over all trees gives $C_N=(1+\frac1N)C'_N-1$. Part 3: the recurrence. Put this into Part 1 and multiply by $N$:
$$(N+1)C'_N=2N+C'_0+C'_1+\cdots+C'_{N-1}.$$
The same equation for $N-1$ is $NC'_{N-1}=2(N-1)+C'_0+\cdots+C'_{N-2}$ when $N\ge2$. Subtract: $(N+1)C'_N-NC'_{N-1}=2+C'_{N-1}$, so $C'_N=C'_{N-1}+\frac2{N+1}$. Also $C'_0=0$, since the empty tree has one gap and no comparison. So $C'_N=2\sum_{j=1}^N\frac1{j+1}=2(H_{N+1}-1)$. Part 4: the successful search. By Part 2, $C_N=(1+\frac1N)\cdot2(H_{N+1}-1)-1$. Put $H_{N+1}=H_N+\frac1{N+1}$: the term $(1+\frac1N)\cdot\frac2{N+1}$ is $\frac2N$, so $C_N=2(1+\frac1N)H_N+\frac2N-2(1+\frac1N)-1=2(1+\frac1N)H_N-3$. $\square$

How large is this? The harmonic number is $H_N=\ln N+\gamma+O(1/N)$ with $\gamma=0.5772\ldots$ (Section 1.2.7), so $C_N=2\ln N+2\gamma-3+O(\log N/N)$, and $2\gamma-3\approx-1.846$. For $N=30$ this gives $2\ln30+2\gamma-3\approx4.957$, while the exact $C_{30}=5.2563$. The difference $0.30$ is of the size of $(2\ln N+2\gamma+1)/N\approx0.298$, the next term of the expansion, so the expansion needs that term for small $N$. For large $N$ a tree built from a random order makes about $38.6\%$ more comparisons than $\lg N$, because $2\ln N/\lg N=2\ln2\approx1.386$.

The table gives the exact means for $N\le10$ as fractions and the decimals for larger $N$, to $4$ places, from the closed forms of the theorem. The last column is the mean $C_N$ of the best tree, which is binary search of 6.2.1: $C_N=k+1-(2^{k+1}-k-2)/N$ with $k=\lfloor\lg N\rfloor$. At $N=30$ the random tree makes $5.2563/4.1333\approx1.27$ times the comparisons of the best tree, so for tables of this size the price of not balancing is about a quarter. To test the closed form, build the tree from every one of the $N!$ orders with a short program and average; for $N\le7$ the means agree with $C_N$.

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

The algorithm of this part is Algorithm 6.2.2T of the first file, with cost the depth of the node, and the theorem above gives its mean. Part 1 of the proof also gives the mean cost of building a whole random tree of $N$ keys: the sum $C'_0+\cdots+C'_{N-1}$, which equals $N(C_N-1)$. For $N=30$ that is $30\cdot4.2563\approx127.7$ comparisons, about $4.3$ per key.

### The exercises

The table of all $49$ exercises of Section 6.2.2 is in the third file. Exercises 6.2.2-6 and 6.2.2-8 go beyond the mean: they ask for the distribution of the cost of one insertion and of the path length. Exercise 6.2.2-7 asks for the mean cost of a search for the $m$th largest key, and it can be done with the method of the theorem above.

### Lean

The Lean file builds the random tree as the tree of each order of the keys $0,\ldots,n-1$, and proves the sum of the internal path lengths over all $n!$ orders in terms of the closed form of Section 5.2.2. From this it derives that the mean number of comparisons of a successful search is $C_N=2(1+1/N)H_N-3$ for $N\ge1$, with the harmonic numbers of Mathlib. The model is the exact average over all orders, so no probability space appears and the statement is a finite one. The result for $C'_N$, the lemma on the root and the table are not stated. Exercise 6.2.2-7 is stated without a proof.

### Notes and history

The proof makes no use of the shape of the trees; it uses only that the $j$-th key falls into a random gap. That is also why the answer is so clean, and why it fails for sequences of insertions and deletions mixed, where the trees stop being random. The next file proves that one random deletion keeps a random tree random, and notes that long runs of deletions and insertions can still leave the random class.
