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

A sequential list keeps its nodes in consecutive places of memory, one after the other. It is the oldest way to store a list, and it is fast: the machine reaches the $j$th node with one addition. The price is the room. A list that can grow needs room after its last node, and when several lists grow and shrink in one area, there is no place for the room that is right for all of them. Section 2.2.2 of TAOCP studies this price. It first treats one list (a stack, a queue, a circular queue) with the tests for overflow and underflow. Then it treats two stacks that grow toward each other, and then $n$ stacks with moving bases. Here it gives a simple method (move the stacks above the full one) and the method of Garwick (repack all stacks at once, with room in proportion to recent growth). The last part is a count of the moves of the simple method. A reader needs the stack and the queue of Section 2.2.1 and the MIX of C1.

### The ideas

**One list is an array with a pointer.** Let a list have nodes of $c$ words. If the first node starts at $L_0 + c$, the $j$th node starts at $L_0 + cj$. A stack keeps one number $T$, the number of nodes. An insertion adds $1$ to $T$ and stores the item at $X[T]$. A deletion reads $X[T]$ and subtracts $1$. A queue keeps two numbers, $F$ and $R$, and both only grow. This is fast, but the pointers run out of room sooner or later even if the queue is short. So the cells are set in a circle, and a pointer that passes the last cell goes back to the first.

**Overflow and underflow are two tests.** An insertion to a full area is an overflow. A deletion from an empty list is an underflow. An underflow is often not an error: a program deletes until the underflow to empty a stack. An overflow is an error unless the program can make room.

**Two stacks share one area by growing toward each other.** Stack 1 starts at the left end of the area and grows right. Stack 2 starts at the right end and grows left. They collide only when the total is full. This is the best that a fixed place for the bottoms can do: with three or more lists, there is no way to have both a fixed bottom for each list and an overflow only when the total is full.

**Many stacks make the bottoms move.** Give up the fixed bottoms. Stack $j$ has a base $\mathrm{BASE}[j]$ and a top $\mathrm{TOP}[j]$, and its items are in the cells $\mathrm{BASE}[j] + 1, \ldots, \mathrm{TOP}[j]$. The cells between $\mathrm{TOP}[j]$ and $\mathrm{BASE}[j+1]$ are the room of stack $j$. When stack $i$ is full, the program finds room in a neighbour and moves blocks of items by one cell, or it moves all stacks to new bases in one pass.

### Definitions, results and proofs

**Definition C2.2.2.2.1 (the address of a node, TAOCP eq. 2.2.2(1)).** A sequential list has nodes $X[1], X[2], \ldots, X[n]$ of $c$ words each. If $L_0$ is the base address, then $\mathrm{LOC}(X[j]) = L_0 + cj$, and so $\mathrm{LOC}(X[j+1]) = \mathrm{LOC}(X[j]) + c$.

Node: 2.2.2-(1) · Lean: not yet stated

*Explanation.* The address is a linear function of $j$, so no search is needed. A program that reads the $j$th node loads $j$ in an index register and adds a constant. In MIX, with $c = 1$: `LD1 J` then `LDA L0,1`.

*Example.* Let $L_0 = 1000$ and $c = 3$. Then $X[1]$ is at $1003$, $X[2]$ at $1006$ and $X[5]$ at $1015$.

**Definition C2.2.2.2.2 (a sequential stack, TAOCP eqs. 2.2.2(2) and (3)).** A stack in the cells $X[1], \ldots, X[M]$ has a number $T$, the count of its items, with $T = 0$ for the empty stack. The insertion of $y$ is: $T \leftarrow T + 1$, $X[T] \leftarrow y$. The deletion into $y$ is: $y \leftarrow X[T]$, $T \leftarrow T - 1$.

Node: 2.2.2-(2) · Lean: not yet stated

*Explanation.* Two assignments in each case. The deletion reads before it counts down, and the insertion counts up before it stores.

*Example.* Take the empty stack. Insert $a$, then $b$. Then $T = 2$ and $X[1], X[2] = a, b$. A deletion gives $y = b$ and $T = 1$. The cell $X[2]$ still holds $b$, but it is not part of the stack.

**Definition C2.2.2.2.3 (the stack with tests, TAOCP eqs. 2.2.2(2a) and (3a)).** In the insertion, after $T \leftarrow T + 1$ the test "if $T > M$ then OVERFLOW" comes before the store. In the deletion, the test "if $T = 0$ then UNDERFLOW" comes before the read.

Node: 2.2.2-(2a) · Lean: not yet stated

*Explanation.* When the test for overflow finds $T > M$, the value of $T$ is already $M + 1$. A program that goes on after the overflow must put $T$ back to $M$, or must make room.

*Example.* A stack with $M = 4$ cells gets the operations $a$, $b$, delete, $c$, $d$, $e$, $f$, delete, delete, delete, delete, delete. Each row is the state after the operation. A dash shows a deletion.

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

*Cost.* A push takes $1 + 2 + 1 + 2 = 6u$ when there is no overflow, since `INC1` and `JG` take $1u$ and `CMP1` and `STA` take $2u$. A pop takes $1 + 2 + 1 = 4u$.

**Definition C2.2.2.2.5 (a queue with moving pointers, TAOCP eqs. 2.2.2(4) and (5)).** A queue keeps two numbers, $F$ and $R$, with $F = R$ for the empty queue. The insertion is $R \leftarrow R + 1$, $X[R] \leftarrow y$. The deletion is $F \leftarrow F + 1$, $y \leftarrow X[F]$.

Node: 2.2.2-(4) · Lean: not yet stated

*Explanation.* The items are in the cells $X[F+1], \ldots, X[R]$. Both numbers only grow. After $M$ insertions the queue has no more room, even if it is empty at that time. The exception is a queue that is often empty, and then the program can reset $F = R = 0$.

*Example.* Start with $F = R = 0$. Insert $a$, $b$, $c$: $R = 3$. Delete: $F = 1$, $y = a$. Delete: $F = 2$, $y = b$. Insert $d$: $R = 4$. The queue holds $c, d$ in the cells $X[3], X[4]$. The cells $X[1], X[2]$ are free but the pointers are past them.

**Definition C2.2.2.2.6 (a circular queue, TAOCP eqs. 2.2.2(6), (7), (6a), (7a)).** A circular queue uses the cells $X[1], \ldots, X[M]$ as a circle, with $X[1]$ after $X[M]$. The insertion is: if $R = M$ then $R \leftarrow 1$, else $R \leftarrow R + 1$; if $R = F$ then OVERFLOW; $X[R] \leftarrow y$. The deletion is: if $F = R$ then UNDERFLOW; if $F = M$ then $F \leftarrow 1$, else $F \leftarrow F + 1$; $y \leftarrow X[F]$. Both numbers start at $1$.

Node: 2.2.2-(6a) · Lean: not yet stated

*Explanation.* The items are in the cells that follow $F$ up to $R$, going round the circle. The state $F = R$ is the empty queue. So a full queue must not have $F = R$, and the test for overflow refuses an insertion that would make them equal. For this reason the queue holds at most $M - 1$ items (exercise 2.2.2-1). The cell at $F$ is always free, since it holds the last item that was deleted.

*Example.* Take $M = 5$ and $F = R = 1$.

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

The cells show the items only, and a dot is a cell that is not part of the queue. At an overflow the insertion has already moved $R$, so a program that goes on after the overflow must put $R$ back, as the table does. The maximum of four items with $M = 5$ is reached twice. The two pointers pass the end of the area and come back, so the run uses a queue that is never longer than $4$ with $5$ cells.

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

Stack 1 holds $4$ items and stack 2 holds $2$ in the last row. A split of the area into two halves of $3$ cells each would have overflowed at the item $s$ of stack 1.

**Example C2.2.2.2.8 (relative addressing, TAOCP eq. 2.2.2(8)).** When the base of a list moves, the base is kept in a word `BASE`, and the program cannot use a constant $L_0$ in the address. In MIX the access to the $I$th word of a list then takes four instructions instead of two.

Node: 2.2.2-(8) · Lean: not yet stated

```text
      LD2  I             rI2 <- I
      LD1  BASE          rI1 <- the base address, a plain number in BASE
      INC1 0,2           rI1 <- BASE + I
      LDA  0,1           rA  <- X[I]
```

With a fixed base the access is `LD1 I` and `LDA L0,1`, in $2 + 2 = 4u$. The code above takes $2 + 2 + 1 + 2 = 7u$, and it uses a second index register. The extra cost is paid at each access. So a fixed base is cheaper, and it is lost when the bases move. The code does not change its own instructions: another way is to store BASE into the address field of the `LDA` before it runs, and that way takes $8u$ and makes the code harder to read. Exercises 3 to 5 study an extension of MIX with double indexing and indirect addressing, which does the addition inside the address computation.

**Definition C2.2.2.2.9 (many stacks in one area, TAOCP eqs. 2.2.2(9), (10), (11)).** There are $n$ stacks in the cells $L_0 + 1, \ldots, L_\infty$. Stack $i$ has the items in the cells $\mathrm{BASE}[i] + 1, \ldots, \mathrm{TOP}[i]$, and $\mathrm{BASE}[n + 1] = L_\infty$. The insertion into stack $i$ is: $\mathrm{TOP}[i] \leftarrow \mathrm{TOP}[i] + 1$; if $\mathrm{TOP}[i] > \mathrm{BASE}[i+1]$ then OVERFLOW, else store $y$ in the cell $\mathrm{TOP}[i]$. The deletion is: if $\mathrm{TOP}[i] = \mathrm{BASE}[i]$ then UNDERFLOW, else read the cell $\mathrm{TOP}[i]$ and subtract $1$ from $\mathrm{TOP}[i]$. At the start $\mathrm{BASE}[j] = \mathrm{TOP}[j] = L_0$ for $1 \le j \le n$.

Node: 2.2.2-(9) · Lean: not yet stated

*Explanation.* All the room of the area is at the right of stack $n$ at the start. A stack that is full is a stack with $\mathrm{TOP}[i] = \mathrm{BASE}[i+1]$. The two statements for the insertion and the deletion are (9) and (10), and the start values are (11).

*Example.* With $n = 3$, $L_0 = 0$ and $L_\infty = 6$: $\mathrm{BASE} = (0, 0, 0)$, $\mathrm{TOP} = (0, 0, 0)$ and $\mathrm{BASE}[4] = 6$. Stack 3 can take $6$ items before an overflow, and stacks 1 and 2 overflow at once.

**Definition C2.2.2.2.10 (the simple repacking after an overflow of stack $i$, TAOCP Section 2.2.2).** Choose one of three cases. In case (a), find the smallest $k$ with $i < k \le n$ and $\mathrm{TOP}[k] < \mathrm{BASE}[k+1]$. If it exists, move the cells $\mathrm{BASE}[i+1] + 1, \ldots, \mathrm{TOP}[k]$ up by one cell, last cell first, and add $1$ to $\mathrm{BASE}[j]$ and $\mathrm{TOP}[j]$ for $i < j \le k$. In case (b), when no such $k$ exists, find the largest $k$ with $1 \le k < i$ and $\mathrm{TOP}[k] < \mathrm{BASE}[k+1]$, move the cells $\mathrm{BASE}[k+1] + 1, \ldots, \mathrm{TOP}[i] - 1$ down by one cell, first cell first, and subtract $1$ from $\mathrm{BASE}[j]$ and $\mathrm{TOP}[j]$ for $k < j \le i$. In case (c), when no room exists in any stack, the area is full and the program stops with an overflow.

Node: 2.2.2-def-repack · Lean: not yet stated

*Explanation.* The order of the moves matters. In (a) the cells move up, so the last cell goes first, or it would overwrite a cell not yet moved. In (b) the cells move down, so the first cell goes first. The moves make one free cell at the top of stack $i$, and the stacks between $i$ and $k$ keep their order. In case (b) the insertion has already raised $\mathrm{TOP}[i]$, so the cells to move end at $\mathrm{TOP}[i] - 1$, and the program then lowers $\mathrm{TOP}[i]$ with the others to make the free cell for the new item.

*Example.* Three stacks in six cells, from the start of the previous example, with $L_0 = 0$ and $L_\infty = 6$. The run is: insert $a$ and $b$ in stack 1, $c$ in 3, $d$ in 2, delete from 1, insert $e$ in 3, $f$ and $g$ in 1, $h$ in 2, delete from 2. Each row is the state after the operation. A dot is a free cell or a cell that is not in a stack.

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

**Definition C2.2.2.2.11 (an equal start, TAOCP eq. 2.2.2(13)).** To avoid early overflows when the stacks are expected to have about the same size, start with $\mathrm{BASE}[j] = \mathrm{TOP}[j] = L_0 + \lfloor \frac{j-1}{n}(L_\infty - L_0) \rfloor$ for $1 \le j \le n$.

Node: 2.2.2-(13) · Lean: not yet stated

*Explanation.* The area is cut in $n$ nearly equal parts. The start saves at most a fixed number of overflows, since the later overflows are due to unequal growth.

*Example.* With $n = 3$, $L_0 = 0$ and $L_\infty = 12$ the bases are $\lfloor 0 \rfloor, \lfloor 4 \rfloor, \lfloor 8 \rfloor = 0, 4, 8$. Stack 3 has the cells $9$ to $12$.

**Theorem C2.2.2.2.12 (the mean number of moves, TAOCP eq. 2.2.2(14)).** Let $m$ insertions be made, each into a stack $a_t \in \{1, \ldots, n\}$, and let each of the $n^m$ sequences $a_1, \ldots, a_m$ be equally likely. Start as in (11) with an area that is large enough for all items, and use the simple repacking of the case (a). The mean number of moved words is
$$\frac{1}{2}\left(1 - \frac{1}{n}\right)\binom{m}{2}.$$

Node: TAWPWWRR9H · Lean: not yet stated

*Explanation.* The number of moves grows as the square of the number of insertions, so tight packing of many stacks with one-cell shifts gets slow when the stacks are large. The theorem is exercise 2.2.2-9. The model has no deletions.

*Example.* For $n = 3$ and $m = 4$ the value is $\frac12 \cdot \frac23 \cdot 6 = 2$. A check by python over all $3^4 = 81$ sequences gives the total $162$ moves, the mean $2$. For $n = 2$ and $m = 3$ the value is $\frac12 \cdot \frac12 \cdot 3 = \frac34$. For $n = 3$ and $m = 5$ it is $\frac{10}{3}$, and for $n = 4$ and $m = 4$ it is $\frac94$, and python gives the same values.

*Proof.* Claim: at each time the stacks $1, \ldots, n - 1$ are tight, that is $\mathrm{TOP}[k] = \mathrm{BASE}[k+1]$ for $k < n$, and stack $n$ has all the room. This is true at the start by (11). An insertion into stack $n$ needs no move. An insertion into stack $i < n$ overflows, since the stack is tight. In the case (a) the smallest $k > i$ with room is $k = n$, because the stacks $i + 1, \ldots, n - 1$ are tight. So the move shifts all items of the stacks $i + 1, \ldots, n$ up by one cell, and the number of moved words is the number of those items. After the move the stacks $1, \ldots, n - 1$ are tight again. So the cost of an insertion into stack $i$ is the number of earlier insertions that went into the stacks with a number larger than $i$. Take the $t$th insertion. Each of the $t - 1$ earlier insertions goes into a stack of the number larger than $a_t$ with probability $(n - a_t)/n$, and $a_t$ is uniform, so the mean of this probability is $\frac1n \sum_{i=1}^{n} \frac{n-i}{n} = \frac{n-1}{2n}$. The mean cost of the $t$th insertion is $(t-1)\frac{n-1}{2n}$. The sum over $t = 1, \ldots, m$ is $\frac{n-1}{2n}\binom m2$, which is the claim. $\square$

### Algorithms and programs

**Algorithm C2.2.2.2.13 (reallocate the stacks after an overflow, TAOCP Algorithm 2.2.2G).** Stack $i$ has overflowed in the insertion (9), so $\mathrm{TOP}[i]$ is already larger by $1$. The array $\mathrm{OLDTOP}[j]$ holds the value of $\mathrm{TOP}[j]$ at the end of the last repacking. The algorithm finds new bases, calls Algorithm R to move the stacks, and then the insertion can go on. It may also find that the area is full.

Node: Algorithm 2.2.2G · Lean: not yet stated

*The idea.* The free room is shared in two parts. One tenth of it is cut in $n$ equal parts, and nine tenths are shared in proportion to the growth of each stack since the last repacking. A stack that grew fast is likely to grow again, so it gets more room.

*The steps.*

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

*Invariant.* After G2, $\mathrm{SUM}$ is the number of free cells, counted as if the new item of stack $i$ were in its stack. In G5, $\tau_j = (j-1)\alpha + \beta \sum_{k<j} D[k]$, so $\tau_j$ grows with $j$, and the room that stack $j - 1$ gets is $\lfloor\tau_j\rfloor - \lfloor\tau_{j-1}\rfloor \ge 0$. The sum of all the room is below $\mathrm{SUM}$, because $\tau_{n+1} = n\alpha + \beta\,\mathrm{INC} = 0.1\,\mathrm{SUM} + 0.9\,\mathrm{SUM} = \mathrm{SUM}$, and the stack $n$ keeps the rest. So the new bases are increasing, each stack has a place for its items, and the stack $i$ has a place for its new item.

*A worked run, with moves up.* Let $n = 3$, $L_0 = 0$, $L_\infty = 20$, $\mathrm{BASE} = (0, 4, 12)$, $\mathrm{TOP} = (3, 13, 15)$ and $\mathrm{OLDTOP} = (1, 8, 14)$. Stack 2 overflowed: its cells are $5, \ldots, 12$, and $\mathrm{TOP}[2] = 13 > \mathrm{BASE}[3] = 12$. The steps give:

| Step | Values |
|---|---|
| G1, G2 | $\mathrm{SUM} = 20 - 3 - 9 - 3 = 5$; $D = (2, 5, 1)$; $\mathrm{INC} = 8$ |
| G3 | $\mathrm{SUM} \ge 0$, go on |
| G4 | $\alpha = 0.1 \cdot 5 / 3 = 1/6$; $\beta = 0.9 \cdot 5 / 8 = 9/16$ |
| G5, $j = 2$ | $\tau = 0 + 1/6 + 2 \cdot 9/16 = 31/24$; $\mathrm{NEWBASE}[2] = 0 + 3 + 1 - 0 = 4$ |
| G5, $j = 3$ | $\tau = 31/24 + 1/6 + 5 \cdot 9/16 = 205/48$; $\mathrm{NEWBASE}[3] = 4 + 9 + 4 - 1 = 16$ |

Stack 2 has $\mathrm{TOP}[2] - \mathrm{BASE}[2] = 9$ cells in G5, and the pending item is counted in this size. Stack 1 stays, stack 2 stays, and stack 3 moves up by $4$. After the algorithm, the stack 2 has $\mathrm{TOP}[2] = 13$ and the free cells are $1$ after stack 1, $3$ after stack 2 and $1$ after stack 3, in all $5 = \mathrm{SUM}$.

*A worked run, with moves down.* Let $n = 3$, $L_0 = 0$, $L_\infty = 20$, $\mathrm{BASE} = (0, 6, 10)$, $\mathrm{TOP} = (3, 8, 21)$ and $\mathrm{OLDTOP} = (3, 8, 14)$. Stack 3 has overflowed, since $\mathrm{TOP}[3] = 21 > 20$.

| Step | Values |
|---|---|
| G1, G2 | $\mathrm{SUM} = 20 - 3 - 2 - 11 = 4$; $D = (0, 0, 7)$; $\mathrm{INC} = 7$ |
| G4 | $\alpha = 0.4/3 = 2/15$; $\beta = 3.6/7 = 18/35$ |
| G5, $j = 2$ | $\tau = 2/15$; $\mathrm{NEWBASE}[2] = 0 + 3 + 0 - 0 = 3$ |
| G5, $j = 3$ | $\tau = 2/15 + 2/15 + 0 = 4/15$; $\mathrm{NEWBASE}[3] = 3 + 2 + 0 - 0 = 5$ |

Stacks 2 and 3 both move down, and stack 3, which grew most, gets the whole free room.

*Cost.* Steps G1 to G5 take time proportional to $n$. The cost of G6 is the cost of Algorithm R, which moves each item at most once. So one repacking costs $O(n)$ plus the number of items that change place, and at most $O(n + $ the number of items$)$.

**Algorithm C2.2.2.2.14 (relocate the stacks, TAOCP Algorithm 2.2.2R).** The stacks are moved to the bases $\mathrm{NEWBASE}[j]$ and $\mathrm{BASE}$ and $\mathrm{TOP}$ are adjusted. The stacks that move down are moved first, in the order $1, 2, \ldots, n$. Then the stacks that move up are moved, in the order $n, n-1, \ldots, 1$.

Node: Algorithm 2.2.2R · Lean: not yet stated

*The idea.* A stack that moves down can go to a place that is free after the stacks below it have moved down. A stack that moves up can go to a place that is free after the stacks above it have moved up. A stack that moves down and a stack that moves up never need the same cell.

*The steps.*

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

*Invariant.* In R2 to R3, the stacks $1, \ldots, j-1$ that had to move down are in their new place, and the others are as they were. A stack $j$ that moves down moves into the cells from $\mathrm{NEWBASE}[j] + 1$ up. This region does not meet the stacks $k < j$ in their new places, since $\mathrm{NEWBASE}[j] \ge \mathrm{NEWBASE}[k] + $ the size of stack $k$. It does not meet the old place of a stack $k < j$ that moves up either, since such a stack has $\mathrm{NEWBASE}[k] > \mathrm{BASE}[k]$, so $\mathrm{NEWBASE}[j] \ge \mathrm{NEWBASE}[k] + \text{size}[k] > \mathrm{TOP}[k]$. The same argument, turned around, holds for the moves up.

*A worked run.* The second run of Algorithm G above gives $\mathrm{NEWBASE} = (0, 3, 5)$ with $\mathrm{BASE} = (0, 6, 10)$ and the stack 3 shortened by $1$ to $\mathrm{TOP}[3] = 20$. The cells 1 to 20 are shown by items only: stack 1 is $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3$, stack 2 is $\mathrm{y}_1\mathrm{y}_2$ and stack 3 is $\mathrm{z}_1, \ldots, \mathrm{z}_{10}$.

| Step | $j$ | $d$ | BASE | TOP | Cells 1 to 20 |
|---|---|---|---|---|---|
| start | | | 0, 6, 10 | 3, 8, 20 | $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3\,\cdot\,\cdot\,\cdot\,\mathrm{y}_1\mathrm{y}_2\,\cdot\,\cdot\,\mathrm{z}_1 \ldots \mathrm{z}_{10}$ |
| R3 | 2 | 3 | 0, 3, 10 | 3, 5, 20 | $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3\,\mathrm{y}_1\mathrm{y}_2\,\cdot\cdot\cdot\cdot\cdot\,\mathrm{z}_1 \ldots \mathrm{z}_{10}$ |
| R3 | 3 | 5 | 0, 3, 5 | 3, 5, 15 | $\mathrm{x}_1\mathrm{x}_2\mathrm{x}_3\,\mathrm{y}_1\mathrm{y}_2\,\mathrm{z}_1 \ldots \mathrm{z}_{10}\,\cdot\,\cdot\,\cdot\,\cdot\,\cdot$ |

Then R2 ends with $j > n$, and R4 finds no stack that moves up, so the algorithm stops. The moves are $2 + 10 = 12$ words. After the step G6 gives $\mathrm{TOP}[3] = 16$, and the new item $\mathrm{z}_{11}$ goes into the cell $16$.

*Correctness.* Each word is moved once at most. It is moved to a cell that is free at that time, by the invariant. The order of copying in R3 is increasing $L$ and in R5 decreasing $L$, so that a block that moves by $d$ cells does not overwrite a cell that is not yet copied. The loop in R2 to R3 ends when $j > n$, and the loop in R4 to R5 ends when $j = 1$.

*Cost.* At most one move of each item, so at most the number of items, plus $O(n)$ for the tests. Stack 1 never moves, so the largest stack should be first if the program knows which it is.

### The exercises

The table has the 19 exercises of Section 2.2.2. The kind is the `exkind` of the solution file in X1.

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

Exercise 1 asks for the capacity of the circular queue, and the run above shows the answer for $M = 5$: four items. Exercise 2 extends the circular queue to a deque. Exercises 3 to 5 extend MIX with indirect addressing and compare it with the code of eq. (8). Exercise 6 asks which operations in the figure of the book overflow or underflow, and the table of the three stacks above is a model for the work. Exercise 7 asks if $\mathrm{INC}$ can be zero in step G4: the stack that overflowed has grown by at least one cell since the last repacking, so $\mathrm{INC} \ge 1$. Exercise 8 adapts the repacking to queues. Exercises 9 to 11 are the model of the mean number of moves, and the theorem above is exercise 9. Exercise 12 measures the gain of two stacks that grow toward each other over two separate areas, through the mean of the larger of the two sizes. Exercise 13 adds random deletions to that model, and exercise 14 extends exercise 12 to $n \ge 2$ tables. Exercise 15 is a simulation of Algorithm G. Exercise 16 asks if two queues, or a stack and a queue, can share one area as well as two stacks do. Exercise 17 shows that a different start, such as (13), saves at most $L_\infty - L_0$ overflows over the start (11). Exercise 18 bounds the time of Algorithms G and R in the worst case. Exercise 19 is about indexing from $0$.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. A model of this section would need an area as a function from cells to words, a list of stacks as a pair of sequences BASE and TOP, and Algorithm R as a function on such states. The theorem to state is that Algorithm R keeps the contents of each stack and sets the bases to the new values. The count of moves in the theorem above would be a statement about the mean of a function over all sequences of stack numbers. These statements are not stated yet.

### Notes and history

The method of Algorithms G and R is due to J. Garwick. D. S. Wise and D. C. Watson studied it further in 1976, and A. S. Fraenkel suggested in 1979 to use pairs of stacks that grow toward each other. The mean behaviour of Algorithm G has no analysis. In practice it moves few items while half of the area is free. Near a full area each overflow starts a long run of Algorithm R and the next overflow comes soon, so a program may give up in step G3 as soon as $\mathrm{SUM}$ falls below a bound that it chooses. The circular queue is the same mechanism as the buffers of Section 1.4.4 in C1.
