---
title: Lists in consecutive memory
follows: "2.2.2"
nodes: [2.2.2-(1), 2.2.2-(2), 2.2.2-prog-pushpop, 2.2.2-(4), 2.2.2-(2a), 2.2.2-(6a), 2.2.2-(8), 2.2.2-(9), 2.2.2-def-repack, 2.2.2-(13), TAWPWWRR9H, Algorithm 2.2.2G, Algorithm 2.2.2R]
sources: [Knu97]
reads_with: []
requires: [C2.2.1, C1.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Lists in consecutive memory

### Overview

A sequential list keeps its nodes in consecutive places of memory, one after the other. It is the oldest way to store a list and a fast one, since the machine reaches the $j$th node with one addition. The price is room. A list that can grow needs free cells after its last node, and when several lists grow and shrink in one area there is no place for the free cells that suits all of them. Section 2.2.2 of TAOCP studies this price. For one list (a stack, a queue, a circular queue) the cost is only the tests for overflow and underflow; for two stacks that grow toward each other the area is shared with no loss; for $n$ stacks the bases must move. Two ways of moving them follow: the simple method, which shifts the stacks above the full one, and Garwick's method, which repacks all stacks at once with room in proportion to recent growth. The last result counts the moves of the simple method. The reader needs the stack and the queue of Section 2.2.1 and the MIX of C1.

### The ideas

Take one list first. If its nodes have $c$ words and the first node starts at $L_0 + c$, then the $j$th starts at $L_0 + cj$. A stack then needs a single number $T$, the count of its nodes: an insertion adds $1$ to $T$ and stores the item at $X[T]$, and a deletion reads $X[T]$ and subtracts $1$. A queue keeps two numbers, $F$ and $R$, and both only grow. That is fast, but the pointers run out of room sooner or later even when the queue is short, so the cells are set in a circle and a pointer that passes the last cell goes back to the first.

Running out of room has two faces. An insertion into a full area is an overflow, and a deletion from an empty list is an underflow. An underflow is often no error at all, since a program may delete until it happens in order to empty a stack, but an overflow is an error unless the program can make room.

Two stacks can share one area without any rule for who gets how much. Stack 1 starts at the left end and grows right, stack 2 starts at the right end and grows left, and they collide only when the whole area is full. With three or more lists no such trick exists if each list keeps a fixed bottom.

So for many stacks the bottoms have to move. Stack $j$ gets a base $\mathrm{BASE}[j]$ and a top $\mathrm{TOP}[j]$, and its items lie in the cells $\mathrm{BASE}[j] + 1, \ldots, \mathrm{TOP}[j]$; the cells between $\mathrm{TOP}[j]$ and $\mathrm{BASE}[j+1]$ are the room of stack $j$. When stack $i$ is full, the program either finds room in a neighbour and shifts blocks of items by one cell, or moves all the stacks to new bases in one pass. The cost of the first choice is analysed below, and the second is Garwick's method.

### Definitions, results and proofs

Everything in a sequential list rests on one formula, the address of its $j$th node.

**Definition C2.2.2.2.1 (the address of a node, TAOCP eq. 2.2.2(1)).** A sequential list has nodes $X[1], X[2], \ldots, X[n]$ of $c$ words each. If $L_0$ is the base address, then $\mathrm{LOC}(X[j]) = L_0 + cj$, and so $\mathrm{LOC}(X[j+1]) = \mathrm{LOC}(X[j]) + c$.

Node: 2.2.2-(1) · Lean: not yet stated

The address is a linear function of $j$, so no search is needed: a program that reads the $j$th node loads $j$ in an index register and adds a constant. In MIX, with $c = 1$, this is `LD1 J` followed by `LDA L0,1`. For $L_0 = 1000$ and $c = 3$, the node $X[1]$ is at $1003$, $X[2]$ at $1006$ and $X[5]$ at $1015$.

On this layout a stack costs two assignments per operation.

**Definition C2.2.2.2.2 (a sequential stack, TAOCP eqs. 2.2.2(2) and (3)).** A stack in the cells $X[1], \ldots, X[M]$ has a number $T$, the count of its items, with $T = 0$ for the empty stack. The insertion of $y$ is: $T \leftarrow T + 1$, $X[T] \leftarrow y$. The deletion into $y$ is: $y \leftarrow X[T]$, $T \leftarrow T - 1$.

Node: 2.2.2-(2) · Lean: not yet stated

The order of the two assignments matters: the insertion counts up before it stores, and the deletion reads before it counts down. Take the empty stack and insert $a$, then $b$. Then $T = 2$ and $X[1], X[2] = a, b$. A deletion gives $y = b$ and $T = 1$. The cell $X[2]$ still holds $b$, but it is no longer part of the stack, so nothing is erased by a deletion.

As written, the operations do not protect against a full or an empty stack, and the next definition adds the tests.

**Definition C2.2.2.2.3 (the stack with tests, TAOCP eqs. 2.2.2(2a) and (3a)).** In the insertion, after $T \leftarrow T + 1$ the test "if $T > M$ then OVERFLOW" comes before the store. In the deletion, the test "if $T = 0$ then UNDERFLOW" comes before the read.

Node: 2.2.2-(2a) · Lean: not yet stated

When the test finds $T > M$, the value of $T$ is already $M + 1$, so a program that goes on after an overflow must put $T$ back to $M$ or must make room. The run below shows both signals on a stack with $M = 4$ cells. The operations are $a$, $b$, delete, $c$, $d$, $e$, $f$, delete, delete, delete, delete, delete, and each row is the state after the operation.

| Operation | Signal | $T$ | Cells $X[1..4]$, items only |
|---|---|---|---|
| insert $a$ | | 1 | $a$ |
| insert $b$ | | 2 | $a\ b$ |
| delete | gives $b$ | 1 | $a$ |
| insert $c$ | | 2 | $a\ c$ |
| insert $d$ | | 3 | $a\ c\ d$ |
| insert $e$ | | 4 | $a\ c\ d\ e$ |
| insert $f$ | OVERFLOW ($T$ was $5$, set back to $4$) | 4 | $a\ c\ d\ e$ |
| delete | gives $e$ | 3 | $a\ c\ d$ |
| delete | gives $d$ | 2 | $a\ c$ |
| delete | gives $c$ | 1 | $a$ |
| delete | gives $a$ | 0 | empty |
| delete | UNDERFLOW | 0 | empty |

In MIX the two operations are a few instructions each, and their times show how cheap the tests are.

**Program C2.2.2.2.4 (push and pop in MIX).** Let rI1 hold $T$, let `SIZE` hold $M$, and let the cell $X[j]$ be at address `X + j`. The item is in rA. The two fragments are separate pieces of code: each one is placed where the program needs it, and the push does not run on into the pop.

Node: 2.2.2-prog-pushpop · Lean: not yet stated

```text
* insert rA into the stack
      INC1 1          T <- T + 1
      CMP1 SIZE       compare T with M
      JG   OVERFLOW   if T > M
      STA  X,1        X[T] <- rA
```

```text
* delete the top item into rA
      J1Z  UNDERFLOW  if T = 0
      LDA  X,1        rA <- X[T]
      DEC1 1          T <- T - 1
```

A push takes $1 + 2 + 1 + 2 = 6u$ when there is no overflow, since `INC1` and `JG` take $1u$ and `CMP1` and `STA` take $2u$. A pop takes $1 + 2 + 1 = 4u$. Both are independent of the size of the stack.

A queue needs two pointers instead of one, and the first attempt shows why a circle is wanted.

**Definition C2.2.2.2.5 (a queue with moving pointers, TAOCP eqs. 2.2.2(4) and (5)).** A queue keeps two numbers, $F$ and $R$, with $F = R$ for the empty queue. The insertion is $R \leftarrow R + 1$, $X[R] \leftarrow y$. The deletion is $F \leftarrow F + 1$, $y \leftarrow X[F]$.

Node: 2.2.2-(4) · Lean: not yet stated

The items are in the cells $X[F+1], \ldots, X[R]$. Both numbers only grow, so after $M$ insertions the queue has no more room even if it is empty at that moment; only a queue that is often empty can reset $F = R = 0$ and carry on. Start with $F = R = 0$, insert $a$, $b$, $c$ to get $R = 3$, delete twice to get $F = 2$ with $y = a$ and then $y = b$, and insert $d$ to get $R = 4$. The queue holds $c, d$ in the cells $X[3], X[4]$, and the cells $X[1], X[2]$ are free but the pointers are already past them. That wasted space is what the circle removes.

**Definition C2.2.2.2.6 (a circular queue, TAOCP eqs. 2.2.2(6), (7), (6a), (7a)).** A circular queue uses the cells $X[1], \ldots, X[M]$ as a circle, with $X[1]$ after $X[M]$. The insertion is: if $R = M$ then $R \leftarrow 1$, else $R \leftarrow R + 1$; if $R = F$ then OVERFLOW; $X[R] \leftarrow y$. The deletion is: if $F = R$ then UNDERFLOW; if $F = M$ then $F \leftarrow 1$, else $F \leftarrow F + 1$; $y \leftarrow X[F]$. Both numbers start at $1$.

Node: 2.2.2-(6a) · Lean: not yet stated

The items are in the cells that follow $F$ up to $R$, going round the circle, and the state $F = R$ means empty. So a full queue must not have $F = R$, and the test refuses an insertion that would make them equal. For this reason the queue holds at most $M - 1$ items (exercise 2.2.2-1). The cell at $F$ is always free, since it holds the last item that was deleted. The run below takes $M = 5$ and $F = R = 1$.

| Operation | Signal | $F$ | $R$ | Cells $X[1..5]$ |
|---|---|---|---|---|
| insert $A$ | | 1 | 2 | $\cdot\ A\ \cdot\ \cdot\ \cdot$ |
| insert $B$ | | 1 | 3 | $\cdot\ A\ B\ \cdot\ \cdot$ |
| insert $C$ | | 1 | 4 | $\cdot\ A\ B\ C\ \cdot$ |
| insert $D$ | | 1 | 5 | $\cdot\ A\ B\ C\ D$ |
| insert $E$ | OVERFLOW (4 items; $R$ was set to $1$ and is set back to $5$) | 1 | 5 | $\cdot\ A\ B\ C\ D$ |
| delete | gives $A$ | 2 | 5 | $\cdot\ \cdot\ B\ C\ D$ |
| delete | gives $B$ | 3 | 5 | $\cdot\ \cdot\ \cdot\ C\ D$ |
| insert $E$ | | 3 | 1 | $E\ \cdot\ \cdot\ C\ D$ |
| insert $F$ | | 3 | 2 | $E\ F\ \cdot\ C\ D$ |
| insert $G$ | OVERFLOW (4 items; $R$ was set to $3$ and is set back to $2$) | 3 | 2 | $E\ F\ \cdot\ C\ D$ |
| delete | gives $C$ | 4 | 2 | $E\ F\ \cdot\ \cdot\ D$ |
| delete | gives $D$ | 5 | 2 | $E\ F\ \cdot\ \cdot\ \cdot$ |
| delete | gives $E$ | 1 | 2 | $\cdot\ F\ \cdot\ \cdot\ \cdot$ |
| delete | gives $F$ | 2 | 2 | empty |
| delete | UNDERFLOW | 2 | 2 | empty |

The cells show the items only, and a dot is a cell that is not part of the queue. At an overflow the insertion has already moved $R$, so a program that goes on must put $R$ back, as the table does. The maximum of four items with five cells is reached twice, once before and once after both pointers have passed the end of the area, and this is the point of the circle: the queue never exceeds $4$ items, yet it keeps running after $M$ insertions.

The circle lets one queue use its cells again. Two stacks can share their cells in a simpler way, by growing toward each other.

**Example C2.2.2.2.7 (two stacks growing toward each other).** An area of $M = 6$ cells. Stack 1 has the top $T_1$ and uses the cells $1, 2, \ldots$. Stack 2 has the top $T_2$ and uses the cells $6, 5, \ldots$, with $T_2 = 7$ when it is empty. An insertion into stack 1 gives $T_1 \leftarrow T_1 + 1$, and an insertion into stack 2 gives $T_2 \leftarrow T_2 - 1$. Overflow means $T_1 = T_2 - 1$ before the insertion.

| Operation | $T_1$ | $T_2$ | Cells 1 to 6 |
|---|---|---|---|
| start | 0 | 7 | empty |
| insert $p$ in 1 | 1 | 7 | $p\ \cdot\ \cdot\ \cdot\ \cdot\ \cdot$ |
| insert $q$ in 1 | 2 | 7 | $p\ q\ \cdot\ \cdot\ \cdot\ \cdot$ |
| insert $r$ in 1 | 3 | 7 | $p\ q\ r\ \cdot\ \cdot\ \cdot$ |
| insert $u$ in 2 | 3 | 6 | $p\ q\ r\ \cdot\ \cdot\ u$ |
| insert $v$ in 2 | 3 | 5 | $p\ q\ r\ \cdot\ v\ u$ |
| insert $w$ in 2 | 3 | 4 | $p\ q\ r\ w\ v\ u$ |
| insert $s$ in 1 | overflow | | no room: $T_1 = T_2 - 1$ |
| delete from 2 | 3 | 5 | $p\ q\ r\ \cdot\ v\ u$ gives $w$ |
| insert $s$ in 1 | 4 | 5 | $p\ q\ r\ s\ v\ u$ |

In the last row stack 1 holds $4$ items and stack 2 holds $2$. A fixed split of the area into two halves of $3$ cells would have overflowed at the item $s$ of stack 1, so sharing wins here.

Beyond two stacks the bases must move, and then even the address of a node changes its form.

**Example C2.2.2.2.8 (relative addressing, TAOCP eq. 2.2.2(8)).** When the base of a list moves, the base is kept in a word `BASE`, and the program cannot use a constant $L_0$ in the address. In MIX the access to the $I$th word of a list then takes four instructions instead of two.

Node: 2.2.2-(8) · Lean: not yet stated

```text
      LD2  I             rI2 <- I
      LD1  BASE          rI1 <- the base address, a plain number in BASE
      INC1 0,2           rI1 <- BASE + I
      LDA  0,1           rA  <- X[I]
```

With a fixed base the access is `LD1 I` and `LDA L0,1`, in $2 + 2 = 4u$. The code above takes $2 + 2 + 1 + 2 = 7u$ and uses a second index register, and the extra cost is paid at each access. So a fixed base is cheaper, and it is lost when the bases move. Another way is to store BASE into the address field of the `LDA` before it runs, which takes $8u$ and makes the code harder to read. Exercises 3 to 5 study an extension of MIX with double indexing and indirect addressing, which does the addition inside the address computation.

Now the general setting, with $n$ stacks and moving bases, can be stated.

**Definition C2.2.2.2.9 (many stacks in one area, TAOCP eqs. 2.2.2(9), (10), (11)).** There are $n$ stacks in the cells $L_0 + 1, \ldots, L_\infty$. Stack $i$ has the items in the cells $\mathrm{BASE}[i] + 1, \ldots, \mathrm{TOP}[i]$, and $\mathrm{BASE}[n + 1] = L_\infty$. The insertion into stack $i$ is: $\mathrm{TOP}[i] \leftarrow \mathrm{TOP}[i] + 1$; if $\mathrm{TOP}[i] > \mathrm{BASE}[i+1]$ then OVERFLOW, else store $y$ in the cell $\mathrm{TOP}[i]$. The deletion is: if $\mathrm{TOP}[i] = \mathrm{BASE}[i]$ then UNDERFLOW, else read the cell $\mathrm{TOP}[i]$ and subtract $1$ from $\mathrm{TOP}[i]$. At the start $\mathrm{BASE}[j] = \mathrm{TOP}[j] = L_0$ for $1 \le j \le n$.

Node: 2.2.2-(9) · Lean: not yet stated

At the start all the room of the area lies at the right of stack $n$, and a stack is full when $\mathrm{TOP}[i] = \mathrm{BASE}[i+1]$. The two statements for insertion and deletion are (9) and (10), and the start values are (11). With $n = 3$, $L_0 = 0$ and $L_\infty = 6$, the start is $\mathrm{BASE} = (0, 0, 0)$, $\mathrm{TOP} = (0, 0, 0)$ and $\mathrm{BASE}[4] = 6$. Stack 3 can take $6$ items before an overflow, while stacks 1 and 2 overflow at once, so the program must be ready to repack from the first insertion.

What to do at an overflow is the real question, and the simplest answer is to look for room in the nearest stack that has some.

**Definition C2.2.2.2.10 (the simple repacking after an overflow of stack $i$, TAOCP Section 2.2.2).** Choose one of three cases. In case (a), find the smallest $k$ with $i < k \le n$ and $\mathrm{TOP}[k] < \mathrm{BASE}[k+1]$. If it exists, move the cells $\mathrm{BASE}[i+1] + 1, \ldots, \mathrm{TOP}[k]$ up by one cell, last cell first, and add $1$ to $\mathrm{BASE}[j]$ and $\mathrm{TOP}[j]$ for $i < j \le k$. In case (b), when no such $k$ exists, find the largest $k$ with $1 \le k < i$ and $\mathrm{TOP}[k] < \mathrm{BASE}[k+1]$, move the cells $\mathrm{BASE}[k+1] + 1, \ldots, \mathrm{TOP}[i] - 1$ down by one cell, first cell first, and subtract $1$ from $\mathrm{BASE}[j]$ and $\mathrm{TOP}[j]$ for $k < j \le i$. In case (c), when no room exists in any stack, the area is full and the program stops with an overflow.

Node: 2.2.2-def-repack · Lean: not yet stated

The order of the moves matters. In (a) the cells move up, so the last cell goes first, or it would overwrite a cell not yet moved; in (b) the cells move down, so the first cell goes first. Either way one free cell appears at the top of stack $i$, and the stacks between $i$ and $k$ keep their order. In case (b) the insertion has already raised $\mathrm{TOP}[i]$, so the cells to move end at $\mathrm{TOP}[i] - 1$, and the program then lowers $\mathrm{TOP}[i]$ with the others to make the free cell for the new item.

The run below uses three stacks in six cells, from the start of the previous example, with $L_0 = 0$ and $L_\infty = 6$. The operations are: insert $a$ and $b$ in stack 1, $c$ in 3, $d$ in 2, delete from 1, insert $e$ in 3, $f$ and $g$ in 1, $h$ in 2, delete from 2. Each row is the state after the operation, and a dot is a free cell or a cell that is not in a stack.

| Operation | Case | BASE | TOP | Cells 1 to 6 | Words moved so far |
|---|---|---|---|---|---|
| insert $a$ in 1 | (a), $k = 3$ | 0, 1, 1 | 1, 1, 1 | $a\ \cdot\ \cdot\ \cdot\ \cdot\ \cdot$ | 0 |
| insert $b$ in 1 | (a), $k = 3$ | 0, 2, 2 | 2, 2, 2 | $a\ b\ \cdot\ \cdot\ \cdot\ \cdot$ | 0 |
| insert $c$ in 3 | none | 0, 2, 2 | 2, 2, 3 | $a\ b\ c\ \cdot\ \cdot\ \cdot$ | 0 |
| insert $d$ in 2 | (a), $k = 3$ | 0, 2, 3 | 2, 3, 4 | $a\ b\ d\ c\ \cdot\ \cdot$ | 1 |
| delete from 1 | none | 0, 2, 3 | 1, 3, 4 | $a\ \cdot\ d\ c\ \cdot\ \cdot$ | 1 |
| insert $e$ in 3 | none | 0, 2, 3 | 1, 3, 5 | $a\ \cdot\ d\ c\ e\ \cdot$ | 1 |
| insert $f$ in 1 | none | 0, 2, 3 | 2, 3, 5 | $a\ f\ d\ c\ e\ \cdot$ | 1 |
| insert $g$ in 1 | (a), $k = 3$ | 0, 3, 4 | 3, 4, 6 | $a\ f\ g\ d\ c\ e$ | 4 |
| insert $h$ in 2 | (c) | 0, 3, 4 | 3, 4, 6 | unchanged | 4 |
| delete from 2 | none | 0, 3, 4 | 3, 3, 6 | $a\ f\ g\ \cdot\ c\ e$ | 4 |

At the insertion of $g$ the three cells $d$, $c$, $e$ move up one cell each, and $a\ f$ stay. Stack 2 lies between stack 1 and stack 3, the only stack with room, so it moves at each overflow of stack 1. The insertion of $h$ finds no free cell: stack 1 has $3$ cells, stack 2 has $1$ and stack 3 has $2$, and $3 + 1 + 2 = 6$ is the whole area.

If the stacks are expected to be about equal in size, the start of (11), which gives all the room to stack $n$, wastes the first overflows. A better start cuts the area in equal parts.

**Definition C2.2.2.2.11 (an equal start, TAOCP eq. 2.2.2(13)).** To avoid early overflows when the stacks are expected to have about the same size, start with $\mathrm{BASE}[j] = \mathrm{TOP}[j] = L_0 + \lfloor \frac{j-1}{n}(L_\infty - L_0) \rfloor$ for $1 \le j \le n$.

Node: 2.2.2-(13) · Lean: not yet stated

The area is cut in $n$ nearly equal parts. The gain is limited, since it saves at most $L_\infty - L_0$ overflows (exercise 2.2.2-17) and later overflows come from unequal growth, which no start can prevent. With $n = 3$, $L_0 = 0$ and $L_\infty = 12$ the bases are $\lfloor 0 \rfloor, \lfloor 4 \rfloor, \lfloor 8 \rfloor = 0, 4, 8$, and stack 3 has the cells $9$ to $12$.

What does the simple method cost? With the start (11) and random insertions its mean cost has an exact formula, and the formula grows with the square of the number of insertions.

**Theorem C2.2.2.2.12 (the mean number of moves, TAOCP eq. 2.2.2(14)).** Let $m$ insertions be made, each into a stack $a_t \in \{1, \ldots, n\}$, and let each of the $n^m$ sequences $a_1, \ldots, a_m$ be equally likely. Start as in (11) with an area that is large enough for all items, and use the simple repacking of the case (a). The mean number of moved words is
$$\frac{1}{2}\left(1 - \frac{1}{n}\right)\binom{m}{2}.$$

Node: TAWPWWRR9H · Lean: not yet stated

Because the mean number of moves grows as the square of the number of insertions, tight packing of many stacks with one-cell shifts becomes slow when the stacks are large. The theorem is exercise 2.2.2-9, and the model has no deletions. The smallest case can be done by hand. With $n = 2$ and $m = 3$, stack 2 sits above stack 1, so an insertion into stack 1 moves one word for each earlier insertion into stack 2, and the total over the $8$ sequences is the number of pairs of positions $s < t$ with $a_s = 2$ and $a_t = 1$. Each of the $3$ pairs of positions shows this pattern in $2$ sequences, so the total is $6$ and the mean is $\frac34$, which is $\frac12 \cdot \frac12 \cdot 3$. For $n = 3$ and $m = 4$ the formula gives $\frac12 \cdot \frac23 \cdot 6 = 2$, that is, $162$ moved words in all over the $3^4 = 81$ sequences, and for $n = 3$, $m = 5$ and for $n = 4$, $m = 4$ it gives $\frac{10}{3}$ and $\frac94$; a direct count over all sequences agrees in each case.

*Proof.* The idea is that the stacks $1, \ldots, n-1$ are always tight, so an overflow of stack $i$ always shifts everything above it, and the cost of an insertion is easy to count. Claim: at each time $\mathrm{TOP}[k] = \mathrm{BASE}[k+1]$ for $k < n$, and stack $n$ has all the room. This is true at the start by (11). An insertion into stack $n$ needs no move. An insertion into stack $i < n$ overflows, since the stack is tight. In the case (a) the smallest $k > i$ with room is $k = n$, because the stacks $i + 1, \ldots, n - 1$ are tight. So the move shifts all items of the stacks $i + 1, \ldots, n$ up by one cell, and the number of moved words is the number of those items. After the move the stacks $1, \ldots, n - 1$ are tight again, which proves the claim. So the cost of an insertion into stack $i$ is the number of earlier insertions that went into stacks with a number larger than $i$. Take the $t$th insertion. Each of the $t - 1$ earlier insertions goes into a stack of number larger than $a_t$ with probability $(n - a_t)/n$, and $a_t$ is uniform, so the mean of this probability is $\frac1n \sum_{i=1}^{n} \frac{n-i}{n} = \frac{n-1}{2n}$. The mean cost of the $t$th insertion is $(t-1)\frac{n-1}{2n}$. The sum over $t = 1, \ldots, m$ is $\frac{n-1}{2n}\binom m2$, which is the claim. $\square$

### Algorithms and programs

Shifting only the stacks above a full one is wasteful when the same stack overflows again and again. Garwick's method repacks all stacks at once, and gives the most room to the stacks that grew most since the last repacking. The next algorithm finds the new bases, and Algorithm R then moves the stacks.

**Algorithm C2.2.2.2.13 (reallocate the stacks after an overflow, TAOCP Algorithm 2.2.2G).** Stack $i$ has overflowed in the insertion (9), so $\mathrm{TOP}[i]$ is already larger by $1$. The array $\mathrm{OLDTOP}[j]$ holds the value of $\mathrm{TOP}[j]$ at the end of the last repacking. The algorithm finds new bases, calls Algorithm R to move the stacks, and then the insertion can go on. It may also find that the area is full.

Node: Algorithm 2.2.2G · Lean: not yet stated

The free room is shared in two parts. One tenth of it is cut in $n$ equal parts, and nine tenths are shared in proportion to the growth of each stack since the last repacking. A stack that grew fast is likely to grow again, so it gets more room.

```text
G1: SUM := Linf - L0; INC := 0
G2: for j := 1 to n:
      SUM := SUM - (TOP[j] - BASE[j])
      if TOP[j] > OLDTOP[j]: D[j] := TOP[j] - OLDTOP[j]; INC := INC + D[j]
      else D[j] := 0
G3: if SUM < 0: stop, the area is full
G4: alpha := 0.1 * SUM / n;  beta := 0.9 * SUM / INC
G5: NEWBASE[1] := BASE[1]; sigma := 0
    for j := 2 to n:
      tau := sigma + alpha + D[j-1] * beta
      NEWBASE[j] := NEWBASE[j-1] + TOP[j-1] - BASE[j-1] + floor(tau) - floor(sigma)
      sigma := tau
G6: TOP[i] := TOP[i] - 1; run Algorithm R; TOP[i] := TOP[i] + 1
    for j := 1 to n: OLDTOP[j] := TOP[j]
```

The invariant that makes the room come out right is this. After G2, $\mathrm{SUM}$ is the number of free cells, counted as if the new item of stack $i$ were in its stack. In G5, $\tau_j = (j-1)\alpha + \beta \sum_{k<j} D[k]$, so $\tau_j$ grows with $j$, and the room that stack $j - 1$ gets is $\lfloor\tau_j\rfloor - \lfloor\tau_{j-1}\rfloor \ge 0$. The sum of all the room is below $\mathrm{SUM}$, because $\tau_{n+1} = n\alpha + \beta\,\mathrm{INC} = 0.1\,\mathrm{SUM} + 0.9\,\mathrm{SUM} = \mathrm{SUM}$, and the stack $n$ keeps the rest. So the new bases are increasing, each stack has a place for its items, and the stack $i$ has a place for its new item.

The first run moves a stack up. Let $n = 3$, $L_0 = 0$, $L_\infty = 20$, $\mathrm{BASE} = (0, 4, 12)$, $\mathrm{TOP} = (3, 13, 15)$ and $\mathrm{OLDTOP} = (1, 8, 14)$. Stack 2 has overflowed: its cells are $5, \ldots, 12$, and $\mathrm{TOP}[2] = 13 > \mathrm{BASE}[3] = 12$. The steps give:

| Step | Values |
|---|---|
| G1, G2 | $\mathrm{SUM} = 20 - 3 - 9 - 3 = 5$; $D = (2, 5, 1)$; $\mathrm{INC} = 8$ |
| G3 | $\mathrm{SUM} \ge 0$, go on |
| G4 | $\alpha = 0.1 \cdot 5 / 3 = 1/6$; $\beta = 0.9 \cdot 5 / 8 = 9/16$ |
| G5, $j = 2$ | $\tau = 0 + 1/6 + 2 \cdot 9/16 = 31/24$; $\mathrm{NEWBASE}[2] = 0 + 3 + 1 - 0 = 4$ |
| G5, $j = 3$ | $\tau = 31/24 + 1/6 + 5 \cdot 9/16 = 205/48$; $\mathrm{NEWBASE}[3] = 4 + 9 + 4 - 1 = 16$ |

Stack 2 has $\mathrm{TOP}[2] - \mathrm{BASE}[2] = 9$ cells in G5, and the pending item is counted in this size. Stack 1 stays, stack 2 stays, and stack 3 moves up by $4$. After the algorithm, the stack 2 has $\mathrm{TOP}[2] = 13$ and the free cells are $1$ after stack 1, $3$ after stack 2 and $1$ after stack 3, in all $5 = \mathrm{SUM}$. Stack 2, which grew most, received the most room.

The second run moves stacks down. Let $n = 3$, $L_0 = 0$, $L_\infty = 20$, $\mathrm{BASE} = (0, 6, 10)$, $\mathrm{TOP} = (3, 8, 21)$ and $\mathrm{OLDTOP} = (3, 8, 14)$. Stack 3 has overflowed, since $\mathrm{TOP}[3] = 21 > 20$.

| Step | Values |
|---|---|
| G1, G2 | $\mathrm{SUM} = 20 - 3 - 2 - 11 = 4$; $D = (0, 0, 7)$; $\mathrm{INC} = 7$ |
| G4 | $\alpha = 0.4/3 = 2/15$; $\beta = 3.6/7 = 18/35$ |
| G5, $j = 2$ | $\tau = 2/15$; $\mathrm{NEWBASE}[2] = 0 + 3 + 0 - 0 = 3$ |
| G5, $j = 3$ | $\tau = 2/15 + 2/15 + 0 = 4/15$; $\mathrm{NEWBASE}[3] = 3 + 2 + 0 - 0 = 5$ |

Stacks 2 and 3 both move down, and stack 3, which grew most, gets the whole free room.

Steps G1 to G5 take time proportional to $n$. The cost of G6 is the cost of Algorithm R, which moves each item at most once. So one repacking costs $O(n)$ plus the number of items that change place, which is at most $O(n + $ the number of items$)$.

Algorithm G only chooses the new bases. Moving the stacks there without overwriting anything is the job of Algorithm R, and its order of moves is the whole difficulty.

**Algorithm C2.2.2.2.14 (relocate the stacks, TAOCP Algorithm 2.2.2R).** The stacks are moved to the bases $\mathrm{NEWBASE}[j]$ and $\mathrm{BASE}$ and $\mathrm{TOP}$ are adjusted. The stacks that move down are moved first, in the order $1, 2, \ldots, n$. Then the stacks that move up are moved, in the order $n, n-1, \ldots, 1$.

Node: Algorithm 2.2.2R · Lean: not yet stated

A stack that moves down can go to a place that is free after the stacks below it have moved down, and a stack that moves up can go to a place that is free after the stacks above it have moved up. A stack that moves down and a stack that moves up never need the same cell.

```text
R1: j := 1
R2: repeat j := j + 1 until j > n or NEWBASE[j] < BASE[j]
    if j > n go to R4
R3: d := BASE[j] - NEWBASE[j]
    for L := BASE[j]+1 to TOP[j]: CONTENTS(L - d) := CONTENTS(L)
    BASE[j] := NEWBASE[j]; TOP[j] := TOP[j] - d; go to R2
R4: repeat j := j - 1 until j = 1 or NEWBASE[j] > BASE[j]
    if j = 1 stop
R5: d := NEWBASE[j] - BASE[j]
    for L := TOP[j] down to BASE[j]+1: CONTENTS(L + d) := CONTENTS(L)
    BASE[j] := NEWBASE[j]; TOP[j] := TOP[j] + d; go to R4
```

In R4 the index $j$ starts at $n + 1$ after R2 has ended with $j > n$.

The invariant is about the new places. In R2 to R3, the stacks $1, \ldots, j-1$ that had to move down are in their new place, and the others are as they were. A stack $j$ that moves down moves into the cells from $\mathrm{NEWBASE}[j] + 1$ up. This region does not meet the stacks $k < j$ in their new places, since $\mathrm{NEWBASE}[j] \ge \mathrm{NEWBASE}[k] + $ the size of stack $k$. It does not meet the old place of a stack $k < j$ that moves up either, since such a stack has $\mathrm{NEWBASE}[k] > \mathrm{BASE}[k]$, so $\mathrm{NEWBASE}[j] \ge \mathrm{NEWBASE}[k] + \text{size}[k] > \mathrm{TOP}[k]$. The same argument, turned around, holds for the moves up.

The run takes the second run of Algorithm G above, which gives $\mathrm{NEWBASE} = (0, 3, 5)$ with $\mathrm{BASE} = (0, 6, 10)$ and the stack 3 shortened by $1$ to $\mathrm{TOP}[3] = 20$. The cells 1 to 20 are shown by items only: stack 1 is $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3$, stack 2 is $\mathrm{y}_1\mathrm{y}_2$ and stack 3 is $\mathrm{z}_1, \ldots, \mathrm{z}_{10}$.

| Step | $j$ | $d$ | BASE | TOP | Cells 1 to 20 |
|---|---|---|---|---|---|
| start | | | 0, 6, 10 | 3, 8, 20 | $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3\,\cdot\,\cdot\,\cdot\,\mathrm{y}_1\mathrm{y}_2\,\cdot\,\cdot\,\mathrm{z}_1 \ldots \mathrm{z}_{10}$ |
| R3 | 2 | 3 | 0, 3, 10 | 3, 5, 20 | $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3\,\mathrm{y}_1\mathrm{y}_2\,\cdot\cdot\cdot\cdot\cdot\,\mathrm{z}_1 \ldots \mathrm{z}_{10}$ |
| R3 | 3 | 5 | 0, 3, 5 | 3, 5, 15 | $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3\,\mathrm{y}_1\mathrm{y}_2\,\mathrm{z}_1 \ldots \mathrm{z}_{10}\,\cdot\,\cdot\,\cdot\,\cdot\,\cdot$ |

Then R2 ends with $j > n$, and R4 finds no stack that moves up, so the algorithm stops. The moves are $2 + 10 = 12$ words. After the step G6 gives $\mathrm{TOP}[3] = 16$, and the new item $\mathrm{z}_{11}$ goes into the cell $16$.

Correctness rests on the invariant. Each word is moved once at most, and by the invariant it moves to a cell that is free at that time. The order of copying is increasing $L$ in R3 and decreasing $L$ in R5, so that a block that moves by $d$ cells does not overwrite a cell that is not yet copied. The loop in R2 to R3 ends when $j > n$, and the loop in R4 to R5 ends when $j = 1$.

The cost is at most one move of each item, so at most the number of items, plus $O(n)$ for the tests. Stack 1 never moves, so the largest stack should be first if the program knows which it is.

### The exercises

Begin with Exercise 1, the capacity of the circular queue, whose answer the run with $M = 5$ already shows in one case, and with Exercise 19 on indexing from $0$; Exercise 2 then extends the circle to a deque. Exercise 6, which asks which operations in a figure of the book overflow or underflow, is practice in the bookkeeping of moving bases, and the run of three stacks above is a model for it. Exercises 7 and 18 test the understanding of Algorithms G and R: Exercise 7 asks whether $\mathrm{INC}$ can be zero in step G4, which the invariant of G answers, and Exercise 18 bounds the worst case of the two algorithms together. Exercise 9 is Theorem C2.2.2.2.12, so try it before reading the proof; Exercises 10 and 11 vary its model. Exercises 12 to 14 lead further, into the question of how much two stacks growing toward each other gain over two separate areas: Exercise 12 measures the gain through the mean of the larger of the two sizes, Exercise 13 adds random deletions, and Exercise 14 extends the count to $n \ge 2$ tables, while Exercise 16 asks whether two queues, or a stack and a queue, can share an area as well. Exercises 3 to 5 extend MIX with indirect addressing and set the code of eq. (8) against it, Exercise 8 adapts the repacking to queues, Exercise 15, rated 40, is a project that simulates Algorithm G, and Exercise 17 shows that a different start, such as (13), saves at most $L_\infty - L_0$ overflows over the start (11).

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.2.2-1 | 15 | ▶ | K3 | not yet stated | X1, Exercise 2.2.2-1 |
| 2.2.2-2 | 22 | ▶ | K5 | not yet stated | X1, Exercise 2.2.2-2 |
| 2.2.2-3 | 21 | | K6 | not yet stated | X1, Exercise 2.2.2-3 |
| 2.2.2-4 | 25 | | K6 | not yet stated | X1, Exercise 2.2.2-4 |
| 2.2.2-5 | 35 | ▶ | K5 | not yet stated | X1, Exercise 2.2.2-5 |
| 2.2.2-6 | 10 | | K2 | not yet stated | X1, Exercise 2.2.2-6 |
| 2.2.2-7 | 12 | | K2 | not yet stated | X1, Exercise 2.2.2-7 |
| 2.2.2-8 | 26 | ▶ | K5 | not yet stated | X1, Exercise 2.2.2-8 |
| 2.2.2-9 | 27 | ▶ M | K1 | not yet stated | X1, Exercise 2.2.2-9 |
| 2.2.2-10 | 28 | M | K3 | not yet stated | X1, Exercise 2.2.2-10 |
| 2.2.2-11 | 30 | M | K3 | not yet stated | X1, Exercise 2.2.2-11 |
| 2.2.2-12 | 28 | M | K3 | not yet stated | X1, Exercise 2.2.2-12 |
| 2.2.2-13 | 42 | HM | K9 | not yet stated | X1, Exercise 2.2.2-13 |
| 2.2.2-14 | 43 | HM | K4 | not yet stated | X1, Exercise 2.2.2-14 |
| 2.2.2-15 | 40 | | K8 | not yet stated | X1, Exercise 2.2.2-15 |
| 2.2.2-16 | 20 | | K2 | not yet stated | X1, Exercise 2.2.2-16 |
| 2.2.2-17 | 30 | | K1 | not yet stated | X1, Exercise 2.2.2-17 |
| 2.2.2-18 | 30 | ▶ M | K7 | not yet stated | X1, Exercise 2.2.2-18 |
| 2.2.2-19 | 16 | ▶ | K5 | not yet stated | X1, Exercise 2.2.2-19 |

### Lean

Nothing in this section is proved in Lean yet. A formal model would take the area as a function from cells to words and a family of stacks as a pair of sequences BASE and TOP. The theorem to prove about Algorithm R is that it keeps the contents of every stack and sets the bases to the new values. The mean count of moves would be a statement about the average of a function over all sequences of stack numbers, with the formula of the theorem above as its exact value.

### Notes and history

The method of Algorithms G and R is due to J. Garwick. D. S. Wise and D. C. Watson studied it further in 1976, and A. S. Fraenkel suggested in 1979 the use of pairs of stacks that grow toward each other. The mean behaviour of Algorithm G has not been analysed. In practice it moves few items while half of the area is free. Near a full area each overflow starts a long run of Algorithm R and the next overflow comes soon, so a program may give up in step G3 as soon as $\mathrm{SUM}$ falls below a bound that it chooses. The circular queue is the same mechanism as the buffers of Section 1.4.4 in C1.
