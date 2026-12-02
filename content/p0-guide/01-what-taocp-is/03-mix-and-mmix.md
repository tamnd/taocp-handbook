---
title: MIX and MMIX
sources: [Knu97, Knu05, Knu11]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## MIX and MMIX

Each algorithm of TAOCP appears first as a list of lettered and numbered steps in English, and then, in many sections, as a program for an imagined computer; the program fixes every detail, so Knuth can count its running time exactly instead of estimating it. The series uses two such computers, MIX and MMIX.

### MIX

MIX, defined in Section 1.3.1, is the machine of Volumes 1, 2 and 3. A MIX word has a sign and five bytes, and the size of a byte is deliberately left open: a byte holds at least 64 and at most 100 values, and a correct program must work for every size in this range. Besides memory, 4000 words of it, MIX has an accumulator rA, an extension register rX, six index registers and a jump register, and each instruction takes a stated time in units $u$.

Section 1.3.2 adds the assembly language MIXAL, in which all the programs of Volumes 1 to 3 are written. Beside each line of a program the book gives the number of times it runs, and adding up the times of the lines gives a running time such as $(5A + 4B + 2)u$, where $A$ and $B$ are counts that depend on the input. The analysis of the program is then the study of $A$ and $B$.

**Example P0.1.12.** This is how a question about programs becomes a question about permutations. A MIX program that finds the largest of $n$ numbers runs its loop $n - 1$ times whatever the input, but the number of times it replaces the current maximum depends on the order of the input. Section 1.2.10 studies exactly this count and finds that its mean over all orders of $n$ distinct numbers is $H_n - 1$, where $H_n$ is the harmonic number of Section 1.2.7.

**Example P0.1.13.** The open byte size is a real constraint on programs. A program that stores a number from 0 to 99 in one byte works when bytes hold 100 values and fails when they hold 64, because the numbers 64 to 99 do not fit. For the same reason the Lean model of the project states every MIX theorem for each byte size $b$ with $64 \le b \le 100$ (spec 06.5).

### MMIX

MIX was designed in the 1960s, and its decimal-or-binary bytes no longer resemble a modern processor. MMIX, defined in Volume 1, Fascicle 1, is its replacement, a machine with 64-bit words and 256 general registers. Knuth plans to rewrite the programs of Volumes 1 to 3 for MMIX in later editions, and Volume 4 already uses it, above all for the short programs on 64-bit words of Section 7.1.3.

With the new machine comes a new way to count cost. Volume 4 counts memory accesses, called mems and written $\mu$, separately from all other operations, called oops and written $\upsilon$, so a cost of $3\mu + 12\upsilon$ means three memory accesses and twelve other operations. The split matters because on a real computer a memory access usually costs far more than an operation on registers.

**Example P0.1.14.** The ruler function $\rho(x)$ is the number of trailing zero bits of a nonzero word $x$. Since 40 is $101000$ in binary, $\rho(40) = 3$. Section 7.1.3 computes $\rho$ and many functions like it by short MMIX programs that work on a word held in registers, and gives their cost in $\upsilon$.

**Example P0.1.15.** For backtrack programs the opposite measure is the telling one. Section 7.2.2 states their cost in mems, because two programs that search the same tree can differ greatly in how often they read memory, and the count in mems shows that difference without timing a real computer.

### Where the handbook teaches the machines

A reader new to assembly language should not learn it from Section 1.3 alone. P7, Machines, programs and their correctness, teaches both machines from the beginning: its first chapters describe a machine model in general, then MIX and MIXAL, then MMIX and MMIXAL, and its later chapters show how to prove a program correct and how to count its time. The path "Volume 1 course" of spec 11.5 reads P7 Ch. 1 to 7.

Programs are also meant to be run. The learner kit of each release contains a MIX simulator and the MMIX simulator of Knuth's MMIXware (spec 11.6, item 5), so every program of a companion volume can be run and its time measured.

**Example P0.1.16.** A reader of Volume 1 who has never written assembly language might read P7 up to MIXAL before Section 1.3.2 of the book, then type the first programs of Section 1.4 into the simulator and compare the times it reports with the times that the book derives.
