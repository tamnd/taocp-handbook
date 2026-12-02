---
title: Three programs
follows: "1.3.1"
sources: [Knu97, Knu05]
reads_with: []
requires: [P1, P7.1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Three programs

### Statement

The instructions of the last three sections become useful when they are put together into programs whose results and costs can be proved. Three small ones serve: the sum of a table, the count of the one bits of a word, and a recursive greatest common divisor, written in MMIXAL. Each comes with its registers, a proof of its result, a trace and its cost in $\upsilon$ and $\mu$ by P7.4.21. The proofs use the method of chapter 2: an invariant at the head of the loop, a variant that falls, and a count of the executions of each instruction.

A line of a program has a label (or none), the instruction and a remark; the assembler of chapter 5 ignores the remark. A label names the address of the line, and the last line of a program is only a label for the instruction that follows.

**Program P7.4.50 (S, the sum of a table).** The register $\$0$ holds the address $a$ of a table, a multiple of $8$, and $\$1$ holds a count $n \ge 0$. The table is the octas $x_1, \dots, x_n$ at the addresses $a, a + 8, \dots, a + 8(n-1)$. The program puts $x_1 + \dots + x_n$ in $\$2$.

| line | label | instruction | cost | remark |
|---|---|---|---|---|
| 1 | Sum | SL $\$3,\$1,3$ | $\upsilon$ | $\$3 \leftarrow 8n$ |
| 2 | | SET $\$2,0$ | $\upsilon$ | $\$2 \leftarrow 0$ |
| 3 | | BZ $\$1$,Done | $\upsilon$ or $3\upsilon$ | if $n = 0$ stop |
| 4 | Loop | SUB $\$3,\$3,8$ | $\upsilon$ | step down one octa |
| 5 | | LDO $\$4,\$0,\$3$ | $\mu + \upsilon$ | load $x_k$ with $8(k-1) = \$3$ |
| 6 | | ADD $\$2,\$2,\$4$ | $\upsilon$ | add it |
| 7 | | PBNZ $\$3$,Loop | $\upsilon$ or $3\upsilon$ | repeat while $\$3 \ne 0$ |
| 8 | Done | | | |

The program reads the table from its end, so that one register serves as both offset and loop test. Its registers are $\$0$ (the base, never changed), $\$1$ (the count, never changed), $\$2$ (the partial sum), $\$3$ (the offset) and $\$4$ (the octa just loaded). It closes the loop with a probable branch, which is cheaper once there are three passes or more (P7.4.41).

**Theorem P7.4.51 (correctness and cost of S).** Let $n \ge 0$ and let no partial sum of $x_n, x_n + x_{n-1}, \dots$ leave the signed range. At Done, $\$2 = x_1 + \dots + x_n$. The cost is $(4n + 5)\upsilon + n\mu$.

*Proof.* The invariant says what the partial sum is at each pass, and the variant says why the loop stops. For $n = 0$ the instructions $1$ to $3$ run, the BZ is taken, and $\$2 = 0$ is the empty sum. The cost is $\upsilon + \upsilon + 3\upsilon = 5\upsilon$, which is the formula for $n = 0$. Let $n \ge 1$. The *invariant* at line 4 is: $\$3 = 8k$ with $1 \le k \le n$ and $\$2 = x_{k+1} + \dots + x_n$. At the first arrival $k = n$, since $\$3 = 8n$, and $\$2 = 0$ is the empty sum. Take a pass with the invariant true. SUB gives $\$3 = 8(k-1)$. LDO loads the octa at $a + 8(k-1)$, which is $x_k$. ADD gives $\$2 = x_k + \dots + x_n$. If $k - 1 > 0$ the branch is taken and the invariant holds with $k - 1$. If $k - 1 = 0$ the branch is not taken and $\$2 = x_1 + \dots + x_n$. The *variant* $\$3$ falls by $8$ in each pass and it is a nonnegative multiple of $8$, so the loop ends after exactly $n$ passes. Count the cost. Lines $1$ to $3$ cost $3\upsilon$ for $n \ge 1$ (the BZ is not taken). Each pass costs $\upsilon + (\mu + \upsilon) + \upsilon = 3\upsilon + \mu$ before the branch. The branch costs $\upsilon$ in each of $n - 1$ passes and $3\upsilon$ in the last. The total is $3 + 3n + (n - 1) + 3 = 4n + 5$ in $\upsilon$ and $n$ in $\mu$.

Lean: no model. In the model of MIX the same shape of proof is `TAOCP.MIX.MaxExample.maxSpec`.

**Example P7.4.52 (a trace of S).** A trace shows the invariant at work and the one untaken branch. Let $n = 3$ and the table $4, -7, 10$. The state after each instruction is:

| step | line | instruction | $\$2$ | $\$3$ | $\$4$ | clock |
|---|---|---|---|---|---|---|
| 1 | 1 | SL $\$3,\$1,3$ | $0$ | $24$ | $0$ | $1\upsilon$ |
| 2 | 2 | SET $\$2,0$ | $0$ | $24$ | $0$ | $2\upsilon$ |
| 3 | 3 | BZ $\$1$,Done | $0$ | $24$ | $0$ | $3\upsilon$ |
| 4 | 4 | SUB $\$3,\$3,8$ | $0$ | $16$ | $0$ | $4\upsilon$ |
| 5 | 5 | LDO $\$4,\$0,\$3$ | $0$ | $16$ | $10$ | $5\upsilon + \mu$ |
| 6 | 6 | ADD $\$2,\$2,\$4$ | $10$ | $16$ | $10$ | $6\upsilon + \mu$ |
| 7 | 7 | PBNZ $\$3$,Loop | $10$ | $16$ | $10$ | $7\upsilon + \mu$ |
| 8 | 4 | SUB $\$3,\$3,8$ | $10$ | $8$ | $10$ | $8\upsilon + \mu$ |
| 9 | 5 | LDO $\$4,\$0,\$3$ | $10$ | $8$ | $-7$ | $9\upsilon + 2\mu$ |
| 10 | 6 | ADD $\$2,\$2,\$4$ | $3$ | $8$ | $-7$ | $10\upsilon + 2\mu$ |
| 11 | 7 | PBNZ $\$3$,Loop | $3$ | $8$ | $-7$ | $11\upsilon + 2\mu$ |
| 12 | 4 | SUB $\$3,\$3,8$ | $3$ | $0$ | $-7$ | $12\upsilon + 2\mu$ |
| 13 | 5 | LDO $\$4,\$0,\$3$ | $3$ | $0$ | $4$ | $13\upsilon + 3\mu$ |
| 14 | 6 | ADD $\$2,\$2,\$4$ | $7$ | $0$ | $4$ | $14\upsilon + 3\mu$ |
| 15 | 7 | PBNZ $\$3$,Loop | $7$ | $0$ | $4$ | $17\upsilon + 3\mu$ |

The last PBNZ is not taken and costs $3\upsilon$. The total $17\upsilon + 3\mu$ is $(4 \cdot 3 + 5)\upsilon + 3\mu$, as the theorem says. The sum $7 = 4 - 7 + 10$.

**Example P7.4.53 (other inputs).** The edge cases are the empty table and the program without its guard. For $n = 0$ the cost is $5\upsilon$. For $n = 1$ it is $9\upsilon + \mu$. For $n = 100$ it is $405\upsilon + 100\mu$. If the guard BZ is removed, the cost for $n \ge 1$ is $(4n + 4)\upsilon + n\mu$, and for $n = 0$ the program fails: $\$3$ goes from $0$ to $-8$, and the loop reads below the table.

The second program is a loop whose number of passes depends on the data, not on the width of the word.

**Program P7.4.54 (P, the number of one bits).** The register $\$0$ holds an octa $x$. The program puts the number of one bits of $x$ in $\$1$ and it destroys $\$0$.

| line | label | instruction | cost | remark |
|---|---|---|---|---|
| 1 | Ones | SET $\$1,0$ | $\upsilon$ | count $\leftarrow 0$ |
| 2 | | BZ $\$0$,Done | $\upsilon$ or $3\upsilon$ | if $x = 0$ stop |
| 3 | Loop | ADD $\$1,\$1,1$ | $\upsilon$ | count $+ 1$ |
| 4 | | SUBU $\$2,\$0,1$ | $\upsilon$ | $\$2 \leftarrow \$0 - 1$ |
| 5 | | AND $\$0,\$0,\$2$ | $\upsilon$ | clear the lowest one bit |
| 6 | | PBNZ $\$0$,Loop | $\upsilon$ or $3\upsilon$ | repeat while $\$0 \ne 0$ |
| 7 | Done | | | |

The loop works because one AND removes exactly one bit.

**Lemma P7.4.55 (the lowest bit).** Let $x \ne 0$ be an octa and let $j$ be the position of its lowest one bit. Then $x$ AND $(x - 1)$ is $x$ with this bit set to $0$ and all other bits unchanged. The result has one bit less than $x$.

*Proof.* Write $x = u \cdot 2^{j+1} + 2^j$ with $0 \le u$. Then $x - 1 = u \cdot 2^{j+1} + (2^j - 1)$. The octa $x - 1$ has the same bits as $x$ above the position $j$, a zero at $j$, and ones at all positions below $j$. The octa $x$ has a one at $j$ and zeros below it. A bit of the AND is $1$ only if both bits are $1$. Above $j$ the two octas are equal, so those bits stay. At $j$ the bits are $1$ and $0$, so the result is $0$. Below $j$ the bits are $0$ and $1$, so the result is $0$. The subtraction is unsigned and it does not overflow, since $x \ge 1$.

**Theorem P7.4.56 (correctness and cost of P).** Let $x$ have $k$ one bits, $0 \le k \le 64$. At Done, $\$1 = k$. The cost is $(4k + 4)\upsilon$ and no $\mu$.

*Proof.* The variant is the number of ones in $\$0$, and the lemma shows that it falls by exactly $1$. The *invariant* at line 3 is: $\$0 \ne 0$ and $\$1 + (\text{the number of ones in } \$0) = k$. At the first arrival, $\$1 = 0$ and $\$0 = x \ne 0$. A pass adds $1$ to $\$1$, and by the lemma it clears one bit of $\$0$, so the sum stays $k$. If $\$0 \ne 0$ the branch is taken and the invariant holds again. Otherwise $\$0 = 0$, the number of ones in it is $0$ and $\$1 = k$. The *variant*, the number of ones of $\$0$, falls by $1$ in each pass, so there are exactly $k$ passes. If $x = 0$, the BZ is taken and $\$1 = 0 = k$. The cost for $x = 0$ is $\upsilon + 3\upsilon = 4\upsilon$. For $x \ne 0$ it is $\upsilon + \upsilon$ for lines $1$ and $2$, then $4\upsilon$ for each of the $k$ passes with a taken branch, and an extra $2\upsilon$ because the last PBNZ is not taken. The sum is $2 + 4k + 2 = 4k + 4$.

**Example P7.4.57 (a trace of P).** Each pass removes the lowest one bit. Let $x = 180 = \#B4 = 10110100_2$, with $k = 4$. The state at the end of each pass is:

| pass | $\$1$ | $\$2$ | $\$0$ | clock |
|---|---|---|---|---|
| start | $0$ | | $180$ | $2\upsilon$ |
| $1$ | $1$ | $179$ | $176$ | $6\upsilon$ |
| $2$ | $2$ | $175$ | $160$ | $10\upsilon$ |
| $3$ | $3$ | $159$ | $128$ | $14\upsilon$ |
| $4$ | $4$ | $127$ | $0$ | $20\upsilon$ |

The last pass has the extra $2\upsilon$ of the branch that is not taken.

**Example P7.4.58 (other inputs).** The extremes are the empty word and the full word. For $x = 0$ the cost is $4\upsilon$. For $x = 255$ it is $36\upsilon$. For $x = 2^{64} - 1$ it is $260\upsilon$. For $x = 2^{63}$ it is $8\upsilon$, and the program gives $1$.

The third program uses the register stack: a recursion that needs no code to save its registers.

**Program P7.4.59 (G, a recursive gcd).** The registers $\$0$ and $\$1$ hold two numbers $a, b \ge 0$ of the signed range. The program is a function. It returns $\gcd(a, b)$, with $\gcd(a, 0) = a$, in the register $\$0$ by POP $1$,$0$. A caller puts $a$ and $b$ in two registers $\$(X+1)$ and $\$(X+2)$, runs PUSHJ $\$X$,Gcd and finds the result in $\$X$.

| line | label | instruction | cost | remark |
|---|---|---|---|---|
| 1 | Gcd | BZ $\$1$,Done | $\upsilon$ or $3\upsilon$ | if $b = 0$ return $a$ |
| 2 | | GET $\$2$,rJ | $\upsilon$ | save the return address |
| 3 | | SET $\$4,\$1$ | $\upsilon$ | the first argument is $b$ |
| 4 | | DIV $\$5,\$0,\$1$ | $60\upsilon$ | rR $\leftarrow a \bmod b$ |
| 5 | | GET $\$5$,rR | $\upsilon$ | the second argument is $a \bmod b$ |
| 6 | | PUSHJ $\$3$,Gcd | $\upsilon$ | the call |
| 7 | | PUT rJ,$\$2$ | $\upsilon$ | put the return address back |
| 8 | | SET $\$0,\$3$ | $\upsilon$ | the result of the call |
| 9 | Done | POP $1$,$0$ | $3\upsilon$ | return $\$0$ |

The call is PUSHJ $\$3$, so the registers $\$0, \$1, \$2$ are saved, and the new $\$0$ and $\$1$ are the old $\$4$ and $\$5$. The old $\$3$ receives the result.

**Theorem P7.4.60 (correctness and cost of G).** Let $a, b \ge 0$ and let $d$ be the number of divisions of the Euclid algorithm on $(a, b)$, that is the number of steps $(a, b) \to (b, a \bmod b)$ before the second number is $0$. The call returns $\gcd(a, b)$ and it runs $d$ nested calls below the first. The instructions of all the levels cost $(70d + 6)\upsilon$ in all, and this does not count the PUSHJ of the caller. The caller's two SETL and its PUSHJ cost $3\upsilon$ more, so the whole is $(70d + 9)\upsilon$ when the caller is just these three instructions.

*Proof.* The idea is induction on $b$, which falls at each call. If $b = 0$ the BZ is taken and POP returns $\$0 = a$, which is $\gcd(a, 0)$. If $b > 0$ then $r = a \bmod b$ satisfies $0 \le r < b$ by P7.4.30, and the call has the arguments $(b, r)$ with $r < b$. By the induction hypothesis the call returns $\gcd(b, r)$ in $\$3$ of the frame (by the theorem on frames, the registers $\$0, \$1, \$2$ are as before). The PUT restores rJ, the SET moves the result in $\$0$, and POP returns it. Finally $\gcd(a, b) = \gcd(b, r)$, since a number divides $a$ and $b$ if and only if it divides $b$ and $r = a - qb$. Now the cost. A level with $b \ne 0$ runs the instructions $1$ to $9$ with the BZ not taken. It costs $1 + 1 + 1 + 60 + 1 + 1 + 1 + 1 + 3 = 70$. The last level has $b = 0$ and it runs the BZ taken and the POP, so $3 + 3 = 6$. There are $d$ levels of the first kind and one of the second. The total is $70d + 6$. The caller's two SETL and its PUSHJ cost $3\upsilon$.

Lean: no model.

**Example P7.4.61 (a trace of G).** Let $a = 252$ and $b = 105$ with the caller SETL $\$1,252$, SETL $\$2,105$, PUSHJ $\$0$,Gcd. The levels are as follows. The clock is the time at which the level starts, with the three instructions of the caller already counted.

| level | $a$ | $b$ | $a \bmod b$ | starts at | calls at |
|---|---|---|---|---|---|
| $1$ | $252$ | $105$ | $42$ | $3\upsilon$ | $68\upsilon$ |
| $2$ | $105$ | $42$ | $21$ | $68\upsilon$ | $133\upsilon$ |
| $3$ | $42$ | $21$ | $0$ | $133\upsilon$ | $198\upsilon$ |
| $4$ | $21$ | $0$ | | $198\upsilon$ | returns at $204\upsilon$ |

Each level that calls takes $65\upsilon$ up to the PUSHJ and $5\upsilon$ after the return (PUT, SET and POP). Level $4$ returns at $204\upsilon$ and the other levels return at $209\upsilon$, $214\upsilon$ and $219\upsilon$. The result is $21 = \gcd(252, 105)$, and the cost is $219\upsilon = (70 \cdot 3 + 9)\upsilon$.

**Example P7.4.62 (other inputs).** The cases are $b = 0$, $a = 0$, consecutive Fibonacci numbers and a swapped pair. For $(7, 0)$ the cost is $9\upsilon$. For $(0, 5)$ one division gives $0 \bmod 5 = 0$ and the cost is $79\upsilon$. For $(144, 89)$ there are $d = 10$ divisions (they are consecutive Fibonacci numbers) and the cost is $709\upsilon$. For $(89, 144)$ the first call has $a < b$, so it swaps the numbers and costs one level more: $779\upsilon$.

### Examples

**An iterative gcd.** A loop does the work of G without the stack. The same function without recursion is: BZ $\$1$,Done; Loop DIV $\$2,\$0,\$1$; SET $\$0,\$1$; GET $\$1$,rR; PBNZ $\$1$,Loop; Done POP $1$,$0$. A pass costs $60\upsilon + \upsilon + \upsilon + \upsilon = 63\upsilon$ when the branch is taken (the DIV, the SET, the GET and the PBNZ). The total for $d$ divisions is $(63d + 3)\upsilon$ without the POP, and the POP costs $3\upsilon$ more. For $(252, 105)$ the loop costs $192\upsilon$ and the recursive version costs $7\upsilon$ more for each level.

**The price of recursion.** For $d = 3$ the recursive program costs $219\upsilon$ with the caller and $216\upsilon$ without it, and the iterative program with its POP costs $195\upsilon$ in the same count. The difference is $21\upsilon$, that is $7\upsilon$ for each level. Of these $7\upsilon$, the GET and PUT of rJ, the PUSHJ and the POP account for $6\upsilon$, and the last $\upsilon$ is that a level moves its arguments and its result with two SET instructions where the loop needs one.

### Exercises

Exercises 1, 2, 4, 5 and 7 are computations with the three programs. Exercises 3 and 6 prove facts behind P and G, exercise 9 counts the divisions of G on Fibonacci pairs, exercise 8 asks for a proof and a cost for the loop form of G, and exercise 10 asks how deep the register stack goes.

1. [10] Give the cost of S for $n = 0, 1, 100$.
2. [15] Give the cost of P for $x = \#FF$, $x = 2^{63}$ and $x = 2^{63} + 1$.
3. [M20] Prove that $x$ AND $(x - 1) = 0$ if and only if $x$ is $0$ or a power of two.
4. [20] Remove the guard BZ from S. Give the cost for $n \ge 1$. For $n = 0$, show what the program does and why it is wrong.
5. [20] Change P so that it counts the zero bits of $x$, that is $64$ minus the number of one bits, with one more instruction at the end. Give the cost.
6. [M20] Prove the claim $\gcd(a, b) = \gcd(b, a - qb)$ of the proof of G, for any integer $q$.
7. [15] Give $d$ and the cost for G on $(1071, 462)$ and on $(462, 1071)$.
8. [20] Write an iterative gcd as a function with the registers $\$0$ and $\$1$ and the return by POP $1$,$0$. Prove that it is correct and that its cost is $(63d + 6)\upsilon$, with the POP.
9. [M25] For consecutive Fibonacci numbers $(F_{k+1}, F_k)$ with $k \ge 2$, prove that G makes $d = k - 1$ divisions. Give the cost for $k = 10$.
10. [15] How many registers does G save on the stack at the deepest point, when it runs $d$ divisions and the caller used PUSHJ $\$0$?

### Lean

No Lean file models MMIX, so none of these programs is verified formally. The MIX files show the shape that such proofs take: a loop whose result and time are checked by evaluation, and a loop stated by an invariant (chapter 12). With a model of MMIX, the theorems of this section would become statements about a run of S, P or G.

### Notes and history

The sum of a table and the count of the ones are first programs on any machine. The trick $x$ AND $(x-1)$ is old, and it makes the cost depend on the number of ones and not on the width of the word. The recursive gcd shows the register stack at work: the function needs no instruction to save its local registers, and only the return address is its own concern, at the price of the GET and the PUT. A real MMIX can be faster or slower than the cost model, since its cache and its guess of branches follow other rules than the simple ones of this chapter.
