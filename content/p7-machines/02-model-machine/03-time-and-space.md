---
title: Time and space
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Time and space

### Statement

A program has a result and a cost, the time and the space of a run. The last section counted the time of the program T by adding the cost of each pass; this section makes that count a definition and finds the form of it that later chapters use for loops.

**Definition P7.2.18 (cost of an instruction).** A *cost function* $\tau$ gives to each instruction a number of time units $\tau \ge 1$. The *time* of a halting run that executes the instructions $I_1, \dots, I_m$ in this order is $\tau(I_1) + \cdots + \tau(I_m)$. The instruction HLT is counted.

Lean: `TAOCP.MIX.Instr.time` gives the cost of a MIX instruction in the unit $u$, from its operation code `c` and its modification `f`. The clock of a state is the field `time` of `TAOCP.MIX.State`. For a general machine, `TAOCP.CompMethod.cost` is the sum of a cost function over the states of a run, with `TAOCP.CompMethod.cost_add` for two runs in a row.

**Example P7.2.19.** In S8 the costs are $\tau(\mathrm{LDA}) = \tau(\mathrm{STA}) = \tau(\mathrm{ADD}) = \tau(\mathrm{SUB}) = 2$ and $\tau(\mathrm{JMP}) = \tau(\mathrm{JZ}) = \tau(\mathrm{JN}) = \tau(\mathrm{HLT}) = 1$. The two instructions LDA $13$ and HLT in a row cost $3$.

**Example P7.2.20.** In MIX each load (the operation codes $8$ to $23$) takes $2u$, each instruction with a code from $34$ to $55$ takes $1u$ (the input and output instructions, the jumps and the address transfers), and MOVE with $F$ words takes $1 + 2F$ units.

A loop executes the same instruction many times, so time is better counted by address.

**Definition P7.2.21 (frequency).** Let a halting run have its instructions at the addresses $p_1, \dots, p_m$. The *frequency* $N_a$ of the address $a$ is the number of $i$ with $p_i = a$.

**Theorem P7.2.22 (time as a sum over the addresses).** The time of the run is $\sum_a N_a \tau_a$, where $\tau_a$ is the cost of the instruction at the address $a$ and the sum is over all addresses of the program. The number of steps is $\sum_a N_a$.

Lean: `TAOCP.CompMethod.cost_eq_sum_visits` and `TAOCP.CompMethod.cost_steps_eq_sum_count` (proved in the project, for a cost that is constant on the sets $L_a$ of states at the address $a$); `TAOCP.CompMethod.visits` counts the visits to a set of states.

*Proof.* The idea is to add the same terms grouped by address. Group the $m$ terms $\tau(I_i)$ by the address $p_i$. The terms with the address $a$ are $N_a$ in number and each is $\tau_a$ when the program is not changed during the run. So their sum is $N_a \tau_a$. Each term is in exactly one group, so the sum of the groups is the time. The same grouping of the number $m = \sum_i 1$ gives $\sum_a N_a$. $\square$

The frequencies are tied to each other, which makes them computable without running the program.

**Theorem P7.2.23 (the flow law).** Take a halting run that starts at the address $s$ and stops at the HLT at the address $h$. For an address $a$, let $in(a)$ be the number of times that control enters $a$ from another instruction, and $out(a)$ the number of times that control leaves $a$ for another instruction. Then $N_a = in(a) + [a = s]$ and $N_a = out(a) + [a = h]$. So $in(a) + [a = s] = out(a) + [a = h]$.

*Proof.* Count the executions of $a$ by how each one begins, and again by how each one ends. Each execution of $a$ is either the first instruction of the run or it follows an execution of another instruction. In the first case $a = s$ and there is one such execution. In the second it is counted in $in(a)$. Each execution of $a$ is either the last instruction of the run, or it is followed by another instruction, which is counted in $out(a)$. The last instruction of a halting run is a HLT, and so it is the one at $h$. $\square$

The flow law is the *Kirchhoff law* of the program: the flow into a node is the flow out of it, with one unit put in at the start and one taken out at the end. Chapter 10 uses it to find the frequencies of a program without a trace.

**Definition P7.2.24 (space).** The *space* of a program is the number of memory cells that it uses, in code and in data. A cell that the program reads or writes counts, and a cell that the program does not touch does not count.

**Example P7.2.25.** T uses the cells $0$ to $8$ for code and $12$ to $15$ for data, so it uses $13$ of the $16$ cells of S8.

**Example P7.2.26.** A program that uses cells $0$ to $8$ for code and all the other cells for data has the space $16$, the whole memory.

### Examples

The frequencies of T show the theorem on time at work. For an input $y \ge 0$, the frequencies are $N_0 = N_1 = y + 1$, $N_2 = \dots = N_7 = y$ and $N_8 = 1$. The costs are $2, 1, 2, 2, 2, 2, 2, 1, 1$ for the cells $0$ to $8$. The time is
$$2(y+1) + (y+1) + y(2 + 2 + 2 + 2 + 2 + 1) + 1 = 14 y + 4.$$
The number of steps is $2(y + 1) + 6y + 1 = 8y + 3$. For $y = 2$ this is $19$, as many rows as the trace of the last section.

The flow law holds on T cell by cell. At the cell $0$: control is put in at the start, once, and enters from the cell $7$ $y$ times, so $N_0 = y + 1$. It leaves $0$ for the cell $1$ every time, $out(0) = y + 1$. At the cell $1$: $in(1) = y + 1$, and the exits are $y$ to the cell $2$ and $1$ to the cell $8$. At the cell $8$: $in(8) = 1$ and $[8 = h] = 1$, so $in(8) = out(8) + 1$ with $out(8) = 0$.

The flow graph for $y = 2$ has these edges with their counts: $0 \to 1$ three times, $1 \to 2$ twice, $1 \to 8$ once, $2 \to 3$, $3 \to 4$, $4 \to 5$, $5 \to 6$, $6 \to 7$ twice each and $7 \to 0$ twice. At each node the sum of the counts into it, plus one at the start node, equals the sum out of it, plus one at the end node.

The time $14 y + 4$ for $y = 0, 1, \dots, 9$ is $4, 18, 32, 46, 60, 74, 88, 102, 116, 130$.

A change of the cost function changes the costs and leaves the frequencies alone. Let the cost be $3$ for LDA, STA, ADD, SUB, $2$ for the jumps and $1$ for HLT. One pass of T then costs $3 + 2 + 3 + 3 + 3 + 3 + 3 + 2 = 22$ and the final test costs $3 + 2 + 1 = 6$, so the time is $22 y + 6$.

### Exercises

Exercises 1, 3 and 5 compute times from frequencies, and exercises 4 and 9 apply the flow law to T. Exercises 2, 7 and 10 prove bounds on time and frequency, and exercises 8 and 11 concern the space of S8 and the length of its runs.

1. [10] Use the frequencies to find the time of the maximum program of the answer to exercise 2.2-4 for $M[12] = 9$, $M[13] = 4$.
2. [M15] Let each cost be between $1$ and $2$. Prove that a halting run of $m$ steps has the time $T$ with $m \le T \le 2m$.
3. [15] Give $N_a$ for each address of T with $y = 4$, and the time by the sum.
4. [M20] Prove the flow law for the cell $1$ of T with $y = 4$ by counting the transitions in the run.
5. [20] The cost is $4$ for each load or store, $1$ for each jump and for HLT, $3$ for ADD and SUB. Find the time of T.
6. [M20] The input $y$ is uniform on $0, 1, \dots, 9$. Find the mean time of T.
7. [M22] A program has no loop: each instruction is executed at most once. Prove that the time is at most the sum of the costs of all its instructions.
8. [10] How many cells of data can a program have in S8 when its code takes $9$ cells?
9. [20] Draw the flow graph of T with the counts for $y = 3$.
10. [M23] A program of $n$ instructions has a run of $m$ steps. Prove that some instruction is executed at least $\lceil m / n \rceil$ times.
11. [M25] Prove that a halting run of S8 has at most $16 \cdot 1999^{17}$ steps, and explain why a cycle must follow if the run is longer.

### Lean

The project defines the cost of a run as the sum of a cost function over its states, and proves that it adds over two runs in a row, that it is the sum over the visits to each set of addresses, and that the number of steps is the sum of the counts. For MIX it defines the time of an instruction and proves the times of loads, stores, comparisons, jumps and MOVE. The clock advances by this time at each step, and a program starts with the clock at $0$.

### Notes and history

The count of the frequency of each instruction is the method of TAOCP Section 1.3.2 and of the analyses of Section 1.2.10, where the running time is a sum of frequencies times costs. Kirchhoff's law of the electric network is the law of the flow here, and TAOCP uses its name in the same sense. The unit of time of MIX is $u$, and chapter 4 gives the costs $\upsilon$ and $\mu$ of MMIX.
