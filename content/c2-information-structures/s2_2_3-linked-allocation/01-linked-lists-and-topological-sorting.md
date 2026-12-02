---
title: Linked lists and topological sorting
follows: "2.2.3"
nodes: [2.2.3-(1), 2.2.3-(4), 2.2.3-(6), 2.2.3-(7), 2.2.3-(8), 2.2.3-def-cycle, 2.2.3-prog-pushpop, 2.2.3-(14), 2.2.3-(17), 2.2.3-(18), 2.2.3-def-partial-order, 2.2.3-lem-minimal, 2.2.3-thm-embedding, Algorithm 2.2.3T, Program 2.2.3T, 2.2.3-anal-T]
sources: [Knu97]
reads_with: []
requires: [C2.2.2, C1.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Linked lists and topological sorting

### Overview

A linked list keeps one extra field, the link, in each node. The link holds the address of the next node, and the last node holds the null link $\Lambda$. The nodes can lie anywhere in memory, so an insertion or a deletion in the middle of a list changes one or two links and moves no data. Section 2.2.3 of TAOCP shows how a program gets and frees such nodes, how a stack and a queue work on links, and how a large algorithm, the topological sort, keeps all its tables as linked lists. Every operation is small enough to run by hand on a few nodes, and even the topological sort, the largest algorithm of the section, has a running time that comes out exactly.

### The ideas

A sequential list gets its order from the addresses, and a linked list gets its order from the links. The $j$th node of a sequential list is at $L_0 + cj$, but a linked list has no such rule: to reach the $j$th node the program follows $j - 1$ links from the first node. In exchange, a list can grow while other lists grow, and no list owns a fixed area.

That freedom needs a supply of nodes, and the supply is a linked list as well. The free nodes form a chain whose first node is named by a variable AVAIL. To get a node, take the first node of the chain; to free a node, put it first. Both are stack operations on AVAIL, so both take a small fixed time, and one pool serves every list of the program. A program that does not know how many nodes it will need can also keep a variable POOLMAX that marks the first word of memory that no node has used yet; when AVAIL is empty, it takes a node at POOLMAX and moves POOLMAX up by the size of a node.

On top of the pool, a linked stack is a list whose first node is the top. A push takes a node from AVAIL, fills it and links it before the old top, and a pop does the reverse; each changes three links, and the three link values are rotated among three places. A linked queue needs a pointer at the front and a pointer at the rear, and its only delicate point is the empty queue: the rear pointer must name a place where the next insertion can write the link of the first node.

The same tools solve a problem of order. Given objects and a list of pairs $j \prec k$ meaning that $j$ must come before $k$, a topological sort writes the objects in a row so that $j$ stands before $k$ for each pair. Such a row exists exactly when the pairs contain no loop. The algorithm counts, for each object, how many pairs still wait on it, and keeps the objects of count zero in a queue; writing an object lowers the counts of its successors, and that is why it needs a table of successors, which is a set of linked lists.

### Definitions, results and proofs

The ideas above took for granted what a list is; the definition makes it precise as a chain of links that starts at a variable and ends at $\Lambda$.

**Definition C2.2.2.3.1 (a linked list of nodes, TAOCP eqs. 2.2.3(1) to (3)).** A node is a block of words with two parts, INFO and LINK. A linked list with $n$ items is a variable FIRST and $n$ nodes $N_1, \ldots, N_n$ with $\mathrm{FIRST} = \mathrm{LOC}(N_1)$, $\mathrm{LINK}(N_i) = \mathrm{LOC}(N_{i+1})$ for $i < n$, and $\mathrm{LINK}(N_n) = \Lambda$. The empty list has $\mathrm{FIRST} = \Lambda$.

Node: 2.2.3-(1) · Lean: not yet stated

The address $\Lambda$ is a value that no node has, in a program often $0$. The list is the chain of links, and the position of each node in memory has no meaning. To insert a node $P$ after the node $Q$, the program sets $\mathrm{LINK}(P) \leftarrow \mathrm{LINK}(Q)$ and then $\mathrm{LINK}(Q) \leftarrow P$. The order matters, because the first assignment reads the old link of $Q$, which the second destroys.

To see this at work, let FIRST $= 120$ and let the nodes be $120 \to 40 \to 85 \to \Lambda$ with items $a, b, c$, so the list is $a, b, c$. Insert a new node at $60$ with item $x$ after the node at $40$: set $\mathrm{LINK}(60) \leftarrow \mathrm{LINK}(40) = 85$, then $\mathrm{LINK}(40) \leftarrow 60$. The chain is now $120 \to 40 \to 60 \to 85 \to \Lambda$ and the list is $a, b, x, c$. No other node changed, which is the point of links.

Nodes have to come from somewhere, and the free nodes are kept as a stack.

**Definition C2.2.2.3.2 (take a node from AVAIL and return a node, TAOCP eqs. 2.2.3(4) and (5)).** Let AVAIL be the address of the first free node, or $\Lambda$ when there is none. To take a node into the variable $P$: $P \leftarrow \mathrm{AVAIL}$, $\mathrm{AVAIL} \leftarrow \mathrm{LINK}(\mathrm{AVAIL})$. To return the node $P$: $\mathrm{LINK}(P) \leftarrow \mathrm{AVAIL}$, $\mathrm{AVAIL} \leftarrow P$.

Node: 2.2.3-(4) · Lean: not yet stated

The two operations are push and pop on a stack whose nodes are the free nodes. The taken node still holds its old link, so the program must overwrite the link before it uses the node as part of a list. Let AVAIL $= 200$ and the free chain be $200 \to 202 \to 204 \to \Lambda$. A take gives $P = 200$ and AVAIL $= 202$. A return of $200$ gives $\mathrm{LINK}(200) = 202$ and AVAIL $= 200$ again, and the chain is the same as at the start.

The pool can be empty, and the take must say what happens then.

**Definition C2.2.2.3.3 (the test for overflow, TAOCP eq. 2.2.3(6)).** The take of a node has the test: if $\mathrm{AVAIL} = \Lambda$ then OVERFLOW, before $P \leftarrow \mathrm{AVAIL}$. The test makes the take safe, and the program can then stop, or free memory, or ask for more.

Node: 2.2.3-(6) · Lean: not yet stated

In a linked method the overflow means that the whole pool is empty, not that one list is full. This is the main gain over the sequential method of Section 2.2.2, where a list can overflow while other lists have room. With AVAIL $= \Lambda$ the test sends the program to OVERFLOW. With AVAIL $= 204$ and $\mathrm{LINK}(204) = \Lambda$, the take succeeds and leaves AVAIL $= \Lambda$, and the next take overflows.

Linking all the nodes of the pool at the start would take a loop, so the pool can instead grow into memory that nothing has used.

**Definition C2.2.2.3.4 (the pool that grows into free memory, TAOCP eq. 2.2.3(7)).** The program keeps POOLMAX, the address of the first word that no node has used, and SEQMIN, the first word that is not available to nodes. A take is: if $\mathrm{AVAIL} \neq \Lambda$ then take from AVAIL, else $P \leftarrow \mathrm{POOLMAX}$, $\mathrm{POOLMAX} \leftarrow \mathrm{POOLMAX} + c$, and if $\mathrm{POOLMAX} > \mathrm{SEQMIN}$ then OVERFLOW. Nodes have $c$ words.

Node: 2.2.3-(7) · Lean: not yet stated

The first nodes are made on demand and freed nodes are reused first, so no loop is needed to link all the nodes at the start. A node at the address $P$ fits when $P + c \le \mathrm{SEQMIN}$, so the test above is exact. After an overflow the program must put POOLMAX back to its old value, or it must stop. Let $L_0 = 300$, $c = 2$ and $\mathrm{SEQMIN} = 306$, so that the pool has room for three nodes, at $300$, $302$ and $304$. The table shows the state after each operation, with AVAIL as the chain of free nodes, front first.

| Operation | $P$ | AVAIL chain | POOLMAX |
|---|---|---|---|
| start | | empty | 300 |
| take | 300 | empty | 302 |
| take | 302 | empty | 304 |
| return 300 | | 300 | 304 |
| take | 300 | empty | 304 |
| take | 304 | empty | 306 |
| take | none, OVERFLOW | empty | 308 |

The fourth take reuses the node at $300$ and does not move POOLMAX. The last take computes $\mathrm{POOLMAX} = 308 > 306$ and signals overflow, and a program that goes on resets POOLMAX to $306$. The take of the node at $304$, by contrast, is not an overflow, because that node ends at $305$, one word below SEQMIN.

With the pool in place, the linked stack is short.

**Definition C2.2.2.3.5 (push and pop on a linked stack, TAOCP eqs. 2.2.3(8) and (9)).** Let T be the address of the top node, with $T = \Lambda$ for the empty stack. Push of $y$: take a node $P$ from AVAIL (with the test), $\mathrm{INFO}(P) \leftarrow y$, $\mathrm{LINK}(P) \leftarrow T$, $T \leftarrow P$. Pop into $y$: if $T = \Lambda$ then UNDERFLOW; $P \leftarrow T$, $T \leftarrow \mathrm{LINK}(P)$, $y \leftarrow \mathrm{INFO}(P)$, and return $P$ to AVAIL.

Node: 2.2.3-(8) · Lean: not yet stated

The stack is a list whose first node is the top, so push and pop touch only the first node. Push moves a node from the free stack to the item stack, and pop moves it back, so the only limit on the size of the stack is the pool. The run in the next block carries out four of these operations with a pool of three nodes.

What push and pop do to the links is a rotation, and seeing it explains why they are so easy to get right.

**Definition C2.2.2.3.6 (the cycle of three links, a remark on TAOCP eqs. 2.2.3(8) and (9)).** Let $A$ be the value of AVAIL, $t$ the value of T and $x$ the value of $\mathrm{LINK}(A)$ before a push. After the push, the triple $(\mathrm{AVAIL}, \mathrm{T}, \mathrm{LINK}(P))$ has changed from $(A, t, x)$ to $(x, A, t)$, with $P = A$. A pop changes the triple back.

Node: 2.2.3-def-cycle · Lean: not yet stated

Push and pop neither make nor lose a link value; they rotate three values among three places. Hence a push followed by a pop restores the state before the push, except for the item stored in the freed node. Before the first push in the run below the triple is $(200, \Lambda, 202)$, since $\mathrm{LINK}(200) = 202$, and after the push it is $(202, 200, \Lambda)$: the value $202$ went to AVAIL, $200$ went to T and $\Lambda$ went to $\mathrm{LINK}(200)$.

The cost of this freedom is shown by the MIX program.

**Program C2.2.2.3.7 (push and pop in MIX, TAOCP programs 2.2.3(10) and (11)).** A node is one word with $\mathrm{LINK} = (0{:}2)$ and $\mathrm{INFO} = (3{:}5)$. The cells AVAIL and T hold a link in their $(4{:}5)$ field. The cell Y holds the item in its low three bytes. The register rI1 is $P$.

Node: 2.2.3-prog-pushpop · Lean: not yet stated

The register rI2 carries the links that move, so rA is used only for the item. The two fragments are separate pieces of code; each is placed where the program needs it.

```text
* push the item Y
PUSH  LD1  AVAIL         P <- AVAIL
      J1Z  OVERFLOW      no free node
      LD2  0,1(LINK)     rI2 <- LINK(P)
      ST2  AVAIL         AVAIL <- LINK(P)
      LD2  T             rI2 <- T
      ST2  0,1(LINK)     LINK(P) <- T
      LDA  Y             rA <- the item
      STA  0,1(INFO)     INFO(P) <- Y
      ST1  T             T <- P
```

```text
* pop the top item into Y
POP   LD1  T             P <- T
      J1Z  UNDERFLOW     the stack is empty
      LD2  0,1(LINK)     rI2 <- LINK(P)
      ST2  T             T <- LINK(P)
      LDA  0,1(INFO)     rA <- INFO(P)
      STA  Y             Y <- INFO(P)
      LD2  AVAIL         rI2 <- AVAIL
      ST2  0,1(LINK)     LINK(P) <- AVAIL
      ST1  AVAIL         AVAIL <- P
```

Each fragment has eight loads and stores of $2u$ and one jump of $1u$, so push and pop take $17u$ each. The sequential push and pop of Section 2.2.2 take $6u$ and $4u$ with the pointer in a register, so the linked push is about $2.8$ times slower and the linked pop about $4.3$ times slower. That is the price of having no fixed area.

The run starts with the pool as the chain $200 \to 202 \to 204 \to \Lambda$, AVAIL $= 200$ and $T = \Lambda$, and performs push $41$, push $52$, pop, pop, pop. The columns for the nodes show $(\mathrm{LINK}, \mathrm{INFO})$, with a dash when INFO was never set.

| Operation | AVAIL | T | node 200 | node 202 | node 204 | $y$ | time |
|---|---|---|---|---|---|---|---|
| start | 200 | $\Lambda$ | $(202, -)$ | $(204, -)$ | $(\Lambda, -)$ | | |
| push 41 | 202 | 200 | $(\Lambda, 41)$ | $(204, -)$ | $(\Lambda, -)$ | | 17u |
| push 52 | 204 | 202 | $(\Lambda, 41)$ | $(200, 52)$ | $(\Lambda, -)$ | | 17u |
| pop | 202 | 200 | $(\Lambda, 41)$ | $(204, 52)$ | $(\Lambda, -)$ | 52 | 17u |
| pop | 200 | $\Lambda$ | $(202, 41)$ | $(204, 52)$ | $(\Lambda, -)$ | 41 | 17u |
| pop | 200 | $\Lambda$ | $(202, 41)$ | $(204, 52)$ | $(\Lambda, -)$ | UNDERFLOW | 3u |

The items $52$ and $41$ stay in the freed nodes but belong to no list. The last pop stops after $\mathrm{LD1}$ and $\mathrm{J1Z}$, which is $2 + 1 = 3u$. The last push left $\mathrm{LINK}(202) = 200$ and the first pop gave it back the value $204$, which is the old AVAIL, so the rotation of the three links is visible in the table.

A queue needs a pointer at each end, and the empty case is where a naive version breaks. A head cell removes the special case from insertion.

**Definition C2.2.2.3.8 (insertion into a linked queue, TAOCP eq. 2.2.3(14)).** A linked queue has a head cell whose LINK is the front pointer F, and a variable R, the address of the last node. For the empty queue, $F = \Lambda$ and R is the address of the head cell. Insertion of $y$: take a node $P$, $\mathrm{INFO}(P) \leftarrow y$, $\mathrm{LINK}(P) \leftarrow \Lambda$, $\mathrm{LINK}(R) \leftarrow P$, $R \leftarrow P$.

Node: 2.2.3-(14) · Lean: not yet stated

With R at the head cell in the empty case, the assignment $\mathrm{LINK}(R) \leftarrow P$ sets F to $P$ and needs no test, so insertion has no special case: the queue grows at the rear and only R changes. The run after the next definition shows it.

Deletion has to restore the empty case, or the next insertion will fail.

**Definition C2.2.2.3.9 (deletion from a linked queue, TAOCP eq. 2.2.3(17)).** Deletion into $y$: if $F = \Lambda$ then UNDERFLOW; $P \leftarrow F$, $F \leftarrow \mathrm{LINK}(P)$, $y \leftarrow \mathrm{INFO}(P)$, return $P$ to AVAIL. If now $F = \Lambda$, set R to the address of the head cell.

Node: 2.2.3-(17) · Lean: not yet stated

The last step restores the empty case. Without it, R would name the node that was just freed, and the next insertion would write into a free node. The invariant of the queue is that R is the address of the last node when the queue is not empty, and the address of the head cell when it is empty. In the run the head cell is at $50$ and its LINK field is F. The nodes come from the addresses $70$, $74$, $78$, and the pair $(\mathrm{LINK}, \mathrm{INFO})$ is shown for each node in use.

| Operation | F | R | node 70 | node 74 | node 78 | $y$ |
|---|---|---|---|---|---|---|
| start | $\Lambda$ | 50 | | | | |
| insert $a$ at 70 | 70 | 70 | $(\Lambda, a)$ | | | |
| insert $b$ at 74 | 70 | 74 | $(74, a)$ | $(\Lambda, b)$ | | |
| delete | 74 | 74 | freed | $(\Lambda, b)$ | | $a$ |
| delete | $\Lambda$ | 50 | freed | freed | | $b$ |
| delete | $\Lambda$ | 50 | freed | freed | | UNDERFLOW |
| insert $c$ at 78 | 78 | 78 | freed | freed | $(\Lambda, c)$ | |

After the second delete, F is $\Lambda$ and R is reset to $50$. The insertion of $c$ then writes $78$ in the LINK field of the cell $50$, which is F, so the queue is correct again. The items come out in the order of insertion.

Linked lists earn their keep in a larger problem: arranging tasks so that each comes after the tasks it depends on. The constraints form a relation that says what must come before what, and the first question is when such a relation can be met at all.

**Definition C2.2.2.3.10 (partial order, TAOCP Section 2.2.3).** A relation $\preceq$ on a set $S$ is a partial order when it has three properties. It is reflexive: $x \preceq x$ for all $x$. It is antisymmetric: $x \preceq y$ and $y \preceq x$ give $x = y$. It is transitive: $x \preceq y$ and $y \preceq z$ give $x \preceq z$. The relation $x \prec y$ means $x \preceq y$ and $x \neq y$.

Node: 2.2.3-def-partial-order · Lean: not yet stated

The relation $\prec$ is transitive, and no $x$ has $x \prec x$. The algorithm below takes a list of pairs $j \prec k$, not the whole relation, and the list can omit pairs that follow by transitivity; a program reads $j \prec k$ as "$j$ must come before $k$". Divisibility is an example. On $S = \{1, 2, 3, 4, 6, 12\}$ let $x \preceq y$ mean that $x$ divides $y$. Reflexivity and transitivity are clear, and antisymmetry holds because $x \mid y$ and $y \mid x$ give $x = y$ for positive integers. The relation $\prec$ has $12$ pairs: $1 \prec 2, 3, 4, 6, 12$; $2 \prec 4, 6, 12$; $3 \prec 6, 12$; $4 \prec 12$; $6 \prec 12$. Not all elements compare, for $2$ and $3$ are not related, and neither are $4$ and $6$. That is why a partial order can be written in a line in more than one way.

To write a partial order in a line, the first element must be one that nothing precedes, and the next lemma says such an element exists.

**Lemma C2.2.2.3.11 (an element with no predecessor).** Let $S$ be a nonempty finite set with a transitive relation $\prec$ such that $x \prec x$ holds for no $x$. Then some $x \in S$ has no $y$ with $y \prec x$.

Node: 2.2.3-lem-minimal · Lean: not yet stated

*Proof.* The idea is that an element without a predecessor must exist because a chain of predecessors cannot go on for ever in a finite set without a repetition, and a repetition is a loop. Suppose that every element has a predecessor. Pick $x_0$, then choose $x_1 \prec x_0$, then $x_2 \prec x_1$, and so on. The set is finite, so two of the chosen elements are equal: $x_j = x_i$ with $j > i$. By transitivity $x_j \prec x_i$, since $x_j \prec x_{j-1} \prec \cdots \prec x_i$. Hence $x_i \prec x_i$, which the hypothesis excludes. $\square$

With the lemma, the embedding follows by taking such an element first and repeating.

**Theorem C2.2.2.3.12 (embedding in a linear order, TAOCP Section 2.2.3).** Let $S$ be a finite set with a relation $\prec$ that is transitive and has $x \prec x$ for no $x$. Then the elements of $S$ can be written in a row $a_1, a_2, \ldots, a_n$ such that $a_i \prec a_j$ implies $i < j$.

Node: 2.2.3-thm-embedding · Lean: not yet stated

*Proof.* The idea is to peel off an element with no predecessor and use induction on what is left. Induct on $n = |S|$. For $n = 0$ the empty row works. Let $n \ge 1$. By the Lemma, some $a$ has no predecessor. The set $S' = S \setminus \{a\}$ with the same relation satisfies the hypothesis, and it has $n - 1$ elements. By induction, $S'$ has a row $a_2, \ldots, a_n$. Put $a_1 = a$ in front. A pair $a_i \prec a_j$ has $j \ne 1$, since $a_1$ has no predecessor. If $i = 1$ then $i < j$. If $i \ge 2$, both are in $S'$, and $i < j$ by the choice of the row. $\square$

The proof is also an algorithm: remove an element with no predecessor, write it, and repeat. The cost lies in finding such an element each time, and Algorithm T does this in total time linear in the size of the input. The divisibility order above shows how much freedom the choices leave. Every row starts with $1$ and ends with $12$, since $1$ divides all and $12$ is divisible by all, so only the middle four elements $2, 3, 4, 6$ can move, with $2$ before $4$ and $6$ and with $3$ before $6$. If $3$ comes first among them, $2$ must follow, and $4$ and $6$ come in either order: $2$ rows. If $2$ comes first, then $3$, $4$, $6$ follow in any order with $3$ before $6$: $3$ rows. So of the $720$ orders of the six elements exactly $5$ are rows, namely $1\,2\,3\,4\,6\,12$, $1\,2\,3\,6\,4\,12$, $1\,2\,4\,3\,6\,12$, $1\,3\,2\,4\,6\,12$ and $1\,3\,2\,6\,4\,12$.

The algorithm takes its input as a list of pairs, and the next definition fixes the form.

**Definition C2.2.2.3.13 (a list of relations as input, TAOCP eq. 2.2.3(18)).** The input of the topological sort is $n$, the number of objects, numbered $1, \ldots, n$, and $m$ pairs $(j_i, k_i)$ with $1 \le j_i, k_i \le n$. A pair $(j, k)$ means $j \prec k$. A repeated pair counts twice in the count of $k$, and it is also counted down twice.

Node: 2.2.3-(18) · Lean: not yet stated

The pairs come in any order, and the algorithm needs only the pairs, not their transitive closure. A pair $(j, j)$ is a loop of length one and the algorithm finds it as a loop. Let $n = 7$ and let the eight pairs be $(2,5)$, $(1,4)$, $(4,6)$, $(2,4)$, $(5,7)$, $(3,5)$, $(6,7)$, $(1,3)$, which give the arrows $2 \to 5$, $1 \to 4$, and so on. Of the $5040$ orders of $1, \ldots, 7$, exactly $15$ satisfy all eight pairs, and the run of Algorithm T below produces one of them.

### Algorithms and programs

The proof of the embedding removes an element with no predecessor again and again. Algorithm T makes this cheap by keeping the count of waiting predecessors for each object, and by keeping the objects of count zero in a queue.

**Algorithm 2.2.3T (topological sort, TAOCP Algorithm 2.2.3T).** The input is $n$ and $m$ pairs $(j, k)$. The output is a row of all $n$ objects in which $j$ stands before $k$ for each pair, or the objects that lie on or after a loop when no such row exists.

Node: Algorithm 2.2.3T · Lean: not yet stated

Each object $k$ has a count, the number of pairs $(j, k)$ whose $j$ has not been written yet. An object with count $0$ may be written. When an object is written, the algorithm subtracts $1$ from the count of each of its successors. The objects of count $0$ wait in a queue, so none is lost and none is taken twice.

The tables are these. COUNT$[k]$ is the count of $k$. For each $j$ there is a list TOP$[j]$ of the pairs $(j, k)$, a linked stack of nodes with a field SUC (the object $k$) and a field NEXT (the next node). The queue of free objects is linked through QLINK$[k]$, which shares the word of COUNT$[k]$: an object enters the queue when its count is $0$, so the word is free then. The cell $\mathrm{QLINK}[0]$ is the front F of the queue.

```text
T1: for k := 1 to n: COUNT[k] := 0; TOP[k] := null.   N := n.
T2: for each pair (j, k):
      COUNT[k] := COUNT[k] + 1
      take a node P; SUC(P) := k; NEXT(P) := TOP[j]; TOP[j] := P
T3: R := 0; QLINK[0] := 0.
    for k := n down to 1:
      if COUNT[k] = 0: QLINK[R] := k; R := k
    F := QLINK[0]
T4: if F = 0 go to T7.
    write F.   N := N - 1.   P := TOP[F]
T5: while P is not null:
      k := SUC(P); COUNT[k] := COUNT[k] - 1
      if COUNT[k] = 0: QLINK[R] := k; R := k
      P := NEXT(P)
T6: F := QLINK[F]. go to T4.
T7: if N = 0 the row is complete.
    else the N objects with COUNT > 0 contain a loop.
```

The correctness proof needs an invariant that describes the counts and the queue together. At the start of step T4, call the objects that have been written $D$. Then (i) $N = n - |D|$; (ii) for each object $k$ not in $D$, COUNT$[k]$ is the number of pairs $(j, k)$ with $j \notin D$; (iii) the queue, from F on to R, holds each object that is not in $D$ and has count $0$, and no other object, and none twice.

After T3 the set $D$ is empty, (ii) is the definition of the counts, and the queue holds every object with count $0$. In T5, the written object $F$ joins $D$, and each pair $(F, k)$ lowers COUNT$[k]$ by $1$, which keeps (ii). An object enters the queue the moment its count becomes $0$, which happens once, since the count only goes down, and objects of count $0$ at the start entered in T3. The object $F$ leaves the queue only in T6, after T5. So if $F$ is also the rear R when T5 starts, the first successor that enters is linked by QLINK$[F] := k$, and T6 reads that link. If no object waits after $F$, then QLINK$[F]$ is the count field of $F$, which is $0$, and T6 sets $F$ to $0$. The count of a queued object stays $0$, since every pair $(j, k)$ with $j$ written has been counted down, and $j$ is the only way down.

If the algorithm ends with $N = 0$, each object was written once, after all its predecessors, since an object enters the queue only when its count is $0$, that is, when all its predecessors are in $D$. If it ends with $N > 0$, each of the $N$ remaining objects has COUNT $> 0$, hence a predecessor among the remaining objects. Following predecessors from one of them gives an endless chain in a finite set, so a pair of equal elements: a loop $x_1 \prec x_2 \prec \cdots \prec x_1$. This is the argument of the Lemma, used the other way round, and it shows that the row is complete if and only if the pairs have no loop.

The first run takes the example with $n = 7$ and $m = 8$ above. After T2 the counts are COUNT $= [0, 0, 1, 2, 2, 1, 2]$ for the objects $1, \ldots, 7$, and the lists are TOP$[1] = (3, 4)$, TOP$[2] = (4, 5)$, TOP$[3] = (5)$, TOP$[4] = (6)$, TOP$[5] = (7)$, TOP$[6] = (7)$, TOP$[7] = ()$, where a newer pair goes before an older pair in the list. The scan of T3 runs from $k = 7$ down to $1$. It finds $k = 2$ first and $k = 1$ second, both with count $0$, so the queue is $2, 1$ with F $= 2$ and R $= 1$. The table shows the state after step T5 for each written object.

| Written $F$ | $N$ | COUNT changes | Queue after T5 |
|---|---|---|---|
| 2 | 6 | COUNT[4] $2 \to 1$, COUNT[5] $2 \to 1$ | 1 |
| 1 | 5 | COUNT[3] $1 \to 0$, COUNT[4] $1 \to 0$ | 3, 4 |
| 3 | 4 | COUNT[5] $1 \to 0$ | 4, 5 |
| 4 | 3 | COUNT[6] $1 \to 0$ | 5, 6 |
| 5 | 2 | COUNT[7] $2 \to 1$ | 6 |
| 6 | 1 | COUNT[7] $1 \to 0$ | 7 |
| 7 | 0 | none | empty |

The output is $2\,1\,3\,4\,5\,6\,7$ with $N = 0$, and each of the eight pairs has its first element earlier in the row. The queue shows the mechanism: after $F = 1$ it is $3, 4$, the two objects that entered when $1$ was written, and after $F = 4$ it is $5, 6$, where $6$ entered at that moment and $5$ was already waiting.

The second run has a loop, to show what the algorithm reports. Let $n = 4$ and let the pairs be $(1,2)$, $(2,3)$, $(3,2)$, $(4,3)$. The counts are COUNT $= [0, 2, 2, 0]$, the scan of T3 finds $4$ and then $1$, and the queue is $[4, 1]$.

| Written $F$ | $N$ | COUNT changes | Queue after T5 |
|---|---|---|---|
| 4 | 3 | COUNT[3] $2 \to 1$ | 1 |
| 1 | 2 | COUNT[2] $2 \to 1$ | empty |

The queue is empty with $N = 2$. The two objects with count $1$ are $2$ and $3$, and the pairs $(2,3)$ and $(3,2)$ form the loop. The output $4\,1$ is a correct start of any row, but no row has $2$ and $3$.

For the cost, T1 takes $n$ steps, T2 takes $m$ steps, T3 takes $n$ steps, and T4 to T6 take $n$ steps plus one step for each pair, since T5 visits each pair once, when its first object is written. The total is $O(m + n)$, which cannot be improved since the algorithm must read each pair. The exact count for a MIX program comes next.

**Program 2.2.3T (Algorithm T in MIX, TAOCP Program 2.2.3T).** The program uses these tables in memory. The cell NN holds $n$ in its $(4{:}5)$ field. PAIR is a table with one word per pair, with $j$ in $(1{:}2)$ and $k$ in $(4{:}5)$, ended by a word with $j = 0$. The word $X + k$ holds COUNT or QLINK in $(1{:}2)$ and TOP in $(4{:}5)$. A node is a word with SUC in $(1{:}2)$ and NEXT in $(4{:}5)$, and the nodes lie at the addresses after $X + n$. The row is written to the table OUT, ended with $0$. The registers are rI1 $= F$, rI2 $=$ the last node used, rI3 $= R$, rI4 $= k$, rI5 $=$ a pointer into PAIR or OUT, rI6 $= N$.

Node: Program 2.2.3T · Lean: not yet stated

```text
COUNT EQU  1:2
QLINK EQU  1:2
TOP   EQU  4:5
SUC   EQU  1:2
NEXT  EQU  4:5
      LD6  NN(4:5)       N <- n
      ENT4 0,6
1H    STZ  X,4           COUNT[k] <- 0, TOP[k] <- null
      DEC4 1
      J4NN 1B            for k = n down to 0
      ENT2 X,6           the last node used is X + n
      ENT5 PAIR
2H    LD3  0,5(1:2)      j
      J3Z  4F            j = 0 ends the input
      LD4  0,5(4:5)      k
      LDA  X,4(COUNT)
      INCA 1
      STA  X,4(COUNT)    COUNT[k] <- COUNT[k] + 1
      INC2 1             new node
      LDA  X,3(TOP)
      STA  0,2(NEXT)     NEXT(P) <- TOP[j]
      ST4  0,2(SUC)      SUC(P) <- k
      ST2  X,3(TOP)      TOP[j] <- P
      INC5 1
      JMP  2B
4H    ENT4 0,6           k <- n
      ENT3 0             R <- 0
5H    LDA  X,4(COUNT)
      JANZ 6F
      ST4  X,3(QLINK)    QLINK[R] <- k
      ENT3 0,4           R <- k
6H    DEC4 1
      J4P  5B
      LD1  X(QLINK)      F <- QLINK[0]
      ENT5 OUT
7H    ST1  0,5(4:5)      write F
      J1Z  DONE          F = 0 ends the output
      INC5 1
      DEC6 1             N <- N - 1
      LD2  X,1(TOP)      P <- TOP[F]
      J2Z  9F
8H    LD4  0,2(SUC)      k
      LDA  X,4(COUNT)
      DECA 1
      STA  X,4(COUNT)    COUNT[k] <- COUNT[k] - 1
      JANZ SKIP
      ST4  X,3(QLINK)    QLINK[R] <- k
      ENT3 0,4           R <- k
SKIP  LD2  0,2(NEXT)     P <- NEXT(P)
      J2NZ 8B
9H    LD1  X,1(QLINK)    F <- QLINK[F]
      JMP  7B
DONE  HLT
```

The program is short because its tables share words, as the algorithm promised. The fields COUNT and QLINK share the bytes $(1{:}2)$ of a word, and the fields TOP and NEXT share the bytes $(4{:}5)$, as the `EQU` lines show. The loop at 1H clears the cells $X + n$ down to $X + 0$, which includes the front cell $X + 0$. In the scan at 5H the object $k$ gets its QLINK only when its count is $0$, so the field $(1{:}2)$ of $X + k$ is $0$ and the last link of the queue is $\Lambda$ with no extra step. The program does not check PAIR or the node area for overflow, and it needs the nodes to fit above $X + n$.

To find the time, count the instructions in four phases, with $2u$ for LD, ST and STZ and $1u$ for the others, in a run that ends with $N = 0$, and let $a$ be the number of objects with no predecessor. The setup before 2H takes $2 + 1 + 4(n+1) + 1 + 1 = 4n + 9$, since the loop at 1H runs $n + 1$ times at $4u$. The input loop takes $21$ units for each pair and $3$ for the final test, so $21m + 3$. The scan of T3 takes $2 + 5n + 3a$, since each of the $n$ rounds costs $5$ and each of the $a$ objects of count zero costs $3$ more. The output phase takes $14n + 11m + 6 - 3a$: each written object costs $8$ before its loop and $3$ at 9H, each pair costs $11$, the $n - a$ objects that enter the queue in the loop cost $3$ more, and the last visit to 7H and the setup of F and rI5 cost $3 + 3$. The sum of the four phases is $32m + 23n + 20$ without the HLT, and the terms in $a$ cancel.

For the example with $n = 7$, $m = 8$ and $a = 2$ the phases take $37$, $171$, $43$ and $186$ units, in total $437 = 32 \cdot 8 + 23 \cdot 7 + 20$. The program leaves the row $2\,1\,3\,4\,5\,6\,7\,0$ in OUT.

**Analysis C2.2.2.3.14 (the time of Program T, TAOCP Section 2.2.3).** The time of the program above is $32m + 23n + 20$ units for an input without loops. The time is linear in $m$ and $n$. Reading the pairs from tape and printing the output would add terms of their own.

Node: 2.2.3-anal-T · Lean: not yet stated

The loop of 2H runs $m$ times and costs $21$ units each, and the loop of 8H runs once for each pair and costs $11$ units each, so the two loops give the term $32m$. Each object costs $23$ units in the other phases. The formula has no term in $a$ and none in the shape of the graph, so the time depends only on the sizes of the input. For an input with a loop the output ends early, and the program stops with $N > 0$ in rI6. A run on $n = 100$ objects and $m = 300$ pairs takes $32 \cdot 300 + 23 \cdot 100 + 20 = 11\,920$ units.

### The exercises

Exercises 1 to 8, 29 and 30 are the place to start, and the tables of states above are the model for working them: subroutines for push and pop in MIX (2 to 4), an output-restricted deque (5), the inversion of a list (7 and 8), the return of a whole list to AVAIL (29), and a queue whose empty case has no rear pointer (30), which is the best test of the reasoning after Definition C2.2.2.3.9. Exercises 9, 10 and 12 to 16 take partial orders beyond the one theorem proved here: the laws, the arrangements of the subsets of a set, linear orders, the irredundant relations and the incidence matrix. Exercise 11 asks for all the arrangements of a small example, and the hand count for the divisors of $12$ above shows how to organise the work. Exercises 17 to 24 run, analyse and extend Algorithm T and Program T; the run with $n = 7$ and its phase times are the check for any change to the program. Exercise 25 sorts a partial order too large for memory, Exercises 26 and 27 apply the method to the allocation of subroutines from a library, and Exercise 28 applies it to two-person games.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.2.3-1 | 10 | ▶ | informal | not yet stated | X1, Exercise 2.2.3-1 |
| 2.2.3-2 | 22 | | K6 | not yet stated | X1, Exercise 2.2.3-2 |
| 2.2.3-3 | 22 | | K6 | not yet stated | X1, Exercise 2.2.3-3 |
| 2.2.3-4 | 22 | | K6 | not yet stated | X1, Exercise 2.2.3-4 |
| 2.2.3-5 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.2.3-5 |
| 2.2.3-6 | 21 | | K5 | not yet stated | X1, Exercise 2.2.3-6 |
| 2.2.3-7 | 23 | ▶ | K5 | not yet stated | X1, Exercise 2.2.3-7 |
| 2.2.3-8 | 24 | | K6 | not yet stated | X1, Exercise 2.2.3-8 |
| 2.2.3-9 | 20 | | K2 | not yet stated | X1, Exercise 2.2.3-9 |
| 2.2.3-10 | 21 | M | K1 | not yet stated | X1, Exercise 2.2.3-10 |
| 2.2.3-11 | 24 | ▶ | K3 | not yet stated | X1, Exercise 2.2.3-11 |
| 2.2.3-12 | 20 | M | K3 | not yet stated | X1, Exercise 2.2.3-12 |
| 2.2.3-13 | 48 | M | K9 | not yet stated | X1, Exercise 2.2.3-13 |
| 2.2.3-14 | 21 | M | K1 | not yet stated | X1, Exercise 2.2.3-14 |
| 2.2.3-15 | 25 | M | K1 | not yet stated | X1, Exercise 2.2.3-15 |
| 2.2.3-16 | 22 | M | K1 | not yet stated | X1, Exercise 2.2.3-16 |
| 2.2.3-17 | 21 | ▶ | K8 | not yet stated | X1, Exercise 2.2.3-17 |
| 2.2.3-18 | 20 | | K1 | not yet stated | X1, Exercise 2.2.3-18 |
| 2.2.3-19 | 18 | | K7 | not yet stated | X1, Exercise 2.2.3-19 |
| 2.2.3-20 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.2.3-20 |
| 2.2.3-21 | 21 | | K2 | not yet stated | X1, Exercise 2.2.3-21 |
| 2.2.3-22 | 23 | | K6 | not yet stated | X1, Exercise 2.2.3-22 |
| 2.2.3-23 | 27 | ▶ | K5 | not yet stated | X1, Exercise 2.2.3-23 |
| 2.2.3-24 | 24 | | K6 | not yet stated | X1, Exercise 2.2.3-24 |
| 2.2.3-25 | 47 | | K9 | not yet stated | X1, Exercise 2.2.3-25 |
| 2.2.3-26 | 29 | | K5 | not yet stated | X1, Exercise 2.2.3-26 |
| 2.2.3-27 | 25 | | K6 | not yet stated | X1, Exercise 2.2.3-27 |
| 2.2.3-28 | 40 | | K5 | not yet stated | X1, Exercise 2.2.3-28 |
| 2.2.3-29 | 21 | ▶ | K5 | not yet stated | X1, Exercise 2.2.3-29 |
| 2.2.3-30 | 17 | | K5 | not yet stated | X1, Exercise 2.2.3-30 |

### Lean

None of the results of this section is proved in Lean yet. A model of the pool and the lists would take memory as a function from addresses to nodes, with chains of links, and the invariant of the pool would say that the free chain and the used chains are disjoint. The embedding theorem is a different matter: it speaks of a finite strict order and a list, and it could be stated without any model of memory.

### Notes and history

The book credits A. B. Kahn, in 1962, for a technique like Algorithm T (Communications of the ACM 5, pages 558 to 562), and E. Szpilrajn, in 1930, for the proof that each partial order is contained in a linear order. The three-link rotation of push and pop makes the proofs of correctness short, because no link value is made or lost.
