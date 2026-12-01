---
title: MIX and MMIX
sources: [Knu97, Knu05, Knu11]
requires: []
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## MIX and MMIX

TAOCP gives its algorithms in two forms. The first form is a list of steps in English, with a letter and a number for each step. The second form is a program for an imagined computer. The program lets Knuth count the exact running time. The series has two such computers: MIX and MMIX.

### MIX

MIX is the machine of Volumes 1, 2 and 3. Section 1.3.1 defines it. A word of MIX has a sign and five bytes. The size of a byte is not fixed: a byte holds at least 64 and at most 100 values. A program that is correct must work for every byte size in this range. MIX has an accumulator rA, an extension register rX, six index registers, a jump register, and 4000 words of memory. Each instruction has a time in units $u$.

Section 1.3.2 gives the assembly language MIXAL. The programs of Volumes 1 to 3 are in MIXAL, with a column that counts how often each line runs. From these counts, Knuth gets a running time such as $(5A + 4B + 2)u$, where $A$ and $B$ are counts that depend on the input.

**Example P0.1.12.** A MIX program that finds the largest of $n$ numbers runs one loop $n - 1$ times. The number of times that the current maximum changes depends on the order of the input. Section 1.2.10 studies this number. Its mean over all orders of $n$ distinct numbers is $H_n - 1$, where $H_n$ is the harmonic number of Section 1.2.7. So a fact about the time of a program becomes a fact about permutations.

**Example P0.1.13.** Because the byte size can be 64 or 100, a MIX program must not depend on the exact value of a byte. A program that keeps a number from 0 to 99 in one byte works when bytes hold 100 values. It fails when they hold 64, because 64 to 99 do not fit. The Lean model of the project states every MIX theorem for each byte size $b$ with $64 \le b \le 100$ (spec 06.5).

### MMIX

MMIX is a newer machine, with 64-bit words and 256 general registers. Volume 1, Fascicle 1 defines it. Knuth plans to replace MIX by MMIX in later editions of Volumes 1 to 3. Volume 4 already uses MMIX, mostly for short programs on 64-bit words in Section 7.1.3.

Volume 4 counts the cost of a program in a new way. It counts the memory accesses, called mems and written $\mu$, and the other operations, called oops and written $\upsilon$. A cost such as $3\mu + 12\upsilon$ means three memory accesses and twelve other operations.

**Example P0.1.14.** The ruler function $\rho(x)$ gives the number of trailing zero bits of a nonzero word $x$. For $x = 40$, the binary form is $101000$, so $\rho(40) = 3$. Section 7.1.3 gives short MMIX programs for $\rho$ and for many similar functions, with their cost in $\upsilon$.

**Example P0.1.15.** The book writes the cost of a backtrack program in Section 7.2.2 as a number of mems. Two programs that search the same tree can have very different costs, because one of them reads memory less often. The count in mems shows this difference without a real computer.

### Where the handbook teaches the machines

P7, Machines, programs and their correctness, teaches both machines. Its first chapters describe a machine model in general, then MIX and MIXAL, then MMIX and MMIXAL. Later chapters teach how to prove a program correct and how to count its time. The path "Volume 1 course" of spec 11.5 reads P7 Ch. 1 to 7.

The learner kit of each release has a MIX simulator and the MMIX simulator of Knuth's MMIXware (spec 11.6, item 5). With them, you can run each program of a companion volume and see its time.

**Example P0.1.16.** A reader of Volume 1 who has never used an assembly language reads P7 up to MIXAL before Section 1.3.2 of the book. The reader then runs the first programs of Section 1.4 in the simulator, and checks the time that the book gives for each one.
