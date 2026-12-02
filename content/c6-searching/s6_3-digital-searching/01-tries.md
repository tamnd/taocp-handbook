---
title: Tries
follows: "6.3"
nodes: ["6.3-def-trie", "6.3-lem-trie-cost", "6.3-alg-trie-search", "6.3-alg-trie-insert", "6.3-def-packed-trie"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Tries

### Overview

A search tree of 6.2 compares the argument with whole keys. A trie reads the argument one digit at a time and uses the digit as an index into an array, so a node costs one memory access and no comparison. This part defines the $M$-ary trie, counts its nodes and its digit inspections, gives the search and the insertion, packs the arrays of a trie into one table, and describes the forest form that saves space.

### The ideas

**A key is a string of digits.** A key is a word $a_1a_2\cdots a_n$ with each $a_i$ in $\{0,1,\ldots,M-1\}$. A decimal number, a word over $26$ letters, and a bit string are all keys. No key may be a prefix of another. A fixed length, or an end mark appended to every key, achieves this.

**The digit picks the branch.** The root looks at the first digit and sends the search to one of $M$ subtrees. A node at level $l$ looks at digit $l+1$. A subtree that holds one key is replaced by that key, so a search ends at a leaf as soon as the prefix read so far is unique.

**The last step is one comparison.** The leaf holds the whole key. The search compares the argument with it once. The digits read on the way are known to agree, and the comparison checks the rest.

**The price is space.** A node has $M$ cells and most cells are empty when the keys are few. The packed table of this part and the forest form trade time for space.

### Definitions, results and proofs

**Definition C6.6.3.1 (trie).** Let $M\ge2$, let $S$ be a finite set of strings over $\{0,\ldots,M-1\}$ none of which is a prefix of another, and let all strings of $S$ agree in their first $l$ digits; the trie $T(S,l)$ is empty if $S=\emptyset$, is a leaf holding the key if $|S|=1$, and is, if $|S|\ge2$, an internal node of level $l$ with $M$ subtrees $T(S_0,l+1),\ldots,T(S_{M-1},l+1)$ where $S_d$ is the set of strings of $S$ whose digit $l+1$ is $d$; the trie of $S$ is $T(S,0)$.

Node: 6.3-def-trie · Lean: `TAOCP.S6_3.Trie`

*Explanation.* An internal node is an array of $M$ cells indexed by a digit. Each cell holds a pointer to a subtree, a key, or the mark "empty". An internal node exists only where at least two keys share the prefix read so far, so the number of internal nodes is the number of prefixes shared by at least two keys, counting the empty prefix.

*Example.* Take $M=4$ and $S=\{012,013,120,301,303,322\}$. The root has the cell $0$ pointing to a node for the prefix $0$, the cell $1$ holding $120$, the cell $3$ pointing to a node for the prefix $3$, and the cell $2$ empty. The node for $0$ has one non-empty cell, the digit $1$, which points to the node for $01$, whose cells $2$ and $3$ hold $012$ and $013$. The node for $3$ has the cell $0$ pointing to the node for $30$ (cells $1$ and $3$ hold $301$ and $303$) and the cell $2$ holding $322$. This trie has $5$ internal nodes: the prefixes $\varepsilon$, $0$, $01$, $3$, $30$.

*Example.* Take $M=2$ and $S=\{000,001,011,110\}$. The root has the cell $0$ pointing to a node for the prefix $0$ and the cell $1$ holding $110$. The node for $0$ has the cell $0$ pointing to a node for $00$ and the cell $1$ holding $011$. The node for $00$ has the cells $0$ and $1$ holding $000$ and $001$. There are $3$ internal nodes.

**Lemma C6.6.3.2 (nodes and inspections).** Let a trie hold $N\ge2$ keys; then its internal nodes correspond one to one to the prefixes shared by at least two keys, and a key whose longest prefix shared with another key has length $\sigma$ lies in a leaf at level $\sigma+1$, so a search for it reads $\sigma+1$ digits.

Node: 6.3-lem-trie-cost · Lean: not yet stated

*Explanation.* For a trie with one key the search reads no digit, because the root is the leaf. The count of digits read is the count that the analysis of the fourth file uses, so the lemma fixes it.

*Example.* In the binary example above, $000$ and $001$ share the prefix $00$ of length $2$, so each costs $3$ digits. The key $011$ shares $0$ with the others, so it costs $2$. The key $110$ shares nothing, so it costs $1$. The total is $9$.

*Example.* In the $M=4$ example, $120$ shares no digit with any other key and costs $1$, and $012$ shares $01$ and costs $3$. The total over the six keys is $3+3+1+3+3+2=15$, because $322$ shares only $3$ and costs $2$.

*Proof.* By induction on the definition. A node of $T(S,l)$ with $|S|\ge2$ exists exactly when the $|S|\ge2$ keys share a prefix of length $l$, and its subtree for the digit $d$ is $T(S_d,l+1)$, so the internal nodes below it correspond to the shared prefixes that extend the prefix of the node. A key $x$ goes through the internal nodes of the levels $0,1,\ldots$ as long as its prefix of that length is shared. The prefix of length $\sigma$ is shared and the prefix of length $\sigma+1$ is not, so the nodes of levels $0,\ldots,\sigma$ are internal and the cell of $x$ in the node of level $\sigma$ holds $x$ itself. The search reads one digit at each of the $\sigma+1$ nodes. $\square$

### Algorithms and programs

**Algorithm C6.6.3.3 (trie search).** Input: a trie with the root `root` over the digits $0,\ldots,M-1$, and a key $K=a_1\cdots a_n$. Output: "found" or "absent". A cell `node[x][d]` is empty, a pointer to a node, or a key.

Node: 6.3-alg-trie-search · Lean: `TAOCP.S6_3.Trie.search`

*The idea.* Walk down from the root, taking the digit of the level as the index. If the cell is empty, the prefix read is in no key. If the cell holds a key, one comparison decides.

*The steps.*

```text
function trie_search(K, root):
    x <- root;  l <- 0
    loop:
        l <- l + 1
        c <- node[x][a_l]                    // one digit read, one memory access
        if c is empty:
            return absent
        if c is a key:
            return (found if c = K else absent)
        x <- c                               // c is a node of level l
```

*Invariant.* At the head of the loop, $x$ is the node of level $l$ for the prefix $a_1\cdots a_l$ of $K$, and every key of the trie that begins with this prefix lies in the subtree of $x$. The invariant is true for the root with $l=0$. After the cell $c$ is read, a key with the prefix $a_1\cdots a_{l+1}$ is in the subtree $c$ by the definition of the trie, so the invariant passes to the child.

*Termination.* The level grows by one at each pass, and a key has finite length. The argument $K$ must also obey the prefix rule: it has the fixed length of the keys, or it ends with the end mark. Then $K$ is not a proper prefix of a stored key, so the cell for its last digit never points to a node, and the loop stops at the level $n$ at the latest. Without this rule an argument such as $30$ would ask for a digit $a_3$ that it does not have.

*A worked run.* Take the $M=4$ trie of the example.

| argument | cell read | content | action |
|---|---|---|---|
| $301$ | root, digit $3$ | node for $3$ | go on |
| $301$ | node $3$, digit $0$ | node for $30$ | go on |
| $301$ | node $30$, digit $1$ | key $301$ | equal, found |
| $302$ | root, digit $3$ | node for $3$ | go on |
| $302$ | node $3$, digit $0$ | node for $30$ | go on |
| $302$ | node $30$, digit $2$ | empty | absent after $3$ reads |
| $120$ | root, digit $1$ | key $120$ | equal, found after $1$ read |
| $123$ | root, digit $1$ | key $120$ | not equal, absent after $1$ read |

*Cost.* A search reads at most $n$ digits and at most one more than the longest prefix of $K$ shared with a key. It makes one key comparison at most. The number of reads does not depend on $N$ directly, and the fourth file shows that it is about $\log_MN$ for random keys.

**Algorithm C6.6.3.4 (trie insertion).** Input: a trie and a key $K$ that is not in it. Output: the trie of $S\cup\{K\}$.

Node: 6.3-alg-trie-insert · Lean: `TAOCP.S6_3.Trie.ins`

*The idea.* Search for $K$. If the search ends at an empty cell, put $K$ there. If it ends at a leaf holding a key $K'$, replace the leaf by a new node, and repeat while $K$ and $K'$ have the same next digit, so that each shared digit makes one node.

*The steps.*

```text
function trie_insert(K, root):
    x <- root;  l <- 0
    loop:
        l <- l + 1
        c <- node[x][a_l]
        if c is empty:
            node[x][a_l] <- K;  return
        if c is a key:                       // c = K', and K' <> K
            y <- new node (all cells empty);  node[x][a_l] <- y;  x <- y
            while digit l+1 of K = digit l+1 of K':
                l <- l + 1
                z <- new node;  node[x][a_l] <- z;  x <- z
            node[x][digit l+1 of K ] <- K
            node[x][digit l+1 of K'] <- K'
            return
        x <- c
```

*Invariant.* After each pass the cells on the path from the root hold the trie of the keys seen so far, restricted to the prefix read. The new nodes are created only for prefixes that are now shared by two keys, which is the rule of the lemma, and no other node is created.

*A worked run.* Insert $302$ into the $M=4$ trie of the example, then $311$. The key $302$ reaches the cell of the node $30$ at the digit $2$, which is empty, so $302$ is stored there and no node is created. The key $311$ reaches the node $3$ at the digit $1$, which is empty, so it is stored there. Now insert $320$. The search reads the root digit $3$, then the node $3$ at the digit $2$, where the key $322$ is. A new node for the prefix $32$ is made, and $322$ and $320$ share the digits $3,2$ and differ at the third digit, so the new node holds $320$ in the cell $0$ and $322$ in the cell $2$. One node was created. If the two keys agreed in one more digit, a second node would be created.

*Cost.* The insertion reads $\sigma+1$ digits, where $\sigma$ is the length of the longest prefix of $K$ shared with the file, and it makes at most $\sigma+1$ nodes, each of $M$ cells. A new node costs $M$ cell writes, which is the main cost for a large $M$.

**Definition C6.6.3.5 (packed trie).** A packed trie of a trie is one array `cell[0..W-1]` of entries (owner, content) together with an offset $o_x\ge0$ for each internal node $x$, such that the cell $o_x+d$ holds the entry $(x,\text{content of the digit }d\text{ of }x)$ for each non-empty cell $d$ of $x$, and no two non-empty cells are given the same index.

Node: 6.3-def-packed-trie · Lean: not yet stated

*Explanation.* The $M$ cells of a node overlap the empty cells of other nodes. The search computes the index $o_x+d$ and reads the cell. Since the cell may belong to another node, the entry has an owner field, and the search treats a cell with another owner as empty. The offsets are chosen by first fit: the nodes are placed in some order, and each node takes the least offset for which its non-empty cells meet only unused cells.

*Example.* Take the $M=4$ trie of the example, with the nodes placed in the order root, $0$, $01$, $3$, $30$. The root uses the digits $0,1,3$ and takes the offset $0$, so the cells $0,1,3$ are used. The node $0$ has the digit $1$ and takes the offset $1$, since the cell $2$ is free, so it uses the cell $2$. The node $01$ has the digits $2,3$ and takes the offset $2$, so it uses the cells $4,5$. The node $3$ has the digits $0,2$, and the offsets $0$ to $5$ fail, so it takes $6$ and uses the cells $6,8$. The node $30$ has the digits $1,3$ and takes the offset $6$, which uses the cells $7,9$. The array has $10$ cells, all used.

| cell | owner | digit | content |
|---|---|---|---|
| 0 | root | 0 | node $0$ |
| 1 | root | 1 | key $120$ |
| 2 | node $0$ | 1 | node $01$ |
| 3 | root | 3 | node $3$ |
| 4 | node $01$ | 2 | key $012$ |
| 5 | node $01$ | 3 | key $013$ |
| 6 | node $3$ | 0 | node $30$ |
| 7 | node $30$ | 1 | key $301$ |
| 8 | node $3$ | 2 | key $322$ |
| 9 | node $30$ | 3 | key $303$ |

The unpacked trie has $5\times4=20$ cells. A packed trie of $N$ keys and $A$ internal nodes has $A-1+N$ non-empty cells, which is $4+6=10$ here, so this packing is perfect. The search for $230$ reads the cell $0+2=2$ at the root. The cell $2$ is owned by the node $0$, not by the root, so it counts as empty and the search says absent. Without the owner field it would follow the pointer to the node $01$ and make an error.

*Example.* Take $M=2$ and the keys $000,001,011,110$. The root has the digits $0,1$, the node $0$ has $0,1$, and the node $00$ has $0,1$. All three nodes are full. The root takes the offset $0$ and uses the cells $0,1$. The node $0$ fails at $0$ and $1$ and takes the offset $2$, and the node $00$ takes the offset $4$. The array has $6$ cells and no cell is shared. The packing has no gain here, because each node is full.

The search in a packed trie is the search of the algorithm above with the cell index $o_x+a_l$ and a test of the owner. The insertion of a key may need a node to move, because a new cell may meet a used cell, and then the node is placed again at a new offset and its pointers are updated. Packing suits a trie that changes rarely.

**The forest form.** A node of a trie is stored as a linked list of the pairs (digit, pointer) for its non-empty cells, in the order of the digits. This is the form of de la Briandais. The space is proportional to the number of non-empty cells, which is $A-1+N$, and not to $MA$. The search in a node is a sequential search of the list, so a node costs up to $M$ steps and not one. A mixed form is common: the first levels, where nodes are full, use arrays, and the deeper nodes, where only a few keys are left, use lists, or the keys are placed in a sorted table once few of them remain.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S6_3.lean`, in the namespace `TAOCP.S6_3`. Every statement in it is proved, with no `sorry`. Keys are lists of digits over an alphabet. The type `TAOCP.S6_3.Trie` has null links, leaves that hold a whole key, and nodes with one link for each digit. The function `TAOCP.S6_3.Trie.search` is the search of Algorithm T, and `TAOCP.S6_3.Trie.ins` is insertion, which pushes two keys down until their digits differ (`TAOCP.S6_3.Trie.split`). The invariant `TAOCP.S6_3.Trie.WF` says that every key below a path starts with that path and that every node has a key below it. The file proves that a search finds exactly the keys of the trie (`TAOCP.S6_3.Trie.search_iff`). It also proves that insertion adds exactly the new key (`TAOCP.S6_3.Trie.keys_ins`, `TAOCP.S6_3.Trie.wf_ins`), that a trie built from a prefix-free list finds exactly the keys of the list (`TAOCP.S6_3.Trie.search_ofList`), and that its depth is at most the longest key length (`TAOCP.S6_3.Trie.depth_le`). Insertion needs that no key is a prefix of another, which is `TAOCP.S6_3.PrefixFree`. The packed trie, the counts of nodes and inspections, and the mean costs are not stated. The other parts say what else the file has: digital search trees in the second part and the exercises in the sixth. Patricia is left out. The Node lines of this section that have no Lean name say "not yet stated".

### Notes and history

The tree of digits was proposed by R. de la Briandais in 1959 for a file with variable length keys, and E. Fredkin gave it the name trie in 1960, taken from the word retrieval. The packing of the nodes into one table with an owner field is a standard way to store a sparse trie, and first fit is fast but does not always find the smallest table. The idea of a tree of digits is older than computers: A. Thue used one in 1912 to study the words over a finite alphabet (Skrifter Videnskabs-Selskabet Christiania, I. Mat.-Nat. Kl. 1912, No. 1).
