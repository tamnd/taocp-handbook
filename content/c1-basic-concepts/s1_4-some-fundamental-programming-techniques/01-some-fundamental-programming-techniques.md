---
title: Some fundamental programming techniques
follows: "1.4"
nodes: []
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2]
level: guide
kind: survey
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Some fundamental programming techniques

### Overview

Sections 1.3.1 and 1.3.2 supply a machine and a language for it, and a reader who knows them can write a short program, trace it and count its time. A program of a thousand lines raises new questions, and so does the use of the parts of the machine that are not the processor, such as tapes and disks. Section 1.4 answers with four techniques, one to a subsection. A subroutine is a piece of code that many places of a program share. A coroutine is one of a pair of pieces of code that pass control to each other and each keep their place. An interpretive routine reads data as if the data were the instructions of another machine. A buffer lets a program compute while a device moves data. Section 1.4.5 adds a history with a list of sources. The section states no theorem. It uses the jump register rJ, the instruction STJ and the input and output instructions of Section 1.3.1, and the language of Section 1.3.2.

### The ideas

The four techniques share one idea: move a part of the work out of the main stream of the program, and pay for the join. A subroutine saves space and costs a few cycles at each call. A coroutine lets two routines each be written as a simple loop, and it costs a jump and the saving of a place at each exchange. An interpretive routine saves still more space, since a long action may be a single word of data, and it costs a factor of time for each simulated step. A buffer costs memory for the extra blocks, and it can save all the time that a program would otherwise spend waiting for a device. Two questions are worth asking of each subsection: what does the technique save, and what does it cost.

The order of the subsections is the order of dependence. Section 1.4.1 comes first, because a coroutine is a subroutine whose entry is not fixed, and an interpreter uses subroutines in its table of actions. Its linkage rests on STJ, which stores the return address in the exit instruction of the subroutine. The coroutine linkage of Section 1.4.2 uses this linkage in both directions, so the one-way call of Section 1.4.1 turns out to be a special case of a more symmetric rule, and the simulator of Section 1.4.3.1 links its own subroutines in the same way. Section 1.4.3 and its two parts concern programs that treat other programs as data: Section 1.4.3.1 writes a simulator of MIX in MIX, a long program that exercises all the instructions, and Section 1.4.3.2 uses the same method for tracing. Section 1.4.4 depends most on the machine, since it needs the devices of MIX and their times, and it can be read apart from the others.

The programs of Section 1.4 are long, and a program that is only read teaches little. For most of them the chapters of C1 give a small input, a trace of a run and the counts of the instructions that run. The reader should repeat at least one such run by hand for the simulator and one for the coroutine program, because the control flow of both cannot be seen from the listing alone.

Two warnings apply to all the techniques. First, the linkage of Section 1.4.1 changes an instruction of the program in memory. This is a feature of MIX, and the book says that the later machine MMIX does not do it. The reason deserves knowing: a program that modifies itself is hard to prove correct and hard to share between two users. Second, every routine of the section that links with STJ obeys the rule of Section 1.4.1 on recursion. The return address is stored in one place, so a routine must not be entered again before it has returned. The rule binds the subroutines, the coroutines, the routines of the simulators and the control routine of the buffers.

Later chapters call subroutines without comment, and they expect the reader to know the linkage and its limit on recursion. The buffers of Section 1.4.4 are the first model of the overlap of work and transfer, which returns in the study of sorting with tapes and disks in Volume 3.

### Notes and history

The four techniques are older than the book, which collects them as practice that a programmer of the time had to know. Section 1.4.5 names the sources, and the chapter of C1 for that section gives a short account of them. The advice of Section 1.4.1 on writing a long program was set down in 1964, and a note in the book says that the later view adds structured documentation to it.
