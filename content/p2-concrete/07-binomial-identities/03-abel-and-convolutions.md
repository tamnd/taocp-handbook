---
title: Abel's identity and convolutions
sources: [GKP94, Knu97]
reads_with: [GKP94:5.4]
requires: [P1, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Abel's identity and convolutions

### Statement

Vandermonde's convolution of Section 7.1 adds products $\binom rk\binom s{n-k}$ in which the upper indices stay fixed. Sums that arise in counting trees and paths often have the form $\binom{r+tk}{k}$, with the upper index moving along with the lower one, and Vandermonde's convolution does not apply to them as it stands. The polynomials $A_n(x, t)$ defined below govern them. For $t = 0$ these are the binomial coefficients $\binom{x}{n}$, and the convolution formula for them is Vandermonde's; for $t = -2$ and $x = 1$ they are the Catalan numbers. This section proves the convolution formulas by counting sequences and by the polynomial argument, and proves Abel's binomial theorem, an identity of the same kind with powers in place of binomial coefficients.

**Definition P2.7.41 (the polynomials A and B).** Let $n \ge 0$ be an integer. For real $x$ and $t$ define $A_0(x, t) = 1$ and, for $n \ge 1$,
$$A_n(x, t) = \frac{x\,(x - nt - 1)(x - nt - 2)\cdots(x - nt - n + 1)}{n!}.$$
Define also $B_n(x, t) = \binom{x - nt}{n}$. Both are polynomials in $x$ and $t$ of degree at most $n$. When $x \ne nt$, the factorial form of Section 6.2 gives $A_n(x, t) = \dfrac{x}{x - nt}\dbinom{x - nt}{n}$.

**Example P2.7.42.** For $t = 0$ the definition gives $A_n(x, 0) = x(x-1)\cdots(x-n+1)/n! = \binom{x}{n}$, and also $B_n(x, 0) = \binom{x}{n}$. For $n = 3$ and $t = -1$ it gives $A_3(x, -1) = x(x+2)(x+1)/6 = \binom{x+2}{3}$.

**Example P2.7.43.** For $x = 1$ and $t = -2$ the definition gives $A_n(1, -2) = \frac{1}{2n+1}\binom{2n+1}{n}$. The first values are $1, 1, 2, 5, 14, 42$. These are the Catalan numbers $C_n = \frac{1}{n+1}\binom{2n}{n}$, and the two forms agree, because $\binom{2n+1}{n} = \frac{2n+1}{n+1}\binom{2n}{n}$. For $x = 1$ and $t = -3$ the values $A_n(1, -3) = \frac{1}{3n+1}\binom{3n+1}{n}$ are $1, 1, 3, 12, 55, 273$.

Abel's identity is a binomial theorem in which the two arguments of the power shift by $kz$ as $k$ changes. Both sides are polynomials in $y$, so the proof differentiates in $y$ to lower $n$ by one, and then fixes the constant at a single point, where the result of Section 7.2 on differences of polynomials makes the sum vanish.

**Theorem P2.7.44 (Abel's identity).** For all real $x$, $y$ and $z$ and every integer $n \ge 0$,
$$\sum_k \binom{n}{k}\, x(x - kz)^{k-1}(y + kz)^{n-k} = (x + y)^n.$$
The term with $k = 0$ is $y^n$, that is, the factor $x(x - kz)^{k-1}$ has the value $1$ for $k = 0$, and $0^0 = 1$ in the term with $k = n$.

Lean: not in Mathlib.

*Proof.* Fix $x$ and $z$. Let $S_n(y)$ be the left side, a polynomial in $y$. The proof is by induction on $n$. For $n = 0$ the sum has one term, $1$. Let $n \ge 1$ and assume $S_{n-1}(y) = (x + y)^{n-1}$ for all $y$. The derivative of $(y + kz)^{n-k}$ with respect to $y$ is $(n - k)(y + kz)^{n-k-1}$, and $(n - k)\binom{n}{k} = n\binom{n-1}{k}$. So
$$S_n'(y) = n \sum_k \binom{n-1}{k} x(x - kz)^{k-1}(y + kz)^{n-1-k} = n S_{n-1}(y) = n(x + y)^{n-1}.$$
The polynomial $S_n(y) - (x + y)^n$ has the derivative zero, so it is a constant. To find the constant, put $y = -x$. Then $y + kz = -(x - kz)$, and every term has the form $\binom{n}{k}(-1)^{n-k} x (x - kz)^{n-1}$; for $k = 0$ this is $(-1)^n x^n$, which is the term $y^n$. So
$$S_n(-x) = x \sum_k \binom{n}{k}(-1)^{n-k} p(k), \qquad p(k) = (x - kz)^{n-1}.$$
The function $p$ is a polynomial in $k$ of degree at most $n - 1$. By the theorem on the difference of a polynomial in Section 7.2, the sum is $\Delta^n p(0) = 0$. So $S_n(-x) = 0 = (x - x)^n$, the constant is zero, and $S_n(y) = (x + y)^n$ for all $y$. $\square$

The convolutions are proved by a count: the numbers $A_n(r, -u)$ count sequences of integers whose partial sums stay positive.

**Definition P2.7.45 (good sequence).** Let $a_1, a_2, \dots, a_m$ be integers. The sequence is *good* if each partial sum $a_1 + \cdots + a_i$, for $1 \le i \le m$, is positive. Its *cyclic shifts* are the $m$ sequences $a_j, a_{j+1}, \dots, a_m, a_1, \dots, a_{j-1}$ for $1 \le j \le m$.

**Example P2.7.46.** The sequence $1, 1, -1$ has the partial sums $1, 2, 1$, so it is good. Its cyclic shifts are $1, 1, -1$, then $1, -1, 1$ with the partial sums $1, 0, 1$, and $-1, 1, 1$. Only the first shift is good, and the sum of the terms is $1$.

**Example P2.7.47.** The sequence $1, 0, 1, -1, 1$ has the sum $2$. Its shifts that start at $a_1$ and at $a_5$ are good: the shifts are $1, 0, 1, -1, 1$ and $1, 1, 0, 1, -1$, with the partial sums $1, 1, 2, 1, 2$ and $1, 2, 2, 3, 2$. The other three shifts start with $0$, with $1, -1$ and with $-1$, so they are not good. So exactly $2$ shifts are good, and $2$ is the sum.

Both examples show the number of good shifts equal to the sum of the terms, and that is the cycle lemma. The proof reads the partial sums as a walk that climbs by $r$ in each period. A shift is good when it starts at a low point of the walk, below everything that follows, and because the steps are at most $1$ the walk leaves each height for the last time at exactly one such point.

**Lemma P2.7.48 (cycle lemma).** Let $a_1, \dots, a_m$ be integers with $a_i \le 1$ for each $i$ and with the sum $r = a_1 + \cdots + a_m \ge 1$. Then exactly $r$ of the $m$ cyclic shifts of the sequence are good.

Lean: not in Mathlib.

*Proof.* Extend the sequence to all integer indices by $a_{i+m} = a_i$, and let $s_i$ be the partial sums with $s_0 = 0$ and $s_i - s_{i-1} = a_i$ for every integer $i$. Then $s_{i+m} = s_i + r$. The shift that starts at $a_{p+1}$ is good exactly when $s_i > s_p$ for $p < i \le p + m$. Since $s_{i+m} = s_i + r > s_i$, this holds exactly when $s_i > s_p$ for every $i > p$. Call such an index $p$ a *low point*.

For each integer $v$ let $p(v)$ be the largest $p$ with $s_p \le v$. It exists, because $s_i \to \infty$ as $i \to \infty$ and $s_i \to -\infty$ as $i \to -\infty$. Each step $a_{p+1}$ is at most $1$ and $s_{p(v)+1} > v$, so $s_{p(v)} \ge v$, and thus $s_{p(v)} = v$. By the choice of $p(v)$, every later partial sum exceeds $v$, so $p(v)$ is a low point. Conversely, a low point $p$ is $p(s_p)$. So $v \mapsto p(v)$ is a one to one map from the integers onto the low points. It is increasing: for $v < w$, $s_{p(v)} = v \le w$ gives $p(v) \le p(w)$, and $s_{p(w)} = w \ne v$ gives $p(v) \ne p(w)$. It also satisfies $p(v + r) = p(v) + m$, because $s_{p+m} = s_p + r$.

Let $v_0$ be the smallest $v$ with $p(v) \ge 0$. Then $p(v_0 + r - 1) = p(v_0 - 1) + m < m$ and $p(v_0 + r) = p(v_0) + m \ge m$. The map is increasing, so the low points in $\{0, 1, \dots, m-1\}$ are exactly $p(v_0), \dots, p(v_0 + r - 1)$. These are $r$ low points, so $r$ shifts are good. $\square$

The cycle lemma turns a count of all sequences into a count of good ones: each of the $\binom mn$ sequences has $r$ good shifts, and each good sequence arises from $m$ pairs of a sequence and a shift.

**Theorem P2.7.49 (count of good sequences).** Let $r \ge 1$, $u \ge 1$ and $n \ge 0$ be integers. The number of good sequences of length $r + un$ that contain $n$ terms equal to $1 - u$ and $r + un - n$ terms equal to $1$ is $A_n(r, -u) = \dfrac{r}{r + un}\dbinom{r + un}{n}$.

Lean: not in Mathlib.

*Proof.* Let $m = r + un$. The sum of every such sequence is $(m - n) + n(1 - u) = r$. There are $\binom{m}{n}$ such sequences, one for each set of $n$ positions for the terms $1 - u$. Count the pairs $(a, j)$ in which $a$ is such a sequence and $1 \le j \le m$ is a position where a good shift of $a$ starts. By the cycle lemma, each $a$ is in exactly $r$ pairs, so there are $r\binom{m}{n}$ pairs. Each pair gives the good sequence $b$ that is the shift of $a$ at $j$. For a fixed good $b$ and a fixed $j$ there is exactly one $a$ whose shift at $j$ is $b$, so each good $b$ comes from exactly $m$ pairs. So the number of good sequences is $\frac{r}{m}\binom{m}{n}$, and this is $A_n(r, -u)$ by the definition. $\square$

Now the convolution of $A$ is a statement about splitting a good sequence at the last time its partial sums equal $s$. The count proves it only for $t=-u$ with integers $r,s,u\ge1$; the polynomial argument of Section 7.1 does the rest.

**Theorem P2.7.50 (convolution of A).** For all real $r$, $s$ and $t$ and every integer $n \ge 0$,
$$\sum_k A_k(r, t)\, A_{n-k}(s, t) = A_n(r + s, t).$$

Lean: not in Mathlib.

*Proof.* Both sides are polynomials in $r$, $s$ and $t$. By the polynomial argument of Section 7.1 it is enough to prove the identity for integers $r \ge 1$, $s \ge 1$ and $t = -u$ with $u \ge 1$. In that case the right side counts the good sequences with total $r + s$ and $n$ terms equal to $1 - u$. Let $c$ be such a sequence with the partial sums $s_0 = 0, s_1, \dots, s_M$. Every step up is exactly $+1$, and the walk starts at $0 < s$ and ends at $r + s > s$, so it takes the value $s$ at least once. Let $p$ be the last index with $s_p = s$. After $p$ the walk never takes the value $s$ again, and it ends above $s$, so $s_i > s$ for $i > p$. So the first $p$ terms form a good sequence with total $s$, and the remaining terms form a good sequence with total $r$. Conversely, put a good sequence with total $s$ in front of a good sequence with total $r$; the result is good, its total is $r + s$, and the last visit to the value $s$ is at the junction. So this split is a one to one correspondence. If the first part has $k$ terms equal to $1 - u$, the count of the previous theorem gives $A_k(s, -u)\,A_{n-k}(r, -u)$ choices. The sum over $k$ is symmetric in $r$ and $s$ after the change $k \mapsto n - k$, and this proves the identity. $\square$

The polynomials $B_n$ do not count good sequences, but they are sums of shifted copies of $A$, and the convolution of $A$ with $B$ follows by algebra from a relation between the two.

**Lemma P2.7.51 (from B to A).** For every integer $n \ge 1$ and all real $x$ and $t$,
$$B_n(x, t) = A_n(x, t) - t\,B_{n-1}(x - t - 1, t),$$
and thus, for every $n \ge 0$, $B_n(x, t) = \sum_{j=0}^{n} (-t)^j A_{n-j}(x - j(t+1), t)$.

Lean: not in Mathlib.

*Proof.* Both sides of the first equation are polynomials in $x$ and $t$, so it is enough to prove it when $y = x - nt$ is not zero. Then $A_n(x, t) = \frac{x}{y}\binom{y}{n}$ and
$$B_n(x, t) - A_n(x, t) = \binom{y}{n}\Bigl(1 - \frac{x}{y}\Bigr) = -t\,\frac{n}{y}\binom{y}{n} = -t\binom{y-1}{n-1},$$
by absorption. Since $(x - t - 1) - (n-1)t = y - 1$, the last coefficient is $B_{n-1}(x - t - 1, t)$. The second equation follows by induction on $n$: for $n = 0$ both sides are $1$, and the first equation reduces the case $n$ to the case $n - 1$ with $x - t - 1$ in place of $x$. $\square$

**Theorem P2.7.52 (convolution of A and B).** For all real $r$, $s$ and $t$ and every integer $n \ge 0$,
$$\sum_k A_k(r, t)\, B_{n-k}(s, t) = B_n(r + s, t).$$

Lean: not in Mathlib.

*Proof.* Expand $B_{n-k}(s, t)$ by the lemma, change the order of the two finite sums and use the convolution of $A$:
$$\sum_k A_k(r, t)\sum_j (-t)^j A_{n-k-j}(s - j(t+1), t) = \sum_j (-t)^j A_{n-j}(r + s - j(t+1), t).$$
By the lemma again, the right side is $B_n(r + s, t)$. $\square$

With the definitions written out, this theorem is
$$\sum_k \binom{r - tk}{k}\binom{s - t(n-k)}{n-k}\frac{r}{r - tk} = \binom{r + s - tn}{n},$$
where the factor $\frac{r}{r - tk}$ means $1$ for $k = 0$ and the term means $A_k(r, t)B_{n-k}(s, t)$ when $r = tk$.

### Proof

Abel's identity is proved by calculus on polynomials: the derivative in $y$ moves $n$ to $n - 1$, and one value of $y$ fixes the constant. The value $y = -x$ makes each term a polynomial in $k$ of low degree times $\binom{n}{k}(-1)^{n-k}$, so Section 7.2 kills the sum.

The convolutions are proved by a count. The numbers $A_n(r, -u)$ count good sequences, by the cycle lemma, and a good sequence with total $r + s$ splits in one way at the last time its partial sums take the value $s$. This proves the convolution of $A$ for positive integers, and the polynomial argument of Section 7.1 extends it to all real $r$, $s$ and $t$. The convolution of $A$ and $B$ then follows by algebra, because $B_n$ is a sum of shifted copies of $A$.

### Examples

**Example P2.7.53.** The convolution of $A$ with $r = s = 1$ and $t = -2$ gives $\sum_k C_k C_{n-k} = A_n(2, -2) = \frac{2}{2n+2}\binom{2n+2}{n} = C_{n+1}$, the recurrence of the Catalan numbers. For $n = 3$: $1 \cdot 5 + 1 \cdot 2 + 2 \cdot 1 + 5 \cdot 1 = 14$.

**Example P2.7.54.** The convolution of $A$ and $B$ with $r = 1$, $s = 0$ and $t = -2$ gives $B_{n-k}(0, -2) = \binom{2n-2k}{n-k}$ and $B_n(1, -2) = \binom{2n+1}{n}$. So
$$\sum_k C_k\binom{2n-2k}{n-k} = \binom{2n+1}{n}.$$
For $n = 2$ the terms are $1 \cdot 6 + 1 \cdot 2 + 2 \cdot 1 = 10 = \binom52$.

**Example P2.7.55.** With $r = 1$, $s = 0$ and $t = -3$ the same theorem gives $\sum_k \frac{1}{2k+1}\binom{3k}{k}\binom{3n-3k}{n-k} = \binom{3n+1}{n}$, because $A_k(1, -3) = \frac{1}{3k+1}\binom{3k+1}{k} = \frac{1}{2k+1}\binom{3k}{k}$. For $n = 2$: $1 \cdot 15 + 1 \cdot 3 + 3 \cdot 1 = 21 = \binom72$.

**Example P2.7.56.** Abel's identity with $x = 1$, $z = -1$ and $y = n$ gives $\sum_k \binom{n}{k}(k+1)^{k-1}(n-k)^{n-k} = (n+1)^n$. For $n = 2$ the terms are $4$, $2$ and $3$, and the sum is $9 = 3^2$. For $n = 3$ the terms are $27$, $12$, $9$ and $16$, and the sum is $64 = 4^3$.

**Example P2.7.57.** The good sequences with $r = 1$, $u = 2$ and $n = 3$ have length $7$, three terms $-1$ and four terms $1$. The count is $A_3(1, -2) = 5$, and each of the five sequences starts with $1$. After the first term comes one of $1,1,1,-1,-1,-1$, then $1,1,-1,1,-1,-1$, then $1,1,-1,-1,1,-1$, then $1,-1,1,1,-1,-1$ and then $1,-1,1,-1,1,-1$.

### Exercises

Exercises 1, 2 and 5 compute with the definitions and with Abel's identity. Exercises 3 and 4 test the counting side: one lists good sequences and compares with the formula, the other asks which hypothesis of the cycle lemma fails. Exercises 6, 7 and 9 apply the two convolutions, and Exercise 8 uses good sequences to count balanced ones.

1. [10] Write $A_3(x, 1)$ and $A_3(x, -1)$ as products of linear factors, and compute $A_3(5, 1)$.
2. [M15] Check Abel's identity for $n = 2$ by an expansion of the three terms.
3. [M18] List the good sequences with $r = 1$, $u = 3$ and $n = 2$, and compare their number with $A_2(1, -3)$.
4. [M15] The sequence $3, -1$ has the sum $2$. How many of its cyclic shifts are good? Which hypothesis of the cycle lemma fails?
5. [M20] Put $y = 0$ and $z = 1$ in Abel's identity. Write the identity that results, and check it for $n = 3$.
6. [M20] Use the convolution of $A$ and $B$ to prove $\sum_k C_k\binom{2n-2k+1}{n-k} = \binom{2n+2}{n}$, and check it for $n = 2$.
7. [M20] Prove that $A_n(0, t) = [n = 0]$, and deduce that $\sum_k A_k(r, t)A_{n-k}(-r, t) = [n = 0]$ for all real $r$ and $t$.
8. [M22] A sequence of $n$ terms $1$ and $n$ terms $-1$ is *balanced* if all its partial sums are nonnegative. Use the count of good sequences to prove that there are $C_n$ balanced sequences.
9. [M20] Let $T_k = A_k(1, -3)$. Use the convolution of $A$ to find a closed form for $\sum_k T_k T_{n-k}$, and check it for $n = 3$.

### Lean

None of the results of this section is in Mathlib, except that Mathlib has the Catalan numbers with their recurrence and closed form, which gives Example P2.7.53. A formal statement should use the polynomial form of $A_n$ and $B_n$, which has no exception at $x = nt$. A formal proof of the convolution of $A$ would need the cycle lemma, a bijection on sequences and the polynomial argument, and none of these is available in Mathlib in a ready form.

### Notes and history

Niels Henrik Abel published his identity in 1826, in a paper on series. The cycle lemma is due to Aryeh Dvoretzky and Theodore Motzkin (1947), and the same idea is in the ballot problem of Joseph Bertrand (1887). The polynomials $A_n(x, t)$ appear in the work of Heinrich August Rothe (1793) and Hagen (1891).

TAOCP states Abel's identity as eq. 1.2.6(16), the convolution of $A$ and $B$ as eq. 1.2.6(26) and the convolution of $A$ as eq. 1.2.6(30); eqs. 1.2.6(27) to 1.2.6(29) are special cases with worked sums like those above. The term $(k+1)^{k-1}$ in Example P2.7.56 counts the labeled trees on $k + 1$ vertices, a fact of Section 2.3.4.4, and Abel's identity is the main tool for sums over trees and mappings in Volume 3. The generating function of $A_n(x, t)$ is a power of the solution of the equation $w = 1 + z w^{-t}$, and P3 proves this with Lagrange inversion. GKP94 Section 5.4 calls these generating functions the generalized binomial series. TAOCP counts the binary trees with the Catalan numbers in Section 2.3.4.4.
