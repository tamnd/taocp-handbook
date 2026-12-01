---
title: Solutions to Chapter 6
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 6: Subroutines and stacks

### Section 6.1: Calling a subroutine

**Exercise 6.1-1.** For $rA = -3$ the call costs $5 + 5 = 10$ units. For $rA = 0$ it costs $5$ units, since JANN jumps at once.

**Exercise 6.1-2.** The jump at the cell $212$ sets J to $213$. The STJ puts $213$ in the address field of EXIT, so EXIT holds `JMP 213`.

**Exercise 6.1-3.** The code is `NEG STJ NEX`, `STA T`, `ENTA 0`, `SUB T`, `NEX JMP *`, with a cell `T CON 0`. A call costs JMP $1$, STJ $2$, STA $2$, ENTA $1$, SUB $2$ and the exit $1$, which is $9$ units.

**Exercise 6.1-4.** For $rA = 5$ the JANN jumps to EXIT before the STJ has run. At the first call EXIT still holds its own jump `JMP *`, which jumps to itself, so the control stays at EXIT for ever. The linkage is lost.

**Exercise 6.1-5.** Put EXIT at the cell $9$. The program is the memory $[112, 209, 113, 506, 214, 0, 215, 111, 415, 500, 0, 0, 504, 6, 0, 0]$: LDA R1, STA EXIT, LDA X, JMP NEG, STA Y, HLT at the cells $0$ to $5$, then NEG at the cells $6$ to $9$ as STA T, LDA Z, SUB T, JMP 0, with Z at the cell $11$ holding $0$, R1 at $12$ holding $504$, X at $13$ holding $6$, Y at $14$, T at $15$. The run of S8 gives $Y = -6$. The instructions run in the order of the cells $0, 1, 2, 3, 6, 7, 8, 9, 4, 5$ with the times $2, 2, 2, 1, 2, 2, 2, 1, 2, 1$, so the program takes $17$ units.

**Exercise 6.1-6.** In S8 the subroutine costs $b + 1$ cells plus $3 + 1 = 4$ cells at each of the $k$ places, so it is smaller when $4k + b + 1 < kb$, that is $k(b - 4) > b + 1$. For DBL, $b = 2$ and $b - 4 < 0$, so the subroutine is never smaller. For $b = 10$ and $k = 3$ it is $23$ cells against $30$, so the subroutine is smaller.

**Exercise 6.1-7.** A call with $rA \ge 0$ executes JMP, STJ, JANN and the exit, which is $1 + 2 + 1 + 1 = 5$ units. A call with $rA < 0$ executes also STA, ENTA and SUB, which add $2 + 1 + 2 = 5$ units, so it takes $10$. The $n - m$ calls with $rA \ge 0$ and the $m$ calls with $rA < 0$ cost $5(n - m) + 10 m = 5n + 5m$.

**Exercise 6.1-8.** The call executes JMP $1$, STJ $2$, ADD $2$, STA $2$ and the exit $1$, which is $8$ units. The result is in the cell whose address is in rI1.

### Section 6.2: Stacks

**Exercise 6.2-1.** Push 5 gives $s = 1$ and the items $5$. Push 6 gives $s = 2$ and $5, 6$. Pop gives $6$ and $s = 1$. Push 7 gives $5, 7$ and $s = 2$. Pop gives $7$ and $s = 1$. Pop gives $5$ and $s = 0$. The stack is empty.

**Exercise 6.2-2.** A push takes $3$ units and a pop takes $3$ units.

**Exercise 6.2-3.** The orders are $1\,2\,3$, $1\,3\,2$, $2\,1\,3$, $2\,3\,1$ and $3\,2\,1$. The order $3\,1\,2$ needs $3$ to come out first, so $1$ and $2$ are in the stack, with $2$ above $1$. Then $2$ must come out before $1$, not after it.

**Exercise 6.2-4.** The text `2 3 4 * +` gives the stack $2$; $2, 3$; $2, 3, 4$; $2, 12$; $14$. The value is $14$ and the depth is $3$. The text `9 4 - 2 *` gives $9$; $9, 4$; $5$; $5, 2$; $10$. The value is $10$ and the depth is $2$.

**Exercise 6.2-5.** For `{ ( ) [ ] }` the stack after each symbol is `{`; `{ (`; `{`; `{ [`; `{`; empty. The text matches. For `( ( ]` the stack is `(`; `( (`; and at `]` the pop gives `(`, which does not match. The text is wrong.

**Exercise 6.2-6.** Induction on the form of the sequence. The empty sequence has $0$ pushes and $0$ pops. For $\mathrm{push}\ B_1\ \mathrm{pop}\ B_2$ let $B_1$ and $B_2$ have $p_1$ and $p_2$ pushes, and by the induction hypothesis also $p_1$ and $p_2$ pops. The whole sequence has $1 + p_1 + p_2$ pushes and as many pops, so its length is $2(1 + p_1 + p_2)$, which is even. The pop of the form is matched with the push of the form. A pop in $B_1$ or $B_2$ is matched, by the induction hypothesis, with a push in the same part. A pop belongs to exactly one of the three places, so it is matched with exactly one push.

**Exercise 6.2-7.** The height after a prefix is at most the number of calls in it, so it is at most $c$. The height $c$ happens only after a prefix with $c$ calls and no return. Then all the $c$ calls come first, and the $c$ returns follow. This one sequence is balanced and has the depth $c$.

**Exercise 6.2-8.** For $n = 3$ the frames are pushed for $n = 3, 2, 1, 0$, each of two cells. At the deepest point the stack holds $8$ cells: the return into the caller, $3$, the return into the ADD, $2$, the return into the ADD, $1$, the return into the ADD, $0$. The call takes $14 \cdot 3 + 11 = 53$ units, and with the set up of $6$ units the program takes $59$.

**Exercise 6.2-9.** Let $t(n)$ be the time from the JMP that makes the call to the end of the return jump, so $t(n)$ includes the JMP. For $n = 0$ the instructions are JMP $1$, STJ $2$, STA $2$, INC1 $1$, JAZ $1$, DEC1 $1$, LD2 $2$ and the return jump $1$, so $t(0) = 11$. For $n \ge 1$ the call executes JMP, STJ, STA, INC1, JAZ and DECA ($1 + 2 + 2 + 1 + 1 + 1 = 8$ units), then the inner call, which takes $t(n-1)$, then ADD, DEC1, LD2 and the return jump ($2 + 1 + 2 + 1 = 6$ units). So $t(n) = t(n-1) + 14$, and with $t(0) = 11$ the induction gives $t(n) = 14 n + 11$.

**Exercise 6.2-10.** The code is `CMP1 LIM`, `JGE OVF`, `STA STK,1`, `INC1 1`. The comparison sets the indicator by $s$ against the capacity, and JGE goes to the handler OVF when $s \ge C$. With room, the time is $2 + 1 + 2 + 1 = 6$ units.

**Exercise 6.2-11.** The deepest point needs $2(n + 1)$ cells, and $2(n + 1) \le 100$ gives $n \le 49$. For $n = 49$ it is $100$ cells, and for $n = 50$ it is $102$.

### Section 6.3: Coroutines

**Exercise 6.3-1.** PRES holds $113$, the address after the call of PUT at the cell $112$.

**Exercise 6.3-2.** The steps are in the table.

| step | cell | instruction | owner | note |
|---|---|---|---|---|
| 20 | 114 | STJ CRES | exchange | CRES = 102 |
| 21 | 115 | JMP PRES | exchange | |
| 22 | 118 | JMP 113 | exchange | |
| 23 | 113 | JMP LOOPP | P | |
| 24 | 109 | INC4 0,5 | P | rI4 = 4 |
| 25 | 110 | INC5 2 | P | rI5 = 5 |
| 26 | 111 | ENTA 0,4 | P | rA = 4 |
| 27 | 112 | JMP PUT | P | J = 113 |
| 28 | 116 | STJ PRES | exchange | PRES = 113 |
| 29 | 117 | JMP CRES | exchange | |
| 30 | 119 | JMP 102 | exchange | |

**Exercise 6.3-3.** The time is $20 \cdot 10 + 3 = 203$. A run on a simulator gives $203$ units and $SUM = 385 = 1 + 4 + \dots + 100$.

**Exercise 6.3-4.** The producer keeps its square in rI4, between two turns. If the consumer changes rI4, for example with DEC4, then the producer continues with a changed square and the values are wrong from the second one on. Each coroutine needs its own registers, or it must save the shared ones at the exchange.

**Exercise 6.3-5.** The producer gives $1, 3, 6, 10, 15$, so the sum is $35$. The time is $103$, since the change keeps the instruction and its time. A run gives the same two numbers.

**Exercise 6.3-6.** The invariant is that before the $k$-th pass at LOOPP, $rI4 = (k-1)^2$ and $rI5 = 2k - 1$. It holds for $k = 1$ after ENT4 and ENT5. A pass makes $rI4 = (k-1)^2 + (2k - 1) = k^2$ and $rI5 = 2k + 1$, which is the invariant for $k + 1$. The value that the pass puts in rA is the new rI4, which is $k^2$.

**Exercise 6.3-7.** Replace `DEC3 1` and `J3P LOOPC` by `CMPA C30` and `JLE LOOPC`, with a cell C30 that holds $30$. After the addition rA holds the sum, and the loop goes on while it is at most $30$. The sums are $1, 5, 14, 30, 55$, so the program stops after the fifth value with $SUM = 55$. The time is $108$ units, a run confirms it.

### Section 6.4: An interpreter

**Exercise 6.4-1.** The instructions are LDX $2$, ENTA $1$, DIV $12$, STA $2$, LD2 $2$, STX $2$, LD3 $2$, `JMP TAB,2` $1$ and the jump of the table $1$. Their sum is $25$.

**Exercise 6.4-2.** The word $415$ gives the quotient $4$ and the remainder $15$, so $rI2 = 4$ and $rI3 = 15$. The jump goes to the cell $\mathrm{TAB} + 4$, which holds `JMP OP4`, so the control reaches OP4, the handler of SUB.

**Exercise 6.4-3.** If the jump is not taken the handler runs LDA $2$, JAZ $1$, INC1 $1$ and JMP $1$, which is $5$. If it is taken it runs LDA $2$, JAZ $1$, ENT1 $1$ (at OP5) and JMP $1$, which is $5$ again.

**Exercise 6.4-4.** With $x = 5$ and $y = 1$ the run of S8 has $11$ instructions: three LDA, two JZ, two STA, one SUB, one ADD, one JMP and the HLT. It takes $18$ units on S8. The interpreter takes $1 + 11 \cdot 25 + (18 + 12 + 10 + 8 + 8 + 2 + 1) = 1 + 275 + 59 = 335$ units, where the handler times are $3 \cdot 6$ for LDA, $2 \cdot 5$ for JZ, $2 \cdot 6$ for STA, $8$, $8$, $2$ and $1$. A run of the interpreter gives $335$.

**Exercise 6.4-5.** After LD3 put `CMP3 C16` ($2$ units) and `JGE FAULT` ($1$ unit), with C16 holding $16$ and FAULT a HLT. Each cycle takes $3$ units more, so $28 + h$. For T with $x = 7$ and $y = 2$ it is $1 + 19 \cdot 28 + 106 = 639$ units.

**Exercise 6.4-6.** The run of Q has $35$ instructions: $9$ LDA, $8$ STA, $5$ JZ, $4$ ADD, $4$ SUB, $4$ JMP and $1$ HLT. The handler times sum to $54 + 48 + 25 + 32 + 32 + 8 + 1 = 200$. The interpreter takes $1 + 35 \cdot 25 + 200 = 1076$ units. The ratio to $60$ is $1076 / 60 \approx 17.9$.

**Exercise 6.4-7.** For one instruction the ratio of $25 + h$ to its time $\tau$ is $31/2$ for LDA and STA, $33/2$ for ADD and SUB, $27$ for JMP, $30$ for JZ and JN, and $26$ for HLT. All of them are between $15.5$ and $30$. Sum over the instructions of the run: the cycles take $\sum (25 + h_j)$, which is at least $15.5 \sum \tau_j$ and at most $30 \sum \tau_j$. The interpreter adds the $1$ of the ENT1, so the time is at least $15.5$ times and at most $30$ times the time of S8 plus $1$.

**Exercise 6.4-8.** Let $M[p] = 4 \cdot 100 + a$ with $0 \le a \le 15$. By the decoding, $rI2 = 4$ and $rI3 = a$, and the table sends the control to OP4. The handler loads ACC, which holds $A$, subtracts $\mathrm{MEM} + a$, which holds $M[a]$, and stores the result in ACC, so ACC holds $A - M[a]$. INC1 makes $p + 1$, and the JMP goes to FETCH. S8 sets $A \leftarrow A - M[a]$ and $p \leftarrow p + 1$, so the representations agree. The proof uses the fact that the step does not fault, so that $A - M[a]$ lies in $-999, \dots, 999$ and S8 and MIX hold the same number. MIX would hold the number in any case, since it has a larger range.
