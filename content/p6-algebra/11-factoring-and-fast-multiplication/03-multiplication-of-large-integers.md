---
title: Multiplication of large integers and Newton's method
sources: [Sho09, GaGe13, Knu97b]
reads_with: [GaGe13:8, Sho09:20]
requires: [P1, P6.3, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Multiplication of large integers and Newton's method

### Statement

An integer written in base $B$ is the value at $B$ of a polynomial whose coefficients are the digits. The product of two integers is then the value at $B$ of the product of the polynomials, and the coefficients of that product are not digits, because they can reach $N(B-1)^2$. The fast transform of the previous section computes the coefficients, and a pass of carries turns them back into digits. The transform is carried out modulo a prime $p$ larger than every coefficient, so that no coefficient is lost.

**Theorem P6.11.60 (integer product by the transform).** Let $B \ge 2$, let $u = \sum_{i<N} u_i B^i$ and $v = \sum_{i<N} v_i B^i$ with digits $0 \le u_i, v_i \le B - 1$, and let $n = 2^m \ge 2N$. Let $p$ be a prime with $p > N(B-1)^2$ and let $\omega \in \mathbb{F}_p$ be a principal $n$-th root of unity, with $\omega^{n/2} = -1$ (so $n \mid p - 1$). Compute $\hat u$ and $\hat v$ with the fast transform over $\mathbb{F}_p$ of the digit lists padded with zeros to length $n$, multiply them componentwise, and apply the inverse transform. The result is the list $(c_k)$ with $c_k = \sum_{i + j = k} u_i v_j$ as integers, and $uv = \sum_k c_k B^k$. The digits of $uv$ follow by the carries
$$s_k = c_k + \lfloor s_{k-1} / B \rfloor,\quad d_k = s_k \bmod B,\qquad s_{-1} = 0,$$
which need $O(n)$ operations on integers of at most $\log_2 (p + p/B)$ bits.

The number of operations in $\mathbb{F}_p$ is $O(n \log n)$ by the theorem on the fast transform, and each is an operation on integers of $\log_2 p$ bits. When the digits are bits, $p$ is of order $N$, so the multiplication of two integers of $N$ bits by this method costs $O(N \log N)$ operations on numbers of $O(\log N)$ bits. That is not yet a bound for bit operations, because the operations in $\mathbb{F}_p$ are themselves multiplications.

The cost of the transform as it stands is limited by the multiplications in $\mathbb{F}_p$. Schönhage and Strassen removed the limitation by doing the transform in a ring where the roots of unity are powers of $2$.

**Theorem P6.11.61 (Schönhage and Strassen; stated, not proved).** Two integers of $n$ bits can be multiplied with $O(n \log n \log\log n)$ bit operations.

The idea is to work in $\mathbb{Z}/(2^t + 1)$, in which $2^t = -1$. By the lemma on powers of $2$ in Section 11.2, $\omega = 2^{2t/n}$ is a principal $n$-th root of unity there whenever $n$ is a power of $2$ dividing $2t$ (Exercise 8). A multiplication by a power of $\omega$ is a shift of the binary representation and a reduction, so the transform needs no true multiplications, only the $n$ pointwise products, and these are products of numbers of about $\sqrt n$ bits, to which the method is applied again. The recursion has depth $O(\log\log n)$, and this gives the bound. A full proof, with the choice of the parameters, is in Section 4.3.3 of TAOCP.

Division is not harder than multiplication, up to a constant. The key is Newton's method for the reciprocal.

**Theorem P6.11.62 (Newton's iteration for the reciprocal of a real number).** Let $a > 0$ and $x_{k+1} = x_k (2 - a x_k)$, and put $e_k = 1 - a x_k$. Then $e_{k+1} = e_k^2$, so $e_k = e_0^{2^k}$. The iteration converges to $1/a$ if and only if $|e_0| < 1$, that is, if and only if $0 < x_0 < 2/a$. In that case the number of correct digits doubles at each step.

The same iteration works for power series, with the precision $x^m$ in place of a decimal precision.

**Theorem P6.11.63 (Newton's iteration for the inverse of a power series).** Let $f \in R[x]$ with $f(0) = 1$ (or $f(0)$ a unit; the case $f(0) = 1$ is shown). Put $g_0 = 1$ and $g_{k+1} = g_k (2 - f g_k) \bmod x^{2^{k+1}}$. Then $f g_k \equiv 1 \pmod{x^{2^k}}$ for every $k$. If $M(n)$ bounds the cost of a product of two polynomials of fewer than $n$ coefficients and $M(2n) \ge 2M(n)$, then the inverse of $f$ modulo $x^n$, $n = 2^k$, is computed with fewer than $4M(n)$ operations.

**Theorem P6.11.64 (division with remainder by Newton's method).** Let $f, g \in R[x]$ with $g$ monic of degree $n$ and $\deg f = m \ge n$, and $k = m - n$. Let $\mathrm{rev}_d(h) = x^d h(1/x)$ be the reversal of a polynomial regarded as having degree at most $d$. Then the quotient of $f$ by $g$ is $q = \mathrm{rev}_k(t)$, where $t = \mathrm{rev}_m(f) \cdot (\mathrm{rev}_n(g))^{-1} \bmod x^{k+1}$, and the remainder is $r = f - qg$. The cost is that of one inverse of a power series modulo $x^{k+1}$ and two products, so a constant multiple of $M(m)$.

**Corollary P6.11.65 (division of integers).** The same procedure divides an integer by an integer. If a product of two $n$-bit integers costs $M(n)$ with $M(2n) \ge 2M(n)$, then the reciprocal of an $n$-bit integer to $n$ bits, and so the quotient, cost $O(M(n))$ bit operations. Newton's iteration for the real number $1/a$ doubles the number of correct bits at each step, the working precision is doubled before each step, and the same sum as for series gives a constant factor.

### Proof

*Proof of the theorem (integer product by the transform).* Each $c_k$ is a sum of at most $N$ products of digits, each at most $(B-1)^2$, so $0 \le c_k \le N(B-1)^2 < p$. The polynomial product has degree at most $2N - 2 < n$, so the cyclic convolution of the padded lists is the list of its coefficients (Corollary on products of polynomials in Section 11.2), computed in $\mathbb{F}_p$. A residue below $p$ is determined by its class, so the residues are the integers $c_k$. The identity $uv = \sum_k c_k B^k$ is the product of the two polynomials evaluated at $B$. For the carries, let $s_k$ be as defined and $d_k = s_k \bmod B$. Then $s_k = d_k + B \lfloor s_k / B \rfloor$, so $\sum_{k \le K} c_k B^k = \sum_{k \le K} d_k B^k + B^{K+1} \lfloor s_K / B \rfloor$ by induction on $K$, and the last carry vanishes after the top positions. $\square$

*Proof of the theorem (Newton's iteration for the reciprocal of a real number).* $1 - a x_{k+1} = 1 - 2 a x_k + a^2 x_k^2 = (1 - a x_k)^2$. So $e_k = e_0^{2^k}$, which tends to $0$ when $|e_0| < 1$, grows without bound when $|e_0| > 1$, and stays at $1$ in absolute value when $|e_0| = 1$, so the iteration does not converge. The condition $|1 - a x_0| < 1$ is $0 < x_0 < 2/a$. $\square$

*Proof of the theorem (Newton's iteration for the inverse of a power series).* For $k = 0$ the claim is $f g_0 \equiv 1 \pmod x$, true because $f(0) = 1$. Suppose $f g_k = 1 - x^m h$ with $m = 2^k$. Then $f \cdot g_k (2 - f g_k) = (1 - x^m h)(1 + x^m h) = 1 - x^{2m} h^2$, so the untruncated $g_k(2 - f g_k)$ is congruent to an inverse modulo $x^{2m}$, and so is the truncation. For the cost: the step from precision $m$ to $2m$ needs two products of polynomials of fewer than $2m$ coefficients ($f$ truncated at $x^{2m}$ times $g_k$, then $g_k$ times $2 - f g_k$), so at most $2M(2m)$ operations, plus $O(m)$ additions. Summing over $2m = 2, 4, \dots, n$ and using $M(2n) \ge 2M(n)$ gives $\sum 2M(n/2^j) \le 2M(n)(1 + \tfrac12 + \tfrac14 + \cdots) < 4M(n)$, and the additions add the term $O(n)$ which is absorbed since $M(n) \ge n$ for the linear operations of any product. $\square$

*Proof of the theorem (division with remainder by Newton's method).* Write $f = qg + r$ with $\deg q = k$ and $\deg r \le n - 1$. Replace $x$ by $1/x$ and multiply by $x^m$: $\mathrm{rev}_m(f) = \mathrm{rev}_k(q) \mathrm{rev}_n(g) + x^{m - n + 1} \mathrm{rev}_{n-1}(r)$, because $x^m r(1/x) = x^{m - n + 1} \cdot x^{n-1} r(1/x)$. Reduce modulo $x^{k+1}$, and the last term vanishes since $m - n + 1 = k + 1$. The series $\mathrm{rev}_n(g)$ has constant term $1$ because $g$ is monic, so it is invertible modulo $x^{k+1}$, and $\mathrm{rev}_k(q) \equiv \mathrm{rev}_m(f)\, \mathrm{rev}_n(g)^{-1} \pmod{x^{k+1}}$. Since $\mathrm{rev}_k(q)$ has degree at most $k$, it equals $t$, and $q = \mathrm{rev}_k(t)$. The cost is the inverse, the product $\mathrm{rev}_m(f) \cdot \mathrm{rev}_n(g)^{-1}$ and the product $qg$. $\square$

### Examples

**Example P6.11.66 (base $100$, a prime of the form $c \cdot 2^k + 1$).** Multiply $u = 12345678$ by $v = 87654321$. In base $B = 100$ there are $N = 4$ digits, written low digit first: $u = (78, 56, 34, 12)$ and $v = (21, 43, 65, 87)$. The bound is $N(B-1)^2 = 4 \cdot 9801 = 39204$. Take $p = 65537 = 2^{16} + 1$, $n = 8$ and $\omega = 16$, since $16^4 = 65536 = -1$. Pad the digits to length $8$. The transforms are
$$\hat u = (180, 58830, 11308, 24331, 44, 24271, 54317, 23954),$$
$$\hat v = (216, 46016, 54229, 29827, 65493, 52843, 11220, 2472),$$
and the componentwise product is $(38880, 49958, 57360, 29536, 63601, 58900, 8177, 34377)$. The inverse transform uses $\omega^{-1} = 61441$ and $n^{-1} = 57345$ and returns
$$c = (1638, 4530, 8192, 12140, 7598, 3738, 1044, 0).$$
For instance $c_0 = 78 \cdot 21 = 1638$ and $c_3 = 78 \cdot 87 + 56 \cdot 65 + 34 \cdot 43 + 12 \cdot 21 = 6786 + 3640 + 1462 + 252 = 12140$. All entries are below $39204 < 65537$. The carries give the digits $(38, 46, 37, 22, 20, 15, 82, 10)$ with no carry out of the last position, and reading from the top, $uv = 10\,82\,15\,20\,22\,37\,46\,38$, that is $1082152022374638$, which is the product.

**Example P6.11.67 (no wrap, a hand run of the carries).** With $B = 10$ take $u = 987$ and $v = 654$. The convolution of the digit lists $(7, 8, 9)$ and $(4, 5, 6)$ is $(28, 67, 118, 93, 54)$. The carries are: $28 \to$ digit $8$, carry $2$; $67 + 2 = 69 \to 9$, carry $6$; $118 + 6 = 124 \to 4$, carry $12$; $93 + 12 = 105 \to 5$, carry $10$; $54 + 10 = 64 \to 4$, carry $6$; then the digit $6$. So $uv = 645498$.

**Example P6.11.68 (when the prime is too small).** If $p \le N(B-1)^2$ the coefficients can exceed $p$ and the result is wrong. For $B = 100$ and $N = 4$, the coefficient $c_3$ above is $12140$; the prime $p = 257$ would return $12140 \bmod 257 = 12140 - 47 \cdot 257 = 61$.

**Example P6.11.69.** Take $a = 7/10$, so $1/a = 10/7 = 1.428571\ldots$, and $x_0 = 3/2$. Then $e_0 = 1 - 1.05 = -0.05$, and the errors are $e_1 = 0.0025$, $e_2 = 6.25 \cdot 10^{-6}$, $e_3 \approx 3.9 \cdot 10^{-11}$ and $e_4 \approx 1.5 \cdot 10^{-21}$. The relative error of $x_k$ is $|e_k|$, since $x_k = (1 - e_k)/a$.

**Example P6.11.70 (an inverse over $\mathbb{F}_7$).** Let $f = 1 + 3x + 5x^2 + 2x^3$. Start with $g_0 = 1$. At precision $x^2$, $f g_0 \equiv 1 + 3x$, so $g_1 = 1 \cdot (2 - 1 - 3x) = 1 - 3x = 1 + 4x$. At precision $x^4$, $f g_1 = (1 + 3x + 5x^2 + 2x^3)(1 + 4x) = 1 + 7x + 17x^2 + 22x^3 \equiv 1 + 3x^2 + x^3$. So $2 - f g_1 = 1 - 3x^2 - x^3 = 1 + 4x^2 + 6x^3$, and $g_2 = (1 + 4x)(1 + 4x^2 + 6x^3) \equiv 1 + 4x + 4x^2 + (6 + 16)x^3 = 1 + 4x + 4x^2 + x^3$. Indeed $f g_2 \equiv 1 \pmod {x^4}$, as $(1 + 3x + 5x^2 + 2x^3)(1 + 4x + 4x^2 + x^3) = 1 + 7x + 21x^2 + 35x^3 + \cdots$ and $7, 21, 35$ vanish modulo $7$.

**Example P6.11.71 (a geometric series).** The inverse of $1 - x$ over $\mathbb{F}_7$ is $1 + x + \cdots + x^{n-1}$ modulo $x^n$. Newton's steps give $1 + x$, then $1 + x + x^2 + x^3$, then $1 + x + \cdots + x^7$: from $g = 1 + x + \cdots + x^{m-1}$, $(1 - x) g = 1 - x^m$ and $g(1 + x^m) = 1 + \cdots + x^{2m - 1}$.

**Example P6.11.72 (a division over $\mathbb{F}_7$).** Divide $f = 3 + x + 4x^2 + x^3 + 5x^4 + 2x^5 + 6x^6 + 3x^7$ by $g = x^3 + 5x + 2$. Here $m = 7$, $n = 3$ and $k = 4$. The reversal of $g$ is $1 + 5x^2 + 2x^3$, whose inverse modulo $x^5$ is $1 + 2x^2 + 5x^3 + 4x^4$. The reversal of $f$ has the coefficients $(3, 6, 2, 5, 1, 4, 1, 3)$ from $x^0$ up. The product, truncated to five terms, is $3 + 6x + x^2 + 4x^3 + 5x^4$, and its reversal is $q = 5 + 4x + x^2 + 6x^3 + 3x^4$. Hence $f = q g + r$ with $r = 3x + 3x^2$, as $f - qg$ confirms.

**Example P6.11.73 (Newton for a square root).** Let $f = 1 + x$ over $\mathbb{F}_7$ and use $g \leftarrow (g + f/g)/2$, where $2^{-1} = 4$. From $g_0 = 1$ one gets $g_1 = 1 + 4x$ modulo $x^2$. Modulo $x^4$, $f / g_1 = 1 + 4x + 5x^2 + x^3$, so $g_2 = 4 (2 + x + 5x^2 + x^3) = 1 + 4x + 6x^2 + 4x^3$. Indeed $g_2^2 \equiv 1 + x \pmod{x^4}$, since $(1 + 4x + 6x^2 + 4x^3)^2 = 1 + 8x + (16 + 12)x^2 + (8 + 48)x^3 + \cdots$ and $8 \equiv 1$, $28 \equiv 0$, $56 \equiv 0$ modulo $7$.

**Example P6.11.74 (squaring and multiplying).** A product reduces to two squares: $ab = ((a + b)^2 - (a - b)^2)/4$, and for $12 \cdot 7$ this is $(19^2 - 5^2)/4 = (361 - 25)/4 = 84$. So squaring is as hard as multiplication up to a constant factor.

### Exercises

Exercises 1, 2 and 4 are short computations with the results of this section. Exercises 3, 5 and 6 test Newton's iteration for the real reciprocal, for the square root of a series, and for the division of polynomials. Exercises 7 and 8 are about the cost and the choice of the ring.

1. [M20] Find the least prime $p$ with $8 \mid p - 1$ that can be used for multiplying integers of $N = 3$ digits in base $B = 100$ with $n = 8$, and find a principal $8$-th root of unity in $\mathbb{F}_p$.
2. [10] Multiply $987$ by $654$ with the convolution of digits $(7, 8, 9)$ and $(4, 5, 6)$ and the carries, and check the product.
3. [M22] For $a = 7/10$ decide whether Newton's iteration $x_{k+1} = x_k(2 - a x_k)$ converges for $x_0 = 3$, for $x_0 = 2$ and for $x_0 = 1$. Give $e_0$ in each case and the limit or the behaviour.
4. [M20] Show that Newton's iteration for the inverse of $1 - x$ over any ring gives, at each step, the truncation of the geometric series $1 + x + \cdots + x^{2^k - 1}$.
5. [M25] Use Newton's iteration $g \leftarrow (g + f/g)/2$ to find the square root of $f = 1 + x$ over $\mathbb{F}_7$ modulo $x^4$, and check the result. Show that, if $g^2 \equiv f \pmod{x^m}$, then $g' = (g + f/g)/2$ satisfies $g'^2 \equiv f \pmod{x^{2m}}$.
6. [M25] By the method of reversal, over $\mathbb{F}_5$ divide $f = 1 + 2x^2 + 3x^3 + x^5 + 4x^6 + x^7$ (coefficients from $x^0$ up: $1, 0, 2, 3, 0, 1, 4, 1$) by $g = x^3 + 2x^2 + x + 3$, and give the quotient and the remainder.
7. [M22] Show that if $M(2n) \ge 2M(n)$, then the sum of $M(2^j)$ over $j \le k$ is at most $2M(2^k)$, and use it to show that the cost of the Newton iteration for the reciprocal of a power series modulo $x^n$ is below $4M(n)$.
8. [M25] Show that in $\mathbb{Z}/(2^t + 1)$ the element $2^{2t/n}$ is a principal $n$-th root of unity for each power of two $n$ dividing $2t$ with $n \ge 2$, and give the three roots for $t = 8$ and $n = 4, 8, 16$.

### Lean

No statement in the project (not yet stated). Mathlib has the geometric sum of a primitive root (`IsPrimitiveRoot.geom_sum_eq_zero`), which is the principal property over a domain, but not the convolution theorem, the carries of an integer product, or Newton's iteration for power series, so the proofs of this section are on paper.

### Notes and history

The use of the fast transform for integers is due to Schönhage and Strassen, 1971, who gave the bound $O(n \log n \log\log n)$, which held for about fifty years. In 2019 Harvey and van der Hoeven proved that $O(n \log n)$ bit operations suffice. Newton's method for the reciprocal and for the division of series is classical, and Section 4.3.3 of TAOCP treats the multiplication of large integers in detail, while Section 4.7 treats the operations on power series, including the inverse and the quotient. `Sho09` presents the fast division by reversal and Newton's iteration, and `GaGe13` gives the costs of the basic operations in terms of the cost $M(n)$ of the multiplication.
