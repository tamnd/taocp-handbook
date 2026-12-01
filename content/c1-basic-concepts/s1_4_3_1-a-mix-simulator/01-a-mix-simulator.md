---
title: A MIX simulator
follows: "1.4.3.1"
nodes: [Program 1.4.3.1M, 1.4.3.1-anal-progM, 1.4.3.1-thm-address, 1.4.3.1-thm-jumps]
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2, C1.1.4.1, C1.1.4.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## A MIX simulator

### Overview

A simulator of a computer is a program that holds the state of that computer in its own data and changes the state by the rules of the computer. The book's simulator of MIX is written in MIX, and its input is a MIX program in memory. It keeps the registers in a row of cells, it keeps the sign of each register apart from the magnitude, so that it does not depend on a machine that has no negative zero, and it counts the time of the simulated machine in a clock cell. A central control, entered after each instruction, unpacks the instruction and jumps through a table of $64$ words to the routine of its operation. The table also gives the time of the operation. Three subroutines serve the routines: one reads a memory cell after it checks the address, one checks a field specification, and one gets the field of a memory cell that the operation needs.

This chapter reads the section in the way that the previous chapter reads Section 1.4.3. It states the plan of the book's program, and it adds a smaller simulator of the same plan, of which this chapter shows the control, the table and two routines. The smaller program has no sign split and no clock, and it keeps one index register, but it has the central control, the table of routines and the groups of jumps. It runs on a real input, and the chapter shows its trace, proves its parts and counts its time for each simulated instruction.

### The ideas

**The simulated state is data.** The registers, the comparison indicator and the memory of the simulated machine are cells of the simulator. The simulated memory is a block of cells, and the simulated address is an offset in this block. The simulated program counter is a register of the simulator.

**The central control does the work that all instructions share.** It fetches the word at the simulated counter, splits it into the address, the index, the field and the operation code, adds the content of the index register to the address, and advances the counter. Then it jumps through a table. Every routine ends with a jump back to the control.

**The table of routines has one cell for each operation code.** A code that the simulator does not know leads to an error stop. The table makes the time of the control the same for every operation.

**Operations that share a code share a routine.** For the codes of the groups of jumps and of the register loads, the field of the instruction chooses the operation. These groups use a second table, indexed by the field.

**The simulator may be more exact than the machine.** A simulator can count the time that the real machine would take, and it can stop with a message when the simulated program uses a cell that does not exist. The reduced simulator of this chapter does neither. It uses the same word format as the host and it leaves overflow and the checks of addresses out.

**The simulation is slow.** Each simulated instruction costs many host instructions, and the ratio of the two times is large.

### Definitions, results and proofs

**Theorem C1.1.4.3.1.1 (the effective address, TAOCP Section 1.4.3.1).** Let the simulated instruction have the address field $a$ (with its sign), the index field $i$ and the register $\mathrm{I}_i$ with the content $r_i$, and let $r_0 = 0$. The control of the simulator below computes in rI1 the number $M = a + r_i$, for $i = 0$ and $i = 1$.

Node: 1.4.3.1-thm-address · Lean: not yet stated

*Explanation.* The simulated index register $\mathrm{I}_1$ is a cell that holds a word. A table of cells IREGS, with the cell for $i = 0$ holding zero, lets the control take the content with one load, whatever the value of $i$. The cell for $i = 1$ is the word I1REG, which follows IREGS.

*Example.* Let the simulated instruction be ADD $50,1$ and let $r_1 = 4$. The control loads $a = 50$ in rI1 and $i = 1$ in rI2. The index is not zero, so it loads $r_1 = 4$ in rI3 from the cell IREGS plus $1$, and INC1 0,3 gives rI1 $= 54$. The simulator then reads the simulated cell $54$, which is the host cell $1054$.

*Proof.* LD1 INST(0:2) puts the signed address $a$ in rI1, and LD2 INST(3:3) puts $i$ in rI2. If $i = 0$, J2Z skips the next two lines, and rI1 $= a = a + r_0$. If $i = 1$, LD3 IREGS,2 loads the cell IREGS plus $1$, which is the cell of $\mathrm{I}_1$, in rI3. The word of this cell has an address part of two bytes, since every store to it is made with ST3 from a register of two bytes, and the load LD3 takes these two bytes and the sign. Then INC1 0,3 adds rI3 to rI1. So rI1 $= a + r_1$. $\square$

**Theorem C1.1.4.3.1.2 (the groups of jumps, TAOCP Section 1.4.3.1).** In the reduced simulator, the instruction with the code $40$ and the field $f \in \{0, \ldots, 5\}$ sets the simulated counter to $M$ when the simulated register A is negative, zero, positive, not negative, not zero and not positive, in this order of $f$, and leaves the counter at the next instruction otherwise. The code $41$ does the same for the register I1. The code $39$ with $f = 0$ or $1$ always jumps, with $f = 2$ it never jumps and with $f = 3$ it always jumps, since the simulator has no overflow. With $f = 4, \ldots, 9$ it jumps when the comparison indicator is less, equal, greater, not less, not equal and not greater, in this order.

Node: 1.4.3.1-thm-jumps · Lean: not yet stated

*Explanation.* The six tests of the codes $40$ and $41$ and the last six of the code $39$ have the same form: a test of a signed number against zero. The simulator reuses one table and one set of six stubs for all of them. The comparison indicator is held as a number, $-1$, $0$ or $1$, so that the test is a test of this number. A stub has two words: the conditional jump to TAKE, and a jump to CYCLE for the case in which the condition fails. The second word is needed, because a conditional jump that fails goes on to the next word, which would be the next stub.

*Example.* Take the code $41$ with $f = 3$ (the test J1NN) and $r_1 = -1$ after DEC1. The routine loads I1REG in rA, and jumps to the cell of the table with the number $3$. That cell jumps to the stub JNN, whose first word is JANN TAKE. Since rA $= -1$ is negative, JANN does not jump, and the second word of the stub goes back to CYCLE. The simulated counter is not changed. For $r_1 = 0$ the test is true, ENT6 0,1 puts the address in rI6, and the loop of the simulated program goes on.

*Proof.* The code $41$ loads the content of the simulated register I1 in rA and jumps through JRTAB with rI2 $= f$. The table has the six jumps to the six stubs in the order of the tests of the host: JAN, JAZ, JAP, JANN, JANZ and JANP. So the stub that is reached for $f$ is the test with the number $f$ in the list of the statement, and it jumps to TAKE if and only if the test is true. TAKE sets rI6 $= M$. If the test is false, the second word of the stub goes to CYCLE, and rI6 was increased by one in the control. The code $40$ is the same with AREG in the place of I1REG. For the code $39$ the routine jumps through J39TAB. The first four cells of this table are the unconditional jump, the unconditional jump, a jump to CYCLE and the unconditional jump, which is the case for $f = 0, 1, 2, 3$. For $f = 4, \ldots, 9$ the cells go to CMPJ. There rI2 is decreased by $4$, the number of the comparison indicator, held in the cell CIND, is loaded in rA, and the jump through JRTAB gives the six tests in the order of the statement: negative is less, zero is equal, positive is greater, and so on. $\square$

### Algorithms and programs

**Program C1.1.4.3.1.3 (a simulator of MIX in MIX, TAOCP Program M).** The book's simulator is a program of the following design. The simulated registers are in consecutive cells in the order of the operation codes of the load and store instructions, and the cell for the register J and the cell for the zero register stand at the places that the codes of STJ and STZ suggest. A second row of cells holds the signs. The simulated memory has the locations $0$ to $3499$ of the program, and a clock cell counts the simulated time. The central control puts the address with indexing in rI5, the operation code in rI4, the field in rI3 and the next location in rI6. A table of $64$ words has, for each code, the jump to its routine and the time of the instruction. Three subroutines, for memory access, for the check of a field and for the fetch of the field of a memory cell, serve most routines. This chapter writes a reduced simulator of the same plan, whose parts are described next.

Node: Program 1.4.3.1M · Lean: not yet stated

*The reduced simulator.* It simulates these thirteen operation codes of the host language: ADD, SUB, LDA, LD1, STA, ST1, CMPA, the jumps of the code $39$ (JMP, JSJ, JOV, JNOV, JL, JE, JG, JGE, JNE and JLE), the register jumps of the codes $40$ and $41$ for A and I1, the loads and the increments of A and I1 in the codes $48$ and $49$ (INCA, DECA, ENTA, ENNA, INC1, DEC1, ENT1 and ENN1), and HLT. It has the registers rA and rI1 of the simulated machine in the cells AREG and I1REG, the comparison indicator in CIND, and the simulated memory at the host addresses $1000$ and above. The registers of the host are rI6 for the simulated counter, and rI1, rI2 and rI3 for the address, the field and the code of the instruction in hand. The control is at CYCLE.

```text
CYCLE LDA  SM,6        the instruction at the simulated counter
      STA  INST
      LD1  INST(0:2)   the address field
      LD2  INST(3:3)   the index field
      J2Z  1F
      LD3  IREGS,2     the content of the index register
      INC1 0,3         M = a + r
1H    LD2  INST(4:4)   the field
      LD3  INST(5:5)   the code
      INC6 1
      JMP  OPTAB,3     jump through the table
```

The table OPTAB has $64$ words, one for each operation code $0$ to $63$, each a jump. The words for the codes $1, 2, 5, 8, 9, 24, 25, 39, 40, 41, 48, 49$ and $56$ go to the routines ADD, SUB, HALT, LDA, LD1, STA, ST1, JMPG, JA, J1, EA, E1 and CMPA. All the other words go to BAD, which is a HLT. The routine for ADD, as an example of a short one, is these four lines.

```text
ADD   LDA  AREG
      ADD  SM,1        the simulated memory cell M
      STA  AREG
      JMP  CYCLE
```

The comparison is the longest of the simple routines. It does the real comparison of AREG with the simulated cell, and it converts the host's indicator to a stored number, which is read later by the jumps.

```text
CMPA  LDA  AREG
      CMPA SM,1
      JL   CL
      JE   CE
      ENT3 1           greater
      JMP  CS
CL    ENT3 -1          less
      JMP  CS
CE    ENT3 0           equal
CS    ST3  CIND
      JMP  CYCLE
```

*The simulated program.* The test program has fourteen words at the simulated locations $0$ to $13$, the five data words $3, 1, 4, 1, 5$ at $50$ to $54$, and the limit $10$ at $62$. It adds the five data words in the cell $60$, and it then compares the sum with the limit: if the sum is greater, it jumps to the HLT, and otherwise it would store $99$ in the cell $63$. The program is

| Loc | Instruction | Meaning |
|---|---|---|
| 0 | ENTA 0 | rA $\leftarrow 0$ |
| 1 | STA 60 | $\mathrm{M}[60] \leftarrow 0$ |
| 2 | ENT1 4 | rI1 $\leftarrow 4$ |
| 3 | LDA 60 | rA $\leftarrow \mathrm{M}[60]$ |
| 4 | ADD 50,1 | rA $\leftarrow$ rA $+ \mathrm{M}[50 + \mathrm{rI1}]$ |
| 5 | STA 60 | $\mathrm{M}[60] \leftarrow$ rA |
| 6 | DEC1 1 | rI1 $\leftarrow$ rI1 $- 1$ |
| 7 | J1NN 3 | go to $3$ if rI1 $\ge 0$ |
| 8 | LDA 60 | rA $\leftarrow \mathrm{M}[60]$ |
| 9 | CMPA 62 | compare rA with $\mathrm{M}[62]$ |
| 10 | JG 13 | go to $13$ if greater |
| 11 | ENTA 99 | rA $\leftarrow 99$ |
| 12 | STA 63 | $\mathrm{M}[63] \leftarrow 99$ |
| 13 | HLT | stop |

*A run.* The simulated program runs the locations $0$ to $2$ once, the locations $3$ to $7$ five times, and the locations $8$, $9$, $10$ and $13$ once, which is $3 + 25 + 4 = 32$ simulated instructions. The program run directly in the host takes $50$ u. The run in the simulator takes $738$ u. At the end the cell $60$ of the simulated memory holds $14$ and the cell $63$ holds $0$, and the whole simulated memory is equal to that of the direct run, cell by cell. The table has the first ten passes and the last four. The column Time is the host time that the pass of CYCLE took, and the last column is the host clock at the end of the pass.

| Pass | Simulated instruction | Time | rA after | rI1 after | Clock |
|---|---|---|---|---|---|
| 1 | ENTA 0 | 23 | 0 | 0 | 24 |
| 2 | STA 60 | 21 | 0 | 0 | 45 |
| 3 | ENT1 4 | 23 | 0 | 4 | 68 |
| 4 | LDA 60 | 21 | 0 | 4 | 89 |
| 5 | ADD 50,1 | 26 | 5 | 4 | 115 |
| 6 | STA 60 | 21 | 5 | 4 | 136 |
| 7 | DEC1 1 | 25 | 5 | 3 | 161 |
| 8 | J1NN 3 | 23 | 5 | 3 | 184 |
| 9 | LDA 60 | 21 | 5 | 3 | 205 |
| 10 | ADD 50,1 | 26 | 6 | 3 | 231 |
| 29 | LDA 60 | 21 | 14 | $-1$ | 668 |
| 30 | CMPA 62 | 27 | 14 | $-1$ | 695 |
| 31 | JG 13 | 26 | 14 | $-1$ | 721 |
| 32 | HLT | 17 | 14 | $-1$ | 738 |

*Correctness.* The claim is that after $k$ passes of CYCLE, the cells AREG, I1REG, CIND and the block at $1000$ hold the state of the simulated machine after $k$ instructions, and rI6 holds the simulated counter. For $k = 0$ the cells hold the starting state, which is the program and the data, and ENT6 $0$ at START sets the counter to zero. In a pass, the control reads the instruction at the counter, forms $M$ by the theorem of the effective address, and jumps to the routine of the code. The routines are the proof by cases. ADD and SUB take the words of AREG and of the cell $M$ and put the sum or the difference back in AREG, and since the host uses the same sign and magnitude as the simulated machine, the result is the simulated result when there is no overflow. LDA and STA copy the whole word. LD1 loads two bytes and the sign of the cell and stores them in I1REG, which is the content that a load of an index register gives. ST1 stores the word of I1REG in the cell. The routines of the code $48$ and $49$ add or load the number $M$ in AREG or in the word of I1REG, with the fields of the instruction as the choice. CMPA stores $-1$, $0$ or $1$ in CIND, according as AREG is less than, equal to or greater than the cell. The jumps follow the theorem of the groups of jumps. HLT stops. Each routine ends with a jump to CYCLE, and a jump sets rI6 to $M$ in place of the next location. So the claim holds for $k + 1$, and the simulation is faithful for the thirteen operations and for programs in which no sum overflows, no simulated address leaves the block, and no instruction uses a field other than $(0{:}5)$. $\square$

**Analysis C1.1.4.3.1.4 (the time of a simulated instruction, TAOCP Section 1.4.3.1).** The time in the host for a simulated instruction is $16 + 3[i \neq 0] + h$ u, where $h$ is the time of the routine, and the values of $h$ are in the table.

Node: 1.4.3.1-anal-progM · Lean: not yet stated

| Simulated instruction | $h$ in u |
|---|---|
| ADD, SUB | 7 |
| LDA, LD1, STA, ST1 | 5 |
| CMPA, the result less or equal | 10 |
| CMPA, the result greater | 11 |
| INCA, DECA, INC1, DEC1 | 9 |
| ENTA, ENT1 | 7 |
| ENNA, ENN1 | 6 |
| JMP, JSJ, JNOV (code 39, $f = 0, 1, 3$) | 4 |
| JOV | 2 |
| JL, JE, JG, JGE, JNE, JLE, taken | 10 |
| JL, JE, JG, JGE, JNE, JLE, not taken | 9 |
| JAN to JANP, J1N to J1NP, taken | 7 |
| JAN to JANP, J1N to J1NP, not taken | 6 |
| HLT | 1 |

*Explanation.* The number $16$ is the cost of the control. The lines of CYCLE before the jump through the table take $2 + 2 + 2 + 2 + 1 + 2 + 2 + 1 = 14$ u, the jump through the table takes $1$ u and the jump in the table takes $1$ u. The $3$ u for an index come from LD3 and INC1, which do not run when J2Z jumps. The values of $h$ are the sums of the times of the lines of the routine. For ADD they are $2 + 2 + 2 + 1$.

*Example.* The simulated ADD $50,1$ at the location $4$ is indexed, so it takes $16 + 3 + 7 = 26$ u, as in the table of the run. The simulated DEC1 $1$ takes $16 + 9 = 25$ u. A taken J1NN takes $16 + 7 = 23$ u, and the last one, which is not taken, takes $16 + 6 = 22$ u.

*Proof.* The time of the control is the sum of the lines that always run, which is $16$ u, and $3$ u more when the index field is not zero. The routine then runs from the table cell to its jump back to CYCLE. The values of $h$ are the sums of the lines on that path. In the list, a number in parentheses is the time of the line. ADD and SUB: LDA ($2$), ADD or SUB ($2$), STA ($2$), JMP ($1$), which is $7$. LDA, LD1, STA and ST1: a load or a store of $2$ u, a second of $2$ u and the jump of $1$ u, which is $5$. CMPA: LDA ($2$), CMPA ($2$), then JL ($1$) and the three ways ENT3, JMP, ST3, JMP for greater ($1+1+2+1$, with JE ($1$) before), and for less and equal one jump fewer, which gives $11$ for greater and $10$ for the others. The code $48$ and $49$ start with the jump through the table of the group ($1$) and the cell ($1$). INCA and DECA continue with LDA ($2$), INCA or DECA ($1$), JMP SAVEA ($1$), STA ($2$) and JMP CYCLE ($1$), which is $9$. ENTA has ENTA ($1$), JMP SAVEA, STA and JMP CYCLE, which is $7$, and ENNA has no jump to SAVEA, which is $6$. INC1 and DEC1 have LD3 ($2$), INC3 or DEC3 ($1$), JMP SAVE1 ($1$), ST3 ($2$) and JMP CYCLE ($1$), which is $9$. ENT1 is $7$ and ENN1 is $6$ in the same way. For the code $39$, JMP J39TAB,2 and the table cell take $2$ u. For $f = 0, 1, 3$ the cell goes to TAKE, where ENT6 and JMP CYCLE take $2$ u, so $h = 4$. For $f = 2$ the cell is JMP CYCLE, so $h = 2$. For $f = 4, \ldots, 9$ the cell goes to CMPJ, where LDA ($2$), DEC2 ($1$) and JMP JRTAB,2 ($1$) run, then the cell of JRTAB ($1$) and the first word of the stub ($1$). A taken test continues with TAKE ($2$ u), which gives $2 + 4 + 2 + 2 = 10$. A test that fails continues with the jump to CYCLE ($1$ u), which gives $9$. For the codes $40$ and $41$ the routine has LDA ($2$), JMP JRTAB,2 ($1$), the cell ($1$) and the first word of the stub ($1$), which is $5$ u, and then TAKE ($2$) or the jump to CYCLE ($1$), so $7$ or $6$. HLT takes $1$ u. $\square$

*The total.* The run above has $32$ simulated instructions, and $5$ of them (the ADD) have an index. The time is $1 + 32 \cdot 16 + 5 \cdot 3$ plus the sum of the values of $h$, where the first $1$ u is ENT6 at START. The values are ENTA $7$, STA $5$ and ENT1 $7$, which is $19$. Then five times LDA $5$, ADD $7$, STA $5$ and DEC1 $9$, which is $130$. Then four taken J1NN of $7$ and one of $6$, which is $34$. Then LDA $5$, CMPA with the result greater $11$, JG taken $10$ and HLT $1$, which is $27$. The sum of $h$ is $210$, and the total is $1 + 512 + 15 + 210 = 738$ u. The direct run takes $50$ u, so the simulation is $14.8$ times slower on this program. For a program with only the cheapest operations, such as LDA, the ratio is $21 / 2 = 10.5$, and for ENTA it is $23$.

### The exercises

The table has the exercises of Section 1.4.3.1. The markers are those of the book: ▶ marks a recommended exercise. The kind is the class of spec 06.3 that the solution in X1 gives.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.4.3.1-1 | 14 | | informal | not yet stated | X1, 1.4.3.1-1 |
| 1.4.3.1-2 | 20 | | K6 | not yet stated | X1, 1.4.3.1-2 |
| 1.4.3.1-3 | 22 | ▶ | K6 | not yet stated | X1, 1.4.3.1-3 |
| 1.4.3.1-4 | 14 | | K6 | not yet stated | X1, 1.4.3.1-4 |
| 1.4.3.1-5 | 24 | ▶ | K3 | not yet stated | X1, 1.4.3.1-5 |
| 1.4.3.1-6 | 28 | | K6 | not yet stated | X1, 1.4.3.1-6 |
| 1.4.3.1-7 | 32 | ▶ | K6 | not yet stated | X1, 1.4.3.1-7 |
| 1.4.3.1-8 | 20 | | K2 | not yet stated | X1, 1.4.3.1-8 |

Exercises 2 and 3 ask for the two operations that the book's program leaves out, the shifts and the block move. Each is one more routine behind one more table word, and the pattern of the routines above shows the form: decode with the control, change the state, jump to CYCLE. Exercise 5 asks for the time to simulate LDA and ENTA against the machine. For the reduced simulator of this chapter the answer is $21$ u for LDA with no index, against $2$ u on the machine, and $23$ u for ENTA, against $1$ u. Exercise 8 is a true or false question about the range of the simulated counter, and its proof needs the invariant of the correctness proof above: the counter changes only by INC6 and by the jump routines. Exercises 6 and 7 add the input and output operators, and they need the model of the devices that Section 1.4.4 develops.

### Lean

The Lean code of tamnd/taocp-lean at main has the model of MIX in `TAOCP/MIX/` and the program logic in `TAOCP/MIX/Logic/`. It has no file for Section 1.4.3.1. The model of MIX in Lean is itself a function on the state of the machine, so it is the same kind of object as the simulator of this section. A theorem that a program of the simulator in MIX computes this function on the encoded state would be a refinement theorem between the Lean model and the program, and the logic of `TAOCP/MIX/Logic/Hoare.lean` does not state it yet. The Node lines of this section therefore name no declaration.

### Notes and history

The use of a simulator to run the programs of one machine on another is old, and it was a common reason to write one when a computer was replaced. The section of the book argues that it is usually better to write the programs again, and it gives the simulator of MIX for the other two reasons: it is a clear example of an interpretive routine, and it is a tool for people who study the book and have no MIX machine.

A simulator of a computer is not a simulator of a discrete system, which keeps a list of events in time. The second kind is the subject of Section 2.2.5.
