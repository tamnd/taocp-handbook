---
title: Laurent series and residues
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
## Laurent series and residues

### Statement

A generating function usually has singularities, and the interesting questions about its coefficients are questions about them: where they lie, how bad they are, and what the function does near them. Taylor series cannot describe a function near its singularity, since they converge only in a disc that avoids it. The series that does the job has negative powers as well, and it is valid in a ring around the singular point. Its single most important coefficient, the one of $(z-c)^{-1}$, is the number that a contour integral can measure.

The ring where such a series lives is an annulus $A=\{z: r<|z-c|<R\}$ with $0\le r<R\le\infty$. The first step is a deformation result for circles about one centre, which replaces the cross cuts of the usual proofs. It uses that the derivative of an analytic function is again analytic, which is part of the Taylor theorem of Section 8.1.

**Lemma P5.8.26 (circles about one centre).** Let $h$ be analytic on the annulus $A$. Then $\oint_{C(c,\rho)}h(z)\,dz$ has the same value for every $\rho$ with $r<\rho<R$.

Node: none · Lean: `Complex.circleIntegral_eq_of_differentiable_on_annulus_off_countable`, from Mathlib

**Example P5.8.27.** For $h(z)=1/z$ on $A=\{0<|z|<\infty\}$ the integral is $2\pi i$ for every $\rho>0$, by the lemma of Section 8.1. The lemma says that this is no accident: the value is the same on every circle because $1/z$ is analytic between them.

**Example P5.8.28.** For $h(z)=1/(z^2+1)$ the annulus $\{0 < |z-i| < 2\}$ contains the circle $C(i,1)$ and $C(i,\frac12)$ but not the pole at $-i$ (which is at distance $2$). Both circles give $\pi$: for $C(i,\frac12)$ this is the computation at the end of Section 8.1, and the lemma carries it to $C(i,1)$.

A function analytic on an annulus splits into a part that is analytic inside the outer circle and a part that is analytic outside the inner circle, and each part has its own power series. This is the Laurent expansion.

**Theorem P5.8.29 (Laurent expansion).** Let $f$ be analytic on the annulus $A=\{r<|z-c|<R\}$. For each integer $n$ the number
$$a_n = \frac1{2\pi i}\oint_{C(c,\rho)}\frac{f(z)}{(z-c)^{n+1}}\,dz$$
does not depend on the choice of $\rho\in(r,R)$, and for every $z\in A$
$$f(z) = \sum_{n=-\infty}^{\infty}a_n(z-c)^n = \sum_{n\ge0}a_n(z-c)^n + \sum_{n\ge1}a_{-n}(z-c)^{-n}.$$
The first sum converges for $|z-c|<R$ and the second for $|z-c|>r$, and each converges uniformly on every closed annulus inside $A$. The coefficients are unique: if $f(z)=\sum_nb_n(z-c)^n$ on a circle $C(c,\rho)$, with uniform convergence of the two series, then $b_n=a_n$.

Node: none · Lean: not yet stated

When $r=0$, so that $f$ is analytic in a punctured disc $0<|z-c|<R$, the second sum converges for every $z\ne c$. This case is the one that matters for singularities, and it is used to sort them.

**Definition P5.8.30 (isolated singularities).** Let $f$ be analytic on $0<|z-c|<R$ with Laurent coefficients $a_n$. The point $c$ is a removable singularity if $a_n=0$ for all $n<0$. It is a pole of order $m\ge1$ if $a_{-m}\ne0$ and $a_n=0$ for all $n<-m$. It is an essential singularity if $a_n\ne0$ for infinitely many $n<0$. The sum $\sum_{n<0}a_n(z-c)^n$ is the principal part of $f$ at $c$.

**Example P5.8.31.** The function $\sin z/z=1-z^2/6+z^4/120-\cdots$ has a removable singularity at $0$: defining it to be $1$ at $0$ makes it analytic there. The function $1/(z^2(1-z))=z^{-2}+z^{-1}+1+z+\cdots$ has a pole of order $2$ at $0$, with principal part $z^{-2}+z^{-1}$.

**Example P5.8.32.** $e^{1/z}=\sum_{n\ge0}z^{-n}/n!$ has an essential singularity at $0$, and so does $\sin(1/z)=z^{-1}-z^{-3}/6+\cdots$. A pole of order $1$ is called simple: $\cot z=z^{-1}-z/3-z^3/45-\cdots$ has a simple pole at $0$.

The coefficient that integrals single out has a name.

**Definition P5.8.33 (residue).** If $c$ is an isolated singularity of $f$, the residue of $f$ at $c$ is $\operatorname{Res}_{z=c}f=a_{-1}$, the coefficient of $(z-c)^{-1}$ in the Laurent expansion about $c$. By the theorem, $\operatorname{Res}_{z=c}f=\frac1{2\pi i}\oint_{C(c,\rho)}f(z)\,dz$ for every small $\rho>0$.

**Example P5.8.34.** $\cos z/z^3=z^{-3}-\frac12z^{-1}+\frac1{24}z-\cdots$ has the residue $-\frac12$ at $0$, and $e^{1/z}$ has the residue $1$ at $0$, the coefficient of $z^{-1}$ in $\sum z^{-n}/n!$.

**Example P5.8.35.** The residue depends on the singularity and not on the function alone: $1/(z-1)$ has the residue $1$ at $z=1$ and the function $1/(z-1)$ is analytic at $z=0$, so its residue there is $0$ (the Laurent series at $0$ is the Taylor series $-\sum z^n$ and has no $z^{-1}$ term).

For poles one does not have to expand a series, as the next statement shows.

**Proposition P5.8.36 (computing residues).** Let $c$ be a pole of $f$ of order at most $m$, so that $f(z)=h(z)/(z-c)^m$ with $h$ analytic near $c$. Then
$$\operatorname{Res}_{z=c}f=\frac{h^{(m-1)}(c)}{(m-1)!}.$$
In particular, a simple pole has $\operatorname{Res}_{z=c}f=\lim_{z\to c}(z-c)f(z)$, and if $f=p/q$ with $p,q$ analytic near $c$, $q(c)=0$ and $q'(c)\ne0$, then $\operatorname{Res}_{z=c}f=p(c)/q'(c)$.

Node: none · Lean: not yet stated

**Example P5.8.37.** For $f=1/(z^2+1)^2$ at $c=i$ take $m=2$ and $h(z)=(z+i)^{-2}$. Then $h'(z)=-2(z+i)^{-3}$ and $\operatorname{Res}_{z=i}f=-2/(2i)^3=-2/(-8i)=\frac1{4i}=-\frac i4$.

**Example P5.8.38.** For $f=\pi\cot\pi z$ at an integer $n$, $p=\pi\cos\pi z$ and $q=\sin\pi z$, so $q'(n)=\pi\cos\pi n=p(n)\ne0$ and the residue is $p(n)/q'(n)=1$. All the poles of $\pi\cot\pi z$ are simple, at the integers, with residue $1$.

The Laurent expansion tells what a contour integral over a circle collects.

**Theorem P5.8.39 (the residue theorem for a circle).** Let $f$ be analytic on an open set $U\supseteq\{|z-c|\le R\}$ except at finitely many points $z_1,\dots,z_k$ with $|z_j-c|<R$, each an isolated singularity of $f$. Then
$$\frac1{2\pi i}\oint_{C(c,R)}f(z)\,dz=\sum_{j=1}^k\operatorname{Res}_{z=z_j}f.$$

Node: none · Lean: not yet stated

The idea is to subtract from $f$ its principal parts: what is left has no singularities, and the principal parts can be integrated one term at a time, which the lemma of Section 8.1 does.

**Example P5.8.40.** For $f(z)=e^z/(z^2(z-1))$ and $R=2$ the singularities are $0$ (a double pole) and $1$ (a simple pole). At $1$ the residue is $e^1/1^2=e$. At $0$ take $h=e^z/(z-1)$, with $h'=\bigl(e^z(z-1)-e^z\bigr)/(z-1)^2$, so the residue is $h'(0)=-2$. Hence $\oint_{C(0,2)}f\,dz=2\pi i(e-2)=4.5131\,i$.

**Example P5.8.41.** $\tan z=\sin z/\cos z$ has simple poles where $\cos z=0$, with residues $\sin z/(-\sin z)=-1$. On $C(0,3)$ the circle encloses $\pm\pi/2=\pm1.571$ but not $\pm3\pi/2=\pm4.712$, so $\oint_{C(0,3)}\tan z\,dz=2\pi i(-1-1)=-4\pi i$.

Two applications show what the theorem is for: it evaluates real integrals of rational functions of $\cos\theta$ and $\sin\theta$, and it sums series.

**Theorem P5.8.42 (trigonometric integrals).** Let $F$ be a rational function of one variable that has no pole on the circle $|z|=1$. Then
$$\int_0^{2\pi}F(e^{i\theta})\,d\theta = 2\pi\sum_{|\rho|<1}\operatorname{Res}_{z=\rho}\frac{F(z)}z,$$
the sum being over the poles of $F(z)/z$ in the open unit disc, including $z=0$ if it is a pole. In particular, for real $a>|b|>0$,
$$\int_0^{2\pi}\frac{d\theta}{a+b\cos\theta}=\frac{2\pi}{\sqrt{a^2-b^2}},\qquad\int_0^{2\pi}\frac{d\theta}{(a+b\cos\theta)^2}=\frac{2\pi a}{(a^2-b^2)^{3/2}}.$$

Node: none · Lean: not yet stated

**Example P5.8.43.** With $a=2$, $b=1$ the first integral is $2\pi/\sqrt3=3.6276$ and the second is $4\pi/3^{3/2}=2.4184$. The first says that $\frac1{2\pi}\int_0^{2\pi}d\theta/(2+\cos\theta)=1/\sqrt3$, the average of $1/(2+\cos\theta)$ is $0.577$, a little more than the value $\frac12$ at $\cos\theta=0$, as it should be because the reciprocal is convex.

**Example P5.8.44.** For $a=3$, $b=1$ the second integral is $6\pi/8^{3/2}=0.8330$. The integrals have meaning for $a=|b|$ as well, but diverge there, and the formula shows the divergence: $1/\sqrt{a^2-b^2}\to\infty$.

Residues also sum series. The summands $1/(n^2+a^2)$ are the residues of a function with poles at the integers, and the contour integral over a large circle goes to $0$.

**Theorem P5.8.45 (a partial fraction sum).** For real $a>0$,
$$\sum_{n=-\infty}^{\infty}\frac1{n^2+a^2}=\frac{\pi}a\coth\pi a.$$

Node: none · Lean: not yet stated

**Example P5.8.46.** For $a=1$ the sum is $\pi\coth\pi=3.153348$. Taking the terms with $|n|\le10$ gives $2.963586$; the tail is $2\sum_{n>10}1/(n^2+1)\approx 2/10.5=0.19$, which accounts for the difference.

**Example P5.8.47.** Let $a\to0$. The sum over $n\ne0$ is $\frac\pi a\coth\pi a-\frac1{a^2}$, and the expansion $\coth x=\frac1x+\frac x3-\cdots$ turns this into $\frac{\pi^2}3+O(a^2)$. The sum over $n\ne0$ converges uniformly for $0\le a\le1$, so the limit can be taken termwise: $2\sum_{n\ge1}1/n^2=\pi^2/3$, that is $\zeta(2)=\pi^2/6$.

Circles suffice for the coefficients of Section 8.3, but the later chapters integrate along other closed paths: the boundary of a rectangle when Chapter 11 moves a vertical line of integration past the poles of a Mellin transform, and a segment of the real axis closed by a half circle when a real integral over the whole line is wanted. The residue theorem holds for such paths as well, once each residue is weighted by the number of times the path goes round its pole, and that number is itself an integral.

**Definition P5.8.48 (winding number).** Let $\gamma$ be a closed path and $a$ a point not on $\gamma$. The winding number of $\gamma$ about $a$ is
$$n(\gamma,a)=\frac1{2\pi i}\oint_\gamma\frac{dz}{z-a}.$$

Node: none · Lean: not yet stated

**Example P5.8.49.** By Lemma P5.8.2, the circle $C(c,R)$ has $n(C(c,R),a)=1$ for $|a-c|<R$ and $n(C(c,R),a)=0$ for $|a-c|>R$. The integral cannot see the centre: only on which side of the circle the point lies.

**Example P5.8.50.** The circle run twice, $c+Re^{it}$ for $0\le t\le4\pi$, is the circle followed by itself, so by item 3 of Theorem P5.7.70 it has winding number $2$ about every point inside. The circle run clockwise is the reverse path and has winding number $-1$ inside, by item 2. So the number counts turns with their direction, and it can be any integer.

For the paths that occur in practice, the winding number can be read off from one ray. If some ray from $a$ misses the path, the path does not go round $a$; if the ray to the left of $a$ is crossed exactly once, downward, the path goes round $a$ once counterclockwise.

**Lemma P5.8.51 (reading a winding number).** Let $\gamma:[\alpha,\beta]\to\mathbb C$ be a closed path and $a$ a point not on $\gamma$.

1. If $\gamma$ does not meet some ray $\{a+te^{i\phi}:t\ge0\}$, then $n(\gamma,a)=0$.
2. If $\gamma(t)$ lies on the ray $\{a-s:s>0\}$ for exactly one $t=t_0$, with $\alpha<t_0<\beta$, and $\gamma$ has a continuous derivative near $t_0$ with $\operatorname{Im}\gamma'(t_0)<0$, then $n(\gamma,a)=1$.

Node: none · Lean: not yet stated

The two cases settle the paths of this chapter. For the boundary of a rectangle, run counterclockwise, a point inside sees its left ray cross the left side once, where the path runs downward, so the winding number is $1$; a point outside has a horizontal or a vertical ray that misses the rectangle, so the winding number is $0$. The same reading works for the segment $[-R,R]$ followed by the upper half circle $Re^{it}$, $0\le t\le\pi$: a point of the open half disc sees its left ray cross the half circle once at an angle $t$ in $(\frac\pi2,\pi)$, where $\operatorname{Im}\gamma'(t)=R\cos t<0$, a point below the real axis has a downward ray that misses the path, and a point with $|a|>R$ has the ray pointing away from $0$, along which $|z|>R$.

**Theorem P5.8.52 (the residue theorem for a convex set).** Let $U$ be a convex open set, let $f$ be analytic on $U$ except at finitely many points $z_1,\dots,z_k$, each an isolated singularity of $f$, and let $\gamma$ be a closed path in $U$ that passes through none of the $z_j$. Then
$$\frac1{2\pi i}\oint_\gamma f(z)\,dz=\sum_{j=1}^kn(\gamma,z_j)\operatorname{Res}_{z=z_j}f.$$

Node: none · Lean: `Complex.integral_boundary_rect_eq_zero_of_differentiableOn` (the case without singularities, for a rectangle), from Mathlib

For a circle the winding numbers are $1$ and $0$, and the theorem gives back the residue theorem for a circle, up to the fact that a disc slightly larger than the closed disc is the convex set. For a rectangle the convex set is found in the same way: an open set that contains a closed rectangle contains a slightly larger open rectangle, because the closed rectangle is compact, and an open rectangle is convex.

**Example P5.8.53 (a real integral by a half circle).** To find $\int_{-\infty}^\infty dx/(1+x^2)^2$, integrate $f(z)=1/(z^2+1)^2$ around the segment $[-R,R]$ followed by the upper half circle, with $R>1$. Only the pole $i$ lies inside, with winding number $1$, and its residue is $-\frac i4$ by Example P5.8.37. So the integral around the path is $2\pi i\cdot(-\frac i4)=\frac\pi2$ for every $R>1$. On the half circle $|z^2+1|\ge R^2-1$, so its contribution is at most $\pi R/(R^2-1)^2$, which tends to $0$. Letting $R\to\infty$ leaves $\int_{-\infty}^\infty dx/(1+x^2)^2=\frac\pi2=1.5708$. The half circle is chosen because the integrand is small on it; the real segment carries the integral that is wanted, and the residue theorem supplies its value.

**Example P5.8.54 (the reflection formula by a rectangle).** Let $0<a<1$ and $I=\int_{-\infty}^\infty e^{ax}/(1+e^x)\,dx$, which converges because the integrand is below $e^{ax}$ for $x<0$ and below $e^{(a-1)x}$ for $x>0$. A half circle is useless here, since $e^{az}/(1+e^z)$ is not small on it, but the integrand repeats itself on the line $\operatorname{Im}z=2\pi$: $f(z)=e^{az}/(1+e^z)$ has $f(x+2\pi i)=e^{2\pi ia}f(x)$. So integrate around the rectangle with corners $-X$, $X$, $X+2\pi i$, $-X+2\pi i$. The poles of $f$ are the points $(2k+1)\pi i$, and only $\pi i$ lies in the open rectangle $(-X-1,X+1)\times(-1,2\pi+1)$, which is convex. The residue at $\pi i$ is $e^{a\pi i}/e^{\pi i}=-e^{\pi ia}$, by Proposition P5.8.36 with $q=1+e^z$. The top side, run from right to left, gives $-e^{2\pi ia}\int_{-X}^Xf(x)\,dx$. On the right side $|f|\le e^{aX}/(e^X-1)$ and on the left side $|f|\le e^{-aX}/(1-e^{-X})$, both tending to $0$, and each side has length $2\pi$. Letting $X\to\infty$ gives $(1-e^{2\pi ia})I=-2\pi ie^{\pi ia}$, and since $1-e^{2\pi ia}=-e^{\pi ia}\cdot2i\sin\pi a$,
$$\int_{-\infty}^\infty\frac{e^{ax}}{1+e^x}\,dx=\frac\pi{\sin\pi a}.$$
For $a=\frac12$ both sides are $\pi$. The substitution $u=e^x$ turns the left side into $\int_0^\infty u^{a-1}/(1+u)\,du=B(a,1-a)=\Gamma(a)\Gamma(1-a)$ by Theorem P5.4.16, so this is a second proof of the reflection formula, Theorem P5.4.22, and the first instance of the strip and the shifted line that Mellin transforms use.

### Proof

*Proof of the lemma on circles.* Put $J(\rho)=\oint_{C(c,\rho)}h\,dz=i\rho\int_0^{2\pi}h(c+\rho e^{i\theta})e^{i\theta}\,d\theta$. The derivative $h'$ is analytic, hence continuous, so the integrand has continuous partial derivatives in $\rho$ and $\theta$ and one may differentiate under the integral sign. With $z=c+\rho e^{i\theta}$,
$$J'(\rho)=i\int_0^{2\pi}\bigl(h(z)e^{i\theta}+\rho\,h'(z)e^{2i\theta}\bigr)\,d\theta.$$
By the chain rule $\dfrac{d}{d\theta}\bigl(h(z)e^{i\theta}\bigr)=h'(z)\,i\rho e^{i\theta}\cdot e^{i\theta}+h(z)\,ie^{i\theta}$, which is exactly the integrand of $J'$. So $J'(\rho)=\bigl[h(z)e^{i\theta}\bigr]_{\theta=0}^{\theta=2\pi}=0$ because the bracket is periodic in $\theta$. A function with derivative $0$ on an interval is constant. $\square$

*Proof of the Laurent expansion.* Because $f(z)(z-c)^{-n-1}$ is analytic on $A$, the lemma shows that $a_n$ does not depend on $\rho$.

Fix $w\in A$ and choose $r<\rho_1<|w-c|<\rho_2<R$. The function $g(z)=\bigl(f(z)-f(w)\bigr)/(z-w)$, with $g(w)=f'(w)$, is analytic on $A$: away from $w$ it is a quotient, and near $w$ the Taylor expansion of $f$ at $w$ gives $f(z)-f(w)=(z-w)\sum_{j\ge1}b_j(z-w)^{j-1}$, so $g$ equals a power series about $w$. By the lemma $\oint_{C(c,\rho_2)}g\,dz=\oint_{C(c,\rho_1)}g\,dz$. Using $\oint_{C(c,\rho_2)}dz/(z-w)=2\pi i$ (the point $w$ is inside) and $\oint_{C(c,\rho_1)}dz/(z-w)=0$ (outside), this reads
$$2\pi i\,f(w)=\oint_{C(c,\rho_2)}\frac{f(z)}{z-w}\,dz-\oint_{C(c,\rho_1)}\frac{f(z)}{z-w}\,dz.$$
On the outer circle $|w-c|/|z-c|<1$ and $\frac1{z-w}=\sum_{k\ge0}\frac{(w-c)^k}{(z-c)^{k+1}}$, uniformly. On the inner circle $|z-c|/|w-c|<1$ and $-\frac1{z-w}=\sum_{k\ge0}\frac{(z-c)^k}{(w-c)^{k+1}}$, uniformly. Integrating termwise,
$$f(w)=\sum_{k\ge0}(w-c)^k\frac1{2\pi i}\oint_{C(c,\rho_2)}\frac{f(z)}{(z-c)^{k+1}}dz+\sum_{k\ge0}(w-c)^{-k-1}\frac1{2\pi i}\oint_{C(c,\rho_1)}f(z)(z-c)^kdz.$$
The first coefficient is $a_k$, and the second is $a_{-k-1}$, since $(z-c)^{-(-k-1)-1}=(z-c)^k$. This is the expansion.

The first series is a power series in $w-c$ that converges at every $w$ with $r<|w-c|<R$. A power series that converges at a point converges absolutely at every point nearer the centre, so its radius of convergence is at least $R$ and it converges uniformly on $|z-c|\le\rho<R$. The second series is a power series in $u=1/(w-c)$ that converges for $1/R<|u|<1/r$, and by the same argument it converges for $|u|<1/r$, that is $|w-c|>r$, uniformly for $|w-c|\ge\rho>r$.

For uniqueness, suppose that $f=\sum_nb_n(z-c)^n$ on $C(c,\rho)$ with uniform convergence. Multiply by $(z-c)^{-m-1}/(2\pi i)$ and integrate termwise. By the lemma of Section 8.1 only the term with $n=m$ survives and gives $b_m$, so $b_m=a_m$. $\square$

*Proof of the proposition on residues.* The function $h$ has a Taylor series $h(z)=\sum_{k\ge0}h_k(z-c)^k$ with $h_k=h^{(k)}(c)/k!$ and $f(z)=\sum_{k\ge0}h_k(z-c)^{k-m}$. The coefficient of $(z-c)^{-1}$ is the one with $k=m-1$, so it is $h^{(m-1)}(c)/(m-1)!$. For a simple pole $m=1$ and $h(c)=\lim(z-c)f(z)$. For $f=p/q$ with $q(c)=0$, write $q(z)=(z-c)q_1(z)$ where $q_1$ is analytic and $q_1(c)=q'(c)$ (by the theorem on zeros of Section 8.1). Then $f=(p/q_1)/(z-c)$ and the residue is $p(c)/q_1(c)=p(c)/q'(c)$. $\square$

*Proof of the residue theorem.* Let $P_j(z)=\sum_{n<0}a^{(j)}_n(z-z_j)^n$ be the principal part of $f$ at $z_j$. By the Laurent theorem with $r=0$, $P_j$ is a power series in $u=1/(z-z_j)$ that converges for all $z\ne z_j$, hence for all $u$, so $P_j$ is analytic on $\mathbb C\setminus\{z_j\}$, and the series converges uniformly on $|u|\le K$ for every $K$. Put $h=f-P_1-\dots-P_k$ on $U$ minus the points $z_j$. Near $z_j$,
$$h(z)=\sum_{n\ge0}a^{(j)}_n(z-z_j)^n-\sum_{i\ne j}P_i(z),$$
which is analytic in a whole neighbourhood of $z_j$. So $h$ extends to a function analytic on $U$, and in particular on a disc $|z-c|<R'$ with $R'>R$ (the closed disc is compact in $U$). Cauchy's theorem for a disc, Theorem P5.7.85, gives $\oint_{C(c,R)}h\,dz=0$, so
$$\oint_{C(c,R)}f\,dz=\sum_{j=1}^k\oint_{C(c,R)}P_j\,dz.$$
On $C(c,R)$ one has $|z-z_j|\ge\delta_j>0$, since $z_j$ is inside, so $|u|\le1/\delta_j$ and the series of $P_j$ converges uniformly on the circle. Integrate termwise. For $l\ge2$ the function $(z-z_j)^{-l}$ has the primitive $(z-z_j)^{1-l}/(1-l)$ on $\mathbb C\setminus\{z_j\}$, so its integral around the closed circle is $0$ by Theorem P5.7.79. For $l=1$ the integral is $2\pi i$, by Lemma P5.8.2. So $\oint_{C(c,R)}P_j\,dz=2\pi i\,a^{(j)}_{-1}$. $\square$

*Proof of the trigonometric integral.* On the circle $z=e^{i\theta}$ and $dz=iz\,d\theta$, so $\int_0^{2\pi}F(e^{i\theta})\,d\theta=\oint_{C(0,1)}\frac{F(z)}{iz}\,dz$. The function $F(z)/z$ is rational, so analytic except at its finitely many poles, none on the circle, and the residue theorem gives $\frac1i\cdot2\pi i\sum\operatorname{Res}=2\pi\sum\operatorname{Res}$.

For $F(z)=\bigl(a+\frac b2(z+z^{-1})\bigr)^{-1}$ one finds $F(z)/z=2/(bz^2+2az+b)=2/\bigl(b(z-z_+)(z-z_-)\bigr)$ with $z_\pm=(-a\pm\sqrt D)/b$ and $D=a^2-b^2>0$. The roots are real, distinct, with product $1$, and $|z_+|=(a-\sqrt D)/|b|<1$ because $a-\sqrt D<|b|$ (this is $a-|b|<\sqrt D$, that is $\sqrt{a-|b|}<\sqrt{a+|b|}$); hence $z_+$ is inside the unit circle and $z_-$ outside. The residue at $z_+$ is $2/\bigl(b(z_+-z_-)\bigr)=2/(2\sqrt D)=1/\sqrt D$, because $z_+-z_-=2\sqrt D/b$. Hence the integral is $2\pi/\sqrt D$.

For the square put $F=\bigl(a+\frac b2(z+z^{-1})\bigr)^{-2}$, so $F(z)/z=4z/\bigl(b^2(z-z_+)^2(z-z_-)^2\bigr)$, a double pole at $z_+$ with $h(z)=4z/\bigl(b^2(z-z_-)^2\bigr)$ and
$$h'(z_+)=\frac4{b^2}\cdot\frac{(z_+-z_-)-2z_+}{(z_+-z_-)^3}=\frac4{b^2}\cdot\frac{-(z_++z_-)}{(z_+-z_-)^3}=\frac4{b^2}\cdot\frac{2a/b}{8D^{3/2}/b^3}=\frac a{D^{3/2}},$$
using $z_++z_-=-2a/b$. So the integral is $2\pi a/D^{3/2}$. $\square$

*Proof of the sum.* The proof compares the sum over $|n|\le N$ with a circle of radius $N+\frac12$, where $\pi\cot\pi z$ is bounded. First the bound: for $z=x+iy$, $|\cot\pi z|^2=(\cos^2\pi x+\sinh^2\pi y)/(\sin^2\pi x+\sinh^2\pi y)$. If $|y|\ge\frac12$ the ratio is at most $1+1/\sinh^2(\pi/2)=1.189$. If $|y|<\frac12$ and $|z|=N+\frac12$ with $N\ge1$, then $\bigl||x|-(N+\frac12)\bigr|=y^2/(|x|+N+\frac12)\le\frac14\cdot\frac1{2.9}<\frac18$, so $|\sin\pi x|=\cos(\pi\delta)$ with $\delta=|x|-N-\frac12$ and $|\delta|<\frac18$, which gives $|\sin\pi x|\ge\cos\frac\pi8>0.92$. Then $\sin^2\pi x>\cos^2\pi x$, and the ratio is at most $1$. So $|\cot\pi z|\le1.1$ on every circle $|z|=N+\frac12$.

Let $f(z)=\pi\cot(\pi z)/(z^2+a^2)$. Its poles are at the integers (simple, residue $1/(n^2+a^2)$, by the example of the proposition) and at $\pm ia$ (simple, since $\cot\pi z$ is analytic there when $a>0$ is real, and $\pm ia$ is not an integer). At $z=ia$, $\cot(i\pi a)=-i\coth\pi a$, and the residue is $\pi(-i\coth\pi a)/(2ia)=-\frac{\pi}{2a}\coth\pi a$; at $-ia$ one gets the same value. For $N>a$ the residue theorem on $C(0,N+\frac12)$ gives
$$\frac1{2\pi i}\oint_{C(0,N+1/2)}f\,dz=\sum_{|n|\le N}\frac1{n^2+a^2}-\frac\pi a\coth\pi a.$$
On the circle $|z^2+a^2|\ge(N+\frac12)^2-a^2$, so the integral is at most $\frac1{2\pi}\cdot2\pi(N+\frac12)\cdot\frac{1.1\pi}{(N+1/2)^2-a^2}\to0$ as $N\to\infty$. $\square$

For the second example of the sum, the limit is taken termwise because $0\le1/(n^2+a^2)\le1/n^2$ for $n\ne0$, so the series converges uniformly on $[0,1]$ by the Weierstrass test, and the sum over $n\ne0$ is continuous at $a=0$.

*Proof of the lemma on reading a winding number.* Both parts find a primitive of $1/(z-a)$ near the path, from the principal logarithm, which is analytic off the ray $(-\infty,0]$ with derivative $1/z$ (Theorem P5.7.59, item 2).

For part 1, put $F(z)=\operatorname{Log}\bigl(-e^{-i\phi}(z-a)\bigr)$. The number $-e^{-i\phi}(z-a)$ lies on $(-\infty,0]$ exactly when $z-a=te^{i\phi}$ with $t\ge0$, that is when $z$ is on the ray. So $F$ is analytic on the complement of the ray, an open set that contains $\gamma$, and by the chain rule $F'(z)=-e^{-i\phi}/\bigl(-e^{-i\phi}(z-a)\bigr)=1/(z-a)$. Theorem P5.7.79 gives $\oint_\gamma dz/(z-a)=0$.

For part 2, $F(z)=\operatorname{Log}(z-a)$ is a primitive of $1/(z-a)$ off the ray $L=\{a-s:s\ge0\}$, and $\gamma$ meets $L$ only at $t_0$. Let $\varepsilon>0$ be small. The two pieces of $\gamma$ on $[\alpha,t_0-\varepsilon]$ and on $[t_0+\varepsilon,\beta]$ avoid $L$, so by Theorem P5.7.79 their integrals add up to
$$F(\gamma(t_0-\varepsilon))-F(\gamma(\alpha))+F(\gamma(\beta))-F(\gamma(t_0+\varepsilon))=F(\gamma(t_0-\varepsilon))-F(\gamma(t_0+\varepsilon)),$$
because $\gamma(\alpha)=\gamma(\beta)$. Write $\gamma(t_0)=a-s_0$ with $s_0>0$. Since $\operatorname{Im}\gamma'<0$ near $t_0$, the mean value theorem applied to $\operatorname{Im}\gamma$ shows that $\operatorname{Im}\gamma(t_0-\varepsilon)>\operatorname{Im}a>\operatorname{Im}\gamma(t_0+\varepsilon)$: just before $t_0$ the point $\gamma(t)-a$ is in the upper half plane, just after it is in the lower one. As $\varepsilon\to0$ both points tend to $-s_0$, so $\ln|\gamma(t_0\mp\varepsilon)-a|\to\ln s_0$, while by Theorem P5.7.14 the argument tends to $\pi$ from above and to $-\pi$ from below. The difference therefore tends to $(\ln s_0+i\pi)-(\ln s_0-i\pi)=2\pi i$. The remaining piece, on $[t_0-\varepsilon,t_0+\varepsilon]$, has an integrand bounded by $\max|\gamma'|/\min|\gamma-a|$, so its integral is $O(\varepsilon)$. Letting $\varepsilon\to0$ gives $\oint_\gamma dz/(z-a)=2\pi i$, that is $n(\gamma,a)=1$. $\square$

*Proof of the residue theorem for a convex set.* The proof has the shape of the one for a circle: subtract the principal parts, show that what remains integrates to $0$, and integrate the principal parts term by term. Only the middle step needs more than a disc.

Let $P_j$ be the principal part of $f$ at $z_j$ and $h=f-P_1-\dots-P_k$. As in the proof for a circle, $h$ extends to a function analytic on all of $U$. Fix $z_0\in U$ and put $H(z)=\int_{[z_0,z]}h\,dw$, which makes sense because $U$ is convex and so contains the segment $[z_0,z]$. For $z$ and $z+\Delta$ in $U$ the closed triangle with corners $z_0$, $z$, $z+\Delta$ lies in $U$, again by convexity, and Goursat's theorem, Theorem P5.7.82, gives $H(z+\Delta)-H(z)=\int_{[z,z+\Delta]}h\,dw$. Since $h$ is continuous at $z$,
$$\Bigl|\frac{H(z+\Delta)-H(z)}\Delta-h(z)\Bigr|=\Bigl|\frac1\Delta\int_{[z,z+\Delta]}\bigl(h(w)-h(z)\bigr)\,dw\Bigr|\le\max_{w\in[z,z+\Delta]}|h(w)-h(z)|\to0,$$
by the estimate of Theorem P5.7.73. So $H'=h$ on $U$, and $\oint_\gamma h\,dz=0$ by Theorem P5.7.79. This is the proof of Theorem P5.7.85, which uses of the disc only that it is convex.

It remains to integrate $P_j$ along $\gamma$. The path is compact and misses $z_j$, so $|z-z_j|\ge\delta_j>0$ on it, and the series of $P_j$ in $u=1/(z-z_j)$ converges uniformly on the path. Integrate termwise. For $l\ge2$ the term $(z-z_j)^{-l}$ has a primitive on $\mathbb C\setminus\{z_j\}$, so it contributes $0$ by Theorem P5.7.79. The term $a^{(j)}_{-1}(z-z_j)^{-1}$ contributes $2\pi i\,n(\gamma,z_j)\,a^{(j)}_{-1}$, by the definition of the winding number. Adding over $j$ gives the theorem. $\square$

### Examples

**Example P5.8.55 (the Poisson kernel).** For real $p$ with $|p|\ne1$ put $F(z)=1/\bigl(1-p(z+z^{-1})+p^2\bigr)$. Then $1-2p\cos\theta+p^2=|1-pe^{i\theta}|^2$, and $\int_0^{2\pi}d\theta/(1-2p\cos\theta+p^2)=2\pi/|1-p^2|$. The theorem on trigonometric integrals applies to $F(z)/z=-1/\bigl(p(z-p)(z-1/p)\bigr)$, which has the poles $p$ and $1/p$. For $|p|<1$ only $p$ is inside, with the residue $-1/\bigl(p(p-1/p)\bigr)=1/(1-p^2)$, so the integral is $2\pi/(1-p^2)$; for $|p|>1$ only $1/p$ is inside, with the residue $-1/\bigl(p(1/p-p)\bigr)=1/(p^2-1)$. For $p=\frac12$ the integral is $8.3776$ and for $p=2$ it is $2.0944$; the second is $\frac14$ of the first, since $1-2p\cos\theta+p^2$ at $2$ is $4$ times its value at $\frac12$. The value for $|p|<1$ can also be seen without residues: $(1-p^2)/(1-2p\cos\theta+p^2)=\sum_np^{|n|}e^{in\theta}$, a uniformly convergent series whose mean value over a period is its constant term $1$.

**Example P5.8.56 (counting zeros by an integral).** For a function $f$ analytic near the closed disc with no zero on the circle, the quotient $f'/f$ has a simple pole at each zero, with residue the order of the zero (by $f=(z-c)^mg$, $f'/f=m/(z-c)+g'/g$). Hence $\frac1{2\pi i}\oint f'/f\,dz$ counts the zeros inside with multiplicity. For $f=z^3-1$ on $C(0,2)$ the integral $\frac1{2\pi i}\oint3z^2/(z^3-1)\,dz$ equals the three zeros $1,e^{\pm2\pi i/3}$; for $f=\sin z$ on $C(0,7)$ the integrand is $\cot z$ and the integral is $5$, counting $0,\pm\pi,\pm2\pi$ (the next zeros, $\pm3\pi=\pm9.42$, are outside). Both counts are whole numbers, as they must be, so a numerical value of the integral that is correct to within $\frac12$ already gives the count exactly.

### Exercises

Exercises 1 to 3 are drill: classify, compute a residue, and find an integral. Exercises 4 to 7 evaluate real integrals and sums by the two theorems of the section, and Exercise 8 gets a value of the zeta function by the method of the sum. Exercises 9 to 11 test the theory behind the computations: the counting of zeros, the removable singularity theorem, and partial fractions, which Section 8.3 needs. Exercise 12 closes a real integral with a half circle, where the choice between $\cos z$ and $e^{iz}$ decides whether the half circle can be neglected.

1. [10] For each of $\dfrac{\sin z}z$, $\dfrac1{z^2(1-z)}$, $e^{1/z}$ and $\dfrac{1-\cos z}{z^4}$ say what kind of singularity there is at $z=0$ and find the residue.
2. [M15] Find $\operatorname{Res}_{z=i}\dfrac1{(z^2+1)^2}$ and $\operatorname{Res}_{z=-i}\dfrac1{(z^2+1)^2}$, and deduce the integral of $1/(z^2+1)^2$ over $C(0,2)$.
3. [M18] Find the residue of $1/(z^2\sin z)$ at $z=0$.
4. [M20] Evaluate $\displaystyle\int_0^{2\pi}\frac{\cos2\theta}{5-4\cos\theta}\,d\theta$.
5. [M22] For real $p$ with $|p|<1$ evaluate $\int_0^{2\pi}\dfrac{\cos n\theta}{1-2p\cos\theta+p^2}\,d\theta$ for $n\ge0$.
6. [M18] Prove that $\frac1{2\pi}\int_0^{2\pi}e^{\cos\theta}\cos(\sin\theta-n\theta)\,d\theta=\frac1{n!}$ for $n\ge0$.
7. [M24] Prove that $\sum_{n=-\infty}^\infty\dfrac{(-1)^n}{n^2+a^2}=\dfrac\pi{a\sinh\pi a}$ for real $a>0$, using $\pi/\sin\pi z$ in place of $\pi\cot\pi z$, and check it for $a=1$.
8. [M24] Apply the method of the sum to $\pi\cot(\pi z)/z^4$ and prove $\zeta(4)=\pi^4/90$.
9. [M25] Prove that if $f$ is analytic on a neighbourhood of the closed disc $|z-c|\le R$ and has no zero on the circle, then $\frac1{2\pi i}\oint_{C(c,R)}f'/f\,dz$ is the number of zeros inside, counted with their orders. Use it to count the zeros of $\cos z$ in $|z|<10$.
10. [M25] Prove Riemann's theorem: an isolated singularity at which $f$ is bounded is removable. Prove also that if $|f(z)|\to\infty$ as $z\to c$, the singularity is a pole.
11. [M24] Let $f=p/q$ with polynomials $p,q$, $\deg p<\deg q$, and let $q$ have only simple roots $\rho_1,\dots,\rho_d$. Apply the residue theorem to $f(w)/(w-z)$ on a large circle to prove that $f(z)=\sum_j\dfrac{p(\rho_j)}{q'(\rho_j)}\cdot\dfrac1{z-\rho_j}$.
12. [M22] Prove that $\displaystyle\int_{-\infty}^\infty\frac{\cos x}{1+x^2}\,dx=\frac\pi e$ by integrating $e^{iz}/(1+z^2)$ around a half circle, and explain why $\cos z/(1+z^2)$ would not do.

### Lean

Mathlib has the circle integral of a power of $z-w$ (`circleIntegral.integral_sub_zpow_of_ne` for exponents other than $-1$ and `circleIntegral.integral_sub_inv_of_mem_ball` for exponent $-1$), Cauchy's theorem for a disc, and meromorphic functions with the order of a zero or pole (`MeromorphicAt`, `meromorphicOrderAt`). It also has the invariance of a circle integral under a change of radius in an annulus (`Complex.circleIntegral_eq_of_differentiable_on_annulus_off_countable`, the lemma on circles about one centre) and Cauchy's theorem for the boundary of a rectangle (`Complex.integral_boundary_rect_eq_zero_of_differentiableOn`), the case of the residue theorem for a convex set with no singularity that the rectangle of Chapter 11 uses. It has no Laurent expansion about an isolated singularity, no residue, no winding number and no residue theorem in the form above, so the other theorems of this section are stated here without a Lean name. The facts used by their proofs, from Section 8.1, are in Mathlib. A reader who wants to check one of these sums or integrals in Lean would have to begin with the Laurent series and the residue theorem, which are not yet stated.

### Notes and history

The expansion in a ring is due to Laurent, who presented it in 1843, and Weierstrass found it independently; the word residue and the theorem for contours go back to Cauchy in the 1820s. The evaluation of $\sum1/(n^2+a^2)$ by an integral of $\pi\cot\pi z$ over a large circle is the contour-integral proof of the values $\zeta(2k)$, which Euler had found in 1735 from the product for the sine.
