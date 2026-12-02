---
title: The matrix form of the continuant
sources: [GKP94, Knu97]
reads_with: [GKP94:6.7]
requires: [P1, P2.10]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The matrix form of the continuant

### Statement

The recurrence uses only the last two values, so adding a variable to a continuant is a multiplication by a matrix of order two. A product of such matrices has four continuants as entries, and the rules of the determinant and of the transpose turn into identities for continuants.

**Definition P2.12.17 (the matrix of a variable).** For a number $x$ let
$$M(x) = \begin{pmatrix} x & 1 \\ 1 & 0 \end{pmatrix}.$$
The determinant of $M(x)$ is $-1$, and $M(x)$ is symmetric.

**Example P2.12.18.** $M(2)M(3) = \begin{pmatrix}2 & 1\\1 & 0\end{pmatrix}\begin{pmatrix}3 & 1\\1 & 0\end{pmatrix} = \begin{pmatrix}7 & 2\\3 & 1\end{pmatrix}$.

**Example P2.12.19.** $M(1)^n = \begin{pmatrix}F_{n+1} & F_n\\F_n & F_{n-1}\end{pmatrix}$ is the matrix form of Section 10.1 and of TAOCP eq. 1.2.8(5), for $n \ge 1$. For $n = 4$ it is $\begin{pmatrix}5 & 3\\3 & 2\end{pmatrix}$.

**Method (the product of the matrices of a list).** To find $M(x_1)M(x_2)\cdots M(x_n)$ multiply from the left to the right. The matrix after step $i$ is the product of the first $i$ matrices, and step $i$ costs eight multiplications and four additions. The first row of the matrix after step $i$ is the pair $(u, v)$ of the Method of Section 12.1.

Here is the run for $(2, 3, 4)$.
$$M(2)M(3) = \begin{pmatrix}7 & 2\\3 & 1\end{pmatrix}, \qquad M(2)M(3)M(4) = \begin{pmatrix}7 & 2\\3 & 1\end{pmatrix}\begin{pmatrix}4 & 1\\1 & 0\end{pmatrix} = \begin{pmatrix}30 & 7\\13 & 3\end{pmatrix}.$$
The four entries are $K(2, 3, 4) = 30$, $K(2, 3) = 7$, $K(3, 4) = 13$ and $K(3) = 3$.

**Theorem P2.12.20 (the matrix form).** For $n \ge 1$,
$$M(x_1)M(x_2)\cdots M(x_n) = \begin{pmatrix} K(x_1, \dots, x_n) & K(x_1, \dots, x_{n-1})\\ K(x_2, \dots, x_n) & K(x_2, \dots, x_{n-1})\end{pmatrix}.$$

Lean: not stated.

*Proof.* Multiplying on the right by $M(x_n)$ turns a row $(a, b)$ into $(ax_n + b, a)$, the step of the recurrence, so induct on $n$. For $n = 1$ the right side is $\begin{pmatrix}x_1 & 1\\1 & 0\end{pmatrix}$, since $K() = 1$ and $K$ of a list of length $-1$ is $0$. Let $n \ge 2$ and multiply the matrix for $n - 1$ on the right by $M(x_n)$. The top row of the product is
$$\bigl(K(x_1, \dots, x_{n-1})x_n + K(x_1, \dots, x_{n-2}),\ K(x_1, \dots, x_{n-1})\bigr),$$
which is $(K(x_1, \dots, x_n), K(x_1, \dots, x_{n-1}))$ by the recurrence. The bottom row is
$$\bigl(K(x_2, \dots, x_{n-1})x_n + K(x_2, \dots, x_{n-2}),\ K(x_2, \dots, x_{n-1})\bigr),$$
which is $(K(x_2, \dots, x_n), K(x_2, \dots, x_{n-1}))$. $\square$

The determinant gives the first identity.

**Corollary P2.12.21 (the determinant identity).** For $n \ge 1$,
$$K(x_1, \dots, x_n)\,K(x_2, \dots, x_{n-1}) - K(x_1, \dots, x_{n-1})\,K(x_2, \dots, x_n) = (-1)^n.$$
If the $x_i$ are integers, then $\gcd(K(x_1, \dots, x_n), K(x_2, \dots, x_n)) = 1$ and $\gcd(K(x_1, \dots, x_n), K(x_1, \dots, x_{n-1})) = 1$.

Lean: not stated.

*Proof.* The determinant of a product is the product of the determinants, and each factor has the determinant $-1$. The determinant of the matrix of the theorem is the left side of the identity. For integers, the identity writes $\pm1$ as an integer combination of $K(x_1, \dots, x_n)$ and $K(x_2, \dots, x_n)$, and as an integer combination of $K(x_1, \dots, x_n)$ and $K(x_1, \dots, x_{n-1})$. So the common divisors divide $1$. $\square$

**Example P2.12.22.** For $(2, 3, 4)$: $30 \cdot 3 - 7 \cdot 13 = 90 - 91 = -1 = (-1)^3$. With all $x_i = 1$ the identity is Cassini's identity $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$.

The transpose reverses the order of a product, and each factor is symmetric.

**Corollary P2.12.23 (the symmetry from the matrices).** $K(x_1, \dots, x_n) = K(x_n, \dots, x_1)$, and $K(x_2, \dots, x_n) = K(x_1, \dots, x_{n-1})$ if the list is a palindrome, that is $x_i = x_{n+1-i}$ for all $i$.

Lean: not stated.

*Proof.* Each $M(x)$ is symmetric, so the transpose of $M(x_1)\cdots M(x_n)$ is $M(x_n)\cdots M(x_1)$. The transpose swaps the two off-diagonal entries and keeps the top left entry. So the top left entries agree, and the top right entry of one matrix is the bottom left entry of the other. For a palindrome, the two matrices are equal. $\square$

**Example P2.12.24.** For $(1, 2, 1)$: $K(2, 1) = 3 = K(1, 2)$, and the matrix product is $\begin{pmatrix}4 & 3\\3 & 2\end{pmatrix}$ which is symmetric.

Cutting a product in two gives the addition law of Section 12.1 again.

**Corollary P2.12.25 (the addition law from the matrices).** The addition law of Theorem P2.12.12 is the top left entry of $\bigl(M(x_1)\cdots M(x_m)\bigr)\bigl(M(x_{m+1})\cdots M(x_{m+n})\bigr)$, and the other three entries give the same law for the lists with one end shortened.

Lean: not stated.

*Proof.* The top left entry of a product $AB$ is $A_{11}B_{11} + A_{12}B_{21}$. By Theorem P2.12.20, $A_{11} = K(x_1, \dots, x_m)$, $A_{12} = K(x_1, \dots, x_{m-1})$, $B_{11} = K(x_{m+1}, \dots, x_{m+n})$ and $B_{21} = K(x_{m+2}, \dots, x_{m+n})$. The product is $M(x_1)\cdots M(x_{m+n})$, and its top left entry is $K(x_1, \dots, x_{m+n})$. $\square$

For equal variables the product is a power of one matrix, which can be squared; this gives a doubling rule, and the characteristic equation gives a closed form.

**Theorem P2.12.26 (continuants of equal variables).** Let $K_n(x) = K(x, \dots, x)$ with $n$ variables, so $K_0 = 1$, $K_1 = x$ and $K_{-1} = 0$. Then
$$M(x)^n = \begin{pmatrix}K_n & K_{n-1}\\K_{n-1} & K_{n-2}\end{pmatrix}, \qquad K_nK_{n-2} - K_{n-1}^2 = (-1)^n,$$
$$K_{2n} = K_n^2 + K_{n-1}^2, \qquad K_{2n+1} = K_n(K_{n+1} + K_{n-1}).$$
If $x^2 + 4 \ne 0$ and $r_1, r_2$ are the two roots of $r^2 = xr + 1$, then
$$K_n(x) = \frac{r_1^{n+1} - r_2^{n+1}}{r_1 - r_2}.$$

Lean: not stated.

*Proof.* The first formula is Theorem P2.12.20 with equal variables, and the second is its determinant, since $\det M(x)^n = (-1)^n$. For the third, $M(x)^{2n} = (M(x)^n)^2$ and the top left entry of the square is $K_n^2 + K_{n-1}^2$. For the fourth, $M(x)^{2n+1} = M(x)^nM(x)^{n+1}$ and the top left entry is $K_nK_{n+1} + K_{n-1}K_n$. For the closed form, the two roots are different when $x^2 + 4 \ne 0$, since their difference is $\pm\sqrt{x^2 + 4}$. Let $G_n$ be the right side. Then $G_0 = 1$ and $G_1 = r_1 + r_2 = x$. Both $G_n$ and $K_n$ satisfy $y_n = xy_{n-1} + y_{n-2}$, because $r_i^{n+1} = xr_i^n + r_i^{n-1}$. So they agree for all $n$. $\square$

**Example P2.12.27.** For $x = 1$ the roots are $\phi$ and $-1/\phi$ with $\phi = (1 + \sqrt5)/2$, and the closed form is Binet's formula for $F_{n+1}$. For $x = 2$ the roots are $1 \pm \sqrt2$, and $K_n(2) = 1, 2, 5, 12, 29, 70, 169, 408$ are the Pell numbers. The doubling rule gives $K_6(2) = K_3^2 + K_2^2 = 144 + 25 = 169$.

The determinant identity involves the two ends of a list. Euler's general identity generalizes it to a block in the middle.

**Theorem P2.12.28 (Euler's general identity).** Let $1 \le j \le k + 1$ and $k \le n$. Then
$$K(x_1, \dots, x_k)\,K(x_j, \dots, x_n) - K(x_1, \dots, x_n)\,K(x_j, \dots, x_k) = (-1)^{k-j}\,K(x_1, \dots, x_{j-2})\,K(x_{k+2}, \dots, x_n).$$
Here $K(x_1, \dots, x_{j-2}) = 0$ if $j = 1$, and $K(x_{k+2}, \dots, x_n) = 0$ if $k = n$.

Lean: not stated.

*Proof.* The idea is to cut the product in three blocks, so that the left side becomes $u^T(\cdots)v$ with a matrix in the middle that is a multiple of $\det Q$. Split the list in three parts. Let $P = M(x_1)\cdots M(x_{j-1})$, $Q = M(x_j)\cdots M(x_k)$ and $R = M(x_{k+1})\cdots M(x_n)$, where an empty product is the identity matrix. Let $e_1 = (1, 0)^T$ and $e_2 = (0, 1)^T$. By Theorem P2.12.20 the first row of $P$ is $u^T = (K(x_1, \dots, x_{j-1}),\ K(x_1, \dots, x_{j-2}))$ and the first column of $R$ is $v = (K(x_{k+1}, \dots, x_n),\ K(x_{k+2}, \dots, x_n))^T$. This holds also for the empty products, by the conventions on $K()$ and on the lists of length $-1$. The four continuants of the identity are top left entries: $K(x_1, \dots, x_k) = u^TQe_1$, $K(x_j, \dots, x_n) = e_1^TQv$, $K(x_1, \dots, x_n) = u^TQv$ and $K(x_j, \dots, x_k) = Q_{11}$. So the left side of the identity is $u^T(Qe_1e_1^TQ - Q_{11}Q)v$. For $Q = \begin{pmatrix}a & b\\c & d\end{pmatrix}$,
$$Qe_1e_1^TQ = \begin{pmatrix}a^2 & ab\\ac & bc\end{pmatrix}, \qquad Q_{11}Q = \begin{pmatrix}a^2 & ab\\ac & ad\end{pmatrix},$$
and the difference is $-\det(Q)\,e_2e_2^T$. So the left side is $-\det(Q)\,u_2v_2$ with $u_2 = K(x_1, \dots, x_{j-2})$ and $v_2 = K(x_{k+2}, \dots, x_n)$. The matrix $Q$ is a product of $k - j + 1$ matrices $M$, so $\det Q = (-1)^{k-j+1}$, and $-\det Q = (-1)^{k-j}$. $\square$

**Example P2.12.29.** For $n = 7$, all $x_i = 1$, $j = 3$ and $k = 5$: $K(1^5)K(1^5) - K(1^7)K(1^3) = 64 - 63 = 1$, and the right side is $(-1)^2K(x_1)K(x_7) = 1$.

### Proof

The proofs read the recurrence as a matrix product. The determinant gives Cassini's identity in a general form, the transpose gives the symmetry, and cutting the product into blocks gives the addition law. Powers of one matrix give the polynomials $K_n(x)$, whose closed form is the usual solution of a recurrence of order two.

### Examples

**Example P2.12.30.** The numbers $K_n(3)$ are $1, 3, 10, 33, 109, 360$. The closed form uses the roots $(3 \pm \sqrt{13})/2$. The doubling rule gives $K_4(3) = K_2^2 + K_1^2 = 100 + 9 = 109$.

**Example P2.12.31.** A zero in a list merges its two neighbours: $M(a)M(0)M(b) = \begin{pmatrix}a & 1\\1 & 0\end{pmatrix}\begin{pmatrix}0 & 1\\1 & 0\end{pmatrix}\begin{pmatrix}b & 1\\1 & 0\end{pmatrix} = M(a + b)$, so the neighbours become one entry that is their sum. Hence $K(1, 2, 0, 3, 4) = K(1, 5, 4) = 1 \cdot 5 \cdot 4 + 1 + 4 = 25$.

### Exercises

Exercise 1 is a hand computation with the matrices. Exercises 2, 3 and 4 prove the symmetry, a determinant form of $K$ and the rule for a zero, and Exercises 5 to 7 work with the powers $K_n(x)$. Exercise 8 combines the determinant identity with parity, and Exercise 9 recovers two earlier results from Euler's general identity.

1. [10] Compute $M(1)M(2)M(3)$ and read $K(1, 2, 3)$, $K(1, 2)$, $K(2, 3)$ and $K(2)$ from it. Check the determinant.
2. [M15] Prove $K(x_1, \dots, x_n) = K(x_n, \dots, x_1)$ with the transpose of a product, and give a list for which $K(x_2, \dots, x_n) \ne K(x_1, \dots, x_{n-1})$.
3. [M20] Prove that $K(x_1, \dots, x_n)$ is the determinant of the $n \times n$ matrix that has $x_i$ at the place $(i, i)$, $1$ at the places $(i, i+1)$, $-1$ at the places $(i+1, i)$ and $0$ elsewhere.
4. [M20] Prove that $K(x_1, \dots, x_i, 0, y_1, \dots, y_j) = K(x_1, \dots, x_{i-1}, x_i + y_1, y_2, \dots, y_j)$ for $i, j \ge 1$.
5. [M20] Prove $K_n(x)K_{n-2}(x) - K_{n-1}(x)^2 = (-1)^n$ from the matrix $M(x)^n$ and find $K_{4}(x)K_{2}(x) - K_{3}(x)^2$ by the formula.
6. [M22] Prove the doubling rules $K_{2n} = K_n^2 + K_{n-1}^2$ and $K_{2n+1} = K_n(K_{n+1} + K_{n-1})$, and compute $K_{12}(1) = F_{13}$ from $K_6(1)$ and $K_5(1)$.
7. [M20] Prove that $K_n(2)$ is the integer nearest to $(1 + \sqrt2)^{n+1}/(2\sqrt2)$ for $n \ge 0$.
8. [M22] Let the $x_i$ be integers and let $n \ge 1$. Prove that $K(x_1, \dots, x_n)$ and $K(x_1, \dots, x_{n-1})$ are coprime, and that $K(x_1, \dots, x_n)$ is odd or $K(x_1, \dots, x_{n-1})$ is odd.
9. [M15] Deduce the determinant identity of Corollary P2.12.21 from Theorem P2.12.28 with $k = n - 1$ and $j = 2$, and deduce the addition law of Theorem P2.12.12 from the case $j = k + 1$.

### Lean

The matrices $M(x)$ and the product formula have no Lean statement in this form. The powers of $M(1)$ and Cassini's identity for the Fibonacci numbers are in Chapter 10.

### Notes and history

The matrix form of the Fibonacci recurrence is old, and the matrices $M(x)$ change a continued fraction by one quotient; P6 uses them in the theory of continued fractions.

TAOCP gives the matrix form of the Fibonacci numbers as eq. 1.2.8(5), which is the case $x_i = 1$ of the theorem on the matrix form; the exercises of 1.2.8 on continuants have their solutions in X1.
