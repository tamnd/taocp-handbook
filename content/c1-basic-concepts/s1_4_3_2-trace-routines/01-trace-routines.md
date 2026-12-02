---
title: Trace routines
follows: "1.4.3.2"
nodes: [1.4.3.2-def-trace, 1.4.3.2-prog-trace, 1.4.3.2-thm-transparent]
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2, C1.1.4.1, C1.1.4.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Trace routines

### Overview

A trace routine is a debugging tool. It takes control of a program, lets each instruction of the program run on the real machine, and writes down, before each step, the location of the instruction and the state of the machine. The programmer reads the list and sees where the program went wrong. This differs from a simulator in who does the work: a simulator carries out each instruction by its own code, whereas a trace routine copies the instruction into a cell, lets the machine run it, and goes on. The speed of a step is then the speed of the instruction plus a fixed overhead.

Only two kinds of instruction cannot be run as they are. A jump would take the program counter away from the trace routine, and the instruction STJ would store the jump register of the routine in place of the jump register of the traced program. The routine of this chapter computes the target of each jump before the jump runs and turns the jump into a jump to a hook, which takes control back; it turns STJ into a store of a simulated jump register. It uses one data register of the machine, the register A, and it leaves the comparison indicator and the other registers alone.

### The ideas

Each step has four moves: fetch the instruction at the location that the routine holds, record the location and the instruction, run the instruction in a cell of the routine, and add one to the location.

The registers, the comparison indicator and the overflow toggle belong to the traced program, so they must hold what the program expects when its instruction runs. The routine therefore keeps its own data in memory cells and uses the register A only, loading and storing it around each instruction. It uses no instruction that sets the comparison indicator.

A jump needs more care, because running it would hand control to wherever it points. Before the jump runs, the routine computes the target, using the index register of the program, and keeps it. It then replaces the address and the index of the jump by the address of a hook of its own. If the condition holds, the machine goes to the hook, and the hook takes the kept target as the next location; if it does not hold, the machine goes on to the next instruction of the routine, and the step ends as for a plain instruction. The jump is thus really executed, by the machine, with the registers of the traced program, which is why its condition is always the right one.

A taken jump also sets the real jump register to a place inside the routine, a value that the traced program would find wrong. So the routine keeps in a cell the value that the program should see, changes this cell at each taken jump other than JSJ, and runs the instruction STJ as a store of that cell.

Finally the routine does not trace itself. The traced program must not touch the cells of the routine or of the log, and it must not jump into the routine except to the exit QUIT.

### Definitions, results and proofs

The first task is to say what it means for a trace to leave the program undisturbed.

**Definition C1.1.4.3.2.1 (trace routine, TAOCP Section 1.4.3.2).** Let $P$ be a program of a machine and let $s_0, s_1, \ldots$ be the states of the machine when it runs $P$ alone, with $\ell_k$ the location of the instruction that runs at the state $s_k$. A trace routine is a program that, when it is given the starting location of $P$, runs $P$ so that $P$ goes through the same states, and that writes down, for each $k$, the location $\ell_k$ and the instruction at $\ell_k$, and some of the state, before the instruction runs.

Node: 1.4.3.2-def-trace · Lean: not yet stated

The states that $P$ goes through are the states of $P$ alone, so the trace is a transparent copy: it does not change what $P$ computes, and the extra record is the reason to use it. Some parts of the state cannot be exactly the same. The jump register and the registers of the routine belong to the real machine, and the routine has to hold the jump register of the traced program in a cell. The next theorem says which parts are preserved.

For a small case, take the program of two instructions ENT1 2 and DEC1 1 that starts at location $100$ and stops at $102$. Run alone, it has the locations $\ell_0 = 100$, $\ell_1 = 101$, and the states with rI1 $= 0$, $2$, $1$. A trace routine for it records the pairs $(100, \text{ENT1 2})$ and $(101, \text{DEC1 1})$, and then lets the program reach $102$ with rI1 $= 1$.

*Proof that the example agrees with the definition.* The program alone does ENT1 2 at $100$, which gives rI1 $= 2$, then DEC1 1 at $101$, which gives rI1 $= 1$. The trace routine runs these two instructions in the same order with the registers of the program. So the sequence of states is the same, and the list of pairs has one entry for each instruction that ran. $\square$

The definition asks for transparency in general, and a routine can achieve it only under conditions on the traced program. They are the content of the next theorem.

**Theorem C1.1.4.3.2.2 (transparency of the trace routine, TAOCP Section 1.4.3.2).** Let a program $P$ not read or write a cell of the trace routine below or of its log, and let $P$ jump to no cell of the routine except QUIT. Then the routine runs $P$ so that, before each instruction of $P$, the register A, the registers I1 to I6 and X, the comparison indicator and the overflow toggle of the machine have the values that they have when $P$ runs alone, and the cell SIMJ holds the value of the jump register of $P$ alone.

Node: 1.4.3.2-thm-transparent · Lean: not yet stated

The theorem lists what is preserved, and the restrictions state the condition. Between two steps the routine keeps the register A of $P$ in the cell SAVEA, and it loads A from SAVEA just before the instruction of $P$ runs. It does not touch the other registers. The comparison indicator and the overflow toggle are changed only by the instructions of $P$, because the routine has no comparison, and its arithmetic works on codes below $64$ and on locations, which cannot overflow. The real jump register is the one thing not preserved, since the routine jumps all the time; the cell SIMJ holds the value that $P$ would see.

Here is what this means for a loop. Let $P$ contain DEC1 $1$ followed by J1P. When the DEC1 runs, rI1 is the register of $P$, because the routine does all its own work in cells and in the register A. The instruction J1P then sees this value of rI1, because the routine runs the jump itself, with its own condition, on the real rI1.

The proof is an induction on the steps, with the statement of the theorem as the invariant: before each instruction of $P$, the registers other than A are those of $P$ alone, SAVEA holds the A of $P$, and SIMJ holds its jump register. The induction step splits by the operation code $C$ of the instruction, because the routine treats three kinds of instruction in three ways.

*Proof.* Between two instructions of $P$ the routine runs only LDA, STA, STZ, ENTA, INCA, DECA, JMP, JAZ, JAN, JANN and JANZ. None of these changes I1 to I6, X or the comparison indicator, and INCA and DECA could change the toggle only by an overflow, which does not occur. So it is enough to look at the register A, at the cells of $P$ and at SIMJ.

A plain instruction, which is every code except $32$, $34$, $38$ and $39$ to $47$, runs at XEQ as it is, after LDA SAVEA. MIX addresses are absolute, so it reads and writes the same cells with the same registers as in $P$ alone, and STA SAVEA keeps the new A. A plain instruction does not change the jump register, and the routine does not change SIMJ.

The instruction STJ ($C = 32$) stores the field of the word $+\mathrm{rJ}$. The routine changes the code to $24$, the code of STA, and keeps the sign, the address, the index and the field. It loads A from SIMJ, which by induction is the value of rJ in $P$ alone, and runs the copy. So the same field of the same cell gets the same bytes. It does not store A afterwards, so SAVEA keeps the A of $P$.

A jump has $C = 34$ (JBUS), $C = 38$ (JRED) or $39 \le C \le 47$. Its target is the address plus the content of the index register that the jump names. The routine computes this sum at AIM by an ENTA with the same address and index, before the jump runs, so the index register is that of $P$, and the sum is kept in TGT. The jump then runs at XEQ with the address of a hook and no index, after LDA SAVEA. Its condition tests the registers, the indicator, the toggle or the device of $P$, which have the right values, so it is taken exactly when it is taken in $P$, and JOV and JNOV change the toggle as in $P$. If it is not taken, the step ends as for a plain instruction, and in $P$ alone rJ does not change either. If it is taken, the machine goes to the hook with A unchanged, so SAVEA still holds the A of $P$. The hook TAKEN sets SIMJ to the location of the jump plus $1$, which is what the jump sets in $P$, and the hook TAKENS, which serves JSJ only, leaves SIMJ alone. In both cases the next location is TGT, the target in $P$. $\square$

### Algorithms and programs

The theorem fixes what the routine must do; the program below does it. The code comes in four pieces: the step, the choice of the kind of instruction, the treatment of jumps and of STJ, and the hooks with the exit.

**Program C1.1.4.3.2.3 (a trace routine in MIX, TAOCP Section 1.4.3.2).** The routine has the entry TRACE. A program calls it by JMP TRACE, and the routine starts to trace the instruction after the call. For each step it writes two words in a log: the location of the instruction, then the instruction. The cell LOGP holds the address of the next free word of the log. The trace ends when the traced program jumps to the location QUIT, and the routine then gives control back to the traced program at the instruction after that jump, with the register A of the program.

Node: 1.4.3.2-prog-trace · Lean: not yet stated

The entry saves A, records the jump register of the program, which is the location after the call, and uses it as the first location. At STEP the register A holds the location of the instruction to trace. The routine stores the location in LOC and in the address of READ, takes two words of the log, writes the location and the instruction there, and puts the instruction in the cell XEQ, where it will run.

```text
TRACE  STA  SAVEA        keep A of the program
       STJ  SIMJ(4:5)    rJ of the program: the call plus 1
       LDA  SIMJ         the first location
STEP   STA  LOC          the location of this step
       STA  READ(0:2)
       LDA  LOGP         two free words of the log
       STA  PUT1(0:2)
       INCA 1
       STA  PUT2(0:2)
       INCA 1
       STA  LOGP
       LDA  LOC
PUT1   STA  *            log the location
READ   LDA  *            fetch the instruction
PUT2   STA  *            log the instruction
       STA  XEQ          and place it where it runs
```

Next the routine must decide which kind of instruction it holds. The code $C$ settles this: a code below $32$ or above $47$ is always plain. For the sixteen codes from $32$ to $47$ the routine jumps into a table of sixteen jumps, one for each code, at the address KIND $+ C - 32$, computed in A and stored in the address of DISP. The table sends STJ to STJS, the jumps on devices and on registers to JUMPS, the code $39$ to J39, and the other codes to PLAIN.

```text
       LDA  XEQ(5:5)     the code C
       DECA 32
       JAN  PLAIN        C < 32
       DECA 16
       JANN PLAIN        C > 47
       INCA KIND+16      A = KIND + C - 32
       STA  DISP(0:2)
DISP   JMP  *
KIND   JMP  STJS         32  STJ
       JMP  PLAIN        33  STZ
       JMP  JUMPS        34  JBUS
       JMP  PLAIN        35  IOC
       JMP  PLAIN        36  IN
       JMP  PLAIN        37  OUT
       JMP  JUMPS        38  JRED
       JMP  J39          39  JMP, JSJ, JOV, ...
       JMP  JUMPS        40  JA*
       JMP  JUMPS        41  J1*
       JMP  JUMPS        42  J2*
       JMP  JUMPS        43  J3*
       JMP  JUMPS        44  J4*
       JMP  JUMPS        45  J5*
       JMP  JUMPS        46  J6*
       JMP  JUMPS        47  JX*
```

Jumps are the delicate case. Every taken jump except JSJ sets rJ, so the routine needs two hooks, TAKEN for the jumps that set rJ and TAKENS for JSJ. The code $39$ is JSJ when the field $F$ is $1$. The routine puts the address of the hook in A, keeps it for a moment in TGT, copies the address and the index of the jump to the instruction at AIM, and puts the hook in the address of the jump with the index $0$. Then AIM runs an ENTA with the address and the index of the jump, which gives the target in A, and the routine keeps it in TGT. The jump itself runs at XEQ, in the plain part.

```text
J39    LDA  XEQ(4:4)     the field F
       DECA 1
       JAZ  1F           F = 1: JSJ
JUMPS  ENTA TAKEN        the hook of a jump that sets rJ
       JMP  HOOK
1H     ENTA TAKENS       the hook of JSJ
HOOK   STA  TGT
       LDA  XEQ(0:3)     address and index of the jump
       STA  AIM(0:3)
       LDA  TGT
       STA  XEQ(0:2)     the jump now goes to the hook
       STZ  XEQ(3:3)     with no index
AIM    ENTA *            the target, with the index of the program
       STA  TGT
PLAIN  LDA  SAVEA        A of the program
XEQ    NOP               the instruction of the program runs here
       STA  SAVEA
ADV    LDA  LOC          the next location
       INCA 1
       JMP  STEP
```

STJ is the other exceptional case. The routine changes the code of the instruction to $24$, the code of STA, and copies the result to XEQJ. It loads A from SIMJ and runs the copy, which stores the simulated jump register in the field that STJ names. Then it goes to ADV without a store in SAVEA, because A was only borrowed for the store.

```text
STJS   ENTA 24           the code of STA
       STA  XEQ(5:5)
       LDA  XEQ
       STA  XEQJ
       LDA  SIMJ         the simulated rJ
XEQJ   NOP               the STJ, run as an STA
       JMP  ADV
```

A taken jump arrives at a hook. TAKEN sets SIMJ and falls into TAKENS. TAKENS compares the target with QUIT by DECA and JAZ, which do not change the comparison indicator, and goes to STEP with the target in A. At the end, OUT puts the location after the jump to QUIT in the address of EXIT, loads A of the program and jumps there. The cell QUIT holds HLT, so that a jump to QUIT outside the trace stops the machine.

```text
TAKEN  LDA  LOC          a taken jump that sets rJ:
       INCA 1            SIMJ gets the location plus 1
       STA  SIMJ
TAKENS LDA  TGT          the target
       DECA QUIT
       JAZ  OUT          the end of the trace?
       INCA QUIT
       JMP  STEP
OUT    LDA  LOC          the location after the jump to QUIT
       INCA 1
       STA  EXIT(0:2)
       LDA  SAVEA        A of the program
EXIT   JMP  *
QUIT   HLT
LOC    CON  0
SAVEA  CON  0
SIMJ   CON  0
TGT    CON  0
LOGP   CON  3000         the first word of the log
```

To see all the cases at work, the traced program below has a loop, a subroutine call and a return. It has the instructions at the locations $2001$ to $2006$ and a subroutine at $2010$. The call at $2000$ is the call of the trace routine. The subroutine adds $7$ to the register A and returns through its last word by the linkage of Section 1.4.1, which is exactly the use of STJ that the routine has to get right.

| Loc | Instruction | Meaning |
|---|---|---|
| 2000 | JMP TRACE | start the trace |
| 2001 | ENT1 2 | rI1 $\leftarrow 2$ |
| 2002 | JMP 2010 | call the subroutine |
| 2003 | DEC1 1 | rI1 $\leftarrow$ rI1 $- 1$ |
| 2004 | J1P 2002 | repeat while rI1 $> 0$ |
| 2005 | JMP QUIT | end of the trace |
| 2006 | HLT | stop |
| 2010 | STJ 2012 | the entrance of the subroutine |
| 2011 | INCA 7 | rA $\leftarrow$ rA $+ 7$ |
| 2012 | JMP * | the exit, set by STJ |

Assembled at $1000$ and run in a simulator of MIX with the log at $3000$, the routine starts with the register A equal to $5$, and rI3 and rX equal to $33$ and $77$. The run reaches the HLT at $2006$ with rA $= 19$, rI1 $= 0$, rI3 $= 33$ and rX $= 77$, which are the values of the program run alone. The log has $14$ pairs, and its locations are $2001, 2002, 2010, 2011, 2012, 2003, 2004, 2002, 2010, 2011, 2012, 2003, 2004, 2005$, in the same order as the locations of the run alone. The word that the simulated STJ stored in the cell $2012$ is a jump to $2003$, so each return is right. The next table shows the start of each step. Clock is the clock at the entrance of STEP for that step, rA is the content of SAVEA, and rJ is the content of SIMJ; the column rJ agrees, step by step, with the real jump register of the program run alone.

| Step | Loc | Instruction | Clock | rA | rI1 | rJ |
|---|---|---|---|---|---|---|
| 1 | 2001 | ENT1 2 | 7 | 5 | 0 | 2001 |
| 2 | 2002 | JMP 2010 | 46 | 5 | 2 | 2001 |
| 3 | 2010 | STJ 2012 | 116 | 5 | 2 | 2003 |
| 4 | 2011 | INCA 7 | 167 | 5 | 2 | 2003 |
| 5 | 2012 | JMP 2003 | 206 | 12 | 2 | 2003 |
| 6 | 2003 | DEC1 1 | 276 | 12 | 2 | 2013 |
| 7 | 2004 | J1P 2002 | 315 | 12 | 1 | 2013 |
| 8 | 2002 | JMP 2010 | 381 | 12 | 1 | 2005 |
| 9 | 2010 | STJ 2012 | 451 | 12 | 1 | 2003 |
| 10 | 2011 | INCA 7 | 502 | 12 | 1 | 2003 |
| 11 | 2012 | JMP 2003 | 541 | 19 | 1 | 2003 |
| 12 | 2003 | DEC1 1 | 611 | 19 | 1 | 2013 |
| 13 | 2004 | J1P 2002 | 650 | 19 | 0 | 2013 |
| 14 | 2005 | JMP QUIT | 711 | 19 | 0 | 2013 |

Correctness is the theorem of transparency together with two points about the log and the exit. First, at each entrance of STEP, A holds the location of the next instruction: the entry sets it from the call, ADV sets it to the location plus $1$, and TAKENS sets it to the target. The routine stores the location in the address of READ before READ runs, and it advances LOGP by $2$ at each step, so the log has the location and the instruction of each step, in the order of the run. Second, the target of each taken jump is compared with QUIT. When it is equal, the exit goes to the location of the jump plus $1$, which is the instruction after JMP QUIT, with the A of the program.

The time of a step has a common start and then depends on the kind of instruction. Let $x$ be the time of the instruction of the program. The common start, from STEP to the test JAN, takes $28$ u. The rest is in the table, where the time $1$ of a jump is included in the number.

| Kind of step | Time in u |
|---|---|
| a plain instruction with $C < 32$ | $36 + x$ |
| a plain instruction with $C > 47$ | $38 + x$ |
| STZ, IOC, IN or OUT | $43 + x$ |
| STJ | $51$ |
| JBUS, JRED or a jump on a register, not taken | $61$ |
| JBUS, JRED or a jump on a register, taken | $66$ |
| JMP, JOV, JNOV or a jump on the indicator, not taken | $65$ |
| JMP, JOV, JNOV or a jump on the indicator, taken | $70$ |
| JSJ | $64$ |
| a taken jump to QUIT, with the exit | $6$ more than a taken jump of its kind |

For the run above the total is $7$ u for the call and the entry, then the times of the $14$ steps, which are $39, 70, 51, 39, 70, 39, 66, 70, 51, 39, 70, 39, 61, 76$, with the sum $780$, and $1$ u for the HLT. The total is $7 + 780 + 1 = 788$ u. The $14$ instructions take $16$ u when they run alone, so the routine is slower by the factor $780 / 16 = 48.75$, and a step takes about $56$ u on the average. A simulator spends a similar time on each instruction. The trace routine is not faster, but it is shorter, because the machine itself does the work of each instruction.

The entries of the table come from adding the lines on each path.

*Proof.* The $28$ u are STA ($2$), STA ($2$), LDA ($2$), STA ($2$), INCA ($1$), STA ($2$), INCA ($1$), STA ($2$), LDA ($2$), PUT1 ($2$), READ ($2$), PUT2 ($2$), STA XEQ ($2$), LDA ($2$), DECA ($1$) and JAN ($1$). The plain part is LDA SAVEA ($2$), the instruction ($x$), STA SAVEA ($2$) and ADV, which is LDA ($2$), INCA ($1$) and JMP ($1$), so it takes $8 + x$. This gives $28 + 8 + x = 36 + x$ for $C < 32$. A code above $47$ also runs DECA and JANN, so it takes $38 + x$. The way through the table is DECA, JANN, INCA ($1$ each), STA DISP ($2$), DISP ($1$) and the jump of the table ($1$), which is $7$, so a code of the table arrives at its part at $35$ u. STZ, IOC, IN and OUT then take $35 + 8 + x = 43 + x$. STJ takes $35$, then ENTA ($1$), STA ($2$), LDA ($2$), STA ($2$), LDA ($2$), XEQJ ($2$), JMP ADV ($1$) and ADV ($4$), which is $51$. A jump with $C \ne 39$ runs ENTA and JMP HOOK ($2$), then HOOK to the STA after AIM ($2 + 2 + 2 + 2 + 2 + 2 + 1 + 2 = 15$), then LDA SAVEA ($2$) and the jump ($1$), so it is at $35 + 2 + 15 + 3 = 55$ u when the jump has run. If it is not taken, STA SAVEA and ADV add $6$, which gives $61$. If it is taken, TAKEN adds $5$ and TAKENS adds $6$, which gives $66$. The code $39$ first runs LDA, DECA and JAZ ($4$), so its numbers are $4$ more: $65$ and $70$. JSJ runs the $4$ u of the test, then ENTA ($1$) in place of ENTA and JMP, so it arrives at $58$ u when it has run, and TAKENS gives $64$. A jump to QUIT has JAZ taken in place of INCA and JMP STEP ($2$ u less) and then OUT ($2 + 1 + 2 + 2 + 1 = 8$), so it takes $6$ u more than a taken jump of its kind. $\square$

### The exercises

Exercise 1 asks for a trace routine that restores the jump register when it leaves. The routine above has the right value in the cell SIMJ, but only a taken jump sets the real register, so the exit must make a jump that produces this value; the exercise is to find how. Exercise 2 asks for a record on tape in a fixed format, and the log of this chapter is the first step, since it already has a record of fixed size for each step. Exercise 3 asks why tape is better than the printer for the record, and the answer lies in the speed of the output, which slows the program more than anything else does. Exercises 4, 5 and 6 are about a routine that traces itself. The restriction of the theorem, that the traced program must not touch the cells of the routine, is exactly what such a run breaks, since the inner routine runs and changes its own cells; the hardest of the three, Exercise 6, is rated 40. Exercise 7 asks for a jump trace. A hook is the only place that sees a taken jump, so a jump trace logs there and does not log at STEP.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.4.3.2-1 | 22 | | K6 | not yet stated | X1, 1.4.3.2-1 |
| 1.4.3.2-2 | 26 | | K6 | not yet stated | X1, 1.4.3.2-2 |
| 1.4.3.2-3 | 10 | | informal | not yet stated | X1, 1.4.3.2-3 |
| 1.4.3.2-4 | 25 | ▶ | K7 | not yet stated | X1, 1.4.3.2-4 |
| 1.4.3.2-5 | 28 | | K7 | not yet stated | X1, 1.4.3.2-5 |
| 1.4.3.2-6 | 40 | ▶ | K6 | not yet stated | X1, 1.4.3.2-6 |
| 1.4.3.2-7 | 25 | ▶ | K6 | not yet stated | X1, 1.4.3.2-7 |

### Lean

The Lean files contain a model of MIX in which the run of a program is the iterate of a step function on machine states, and a program logic for it. A trace in the sense of the definition is a statement about that sequence of states, so it fits the model: a trace routine would come with the claim that its run maps to the same sequence, and the one-step case would be a Hoare triple whose frame says that the registers I1 to I6, X and the indicator are unchanged. The library already has frame lemmas of this kind for single instructions. The transparency theorem itself is not among the results proved, so the Node lines name no declaration.

### Notes and history

A trace on a printer or on a tape was a usual way to find an error before interactive debuggers were common. Section 1.4.3.2 gives the design rules as a short list. The routine should be short, so that it can coexist with a large program, because the time is spent on the output anyway. It should use as few registers as possible, because the less it uses the less it must restore. And the traced program should have only the restrictions that cannot be removed.

The jump register is the hard part of a trace on this machine, because the machine changes it as a side effect of a jump, and a trace routine is itself made of jumps. The solution of this chapter, to simulate the register in a cell and to run STJ as a store of that cell, is the one that every simulator has to use. The table of sixteen jumps in the choice of the kind costs some time, but it puts the jumps on devices, JBUS and JRED, in the same place as the other jumps, so that the routine also traces a program that waits for a device.
