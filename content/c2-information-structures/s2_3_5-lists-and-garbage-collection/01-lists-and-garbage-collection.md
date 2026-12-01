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

A List is a finite sequence whose members are atoms or Lists. The same List may be a member of several Lists, and a List may be a member of itself. Section 2.3.5 of TAOCP shows how to hold Lists in memory with two links in each node, and then it asks the question that the earlier sections of Chapter 2 could avoid: when is a node free? In a stack or a queue the program knows the moment. In a List the program does not know. The section gives two answers, the reference count and the garbage collector, and it spends most of its pages on the collector. This chapter follows that order and runs each marking algorithm on one memory of twelve nodes.

### The ideas

**A List is a tree that may overlap and loop.** A tree has one path from the root to each node. A List structure may have many paths to a node, and it may have a cycle. The memory holds nodes, and a node may be the target of any number of links. A tree is the special case where each node has one incoming link.

**A node that names a sub-List must not move when the first element of the sub-List changes.** If many Lists point at the first element of a List $A$, the removal of that element would force a change in every pointer. The remedy of the section is a List head: a node that stands at the start of each List and never goes away. Other Lists point at the head.

**A count of incoming links is cheap but it misses cycles.** Each node keeps the number of links that point at it. When the count drops to zero, the node is free. A List that points at itself has a count of at least one for ever, so the count never frees it.

**A collector finds the live nodes and frees the rest.** The program runs until the pool is empty. It then marks every node that it can reach from the program variables, and it puts each unmarked node in the pool. A node that no variable can reach is garbage, whatever its count.

**The difficulty is the place for the marking stack.** A marking pass that follows links needs to remember the branches that it has not yet taken. The memory is full when the collector runs, so a stack of unbounded size has no room. Algorithms A to E are five answers: no stack, a big stack, a small stack, a stack that lives in nodes that the collector may use, and a stack that lives in the links of the structure being marked.

**The cost is a mark term and a sweep term.** The collector spends time $c_1 N$ on the $N$ marked nodes and time $c_2 M$ on the sweep of all $M$ nodes. The cost for each freed node is large when the memory is nearly full, and small when it is nearly empty.

### Definitions, results and proofs

**Definition C2.2.3.5.1 (List, TAOCP Section 2.3.5).** An atom is an object with no structure that the algorithms look at. A List is a finite sequence of zero or more elements, each an atom or a List. A List may have a name. Two elements of Lists, or of one List, may be the same List, which is sharing. A List may have itself among its elements at some depth, which is recursion.

Node: 2.3.5-def-list · Lean: not yet stated

*Explanation.* The sequence is the order of the elements. The name is what lets a List occur twice: the name $M$ in the elements of two Lists means the same List, not two copies. A recursive List has an endless expansion as a tree, so no finite tree is the same thing.

*Example.* Let $P = (a, Q, b)$ and $Q = (c, P)$. The List $P$ has three elements: the atom $a$, the List $Q$ and the atom $b$. The List $Q$ has two elements: the atom $c$ and the List $P$. So $P$ contains $Q$ and $Q$ contains $P$. Expanded, $P$ is $a$, then $c$, then the whole of $P$ again, and so on without end. A program can store $P$ and $Q$ in a few nodes, and cannot store the expansion.

**Definition C2.2.3.5.2 (nodes with list heads, TAOCP eqs. 2.3.5(5) to (7)).** A List is stored as a circular or straight chain of nodes with RLINK, and a List head is the first node of each chain. A node of the chain has a type: a sub-List element, whose field REF is the address of the head of the sub-List, or an atom element, whose field REF is the address of the word that holds the atom. The head has type 0. Each head is the target of the pointers to its List.

Node: 2.3.5-(7) · Lean: not yet stated

*Explanation.* The head is never moved or deleted while its List exists. An element may be inserted at the front by changing RLINK in the head, and every pointer to the List stays right. The unused fields of the head can hold a reference count, a pointer to the last element, or a name.

*Example.* The Lists $P$ and $Q$ above, with the types T and the addresses of the nodes, are in this table. A pointer to $P$ points at node 1, and a pointer to $Q$ points at node 4. The atoms $a$, $b$ and $c$ are in the words 11, 12 and 13.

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

Node 3 points at the head 4 of $Q$ and node 7 points at the head 1 of $P$. The picture has a cycle through the REF links, and no cycle through the RLINK links.

**Definition C2.2.3.5.3 (the one-word node format, TAOCP eq. 2.3.5(9)).** A one-word node has a sign bit S, which the collector uses as the mark, a type T, a field REF and a field RLINK. T = 0 for a head, T = 1 for a sub-List element and T greater than 1 for an atom element. For T = 0 the field REF is a reference count. For T = 1 it is the address of a head. For T greater than 1 it is the address of the atomic information.

Node: 2.3.5-(9) · Lean: not yet stated

*Explanation.* The format puts all the structure in one word. Atoms need not be words of the same format, because the node of an atom element only points at them. The price is that no node can tell, from its own word, whether it holds a pointer. The word that points at it tells.

*Example.* In the table above, the node 3 has T = 1 and REF = 4. A walk that arrives at node 3 reads T, sees that it is a sub-List element, and follows REF to the head 4. A walk that arrives at node 2 sees T = 2 and does not follow REF, but it marks the word 11.

**Definition C2.2.3.5.4 (reference count, TAOCP Section 2.3.5).** Each head has a count, which is the number of links, from variables and from nodes, that point at it. A new link adds $1$. The removal of a link subtracts $1$. When a count becomes $0$, the head and all its elements are freed, and each element that points at another head subtracts $1$ from that count.

Node: 2.3.5-def-refcount · Lean: not yet stated

*Explanation.* The count is exact for Lists without recursion. For a recursive List the count has a part from the List itself, and that part is never removed by an outside action.

*Example.* A List $L = (a, L)$ has one head, node 20, with one element that points back at node 20. A variable X points at 20. The count is $2$: one from X, one from the element. The table shows the removal of X.

| Event | count of node 20 | State |
|---|---|---|
| create $L$ and point X at it | 2 | live |
| drop X | 1 | no variable reaches $L$ |
| no more events | 1 | the count never reaches $0$ |

After the last event, the head and its element are garbage, because no variable reaches them, and the count says that they are in use. A collector that marks from the variables finds that node 20 is not marked, and it frees both nodes.

**Definition C2.2.3.5.5 (the sweep, TAOCP Section 2.3.5).** The sweep follows the marking. It visits each node of the memory, from the high address to the low address, and it does one of two things. It clears the mark of a marked node. It links an unmarked node at the front of the free list AVAIL.

Node: 2.3.5-def-sweep · Lean: not yet stated

*Explanation.* After the sweep, no node is marked, so the next collection starts clean. The free list has the unmarked nodes in the order of their addresses, because the scan goes down and each node is put in front. The time is proportional to the number of nodes in memory, not to the number of free nodes.

*Example.* The memory below has twelve nodes. Algorithm A, in the next part, marks the nodes 1, 2, 3, 4, 5, 9 and 10. The sweep runs on the five nodes 6, 7, 8, 11, 12 and it uses ALINK as the free link.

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

The free list is $6, 7, 8, 11, 12$ and the memory has no mark. The sweep made $12$ visits.

**Analysis C2.2.3.5.6 (the cost of garbage collection, TAOCP Section 2.3.5).** Let the memory have $M$ nodes, let a collection mark $N = \rho M$ of them, and let the marking cost $c_1$ for each marked node and the sweep cost $c_2$ for each node of memory. The collection frees $M - N$ nodes. The cost for each freed node is
$$\frac{c_1 N + c_2 M}{M - N} = \frac{c_1 \rho + c_2}{1 - \rho}.$$

Node: 2.3.5-anal-cost · Lean: not yet stated

*Explanation.* The function grows without bound as $\rho \to 1$, since the collector then works hard and frees little. A program that frees each node by hand pays a constant $c_3$ for each node. So the collector wins when $\rho$ is small, and it loses when memory is almost full.

*Example.* For $\rho = \tfrac14$ the cost is $\dfrac{c_1/4 + c_2}{3/4} = \tfrac13 c_1 + \tfrac43 c_2$. For $\rho = \tfrac12$ it is $c_1 + 2 c_2$. For $\rho = \tfrac34$ it is $\dfrac{3c_1/4 + c_2}{1/4} = 3 c_1 + 4 c_2$. With $c_1 = c_2 = c$ the three costs are $\tfrac53 c$, $3c$ and $7c$. The cost at $\rho = \tfrac34$ is $7/3$ times the cost at $\rho = \tfrac12$. With $M = 12$ and $N = 7$ as in the memory below, $\rho = \tfrac{7}{12}$, and the cost for each freed node is $\dfrac{7 c_1 + 12 c_2}{5}$.

*Proof.* The marking phase handles each of the $N$ marked nodes a bounded number of times, so it costs $c_1 N$. The sweep visits each of the $M$ nodes once, so it costs $c_2 M$. The collection frees exactly the $M - N$ unmarked nodes. Divide the total by $M - N$ and put $N = \rho M$ to get the form on the right. $\square$

### Algorithms and programs

All five marking algorithms work on one memory of twelve nodes. The nodes are $\mathrm{NODE}(1), \ldots, \mathrm{NODE}(12)$. A node is an atom or it has two links ALINK and BLINK, each an address or $\Lambda$. The link $\Lambda$ names no node, and the algorithms treat it as a node that is already marked. The program variables point at node 1 only, so the set of immediately accessible nodes is $\{1\}$.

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

The mark $*$ on node 4 means only that two paths reach it. The nodes 6, 7, 8, 11 and 12 are not on any path from node 1. Node 11 points at the live node 1, which is allowed: a pointer from garbage to live data does not make the garbage live. The structure has a cycle $3 \to 5 \to 2 \to 10 \to 3$ and a shared atom. The correct result of every algorithm is the set $\{1, 2, 3, 4, 5, 9, 10\}$, with $N = 7$ of $M = 12$.

**Algorithm C2.2.3.5.7 (marking by passes over memory, TAOCP Algorithm 2.3.5A).** Input: the memory above and a set of accessible nodes. Output: every node reachable from the accessible nodes is marked.

Node: Algorithm 2.3.5A · Lean: not yet stated

*The idea.* Scan the memory in order of address. At each marked link node, mark its two children. A child with an address above the scan position will be seen later in the same scan. A child with a lower address was passed by, so the scan must go back to the lowest such address. The variable $K_1$ holds that address.

*The steps.*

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

*Invariant.* At the start of each execution of A2, every marked link node with an address less than $K$ has both children marked. Each marked node is either an atom or a node whose children get marked by the time $K$ passes its address.

*Why it holds.* At the start, no node has an address less than $K = 1$, so the statement is empty. In A2, node $K$ gets its children marked, and then $K$ moves to $K_1 \le K + 1$. A node $c$ marked in this step with $c < K$ forces $K_1 \le c$, so $K$ goes back to a place at or below $c$, and the nodes between are checked again. A node $c$ with $c > K$ is passed later. So after the step, each marked link node with an address below the new $K$ has marked children: the nodes below $K_1$ were checked before and keep their marked children, since marks are never removed, and a node that became marked now lies at or above $K_1$.

*Stop.* Each pass of $K$ from a $K_1$ to $M$ ends. $K$ goes back only when a node gets marked, and a node gets marked once. So $K$ goes back at most $N$ times, and $K$ visits at most $(N+1) M$ places.

*Correctness.* When $K > M$, every marked link node has marked children, so the marked set is closed under the links and holds all accessible nodes. Each marked node was reached by a chain of links from an accessible node, so no unreachable node is marked.

*Run.* The marked set at the start of each visit and the nodes that the visit marks are in the table. The word none means that the visit marks nothing.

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

The set at the end is $\{1, 2, 3, 4, 5, 9, 10\}$. Visit 5 marks node 2, which has an address below $K = 5$, so $K_1 = 2$ and the scan goes back. Visits 6 to 16 scan the rest of memory with no new node, and the algorithm stops at $K = 13$. The count is $16$ visits for $M = 12$.

*Cost.* The visits are at most $(N + 1) M$. A chain of nodes that alternates between the high and the low end of memory makes the scan go back about $M/2$ times. Take $M$ even, node $M$ accessible, and ALINK links that go $M \to 1 \to M-1 \to 2 \to M-2 \to \cdots$. Each pass marks one new node below the scan position and goes back to it. A program that counted the visits gave $10, 18, 28, 40, 54, 130$ for $M = 4, 6, 8, 10, 12, 20$. These numbers fit $M^2/4 + 3M/2$, so the time is of order $M^2$ with $N = M$.

**Algorithm C2.2.3.5.8 (marking with a stack, TAOCP Algorithm 2.3.5B).** Input: as for Algorithm A. Output: the same marked set.

Node: Algorithm 2.3.5B · Lean: not yet stated

*The idea.* Keep a stack of the nodes that are marked and whose children have not been looked at. Take one, mark its unmarked children, and push them. The work is proportional to the number of marked nodes. The problem is the space for the stack.

*The steps.*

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

*Invariant.* Every marked link node is either on the stack or has both children marked. A node enters the stack when it is marked, and it leaves when its children are checked, so no node is on the stack twice.

*Why it holds.* After B1 the accessible nodes are marked and on the stack. B4 removes $K$ from the stack and marks and pushes each unmarked child. So the nodes that now lack the property are on the stack. The algorithm stops when the stack is empty, and then every marked link node has marked children. Each execution of B3 removes one node that a mark put in, so B3 runs once for each marked node, and the algorithm stops after $N$ rounds.

*Run.* The stack has its top at the right. The column $K$ is the node that B3 takes.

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

The stack is at most $3$ deep, in step 2. The algorithm took $7$ rounds, one for each marked node.

*Cost.* B3 and B4 run $N$ times each, and B2 runs $N + 1$ times. The time is proportional to $N$, which is the best possible for a method that visits each marked node. The weakness is the stack: its depth can be near $N$ for a structure with a long chain of nodes that each branch, and the collector runs when memory is full.

**Algorithm C2.2.3.5.9 (marking with a stack of fixed size, TAOCP Algorithm 2.3.5C).** Input: as for Algorithm A. Output: the same marked set. A ring of $H$ cells serves as the stack.

Node: Algorithm 2.3.5C · Lean: not yet stated

*The idea.* Use the method of B with a stack that holds at most $H$ entries. When a push finds the ring full, drop the oldest entry, that is, the one at the bottom, and remember its address in $K_1$ as the smallest address where the work may be unfinished. When the stack is empty, sweep from $K_1$ upward as in Algorithm A, and treat each marked link node found as the next $K$. The algorithm is Algorithm A for $H = 0$ and Algorithm B when $H$ is as big as memory.

*The steps.* This version never pushes an atom, which is a change that the section itself allows.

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

*Invariant.* Every marked link node is in one of four states: its children are checked, or it is on the stack, or its address is at least $K_1$, or it is the node $K$ in hand. A node leaves the stack only by C3, which checks it, or by the drop, which lowers $K_1$ to its address or below.

*Why it holds.* Marking a node and pushing it makes it a stack member. The drop keeps the node in the second state or moves it to the third. C5 takes $K_1$ upward past a node only after it checks that node, or after it found that the node is an atom or unmarked: an unmarked node that gets marked later is pushed, so it is in the second state, or dropped and then $K_1$ falls to it. When the stack is empty and $K_1 > M$, the third state is empty, so each marked link node has marked children.

*Stop.* A drop happens only when a node is marked and pushed, so there are at most $N$ drops. Only a drop lowers $K_1$, and between two drops the sweep raises $K_1$ at most $M + 1$ times. So the sweeps cost at most $(N + 1)(M + 1)$ steps, and the algorithm stops.

*Run.* Take $H = 1$. The stack has room for one node. The column $K_1$ shows none while no node was dropped.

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

The first step marks nodes 3 and 9 and pushes both. The ring holds one entry, so the drop removes node 3 and sets $K_1 = 3$. Node 3 comes back at step 4, when the stack is empty and the sweep reaches address 3. Steps 7 to 9 sweep the rest and find that no marked link node has a child that is unmarked. A bigger $H$ makes fewer sweeps: for $H = 2$ the same memory needs no drop at all, and the run is that of Algorithm B with atoms left out.

*Cost.* The cost lies between $N$ and $(N + 1) M$. The text of the section gives no formula, because the cost depends on the shape of the structure. It reports that a value such as $H = 50$ is enough in practice.

**Algorithm C2.2.3.5.10 (marking with the stack in the list heads, TAOCP Algorithm 2.3.5D).** Input: Lists in the one-word format with list heads, and the heads that the variables point at. Output: the S bit is set in every node of every reachable List, and in every word of atomic information that the nodes point at.

Node: Algorithm 2.3.5D · Lean: not yet stated

*The idea.* Algorithm B needs a stack, and a List structure with list heads has a free field in each head: the field REF of a head is a reference count that the collector does not need. The collector chains the heads that still have to be walked through their REF fields, so the stack is spread across the memory and needs no room of its own.

*The steps.*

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

*Invariant.* Every head with S = 1 is either on the chain TOP, or its elements are all marked, or it is the List that D4 is walking. A head enters the chain only when its mark goes from $0$ to $1$, so no head enters twice. The walk marks every element of its List, and it pushes each sub-List head that is not yet marked.

*Why it holds.* The same argument as Algorithm B, with the chain through REF in place of the array, and with the walk through one List in place of the check of two children. The stop of D4 on a head with T = 0 is the return to the head of a circular List, or the end of a straight List at the null link.

*Stop.* A head is pushed once, an element is marked once for each walk that passes it, and each List is walked once, because only a head that went from $S = 0$ to $S = 1$ is walked. So the number of steps is proportional to the number of marked nodes.

*Run.* Use the Lists $P$ and $Q$ of the definition above, with the node table given there. Add a List with the head at node 8, whose single element at node 9 has T = 2 and REF = 14. The variables point at node 1 only. The heads 1 and 4 are pushed, and the head 8 is not.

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

The marked nodes are $1$ to $7$ and the atomic words $11$, $12$ and $13$. The nodes 8 and 9 and the word 14 are garbage. In the row of node 7 the sub-List is $P$ itself, which is marked already, so the cycle of Lists stops there. The REF fields of the heads 1 and 4 are $\Lambda$ at the end, because each was set to $\Lambda$ when it was pushed on the empty chain.

*Cost.* The time is proportional to the number of marked nodes. The cost to remember is that D4 needs the Lists to be well formed: a program that stops in the middle of an insertion cannot call this collector.

**Algorithm C2.2.3.5.11 (marking by link reversal, TAOCP Algorithm 2.3.5E).** Input: nodes with the fields MARK, ATOM, ALINK and BLINK, and a pointer $P_0$. Output: MARK is $1$ in $P_0$ and in every node reachable from it, and all the fields ATOM, ALINK and BLINK have their old values.

Node: Algorithm 2.3.5E · Lean: not yet stated

*The idea.* No stack and no spare field. When the algorithm goes down a link from a node, it stores in that link the address of the node it came from, so the link now points back up. The variable $T$ is the top of this chain of reversed links, and $P$ is the node being visited. When the walk of a subtree ends, the algorithm follows the reversed link back and restores it. The bit ATOM of a node that is being walked through its ALINK is set to $1$ as a note, so that the way back knows which link holds the chain.

*The steps.*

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

*Invariant.* At each arrival at E2, the nodes on the chain from $T$ down, which are $T$, the node that its reversed link names, and so on to null, are exactly the nodes on the path from $P_0$ to $P$. Each node of the chain has one link that was reversed to name the node before it on the path, and that link is the ALINK if ATOM $= 1$ in the node, and the BLINK if ATOM $= 0$. The restored values of the links are the nodes that the path goes through, so a return step puts back the value that the node had.

*Why it holds.* E4 and E5 push $P$ on the chain and move to the child. The reversed link holds the old $T$, and the old child address lies in the new $P$. E6 pops: $Q = T$, the chain moves to the old link value, and the saved child address $P$ goes back into the link. A node of the chain with ATOM $= 1$ returns to E5, because the ALINK subtree is done, and a node with ATOM $= 0$ has the BLINK subtree done, so E6 repeats and goes up again. The proof of the section by induction on the number of nodes shows that $P$ returns to $P_0$, and that the fields have their old values: after the walk of one subtree, the fields of its nodes are restored, and the arrival state $(T, P)$ is the same as the departure state.

*Stop.* Each node is marked once, and the walk down a link needs an unmarked target. Each node is visited at most three times: at the mark, after the return from the ALINK subtree, and after the return from the BLINK subtree. So the number of steps is at most proportional to the number of marked nodes.

*Run.* The start is $P_0 = 1$ in the twelve-node memory above, and the atoms are the nodes 4, 7, 8 and 12. ATOM is $0$ in the link nodes at the start. The table shows the state at each arrival at E2 (the mark of a new node) and at each arrival at E5 or at E6 after a return. A column shows only the changes with respect to the original fields.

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

Check against the invariant. In the row where $P = 2$ and $T = 5$, the path from node 1 is $1, 3, 5, 2$, and the chain is $T = 5$, then ALINK(5) $= 3$, then ALINK(3) $= 1$, then ALINK(1) $= \Lambda$. The chain, read from $T$, is the path read backward. The last row has no changes: ATOM, ALINK and BLINK are as in the table of the memory. The marked set is $\{1, 2, 3, 4, 5, 9, 10\}$, and the node 1 is visited three times: the mark, the return to E5, and the last return.

*Cost.* A node is visited three times, and an atom once. The time is proportional to $N$, with a bigger constant than Algorithm B. The space is the two bits of the nodes and three variables.

**Algorithm C2.2.3.5.12 (compaction by sliding, an exercise of TAOCP Section 2.3.5, exercise 9).** Input: the memory after marking, where each node has the mark $1$ when it is not garbage. Output: the marked nodes sit in consecutive nodes $\mathrm{NODE}(1), \ldots, \mathrm{NODE}(K)$ in the same order, and the links agree with the new places.

Node: 2.3.5-9 · Lean: not yet stated

*The idea.* Give each marked node its new address, which is the number of marked nodes at or below it. Then rewrite each link through this table, and last move the nodes down in order. The order of the moves matters: a node moves to an address at or below its own, and an earlier node moves first, so no move overwrites a node that has not moved.

*The steps.*

```text
M1: c := 0.   for k := 1 to M: if MARK(k) = 1: c := c + 1; NEW[k] := c.
M2: for k := 1 to M with MARK(k) = 1 and NODE(k) not an atom:
      ALINK(k) := NEW[ALINK(k)] if ALINK(k) is not null;  same for BLINK(k).
M3: for k := 1 to M with MARK(k) = 1:  copy NODE(k) to NODE(NEW[k]).
```

*Invariant.* After M1, NEW is increasing on the marked nodes, and NEW$[k] \le k$. At M3, before the node $k$ moves, every node with a marked address below $k$ has moved to its NEW address, and the cells that it overwrites are cells of nodes that have moved or that are garbage.

*Why it holds.* NEW$[k]$ is the count of marked nodes among $1, \ldots, k$, so NEW$[k] \le k$ with equality if and only if all nodes below $k$ are marked. The move of $k$ writes the cell NEW$[k]$, and a live node at that address would have to be a marked node $j$ with NEW$[j] \le$ NEW$[k]$, so $j \le k$. If $j = k$ the move writes the same cell. If $j < k$, the node $j$ moved earlier. The links were rewritten in M2 before any move, so they name the new places.

*Run.* The marked set is $\{1, 2, 3, 4, 5, 9, 10\}$. M1 gives NEW$= 1, 2, 3, 4, 5, 6, 7$ for the nodes $1, 2, 3, 4, 5, 9, 10$. M2 changes the links that name 9 and 10: BLINK(1) $= 9 \to 6$, ALINK(2) $= 10 \to 7$, BLINK(9) $= 10 \to 7$. All other links keep their value. M3 moves only the nodes 9 and 10, to the addresses 6 and 7.

| Node after | kind | ALINK | BLINK | came from |
|---|---|---|---|---|
| 1 | link | 3 | 6 | 1 |
| 2 | link | 7 | $\Lambda$ | 2 |
| 3 | link | 5 | 4 | 3 |
| 4 | atom | | | 4 |
| 5 | link | 2 | 4 | 5 |
| 6 | link | 4 | 7 | 9 |
| 7 | link | 3 | $\Lambda$ | 10 |

The seven nodes fill the addresses 1 to 7, and the addresses 8 to 12 are free in one block. A program that followed the links from node 1 on the new memory meets the same shape as the old one: $1 \to 3 \to 5 \to 2 \to 7 \to 3$ is the cycle $1 \to 3 \to 5 \to 2 \to 10 \to 3$ with the new name of 10.

*Cost.* M1 and M2 and M3 each take one pass over the memory, so the time is proportional to $M$. The gain is one block of free memory, which the later sections of the chapter need for nodes of different sizes.

### The exercises

The table has the 12 exercises of Section 2.3.5. The folder of X1 has no file for this section yet, and the Solution column says so.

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

Exercises 1 and 2 ask what graph theory and threading say about Lists. Do them first, with the node tables of this chapter. Exercises 3 to 5 are on Algorithm E: its proof, a MIX program and its combination with Algorithm B, and the run above is a check for any change. Exercise 6 is the source of the sweep term. Exercises 7 and 8 are variants of Algorithm E for binary trees and for nodes of variable size. Exercise 9 is the compaction, which the chapter solves above. Exercises 10 to 12 are on the copying of Lists, on the equivalence of two Lists and on real-time collection.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. A model of this section needs a memory as a function from addresses to nodes, a reachability relation from the root set, and the statement that a marking algorithm ends with the set of reachable nodes marked and with the old fields restored. The compaction has a clean statement: the rewritten memory is isomorphic to the old one on the marked nodes. No Mathlib name is claimed here.

### Notes and history

The book credits the link-reversal method of Algorithm E to P. Deutsch and, independently, to H. Schorr and W. M. Waite, in 1965. The combination of Algorithms B and E is exercise 5. The book names the two systems of recycling that combine reference counts with a collector, and the later work on collectors for real time, which exercise 12 studies. A copying collector that moves the live nodes to a second memory of equal size, without a marking phase, is exercise 10 and the remark before it. The hand runs of this chapter use a memory of twelve nodes that the chapter made up, and each table was checked with a program that runs the algorithm.
