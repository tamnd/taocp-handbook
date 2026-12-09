---
title: Harmonic sums and their fluctuations
follows: "5.2.5"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.6, dBr81:3.7, GrKn90:2.3]
requires: [P2, P3, P5.3, P5.4, P5.7, P5.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Harmonic sums and their fluctuations

### Statement

The cost of radix exchange sorting, the size of a trie and the harmonic numbers have a common shape: a sum over $k$ of one function of $x$ taken at a scale $\mu_k$ that depends on $k$ in a regular way. For the harmonic numbers $H_x=\sum_{k\ge1}\frac1k\cdot\frac{x/k}{1+x/k}$ the scales are $1/k$, and for a trie the scales are $2^{-k}$. The rule of calculation for sums of dilations turns such a sum into a product of two functions of $s$, one that knows the shape of a single term and one that knows only the scales.

**Definition P5.11.23 (harmonic sum).** Let $g:(0,\infty)\to\mathbb C$ be piecewise continuous, let $\lambda_k\in\mathbb C$ and $\mu_k>0$ for $k$ in a countable index set $K$. The function
$$G(x)=\sum_{k\in K}\lambda_k\,g(\mu_kx)$$
is the *harmonic sum* with *kernel* $g$, *amplitudes* $\lambda_k$ and *frequencies* $\mu_k$. The *Dirichlet series* of the sum is $\Lambda(s)=\sum_k\lambda_k\mu_k^{-s}$.

Node: none · Lean: not yet stated

By rule (e) of Section 11.1, $G^*(s)=g^*(s)\Lambda(s)$ in the common domain of convergence.

**Example P5.11.24.** For $G(x)=\sum_{k\ge1}(1-e^{-x/2^k})$ the kernel is $g(y)=1-e^{-y}$, with $\lambda_k=1$ and $\mu_k=2^{-k}$. The Dirichlet series is $\Lambda(s)=\sum_{k\ge1}2^{ks}=2^s/(1-2^s)$ for $\operatorname{Re}s<0$. The kernel satisfies $g(y)\le y$ at $0$ and $g(y)\to1$ at $\infty$, so its strip is $\langle-1,0\rangle$, and $g'=e^{-y}$ has transform $\Gamma$, so rule (d) of Section 11.1 gives $g^*(s-1)=-\Gamma(s)/(s-1)$, that is $g^*(s)=-\Gamma(s+1)/s=-\Gamma(s)$ on $\langle-1,0\rangle$. Hence $G^*(s)=-\Gamma(s)\,2^s/(1-2^s)$ on $\langle-1,0\rangle$.

**Example P5.11.25.** For $x>0$ the harmonic number is $H_x=\sum_{k\ge1}\bigl(\frac1k-\frac1{k+x}\bigr)=\sum_{k\ge1}\frac1k\,g(x/k)$ with $g(y)=y/(1+y)$, $\lambda_k=1/k$, $\mu_k=1/k$. The kernel has transform $-\pi/\sin\pi s$ on $\langle-1,0\rangle$ (Section 11.1), and $\Lambda(s)=\sum_kk^{-1}k^{s}=\zeta(1-s)$ for $\operatorname{Re}s<0$. Hence $H_x$ has the transform $-\pi\,\zeta(1-s)/\sin\pi s$ on $\langle-1,0\rangle$. The Dirichlet series of the coefficients is the zeta function, and that is how the zeta function enters the asymptotics of $H_x$.

The next statement is a combination of rule (e) and the converse mapping theorem. It says where the terms of the expansion of a harmonic sum come from: a pole of $g^*$ is produced by the expansion of the kernel at $0$ or at $\infty$, and a pole of $\Lambda$ is produced by the way the amplitudes and frequencies are arranged.

**Theorem P5.11.26 (asymptotics of harmonic sums).** Let $G=\sum_k\lambda_kg(\mu_kx)$ be a harmonic sum satisfying the hypotheses of rule (e) on a strip $\langle a',b'\rangle$, with $g$ continuous, and let $c\in(a',b')$ with $G^*=g^*\Lambda$ integrable on $\operatorname{Re}s=c$. If $g^*\Lambda$ satisfies the hypotheses (i) to (iii) of Theorem P5.11.20 for a line $\operatorname{Re}s=d$, then
$$G(x)=\mp\sum_\rho\operatorname{Res}_{s=\rho}\,g^*(s)\Lambda(s)x^{-s}+O(x^{-d}),$$
with the sign convention and the meaning of the sum as in that theorem.

Node: none · Lean: not yet stated

A function $g^*$ with a pole at $\rho$ and a function $\Lambda$ with a pole at the same $\rho$ give a double pole, and with it a term $x^{-\rho}\ln x$; this is how the logarithms in the asymptotics of $H_x$ and of the examples below arise.

The zeta function enters the Dirichlet series of the harmonic numbers, and the proof that the remainder is small needs an estimate for $\zeta$ on vertical lines to the right of the pole. The estimate comes from the integral representation of $\zeta$ by the fractional part, which also gives $\gamma$ as the constant term of $\zeta$ at its pole.

**Lemma P5.11.27 (the zeta function to the left of $1$).** The function $\zeta(s)=\sum_{n\ge1}n^{-s}$, $\operatorname{Re}s>1$, extends to a meromorphic function on $\operatorname{Re}s>-1$ whose only pole is a simple pole at $s=1$. It satisfies $\zeta(s)=\frac1{s-1}+\gamma+O(s-1)$ near $s=1$, and for $\operatorname{Re}s=\sigma>-1$, $s\ne1$,
$$|\zeta(s)|\le\frac{|s|}{|s-1|}+\frac12+\frac{|s||s+1|}{8(\sigma+1)}.$$

Node: none · Lean: `tendsto_riemannZeta_sub_one_div`, `riemannZeta_residue_one`, from Mathlib

Now the case that Chapter 12 uses. Take the frequencies $\mu_k=\rho^{-k}$ with a base $\rho>1$ and the amplitudes $\lambda_k=\rho^{ak}$, for $k\ge0$:
$$G(x)=\sum_{k\ge0}\rho^{ak}\,g\bigl(x/\rho^k\bigr).\tag{2}$$
Then $\Lambda(s)=\sum_{k\ge0}\rho^{k(a+s)}=\frac1{1-\rho^{s+a}}$ for $\operatorname{Re}s<-a$, and this function has poles at all the points
$$s_k=-a+\frac{2\pi ik}{\ln\rho},\qquad k\in\mathbb Z,$$
equally spaced on the vertical line $\operatorname{Re}s=-a$. Each of them gives a term $x^{a}e^{-2\pi ik\log_\rho x}$, which is a periodic function of $\log_\rho x$. The sum of these terms is a periodic fluctuation, and its Fourier coefficients are values of $g^*$ at the points $s_k$.

**Theorem P5.11.28 (geometric harmonic sums).** Let $\rho>1$ and $a$ be real, let $g$ be continuous on $(0,\infty)$ with fundamental strip $\langle\alpha,\beta\rangle$, where $\alpha<-a<\beta$, and suppose $|g(y)|\le Cy^{-\sigma_0}$ for all $y>0$, for some $\sigma_0\in(\alpha,-a)$. Then $G$ of (2) converges absolutely, and
$$G^*(s)=\frac{g^*(s)}{1-\rho^{s+a}}\qquad(\alpha<\operatorname{Re}s<-a).$$
Let $c\in(\alpha,-a)$ and $d>-a$, and suppose that $g^*$ continues to a function that is meromorphic on a neighbourhood of the strip $c\le\operatorname{Re}s\le d$ and has no poles on its boundary lines, and that $|g^*(\sigma+it)|\le C'(1+|t|)^{-2}$ for $c\le\sigma\le d$ and $|t|\ge t_0$. Then, as $x\to\infty$,
$$G(x)=-\sum_{\varrho}\operatorname{Res}_{s=\varrho}\frac{g^*(s)\,x^{-s}}{1-\rho^{s+a}}+O(x^{-d}),$$
the sum being over the poles $\varrho$ of $g^*(s)/(1-\rho^{s+a})$ with $c<\operatorname{Re}\varrho<d$, and the poles of the denominator contribute as follows. At every $s_k$ at which $g^*$ is analytic, the term is
$$\frac{g^*(s_k)}{\ln\rho}\,x^{a}\,e^{-2\pi ik\log_\rho x}.$$
At every other pole of the quotient, the residue is computed by formula (1) of Section 11.2.

Node: none · Lean: not yet stated

If $g^*$ is analytic on the line $\operatorname{Re}s=-a$ the terms at $s_k$ add up to a function of period $1$ in the variable $\log_\rho x$.

**Corollary P5.11.29 (fluctuation).** Let $g$ be real-valued and satisfy the hypotheses of the theorem, and let $g^*$ be analytic on the line $\operatorname{Re}s=-a$ and have no pole in $-a<\operatorname{Re}s<d$. Then
$$G(x)=x^aP(\log_\rho x)+O(x^{-d}),\qquad P(u)=\sum_{k\in\mathbb Z}c_ke^{-2\pi iku},\quad c_k=\frac{g^*(s_k)}{\ln\rho},$$
where $P$ is continuous with period $1$ and real, the series converges absolutely, and $c_{-k}=\overline{c_k}$. The mean of $P$ over a period is $c_0=g^*(-a)/\ln\rho$. The $k$-th harmonic of $P$ is $2|c_k|\cos(2\pi ku-\arg c_k)$, of amplitude
$$2|c_k|=\frac2{\ln\rho}\Bigl|g^*\Bigl(-a+\frac{2\pi ik}{\ln\rho}\Bigr)\Bigr|.$$
If $g^*(s_k)\ne0$ for some $k\ne0$ then $P$ is not constant and $x^{-a}G(x)$ has no limit as $x\to\infty$.

Node: none · Lean: not yet stated

The amplitudes are small because $g^*$ decays quickly on vertical lines. For the kernels of this chapter $g^*$ is a product of gamma factors, and then the exact moduli of Section 11.1 give the amplitudes in closed form.

**Example P5.11.30.** The maximum of geometric variables. For $g(y)=1-e^{-y}$, $a=0$, $\rho=2$ and $k\ge0$ the sum is $G_0(x)=\sum_{k\ge0}(1-e^{-x/2^k})$, with transform $G_0^*(s)=-\Gamma(s)/(1-2^s)$ on $\langle-1,0\rangle$. The poles on the line $\operatorname{Re}s=0$ are $s_k=2\pi ik/\ln2$. At $s_0=0$ the factor $\Gamma(s)=\frac1s-\gamma+O(s)$ and the denominator $1-2^s=-s\ln2\,(1+\frac12s\ln2+O(s^2))$ give a double pole,
$$G_0^*(s)=\frac1{\ln2}\Bigl(\frac1{s^2}-\frac{\gamma+\frac12\ln2}{s}+O(1)\Bigr),$$
and formula (1) gives the residue of $G_0^*(s)x^{-s}$ as $-\frac1{\ln2}(\ln x+\gamma+\frac12\ln2)$. At $s_k$, $k\ne0$, the pole is simple and the term is $-\Gamma(s_k)e^{-2\pi ik\log_2x}/\ln2$. No other pole has $\operatorname{Re}s\ge0$, and $\Gamma(s)$ decays on every vertical line, so every $d>0$ is allowed and
$$G_0(x)=\log_2x+\frac\gamma{\ln2}+\frac12+P(\log_2x)+O(x^{-d}),\qquad P(u)=-\frac1{\ln2}\sum_{k\ne0}\Gamma\Bigl(\frac{2\pi ik}{\ln2}\Bigr)e^{-2\pi iku}.$$
The sum $\sum_{k\ge1}(1-e^{-x/2^k})$ is $G_0(x)-(1-e^{-x})$, and so it equals $\log_2x+\gamma/\ln2-\frac12+P(\log_2x)+O(x^{-d})$. By the exact moduli, $|\Gamma(iy)|^2=\pi/(y\sinh\pi y)$, the first harmonic has amplitude
$$\frac2{\ln2}\sqrt{\frac{\pi}{y\sinh\pi y}},\qquad y=\frac{2\pi}{\ln2},$$
which is $1.5731577\cdot10^{-6}$. The mean value is $\gamma/\ln2-\frac12=0.3327461773$.

**Example P5.11.31.** The size of a trie. Let $g(y)=1-(1+y)e^{-y}$ and $G(x)=\sum_{k\ge0}2^kg(x/2^k)$, so $a=1$ and $\rho=2$. For a binary trie built from a random number of keys, Poisson with mean $x$, with each key an independent sequence of fair bits, the number of keys that reach a fixed node at depth $k$ is Poisson with mean $x/2^k$, so the node is internal with probability $g(x/2^k)$, and $G(x)$ is the expected number of internal nodes. The kernel is $\sim y^2/2$ at $0$ and $\to1$ at $\infty$, so its strip is $\langle-2,0\rangle$. Since $g'=ye^{-y}$ has transform $\Gamma(s+1)$, rule (d) gives $g^*(s)=-\Gamma(s+2)/s$ on $\langle-2,0\rangle$, and
$$G^*(s)=-\frac{\Gamma(s+2)}{s\,(1-2^{s+1})}\qquad(-2<\operatorname{Re}s<-1).$$
The poles to the right of the strip are $s_k=-1+2\pi ik/\ln2$ and $s=0$. At $s=0$ the residue is $-\Gamma(2)/(1-2)=1$, so the term is $-1$. At $s_k$ the coefficient is $c_k=g^*(s_k)/\ln2=-\Gamma(1+\chi_k)/\bigl((\chi_k-1)\ln2\bigr)$ with $\chi_k=2\pi ik/\ln2$. Since $\Gamma(s+2)$ decays exponentially on vertical lines, every $d$ is allowed:
$$G(x)=\frac x{\ln2}+x\,P_1(\log_2x)-1+O(x^{-d}),\qquad P_1(u)=\sum_{k\ne0}c_ke^{-2\pi iku}.$$
The mean of the count per key is $1/\ln2=1.4426950409$. The first harmonic has amplitude
$$2|c_1|=\frac2{\ln2}\cdot\frac{\sqrt{\pi y/\sinh\pi y}}{\sqrt{1+y^2}}=1.5636715\cdot10^{-6},\qquad y=\frac{2\pi}{\ln2},$$
since $|\Gamma(1+iy)|^2=\pi y/\sinh\pi y$ and $|\chi_1-1|^2=1+y^2$.

**Example P5.11.32.** The harmonic numbers. The transform $-\pi\zeta(1-s)/\sin\pi s$ of $H_x$ lives on $\langle-1,0\rangle$. The sine has simple zeros at all integers and $\zeta(1-s)$ has its pole at $s=0$. Near $s=0$ one has $-\pi/\sin\pi s=-\frac1s+O(s)$ and $\zeta(1-s)=-\frac1s+\gamma+O(s)$ by the Lemma, so $H^*(s)=\frac1{s^2}-\frac\gamma s+O(1)$, and the residue of $H^*(s)x^{-s}$ at $0$ is $-\ln x-\gamma$. At $s=1$, $-\pi/\sin\pi s=\frac1{s-1}+O(s-1)$ and the residue of $H^*(s)x^{-s}$ is $\zeta(0)x^{-1}=-\frac1{2x}$. By the Lemma $\zeta(1-s)$ grows at most polynomially on $\operatorname{Re}s<2$, while $1/\sin\pi s$ decays like $e^{-\pi|t|}$. The theorem of this section, with $c=-\frac12$ and any $d\in(1,2)$, gives
$$H_x=\ln x+\gamma+\frac1{2x}+O(x^{-d}),\qquad1<d<2.$$
At $x=10$ the error is $H_{10}-\ln10-\gamma-\frac1{20}=-8.325\cdot10^{-4}$. The next pole, at $s=2$, lies on the line where the Lemma stops. Its residue involves $\zeta(-1)=-\frac1{12}$ (Section 11.2) and gives the term $-\frac1{12x^2}=-8.333\cdot10^{-4}$, which matches the error to three digits.

### Proof

*Proof of the theorem on harmonic sums.* The hypotheses of rule (e) give $G^*=g^*\Lambda$ on $\langle a',b'\rangle\cap\{\sum|\lambda_k|\mu_k^{-\operatorname{Re}s}<\infty\}$, and $G$ is continuous when $g$ is, since the series converges uniformly on compact sets by the bound $Cx^{-\sigma_0}\sum_k|\lambda_k|\mu_k^{-\sigma_0}$ of rule (e). The theorem is then Theorem P5.11.20 applied to $F=g^*\Lambda$. $\square$

*Proof of the lemma.* For $\operatorname{Re}s>1$, $\int_1^\infty\lfloor x\rfloor x^{-s-1}dx=\sum_{n\ge1}n\int_n^{n+1}x^{-s-1}dx=\frac1s\sum_{n\ge1}n\bigl(n^{-s}-(n+1)^{-s}\bigr)=\frac1s\zeta(s)$; the last step is summation by parts, with $\sum_{n\le N}n(n^{-s}-(n+1)^{-s})=\sum_{n\le N}n^{-s}-N(N+1)^{-s}$ and $N(N+1)^{-s}\to0$. With $\lfloor x\rfloor=x-\{x\}$ and $\int_1^\infty x^{-s}dx=\frac1{s-1}$,
$$\zeta(s)=\frac s{s-1}-s\int_1^\infty\{x\}x^{-s-1}dx.\tag{3}$$
Write $\{x\}=\frac12+(\{x\}-\frac12)$ and $B(x)=\int_1^x(\{u\}-\frac12)\,du$. The integral of $\{u\}-\frac12$ over a unit interval vanishes, so $B(n)=0$ for integers $n$, and on $[n,n+1]$ with $t=x-n$ one has $B(x)=-\frac12t(1-t)$, so $|B|\le\frac18$. For $\operatorname{Re}s>0$, $\int_1^\infty\frac12x^{-s-1}dx=\frac1{2s}$, and integration by parts gives $\int_1^\infty(\{x\}-\frac12)x^{-s-1}dx=(s+1)\int_1^\infty B(x)x^{-s-2}dx$, the boundary terms vanishing because $B(1)=0$ and $B$ is bounded. So
$$\zeta(s)=\frac s{s-1}-\frac12-s(s+1)\int_1^\infty B(x)\,x^{-s-2}dx.\tag{4}$$
The integral in (4) converges absolutely and defines an analytic function for $\operatorname{Re}s>-1$, with modulus at most $\frac1{8(\sigma+1)}$. Both sides of (4) are analytic on $\operatorname{Re}s>-1$ except at $s=1$ and agree for $\operatorname{Re}s>1$, so (4) gives the continuation, and the bound follows from $|s/(s-1)|$ and the other two terms. At $s=1$, $\frac s{s-1}=\frac1{s-1}+1$ and (3) gives $\zeta(s)-\frac1{s-1}=1-s\int_1^\infty\{x\}x^{-s-1}dx\to1-\int_1^\infty\{x\}x^{-2}dx$ as $s\to1^+$. This is $\gamma$: for an integer $n\ge2$, $\int_1^n\lfloor x\rfloor x^{-2}dx=\sum_{k=1}^{n-1}k\bigl(\frac1k-\frac1{k+1}\bigr)=H_n-1$, and $\lfloor x\rfloor=x-\{x\}$ gives $H_n-1=\ln n-\int_1^n\{x\}x^{-2}dx$, so $H_n-\ln n=1-\int_1^n\{x\}x^{-2}dx\to\gamma$ by Definition P5.3.35. $\square$

*Proof of the theorem on geometric harmonic sums.* With $\lambda_k=\rho^{ak}$, $\mu_k=\rho^{-k}$ the rule (e) hypothesis is $\sum_k\rho^{k(a+\sigma_0)}<\infty$, which holds because $\sigma_0<-a$, and so $G$ converges and $G^*=g^*\Lambda$ for $\operatorname{Re}s<-a$ with $\Lambda=\sum_k\rho^{k(s+a)}=1/(1-\rho^{s+a})$. The conditions of the converse mapping theorem for $F=g^*/(1-\rho^{s+a})$ are verified in turn. The denominator vanishes exactly at the points $s_k$ of the line $\operatorname{Re}s=-a$, which lies strictly between the lines $c$ and $d$, so $F$ is meromorphic near the strip with no poles on its boundary lines. On the line $\operatorname{Re}s=c$ one has $|1-\rho^{s+a}|\ge1-\rho^{c+a}>0$ and on $\operatorname{Re}s=d$, $|1-\rho^{s+a}|\ge\rho^{d+a}-1>0$, and with the decay of $g^*$ this makes $F$ integrable on both lines, which gives (iii) and the integrability on the line $c$. Let $T_j=(2j+1)\pi/\ln\rho$ for $j$ large. At height $\pm T_j$, $\rho^{s+a}=\rho^{\sigma+a}e^{\pm i(2j+1)\pi}=-\rho^{\sigma+a}$, so $|1-\rho^{s+a}|=1+\rho^{\sigma+a}\ge1$; the heights are not heights of any $s_k$, and for $T_j>t_0$ not of a pole of $g^*$ either, since $g^*$ is bounded by $C'(1+|t|)^{-2}$ there, so $\sup|F|\le C'(1+T_j)^{-2}\to0$. So all conditions of the converse mapping theorem hold. The residues at the points $s_k$ where $g^*$ is analytic follow from $\frac d{ds}(1-\rho^{s+a})=-\ln\rho\cdot\rho^{s+a}=-\ln\rho$ at $s_k$: $F(s)\sim-g^*(s_k)/(\ln\rho\,(s-s_k))$, and the converse theorem takes minus the residue of $F(s)x^{-s}$, which is $g^*(s_k)x^{-s_k}/\ln\rho=\frac{g^*(s_k)}{\ln\rho}x^ae^{-2\pi ik\log_\rho x}$. $\square$

*Proof of the corollary.* Under the extra hypotheses no pole of $g^*$ lies in $-a\le\operatorname{Re}s<d$, so the poles in $c<\operatorname{Re}s<d$ are the $s_k$, and the theorem gives $G(x)=x^a\sum_kc_ke^{-2\pi ik\log_\rho x}+O(x^{-d})$, the sum being the limit of the sums over $|k|<T_j\ln\rho/2\pi$. Since $|g^*(s_k)|\le C'(1+2\pi|k|/\ln\rho)^{-2}$ the series converges absolutely and uniformly, and $P$ is continuous with period $1$. When $g$ is real, $g^*(\bar s)=\overline{g^*(s)}$, hence $c_{-k}=\overline{c_k}$, $P$ is real and $c_ke^{-2\pi iku}+c_{-k}e^{2\pi iku}=2|c_k|\cos(2\pi ku-\arg c_k)$. The mean is $c_0$ because $\int_0^1e^{-2\pi iku}du=0$ for $k\ne0$. If $x^{-a}G(x)$ had a limit $L$, then for every $u\in[0,1)$ the points $x_n=\rho^{u+n}$ satisfy $x_n^{-a}G(x_n)=P(u)+O(x_n^{-d-a})\to P(u)$, so $P(u)=L$ for all $u$, and then $c_k=\int_0^1P(u)e^{2\pi iku}du=0$ for $k\ne0$. $\square$

### Examples

**The amplitudes for other bases.** The kernel $g(y)=1-e^{-y}$ with $a=0$ and a base $\rho$ gives the first harmonic of amplitude $\frac2{\ln\rho}\sqrt{\pi/(y\sinh\pi y)}$ with $y=2\pi/\ln\rho$, by the same computation as for $\rho=2$. The values, and the first Fourier coefficient of $\sum_{k\ge1}(1-e^{-x/\rho^k})-\log_\rho x$ computed from samples of this function over one period at $x\approx10^6$ (a $64$-point rule, with $30$ digits), are as follows, and they agree to all the digits printed.

| base $\rho$ | $y=2\pi/\ln\rho$ | amplitude of the first harmonic |
|---|---|---|
| 2 | 9.0647 | $1.573158\cdot10^{-6}$ |
| 3 | 5.7192 | $2.393514\cdot10^{-4}$ |
| 4 | 4.5324 | $1.374611\cdot10^{-3}$ |
| 16 | 2.2662 | $3.416852\cdot10^{-2}$ |

The amplitude grows very fast with $\rho$, because $\ln\rho$ in the denominator of $y$ moves $y$ toward $0$, where $\Gamma(iy)$ is large. For $\rho=2$ the fluctuation is invisible in a table of five digits, and it is the reason that Chapter 12 has to carry the term $P$ and not just a constant.

**A trie in base $b$.** The same computation with $2$ replaced by $b$ gives, for $G(x)=\sum_{k\ge0}b^kg(x/b^k)$ with $g(y)=1-(1+y)e^{-y}$, $G(x)=x/\ln b+xP_b(\log_bx)-\frac1{b-1}+O(x^{-d})$: the residue at $s=0$ is $-\Gamma(2)/(1-b)$, so the constant is $-1/(b-1)$ and not $-1$. For $b=3$ the mean is $0.9102392266$ and the first amplitude is $2.357744\cdot10^{-4}$, and for $b=4$ they are $0.7213475204$ and $1.342327\cdot10^{-3}$, computed as above with $100$ digits and $x\approx10^6$.

**A check of the expansion.** In the first example of the section the pole of $\Gamma$ at $s=0$ coincides with $s_0$, and it makes the main term $\log_2x$ instead of a constant. For the sum $\sum_{k\ge1}(1-e^{-x/2^k})$ at $x=1000$ the exact value to $40$ digits is $10.29853142364214853668915485035933475816$, and the right side of the expansion with the harmonics $|k|\le6$ of $P$ agrees with it to $4\cdot10^{-40}$.

**A sum with no fluctuation.** Let $\varphi(y)=ye^{-y}$ and $g(y)=\varphi(y)-2\varphi(y/2)=ye^{-y}-ye^{-y/2}$, with $a=1$, $\rho=2$. The sum telescopes: $\sum_{k=0}^{N}2^kg(x/2^k)=\varphi(x)-2^{N+1}\varphi(x/2^{N+1})=xe^{-x}-xe^{-x/2^{N+1}}$, which tends to $xe^{-x}-x$, so $G(x)=xe^{-x}-x$ exactly. There is no fluctuation. In the transform, $g^*(s)=\Gamma(s+1)(1-2^{s+1})$ on $\langle-2,\infty\rangle$ cancels the denominator, $G^*(s)=\Gamma(s+1)$ has poles only on the real axis, and $g^*(s_k)=0$ for every $k\ne0$, as the Corollary predicts. The mean is $c_0=g^*(-1)/\ln2=-1$, the coefficient of $x$.

### Exercises

Exercises 1, 5, 6 and 9 are applications of the theorem on harmonic sums with a zeta function as the Dirichlet series. Exercise 3 gives the functional equation behind the fluctuations and Exercise 4 uses it to show that there is no limit. Exercises 2 and 7 are computations of the same kind as the examples, and Exercise 8 constructs a sum with no fluctuation.

1. [M20] Let $\Theta(x)=\sum_{n\ge1}e^{-n^2x}$. Show that $\Theta^*(s)=\Gamma(s)\zeta(2s)$ on $\langle\frac12,\infty\rangle$, and that $\Theta(x)=\frac{\sqrt\pi}{2\sqrt x}-\frac12+O(x^{\delta})$ as $x\to0^+$ for every $\delta<\frac12$, by a shift to the left to a line $\operatorname{Re}s=-\delta$ allowed by the Lemma. Compute $\Theta(0.01)$ and $\Theta(0.1)$ and compare with $\frac{\sqrt\pi}{2\sqrt x}-\frac12$.
2. [M20] For $\rho=3,4,16$ compute the amplitude of the first harmonic of $\sum_{k\ge1}(1-e^{-x/\rho^k})-\log_\rho x$ and the mean value $\gamma/\ln\rho-\frac12$.
3. [M20] Show that $G$ of (2) satisfies $G(\rho x)=\rho^aG(x)+g(\rho x)$. Deduce that $H(x)=x^{-a}G(x)$ satisfies $H(\rho x)-H(x)=(\rho x)^{-a}g(\rho x)$, and explain why, when $g(y)=o(y^{a})$ at $\infty$, the increments of $H$ along the sequence $x,\rho x,\rho^2x,\dots$ tend to $0$ quickly. This is the reason for a fluctuation that is periodic in $\log_\rho x$.
4. [M20] Let $S(x)=\sum_{k\ge1}(1-e^{-x/2^k})$ and $E(x)=\sum_{j\ge0}e^{-2^jx}$. Show that $Q(x)=S(x)-\log_2x-E(x)$ satisfies $Q(2x)=Q(x)$, and that if $S(x)-\log_2x$ had a limit as $x\to\infty$ then $Q$ would be constant. Compute $Q(1)$ and $Q(\sqrt2)$ to $12$ digits and conclude that there is no limit, without the Corollary.
5. [M25] Show that $S(x)=\sum_{k\ge1}\frac1k(1-e^{-x/k})$ has transform $-\Gamma(s)\zeta(1-s)$ on $\langle-1,0\rangle$ and $S(x)=\ln x+2\gamma+O(x^{-d})$ for $0<d<2$. Compute $S(10)-\ln10-2\gamma$ and $S(100)-\ln100-2\gamma$.
6. [M22] Find the residues of $-\pi\zeta(1-s)x^{-s}/\sin\pi s$ at $s=2,3,4$, using $\zeta(-1)=-\frac1{12}$, $\zeta(-2)=0$ and $\zeta(-3)=\frac1{120}$, and so predict the terms $-\frac1{12x^2}$ and $\frac1{120x^4}$ of $H_x$. Why does the Lemma not justify them? Check the prediction at $x=10$.
7. [M26] For $b\ge2$ let $N_b(x)=\sum_{k\ge0}b^k\bigl(1-(1+x/b^k)e^{-x/b^k}\bigr)$. Show that $N_b(x)=x/\ln b+xP_b(\log_bx)-\frac1{b-1}+O(x^{-d})$ for every $d$, with the amplitude of the first harmonic $\frac2{\ln b}\sqrt{\frac{\pi y/\sinh\pi y}{1+y^2}}$, $y=2\pi/\ln b$, and evaluate it for $b=4$.
8. [M18] For $\varphi(y)=y^{a}e^{-y}$ and $\rho=2$ build a kernel $g$ so that $G(x)=\varphi(x)-x^a$ in (2), find $g^*$ and check that it vanishes at every $s_k$ with $k\ne0$.
9. [M24] Show that $\sum_{n\ge1}\frac1{n^2+x^2}$ has transform $\frac{\pi\,\zeta(2-s)}{2\sin(\pi s/2)}$ on $\langle0,1\rangle$, and that it equals $\frac\pi{2x}-\frac1{2x^2}+O(x^{-d})$ for $0<d<3$. Compare with the exact value $\frac{\pi}{2x}\coth\pi x-\frac1{2x^2}$ at $x=10$ and at $x=3$.

### Lean

The project has no statement about harmonic sums. Mathlib has the constants that the examples use: the limit of $\zeta(s)-\frac1{s-1}$ as $s\to1$ and the residue of $\zeta$ at $1$, and the gamma function with the reflection formula for the moduli. The Mellin transform of a sum of dilations and the passage to an asymptotic expansion by shifting a contour are not formalised. The numbers in the examples are computed with arbitrary-precision arithmetic and are not Lean theorems.

Lean: no statement in the project (not yet stated) for harmonic sums, the geometric theorem and the fluctuation.

### Notes and history

The name harmonic sum, and the use of the Mellin transform with the direct and converse mappings for such sums, are due to Flajolet, Gourdon and Dumas (1995). The outline of this volume ties the section to the analysis of radix exchange sorting (5.2.5 in Knuth's volume on sorting and searching), to the average depth of a digital tree (6.3) and to the harmonic numbers (1.2.7). Chapter 12 uses the theorem on geometric harmonic sums and its corollary for the digital trees, and the amplitude formula of the corollary for the numerical size of the fluctuations.
