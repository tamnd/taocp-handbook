---
title: Recursive definitions
sources: [Vel19, LLM18]
reads_with: [Vel19:6.3, LLM18:6.3, LLM18:6.4]
requires: [P1.4, P1.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Recursive definitions

### Statement

**Definition P1.6.1 (recursion on the natural numbers).** A function $f$ on $\mathbb N$ is defined by recursion if its value at $0$ is given and its value at $n + 1$ is given by a rule from $n$ and $f(n)$:

$$f(0) = c, \qquad f(n + 1) = g(n, f(n)).$$

The first line is the *base* and the second is the *recursive step*.

Lean: `Nat.rec` is the recursor; a definition by pattern matching on `0` and `n + 1` is compiled to it.

**Example P1.6.2.** The factorial: $0! = 1$ and $(n + 1)! = (n + 1) \cdot n!$. The power: $x^0 = 1$ and $x^{n+1} = x \cdot x^n$. The sum: $\sum_{k=1}^{0} a_k = 0$ and $\sum_{k=1}^{n+1} a_k = \sum_{k=1}^{n} a_k + a_{n+1}$. The values of the factorial are $1, 1, 2, 6, 24, 120, 720$.

Lean: `Nat.factorial` with `Nat.factorial_succ : (n + 1)! = (n + 1) * n !` (Mathlib).

**Theorem P1.6.3 (a recursive definition defines one function).** For every $c$ and $g$ there is exactly one function $f$ on $\mathbb N$ with $f(0) = c$ and $f(n + 1) = g(n, f(n))$ for all $n$.

*Proof.* Uniqueness. Let $f$ and $f'$ both satisfy the rules. Prove $f(n) = f'(n)$ by induction. Base: $f(0) = c = f'(0)$. Step: if $f(k) = f'(k)$, then $f(k + 1) = g(k, f(k)) = g(k, f'(k)) = f'(k + 1)$.

Existence. Call a list $(y_0, \dots, y_m)$ of values *good* if $y_0 = c$ and $y_{i+1} = g(i, y_i)$ for $i < m$. By induction on $m$ there is exactly one good list $(y_0, \dots, y_m)$ for each $m$: the list for $m + 1$ is the list for $m$ with $g(m, y_m)$ added at the end, and the uniqueness is as above. Define $f(n)$ to be the last value $y_n$ of the good list $(y_0, \dots, y_n)$. Then $f(0) = c$, and $f(n + 1) = g(n, f(n))$ since the good list that ends at $y_{n+1}$ extends the good list that ends at $y_n$. $\square$

**Definition P1.6.4 (recursion with several previous values).** The recursive step may use $f(n)$ and $f(n - 1)$, as in the Fibonacci numbers $F_0 = 0$, $F_1 = 1$, $F_{n+2} = F_{n+1} + F_n$, or all of $f(0), \dots, f(n)$. The theorem holds in the same form, with a proof by strong induction. The definition of a function on the integers $n \ge 1$ by $f(1) = c$ and $f(n) = g(f(\lfloor n/2 \rfloor))$ is of this kind: it uses a value at a number smaller than $n$, not at $n - 1$.

**Example P1.6.5.** The number of digits of $n \ge 1$ in base $2$: $T(1) = 1$ and $T(n) = T(\lfloor n/2 \rfloor) + 1$. The values at $1, 2, 3, 4, 7, 8$ are $1, 2, 2, 3, 3, 4$.

**Example P1.6.6 (the sum of the digits).** Let $s(n) = n$ for $0 \le n < 10$ and $s(n) = s(\lfloor n/10 \rfloor) + (n \bmod 10)$ for $n \ge 10$. Then $s(2024) = s(202) + 4 = s(20) + 2 + 4 = s(2) + 0 + 2 + 4 = 8$.

A proof about a recursively defined function follows the shape of the definition. A base case for the base, and a step for the step.

**Example P1.6.7.** Claim: $n! \ge 2^{n-1}$ for $n \ge 1$. Base: $1! = 1 = 2^0$. Step: $(k + 1)! = (k + 1) k! \ge 2 \cdot 2^{k-1} = 2^k$. This is Exercise 4.1-5 in the form of a recursive definition.

**Example P1.6.8 (the number of calls).** Define a recursive procedure `fib(n)`: if $n < 2$ return $n$; otherwise return `fib(n-1) + fib(n-2)`. The number $C(n)$ of calls (counting the first) satisfies $C(0) = C(1) = 1$ and $C(n) = C(n - 1) + C(n - 2) + 1$. Claim: $C(n) = 2F_{n+1} - 1$. Base: $C(0) = 1 = 2F_1 - 1$, $C(1) = 1 = 2F_2 - 1$. Step: $C(k + 2) = 2F_{k+2} - 1 + 2F_{k+1} - 1 + 1 = 2F_{k+3} - 1$. The values for $n = 0, \dots, 9$ are $1, 1, 3, 5, 9, 15, 25, 41, 67, 109$, so the procedure makes $109$ calls to compute $F_9 = 34$. The number of calls grows as fast as the number computed, which is why this procedure is slow.

### Proof

A recursive definition can fail in three ways.

*No base case.* The rule $f(n) = f(n - 1) + 1$ with no value given at $0$ does not define a function by this theorem: the functions $f(n) = n + c$, for every $c$, all satisfy the rule, so the function is not unique.

*A step that does not reach the base.* The rule $f(n) = f(n + 1)$ refers to a larger number, and it defines nothing. The rule $f(n) = f(n / 2)$ for even $n$ and $f(n) = f(3n + 1)$ for odd $n$, with $f(1) = 1$, is an example with a hidden difficulty: whether it defines a function on all positive integers is the open problem of Collatz. For $n = 27$ the chain reaches $1$ after $111$ steps, and for $n = 6$ after $8$ steps. A definition must be accompanied by a proof that the chain reaches the base case, and for this rule there is none.

*Two rules for one input.* The rules $f(n) = 2f(n - 1)$ and $f(n) = f(n - 1) + 1$ with $f(0) = 1$ agree at $n = 1$, where both give $2$, and differ at $n = 2$, where they give $4$ and $3$. A definition that offers both rules for each $n \ge 1$ does not define a function. A recursive definition must give one rule for each $n$.

The theorem above is the proof that the usual definitions (factorial, power, Fibonacci) are all right. A definition is correct if each $n$ falls under one case, the value is computed from smaller arguments, and the chain of arguments reaches the base in finitely many steps. For a rule that uses $\lfloor n/2 \rfloor$ the last point is true by the well-ordering principle: a decreasing sequence of natural numbers is finite.

### Examples

**Example P1.6.9 (the Ackermann function).** Define $A(0, n) = n + 1$, $A(m + 1, 0) = A(m, 1)$ and $A(m + 1, n + 1) = A(m, A(m + 1, n))$. The recursion is not of the form of the theorem, since the third rule calls $A(m, \cdot)$ at the second argument $A(m + 1, n)$, which can be much larger than $n + 1$. It defines a function on pairs because the pair $(m, n)$ decreases in the *lexicographic order*: either $m$ decreases, or $m$ stays and $n$ decreases. This order is a well order on pairs of natural numbers (Chapter 7), so each chain reaches a base. The values are $A(1, n) = n + 2$, $A(2, 3) = 9$ and $A(3, 3) = 61$. The function $n \mapsto A(n, n)$ grows faster than every primitive recursive function.

**Example P1.6.10 (the greatest common divisor).** The recursion $\gcd(m, 0) = m$ and $\gcd(m, n) = \gcd(n, m \bmod n)$ for $n > 0$ is a recursive definition that is not on $n - 1$ but on a smaller remainder. Section 5.3 shows that the chain ends and that the value is the greatest common divisor.

**Example P1.6.11 (the number of base cases).** The Fibonacci recurrence has two base cases. The rule $a_n = a_{n-1} + a_{n-2} + a_{n-3}$ needs three. A definition with fewer base cases than the rule refers back to gives a function that is not defined at some values.

### Exercises

1. [10] Compute $n!$ for $n = 0, \dots, 8$ and $2^n$ by the recursive definition of the power for $n = 0, \dots, 8$.
2. [12] Define by recursion the sum $S(n) = 1 + 2 + \cdots + n$ and prove $S(n) = n(n + 1)/2$.
3. [14] Define by recursion the function $d(n)$ that gives the number of digits of $n \ge 1$ in base $10$, and compute $d(2024)$ and $d(10^6)$.
4. [14] Let $s(n)$ be the sum of the digits in base $10$, defined by recursion. Prove that $s(n) \equiv n \pmod 9$ and compute $s(2^{20})$.
5. [15] Let $a_0 = 1$ and $a_{n+1} = 2a_n + 1$. Find $a_n$ and prove the formula.
6. [M18] The procedure `fib(n)` of the text makes $C(n)$ calls. Prove that $C(n) = 2F_{n+1} - 1$, and find the number of calls for $n = 20$.
7. [M20] Show that the two rules $f(0) = 1$, $f(n) = 2f(n - 1)$ for $n \ge 1$ and $f(0) = 1$, $f(n) = f(n - 1) + 1$ define different functions, and find the least $n$ where they differ.
8. [M22] Prove the uniqueness part of the theorem for the Fibonacci recursion: two functions with $F(0) = 0$, $F(1) = 1$ and the rule for $n \ge 2$ are equal.
9. [M25] Prove that $\gcd(m, n)$ as defined by the recursion of the text has the property that each step reduces the second argument, so the recursion ends for $n \ge 0$. Compute $\gcd(2024, 1024)$ by the recursion.
10. [M25] Compute the Ackermann function for $A(1, n)$, $A(2, n)$ in general: prove that $A(1, n) = n + 2$ and $A(2, n) = 2n + 3$.

### Lean

A recursive definition in Lean is written by pattern matching, as `def f : ℕ → ℕ | 0 => c | n + 1 => g n (f n)`. Lean accepts it only if the recursion ends, and it checks this with a structural or a well-founded argument. A definition of the Ackermann function is accepted because the pair decreases in the lexicographic order. The definition `def collatz : ℕ → ℕ` with the rule of the text is not accepted without a proof that it ends, since no such proof is known.

### Notes and history

The recursion theorem for the natural numbers is due to Dedekind (1888), who proved it from the axioms and saw its role. The function of Ackermann is from 1928 (in the form with three arguments), and the two-argument form is due to Peter. The problem of Collatz is from 1937 and is open. TAOCP defines the factorial and the Fibonacci numbers by recursive rules in Sections 1.2.5 and 1.2.8.
