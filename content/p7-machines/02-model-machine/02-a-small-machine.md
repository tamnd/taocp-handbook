---
title: A small machine
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## A small machine

### Statement

The proofs of this volume start on a machine small enough to follow completely, with eight instructions, one accumulator and sixteen cells. It stands in for MIX until chapter 3.

**Definition P7.2.13 (the machine S8).** The state of S8 is an accumulator $A$, a program counter $p$ and a memory of sixteen cells $M[0], \dots, M[15]$. Each of $A$ and the cells holds an integer from $-999$ to $999$. A word $w \ge 0$ is an instruction: its *operation* is $\lfloor w / 100 \rfloor$ and its *address* is $a = w \bmod 100$. At the start $A = 0$ and $p = 0$. The eight operations are:

| op | name | effect | time |
|---|---|---|---|
| 0 | HLT | the machine halts | 1 |
| 1 | LDA $a$ | $A \leftarrow M[a]$ | 2 |
| 2 | STA $a$ | $M[a] \leftarrow A$ | 2 |
| 3 | ADD $a$ | $A \leftarrow A + M[a]$ | 2 |
| 4 | SUB $a$ | $A \leftarrow A - M[a]$ | 2 |
| 5 | JMP $a$ | $p \leftarrow a$ | 1 |
| 6 | JZ $a$ | if $A = 0$ then $p \leftarrow a$ | 1 |
| 7 | JN $a$ | if $A < 0$ then $p \leftarrow a$ | 1 |

Each instruction adds the time of its row to the clock. Every instruction that does not jump sets $p \leftarrow p + 1$, and so does a jump that is not taken. The machine *faults* and halts if the operation is $8$ or $9$, if $a \ge 16$ for an operation that uses an address, if $p \ge 16$, or if a result in $A$ is outside $[-999, 999]$.

Lean: the project has no model of S8. The MIX model of chapter 3 is `TAOCP.MIX.State`, with the same form: registers, memory, `pc`, `time` and `status`.

**Example P7.2.14.** The word $213$ is STA $13$, since $213 = 2 \cdot 100 + 13$. The word $608$ is JZ $8$. The word $0$ is HLT.

**Example P7.2.15.** With $A = 5$, $M[3] = 4$, the word $403$ (SUB $3$) gives $A = 1$. The word $303$ (ADD $3$) gives $A = 9$. With $A = 600$ and $M[3] = 500$ the word $303$ makes a fault, since $1100 > 999$.

A first program should do something that has a result and a cost to prove: multiplication by repeated addition. S8 has no multiply instruction, so it adds $x$ to a running product $y$ times, counting $y$ down in a cell.

**Definition P7.2.16 (the program $\mathrm{T}$).** The program T multiplies $x$ by $y$, with $y \ge 0$, by $y$ additions. Its cells are:

| cell | word | instruction | cell | contents |
|---|---|---|---|---|
| 0 | 113 | LDA 13 | 12 | $x$ |
| 1 | 608 | JZ 8 | 13 | $y$ |
| 2 | 415 | SUB 15 | 14 | $0$ (the product $P$) |
| 3 | 213 | STA 13 | 15 | $1$ |
| 4 | 114 | LDA 14 | | |
| 5 | 312 | ADD 12 | | |
| 6 | 214 | STA 14 | | |
| 7 | 500 | JMP 0 | | |
| 8 | 0 | HLT | | |

The cells $9, 10, 11$ hold $0$.

**Theorem P7.2.17 (correctness and time of T).** Let $x$ and $y$ be integers with $y \ge 0$ and $|xy| \le 999$ and $|x| \le 999$. The program T halts with $M[14] = xy$ and uses $14y + 4$ units of time.

The proof pairs an invariant, which says what the loop has done after each pass, with a variant, which says that the loop must end. The invariant is that the product so far is $x$ times the number of passes made.

*Proof.* Name $y_0 = y$ the initial value of cell $13$. The *invariant* at the cell $0$ is: $M[13] = r$ with $0 \le r \le y_0$ and $M[14] = x (y_0 - r)$, and the cells $12$ and $15$ still hold $x$ and $1$.

At the start $r = y_0$ and $M[14] = 0 = x \cdot 0$. The invariant holds. Take a pass through the cells $0$ to $7$ with the invariant true and $r > 0$. The LDA puts $r$ in $A$, and JZ does not jump since $r \ne 0$. SUB gives $A = r - 1$ and STA stores it, so $M[13] = r - 1$. LDA $14$ loads $x(y_0 - r)$, ADD $12$ adds $x$ to give $x(y_0 - r + 1) = x(y_0 - (r - 1))$, and STA puts it in $M[14]$. The jump goes to the cell $0$ with the invariant true for $r - 1$.

No pass faults. The values in $A$ are $r$, $r - 1$, $x(y_0 - r)$ and $x(y_0 - r + 1)$. The last is the product of $x$ and a number up to $y_0$, so its absolute value is at most $|xy_0| \le 999$ when $x \ne 0$. The other values are at most $y_0 \le 999$ in the absolute value, since a cell holds at most $999$. A pass with $r > 0$ costs $2 + 1 + 2 + 2 + 2 + 2 + 2 + 1 = 14$ units. If $r = 0$, LDA loads $0$, the JZ jumps to the cell $8$ and the HLT halts. This end costs $2 + 1 + 1 = 4$ units. At the end $M[14] = x(y_0 - 0) = x y_0$.

The loop passes through the cell $0$ with $r = y_0, y_0 - 1, \dots, 1, 0$, which is $y_0 + 1$ times. The passes with $r > 0$ are $y_0$ in number. The variant is $r$: it falls by one in each pass and cannot go below $0$, so the loop ends after $y_0$ passes. The time is $14 y_0 + 4$. $\square$

Lean: not yet stated, because the project has no model of S8. The same proof for the MIX program of the maximum is `TAOCP.MIX.MaxExample.maxSpec` (chapter 12).

### Examples

The trace runs T with $x = 7$ and $y = 2$. The cells hold $[113, 608, 415, 213, 114, 312, 214, 500, 0, 0, 0, 0, 7, 2, 0, 1]$, and the table gives, after each instruction, the instruction executed, the value of $A$, the next $p$ and the clock.

| step | $p$ | instruction | $A$ after | next $p$ | clock |
|---|---|---|---|---|---|
| 1 | 0 | LDA 13 | 2 | 1 | 2 |
| 2 | 1 | JZ 8 | 2 | 2 | 3 |
| 3 | 2 | SUB 15 | 1 | 3 | 5 |
| 4 | 3 | STA 13 | 1 | 4 | 7 |
| 5 | 4 | LDA 14 | 0 | 5 | 9 |
| 6 | 5 | ADD 12 | 7 | 6 | 11 |
| 7 | 6 | STA 14 | 7 | 7 | 13 |
| 8 | 7 | JMP 0 | 7 | 0 | 14 |
| 9 | 0 | LDA 13 | 1 | 1 | 16 |
| 10 | 1 | JZ 8 | 1 | 2 | 17 |
| 11 | 2 | SUB 15 | 0 | 3 | 19 |
| 12 | 3 | STA 13 | 0 | 4 | 21 |
| 13 | 4 | LDA 14 | 7 | 5 | 23 |
| 14 | 5 | ADD 12 | 14 | 6 | 25 |
| 15 | 6 | STA 14 | 14 | 7 | 27 |
| 16 | 7 | JMP 0 | 14 | 0 | 28 |
| 17 | 0 | LDA 13 | 0 | 1 | 30 |
| 18 | 1 | JZ 8 | 0 | 8 | 31 |
| 19 | 8 | HLT | 0 | 9 | 32 |

At the end $M[14] = 14 = 7 \cdot 2$ and the clock is $32 = 14 \cdot 2 + 4$. The invariant shows at the end of each pass, in rows 8 and 16: $M[13] = 1$ and $M[14] = 7 = 7 \cdot (2 - 1)$, then $M[13] = 0$ and $M[14] = 14$.

Other inputs test the formula $14y + 4$. For $x = 7$ and $y = 3$ the run takes $46$ units and gives $21$. For $x = 5$ and $y = 0$ it takes $4$ units and gives $0$, the case where the loop body never runs. For $x = 9$ and $y = 1$ it takes $18$ units and gives $9$. All three agree with the formula.

The hypothesis $|xy| \le 999$ matters. With $x = 600$ and $y = 2$, the first ADD gives $600$ and the second gives $1200 > 999$, so the machine faults in the second pass and the product is not computed.

### Exercises

Exercises 1 and 2 are drills on the instructions, and exercise 3 runs T on a negative $x$. Exercises 4, 5 and 9 ask for programs of the same size as T. Exercises 6 to 8 test the proof of the theorem: what stays fixed, and what goes wrong when $y$ is negative or the product too large. Exercises 10 and 11 count what S8 can represent.

1. [10] Write the words of the instructions LDA 5, ADD 12, JN 3 and HLT.
2. [10] What does the word $709$ do when $A = -4$? When $A = 0$?
3. [15] Run T with $x = -3$ and $y = 2$, and give the final $M[14]$ and the time.
4. [20] Write a program for S8 that sets $M[14]$ to the larger of $M[12]$ and $M[13]$. Give its time for $M[12] = 4$, $M[13] = 9$ and for $M[12] = 9$, $M[13] = 4$.
5. [20] Write a program that computes $|M[12]|$ into $M[13]$, with one JN. The cell $11$ holds $0$.
6. [M20] Show that in T the cell $15$ and the cell $12$ never change.
7. [M22] Run T with $x = 7$ and $y = -1$. Show that the run ends in a fault, and find the pass and the instruction where the fault occurs.
8. [M20] Let $y > 0$ and $|x| \le 999$ with $|xy| > 999$. Find the pass of T in which the fault occurs, and say what $M[14]$ holds then.
9. [20] Give a program for S8 that counts $M[12] \ge 0$ down to $0$ and stores the number of passes in $M[13]$. The cell $15$ holds $1$. What is its time for $M[12] = 5$?
10. [M23] Show that no program for S8 can compute $2^{20}$, since $2^{20} > 999$. What is the largest power of $2$ that fits?
11. [25] Count the possible states of S8. Give a bound for the length of a run that does not repeat a state, and say why that bound is useless in practice.

### Lean

The project has no Lean model of S8. For MIX it has the corresponding kind of statement, a triple that gives the exact time of a piece of code between an entry and an exit. Chapter 12 proves one for the MIX program of the maximum, and the statement has the shape of the theorem above: a precondition, a postcondition, and a time that is a formula in the data.

### Notes and history

Teaching machines with a handful of instructions are common in textbooks of computer organisation, from the decimal machines of the 1950s to the register machines of the logic books. TAOCP uses MIX for the same purpose, with a word of five bytes and a larger set of instructions. S8 is a design of this handbook; its decimal word of three digits and a sign makes each instruction and each number easy to read on a trace.
