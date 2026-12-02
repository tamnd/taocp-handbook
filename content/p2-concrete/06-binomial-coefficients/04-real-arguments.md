---
title: Binomial coefficients with real arguments
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1, GKP94:5.2]
requires: [P1, P2.1, P2.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Binomial coefficients with real arguments

### Statement

Defining $\binom{r}{k}$ for every real $r$ pays off in three ways. An identity proved by counting for natural $r$ often holds for all real $r$, by the polynomial argument. The values at negative and half-integer $r$ have simple closed forms. And the numbers $\binom{r}{k}$ are the coefficients of the power series of $(1 + x)^r$, which is eq. 1.2.6(15). Convergence for a general real $r$ is proved in P5; the case of a negative integer $r$ needs only the identities of Section 6.3 and is proved here.

**Theorem P2.6.51 (polynomial argument).** Let $p$ and $q$ be polynomials with real coefficients. If $p(n) = q(n)$ for infinitely many integers $n$, then $p = q$, and so $p(r) = q(r)$ for every real $r$.

Lean: `Polynomial.eq_of_infinite_eval_eq` in Mathlib, and `Polynomial.funext` for an infinite ring of coefficients.

*Proof.* The idea is that the difference $p - q$ has too many roots to be nonzero. It has infinitely many, and a nonzero polynomial of degree $d$ has at most $d$ roots, since each root $a$ splits off a factor $x - a$ and lowers the degree by one. So $p - q$ is the zero polynomial. $\square$

The argument applies to an identity in $r$ when, for fixed integer indices, both sides are polynomials in $r$. That holds for $\binom{r}{k}$, for $\binom{r + a}{k}$ with a fixed $a$, and for finite sums and products of such terms. It fails when $r$ appears in a lower index or in the number of terms of a sum.

Negative integer upper indices are the first case to compute, because they reduce to ordinary binomial coefficients.

**Theorem P2.6.52 (negative integer upper index).** For every integer $n \ge 1$ and every integer $k \ge 0$,
$$\binom{-n}{k} = (-1)^k \binom{n + k - 1}{k}.$$
In particular $\binom{-1}{k} = (-1)^k$, and $\binom{-2}{k} = (-1)^k (k + 1)$.

Lean: `Ring.choose_neg` in Mathlib, with `Ring.choose_natCast` for the bridge to `Nat.choose`.

*Proof.* Negation of the upper index, with $r = -n$, does it all: the new upper index is $k + n - 1$. For $n = 1$, $\binom{k}{k} = 1$; for $n = 2$, $\binom{k + 1}{k} = k + 1$. $\square$

So $(-1)^k\binom{-n}{k}$ is a natural number: it counts the multisets of size $k$ with elements from a set of $n$ (Exercise 6.4-7 treats the integer values in general).

**Theorem P2.6.53 (half-integer upper index).** For every integer $k \ge 0$,
$$\binom{-1/2}{k} = \left( -\frac{1}{4} \right)^{k} \binom{2k}{k}, \qquad \binom{1/2}{k} = \frac{(-1)^{k-1}}{4^k (2k - 1)} \binom{2k}{k}.$$

Lean: not yet stated; Mathlib has the values of `Ring.choose` at natural numbers only.

*Proof.* The product of odd numbers in the numerator is $(2k)!/(2^k k!)$, and absorption at the other end passes from $-1/2$ to $1/2$; the Proof part carries it out. $\square$

**Theorem P2.6.54 (series for a negative integer exponent).** For every integer $n \ge 1$ and every real $x$ with $|x| < 1$,
$$\frac{1}{(1 - x)^n} = \sum_{k \ge 0} \binom{n + k - 1}{k} x^k, \qquad (1 + x)^{-n} = \sum_{k \ge 0} \binom{-n}{k} x^k.$$

Lean: `Real.one_div_one_sub_rpow_hasFPowerSeriesOnBall_zero` in Mathlib, for every real exponent, with coefficients `Ring.choose (a + k - 1) k`.

*Proof.* Induction on $n$: multiplying the series for $n + 1$ by $1 - x$ gives the series for $n$, by the addition formula. The Proof part has the details. $\square$

**Theorem P2.6.55 (binomial series).** For every real $r$ and every real $x$ with $|x| < 1$,
$$(1 + x)^r = \sum_{k \ge 0} \binom{r}{k} x^k.$$
This is eq. 1.2.6(15). If $r$ is a natural number, the sum is finite and the identity holds for every $x$; that case is the binomial theorem of Section 6.3.

Lean: `Real.one_add_rpow_hasFPowerSeriesOnBall_zero` in Mathlib, which says that `binomialSeries ℝ a` is the power series of $(1 + x)^a$ on the ball of radius $1$ about $0$.

*Proof.* For natural $r$ it is the binomial theorem with $y = 1$. For a negative integer $r$ it is the theorem above. For other real $r$, see P5, which proves that the series converges and that its sum is $(1 + x)^r$. $\square$

### Proof

The half-integer values of Theorem P2.6.53 come from a product of odd numbers. For $k \ge 0$, the numerator of $\binom{-1/2}{k}$ is
$$\left( -\frac12 \right)\left( -\frac32 \right) \cdots \left( -\frac{2k - 1}{2} \right) = \left( -\frac12 \right)^{k} \cdot 1 \cdot 3 \cdots (2k - 1).$$
The product of the odd numbers is $(2k)!/(2^k k!)$, since $(2k)!$ is the product of the odd numbers up to $2k - 1$ and the even numbers $2 \cdot 4 \cdots 2k = 2^k k!$. Divide by $k!$:
$$\binom{-1/2}{k} = \left( -\frac12 \right)^{k} \frac{(2k)!}{2^k\,k!\,k!} = \left( -\frac14 \right)^{k} \binom{2k}{k}.$$
For $\binom{1/2}{k}$ with $k \ge 1$, use absorption at the other end (eq. 1.2.6(8)) with $r = 1/2$: $\binom{1/2}{k} = \frac{1/2}{1/2 - k}\binom{-1/2}{k} = \frac{1}{1 - 2k}\binom{-1/2}{k}$. Then
$$\binom{1/2}{k} = \frac{-1}{2k - 1} \cdot \frac{(-1)^k}{4^k}\binom{2k}{k} = \frac{(-1)^{k-1}}{4^k (2k - 1)}\binom{2k}{k}.$$
For $k = 0$ the formula gives $\frac{-1}{-1} \cdot 1 = 1 = \binom{1/2}{0}$, so it holds for $k = 0$ too.

In the series of Theorem P2.6.54, multiplying by $1 - x$ lowers the exponent by one, and that is the induction. Put $a_{n,k} = \binom{n + k - 1}{k}$ for $n \ge 1$ and $k \ge 0$, and $a_{n,-1} = 0$. For fixed $n$, $a_{n,k}$ is a polynomial in $k$ of degree $n - 1$, so the series $S_n(x) = \sum_{k \ge 0} a_{n,k} x^k$ converges for $|x| < 1$ by the ratio test (the ratio of two terms tends to $|x|$). Use induction on $n$. For $n = 1$, $a_{1,k} = 1$, and $S_1(x) = 1/(1 - x)$ is the geometric series. For the step, the addition formula gives $a_{n+1,k} - a_{n+1,k-1} = \binom{n+k}{k} - \binom{n+k-1}{k-1} = \binom{n+k-1}{k} = a_{n,k}$ for all $k \ge 0$. Two convergent series can be subtracted term by term, so
$$(1 - x)\,S_{n+1}(x) = \sum_{k \ge 0} a_{n+1,k} x^k - \sum_{k \ge 0} a_{n+1,k-1} x^k = \sum_{k \ge 0} a_{n,k} x^k = S_n(x) = \frac{1}{(1 - x)^n}.$$
Divide by $1 - x$. The second form follows from the first by putting $-x$ for $x$ and using the theorem on a negative integer upper index, since $\binom{n+k-1}{k}(-x)^k = \binom{-n}{k}x^k$.

To see the polynomial argument at work, recall that Section 6.3 gave a counting proof of trinomial revision for natural $r$ only, and the polynomial argument extends it. For fixed integers $m$ and $k$, both sides $\binom{r}{m}\binom{m}{k}$ and $\binom{r}{k}\binom{r-k}{m-k}$ are polynomials in $r$. They agree at each natural number $r$, so they agree for every real $r$. The same argument turns the counting proof of the addition formula into a proof for every real $r$. It cannot reach symmetry, $\binom{n}{k} = \binom{n}{n - k}$, because $n$ occurs in the lower index on the right, and that is why symmetry fails for negative $n$.

### Examples

**Example P2.6.56.** Values at $r = \pm 1/2$. The theorem gives the table below. The values of $\binom{-1/2}{k}$ alternate in sign and shrink slowly, like $1/\sqrt{\pi k}$ (P5); those of $\binom{1/2}{k}$ shrink faster, like $k^{-3/2}$.

| $k$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $\binom{1/2}{k}$ | $1$ | $1/2$ | $-1/8$ | $1/16$ | $-5/128$ | $7/256$ |
| $\binom{-1/2}{k}$ | $1$ | $-1/2$ | $3/8$ | $-5/16$ | $35/128$ | $-63/256$ |

**Example P2.6.57.** The series $1/(1 - x)^2 = \sum_{k \ge 0} (k + 1)x^k = 1 + 2x + 3x^2 + \cdots$ is the case $n = 2$ of the theorem. TAOCP uses it in average case analyses, for example to sum $\sum_k k\,p^k$ for a geometric distribution.

**Example P2.6.58.** The square root. With $r = 1/2$, the binomial series is
$$\sqrt{1 + x} = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16} - \frac{5x^4}{128} + \cdots \qquad (|x| < 1).$$
For $x = 0.21$ the first six terms give $1.1000015$, against $\sqrt{1.21} = 1.1$, an error below $2 \cdot 10^{-6}$.

**Example P2.6.59.** Central binomial coefficients appear as the coefficients of a simple function. Put $-4x$ for $x$ in the series for $r = -1/2$. Since $\binom{-1/2}{k}(-4)^k = \binom{2k}{k}$,
$$\frac{1}{\sqrt{1 - 4x}} = \sum_{k \ge 0} \binom{2k}{k} x^k = 1 + 2x + 6x^2 + 20x^3 + 70x^4 + 252x^5 + \cdots \qquad (|x| < 1/4).$$
At $x = 1/16$ the series gives $\sum_k \binom{2k}{k}/16^k = 1/\sqrt{3/4} = 2/\sqrt{3} \approx 1.1547$.

**Example P2.6.60.** A negative integer index, checked two ways. The theorem gives $\binom{-4}{3} = (-1)^3\binom{6}{3} = -20$. Directly: $(-4)(-5)(-6)/6 = -20$.

### Exercises

Exercises 1 and 2 compute values from the definition and check them against the closed forms. Exercises 3 and 4 use the series for numerical work, and Exercise 4 asks for an error bound. Exercises 5 and 6 are the substantial ones: one multiplies two series, the other gives the coefficients of $\sqrt{1 + x}$ a combinatorial meaning. Exercise 7 tests integrality for negative $r$.

1. [M10] Compute $\binom{1/2}{3}$ and $\binom{-1/2}{3}$ from the definition, and check them against the theorem on a half-integer upper index.
2. [M15] Find closed forms of $\binom{-2}{k}$ and $\binom{-3}{k}$ for integers $k \ge 0$, and write the first five terms of $(1 + x)^{-3}$.
3. [M15] Find the first five coefficients of the series of $(1 + x)^{1/3}$.
4. [M20] Estimate $\sqrt{1.1}$ with the first four terms of the binomial series for $r = 1/2$. Show that the error is less than the size of the fifth term.
5. [M25] Prove that $\sum_{k=0}^{n} \binom{1/2}{k}\binom{1/2}{n - k} = \binom{1}{n}$ for every integer $n \ge 0$, with the binomial series for $r = 1/2$.
6. [M20] Prove that $(-1)^{k-1}\,2^{2k-1}\binom{1/2}{k} = \frac{1}{k}\binom{2k - 2}{k - 1}$ for every integer $k \ge 1$. These are the Catalan numbers $1, 1, 2, 5, 14, \dots$
7. [M22] Prove that $\binom{r}{k}$ is an integer for every integer $r$ (of any sign) and every integer $k$.

### Lean

Mathlib has the binomial series in a formal and an analytic form. The formal series has the coefficients `Ring.choose r k`, obeys the rule $(1 + x)^{r+s} = (1 + x)^r(1 + x)^s$, and reduces to the finite sum for natural $r$. The analytic form is a series of multilinear maps with radius of convergence $1$ when the exponent is not natural, and Mathlib proves that for a real exponent its sum is $(1 + x)^a$ on the unit ball and gives the series of $1/(1 - x)^a$ as well.

TAOCP's own symbol is defined through a polynomial, so the polynomial argument applies to it directly: an identity between polynomials in $r$ that holds for natural $r$, where the bridge to `Nat.choose` reduces it, holds for every $r$. The half-integer values and the series of this section are not yet stated for the symbol.

### Notes and history

Isaac Newton found the binomial series for fractional exponents around 1665, by interpolation in tables of coefficients, and he described it in two letters to Leibniz in 1676. He did not prove convergence. Niels Henrik Abel gave the first complete proof for all real and complex exponents in 1826. The polynomial argument is a standard device in TAOCP. The book introduces it in the proof of eq. 1.2.6(8) and uses it again in many later places to pass from the natural numbers to all real numbers. Section 6.3 proves eq. 1.2.6(8) by direct algebra instead, so it does not need the argument there.

The table below shows where this chapter proves the equations of Sections 1.2.5 and 1.2.6 of TAOCP. Eq. 1.2.6(16) and the equations from 1.2.6(21) on are in Chapter 7, and eq. 1.2.5(7) is in P5.

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.5 eqs. 1 and 2 | Definition P2.6.1, Definition P2.6.4, Theorem P2.6.7 |
| 1.2.5 eqs. 3 to 6 | Definition P2.6.8, Corollary P2.6.11 |
| 1.2.6 eqs. 1 and 2 | Definition P2.6.18, Theorem P2.6.21 |
| 1.2.6 eqs. 3 and 4 | Definition P2.6.22, Theorem P2.6.25, Example P2.6.23 |
| 1.2.6 eq. 5 | Theorem P2.6.26 |
| 1.2.6 eq. 6 | Theorem P2.6.27 |
| 1.2.6 eqs. 7 and 8 | Theorem P2.6.33, Corollary P2.6.34 |
| 1.2.6 eq. 9 | Theorem P2.6.35 |
| 1.2.6 eqs. 10 and 11 | Theorem P2.6.36, Theorem P2.6.37 |
| 1.2.6 eq. 12 | Corollary P2.6.38 |
| 1.2.6 eqs. 13 and 14 | Theorem P2.6.39, Corollary P2.6.40 |
| 1.2.6 eq. 15 | Theorem P2.6.54, Theorem P2.6.55 |
| 1.2.6 eqs. 17 and 19 | Theorem P2.6.41, Corollary P2.6.42 |
| 1.2.6 eq. 18 | Theorem P2.6.43 |
| 1.2.6 eq. 20 | Theorem P2.6.44 |
