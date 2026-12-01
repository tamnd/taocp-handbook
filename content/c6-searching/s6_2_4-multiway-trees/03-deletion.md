---
title: Deletion from a B-tree
follows: "6.2.4"
nodes: ["6.2.4-lem-underflow", "6.2.4-thm-delete-correct", "6.2.4-alg-delete", "6.2.4-ex-delete-run"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Deletion from a B-tree

### Overview

A key that leaves a node may leave it too small. The repair is the mirror of the split: a node with too few keys takes a key from a rich neighbour, or it joins its neighbour. A join takes a key from the parent, so the parent may become too small, and the repair goes up. This part gives the algorithm, proves that the rules of the B-tree hold again after a deletion, and runs it by hand on the tree of the previous file. Exercise 6.2.4-6 asks for this algorithm in the book. The deletion of a key from a node that is not a bottom node is first turned into the deletion of its successor.

### The ideas

**Keys leave only from bottom nodes.** If the key $K$ stands in a branch node that is not a bottom node, the next key in symmetric order is the smallest key of the subtree right of $K$. It stands in a bottom node. Copy it over $K$ and delete the copy from the bottom node. The tree still has its symmetric order, because the successor lies between the keys that were the neighbours of $K$.

**Underflow.** Let $c=\lceil m/2\rceil$. A node that is not the root needs at least $c-1$ keys. After the removal of one key, the node may have $c-2$. Look at a sibling next to it, which has the same parent.

**Transfer.** If the sibling has more than $c-1$ keys, move one key from the sibling to the parent, and the old separator from the parent down to the small node. The sizes of the three nodes stay within the bounds, and the repair stops.

**Merge.** If the sibling has exactly $c-1$ keys, put the small node, the separator and the sibling into one node. The parent loses the separator. This node has $2c-2$ keys, and it fits in a node because $2c-2\le m-1$.

**The root.** The root may have a single key. If a merge takes this key, the root has no key and one child. The child becomes the root, and the tree is one level lower.

### Definitions, results and proofs

**Lemma C6.6.2.4.10 (the sizes in an underflow).** Let $x$ be a node that is not the root, with $c-2$ keys and a sibling $y$ of the same parent $z$. Let $s$ be the key of $z$ between $x$ and $y$.

1. If $y$ has $q>c-1$ keys, then the transfer gives $x$ the key $s$ and moves the neighbour key of $y$ to $z$. Then $x$ has $c-1$ keys, $y$ has $q-1\ge c-1$ keys, and $z$ has the same number of keys as before.
2. If $y$ has $c-1$ keys, then $x$, $s$ and $y$ form one node of $2c-2$ keys, and $2c-2\le m-1$. The children of $x$ and $y$ together number $2c-1\ge c$.

Node: 6.2.4-lem-underflow · Lean: not yet stated

*Explanation.* The lemma says that a repair never makes a node too small or too large. In case 2 the merged node is valid, so the only damage is in $z$, which lost the key $s$ and the child $y$.

*Example.* Order $m=5$, $c=3$. The node $x=[62]$ has $1=c-2$ keys, and its right sibling is $y=[83\ 88\ 90\ 95]$ with $4$ keys. The separator in $z$ is $s=77$. The transfer gives $x=[62\ 77]$, $y=[88\ 90\ 95]$, and the key $83$ goes to $z$ in place of $77$.

*Example.* Same order. The node $x=[95]$ has $1$ key, and its left sibling is $y=[62\ 77]$ with $2=c-1$ keys. The separator is $s=83$. The merge gives $[62\ 77\ 83\ 95]$, which has $4=2c-2=m-1$ keys.

*Proof.* Case 1: the key counts are $c-2+1=c-1$ and $q-1\ge c-1$. The transfer changes the key $s$ of $z$ to another key, so $z$ has the same size. The symmetric order holds: the keys of $x$ are less than $s$, and $s$ is less than the keys of $y$ that stay; the new separator is the smallest key of $y$, so it is smaller than all the other keys of $y$ and larger than $s$. The same holds if $y$ is the left sibling, with the largest key of $y$.

Case 2: the number of keys of the merged node is $(c-2)+1+(c-1)=2c-2$. Since $c=\lceil m/2\rceil\le(m+1)/2$, $2c-2\le m-1$. If the nodes are branch nodes, the merged node has $(c-1)+c=2c-1$ children, which is $2c-2$ keys plus one. Also $2c-1\ge c$ since $c\ge1$. $\square$

**Theorem C6.6.2.4.11 (the deletion keeps the rules).** Let $T$ be a B-tree of order $m$ and let $K$ be a key of $T$. The algorithm of this part gives a B-tree of order $m$ with the keys of $T$ except $K$.

Node: 6.2.4-thm-delete-correct · Lean: not yet stated

*Proof plan.* The first phase removes the key from a bottom node. The second phase is a loop that goes up from this node. The invariant says that all nodes obey the rules, except the current node $x$, which has $c-2$ keys. The lemma shows that a transfer ends the loop with a valid tree and a merge moves the fault to the parent.

*Explanation.* The proof is the proof of the insertion turned upside down: the insertion repairs a node that is too large by a split, and the deletion repairs a node that is too small by a merge.

*Example.* In the tree of order $5$ with the root $[44]$, delete a key whose bottom node has $3$ keys: no repair is needed. In the second example of the lemma, the merge makes the parent lose a key, and the parent may be too small in its turn, as the run below shows.

*Proof.* Phase one. If $K$ is in a bottom node $x$, remove it. If $K$ is the key $t$ of a node $x$ that is not a bottom node, let $w$ be the bottom node reached from the child $P_t$ of $x$ by following the first child at every level. The first key of $w$ is the successor of $K$ in symmetric order, because all keys of the subtree of $P_t$ are larger than $K$, and the first key of $w$ is the least of them. Copy this key to the place of $K$ in $x$. The symmetric order of $x$ is kept, since the successor is larger than $K_{t-1}$ and smaller than $K_{t+1}$. Remove the first key of $w$ and let $w$ be the current node. Now the tree obeys the rules of the B-tree, except that the bottom node may have $c-2$ keys, and in the case where the root is a bottom node, the root may have no key, which the rules allow for the empty tree.

Phase two. The invariant: all nodes obey the rules, except the current node $x$, which may have $c-2$ keys, and has one more child than keys. If $x$ has at least $c-1$ keys or is the root, stop. Otherwise the lemma applies.

Case transfer: the lemma shows that all nodes are valid, so the tree is valid and the loop stops.

Case merge: the merged node is valid by the lemma, and the parent $z$ lost one key and one child. The parent has at least $c-2$ keys, because before it had at least $c-1$ if it is not the root. If $z$ is not the root, it is the new current node with the same invariant, one level higher. If $z$ is the root, it keeps at least $0$ keys. The root with $0$ keys has one child, the merged node. The last step of the algorithm makes this child the root. The tree has the same leaves, and every leaf is one level closer to the root, so all leaves are on one level.

The level of $x$ decreases by one in every pass, so the loop stops. The keys of the result are the keys of $T$ without $K$, since the transfers and the merges move keys without removing any. $\square$

### Algorithms and programs

**Algorithm C6.6.2.4.12 (deletion from a B-tree).** Input: a B-tree of order $m$ with the root `root`, and a key $K$. Output: the root of the B-tree without $K$. If $K$ is not in the tree, the tree is unchanged. The node fields are those of the search.

Node: 6.2.4-alg-delete · Lean: not yet stated

*The idea.* Find $K$ with a stack of the path. If $K$ is not in a bottom node, replace it by its successor, which is the first key of the leftmost bottom node under the right subtree. Remove the key from the bottom node. Then repair the path from the bottom to the top by transfers and merges.

*The steps.*

```text
function btree_delete(K, root, m):
    c <- ceil(m / 2)
    stack <- empty
    x <- root
    loop:                                          // find K
        i <- the number of keys of x smaller than K
        if i < nkeys[x] and key[x][i+1] = K: break
        if bottom[x]: return root                  // K is absent
        push (x, i) on stack
        x <- child[x][i]
    t <- i + 1                                     // K is key[x][t]
    if not bottom[x]:
        push (x, t) on stack
        w <- child[x][t]
        while not bottom[w]:
            push (w, 0) on stack
            w <- child[w][0]
        key[x][t] <- key[w][1]                     // the successor
        remove key[w][1] from w
        x <- w
    else:
        remove key[x][t] from x
    while stack is not empty and nkeys[x] < c - 1: // repair
        (z, t) <- pop stack                        // x = child[z][t]
        if t < nkeys[z]:                           // a right sibling exists
            y <- child[z][t+1]
            if nkeys[y] > c - 1:                   // transfer from the right
                append key[z][t+1] to the keys of x
                if not bottom[x]: append child[y][0] to the children of x
                key[z][t+1] <- key[y][1]
                remove key[y][1] and (if not bottom[y]) child[y][0] from y
                return root
            append key[z][t+1] and the keys of y to x    // merge with the right sibling
            append the children of y to the children of x
            remove key[z][t+1] and child[z][t+1] from z; free y
        else:                                      // x is the last child: use the left sibling
            y <- child[z][t-1]
            if nkeys[y] > c - 1:                   // transfer from the left
                put key[z][t] in front of the keys of x
                if not bottom[x]: put the last child of y in front of the children of x
                key[z][t] <- the last key of y
                remove the last key and (if not bottom[y]) the last child of y
                return root
            append key[z][t] and the keys of x to y      // merge with the left sibling
            append the children of x to the children of y
            remove key[z][t] and child[z][t] from z; free x
        x <- z                                     // the parent is the next current node
    if nkeys[root] = 0 and not bottom[root]:
        root <- child[root][0]
    return root
```

After a merge the parent $z$ becomes the current node, and the loop tests its size.

*Invariant.* At the head of the repair loop, all nodes obey the rules except $x$, which has $c-2$ keys, and the stack holds the ancestors of $x$ with the index of the child on the path. At the first pass $x$ is the bottom node that lost a key.

*Termination.* Each pass pops the stack. The proof of correctness is in the theorem above.

*A worked run.* Order $m=5$, so $c=3$ and a node needs at least $2$ keys. The start is the tree of $18$ keys of the previous file, with $9$ nodes and the height $3$: `[44] / [17 29] [71 88] / [9 12] [21 26] [33 38] [51 56 62] [77 83] [90 95]`. The deletions are made one after the other.

| step | key | what happens | tree after the deletion |
|---|---|---|---|
| 1 | $56$ | bottom node $[51\ 56\ 62]$ keeps $2$ keys, no repair | `[44] / [17 29] [71 88] / [9 12] [21 26] [33 38] [51 62] [77 83] [90 95]` |
| 2 | $12$ | node $[9]$ has $1$ key, its right sibling $[21\ 26]$ has $2$: merge into $[9\ 17\ 21\ 26]$. Then $[29]$ has $1$ key, its right sibling $[71\ 88]$ has $2$: merge into $[29\ 44\ 71\ 88]$. The root loses its last key, so the child becomes the root and the height falls from $3$ to $2$ | `[29 44 71 88] / [9 17 21 26] [33 38] [51 62] [77 83] [90 95]` |
| 3 | $71$ | $71$ is in the root, so the successor $77$ replaces it and leaves $[77\ 83]$, now $[83]$ with $1$ key. Its right sibling $[90\ 95]$ has $2$: merge into $[83\ 88\ 90\ 95]$ with the separator $88$ | `[29 44 77] / [9 17 21 26] [33 38] [51 62] [83 88 90 95]` |
| 4 | $51$ | node $[62]$ has $1$ key, its right sibling $[83\ 88\ 90\ 95]$ has $4$: transfer. The key $77$ goes down, the key $83$ goes up | `[29 44 83] / [9 17 21 26] [33 38] [62 77] [88 90 95]` |
| 5 | $88$ | bottom node $[88\ 90\ 95]$ keeps $2$ keys, no repair | `[29 44 83] / [9 17 21 26] [33 38] [62 77] [90 95]` |
| 6 | $90$ | node $[95]$ has $1$ key and is the last child, so the left sibling $[62\ 77]$ with $2$ keys is used: merge into $[62\ 77\ 83\ 95]$ with the separator $83$ | `[29 44] / [9 17 21 26] [33 38] [62 77 83 95]` |

Each tree was checked against the rules of the B-tree with a program. The tree has $9$ nodes at the start, and $9,6,5,5,5,4$ nodes after the steps $1$ to $6$. A seventh deletion, of $44$, replaces it in the root by the successor $62$, which leaves $[77\ 83\ 95]$ with $3$ keys and gives `[29 62] / [9 17 21 26] [33 38] [77 83 95]`.

*Cost.* The descent to the bottom node reads at most $l$ nodes. The repair reads one sibling per level, so at most $l-1$ more. The algorithm writes only nodes that it has read, so it writes at most $2l-1$ nodes. A merge frees a node, and each merge removes one key from the parent, so the number of merges is at most $l-1$ for the repair, plus the drop of the root. For a large order the repair is rare: a node has at least $c-1$ keys and the deletion needs a repair only when the node is at the lower limit.

*Remark on the concatenation.* Exercise 6.2.4-7 asks for the concatenation of two B-trees, which is the next use of the merge.

### The exercises

The table of the $10$ exercises of Section 6.2.4 is in the fourth file. Exercise 6.2.4-6 is the deletion of this part and Exercise 6.2.4-7 is the concatenation.

### Lean

The deletion and its correctness are not stated in Lean yet.

### Notes and history

With keys of variable length, the setting of exercise 6.2.4-5, a deletion can make a parent too large, because the key that moves up may be longer than the key that it replaces. So the repair may also need a split. A repair by merges alone is not enough: if the sibling has more than $c-1$ keys, the node of $x$, $s$ and $y$ may have more than $m-1$ keys. A program without the transfer must split this node again, which gives the same sizes as a transfer. Some systems do not repair at all and let nodes become small. T. Johnson and D. Shasha analysed this choice for trees in which insertions are more frequent than deletions (J. Comput. Syst. Sci. 47 (1993), 45 to 76).
