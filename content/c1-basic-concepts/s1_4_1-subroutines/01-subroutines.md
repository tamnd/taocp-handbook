---
title: Subroutines
follows: "1.4.1"
nodes: [1.4.1-def-subroutine, 1.4.1-thm-linkage, 1.4.1-thm-time, 1.4.1-thm-save-register, 1.4.1-(1), 1.4.1-(2), 1.4.1-(3), 1.4.1-(4), 1.4.1-(5), 1.4.1-(6), 1.4.1-(7), 1.4.1-(9), 1.4.1-(10)]
sources: []
reads_with: []
requires: [P1, C1.1.3.1, C1.1.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Subroutines

### Overview

Suppose the same dozen instructions are needed in twenty places of a program. Writing them twenty times wastes memory, and a subroutine avoids that: the dozen instructions are written once, and each of the twenty places jumps to them and is jumped back to afterwards. The difficulty is the return. The subroutine does not know which of the twenty places called it, so the caller must hand over the address to return to. MIX does this with the jump register rJ, which every taken jump fills with the address of the next instruction, and with one instruction, STJ, that copies rJ into the subroutine's own last instruction. Section 1.4.1 works this out, and then asks of every subroutine what it saves and what it costs: the answer to the first question is a count of memory words, and the answer to the second is a count of cycles. It also says how a subroutine must be described, so that a caller never needs to read its code, and it shows three places to pass arguments: registers, fixed cells, and the words after the call. Extra entrances, extra exits, the limit on nested calls and a four-step method for writing a long program complete the section.

The section builds on the registers, the jump instructions and STJ of Section 1.3.1 and on the language of Section 1.3.2. Its running example is the subroutine for the largest of $n$ words that Section 1.3.2 also uses. Here it gets a listing of its own with fixed addresses, so that every count about it can be followed instruction by instruction.

### The ideas

Start with the return address. A taken jump other than JSJ leaves in rJ the address of the instruction that follows it. A subroutine therefore begins with STJ, which copies rJ into the address part of its own last instruction; that instruction is a jump to itself, and after the copy it is a jump to the place after the call. The whole mechanism is this one copy. It also explains a restriction: the subroutine owns a single cell for the return address, so it cannot be running twice at the same moment.

What does the trick buy? A piece of code of $k$ words that is needed in $m$ places takes $mk$ words if it is copied each time. As a subroutine it takes $k$ words, two more for the linkage, and one call word in each place, so the saving is $(m-1)(k-1)-3$ words, and each call costs 4 cycles more than the copy would. If a call needs $c$ words, the saving becomes $(m-1)(k-c)-c-2$. These counts describe an ideal case, because a subroutine must handle every case that can arise, while a copy in the text may use facts about its own place and be shorter.

Once a subroutine exists, one instruction does a whole task, and the subroutine extends the machine as the instructions of Section 1.3.1 define it. It then deserves a definition as exact as theirs: what it needs at entry, what it delivers at exit, and what else it changes. A caller reasons from this description and never from the code, and a register that the description does not name keeps its value.

Arguments can be put in a register, in a fixed cell, or in the words that follow the call. The third way allows any number of arguments, because the subroutine can read them through the return address. Entrances and exits can carry information as well. A subroutine may have several first instructions, where each extra one sets a register to a fixed value and then joins the main code, and it may return to one of several places, chosen for instance by adding a small number to the return address.

The single cell for the return address sets a limit. If a subroutine is entered a second time before it has left, the first address is overwritten and lost, so subroutines with this linkage are not recursive. Chapter 8 of the book treats the general case, and Section 1.4.1 only states the limit.

Finally, a long program is best written in two directions. Sketch it from the top down to find which subroutines it needs, write the real code from the bottom up, look at all the calls of each subroutine to see whether its specification suits them, and then test. The method allows a complete restart after the third step, but it asks the programmer not to keep returning to the first two for ever.

### Definitions, results and proofs

The words of the section need a definition before the counts can be stated, though the definition is little more than a list of names.

**Definition C1.1.4.1.1 (subroutine, calling sequence, entrance, exit, TAOCP Section 1.4.1).** A subroutine is a block of instructions that a program may enter from several places and that returns control to the place of the entry. The first instruction that runs when the block is entered is an entrance. The instruction that leaves the block is an exit. The code of the caller that transfers control to the entrance, with the code that prepares the arguments, is the calling sequence. A value that changes from one call to the next is a parameter of the subroutine. The value that a caller supplies in one call is an argument.

Node: 1.4.1-def-subroutine · Lean: not yet stated

The words are simple, but the mechanism behind the return is exact and worth a theorem. In MIX the transfer to a subroutine is a jump that is taken, and it leaves in rJ the address of the instruction after the jump. The return is a jump whose address was set to that value. The next theorem says that the linkage with STJ achieves precisely this, and the proof rests on one fact: STJ stores only the sign and the two low bytes of rJ, so the operation and index bytes of the exit instruction survive the store.

**Theorem C1.1.4.1.2 (the linkage of a subroutine).** Let a subroutine begin with the instruction STJ EXIT, where EXIT is the address of a cell that holds a jump with index $0$, and let no other instruction of the subroutine change the address part of the cell EXIT. Let a jump that is not JSJ and that is taken, at the address $p$, enter the subroutine. Then the instruction at EXIT jumps to $p+1$, when it runs.

Node: 1.4.1-thm-linkage · Lean: not yet stated

*Proof.* The jump at $p$ is taken, so it sets rJ to $p+1$. The entrance is the instruction STJ EXIT, whose field is $(0{:}2)$. It stores the sign and the two low bytes of rJ in the sign and the address bytes of the cell EXIT, and it does not touch the index byte, the field byte and the operation byte of that cell. After this, the cell is a jump with the address $p+1$ and the index $0$. By assumption nothing else changes the cell until the exit instruction runs, so the exit instruction jumps to $p+1$. The register rJ holds a positive number that is less than the size of the memory, so the stored address is a valid address. $\square$

The proof also gives the cost of the linkage: the call, the instruction STJ and the exit jump take $1$, $2$ and $1$ u.

To see the theorem at work, let a caller have JMP ABS at the address $101$, where ABS is the subroutine of the specification example below. At the entrance rJ is $102$, and the first instruction of ABS, STJ EXIT, turns the cell EXIT into a jump to $102$, so after the return the next instruction to run is the one at $102$, the instruction after the call.

With the mechanism settled, the first question of the section is what a subroutine saves. The answer depends on three numbers, the length $k$ of the code, the number $m$ of places that use it, and the length of a call.

**Theorem C1.1.4.1.3 (the saving of space, TAOCP eq. 1.4.1(2)).** Let a piece of code of $k$ words occur in $m$ places of a program, and let a call take one word. Let the subroutine have one STJ word and one exit word besides the code. Then the program with the subroutine has $m+k+2$ words for this code, the program without it has $mk$ words, and the saving is $(m-1)(k-1)-3$ words.

Node: 1.4.1-(2) · Lean: not yet stated

The proof is a count of words on each side, followed by a rearrangement that makes the sign of the difference easy to read.

*Proof.* Without a subroutine each of the $m$ places has the $k$ words, so the total is $mk$. With a subroutine each of the $m$ places has a single call word, which gives $m$ words, and the subroutine has the $k$ words of code, one word STJ and one word for the exit, which gives $k + 2$. The total is $m + k + 2$, and the difference is $mk - m - k - 2$. Now $(m-1)(k-1) = mk - m - k + 1$, so $mk - m - k - 2 = (m-1)(k-1) - 3$. $\square$

The form of the answer shows when a subroutine pays. The saving is positive if and only if $(m-1)(k-1) > 3$, and it is $-3$ when $k=1$ or $m=1$, because one factor vanishes: a single instruction, or a single place of use, never repays the two linkage words. The table gives the saving for small $m$ and $k$.

| $k \backslash m$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 2 | $-3$ | $-2$ | $-1$ | 0 | 1 | 2 | 3 | 4 |
| 3 | $-3$ | $-1$ | 1 | 3 | 5 | 7 | 9 | 11 |
| 4 | $-3$ | 0 | 3 | 6 | 9 | 12 | 15 | 18 |
| 5 | $-3$ | 1 | 5 | 9 | 13 | 17 | 21 | 25 |

A two-word block needs five places before it gains anything, while a block of five words or more gains already at the second place. For a concrete case take $k = 3$ and $m = 6$. The three words LDA A, ADD B and STA C in six places take $18$ words. With a subroutine they take $6$ call words, $3$ words of code, one STJ and one exit, which is $11$ words, and $18 - 11 = 7 = 5 \cdot 2 - 3$.

Space is bought with time, and the next theorem prices it. The idea is that the body of the subroutine is the very code that the copy would have contained, so only the linkage adds time.

**Theorem C1.1.4.1.4 (the cost of time, TAOCP Section 1.4.1).** If the subroutine is called $t$ times in a run, then the program with the subroutine takes $4t$ more cycles than the program without it, in the model of the previous theorem.

Node: 1.4.1-thm-time · Lean: not yet stated

*Proof.* In each call, three instructions run that the inline code does not have: the call JMP, which takes $1$ u, the instruction STJ, which takes $2$ u, and the exit jump, which takes $1$ u. The body of the subroutine is the same code as the inline code and takes the same time. So each call adds $1+2+1 = 4$ u, and $t$ calls add $4t$. $\square$

For the same three words, LDA A, ADD B and STA C take $2+2+2 = 6$ u inline. As a subroutine one use takes $1 + 2 + 6 + 1 = 10$ u, so the difference is $4$ u. A loop that makes $1000$ calls therefore pays $4000$ u for the saving of $7$ words found above, which is a bad bargain inside an inner loop and a good one in code that runs once.

Both theorems assumed a call of one word. When a call must also load a register or set an argument, it takes $c$ words, and the same count gives a more general formula.

**Theorem C1.1.4.1.5 (a calling sequence of $c$ words, TAOCP eq. 1.4.1(3)).** Let every call take $c$ words, with the jump among them, and let the code have $k$ words. Then the subroutine saves $mk - (mc + k + 2) = (m-1)(k-c) - c - 2$ words. For $c = 1$ this is the value of eq. 1.4.1(2).

Node: 1.4.1-(3) · Lean: not yet stated

The calling sequence is a cost that the programmer pays $m$ times, so a subroutine is useful only when its body is longer than its calling sequence. Time grows as well: each call runs the $c$ words of its calling sequence, and the linkage adds $2 + 1$ u for STJ and the exit, in place of the $4$ u of the one-word call.

*Proof.* The argument repeats the previous count with calls of $c$ words. Without a subroutine the count is $mk$. With it, the count is $mc$ for the calls, $k$ for the code and $2$ for the linkage, and the difference is $mk - mc - k - 2$. Now $(m-1)(k-c) = mk - mc - k + c$, so the difference is $(m-1)(k-c) - c - 2$. For $c = 1$ the value is $(m-1)(k-1) - 3$. $\square$

As a check, let $k = 6$, $c = 2$ and $m = 4$, for instance a call made of ENT1 n and JMP. The formula gives $(3)(4) - 4 = 8$ words. Directly, the program without the subroutine has $24$ words and the one with it has $4 \cdot 2 + 6 + 2 = 16$, and the difference is $8$.

The counts treat a subroutine as a bundle of words and cycles. A programmer who calls it needs more: a statement of what it does that holds without reading the code. That statement is what the next definition fixes.

**Definition C1.1.4.1.6 (the specification of a subroutine, TAOCP eq. 1.4.1(4)).** The specification of a subroutine has four parts: the calling sequence, the entry conditions on the registers and the cells, the exit conditions that tell what the subroutine computes, and the list of every register and cell that it changes. A subroutine meets its specification when, for every state that satisfies the entry conditions, the run from the entrance to the return reaches the place after the calling sequence with the exit conditions true, and with each register and cell outside the list unchanged.

Node: 1.4.1-(4) · Lean: not yet stated

The last clause is a frame rule: the caller may assume that anything not named is unchanged, and without it no caller could keep a value in a register across a call. The book leaves rJ and the comparison indicator out of its lists by custom, since every subroutine changes rJ and most change the indicator. This chapter names them each time, because an exact statement needs them. The specification is the interface of an extension of the machine, and it binds as firmly as the definition of an instruction.

An example shows what a complete specification contains. The subroutine ABS replaces rA by its absolute value. Its text is STJ EXIT, then JANN EXIT, then STA TMP, ENTA 0, SUB TMP, and the exit at the end. Its specification is as follows.

- Calling sequence: JMP ABS.
- Entry: rA holds any word.
- Exit: rA holds the absolute value of the old rA. The magnitude does not change, so there is no overflow.
- Changed: rA, rJ, the cell TMP, and nothing else. The comparison indicator, rX, rI1 to rI6 and the overflow toggle are unchanged.
- Time: $4$ u if rA is not negative and $9$ u if it is, without the $1$ u of the call.

Consider a run with rA $= -7$, rX $= 9$, rI2 $= 4$ and the indicator set to greater. It ends with rA $= 7$, the same rX, rI2 and indicator, the value $-7$ in TMP, and $9$ u. A run with rA $= 5$ takes $4$ u and leaves TMP alone. TMP stays in the list of changed cells even though the second run did not touch it, because the first run did, and a caller must not keep a value there.

The times can be read off the paths. For a negative rA the path runs STJ ($2$), JANN ($1$, not taken), STA ($2$), ENTA ($1$), SUB ($2$) and the exit ($1$), and $2+1+2+1+2+1 = 9$. For a nonnegative rA it runs STJ, JANN with the jump taken, and the exit, and $2 + 1 + 1 = 4$.

A specification promises that the other registers are unchanged, and a subroutine that needs one of them for its own work must therefore restore it. The cheapest way uses the same trick as the linkage itself: the saved value is planted in an instruction of the subroutine.

**Theorem C1.1.4.1.7 (the saving of a register, TAOCP Section 1.4.1).** Let a subroutine change rI3 and let the caller need rI3 back. Then two more instructions make the subroutine keep rI3: the instruction ST3 3F(0:2) at the entry, after the STJ, and the instruction 3H ENT3 * just before the exit, provided that every path to the exit goes through 3H. The extra cost is $2$ words and $3$ u per call.

Node: 1.4.1-thm-save-register · Lean: not yet stated

*Proof.* The idea is to turn the instruction ENT3 * into a constant: the store writes the old rI3 into its address part, and when control reaches it, it loads that value back. The instruction ST3 3F(0:2) stores the sign and the two bytes of rI3 in the sign and address bytes of the cell 3H. In the text that cell is the instruction ENT3 *, whose address is its own location. After the store, the cell is ENT3 with the old value $v$ of rI3 as address, and the instruction at 3H loads $v$ in rI3 again. The instruction ST3 takes $2$ u and ENT3 takes $1$ u, so the cost is $3$ u. The two instructions are two words. $\square$

Take the subroutine MAXN of the next part, add the two lines, and change its line J3Z EXIT to J3Z 3F, so that the scan leaves through 3H. Run on $n = 3$ and the data $3, 8, 5$, it leaves rI3 $= 3$ at the exit and takes $28$ u, which is $3$ u more than the $25$ u of the version without the two lines. In that version rI3 is $0$ at the exit.

### Algorithms and programs

The subroutines below make the counts concrete, and each time stated for them is the sum of the times of the instructions on the path that the run takes. The data lie in the words $X+1, \ldots, X+n$, with X $= 1000$, and the subroutines start at the address $3000$. The first one is the largest of $n$ words, and the others are variations of its linkage.

**Program C1.1.4.1.8 (the largest of n words, TAOCP eq. 1.4.1(1)).** The subroutine MAXN has the calling sequence ENT3 n and JMP MAXN, with $n \ge 1$. At the exit rA holds the largest of $X[1], \ldots, X[n]$, rI2 holds the smallest index of a word with that value, rI1 $= n$ and rI3 $= 0$. It also changes rJ, the comparison indicator and the cell EXIT, and nothing else. A second entrance MAX100 does ENT3 100 and falls into MAXN.

Node: 1.4.1-(1) · Lean: not yet stated

The subroutine scans the words from the first to the last. Register rA holds the largest word seen so far, rI2 holds its index, rI1 is the index of the word that was read last, and rI3 counts the words not yet read. A word replaces the largest one only if it is strictly greater, so the first of equal words wins. The table gives the listing with the times and the frequencies, where $u$ is the number of indices $j$ with $2 \le j \le n$ for which $X[j]$ is greater than each of $X[1], \ldots, X[j-1]$.

| Location | Line | Time | Frequency |
|---|---|---|---|
| 3000 | MAX100 ENT3 100 | 1 | 0 or 1 |
| 3001 | MAXN STJ EXIT | 2 | 1 |
| 3002 | LDA X+1 | 2 | 1 |
| 3003 | ENT2 1 | 1 | 1 |
| 3004 | ENT1 1 | 1 | 1 |
| 3005 | DEC3 1 | 1 | 1 |
| 3006 | 1H J3Z EXIT | 1 | $n$ |
| 3007 | INC1 1 | 1 | $n-1$ |
| 3008 | DEC3 1 | 1 | $n-1$ |
| 3009 | CMPA X,1 | 2 | $n-1$ |
| 3010 | JGE 1B | 1 | $n-1$ |
| 3011 | LDA X,1 | 2 | $u$ |
| 3012 | ENT2 0,1 | 1 | $u$ |
| 3013 | JMP 1B | 1 | $u$ |
| 3014 | EXIT JMP * | 1 | 1 |

A small run shows the registers moving. Let $n = 3$ and $X[1], X[2], X[3] = 3, 8, 5$, called from the address $101$ by ENT3 3 at $100$ and JMP MAXN at $101$. Then rJ is $102$ at the entrance. The table gives the state after each instruction of the subroutine, with the time counted from the entrance and with ci equal to $-1$, $0$ or $1$ for less, equal or greater.

| Step | Location | Instruction | Time | Total | rA | rI1 | rI2 | rI3 | ci | rJ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3001 | STJ EXIT | 2 | 2 | 0 | 0 | 0 | 3 | 0 | 102 |
| 2 | 3002 | LDA X+1 | 2 | 4 | 3 | 0 | 0 | 3 | 0 | 102 |
| 3 | 3003 | ENT2 1 | 1 | 5 | 3 | 0 | 1 | 3 | 0 | 102 |
| 4 | 3004 | ENT1 1 | 1 | 6 | 3 | 1 | 1 | 3 | 0 | 102 |
| 5 | 3005 | DEC3 1 | 1 | 7 | 3 | 1 | 1 | 2 | 0 | 102 |
| 6 | 3006 | J3Z EXIT | 1 | 8 | 3 | 1 | 1 | 2 | 0 | 102 |
| 7 | 3007 | INC1 1 | 1 | 9 | 3 | 2 | 1 | 2 | 0 | 102 |
| 8 | 3008 | DEC3 1 | 1 | 10 | 3 | 2 | 1 | 1 | 0 | 102 |
| 9 | 3009 | CMPA X,1 | 2 | 12 | 3 | 2 | 1 | 1 | $-1$ | 102 |
| 10 | 3010 | JGE 1B | 1 | 13 | 3 | 2 | 1 | 1 | $-1$ | 102 |
| 11 | 3011 | LDA X,1 | 2 | 15 | 8 | 2 | 1 | 1 | $-1$ | 102 |
| 12 | 3012 | ENT2 0,1 | 1 | 16 | 8 | 2 | 2 | 1 | $-1$ | 102 |
| 13 | 3013 | JMP 1B | 1 | 17 | 8 | 2 | 2 | 1 | $-1$ | 3014 |
| 14 | 3006 | J3Z EXIT | 1 | 18 | 8 | 2 | 2 | 1 | $-1$ | 3014 |
| 15 | 3007 | INC1 1 | 1 | 19 | 8 | 3 | 2 | 1 | $-1$ | 3014 |
| 16 | 3008 | DEC3 1 | 1 | 20 | 8 | 3 | 2 | 0 | $-1$ | 3014 |
| 17 | 3009 | CMPA X,1 | 2 | 22 | 8 | 3 | 2 | 0 | 1 | 3014 |
| 18 | 3010 | JGE 1B | 1 | 23 | 8 | 3 | 2 | 0 | 1 | 3011 |
| 19 | 3006 | J3Z EXIT | 1 | 24 | 8 | 3 | 2 | 0 | 1 | 3007 |
| 20 | 3014 | EXIT JMP * | 1 | 25 | 8 | 3 | 2 | 0 | 1 | 3015 |

The result is rA $= 8$ and rI2 $= 2$, the place of $8$ in $3, 8, 5$. At step 20 the cell EXIT holds a jump to $102$, because step 1 stored rJ there, so control returns to $102$. The time is $25$ u; here $u = 1$, and the formula derived below gives $6 \cdot 3 + 3 + 4 \cdot 1 = 25$. At step 10 the JGE does not jump, because $3 < 8$ leaves the indicator at less, and this is why the update lines run; at step 18 the comparison is greater, the jump is taken, and the update is skipped.

The proof of correctness needs an invariant about the loop at 1H. It says that whenever control arrives at 1H with rI3 equal to $r$, then rI1 $= n - r$, rA is the largest of $X[1], \ldots, X[n-r]$, and rI2 is the smallest index of a word of that value in that range. At the first arrival, $r = n - 1$, since the lines at $3002$ to $3005$ have set rA $= X[1]$, rI2 $= 1$, rI1 $= 1$ and rI3 $= n - 1$, so the invariant holds. Suppose that it holds for some $r$. If $r = 0$, the line J3Z jumps to the exit, and the invariant says that rA is the largest of all $n$ words and rI2 is its smallest index, which is the specification. If $r > 0$, then INC1 gives rI1 $= n - r + 1$, DEC3 gives rI3 $= r - 1$, and CMPA compares rA with $X[n-r+1]$. If rA $\ge X[n-r+1]$ the line JGE goes to 1H, and the largest value and its smallest index do not change, since the new word is not larger. If rA $< X[n-r+1]$, the lines at $3011$ and $3012$ put the new word and its index in rA and rI2, and the new word is strictly larger than all that came before, so its index is the smallest one with that value. In both cases the invariant holds for $r - 1$. The value of rI3 goes down by one at each pass, so after $n - 1$ passes it is $0$ and the subroutine leaves. The registers rX, rI4, rI5 and rI6 are never named in the code, so they are unchanged, and the only cell that the code stores into is EXIT.

For the running time, count how often each line runs. The line 1H runs once for each value $r = n-1, \ldots, 0$, which is $n$ times. The lines from INC1 to JGE run for $r = n-1, \ldots, 1$, which is $n - 1$ times. The three lines of the update run $u$ times, by the definition of $u$. The sum is
$$(2 + 2 + 1 + 1 + 1) + n \cdot 1 + (n-1)(1 + 1 + 2 + 1) + u(2 + 1 + 1) + 1 = 6n + 4u + 3,$$
where the first group is for the lines at $3001$ to $3005$, and the last term is for the exit jump. The call JMP MAXN adds $1$ u, and the entrance MAX100 adds the $1$ u of ENT3. The time is least when $X[1]$ is the largest ($u=0$), which gives $6n+3$, and it is greatest when the words increase ($u = n-1$), which gives $10n - 1$.

The extra entrance MAX100 deserves a closer look, since it shows that a subroutine can have several doors into one body.

**Program C1.1.4.1.9 (the second form, TAOCP eq. 1.4.1(5)).** The entrances MAX100 and MAXN above are the second form of the subroutine. The first instruction ENT3 100 does not change rJ, and the next instruction is the STJ of MAXN. So a call of MAX100 and a call of MAXN with rI3 $= 100$ do the same work, and the subroutine is one body with two entrances.

Node: 1.4.1-(5) · Lean: not yet stated

The listing relies on the fact that ENT3 is not a jump, so it leaves rJ as the call set it. The order of the first lines matters too: the extra entrance sets the register and then reaches STJ, so the return address is saved after the call and not before it.

*Proof.* The instruction ENT3 100 sets rI3 to $100$ and does not change rJ, rA or the indicator. Then the body is the one of MAXN with $n = 100$, and the correctness of MAXN gives the correctness of MAX100. The time is the time of MAXN for $n = 100$, plus $1$ u. $\square$

The two doors agree in practice as well. In $50$ random sets of $100$ words in $X[1], \ldots, X[100]$, the call JMP MAX100 at $100$ returns to $101$ every time, with the largest word in rA and its smallest index in rI2, and in $50$ random sets of $4$ words the call ENT3 4 with JMP MAXN does the same for $n=4$.

A second extra entrance cannot fall through into MAXN, since only one entrance can sit directly before it. It must jump, and the jump must not disturb rJ.

**Program C1.1.4.1.10 (a third entrance, TAOCP eq. 1.4.1(6)).** A third entrance MAX50 can be placed before the other two. It has the instructions ENT3 50 and JSJ MAXN. The instruction JSJ jumps to MAXN and leaves rJ unchanged.

Node: 1.4.1-(6) · Lean: not yet stated

A plain JMP would put the address of the next word of MAX50 in rJ, and STJ would then store this wrong address instead of the caller's. JSJ jumps and leaves rJ as the call set it, which is exactly what the entrance needs. Exercise 1.4.1-2 asks for a way that does not use JSJ.

*Proof.* The call JMP MAX50 makes rJ the address after the call. Neither ENT3 nor JSJ changes it, so at MAXN the STJ stores the address of the caller, and the rest is the proof of the previous program. $\square$

With all three entrances in place, in $50$ random data sets of the right size for each of the calls JMP MAX100, JMP MAX50 and ENT3 4 with JMP MAXN, every call returns to the word after it with the largest value in rA and its smallest index in rI2.

The argument has so far travelled in a register. The next program shows the third home for arguments, the word after the call, and here the subroutine must use the return address as a pointer before it can use it as a return.

**Program C1.1.4.1.11 (the arguments after the call, TAOCP eqs. 1.4.1(7) and (8)).** The calling sequence JMP MAXA followed by a word CON n gives the argument in the word after the call. The subroutine MAXA reads that word through the return address and returns to the word after it.

Node: 1.4.1-(7) · Lean: not yet stated

The first instruction STJ *+1 stores rJ in the address part of the next instruction. That instruction is ENT1 *, which now loads rI1 with the return address, that is, with the address of the word CON n. The instruction LD3 0,1 reads the argument. The subroutine then adds $1$ to rI1, so rI1 holds the address after the argument, and ST1 EXIT(0:2) puts this address in the exit instruction. The body that follows is the body of MAXN.

*Proof.* At the entrance rJ is the address $p+1$ of the word after the call, which holds the argument. The instruction STJ *+1 changes the address part of the instruction at the next address, so that this instruction is ENT1 $p+1$. It sets rI1 to $p+1$, and the load reads the argument, which is the word at $p+1$ when index 1 is added to the address $0$. Then the increase gives $p+2$, and the store ST1 EXIT(0:2) makes the exit a jump to $p + 2$. After this the subroutine runs as MAXN with rI3 $= n$. So the return goes to $p+2$, as the calling sequence requires. $\square$

Take the call at $100$ and the word CON 5 at $101$. After STJ the instruction ENT1 holds $101$, so rI1 becomes $101$ and LD3 0,1 gives rI3 $= 5$. After INC1 1 the register rI1 is $102$, and the exit jump goes to $102$, past the argument word. In $50$ random data sets of five words, with a halt instruction at $102$, every run halts there with the largest word in rA and its smallest index in rI2.

The method suits a subroutine with many arguments, and it is the one a compiler generates most easily. It combines badly with the multiple entrances of the previous programs, because an extra entrance would have to put the argument word in place, which is a harder job. That is why the book prefers the earlier form when the arguments are few.

Exits can be made to carry information in a similar way. Instead of one return place, the subroutine can choose among several by adding a small number to the stored address.

**Program C1.1.4.1.12 (two exits, TAOCP eq. 1.4.1(9)).** Let MAXN be changed so that it returns to the word after the call when the largest value is not positive, and to the word two after the call when it is positive. The calling sequence has the call and then two places. The exit is JMP *,3, and rI3 is $0$ or $1$ at that moment.

Node: 1.4.1-(9) · Lean: not yet stated

The subroutine MAXN of the first program ends with rI3 $= 0$. A test of rA after the scan sets rI3 to $1$ when rA is positive, and then the exit instruction, which has the index $3$, adds rI3 to the address that STJ stored. The line 1H of the scan becomes J3Z 2F, so that the scan ends at the test, and the end of the listing is as follows.

```text
2H     JANP EXIT       the largest value is not positive: first place
       ENT3 1          otherwise the second place
EXIT   JMP  *,3        return to the place after the call plus rI3
```

The section uses a stronger test for its second exit, in which the largest value must also be less than rX. That test needs a comparison with a copy of rX before ENT3 1. This chapter keeps only the sign test, since the linkage is the same.

*Proof.* The index part of the cell EXIT is $3$, and STJ changes only the sign and the address bytes, so the index stays. At the exit the effective address is the stored address $p+1$ plus rI3. If the largest value is not positive, the test leaves rI3 $= 0$ and the jump is to $p+1$. Otherwise ENT3 1 sets rI3 to $1$, and the jump is to $p+2$. $\square$

In $50$ random data sets for each entrance, and in as many sets with no positive value, with values from $-9$ to $9$, the listing with the three entrances and the two exits halts at the first place after the call whenever the largest value is not positive, and at the second place whenever it is positive. The return place is thus an argument of the subroutine: for several places, the caller lists them in the order that the subroutine will take, and the subroutine chooses an offset. This is the same method as the arguments after the call.

All the linkages so far store the return address in one cell of the subroutine. The last result of the section draws the consequence of that fact.

**Theorem C1.1.4.1.13 (the limit on nested calls, TAOCP eq. 1.4.1(10)).** Subroutines with the linkage of this section may call each other to any depth, as long as no subroutine is called when it is already in a call that has not returned. If a subroutine is entered again before it returns, the return address of the first entry is lost, and the subroutine does not return to its first caller.

Node: 1.4.1-(10) · Lean: not yet stated

*Proof.* Each subroutine $S$ has one cell EXIT$_S$ that holds the return address, and the proof asks only whether that cell is overwritten before it is used. Suppose that no subroutine is entered twice at the same time. Then the calls that are open at any moment form a chain $S_1, S_2, \ldots, S_j$, where $S_{i+1}$ was called by $S_i$, and an induction on the depth of the chain suffices. When $S_i$ is entered, the cell EXIT$_{S_i}$ gets the address of its caller. The cell is changed only by the entrance of $S_i$, and by assumption $S_i$ is not entered again until it returns. So when $S_i$ reaches its exit the cell has the address of the caller, and the return is correct. For the second part, suppose that $S$ is entered while it is open. The second STJ writes the new return address in the cell EXIT$_S$ and the old address is no longer stored anywhere, so the first call cannot return to its caller. $\square$

A pair of subroutines shows the failure. Let A call B, and let B call A again once. The main program has JMP A at $100$ and HLT at $101$. The subroutines are as follows.

```text
       ORIG 3000
A      STJ  EXITA      3000
       JMP  B          3001
EXITA  JMP  *          3002
B      STJ  EXITB      3003
       LDX  FLAG       3004
       JXZ  EXITB      3005  the flag is 0: return
       STZ  FLAG       3006  clear the flag
       JMP  A          3007  call A again
EXITB  JMP  *          3008
FLAG   CON  1          3009
```

The cell EXITA holds a jump to $101$ after the first entrance and a jump to $3008$ after the second, so the address $101$ is lost. After the second call of B the flag is $0$, so B leaves at once, and EXITB still jumps to $3002$, the place after the call of B in A. From then on no STJ runs again: EXITA jumps to $3008$ and EXITB jumps to $3002$, so control passes between the two exits for ever and never returns to the main program, and a run of $2000$ steps ends in exactly this cycle. A recursive scheme needs a stack for the return addresses; Chapter 8 of the book treats it, and Chapter 2 gives the stack.

### The exercises

The exercises fall into three groups. Exercises 1 and 3 ask for the exact specification of a subroutine of the section, and the specification of ABS and the exit conditions of MAXN above are models of the form. Exercises 2, 4, 5 and 6 are programs, and the method of the section applies to each: write the specification first, then the body, and check the time against the frequencies. Exercise 5 changes the linkage itself, so the theorem of the linkage and its proof are the place to start. Exercise 7 asks why self-modifying code fell out of use, which is a question of programming practice and not of calculation.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.4.1-1 | 10 | | K3 | not yet stated | X1, 1.4.1-1 |
| 1.4.1-2 | 10 | | K6 | not yet stated | X1, 1.4.1-2 |
| 1.4.1-3 | 15 | M | K3 | not yet stated | X1, 1.4.1-3 |
| 1.4.1-4 | 21 | ▶ | K6 | not yet stated | X1, 1.4.1-4 |
| 1.4.1-5 | 21 | | K6 | not yet stated | X1, 1.4.1-5 |
| 1.4.1-6 | 26 | ▶ | K6 | not yet stated | X1, 1.4.1-6 |
| 1.4.1-7 | 20 | ▶ | informal | not yet stated | X1, 1.4.1-7 |

### Lean

The Lean development has a model of the MIX machine and a program logic with frame lemmas, which say what a single instruction leaves unchanged, but it has no file for Section 1.4.1, so none of the results of this chapter is stated or proved there. The model already contains the behaviour that the linkage needs: a taken jump records the address of the next instruction in the jump register, JSJ does not, and STJ is one of the store instructions. A statement of the linkage theorem would be a triple of the program logic for a subroutine together with its call, with the running time as a number inside the triple. The specification of a subroutine would be a triple of the same kind, and its frame clause would rest on the frame lemmas. The counts of space and time are arithmetic on the lengths of the listings and are not stated either. The reader should therefore take the results above as proved on paper and illustrated by the worked runs of MIX, not as checked by a proof assistant.

### Notes and history

Storing the return address in the text of the subroutine is the oldest way to link a closed subroutine. The first book on the preparation of programs for a stored-program computer, by Wilkes, Wheeler and Gill (1951), is built on a library of such subroutines for the EDSAC. The part of the section on the writing of a long program was written by its author in 1964, and a note in the book says that he later added the practice of structured documentation, which he calls literate programming.

Later machines do not keep return addresses in the code. A program that changes itself is hard to read, because the text on the page is not the program that runs, and it is hard to prove correct. It cannot be shared by several users at once, since each user needs a private copy of the code, and it cannot be kept in a read-only memory. The book says that the machine MMIX keeps this information in registers and in a special array.

For the method of top-down design, the section cites the book of Dijkstra, *Structured Programming* (1972), and the paper of Wirth in *Communications of the ACM* 14 (1971), pages 221 to 227. The section turns the method into a two-direction process: a sketch from the top, then the code from the bottom, then a look at all the calls of each subroutine, then a test. The author allows a full restart after the third step, and he warns that the restart must not go on for ever.
