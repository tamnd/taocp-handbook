---
title: Circular lists and polynomial arithmetic
follows: "2.2.4"
nodes: [2.2.4-(1), 2.2.4-ops-abc, 2.2.4-(2), 2.2.4-(3), 2.2.4-(4), 2.2.4-(5), Algorithm 2.2.4A, Algorithm 2.2.4M, Program 2.2.4A, 2.2.4-anal-A]
sources: [Knu97]
reads_with: []
requires: [C2.2.3, C1.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Circular lists and polynomial arithmetic

### Overview

Make the last node of a linked list point to the first, and the list has no end. No node holds the link $\Lambda$, so a loop along the links never stops by itself and must stop when it returns to the node where it began. In exchange, a pointer to any node reaches all the others, and the structure no longer has a first or a last node of its own. Two uses make the exchange worthwhile. A circular list with a pointer to its last node is a queue that needs one pointer instead of two, and it can be erased or joined to another circular list in constant time. A circular list with a sentinel node is the natural form of a polynomial, because the sentinel ends every pass over the terms and removes the case of the empty polynomial.

### The ideas

Start with the pointer. Let PTR hold the address of the last node of a circular list. Then $\mathrm{LINK}(\mathrm{PTR})$ is the first node, so one pointer gives access to both ends, and inserting at the right end is inserting at the left end followed by one move of PTR. The two pointers F and R of a linear queue are replaced by one.

The price is the empty list, which has no last node and so needs a value of its own. If PTR is $\Lambda$ for the empty list, each of the three operations needs one extra test; without the test, deleting the last node leaves PTR pointing at a node that is already free.

Closedness pays off in the next place. Interchanging two link values merges two circles into one, or cuts one circle into two, and that costs the same for circles of any length. Erasing a circle, which means putting all its nodes on the stack of free nodes, is one such interchange with AVAIL, and joining two lists is another. Neither operation looks at a single node of the list it moves.

A list head is the other way to avoid the empty list. It is a node that is always present, and the list is empty when the head links to itself, so the operations need no special case. The cost is that the right end is no longer one step away.

Polynomials use a head that is also a sentinel. A polynomial is a circular list of terms in decreasing order of key, ended by a node whose key is smaller than that of any term. Two polynomials then reach their ends at the same moment, when the two sentinels are compared, and a pass of Algorithm A over both lists never has to ask whether a list has run out.

### Definitions, results and proofs

The first definition fixes what is stored and where PTR points, since every later operation depends on it.

**Definition C2.2.2.4.1 (a circular list with a pointer to the last node, TAOCP eq. 2.2.4(1)).** A circular list of $n \ge 1$ items has nodes $N_1, \ldots, N_n$ with $\mathrm{LINK}(N_i) = \mathrm{LOC}(N_{i+1})$ for $i < n$ and $\mathrm{LINK}(N_n) = \mathrm{LOC}(N_1)$. The variable PTR holds $\mathrm{LOC}(N_n)$. The empty list has $\mathrm{PTR} = \Lambda$.

Node: 2.2.4-(1) · Lean: not yet stated

The list is read from its left end $N_1 = \mathrm{LINK}(\mathrm{PTR})$ to its right end $N_n = \mathrm{PTR}$. For $n = 1$ the one node links to itself, and a loop over the whole list starts at $\mathrm{LINK}(\mathrm{PTR})$ and stops after it has used the node PTR. As a concrete case, let PTR $= 130$ and let the links be $130 \to 120 \to 100 \to 110 \to 130$, with the items $w$ at $120$, $x$ at $100$, $y$ at $110$ and $z$ at $130$. The list from the left is $w, x, y, z$, and its left end is $\mathrm{LINK}(130) = 120$.

Now the operations. Inserting at the left puts a new node between PTR and the old left end, and inserting at the right is the same step followed by a move of PTR. Deleting at the left unhooks the node after PTR.

**Definition C2.2.2.4.2 (insert at left, insert at right, delete at left, TAOCP Section 2.2.4, operations a, b, c).** Let the list be nonempty. Insert $y$ at left: take a node $P$, $\mathrm{INFO}(P) \leftarrow y$, $\mathrm{LINK}(P) \leftarrow \mathrm{LINK}(\mathrm{PTR})$, $\mathrm{LINK}(\mathrm{PTR}) \leftarrow P$. Insert $y$ at right: insert at left, then $\mathrm{PTR} \leftarrow P$. Delete at left into $y$: $P \leftarrow \mathrm{LINK}(\mathrm{PTR})$, $y \leftarrow \mathrm{INFO}(P)$, $\mathrm{LINK}(\mathrm{PTR}) \leftarrow \mathrm{LINK}(P)$, return $P$. For $\mathrm{PTR} = \Lambda$ the insertion sets $\mathrm{PTR} \leftarrow \mathrm{LINK}(P) \leftarrow P$ and the deletion signals UNDERFLOW. After a deletion, if $P = \mathrm{PTR}$, the list was a single node, and the program sets $\mathrm{PTR} \leftarrow \Lambda$.

Node: 2.2.4-ops-abc · Lean: not yet stated

The only difference between the two insertions is whether PTR moves to the new node. Together the three operations give the output-restricted deque of Section 2.2.1: left insertion with left deletion is a stack, and right insertion with left deletion is a queue.

The table follows one list from empty to empty and back to the underflow test. The nodes are taken from the addresses $100, 110, 120, 130$ in this order, and freed nodes are not used again.

| Operation | PTR | List from the left | Links |
|---|---|---|---|
| start | $\Lambda$ | empty | none |
| insert $x$ at right | 100 | $x$ | $100 \to 100$ |
| insert $y$ at right | 110 | $x, y$ | $100 \to 110 \to 100$ |
| insert $w$ at left | 110 | $w, x, y$ | $110 \to 120 \to 100 \to 110$ |
| insert $z$ at right | 130 | $w, x, y, z$ | $130 \to 120 \to 100 \to 110 \to 130$ |
| delete at left, $y = w$ | 130 | $x, y, z$ | $130 \to 100 \to 110 \to 130$ |
| delete at left, $y = x$ | 130 | $y, z$ | $130 \to 110 \to 130$ |
| delete at left, $y = y$ | 130 | $z$ | $130 \to 130$ |
| delete at left, $y = z$ | $\Lambda$ | empty | none |
| delete at left | $\Lambda$ | empty | UNDERFLOW |

Row four is the instructive one: the node $w$ goes between PTR $= 110$ and the old left end $100$, and PTR does not change, so $w$ is a new left end. In the last deletion that returns data, $P = 130 = \mathrm{PTR}$, so the list had one node and PTR must become $\Lambda$. A program that omits this step leaves PTR on a node that is on the free list, and the next insertion would link a live node into the free chain.

Erasing a list is the first place where the circle pays for itself. All nodes of the circle are already chained together, so the only work is to splice that chain in front of the free chain.

**Definition C2.2.2.4.3 (erase a circular list, TAOCP eq. 2.2.4(2)).** If $\mathrm{PTR} \ne \Lambda$, interchange the values of AVAIL and $\mathrm{LINK}(\mathrm{PTR})$. Then set $\mathrm{PTR} \leftarrow \Lambda$. The interchange is $P \leftarrow \mathrm{AVAIL}$, $\mathrm{AVAIL} \leftarrow \mathrm{LINK}(\mathrm{PTR})$, $\mathrm{LINK}(\mathrm{PTR}) \leftarrow P$.

Node: 2.2.4-(2) · Lean: not yet stated

After the interchange AVAIL names the old left end, the chain from AVAIL goes round the circle to PTR, and the link of PTR leads to the old free chain. So every node of the circle is on the free chain, and the interchange is valid for PTR at any node of the circle because the circle is closed. For instance, let the list be $a, b, c$ with PTR at the node of $c$, and let the free chain be $f \to g \to \Lambda$ with AVAIL at $f$. After the interchange $\mathrm{AVAIL} = a$ and $\mathrm{LINK}(c) = f$, so the free chain is $a \to b \to c \to f \to g$.

In MIX, with $\mathrm{LINK} = (0{:}2)$ and the links of AVAIL and PTR in their $(4{:}5)$ fields, the code `LD1 PTR(4:5)`, `J1Z DONE`, `LDA AVAIL`, `LDX 0,1(LINK)`, `STA 0,1(LINK)`, `STX AVAIL`, `STZ PTR` takes $2 + 1 + 2 + 2 + 2 + 2 + 2 = 13u$ for a nonempty list, however long.

The same interchange joins two lists, and, applied to two nodes of one circle, it cuts the circle in two.

**Definition C2.2.2.4.4 (join two circular lists, TAOCP eq. 2.2.4(3)).** Let $\mathrm{PTR}_1$ and $\mathrm{PTR}_2$ point to two disjoint circular lists $L_1$ and $L_2$. If $\mathrm{PTR}_2 \ne \Lambda$: if $\mathrm{PTR}_1 \ne \Lambda$, interchange $\mathrm{LINK}(\mathrm{PTR}_1)$ and $\mathrm{LINK}(\mathrm{PTR}_2)$; then $\mathrm{PTR}_1 \leftarrow \mathrm{PTR}_2$ and $\mathrm{PTR}_2 \leftarrow \Lambda$. The list $L_2$ is then at the right of $L_1$.

Node: 2.2.4-(3) · Lean: not yet stated

Each circle has one link that comes back to its left end. The interchange sends the right end of $L_1$ to the left end of $L_2$, and the right end of $L_2$ to the left end of $L_1$, so the two circles become one. Let $L_1 = a, b, c$ with $\mathrm{PTR}_1$ at $c$ and $L_2 = d, e$ with $\mathrm{PTR}_2$ at $e$. Before, $\mathrm{LINK}(c) = a$ and $\mathrm{LINK}(e) = d$; after the interchange $\mathrm{LINK}(c) = d$ and $\mathrm{LINK}(e) = a$, so a walk from $a$ gives $a, b, c, d, e$ and then $a$ again, and $\mathrm{PTR}_1$ is at $e$.

Run the same interchange on the circle $a, b, c, d, e$ with $\mathrm{PTR}_1$ at $c$ and $\mathrm{PTR}_2$ at $e$ and it undoes the join: the circles are again $a, b, c$ and $d, e$. So the interchange is also the split of a circular list, and that is why Exercise 3 treats the two together. In MIX the join of two nonempty lists takes $2 + 1 + 2 + 1 + 2 + 2 + 2 + 2 + 2 + 2 = 18u$ with the code `LD2 PTR2(4:5)`, `J2Z DONE`, `LD1 PTR1(4:5)`, `J1Z MOVE`, `LDA 0,1(LINK)`, `LDX 0,2(LINK)`, `STX 0,1(LINK)`, `STA 0,2(LINK)`, and `MOVE ST2 PTR1(4:5)`, `STZ PTR2`.

A pointer to the last node is not the only way to keep the empty list from being a special case. A head node does it more simply, at a price that the next definition makes visible.

**Definition C2.2.2.4.5 (a circular list with a list head, TAOCP eq. 2.2.4(4)).** A list head is a node that belongs to the list but holds no item. The list with $n$ items has $n + 1$ nodes: the head $H$ and the items $N_1, \ldots, N_n$, with $\mathrm{LINK}(H) = \mathrm{LOC}(N_1)$ and $\mathrm{LINK}(N_n) = \mathrm{LOC}(H)$. The list is empty when $\mathrm{LINK}(H) = \mathrm{LOC}(H)$.

Node: 2.2.4-(4) · Lean: not yet stated

The head sits at a fixed address, so the program needs no variable to find the list, and a loop over the list stops when a link leads back to $H$. As a structure the list is never empty, so the operations need no case for the empty list. The right end, however, is not known without a walk, so insertion at the right is no longer a constant-time operation. Exercise 2.2.4-4 asks for the stack operations in this form.

Let $H = 40$ and let the items $p, q$ be at $60$ and $80$, so that the links are $40 \to 60 \to 80 \to 40$. To insert $r$ at the left, take a node at $90$ and set $\mathrm{LINK}(90) \leftarrow \mathrm{LINK}(40) = 60$ and $\mathrm{LINK}(40) \leftarrow 90$; the links are now $40 \to 90 \to 60 \to 80 \to 40$, and the list is $r, p, q$. For the empty list $\mathrm{LINK}(40) = 40$, and the same two assignments give $40 \to 90 \to 40$, with no special case.

For polynomials the head does a second job: it is also the sentinel that ends every pass. The next definition says what a term looks like and how the keys are ordered.

**Definition C2.2.2.4.6 (the node of a polynomial term, TAOCP eq. 2.2.4(5)).** A polynomial in $x$, $y$, $z$ with integer coefficients is a circular list of nodes. A node has a coefficient COEF, a key ABC, and a link LINK. A term $c\,x^A y^B z^C$ has COEF $= c \ne 0$ and $\mathrm{ABC} = A b^2 + B b + C$, with $0 \le A, B, C < b$. Along the links the keys of the terms decrease. The last node is the sentinel with $\mathrm{ABC} = -1$ and $\mathrm{COEF} = 0$, and its link goes to the first term. The polynomial is named by a pointer to the sentinel.

Node: 2.2.4-(5) · Lean: not yet stated

Because each of $A, B, C$ is less than $b$, the numeric order of ABC is the order of the triples $(A, B, C)$ read as words, and the sentinel's key is lower than that of every term. The zero polynomial is the sentinel alone, linked to itself, so no polynomial is empty as a structure. With $b = 100$, the polynomial $x^3 - 3x^2y + 4y^2 + 5$ has the terms with the keys $300$, $210$, $20$ and $0$ and the coefficients $1$, $-3$, $4$, $5$, and the list is: sentinel $\to (300, 1) \to (210, -3) \to (20, 4) \to (0, 5) \to$ sentinel.

### Algorithms and programs

Adding two polynomials is a merge of two sorted lists, and the sentinels make it a merge with no end tests.

**Algorithm C2.2.2.4.7 (add polynomial $P$ to polynomial $Q$, TAOCP Algorithm 2.2.4A).** The input is two polynomials in the form above, named by pointers $P$ and $Q$ to their sentinels. The polynomial $P$ does not change. The polynomial $Q$ is replaced by the sum $Q + P$. Pointers $Q_1$ and $Q_2$ are used inside the algorithm.

Node: Algorithm 2.2.4A · Lean: not yet stated

Both lists are in decreasing order of key, so the algorithm walks down both at once and compares the current terms. A larger $Q$ term is passed over. An equal key means that the coefficients are added, and a zero sum removes the node. A larger $P$ term has no partner in $Q$, so a node for it is inserted into $Q$. The pointer $Q_1$ stays one node behind $Q$ because a singly linked list can change a link only when the node before it is known.

```text
A1: P := LINK(P); Q1 := Q; Q := LINK(Q)
A2: if ABC(P) < ABC(Q): Q1 := Q; Q := LINK(Q); repeat A2
    if ABC(P) = ABC(Q): go to A3
    if ABC(P) > ABC(Q): go to A5
A3: if ABC(P) < 0: stop (the pointers P and Q go back to their sentinels)
    COEF(Q) := COEF(Q) + COEF(P)
    if COEF(Q) = 0: go to A4
    P := LINK(P); Q1 := Q; Q := LINK(Q); go to A2
A4: Q2 := Q; Q := LINK(Q); LINK(Q1) := Q; return Q2 to AVAIL
    P := LINK(P); go to A2
A5: take a node Q2 from AVAIL; COEF(Q2) := COEF(P); ABC(Q2) := ABC(P)
    LINK(Q2) := Q; LINK(Q1) := Q2; Q1 := Q2
    P := LINK(P); go to A2
```

To see why this is correct, say what the lists hold at each return to A2. Let $P_{\text{done}}$ be the terms of $P$ that the algorithm has passed, let $Q_{\text{orig}}$ be the original $Q$, and let $S = P_{\text{done}} + Q_{\text{orig}}$. At each entry to A2: (i) $Q = \mathrm{LINK}(Q_1)$; (ii) the nodes of $Q$ from the first term to $Q_1$ are the nonzero terms of $S$ whose key is larger than $\mathrm{ABC}(Q)$, in decreasing order; (iii) the nodes from $Q$ to the sentinel are nodes of $Q_{\text{orig}}$ that the algorithm did not change.

At the start $P_{\text{done}}$ is empty, the first part of (ii) is empty, and $Q$ is the first term. An advance in A2 moves the node $Q$ into the first part, and the terms of $S$ above the new $Q$ are those above the old $Q$ together with the old $Q$ itself. A match in A3 adds two coefficients; if the sum is not zero the node joins the first part, and if it is zero A4 drops the node, which is right because that term of $S$ is zero. A5 puts the term of $P$, whose key is above $\mathrm{ABC}(Q)$, at the end of the first part. In every case the passed term of $P$ has a key at least as large as $\mathrm{ABC}(Q)$ at that moment, and $Q$ only moves toward smaller keys, so all passed terms of $S$ with keys above the new $Q$ are in the first part. The loop stops when both sentinels meet, with both keys equal to $-1$. Then $P_{\text{done}} = P$, and the first part holds all terms of $S = P + Q_{\text{orig}}$.

For a run, let $b = 100$, let $P = 3x^2y + 2xz - 3$ with the keys $210, 101, 0$, and let $Q = x^3 - 3x^2y + 4y^2 + 5$ with the keys $300, 210, 20, 0$. The table shows each pass of A2, the terms compared, and the list $Q$ after the action; a term is written as (key, coefficient). The run meets all three possible outcomes of a comparison, and it includes a cancellation and an insertion.

| A2 pass | $\mathrm{ABC}(P)$ | $\mathrm{ABC}(Q)$ | Action | List $Q$ after the action |
|---|---|---|---|---|
| 1 | 210 | 300 | $P < Q$, advance $Q$ | $(300,1), (210,-3), (20,4), (0,5)$ |
| 2 | 210 | 210 | equal, $3 + (-3) = 0$, A4 deletes | $(300,1), (20,4), (0,5)$ |
| 3 | 101 | 20 | $P > Q$, A5 inserts | $(300,1), (101,2), (20,4), (0,5)$ |
| 4 | 0 | 20 | $P < Q$, advance $Q$ | $(300,1), (101,2), (20,4), (0,5)$ |
| 5 | 0 | 0 | equal, $-3 + 5 = 2$, A3 keeps | $(300,1), (101,2), (20,4), (0,2)$ |
| 6 | $-1$ | $-1$ | equal, sentinels, stop | $(300,1), (101,2), (20,4), (0,2)$ |

The sum is $x^3 + 2xz + 4y^2 + 2$. In pass 2 the deleted node returns to AVAIL and $Q_1$ stays at the node $300$; in pass 3, $Q_1$ is still the node $300$, and the new node goes between it and the node $20$.

Now count the passes. Let $m'$ be the number of keys that match and whose sum is zero, $m''$ the number that match and whose sum is not zero, $p'$ the number of terms of $P$ whose key is not in $Q$, and $q'$ the number of terms of $Q$ whose key is not in $P$. Then $P$ has $p = m' + m'' + p'$ terms and $Q$ has $q = m' + m'' + q'$ terms. Each pass of A2 either advances $Q$ or consumes a term of $P$, and the sentinel pass consumes the last one, so the passes of A2 number $p + q' + 1$. A3 runs $m' + m'' + 1$ times, A4 runs $m'$ times and A5 runs $p'$ times, and the result has $q + p' - m'$ terms. In the run above $p = 3$, $q = 4$, $m' = 1$, $m'' = 1$, $p' = 1$ and $q' = 2$, so A2 runs $3 + 2 + 1 = 6$ times, A3 runs $3$ times, A4 once and A5 once, and the result has $4 + 1 - 1 = 4$ terms, as the table shows.

Multiplication reuses all of this. A product is a sum of shifted multiples of one factor, and Algorithm A already adds a polynomial into another.

**Algorithm C2.2.2.4.8 (multiply, TAOCP Algorithm 2.2.4M).** The input is three polynomials $M$, $P$, $Q$. The algorithm replaces $Q$ by $Q + M \times P$.

Node: Algorithm 2.2.4M · Lean: not yet stated

The product $M \times P$ is the sum, over the terms $c\,x^a y^b z^c$ of $M$, of $P$ with each key raised by the key of the term and each coefficient multiplied by $c$. Each such partial product is added to $Q$ by Algorithm A, with two changes: the key of a term of $P$ is read as $\mathrm{ABC}(P) + \mathrm{ABC}(M)$ and the coefficient as $\mathrm{COEF}(P) \cdot \mathrm{COEF}(M)$, except that the sentinel of $P$ keeps the key $-1$. Nothing is copied, because the shifted values are computed as the passes read them.

```text
M1: M := LINK(M); if ABC(M) < 0 stop
M2: run Algorithm A on Q and P, with
      ABC(P) read as: -1 if ABC(P) < 0, else ABC(P) + ABC(M)
      COEF(P) read as: COEF(P) * COEF(M)
    go to M1
```

After the cycles for the first $t$ terms of $M$, $Q$ is $Q_{\text{orig}}$ plus the product of $P$ with the sum of these $t$ terms. For the key of a product term to be the sum of two keys, the exponent sums must stay below $b$, so that no carry passes from one field to the next.

Let $b = 100$, $M = x + y$ with the keys $100, 10$, $P = x^2 - xy + y^2$ with the keys $200, 110, 20$, and $Q = 0$. The table shows $Q$ after each cycle.

| Cycle | Term of $M$ | Terms added | $Q$ after the cycle | Cancelled |
|---|---|---|---|---|
| 1 | $x$ (key 100) | $x^3, -x^2y, xy^2$ | $x^3 - x^2y + xy^2$ | 0 |
| 2 | $y$ (key 10) | $x^2y, -xy^2, y^3$ | $x^3 + y^3$ | 2 |

In cycle 2 the pass of Algorithm A meets the keys $210$ and $120$ with the sums $-1 + 1 = 0$ and $1 - 1 = 0$, so two nodes return to AVAIL, and the new term $y^3$ is inserted. The final $Q$ is $x^3 + y^3$, which is indeed $(x + y)(x^2 - xy + y^2)$.

A cycle of M is one run of Algorithm A with the polynomial $P$ and the current $Q$. If $M$ has $\mu$ terms, the time is at most $\mu$ runs of A, each with at most $p + q_{\max} + 1$ passes of A2, where $q_{\max}$ is the largest size of $Q$ during the computation.

To turn the cost of Algorithm A into a time, the algorithm must be coded for a real machine. The MIX program below does that, and its time depends on the four counts $m'$, $m''$, $p'$, $q'$ and on nothing else.

**Program C2.2.2.4.9 (Algorithm A in MIX, TAOCP Program 2.2.4A).** A node has two words. Word 0 holds the sign and the bytes $A$, $B$, $C$ in its field $(0{:}3)$, which is ABC, and the link in its field $(4{:}5)$. Word 1 holds COEF. The base of the keys is $b = 64$, the byte size. The sentinel has the sign $-$ and $A = B = 0$, $C = 1$, so $\mathrm{ABC} = -1$, and $\mathrm{COEF} = 0$. The program is a subroutine, called by `JMP ADD` with $P$ in rI4 and $Q$ in rI5. The register rI6 is $Q_1$ and rI3 is $Q_2$. At the exit rI4 and rI5 point again to the two sentinels. AVAIL is a word that holds the first free node, linked through the field $(4{:}5)$ of word 0.

Node: Program 2.2.4A · Lean: not yet stated

```text
LINK  EQU  4:5
ABC   EQU  0:3
ADD   STJ  9F            save the exit
      ENT6 0,5           A1: Q1 <- Q
      LD5  0,6(LINK)         Q <- LINK(Q1)
NEXTP LD4  0,4(LINK)         P <- LINK(P)
      LDA  0,4               rA(0:3) <- ABC(P)
COMP  CMPA 0,5(ABC)      A2: compare ABC(P) with ABC(Q)
      JE   A3                equal keys
      JG   A5                a new term of P
      ENT6 0,5               Q1 <- Q
      LD5  0,6(LINK)         Q <- LINK(Q1)
      JMP  COMP
A3    JAN  9F            A3: two sentinels, exit
      LDA  1,4               COEF(P)
      ADD  1,5                 + COEF(Q)
      STA  1,5                 -> COEF(Q)
      JAZ  A4                zero sum
      ENT6 0,5               Q1 <- Q
      LD5  0,6(LINK)         Q <- LINK(Q1)
      JMP  NEXTP
A4    ENT3 0,5           A4: Q2 <- Q
      LD5  0,5(LINK)         Q <- LINK(Q)
      ST5  0,6(LINK)         LINK(Q1) <- Q
      LDX  AVAIL
      STX  0,3(LINK)
      ST3  AVAIL             AVAIL <= Q2
      JMP  NEXTP
A5    LD3  AVAIL         A5: Q2 <= AVAIL
      J3Z  OVERFLOW
      LDX  0,3(LINK)
      STX  AVAIL
      STA  0,3               ABC(Q2) <- ABC(P), for now with the link of P
      ST5  0,3(LINK)         LINK(Q2) <- Q
      LDA  1,4
      STA  1,3               COEF(Q2) <- COEF(P)
      ST3  0,6(LINK)         LINK(Q1) <- Q2
      ENT6 0,3               Q1 <- Q2
      JMP  NEXTP
9H    JMP  *             exit
```

Two details of the coding deserve a word. The instruction `LDA 0,4` loads the whole word 0 of $P$, so the field $(0{:}3)$ of rA is ABC(P) and `CMPA 0,5(ABC)` compares that field with ABC(Q). In step A5 the same word, stored whole by `STA 0,3`, gives the new node its ABC, and the next instruction replaces the link. The test `JAN` in A3 jumps only for the sentinel, whose word 0 is negative and not zero, and since every term has the sign $+$ it does not jump for a term.

To get the running time, count each path once. A pass of A2 that moves $Q$ costs $8u$. A key that matches with a nonzero sum costs $3 + 12 + 4 = 19u$: the compare, step A3 with the move of $Q_1$ and $Q$, and the advance of $P$ at NEXTP. A key that matches with a zero sum costs $3 + 8 + 12 + 4 = 27u$, and a new term of $P$ costs $4 + 19 + 4 = 27u$. The entry, the first advance of $P$, the last compare of the two sentinels and the exit cost $14u$. So the time from ADD to the exit is $(27m' + 19m'' + 27p' + 8q' + 14)u$.

Take the polynomials of the run of Algorithm A, with the same exponents and $b = 64$: $P = 3x^2y + 2xz - 3$ and $Q = x^3 - 3x^2y + 4y^2 + 5$. The counts are $m' = 1$, $m'' = 1$, $p' = 1$ and $q' = 2$, so the time is $27 + 19 + 27 + 16 + 14 = 103u$, and the result is the list with the terms $x^3$, $2xz$, $4y^2$ and $2$.

The time formula is the general statement behind that number.

**Analysis C2.2.2.4.10 (the cost of Algorithm A, TAOCP Section 2.2.4).** The time of Algorithm A is a sum of fixed amounts for the passes of A2, the runs of A3, A4 and A5, and a fixed amount for the start. The numbers of passes are $p + q' + 1$, $m' + m'' + 1$, $m'$ and $p'$. So the time is linear in $p + q$. For the program above the time is $(27m' + 19m'' + 27p' + 8q' + 14)u$. The storage in use at the end is $q + p' - m' + 1$ nodes of $Q$, counting the sentinel.

Node: 2.2.4-anal-A · Lean: not yet stated

The reason is that Algorithm A visits each node of $P$ once and each node of $Q$ at most once, and never goes round either circle twice; the sentinel is what makes this possible, since no pass has to test for the end of a list. The count of A2 passes is exact, and the time of a MIX program is the sum of the passes times the cost of each group of instructions. In the run above, with $p = 3$, $q = 4$, $m' = 1$ and $m'' = 1$, so that $q' = 2$, the count is $3 + 2 + 1 = 6$ passes of A2, one for each row of its table. At the other extreme, suppose $P$ and $Q$ are two separate copies of one polynomial. Then each key matches and no sum is zero, so $m'' = p = q$ and $p' = q' = 0$, and A2 runs only $p + 1$ times, because every pass consumes a term of $P$.

### The exercises

Exercises 1 to 5 and 18 concern the circular list itself: the empty list, the join of two lists, the stack with a list head, reversal, and a list that can be walked both ways with one link. Start with these, because they test the definitions at the beginning of the section. Exercises 6 to 10 and 17 are about polynomial lists: diagrams of two lists (6), the reason for the decreasing order and for the trailing pointer $Q_1$ (7 and 8), the case of two pointers to one list (9), other limits on the exponents (10), and the gain of a circle over a straight list (17). Exercises 11 to 16 build a small package of MIX subroutines for polynomials around Program A, with the time of the product in Exercise 16. Do 11, 13 and 14 first, then 15 and 16.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.2.4-1 | 21 | | K2 | not yet stated | X1, Exercise 2.2.4-1 |
| 2.2.4-2 | 20 | | K3 | not yet stated | X1, Exercise 2.2.4-2 |
| 2.2.4-3 | 20 | ▶ | K3 | not yet stated | X1, Exercise 2.2.4-3 |
| 2.2.4-4 | 20 | | K5 | not yet stated | X1, Exercise 2.2.4-4 |
| 2.2.4-5 | 21 | ▶ | K5 | not yet stated | X1, Exercise 2.2.4-5 |
| 2.2.4-6 | 18 | | K3 | not yet stated | X1, Exercise 2.2.4-6 |
| 2.2.4-7 | 10 | | informal | not yet stated | X1, Exercise 2.2.4-7 |
| 2.2.4-8 | 10 | ▶ | informal | not yet stated | X1, Exercise 2.2.4-8 |
| 2.2.4-9 | 23 | ▶ | K2 | not yet stated | X1, Exercise 2.2.4-9 |
| 2.2.4-10 | 20 | ▶ | K3 | not yet stated | X1, Exercise 2.2.4-10 |
| 2.2.4-11 | 24 | | K6 | not yet stated | X1, Exercise 2.2.4-11 |
| 2.2.4-12 | 21 | | K7 | not yet stated | X1, Exercise 2.2.4-12 |
| 2.2.4-13 | 20 | | K6 | not yet stated | X1, Exercise 2.2.4-13 |
| 2.2.4-14 | 22 | | K6 | not yet stated | X1, Exercise 2.2.4-14 |
| 2.2.4-15 | 24 | | K6 | not yet stated | X1, Exercise 2.2.4-15 |
| 2.2.4-16 | 28 | M | K4 | not yet stated | X1, Exercise 2.2.4-16 |
| 2.2.4-17 | 22 | ▶ | informal | not yet stated | X1, Exercise 2.2.4-17 |
| 2.2.4-18 | 25 | ▶ | K5 | not yet stated | X1, Exercise 2.2.4-18 |

### Lean

Nothing in this section is stated in Lean yet. A faithful model of a circular list would take a finite set of nodes and a link function that is a cyclic permutation of the nodes of the list. In that model the join and the split are both the product of the permutation with a transposition of two nodes, which is the algebraic reason why one interchange does both jobs.

### Notes and history

TAOCP presents the polynomial package as an example of linked allocation with many lists in memory at once, and uses it as the base for a series of exercises. The time of the MIX program for Algorithm A depends only on the four counts $m'$, $m''$, $p'$ and $q'$, as the formula above shows; the constants depend on how the program is coded. The sentinel with key $-1$ is a list head that also serves as the stop signal of every pass.
