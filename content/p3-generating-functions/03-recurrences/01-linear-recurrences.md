---
title: Linear recurrences with constant coefficients
sources: [GKP94, Knu97]
reads_with: [GKP94:7.1, GKP94:7.3]
requires: [P2.10, P3.1, P3.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Linear recurrences with constant coefficients

### Statement

A closed formula for $F_n$ would save computing all the earlier Fibonacci numbers, and generating functions give one for every recurrence of the following kind.

**Definition P3.3.1 (linear recurrence).** A sequence $\langle a_n \rangle$ satisfies a *linear recurrence of order $d$ with constant coefficients* $c_1, \dots, c_d$, with $c_d \ne 0$, if
$$a_n = c_1 a_{n-1} + c_2 a_{n-2} + \cdots + c_d a_{n-d} \quad \text{for all } n \ge d.$$
The polynomial $Q(z) = 1 - c_1 z - c_2 z^2 - \cdots - c_d z^d$ is the *denominator* of the recurrence.

Lean: no statement in the project (not yet stated).

**Example P3.3.2.** The Fibonacci numbers have $d = 2$, $c_1 = c_2 = 1$ and $Q = 1 - z - z^2$.

**Example P3.3.3.** The recurrence $a_n = 3a_{n-1} - 2a_{n-2}$ with $a_0 = 0$ and $a_1 = 1$ has $d = 2$, $c_1 = 3$, $c_2 = -2$, $Q = 1 - 3z + 2z^2 = (1-z)(1-2z)$. Its terms are $0, 1, 3, 7, 15, 31$.

The polynomial $Q$ will turn out to be the denominator of the generating function as well, and to say so the generating functions in question need a name.

**Definition P3.3.4 (rational series).** A series is *rational* if it is $P(z)/Q(z)$ for polynomials $P$ and $Q$ with $Q(0) \ne 0$.

**Example P3.3.5.** $1/(1-z)^2$ and $(2 - z)/(1 - z - z^2)$ are rational. The series $e^z$ is not (Exercise 6).

**Example P3.3.6.** The series $1 + z + 2z^2 + 3z^3 + 5z^4 + \cdots$ of the Fibonacci numbers, shifted by one place, is $1/(1 - z - z^2)$, which is rational.

A linear recurrence and a rational series describe the same sequences.

**Theorem A (the rational generating function).** Let $Q$ be a polynomial of degree $d$ with $Q(0) = 1$. A series $A(z) = \sum a_n z^n$ satisfies $Q(z) A(z) = P(z)$ for a polynomial $P$ of degree less than $d$ if and only if $\langle a_n \rangle$ satisfies the recurrence with the denominator $Q$ for all $n \ge d$. In this case
$$P(z) = \sum_{n=0}^{d-1} \Bigl(a_n - \sum_{k=1}^{n} c_k a_{n-k}\Bigr) z^n.$$

Lean: no statement in the project (not yet stated).

So the first $d$ terms together with the recurrence carry exactly the information of one rational function, and the numerator $P$ is where the first terms are stored. If the recurrence of order $1$, $a_n = a_{n-1}$, holds only for $n \ge 2$, then $0, 1, 1, 1, \ldots$ has $A = z/(1-z)$, and $(1-z)A = z$ has degree $1$, not less than $d = 1$. In general, a recurrence that holds only from a later index $n_0 > d$ gives a numerator of higher degree, and the series is still rational.

**Example P3.3.7.** For $a_n = 3a_{n-1} - 2a_{n-2}$ with $a_0 = 0$, $a_1 = 1$: $P = a_0 + (a_1 - 3a_0) z = z$. So $A = z/((1-z)(1-2z))$. The coefficients are $0, 1, 3, 7, 15, 31$.

**Example P3.3.8.** For the Fibonacci numbers with $F_0 = 0$, $F_1 = 1$: $P = z$ and $A = z/(1 - z - z^2)$. Keeping the recurrence and changing the initial terms to $a_0 = 2$, $a_1 = 1$ changes only the numerator: $P = 2 + (1 - 2)z = 2 - z$, and $A = (2-z)/(1-z-z^2)$ is the generating function of the Lucas numbers $2, 1, 3, 4, 7, 11, 18, 29$.

Partial fractions turn the quotient into a formula for $a_n$, because $1/(1-rz)$ has the coefficients $r^n$.

**Theorem B (partial fractions).** Let $P$ and $Q$ be polynomials with $\deg P < \deg Q = d$, and $Q(0) = 1$. Let $Q(z) = \prod_{i=1}^{s} (1 - r_i z)^{m_i}$ with distinct nonzero complex numbers $r_i$ (this is the factorization of $Q$ over $\mathbb{C}$, and $\sum m_i = d$). Then there are polynomials $p_i$ with $\deg p_i < m_i$ such that the coefficients $a_n$ of $P/Q$ satisfy
$$a_n = \sum_{i=1}^{s} p_i(n)\, r_i^{\,n} \quad \text{for all } n \ge 0.$$
If all $m_i = 1$, then $a_n = \sum_i A_i r_i^n$ with $A_i = \dfrac{P(1/r_i)}{\prod_{j \ne i} (1 - r_j / r_i)}$.

Lean: no statement in the project (not yet stated).

The numbers $r_i$ are the roots of the *characteristic polynomial* $z^d - c_1 z^{d-1} - \cdots - c_d = z^d Q(1/z)$. A simple root $r$ contributes a constant multiple of $r^n$, a double root contributes $(\alpha + \beta n) r^n$, and so on; the constants are fixed by the first $d$ terms. The hypothesis $\deg P < \deg Q$ is needed for the formula to hold from $n = 0$. The series $1/(1-z) + z = (1 + z - z^2)/(1 - z)$, with $\deg P = 2$, has the coefficients $1, 2, 1, 1, \ldots$, which no constant $p_1$ gives: the polynomial part $z$ spoils the term $n = 1$.

**Example P3.3.9.** For $A = z/((1-z)(1-2z))$ the roots are $r_1 = 1$, $r_2 = 2$. Partial fractions give $A = \frac{1}{1-2z} - \frac{1}{1-z}$, so $a_n = 2^n - 1$. This agrees with the terms $0, 1, 3, 7, 15, 31$.

**Example P3.3.10.** A repeated root shows where the factor $n$ comes from. For $A = (1 - 6z)/(1 - 3z)^2$ the root $3$ is double. Write $A = \frac{2}{1-3z} - \frac{1}{(1-3z)^2}$. The coefficient of $z^n$ in $(1-3z)^{-2}$ is $(n+1)3^n$. So $a_n = (2 - n - 1) 3^n = (1 - n) 3^n$, with the terms $1, 0, -9, -54, -243$.

The best known case is the denominator $1 - z - z^2$.

**Theorem C (Binet's formula).** Let $\varphi = \frac{1 + \sqrt5}{2}$ and $\psi = \frac{1 - \sqrt5}{2}$. Then $F_n = (\varphi^n - \psi^n)/\sqrt5$ and $L_n = \varphi^n + \psi^n$, where $L_n$ is the Lucas number. Also $F_n$ is the integer nearest to $\varphi^n/\sqrt5$.

Lean: Mathlib has `Real.coe_fib_eq` for the first formula, with `Real.goldenRatio` and `Real.goldenConj` (proved in Mathlib).

This is the formula of TAOCP Section 1.2.8. The numbers $\varphi$ and $\psi$ are the roots of $x^2 - x - 1$, and $1 - z - z^2 = (1 - \varphi z)(1 - \psi z)$. Because $|\psi| < 1$, the term $\psi^n/\sqrt5$ is small, so $F_n$ is close to $\varphi^n/\sqrt5$.

**Example P3.3.11.** $F_{10} = 55$ and $\varphi^{10}/\sqrt5 = 55.0036\ldots$, so rounding recovers $F_{10}$. For the Lucas numbers, $L_5 = \varphi^5 + \psi^5 = 11$.

**Example P3.3.12.** The method is not special to $\varphi$. The *Pell numbers* $0, 1, 2, 5, 12, 29, 70$ satisfy $p_n = 2p_{n-1} + p_{n-2}$. The denominator is $1 - 2z - z^2 = (1 - (1 + \sqrt2) z)(1 - (1 - \sqrt2) z)$, and Theorem B gives $p_n = \frac{(1+\sqrt2)^n - (1 - \sqrt2)^n}{2\sqrt2}$. For $n = 5$: $(1+\sqrt2)^5 = 41 + 29\sqrt2$, $(1-\sqrt2)^5 = 41 - 29\sqrt2$, and the quotient is $58\sqrt2/(2\sqrt2) = 29$.

The recurrences of the analysis of algorithms often carry an extra term on the right, and a running sum $s_n = s_{n-1} + a_n$ is one of them; the next theorem covers both.

**Theorem D (sums and forcing terms).** If $\langle a_n \rangle$ has the rational generating function $P/Q$, then the sequence of partial sums $\sum_{k \le n} a_k$ has the generating function $P/(Q (1-z))$. If $a_n = c_1 a_{n-1} + \cdots + c_d a_{n-d} + g_n$ for $n \ge d$, where $G(z) = \sum g_n z^n$ is rational, then $A$ is rational.

Lean: no statement in the project (not yet stated).

A forcing term $g_n$ with a rational generating function (a polynomial in $n$, a power $\beta^n$, or a product of the two) keeps $A$ rational, and $Q$ times the denominator of $G$ serves as a denominator of $A$.

**Example P3.3.13.** $a_n = 2a_{n-1} + n$ with $a_0 = 0$. For $n \ge 1$ multiply by $z^n$ and sum: $A = 2zA + z/(1-z)^2$. So $A = z/((1-z)^2(1-2z))$. Partial fractions give $A = \frac{2}{1-2z} - \frac{1}{1-z} - \frac{1}{(1-z)^2}$, so $a_n = 2 \cdot 2^n - 1 - (n+1) = 2^{n+1} - n - 2$. Check: $0, 1, 4, 11, 26, 57$, and $2 \cdot 11 + 4 = 26$.

**Example P3.3.14.** The sum of the first $n+1$ Fibonacci numbers has the generating function $z/((1-z)(1 - z - z^2))$. The coefficients are $0, 1, 2, 4, 7, 12, 20, 33$, and they equal $F_{n+2} - 1$. Exercise 9 asks for the proof.

### Proof

Theorem A is a comparison of coefficients. The recurrence says that the coefficient of $z^n$ in $QA$ vanishes for every $n \ge d$. Write $Q = 1 - c_1 z - \cdots - c_d z^d$. The coefficient of $z^n$ in $QA$ is $a_n - \sum_{k=1}^{\min(n,d)} c_k a_{n-k}$. This is $0$ for all $n \ge d$, that is, $QA$ is a polynomial of degree less than $d$, if and only if the recurrence holds, and the coefficients of that polynomial, for $n < d$, are the ones in the formula. $\square$

For Theorem B the idea is to split $P/Q$ into one fraction per factor of $Q$, and then to expand each fraction by the binomial series. The splitting rests on a lemma. **Lemma.** Let $U$ and $V$ be polynomials with no common root, with $U(0) = V(0) = 1$, and let $\deg P < \deg U + \deg V$. Then $P/(UV) = P_1/U + P_2/V$ with $\deg P_1 < \deg U$ and $\deg P_2 < \deg V$. To prove the lemma, note that polynomials with no common root have no common factor. By the algorithm of Euclid there are polynomials $a$ and $b$ with $aU + bV = 1$. Then $P = PaU + PbV$, so $P/(UV) = Pa/V + Pb/U$. Divide $Pa$ by $V$: $Pa = qV + P_2$ with $\deg P_2 < \deg V$. Then $P/(UV) = P_2/V + (q + Pb/U) = P_2/V + P_1/U$ with $P_1 = qU + Pb$. From $P_1 V = P - P_2 U$ and $\deg(P - P_2 U) < \deg U + \deg V$ this gives $\deg P_1 < \deg U$. $\square$

Repeating the lemma, by induction on the number $s$ of factors, $P/Q = \sum_i P_i/(1 - r_i z)^{m_i}$ with $\deg P_i < m_i$.

It remains to expand one term $P_i/(1 - rz)^m$ with $\deg P_i < m$. Write $P_i$ as a combination of $(1 - rz)^j$ with $0 \le j < m$: the polynomials $(1-rz)^j$ have the degrees $0, \dots, m-1$, so they form a basis of the polynomials of degree less than $m$. Then $P_i/(1-rz)^m = \sum_j \gamma_j (1 - rz)^{-(m-j)}$. The coefficient of $z^n$ in $(1 - rz)^{-t}$ is $\binom{n + t - 1}{t - 1} r^n$, a polynomial in $n$ of degree $t - 1 < m$, times $r^n$. The sum over $j$ and $i$ is the formula. For $m_i = 1$ for all $i$, multiply $P/Q = \sum_j A_j/(1 - r_j z)$ by $1 - r_i z$ and set $z = 1/r_i$: this gives $A_i = P(1/r_i)/\prod_{j \ne i}(1 - r_j/r_i)$. $\square$

Theorem C is Theorem B applied to the two Fibonacci-type numerators. The polynomial $1 - z - z^2$ equals $(1 - \varphi z)(1 - \psi z)$ since $\varphi + \psi = 1$ and $\varphi\psi = -1$. For $A = z/(1-z-z^2)$ the formula of Theorem B gives $A_1 = P(1/\varphi)/(1 - \psi/\varphi) = (1/\varphi)/((\varphi - \psi)/\varphi) = 1/\sqrt5$ and likewise $A_2 = -1/\sqrt5$, because $\varphi - \psi = \sqrt5$. So $F_n = (\varphi^n - \psi^n)/\sqrt5$. The same method for $(2 - z)/(1-z-z^2)$ gives $L_n = \varphi^n + \psi^n$. For the rounding, $|\psi| = 0.618\ldots < 1$, so $|\psi^n/\sqrt5| \le 1/\sqrt5 < \frac12$ for $n \ge 0$, and $F_n$ differs from $\varphi^n/\sqrt5$ by less than $\frac12$. So $F_n$ is the integer nearest to $\varphi^n/\sqrt5$. $\square$

For Theorem D, division by $1 - z$ forms partial sums, by rule 5 of Theorem P3.1.27, and a forcing term only adds a known series to the equation. For the latter, multiply the recurrence by $z^n$ and sum over $n \ge d$. The left side is $A$ minus a polynomial, the sum of the terms with $c_k$ is $\sum_k c_k z^k A$ minus a polynomial, and the last one is $G$ minus a polynomial. So $QA = G + $ a polynomial, and $A = (G + \text{polynomial})/Q$ is rational. $\square$

### Examples

Counting problems produce linear recurrences by a case split on the end of the object.

**Example P3.3.15 (strings without three zeros in a row).** Let $t_n$ be the number of strings of $n$ bits with no three consecutive zeros. A string of length $n \ge 3$ ends with $1$, with $10$ or with $100$, and the part before is a good string of length $n-1$, $n-2$ or $n-3$. So $t_n = t_{n-1} + t_{n-2} + t_{n-3}$ for $n \ge 3$, with $t_0 = 1$, $t_1 = 2$, $t_2 = 4$. By Theorem A the numerator is $1 + (2 - 1) z + (4 - 2 - 1) z^2 = 1 + z + z^2$. So $\sum t_n z^n = (1 + z + z^2)/(1 - z - z^2 - z^3)$, and the terms are $1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504$. Listing all the strings, for every $n \le 10$, gives the same counts.

**Example P3.3.16 (compositions into odd parts).** A composition of $n$ into odd parts is a sequence of odd numbers with sum $n$. One part has the generating function $z + z^3 + z^5 + \cdots = z/(1 - z^2)$. By the sequence construction of Section 1.3, the generating function is $\frac{1}{1 - z/(1-z^2)} = \frac{1 - z^2}{1 - z - z^2}$. The coefficients are $1, 1, 1, 2, 3, 5, 8, 13, 21$, so the number is $F_n$ for $n \ge 1$.

**Example P3.3.17 (a rational series with a cancellation).** The recurrence $a_n = 5a_{n-1} - 6a_{n-2}$ with $a_0 = 1$, $a_1 = 2$ has $P = 1 + (2 - 5) z = 1 - 3z$ and $Q = (1 - 2z)(1 - 3z)$. The factor $1 - 3z$ cancels, $A = 1/(1 - 2z)$, and $a_n = 2^n$. The recurrence has order $2$, but the sequence also satisfies a recurrence of order $1$, because these initial terms hide the root $3$. With $a_1 = 5$ instead, $P = 1$, $A = \frac{3}{1 - 3z} - \frac{2}{1 - 2z}$ and $a_n = 3^{n+1} - 2^{n+1}$, with the terms $1, 5, 19, 65, 211$. So the closed form uses only the roots that survive the cancellation.

### Exercises

Exercises 1 to 5 apply Theorems A to C, with a repeated root in Exercise 5. Exercise 6 asks for a proof that a series is not rational, 7 to 9 go with the examples and Theorem D, and 10 carries Binet's argument over to the Pell numbers.

1. [M12] Solve $a_n = 5a_{n-1} - 6a_{n-2}$ with $a_0 = 1$, $a_1 = 5$, and check $a_4 = 211$.
2. [M15] Find the coefficients of $1/((1-z)(1-z^2))$ and a recurrence of order $3$ for them.
3. [M20] Find the closed form of the Pell numbers by partial fractions, and check $p_6 = 70$.
4. [M20] Prove that $L_n = F_{n-1} + F_{n+1}$ for $n \ge 1$ with the generating functions, and check $L_5 = 11$.
5. [M22] Solve $a_n = 6a_{n-1} - 9a_{n-2}$ with $a_0 = 1$, $a_1 = 0$, and check $a_3$ by the recurrence.
6. [M25] Prove that $e^z$ is not a rational series.
7. [M22] Find $t_n$ for $n \le 6$ by the recurrence of the strings without three zeros in a row, and check $t_4 = 13$ by listing the strings that are not allowed.
8. [M25] Solve $a_n = 2a_{n-1} + n$ with $a_0 = 0$ and find $a_6$ by the closed form and by the recurrence.
9. [M25] Prove that $\sum_{k=0}^{n} F_k = F_{n+2} - 1$ with Theorem D.
10. [M28] Let $q_n = (1+\sqrt2)^n + (1-\sqrt2)^n$. Prove that $q_n$ is an integer with $q_n = 2q_{n-1} + q_{n-2}$, and that $q_n$ is the integer nearest to $(1+\sqrt2)^n$ for $n \ge 1$. Check $q_5 = 82$.

### Lean

Mathlib proves Binet's formula over the reals, and the project proves the identity $1 + \varphi = \varphi^2$ behind it. Partial fractions and rational series are not stated in Lean.

### Notes and history

TAOCP Section 1.2.8 gives the generating function of the Fibonacci numbers and the closed form of Theorem C, and Section 1.2.9 uses the method of this section for the recurrences of the analysis of algorithms. The name of the characteristic polynomial comes from the theory of linear difference equations, where the sequences $r^n$ play the role of the exponential solutions of a differential equation.

The method has a limit. A recurrence with constant coefficients that is not linear, such as $a_n = a_{n-1}^2 + 1$, has no rational generating function, and the sequence grows like a double exponential. Section 3.3 treats the recurrences where the terms are multiplied by each other in a convolution.
