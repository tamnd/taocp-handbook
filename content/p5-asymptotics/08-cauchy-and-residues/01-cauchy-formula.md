---
title: Cauchy's integral formula
follows: "1.2.9"
sources: [Knu97, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.1, GrKn90:2.6, dBr81:5]
requires: [P2, P3, P5.4, P5.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Cauchy's integral formula

### Statement

A real function that is once differentiable can be wild: it need not be twice differentiable, and the values on an interval say nothing about the values outside. A function of a complex variable that is differentiable in the complex sense is tame in every one of these respects. It has derivatives of all orders, it is the sum of its Taylor series in the largest disc that its domain allows, and its value at any point inside a circle is an average of its values on the circle. Everything in this chapter rests on one integral formula that expresses this, and the same formula turns the coefficient $[z^n]f(z)$ of a generating function into a contour integral that can be estimated.

Chapter 7 supplies the tools. A function with a complex derivative at every point of an open set is holomorphic there (Definition P5.7.37), and one that is locally the sum of a power series is analytic (Definition P5.7.56); every analytic function is holomorphic by Theorem P5.7.53, and Theorem P5.8.8 below proves the converse. From that theorem on the two words mean the same thing, and this chapter writes analytic throughout, with the understanding that before Theorem P5.8.8 only a complex derivative at every point is assumed. The circle $C(c,r)$ is the path $c+re^{it}$, $0\le t\le2\pi$, of Example P5.7.66, so that $\oint_{C(c,r)} g\,dz = \int_0^{2\pi} g(c + re^{i\theta})\,ire^{i\theta}\,d\theta$. The proofs use the rules of differentiation and the elementary functions (Theorems P5.7.33 and P5.7.59), the estimate $|\int_\gamma g\,dz|\le M\,L(\gamma)$ of Theorem P5.7.73, the facts on power series of Theorems P5.7.46 and P5.7.53, the integral of a derivative (Theorem P5.7.79), and Cauchy's theorem for a disc, Theorem P5.7.85. Two more facts about integrals come up often enough to be stated once: an integral along a path of a series of continuous functions that converges uniformly on the path is the sum of the integrals, because the integral of the tail is at most the length times the maximum of the tail; and a function that is continuous on a compact set is bounded there.

The proof of Cauchy's formula needs Cauchy's theorem for a function that is only known to be continuous at one point of the disc, which is a little more than Theorem P5.7.85 gives. Goursat's theorem extends to this case at the cost of one more estimate, and so the chapter starts there.

**Lemma P5.8.1 (one exceptional point).** Let $D$ be an open disc, let $p\in D$, and let $g$ be continuous on $D$ and analytic on $D\setminus\{p\}$. Then $g$ has a primitive on $D$, and $\oint_\gamma g\,dz=0$ for every closed path $\gamma$ in $D$.

Node: none · Lean: `Complex.circleIntegral_eq_zero_of_differentiable_on_off_countable`, from Mathlib

The first computation is the integral of $1/(z-w)$, which is the basic integral of the whole chapter.

**Lemma P5.8.2 (the integral of a power).** For an integer $k$, $\oint_{C(c,R)}(z-c)^k\,dz$ equals $2\pi i$ if $k=-1$ and $0$ otherwise. For $|w-c|<R$ one has $\oint_{C(c,R)}\dfrac{dz}{z-w} = 2\pi i$, and for $|w-c|>R$ one has $\oint_{C(c,R)}\dfrac{dz}{z-w} = 0$.

Node: none · Lean: `circleIntegral.integral_sub_inv_of_mem_ball` and `circleIntegral.integral_sub_zpow_of_ne`, from Mathlib

The lemma fixes the normalisation of everything that follows: the factor $2\pi i$ in Cauchy's formula comes from the case $k=-1$, and the dependence on the position of $w$ is what lets a contour integral select the singularities inside the circle.

**Example P5.8.3.** Take $c=0$, $R=1$. Then $\oint_{C(0,1)} dz/(z-\frac12) = 2\pi i$ because the point $\frac12$ lies inside, and $\oint_{C(0,1)} dz/(z-2) = 0$ because $2$ lies outside.

**Example P5.8.4.** A circle need not be centred at the point. For $C(1,2)$ and $w=0$ one has $|w-c| = 1 < 2$, so $\oint_{C(1,2)} dz/z = 2\pi i$. The integral depends only on whether $w$ is inside, not on the centre.

The next theorem is the formula itself. It says that the circle sees the whole disc.

**Theorem P5.8.5 (Cauchy's integral formula).** Let $f$ be analytic on an open set $U$ that contains the closed disc $|z-c|\le R$, and let $|w-c|<R$. Then
$$f(w) = \frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{z-w}\,dz.$$

Node: none · Lean: `DiffContOnCl.circleIntegral_sub_inv_smul`, `Complex.two_pi_I_inv_smul_circleIntegral_sub_inv_smul_of_differentiable_on_off_countable`, from Mathlib

The idea is to subtract the value at the centre of the singularity. The quotient $\bigl(f(z)-f(w)\bigr)/(z-w)$ has no singularity at $w$, because that is the definition of the derivative, so Cauchy's theorem says its integral over the circle vanishes, and what remains is $f(w)$ times the integral of $1/(z-w)$, which the lemma gives.

**Example P5.8.6.** For $f(z)=e^z$, $c=0$, $R=2$ and $w=1$, the formula says $\oint_{C(0,2)} e^z/(z-1)\,dz = 2\pi i\,e = 17.0795\,i$. The same integral with the circle $C(0,\frac12)$ is $0$, because then $1$ is outside the circle and $e^z/(z-1)$ is analytic on a disc that contains the circle, so Cauchy's theorem applies.

**Example P5.8.7.** Put $w=c$. Then $z = c+Re^{i\theta}$ and $dz = iRe^{i\theta}d\theta$, so the formula becomes the mean value property
$$f(c) = \frac1{2\pi}\int_0^{2\pi}f\bigl(c+Re^{i\theta}\bigr)\,d\theta.$$
For $f=e^z$ and $c=0$, $R=1$, the real part gives $\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta)\,d\theta = 2\pi$, an integral that has no elementary antiderivative.

The formula is a statement about $f$ at $w$ in terms of $f$ on the circle, so it can be differentiated in $w$ as often as one likes, which is the content of the next theorem. The proof expands the kernel $1/(z-w)$ in powers of $w-w_0$, and so it gives the power series and the derivatives at one stroke.

**Theorem P5.8.8 (Taylor expansion).** Let $f$ be analytic on an open set containing $|z-c|\le R$, let $|w_0-c|<R$ and put $s = R-|w_0-c|$. Then for $|w-w_0|<s$,
$$f(w) = \sum_{k\ge0} b_k(w-w_0)^k,\qquad b_k = \frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{(z-w_0)^{k+1}}\,dz.$$
Hence $f$ has derivatives of all orders, $f^{(k)}(w_0) = k!\,b_k$, each $f^{(k)}$ is analytic, and
$$f^{(k)}(w_0) = \frac{k!}{2\pi i}\oint_{C(c,R)}\frac{f(z)}{(z-w_0)^{k+1}}\,dz.$$
If $f$ is analytic on the open disc $|z-c|<\rho$, then its Taylor series at $c$ converges to $f$ on the whole disc.

Node: none · Lean: `DifferentiableOn.hasFPowerSeriesOnBall`, `hasSum_two_pi_I_cauchyPowerSeries_integral`, from Mathlib

The last sentence is the useful one. A real function such as $1/(1+x^2)$ has a Taylor series at $0$ that stops converging at $|x|=1$ although the function is smooth on the whole line, and the reason is invisible on the real line; in the plane the function has poles at $\pm i$, and the series converges exactly in the largest disc that avoids them.

**Example P5.8.9.** For $f(z) = e^z$, $c = 0$ and $R=1$, the coefficient of $z^3$ is $\frac1{2\pi i}\oint_{C(0,1)}e^z z^{-4}\,dz$, which equals $f'''(0)/3! = \frac16$. In terms of $\theta$ this says $\frac1{2\pi}\int_0^{2\pi}e^{\cos\theta+i\sin\theta-3i\theta}\,d\theta = \frac16$.

**Example P5.8.10.** Let $f(z) = 1/(1+z^2)$, which is analytic except at $\pm i$. The Taylor series at $c=0$ converges in $|z|<1$. The Taylor series at $c=\frac12$ converges in the disc of radius $\sqrt{\frac14+1} = \frac{\sqrt5}2 = 1.118$, the distance from $\frac12$ to $\pm i$. It cannot converge in any larger disc: its sum $g$ would be analytic there and would agree with $f$ near $\frac12$, hence by the identity theorem below on the disc minus $\pm i$, so $g$ would be bounded near $i$ while $|f(z)|\to\infty$ as $z\to i$. The coefficients confirm this: $|b_k|^{1/k}$ is $0.8025$, $0.8873$ and $0.8916$ for $k=10$, $20$, $40$, and it tends to $2/\sqrt5 = 0.8944$.

The integral for $b_k$ gives at once an upper bound for the size of a Taylor coefficient in terms of the size of the function on a circle. Corollary P5.7.89 is this bound for a function given as a power series about $0$; the Taylor theorem removes that hypothesis, so the bound holds for every function analytic on a closed disc, about any centre. It is the principal link between a generating function and the growth of its coefficients, and Section 8.3 uses it constantly.

**Theorem P5.8.11 (Cauchy's estimates).** Let $f$ be analytic on an open set containing $|z-c|\le r$ and let $M(r) = \max_{|z-c|=r}|f(z)|$. Then for every $k\ge0$,
$$\frac{|f^{(k)}(c)|}{k!} \le \frac{M(r)}{r^k}.$$

Node: none · Lean: `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le`, from Mathlib

**Example P5.8.12.** For $f=e^z$ the estimate with the best radius $r=k$ is the inequality $k!\ge(k/e)^k$ of Example P5.7.91. How much does it lose? The true size is $k!\,e^k/k^k = 5.699$, $7.993$, $11.257$ for $k=5,10,20$, against $\sqrt{2\pi k} = 5.605$, $7.927$, $11.210$. So the estimate with the best radius is wrong only by the factor $\sqrt{2\pi k}$ that Stirling's formula of Chapter 4 supplies, and the best radius $r=k$ is the radius at which the coefficient $z^k$ dominates the series, the saddle point of Chapter 10.

**Example P5.8.13.** For $f=1/(1-z)$ one has $M(r)=1/(1-r)$ for $r<1$ and the coefficient is $1$, so $1\le 1/\bigl((1-r)r^k\bigr)$. At the best radius $r = k/(k+1)$ the right side is $(k+1)(1+1/k)^k$, which is $\approx e\,(k+1)$. Here the estimate loses a factor of order $k$, because the function is large only near the single point $1$ of the circle, and the bound charges that maximum to every point of the circle.

A function analytic on the whole plane is called entire. Cauchy's estimates say that an entire function cannot be small on large circles unless it is very simple.

**Theorem P5.8.14 (Liouville).** A bounded entire function is constant.

Node: none · Lean: `Differentiable.apply_eq_apply_of_bounded`, from Mathlib

**Corollary P5.8.15 (the fundamental theorem of algebra).** Every nonconstant polynomial with complex coefficients has a complex root.

Node: none · Lean: `Complex.exists_root`, `Complex.isAlgClosed`, from Mathlib

**Example P5.8.16.** The function $\sin z$ is entire and not constant, so it is unbounded: indeed $|\sin(iy)| = \sinh y$. The hypothesis of boundedness on the whole plane cannot be weakened to boundedness on the real axis, where $|\sin x|\le1$.

**Example P5.8.17.** The polynomial $z^4+1$ has no real root, and the corollary says it has a complex one; its four roots are $e^{i\pi(2j+1)/4}$ for $j=0,1,2,3$.

The Taylor expansion shows that the local behaviour of an analytic function near a zero is that of a power. This is what the identity theorem exploits.

**Definition P5.8.18 (zero of order $m$).** Let $f$ be analytic near $c$ with $f(c)=0$. The zero has order $m\ge1$ if $f^{(j)}(c)=0$ for $j<m$ and $f^{(m)}(c)\ne0$.

**Example P5.8.19.** $1-\cos z$ has a zero of order $2$ at $0$: the function and its first derivative are $1-\cos 0 = 0$ and $\sin 0 = 0$ there, and the second derivative is $\cos 0 = 1\ne0$.

**Example P5.8.20.** $e^z-1-z-\frac12z^2$ has a zero of order $3$ at $0$: the function and its first two derivatives are $e^z-1-z-\frac12z^2$, $e^z-1-z$ and $e^z-1$, all $0$ at $0$, and the third derivative is $e^0=1$.

The definition is made so that a zero can be divided out. The next statement says that, and that a zero cannot be a limit of other zeros, unless the function vanishes altogether.

**Theorem P5.8.21 (zeros and the identity theorem).** Let $f$ be analytic near $c$. The zero of $f$ at $c$ has order $m$ if and only if $f(z) = (z-c)^mg(z)$ with $g$ analytic near $c$ and $g(c)\ne0$. If $f$ is not identically $0$ near $c$, some derivative of $f$ is nonzero at $c$, and then $f(z)\ne 0$ for $0<|z-c|<\delta$ with some $\delta>0$. Let $U$ be open and connected and $f$ analytic on $U$. If the zeros of $f$ in $U$ have a limit point in $U$, then $f=0$ on all of $U$. Consequently two functions analytic on $U$ that agree on a set with a limit point in $U$ agree on $U$.

Node: none · Lean: `AnalyticOnNhd.eqOn_of_preconnected_of_frequently_eq`, from Mathlib

**Example P5.8.22.** The function $f(z)=\sin^2z+\cos^2z-1$ is entire and vanishes at every real $z$, and the real numbers have limit points, so $f=0$ on $\mathbb C$: the identity $\sin^2z+\cos^2z=1$ holds for complex $z$ because it holds for real $z$. The same argument, applied first in $z$ and then in $w$, gives $e^{z+w}=e^ze^w$ on $\mathbb C^2$ from the real case.

**Example P5.8.23.** The theorem forbids more than it seems. Suppose $f$ is analytic on $|z|<1$ and $f(1/n) = 1/(n+1)$ for $n\ge 2$. The function $z/(1+z)$ is analytic on $|z|<1$ and takes the same values at the points $1/n$, which accumulate at $0$. So $f(z)=z/(1+z)$, and $f$ is unique. On the other hand no analytic function on $|z|<1$ has $f(1/n)=1/n$ for even $n$ and $0$ for odd $n$: the even points alone force $f(z)=z$, which is not $0$ at $\frac13$.

### Proof

The first lemma is Goursat's theorem with a small triangle cut out around the exceptional point. Near $p$ the function is bounded, so a triangle with a corner at $p$ and short sides has a small integral, and the rest of the triangle is covered by Goursat's theorem as it stands.

*Proof of the lemma on one exceptional point.* Let $T\subset D$ be a closed triangle and write $I(T)=\oint_{\partial T}g\,dz$. If $p\notin T$, then $T$ lies in the open set $D\setminus\{p\}$, where $g$ is analytic, and $I(T)=0$ by Goursat's theorem P5.7.82. If $T$ is degenerate, its three vertices on one line, then $\partial T$ runs along a segment and back, and $I(T)=0$ by the rules of Theorem P5.7.70. Suppose next that $p$ is a vertex, $T$ has vertices $p,q,s$, and $T$ is not degenerate. For $0<\varepsilon<1$ put $q'=p+\varepsilon(q-p)$ and $s'=p+\varepsilon(s-p)$. The triangles with vertices $p,q',s'$, then $q',q,s$, then $q',s,s'$ fill $T$, and in the sum of their three boundary integrals each of the inner segments $[q',s']$ and $[q',s]$ is run once in each direction, so $I(T)$ is the sum of the three. The last two triangles do not contain $p$, so their integrals vanish, and $I(T)$ is the integral around the small triangle $p,q',s'$. Its perimeter is $\varepsilon$ times the perimeter $\ell$ of $T$, and $|g|\le B$ on $T$ because $T$ is compact and $g$ is continuous, so $|I(T)|\le B\varepsilon\ell$ by Theorem P5.7.73. As $\varepsilon$ is arbitrary, $I(T)=0$. Finally, if $p$ lies in $T$ but is not a vertex, join $p$ to the three vertices $q,s,u$: the triangles $p,q,s$ and $p,s,u$ and $p,u,q$ have $p$ as a vertex, their boundary integrals add up to $I(T)$ because the segments from $p$ cancel in pairs, and each is $0$ by the case just done. So $I(T)=0$ for every closed triangle in $D$.

The proof of Theorem P5.7.85 now applies word for word. It used of $f$ only that $f$ is continuous on $D$ and that the integral around every triangle in $D$ vanishes, and both hold for $g$. So $F(z)=\int_{[c,z]}g(w)\,dw$, with $c$ the centre of $D$, is a primitive of $g$ on $D$, and the integral of $g$ around a closed path in $D$ is $0$ by Theorem P5.7.79. $\square$

The whole chapter depends on the Cauchy formula, and its proof depends on the lemma on the integral of a power. That lemma is a geometric series in disguise: for $w$ inside the circle, $1/(z-w)$ is a geometric series in $(w-c)/(z-c)$, and integration kills every term except one.

*Proof of the lemma on the integral of a power.* The first statement is Example P5.7.69 for $c=0$, and the same computation works for any centre: on the circle $z-c=Re^{i\theta}$, so $(z-c)^k\,dz = iR^{k+1}e^{i(k+1)\theta}\,d\theta$, whose integral over $[0,2\pi]$ is $0$ for $k\ne-1$ and $2\pi i$ for $k=-1$.

Let $|w-c|<R$. For $|z-c|=R$ the ratio $q=(w-c)/(z-c)$ has $|q| = |w-c|/R<1$, so
$$\frac1{z-w} = \frac1{(z-c)(1-q)} = \sum_{k\ge0}\frac{(w-c)^k}{(z-c)^{k+1}},$$
and the convergence is uniform in $z$ on the circle because $|q|$ does not depend on $z$. Integrating termwise, every term gives $0$ except $k=0$, which gives $\oint dz/(z-c) = 2\pi i$.

Let $|w-c|>R$. Now $|z-c|/|w-c|<1$ on the circle, and
$$\frac1{z-w} = -\frac1{(w-c)\bigl(1-(z-c)/(w-c)\bigr)} = -\sum_{k\ge0}\frac{(z-c)^k}{(w-c)^{k+1}},$$
uniformly on the circle. Each term has $k\ge0$, so each integral is $0$. $\square$

*Proof of Cauchy's integral formula.* The closed disc is compact and the complement of $U$ is closed and does not meet it, so the two sets have positive distance, and the open disc $D$ of radius $R'>R$ about $c$ lies in $U$ for some $R'$. Define $g$ on $D$ by $g(z) = \bigl(f(z)-f(w)\bigr)/(z-w)$ for $z\ne w$ and $g(w)=f'(w)$. Then $g$ is analytic on $D\setminus\{w\}$, where it is a quotient of analytic functions with nonzero denominator, and $g$ is continuous at $w$ by the definition of $f'(w)$. The lemma on one exceptional point, with $p=w$, gives $\oint_{C(c,R)}g\,dz=0$, that is,
$$\oint_{C(c,R)}\frac{f(z)}{z-w}\,dz = f(w)\oint_{C(c,R)}\frac{dz}{z-w} = 2\pi i\,f(w)$$
by the lemma. $\square$

*Proof of the Taylor expansion.* Fix $w$ with $|w-w_0|<s$ and use the formula of Cauchy for $w$, which lies in the disc because $|w-c|\le|w-w_0|+|w_0-c|<s+|w_0-c|=R$. For $z$ on the circle $C(c,R)$, $|z-w_0|\ge R-|w_0-c| = s$, so $q = (w-w_0)/(z-w_0)$ satisfies $|q|\le|w-w_0|/s<1$ with a bound that does not depend on $z$. Hence
$$\frac1{z-w} = \frac1{(z-w_0)(1-q)} = \sum_{k\ge0}\frac{(w-w_0)^k}{(z-w_0)^{k+1}}$$
converges uniformly on the circle. Multiply by the bounded continuous function $f(z)/(2\pi i)$ and integrate termwise:
$$f(w) = \sum_{k\ge0}(w-w_0)^k\cdot\frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{(z-w_0)^{k+1}}\,dz = \sum_{k\ge0}b_k(w-w_0)^k.$$
This is a power series in $w-w_0$ that converges for $|w-w_0|<s$ and has the sum $f$. By the properties of power series, $f$ is differentiable there to every order, and $f^{(k)}(w_0)=k!\,b_k$. As $w_0$ can be any point of the open disc, every derivative $f^{(k)}$ exists at every such point, and it is analytic, because it has itself a power series about every point (the differentiated one). Finally, if $f$ is analytic on $|z-c|<\rho$ and $|w-c|<\rho$, choose $R$ with $|w-c|<R<\rho$ and apply the theorem with $w_0=c$, so that $s=R>|w-c|$. $\square$

*Proof of Cauchy's estimates.* By the theorem, $f^{(k)}(c)/k! = \frac1{2\pi i}\oint_{C(c,r)}f(z)(z-c)^{-k-1}\,dz$. On the circle $|f(z)(z-c)^{-k-1}|\le M(r)/r^{k+1}$, so the estimate for integrals gives $|f^{(k)}(c)|/k!\le\frac1{2\pi}\cdot2\pi r\cdot M(r)/r^{k+1} = M(r)/r^k$. $\square$

*Proof of Liouville's theorem.* Let $|f|\le M$ on $\mathbb C$. By the estimate with $k=1$ at any $c$ and any $r$, $|f'(c)|\le M/r$, and $r$ is arbitrary, so $f'(c)=0$. So $f'=0$ on the domain $\mathbb C$, and $f$ is constant by Theorem P5.7.40. $\square$

*Proof of the fundamental theorem of algebra.* Let $p(z)=a_dz^d+\dots+a_0$ with $d\ge1$, $a_d\ne0$, and suppose $p$ has no root. Then $1/p$ is entire. Because $|p(z)|\ge|a_d||z|^d-\sum_{j<d}|a_j||z|^j$ and the sum is $O(|z|^{d-1})$, $|p(z)|\to\infty$ as $|z|\to\infty$, so $|1/p|\le1$ outside some disc $|z|\le r_0$. On the closed disc $|z|\le r_0$ the continuous function $1/p$ is bounded. So $1/p$ is bounded and entire, hence constant by Liouville's theorem, and $p$ is constant, which contradicts $d\ge1$. $\square$

*Proof of the theorem on zeros.* If $f$ has a zero of order $m$ at $c$, the Taylor series is $f(z)=\sum_{k\ge m}b_k(z-c)^k$ with $b_k=f^{(k)}(c)/k!$, $b_k=0$ for $k<m$ and $b_m\ne0$. Then $g(z)=\sum_{k\ge0}b_{m+k}(z-c)^k$ is a power series with the same radius of convergence, so it is analytic near $c$, with $g(c)=b_m\ne0$ and $f=(z-c)^mg$. Conversely if $f=(z-c)^mg$ with $g(c)\ne0$, then the Taylor series of $g$ gives $f(z)=g(c)(z-c)^m+\cdots$, and by the uniqueness of the coefficients $f^{(j)}(c)=0$ for $j<m$ and $f^{(m)}(c)=m!\,g(c)\ne0$.

If $f$ is not identically zero near $c$, its Taylor series at $c$ (which converges to $f$ in a disc $D(c,r)$ by the theorem) has a nonzero coefficient, since otherwise $f=0$ on the disc. So $f(c)\ne0$, or the zero at $c$ has some order $m$ and $f=(z-c)^mg$ with $g(c)\ne0$. By continuity $g\ne0$ on some $|z-c|<\delta$, so $f(z)\ne0$ for $0<|z-c|<\delta$.

For the identity theorem let $A=\{a\in U: f^{(k)}(a)=0\text{ for all }k\ge0\}$. The set $A$ is open: if $a\in A$ then the Taylor series of $f$ at $a$ is $0$ and converges to $f$ on a disc $D(a,r)\subset U$, so $f=0$ on that disc and all derivatives of $f$ vanish at every point of it. The set $A$ is closed in $U$, because each $f^{(k)}$ is continuous and $A=\bigcap_k\{f^{(k)}=0\}$. Now let $p\in U$ be a limit point of zeros of $f$. By continuity $f(p)=0$. If $p\notin A$, the zero at $p$ has some finite order and, by the second paragraph, $f$ has no other zero in a disc about $p$, contradicting the choice of $p$. So $p\in A$, $A$ is nonempty, and as $U$ is connected the only nonempty subset of $U$ that is both open and closed in $U$ is $U$ itself. Hence $A=U$ and $f=0$. For the last sentence apply this to the difference of the two functions. $\square$

The proof of the Taylor expansion shows more than its statement: the radius of the disc of convergence at $w_0$ is at least $s$, the distance to the boundary of the circle used, so an analytic function is represented by its Taylor series in every disc on which it is analytic. This is why Section 8.2 can speak of singularities as the obstructions to the radius of convergence.

### Examples

**Example P5.8.24 (the radius of the Bernoulli series).** The Bernoulli numbers of Chapter 3 have the generating function $t/(e^t-1)=\sum_mB_mt^m/m!$, and the Taylor theorem tells, without computing a single $B_m$, how fast they grow. The function $g(t)=(e^t-1)/t=\sum_{k\ge0}t^k/(k+1)!$ is entire, and its zeros are the solutions of $e^t=1$ other than $0$, that is $t=2\pi ik$ with $k\ne0$ (Theorem P5.7.10). So $1/g=t/(e^t-1)$ is analytic on the disc $|t|<2\pi$, and the Taylor theorem says that its series converges there. It converges in no larger disc, by the argument of Example P5.8.10: near $2\pi i$ the function $1/g$ is unbounded, while the sum of a series converging on a larger disc would be continuous at $2\pi i$. By the formula of Cauchy and Hadamard, Theorem P5.7.46, $\limsup_m|B_m/m!|^{1/m}=1/(2\pi)=0.15915$. The values of $|B_m/m!|^{1/m}$ for $m=10$, $20$, $40$ are $0.1706$, $0.1648$ and $0.1619$, coming down slowly to the limit. The exact size, $|B_{2n}|/(2n)!\sim2(2\pi)^{-2n}$, comes from the residues at $\pm2\pi i$ (Section 8.3 has the method), and it is already accurate to one part in $10^{12}$ at $2n=40$. The point of the example is that the growth of $B_m$, a fact about numbers, is decided by the zeros of $e^t-1$ off the real axis, where no real-variable argument looks.

**Example P5.8.25 (a circle around one singularity).** A circle that is not centred at the origin can be chosen to enclose one singular point only. For $g(z)=1/(z^2+1)$ the circle $C(0,2)$ encloses both poles $\pm i$, and partial fractions $g = \frac1{2i}\bigl(\frac1{z-i}-\frac1{z+i}\bigr)$ with the lemma give $\oint_{C(0,2)}g\,dz=\frac1{2i}(2\pi i-2\pi i)=0$. On the circle $C(i,\frac12)$ only the pole $i$ is enclosed. Write $g(z) = \dfrac{1/(z+i)}{z-i}$ and apply Cauchy's formula to $h(z)=1/(z+i)$, which is analytic on the disc $|z-i|<2$: $\oint_{C(i,1/2)}g\,dz = 2\pi i\,h(i) = 2\pi i/(2i) = \pi$. The number $h(i)=\frac1{2i}$ is what Section 8.2 calls the residue of $g$ at $i$, and the residue theorem of Section 8.2 shows that the integral over a circle that avoids the poles is $2\pi i$ times the sum of the residues of the poles inside.

### Exercises

Exercises 1 and 2 are drill with the formulas and the radius of convergence. Exercises 3 and 4 use the formula on a circle to evaluate an integral and to bound an entire function, and Exercise 7 tests the identity theorem on sequences that tend to the origin. Exercise 5, the maximum principle, and Exercise 6 use a trick that recurs: apply Liouville's theorem or the mean value property to a function built from $f$. Exercises 8 and 9 go further, to the limit of analytic functions and to a mean-square form of Cauchy's estimate.

1. [10] Evaluate $\oint_{C(0,3)}\dfrac{\cos z}{(z-1)^3}\,dz$, and the integral of the same function over $C(0,\frac12)$.
2. [M15] Find the radius of convergence of the Taylor series of $1/(z^2-2z+5)$ about $c=0$ and about $c=3$.
3. [M20] Apply the formula for the coefficient of $z^n$ in $(1+z)^{2n}$ on the circle $C(0,1)$ to prove that $\frac1{2\pi}\int_0^{2\pi}\cos^{2n}\theta\,d\theta=\binom{2n}n4^{-n}$.
4. [M20] Let $f$ be entire with $|f(z)|\le A+B|z|^k$ for all $z$, with a fixed integer $k\ge0$. Prove that $f$ is a polynomial of degree at most $k$.
5. [M22] Let $f$ be analytic on a neighbourhood of $|z-c|\le R$. Prove that $|f(c)|\le\max_{|z-c|=R}|f(z)|$, and that if $f$ has no zero in the closed disc then $|f(c)|\ge\min_{|z-c|=R}|f(z)|$.
6. [M25] Prove that an entire function whose real part is never negative is constant. (Look at $e^{-f}$.)
7. [M20] For each of the following sequences decide whether some function $f$ analytic on $|z|<1$ has $f(1/n)$ equal to the given value for all $n\ge2$, and find $f$ when there is one: (a) $n/(n^2+1)$; (b) $(-1)^n/n$; (c) $1/n^2$ for even $n$ and $1/(n^2+n)$ for odd $n$.
8. [M28] Let $f_j$ be analytic on a neighbourhood of $|z-c|\le R$ and let $f_j\to f$ uniformly on the closed disc. Prove that $f$ is analytic on $|z-c|<R$ and that $f_j^{(k)}\to f^{(k)}$ on every smaller closed disc, for each $k$.
9. [M22] Let $f=\sum a_kz^k$ have radius of convergence greater than $r$. Prove that $\frac1{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2\,d\theta = \sum_k|a_k|^2r^{2k}$, and deduce $|a_k|\le r^{-k}\bigl(\frac1{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2d\theta\bigr)^{1/2}$. Compare this with Cauchy's estimate for $f=1/(1-z)$.

### Lean

Mathlib proves all of the theorems of this section for functions with values in a complex Banach space, and for the circle integral $\oint$ written `∮ z in C(c, R), ...` with the same normalisation as here. Its version of Cauchy's formula and of Cauchy's theorem for a disc allows an exceptional set that is countable, where the proofs above allow a single point, and Mathlib proves that a function that is differentiable on a closed disc has a power series on the open disc with the Cauchy coefficients. The identity theorem is stated there with a point of accumulation of the set where two functions agree, as here, and in a stronger and simpler form where they agree on a whole neighbourhood of one point. The fundamental theorem of algebra is in Mathlib as the statement that $\mathbb C$ is algebraically closed, and its proof there also goes through Liouville's theorem, as the proof above does.

### Notes and history

Cauchy's integral formula dates from the 1820s and 1830s, and the proof by the quotient $(f(z)-f(w))/(z-w)$ on a circle is the one that later books made standard. Goursat showed around 1900 that no continuity of the derivative is needed, which is why the definition of analytic used here, a complex derivative at every point, is enough. Liouville's theorem and its use for the fundamental theorem of algebra belong to the 1840s.
