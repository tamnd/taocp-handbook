---
title: Why a machine language
follows: "1.3"
nodes: []
sources: []
reads_with: []
requires: [P1, P2]
level: guide
kind: survey
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Why a machine language

### Overview

An algorithm in the book first appears in English and numbered steps, as in Section 1.1. A step such as "set $m$ to the larger of $m$ and $x$" has no cost until it is turned into instructions of a computer, and the cost is what the analysis of Section 1.2 needs. Section 1.3 opens with a short statement that the book turns its main algorithms into instructions of one invented machine. The preface of the volume argues the choice at length, and it comes down to three points. The count of steps is a measure of time, so it must be exact. A high-level language hides the steps, so it cannot give the count. A real machine is replaced within a few years, so a book meant to last needs a machine that never changes. The section states no theorem, and Sections 1.3.1 and 1.3.2 build on it.

### The ideas

The time of a program is the sum, over the instructions that run, of the time of each. To write the sum a reader must know which instructions the program has, how many times each runs, and how long one run of each takes. The second item is the work of the mathematics of Section 1.2; the first and the third belong to a machine language. A program in a higher-level language supplies neither, because the compiler picks the instructions, and its choice differs between compilers and between machine types. For the time of an algorithm to be a fact about the algorithm and not about the compiler, the program has to be written at the level of single instructions.

That leaves two options: take a real machine or define a new one. A real machine has a short life, and its manual is long and full of special cases that mean nothing for the study of algorithms. The invented machine MIX has the features that all common machines of its time share and none of their odd ones. It has an accumulator and an extension register, six index registers, a jump register, a store of words addressed by numbers, a sign and a comparison indicator, and devices for input and output. A reader who knows MIX can read a program for another machine with little effort, because the ideas carry over.

The word of MIX is unusual on purpose. It has five bytes and a sign, and the size of a byte is not fixed: any size from $64$ to $100$ values is allowed, and a correct program must give the right result for all of them. The rule forces the programmer to avoid relying on an accident of byte size, as a program for a family of real machines must, and it lets MIX be a binary machine and a decimal machine in one definition. Section 1.3.1 states it.

Instructions in a machine are numbers, and writing numbers by hand is slow and breeds mistakes. So a language is defined in which an instruction has a name, a place has a name, and a program called an assembler fills in the numbers. Section 1.3.2 defines this language, MIXAL. A MIXAL program is the program in numbers, line by line: the assembler replaces names by numbers, and the only words it adds are data words for literal constants and for symbols that are never defined. The time of a MIXAL program is therefore exact, and a simulator can run the program to test it.

The choice has a price. A reader who wants to write programs for a real machine must learn another language, and the details of a real machine, such as the size of a cache or the time of a branch, are absent from MIX. The loss is accepted because the first aim is to count the steps of an algorithm, a skill that carries over to any machine, and a model with a simple time rule and few instructions is easier to learn.

Section 1.3.1 is a definition and a reference. A first reading should take the words, the registers, the format of an instruction and the groups of instructions, and leave the details of each instruction for the moment of use; a few instructions run by hand, with the registers written down after each, teach more than rereading. Section 1.3.2 is where programs begin: a small one for the largest of $n$ numbers, then one for a table of primes. Trace both on a small input, since later chapters expect the reader to count the steps of a program of this kind unaided. The chapters of C1 for Sections 1.3.1 and 1.3.2 give a trace of each program, and each count in them agrees with a run of the program.

A small case shows the claim about cost at work. The listing of TAOCP for the largest of $n$ numbers takes $5n + 3A + 5$ units, where $A$ is the number of times the maximum changes during the scan. For $n = 3$ and the input $2, 7, 5$ read from the end, the scan sees $5$, then $7$, then $2$; the maximum changes once, to $7$, so $A = 1$ and the time is $15 + 3 + 5 = 23$ units. For the input $7, 5, 2$ the scan sees $2$, then $5$, then $7$, so $A = 2$ and the time is $15 + 6 + 5 = 26$ units. The listing in the C1 chapter for Section 1.3.2 takes $5n + 4A + 3$ units, which gives $22$ and $26$ units for the same two inputs. The time of one algorithm is thus not a single number but a function of the input, and the study of that function is the analysis of the algorithm.

### Notes and history

A book on algorithms that fixes one machine turns the time of a program into a fact that a reader can recompute. MIX is designed for that purpose and is not a copy of any real machine.

The later chapters rely on this idea, that the book states the machine so that the time can be read off. For a reader who has met a language with a virtual machine, the nearest parallel is the instruction set of that machine: the count of instructions that run is a model of the time, and it is used in the same way.
