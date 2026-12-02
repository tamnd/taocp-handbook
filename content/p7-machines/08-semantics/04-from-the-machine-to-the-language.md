---
title: From the machine to the language
follows: "1.3.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## From the machine to the language

### Statement

The semantics of the last two sections says what a statement means; a machine can only run its words. A *compiler* turns a statement into a program of the machine, and it is *correct* if the machine program does what the semantics of the statement says. This section compiles a fragment of the while language into the machine S8 of chapter 2 and proves the compiler correct, with the big step relation as the specification. The proof is an induction on a derivation, with one case for each rule.

The examples below need more than $16$ cells, so the machine is enlarged first.

**Definition P7.8.50 (the machine S8 with $N$ cells).** The machine S8 of chapter 2 has $16$ cells. Here it has $N \le 100$ cells, with the same state (the accumulator $A$, the counter $p$, the cells $M[0], \dots, M[N-1]$), the same eight operations, the same times and the same faults. All the examples use $N = 20$. The operations used below are LDA, STA, ADD, SUB, JMP, JZ and JN, with the words $100 + a$, $200 + a$, $300 + a$, $400 + a$, $500 + a$, $600 + a$ and $700 + a$. The word $0$ is HLT.

**Example P7.8.51.** The words $117$, $319$ and $217$ are LDA $17$, ADD $19$ and STA $17$. From $A = 5$, $M[17] = 6$ and $M[19] = 1$, they give $A = 6$, then $A = 7$, then $M[17] = 7$.

S8 has no multiplication and only one accumulator, so the compiler takes a fragment that its instructions can express.

**Definition P7.8.52 (the fragment).** An *operand* is a variable or a numeral. A *simple expression* is an operand $o$, or $o_1 + o_2$, or $o_1 - o_2$. A *simple test* is $e = 0$, $e \ne 0$ or $e < 0$ with a simple expression $e$. The *fragment* is the set of statements whose assignments have a simple expression on the right and whose tests are simple tests. The test $e \ne 0$ means $\neg(e = 0)$ and $e = 0$ means $e = 0$ with the numeral $0$. The big step relation is that of Section 3.

**Example P7.8.53.** $P_{\text{sum}}$ is in the fragment: $y := 0$ has an operand on the right, the test $x \ne 0$ is simple, and the body has the simple expressions $y + x$ and $x - 1$.

**Example P7.8.54.** $x := x \cdot y$ is not in the fragment, since S8 has no multiplication. The test $x < y$ is not simple, but $x - y < 0$ is, and it has the same value.

The code refers to variables and numerals by cell.

**Definition P7.8.55 (the layout).** A *layout* gives a cell $\text{cell}(x)$ for each variable $x$ of the program, and a cell $\text{cell}(n)$ for each numeral $n$ of the program, so that all these cells are distinct and are outside the code. The cell of a numeral holds the numeral. The code of $S$ starts at the address $s$.

The jump targets of a conditional and a loop depend on the lengths of their parts, so the length is defined together with the code.

**Definition P7.8.56 (the compiler).** Let $\text{ld}(e)$ be the code that puts the value of the simple expression $e$ in $A$: for an operand $o$ it is the one word $100 + \text{cell}(o)$, and for $o_1 \pm o_2$ it is $100 + \text{cell}(o_1)$ followed by $300 + \text{cell}(o_2)$ (for $+$) or $400 + \text{cell}(o_2)$ (for $-$). Let $\ell(e) \in \{1, 2\}$ be its length. The code $\text{code}(S, s)$ and its length $\text{len}(S)$ are defined by recursion.

| $S$ | $\text{code}(S, s)$ | $\text{len}(S)$ |
|---|---|---|
| skip | no word | $0$ |
| $x := e$ | $\text{ld}(e)$, then $200 + \text{cell}(x)$ | $\ell(e) + 1$ |
| $S_1 ; S_2$ | $\text{code}(S_1, s)$, then $\text{code}(S_2, s + \text{len}(S_1))$ | $\text{len}(S_1) + \text{len}(S_2)$ |
| if $c$ then $S_1$ else $S_2$ | $\text{ld}(e)$; $J\ t_1$; JMP $t_2$; $\text{code}(S_1, a_1)$; JMP $z$; $\text{code}(S_2, a_2)$ | $\ell(e) + 3 + \text{len}(S_1) + \text{len}(S_2)$ |
| while $c$ do $S_1$ | $\text{ld}(e)$; $J\ t_1$; JMP $t_2$; $\text{code}(S_1, a_1)$; JMP $s$ | $\ell(e) + 3 + \text{len}(S_1)$ |

In the last two rows $c$ is a simple test on $e$. $J$ is JZ for the tests $e = 0$ and $e \ne 0$, and JN for $e < 0$. The addresses are, for the conditional, $a_1 = s + \ell(e) + 2$, $a_2 = a_1 + \text{len}(S_1) + 1$ and $z = a_2 + \text{len}(S_2)$, and for the loop, $a_1 = s + \ell(e) + 2$ and $z = a_1 + \text{len}(S_1) + 1$. The targets are $(t_1, t_2) = (a_1, a_2)$ for the tests $e = 0$ and $e < 0$ of the conditional, and $(a_2, a_1)$ for $e \ne 0$. For the loop, $(t_1, t_2) = (a_1, z)$ for $e = 0$ and $e < 0$ and $(z, a_1)$ for $e \ne 0$. In words, the first jump is taken exactly when $A = 0$ (or $A < 0$), the second jump is taken whenever the first is not, and the first target is the part that runs if the jump condition holds.

**Example P7.8.57.** A conditional shows the layout of the code: test, two jumps, the then part and a jump over the else part. At $s = 0$, with $\text{cell}(s) = 16$, $\text{cell}(n) = 17$, $\text{cell}(0) = 18$, $\text{cell}(1) = 19$: the statement $s := n - 1$ has the code $117, 419, 216$ and $\text{len} = 3$. The conditional $\text{if } n < 0 \text{ then } s := 0 \text{ else } s := 1$ has the code

| address | word | meaning |
|---|---|---|
| 0 | 117 | LDA 17 |
| 1 | 703 | JN 3 |
| 2 | 506 | JMP 6 |
| 3 | 118 | LDA 18 |
| 4 | 216 | STA 16 |
| 5 | 508 | JMP 8 |
| 6 | 119 | LDA 19 |
| 7 | 216 | STA 16 |

and $\text{len} = 1 + 3 + 2 + 2 = 8$. The end of the code is the address $8$.

**Example P7.8.58.** In a loop the last word jumps back to the test. The loop $\text{while } n < 0 \text{ do } n := n + 1$ at $s = 0$ has the code $117, 703, 507, 117, 319, 217, 500$ with $\text{len} = 1 + 3 + 3 = 7$. The jump JN $3$ enters the body, JMP $7$ leaves, and the last word JMP $0$ goes back to the test.

Two notions are needed: that the machine holds the values of the semantics, and a condition that keeps it from faulting.

**Definition P7.8.59 (a matching state).** Let $\sigma$ be a state and $Q$ a state of S8. The state $Q$ *matches* $\sigma$ at $s$ if $M[\text{cell}(x)] = \sigma(x)$ for each variable $x$ of the program, $M[\text{cell}(n)] = n$ for each numeral, and the cells of $\text{code}(S, s)$ hold the code. The state $Q$ is *at* an address $q$ if $p = q$. A *safe* derivation is one in which the value of each simple expression that the rules evaluate is in $[-999, 999]$.

A derivation of the semantics gives a run of the machine to the end of the code.

**Theorem P7.8.60 (correctness of the compiler).** Let $S$ be in the fragment, and let $\langle S, \sigma \rangle \Downarrow \tau$ have a safe derivation. Let $Q$ be a state of S8 that matches $\sigma$ at $s$ and is at $s$, with any $A$. Then S8 run from $Q$ reaches, with no fault and after a finite number of steps, a state $Q'$ that is at $s + \text{len}(S)$, that matches $\tau$, and that has the same code and the same numeral cells as $Q$.

*Proof.* The induction runs on the height of the derivation, so the claim holds for each premise of a rule. First, the only instructions of the code that write are the STA words, and they write cells of variables, which the layout keeps apart from the code and the numerals, so the code cells and the numeral cells are never changed. The rest is proved case by case.

*skip* ($\tau = \sigma$, $\text{len} = 0$). The state $Q$ is already at $s + 0$ and matches $\tau$.

*Assignment* $x := e$, with the value $v = \llbracket e \rrbracket\sigma$, $\tau = \sigma[x \mapsto v]$. The code $\text{ld}(e)$ puts $v$ in $A$: for an operand it is a LDA of a cell that holds the value of the operand, and for $o_1 \pm o_2$ it is a LDA and an ADD or SUB, with the result $v$ in $[-999, 999]$ by the safety, so no fault. Then STA writes $v$ in $\text{cell}(x)$. The counter is at $s + \ell(e) + 1 = s + \text{len}$. The cells hold $\sigma(y)$ for each $y \ne x$ and $v$ for $x$, which is $\tau$.

*Sequence* $S_1 ; S_2$, with the premises $\langle S_1, \sigma \rangle \Downarrow \rho$ and $\langle S_2, \rho \rangle \Downarrow \tau$. The state $Q$ matches $\sigma$ for the code of $S_1$ at $s$, so by the hypothesis for $S_1$ the machine reaches $Q_1$ at $s + \text{len}(S_1)$ matching $\rho$. This address is the start of $\text{code}(S_2, s + \text{len}(S_1))$, so by the hypothesis for $S_2$ the machine reaches $Q'$ at $s + \text{len}(S_1) + \text{len}(S_2)$ matching $\tau$.

*Conditional* with the test $c$ on $e$ and the value $v = \llbracket e \rrbracket\sigma$. The code $\text{ld}(e)$ gives $A = v$ and moves $p$ to $s + \ell(e)$. Suppose the test $c$ is true. For the tests $e = 0$ and $e < 0$ the jump condition holds ($A = 0$ or $A < 0$), the jump goes to $t_1 = a_1$. For the test $e \ne 0$, the test is true when $v \ne 0$, the jump JZ is not taken, JMP $t_2$ is taken with $t_2 = a_1$. In each case $p = a_1$ and the machine matches $\sigma$ still. By the hypothesis for the premise $\langle S_1, \sigma \rangle \Downarrow \tau$ the machine reaches $a_1 + \text{len}(S_1)$, where the word is JMP $z$, and it goes to $z = s + \text{len}$. Suppose the test is false. By the same reasoning the machine reaches $a_2$ (the jump is taken to $t_1 = a_2$ for $e \ne 0$ with $v = 0$, and the second jump is taken to $t_2 = a_2$ for the other tests). The hypothesis for $\langle S_2, \sigma \rangle \Downarrow \tau$ takes the machine to $a_2 + \text{len}(S_2) = z$.

*Loop, test false* (rule 6, $\tau = \sigma$). The same argument as in the conditional takes the machine to $z$ with no change, since the target of the exit is $z$.

*Loop, test true* (rule 7), with $\langle S_1, \sigma \rangle \Downarrow \rho$ and $\langle W, \rho \rangle \Downarrow \tau$, where $W$ is the loop. As in the conditional the machine enters the body at $a_1$ with the state matching $\sigma$. By the hypothesis for $S_1$ it reaches $a_1 + \text{len}(S_1)$ matching $\rho$. There the word is JMP $s$, so it reaches $s$ with a state that matches $\rho$ and the same code. By the hypothesis for $\langle W, \rho \rangle \Downarrow \tau$, which has a smaller height than the whole derivation, it reaches $s + \text{len}(W)$ matching $\tau$. $\square$

**Example P7.8.61.** The program $P_{\text{sum}}$ compiled at $s = 0$ with $\text{cell}(y) = 16$, $\text{cell}(x) = 17$, $\text{cell}(0) = 18$, $\text{cell}(1) = 19$ has $\text{len} = 2 + (1 + 3 + 6) = 12$. The words are

| address | word | meaning |
|---|---|---|
| 0 | 118 | LDA 18 |
| 1 | 216 | STA 16 |
| 2 | 117 | LDA 17 |
| 3 | 612 | JZ 12 |
| 4 | 505 | JMP 5 |
| 5 | 116 | LDA 16 |
| 6 | 317 | ADD 17 |
| 7 | 216 | STA 16 |
| 8 | 117 | LDA 17 |
| 9 | 419 | SUB 19 |
| 10 | 217 | STA 17 |
| 11 | 502 | JMP 2 |

The word at $12$ is HLT, which the user writes. For the run from $x = 3$, the next table gives the cells $16$ and $17$ on each arrival at the address $2$, with the time.

| arrival | $M[16]$ | $M[17]$ | time |
|---|---|---|---|
| 1 | 0 | 3 | 4 |
| 2 | 3 | 2 | 21 |
| 3 | 5 | 1 | 38 |
| 4 | 6 | 0 | 55 |

On the last arrival the test finds $0$: LDA $2$, JZ $1$ (taken), HLT $1$, so the run ends at the time $59$. The result $M[16] = 6 = 3 \cdot 4 / 2$ is the big step result, and the time is $17 \cdot 3 + 8 = 59$: each of the three passes takes $17$ units, and $4 + 4$ more are spent on the start and on the last test.

**Example P7.8.62.** The two branches of the conditional above cost the same time. Run with $n = -4$: LDA gives $A = -4$, JN $3$ is taken since $A < 0$, and the then-part LDA $18$, STA $16$ sets $M[16] = 0$, then JMP $8$. The time is $2 + 1 + 2 + 2 + 1 = 8$. With $n = 4$: LDA, JN not taken ($1$), JMP $6$ ($1$), LDA $19$, STA $16$ ($4$): total $2 + 1 + 1 + 4 = 8$ also, and $M[16] = 1$.

**Remark P7.8.63 (what the theorem does not say).** The theorem gives one direction: a derivation gives a machine run. It does not say that a machine that reaches the end of the code has a derivation behind it, and that converse is not proved here; Exercise 12 treats loops. A statement that diverges in the semantics has no derivation, so the theorem says nothing about it, for example $\text{while } x = 0 \text{ do } y := y + 1$ from $x = 0$. The theorem also needs the safety: the machine faults on an ADD that gives more than $999$, where the semantics has no limit.

### Examples

The first two cases show why the hypotheses are there, and the third what the theorem leaves out.

**The safety is needed.** Let $s := n + n$ with $n = 600$. The value in the semantics is $1200$. On S8, LDA $17$ gives $A = 600$ and ADD $17$ would give $1200$, which is out of $[-999, 999]$. The machine faults and the semantics has a result; the derivation is not safe, so the theorem does not apply.

**The layout is needed.** Suppose $\text{cell}(x)$ is the address of a word of the code, for example the address $3$ in the program above. A STA to $x$ changes an instruction, so the code is no longer the code that the theorem speaks of. This is why the layout puts the cells of the variables outside the code.

**Running time.** The theorem says nothing about time. For the loop $\text{while } n < 0 \text{ do } n := n + 1$ above, from $n = -3$, one pass takes $2 + 1 + 2 + 2 + 2 + 1 = 10$ and three passes take $30$. The last test takes LDA $2$, JN not taken $1$, JMP $1$, and the HLT $1$, so the total is $35$. A proof of the time needs a count of the same kind as the count of steps in Section 2.

### Exercises

Exercises 1 to 3 compile small statements by hand, and 4 to 6 count lengths and times. Exercise 7 writes out a case of the proof, 8 and 9 ask why the layout and the safety are needed, and 10 and 11 vary the compiler. Exercise 12 goes towards the converse that Remark P7.8.63 leaves open.

1. [10] Compile $s := n - 1$ at $s = 5$ with the layout of the example. Does the address $s$ of the code change the words?
2. [15] Compile $\text{if } n < 0 \text{ then } s := 0 \text{ else } s := 1$ at the address $s = 3$. Give the words.
3. [15] Compile $\text{while } n < 0 \text{ do } n := n + 1$ at $s = 0$ and run it from $n = -3$. Give the cells and the time on each arrival at the test.
4. [M20] Prove the formula $\text{len}(\text{while } c \text{ do } S_1) = \ell(e) + 3 + \text{len}(S_1)$ from the table and check that the exit address $z$ is the address after the last word.
5. [M20] Prove that $\text{len}(S) \le 6 k$ for a statement $S$ with $k$ constructs (each skip, assignment, sequence, conditional and loop counts one).
6. [20] Give the time of the code of $s := s + n$ and of $n := n - 1$. Hence give the time of one pass of the loop of $P_{\text{sum}}$ and of its whole run for $x = n$.
7. [M25] Write the case of the conditional with the test $e \ne 0$ in the proof of the theorem in full, for both values of the test.
8. [20] Why must the cells of the variables be outside the code and distinct from the numeral cells? Give a program in the fragment that fails if a variable has the cell of a numeral.
9. [20] Give a program in the fragment whose compiled code faults on S8 for a state, although the semantics has a result.
10. [M25] The statement "if c then S_1 else S_2" with the test $e = 0$ and the statement "if $e \ne 0$ then S_2 else S_1" have the same value. Show that their compiled codes have the same length, and give the time of each one for $e$ equal to $0$ and not equal to $0$.
11. [M25] Extend the fragment by the tests $e = 0$ with $e$ a sum of three operands, and give the new $\text{ld}$. State what changes in the theorem.
12. [M30] Prove the other direction for loops. Suppose that each run of the compiled body from a matching state to the end of the body has a derivation of the body, with a result that matches the state of the machine. Show that if the compiled loop halts at $s + \text{len}(W)$ from a state matching $\sigma$, then $\langle W, \sigma \rangle \Downarrow \tau$ for a $\tau$ that matches the final state. Use induction on the number of arrivals at the address $s$.

### Lean

The project has no Lean model of S8 or of the compiler. Such a model takes the step function of chapter 2 on a structure with the fields $A$, $p$ and the memory, and the compiler as a function from statements to lists of words; the correctness theorem is then a statement about iterates of the step function, proved by induction on the derivation. The nearest model in the project is the one of the MIX machine.

### Notes and history

Proving a compiler correct by induction on a derivation of the source language is the method of the first proofs of compiler correctness, in the late 1960s, and of the verified compilers of recent decades. The proof here is short because the language and the machine are small, but the same three tasks occur in a large one: a relation between the states of the source and the target, a statement of what the code does between two addresses, and an induction on the source derivation.
