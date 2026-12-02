---
title: Input and output
follows: "1.4.4"
nodes: [1.4.4-def-buffer, 1.4.4-thm-factor-two, 1.4.4-thm-circle, 1.4.4-thm-two-buffers, 1.4.4-(1), 1.4.4-(2), 1.4.4-(3), 1.4.4-(4), 1.4.4-(5), 1.4.4-(6), Algorithm 1.4.4A, Algorithm 1.4.4R, Algorithm 1.4.4B, Program 1.4.4A, Program 1.4.4R, Program 1.4.4B]
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2, C1.1.4.1, C1.1.4.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Input and output

### Overview

An input or output unit is slow. A block of a tape takes thousands of u to move, and a program that does nothing else during this time wastes most of the machine. The instructions IN and OUT only start a transfer: the processor goes on while the unit moves the block, and the program may not touch the memory area of the block until the transfer is over. Section 1.4.4 is about using that freedom.

The methods build on each other. The plain method starts a read and waits. A second area lets the next block be read while the program works on the last one, but the block must be copied from the second area to the work area. Buffer swapping removes the copy: the program works in the area that was read, and the next read goes into the other one. The circle of buffers generalizes this to any number $N$ of areas. It rests on two small actions of the program, ASSIGN and RELEASE, and on a short service routine that starts the transfers. The same algorithm serves for input and for output, and only the starting value of one counter differs.

All the formulas rest on one model of a unit. A transfer of one block takes $T$ u from its start. The instruction IN or OUT takes $1$ u of the processor and starts the transfer; if the unit is still busy with an earlier transfer when it runs, the processor waits until the unit is ready and then starts the new one. The instruction JBUS jumps if the unit is busy when the instruction starts, and JRED jumps if it is ready; each takes $1$ u. Every time quoted below is the time of a run on a simulator of MIX with this model of the units.

### The ideas

Start with the cost of waiting. After the pair of instructions that starts a read and waits for it, the unit is idle during the work of the program, and the processor is idle during the transfer, so the time of a block is the sum of the two. A second area removes the sum: if the next read is started before the work on the present block, transfer and work run in parallel, and the time of a block is about the longer of the two.

Overlap alone is not enough if the block has to be moved afterwards. The method that copies the block from the second area to a work area keeps the unit idle during the copy, which is why swapping the roles of the two areas is better: the processor uses an index register to say which area is the present one, and nothing is copied. Reading the block word by word then needs a test for the end of the block. A value that cannot be data, put after the last word, makes this test one comparison per word.

With more than two areas the bookkeeping must be organized, and it can be reduced to two actions. Between ASSIGN and RELEASE the program holds one buffer, the current one; outside this window it holds none, so the buffering routine is free to use all the others. It helps to think of each buffer as having one of three colours. A buffer is green when the program can take it by ASSIGN, yellow while the program has it, and red from RELEASE until its transfer is over and the unit has made it green again. Two pointers run around the circle in one direction: TAKE at the next green buffer for the program, and FILL at the next red buffer for the unit.

One counter is enough to keep the two pointers apart. The number $n$ of red buffers tells whether the program is too far ahead of the unit, and whether the unit is too far ahead of the program. Input starts with $n = N$, since all buffers wait to be filled, and output starts with $n = 0$, since none has anything to write.

Finally the unit needs someone to start its transfers. The program puts the instruction JRED SERVE(U) in its code at short intervals. Each time the unit is ready, the service routine notes the end of the last transfer and starts the next one if a buffer waits. The program and the service routine share only the count of red buffers and one flag, and that is why the proofs below can be short.

### Definitions, results and proofs

The methods of the section all use areas of memory that stand between the program and a unit, so the first step is to say what such an area is and what a circle of them is.

**Definition C1.1.4.4.1 (buffer, buffering and circle of buffers, TAOCP Section 1.4.4).** A buffer is an area of memory that holds the words of one block that goes to or comes from an input or output unit. Buffering is the use of buffers so that the transfer of a block and the work of the program on other data go on at the same time. A circle of buffers is a set of $N$ buffers in a cyclic order, in which each buffer has a next buffer and the next of the last is the first.

Node: 1.4.4-def-buffer · Lean: not yet stated

Here the word buffer means a memory area of the program, not the part of a device that holds data on the way. The circle needs no more than the next relation. One way to keep it is a word after each buffer that holds the address of the next one, so that the step from one buffer to the next is one load.

Take $N = 3$ areas at the addresses $1000$, $1011$ and $1022$, each of 10 words, and put the words $1011$, $1022$ and $1000$ in the cells $1010$, $1021$ and $1032$. Starting at $1000$, the loads of the word after the buffer give $1011$, $1022$, $1000$ and so on. The set is a circle of three buffers, and a program that uses it needs no multiplication and no test for the end of the memory.

*Proof that the example is a circle.* Each of the three areas has a next buffer, since the cells $1010$, $1021$ and $1032$ hold the addresses of the other areas in the order $1011$, $1022$, $1000$. The relation is a single cycle of length $3$, since the sequence $1000 \to 1011 \to 1022 \to 1000$ visits each area once before it returns. $\square$

With buffers defined, the simplest way to read is to start the transfer and wait for it.

**Plain input (equation (1) of the section, TAOCP Section 1.4.4).** The pair of instructions IN BUF(U) and JBUS *(U) reads the next block of the unit U into the area BUF and then waits, in a loop of one instruction, until the unit is ready. After the pair, the words of BUF are the block and the program may use them.

Node: 1.4.4-(1) · Lean: not yet stated

The instruction IN only starts the transfer, so the area BUF holds the block only when the transfer is over. The instruction JBUS *(U) jumps to itself while the unit is busy, which holds the program until the unit is ready. Another I/O instruction for the same unit would also do for the wait, but then it must be an instruction that the program needs anyway.

For a number, let U be a unit with $T = 1000$. A loop reads 6 blocks of 100 words with this pair, and then works on the block with a loop of 100 passes of two instructions, DEC2 and J2P. Between two reads the program runs ENT2 (1 u), the 100 passes ($200$ u) and DEC3 with J3P ($2$ u), so $C_0 = 203$ u. The simulator gives the time $1204$ u from one IN to the next, in each of the 5 later blocks. The proof shows that this is $T + 1 + C_0$, not $T + C_0$.

*Proof.* Let the IN start at time $s$. It takes $1$ u, and the transfer ends at $s + T$. The first JBUS starts at $s + 1$. Each JBUS that finds the unit busy takes $1$ u and jumps back to itself, so a JBUS starts at every time from $s + 1$ on. The first one that starts at a time of at least $s + T$ finds the unit ready. Since $s + 1 \le s + T$, this one starts at exactly $s + T$, takes $1$ u and falls through. The work $C_0$ then runs, and the next IN starts at $s + T + 1 + C_0$. The time of a block is $T + 1 + C_0$. For the numbers, $1000 + 1 + 203 = 1204$. $\square$

How much can buffering gain at best? The answer is a bound that holds for every method, and it explains why the later refinements aim at overlap and not at anything more.

**Theorem C1.1.4.4.2 (the limit of the gain of buffering, TAOCP Section 1.4.4).** A program reads $K$ blocks from one unit, a block takes $T$ u to transfer, and the program works $C_0$ u for each block. With plain input, the time per block is $T + C_0$ up to a constant. For every method of buffering the time per block is at least $\max(T, C_0)$. So buffering cannot make a program run in less than half of the time of the plain method, and the gain is exactly a factor of two only if $T = C_0$.

Node: 1.4.4-thm-factor-two · Lean: not yet stated

The unit must do $K$ transfers of $T$ u each, one after another, and the processor must do $K$ pieces of work of $C_0$ u each. Buffering cannot shorten either of these; it can only let the two run in parallel. The plain method has no parallelism, and the best possible method has all of it.

With $T = 1000$ and $C_0 = 203$, the plain method needs $1204$ u per block, and no method of buffering can need less than $1000$ u, so the ratio is below $2$. The factor two is reached only when the two are equal: with $T = C_0 = 500$ the plain method needs $1000$ u and the best method needs $500$ u. In between, the gain is the smaller the more one of the two dominates.

The proof compares two lower bounds with the cost of the plain method.

*Proof.* The unit works on one block at a time, so $K$ transfers need at least $KT$ u, and the processor needs at least $KC_0$ u. The program ends after both are done, so it needs at least $K \max(T, C_0)$ u. The plain method needs $K(T + C_0)$ up to the constant. Since $T + C_0 \le 2\max(T, C_0)$, the ratio of the two is at most $2$. It is $2$ only if $T = C_0$. $\square$

To get near this bound the next read must start before the program has finished with the present block. The first way to do it uses a second area and a copy.

**Reading ahead with a copy (equations (2) and (3) of the section, TAOCP Section 1.4.4).** The first instruction of the program, IN AHEAD(U), starts the read of the first block into a second area AHEAD before the loop. Each pass of the loop then runs ENT1 WORK, JBUS *(U), MOVE AHEAD(F) and IN AHEAD(U), in this order, where F is the number of words of a block. After the MOVE, the area WORK holds the block that the unit has read, and the unit has started to read the block after it.

Node: 1.4.4-(2) · Lean: not yet stated

The read is started before the program has seen the block that it reads, on trust that the block will be needed. This is reading ahead, and it is right only if the end of the input is known by some other sign, for example by a count or a trailer; if a block read for nothing must not be an error, the program must be able to throw it away. The order of the four instructions is forced. The JBUS must come before the MOVE, because the block is not there before it. The IN must come after the MOVE, because the new read would change the second area while the MOVE copies it.

Let a block have $F = 40$ words and $T = 600$, and let the work on a block be a loop of $w = 100$ passes of two instructions after LDA, ADD and STA that add the first word to a sum. The simulator reads 8 blocks whose words are $100k + i$ for the block $k = 1, \ldots, 8$ and the word $i = 0, \ldots, 39$. The sum of the first words is $3600$, which is $100 + 200 + \cdots + 800$, so every block was copied whole and in order. Each block took $682$ u from one IN to the next.

*Proof that the sequence of the instructions is right.* Let the IN of the area AHEAD start at $s$. Until the unit is ready, the area AHEAD is changed by the unit, so the MOVE must not run. The JBUS loop ends only when the unit is ready, so the MOVE runs after the end of the transfer. The next IN comes after the MOVE and overwrites AHEAD only after the copy is complete. The first IN comes before the loop and has no earlier use of the area. By induction the pass $k$ of the loop copies the block $k$. The sum $3600$ confirms it for the run. $\square$

The copy has a price, and the time per block shows where it is paid.

The time from one IN to the next is

$$\max(C, T) + 1 + (1 + 2F),$$

where $C$ is the time from the start of an IN to the start of the next JBUS, counting the IN itself, the work, the loop control and the ENT1. For $F = 40$ this is $\max(C, T) + 82$.

Node: 1.4.4-(3) · Lean: not yet stated

In the formula, the $1$ is the JBUS that finds the unit ready, and $1 + 2F$ is the time of the MOVE. The maximum is the overlap: whichever of the work and the transfer is longer decides.

*Proof of the formula.* The IN starts at $s$, and the first JBUS starts at $s + C$. If $C \ge T$, the unit is ready then, and the JBUS falls through at once. If $C < T$, the JBUS loop runs until the time $s + T$, and the last JBUS starts at $s + T$. In both cases the JBUS that falls through starts at $s + \max(C, T)$, takes $1$ u, and the MOVE follows and takes $1 + 2F$ u. The IN comes right after. $\square$

For the program of the example, with the work of $w$ passes, $C = 2w + 11$. These are the IN ($1$), LDA, ADD and STA ($6$), ENT2 ($1$), the $2w$ of the passes, DEC3 and J3P ($2$) and ENT1 ($1$). The plain method with the same work has $C_0 = 2w + 9$ and takes $T + 1 + C_0$. The table gives the times of one block, measured on the simulator and computed from the two formulas, which agree.

| $T$ | $w$ | plain, $T + 1 + C_0$ | ahead, $\max(C, T) + 82$ |
|---|---|---|---|
| 600 | 10 | 630 | 682 |
| 600 | 100 | 810 | 682 |
| 600 | 400 | 1410 | 893 |
| 30 | 10 | 60 | 113 |

Reading ahead with a copy wins when the work and the transfer are both long: for $T = 600$ and $w = 400$ the saving is $517$ u of $1410$. It loses when the block is short in time. For $T = 600$ and $w = 10$ the plain method wins, because the copy costs $81$ u and the overlap gains only the short work. The copy is the cost on the critical path: the unit is idle during the JBUS and the MOVE, which is $82$ u at the end of each cycle, whereas in the plain method it is idle during the whole work. So the next method keeps the overlap and removes the copy.

**A routine with two swapped buffers (equation (4) of the section, TAOCP Section 1.4.4).** Two areas AREA1 and AREA2 of $F$ words each are each followed by one end word. The end word of an area holds the address of the other area with a minus sign. The data of the unit are never negative, so a negative word can only be an end word. The register I6 holds the address of the next word to read. The subroutine GETW returns the next word in rA. If the word at the address of I6 is negative, the area is used up. The subroutine then waits until the read of the other area is over, starts a read into the area that is used up, moves I6 to the first word of the other area and returns that word.

Node: 1.4.4-(4) · Lean: not yet stated

The code below uses $F = 10$ and the unit $5$.

```text
GETW   STJ  GOUT
       LDA  0,6          the word at the pointer
       JAN  SWAP         a negative word ends the area
       INC6 1
GOUT   JMP  *            return with the word in rA
SWAP   JBUS *(U)         wait for the read of the other area
       IN   -F,6(U)      refill the area that is used up
       LD6N 0,6          I6 = the address of the other area
       LDA  0,6          its first word
       INC6 1
       JMP  GOUT
AREA1  ORIG *+F
       CON  -AREA2
AREA2  ORIG *+F
       CON  -AREA1
```

The program starts with IN AREA1(U), JBUS *(U), IN AREA2(U) and ENT6 AREA1, and it then calls GETW once for each word.

The refill of an area starts at the moment the program leaves it, and the program goes on at once in the other area. The JBUS waits for the read that was started last, which is the read of the other area, so the program never takes a word from an area before its block is complete. The new read changes only the $F$ words of the area and not its end word, so LD6N may read the end word while the read runs. The effect of the subroutine is that a unit with blocks of $F$ words looks like a unit with blocks of one word.

A run reads $60$ words from $6$ blocks whose words are $100k + i$ for $k = 1, \ldots, 6$ and $i = 0, \ldots, 9$. After each word the program adds the word to a sum, runs a loop of $d$ passes of the two instructions DEC1 and J1P, and counts. The sum is $21270$, which is the sum of the $60$ words, and the program ends. With $T = 300$, the unit starts a new read every $301$ u for $d = 1$ and for $d = 2$, and every $2157$ u for $d = 100$. The first two cases are limited by the unit, the third by the program, and the proof of the time explains the change.

The correctness proof carries one invariant, which says that the area being read from is complete and that the other area is already on its way.

*Proof of correctness.* Let the blocks be $b_1, b_2, \ldots$, and let $b_j$ be in the area that I6 points into. The invariant is that $b_j$ is complete in this area, that the read of $b_{j+1}$ into the other area has been started, and that no other read has been started after it. At the start this is true: the JBUS between the two IN instructions waits for $b_1$, the second IN starts $b_2$, and I6 is at AREA1. While the words of $b_j$ are read, the invariant does not change. When the end word is found, all the words of $b_j$ have been returned. The JBUS waits until the last read that was started is over, which is the read of $b_{j+1}$. The IN then starts the read of $b_{j+2}$ into the area of $b_j$, and I6 moves to the area of $b_{j+1}$. So the invariant holds for $j + 1$. The words come in the order of the blocks, and an end word is never returned, since it is negative and the routine returns only words that passed the test or the first word of a full area. $\square$

The time has the same shape as that of reading ahead: the larger of the processor's time and the unit's.

*Proof of the time.* Let $C$ be the time that the processor spends on one block when it does not wait, from the start of one IN of the routine to the start of the next one. Let $s$ be the start of an IN. The next JBUS starts at $s + C - 1$. If $s + C - 1 \ge s + T$, it finds the unit ready, and the next IN starts at $s + C$. Otherwise the JBUS loop runs until the JBUS that starts at $s + T$ falls through, and the next IN starts at $s + T + 1$. So the time of a block is $\max(C, T + 1)$. For the program of the example each word costs $8$ u in GETW with the call (JMP $1$, STJ $2$, LDA $2$, JAN $1$, INC6 $1$, JMP $1$) and $7 + 2d$ u in the main loop (ADD $2$, STA $2$, ENT1 $1$, the $2d$ of the passes, DEC4 $1$, J4P $1$), which is $15 + 2d$. The call that finds the end word also runs JBUS ($1$ u if it does not wait), IN ($1$), LD6N ($2$), LDA ($2$) and JMP GOUT ($1$), which is $7$ u more. So $C = 10(15 + 2d) + 7$. For $d = 2$ this is $197$, and the time is $T + 1 = 301$. For $d = 100$ it is $2157 > 301$, and the time is $2157$. The simulator gives these values. $\square$

The routine GETW mixes the work of the program with the control of the unit. The next form separates the two: the program sees only ASSIGN and RELEASE, and the transfers happen behind them. It is shown here for output.

**Output through the buffering routines (equation (5) of the section, TAOCP Section 1.4.4).** A program that sends a line image to the output unit takes a free buffer with ASSIGN, puts the data of the line in the buffer, and gives the buffer back with RELEASE. For a line image of $F$ words at the address LINE, the sequence is JMP ASSIGN, MOVE LINE(F) and JMP RELEASE. ASSIGN returns the address of the buffer in the register I1, which is the destination of MOVE.

Node: 1.4.4-(5) · Lean: not yet stated

The first instruction takes the buffer and sets I1, the MOVE copies the image, and the last instruction gives the buffer back. After RELEASE the program does not use the buffer any more, and the service routine can send it to the unit.

Let $F = 10$, and let the ten cells of LINE hold $3, 10, 17, \ldots, 66$ (the numbers $7k + 3$). The program does the sequence three times with a circle of three buffers and a unit of $T = 200$. The simulator shows that the unit received three blocks, and each is the list $3, 10, 17, \ldots, 66$. The time of the processor for one sequence is $14 + 21 + 10 = 45$ u when RELEASE finds the unit busy: ASSIGN $14$ u with the call, as counted below, MOVE $1 + 2 \cdot 10 = 21$ u, and RELEASE $10$ u with the call.

*Proof.* The sequence makes the buffer that ASSIGN gives the destination, since ASSIGN leaves its address in I1. The MOVE copies the $F$ words, and after the MOVE the buffer holds the line. The RELEASE comes after the copy, so the service routine never starts the unit before the copy is complete. By the theorem of the circle below, the buffer is not used by the unit while the program fills it. $\square$

The count of red buffers is the variable on which the whole method turns, so it deserves a definition of its own.

**Definition C1.1.4.4.3 (the count of red buffers, TAOCP Section 1.4.4).** In a circle of $N$ buffers, $n$ is the number of the buffers that have been released and have not yet been made green by the unit. A buffer is red from its RELEASE until the end of the transfer that uses it, and the buffer on which a transfer is in progress is red. The number $n$ satisfies $0 \le n \le N$. At the start of an input process, $n = N$, and at the start of an output process, $n = 0$.

Node: 1.4.4-(6) · Lean: not yet stated

The count of red buffers is the only common variable of the program and the service routine: the program increases it by RELEASE, and the service routine decreases it when a transfer ends. For input, a red buffer is an empty buffer that the unit has not filled yet, and at the start the unit has filled nothing, so all $N$ buffers are red. For output, a red buffer is a full buffer that the unit has not yet written, and at the start nothing is full, so none is red. This one difference in the starting value is the difference between input and output. The code is otherwise the same, except that the instruction that starts the transfer is IN for input and OUT for output.

The table follows a run of the programs below for output with $N = 3$ buffers of $2$ words, a unit with $T = 200$, and four blocks. Between two ASSIGN actions the program stores the number of the block in the two words of the buffer, does RELEASE, and works in a loop of $40$ passes of JRED SERVE(U), DEC3 and J3P. Each row shows the variables after the action: $n$ is the cell RED, and FILL and TAKE are the two pointers. The buffers are numbered $1, 2, 3$ by their order in the circle, and the column I1 has the buffer that ASSIGN gives. The time of a row is the time at which the instruction of the action starts: the store in TAKE for ASSIGN, the store in RED for RELEASE and for the end of a transfer, and the OUT for the start of a transfer.

| Time | Action | $n$ | FILL | TAKE | I1 |
|---|---|---|---|---|---|
| 13 | ASSIGN | 0 | 1 | 2 | 1 |
| 26 | RELEASE | 1 | 1 | 2 | |
| 43 | start of transfer | 1 | 1 | 2 | |
| 187 | ASSIGN | 1 | 1 | 3 | 2 |
| 200 | RELEASE | 2 | 1 | 3 | |
| 265 | end of transfer | 1 | 2 | 3 | |
| 272 | start of transfer | 1 | 2 | 3 | |
| 374 | ASSIGN | 1 | 2 | 1 | 3 |
| 387 | RELEASE | 2 | 2 | 1 | |
| 494 | end of transfer | 1 | 3 | 1 | |
| 501 | start of transfer | 1 | 3 | 1 | |
| 561 | ASSIGN | 1 | 3 | 2 | 1 |
| 574 | RELEASE | 2 | 3 | 2 | |
| 723 | end of transfer | 1 | 1 | 2 | |
| 730 | start of transfer | 1 | 1 | 2 | |
| 954 | end of transfer | 0 | 2 | 2 | |

The table agrees with the definition, as a count of the rises and falls shows.

*Proof that the table agrees with the definition.* The count $n$ rises by one at each RELEASE and falls by one at each end of a transfer. In the table it rises at the times $26$, $200$, $387$ and $574$ and falls at $265$, $494$, $723$ and $954$, and the start value is $0$. So $n$ is $1$ after the first RELEASE, $2$ after the second, and so on, as in the rows. The value never goes above $2$, so it never gets to $N = 3$, and no ASSIGN has to wait. At the time $954$ all four blocks are done and $n = 0$. The first transfer is over at $43 + 200 = 243$. The program finds the unit ready at its next JRED, at $244$, and the service routine stores the new $n$ at $265$. $\square$

### Algorithms and programs

The circle is driven by three small algorithms. ASSIGN and RELEASE belong to the program, and buffer control to the service routine. The programs after them are their MIX forms.

**Algorithm C1.1.4.4.4 (ASSIGN, TAOCP Section 1.4.4, Algorithm A).** This algorithm gives the program the next buffer. While $n = N$, it lets the service routine run each time the unit is ready, and it tests $n$ again. When $n < N$, it gives the program the buffer TAKE, and it moves TAKE to the next buffer of the circle.

Node: Algorithm 1.4.4A · Lean: not yet stated

The wait is the case in which the program has got ahead of the unit. For input it means that all the buffers are still empty or in the transfer; for output it means that all are full and waiting for the unit. The wait must give control to the service routine, since only the service routine can lower $n$. The buffer TAKE is green when $n < N$, as the theorem below shows, and the program uses the buffer that it was given until its RELEASE.

In the table above, the ASSIGN at the time $187$ finds $n = 1 < 3$. The program gets the buffer $2$, which is the value of TAKE before, and TAKE moves to the buffer $3$. At the time $561$ TAKE is at the buffer $2$ again, since the circle has three buffers.

*Proof that the algorithm gives the buffers in the order of the circle.* Each ASSIGN gives the buffer TAKE and moves TAKE to its next buffer. So the buffers that the program gets are the buffers of the circle, one after the other from the starting TAKE. The wait does not change TAKE. $\square$

**Algorithm C1.1.4.4.5 (RELEASE, TAOCP Section 1.4.4, Algorithm R).** This algorithm tells the buffering routine that the program has finished with its buffer. It increases $n$ by one, and it lets the service routine run if the unit is ready.

Node: Algorithm 1.4.4R · Lean: not yet stated

The increase makes the buffer red. Since the buffers become red in the order of the circle, the number $n$ is enough, and the buffer needs no mark. For output the buffer is full, and for input it is empty. The call of the service routine is not needed for correctness, but RELEASE is the moment when a new transfer may have to start, so it is a good place for it.

In the table, the RELEASE at the time $26$ takes $n$ from $0$ to $1$. The buffer $1$, which the program had, is red now, and FILL points at it.

*Proof.* By the theorem below, $n = n_0 + r - c$, where $r$ is the number of RELEASE actions. The increase is the increase of $r$, so it keeps this formula. The buffer that is released is the one that follows the red buffers in the order of the circle, so after the increase the red buffers are the $n$ buffers from FILL on. $\square$

**Algorithm C1.1.4.4.6 (buffer control, TAOCP Section 1.4.4, Algorithm B).** This algorithm starts the transfers. It runs each time the program finds the unit ready. If it started a transfer at an earlier run and has not yet ended it, that transfer is over now: FILL moves to the next buffer of the circle, and $n$ decreases by one. Then, if $n > 0$, the algorithm starts the transfer of the buffer FILL and notes that a transfer runs.

Node: Algorithm 1.4.4B · Lean: not yet stated

The algorithm does only the work that the program cannot do while the unit is busy: the start of a transfer and the change of the two variables at its end. One flag says whether a transfer runs. The same control can be written as a coroutine that waits twice in each round, once for the unit to be free and once for the transfer to end, and the flag takes the place of the point in the code where the coroutine waits. For input the transfer fills the buffer FILL, and for output it writes it. In both cases the buffer changes from red to green when FILL moves on and $n$ falls, which is the end of the transfer.

In the table, the first start of a transfer is at the time $43$. At the time $26$ the program does RELEASE, and its JRED finds the unit ready, since nothing has started yet. The service routine finds no transfer to end and $n = 1$, so it starts the buffer $1$. The transfer is over at $243$. The service routine sees this at the next JRED of the program, moves FILL to the buffer $2$, takes $n$ to $1$, and starts the buffer $2$ at $272$.

*Proof of correctness.* The algorithm runs only when the unit is ready. A transfer that it started is then over, since the buffering routines are the only users of the unit. So the end of a transfer is noted only after the transfer is over, and a transfer is started only on a free unit and only when $n > 0$. Each start is followed by exactly one end, at the next run, since the flag is set at the start and cleared at the end. $\square$

The programs keep their variables in memory: RED holds $n$, FILL and TAKE hold the addresses of two buffers, and BUSYF is the flag of the service routine. The word after each buffer holds the address of the next buffer. ASSIGN returns the address of the buffer in I1 and changes rA. RELEASE changes rA. The service routine changes no register except rJ. The unit has the number U, and $N$ is the number of the buffers. The program puts the instruction JRED SERVE(U) in its code at short intervals.

**Program C1.1.4.4.7 (ASSIGN, TAOCP Section 1.4.4, Program A).** The subroutine ASSIGN is called by JMP ASSIGN. On the return, I1 holds the address of the buffer that the program may use.

Node: Program 1.4.4A · Lean: not yet stated

```text
ASSIGN STJ  AOUT
1H     LDA  RED          is n = N?
       DECA N
       JANZ 2F
       JRED SERVE(U)     yes: let the service run if the unit is ready
       JMP  1B           and test again
2H     LD1  TAKE         the buffer for the program
       LDA  F,1          the word after it: the next buffer
       STA  TAKE
AOUT   JMP  *
```

While $n = N$, the program cannot go on. The JRED gives control to the service routine at the moment when the unit is ready, which is when a transfer may have ended. When the service routine returns, the program does JMP 1B and asks the question again. The load of the word after the buffer gives the address of the next one.

The path with $n < N$ takes JMP ($1$), STJ ($2$), LDA ($2$), DECA ($1$), JANZ ($1$), LD1 ($2$), LDA ($2$), STA ($2$) and the return JMP ($1$), so ASSIGN takes $14$ u with the call. Each pass of the wait takes LDA, DECA, JANZ, JRED not taken and JMP, which is $2 + 1 + 1 + 1 + 1 = 6$ u.

In the test run, the first ASSIGN starts at the time $2$, after the two ENT instructions of the program, and its store in TAKE starts at $13$. It finds $n = 0$, so it does not wait. It gives I1 the address of the buffer $1$, and the word after this buffer is the address of the buffer $2$.

*Proof.* The path to 2H is taken exactly if $n \ne N$, and $n \le N$ always, so it is taken exactly if $n < N$. The two loads and the store at 2H give the buffer and move TAKE. The only way back to 1B is through JRED, which lets only the service routine change $n$, so the program goes on only when the service routine has made $n$ smaller. The service routine keeps rA and I1, so the test after it is made on a fresh load of RED. The return goes to the place after the call, by the linkage of Section 1.4.1. $\square$

**Program C1.1.4.4.8 (RELEASE, TAOCP Section 1.4.4, Program R).** The subroutine RELEASE is called by JMP RELEASE.

Node: Program 1.4.4R · Lean: not yet stated

```text
RELEASE STJ  ROUT
        LDA  RED
        INCA 1           n = n + 1
        STA  RED
        JRED SERVE(U)    a chance for the service
ROUT    JMP  *
```

The first three instructions after STJ increase $n$. The JRED is a point where the service routine can run; if the jump is taken, the service routine returns to ROUT, and ROUT returns to the program. RELEASE takes $10$ u with the call if the unit is busy, and the time of the service routine more if it is ready.

In the table, the RELEASE at the time $26$ takes $n$ from $0$ to $1$, and its JRED finds the unit ready, since nothing has started yet. The service routine starts the transfer at $43$.

*Proof.* The store in RED is the increase of $n$. The service routine keeps rA and I1, and it returns to the instruction after the JRED. $\square$

**Program C1.1.4.4.9 (buffer control, TAOCP Section 1.4.4, Program B).** The service routine is entered by the instruction JRED SERVE(U) of the program, and it returns to the instruction after that JRED. The instruction that starts the transfer is IN for input and OUT for output.

Node: Program 1.4.4B · Lean: not yet stated

```text
SERVE  STJ  SOUT         return to the place after the JRED
       STA  SAVA         keep rA and I1 of the program
       ST1  SAV1
       LDA  BUSYF        did a transfer run?
       JAZ  2F
       STZ  BUSYF        yes, and the unit is ready, so it is over
       LD1  FILL
       LDA  F,1          its buffer is green: FILL moves on
       STA  FILL
       LDA  RED
       DECA 1
       STA  RED          one red buffer less
2H     LDA  RED          is a buffer red?
       JAZ  3F
       LD1  FILL
       OUT  0,1(U)       start the transfer of the buffer FILL
       STA  BUSYF        rA = n > 0 marks the transfer
3H     LD1  SAV1
       LDA  SAVA
SOUT   JMP  *
```

The routine first ends the last transfer if there is one. The unit is ready, since the routine is entered only through JRED, so the transfer that the flag shows is over. Then the routine starts a new transfer if a buffer is red. The flag is set by the store of rA, which holds $n > 0$ at that moment. The routine changes neither the comparison indicator nor the overflow toggle, since it has no comparison and its numbers are small.

A run of the service routine takes, with the JRED that enters it, $18$ u when it has nothing to do, $23$ u when it only starts a transfer, $31$ u when it only ends one, and $36$ u when it ends one transfer and starts the next. In the test run it ran five times: once to start the first transfer, three times to end one transfer and start the next, and once to end the last one. A program that tests JRED often while the unit is ready and no buffer is red pays $18$ u for each test, so the tests should not be closer together than the work needs.

The table above is a run of the program, with OUT. The transfer of the buffer $1$ starts at $43$ and is over at $243$. The JRED of the program at $244$ enters the routine, which stores the new $n$ at $265$ and starts the next transfer at $272$.

*Proof.* The correctness is that of Algorithm C1.1.4.4.6, since the part before 2H is the end of a transfer and the part from 2H to 3H is the start of one. The routine keeps rA and I1 in SAVA and SAV1 and loads them back before it returns. $\square$

To start a run, for input the cells TAKE and FILL hold the address of the first buffer, RED holds $N$ and BUSYF holds $0$; for output RED holds $0$ instead. Nothing else is needed, since the first JRED of the program that finds the unit ready starts the first transfer for input. The test program for the output case runs a loop: JMP ASSIGN, two stores of the block number into the buffer at the address in I1, JMP RELEASE, and a loop of JRED SERVE(U), DEC3 and J3P that stands for the work. At the end it does JRED SERVE(U) and a test of RED until $n = 0$, which means that all transfers are over. For input the program does not wait at the end; it stops, and the reads that the service routine started ahead are not used.

The three algorithms rest on one claim, that the pointers and the counter keep the program and the unit out of each other's buffers. The next theorem states it exactly.

**Theorem C1.1.4.4.10 (the circle never overwrites and never reads too early, TAOCP Section 1.4.4).** Let the program alternate ASSIGN and RELEASE and start with ASSIGN. Let $a$, $r$ and $c$ be the numbers of ASSIGN actions, RELEASE actions and ended transfers. Then $n = n_0 + r - c$, where $n_0$ is the starting value, the pointer TAKE is at the buffer $a \bmod N$ and FILL is at the buffer $c \bmod N$, counted from the starting buffer, and $0 \le n \le N$ always. For input ($n_0 = N$), the $k$-th ASSIGN gives a buffer whose $k$-th transfer is over, and the $j$-th transfer starts only after the RELEASE number $j - N$. For output ($n_0 = 0$), the $j$-th transfer starts only after the RELEASE number $j$, and the $k$-th ASSIGN gives a buffer whose transfer number $k - N$ is over.

Node: 1.4.4-thm-circle · Lean: not yet stated

The theorem says that the program and the service routine never get in each other's way. The first part is the account of the variables. The second is the safety for input: the program never uses a buffer that has no data, and the unit never fills a buffer whose data the program did not release. The third is the same for output. The two cases differ only in $n_0$, which is the point of the section.

Take the run of the table, an output run with $N = 3$ and $n_0 = 0$. The ASSIGN at the time $561$ is the fourth. Before it, three ASSIGN actions (at $13$, $187$, $374$) and three RELEASE actions (at $26$, $200$, $387$) are done, and two transfers have ended (noted at $265$ and $494$). So $r = 3$, $c = 2$ and $n = 0 + 3 - 2 = 1$, which is the value that the table shows after the ASSIGN. This ASSIGN needs the transfer number $4 - 3 = 1$ to be over, and it was noted at $265$. After it, $a = 4$, so TAKE is at the buffer $4 \bmod 3 = 1$ counted from $0$, which is the buffer number $2$ of the table, and FILL is at $c \bmod 3 = 2$, the buffer number $3$.

The idea of the proof is that only a few stores change the variables, so each variable can be followed through the run, and the safety statements are then consequences of the guards that the algorithms test.

*Proof.* The statement $n = n_0 + r - c$ holds because only two stores change RED: the store of RELEASE adds $1$, and the store at the end of a transfer in SERVE takes $1$ away. TAKE moves one step in each ASSIGN, so after $a$ actions it is at the buffer $a \bmod N$. FILL moves one step at each end of a transfer, in the same part of SERVE as the decrease, so it is at the buffer $c \bmod N$ when $c$ transfers are over. A transfer starts at the buffer FILL, and FILL does not move until its end, so during a transfer FILL is at the buffer of the transfer. Only one transfer runs at a time, since SERVE starts one only after it has ended the one before. So the $j$-th transfer starts when $c = j - 1$.

For the bounds: $n \ge 0$, since an end of a transfer is noted only when BUSYF is not zero, BUSYF was set at a start that found $n > 0$, and between the start and the end nothing else lowers $n$. And $n \le N$, since a RELEASE follows an ASSIGN that went on with $n < N$, and between the two only decreases of $n$ can come, so $n \le N$ after the RELEASE.

For input, with $n_0 = N$: the $k$-th ASSIGN runs when $a = k - 1$ and $r = k - 1$, since the program alternates and the earlier ones have been released. It goes on only with $n < N$, so $N + (k - 1) - c < N$, which means $c \ge k$. The transfer number $k$ is over. By the rule of TAKE and FILL, the $k$-th ASSIGN and the $k$-th transfer both use the buffer $(k - 1) \bmod N$. The $j$-th transfer starts with $c = j - 1$ and $n > 0$, so $N + r - (j - 1) > 0$, which means $r \ge j - N$. The buffer of the transfer $j$ was used by the ASSIGN number $j - N$ (if $j > N$), and its RELEASE number $j - N$ is done.

For output, with $n_0 = 0$: the $j$-th transfer starts with $c = j - 1$ and $n > 0$, so $r - (j - 1) > 0$, which means $r \ge j$, and the buffer was released after it was filled. The $k$-th ASSIGN goes on with $r = k - 1$ and $n < N$, so $k - 1 - c < N$, which is $c \ge k - N$. The transfer number $k - N$ of the same buffer is over. $\square$

The last question is how many buffers are needed. One might expect that more is always better, and the answer for constant work is that two suffice.

**Theorem C1.1.4.4.11 (two buffers are enough for constant work, TAOCP Section 1.4.4).** Take the model without the cost of the operations, an output process that does $K$ times: ASSIGN, work $a$, RELEASE, work $b$, with $C = a + b$, and a unit with the transfer time $T$. If $N = 2$, the time until both the program and the last transfer have ended is $\max((K - 1)C + a + T,\ KC)$ if $C \ge T$, and $a + KT$ if $C < T$. No $N$ and no method of buffering is faster, and $N = 1$ can be slower.

Node: 1.4.4-thm-two-buffers · Lean: not yet stated

If the work is longer than the transfer, the program has no wait, and two buffers are enough for the unit to keep up. If the work is shorter, the unit is always busy after the first RELEASE, and two buffers are enough to keep it so. More buffers help only when the work between two ASSIGN actions changes much from one time to the next, so that the buffers store up the results of the short times for the long ones.

Let $T = 40$, $a = 10$, $b = 20$ and $K = 5$, so $C = 30 < T$. The formula gives $a + KT = 210$, and the recurrences of the proof below, run for $N = 2$, give $210$. With $T = 25$ the formula gives $\max(4 \cdot 30 + 10 + 25, 150) = 155$, and the recurrences give $155$. With $N = 1$ they give $250$ for $T = 40$ and $175$ for $T = 25$, which are longer. Beyond these cases, run the recurrences for every integer choice of $1 \le T \le 60$, $0 \le a, b \le 40$ and $1 \le K \le 9$: in all $907740$ cases they give the formula with $N = 2$, and they give the same time with $N = 3$ and with $N = 5$, so the extra buffers gain nothing when the work is constant.

The proof turns the process into recurrences for the times of the actions, and then solves them separately in the two cases.

*Proof.* Let $p_k$, $r_k = p_k + a$, $s_k$ and $f_k = s_k + T$ be the time of the $k$-th ASSIGN, of the $k$-th RELEASE, and of the start and the end of the $k$-th transfer. Then $s_k = \max(r_k, f_{k-1})$, and $p_k = \max(r_{k-1} + b, f_{k-2})$ for $N = 2$, since the $k$-th ASSIGN needs the transfer $k - 2$ to be over (the theorem above), with $f_j = 0$ for $j \le 0$ and $p_1 = 0$.

Let $C \ge T$. It is shown by induction that $p_k = (k - 1)C$ and $s_k = r_k$. If it holds for the indices before $k$, then $f_{k-1} = r_{k-1} + T \le r_{k-1} + C = r_k$, so $s_k = r_k$. Also $f_{k-2} = (k-3)C + a + T \le (k - 1)C$, since $a + T \le 2C$, so $p_k = r_{k-1} + b = (k-1)C$. The last transfer ends at $r_K + T = (K-1)C + a + T$, and the program ends at $KC$.

Let $C < T$. It is shown by induction that $s_k = a + (k-1)T$ and $p_k \le (k-1)T$. For $k = 1$ and $k = 2$ this is true since $p_2 = C < T$ and $r_2 = a + C \le f_1 = a + T$. If it holds before $k$, then $f_{k-2} = a + (k-2)T$ and $p_k = \max(p_{k-1} + C, f_{k-2}) \le (k - 2)T + \max(C, a) < (k-1)T$, since $a \le C < T$. So $r_k = p_k + a \le a + (k-1)T = f_{k-1}$ and $s_k = f_{k-1}$. The last transfer ends at $a + KT$.

No method is faster. The last RELEASE comes at least $(K-1)C + a$ after the start, and its transfer needs $T$ more. The unit needs $KT$ after the first RELEASE at $a$ at the earliest, and the program itself needs $KC$. For $C \ge T$ the largest of these bounds is the first or the last one, and for $C < T$ it is $a + KT$. The formulas are equal to them. $\square$

When the work is not constant, a third buffer can pay. The next table gives the totals for a more irregular program, which does 3 times (ASSIGN, 100, RELEASE, 100), 3 times (ASSIGN, 900, RELEASE, 700) and 2 times (ASSIGN, 100, RELEASE, 100), with $T = 400$, as a model of the circle with no cost for the operations. The column "wait" is the total of the time that the program waits at ASSIGN actions.

| $N$ | end of the last transfer | wait of the program |
|---|---|---|
| 1 | 7300 | 1200 |
| 2 | 6600 | 300 |
| 3 | 6300 | 0 |
| 4 | 6300 | 0 |

The work changes much in this program, and the third buffer removes all the wait of the program. The fourth buffer gives nothing more, since the program does not wait with three.

### The exercises

The first group of exercises tests the order of operations in the two small routines. Exercises 1 and 6 ask about the order of the instructions of the read-ahead and about the start of the swapping routine; the proofs above show what each order must achieve. Exercises 2, 3 and 7 are the output and the no-sentinel forms of the same routines. Exercises 4 and 5 take up the theorem of the limit of the gain, for one unit and for $n$ units.

Exercises 8 to 11 are time charts. The model of this chapter, with the recurrences $s_k = \max(r_k, f_{k-1})$ and $p_k = \max(r_{k-1} + b, f_{k-N})$, produces the chart for each $N$, and the last table shows one example. Exercises 12 and 13 deal with the end of the process: for input the control must stop reading, and for output the program must wait until $n = 0$, as the test program does. Exercise 14 asks what happens if two ASSIGN actions come in a row. The proof of the theorem of the circle uses the alternation to obtain the bound $n \le N$, so the exercise shows where that proof fails.

The remaining exercises lead further. Exercises 15 to 17 ask for programs and an algorithm for the same buffers: three buffers for a copy, a circle that serves input and output, and pooled buffers. Exercise 18 replaces the JRED by interrupts. Exercise 19 treats a rotating device, in which the start time of a block is fixed modulo a period.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.4.4-1 | 05 | | K2 | not yet stated | X1, 1.4.4-1 |
| 1.4.4-2 | 10 | | K6 | not yet stated | X1, 1.4.4-2 |
| 1.4.4-3 | 22 | ▶ | K6 | not yet stated | X1, 1.4.4-3 |
| 1.4.4-4 | 20 | M | K1 | not yet stated | X1, 1.4.4-4 |
| 1.4.4-5 | 21 | M, ▶ | K1 | not yet stated | X1, 1.4.4-5 |
| 1.4.4-6 | 12 | | K6 | not yet stated | X1, 1.4.4-6 |
| 1.4.4-7 | 22 | | K6 | not yet stated | X1, 1.4.4-7 |
| 1.4.4-8 | 11 | | informal | not yet stated | X1, 1.4.4-8 |
| 1.4.4-9 | 21 | ▶ | K8 | not yet stated | X1, 1.4.4-9 |
| 1.4.4-10 | 21 | | K8 | not yet stated | X1, 1.4.4-10 |
| 1.4.4-11 | 21 | | K8 | not yet stated | X1, 1.4.4-11 |
| 1.4.4-12 | 24 | | K6 | not yet stated | X1, 1.4.4-12 |
| 1.4.4-13 | 20 | | K6 | not yet stated | X1, 1.4.4-13 |
| 1.4.4-14 | 20 | ▶ | K7 | not yet stated | X1, 1.4.4-14 |
| 1.4.4-15 | 22 | ▶ | K6 | not yet stated | X1, 1.4.4-15 |
| 1.4.4-16 | 29 | | K5 | not yet stated | X1, 1.4.4-16 |
| 1.4.4-17 | 40 | | K9 | not yet stated | X1, 1.4.4-17 |
| 1.4.4-18 | 30 | ▶ | K6 | not yet stated | X1, 1.4.4-18 |
| 1.4.4-19 | 28 | M, ▶ | K3 | not yet stated | X1, 1.4.4-19 |

### Lean

The Lean files contain a model of MIX whose state has no input or output units. In that model the instructions IN, OUT, IOC, JRED and JBUS stop the machine with an I/O fault, until units are added as streams of words. So none of the programs of this section can run there, and the timing model of a unit used in this chapter has no counterpart. The theorem of the circle is a statement about the counters $a$, $r$ and $c$ and about the order of the actions of the program and the service routine, so a Lean proof would first have to state an abstract model of those two. The theorem of two buffers concerns numbers only, and it could be proved in Lean directly from the recurrences of its proof. The Node lines of this chapter name no declaration, and the results stand on the proofs above.

### Notes and history

Section 1.4.4 keeps the problem general on purpose. Real machines differ most in their input and output, so it chooses a typical set of methods that applies to most of them, and the programs of this chapter do the same for the idealized units of MIX, which never fail. On a real machine, the program has to test for the success of a transfer before it starts the next one, and the service routine SERVE is the place for the test.

Two choices of the design are worth a remark. The first is to use one algorithm for input and for output, with $n$ counting the red buffers. It works because a buffer is red when the unit has something to do with it, and that is an empty buffer for input and a full one for output. The second is to use JRED in the program as the way to give control to the service routine, which makes the delay of the start of a transfer depend on how often the program tests. In the run of the table the unit is idle from the end of a transfer at $243$ to the start of the next at $272$, which is $29$ u, and the delay can be much longer if the program has a long stretch of code without a test. Later machines solved this with interrupts, in which the unit makes the processor jump to the service routine at the end of a transfer, and exercise 18 of the section asks for this change.

The method of the circle extends to several units. Each unit can have its own circle with its own $N$, $n$, FILL and TAKE and its own service routine. The buffers of the same size can also be pooled between units, but then the rule that two buffers are enough no longer holds as it is, and a deadlock is possible when all buffers hold read-ahead input. The section describes these extensions without developing them.
