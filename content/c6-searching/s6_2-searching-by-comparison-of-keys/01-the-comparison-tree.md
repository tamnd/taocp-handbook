---
title: The comparison tree
follows: "6.2"
nodes: ["6.2-def-comparison-search", "6.2.1-(1)", "6.2-thm-path-length", "6.2.1-(2)", "6.2-thm-lower-bound", "6.2-ex-tree"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The comparison tree

### Overview

A search in an ordered table compares the argument with one key at a time. This part turns every such method into a picture, a binary tree. The tree makes three facts easy to see and to prove. The cost of a search is a path length. The mean cost of a success and the mean cost of a failure follow from each other by Hibbard's relation. No method can beat $\lceil\lg(N+1)\rceil$ comparisons in the worst case. The sections 6.2.1 to 6.2.4 use the tree for each method they study.

### The ideas

**Three outcomes.** After the test of $K$ against $K_i$ the search knows one of three things: $K<K_i$, $K=K_i$ or $K>K_i$. The first and the last outcome cut the table, and the middle one ends the search.

**The tree.** Draw one round node for each key and one square node for each gap between keys. The root is the first key compared. The left child is the next key compared after a "less" outcome, and the right child after a "greater" outcome. A path from the root to a node is the list of the comparisons made.

**Two path lengths.** The internal path length is the sum of the depths of the round nodes, and it gives the cost of the successful searches. The external path length is the sum of the depths of the square nodes, and it gives the cost of the failures.

**One relation.** The two lengths differ by exactly $2N$. So the mean cost of a success and the mean cost of a failure fix each other.

**A bound by counting.** A binary tree of height $h$ has at most $2^h$ square nodes at depth $h$ or less. A table with $N$ keys has $N+1$ gaps. So $2^h\ge N+1$.

### Definitions, results and proofs

**Definition C6.6.2.1 (a search by comparisons).** Let $K_1<K_2<\cdots<K_N$ be the keys of a table, and let $K_0=-\infty$ and $K_{N+1}=+\infty$. A search by comparisons is a binary tree with $N$ internal nodes. The internal nodes carry the labels $1,\ldots,N$, and the external nodes carry the labels $0,\ldots,N$. Both kinds are numbered in symmetric order. Read from left to right, the nodes are the external node $0$, the internal node $1$, the external node $1$, the internal node $2$, the external node $2$, and so on up to the internal node $N$ and the external node $N$. For an argument $K$ the search starts at the root. At the internal node $i$ it compares $K$ with $K_i$. If $K<K_i$ it goes to the left child, if $K>K_i$ to the right child, and if $K=K_i$ it stops with success. At the external node $j$ it stops with failure.

Node: 6.2-def-comparison-search · Lean: not yet stated

*Explanation.* The tree is the whole behaviour of the method on all arguments. A method that never repeats a comparison with the same outcome known is a tree of this kind.

*Example.* For $N=3$ and the keys $10,20,30$, the tree with the root $2$, the left child $1$ and the right child $3$ is a search. The argument $25$ goes right at the root ($25>20$), then left at the node $3$ ($25<30$) and ends at the external node $2$: the gap between $K_2=20$ and $K_3=30$. It made $2$ comparisons. The argument $20$ stops at the root after $1$ comparison.

*Example.* For $N=3$ the tree with the root $1$, the right child $2$ and the right child $3$ of that node is the sequential search of Section 6.1. The argument $5$ ends after one comparison at the external node $0$, and the argument $35$ after three comparisons at the external node $3$.

**Lemma C6.6.2.2 (the symmetric order gives a correct search).** For every binary tree with $N$ internal nodes, numbered in symmetric order as above, the search ends at the external node $j$ if and only if $K_j<K<K_{j+1}$, and it ends at the internal node $i$ if and only if $K=K_i$.

Node: 6.2.1-(1) · Lean: not yet stated

*Explanation.* This lemma says that every binary tree is a valid method, and that every method with no repeated comparison is a tree. The proof shows the invariant of the walk.

*Example.* In the tree with the root $2$ and the children $1$ and $3$, the symmetric order reads $0,\boxed1,1,\boxed2,2,\boxed3,3$. The argument $15$ with the keys $10,20,30$ goes left at the root and right at the node $1$, and it ends at the external node $1$, the gap $10<15<20$. In the tree of the sequential search, the argument $25$ goes right at the nodes $1$ and $2$, left at the node $3$, and ends at the external node $2$, the same gap $20<25<30$.

*Proof.* Claim for every subtree $S$ of the tree. Let the symmetric order give $S$ the internal labels $a+1,\ldots,b$ and the external labels $a,\ldots,b$. If a search argument reaches the root of $S$, then $K_a<K<K_{b+1}$ and $K\ne K_i$ for $i\le a$ or $i>b$. For the whole tree, $a=0$ and $b=N$, and the claim is true because $K_0=-\infty$ and $K_{N+1}=\infty$. Now let $S$ have the root $i$. In the symmetric order the left subtree of $S$ has the internal labels $a+1,\ldots,i-1$ and the external labels $a,\ldots,i-1$, and the right subtree has the internal labels $i+1,\ldots,b$ and the external labels $i,\ldots,b$. If $K<K_i$, the search goes left, and $K_a<K<K_i$ holds, which is the claim for the left subtree with the new upper end $b'=i-1$, since $K_{b'+1}=K_i$. If $K>K_i$ it goes right and $K_i<K<K_{b+1}$ holds. If $K=K_i$ the search stops at $i$. An external subtree has $a=b$ and it is the external node $a$, and the claim says $K_a<K<K_{a+1}$. This proves the two "only if" parts. For the "if" parts, note that every search stops, because each comparison moves one level down a finite tree. The conditions $K=K_i$ for $1\le i\le N$ and $K_j<K<K_{j+1}$ for $0\le j\le N$ exclude each other and cover every $K$. So if $K_j<K<K_{j+1}$, the search cannot end at another node, and it ends at the external node $j$. The same holds for $K=K_i$. $\blacksquare$

**Theorem C6.6.2.3 (the two path lengths).** Let a binary tree have $N$ internal nodes and let $I$ and $E$ be the sum of the depths of its internal nodes and of its external nodes. The root has depth $0$. Then $E=I+2N$.

Node: 6.2-thm-path-length · Lean: not yet stated

*Explanation.* The theorem is the fact of 2.3.4.5 for trees, and the proof here is complete. It uses only the way a tree is built from two subtrees.

*Example.* The tree with the root $2$ and the two children $1$ and $3$ has the internal depths $0,1,1$, so $I=2$, and the four external nodes have the depth $2$, so $E=8=2+2\cdot3$. The tree of the sequential search with $N=3$ has $I=0+1+2=3$ and the external depths $1,2,3,3$, so $E=9=3+6$.

*Proof.* Induction on $N$. For $N=0$ the tree is one external node of depth $0$, and $E=0=I+0$. Let $N\ge1$ and let the root have the subtrees $L$ and $R$ with $N_L$ and $N_R$ internal nodes, $N_L+N_R=N-1$. Every node of $L$ is one level deeper in the whole tree than in $L$. So $I=I_L+N_L+I_R+N_R$, since the root has depth $0$ and each of the $N-1$ other internal nodes gains one level. In the same way $E=E_L+(N_L+1)+E_R+(N_R+1)$, because a tree with $N_L$ internal nodes has $N_L+1$ external nodes. By the induction hypothesis $E_L=I_L+2N_L$ and $E_R=I_R+2N_R$. So $E=I_L+I_R+2N_L+2N_R+N_L+N_R+2=I+2N_L+2N_R+2=I+2(N-1)+2=I+2N$. $\blacksquare$

**Theorem C6.6.2.4 (Hibbard's relation).** Let $C_N$ be the mean number of comparisons of a successful search when each of the $N$ keys is equally likely, and let $C'_N$ be the mean number of comparisons of a failed search when each of the $N+1$ gaps is equally likely. For every search by comparisons,
$$C_N=\Bigl(1+\frac1N\Bigr)C'_N-1.$$

Node: 6.2.1-(2) · Lean: not yet stated

*Explanation.* A method with a low mean in the successful case has a low mean in the failed case, and the reverse. So it is enough to optimise one of them.

*Example.* The sequential search with $N=3$ has $I=3$ and $E=9$. So $C_3=1+3/3=2$ and $C'_3=9/4$. The relation gives $(1+\frac13)\cdot\frac94-1=3-1=2$. The tree with the root $2$ has $C_3=1+2/3=\frac53$ and $C'_3=8/4=2$, and $(1+\frac13)\cdot2-1=\frac53$.

*Proof.* The successful search for the key at the internal node of depth $d$ makes $d+1$ comparisons. So $C_N=\frac1N\sum(d+1)=1+I/N$. The failed search that ends at an external node of depth $d$ makes $d$ comparisons. So $C'_N=E/(N+1)$. By the theorem of the path lengths $E=I+2N$, so $I=(N+1)C'_N-2N$ and $C_N=1+\frac{(N+1)C'_N-2N}{N}=\bigl(1+\frac1N\bigr)C'_N-1$. $\blacksquare$

**Theorem C6.6.2.5 (the worst case).** Every search by comparisons in a table of $N\ge0$ keys makes at least $\lceil\lg(N+1)\rceil$ comparisons for some argument. Precisely, some failed search makes that many.

Node: 6.2-thm-lower-bound · Lean: not yet stated

*Explanation.* The bound says that the number of outcomes limits the speed. Each comparison splits the possible gaps into two groups.

*Example.* For $N=3$ the bound is $\lceil\lg4\rceil=2$, and the tree with the root $2$ makes $2$ comparisons at most. For $N=4$ it is $\lceil\lg5\rceil=3$, so no method finds a gap among $5$ with $2$ comparisons.

*Proof.* Let $h$ be the largest depth of an external node. A binary tree of height $h$ has at most $2^d$ nodes at depth $d$, so at most $2^h$ external nodes at depth $h$ or less, and all its external nodes are at such depths. The tree has $N+1$ external nodes. So $N+1\le2^h$, which gives $h\ge\lg(N+1)$ and $h\ge\lceil\lg(N+1)\rceil$ because $h$ is an integer. The external node of depth $h$ is reached by some failed argument, which makes $h$ comparisons. To justify the bound $2^d$: the root level has $1$ node, and each node has at most two children. $\blacksquare$

*An example of a full tree.* A table of $N=6$ keys. The tree has the root $2$. Its left child is $1$. Its right child is $4$, with the left child $3$ and the right child $5$, and the node $5$ has the right child $6$. Reading the tree in symmetric order gives the labels $1,2,3,4,5,6$ for the internal nodes, as the definition asks.

Node: 6.2-ex-tree · Lean: not yet stated

*Explanation.* The internal depths (root at depth $1$ when counting comparisons) are $2:1$, $1:2$, $4:2$, $3:3$, $5:3$, $6:4$, a sum of $15$, so $C_6=15/6=5/2$. The seven external nodes have the depths $2,2,3,3,3,4,4$, a sum of $21$, so $C'_6=21/7=3$. The theorem of the path lengths holds: the internal path length with the root at depth $0$ is $15-6=9$ and $9+12=21$. Hibbard's relation holds: $(1+\frac16)\cdot3-1=\frac72-1=\frac52$. The lower bound for $N=6$ is $\lceil\lg7\rceil=3$, and this tree needs $4$ comparisons for the argument between $K_5$ and $K_6$ or above $K_6$, so it is not the best tree. The best tree for $6$ keys has the external path length $20$, which is shown in 6.2.1.

### Algorithms and programs

This chapter has no algorithm of its own. The search of the definition is the walk of the tree, and the algorithms of the following sections are special trees.

```text
function walk(tree, K):
    node <- root of tree
    while node is internal:
        i <- label of node
        if K = K[i]: return success at i
        if K < K[i]: node <- left child of node
        else: node <- right child of node
    return failure at the gap label of node
```

*Invariant.* At the top of each pass, $K_a<K<K_{b+1}$ for the numbers $a$ and $b$ of the lemma of the symmetric order. *Cost.* One comparison per pass, so the depth of the node where the walk stops (plus one for a success).

### The exercises

The exercises of Section 6.2 belong to the subsections. They are in the files of 6.2.1 and 6.2.2.

### Lean

Mathlib has `Nat.log` and `Nat.clog` for the logarithm that the bound uses, but the tree model, Hibbard's relation and the bound are not stated in Lean yet.

### Notes and history

The relation between the path lengths is the one of Section 2.3.4.5. Hibbard published the relation for the means of a successful and a failed search in 1962. The lower bound by counting external nodes is the method of the information theory of the decision trees, and it is the same counting that bounds the cost of sorting by comparisons in Chapter 5.
