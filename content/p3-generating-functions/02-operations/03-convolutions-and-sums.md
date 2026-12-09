---
title: Convolutions and sums
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2, GKP94:7.3]
requires: [P2.6, P2.7, P3.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Convolutions and sums

### Statement

A sum of the form $\sum_{k} a_k b_{n-k}$ is the coefficient of a product. When $a_k$ and $b_k$ are binomial coefficients, both series are known, and the product rule gives the sum in closed form at once. The results below are instances of this one trick, and it leads at the end to the binomial transform of sequences. The first step is a series for $(1+z)^r$ with an exponent that need not be a natural number.

**Definition P3.2.42 (binomial series).** For a rational number $r$ let $B_r(z) = \sum_{n \ge 0} \binom{r}{n} z^n$, with $\binom{r}{n} = r(r-1)\cdots(r-n+1)/n!$. For a natural number $r$ this is the polynomial $(1 + z)^r$.

Lean: no statement of the formal series in the project (not yet stated).

**Example P3.2.43.** $B_{-1}(z) = \sum \binom{-1}{n} z^n = \sum (-1)^n z^n = 1/(1+z)$, since $\binom{-1}{n} = (-1)^n$. $B_{-2}(z) = \sum (-1)^n (n+1) z^n = 1/(1+z)^2$.

**Example P3.2.44.** $B_{1/2}(z) = 1 + \tfrac12 z - \tfrac18 z^2 + \tfrac1{16} z^3 - \tfrac{5}{128} z^4 + \cdots$, which is the square root of $1 + z$ of Exercise 1.1-8, as the theorem below shows.

The theorem says that $B_r$ multiplies like the power $(1+z)^r$, and it gives most of the identities of the section.

**Theorem P3.2.45 (the identity of Vandermonde).** For rational numbers $r$, $s$ and each integer $n \ge 0$,
$$\sum_{k=0}^{n} \binom{r}{k}\binom{s}{n-k} = \binom{r+s}{n}.$$
Equivalently $B_r B_s = B_{r+s}$.

Lean: `TAOCP.S1_2_6.eq21`, for $r$ and $s$ in a commutative ring (proved in the Lean project).

P2 Section 7.1 proves the identity by a count of subsets, and here it comes from the product of series. The only new step is the extension to a rational exponent, which uses the fact that two polynomials in $r$ that agree at all natural numbers are equal.

**Example P3.2.46.** For $r = 5$, $s = 4$ and $n = 3$: $\binom50\binom43 + \binom51\binom42 + \binom52\binom41 + \binom53\binom40 = 4 + 30 + 40 + 10 = 84 = \binom93$.

**Example P3.2.47.** For $r = s = \frac12$ the exponents are not natural numbers, so the subset count does not apply, but the theorem still gives $B_{1/2}^2 = B_1 = 1 + z$. The coefficient of $z^2$ on the left is $2 \cdot \binom{1/2}{0}\binom{1/2}{2} + \binom{1/2}{1}^2 = 2 \cdot (-\tfrac18) + \tfrac14 = 0$, as the right side says.

Negative powers of $1-z$ give a second family of convolutions, with the same proof.

**Theorem P3.2.48 (convolution of negative powers).** For integers $a, b \ge 0$ and $n \ge 0$,
$$\sum_{k=0}^{n} \binom{k + a}{a}\binom{n - k + b}{b} = \binom{n + a + b + 1}{a + b + 1}.$$

**Example P3.2.49.** For $a = b = 1$: $\sum_{k=0}^{n} (k+1)(n-k+1) = \binom{n+3}{3}$. For $n = 4$ the terms are $5, 8, 9, 8, 5$, with sum $35 = \binom73$.

**Example P3.2.50.** For $a = 1$, $b = 2$, $n = 3$: $\sum_{k=0}^{3} (k+1)\binom{5-k}{2} = 1 \cdot 10 + 2 \cdot 6 + 3 \cdot 3 + 4 \cdot 1 = 35 = \binom74$.

Vandermonde with $r = s = n$ sums the squares of a row of Pascal's triangle.

**Corollary P3.2.51 (sums of squares).** For $n \ge 0$, $\sum_{k} \binom{n}{k}^2 = \binom{2n}{n}$, and $\sum_{k} \binom{n}{k}\binom{n}{k+1} = \binom{2n}{n+1}$.

**Example P3.2.52.** For $n = 5$ the squares are $1, 25, 100, 100, 25, 1$ with sum $252 = \binom{10}{5}$. For $n = 4$ the products $\binom4k\binom4{k+1}$ are $4, 24, 24, 4$ with sum $56 = \binom{8}{5}$.

**Example P3.2.53.** For $n = 3$: $1 + 9 + 9 + 1 = 20 = \binom63$.

The value $\binom{2n}{n}$ is the middle entry of row $2n$ of Pascal's triangle. The next question is what the series of these middle entries looks like, and the answer is that its square is simple.

**Theorem P3.2.54 (the central binomial coefficients).** Let $S(z) = \sum_{n \ge 0} \binom{2n}{n} z^n$. Then

1. $S(z)^2 = 1/(1 - 4z)$; that is, $\sum_{k=0}^{n} \binom{2k}{k}\binom{2n-2k}{n-k} = 4^n$.
2. $S'(z) = 2 S(z)/(1 - 4z)$; that is, $\sum_{k=0}^{n} \binom{2k}{k} 4^{n-k} = (2n+1)\binom{2n}{n}$.

Lean: no statement in the project (not yet stated).

The series $S$ behaves like $(1 - 4z)^{-1/2}$: rule 1 says that its square is the geometric series for $4$, and rule 2 says that its logarithmic derivative is that of $(1-4z)^{-1/2}$. The central binomial coefficients return in Section 3.3, where $\binom{2n}{n}/(n+1)$ gives the Catalan numbers.

**Example P3.2.55.** Rule 1 for $n = 3$: $\binom00\binom63 + \binom21\binom42 + \binom42\binom21 + \binom63\binom00 = 20 + 12 + 12 + 20 = 64 = 4^3$.

**Example P3.2.56.** Rule 2 for $n = 2$: $\binom00 \cdot 16 + \binom21 \cdot 4 + \binom42 \cdot 1 = 16 + 8 + 6 = 30 = 5 \cdot \binom42$.

The last topic is a transformation of sequences that weights each term with a binomial coefficient, and it is a convolution of $\langle a_k \rangle$ with a row of Pascal's triangle.

**Definition P3.2.57 (binomial transform).** The *binomial transform* of a sequence $\langle a_n \rangle$ is the sequence $b_n = \sum_{k=0}^{n} \binom{n}{k} a_k$.

**Theorem P3.2.58 (the binomial transform).** If $A(z)$ and $B(z)$ are the generating functions of $\langle a_n \rangle$ and of its binomial transform $\langle b_n \rangle$, then
$$B(z) = \frac{1}{1 - z} A\Bigl(\frac{z}{1 - z}\Bigr), \qquad A(z) = \frac{1}{1+z} B\Bigl(\frac{z}{1 + z}\Bigr).$$
The second formula says $a_n = \sum_{k} (-1)^{n-k}\binom{n}{k} b_k$.

On generating functions the transform is the substitution $z \to z/(1-z)$, the same as in the compositions of Section 1.3, together with a factor $1/(1-z)$. Its inverse has the same shape with the signs of $z$ reversed, so $\langle a_n \rangle$ and $\langle b_n \rangle$ carry the same information.

**Example P3.2.59.** The sequence $a_n = 2^n$ has the binomial transform $b_n = \sum_k \binom{n}{k} 2^k = 3^n$. The generating functions agree: $\frac{1}{1-z} \cdot \frac{1}{1 - 2z/(1-z)} = \frac{1}{1 - 3z}$. The sequence $a_n = (-1)^n$ has $b_n = 0^n$, that is $b_0 = 1$ and $b_n = 0$ for $n \ge 1$.

**Example P3.2.60.** The Fibonacci numbers have the binomial transform $\sum_k \binom{n}{k} F_k = F_{2n}$. For $n = 4$: $0 + 4 \cdot 1 + 6 \cdot 1 + 4 \cdot 2 + 3 = 21 = F_8$. The inverse formula gives back $F_3 = 3\cdot 1 - 3 \cdot 3 + 8 = 2$ from $F_0, F_2, F_4, F_6 = 0, 1, 3, 8$.

A partial sum of a row of Pascal's triangle has no closed form in general, but with alternating signs it has one.

**Theorem P3.2.61 (alternating partial sums of a row).** For $n \ge 1$ and $m \ge 0$, $\sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m}$.

**Example P3.2.62.** For $n = 5$, $m = 2$: $1 - 5 + 10 = 6 = \binom42$. For $n = 6$, $m = 3$: $1 - 6 + 15 - 20 = -10 = -\binom53$.

### Proof

The identity of Vandermonde, Theorem P3.2.45, is proved for natural exponents by the binomial theorem, and then extended to rational exponents by the fact that a polynomial in one variable that vanishes at all natural numbers is zero.

*Proof.* Fix integers $r, s \ge 0$. By the binomial theorem $(1 + z)^r (1 + z)^s = (1 + z)^{r+s}$, and the coefficient of $z^n$ gives the identity. Fix $n$ and $s \ge 0$. Both sides are polynomials in $r$ of degree at most $n$, and they agree at each natural number $r$. By the polynomial argument of P2 Section 7.1 they agree for every rational $r$. Now fix $n$ and rational $r$. Both sides are polynomials in $s$ that agree at the natural numbers, so they agree for every rational $s$. $\square$

Theorem P3.2.48 is the same comparison of coefficients for negative powers of $1-z$.

*Proof.* The series $(1 - z)^{-(a+1)}$ has the coefficient $\binom{k + a}{a}$. The product $(1 - z)^{-(a+1)}(1-z)^{-(b+1)} = (1 - z)^{-(a+b+2)}$ has the coefficient $\binom{n + a + b + 1}{a + b + 1}$ at $z^n$. The rule for the product gives the sum. $\square$

Corollary P3.2.51 reads Vandermonde at two coefficients, $n$ and $n+1$.

*Proof.* Vandermonde with $r = s = n$ and the symmetry $\binom{n}{n-k} = \binom{n}{k}$ gives $\binom{2n}{n} = \sum_k \binom{n}{k}\binom{n}{n-k} = \sum_k \binom{n}{k}^2$. For the second sum use the coefficient $n + 1$ of Vandermonde: $\binom{2n}{n+1} = \sum_k \binom{n}{k}\binom{n}{n+1-k} = \sum_k \binom{n}{k}\binom{n}{k-1}$, which is the second sum after the shift $k \to k + 1$. $\square$

In Theorem P3.2.54 the series $S$ is a substitution into $B_{-1/2}$, so its square follows from Vandermonde, and rule 2 follows from the derivative of the square.

*Proof.* The relation $\binom{-1/2}{n} (-4)^n = \binom{2n}{n}$ holds for all $n$ (P2 Section 7.1, Example P2.7.15). So $S(z) = B_{-1/2}(-4z)$, the series $B_{-1/2}$ with $z$ replaced by $-4z$. By Vandermonde $B_{-1/2}^2 = B_{-1}$, and the substitution $z \to -4z$ gives $S^2 = B_{-1}(-4z) = 1/(1 + (-4z)) = 1/(1 - 4z)$. The coefficient of $z^n$ is rule 1. For rule 2, differentiate $S^2 = 1/(1-4z)$: $2 S S' = 4/(1 - 4z)^2 = 4 S^4$, so $S' = 2 S^3$ after division by $2S$ (the series $S$ has the inverse since its constant term is $1$). Also $S^3 = S/(1 - 4z)$. So $S' = 2S/(1 - 4z)$. The coefficient of $z^n$ on the left is $(n+1)\binom{2n+2}{n+1}$, and on the right it is $2 \sum_{k=0}^{n} \binom{2k}{k} 4^{n-k}$. Since $\binom{2n+2}{n+1} = \frac{2(2n+1)}{n+1}\binom{2n}{n}$, one gets $\sum_k \binom{2k}{k}4^{n-k} = (2n+1)\binom{2n}{n}$. $\square$

In Theorem P3.2.58 the forward formula comes from the known series $z^k/(1-z)^{k+1}$, and the inverse from a composition that undoes $z \to z/(1-z)$.

*Proof.* By the known series, $\frac{z^k}{(1-z)^{k+1}}$ has the coefficient $\binom{n}{k}$ at $z^n$. Then $\frac{1}{1-z}A\bigl(\frac{z}{1-z}\bigr) = \sum_k a_k \frac{z^k}{(1-z)^{k+1}}$ has the coefficient $\sum_k a_k \binom{n}{k} = b_n$. Let $\varphi(z) = z/(1-z)$ and $\psi(w) = w/(1+w)$. Then $\varphi(\psi(w)) = \frac{w/(1+w)}{1 - w/(1+w)} = w$, and $1/(1 - \psi(w)) = 1 + w$. By the rules for the composition (Section 2.2) $B(\psi(w)) = \frac{1}{1 - \psi(w)} A(\varphi(\psi(w))) = (1 + w) A(w)$, which is the second formula. For the coefficients, $A(w) = \sum_k b_k \frac{w^k}{(1+w)^{k+1}}$, and $[w^n]\frac{w^k}{(1+w)^{k+1}} = (-1)^{n-k}\binom{n}{k}$ by the substitution $z \to -z$. $\square$

Theorem P3.2.61 needs only the rule for partial sums: division by $1-z$ adds up the coefficients.

*Proof.* The generating function of $\langle \binom{n}{k}(-1)^k \rangle_k$ is $(1-z)^n$. Division by $1 - z$ is a partial sum, and $(1-z)^n / (1-z) = (1 - z)^{n-1}$ has the coefficient $(-1)^m\binom{n-1}{m}$ at $z^m$. $\square$

### Examples

**Example P3.2.63 (a sum of products).** Evaluate $\sum_{k=0}^{n} (k+1)(n - k + 1) 2^{n}$. The factor $2^n$ does not depend on $k$, and the sum is $\binom{n+3}{3}$ by the theorem. So the value is $2^n \binom{n+3}{3}$. For $n = 2$ the terms are $3 \cdot 4, 4 \cdot 4, 3 \cdot 4$, with sum $40 = 4 \cdot 10$.

**Example P3.2.64 (the binomial transform of $n$).** For $a_n = n$ the transform is $\sum_k k\binom{n}{k} = n 2^{n-1}$ by absorption. The generating function gives the same. Here $A(z) = z/(1-z)^2$ and $\varphi = z/(1-z)$ gives $A(\varphi) = \varphi/(1-\varphi)^2 = z(1-z)/(1-2z)^2$. Division by $1 - z$ gives $B(z) = z/(1-2z)^2$, the series of $n 2^{n-1}$.

**Example P3.2.65 (a subset count).** The number of pairs $(S, T)$ of subsets of an $n$-set with $|S| = |T|$ is $\sum_k \binom{n}{k}^2 = \binom{2n}{n}$. For $n = 3$ it is $20$.

### Exercises

Exercises 1 and 3 check identities on small cases. Exercises 2, 4, 8 and 9 ask for proofs of Corollary P3.2.51, Theorem P3.2.48 and the two rules of Theorem P3.2.54. Exercises 5 and 6 work with the binomial transform, and Exercise 7 proves the alternating sum of a row.

1. [M15] Check the identity of Vandermonde for $r = 6$, $s = 5$, $n = 4$ by listing the terms.
2. [M20] Prove $\sum_{k} \binom{n}{k}\binom{n}{k+1} = \binom{2n}{n+1}$ and check it for $n = 4$.
3. [M20] Find $\sum_{k=0}^{n} (k+1)(n - k + 1)$ in closed form and check it for $n = 4$.
4. [M22] Prove that $\sum_{k=0}^{n} \binom{2k}{k}\binom{2n-2k}{n-k} = 4^n$ and check the case $n = 3$ by listing the terms.
5. [M22] Find the binomial transforms of $\langle 3^n \rangle$ and of $\langle (-1)^n \rangle$, and apply the inverse formula to check the answer for $\langle 3^n \rangle$.
6. [M25] Prove that $\sum_{k} \binom{n}{k} F_k = F_{2n}$ with the generating function of the binomial transform.
7. [M24] Prove that $\sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m\binom{n-1}{m}$ for $n \ge 1$, and check it for $n = 5$, $m = 2$.
8. [M22] Prove $\sum_{k} \binom{k + a}{a}\binom{n - k + b}{b} = \binom{n + a + b + 1}{a + b + 1}$ and check it for $a = 1$, $b = 2$, $n = 3$.
9. [M28] Prove that $\sum_{k=0}^{n} \binom{2k}{k} 4^{n-k} = (2n+1)\binom{2n}{n}$ by the derivative of $S(z)$, and check the case $n = 2$.

### Lean

The identity of Vandermonde is proved in the Lean project for a commutative ring. The binomial transform, the convolution of negative powers and the identities for the central binomial coefficients are not stated there.

### Notes and history

TAOCP uses the identity of Vandermonde in Section 1.2.6, eq. 1.2.6(21), and the series of $(1 - 4z)^{-1/2}$ for the central binomial coefficients in Section 1.2.6 and in Section 2.3.4.4.

Some texts call the relation $B(z) = \frac{1}{1-z} A\bigl(\frac{z}{1-z}\bigr)$ the Euler transform, after a narrower result: Euler's transformation of an alternating series, $\sum_n (-1)^n a_n = \sum_n (-1)^n \Delta^n a_0 / 2^{n+1}$ with the differences $\Delta$ of P2 Chapter 3, is this relation for $\langle a_n \rangle$ read at $z = -1$, an identity between numbers rather than formal series. The exponential generating function of Chapter 4 handles the same transform with a product: if $\hat A(z)$ and $\hat B(z)$ are the exponential generating functions then $\hat B(z) = e^z \hat A(z)$.
