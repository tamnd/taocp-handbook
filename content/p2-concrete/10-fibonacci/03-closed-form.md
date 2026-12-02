---
title: The golden ratio and Zeckendorf's theorem
sources: [GKP94, Knu97]
reads_with: [GKP94:6.6]
requires: [P1, P2.2, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The golden ratio and Zeckendorf's theorem

### Statement

The recurrence $F_{n+2} = F_{n+1} + F_n$ is linear, so its solutions are built from geometric sequences $x^n$, and $x^n$ is a solution exactly when $x^2 = x + 1$. That equation has two real roots, and every Fibonacci number is a combination of their powers, which gives a closed form and the rule that $F_n$ is a rounded power. The section ends with Zeckendorf's numeral system, in which each positive integer is a sum of Fibonacci numbers in exactly one way.

**Definition P2.10.31 (the golden ratio and its conjugate, TAOCP eqs. 1.2.8(3) and 1.2.8(13)).** Let
$$\phi = \frac{1 + \sqrt5}{2}, \qquad \hat\phi = \frac{1 - \sqrt5}{2}.$$
They are the two roots of $x^2 = x + 1$, and $\phi + \hat\phi = 1$, $\phi\hat\phi = -1$ and $\phi - \hat\phi = \sqrt5$.

Lean: Mathlib `Real.goldenRatio` and `Real.goldenConj`, with `Real.goldenRatio_sq : φ ^ 2 = φ + 1`, `Real.goldenRatio_mul_goldenConj` and `Real.goldenRatio_sub_goldenConj` (proved in Mathlib).

**Example P2.10.32.** $\phi = 1.6180339887\ldots$ and $\hat\phi = -0.6180339887\ldots = -\frac1\phi$. Also $\phi^2 = \phi + 1 = 2.6180339887\ldots$ and $\phi^3 = 2\phi + 1 = 4.2360679775\ldots$. Check: $\phi^2 - \phi - 1 = \frac{(1 + \sqrt5)^2}{4} - \frac{1 + \sqrt5}{2} - 1 = \frac{6 + 2\sqrt5 - 2 - 2\sqrt5 - 4}{4} = 0$.

Because $x^2 = x + 1$, every power of a root reduces to $ax + b$, and the coefficients are Fibonacci numbers.

**Lemma P2.10.33 (powers of $\phi$).** For every $n \ge 1$, $\phi^n = F_n\phi + F_{n-1}$ and $\hat\phi^n = F_n\hat\phi + F_{n-1}$.

Lean: Mathlib `Real.fib_succ_sub_goldenRatio_mul_fib`, which says $F_{n+1} - \phi F_n = \hat\phi^n$ and is an equivalent form (proved in Mathlib).

*Proof.* Multiplying $F_n\phi + F_{n-1}$ by $\phi$ and replacing $\phi^2$ by $\phi + 1$ is one step of the recurrence. For $n = 1$ the claim is $\phi = 1 \cdot \phi + 0$. If $\phi^n = F_n\phi + F_{n-1}$, then $\phi^{n+1} = F_n\phi^2 + F_{n-1}\phi = F_n(\phi + 1) + F_{n-1}\phi = (F_n + F_{n-1})\phi + F_n = F_{n+1}\phi + F_n$. The same steps hold for $\hat\phi$, a root of the same equation. $\square$

**Example P2.10.34.** $\phi^5 = 5\phi + 3 = 11.0902\ldots$, and $\phi^6 = 8\phi + 5 = 17.9443\ldots$.

Subtracting the two halves of the lemma isolates $F_n$.

**Theorem P2.10.35 (Binet's formula, TAOCP eq. 1.2.8(14)).** For every $n \ge 0$,
$$F_n = \frac{\phi^n - \hat\phi^n}{\sqrt5}.$$

Lean: Mathlib `Real.coe_fib_eq` (proved in Mathlib).

*Proof.* For $n \ge 1$ subtract the two equations of the lemma: $\phi^n - \hat\phi^n = F_n(\phi - \hat\phi) = F_n\sqrt5$. For $n = 0$ both sides are $0$. $\square$

A second proof does not need the lemma. Both sides satisfy $x_{n+2} = x_{n+1} + x_n$ since $\phi^n$ and $\hat\phi^n$ do, and both give $0$ at $n = 0$ and $1$ at $n = 1$, since $\frac{\phi - \hat\phi}{\sqrt5} = 1$. A sequence is determined by its first two values and the recurrence, so the two sides agree.

**Example P2.10.36.** $F_{10} = \frac{\phi^{10} - \hat\phi^{10}}{\sqrt5}$. With $\phi^{10} = 122.9918\ldots$ and $\hat\phi^{10} = 0.0081\ldots$ the difference is $122.9837\ldots$, and division by $\sqrt5 = 2.2360\ldots$ gives $55.0000\ldots$.

The term in $\hat\phi$ is tiny, since $|\hat\phi| < 1$, so $F_n$ is a power of $\phi$ rounded.

**Theorem P2.10.37 (the nearest integer, TAOCP eq. 1.2.8(15)).** For every $n \ge 0$, $F_n$ is the integer nearest to $\phi^n/\sqrt5$. More exactly, $\phi^n/\sqrt5 - F_n = \hat\phi^n/\sqrt5$, which has absolute value less than $\frac12$, and it tends to $0$ with alternating sign.

Lean: not stated; Binet's formula is in Mathlib.

*Proof.* Binet's formula gives $\frac{\phi^n}{\sqrt5} - F_n = \frac{\hat\phi^n}{\sqrt5}$. Since $|\hat\phi| < 1$, $|\hat\phi^n| \le 1$ for $n \ge 0$, and $\frac{1}{\sqrt5} = 0.447\ldots < \frac12$. So the difference is less than $\frac12$ in absolute value, and the integer nearest to $\phi^n/\sqrt5$ is $F_n$. $\square$

**Example P2.10.38.** The table lists $\phi^n/\sqrt5$ and the error $\hat\phi^n/\sqrt5$, which is below $0.07$ and alternates in sign:
$$\begin{array}{c|ccccccc} n & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline F_n & 3 & 5 & 8 & 13 & 21 & 34 & 55 \\ \phi^n/\sqrt5 & 3.0652 & 4.9597 & 8.0249 & 12.9846 & 21.0095 & 33.9941 & 55.0036 \\ \hat\phi^n/\sqrt5 & 0.0652 & -0.0403 & 0.0249 & -0.0154 & 0.0095 & -0.0059 & 0.0036 \end{array}$$

The same error term governs the ratios of consecutive numbers.

**Theorem P2.10.39 (the ratios).** For every $n \ge 1$, $F_{n+1} - \phi F_n = \hat\phi^n$. So $F_{n+1}/F_n \to \phi$, and the quotients are alternately above and below $\phi$.

Lean: Mathlib `Real.fib_succ_sub_goldenRatio_mul_fib` (proved in Mathlib).

*Proof.* The expression $F_{n+1} - \phi F_n$ is multiplied by $\hat\phi$ at each step. For $n = 1$: $F_2 - \phi F_1 = 1 - \phi = \hat\phi$. Assume $F_{n+1} - \phi F_n = \hat\phi^n$. Then $F_{n+2} - \phi F_{n+1} = (1 - \phi)F_{n+1} + F_n = \hat\phi F_{n+1} + F_n$. Since $\phi\hat\phi = -1$, $F_n = -\phi\hat\phi F_n$, so this is $\hat\phi(F_{n+1} - \phi F_n) = \hat\phi^{n+1}$. Dividing by $F_n$ gives $\frac{F_{n+1}}{F_n} - \phi = \frac{\hat\phi^n}{F_n}$. This tends to $0$ and has the sign $(-1)^n$. $\square$

**Example P2.10.40.** The quotients $\frac21, \frac32, \frac53, \frac85, \frac{13}{8}, \frac{21}{13}$ are $2, 1.5, 1.6667, 1.6, 1.625, 1.6154$. They alternate around $\phi = 1.6180$; after $n = 9$ the error is $F_{10}/F_9 - \phi = \frac{55}{34} - \phi = -0.00039$.

**Example P2.10.41 (the number of digits).** $F_n$ has $\lfloor\log_{10}F_n\rfloor + 1$ decimal digits, and $\log_{10}F_n = n\log_{10}\phi - \log_{10}\sqrt5 + \epsilon$ with a tiny $\epsilon$. With $\log_{10}\phi = 0.20898764\ldots$ and $\log_{10}\sqrt5 = 0.34948500\ldots$: for $n = 100$ the value is $20.549$, so $F_{100}$ has $21$ digits, and $F_{100} = 354224848179261915075$. For $n = 1000$ the value is $208.638\ldots$, so $F_{1000}$ has $209$ digits, and the leading digits come from $10^{0.638} = 4.35$. The first digits of $F_{1000}$ are $4346655768$.

The same two roots give a companion sequence with other start values.

**Definition P2.10.42 (the Lucas numbers).** The Lucas numbers are given by $L_0 = 2$, $L_1 = 1$ and $L_{n+2} = L_{n+1} + L_n$.

Lean: not stated.

**Example P2.10.43.** $L_0, \dots, L_{11}$ are $2, 1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199$.

**Theorem P2.10.44 (Lucas numbers and Fibonacci numbers).** For every $n \ge 0$, $L_n = \phi^n + \hat\phi^n = F_{n-1} + F_{n+1}$ (for $n \ge 1$), $F_{2n} = F_nL_n$ and $L_n^2 - 5F_n^2 = 4(-1)^n$.

Lean: not stated.

*Proof.* Binet's formula and $\phi\hat\phi = -1$ settle these. The sequence $\phi^n + \hat\phi^n$ has the values $2$ and $1$ at $n = 0$ and $n = 1$ and follows the Fibonacci rule, so it is $L_n$. For $n \ge 1$ the sum $F_{n-1} + F_{n+1}$ also follows the rule, and it is $F_0 + F_2 = 1$ at $n = 1$ and $F_1 + F_3 = 3$ at $n = 2$, which are $L_1$ and $L_2$. By Binet, $F_{2n} = \frac{\phi^{2n} - \hat\phi^{2n}}{\sqrt5} = \frac{(\phi^n - \hat\phi^n)(\phi^n + \hat\phi^n)}{\sqrt5} = F_nL_n$. Finally $L_n^2 - 5F_n^2 = (\phi^n + \hat\phi^n)^2 - (\phi^n - \hat\phi^n)^2 = 4(\phi\hat\phi)^n = 4(-1)^n$. $\square$

**Example P2.10.45.** $F_{12} = F_6L_6 = 8 \cdot 18 = 144$. And $L_5^2 - 5F_5^2 = 121 - 125 = -4$.

The Fibonacci numbers can also be the places of a numeral system: as each integer is a sum of distinct powers of $2$ in one way, it is a sum of non-consecutive Fibonacci numbers in one way.

**Theorem P2.10.46 (Zeckendorf's representation).** Every integer $n \ge 1$ is a sum of Fibonacci numbers $F_{k_1} + F_{k_2} + \cdots + F_{k_r}$ with $k_1 \ge k_2 + 2$, $k_2 \ge k_3 + 2$, $\dots$, $k_r \ge 2$, and this representation is unique.

Lean: Mathlib `Nat.zeckendorf`, `Nat.zeckendorf_sum_fib` and `Nat.zeckendorfEquiv` (proved in Mathlib).

*Proof.* As for binary numerals, where $\sum_{k<j}2^k < 2^j$, a bound on sparse sums reduces existence and uniqueness to the largest term. The sum of a representation with the indices $k_1 \ge k_2 + 2 \ge \cdots$ is less than $F_{k_1+1}$. Prove this first by induction on $r$. For $r = 1$ the sum is $F_{k_1} < F_{k_1+1}$ if $k_1 \ge 2$. For $r > 1$ the sum of the last $r - 1$ terms is less than $F_{k_2+1} \le F_{k_1-1}$, so the whole sum is less than $F_{k_1} + F_{k_1-1} = F_{k_1+1}$.

Existence is by strong induction on $n$. Let $F_k$ be the largest Fibonacci number with $k \ge 2$ and $F_k \le n$. Then $n < F_{k+1}$, so $n - F_k < F_{k+1} - F_k = F_{k-1}$. If $n - F_k = 0$ the representation is $F_k$. Otherwise it has, by induction, a representation whose largest index $j$ has $F_j \le n - F_k < F_{k-1}$, so $j \le k - 2$. Adding $F_k$ gives a representation of $n$.

Uniqueness follows from the bound. A representation of $n$ with the largest index $k_1$ has $F_{k_1} \le n < F_{k_1+1}$, so $k_1$ is the index of the largest Fibonacci number that does not exceed $n$. This index is determined by $n$. Remove it: the remaining terms represent $n - F_{k_1} < n$ with the same rule, and by induction this representation is unique. $\square$

The existence proof is an algorithm.

**Method (the greedy method).** To find the representation of $n \ge 1$, repeat: find the largest $F_k \le n$ with $k \ge 2$, record $k$, replace $n$ by $n - F_k$, and stop when $n = 0$. The proof of the theorem shows that the recorded indices differ by at least $2$, and the loop stops since $n$ falls.

For $n = 100$ the Fibonacci numbers up to $100$ are $1, 2, 3, 5, 8, 13, 21, 34, 55, 89$. The largest one at most $100$ is $89 = F_{11}$, and $100 - 89 = 11$. The largest one at most $11$ is $8 = F_6$, and $11 - 8 = 3$. Then $3 = F_4$. So $100 = F_{11} + F_6 + F_4 = 89 + 8 + 3$. The indices $11, 6, 4$ differ by at least $2$.

**Example P2.10.47.** Written as strings of digits at the places $F_k, F_{k-1}, \dots, F_2$, the numbers $1, \dots, 12$ are
$$\begin{array}{c|cccccccccccc} n & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 \\ \hline \text{digits} & 1 & 10 & 100 & 101 & 1000 & 1001 & 1010 & 10000 & 10001 & 10010 & 10100 & 10101 \end{array}$$
No string has two adjacent $1$s. Also $50 = 34 + 13 + 3$, $17 = 13 + 3 + 1$ and $1000 = 987 + 13$.

**Remark P2.10.48 (the generating function).** The series $\sum_nF_nz^n$ equals $\frac{z}{1 - z - z^2}$, and partial fractions turn this into Binet's formula. TAOCP gives this as eqs. 1.2.8(10) to 1.2.8(12), and it gives the square of the series as eqs. 1.2.8(16) and 1.2.8(17). P3 proves them, with the rules for formal power series. The sum $\sum_kF_k/2^k = 2$ of Exercise 9 is the value of the series at $z = \frac12$.

### Proof

Binet's formula is the lemma with the two equations subtracted, and the error estimate needs only $|\hat\phi| < 1$. In Zeckendorf's system each place is worth the sum of the two places below, and the bound on a sparse sum plays the part of $\sum_{k<j}2^k < 2^j$ in binary.

### Examples

**Example P2.10.49.** Compute $F_{20}$ by Binet's formula. $\phi^{20} = 15126.99993\ldots$ gives $\phi^{20}/\sqrt5 = 6765.00003\ldots$. The nearest integer is $6765 = F_{20}$.

**Example P2.10.50.** The number of binary strings of length $n$ with no two adjacent $1$s is $F_{n+2}$. For $n = 3$ they are $000$, $001$, $010$, $100$ and $101$, which is $5 = F_5$. The Zeckendorf strings of the integers $0, \dots, F_{n+2} - 1$ are exactly these.

### Exercises

Exercises 1, 5 and 7 compute: $F_{10}$ from a power of $\phi$, greedy Zeckendorf representations, and the size of $F_{2000}$ as in Example P2.10.41. Exercises 2, 3 and 4 prove identities for $\hat\phi$ and the Lucas numbers from Binet's formula, and exercise 6 turns the ratio theorem into a bound. Exercises 8 and 9 lead further.

1. [10] Find $F_{10}$ from $\phi^{10}/\sqrt5$ to four decimal places and round it.
2. [M15] Prove that $\hat\phi^n = F_n\hat\phi + F_{n-1}$ for $n \ge 1$.
3. [M20] Prove that $L_n = F_{n-1} + F_{n+1}$ and $L_n^2 - 5F_n^2 = 4(-1)^n$ by Binet's formula, and compute $L_{12}$.
4. [M20] Prove that $F_{2n} = F_nL_n$ and $F_{2n+1} = F_{n+1}L_n - (-1)^n$.
5. [15] Find the Zeckendorf representations of $50$, $64$ and $200$.
6. [M20] Prove that the quotients $F_{n+1}/F_n$ tend to $\phi$ and that $\left|\frac{F_{n+1}}{F_n} - \phi\right| < \frac{1}{F_nF_{n+1}}$.
7. [M25] Find the number of digits and the leading digit of $F_{2000}$.
8. [M20] Prove that the number of binary strings of length $n$ with no two adjacent $1$s is $F_{n+2}$, and that the number of integers $m$ with $0 \le m < F_{n+2}$ is the same.
9. [M20] Prove that $\sum_{k \ge 1}F_k/2^k = 2$.

### Lean

Mathlib has the golden ratio and its conjugate with the equation $\phi^2 = \phi + 1$, Binet's formula, and the rule $F_{n+1} - \phi F_n = \hat\phi^n$. The Zeckendorf representation is there as a function from the naturals to lists of indices, with the proof that the list adds up to $n$ and a bijection with the admissible lists. The Lucas numbers and the nearest-integer rule are not stated.

### Notes and history

Abraham de Moivre found Binet's formula in the 1720s, Euler gave it in 1765, and Jacques Binet published it in 1843. The golden ratio is as old as Greek geometry; the numbers $L_n$ carry the name of Lucas, who studied them in 1878. Edouard Zeckendorf proved the representation theorem in 1939 and published it in 1972, and earlier Lekkerkerker had it in 1952.

TAOCP defines $\phi$ in eq. 1.2.8(3), $\hat\phi$ in eq. 1.2.8(13), Binet's formula in eq. 1.2.8(14) and the nearest-integer rule in eq. 1.2.8(15). Zeckendorf's theorem is an exercise there, and the numeral system comes back in Section 6.2.1 of Volume 3 as the basis of Fibonacci search. The table maps the equations of Section 1.2.8 to this chapter.

| TAOCP 1.2.8 | Result of P2 |
|---|---|
| eqs. (1), (2) | Definition (the Fibonacci numbers), Example (the first values), Section 10.1 |
| eq. (3) | Definition (the golden ratio and its conjugate) |
| eq. (4) | Theorem (Cassini's identity), Section 10.1 |
| eq. (5) | Theorem (the matrix form), Section 10.1 |
| eq. (6) | Theorem (the addition law), Section 10.1 |
| eqs. (7) to (9) | Theorem (the gcd law) and its proof, Section 10.2 |
| eqs. (10) to (12) | Remark (the generating function), proved in P3 |
| eq. (13) | Definition (the golden ratio and its conjugate) |
| eq. (14) | Theorem (Binet's formula) |
| eq. (15) | Theorem (the nearest integer) |
| eqs. (16), (17) | Remark (the generating function), proved in P3 |
