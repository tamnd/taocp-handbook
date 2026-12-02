---
title: Patricia
follows: "6.3"
nodes: ["6.3-def-patricia", "6.3-thm-patricia-nodes", "6.3-thm-patricia-search", "6.3-alg-patricia-search", "6.3-alg-patricia-insert"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Patricia

### Overview

Wherever two keys of a binary trie share a long prefix, the trie has a chain of nodes with one empty subtree, and each of them reads a bit and decides nothing. Patricia removes these nodes. Each branch node stores the position of the bit that it tests, and the search jumps from one tested position to the next. The result has $N$ leaves and exactly $N-1$ branch nodes, so its space is that of a digital search tree, while the keys sit in the leaves as in a trie. This part defines the tree, shows that it is the squeezed trie, proves that the search is correct both for a whole key and for a prefix of one, and gives the insertion.

### The ideas

If all keys below a node share the next bit, testing that bit tells nothing, so a Patricia node exists only where the keys split, and it names the position of the split. A node with the number $t$ sends the keys whose bit $t$ is $0$ to the left and the others to the right, and the numbers grow along every path from the root. Programs often store a skip count in place of the number: the number of the node minus the number of its parent, with $0$ for the parent of the root. It tells how many bits the search passes over.

The skipped bits are never read, so the search ends at a leaf whose key agrees with the argument only at the tested positions. That is why the full keys are compared once at the end: the comparison checks every bit, including those that were skipped.

A search for a prefix is the same walk. For a prefix of length $n$ the walk goes on while the number of the node is at most $n$, and it stops at a node that tests beyond the prefix. All keys below that node agree on the first $n$ bits, so a single comparison with any leaf of its subtree decides.

### Definitions, results and proofs

The tree is defined by the set of keys alone, by splitting at the first position where the keys disagree.

**Definition C6.6.3.10 (Patricia tree).** Let $S$ be a set of $N\ge1$ distinct bit strings of the same length $n$; the Patricia tree of $S$ is a leaf holding the key if $N=1$, and if $N\ge2$ it is a branch node with the number $t$, the least position at which two keys of $S$ differ, whose left subtree is the Patricia tree of the keys of $S$ with bit $t$ equal to $0$ and whose right subtree is the Patricia tree of those with bit $t$ equal to $1$.

Node: 6.3-def-patricia · Lean: not yet stated

All keys of $S$ agree in the positions $1,\ldots,t-1$, so $t$ is the first position where a split can be made. Neither part is empty, because the two keys that differ at $t$ lie on different sides; hence every branch node has two children. The numbers grow along each path, since a part of $S$ agrees in more positions than $S$ does.

Take the six keys $10110100$, $00101110$, $10010011$, $01100101$, $10111001$, $00101001$. The first bit separates $\{00101110, 01100101, 00101001\}$ from $\{10110100, 10010011, 10111001\}$, so the root has the number $1$. In the left part, the second bit separates $01100101$ from the other two, so that node has the number $2$; the other two keys agree up to the bit $5$ and differ at the bit $6$, so their node has the number $6$. In the right part all keys agree on the bit $2$, and the bit $3$ separates $10010011$ from the other two, so that node has the number $3$; the last two agree up to the bit $4$ and differ at the bit $5$, so their node has the number $5$.

```text
1
|-- 0: 2
|       |-- 0: 6
|       |       |-- 0: 00101001
|       |       `-- 1: 00101110
|       `-- 1: 01100101
`-- 1: 3
        |-- 0: 10010011
        `-- 1: 5
                |-- 0: 10110100
                `-- 1: 10111001
```

The skip counts are $1$ for the root, $1$ for the node $2$, $4$ for the node $6$, $2$ for the node $3$ and $2$ for the node $5$. There are $5=6-1$ branch nodes. In the order of the keys above, the numbers of branch nodes on their paths are $3,3,2,2,3,3$, with sum $16$.

A small case shows a long skip. For $S=\{0000,0001,1111\}$ the first bit separates $1111$ from the others, so the root has the number $1$. The other two keys agree up to the bit $3$ and differ at the bit $4$, so their node has the number $4$ and the skip count $3$. The tree has $2=3-1$ branch nodes, and the search never looks at the bits $2$ and $3$.

The claim that Patricia is a squeezed trie, and that it has $N-1$ branch nodes, is the content of the next theorem.

**Theorem C6.6.3.11 (the squeezed trie).** The Patricia tree of $S$ is the binary trie of $S$ with every internal node that has one empty subtree deleted and its parent joined to its child, with each remaining node numbered by its level plus one, and it has $N-1$ branch nodes.

Node: 6.3-thm-patricia-nodes · Lean: not yet stated

The trie has a node at every shared prefix, and the nodes with one empty subtree are the prefixes after which all keys have the same next bit. These are the nodes that Patricia drops.

For the example $S=\{0000,0001,1111\}$ the trie has four internal nodes, for the prefixes $\varepsilon$, $0$, $00$, $000$. The prefixes $0$ and $00$ have one empty subtree each; deleting them leaves the nodes at the levels $0$ and $3$, numbered $1$ and $4$, which is the tree above. For the six keys of the first example the trie has $10$ internal nodes, for the prefixes $\varepsilon$, $0$, $00$, $001$, $0010$, $00101$, $1$, $10$, $101$, $1011$. The prefixes $\varepsilon$, $0$, $00101$, $10$ and $1011$ split their keys and give the Patricia nodes $1$, $2$, $6$, $3$ and $5$. The prefixes $00$, $001$, $0010$, $1$ and $101$ have one empty subtree each and are deleted, so $10-5=5$ nodes are deleted and $5=6-1$ remain.

The proof has two parts: induction on $N$, comparing the root of the Patricia tree with the first node of the trie where the keys split, and then a count of the nodes of a binary tree in which every branch node has two children.

*Proof.* For $N=1$ both trees are a leaf. Let $N\ge2$, and let $t$ be the least position where two keys of $S$ differ. The keys of $S$ agree in the positions $1,\ldots,t-1$, so the trie nodes of the levels $0,\ldots,t-2$ each have exactly one non-empty subtree, and the trie node of the level $t-1$ has two non-empty subtrees, one for each value of the bit $t$. The first $t-1$ nodes are deleted by the rule, and the node at the level $t-1$ remains, with the number $t$. Its two subtrees are the tries of the two parts of $S$, which are the sets of the definition, and by induction each subtree becomes the Patricia tree of its part. So the squeezed trie is the Patricia tree.

Now count. In the Patricia tree every branch node has two children. If there are $p$ branch nodes, there are $2p$ children, and every node except the root is a child, so $p+L-1=2p$, where $L$ is the number of leaves. Hence $L=p+1$, and $L=N$ gives $p=N-1$. $\square$

Next comes the question that the skipped bits raise: if most bits are never read, why is the search right? The answer covers prefixes as well as whole keys.

**Theorem C6.6.3.12 (correctness of the search).** For a bit string $K$ of length $m\le n$, the walk that goes from the root while the number of the node is at most $m$, takes the child given by the bit of $K$ at the number of the node, and then compares the first $m$ bits of the leftmost leaf below the stopping node with $K$, answers "yes" if and only if some key of $S$ begins with $K$.

Node: 6.3-thm-patricia-search · Lean: not yet stated

For $m=n$ the answer is "yes" if and only if $K\in S$, and then every node has a number at most $n$, so the walk ends at a leaf. For $m<n$ the same walk answers a question about a prefix.

In the tree of the first example, take $K=1011$ with $m=4$. The root has the number $1\le4$ and the bit $1$ of $K$ is $1$, so the walk goes right. The node $3$ has the number $3\le4$ and the bit $3$ of $K$ is $1$, so it goes right again. The node $5$ has the number $5>4$, so the walk stops. The leftmost leaf below is $10110100$, whose first four bits are $1011$, so the answer is "yes", and indeed both keys below the node $5$ begin with $1011$. Now take $K=1100$. The root sends the walk right, and at the node $3$ the bit $3$ of $K$ is $0$, so the walk goes left to the leaf $10010011$. Its first four bits are $1001$, not $1100$, so the answer is "no", and no key begins with $1100$.

One direction of the proof is immediate, since the comparison is made with a key of $S$. For the other, follow a key $X$ that begins with $K$ and show that the walk stays on the path of $X$.

*Proof.* If the answer is "yes", the leaf compared holds a key that begins with $K$. Conversely, let $X\in S$ begin with $K$. The claim is that every node that the walk visits has $X$ in its subtree. This is true for the root. Let the walk be at a node $v$ with $X$ below it, and let the number of $v$ be $t\le m$. The bit $t$ of $K$ is the bit $t$ of $X$, because $t\le m$ and $X$ begins with $K$, so the walk takes the child that contains $X$. The walk stops at a leaf, which is then $X$ and the answer is "yes", or at a node $w$ with the number $t_w>m$. All the keys below $w$ agree in the positions $1,\ldots,t_w-1$, and $t_w-1\ge m$, so they all agree with $X$ in the first $m$ positions, and so does the leftmost leaf. Hence the answer is "yes". $\square$

### Algorithms and programs

The theorem is the correctness proof of the search, which can now be written as a loop.

**Algorithm C6.6.3.13 (search in a Patricia tree).** Input: a Patricia tree and a bit string $K=a_1\cdots a_m$ with $m\le n$. Output: "yes" if a key of the tree begins with $K$, "no" otherwise.

Node: 6.3-alg-patricia-search · Lean: not yet stated

Descend by the bits at the numbers of the nodes while the numbers are at most $m$, then take any leaf below and compare once.

```text
function patricia_search(K, root):
    x <- root
    while x is a branch node and num[x] <= m:
        x <- (left[x] if a_{num[x]} = 0 else right[x])   // one bit read
    while x is a branch node:
        x <- left[x]                                    // any leaf will do
    return (first m bits of key[x] = K)
```

The invariant of the first loop is the claim in the proof of the theorem: if some key begins with $K$, every such key lies in the subtree of $x$. After the first loop all keys of the subtree agree in the first $m$ positions, so one comparison is enough. Each pass of either loop goes from a node to a child of it, and the tree is finite, so both loops stop.

The run below uses the tree of the first example. It includes whole keys, prefixes that end before a node, a failing prefix, and the prefix of length $1$, which stops after one bit.

| argument | nodes passed | bits read | leaf compared | answer |
|---|---|---|---|---|
| $10111001$ | $1$, $3$, $5$ | $a_1=1$, $a_3=1$, $a_5=1$ | $10111001$ | yes |
| $1011$ | $1$, $3$, stop at $5$ | $a_1$, $a_3$ | $10110100$ | yes |
| $0111$ | $1$, $2$ | $a_1=0$, $a_2=1$ | $01100101$ | no |
| $0010$ | $1$, $2$, stop at $6$ | $a_1$, $a_2$ | $00101001$ | yes |
| $1100$ | $1$, $3$ | $a_1=1$, $a_3=0$ | $10010011$ | no |
| $1$ | $1$, stop at $3$ | $a_1$ | $10010011$ | yes |

The search reads one bit at each branch node on the path and compares keys once. For a whole key, the number of bits read is the number of branch nodes on its path, so the mean over the six keys of the first example is $\frac{16}6\approx2.67$. For comparison, the same keys cost $\frac{27}6=4.5$ digit inspections in the binary trie, and $\frac86\approx1.33$ bit reads in the digital search tree of the first order of the previous file, which also makes one equality test more than the bits read. Patricia reads more bits than the digital search tree but fewer than the trie, and it makes only one comparison.

Insertion has to find where the new key first departs from the keys already there.

**Algorithm C6.6.3.14 (insertion in a Patricia tree).** Input: a Patricia tree of $S$ and a key $K\notin S$ of the length $n$. Output: the Patricia tree of $S\cup\{K\}$.

Node: 6.3-alg-patricia-insert · Lean: not yet stated

Search for $K$ as a whole key and reach a leaf with a key $K'$. The first position $t$ where $K$ and $K'$ differ is the number of the new node. Walk down again to the place where this number fits, and put there a new branch node with the leaf of $K$ on one side and the old subtree on the other.

```text
function patricia_insert(K, root):
    if root is empty:
        return leaf(K)
    x <- root
    while x is a branch node:
        x <- (left[x] if a_{num[x]} = 0 else right[x])
    K' <- key[x]
    t <- the least position where K and K' differ
    p <- null;  x <- root
    while x is a branch node and num[x] < t:
        p <- x
        x <- (left[x] if a_{num[x]} = 0 else right[x])
    v <- new branch node with num[v] = t
    if a_t = 0:  left[v] <- leaf(K);  right[v] <- x
    else:        right[v] <- leaf(K); left[v] <- x
    attach v at the place of x under p (or make v the root if p is null)
    return root
```

The invariant is that the second walk follows the path of the first while the numbers are below $t$: at such a node the keys $K$ and $K'$ agree at the tested position, so the first walk went the same way. The second walk cannot meet a node with the number exactly $t$, for the first walk would have taken the side of $K$ there and reached a $K'$ whose bit $t$ equals that of $K$. So it stops at a node $x$ whose number exceeds $t$, or at a leaf. Then $K'$ is below $x$, all keys below $x$ agree with $K'$ in the positions up to $t$, hence with $K$ in the positions $1,\ldots,t-1$, and they all have the same bit $t$, the opposite of that of $K$. The new node therefore has the right two sides, and the numbers still grow along the paths.

To see the algorithm at work, insert the six keys of the first example in the order given. The key $10110100$ is the first leaf. The key $00101110$ reaches that leaf, and the first difference is at the bit $1$, so the tree is the node $1$ with $00101110$ on the left and $10110100$ on the right. The key $10010011$ goes right to the leaf $10110100$, and the first difference is at the bit $3$; the second walk passes the node $1$, whose number is below $3$, and stops at the leaf, so the new node $3$ has $10010011$ on the left, since its bit $3$ is $0$, and $10110100$ on the right. The key $01100101$ goes left to the leaf $00101110$, with the first difference at the bit $2$, and the new node $2$ replaces that leaf, with $00101110$ on the left and $01100101$ on the right. The key $10111001$ goes right, then by $a_3=1$ right to the leaf $10110100$, with the first difference at the bit $5$. The node $3$ has a number below $5$, so the new node $5$ replaces the leaf, with $10110100$ on the left and $10111001$ on the right. The key $00101001$ goes left, then by $a_2=0$ left to $00101110$, with the first difference at the bit $6$, and the new node $6$ replaces the leaf, with $00101001$ on the left and $00101110$ on the right. The result is the tree of the first example, and any other order of the same keys gives the same tree, because the definition depends on the set alone.

The insertion makes two walks of at most the depth of the tree and one comparison of two keys to find $t$. It adds one leaf and one branch node, so the tree keeps its $N-1$ branch nodes. If the nodes store skip counts and not numbers, the walk adds the skips to recover the numbers, and the cost is the same.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The Lean file for this section does not cover Patricia. The tree, the theorems about it and the algorithms of this file have no Lean statement, so the checks above are the hand runs and the proofs given here.

### Notes and history

D. R. Morrison named the method Patricia in 1968, for a Practical Algorithm To Retrieve Information Coded In Alphanumeric. The method of the skip counts was found independently by G. Gwehenberger in the same year. The tree is the base of the radix trees that are used for the routing of packets in a network, with the number of the node as the bit to test.
