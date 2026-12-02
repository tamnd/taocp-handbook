---
title: Deletion from a binary search tree
follows: "6.2.2"
nodes: ["Algorithm 6.2.2D", "6.2.2-lem-splice", "Theorem 6.2.2H", "6.2.2-(10)"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Deletion from a binary search tree

### Overview

A table that grows must also lose entries, and deletion is where a tree is harder to handle than an array. A node with at most one subtree is easy to remove, since its child can take its place. A node with two subtrees needs a replacement, and the natural choice is the next key in symmetric order. This part gives that deletion, runs it by hand on its cases, and then asks the question that matters for the mean costs of the last file: does deleting a key spoil the randomness of the tree? Hibbard's theorem says that it does not, when the key to delete is chosen at random from a random tree.

### The ideas

If the node has no right child, its left child takes its place. If its right child has no left child, the right child takes the place. These are the easy cases.

In the hard case, take the smallest key of the right subtree, which is the next key in symmetric order. This node has no left child, so it can be cut out of the right subtree by replacing it with its right child, and then it can take the place of the deleted node. The order of the keys is kept, because the replacement lies between the keys on its two sides.

For Hibbard's theorem the shapes of the trees are of no help. The proof follows the choice of the root, as the proof of the mean cost did, and shows that the root of the new tree is uniform and its two subtrees are again independent random trees.

### Definitions, results and proofs

The hard case uses the removal of the smallest key of a tree, and the random tree must survive that step. So the lemma on this step comes first.

**Lemma C6.6.2.2.10 (cutting out the smallest key).** Let $T$ be a random tree on $m\ge1$ keys. Let $T^-$ be the tree obtained by replacing the node of the smallest key by its right subtree. Then $T^-$ is a random tree on the other $m-1$ keys.

Node: 6.2.2-lem-splice · Lean: not yet stated

The node of the smallest key has no left child, so it can be cut out with one link change; the lemma says that this cut leaves a random tree. For the keys $1,2,3$ built in the order $2,1,3$ the tree has the root $2$ with the children $1$ and $3$. The cut removes $1$, and the result is the root $2$ with the right child $3$, the tree of the order $2,3$. For the order $1,3,2$ the tree has the root $1$ and the right child $3$ with the left child $2$. The cut removes the root and leaves the tree with the root $3$ and the left child $2$, the tree of the order $3,2$. In both cases the cut tree is the tree of the order with the key $1$ left out, and that is the idea of the proof.

*Proof.* Let $\pi$ be an order of the $m$ keys, and let $\pi^-$ be the order $\pi$ with the key $1$ removed (call the smallest key $1$). The claim is that the tree of $\pi^-$ is the tree of $\pi$ with the node $1$ cut out. Then the lemma follows: if $\pi$ is uniform, then $\pi^-$ is a uniform order of the remaining keys. The claim is proved by induction on the number of keys inserted. Let $t_j$ be the tree after the first $j$ keys of $\pi$ and let $t'_j$ be the tree of the first $j$ keys of $\pi$ without $1$. Before the key $1$ arrives, $t_j=t'_j$. When $1$ arrives, it goes left at every node, so it becomes a leaf at the left end, and cutting it out gives back the tree before. Let a key $k>1$ arrive later. The path of $k$ in $t_j$ may pass through the node $1$. There $k>1$ sends it to the right subtree of $1$. In the tree with $1$ cut out, the right subtree of $1$ stands in the place of the node $1$, so the path continues in the same way. Every other node of the path is the same. So $k$ is attached to the same link in both trees, and the cut of the new tree is the new tree of the cut. $\square$

With the lemma in hand, the theorem can be stated. The renumbering in it only restores the keys $1,\ldots,n$ after one key has gone.

**Theorem C6.6.2.2.11 (Hibbard).** Let $n\ge0$. Let $T$ be a random tree on the keys $1,\ldots,n+1$. Let $x$ be one of these keys, chosen with equal probabilities and independently of $T$. Delete $x$ from $T$ with Algorithm D of this part, and renumber the remaining keys by their order as $1,\ldots,n$. The result is a random tree on $1,\ldots,n$.

Node: Theorem 6.2.2H · Lean: not yet stated

One might fear that deletions push the trees toward paths, since Algorithm D treats left and right differently. The theorem says that one deletion does not, and the statement is about one deletion only: a long mix of insertions and deletions is a harder topic, and Exercise 6.2.2-48 asks for the steady state. For $n=1$ the random tree on $\{1,2\}$ is one of the two trees of two nodes, each with probability $\frac12$, and a deletion of either key leaves a tree of one node, the only random tree on one key. For $n=4$ the claim can be tested by running Algorithm D on all $5!\cdot5=600$ pairs of an order of five keys and a key to delete. The $14$ trees on four keys are built by $1$ order (eight trees), $2$ orders (two trees) or $3$ orders (four trees), which adds up to $24$. In the run, each tree is produced exactly $25$ times for each order that builds it. So the probability of a tree $T$ after the deletion is $25\cdot(\text{count})/600=(\text{count})/24$, which is its probability in the random tree.

The proof is an induction that looks at the root of the tree and sorts the deletions into three cases by the position of $x$ relative to the root.

*Proof.* Induction on $n$. For $n=0$ the tree has one node and the result is the empty tree, which is the only random tree on no keys. Let $n\ge1$ and let the claim hold for every smaller $n$. By the lemma on the root, $T$ has the root $r$ with the probability $\frac1{n+1}$ for each $r$, and given $r$ the left subtree $L$ (keys $<r$, $r-1$ of them) and the right subtree $R$ ($n+1-r$ keys) are independent random trees. Given $r$ the key $x$ is smaller than $r$ with the probability $\frac{r-1}{n+1}$, equal to $r$ with the probability $\frac1{n+1}$, and larger with the probability $\frac{n+1-r}{n+1}$. There are three cases, and the keys are numbered after the deletion.

(a) $x<r$. The deletion works inside $L$ and leaves the root $r$ in its place. Given this case, $x$ is uniform among the keys of $L$. By the induction assumption (for $r-2<n$) the result $L'$ from $L$ is a random tree on $r-2$ keys. The new tree has the root $r-1$, the left subtree $L'$ and the right subtree $R$. Both are independent random trees.

(b) $x>r$. The same, in $R$. The new tree has the root $r$, the left subtree $L$, the right subtree $R'$ a random tree on $n-r$ keys (induction assumption for $n-r<n$). Both are independent random trees.

(c) $x=r$. If $R$ is empty ($r=n+1$), Algorithm D makes $L$ the new tree. It is a random tree on $n$ keys. If $R$ is not empty, Algorithm D puts the smallest key of $R$ in the root and cuts that node out of $R$. After the renumbering the new root is $r$, the left subtree is $L$, and the right subtree is $R$ with the smallest key cut out, which by the lemma on cutting is a random tree on $n-r$ keys, independent of $L$.

Now count the ways in which the new root can be $j$ ($1\le j\le n$). Case (a) with $r=j+1$ has the probability $\frac1{n+1}\cdot\frac j{n+1}$. Case (b) with $r=j$ has $\frac1{n+1}\cdot\frac{n+1-j}{n+1}$. Case (c) with $r=j\le n$ has $\frac1{n+1}\cdot\frac1{n+1}$. Case (c) with $r=n+1$ has the probability $\frac1{(n+1)^2}$ and then the root of the random tree $L$ is $j$ with the probability $\frac1n$. The sum is
$$\frac{j+(n+1-j)+1}{(n+1)^2}+\frac1{n(n+1)^2}=\frac{n(n+2)+1}{n(n+1)^2}=\frac1n.$$
So the new root is uniform. In every way that leads to the root $j$, the new left subtree and the new right subtree are independent random trees on the keys below $j$ and above $j$ (in the last way this is the lemma on the root). So given the new root $j$ the pair of subtrees has the distribution of the lemma. By the lemma on the root, a tree whose root is uniform and whose subtrees are random and independent given the root is a random tree. $\square$

### Algorithms and programs

The algorithm that the theorem is about changes a single link $Q$, the one that points to the node to be deleted.

**Algorithm C6.6.2.2.12 (deletion from a binary search tree).** Input: a binary search tree and a link $Q$ that points to the node to be deleted. Output: the tree without this node. The algorithm changes the link $Q$.

Node: Algorithm 6.2.2D · Lean: `TAOCP.S6_2_2.BTree.deleteRoot`

If the node has no right child, the left child takes its place. Otherwise the algorithm finds the smallest node $S$ of the right subtree, cuts it out of the right subtree, and puts it in the place of the deleted node.

```text
function tree_delete(Q):                 // Q is a link to the node T
    T <- Q
    if rlink[T] = null:
        Q <- llink[T]
    else:
        R <- rlink[T]
        if llink[R] = null:              // R is the smallest node of the right subtree
            llink[R] <- llink[T]
            Q <- R
        else:
            S <- llink[R]
            while llink[S] != null:
                R <- S; S <- llink[S]    // S ends as the smallest node, R as its parent
            llink[S] <- llink[T]
            llink[R] <- rlink[S]         // cut S out of the right subtree
            rlink[S] <- rlink[T]
            Q <- S
    release T
```

In the last branch, $S$ is always the node on the left spine of the right subtree of $T$, and $R$ is its parent. At the end $S$ has no left child, so $S$ is the smallest key of the right subtree of $T$, that is, the key after $T$ in symmetric order.

The new tree is a binary search tree. In the first branch the left subtree of $T$ takes the place of $T$, and all conditions are kept, because the keys of the left subtree were in the interval of $T$. In the two other branches the node $S$ takes the place of $T$. The key of $S$ is larger than every key of the left subtree of $T$ (all are smaller than $K_T$), and smaller than every key that stays in the right subtree (it was the smallest there). The right subtree of $S$ takes the place of $S$ in the old right subtree, and it keeps its order. The keys outside the subtree of $T$ are in the same intervals as before, because $K_S$ lies between the keys that neighbour $K_T$ in the subtree.

There is no separate test for a node with an empty left subtree and a nonempty right subtree. The two other branches handle it, since the left link that they copy is null.

Take the tree of the keys $41,17,66,8,29,52,90,23,35$ of the first file (root $41$, left child $17$ with the children $8$ and $29$, and $29$ with the children $23$ and $35$, right child $66$ with the children $52$ and $90$). The table runs four deletions, each from this tree, and each of them takes a different route through the algorithm.

| deleted key | branch | result |
|---|---|---|
| $8$ | no right child, the left link of $17$ becomes null | $17$ has no left child, the rest is unchanged |
| $66$ | $R=90$ has no left child, so $90$ takes the place of $66$ and gets the left child $52$ | $90$ has the left child $52$ and no right child |
| $17$ | $R=29$, $S=23$ is the smallest, so $23$ takes the place of $17$ with the left child $8$ and the right child $29$ | $29$ keeps the right child $35$ and loses the left child $23$ |
| $41$ | $R=66$, $S=52$, so $52$ becomes the root, with the left subtree of $17$ and the right child $66$ | $66$ keeps the right child $90$ and loses the left child $52$ |

The algorithm follows one path down the tree and changes at most $4$ links at the end, so the number of steps is at most the height of the right subtree of the deleted node. Exercise 6.2.2-12 asks how often the first test succeeds when the deleted key is chosen at random. How long the walk to the successor is on the mean is the next question.

**Theorem C6.6.2.2.13 (the mean length of the walk to the successor).** Delete a key chosen at random from a random tree of $N\ge1$ keys with the algorithm above. The mean number of steps down the left spine of the right subtree, that is the mean number of assignments to $S$, is
$$\frac12+\frac{\frac12-H_N}{N}.$$

Node: 6.2.2-(10) · Lean: not yet stated

The mean is below $\frac12$, so the walk is short on the average, although Exercise 6.2.2-11 shows that it can be long in the worst case. For $N=3$ the value is $\frac12+(\frac12-\frac{11}6)/3=\frac1{18}$. To check by hand, run the algorithm on all $3!\cdot3=18$ pairs of an order and a key: only one pair makes a step, so the mean is $\frac1{18}$. A short program gives $\frac5{48}$, $\frac{43}{300}$, $\frac7{40}$ and $\frac{197}{980}$ for $N=4,5,6,7$, and the formula agrees each time.

The proof compares the depth of the deleted node with the depth of the external node that follows it in symmetric order, because the number of steps is the difference of the two, up to a constant. Both depths have means that the path-length relation gives.

*Proof.* Let the deleted node $T$ be on the level $l$, and let the external node that follows $T$ in symmetric order be on the level $k$. If $T$ has no right child, this external node is the right link of $T$ and $k=l+1$. Otherwise it is the left link of the successor $S$, which lies on the level $k-1$, while the right child of $T$ lies on the level $l+1$. So the walk makes $k-l-2$ steps when $T$ has a right child, and $0=(k-l-2)+1$ steps when it has none. Hence the mean number of steps is the mean of $k-l-2$ plus the probability that $T$ has no right child.

The mean of $l$ is $I/N$, where $I$ is the internal path length. Each external node except the leftmost one follows exactly one internal node, so the mean of $k$ is $(E-d)/N$, where $E$ is the external path length and $d$ the level of the leftmost external node. Since $E=I+2N$, the mean of $k-l-2$ is $(2N-d)/N-2=-d/N$. The leftmost external node lies below the keys that were smaller than all earlier keys when they arrived, so $d$ counts the left-to-right minima in the order of insertion. Its mean is $H_N$ by Section 1.2.10. So the mean of $k-l-2$, over random trees, is $-H_N/N$.

A random tree has $N+1$ null links. The mirror order, which replaces each key $x$ by $N+1-x$, is again uniform and exchanges left with right, so the mean number of null right links is $(N+1)/2$. So $T$ has no right child with the probability $(N+1)/(2N)$. The sum is $-H_N/N+\frac12+\frac1{2N}$, the stated value. $\square$

### The exercises

The 49 exercises of Section 6.2.2 are in the table, and the Solution column names the solutions in X3. Exercises 6.2.2-13 to 6.2.2-16 are about deletion and are the best test of this part: Exercise 6.2.2-13 asks whether deleting the root of a random tree leaves a random tree, and Exercise 6.2.2-16 whether deletion commutes. Exercise 6.2.2-11 shows that the walk to the successor can be long, and Exercise 6.2.2-48 is the open end of Hibbard's theorem. Exercises 6.2.2-18 to 6.2.2-33 belong to the optimum trees of the next three files.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.2.2-1 | 15 |  | X3, Exercise 6.2.2-1 |
| 6.2.2-2 | 20 |  | X3, Exercise 6.2.2-2 |
| 6.2.2-3 | 20 | ▶ | X3, Exercise 6.2.2-3 |
| 6.2.2-4 | 24 | M | X3, Exercise 6.2.2-4 |
| 6.2.2-5 | 25 | ▶ M | X3, Exercise 6.2.2-5 |
| 6.2.2-6 | 26 | M | X3, Exercise 6.2.2-6 |
| 6.2.2-7 | 25 | M | X3, Exercise 6.2.2-7 |
| 6.2.2-8 | 38 | M | X3, Exercise 6.2.2-8 |
| 6.2.2-9 | 41 |  | X3, Exercise 6.2.2-9 |
| 6.2.2-10 | 22 | ▶ | X3, Exercise 6.2.2-10 |
| 6.2.2-11 | 20 |  | X3, Exercise 6.2.2-11 |
| 6.2.2-12 | 22 | M | X3, Exercise 6.2.2-12 |
| 6.2.2-13 | 23 | ▶ M | X3, Exercise 6.2.2-13 |
| 6.2.2-14 | 22 | ▶ | X3, Exercise 6.2.2-14 |
| 6.2.2-15 | 23 |  | X3, Exercise 6.2.2-15 |
| 6.2.2-16 | 25 | ▶ | X3, Exercise 6.2.2-16 |
| 6.2.2-17 | 25 |  | X3, Exercise 6.2.2-17 |
| 6.2.2-18 | 21 | M | X3, Exercise 6.2.2-18 |
| 6.2.2-19 | 23 | M | X3, Exercise 6.2.2-19 |
| 6.2.2-20 | 20 | M | X3, Exercise 6.2.2-20 |
| 6.2.2-21 | 20 | M | X3, Exercise 6.2.2-21 |
| 6.2.2-22 | 20 | M | X3, Exercise 6.2.2-22 |
| 6.2.2-23 | 23 | ▶ M | X3, Exercise 6.2.2-23 |
| 6.2.2-24 | 25 | M | X3, Exercise 6.2.2-24 |
| 6.2.2-25 | 20 | M | X3, Exercise 6.2.2-25 |
| 6.2.2-26 | 22 | M | X3, Exercise 6.2.2-26 |
| 6.2.2-27 | 33 | M | X3, Exercise 6.2.2-27 |
| 6.2.2-28 | 24 |  | X3, Exercise 6.2.2-28 |
| 6.2.2-29 | 40 |  | X3, Exercise 6.2.2-29 |
| 6.2.2-30 | 34 | M | X3, Exercise 6.2.2-30 |
| 6.2.2-31 | 35 | M | X3, Exercise 6.2.2-31 |
| 6.2.2-32 | 25 | ▶ M | X3, Exercise 6.2.2-32 |
| 6.2.2-33 | 41 | M | X3, Exercise 6.2.2-33 |
| 6.2.2-34 | 21 | HM | X3, Exercise 6.2.2-34 |
| 6.2.2-35 | 22 | HM | X3, Exercise 6.2.2-35 |
| 6.2.2-36 | 25 | ▶ HM | X3, Exercise 6.2.2-36 |
| 6.2.2-37 | 26 | HM | X3, Exercise 6.2.2-37 |
| 6.2.2-38 | 20 | M | X3, Exercise 6.2.2-38 |
| 6.2.2-39 | 25 | ▶ M | X3, Exercise 6.2.2-39 |
| 6.2.2-40 | 26 | M | X3, Exercise 6.2.2-40 |
| 6.2.2-41 | 21 |  | X3, Exercise 6.2.2-41 |
| 6.2.2-42 | 23 |  | X3, Exercise 6.2.2-42 |
| 6.2.2-43 | 20 |  | X3, Exercise 6.2.2-43 |
| 6.2.2-44 | 25 | ▶ | X3, Exercise 6.2.2-44 |
| 6.2.2-45 | 30 | ▶ | X3, Exercise 6.2.2-45 |
| 6.2.2-46 | 30 | M | X3, Exercise 6.2.2-46 |
| 6.2.2-47 | 40 | M | X3, Exercise 6.2.2-47 |
| 6.2.2-48 | 47 | M | X3, Exercise 6.2.2-48 |
| 6.2.2-49 | 42 | HM | X3, Exercise 6.2.2-49 |

### Lean

The Lean file has Algorithm D as a function on trees, with a second function that first finds the key, and a variant with the step that picks the shorter side. It proves that deletion keeps the search-tree property, that it removes exactly the key asked for, and that the variant never makes the internal path length larger. The model is a functional tree, so the cost of the walk and the link changes of the algorithm are not part of it. Hibbard's theorem and the lemma on cutting out the smallest key are not stated. Exercises 6.2.2-14 and 15 are stated and proved, and Exercise 16, that deletion is commutative, is only stated.

### Notes and history

The theorem is due to T. N. Hibbard, 1962. Its proof here follows the root of the tree, so it needs no list of the permutations that give a tree. The deletion treats the left and the right sides in different ways, and a long run of insertions and deletions can still change the shape of the trees. Gary Knott observed in 1972 that one random insertion after a deletion already makes the shapes nonrandom. J. L. Eppinger (1983) found by experiment that the path length first drops a little and then grows to a steady state that is worse than that of a random tree when $N$ exceeds about $150$. He also found that a deletion that alternates between the algorithm and its mirror image gives a much better steady state. J. Culberson and J. I. Munro (1989, 1990) studied the steady state further. These results come from experiments, and Exercise 6.2.2-48 asks for a rigorous analysis of the steady state.
