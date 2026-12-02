---
title: The resultant and the gcd over the integers
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:4, GaGe13:3]
requires: [P1, P6.3, P6.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The resultant and the gcd over the integers

### Statement

Euclid's algorithm detects a common factor of two polynomials, but it divides, so it needs a field. The resultant detects one with a determinant, which makes sense over any commutative ring: over a field, two polynomials of exact degrees have a common factor of positive degree exactly when their resultant is zero. Integer polynomials pose a second problem, because Euclid's algorithm over $\mathbb{Q}$ produces fractions that grow. The lemma of Gauss and pseudo-division address it, and a first look at the growth leads to the subresultant algorithm, which controls it.

A common factor of $f$ and $g$ shows up as a linear dependence among multiples of $f$ and $g$, so the test uses a matrix whose rows are such multiples.

**Definition P6.4.48 (Sylvester matrix and resultant).** Let $R$ be a commutative ring and let $m, n \ge 0$ be integers with $m + n \ge 1$. Let $f = a_m x^m + \cdots + a_0$ and $g = b_n x^n + \cdots + b_0$ be polynomials over $R$ of formal degrees $m$ and $n$, so that $a_m$ or $b_n$ may be zero. The Sylvester matrix $S_{m,n}(f, g)$ is the square matrix of order $m + n$ whose rows are the coefficient vectors, from $x^{m+n-1}$ down to $x^0$, of the polynomials $x^{n-1} f, \dots, x f, f, x^{m-1} g, \dots, x g, g$ in this order. The resultant is $\mathrm{Res}_{m,n}(f, g) = \det S_{m,n}(f, g)$. When $f$ and $g$ have the exact degrees $m$ and $n$, write $\mathrm{Res}(f, g)$.

**Example P6.4.49 (a pair with a common root).** For $f = x^2 - 3x + 2$ and $g = x^2 - 5x + 6$ the matrix has the rows $(1, -3, 2, 0)$, $(0, 1, -3, 2)$, $(1, -5, 6, 0)$ and $(0, 1, -5, 6)$. Its determinant is $0$. The polynomials share the root $2$, since $f = (x - 1)(x - 2)$ and $g = (x - 2)(x - 3)$.

**Example P6.4.50 (a pair of degrees 2 and 3).** For $f = x^2 + 1$ and $g = x^3 - 2$ the rows are $x^2 f = (1, 0, 1, 0, 0)$, $x f = (0, 1, 0, 1, 0)$, $f = (0, 0, 1, 0, 1)$, $x g = (1, 0, 0, -2, 0)$ and $g = (0, 1, 0, 0, -2)$. The determinant is $5$.

**Theorem P6.4.51 (Bezout identity for the resultant).** Let $f$ and $g$ have the formal degrees $m$ and $n$ over a commutative ring $R$. There are polynomials $u, v \in R[x]$ with $\deg u < n$ and $\deg v < m$ such that $u f + v g = \mathrm{Res}_{m,n}(f, g)$.

*Proof.* A row vector $w$ with $wS = (0, \dots, 0, \det S)$ is what is needed, and the adjugate provides it. Let $S = S_{m,n}(f, g)$ and let $w = (u_{n-1}, \dots, u_0, v_{m-1}, \dots, v_0)$ be a row vector over $R$. The row vector $wS$ is the coefficient vector of $u f + v g$, with $u = \sum u_i x^i$ and $v = \sum v_j x^j$, because the rows of $S$ are the coefficient vectors of $x^i f$ and $x^j g$. The adjugate satisfies $\mathrm{adj}(S) \, S = S \, \mathrm{adj}(S) = \det(S) I$. Let $w$ be the last row of $\mathrm{adj}(S)$. Then $wS$ is the last row of $\det(S) I$, which is $(0, \dots, 0, \det S)$. This is the coefficient vector of the constant $\det S$. $\square$

**Example P6.4.52 (the identity).** For $f = x^2 + 1$ and $g = x^3 - 2$ take $u = -x^2 + 2x + 1$ and $v = x - 2$. Then $u f = -x^4 + 2x^3 + 2x + 1$ and $v g = x^4 - 2x^3 - 2x + 4$, and the sum is $5$.

The rest of the half rewrites this determinant. From here on $F$ is a field, $f \in F[x]$ has the exact degree $m$ and the leading coefficient $a \ne 0$, and $g \in F[x]$ has a formal degree $n$. The ring $F[x]/(f)$ is an $F$-vector space with the basis $1, x, \dots, x^{m-1}$. For $g \in F[x]$ let $\mu_g$ be the linear map of this space that multiplies by $g$.

**Theorem P6.4.53 (the resultant as a determinant of a multiplication map).** $\mathrm{Res}_{m,n}(f, g) = a^n \det \mu_g$.

*Proof.* Factor $S_{m,n}(f, g)$ as a block triangular matrix times a triangular matrix $T$, so that the remaining block is the matrix of $\mu_g$. Put $N = m + n$. Let $T$ be the matrix whose rows are the coefficient vectors of $x^{n-1} f, \dots, f, x^{m-1}, \dots, x, 1$. The row $x^{n-1-i} f$ has the entry $a$ in column $i + 1$ and zeros before it, and the row $x^{m-1-j}$ has a single $1$ in column $n + j + 1$. So $T$ is upper triangular with the diagonal $a, \dots, a, 1, \dots, 1$, and $\det T = a^n$.

For $0 \le j \le m - 1$ divide $x^j g$ by $f$, which has a unit leading coefficient: $x^j g = q_j f + w_j$ with $\deg w_j < m$. Since $\deg g \le n$, $\deg q_j \le j + n - m \le n - 1$. So $q_j f$ is a combination of the polynomials $x^i f$ with $0 \le i \le n - 1$. Let $C$ be the $m \times n$ matrix of these combinations and let $W$ be the $m \times m$ matrix whose rows are the coefficient vectors of $w_{m-1}, \dots, w_0$ in the basis $x^{m-1}, \dots, 1$. Then $S_{m,n}(f, g) = \begin{pmatrix} I_n & 0 \\ C & W \end{pmatrix} T$. The first factor is block triangular, so $\det S_{m,n}(f, g) = \det W \cdot a^n$. Row $j$ of $W$ lists the coordinates of $x^j g \bmod f$, which is the image of $x^j$ under $\mu_g$. So $W$ is the transpose of the matrix of $\mu_g$ in the basis $x^{m-1}, \dots, 1$, and $\det W = \det \mu_g$. $\square$

**Corollary P6.4.54 (reduction).** Let $m \ge 1$ and $0 \le k \le n$, and let $g = q f + r$ with $\deg r \le k$. Then $\mathrm{Res}_{m,n}(f, g) = a^{n-k} \, \mathrm{Res}_{m,k}(f, r)$.

*Proof.* The maps $\mu_g$ and $\mu_r$ are equal, since $g \equiv r$ modulo $f$. So $a^n \det \mu_g = a^{n-k} \cdot a^k \det \mu_r$. $\square$

**Corollary P6.4.55 (product in the second argument).** For $g_1$ and $g_2$ of formal degrees $n_1$ and $n_2$, $\mathrm{Res}_{m,n_1+n_2}(f, g_1 g_2) = \mathrm{Res}_{m,n_1}(f, g_1) \, \mathrm{Res}_{m,n_2}(f, g_2)$.

*Proof.* $\mu_{g_1 g_2} = \mu_{g_1} \mu_{g_2}$, and the determinant is multiplicative. $\square$

**Lemma P6.4.56 (exchange).** $\mathrm{Res}_{n,m}(g, f) = (-1)^{mn} \mathrm{Res}_{m,n}(f, g)$.

*Proof.* The matrix $S_{n,m}(g, f)$ has the same rows as $S_{m,n}(f, g)$, with the block of $n$ rows of $f$ and the block of $m$ rows of $g$ in the other order. Moving one block past the other takes $mn$ exchanges of two rows. $\square$

**Example P6.4.57 (the reduction).** Let $f = 2x^2 - x + 3$ and $g = x^4 + x + 1$. The division of $g$ by $f$ leaves the remainder $r = -\frac38 x + \frac{23}{8}$, so $k = 1$ and $\mathrm{Res}_{2,4}(f, g) = 2^{3} \, \mathrm{Res}_{2,1}(f, r)$. The exchange lemma gives $\mathrm{Res}_{2,1}(f, r) = \mathrm{Res}_{1,2}(r, f)$. The division of $f$ by $r$ leaves the constant $\frac{1016}{9}$, and $\mathrm{Res}_{1,2}(r, f) = (-\frac38)^{2} \, \mathrm{Res}_{1,0}(r, \frac{1016}{9}) = \frac{9}{64} \cdot \frac{1016}{9}$. Here $\mathrm{Res}_{1,0}(r, c) = c$ for a constant $c$, because the matrix is the $1 \times 1$ matrix $(c)$. So $\mathrm{Res}(f, g) = 8 \cdot \frac{1016}{64} = 127$. The determinant of the $6 \times 6$ matrix is also $127$.

The reduction corollary and the exchange lemma give a recursion that follows Euclid's algorithm, with a correcting factor at each division.

**Algorithm P6.4.58 (resultant by division).** The input is $f$ and $g$ over a field, with exact degrees $m$ and $n$ and leading coefficients $a$ and $b$. The output is $\mathrm{Res}(f, g)$.

```text
res(f, g):
    if m > n: return (-1)^(m*n) * res(g, f)
    if m = 0: return a^n
    r := g mod f
    if r = 0: return 0
    k := deg r
    return a^(n-k) * res(f, r)
```

*Proof of correctness.* The exchange lemma justifies the first line. For $m = 0$ the matrix is $a I_n$. The last line is the reduction corollary. When $r = 0$ the map $\mu_g$ is zero on a space of dimension $m \ge 1$, so the resultant is $0$. Each call that does not stop makes the pair of degrees smaller: the call $\mathrm{res}(f, r)$ has $\deg r < \deg f$, so the next call exchanges and then reduces the larger degree. So the recursion ends. $\square$

The cost is that of Euclid's algorithm on $f$ and $g$: the same divisions, plus one power of a leading coefficient per division.

**Theorem P6.4.59 (product formula).** Let $f = a \prod_{i=1}^m (x - \alpha_i)$ with $\alpha_i \in F$, and let $g$ have the formal degree $n$. Then $\mathrm{Res}_{m,n}(f, g) = a^n \prod_{i=1}^m g(\alpha_i)$. If also $g = b \prod_{j=1}^n (x - \beta_j)$ with $b \ne 0$, then $\mathrm{Res}(f, g) = a^n b^m \prod_{i,j} (\alpha_i - \beta_j) = (-1)^{mn} b^m \prod_{j} f(\beta_j)$.

*Proof.* Choose a basis of $F[x]/(f)$ adapted to the roots, in which $\mu_g$ is triangular with the values $g(\alpha_i)$ on the diagonal. Put $e_0 = 1$ and $e_j = (x - \alpha_1) \cdots (x - \alpha_j)$ for $1 \le j \le m - 1$. The $e_j$ have the degrees $0, \dots, m - 1$, so they are a basis of $F[x]/(f)$. Let $0 \le j \le m - 1$. Write $g = g(\alpha_{j+1}) + (x - \alpha_{j+1}) g_1$, by the theorem of the factor. Then $g e_j = g(\alpha_{j+1}) e_j + g_1 e_{j+1}$, where $e_{j+1} = (x - \alpha_1) \cdots (x - \alpha_{j+1})$ for $j + 1 \le m$. The polynomial $g_1 e_{j+1}$ is divisible by $e_{j+1}$, and so is its remainder modulo $f$, because $e_{j+1}$ divides $f$. The polynomials of degree less than $m$ that are divisible by $e_{j+1}$ form a space of dimension $m - j - 1$, and it contains the independent polynomials $e_{j+1}, \dots, e_{m-1}$. So the remainder is a combination of $e_k$ with $k > j$ (for $j = m - 1$ the remainder is zero). In the basis $e_0, \dots, e_{m-1}$ the matrix of $\mu_g$ is triangular with the diagonal $g(\alpha_1), \dots, g(\alpha_m)$. So $\det \mu_g = \prod g(\alpha_i)$, and the first formula follows from the theorem on the determinant. For the second, $g(\alpha_i) = b \prod_j (\alpha_i - \beta_j)$ gives the first form. Also $f(\beta_j) = a \prod_i (\beta_j - \alpha_i)$, so $\prod_j f(\beta_j) = a^n (-1)^{mn} \prod_{i,j} (\alpha_i - \beta_j)$. $\square$

**Example P6.4.60 (the product formula).** Let $f = (x + 2)(x + 3)$ and $g = (x + 4)(x - 2)$. The roots of $f$ are $-2, -3$ and those of $g$ are $-4, 2$. The differences $\alpha_i - \beta_j$ are $2, -4, 1, -5$, with the product $40$. The determinant of the $4 \times 4$ matrix is also $40$. The formula $a^n \prod g(\alpha_i)$ gives the same value: $g = x^2 + 2x - 8$ has $g(-2) = -8$ and $g(-3) = -5$, with the product $40$.

**Theorem P6.4.61 (common factor).** Let $f$ and $g$ have the exact degrees $m \ge 1$ and $n \ge 0$ over $F$. Then $\mathrm{Res}(f, g) = 0$ if and only if $f$ and $g$ have a common divisor of positive degree.

*Proof.* A common factor gives a nonzero kernel of $\mu_g$, and a Bezout identity gives an inverse. The resultant is zero if and only if $\det \mu_g = 0$, since $a \ne 0$. Let $h$ be a gcd of $f$ and $g$. Suppose that $\deg h \ge 1$. Write $f = h f_1$. Then $\deg f_1 < m$, so $f_1$ is a nonzero element of $F[x]/(f)$, and $g f_1 = (g/h) f \equiv 0$. So $\mu_g$ has a nonzero kernel and $\det \mu_g = 0$. Suppose that $h = 1$. By Section 3.3 there are $s, t$ with $s f + t g = 1$. Then $\mu_t \mu_g$ is the identity, so $\det \mu_g \ne 0$. $\square$

**Example P6.4.62 (a common root modulo a prime).** Take $f = x^2 - 2$ and $g = x^2 - 9$ in $\mathbb{Z}[x]$. The product formula gives $\mathrm{Res}(f, g) = g(\sqrt 2) g(-\sqrt 2) = (-7)(-7) = 49$. Modulo $7$ both polynomials equal $x^2 - 2$, since $9 \equiv 2$. So the matrix over $\mathbb{Z}/7$ has the determinant $49 \equiv 0$, and the polynomials have the common factor $x - 3$ over $\mathbb{Z}/7$.

### Proof

Over $\mathbb{Z}$ a polynomial splits into a scalar and a part that no integer divides out, and the lemma of Gauss says that this splitting respects products. For a nonzero $f \in \mathbb{Z}[x]$ the content $\mathrm{cont}(f)$ is the positive gcd of the coefficients. A polynomial is primitive if its content is $1$. For each nonzero $f$ the quotient $\mathrm{pp}(f) = f / \mathrm{cont}(f)$ is primitive, the primitive part of $f$.

**Example P6.4.63 (content).** $\mathrm{cont}(12 x^3 - 18 x^2 + 30 x - 42) = 6$ and the primitive part is $2 x^3 - 3 x^2 + 5 x - 7$. The polynomial $-4 x^2 + 6 x$ has the content $2$ and the primitive part $-2 x^2 + 3 x$.

**Example P6.4.64 (a product of contents).** $f = 6 x^2 + 9 x + 3$ has the content $3$ and $g = 10 x - 15$ has the content $5$. The product is $60 x^3 + 0 x^2 - 105 x - 45$, with the content $\gcd(60, 105, 45) = 15 = 3 \cdot 5$.

**Theorem P6.4.65 (lemma of Gauss).** If $f$ and $g$ in $\mathbb{Z}[x]$ are primitive, then $fg$ is primitive. For all nonzero $f$ and $g$, $\mathrm{cont}(fg) = \mathrm{cont}(f) \, \mathrm{cont}(g)$.

*Proof.* Reduce modulo a prime, where the product of two nonzero polynomials is nonzero. Suppose that a prime $p$ divides all coefficients of $fg$. Reduction of the coefficients modulo $p$ is a ring homomorphism $\mathbb{Z}[x] \to \mathbb{Z}/p[x]$. Under it $\bar f \bar g = 0$. The ring $\mathbb{Z}/p[x]$ is a domain, since $\mathbb{Z}/p$ is a field and the degree of a product is the sum of the degrees. So $\bar f = 0$ or $\bar g = 0$, which means that $p$ divides all coefficients of $f$ or of $g$. This contradicts the primitivity. For the second claim write $f = \mathrm{cont}(f) f_0$ and $g = \mathrm{cont}(g) g_0$ with $f_0, g_0$ primitive. Then $fg = \mathrm{cont}(f) \mathrm{cont}(g) f_0 g_0$ and $f_0 g_0$ is primitive. $\square$

**Corollary P6.4.66 (division).** Let $f \in \mathbb{Z}[x]$ be primitive, let $g \in \mathbb{Z}[x]$ be nonzero, and suppose that $f$ divides $g$ in $\mathbb{Q}[x]$. Then $f$ divides $g$ in $\mathbb{Z}[x]$.

*Proof.* Let $g = f h$ with $h \in \mathbb{Q}[x]$; the plan is to clear the denominators of $h$ and compare contents. Write $h = (u/v) h_0$ with $h_0 \in \mathbb{Z}[x]$ primitive, and $u, v$ coprime integers with $v > 0$. Then $v g = u f h_0$. By the lemma of Gauss $f h_0$ is primitive, so the content of the right side is $|u|$ and the content of the left side is $v \, \mathrm{cont}(g)$. So $|u| = v \, \mathrm{cont}(g)$, which means that $v$ divides $u$. As $u, v$ are coprime, $v = 1$. So $h = u h_0 \in \mathbb{Z}[x]$. $\square$

With the lemma, a gcd over $\mathbb{Z}[x]$ can be read off from one over $\mathbb{Q}[x]$ and the contents.

**Theorem P6.4.67 (gcd over the integers).** Let $f, g \in \mathbb{Z}[x]$ be nonzero, let $d$ be a gcd of $f$ and $g$ in $\mathbb{Q}[x]$, and let $h = \mathrm{pp}(c d)$ for a rational number $c$ that makes $c d$ an integer polynomial. Put $\gamma = \gcd(\mathrm{cont}(f), \mathrm{cont}(g))$. Then $\gamma h$ is a common divisor of $f$ and $g$ in $\mathbb{Z}[x]$, and each common divisor in $\mathbb{Z}[x]$ divides $\gamma h$ in $\mathbb{Z}[x]$.

*Proof.* The corollary moves divisibility from $\mathbb{Q}[x]$ to $\mathbb{Z}[x]$, and the lemma handles the contents. The primitive polynomial $h$ is a scalar multiple of $d$, so it divides $f$ in $\mathbb{Q}[x]$. It divides $\mathrm{pp}(f)$ in $\mathbb{Q}[x]$ and so in $\mathbb{Z}[x]$, by the corollary. So $\gamma h$ divides $\mathrm{cont}(f) \mathrm{pp}(f) = f$, and in the same way $g$. Let $e \in \mathbb{Z}[x]$ divide both $f$ and $g$. Then $e$ divides $d$ in $\mathbb{Q}[x]$, so $\mathrm{pp}(e)$ divides $h$ in $\mathbb{Q}[x]$, and so in $\mathbb{Z}[x]$ by the corollary. Also $\mathrm{cont}(e)$ divides $\mathrm{cont}(f)$ and $\mathrm{cont}(g)$ by the lemma of Gauss, so it divides $\gamma$. So $e = \mathrm{cont}(e) \mathrm{pp}(e)$ divides $\gamma h$. $\square$

Dividing $f$ by $g$ in $\mathbb{Z}[x]$ needs the leading coefficient $b$ of $g$ to be a unit. Multiplying $f$ by a power of $b$ removes that need.

**Proposition P6.4.68 (pseudo-division).** Let $R$ be a commutative ring and $f, g \in R[x]$ with $\deg f = m \ge n = \deg g$ and $g$ with the leading coefficient $b$. There are $q, r \in R[x]$ with $b^{m-n+1} f = q g + r$ and $\deg r < n$. If $R$ is a domain, $q$ and $r$ are unique.

*Proof.* Cancel the leading term of $f$ by a multiple of $g$, after multiplying by $b$, and induct. The existence is by induction on $m$, for fixed $g$. Let $c$ be the leading coefficient of $f$. If $m < n$, then $q = 0$ and $r = f$ work with the exponent $0$. Let $m \ge n$. The polynomial $f_1 = b f - c x^{m-n} g$ has a degree below $m$. By induction $b^{e} f_1 = q_1 g + r_1$ with $\deg r_1 < n$ and $e = \max(\deg f_1 - n + 1, 0) \le m - n$, and with $q_1 = r_1 = 0$ when $f_1 = 0$. Then $b^{e+1} f = (q_1 + b^{e} c x^{m-n}) g + r_1$. Multiply by $b^{m-n-e}$. This gives $b^{m-n+1} f = q g + r$ with $q = b^{m-n-e} q_1 + b^{m-n} c x^{m-n}$ and $r = b^{m-n-e} r_1$. For the uniqueness, subtract two such identities: $(q - q') g = r' - r$. In a domain, a nonzero left side has a degree at least $n$, and the right side has a degree below $n$. So both sides are zero. $\square$

The remainder $r$ is the pseudo-remainder $\mathrm{prem}(f, g)$. Over $\mathbb{Q}$ it equals $b^{m-n+1}$ times the remainder of the ordinary division.

**Algorithm P6.4.69 (primitive remainder sequence).** The input is primitive polynomials $f, g \in \mathbb{Z}[x]$ with $\deg f \ge \deg g$. The output is a gcd in $\mathbb{Z}[x]$, up to sign.

```text
primgcd(f, g):
    while g != 0:
        r := prem(f, g)
        (f, g) := (g, r / cont(r))     # g := 0 if r = 0
    return f
```

*Proof of correctness.* Each pass keeps the ideal over $\mathbb{Q}$ and divides out the content to keep the coefficients small. Let $b$ be the leading coefficient of $g$. Then $b^e f = q g + r$ in $\mathbb{Z}[x]$, so over $\mathbb{Q}$ the ideals $(f, g)$ and $(g, r)$ are equal, since $b \ne 0$. Dividing $r$ by its content multiplies it by a nonzero rational number and keeps the ideal $(g, r)$. So the ideal $(f, g)$ over $\mathbb{Q}[x]$ never changes. The degree of $g$ falls at each pass, so the loop ends with $g = 0$ and $(f) = (f_0, g_0)$ in $\mathbb{Q}[x]$. After the first pass every $f$ is primitive, because it is $g$ divided by its content, and the input $f$ and $g$ are primitive. So the final $f$ is primitive and a scalar multiple of the gcd in $\mathbb{Q}[x]$. It is $h$ of the theorem, up to sign, and $\gamma = 1$. $\square$

**Example P6.4.70 (the run).** Let $f = 2x^5 - x^4 + 4x^3 - 4x^2 + 7x + 12$ and $g = 3x^4 + 7x^3 + 8x^2 + 7x - 15$. Both are primitive, with $f = (x^2 + x + 3)(2x^3 - 3x^2 + x + 4)$ and $g = (x^2 + x + 3)(3x^2 + 4x - 5)$. The first pseudo-division has $m - n + 1 = 2$, and $9 f = q g + r$ with $r = 107 x^3 + 58 x^2 + 272 x - 147$, which is primitive. The second has $m - n + 1 = 2$ and $107^2 = 11449$, and gives the pseudo-remainder $-29070 (x^2 + x + 3)$. The content is $29070 = 2 \cdot 3^2 \cdot 5 \cdot 17 \cdot 19$. After the division by it the polynomial is $-(x^2 + x + 3)$. The next pseudo-remainder is $0$, since $107 x^3 + 58 x^2 + 272 x - 147 = (x^2 + x + 3)(107 x - 49)$. The gcd is $x^2 + x + 3$.

**Example P6.4.71 (the growth).** The same run over $\mathbb{Q}$ gives the remainders $\frac{1}{9} r$ and then $-\frac{29070}{11449} (x^2 + x + 3)$, so the denominators are $9$ and $107^2$. The pseudo-remainders have the factors $9$ and $107^2$ instead, and the content $29070$ in the second. This growth is the reason to divide by the content. The subresultant algorithm replaces the division by the content with a division by a known factor, so that it needs no gcd of coefficients. TAOCP Section 4.6.1 treats it.

### Examples

**Example P6.4.72 (a resultant by division).** For $f = 3x^2 - x + 2$ and $g = x^4 - x^2 + 5$ the division gives $g = q f + r$ with $r = -\frac{20}{27} x + \frac{163}{27}$, so $\mathrm{Res}(f, g) = 3^{3} \, \mathrm{Res}_{2,1}(f, r)$. The next division is of $f$ by $r$, with the constant remainder $\frac{77247}{400}$. So $\mathrm{Res}(f, g) = 27 \cdot (-\frac{20}{27})^2 \cdot \frac{77247}{400} = 2861$. The $6 \times 6$ determinant is also $2861$.

**Example P6.4.73 (the discriminant of a cubic).** For $f = x^3 + px + q$ and $f' = 3x^2 + p$ the matrix $S_{3,2}(f, f')$ is $5 \times 5$. Its determinant is $4p^3 + 27 q^2$. For $p = -3$ and $q = 1$ this is $-108 + 27 = -81$, and the determinant of the matrix is $-81$. For $p = 2$ and $q = 5$ it is $32 + 675 = 707$.

### Exercises

Exercises 1 to 3 compute resultants by determinant, by roots and by division, and Exercise 2 treats a linear factor. Exercise 4 asks for multiplicativity and Exercise 5 for the discriminant of a cubic by the product formula. Exercises 6 to 8 work with content, irreducibility and the primitive remainder sequence. Exercise 9 ties the resultant to a common factor modulo a prime, and Exercise 10 asks for the cofactors of Theorem P6.4.51.

1. [M15] Compute $\mathrm{Res}(x^2 - x - 6, x^2 - 3x + 2)$ as a determinant of order $4$, and by the product formula from the roots.
2. [M20] Show that $\mathrm{Res}(x - c, g) = g(c)$ for each $g$ of degree $n \ge 0$, and that $\mathrm{Res}(f, x - c) = (-1)^m f(c)$ for $f$ of degree $m$.
3. [M22] Compute $\mathrm{Res}(2x^2 + x + 3, x^4 - 2x + 1)$ by the algorithm of this section, and list the quotient, the remainder and the factor of each step.
4. [M25] Let $f_1, f_2$ have the exact degrees $m_1, m_2$ and $g$ the exact degree $n$, over a field. Prove that $\mathrm{Res}(f_1 f_2, g) = \mathrm{Res}(f_1, g) \, \mathrm{Res}(f_2, g)$.
5. [M25] Prove that $\mathrm{Res}(x^3 + px + q, 3x^2 + p) = 4p^3 + 27 q^2$ by the product formula, and find all $q$ for which $x^3 - 3x + q$ has a repeated root over $\mathbb{Q}$ or $\mathbb{C}$.
6. [M20] Find the content and the primitive part of $f = 18x^3 - 30x^2 + 42x - 12$ and of $g = (4x + 6)(9x^2 - 6)$, and verify that $\mathrm{cont}(fg) = \mathrm{cont}(f) \mathrm{cont}(g)$.
7. [M25] Prove that a primitive polynomial $f \in \mathbb{Z}[x]$ of degree at least $1$ is irreducible in $\mathbb{Z}[x]$ if and only if it is irreducible in $\mathbb{Q}[x]$. Show that $2x + 2$ is irreducible in $\mathbb{Q}[x]$ and not in $\mathbb{Z}[x]$.
8. [M22] Run the primitive remainder sequence on $f = 2x^4 - x^3 + 3x^2 + 4x + 1$ and $g = 4x^3 + 2x^2 + 6x + 3$. List each pseudo-remainder and its content, and give the gcd.
9. [M25] Let $f, g \in \mathbb{Z}[x]$ with leading coefficients that a prime $p$ does not divide. Prove that if $p$ divides $\mathrm{Res}(f, g)$, then $f$ and $g$ have a common factor of positive degree in $\mathbb{Z}/p[x]$. Show that the converse also holds, and test both on $x^2 + 1$ with $x^2 - 7x + 10$ and with $x^2 - 7x + 3$, for $p = 5$.
10. [M25] Find $u, v \in \mathbb{Q}[x]$ with $\deg u < 3$, $\deg v < 2$ and $u (x^2 + x + 1) + v (x^3 - 3) = \mathrm{Res}(x^2 + x + 1, x^3 - 3)$, and compute that resultant.

### Lean

Mathlib has content and primitive part for polynomials (`Polynomial.content`, `Polynomial.primPart`, `Polynomial.IsPrimitive`), the lemma of Gauss as `Polynomial.IsPrimitive.mul`, the multiplicativity of the content as `Polynomial.content_mul`, and the decomposition $f = \mathrm{cont}(f) \, \mathrm{pp}(f)$ as `Polynomial.eq_C_content_mul_primPart`. The resultant half of the section has no Lean declaration.

### Notes and history

The matrix of this section is named after Sylvester, and the resultant as an elimination tool goes back to Euler and Bezout. The lemma of Gauss is from his *Disquisitiones Arithmeticae* of 1801. TAOCP Section 4.6.1 treats pseudo-division, primitive polynomials, the primitive remainder sequence and the subresultant algorithm, and Section 4.6.2 treats the factorization of polynomials. `GaGe13` treats the resultant and the subresultants in later chapters. The proof of the product formula here goes through the multiplication map on $F[x]/(f)$.
