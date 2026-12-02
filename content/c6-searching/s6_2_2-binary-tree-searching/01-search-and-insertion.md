---
title: The binary search tree and the insertion
follows: "6.2.2"
nodes: ["6.2.2-def-bst", "Algorithm 6.2.2T", "Program 6.2.2T", "6.2.2-thm-bst-correct", "6.2.2-thm-inorder", "6.2.2-alg-tree-sort"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The binary search tree and the insertion

### Overview

The binary search of Section 6.2.1 needs an array, and an array is a poor home for a table that grows. A linked tree removes the difficulty: the search starts at the root and goes left or right after each comparison, and when it falls off the tree at a null link, a new node can be hung on that very link. So the loop that searches the table is also the loop that extends it. This part defines the tree, gives the algorithm with a run by hand and a MIX program, shows how bad the worst orders of arrival are, and proves that a walk in symmetric order lists the keys in increasing order, which turns the tree into a sort. The part uses the tree of 6.2 only as a picture.

### The ideas

Everything rests on one property of the tree: every key in the left subtree of a node is smaller than the key of the node, and every key in the right subtree is larger. A search needs nothing else, because one comparison at a node rules out a whole subtree.

A failed search ends at a null link, and the new key belongs there: the path that the failed search followed is the path to the new node afterwards. Search and insertion are therefore the same walk, and the cost of a key is its depth.

The depth depends on the order of arrival. The first key is always the root, and the same keys in another order give another tree, so the cost of the method can only be discussed for a given order, or on the mean over all orders, which is the subject of the next file.

Finally, visit the left subtree, then the node, then the right subtree. Since the left keys are all smaller and the right keys all larger, the keys come out in increasing order, and so the tree is also a sorting device.

### Definitions, results and proofs

The first question is what a search tree is. The condition on every node must hold for the whole subtree and not only for the two children, and this is easy to get wrong.

**Definition C6.6.2.2.1 (binary search tree).** A binary search tree is a binary tree in which every node holds a key, the keys are distinct, and for every node $v$ all keys of the left subtree of $v$ are smaller than the key of $v$ and all keys of the right subtree are larger. A missing child is a null link.

Node: 6.2.2-def-bst · Lean: `TAOCP.S6_2_2.BTree.IsBST`

Compare two small trees. The tree with $5$ at the root, $3$ as its left child and $4$ as the right child of $3$ is a binary search tree. The tree with $5$ at the root, $3$ as its left child and $6$ as the right child of $3$ is not, although $6>3$ is right at the node $3$: the key $6$ stands in the left subtree of $5$, and $6>5$.

A larger example will serve through the rest of this part. The keys $41,17,66,8,29,52,90,23,35$ form a binary search tree with the root $41$. The left child of $41$ is $17$, with the children $8$ and $29$, and $29$ has the children $23$ and $35$. The right child of $41$ is $66$, with the children $52$ and $90$. At the other extreme, the keys $1,2,3,4$ can form the tree in which $2$ is the right child of $1$, $3$ the right child of $2$ and $4$ the right child of $3$. It is a binary search tree with one node on each level, and it is what a search tree becomes when the keys arrive in increasing order.

The algorithm below has to be shown correct, and the cost has to be tied to the shape of the tree.

**Theorem C6.6.2.2.2 (the algorithm is correct).** Let a binary search tree and an argument $K$ be given. The search and insertion algorithm below returns the node of $K$ if $K$ is in the tree. Otherwise it adds a node with the key $K$ and the tree stays a binary search tree. The number of comparisons is $l+1$ when $K$ is in a node on level $l$ (the root is on level $0$), and it is the level of the new node when $K$ is inserted.

Node: 6.2.2-thm-bst-correct · Lean: `TAOCP.S6_2_2.BTree.search_eq_true_iff`

The theorem says that search and insertion are the same walk, and that the cost of a key is the depth of its node. In the tree of nine keys a search for $29$ goes $41,17,29$, makes $3$ comparisons, and $29$ is on level $2$. A search for $45$ goes $41,66,52$ and then leaves $52$ to the left, so a node with the key $45$ goes on the left link of $52$, on level $3$, after $3$ comparisons.

The proof follows the search with an interval that shrinks. At every moment, all keys that could equal $K$ lie in the subtree of the current node, and all keys of that subtree lie in an open interval fixed by the nodes passed so far.

*Proof.* Let $p$ be the node of the loop. At each pass, every key in the tree that is equal to $K$ is in the subtree of $p$, and all keys of the subtree of $p$ lie in an open interval $(a,b)$ that contains $K$, where $a$ and $b$ are keys of nodes on the path from the root, or $\mp\infty$. At the start $p$ is the root and the interval is $(-\infty,\infty)$. If $K<K_p$ then $K$ cannot be in the right subtree of $p$ nor equal to $K_p$, so only the left subtree remains, and its keys lie in $(a,K_p)$. The case $K>K_p$ is the same on the right. Each pass moves down one level, so the loop ends. If the loop ends with $K=K_p$, the key is found, and $p$ is on the level equal to the number of passes minus $1$. If the loop ends at a null link, then the subtree where $K$ must be is empty, so $K$ is not in the tree. The new node is a leaf on the null link. Its key $K$ lies in the interval $(a,b)$ of the parent, and it is smaller than the parent's key when it hangs on the left, and larger when it hangs on the right. So all conditions of the definition still hold. The number of comparisons is one for each node on the path, which is the level of the new node, because the parent is on the level one less and has been compared too. $\square$

The next result is what makes the tree a sorted table, and it also gives the sort at the end of this part.

**Theorem C6.6.2.2.3 (symmetric order).** For a binary search tree, the walk "left subtree, node, right subtree" visits the keys in increasing order.

Node: 6.2.2-thm-inorder · Lean: `TAOCP.S6_2_2.BTree.sorted_keys`

On the tree of nine keys the walk gives $8,17,23,29,35,41,52,66,90$. On the path with keys $1,2,3,4$ it visits $1,2,3,4$, since the left subtree of every node is empty; so the walk is correct however bad the shape.

The proof is a direct induction on the subtrees, because the definition of the tree is itself a statement about the left and right subtrees.

*Proof.* Induction on the number of nodes. An empty tree gives an empty list. Let the tree have the root $r$, the left subtree $L$ and the right subtree $R$. By induction the walk lists the keys of $L$ in increasing order, then $K_r$, then the keys of $R$ in increasing order. All keys of $L$ are smaller than $K_r$ and all keys of $R$ are larger. So the whole list is increasing, and it holds each key once. $\square$

### Algorithms and programs

The algorithm is a loop that goes down from the root, and the pseudocode is as short as the idea.

**Algorithm C6.6.2.2.4 (search and insertion in a binary tree).** Input: a nonempty binary search tree with the root `root` and an argument $K$. Output: the node with the key $K$, found or new.

Node: Algorithm 6.2.2T · Lean: `TAOCP.S6_2_2.BTree.insert`

After each comparison the algorithm goes to the left or to the right child, and if that link is null it puts a new node there. A nonempty tree is required only to keep the loop short.

```text
function tree_search_insert(K, root):
    p <- root
    loop:
        if K = key[p]: return p              // found
        if K < key[p]:
            if llink[p] = null:
                llink[p] <- new_node(K); return llink[p]
            p <- llink[p]
        else:
            if rlink[p] = null:
                rlink[p] <- new_node(K); return rlink[p]
            p <- rlink[p]
```

The invariant is the one in the proof above: at the head of the loop, $K$ is in the tree only inside the subtree of $p$.

To see the algorithm at work, insert the keys $41,17,66,8,29,52,90,23,35$ in this order into the empty tree, the first key becoming the root. The numbers of comparisons are $0,1,1,2,2,2,2,3,3$ in this order: $17$ and $66$ meet only $41$, then $8$, $29$, $52$ and $90$ each meet two keys, and $23$ and $35$ meet $41,17,29$. The sum is $16$ comparisons, and the tree is the tree of the nine keys of the definition. The sum of the levels of all its nodes plus $9$ is $25$, so a search for a random key of the nine takes $25/9\approx2.78$ comparisons on the mean, which is the mean of the numbers of comparisons $1,2,2,3,3,3,3,4,4$ of the nine keys.

The cost of a key is the level of its node plus one, so the question is how deep a tree can get. In the best case the tree has about $\lg N$ levels. In the worst case it is a path: inserting $1,2,\ldots,8$ in this order makes the comparisons $0,1,\ldots,7$, which is $28$ in all, and the last key needs $7$. Increasing order is not the only bad one. Inserting $1,9,2,8,3,7,4,6,5$ makes a tree that goes right, left, right, left, and so on, and it needs $0+1+\cdots+8=36$ comparisons for nine keys. Both orders are bad, and both are special; the next file shows that a random order is good.

The program for a real machine counts the cost in time units, and its comparison count $C$ is exactly the quantity just discussed.

**Program C6.6.2.2.5 (search and insertion in MIX).** Input: the argument $K$ in the word `K`, and a nonempty tree. Output: control reaches `DONE` with $\mathrm{rI1}$ pointing to the node of $K$, found or new.

Node: Program 6.2.2T · Lean: not yet stated

A node at the address $P$ takes two words. The word $P$ holds the key, a full signed word. The word $P+1$ holds the left link in the bytes $(1{:}2)$ and the right link in the bytes $(3{:}4)$, and the byte $5$ is not used. A null link is $0$. The word `ROOT` holds the address of the root. The word `AVAIL` holds the address of the first free node, and the free nodes are chained through their left links. The times are $2u$ for loads, stores and `CMPA`, and $1u$ for `ENT`, `JMP` and the jumps.

```text
LEFT    EQU   1:2
RIGHT   EQU   3:4
START   LDA   K              1       rA <- K
        LD1   ROOT           1       P <- root
LOOP    CMPA  0,1            C       compare K with key[P]
        JE    DONE           C       found: rI1 = P
        JL    GOLEFT         C-S
        LD2   1,1(RIGHT)     C2      rI2 <- right link of P
        J2Z   INSR           C2
DOWN    ENT1  0,2            C-1     P <- the child
        JMP   LOOP           C-1
GOLEFT  LD2   1,1(LEFT)      C1      rI2 <- left link of P
        J2NZ  DOWN           C1
        LD2   AVAIL          *       new node Q, left side
        J2Z   OVERFLOW       *
        LD3   1,2(LEFT)      *
        ST3   AVAIL          *       unlink Q from the free chain
        ST2   1,1(LEFT)      *       left link of P <- Q
        JMP   SETQ           *
INSR    LD2   AVAIL          *       new node Q, right side
        J2Z   OVERFLOW       *
        LD3   1,2(LEFT)      *
        ST3   AVAIL          *
        ST2   1,1(RIGHT)     *       right link of P <- Q
SETQ    STA   0,2            *       key[Q] <- K
        STZ   1,2            *       both links of Q null
        ENT1  0,2            *       rI1 <- Q
DONE    ...
```

Here $C$ is the number of key comparisons, $S=1$ for a success and $S=0$ for a failure, $C_1$ and $C_2$ count the passes that go left and right, and a star marks the lines of the insertion, which run at most once.

For a short run, take the tree with the root $41$ and the left child $17$, and $K=17$. The program runs `LDA`, `LD1`, then `CMPA`, `JE`, `JL` at the root, then `LD2` and `J2NZ` at `GOLEFT`, `ENT1` and `JMP`, then `CMPA` and `JE` at $17$. The time is $2+2+(2+1+1)+(2+1+1+1)+(2+1)=16$ units. Here $C=2$ and $S=1$, and the formula derived below gives $9\cdot2-4+2=16$.

The register $\mathrm{rI1}$ holds the node $p$ of the invariant at `LOOP`, and $\mathrm{rA}$ holds $K$ throughout, so the loop is the loop of the algorithm. A null child shows up as a zero in $\mathrm{rI2}$, and then the new node is linked on that side.

To count the time, notice that the passes that go down number $C-1$ in both cases: a success visits $C$ nodes and stops at the last, and a failure visits $C$ nodes and stops at a null link of the last. The passes that do not stop at an equal key number $C_1+C_2=C-S$. The search takes $4+(2+1)C+(C-S)+3(C_1+C_2)+2(C-1)=9C-4S+2$ units. An insertion adds $15u$ on the left side and $14u$ on the right side. For a random tree the mean of $C$ is about $2\ln N\approx1.386\lg N$, as the next file shows.

The tree also gives a sort: build the tree, then walk it.

**Algorithm C6.6.2.2.6 (tree sort, added by C6).** Input: keys $a_1,\ldots,a_N$ with $N\ge1$. Output: the keys in increasing order.

Node: 6.2.2-alg-tree-sort · Lean: not yet stated

Insert the keys one by one with the search and insertion algorithm, and then do the walk in symmetric order.

```text
function tree_sort(a[1..N]):
    root <- new_node(a[1])
    for t <- 2 to N:
        tree_search_insert(a[t], root)       // a key found twice is skipped
    output <- empty list
    walk(root)
    return output

function walk(p):
    if p = null: return
    walk(llink[p]); append key[p] to output; walk(rlink[p])
```

After the $t$-th insertion the tree is a binary search tree that holds the distinct keys among $a_1,\ldots,a_t$, and the walk is correct by the theorem on symmetric order. For the keys $9,4,12,2,6,11,15,5$ in this order, the tree has the root $9$. Its left child is $4$, with the children $2$ and $6$, and $5$ is the left child of $6$. Its right child is $12$, with the children $11$ and $15$. The walk gives $2,4,5,6,9,11,12,15$.

The insertion of the $(j+1)$-th key takes at most $j$ comparisons, so the insertions take at most $N(N-1)/2$ comparisons, the same count as straight insertion in the worst case. For a random order the next file shows about $2N\ln N$. The walk visits each node once. The algorithm as written skips a second copy of a key. To sort records with equal keys, send an equal key to the right, as if it were larger; the equal records then come out in the order of arrival, so the sort is stable, but many equal keys make the tree deep.

### The exercises

All $49$ exercises of Section 6.2.2 are in the table of the third file. Exercises 6.2.2-1 and 6.2.2-2 belong with this part: the first removes the requirement of a nonempty tree, and the second threads the links so that the walk needs no stack.

### Lean

The Lean file works in a model where a tree is a binary tree with a key at each internal node, and search, insertion and cost (the number of comparisons) are pure functions on it. It proves that insertion keeps the search-tree property, that search succeeds exactly for the keys of a search tree, that a tree built from a list holds exactly the keys of the list, and that the keys in symmetric order increase strictly. It also states the relation $E=I+2n$ between the external and internal path lengths. Because the model is functional, nothing about links, free storage or the timing of the MIX program is proved, and neither the tree sort nor the program is stated. The later files say what the same file proves about the random tree and about deletion. Exercises 6.2.2-1, 14 and 15 are stated and proved, and Exercises 7 and 16 are stated without proof.

### Notes and history

The tree sort is a cousin of the insertion sort of Chapter 5 with a tree in place of the list: both insert keys one at a time into a sorted structure, and the tree makes each insertion cheap on the mean, where the list makes it linear.
