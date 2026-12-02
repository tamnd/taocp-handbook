---
title: Harmonic numbers of higher order
sources: [GKP94, Knu97]
reads_with: [GKP94:6.3]
requires: [P1, P2.1, P2.3, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Harmonic numbers of higher order

### Statement

The series $\sum 1/k$ diverges, but a slightly larger exponent makes it converge: the sums of $\frac{1}{k^r}$ stay bounded for $r > 1$ and have a limit, a value of the Riemann zeta function. The limits satisfy a few exact relations, and one finite sum mixes $H_k$ with $H_n^{(2)}$.

**Definition P2.9.25 (the harmonic numbers of order $r$, TAOCP eq. 1.2.7(4)).** For a real number $r > 0$ and an integer $n \ge 0$,
$$H_n^{(r)} = \sum_{k=1}^{n}\frac{1}{k^r}.$$
So $H_n^{(1)} = H_n$.

**Example P2.9.26.** For $r = 2$ the first values are
$$\begin{array}{c|ccccc} n & 1 & 2 & 3 & 4 & 5 \\ \hline H_n^{(2)} & 1 & \frac54 & \frac{49}{36} & \frac{205}{144} & \frac{5269}{3600} \end{array}$$
In decimals $H_5^{(2)} \approx 1.4636$ and $H_{10}^{(2)} \approx 1.5498$. For $r = 3$ the values are $1$, $\frac98$, $\frac{251}{216}$ and $\frac{2035}{1728}$ for $n = 1, \dots, 4$.

**Example P2.9.27.** For $r = \frac12$ the sum $H_n^{(1/2)}$ grows like $2\sqrt n$, so it is unbounded. For the exponent $r = 1$ it grows like $\ln n$. Only an exponent above $1$ gives a bounded sequence, as the next theorem shows by the integral comparison of Section 9.1.

**Theorem P2.9.28 (convergence for $r > 1$, TAOCP Section 1.2.7).** Let $r > 1$. The sequence $H_n^{(r)}$ increases and, for every $n \ge 1$,
$$H_n^{(r)} \le 1 + \frac{1 - n^{1-r}}{r-1} < \frac{r}{r-1}.$$
So it has a limit $\zeta(r) = \lim_{n \to \infty} H_n^{(r)}$, with $1 < \zeta(r) \le \frac{r}{r-1}$. The error is bounded by
$$\frac{1}{(r-1)(n+1)^{r-1}} \le \zeta(r) - H_n^{(r)} \le \frac{1}{(r-1)n^{r-1}}.$$

Lean: not stated. Mathlib has `hasSum_zeta_two` and `hasSum_zeta_four` for the values of the limit.

*Proof.* A bounded increasing sequence converges, and the comparison with $\int x^{-r}dx$ bounds the sum and its tail. The sequence increases since every term is positive. The function $x^{-r}$ falls, so for $k \ge 2$, $k^{-r} \le \int_{k-1}^{k}x^{-r}dx$. Add over $k = 2, \dots, n$: $H_n^{(r)} - 1 \le \int_1^nx^{-r}dx = \frac{1 - n^{1-r}}{r-1}$. This is the first bound, and it is below $\frac{1}{r-1}$, which gives $H_n^{(r)} < \frac{r}{r-1}$. An increasing sequence that is bounded above has a limit. Since $H_n^{(r)} > H_1^{(r)} = 1$ for $n \ge 2$, the limit exceeds $1$. For the error, $k^{-r} \le \int_{k-1}^kx^{-r}dx$ gives $\sum_{k > n}k^{-r} \le \int_n^\infty x^{-r}dx = \frac{1}{(r-1)n^{r-1}}$, and $k^{-r} \ge \int_k^{k+1}x^{-r}dx$ gives $\sum_{k>n}k^{-r} \ge \int_{n+1}^\infty x^{-r}dx = \frac{1}{(r-1)(n+1)^{r-1}}$. $\square$

**Example P2.9.29.** For $r = 2$ and $n = 10$ the error bounds say $\frac1{11} \le \zeta(2) - H_{10}^{(2)} \le \frac1{10}$. The values are $0.0909 \le 0.0952 \le 0.1$. For $r = 3$ and $n = 10$ the error is at most $\frac1{2 \cdot 100} = 0.005$. With $H_{10}^{(3)} = 1.19753\ldots$ it follows that $1.1975 < \zeta(3) < 1.2026$. The true value is $\zeta(3) = 1.20206\ldots$.

**Definition P2.9.30 (the zeta function, TAOCP eq. 1.2.7(5)).** For real $r > 1$, $\zeta(r) = \sum_{k \ge 1}k^{-r}$. In TAOCP the number $\zeta(r)$ is written $H_\infty^{(r)}$.

**Example P2.9.31.** $\zeta(2) \approx 1.6449$, $\zeta(3) \approx 1.2021$ and $\zeta(4) \approx 1.0823$. The values approach $1$ as $r$ grows, since $\zeta(r) - 1 \le 2^{-r} + \frac{2^{1-r}}{r-1}$, which tends to $0$.

The values at even arguments are known exactly; the proof needs Bernoulli numbers and waits for Chapter 11.

**Theorem P2.9.32 (the values at even arguments, TAOCP eqs. 1.2.7(6) and 1.2.7(7)).** For every integer $k \ge 1$,
$$\zeta(2k) = \frac{(-1)^{k+1}B_{2k}(2\pi)^{2k}}{2\,(2k)!},$$
with the Bernoulli numbers $B_{2k}$ of Chapter 11. The first four values are
$$\zeta(2) = \frac{\pi^2}{6},\quad \zeta(4) = \frac{\pi^4}{90},\quad \zeta(6) = \frac{\pi^6}{945},\quad \zeta(8) = \frac{\pi^8}{9450}.$$

Lean: Mathlib `hasSum_zeta_two` and `hasSum_zeta_four` for $k = 1, 2$, and `riemannZeta_two_mul_nat` for the general formula, in the form of the complex zeta function (proved in Mathlib).

The proof of this theorem is in Section 11.3, after the Bernoulli numbers are defined. It is not needed for the rest of this chapter.

**Example P2.9.33.** The partial sum $H_{10}^{(4)} = 1.0820366\ldots$ and the tail bound $\frac{1}{3 \cdot 10^3} = 0.00033$ show that $\zeta(4)$ lies between $1.08228$ and $1.08237$, where the lower end is $H_{10}^{(4)} + \frac{1}{3 \cdot 11^3}$. The value $\frac{\pi^4}{90} = 1.0823232\ldots$ lies in this range. For $r = 2$ the partial sum with $n = 100$ is $1.63498$, and $\frac{\pi^2}{6} - 1.63498 = 0.00995$, which is between $\frac1{101}$ and $\frac1{100}$.

The numbers $\zeta(k) - 1$ add up to something simple, and the order of summation can be exchanged because all terms are positive.

**Theorem P2.9.34 (a telescoping sum of zeta values).** The sum of the numbers $\zeta(k) - 1$ for $k \ge 2$ is
$$\sum_{k \ge 2}\bigl(\zeta(k) - 1\bigr) = 1.$$

Lean: not stated.

*Proof.* Sum over $k$ first, where the series is geometric, and then telescope over $m$. Write $\zeta(k) - 1 = \sum_{m \ge 2}m^{-k}$. The double sum $\sum_{k \ge 2}\sum_{m \ge 2}m^{-k}$ has non-negative terms, so the order of summation may change. For fixed $m \ge 2$ the sum over $k \ge 2$ is a geometric series, $\sum_{k \ge 2}m^{-k} = \frac{m^{-2}}{1 - 1/m} = \frac{1}{m(m-1)}$. Then $\sum_{m \ge 2}\frac{1}{m(m-1)} = \sum_{m \ge 2}\bigl(\frac1{m-1} - \frac1m\bigr) = 1$, since the partial sums telescope to $1 - \frac1M$. $\square$

**Example P2.9.35.** The first terms are $\zeta(2) - 1 = 0.6449$, $\zeta(3) - 1 = 0.2021$, $\zeta(4) - 1 = 0.0823$, $\zeta(5) - 1 = 0.0369$ and $\zeta(6) - 1 = 0.0173$. They add to $0.9836$, and the remaining terms for $k \ge 7$ add to $0.0164$, so the total is $1$.

Finally, the harmonic numbers of order $1$ and $2$ meet in one finite identity, which comes from sorting the terms of $H_n^2$ by their position relative to the diagonal.

**Theorem P2.9.36 (a sum of $H_k/k$).** For every integer $n \ge 1$,
$$\sum_{k=1}^{n}\frac{H_k}{k} = \frac12\Bigl(H_n^2 + H_n^{(2)}\Bigr).$$

Lean: not stated.

*Proof.* Expand $H_n^2$ as a double sum and split it into the diagonal and the two triangles: $H_n^2 = \sum_{j=1}^n\sum_{k=1}^n\frac{1}{jk}$. The terms with $j = k$ give $H_n^{(2)}$. The other terms come in pairs $(j, k)$ and $(k, j)$, so $H_n^2 = H_n^{(2)} + 2\sum_{1 \le j < k \le n}\frac{1}{jk}$. For a fixed $k$ the sum over $j < k$ is $\frac{H_{k-1}}{k}$, so $\sum_{j<k}\frac1{jk} = \sum_{k=1}^n\frac{H_{k-1}}{k} = \sum_{k=1}^n\frac{H_k}{k} - H_n^{(2)}$. Then $H_n^2 = H_n^{(2)} + 2\sum_{k=1}^n\frac{H_k}{k} - 2H_n^{(2)}$, and solving for the sum gives the claim. $\square$

**Example P2.9.37.** For $n = 4$: $\sum_{k=1}^4\frac{H_k}{k} = 1 + \frac34 + \frac{11}{18} + \frac{25}{48} = \frac{415}{144}$. The right side is $\frac12\bigl(\frac{625}{144} + \frac{205}{144}\bigr) = \frac{415}{144}$.

### Proof

Convergence comes from comparing the sum with an integral, as in Section 9.1. The sum of the numbers $\zeta(k) - 1$ is a double sum of non-negative terms, so its order is free, and the right order telescopes. The last proof reads $H_n \cdot H_n$ as a square of terms, with the diagonal giving $H_n^{(2)}$ and the triangle counted twice.

### Examples

**Example P2.9.38.** The sum $\sum_{k \ge 1}\frac{1}{k^2}$ is also bounded by a telescoping sum. Since $\frac1{k^2} < \frac1{k(k-1)}$ for $k \ge 2$, it follows that $\zeta(2) < 1 + \sum_{k \ge 2}\bigl(\frac1{k-1} - \frac1k\bigr) = 2$. This is the bound $\frac{r}{r-1}$ for $r = 2$.

**Example P2.9.39.** The sum over the odd numbers is $\sum_{k \ge 1}\frac{1}{(2k-1)^2} = \zeta(2) - \frac14\zeta(2) = \frac34 \cdot \frac{\pi^2}{6} = \frac{\pi^2}{8} \approx 1.2337$. The partial sum over the odd numbers up to $2 \cdot 10^6$ is $1.2337003$.

### Exercises

Exercises 1 and 2 compute with the bounds, and exercises 7 and 8 estimate $\zeta(2)$ and the sums over odd and alternating terms. Exercises 3, 6 and 9 use the telescoping and the exchange of order of Theorems P2.9.34 and P2.9.36. Exercises 4 and 5 test the proof of Theorem P2.9.36, with a shifted index in the first and a convolution in the second, the hardest of the set.

1. [10] Write $H_4^{(3)}$ as a fraction.
2. [M15] Use the theorem on convergence with $n = 10$ to show that $1.19 < \zeta(3) < 1.21$.
3. [M20] Prove that $\sum_{k \ge 2}(-1)^k\bigl(\zeta(k) - 1\bigr) = \frac12$.
4. [M20] Prove that $\sum_{k=1}^n\frac{H_k}{k+1} = \frac12\bigl(H_{n+1}^2 - H_{n+1}^{(2)}\bigr)$.
5. [M25] Prove that $\sum_{k=1}^{n-1}\frac{H_k}{n-k} = H_n^2 - H_n^{(2)}$ for $n \ge 1$.
6. [M20] Prove that $\sum_{k=1}^{n}\frac{H_k}{k(k+1)} = H_{n+1}^{(2)} - \frac{H_{n+1}}{n+1}$, and find the value of $\sum_{k \ge 1}\frac{H_k}{k(k+1)}$.
7. [M15] Prove that $\frac{1}{n+1} < \zeta(2) - H_n^{(2)} < \frac1n$ for $n \ge 1$.
8. [M15] Find $\sum_{k \ge 1}\frac{1}{(2k-1)^2}$ from the value of $\zeta(2)$, and find $\sum_{k \ge 1}\frac{(-1)^{k+1}}{k^2}$.
9. [M20] Prove that $\sum_{k=1}^nH_k^{(2)} = (n+1)H_n^{(2)} - H_n$.

### Lean

Mathlib proves $\sum 1/n^2 = \pi^2/6$ and the same for fourth powers, and has the general formula for $\zeta(2k)$ with Bernoulli numbers, for the complex zeta function. The partial sums $H_n^{(r)}$ and the convergence for $r > 1$ have no name of their own there. The sums over $\zeta(k)-1$ and over $H_k/k$ are not stated.

### Notes and history

Euler found the value $\zeta(2) = \frac{\pi^2}{6}$ in 1735, and the general formula for $\zeta(2k)$ a few years later. The problem to find this sum had stood open since Pietro Mengoli posed it in 1650 and the Bernoulli family had tried it. No closed form is known for $\zeta(3)$; Roger Apéry proved in 1978 that it is irrational. The sum of the numbers $\zeta(k) - 1$ is an old exercise in the change of the order of a double sum.

TAOCP defines $H_n^{(r)}$ in eq. 1.2.7(4), the zeta function in eq. 1.2.7(5) and the formula for even arguments in eqs. 1.2.7(6) and 1.2.7(7). The table shows the equations of Section 1.2.7 and the items of this chapter.

| TAOCP 1.2.7 | Result of P2 |
|---|---|
| eq. (1) | Definition (the harmonic numbers) |
| eq. (2) | Theorem (the powers of two) |
| eq. (3) | Remark (the full expansion) |
| eq. (4) | Definition (the harmonic numbers of order $r$) |
| eq. (5) | Definition (the zeta function) |
| eqs. (6), (7) | Theorem (the values at even arguments) |
| eq. (8) | Theorem (the sum of the harmonic numbers) |
| eq. (9) | Theorem (binomial weights) |
| eq. (10) | Theorem (the binomial transform of $H_k$) |
