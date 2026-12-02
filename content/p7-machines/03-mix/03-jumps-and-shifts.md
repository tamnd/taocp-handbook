---
title: Jumps, shifts, MOVE and conversion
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
## Jumps, shifts, MOVE and conversion

### Statement

The groups of the last section leave the counter $p$ to run on by one, so a program built from them alone runs straight through. Choice and repetition need instructions that change $p$. This section covers them, then the shifts, the block copy, and the two instructions that convert between a number and its decimal characters.

**Definition P7.3.40 (jump).** A *jump* with the target $M$ replaces $p$ by $M$, when its condition holds. When the jump is taken, the register J gets the address of the instruction that would have run next, that is the old $p + 1$, with the sign plus. The instruction JSJ is the exception: it jumps and leaves J as it is. The conditions are these.

| instruction | $C$ | $F$ | the jump is taken when |
|---|---|---|---|
| JMP | $39$ | $0$ | always |
| JSJ | $39$ | $1$ | always, J unchanged |
| JOV | $39$ | $2$ | OV is on, and then OV goes off |
| JNOV | $39$ | $3$ | OV is off, and if OV is on it goes off |
| JL, JE, JG | $39$ | $4, 5, 6$ | CI is less, equal, greater |
| JGE, JNE, JLE | $39$ | $7, 8, 9$ | CI is not less, not equal, not greater |
| JAN, JAZ, JAP, JANN, JANZ, JANP | $40$ | $0$ to $5$ | the value of A is $<0$, $=0$, $>0$, $\ge 0$, $\ne 0$, $\le 0$ |
| the same for I1 to I6 and X | $41$ to $47$ | $0$ to $5$ | the same test on that register |

The target must be a cell from $0$ to $3999$, or the model stops with the fault *address*.

Lean: `TAOCP.MIX.State.jump` (with the flag that says whether J is saved), `TAOCP.MIX.State.jumpIf`, `TAOCP.MIX.State.execJump` for $C = 39$ and `TAOCP.MIX.State.execRegJump` for the registers.

**Example P7.3.41.** The instruction JMP $3500$ in the cell $3020$ sets $p = 3500$ and J $= +\,|\,47\,|\,13$, since $3021 = 47 \cdot 64 + 13$. The instruction JSJ $3500$ in the same cell sets $p = 3500$ and leaves J as it was.

**Example P7.3.42.** A holds $-0$ and I1 holds $-5$. JAZ jumps and JAN does not, because the value of A is $0$. JANN jumps, since $0 \ge 0$. J1N jumps, since the value of I1 is $-5 < 0$, and J1NN does not.

**Theorem P7.3.43 (the toggle after JOV and JNOV).** After JOV or JNOV the toggle OV is off, whether or not the jump was taken.

*Proof.* Case JOV. If OV was on, the instruction switches it off and jumps. If OV was off, it stays off and no jump occurs. Case JNOV. If OV was on, the instruction switches it off and does not jump. If OV was off, it stays off and the jump occurs. In the four cases OV is off at the end. $\square$

Lean: the cases are in `TAOCP.MIX.State.execJump`. The project states no theorem on this.

**Example P7.3.44.** A program adds two words with ADD and then runs JOV Fix. In a run with overflow, OV is on, the jump goes to Fix and OV is off there. A second JOV later does not jump, since the toggle is off now.

**Theorem P7.3.45 (complementary jumps).** In each of the pairs (JL, JGE), (JE, JNE), (JG, JLE), and (JAN, JANN), (JAZ, JANZ), (JAP, JANP) for each register, exactly one of the two instructions jumps. So if the instruction JGE T is followed by JL T on the same CI, the second always jumps after a first that did not.

*Proof.* Each test names a set of the three states of the indicator, and the two tests of a pair name complementary sets. The comparison indicator holds exactly one of *less*, *equal*, *greater*. The first of a pair jumps for one case or two cases, and the second for the other cases. The same holds for the sign of a value: it is $<0$, $=0$ or $>0$. $\square$

**Example P7.3.46.** CI is *equal*. JL does not jump and JGE jumps. JE jumps and JNE does not. JG does not jump and JLE jumps. Exactly one of each pair.

**Definition P7.3.47 (shifts).** The instructions with $C = 6$ move the bytes of A, or of A and X as a row of ten bytes, by $M$ places. The signs do not move. $M$ must not be negative, or the model stops with the fault *shift*.

| instruction | $F$ | the bytes move |
|---|---|---|
| SLA | $0$ | A left $M$ places, zeros enter on the right |
| SRA | $1$ | A right $M$ places, zeros enter on the left |
| SLAX | $2$ | the row A X left $M$ places |
| SRAX | $3$ | the row A X right $M$ places |
| SLC | $4$ | the row A X turns left $M \bmod 10$ places |
| SRC | $5$ | the row A X turns right $M \bmod 10$ places |

A byte that leaves the row is lost, except in the rotations.

Lean: `TAOCP.MIX.Word.shiftLeftA`, `TAOCP.MIX.Word.shiftRightA`, `TAOCP.MIX.Word.shiftLeftAX`, `TAOCP.MIX.Word.shiftRightAX`, `TAOCP.MIX.Word.rotateLeftAX`, `TAOCP.MIX.Word.rotateRightAX` and `TAOCP.MIX.State.execShift`.

**Theorem P7.3.48 (shifts are arithmetic).** Let $m$ be the magnitude of A and $N = m\,b^5 + m_X$ the magnitude of the row A X. SLA by $k$ gives the magnitude $m\,b^k \bmod b^5$. SRA by $k$ gives $\lfloor m / b^k \rfloor$. SLAX by $k$ gives $N b^k \bmod b^{10}$. SRAX by $k$ gives $\lfloor N / b^k \rfloor$. SLC by $k$ with $r = k \bmod 10$ gives $(N b^r \bmod b^{10}) + \lfloor N / b^{10-r} \rfloor$.

*Proof.* A shift is a multiplication or a division by a power of $b$. In radix $b$ a left shift by $k$ places is the product with $b^k$, and the places that pass the left end are the digits of the multiple of $b^5$, or of $b^{10}$, that the remainder removes. A right shift by $k$ places drops the $k$ low digits, which is the floor of the quotient by $b^k$. For the turn, write $N$ as the row $n_1 n_2 \dots n_{10}$. The number $N b^r \bmod b^{10}$ is the row $n_{r+1} \dots n_{10} 0 \dots 0$ with $r$ zeros, and $\lfloor N / b^{10-r} \rfloor$ is the row $n_1 \dots n_r$ as a number, which is below $b^r$. The sum is the row $n_{r+1} \dots n_{10} n_1 \dots n_r$. $\square$

**Example P7.3.49.** Each of the shifts below starts from the same row, and the signs stay where they are. Take $b = 64$ and the row A X $= (+\,|\,3\,|\,1\,|\,4\,|\,1\,|\,5\,|)\,(-\,|\,9\,|\,2\,|\,6\,|\,5\,|\,3\,|)$. SLAX $2$ gives $(+\,|\,4\,|\,1\,|\,5\,|\,9\,|\,2\,|)\,(-\,|\,6\,|\,5\,|\,3\,|\,0\,|\,0\,|)$. SRAX $3$ gives $(+\,|\,0\,|\,0\,|\,0\,|\,3\,|\,1\,|)\,(-\,|\,4\,|\,1\,|\,5\,|\,9\,|\,2\,|)$. SLC $4$ gives $(+\,|\,5\,|\,9\,|\,2\,|\,6\,|\,5\,|)\,(-\,|\,3\,|\,3\,|\,1\,|\,4\,|\,1\,|)$. SLA $1$ on A alone gives $+\,|\,1\,|\,4\,|\,1\,|\,5\,|\,0$ and SRA $2$ on A alone gives $+\,|\,0\,|\,0\,|\,3\,|\,1\,|\,4$.

**Theorem P7.3.50 (rotations).** SLC by $10$ is the identity. SRC by $k$ equals SLC by $10 - (k \bmod 10)$. If SLC by $k$ is followed by SRC by $k$, the row is the same as before.

*Proof.* The first claim is the case $r = 0$ of the formula, since $N b^0 \bmod b^{10} = N$ and $\lfloor N / b^{10} \rfloor = 0$. The second claim is the definition of the turn to the right. For the third claim, SLC by $k$ moves the first $r$ bytes to the end, and SRC by $k$ moves the last $r$ bytes back to the front. $\square$

**Example P7.3.51.** The row $3\,1\,4\,1\,5\,9\,2\,6\,5\,3$ under SRC $4$ gives $2\,6\,5\,3\,3\,1\,4\,1\,5\,9$, the same as SLC $6$. The time of each shift is $2u$ and does not depend on $M$.

MOVE copies a block in one instruction, and the order of its single steps decides what happens when source and destination overlap.

**Definition P7.3.52 (MOVE).** The instruction MOVE $M(F)$ copies $F$ words, one after the other, from the cells $M, M + 1, \dots$ to the cells $d, d + 1, \dots$, where $d$ is the value of I1 when the instruction starts. After the copy I1 holds $d + F$. The byte $F$ is a number from $0$ to $b - 1$, not a field specification. The time is $1 + 2F$ units.

Lean: `TAOCP.MIX.State.moveWords` copies the words one at a time, and `TAOCP.MIX.State.execMove` adds $F$ to I1. The time is `TAOCP.MIX.Instr.time_move`.

**Theorem P7.3.53 (MOVE on blocks that do not overlap or that overlap on the safe side).** Let $s = d - M$. If $s \le 0$ or $s \ge F$, then after MOVE the cell $d + k$ holds the old contents of the cell $M + k$ for $0 \le k < F$.

*Proof.* The question is whether a step reads a cell that an earlier step has written. If $s \ge F$ the blocks are disjoint, and no write changes a cell that a later step reads. If $s = 0$ nothing changes. Let $s < 0$. At step $k$ the cell $M + k$ is read. It could have been written by a step $j$ with $d + j = M + k$, that is $j = k - s > k$. This step has not run yet, so the cell holds its old contents. $\square$

**Theorem P7.3.54 (MOVE with an overlap, the smear).** If $0 < s < F$, then after MOVE the cell $d + k$ holds the old contents of the cell $M + (k \bmod s)$ for $0 \le k < F$.

*Proof.* After the first $s$ steps every step reads a cell that an earlier step has written, so the first $s$ words repeat. The proof is a strong induction on $k$. For $k < s$ the cell $M + k$ has not been written, since the steps before $k$ write the cells $d, \dots, d + k - 1$, which start at $M + s > M + k$. So step $k$ copies the old contents of $M + k$, and $k \bmod s = k$. For $k \ge s$ the cell $M + k = d + (k - s)$ was written at step $k - s$, and the step $k$ reads it after that. By the hypothesis that holds for $k - s$, this cell holds the old contents of $M + ((k - s) \bmod s) = M + (k \bmod s)$. The step $k$ copies it. $\square$

**Example P7.3.55.** The cells $1000$ to $1004$ hold $1, 2, 3, 4, 5$. With I1 $= 1001$ the instruction MOVE $1000(3)$ has $s = 1$, $F = 3$. Every new cell holds the old contents of the cell $1000$ since $k \bmod 1 = 0$. The cells become $1, 1, 1, 1, 5$ and I1 becomes $1004$. The time is $1 + 6 = 7$. With I1 $= 999$ the same instruction has $s = -1$ and gives the cells $999$ to $1004$ as $1, 2, 3, 3, 4, 5$, a correct copy.

Numbers are kept in radix $b$ and printed in radix $10$, and NUM and CHAR convert between the two.

**Definition P7.3.56 (NUM and CHAR).** The instruction NUM ($C = 5$, $F = 0$) reads the ten bytes of A X as ten decimal digits, each byte counting as its value modulo $10$, and it puts the number of these digits in A, with the sign of A. If the number is at least $b^5$, OV goes on and A holds the number modulo $b^5$. The instruction CHAR ($F = 1$) takes the magnitude of A as a number with ten decimal digits and puts the character code $30 + d$ of each digit $d$ in a byte: the first five in A and the last five in X. The signs stay. Each takes $10u$.

Lean: `TAOCP.MIX.Word.num`, `TAOCP.MIX.Word.numeric` (the number that the bytes spell), `TAOCP.MIX.Word.char` and `TAOCP.MIX.charOf` (the character code $30 + d \bmod 10$ of a digit).

**Example P7.3.57.** A holds $+83939271$. CHAR writes the ten digits $0083939271$, so A $= +\,|\,30\,|\,30\,|\,38\,|\,33\,|\,39\,|$ and X $= +\,|\,33\,|\,39\,|\,32\,|\,37\,|\,31\,|$. NUM on these gives the digits $0, 0, 8, 3, 9, 3, 9, 2, 7, 1$ back, since $30 \bmod 10 = 0$ and $38 \bmod 10 = 8$, and so on, and the number $83939271$ in A.

**Theorem P7.3.58 (NUM undoes CHAR).** For each value of A, NUM run after CHAR gives A the same magnitude and the same sign, and OV is not set.

*Proof.* Ten decimal digits are enough for every word. The magnitude $m$ of A is below $b^5 \le 100^5 = 10^{10}$, so CHAR writes its ten decimal digits $d_1 \dots d_{10}$ with leading zeros. The code of $d_i$ is $30 + d_i$, and $(30 + d_i) \bmod 10 = d_i$. NUM reads these digits and forms $\sum d_i 10^{10-i} = m$. Since $m < b^5$, there is no overflow. The sign of A stays through both. $\square$

**Definition P7.3.59 (input and output).** The instructions IN, OUT, IOC, JBUS and JRED ($C = 34$ to $38$) work with the devices numbered from $0$ to $20$: tapes, disks, a card reader, a card punch, a printer and others. Each device has a block of fixed size, for example $100$ words for a tape and $24$ words for the printer. The time of an instruction is $1u$, and the device works in parallel with the program. A later instruction on the same device waits until it is free. The model of the project does not run these instructions and stops with the fault *io*.

Lean: `TAOCP.MIX.Fault.io`, the reason of the stop in `TAOCP.MIX.State.exec` for $C = 34$ to $38$.

**Example P7.3.60.** A program that writes a line of the printer takes the time of its own instructions only, if it starts the next instruction at once. If a second OUT to the printer comes before the first is finished, it waits. The wait is not in the time table.

### Examples

**A count loop.** The two instructions ENT1 $10$ and then a loop of DEC1 $1$ and J1P $L$, where $L$ is the cell of the DEC1, run ENT1 once and the pair ten times. The time is $1 + 10(1 + 1) = 21$ units. The last J1P does not jump, since I1 is $0$. The register J holds the address after the last J1P that jumped, which is the address of the cell after J1P.

**Shifts as multiplication.** A holds $+5$. SLA $2$ gives $5 \cdot 64^2 = 20480$. SLA $5$ gives $5 \cdot 64^5 \bmod 64^5 = 0$, so the value $5$ is lost with no sign of it in OV. Shifts do not set OV. A program that needs to know must test.

**MOVE as a fill.** The cell $1000$ holds a word $w$ and the cells $1001$ to $1060$ are free. Put I1 $= 1001$ and run MOVE $1000(60)$. Here $s = 1$, so every new cell holds $w$. The time is $1 + 120 = 121$ for a fill of $60$ cells, two units for each cell and one for the call.

### Exercises

Exercises 1 to 5, 8, 10 and 12 trace jumps, shifts, MOVE and CHAR on concrete data, and Exercise 9 asks for a program. Exercises 6, 7 and 11 prove properties of shifts and of the conversion pair.

1. [10] The instruction JMP in the cell $3020$ jumps to $3500$. What do $p$ and J hold afterwards for $b = 64$?
2. [10] A holds $-0$. Which of JAN, JAZ, JAP, JANN, JANZ and JANP jump?
3. [15] OV is on. The instruction JNOV $T$ is run twice in a row at the same cell. Describe the two runs.
4. [15] A holds $+\,|\,5\,|\,6\,|\,7\,|\,8\,|\,9$. Give A after SLA $2$ and after SRA $3$, each from the original A.
5. [15] The row A X is $(+\,|\,1\,|\,2\,|\,3\,|\,4\,|\,5\,|)\,(+\,|\,6\,|\,7\,|\,8\,|\,9\,|\,10\,|)$ with the bytes $1$ to $10$ in this order. Give the row after SRC $3$.
6. [M20] Show that SLA by $k$ followed by SRA by $k$ gives the magnitude $m \bmod b^{5-k}$ for $0 \le k \le 5$.
7. [M20] Show that SRC by $k$ equals SLC by $10 - (k \bmod 10)$ for $k$ not a multiple of $10$, and that both are the identity when $k$ is a multiple of $10$.
8. [15] The cells $1000$ to $1005$ hold the words $a, b, c, d, e, f$ and I1 $= 1002$. Run MOVE $1000(4)$. Give the six cells, I1 and the time.
9. [20] Write a MIX fragment that fills the $60$ cells $2001$ to $2060$ with the word in the cell $2000$, and give its time.
10. [15] CHAR is run with A $= +1000$. Give A and X, and the time.
11. [M20] Explain why NUM run after CHAR gives back the magnitude of A. Give an example of A and X for which CHAR run after NUM does not give back the bytes of A and X.
12. [M22] A loop has the instruction pair DEC1 $1$, J1P $L$ and the loop body takes $T$ units. Show that a run with I1 $= n \ge 1$ at the start of the loop takes $n(T + 2)$ units.

### Lean

The Lean model defines the jumps, the shifts and rotations, MOVE as a copy word by word, and NUM and CHAR, and it checks shifts and MOVE on small data by computation. The theorems on the toggle, on the overlap of MOVE and on NUM as the inverse of CHAR are not proved in Lean, and the input and output instructions are not run.

### Notes and history

The jump that saves the return address in a register, and the shifts and rotations on a row of bytes, were common on the machines of the time. MOVE is a block copy in one instruction. The smear of an overlapping MOVE follows from copying word by word, and a program can use it to fill a block, as the example shows.
