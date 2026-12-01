---
title: The data table of a compiler
follows: "2.4"
nodes: [2.4-def-rules, 2.4-def-five-links, Algorithm 2.4A, Algorithm 2.4B, 2.4-def-corresponding, Algorithm 2.4C, 2.4-anal-links, 2.4-def-scope]
sources: [Knu97]
reads_with: []
requires: [C2.2.3, C2.3.1, C2.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The data table of a compiler

### Overview

A multilinked structure is a set of nodes in which each node has many link fields, and the links build more than one structure on the same nodes. Section 2.4 of TAOCP shows one in a real setting: the table of declared items in a compiler for a language of the COBOL kind. The declarations form a forest, the names form a symbol table, and the same name may be declared in many places. The section asks for three programs, and it lets the programs decide which links the nodes need. This chapter follows that plan. It runs the three programs on one pair of declarations, and it counts what each link buys.

### The ideas

**The declarations are a forest with level numbers.** Each declaration line has a positive level number and a name. A line with a higher level number than the line before it is a part of that line. A line with the same level number is the next part of the same group. So the order of the lines is the preorder of a forest, and the level numbers give the shape.

**A name is not an identity.** The same name may stand for several items, in different groups. A program writes a qualified reference, such as DAY OF INV, to say which one. The reference lists the name first and then names of groups that hold it, from the inside to the outside, and the groups need not be the nearest ones.

**Three jobs make the table.** The first builds the table from the declarations. The second takes a qualified reference and finds the one item that it names, or finds that it names none or many. The third takes two groups and finds the pairs of items with the same qualification in both groups. The table is shaped by the second and third jobs, and the first is written last.

**Each link answers one question in one step.** To find all items called DAY, a program needs a link from the name to its items. To go from an item to the group that holds it, a program needs a parent link. To walk down a group it needs the first part and the next part. A set of links is complete when no algorithm has to search. The five links of the section make a complete set for the second and third jobs.

**Links are clues, and a clue costs space.** A link that is not in the node makes the algorithms slower, and it makes the node smaller. The section shows by example that some links can be dropped when the table lies in consecutive memory, and the price is a short search in one algorithm.

### Definitions, results and proofs

**Definition C2.2.4.1 (the rules for the declarations, TAOCP Section 2.4, rules (a) to (c)).** A declaration is a sequence of pairs (level number, name). The level number is a positive integer. A name is an elementary item, or it is a group whose parts are the lines that follow, down to the first line whose level number is not higher. The rules are three. (a) All parts of one group have the same level number, and it is higher than the level number of the group. (b) A reference to an item is $A_0$ OF $A_1$ OF $\cdots$ OF $A_n$ with $n \ge 0$, where each $A_j$ is a name of an item that lies, directly or not, inside a group named $A_{j+1}$, and exactly one item $A_0$ fits. (c) If a name is declared twice, each declaration must have a reference that picks it.

Node: 2.4-def-rules · Lean: not yet stated

*Explanation.* Rule (a) is a rule on the shape of the forest and a check for Algorithm A. Rule (b) says when a reference is valid, and it is the check of Algorithm B. Rule (c) is a rule on the whole declaration. A level number does not have to count up by one: the level numbers $1, 3, 5$ and $1, 2, 3$ describe the same shape.

*Example.* The declaration below has two groups.

```text
1 ORD                    1 INV
  3 WHEN                   4 WHEN
    5 DAY                    6 HOUR
    5 HOUR                   6 DAY
  3 ITEM                   4 ITEM
    6 CODE                   5 CODE
    6 QTY                    5 QTY
    6 COST                   5 PRICE
```

The parts of ORD have the level number 3, and both are above 1. The parts of WHEN of ORD have level 5, and the parts of ITEM of ORD have level 6. Rule (a) holds, and the level numbers 5 and 6 on the same depth are not a problem, because the two groups are different. The reference DAY OF ORD picks the item DAY of WHEN of ORD, since only one DAY lies in ORD. The bare name DAY fits two items, so by rule (b) it is not a valid reference. The reference DAY OF INV picks the second DAY. A declaration that gave the name DAY twice in the same group would break rule (c), because no qualification could separate the two.

**Definition C2.2.4.2 (the data table and its five links, TAOCP Section 2.4).** The Symbol Table has one entry for each distinct name, with a field LINK. The Data Table has one node for each declaration line, with five link fields. PREV is the previous node with the same name, or $\Lambda$. PARENT is the smallest group that holds the node, or $\Lambda$. NAME is the entry of the Symbol Table for the name. CHILD is the first part of a group, or $\Lambda$ for an elementary item. SIB is the next part of the same group, or $\Lambda$. The LINK of a Symbol Table entry points at the latest node with that name.

Node: 2.4-def-five-links · Lean: not yet stated

*Explanation.* CHILD and SIB are the left child and right sibling links of Section 2.3.2, and PARENT turns them into a triply linked tree. PREV and NAME lie on top of the tree: they join the nodes of one name into a list, and they join a node to its name. The three tree links give the shape of the forest. The two others give the names a second structure.

*Example.* The picture below has the Data Table for the 16 lines of the declaration above. The next part of this chapter derives each row. The nodes are named by their name and their position, so DAY3 is the third line.

| Node | NAME | PREV | PARENT | CHILD | SIB |
|---|---|---|---|---|---|
| ORD1 | ORD | $\Lambda$ | $\Lambda$ | WHEN2 | INV9 |
| WHEN2 | WHEN | $\Lambda$ | ORD1 | DAY3 | ITEM5 |
| DAY3 | DAY | $\Lambda$ | WHEN2 | $\Lambda$ | HOUR4 |
| HOUR4 | HOUR | $\Lambda$ | WHEN2 | $\Lambda$ | $\Lambda$ |
| ITEM5 | ITEM | $\Lambda$ | ORD1 | CODE6 | $\Lambda$ |
| CODE6 | CODE | $\Lambda$ | ITEM5 | $\Lambda$ | QTY7 |
| QTY7 | QTY | $\Lambda$ | ITEM5 | $\Lambda$ | COST8 |
| COST8 | COST | $\Lambda$ | ITEM5 | $\Lambda$ | $\Lambda$ |
| INV9 | INV | $\Lambda$ | $\Lambda$ | WHEN10 | $\Lambda$ |
| WHEN10 | WHEN | WHEN2 | INV9 | HOUR11 | ITEM13 |
| HOUR11 | HOUR | HOUR4 | WHEN10 | $\Lambda$ | DAY12 |
| DAY12 | DAY | DAY3 | WHEN10 | $\Lambda$ | $\Lambda$ |
| ITEM13 | ITEM | ITEM5 | INV9 | CODE14 | $\Lambda$ |
| CODE14 | CODE | CODE6 | ITEM13 | $\Lambda$ | QTY15 |
| QTY15 | QTY | QTY7 | ITEM13 | $\Lambda$ | PRICE16 |
| PRICE16 | PRICE | $\Lambda$ | ITEM13 | $\Lambda$ | $\Lambda$ |

The Symbol Table has ten entries, and the LINK of each is the last node of that name: ORD $\to$ ORD1, WHEN $\to$ WHEN10, DAY $\to$ DAY12, HOUR $\to$ HOUR11, ITEM $\to$ ITEM13, CODE $\to$ CODE14, QTY $\to$ QTY15, COST $\to$ COST8, INV $\to$ INV9, PRICE $\to$ PRICE16. The chain of PREV from WHEN10 is WHEN10, WHEN2. The picture of the forest through CHILD and SIB is next.

```text
ORD1 -CHILD-> WHEN2 -CHILD-> DAY3 -SIB-> HOUR4
 |              |
 |              +-SIB-> ITEM5 -CHILD-> CODE6 -SIB-> QTY7 -SIB-> COST8
 +-SIB-> INV9 -CHILD-> WHEN10 -CHILD-> HOUR11 -SIB-> DAY12
                          |
                          +-SIB-> ITEM13 -CHILD-> CODE14 -SIB-> QTY15 -SIB-> PRICE16
```

**Definition C2.2.4.3 (MOVE CORRESPONDING, TAOCP Section 2.4, eqs. 2.4(7) and (8)).** Let $\alpha$ and $\beta$ be two groups. The statement MOVE CORRESPONDING $\alpha$ TO $\beta$ stands for the set of all moves of an item $\alpha'$ to an item $\beta'$, where for some $n \ge 0$ and names $A_0, \ldots, A_{n-1}$ the two items are $\alpha' = A_0$ OF $A_1$ OF $\cdots$ OF $A_{n-1}$ OF $\alpha$ and $\beta' = A_0$ OF $\cdots$ OF $A_{n-1}$ OF $\beta$, each name is the parent of the one before it in the complete chain, and at least one of $\alpha'$ and $\beta'$ is an elementary item.

Node: 2.4-def-corresponding · Lean: not yet stated

*Explanation.* The two items sit at the same depth under $\alpha$ and $\beta$, and their chains of names agree from the item up to the group. The last condition says that a pair of groups does not move as a whole when both have parts: the move goes down to the parts. If one of the two is elementary, the pair is moved, as a whole item, even if the other is a group.

*Example.* With the declaration above, MOVE CORRESPONDING ORD TO INV is the set of four moves. DAY OF WHEN OF ORD to DAY OF WHEN OF INV. HOUR OF WHEN OF ORD to HOUR OF WHEN OF INV. CODE OF ITEM OF ORD to CODE OF ITEM OF INV. QTY OF ITEM OF ORD to QTY OF ITEM OF INV. The item COST of ITEM of ORD has no partner in INV, since INV has PRICE in its place. The groups WHEN and ITEM have partners, but both have parts, so they do not move as wholes. The order of DAY and HOUR is the opposite in the two groups, and the definition does not care.

### Algorithms and programs

**Algorithm C2.2.4.4 (build the Data Table, TAOCP Algorithm 2.4A).** The input is a sequence of pairs $(L, P)$, where $L$ is a level number and $P$ points at the Symbol Table entry of the name. The output is the Data Table of the five links. Each LINK of the Symbol Table is $\Lambda$ at the start for a new name.

Node: Algorithm 2.4A · Lean: not yet stated

*The idea.* Keep a stack of the lines that are open, that is, the path from the root of the forest to the latest line. Each entry is a pair of a level number and a node. A new line with a level number higher than the top is the first part of the top. Otherwise the stack is cut back to the entry with the same level number, and the new line is the next part of that entry. If the cut finds a smaller level number first, the levels are mixed and the declaration is wrong.

*The steps.*

```text
A1: stack := [(0, null)].   FIRST := null.
A2: if the input is empty stop.
    read (L, P).   take a node Q from AVAIL.
A3: PREV(Q) := LINK(P).   LINK(P) := Q.   NAME(Q) := P.
A4: (L1, P1) := top of the stack.
    if L1 < L:
        if P1 = null: FIRST := Q  else  CHILD(P1) := Q
        go to A6.
A5: while L1 > L: pop the stack; (L1, P1) := the new top.
    if L1 < L: report an error (mixed levels).
    SIB(P1) := Q.   pop the stack.   (L1, P1) := the new top.
A6: PARENT(Q) := P1.   CHILD(Q) := null.   SIB(Q) := null.
A7: push (L, Q).   go to A2.
```

*Invariant.* At the start of A2, the entries of the stack, from the bottom, are $(0, \Lambda)$ and then the pairs for the chain of open lines from a root down to the last line read. The level numbers on the stack grow strictly from the bottom to the top. Every node made so far has its five links right with respect to the lines read, except that the SIB and CHILD of a node that is on the stack may still be $\Lambda$.

*Why it holds.* After A1 the stack has only the sentinel $(0, \Lambda)$, and no line is read. In an execution of A2 to A7, the new line has level $L > 0$. The first branch of A4 applies when the top is smaller, so the new line is the first part of the top line, and the stack with $(L, Q)$ on top still has growing levels. In A5 the entries that have a level above $L$ are the lines whose groups are closed by the new line. They leave the stack: no later line can be a part of them, since their level is higher than the new one. The stop at an equal level means that the new line is the next part of that group. The entry for it leaves too, and $(L, Q)$ takes the place, so the SIB link of the old last part is set. A stop at a smaller level means that the last group has parts at two different levels, which rule (a) forbids.

*Stop.* Each input pair pushes one entry and each pop removes one that a push made. The algorithm reads the whole input and stops.

*Run.* The input is the 16 lines above, in the order of the declaration. The column Act shows the link that gets the new node in step A4 or A5. The column Stack shows the stack after A7, from the bottom, without the sentinel.

| Line | Input | Node | PREV | PARENT | Act | Stack after A7 |
|---|---|---|---|---|---|---|
| 1 | (1, ORD) | ORD1 | $\Lambda$ | $\Lambda$ | FIRST = ORD1 | (1, ORD1) |
| 2 | (3, WHEN) | WHEN2 | $\Lambda$ | ORD1 | CHILD(ORD1) = WHEN2 | (1, ORD1) (3, WHEN2) |
| 3 | (5, DAY) | DAY3 | $\Lambda$ | WHEN2 | CHILD(WHEN2) = DAY3 | (1, ORD1) (3, WHEN2) (5, DAY3) |
| 4 | (5, HOUR) | HOUR4 | $\Lambda$ | WHEN2 | SIB(DAY3) = HOUR4 | (1, ORD1) (3, WHEN2) (5, HOUR4) |
| 5 | (3, ITEM) | ITEM5 | $\Lambda$ | ORD1 | SIB(WHEN2) = ITEM5 (1 popped first) | (1, ORD1) (3, ITEM5) |
| 6 | (6, CODE) | CODE6 | $\Lambda$ | ITEM5 | CHILD(ITEM5) = CODE6 | (1, ORD1) (3, ITEM5) (6, CODE6) |
| 7 | (6, QTY) | QTY7 | $\Lambda$ | ITEM5 | SIB(CODE6) = QTY7 | (1, ORD1) (3, ITEM5) (6, QTY7) |
| 8 | (6, COST) | COST8 | $\Lambda$ | ITEM5 | SIB(QTY7) = COST8 | (1, ORD1) (3, ITEM5) (6, COST8) |
| 9 | (1, INV) | INV9 | $\Lambda$ | $\Lambda$ | SIB(ORD1) = INV9 (2 popped first) | (1, INV9) |
| 10 | (4, WHEN) | WHEN10 | WHEN2 | INV9 | CHILD(INV9) = WHEN10 | (1, INV9) (4, WHEN10) |
| 11 | (6, HOUR) | HOUR11 | HOUR4 | WHEN10 | CHILD(WHEN10) = HOUR11 | (1, INV9) (4, WHEN10) (6, HOUR11) |
| 12 | (6, DAY) | DAY12 | DAY3 | WHEN10 | SIB(HOUR11) = DAY12 | (1, INV9) (4, WHEN10) (6, DAY12) |
| 13 | (4, ITEM) | ITEM13 | ITEM5 | INV9 | SIB(WHEN10) = ITEM13 (1 popped first) | (1, INV9) (4, ITEM13) |
| 14 | (5, CODE) | CODE14 | CODE6 | ITEM13 | CHILD(ITEM13) = CODE14 | (1, INV9) (4, ITEM13) (5, CODE14) |
| 15 | (5, QTY) | QTY15 | QTY7 | ITEM13 | SIB(CODE14) = QTY15 | (1, INV9) (4, ITEM13) (5, QTY15) |
| 16 | (5, PRICE) | PRICE16 | $\Lambda$ | ITEM13 | SIB(QTY15) = PRICE16 | (1, INV9) (4, ITEM13) (5, PRICE16) |

At the end the stack is INV9, ITEM13 and PRICE16, the table of the definition above is complete, and FIRST $=$ ORD1. Lines 4, 5 and 9 show the cut: line 5 (ITEM, level 3) removes HOUR4 and finds WHEN2 with level 3, and line 9 (INV, level 1) removes COST8 and ITEM5, and finds ORD1 with level 1. Line 9 sets SIB(ORD1), so the two top-level groups are linked as siblings.

*A run with an error.* The input is $(1, \mathrm{X})$, $(3, \mathrm{Y})$, $(5, \mathrm{Z})$, $(4, \mathrm{W})$. After the line Z the stack is $(1, \mathrm{X})$, $(3, \mathrm{Y})$, $(5, \mathrm{Z})$. The line W has level 4. A5 removes the entry $(5, \mathrm{Z})$ and the new top has level 3, which is lower than 4, so A5 reports the error. The groups of Y would have parts at the levels 5 and 4.

*Cost.* A2, A3, A4, A6 and A7 each run once for each line. A5 runs once for each line that does not start a group, and once more for each entry that it pops. For the 16 lines above, the steps run $1 + 17 + 16 \cdot 4 + 13 = 95$ times: one for A1, 17 for A2 (16 lines and the final test), 16 each for A3, A4, A6 and A7, and 13 for A5. Of the 13, nine are first visits, one for each line that is not the first part of a group, and four are pops: one for HOUR4, one each for COST8 and ITEM5 at line 9, and one for DAY12 at line 13. The time is linear in the number of lines, since each pop is paid for by a push.

**Algorithm C2.2.4.5 (check a qualified reference, TAOCP Algorithm 2.4B).** The input is the entries $P_0, P_1, \ldots, P_n$ of the Symbol Table for $A_0, \ldots, A_n$. The output is the node $Q$ that the reference names, with $Q = \Lambda$ when no item fits, and an error signal when two items fit.

Node: Algorithm 2.4B · Lean: not yet stated

*The idea.* Take each node of the name $A_0$ in turn, through LINK and PREV. For each one, climb the PARENT links and look for $A_1$, then for $A_2$ above it, and so on. The names $A_1, \ldots, A_n$ need not be on consecutive ancestors, so the climb skips ancestors that do not match. If the climb finds all of them, the node fits.

*The steps.*

```text
B1: Q := null.   P := LINK(P0).
B2: if P = null stop (Q is the answer).
    S := P.   k := 0.
B3: if k = n:
        if Q is not null: signal that two items fit.
        Q := P.   P := PREV(P).   go to B2.
B4: k := k + 1.
B5: S := PARENT(S).
    if S = null: P := PREV(P).   go to B2.
B6: if NAME(S) = P_k go to B3  else go to B5.
```

*Invariant.* At B3, the nodes $S_0 = P$, $S_1, \ldots, S_k = S$ lie on the path from $P$ to the root. For each $j \le k$, NAME$(S_j) = P_j$, and $S_{j+1}$ is the nearest ancestor of $S_j$ that has the name $P_{j+1}$. At B5, the node $S$ is an ancestor of $P$ that is above all the ancestors tested so far.

*Why it holds.* At B2, $k = 0$ and $S = P$, and NAME$(P) = P_0$ since $P$ is on the list of $A_0$. B4 and B5 go up one parent and test it in B6. A failure of the test goes up again in B5, so the nearest ancestor that matches $P_k$ is found, as the invariant needs. A match goes to B3. If $k = n$, all the names are found in order, so $P$ fits the reference, and the algorithm moves to the next node of the list. If B5 reaches the root, no ancestor above $S$ has the name, so $P$ does not fit.

*Correctness.* The greedy climb is right: if some chain of ancestors $S_1, \ldots, S_n$ with the right names exists, the nearest match of $P_1$ lies at or below $S_1$, and each later nearest match lies at or below the chain. So the climb finds a chain whenever one exists.

*Stop.* The pointer $P$ moves along PREV once per round of B2, and the climb for one $P$ takes at most the depth of the forest. So the algorithm stops.

*Run 1.* The reference is DAY OF INV, so $n = 1$, $P_0$ is DAY and $P_1$ is INV. The first line shows the state after B1.

| After | $P$ | $S$ | $k$ | $Q$ |
|---|---|---|---|---|
| B1 | DAY12 | $\Lambda$ | $\Lambda$ | $\Lambda$ |
| B2 | DAY12 | DAY12 | 0 | $\Lambda$ |
| B4 | DAY12 | DAY12 | 1 | $\Lambda$ |
| B5 | DAY12 | WHEN10 | 1 | $\Lambda$ |
| B6 no | DAY12 | WHEN10 | 1 | $\Lambda$ |
| B5 | DAY12 | INV9 | 1 | $\Lambda$ |
| B6 yes | DAY12 | INV9 | 1 | $\Lambda$ |
| B3 match | DAY3 | INV9 | 1 | DAY12 |
| B2 | DAY3 | DAY3 | 0 | DAY12 |
| B4 | DAY3 | DAY3 | 1 | DAY12 |
| B5 | DAY3 | WHEN2 | 1 | DAY12 |
| B6 no | DAY3 | WHEN2 | 1 | DAY12 |
| B5 | DAY3 | ORD1 | 1 | DAY12 |
| B6 no | DAY3 | ORD1 | 1 | DAY12 |
| B5 fail | $\Lambda$ | $\Lambda$ | 1 | DAY12 |
| B2 stop | $\Lambda$ | $\Lambda$ | 1 | DAY12 |

The first node of DAY, which is DAY12, climbs through WHEN10 (not INV) to INV9, which fits, so $Q =$ DAY12. The second node, DAY3, climbs through WHEN2 and ORD1 to the root and fails. The answer is DAY12 and there is no error.

*Run 2.* The reference HOUR OF WHEN has $n = 1$ and two fitting nodes. The first node, HOUR11, has the parent WHEN10, which fits, so $Q =$ HOUR11. The second node, HOUR4, has the parent WHEN2, which fits, so B3 finds $Q \ne \Lambda$ and signals that two items fit. The bare name QTY has $n = 0$, and QTY15 and QTY7 both fit, so it is an error too. The reference COST OF INV finds COST8, climbs through ITEM5 and ORD1 to the root, and fails, so $Q = \Lambda$. The reference CODE OF ITEM OF ORD has $n = 2$. The node CODE14 finds ITEM13 and then INV9, which is not ORD, and fails at the root. The node CODE6 finds ITEM5 and ORD1, so $Q =$ CODE6.

*Cost.* For a reference of $n + 1$ names, the algorithm visits each node of the name $A_0$ once, and for each it climbs at most the depth $d$ of the forest. The time is at most $c \cdot m \cdot d$ for $m$ nodes with the name $A_0$. The links CHILD and SIB are not used. The algorithm never searches the whole table, because LINK and PREV bring it straight to the nodes of the name.

**Algorithm C2.2.4.6 (find the corresponding pairs, TAOCP Algorithm 2.4C).** The input is two nodes $P_0$ and $Q_0$ for the groups $\alpha$ and $\beta$. The output is the list of pairs $(P, Q)$ of the items $\alpha'$ and $\beta'$ of the definition of MOVE CORRESPONDING.

Node: Algorithm 2.4C · Lean: not yet stated

*The idea.* Walk the tree of $\alpha$ in preorder. Keep a second pointer in the tree of $\beta$ that stays at the matching level. When $P$ goes down to the first part of a group, $Q$ goes down to the first part of the matching group, and it looks along the parts of that group for the name of $P$. When $P$ has no more parts at its level, both pointers go up.

*The steps.*

```text
C1: P := P0.   Q := Q0.
C2: if CHILD(P) = null or CHILD(Q) = null:
        output (P, Q).   go to C5.
    P := CHILD(P).   Q := CHILD(Q).
C3: if NAME(P) = NAME(Q) go to C2.
    if SIB(Q) is not null: Q := SIB(Q).   go to C3.
C4: if SIB(P) is not null: P := SIB(P).   Q := CHILD(PARENT(Q)).   go to C3.
    P := PARENT(P).   Q := PARENT(Q).
C5: if P = P0 stop.   go to C4.
```

*Invariant.* At each arrival at C3, the nodes $P$ and $Q$ have the same depth below $P_0$ and $Q_0$, and the parent of $Q$ and the parent of $P$ are a matched pair, that is, their names agree from the item up to the group. The items of the tree of $\alpha$ that come before $P$ in preorder have been dealt with: each has been output, or it has no partner, or it is a group with parts that were dealt with.

*Why it holds.* C1 starts with the pair $(P_0, Q_0)$, which is matched by the definition. C2 goes down to the first parts of two matched groups. C3 searches along the parts of the matched group of $Q$ for the name of $P$, and a failure with $Q$ at the end of the list goes to C4. C4 moves $P$ to its next sibling and puts $Q$ back at the first part of the matched group in $\beta$, and when $P$ is the last part, both pointers go to the matched parents. The match of the parents is the invariant at the start of the walk below them. C5 stops when $P$ is back at $P_0$.

*Stop.* The pointer $P$ makes a preorder walk of the tree below $P_0$ and the walk is finite. The pointer $Q$ moves only along the parts of one group at a time.

*Run.* The groups are ORD1 and INV9. The Event column names the step that ended.

| Event | $P$ | $Q$ |
|---|---|---|
| C1 | ORD1 | INV9 |
| C2 down | WHEN2 | WHEN10 |
| C3 match | WHEN2 | WHEN10 |
| C2 down | DAY3 | HOUR11 |
| C3 next Q | DAY3 | DAY12 |
| C3 match | DAY3 | DAY12 |
| C2 output | DAY3 | DAY12 |
| C4 sibling | HOUR4 | HOUR11 |
| C3 match | HOUR4 | HOUR11 |
| C2 output | HOUR4 | HOUR11 |
| C4 up | WHEN2 | WHEN10 |
| C4 sibling | ITEM5 | WHEN10 |
| C3 next Q | ITEM5 | ITEM13 |
| C3 match | ITEM5 | ITEM13 |
| C2 down | CODE6 | CODE14 |
| C3 match | CODE6 | CODE14 |
| C2 output | CODE6 | CODE14 |
| C4 sibling | QTY7 | CODE14 |
| C3 next Q | QTY7 | QTY15 |
| C3 match | QTY7 | QTY15 |
| C2 output | QTY7 | QTY15 |
| C4 sibling | COST8 | CODE14 |
| C3 next Q | COST8 | QTY15 |
| C3 next Q | COST8 | PRICE16 |
| C4 up | ITEM5 | ITEM13 |
| C4 up | ORD1 | INV9 |
| C5 stop | ORD1 | INV9 |

The output has four pairs: $(\mathrm{DAY3}, \mathrm{DAY12})$, $(\mathrm{HOUR4}, \mathrm{HOUR11})$, $(\mathrm{CODE6}, \mathrm{CODE14})$ and $(\mathrm{QTY7}, \mathrm{QTY15})$. These are the four moves of the definition above. The group pair (WHEN2, WHEN10) is not output, since both have parts. The item COST8 searched the parts of ITEM13 and found no COST, and it is not output.

*Cost.* The pointer $P$ makes each node of the tree of $\alpha$ the center of one preorder visit. For each such visit $Q$ may scan the parts of one group of $\beta$, so the time is at most the number of nodes of $\alpha$ times the largest number of parts in a group of $\beta$. The run below has 27 rows, and the largest group of $\beta$ has 3 parts. Algorithm C uses NAME, CHILD, SIB and PARENT, and it does not use PREV.

**Analysis C2.2.4.7 (what each link buys, TAOCP Section 2.4).** The five links make a complete set for Algorithms B and C: when an algorithm needs another node, its address is in a link already. Each link answers one question. PREV gives the next node of the same name, and without it Algorithm B must search the table for the nodes of a name. PARENT gives the group of an item, and without it Algorithm B has no way up. NAME gives the name of a node in one step, and without it the tests in B6 and C3 compare names by other means. CHILD and SIB give the shape of the forest. The cost of the five links is five words in each node, which is 80 link fields for the 16 lines of the example.

Node: 2.4-anal-links · Lean: not yet stated

*Explanation.* Table building (Algorithm A) is slower for each link, since it has to set each one, but it is done once, and the algorithms B and C run many times. The links are not equally important. Three remarks show that the set can shrink.

*The CHILD link of a table in consecutive memory.* Algorithm A makes the nodes in the order of the lines, one after another. So the first part of a group is the node at the next address, and CHILD is either $\Lambda$ or the node $P + 1$. In the table above, each nonempty CHILD is the next line: ORD1 $\to$ WHEN2, WHEN2 $\to$ DAY3, ITEM5 $\to$ CODE6, INV9 $\to$ WHEN10, WHEN10 $\to$ HOUR11, ITEM13 $\to$ CODE14. One bit that says whether the line is a group is enough.

*The PARENT link in Algorithm C.* A stack of the pairs in use would give the parent in C4 and C5. Algorithm B needs the parent for the climb, so PARENT stays.

*The NAME link.* Without it, B6 and C3 can compare the names by a search of the Symbol Table. That makes the inner loops slower. The section notes that a compiler uses NAME in other places too, for example in messages.

*Example.* If the table has 16 nodes of 5 links, it has 80 fields. A table with the five links of PREV, PARENT, NAME, SIB and a 1-bit CHILD has 64 fields and 16 bits. A table with the two links PREV and SCOPE of the next definition has 32 fields.

**Definition C2.2.4.8 (the two-link table of the Data Table in consecutive memory, TAOCP exercises 2.4-12 to 2.4-14).** Store the nodes at consecutive addresses $1, 2, \ldots$ in the order of the lines. Each node has PREV, as before, and SCOPE, the address of the last elementary item of the group. For an elementary item, SCOPE$(P) = P$.

Node: 2.4-def-scope · Lean: not yet stated

*Explanation.* A group occupies the lines from its own to the last line of its group, because the lines of a group follow it in preorder. So SCOPE of a group is the last line below it. The node $P$ lies below the node $Q$ if and only if $Q < P \le \mathrm{SCOPE}(Q)$. The links PARENT, CHILD and SIB are then replaced by tests on addresses and a short search.

*Example.* The SCOPE of each node of the 16 lines is in the table. The numbers are the positions.

| Node | position | SCOPE | | Node | position | SCOPE |
|---|---|---|---|---|---|---|
| ORD1 | 1 | COST8 (8) | | INV9 | 9 | PRICE16 (16) |
| WHEN2 | 2 | HOUR4 (4) | | WHEN10 | 10 | DAY12 (12) |
| DAY3 | 3 | DAY3 (3) | | HOUR11 | 11 | HOUR11 (11) |
| HOUR4 | 4 | HOUR4 (4) | | DAY12 | 12 | DAY12 (12) |
| ITEM5 | 5 | COST8 (8) | | ITEM13 | 13 | PRICE16 (16) |
| CODE6 | 6 | CODE6 (6) | | CODE14 | 14 | CODE14 (14) |
| QTY7 | 7 | QTY7 (7) | | QTY15 | 15 | QTY15 (15) |
| COST8 | 8 | COST8 (8) | | PRICE16 | 16 | PRICE16 (16) |

Is DAY12 below INV9? The test $9 < 12 \le 16$ holds, so yes. Is DAY12 below ORD1? $1 < 12 \le 8$ fails, so no. Is HOUR4 below WHEN2? $2 < 4 \le 4$ holds, so yes. Is CODE14 below ITEM5? $5 < 14 \le 8$ fails, so no. The group tests of Algorithm B become tests of this kind, and the climb through PARENT becomes a scan over the addresses below $P$. The two-link table of 16 nodes has 32 fields where the five-link table has 80, and the algorithms run a little slower.

### The exercises

The table has the 15 exercises of Section 2.4. The Kind column is the kind that X1 gives to its solution, and the Markers column is as X1 gives it.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.4-1 | 0 |  | K2 | not yet stated | X1, Exercise 2.4-1 |
| 2.4-2 | 10 |  | K7 | not yet stated | X1, Exercise 2.4-2 |
| 2.4-3 | 22 |  | K5 | not yet stated | X1, Exercise 2.4-3 |
| 2.4-4 | 26 | ▶ | K5 | not yet stated | X1, Exercise 2.4-4 |
| 2.4-5 | 20 |  | K5 | not yet stated | X1, Exercise 2.4-5 |
| 2.4-6 | 23 |  | K5 | not yet stated | X1, Exercise 2.4-6 |
| 2.4-7 | 15 |  | K8 | not yet stated | X1, Exercise 2.4-7 |
| 2.4-8 | 10 |  | K3 | not yet stated | X1, Exercise 2.4-8 |
| 2.4-9 | 23 | M | K1 | not yet stated | X1, Exercise 2.4-9 |
| 2.4-10 | 23 |  | K5 | not yet stated | X1, Exercise 2.4-10 |
| 2.4-11 | 23 | ▶ | informal | not yet stated | X1, Exercise 2.4-11 |
| 2.4-12 | 25 |  | K5 | not yet stated | X1, Exercise 2.4-12 |
| 2.4-13 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.4-13 |
| 2.4-14 | 28 | ▶ | K5 | not yet stated | X1, Exercise 2.4-14 |
| 2.4-15 | 25 |  | K5 | not yet stated | X1, Exercise 2.4-15 |

Exercises 1 and 2 are about the order of the lines and the time of Algorithm A, and they take a few minutes. Exercises 3 and 4 change Algorithm A: one asks for another rule on level numbers, the other for the check of rule (c). Exercises 5 and 6 change Algorithm B for a linked list of names and for the PL/I rule. Exercises 7 and 8 are on MOVE CORRESPONDING, and the run of Algorithm C above is the check. Exercise 9 is the proof of Algorithm C. Exercises 10 and 11 ask about the NAME link and about faster tables. Exercises 12 to 14 design the three algorithms for the two-link table. Exercise 15 builds the table with no extra storage for the stack.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. A model of this section needs a forest of declared items with a name for each, and a function from a qualified reference to the set of items that fit. Algorithm B is then a program that computes this set, and its correctness is the statement that the set has the right size. No Mathlib name is claimed here.

### Notes and history

The book says that at least six compiler writers of the early 1960s found the five-link table independently, and that H. W. Lawson, Jr. published it first, in 1962. D. M. Dahm found the two-link form with sequential storage in 1965. The PL/I variants of the rules are exercises 3 and 6. The declarations of this chapter are made up, and each table was checked with a program that runs the three algorithms.
