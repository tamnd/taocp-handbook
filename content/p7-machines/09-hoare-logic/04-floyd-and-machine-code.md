---
title: Floyd's method and machine code
follows: "1.2.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2, P7.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Floyd's method and machine code

### Statement

A machine program has no while and no if, only cells, a program counter and jumps, so the rules of Section 2 do not apply to it as they stand. Floyd's method does. It puts an assertion at some of the cells and checks the straight pieces of code between them, and the loop invariant becomes the assertion at a cell on the cycle. Here it is applied on the machine S8 of chapter 2 to the multiplication T of chapter 2 and to a new program G for the greatest common divisor.

**Definition P7.9.36 (assertion on a machine state).** A state of S8 is the triple of the accumulator $A$, the cells $M[0], \dots, M[15]$ and the program counter $p$. An *assertion at the cell $c$* is a formula about $A$ and the cells, with logical variables allowed. It is *true at a visit of $c$* when the state has $p = c$ and the formula holds, before the instruction of $c$ runs.

**Example P7.9.37.** The assertion $A = M[12] \wedge M[13] > 0$ at the cell $1$ is true at a visit with $A = 9$, $M[12] = 9$, $M[13] = 6$. It is false at a visit with $A = 9$, $M[12] = 8$.

**Example P7.9.38.** The assertion $M[14] = x(y_0 - M[13])$ at the cell $0$ of T, with the logical variables $x$ and $y_0$, is true at the first visit if $M[14] = 0$ and $M[13] = y_0$.

An assertion at every cell would be tedious; it is enough to cut each cycle once.

**Definition P7.9.39 (cut points and paths).** A set $C$ of cells is a *set of cut points* when it contains the first cell and each halting cell, and when each cycle of the flow of control passes through a cell of $C$. A *path* is a run of instructions that starts at a cut point, ends at a cut point, and passes no cut point between. The *verification condition* of a path is: if the assertion of the start holds, and the branches of the path are taken as the path says, then the assertion of the end holds after the effect of the path.

**Example P7.9.40.** The program T has the cut points $0$ and $8$. The first is the start and the head of the loop, the second the HLT. The paths are: the path from $0$ to $0$ through the cells $0, 1, 2, \dots, 7$ with JZ not taken, and the path from $0$ to $8$ with JZ taken.

**Example P7.9.41.** The program G below has the cut points $0$ and $10$. It has three paths: $0 \to 10$, and two paths $0 \to 0$, one with the cells $0, 1, 2, 3, 4, 5$ and one with $0, 1, 2, 3, 6, 7, 8, 9$.

**Theorem P7.9.42 (Floyd).** Let $C$ be a set of cut points with an assertion $Q_c$ for each $c \in C$, and let all verification conditions hold. Take a run from the first cell with $Q_{\text{first}}$ true. Whenever the run visits a cell $c \in C$, the assertion $Q_c$ is true at that visit.

*Proof.* The idea is that a run is a chain of paths, and each verification condition passes the truth of one assertion to the next. The run visits the cut points in some order $c_1, c_2, \dots$, with $c_1$ the first cell. Induct on $j$. For $j = 1$, $Q_{c_1}$ is true by the assumption. Take $j \ge 1$. The part of the run between the visit $j$ and the visit $j + 1$ is a path, since it starts and ends at a cut point and passes none between. The assertion $Q_{c_j}$ is true at the visit $j$, by the hypothesis of the induction, and the run takes the branches that the path lists. The verification condition of the path gives that $Q_{c_{j+1}}$ is true at the visit $j + 1$. $\square$

In particular, if the run reaches a halting cell, its assertion is true there. This is partial correctness again: the theorem does not say that the run halts. A run that never halts visits cut points forever, since each cycle holds one, and the theorem still holds at each visit.

**Definition P7.9.43 (a program for S8: G).** The program G has the cells

| cell | word | instruction | cell | contents |
|---|---|---|---|---|
| 0 | 112 | LDA 12 | 12 | $a$ |
| 1 | 413 | SUB 13 | 13 | $b$ |
| 2 | 610 | JZ 10 | 10 | HLT (word $0$) |
| 3 | 706 | JN 6 | | |
| 4 | 212 | STA 12 | | |
| 5 | 500 | JMP 0 | | |
| 6 | 113 | LDA 13 | | |
| 7 | 412 | SUB 12 | | |
| 8 | 213 | STA 13 | | |
| 9 | 500 | JMP 0 | | |

The cells $10, 11, 14, 15$ hold $0$. G takes two positive integers $a$ and $b$, with $a, b \le 999$, in the cells $12$ and $13$. It subtracts the smaller from the larger, in place, until the two are equal, and then halts. Replacing the larger number by the difference keeps the common divisors, so the proof carries the greatest common divisor along.

**Theorem P7.9.44 (G).** Let the cells $12$ and $13$ hold $m_0 > 0$ and $n_0 > 0$ at the start. If G halts, both cells hold $g = \gcd(m_0, n_0)$.

*Proof.* The idea is to give every cell an assertion, so that each verification condition is the effect of one instruction. Put $K$ for the assertion $M[12] > 0 \wedge M[13] > 0 \wedge \gcd(M[12], M[13]) = g$. At each cell the assertion below holds. Write $a$ for $M[12]$ and $b$ for $M[13]$.

| cell | assertion | cell | assertion |
|---|---|---|---|
| 0 | $K$ | 6 | $K \wedge A = a - b \wedge A < 0$ |
| 1 | $K \wedge A = a$ | 7 | $K \wedge a < b \wedge A = b$ |
| 2 | $K \wedge A = a - b$ | 8 | $K \wedge a < b \wedge A = b - a$ |
| 3 | $K \wedge A = a - b \wedge A \ne 0$ | 9 | $K$ |
| 4 | $K \wedge A = a - b \wedge A > 0$ | 10 | $a = b = g$ |
| 5 | $K$ | | |

The assertion at the cell $0$ holds at the start, since $\gcd(m_0, n_0) = g$ by the definition of $g$.

Cells $0 \to 1$, $1 \to 2$: LDA 12 gives $A = a$. SUB 13 gives $A = a - b$. Nothing else changes. Cell $2 \to 3$: JZ does not jump when $A \ne 0$. Cell $2 \to 10$: JZ jumps when $A = a - b = 0$. Then $a = b$, and $\gcd(a, a) = a$, so $a = b = \gcd(a, b) = g$. This is the assertion at the cell $10$. Cell $3 \to 4$: JN does not jump when $A \ge 0$, and $A \ne 0$, so $A > 0$. Cell $3 \to 6$: JN jumps when $A < 0$.

Cell $4 \to 5$: STA 12 puts $A = a - b > 0$ in $M[12]$. The new $a$ is $a - b$, which is positive. The cell $13$ is unchanged and positive. The greatest common divisor of $a - b$ and $b$ is the greatest common divisor of $a$ and $b$, since the pairs have the same common divisors: a divisor of $a$ and $b$ divides $a - b$, and a divisor of $a - b$ and $b$ divides $a$. So $K$ holds. Cell $5 \to 0$: JMP changes only $p$.

Cell $6 \to 7$: LDA 13 gives $A = b$. From the assertion at 6, $a - b < 0$, so $a < b$. Cell $7 \to 8$: SUB 12 gives $A = b - a$, which is positive. Cell $8 \to 9$: STA 13 puts $b - a > 0$ in $M[13]$. The pair $(a, b - a)$ has the same divisors as $(a, b)$, so $K$ holds. Cell $9 \to 0$: JMP. $\square$

Here is the run of G with $a = 9$ and $b = 6$, so $g = 3$. The table gives the cell, the value of $A$, the cells $12$ and $13$ before the instruction, and the clock before it.

| cell | $A$ | $M[12]$ | $M[13]$ | clock | cell | $A$ | $M[12]$ | $M[13]$ | clock |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 9 | 6 | 0 | 7 | 6 | 3 | 6 | 17 |
| 1 | 9 | 9 | 6 | 2 | 8 | 3 | 3 | 6 | 19 |
| 2 | 3 | 9 | 6 | 4 | 9 | 3 | 3 | 3 | 21 |
| 3 | 3 | 9 | 6 | 5 | 0 | 3 | 3 | 3 | 22 |
| 4 | 3 | 9 | 6 | 6 | 1 | 3 | 3 | 3 | 24 |
| 5 | 3 | 3 | 6 | 8 | 2 | 0 | 3 | 3 | 26 |
| 0 | 3 | 3 | 6 | 9 | 10 | 0 | 3 | 3 | 27 |
| 1 | 3 | 3 | 6 | 11 | | | | | |
| 2 | $-3$ | 3 | 6 | 13 | | | | | |
| 3 | $-3$ | 3 | 6 | 14 | | | | | |
| 6 | $-3$ | 3 | 6 | 15 | | | | | |

Read the table down the left block, then down the right. Three rows can be checked against the assertions. Row "4": $A = 3 = 9 - 6 > 0$. Row "7": $A = 6 = b$ and $a = 3 < 6$. Row "10": $a = b = 3 = g$. The final time of the run is $27 + 1 = 28$, which is $9p + 13q + 6$ with $p = q = 1$ (Section 3 of chapter 10).

The proof of T has the same form. The cut points of T are $0$ and $8$. The assertion at $0$ is $M[13] = r \wedge 0 \le r \le y_0 \wedge M[14] = x(y_0 - r) \wedge M[12] = x \wedge M[15] = 1$. The assertion at $8$ is $M[14] = x\,y_0$. The path $0 \to 8$ is LDA 13 then JZ taken: it needs $r = 0$, and the assertion gives $M[14] = x y_0$. The path $0 \to 0$ is the eight instructions of the body with JZ not taken. It needs $r \ne 0$, so $r \ge 1$. The state after the path has $M[13] = r - 1$ and $M[14] = x(y_0 - r) + x = x(y_0 - (r - 1))$, and the cells $12$ and $15$ are the same. So the assertion at $0$ holds again with $r - 1$ in place of $r$. This is the proof of chapter 2 in the form of Floyd's theorem.

### Examples

The proof of G above gives an assertion to each cell, so each verification condition is the effect of one instruction. With the cut points $\{0, 10\}$ alone there are three paths, but a condition may span up to eight instructions. The first proof is longer and easy to check; the second is short and needs more care. Start with the cut points, and add a cell when a condition is hard.

Suppose the assertion at the cell $5$ of G were $K \wedge A = M[12] - M[13]$. After STA 12 the cell $12$ holds $A$, so the difference $M[12] - M[13]$ is $A - b$ and not $A$, unless $b = 0$. The condition $4 \to 5$ fails, for example in the run above: at the row of the cell $5$, $A = 3$, $M[12] = 3$ and $M[13] = 6$, and $M[12] - M[13] = -3 \ne 3$.

A program without a loop needs fewer cut points. The program H computes $|x|$ from $M[12] = x$ into $M[13]$. Its cells are $112$ (LDA 12), $704$ (JN 4), $213$ (STA 13), $0$ (HLT), $111$ (LDA 11), $412$ (SUB 12), $213$ (STA 13), $0$ (HLT), and the cell $11$ holds $0$. The cut points are $0$, $3$ and $7$. The assertion at $3$ is $M[13] = x \wedge x \ge 0$ and at $7$ it is $M[13] = -x \wedge x < 0$. Both give $M[13] = |x|$. For $x = -5$ the run takes $10$ units, and for $x = 0$ or $x = 7$ it takes $6$. H has no cycle, so the first cell and the halting cells are enough.

### Exercises

Exercise 1 is about the encoding of instructions, and 2 and 3 run and annotate G. Exercises 4 and 7 turn one path of G and of T into a statement about numbers. Exercise 5 has no loop, and exercise 6 has a cycle with no cut point.

1. [10] Give the word of the instructions LDA 13, SUB 12, JN 6 and STA 12, and say what the word $610$ does when $A = 0$ and when $A = 5$.
2. [15] Run G with $a = 14$, $b = 6$. Give the table of the cell, $A$, $M[12]$, $M[13]$, and the final time. Check the assertion at the cells $4$ and $8$ in the rows where they occur.
3. [15] Write the assertion at the cell $7$ of G and prove the condition from the cell $6$ to the cell $7$ and to the cell $8$.
4. [M20] Write the verification condition of the path $0 \to 0$ through the cells $0, 1, 2, 3, 4, 5$ of G as one statement about $a$ and $b$, and prove it.
5. [20] Prove for the program H of the Examples that if it halts, then $M[13] = |x|$. Give an assertion at each of the cells $1$, $2$, $4$, $5$, $6$.
6. [M20] The definition of the cut points asks for a cut point on each cycle. Take the program with the cells LDA 11, LDA 12, JN 1, HLT, with the cut points $0$ and $3$ only. Show that it has an infinite number of paths from the cell $0$ to the cell $3$, and describe the path with $k$ turns of the cycle. Where does the proof of the theorem need that a path is finite?
7. [M22] For the program T, write out the verification condition of the path $0 \to 0$ as a table of the values of $A$, $M[13]$ and $M[14]$ after each of the eight instructions. Use the symbols $x$, $y_0$ and $r$. Check it on the rows $1$, $9$ and $17$ of the run of chapter 2 for $x = 7$, $y = 2$.

### Lean

The machine form of the method is the core of the Lean model of MIX. Its triple goes from an entry address to an exit address, which are two cut points. One rule gives the effect of a single instruction, another joins two paths, and further rules cover jumps taken and not taken. The loop rule is the case with one cut point on the cycle. The model proves a program that computes a maximum, and chapter 12 reads it. The project has no model of S8.

### Notes and history

The method of assertions at cut points is Floyd's (1967). Section 1.2.1 of TAOCP uses the same method on Algorithm 1.1E: assertions at the steps of a flow chart, and a check of each path. Hoare's rules of Section 2 are the same idea in the form of a program text. In a machine language the cut points are labels of the program, and a long program has an assertion at each label that a jump can reach. The programs T and G are the handbook's own, designed for S8.
