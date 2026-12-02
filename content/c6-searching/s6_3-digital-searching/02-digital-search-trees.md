---
title: Digital search trees
follows: "6.3"
nodes: ["6.3-def-dst", "6.3-lem-dst-gf", "6.3-alg-dst-search", "6.3-alg-dst-insert"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Digital search trees

### Overview

A trie spends a node of $M$ cells on a prefix, and most of the cells are empty. The digital search tree goes the other way and keeps the shape of the binary search tree of Section 6.2.2: each node holds one key and two links, so $N$ keys take $N$ nodes. Only the rule of the branch changes. At a node of depth $l$ the search follows the left link if bit $l+1$ of the argument is $0$ and the right link if it is $1$, so the bits of the argument steer, and the key of the node is used only to test for equality. The price is that the order of insertion now shapes the tree, and the analysis of random trees in the fifth file starts from one identity, which ties the depths of the empty links to the depths of the nodes.

### The ideas

Every node holds a whole key, so there are no leaves apart from the empty links, and a search may stop at any node by an equality test. If the key of the node differs from the argument, the next bit of the argument gives the direction. A bit is read at most once, and a tree of keys of $n$ bits has depth at most $n$, because a node at depth $n$ already agrees with all $n$ bits of its path.

The order of insertion decides the shape. A key goes to the first empty link on its path, so the early keys are near the root, and the same keys in two different orders give two different trees. Yet the shape is not that of a random binary search tree. When the bits are random each branch is a fair coin whatever the order of the keys, so the tree is better balanced: the mean depth is near $\lg N$, while a random binary search tree has mean depth near $2\ln N\approx1.39\lg N$.

Two counts are used throughout. A successful search for a key at depth $d$ makes $d+1$ equality tests and reads $d$ bits. A failing search that ends at an empty link at depth $d$ makes $d$ tests and reads $d$ bits.

### Definitions, results and proofs

The definition says where a key may stand, and the rule uses the depth of a node, not its key.

**Definition C6.6.3.6 (digital search tree).** A digital search tree over the keys of a finite set $S$ of distinct bit strings is a binary tree with one key of $S$ in each node and every key of $S$ in some node, such that a node at depth $l$ with the key $x$ has in its left subtree only keys whose bit $l+1$ is $0$ and in its right subtree only keys whose bit $l+1$ is $1$.

Node: 6.3-def-dst · Lean: `TAOCP.S6_3.Dst`

The root is at depth $0$, and both subtrees of a node at depth $l$ are separated by bit $l+1$, whatever the key of the node. A tree is made from a sequence of keys by inserting them in order into the empty tree, by the algorithm below.

Insert, in this order, the $8$-bit keys $10110100$, $00101110$, $10010011$, $01100101$, $10111001$, $00101001$. The root is $10110100$. The key $00101110$ has first bit $0$ and goes to the left child. The key $10010011$ has first bit $1$, so it is the right child of the root. The key $01100101$ goes left to the node $00101110$, and there its second bit is $1$, so it is the right child. The key $10111001$ goes right to the node $10010011$, and there its second bit is $0$, so it is the left child. The key $00101001$ goes left to $00101110$ and its second bit is $0$, so it is the left child.

```text
depth 0:                 10110100
depth 1:        00101110            10010011
depth 2:  00101001   01100101    10111001
```

The depths of the keys, in the order of insertion, are $0,1,1,2,2,2$, with sum $8$.

The same keys in another order show how much the order matters. Insert them as $01100101$, $00101001$, $10110100$, $00101110$, $10010011$, $10111001$. The root is $01100101$, its left child is $00101001$ and its right child is $10110100$. The key $00101110$ goes left to $00101001$ and then, by the second bit $0$, to the left of it. The key $10010011$ goes right to $10110100$, then left by the bit $0$. The key $10111001$ goes right, then left to $10010011$, and there its third bit is $1$, so it becomes the right child of $10010011$. The depths are $0,1,1,2,2,3$ with sum $9$, one more than before.

The analysis of the fifth file needs the depths of the empty links as well as those of the nodes, and the two are tied together by a simple identity.

**Lemma C6.6.3.7 (generating functions of the levels).** Let $a(z)=\sum z^{d(x)}$ over the nodes $x$ of a digital search tree, and let $b(z)=\sum z^{d(e)}$ over its empty links $e$, where $d$ is the depth; then $b(z)=1+(2z-1)a(z)$, and $a(\tfrac12)=\sum_e d(e)2^{-d(e)}=\tfrac12b'(\tfrac12)$.

Node: 6.3-lem-dst-gf · Lean: not yet stated

The number $a(1)$ is $N$ and $a'(1)$ is the internal path length. The number $2^{-d(e)}$ is the probability that a new key with random bits ends at the empty link $e$, so $a(\frac12)$ is the mean number of bits read by a failing search for such a key, which is the mean depth of the node that its insertion creates.

For the first tree above, $a(z)=1+2z+3z^2$, and the formula gives $b(z)=1+(2z-1)(1+2z+3z^2)=z^2+6z^3$. This agrees with the picture: the right link of $10010011$ is the only empty link at depth $2$, and the six links of the three nodes at depth $2$ are empty at depth $3$. Also $a(\frac12)=1+1+\frac34=2.75$, and $\frac12b'(\frac12)=\frac12(1+\frac92)=2.75$; the sum over the empty links is $\frac24+\frac{18}8=2.75$ as well.

For the second tree, $a(z)=1+2z+2z^2+z^3$. Since $(2z-1)a(z)=-1+2z^2+3z^3+2z^4$, the formula gives $b(z)=2z^2+3z^3+2z^4$, and the tree has $2+3+2=7$ empty links, one more than the number $N=6$ of keys, as it must. At $z=\frac12$ the value is $b(\frac12)=\frac12+\frac38+\frac18=1$, which says that the probabilities of the empty links add up to $1$: a new key ends at exactly one of them.

The identity comes from counting links level by level, since each node has two links and each link leads to a node or to an empty link.

*Proof.* The nodes at depth $d+1$ and the empty links at depth $d+1$ together are the links of the nodes at depth $d$, and each node has two links. So the number of nodes plus empty links at depth $d+1$ is twice the number of nodes at depth $d$. Multiply by $z^{d+1}$ and add over $d\ge0$: $\bigl(a(z)-1\bigr)+b(z)=2z\,a(z)$, where the $-1$ is there because the root at depth $0$ is not a link of any node and has no term on the left. Hence $b(z)=1+(2z-1)a(z)$. Differentiate: $b'(z)=2a(z)+(2z-1)a'(z)$, and at $z=\frac12$ the last term vanishes, so $b'(\frac12)=2a(\frac12)$. Finally $\sum_ed(e)2^{-d(e)}=\frac12b'(\frac12)$, because $b'(z)=\sum_e d(e)z^{d(e)-1}$. $\square$

### Algorithms and programs

The search and the insertion are the search and the insertion of a binary search tree with one change, the test that chooses the branch.

**Algorithm C6.6.3.8 (search in a digital search tree).** Input: a digital search tree with the root `root`, and a key $K=a_1a_2\cdots$ of bits. Output: the node of $K$, or "absent".

Node: 6.3-alg-dst-search · Lean: `TAOCP.S6_3.Dst.search`

At the node $x$ at depth $l$, test $K$ against the key of $x$ for equality; if they are equal, stop, and otherwise go left or right by the bit $a_{l+1}$.

```text
function dst_search(K, root):
    x <- root;  l <- 0
    loop:
        if x is null:
            return absent
        if key[x] = K:
            return x
        x <- (left[x] if a_{l+1} = 0 else right[x])      // one bit read
        l <- l + 1
```

The invariant is that, at the head of the loop, $x$ is the node of depth $l$ on the path that the bits $a_1\cdots a_l$ define, and if $K$ is in the tree it is in the subtree of $x$. This holds for the root. If $x$ does not hold $K$, then by the rule of the definition $K$ can be only in the subtree whose side is given by $a_{l+1}$. The depth grows by $1$ at each pass and the tree is finite, so the loop stops.

The run uses the first tree of the examples, with one success and one failure that ends at an empty link.

| argument | node tested | bit read | action |
|---|---|---|---|
| $10111001$ | $10110100$, not equal | $a_1=1$ | right |
| $10111001$ | $10010011$, not equal | $a_2=0$ | left |
| $10111001$ | $10111001$, equal | none | found: $3$ tests, $2$ bits |
| $01111111$ | $10110100$, not equal | $a_1=0$ | left |
| $01111111$ | $00101110$, not equal | $a_2=1$ | right |
| $01111111$ | $01100101$, not equal | $a_3=1$ | right, the link is empty |
| $01111111$ | null | none | absent: $3$ tests, $3$ bits |

The cost is the two counts of the ideas: $d+1$ tests and $d$ bits for a node at depth $d$, and $d$ tests and $d$ bits for a failure at an empty link at depth $d$. Over the $6$ keys of the first tree the mean number of bits is $\frac86$, and the mean number of tests is $1+\frac86$.

**Algorithm C6.6.3.9 (insertion in a digital search tree).** Input: a digital search tree and a key $K$ not in it. Output: the tree with $K$ in a new node.

Node: 6.3-alg-dst-insert · Lean: `TAOCP.S6_3.Dst.ins`

Search as above, and put the new node at the empty link where the search stops.

```text
function dst_insert(K, root):
    if root is null:
        root <- new node with key K;  return
    x <- root;  l <- 0
    loop:
        side <- a_{l+1}
        y <- child[x][side]
        if y is null:
            child[x][side] <- new node with key K, both links null
            return
        x <- y;  l <- l + 1
```

At each pass the node $x$ is at depth $l$, its key is not $K$, and the path of $K$ passes through $x$. The new node is put at depth $l+1$ on the side that the bit $a_{l+1}$ names, so the rule of the definition holds for it.

To build the second tree of the examples from the empty tree, the key $01100101$ becomes the root. The key $00101001$ has first bit $0$, so it becomes the left child, and $10110100$, with first bit $1$, becomes the right child. The key $00101110$ has first bit $0$, so the walk goes to $00101001$, where the second bit $0$ points to an empty left link, and the key is put there. The key $10010011$ goes right, then by the bit $0$ it is the left child of $10110100$. The key $10111001$ goes right to $10110100$, left to $10010011$ by the bit $0$, and by its third bit $1$ it becomes the right child of $10010011$. The depths are $0,1,1,2,2,3$, as in the tree above.

An insertion reads as many bits as a failing search, which is the depth of the new node. For keys with random bits the new node is at depth $d$ with probability $2^{-d}$ for each empty link at that depth, so the mean depth is the number $a(\frac12)$ of the lemma. There is no rotation and no rebalancing. To delete a node, replace its key by the key of a node with no children in its subtree and remove that node. The rule of the definition still holds, because every key of the subtree agrees with the path to the node in its first bits.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The Lean file models the digital search tree for keys that are lists of bits and proves, with no gaps, that a search finds exactly the keys of the tree, that insertion adds exactly the new key and keeps the rule of the definition, and that a tree built from a prefix-free list finds exactly its keys. It also proves the two bounds on cost that the ideas rely on: a search inspects at most one node more than the key has bits, and a tree of keys of at most $n$ bits has at most $n+1$ levels. The generating function of the levels is not stated, so the identity of Lemma C6.6.3.7 and the mean depths rest on the proofs and computations of this file and the fifth.

### Notes and history

The digital search tree was introduced by E. G. Coffman and J. Eve in 1970 as a tree built by the bits of the keys, in a paper on file structures that use hashing functions. Its analysis, in the fifth file, shows that the mean depth of a node is $\lg N$ plus a constant smaller than that of the trie.
