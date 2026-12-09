---
title: Coefficients of generating functions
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
## Coefficients of generating functions

### Statement

By Section 8.1 the coefficient of $z^n$ in a function $f$ analytic at $0$ is
$$a_n=[z^n]f=\frac1{2\pi i}\oint_{C(0,\rho)}\frac{f(z)}{z^{n+1}}\,dz$$
for every circle inside the disc of convergence. This section turns the formula into estimates and into exact answers. The circle can be enlarged past singularities of $f$, and each singularity that is crossed contributes a residue, so the coefficients of $f$ are a sum of contributions of its poles, one for each pole, plus a remainder that is small if the circle is large. The nearest pole to $0$ gives the largest contribution.

The first fact needs no integral. A power series with nonnegative coefficients has each coefficient bounded by the value of the function.

**Lemma P5.8.57 (nonnegative coefficients).** Let $f(z)=\sum a_nz^n$ with all $a_n\ge0$, and let $r>0$ be a point where the series converges. Then $a_n\le f(r)/r^n$ for every $n\ge0$.

Node: none · Lean: not yet stated

**Example P5.8.58.** For $f=(1+z)^{2n}$ one has $a_n=\binom{2n}n$ and $f(r)/r^n=(1+r)^{2n}/r^n$. Taking $r=1$ gives $\binom{2n}n\le4^n$, and this is the minimum over $r>0$ of the bound, since $(1+r)^2/r=r+2+1/r$ has its least value $4$ at $r=1$. The true size is $4^n/\sqrt{\pi n}$ by Stirling's formula of Chapter 4, so the bound has the right exponential growth and loses only the factor $\sqrt{\pi n}$.

**Example P5.8.59.** The Bell numbers $B_n$ satisfy $\sum B_nz^n/n!=\exp(e^z-1)$ (Theorem P3.4.16 and Example P3.4.34). Hence $B_n\le n!\,\exp(e^r-1)/r^n$ for each $r>0$. With $r=1$ this is $B_n\le e^{e-1}n!<5.6\,n!$, and with $r$ near the root of $re^r=n$ it gives the right order of growth for $\ln B_n$.

For the sharper statement the circle is enlarged. Let $f$ be analytic at $0$ and analytic on the disc $|z|<R_2$ except at finitely many poles $\rho_1,\dots,\rho_k$, none at $0$. Let $0<R_1<R_2$ be such that no pole lies on $|z|=R_1$, and let $M=\max_{|z|=R_1}|f(z)|$.

**Theorem P5.8.60 (coefficients from poles).** For all $n\ge0$
$$[z^n]f=-\sum_{|\rho_j|<R_1}\operatorname{Res}_{z=\rho_j}\frac{f(z)}{z^{n+1}}+E_n,\qquad|E_n|\le\frac M{R_1^n}.$$

Node: none · Lean: not yet stated

For a simple pole $\rho$ of $f$ the residue is $\operatorname{Res}_{\rho}(f)\,\rho^{-n-1}$, so such a pole contributes a term $-\operatorname{Res}_\rho(f)\rho^{-n-1}$, a geometric progression in $n$ with ratio $1/\rho$. A pole of order $m$ contributes $\rho^{-n}$ times a polynomial in $n$ of degree $m-1$.

If $f=P/Q$ is rational the circle can be enlarged without limit.

**Corollary P5.8.61 (rational functions).** Let $P$ and $Q$ be polynomials with $Q(0)\ne0$ and $\deg P<\deg Q$, and let $\rho_1,\dots,\rho_k$ be the distinct roots of $Q$. Then for every $n\ge0$
$$[z^n]\frac PQ=-\sum_{j=1}^k\operatorname{Res}_{z=\rho_j}\frac{P(z)}{Q(z)z^{n+1}}.$$
If $\deg P\ge\deg Q$ the same holds for $n>\deg P-\deg Q$, and in general $P/Q$ is a polynomial plus a quotient of this kind.

Node: none · Lean: not yet stated

When all roots are simple the right side is $-\sum_jP(\rho_j)/\bigl(Q'(\rho_j)\rho_j^{n+1}\bigr)$.

**Example P5.8.62 (Fibonacci numbers).** For $f=z/(1-z-z^2)$ the roots of $Q=1-z-z^2$ are $\rho_1=1/\varphi$ and $\rho_2=-\varphi$, where $\varphi=(1+\sqrt5)/2$, and $Q'(z)=-1-2z$, with $Q'(\rho_1)=-\sqrt5$ and $Q'(\rho_2)=\sqrt5$. The corollary gives $F_n=\varphi^n/\sqrt5-(-1/\varphi)^n/\sqrt5$, which is the formula of Binet. The second term has modulus below $1/2$ for $n\ge1$, so $F_n$ is the nearest integer to $\varphi^n/\sqrt5$.

**Example P5.8.63.** For $f=1/\bigl((1-2z)(1-z)^2\bigr)$ the pole at $z=\frac12$ is simple and the pole at $z=1$ is double. Near $\frac12$ one has $1-2z=-2(z-\frac12)$, so the residue of $fz^{-n-1}$ there is $\frac1{-2}\cdot4\cdot2^{n+1}=-2^{n+2}$. At $z=1$ the residue is the derivative at $1$ of $(1-2z)^{-1}z^{-n-1}$, which is $2+(n+1)=n+3$. The corollary gives $[z^n]f=2^{n+2}-n-3$, that is $1,4,11,26$ for $n=0,1,2,3$, the coefficients of the product of $1+2z+4z^2+\cdots$ and $1+2z+3z^2+\cdots$.

**Example P5.8.64 (partitions into parts 1, 2 and 3).** The number $p_3(n)$ of partitions of $n$ into parts of size at most $3$ has the generating function $1/\bigl((1-z)(1-z^2)(1-z^3)\bigr)$. It has a triple pole at $z=1$, a simple pole at $z=-1$ and simple poles at the two primitive cube roots of unity. The corollary gives
$$p_3(n)=\frac{(n+3)^2}{12}-\frac7{72}+\frac{(-1)^n}8+\frac29\cos\frac{2\pi n}3.$$
The triple pole supplies the quadratic polynomial, the pole at $-1$ supplies $(-1)^n/8$, and the cube roots of unity supply the term of period $3$. This formula agrees with the numbers $p_3(n)$ for every $n\le80$, and since the three non-polynomial parts add up to less than $\frac12$ in size, $p_3(n)$ is the integer nearest to $(n+3)^2/12$.

**Example P5.8.65 (derangements).** The function $f=e^{-z}/(1-z)$ has coefficients $D_n/n!$, where $D_n$ is the number of derangements of $n$ objects (Theorem P3.4.13). It has a single pole, at $z=1$, and $f(z)z^{-n-1}=-g(z)/(z-1)$ with $g(z)=e^{-z}z^{-n-1}$, so that the residue is $-g(1)=-e^{-1}$. The theorem with a circle of radius $R_1=R>1$ gives
$$\frac{D_n}{n!}=\frac1e+E_n,\qquad|E_n|\le\frac{e^R}{(R-1)R^n}.$$
The choice $R=n$ gives $|E_n|\le e^n/\bigl((n-1)n^n\bigr)$, which for $n=10$ is $2.4\times10^{-7}$. The true difference $D_{10}/10!-1/e$ is $2.3\times10^{-8}$, so the bound is correct and loses about a factor $10$.

The next result concerns a function whose poles are not all explicit. It gives the size of the coefficients from the nearest pole alone.

**Corollary P5.8.66 (dominant pole).** Let $f$ be analytic at $0$ and on $|z|<R_2$ except for finitely many poles, with exactly one pole $\rho$ of smallest modulus $r_1=|\rho|$, of order $m$, so that $f(z)=h(z)/(z-\rho)^m$ with $h$ analytic near $\rho$ and $h(\rho)\ne0$. Let $r_1<R_1<R_2$ be such that $f$ has no pole on $|z|=R_1$ and no pole $\rho'$ of modulus $|\rho'|<R_1$ other than $\rho$. Then
$$[z^n]f=(-1)^mh(\rho)\,\rho^{-n-m}\binom{n+m-1}{m-1}+O\bigl(n^{m-2}r_1^{-n}\bigr)+O\bigl(R_1^{-n}\bigr)\qquad(n\to\infty),$$
the first term being of the size $n^{m-1}r_1^{-n}$.

Node: none · Lean: not yet stated

The meaning is that the coefficients grow like $r_1^{-n}$ times a power of $n$, with an explicit constant, and a pole of order $m$ gives a power $n^{m-1}$. When the dominant pole is simple the corollary says $[z^n]f=-h(\rho)\rho^{-n-1}+O(R_1^{-n})$, with an exponentially smaller error.

**Example P5.8.67 (Fubini numbers).** The ordered set partitions of an $n$-set are counted by the Fubini numbers $a_n$, with $\sum a_nz^n/n!=1/(2-e^z)$ (Example P3.4.37). The poles of $f=1/(2-e^z)$ are the roots of $e^z=2$, namely $z=\ln2+2\pi ik$ for integer $k$. The nearest is $\rho=\ln2$, with $|\rho|=0.693$; the next are $\ln2\pm2\pi i$, of modulus $6.32$. Since $\frac d{dz}(2-e^z)=-e^z=-2$ at $\rho$, the pole is simple with residue $-\frac12$ for $f$. Take $R_1=6$. On $|z|=6$ write $z=x+iy$. If $e^x\ge\frac52$ or $e^x\le\frac32$ then $|2-e^z|\ge\bigl|\,|e^z|-2\bigr|\ge\frac12$. Otherwise $0.40<x<0.92$, so $5.92<|y|\le6$, which puts $y$ between $0.28$ and $0.37$ away from $\pm2\pi$ and gives $|\sin y|\ge0.27$. Since $|2-e^z|^2=(e^x-2\cos y)^2+4\sin^2y\ge4\sin^2y$, $|2-e^z|\ge0.54$ there. In either case $|f|\le2$ on the circle, so $M\le2$ and the theorem gives
$$\frac{a_n}{n!}=\frac1{2(\ln2)^{n+1}}+E_n,\qquad|E_n|\le2\cdot6^{-n}.$$
For $n=10$ the main term is $28.176687336109$ and the exact coefficient is $28.176687334656$, a difference of $1.5\times10^{-9}$, well within the bound $3.3\times10^{-8}$. Multiplying by $10!$ shows that $a_{10}=102247563$ is the integer nearest to $10!/\bigl(2(\ln2)^{11}\bigr)$. So the Fubini numbers grow like $n!/\bigl(2(\ln2)^{n+1}\bigr)$, with relative error below $3(\ln2/6)^{n}$.

**Example P5.8.68 (tangent numbers).** The function $\tan z$ has simple poles at $\pm\pi/2,\pm3\pi/2,\dots$ with residue $-1$ at each. On $|z|=4$ it is bounded by $1.6$: with $z=x+iy$ one has $|\tan z|^2=(\sin^2x+\sinh^2y)/(\cos^2x+\sinh^2y)$. If $|y|\ge1$ this is at most $1+1/\sinh^21<1.73$. If $|y|<1$ then $3.87<|x|\le4$, where $\cos^2x\ge\cos^24>0.42$, and the quotient is at most $0.58/0.42<1.4$. By the theorem with $R_1=4$, the poles being $\pm\pi/2$ and the next ones at distance $4.71$,
$$[z^n]\tan z=\Bigl(\frac2\pi\Bigr)^{n+1}\bigl(1+(-1)^{n+1}\bigr)+E_n,\qquad|E_n|\le1.6\cdot4^{-n}.$$
For even $n$ the two poles cancel and the coefficient is $0$ (which is correct); for odd $n$ it is $2(2/\pi)^{n+1}+E_n$. The tangent number $T_9=9![z^9]\tan z=7936$ differs by $0.14$ from $9!\cdot2(2/\pi)^{10}$, so the main term has a relative error of $1.7\times10^{-5}$ already at $n=9$.

Many generating functions are defined by an equation rather than a formula, as when $T=ze^T$ counts rooted trees. Theorem P3.9.11 settles the formal side: the equation $w=z\varphi(w)$, with $\varphi(0)\ne0$, has exactly one power series solution $w(z)$ with $w(0)=0$, and $[z^n]H(w)=\frac1n[w^{n-1}]H'(w)\varphi(w)^n$ for every power series $H$ and every $n\ge1$. Its proof rests on Lemma P3.9.8, a residue of $H^kH'$ computed by formal rules. For analytic functions that residue is a contour integral, Lagrange's formula becomes a change of variable in the coefficient integral, and the same estimate that bounds the coefficients shows where $w(z)$ converges.

**Lemma P5.8.69 (the residue of $h^kh'$).** Let $h$ be analytic on a disc $|z|<\delta$ with $h(0)=0$ and $h'(0)\ne0$. There is a $\rho_0>0$ such that for $0<\rho<\rho_0$ and every integer $k$
$$\frac1{2\pi i}\oint_{C(0,\rho)}h(z)^kh'(z)\,dz=\begin{cases}1,&k=-1,\\0,&k\ne-1.\end{cases}$$

Node: none · Lean: not yet stated

For $h(z)=z$ this is Lemma P5.8.2 again. The point of the lemma is that the answer does not depend on $h$: a change of variable $w=h(z)$ near $0$ carries the integral of $w^k$ around a small circle to the integral of $h^kh'$.

**Theorem P5.8.70 (Lagrange inversion, analytic form).** Let $\varphi$ be analytic on a neighbourhood of the closed disc $|w|\le r$, with $\varphi(0)\ne0$ and $M=\max_{|w|=r}|\varphi(w)|$, and let $w(z)$ be the power series with $w(0)=0$ and $w=z\varphi(w)$. Then $w(z)$ converges for $|z|<r/M$, its sum satisfies $w(z)=z\varphi\bigl(w(z)\bigr)$ near $0$, and for every function $H$ analytic at $0$, every $n\ge1$ and every small $\rho>0$
$$[z^n]H\bigl(w(z)\bigr)=\frac1{2\pi i}\oint_{C(0,\rho)}\frac{H(w(z))}{z^{n+1}}\,dz=\frac1n[w^{n-1}]\,H'(w)\varphi(w)^n.$$

Node: none · Lean: not yet stated

For $H(w)=w$ the formula reads $[z^n]w=\frac1n[w^{n-1}]\varphi(w)^n$. The value of the coefficients is already in Theorem P3.9.11; what the analytic form adds is the radius of convergence, which turns the formal series into functions that the estimates of this section can be applied to, and a proof in which the formal residue of P3 is seen to be an integral.

### Proof

*Proof of the lemma on nonnegative coefficients.* Every term $a_kr^k$ of the series for $f(r)$ is nonnegative, so the single term $a_nr^n$ is at most the sum $f(r)$. $\square$

*Proof of the theorem on coefficients from poles.* The function $g(z)=f(z)z^{-n-1}$ is analytic on $0<|z|<R_2$ except at the $\rho_j$, so it is covered by the residue theorem of Section 8.2 for the circle $C(0,R_1)$, with singular points $0$ and the poles $\rho_j$ with $|\rho_j|<R_1$. Thus
$$\frac1{2\pi i}\oint_{C(0,R_1)}g\,dz=\operatorname{Res}_{z=0}g+\sum_{|\rho_j|<R_1}\operatorname{Res}_{z=\rho_j}g.$$
Because $f$ is analytic at $0$, its Taylor series gives $\operatorname{Res}_{z=0}g=[z^n]f$. Put $E_n=\frac1{2\pi i}\oint_{C(0,R_1)}g\,dz$. The length of the circle is $2\pi R_1$ and $|g|\le MR_1^{-n-1}$ on it, so $|E_n|\le\frac1{2\pi}\cdot2\pi R_1\cdot MR_1^{-n-1}=MR_1^{-n}$. $\square$

*Proof of the corollary for rational functions.* The function $P/Q$ is analytic except at the roots of $Q$, none of which is $0$. Choose $R_1$ larger than all $|\rho_j|$ and not equal to any. Since $\deg P<\deg Q$ there are constants $c$ and $R_0$ with $|P/Q|\le c/R_1$ on $|z|=R_1$ for $R_1\ge R_0$, so $M\le c/R_1$ and $|E_n|\le cR_1^{-n-1}\to0$ as $R_1\to\infty$ for each $n\ge0$. The left side and the residue sum do not depend on $R_1$ once it is large, so $E_n=0$ for all large $R_1$, and the formula follows. If $\deg P\ge\deg Q$, division gives $P=SQ+P_1$ with $\deg P_1<\deg Q$, and $[z^n]S=0$ for $n>\deg S=\deg P-\deg Q$. Hence $[z^n]P/Q=[z^n]P_1/Q$ for $n>\deg S$, and the formula for $P_1/Q$ is the same as that for $P/Q$, because $Sz^{-n-1}/1$ has no pole at the roots of $Q$ and for $n>\deg S$ no residue at $0$ either. $\square$

*Proof of the corollary for a dominant pole.* The theorem with the circle $C(0,R_1)$ leaves the single residue at $\rho$ and an error $O(R_1^{-n})$. Write the residue at $\rho$ of $h(z)(z-\rho)^{-m}z^{-n-1}$ as
$$\frac1{(m-1)!}\frac{d^{m-1}}{dz^{m-1}}\bigl[h(z)z^{-n-1}\bigr]_{z=\rho}.$$
By Leibniz's rule this is a sum over $j$ of terms with $h^{(m-1-j)}(\rho)$ times the $j$th derivative of $z^{-n-1}$, which is $(-1)^j(n+1)(n+2)\cdots(n+j)\,\rho^{-n-1-j}$. The term $j=m-1$ is $(-1)^{m-1}h(\rho)\frac{(n+1)\cdots(n+m-1)}{(m-1)!}\rho^{-n-m}=(-1)^{m-1}h(\rho)\binom{n+m-1}{m-1}\rho^{-n-m}$. The terms with $j<m-1$ are $O(n^{m-2}r_1^{-n})$. The theorem has a minus sign in front of the residue, which gives the factor $(-1)^m$. $\square$

*Proof of the lemma on the residue of $h^kh'$.* The idea is that $h^kh'$ is a derivative unless $k=-1$, and that $h'/h$ differs from $1/z$ by an analytic function. By the Taylor theorem, Theorem P5.8.8, $h(z)=zu(z)$ with $u$ analytic on $|z|<\delta$ and $u(0)=h'(0)\ne0$. Since $u$ is continuous there is a $\rho_0\le\delta$ with $u\ne0$ on $|z|<\rho_0$, so $h\ne0$ on $0<|z|<\rho_0$. For $k\ne-1$ the function $h^{k+1}/(k+1)$ is analytic on this punctured disc, with derivative $h^kh'$ by the chain rule (Theorem P5.7.33), so its integral around $C(0,\rho)$ is $0$ by Theorem P5.7.79. For $k=-1$,
$$\frac{h'}h=\frac{u+zu'}{zu}=\frac1z+\frac{u'}u,$$
where $u'/u$ is analytic on $|z|<\rho_0$, so its integral is $0$ by Theorem P5.7.85, while the integral of $1/z$ is $2\pi i$ by Lemma P5.8.2. $\square$

*Proof of Lagrange inversion.* The radius comes from the formal formula and the Cauchy estimate. The formula comes from an integration by parts, which moves the power $z^{-n-1}$ onto $H'$, and the substitution $z=w/\varphi(w)$, which the lemma turns into a residue in $w$.

For the radius, Theorem P3.9.11 gives $[z^n]w=\frac1n[w^{n-1}]\varphi^n$. The function $\varphi^n$ is analytic on a disc of radius larger than $r$, where it equals its Taylor series by Theorem P5.8.8, and it is bounded by $M^n$ on $|w|=r$. The Cauchy estimate, Corollary P5.7.89, gives $|[w^{n-1}]\varphi^n|\le M^nr^{1-n}$, so $|[z^n]w|\le\frac rn(M/r)^n$, and the series $\sum_n[z^n]w\,z^n$ converges for $|z|<r/M$ by comparison with a geometric series.

Next, the sum of the series solves the equation. Let $\varphi(w)=\sum_kc_kw^k$ for $|w|<r'$, with $r'>r$, and let $|z|$ be so small that $\sum_n|[z^n]w|\,|z|^n<r'$. Then the double series obtained by expanding $\sum_kc_k\bigl(\sum_n[z^n]w\,z^n\bigr)^k$ converges absolutely, so it may be summed in any order. Summed over $k$ first it is $\varphi\bigl(w(z)\bigr)$; collected by powers of $z$ it is the formal composition of the two series. So the function $z\varphi(w(z))$ has the coefficients of the formal series $z\varphi(w)$, which are those of $w$. The same argument shows that $H(w(z))$, for $H$ analytic at $0$, has the coefficients of the formal composition, and the first equality of the theorem is the coefficient formula, Theorem P5.7.88.

Now fix $n\ge1$. The function $w(z)$ is analytic near $0$ with $w(0)=0$ and $w'(0)=\varphi(0)\ne0$, so the lemma applies to $h=w$; take $\rho$ smaller than its $\rho_0$, and so small that $H$ and $\varphi$ are analytic on a disc containing all the values $w(z)$ for $|z|\le\rho$ and $\varphi(w(z))\ne0$ there. The function $z^{-n}H(w(z))$ is analytic on $0<|z|<\rho_0$ with derivative $-nz^{-n-1}H(w(z))+z^{-n}H'(w(z))w'(z)$, so by Theorem P5.7.79
$$\frac n{2\pi i}\oint_{C(0,\rho)}\frac{H(w(z))}{z^{n+1}}\,dz=\frac1{2\pi i}\oint_{C(0,\rho)}z^{-n}H'(w(z))\,w'(z)\,dz.$$
For $0<|z|\le\rho$ the equation gives $z=w(z)/\varphi(w(z))$, hence $z^{-n}=\varphi(w)^nw^{-n}$ with $w=w(z)$, and the integrand is $G(w(z))w'(z)$ with $G(w)=H'(w)\varphi(w)^nw^{-n}=\sum_{k\ge-n}g_kw^k$. Here $g_k$ is the coefficient of $w^{k+n}$ in the Taylor series of $H'\varphi^n$, and $g_{-1}=[w^{n-1}]H'(w)\varphi(w)^n$. The values $w(z)$ on the circle stay inside a closed disc where the Taylor series converges uniformly, so the series for $G(w(z))w'(z)$ may be integrated termwise. By the lemma every term but $k=-1$ contributes $0$, and that term contributes $g_{-1}$. Dividing by $n$ gives the theorem. $\square$

In this proof the lemma on $h^kh'$ plays the part of Lemma P3.9.8, and Theorem P5.7.79 plays the part of the formal rule that a derivative has no residue.

### Examples

**Example P5.8.71 (the tree function).** With $\varphi(w)=e^w$ the equation is $T=ze^T$ and
$$[z^n]T=\frac1n[w^{n-1}]e^{nw}=\frac{n^{n-1}}{n!}.$$
So $T(z)=\sum_{n\ge1}n^{n-1}z^n/n!$, the exponential generating function of rooted labelled trees, whose number $n^{n-1}$ is Theorem P3.9.30. By Stirling's formula $n^{n-1}/n!\sim e^n/(\sqrt{2\pi}\,n^{3/2})$, so the radius of convergence is exactly $1/e$. The convergence statement of the theorem with $r=1$ and $M=e$ gives the radius at least $1/e$, so it is sharp here.

**Example P5.8.72 (trees with $t$ children).** Let $B=1+zB^t$ for an integer $t\ge2$, $w=B-1$ and $\varphi=(1+w)^t$. For any $s$, taking $H=(1+w)^s$ gives
$$[z^n]B^s=\frac1n[w^{n-1}]\,s(1+w)^{s-1+tn}=\frac sn\binom{tn+s-1}{n-1}=\frac s{tn+s}\binom{tn+s}n.$$
This is Theorem P3.9.21 again. For $t=2$, $s=1$ it is the Catalan number $\frac1{n+1}\binom{2n}n$, and for $t=3$, $s=1$ it is $\binom{3n}n/(2n+1)$, the number of ternary trees: $1,1,3,12,55$ for $n=0,\dots,4$. The analytic form adds the radius. With $M=(1+r)^t$ the theorem gives the radius at least $r/(1+r)^t$, which is largest at $r=1/(t-1)$, where it equals $(t-1)^{t-1}/t^t$: this is $\frac14$ for the Catalan numbers and $\frac4{27}$ for ternary trees. Stirling's formula shows that $\binom{tn}n^{1/n}\to t^t/(t-1)^{t-1}$, so here too the bound of the theorem is the exact radius.

**Example P5.8.73 (Abel's identity).** With $H=e^{aw}$ and $\varphi=e^w$ one gets $[z^n]e^{aT}=\frac an\cdot\frac{(a+n)^{n-1}}{(n-1)!}=\frac{a(a+n)^{n-1}}{n!}$ for $n\ge1$. Since $e^{aT}e^{bT}=e^{(a+b)T}$, comparing coefficients of $z^n$ gives
$$\sum_{k=0}^n\binom nk\,a(a+k)^{k-1}\,b(b+n-k)^{n-k-1}=(a+b)(a+b+n)^{n-1}$$
for $n\ge1$ and $a$, $b$, $a+b$ nonzero, where the terms $k=0$ and $k=n$ are read with the convention that $a(a+0)^{-1}=1$ and $b(b+0)^{-1}=1$. For $a=2$, $b=3$, $n=6$ both sides are $805255$.

### Exercises

Exercises 1 to 3 use the bound from nonnegative coefficients and small exact formulas. Exercises 4 to 6 give coefficient formulas and their error for functions with a dominant pole. Exercises 7 to 10 use Lagrange inversion.

1. [M15] Prove that $[z^n]\dfrac1{(1-z)(1-3z)}=\dfrac{3^{n+1}-1}2$ by the corollary on rational functions, and check it for $n\le5$.
2. [M20] Use the lemma on nonnegative coefficients to show that $B_n\le n!\,\exp(e^r-1)/r^n$ for each $r>0$, where $B_n$ is the number of partitions of an $n$-set. Show that the right side is least when $re^r=n$, and that the bound is then $n!\exp(n/r-1-n\ln r)$. Evaluate it for $n=10$ and compare it with $B_{10}=115975$.
3. [M22] Let $a_n=[z^n]e^z/(1-z)=\sum_{k\le n}1/k!$. Prove that $a_n=e+E_n$ with $|E_n|\le e^R/\bigl((R-1)R^n\bigr)$ for every $R>1$, and compare the bound with the true value of $|e-a_n|$ for $n=5$ and $R=5$.
4. [M20] Find $[z^n]\dfrac1{(1-2z)^2(1-z)}$ exactly, and check that it gives $1,5,17,49$ for $n=0,\dots,3$.
5. [M20] Show that the Lucas numbers $L_n=[z^n]\dfrac{2-z}{1-z-z^2}$ are $\varphi^n+\bigl(-1/\varphi\bigr)^n$, and deduce the identity $L_n^2-5F_n^2=4(-1)^n$.
6. [M22] Prove that $T_n=n![z^n]\tan z$ satisfies $T_n=2\,n!\,(2/\pi)^{n+1}\bigl(1+O((\pi/8)^n)\bigr)$ for odd $n$, and compute $T_9$ from the main term.
7. [M20] Let $w=z+zw^2$. Use Lagrange inversion to prove that $[z^n]w=0$ for even $n$ and $[z^n]w=\dfrac1n\dbinom n{(n-1)/2}$ for odd $n$, and identify $w$ in terms of the Catalan generating function $C(x)=1+xC(x)^2$.
8. [M25] Prove that if $B=1+zB^t$ then $[z^n]B^s=\dfrac s{tn+s}\dbinom{tn+s}n$, as in the example, and deduce that $\sum_{k}\dfrac{s}{tk+s}\binom{tk+s}k\cdot\dfrac{u}{tj+u}\binom{tj+u}j$, summed over $k+j=n$, equals $\dfrac{s+u}{tn+s+u}\dbinom{tn+s+u}n$.
9. [M22] Prove the identity $\sum_{k=0}^n\binom nka(a+k)^{k-1}b(b+n-k)^{n-k-1}=(a+b)(a+b+n)^{n-1}$ in the form given in the text, with the convention for $k=0$ and $k=n$, and check it for $a=1$, $b=1$, $n=3$.
10. [M25] Let $T=ze^T$. Prove that $T(z)<1$ for $0<z<1/e$, deduce that the series $\sum n^{n-1}e^{-n}/n!$ has partial sums at most $1$, and prove that its sum is $T(1/e)=1$.

### Lean

Mathlib has the Cauchy estimate for the derivatives of a function on a circle, in the form `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le`, which gives the bound $|a_n|\le M\rho^{-n}$ for a function bounded by $M$ on a circle of radius $\rho$. It has no residue theorem for a circle with poles inside, and so none of the theorems of this section in the form above. It has the formal power series ring and the coefficient function, but no statement of Lagrange inversion. The statements of this section are therefore given here without a Lean name.

### Notes and history

Lagrange stated his inversion formula in 1770. The idea of reading the asymptotics of the coefficients from the nearest singularity is older than the theorems here and is the basis of Darboux's method and of the transfer theorems of singularity analysis, which handle singularities that are not poles. Abel's identity, in the form given, comes from his work of 1826 on the binomial series.
