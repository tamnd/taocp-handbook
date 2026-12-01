---
title: A two pass assembler
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## A two pass assembler

### Statement

This section writes the assembler for S8A as an algorithm, proves that it makes the program that the source means, and runs it by hand.

**Definition P7.5.29 (the meaning of a source).** Let a source have lines $1, \dots, m$, with the END at the line $e$. The *placement* of the source is the function $c(i)$ that gives to each word line $i < e$ the cell of the placement rule of section 1. The *literals* $\lambda_1, \dots, \lambda_t$ are the different literal constants in the order of their first use. The *meaning* of the source is the memory $M$ of sixteen cells where the cell $c(i)$ holds the word that the line $i$ makes, the cell $c_e + k - 1$ holds the value of $\lambda_k$, with $c_e$ the counter at END, and every other cell holds $0$. The words are computed with the final symbol table.

**Example P7.5.30 (a short source).** The source `ORG 0`, `LDA A`, `ADD B`, `STA C`, `HLT`, `A CON 3`, `B CON 4`, `C CON 0`, `END` has $c = 0, 1, 2, 3, 4, 5, 6$ for its seven word lines and no literal. Its meaning is $M = [104, 305, 206, 0, 3, 4, 0, 0, \dots, 0]$.

**Example P7.5.31 (a literal).** The source `ORG 0`, `LDA =2=`, `ADD =2=`, `HLT`, `END` has three word lines at $0, 1, 2$, $c_e = 3$ and one literal $\lambda_1 = 2$. Its meaning is $M = [103, 303, 0, 2, 0, \dots, 0]$.

**Algorithm P7.5.32 (pass 1).** Input: the lines of the source. Output: the symbol table, the place $w_i$ of each line, the list of literals and their addresses.

1. Set $\ell \leftarrow 0$. Empty the symbol table, the list of literals and the lists of local symbols.
2. For $i = 1, 2, \dots$ do this. Set $w_i \leftarrow \ell$. If the operation is END, go to step 3. If it is EQU, define the label with the value of the operand (an error if there is no label or the label is defined) and take the next line. If the line has a label, then for a local label `nH` add $(i, \ell)$ to the list of the digit $n$, and for any other label define it with the value $\ell$ (an error if it is defined already). If the operation is ORG, set $\ell \leftarrow$ the value of the operand (an error if it uses a symbol that is not defined yet). Otherwise the line is a word line: if its operand is a literal that is not in the list, add it, and set $\ell \leftarrow \ell + 1$.
3. Set $c_e \leftarrow \ell$. Give the $k$-th literal of the list the address $c_e + k - 1$ and enter it in the table.

**Algorithm P7.5.33 (pass 2).** Input: the output of pass 1. Output: the memory $M$.

1. Set all $16$ cells of $M$ to $0$.
2. For each line $i$ before the END with a mnemonic or with CON do this. Compute the value $v$ of the operand: a number, the table value of a symbol, $w_i$ for `*`, the address of a literal, the place of the nearest `nH` before $i$ for `nB` and after $i$ for `nF`, and the signed sum of the terms. For CON the word is $v$. For a mnemonic with the code $op$ the word is $100 \cdot op + v$, and $v$ must be in $0, \dots, 15$. For HLT the operand is absent and $v = 0$. Put the word in the cell $w_i$. It is an error if $w_i \ge 16$ or the cell was filled before.
3. Put the value of the literal $\lambda_k$ in the cell $c_e + k - 1$. It is an error if this cell is not in $0, \dots, 15$, or was filled before.

Lean: the two passes for MIX are `TAOCP.MIX.Asm.pass1` and `TAOCP.MIX.Asm.assemble`. The project has no definition for S8A.

**Theorem P7.5.34 (the assembler is correct).** If pass 1 and pass 2 report no error, the memory $M$ that they make is the meaning of the source. If one of them reports an error, the source has no meaning in the sense of the definition. Both passes stop after at most $m$ lines.

*Proof.* Stop: each pass takes the lines in the order $1, 2, \dots$, one at a time, and leaves the loop at END or after line $m$, so it makes at most $m$ steps. The literal list has at most $m$ entries, so step 3 of each pass has at most $m$ steps.

Invariant of pass 1, after the line $i$ has been taken: $\ell$ is the counter by the placement rule after the line $i$, and the table holds the value of each label of the lines $1, \dots, i$. At the start $\ell = 0$ and the table is empty. A word line gives the label $\ell$ and then adds $1$. An ORG sets $\ell$ to the value of its operand, which is known by the rule of the step. An EQU gives its label the value of the operand and leaves $\ell$. A line with no label and no counter change leaves both. Each case agrees with the definition of the placement, so the invariant holds again. At the END the table holds all labels and $w_i = c(i)$ for each word line.

In pass 2, each word is computed from the final table. By the theorem of the section 2 the table is the same whatever the operands of the word lines are, so every forward reference has its true value. The word of a line is therefore $100 \cdot op + v$ with the value that the definition gives. Each word is written to $c(i)$. The literals are written at $c_e + k - 1$, as in the definition. No cell is written twice, since the check of the steps 2 and 3 reports it, so the memory is the meaning. If a check fails, then the rule of the definition cannot be met: the symbol is not defined, a label is defined twice, or two words need the same cell. $\square$

**Analysis P7.5.35 (cost of the assembler).** Search the table by comparing the symbol with each entry in turn. Let $s$ be the number of entries at the end. Each step of pass 1 makes at most one search for a definition, and at most one for an ORG or EQU operand. A step of pass 2 makes at most one search. So pass 1 makes at most $2 m s$ comparisons and pass 2 at most $m s$. A table sorted by name, searched by halving, needs about $\log_2 s$ comparisons for each search. Chapter 7 returns to tables.

### Examples

**A hand run.** The source R sets $Y = 7$ after it counts $X$ down to $0$.

```
      ORG  0
GO    LDA  X
      JZ   2F
      SUB  =1=
      STA  X
      JMP  GO
2H    LDA  =7=
      STA  Y
      HLT
      ORG  12
X     CON  3
Y     CON  0
      END
```

Pass 1 takes the lines in order. The table gives $w_i$, the counter after the line, and what the line adds.

| line | text | $w_i$ | $\ell$ after | added to the tables |
|---|---|---|---|---|
| 1 | ORG 0 | 0 | 0 | |
| 2 | GO LDA X | 0 | 1 | GO $= 0$ |
| 3 | JZ 2F | 1 | 2 | |
| 4 | SUB =1= | 2 | 3 | literal $\lambda_1 = 1$ |
| 5 | STA X | 3 | 4 | |
| 6 | JMP GO | 4 | 5 | |
| 7 | 2H LDA =7= | 5 | 6 | local $2$: $(7, 5)$; literal $\lambda_2 = 7$ |
| 8 | STA Y | 6 | 7 | |
| 9 | HLT | 7 | 8 | |
| 10 | ORG 12 | 8 | 12 | |
| 11 | X CON 3 | 12 | 13 | X $= 12$ |
| 12 | Y CON 0 | 13 | 14 | Y $= 13$ |
| 13 | END | 14 | | $c_e = 14$: $\lambda_1$ at $14$, $\lambda_2$ at $15$ |

Pass 2 computes the words. The line 3 has `2F`, the nearest `2H` after it, which is the line 7 at the cell $5$.

| cell | line | operand value | word |
|---|---|---|---|
| 0 | LDA X | 12 | 112 |
| 1 | JZ 2F | 5 | 605 |
| 2 | SUB =1= | 14 | 414 |
| 3 | STA X | 12 | 212 |
| 4 | JMP GO | 0 | 500 |
| 5 | LDA =7= | 15 | 115 |
| 6 | STA Y | 13 | 213 |
| 7 | HLT | 0 | 0 |
| 12 | X CON 3 | 3 | 3 |
| 13 | Y CON 0 | 0 | 0 |
| 14 | literal $\lambda_1$ | | 1 |
| 15 | literal $\lambda_2$ | | 7 |

The memory is $[112, 605, 414, 212, 500, 115, 213, 0, 0, 0, 0, 0, 3, 0, 1, 7]$. A run on S8 halts with $Y = 7$ and $X = 0$ at the time $32$: three passes of the loop cost $8$ each, and the end costs $2 + 1 + 2 + 2 + 1 = 8$, so $3 \cdot 8 + 8 = 32$.

**Errors.** The source `A LDA B`, `A STA B`, `END` has an error in pass 1 at the line 2: A is defined twice. The source `LDA Z`, `HLT`, `END` with no label Z has an error in pass 2 at the line 1: the symbol Z has no value. The source `ORG 14`, `LDA =1=`, `ADD =2=`, `END` has $c_e = 16$ and the literal cells are $16$ and $17$, outside the memory, so pass 2 reports an address error at the first line that uses a literal.

### Exercises

1. [10] Run pass 1 and pass 2 by hand on the first example of this section. Run the memory on S8 and give the time.
2. [10] What is the value of $c_e$ for the source `ORG 5`, `HLT`, `HLT`, `END`?
3. [15] Give the pass 1 table of the program U of section 2.
4. [15] A source has `X EQU 5` and the line `ORG X+1`, then `LDA X`. What are the word and the place of the LDA?
5. [M20] Prove that pass 1 and pass 2 make together at most $2 m$ steps of lines, and that the number of cells that the program uses is the number of word lines plus the number of different literals.
6. [M22] Show by a source that a literal can fall on the cell of a word line when an ORG sets the counter back. Which check of pass 2 reports it?
7. [25] Add the operation DAT $k$, which reserves $k$ cells and makes no word. Say what changes in pass 1 and in pass 2, and state the new rule for the place of a label.
8. [20] A *one pass* assembler cannot know the value of a forward reference when it reads the line. Describe a list of *fix ups* that it can keep, and run it on the source R to give the list at the end of the line 9.
9. [20] The source `ORG 0`, `LDA Q`, `JZ 1F`, `STA Q`, `1H HLT`, `Q CON 5`, `END`: give the table, the words and the run.
10. [M25] A source has $n$ word lines, no ORG and $t$ different literals. Show that the total number of cells is $n + t$, and that the source is assembled without error exactly when $n + t \le 16$ and the operands are in range. Give the first of these that fails if $n = 15$ and $t = 2$.

### Lean

The assembler of the project has the two passes of this section. `TAOCP.MIX.Asm.pass1` returns the list of cells to fill, each with its location and its line, and `TAOCP.MIX.Asm.assemble` makes the program of MIX words. They are written for the language MIXAL, with the same rules for the literals and the local symbols. The project does not state the theorem of this section.

### Notes and history

Every assembler that allows a forward reference either reads the source twice or keeps a list of the places that it must patch later. The first pass costs little in S8A, because it reads no operand except those of ORG and EQU. TAOCP Section 1.3.2 gives the assembler of MIX, which has more pseudo operations, and the project formalises it in `TAOCP.MIX.Asm`. The assembler of this section is shorter because S8A is.
