---
title: Recurrences with polynomial coefficients
sources: [GKP94, Knu97]
reads_with: [GKP94:7.3, GKP94:7.4]
requires: [P2.6, P2.9, P3.1, P3.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Recurrences with polynomial coefficients

### Statement

The recurrence $(n+1)a_{n+1} = 2(2n+1)a_n$ for $\binom{2n}{n}$ has coefficients that depend on $n$, so partial fractions no longer apply. But multiplying the coefficient of $z^n$ by $n$ is differentiation followed by multiplication by $z$, so a recurrence with polynomial coefficients becomes a differential equation for the generating function.

**Definition P3.3.18 (polynomial coefficients).** A recurrence has *polynomial coefficients* if it has the form
$$p_0(n)\, a_{n+d} + p_1(n)\, a_{n+d-1} + \cdots + p_d(n)\, a_n = g_n \quad (n \ge 0)$$
for polynomials $p_0, \dots, p_d$ in $n$ and a given sequence $g_n$.

Lean: no statement in the project (not yet stated).

**Example P3.3.19.** $(n+1) a_{n+1} = 2(2n+1) a_n$ has $d = 1$, $p_0 = n+1$, $p_1 = -2(2n+1)$, $g = 0$. The central binomial coefficients $a_n = \binom{2n}{n}$ satisfy it, since $\binom{2n+2}{n+1} = \frac{2(2n+1)}{n+1}\binom{2n}{n}$.

**Example P3.3.20.** $n D_{n-1} + (-1)^n = D_n$, the recurrence of the number of derangements, has the coefficient $n$ in front of $D_{n-1}$.

To turn such a recurrence into an equation, each operation on the index needs its counterpart for the series.

**Theorem A (the dictionary).** Let $A(z) = \sum a_n z^n$. Then, as series in $z$:

1. $\sum_{n \ge 0} n a_n z^n = z A'$, and more generally $\sum_{n \ge 0} q(n) a_n z^n = q(\theta) A$ for each polynomial $q$, where $\theta = z \frac{d}{dz}$.
2. $\sum_{n \ge 0} a_{n+1} z^n = (A - a_0)/z$.
3. $\sum_{n \ge 1} a_{n-1} z^n = z A$.
4. $\sum_{n \ge 0} (n+1) a_{n+1} z^n = A'$.

Lean: no statement in the project (not yet stated).

Rule 1 turns a factor $n$ into the operator $\theta$, and rules 2 and 3 turn a shift of the index into a division or multiplication by $z$. So a recurrence with polynomial coefficients becomes a differential equation with polynomial coefficients for $A$.

**Example P3.3.21.** The sequence $a_n = n$ has $A = z/(1-z)^2$ and $\theta A = z\bigl(\frac{1}{(1-z)^2} + \frac{2z}{(1-z)^3}\bigr) = \frac{z(1+z)}{(1-z)^3}$, the generating function of $n^2$.

**Example P3.3.22.** For $a_n = 2^n$ the rule 2 gives $(A - 1)/z = \frac{1}{z}\bigl(\frac{1}{1-2z} - 1\bigr) = \frac{2}{1-2z}$, the generating function of $2^{n+1}$.

A differential equation has many solutions in general; here the first coefficient settles which one is wanted.

**Theorem B (uniqueness).** Let $p$, $q$, $r$ be polynomials with $p(0) \ne 0$ and let $\alpha$ be a number. The differential equation $p(z) A' = q(z) A + r(z)$ has exactly one series solution with $a_0 = \alpha$.

Lean: no statement in the project (not yet stated).

The equation and the first term give the coefficients one by one. Hence a series that one guesses is the generating function of the recurrence as soon as it satisfies the equation and has the right $a_0$. The hypothesis $p(0) \ne 0$ cannot be dropped. The equation $zA' = A$ has $p = z$, and its coefficients satisfy $n a_n = a_n$, so $a_n = 0$ for $n \ne 1$: every series $\alpha z$ is a solution with $a_0 = 0$, and there is none with $a_0 = 1$.

**Example P3.3.23.** $(1 - 4z) A' = 2A$ has $p(0) = 1$. With $a_0 = 1$ the coefficient of $z^{n-1}$ gives $n a_n - 4(n-1) a_{n-1} = 2 a_{n-1}$, so $a_n = \frac{2(2n-1)}{n} a_{n-1}$. The terms are $1, 2, 6, 20, 70$, the central binomial coefficients.

**Example P3.3.24.** $A' = aA$ with $A(0) = 1$ has $p = 1$ and $q = a$. Write $A = \sum \alpha_n z^n$. The coefficient of $z^{n-1}$ gives $n \alpha_n = a \alpha_{n-1}$, so $\alpha_n = a^n/n!$. The solution is $E(az)$, so the equation $A' = aA$ characterizes the exponential.

The dictionary and uniqueness together give a routine.

**The method of four steps.** To solve a recurrence with polynomial coefficients:

1. Write the recurrence for all $n \ge 0$, with $a_n = 0$ for $n < 0$ and with a forcing term that corrects the boundary.
2. Multiply by $z^n$ and sum over $n$.
3. Use Theorem A to turn each sum into $A$ or its derivative. The result is a differential equation.
4. Solve the equation, and read the coefficients.

The harmonic numbers give a recurrence with polynomial coefficients once the denominator $n$ is cleared.

**Example P3.3.25.** The harmonic numbers satisfy $H_n = H_{n-1} + 1/n$ for $n \ge 1$, with $H_0 = 0$. Step 1: $n H_n - n H_{n-1} = 1$ for $n \ge 1$. Steps 2 and 3: $\sum n H_n z^n = z A'$ and $\sum n H_{n-1} z^n = z (zA)' = zA + z^2 A'$ by Theorem A, and the right side is $z/(1-z)$. So $z A' - zA - z^2 A' = z/(1-z)$, which gives $(1 - z)A' - A = 1/(1-z)$. Step 4: the series $A = L(z)/(1-z)$ with $L = \ln\frac{1}{1-z}$ solves it, since $A' = \frac{1 + L}{(1-z)^2}$ and $(1-z)A' - A = \frac{1 + L}{1-z} - \frac{L}{1-z} = \frac{1}{1-z}$. By Theorem B, it is the generating function of $H_n$, as Section 2.1 found.

**Example P3.3.26.** A guessed solution can also be a power of a known series. The numbers $b_n = (2n+1)\binom{2n}{n}$ satisfy $(n+1)b_{n+1} = 2(2n+3) b_n$, because $\frac{(2n+3)\binom{2n+2}{n+1}}{(2n+1)\binom{2n}{n}} = \frac{2(2n+3)}{n+1}$. The dictionary gives $B' = 4zB' + 6B$, that is $(1 - 4z)B' = 6B$. The series $S^3$ solves it, where $S$ is the series of Section 2.3: $(S^3)' = 3S^2 S' = 6S^3/(1-4z)$. So $B = S^3$. The first terms $1, 6, 30, 140, 630$ are $(2n+1)\binom{2n}{n}$: for example $5 \cdot 6 = 30$ and $7 \cdot 20 = 140$.

### Proof

Theorem A is bookkeeping on the index of a power. Rule 1 is rule 6 of the derivative in Section 2.1: $z A' = \sum_{n} n a_n z^n$. Apply it again: $\theta^2 A$ has the coefficient $n^2 a_n$, and in general $\theta^k A$ has $n^k a_n$. So $q(\theta) A$ has $q(n) a_n$ for each polynomial $q$. Rule 2: $A - a_0 = \sum_{n \ge 1} a_n z^n = z \sum_{n \ge 0} a_{n+1} z^n$. Rule 3: $zA = \sum a_n z^{n+1}$. Rule 4 is the definition of the derivative. $\square$

Theorem B holds because $p(0) \ne 0$: each coefficient of the equation then involves one new unknown, the one to be found, and so the equation can be solved for the coefficients in turn. Let $p = \sum p_j z^j$, $q = \sum q_j z^j$, $r = \sum r_j z^j$. The coefficient of $z^{n-1}$ on the left is $\sum_{j=0}^{n-1} p_j (n - j) a_{n-j}$, and on the right it is $\sum_{j=0}^{n-1} q_j a_{n-1-j} + r_{n-1}$. The term of the left side with $j = 0$ is $p_0 n a_n$, and the other terms of both sides involve only $a_k$ with $k < n$. Since $p_0 \ne 0$ and $n \ge 1$, the equation gives $a_n$ from $a_0, \dots, a_{n-1}$. So $a_1, a_2, \dots$ are determined by $a_0$, and the series with these coefficients is a solution. $\square$

### Examples

The four steps recover the central binomial coefficients, sum the squares, and meet a recurrence where Theorem B does not apply.

**Example P3.3.27 (the central binomial coefficients).** Let $a_n = \binom{2n}{n}$. Step 1: $(n+1)a_{n+1} - 2(2n+1)a_n = 0$ for $n \ge 0$. Steps 2 and 3: $\sum (n+1)a_{n+1}z^n = A'$ and $\sum (4n + 2) a_n z^n = 4zA' + 2A$. So $A' = 4zA' + 2A$, that is $(1 - 4z)A' = 2A$. Step 4: the series $S$ of Section 2.3 satisfies $S' = 2S/(1-4z)$ and $S(0) = 1$, so by Theorem B it is the generating function of the recurrence, which is the sequence of $\binom{2n}{n}$. This agrees with Section 2.3, which found $S$ from the product rule.

**Example P3.3.28 (a polynomial forcing term).** Let $s_n = \sum_{k=1}^{n} k^2$. Step 1: $s_n - s_{n-1} = n^2$ for $n \ge 1$. Steps 2 and 3: $A - zA = \theta^2 \frac{1}{1-z} = \frac{z(1+z)}{(1-z)^3}$, where $\theta^2 \frac{1}{1-z}$ is the generating function of $n^2$. So $A = z(1+z)/(1-z)^4$. The coefficient of $z^n$ is $\binom{n+2}{3} + \binom{n+1}{3} = \frac{n(n+1)(2n+1)}{6}$, with the terms $0, 1, 5, 14, 30, 55, 91$.

**Example P3.3.29 (derangements).** Let $D_n = n D_{n-1} + (-1)^n$ for $n \ge 1$, with $D_0 = 1$. Then $A - 1 = z(zA)' + \bigl(\frac{1}{1+z} - 1\bigr)$, that is $z^2 A' = (1 - z) A - \frac{1}{1+z}$. The coefficient of $A'$ vanishes at $z = 0$, so Theorem B does not apply. The coefficients are still determined, but only because the coefficient of $z^n$ gives back $D_n = nD_{n-1} + (-1)^n$ (Exercise 7): the equation restates the recurrence and does not solve it. The terms $1, 0, 1, 2, 9, 44, 265$ satisfy the equation up to the order $z^6$. The generating function has no simple closed form. Chapter 4 finds the exponential generating function $e^{-z}/(1-z)$ of the same numbers.

### Exercises

Exercises 1 to 4 apply the method to simple recurrences. Exercises 5 to 8 ask for the differential equations of the Catalan numbers, of $S^2$, of the derangements and of the squared central binomial coefficients, each checked in low orders. Exercise 9 proves the law of exponents from uniqueness.

1. [M12] Find the differential equation for $a_n = 1/(n+1)$ from $(n+2)a_{n+1} = (n+1)a_n$, and check that $L(z)/z$ satisfies it to the order $z^4$.
2. [M15] Solve $(n+1)a_{n+1} = (n+2)a_n$ with $a_0 = 1$ by the differential equation.
3. [M20] Prove that $s_n = \sum_{k=1}^{n} k^2$ has the generating function $z(1+z)/(1-z)^4$, and check $s_5 = 55$.
4. [M20] Find the generating function of $u_n = \binom{2n}{n}/4^n$ from the recurrence $2(n+1)u_{n+1} = (2n+1)u_n$, and check $u_3 = \frac{5}{16}$.
5. [M24] Find the recurrence and the differential equation for the Catalan numbers $C_n = \binom{2n}{n}/(n+1)$. Verify that $1, 1, 2, 5, 14, 42, 132, 429$ satisfy $z(1-4z)C' = (2z-1)C + 1$ up to $z^7$.
6. [M25] Let $T = S^2$ for the series $S$ of the central binomial coefficients. Prove that $(1-4z)T' = 4T$, and deduce $T = 1/(1-4z)$ and $\sum_k \binom{2k}{k}\binom{2n-2k}{n-k} = 4^n$.
7. [M25] Check that the derangement numbers $1, 0, 1, 2, 9, 44, 265$ satisfy $z^2 A' = (1-z)A - 1/(1+z)$ up to $z^6$.
8. [M28] Let $b_n = \binom{2n}{n}^2$. Find a recurrence with polynomial coefficients for $b_n$, and prove that $B$ satisfies $z(1-16z)B'' + (1 - 32z)B' - 4B = 0$. Check the coefficient of $z^2$ and $z^3$.
9. [M15] Prove that $E(az)$ is the only series with $A' = aA$ and $a_0 = 1$, and use it to get $E(az)E(bz) = E((a+b)z)$ again.

### Lean

Mathlib has the derivative of a formal power series, and the project states the exponential series $E$. The dictionary and the uniqueness theorem are not stated in Lean.

### Notes and history

TAOCP uses the method of this section in Sections 1.2.9 and 1.2.10 for the analysis of algorithms, where a recurrence for an average cost becomes a differential equation for a generating function. The class of the sequences whose generating functions satisfy a linear differential equation with polynomial coefficients is called *holonomic* or *D-finite*. The central binomial coefficients, the Catalan numbers and every sequence of this section are in this class, and the rational series of Section 3.1 are the case where the order is $0$.

The method does not always give a closed form: for $D_n$ the equation only restates the recurrence, and for sequences with fast growth, such as $n!$, the series is not a useful object: the exponential generating function of Chapter 4 is the right tool.
