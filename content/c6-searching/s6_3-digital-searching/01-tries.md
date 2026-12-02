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

A search tree of Section 6.2 compares the argument with whole keys, and each comparison is a step of work. A trie avoids the comparisons: it reads the argument one digit at a time and uses the digit as an index into an array, so that a node costs one memory access and nothing more. The price is space, because a node has a cell for every digit, and the second half of this part is about how to pay less of it, by packing the arrays into one table or by storing each node as a short list. The reader needs only trees and induction (P4) and a little asymptotics (P5).

### The ideas

A key is a word $a_1a_2\cdots a_n$ whose letters $a_i$ lie in $\{0,1,\ldots,M-1\}$. A decimal number, a word over $26$ letters and a bit string are all keys in this sense. One rule keeps the structure simple: no key may be a prefix of another. A fixed length for all keys achieves this, and so does an end mark appended to each key.

Now let the digits steer the search. The root looks at the first digit and sends the search to one of $M$ subtrees; a node at level $l$ looks at digit $l+1$. Following the digits of the argument, the search soon reaches a place where only one stored key has the prefix read so far. There is no point in branching further, so that subtree is replaced by the key itself, and the search ends at a leaf as soon as the prefix is unique.

Reaching a leaf does not prove that the argument is the key stored there. The digits read on the way agree with the key, but the rest of it has not been looked at, so the search makes a single comparison of the whole key with the argument, and that is the only comparison in the whole search.

The weak point is space. When the keys are few, most of the $M$ cells of a node are empty, and the unpacked trie wastes them.

### Definitions, results and proofs

The recursive description of the trie says exactly where a node is needed: where two keys share the prefix read so far.

**Definition C6.6.3.1 (trie).** Let $M\ge2$, let $S$ be a finite set of strings over $\{0,\ldots,M-1\}$ none of which is a prefix of another, and let all strings of $S$ agree in their first $l$ digits; the trie $T(S,l)$ is empty if $S=\emptyset$, is a leaf holding the key if $|S|=1$, and is, if $|S|\ge2$, an internal node of level $l$ with $M$ subtrees $T(S_0,l+1),\ldots,T(S_{M-1},l+1)$ where $S_d$ is the set of strings of $S$ whose digit $l+1$ is $d$; the trie of $S$ is $T(S,0)$.

Node: 6.3-def-trie · Lean: `TAOCP.S6_3.Trie`

An internal node is an array of $M$ cells indexed by a digit, and each cell holds a pointer to a subtree, a key, or the mark "empty". Since an internal node exists only where at least two keys share the prefix read so far, the number of internal nodes is the number of prefixes shared by at least two keys, counting the empty prefix.

Take $M=4$ and $S=\{012,013,120,301,303,322\}$. The root has cell $0$ pointing to a node for the prefix $0$, cell $1$ holding $120$, cell $3$ pointing to a node for the prefix $3$, and cell $2$ empty. The node for $0$ has one non-empty cell, the digit $1$, which points to the node for $01$, whose cells $2$ and $3$ hold $012$ and $013$. The node for $3$ has cell $0$ pointing to the node for $30$, whose cells $1$ and $3$ hold $301$ and $303$, and cell $2$ holding $322$. This trie has $5$ internal nodes, one for each of the prefixes $\varepsilon$, $0$, $01$, $3$, $30$.

A binary example shows a trie that is a single chain. Take $M=2$ and $S=\{000,001,011,110\}$. The root has cell $0$ pointing to a node for $0$ and cell $1$ holding $110$; the node for $0$ has cell $0$ pointing to a node for $00$ and cell $1$ holding $011$; the node for $00$ holds $000$ and $001$. There are $3$ internal nodes, one inside the other, because each shared prefix extends the one before it.

The analysis of the later files needs one number for each key, the digits that a search for it reads, and the next lemma fixes it.

**Lemma C6.6.3.2 (nodes and inspections).** Let a trie hold $N\ge2$ keys; then its internal nodes correspond one to one to the prefixes shared by at least two keys, and a key whose longest prefix shared with another key has length $\sigma$ lies in a leaf at level $\sigma+1$, so a search for it reads $\sigma+1$ digits.

Node: 6.3-lem-trie-cost · Lean: not yet stated

A trie with one key is a bare leaf and the search reads no digit, which is why the lemma assumes $N\ge2$. For larger $N$ the cost of a key depends only on how much of it the other keys share, and not on how the tree happens to be drawn.

In the binary example, $000$ and $001$ share the prefix $00$ of length $2$, so each costs $3$ digits. The key $011$ shares only $0$ with the others, so it costs $2$, and $110$ shares nothing and costs $1$. The total is $9$. In the $M=4$ example the key $120$ shares nothing and costs $1$, the keys $012$, $013$, $301$ and $303$ share two digits with a partner and cost $3$ each, and $322$ shares only $3$ and costs $2$, so the total over the six keys is $1+3+3+3+3+2=15$.

The idea of the proof is that the structure of the trie is built from the shared prefixes, level by level, so that induction on the definition reads the lemma off.

*Proof.* A node of $T(S,l)$ with $|S|\ge2$ exists exactly when the $|S|\ge2$ keys share a prefix of length $l$, and its subtree for the digit $d$ is $T(S_d,l+1)$, so the internal nodes below it correspond to the shared prefixes that extend the prefix of the node. A key $x$ goes through the internal nodes of levels $0,1,\ldots$ as long as its prefix of that length is shared. The prefix of length $\sigma$ is shared and the prefix of length $\sigma+1$ is not, so the nodes of levels $0,\ldots,\sigma$ are internal and the cell of $x$ in the node of level $\sigma$ holds $x$ itself. The search reads one digit at each of the $\sigma+1$ nodes. $\square$

### Algorithms and programs

With the structure and its cost in hand, the search itself is short.

**Algorithm C6.6.3.3 (trie search).** Input: a trie with the root `root` over the digits $0,\ldots,M-1$, and a key $K=a_1\cdots a_n$. Output: "found" or "absent". A cell `node[x][d]` is empty, a pointer to a node, or a key.

Node: 6.3-alg-trie-search · Lean: `TAOCP.S6_3.Trie.search`

The search walks down from the root and takes the digit of the current level as the index. An empty cell means that no stored key has the prefix read so far; a cell that holds a key calls for the one comparison.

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

The run below uses the $M=4$ trie of the example. It shows a successful search that descends to depth $3$, a failure at an empty cell, a success at the first level, and a failure at a leaf, where the one comparison is what rejects the argument.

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

The proof of correctness rests on this invariant: at the head of the loop, $x$ is the node of level $l$ for the prefix $a_1\cdots a_l$ of $K$, and every key of the trie that begins with this prefix lies in the subtree of $x$. It holds for the root with $l=0$. After the cell $c$ is read, a key with the prefix $a_1\cdots a_{l+1}$ is in the subtree $c$ by the definition of the trie, so the invariant passes to the child.

The loop stops because the level grows by one at each pass and a key has finite length. The argument must obey the prefix rule too: it has the fixed length of the keys, or it ends with the end mark. Then $K$ is not a proper prefix of a stored key, the cell for its last digit never points to a node, and the loop ends at level $n$ at the latest. Without the rule, an argument such as $30$ would ask for a digit $a_3$ that it does not have.

A search reads at most $n$ digits, and at most one more than the longest prefix of $K$ shared with a stored key; it makes at most one key comparison. The count does not depend on $N$ directly, and the fourth file shows that it is about $\log_MN$ for random keys.

Insertion follows the search and adds nodes only where the lemma says they belong.

**Algorithm C6.6.3.4 (trie insertion).** Input: a trie and a key $K$ that is not in it. Output: the trie of $S\cup\{K\}$.

Node: 6.3-alg-trie-insert · Lean: `TAOCP.S6_3.Trie.ins`

Search for $K$. If the search ends at an empty cell, put $K$ in it. If it ends at a leaf holding a key $K'$, the leaf must become a node that holds both keys, and if $K$ and $K'$ have the same next digit as well, the new node must itself be replaced by another one, so that each shared digit makes one node.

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

After each pass the cells on the path from the root hold the trie of the keys seen so far, restricted to the prefix read. New nodes are made only for prefixes that are now shared by two keys, which is the rule of Lemma C6.6.3.2, and no other node is made; this is the invariant of the proof.

Insert $302$ into the $M=4$ trie of the example, then $311$, then $320$. The key $302$ reaches the cell of node $30$ for the digit $2$, which is empty, so $302$ is stored there and no node is made. Likewise $311$ finds the cell for the digit $1$ empty in node $3$. The key $320$ is different: the search reads the root digit $3$, then the node $3$ at the digit $2$, where the key $322$ sits. A new node for the prefix $32$ is made, and since $320$ and $322$ differ at the third digit, it holds $320$ in cell $0$ and $322$ in cell $2$. One node was made, and if the two keys had agreed in one more digit a second node would have been made.

The insertion reads $\sigma+1$ digits, where $\sigma$ is the length of the longest prefix of $K$ shared with the file, and it makes at most $\sigma+1$ nodes. Each new node costs $M$ cell writes, and for a large $M$ this is the main cost.

The $M$ cells of a node are mostly empty when the keys are few, and the empty cells of one node can be put to use by another. The next definition does this by overlapping the nodes in a single array.

**Definition C6.6.3.5 (packed trie).** A packed trie of a trie is one array `cell[0..W-1]` of entries (owner, content) together with an offset $o_x\ge0$ for each internal node $x$, such that the cell $o_x+d$ holds the entry $(x,\text{content of the digit }d\text{ of }x)$ for each non-empty cell $d$ of $x$, and no two non-empty cells are given the same index.

Node: 6.3-def-packed-trie · Lean: not yet stated

The search computes the index $o_x+d$ and reads the cell. A cell that is found there may belong to another node, and for this reason each entry carries an owner; a cell with a different owner counts as empty. The offsets are chosen by first fit: the nodes are placed in some order, and each node takes the least offset for which its non-empty cells meet only unused cells.

Take the $M=4$ trie of the example and place the nodes in the order root, $0$, $01$, $3$, $30$. The root uses the digits $0,1,3$ and takes the offset $0$, so the cells $0,1,3$ are used. The node $0$ has the digit $1$ and takes the offset $1$, because the cell $2$ is free, so it uses the cell $2$. The node $01$ has the digits $2,3$ and takes the offset $2$, which uses the cells $4,5$. The node $3$ has the digits $0,2$, and the offsets $0$ to $5$ all meet a used cell, so it takes $6$ and uses the cells $6,8$. The node $30$ has the digits $1,3$ and takes the offset $6$, which uses the cells $7,9$. The array has $10$ cells, all used.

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

The unpacked trie has $5\times4=20$ cells, and the packed one has $10$. A packed trie of $N$ keys and $A$ internal nodes has $A-1+N$ non-empty cells, one for each key and one for each internal node except the root, which is $4+6=10$ here, so this packing wastes nothing. The owner field is what keeps the search honest. The search for $230$ reads the cell $0+2=2$ at the root, finds that the cell is owned by node $0$ and not by the root, treats it as empty and answers absent. Without the owner field it would follow the pointer to node $01$ and go wrong.

Packing cannot help when every node is full. For $M=2$ and the keys $000,001,011,110$ all three nodes have both cells filled. The root takes the offset $0$ and uses the cells $0,1$; the node $0$ fails at the offsets $0$ and $1$ and takes $2$, and the node $00$ takes $4$. The array has $6$ cells and none is shared.

The search in a packed trie is the search above with the index $o_x+a_l$ and a test of the owner. Insertion is harder, because a new cell may meet a cell already in use, and then a node has to be placed again at a new offset and the pointers to it updated. Packing therefore suits a trie that changes rarely.

If the trie changes often, a different trade is better: give up the one-step access of a node and save the space directly.

**The forest form.** A node of a trie is stored as a linked list of the pairs (digit, pointer) for its non-empty cells, in the order of the digits. This is the form of de la Briandais. The space is proportional to the number of non-empty cells, which is $A-1+N$, and not to $MA$, but the search in a node is now a sequential search of the list and takes up to $M$ steps instead of one. A mixed form is common: the first levels, where nodes are nearly full, use arrays, and the deeper nodes, where only a few keys are left, use lists, or the keys are placed in a sorted table once few of them remain.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The Lean file for this section proves everything it states, with no gaps, in a model where a key is a list of digits over an alphabet. A trie there has null links, leaves that hold a whole key, and nodes with one link for each digit. The file proves that the search finds exactly the keys of the trie, that insertion adds exactly the new key and keeps the invariant that every key below a path starts with that path, that a trie built from a prefix-free list finds exactly the keys of the list, and that its depth is at most the longest key length. Insertion needs that no key is a prefix of another, and the file states this as a hypothesis. The packed trie, the counts of nodes and inspections and the mean costs have no Lean statement, so the numbers of this file rest on the hand computations above. The same file holds the digital search trees of the second part; Patricia is not in it.

### Notes and history

The tree of digits was proposed by R. de la Briandais in 1959 for a file with variable length keys, and E. Fredkin gave it the name trie in 1960, from the word retrieval. The packing of the nodes into one table with an owner field is a standard way to store a sparse trie; first fit is fast but does not always find the smallest table. The idea of a tree of digits is older than computers: A. Thue used one in 1912 to study the words over a finite alphabet (Skrifter Videnskabs-Selskabet Christiania, I. Mat.-Nat. Kl. 1912, No. 1).
