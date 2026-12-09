---
title: The Mellin transform
follows: "6.3"
sources: [Knu97, Knu98, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.7, GrKn90:3, dBr81:4]
requires: [P2, P5.3, P5.4, P5.7, P5.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The Mellin transform

### Statement

A cost that depends on a digit structure is often a sum of copies of one function at geometrically spaced scales, $\sum_{k\ge0}2^k g(x/2^k)$ for instance, and such a sum has no integral that Euler-Maclaurin summation could compare it with: the terms change by a factor $2$ from one index to the next, not by a small amount. What helps is a change of variable that turns dilation into translation. Put $x=e^u$; then $f(\mu x)$ becomes $f(e^{u+\ln\mu})$, a shifted function of $u$, and the Fourier transform of a shifted function is the Fourier transform of the function times a simple factor. Written in the variable $x$, that transform is the Mellin transform, and the factor it produces for a dilation is $\mu^{-s}$.

The transform is an analytic function on a vertical strip, dilations and sums of dilations act on it by simple rules, and $f$ is recovered from it by an integral along a vertical line. The gamma function for complex arguments is the first transform computed, and every other transform of this chapter is built from it.

The proofs use a few facts that other chapters supply. From Chapter 7: a function given near each point by a convergent power series is analytic (Definition P5.7.56), with the derivative of Theorem P5.7.53, and the integral of a holomorphic function over a closed path in an open disc is $0$ (Theorem P5.7.85). From Chapter 8: two functions analytic on a connected open set that agree on a real interval agree everywhere (the identity theorem, Theorem P5.8.21), and the residue theorem for a convex set (Theorem P5.8.52), which Section 11.2 uses for a rectangle. From real analysis: dominated convergence, Tonelli's theorem, and the Fourier inversion theorem, which says that an integrable function $g$ on $\mathbb R$ whose Fourier transform is also integrable satisfies $g(u)=\frac1{2\pi}\int\hat g(t)e^{-itu}\,dt$ at every point where $g$ is continuous.

For $x>0$ and complex $s$ let $x^{s-1}=e^{(s-1)\ln x}$, so that $|x^{s-1}|=x^{\operatorname{Re}s-1}$. A function is *piecewise continuous* on $(0,\infty)$ if it is continuous except at finitely many points in each bounded interval, where it has one-sided limits.

**Definition P5.11.1 (the Mellin transform and its fundamental strip).** Let $f:(0,\infty)\to\mathbb C$ be piecewise continuous. Let $I_f$ be the set of real $\sigma$ with $\int_0^\infty|f(x)|x^{\sigma-1}\,dx<\infty$. If the interior of $I_f$ is an interval $(\alpha,\beta)$ with $\alpha<\beta$, the *fundamental strip* of $f$ is $\langle\alpha,\beta\rangle=\{s:\alpha<\operatorname{Re}s<\beta\}$, and the *Mellin transform* of $f$ is the function on this strip
$$f^*(s)=\mathcal M[f](s)=\int_0^\infty f(x)\,x^{s-1}\,dx.$$
The capital letter $F$ is used for $f^*$ when no confusion is possible, and the limits $\alpha=-\infty$ and $\beta=+\infty$ are allowed.

Node: none · Lean: `mellin`, `MellinConvergent`, from Mathlib

The set $I_f$ is an interval, so that the definition is not a choice of words: if $\sigma_1<\sigma<\sigma_2$ are in $I_f$ then $x^{\sigma-1}\le x^{\sigma_1-1}+x^{\sigma_2-1}$ for every $x>0$ (the larger of the two powers is at least $x^{\sigma-1}$), hence $\sigma\in I_f$. Convergence at the two ends of $(0,\infty)$ is a separate matter, and the strip is the range of $\sigma$ in which both ends converge. A function that is small at $0$ pushes $\alpha$ to the left, and a function that is small at $\infty$ pushes $\beta$ to the right.

**Example P5.11.2.** For $f(x)=e^{-x}$ the integral $\int_0^\infty e^{-x}x^{\sigma-1}dx$ converges for $\sigma>0$ and nowhere else, so the strip is $\langle0,\infty\rangle$ and $f^*(s)=\int_0^\infty x^{s-1}e^{-x}dx$. For real $s$ this is the gamma function of Definition P5.4.1, and the formula serves as the definition of $\Gamma(s)$ for complex $s$ with $\operatorname{Re}s>0$.

**Example P5.11.3.** Truncated powers show how the ends of the strip are made. Let $f(x)=x^{a}$ for $0<x<1$ and $f(x)=0$ for $x\ge1$. Then $f^*(s)=\int_0^1x^{s+a-1}dx=\frac1{s+a}$ on $\langle-a,\infty\rangle$. Let $h(x)=x^{-b}$ for $x>1$ and $h(x)=0$ for $x\le1$. Then $h^*(s)=\int_1^\infty x^{s-b-1}dx=-\frac1{s-b}$ on $\langle-\infty,b\rangle$. So a power at $0$ gives a pole to the left of the strip with residue $+1$, and a power at $\infty$ gives a pole to the right of the strip with residue $-1$. That is the whole mechanism of the next section.

The first question about a transform is whether it can be differentiated, since everything else rests on the answer. It can, and the proof shows that the derivative is the transform of $f(x)\ln x$.

**Theorem P5.11.4 (analyticity).** Let $f$ be piecewise continuous with fundamental strip $\langle\alpha,\beta\rangle$. Then $f^*$ is analytic on $\langle\alpha,\beta\rangle$, with $(f^*)'(s)=\int_0^\infty f(x)(\ln x)\,x^{s-1}dx$.

Node: none · Lean: `mellin_differentiableAt_of_isBigO_rpow`, `mellin_hasDerivAt_of_isBigO_rpow`, from Mathlib

The idea of the proof is to expand $x^{s-1}$ around a point $s_0$ as a power series in $s-s_0$ and to integrate term by term; the strip leaves room to dominate the series by $x^{\sigma_0-1\pm\delta}$.

**Example P5.11.5.** For $f(x)=e^{-x}$ the theorem gives $\Gamma'(s)=\int_0^\infty x^{s-1}e^{-x}\ln x\,dx$ for $\operatorname{Re}s>0$. At $s=1$ this is $\Gamma'(1)=\int_0^\infty e^{-x}\ln x\,dx$, which Theorem P5.11.14 below shows to be $-\gamma$.

**Example P5.11.6.** The function $f(x)=1/(1+x)$ has $f(x)\le1$ at $0$ and $f(x)\le1/x$ at $\infty$, so its strip is $\langle0,1\rangle$. For real $s$ with $0<s<1$ Theorem P5.4.16 and the reflection formula of Theorem P5.4.22 give $f^*(s)=B(s,1-s)=\Gamma(s)\Gamma(1-s)=\pi/\sin\pi s$. Both sides are analytic on the strip (the sine has no zero there), and they agree on the interval $(0,1)$, so by the identity theorem
$$\mathcal M\Bigl[\frac1{1+x}\Bigr](s)=\frac{\pi}{\sin\pi s}\qquad(0<\operatorname{Re}s<1).$$

Now the rules. They are the reason the transform is useful: each operation on $f$ that appears in an analysis of algorithms acts on $f^*$ by a one-line substitution, and the sum rule, the last one, turns a sum of dilations into a product.

**Theorem P5.11.7 (rules of calculation).** Let $f$ be piecewise continuous with transform $F=f^*$ on $\langle\alpha,\beta\rangle$.

(a) For $\mu>0$, $f(\mu x)$ has transform $\mu^{-s}F(s)$ on $\langle\alpha,\beta\rangle$.

(b) For real $a$, $x^af(x)$ has transform $F(s+a)$ on $\langle\alpha-a,\beta-a\rangle$.

(c) For real $\rho\ne0$, $f(x^\rho)$ has transform $\frac1{|\rho|}F(s/\rho)$, on $\langle\alpha/\rho,\beta/\rho\rangle$ if $\rho>0$ and on $\langle\beta/\rho,\alpha/\rho\rangle$ if $\rho<0$. In particular $f(1/x)$ has transform $F(-s)$ on $\langle-\beta,-\alpha\rangle$.

(d) Let $f$ be continuously differentiable, let $f'$ have a transform at $s$, and let $F(s-1)$ converge absolutely, with $f(x)x^{\operatorname{Re}s-1}\to0$ as $x\to0^+$ and as $x\to\infty$. Then $(f')^*(s)=-(s-1)F(s-1)$.

(e) Let $\lambda_k\in\mathbb C$ and $\mu_k>0$ for $k$ in a countable index set $K$, such as $k\ge0$ or $k\ge1$; all sums over $k$ below run over $K$. Suppose $|f(x)|\le Cx^{-\sigma_0}$ for all $x>0$, for some $\sigma_0\in(\alpha,\beta)$ with $\sum_k|\lambda_k|\mu_k^{-\sigma_0}<\infty$. Then $G(x)=\sum_k\lambda_kf(\mu_kx)$ converges absolutely for every $x>0$, and for every $s$ with $\operatorname{Re}s\in(\alpha,\beta)$ and $\sum_k|\lambda_k|\mu_k^{-\operatorname{Re}s}<\infty$,
$$G^*(s)=F(s)\,\Lambda(s),\qquad\Lambda(s)=\sum_k\lambda_k\mu_k^{-s}.$$

Node: none · Lean: `mellin_comp_mul_left`, `mellin_comp_rpow`, `mellin_comp_inv`, `mellin_cpow_smul`, from Mathlib

**Example P5.11.8.** Part (c) with $\rho=2$ and $f=e^{-x}$ gives $\mathcal M[e^{-x^2}](s)=\frac12\Gamma(s/2)$ on $\langle0,\infty\rangle$. At $s=3$ the value is $\frac12\Gamma(\frac32)=\frac{\sqrt\pi}4=0.4431134627$, which is $\int_0^\infty x^2e^{-x^2}dx$.

**Example P5.11.9.** Part (c) with $\rho=-1$ applied to $f=1/(1+x)$ gives $f(1/x)=x/(1+x)$ with transform $\pi/\sin(-\pi s)=-\pi/\sin\pi s$ on $\langle-1,0\rangle$. This is the kernel of the harmonic-number sum of Section 11.3.

**Example P5.11.10.** The sum rule with $f=e^{-x}$, $\lambda_k=1$, $\mu_k=k$ for $k\ge1$ gives $G(x)=\sum_{k\ge1}e^{-kx}=\frac1{e^x-1}$, whose transform on $\langle1,\infty\rangle$ is $\Gamma(s)\zeta(s)$, with $\zeta(s)=\sum_kk^{-s}$. For $s=2$ the value is $\Gamma(2)\zeta(2)=\pi^2/6=1.6449340668$, which equals $\int_0^\infty x/(e^x-1)\,dx$.

The inverse transform goes through the Fourier inversion theorem. A function on the line $\operatorname{Re}s=c$ determines $f$, and the formula is the one that makes the sections to come work, because it expresses $f(x)$ as an integral that can be moved to the left or to the right.

**Theorem P5.11.11 (inversion).** Let $f$ be continuous on $(0,\infty)$ with fundamental strip $\langle\alpha,\beta\rangle$, let $c\in(\alpha,\beta)$, and suppose $\int_{-\infty}^\infty|F(c+it)|\,dt<\infty$. Then for every $x>0$
$$f(x)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}F(s)\,x^{-s}\,ds=\frac{x^{-c}}{2\pi}\int_{-\infty}^{\infty}F(c+it)\,x^{-it}\,dt.$$

Node: none · Lean: `mellinInv_mellin_eq`, from Mathlib

**Example P5.11.12.** For $f=e^{-x}$ and $c=1$ the theorem says $e^{-x}=\frac{x^{-1}}{2\pi}\int\Gamma(1+it)x^{-it}dt$. At $x=1$ the right side is $\frac1{2\pi}\int_{-\infty}^\infty\Gamma(1+it)\,dt$, and numerical integration with $40$ digits gives $0.3678794411714423215955$, which is $e^{-1}$ to every digit printed.

**Example P5.11.13.** For $f=1/(1+x)$ and $c=\frac12$ the integrand is $\frac\pi{\sin\pi s}x^{-s}$, and $|\sin\pi(\frac12+it)|=\cosh\pi t$ shows that $F$ is integrable. At $x=3$ the integral is $0.25$ to $40$ digits, as it should be.

The hypothesis of the theorem needs a decay of $F$ on vertical lines, and the examples show where it comes from: the sine and the gamma function both decay exponentially. The gamma function in the complex plane is also the source of the exact values on which the fluctuations of Section 11.3 depend, so its properties are stated now, together.

**Theorem P5.11.14 (the gamma function in the plane).** Define $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}dx$ for $\operatorname{Re}s>0$.

(a) $\Gamma(s+1)=s\Gamma(s)$, and $\Gamma$ extends to a meromorphic function on $\mathbb C$ whose only poles are simple poles at $s=0,-1,-2,\dots$, with residue $(-1)^k/k!$ at $s=-k$. More precisely, as $s\to-k$,
$$\Gamma(s)=\frac{(-1)^k}{k!}\Bigl(\frac1{s+k}+H_k-\gamma+O(s+k)\Bigr).$$

(b) $\Gamma(s)\Gamma(1-s)=\pi/\sin\pi s$ for every complex $s\notin\mathbb Z$, and $\Gamma(\bar s)=\overline{\Gamma(s)}$. The function $\Gamma$ has no zeros, so $1/\Gamma$ extends to an entire function whose zeros are the simple zeros at $s=0,-1,-2,\dots$.

(c) For real $y\ne0$,
$$|\Gamma(\tfrac12+iy)|^2=\frac{\pi}{\cosh\pi y},\qquad|\Gamma(1+iy)|^2=\frac{\pi y}{\sinh\pi y},\qquad|\Gamma(iy)|^2=\frac{\pi}{y\sinh\pi y}.$$

(d) For $\sigma>0$ and $|t|\ge2$, $|\Gamma(\sigma+it)|\le e\,\Gamma(\sigma)\bigl(\tfrac\pi2|t|\bigr)^{\sigma}e^{-\pi|t|/2}$. Hence for real $a<b$ there are constants $C$ and $N$ with $|\Gamma(\sigma+it)|\le C|t|^Ne^{-\pi|t|/2}$ for $a\le\sigma\le b$ and $|t|\ge2$.

Node: none · Lean: `Complex.Gamma_add_one`, `Complex.differentiableAt_Gamma`, `Complex.Gamma_mul_Gamma_one_sub`, `Complex.Gamma_conj`, `Complex.Gamma_ne_zero`, `Real.eulerMascheroniConstant_eq_neg_deriv`, from Mathlib

**Example P5.11.15.** From (c), $|\Gamma(\frac12+10i)|=\sqrt{\pi/\cosh10\pi}=3.7775\cdot10^{-7}$, and $\sqrt{2\pi}\,e^{-5\pi}$ agrees with it to $27$ digits, because $\cosh\pi y$ is $\frac12e^{\pi y}$ up to a relative error of order $e^{-2\pi y}$. So the exponent $\pi/2$ in (d) cannot be improved. The bound (d) gives $2.88\cdot10^{-6}$ at this point, which is $e\sqrt{\pi t/4}=7.6$ times too large, a polynomial factor that the proof does not try to remove.

**Example P5.11.16.** At $s=-2$, (a) gives the residue $\frac{1}{2}$ and the constant term $\frac12(H_2-\gamma)=\frac12(1.5-0.5772157)=0.4613921675$, and a computation of $\Gamma(-2+\varepsilon)-\frac1{2\varepsilon}$ with $\varepsilon=10^{-15}$ at $40$ digits gives $0.46139216755$, as predicted up to an error of order $\varepsilon$.

### Proof

*Proof of the analyticity theorem.* Let $s_0$ be in the strip, $\sigma_0=\operatorname{Re}s_0$, and choose $\delta>0$ with $\sigma_0\pm\delta$ in $(\alpha,\beta)$. For $|s-s_0|<\delta$ write $x^{s-1}=x^{s_0-1}e^{(s-s_0)\ln x}=x^{s_0-1}\sum_{k\ge0}\frac{(s-s_0)^k(\ln x)^k}{k!}$. The series of absolute values is $x^{\sigma_0-1}e^{|s-s_0||\ln x|}$, and $e^{r|\ln x|}=\max(x^r,x^{-r})\le x^{\delta}+x^{-\delta}$ for $r\le\delta$. So the sum over $k$ of $\int|f|x^{\sigma_0-1}\frac{|s-s_0|^k|\ln x|^k}{k!}dx$ is at most $\int|f|(x^{\sigma_0+\delta-1}+x^{\sigma_0-\delta-1})dx<\infty$. By dominated convergence the sum and the integral may be exchanged, and $F(s)=\sum_kc_k(s-s_0)^k$ with $c_k=\frac1{k!}\int f(x)(\ln x)^kx^{s_0-1}dx$. A function with a convergent power series around each point is analytic (Definition P5.7.56), and $c_1=F'(s_0)$ by item 3 of Theorem P5.7.53, which is the stated integral. $\square$

*Proof of the rules.* Each of (a) to (c) is a substitution in the integral, which converges absolutely in the stated strip by the same substitution applied to $|f|$. For (a) put $y=\mu x$: $\int f(\mu x)x^{s-1}dx=\mu^{-s}\int f(y)y^{s-1}dy$. For (b), $x^af(x)x^{s-1}=f(x)x^{(s+a)-1}$. For (c) with $\rho>0$ put $y=x^\rho$, so $x=y^{1/\rho}$ and $dx=\frac1\rho y^{1/\rho-1}dy$, and $x^{s-1}dx=\frac1\rho y^{s/\rho-1}dy$; for $\rho<0$ the substitution reverses the orientation, which accounts for $|\rho|$ and for the order of the endpoints of the strip.

For (d) integrate by parts on $[\varepsilon,R]$: $\int_\varepsilon^Rf'(x)x^{s-1}dx=\bigl[f(x)x^{s-1}\bigr]_\varepsilon^R-(s-1)\int_\varepsilon^Rf(x)x^{s-2}dx$. The boundary term is $f(x)x^{\operatorname{Re}s-1}$ times a factor of modulus $1$, so it tends to $0$ at both ends by hypothesis, and the integrals tend to $(f')^*(s)$ and to $F(s-1)$.

For (e) the bound $|f(\mu_kx)|\le C\mu_k^{-\sigma_0}x^{-\sigma_0}$ gives $\sum_k|\lambda_k||f(\mu_kx)|\le Cx^{-\sigma_0}\sum_k|\lambda_k|\mu_k^{-\sigma_0}<\infty$, which is the first claim. By Tonelli's theorem $\int_0^\infty\sum_k|\lambda_k||f(\mu_kx)|x^{\sigma-1}dx=\sum_k|\lambda_k|\mu_k^{-\sigma}\int_0^\infty|f(y)|y^{\sigma-1}dy$, by part (a) applied to $|f|$, and this is finite under the hypothesis. So Fubini's theorem allows the sum to be taken outside, and part (a) gives $\sum_k\lambda_k\mu_k^{-s}F(s)$. $\square$

*Proof of the inversion theorem.* Put $g(u)=f(e^u)e^{cu}$. The substitution $x=e^u$ gives $\int|g|\,du=\int|f(x)|x^{c-1}dx<\infty$ and $\hat g(t)=\int g(u)e^{itu}du=\int f(x)x^{c+it-1}dx=F(c+it)$, which is integrable by hypothesis. The function $g$ is continuous, so the Fourier inversion theorem gives $g(u)=\frac1{2\pi}\int F(c+it)e^{-itu}dt$ for every $u$. With $u=\ln x$ and $f(x)=g(\ln x)x^{-c}$ this is the second form of the formula, and the first form is the same integral written as a contour integral with $s=c+it$, $ds=i\,dt$. $\square$

The proof of the gamma theorem has four ingredients. The functional equation gives the continuation. The identity theorem carries the reflection formula, known on $(0,1)$ by Theorem P5.4.22, to the plane. The reflection formula at points of the lines $\operatorname{Re}s=\frac12$ and $\operatorname{Re}s=0$ gives the exact moduli. And turning the ray of integration by an angle just below $\frac\pi2$ gives the decay.

*Proof of the gamma theorem.* (a) The integral for $\operatorname{Re}s>0$ is the transform of $e^{-x}$ and is analytic by the analyticity theorem. The integration by parts of Theorem P5.4.4 works for complex $s$ unchanged, since $|x^se^{-x}|=x^{\operatorname{Re}s}e^{-x}\to0$ at $0$ and at $\infty$ when $\operatorname{Re}s>0$. So $\Gamma(s+1)=s\Gamma(s)$ for $\operatorname{Re}s>0$. For $n\ge1$ and $\operatorname{Re}s>-n$ with $s\notin\{0,-1,\dots,-n+1\}$ put
$$\Gamma(s)=\frac{\Gamma(s+n)}{s(s+1)\cdots(s+n-1)}.$$
This is the formula of Definition P5.4.25, now for complex $s$. The right side is meromorphic on $\operatorname{Re}s>-n$, and it does not depend on $n$ because the functional equation shows that $n$ and $n+1$ give the same function on their common domain. So $\Gamma$ is meromorphic on $\mathbb C$, with possible simple poles at the non-positive integers only. At $s=-k$ take $n=k+1$ and write $\varepsilon=s+k$: the denominator is $\varepsilon\prod_{m=1}^k(\varepsilon-m)=(-1)^kk!\,\varepsilon\prod_{m=1}^k(1-\varepsilon/m)$, hence
$$\Gamma(s)=\frac{(-1)^k}{k!\,\varepsilon}\,\Gamma(1+\varepsilon)\prod_{m=1}^k\Bigl(1-\frac\varepsilon m\Bigr)^{-1}.$$
The product is $1+H_k\varepsilon+O(\varepsilon^2)$. For the other factor, $\Gamma(1+\varepsilon)=1+\Gamma'(1)\varepsilon+O(\varepsilon^2)$ with $\Gamma'(1)=\int_0^\infty e^{-t}\ln t\,dt$ by the analyticity theorem, and it remains to show $\Gamma'(1)=-\gamma$. For $x>0$ and $n\ge1$ the substitution $t=nu$ and Theorem P5.4.16 give
$$\int_0^n\Bigl(1-\frac tn\Bigr)^nt^{x-1}dt=n^xB(x,n+1)=\frac{n^x\,n!}{x(x+1)\cdots(x+n)}=:P_n(x),$$
the expression of Theorem P5.4.10. Differentiate in $x$ at $x=1$. On the left the derivative of the integrand is $(1-t/n)^nt^{x-1}\ln t$, which is dominated near $x=1$ by an integrable function, so the result is $\int_0^n(1-t/n)^n\ln t\,dt$. On the right, $\frac{d}{dx}\ln P_n(x)=\ln n-\sum_{j=0}^n\frac1{x+j}$, and $P_n(1)=\frac n{n+1}$, so $P_n'(1)=\frac n{n+1}(\ln n-H_{n+1})$. As $n\to\infty$ the right side tends to $-\gamma$ by Definition P5.3.35. On the left $0\le(1-t/n)^n\mathbf 1_{t<n}\le e^{-t}$ and the integrand converges to $e^{-t}\ln t$, so dominated convergence gives $\int_0^\infty e^{-t}\ln t\,dt=-\gamma$. Then $\Gamma(1+\varepsilon)=1-\gamma\varepsilon+O(\varepsilon^2)$, and multiplying out gives the stated expansion.

(b) The functions $\Gamma(s)\Gamma(1-s)$ and $\pi/\sin\pi s$ are meromorphic on $\mathbb C$ and agree on $(0,1)$ by Theorem P5.4.22. The set $\mathbb C\setminus\mathbb Z$ is open and connected, both functions are analytic on it, and so the identity theorem, Theorem P5.8.21, makes them equal there. For the conjugate, $\Gamma(\bar s)=\overline{\Gamma(s)}$ is clear from the integral when $\operatorname{Re}s>0$, and it carries over to all $s$ through the formula of (a) with $n$ large. If $\Gamma(s)=0$ at some $s\notin\mathbb Z$, the reflection formula would give $0=\pi/\sin\pi s$, which is impossible; at $s=n\ge1$, $\Gamma(n)=(n-1)!\ne0$; and the non-positive integers are poles. So $1/\Gamma$ is analytic away from the non-positive integers. Near $-k$ the function $(s+k)\Gamma(s)$ is analytic with the value $(-1)^k/k!\ne0$ at $-k$, by the formula of (a) with $n=k+1$, and $1/\Gamma(s)=(s+k)/\bigl((s+k)\Gamma(s)\bigr)$ is analytic there with a simple zero.

(c) At $s=\frac12+iy$ the number $1-s=\frac12-iy$ is the conjugate of $s$, so by (b) $|\Gamma(s)|^2=\pi/\sin(\frac\pi2+i\pi y)=\pi/\cos(i\pi y)=\pi/\cosh\pi y$. At $s=iy$ the conjugate of $s$ is $-iy$ and $1-s=1+(-iy)$, and $\Gamma(1-iy)=-iy\,\Gamma(-iy)=-iy\overline{\Gamma(iy)}$; so (b) reads $-iy|\Gamma(iy)|^2=\pi/\sin(i\pi y)=\pi/(i\sinh\pi y)$, which gives $|\Gamma(iy)|^2=\pi/(y\sinh\pi y)$. Finally $|\Gamma(1+iy)|^2=y^2|\Gamma(iy)|^2=\pi y/\sinh\pi y$.

(d) Let $\sigma>0$ and $t\ge2$; the case $t\le-2$ follows by conjugation. The function $z\mapsto z^{s-1}e^{-z}=e^{(s-1)\operatorname{Log}z}e^{-z}$, with the principal logarithm, is holomorphic on the half-plane $\operatorname{Re}z>0$, which contains the sector $0\le\arg z\le\theta$ for $0<\theta<\frac\pi2$. Let $K$ be the part of the sector with $\varepsilon\le|z|\le R$. It is compact with $\operatorname{Re}z\ge\varepsilon\cos\theta$ on it, so it lies in an open disc inside the half-plane (a disc with centre $M$ on the positive axis and radius $M-\frac12\varepsilon\cos\theta$, for $M$ large). By Theorem P5.7.85 the integral over the boundary of $K$ is $0$. On the arc $|z|=R$ the integrand has modulus at most $R^{\sigma-1}e^{-R\cos\theta}$ (the factor $e^{-t\arg z}$ is at most $1$ because $t>0$), and the arc has length at most $\frac\pi2R$, so its integral tends to $0$ as $R\to\infty$. On the arc $|z|=\varepsilon$ the modulus is at most $\varepsilon^{\sigma-1}$ and the integral is at most $\frac\pi2\varepsilon^\sigma\to0$. Hence the integral along the positive axis, which is $\Gamma(s)$, equals the integral along the ray $z=re^{i\theta}$:
$$\Gamma(s)=e^{i\theta s}\int_0^\infty r^{s-1}e^{-re^{i\theta}}dr,\qquad|\Gamma(s)|\le e^{-\theta t}\int_0^\infty r^{\sigma-1}e^{-r\cos\theta}dr=e^{-\theta t}\,\frac{\Gamma(\sigma)}{(\cos\theta)^\sigma}.$$
Choose $\theta=\frac\pi2-\frac1t$, which lies in $(0,\frac\pi2)$ for $t\ge2$. Then $e^{-\theta t}=e\,e^{-\pi t/2}$ and $\cos\theta=\sin\frac1t\ge\frac2\pi\cdot\frac1t$ because $\sin u\ge\frac2\pi u$ on $[0,\frac\pi2]$, so $(\cos\theta)^{-\sigma}\le(\frac{\pi t}2)^\sigma$. This is the first bound. For the second, choose an integer $n\ge0$ with $a+n>0$. By (a), $\Gamma(s)=\Gamma(s+n)/\prod_{j<n}(s+j)$, and $|s+j|\ge|t|$ for each $j$. The first bound applies to $\Gamma(s+n)$, whose real part lies in $[a+n,b+n]$, where $\Gamma$ is bounded by a constant $M$; and $(\frac\pi2|t|)^{\sigma+n}\le(\frac\pi2)^{\sigma+n}|t|^{b+n}$ since $|t|\ge2$. Dividing by $|t|^n$ gives $|\Gamma(s)|\le C|t|^{b}e^{-\pi|t|/2}$ with $C$ depending on $a$ and $b$. $\square$

### Examples

The decay bound of the gamma theorem can be tested against the truth, because (c) gives exact moduli to compare with. For $\sigma=1$ and $t=10$ the exact modulus is $\sqrt{\pi t/\sinh\pi t}=1.19456\cdot10^{-6}$ and the bound (d) is $e\cdot\frac\pi2\cdot10\cdot e^{-5\pi}=6.4348\cdot10^{-6}$. The ratio is $e\sqrt{\pi t/8}=5.39$, which grows like $\sqrt t$ (at $t=20$ it is $7.62$) and is the polynomial slack of the proof. The decay itself, $e^{-\pi t/2}$, is exact; this is what makes $\Gamma(s)x^{-s}$ integrable on every vertical line and what lets contours in the next section be pushed as far as the poles allow.

A difference of two exponentials has a wider strip than either of them. The function $f(x)=e^{-x}-e^{-2x}$ is $x+O(x^2)$ at $0$, not $1+O(x)$, so its strip is wider than that of $e^{-x}$: $I_f$ contains every $\sigma>-1$, and $f^*(s)=(1-2^{-s})\Gamma(s)$ on $\langle-1,\infty\rangle$. For $\operatorname{Re}s>0$ this is rule (a) applied to $e^{-x}$ and $e^{-2x}$. At $s=0$ the factor $1-2^{-s}$ vanishes and cancels the pole of $\Gamma$, so the formula is analytic on $\operatorname{Re}s>-1$, and by the identity theorem it is the transform there. Its value at $s=0$ is the limit of $(1-2^{-s})/s\cdot s\Gamma(s)$, which is $\ln2\cdot1$, and indeed $\int_0^\infty(e^{-x}-e^{-2x})\,dx/x=\ln2=0.6931471806$. The example shows that a transform given by a formula on one strip may continue to a wider one, and that the continuation is the transform of the function again as soon as the integral converges.

The reflection formula is itself a Mellin pair. The identity $\int_0^\infty x^{s-1}/(1+x)\,dx=\pi/\sin\pi s$ of Example P5.11.6, with the inversion theorem, gives the representation $\frac{1}{1+x}=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\frac{\pi}{\sin\pi s}x^{-s}ds$ for $0<c<1$. Shifting $c$ to the left across the pole at $s=0$ would produce the term $1$ and the integral on the new line, and the next section does exactly this.

### Exercises

Exercises 1 to 3 compute transforms by the rules, 4 and 5 are about the strip and its edges, and 6 and 7 use the inversion theorem. Exercise 8 tests the decay estimate for the gamma function, and Exercise 9 asks for a transform that needs a complex rotation.

1. [10] Find the Mellin transform and the fundamental strip of $e^{-x^2}$ and of $1/(1+x^2)$, and evaluate the two transforms at $s=3$ and at $s=1$ respectively. Check the values against the integrals.
2. [M15] Show that $\int_0^\infty x^{s-1}(1+x)^{-c}\,dx=\Gamma(s)\Gamma(c-s)/\Gamma(c)$ for real $0<s<c$, by the substitution $u=x/(1+x)$. For $c=2$ compare with the rule for derivatives applied to $1/(1+x)$.
3. [M15] For real $a$ and $\rho>0$ find the transform and the strip of $x^ae^{-x^\rho}$, and evaluate $\int_0^\infty x^{-1/2}e^{-x^3}dx$ in terms of $\Gamma$.
4. [M20] Show that the numbers $\sigma$ with $\int_0^\infty|f|x^{\sigma-1}dx<\infty$ may form a single point, by finding such an $f$ with $\sigma=0$. Why does the definition of the strip exclude this case?
5. [M22] Show that $\mathcal M[\ln(1+x)](s)=\pi/(s\sin\pi s)$ on $\langle-1,0\rangle$ from the transform of $1/(1+x)$ and the rule for derivatives. Check the value $2\pi$ at $s=-\frac12$ by direct integration.
6. [M25] Let $f$ and $h$ be continuous with transforms $F$ and $H$ on a common strip containing the line $\operatorname{Re}s=\frac12$, both integrable there, and suppose $\int_0^\infty fh\,dx$ converges absolutely. Show that $\int_0^\infty f(x)h(x)\,dx=\frac1{2\pi i}\int_{1/2-i\infty}^{1/2+i\infty}F(s)H(1-s)\,ds$, and check it for $f=h=e^{-x}$.
7. [M25] For $f$ and $h$ with transforms $F$ and $H$ the multiplicative convolution is $(f\star h)(x)=\int_0^\infty f(x/t)h(t)\,dt/t$. Show that $(f\star h)^*=F\cdot H$ on a common strip. Use $f=h=e^{-x}$ to show that $\int_0^\infty e^{-t-x/t}dt/t$ has transform $\Gamma(s)^2$.
8. [M20] Use part (c) of the gamma theorem to show that $|\Gamma(\frac12+it)|=\sqrt{2\pi}\,e^{-\pi|t|/2}(1+O(e^{-2\pi|t|}))$ and that $|\Gamma(1+it)|=\sqrt{2\pi|t|}\,e^{-\pi|t|/2}(1+O(e^{-2\pi|t|}))$. By what factor does the bound of part (d) exceed the truth at $t=20$, for $\sigma=\frac12$ and for $\sigma=1$?
9. [M26] Show that $\mathcal M[e^{-x}\sin x](s)=2^{-s/2}\Gamma(s)\sin(\pi s/4)$ on $\langle-1,\infty\rangle$. Hint: compute $\int_0^\infty x^{s-1}e^{-wx}dx=\Gamma(s)w^{-s}$ for real $w>0$, extend to $\operatorname{Re}w>0$ by the identity theorem in $w$, and take $w=1-i$.

### Lean

Mathlib has the Mellin transform as `mellin` and the inverse as `mellinInv`, the scaling rules for dilations, powers and inversion, the analyticity of the transform for functions of power growth (`mellin_differentiableAt_of_isBigO_rpow`, with the derivative as the transform of $f(x)\ln x$ in `mellin_hasDerivAt_of_isBigO_rpow`), and the inversion theorem `mellinInv_mellin_eq` with the hypotheses of Theorem P5.11.11, proved like the one here through `mellin_eq_fourier`. It has the complex gamma function as a Mellin transform (`Complex.GammaIntegral_eq_mellin`), with its recurrence, its poles, the absence of zeros, the reflection formula, the duplication formula `Complex.Gamma_mul_Gamma_add_half` and the value $\gamma=-\Gamma'(1)$. The rules for derivatives and for sums, and the exact moduli and the decay of $\Gamma$ on vertical lines, have no statement in Mathlib. They are consequences of what Mathlib has together with the definition of the integral, but nothing in the project states them.

Lean: no statement in the project (not yet stated) for the rules (d), (e) and for the decay estimate.

### Notes and history

The transform is named for Hjalmar Mellin, who developed it in the 1890s and used it for the study of the gamma function and of hypergeometric series; Riemann had used the same integral in his work on the zeta function of 1859. The inversion formula is the one-dimensional Fourier inversion after the substitution $x=e^u$, and the proof here follows that route. The use of the transform for asymptotics of sums of dilations, with the analysis of the poles that Section 11.2 gives, is due to a school of the 1980s around Flajolet, who applied it to digital trees and to the analysis of algorithms in the form that Chapter 12 uses.
