---
title: More calculations, and the choice of the method
follows: "5.1.4"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.5, GKP94:9.6, GrKn90:3, dBr81:6]
requires: [P2, P3, P5.1, P5.2, P5.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## More calculations, and the choice of the method

### Statement

The sums of Sections 6.1 and 6.2 have their weight near the start of the range. Here are three calculations of another kind. The number of involutions is a sum whose largest term moves to the right as $n$ grows, so its asymptotic form needs a peak that follows $n$. The average cost of quicksort is the solution of a recurrence, and the answer is a harmonic number. The cost of merge sort is also known exactly, but its asymptotic form has a term that never settles. The last part of the section says which method was used where, and why.

**Definition P5.6.55 (involution).** An *involution* of $\{1, \dots, n\}$ is a permutation $\pi$ with $\pi(\pi(i)) = i$ for all $i$, that is, a permutation whose cycles all have length $1$ or $2$. Let $I(n)$ be their number.

**Example P5.6.56.** For $n = 3$ the involutions are the identity and the three transpositions $(1\,2)$, $(1\,3)$, $(2\,3)$, so $I(3) = 4$.

**Example P5.6.57.** For $n = 4$ there are the identity, six transpositions and three products of two disjoint transpositions, so $I(4) = 10$. The first values are $I(0), \dots, I(10) = 1, 1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496$.

**Theorem P5.6.58 (counting involutions).** For $n \ge 0$:

1. $I(n) = \displaystyle\sum_{k=0}^{\lfloor n/2\rfloor}\frac{n!}{2^k\,k!\,(n-2k)!}$, and $I(n) = I(n-1) + (n-1)I(n-2)$ for $n \ge 2$.
2. $I(n) = E\,(1 + Z)^n = \dfrac1{\sqrt{2\pi}}\displaystyle\int_{-\infty}^{\infty}(1+t)^n e^{-t^2/2}\,dt$, where $Z$ is a standard normal variable.

Lean: the statement that the number of involutions of $n$ letters is the number of standard Young tableaux with $n$ cells is `TAOCP.S5_1_4.InvolutionCount`, which the project states as a proposition (`def ... : Prop`) without a proof. The formula of this theorem has no Lean statement.

**Example P5.6.59.** For $n = 7$ the sum has the terms $1, 21, 105, 105$ for $k = 0, 1, 2, 3$, so $I(7) = 232$. The recurrence gives the same: $I(7) = I(6) + 6\,I(5) = 76 + 6\cdot 26 = 232$.

**Example P5.6.60.** For $n = 5$ and $E(1+Z)^5$: the odd powers of $Z$ have mean $0$, and $E\,Z^2 = 1$, $E\,Z^4 = 3$, so $E(1+Z)^5 = 1 + 10 \cdot 1 + 5 \cdot 3 = 26 = I(5)$.

The integral has an integrand $(1 + t)^n e^{-t^2/2}$ whose peak is not at the origin. The peak is where the logarithm $n\ln(1+t) - t^2/2$ has derivative $0$, that is where $n/(1+t) = t$, or $t(t+1) = n$. Let $a = a(n)$ be the positive solution of $a(a+1) = n$, so that
$$a = \frac{\sqrt{4n+1} - 1}2 = \sqrt n - \frac12 + \frac1{8\sqrt n} + O(n^{-3/2}),\qquad b = 1 + a.$$

**Theorem P5.6.61 (the asymptotic number of involutions).** With $a$, $b$ as above and $\kappa = \dfrac{2a+1}{a+1}$,
$$I(n) = \frac{b^n e^{-a^2/2}}{\sqrt\kappa}\,\bigl(1 + O(1/n)\bigr) = \frac{n^{n/2}e^{-n/2+\sqrt n-1/4}}{\sqrt2}\Bigl(1 + \frac{7}{24\sqrt n} + O\Bigl(\frac1n\Bigr)\Bigr).$$

Lean: no statement in the project (not yet stated).

**Example P5.6.62.** For $n = 100$: $a = 9.5124922$, and the second form without the correction gives $I(100)/(\text{leading factor}) = 1.02811908$, while $1 + \frac{7}{24 \cdot 10} = 1.02916667$. The difference times $n$ is $-0.10476$.

**Example P5.6.63.** The same ratio for $n = 10, 20, 1000, 10^4$ is $1.083283169$, $1.060062644$, $1.009119454$, $1.002906318$. Against $1 + \frac7{24\sqrt n}$ the difference times $n$ is $-0.0895, -0.1031, -0.10386, -0.10349$, which is bounded as the $O(1/n)$ requires. These ratios are computed from the exact integers; $I(20) = 23758664096$.

**Example P5.6.64.** The first form of the theorem is closer: $I(n)\sqrt{\kappa}/(b^ne^{-a^2/2})$ is $0.99433$, $0.99920$, $0.999918$ for $n = 10, 100, 1000$, and the deficit times $n$ is $-0.0567$, $-0.0799$, $-0.0823$. It tends to $-\frac1{12}$ (Exercise 6.3-5).

For the other two calculations here, the recurrences are the following.

**Definition P5.6.65 (the quicksort recurrence).** Let $A(n)$ be the solution of $A(0) = 0$ and
$$A(n) = n - 1 + \frac2n\sum_{k=0}^{n-1}A(k)\qquad(n \ge 1).$$
It is the average number of comparisons when quicksort sorts $n$ distinct keys in random order: the partitioning step takes $n - 1$ comparisons and splits the keys into groups of sizes $k$ and $n - 1 - k$, each of the $n$ values of $k$ being equally likely.

**Example P5.6.66.** $A(1) = 0$, $A(2) = 1 + \frac22\cdot 0 = 1$ and $A(3) = 2 + \frac23(0 + 0 + 1) = \frac83$.

**Example P5.6.67.** $A(4) = 3 + \frac24\bigl(1 + \frac83\bigr) = \frac{29}6$ and $A(5) = 4 + \frac25\bigl(1 + \frac83 + \frac{29}6\bigr) = \frac{37}5$.

**Definition P5.6.68 (the merge sort recurrence).** Let $M(n)$ be the number of comparisons that merge sort makes in the worst case on $n$ keys: $M(1) = 0$ and
$$M(n) = M(\lceil n/2\rceil) + M(\lfloor n/2\rfloor) + n - 1\qquad(n \ge 2).$$

**Example P5.6.69.** $M(2) = 1$, $M(3) = M(2) + M(1) + 2 = 3$ and $M(4) = M(2) + M(2) + 3 = 5$.

**Example P5.6.70.** $M(5) = M(3) + M(2) + 4 = 8$ and $M(8) = 2M(4) + 7 = 17$.

**Theorem P5.6.71 (quicksort).** For $n \ge 0$, $A(n) = 2(n+1)H_n - 4n$, and for $n \ge 1$
$$A(n) = 2n\ln n + (2\gamma - 4)n + 2\ln n + 2\gamma + 1 + \frac5{6n} - \frac1{6n^2} + O(n^{-3}).$$

Lean: no statement in the project (not yet stated).

**Example P5.6.72.** For $n = 10$: $A(10) = 24.437301587$. The five terms of the expansion are $46.0517019$, $-28.4556867$, $4.6051702$, $2.1544313$ and $0.0833333$, which add to $24.4389500$. The error is $-0.0016484$, which is $-0.165/n^2$. The term $-\frac1{6n^2}$ of the theorem is not among the five terms, and it accounts for this error.

**Theorem P5.6.73 (merge sort).** For $n \ge 1$, $M(n) = n\lceil \lg n\rceil - 2^{\lceil\lg n\rceil} + 1$. Write $n = 2^m x$ with $m = \lceil\lg n\rceil$ and $\frac12 < x \le 1$. Then
$$M(n) = n\lg n - n\,\varphi(x) + 1,\qquad \varphi(x) = \lg x + \frac1x\,,$$
where $\varphi(1) = \varphi(\frac12) = 1$ and $\varphi$ has its minimum $\varphi(\ln 2) = 0.9139287$ on $(\frac12, 1]$. In particular $n\lg n - n + 1 \le M(n) \le n\lg n - 0.9139\,n + 1$, and $M(n)/n - \lg n$ has no limit: it tends to $-1$ along the powers of $2$ and to $-0.9139$ along the sequence $n = \lceil 2^m \ln 2\rceil$.

Lean: the worst-case bound `TAOCP.S5_2_4.mcost_le_clog` says that top-down merge sort makes at most $n\lceil\lg n\rceil - 2^{\lceil \lg n\rceil} + 1$ comparisons, which is the value of $M(n)$ here as an upper bound. The project does not prove that the bound is attained, and the function $\varphi$ has no Lean statement.

**Example P5.6.74.** For $n = 1024$: $M = 9217$ and $M/n - \lg n = -0.99902$. For $n = 1448$ ($x = 0.707$, near $\ln 2$): $M = 13881$ and $M/n - \lg n = -0.91352$. For $n = 2048$: $M = 20481$ and the difference is $-0.99951$. The sequence swings between about $-1$ and $-0.91$, whatever the size of $n$.

**Example P5.6.75.** For $n = 5$: $m = 3$ and $M(5) = 5\cdot 3 - 8 + 1 = 8$ as the recurrence gave. And $n = 5 = 8x$ with $x = 0.625$ gives $\varphi = \lg 0.625 + 1.6 = -0.678072 + 1.6 = 0.921928$, and $5\lg 5 - 5\varphi + 1 = 11.60964 - 4.60964 + 1 = 8.0000$.

### Proof

*Proof of Theorem P5.6.58.* Item 1. An involution with $k$ transpositions is fixed by choosing which $2k$ of the $n$ letters lie in them and then a pairing of those letters. The number of pairings of $2k$ letters is $(2k)!/(2^kk!)$. So the number is $\binom n{2k}\frac{(2k)!}{2^kk!} = \frac{n!}{2^kk!(n-2k)!}$, and summing over $k$ gives the formula. For the recurrence, in an involution of $\{1, \dots, n\}$ the letter $n$ is either fixed (then the other $n - 1$ letters form an involution) or it is swapped with one of the $n-1$ others (then the remaining $n - 2$ letters form an involution).

Item 2. A standard normal variable has $E\,Z^{2k} = (2k-1)!! = \frac{(2k)!}{2^kk!}$ and $E\,Z^{2k+1} = 0$. Expanding $(1+Z)^n$ by the binomial theorem, $E(1+Z)^n = \sum_k\binom n{2k}\frac{(2k)!}{2^kk!}$, which is the formula of item 1. $\square$

*Proof of Theorem P5.6.61.* The proof follows the peak: expand the logarithm around $t = a$, not around $0$.

*Step 1: the exact form after the shift.* In $I(n) = (2\pi)^{-1/2}\int(1+t)^ne^{-t^2/2}\,dt$ put $t = a + y$. The part $t > -1$ is $y > -b$. Since $n = ab$,
$$n\ln(1 + a + y) - \frac{(a+y)^2}2 = n\ln b - \frac{a^2}2 + n\ln(1+z) - ay - \frac{y^2}2,\qquad z = \frac yb,$$
and $ay = nz$, because $n z = ab\,y/b = ay$. So with
$$F(y) = n\bigl(\ln(1+z) - z\bigr) - \frac{y^2}2$$
we have
$$I(n) = \frac{b^ne^{-a^2/2}}{\sqrt{2\pi}}\bigl(J + J_-\bigr),\quad J = \int_{-b}^\infty e^{F(y)}\,dy,\quad J_- = \frac{1}{b^ne^{-a^2/2}}\int_{-\infty}^{-1}(1+t)^ne^{-t^2/2}\,dt.$$
The linear term of $F$ is absent by the choice of $a$, which is the whole point of the shift.

*Step 2: the quadratic part.* For $|z| < 1$, $\ln(1+z) - z = -\frac{z^2}2 + \frac{z^3}3 - \cdots$. So $F(y) = -\frac\kappa2y^2 + R(y)$, with $\kappa = 1 + \frac n{b^2} = 1 + \frac ab = \frac{2a+1}{a+1}$, and $R(y) = n\bigl(\ln(1+z) - z + \frac{z^2}2\bigr)$. Note that $1 \le \kappa < 2$. For $|z| \le \frac14$: $|\ln(1+z) - z + \frac{z^2}2| \le \frac{|z|^3}{3(1 - |z|)} \le \frac49|z|^3 \le \frac{z^2}9$. So $|R(y)| \le \frac{n z^2}9 \le \frac29\cdot\frac{\kappa y^2}2$, since $\kappa y^2/2 \ge nz^2/2$. Hence for $|y| \le b/4$,
$$e^{F(y)} \le e^{-\frac79\kappa y^2/2}.\tag{1}$$

*Step 3: the two tails.* $F$ is concave: $F''(y) = -\frac n{b^2(1+z)^2} - 1 < 0$. For $y_1 = b/4$, $F'(y_1) = -\frac{nz_1}{b(1+z_1)} - y_1 \le -y_1$ and $F'(-y_1) = \frac{n}{b}\cdot\frac{1/4}{3/4} + y_1 \ge y_1$. By concavity $F(y) \le F(y_1) + F'(y_1)(y - y_1) \le F(y_1) - y_1(y - y_1)$ for $y \ge y_1$, so $\int_{y_1}^\infty e^F \le e^{F(y_1)}/y_1$, and in the same way $\int_{-b}^{-y_1}e^F \le e^{F(-y_1)}/y_1$. By (1) both are at most $\frac4b\exp\bigl(-\frac{7}{18}\cdot\frac{b^2}{16}\bigr)$, since $\kappa \ge 1$. This is $O(e^{-cn})$ with a constant $c > 0$ (we have $b^2 \ge n$).

*Step 4: the part $t < -1$.* Put $t = -1 - s$ with $s > 0$. The integrand is $e^{g(s)}$, $g(s) = n\ln s - \frac{(1+s)^2}2$, and $g''(s) = -\frac n{s^2} - 1 \le -1$. The maximum of $g$ is at $s = a$, because $g'(s) = \frac ns - (1 + s) = 0$ means $s(s+1) = n$. Then $g(a) - \bigl(n\ln b - \frac{a^2}2\bigr) = n\ln\frac ab - \frac{1+2a}2 \le -a - \frac{1+2a}2 = -2a - \frac12$, using $\ln\frac ab = \ln(1 - \frac1b) \le -\frac1b$ and $n/b = a$. By concavity with $g'' \le -1$, $\int_0^\infty e^{g} \le \sqrt{2\pi}\,e^{g(a)}$. So $|J_-| \le \sqrt{2\pi}\,e^{-2a-1/2} = O(e^{-2\sqrt n})$, which is $O(1/n)$.

*Step 5: the middle.* For $|y| \le b/4$ write $R(y) = \lambda y^3 + R_4(y)$ with $\lambda = \frac n{3b^3} = \frac a{3b^2}$ and $R_4 = n\bigl(\ln(1+z) - z + \frac{z^2}2 - \frac{z^3}3\bigr)$. We have $0 < \lambda \le \frac1{3b}$ and, for $|z| \le \frac14$, $|R_4| \le \frac{nz^4}{4(1 - |z|)} \le \frac{nz^4}3 \le \frac{y^4}{3b^2}$ because $n/b^2 < 1$. Then $e^R = 1 + \lambda y^3 + R_4 + \rho$ with $|\rho| \le \frac12R^2e^{|R|}$, and $R^2 \le 2\lambda^2y^6 + 2R_4^2 \le \frac{2y^6}{9b^2} + \frac{2y^8}{9b^4}$. Multiply by $e^{-\kappa y^2/2}$ and integrate over $|y| \le b/4$. By (1), $e^{|R|}e^{-\kappa y^2/2} \le e^{-\frac79\kappa y^2/2} \le e^{-\frac7{18}y^2}$, so the integrals of $|R_4|\,e^{-\kappa y^2/2}$ and of $|\rho|\,e^{-\kappa y^2/2}$ are bounded by the finite Gaussian integrals $\int y^k e^{-7y^2/18}\,dy$ times $\frac1{b^2}$ (for $|y|^4$, $|y|^6$) and $\frac1{b^2}$, $\frac1{b^4}$ (for $|y|^6, |y|^8$). They are $O(1/b^2) = O(1/n)$. The term $\lambda\int_{-b/4}^{b/4}y^3e^{-\kappa y^2/2}\,dy$ is $0$, because the integrand is odd. Therefore
$$\int_{-b/4}^{b/4}e^{F(y)}\,dy = \int_{-b/4}^{b/4}e^{-\kappa y^2/2}\,dy + O\Bigl(\frac1n\Bigr) = \sqrt{\frac{2\pi}\kappa} + O\Bigl(\frac1n\Bigr),$$
the tail of the normal integral being $O(e^{-cn})$ as before.

*Step 6: assembling.* From steps 3 to 5, $J = \sqrt{2\pi/\kappa}\,(1 + O(1/n))$ and $|J_-| = O(1/n)$ times a constant, so $I(n) = \frac{b^ne^{-a^2/2}}{\sqrt\kappa}\bigl(1 + O(1/n)\bigr)$. This is the first form.

*Step 7: the second form.* Write $s = n^{-1/2}$. From $a = \frac1s - \frac12 + \frac s8 + O(s^3)$ we get $b = \frac1s + \frac12 + \frac s8 + O(s^3)$, so $bs = 1 + \frac s2 + \frac{s^2}8 + O(s^4)$ and
$$\ln b = \tfrac12\ln n + \ln(1 + u),\quad u = \frac s2 + \frac{s^2}8 + O(s^4),\qquad \ln(1+u) = \frac s2 - \frac{s^3}{48} + O(s^4).$$
(The $s^2$ terms cancel: $\frac18 - \frac12\cdot\frac14 = 0$; the $s^3$ terms are $-\frac12\cdot\frac18 + \frac13\cdot\frac18 = -\frac1{48}$.) Then $n\ln b = \frac n2\ln n + \frac{\sqrt n}2 - \frac s{48} + O(s^2)$. Also $a^2 = n - a$, so $\frac{a^2}2 = \frac n2 - \frac a2 = \frac n2 - \frac{\sqrt n}2 + \frac14 - \frac s{16} + O(s^3)$. Finally $\kappa = 2 - \frac1b = 2\bigl(1 - \frac1{2b}\bigr)$, so $\ln\kappa = \ln 2 - \frac s2 + O(s^2)$. Altogether
$$n\ln b - \frac{a^2}2 - \frac12\ln\kappa = \frac n2\ln n - \frac n2 + \sqrt n - \frac14 - \frac12\ln 2 + \Bigl(\frac1{16} - \frac1{48} + \frac14\Bigr)s + O(s^2),$$
and $\frac1{16} - \frac1{48} + \frac14 = \frac{7}{24}$. Exponentiating, $e^{7s/24 + O(s^2)} = 1 + \frac{7}{24\sqrt n} + O(1/n)$. $\square$

*Proof of Theorem P5.6.71.* Multiply the recurrence by $n$ and subtract the same equation for $n - 1$: $nA(n) - (n-1)A(n-1) = n(n-1) - (n-1)(n-2) + 2A(n-1)$, that is $nA(n) = (n+1)A(n-1) + 2(n-1)$ for $n \ge 2$. Divide by $n(n+1)$: $\frac{A(n)}{n+1} = \frac{A(n-1)}n + \frac{2(n-1)}{n(n+1)}$, and $\frac{2(n-1)}{n(n+1)} = \frac4{n+1} - \frac2n$. Add these equations for $2, \dots, n$, and use $A(1) = 0$: $\frac{A(n)}{n+1} = \frac{A(1)}2 + \sum_{k=2}^n\bigl(\frac4{k+1} - \frac2k\bigr) = 4\bigl(H_{n+1} - \frac32\bigr) - 2(H_n - 1) = 2H_n + \frac4{n+1} - 4$. So $A(n) = 2(n+1)H_n + 4 - 4(n+1) = 2(n+1)H_n - 4n$. For the expansion use Theorem P5.3.38 with $m = 2$, $H_n = \ln n + \gamma + \frac1{2n} - \frac1{12n^2} + \frac1{120n^4} + O(n^{-6})$, and multiply by $2(n+1)$:
$$2(n+1)H_n = 2n\ln n + 2\gamma n + 1 - \frac1{6n} + \frac{1}{60n^3} + 2\ln n + 2\gamma + \frac1n - \frac1{6n^2} + O(n^{-3}).$$
Subtracting $4n$ and adding up the terms in $1/n$ gives $-\frac16 + 1 = \frac56$. $\square$

*Proof of Theorem P5.6.73.* Let $f(n) = n\lceil\lg n\rceil - 2^{\lceil\lg n\rceil} + 1$. Then $f(1) = 0$. The formula is valid with $m = \lceil \lg n\rceil$ replaced by $m + 1$ when $n = 2^m$: indeed $2^m(m+1) - 2^{m+1} + 1 = 2^mm - 2^m + 1$. Take $n \ge 2$ with $2^{m-1} < n \le 2^m$, so that $m = \lceil\lg n\rceil \ge 1$, and assume the formula for smaller arguments. Then $\lceil n/2\rceil \in (2^{m-2}, 2^{m-1}]$ has $\lceil\lg\rceil = m - 1$ and $\lfloor n/2\rfloor \in [2^{m-2}, 2^{m-1})$ is given by the formula with the exponent $m - 1$ (also when it is the power $2^{m-2}$, by the remark above). So
$$M(n) = (\lceil n/2\rceil + \lfloor n/2\rfloor)(m-1) - 2\cdot2^{m-1} + 2 + n - 1 = n(m-1) - 2^m + 1 + n = nm - 2^m + 1.$$
For the form with $\varphi$: $n = 2^mx$ gives $m = \lg n - \lg x$ and $2^m = n/x$, so $M(n) = nm - 2^m + 1 = n(\lg n - \lg x) - \frac nx + 1 = n\lg n - n\bigl(\lg x + \frac1x\bigr) + 1$, which is the form with $\varphi(x) = \lg x + \frac1x$. For the range of $\varphi$: $\varphi'(x) = \frac1{x\ln 2} - \frac1{x^2}$ is negative for $x < \ln 2$ and positive for $x > \ln 2$, so the minimum on $(\frac12, 1]$ is at $x = \ln 2 = 0.6931$, with $\varphi(\ln 2) = \frac1{\ln 2} + \frac{\ln\ln 2}{\ln 2} = 0.9139287$. At the end points, $\varphi(1) = 1$ and $\varphi\to 2 - 1 = 1$ as $x \to \frac12$. So $0.9139 \le \varphi \le 1$, which gives the two bounds. The powers $n = 2^m$ have $x = 1$ and $M(n)/n - \lg n = -1 + \frac1n \to -1$; the integers $n_m = \lceil 2^m\ln 2\rceil$ have $x \to \ln 2$ and so $M(n_m)/n_m - \lg n_m = -\varphi(x_m) + \frac1{n_m} \to -0.9139$. $\square$

### Examples

Theorem P5.6.71 deserves a second look at the numbers, and the choice of the method a short summary.

**Example P5.6.76 (quicksort at $n = 10$ and $n = 100$).** At $n = 10$: $A(10) = 24.4373016$. The terms of the expansion are $2n\ln n = 46.0517019$, $(2\gamma - 4)n = -28.4556867$, $2\ln n = 4.6051702$, $2\gamma + 1 = 2.1544313$ and $\frac5{6n} = 0.0833333$. Their sum is $24.4389500$ and the error is $-0.0016484$. At $n = 100$: $A(100) = 647.8502586$, the five terms are $921.0340372$, $-284.556867$, $9.2103404$, $2.1544313$ and $0.0083333$, and the error is $-1.66498\cdot 10^{-5} = -0.1665/n^2$, in agreement with the neglected term $-\frac1{6n^2}$.

**Example P5.6.77 (the method that was used).** The calculations of this chapter used three methods, and each was forced by the shape of the sum.

| Calculation | Shape | Method |
|---|---|---|
| $H_n$, $\ln n!$, $A(n)$ | smooth terms, no peak | Euler-Maclaurin, Theorem P5.3.38 and P5.3.44 |
| $Q(n)$, $R(n)$ | terms $e^{-k^2/2n}$, peak at one end | substitution that makes the Gaussian exact, Gaussian moments |
| $I(n)$ | peak at $t \approx \sqrt n$, moving | shift by the peak $a(n)$, then Gaussian moments |
| $P(W > m)$ | alternating inclusion-exclusion sum | Bonferroni bounds, two terms |
| $M(n)$ | exact formula, periodic term | analyse the function $\varphi$ |

The other row that deserves an example is a wrong choice. To expand $Q(n) = \sum_k n!/((n-k)!n^k)$ by Euler-Maclaurin one needs a smooth function $f$ with $f(k) = $ the term. The gamma function gives one, but the derivatives $f^{(2p)}$ grow with $n$ and the remainder of Theorem P5.3.30 is no longer small. The remainder is small only after the sum is written in the form $e^{-k^2/(2n)}\cdot\text{(smooth)}$, which is what the integral of Section 6.1 does.

### Exercises

Exercises 1 to 5 are about involutions, 6 and 8 about quicksort, and 7 and 9 about merge sort.

1. [M15] Compute $I(8)$ by the sum and by the recurrence of Theorem P5.6.58.
2. [M20] Show that $\sum_{n \ge 0}I(n)x^n/n! = e^{x + x^2/2}$, and derive the recurrence of the theorem from it.
3. [M20] Show that $a = (\sqrt{4n+1} - 1)/2$ maximises $(1 + t)^ne^{-t^2/2}$ on $t > -1$, and find $a$ and the value of the integrand there for $n = 100$.
4. [M25] Verify the coefficient $\frac7{24}$ of the theorem by expanding $\Phi(n) = n\ln b - \frac{a^2}2 - \frac12\ln\kappa - \bigl(\frac n2\ln n - \frac n2 + \sqrt n - \frac14 - \frac12\ln2\bigr)$ one term further, to $\frac7{24\sqrt n} - \frac1{16n} + O(n^{-3/2})$, and test it at $n = 100$, where $\Phi = 0.0285305$.
5. [HM27] Carry Step 5 of the proof one term further. With $y$ normal of variance $1/\kappa \approx \frac12$, find the coefficient of $1/n$ in $E\,e^{R}$ and show that it is $-\frac1{12}$. Conclude that $I(n) = \frac{n^{n/2}e^{-n/2+\sqrt n-1/4}}{\sqrt2}\bigl(1 + \frac7{24\sqrt n} - \frac{119}{1152\,n} + O(n^{-3/2})\bigr)$, and test it at $n = 10^4$.
6. [M20] Check $A(n) = 2(n+1)H_n - 4n$ for $n = 5$ and find $A(6)$.
7. [M22] Prove that $M(n) \ge n\lg n - n + 1$ for all $n \ge 1$ and find the integers $n \le 20$ for which equality holds.
8. [M24] Let $B(n) = n + 1 + \frac2n\sum_{k<n}B(k)$, $B(0) = 0$ (the same recurrence with $n + 1$ in place of $n - 1$). Show $B(n) = A(n) + 2n = 2(n+1)H_n - 2n$ and find the expansion of $B(n)$ to the term in $1/n$.
9. [M26] Find $\sup_n\bigl(M(n)/n - \lg n\bigr)$ and $\inf_n(M(n)/n - \lg n)$ over $n \ge 2$, and the numbers $n$ at which they are attained, or at which they are approached.

### Lean

The project states, but does not prove, that the number of involutions of $n$ letters equals the number of standard Young tableaux with $n$ cells: `TAOCP.S5_1_4.InvolutionCount`. For merge sort it proves the upper bound `TAOCP.S5_2_4.mcost_le_clog` for the number of comparisons of the top-down sort. Nothing else of this section is stated in Lean.

### Notes and history

The count of involutions and the integral for it by a Gaussian variable are classical; the asymptotic form $I(n) \sim (n/e)^{n/2}e^{\sqrt n - 1/4}/\sqrt2$ is in TAOCP 5.1.4 as an exercise with a proof that moves the saddle point. The quicksort recurrence and its harmonic solution are due to Hoare; Section 5.2.2 of TAOCP gives them with the refinement for the median of three. The periodic term of merge sort is a typical example of the fluctuation that Chapter 11 will describe with the Mellin transform, which is the tool for "divide and conquer" recurrences in general.
