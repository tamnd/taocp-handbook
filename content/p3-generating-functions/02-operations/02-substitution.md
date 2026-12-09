---
title: Substitution and composition
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2, GKP94:7.3]
requires: [P2.6, P3.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Substitution and composition

### Statement

Replacing $z$ by $cz$, as in Chapter 1, is a special case of a more general step: put a series $H(z)$ in place of $z$ in a series $G$. This is how a known series is turned into a new one, and it is the step behind $z \to -z$, $z \to z^2$ and $z \to z/(1-z)$ below. For formal series it is not always possible, because $\sum a_k H(z)^k$ is an infinite sum of series, and such a sum has a meaning only when finitely many terms contribute to each coefficient. That happens when $H$ has constant term $0$. For $G = 1/(1-z)$ and $H = 1 + z$ the constant term of $\sum_k (1+z)^k$ would be $1 + 1 + 1 + \cdots$, which is no number.

**Definition P3.2.22 (composition).** Let $G(z) = \sum a_k z^k$ and let $H(z) = \sum_{n \ge 1} h_n z^n$ be a series with constant term $0$. The *composition* of $G$ and $H$ is the series
$$G(H(z)) = \sum_{k \ge 0} a_k H(z)^k, \qquad [z^n]\, G(H(z)) = \sum_{k=0}^{n} a_k\, [z^n] H(z)^k.$$
It is also written $G \circ H$.

Lean: `PowerSeries.subst` in recent Mathlib, under the condition that the constant coefficient of `H` is nilpotent (proved in Mathlib); the project does not state the composition of general series.

The sum is well defined because $H^k$ has order at least $k$ (Exercise 1.1-4), so $[z^n] H^k = 0$ for $k > n$. A coefficient of $G \circ H$ is therefore a finite sum, and it uses only $a_0, \dots, a_n$ and $h_1, \dots, h_n$.

**Example P3.2.23.** Let $G = 1/(1-z)$ and $H = z + z^2$. Then $G \circ H = \sum (z + z^2)^k = 1 + (z + z^2) + (z^2 + 2z^3 + z^4) + (z^3 + 3z^4 + \cdots) + \cdots$. The coefficients up to $z^4$ are $1, 1, 2, 3, 5$, because $G \circ H = 1/(1 - z - z^2)$, the generating function of the Fibonacci numbers $F_{n+1}$. For example $[z^3] = 0 + 0 + 2 + 1 = 3$, from $k = 2$ with $2$ and $k = 3$ with $1$.

**Example P3.2.24.** Let $G = 1/(1-z)$ and $H = z/(1-z)$. Then $G \circ H = 1/(1 - z/(1-z)) = (1-z)/(1-2z) = 1 + z + 2z^2 + 4z^3 + \cdots$, the generating function of the compositions of an integer from Section 1.3. The substitution $z \to z/(1-z)$ puts the weight of one part, any positive integer, in place of $z$.

The next question is whether a substitution respects the sum, the product and the derivative, since otherwise an identity could not be carried through it.

**Theorem P3.2.25 (rules for the composition).** Let $H$ and $K$ be series with constant term $0$, and let $G$, $G_1$, $G_2$ be series.

1. $(\alpha G_1 + \beta G_2) \circ H = \alpha (G_1 \circ H) + \beta (G_2 \circ H)$.
2. $(G_1 G_2) \circ H = (G_1 \circ H)(G_2 \circ H)$.
3. If $G$ has an inverse, then $(1/G) \circ H = 1/(G \circ H)$.
4. (Chain rule.) $(G \circ H)' = (G' \circ H) \cdot H'$.
5. (Associativity.) $(G \circ H) \circ K = G \circ (H \circ K)$, and $H \circ K$ has constant term $0$.

Lean: no statement in the project; the project has no statement of these rules.

Rules 1 to 3 say that substituting $H$ is a ring homomorphism. This is why an identity between series survives a substitution: $z$ may be replaced by $z^2$, by $-z$ or by $z/(1-z)$ in any identity of Chapters 1 and 2.

**Example P3.2.26.** The identity $(1-z)\cdot\frac{1}{1-z} = 1$ becomes, with $H = z^2$, $(1 - z^2)\cdot\frac{1}{1-z^2} = 1$. With $H = z/(1-z)$ it becomes $(1 - \frac{z}{1-z}) \cdot \frac{1-z}{1-2z} = 1$, because $\frac{1}{1 - H} = \frac{1-z}{1-2z}$ and $1 - H = \frac{1 - 2z}{1-z}$.

**Example P3.2.27.** Take $G = 1/(1-z)$ and $H = z + z^2$ in the chain rule. Then $G' \circ H = 1/(1-z-z^2)^2$, $H' = 1 + 2z$, and $(G \circ H)' = (1 + 2z)/(1 - z - z^2)^2$, which is the derivative found in Section 2.1 by the rule for the inverse.

Composition with $E$ gives the exponential of a series, and the chain rule shows that it undoes the logarithm of Section 2.1.

**Theorem P3.2.28 (exponential and logarithm of a series).** For a series $H$ with $h_0 = 0$ let $e^{H} = E \circ H$. Then

1. $(e^H)' = H' e^H$.
2. $e^{H_1 + H_2} = e^{H_1} e^{H_2}$ for $H_1, H_2$ with constant term $0$.
3. For $G$ with $g_0 = 1$: $e^{\ln G} = G$; and for $H$ with $h_0 = 0$: $\ln e^{H} = H$.

Lean: no statement in the project, because Mathlib has no logarithm of a general series (not yet stated).

**Example P3.2.29.** $e^{z + z^2} = e^z e^{z^2}$ has the coefficients $1, 1, \frac32, \frac76, \frac{25}{24}$: for example $[z^2] = \frac12 + 1 = \frac32$ and $[z^3] = \frac16 + 1 = \frac76$, from $\frac{z^3}{6}$ and $z \cdot z^2$.

**Example P3.2.30.** The series $e^{z/(1-z)}$ has the coefficients $1, 1, \frac32, \frac{13}{6}, \frac{73}{24}, \dots$ and $n!$ times them are the integers $1, 1, 3, 13, 73, 501, 4051$. Chapter 4 shows that these numbers count the ways to split $n$ labelled things into ordered lists.

Substitution can also cut a series into pieces by the residue of the index, and the simplest cut is into even and odd terms. The two parts come from the substitution $z \to -z$.

**Definition P3.2.31 (even and odd parts).** For $G(z) = \sum a_n z^n$ the *even part* is $G_{\mathrm{ev}}(z) = \sum a_{2n} z^{2n}$ and the *odd part* is $G_{\mathrm{odd}}(z) = \sum a_{2n+1} z^{2n+1}$.

**Theorem P3.2.32 (bisection).** $G_{\mathrm{ev}}(z) = \frac12 (G(z) + G(-z))$ and $G_{\mathrm{odd}}(z) = \frac12 (G(z) - G(-z))$.

Lean: `TAOCP.S1_2_9.eq12_even` and `TAOCP.S1_2_9.eq12_odd` (proved in the Lean project).

Adding $G(z)$ and $G(-z)$ doubles the even terms and cancels the odd ones, and subtracting does the opposite.

**Example P3.2.33.** For $G = 1/(1 - z - z^2)$ with the coefficients $F_{n+1}$: $G(-z) = 1/(1 + z - z^2)$. The sum is $\frac{(1 + z - z^2) + (1 - z - z^2)}{(1-z^2)^2 - z^2} = \frac{2(1 - z^2)}{1 - 3z^2 + z^4}$. So $\sum F_{2n+1} z^{2n} = (1 - z^2)/(1 - 3z^2 + z^4)$. With $w = z^2$: $\sum_n F_{2n+1} w^n = (1 - w)/(1 - 3w + w^2) = 1 + 2w + 5w^2 + 13w^3 + 34w^4 + \cdots$.

**Example P3.2.34.** For $F(z) = z/(1 - z - z^2)$ the same computation gives the even part $\frac12(F(z) + F(-z)) = z^2/(1 - 3z^2 + z^4)$, and so $\sum_n F_{2n} w^n = w/(1 - 3w + w^2) = w + 3w^2 + 8w^3 + 21w^4 + \cdots$.

For a modulus $m$ larger than $2$ the same idea works with the complex $m$th roots of unity in place of $-1$.

**Theorem P3.2.35 (filter by roots of unity).** Let $m \ge 1$, let $\omega = e^{2\pi i/m}$, and let $G$ be a series with complex coefficients. For $0 \le r < m$,
$$\sum_{n \equiv r \ (\mathrm{mod}\ m)} a_n z^n = \frac1m \sum_{j=0}^{m-1} \omega^{-jr}\, G(\omega^j z).$$

Lean: `TAOCP.S1_2_9.eq13` (proved in the Lean project).

For $m = 2$ and $\omega = -1$ this is the bisection. In general the right side is a sum of $m$ series obtained by the change $z \to \omega^j z$, and the sums of roots of unity cancel every term of $G$ except those with $n \equiv r$. If $G$ has real coefficients so does the result, although the proof passes through complex numbers.

The filter turns sums of binomial coefficients over a residue class into closed forms, evaluated at $z = 1$.

**Example P3.2.36.** For $G = (1 + z)^n$, $m = 3$ and $r = 0$, the sum of the binomial coefficients $\binom{n}{k}$ with $3 \mid k$ is $\frac13\bigl(2^n + (1 + \omega)^n + (1 + \omega^2)^n\bigr)$ at $z = 1$. Since $1 + \omega = e^{i\pi/3}$, this is $\frac13 (2^n + 2 \cos \frac{n\pi}{3})$. For $n = 6$ it is $\frac13 (64 + 2) = 22 = 1 + 20 + 1$, and for $n = 7$ it is $\frac13 (128 + 1) = 43 = 1 + 35 + 7$.

**Example P3.2.37.** For $m = 4$ and $r = 1$ the sum of $\binom{n}{k}$ over $k \equiv 1 \pmod 4$ is $2^{n-2} + 2^{n/2 - 1} \sin \frac{n\pi}{4}$. For $n = 5$ it is $8 + 2^{3/2} \sin \frac{5\pi}{4} = 8 - 2 = 6 = \binom51 + \binom55$.

### Proof

A composition is an infinite sum, so the rules of Theorem P3.2.25 are checked on finite pieces, by truncation: up to $z^N$ a composition is a polynomial in $H$, and for polynomials the rules are those of evaluation in a commutative ring. Let $\equiv$ mean equality of the coefficients of $z^0, \dots, z^N$. The coefficient $[z^n] (G \circ H)$ uses only $a_0, \dots, a_n$ and $H$. So if $G_1 \equiv G_2$ then $G_1 \circ H \equiv G_2 \circ H$, and in particular $G \circ H \equiv \sum_{k \le N} a_k H^k$. Also if $H_1 \equiv H_2$ then $G \circ H_1 \equiv G \circ H_2$, because $H_1^k \equiv H_2^k$ for each $k$ by the rule for the product.

*Proof.* For rule 1, the definition is linear in $G$. For rule 2 let $N \ge 0$ and let $P_1$ and $P_2$ be the polynomials of the terms of degree at most $N$ of $G_1$ and $G_2$. For polynomials, $(P_1 P_2)(H) = P_1(H) P_2(H)$ is the rule for the evaluation of a polynomial in a commutative ring. The product $P_1 P_2$ and $G_1 G_2$ have the same coefficients up to $z^N$. So by truncation the two sides of rule 2 agree up to $z^N$, for each $N$. For rule 3, apply rule 2 to $G \cdot (1/G) = 1$: $(G \circ H)((1/G) \circ H) = 1 \circ H = 1$. For rule 4, take first $G = z^k$: $(H^k)' = k H^{k-1} H' = (G' \circ H) H'$ by the rule of the power. By linearity the rule holds for each polynomial. The coefficient of $z^n$ on each side uses only $a_0, \dots, a_{n+1}$, so the rule holds for each series. For rule 5, let $P$ be the polynomial of the terms of $G$ up to degree $N$. Then $G \circ H \equiv P(H)$ up to $z^N$. Composition with $K$ keeps the equivalence up to $z^N$ since $K$ has constant term $0$, so $(G \circ H) \circ K \equiv P(H) \circ K = P(H \circ K)$ by rules 1 and 2, and this is $\equiv G \circ (H \circ K)$. The constant term of $H \circ K$ is $0$ since the composition has only positive powers of $K$. $\square$

Theorem P3.2.28 follows the method of Section 2.1: a series whose derivative is $0$ is its constant term.

*Proof.* For rule 1, the chain rule gives $(E \circ H)' = (E' \circ H) H' = (E \circ H) H'$. For rule 2, let $A = e^{H_1 + H_2}$ and $B = e^{H_1} e^{H_2}$, and let $Q = A/B$. The series $e^{H}$ has constant term $1$, so the quotient exists. By rule 1 and the product rule, both $A$ and $B$ satisfy $Y' = (H_1' + H_2') Y$. So $A'B - AB' = (H_1' + H_2')(AB - AB) = 0$, and $Q' = (A'B - AB')/B^2 = 0$. So $Q$ is constant, and $Q = 1$ since the constant term of $Q$ is $1$. For rule 3, let $K = e^{\ln G}/G$. Then $K' = \frac{(\ln G)'\, e^{\ln G}}{G} - \frac{e^{\ln G} G'}{G^2} = \frac{G'}{G} \cdot \frac{e^{\ln G}}{G} - \frac{e^{\ln G} G'}{G^2} = 0$, and $K$ has constant term $1$, so $K = 1$. For the second claim, $\ln e^H = \int (e^H)'/e^H = \int H' = H$, by the fundamental theorem and $h_0 = 0$. $\square$

The filter, Theorem P3.2.35, and with it the bisection, rest on one fact: the $d$th powers of the $m$th roots of unity add up to $0$ unless $m \mid d$. The proof computes the coefficient of $z^n$ on the right side and sums a geometric progression.

*Proof.* The series $G(\omega z)$ has the coefficient $\omega^n a_n$ at $z^n$, since $z \to \omega z$ multiplies $z^n$ by $\omega^n$. So the right side of the filter has the coefficient $\frac1m a_n \sum_{j=0}^{m-1} \omega^{j(n - r)}$. Let $d = n - r$. If $m \mid d$ then $\omega^{d} = 1$ and the sum is $m$. If $m \nmid d$ then $\omega^d \ne 1$ is a root of $x^m = 1$, and $\sum_{j=0}^{m-1} (\omega^d)^j = \frac{(\omega^d)^m - 1}{\omega^d - 1} = 0$. So the coefficient is $a_n$ if $n \equiv r \pmod m$ and $0$ otherwise. For $m = 2$ and $r = 0, 1$ this is the bisection. $\square$

### Examples

The filter gives a recurrence for the subsequences of a sequence with a linear recurrence, as two cases for the Fibonacci numbers show.

**Example P3.2.38 (every other Fibonacci number).** From $\sum F_{2n} w^n = w/(1 - 3w + w^2)$ the coefficients obey $F_{2n} = 3 F_{2n-2} - F_{2n-4}$. The values are $F_0, F_2, F_4, \dots = 0, 1, 3, 8, 21, 55, 144$, and $3 \cdot 21 - 8 = 55$.

**Example P3.2.39 (every third Fibonacci number).** The recurrence $F_{3n} = 4 F_{3n-3} + F_{3n-6}$ gives $\sum F_{3n} w^n = 2w/(1 - 4w - w^2)$, with the coefficients $0, 2, 8, 34, 144, 610$. Exercise 9 asks for the proof.

**Example P3.2.40 (a binomial sum).** The number of subsets of an $n$-set of even size is $\sum_{k \text{ even}} \binom{n}{k} = \frac12 ((1 + 1)^n + (1 - 1)^n) = 2^{n-1}$ for $n \ge 1$. The values for $n = 1, \dots, 6$ are $1, 2, 4, 8, 16, 32$. For $n = 0$ the term $(1-1)^0$ is $1$ and the sum is $1$, not $2^{-1}$, which is why $n \ge 1$ is needed.

**Example P3.2.41 (substitution by $z^2$).** $G(z^2)$ has the coefficient $a_{n/2}$ at $z^n$ for even $n$ and $0$ for odd $n$. With $G = 1/(1 - z - z^2)$, $G(z^2) = 1/(1 - z^2 - z^4)$ has the coefficients $1, 0, 1, 0, 2, 0, 3, 0, 5$.

### Exercises

Exercises 1 and 2 test composition and the chain rule on small cases. Exercises 3 to 5 use bisection and the filter, and Exercise 9 proves a recurrence that Example P3.2.39 only states. Exercise 6 iterates the substitution $z \to z/(1-z)$, Exercise 7 asks for an inverse under composition, and Exercise 8 for the proof that the exponential undoes the logarithm.

1. [M12] Find the first five coefficients of $e^{z + z^2}$ from the definition of the composition, and check them against $e^z e^{z^2}$.
2. [M15] Prove the chain rule $(G \circ H)' = (G' \circ H) H'$ for $G = z^k$ and then for a polynomial $G$.
3. [M20] Find $\sum_n F_{2n+1} w^n$ and check the first six coefficients.
4. [M22] Find a formula for the number of subsets of an $n$-set with size $\equiv 1 \pmod 4$, by the filter with $m = 4$, and check it for $n = 5, \dots, 9$ by direct counting.
5. [M20] Find the number of subsets of size divisible by $3$ of an $n$-set, check it for $n = 7$, and give the exact value for $n = 9$.
6. [M22] Let $H(z) = z/(1 - z)$. Prove by induction on $k$ that $H^{[k]} = H \circ \cdots \circ H$ ($k$ factors) is $z/(1 - kz)$, and use it to check the associative law for $G = 1/(1-z)$, $H$ and $H$.
7. [M25] Let $H = h_1 z + h_2 z^2 + \cdots$ with $h_1 \ne 0$. Prove that there is exactly one series $K$ with constant term $0$ and $H \circ K = z$, by solving for the coefficients of $K$ one by one. Find the first four coefficients of $K$ for $H = z + z^2$. (Chapter 9 gives a formula for the coefficients.)
8. [M25] Prove that $e^{\ln G} = G$ for a series $G$ with $g_0 = 1$, by showing that the derivative of $e^{\ln G}/G$ is $0$. Use it to compute $e^{\ln(1 + z)}$ up to $z^4$.
9. [M28] Prove that $F_{n+6} = 4 F_{n+3} + F_n$ for $n \ge 0$, and deduce that $\sum F_{3n} w^n = 2w/(1 - 4w - w^2)$.

### Lean

Mathlib has a composition of power series, defined when the constant coefficient of the inner series is nilpotent. The project proves the bisection and the filter. It has no statements for the associativity of the composition, the chain rule, or the laws $e^{\ln G} = G$ and $\ln e^H = H$.

### Notes and history

TAOCP states the change of $z$ as operation D, eq. 1.2.9(11), and the extraction of the terms $a_{mn}$ by the roots of unity as eqs. 1.2.9(12) and 1.2.9(13). The notation $e^H$ for the exponential of a series is used throughout Section 1.2.9 and in Section 2.3.4.4. The rules for the composition are proved here by truncation, so that no question of convergence arises, and the same device shows that an identity between polynomials holds for series.

The substitution $z \to z/(1-z)$ of Example P3.2.24 is the algebraic form of the sequence construction of Section 1.3.
