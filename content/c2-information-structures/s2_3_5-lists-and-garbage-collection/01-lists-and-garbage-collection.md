---
title: Lists and garbage collection
follows: "2.3.5"
nodes: [2.3.5-def-list, 2.3.5-(7), 2.3.5-(9), 2.3.5-def-refcount, Algorithm 2.3.5A, Algorithm 2.3.5B, Algorithm 2.3.5C, Algorithm 2.3.5D, Algorithm 2.3.5E, 2.3.5-def-sweep, 2.3.5-9, 2.3.5-anal-cost]
sources: [Knu97]
reads_with: []
requires: [C2.2.3, C2.2.4, C2.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Lists and garbage collection

### Overview

A stack or a queue tells the program when a node is free: the node is free the moment it is popped. A List gives no such signal. Its members may be atoms or other Lists, one List may be a member of many, and a List may even be a member of itself, so no program can look at a node and say whether anything still points at it. Section 2.3.5 meets this problem with two tools. A reference count gives each node a tally of the links that enter it, and it fails on a List that contains itself. A garbage collector instead marks every node that can be reached from the program variables and returns all the others to the pool, and it needs a way to run when memory is already full. The section spends most of its pages on five ways to do the marking, and the examples below run each of them by hand on one memory of twelve nodes. The reader needs AVAIL and circular lists with list heads from Sections 2.2.3 and 2.2.4, and the stack traversal of binary trees from Section 2.3.1.

### The ideas

A tree has exactly one path from the root to each node. A List structure may have many paths to a node and may have cycles, so a node is the target of any number of links, and a tree is the special case in which every node has one incoming link. That freedom causes the first difficulty. If many Lists point at the first element of a List $A$, then deleting that element would force a change in every pointer to it. The remedy is a List head: a node that stands at the start of each List and never goes away, so that other Lists point at the head and the elements behind it may change as they please.

Given such a structure, the cheap way to decide that a node is free is to count the links that enter it and to free it when the count reaches zero. The count is exact for Lists that do not contain themselves. A List that points at itself, however, keeps a count of at least one for ever, even after the last program variable has let go of it, so a count alone never recovers it. A collector avoids the trouble by asking a different question. It lets the program run until the pool is empty, marks every node that some variable can reach, and puts each unmarked node in the pool, whatever its count.

The hard part of a collector is the marking, because marking must remember the branches it has not yet followed, and the collector runs exactly when memory is full, so a stack of unbounded size has no room. The five algorithms of the section are five answers to this one problem: use no stack, use a large stack, use a small stack and repair the damage afterwards, keep the stack in nodes that the collector may use, or keep it in the links of the structure being marked.

The price of a collection has two parts. Marking costs time $c_1N$ for the $N$ marked nodes, and the sweep costs $c_2M$ for the $M$ nodes of memory. Because the whole sum is paid for only $M-N$ freed nodes, the cost for each freed node is small when memory is nearly empty and grows without bound as it fills.

### Definitions, results and proofs

Everything that follows speaks about Lists, so the first step is to say precisely what a List is and why a name matters.

**Definition C2.2.3.5.1 (List, TAOCP Section 2.3.5).** An atom is an object with no structure that the algorithms look at. A List is a finite sequence of zero or more elements, each an atom or a List. A List may have a name. Two elements of Lists, or of one List, may be the same List, which is sharing. A List may have itself among its elements at some depth, which is recursion.

Node: 2.3.5-def-list · Lean: not yet stated

The name is what separates a List from a tree. When the name $M$ appears among the elements of two Lists, both mean one and the same List, not two copies of it, so a change to $M$ is seen from both places; and when a List names itself, its expansion as a tree never ends, so no finite tree can stand for it.

Let $P = (a, Q, b)$ and $Q = (c, P)$. The List $P$ has three elements: the atom $a$, the List $Q$ and the atom $b$. The List $Q$ has two elements: the atom $c$ and the List $P$. So $P$ contains $Q$ and $Q$ contains $P$. Expanded, $P$ is $a$, then $c$, then the whole of $P$ again, and so on without end. A program can store $P$ and $Q$ in a few nodes, but it cannot store the expansion, which is why Lists are stored as linked nodes and not as trees.

The next definition says how such nodes look in memory, and what the head is for.

**Definition C2.2.3.5.2 (nodes with list heads, TAOCP eqs. 2.3.5(5) to (7)).** A List is stored as a circular or straight chain of nodes with RLINK, and a List head is the first node of each chain. A node of the chain has a type: a sub-List element, whose field REF is the address of the head of the sub-List, or an atom element, whose field REF is the address of the word that holds the atom. The head has type 0. Each head is the target of the pointers to its List.

Node: 2.3.5-(7) · Lean: not yet stated

The head is never moved or deleted while its List exists, and that is its whole purpose: an element inserted at the front changes only RLINK in the head, so every pointer to the List stays right. The head also has fields that the chain does not need, and they can hold a reference count, a pointer to the last element, or a name.

For the Lists $P$ and $Q$ above, the table gives the type T and the address of each node. A pointer to $P$ points at node 1, a pointer to $Q$ points at node 4, and the atoms $a$, $b$ and $c$ are in the words 11, 12 and 13.

| Node | T | REF | RLINK | Role |
|---|---|---|---|---|
| 1 | 0 | | 2 | head of $P$ |
| 2 | 2 | 11 | 3 | element $a$ |
| 3 | 1 | 4 | 5 | element $Q$ |
| 4 | 0 | | 6 | head of $Q$ |
| 5 | 2 | 12 | $\Lambda$ | element $b$ |
| 6 | 2 | 13 | 7 | element $c$ |
| 7 | 1 | 1 | $\Lambda$ | element $P$ |

```text
P: [1 head] -> [2 a] -> [3 sub-List] -> [5 b]
                             |
                             v
Q: [4 head] -> [6 c] -> [7 sub-List] ---> back to [1 head]
```

Node 3 points at the head 4 of $Q$ and node 7 points at the head 1 of $P$. The picture has a cycle through the REF links and no cycle through the RLINK links, so a walk along one chain always ends, and only a jump through REF can lead back.

Marking will need a mark bit in every node, and the format below provides one in the sign of the word.

**Definition C2.2.3.5.3 (the one-word node format, TAOCP eq. 2.3.5(9)).** A one-word node has a sign bit S, which the collector uses as the mark, a type T, a field REF and a field RLINK. T = 0 for a head, T = 1 for a sub-List element and T greater than 1 for an atom element. For T = 0 the field REF is a reference count. For T = 1 it is the address of a head. For T greater than 1 it is the address of the atomic information.

Node: 2.3.5-(9) · Lean: not yet stated

All the structure sits in one word. Atoms need not have the same format, because the node of an atom element only points at them. The price is that a node cannot tell, from its own word, whether it holds a pointer; the word that points at it tells.

In the table above, node 3 has T = 1 and REF = 4. A walk that arrives at node 3 reads T, sees a sub-List element, and follows REF to the head 4. A walk that arrives at node 2 sees T = 2 and does not follow REF, but it marks the word 11.

The reference count of the head is the first answer to the question of when a node is free, and its failure is the reason for the rest of the section.

**Definition C2.2.3.5.4 (reference count, TAOCP Section 2.3.5).** Each head has a count, which is the number of links, from variables and from nodes, that point at it. A new link adds $1$. The removal of a link subtracts $1$. When a count becomes $0$, the head and all its elements are freed, and each element that points at another head subtracts $1$ from that count.

Node: 2.3.5-def-refcount · Lean: not yet stated

For Lists without recursion the count is exact, because every link into a head comes from outside the List and goes away when its owner does. A recursive List breaks this: part of its count comes from its own elements, and those elements are freed only when the count reaches $0$, so no action from outside can ever remove that part.

Take $L = (a, L)$. It has one head, node 20, with one element that points back at node 20, and a variable X points at 20. The count is $2$, one from X and one from the element, and the table follows it as X is dropped.

| Event | count of node 20 | State |
|---|---|---|
| create $L$ and point X at it | 2 | live |
| drop X | 1 | no variable reaches $L$ |
| no more events | 1 | the count never reaches $0$ |

After the last event the head and its element are garbage, because no variable reaches them, and yet the count says that they are in use. A collector that marks from the variables finds that node 20 is not marked and frees both nodes. That is the case that the collector handles and the count cannot.

Marking decides which nodes are live; what happens to the rest is the sweep.

**Definition C2.2.3.5.5 (the sweep, TAOCP Section 2.3.5).** The sweep follows the marking. It visits each node of the memory, from the high address to the low address, and it does one of two things. It clears the mark of a marked node. It links an unmarked node at the front of the free list AVAIL.

Node: 2.3.5-def-sweep · Lean: not yet stated

Clearing the marks on the way means that the next collection starts clean, with no separate pass. Because the scan goes down and each free node is put in front, the free list comes out in increasing order of address. The price is that the sweep looks at every node of memory, live or not, so its time is proportional to the size of memory and not to the number of nodes it frees.

The memory used in the next part has twelve nodes. Algorithm A there marks the nodes 1, 2, 3, 4, 5, 9 and 10, so the sweep has to free the five nodes 6, 7, 8, 11 and 12, and it uses ALINK as the free link.

| $k$ | marked? | action | AVAIL after |
|---|---|---|---|
| 12 | no | ALINK(12) $\leftarrow \Lambda$, AVAIL $\leftarrow$ 12 | 12 |
| 11 | no | ALINK(11) $\leftarrow$ 12, AVAIL $\leftarrow$ 11 | 11, 12 |
| 10 | yes | clear the mark | 11, 12 |
| 9 | yes | clear the mark | 11, 12 |
| 8 | no | ALINK(8) $\leftarrow$ 11, AVAIL $\leftarrow$ 8 | 8, 11, 12 |
| 7 | no | ALINK(7) $\leftarrow$ 8, AVAIL $\leftarrow$ 7 | 7, 8, 11, 12 |
| 6 | no | ALINK(6) $\leftarrow$ 7, AVAIL $\leftarrow$ 6 | 6, 7, 8, 11, 12 |
| 5, 4, 3, 2, 1 | yes | clear the mark | 6, 7, 8, 11, 12 |

The free list is $6, 7, 8, 11, 12$ and the memory has no mark. The sweep made $12$ visits, one for each node, whether it was live or not.

How much a collection costs depends on how full the memory is, and a short calculation shows how.

**Analysis C2.2.3.5.6 (the cost of garbage collection, TAOCP Section 2.3.5).** Let the memory have $M$ nodes, let a collection mark $N = \rho M$ of them, and let the marking cost $c_1$ for each marked node and the sweep cost $c_2$ for each node of memory. The collection frees $M - N$ nodes. The cost for each freed node is
$$\frac{c_1 N + c_2 M}{M - N} = \frac{c_1 \rho + c_2}{1 - \rho}.$$

Node: 2.3.5-anal-cost · Lean: not yet stated

The function grows without bound as $\rho \to 1$, because the collector then works hard and frees little. A program that frees each node by hand pays a constant $c_3$ for each node, so the collector wins when $\rho$ is small and loses when memory is almost full.

Three values of $\rho$ show the growth. For $\rho = \tfrac14$ the cost is $\dfrac{c_1/4 + c_2}{3/4} = \tfrac13 c_1 + \tfrac43 c_2$. For $\rho = \tfrac12$ it is $c_1 + 2 c_2$. For $\rho = \tfrac34$ it is $\dfrac{3c_1/4 + c_2}{1/4} = 3 c_1 + 4 c_2$. With $c_1 = c_2 = c$ the three costs are $\tfrac53 c$, $3c$ and $7c$, so going from half full to three quarters full multiplies the cost for each freed node by $7/3$. For the memory of twelve nodes below, with $M = 12$ and $N = 7$, $\rho = \tfrac{7}{12}$ and the cost for each freed node is $\dfrac{7 c_1 + 12 c_2}{5}$.

*Proof.* The idea is to count what each phase touches. The marking phase handles each of the $N$ marked nodes a bounded number of times, so it costs $c_1 N$. The sweep visits each of the $M$ nodes once, so it costs $c_2 M$. The collection frees exactly the $M - N$ unmarked nodes. Dividing the total by $M - N$ and putting $N = \rho M$ gives the form on the right. $\square$

### Algorithms and programs

The five marking algorithms are compared on one memory of twelve nodes, $\mathrm{NODE}(1), \ldots, \mathrm{NODE}(12)$. A node is an atom or it has two links ALINK and BLINK, each an address or $\Lambda$. The link $\Lambda$ names no node, and the algorithms treat it as a node that is already marked. The program variables point at node 1 only, so the set of immediately accessible nodes is $\{1\}$.

| Node | kind | ALINK | BLINK |
|---|---|---|---|
| 1 | link | 3 | 9 |
| 2 | link | 10 | $\Lambda$ |
| 3 | link | 5 | 4 |
| 4 | atom | | |
| 5 | link | 2 | 4 |
| 6 | link | 7 | 8 |
| 7 | atom | | |
| 8 | atom | | |
| 9 | link | 4 | 10 |
| 10 | link | 3 | $\Lambda$ |
| 11 | link | 1 | 12 |
| 12 | atom | | |

```text
root -> [1] -A-> [3] -A-> [5] -A-> [2] -A-> [10] -A-> [3]   (a cycle 3, 5, 2, 10)
         |         \-B-> [4*]  [5] -B-> [4*]
         \-B-> [9] -A-> [4*]
                  \-B-> [10]
[6] -A-> [7], [6] -B-> [8]      [11] -A-> [1], [11] -B-> [12]
```

The mark $*$ on node 4 means only that two paths reach it. The nodes 6, 7, 8, 11 and 12 are not on any path from node 1. Node 11 points at the live node 1, which is allowed, because a pointer from garbage to live data does not make the garbage live. The structure has the cycle $3 \to 5 \to 2 \to 10 \to 3$ and a shared atom, so it contains the two features that make marking hard. The correct result of every algorithm is the set $\{1, 2, 3, 4, 5, 9, 10\}$, with $N = 7$ of $M = 12$.

The simplest marking needs no stack at all, at the price of repeated scans.

**Algorithm C2.2.3.5.7 (marking by passes over memory, TAOCP Algorithm 2.3.5A).** Input: the memory above and a set of accessible nodes. Output: every node reachable from the accessible nodes is marked.

Node: Algorithm 2.3.5A · Lean: not yet stated

Scan the memory in order of address and, at each marked link node, mark its two children. A child with an address above the scan position will be seen later in the same scan. A child with a lower address was already passed, so the scan must go back to the lowest such address, and the variable $K_1$ holds that address.

```text
A1: mark every accessible node.   K := 1.
A2: K1 := K + 1.
    if NODE(K) is marked and is not an atom:
      for each child c in (ALINK(K), BLINK(K)):
        if c is not null and NODE(c) is not marked:
          mark NODE(c)
          if NODE(c) is not an atom: K1 := min(K1, c)
A3: K := K1.   if K <= M go to A2, else stop.
```

The invariant says that the scan has finished with everything behind it: at the start of each execution of A2, every marked link node with an address less than $K$ has both children marked. At the start no node has an address less than $K = 1$, so the statement is empty. In A2, node $K$ gets its children marked, and then $K$ moves to $K_1 \le K + 1$. A node $c$ marked in this step with $c < K$ forces $K_1 \le c$, so $K$ goes back to a place at or below $c$ and the nodes in between are checked again. A node $c$ with $c > K$ will be reached later. So after the step, each marked link node with an address below the new $K$ has marked children: the nodes below $K_1$ were checked before and keep their marked children, since marks are never removed, and a node that became marked now lies at or above $K_1$.

The algorithm stops because $K$ goes back only when a node gets marked, and a node gets marked once. So $K$ goes back at most $N$ times, and between two setbacks it advances through at most $M$ places, which gives at most $(N+1) M$ visits. When $K > M$, every marked link node has marked children, so the marked set is closed under the links and contains all accessible nodes. Each marked node was reached by a chain of links from an accessible node, so no unreachable node is marked.

The run lists the marked set at the start of each visit and the nodes that the visit marks; the word none means that the visit marks nothing.

| Visit | $K$ | marked at the start of the visit | newly marked | $K_1$ |
|---|---|---|---|---|
| 1 | 1 | {1} | {3, 9} | 2 |
| 2 | 2 | {1, 3, 9} | none | 3 |
| 3 | 3 | {1, 3, 9} | {5, 4} | 4 |
| 4 | 4 | {1, 3, 4, 5, 9} | none | 5 |
| 5 | 5 | {1, 3, 4, 5, 9} | {2} | 2 |
| 6 | 2 | {1, 2, 3, 4, 5, 9} | {10} | 3 |
| 7 | 3 | {1, 2, 3, 4, 5, 9, 10} | none | 4 |
| 8 | 4 | {1, 2, 3, 4, 5, 9, 10} | none | 5 |
| 9 | 5 | {1, 2, 3, 4, 5, 9, 10} | none | 6 |
| 10 | 6 | {1, 2, 3, 4, 5, 9, 10} | none | 7 |
| 11 | 7 | {1, 2, 3, 4, 5, 9, 10} | none | 8 |
| 12 | 8 | {1, 2, 3, 4, 5, 9, 10} | none | 9 |
| 13 | 9 | {1, 2, 3, 4, 5, 9, 10} | none | 10 |
| 14 | 10 | {1, 2, 3, 4, 5, 9, 10} | none | 11 |
| 15 | 11 | {1, 2, 3, 4, 5, 9, 10} | none | 12 |
| 16 | 12 | {1, 2, 3, 4, 5, 9, 10} | none | 13 |

The set at the end is $\{1, 2, 3, 4, 5, 9, 10\}$. Visit 5 marks node 2, which has an address below $K = 5$, so $K_1 = 2$ and the scan goes back; that is the only setback, and it makes the scan cover the addresses 2 to 5 a second time. Visits 6 to 16 scan the rest of memory with no new node, and the algorithm stops at $K = 13$ after $16$ visits for $M = 12$.

The bound $(N+1)M$ is quadratic, and a quadratic time really occurs when a chain jumps back and forth between the two ends of memory, so that the scan keeps finding new work behind it. Take $M = 2m$ even, node $M$ accessible, every node a link node, and ALINK links that go $M \to 1 \to M-1 \to 2 \to M-2 \to \cdots \to m+1 \to m$, with $\Lambda$ in every BLINK and in ALINK$(m)$. The first scan runs from 1 to $M$, marks node 1 at the end, and goes back: $M$ visits. For $j = 1, \ldots, m-1$ the next scan starts at $j$, marks $M-j$ above it, runs on to $M-j$, marks $j+1$ below, and goes back to $j+1$: $M-2j+1$ visits. The last scan runs from $m$ to $M$ and marks nothing: $m+1$ visits. The total is
$$2m + \sum_{j=1}^{m-1}(2m-2j+1) + m + 1 = 3m + 1 + \sum_{i=1}^{m-1}(2i+1) = 3m + 1 + (m^2 - 1) = m^2 + 3m = \frac{M^2}4 + \frac{3M}2,$$
which gives $10, 18, 28, 40, 54, 130$ visits for $M = 4, 6, 8, 10, 12, 20$. Here $N = M$, so the time is about a quarter of the bound $(N+1)M$, and of order $M^2$.

Algorithm A pays for having no stack with repeated scans. Keeping a stack makes the work proportional to the number of marked nodes, and what is left is the problem of where to put it.

**Algorithm C2.2.3.5.8 (marking with a stack, TAOCP Algorithm 2.3.5B).** Input: as for Algorithm A. Output: the same marked set.

Node: Algorithm 2.3.5B · Lean: not yet stated

Keep a stack of the nodes that are marked and whose children have not been looked at. Take one, mark its unmarked children, and push them. Each marked node enters the stack once, so the work is proportional to $N$.

```text
B1: mark every accessible node and push it on STACK.   T := its count.
B2: if T = 0 stop.
B3: K := STACK[T].   T := T - 1.
B4: if NODE(K) is a link node:
      for each child c in (ALINK(K), BLINK(K)):
        if c is not null and NODE(c) is unmarked:
          mark NODE(c);  T := T + 1;  STACK[T] := c
    go to B2.
```

The invariant is that every marked link node is either on the stack or has both children marked. A node enters the stack when it is marked and leaves when its children are checked, so no node is on the stack twice. After B1 the accessible nodes are marked and on the stack. B4 removes $K$ from the stack and marks and pushes each unmarked child, so the nodes that now lack the property are on the stack. The algorithm stops when the stack is empty, and then every marked link node has marked children. Each execution of B3 removes one node that a mark put in, so B3 runs once for each marked node and the algorithm stops after $N$ rounds.

In the run the top of the stack is at the right, and the column $K$ is the node that B3 takes.

| Step | $K$ taken | stack after the step (top at right) | marked |
|---|---|---|---|
| 0 | start | [1] | {1} |
| 1 | 1 | [3, 9] | {1, 3, 9} |
| 2 | 9 | [3, 4, 10] | {1, 3, 4, 9, 10} |
| 3 | 10 | [3, 4] | {1, 3, 4, 9, 10} |
| 4 | 4 | [3] | {1, 3, 4, 9, 10} |
| 5 | 3 | [5] | {1, 3, 4, 5, 9, 10} |
| 6 | 5 | [2] | {1, 2, 3, 4, 5, 9, 10} |
| 7 | 2 | [] | {1, 2, 3, 4, 5, 9, 10} |

The stack is at most $3$ deep, after step 2, and the algorithm took $7$ rounds, one for each marked node. In general B3 and B4 run $N$ times each and B2 runs $N + 1$ times, so the time is proportional to $N$, which cannot be improved for a method that visits each marked node. The weakness is the stack itself: its depth can approach $N$ for a structure with a long chain of nodes that each branch, and the collector runs when memory is full.

The next algorithm limits the stack to a fixed size and lets Algorithm A's scan repair what the limit loses.

**Algorithm C2.2.3.5.9 (marking with a stack of fixed size, TAOCP Algorithm 2.3.5C).** Input: as for Algorithm A. Output: the same marked set. A ring of $H$ cells serves as the stack.

Node: Algorithm 2.3.5C · Lean: not yet stated

Use the method of Algorithm B with a stack that holds at most $H$ entries. When a push finds the ring full, drop the oldest entry, the one at the bottom, and remember its address in $K_1$ as the smallest address at which work may be unfinished. When the stack is empty, sweep from $K_1$ upward as in Algorithm A and treat each marked link node found as the next $K$. The algorithm is Algorithm A for $H = 0$ and Algorithm B when $H$ is as big as memory. This version never pushes an atom, a change that the section itself allows.

```text
C1: K1 := M + 1.   mark every accessible node, and push each one that is a link node.
C2: if the stack is empty go to C5.
C3: K := top of the stack, remove it.
C4: for each child c in (ALINK(K), BLINK(K)):
      if c is not null and NODE(c) is unmarked:
        mark NODE(c)
        if NODE(c) is a link node: push c
          (if the stack then has H + 1 entries, remove the bottom
           entry d and set K1 := min(K1, d))
    go to C2.
C5: while K1 <= M:
      k := K1;  K1 := K1 + 1
      if NODE(k) is marked and is a link node: K := k; go to C4.
    stop.
```

The invariant puts each marked link node in one of four states: its children are marked, or it is on the stack, or it is the node $K$ in hand, or its address is at least $K_1$. A node leaves the stack only by C3, which checks it, or by the drop, which lowers $K_1$ to its address or below. Marking a node and pushing it puts it in the second state. The drop keeps the node in the fourth state, because $K_1$ is at most its address. C5 moves $K_1$ upward past a node $k$ only after one of three things has happened: $k$ has been checked, or $k$ is an atom, or $k$ is unmarked. An unmarked node that is marked later is pushed at that moment, so it is on the stack, or it is dropped and then $K_1$ falls to it. When the stack is empty and $K_1 > M$, the second, third and fourth states are empty, so each marked link node has marked children.

The algorithm stops because a drop happens only when a node is marked and pushed, so there are at most $N$ drops. Only a drop lowers $K_1$, and between two drops the sweep raises $K_1$ at most $M + 1$ times, so the sweeps cost at most $(N + 1)(M + 1)$ steps.

Take $H = 1$, so that the stack has room for one node. The column $K_1$ shows none while no node has been dropped.

| Step | action | stack (top at right) | $K_1$ | marked |
|---|---|---|---|---|
| 0 | start | [1] | none | {1} |
| 1 | examine 1 | [9] | 3 | {1, 3, 9} |
| 2 | examine 9 | [10] | 3 | {1, 3, 4, 9, 10} |
| 3 | examine 10 | [] | 3 | {1, 3, 4, 9, 10} |
| 4 | sweep: examine 3 | [5] | 4 | {1, 3, 4, 5, 9, 10} |
| 5 | examine 5 | [2] | 4 | {1, 2, 3, 4, 5, 9, 10} |
| 6 | examine 2 | [] | 4 | {1, 2, 3, 4, 5, 9, 10} |
| 7 | sweep: examine 5 | [] | 6 | {1, 2, 3, 4, 5, 9, 10} |
| 8 | sweep: examine 9 | [] | 10 | {1, 2, 3, 4, 5, 9, 10} |
| 9 | sweep: examine 10 | [] | 11 | {1, 2, 3, 4, 5, 9, 10} |

The first step marks nodes 3 and 9 and pushes both. The ring holds one entry, so the drop removes node 3 and sets $K_1 = 3$. Node 3 comes back at step 4, when the stack is empty and the sweep reaches address 3. Steps 7 to 9 sweep the rest and find that no marked link node has an unmarked child. A bigger $H$ makes fewer sweeps: for $H = 2$ the same memory needs no drop at all, and the run is that of Algorithm B with atoms left out.

The cost lies between $N$ and $(N + 1) M$ and depends on the shape of the structure, so the section gives no formula for it. It reports that a value such as $H = 50$ is enough in practice.

Algorithm C saves space by forgetting and pays with sweeps. For Lists in the one-word format there is a cheaper way out, because the stack can be hidden in the structure itself.

**Algorithm C2.2.3.5.10 (marking with the stack in the list heads, TAOCP Algorithm 2.3.5D).** Input: Lists in the one-word format with list heads, and the heads that the variables point at. Output: the S bit is set in every node of every reachable List, and in every word of atomic information that the nodes point at.

Node: Algorithm 2.3.5D · Lean: not yet stated

The field REF of a head holds a reference count, which a collector has no use for, so for the length of a collection it is a free field in every head. The collector chains the heads that still have to be walked through their REF fields, so the stack is spread across the memory and needs no room of its own.

```text
D1: TOP := null.
    for each accessible head p: if S(p) = 0: S(p) := 1; REF(p) := TOP; TOP := p
D2: if TOP = null stop.
D3: P := TOP;   TOP := REF(P).
D4: P := RLINK(P).
    if P = null or T(P) = 0 go to D2.
    S(P) := 1.
    if T(P) > 1: S(REF(P)) := 1             (an atom: mark its word)
    else:  Q := REF(P)                      (a sub-List: push its head)
           if Q is not null and S(Q) = 0: S(Q) := 1; REF(Q) := TOP; TOP := Q
    repeat D4.
```

The invariant is that every head with S = 1 is either on the chain TOP, or has all its elements marked, or is the List that D4 is walking. A head enters the chain only when its mark goes from $0$ to $1$, so no head enters twice, and the walk marks every element of its List and pushes each sub-List head that is not yet marked. The argument is that of Algorithm B, with the chain through REF in place of the array and the walk through one List in place of the check of two children. The stop of D4 on a head with T = 0 is the return to the head of a circular List, or the end of a straight List at the null link.

The algorithm stops because a head is pushed once and each List is walked once, since only a head that went from $S = 0$ to $S = 1$ is walked, so the number of steps is proportional to the number of marked nodes.

For a run, use the Lists $P$ and $Q$ of the definition above, with the node table given there, and add a List with the head at node 8 whose single element at node 9 has T = 2 and REF = 14. The variables point at node 1 only. The heads 1 and 4 are pushed, and the head 8 is not.

| Event | $P$ | TOP after | Marks set |
|---|---|---|---|
| D1 | | 1 | S(1) |
| D3: take head 1 | 1 | $\Lambda$ | |
| D4: node 2 has T = 2 | 2 | $\Lambda$ | S(2), S(11) |
| D4: node 3 has T = 1, head 4 is not marked | 3 | 4 | S(3), S(4) |
| D4: node 5 has T = 2 | 5 | 4 | S(5), S(12) |
| D4: RLINK(5) = $\Lambda$, go to D2 | | 4 | |
| D3: take head 4 | 4 | $\Lambda$ | |
| D4: node 6 has T = 2 | 6 | $\Lambda$ | S(6), S(13) |
| D4: node 7 has T = 1, head 1 is marked | 7 | $\Lambda$ | S(7) |
| D4: RLINK(7) = $\Lambda$, go to D2 | | $\Lambda$ | |
| D2: TOP = $\Lambda$ | | | stop |

The marked nodes are $1$ to $7$ and the atomic words $11$, $12$ and $13$, and the nodes 8 and 9 and the word 14 are garbage. In the row of node 7 the sub-List is $P$ itself, which is marked already, so the cycle of Lists stops there. The REF fields of the heads 1 and 4 are $\Lambda$ at the end, because each was set to $\Lambda$ when it was pushed on the empty chain.

The time is proportional to the number of marked nodes. The cost to remember is that D4 needs the Lists to be well formed, so a program that stops in the middle of an insertion cannot call this collector.

For nodes with no spare field, one more idea removes the stack altogether.

**Algorithm C2.2.3.5.11 (marking by link reversal, TAOCP Algorithm 2.3.5E).** Input: nodes with the fields MARK, ATOM, ALINK and BLINK, and a pointer $P_0$. Output: MARK is $1$ in $P_0$ and in every node reachable from it, and all the fields ATOM, ALINK and BLINK have their old values.

Node: Algorithm 2.3.5E · Lean: not yet stated

The algorithm needs no stack and no spare field. When it goes down a link from a node, it stores in that link the address of the node it came from, so the link now points back up. The variable $T$ is the top of this chain of reversed links and $P$ is the node being visited. When the walk of a subtree ends, the algorithm follows the reversed link back and restores it. The bit ATOM of a node that is being walked through its ALINK is set to $1$ as a note, so that the way back knows which link holds the chain.

```text
E1: T := null.   P := P0.
E2: MARK(P) := 1.
E3: if ATOM(P) = 1 go to E6.
E4: Q := ALINK(P).
    if Q is not null and MARK(Q) = 0:
      ATOM(P) := 1;  ALINK(P) := T;  T := P;  P := Q;  go to E2.
E5: Q := BLINK(P).
    if Q is not null and MARK(Q) = 0:
      BLINK(P) := T;  T := P;  P := Q;  go to E2.
E6: if T = null stop.
    Q := T.
    if ATOM(Q) = 1:  ATOM(Q) := 0;  T := ALINK(Q);  ALINK(Q) := P;  P := Q;  go to E5.
    else:            T := BLINK(Q);  BLINK(Q) := P;  P := Q;  go to E6.
```

The invariant says that the chain is the path. At each arrival at E2, the nodes on the chain from $T$ down, which are $T$, the node that its reversed link names, and so on to null, are exactly the nodes on the path from $P_0$ to $P$. Each node of the chain has one link that was reversed to name the node before it on the path, and that link is the ALINK if ATOM $= 1$ in the node and the BLINK if ATOM $= 0$. The values to be restored are the nodes that the path goes through, so a return step puts back the value that the node had.

E4 and E5 push $P$ on the chain and move to the child. The reversed link holds the old $T$, and the old child address lies in the new $P$. E6 pops: $Q = T$, the chain moves to the old link value, and the saved child address $P$ goes back into the link. A node of the chain with ATOM $= 1$ returns to E5, because the ALINK subtree is done, and a node with ATOM $= 0$ has the BLINK subtree done, so E6 repeats and goes up again. These local facts combine into one claim, proved by induction on the number of nodes that the walk marks: if the algorithm arrives at E2 with $T = t$ and an unmarked $P = p$, then it later arrives at E6 with $T = t$ and $P = p$ again, every field of the nodes marked in between has its old value, and the fields of all other nodes are as they were. Indeed, if $p$ is an atom, E3 goes straight to E6. Otherwise E4 either finds ALINK$(p)$ null or marked and falls through to E5, or it pushes $p$ and walks the child; by induction that walk ends at E6 with $T = p$, and the pop restores ALINK$(p)$, clears ATOM$(p)$, sets $T = t$, $P = p$, and goes to E5. E5 does the same with BLINK, except that the pop leaves $T = t$, $P = p$ at E6. Applied to $t = \Lambda$ and $p = P_0$, the claim says that the algorithm stops at E6 with every field restored.

The algorithm stops because each node is marked once and the walk down a link needs an unmarked target. Each node is visited at most three times: at the mark, after the return from the ALINK subtree, and after the return from the BLINK subtree. So the number of steps is at most proportional to the number of marked nodes.

The run starts with $P_0 = 1$ in the twelve-node memory above, where the atoms are the nodes 4, 7, 8 and 12 and ATOM is $0$ in the link nodes. The table shows the state at each arrival at E2, which marks a new node, and at each arrival at E5 or at E6 after a return. Each row lists only the changes with respect to the original fields.

| Event | $T$ | $P$ | marked | ATOM set to 1 in | ALINK changed | BLINK changed |
|---|---|---|---|---|---|---|
| mark | $\Lambda$ | 1 | {1} | none | none | none |
| mark | 1 | 3 | {1, 3} | 1 | ALINK(1)=$\Lambda$ | none |
| mark | 3 | 5 | {1, 3, 5} | 1, 3 | ALINK(1)=$\Lambda$, ALINK(3)=1 | none |
| mark | 5 | 2 | {1, 2, 3, 5} | 1, 3, 5 | ALINK(1)=$\Lambda$, ALINK(3)=1, ALINK(5)=3 | none |
| mark | 2 | 10 | {1, 2, 3, 5, 10} | 1, 2, 3, 5 | ALINK(1)=$\Lambda$, ALINK(2)=5, ALINK(3)=1, ALINK(5)=3 | none |
| up, then E5 | 5 | 2 | {1, 2, 3, 5, 10} | 1, 3, 5 | ALINK(1)=$\Lambda$, ALINK(3)=1, ALINK(5)=3 | none |
| up, then E5 | 3 | 5 | {1, 2, 3, 5, 10} | 1, 3 | ALINK(1)=$\Lambda$, ALINK(3)=1 | none |
| mark | 5 | 4 | {1, 2, 3, 4, 5, 10} | 1, 3 | ALINK(1)=$\Lambda$, ALINK(3)=1 | BLINK(5)=3 |
| up, repeat E6 | 3 | 5 | {1, 2, 3, 4, 5, 10} | 1, 3 | ALINK(1)=$\Lambda$, ALINK(3)=1 | none |
| up, then E5 | 1 | 3 | {1, 2, 3, 4, 5, 10} | 1 | ALINK(1)=$\Lambda$ | none |
| up, then E5 | $\Lambda$ | 1 | {1, 2, 3, 4, 5, 10} | none | none | none |
| mark | 1 | 9 | {1, 2, 3, 4, 5, 9, 10} | none | none | BLINK(1)=$\Lambda$ |
| up, repeat E6 | $\Lambda$ | 1 | {1, 2, 3, 4, 5, 9, 10} | none | none | none |
| end | $\Lambda$ | 1 | {1, 2, 3, 4, 5, 9, 10} | none | none | none |

To check a row against the invariant, take the row where $P = 2$ and $T = 5$. The path from node 1 is $1, 3, 5, 2$, and the chain is $T = 5$, then ALINK(5) $= 3$, then ALINK(3) $= 1$, then ALINK(1) $= \Lambda$. Read from $T$, the chain is the path read backward. The last row has no changes: ATOM, ALINK and BLINK are as in the table of the memory. The marked set is $\{1, 2, 3, 4, 5, 9, 10\}$, and node 1 is visited three times: at the mark, at the return to E5, and at the last return.

An atom is visited once and a link node at most three times, so the time is proportional to $N$ with a bigger constant than Algorithm B. The space is the two bits of the nodes and three variables.

Once the nodes are marked, the live ones can be packed into one block of memory, which is useful when nodes differ in size or when one large block is needed.

**Algorithm C2.2.3.5.12 (compaction by sliding, an exercise of TAOCP Section 2.3.5, exercise 9).** Input: the memory after marking, where each node has the mark $1$ when it is not garbage. Output: the marked nodes sit in consecutive nodes $\mathrm{NODE}(1), \ldots, \mathrm{NODE}(K)$ in the same order, and the links agree with the new places.

Node: 2.3.5-9 · Lean: not yet stated

Give each marked node its new address, which is the number of marked nodes at or below it. Then rewrite each link through this table, and last move the nodes down in order. The order of the moves matters: a node moves to an address at or below its own, and an earlier node moves first, so no move overwrites a node that has not moved.

```text
M1: c := 0.   for k := 1 to M: if MARK(k) = 1: c := c + 1; NEW[k] := c.
M2: for k := 1 to M with MARK(k) = 1 and NODE(k) not an atom:
      ALINK(k) := NEW[ALINK(k)] if ALINK(k) is not null;  same for BLINK(k).
M3: for k := 1 to M with MARK(k) = 1:  copy NODE(k) to NODE(NEW[k]).
```

The invariant is that NEW is increasing on the marked nodes and NEW$[k] \le k$. At M3, before node $k$ moves, every marked node below $k$ has moved to its NEW address, and the cells that the move overwrites belong to nodes that have moved or are garbage. To see this, note that NEW$[k]$ is the count of marked nodes among $1, \ldots, k$, so NEW$[k] \le k$ with equality if and only if all nodes below $k$ are marked. The move of $k$ writes the cell NEW$[k]$, and a live node at that address would have to be a marked node $j$ with NEW$[j] \le$ NEW$[k]$, so $j \le k$. If $j = k$ the move writes the same cell, and if $j < k$ the node $j$ moved earlier. The links were rewritten in M2 before any move, so they name the new places.

In the run the marked set is $\{1, 2, 3, 4, 5, 9, 10\}$. M1 gives NEW$= 1, 2, 3, 4, 5, 6, 7$ for the nodes $1, 2, 3, 4, 5, 9, 10$. M2 changes the links that name 9 and 10: BLINK(1) $= 9 \to 6$, ALINK(2) $= 10 \to 7$, BLINK(9) $= 10 \to 7$, and all other links keep their value. M3 moves only the nodes 9 and 10, to the addresses 6 and 7.

| Node after | kind | ALINK | BLINK | came from |
|---|---|---|---|---|
| 1 | link | 3 | 6 | 1 |
| 2 | link | 7 | $\Lambda$ | 2 |
| 3 | link | 5 | 4 | 3 |
| 4 | atom | | | 4 |
| 5 | link | 2 | 4 | 5 |
| 6 | link | 4 | 7 | 9 |
| 7 | link | 3 | $\Lambda$ | 10 |

The seven nodes fill the addresses 1 to 7, and the addresses 8 to 12 are free in one block. A program that follows the links from node 1 in the new memory meets the same shape as in the old one: the walk $1 \to 3 \to 5 \to 2 \to 7 \to 3$ is the walk $1 \to 3 \to 5 \to 2 \to 10 \to 3$ with the new name of 10.

M1, M2 and M3 each take one pass over the memory, so the time is proportional to $M$. The gain is one block of free memory, which the later sections of the chapter need for nodes of different sizes.

### The exercises

Exercises 1 and 2 ask what graph theory and threading say about Lists, and they can be done first with the node tables above. Exercises 3 to 5 concern Algorithm E: its proof, a MIX program for it, and its combination with Algorithm B; the run above is a check for any change to the algorithm. Exercise 6 concerns the sweep term of the cost. Exercises 7 and 8 are variants of Algorithm E for binary trees and for nodes of variable size. Exercise 9 is the compaction, which the section above carries out. Exercises 10 to 12 lead further, to the copying of Lists, the equivalence of two Lists and real-time collection.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.5-1 | 21 | ▶ M | not set | not yet stated | not in X1 yet |
| 2.3.5-2 | 20 | | not set | not yet stated | not in X1 yet |
| 2.3.5-3 | 26 | M | not set | not yet stated | not in X1 yet |
| 2.3.5-4 | 28 | | not set | not yet stated | not in X1 yet |
| 2.3.5-5 | 25 | | not set | not yet stated | not in X1 yet |
| 2.3.5-6 | 0 | | not set | not yet stated | not in X1 yet |
| 2.3.5-7 | 24 | | not set | not yet stated | not in X1 yet |
| 2.3.5-8 | 27 | ▶ | not set | not yet stated | not in X1 yet |
| 2.3.5-9 | 28 | ▶ | not set | not yet stated | not in X1 yet |
| 2.3.5-10 | 28 | ▶ | not set | not yet stated | not in X1 yet |
| 2.3.5-11 | 30 | M | not set | not yet stated | not in X1 yet |
| 2.3.5-12 | 30 | | not set | not yet stated | not in X1 yet |

### Lean

No item of this section is stated in Lean, so every result above rests on the proofs and hand runs given here. A faithful model would take memory to be a function from addresses to nodes, define reachability from the root set, and state that a marking algorithm ends with exactly the reachable nodes marked and with the old fields restored. The compaction has an equally clean statement: the rewritten memory is isomorphic to the old one on the marked nodes. The choice that matters most is whether the model keeps the fixed-size stack and the reversed links of Algorithms C and E, since a model that hides them proves the end result but says nothing about the space that these algorithms exist to save.

### Notes and history

The link-reversal method of Algorithm E is credited to P. Deutsch and, independently, to H. Schorr and W. M. Waite, in 1965. Exercise 5 combines it with Algorithm B. The section also describes systems that combine reference counts with a collector, and later work on collectors for real time, which exercise 12 studies. A copying collector, which moves the live nodes to a second memory of equal size and needs no marking phase, is the subject of exercise 10.
