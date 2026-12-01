---
title: Coroutines
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Coroutines

### Statement

A call has a caller and a callee, and the callee ends at the return. Some programs are better as two parts of equal rank, which give control to each other many times. Each part continues at the place where it stopped.

**Definition P7.6.34 (coroutine).** Two pieces of code $P$ and $C$ are *coroutines* if each of them can give control to the other, and each one continues, when it gets control back, at the instruction after the one that gave control away. The *exchange* is the jump from one to the other. The place where a coroutine continues is its *resume point*.

**Example P7.6.35 (producer and consumer).** The code $P$ makes the squares $1, 4, 9, \dots$ one by one. The code $C$ adds the squares that it receives. $C$ asks for a square and $P$ gives it. $P$ keeps the state of its work (the last square and the next odd number) between two requests, and $C$ keeps its sum.

**Example P7.6.36 (not coroutines).** A subroutine that is called, runs from its first instruction to its return, and has no state between two calls except its data, is not a coroutine. It does not continue after its last return, it starts again from its first instruction.

**Definition P7.6.37 (the exchange on MIX).** Each coroutine has a *resume cell*, a cell that holds a jump to its resume point. The exchange to the other coroutine is a short subroutine that stores J in the resume cell of the one that gives control away, and jumps to the resume cell of the other. For the consumer $C$ and the producer $P$:

```
GET   STJ   CRES       C gives control away: save its resume point
      JMP   PRES       and go to the resume point of P
PUT   STJ   PRES       P gives control away
      JMP   CRES
PRES  JMP   PSTART     the resume cell of P, at the start: its first instruction
CRES  JMP   0          the resume cell of C, set by GET
```

The consumer calls `JMP GET` and the producer calls `JMP PUT`. A value goes from one to the other in the register rA.

**Example P7.6.38 (the first exchange).** Let the consumer have `JMP GET` at the cell $101$. The jump sets J to $102$, GET stores $102$ in CRES, and the jump to PRES goes to PSTART, the first instruction of the producer.

**Example P7.6.39 (the second exchange).** Let the producer have `JMP PUT` at the cell $112$. The jump sets J to $113$, PUT stores $113$ in PRES, and the jump to CRES goes to the cell $102$, where the consumer continues. The next time the consumer calls GET, the cell PRES sends the control to $113$.

The exchange is the linkage of section 1 used twice, once in each direction. Each coroutine has one resume cell, and the cell holds the address that a subroutine would have in its exit.

**Theorem P7.6.40 (the exchange).** Let the coroutines be started with the consumer. In the $k$-th call of GET, the control goes to the producer, at PSTART if $k = 1$ and at the instruction after the $(k-1)$-th call of PUT otherwise. In the $k$-th call of PUT, the control goes to the consumer at the instruction after its $k$-th call of GET.

Lean: not yet stated.

*Proof.* The cell CRES holds, after the $k$-th call of GET, the address after this call, since GET starts with STJ and the call is a jump that is taken (the theorem of the return, section 1). The cell PRES holds, after the $(k-1)$-th PUT, the address after that call, and before the first PUT it holds the jump to PSTART. In the $k$-th GET the control goes to PRES, so it goes to the address that this cell holds. By symmetry the same holds for PUT, which jumps to CRES, set by the $k$-th GET. $\square$

**Definition P7.6.41 (state of a coroutine).** The *state* of a coroutine is its resume point and the values that it keeps between two exchanges. Each coroutine keeps its values in its own registers or cells. If the coroutines share a register, an exchange must save it.

**Example P7.6.42 (the registers).** The producer keeps the square in rI4 and the next odd number in rI5. The consumer keeps its count in rI3 and its sum in a cell. Neither uses the registers of the other. The register rA is shared on purpose, as the channel for the value.

**Example P7.6.43 (a shared register).** If the consumer also used rI4 for its work, the producer would find a wrong square at its next turn. The writer must give each coroutine its own registers, or save the shared ones in the exchange.

If a coroutine calls subroutines that use a stack (section 2), it needs its own stack, and its stack pointer is a part of its state. Two coroutines then have two stacks, each with its own pointer, and the exchange saves the pointer of the coroutine that gives control away.

The producer and the consumer of the example have this code.

```
CSTART  ENT3  5            the consumer: five values
LOOPC   JMP   GET          rA = the next square
        ADD   SUM
        STA   SUM
        DEC3  1
        J3P   LOOPC
        HLT
PSTART  ENT4  0            the producer: s = 0, odd = 1
        ENT5  1
LOOPP   INC4  0,5          s = s + odd
        INC5  2            odd = odd + 2
        ENTA  0,4          rA = s
        JMP   PUT
        JMP   LOOPP
```

The squares are $s_k = 1 + 3 + \dots + (2k - 1) = k^2$.

**Theorem P7.6.44 (the squares).** The consumer gets the values $1, 4, 9, 16, 25$ in its five calls of GET, and $SUM = 55$ at the end. The run takes $103$ units, and in general $n$ values take $20 n + 3$ units.

Lean: not yet stated.

*Proof.* Invariant of the producer at the cell LOOPP before its $k$-th pass: $rI4 = (k-1)^2$ and $rI5 = 2k - 1$. For $k = 1$ it holds, since ENT4 $0$ and ENT5 $1$ give $0 = 0^2$ and $1 = 2 \cdot 1 - 1$. A pass makes $rI4 = (k-1)^2 + 2k - 1 = k^2$ and $rI5 = 2k + 1 = 2(k+1) - 1$, so the invariant holds for $k + 1$. The pass gives $rA = k^2$ to the consumer. By the theorem of the exchange, the $k$-th GET gets the value of the $k$-th pass. The sum is $1 + 4 + 9 + 16 + 25 = 55$.

For the time, count one value. The consumer's JMP GET takes $1$, STJ $2$, JMP PRES $1$, and the resume cell PRES takes $1$, which is $5$. The producer's pass has JMP LOOPP $1$ (except for the first pass, which has ENT4 and ENT5 instead, $2$), INC4, INC5 and ENTA $3$ and JMP PUT $1$, which is $5$ (and $6$ for the first). The exchange back has STJ $2$, JMP CRES $1$ and the resume cell $1$, which is $4$. The consumer then has ADD $2$, STA $2$, DEC3 $1$ and J3P $1$, which is $6$. The sum is $5 + 5 + 4 + 6 = 20$ for each value, and the first value takes $1$ more. The beginning ENT3 takes $1$ and the HLT takes $1$, so the total is $20 n + 1 + 1 + 1 = 20 n + 3$. For $n = 5$ it is $103$. $\square$

### Examples

**A trace.** The table gives the first $19$ instructions of the run, with the cell of each instruction and the owner.

| step | cell | instruction | owner | note |
|---|---|---|---|---|
| 1 | 100 | ENT3 5 | C | |
| 2 | 101 | JMP GET | C | J = 102 |
| 3 | 114 | STJ CRES | exchange | CRES = 102 |
| 4 | 115 | JMP PRES | exchange | |
| 5 | 118 | JMP PSTART | exchange | PRES points to the start of P |
| 6 | 107 | ENT4 0 | P | |
| 7 | 108 | ENT5 1 | P | |
| 8 | 109 | INC4 0,5 | P | rI4 = 1 |
| 9 | 110 | INC5 2 | P | rI5 = 3 |
| 10 | 111 | ENTA 0,4 | P | rA = 1 |
| 11 | 112 | JMP PUT | P | J = 113 |
| 12 | 116 | STJ PRES | exchange | PRES = 113 |
| 13 | 117 | JMP CRES | exchange | |
| 14 | 119 | JMP 102 | exchange | |
| 15 | 102 | ADD SUM | C | |
| 16 | 103 | STA SUM | C | SUM = 1 |
| 17 | 104 | DEC3 1 | C | |
| 18 | 105 | J3P LOOPC | C | |
| 19 | 101 | JMP GET | C | second request |

After the step $19$ the control goes to GET, then to PRES, which now holds $113$, and the producer starts its second pass at the cell $113$ with `JMP LOOPP`.

**Triangular numbers.** Change `INC5 2` to `INC5 1`. The producer gives $1, 3, 6, 10, 15$, since the increase grows by $1$ at each pass. The sum of five values is $35$ and the time is $103$ again, since only the operand changed.

**A stop by value.** The consumer can stop when the sum is above $30$ instead of after five values. Replace `DEC3 1` and `J3P LOOPC` by `CMPA C30` and `JLE LOOPC`, with a cell C30 that holds $30$, and keep the ENT3. The sums are $1, 5, 14, 30, 55$, so the test fails the first four times and the consumer stops after the fifth value with $SUM = 55$. The run takes $108$ units, since each of the five passes spends $3$ units on the test instead of $2$.

### Exercises

1. [10] After the first call of PUT in the run above, what address does PRES hold?
2. [15] Give the steps $20$ to $30$ of the trace, in the form of the table.
3. [15] Give the time for $n = 10$ values, with the formula and the run.
4. [15] Why do the two coroutines use different registers for their own values? What goes wrong if the consumer also keeps its count in rI4?
5. [20] Change the producer to give the triangular numbers, and give the sum of five and the time.
6. [M22] Prove the invariant for the producer in the form of a loop invariant, and use it to show that the $k$-th value is $k^2$.
7. [20] Write the consumer that stops as soon as the sum is above $30$, and tests the sum after each addition. Give the final sum and the time.

### Lean

The project has no model of coroutines. Each program of this section runs on `TAOCP.MIX.State.run`. The theorem of the exchange is a statement about the cells that STJ writes, and the proof is the same as the proof of the return in section 1.

### Notes and history

Coroutines are an old idea, and the exchange of this section is the form that a machine with a link register makes easy. TAOCP Section 1.4.2 treats coroutines on MIX with an example of its own. Languages that have only calls and returns need extra machinery to express them, and the explicit resume cell of this section is the machine form of that machinery.
