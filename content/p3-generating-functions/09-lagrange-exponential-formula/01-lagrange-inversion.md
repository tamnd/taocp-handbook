---
title: Lagrange inversion
sources: [GKP94, Knu97]
reads_with: [GKP94:5.4]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Lagrange inversion

### Statement

Section 2.2 settled that a series $H = h_1 z + h_2 z^2 + \cdots$ with $h_1 \ne 0$ can be undone by composition, and found the inverse by solving for its coefficients one at a time. That is a recursion, and a recursion is no use when one wants a single coefficient, say the millionth, or a formula that can be summed and estimated. Lagrange found a formula in which the $n$th coefficient of the inverse is the coefficient of $z^{n-1}$ in the $n$th power of one explicit series. The first task is to make the inverse precise, since everything rests on it.

**Definition P3.9.1 (compositional inverse).** Let $H$ be a series with $H(0) = 0$. A series $K$ with $K(0) = 0$ is a *compositional inverse* of $H$ when $H(K(z)) = z$ and $K(H(z)) = z$.

Lean: Mathlib has `PowerSeries.substInv`, the series $Q$ with $P(Q(X)) = X$ for $P$ with constant coefficient $0$ and an invertible coefficient of $X$, together with `PowerSeries.subst_substInv_right` and `PowerSeries.subst_substInv_left` (proved in Mathlib); the project does not state it.

The condition $K(0) = 0$ is what lets $H(K(z))$ be formed, by the definition of composition in Section 2.2.

**Example P3.9.2.** For $H = z/(1-z)$ the series $K = z/(1+z)$ is an inverse. Indeed $1 - K = 1/(1+z)$, so $H(K) = \frac{z/(1+z)}{1/(1+z)} = z$, and in the other order $1 + H = 1/(1-z)$ gives $K(H) = \frac{z/(1-z)}{1/(1-z)} = z$.

**Example P3.9.3.** For $H = z + z^2$ the series $K = z - z^2 + 2z^3 - 5z^4 + \cdots$ is an inverse up to order $4$. Here $K^2 = z^2 - 2z^3 + 5z^4 - \cdots$, and $K + K^2 = z + 0z^2 + (2 - 2)z^3 + (-5 + 5)z^4 + \cdots = z + O(z^5)$. The coefficients are the Catalan numbers with alternating signs, and the theorem below explains why.

Not every series has an inverse. If $H$ has $h_1 = 0$, then $H(K)$ is a sum of powers $K^j$ with $j \ge 2$ and has order at least $2$, so it is never $z$. The condition $h_1 \ne 0$ is also enough.

**Theorem P3.9.4 (existence and uniqueness of the inverse).** Let the coefficients lie in a field, and let $H$ be a series with $h_0 = 0$ and $h_1 \ne 0$. Then there is exactly one series $K$ with $K(0) = 0$ and $H(K(z)) = z$, and this $K$ also satisfies $K(H(z)) = z$. So $H$ has exactly one compositional inverse. Conversely, a series with $h_0 = 0$ and $h_1 = 0$ has none.

Lean: `PowerSeries.substInv`, `PowerSeries.subst_substInv_right`, `PowerSeries.subst_substInv_left`, and for uniqueness `PowerSeries.eq_substInvOfIsUnit_of_subst_eq_X` (proved in Mathlib); the project does not state it.

This is the statement that Exercise 2.2-7 asks for, and the proof below is the solution of that exercise. The second equation $K(H) = z$ is not a repetition of the first, because composition is not commutative; it follows from associativity.

Lagrange's formula needs the inverse in a special shape. Write $H(z) = z/\varphi(z)$ for a series $\varphi$ with $\varphi(0) \ne 0$; this is possible exactly when $h_1 \ne 0$, with $\varphi = z/H$. The inverse $T$ then satisfies $T = z\varphi(T)$, which is an equation with $T$ on both sides, and the formula says how to read the coefficients of $T$, and of every series $F(T)$, from $\varphi$. The proof needs the coefficient of $z^{-1}$, so it needs series with negative powers.

**Definition P3.9.5 (Laurent series and residue).** A *formal Laurent series* is a sum $G = \sum_{n \ge -m} g_n z^n$ in which only finitely many negative powers occur. The sum, the product, and the derivative $G' = \sum n g_n z^{n-1}$ are defined as for series. The *residue* of $G$ is the coefficient of $z^{-1}$:
$$\operatorname{res} G = [z^{-1}]\, G(z).$$

Lean: no statement in the project (not yet stated). Mathlib has Laurent series as `LaurentSeries`, but not the residue.

The Laurent series form a ring that contains the series, and $z^{-1}$ in it is the inverse of $z$. When the coefficients lie in a field, every nonzero Laurent series is $z^r U$ with $U$ a series and $U(0) \ne 0$, and then $z^{-r}U^{-1}$ is its inverse. So a series $H = h_1z + \cdots$ with $h_1 \ne 0$, which is $zU$ with $U(0) = h_1 \ne 0$, has all integer powers $H^k$, and $H^k$ has order exactly $k$.

**Example P3.9.6.** The Laurent series $e^z/z^3 = z^{-3} + z^{-2} + \frac12 z^{-1} + \frac16 + \cdots$ has residue $\frac12$. In general $\operatorname{res}(z^{-m}A) = [z^{m-1}]A$ for a series $A$, which is the way the proof below turns a residue into an ordinary coefficient.

**Example P3.9.7.** The Laurent series $\dfrac{1}{z(1-z)} = z^{-1} + 1 + z + z^2 + \cdots$ has residue $1$. The derivative of a Laurent series never has a $z^{-1}$ term: the derivative of $z^n$ is $nz^{n-1}$, and the power $z^{-1}$ would come from $n = 0$, whose coefficient is $0$. So $\operatorname{res} G' = 0$ for every $G$, and this is the one fact about residues that the proof uses.

The key computation is the residue of $H^k H'$. For $k \ne -1$ this is a derivative, so it has residue $0$, and for $k = -1$ it is the logarithmic derivative, which starts with $1/z$.

**Lemma P3.9.8 (the residue of $H^kH'$).** Let $H$ be a series with $h_0 = 0$ and $h_1 \ne 0$, with coefficients in a field of characteristic $0$. For every integer $k$,
$$\operatorname{res}\bigl(H^k H'\bigr) = \begin{cases} 1 & k = -1,\\ 0 & k \ne -1.\end{cases}$$

Lean: no statement in the project (not yet stated).

The lemma is the formal version of the integral $\frac1{2\pi i}\oint H^k H'\,dz$ around the origin, which is $1$ for $k = -1$ and $0$ otherwise, and P5 proves the analytic form in its chapter on residues.

**Example P3.9.9.** For $H = z + z^2$ and $k = -1$: $H'/H = \frac{1 + 2z}{z(1+z)} = \frac1z + \frac1{1+z}$, and the residue is $1$. For $k = -2$: $H^{-2}H' = z^{-2}(1+2z)(1+z)^{-2} = z^{-2}(1 + 0\cdot z + \cdots)$, because $(1+2z)(1 - 2z + 3z^2 - \cdots)$ has the coefficient $-2 + 2 = 0$ at $z$. So the residue is $0$.

**Example P3.9.10.** For $H = z$ the lemma says that $\operatorname{res} z^k = 1$ for $k = -1$ and $0$ for the other $k$, which is the definition of the residue.

With the residue lemma in hand, the theorem can be stated in all its forms at once.

**Theorem P3.9.11 (Lagrange inversion).** Let the coefficients lie in a field of characteristic $0$, and let $\varphi$ be a series with $\varphi(0) \ne 0$.

1. There is exactly one series $T$ with $T(0) = 0$ and $T = z\,\varphi(T)$.
2. For every series $F$ and every $n \ge 1$,
$$[z^n]\, F(T) = \frac1n\,[z^{n-1}]\, F'(z)\,\varphi(z)^n.$$
3. In particular, for $k \ge 1$ and $n \ge 1$, $[z^n]\,T^k = \dfrac kn\,[z^{n-k}]\,\varphi(z)^n$, where $[z^{m}]$ of a series is $0$ for $m < 0$. For $k = 1$: $[z^n]\,T = \frac1n [z^{n-1}]\varphi(z)^n$.
4. For every series $F$ and every $n \ge 0$,
$$[z^n]\, F(T) = [z^n]\, F(z)\,\varphi(z)^{n-1}\bigl(\varphi(z) - z\varphi'(z)\bigr).$$

Lean: no statement in the project (not yet stated). Mathlib has the compositional inverse and the chain rule `PowerSeries.derivative_subst`, but not the formula for its coefficients.

Part 2 is Lagrange's formula, and part 4 is the same formula with the derivative of $F$ moved onto the other factor; it is useful when $F$ is a series whose derivative is awkward. The case $n=0$ in part 4 holds because $[z^0]F(T) = F(0)$ and $\varphi^{-1}(\varphi - z\varphi')$ has constant term $1$.

**Example P3.9.12.** Let $\varphi(z) = 1 + z$. Then $T = z(1+T)$ gives $T = z/(1-z)$, and the formula gives $[z^n]T = \frac1n[z^{n-1}](1+z)^n = \frac1n\binom{n}{n-1} = 1$ for all $n \ge 1$, as it should. For $T^2 = z^2/(1-z)^2$ it gives $[z^n]T^2 = \frac2n[z^{n-2}](1+z)^n = \frac2n\binom n2 = n - 1$, and indeed $z^2/(1-z)^2 = \sum (n-1)z^n$.

**Example P3.9.13.** Let $\varphi = e^z$, so $T = ze^{T}$. Then $[z^n]T = \frac1n[z^{n-1}]e^{nz} = \frac1n\cdot\frac{n^{n-1}}{(n-1)!} = \frac{n^{n-1}}{n!}$, so $T = z + z^2 + \frac32 z^3 + \frac83 z^4 + \cdots$, and $T^2$ has $[z^3]T^2 = \frac23[z^1]e^{3z} = 2$. By hand, $T^2 = (z + z^2 + \cdots)^2 = z^2 + 2z^3 + \cdots$, which agrees. This series is the generating function of the rooted trees of Section 9.2.

The theorem gives at once the coefficients of the compositional inverse promised in Section 2.2.

**Corollary P3.9.14 (the coefficients of the inverse).** Let $H$ be a series with $h_0 = 0$ and $h_1 \ne 0$, with coefficients in a field of characteristic $0$, and let $K$ be its inverse. Then for $k \ge 1$ and $n \ge 1$,
$$[z^n]\,K(z)^k = \frac kn\,[z^{n-k}]\Bigl(\frac{z}{H(z)}\Bigr)^n.$$

Lean: no statement in the project (not yet stated).

The series $z/H(z)$ has constant term $1/h_1$, so it is a series, and it plays the role of $\varphi$.

**Example P3.9.15.** For $H = z + z^2$, $z/H = 1/(1+z)$, and the corollary with $k = 1$ gives
$$[z^n]K = \frac1n[z^{n-1}](1+z)^{-n} = \frac1n\binom{-n}{n-1} = \frac{(-1)^{n-1}}n\binom{2n-2}{n-1} = (-1)^{n-1}C_{n-1},$$
using $\binom{-n}{m} = (-1)^m\binom{n+m-1}{m}$. This is the signed Catalan series found above: for $n = 4$ it is $-C_3 = -5$.

**Example P3.9.16.** For $H = z - z^3$, $z/H = (1 - z^2)^{-1}$, and $[z^n]K = \frac1n[z^{n-1}](1-z^2)^{-n}$. This is $0$ for even $n$, and for $n = 2m+1$ it is $\frac{1}{2m+1}\binom{3m}{m}$, because $[z^{2m}](1-z^2)^{-n} = \binom{n+m-1}{m} = \binom{3m}{m}$. So $K = z + z^3 + 3z^5 + 12z^7 + \cdots$, and the numbers $1, 1, 3, 12$ are those of the ternary trees of Section 9.2.

### Proof

Existence and uniqueness of the inverse come from the coefficient of $z^n$ in $H(K)$. Write $K = \sum_{j \ge 1}k_jz^j$. Then
$$[z^n]H(K) = \sum_{j=1}^n h_j\,[z^n]K^j = h_1k_n + \sum_{j=2}^n h_j\,[z^n]K^j,$$
because $K$ has order at least $1$, so $K^j$ has order at least $j$ and $K^j$ contributes only for $j \le n$. For $j \ge 2$ the coefficient $[z^n]K^j$ is a sum of products $k_{a_1}\cdots k_{a_j}$ with $a_1 + \cdots + a_j = n$ and all $a_i \ge 1$, so each index is at most $n - 1$. Hence the condition $[z^n]H(K) = [n = 1]$ reads $h_1k_1 = 1$ for $n = 1$, and for $n \ge 2$
$$k_n = -\frac1{h_1}\sum_{j=2}^n h_j\,[z^n]K^j,$$
in which the right side depends on $k_1, \dots, k_{n-1}$ only. Since $h_1 \ne 0$ these equations have exactly one solution, so there is exactly one $K$ with $H(K) = z$.

Now $K$ has $k_1 = 1/h_1 \ne 0$, so the same argument applied to $K$ gives a series $L$ with $L(0) = 0$ and $K(L) = z$. Associativity of composition (Theorem P3.2.25) gives
$$H = H(z) = H\bigl(K(L)\bigr) = \bigl(H \circ K\bigr)(L) = z \circ L = L,$$
so $L = H$ and $K(H) = K(L) = z$. If $h_1 = 0$, the series $H(K)$ has order at least $2$ for every $K$ with $K(0) = 0$, so no inverse exists. $\square$

The residue facts need two small rules for Laurent series. The product rule $(GH)' = G'H + GH'$ holds for Laurent series: both sides are bilinear in $(G, H)$, so it is enough to check it on monomials, where $(z^{a+b})' = (a+b)z^{a+b-1} = az^{a-1}z^b + bz^az^{b-1}$. For a Laurent series $H$ that has an inverse, the power rule $(H^m)' = mH^{m-1}H'$ holds for all integers $m$. For $m \ge 0$ it follows by induction from the product rule. For $m = -j < 0$, differentiate $H^jH^{-j} = 1$ to get $(H^{-j})' = -(H^j)'H^{-2j} = -jH^{j-1}H'H^{-2j} = -jH^{-j-1}H'$.

*Proof of the residue lemma.* Let $k \ne -1$. By the power rule, $H^kH' = \frac1{k+1}(H^{k+1})'$, which exists because the characteristic is $0$ and $k + 1 \ne 0$. A derivative has residue $0$, so $\operatorname{res}(H^kH') = 0$. Let $k = -1$. Write $H = zU$ with $U$ a series and $U(0) = h_1 \ne 0$. Then $H' = U + zU'$ and
$$\frac{H'}{H} = \frac{U + zU'}{zU} = \frac1z + \frac{U'}{U}.$$
The series $U'/U$ has no negative powers, so the residue is $1$. $\square$

The idea of the proof of Lagrange's theorem is to put $z = H(T)$ in reverse. The series $F(T(w))$ in the variable $w$ has the coefficient $c_n$ that is wanted. Put $w = H(z)$, which turns $T(w)$ back into $z$, differentiate, and divide by $H^n$; then the residue picks out $c_n$ from the whole sum, because the residue lemma kills every other power.

*Proof of Lagrange's theorem.* Part 1. Let $H = z/\varphi$. It has $H(0) = 0$ and $H'(0) = 1/\varphi(0) \ne 0$, so by the existence theorem it has an inverse $K$ with $H(K) = z$ and $K(H) = z$. Now $H(K) = K\cdot(1/\varphi)(K) = K/\varphi(K)$ by the rules for a product and for an inverse under composition (Theorem P3.2.25, parts 2 and 3), so $K/\varphi(K) = z$, that is $K = z\varphi(K)$, and $K$ is a solution. If $T$ is any series with $T(0) = 0$ and $T = z\varphi(T)$, then $[z^n]T = [z^{n-1}]\varphi(T)$, and the right side involves only $t_1, \dots, t_{n-1}$ because $\varphi(T) = \sum_j \varphi_jT^j$ and $[z^{n-1}]T^j$ is built from coefficients of $T$ with index at most $n - 1$. So the coefficients of $T$ are determined one after another, and the solution is unique, which means $T = K$.

Part 2. Let $T$ be the series of part 1, and let $H = z/\varphi$, so that $T$ is the inverse of $H$ and $T(H(z)) = z$. Write $F(T(w)) = \sum_{k \ge 0}c_kw^k$, so that $c_n$ is the coefficient wanted, and call this series $G(w)$. Then $G(H(z)) = F(T(H(z))) = F(z)$ by associativity. By the chain rule (Theorem P3.2.25, part 4),
$$F'(z) = G'(H(z))\,H'(z) = \sum_{k \ge 1}k\,c_k\,H(z)^{k-1}H'(z).$$
Multiply by $H^{-n}$ and take the residue of both sides:
$$\operatorname{res}\bigl(F'(z)H(z)^{-n}\bigr) = \sum_{k \ge 1}k\,c_k\,\operatorname{res}\bigl(H^{k-1-n}H'\bigr).$$
The term $H^{k-1-n}H'$ has order exactly $k - 1 - n$, and the orders tend to infinity with $k$, so the coefficient of $z^{-1}$ in the sum is the sum of the coefficients of $z^{-1}$ in the terms, and only finitely many of them are not $0$. For $k \ge n + 1$ the term is a series with no negative power, so its residue is $0$. For $k \le n$ the residue lemma applies: it is $1$ for $k - 1 - n = -1$, that is $k = n$, and $0$ for $1 \le k < n$. So the right side is $n\,c_n$. On the left, $H^{-n} = z^{-n}\varphi^n$, so $\operatorname{res}(F'H^{-n}) = [z^{-1}]\,z^{-n}F'\varphi^n = [z^{n-1}]F'\varphi^n$. Hence $nc_n = [z^{n-1}]F'\varphi^n$, which is part 2.

Part 3. Take $F(z) = z^k$ in part 2. Then $F' = kz^{k-1}$ and $[z^{n-1}]\,kz^{k-1}\varphi^n = k\,[z^{n-k}]\varphi^n$.

Part 4. Write $D = [z^{n-1}]F'\varphi^n$ for the quantity of part 2, so that $[z^n]F(T) = D/n$ for $n \ge 1$. By the product rule $(F\varphi^n)' = F'\varphi^n + nF\varphi^{n-1}\varphi'$, so
$$D = [z^{n-1}](F\varphi^n)' - n\,[z^{n-1}]F\varphi^{n-1}\varphi' = n\,[z^n]F\varphi^n - n\,[z^n]\,zF\varphi^{n-1}\varphi',$$
because $[z^{n-1}]G' = n[z^n]G$ and $[z^{n-1}]A = [z^n]zA$. Dividing by $n$ gives $[z^n]F\varphi^{n-1}(\varphi - z\varphi')$. For $n = 0$ both sides equal $F(0)$, as noted after the statement. $\square$

The corollary is part 3 for the series $\varphi = z/H$. Since $H(K) = z$ and $H = zU$ with $U(0) \ne 0$, $K\,U(K) = z$, so $K = z/U(K) = z\varphi(K)$ with $\varphi = 1/U = z/H$. By the uniqueness in part 1, $K$ is the series $T$ of the theorem for this $\varphi$, and part 3 gives the formula. $\square$

### Examples

The hypothesis $\varphi(0) \ne 0$ cannot be dropped. If $\varphi(0) = 0$, the equation $T = z\varphi(T)$ has only the solution $T = 0$. To see this, suppose $T \ne 0$ has order $m \ge 1$. Then $\varphi(T) = \sum_{j \ge 1}\varphi_jT^j$ has order at least $m$, and $z\varphi(T)$ has order at least $m + 1$, which cannot equal the order of $T$. The inverse of $H = z^2 + z^3$ fails for the same reason as in the theorem: there is no $K$ with $H(K) = z$.

The next example uses the corollary on a series whose inverse is not found by solving an equation. The sine series $H = z - \frac{z^3}6 + \frac{z^5}{120} - \cdots$ has $z/H = 1 + \frac{z^2}6 + \frac{7z^4}{360} + \cdots$, and its inverse $K$ is the series of the arcsine. For $n = 3$,
$$[z^3]K = \frac13[z^2]\Bigl(1 + \frac{z^2}6 + \cdots\Bigr)^3 = \frac13\cdot\frac36 = \frac16,$$
and for $n = 5$, using $(1 + a z^2 + bz^4)^5 = 1 + 5az^2 + (5b + 10a^2)z^4 + \cdots$ with $a = \frac16$ and $b = \frac7{360}$,
$$[z^5]K = \frac15\Bigl(5\cdot\frac{7}{360} + 10\cdot\frac1{36}\Bigr) = \frac15\cdot\frac{135}{360} = \frac3{40}.$$
These are the familiar coefficients of $\arcsin z = z + \frac{z^3}6 + \frac{3z^5}{40} + \cdots$, and the even coefficients vanish because $z/H$ is even in $z$. The next one, from the same computation, is $\frac5{112}$ at $z^7$.

Part 4 gives a surprising consequence for the series $F = 1$. Then $F(T) = 1$ has $[z^n]F(T) = 0$ for $n \ge 1$, so $[z^n]\,\varphi^{n-1}(\varphi - z\varphi') = 0$ for every $\varphi$ with $\varphi(0) \ne 0$. Directly: $\varphi^{n-1}(\varphi - z\varphi') = \varphi^n - \frac zn(\varphi^n)'$, and the coefficient of $z^n$ in $\frac zn(\varphi^n)'$ is $\frac1n\cdot n\,[z^n]\varphi^n$, which cancels the first term. The two ways of seeing it show how the second form arises from the first.

### Exercises

Exercises 1, 2 and 5 are direct uses of the corollary and of the existence theorem. Exercise 4 tests the proof of Lagrange's theorem: it keeps $H^{-n}$ as a Laurent series and shows a symmetry between a series and its inverse. Exercise 3 compares the theorem with the quadratic equation of Section 3.3. Exercises 7 to 9 lead further, to forms of the theorem in which a weight replaces the derivative of $F$.

1. [10] Use the corollary to find the first five coefficients of the inverse of $H = z + 2z^2$, and check them by computing $H(K)$ up to $z^4$.
2. [M15] Let $H$ have $h_0 = 0$ and $h_1 \ne 0$, and let $K$ be its inverse. Show that $F \mapsto F(H)$ is a bijection from the series with constant term $0$ to themselves, with inverse $G \mapsto G(K)$, and deduce that $F(H) = 0$ only for $F = 0$.
3. [M20] Take $\varphi = 1/(1-z)$. Show that $T = z/(1-T)$, that $T = zC(z)$ for the Catalan series $C$, and that part 3 with $k = 1$ gives $[z^n]T = C_{n-1}$.
4. [M22] Let $K$ be the inverse of $H$, with $h_0 = 0$ and $h_1 \ne 0$. Show that $n\,[z^n]K(z)^k = k\,[z^{-k}]\,H(z)^{-n}$ for $n, k \ge 1$, where $[z^{-k}]$ is a coefficient of a Laurent series.
5. [M22] Find the inverse of $H = z - z^3$ by the corollary, and check that $K = z + z^3 + 3z^5 + 12z^7 + \cdots$ satisfies $H(K) = z$ up to $z^7$.
6. [M25] For $H = z + h_2z^2 + h_3z^3 + h_4z^4 + \cdots$, show with the corollary that the inverse is $K = z - h_2z^2 + (2h_2^2 - h_3)z^3 + (-5h_2^3 + 5h_2h_3 - h_4)z^4 + \cdots$.
7. [M25] Let $T = z\varphi(T)$. Prove that $[z^n]\dfrac1{1 - z\varphi'(T)} = [z^n]\,\varphi(z)^n$ for $n \ge 0$. (Differentiate $T = z\varphi(T)$ to find $T'$, and apply part 2 to $F = \ln(\varphi/\varphi(0))$.)
8. [M25] Find $[z^n]\ln(T/z)$ for $T = z\varphi(T)$ with $\varphi(0) = 1$, and use it with $\varphi = e^z$ to show that $\ln\bigl(T/z\bigr) = T$ and find its coefficients.
9. [M30] Let $T = z\varphi(T)$, and let $\psi$ be any series. Show that $[z^n]\,\psi(T)\,\dfrac{1}{1 - z\varphi'(T)}$ equals $[z^n]\,\psi(z)\varphi(z)^n$ for $n \ge 0$. This is the form of the theorem in which the weight $1/(1 - z\varphi')$ replaces the derivative of $F$.

### Lean

The Lean project has no statement of the theorem of Lagrange and none of formal residues. Mathlib has the part that the theorem rests on: the substitution of series, the compositional inverse `PowerSeries.substInv` with both identities $P(Q) = X$ and $Q(P) = X$ and its uniqueness, and the chain rule for the derivative of a substitution. So the existence theorem of this section is available in Lean, and the coefficient formula is not. Mathlib has Laurent series as a type but no residue, which is the one ingredient missing for a formal proof along the lines above.

### Notes and history

Lagrange published the inversion formula in 1770, as a way to solve literal equations by series, and the form with an arbitrary series $F(T)$ in place of $T$ is due to Bürmann. The proof here is the formal version of the proof by Cauchy's integral: the integral $\frac1{2\pi i}\oint$ around the origin becomes the coefficient of $z^{-1}$, and the substitution of variables in the integral becomes the substitution $w = H(z)$ above. P5 gives the analytic version in its chapter on Cauchy's formula and residues.

There are other proofs. One is by induction on $n$ with the differential equation $T' = \varphi(T)/(1 - z\varphi'(T))$, which is the starting point of Exercise 7. TAOCP Section 2.3.4.4 uses Lagrange's formula to count trees, which is the use that Section 9.2 makes of it. The restriction to characteristic $0$ is real: the formula divides by $n$, and over a field of characteristic $p$ it says nothing about the coefficients with $p \mid n$.
