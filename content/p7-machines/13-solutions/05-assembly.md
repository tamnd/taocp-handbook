---
title: Solutions to Chapter 5
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 5: Assembly language and addresses

### Section 5.1: The assembler

**Exercise 5.1-1.** The ORG sets $\ell = 4$. The line A is placed at the cell $4$ and makes $100 + 7 = 107$. The line B is placed at the cell $5$ and makes $300 + 4 = 304$, since A has the value $4$.

**Exercise 5.1-2.** The ORG sets $\ell = 2$, so each place of Q moves by $2$: LOOP $= 2$, DONE $= 10$, K $= 11$, S $= 12$, ONE $= 13$.

**Exercise 5.1-3.** The three lines are at $0, 1, 2$. The ORG sets $\ell = 10$, the next two lines are at $10$ and $11$, and X is placed at $12$.

**Exercise 5.1-4.** The line has no label, so the value $3$ is given to no symbol, and $\ell$ does not change. The line has no effect, and it is probably a mistake of the writer. The assembler should report an error.

**Exercise 5.1-5.** Take two word lines $i < j$. If no ORG is between them, then each word line between them adds $1$ to $\ell$, and the line $i$ itself adds $1$ before the next line, so $\ell$ at the line $j$ is larger than $\ell$ at the line $i$. The two lines are in different cells. So two lines in the same cell need an ORG between them, and the ORG must set $\ell$ to at most the cell of the line $i$. A source: `ORG 0`, `HLT`, `ORG 0`, `HLT`, `END`. Both HLT are placed at the cell $0$.

**Exercise 5.1-6.** The source is

```
      ORG  0
TOP   LDA  Y
      JZ   FIN
      SUB  ONE
      STA  Y
      LDA  P
      ADD  X
      STA  P
      JMP  TOP
FIN   HLT
      ORG  12
X     CON  7
Y     CON  2
P     CON  0
ONE   CON  1
      END
```

The table is TOP $= 0$, FIN $= 8$, X $= 12$, Y $= 13$, P $= 14$, ONE $= 15$. The words are $113, 608, 415, 213, 114, 312, 214, 500, 0$ for the cells $0$ to $8$, and $7, 2, 0, 1$ for the cells $12$ to $15$. They agree with the table of Definition P7.2.16 when $x = 7$ and $y = 2$. The run of this memory gives $M[14] = 14$ at the time $32$.

**Exercise 5.1-7.** The line `ORG LATER` is an error: the value of LATER is not known when the line is read. A second `X EQU 5` is an error, since X is defined twice. A `JMP` with no operand is an error, since only HLT has no operand. A line `ONE CON 1` that starts with a blank has no label, so the assembler reads ONE as the operation, which does not exist. It is an error.

**Exercise 5.1-8.** Put `JMP LOOP` at the cell $0$ and then `ORG 3`. The source starts with `ORG 0`, `JMP LOOP`, `ORG 3` and continues as Q. The cells $0$ to $3$ hold $503, 0, 0, 112$. The time is $1$ for the JMP and $14 \cdot 4 + 4 = 60$ for Q with $K = 4$, so $61$.

**Exercise 5.1-9.** Let $K_0$ be the first value of K. The invariant at the line LOOP: $K = k$ with $0 \le k \le K_0$ and $S = K_0(K_0+1)/2 - k(k+1)/2$. At the start $k = K_0$ and $S = 0$. A pass with $k > 0$ adds $k$ to $S$, and $K_0(K_0+1)/2 - k(k+1)/2 + k = K_0(K_0+1)/2 - (k-1)k/2$, and it sets $K = k - 1$. So the invariant holds again. A pass costs $2 + 1 + 2 + 2 + 2 + 2 + 2 + 1 = 14$. The pass with $k = 0$ costs $2 + 1 + 1 = 4$ and halts. The passes with $k > 0$ number $K_0$. So the time is $14 K_0 + 4$ and $S = K_0(K_0+1)/2$ at the end. The largest value in $A$ is the final $S$, which is $990$ for $K_0 = 44$, so there is no fault. For $K_0 = 45$ the sum $45 + 44 + \dots + 9 = 999$ is stored in S after $37$ passes, and the ADD of the next pass ($k = 8$) gives $1007 > 999$. The machine faults in the pass $38$. A run of the program agrees.

### Section 5.2: Addresses

**Exercise 5.2-1.** The line is at the cell $9$, so the address is $9 - 2 = 7$ and the word is $507$.

**Exercise 5.2-2.** The literal is placed at the cell of END, so at the cell $13$. The line makes $313$.

**Exercise 5.2-3.** The line `JMP 1B` at the cell $7$ goes to the nearest `1H` before it, which is the cell $6$. The line `JZ 1F` at the cell $3$ goes to the nearest `1H` after it. The `1H` at the cell $2$ is before it, so the nearest after is the cell $6$. Both lines go to the cell $6$.

**Exercise 5.2-4.** The literals in the order of the first use are $3, 4, 5$. The second use of $3$ takes no new cell. They are placed at the cells $12, 13, 14$, so the literals take $3$ cells.

**Exercise 5.2-5.** In pass 1 the operand of an ORG is needed at once to set $\ell$, because the places of all later lines depend on it. The label LATER gets its value from the place of a later line, and this place depends on $\ell$ after the ORG. So the value of LATER depends on the value of the ORG, which depends on LATER. Pass 1 needs the value at the line, which means that every symbol in the operand of an ORG or an EQU must be defined on an earlier line.

**Exercise 5.2-6.** The code is $9$ words, the table is at the cells $9$ to $12$, SUM is at $13$, ONE at $14$, and LAST at $15$ with the value $300 + 13 = 313$. The words are $113, 309, 213, 101, 314, 201, 415, 700, 0$ for the cells $0$ to $8$, then $1, 2, 3, 4, 0, 1, 313$. The run gives $SUM = 10$. The time is $15 \cdot 4 + 1 = 61$. The run agrees.

**Exercise 5.2-7.** Let $t_0, \dots, t_{n-1}$ be the table. The invariant at LOOP after $j$ passes: $SUM = t_0 + \dots + t_{j-1}$ and the word at GET is $309 + j$. At the start both hold with $j = 0$. A pass loads SUM, adds the cell $9 + j$, which is $t_j$ by the word of GET, and stores SUM. It loads GET, adds $1$ and stores it, so the word is $309 + (j + 1)$. Then SUB LAST gives a negative number only if $309 + j + 1 < 300 + 9 + n$, that is $j + 1 < n$, so the loop repeats exactly when more elements remain. This is the invariant for $j + 1$. The code takes $9$ cells, the data $n + 3$ cells, so $12 + n \le 16$ and $n \le 4$.

**Exercise 5.2-8.** The code has $12$ words: LDA SUM, ADD TAB, STA SUM, LDA GET, ADD ONE, STA GET, LDA CNT, SUB ONE, STA CNT, a JZ to the HLT, a JMP LOOP and the HLT. The data has $n$ table cells, SUM, ONE and CNT. The program needs $12 + n + 3 = 15 + n$ cells. It fits in $16$ cells only for $n = 1$. The version of U with LAST needs $12 + n$ cells and so allows $n = 4$, which is why the writer chose it.

**Exercise 5.2-9.** The cell $1$ holds $312$ (ADD 12), since GET was increased three times from $309$. The cell $12$ holds $14$, the sum.

**Exercise 5.2-10.** The time of a run is the sum of the costs of the instructions that run, and the cost depends on the operation only. In a block whose addresses are relative to its own cells, each jump goes to the same instruction of the block after a move, by the theorem of the section. So the instructions that run, and their order, are the same, and the time is the same. A counter example with an absolute address: the block `LDA 2`, `HLT`, `CON 7` at the cells $0$ to $2$ loads the cell $2$ and so loads $7$. Moved by $4$ cells, the word of the first line is still $102$ unless a loader changes it, and it loads the cell $2$, which is outside the block and holds $0$ there.

### Section 5.3: A two pass assembler

**Exercise 5.3-1.** Pass 1 gives $\ell$ after the lines $0, 1, 2, 3, 4, 5, 6, 7$ for the lines ORG, LDA, ADD, STA, HLT, A, B, C and the table A $= 4$, B $= 5$, C $= 6$, with $c_e = 7$ and no literal. Pass 2 gives $M = [104, 305, 206, 0, 3, 4, 0, 0, \dots]$. The run: LDA $2$, ADD $2$, STA $2$, HLT $1$, so the time is $7$ and $M[6] = 7$.

**Exercise 5.3-2.** The two HLT are placed at the cells $5$ and $6$, so $c_e = 7$.

**Exercise 5.3-3.** The table is LOOP $= 0$, GET $= 1$, TAB $= 9$, SUM $= 12$, ONE $= 13$, LAST $= 14$, and $c_e = 15$. The two CON lines after TAB have no label.

**Exercise 5.3-4.** The line EQU gives X the value $5$ and does not change $\ell$. The line ORG sets $\ell = 6$. The LDA is placed at the cell $6$ and its word is $100 + 5 = 105$.

**Exercise 5.3-5.** Each pass takes the lines in order, once each, and the lines are $m$ at most, so the two passes take at most $2m$ steps of lines. Each word line is written to one cell and each different literal to one more cell, and by the check in pass 2 no cell is written twice. So the number of cells written is the number of word lines plus the number of different literals.

**Exercise 5.3-6.** Take `ORG 3`, `X CON 9`, `ORG 0`, `LDA =1=`, `ADD X`, `HLT`, `END`. The ORG sets $\ell = 0$ again, the three lines are at $0, 1, 2$, and $c_e = 3$. The literal goes to the cell $3$, which holds X. Pass 2 step 3 reports the cell as filled before.

**Exercise 5.3-7.** In pass 1, a line `L DAT k` defines its label L with the value $\ell$ and then sets $\ell \leftarrow \ell + k$. It is not a word line. The value $k$ must be known at the line, as for an ORG. In pass 2 the line makes no word, and the $k$ cells stay $0$. The new rule for the place: the place of a word line is the value of the last ORG plus the number of word lines since, plus the sum of the $k$ of the DAT lines since.

**Exercise 5.3-8.** The assembler reads each line, writes the word with the address $0$ for a symbol that is not yet defined, and adds the pair (the cell, the symbol) to the list. When a label is defined, it adds the value to the address of each entry with this symbol and removes the entries. At the end of the line 9 of R: GO is defined at the line 2, and no entry for it was made. The JZ 2F at the cell $1$ was entered at the line 3 and resolved at the line 7, when `2H` was defined at the cell $5$. The list at the end of the line 9 has X at the cells $0$ and $3$, Y at the cell $6$, and the literal $1$ at the cell $2$ and the literal $7$ at the cell $5$. The entries for the literals wait for the END.

**Exercise 5.3-9.** The table is Q $= 4$, and the local symbol `1H` at the cell $3$. The words are $104, 603, 204, 0, 5$ for the cells $0$ to $4$. The run loads $5$, does not jump since $A \ne 0$, stores $5$ in Q and halts. The time is $2 + 1 + 2 + 1 = 6$.

**Exercise 5.3-10.** The $n$ word lines are at $0, \dots, n - 1$, and the $t$ literals are placed at $n, \dots, n + t - 1$ at the END. So the program uses $n + t$ cells and they are all different. They are in the memory exactly when $n + t - 1 \le 15$, that is $n + t \le 16$. For $n = 15$ and $t = 2$ the cells are $0$ to $16$ and the second literal has the address $16$. The first check that fails is in pass 2 step 2, at the first line that uses the second literal: its address $16$ is not in $0, \dots, 15$. The check of step 3 for the cell $16$ comes after.
