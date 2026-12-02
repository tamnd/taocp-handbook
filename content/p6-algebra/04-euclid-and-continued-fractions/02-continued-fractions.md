---
title: Continued fractions
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:4, GaGe13:3]
requires: [P1, P2.12, P6.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Continued fractions

### Statement

The quotients of Euclid's algorithm form a continued fraction, which Chapter 12 of P2 reached through the continuants. This section starts from the matrix of one step and proves three results: a rational number has exactly two expansions, the convergents are best approximations, and a fraction that approximates well enough is a convergent. A square root, expanded in integer arithmetic, ends the section.

**Definition P6.4.24 (simple continued fraction).** For an integer $a_0$ and positive integers $a_1, \dots, a_n$ the simple continued fraction is $[a_0; a_1, \dots, a_n] = a_0 + \cfrac{1}{a_1 + \cfrac{1}{\ddots + \cfrac{1}{a_n}}}$. The integers $a_i$ are the partial quotients. For positive real numbers $a_1, \dots, a_n$ the same formula defines $[a_0; a_1, \dots, a_n]$ as a real number.

**Example P6.4.25 (a short fraction).** $[0; 3, 4] = 1 / (3 + 1/4) = 4/13$.

**Example P6.4.26 (a longer fraction).** $[1; 2, 3, 4, 5] = 1 + 1/(2 + 1/(3 + 1/(4 + 1/5)))$, evaluated from the inside: $4 + 1/5 = 21/5$, then $3 + 5/21 = 68/21$, then $2 + 21/68 = 157/68$, then $1 + 68/157 = 225/157$.

**Algorithm P6.4.27 (expansion).** The input is a real number $x$ and a limit $N$. The output is the first partial quotients of $x$.

```text
expand(x, N):
    for k := 0, 1, 2, ...:
        a_k := floor(x)
        output a_k
        if x = a_k or k = N: stop
        x := 1 / (x - a_k)
```

Each pass splits $x_k$ into its integer part $a_k$ and a remainder in $[0, 1)$. The number $x_{k+1} = 1/(x_k - a_k) > 1$ is the complete quotient, and $x = [a_0; a_1, \dots, a_{k-1}, x_k]$.

**Example P6.4.28 (the expansion of a rational number).** For $x = 7919/2310$ the algorithm gives $x_0 = 7919/2310$ and $a_0 = 3$, then $x_1 = 2310/989$ and $a_1 = 2$, then $x_2 = 989/332$ and $a_2 = 2$, then $x_3 = 332/325$ and $a_3 = 1$, then $x_4 = 325/7$ and $a_4 = 46$, then $x_5 = 7/3$ and $a_5 = 2$, then $x_6 = 3$ and $a_6 = 3$. So $7919/2310 = [3; 2, 2, 1, 46, 2, 3]$. The $a_k$ are the quotients of Euclid's algorithm on $(7919, 2310)$, and the numerators and denominators of the $x_k$ are the consecutive remainders.

**Example P6.4.29 (a negative number).** The floor rounds down, so only $a_0$ is negative. For $x = -47/13$ the integer part is $\lfloor x \rfloor = -4$, and $x - (-4) = 5/13$. Then $13/5 = 2 + 3/5$, $5/3 = 1 + 2/3$, $3/2 = 1 + 1/2$ and $2 = 2$. So $-47/13 = [-4; 2, 1, 1, 2]$.

**Theorem P6.4.30 (rational numbers).** A real number has a finite expansion if and only if it is rational. Each rational number has exactly two finite expansions with $a_i \ge 1$ for $i \ge 1$. One ends with $a_n \ge 2$ or has $n = 0$, and the other is obtained by replacing the last term $a_n$ by the two terms $a_n - 1, 1$.

*Proof.* The first claim is Euclid's algorithm in disguise, and the second rests on $a_n = (a_n - 1) + 1/1$. A finite continued fraction is a rational number, by evaluation from the inside. Conversely, let $x = a/b$ with $b \ge 1$. The algorithm computes $x_{k+1} = 1/(x_k - a_k)$. If $x_k = u/v$ with $v \ge 1$, then $x_k - a_k = (u - a_k v)/v$ with $0 \le u - a_k v < v$, so $x_{k+1} = v/(u - a_k v)$ when this is defined. The denominators of the $x_k$ form a strictly decreasing sequence of positive integers. So the algorithm ends with an integer $x_n = a_n$.

For the count of expansions, first note that $[a_0; \dots, a_n, 1] = [a_0; \dots, a_n + 1]$, since $a_n + 1/1 = a_n + 1$. So each rational number with an expansion ending in $a_n \ge 2$ has a second expansion ending in $a_n - 1, 1$, and each expansion ending in $1$ with $n \ge 1$ comes from one ending in a larger number. It remains to show that two expansions with the last term at least $2$ (or of length $1$) are equal. Let $x = [a_0; a_1, \dots, a_n] = [b_0; b_1, \dots, b_m]$ with $a_n, b_m \ge 2$ when $n, m \ge 1$. The tail $t = [a_1; a_2, \dots, a_n]$ satisfies $t > 1$. For $n = 1$ this is $a_1 \ge 2$, and for $n \ge 2$ it is $a_1 + (\text{a positive number}) > 1$. So $0 < 1/t < 1$ and $a_0 = \lfloor x \rfloor$. The same holds for $b_0$, so $a_0 = b_0$. If $n = 0$ then $x$ is an integer, and $m = 0$, since for $m \ge 1$ the number $x - b_0 = 1/[b_1; \dots, b_m]$ lies strictly between $0$ and $1$. Otherwise $n, m \ge 1$, and $[a_1; \dots, a_n] = 1/(x - a_0) = [b_1; \dots, b_m]$. Induction on $n + m$ gives the equality of the tails. $\square$

**Example P6.4.31 (two expansions).** The algorithm always returns the first of the two forms. $7919/2310 = [3; 2, 2, 1, 46, 2, 3] = [3; 2, 2, 1, 46, 2, 2, 1]$. The integer $5$ is $[5]$ and also $[4; 1]$. The fraction $17/5$ is $[3; 2, 2]$ and $[3; 2, 1, 1]$.

Cutting an expansion off after $k$ terms gives a rational approximation, which the next definition computes term by term.

**Definition P6.4.32 (convergents).** For the expansion $[a_0; a_1, \dots, a_n]$ define $p_{-1} = 1$, $q_{-1} = 0$, $p_0 = a_0$, $q_0 = 1$ and, for $k \ge 1$, $p_k = a_k p_{k-1} + p_{k-2}$ and $q_k = a_k q_{k-1} + q_{k-2}$. The fraction $p_k / q_k$ is the $k$-th convergent.

**Example P6.4.33 (the convergents of $[3; 1, 3, 39]$).** The sequences are $p = 1, 3, 4, 15, 589$ and $q = 0, 1, 1, 4, 157$, starting from $k = -1$. The convergents are $3, 4, 15/4, 589/157$, and the last one is the fraction itself.

**Example P6.4.34 (the convergents of $7919/2310$).**

| $k$ | $-1$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| $a_k$ | | 3 | 2 | 2 | 1 | 46 | 2 | 3 |
| $p_k$ | 1 | 3 | 7 | 17 | 24 | 1121 | 2266 | 7919 |
| $q_k$ | 0 | 1 | 2 | 5 | 7 | 327 | 661 | 2310 |

For instance $p_4 = 46 \cdot 24 + 17 = 1121$ and $q_4 = 46 \cdot 7 + 5 = 327$.

**Theorem P6.4.35 (convergents).** For real $a_0$ and positive real $a_1, \dots, a_n$ the following hold. (a) $[a_0; a_1, \dots, a_k] = p_k / q_k$ for $0 \le k \le n$. (b) $p_k q_{k-1} - p_{k-1} q_k = (-1)^{k-1}$ for $0 \le k \le n$. (c) For integer partial quotients, $\gcd(p_k, q_k) = 1$ and $1 = q_0 \le q_1 < q_2 < \cdots$.

*Proof.* A determinant of matrices gives (b) and (c); (a) is a separate induction. Put $M_k = \begin{pmatrix} p_k & p_{k-1} \\ q_k & q_{k-1} \end{pmatrix}$. Then $M_0 = \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix}$ has the columns $(p_0, q_0) = (a_0, 1)$ and $(p_{-1}, q_{-1}) = (1, 0)$. The recurrences say $M_k = M_{k-1} \begin{pmatrix} a_k & 1 \\ 1 & 0 \end{pmatrix}$ for $k \ge 1$. Indeed the first column of the product is $a_k (p_{k-1}, q_{k-1}) + (p_{k-2}, q_{k-2})$ and the second column is $(p_{k-1}, q_{k-1})$. So $M_k = \prod_{i=0}^{k} \begin{pmatrix} a_i & 1 \\ 1 & 0 \end{pmatrix}$ in this order. Each factor has the determinant $-1$, so $\det M_k = p_k q_{k-1} - p_{k-1} q_k = (-1)^{k+1}$, which is (b). Part (b) shows that a common divisor of $p_k$ and $q_k$ divides $\pm 1$, and so (c) for the gcd. The denominators satisfy $q_1 = a_1 \ge 1 = q_0$ and $q_k = a_k q_{k-1} + q_{k-2} > q_{k-1}$ for $k \ge 2$, since $q_{k-2} \ge 1$ for $k \ge 2$.

For (a), the formula $[a_0; \dots, a_k] = p_k/q_k$ holds for $k = 0$ and $k = 1$: $a_0 = a_0 / 1$ and $a_0 + 1/a_1 = (a_1 a_0 + 1)/a_1$. The statement for $k$ and for all real positive $a_i$ implies it for $k + 1$: the number $[a_0; \dots, a_k, a_{k+1}]$ equals $[a_0; \dots, a_{k-1}, a_k + 1/a_{k+1}]$. So it equals $(a' p_{k-1} + p_{k-2}) / (a' q_{k-1} + q_{k-2})$ with $a' = a_k + 1/a_{k+1}$, where the numbers $p_{k-1}, p_{k-2}, q_{k-1}, q_{k-2}$ do not depend on $a_k$. Multiply the numerator and the denominator by $a_{k+1}$. The numerator is $a_{k+1} (a_k p_{k-1} + p_{k-2}) + p_{k-1} = a_{k+1} p_k + p_{k-1} = p_{k+1}$, and the denominator is $q_{k+1}$ in the same way. $\square$

**Example P6.4.36 (the determinant).** In the table of $7919/2310$, $p_4 q_3 - p_3 q_4 = 1121 \cdot 7 - 24 \cdot 327 = 7847 - 7848 = -1 = (-1)^3$. Also $p_6 q_5 - p_5 q_6 = 7919 \cdot 661 - 2266 \cdot 2310 = 5234459 - 5234460 = -1 = (-1)^5$.

Convergents two places apart differ by a multiple of $a_k$, and the sign of the difference fixes the order in which the convergents approach $x$.

**Corollary P6.4.37 (the order of the convergents).** For $k \ge 2$, $p_k q_{k-2} - p_{k-2} q_k = (-1)^k a_k$. So the even convergents increase and the odd convergents decrease.

*Proof.* Expanding $p_k$ and $q_k$ by their recurrences reduces the claim to the determinant identity. Substitute $p_k = a_k p_{k-1} + p_{k-2}$ and $q_k = a_k q_{k-1} + q_{k-2}$. The product is $a_k (p_{k-1} q_{k-2} - p_{k-2} q_{k-1}) = a_k (-1)^{k-2}$ by part (b) of the theorem. Dividing by $q_k q_{k-2} > 0$ gives $p_k / q_k - p_{k-2}/q_{k-2} = (-1)^k a_k / (q_k q_{k-2})$, which is positive for even $k$ and negative for odd $k$. $\square$

**Example P6.4.38 (the order).** For $7919/2310$ the convergents are $3$, $7/2 = 3.5$, $17/5 = 3.4$, $24/7 \approx 3.4285714$, $1121/327 \approx 3.4281346$, $2266/661 \approx 3.4281392$ and $7919/2310 \approx 3.4281385$. The even ones, at the positions $0, 2, 4, 6$, increase: $3 < 3.4 < 3.4281346 < 3.4281385$. The odd ones, at the positions $1, 3, 5$, decrease: $3.5 > 3.4285714 > 3.4281392$. Each odd convergent lies above $x$ and each even one lies below $x$ or equals it.

### Proof

How good is a convergent? For the expansion of $x$ put $x_0 = x$ and $x_{k+1} = 1/(x_k - a_k)$; the complete quotients give the error of $p_k/q_k$ exactly.

**Lemma P6.4.39 (the error of a convergent).** If $x_{k+1}$ is defined, then $x = (x_{k+1} p_k + p_{k-1}) / (x_{k+1} q_k + q_{k-1})$, and $x - p_k/q_k = (-1)^k / (q_k (x_{k+1} q_k + q_{k-1}))$.

*Proof.* The first formula is part (a) of the convergent theorem, applied to $[a_0; \dots, a_k, x_{k+1}]$ with the real number $x_{k+1}$ in the last place. For the second, subtract: $x - p_k/q_k = [(x_{k+1} p_k + p_{k-1}) q_k - p_k (x_{k+1} q_k + q_{k-1})] / (q_k (x_{k+1} q_k + q_{k-1})) = (p_{k-1} q_k - p_k q_{k-1}) / (q_k (x_{k+1} q_k + q_{k-1}))$. The numerator is $-(-1)^{k-1} = (-1)^k$ by the determinant identity. $\square$

**Theorem P6.4.40 (the accuracy of a convergent).** Let $x$ have the expansion $[a_0; a_1, \dots]$ and let $k < n$ if the expansion is finite with $n + 1$ terms. Then $|x - p_k/q_k| \le 1/(q_k q_{k+1})$, with strict inequality unless $x = p_{k+1}/q_{k+1}$. The sign of $x - p_k/q_k$ is $(-1)^k$.

*Proof.* Bound the denominator in the lemma from below. The complete quotient satisfies $x_{k+1} \ge a_{k+1}$, with equality only when $x_{k+1}$ is the last complete quotient. So $x_{k+1} q_k + q_{k-1} \ge a_{k+1} q_k + q_{k-1} = q_{k+1}$. The lemma gives the bound, and the sign is the sign of $(-1)^k$. If $x_{k+1} = a_{k+1}$ then $x = [a_0; \dots, a_{k+1}] = p_{k+1}/q_{k+1}$. $\square$

**Example P6.4.41 (accuracy).** For $x = 7919/2310$ and $k = 3$ the bound is nearly attained: $x - 24/7 = (7919 \cdot 7 - 24 \cdot 2310) / (2310 \cdot 7) = (55433 - 55440)/16170 = -1/2310 \approx -4.329 \cdot 10^{-4}$. The sign is $(-1)^3$. The bound is $1/(7 \cdot 327) \approx 4.369 \cdot 10^{-4}$.

The error scaled by the denominator, $|qx - p|$, is another measure, and by it too the convergents are best among the denominators below the next one.

**Theorem P6.4.42 (best approximation).** Let $x$ have the convergents $p_k / q_k$ and let $0 \le k < n$ for a finite expansion. Let $p, q$ be integers with $1 \le q < q_{k+1}$. Then $|q x - p| \ge |q_k x - p_k|$.

*Proof.* Write $(p, q)$ as an integer combination of two consecutive convergent pairs, and use the opposite signs of their errors. The determinant of the system $p = u p_k + v p_{k+1}$, $q = u q_k + v q_{k+1}$ is $\pm 1$ by the convergent theorem, so there are integers $u$ and $v$ that solve it. If $v = 0$, then $p = u p_k$ and $q = u q_k$ with $u \ge 1$, and $|q x - p| = u |q_k x - p_k| \ge |q_k x - p_k|$. If $u = 0$, then $q = v q_{k+1}$ with $q \ge 1$ forces $v \ge 1$ and $q \ge q_{k+1}$, which is false. Let $u, v$ both be nonzero. Then they have opposite signs. If $v < 0$, then $u q_k = q - v q_{k+1} > 0$, so $u > 0$. If $v > 0$, then $u q_k = q - v q_{k+1} < 0$, so $u < 0$. By the theorem on accuracy the numbers $A = q_k x - p_k$ and $B = q_{k+1} x - p_{k+1}$ do not have the same strict sign: $x - p_k/q_k$ has the sign $(-1)^k$ and $x - p_{k+1}/q_{k+1}$ has the sign $(-1)^{k+1}$, or is zero. Then $q x - p = uA + vB$, and the two terms $uA$ and $vB$ have the same weak sign. So $|q x - p| = |u||A| + |v||B| \ge |A|$, since $|u| \ge 1$. $\square$

**Example P6.4.43 (best approximation).** Let $x = 7919/2310$, and take $k = 3$ with $q_3 = 7$ and $q_4 = 327$. Over all integers $p$ and all $q$ with $7 \le q \le 326$, the least value of $|q x - p|$ is $|7x - 24| = 7/2310 \approx 0.00303$, and it is reached only at $q = 7$. For example $q = 14$ gives $|14x - 48| = 14/2310 \approx 0.00606$, and $q = 21$ gives $21/2310 \approx 0.00909$. For $k = 1$ and $2 \le q \le 4$ the least value is $|2x - 7| = 332/2310 \approx 0.1437$.

The last question is the converse: which fractions are convergents? A fraction whose error beats $1/(2q^2)$ must be one.

**Theorem P6.4.44 (Legendre).** Let $x$ be real and let $p/q$ be a fraction with $q \ge 1$ and $|x - p/q| < 1/(2q^2)$. Then $p/q$, reduced to lowest terms, is a convergent of $x$.

*Proof.* Compare $p/q$ with the last convergent whose denominator does not exceed $q$; the hypothesis forces the two to be equal. Reducing $p/q$ to lowest terms $p'/q'$ gives $q' \le q$ and $|x - p'/q'| < 1/(2q^2) \le 1/(2q'^2)$. So assume $\gcd(p, q) = 1$. Let $k$ be the largest index with $q_k \le q$. This index exists, since $q_0 = 1 \le q$. Suppose first that the expansion is finite and $k = n$. Then $q \ge q_n$. If $p/q \ne x = p_n/q_n$, then $|x - p/q| = |p_n q - p q_n| / (q q_n) \ge 1/(q q_n)$, and $1/(q q_n) \ge 1/(2q^2)$ since $2q \ge q_n$. This contradicts the hypothesis. So $p/q = p_n/q_n$. Now let $k < n$ or let the expansion be infinite, so that $q_k \le q < q_{k+1}$. By the theorem of best approximation, $|q_k x - p_k| \le |q x - p| < 1/(2q)$. So $|x - p_k/q_k| < 1/(2 q q_k)$. Suppose $p/q \ne p_k/q_k$. Then $|p/q - p_k/q_k| \ge 1/(q q_k)$, since $|p q_k - p_k q|$ is a positive integer. But the triangle inequality gives $|p/q - p_k/q_k| < 1/(2q^2) + 1/(2 q q_k) \le 1/(2 q q_k) + 1/(2 q q_k) = 1/(q q_k)$, using $q \ge q_k$. This is a contradiction. So $p/q = p_k/q_k$. In both cases $p/q$ is a convergent. $\square$

**Example P6.4.45 (Legendre).** For $x = 7919/2310$ the fractions $p/q$ in lowest terms with $q \le 326$ and $|x - p/q| < 1/(2q^2)$ are $3/1$, $7/2$ and $24/7$, all convergents. The convergent $17/5$ does not satisfy the bound, since $|x - 17/5| \approx 0.0281$ is larger than $1/50 = 0.02$, so the condition is sufficient and not necessary.

### Examples

A square root has an infinite expansion, but each complete quotient keeps a form that integer arithmetic can handle.

**Example P6.4.46 (a square root).** For a non-square integer $d$ write $x_k = (m_k + \sqrt d) / d_k$ with $m_0 = 0$ and $d_0 = 1$. Then $a_k = \lfloor x_k \rfloor$, and $m_{k+1} = a_k d_k - m_k$ and $d_{k+1} = (d - m_{k+1}^2) / d_k$.

*Proof of the recurrence.* The work is to show that $d_{k+1}$ is an integer. The complete quotient is $x_{k+1} = 1/(x_k - a_k)$, and $x_k - a_k = (\sqrt d - m_{k+1}) / d_k$ with $m_{k+1} = a_k d_k - m_k$. So $x_{k+1} = d_k / (\sqrt d - m_{k+1}) = d_k (\sqrt d + m_{k+1}) / (d - m_{k+1}^2)$, and $d_{k+1} = (d - m_{k+1}^2)/d_k$. To see that $d_{k+1}$ is an integer, assume that $d_k$ divides $d - m_k^2$. This holds for $k = 0$, since $d_0 = 1$. Then $d - m_{k+1}^2 = d - m_k^2 + 2 a_k d_k m_k - a_k^2 d_k^2$ is a multiple of $d_k$, so $d_{k+1}$ is an integer. Also $d - m_{k+1}^2 = d_k d_{k+1}$, so $d_{k+1}$ divides $d - m_{k+1}^2$, and the assumption holds for $k + 1$. $\square$

For $d = 23$ the recurrence gives the table below, and the pairs $(m_k, d_k)$ repeat with period four from $k = 1$.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| $m_k$ | 0 | 4 | 3 | 3 | 4 | 4 | 3 | 3 | 4 |
| $d_k$ | 1 | 7 | 2 | 7 | 1 | 7 | 2 | 7 | 1 |
| $a_k$ | 4 | 1 | 3 | 1 | 8 | 1 | 3 | 1 | 8 |

The expansion is $\sqrt{23} = [4; 1, 3, 1, 8, 1, 3, 1, 8, \dots]$ with the period $1, 3, 1, 8$. The theorem of Lagrange says that the expansion of $\sqrt d$ is periodic after the first term; it is not proved here. The first convergents are $4$, $5$, $19/4$, $24/5$ and $211/44$. The convergent $24/5$ at the end of the first period satisfies $24^2 - 23 \cdot 5^2 = 576 - 575 = 1$, and the convergent $1151/240$ at the end of the second period satisfies $1151^2 - 23 \cdot 240^2 = 1324801 - 1324800 = 1$.

**Example P6.4.47 (a convergent as an inverse).** The determinant identity inverts residues, as the extended algorithm does. The fraction $7919/2310$ has $p_5 q_6 - p_6 q_5 = 2266 \cdot 2310 - 7919 \cdot 661 = 1$. So $-661 \cdot 7919 \equiv 1$ modulo $2310$. Since $7919 \equiv 989$ and $-661 \equiv 1649$ modulo $2310$, the number $1649$ is the inverse of $989$ modulo $2310$. Indeed $989 \cdot 1649 = 1630861 = 706 \cdot 2310 + 1$.

### Exercises

Exercises 1 to 3 are hand expansions and an approximation by convergents. Exercises 4 to 6 concern the recurrences: a square root, the growth of the denominators, and a symmetry of continuants. Exercises 7 to 9 test the proofs of the section.

1. [M15] Expand $1234/567$ and $-29/12$ as continued fractions, and give the convergents of the first.
2. [M15] Give both expansions of $19/7$ and of $7$. Evaluate $[2; 1, 1, 4]$ as a fraction.
3. [M20] Find the fraction $p/q$ with $q \le 100$ that makes $|q x - p|$ smallest for $x = 11023/5000$. Give the convergent that you used and the reason.
4. [M25] Expand $\sqrt{13}$ by the recurrence of this section, find its period, and find the smallest solution of $p^2 - 13 q^2 = 1$ in positive integers from the convergents.
5. [M20] Show that $q_k \ge F_{k+1}$ for each continued fraction with positive integer partial quotients, and find the expansions for which equality holds for all $k$.
6. [M25] Show that $[a_n; a_{n-1}, \dots, a_0] = p_n / p_{n-1}$ for $a_0 \ge 1$. Check it for $[2; 5, 1, 2, 33]$, and show that if $a_0, \dots, a_n$ read the same in both directions, then $p_{n-1} = q_n$. Check this for $[2; 3, 1, 3, 2]$.
7. [M25] Let $x$ be irrational. Show that among two consecutive convergents at least one satisfies $|x - p/q| < 1/(2q^2)$.
8. [M22] Let $a/b$ and $c/d$ be fractions with $bc - ad = 1$ and $b, d \ge 1$. Show that each fraction strictly between them has a denominator at least $b + d$, and that the mediant $(a + c)/(b + d)$ lies strictly between them.
9. [M22] Show that $|x - p_k/q_k| > 1/(q_k (q_{k+1} + q_k))$ for each convergent with $k < n$ of the expansion of $x$. Check it for $x = 7919/2310$ and $k = 3$.

### Lean

Mathlib has the generalized continued fraction `GenContFract` with its expansion `GenContFract.of` and convergents `GenContFract.convs`. The theorem of Legendre is there as `Real.exists_rat_eq_convergent`: for a rational $q$ with $|\xi - q| < 1/(2 \cdot \mathrm{den}(q)^2)$ it gives an index $n$ with $q$ equal to `Real.convergent` $\xi$ $n$. Mathlib does not state the theorems on two expansions and on best approximation in the form given here.

### Notes and history

The expansion of a rational number by repeated division is the algorithm of Euclid, and continued fractions in the modern form go back to Euler and Lagrange. Chapter 12 of P2 and Section 4.5.3 of TAOCP treat the quotients of Euclid's algorithm and the continuants, and `GaGe13` and `Sho09` treat the expansion in their chapters on Euclid's algorithm. Here the theorem of Legendre is proved from the theorem of best approximation, and the theorem on rational numbers rests on the strict inequality $t > 1$ for the tail.
