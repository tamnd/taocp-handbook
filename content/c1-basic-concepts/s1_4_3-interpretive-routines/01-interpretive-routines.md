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

A program can be a list of numbers that the machine never executes. A second program, the interpretive routine, reads the list one item at a time, decides what each item means, and does the work itself. The list is then a program in the language of the interpreter, and the machine runs only the interpreter. Section 1.4.3 explains why this indirection pays. A long program with many similar cases becomes a short table; the passes of a compiler get a compact form in which to hand work to each other; a program becomes independent of the machine that runs it; and the interpreter is a convenient place for checks that help to find errors.

One special case matters for the next two sections. When the language is the machine language of a computer, the interpreter is a simulator of that computer. Section 1.4.3 has no program of its own, because Sections 1.4.3.1 and 1.4.3.2 are its examples. To give every claim about interpreters a program that can be run, the chapter writes a small interpreter in full. It uses the MIX instructions of Sections 1.3.1 and 1.3.2 and the linkage of Section 1.4.1.

### The ideas

An interpreter is a loop with three parts: take the item that the program counter names, jump to the code that does what the item means, and return to the top. The program counter is a cell or a register of the interpreter, and the interpreted program is nothing but data. The state of the interpreted program is data as well, a few cells for its values and one for its counter.

The usual way to find the code for an item is a table. The operation code is a small number, so the interpreter jumps to the cell at the start of a table plus that number, and each cell of the table jumps to the routine for one operation. The cost of finding the code is then the same for every operation, and it does not grow when the language gets more operations. A chain of comparisons would do the same job, but the later operations would pay for every comparison before them.

What an item costs splits into two parts, a fixed overhead for fetching, splitting and dispatching, and the work of the operation proper. A language whose operations do much work per item makes the overhead small against the total, and that is the case for the multiplication in the example below. A language that fits its problem also pays in space. One item can stand for a long run of machine instructions, whereas a subroutine call for each item would take more room than the item itself; this saving is the main reason to put an interpreter inside a larger program.

A simulator is the interpreter of a machine language. Its state is the state of a real or planned computer, and its aim is to give the result that the computer would give. Because the simulator keeps the state in its own data, it can report what the real machine cannot, such as the exact number of instructions executed, and it can run on a computer of a different kind.

### Definitions, results and proofs

The word interpreter covers a wide range of programs, so the first task is to say what the loop above has to contain.

**Definition C1.1.4.3.1 (interpretive routine, TAOCP Section 1.4.3).** A language is a set of items, each with a meaning that is a change of a state. An interpretive routine for the language is a program that has a state, a program counter, and a loop. The loop takes the item at the counter, advances the counter, and applies the change of state that the item means. If the item is a jump of the language, the change includes a new value of the counter. The loop stops when the item is a stop.

Node: 1.4.3-def-interpreter · Lean: not yet stated

The line between an interpreter and an ordinary program is not sharp, and the definition does not try to draw it. An ordinary program that reads a table of numbers and does something for each of them is an interpreter for the language of the table; the word is used when the items form an instruction list in the sense of a program.

The language used in this chapter has five items. Each item is one MIX word with an operation code in byte $5$ and a number $a$ in bytes $1$ and $2$. The state is a value $V$, a count $C$ and the counter $P$ of the interpreted program, all $0$ at the start.

| Code | Name | Meaning |
|---|---|---|
| 0 | HALT | stop |
| 1 | ADD $a$ | $V \leftarrow V + a$ |
| 2 | MUL $a$ | $V \leftarrow V \cdot a$ |
| 3 | DECJ $a$ | $C \leftarrow C - 1$; if $C > 0$ then $P \leftarrow a$ |
| 4 | SETC $a$ | $C \leftarrow a$ |

Despite its size the language has a loop, because DECJ jumps back while the count is positive. The program ADD 1, SETC 4, MUL 2, DECJ 2, HALT, at the interpreted addresses $0$ to $4$, sets $V=1$ and then doubles it four times, since DECJ returns to the item at address $2$ as long as $C$ is positive after the decrement. The result is $V = 16$ and $C = 0$. The table follows the run item by item.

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

The table suggests what to prove, and the proof needs a statement about the state after each round of the loop, not only at the end. The round that matters is the pair MUL, DECJ, so the claim counts these pairs.

*Proof that the program gives $V = 16$.* After step 2, $V = 1$ and $C = 4$. Let $j$ be the number of times that the pair MUL and DECJ has run. After $j$ pairs, $V = 2^j$ and $C = 4 - j$, and the counter is at address $2$ as long as $j < 4$. For $j = 0$ this is the state after step 2. A pair doubles $V$ and decreases $C$ by $1$. The jump back is taken when the new $C$ is positive, which is when $j + 1 < 4$, so the counter is $2$ again. For $j + 1 = 4$ the counter goes to $4$, where the item is HALT. So the program stops with $V = 2^4 = 16$ and $C = 0$ after $4$ pairs. $\square$

The next definition is the special case in which the language is a machine.

**Definition C1.1.4.3.2 (simulator, TAOCP Section 1.4.3).** A simulator is an interpretive routine whose language is the machine language of a computer. Its state holds the registers, the memory and the counter of that computer, and one pass of its loop changes this state in the way that one instruction of the computer would.

Node: 1.4.3-def-simulator · Lean: not yet stated

The word has a second meaning that the section keeps apart. A simulator of a discrete system models a physical or social system by a program that keeps a list of future events; Section 2.2.5 treats such systems. Here simulator always means a simulator of a computer. In that sense the interpreter above simulates a machine with the three registers $V$, $C$ and $P$ and with no memory except the program.

One pass of the loop is a single step of the machine. Take the state $(P, V, C) = (3, 2, 4)$. The item at address $3$ is DECJ 2, so the pass computes $C = 3$, which is positive, and sets $P \leftarrow 2$. The state is now $(2, 2, 3)$, which is the row of step 4 in the table above, read as the state just after the step.

What makes a simulator worth having is that its state after $k$ passes is the state of the machine after $k$ instructions, and this follows by induction.

*Proof that the simulator is faithful.* Let $s_0$ be the starting state and let $f$ be the function that gives the state after one instruction of the machine. After $k$ passes of the loop, the state of the simulator is $f^k(s_0)$. For $k = 0$ it is $s_0$. If it holds for $k$, the next pass takes the item at the counter of $f^k(s_0)$ and applies its meaning, which is $f$ by the definition of the loop, so the claim holds for $k + 1$. $\square$

The reason to build interpreters with a table of jumps is a statement about cost, and it is the next result.

**Theorem C1.1.4.3.3 (the cost of dispatch).** Let an interpreter have a loop that fetches an item, splits it into fields, advances the counter and jumps through a table of jumps. Then the work of the loop is the same for every item, and the time of an item is the time of this loop plus the time of its operation. Because the table has one cell for each code, the loop does not get longer when the language gets more operations.

Node: none · Lean: not yet stated

The theorem is the reason for the table. With a chain of comparisons, the time of an operation would depend on its place in the chain.

For the interpreter of the next program the loop takes $11$ u: LDA, STA, LD2 and LD3 take $2$ u each, and INC6, the jump through the table and the jump in the table take $1$ u each. The operations add their own times: ADD $7$ u, MUL $15$ u, SETC $3$ u, DECJ $8$ u when the jump is taken and $6$ u when it is not, and HALT $1$ u. So ADD takes $18$ u, MUL $26$ u, SETC $14$ u, DECJ $19$ u or $17$ u, and HALT $12$ u. The two kinds of DECJ differ by $2$ u because a taken jump runs ENT6 and JMP CYCLE after JANP, while the other case goes back from JANP itself; the dispatch is the same.

The proof splits an item's time at the jump through the table, because everything before that jump is independent of the item.

*Proof.* The lines of the loop before the jump through TABLE,3 are the same for every item. In the interpreter below they are LDA, STA, LD2, LD3 and INC6, which take $2+2+2+2+1 = 9$ u. The jump through TABLE,3 takes $1$ u and reaches the cell of the table with the number $c$ that was loaded in rI3. This cell holds one jump to the routine of the operation, which takes $1$ u. So the work before the routine is $11$ u for every code, and the time of an item is $11$ u plus the body of its routine. The table has one cell for each code, and the jump through it takes one step whatever the number of codes. $\square$

### Algorithms and programs

The results above describe an interpreter in general; here is one in full, for the language of five items, so that every count can be checked on a run.

**Program C1.1.4.3.4 (an interpreter for the five items).** The program has the interpreted program in the words $100$ to $104$, the value $V$ in the cell $90$ and the count $C$ in the cell $91$. The interpreted counter $P$ is in rI6. The loop at CYCLE loads the item at $P$, stores a copy in INST, loads the number $a$ in rI2 and the code in rI3, adds $1$ to rI6 and jumps through TABLE,3. The table holds the five jumps to the five routines.

Node: none · Lean: not yet stated

The routines are short, and the whole text is this. PROG, V and C stand for the addresses $100$, $90$ and $91$, and the five items of the example are the words at $100$ to $104$.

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

Two routines need a word of explanation. A MIX multiplication leaves the low half of the product in rX, so MUL stores rX; this is right only while the product fits in $5$ bytes, which holds for this language as long as $V$ stays small. DECJ leaves the counter at the next item when $C$ is not positive after the decrement, which is what the test JANP does, and otherwise it puts the number $a$ from rI2 into rI6.

Run in a simulator of MIX from START, the program takes $223$ u, and the state at each pass of the loop is the state of the table above. The loop is entered at the times $1, 19, 33, 59, 78, 104, 123, 149, 168, 194$ and $211$, counted from the start, and HALT runs from $211$ to $223$. These times add up from the costs of the theorem: each is the previous time plus the cost of the item just run, for instance $1 + 18 = 19$ for ADD and $19 + 14 = 33$ for SETC.

The correctness proof is an induction on the passes of the loop, and its invariant says that the interpreted state is held in the cells where the program looks for it.

*Proof of correctness.* At the entrance to CYCLE, rI6 $= P$, and the cells $90$ and $91$ hold $V$ and $C$ of the interpreted machine. At the start, ENT6 $0$ gives $P = 0$, and the cells are zero. In a pass, the code of the item is $c$ and the number is $a$. The jump through TABLE,3 goes to the $c$-th cell of the table, which jumps to the routine of the item, because the table lists the routines in the order of the codes. The routine ADD adds $a$ to the cell $V$, and MUL multiplies. SETC stores $a$ in $C$. DECJ subtracts $1$ and either keeps rI6, which is $P + 1$ from INC6, or sets it to $a$, according as the new $C$ is not positive or positive. This is the meaning in the table of items, so the invariant holds after the pass. HALT stops the machine. $\square$

The time of a run follows from the costs of the theorem once the items are counted by kind.

Let a run have $n_A$ items ADD, $n_M$ items MUL, $n_S$ items SETC, $n_D$ items DECJ with a taken jump, $n_E$ items DECJ without a jump, and one HALT. The time is
$$1 + 18 n_A + 26 n_M + 14 n_S + 19 n_D + 17 n_E + 12.$$
For the program above $n_A = 1$, $n_M = 4$, $n_S = 1$, $n_D = 3$, $n_E = 1$, and the time is $1 + 18 + 104 + 14 + 57 + 17 + 12 = 223$ u, the value of the run.

How much does the interpretation cost compared with plain MIX code? The same computation as plain code is a loop of five instructions: LDA V, MUL =2=, STX V, DEC1 1 and J1P back. One pass of it takes $2 + 10 + 2 + 1 + 1 = 16$ u, and the whole program, with the three setup lines ENTA 1, STA V and ENT1 4 and the HLT, takes $4 + 4 \cdot 16 + 1 = 69$ u in the same simulator. The interpreter spends $26 + 19 = 45$ u for the same pass, which is $2.8$ times as much, and $223$ u for the whole run. The extra time is the $11$ u of dispatch for each item. This is the price of the compact form, and it shrinks in proportion when the operations of the language do more work, as the multiplication does.

### The exercises

The section has no exercises of its own. Exercises 1.4.3.1 and 1.4.3.2 carry the practice of interpretive routines, and the reader who wants more than the interpreter above should go to them.

### Lean

The Lean files contain a model of MIX as a step function on machine states, and a program logic for it. A simulator in the sense of the definition is a function on states of the same kind, and the faithfulness proof above is a statement about the iterates of such a function, so it would fit the model naturally. What the files lack is an interpreter for a second language. The results of this section therefore rest on the proofs and the runs given here, and the Node lines name no Lean declaration.

### Notes and history

Section 1.4.3 gives two modern uses of an interpreter. One is a compact code for a large set of similar cases, such as the many ways to add two kinds of operands in a compiler. The other is a language in which one pass of a program tells the next pass what to do. An example of the second kind that the section cites is Knuth's paper on flowcharts drawn by a computer, *Communications of the ACM* 6 (1963), pages 555 to 563. Another is the chain of programs that typesets a book with TeX: TeX writes the DVI language, designed by D. R. Fuchs in 1979, and each later program of the chain reads one interpretive language and writes the next.

A compiler for ALGOL 60 that translates into an interpretive language, together with the interpreter for that language, is described by Randell and Russell in *ALGOL 60 Implementation* (1964). Section 1.4.3.1 of the book gives the simulator of MIX, and Section 1.4.3.2 the trace routine.
