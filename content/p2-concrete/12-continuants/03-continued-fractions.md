---
title: Continued fractions and Euclid's algorithm
sources: [GKP94, Knu97]
reads_with: [GKP94:6.7]
requires: [P1, P2.5, P2.10]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Continued fractions and Euclid's algorithm

### Statement

A continued fraction writes a number as a nest of quotients, and its partial values are quotients of continuants. Euclid's algorithm on two integers computes the continued fraction of their quotient, and the integers are continuants of the quotients of the algorithm. Both facts give short proofs of results on approximation, on the length of Euclid's algorithm and on inverses modulo $a$.

**Definition P2.12.32 (the finite continued fraction).** For a real number $a_0$ and positive real numbers $a_1, \dots, a_n$ let
$$[a_0] = a_0, \qquad [a_0; a_1, \dots, a_n] = a_0 + \cfrac{1}{[a_1; a_2, \dots, a_n]} \quad (n \ge 1).$$
The numbers $a_i$ are the *partial quotients*. The *convergents* of $[a_0; a_1, \dots, a_n]$ are the numbers $[a_0; a_1, \dots, a_m]$ for $0 \le m \le n$.

**Example P2.12.33.** $[3; 7, 16] = 3 + \cfrac{1}{7 + \cfrac{1}{16}} = 3 + \dfrac{16}{113} = \dfrac{355}{113}$.

**Example P2.12.34.** $[1; 2, 2, 2] = 1 + \cfrac{1}{2 + \cfrac{1}{2 + \cfrac12}} = 1 + \cfrac{1}{2 + \frac25} = 1 + \dfrac{5}{12} = \dfrac{17}{12}$.

The nest is awkward to evaluate from the inside, but the convergents can be found from the left, one quotient at a time.

**Method (the convergents by the recurrence).** Let $a_0, a_1, \dots$ be given. Set $p_{-1} = 1$, $q_{-1} = 0$, $p_0 = a_0$, $q_0 = 1$, and for $n \ge 1$
$$p_n = a_np_{n-1} + p_{n-2}, \qquad q_n = a_nq_{n-1} + q_{n-2}.$$
Then $p_n/q_n$ is the $n$th convergent, by Theorem P2.12.35.

Here is the run for $[3; 7, 15, 1, 292]$.
$$\begin{array}{c|ccccc} n & 0 & 1 & 2 & 3 & 4 \\ \hline a_n & 3 & 7 & 15 & 1 & 292 \\ p_n & 3 & 22 & 333 & 355 & 103993 \\ q_n & 1 & 7 & 106 & 113 & 33102 \end{array}$$
For example, $p_2 = 15 \cdot 22 + 3 = 333$ and $q_2 = 15 \cdot 7 + 1 = 106$. The convergents $3$, $22/7$, $333/106$, $355/113$ and $103993/33102$ are the well known approximations of $\pi$, which has the expansion $[3; 7, 15, 1, 292, \dots]$.

The recurrence is correct, and $p_m$ and $q_m$ are continuants.

**Theorem P2.12.35 (convergents and continuants).** Let $a_0$ be real and let $a_1, \dots, a_n$ be positive reals. Put $p_m = K(a_0, \dots, a_m)$ and $q_m = K(a_1, \dots, a_m)$ for $0 \le m \le n$, and $p_{-1} = 1$, $q_{-1} = 0$. Then
$$[a_0; a_1, \dots, a_m] = \frac{p_m}{q_m} \quad (0 \le m \le n),$$
$$p_m = a_mp_{m-1} + p_{m-2}, \quad q_m = a_mq_{m-1} + q_{m-2}, \quad \begin{pmatrix}p_m & p_{m-1}\\q_m & q_{m-1}\end{pmatrix} = M(a_0)M(a_1)\cdots M(a_m).$$

Lean: not stated.

*Proof.* The matrix identity and the recurrences come from Section 12.2; the quotient needs induction along the nest. The matrix identity is Theorem P2.12.20 for the list $a_0, \dots, a_m$. Its entries are $K(a_0, \dots, a_m)$, $K(a_0, \dots, a_{m-1})$, $K(a_1, \dots, a_m)$ and $K(a_1, \dots, a_{m-1})$. For $m = 0$ these are $a_0$, $1$, $1$, $0$. The recurrences are the recurrence of the continuant at the end of the list. For the quotient, the claim is that $[c_1; c_2, \dots, c_r] = K(c_1, \dots, c_r)/K(c_2, \dots, c_r)$ for every list with $c_2, \dots, c_r > 0$. Induction on $r$. For $r = 1$ both sides are $c_1$. For $r \ge 2$ the definition and the induction hypothesis give
$$[c_1; c_2, \dots, c_r] = c_1 + \frac{K(c_3, \dots, c_r)}{K(c_2, \dots, c_r)} = \frac{c_1K(c_2, \dots, c_r) + K(c_3, \dots, c_r)}{K(c_2, \dots, c_r)},$$
and the numerator is $K(c_1, \dots, c_r)$ by the recurrence from the front. The denominator is positive, since a continuant of positive numbers is positive by Euler's rule. $\square$

**Example P2.12.36.** For $[3; 7, 16]$: $p_2 = K(3, 7, 16) = 3 \cdot 7 \cdot 16 + 3 + 16 = 355$ and $q_2 = K(7, 16) = 7 \cdot 16 + 1 = 113$. This is the fraction $355/113$ of Example P2.12.33.

The determinant of the matrix product relates neighbouring convergents, and the signs of their differences place the convergents on the two sides of the value.

**Theorem P2.12.37 (neighbouring convergents).** For $n \ge 0$,
$$p_nq_{n-1} - p_{n-1}q_n = (-1)^{n-1}, \qquad p_nq_{n-2} - p_{n-2}q_n = (-1)^na_n \quad (n \ge 1).$$
If the $a_i$ are integers, then $\gcd(p_n, q_n) = 1$. The convergents satisfy
$$\frac{p_n}{q_n} - \frac{p_{n-1}}{q_{n-1}} = \frac{(-1)^{n-1}}{q_nq_{n-1}} \quad (n \ge 1), \qquad \frac{p_n}{q_n} - \frac{p_{n-2}}{q_{n-2}} = \frac{(-1)^na_n}{q_nq_{n-2}} \quad (n \ge 2).$$

Lean: Mathlib `SimpContFract.determinant`, in the form $p_nq_{n+1} - q_np_{n+1} = (-1)^{n+1}$ (proved in Mathlib).

*Proof.* The matrix $\begin{pmatrix}p_n & p_{n-1}\\q_n & q_{n-1}\end{pmatrix}$ is a product of $n + 1$ matrices $M$, so its determinant $p_nq_{n-1} - p_{n-1}q_n$ is $(-1)^{n+1} = (-1)^{n-1}$. For the second identity, substitute $p_n = a_np_{n-1} + p_{n-2}$ and $q_n = a_nq_{n-1} + q_{n-2}$, which gives $p_nq_{n-2} - p_{n-2}q_n = a_n(p_{n-1}q_{n-2} - p_{n-2}q_{n-1}) = a_n(-1)^{n-2}$. For integers $a_i$ the first identity writes $\pm1$ as a combination of $p_n$ and $q_n$. Divide the first identity by $q_nq_{n-1}$ and the second by $q_nq_{n-2}$ to get the two differences. $\square$

**Example P2.12.38.** In the run above, $p_3q_2 - p_2q_3 = 355 \cdot 106 - 333 \cdot 113 = 37630 - 37629 = 1 = (-1)^2$. Also $p_2q_0 - p_0q_2 = 333 - 3 \cdot 106 = 15 = a_2$, and $(-1)^2 = 1$.

**Corollary P2.12.39 (position of the convergents).** Let $x = [a_0; a_1, \dots, a_n]$ with $a_1, \dots, a_n > 0$. The even convergents $p_0/q_0 \le p_2/q_2 \le \cdots$ increase and the odd convergents $p_1/q_1 \ge p_3/q_3 \ge \cdots$ decrease. Every even convergent is at most $x$ and every odd convergent is at least $x$. For $0 \le m < n$,
$$\left|x - \frac{p_m}{q_m}\right| \le \frac{1}{q_mq_{m+1}}.$$

Lean: Mathlib `GenContFract.abs_sub_convs_le` for the expansion `GenContFract.of v` of a number $v$ (proved in Mathlib).

*Proof.* The second difference formula says that each chain moves in one direction, and the first says that the chains lie on opposite sides. By the second difference formula, $p_m/q_m - p_{m-2}/q_{m-2}$ has the sign $(-1)^m$ for $m \ge 2$, so the even chain increases and the odd chain decreases. By the first difference formula, $p_{m+1}/q_{m+1} - p_m/q_m$ has the sign $(-1)^m$. So an odd convergent is above the even convergent before it and above the even convergent after it. Let $e = p_{2i}/q_{2i}$ be even and $o = p_{2j+1}/q_{2j+1}$ be odd. If $j \ge i$, then $o > p_{2j}/q_{2j} \ge e$. If $j < i$, then $o \ge p_{2i-1}/q_{2i-1} > e$. So every odd convergent is above every even convergent. The number $x$ is the last convergent, so it belongs to one of the two chains, and it is at least all even and at most all odd convergents. So for $m < n$, $x$ lies between $p_m/q_m$ and $p_{m+1}/q_{m+1}$. The distance of these two is $1/(q_mq_{m+1})$, which bounds $|x - p_m/q_m|$. $\square$

**Example P2.12.40.** For $x = [3; 7, 15, 1, 292] = 103993/33102$ the bound for $m = 3$ is $1/(113 \cdot 33102) < 2.7 \cdot 10^{-7}$. The convergents surround $x$ in the order $333/106 < x < 355/113 < 22/7$, that is $3.14151 < 3.14159265 < 3.14159292 < 3.14286$.

Euclid's algorithm is the second source of continued fractions: each division $r_{i-1} = c_ir_i + r_{i+1}$ peels the first quotient off $r_{i-1}/r_i$, so the quotients of the algorithm are the partial quotients of $a/b$.

**Method (the continued fraction of $a/b$).** Run Euclid's algorithm on $(a, b)$ and write the quotients of the divisions. The list of quotients is the list of partial quotients of $a/b$, by Theorem P2.12.41.

Here is the run for $415/93$.
$$\begin{array}{c|ccc} i & r_{i-1} & c_i & r_{i+1} \\ \hline 1 & 415 = 4 \cdot 93 + 43 & 4 & 43 \\ 2 & 93 = 2 \cdot 43 + 7 & 2 & 7 \\ 3 & 43 = 6 \cdot 7 + 1 & 6 & 1 \\ 4 & 7 = 7 \cdot 1 + 0 & 7 & 0 \end{array}$$
So $415/93 = [4; 2, 6, 7]$.

**Theorem P2.12.41 (Euclid's algorithm computes a continued fraction).** Let $a \ge b \ge 1$ be integers. Put $r_0 = a$ and $r_1 = b$, and let Euclid's algorithm do the $n$ divisions $r_{i-1} = c_ir_i + r_{i+1}$ for $i = 1, \dots, n$, with $0 \le r_{i+1} < r_i$ and $r_{n+1} = 0$. Let $d = \gcd(a, b) = r_n$. Then
$$a = d\,K(c_1, \dots, c_n), \qquad b = d\,K(c_2, \dots, c_n), \qquad \frac ab = [c_1; c_2, \dots, c_n].$$
If $a > b$, the last quotient satisfies $c_n \ge 2$.

Lean: not stated.

*Proof.* Induct on the number of divisions. For $n = 1$, $b \mid a$ and $a = c_1b$ with $b = d$, so $a = dK(c_1)$ and $b = dK()$. Let $n \ge 2$. The first division is $a = c_1b + r_2$ with $0 < r_2 < b$. Euclid's algorithm on $(b, r_2)$ does $n - 1$ divisions with the quotients $c_2, \dots, c_n$ and has the same gcd $d$. By the induction hypothesis $b = dK(c_2, \dots, c_n)$ and $r_2 = dK(c_3, \dots, c_n)$. So
$$a = d\bigl(c_1K(c_2, \dots, c_n) + K(c_3, \dots, c_n)\bigr) = dK(c_1, \dots, c_n)$$
by the recurrence from the front. The quotient $a/b$ is $K(c_1, \dots, c_n)/K(c_2, \dots, c_n)$, which is $[c_1; c_2, \dots, c_n]$ by Theorem P2.12.35. For the last quotient: if $n = 1$ and $a > b$, then $a = c_1b$ gives $c_1 \ge 2$. If $n \ge 2$, the last division is $r_{n-1} = c_nr_n$ with $r_n < r_{n-1}$, so $c_n \ge 2$. $\square$

**Example P2.12.42.** For $(415, 93)$ the quotients are $4, 2, 6, 7$. $K(4, 2, 6, 7) = 415$ and $K(2, 6, 7) = 93$, so $d = 1$. The convergents are $4$, $9/2$, $58/13$ and $415/93$.

**Example P2.12.43.** For $(1071, 462)$ the quotients are $2, 3, 7$ and $d = 21$. Indeed $K(2, 3, 7) = 51$ and $K(3, 7) = 22$, and $21 \cdot 51 = 1071$ and $21 \cdot 22 = 462$.

Since $a$ and $b$ are continuants of the quotients, many divisions force large numbers, and the smallest quotients give the smallest continuants, which are Fibonacci numbers.

**Corollary P2.12.44 (Lamé's theorem from continuants).** If Euclid's algorithm on $a > b \ge 1$ does $n$ divisions, then $a \ge F_{n+2}$ and $b \ge F_{n+1}$. The pair $(F_{n+2}, F_{n+1})$ is the smallest pair with $n$ divisions.

Lean: not stated.

*Proof.* By Theorem P2.12.41, $a \ge K(c_1, \dots, c_n)$ and $b \ge K(c_2, \dots, c_n)$, with $c_i \ge 1$ and $c_n \ge 2$. A continuant of positive integers does not decrease when a variable grows (Exercise 12.1-5), so $a \ge K(1, \dots, 1, 2)$ with $n - 1$ ones. By the recurrence from the end, $K(1^{n-1}, 2) = 2F_n + F_{n-1} = F_{n+2}$ for $n \ge 2$, and for $n = 1$ it is $K(2) = 2 = F_3$. In the same way, $b \ge K(1^{n-2}, 2) = 2F_{n-1} + F_{n-2} = F_{n+1}$ for $n \ge 2$, and $b \ge 1 = F_2$ for $n = 1$. The pair $(F_{n+2}, F_{n+1})$ has the quotients $1, \dots, 1, 2$, so it needs exactly $n$ divisions. $\square$

**Example P2.12.45.** For $n = 6$ the smallest pair is $(21, 13)$ with the quotients $1, 1, 1, 1, 1, 2$.

When $a$ and $b$ are coprime, the determinant identity also exhibits an inverse of $b$ modulo $a$.

**Corollary P2.12.46 (the inverse modulo $a$ from the expansion).** Let $a > b \ge 1$ be coprime integers and let $c_1, \dots, c_n$ be the quotients of Euclid's algorithm on $(a, b)$. Then
$$b\,K(c_1, \dots, c_{n-1}) \equiv (-1)^{n+1} \pmod a.$$

Lean: not stated.

*Proof.* The idea is to apply the determinant identity to the list $c_1, \dots, c_n$, whose two continuants are $a$ and $b$. Here $d = 1$, so $a = K(c_1, \dots, c_n)$ and $b = K(c_2, \dots, c_n)$. Corollary P2.12.21 for this list says $aK(c_2, \dots, c_{n-1}) - K(c_1, \dots, c_{n-1})b = (-1)^n$. So $bK(c_1, \dots, c_{n-1}) = aK(c_2, \dots, c_{n-1}) - (-1)^n \equiv (-1)^{n+1} \pmod a$. $\square$

**Example P2.12.47.** For $(415, 93)$, $n = 4$ and $K(4, 2, 6) = 58$. Then $93 \cdot 58 = 5394 = 13 \cdot 415 - 1$, which is $\equiv -1 = (-1)^5$. So the inverse of $93$ modulo $415$ is $-58 \equiv 357$, and $93 \cdot 357 = 33201 = 80 \cdot 415 + 1$.

### Proof

The matrix form gives the results on convergents, and induction along Euclid's algorithm gives the results on rational numbers. The determinant gives the identity for neighbouring convergents, and its sign gives the alternation. Lamé's theorem holds because the Fibonacci numbers are the continuants of the smallest possible quotients.

### Examples

**Example P2.12.48.** The golden ratio has the expansion $[1; 1, 1, \dots]$. The convergents of $[1; 1^n]$ are $p_n/q_n$ with $p_n = K(1^{n+1}) = F_{n+2}$ and $q_n = K(1^n) = F_{n+1}$. So the convergents are $1, 2, 3/2, 5/3, 8/5, 13/8$, the quotients of neighbouring Fibonacci numbers.

**Example P2.12.49.** The number $\sqrt2$ has the expansion $[1; 2, 2, 2, \dots]$. The convergents are $1, 3/2, 7/5, 17/12, 41/29, 99/70$, and $p_n^2 - 2q_n^2 = -1, 1, -1, 1, -1, 1$. For $n = 5$: $99^2 - 2 \cdot 70^2 = 9801 - 9800 = 1$.

### Exercises

Exercises 1, 2 and 8 are computations with expansions, and Exercise 7 tests Lamé's theorem on a small case. Exercises 3, 5 and 6 prove properties of $q_n$ and of the convergents from the recurrence and the determinant, and Exercise 4 asks when two expansions of one rational number exist. Exercise 9 treats a family of square roots, and Exercise 10 uses Corollary P2.12.46.

1. [10] Find the continued fraction of $1071/462$ and check that the continuants give back $1071$ and $462$ after the multiplication by the gcd.
2. [10] Find the convergents of $[2; 1, 2, 1, 1, 4]$ and the value of the fraction.
3. [M15] Let $a_1, \dots, a_n$ be positive integers. Prove that $q_n \ge F_{n+1}$, and that $q_n \ge q_{n-1} + q_{n-2}$.
4. [M20] Prove that a rational number has exactly two finite continued fractions $[a_0; a_1, \dots, a_n]$ with integer $a_0$ and positive integers $a_1, \dots, a_n$. One of them has $n \ge 1$ and $a_n = 1$, and the other has $n = 0$ or $a_n \ge 2$.
5. [M20] Prove that $F_{n+3}/F_{n+2} - F_{n+2}/F_{n+1} = (-1)^n/(F_{n+1}F_{n+2})$ for $n \ge 0$, once with Theorem P2.12.37 and once with Cassini's identity.
6. [M20] Let $a_0, \dots, a_n$ be positive integers. Prove that $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1]$ and $p_n/p_{n-1} = [a_n; a_{n-1}, \dots, a_0]$. Check the second for $355/333$.
7. [M15] Find the smallest $a > b \ge 1$ for which Euclid's algorithm makes $6$ divisions, and show that no smaller pair does.
8. [15] Write $22/7$ as a continued fraction with integer partial quotients in the two possible ways.
9. [M25] Let $a \ge 1$ be an integer. Prove that $\sqrt{a^2 + 1} = [a; 2a, 2a, 2a, \dots]$ in the sense that the convergents $p_n/q_n$ of $[a; (2a)^n]$ satisfy $p_n^2 - (a^2 + 1)q_n^2 = (-1)^{n+1}$.
10. [M25] Find the inverse of $31$ modulo $100$ with Corollary P2.12.46, and the inverse of $55$ modulo $89$.

### Lean

Mathlib develops continued fractions and the expansion of a real number, and proves that the expansion is finite if and only if the number is rational. It proves the first identity of the theorem on neighbouring convergents, and the bound on the position of the convergents of the expansion of a number. Continuants as polynomials, Euclid's algorithm as a continued fraction and the inverse modulo $a$ are not stated.

### Notes and history

Euler studied continued fractions in the 1730s and showed that a number has a finite continued fraction if and only if it is rational. Lamé proved in 1844 the bound on the number of divisions in Euclid's algorithm, the first use of the Fibonacci numbers in the analysis of an algorithm. The convergents of an infinite continued fraction and the best rational approximations belong to P5 and P6, and the average number of divisions of Euclid's algorithm is in C4, Section 4.5.3.

TAOCP defines the continuant $K$ in Section 4.5.3 and uses it in Sections 4.5.2 and 4.5.3 for the analysis of Euclid's algorithm. The table maps the equation of 1.2.8 that this chapter treats.

| TAOCP 1.2 | P2 section |
|---|---|
| 1.2.8 eq. 5 | 12.2 (the matrix form with all $x_i = 1$) |
| 1.2.8, the continuant exercises (by number in X1) | 12.1 to 12.3 |
