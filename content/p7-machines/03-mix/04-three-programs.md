---
title: Three programs
follows: "1.3.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.1, P7.2, P7.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Three programs

### Statement

This section gives three small programs of the writer, each as a list of cells, with its registers, its trace and its time. The proofs use the method of chapter 2: an invariant at the head of the loop, a variant that falls, and a count of the executions of each cell. Each program was run on a simulator of the model, and the numbers of the traces are the numbers of that run. All numbers are for $b = 64$.

A listing has one row for each cell: the address, the instruction, and the time of the instruction. The code is at $3000$ and the data are at $1000$ and $1999$. The instruction names are the names of the table of the last two sections, and chapter 5 gives the assembly language that writes them as text.

**Program P7.3.61 (S, the sum of a table).** The cell $1000$ holds a count $n$ with $0 \le n \le 998$. The cells $1001$ to $1000 + n$ hold the words $x_1, \dots, x_n$. The program S puts the sum $x_1 + \dots + x_n$ in A and in the cell $1999$.

| cell | instruction | time | note |
|---|---|---|---|
| $3000$ | ENTA $0$ | $1$ | A $\leftarrow 0$ |
| $3001$ | LD1 $1000$ | $2$ | I1 $\leftarrow n$ |
| $3002$ | J1Z $3006$ | $1$ | if $n = 0$ go to the end |
| $3003$ | ADD $1000,1$ | $2$ | A $\leftarrow$ A $+$ the word $x_k$, where $k = $ I1 |
| $3004$ | DEC1 $1$ | $1$ | I1 $\leftarrow$ I1 $- 1$ |
| $3005$ | J1P $3003$ | $1$ | if I1 $> 0$ go to $3003$ |
| $3006$ | STA $1999$ | $2$ | the sum goes to the cell $1999$ |
| $3007$ | HLT | $1$ | |

Registers: A holds the partial sum, I1 holds the index $k$ of the next word. X and I2 to I6 are not used. J is set by each jump that is taken, and the program does not read it. The run enters $3003$ with I1 $= n$, and the first word read is the last word $x_n$ of the table, since the sum is added from the top down.

**Theorem P7.3.62 (correctness and time of S).** Suppose $0 \le n \le 998$ and $|x_1| + \dots + |x_n| < b^5$. After S halts, A and the cell $1999$ hold $x_1 + \dots + x_n$, I1 holds $0$, OV is off if it was off, and the time is $4n + 7$ units.

*Proof.* The *invariant* at the cell $3003$ is: I1 $= k$ with $1 \le k \le n$, and A holds $x_{k+1} + \dots + x_n$ (the empty sum is $0$). The cell $3003$ is first reached from $3002$, when $n \ge 1$, with $k = n$ and A $= 0$, an empty sum. The invariant holds. Take a pass from $3003$ with the invariant true. ADD adds $x_k$, since the address is $1000 + k$ and the cell $1000 + k$ holds $x_k$. A now holds $x_k + \dots + x_n$. The overflow flag is false: the absolute value of this sum is at most $|x_1| + \dots + |x_n| < b^5$, so by the rule of overflow in section 1 OV is not set and A holds the exact value. DEC1 makes I1 $= k - 1$. If $k - 1 > 0$ the jump goes to $3003$, with I1 $= k - 1$ and A $= x_{(k-1)+1} + \dots + x_n$, which is the invariant for $k - 1$. If $k - 1 = 0$ control falls to $3006$ with A $= x_1 + \dots + x_n$. For $n = 0$ the jump of $3002$ goes to $3006$ with A $= 0$, the empty sum. In all cases STA puts A in $1999$ and HLT stops. The variant is I1: it falls by one in each pass and the loop leaves when it reaches $0$, so the loop ends after $n$ passes. The cells $3003$, $3004$ and $3005$ run $n$ times each, and the other cells run once. The time is $1 + 2 + 1 + n(2 + 1 + 1) + 2 + 1 = 4n + 7$. For $n = 0$ the cells $3003$ to $3005$ do not run, and the time $1 + 2 + 1 + 2 + 1 = 7 = 4 \cdot 0 + 7$ agrees. $\square$

Lean: the project has no theorem on this program. Its example program `TAOCP.MIX.Examples.sumProgram` adds three words in a similar loop with the time $17u$, and `TAOCP.MIX.MaxExample.maxSpec` is a proved statement of the same shape (chapter 12).

**Example P7.3.63 (a trace of S).** Take $n = 4$ and the table $4, -7, 10, 3$. The table is read from the top: $3$, then $10$, then $-7$, then $4$. The state after each step is:

| step | cell | instruction | A | I1 | clock |
|---|---|---|---|---|---|
| 1 | $3000$ | ENTA $0$ | $0$ | $0$ | $1$ |
| 2 | $3001$ | LD1 $1000$ | $0$ | $4$ | $3$ |
| 3 | $3002$ | J1Z $3006$ | $0$ | $4$ | $4$ |
| 4 | $3003$ | ADD $1000,1$ | $3$ | $4$ | $6$ |
| 5 | $3004$ | DEC1 $1$ | $3$ | $3$ | $7$ |
| 6 | $3005$ | J1P $3003$ | $3$ | $3$ | $8$ |
| 7 | $3003$ | ADD $1000,1$ | $13$ | $3$ | $10$ |
| 8 | $3004$ | DEC1 $1$ | $13$ | $2$ | $11$ |
| 9 | $3005$ | J1P $3003$ | $13$ | $2$ | $12$ |
| 10 | $3003$ | ADD $1000,1$ | $6$ | $2$ | $14$ |
| 11 | $3004$ | DEC1 $1$ | $6$ | $1$ | $15$ |
| 12 | $3005$ | J1P $3003$ | $6$ | $1$ | $16$ |
| 13 | $3003$ | ADD $1000,1$ | $10$ | $1$ | $18$ |
| 14 | $3004$ | DEC1 $1$ | $10$ | $0$ | $19$ |
| 15 | $3005$ | J1P $3003$ | $10$ | $0$ | $20$ |
| 16 | $3006$ | STA $1999$ | $10$ | $0$ | $22$ |
| 17 | $3007$ | HLT | $10$ | $0$ | $23$ |

The sum is $10$ and the clock is $23 = 4 \cdot 4 + 7$. At the cell $3003$ the invariant reads: I1 $= 4$, A $= 0$; I1 $= 3$, A $= 3$; I1 $= 2$, A $= 13$; I1 $= 1$, A $= 6$. In each case A is the sum $x_{k+1} + \dots + x_n$ for $k = $ I1.

**Example P7.3.64 (a table that overflows).** The table has $n = 2$, $x_1 = 1073741823$ and $x_2 = 1$. The hypothesis $|x_1| + |x_2| < b^5$ fails. The program reads $x_2$, then $x_1$, and the second ADD gives the true sum $1073741824 = b^5$. A becomes $+0$, OV goes on, and the time is $15 = 4 \cdot 2 + 7$ as before. The theorem on the time does not need the hypothesis on the sum, but the theorem on the value does.

**Program P7.3.65 (D, the count of decimal digits).** The cell $1000$ holds a word $n$ with any sign, and the cell $1001$ holds $+10$. The program D puts in the cell $1002$ the number $d$ of decimal digits of $|n|$, with $d = 1$ for $n = 0$.

| cell | instruction | time | note |
|---|---|---|---|
| $3000$ | ENTA $0$ | $1$ | A $\leftarrow 0$ |
| $3001$ | LDX $1000$ | $2$ | X $\leftarrow n$ |
| $3002$ | ENT2 $0$ | $1$ | I2 $\leftarrow 0$, the count |
| $3003$ | DIV $1001$ | $12$ | A $\leftarrow \lfloor$ X $/ 10 \rfloor$, X $\leftarrow$ X $\bmod 10$ |
| $3004$ | INC2 $1$ | $1$ | I2 $\leftarrow$ I2 $+ 1$ |
| $3005$ | SRAX $5$ | $2$ | the quotient moves from A to X, A $\leftarrow 0$ |
| $3006$ | JXP $3003$ | $1$ | if X $> 0$ go to $3003$ |
| $3007$ | ST2 $1002$ | $2$ | the count goes to the cell $1002$ |
| $3008$ | HLT | $1$ | |

Registers: the pair A X is the ten byte number that DIV divides. At the head of the loop A is $0$ and X holds the part of $|n|$ that is not yet divided. I2 is the count. The instruction DIV divides a number of ten bytes by $10$. The number is $|a|\,b^5 + |x|$ with $a = 0$, so it is $|x|$, and the sign of X is not used. The instruction SRAX $5$ moves five bytes to the right in the row A X, so that the five bytes of A pass to X, and the five bytes of X, which hold the remainder, leave the row.

**Theorem P7.3.66 (correctness and time of D).** Let $n$ be a word and let $d$ be the number of decimal digits of $|n|$ for $|n| \ge 1$ and $d = 1$ for $n = 0$. After D halts, the cell $1002$ holds $d$ and the time is $16 d + 7$ units.

*Proof.* Put $m = |n|$. The *invariant* at the cell $3003$ after $j$ passes is: A $= +0$, I2 $= j$, and X has the magnitude $\lfloor m / 10^j \rfloor$ with the sign plus, for $j \ge 1$, and X $= n$ for $j = 0$. At the first arrival $j = 0$ and the magnitude of X is $m = \lfloor m / 10^0 \rfloor$. A pass does this. The dividend is $|0|\,b^5 + |x| = \lfloor m / 10^j \rfloor =: N$. The divisor is $10 > 0 = |a|$, so there is no overflow. DIV gives A $= \lfloor N / 10 \rfloor = \lfloor m / 10^{j+1} \rfloor$ with the sign plus, and X the remainder. INC2 gives I2 $= j + 1$. SRAX $5$ moves the quotient to X and puts $0$ in A, with the signs plus. The invariant holds for $j + 1$. JXP jumps when X $> 0$, that is when $\lfloor m / 10^{j+1} \rfloor > 0$, and then the loop goes on.

The loop ends after the first $j \ge 1$ with $\lfloor m / 10^j \rfloor = 0$, that is $10^j > m$. For $m \ge 1$ the least such $j$ is the number of digits $d$ of $m$, because $m$ has $d$ digits exactly when $10^{d-1} \le m < 10^d$. For $m = 0$ the first pass gives X $= 0$, so $j = 1 = d$. The variant is the magnitude of X: it falls strictly in each pass, since $\lfloor N / 10 \rfloor < N$ for $N \ge 1$, and the loop ends at $0$. At the end ST2 stores $d$.

Frequencies: the cells $3003$ to $3006$ run $d$ times each and the other cells once. The time is $1 + 2 + 1 + d(12 + 1 + 2 + 1) + 2 + 1 = 16 d + 7$. $\square$

Lean: the project has no theorem on this program. The model has `TAOCP.MIX.Word.div`, `TAOCP.MIX.Word.shiftRightAX` and `TAOCP.MIX.Word.pair` that the proof uses.

**Example P7.3.67 (a trace of D).** Take $n = 805$, so $d = 3$ and the time is $16 \cdot 3 + 7 = 55$.

| step | cell | instruction | A | X | I2 | clock |
|---|---|---|---|---|---|---|
| 1 | $3000$ | ENTA $0$ | $0$ | $0$ | $0$ | $1$ |
| 2 | $3001$ | LDX $1000$ | $0$ | $805$ | $0$ | $3$ |
| 3 | $3002$ | ENT2 $0$ | $0$ | $805$ | $0$ | $4$ |
| 4 | $3003$ | DIV $1001$ | $80$ | $5$ | $0$ | $16$ |
| 5 | $3004$ | INC2 $1$ | $80$ | $5$ | $1$ | $17$ |
| 6 | $3005$ | SRAX $5$ | $0$ | $80$ | $1$ | $19$ |
| 7 | $3006$ | JXP $3003$ | $0$ | $80$ | $1$ | $20$ |
| 8 | $3003$ | DIV $1001$ | $8$ | $0$ | $1$ | $32$ |
| 9 | $3004$ | INC2 $1$ | $8$ | $0$ | $2$ | $33$ |
| 10 | $3005$ | SRAX $5$ | $0$ | $8$ | $2$ | $35$ |
| 11 | $3006$ | JXP $3003$ | $0$ | $8$ | $2$ | $36$ |
| 12 | $3003$ | DIV $1001$ | $0$ | $8$ | $2$ | $48$ |
| 13 | $3004$ | INC2 $1$ | $0$ | $8$ | $3$ | $49$ |
| 14 | $3005$ | SRAX $5$ | $0$ | $0$ | $3$ | $51$ |
| 15 | $3006$ | JXP $3003$ | $0$ | $0$ | $3$ | $52$ |
| 16 | $3007$ | ST2 $1002$ | $0$ | $0$ | $3$ | $54$ |
| 17 | $3008$ | HLT | $0$ | $0$ | $3$ | $55$ |

The cell $1002$ holds $3$, the number of digits of $805$. The pass of the steps 4 to 7 leaves X $= 80 = \lfloor 805 / 10 \rfloor$, the steps 8 to 11 leave $8$, and the steps 12 to 15 leave $0$.

**Example P7.3.68 (other inputs).** For $n = 0$ the loop runs once and $d = 1$, time $23$. For $n = 9$ the time is $23$. For $n = 10$ and $n = 99$ the time is $39$. For $n = 100$ the time is $55$. For $n = -805$ the result and the time are the same as for $805$. The largest word $1073741823$ has $10$ digits and takes $167$ units.

**Program P7.3.69 (C, a copy of a block).** The cells $1000$ to $1006$ hold seven words. The program C copies them to the cells $2000$ to $2006$ by one MOVE.

| cell | instruction | time | note |
|---|---|---|---|
| $3000$ | ENT1 $2000$ | $1$ | I1 $\leftarrow 2000$ |
| $3001$ | MOVE $1000(7)$ | $15$ | copy $7$ words to the cells from I1 |
| $3002$ | HLT | $1$ | |

**Theorem P7.3.70 (correctness and time of C).** After C halts the cells $2000 + k$ hold the old contents of the cells $1000 + k$ for $0 \le k < 7$, I1 $= 2007$ and the time is $17$. For a block of $n \le 63$ words the same program with MOVE $1000(n)$ takes $2n + 3$ units.

*Proof.* The blocks $1000, \dots, 1006$ and $2000, \dots, 2006$ are disjoint, so by the theorem of MOVE in the last section each new cell holds the old contents of its source, and the sources are not changed. I1 grows by $7$ to $2007$. The time is $1 + (1 + 2 \cdot 7) + 1 = 17$. For $n$ words it is $1 + (1 + 2n) + 1 = 2n + 3$. $\square$

**Program P7.3.71 (L, the same copy by a loop).** The program L copies $n \ge 1$ words with a loop that runs from the top of the block to the bottom.

| cell | instruction | time | note |
|---|---|---|---|
| $3000$ | ENT1 $n$ | $1$ | I1 $\leftarrow n$ |
| $3001$ | LDA $999,1$ | $2$ | A $\leftarrow$ the word at $999 + $ I1 |
| $3002$ | STA $1999,1$ | $2$ | store it at $1999 + $ I1 |
| $3003$ | DEC1 $1$ | $1$ | |
| $3004$ | J1P $3001$ | $1$ | |
| $3005$ | HLT | $1$ | |

**Theorem P7.3.72 (time of L, and the comparison).** The program L copies the cells $1000, \dots, 999 + n$ to $2000, \dots, 1999 + n$ and takes $6n + 2$ units. The program C takes $2n + 3$ units. So $6n + 2 - (2n + 3) = 4n - 1$, and C is faster for each $n \ge 1$, and it uses three cells of code against six.

*Proof.* At I1 $= k$ the loop copies the cell $999 + k$ to the cell $1999 + k$. The values $k = n, n - 1, \dots, 1$ cover the $n$ cells of the block. The cells $3001$ to $3004$ run $n$ times, with the time $2 + 2 + 1 + 1 = 6$ each, and ENT1 and HLT run once. The time is $6n + 2$. $\square$

**Example P7.3.73 (the times for $n = 7$).** C takes $17$ units and L takes $44$. The difference is $27 = 4 \cdot 7 - 1$. For $n = 63$, the largest block of one MOVE with $b = 64$, C takes $129$ and L takes $380$.

**Example P7.3.74 (a trace of C).** The state after each step is:

| step | cell | instruction | I1 | clock |
|---|---|---|---|---|
| 1 | $3000$ | ENT1 $2000$ | $2000$ | $1$ |
| 2 | $3001$ | MOVE $1000(7)$ | $2007$ | $16$ |
| 3 | $3002$ | HLT | $2007$ | $17$ |

### Examples

**A program that loops on a count.** The loop of S has the same shape as the loop of the sum program of the project, `TAOCP.MIX.Examples.sumProgram`: load a count, run a body, decrement, test with J1P. In the project the body adds one of three cells and takes $4u$ per round, and the whole run takes $17u$. The formula $4n + 7$ at $n = 3$ gives $19$. The project program has ENT1 in place of LD1 and has no J1Z, so it is $2u$ shorter. The reader should compare the two listings cell by cell.

**The cost of overflow.** In S an overflow costs no time. The flag is only a record. A program that must detect overflow can run JOV after the loop. That adds the time $1$ if no overflow occurred.

### Exercises

1. [10] Give the time of S for a table of $5$ words and for a table of $50$ words.
2. [15] Run S by hand for $n = 2$ and the table $6, -1$. Give the state after each step and the time.
3. [M20] Show that if the table of S has $n = 2$ words $1073741823$ and $1$, then OV is on at the end and A $= +0$. What is A for the table $-1073741823, -2$?
4. [15] Run D for $n = 1073741823$. How many passes, and what time?
5. [20] Change the cell $1001$ of D to $+2$. What does D compute now, and what is its time for $n = 1000$?
6. [M22] Show that D never faults and never sets OV for any $n$ with $|n| < b^5$ and the cell $1001$ equal to $+10$.
7. [15] Give the times of C and of L for $n = 20$.
8. [M25] Let the source block start at $M = 1000$ and the destination block at $d = M + s$, and change the address of the STA of L to $d - 1$. Find all the values of $s$ for which L copies a block of $n \ge 1$ words correctly, and compare with the values of $s$ for which MOVE is correct.
9. [M22] Write a version of S that reads the table from $x_1$ to $x_n$, with I1 running from $-n$ to $-1$ and the address $1000 + n + 1$. The number $n \ge 1$ is known when the program is written. Give its time and say what goes wrong for $n = 0$.
10. [25] In D replace SRAX $5$ by a store of A in the cell $1003$, a load of X from this cell and ENTA $0$. Give the new time per pass and the new total.

### Lean

The loop sum is `TAOCP.MIX.Examples.sumProgram`, with a `decide` check of its result and its time $17u$. The theorem that proves a program of this kind, with the invariant and the time as a formula, is `TAOCP.MIX.MaxExample.maxSpec` of chapter 12. The project has no theorem for the programs S, D, C and L. A reader who wants to run them in Lean can write the cells with `TAOCP.MIX.Instr.mk'` and `TAOCP.MIX.Word.ofInt`, put them in a `TAOCP.MIX.Program` and run it with `TAOCP.MIX.Program.run`.

### Notes and history

The sum of a table, the count of the digits of a number and the block copy are standard first programs on every machine. The count of the digits by repeated division by $10$ costs most in the DIV, which takes $12u$ out of the $16u$ of a pass. A program that must be fast for numbers of ten digits would use a table of powers of ten instead. The comparison of MOVE with a loop shows a trade that the designer of the machine made: MOVE uses $2u$ for each word and a loop uses $6u$, since the loop pays for the count and the test.
