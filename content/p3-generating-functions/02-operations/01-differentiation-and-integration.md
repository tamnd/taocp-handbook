---
title: Differentiation and integration
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2]
requires: [P2.6, P2.9, P3.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Differentiation and integration

### Statement

A factor $n$ in front of $a_n$ is awkward to express with sums and products of series, since those operations never look at the index. Differentiation supplies it: it multiplies the coefficient of $z^n$ by $n$ and moves it to $z^{n-1}$. For formal series the derivative is defined by the rule for polynomials, term by term, with no limit anywhere, and every rule of calculus used below follows from the rule for the product of two series. The coefficients lie in $\mathbb{Q}$ from now on, so that division by an integer is allowed.

**Definition P3.2.1 (derivative).** The *derivative* of $G(z) = \sum_{n \ge 0} a_n z^n$ is the series $G'(z) = \sum_{n \ge 0} (n+1) a_{n+1} z^n$.

Lean: `PowerSeries.derivative` (written `d⁄dX`) in Mathlib; the project states `TAOCP.S1_2_9.eq14` and `TAOCP.S1_2_9.eq14_mul_X` (proved in the Lean project).

**Example P3.2.2.** For $G = 1/(1-z) = \sum z^n$ the derivative has the coefficient $(n + 1) \cdot 1$, so $G' = \sum (n+1) z^n = 1 + 2z + 3z^2 + \cdots$. This is $1/(1-z)^2$, as the rule $(G^{-1})' = -G'/G^2$ below says.

**Example P3.2.3.** For the polynomial $G = 3 + 2z + 5z^3$ the derivative is $2 + 15z^2$. For $G = \sum z^n / n!$ the coefficient of $G'$ is $(n+1)/(n+1)! = 1/n!$, so $G' = G$.

The usual rules of calculus survive the loss of limits, so the derivative can be applied to products, powers and quotients of series.

**Theorem P3.2.4 (rules of the derivative).** For series $G$, $H$ and numbers $\alpha$, $\beta$:

1. $(\alpha G + \beta H)' = \alpha G' + \beta H'$.
2. $(GH)' = G' H + G H'$.
3. $(G^k)' = k G^{k-1} G'$ for each integer $k \ge 1$.
4. If $G$ has an inverse, then $(1/G)' = -G'/G^2$, and $(H/G)' = (H' G - H G')/G^2$.
5. $G' = 0$ if and only if $G$ is a constant.
6. The series $z G'(z)$ has the coefficient $n a_n$ at $z^n$.

Lean: `PowerSeries.derivative` is a derivation, so the product rule is `Derivation.leibniz` (proved in Mathlib).

Rule 6 is the one that matters for sequences: the operator $z\,d/dz$ multiplies the $n$th term by $n$, and applied twice it multiplies by $n^2$. So the generating function of $\langle n^2 a_n \rangle$ comes from that of $\langle a_n \rangle$ by two differentiations. Rule 5 needs the coefficients to lie in a field of characteristic $0$: over a field with $p$ elements the series $z^p$ has derivative $0$ without being constant.

**Example P3.2.5.** Let $G = 1/(1 - 2z)$ with the coefficients $2^n$. Rule 6 gives the generating function $z G' = 2z/(1 - 2z)^2$ for $\langle n 2^n \rangle$, and a second application gives $z \,(2z/(1-2z)^2)' = 2z(1 + 2z)/(1 - 2z)^3$ for $\langle n^2 2^n \rangle$. Expanding this series gives $0, 2, 16, 72, 256, 800$, and the direct values $n^2 2^n$ for $n = 0, \dots, 5$ are the same.

**Example P3.2.6.** The rule for the inverse needs $G$ to be invertible, and $G = 1 - z - z^2$ is, since its constant term is $1$. With $G' = -1 - 2z$ it gives $(1/G)' = -G'/G^2 = (1 + 2z)/(1 - z - z^2)^2$. Since $1/G$ has the coefficients $F_{n+1}$, the coefficient of $z^n$ in $(1/G)'$ is $(n+1)F_{n+2}$; for $n = 3$ it is $4 \cdot 5 = 20$.

The integral goes the other way, and it is needed because a coefficient divided by its index, as in $\sum z^n/n$, cannot be reached by the derivative alone. It moves a coefficient up one place and divides by the new index.

**Definition P3.2.7 (integral).** The *integral* of $G(z) = \sum a_n z^n$ is $\int G = \sum_{n \ge 1} \frac{a_{n-1}}{n} z^n$.

Lean: `TAOCP.S1_2_9.integral`, with `TAOCP.S1_2_9.eq15` and `TAOCP.S1_2_9.derivative_integral` (proved in the Lean project).

**Example P3.2.8.** The integral of $\sum z^n = 1/(1-z)$ is $\sum_{n \ge 1} z^n/n = z + z^2/2 + z^3/3 + \cdots$. The integral of $\sum_n (n+1) z^n$ is $\sum_{n \ge 1} z^n$.

**Example P3.2.9.** The integral of $e^z = \sum z^n/n!$ is $\sum_{n \ge 1} z^n/n!  = e^z - 1$, which loses the constant $1$.

**Theorem P3.2.10 (fundamental theorem).** For each series $G$: $(\int G)' = G$ and $\int G' = G - a_0$.

So the integral and the derivative undo each other up to the constant term. With rule 5 this gives a method used repeatedly below: to prove that two series are equal, show that they have the same derivative and the same constant term.

The two operations also define the exponential and the logarithm: the exponential is the series that is its own derivative, and the logarithm is the integral of a logarithmic derivative. The condition $g_0 = 1$ is needed so that $G'/G$ exists and so that $\ln G$ has constant term $0$; for $G = z$ the quotient $G'/G = 1/z$ is not a series.

**Definition P3.2.11 (the series $e^z$ and $\ln$).** Let $E(z) = \sum_{n \ge 0} z^n / n!$, written also $e^z$ or $\exp z$. For a series $G$ with $g_0 = 1$ let $\ln G = \int (G'/G)$. In particular $\ln \frac{1}{1 - z} = \sum_{n \ge 1} z^n / n$.

Lean: `PowerSeries.exp`, with `TAOCP.S1_2_9.eq22`; the series of $\ln\frac{1}{1-z}$ is `TAOCP.S1_2_9.lnInvOneSub`, with `TAOCP.S1_2_9.eq17` (proved in the Lean project). Mathlib has no logarithm of a general series, so `ln G` has no statement.

These definitions deserve their names because they obey the laws of the real functions.

**Theorem P3.2.12 (properties).**

1. $E' = E$, and $E$ is the only series with $E' = E$ and constant term $1$.
2. $E(az) E(bz) = E((a+b)z)$ for all numbers $a$, $b$. In particular $E(z) E(-z) = 1$.
3. $\ln(GH) = \ln G + \ln H$ for series with constant term $1$.
4. $\ln (1 + z) = \sum_{n \ge 1} (-1)^{n+1} z^n / n$.

Lean: `TAOCP.S1_2_9.eq22` for $E$, `TAOCP.S1_2_9.eq24` for $\ln(1+z)$ (proved in the Lean project).

**Example P3.2.13.** Rule 2 with $a = 1$, $b = 1$ gives $E(z)^2 = E(2z) = \sum 2^n z^n/n!$. The coefficient of $z^2$ in $E(z)^2$ is $\frac12 + 1 + \frac12 = 2$, which is $2^2/2!$.

**Example P3.2.14.** Rule 3 with $G = H = 1/(1-z)$ gives $\ln \frac{1}{(1-z)^2} = 2 \sum z^n/n$. With $G = 1 - z^2$ and $H = 1/(1-z)$ it gives $\ln(1 + z) = \ln(1 - z^2) + \ln \frac{1}{1-z}$, and the coefficient of $z^n$ is $-\frac{[2 \mid n]}{n/2} + \frac1n$. For $n$ odd it is $1/n$, and for $n$ even it is $\frac1n - \frac2n = -\frac1n$, which agrees with rule 4.

The logarithm $L = \ln\frac1{1-z}$ has the coefficients $1/n$, so it leads to the harmonic numbers $H_n = 1 + \frac12 + \cdots + \frac1n$, and dividing it by powers of $1-z$ leads to weighted sums of them.

**Theorem P3.2.15 (harmonic numbers).** Let $L(z) = \ln \frac{1}{1-z}$. Then for each integer $m \ge 0$
$$\frac{L(z)}{(1 - z)^{m+1}} = \sum_{n \ge 0} \binom{n + m}{m} \bigl(H_{n+m} - H_m\bigr) z^n.$$
In particular, for $m = 0$, $\sum_n H_n z^n = L(z)/(1-z)$.

Lean: `TAOCP.S1_2_9.eq18` for $m = 0$ and `TAOCP.S1_2_9.eq25` (proved in the Lean project).

For $m = 0$ this is the generating function of $\langle H_n \rangle$, because division by $1 - z$ forms partial sums of the coefficients $1/n$ of $L$. The general case gives a closed form for each sum $\sum_k \binom{k}{m} H_k$.

**Example P3.2.16.** For $m = 1$ the coefficients are $(n + 1)(H_{n+1} - 1)$: the values for $n = 0, \dots, 4$ are $0, 1, \frac52, \frac{13}{3}, \frac{77}{12}$. The partial sums $\sum_{k=0}^{n} H_k$ have the same coefficients, so $\sum_{k=0}^{4} H_k = 5 (H_5 - 1) = \frac{77}{12}$, which agrees with $0 + 1 + \frac32 + \frac{11}{6} + \frac{25}{12} = \frac{77}{12}$.

**Example P3.2.17.** For $m = 2$ the values for $n = 0, \dots, 4$ are $0, 1, \frac72, \frac{47}{6}, \frac{57}{4}$, which are $\binom{n+2}{2}(H_{n+2} - \frac32)$. For $n = 2$: $6 (\frac{25}{12} - \frac32) = 6 \cdot \frac{7}{12} = \frac72$.

### Proof

Each rule of Theorem P3.2.4 is a comparison of coefficients, and only the product rule takes work: the factor $n+1$ has to be split between the two factors.

*Proof.* Rule 1 is clear from the definition. For rule 2, $[z^n](GH)' = (n+1) \sum_{i + j = n+1} a_i b_j$. In $[z^n](G'H + GH')$ the term $a_i b_j$ with $i + j = n + 1$ appears with the factor $i$ from $G'H$ (for $i \ge 1$) and the factor $j$ from $GH'$ (for $j \ge 1$), so the total factor is $i + j = n + 1$, also for $i = 0$ or $j = 0$. Rule 3 follows from rule 2 by induction on $k$: $(G^{k+1})' = (G^k G)' = k G^{k-1}G' G + G^k G' = (k+1) G^k G'$. For rule 4, differentiate $G \cdot (1/G) = 1$: $G'(1/G) + G (1/G)' = 0$, and solve for $(1/G)'$. The quotient rule follows from rule 2. For rule 5, $G' = 0$ means $(n+1) a_{n+1} = 0$ for all $n$, so $a_n = 0$ for $n \ge 1$. For rule 6, $z G' = \sum (n+1) a_{n+1} z^{n+1} = \sum n a_n z^n$. $\square$

The fundamental theorem, Theorem P3.2.10, is a direct computation.

*Proof.* $(\int G)' = \sum_{n \ge 1} n \cdot \frac{a_{n-1}}{n} z^{n-1} = \sum a_{n-1} z^{n-1} = G$. And $\int G'$ has the coefficient $\frac{n a_n}{n} = a_n$ at $z^n$ for $n \ge 1$ and $0$ at $z^0$. $\square$

Theorem P3.2.12 uses a different idea for each rule. Rule 1 is a recurrence for the coefficients, rule 2 is the binomial theorem, and rule 3 is the method of the fundamental theorem: show that a difference has derivative $0$ and constant term $0$.

*Proof.* Rule 1: $E'$ has the coefficient $(n + 1)/(n+1)! = 1/n!$, so $E' = E$. If $F' = F$ with $f_0 = 1$, then $(n+1) f_{n+1} = f_n$ for all $n$, so $f_n = 1/n!$ by induction. Rule 2: the coefficient of $z^n$ in $E(az)E(bz)$ is $\sum_{k} \frac{a^k}{k!} \frac{b^{n-k}}{(n-k)!} = \frac{1}{n!} \sum_k \binom{n}{k} a^k b^{n-k} = \frac{(a+b)^n}{n!}$ by the binomial theorem. With $b = -a$ and $a = 1$, $E(z)E(-z) = E(0) = 1$. Rule 3: let $K = \ln G + \ln H - \ln(GH)$. By the fundamental theorem $K' = G'/G + H'/H - (G'H + GH')/(GH) = 0$. The constant term of $K$ is $0$, so $K = 0$ by rule 5. Rule 4: $(1 + z)'/(1 + z) = 1/(1+z) = \sum (-z)^n$, and the integral has the coefficient $(-1)^{n-1}/n$. $\square$

Division by $1-z$ forms a partial sum, so induction on $m$ reduces the theorem to one identity about a sum, and that identity is proved by induction on $n$ after subtracting consecutive cases.

*Proof.* Let $c_m(n)$ be the coefficient of $z^n$ in $L(z) (1-z)^{-m-1}$. For $m = 0$ the series $L$ has the coefficients $1/k$ for $k \ge 1$, and division by $1 - z$ makes the partial sums, so $c_0(n) = H_n = \binom{n}{0}(H_n - H_0)$. Let $m \ge 1$. Division by $1-z$ is a partial sum, so $c_m(n) = \sum_{k=0}^{n} c_{m-1}(k)$. By induction on $m$ the claim for $m - 1$ says $c_{m-1}(k) = \binom{k + m - 1}{m - 1} (H_{k + m - 1} - H_{m-1})$. It is enough to prove by induction on $n$ that
$$\sum_{k=0}^{n} \binom{k + m - 1}{m - 1} \bigl(H_{k+m-1} - H_{m-1}\bigr) = \binom{n + m}{m} \bigl(H_{n+m} - H_m\bigr).$$
For $n = 0$ both sides are $0$, since $H_{m-1} - H_{m-1} = 0$ and $H_m - H_m = 0$. For the step, subtract the formula for $n - 1$. The difference of the right sides is $\binom{n+m}{m}(H_{n+m} - H_m) - \binom{n+m-1}{m}(H_{n+m-1} - H_m)$. With $\binom{n+m}{m} = \binom{n+m-1}{m} + \binom{n+m-1}{m-1}$ and $H_{n+m} = H_{n+m-1} + \frac{1}{n+m}$ it equals $\binom{n+m-1}{m-1}(H_{n+m-1} - H_m) + \frac{1}{n+m}\Bigl(\binom{n+m-1}{m} + \binom{n+m-1}{m-1}\Bigr)$. The bracket is $\binom{n+m}{m}$, and $\frac{1}{n+m}\binom{n+m}{m} = \frac{1}{m}\binom{n+m-1}{m-1}$. So the difference is $\binom{n+m-1}{m-1}\bigl(H_{n+m-1} - H_m + \frac1m\bigr) = \binom{n+m-1}{m-1}(H_{n+m-1} - H_{m-1})$, which is the term $k = n$ of the sum on the left. $\square$

### Examples

**Example P3.2.18 (the sum $\sum k H_k$).** The series $\sum H_n z^n = L/(1-z)$ has, by rule 6, the series $z \,(L/(1-z))' = z\bigl(1/(1-z)^2 + L/(1-z)^2\bigr)$ for $\langle n H_n \rangle$. The coefficient of $z^n$ in $z/(1-z)^2$ is $n$ and in $z L/(1-z)^2$ it is $c_1(n-1) = n (H_n - 1)$. So $n H_n = n + n(H_n - 1)$, which is true, and the computation is a check of the formula for $m = 1$. The values of $n H_n$ for $n = 1, \dots, 5$ are $1, 3, \frac{11}{2}, \frac{25}{3}, \frac{137}{12}$.

**Example P3.2.19 (the series $L^2/2$).** Differentiate: $(L^2/2)' = L L' = L/(1-z)$, whose coefficient of $z^{n}$ is $H_n$. So $L^2/2$ has the coefficient $H_{n-1}/n$ at $z^n$ for $n \ge 1$. The values for $n = 2, 3, 4, 5$ are $\frac12, \frac12, \frac{11}{24}, \frac{5}{12}$. A direct expansion of $L^2/2 = \frac12 (z + z^2/2 + z^3/3 + \cdots)^2$ gives $z^2/2 + z^3/2 + \tfrac{11}{24} z^4 + \cdots$.

**Example P3.2.20 (the logarithm of $1 + z + z^2$).** A product turns the logarithm into a difference. Since $(1 - z)(1 + z + z^2) = 1 - z^3$, rule 3 gives $\ln(1 + z + z^2) = \ln \frac{1}{1 - z} - \ln \frac{1}{1 - z^3}$. The first series has the coefficient $1/n$, and the second has $1/(n/3)$ at the multiples of $3$. So the coefficients for $n = 1, \dots, 6$ are $1, \frac12, \frac13 - 1 = -\frac23, \frac14, \frac15, \frac16 - \frac12 = -\frac13$.

**Example P3.2.21 (a power of the exponential).** By property 2 used twice, $E(z)^3 = E(3z) = \sum 3^n z^n/n!$. The coefficient of $z^2$ in $E(z)^3$ is $3 \cdot \frac12 + 3 \cdot 1 = \frac92$, which is $3^2/2!$. The first coefficients of $E(3z)$ are $1, 3, \frac92, \frac92, \frac{27}{8}$.

### Exercises

Exercises 1, 2 and 3 are short and test the rules of the derivative and of $E$. Exercises 4 and 5 are for the integral and the logarithm, and Exercises 6 and 9 use the harmonic series to evaluate sums. Exercise 7 applies the quotient rule to the Fibonacci series, and Exercise 8 carries Example P3.2.20 to every coefficient.

1. [M12] Find the generating functions of $\langle n 2^n \rangle$ and $\langle n^2 2^n \rangle$, and check three coefficients of each.
2. [M15] Prove rule 3 of the derivative, $(G^k)' = k G^{k-1} G'$, by induction on $k$, and use it to find the derivative of $(1 + z)^5$.
3. [M15] Prove that $E(z) E(-z) = 1$ in two ways: by the rule for $E(az)E(bz)$, and by showing that the derivative of $E(z)E(-z)$ is $0$.
4. [M18] Find the series $\int \frac{1}{1 - z}$ and the generating function of $\langle 1/(n+1) \rangle$, as a quotient with $L(z)$.
5. [M20] Find the sequence with the generating function $L(z)^2$ and compute its first five terms.
6. [M20] Use the generating function of $\langle H_n \rangle$ to find the generating function of $\langle n H_n \rangle$. Give the closed form of $\sum_{k=0}^{n} k H_k$ for $n \le 5$ from the series.
7. [M22] Prove the quotient rule $(H/G)' = (H' G - H G')/G^2$ and use it to find the derivative of $z/(1 - z - z^2)$. Read the coefficients as a statement about the Fibonacci numbers.
8. [M22] Compute the first six coefficients of $\ln(1 + z + z^2)$, and show that the coefficient of $z^n$ is $\frac1n$ if $3 \nmid n$ and $-\frac2n$ if $3 \mid n$.
9. [M25] Derive the formula $\sum_{k=0}^{n} H_k = (n+1) H_{n+1} - (n+1)$ from the generating function with $m = 1$, and check it for $n = 4$.

### Lean

Mathlib has the derivative of a power series, which is a derivation, and the exponential series. The project adds the integral and its relation to the derivative, the series of $\ln\frac1{1-z}$ and of $\ln(1+z)$, and the generating functions of the harmonic numbers. The law $E(az)E(bz)=E((a+b)z)$ has no statement of its own, and, since Mathlib has no logarithm of a general series, the rule $\ln(GH)=\ln G+\ln H$ is not stated in Lean either.

### Notes and history

TAOCP states the derivative and the integral as operation E, eqs. 1.2.9(14) and 1.2.9(15), and the series of the logarithm and of the exponential in eqs. 1.2.9(17), 1.2.9(22) and 1.2.9(24). The generating functions of the harmonic numbers are eqs. 1.2.9(18) and 1.2.9(25). The last formula of this section is proved here by partial sums and induction on $m$.

Defining the derivative without a limit is standard for formal series, and Lean does the same.
