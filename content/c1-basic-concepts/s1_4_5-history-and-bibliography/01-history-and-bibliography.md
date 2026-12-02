---
title: History and bibliography
follows: "1.4.5"
nodes: []
sources: []
reads_with: []
requires: [P1, C1.1.4.1, C1.1.4.2, C1.1.4.3, C1.1.4.4]
level: guide
kind: survey
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## History and bibliography

### Overview

The techniques of Section 1.4 were found by many people at about the same time, mostly while the first stored-program computers were being built. A history of them is therefore a list of independent steps, and the exact first step of each is often unknown. Section 1.4.5 of the book collects the best documented steps and the papers that describe them. What follows takes one technique at a time and says what each source is good for. It names only sources whose title, place and year are given in full, and it says "described in" where the first use of an idea is not documented. The section states no theorem, and a reader who wants the full list of papers should turn to the section of the book.

### Notes and history

The wish for a library of ready routines is older than the computer. Babbage planned his Analytical Engine to run from punched cards in the manner of the Jacquard loom, and a set of cards for a standard operation is the first form of the idea. In these early forms the code of a routine is placed in the program wherever it is needed. A closed subroutine, entered by a jump and returning to its caller, needs a stored program, because the return address must be a number that the machine can hold. The report on the planning and coding of problems by Goldstine and von Neumann (1946 and 1947) treats this case, and the group at Cambridge made it a working practice. The first textbook of programming, by Wilkes, Wheeler and Gill (1951), describes the library of subroutines of the EDSAC and the rules for using it. The linkage that a reader meets in Section 1.4.1 is the same in short form: the caller stores the return address by the jump, and the routine stores it in its own exit instruction.

Coroutines have a clearer origin. Melvin Conway had the idea in 1958 while he worked on an assembler, and he gave the name. His paper on a compiler built as a set of separate coroutines, in Communications of the ACM, volume 6 (1963), pages 396 to 408, is the first full account in print, though the idea was older in the folklore of programming. A notation for coroutines in a high-level language came with SIMULA, by Dahl and Nygaard, in Communications of the ACM, volume 9 (1966), pages 671 to 678, and the book of Dahl, Dijkstra and Hoare on structured programming (1972) has a chapter of examples. A reader who wants the origin of the linkage of Section 1.4.2 in one place should read Conway's paper.

Interpretive routines began in logic. The universal Turing machine is the first interpreter: a machine that takes the description of another machine as data and acts as that machine. The practical interpreters of the early 1950s had a plainer motive. Many machines had no floating-point hardware, and a program that interpreted a simple language of floating-point operations made the machine easy to use at a cost in speed. The list processing systems IPL, which Newell, Shaw and Simon began to design in 1956, are interpretive systems for another kind of work. The cost that Section 1.4.3 measures, a fixed overhead for each step of the simulated program, explains why such systems were slow and why later systems compile.

The first trace routines were written for the EDSAC. Stanley Gill described them in a paper on the diagnosis of mistakes in programs, in the Proceedings of the Royal Society of London, series A, volume 206 (1951), pages 538 to 554. The paper warns that running a program one step at a time is a last resort, because it uses much machine time. It gives the method that Section 1.4.3.2 uses, the run of the program under the control of another program, and the method of the post-mortem record. The book by Wilkes, Wheeler and Gill (1951) has more routines of this kind. Printed accounts are rare, because a trace routine depends on the machine it is written for; modern tools do the same work with symbols and with measurements of time.

Buffering began in the hardware. The machine kept the next block in a store that the program could not see, and the program saw only a fast read. The software forms that Section 1.4.4 describes came when machines gave programs direct control of the units, and the interrupt was the later step. Edsger Dijkstra designed the interrupt system of the Electrologica X1 in 1957 and 1958, and the hardware was built by Loopstra and Scholten. His thesis of 1959, Communication with an Automatic Computer, describes this system and the programs for it. The semaphore came from the same line of work, but it is the subject of a later paper and not part of the thesis. Ferguson wrote about buffer circles for Fortran in the Journal of the ACM, volume 7 (1960), pages 1 to 9, and treats the use of many units at once.

The history is useful in two ways. It shows which techniques were invented for a reason that no longer holds, such as the lack of floating-point hardware, and which have lasted, such as the subroutine and the coroutine. It also gives the reader the papers with which to check a claim.
