---
title: Assertions and triples
follows: "1.2.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Assertions and triples

### Statement

A proof of correctness needs a language for the claims and a meaning for "this program is correct". The language is that of assertions, the claim is the triple, and both are defined here on the while language of chapter 8.

A *state* $\sigma$ maps each variable to an integer. An *expression* $e$ is built from integer constants, variables, $+$, $-$, $\times$, $\operatorname{div}$ and $\bmod$. A *test* $B$ compares two expressions with $=$, $\ne$, $<$, $\le$, $>$ or $\ge$, and may use $\wedge$, $\vee$ and $\neg$. A *program* $S$ is one of

$$\texttt{skip},\qquad x := e,\qquad S_1 ; S_2,\qquad \texttt{if } B \texttt{ then } S_1 \texttt{ else } S_2 \texttt{ fi},\qquad \texttt{while } B \texttt{ do } S \texttt{ od}.$$

The value $[\![e]\!]\sigma$ of an expression and the truth of a test in a state are the usual ones. The notation $\sigma[x \mapsto v]$ is the state that is equal to $\sigma$ except that it gives $v$ to $x$. The *big step relation* $\langle S, \sigma \rangle \to \tau$ says that the run of $S$ from $\sigma$ ends in $\tau$. It is the smallest relation with these rules.

| program | condition | result |
|---|---|---|
| skip | none | $\langle \texttt{skip}, \sigma \rangle \to \sigma$ |
| $x := e$ | none | $\langle x := e, \sigma \rangle \to \sigma[x \mapsto [\![e]\!]\sigma]$ |
| $S_1 ; S_2$ | $\langle S_1, \sigma \rangle \to \sigma'$ and $\langle S_2, \sigma' \rangle \to \tau$ | $\langle S_1 ; S_2, \sigma \rangle \to \tau$ |
| if | $B$ true in $\sigma$ and $\langle S_1, \sigma \rangle \to \tau$ | $\langle \texttt{if}\ B \dots, \sigma \rangle \to \tau$ |
| if | $B$ false in $\sigma$ and $\langle S_2, \sigma \rangle \to \tau$ | $\langle \texttt{if}\ B \dots, \sigma \rangle \to \tau$ |
| while | $B$ false in $\sigma$ | $\langle \texttt{while}\ B \dots, \sigma \rangle \to \sigma$ |
| while | $B$ true, $\langle S, \sigma \rangle \to \sigma'$ and $\langle \texttt{while}\ B \dots, \sigma' \rangle \to \tau$ | $\langle \texttt{while}\ B \dots, \sigma \rangle \to \tau$ |

Chapter 8 proves that for given $S$ and $\sigma$ there is at most one $\tau$, and none when the run does not stop; this is why "the final state" makes sense.

**Definition P7.9.1 (assertion).** An *assertion* is a formula about the values of variables. It is built from tests with $\wedge$, $\vee$, $\neg$, $\Rightarrow$ and the quantifiers $\forall$ and $\exists$ over the integers. Write $\sigma \models P$ when $P$ is true in the state $\sigma$. Write $P \Rightarrow Q$ when each state that satisfies $P$ satisfies $Q$. The assertion $\mathit{true}$ holds in each state and $\mathit{false}$ in none.

**Example P7.9.2.** The assertion $x \ge 0 \wedge y = 2x$ holds in the state $x = 3, y = 6$ and does not hold in $x = 3, y = 5$ or in $x = -1, y = -2$. The assertion $\exists k\,(x = 2k)$ says that $x$ is even. It holds in $x = -4$, not in $x = 7$.

**Example P7.9.3.** The implication $x \ge 2 \Rightarrow x > 0$ holds. The implication $x > 0 \Rightarrow x \ge 2$ does not, because $x = 1$ is a counterexample. An assertion $P$ is *stronger* than $Q$ when $P \Rightarrow Q$. The assertion $\mathit{false}$ is the strongest and $\mathit{true}$ is the weakest.

A good claim has a weak precondition, so that it applies to many starts, and a strong postcondition, so that it tells much.

**Definition P7.9.4 (triple, partial correctness).** Let $P$ and $Q$ be assertions and $S$ a program. The triple $\{P\}\,S\,\{Q\}$ is *valid* when, for each state $\sigma$ with $\sigma \models P$ and each state $\tau$ with $\langle S, \sigma \rangle \to \tau$, also $\tau \models Q$. Then $P$ is the *precondition* and $Q$ the *postcondition*.

If $S$ does not stop from $\sigma$, no $\tau$ exists and the condition is empty. This is why validity is called *partial correctness*: the triple says "if the program stops, the result is right", and chapter 10 adds that it stops.

**Example P7.9.5.** The triple $\{x \ge 0\}\ y := x + 1\ \{y > 0\}$ is valid. A state with $x \ge 0$ ends with $y = x + 1 \ge 1$. The triple $\{x > 0\}\ x := x - 1\ \{x > 0\}$ is not valid. The state $x = 1$ satisfies the precondition and ends with $x = 0$.

**Example P7.9.6.** The triple $\{\mathit{true}\}\ \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}\ \{x = 0\}$ is valid. From $x \ge 0$ the loop stops with $x = 0$. From $x < 0$ it never stops and the condition is empty. So the program fails to stop from every negative integer, and partial correctness does not mind.

A postcondition often has to mention a value that the program destroys, such as the old $x$ after a swap; a variable outside the program can carry it.

**Definition P7.9.7 (logical variable).** A *logical variable* is a variable that occurs in the assertions of a triple and does not occur in the program. It names a value of the start. A triple with a logical variable $z$ is valid when it is valid for each value of $z$.

**Example P7.9.8.** Let $S$ be the program $t := x ; x := y ; y := t$. The triple $\{x = x_0 \wedge y = y_0\}\ S\ \{x = y_0 \wedge y = x_0\}$ has the logical variables $x_0$ and $y_0$. It says that $S$ swaps $x$ and $y$. Without them the postcondition could not name the old values.

**Example P7.9.9.** The triple $\{x = x_0\}\ x := x + 1\ \{x = x_0 + 1\}$ is valid. The triple $\{\mathit{true}\}\ x := x + 1\ \{x = x_0 + 1\}$ is not valid, since $x_0$ may be any value and the precondition does not tie it to $x$.

Some facts follow from the definition alone, whatever the program.

**Theorem P7.9.10 (simple facts on triples).** Let $S$ be any program. (a) $\{\mathit{false}\}\,S\,\{Q\}$ is valid for each $Q$. (b) $\{P\}\,S\,\{\mathit{true}\}$ is valid for each $P$. (c) If $\{P\}\,S\,\{Q_1\}$ and $\{P\}\,S\,\{Q_2\}$ are valid, so is $\{P\}\,S\,\{Q_1 \wedge Q_2\}$. (d) If $\{P_1\}\,S\,\{Q\}$ and $\{P_2\}\,S\,\{Q\}$ are valid, so is $\{P_1 \vee P_2\}\,S\,\{Q\}$. (e) If $P' \Rightarrow P$, $\{P\}\,S\,\{Q\}$ is valid and $Q \Rightarrow Q'$, then $\{P'\}\,S\,\{Q'\}$ is valid.

*Proof.* Each part unfolds the definition. (a) No state satisfies $\mathit{false}$, so the condition of the definition is empty. (b) Each state satisfies $\mathit{true}$. (c) Let $\sigma \models P$ and $\langle S, \sigma \rangle \to \tau$. By the two premises $\tau \models Q_1$ and $\tau \models Q_2$, so $\tau \models Q_1 \wedge Q_2$. (d) A state that satisfies $P_1 \vee P_2$ satisfies $P_1$ or $P_2$, and in each case the matching premise gives $\tau \models Q$. (e) Let $\sigma \models P'$. Then $\sigma \models P$, so $\tau \models Q$ and $\tau \models Q'$. $\square$

Part (e) says that a triple stays valid when the precondition gets stronger and the postcondition gets weaker; it is the idea behind the rule of consequence in Section 2.

**Definition P7.9.11 (specification of an algorithm).** A *specification* of an algorithm is a pair of a precondition and a postcondition, with logical variables for the input. A program *meets* the specification when the triple is valid.

**Example P7.9.12.** The specification of the loop form of Algorithm 1.1E (the program E of the Examples) is $m = m_0 \wedge n = n_0 \wedge m_0 \ge 0 \wedge n_0 \ge 0$ for the precondition and $a = \gcd(m_0, n_0)$ for the postcondition. The convention is $\gcd(0, 0) = 0$, so that the claim holds for all non-negative inputs.

**Example P7.9.13.** The specification of integer division is $m \ge 0 \wedge n > 0 \wedge m = m_0 \wedge n = n_0$ and $m_0 = q\,n_0 + r \wedge 0 \le r < n_0$. The program that meets it is the loop D of the Examples.

### Examples

Section 3 proves four loops. Here are their texts and one run of each; the table lists the state at the head of the loop, before each test.

The program $\mathrm{W}_1$ sums $1 + 2 + \cdots + n$:

$$s := 0 ;\ i := 0 ;\ \texttt{while } i < n \texttt{ do } i := i + 1 ;\ s := s + i \texttt{ od}.$$

The program D divides $m$ by $n$ by repeated subtraction:

$$q := 0 ;\ r := m ;\ \texttt{while } r \ge n \texttt{ do } r := r - n ;\ q := q + 1 \texttt{ od}.$$

The program E is the loop form of Algorithm 1.1E:

$$a := m ;\ b := n ;\ \texttt{while } b \ne 0 \texttt{ do } r := a \bmod b ;\ a := b ;\ b := r \texttt{ od}.$$

The program P computes $a^n$ by repeated squaring, for $n \ge 0$:

$$z := 1 ;\ x := a ;\ k := n ;\ \texttt{while } k > 0 \texttt{ do if } k \bmod 2 = 1 \texttt{ then } z := z x ;\ k := k - 1 \texttt{ else } x := x x ;\ k := k \operatorname{div} 2 \texttt{ fi od}.$$

| run | states at the head of the loop | final state |
|---|---|---|
| $\mathrm{W}_1$, $n = 5$ | $(i, s) = (0,0), (1,1), (2,3), (3,6), (4,10), (5,15)$ | $s = 15$ |
| D, $m = 23$, $n = 5$ | $(q, r) = (0,23), (1,18), (2,13), (3,8), (4,3)$ | $q = 4$, $r = 3$ |
| E, $m = 119$, $n = 544$ | $(a, b) = (119,544), (544,119), (119,68), (68,51), (51,17), (17,0)$ | $a = 17$ |
| P, $a = 3$, $n = 11$ | $(z, x, k) = (1,3,11), (3,3,10), (3,9,5), (27,9,4), (27,81,2), (27,6561,1), (177147,6561,0)$ | $z = 177147 = 3^{11}$ |

Each final state satisfies the postcondition of its specification: $15 = 5 \cdot 6 / 2$, $23 = 4 \cdot 5 + 3$ with $0 \le 3 < 5$, $17 = \gcd(119, 544)$, and $177147 = 3^{11}$. A table of one run proves nothing about other inputs; the proof of Section 3 covers them.

Now a loop that sometimes never ends. Take $\{x \ge 0\}\ \texttt{while } x \ne 5 \texttt{ do } x := x + 1 \texttt{ od}\ \{x = 5\}$. A run from $x = 2$ ends with $x = 5$. A run from $x = 7$ does not stop, so it lies outside the claim and is never a counterexample, however long it runs. The triple is valid.

Last, strongest and weakest. Let $S$ be $x := x + 2$. For the precondition $x \ge 0$ the strongest valid postcondition is $x \ge 2$. For the postcondition $x \le 10$ the weakest valid precondition is $x \le 8$. The first is the image of the set $x \ge 0$ under the assignment and the second is the preimage of the set $x \le 10$. Section 2 of chapter 10 turns the second into a rule.

### Exercises

Exercises 1 and 2 test the definition of validity and the language of assertions. Exercises 5 and 6 probe the two places where the definition can surprise a reader, a program that never stops and a logical variable. Exercises 4, 7 and 9 ask for strongest postconditions and weakest preconditions, and 8 runs E on inputs with a zero.

1. [10] Decide which triples are valid. (a) $\{x = 1\}\ x := x + 1\ \{x = 2\}$. (b) $\{x > 0\}\ x := x - 1\ \{x > 0\}$. (c) $\{\mathit{true}\}\ \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}\ \{x = 0\}$. (d) $\{x \ge 0\}\ \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}\ \{x = 0\}$.
2. [10] Write as an assertion: $x$ is a multiple of $3$, and $y$ is the larger of $x$ and $5$.
3. [M15] Prove that if $\{P\}\,S\,\{Q\}$ is valid and $\{P\}\,S\,\{R\}$ is valid, then $\{P\}\,S\,\{Q \vee R\}$ is valid. Show that the converse fails.
4. [15] Find the strongest $Q$ with $\{x \ge 0 \wedge y = 3\}\ y := y + x\ \{Q\}$, as an assertion on $x$ and $y$.
5. [M20] Let $S$ be $\texttt{while } \mathit{true} \texttt{ do skip od}$. Show that $\{P\}\,S\,\{Q\}$ is valid for all $P$ and $Q$.
6. [M20] Show that $\{x = x_0\}\ x := x + 1\ \{x = x_0 + 1\}$ is valid and that $\{\mathit{true}\}\ x := x + 1\ \{x = x_0 + 1\}$ is not. Give the state that refutes the second.
7. [M22] Let $S$ be $x := x + 1 ; y := y + x$. Find the weakest $P$ such that $\{P\}\,S\,\{y = 10\}$ is valid.
8. [20] Run the program E of the Examples on $m = 0$, $n = 6$, then on $m = 6$, $n = 0$, then on $m = n = 0$. Give the final $a$ and say if the postcondition $a = \gcd(m_0, n_0)$ holds in each.
9. [M25] Show that for a fixed $S$ and $P$ there is a strongest $Q$ with $\{P\}\,S\,\{Q\}$ valid. Describe it as a set of states.

### Lean

The project has no Lean model of the while language yet; chapter 11 builds it. It has a machine form of the triple: a precondition and a postcondition, and besides them the entry and exit addresses, the time, and the cells that the code may write. Like the triple of this section it is a statement about runs, here of the model of MIX.

### Notes and history

The triple was introduced by Hoare in 1969, after the method of assertions of Floyd (1967) for flow charts. Goldstine and von Neumann had an early form of the idea in 1947. Defining the meaning of the triple through a relation of states is the usual choice in the text of Apt, de Boer and Olderog, where it is called the partial correctness formula. Gries gives the same idea through the weakest precondition, which chapter 10 treats. Defining validity first and deriving the rules after it lets a reader see why each rule is true and not only that it is allowed.
