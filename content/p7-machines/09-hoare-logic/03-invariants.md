---
title: Loop invariants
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
## Loop invariants

### Statement

A loop runs its body an unknown number of times. A proof cannot follow each pass, so it finds one fact that each pass keeps true. This fact is the invariant, and the loop rule of Section 2 turns it into a postcondition.

**Definition P7.9.26 (invariant).** Let $W$ be the loop $\texttt{while } B \texttt{ do } S \texttt{ od}$. An assertion $I$ is an *invariant* of $W$ when $\{I \wedge B\}\,S\,\{I\}$ is valid.

**Example P7.9.27.** For $W = \texttt{while } i < n \texttt{ do } i := i + 1 \texttt{ od}$ the assertion $i \le n$ is an invariant. If $i \le n$ and $i < n$, then after the body $i + 1 \le n$. The assertion $i \ge 0$ is an invariant as well, and so is $i \le n \wedge i \ge 0$. The assertion $i = 0$ is not: the state $i = 0$, $n = 3$ ends the body with $i = 1$.

**Example P7.9.28.** For $W = \texttt{while } x \ne 0 \texttt{ do } x := x - 2 \texttt{ od}$ the assertion $\exists k\,(x = 2k)$ is an invariant, since $x$ even gives $x - 2$ even. The assertion $x \ge 0$ is not, since $x = 1$ gives $-1$.

An invariant needs not be useful. The assertion $\mathit{true}$ is an invariant of each loop. A useful invariant has to give, at the exit, the postcondition. This sets the three checks.

**Theorem P7.9.29 (the three checks).** Let $W$ be $\texttt{while } B \texttt{ do } S \texttt{ od}$ and let $T$ be a program (the *initialisation*). Suppose that

1. *initialisation:* $\{P\}\,T\,\{I\}$ is valid,
2. *preservation:* $\{I \wedge B\}\,S\,\{I\}$ is valid,
3. *exit:* $I \wedge \neg B \Rightarrow Q$.

Then $\{P\}\ T ; W\ \{Q\}$ is valid. If the three triples are derivable, so is this one.

*Proof.* From check 2 the loop rule gives $\{I\}\,W\,\{I \wedge \neg B\}$. Consequence with check 3 gives $\{I\}\,W\,\{Q\}$. Composition with check 1 gives $\{P\}\,T ; W\,\{Q\}$. Each step is a rule, so a derivation of the premises gives a derivation of the conclusion. $\square$

The three checks have a clear meaning. Check 1 says that the invariant is true when the loop begins. Check 2 says that a pass of the body keeps it true. Check 3 says that when the test fails, the invariant is strong enough to give the result. A proof of a loop is always a search for an $I$ that passes all three. If an attempt fails, the failing check tells what to change: a failure of check 1 or 2 means $I$ is too strong, and a failure of check 3 means $I$ is too weak.

**Example P7.9.30 (too weak, too strong).** Take $\mathrm{W}_1$ of Section 1, with $Q$ the assertion $2s = n(n+1)$. The choice $I = \mathit{true}$ passes checks 1 and 2 and fails check 3, since $\mathit{true} \wedge i \ge n$ does not give $Q$. The choice $I = (2s = i(i+1))$ also fails check 3, because the exit gives only $i \ge n$ and not $i = n$. The choice $I = (2s = i(i+1) \wedge i = 0)$ passes check 1 and fails check 2, since after one pass $i = 1$. The right choice is $I = (2s = i(i+1) \wedge 0 \le i \le n)$.

**Finding an invariant.** There are three techniques. They come from Gries and are standard.

*Replace a constant by a variable.* The postcondition often says something about the whole input, as $2s = n(n+1)$ for $n$. Take a variable $i$ for the part that the loop has done so far, and write the postcondition for $i$ in place of $n$. Add the bound $0 \le i \le n$. This gives $2s = i(i+1) \wedge 0 \le i \le n$. At the exit, $i = n$ and the original claim returns.

*Drop a conjunct.* A postcondition of the form $R \wedge C$ may come from a loop that runs until $C$ holds. Take $R$ for the invariant and $\neg C$ for the test. For the division, the postcondition is $m = qn + r \wedge 0 \le r < n$. The conjunct $r < n$ is the exit condition, since the loop runs while $r \ge n$. The rest is the invariant.

*Read it from a table.* Run the loop on a small input, write the state at the head of the loop, and look for a relation that is the same in each row. The run of E on $m = 119$, $n = 544$ of Section 1 has the pairs $(119,544), (544,119), (119,68), (68,51), (51,17), (17,0)$. The sum $a + b$ changes. The product changes. The greatest common divisor of the two numbers is $17$ in each row. This is the invariant.

**Example P7.9.31 (a table that proves nothing, and one that guides).** The column $2s$ of $\mathrm{W}_1$ with $n = 5$ has $0, 2, 6, 12, 20, 30$. The column $i(i+1)$ has the same numbers. One run suggests the law. The proof below shows it for all $n$.

**Theorem P7.9.32 ($\mathrm{W}_1$).** $\{n \ge 0\}\ \mathrm{W}_1\ \{2s = n(n+1)\}$ is derivable.

*Proof.* The invariant is $I = (2s = i(i+1) \wedge 0 \le i \le n)$. Check 1: after $s := 0 ; i := 0$ the values give $2s = 0 = i(i+1)$, and $0 \le 0 \le n$ because $n \ge 0$. Check 2: let $I$ hold and $i < n$. The body sets $i' = i + 1$ and $s' = s + i + 1$. Then $2s' = i(i+1) + 2(i+1) = (i+1)(i+2) = i'(i'+1)$. Also $0 \le i < i' = i + 1 \le n$. Check 3: $I \wedge \neg(i < n)$ gives $i \ge n$ and $i \le n$, so $i = n$, and $2s = n(n+1)$. $\square$

The proof outline of the whole program, with the assertion before each line, is

```
{n >= 0}
s := 0; i := 0;
{2s = i(i+1) and 0 <= i <= n}                 invariant
while i < n do
    {2s = i(i+1) and 0 <= i <= n and i < n}
    i := i + 1;
    {2s = (i-1) i and 0 <= i-1 and i <= n}
    s := s + i
    {2s = i(i+1) and 0 <= i <= n}
od
{2s = i(i+1) and 0 <= i <= n and i >= n}
{2s = n(n+1)}
```

The assertion between the two assignments is the postcondition of $i := i + 1$ and the precondition of $s := s + i$. It is $2(s + i) = i(i+1)$ rewritten in terms of the old $i$ after the first assignment, and it is the one that makes the invariant true again.

**Theorem P7.9.33 (D).** $\{m \ge 0 \wedge n > 0\}\ \mathrm{D}\ \{m = qn + r \wedge 0 \le r < n\}$ is derivable, where $m$ and $n$ are not assigned.

*Proof.* The invariant is $I = (m = qn + r \wedge r \ge 0 \wedge n > 0)$. Check 1: after $q := 0 ; r := m$ the values give $qn + r = m$, $r = m \ge 0$, and $n > 0$ is given. Check 2: let $I$ hold and $r \ge n$. The body sets $r' = r - n \ge 0$ and $q' = q + 1$. Then $q'n + r' = qn + n + r - n = m$. The value of $n$ does not change. Check 3: $I \wedge r < n$ gives $m = qn + r$ with $0 \le r < n$. $\square$

**Theorem P7.9.34 (E, Algorithm 1.1E).** $\{m \ge 0 \wedge n \ge 0\}\ \mathrm{E}\ \{a = \gcd(m, n)\}$ is derivable, with $\gcd(0, 0) = 0$.

*Proof.* The invariant is $I = (a \ge 0 \wedge b \ge 0 \wedge \gcd(a, b) = \gcd(m, n))$. Check 1: after $a := m ; b := n$ the invariant is the precondition. Check 2: let $I$ hold and $b \ne 0$, so $b > 0$. The body sets $r = a \bmod b$, then $a' = b$ and $b' = r$. Here $0 \le r < b$, so $a' > 0$ and $b' \ge 0$. By the division of $a$ by $b$, $a = qb + r$ for an integer $q$. A common divisor of $a$ and $b$ divides $r = a - qb$, so it divides $b$ and $r$. A common divisor of $b$ and $r$ divides $a = qb + r$, so it divides $a$ and $b$. The two pairs have the same common divisors, so $\gcd(a', b') = \gcd(b, r) = \gcd(a, b) = \gcd(m, n)$. Check 3: $I \wedge b = 0$ gives $\gcd(a, 0) = a$ for $a \ge 0$, so $a = \gcd(m, n)$. $\square$

The proof of E is the proof of Algorithm 1.1E of TAOCP, seen as a loop. The invariant replaces the argument "the pair $(m, n)$ has the same divisors as the pair $(n, r)$". Note that the statement that the loop stops is not in this proof. The proof of termination is Section 1 of chapter 10.

**Theorem P7.9.35 (P).** $\{n \ge 0\}\ \mathrm{P}\ \{z = a^n\}$ is derivable.

*Proof.* The invariant is $I = (z\,x^k = a^n \wedge k \ge 0)$. Check 1: after $z := 1 ; x := a ; k := n$ the values give $1 \cdot a^n = a^n$ and $k = n \ge 0$. Check 2: let $I$ hold and $k > 0$. If $k$ is odd, the body sets $z' = zx$ and $k' = k - 1 \ge 0$, and $z' x^{k'} = z x^{k} = a^n$. If $k$ is even, then $k \ge 2$ and the body sets $x' = x^2$ and $k' = k/2 \ge 1$, so $z\,x'^{k'} = z x^{2 \cdot k/2} = z x^k = a^n$. Check 3: $k \ge 0$ and $k \le 0$ give $k = 0$, so $z \cdot x^0 = z = a^n$. $\square$

### Examples

**The invariant on the run of $\mathrm{W}_1$ and E.** The table gives, for $\mathrm{W}_1$ with $n = 5$, the head of the loop, the value of $2s$ and of $i(i+1)$.

| pass | $i$ | $s$ | $2s$ | $i(i+1)$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 2 | 2 |
| 2 | 2 | 3 | 6 | 6 |
| 3 | 3 | 6 | 12 | 12 |
| 4 | 4 | 10 | 20 | 20 |
| 5 | 5 | 15 | 30 | 30 |

For E with $m = 119$, $n = 544$ the value $\gcd(a, b)$ is $17$ in all of the six rows, and the last row has $b = 0$ and $a = 17$.

**The invariant of D on a run.** With $m = 23$, $n = 5$ the pairs $(q, r)$ at the head are $(0,23), (1,18), (2,13), (3,8), (4,3)$. The values of $qn + r$ are $23$ in each row. The test $r \ge 5$ is true in the first four rows and false in the last, and the last row has $r = 3 < 5$.

**The invariant of P on a run.** With $a = 3$, $n = 11$ the triples $(z, x, k)$ are $(1,3,11)$, $(3,3,10)$, $(3,9,5)$, $(27,9,4)$, $(27,81,2)$, $(27,6561,1)$, $(177147,6561,0)$. The value of $z x^k$ is $3^{11} = 177147$ in each row: for example $27 \cdot 81^2 = 27 \cdot 6561 = 177147$. The body runs six times for the exponent $11$: three odd steps, one for each one of the binary form $1011$, and three halvings.

**An invariant that fails on a test.** For D, the choice $I' = (m = qn + r \wedge r < n)$ fails check 1 for $m = 23$, $n = 5$, since $r = 23 \not< 5$. The state after the initialisation is a counterexample, and it is a run of the program that shows it.

### Exercises

1. [10] Give an invariant for $\texttt{while } i < n \texttt{ do } i := i + 1 \texttt{ od}$ that proves $i = n$ at the exit from a start with $i \le n$.
2. [15] Prove $\{n \ge 0\}\ f := 1 ; i := 1 ; \texttt{while } i \le n \texttt{ do } f := f i ; i := i + 1 \texttt{ od}\ \{f = n!\}$ with an invariant.
3. [15] For $\mathrm{W}_1$, show that the invariant $2s = i(i+1)$ alone fails check 3, and say which conjunct of the correct invariant repairs it.
4. [M20] Prove $\{n \ge 0\}\ r := 0 ; \texttt{while } (r+1)(r+1) \le n \texttt{ do } r := r + 1 \texttt{ od}\ \{r^2 \le n < (r+1)^2\}$.
5. [20] The loop $z := 0 ; k := y ; \texttt{while } k > 0 \texttt{ do } z := z + x ; k := k - 1 \texttt{ od}$ multiplies. Find an invariant that proves $z = xy$ for $y \ge 0$. Say how it relates to the program T of chapter 2.
6. [M22] Prove $\{m > 0 \wedge n > 0\}\ a := m ; b := n ; \texttt{while } a \ne b \texttt{ do if } a > b \texttt{ then } a := a - b \texttt{ else } b := b - a \texttt{ fi od}\ \{a = \gcd(m, n)\}$.
7. [M22] In the proof of P, the invariant has the conjunct $k \ge 0$. Show which check fails without it.
8. [20] Prove $\{n \ge 0\}\ x := 0 ; y := 0 ; \texttt{while } x < n \texttt{ do } y := y + 2x + 1 ; x := x + 1 \texttt{ od}\ \{y = n^2\}$.
9. [M25] For $a := 0 ; b := 1 ; i := 0 ; \texttt{while } i < n \texttt{ do } t := a + b ; a := b ; b := t ; i := i + 1 \texttt{ od}$, write the table of $(i, a, b)$ for $n = 8$, find the invariant from the table and prove $a = F_n$ for $n \ge 0$, with $F_0 = 0$, $F_1 = 1$.
10. [M25] The invariant of E uses the identity $\gcd(a, b) = \gcd(b, a \bmod b)$. Prove the identity for $b > 0$ in the form "the set of common divisors is the same", and say why the proof does not need the Euclid algorithm itself.

### Lean

The loop rule of the Lean model of MIX is `TAOCP.MIX.Triple.loop`. Its invariant is a family `I k` indexed by the number $k$ of passes that are left, and the rule has two premises: the body takes `I (k+1)` to `I k` at the head, and the exit takes `I 0` to the postcondition. The family is the three checks of this section, with the variant written in. The gcd of the Lean library is `Nat.gcd`, and the identity of the proof of E is `Nat.gcd_rec`, up to the order of its arguments. Chapter 11 proves a sum loop of the same kind in Lean, with an invariant.

### Notes and history

The idea of the invariant is in the report of Goldstine and von Neumann (1947) and in the work of Floyd (1967), who called it an inductive assertion. Section 1.2.1 of TAOCP shows the method of assertions on Algorithm 1.1E, with an assertion at each step. The three techniques of this section are the heuristics of Gries. The fast power loop P is a form of the method of binary powering that TAOCP treats in Section 4.6.3. The program P here is the writer's own, and the program of TAOCP differs in its steps.
