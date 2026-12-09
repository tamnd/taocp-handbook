---
title: Solutions to Chapter 7
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 7: Linked memory and pointers

### Section 7.1: Pointers and nodes

**Exercise 7.1-1.** Follow the links: $\text{LINK}(40) = M[41] = 44$ and $\text{LINK}(44) = M[45] = 0$. The chain is $40, 44, \Lambda$, of length $2$, with the items $5, 8$.

**Exercise 7.1-2.** The node has the words $a, a+1, a+2$, and by the lemma on overlap a node of size $3$ at $b \ne a$ overlaps it if and only if $|a - b| < 3$. So $b \in \{a-2, a-1, a+1, a+2\}$, with $b \ge 1$.

**Exercise 7.1-3.** Two node addresses $s + jk$ and $s + j'k$ with $j < j'$ differ by $(j' - j)k \ge k$, so by the lemma on overlap the nodes do not overlap.

**Exercise 7.1-4.** The first repeat is $p_3 = p_1 = 52$, so $i = 1$, $j = 3$ and the period is $j - i = 2$. The chain visits the three pointers $50, 52, 54$.

**Exercise 7.1-5.** Link all the node addresses in a row. Take the $N$ node addresses $a_1, \dots, a_N$ with $\text{LINK}(a_k) = a_{k+1}$ for $k < N$ and $\text{LINK}(a_N) = \Lambda$. The chain from $a_1$ is a proper list of length $N$. For case (b), change only $\text{LINK}(a_N)$ to $a_1$. The chain $p_0 = a_1, \dots, p_{N-1} = a_N, p_N = a_1$ has $p_0 = p_N$, so $i = 0$ and $j = N$.

**Exercise 7.1-6.** The choice of $j$ as the first repeat makes the earlier pointers distinct. If two of $p_0, \dots, p_{j-1}$ were equal, the later of the two would be a repeat at an index below $j$. So $p_0, \dots, p_{j-1}$ are distinct, and $i$ is unique. The tail is $p_0, \dots, p_{i-1}$, of length $i$, and the cycle is $p_i, \dots, p_{j-1}$, of length $j - i$.

**Exercise 7.1-7.** Each pass costs $5u$ and the rest $6u$, so the time is $5n + 6$, which is $6u, 11u, 56u, 506u$ for $n = 0, 1, 10, 100$.

**Exercise 7.1-8.** Put `ENT2 0` before the loop and `INC2 1` after the `ADD`. Each is $1u$. The time is $5n + 6 + 1 + n = 6n + 7$. For $n = 0$ the program runs `ENT2 0` and stops at `J1Z`, so the time is $6 + 1 = 7 = 6 \cdot 0 + 7$.

**Exercise 7.1-9.** Induction on $k$ carries the invariant from pass to pass. Claim: at the $k$-th arrival at LOOP ($k = 1, \dots, n$), $\text{rI1} = a_k$ and $\text{rA} = x_1 + \dots + x_{k-1}$. For $k = 1$, $\text{rI1} = \text{HEAD} = a_1$ and $\text{rA} = 0$, the empty sum. If the claim holds for $k$, the pass adds $x_k$ to give $x_1 + \dots + x_k$ and loads $\text{rI1} = \text{LINK}(a_k) = a_{k+1}$, so the claim holds for $k + 1$ when $k < n$. After the pass $k = n$, $\text{rI1} = \text{LINK}(a_n) = \Lambda$, J1NZ does not jump, and $\text{rA} = x_1 + \dots + x_n$.

**Exercise 7.1-10.** Look one node ahead and stop when the link is null.

```
        LD1   HEAD
LOOP    LD2   1,1
        J2Z   DONE
        ENT1  0,2
        JMP   LOOP
DONE    NOP
```

The invariant at LOOP is that $\text{rI1} = a_k$ for some $k \le n$. Each pass but the last costs $2 + 1 + 1 + 1 = 5u$, and the last pass costs $2 + 1 = 3u$ and leaves $\text{rI1} = a_n$. The time is $2 + 5(n - 1) + 3 = 5n$, not counting the NOP. For $n = 1$ the time is $5u$.

**Exercise 7.1-11.** In each pass `ADD 0,1` reads $\text{INFO}$ and `LD1 1,1` reads $\text{LINK}$, so $n$ passes make $2n$ reads of data. An array sum reads one word per item, so $n$ reads. A list gains the freedom to grow, to insert and to delete a node in a time that does not depend on the length, with no move of the other items.

**Exercise 7.1-12.** The idea is that the fast pointer gains one node on the slow one at every move, so inside a cycle the gap between them grows until it is a multiple of the cycle length. After $s$ moves of the slow pointer the two are at $p_s$ and $p_{2s}$. In a proper list the fast pointer reaches $\Lambda$ and the walk stops, and they never meet before: $p_s = p_{2s}$ with $s > 0$ would be a repeat, but the pointers of a proper list are distinct. In case (b) let $i$ be the length of the tail and $\lambda = j - i$ the length of the cycle. For $0 < s < i$ the pointer $p_s$ lies on the tail, and $p_{2s}$ is a different node of the tail or lies in the cycle, so they differ. For $s \ge i$ both pointers are in the cycle, and the fast one is $s$ steps ahead of the slow one, modulo $\lambda$, so they meet when $\lambda \mid s$. The least $s \ge \max(i, 1)$ with $\lambda \mid s$ is $\lambda = j$ if $i = 0$. If $i > 0$ it is less than $i + \lambda = j$, since one of the $\lambda$ consecutive numbers $i, \dots, i + \lambda - 1$ is a multiple of $\lambda$. So the meeting occurs after at most $j$ moves of the slow pointer.

### Section 7.2: Lists

**Exercise 7.2-1.** The memory has $\text{head} = 20$ and $20 \to 24 \to 12 \to 16 \to \Lambda$ with the items $7, 5, 3, 9$: $(20: 7, 24)$, $(24: 5, 12)$, $(12: 3, 16)$, $(16: 9, 0)$.

**Exercise 7.2-2.** There is no node $p$, so the insertion after $p$ does not apply. The insertion at the front is: $\text{INFO}(q) \leftarrow x$, $\text{LINK}(q) \leftarrow \text{head}$, $\text{head} \leftarrow q$. With $\text{head} = \Lambda$ it gives $\text{LINK}(q) = \Lambda$ and a list of one node.

**Exercise 7.2-3.** The algorithm writes only $\text{LINK}(p)$. With $p = a_i$ and $r = a_{i+1}$, $\text{LINK}(r)$ keeps the value $a_{i+2}$, and a program that holds $r$ may read it. The chain from $\text{head}$ is now $a_1, \dots, a_i, a_{i+2}, \dots, a_n$, and since the $a_k$ were distinct it does not contain $r$.

**Exercise 7.2-4.**

| pass $k$ | $p$ | $r$ | $q$ | action of the pass |
|---|---|---|---|---|
| 0 | 60 | $\Lambda$ | | start |
| 1 | 62 | 60 | 62 | $\text{LINK}(60) \leftarrow 0$ |
| 2 | 64 | 62 | 64 | $\text{LINK}(62) \leftarrow 60$ |
| 3 | $\Lambda$ | 64 | $\Lambda$ | $\text{LINK}(64) \leftarrow 62$ |

The new head is $64$ and the chain is $64, 62, 60$ with the items $3, 2, 1$. The link words are $M[61] = 0$, $M[63] = 60$ and $M[65] = 62$.

**Exercise 7.2-5.** The idea is that a reversal turns every link, so a second reversal turns each one back. The first reversal gives a list with the nodes $a_n, \dots, a_1$ in this order, that is, $\text{LINK}(a_{k+1}) = a_k$ for $k \ge 1$ and $\text{LINK}(a_1) = \Lambda$. The theorem applied to this list gives the nodes in the order $a_1, \dots, a_n$, and the second reversal writes $\text{LINK}(a_k) = a_{k+1}$ for $k < n$ and $\text{LINK}(a_n) = \Lambda$. These are the original links. The items are never written.

**Exercise 7.2-6.** Each pass writes the link of its node $p$ only. Claim: after $k$ passes only the links of $a_1, \dots, a_k$ were written. For $k = 0$ this is clear. By the theorem on reversal, pass $k + 1$ has $p = a_{k+1}$, so it writes $\text{LINK}(a_{k+1})$ and nothing else. Hence after $k$ passes $a_{k+1}$ was not written, and neither were $a_{k+2}, \dots, a_n$, which keep their first links.

**Exercise 7.2-7.** Both insertions write $\text{LINK}(36) \leftarrow \text{LINK}(34) = 30$ and $\text{LINK}(34) \leftarrow 36$, and differ only in $t$. In the front insertion $t = 34$ stays, so the first node is $\text{LINK}(34) = 36$ and the last is $34$. The back insertion sets $t \leftarrow 36$, so the first node is $\text{LINK}(36) = 30$ and the last is $36$.

**Exercise 7.2-8.** The back insertion sets $\text{LINK}(q) \leftarrow \text{LINK}(t)$, which is the old first node $a_1$, then $\text{LINK}(t) \leftarrow q$, then $t \leftarrow q$. The new $t$ is $q$, and $\text{LINK}(q) = a_1$. So $q$ is the last node and $a_1$ is still the first: the old nodes keep their order, and $q$ is after $a_n$ and before $a_1$ in the cycle.

**Exercise 7.2-9.** The program must walk to the last node of the first list, which takes $n - 1$ steps for $n$ nodes, and then one write joins it to the head of the second list. The cost grows with $n$, where the splice does not.

**Exercise 7.2-10.** If $\text{LINK}(t) = t$ ($n = 1$), set $t \leftarrow \Lambda$. Otherwise set $f \leftarrow \text{LINK}(t)$ and $\text{LINK}(t) \leftarrow \text{LINK}(f)$. In the second case the node $f$ is out of the cycle, and the new first node is the old second.

**Exercise 7.2-11.** The insertion gives $\text{LLINK}(56) = 50$, $\text{RLINK}(56) = \text{RLINK}(50) = 52$, $\text{LLINK}(52) = 56$ and $\text{RLINK}(50) = 56$. The links of the list $50, 56, 52, 54$ are: $\text{RLINK}(50) = 56$, $\text{RLINK}(56) = 52$, $\text{RLINK}(52) = 54$, $\text{RLINK}(54) = 50$, $\text{LLINK}(50) = 54$, $\text{LLINK}(54) = 52$, $\text{LLINK}(52) = 56$ and $\text{LLINK}(56) = 50$. That is eight links for four nodes, two for each node.

**Exercise 7.2-12.** In the empty list, $\text{RLINK}(h) = \text{LLINK}(h) = h$. With $p = h$ the lines give $\text{LLINK}(q) = h$ and $\text{RLINK}(q) = h$, then $\text{LLINK}(\text{RLINK}(h)) = \text{LLINK}(h) \leftarrow q$ and $\text{RLINK}(h) \leftarrow q$. Now $\text{RLINK}(h) = \text{LLINK}(h) = q$ and $\text{RLINK}(q) = \text{LLINK}(q) = h$. The law holds for $h$ and for $q$: $\text{LLINK}(\text{RLINK}(h)) = \text{LLINK}(q) = h$ and $\text{RLINK}(\text{LLINK}(q)) = \text{RLINK}(h) = q$.

**Exercise 7.2-13.** Inserting to the left of $p$ is inserting to the right of its left neighbour. The lines are $\text{RLINK}(q) \leftarrow p$, $\text{LLINK}(q) \leftarrow \text{LLINK}(p)$, $\text{RLINK}(\text{LLINK}(p)) \leftarrow q$, $\text{LLINK}(p) \leftarrow q$. Lines 2 and 3 read $\text{LLINK}(p)$, so both come before line 4. Put $l = \text{LLINK}(p)$ before the operation. They write $\text{RLINK}(q) = p$, $\text{LLINK}(q) = l$, $\text{RLINK}(l) = q$ and $\text{LLINK}(p) = q$. The insertion to the right of $l$ writes $\text{LLINK}(q) = l$, $\text{RLINK}(q) = \text{RLINK}(l) = p$, $\text{LLINK}(\text{RLINK}(l)) = \text{LLINK}(p) = q$ and $\text{RLINK}(l) = q$. Here $\text{RLINK}(l) = p$ because the law holds before the operation. So these are the same four writes, the new list is the same, and the theorem on the right insertion, applied to the node $l$ of the list, shows that the law holds.

**Exercise 7.2-14.** Let $h$ have the nodes $a_1, \dots, a_n$ with $n \ge 1$. The lines set $\text{RLINK}(a_n) \leftarrow a_1$ and $\text{LLINK}(a_1) \leftarrow a_n$. The nodes $a_1, \dots, a_n$ now form a headerless circular list, and the law holds for them. For $h$ itself it fails: $\text{LLINK}(\text{RLINK}(h)) = \text{LLINK}(a_1) = a_n \ne h$. The header is cut out and keeps its old links.

**Exercise 7.2-15.** Doubly linked insertion takes at most $2$ reads and $4$ writes, and deletion of a given node at most $4$ reads and $2$ writes. Singly linked insertion after a given node takes $1$ read and $3$ writes, and deletion after a given node takes $2$ reads and $1$ write. But to delete a given node $x$ from a singly linked list, the program needs the node before it, and finding it costs a walk of up to $n - 1$ steps. The doubly linked deletion has no walk.

**Exercise 7.2-16.** Swapping the two links of a node exchanges its neighbours, so swap them in each of the $n + 1$ nodes, header included. After the swap, $\text{RLINK}'(a_i) = \text{LLINK}(a_i) = a_{i-1}$ and $\text{LLINK}'(a_i) = a_{i+1}$ (with the header at the two ends), so $\text{RLINK}'$ lists the nodes in the order $a_n, \dots, a_1$. The law holds, since it is symmetric in the two links. The cost is $2$ reads and $2$ writes for each node, so $4(n + 1)$ accesses.

**Exercise 7.2-17.** The exclusive or is its own inverse. Let the word of $x$ be $w = L \oplus R$. If a program knows $L$, then $w \oplus L = R \oplus (L \oplus L) = R$, so it finds the other neighbour. A program with only the address of $x$ knows $w$ and not $L$ or $R$, and many pairs have the same exclusive or, so it cannot tell the neighbours. To walk, it keeps the previous and the current node, and the next node is the current word exclusive or the previous node. At the ends the missing neighbour is stored as $0$.

**Exercise 7.2-18.** Put 3 on the node $70$: $\text{LINK}(70) = 70$ and $t = 70$. Put 4 on $72$: $\text{LINK}(72) = \text{LINK}(70) = 70$, $\text{LINK}(70) = 72$, $t = 72$. Now the first node is $\text{LINK}(72) = 70$ with the item $3$. Get: $f = 70$, the item $3$ is the result, and $\text{LINK}(72) \leftarrow \text{LINK}(70) = 72$, so the list is $72$ alone. Put 5 on $74$: $\text{LINK}(74) = \text{LINK}(72) = 72$, $\text{LINK}(72) = 74$, $t = 74$. The queue is $72, 74$ with the items $4, 5$, the first node is $\text{LINK}(74) = 72$, and the node $70$ is free.

### Section 7.3: Allocation of nodes

**Exercise 7.3-1.** Four allocations return $2, 4, 6, 8$, and the available list is $10, 12$ with $\text{AVAIL} = 10$.

**Exercise 7.3-2.** The first allocation returns $2$ and the list is $4, 6, 8, 10, 12$. The second returns $4$ and the list is $6, 8, 10, 12$. Free($2$) sets $\text{LINK}(2) = 6$ and $\text{AVAIL} = 2$, with the list $2, 6, 8, 10, 12$. The last allocation returns $2$ and the list is $6, 8, 10, 12$. The three results are $2, 4, 2$.

**Exercise 7.3-3.** Induction on $a$. The list starts as $s, s+2, \dots$. If after $a$ allocations it is $s + 2a, s + 2a + 2, \dots$, the next allocation returns $s + 2a$ and leaves the list from $s + 2a + 2$. So the $k$-th allocation returns $s + 2(k - 1)$.

**Exercise 7.3-4.** ALLOC takes $7u$ and FREE takes $6u$, so the two take $13u$.

**Exercise 7.3-5.** ALLOC reads $\text{AVAIL}$ and $\text{LINK}(x)$, so $2$ reads, and writes $\text{AVAIL}$, so $1$ write. FREE reads $\text{AVAIL}$, and writes $\text{LINK}(x)$ and $\text{AVAIL}$, so $1$ read and $2$ writes.

**Exercise 7.3-6.** By the conservation theorem the number of free nodes is $N - a + f$, so the task is to bound $f$ by $a$. Each free applies to a node got by an earlier allocation and not freed since, so distinct frees use distinct allocations and $f \le a$ at every moment. Hence $N - a + f \le N$, and as the length of a proper list it is at least $0$.

**Exercise 7.3-7.** After the first free the list is $2, 4, 6$. In the second free, with $\text{AVAIL} = 2$, $\text{LINK}(2) \leftarrow \text{AVAIL} = 2$ and $\text{AVAIL} \leftarrow 2$. The node $2$ links to itself, and the nodes $4$ and $6$ are lost.

**Exercise 7.3-8.** Three allocations on the new pool return $2, 4, 6$. After them all three are in use, and free($4$), free($2$), free($6$) in this order give the list $6, 2, 4, 8, 10, 12$, so three allocations return $6, 2, 4$.

**Exercise 7.3-9.** Let $\pi_1, \dots, \pi_k$ be any distinct nodes of the pool, in any order. Allocate until the available list is empty and free $\pi_k, \pi_{k-1}, \dots, \pi_1$ in this order. The available list is $\pi_1, \dots, \pi_k$, so every order of every set of free nodes can occur. A program that depends on a particular order depends on the history of all frees.

**Exercise 7.3-10.** All three nodes are lost. They are not on the available list, and the only pointer that reached the first node is gone, so no chain from a pointer of the program reaches any of the three.

**Exercise 7.3-11.** Take $x \leftarrow \text{allocate}$, then free($x$), then read through $x$. The free writes only $\text{LINK}(x)$, so $\text{INFO}(x)$ still has the old item, as long as no other allocation reuses $x$. A read of $\text{LINK}(x)$ gives the old value of $\text{AVAIL}$, not a link of the program. If an allocation returns $x$ and a program writes $\text{INFO}(x)$, the dangling pointer reads that new item.

**Exercise 7.3-12.** Each allocation from the never used region adds $2$ to $\text{POOLMAX}$, which starts at $s$. After $m$ of them $\text{POOLMAX} = s + 2m$, so $m = (\text{POOLMAX} - s)/2$. The $m$ allocations are among the $a$ allocations, so $m \le a$.

**Exercise 7.3-13.** Claim: at each moment the available list of the full pool is the available list of the lazy pool, followed by the nodes $\text{POOLMAX}, \text{POOLMAX} + 2, \dots, \text{LAST}$. At the start the lazy list is empty and $\text{POOLMAX} = s$, so the claim is the full list $s, \dots, \text{LAST}$. A free puts $x$ at the front of both lists, so the claim is kept. An allocation takes the head in the full pool. If the lazy list is not empty, both pools remove the same head. If it is empty, the full head is $\text{POOLMAX}$, which the lazy pool returns and then raises by $2$, so the claim is kept. An overflow occurs in both pools at the same time. So the two return the same addresses.

**Exercise 7.3-14.** With $\text{AVAIL} = \Lambda$ the code is

```
        LD1   AVAIL
        J1NZ  TAKE
        LD1   POOLMAX
        CMP1  LAST
        JG    OVERFLOW
        ENT2  2,1
        ST2   POOLMAX
```

The time is $2 + 1 + 2 + 2 + 1 + 1 + 2 = 11u$, and the node is in $\text{rI1}$.

**Exercise 7.3-15.** The construction by front insertion takes, for each node, $3$ accesses for the allocation ($2$ reads and $1$ write) and $1$ read and $3$ writes for the insertion ($\text{INFO}(q) \leftarrow x$, $\text{LINK}(q) \leftarrow \text{head}$, $\text{head} \leftarrow q$). So it takes $7$ accesses for each node and $7n$ in all. The freeing reads $\text{head}$ once, and for each node reads $\text{LINK}(p)$ before running free ($3$ accesses), so it takes $1 + 4n$ in all. The number of free nodes after is $N - a + f$ with $a = f = n$, which is $N$, the same as at the start.

**Exercise 7.3-16.** Let $t$ be the last node and $u = \text{LINK}(t)$ the first. Do $u \leftarrow \text{LINK}(t)$, $\text{LINK}(t) \leftarrow \text{AVAIL}$, $\text{AVAIL} \leftarrow u$. The available list is now the $m$ nodes from $u$ to $t$ followed by the old available list. This is the trick of the splice: the circular link is cut and the free list is joined to the cut end.

### Section 7.4: The model of a heap

**Exercise 7.4-1.** $\text{list}(20, [7, 3, 9], h)$, $\text{list}(12, [3, 9], h)$, $\text{list}(16, [9], h)$, $\text{list}(40, [1, 2], h)$, $\text{list}(44, [2], h)$ and $\text{list}(0, [\,], h)$.

**Exercise 7.4-2.** Let $\text{dom}(h) = \{10, 12, 14, 16, 18\}$ with $h(10) = (1, 12)$ and $h(12) = (2, 10)$. The chain from $10$ is $10, 12, 10, \dots$, which never reaches $\Lambda$. Another example is $h(10) = (1, 99)$ with $99 \notin \text{dom}(h)$.

**Exercise 7.4-3.** If $n = 0$ the definition requires $p = \Lambda$. So $p \ne \Lambda$ gives $n \ge 1$, which means that $xs$ is not empty, and then $p = a_1 \in \text{dom}(h)$.

**Exercise 7.4-4.** The footprint is $\{a_1, \dots, a_n\}$ with distinct addresses, so it has $n = |xs|$ elements.

**Exercise 7.4-5.** The tail satisfies the definition with the addresses $a_2, \dots, a_n$, which are distinct and in $\text{dom}(h)$. The first is $\text{LINK}_h(a_1) = \text{LINK}_h(p)$ if $n \ge 2$, and the links and items of $a_2, \dots, a_n$ are as in the definition. If $n = 1$ then $\text{LINK}_h(p) = \Lambda$ and $\text{tl}(xs)$ is empty, and the definition holds for the empty list. The footprint is $F \setminus \{p\}$.

**Exercise 7.4-6.** The footprints are $\{20, 12, 16\}$ and $\{12, 16\}$. The intersection $\{12, 16\}$ is not empty. The common tail is the list at $12$ with the items $[3, 9]$.

**Exercise 7.4-7.** Separated means $F \cap G = \emptyset$, and the footprint is the set of the nodes of the chain, so there is no common node. A list is separated from itself if $F \cap F = F = \emptyset$. By Exercise 7.4-4, $|xs| = 0$.

**Exercise 7.4-8.** If both lists are empty, $p = r = \Lambda$ and $xs = ys = [\,]$. Otherwise the common footprint $F$ has $n \ge 1$ elements, and $r$, the first node of the second list, lies in $G = F$, say $r = a_k$. The chain from $r$ is $a_k, \dots, a_n$ by the theorem on shared nodes, so the footprint of the second list has $n - k + 1$ elements. This equals $|F| = n$ only if $k = 1$. So $r = a_1 = p$, and the theorem on determinism gives $xs = ys$.

**Exercise 7.4-9.** Here $a_1 = 20$ and $l = \text{LINK}_h(20) = 12$. So $h'(24) = (5, 12)$ and $h'(20) = (7, 24)$, and $h'$ is equal to $h$ elsewhere. The list at $20$ is $20, 24, 12, 16$ with the items $[7, 5, 3, 9]$.

**Exercise 7.4-10.** The extension $h[q \mapsto (x, l)]$ is defined on $\text{dom}(h) \cup \{q\}$, and it equals $h$ at each address of $\text{dom}(h)$. The link update at $a_i \in \text{dom}(h)$ changes the value at $a_i$ only. So for an address $b \notin \{q, a_i\}$, $h'(b) = h(b)$. In the memory, $h'$ differs from $h$ in the three words $M[q]$, $M[q+1]$ and $M[a_i + 1]$, and in no other word.

**Exercise 7.4-11.** Claim: for $h' = h[q \mapsto (x, p)]$ with $q \notin \text{dom}(h)$, $q \ne \Lambda$, and $\text{list}(p, xs, h)$ with the footprint $F$, the statement $\text{list}(q, x :: xs, h')$ holds with the footprint $F \cup \{q\}$, and each list of $h$ stays a list of $h'$ with the same items. Proof: the sequence $q, a_1, \dots, a_n$ has distinct addresses, since $q \notin \text{dom}(h)$. $\text{INFO}_{h'}(q) = x$ and $\text{LINK}_{h'}(q) = p = a_1$ (or $\Lambda$ if $xs$ is empty and $p = \Lambda$). The nodes $a_i$ are unchanged. For another list of $h$, the heap $h'$ agrees with $h$ on all of $\text{dom}(h)$, so the frame property gives the claim, with no condition of separation.

**Exercise 7.4-12.** Let $h''$ be $h$ with the address $p = a_1$ removed from the domain. Claim: $\text{list}(\text{LINK}_h(p), \text{tl}(xs), h'')$ holds with the footprint $F \setminus \{p\}$, and a list of $h$ with a footprint that does not contain $p$ is a list of $h''$ with the same items. Proof: the sequence $a_2, \dots, a_n$ has its addresses in $\text{dom}(h'')$, since only $a_1$ was removed and the $a_j$ are distinct. The items and links of these nodes are the same in $h''$ as in $h$. The head is $\text{LINK}_h(a_1) = a_2$ (or $\Lambda$ if $n = 1$). The second claim is the frame property, as $h''$ agrees with $h$ outside $\{p\}$. A list whose footprint contains $p$, such as the list at $p$ itself, may become undefined.

**Exercise 7.4-13.** The invariant keeps two separated lists, the part reversed and the part to do. Let $h_k$ be the heap after $k$ passes, so $h_0 = h$ and $h_{k+1} = h_k[a_{k+1}.\text{link} := r_k]$. Then $h_k = h[a_1.\text{link} := \Lambda][a_2.\text{link} := a_1] \cdots [a_k.\text{link} := a_{k-1}]$ for $k \ge 1$. With $r_k = a_k$ ($r_0 = \Lambda$) and $p_k = a_{k+1}$ ($p_n = \Lambda$), the invariant is that $\text{list}(r_k, [x_k, \dots, x_1], h_k)$ and $\text{list}(p_k, [x_{k+1}, \dots, x_n], h_k)$ hold and are separated, with the footprints $\{a_1, \dots, a_k\}$ and $\{a_{k+1}, \dots, a_n\}$. For $k = 0$ this is the hypothesis. Pass $k + 1$ updates the link of $a_{k+1}$ to $r_k$. This address is outside the footprint of the first list, so by the frame property that list survives, and $a_{k+1}$ with the link $r_k$ heads $[x_{k+1}, x_k, \dots, x_1]$ on $\{a_1, \dots, a_{k+1}\}$. It is also outside $\{a_{k+2}, \dots, a_n\}$, so the tail $[x_{k+2}, \dots, x_n]$ at $a_{k+2}$ (Exercise 7.4-5) is unchanged, and the footprints are still disjoint. For $k = n$ the result is $\text{list}(a_n, [x_n, \dots, x_1], h_n)$ on the same footprint $F$. The heap $h_n$ differs from $h$ only at addresses of $F$, so it agrees with $h$ outside $F$.

**Exercise 7.4-14.** Let $A$ be the footprint of the available list and $U = P \setminus A$ the set in use. By Exercise 7.4-5, after an allocation that returns $a_1$, the available list is the list at $\text{LINK}(a_1)$ with the footprint $A \setminus \{a_1\}$, and $U$ becomes $U \cup \{a_1\}$, so one address moves from $A$ to $U$. For free($x$) with $x \in U$, the update $h[x.\text{link} := \text{AVAIL}]$ leaves the available list as it was, by the frame property, since $x \notin A$, and $x$ now heads a list with the footprint $A \cup \{x\}$, so $U$ loses $x$. In both cases $A$ is the footprint of the new available list and $U = P \setminus A$, so $A \cap U = \emptyset$ after each operation.

**Exercise 7.4-15.** The condition $G \ne F$ allows overlap. Take the list at $20$ ($F = \{20, 12, 16\}$) and the list at $12$ ($G = \{12, 16\}$), so $G \ne F$. The insertion after $a_2 = 12$ in the first list, with $q = 24$ and $x = 5$, writes $\text{LINK}(12) \leftarrow 24$. In $h'$ the chain from $12$ is $12, 24, 16$, with the items $[3, 5, 9]$. So $\text{list}(12, [3, 9], h')$ fails, and the second list is changed by the insertion.

**Exercise 7.4-16.** Let $\text{list}(p, xs, h)$ have the footprint $F$ and let $a \notin F$. The heap $h' = h[a.\text{link} := q]$ equals $h$ at every address except $a$, so it agrees with $h$ on $F$, and the frame property gives $\text{list}(p, xs, h')$. A list that contains $a$ may change: take $h$ of the first example, $a = 12$ and $q = 0$. In $h'$ the list at $20$ is $\text{list}(20, [7, 3], h')$, and $\text{list}(20, [7, 3, 9], h')$ does not hold.
