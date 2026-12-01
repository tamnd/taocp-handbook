---
title: Definition and growth
sources: [GKP94, Knu97]
reads_with: [GKP94:6.3]
requires: [P1, P2.1, P2.3, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Definition and growth

### Statement

The harmonic numbers are the partial sums of $1/k$. They grow without bound, but very slowly. This section defines them, computes the first values, proves that they are not integers, bounds them by logarithms and proves that $H_n - \ln n$ converges.

**Definition P2.9.1 (the harmonic numbers, TAOCP eq. 1.2.7(1)).** For an integer $n \ge 0$,
$$H_n = \sum_{k=1}^{n} \frac1k = 1 + \frac12 + \cdots + \frac1n.$$
The empty sum gives $H_0 = 0$. For every $n \ge 0$, $H_{n+1} = H_n + \frac{1}{n+1}$.

**Example P2.9.2.** The first values are
$$\begin{array}{c|ccccccccc} n & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 \\ \hline H_n & 0 & 1 & \frac32 & \frac{11}{6} & \frac{25}{12} & \frac{137}{60} & \frac{49}{20} & \frac{363}{140} & \frac{761}{280} \end{array}$$
Each entry is the entry before it plus $\frac1n$. For example, $H_5 = \frac{25}{12} + \frac15 = \frac{125}{60} + \frac{12}{60} = \frac{137}{60}$. In decimals, $H_8 \approx 2.7179$ and $H_{10} \approx 2.9290$.

**Example P2.9.3.** The partial sum of the harmonic series is a sum with a known size of term, $\frac1k \to 0$, but the sum has no limit. a theorem below shows that $H_{2^m} > 1 + \frac m2$, so $H_n$ passes every bound. It needs $n = 4$ terms to pass $2$, $n = 11$ terms to pass $3$ and $n = 31$ terms to pass $4$.

**Theorem P2.9.4 (the denominators).** For $n \ge 2$ the number $H_n$ is not an integer. More exactly, let $2^a \le n < 2^{a+1}$. Then, in lowest terms, the denominator of $H_n$ is divisible by $2^a$.

Lean: Mathlib `harmonic_not_int`, with `harmonic : ℕ → ℚ` as the definition (proved in Mathlib).

*Proof.* Let $a \ge 1$ be the exponent with $2^a \le n < 2^{a+1}$. Among the numbers $1, \dots, n$ only $2^a$ is divisible by $2^a$, since the next multiple $2^{a+1}$ is larger than $n$. So every other $k \le n$ has a power of $2$ of at most $2^{a-1}$ in it. Let $m$ be the product of all odd numbers up to $n$ and put $M = 2^{a-1}m$. For every $k \le n$ with $k \ne 2^a$ the quotient $M/k$ is an integer, since the odd part of $k$ divides $m$ and the power of $2$ in $k$ divides $2^{a-1}$. For $k = 2^a$ the quotient is $M/2^a = m/2$, which is half of an odd number. So $M H_n = I + \frac m2$ with an integer $I$, and $H_n = \frac{2I + m}{2^a m}$. The numerator $2I + m$ is odd, so no factor $2$ cancels, and the denominator of $H_n$ in lowest terms is divisible by $2^a$. A fraction with an even denominator is not an integer. $\square$

**Theorem P2.9.5 (logarithmic bounds).** For every integer $n \ge 1$,
$$\ln(n+1) \le H_n \le 1 + \ln n.$$

Lean: Mathlib `log_add_one_le_harmonic` and `harmonic_le_one_add_log` (proved in Mathlib).

*Proof.* The function $1/x$ falls on $x > 0$. For $k \ge 1$ it follows that $\frac{1}{k+1} \le \int_k^{k+1} \frac{dx}{x} \le \frac1k$, since the integrand lies between $\frac1{k+1}$ and $\frac1k$ on an interval of length $1$. Add the right inequality over $k = 1, \dots, n$ to get $\ln(n+1) = \int_1^{n+1} \frac{dx}{x} \le H_n$. Add the left inequality over $k = 1, \dots, n-1$ to get $H_n - 1 = \sum_{k=2}^{n}\frac1k \le \int_1^n \frac{dx}{x} = \ln n$. $\square$

**Theorem P2.9.6 (the powers of two).** For every $m \ge 0$,
$$1 + \frac m2 \le H_{2^m} \le 1 + m.$$
The bound on the left is TAOCP eq. 1.2.7(2). It proves that $H_n \to \infty$.

Lean: not stated.

*Proof.* Group the terms with $2^{j-1} < k \le 2^j$ for $j = 1, \dots, m$. Block $j$ has $2^{j-1}$ terms. Each term is at most $\frac{1}{2^{j-1}+1} < \frac{1}{2^{j-1}}$ and at least $\frac1{2^j}$. So block $j$ is at least $2^{j-1} \cdot 2^{-j} = \frac12$ and less than $1$. Then $H_{2^m} = 1 + \sum_{j=1}^m (\text{block } j)$ lies between $1 + \frac m2$ and $1 + m$. For $m = 0$ both bounds equal $H_1 = 1$. $\square$

**Theorem P2.9.7 (Euler's constant).** The numbers $\gamma_n = H_n - \ln n$ decrease with $n$ and stay positive. So the limit
$$\gamma = \lim_{n \to \infty} (H_n - \ln n)$$
exists, and $0 < \gamma < 1$. For all $n \ge 1$, $0 < \gamma_n - \gamma \le \frac1n$. The value is $\gamma = 0.5772156649\ldots$

Lean: Mathlib `Real.eulerMascheroniConstant`, with the sequence `Real.eulerMascheroniSeq` (proved in Mathlib).

*Proof.* The difference of two terms is
$$\gamma_n - \gamma_{n+1} = \ln\frac{n+1}{n} - \frac{1}{n+1} = \int_n^{n+1} \Bigl(\frac1x - \frac{1}{n+1}\Bigr)dx.$$
The integrand is positive on $[n, n+1)$, so $\gamma_n > \gamma_{n+1}$. The integrand is also at most $\frac1n - \frac1{n+1}$, so the integral is at most $\frac1n - \frac1{n+1}$. The sequence $\gamma_n$ is positive by the left bound of the last theorem, since $H_n \ge \ln(n+1) > \ln n$. A decreasing sequence that is bounded below has a limit, so $\gamma$ exists, and $\gamma \ge 0$. For $m > n$, the sum of the differences gives $\gamma_n - \gamma_m \le \sum_{k=n}^{m-1}\bigl(\frac1k - \frac1{k+1}\bigr) = \frac1n - \frac1m$. Let $m \to \infty$ to get $\gamma_n - \gamma \le \frac1n$. Since $\gamma_1 = 1$ and the sequence decreases strictly, $\gamma < 1$. Since $\gamma \ge \gamma_{20} - \frac1{20} > 0.55$, also $\gamma > 0$. $\square$

**Remark P2.9.8 (the full expansion).** Euler's summation formula gives the asymptotic series
$$H_n = \ln n + \gamma + \frac{1}{2n} - \frac{1}{12n^2} + \frac{1}{120n^4} - \frac{1}{252n^6} + \cdots,$$
which TAOCP states as eq. 1.2.7(3). The terms have the form $B_{2k}/(2kn^{2k})$ with the Bernoulli numbers $B_{2k}$ of Chapter 11. P5 proves the series, and Section 11.3 shows its first form. Here it serves to check numbers: for $n = 10$ the terms above give $2.302585 + 0.577216 + 0.05 - 0.000833 + 0.0000083 - 0.000000004 = 2.928968$, and $H_{10} = 2.928968$ to six places.

### Proof

The bounds all come from one picture: the rectangle of width $1$ and height $1/k$ lies above or below the area under $1/x$. The proof of the theorem on the denominators uses the highest power of $2$ in $1, \dots, n$, which occurs only once. The proof of the existence of $\gamma$ is the standard one for a decreasing sequence: show a positive sequence has a limit by monotonicity, and bound the tail by a telescoping sum.

### Examples

**Example P2.9.9.** For $n = 10$ the bounds say $\ln 11 \le H_{10} \le 1 + \ln 10$. The values are $2.398 \le 2.929 \le 3.303$.

**Example P2.9.10.** The theorem on the powers of two with $m = 3$ says $2.5 \le H_8 \le 4$. The exact value is $H_8 = \frac{761}{280} \approx 2.718$.

**Example P2.9.11.** The numbers $\gamma_n$ for $n = 10$ and $n = 20$ are $0.62638$ and $0.60201$. Their distance to $\gamma$ is $0.0492$ and $0.0248$, so $\gamma_n - \gamma$ is below $\frac1n$ as the theorem says. In fact it is close to $\frac{1}{2n}$, as the series shows.

**Example P2.9.12.** The denominator of $H_6 = \frac{49}{20}$ is $20$, which is divisible by $2^2$, and $2^2 \le 6 < 2^3$. The denominator of $H_8 = \frac{761}{280}$ is $280 = 8 \cdot 35$, which is divisible by $2^3$.

### Exercises

1. [10] Write $H_9$ and $H_{10}$ as fractions in lowest terms.
2. [M20] Prove that $\ln\frac{2n+1}{n+1} \le H_{2n} - H_n \le \ln 2$ for $n \ge 1$.
3. [15] Use the logarithmic bounds to find integers $a < b$ such that $H_n \le 4$ for $n \le a$ and $H_n > 4$ for $n \ge b$. Then find the least $n$ with $H_n > 4$ by direct computation.
4. [M25] Prove that $H_n - H_m$ is not an integer for $0 \le m < n$, except for $m = 0$ and $n = 1$, and check the denominator of $H_{12} - H_8$.
5. [M20] Prove that $0 < \gamma_n - \gamma \le \frac1n$ for $\gamma_n = H_n - \ln n$, and use $n = 20$ to show $0.55 < \gamma < 0.61$.
6. [15] Prove that $\sum_{k=1}^{n}\frac{1}{2k-1} = H_{2n} - \frac12 H_n$.
7. [M20] Prove that $H_{2^m} < 1 + m$ for $m \ge 1$ by blocks, and find the least $m$ for which the bound of the theorem on the powers of two tells that $H_{2^m} > 10$.
8. [HM20] Prove that $\sum_{k=1}^{2n}\frac{(-1)^{k+1}}{k} = H_{2n} - H_n$, and find its limit as $n \to \infty$.
9. [M20] A stack of $n$ identical blocks of length $1$ rests on a table, each block above the other, the edge of the table to the right. Show that the stack can be built so that the top block sticks out $\frac12 H_n$ beyond the edge of the table, and find the overhang for $n = 4$.
10. [15] Compute $\gamma_{10} = H_{10} - \ln 10$ and $\gamma_{20}$ to four places, and check the inequalities $\gamma_{20} - \frac1{20} < \gamma < \gamma_{20}$ against the value of $\gamma$.

### Lean

Mathlib has the harmonic numbers as `harmonic : ℕ → ℚ`, defined by the sum $\sum_{i<n} (i+1)^{-1}$, with `harmonic_succ` as the step $H_{n+1} = H_n + \frac{1}{n+1}$. The bounds are `log_add_one_le_harmonic` and `harmonic_le_one_add_log`. The theorem `harmonic_not_int` states that $H_n$ is not an integer for $n \ge 2$. Euler's constant is `Real.eulerMascheroniConstant`, defined as the limit of `Real.eulerMascheroniSeq`, and the file has `Real.one_half_lt_eulerMascheroniConstant`. The asymptotic series is not in Mathlib in this form.

### Notes and history

The divergence of the harmonic series was proved by Nicole Oresme around 1350 with the grouping of the powers of two, and again by Jakob Bernoulli, who published a proof in 1689. Euler introduced the constant $\gamma$ in 1735 and computed it to 16 places in 1781. It is still not known whether $\gamma$ is irrational. The theorem that $H_n$ is never an integer for $n \ge 2$ is due to Theisinger (1915), and Kürschák proved the same in 1918.

TAOCP defines $H_n$ in eq. 1.2.7(1), proves the lower bound at the powers of $2$ as eq. 1.2.7(2) and states the asymptotic series as eq. 1.2.7(3). The proofs here follow the integral comparison of GKP94 Section 6.3 and are not the proofs of the book. The map of the equations is in the table at the end of Section 9.3.
