---
title: Addresses
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Addresses

### Statement

An address in the source is not a number, but a rule that gives a number. This section lists the rules of S8A and shows what each one does for the writer.

**Definition P7.5.11 (an expression).** An *expression* is a term, or a term followed by any number of pairs of a sign and a term. A *term* is one of: a decimal number, a symbol, the character `*`, a literal constant, a local reference. The value of an expression is the sum of its terms, with the signs. The value of `*` is the location counter at the line. The value of a symbol is its address in the symbol table. An expression is an *address* when it is the operand of a mnemonic. The assembler reports an *address error* when the value of an address is not in $0, \dots, 15$ for the mnemonics LDA, STA, ADD, SUB, JMP, JZ, JN.

**Example P7.5.12 (a sum).** With $K = 9$, the expression `K+2` has the value $11$ and `K-1` has $8$. The line `LDA K+2` makes $111$.

**Example P7.5.13 (the counter).** The line `JMP *+3` placed at the cell $5$ has the operand $5 + 3 = 8$ and makes $508$. The line `JMP *` at the cell $7$ makes $507$ and loops for ever.

**Definition P7.5.14 (a relative address).** An address that is written with `*`, as in `*+3` or `*-2`, is a *relative address*. It gives a place at a fixed distance from the line itself. An address that is a number or a symbol with no `*` is *absolute*.

**Example P7.5.15 (skip).** The pair `JZ *+2` and `STA X` skips the STA when $A = 0$. The pair is correct wherever it is placed, since the distance is the same.

**Example P7.5.16 (loop to the line before).** The line `JN *-1` placed at the cell $6$ jumps to the cell $5$. It makes $705$.

**Theorem P7.5.17 (relative addresses move with the code).** Let a block of word lines contain only relative addresses to cells of the block, and let the block be placed twice, with the first line at $o$ and at $o'$. Then in each word that has such an address, the address of the second placement is the address of the first plus $o' - o$, and the operation is the same.

*Proof.* A line at the cell $\ell$ with the operand `*+d` has the address $\ell + d$. The same line in the second placement is at $\ell + (o' - o)$, so its address is $\ell + d + (o' - o)$. The operation code does not depend on the address. $\square$

The theorem says that the relative addresses are the part of a program that a move changes in a regular way. A program that has only relative addresses to its own cells can be copied to another place by adding a constant to the address field of each word that has an address. S8 has no mechanism for it. The writer or a loader does the addition.

**Definition P7.5.18 (a literal constant).** A *literal constant* is a term of the form `=n=`, where $n$ is a number. As an address it stands for a cell that holds $n$. The assembler gives every different literal one cell. At END it places these cells at $\ell, \ell+1, \dots$ in the order of the first use of each literal in the source. A literal that occurs twice uses the same cell.

**Example P7.5.19 (one literal).** In Q, replace the data line `ONE CON 1` and the operand ONE by the literal `=1=`. Q has $9$ code cells and the cells K and S at $9$ and $10$, so END is at $\ell = 11$. The literal `=1=` is placed at the cell $11$, and the line `SUB =1=` makes $411$. The words are the same as for the source with ONE.

**Example P7.5.20 (two literals).** The lines `SUB =1=`, `ADD =2=`, `SUB =1=` with END at the location $10$ have the operands $10$, $11$, $10$, and the cells $10$ and $11$ hold $1$ and $2$.

**Definition P7.5.21 (a local symbol).** A *local symbol* is a digit $n$ with the letter H as a label, `nH`. A source can have any number of lines with the label `nH`. As a term, `nB` means the nearest line with the label `nH` before the line that uses it ("backward"). The term `nF` means the nearest line with the label `nH` after the line ("forward"). It is an error when there is no such line.

**Example P7.5.22 (Q).** Rewrite Q with the labels `1H` and `2H`: the first line is `1H LDA K`, the second is `JZ 2F`, the line before HLT is `JMP 1B`, and the line of HLT is `2H HLT`. The word of `JZ 2F` is $608$ and the word of `JMP 1B` is $500$, the same as in Q. The program has the same words and the same time $60$.

**Example P7.5.23 (two uses of one digit).** In the lines `1H LDA A` (cell 0), `JZ 1F` (cell 1), `SUB =1=`, `JMP 1B`, `1H HLT` (cell 4), the term `1B` in the JMP at the cell 3 is the cell 0. The term `1F` in the JZ at the cell 1 is the cell 4. The same digit names two places, and each use finds its own.

**Theorem P7.5.24 (the table does not depend on the operands).** Let two sources have the same lines, except that the operands of word lines are different. Then pass 1 gives the same symbol table and the same location for each line in both, if the ORG and EQU lines are the same.

*Proof.* In pass 1 the counter changes only by ORG, which reads its operand, and by a word line, which adds $1$ whatever its operand is. A label gets the counter, or the value of an EQU operand. So the operands of the word lines are not read. By induction on the lines, the counter and the table are the same after each line. $\square$

The theorem is the reason why the two passes work. Pass 1 does not need the operands of the word lines, which may have forward references. It needs only the operands of ORG and EQU, and these must be known at that point, which is why `ORG LATER` is an error.

**Definition P7.5.25 (indexing by modification).** S8 has no index register. A program reaches the elements of a table by *modifying* an instruction: it loads the word of the instruction as data, changes its address field by adding $1$, and stores it back. The instruction at the cell $c$ with the word $100 \cdot op + a$ becomes $100 \cdot op + a + 1$ after the addition.

**Example P7.5.26 (a word).** The word $309$ is ADD 9. Adding $1$ gives $310$, ADD 10.

**Example P7.5.27 (the effect).** If the cell $1$ holds ADD 9 before the modification, then the next time control reaches it, it adds the cell $10$. The effect is the same as an index register that has been increased by one.

The program U sums a table of three words by this method.

```
      ORG  0
LOOP  LDA  SUM
GET   ADD  TAB
      STA  SUM
      LDA  GET
      ADD  ONE
      STA  GET
      SUB  LAST
      JN   LOOP
      HLT
TAB   CON  5
      CON  7
      CON  2
SUM   CON  0
ONE   CON  1
LAST  CON  300+SUM
      END
```

The words are $112, 309, 212, 101, 313, 201, 414, 700, 0$ for the code and $5, 7, 2, 0, 1, 312$ for the data. The cell $1$ holds the instruction GET, and its address goes through $9, 10, 11$. The word LAST is the value of GET after the last pass, $300 + 12 = 312$, where $12$ is the cell of SUM.

**Theorem P7.5.28 (the sum of U).** U halts with $SUM = 14$ and the time $46$. In general, for a table of $n$ words the time is $15 n + 1$.

*Proof.* The invariant at LOOP, for $j = 0, 1, 2$ passes done: $SUM = t_0 + \dots + t_{j-1}$ and the word at GET is $309 + j$. At the start $j = 0$, SUM $= 0$ and GET is $309$. A pass adds the cell $9 + j$, which is $t_j$, to SUM, adds $1$ to the word of GET, and tests the new word: the SUB gives $309 + j + 1 - 312 = j - 2$, which is negative for $j < 2$. So JN jumps back for $j = 0, 1$ and falls through for $j = 2$. After the pass $j = 2$, three passes are done, and SUM is $5 + 7 + 2 = 14$. Each pass costs $2 + 2 + 2 + 2 + 2 + 2 + 2 + 1 = 15$, so three passes cost $45$ and the HLT costs $1$, which is $46$. For $n$ words the same argument gives $15 n + 1$. $\square$

### Examples

**An indexed address in MIX.** MIX has index registers. The instruction `LDA TABLE,1` has the effective address $TABLE + rI1$, with the register read at the time of the execution. With $TABLE = 1000$ and $rI1 = 2$ it loads the cell $1002$. The loop over a table needs only `INC1 1` to move to the next element, and it does not change its own code. A program in S8 pays for each step of the table with three instructions (LDA, ADD, STA) of $6$ units, and MIX pays with one instruction of $1$ unit. Chapter 3 gives the details of the registers.

**A program that cannot run twice.** After U halts, the cell $1$ holds $312$, not $309$, and the cell $12$ holds $14$. A second run with no reload starts with SUM $= 14$ and GET $= 312$, so it adds the cell $12$ (the cell of SUM itself) once: SUM $= 28$ and the time $16$. A program that changes its own code is not *reentrant*. The writer reloads the code, or restores the word of GET at the start.

### Exercises

1. [10] A line `JMP *-2` stands at the cell $9$. What is its word?
2. [10] At which cell is the literal in `ADD =5=` if END is at the cell $13$ and no other literal occurs?
3. [15] Two lines `1H` are at the cells $2$ and $6$. A line `JMP 1B` is at the cell $7$ and a line `JZ 1F` is at the cell $3$. Give the target of each.
4. [15] A source has the literals `=3=`, `=4=`, `=3=`, `=5=` in this order of use. END is at the cell $12$. Give the cell of each literal and the number of cells the literals take.
5. [M20] Show that `ORG LATER`, where LATER is defined by a later label, cannot be assembled by two passes in this way. What does pass 1 need?
6. [20] Assemble U for a table of $4$ words $1, 2, 3, 4$. Give LAST, the words of the code, SUM at the end and the time.
7. [M22] Prove the invariant of U for a table of $n$ words: at LOOP after $j$ passes, $SUM = t_0 + \dots + t_{j-1}$ and the word of GET is $309 + j$ (with TAB at the cell $9$). Why is $n \le 4$ for U in a memory of $16$ cells?
8. [20] Change U so that it counts the passes in a cell CNT: after STA GET it loads CNT, subtracts ONE, stores CNT, and jumps to a HLT when the result is $0$, else back to LOOP. How many cells does the program need for a table of $n$ words? What is the largest $n$?
9. [15] Give the words of the cells $1$ and $12$ after the run of U on the table $5, 7, 2$.
10. [M20] Show that a block with only relative addresses to its own cells has the same time wherever it is placed. Give a block with an absolute address that is wrong after the move.

### Lean

The values of expressions and symbols are in `TAOCP.MIX.Asm.Ctx.expr` and `TAOCP.MIX.Asm.Syms.lookup`, with `TAOCP.MIX.Asm.Syms.define` for the labels and the local symbols `nH`, `nB`, `nF`. The project has no model of S8A.

### Notes and history

Indexing by the modification of an instruction was the normal technique of the first stored program machines. The index register took this work over, and from then on the program could stay unchanged during its run. TAOCP Section 1.3.2 describes the local symbols and the literal constants of MIXAL, and the writers of programs in the book use them in every listing.
