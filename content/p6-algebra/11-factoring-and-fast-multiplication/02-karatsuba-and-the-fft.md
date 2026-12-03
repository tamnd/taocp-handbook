---
title: Karatsuba's method and the fast Fourier transform
sources: [Sho09, GaGe13, Knu97b]
reads_with: [GaGe13:8, Sho09:20]
requires: [P1, P6.3, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Karatsuba's method and the fast Fourier transform

### Statement

The schoolbook product of two polynomials with $n$ coefficients each uses $n^2$ multiplications of coefficients, and the schoolbook product of two integers of $n$ digits uses $n^2$ products of digits. For a long time this was thought to be the best possible. Two ideas show that it is not. The first saves one product out of four in a way that can be repeated. The second changes what is multiplied: a polynomial is replaced by its list of values, and a product of polynomials is a product of values, one multiplication for each value.

The saving of the first idea is already visible for two coefficients. The product $(a_0 + a_1 x)(b_0 + b_1 x)$ is $a_0 b_0 + (a_0 b_1 + a_1 b_0) x + a_1 b_1 x^2$, which seems to need four products. But $(a_0 + a_1)(b_0 + b_1) - a_0 b_0 - a_1 b_1 = a_0 b_1 + a_1 b_0$, so three products and a few additions suffice. When the $a_i$ and $b_i$ are themselves long polynomials the saving is repeated at every level.

**Algorithm P6.11.23 (Karatsuba).** The input is two lists $a, b$ of $n$ elements of a commutative ring $R$, where $n$ is a power of $2$, and the output is the list of the $2n - 1$ coefficients of the product of the polynomials $a_0 + a_1 x + \cdots$ and $b_0 + b_1 x + \cdots$.

Node: none · Lean: not yet stated

```text
karatsuba(a, b, n):
    if n = 1: return [a_0 * b_0]
    h := n/2
    a = a_lo + x^h * a_hi,   b = b_lo + x^h * b_hi          # halves of h coefficients
    p0 := karatsuba(a_lo, b_lo, h)
    p1 := karatsuba(a_hi, b_hi, h)
    p2 := karatsuba(a_lo + a_hi, b_lo + b_hi, h)
    mid := p2 - p0 - p1
    return p0 + x^h * mid + x^n * p1
```

The algorithm is correct because $(a_{lo} + x^h a_{hi})(b_{lo} + x^h b_{hi}) = a_{lo} b_{lo} + x^h (a_{lo} b_{hi} + a_{hi} b_{lo}) + x^n a_{hi} b_{hi}$, and $p_2 - p_0 - p_1 = (a_{lo} + a_{hi})(b_{lo} + b_{hi}) - a_{lo} b_{lo} - a_{hi} b_{hi} = a_{lo} b_{hi} + a_{hi} b_{lo}$. An induction on $n$ with this identity as the step is the proof. It uses no division and no inverse, so it holds in every commutative ring, in particular for polynomials over $\mathbb{Z}$, over $\mathbb{Z}/m$ and over a finite field.

The saving is a statement about a recurrence, and the recurrence has an exact solution.

**Theorem P6.11.24 (the recurrence of Karatsuba).** Let $c, d$ be constants and let $T(1) = d$ and $T(n) = 3T(n/2) + cn$ for $n = 2^k$ with $k \ge 1$. Then $T(2^k) = d \cdot 3^k + 2c(3^k - 2^k)$.

Node: none · Lean: not yet stated

**Theorem P6.11.25 (the cost of Karatsuba's algorithm).** For $n = 2^k$ the algorithm uses $3^k = n^{\log_2 3}$ multiplications in $R$ and $6 \cdot 3^k - 8 \cdot 2^k + 2$ additions and subtractions, so $7 \cdot 3^k - 8 \cdot 2^k + 2$ operations in all. For a general $n$, pad both lists with zeros to the next power of $2$; the number of operations is then less than $21 n^{\log_2 3}$.

Node: none · Lean: not yet stated

The schoolbook product of two lists of $n$ coefficients forms the $n^2$ products $a_i b_j$ and adds them into $2n - 1$ sums, which takes $n^2 - (2n - 1) = (n - 1)^2$ additions, so $n^2 + (n - 1)^2$ operations in all. The table puts this count next to the count of the theorem.

| $n$ | 2 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|
| schoolbook | 5 | 25 | 113 | 481 | 1985 | 8065 |
| Karatsuba | 7 | 33 | 127 | 441 | 1447 | 4593 |

For $n \le 8$ the schoolbook method wins, because Karatsuba pays $4n - 4$ additions at each level to save one product. From $n = 16$ on the trick wins, and by $n = 64$ it uses about $57\%$ of the operations. In practice the recursion stops at a block of some size and the schoolbook method finishes it.

The second idea needs the facts of interpolation. A polynomial $f g$ of degree less than $2N - 1$ is determined by its values at $2N - 1$ points (Theorem P6.3.67), and the value of a product is the product of the values (Proposition P6.3.52). For two coefficients the three products of Karatsuba's identity are exactly such values: $a_0 b_0$ is $(fg)(0)$, $(a_0 + a_1)(b_0 + b_1)$ is $(fg)(1)$, and $a_1 b_1$ is the leading coefficient of $fg$, its value at infinity. So the products to compute are the values, and the question is whether the evaluation and the interpolation can be made cheap. Evaluating at $n$ arbitrary points costs about $n^2$ operations, and that is no gain. At the powers of a root of unity, the points repeat a pattern that a recursion can use.

**Definition P6.11.26 (principal root of unity).** Let $R$ be a commutative ring and $n \ge 1$. An element $\omega \in R$ is a principal $n$-th root of unity when $\omega^n = 1$ and $\sum_{j=0}^{n-1} \omega^{jk} = 0$ for each $k$ with $0 < k < n$.

The sums in the definition are checked once and for all by the criterion that the following lemma gives, which covers every case of use in this chapter.

**Lemma P6.11.27 (roots of unity of order a power of $2$).** Let $n = 2^m$ with $m \ge 1$ and let $\omega \in R$ satisfy $\omega^{n/2} = -1$. Then $\omega$ is a principal $n$-th root of unity, and so are $\omega^{-1}$ and, for $m \ge 2$, $\omega^2$ as an $(n/2)$-th root of unity.

Node: none · Lean: not yet stated

**Definition P6.11.28 (discrete Fourier transform).** Let $\omega$ be a principal $n$-th root of unity in $R$. The transform of $a = (a_0, \dots, a_{n-1}) \in R^n$ is $\hat a = (\hat a_0, \dots, \hat a_{n-1})$ with
$$\hat a_k = \sum_{j=0}^{n-1} a_j \omega^{jk}.$$
In terms of the polynomial $a(x) = \sum a_j x^j$, $\hat a_k = a(\omega^k)$: the transform is the list of the values of $a(x)$ at the $n$ powers of $\omega$.

The transform loses no information, provided $n$ is a unit, so that the division by $n$ is possible.

**Theorem P6.11.29 (inversion).** Let $\omega$ be a principal $n$-th root of unity in $R$ and let $n$ be a unit of $R$. Then $a_j = n^{-1} \sum_{k=0}^{n-1} \hat a_k \omega^{-jk}$ for each $j$. So the transform is a bijection of $R^n$, and its inverse is the transform with $\omega^{-1}$ followed by the multiplication by $n^{-1}$.

Node: none · Lean: not yet stated

The transform turns a convolution into a product. The convolution that arises is cyclic, because the exponents of $\omega^k$ are taken modulo $n$.

**Definition P6.11.30 (cyclic convolution).** For $a, b \in R^n$ the cyclic convolution $a * b \in R^n$ has the components $(a * b)_k = \sum_{i + j \equiv k \pmod n} a_i b_j$. It is the coefficient list of $a(x) b(x)$ reduced modulo $x^n - 1$.

**Theorem P6.11.31 (the convolution theorem).** Let $\omega \in R$ satisfy $\omega^n = 1$. Then $\widehat{a * b}_k = \hat a_k \hat b_k$ for each $k$. If $\omega$ is a principal $n$-th root of unity and $n$ is a unit, then $a * b$ is the inverse transform of the componentwise product $(\hat a_k \hat b_k)_k$.

Node: none · Lean: not yet stated

**Corollary P6.11.32 (product of polynomials).** Let $f, g \in R[x]$ have $\deg f + \deg g < n$, and let $\omega$ be a principal $n$-th root of unity with $n$ a unit. Then the coefficient list of $fg$ is the inverse transform of $(f(\omega^k) g(\omega^k))_k$.

Node: none · Lean: not yet stated

Evaluating at the powers of $\omega$ is the point of the fast transform: the values at $\omega^k$ and at $\omega^{k + n/2}$ are related, because $\omega^{n/2} = -1$.

**Algorithm P6.11.33 (fast Fourier transform).** The input is $a \in R^n$ with $n = 2^m$ and an element $\omega$ with $\omega^{n/2} = -1$. The output is the transform $\hat a$.

Node: none · Lean: not yet stated

```text
fft(a, omega, n):
    if n = 1: return a
    e := fft((a_0, a_2, ..., a_{n-2}), omega^2, n/2)      # even part
    o := fft((a_1, a_3, ..., a_{n-1}), omega^2, n/2)      # odd part
    for k := 0 to n/2 - 1:
        t := omega^k * o_k
        hat_k := e_k + t
        hat_{k+n/2} := e_k - t
    return hat
```

**Theorem P6.11.34 (the fast transform).** The algorithm computes the transform of $a$ in $\frac{n}{2} \log_2 n$ multiplications by powers of $\omega$ and $n \log_2 n$ additions and subtractions, given the powers $\omega^k$ for $k < n/2$, which cost $n/2 - 1$ further multiplications. The product of two polynomials of degree less than $N$ each over a ring that has a principal $n$-th root of unity with $n = 2^m \ge 2N - 1$ and $n$ a unit takes $\frac{3n}{2} \log_2 n + 2n$ multiplications and $3n \log_2 n$ additions, so $O(N \log N)$ operations when $n < 4N$.

Node: none · Lean: not yet stated

For polynomials over a field such as $\mathbb{F}_p$ the transform needs a principal $n$-th root of unity, and the primes of the form $c \cdot 2^k + 1$ supply them for each $n = 2^m \le 2^k$.

**Proposition P6.11.35 (the primes $c \cdot 2^k + 1$).** Let $p = c \cdot 2^k + 1$ be a prime with $c$ odd, and let $g$ generate $\mathbb{F}_p^{\times}$. For each $m$ with $1 \le m \le k$ the element $\omega = g^{(p-1)/2^m}$ has $\omega^{2^{m-1}} = -1$, so it is a principal $2^m$-th root of unity, and $2^m$ is a unit modulo $p$.

Node: none · Lean: not yet stated

### Proof

*Proof of the theorem (the recurrence of Karatsuba).* Induction on $k$. For $k = 0$ the formula gives $d$. If it holds for $k$, then
$$T(2^{k+1}) = 3\bigl(d \cdot 3^k + 2c(3^k - 2^k)\bigr) + c \cdot 2^{k+1} = d \cdot 3^{k+1} + 2c \cdot 3^{k+1} - 6c \cdot 2^k + 2c \cdot 2^k,$$
and $-6c \cdot 2^k + 2c \cdot 2^k = -4c \cdot 2^k = -2c \cdot 2^{k+1}$, which is the formula for $k + 1$. $\square$

*Proof of the theorem (the cost of Karatsuba's algorithm).* The multiplications satisfy $M(1) = 1$ and $M(n) = 3M(n/2)$, so $M(2^k) = 3^k$. For the additions, count what one level does outside the recursive calls. The sums $a_{lo} + a_{hi}$ and $b_{lo} + b_{hi}$ take $h$ additions each, $n$ in all. The middle part takes $2(n - 1)$ subtractions, since $p_0$, $p_1$ and $p_2$ each have $n - 1$ coefficients. In the last line, $p_0$ occupies the positions $0, \dots, n - 2$, $x^h\, \mathrm{mid}$ the positions $h, \dots, h + n - 2$ and $x^n p_1$ the positions $n, \dots, 2n - 2$. The first two overlap in the $h - 1$ positions $h, \dots, n - 2$, the last two in the $h - 1$ positions $n, \dots, n + h - 2$, and the first and the last do not overlap, so the final combination takes $2(h - 1) = n - 2$ additions. In total $A(1) = 0$ and $A(n) = 3A(n/2) + n + 2(n - 1) + (n - 2) = 3A(n/2) + 4n - 4$. The claim $A(2^k) = 6 \cdot 3^k - 8 \cdot 2^k + 2$ holds for $k = 0$, and if it holds for $k$, then
$$A(2^{k+1}) = 18 \cdot 3^k - 24 \cdot 2^k + 6 + 4 \cdot 2^{k+1} - 4 = 6 \cdot 3^{k+1} - 16 \cdot 2^k + 2 = 6 \cdot 3^{k+1} - 8 \cdot 2^{k+1} + 2.$$
For a general $n$ choose $k$ with $2^{k-1} < n \le 2^k$. Then $3^k = 3 \cdot 3^{k-1} < 3 n^{\log_2 3}$, because $2^{k-1} < n$ gives $3^{k-1} = (2^{k-1})^{\log_2 3} < n^{\log_2 3}$. The total $7 \cdot 3^k - 8 \cdot 2^k + 2 < 7 \cdot 3^k < 21 n^{\log_2 3}$. $\square$

*Proof of the lemma (roots of unity of order a power of $2$).* First $\omega^n = (\omega^{n/2})^2 = 1$, so $\omega$ is a unit. Let $0 < k < n$, write $k = 2^s u$ with $u$ odd and $s < m$, and put $y = \omega^k$ and $N = 2^{m - s}$. Then $y^N = \omega^{nu} = 1$ and $y^{N/2} = (\omega^{n/2})^u = (-1)^u = -1$, with $N \ge 2$. The $n$ terms of the sum $\sum_{j < n} y^j$ form $n / N = 2^s$ blocks of $N$ terms, equal because $y^N = 1$, so
$$\sum_{j=0}^{n-1} y^j = 2^s \sum_{j=0}^{N-1} y^j = 2^s (1 + y^{N/2}) \sum_{j=0}^{N/2-1} y^j = 0.$$
For $\omega^{-1}$ note $(\omega^{-1})^{n/2} = (\omega^{n/2})^{-1} = -1$, and apply what was proved. For $\omega^2$ with $m \ge 2$, $(\omega^2)^{n/4} = \omega^{n/2} = -1$ and $n/2$ is a power of $2$. $\square$

*Proof of the theorem (inversion).* Insert the definition: $\sum_k \hat a_k \omega^{-jk} = \sum_i a_i \sum_k \omega^{k(i - j)}$. For $i = j$ the inner sum is $n$. For $i \ne j$ let $t \equiv i - j \pmod n$ with $0 < t < n$. Then $\omega^{k(i-j)} = \omega^{kt}$ because $\omega^n = 1$, and $\sum_{k=0}^{n-1} \omega^{kt} = 0$ by the principal property. So the whole sum is $n a_j$. $\square$

*Proof of the theorem (the convolution theorem).* Since $\omega^{ns} = 1$, the power $\omega^{es}$ depends only on $e$ modulo $n$. So
$$\widehat{a * b}_s = \sum_k \sum_{i + j \equiv k} a_i b_j \omega^{ks} = \sum_{i, j} a_i b_j \omega^{(i + j)s} = \Bigl(\sum_i a_i \omega^{is}\Bigr)\Bigl(\sum_j b_j \omega^{js}\Bigr).$$
The second statement follows from the inversion theorem. $\square$

*Proof of the corollary (product of polynomials).* The degrees leave no wrap, so $fg$ is the cyclic convolution of the two coefficient lists, padded with zeros. $\square$

*Proof of the theorem (the fast transform).* Split the sum of the definition into even and odd $j$: $\hat a_k = \sum_{j} a_{2j} \omega^{2jk} + \omega^k \sum_j a_{2j+1} \omega^{2jk}$, where $0 \le j < n/2$. The sums are the transforms of the even and the odd part with $\omega^2$, which is again a root of the kind of the lemma (the case $n = 2$ is the transform of length $1$, which is the identity), and they are evaluated at $k$ taken modulo $n/2$ because $(\omega^2)^{n/2} = 1$. So $\hat a_k = e_k + \omega^k o_k$ for $k < n/2$. For $k + n/2$ the factor $\omega^{k + n/2} = -\omega^k$, and $\omega^{2j(k + n/2)} = \omega^{2jk}$, so $\hat a_{k + n/2} = e_k - \omega^k o_k$. This is the loop, so the algorithm is correct by induction on $n$. The counts satisfy $M(1) = A(1) = 0$, $M(n) = 2M(n/2) + n/2$ and $A(n) = 2A(n/2) + n$, so $M(2^m) = m 2^{m-1}$ and $A(2^m) = m 2^m$, by induction: $2 \cdot (m-1) 2^{m-2} + 2^{m-1} = m 2^{m-1}$ and $2 (m-1) 2^{m-1} + 2^m = m 2^m$. The multiplications by $\omega^k$ at the lower levels use the powers $\omega^{2k}$ of the same table. For the product of two polynomials, apply the corollary: two transforms with $\omega$, one inverse transform with $\omega^{-1}$ (which satisfies the same hypothesis), $n$ pointwise products and $n$ multiplications by $n^{-1}$. That is $3 \cdot \frac{n}{2} \log_2 n + 2n$ multiplications and $3n \log_2 n$ additions. For $n$ the least power of $2$ with $n \ge 2N - 1$ one has $n < 4N$ and $\log_2 n < \log_2 N + 2$. $\square$

*Proof of the proposition (the primes $c \cdot 2^k + 1$).* The group $\mathbb{F}_p^{\times}$ is cyclic of order $p - 1 = c \cdot 2^k$ (Theorem P6.3.64), so $\omega$ has order $2^m$ by the formula for the order of a power (Proposition P6.1.68). Hence $\omega^{2^{m-1}}$ has order $2$. The equation $y^2 = 1$ has the two roots $\pm 1$ at most (Corollary P6.3.58), so $\omega^{2^{m-1}} = -1$. By the lemma $\omega$ is principal, and $2^m$ is a unit because $p$ is odd. $\square$

### Examples

**Example P6.11.36 (two coefficients).** For $(4 + 9x)(6 + 5x)$ the three products are $p_0 = 4 \cdot 6 = 24$, $p_1 = 9 \cdot 5 = 45$ and $p_2 = (4 + 9)(6 + 5) = 143$. The middle coefficient is $143 - 24 - 45 = 74$, and the product is $24 + 74x + 45x^2$. Directly, $4 \cdot 5 + 9 \cdot 6 = 74$.

**Example P6.11.37 (four coefficients).** Multiply $1 + 2x + 3x^2 + 4x^3$ by $5 + 6x + 7x^2 + 8x^3$. With $h = 2$ the three products are $p_0 = (1 + 2x)(5 + 6x) = 5 + 16x + 12x^2$, $p_1 = (3 + 4x)(7 + 8x) = 21 + 52x + 32x^2$ and $p_2 = (4 + 6x)(12 + 14x) = 48 + 128x + 84x^2$. The middle part is $p_2 - p_0 - p_1 = 22 + 60x + 40x^2$. Then
$$p_0 + x^2\, \mathrm{mid} + x^4 p_1 = 5 + 16x + (12 + 22)x^2 + 60x^3 + (40 + 21)x^4 + 52x^5 + 32x^6,$$
that is $5 + 16x + 34x^2 + 60x^3 + 61x^4 + 52x^5 + 32x^6$. The coefficient of $x^3$ agrees with $1 \cdot 8 + 2 \cdot 7 + 3 \cdot 6 + 4 \cdot 5 = 60$. The run used $9$ products of single coefficients and not $16$.

**Example P6.11.38 (the shape of the solution).** For $T(1) = 1$ and $c = 1$ the values are $T(2) = 3 \cdot 1 + 2 = 5$, $T(4) = 3 \cdot 5 + 4 = 19$ and $T(8) = 3 \cdot 19 + 8 = 65$, and the formula gives $3^k + 2(3^k - 2^k)$, which is $5$, $19$ and $65$ for $k = 1, 2, 3$. The term $3^k = n^{\log_2 3}$ dominates, and $\log_2 3 \approx 1.585$.

**Example P6.11.39 (the recurrence of the schoolbook split).** Splitting into halves without the trick needs four products, $T(n) = 4T(n/2) + cn$, and the same induction gives $T(2^k) = (d + c) 4^k - c 2^k$, which is of order $n^2$. The saving of one product changes the exponent from $2$ to $\log_2 3$.

**Example P6.11.40 (the complex numbers and a residue ring).** In $\mathbb{C}$ the number $e^{2\pi i/n}$ is a principal $n$-th root of unity, since the sum is a geometric series $(\omega^{kn} - 1)/(\omega^k - 1) = 0$ with $\omega^k \ne 1$. In $\mathbb{Z}/17$ the element $2$ is a principal $8$-th root of unity: its powers are $1, 2, 4, 8, 16, 15, 13, 9$, and for $k = 1$ the sum is $68 = 4 \cdot 17 \equiv 0$.

**Example P6.11.41 (a root that is not principal).** In $\mathbb{Z}/15$ the element $4$ satisfies $4^2 = 16 = 1$, but $1 + 4 = 5 \ne 0$, so $4$ is not a principal square root of unity. In a field the two notions coincide as soon as $n$ is a unit: Exercise 8 shows that a principal $n$-th root is then an element of order exactly $n$. In a ring with zero divisors an element of order $n$ may fail to be principal, as here.

**Example P6.11.42 (the ring $\mathbb{Z}/(2^t + 1)$).** In $\mathbb{Z}/(2^t + 1)$ one has $2^t = -1$, so for $n = 2t$ the element $\omega = 2$ has $\omega^{n/2} = -1$, and it is a principal $n$-th root of unity whenever $n$ is a power of $2$. For $t = 4$ this is the root $2$ of order $8$ in $\mathbb{Z}/17$ above, and for $t = 8$ it is the root $2$ of order $16$ in $\mathbb{Z}/257$, with $4 = 2^2$ of order $8$.

**Example P6.11.43 (a prime field).** In $\mathbb{Z}/17$ the element $13$ has $13^2 = 169 = 9 \cdot 17 + 16 = -1$, so it is a principal $4$-th root of unity, and so is $13^{-1} = 4$, since $13 \cdot 4 = 52 = 3 \cdot 17 + 1$.

**Example P6.11.44 ($n = 2$).** For $\omega = -1$ in a ring where $2$ is a unit, $\hat a = (a_0 + a_1, a_0 - a_1)$, the sum and the difference.

**Example P6.11.45 ($n = 4$ over $\mathbb{F}_5$).** The element $2$ has $2^2 = 4 = -1$, so it is a principal $4$-th root of unity in $\mathbb{F}_5$. The transform of $a = (1, 2, 3, 4)$ has $\hat a_k = 1 + 2 \cdot 2^k + 3 \cdot 4^k + 4 \cdot 8^k$, which is $10 = 0$ for $k = 0$, $1 + 4 + 12 + 32 = 49 = 4$ for $k = 1$, $1 + 8 + 48 + 256 = 313 = 3$ for $k = 2$ and $1 + 16 + 192 + 2048 = 2257 = 2$ for $k = 3$, all modulo $5$. So $\hat a = (0, 4, 3, 2)$.

**Example P6.11.46 (the inverse over $\mathbb{F}_5$).** For $\hat a = (0, 4, 3, 2)$ and $\omega^{-1} = 3$, $n^{-1} = 4$, the first component is $4 \cdot (0 + 4 + 3 + 2) = 36 = 1$, and the second is $4 \cdot (0 + 4 \cdot 3 + 3 \cdot 9 + 2 \cdot 27) = 4 \cdot 93 = 372 = 2$. The inverse returns $a_0 = 1$ and $a_1 = 2$.

**Example P6.11.47 (the inversion fails for a root that is not principal).** In $\mathbb{Z}/15$ take $n = 2$, $\omega = 4$, where $2$ is a unit with $2^{-1} = 8$, and $a = (1, 0)$. Then $\hat a = (1, 1)$, and the formula returns $a_1' = 8(1 + 4^{-1} \cdot 1) = 8 \cdot 5 = 40 \equiv 10$ instead of $0$.

**Example P6.11.48 (a short convolution).** In $\mathbb{Z}$ with $n = 4$, $(1, 2, 3, 4) * (1, 1, 0, 0) = (1 + 4, 2 + 1, 3 + 2, 4 + 3) = (5, 3, 5, 7)$, since $x^4 = 1$ folds the coefficient of $x^4$ of the product $(1 + 2x + 3x^2 + 4x^3)(1 + x)$ onto the constant term.

**Example P6.11.49 (a convolution with no wrap).** If $a_j = b_j = 0$ for $j \ge n/2$, then no exponent reaches $n$, and $a * b$ is the list of the coefficients of the product of the two polynomials, padded with zeros.

**Example P6.11.50 (a product over $\mathbb{F}_5$).** Take $n = 4$, $\omega = 2$, $f = 1 + 2x + 3x^2 + 4x^3$ and $g = 1 + x$ as before, so that the product wraps. The transform of $g$ is $(1 + 2^k)_k = (2, 3, 0, 4)$, since $1 + 4 = 5 = 0$ and $1 + 8 = 9 = 4$. The componentwise product with $\hat f = (0, 4, 3, 2)$ is $(0, 12, 0, 8) = (0, 2, 0, 3)$. Its inverse transform has the first component $4(0 + 2 + 0 + 3) = 20 = 0$ and the second $4(0 + 2 \cdot 3 + 0 + 3 \cdot 27) = 4 \cdot 87 = 348 = 3$; the whole list is $(0, 3, 0, 2)$, which is $(5, 3, 5, 7)$ reduced modulo $5$.

**Example P6.11.51 (a run over $\mathbb{F}_{257}$).** Take $p = 257$, $n = 8$, $\omega = 4$: $4^4 = 256 = -1$. Let $a = (1, 2, 3, 4, 0, 0, 0, 0)$. The even part $(1, 3, 0, 0)$ has the transform $e = (4, 49, 255, 210)$ with $\omega^2 = 16$, and the odd part $(2, 4, 0, 0)$ has the transform $o = (6, 66, 255, 195)$. The powers $\omega^k$ for $k = 0, 1, 2, 3$ are $1, 4, 16, 64$. So $\hat a_0 = 4 + 6 = 10$ and $\hat a_4 = 4 - 6 = -2 = 255$, then $\hat a_1 = 49 + 4 \cdot 66 = 313 = 56$ and $\hat a_5 = 49 - 264 = -215 = 42$, and so on, giving
$$\hat a = (10, 56, 223, 97, 255, 42, 30, 66).$$
For $b = (5, 6, 7, 8, 0, 0, 0, 0)$ the transform is $\hat b = (26, 139, 223, 52, 255, 95, 30, 248)$. The componentwise product is $(3, 74, 128, 161, 4, 135, 129, 177)$. The inverse transform uses $\omega^{-1} = 193$ (since $4 \cdot 193 = 772 = 3 \cdot 257 + 1$) and $n^{-1} = 225$ (since $8 \cdot 225 = 1800 = 7 \cdot 257 + 1$), and it returns $(5, 16, 34, 60, 61, 52, 32, 0)$. These are the coefficients of the product that Karatsuba's run computed in the first example. The transform needed $12$ multiplications and $24$ additions, as the theorem says for $n = 8$: $\frac{n}{2} \log_2 n = 12$ and $n \log_2 n = 24$.

**Example P6.11.52 (some primes of this form).** The primes $17 = 1 \cdot 2^4 + 1$, $97 = 3 \cdot 2^5 + 1$, $257 = 1 \cdot 2^8 + 1$, $7681 = 15 \cdot 2^9 + 1$, $12289 = 3 \cdot 2^{12} + 1$, $65537 = 1 \cdot 2^{16} + 1$ and $998244353 = 119 \cdot 2^{23} + 1$ have the generators $3, 5, 3, 17, 11, 3, 3$ in this order. In $\mathbb{F}_{7681}$ the element $\omega = 17^{960}$ equals $1925$ and satisfies $1925^4 = 7680 = -1$, so it is a principal $8$-th root of unity. In $\mathbb{F}_{17}$ the generator $3$ gives $\omega = 3^4 = 81 = 13$ for $n = 4$, the root of the earlier example.

**Example P6.11.53 (a prime that is too small).** In $\mathbb{F}_{13}$ the order of the group is $12 = 3 \cdot 4$, so a transform of length $8$ does not exist: there is no element of order $8$. The longest transform of a power of $2$ has length $4$, and its root is $5$, since $5^2 = 25 = -1$.

### Exercises

Exercises 1 and 4 are hand runs of Karatsuba's identity and of the convolution theorem. Exercises 2, 3 and 7 test the analysis of the recurrence and its limits: Exercise 3 asks whether a three-way split can beat the split in halves, and Exercise 7 finds the crossover. Exercise 6 counts the multiplications of the fast transform more carefully, Exercise 9 compares the fast transform with Karatsuba's method for large $N$, and Exercises 5 and 8 lead further, to the product modulo $x^n + 1$ and to the existence of principal roots.

1. [10] Multiply $(2 + 7x)(9 + 3x)$ with three products of coefficients, and give the three products and the result.
2. [M20] Solve $T(1) = 1$ and $T(n) = 4T(n/2) + n$ exactly for $n = 2^k$, and check the solution for $k = 1, 2, 3$.
3. [M22] A three-way split of two polynomials with $n$ coefficients into parts of $n/3$ coefficients needs $6$ products of parts if the schoolbook cross terms are reduced by Karatsuba's trick in pairs. Show that the exponent $\log_3 6$ is larger than $\log_2 3$, so this split is worse than the split in halves. What exponent would $5$ products of parts give?
4. [M20] Compute the cyclic convolution of $(1, 2, 3, 4)$ and $(2, 0, 1, 1)$ over $\mathbb{F}_5$ directly, and with the transform for $n = 4$ and $\omega = 2$. Give the transforms.
5. [M28] Let $\psi$ be an element of $R$ with $\psi^2 = \omega$, where $\omega$ is a principal $n$-th root of unity, $n$ a unit, and $n$ even with $\omega^{n/2} = -1$. Show how to compute the product of two polynomials modulo $x^n + 1$ (the negacyclic convolution) with two transforms of the lists $(a_j \psi^j)$ and $(b_j \psi^j)$ and one inverse transform, and use $R = \mathbb{F}_{17}$, $n = 4$, $\omega = 4$, $\psi = 2$ on the lists of Karatsuba's second example.
6. [M22] The multiplication by $\omega^0 = 1$ costs nothing. Show that the fast transform of length $n = 2^m$ then needs only $\frac{n}{2} \log_2 n - n + 1$ multiplications, and check it for $n = 2, 4, 8, 16$.
7. [M22] Find the smallest $k$ for which Karatsuba's algorithm, carried down to single coefficients, uses fewer operations than the schoolbook method on $n = 2^k$ coefficients, and find the ratio of the two counts at $k = 10$.
8. [M25] Let $F$ be a field in which $n$ is a unit and let $\omega \in F$ with $\omega^n = 1$. Show that $\omega$ is a principal $n$-th root of unity if and only if $\omega$ has order exactly $n$. Deduce that $\mathbb{F}_p$ has a principal $n$-th root of unity, for $p \nmid n$, only when $n$ divides $p - 1$.
9. [M25] For $N = 1024$ coefficients, compare the number of multiplications of the schoolbook method, of Karatsuba's algorithm carried down to single coefficients, and of the fast transform over a prime field with $n = 2048$.

### Lean

Mathlib proves what the lemma on powers of $2$ and the principal property need in a field or a domain: for a primitive root of unity $\zeta$ of order $k > 1$ in a domain, the geometric sum vanishes (`IsPrimitiveRoot.geom_sum_eq_zero`). It has no Karatsuba algorithm, no fast transform and no statement of the convolution theorem for polynomials over a general ring. The project has the integer form of Karatsuba's method in its file for TAOCP Section 4.3.3: the identity in every commutative ring (`TAOCP.S4_3_3.karatsuba_ring`), a recursive product of natural numbers proved equal to the product (`TAOCP.S4_3_3.kmul_eq`), and the closed form of its cost recurrence, $T(2^k) + 8 \cdot 2^k = 9 \cdot 3^k$ (`TAOCP.S4_3_3.costBound_closed`). The algorithm on lists of coefficients, the transform and the convolution theorem are proved on paper only.

### Notes and history

Karatsuba found his method in 1960 and published it, with Ofman, in 1962, and it disproved the belief that $n^2$ operations are needed. The fast transform in the form of this section is due to Cooley and Tukey, 1965, who used the splitting into even and odd indices; it had earlier special cases. TAOCP treats Karatsuba's method and the fast transform for integers in Section 4.3.3, and the evaluation and interpolation of polynomials in Section 4.6.4. The definition of a principal root of unity is the one used for the transform over rings, and the criterion of the lemma for powers of $2$ is the form in which the transform is applied modulo $2^t + 1$ in the next section. `Sho09` treats the transform over a ring in its chapter on polynomial arithmetic, and `GaGe13` gives the transform and the multiplication in its chapter on fast multiplication, with the costs for fields that have no suitable root of unity.
