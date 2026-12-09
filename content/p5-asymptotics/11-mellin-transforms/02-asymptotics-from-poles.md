---
title: Asymptotics from poles
follows: "6.3"
sources: [Knu97, Knu98, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.7, GrKn90:3, dBr81:4]
requires: [P2, P3, P5.3, P5.4, P5.7, P5.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Asymptotics from poles

### Statement

The transform of $1/(1+x)$ is $\pi/\sin\pi s$, which has a simple pole at every integer $k$ with residue $(-1)^k$. The expansion $1/(1+x)=1-x+x^2-\cdots$ at $0$ has a term $(-x)^k$ for each pole $s=-k$ on the left of the strip $\langle0,1\rangle$, and the expansion $1/(1+x)=x^{-1}-x^{-2}+\cdots$ at $\infty$ has a term $(-1)^{k-1}x^{-k}$ for each pole $s=k\ge1$ on the right. The poles of the transform are the exponents of the expansion, and the residues are its coefficients.

The direct mapping theorem reads this correspondence from the function to the transform: an expansion of $f$ at an end of $(0,\infty)$ gives the principal parts of $f^*$ at its poles. The converse mapping theorem reads it back, and it is the one that produces asymptotic expansions: a transform that continues to the left or to the right of its strip, with poles and enough decay on vertical lines, gives an expansion of $f$ with an error term. The terms may carry powers of $\ln x$; they correspond to poles of higher order.

For a function $F$ with a Laurent expansion $F(s)=\sum_{j\ge1}b_j(s-\rho)^{-j}+O(1)$ at a pole $\rho$, the sum $\sum_{j\ge1}b_j(s-\rho)^{-j}$ is the *principal part* of $F$ at $\rho$.

**Theorem P5.11.17 (direct mapping).** Let $f$ be piecewise continuous on $(0,\infty)$ with fundamental strip $\langle\alpha,\beta\rangle$ and transform $F$.

(a) Let $\gamma>-\alpha$, let $a_1,\dots,a_m\ge-\alpha$ be real, $k_1,\dots,k_m\ge0$ integers and $c_1,\dots,c_m$ complex numbers. If
$$\Bigl|f(x)-\sum_{j=1}^mc_jx^{a_j}(\ln x)^{k_j}\Bigr|\le Cx^{\gamma}\qquad(0<x\le1),$$
then $F$ continues to a meromorphic function on $\langle-\gamma,\beta\rangle$, and $F(s)-\sum_j(-1)^{k_j}k_j!\,c_j\,(s+a_j)^{-k_j-1}$ is analytic there. So the poles of $F$ in this strip are at the points $-a_j$, and the principal parts are those of the sum.

(b) Let $\gamma>\beta$, let $b_1,\dots,b_m\ge\beta$ be real, $k_j\ge0$ integers and $c_j$ complex. If
$$\Bigl|f(x)-\sum_{j=1}^mc_jx^{-b_j}(\ln x)^{k_j}\Bigr|\le Cx^{-\gamma}\qquad(x\ge1),$$
then $F$ continues to a meromorphic function on $\langle\alpha,\gamma\rangle$, and $F(s)-\sum_j(-1)^{k_j+1}k_j!\,c_j\,(s-b_j)^{-k_j-1}$ is analytic there.

Node: none · Lean: not yet stated

**Example P5.11.18.** The function $f=e^{-x}$ has the expansion $\sum_{j<m}(-x)^j/j!+O(x^m)$ at $0$ for every $m$, and strip $\langle0,\infty\rangle$. Part (a) with $a_j=j$, $k_j=0$, $c_j=(-1)^j/j!$ and $\gamma=m$ shows that $\Gamma$ continues to $\operatorname{Re}s>-m$ with principal part $\frac{(-1)^j}{j!}\frac1{s+j}$ at $s=-j$, for every $m$. This is the continuation and the residues of Theorem P5.11.14 again, now read from the expansion of $e^{-x}$ and not from the functional equation.

**Example P5.11.19.** The function $f=1/(1+x)$ has strip $\langle0,1\rangle$. Part (a) with $a_j=j-1$ and $c_j=(-1)^{j-1}$ gives principal parts $(-1)^{j-1}/(s+j-1)$ at $s=-(j-1)$, which are those of $\pi/\sin\pi s$ at $s=0,-1,-2,\dots$. Part (b) with $b_j=j$ and $c_j=(-1)^{j-1}$ (so $\beta=1=b_1$) gives principal parts $(-1)^{j}/(s-j)$ at $s=j\ge1$, which are those of $\pi/\sin\pi s$ at $s=1,2,\dots$, since $\sin\pi s\approx(-1)^j\pi(s-j)$ near $j$.

The converse theorem is a statement about a contour integral. The formula of the inversion theorem is moved from the line $\operatorname{Re}s=c$ in the strip to a parallel line, and Cauchy's residue theorem collects the poles that are crossed. What remains on the new line is of the size $x^{-d}$, where $d$ is its abscissa, because $|x^{-s}|=x^{-\operatorname{Re}s}$.

If $F(s)=\sum_{j=1}^nb_j(s-\rho)^{-j}+O(1)$ near $\rho$, then expanding $x^{-s}=x^{-\rho}\sum_{i\ge0}(-\ln x)^i(s-\rho)^i/i!$ shows that
$$\operatorname{Res}_{s=\rho}F(s)x^{-s}=x^{-\rho}\sum_{j=1}^nb_j\frac{(-\ln x)^{j-1}}{(j-1)!}.\tag{1}$$

**Theorem P5.11.20 (converse mapping).** Let $f$ be continuous on $(0,\infty)$ with fundamental strip $\langle\alpha,\beta\rangle$ and transform $F$, let $c\in(\alpha,\beta)$, and let $F$ be integrable on the line $\operatorname{Re}s=c$. Let $d\ne c$ and let $S$ be the closed strip between the lines $\operatorname{Re}s=c$ and $\operatorname{Re}s=d$. Assume:

(i) $F$ continues to a function that is meromorphic on a neighbourhood of $S$, with no pole on the two boundary lines (so that, $F$ being meromorphic, only finitely many poles lie in any bounded part of $S$);

(ii) there are numbers $T_1<T_2<\cdots\to\infty$ such that $\sup_{s\in S,\ |\operatorname{Im}s|=T_j}|F(s)|\to0$ as $j\to\infty$, and no pole of $F$ has $|\operatorname{Im}\rho|=T_j$;

(iii) $\int_{-\infty}^\infty|F(d+it)|\,dt<\infty$.

Then the sum over the poles $\rho$ in the interior of $S$ converges when taken over $|\operatorname{Im}\rho|<T_j$ and $j\to\infty$, and for every $x>0$
$$f(x)=\mp\sum_{\rho}\operatorname{Res}_{s=\rho}F(s)x^{-s}+R_d(x),\qquad|R_d(x)|\le\frac{x^{-d}}{2\pi}\int_{-\infty}^\infty|F(d+it)|\,dt,$$
with the upper sign for $d>c$ (a shift to the right, which gives $f$ at $\infty$) and the lower sign for $d<c$ (a shift to the left, which gives $f$ at $0$).

Node: none · Lean: not yet stated

The residues are computed by formula (1). When $F$ has finitely many poles in $S$ the condition (ii) says only that $F\to0$ along the horizontal edges, and when it has infinitely many, as in the next section, the heights $T_j$ lie between the poles.

**Example P5.11.21.** The transform $F(s)=\pi/\sin\pi s$ of $1/(1+x)$ satisfies $|\sin\pi(\sigma+it)|\ge\sinh\pi|t|$ for all $\sigma$, so $\sup|F|\le\pi/\sinh\pi T\to0$ along any heights $T\to\infty$, and (ii) holds for every pair of lines. On the line $\operatorname{Re}s=n+\frac12$ one has $|\sin\pi s|=\cosh\pi t$ and $\int_{-\infty}^\infty\pi\,dt/\cosh\pi t=\pi$. A shift from $c=\frac12$ to $d=n+\frac12$ crosses the poles $s=1,\dots,n$, which give by (1)
$$\frac1{1+x}=\sum_{k=1}^n(-1)^{k-1}x^{-k}+R_{n+1/2}(x),\qquad|R_{n+1/2}(x)|\le\frac{x^{-n-1/2}}2.$$
The bound is sharp: the remainder is exactly $(-1)^nx^{-n}/(1+x)$, and $x^{n+1/2}|R|=x^{1/2}/(1+x)$ has maximum $\frac12$ at $x=1$.

**Example P5.11.22.** A shift to the left of $\pi/\sin\pi s$ from $c=\frac12$ to $d=-n-\frac12$ crosses the poles $s=0,-1,\dots,-n$ with residues $(-1)^kx^k$ of $F(s)x^{-s}$, and gives $\frac1{1+x}=\sum_{k=0}^n(-x)^k+R$ with $|R|\le x^{n+1/2}/2$ and in fact $R=(-x)^{n+1}/(1+x)$, again sharp at $x=1$.

### Proof

*Proof of the direct mapping theorem.* (a) For $\operatorname{Re}s>\alpha$ split $f=\sum_jc_jx^{a_j}(\ln x)^{k_j}\mathbf 1_{(0,1)}+r\,\mathbf 1_{(0,1)}+f\,\mathbf 1_{[1,\infty)}$ with $r=f-\sum_jc_jx^{a_j}(\ln x)^{k_j}$. For $\operatorname{Re}(s+a)>0$ the substitution $x=e^{-u}$ gives $\int_0^1x^{s+a-1}(\ln x)^kdx=(-1)^k\int_0^\infty u^ke^{-(s+a)u}du=(-1)^kk!\,(s+a)^{-k-1}$. All real parts $\operatorname{Re}(s+a_j)>\alpha+a_j\ge0$ are positive in the strip, so
$$F(s)=\sum_j(-1)^{k_j}k_j!\,c_j\,(s+a_j)^{-k_j-1}+\int_0^1r(x)x^{s-1}dx+\int_1^\infty f(x)x^{s-1}dx.$$
The last integral converges absolutely for every $\operatorname{Re}s<\beta$, because $x^{\sigma-1}\le x^{\sigma'-1}$ on $[1,\infty)$ for $\sigma\le\sigma'$ and $\sigma'$ in the strip. The function $f\mathbf 1_{[1,\infty)}$ has a strip containing $(-\infty,\beta)$, so by the analyticity theorem the integral is analytic on $\operatorname{Re}s<\beta$. For the middle integral $|r(x)x^{\sigma-1}|\le Cx^{\sigma+\gamma-1}$, so the function $r\mathbf 1_{(0,1)}$ has a strip containing $(-\gamma,\infty)$ and its transform is analytic on $\operatorname{Re}s>-\gamma$. The displayed identity holds for $\operatorname{Re}s>\alpha$, and its right side is meromorphic on $\langle-\gamma,\beta\rangle$ with the stated singular part, which gives the continuation.

(b) For $\operatorname{Re}s<\beta$ write $F(s)=\int_0^1f(x)x^{s-1}dx+\sum_jc_j\int_1^\infty x^{s-b_j-1}(\ln x)^{k_j}dx+\int_1^\infty r(x)x^{s-1}dx$ with $r=f-\sum_jc_jx^{-b_j}(\ln x)^{k_j}$. For $\operatorname{Re}(b-s)>0$ the substitution $x=e^u$ gives $\int_1^\infty x^{s-b-1}(\ln x)^kdx=\int_0^\infty u^ke^{-(b-s)u}du=k!\,(b-s)^{-k-1}=(-1)^{k+1}k!\,(s-b)^{-k-1}$. The first integral is analytic for $\operatorname{Re}s>\alpha$ and the last is analytic for $\operatorname{Re}s<\gamma$, as in (a). $\square$

*Proof of the converse mapping theorem.* Take $d>c$; the other case is the same with the orientation reversed. For $T=T_j$ let $\Gamma_T$ be the positively oriented boundary of the rectangle with corners $c\pm iT$ and $d\pm iT$. The residue theorem gives $\frac1{2\pi i}\oint_{\Gamma_T}F(s)x^{-s}ds=\sum_{|\operatorname{Im}\rho|<T}\operatorname{Res}_{s=\rho}F(s)x^{-s}$, the poles being those inside, and none lies on $\Gamma_T$ by (i) and (ii). The chapter on residues proves the residue theorem for a circle, and the case of a rectangle takes three steps. Subtract from $F(s)x^{-s}$ its principal parts at the finitely many poles inside. The difference is holomorphic on a slightly larger open rectangle that contains no further pole, and its integral over $\Gamma_T$ is $0$, because the proof of Theorem P5.7.85, which builds a primitive with Goursat's theorem, works on any open convex set. A term $b(s-\rho)^{-j}$ with $j\ge2$ has a primitive on $\mathbb C\setminus\{\rho\}$, so its integral is $0$ by Theorem P5.7.79. And $\oint_{\Gamma_T}ds/(s-\rho)=2\pi i$: the principal logarithm of $s-\rho$ is a primitive of $1/(s-\rho)$ off the horizontal ray to the left of $\rho$, $\Gamma_T$ crosses that ray once, on its left edge, and the imaginary part of the logarithm runs from $-\pi$ to $\pi$ along the rest of $\Gamma_T$. The boundary consists of the right edge upward, the left edge downward and the two horizontal edges. So
$$\frac1{2\pi i}\int_{c-iT}^{c+iT}F(s)x^{-s}ds=\frac1{2\pi i}\int_{d-iT}^{d+iT}F(s)x^{-s}ds-\sum_{|\operatorname{Im}\rho|<T}\operatorname{Res}+E_T,$$
where $E_T$ collects the two horizontal edges, each of length $d-c$, with $|E_T|\le\frac{d-c}{\pi}\max(x^{-c},x^{-d})\sup_{|\operatorname{Im}s|=T,\,s\in S}|F(s)|$ by the ML estimate, Theorem P5.7.73. By (ii) $E_{T_j}\to0$. By the inversion theorem, the left side tends to $f(x)$ as $T\to\infty$, since the integral over the whole line converges absolutely. The first integral on the right tends to $\frac1{2\pi i}\int_{d-i\infty}^{d+i\infty}F(s)x^{-s}ds=:R_d(x)$, which is absolutely convergent by (iii) and satisfies the bound since $|x^{-s}|=x^{-d}$ there. Hence the residue sums over $|\operatorname{Im}\rho|<T_j$ converge, and $f(x)=R_d(x)-\lim_j\sum\operatorname{Res}$. For $d<c$ the right edge of the rectangle is now the line $\operatorname{Re}s=c$, and the same computation gives $f(x)=+\sum\operatorname{Res}+R_d(x)$. $\square$

### Examples

The zeta function at the non-positive integers comes from the poles of $\Gamma(s)\zeta(s)$. By the sum rule, the function $f(x)=1/(e^x-1)=\sum_{k\ge1}e^{-kx}$ has transform $F(s)=\Gamma(s)\zeta(s)$ on $\langle1,\infty\rangle$, where $\zeta(s)=\sum k^{-s}$ converges for $\operatorname{Re}s>1$. The function $f$ is $O(e^{-x})$ at $\infty$, so $\beta=\infty$. At $0$ the Bernoulli numbers of Definition P5.3.1 give $x/(e^x-1)=\sum_{k\ge0}B_kx^k/k!$, a power series with a positive radius of convergence (the function is analytic at $0$, and the nearest zeros of $e^x-1$ other than $0$ are $\pm2\pi i$). So $f(x)=\sum_{k\ge0}B_kx^{k-1}/k!$ near $0$, the remainder after the terms with $k<m$ is $O(x^{m-1})$ on $(0,1]$, and part (a) of the direct mapping theorem applies with $a_k=k-1$, $\alpha=1=-a_0$. It shows that $\Gamma(s)\zeta(s)$ continues to a meromorphic function on the whole plane, whose poles are at most simple poles at the points $s=1-k$, $k\ge0$, with residue $B_k/k!$ there (no pole where $B_k=0$).

Now $\zeta(s)=F(s)/\Gamma(s)$, and $1/\Gamma$ is entire with simple zeros at $0,-1,-2,\dots$ (part (b) of Theorem P5.11.14), so $\zeta$ continues to a meromorphic function on $\mathbb C$ with its only possible pole at $s=1$. At $s=1$ the residue is $B_0/0!\cdot1/\Gamma(1)=1$. At $s=-n$ with $n\ge0$ the function $\Gamma$ has a simple pole and $F$ has at most a simple pole, and dividing the residues gives
$$\zeta(-n)=\frac{B_{n+1}/(n+1)!}{(-1)^n/n!}=(-1)^n\frac{B_{n+1}}{n+1},$$
which is $0$ when $B_{n+1}=0$. By item 5 of Theorem P5.3.4, $B_k=0$ for odd $k\ge3$ (equivalently, $x/(e^x-1)+x/2=\frac x2\coth\frac x2$ is even). So $\zeta(-2m)=0$ for $m\ge1$ and $\zeta(0)=-\frac12$, $\zeta(-1)=-\frac1{12}$, $\zeta(-3)=\frac1{120}$, $\zeta(-5)=-\frac1{252}$. A computation of the continued function $\zeta$ at $40$ digits agrees with these values and with $\zeta(-7)=\frac1{240}$ to every digit.

A double pole of the transform gives a logarithm in the expansion. Let $f(x)=\int_0^\infty e^{-t-x/t}\,dt/t$. This is the multiplicative convolution of $e^{-x}$ with itself (Exercise 11.1-7), so $f^*(s)=\Gamma(s)^2$ on $\langle0,\infty\rangle$. By part (d) of the gamma theorem, $\Gamma(s)^2$ decays like $|t|^{2N}e^{-\pi|t|}$ on every vertical strip of bounded width, so the converse mapping theorem applies to every shift to the left with all heights $T$. At $s=-k$, write $\varepsilon=s+k$; then $\Gamma(s)=\frac{(-1)^k}{k!}(\varepsilon^{-1}+H_k-\gamma+O(\varepsilon))$ and
$$\Gamma(s)^2=\frac1{(k!)^2}\Bigl(\frac1{\varepsilon^2}+\frac{2(H_k-\gamma)}\varepsilon+O(1)\Bigr).$$
Formula (1) with $\rho=-k$ gives the residue $\frac{x^k}{(k!)^2}\bigl(2(H_k-\gamma)-\ln x\bigr)$, and so
$$f(x)=\sum_{k=0}^{m-1}\frac{x^k}{(k!)^2}\bigl(2H_k-2\gamma-\ln x\bigr)+R_{-m+1/2}(x),\qquad|R|\le\frac{x^{m-1/2}}{2\pi}\int|\Gamma(\tfrac12-m+it)|^2dt.$$
The numbers at $x=0.1$ computed with $30$ digits are as follows. The function is $f(0.1)=1.4734741956$. With $m=1$ the sum is $1.1481537632$ and the error is $0.3253204324$, below the bound $0.4384$ given by $\int|\Gamma(-\frac12+it)|^2dt=8.7103$. With $m=2$ the sum is $1.4629691395$ and the error is $0.0105050561$, below the bound $0.01868$ given by $\int|\Gamma(-\frac32+it)|^2dt=3.7125$. With $m=3$ the error is $0.0001346717$. In each case the error is close to the next term of the series, $0.31482$, $0.010370$ and $0.00013375$. On the right, the transform has no pole in $\operatorname{Re}s>0$, and a shift to any $d>0$ gives $f(x)=O(x^{-d})$ for every $d$ as $x\to\infty$. At $x=100$ the value is $f(100)=1.148\cdot10^{-9}$, below $x^{-4}=10^{-8}$.

### Exercises

Exercises 1 to 3 apply the two theorems to transforms from Section 11.1, and Exercises 4 and 5 compute values of the zeta function and of the alternating zeta function from the poles of their transforms. Exercise 6 is an asymptotic series that diverges, and Exercise 7 is the behaviour of the double-pole example at $\infty$.

1. [M15] The transform of $\ln(1+x)$ is $\pi/(s\sin\pi s)$ on $\langle-1,0\rangle$ (Exercise 11.1-5). Read from its poles the expansion of $\ln(1+x)$ at $0$ and at $\infty$. Compare $\ln(1+x)$ at $x=100$ with $\ln x+\frac1x-\frac1{2x^2}$.
2. [M20] For real $c>0$ the transform of $(1+x)^{-c}$ is $\Gamma(s)\Gamma(c-s)/\Gamma(c)$ on $\langle0,c\rangle$ (Exercise 11.1-2). Find the expansions of $(1+x)^{-c}$ at $0$ and at $\infty$ from the poles, and identify the first with the binomial series.
3. [M18] Let $f(x)=e^{-x}\ln x$. Show that $f^*(s)=\Gamma'(s)$, and use part (a) of the direct mapping theorem to find the principal part of $\Gamma'(s)$ at $s=-k$. Check it against the expansion of $\Gamma$ at $-k$.
4. [M22] Prove $\zeta(-2m)=0$ and $\zeta(1-2m)=-B_{2m}/(2m)$ for $m\ge1$ from the poles of $\Gamma(s)\zeta(s)$, and evaluate $\zeta(-7)$, given $B_8=-\frac1{30}$.
5. [M22] Let $\eta(s)=\sum_{k\ge1}(-1)^{k-1}k^{-s}$. Show that $1/(e^x+1)=1/(e^x-1)-2/(e^{2x}-1)$, deduce that its transform is $\Gamma(s)\eta(s)$ with $\eta(s)=(1-2^{1-s})\zeta(s)$ on $\langle0,\infty\rangle$, and find $\eta(0)$, $\eta(-1)$ and $\eta(-3)$ from the Taylor series of $1/(e^x+1)$ at $0$.
6. [M26] The function $f(x)=\int_0^\infty e^{-xt}\,dt/(1+t)$ has transform $\Gamma(s)\,\pi/\sin\pi s=\Gamma(s)^2\Gamma(1-s)$ on $\langle0,1\rangle$. Derive $f(x)\sim\sum_{k\ge1}(-1)^{k-1}(k-1)!\,x^{-k}$ at $\infty$, with the error after $n$ terms of order $x^{-n-1/2}$, and find the first three terms of $f$ at $0$ from the poles at $s=0,-1,-2$. Why does the series at $\infty$ diverge? Compare with $f(10)$ and $f(0.01)$.
7. [M24] Show that the function $f$ of the double-pole example is $O(x^{-d})$ as $x\to\infty$ for every $d>0$. Using $\int_{-\infty}^\infty|\Gamma(d+it)|^2dt=2\pi\,\Gamma(2d)/4^{d}$ (apply Exercise 11.1-6 to $f=h=x^{d-1/2}e^{-x}$), evaluate the bound for $d=4$ and compare it at $x=100$ with the value of $f(100)$.

### Lean

Mathlib has the Mellin transform and its inversion, the gamma function with its poles and the derivative at $1$, and for the zeta function the value $\zeta(0)=-\frac12$ (`riemannZeta_zero`), the vanishing at the negative even integers (`riemannZeta_neg_two_mul_nat_add_one`), the residue at $1$ (`riemannZeta_residue_one`), and the formula $\zeta(-k)=(-1)^kB_{k+1}/(k+1)$ for the Bernoulli numbers (`riemannZeta_neg_nat_eq_bernoulli`). These are the numbers that the example derives from the poles of $\Gamma(s)\zeta(s)$; Mathlib reaches them by other means and not through the transform. The two mapping theorems, as statements about asymptotic expansions from the poles of $f^*$, are not in Mathlib or in the project.

Lean: no statement in the project (not yet stated) for the direct and converse mapping theorems.

### Notes and history

The names direct mapping and converse mapping are those of Flajolet, Gourdon and Dumas, who set out the method of this section in 1995 for harmonic sums. The derivation of the zeta values from the poles of $\Gamma(s)\zeta(s)$ goes back to Riemann's representation of $\zeta$ by an integral of $1/(e^x-1)$, which is the first use of the transform of this chapter. The proof of the converse theorem is the contour argument of the classical inverse Laplace transform, and no estimate beyond the vertical decay of $F$ is needed.
