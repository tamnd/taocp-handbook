---
title: Interpretive routines
follows: "1.4.3"
nodes: [1.4.3-def-interpreter, 1.4.3-def-simulator]
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2, C1.1.4.1, C1.1.4.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Interpretive routines

### Overview

A program can be a list of numbers that the machine does not run itself. A second program, the interpretive routine, reads the list one item at a time, decides what each item means, and does the work. The list is a program in the language of the interpreter. Section 1.4.3 explains why this indirection pays. It lets a long program of many similar cases become a short table, it gives the passes of a compiler a compact form in which to hand work to each other, it makes a program independent of the machine that runs it, and it gives a good place to put checks that help to find errors.

The section also names the special case that the next two sections use. When the language is the machine language of a computer, the interpreter is a simulator of that computer. The section gives no program of its own. The programs of Sections 1.4.3.1 and 1.4.3.2 are its examples. This chapter writes a small interpreter in full, so that every claim about an interpreter has a program that can be run.

### The ideas

**An interpreter is a loop with three parts.** It takes the item that the program counter names, it jumps to the code that does what the item means, and it goes back to the loop. The program counter is a cell or a register of the interpreter, and the program that is interpreted is data. The state of the interpreted program is also data: some cells for its values and its counter.

**The jump through a table is the usual way to find the code.** The operation code is a small number. The interpreter jumps to the cell at the start of a table plus that number, and each cell of the table jumps to the code of one operation. The cost of finding the code is the same for every operation and does not depend on the number of operations.

**The cost of an item is a fixed overhead plus the cost of its operation.** The overhead is the work of fetching, splitting and dispatching. A language with operations that do much work per item makes this overhead small compared with the total.

**A language that fits the problem is shorter than the code that it stands for.** One item of the interpreted language can stand for a long sequence of machine instructions, and a call of a subroutine for each item would be longer than the item. The saving of space is the main reason to use an interpreter inside a larger program.

**A simulator is an interpreter for a machine language.** Its language is the set of instructions of a real or planned computer. Its state is the state of that computer, and its aim is to give the result that the computer would give. A simulator can also report what the real machine cannot report, such as the exact count of instructions, or can run on a computer of another kind.

### Definitions, results and proofs

**Definition C1.1.4.3.1 (interpretive routine, TAOCP Section 1.4.3).** A language is a set of items, each with a meaning that is a change of a state. An interpretive routine for the language is a program that has a state, a program counter, and a loop. The loop takes the item at the counter, advances the counter, and applies the change of state that the item means. If the item is a jump of the language, the change includes a new value of the counter. The loop stops when the item is a stop.

Node: 1.4.3-def-interpreter · Lean: not yet stated

*Explanation.* The line between an interpreter and an ordinary program is not sharp, and the definition does not try to draw it. An ordinary program that reads a table of numbers and does something for each of them is an interpreter for the language of the table. The word is used when the items are an instruction list in the sense of a program.

*Example.* The language of this chapter has five items. Each item is one MIX word with an operation code in byte $5$ and a number $a$ in bytes $1$ and $2$. The state is a value $V$, a count $C$ and the counter $P$ of the interpreted program. All three are $0$ at the start.

| Code | Name | Meaning |
|---|---|---|
| 0 | HALT | stop |
| 1 | ADD $a$ | $V \leftarrow V + a$ |
| 2 | MUL $a$ | $V \leftarrow V \cdot a$ |
| 3 | DECJ $a$ | $C \leftarrow C - 1$; if $C > 0$ then $P \leftarrow a$ |
| 4 | SETC $a$ | $C \leftarrow a$ |

The program with the items ADD 1, SETC 4, MUL 2, DECJ 2 and HALT is at the interpreted addresses $0$ to $4$. It sets $V = 1$, then it doubles $V$ four times, because DECJ goes back to the item at address $2$ while $C$ is positive after the decrement. The result is $V = 16$ and $C = 0$.

| Step | Item at $P$ | $P$ before | $V$ after | $C$ after | $P$ after |
|---|---|---|---|---|---|
| 1 | ADD 1 | 0 | 1 | 0 | 1 |
| 2 | SETC 4 | 1 | 1 | 4 | 2 |
| 3 | MUL 2 | 2 | 2 | 4 | 3 |
| 4 | DECJ 2 | 3 | 2 | 3 | 2 |
| 5 | MUL 2 | 2 | 4 | 3 | 3 |
| 6 | DECJ 2 | 3 | 4 | 2 | 2 |
| 7 | MUL 2 | 2 | 8 | 2 | 3 |
| 8 | DECJ 2 | 3 | 8 | 1 | 2 |
| 9 | MUL 2 | 2 | 16 | 1 | 3 |
| 10 | DECJ 2 | 3 | 16 | 0 | 4 |
| 11 | HALT | 4 | 16 | 0 | 4 |

*Proof that the program gives $V = 16$.* After step 2, $V = 1$ and $C = 4$. Let $j$ be the number of times that the pair MUL and DECJ has run. The claim is that after $j$ pairs, $V = 2^j$ and $C = 4 - j$, and that the counter is at the address $2$ when $j < 4$. For $j = 0$ this is the state after step 2. A pair doubles $V$ and decreases $C$ by $1$. The jump back is taken when the new $C$ is positive, which is when $j + 1 < 4$, so the counter is $2$ again. For $j + 1 = 4$ the counter goes to $4$, where the item is HALT. So the program stops with $V = 2^4 = 16$ and $C = 0$ after $4$ pairs. $\square$

**Definition C1.1.4.3.2 (simulator, TAOCP Section 1.4.3).** A simulator is an interpretive routine whose language is the machine language of a computer. Its state holds the registers, the memory and the counter of that computer, and one pass of its loop changes this state in the way that one instruction of the computer would.

Node: 1.4.3-def-simulator · Lean: not yet stated

*Explanation.* The word has another use, and the section keeps the two apart. A simulator of a discrete system models a physical or social system by a program that keeps a list of future events. Section 2.2.5 of the book treats such systems. In this chapter, simulator always means a simulator of a computer. The interpreter above is a simulator of a machine with the three registers $V$, $C$ and $P$ and of no memory except the program.

*Example.* Take the state $(P, V, C) = (3, 2, 4)$ and one pass of the loop. The item at address $3$ is DECJ 2. The pass computes $C = 3$, which is positive, so $P \leftarrow 2$. The state is now $(2, 2, 3)$. This is the row of step 4 in the table above, with the first column showing the state just after the step.

*Proof that the simulator is faithful.* Let $s_0$ be the starting state and let $f$ be the function that gives the state after one instruction of the machine. The claim is that after $k$ passes of the loop, the state of the simulator is $f^k(s_0)$. For $k = 0$ it is $s_0$. If it holds for $k$, the next pass takes the item at the counter of $f^k(s_0)$ and applies its meaning, which is $f$ by the definition of the loop, so the claim holds for $k + 1$. $\square$

**Theorem C1.1.4.3.3 (the cost of dispatch).** Let an interpreter have a loop that fetches an item, splits it into fields, advances the counter and jumps through a table of jumps. Then the work of the loop is the same for every item, and the time of an item is the time of this loop plus the time of its operation. Because the table has one cell for each code, the loop does not get longer when the language gets more operations.

Node: none · Lean: not yet stated

*Explanation.* The theorem is the reason that a table of jumps is used. A chain of comparisons would take more time for the later operations, and the time for an operation would depend on its place in the chain.

*Example.* The interpreter of the next program has a loop of $11$ u: LDA, STA, LD2 and LD3 take $2$ u each, and INC6, the jump through the table and the jump in the table take $1$ u each. The operations take these times in addition: ADD $7$ u, MUL $15$ u, SETC $3$ u, DECJ $8$ u when the jump is taken and $6$ u when it is not, and HALT $1$ u. So ADD takes $18$ u, MUL takes $26$ u, SETC takes $14$ u, DECJ takes $19$ u or $17$ u, and HALT takes $12$ u.

*Proof.* The lines of the loop before the jump through TABLE,3 are the same for every item. In the interpreter below they are LDA, STA, LD2, LD3 and INC6, which take $2+2+2+2+1 = 9$ u. The jump through TABLE,3 takes $1$ u and reaches the cell of the table with the number $c$ that was loaded in rI3. This cell holds one jump to the routine of the operation, which takes $1$ u. So the work before the routine is $11$ u for every code, and the time of an item is $11$ u plus the body of its routine. The table has one cell for each code, and the jump through it takes one step whatever the number of codes. $\square$

### Algorithms and programs

**Program C1.1.4.3.4 (an interpreter for the five items).** The program has the interpreted program in the words $100$ to $104$, the value $V$ in the cell $90$ and the count $C$ in the cell $91$. The interpreted counter $P$ is in rI6. The loop is at CYCLE. It loads the item at $P$, stores a copy in INST, loads the number $a$ in rI2 and the code in rI3, adds $1$ to rI6 and jumps through TABLE,3. The table has the five jumps to the five routines.

Node: none · Lean: not yet stated

The routines are short, and the whole text is this. PROG, V and C are the addresses $100$, $90$ and $91$, and the five items of the example are the words of $100$ to $104$.

```text
START ENT6 0
CYCLE LDA  PROG,6
      STA  INST
      LD2  INST(0:2)
      LD3  INST(5:5)
      INC6 1
      JMP  TABLE,3
TABLE JMP  HALT
      JMP  ADD
      JMP  MUL
      JMP  DECJ
      JMP  SETC
ADD   LDA  V
      ADD  INST(0:2)
      STA  V
      JMP  CYCLE
MUL   LDA  V
      MUL  INST(0:2)
      STX  V
      JMP  CYCLE
DECJ  LDA  C
      DECA 1
      STA  C
      JANP CYCLE
      ENT6 0,2
      JMP  CYCLE
SETC  ST2  C
      JMP  CYCLE
HALT  HLT
INST  CON  0
```

*Explanation.* The multiplication leaves the low half of the product in rX, so MUL stores rX. This is correct only while the product has at most $5$ bytes, which holds for this language when $V$ stays small. The routine DECJ stays at the next item when $C$ is not positive after the decrement, and otherwise it puts the number $a$ of rI2 in rI6.

*Example.* The program was run in a simulator of MIX with the five items above, from START. It took $223$ u, and the state at each pass of the loop is the state of the table above. The times at which the loop was entered, counting from the start, were $1, 19, 33, 59, 78, 104, 123, 149, 168, 194$ and $211$, and HALT ran at $211$ and ended at $223$.

*Proof of correctness.* The proof is by induction on the passes of the loop. The claim is that at the entrance to CYCLE, rI6 $= P$, and the cells $90$ and $91$ hold $V$ and $C$ of the interpreted machine. At the start, ENT6 $0$ gives $P = 0$, and the cells are zero. In a pass, the code of the item is $c$ and the number is $a$. The jump through TABLE,3 goes to the $c$-th cell of the table, which jumps to the routine of the item, because the table lists the routines in the order of the codes. The routine ADD adds $a$ to the cell $V$, and MUL multiplies. SETC stores $a$ in $C$. DECJ subtracts $1$ and either keeps rI6, which is $P + 1$ from INC6, or sets it to $a$, according as the new $C$ is not positive or positive. This is the meaning in the table of items, so the claim holds after the pass. HALT stops the machine. $\square$

*Time.* Let the program be run with $n$ items of each kind: $n_A$ of ADD, $n_M$ of MUL, $n_S$ of SETC, $n_D$ of DECJ with a taken jump, $n_E$ of DECJ without a jump, and one HALT. The time is
$$1 + 18 n_A + 26 n_M + 14 n_S + 19 n_D + 17 n_E + 12.$$
For the program above $n_A = 1$, $n_M = 4$, $n_S = 1$, $n_D = 3$, $n_E = 1$, and the time is $1 + 18 + 104 + 14 + 57 + 17 + 12 = 223$ u, the value of the run.

*The overhead.* The same computation as plain MIX code is a loop of five instructions: LDA V, MUL =2=, STX V, DEC1 1 and J1P back. One pass of it takes $2 + 10 + 2 + 1 + 1 = 16$ u, and the whole program, with the three setup lines ENTA 1, STA V and ENT1 4 and the HLT, takes $4 + 4 \cdot 16 + 1 = 69$ u in the same simulator. The interpreter spends $26 + 19 = 45$ u for the same pass, which is $2.8$ times as much, and $223$ u for the whole run. The table of costs shows where the extra time goes: $11$ u for each item for the dispatch. This is the price of the compact form. When the operations of the language do more work, as the multiplication does, the share of the overhead is smaller.

### The exercises

The section has no exercises of its own. Exercises 1.4.3.1 and 1.4.3.2 carry the practice of interpretive routines.

### Lean

The Lean code of tamnd/taocp-lean at main has the model of MIX in `TAOCP/MIX/` and the program logic in `TAOCP/MIX/Logic/`. It has no file for Section 1.4.3. A simulator in the sense of the definition is a function on the state of a machine, and the faithfulness theorem is a statement about the iterate of such a function. The Lean model has a step function for MIX itself, but no interpreter for a second language. The Node lines of this section therefore name no declaration.

### Notes and history

The section gives two modern uses of an interpreter. One is a compact code for a large set of similar cases, such as the many ways to add two kinds of operands in a compiler. The other is a language in which one pass of a program tells the next pass what to do. An example of the second kind that the section cites is the paper of Knuth on flowcharts drawn by a computer, *Communications of the ACM* 6 (1963), pages 555 to 563. Another is the chain of programs that typesets a book with TeX: TeX writes the DVI language, designed by D. R. Fuchs in 1979, and each later program of the chain reads one interpretive language and writes the next.

A compiler for ALGOL 60 that translates into an interpretive language, and the interpreter for that language, are described by Randell and Russell in *ALGOL 60 Implementation* (1964). Section 1.4.3.1 of the book gives the simulator of MIX, and Section 1.4.3.2 the trace routine.
