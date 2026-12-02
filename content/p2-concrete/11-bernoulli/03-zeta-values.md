---
title: Zeta values and Euler's summation formula
sources: [GKP94, Knu97]
reads_with: [GKP94:6.5]
requires: [P1, P2.6, P2.8, P2.9]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Zeta values and Euler's summation formula

### Statement

The Bernoulli numbers were defined by an algebraic recurrence, yet they also give the values of the zeta function at the even integers and the correction terms of Euler's summation formula. The first use follows from a product formula for the sine, and yields bounds on the size of the numbers. The second is proved here for polynomials, and the general form is stated with a pointer to C1 and P5.

**Definition P2.11.34 (the zeta function).** For an integer $s \ge 2$, $\zeta(s) = \sum_{n \ge 1}n^{-s}$. Chapter 9 shows that the series converges.

**Example P2.11.35.** $\zeta(2) = 1 + \frac14 + \frac19 + \cdots = 1.6449\ldots$ and $\zeta(4) = 1 + \frac1{16} + \frac1{81} + \cdots = 1.0823\ldots$.

**Example P2.11.36.** The values approach $1$ as $s$ grows, because the terms after the first are of the order $2^{-s}$: $\zeta(10) = 1.000994\ldots$ and $\zeta(20) = 1.00000095\ldots$.

The formula for $\zeta(2k)$ needs one fact from analysis, the partial fraction series of the cotangent, taken from P0 without proof.

**Black box (the cotangent series of Euler, P0 Chapter 6).** For every real $x$ that is not an integer,
$$\pi\cot\pi x = \frac1x + \sum_{k \ge 1}\frac{2x}{x^2 - k^2}.$$
This is the logarithmic derivative of Euler's product $\sin\pi x = \pi x\prod_{k \ge 1}\bigl(1 - \frac{x^2}{k^2}\bigr)$. Lean: Mathlib `Real.tendsto_euler_sin_prod` for the product, and `cot_series_rep` for the series in the form $\pi\cot(\pi x) = \frac1x + \sum_{n \ge 1}\bigl(\frac1{x-n} + \frac1{x+n}\bigr)$ (proved in Mathlib).

Expanded in powers of $x$, this series has zeta values as coefficients, and the generating function of Section 11.2 has Bernoulli numbers; comparing the two gives the theorem.

**Theorem P2.11.37 (the values of $\zeta$ at even arguments, TAOCP eqs. 1.2.7(6) and 1.2.7(7)).** For every integer $k \ge 1$,
$$\zeta(2k) = \frac{(-1)^{k+1}B_{2k}(2\pi)^{2k}}{2\,(2k)!}.$$

Lean: Mathlib `hasSum_zeta_nat`, in the form $\sum_n\frac1{n^{2k}} = (-1)^{k+1}2^{2k-1}\pi^{2k}\frac{B_{2k}}{(2k)!}$, and `riemannZeta_two_mul_nat` for the complex zeta function (proved in Mathlib).

*Proof.* Expand $\pi x\cot\pi x$ in two ways and compare coefficients. Let $0 < x < 1$. In the black box, $\frac{2x}{x^2 - k^2} = -\frac{2x}{k^2}\cdot\frac1{1 - x^2/k^2} = -\frac{2x}{k^2}\sum_{j \ge 0}\frac{x^{2j}}{k^{2j}}$. So
$$\pi x\cot\pi x = 1 - 2\sum_{k \ge 1}\sum_{j \ge 1}\frac{x^{2j}}{k^{2j}} = 1 - 2\sum_{j \ge 1}\zeta(2j)x^{2j}.$$
The order of the two sums can be changed, since all terms are positive.

On the other side, Section 11.2 gives $\frac{z}{e^z - 1} + \frac z2 = \frac z2\cdot\frac{e^z + 1}{e^z - 1} = \sum_{n \ge 0}B_{2n}\frac{z^{2n}}{(2n)!}$. The function $\frac z2\coth\frac z2$ is analytic for $|z| < 2\pi$, since its poles are at the points $\pm 2\pi i,\pm4\pi i, \dots$, and the series is its Taylor series. Put $z = 2\pi ix$. Since $\coth(iy) = -i\cot y$, it follows that $\frac z2\coth\frac z2 = \pi ix\cdot(-i\cot\pi x) = \pi x\cot\pi x$. Also $(2\pi ix)^{2n} = (-1)^n(2\pi x)^{2n}$. So for $|x| < 1$,
$$\pi x\cot\pi x = \sum_{n \ge 0}(-1)^nB_{2n}\frac{(2\pi x)^{2n}}{(2n)!}.$$
Two power series that are equal for $0 < x < 1$ have the same coefficients. For $x^{2k}$ with $k \ge 1$: $-2\zeta(2k) = (-1)^kB_{2k}\frac{(2\pi)^{2k}}{(2k)!}$. Solve for $\zeta(2k)$. $\square$

**Example P2.11.38.** The table lists the first values, with the Bernoulli numbers of Section 11.2.
$$\begin{array}{c|c|c|c} k & B_{2k} & \zeta(2k) & \text{decimal} \\ \hline 1 & \frac16 & \frac{\pi^2}{6} & 1.644934 \\ 2 & -\frac1{30} & \frac{\pi^4}{90} & 1.082323 \\ 3 & \frac1{42} & \frac{\pi^6}{945} & 1.017343 \\ 4 & -\frac1{30} & \frac{\pi^8}{9450} & 1.004077 \\ 5 & \frac5{66} & \frac{\pi^{10}}{93555} & 1.000995 \\ 6 & -\frac{691}{2730} & \frac{691\pi^{12}}{638512875} & 1.000246 \end{array}$$
For $k = 1$: $\frac{B_2(2\pi)^2}{2\cdot2!} = \frac{4\pi^2}{6 \cdot 4} = \frac{\pi^2}{6}$. For $k = 2$: $-\frac{B_4(2\pi)^4}{2\cdot4!} = \frac{16\pi^4}{30 \cdot 48} = \frac{\pi^4}{90}$.

**Example P2.11.39.** The values at odd arguments have no such formula. No closed form of $\zeta(3) = 1.2020569\ldots$ is known.

The theorem also controls the size of the Bernoulli numbers, since $\zeta(2k)$ lies between $1$ and $2$.

**Theorem P2.11.40 (the size of the Bernoulli numbers).** For every $k \ge 1$, $(-1)^{k+1}B_{2k} > 0$, and
$$\frac{2\,(2k)!}{(2\pi)^{2k}} < |B_{2k}| < \frac{4\,(2k)!}{(2\pi)^{2k}}.$$

Lean: not stated.

*Proof.* By the theorem, $|B_{2k}| = \frac{2\,(2k)!}{(2\pi)^{2k}}\zeta(2k)$, and the sign of $B_{2k}$ is the sign of $(-1)^{k+1}$ since $\zeta(2k) > 0$. Also $1 < \zeta(2k) \le \zeta(2) < 2$. $\square$

**Example P2.11.41.** For $k = 10$ the bounds are $\frac{2 \cdot 20!}{(2\pi)^{20}} = 529.1237$ and $1058.25$. The number is $B_{20} = -\frac{174611}{330} = -529.1242$, and $\zeta(20) - 1 = 9.5 \cdot 10^{-7}$ explains why it lies so near the lower bound.

**Example P2.11.42.** The ratio of two neighbours is $\frac{B_{2k+2}}{B_{2k}} = -\frac{(2k+2)(2k+1)}{4\pi^2}\cdot\frac{\zeta(2k+2)}{\zeta(2k)}$. It tends to $-\infty$ like $-\frac{k^2}{\pi^2}$. For $k = 10$: $\frac{B_{22}}{B_{20}} = \frac{854513/138}{-174611/330}$, which has the absolute value $11.7026$, and $\frac{22 \cdot 21}{4\pi^2} = 11.7026$.

By the bounds, $|B_{2n}|/(2n)!$ lies between $2(2\pi)^{-2n}$ and $4(2\pi)^{-2n}$, so the series $\sum B_{2n}z^{2n}/(2n)!$ has the radius of convergence $2\pi$. The numbers $|B_{2n}|$ themselves grow faster than any power $c^{2n}$, because $(2n)!$ does. So the terms $B_{2j}/(2jn^{2j})$ of the asymptotic series for $H_n$ in Section 9.1 grow without bound as $j$ grows, and the series diverges for every $n$.

Euler's summation formula is the second use of the Bernoulli numbers. For a polynomial it is Faulhaber's formula in another form, and the proof reduces to that case.

**Theorem P2.11.43 (Euler's summation formula for polynomials).** Let $f$ be a polynomial and $a < b$ integers. Then
$$\sum_{a \le k < b}f(k) = \int_a^bf(x)\,dx + \sum_{j \ge 1}\frac{B_j}{j!}\bigl(f^{(j-1)}(b) - f^{(j-1)}(a)\bigr).$$
The sum on the right is finite: the terms with $j > \deg f + 1$ are zero. The terms with odd $j \ge 3$ are also zero, so the sum has $-\frac12\bigl(f(b) - f(a)\bigr)$ and the terms with even $j$.

Lean: not stated (Mathlib has Faulhaber's formula `sum_range_pow`, which is the case $f(x) = x^m$).

*Proof.* Shift to $a = 0$, reduce to powers by linearity, and compare with Faulhaber's formula. Put $n = b - a$ and $g(x) = f(x + a)$. Then $g$ is a polynomial, $\sum_{a \le k < b}f(k) = \sum_{0 \le k < n}g(k)$, $\int_a^bf(x)\,dx = \int_0^ng(x)\,dx$ and $g^{(j-1)}(x) = f^{(j-1)}(x + a)$. So the formula for $f$ on $[a, b)$ is the formula for $g$ on $[0, n)$. Both sides are linear in $g$, so it suffices to prove the formula for $a = 0$, $b = n \ge 1$ and $f(x) = x^m$. For $m = 0$ the left side is $n$, the integral is $n$, and the sum has the terms $B_1(f(n) - f(0)) = 0$ and nothing else. Let $m \ge 1$. Then $f^{(j-1)}(x) = \frac{m!}{(m-j+1)!}x^{m-j+1}$ for $1 \le j \le m + 1$. For $j \le m$, $f^{(j-1)}(0) = 0$, and for $j = m + 1$ the derivative is the constant $m!$, so the difference is $0$. The right side is therefore
$$\frac{n^{m+1}}{m+1} + \sum_{j=1}^{m}\frac{B_j}{j!}\cdot\frac{m!}{(m-j+1)!}n^{m-j+1} = \frac1{m+1}\sum_{j=0}^{m}\binom{m+1}{j}B_jn^{m+1-j},$$
because $\frac{m!}{j!(m+1-j)!} = \frac1{m+1}\binom{m+1}{j}$. This is Faulhaber's formula for $S_m(n)$. $\square$

**Example P2.11.44.** For $f(x) = x^3$ on $[0, 4)$: $\int_0^4x^3\,dx = 64$, $-\frac12(f(4) - f(0)) = -32$, $\frac{B_2}{2!}(f'(4) - f'(0)) = \frac1{12}\cdot48 = 4$, and the term with $B_4$ is $\frac{B_4}{4!}(f'''(4) - f'''(0)) = 0$. The sum is $64 - 32 + 4 = 36 = 0 + 1 + 8 + 27$.

**Example P2.11.45.** This polynomial does not vanish at the lower end, so both boundary terms count. For $f(x) = x(x-1)$ on $[0, 5)$: the left side is $0 + 0 + 2 + 6 + 12 = 20$. The integral is $\frac{125}{3} - \frac{25}{2} = \frac{175}{6}$, then $-\frac12(f(5) - f(0)) = -10$ and $\frac1{12}(f'(5) - f'(0)) = \frac1{12}(9 + 1) = \frac56$. The sum is $\frac{175}{6} - 10 + \frac56 = 20$.

For a function that is not a polynomial the series of boundary terms does not stop, and a remainder takes its place.

**Remark P2.11.46 (the general formula).** Let $f$ have a continuous derivative of order $2p$ on $[a, b]$. Then
$$\sum_{a \le k < b}f(k) = \int_a^bf(x)\,dx - \frac12\bigl(f(b) - f(a)\bigr) + \sum_{j=1}^{p}\frac{B_{2j}}{(2j)!}\bigl(f^{(2j-1)}(b) - f^{(2j-1)}(a)\bigr) + R_p,$$
where the remainder is an integral of $f^{(2p)}$ against a periodic function, and $|R_p| \le \frac{|B_{2p}|}{(2p)!}\int_a^b|f^{(2p)}(x)|\,dx = \frac{2\zeta(2p)}{(2\pi)^{2p}}\int_a^b|f^{(2p)}(x)|\,dx$. The proof is in C1 Section 1.2.11.2 (eq. 1.2.11.2(10), with the bound of eq. (12)), and P5 treats it with the full remainder. For a polynomial of degree less than $2p$ the remainder is zero, and the theorem above is the case of this remark.

**Example P2.11.47 (the series for $H_n$).** Take $f(x) = \frac1x$ on $[1, n)$. Its odd derivatives are $f^{(2j-1)}(x) = -\frac{(2j-1)!}{x^{2j}}$. The formula, with the constant $\gamma$ of Chapter 9 for the limit of the terms that do not depend on $n$, gives
$$H_n = \ln n + \gamma + \frac1{2n} - \frac{1}{12n^2} + \frac{1}{120n^4} - \cdots,$$
with the coefficients $-\frac{B_{2j}}{2j}$ of $n^{-2j}$. For $n = 10$ the terms up to $\frac{1}{120n^4}$ give $2.92896825790$, and $H_{10} = 2.92896825397$. The difference is $-3.9 \cdot 10^{-9}$, and the next term is $-\frac1{252 \cdot 10^6} = -3.97 \cdot 10^{-9}$.

### Proof

The theorem on $\zeta(2k)$ compares two expansions of $\pi x\cot\pi x$, one from partial fractions and one from the generating function of Section 11.2. Euler's formula for polynomials is Faulhaber's formula in another form: for $f(x) = x^m$ every boundary term at $0$ vanishes, and what remains at $n$ is the Faulhaber term. In the general formula the boundary terms stay, and the remainder is small if the derivatives are small.

### Examples

**Example P2.11.48.** Removing the even terms from $\zeta(2)$ gives the sum of the squares of the reciprocals of the odd numbers: $\sum_{k \ge 1}\frac1{(2k-1)^2} = \zeta(2) - \frac14\zeta(2) = \frac34\cdot\frac{\pi^2}{6} = \frac{\pi^2}{8}$.

**Example P2.11.49.** A relation between zeta values: $\zeta(2)^2 = \frac{\pi^4}{36} = \frac52\cdot\frac{\pi^4}{90} = \frac52\zeta(4)$. Numerically $1.644934^2 = 2.705808$ and $\frac52 \cdot 1.082323 = 2.705808$.

### Exercises

Exercises 2, 3 and 9 apply the theorem on $\zeta(2k)$ with the table of Example P2.11.38, and Exercise 6 sums zeta values. Exercise 1 returns to the product for the sine, Exercises 4 and 5 test the bounds on the Bernoulli numbers, Exercise 7 checks Euler's formula on a polynomial, and Exercise 8 uses the series for $H_n$ numerically.

1. [M15] Show that the coefficient of $x^2$ in $\frac{\sin\pi x}{\pi x}$ gives $\zeta(2) = \frac{\pi^2}{6}$ if the coefficient of $x^2$ in the product $\prod_k(1 - x^2/k^2)$ is $-\sum_k k^{-2}$.
2. [M20] Prove that $\sum_{k \ge 1}\frac1{(2k-1)^{2m}} = (1 - 2^{-2m})\zeta(2m)$, and find the sum for $m = 2$.
3. [M20] Find $\sum_{k \ge 1}\frac{(-1)^{k+1}}{k^2}$ and $\sum_{k \ge 1}\frac{(-1)^{k+1}}{k^4}$.
4. [M20] Use the theorem on the size of the Bernoulli numbers to bound $|B_{12}|$ and $|B_{30}|$ from both sides, and compare with $B_{12} = -\frac{691}{2730}$.
5. [M20] Prove that $\bigl|B_{2k+2}/B_{2k}\bigr|\Big/\frac{(2k+1)(2k+2)}{4\pi^2}\to1$ as $k\to\infty$.
6. [M20] Prove that $\sum_{k \ge 1}\bigl(\zeta(2k) - 1\bigr) = \frac34$.
7. [M15] Check Euler's summation formula for $f(x) = x^4$ on $[0, 3)$.
8. [M20] Compute $H_{20}$ from the series of the example, with three correction terms and the value of $\gamma = 0.5772156649$, and find the error.
9. [M15] Prove that $\zeta(2)^2 = \frac52\zeta(4)$ and $\zeta(2)\zeta(4) = \frac74\zeta(6)$.

### Lean

Mathlib proves the values of $\zeta$ at the even integers, over the reals and the complex numbers, with the special cases $\frac{\pi^2}{6}$ and $\frac{\pi^4}{90}$. It also proves Euler's sine product and the cotangent series, so the black box of this section is available there. Euler's summation formula in the form of this section and the bounds on the Bernoulli numbers are not stated.

### Notes and history

Euler found $\zeta(2) = \frac{\pi^2}{6}$ in 1735 with the product for the sine, which is the argument of the black box, and he gave the formula for every $\zeta(2k)$ soon after. His first proofs did not meet the standard of rigor of the present day, and the product was given a rigorous proof in the nineteenth century. Euler found the summation formula in 1732 to 1736, and Colin Maclaurin found it independently; the series for $H_n$ and for $\ln n!$ are its first uses.

The table maps the equations of TAOCP to this chapter.

| TAOCP | Result of P2 |
|---|---|
| 1.2.7 eqs. (6), (7) | Theorem (the values of $\zeta$ at even arguments), Section 11.3 |
| 1.2.11.2 eq. (3) | Remark (the general formula), Section 11.3 |
| 1.2.11.2 eq. (4) | Definition (the Bernoulli numbers), Section 11.2 |
| 1.2.11.2 eq. (5) | Example (the table of the first Bernoulli numbers), Section 11.2 |
| 1.2.11.2 eq. (6) | Theorem (the odd Bernoulli numbers), Section 11.2 |
| 1.2.11.2 eq. (7) | Theorem (the recurrence), Section 11.2 |
| 1.2.11.2 eqs. (8), (9) | Exercise 11.2-9 (the Bernoulli polynomials) |
| 1.2.11.2 eq. (10) | Theorem (Euler's summation formula for polynomials) and Remark (the general formula), Section 11.3 |
| 1.2.11.2 eq. (12) | Remark (the general formula), Section 11.3 |
| 1.2.11.2 eq. (16) | Example (the series for $H_n$), Section 11.3 |
| 1.2.11.2, the sums of powers | Theorem (Faulhaber's formula), Section 11.2 |
