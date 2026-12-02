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

A binary trie has nodes with one empty subtree wherever two keys share a long prefix. Each such node reads one bit and decides nothing. Patricia removes these nodes. Each branch node stores the position of the bit that it tests, and the search jumps from one tested position to the next. The tree has $N$ leaves and exactly $N-1$ branch nodes, so the space is that of a digital search tree, and the keys sit in the leaves as in a trie. This part defines the tree, proves that it is the squeezed trie, proves that the search is correct for a whole key and for a prefix of a key, and gives the insertion.

### The ideas

**Skip what cannot decide.** If all keys below a node share the next bit, the bit tells nothing. The node of Patricia is made only where the keys split, and it names the bit of the split.

**The name of the node is a bit position.** A node with the number $t$ sends the keys whose bit $t$ is $0$ to the left and the others to the right. The numbers grow along every path from the root. The skip count of a node is its number minus the number of its parent, with $0$ for the parent of the root. Programs often store the skip count, which tells how many bits the search passes over.

**The test of a whole key is made once.** The bits skipped are not read, so the search ends at a leaf whose key agrees with the argument only at the tested positions. One comparison of the full keys at the end checks all the bits.

**A prefix is a search too.** A search for a prefix of length $n$ goes on while the number of the node is at most $n$. It stops at a node that tests beyond the prefix. All keys below agree on the first $n$ bits, so a single comparison with any leaf of that subtree decides.

### Definitions, results and proofs

**Definition C6.6.3.10 (Patricia tree).** Let $S$ be a set of $N\ge1$ distinct bit strings of the same length $n$; the Patricia tree of $S$ is a leaf holding the key if $N=1$, and if $N\ge2$ it is a branch node with the number $t$, the least position at which two keys of $S$ differ, whose left subtree is the Patricia tree of the keys of $S$ with bit $t$ equal to $0$ and whose right subtree is the Patricia tree of those with bit $t$ equal to $1$.

Node: 6.3-def-patricia · Lean: not yet stated

*Explanation.* All keys of $S$ agree in the positions $1,\ldots,t-1$, so the number $t$ is the first position where the split can be made. Both parts are not empty, because the two keys that differ at $t$ lie on different sides. So every branch node has two children, and the numbers grow along each path, since a part of $S$ agrees in more positions than $S$ does.

*Example.* Take the six keys $10110100$, $00101110$, $10010011$, $01100101$, $10111001$, $00101001$. The first bit separates $\{00101110, 01100101, 00101001\}$ from $\{10110100, 10010011, 10111001\}$, so the root has the number $1$. In the left part, the second bit separates $01100101$ from the other two, so that node has the number $2$. The other two keys agree up to the bit $5$ and differ at the bit $6$, so their node has the number $6$. In the right part all agree on the bit $2$, and the bit $3$ separates $10010011$ from the other two, so that node has the number $3$. The last two agree up to the bit $4$ and differ at the bit $5$, so their node has the number $5$.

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

The skip counts are $1$ for the root, $1$ for the node $2$, $4$ for the node $6$, $2$ for the node $3$ and $2$ for the node $5$. There are $5=6-1$ branch nodes. The number of branch nodes on the path of a key, in the order of the keys of the example, is $3,3,2,2,3,3$, and their sum is $16$.

*Example.* Take $S=\{0000,0001,1111\}$. The first bit separates $1111$ from the others, so the root has the number $1$. The other two keys agree up to the bit $3$ and differ at the bit $4$, so their node has the number $4$ and the skip count $3$. The tree has $2=3-1$ branch nodes.

**Theorem C6.6.3.11 (the squeezed trie).** The Patricia tree of $S$ is the binary trie of $S$ with every internal node that has one empty subtree deleted and its parent joined to its child, with each remaining node numbered by its level plus one, and it has $N-1$ branch nodes.

Node: 6.3-thm-patricia-nodes · Lean: not yet stated

*Explanation.* The trie has a node at every shared prefix. The nodes that have one empty subtree are the prefixes after which all keys have the same next bit. The theorem says that these are the nodes that Patricia drops.

*Proof plan.* Induction on $N$, comparing the root of the Patricia tree with the first branch node on the way down in the trie. Then count the branch nodes in a binary tree in which every branch node has two children.

*Example.* The second example above has the trie of the four internal nodes for the prefixes $\varepsilon$, $0$, $00$, $000$. The prefixes $0$ and $00$ have one empty subtree each. Deleting them leaves the nodes at the levels $0$ and $3$, numbered $1$ and $4$. This is the Patricia tree of the example.

*Example.* For the first six keys the trie has $10$ internal nodes, for the prefixes $\varepsilon$, $0$, $00$, $001$, $0010$, $00101$, $1$, $10$, $101$, $1011$. The prefixes $\varepsilon$, $0$, $00101$, $10$ and $1011$ split their keys and give the Patricia nodes $1$, $2$, $6$, $3$ and $5$. The prefixes $00$, $001$, $0010$, $1$ and $101$ have one empty subtree each and are deleted. So $10-5=5$ nodes are deleted and $5=6-1$ remain.

*Proof.* For $N=1$ both trees are a leaf. Let $N\ge2$. Let $t$ be the least position where two keys of $S$ differ. The keys of $S$ agree in the positions $1,\ldots,t-1$, so the trie nodes of the levels $0,\ldots,t-2$ each have exactly one non-empty subtree, and the trie node of the level $t-1$ has two non-empty subtrees, one for each value of the bit $t$. The first $t-1$ nodes are deleted by the rule, and the node at the level $t-1$ remains, with the number $t$. Its two subtrees are the tries of the two parts of $S$, which are the sets of the definition. By induction, each subtree becomes the Patricia tree of its part. So the squeezed trie is the Patricia tree.

Count the nodes. In the Patricia tree every branch node has two children. If there are $p$ branch nodes, there are $2p$ children, and every node except the root is a child, so $p+L-1=2p$, where $L$ is the number of leaves. So $L=p+1$, and $L=N$ gives $p=N-1$. $\square$

**Theorem C6.6.3.12 (correctness of the search).** For a bit string $K$ of length $m\le n$, the walk that goes from the root while the number of the node is at most $m$, takes the child given by the bit of $K$ at the number of the node, and then compares the first $m$ bits of the leftmost leaf below the stopping node with $K$, answers "yes" if and only if some key of $S$ begins with $K$.

Node: 6.3-thm-patricia-search · Lean: not yet stated

*Explanation.* For $m=n$ the answer is "yes" if and only if $K\in S$, and all nodes have a number at most $n$, so the walk ends at a leaf. For $m<n$ the same walk answers a question about a prefix.

*Proof plan.* One direction is trivial, since the comparison is made with a key of $S$. For the other direction, follow a key $X$ that begins with $K$ and show that the walk follows the path of $X$.

*Example.* In the tree of the first example, take $K=1011$ with $m=4$. The root has the number $1\le4$ and the bit $1$ of $K$ is $1$, so the walk goes right. The node $3$ has the number $3\le4$ and the bit $3$ of $K$ is $1$, so it goes right. The node $5$ has the number $5>4$, so the walk stops. The leftmost leaf below is $10110100$, and its first four bits are $1011$, so the answer is "yes". Both keys below the node $5$ begin with $1011$.

*Example.* Take $K=1100$. The root sends the walk right. At the node $3$ the bit $3$ of $K$ is $0$, so the walk goes left to the leaf $10010011$. Its first four bits are $1001$, not $1100$, so the answer is "no". No key begins with $1100$.

*Proof.* If the answer is "yes", the leaf compared holds a key that begins with $K$. Conversely, let $X\in S$ begin with $K$. Claim: every node that the walk visits has $X$ in its subtree. This is true for the root. Let the walk be at a node $v$ with $X$ below it, with the number $t\le m$. The bit $t$ of $K$ is the bit $t$ of $X$, since $t\le m$ and $X$ begins with $K$. So the walk takes the child that contains $X$. The walk stops at a leaf, which is then $X$ and the answer is "yes", or at a node $w$ with the number $t_w>m$. All the keys below $w$ agree in the positions $1,\ldots,t_w-1$, and $t_w-1\ge m$, so they all agree with $X$ in the first $m$ positions, and so does the leftmost leaf. Hence the answer is "yes". $\square$

### Algorithms and programs

**Algorithm C6.6.3.13 (search in a Patricia tree).** Input: a Patricia tree and a bit string $K=a_1\cdots a_m$ with $m\le n$. Output: "yes" if a key of the tree begins with $K$, "no" otherwise.

Node: 6.3-alg-patricia-search · Lean: not yet stated

*The idea.* Descend by the bits at the numbers of the nodes while the numbers are at most $m$. Then take any leaf below and compare once.

*The steps.*

```text
function patricia_search(K, root):
    x <- root
    while x is a branch node and num[x] <= m:
        x <- (left[x] if a_{num[x]} = 0 else right[x])   // one bit read
    while x is a branch node:
        x <- left[x]                                    // any leaf will do
    return (first m bits of key[x] = K)
```

*Invariant.* At the head of the first loop, every key that begins with $K$ lies in the subtree of $x$ if some key does. This is the claim of the proof of the theorem. After the first loop all keys of the subtree agree in the first $m$ positions, so one comparison is enough.

*Termination.* The first loop passes from a node to a child, and the second loop does the same, and the tree is finite.

*A worked run.* Use the tree of the first example.

| argument | nodes passed | bits read | leaf compared | answer |
|---|---|---|---|---|
| $10111001$ | $1$, $3$, $5$ | $a_1=1$, $a_3=1$, $a_5=1$ | $10111001$ | yes |
| $1011$ | $1$, $3$, stop at $5$ | $a_1$, $a_3$ | $10110100$ | yes |
| $0111$ | $1$, $2$ | $a_1=0$, $a_2=1$ | $01100101$ | no |
| $0010$ | $1$, $2$, stop at $6$ | $a_1$, $a_2$ | $00101001$ | yes |
| $1100$ | $1$, $3$ | $a_1=1$, $a_3=0$ | $10010011$ | no |
| $1$ | $1$, stop at $3$ | $a_1$ | $10010011$ | yes |

*Cost.* The search reads one bit at each branch node on the path and compares the keys once. For a whole key, the number of bits read is the number of branch nodes on its path. In the first example the mean over the six keys is $\frac{16}6\approx2.67$. The same keys cost $\frac{27}6=4.5$ digit inspections in the binary trie, and $\frac86\approx1.33$ bit reads in the digital search tree of the first order of the previous file, which also makes one equality test more than the bits read.

**Algorithm C6.6.3.14 (insertion in a Patricia tree).** Input: a Patricia tree of $S$ and a key $K\notin S$ of the length $n$. Output: the Patricia tree of $S\cup\{K\}$.

Node: 6.3-alg-patricia-insert · Lean: not yet stated

*The idea.* Search for $K$ as a whole key and reach a leaf with a key $K'$. The first position $t$ where $K$ and $K'$ differ is the number of the new node. Find where in the tree this number fits, and put a new branch node with the leaf of $K$ on one side and the old subtree on the other.

*The steps.*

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

*Invariant.* The second walk follows the same path as the first one while the numbers are below $t$. At a node with a number below $t$, the keys $K$ and $K'$ agree at that position, so the first walk went the same way. A node on the path cannot have the number $t$, because then its child on the side of $K$ would contain $K'$ with the bit $t$ equal to that of $K$. At the node $x$ where the walk stops, $K'$ is below $x$ and all keys below $x$ agree with $K'$ in the positions up to $t$, and so with $K$ in the positions $1,\ldots,t-1$, and they all have the same bit $t$, the opposite of that of $K$. So the new node has the right two sides, and the numbers still grow along the paths.

*A worked run.* Insert the six keys of the first example in the order given. The key $10110100$ is the first leaf. The key $00101110$ reaches that leaf, and the first difference is at the bit $1$, so the tree is the node $1$ with $00101110$ on the left and $10110100$ on the right. The key $10010011$ goes right to the leaf $10110100$, and the first difference is at the bit $3$. The walk from the root passes the node $1$, whose number is below $3$, and stops at the leaf. The new node $3$ has $10010011$ on the left, since its bit $3$ is $0$, and $10110100$ on the right. The key $01100101$ goes left to the leaf $00101110$, with the first difference at the bit $2$. The new node $2$ replaces that leaf, with $00101110$ on the left and $01100101$ on the right. The key $10111001$ goes right, then by $a_3=1$ right to the leaf $10110100$, with the first difference at the bit $5$. The node $3$ has a number below $5$, so the new node $5$ replaces the leaf, with $10110100$ on the left and $10111001$ on the right. The key $00101001$ goes left, then by $a_2=0$ left to $00101110$, with the first difference at the bit $6$. The new node $6$ replaces the leaf, with $00101001$ on the left and $00101110$ on the right. The result is the tree of the first example. Building the same set in other orders gives the same tree, because the tree is defined by the set.

*Cost.* The insertion makes two walks of at most the depth of the tree, and one comparison of two keys to find $t$. It makes one new leaf and one new branch node, so the tree keeps its $N-1$ branch nodes. If the nodes store skip counts and not numbers, the walk adds the skips to recover the numbers, and the cost is the same.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The file `TAOCP/V3/S6_3.lean` of tamnd/taocp-lean at main (commit 978c0ec) leaves out Patricia. The Patricia tree and its theorems are not stated in Lean yet.

### Notes and history

D. R. Morrison named the method Patricia in 1968, for a Practical Algorithm To Retrieve Information Coded In Alphanumeric. The method of the skip counts was found independently by G. Gwehenberger in the same year. The tree is the base of the radix trees that are used for the routing of packets in a network, with the number of the node as the bit to test.
