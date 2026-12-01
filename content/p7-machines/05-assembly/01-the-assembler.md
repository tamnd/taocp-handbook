---
title: The assembler
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The assembler

### Statement

**Definition P7.5.1 (an S8A line).** A *source* is a list of lines. A line has three fields: an optional *label*, an *operation* and an *operand*. A label starts in the first column of the line. The operation is one of the eight mnemonics HLT, LDA, STA, ADD, SUB, JMP, JZ, JN, or one of the four pseudo operations ORG, CON, EQU, END. The operand is an *expression*, which section 2 defines. HLT has no operand. A text after a semicolon is a comment and the assembler ignores it.

A line with a mnemonic or with CON is a *word line*: it makes one word of the program. The mnemonic LDA with the operand $a$ makes the word $100 \cdot 1 + a$, as in chapter 2. In general, the mnemonic with the code $op$ makes the word $100 \cdot op + a$. The line CON with the value $v$ makes the word $v$.

**Example P7.5.2 (a word line).** The line `LOOP LDA K` has the label LOOP, the operation LDA and the operand K. If K stands for the cell 9, the line makes the word $109$.

**Example P7.5.3 (a comment).** The line `  JZ DONE ; leave when K is zero` has no label. If DONE stands for the cell 8, the line makes $608$.

**Definition P7.5.4 (the location counter and the symbol table).** The *location counter* $\ell$ is the number of the cell where the assembler puts the next word. It starts at $0$. A word line is *placed* at $\ell$, and then $\ell$ grows by $1$. The *symbol table* is a partial map from names to integers. A label on a word line gets the value of $\ell$ at the line, before the line is placed. The value of a symbol is its *address*.

**Example P7.5.5 (a table).** Take the source `ORG 0`, `A LDA 5`, `B ADD 6`, `C HLT`. The lines A, B, C are placed at the cells $0, 1, 2$, and the table is $A = 0$, $B = 1$, $C = 2$.

**Example P7.5.6 (a gap).** Take `ORG 0`, `HLT`, `ORG 5`, `X CON 3`. The HLT is at cell $0$, the second ORG sets $\ell = 5$, and X gets $5$. The cells $1$ to $4$ are not placed and hold $0$.

**Definition P7.5.7 (the pseudo operations).** A pseudo operation gives an order to the assembler. It makes no instruction.

| operation | effect |
|---|---|
| ORG $e$ | set $\ell \leftarrow e$. The value of $e$ must be known when the line is read. |
| CON $e$ | make a word line with the value $e$. |
| EQU $e$ | give the label of the line the value $e$. The line makes no word, and $\ell$ does not change. |
| END | end the source. The assembler places the literal constants of section 2 at $\ell, \ell + 1, \dots$ |

**Example P7.5.8 (EQU).** The line `N EQU 3` gives $N = 3$. The line `ORG N+4` sets $\ell = 7$.

**Example P7.5.9 (CON).** The line `ONE CON 1` places the word $1$ and gives ONE the cell where it is placed. The line `NEG CON 0-5` places the word $-5$.

**Theorem P7.5.10 (the location of a label).** Let a source have no ORG. Then the label of the $j$-th word line (counting from $0$) has the address $j$. In general, let the last ORG before a word line have the value $o$, and let there be $r$ word lines between the ORG and the line. Then the line is placed at $o + r$.

*Proof.* The counter starts at $0$, so the first word line is placed at $0$. A word line that is placed at $\ell$ leaves $\ell + 1$, and no other line except ORG changes $\ell$. By induction on the number of word lines since the last ORG, the line with $r$ word lines before it, after the ORG, is placed at $o + r$. With no ORG the starting value is $0$. $\square$

### Examples

**Why two passes.** The program Q below adds $K + (K - 1) + \dots + 1$ into S.

```
      ORG  0
LOOP  LDA  K
      JZ   DONE
      ADD  S
      STA  S
      LDA  K
      SUB  ONE
      STA  K
      JMP  LOOP
DONE  HLT
K     CON  4
S     CON  0
ONE   CON  1
      END
```

The line `JZ DONE` is the second line, and DONE is the label of a line much later. When the assembler reads the JZ, it does not know the address of DONE. This is a *forward reference*. The assembler solves it by reading the source twice. In the first pass it only counts the word lines and fills the symbol table. In the second pass every symbol has its value, and it makes the words.

**Pass 1 on Q.** The table gives $\ell$ before each line and the symbol that the line defines.

| line | text | $\ell$ before | defines |
|---|---|---|---|
| 1 | ORG 0 | 0 | |
| 2 | LOOP LDA K | 0 | LOOP = 0 |
| 3 | JZ DONE | 1 | |
| 4 | ADD S | 2 | |
| 5 | STA S | 3 | |
| 6 | LDA K | 4 | |
| 7 | SUB ONE | 5 | |
| 8 | STA K | 6 | |
| 9 | JMP LOOP | 7 | |
| 10 | DONE HLT | 8 | DONE = 8 |
| 11 | K CON 4 | 9 | K = 9 |
| 12 | S CON 0 | 10 | S = 10 |
| 13 | ONE CON 1 | 11 | ONE = 11 |
| 14 | END | 12 | |

**Pass 2 on Q.** With the table LOOP $= 0$, DONE $= 8$, K $= 9$, S $= 10$, ONE $= 11$, the lines give the cells $0$ to $11$ the words $109, 608, 310, 210, 109, 411, 209, 500, 0, 4, 0, 1$. The cells $12$ to $15$ hold $0$. A run of this memory on S8 halts with $S = 10$ at time $60$. The time agrees with $14 K + 4$ of chapter 2, since each pass of the loop costs $14$ and the last test costs $4$, and $14 \cdot 4 + 4 = 60$.

**Moving the code.** Put `ORG 3` in place of `ORG 0`. The table becomes LOOP $= 3$, DONE $= 11$, K $= 12$, S $= 13$, ONE $= 14$, and the words move: the cell $3$ holds $112$ and the cell $10$ holds $503$. The source did not change in any other line. The assembler did the work of renumbering. S8 starts at cell $0$, which now holds $0$ (HLT). So the program halts at once, with the time $1$.

### Exercises

1. [10] What are the words of the source `ORG 4`, `A LDA 7`, `B ADD A`, and at which cells?
2. [10] Give the symbol table of Q after pass 1 if the first line is `ORG 2`.
3. [15] A source has three word lines, then `ORG 10`, then two word lines, then `X CON 5`. At which cell is X?
4. [15] Why can a line `EQU 3` with no label not be useful? What should the assembler do with it?
5. [M20] Prove that two word lines are placed at the same cell only if an ORG between them sets the counter back. Give a source where it happens.
6. [20] Write the program T of chapter 2 as a source with labels, with the data in the cells $12$ to $15$ by ORG. Give its words and check that they are the table of Definition P7.2.16.
7. [20] Which of the following lines are errors for the assembler of this section? `ORG LATER` where LATER is defined on a later line. `X EQU 5` twice in a source. `JMP` with no operand. `ONE CON 1` with a blank label field before it.
8. [20] Change Q so that its code stays at the cells $3$ to $11$, but the program still works: add a line at the cell $0$. Give the line, the new words of the cells $0$ to $3$ and the time of the run.
9. [M22] Prove that Q halts with $S = K(K+1)/2$ and the time $14K + 4$ when the first value of K is in $0 \le K \le 44$, and that it faults for $K = 45$.

### Lean

The assembler of the project is `TAOCP.MIX.Asm`. The first pass is `TAOCP.MIX.Asm.pass1`: it runs the location counter, defines the labels and collects the literal constants. The whole assembly is `TAOCP.MIX.Asm.assemble`. They work on MIX source, not on S8A. The project has no model of S8A.

### Notes and history

The first assemblers of the 1950s replaced the numbers of operations by short names, and then the numbers of cells by symbols. The symbol table and the two passes were already the standard design in the early assemblers. TAOCP Section 1.3.2 introduces the language MIXAL with the same fields.
