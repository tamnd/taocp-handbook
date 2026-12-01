---
title: Stacks
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Stacks

### Statement

**Definition P7.6.20 (stack).** A *stack* is a table of cells $\mathrm{STK}[0], \mathrm{STK}[1], \dots, \mathrm{STK}[C-1]$ with a number $s$, the *pointer*, that counts the items. The two operations are *push* and *pop*. A push of $x$ sets $\mathrm{STK}[s] \leftarrow x$ and then $s \leftarrow s + 1$. A pop sets $s \leftarrow s - 1$ and gives $\mathrm{STK}[s]$ as its value. A pop with $s = 0$ is an *underflow*. A push with $s = C$ is an *overflow*. The item that was pushed last is the first to be popped.

**Example P7.6.21 (a short run).** Take $C = 4$ and $s = 0$. Push $4$, push $9$, pop, push $2$. The table gives the pointer and the cells that hold items.

| operation | $s$ after | items from bottom to top | value |
|---|---|---|---|
| push 4 | 1 | 4 | |
| push 9 | 2 | 4, 9 | |
| pop | 1 | 4 | 9 |
| push 2 | 2 | 4, 2 | |

The cell $\mathrm{STK}[1]$ held $9$ and now holds $2$. A pop does not erase the cell, but the item is no longer in the stack.

**Example P7.6.22 (MIX).** Keep $s$ in the register rI1. A push of rA is the two instructions `STA STK,1` and `INC1 1`, with the time $2 + 1 = 3$. A pop into rA is `DEC1 1` and `LDA STK,1`, with the time $1 + 2 = 3$. A push and a pop, in this order, give back the value and the pointer.

**Definition P7.6.23 (balanced sequence).** A sequence of pushes and pops is *balanced* if it is empty, or it has the form $\mathrm{push}\ B_1\ \mathrm{pop}\ B_2$ with $B_1$ and $B_2$ balanced. The *height* after a prefix is the number of pushes minus the number of pops in it. The *depth* of the sequence is the largest height of a prefix.

**Example P7.6.24 (balanced).** Push, push, pop, pop is balanced, with $B_1 = $ (push, pop) and $B_2 = $ empty. Push, pop, push, pop is balanced, with $B_1$ and $B_2$ both a push and a pop. Push, pop, pop is not balanced: it underflows.

**Example P7.6.25 (heights).** The sequence push, push, pop, push, pop, pop has the heights $1, 2, 1, 2, 1, 0$ and the depth $2$.

**Theorem P7.6.26 (the stack restores).** Run a balanced sequence on a stack with the pointer $s_0$ and enough room. At the end the pointer is $s_0$. The cells $\mathrm{STK}[0], \dots, \mathrm{STK}[s_0 - 1]$ are unchanged, and each pop returns the value of the matching push, that is the push that begins the pair $\mathrm{push}\ B_1\ \mathrm{pop}$ of the definition.

Lean: not yet stated.

*Proof.* By induction on the length of the sequence. The empty sequence changes nothing. Take $\mathrm{push}\ B_1\ \mathrm{pop}\ B_2$ with $B_1$ and $B_2$ shorter. The push of $x$ writes $\mathrm{STK}[s_0]$ and makes the pointer $s_0 + 1$. By the induction hypothesis for $B_1$ with the pointer $s_0 + 1$, the run of $B_1$ leaves the pointer at $s_0 + 1$ and leaves the cells below $s_0 + 1$ unchanged, including $\mathrm{STK}[s_0] = x$. The pop sets the pointer to $s_0$ and returns $\mathrm{STK}[s_0] = x$, the value of its push. Then $B_2$ runs with the pointer $s_0$ and the induction hypothesis applies. Each operation of $B_1$ and $B_2$ writes only cells at or above its starting pointer, so the cells below $s_0$ are unchanged. $\square$

**Theorem P7.6.27 (underflow and room).** Run a sequence on an empty stack of the capacity $C$. It runs without underflow exactly when each prefix has a height of at least $0$. It runs without overflow exactly when the depth is at most $C$. The sequence is balanced exactly when each prefix has a height of at least $0$ and the whole sequence has the height $0$.

Lean: not yet stated.

*Proof.* While no error has occurred, the pointer after a prefix is the height of the prefix. An underflow is a pop at the pointer $0$, so it happens exactly at the first prefix whose height would be $-1$. An overflow is a push at the pointer $C$, so it happens exactly at the first prefix whose height would be $C + 1$. This gives the first two claims. For the third claim, a balanced sequence has all heights at least $0$ by induction on its form: the part $\mathrm{push}\ B_1\ \mathrm{pop}$ has the heights $1 + (\text{the heights of } B_1) \ge 1$ inside and the height $0$ at its end, and $B_2$ starts from $0$. Conversely, take a sequence with all heights at least $0$ and the final height $0$. If it is not empty, it starts with a push. Cut it at the first prefix whose height is $0$. The part before the cut is a push, then a sequence $B_1$ with the heights at least $0$ and the height $0$ at its end (the heights inside are at least $1$ before the last pop, so $B_1$ has the heights at least $0$ after the first push is removed), then a pop. The rest is $B_2$, with the heights at least $0$ and the height $0$ at its end. Both are shorter, so the induction gives the form of the definition. $\square$

**Example P7.6.28 (calls).** A program calls $f$. The function $f$ calls $g$, and $g$ returns. Then $f$ calls $h$, and $h$ returns, and $f$ returns. Write a call as a push and a return as a pop. The sequence is push, push, pop, push, pop, pop, the sequence of the example above. It is balanced, with the depth $2$. So the stack of return addresses needs $2$ cells for this program.

**Example P7.6.29 (a bad sequence).** A program that returns before it calls has the sequence pop, push. The first prefix has the height $-1$. This is an underflow.

**Definition P7.6.30 (frame).** The *frame* of a call is the group of cells that the call puts on the stack: the address of return, and the parameters and the local values that the subroutine must keep. A call pushes its frame, and the return pops it.

**Example P7.6.31 (frame of SUMTO).** The subroutine below has a frame of two cells: the address of return and the parameter $n$.

**Example P7.6.32 (frame of a leaf).** A subroutine that calls nothing can keep its return address in its own exit cell, as in section 1. It needs no frame.

The program SUMTO computes $n + (n-1) + \dots + 1$ by the recursion $f(n) = n + f(n-1)$ and $f(0) = 0$. The parameter is in rA, the value is in rA, the pointer of the stack is rI1, and the stack is the table STK.

```
SUMTO STJ   STK,1        save the return address in slot 0
      STA   STK+1,1      save n in slot 1
      INC1  2            push the frame
      JAZ   LEAVE        n = 0: the value 0 is in rA
      DECA  1
      JMP   SUMTO        rA = f(n-1)
      ADD   STK-1,1      add the saved n
LEAVE DEC1  2            pop the frame
      LD2   STK,1(0:2)   rI2 = the return address
      JMP   0,2
```

The caller sets `ENT1 0`, loads $n$ in rA and writes `JMP SUMTO`. The instruction `STJ STK,1` stores J in the address field of the cell $\mathrm{STK} + rI1$, and `LD2 STK,1(0:2)` reads the same field back. The jump `JMP 0,2` goes to the address $0 + rI2$.

**Theorem P7.6.33 (SUMTO).** Let $n \ge 0$ and let the stack have room for $2(n+1)$ cells above the pointer $b$. A call of SUMTO with $rA = n$ returns to the instruction after the call with $rA = n(n+1)/2$ and $rI1 = b$, and leaves the cells below $\mathrm{STK}[b]$ unchanged. The call, with its JMP, takes $14 n + 11$ units, and the stack uses $2(n+1)$ cells at the deepest point.

Lean: not yet stated.

*Proof.* Let $t(n)$ be the time from the JMP of the caller to the end of the return jump. The proof is an induction on $n$ for the three claims: the value, the stack and the time.

For $n = 0$: STJ, STA and INC1 push the frame. The JAZ jumps since $rA = 0$. The code at LEAVE pops the frame and jumps to the address that the STJ stored. The value is $0 = 0 \cdot 1 / 2$, the pointer is $b$ again, and the cells below $b$ are untouched. The time is $t(0) = 1 + 2 + 2 + 1 + 1 + 1 + 2 + 1 = 11$: the JMP, STJ, STA, INC1, JAZ, DEC1, LD2 and the return jump.

For $n \ge 1$: the frame is pushed, the JAZ does not jump, and DECA makes $rA = n - 1$. The JMP SUMTO is a call with the pointer $b + 2$. By the induction hypothesis, it returns to the ADD with $rA = (n-1)n/2$ and $rI1 = b + 2$, and the cells below $b + 2$ are unchanged, including the slot $\mathrm{STK}[b+1] = n$ and the slot $\mathrm{STK}[b]$ with the return address. The instruction ADD reads $\mathrm{STK}[b + 2 - 1] = n$, so $rA = (n-1)n/2 + n = n(n+1)/2$. Then LEAVE pops the frame, sets $rI1 = b$, and returns to the address in the slot $b$. For the time, count the JMP of the caller, the five instructions STJ, STA, INC1, JAZ, DECA with the times $2, 2, 1, 1, 1$, the inner call, which takes $t(n-1)$ including its own JMP, and the four instructions ADD, DEC1, LD2, JMP with the times $2, 1, 2, 1$. So $t(n) = 1 + 7 + t(n-1) + 6 = t(n-1) + 14$, and $t(n) = 14 n + 11$. The stack holds the frames of the levels $n, n-1, \dots, 0$, which is $n + 1$ frames of $2$ cells. $\square$

The formula is easiest to read as: one JMP to start, then $14$ units for each of the $n$ levels with $n > 0$, and $10$ for the level $n = 0$. The sum is $1 + 14n + 10$.

### Examples

**A hand run of SUMTO with $n = 2$.** The code is at the cells $200$ to $209$. The call at the cell $212$ returns to $213$. The inner calls (the JMP SUMTO at the cell $205$) return to $206$. The stack is a table of six cells. The frames are the pairs (return address, $n$).

| moment | $rI1$ | the stack, slot 0 to the top | $rA$ |
|---|---|---|---|
| the call with $n = 2$ is made, frame pushed | 2 | 213, 2 | 2 |
| the call with $n = 1$ is made, frame pushed | 4 | 213, 2, 206, 1 | 1 |
| the call with $n = 0$ is made, frame pushed | 6 | 213, 2, 206, 1, 206, 0 | 0 |
| the level $n = 0$ returns | 4 | 213, 2, 206, 1 | 0 |
| the ADD of level $n = 1$, then its return | 2 | 213, 2 | 1 |
| the ADD of level $n = 2$, then its return | 0 | empty | 3 |

The value is $3 = 2 \cdot 3 / 2$. The program with its set up (ENT1, LDA, STA R and HLT, $6$ units) takes $14 \cdot 2 + 11 + 6 = 45$ units. The stack held $6 = 2 (2 + 1)$ cells at the deepest point. A run of the program gives the same.

**More values.** The simulation gives these results.

| $n$ | value | time of the whole program |
|---|---|---|
| 0 | 0 | 17 |
| 1 | 1 | 31 |
| 3 | 6 | 59 |
| 5 | 15 | 87 |

Each row agrees with $14 n + 17$, the time of the call plus $6$.

**A stack in an expression.** A postfix expression gives its operands first and its operator after. To evaluate it, push each number, and for an operator pop two numbers, apply it, and push the result. The expression `5 1 2 + 4 * + 3 -` gives:

| symbol | stack after |
|---|---|
| 5 | 5 |
| 1 | 5, 1 |
| 2 | 5, 1, 2 |
| + | 5, 3 |
| 4 | 5, 3, 4 |
| * | 5, 12 |
| + | 17 |
| 3 | 17, 3 |
| - | 14 |

The value is $5 + (1 + 2) \cdot 4 - 3 = 14$. The depth of the stack is $3$.

**Matching brackets.** To check a text of brackets, push each opening bracket, and at a closing bracket pop and compare. The text `( [ ] ( ) )` has the stack `(`, `( [`, `(`, `( (`, `(`, empty, and it matches. The text `( [ )` has the stack `(`, `( [`, and at `)` the pop gives `[`, which does not match. It is an error.

### Exercises

1. [10] Give the pointer and the items after: push 5, push 6, pop, push 7, pop, pop.
2. [10] How many units do a push and a pop take in MIX, in the form of this section?
3. [15] Push the numbers $1, 2, 3$ in this order, with pops between them in any way. List the five orders in which the numbers can come out, and show that $3, 1, 2$ cannot.
4. [15] Evaluate the postfix expressions `2 3 4 * +` and `9 4 - 2 *` and give the depth of the stack of each.
5. [15] Check the texts `{ ( ) [ ] }` and `( ( ]` with a stack of brackets. Show the stack after each symbol.
6. [M18] Prove that a balanced sequence has as many pops as pushes, so its length is even, and that each pop of the sequence is matched with exactly one push.
7. [M22] A sequence of calls and returns has $c$ calls and $c$ returns and is balanced. Show that the depth is at most $c$, and that it is $c$ for exactly one balanced sequence of this length.
8. [20] Run SUMTO by hand for $n = 3$. Give the stack at the deepest point and the total time of the program with its set up.
9. [M22] Prove by induction that the time of the call of SUMTO is $14n + 11$, in the form of an equation $t(n) = t(n-1) + 14$ and the value $t(0)$.
10. [20] Write the push with a check of overflow in MIX, with $rI1 = s$ and the capacity in a cell LIM. What is its time when there is room?
11. [25] A stack has room for $100$ cells above the pointer $0$. What is the largest $n$ for which SUMTO runs without an overflow?

### Lean

The project has no model of the stack. Each MIX program of this section is a program for `TAOCP.MIX.State.step` and `State.run`, whose timing is `TAOCP.MIX.Instr.time`. A statement about the stack as a list, push as an append and pop as a split of the last element, is a statement of Lean about lists and is easy to write. The project has not stated it.

### Notes and history

The stack as a store for return addresses and local values is as old as the first languages with recursion. TAOCP Section 2.2.1 studies stacks, queues and deques as lists with access at the ends. The number of orders in which $n$ items can leave a stack is the Catalan number, and the count $5$ for $n = 3$ in Exercise 3 is the third of them. TAOCP Section 1.4.2 treats coroutines, which section 3 of this chapter follows.
