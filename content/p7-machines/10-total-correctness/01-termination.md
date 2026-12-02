---
title: Termination
follows: "1.2.10"
sources: [Knu97]
reads_with: []
requires: [P1, P7.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Termination

### Statement

A triple of chapter 9 holds for a program that never stops, since no final state exists to violate it. The remedy is an integer that falls in each pass of a loop and cannot fall for ever.

**Definition P7.10.1 (total correctness).** The *total correctness triple* $[P]\,S\,[Q]$ is *valid* when for each state $\sigma$ with $\sigma \models P$ there is a state $\tau$ with $\langle S, \sigma \rangle \to \tau$, and each such $\tau$ satisfies $Q$. By determinism the state $\tau$ is unique.

**Example P7.10.2.** $[x \ge 0]\ \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}\ [x = 0]$ is valid. The triple $[\mathit{true}]\ \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}\ [x = 0]$ is not valid, although the partial triple is. The state $x = -1$ satisfies the precondition and the loop does not stop.

**Example P7.10.3.** $[x \ge 0]\ y := x + 1\ [y > 0]$ is valid. For a program without a loop, total and partial correctness are the same, since each run stops.

**Theorem P7.10.4 (total is partial plus termination).** $[P]\,S\,[Q]$ is valid if and only if $\{P\}\,S\,\{Q\}$ is valid and for each $\sigma \models P$ the program $S$ stops from $\sigma$.

*Proof.* Suppose the total triple is valid. For $\sigma \models P$ a final state exists, so $S$ stops, and each final state satisfies $Q$, so the partial triple is valid. Conversely, if $S$ stops from each $\sigma \models P$, a final state $\tau$ exists, and the partial triple gives $\tau \models Q$. $\square$

So a proof of total correctness has two parts, done one after the other: the partial proof of chapter 9, and a proof of termination. Only the loop can fail to stop, since the other constructs run their parts once.

A loop stops when some measure of the work left falls in each pass and cannot fall for ever. The measure need only behave on the states that the loop reaches, and the invariant describes those states.

**Definition P7.10.5 (variant function).** Let $W$ be $\texttt{while } B \texttt{ do } S \texttt{ od}$ and $I$ an invariant. An integer expression $t$ is a *variant* for $I$ when

1. $I \wedge B \Rightarrow t \ge 0$, and
2. the triple $[I \wedge B \wedge t = z]\ S\ [I \wedge t < z]$ is valid, where $z$ is a logical variable.

In words: at the head of a pass the variant is not negative, and the pass makes it smaller.

**Example P7.10.6.** For $\texttt{while } i < n \texttt{ do } i := i + 1 \texttt{ od}$ with the invariant $i \le n$, the variant $n - i$ works. It is $\ge 0$ when $i < n$. A pass takes $n - i = z$ to $n - (i + 1) = z - 1 < z$.

**Example P7.10.7.** For $\texttt{while } x \ne 0 \texttt{ do } x := x - 2 \texttt{ od}$ take the invariant $x \ge 0 \wedge x \bmod 2 = 0$. The expression $x$ is a variant. With $B$ true, $x \ne 0$ and $x \ge 0$, so $x \ge 2$, and a pass gives $x - 2 \ge 0$, even and smaller. Without the conjunct "even" the claim fails: from $x = 1$ the pass gives $x = -1$ and the invariant breaks, and the loop does not stop from $x = 1$.

**Theorem P7.10.8 (the rule of total correctness for the loop).** Let $I$ be an invariant of $W$ and $t$ a variant for $I$. Then $[I]\ W\ [I \wedge \neg B]$ is valid.

*Proof.* The idea is induction on the value of the variant: a pass takes the loop to a state with a smaller value, where the claim already holds. First claim: for each $v \ge 0$ and each $\sigma \models I \wedge B$ with $[\![t]\!]\sigma = v$, the loop stops from $\sigma$ in a state $\tau \models I \wedge \neg B$. Use strong induction on $v$. Condition 2 gives a state $\sigma'$ with $\langle S, \sigma \rangle \to \sigma'$, $\sigma' \models I$ and $[\![t]\!]\sigma' < v$. If $B$ is false in $\sigma'$, the loop stops at $\tau = \sigma'$, and $\tau \models I \wedge \neg B$. If $B$ is true in $\sigma'$, then $\sigma' \models I \wedge B$, so $[\![t]\!]\sigma' \ge 0$ by condition 1, and the induction hypothesis gives a $\tau$ with $\langle W, \sigma' \rangle \to \tau$ and $\tau \models I \wedge \neg B$. In both cases the big step rule for a true test gives $\langle W, \sigma \rangle \to \tau$. Now let $\sigma \models I$. If $B$ is false in $\sigma$, then $\tau = \sigma$. If $B$ is true, the first claim applies. Each final state is this $\tau$ by determinism. $\square$

**Corollary P7.10.9 (number of passes).** Under the hypotheses of the theorem, the loop makes at most $[\![t]\!]\sigma$ passes from a state $\sigma \models I \wedge B$, and none from a state with $\neg B$.

*Proof.* Each pass lowers the value of $t$ by at least $1$, and $t \ge 0$ at each head where the body runs, so there are at most $[\![t]\!]\sigma$ passes. $\square$

**Example P7.10.10.** $\mathrm{W}_1$ with $n = 5$ has the variant $n - i$. The values at the head are $5, 4, 3, 2, 1, 0$ and the loop makes $5$ passes, as many as the value of the variant at the start, so the bound of the corollary is reached.

**Example P7.10.11 (the four loops of chapter 9).** The table gives a variant for each loop and the bound of passes.

| loop | invariant | variant | why it falls | passes |
|---|---|---|---|---|
| $\mathrm{W}_1$ | $2s = i(i+1) \wedge 0 \le i \le n$ | $n - i$ | $i$ grows by $1$ | $n$ |
| D | $m = qn + r \wedge r \ge 0 \wedge n > 0$ | $r$ | $r$ falls by $n \ge 1$ | $\lfloor m/n \rfloor$ |
| E | $a \ge 0 \wedge b \ge 0 \wedge \gcd(a,b) = \gcd(m,n)$ | $b$ | $b' = a \bmod b < b$ | at most $b$ at the start |
| P | $z x^k = a^n \wedge k \ge 0$ | $k$ | $k - 1$ or $k/2$ with $k > 0$ | $\text{popcount}(n) + \text{bitlength}(n) - 1$ for $n \ge 1$ |

For E the loop with $b' = a \bmod b$ has $0 \le b' < b$ when $b > 0$, so $b' \le b - 1$. For P with $n = 11$ the value of $k$ at the head is $11, 10, 5, 4, 2, 1, 0$, and the loop makes $6$ passes, since $1011$ has three ones and four digits. For D with $m = 23$, $n = 5$ it makes $4$ passes, and for E with $m = 119$, $n = 544$ it makes $5$.

A pass may raise one quantity while it lowers a more important one. An integer variant must then weigh the two against each other, and a pair compared lexicographically does this without weights.

**Definition P7.10.12 (lexicographic order).** On pairs of natural numbers, $(x', y') <_{\text{lex}} (x, y)$ means $x' < x$, or $x' = x$ and $y' < y$. This order is well founded: a descending chain has a first component that is a descending chain of natural numbers, so it is constant from some point on, and from there the second component descends.

**Example P7.10.13.** $(2, 100) >_{\text{lex}} (1, 10^6) >_{\text{lex}} (1, 7) >_{\text{lex}} (0, 10^9)$. The first component decides, however large the second is.

**Theorem P7.10.14 (the pair as a variant).** The rule of the loop holds with a variant that takes values in $\mathbb{N} \times \mathbb{N}$ with $<_{\text{lex}}$ in place of $\mathbb{N}$ with $<$.

*Proof.* The proof of the loop rule used only that the values of $t$ are in a well founded set and fall in each pass: it is an induction on this order. $\square$

**Example P7.10.15.** Let $N \ge 1$ be a constant and let $L$ be

$$\texttt{while } x > 0 \vee y > 0 \texttt{ do if } y > 0 \texttt{ then } y := y - 1 \texttt{ else } x := x - 1 ; y := N \texttt{ fi od}.$$

An integer variant exists, but it must weigh $x$ against $y$ by a factor that depends on the reset $y := N$. The pair needs no weight: take the invariant $x \ge 0 \wedge y \ge 0$ and the variant $(x, y)$. If $y > 0$ the pass takes $(x, y)$ to $(x, y - 1)$. If $y = 0$ then $x > 0$ and the pass takes $(x, 0)$ to $(x - 1, N)$, which is smaller in the first component. A run from $x = 2$, $y = 3$ with $N = 4$ makes $13 = y + x(N+1)$ passes, and from $x = 3$, $y = 0$ it makes $15$.

**An open case.** The loop $\texttt{while } n \ne 1 \texttt{ do if } n \bmod 2 = 0 \texttt{ then } n := n \operatorname{div} 2 \texttt{ else } n := 3n + 1 \texttt{ fi od}$ stops from $n = 7$ after $16$ passes and from $n = 27$ after $111$. Nobody knows an invariant and a variant that prove that it stops from each $n \ge 1$, and whether it does is an open problem.

### Examples

**A full proof of total correctness of E.** From Section 3 of chapter 9, $\{m \ge 0 \wedge n \ge 0\}\ \mathrm{E}\ \{a = \gcd(m, n)\}$. For the termination: the invariant $I$ of E gives $b \ge 0$, and $B$ gives $b \ne 0$, so $b > 0$. A pass sets $b' = a \bmod b$, and for $b > 0$ the remainder is in $[0, b - 1]$, so $b' < b$. By the theorem, E stops and the number of passes is at most $n$. So $[m \ge 0 \wedge n \ge 0]\ \mathrm{E}\ [a = \gcd(m, n)]$ is valid. The bound $n$ is far from the real number, which Section 3 gives as a logarithm.

**A variant that does not exist.** The loop $\texttt{while } x \ne 0 \texttt{ do } x := x + 1 \texttt{ od}$ with the invariant $\mathit{true}$ has no variant, since from $x = 1$ it never stops. With the invariant $x \le 0$ the variant $-x$ works. The proof of total correctness says: $[x \le 0]\ \cdot\ [x = 0]$.

**Two variants for D.** The expression $q$ is not a variant for D, since it grows. The expression $r$ is one: the invariant has $r \ge 0$, and each pass lowers $r$ by $n > 0$. The expression $m - q$ falls by one in each pass. It is not negative only if $q \ge 0$ is a conjunct of the invariant, since $m - q = q(n - 1) + r$. With this conjunct it is a variant as well, and it bounds the passes by $m$. The variant $r$ gives the better bound $\lfloor m / n \rfloor$.

### Exercises

Exercises 1 to 6 find variants for concrete loops, and 7 to 9 test the definition and the proofs of the section.

1. [10] Give an invariant and a variant for $\texttt{while } i > 0 \texttt{ do } i := i - 3 \texttt{ od}$. Does the loop stop from each $i$? How many passes does it make from $i = 10$?
2. [15] Prove $[n \ge 0]\ f := 1 ; i := 1 ; \texttt{while } i \le n \texttt{ do } f := f i ; i := i + 1 \texttt{ od}\ [f = n!]$.
3. [15] Count the passes of P for $n = 1, 2, 3, 7, 8, 64$. Compare with $\text{popcount}(n) + \text{bitlength}(n) - 1$.
4. [M20] Prove the formula of the table: P makes $\text{popcount}(n) + \text{bitlength}(n) - 1$ passes for $n \ge 1$.
5. [M20] Show that the program $\texttt{while } x \ne y \texttt{ do if } x > y \texttt{ then } x := x - y \texttt{ else } y := y - x \texttt{ fi od}$ stops from each $x, y > 0$. Give the variant.
6. [M22] Prove the claim of the example of the pair: $L$ with $N = 4$ makes $y + 5x$ passes from $x, y \ge 0$.
7. [M25] Show that condition 1 of the definition of a variant cannot be dropped. Give a loop that does not stop, an invariant, and an integer expression that falls in each pass.
8. [M15] Let $t$ be a variant for $I$. Show that $2t + 5$ is a variant. Show that $-t$ is not a variant, unless the loop does not run.
9. [M25] Let $S$ be a program with two sequential loops $W_1 ; W_2$. Show that $[P]\,S\,[Q]$ is derivable from total triples for $W_1$ and $W_2$. Show that nested loops need a variant for the inner loop and one for the outer.

### Lean

The loop rule of the Lean model of MIX is a total rule in the sense of this section. Its invariant is indexed by the number $k$ of passes still to run, so the index plays the part of the variant, and the conclusion puts the machine in a state at the exit after $\sum_{k < n} t_b(k) + t_e$ units of time. Because a triple there asks for the existence of a number of steps, the statement that the program stops is part of every triple, and the theorem `Triple.halts` turns a triple whose exit holds HLT into a halted state. The well founded relations of P1 are the well founded relations of Lean.

### Notes and history

The use of a variant is due to Floyd (1967), who asked for a well ordered set and a function into it. Turing had the same idea in a paper of 1949 on the checking of a large routine, with an ordinal in place of a number. Section 1.2.1 of TAOCP treats Algorithm 1.1E by the method of assertions. The loop of the Collatz problem is a famous case without a known variant. The use of the lexicographic order for nested loops is standard and is in the text of Apt, de Boer and Olderog. Gries develops the loop from the variant and the invariant together.
