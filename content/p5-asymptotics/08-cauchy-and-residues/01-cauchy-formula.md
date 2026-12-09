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

The proofs use four facts of Chapter 7. A function is analytic on an open set if it has a complex derivative at every point of the set. The circle $C(c,r)$ is $\{z : |z-c| = r\}$ run once counterclockwise, and for a continuous $g$ on the circle
$$\oint_{C(c,r)} g(z)\,dz = \int_0^{2\pi} g\bigl(c + re^{i\theta}\bigr)\,ire^{i\theta}\,d\theta.$$
The four facts are these.

- Sums, products and compositions of analytic functions are analytic, and so are quotients where the denominator does not vanish; the functions $e^z$, $\sin z$ and $\cos z$ are analytic on the whole plane.
- The estimate $\bigl|\oint_{C(c,r)} g\,dz\bigr| \le 2\pi r\max_{|z-c|=r}|g(z)|$ holds, and the integral of a uniformly convergent series of continuous functions over a circle is the sum of the integrals.
- A power series $\sum a_k(z-c)^k$ with radius of convergence $\rho$ converges uniformly on every closed disc $|z-c| \le r < \rho$ and defines an analytic function on $|z-c|<\rho$, whose derivative is the termwise derivative. In particular $a_k = f^{(k)}(c)/k!$ for its sum $f$.
- Cauchy's theorem for a disc, in the form that Goursat's method proves: if $g$ is continuous on an open disc $D$ and analytic on $D$ with the possible exception of one point, then $\oint_{C(c,r)} g\,dz = 0$ for every circle whose closed disc lies in $D$.

The last fact allows an exceptional point at which $g$ is only continuous, and that is exactly what the next proof uses. The first computation is the integral of $1/(z-w)$, which is the basic integral of the whole chapter.

**Lemma P5.8.1 (the integral of a power).** For an integer $k$, $\oint_{C(c,R)}(z-c)^k\,dz$ equals $2\pi i$ if $k=-1$ and $0$ otherwise. For $|w-c|<R$ one has $\oint_{C(c,R)}\dfrac{dz}{z-w} = 2\pi i$, and for $|w-c|>R$ one has $\oint_{C(c,R)}\dfrac{dz}{z-w} = 0$.

Node: none · Lean: `circleIntegral.integral_sub_inv_of_mem_ball` and `circleIntegral.integral_sub_zpow_of_ne`, from Mathlib

The lemma fixes the normalisation of everything that follows: the factor $2\pi i$ in Cauchy's formula comes from the case $k=-1$, and the dependence on the position of $w$ is what lets a contour integral select the singularities inside the circle.

**Example P5.8.2.** Take $c=0$, $R=1$. Then $\oint_{C(0,1)} dz/(z-\frac12) = 2\pi i$ because the point $\frac12$ lies inside, and $\oint_{C(0,1)} dz/(z-2) = 0$ because $2$ lies outside.

**Example P5.8.3.** A circle need not be centred at the point. For $C(1,2)$ and $w=0$ one has $|w-c| = 1 < 2$, so $\oint_{C(1,2)} dz/z = 2\pi i$. The integral depends only on whether $w$ is inside, not on the centre.

The next theorem is the formula itself. It says that the circle sees the whole disc.

**Theorem P5.8.4 (Cauchy's integral formula).** Let $f$ be analytic on an open set $U$ that contains the closed disc $|z-c|\le R$, and let $|w-c|<R$. Then
$$f(w) = \frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{z-w}\,dz.$$

Node: none · Lean: `Complex.two_pi_I_inv_smul_circleIntegral_sub_inv_smul_of_differentiable_on_off_countable`, from Mathlib

The idea is to subtract the value at the centre of the singularity. The quotient $\bigl(f(z)-f(w)\bigr)/(z-w)$ has no singularity at $w$, because that is the definition of the derivative, so Cauchy's theorem says its integral over the circle vanishes, and what remains is $f(w)$ times the integral of $1/(z-w)$, which the lemma gives.

**Example P5.8.5.** For $f(z)=e^z$, $c=0$, $R=2$ and $w=1$, the formula says $\oint_{C(0,2)} e^z/(z-1)\,dz = 2\pi i\,e = 17.0795\,i$. The same integral with the circle $C(0,\frac12)$ is $0$, because then $1$ is outside the circle and $e^z/(z-1)$ is analytic on a disc that contains the circle, so Cauchy's theorem applies.

**Example P5.8.6.** Put $w=c$. Then $z = c+Re^{i\theta}$ and $dz = iRe^{i\theta}d\theta$, so the formula becomes the mean value property
$$f(c) = \frac1{2\pi}\int_0^{2\pi}f\bigl(c+Re^{i\theta}\bigr)\,d\theta.$$
For $f=e^z$ and $c=0$, $R=1$, the real part gives $\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta)\,d\theta = 2\pi$, an integral that has no elementary antiderivative.

The formula is a statement about $f$ at $w$ in terms of $f$ on the circle, so it can be differentiated in $w$ as often as one likes, which is the content of the next theorem. The proof expands the kernel $1/(z-w)$ in powers of $w-w_0$, and so it gives the power series and the derivatives at one stroke.

**Theorem P5.8.7 (Taylor expansion).** Let $f$ be analytic on an open set containing $|z-c|\le R$, let $|w_0-c|<R$ and put $s = R-|w_0-c|$. Then for $|w-w_0|<s$,
$$f(w) = \sum_{k\ge0} b_k(w-w_0)^k,\qquad b_k = \frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{(z-w_0)^{k+1}}\,dz.$$
Hence $f$ has derivatives of all orders, $f^{(k)}(w_0) = k!\,b_k$, each $f^{(k)}$ is analytic, and
$$f^{(k)}(w_0) = \frac{k!}{2\pi i}\oint_{C(c,R)}\frac{f(z)}{(z-w_0)^{k+1}}\,dz.$$
If $f$ is analytic on the open disc $|z-c|<\rho$, then its Taylor series at $c$ converges to $f$ on the whole disc.

Node: none · Lean: `DifferentiableOn.hasFPowerSeriesOnBall`, from Mathlib

The last sentence is the useful one. A real function such as $1/(1+x^2)$ has a Taylor series at $0$ that stops converging at $|x|=1$ although the function is smooth on the whole line, and the reason is invisible on the real line; in the plane the function has poles at $\pm i$, and the series converges exactly in the largest disc that avoids them.

**Example P5.8.8.** For $f(z) = e^z$, $c = 0$ and $R=1$, the coefficient of $z^3$ is $\frac1{2\pi i}\oint_{C(0,1)}e^z z^{-4}\,dz$, which equals $f'''(0)/3! = \frac16$. In terms of $\theta$ this says $\frac1{2\pi}\int_0^{2\pi}e^{\cos\theta+i\sin\theta-3i\theta}\,d\theta = \frac16$.

**Example P5.8.9.** Let $f(z) = 1/(1+z^2)$, which is analytic except at $\pm i$. The Taylor series at $c=0$ converges in $|z|<1$. The Taylor series at $c=\frac12$ converges in the disc of radius $\sqrt{\frac14+1} = \frac{\sqrt5}2 = 1.118$, the distance from $\frac12$ to $\pm i$. It cannot converge in any larger disc: its sum $g$ would be analytic there and would agree with $f$ near $\frac12$, hence by the identity theorem below on the disc minus $\pm i$, so $g$ would be bounded near $i$ while $|f(z)|\to\infty$ as $z\to i$. The coefficients confirm this: $|b_k|^{1/k}$ is $0.8025$, $0.8873$ and $0.8916$ for $k=10$, $20$, $40$, and it tends to $2/\sqrt5 = 0.8944$.

The integral for $b_k$ gives at once an upper bound for the size of a Taylor coefficient in terms of the size of the function on a circle. This bound is the principal link between a generating function and the growth of its coefficients, and Section 8.3 uses it constantly.

**Theorem P5.8.10 (Cauchy's estimates).** Let $f$ be analytic on an open set containing $|z-c|\le r$ and let $M(r) = \max_{|z-c|=r}|f(z)|$. Then for every $k\ge0$,
$$\frac{|f^{(k)}(c)|}{k!} \le \frac{M(r)}{r^k}.$$

Node: none · Lean: `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le`, from Mathlib

**Example P5.8.11.** For $f=e^z$ every Taylor coefficient is $1/k!$, and $M(r) = e^r$. The estimate says $1/k! \le e^r/r^k$ for every $r>0$. The right side is smallest at $r=k$, which gives $k!\ge (k/e)^k$. The true size is $k!\,e^k/k^k = 5.699$, $7.993$, $11.257$ for $k=5,10,20$, against $\sqrt{2\pi k} = 5.605$, $7.927$, $11.210$. So the estimate with the best radius is wrong only by the factor $\sqrt{2\pi k}$ that Stirling's formula of Chapter 4 supplies, and the best radius $r=k$ is the radius at which the coefficient $z^k$ dominates the series, the saddle point of Chapter 10.

**Example P5.8.12.** For $f=1/(1-z)$ one has $M(r)=1/(1-r)$ for $r<1$ and the coefficient is $1$, so $1\le 1/\bigl((1-r)r^k\bigr)$. At the best radius $r = k/(k+1)$ the right side is $(k+1)(1+1/k)^k$, which is $\approx e\,(k+1)$. Here the estimate loses a factor of order $k$, because the function is large only near the single point $1$ of the circle, and the bound charges that maximum to every point of the circle.

A function analytic on the whole plane is called entire. Cauchy's estimates say that an entire function cannot be small on large circles unless it is very simple.

**Theorem P5.8.13 (Liouville).** A bounded entire function is constant.

Node: none · Lean: `Differentiable.apply_eq_apply_of_bounded`, from Mathlib

**Corollary P5.8.14 (the fundamental theorem of algebra).** Every nonconstant polynomial with complex coefficients has a complex root.

Node: none · Lean: `Complex.isAlgClosed`, from Mathlib

**Example P5.8.15.** The function $\sin z$ is entire and not constant, so it is unbounded: indeed $|\sin(iy)| = \sinh y$. The hypothesis of boundedness on the whole plane cannot be weakened to boundedness on the real axis, where $|\sin x|\le1$.

**Example P5.8.16.** The polynomial $z^4+1$ has no real root, and the corollary says it has a complex one; its four roots are $e^{i\pi(2j+1)/4}$ for $j=0,1,2,3$.

The Taylor expansion shows that the local behaviour of an analytic function near a zero is that of a power. This is what the identity theorem exploits.

**Definition P5.8.17 (zero of order $m$).** Let $f$ be analytic near $c$ with $f(c)=0$. The zero has order $m\ge1$ if $f^{(j)}(c)=0$ for $j<m$ and $f^{(m)}(c)\ne0$.

**Example P5.8.18.** $1-\cos z$ has a zero of order $2$ at $0$: the function and its first derivative are $1-\cos 0 = 0$ and $\sin 0 = 0$ there, and the second derivative is $\cos 0 = 1\ne0$.

**Example P5.8.19.** $e^z-1-z-\frac12z^2$ has a zero of order $3$ at $0$: the function and its first two derivatives are $e^z-1-z-\frac12z^2$, $e^z-1-z$ and $e^z-1$, all $0$ at $0$, and the third derivative is $e^0=1$.

The definition is made so that a zero can be divided out. The next statement says that, and that a zero cannot be a limit of other zeros, unless the function vanishes altogether.

**Theorem P5.8.20 (zeros and the identity theorem).** Let $f$ be analytic near $c$. The zero of $f$ at $c$ has order $m$ if and only if $f(z) = (z-c)^mg(z)$ with $g$ analytic near $c$ and $g(c)\ne0$. If $f$ is not identically $0$ near $c$, some derivative of $f$ is nonzero at $c$, and then $f(z)\ne 0$ for $0<|z-c|<\delta$ with some $\delta>0$. Let $U$ be open and connected and $f$ analytic on $U$. If the zeros of $f$ in $U$ have a limit point in $U$, then $f=0$ on all of $U$. Consequently two functions analytic on $U$ that agree on a set with a limit point in $U$ agree on $U$.

Node: none · Lean: `AnalyticOnNhd.eqOn_of_preconnected_of_frequently_eq`, from Mathlib

**Example P5.8.21.** The function $f(z)=\sin^2z+\cos^2z-1$ is entire and vanishes at every real $z$, and the real numbers have limit points, so $f=0$ on $\mathbb C$: the identity $\sin^2z+\cos^2z=1$ holds for complex $z$ because it holds for real $z$. The same argument, applied first in $z$ and then in $w$, gives $e^{z+w}=e^ze^w$ on $\mathbb C^2$ from the real case.

**Example P5.8.22.** The theorem forbids more than it seems. Suppose $f$ is analytic on $|z|<1$ and $f(1/n) = 1/(n+1)$ for $n\ge 2$. The function $z/(1+z)$ is analytic on $|z|<1$ and takes the same values at the points $1/n$, which accumulate at $0$. So $f(z)=z/(1+z)$, and $f$ is unique. On the other hand no analytic function on $|z|<1$ has $f(1/n)=1/n$ for even $n$ and $0$ for odd $n$: the even points alone force $f(z)=z$, which is not $0$ at $\frac13$.

### Proof

The whole chapter depends on the Cauchy formula, and its proof depends on the lemma. The lemma is a geometric series in disguise: for $w$ inside the circle, $1/(z-w)$ is a geometric series in $(w-c)/(z-c)$, and integration kills every term except one.

*Proof of the lemma.* On the circle $z=c+Re^{i\theta}$, so $(z-c)^k\,dz = R^ke^{ik\theta}\,iRe^{i\theta}\,d\theta = iR^{k+1}e^{i(k+1)\theta}\,d\theta$. For $k\ne-1$ the integral of $e^{i(k+1)\theta}$ over $[0,2\pi]$ is $\bigl[e^{i(k+1)\theta}/(i(k+1))\bigr]_0^{2\pi} = 0$, and for $k=-1$ the integrand is the constant $i$, which gives $2\pi i$.

Let $|w-c|<R$. For $|z-c|=R$ the ratio $q=(w-c)/(z-c)$ has $|q| = |w-c|/R<1$, so
$$\frac1{z-w} = \frac1{(z-c)(1-q)} = \sum_{k\ge0}\frac{(w-c)^k}{(z-c)^{k+1}},$$
and the convergence is uniform in $z$ on the circle because $|q|$ does not depend on $z$. Integrating termwise, every term gives $0$ except $k=0$, which gives $\oint dz/(z-c) = 2\pi i$.

Let $|w-c|>R$. Now $|z-c|/|w-c|<1$ on the circle, and
$$\frac1{z-w} = -\frac1{(w-c)\bigl(1-(z-c)/(w-c)\bigr)} = -\sum_{k\ge0}\frac{(z-c)^k}{(w-c)^{k+1}},$$
uniformly on the circle. Each term has $k\ge0$, so each integral is $0$. $\square$

*Proof of Cauchy's integral formula.* The closed disc is compact and the complement of $U$ is closed and does not meet it, so the two sets have positive distance, and the open disc $D$ of radius $R'>R$ about $c$ lies in $U$ for some $R'$. Define $g$ on $D$ by $g(z) = \bigl(f(z)-f(w)\bigr)/(z-w)$ for $z\ne w$ and $g(w)=f'(w)$. Then $g$ is analytic on $D$ except at $w$, because there it is a quotient of analytic functions with nonzero denominator, and $g$ is continuous at $w$ by the definition of $f'(w)$. Cauchy's theorem for the disc gives $\oint_{C(c,R)}g\,dz=0$, that is,
$$\oint_{C(c,R)}\frac{f(z)}{z-w}\,dz = f(w)\oint_{C(c,R)}\frac{dz}{z-w} = 2\pi i\,f(w)$$
by the lemma. $\square$

*Proof of the Taylor expansion.* Fix $w$ with $|w-w_0|<s$ and use the formula of Cauchy for $w$, which lies in the disc because $|w-c|\le|w-w_0|+|w_0-c|<s+|w_0-c|=R$. For $z$ on the circle $C(c,R)$, $|z-w_0|\ge R-|w_0-c| = s$, so $q = (w-w_0)/(z-w_0)$ satisfies $|q|\le|w-w_0|/s<1$ with a bound that does not depend on $z$. Hence
$$\frac1{z-w} = \frac1{(z-w_0)(1-q)} = \sum_{k\ge0}\frac{(w-w_0)^k}{(z-w_0)^{k+1}}$$
converges uniformly on the circle. Multiply by the bounded continuous function $f(z)/(2\pi i)$ and integrate termwise:
$$f(w) = \sum_{k\ge0}(w-w_0)^k\cdot\frac1{2\pi i}\oint_{C(c,R)}\frac{f(z)}{(z-w_0)^{k+1}}\,dz = \sum_{k\ge0}b_k(w-w_0)^k.$$
This is a power series in $w-w_0$ that converges for $|w-w_0|<s$ and has the sum $f$. By the properties of power series, $f$ is differentiable there to every order, and $f^{(k)}(w_0)=k!\,b_k$. As $w_0$ can be any point of the open disc, every derivative $f^{(k)}$ exists at every such point, and it is analytic, because it has itself a power series about every point (the differentiated one). Finally, if $f$ is analytic on $|z-c|<\rho$ and $|w-c|<\rho$, choose $R$ with $|w-c|<R<\rho$ and apply the theorem with $w_0=c$, so that $s=R>|w-c|$. $\square$

*Proof of Cauchy's estimates.* By the theorem, $f^{(k)}(c)/k! = \frac1{2\pi i}\oint_{C(c,r)}f(z)(z-c)^{-k-1}\,dz$. On the circle $|f(z)(z-c)^{-k-1}|\le M(r)/r^{k+1}$, so the estimate for integrals gives $|f^{(k)}(c)|/k!\le\frac1{2\pi}\cdot2\pi r\cdot M(r)/r^{k+1} = M(r)/r^k$. $\square$

*Proof of Liouville's theorem.* Let $|f|\le M$ on $\mathbb C$. By the estimate with $k=1$ at any $c$ and any $r$, $|f'(c)|\le M/r$, and $r$ is arbitrary, so $f'(c)=0$. Then for any $w$ the function $t\mapsto f(tw)$ has derivative $wf'(tw)=0$ on $[0,1]$, whose real and imaginary parts are constant, so $f(w)=f(0)$. $\square$

*Proof of the fundamental theorem of algebra.* Let $p(z)=a_dz^d+\dots+a_0$ with $d\ge1$, $a_d\ne0$, and suppose $p$ has no root. Then $1/p$ is entire. Because $|p(z)|\ge|a_d||z|^d-\sum_{j<d}|a_j||z|^j$ and the sum is $O(|z|^{d-1})$, $|p(z)|\to\infty$ as $|z|\to\infty$, so $|1/p|\le1$ outside some disc $|z|\le r_0$. On the closed disc $|z|\le r_0$ the continuous function $1/p$ is bounded. So $1/p$ is bounded and entire, hence constant by Liouville's theorem, and $p$ is constant, which contradicts $d\ge1$. $\square$

*Proof of the theorem on zeros.* If $f$ has a zero of order $m$ at $c$, the Taylor series is $f(z)=\sum_{k\ge m}b_k(z-c)^k$ with $b_k=f^{(k)}(c)/k!$, $b_k=0$ for $k<m$ and $b_m\ne0$. Then $g(z)=\sum_{k\ge0}b_{m+k}(z-c)^k$ is a power series with the same radius of convergence, so it is analytic near $c$, with $g(c)=b_m\ne0$ and $f=(z-c)^mg$. Conversely if $f=(z-c)^mg$ with $g(c)\ne0$, then the Taylor series of $g$ gives $f(z)=g(c)(z-c)^m+\cdots$, and by the uniqueness of the coefficients $f^{(j)}(c)=0$ for $j<m$ and $f^{(m)}(c)=m!\,g(c)\ne0$.

If $f$ is not identically zero near $c$, its Taylor series at $c$ (which converges to $f$ in a disc $D(c,r)$ by the theorem) has a nonzero coefficient, since otherwise $f=0$ on the disc. So $f(c)\ne0$, or the zero at $c$ has some order $m$ and $f=(z-c)^mg$ with $g(c)\ne0$. By continuity $g\ne0$ on some $|z-c|<\delta$, so $f(z)\ne0$ for $0<|z-c|<\delta$.

For the identity theorem let $A=\{a\in U: f^{(k)}(a)=0\text{ for all }k\ge0\}$. The set $A$ is open: if $a\in A$ then the Taylor series of $f$ at $a$ is $0$ and converges to $f$ on a disc $D(a,r)\subset U$, so $f=0$ on that disc and all derivatives of $f$ vanish at every point of it. The set $A$ is closed in $U$, because each $f^{(k)}$ is continuous and $A=\bigcap_k\{f^{(k)}=0\}$. Now let $p\in U$ be a limit point of zeros of $f$. By continuity $f(p)=0$. If $p\notin A$, the zero at $p$ has some finite order and, by the second paragraph, $f$ has no other zero in a disc about $p$, contradicting the choice of $p$. So $p\in A$, $A$ is nonempty, and as $U$ is connected the only nonempty subset of $U$ that is both open and closed in $U$ is $U$ itself. Hence $A=U$ and $f=0$. For the last sentence apply this to the difference of the two functions. $\square$

The proof of the Taylor expansion shows more than its statement: the radius of the disc of convergence at $w_0$ is at least $s$, the distance to the boundary of the circle used, so an analytic function is represented by its Taylor series in every disc on which it is analytic. This is why Section 8.2 can speak of singularities as the obstructions to the radius of convergence.

### Examples

**Example P5.8.23 (a coefficient by a sum over a circle).** The integral for $b_k$ can be computed by the trapezoidal rule, and then the error is exactly known. Let $f(z)=\sum_ka_kz^k$ converge on $|z|\le r$ and put $\omega=e^{2\pi i/N}$. The sum of $N$ equally spaced values satisfies
$$\frac1{N}\sum_{m=0}^{N-1}f(r\omega^m)\,\omega^{-mn} = \sum_{j\ge0}a_{n+jN}\,r^{n+jN},$$
because $\sum_{m=0}^{N-1}\omega^{m(k-n)}$ equals $N$ when $N$ divides $k-n$ and $0$ otherwise (a geometric sum of an $N$-th root of unity different from $1$), and the series may be summed termwise since it converges uniformly. So dividing by $r^n$ gives $a_n$ plus the aliased coefficients $a_{n+N}r^N+a_{n+2N}r^{2N}+\cdots$. Take $f=1/(1-z-z^2)$, whose coefficients are the Fibonacci numbers $a_k=F_{k+1}$ and whose radius of convergence is $0.618$, and take $n=5$, $r=0.3$. With $N=8$ points the sum is $8.0248$, and with $N=16$ points it is $8.0000762$, against $a_5=F_6=8$. The excesses $0.0248$ and $7.62\cdot10^{-5}$ are $a_{13}r^8 = 377\cdot0.3^8 = 0.02473$ and $a_{21}r^{16} = F_{22}\cdot0.3^{16}=7.624\cdot10^{-5}$ to the digits shown, so the error is the first aliased coefficient and it falls geometrically with $N$ at the rate $(r/0.618)^N$. With the radius $r=0.5$ and $N=8$ the same sum is $9.80$, because $r$ is close to the radius of convergence and aliasing is no longer small.

**Example P5.8.24 (a circle around one singularity).** A circle that is not centred at the origin can be chosen to enclose one singular point only. For $g(z)=1/(z^2+1)$ the circle $C(0,2)$ encloses both poles $\pm i$, and partial fractions $g = \frac1{2i}\bigl(\frac1{z-i}-\frac1{z+i}\bigr)$ with the lemma give $\oint_{C(0,2)}g\,dz=\frac1{2i}(2\pi i-2\pi i)=0$. On the circle $C(i,\frac12)$ only the pole $i$ is enclosed. Write $g(z) = \dfrac{1/(z+i)}{z-i}$ and apply Cauchy's formula to $h(z)=1/(z+i)$, which is analytic on the disc $|z-i|<2$: $\oint_{C(i,1/2)}g\,dz = 2\pi i\,h(i) = 2\pi i/(2i) = \pi$. The number $h(i)=\frac1{2i}$ is what Section 8.2 calls the residue of $g$ at $i$, and the residue theorem of Section 8.2 shows that the integral over a circle that avoids the poles is $2\pi i$ times the sum of the residues of the poles inside.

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
