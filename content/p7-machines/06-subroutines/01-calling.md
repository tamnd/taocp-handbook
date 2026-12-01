---
title: Calling a subroutine
sources: [Knu97]
reads_with: []
requires: [P1, P7.2, P7.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Calling a subroutine

### Statement

**Definition P7.6.1 (subroutine, call, return).** A *subroutine* is a block of code that other parts of a program use. A *call* is a jump to the first instruction of the subroutine. A *return* is a jump from the subroutine to the instruction that follows the call. The code that makes the call and the return work is the *linkage*. The code that calls is the *caller*.

**Example P7.6.2 (one block, two uses).** A program takes the absolute value of two numbers, $x$ and $y$. It has the code of ABS once, and it calls ABS twice. The first return goes to the instruction after the first call, and the second return goes to the instruction after the second call. The code of ABS is the same, and the places of return are different.

**Example P7.6.3 (no subroutine).** The same program can write the code of ABS twice in line. It then needs no linkage and no return, and it takes more cells. The choice between the two is a choice between space and time.

The linkage needs a place to keep the address of return. This chapter uses two machines. MIX has a register J. Each jump of MIX that is taken, except JSJ, puts in J the address of the instruction that follows the jump. The instruction STJ stores J in the address field of a cell. The following facts about MIX are the only ones that the chapter needs: the address field of an instruction is the first two bytes after the sign, so STJ changes the address of an instruction and keeps the rest of it. A jump instruction `JMP *` has the address of its own cell. Chapter 3 describes the machine in full.

**Definition P7.6.4 (the MIX linkage).** A subroutine SUB has this form. Its first instruction is `STJ EXIT`. Its last instruction is `EXIT JMP *`, a cell with a jump. The caller writes `JMP SUB`. The call does three things in order: the jump sets J to the address after the call, STJ writes this address in the address field of the cell EXIT, and, at the end of the work, the jump at EXIT goes to this address.

**Example P7.6.5 (ABS).** The subroutine ABS puts $|{\rm rA}|$ in rA.

```
ABS   STJ   EXIT
      JANN  EXIT
      STA   TMP
      ENTA  0
      SUB   TMP
EXIT  JMP   *
TMP   CON   0
```

If $rA \ge 0$ the instruction JANN jumps to EXIT. Otherwise the code stores $rA$ in TMP and computes $0 - TMP$.

**Example P7.6.6 (ZERO).** The subroutine ZERO clears the cell whose address is in the index register rI1.

```
ZERO  STJ   ZEX
      STZ   0,1
ZEX   JMP   *
```

The caller loads the address into rI1 and writes `JMP ZERO`.

**Theorem P7.6.7 (the return).** Let the caller have `JMP SUB` at the cell $c$. Let the first instruction of SUB be STJ EXIT, so that no jump is taken between the call and the STJ. Then after the STJ the cell EXIT holds a jump to $c + 1$. When the control reaches EXIT, the next instruction is the one at $c + 1$.

Lean: not yet stated.

*Proof.* The instruction at $c$ is a jump that is taken, so by the rule of the machine the register J gets the address of the next instruction, $c + 1$, before the jump changes the counter. The first instruction of SUB is the target of the jump and it is the STJ. No other jump has been taken, so J still holds $c + 1$. The STJ stores J in the address field of EXIT, whose instruction has the operation JMP. So EXIT holds `JMP c+1`. When the control reaches EXIT, it jumps to $c + 1$. $\square$

The proof shows why the STJ is the first instruction. A jump that is taken before the STJ changes J, and the return is lost. Exercise 4 shows what happens.

**Example P7.6.8 (a trace).** The caller has `JMP ABS` at the cell $108$ and ABS is at the cell $100$. After the jump, J holds $109$. The STJ at $100$ makes EXIT hold `JMP 109`, and at the end the control goes to $109$.

**Example P7.6.9 (the second call).** A second `JMP ABS` at the cell $111$ sets J to $112$, and the STJ replaces the address of EXIT by $112$. The old value $109$ is gone. This is correct, since the first call has returned.

**Definition P7.6.10 (S8 linkage).** S8 has no register J. A caller puts the return in the exit instruction of the subroutine by hand. The exit cell of the subroutine holds `JMP 0`, which is the word $500$. Before the jump, the caller loads a constant word $500 + r$, where $r$ is the cell after the call, and stores it in the cell EXIT. The constant is a CON line of the caller that has the return label in its operand.

**Example P7.6.11 (DBL).** The subroutine DBL doubles A. Its code is `DBL STA T`, `ADD T`, `EXIT JMP 0`. The caller is:

```
      LDA   R1
      STA   EXIT
      LDA   X
      JMP   DBL
RET   STA   Y
      HLT
R1    CON   500+RET
```

With $X = 6$, the run gives $Y = 12$ in the time $15$. The return word is $R1 = 504$, since RET is the cell $4$.

**Example P7.6.12 (the cost of the call).** The caller needs LDA R1 and STA EXIT, which take $2 + 2$ units, and then JMP, which takes $1$. The exit takes $1$. So the linkage in S8 costs $6$ units. The same call in MIX takes $4$.

**Theorem P7.6.13 (cost of a call).** In MIX a call of a subroutine whose body takes $b$ units costs $b + 4$ units: JMP $1$, STJ $2$ and the exit jump $1$. In S8 with the sequence above it costs $b + 6$. So a program that makes $k$ calls with the bodies $b_1, \dots, b_k$ takes $t_0 + \sum_i (b_i + 4)$ units in MIX, where $t_0$ is the time of the rest of the program, and the instructions that set up the parameters.

Lean: not yet stated.

*Proof.* The time of a run is the sum of the times of the executed instructions (chapter 2). The call executes JMP, STJ and the exit jump, once each, and the body executes its own instructions. The times of these three are $1, 2, 1$ (JMP and a jump instruction take $1$ unit, a store takes $2$; in the project `TAOCP.MIX.Instr.time_jump` and `TAOCP.MIX.Instr.time_store`). In S8 the loads and stores take $2$ each (chapter 2) and the jumps $1$, so the sequence takes $2 + 2 + 1 + 1$. Summing over the calls gives the formula. $\square$

**Definition P7.6.14 (parameters).** The values that the caller gives to the subroutine are its *parameters*. The result is its *value*. A parameter can be given in a register (ABS takes rA), in a fixed cell, or as the *address* of its place (ZERO takes the address in rI1). A parameter that is an address lets the subroutine change the data of the caller.

**Example P7.6.15 (a value in a register).** ABS takes the number in rA and returns its absolute value in rA.

**Example P7.6.16 (an address).** ADDTO adds rA to the cell whose address is in rI1: `ADDTO STJ AEX`, `ADD 0,1`, `STA 0,1`, `AEX JMP *`. After the call the cell has its old value plus rA.

**Theorem P7.6.17 (nested calls).** Let the subroutine P call Q, and let Q not call P or any subroutine that calls P. If P and Q have each its own exit cell, each return goes to the right place.

Lean: not yet stated.

*Proof.* The exit cell of P is written by the STJ at the start of P. The call of Q executes the STJ of Q, which writes the exit cell of Q, a different cell. So the exit of P is not changed until P is called again. P is called again only after P has returned, since P is not called from Q. Hence at the exit of P the address is the one that the last call wrote. The same holds for Q. $\square$

**Example P7.6.18 (TWICE).** The subroutine TWICE computes $2|rA|$. It has its own exit cell and calls ABS: `TWICE STJ TEX`, `JMP ABS`, `STA T2`, `ADD T2`, `TEX JMP *`. Its return address is in TEX, and ABS has its own EXIT, so the nested call works.

**Example P7.6.19 (the limit).** If ABS called itself, the inner call would write its address in EXIT, and the outer return address would be lost. A subroutine that can call itself needs more than one place for its return, and section 2 gives it.

### Examples

**A full program.** The program calls TWICE with $-7$ and then clears a cell with ZERO.

```
START LDA   X
      JMP   TWICE
      STA   R
      ENT1  CELL
      JMP   ZERO
      HLT
```

With $X = -7$ and the cell CELL holding $99$, the run puts $14$ in R and $0$ in CELL, and it takes $30$ units. The count: LDA $2$, JMP $1$; TWICE has STJ $2$, JMP $1$, then ABS with a negative number has STJ $2$, JANN $1$ (not taken), STA $2$, ENTA $1$, SUB $2$ and the exit $1$, which is $9$; STA $2$, ADD $2$, the exit of TWICE $1$. This is $2 + 1 + 2 + 1 + 9 + 2 + 2 + 1 = 20$ up to the return into START. Then STA R $2$, ENT1 $1$, JMP $1$, ZERO has STJ $2$, STZ $2$ and the exit $1$, and HLT $1$. The sum is $20 + 2 + 1 + 1 + 2 + 2 + 1 + 1 = 30$. With $X = 5$ the body of ABS takes $1$ unit instead of $6$ and the total is $25$.

**The time of ABS alone.** A call of ABS costs $4 + 1 = 5$ units for $rA \ge 0$ and $4 + 6 = 10$ for $rA < 0$, since the body has JANN, STA, ENTA, SUB in the second case and JANN in the first. For $n$ calls of which $m$ have a negative argument, the calls cost $5n + 5m$ units.

### Exercises

1. [10] How many units does a call of ABS cost for $rA = -3$ and for $rA = 0$?
2. [10] The call is at the cell $212$. What word does the STJ make in the cell EXIT?
3. [15] Write the MIX subroutine NEG that replaces rA by $-rA$, with the same linkage, and give the cost of a call.
4. [15] In ABS, put the STJ after the JANN. For $rA = 5$ and the first call, say where the control goes.
5. [20] Write the S8 subroutine NEG, with a cell holding $0$, and a caller that stores $-6$ in $Y$. Give the time of the whole program.
6. [M20] A body has $b$ cells in S8 and is used at $k$ places. Inline code takes $kb$ cells. The call at one place takes $3$ cells and a return word of $1$ cell, and the subroutine takes $b + 1$ cells. When is the subroutine smaller? Decide for DBL ($b = 2$) and for $b = 10$ with $k = 3$.
7. [M20] Prove that $n$ calls of ABS, of which $m$ have a negative argument, cost $5n + 5m$ units in all.
8. [15] The subroutine ADDTO costs how many units for one call? Where is its result?

### Lean

The register J is `TAOCP.MIX.State.j`, with its value `TAOCP.MIX.State.rJ`. The step `TAOCP.MIX.State.step` sets the register when it takes a jump, and the lemmas `TAOCP.MIX.Instr.time_jump` and `TAOCP.MIX.Instr.time_store` give the times $1$ and $2$ that the theorem of the cost uses. The project has no statement of the theorem on the return.

### Notes and history

The first stored program machines had no instruction for a call. The programmer changed the address of the last instruction of the subroutine by hand, as S8 forces the writer to do here. The register J of MIX does the saving, and STJ writes it into the exit. TAOCP Section 1.4.1 describes the same linkage with its own examples. Machines of later years have instructions that save the return address on a stack, and chapter 4 shows them in MMIX.
