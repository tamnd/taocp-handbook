---
title: Solutions to Chapter 12
sources: [GKP94, Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 12: Continuants

### Section 12.1: Definition

**Exercise 12.1-1.** Compute by the recurrence, and check by listing the Morse codes. The recurrence gives $K(1) = 1$, $K(1, 2) = 1 \cdot 2 + 1 = 3$, $K(1, 2, 3) = 3 \cdot 3 + 1 = 10$ and $K(1, 2, 3, 4) = 10 \cdot 4 + 3 = 43$. The five Morse codes of length $4$ have the weights $1 \cdot 2 \cdot 3 \cdot 4 = 24$, $3 \cdot 4 = 12$ (dash on $(1, 2)$), $1 \cdot 4 = 4$ (dash on $(2, 3)$), $1 \cdot 2 = 2$ (dash on $(3, 4)$) and $1$ (two dashes). The sum is $24 + 12 + 4 + 2 + 1 = 43$.

**Exercise 12.1-2.** List the codes by the number of struck-out pairs. The eight codes strike out nothing, one pair or two pairs. With nothing struck out the weight is $x_1x_2x_3x_4x_5$. With one pair $(1, 2)$, $(2, 3)$, $(3, 4)$ or $(4, 5)$ struck out the weights are $x_3x_4x_5$, $x_1x_4x_5$, $x_1x_2x_5$ and $x_1x_2x_3$. With two pairs, $\{(1, 2), (3, 4)\}$, $\{(1, 2), (4, 5)\}$ and $\{(2, 3), (4, 5)\}$ give $x_5$, $x_3$ and $x_1$. So
$$K(x_1, \dots, x_5) = x_1x_2x_3x_4x_5 + x_3x_4x_5 + x_1x_4x_5 + x_1x_2x_5 + x_1x_2x_3 + x_1 + x_3 + x_5.$$

**Exercise 12.1-3.** Induct on $n$, using that the recurrence is homogeneous in the sign. The claim holds for $n = 0$ and $n = 1$. For $n \ge 2$,
$$K(-x_1, \dots, -x_n) = (-x_n)K(-x_1, \dots, -x_{n-1}) + K(-x_1, \dots, -x_{n-2}) = (-1)^n\bigl(x_nK(x_1, \dots, x_{n-1}) + K(x_1, \dots, x_{n-2})\bigr),$$
since $(-x_n)(-1)^{n-1} = (-1)^nx_n$ and $(-1)^{n-2} = (-1)^n$.

**Exercise 12.1-4.** Show that the sum satisfies the same recurrence, by Pascal's rule. Let $G_n = \sum_k\binom{n-k}{k}x^{n-2k}$. Then $G_0 = 1$ and $G_1 = x$, which are $K_0$ and $K_1$. By Pascal's rule, $\binom{n-k}{k} = \binom{n-1-k}{k} + \binom{n-1-k}{k-1}$. The terms of the first part, multiplied by $x^{n-2k}$, are the terms of $xG_{n-1}$, since $x \cdot x^{n-1-2k} = x^{n-2k}$. The terms of the second part are $\binom{(n-2)-(k-1)}{k-1}x^{(n-2)-2(k-1)}$, which are the terms of $G_{n-2}$ with the index $k - 1$. So $G_n = xG_{n-1} + G_{n-2}$, and $G_n = K_n$. For $x = 1$ the value $K_n(1)$ satisfies $K_0 = K_1 = 1$ and the Fibonacci recurrence, so $K_n(1) = F_{n+1}$ and $\sum_k\binom{n-k}{k} = F_{n+1}$. For $n = 6$: $1 + 5 + 6 + 1 = 13 = F_7$.

**Exercise 12.1-5.** Differentiate the sum of weights. Place $i$ is either a dot or part of a dash, so $x_i$ occurs in a weight to the power $0$ or $1$, and the derivative is the sum of the weights of the codes with a dot at $i$, each with the factor $x_i$ removed. A dot at $i$ cuts the places into $1, \dots, i - 1$ and $i + 1, \dots, n$, and no dash crosses $i$. So these codes are the pairs of a code on the left part and a code on the right part, and the sum is $K(x_1, \dots, x_{i-1})K(x_{i+1}, \dots, x_n)$. For $n = 3$ and $i = 2$: $\partial(x_1x_2x_3 + x_1 + x_3)/\partial x_2 = x_1x_3 = K(x_1)K(x_3)$. If all $x_i$ are positive, the derivative is positive, so $K$ increases in each variable.

**Exercise 12.1-6.** The lower bound is monotonicity, the upper bound is a product expansion. By Exercise 12.1-5, $K(x_1, \dots, x_n) \ge K(1, \dots, 1) = F_{n+1}$. A code is fixed by its set $S$ of dots, because the places outside $S$ form runs, and a run has to be cut into dashes from its left end. Codes with different sets have different weights as products of variables. The weights of all codes are therefore distinct terms of $\prod_i(1 + x_i) = \sum_{S}\prod_{i \in S}x_i$, and all terms of this sum are positive. So $K \le \prod_i(1 + x_i)$. For $(3, 1, 4, 1, 5)$: $8 \le 134 \le 4 \cdot 2 \cdot 5 \cdot 2 \cdot 6 = 480$.

**Exercise 12.1-7.** Induct on $n$ with the recurrence at the end of the list. For $n = 2$ the right side is $x_2K(x_1 + 1/x_2) = x_2(x_1 + 1/x_2) = x_1x_2 + 1$. For $n \ge 3$ put $y = x_{n-1} + 1/x_n$. Then
$$K(x_1, \dots, x_{n-2}, y) = yK(x_1, \dots, x_{n-2}) + K(x_1, \dots, x_{n-3}) = K(x_1, \dots, x_{n-1}) + \frac{K(x_1, \dots, x_{n-2})}{x_n}.$$
Multiplication by $x_n$ gives $K(x_1, \dots, x_n)$.

**Exercise 12.1-8.** Reduce modulo $2$. The polynomial $K$ has integer coefficients, so for odd integers $x_i$, $K(x_1, \dots, x_n) \equiv K(1, \dots, 1) = F_{n+1} \pmod 2$. By Section 10.2 the number $F_{n+1}$ is even if and only if $3 \mid n + 1$, which means $n \equiv 2 \pmod 3$. For example $K(1, 3, 5) = 21$ is odd and $K(3, 5) = 16$ is even.

**Exercise 12.1-9.** Specialize the addition law to equal variables. The recurrence is $F_{n+1}(x) = xF_n(x) + F_{n-1}(x)$, with $F_0 = 0$ and $F_1 = 1$. The addition law of Theorem P2.12.12 for the list of $m + n - 1$ equal variables, cut after $m - 1 \ge 1$ places with a tail of $n \ge 1$ places, reads $K_{m+n-1} = K_{m-1}K_n + K_{m-2}K_{n-1}$. In the notation $F_j = K_{j-1}$ this is $F_{m+n} = F_mF_{n+1} + F_{m-1}F_n$. For the divisibility, let $m \ge 1$. If $m = 1$, then $F_1 = 1$ divides everything. Let $m \ge 2$. The claim holds for $k = 1$. If $F_m \mid F_{km}$, then $km \ge 2$, and the addition law gives $F_{(k+1)m} = F_{km}F_{m+1} + F_{km-1}F_m$, a multiple of $F_m$ in the ring of polynomials with integer coefficients. For $x = 1$ this is the divisibility of Section 10.2.

### Section 12.2: The matrix form

**Exercise 12.2-1.** Multiply the matrices and read off the entries. $M(1)M(2) = \begin{pmatrix}3 & 1\\2 & 1\end{pmatrix}$ and $M(1)M(2)M(3) = \begin{pmatrix}3 & 1\\2 & 1\end{pmatrix}\begin{pmatrix}3 & 1\\1 & 0\end{pmatrix} = \begin{pmatrix}10 & 3\\7 & 2\end{pmatrix}$. So $K(1, 2, 3) = 10$, $K(1, 2) = 3$, $K(2, 3) = 7$ and $K(2) = 2$. The determinant is $10 \cdot 2 - 3 \cdot 7 = -1 = (-1)^3$.

**Exercise 12.2-2.** Transpose the product. Each $M(x_i)$ is symmetric, so $(M(x_1)\cdots M(x_n))^T = M(x_n)^T\cdots M(x_1)^T = M(x_n)\cdots M(x_1)$. A transpose does not change the top left entry. By the matrix form, the top left entry of the left side is $K(x_1, \dots, x_n)$ and that of the right side is $K(x_n, \dots, x_1)$. So $K(x_1, \dots, x_n) = K(x_n, \dots, x_1)$. The other entries give nothing new: the top right entry of the transpose is $K(x_2, \dots, x_n)$ on one side and $K(x_n, \dots, x_2)$ on the other, the same law for a shorter list. The continuants $K(x_2, \dots, x_n)$ and $K(x_1, \dots, x_{n-1})$ are in general different. For the list $(1, 2)$: $K(x_2) = 2$ and $K(x_1) = 1$.

**Exercise 12.2-3.** Expand the determinant along the last row to get the recurrence. Let $D_n$ be the determinant. The last row has the entries $-1$ at the place $(n, n-1)$ and $x_n$ at $(n, n)$. The minor of $x_n$ is $D_{n-1}$. The minor of the entry $-1$ has the first $n - 1$ rows and the columns $1, \dots, n-2, n$, so its last column is $(0, \dots, 0, 1)^T$ and its determinant is $D_{n-2}$. The sign of the place $(n, n-1)$ is $-1$, so the term is $(-1)(-1)D_{n-2} = D_{n-2}$. So $D_n = x_nD_{n-1} + D_{n-2}$, with $D_0 = 1$ and $D_1 = x_1$.

**Exercise 12.2-4.** Insert $M(0)$ between two matrices. By Example P2.12.31, $M(x_i)M(0)M(y_1) = M(x_i + y_1)$. So $M(x_1)\cdots M(x_i)M(0)M(y_1)\cdots M(y_j)$ and $M(x_1)\cdots M(x_{i-1})M(x_i + y_1)M(y_2)\cdots M(y_j)$ are equal, and their top left entries are the two continuants. The check of Example P2.12.31: $\begin{pmatrix}a & 1\\1 & 0\end{pmatrix}\begin{pmatrix}0 & 1\\1 & 0\end{pmatrix} = \begin{pmatrix}1 & a\\0 & 1\end{pmatrix}$ and $\begin{pmatrix}1 & a\\0 & 1\end{pmatrix}\begin{pmatrix}b & 1\\1 & 0\end{pmatrix} = \begin{pmatrix}a + b & 1\\1 & 0\end{pmatrix}$.

**Exercise 12.2-5.** Take the determinant of $M(x)^n$. The matrix $M(x)^n = \begin{pmatrix}K_n & K_{n-1}\\K_{n-1} & K_{n-2}\end{pmatrix}$ has the determinant $(-1)^n$, so $K_nK_{n-2} - K_{n-1}^2 = (-1)^n$. With $K_2 = x^2 + 1$, $K_3 = x^3 + 2x$ and $K_4 = x^4 + 3x^2 + 1$: $K_4K_2 = x^6 + 4x^4 + 4x^2 + 1$ and $K_3^2 = x^6 + 4x^4 + 4x^2$. The difference is $1 = (-1)^4$.

**Exercise 12.2-6.** Split the power of $M$ into two factors. $M^{2n} = M^nM^n$ has the top left entry $K_n \cdot K_n + K_{n-1}K_{n-1}$. $M^{2n+1} = M^nM^{n+1}$ has the top left entry $K_nK_{n+1} + K_{n-1}K_n = K_n(K_{n+1} + K_{n-1})$. For $x = 1$: $K_n(1) = F_{n+1}$, so $F_{13} = K_{12}(1) = K_6^2 + K_5^2 = F_7^2 + F_6^2 = 169 + 64 = 233$.

**Exercise 12.2-7.** Use the closed form with the roots $r_1 = 1 + \sqrt2$ and $r_2 = 1 - \sqrt2$. $K_n(2) = (r_1^{n+1} - r_2^{n+1})/(2\sqrt2)$. So $r_1^{n+1}/(2\sqrt2) - K_n(2) = r_2^{n+1}/(2\sqrt2)$. Since $|r_2| = \sqrt2 - 1 < 0.4143$, this difference has the absolute value less than $0.4143/2.8284 < 0.147 < \frac12$. For $n = 3$: $r_1^4/(2\sqrt2) = 33.97/2.828 = 12.01$, and $K_3(2) = 12$.

**Exercise 12.2-8.** A common divisor would divide $(-1)^n$. By Corollary P2.12.21, an integer combination of $K(x_1, \dots, x_n)$ and $K(x_1, \dots, x_{n-1})$ equals $(-1)^n$, so their gcd is $1$. A common factor $2$ is not possible, so at least one of the two numbers is odd.

**Exercise 12.2-9.** Specialize the identity. Put $j = 2$ and $k = n - 1$. It reads $K(x_1, \dots, x_{n-1})K(x_2, \dots, x_n) - K(x_1, \dots, x_n)K(x_2, \dots, x_{n-1}) = (-1)^{n-3}K(x_1, \dots, x_0)K(x_{n+1}, \dots, x_n)$. Both continuants on the right have the length $0$ and are equal to $1$. So the left side is $(-1)^{n+1}$, and the sign change gives Corollary P2.12.21. For $j = k + 1$ the factor $K(x_j, \dots, x_k)$ is $K() = 1$, so the identity reads $K(x_1, \dots, x_k)K(x_{k+1}, \dots, x_n) - K(x_1, \dots, x_n) = (-1)^{-1}K(x_1, \dots, x_{k-1})K(x_{k+2}, \dots, x_n)$. Moving the term $K(x_1, \dots, x_{k-1})K(x_{k+2}, \dots, x_n)$ with its sign to the other side gives the addition law of Theorem P2.12.12 with $m = k$.

### Section 12.3: Continued fractions

**Exercise 12.3-1.** Run Euclid's algorithm. $1071 = 2 \cdot 462 + 147$, $462 = 3 \cdot 147 + 21$, $147 = 7 \cdot 21$. So $1071/462 = [2; 3, 7]$ and $d = 21$. Then $K(2, 3, 7) = 42 + 2 + 7 = 51$ and $K(3, 7) = 22$, and $21 \cdot 51 = 1071$ and $21 \cdot 22 = 462$.

**Exercise 12.3-2.** Use the recurrences of Theorem P2.12.35 for $[2; 1, 2, 1, 1, 4]$. They give $p = 2, 3, 8, 11, 19, 87$ and $q = 1, 1, 3, 4, 7, 32$. For example $p_5 = 4 \cdot 19 + 11 = 87$ and $q_5 = 4 \cdot 7 + 4 = 32$. The convergents are $2, 3, 8/3, 11/4, 19/7, 87/32$, and the value is $87/32$.

**Exercise 12.3-3.** Induct with the recurrence. $q_n = a_nq_{n-1} + q_{n-2} \ge q_{n-1} + q_{n-2}$ since $a_n \ge 1$ and $q_{n-1} \ge 0$. Also $q_0 = 1 = F_1$ and $q_1 = a_1 \ge 1 = F_2$. If $q_{n-1} \ge F_n$ and $q_{n-2} \ge F_{n-1}$, then $q_n \ge F_n + F_{n-1} = F_{n+1}$.

**Exercise 12.3-4.** Peel off the first quotient and induct on the denominator. Let $x$ be rational and let $[a_0; a_1, \dots, a_n]$ be an expansion with integer $a_0$ and positive integers $a_i$. Put $y = [a_1; \dots, a_n]$ if $n \ge 1$. Then $y \ge 1$ and $x = a_0 + 1/y$. If $x$ is an integer, then $1/y$ is an integer, so $y = 1$, which means $n = 1$ and $a_1 = 1$ (a longer expansion would have $y > 1$), or $n = 0$. So the expansions are $[x]$ and $[x - 1; 1]$. If $x$ is not an integer, then $n \ge 1$ and $y > 1$, since $y = 1$ would make $x$ an integer. Then $0 < 1/y < 1$, so $a_0 = \lfloor x\rfloor$, and $y = 1/(x - a_0)$ is rational and $> 1$ with a denominator smaller than that of $x$, since $x - a_0 = s/t$ with $0 < s < t$ gives $y = t/s$. The expansions of $x$ correspond one to one to the expansions $[a_1; \dots, a_n]$ of $y$, so by induction $x$ has exactly two. Of the two expansions of $y$, one ends in $1$ and the other ends in a quotient at least $2$ (for an integer $y \ge 2$ the expansion $[y]$ ends in $y \ge 2$). The same holds for the two of $x$. Example: $22/7 = [3; 7] = [3; 6, 1]$.

**Exercise 12.3-5.** Take the difference of consecutive convergents, then recompute it with Cassini's identity. By Theorem P2.12.37, with $a_i = 1$, $p_n = F_{n+2}$ and $q_n = F_{n+1}$, the difference $p_{n+1}/q_{n+1} - p_n/q_n = F_{n+3}/F_{n+2} - F_{n+2}/F_{n+1}$ is $(-1)^n/(q_nq_{n+1}) = (-1)^n/(F_{n+1}F_{n+2})$. For the second proof, put the two fractions over the common denominator $F_{n+1}F_{n+2}$: the numerator is $F_{n+3}F_{n+1} - F_{n+2}^2$, and Cassini's identity $F_{m+1}F_{m-1} - F_m^2 = (-1)^m$ with $m = n + 2$ makes it $(-1)^{n+2} = (-1)^n$. For $n = 3$: $F_6/F_5 - F_5/F_4 = 8/5 - 5/3 = -1/15 = (-1)^3/(F_4F_5)$.

**Exercise 12.3-6.** Use the symmetry of $K$ to reverse the list. For positive integers $c_1, \dots, c_r$ with $r \ge 1$, $[c_1; c_2, \dots, c_r] = K(c_1, \dots, c_r)/K(c_2, \dots, c_r)$ by Theorem P2.12.35. Take the list $(a_n, \dots, a_1)$. Then $[a_n; a_{n-1}, \dots, a_1] = K(a_n, \dots, a_1)/K(a_{n-1}, \dots, a_1) = K(a_1, \dots, a_n)/K(a_1, \dots, a_{n-1}) = q_n/q_{n-1}$. For $n = 1$ both sides are $a_1$, because $q_0 = 1$. With the list $(a_n, \dots, a_0)$ the same argument gives $p_n/p_{n-1}$. For $355/333$ with $[3; 7, 15, 1]$: $p_3/p_2 = [1; 15, 7, 3] = 1 + 1/(15 + 1/(7 + 1/3)) = 1 + 1/(15 + 3/22) = 1 + 22/333 = 355/333$.

**Exercise 12.3-7.** Bound the pair from below by Fibonacci numbers. By Corollary P2.12.44, six divisions need $a \ge F_8 = 21$ and $b \ge F_7 = 13$. The pair $(21, 13)$ does it: $21 = 13 + 8$, $13 = 8 + 5$, $8 = 5 + 3$, $5 = 3 + 2$, $3 = 2 + 1$, $2 = 2 \cdot 1$, that is six divisions. So $(21, 13)$ is the smallest pair, in both numbers.

**Exercise 12.3-8.** Run Euclid's algorithm, then split the last quotient. $22 = 3 \cdot 7 + 1$ and $7 = 7 \cdot 1$, so $22/7 = [3; 7]$. The other form ends in $1$: $[3; 7] = [3; 6, 1]$, since $6 + 1/1 = 7$. Check: $3 + 1/(6 + 1) = 3 + 1/7 = 22/7$.

**Exercise 12.3-9.** Express $p_n$ and $q_n$ by the continuant $Q_m = K((2a)^m)$, so $Q_0 = 1$, $Q_{-1} = 0$ and $Q_m = 2aQ_{m-1} + Q_{m-2}$. Then $q_n = K((2a)^n) = Q_n$, and $p_n = K(a, (2a)^n) = aQ_n + Q_{n-1}$ by the recurrence from the front. So
$$p_n^2 - (a^2 + 1)q_n^2 = 2aQ_nQ_{n-1} + Q_{n-1}^2 - Q_n^2 = Q_{n-1}(2aQ_n + Q_{n-1}) - Q_n^2 = Q_{n-1}Q_{n+1} - Q_n^2.$$
By Exercise 12.2-5 with $x = 2a$ and the index $n + 1$, this is $(-1)^{n+1}$. For $a = 2$ and $n = 1$: $Q = 1, 4, 17$, $p_1 = 2 \cdot 4 + 1 = 9$, and $81 - 5 \cdot 16 = 1$. For $a = 1$ it is Example P2.12.49.

**Exercise 12.3-10.** Run Euclid's algorithm and read the inverse off the continuant. For $(100, 31)$: $100 = 3 \cdot 31 + 7$, $31 = 4 \cdot 7 + 3$, $7 = 2 \cdot 3 + 1$, $3 = 3 \cdot 1$. The quotients are $3, 4, 2, 3$, so $n = 4$ and $K(3, 4, 2) = 24 + 3 + 2 = 29$. By the corollary, $31 \cdot 29 \equiv (-1)^5 = -1 \pmod{100}$, and indeed $899 = 9 \cdot 100 - 1$. So the inverse of $31$ is $-29 \equiv 71$, and $31 \cdot 71 = 2201 \equiv 1$. For $(89, 55)$: the quotients are $1, 1, 1, 1, 1, 1, 1, 1, 2$, so $n = 9$ and $K(1^8) = F_9 = 34$. The corollary gives $55 \cdot 34 \equiv (-1)^{10} = 1 \pmod{89}$, and indeed $1870 = 21 \cdot 89 + 1$. So the inverse of $55$ modulo $89$ is $34$.
