---
title: An interpreter
sources: [Knu97]
reads_with: []
requires: [P1, P7.2, P7.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## An interpreter

### Statement

An *interpreter* is a program that runs the programs of another machine. This section writes an interpreter for S8 as a program for MIX. It uses the instruction cycle of chapter 2 as its design: fetch, decode, execute. It proves that the interpreter does what S8 does, and it counts what the interpretation costs.

**Definition P7.6.45 (interpreter).** Let $\mathcal{A}$ and $\mathcal{B}$ be two machines. A program of $\mathcal{B}$ is an *interpreter* of $\mathcal{A}$ if, for each state $q$ of $\mathcal{A}$ that is coded in the memory of $\mathcal{B}$ in a fixed way, the run of the interpreter computes the coded state $f(q)$ after one cycle, where $f$ is the step of $\mathcal{A}$. The coding is the *representation* of $q$.

**Example P7.6.46 (a machine in a program).** The state of S8 is $(A, p, M[0], \dots, M[15])$. A MIX program can keep $A$ in a cell ACC, $p$ in the register rI1, and $M[i]$ in the cell $\mathrm{MEM} + i$. This is a representation.

**Example P7.6.47 (a second representation).** Another program could keep $A$ in rA, which saves a load and a store at each instruction, but then the instructions that need rA for the decoding must save it. The choice changes the time and not the result.

**Definition P7.6.48 (the interpreter I).** The program I below uses the representation of the first example. The word of the instruction is split by a division by $100$. The instruction JMP, with an address that has the index register rI2, goes to a table of jumps, one for each of the eight operations.

```
IN     ENT1  0             p = 0
FETCH  LDX   MEM,1         rX = the word w = M[p]
       ENTA  0
       DIV   C100          rA = w div 100 (the operation), rX = w mod 100 (the address)
       STA   TMP
       LD2   TMP(4:5)      rI2 = the operation
       STX   TMP
       LD3   TMP(4:5)      rI3 = the address
       JMP   TAB,2         the table
TAB    JMP   OP0
       JMP   OP1
       JMP   OP2
       JMP   OP3
       JMP   OP4
       JMP   OP5
       JMP   OP6
       JMP   OP7
OP0    HLT                 HLT
OP1    LDA   MEM,3         LDA a
       STA   ACC
       INC1  1
       JMP   FETCH
OP2    LDA   ACC           STA a
       STA   MEM,3
       INC1  1
       JMP   FETCH
OP3    LDA   ACC           ADD a
       ADD   MEM,3
       STA   ACC
       INC1  1
       JMP   FETCH
OP4    LDA   ACC           SUB a
       SUB   MEM,3
       STA   ACC
       INC1  1
       JMP   FETCH
OP5    ENT1  0,3           JMP a
       JMP   FETCH
OP6    LDA   ACC           JZ a
       JAZ   OP5
       INC1  1
       JMP   FETCH
OP7    LDA   ACC           JN a
       JAN   OP5
       INC1  1
       JMP   FETCH
C100   CON   100
TMP    CON   0
ACC    CON   0
```

The cells $\mathrm{MEM}$ to $\mathrm{MEM} + 15$ hold the memory of S8. The interpreter does not check for a fault: it assumes that the program of S8 does not fault. Exercise 5 adds a check.

**Example P7.6.49 (the decoding).** The word $213$ is STA $13$. The division of $213$ by $100$ gives the quotient $2$ in rA and the remainder $13$ in rX. After the two loads, $rI2 = 2$ and $rI3 = 13$. The instruction `JMP TAB,2` goes to the cell $\mathrm{TAB} + 2$, which holds `JMP OP2`.

**Example P7.6.50 (the word 0).** The word $0$ is HLT. The division gives $0$ and $0$, $rI2 = 0$, and the table sends the control to OP0, the HLT of MIX.

**Theorem P7.6.51 (the interpreter is correct).** Let the memory of MIX hold the representation of a state $q = (A, p, M)$ of S8 at the label FETCH, with $0 \le p \le 15$ and $M[p]$ the word of an instruction that does not fault. Then I reaches FETCH again with the representation of $f(q)$, or I halts if $M[p]$ is HLT, with the representation of $q$. The cycle takes $25 + h$ units, where $h$ is $1$ for HLT, $6$ for LDA and STA, $8$ for ADD and SUB, $2$ for JMP, and $5$ for JZ and JN.

Lean: not yet stated.

*Proof.* Decoding. The instruction LDX puts $w = M[p] \ge 0$ in rX. ENTA makes $rA = 0$, so rAX is the number $w$, with $w < 100 \cdot 64^5$ since $w \le 999$. DIV by $100$ gives the quotient $\lfloor w / 100 \rfloor = op$ in rA and the remainder $w \bmod 100 = a$ in rX. After STA, LD2, STX and LD3, $rI2 = op$ and $rI3 = a$, since both numbers are less than $64^2$. The jump goes to $\mathrm{TAB} + op$, which holds `JMP OPop`. The times are LDX $2$, ENTA $1$, DIV $12$, STA $2$, LD2 $2$, STX $2$, LD3 $2$, JMP $1$ and the table jump $1$, which is $25$.

Execution, for each of the eight cases. LDA: the cell $\mathrm{MEM} + a$ is loaded and stored in ACC, so $A = M[a]$, and INC1 makes $p + 1$. The time of the handler is $2 + 2 + 1 + 1 = 6$. STA: ACC is loaded and stored in $\mathrm{MEM} + a$, so $M[a] = A$, and $p + 1$. The time is $6$. ADD: ACC plus $\mathrm{MEM} + a$ goes to ACC, and $p + 1$. The time is $2 + 2 + 2 + 1 + 1 = 8$. A result outside $[-999, 999]$ would be a fault of S8, which is excluded, and MIX holds the number without overflow. SUB is the same. JMP: ENT1 makes $rI1 = a$. The time is $1 + 1 = 2$. JZ: LDA loads $A$, and JAZ jumps to OP5 if $A = 0$, which sets $p = a$, and otherwise INC1 makes $p + 1$. If the jump is not taken the time is LDA $2$, JAZ $1$, INC1 $1$ and JMP $1$, which is $5$. If it is taken the time is LDA $2$, JAZ $1$, ENT1 $1$ and JMP $1$, which is $5$. JN is the same with JAN and $A < 0$. HLT: the handler is the instruction HLT of MIX, which takes $1$. The memory is unchanged. In each case the new representation is that of $f(q)$. $\square$

**Corollary P7.6.52 (the time of an interpreted run).** If the program of S8 executes the instructions $I_1, \dots, I_m$ and halts at $I_m = $ HLT, the interpreter takes $1 + \sum_{j=1}^{m} (25 + h(I_j))$ units, where the $1$ is the ENT1 at IN.

Lean: not yet stated.

*Proof.* Apply the theorem to each of the $m$ cycles, and add the $1$ unit of IN. $\square$

### Examples

**Interpreting T.** The program T of chapter 2 with $x = 7$ and $y = 2$ runs $19$ instructions of S8: five LDA, four STA, three JZ, two SUB, two ADD, two JMP and one HLT. The handler times are $5 \cdot 6 + 4 \cdot 6 + 3 \cdot 5 + 2 \cdot 8 + 2 \cdot 8 + 2 \cdot 2 + 1 = 30 + 24 + 15 + 16 + 16 + 4 + 1 = 106$. The time of the interpreter is $1 + 19 \cdot 25 + 106 = 1 + 475 + 106 = 582$ units. A run of the interpreter on a simulator of MIX gives $582$, and it ends with $M[14] = 14$ in the cell $\mathrm{MEM} + 14$. The same program takes $32$ units on S8, so the interpretation costs $582 / 32 \approx 18.2$ times as much.

**The first cycles.** The table gives the representation at each arrival at FETCH, with the MIX time that has passed.

| cycle | $p$ | S8 instruction | ACC | MIX time at FETCH |
|---|---|---|---|---|
| 1 | 0 | LDA 13 | 0 | 1 |
| 2 | 1 | JZ 8 | 2 | 32 |
| 3 | 2 | SUB 15 | 2 | 62 |
| 4 | 3 | STA 13 | 1 | 95 |
| 5 | 4 | LDA 14 | 1 | 126 |
| 6 | 5 | ADD 12 | 0 | 157 |

The differences of the times are $25 + h$: $31 = 25 + 6$ for LDA, $30 = 25 + 5$ for JZ, $33 = 25 + 8$ for SUB, $31$ for STA and $31$ for LDA.

**A short program.** Take T with $x = 5$ and $y = 0$. It runs LDA, JZ and HLT, which is $3$ instructions. The time is $1 + 75 + 6 + 5 + 1 = 88$ units.

**The slowdown.** Each instruction of S8 takes $\tau$ units on S8 and $25 + h$ on MIX through I. For LDA and STA the ratio is $31/2 = 15.5$, for ADD and SUB it is $33/2 = 16.5$, for JMP $27$, for JZ and JN $30$, and for HLT $26$. So every cycle is at least $15.5$ times as slow, and the total is at least $15.5$ times the time of S8, and at most $30$ times it plus $1$. The run of T has the ratio $18.2$, in this range.

### Exercises

1. [10] List the nine instructions that make the $25$ units of the decoding, with their times.
2. [10] For the word $415$, give the values of rI2 and rI3 and the label that the table reaches.
3. [15] Show that the handler of JZ takes $5$ units whether the jump is taken or not.
4. [15] Give the time of the interpreter for T with $x = 5$ and $y = 1$. How many instructions of S8 does the run have?
5. [20] Add a check of the fault: after LD3, compare rI3 with the cell C16 that holds $16$, and jump to a HLT named FAULT if rI3 is at least $16$. What is the new time per cycle, and what is the time for T with $x = 7$ and $y = 2$?
6. [20] Interpret the program Q of chapter 5 with $K = 4$. Give the numbers of the instructions of each kind, the time of the interpreter, and the ratio to the time $60$ of S8. Q is the program of section 5.1 with $K = 4$.
7. [M22] Prove that the ratio of the time of the interpreter to the time of S8 is at least $15.5$ for every halting run, and that the time is at most $30$ times the S8 time plus $1$.
8. [M22] Write the proof of the theorem of the interpreter for the case of the operation SUB in full, and say which fact about S8 the proof uses so that MIX holds $A - M[a]$ without a loss.

### Lean

The MIX model is `TAOCP.MIX`. A run of the interpreter is `TAOCP.MIX.State.run` on a state whose memory holds the program of I, and its time is the field `time` of the state, from `TAOCP.MIX.Instr.time`. The project does not state the theorem of this section. The theorem of the project for one program, `TAOCP.MIX.MaxExample.maxSpec`, is the same kind of statement with a formula for the time.

### Notes and history

A program that runs another is the oldest form of a portable machine. A machine without a counterpart on the desk, such as MIX, is in practice always run by an interpreter, and TAOCP Section 1.4.3.1 gives one for MIX itself. The slowdown of about $15$ to $30$ in this section is typical for a simple interpreter that decodes the same word at each cycle. A compiler pays this cost once, and chapter 8 returns to it.
