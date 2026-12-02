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

A trie spends a node of $M$ cells on a prefix, and most of the cells are empty. A digital search tree keeps the shape of a binary search tree of 6.2.2: each node holds one key and two links. The only change is the rule of the branch. The search at level $l$ follows the left link if bit $l+1$ of the argument is $0$ and the right link if it is $1$, and it does not compare the argument with the key of the node to decide the direction. This part defines the tree, proves the identity for the generating functions of its levels that the analysis of the fifth file uses, and gives the search and the insertion.

### The ideas

**The key of a node is a whole key.** Every node holds a full key, so there are no leaves apart from the empty links, and a search can stop at any node by an equality test. A tree of $N$ keys has exactly $N$ nodes, which is the space of a binary search tree.

**The bits only steer.** The key of the node is compared with the argument for equality. If they differ, the next bit of the argument gives the direction. A bit of the argument is read at most once, and a tree of keys of $n$ bits has depth at most $n$, since a node at depth $n$ already agrees with all $n$ bits of its path.

**The order of insertion decides the shape.** Two files with the same keys give two different trees when the keys come in two different orders. A key goes to the first empty link on its path, so the early keys are near the root. The shape is not that of a random binary search tree of 6.2.2. For keys with random bits each branch is a fair coin, whatever the order of the keys, so the tree is better balanced: the mean depth is near $\lg N$, while a random binary search tree has mean depth near $2\ln N\approx1.39\lg N$.

**Two counts.** A successful search for a key at depth $d$ makes $d+1$ equality tests and reads $d$ bits. A failing search that ends at an empty link at depth $d$ makes $d$ tests and reads $d$ bits.

### Definitions, results and proofs

**Definition C6.6.3.6 (digital search tree).** A digital search tree over the keys of a finite set $S$ of distinct bit strings is a binary tree with one key of $S$ in each node and every key of $S$ in some node, such that a node at depth $l$ with the key $x$ has in its left subtree only keys whose bit $l+1$ is $0$ and in its right subtree only keys whose bit $l+1$ is $1$.

Node: 6.3-def-dst · Lean: `TAOCP.S6_3.Dst`

*Explanation.* The root is at depth $0$. Both subtrees of a node at depth $l$ are examined by the bit $l+1$, so the rule uses the depth and not the key of the node. A tree is made from a sequence of keys by inserting them in order into the empty tree by the algorithm below.

*Example.* Insert, in this order, the $8$-bit keys $10110100$, $00101110$, $10010011$, $01100101$, $10111001$, $00101001$. The root is $10110100$. The key $00101110$ has first bit $0$ and goes to the left child. The key $10010011$ has first bit $1$, so it is the right child of the root. The key $01100101$ goes left to the node $00101110$, and there its second bit is $1$, so it is the right child. The key $10111001$ goes right to the node $10010011$, and there its second bit is $0$, so it is the left child. The key $00101001$ goes left to $00101110$ and its second bit is $0$, so it is the left child.

```text
depth 0:                 10110100
depth 1:        00101110            10010011
depth 2:  00101001   01100101    10111001
```

The depths of the keys, in the order of insertion, are $0,1,1,2,2,2$. The sum is $8$.

*Example.* Insert the same keys in the order $01100101$, $00101001$, $10110100$, $00101110$, $10010011$, $10111001$. The root is $01100101$. The key $00101001$ is its left child and $10110100$ is its right child. The key $00101110$ goes left to $00101001$ and then, by the second bit $0$, to the left of it. The key $10010011$ goes right to $10110100$, then left by the bit $0$. The key $10111001$ goes right, then left to $10010011$, and there its third bit is $1$, so it is the right child of $10010011$. The depths are $0,1,1,2,2,3$ and their sum is $9$.

**Lemma C6.6.3.7 (generating functions of the levels).** Let $a(z)=\sum z^{d(x)}$ over the nodes $x$ of a digital search tree, and let $b(z)=\sum z^{d(e)}$ over its empty links $e$, where $d$ is the depth; then $b(z)=1+(2z-1)a(z)$, and $a(\tfrac12)=\sum_e d(e)2^{-d(e)}=\tfrac12b'(\tfrac12)$.

Node: 6.3-lem-dst-gf · Lean: not yet stated

*Explanation.* The number $a(1)$ is $N$ and $a'(1)$ is the internal path length. The number $2^{-d(e)}$ is the probability that a new key with random bits ends at the empty link $e$, so $a(\frac12)$ is the mean number of bits read by a failing search for such a key, which is the mean depth of the node that its insertion creates.

*Proof plan.* Count the links at each depth in two ways. Each node has two links, and each link leads to a node or to an empty link.

*Example.* The first tree above has $a(z)=1+2z+3z^2$. The formula gives $b(z)=1+(2z-1)(1+2z+3z^2)=z^2+6z^3$. This is correct: the right link of $10010011$ is empty at depth $2$, and the six links of the three nodes at depth $2$ are empty at depth $3$. Also $a(\frac12)=1+1+\frac34=2.75$ and $\frac12b'(\frac12)=\frac12(1+\frac{9}{2})=2.75$. The same sum is $\frac24+\frac{18}8=2.75$.

*Example.* The second tree has $a(z)=1+2z+2z^2+z^3$. The formula gives $b(z)=1+(2z-1)a(z)=2z^2+3z^3+2z^4$, because $(2z-1)a(z)=-1+2z^2+3z^3+2z^4$. The tree has $7$ empty links, and $2+3+2=7$. At $z=\frac12$: $b(\frac12)=\frac12+\frac38+\frac18=1$, as it must be, since the probabilities of the empty links add to $1$.

*Proof.* The nodes at depth $d+1$ and the empty links at depth $d+1$ together are the links of the nodes at depth $d$. Each node has two links. So the number of nodes plus empty links at depth $d+1$ is twice the number of nodes at depth $d$. Multiply by $z^{d+1}$ and add over $d\ge0$: $\bigl(a(z)-1\bigr)+b(z)=2z\,a(z)$, because the root at depth $0$ is not a link of any node and has no term on the left. Hence $b(z)=1+(2z-1)a(z)$. Differentiate: $b'(z)=2a(z)+(2z-1)a'(z)$, and at $z=\frac12$ the last term is $0$, so $b'(\frac12)=2a(\frac12)$. The sum $\sum_ed(e)2^{-d(e)}$ is $\frac12b'(\frac12)$ by the definition of $b$. $\square$

### Algorithms and programs

**Algorithm C6.6.3.8 (search in a digital search tree).** Input: a digital search tree with the root `root`, and a key $K=a_1a_2\cdots$ of bits. Output: the node of $K$, or "absent".

Node: 6.3-alg-dst-search · Lean: `TAOCP.S6_3.Dst.search`

*The idea.* At the node $x$ at depth $l$, test $K$ against the key of $x$. If they are equal, stop. Otherwise go left or right by the bit $a_{l+1}$.

*The steps.*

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

*Invariant.* At the head of the loop, $x$ is the node of depth $l$ on the path that the bits $a_1\cdots a_l$ define, and if $K$ is in the tree, it is in the subtree of $x$. This holds for the root. If $x$ does not hold $K$, then by the rule of the definition $K$ can only be in the subtree whose side is given by $a_{l+1}$.

*Termination.* The depth grows by $1$ at each pass, and the tree is finite.

*A worked run.* Use the first tree of the examples.

| argument | node tested | bit read | action |
|---|---|---|---|
| $10111001$ | $10110100$, not equal | $a_1=1$ | right |
| $10111001$ | $10010011$, not equal | $a_2=0$ | left |
| $10111001$ | $10111001$, equal | none | found: $3$ tests, $2$ bits |
| $01111111$ | $10110100$, not equal | $a_1=0$ | left |
| $01111111$ | $00101110$, not equal | $a_2=1$ | right |
| $01111111$ | $01100101$, not equal | $a_3=1$ | right, the link is empty |
| $01111111$ | null | none | absent: $3$ tests, $3$ bits |

*Cost.* A successful search for a node at depth $d$ makes $d+1$ tests and reads $d$ bits. A failing search that ends at an empty link at depth $d$ makes $d$ tests and reads $d$ bits. The mean over the $N$ keys of the first tree is $\frac86$ bits, and the mean number of tests is $1+\frac86$.

**Algorithm C6.6.3.9 (insertion in a digital search tree).** Input: a digital search tree and a key $K$ not in it. Output: the tree with $K$ in a new node.

Node: 6.3-alg-dst-insert · Lean: `TAOCP.S6_3.Dst.ins`

*The idea.* Search as above, and put the new node at the empty link where the search stops.

*The steps.*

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

*Invariant.* The node $x$ is at depth $l$, its key is not $K$, and the path of $K$ passes through $x$. The new node is put at depth $l+1$, on the side that the bit $a_{l+1}$ names, so the rule of the definition holds for it.

*A worked run.* Build the second tree of the examples from the empty tree. The key $01100101$ becomes the root. The key $00101001$ has the first bit $0$, so it becomes the left child. The key $10110100$ has the first bit $1$, so it is the right child. The key $00101110$ has the first bit $0$, so the walk goes to $00101001$, where the second bit $0$ points to an empty left link, and the key is put there. The key $10010011$ goes right, then by the bit $0$ it is the left child of $10110100$. The key $10111001$ goes right to $10110100$, left to $10010011$ by the bit $0$, and by its third bit $1$ it becomes the right child of $10010011$. The depths are $0,1,1,2,2,3$.

*Cost.* An insertion reads as many bits as a failing search, which is the depth of the new node. The new node has depth $d$ with probability $2^{-d}$ over the empty links, for keys with random bits, and the mean is the number $a(\frac12)$ of the lemma. There is no rotation and no rebalancing. To delete a node, replace its key by the key of a node with no children in its subtree and remove that node. This keeps the rule of the definition, because every key of the subtree agrees with the path to the node in its first bits.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The file `TAOCP/V3/S6_3.lean` of tamnd/taocp-lean at main (commit 978c0ec) has the digital search tree for keys that are lists of bits as `TAOCP.S6_3.Dst`. The functions `TAOCP.S6_3.Dst.search` and `TAOCP.S6_3.Dst.ins` are the search and the insertion. The file proves that a search finds exactly the keys of the tree (`TAOCP.S6_3.Dst.search_iff`), that insertion adds exactly the new key (`TAOCP.S6_3.Dst.keys_ins`, `TAOCP.S6_3.Dst.wf_ins`), and that a tree built from a prefix-free list finds exactly its keys (`TAOCP.S6_3.Dst.search_ofList`). A search inspects at most one node more than the key has bits (`TAOCP.S6_3.Dst.cost_le`), and a tree of keys of at most $n$ bits has at most $n+1$ levels (`TAOCP.S6_3.Dst.height_le`). The generating function of the levels is not stated.

### Notes and history

The digital search tree was introduced by E. G. Coffman and J. Eve in 1970 as a tree built by the bits of the keys, in a paper on file structures that use hashing functions. Its analysis, in the fifth file, shows that the mean depth of a node is $\lg N$ plus a constant smaller than that of the trie.
