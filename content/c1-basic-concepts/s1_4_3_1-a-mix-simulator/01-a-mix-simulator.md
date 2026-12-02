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

A simulator of a computer holds the state of that computer in its own data and changes the state by the rules of the computer. Program 1.4.3.1M is a simulator of MIX written in MIX, and its input is a MIX program sitting in memory. It keeps the registers in a row of cells, and it keeps the sign of each register apart from the magnitude, so that it does not depend on a host with a negative zero. It counts the time of the simulated machine in a clock cell. A central control, entered after each instruction, unpacks the instruction and jumps through a table of $64$ words to the routine of its operation; the table also supplies the time of the operation. Three subroutines serve the routines: one reads a memory cell after checking the address, one checks a field specification, and one extracts the field of a memory cell that an operation needs.

The previous chapter treated interpreters in general and gave one in full. This chapter does the same for a simulator. It describes the design of Program 1.4.3.1M, and then builds a smaller simulator on the same plan, so that every claim is attached to code that can be run. The smaller program has no sign split and no clock, and it keeps one index register, but it has the central control, the table of routines and the groups of jumps. The chapter shows its control, its table and its routines, runs it on a real input, proves its parts and counts the time of each simulated instruction.

### The ideas

The first decision is where the simulated machine lives. Its registers, its comparison indicator and its memory are cells of the simulator; the simulated memory is a block of cells, so a simulated address is an offset into that block, and the simulated program counter is a register of the simulator.

Every simulated instruction needs the same preparatory work, so the work is done once, in a central control. It fetches the word at the simulated counter, splits it into address, index, field and operation code, adds the content of the index register to the address, and advances the counter. Then it jumps through a table with one cell for each operation code, and every routine ends with a jump back to the control. A code that the simulator does not know leads to an error stop, and the time of the control is the same for all operations.

Some codes cover several operations: the groups of jumps and of register loads are told apart by the field of the instruction. Rather than repeat the same tests in each group, these routines use a second table indexed by the field. The six tests of a register against zero then live in one place, and the comparison indicator is stored as a number so that its jumps use the same tests.

A simulator may know more than the machine it imitates. It can count the time that the real machine would take, and it can stop with a message when the simulated program uses a cell that does not exist. The reduced simulator of this chapter does neither: it uses the word format of the host, and it leaves out overflow and the checks of addresses. What it cannot hide is the price of simulation. Each simulated instruction costs many host instructions, and the ratio of the two times is large, as the exact count at the end of the chapter shows.

### Definitions, results and proofs

The control computes an effective address for every instruction, and everything else depends on it, so it comes first. The reduced simulator supports the index registers $0$ and $1$.

**Theorem C1.1.4.3.1.1 (the effective address, TAOCP Section 1.4.3.1).** Let the simulated instruction have the address field $a$ (with its sign), the index field $i$ and the register $\mathrm{I}_i$ with the content $r_i$, and let $r_0 = 0$. The control of the simulator below computes in rI1 the number $M = a + r_i$, for $i = 0$ and $i = 1$.

Node: 1.4.3.1-thm-address · Lean: not yet stated

The simulated register $\mathrm{I}_1$ is a cell that holds a word. A table of cells IREGS, with the cell for $i = 0$ holding zero, lets the control take the content of the index register with one load, whatever the value of $i$, and without a special case for $i = 0$. The cell for $i = 1$ is the word I1REG, which follows IREGS.

To see the mechanism, let the simulated instruction be ADD $50,1$ and let $r_1 = 4$. The control loads $a = 50$ in rI1 and $i = 1$ in rI2. The index is not zero, so it loads $r_1 = 4$ in rI3 from the cell IREGS plus $1$, and INC1 0,3 gives rI1 $= 54$. The simulator then reads the simulated cell $54$, which is the host cell $1054$.

The proof is a check of the two cases of $i$ against the lines of the control.

*Proof.* LD1 INST(0:2) puts the signed address $a$ in rI1, and LD2 INST(3:3) puts $i$ in rI2. If $i = 0$, J2Z skips the next two lines, and rI1 $= a = a + r_0$. If $i = 1$, LD3 IREGS,2 loads the cell IREGS plus $1$, which is the cell of $\mathrm{I}_1$, in rI3. The word of this cell has an address part of two bytes, since every store to it is made with ST3 from a register of two bytes, and the load LD3 takes these two bytes and the sign. Then INC1 0,3 adds rI3 to rI1. So rI1 $= a + r_1$. $\square$

The jumps are the other part of the control that needs care, because there are many of them and they have the same form.

**Theorem C1.1.4.3.1.2 (the groups of jumps, TAOCP Section 1.4.3.1).** In the reduced simulator, the instruction with the code $40$ and the field $f \in \{0, \ldots, 5\}$ sets the simulated counter to $M$ when the simulated register A is negative, zero, positive, not negative, not zero and not positive, in this order of $f$, and leaves the counter at the next instruction otherwise. The code $41$ does the same for the register I1. The code $39$ with $f = 0$ or $1$ always jumps, with $f = 2$ it never jumps and with $f = 3$ it always jumps, since the simulator has no overflow. With $f = 4, \ldots, 9$ it jumps when the comparison indicator is less, equal, greater, not less, not equal and not greater, in this order.

Node: 1.4.3.1-thm-jumps · Lean: not yet stated

The six tests of the codes $40$ and $41$ and the last six of the code $39$ have the same form: a test of a signed number against zero. The simulator therefore reuses one table and one set of six stubs for all of them, and it holds the comparison indicator as a number, $-1$, $0$ or $1$, so that its test is a test of that number. A stub has two words, the conditional jump to TAKE and a jump to CYCLE for the case in which the condition fails. The second word is needed because a conditional jump that fails goes on to the next word, which would be the next stub.

Take the code $41$ with $f = 3$ (the test J1NN) and $r_1 = -1$ after DEC1. The routine loads I1REG in rA and jumps to the cell of the table with the number $3$. That cell jumps to the stub JNN, whose first word is JANN TAKE. Since rA $= -1$ is negative, JANN does not jump, and the second word of the stub goes back to CYCLE; the simulated counter is unchanged. For $r_1 = 0$ the test is true, ENT6 0,1 puts the address in rI6, and the loop of the simulated program goes on.

The proof has one idea: the order of the six stubs is the order of the six tests, so the field is an index into the list of the statement.

*Proof.* The code $41$ loads the content of the simulated register I1 in rA and jumps through JRTAB with rI2 $= f$. The table has the six jumps to the six stubs in the order of the tests of the host: JAN, JAZ, JAP, JANN, JANZ and JANP. So the stub that is reached for $f$ is the test with the number $f$ in the list of the statement, and it jumps to TAKE if and only if the test is true. TAKE sets rI6 $= M$. If the test is false, the second word of the stub goes to CYCLE, and rI6 was increased by one in the control. The code $40$ is the same with AREG in the place of I1REG. For the code $39$ the routine jumps through J39TAB. The first four cells of this table are the unconditional jump, the unconditional jump, a jump to CYCLE and the unconditional jump, which is the case for $f = 0, 1, 2, 3$. For $f = 4, \ldots, 9$ the cells go to CMPJ. There rI2 is decreased by $4$, the number of the comparison indicator, held in the cell CIND, is loaded in rA, and the jump through JRTAB gives the six tests in the order of the statement: negative is less, zero is equal, positive is greater, and so on. $\square$

### Algorithms and programs

With the two results in hand, the simulator itself can be described. First comes the design of Program 1.4.3.1M, and then the reduced version that the rest of the chapter runs.

**Program C1.1.4.3.1.3 (a simulator of MIX in MIX, TAOCP Program M).** Program 1.4.3.1M keeps the simulated registers in consecutive cells in the order of the operation codes of the load and store instructions, with the cells for the register J and for the zero register at the places that the codes of STJ and STZ suggest. A second row of cells holds the signs. The simulated memory has the locations $0$ to $3499$, and a clock cell counts the simulated time. The central control puts the address with indexing in rI5, the operation code in rI4, the field in rI3 and the next location in rI6. A table of $64$ words has, for each code, the jump to its routine and the time of the instruction. Three subroutines, for memory access, for the check of a field and for the fetch of the field of a memory cell, serve most routines. The reduced simulator below keeps this plan and drops the parts that do not carry the idea.

Node: Program 1.4.3.1M · Lean: not yet stated

The reduced simulator handles thirteen operation codes of the host language: ADD, SUB, LDA, LD1, STA, ST1, CMPA, the jumps of the code $39$ (JMP, JSJ, JOV, JNOV, JL, JE, JG, JGE, JNE and JLE), the register jumps of the codes $40$ and $41$ for A and I1, the loads and the increments of A and I1 in the codes $48$ and $49$ (INCA, DECA, ENTA, ENNA, INC1, DEC1, ENT1 and ENN1), and HLT. It has the registers rA and rI1 of the simulated machine in the cells AREG and I1REG, the comparison indicator in CIND, and the simulated memory at the host addresses $1000$ and above. In the host, rI6 is the simulated counter, and rI1, rI2 and rI3 hold the address, the field and the code of the instruction in hand. The control is at CYCLE.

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

The table OPTAB has $64$ words, one for each operation code $0$ to $63$, each a jump. The words for the codes $1, 2, 5, 8, 9, 24, 25, 39, 40, 41, 48, 49$ and $56$ go to the routines ADD, SUB, HALT, LDA, LD1, STA, ST1, JMPG, JA, J1, EA, E1 and CMPA, and all the other words go to BAD, which is a HLT. The routine for ADD shows how short a routine can be.

```text
ADD   LDA  AREG
      ADD  SM,1        the simulated memory cell M
      STA  AREG
      JMP  CYCLE
```

The comparison is the longest of the simple routines. It does the real comparison of AREG with the simulated cell, and it turns the indicator of the host into a stored number, which the jumps read later.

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

To exercise the simulator, the simulated program adds five numbers and tests the sum. It has fourteen words at the simulated locations $0$ to $13$, the five data words $3, 1, 4, 1, 5$ at $50$ to $54$, and the limit $10$ at $62$. It forms the sum in the cell $60$ and compares it with the limit: if the sum is greater, it jumps to the HLT, and otherwise it would store $99$ in the cell $63$. The program is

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

The simulated program runs the locations $0$ to $2$ once, the locations $3$ to $7$ five times, and the locations $8$, $9$, $10$ and $13$ once, which is $3 + 25 + 4 = 32$ simulated instructions. Run directly in the host, it takes $50$ u: $1 + 2 + 1$ for the setup, $5 \cdot 8$ for the five passes of the loop, and $2 + 2 + 1 + 1$ for the end. Run in the simulator, it takes $738$ u. At the end the cell $60$ of the simulated memory holds $14$, which exceeds the limit, so the jump is taken and the cell $63$ holds $0$; the whole simulated memory equals that of the direct run, cell by cell. The table shows the first ten passes and the last four. Time is the host time that the pass of CYCLE took, and Clock is the host clock at the end of the pass.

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

Correctness is the statement that the simulator tracks the simulated machine pass by pass, and it is proved by cases on the operation code.

*Proof of correctness.* After $k$ passes of CYCLE, the cells AREG, I1REG, CIND and the block at $1000$ hold the state of the simulated machine after $k$ instructions, and rI6 holds the simulated counter. For $k = 0$ the cells hold the starting state, which is the program and the data, and ENT6 $0$ at START sets the counter to zero. In a pass, the control reads the instruction at the counter, forms $M$ by the theorem of the effective address, and jumps to the routine of the code. The routines are the proof by cases. ADD and SUB take the words of AREG and of the cell $M$ and put the sum or the difference back in AREG, and since the host uses the same sign and magnitude as the simulated machine, the result is the simulated result when there is no overflow. LDA and STA copy the whole word. LD1 loads two bytes and the sign of the cell and stores them in I1REG, which is the content that a load of an index register gives. ST1 stores the word of I1REG in the cell. The routines of the code $48$ and $49$ add or load the number $M$ in AREG or in the word of I1REG, with the fields of the instruction as the choice. CMPA stores $-1$, $0$ or $1$ in CIND, according as AREG is less than, equal to or greater than the cell. The jumps follow the theorem of the groups of jumps. HLT stops. Each routine ends with a jump to CYCLE, and a jump sets rI6 to $M$ in place of the next location. So the claim holds for $k + 1$, and the simulation is faithful for the thirteen operations and for programs in which no sum overflows, no simulated address leaves the block, and no instruction uses a field other than $(0{:}5)$. $\square$

The proof says that the simulation is right; what remains is the cost, in host time, of each simulated instruction.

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

The number $16$ is the cost of the control. The lines of CYCLE before the jump through the table take $2 + 2 + 2 + 2 + 1 + 2 + 2 + 1 = 14$ u, the jump through the table takes $1$ u and the jump in the table takes $1$ u. The $3$ u for an index come from LD3 and INC1, which do not run when J2Z jumps. The values of $h$ are the sums of the times of the lines of the routine; for ADD they are $2 + 2 + 2 + 1$.

For the run above, the simulated ADD $50,1$ at the location $4$ is indexed, so it takes $16 + 3 + 7 = 26$ u, as in the table. The simulated DEC1 $1$ takes $16 + 9 = 25$ u. A taken J1NN takes $16 + 7 = 23$ u, and the last one, which is not taken, takes $16 + 6 = 22$ u.

The proof adds up the lines on the path through each routine, from the table cell to the jump back to CYCLE. The control contributes the same $16$ u to every instruction, with $3$ u more when the index field is not zero, so only $h$ needs to be derived.

*Proof.* Time is counted in u, and the number in parentheses is the time of a line. ADD and SUB run LDA ($2$), ADD or SUB ($2$), STA ($2$) and JMP ($1$), which is $7$. LDA, LD1, STA and ST1 run a load or a store of $2$ u, a second of $2$ u and the jump of $1$ u, which is $5$. CMPA runs LDA ($2$) and CMPA ($2$). For the result greater it then runs JL ($1$), JE ($1$), ENT3 ($1$), JMP CS ($1$), ST3 ($2$) and JMP CYCLE ($1$), which gives $11$. For less it runs JL ($1$), ENT3 ($1$), JMP CS ($1$), ST3 ($2$) and JMP CYCLE ($1$), and for equal it runs JL ($1$), JE ($1$), ENT3 ($1$), ST3 ($2$) and JMP CYCLE ($1$), so both give $10$. The codes $48$ and $49$ start with the jump through the table of the group ($1$) and the cell ($1$). INCA and DECA continue with LDA ($2$), INCA or DECA ($1$), JMP SAVEA ($1$), STA ($2$) and JMP CYCLE ($1$), which is $9$. ENTA has ENTA ($1$), JMP SAVEA, STA and JMP CYCLE, which is $7$, and ENNA has no jump to SAVEA, which is $6$. INC1 and DEC1 have LD3 ($2$), INC3 or DEC3 ($1$), JMP SAVE1 ($1$), ST3 ($2$) and JMP CYCLE ($1$), which is $9$. ENT1 is $7$ and ENN1 is $6$ in the same way. For the code $39$, JMP J39TAB,2 and the table cell take $2$ u. For $f = 0, 1, 3$ the cell goes to TAKE, where ENT6 and JMP CYCLE take $2$ u, so $h = 4$. For $f = 2$ the cell is JMP CYCLE, so $h = 2$. For $f = 4, \ldots, 9$ the cell goes to CMPJ, where LDA ($2$), DEC2 ($1$) and JMP JRTAB,2 ($1$) run, then the cell of JRTAB ($1$) and the first word of the stub ($1$). A taken test continues with TAKE ($2$ u), which gives $2 + 4 + 2 + 2 = 10$. A test that fails continues with the jump to CYCLE ($1$ u), which gives $9$. For the codes $40$ and $41$ the routine has LDA ($2$), JMP JRTAB,2 ($1$), the cell ($1$) and the first word of the stub ($1$), which is $5$ u, and then TAKE ($2$) or the jump to CYCLE ($1$), so $7$ or $6$. HLT takes $1$ u. $\square$

Adding the table to the run gives the total of $738$ u that the table of passes ends with. The run has $32$ simulated instructions, and $5$ of them, the ADD instructions, have an index, so the time is $1 + 32 \cdot 16 + 5 \cdot 3$ plus the sum of the values of $h$, where the first $1$ u is ENT6 at START. The setup has ENTA $7$, STA $5$ and ENT1 $7$, which is $19$. Five passes of the loop have LDA $5$, ADD $7$, STA $5$ and DEC1 $9$ each, which is $130$. The tests J1NN are four taken ones of $7$ and one of $6$, which is $34$. The end has LDA $5$, CMPA with the result greater $11$, JG taken $10$ and HLT $1$, which is $27$. The sum of $h$ is $210$, and the total is $1 + 512 + 15 + 210 = 738$ u. The direct run takes $50$ u, so the simulation is $14.8$ times slower on this program. The ratio depends on the mix of instructions. A program made only of LDA would be slowed by $21/2 = 10.5$, since a simulated LDA costs $21$ u against $2$ u direct, and one made only of ENTA by $23/1 = 23$; the program above lies between the two.

### The exercises

The exercises ask the reader to extend the simulator in the directions that the reduced version leaves open, and to count what that costs. Exercises 2 and 3 add the two operations that Program 1.4.3.1M omits, the shifts and the block move. Each is one more routine behind one more word of the table, and the pattern above shows its form: decode with the control, change the state, jump to CYCLE. Exercise 5 asks for the time of simulating LDA and ENTA against the time on the machine, which is the comparison made at the end of the chapter for the reduced simulator. Exercise 8 is a true or false question about the range of the simulated counter, and its proof needs the invariant of the correctness proof: the counter changes only by INC6 and by the jump routines. Exercises 6 and 7 add the input and output operators and need the model of the devices that Section 1.4.4 develops, so they belong after that section. Exercises 1 and 4, rated 14, are the shortest.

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

### Lean

The Lean files contain a model of MIX as a function that maps one machine state to the next, and a program logic for MIX programs. That makes the model the same kind of object as the simulator of this section, which is also a function on the state of a machine. A refinement theorem would say that the MIX program of the simulator, run on an encoded state, computes the model's step function. The program logic proves facts about single programs and does not go as far, so the results of this section stand on the proofs above and on the runs, and the Node lines name no Lean declaration.

### Notes and history

Running the programs of one machine on another by simulation is an old technique, and it was a common reason to write a simulator when a computer was replaced. Section 1.4.3.1 argues that rewriting the programs is usually the better course. It presents the simulator of MIX for two other reasons: it is a clear example of an interpretive routine, and it serves readers who study the book and have no MIX machine.

A simulator of a computer should not be confused with a simulator of a discrete system, which keeps a list of events in time; that second kind is the subject of Section 2.2.5.
