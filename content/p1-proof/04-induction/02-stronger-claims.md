---
title: Stronger claims and recurrences
sources: [Vel19, LLM18]
reads_with: [Vel19:6.1, Vel19:6.3, LLM18:6.1, LLM18:6.3]
requires: [P1.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Stronger claims and recurrences

### Statement

The step of an induction must prove $P(k + 1)$ from $P(k)$ alone. Sometimes $P(k)$ says too little for this, and the claim cannot be proved as it stands. The remedy looks wrong at first: prove more. A stronger claim $Q(n)$ with $Q(n) \to P(n)$ has a stronger hypothesis in the step, and the step may then go through.

**Definition P1.4.12 (a stronger claim).** A statement $Q(n)$ is *stronger* than $P(n)$ if $Q(n) \to P(n)$ for every $n$. A proof of $Q(n)$ for all $n$ proves $P(n)$ for all $n$.

The first example is a bound that cannot be proved by induction on itself, because the hypothesis "the sum is below $1$" does not say how far below.

**Example (the sum of $1/(k(k+1))$).** Claim $P(n)$: $\sum_{k=1}^n \frac{1}{k(k+1)} < 1$. A step from $P(k)$ to $P(k + 1)$ would need $\sum_{j=1}^{k+1} < 1$ from $\sum_{j=1}^{k} < 1$, and the last term $1/((k+1)(k+2))$ may take the sum over $1$ for all that the hypothesis says. The stronger claim $Q(n)$ says exactly how far below: the sum equals $1 - 1/(n + 1)$. Base: $1/2 = 1 - 1/2$. Step: the sum up to $k + 1$ is $1 - 1/(k + 1) + 1/((k + 1)(k + 2)) = 1 - (k + 2 - 1)/((k + 1)(k + 2)) = 1 - 1/(k + 2)$. Then $Q(n)$ gives $P(n)$, since $1 - 1/(n + 1) < 1$.

**Example P1.4.13 (the sum of $1/k^2$).** Claim $P(n)$: $\sum_{k=1}^n 1/k^2 < 2$. The stronger claim $Q(n)$: the sum is at most $2 - 1/n$. Base: $1 \le 2 - 1 = 1$. Step: $\sum_{j=1}^{k+1} \le 2 - 1/k + 1/(k + 1)^2 \le 2 - 1/k + 1/(k(k + 1)) = 2 - 1/(k + 1)$, since $1/(k(k+1)) = 1/k - 1/(k + 1)$. For $n = 10$ the sum is about $1.5498$, below $2 - 1/10 = 1.9$.

The two examples show a rule of thumb. The hypothesis must carry exactly the information that the step needs, and often that is a statement of *how much* below the bound the sum is. The right $Q$ is found by examining what the step lacks, or by computing the first values and guessing the formula.

**Definition P1.4.14 (the Fibonacci numbers).** The Fibonacci numbers are $F_0 = 0$, $F_1 = 1$ and $F_{n+2} = F_{n+1} + F_n$ for $n \ge 0$. The first values are $0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144$.

Lean: `Nat.fib` with `Nat.fib_add_two : fib (n + 2) = fib n + fib (n + 1)` (Mathlib).

**Definition P1.4.15 (induction with two base cases).** If a statement $P(n + 2)$ is derived from $P(n)$ and $P(n + 1)$, the proof needs the base cases $P(0)$ and $P(1)$, and the step: let $k \ge 0$, assume $P(k)$ and $P(k + 1)$, and prove $P(k + 2)$. This is the principle of induction applied to the statement $Q(n) = P(n) \wedge P(n + 1)$.

**Example P1.4.16 (a bound for $F_n$).** Claim: $F_n < 2^n$ for $n \ge 0$. Base cases: $F_0 = 0 < 1$ and $F_1 = 1 < 2$. Step: $F_{k+2} = F_{k+1} + F_k < 2^{k+1} + 2^k < 2^{k+1} + 2^{k+1} = 2^{k+2}$. For $n = 30$: $F_{30} = 832040$, much smaller than $2^{30}$, so the bound is true but weak. The theorem that follows gives the right rate of growth.

**Theorem P1.4.17 (bounds for $F_n$).** Let $\varphi = (1 + \sqrt 5)/2$, so that $\varphi^2 = \varphi + 1$. Then $\varphi^{n-2} \le F_n \le \varphi^{n-1}$ for $n \ge 1$.

Lean: the proof is a statement about `Nat.fib` and real powers; the key step is the identity $\varphi^2 = \varphi + 1$, which `nlinarith` or `ring_nf` reaches after `Real.sq_sqrt`.

*Proof.* The idea is that $\varphi$ is the number for which the Fibonacci recurrence holds exactly for powers, $\varphi^{k+2} = \varphi^{k+1} + \varphi^k$, so the powers of $\varphi$ obey the same step as $F_n$ and the induction carries the bounds along. Base cases $n = 1$ and $n = 2$: $\varphi^{-1} \le 1 \le \varphi^0$, and $\varphi^0 = 1 \le F_2 = 1 \le \varphi^1$, true since $\varphi \approx 1.618$. Step: let $k \ge 1$ and assume both bounds for $k$ and for $k + 1$. Then $F_{k+2} = F_{k+1} + F_k \le \varphi^k + \varphi^{k-1} = \varphi^{k-1}(\varphi + 1) = \varphi^{k-1} \varphi^2 = \varphi^{k+1}$. The lower bound is the same with the inequalities reversed: $F_{k+2} \ge \varphi^{k-1} + \varphi^{k-2} = \varphi^{k-2}(\varphi + 1) = \varphi^k$. $\square$

A proof that assumes only $P(k + 1)$ in the step has no information about $F_k$ and fails, so a two-step recurrence needs the double hypothesis.

**Example P1.4.18 (a sum of Fibonacci numbers).** Claim: $F_1 + F_2 + \cdots + F_n = F_{n+2} - 1$ for $n \ge 1$. Base: $1 = F_3 - 1 = 2 - 1$. Step: the sum up to $k + 1$ is $F_{k+2} - 1 + F_{k+1} = F_{k+3} - 1$. For $n = 10$ the sum is $143 = F_{12} - 1$.

**Example P1.4.19 (a sum of squares).** Claim: $F_1^2 + \cdots + F_n^2 = F_n F_{n+1}$ for $n \ge 1$. Base: $1 = F_1 F_2$. Step: $F_k F_{k+1} + F_{k+1}^2 = F_{k+1}(F_k + F_{k+1}) = F_{k+1} F_{k+2}$.

**Theorem P1.4.20 (a formula for a recurrence).** Let $a_0 = 0$, $a_1 = 1$, and $a_{n+2} = 3a_{n+1} - 2a_n$. Then $a_n = 2^n - 1$ for $n \ge 0$.

*Proof.* The recurrence needs two base cases and a step that uses both hypotheses. Base: $a_0 = 0 = 2^0 - 1$ and $a_1 = 1 = 2^1 - 1$. Step: assume $a_k = 2^k - 1$ and $a_{k+1} = 2^{k+1} - 1$. Then $a_{k+2} = 3(2^{k+1} - 1) - 2(2^k - 1) = 6 \cdot 2^k - 3 - 2 \cdot 2^k + 2 = 4 \cdot 2^k - 1 = 2^{k+2} - 1$. $\square$

### Proof

Strengthening a claim follows a short routine. First, write the step as a table: what is known (the hypothesis) and what is to be shown. Second, find what is missing: an inequality with a gap that is lost in the step, or a value of an expression that is not determined. Third, add this to the claim, and prove the new claim from the start with its own base case. The new base case may be harder, and the new step is easier.

The stronger claim often holds for a whole family of quantities, such as the three values $F_{3n}$, $F_{3n+1}$ and $F_{3n+2}$ in the last example below, and gives the step the information that it needs.

### Examples

**Example P1.4.21 (a closed form found by computation).** Let $b_0 = 1$, $b_1 = 3$, $b_{n+2} = b_{n+1} + 2b_n$. The values are $1, 3, 5, 11, 21, 43, 85, 171$. They are close to $2^{n+2}/3$: the guess is $b_n = (2^{n+2} - (-1)^n)/3$. Base: $b_0 = (4 - 1)/3 = 1$ and $b_1 = (8 + 1)/3 = 3$. Step: $b_{k+2} = (2^{k+3} - (-1)^{k+1} + 2 \cdot 2^{k+2} - 2(-1)^k)/3 = (2^{k+3} + 2^{k+3} + (-1)^k - 2(-1)^k)/3 = (2^{k+4} - (-1)^k)/3$, and $(-1)^{k+2} = (-1)^k$, so this is the guess for $k + 2$. The formula also matches each of the first twenty values of the recurrence.

**Example P1.4.22 (the identity of Cassini).** Claim: $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$ for $n \ge 1$. Base: $F_2 F_0 - F_1^2 = -1$. Step: $F_{k+2} F_k - F_{k+1}^2 = (F_{k+1} + F_k) F_k - F_{k+1}(F_k + F_{k-1}) = F_k^2 - F_{k+1} F_{k-1} = -(-1)^k = (-1)^{k+1}$. For $n = 5$: $F_6 F_4 - F_5^2 = 8 \cdot 3 - 25 = -1$.

**Example P1.4.23 (every third Fibonacci number is even).** Claim: $F_{3n}$ is even for $n \ge 0$. The recurrence relates $F_{3n+3}$ to $F_{3n+2}$ and $F_{3n+1}$, not to $F_{3n}$, so the hypothesis "$F_{3n}$ is even" alone does not give the step. The stronger claim $Q(n)$: $F_{3n}$ is even, and $F_{3n+1}$ and $F_{3n+2}$ are odd. Base: $0, 1, 1$. Step: $F_{3n+3} = F_{3n+2} + F_{3n+1}$ is odd plus odd, so even; $F_{3n+4} = F_{3n+3} + F_{3n+2}$ is even plus odd, so odd; $F_{3n+5} = F_{3n+4} + F_{3n+3}$ is odd plus even, so odd. The values $F_0, F_3, \dots, F_{12}$ are $0, 2, 8, 34, 144$.

### Exercises

Exercises 1 to 4 are computations and plain inductions to start with. Exercises 5, 6 and 8 need the double hypothesis of Definition P1.4.15, Exercise 9 is the best test of the idea of the section, since it asks why the weaker claim cannot carry the step, and Exercises 7 and 10 turn identities into facts about divisibility.

1. [10] Compute $F_{13}$ and $F_{14}$, and check $F_{13} F_{15} - F_{14}^2$ against Cassini's identity.
2. [12] Prove that $\sum_{k=1}^n 1/(k(k+1)) = 1 - 1/(n+1)$ for $n \ge 1$, and find the value for $n = 99$.
3. [14] Prove that $\sum_{k=1}^n k^2 = n(n + 1)(2n + 1)/6$ for $n \ge 1$.
4. [14] Prove that $F_1 + F_3 + \cdots + F_{2n-1} = F_{2n}$ for $n \ge 1$.
5. [15] Prove the bound $F_n \le (5/3)^{n-1}$ for $n \ge 1$. It is weaker than the bound $\varphi^{n-1}$ of the theorem, since $\varphi < 5/3$, but much better than $2^n$, and its proof needs no irrational number.
6. [M18] Let $a_0 = 2$, $a_1 = 3$ and $a_{n+2} = 3a_{n+1} - 2a_n$. Find $a_n$ by computing four values and guessing, then prove it.
7. [M20] Prove Cassini's identity $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$ for $n \ge 1$, and use it to show that consecutive Fibonacci numbers have no common divisor larger than $1$.
8. [M20] Prove that $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$ for $m \ge 1$ and $n \ge 0$, by induction on $n$.
9. [M22] Prove that $\sum_{k=1}^n 1/k^2 \le 2 - 1/n$ for $n \ge 1$, and explain why the claim "the sum is less than $2$" cannot be proved by induction as it stands.
10. [M25] Prove that $F_{3n}$ is even for $n \ge 0$ with a stronger claim. Prove that $F_{n+4} = 3F_{n+1} + 2F_n$, and use it to show that $3 \mid F_{4n}$ for $n \ge 0$.

### Lean

Mathlib defines the Fibonacci function and the recurrence for it, and proves that its values are positive. A statement about Fibonacci numbers by induction with two base cases can use the two-step induction principle, which supplies both base cases and the double hypothesis.

### Notes and history

The sequence is from the *Liber abaci* of Leonardo of Pisa (1202), in a problem on rabbits, and the name Fibonacci was given in the nineteenth century. Cassini's identity is from 1680. TAOCP treats the Fibonacci numbers in Section 1.2.8, and the proofs by induction of that section have the form of this one. The bound of the theorem is a step toward the closed form of Section 1.2.8.
