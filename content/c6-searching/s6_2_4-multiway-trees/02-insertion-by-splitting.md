---
title: Insertion by splitting
follows: "6.2.4"
nodes: ["6.2.4-lem-split", "6.2.4-thm-insert-correct", "6.2.4-alg-insert", "6.2.4-lem-split-count", "6.2.4-ex-insert-run", "6.2.4-(7)"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Insertion by splitting

### Overview

A new key goes into a bottom node, in the place where the failing search for it ended. If the node has room, the insertion is done. If the node is full, it is cut in two halves and the middle key goes up to the parent, which may be full in its turn. If the root is full, the tree gets a new root and one more level. This part proves that the rules of the B-tree hold again after the insertion, gives the algorithm with a run on eighteen keys, and counts the splits.

### The ideas

**The tree grows at the root.** A bottom node can grow until it holds $m$ keys. Then the node splits into two nodes at the same level, so the leaves stay on one level. Only the split of the root adds a level, and it adds the level at the top for all leaves together.

**The halves are large enough.** A node with $m$ keys is cut at the key $K_c$, with $c=\lceil m/2\rceil$. The left half keeps $c-1$ keys and the right half gets $m-c$ keys. Each half has at least $c$ children, as the rule of the B-tree needs. This is the reason for the bound $c=\lceil m/2\rceil$ and not a smaller number.

**The path is remembered.** The descent pushes each node on a stack, with the index of the child that it followed. The splits go back up the stack. The algorithm needs no pointer from a child to its parent.

**Few splits.** Each split makes one node. A tree with $p$ nodes was made by $p-l$ splits, and a tree with $N$ keys has at most about $N/(c-1)$ nodes. So most insertions do not split.

### Definitions, results and proofs

**Lemma C6.6.2.4.5 (the split of a full node).** Let $x$ be a node with $m$ keys $K_1<\cdots<K_m$ (and, if $x$ is a branch node, with the $m+1$ children $P_0,\ldots,P_m$). Let $c=\lceil m/2\rceil$. Let $x'$ hold the keys $K_1,\ldots,K_{c-1}$ (and the children $P_0,\ldots,P_{c-1}$), and let $y$ hold the keys $K_{c+1},\ldots,K_m$ (and the children $P_c,\ldots,P_m$). Then $x'$ and $y$ are nodes that the rules of a non-root node allow, and the sequence $x',K_c,y$ has the same keys and subtrees as $x$ in the same symmetric order.

Node: 6.2.4-lem-split · Lean: not yet stated

*Explanation.* The node $x$ is one too large, because the rule allows only $m-1$ keys. The lemma shows that the cut is possible without breaking the lower bound on the size of the two parts. The key $K_c$ is a separator for the two halves, so it goes to the parent.

*Example.* Take $m=5$, $c=3$ and the node with the keys $17,29,44,62,83$. The halves are $[17\ 29]$ and $[62\ 83]$, and the key $44$ goes up. Each half has $2=c-1$ keys, which is the least that the rule allows.

*Example.* Take $m=6$, $c=3$ and the node with the keys $1,2,3,4,5,6$. The left half is $[1\ 2]$ with $2$ keys. The right half is $[4\ 5\ 6]$ with $3$ keys. The key $3$ goes up. The halves are not equal, because $m-1=5$ is odd.

*Proof.* The left half has $c-1$ keys and $c$ children. The right half has $m-c$ keys and $m-c+1$ children. The rules need $c\le c$, which is clear, and $m-c+1\ge c$, that is $m+1\ge2c$. This holds because $c=\lceil m/2\rceil\le(m+1)/2$. Both halves have at most $m-1$ keys, since $c-1\le m-1$ and $m-c\le m-1$. The keys of $x'$ are smaller than $K_c$ and the keys of $y$ are larger, so the symmetric order does not change. $\square$

**Theorem C6.6.2.4.6 (the insertion keeps the rules).** Let $T$ be a B-tree of order $m$ and let $K$ be a key that is not in $T$. The algorithm of this part gives a B-tree of order $m$ that has the keys of $T$ and $K$.

Node: 6.2.4-thm-insert-correct · Lean: not yet stated

*Proof plan.* The algorithm puts $K$ in a bottom node, which may have $m$ keys now. A loop repairs the tree from the bottom to the root. The invariant says that the whole tree obeys the rules, except that one node, the current node, may have $m$ keys. A split removes this fault and may move it to the parent.

*Explanation.* The proof shows that the insertion needs no search to the left or right: all the work is on the path of the descent.

*Example.* Insert $62$ in the node $[17\ 29\ 44\ 83]$ of order $5$ (the root, a bottom node). The node gets $5$ keys and splits into $[17\ 29]$, the key $44$ and $[62\ 83]$. The stack is empty, so the new root $[44]$ is made. Every leaf is now at level $2$.

*Example.* In the order $3$ tree $[2\ 4]/[1][3][5\ 6]$ insert $7$. The node $[5\ 6]$ becomes $[5\ 6\ 7]$, which has $3$ keys. It splits at $c=2$ into $[5]$, the key $6$ and $[7]$. The parent becomes $[2\ 4\ 6]$, which has $3$ keys, so it splits into $[2]$, the key $4$ and $[6]$. This is the root, so the new root is $[4]$. The result is $[4]/[2][6]/[1][3][5][7]$.

*Proof.* Phase one finds the bottom node $x$ where the failing search ends, and puts $K$ in the right place of $x$. If $x$ has now at most $m-1$ keys, the rules hold: the node is a valid node, the order of the keys is right because $K$ went to the place found by the search, and no leaf has moved.

Otherwise, the invariant of the loop is this. Let $x$ be the current node. The tree obeys all the rules of the B-tree, except that $x$ may have $m$ keys (and $m+1$ children if it is a branch node), and the symmetric order holds. At the start, $x$ is the bottom node, and the invariant holds by the paragraph above.

If $x$ has at most $m-1$ keys, the invariant says that the tree is a B-tree. If $x$ has $m$ keys, the lemma replaces $x$ by $x'$, $K_c$ and $y$, both halves valid. Two cases.

(a) $x$ is not the root. The parent $z$ had at most $m-1$ keys before, and it now gets one key $K_c$ and one child $y$ at the place right of $x'$. So $z$ has at most $m$ keys and at most $m+1$ children. All other nodes obey the rules. The symmetric order holds by the lemma. The invariant holds with $z$ as the current node. The level of $z$ is one less than the level of $x$.

(b) $x$ is the root. The new root has the one key $K_c$ and the two children $x'$ and $y$. The root may have $2$ children, so the rule holds, and the other nodes obey the rules. All leaves are one level lower than before, relative to the new root, so they are on one level. The tree is a B-tree and the loop stops.

The level of the current node decreases by one in each pass, so the loop stops. Then the invariant gives a B-tree. It has the keys of $T$ and $K$, since a split moves a key from one node to another and the keys of the old tree are kept. $\square$

**Lemma C6.6.2.4.7 (the splits and the size of the tree).** Start from the empty tree and insert $N$ keys one by one with the algorithm of this part. Let the final tree have $p$ branch nodes and height $l$. The total number of splits is exactly $p-l$.

Node: 6.2.4-lem-split-count · Lean: not yet stated

*Explanation.* This is the count of the book that is read from the number of nodes: the tree is built by $p-l$ splits. A split makes the tree larger by one node, with a correction for the splits of the root.

*Example.* The run below makes a tree with $9$ nodes and the height $3$ by $6$ splits, and $9-3=6$. The ascending run of order $3$ below makes $8$ nodes and the height $3$ with $5$ splits.

*Proof.* Start with one node, $p=1$, and $l=1$, so $p-l=0$. A split of a node that is not the root makes one new node: $p$ grows by $1$, $l$ is unchanged. A split of the root makes two new nodes, the right half and the new root: $p$ grows by $2$, and $l$ grows by $1$. In both cases $p-l$ grows by exactly $1$. Insertions without a split change nothing. So $p-l$ counts the splits. $\square$

**Corollary C6.6.2.4.8 (the mean number of splits).** Let $c=\lceil m/2\rceil\ge2$. A B-tree of order $m$ with $N\ge1$ keys has $p\le1+\frac{N-1}{c-1}$ branch nodes. So building a tree of $N$ keys by $N$ insertions makes less than $\frac{1}{c-1}$ splits per insertion, in the mean over the $N$ insertions, in every order of the keys.

Node: 6.2.4-(7) · Lean: not yet stated

*Proof.* The root has at least one key and each of the other $p-1$ branch nodes has at least $c-1$ keys, so $N\ge1+(c-1)(p-1)$. This gives the bound on $p$. The number of splits is $p-l\le p-1\le\frac{N-1}{c-1}$, and the division by $N$ gives a number less than $\frac1{c-1}$. $\square$

### Algorithms and programs

**Algorithm C6.6.2.4.9 (insertion in a B-tree).** Input: a B-tree of order $m$ with the root `root` and a key $K$. Output: the root of the B-tree that has the keys of the tree and $K$. A node has the fields of the search: `nkeys`, `key[1..]`, `child[0..]` and `bottom`.

Node: 6.2.4-alg-insert · Lean: not yet stated

*The idea.* Descend as in the search and push each node on a stack. Insert $K$ in the bottom node. While the current node has $m$ keys, cut it in two, send the key $K_c$ to the parent, and go up. A full root gives a new root.

*The steps.*

```text
function btree_insert(K, root, m):
    c <- ceil(m / 2)
    stack <- empty
    x <- root
    loop:                                        // phase one: descend
        i <- the number of keys of x smaller than K
        if i < nkeys[x] and key[x][i+1] = K:
            return root                          // already present
        push (x, i) on stack
        if bottom[x]: break
        x <- child[x][i]
    (x, i) <- pop stack
    insert K in key[x] after position i          // nkeys[x] grows by 1
    while nkeys[x] = m:                          // phase two: split
        mid <- key[x][c]
        y <- new node with bottom[y] <- bottom[x]
        y gets the keys key[x][c+1..m] and the children child[x][c..m]   // m-c keys
        nkeys[x] <- c - 1                        // x keeps key[x][1..c-1], child[x][0..c-1]
        if stack is empty:
            r <- new node, bottom[r] <- false
            key[r][1] <- mid; child[r][0] <- x; child[r][1] <- y; nkeys[r] <- 1
            return r
        (z, t) <- pop stack
        insert mid in key[z] after position t, and y in child[z] after position t
        x <- z
    return root
```

*Invariant.* At the head of the loop of phase two, the tree obeys the rules of the B-tree except that $x$ may have $m$ keys, and the stack holds the ancestors of $x$ with the index of the child on the path. The proof is the proof of the theorem above.

*Termination.* Phase one runs at most $l$ times. Phase two goes up one level in each pass.

*A worked run.* Order $m=5$, so $c=3$, insert in this order the $18$ keys $44,17,83,29,62,51,9,71,38,95,12,21,26,33,56,77,88,90$ into the empty tree. The tree is shown by levels, with `/` between levels. The column reads is the number of nodes read on the way down. The column splits is the number of splits of the insertion.

| step | key | reads | splits | tree after the key |
|---|---|---|---|---|
| 1 | $44$ | 1 | 0 | `[44]` |
| 2 | $17$ | 1 | 0 | `[17 44]` |
| 3 | $83$ | 1 | 0 | `[17 44 83]` |
| 4 | $29$ | 1 | 0 | `[17 29 44 83]` |
| 5 | $62$ | 1 | 1 | `[44] / [17 29] [62 83]` |
| 6 | $51$ | 2 | 0 | `[44] / [17 29] [51 62 83]` |
| 7 | $9$ | 2 | 0 | `[44] / [9 17 29] [51 62 83]` |
| 8 | $71$ | 2 | 0 | `[44] / [9 17 29] [51 62 71 83]` |
| 9 | $38$ | 2 | 0 | `[44] / [9 17 29 38] [51 62 71 83]` |
| 10 | $95$ | 2 | 1 | `[44 71] / [9 17 29 38] [51 62] [83 95]` |
| 11 | $12$ | 2 | 1 | `[17 44 71] / [9 12] [29 38] [51 62] [83 95]` |
| 12 | $21$ | 2 | 0 | `[17 44 71] / [9 12] [21 29 38] [51 62] [83 95]` |
| 13 | $26$ | 2 | 0 | `[17 44 71] / [9 12] [21 26 29 38] [51 62] [83 95]` |
| 14 | $33$ | 2 | 1 | `[17 29 44 71] / [9 12] [21 26] [33 38] [51 62] [83 95]` |
| 15 | $56$ | 2 | 0 | `[17 29 44 71] / [9 12] [21 26] [33 38] [51 56 62] [83 95]` |
| 16 | $77$ | 2 | 0 | `[17 29 44 71] / [9 12] [21 26] [33 38] [51 56 62] [77 83 95]` |
| 17 | $88$ | 2 | 0 | `[17 29 44 71] / [9 12] [21 26] [33 38] [51 56 62] [77 83 88 95]` |
| 18 | $90$ | 2 | 2 | `[44] / [17 29] [71 88] / [9 12] [21 26] [33 38] [51 56 62] [77 83] [90 95]` |

Step $5$ is the first split: the root holds $17,29,44,62,83$, the key $44$ goes up, and the tree gets a new root. Step $18$ is the cascade. The node $[77\ 83\ 88\ 90\ 95]$ has $5$ keys. It splits, and the key $88$ goes up. The parent is the root $[17\ 29\ 44\ 71\ 88]$, which now has $5$ keys. It splits, the key $44$ goes up, and the new root $[44]$ makes the height $3$. The run makes $1+1+1+1+2=6$ splits. The final tree has $p=1+2+6=9$ nodes and the height $3$, and $p-l=6$, as the lemma says. The bound $p\le1+\frac{17}{2}$ holds. The steps $1$ to $5$ read $1$ node each and the steps $6$ to $18$ read $2$ nodes each, so the $18$ insertions read $5+26=31$ nodes.

*A second run.* Order $m=3$, so $c=2$, the keys $1,2,\ldots,10$ in ascending order.

| key | splits | tree after the key |
|---|---|---|
| $1$ | 0 | `[1]` |
| $2$ | 0 | `[1 2]` |
| $3$ | 1 | `[2] / [1] [3]` |
| $4$ | 0 | `[2] / [1] [3 4]` |
| $5$ | 1 | `[2 4] / [1] [3] [5]` |
| $6$ | 0 | `[2 4] / [1] [3] [5 6]` |
| $7$ | 2 | `[4] / [2] [6] / [1] [3] [5] [7]` |
| $8$ | 0 | `[4] / [2] [6] / [1] [3] [5] [7 8]` |
| $9$ | 1 | `[4] / [2] [6 8] / [1] [3] [5] [7] [9]` |
| $10$ | 0 | `[4] / [2] [6 8] / [1] [3] [5] [7] [9 10]` |

The final tree has $8$ nodes and the height $3$, and $5$ splits were made. A tree of order $3$ is the two-three tree of 6.2.3: the splits are the splits of the two-three tree.

*Cost.* An insertion reads at most $l$ nodes. It writes at most $2s+1$ nodes if it makes $s$ splits: each split writes the left half and the new right half, and the last parent, or the new root, is written once more. Since $s\le l$, the number of writes is at most $2l+1$. For most insertions $s=0$ and one node is written. The mean number of splits is less than $1/(c-1)$ per insertion by the corollary: for $m=199$ it is less than $1/99$. The next file has exact means for random orders.

### The exercises

The table of the $10$ exercises of Section 6.2.4 is in the fourth file. Exercises 6.2.4-1 and 6.2.4-3 use the insertion of this part.

### Lean

The insertion and its correctness are not stated in Lean yet.

### Notes and history

The algorithm splits a node at the key $K_c$ and lets the tree grow at the top, as the book does. Exercise 6.2.4-3 asks for the first key that makes the tree four levels high, for three variants of the insertion.
