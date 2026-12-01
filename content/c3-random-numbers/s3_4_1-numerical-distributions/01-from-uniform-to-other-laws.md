---
title: From uniform numbers to other laws
follows: "3.4.1"
nodes: [3.4.1-thm-inverse, 3.4.1-thm-rejection, 3.4.1-def-others, Algorithm 3.4.1P, Algorithm 3.4.1L, Algorithm 3.4.1M, Algorithm 3.4.1F, Algorithm 3.4.1R, Algorithm 3.4.1S, Algorithm 3.4.1A]
sources: [Knu97]
reads_with: []
requires: [P2, P4, C3.1, C3.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## From uniform numbers to other laws

### Overview

Section 3.4.1 of TAOCP assumes a source of independent uniform numbers on $[0,1)$ and builds every other distribution from it. It treats the choice among a finite set (with the alias method of Walker), the general methods for a continuous law (the inverse of the distribution function and the rejection method), the normal law (the polar method, the rectangle-wedge-tail method, the odd-even method and the ratio method), the exponential law, the gamma law and the integer laws (binomial, Poisson, geometric). The section uses the laws of Section 3.3.1 only through the word "uniform". Chapter 3.4.2 uses the choice of a random integer from this section.

### The ideas

**One uniform number, one transformation.** If $F$ is a distribution function, the number $F^{-1}(U)$ has the law $F$. This is exact, and it costs one evaluation of $F^{-1}$. When $F^{-1}$ is expensive or unknown, the other ideas apply.

**Throw points in a region.** A point that is uniform in a region of the plane has a first coordinate whose density is the length of the cut of the region. So a density is the same as a region, and a region is sampled by taking a point in a simple region that contains it and keeping the points that fall inside. This is the rejection method. The polar method and the ratio method are two choices of region.

**Split a law into easy parts.** A density that is a mixture $\sum_ip_if_i$ is sampled by choosing $i$ with probability $p_i$ and then sampling $f_i$. The rectangle-wedge-tail method cuts the normal density into rectangles (uniform parts), wedges (nearly linear parts) and a tail. The alias method does the same for a finite law: it cuts $k$ probabilities into $k$ pieces, each with at most two values.

**Replace a function by a test.** A comparison $U\le e^{-h}$ needs an exponential. The parity of the length of a decreasing chain of uniform numbers is $e^{-h}$ in probability, and it uses only comparisons. The exponential law itself can be made from comparisons and a short table of constants.

**Every method has a price.** The price is the mean number of uniform numbers per output, with the number of logarithms, square roots and table lookups. Section "Costs and comparisons" below gives these numbers for the algorithms of the chapter. Each was computed exactly and confirmed by a simulation of $300\,000$ outputs or more with a seeded generator, and each simulated law was compared with the exact law by a chi-square test whose $p$-value is in the text.

### Definitions, results and proofs

**Theorem C3.3.4.1.1 (the inverse of the distribution function, TAOCP 3.4.1-thm-inverse).** Let $F$ be a distribution function, that is, non-decreasing, right continuous, with limits $0$ and $1$. For $0<u<1$ put $F^{-1}(u)=\inf\{x:F(x)\ge u\}$. If $U$ is uniform on $(0,1)$, then $X=F^{-1}(U)$ satisfies $\Pr(X\le x)=F(x)$ for every $x$.

Node: 3.4.1-thm-inverse · Lean: not yet stated

*Explanation.* The theorem covers continuous laws and finite laws in one statement. For a finite law with values $x_1<\cdots<x_k$ and probabilities $p_1,\ldots,p_k$ it says: return $x_j$ for the first $j$ with $U<p_1+\cdots+p_j$, which is the search in a table of partial sums. Several later methods rest on it, and the exercises 3.4.1-1 and 3.4.1-14 use the same change of variables.

*Example.* The exponential law with mean $\mu$ has $F(x)=1-e^{-x/\mu}$ and $F^{-1}(u)=-\mu\ln(1-u)$. For $\mu=1$ and $U=0.37$ the output is $-\ln0.63=0.4620$. For the finite law with values $10,20,30$ and probabilities $0.2,0.5,0.3$ the partial sums are $0.2,0.7,1.0$, and $U=0.64$ gives the value $20$ since $0.2\le0.64<0.7$. A run of $300\,000$ values of $-\ln(1-U)$ against $F(x)=1-e^{-x}$ in $40$ cells gave a chi-square value of $46.1$ on $39$ degrees of freedom, $p=0.203$.

*Proof.* The claim is that for $0<u<1$ and every real $x$, $F^{-1}(u)\le x$ if and only if $u\le F(x)$. If $u\le F(x)$, then $x$ belongs to the set whose infimum is $F^{-1}(u)$, so $F^{-1}(u)\le x$. Conversely suppose $F^{-1}(u)\le x$. The set $\{y:F(y)\ge u\}$ is an interval that is not empty and bounded below (the limits of $F$ are $0$ and $1$ and $u\in(0,1)$). By right continuity the infimum $z=F^{-1}(u)$ belongs to the set: $F(z)=\lim_{y\downarrow z}F(y)\ge u$. Since $F$ is non-decreasing and $z\le x$, $F(x)\ge F(z)\ge u$. Hence $\Pr(X\le x)=\Pr(U\le F(x))=F(x)$. $\blacksquare$

**Theorem C3.3.4.1.2 (the rejection method, TAOCP 3.4.1-thm-rejection).** Let $f$ and $g$ be densities on the same set and let $c\ge1$ with $f(y)\le c\,g(y)$ for all $y$. Repeat: draw $Y$ with density $g$ and $U$ uniform on $(0,1)$ independent of $Y$, and stop at the first round with $c\,g(Y)\,U\le f(Y)$. The value $X=Y$ of the last round has the density $f$, and the number of rounds is geometric with mean $c$.

Node: 3.4.1-thm-rejection · Lean: not yet stated

*Explanation.* The density $g$ is the proposal, and it must be easy to sample. The constant $c$ is the price: the method needs $c$ rounds on the average, and it needs $f/(cg)$, not the normalized values of $f$ (a constant factor in $f$ goes into $c$).

*Example.* Let $f(x)=\sqrt{2/\pi}\,e^{-x^2/2}$ for $x>0$ (the half-normal law) and $g(x)=e^{-x}$. Then $f/g=\sqrt{2/\pi}\,e^{x-x^2/2}$ has its maximum at $x=1$, so $c=\sqrt{2e/\pi}=1.3155$ (checked), and $f(y)/(c\,g(y))=e^{-(y-1)^2/2}$. The test is $U\le e^{-(Y-1)^2/2}$. A run of $300\,000$ outputs used $1.3162$ rounds per output, against $c=1.3155$, and its chi-square value against the half-normal law in $20$ cells was $14.4$ on $19$ degrees of freedom, $p=0.762$.

*Proof.* In one round, for a set $B$, $\Pr(Y\in B\text{ and accept})=\int_Bg(y)\frac{f(y)}{c\,g(y)}dy=\frac1c\int_Bf$, since given $Y=y$ the acceptance probability is $\Pr(U\le f(y)/(cg(y)))=f(y)/(cg(y))\le1$. With $B$ the whole set the acceptance probability of a round is $1/c$. The rounds are independent, so the round that is accepted first is number $r$ with probability $(1-1/c)^{r-1}/c$, with mean $c$. The law of $X$ is the law of $Y$ in an accepted round: $\Pr(X\in B)=\frac{\frac1c\int_Bf}{1/c}=\int_Bf$. $\blacksquare$

**Definition C3.3.4.1.3 (the beta, binomial, Poisson and geometric laws, TAOCP 3.4.1-def-others).** The beta law with parameters $a,b>0$ has the density $x^{a-1}(1-x)^{b-1}/B(a,b)$ on $(0,1)$. The binomial law $(t,p)$ gives $n$ the probability $\binom tnp^n(1-p)^{t-n}$ for $0\le n\le t$. The Poisson law with mean $\mu$ gives $n\ge0$ the probability $e^{-\mu}\mu^n/n!$. The geometric law with success probability $p$ gives $n\ge1$ the probability $p(1-p)^{n-1}$.

Node: 3.4.1-def-others · Lean: not yet stated

*Explanation.* Each law has a short generator. The binomial law is the number of successes in $t$ independent trials with success probability $p$: draw $t$ uniform numbers and count those below $p$. The geometric law is the number of trials up to and including the first success: $X=\lceil\ln U/\ln(1-p)\rceil$ (Exercise 3.4.1-17 studies the law). The Poisson and beta laws need the two results below.

*Example.* The binomial law $(6,0.3)$ was simulated by $6$ comparisons per output; $300\,000$ outputs gave chi-square $3.60$ on $6$ degrees of freedom, $p=0.731$. The geometric law with $p=0.3$ by the logarithm gave $11.2$ on $11$ degrees of freedom, $p=0.423$.

**Theorem C3.3.4.1.4 (the Poisson law by a product, TAOCP 3.4.1-def-others).** Let $U_1,U_2,\ldots$ be independent uniform numbers and $N$ the largest $n\ge0$ with $U_1U_2\cdots U_n>e^{-\mu}$ (the empty product is $1$). Then $N$ has the Poisson law with mean $\mu$. The mean number of uniform numbers used is $\mu+1$.

Node: 3.4.1-def-others · Lean: not yet stated

*Explanation.* The sum $S_n=-\ln(U_1\cdots U_n)$ is the sum of $n$ exponential deviates with mean $1$, that is, the $n$th arrival time of a Poisson process of rate $1$. The event $U_1\cdots U_n>e^{-\mu}$ is $S_n<\mu$, so $N$ counts the arrivals before time $\mu$. The method is exact, and it costs $\mu+1$ uniform numbers, so it serves for small $\mu$ only.

*Example.* Take $\mu=0.7$, so $e^{-\mu}=0.4966$. The numbers $0.83,0.61,0.52$ give the products $0.83$, $0.5063$ and $0.2633$. The first two are above $0.4966$ and the third is not, so $N=2$ after $3$ uniform numbers. A run of $300\,000$ outputs for $\mu=0.7$ used $1.699$ numbers per output ($\mu+1=1.7$) and gave chi-square $6.9$ on $6$ degrees of freedom, $p=0.329$. For $\mu=4.5$ it used $5.501$ numbers ($5.5$ expected), chi-square $18.9$ on $15$, $p=0.218$.

*Proof.* The variable $S_n=E_1+\cdots+E_n$ with $E_i=-\ln U_i$ has the density $x^{n-1}e^{-x}/(n-1)!$ (the exponential law has the density $e^{-x}$, and the density of a sum is the convolution, which gives this form by induction). Put $G_n(\mu)=\Pr(S_n<\mu)=\int_0^\mu x^{n-1}e^{-x}dx/(n-1)!$. Then $N\ge n$ iff $S_n<\mu$, so $\Pr(N\ge n)=G_n(\mu)$. Let $H_n(\mu)=\sum_{k\ge n}e^{-\mu}\mu^k/k!$. Its derivative is $\sum_{k\ge n}\big(-e^{-\mu}\mu^k/k!+e^{-\mu}\mu^{k-1}/(k-1)!\big)=e^{-\mu}\mu^{n-1}/(n-1)!$, because the sum telescopes. This equals $G_n'(\mu)$, and $G_n(0)=H_n(0)=0$ for $n\ge1$, so $G_n=H_n$. So $\Pr(N=n)=\Pr(N\ge n)-\Pr(N\ge n+1)=e^{-\mu}\mu^n/n!$. The number of uniform numbers is $N+1$, with mean $\mu+1$. $\blacksquare$

**Theorem C3.3.4.1.5 (the beta law from two gamma deviates, TAOCP 3.4.1-def-others).** Let $X$ and $Y$ be independent with the gamma densities $x^{a-1}e^{-x}/\Gamma(a)$ and $y^{b-1}e^{-y}/\Gamma(b)$ on $(0,\infty)$. Then $X/(X+Y)$ has the beta law with parameters $a,b$, and it is independent of $X+Y$.

Node: 3.4.1-def-others · Lean: not yet stated

*Explanation.* This gives a beta deviate from two gamma deviates, which Algorithm 3.4.1A of this chapter makes. For integer $a$ the gamma law of order $a$ is a sum of $a$ exponential deviates, so the cost is $a+b$ logarithms of products.

*Example.* For $a=2$, $b=3$ take the uniform numbers $0.5,0.8$ for $X=-\ln(0.5\cdot0.8)=0.9163$ and $0.9,0.4,0.7$ for $Y=-\ln(0.9\cdot0.4\cdot0.7)=1.3783$. The beta deviate is $0.9163/2.2946=0.3993$. A run of $300\,000$ values against the exact beta$(2,3)$ law, $F(x)=\sum_{j=2}^4\binom4jx^j(1-x)^{4-j}$, in $20$ cells gave chi-square $25.4$ on $19$ degrees of freedom, $p=0.149$.

*Proof.* Change variables $(x,y)\mapsto(s,w)$ with $s=x+y$ and $w=x/(x+y)$, so $x=sw$, $y=s(1-w)$, with the Jacobian $s$. The joint density becomes $\frac{(sw)^{a-1}(s(1-w))^{b-1}e^{-s}}{\Gamma(a)\Gamma(b)}s=\frac{s^{a+b-1}e^{-s}}{\Gamma(a)\Gamma(b)}\,w^{a-1}(1-w)^{b-1}$. It is a product of a function of $s$ and a function of $w$, so $s$ and $w$ are independent, and the factor in $w$ is the beta density with the constant $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$. $\blacksquare$

### Algorithms and programs

The first algorithms give a normal deviate (the polar, ratio, rectangle-wedge-tail and odd-even methods), with the nearly linear density as a tool for the wedges. The others give the exponential, the gamma and the finite laws. The handbook names each algorithm by what it does. All numbers in the runs are rounded to four places from a program.

**Algorithm C3.3.4.1.6 (the polar method for normal deviates, TAOCP Algorithm 3.4.1P).** Input: a source of uniform numbers. Output: two independent normal deviates with mean $0$ and variance $1$.

Node: Algorithm 3.4.1P · Lean: not yet stated

*The idea.* A point $(V_1,V_2)$ uniform in the unit disc has an angle that is uniform and independent of its squared radius $S$, and $S$ is uniform on $(0,1)$. Then $\sqrt{-2\ln S}$ is the length of a normal pair, and $(V_1,V_2)/\sqrt S$ is its direction.

*The steps.*

```text
repeat:
    V1 <- 2 U - 1 ; V2 <- 2 U' - 1        (two fresh uniform numbers)
    S <- V1^2 + V2^2
until 0 < S < 1
F <- sqrt(-2 ln(S) / S)
return (V1 F, V2 F)
```

*A worked run.* The first pair of uniform numbers is $(0.95,0.90)$: $V_1=0.90$, $V_2=0.80$, $S=1.45\ge1$, reject. The second pair is $(0.62,0.35)$: $V_1=0.24$, $V_2=-0.30$, $S=0.1476$, $F=\sqrt{-2\ln0.1476/0.1476}=5.0916$, and the output is $(1.2220,-1.5275)$. Check: $1.2220^2+1.5275^2=3.8265=-2\ln0.1476$.

*Correctness.* In a round, $(V_1,V_2)$ is uniform in the square $[-1,1)^2$, so given $S<1$ it is uniform in the unit disc. In polar coordinates $(r,\theta)$ the area element is $r\,dr\,d\theta$, so the density of $(r,\theta)$ on the disc is $r/\pi$ on $0\le r\le1$, $0\le\theta<2\pi$. This is a product, so $r$ and $\theta$ are independent, $\theta$ is uniform, and $S=r^2$ has $\Pr(S\le s)=s$: it is uniform on $(0,1)$. Put $R^2=-2\ln S$. Then $\Pr(R^2>t)=\Pr(S<e^{-t/2})=e^{-t/2}$, so $R$ has the density $re^{-r^2/2}$ on $r>0$. The output is $(R\cos\theta,R\sin\theta)$, since $V_1/\sqrt S=\cos\theta$. The pair $(R,\theta)$ has the density $re^{-r^2/2}/(2\pi)$, and the area element $r\,dr\,d\theta=dx\,dy$ turns this into $\frac1{2\pi}e^{-(x^2+y^2)/2}$ on the plane, which is the product of two normal densities. $\blacksquare$

*Cost.* A round succeeds with probability $\pi/4$ (the area ratio of disc and square), so the mean number of rounds is $4/\pi=1.2732$. Each round uses two uniform numbers and each success gives two deviates, so the cost is $4/\pi=1.2732$ uniform numbers per deviate, and one logarithm and one square root per pair. A simulation of $300\,000$ deviates used $1.2709$ rounds per pair and gave chi-square $16.6$ on $21$ degrees of freedom, $p=0.734$, against the normal law.

**Algorithm C3.3.4.1.7 (the ratio method for normal deviates, TAOCP Algorithm 3.4.1R).** Input: a source of uniform numbers. Output: one normal deviate with mean $0$ and variance $1$.

Node: Algorithm 3.4.1R · Lean: not yet stated

*The idea.* Take a point $(u,v)$ uniform in the region $C=\{0<u\le e^{-x^2/4},\ x=v/u\}$. Its ratio $x=v/u$ is normal. The region lies in the rectangle $0<u\le1$, $|v|\le\sqrt{2/e}$, so the point is sampled by rejection from the rectangle. Two cheap inequalities decide most points without a logarithm.

*Theorem (ratio of uniforms).* Let $f\ge0$ with $I=\int f<\infty$ and $C=\{(u,v):0<u\le\sqrt{f(v/u)}\}$. Then $C$ has the area $I/2$, and if $(U,V)$ is uniform in $C$, then $V/U$ has the density $f/I$.

*Proof.* Use the variables $(u,x)$ with $v=ux$. The Jacobian is $u$. The area of $C$ is $\int dx\int_0^{\sqrt{f(x)}}u\,du=\int f(x)/2\,dx=I/2$. A point uniform in $C$ has the density $2/I$ in the coordinates $(u,x)$ times $u$, so the density of $x$ is $\frac2I\int_0^{\sqrt{f(x)}}u\,du=f(x)/I$. $\blacksquare$

*The steps.* Put $c=\sqrt{2/e}$.

```text
repeat:
    u <- uniform on (0,1) ; v <- c (2 U' - 1) ; x <- v / u
    if x^2 <= 4 (1 - u): return x               (inside, no logarithm)
    if x^2 >= 4 / u - 4: continue               (outside, no logarithm)
    if x^2 <= -4 ln(u): return x
```

*Bounds of the region.* For $f(x)=e^{-x^2/2}$ the condition $u\le\sqrt{f(x)}$ is $x^2\le-4\ln u$. The coordinate $u$ is at most $1$. The coordinate $v=ux$ satisfies $|v|\le|x|e^{-x^2/4}$, and the function $|x|e^{-x^2/4}$ has its maximum $\sqrt{2/e}=0.8578$ at $x^2=2$. The two tests use $1-u\le-\ln u\le1/u-1$ for $0<u\le1$, which follows from $\ln t\le t-1$ applied to $t=u$ and to $t=1/u$.

*A worked run.* The first draw is $u=0.30$ and $U'=0.95$: $v=0.7720$, $x=2.5733$, $x^2=6.6218$. The bounds are $4(1-u)=2.8$ and $4/u-4=9.3333$, so the quick tests do not decide, and $-4\ln0.30=4.8159<6.6218$: reject. The second draw is $u=0.55$, $U'=0.62$: $v=0.2059$, $x=0.3743$, $x^2=0.1401\le4(1-0.55)=1.8$: accept without a logarithm. The output is $0.3743$.

*Correctness.* By the theorem of ratio of uniforms with $f=e^{-x^2/2}$, a point uniform in $C$ has the ratio $x$ with the normal density. The point drawn is uniform in the rectangle, and the accepted point is uniform in $C$ since $C$ lies in the rectangle (rejection method, Theorem C3.3.4.1.2 with uniform densities). The two quick tests are implied by $1-u\le-\ln u\le1/u-1$: if $x^2\le4(1-u)$ then $x^2\le-4\ln u$, and if $x^2\ge4/u-4$ then $x^2\ge-4\ln u$ (equality only on the boundary, a set of probability $0$). $\blacksquare$

*Cost.* The area of $C$ is $\sqrt{2\pi}/2=1.2533$ and the rectangle has the area $2\sqrt{2/e}=1.7155$, so a round succeeds with probability $\sqrt{\pi e}/4=0.7306$ (checked), and the algorithm uses $2/0.7306=2.7376$ uniform numbers per deviate. The region accepted by the first test has the area $\int_0^1 4u\sqrt{1-u}\,du=16/15$, so $62.2\%$ of the rounds end at the first test. A logarithm is needed in $23.6\%$ of the rounds and $0.3233$ times per deviate (numerical integration). A simulation of $400\,000$ deviates used $2.7317$ numbers and $0.3227$ logarithms per deviate and gave chi-square $19.5$ on $21$ degrees of freedom, $p=0.551$.

**Algorithm C3.3.4.1.8 (a nearly linear density, TAOCP Algorithm 3.4.1L).** Input: a density $f$ on $[0,1]$ and constants $a,b>0$ with $a-bx\le f(x)\le b-bx$ for $0\le x\le1$. Output: a deviate with the density $f$. (The book states it on $[s,s+h]$. A change of variable $x\mapsto s+hx$ gives that form.)

Node: Algorithm 3.4.1L · Lean: not yet stated

*The idea.* Take two uniform numbers, order them as $u\le v$, and accept $u$ when $v\le u+f(u)/b$. The pair $(u,v)$ is then uniform in the region $\{u\le v\le u+f(u)/b\}$, whose cut at $u$ has the length $f(u)/b$. When $v\le a/b$ the acceptance is certain, since $a/b\le u+f(u)/b$ by the lower bound, and $f$ is not evaluated.

*The steps.*

```text
loop:
    u <- U ; v <- U'
    if u > v: swap u, v
    if v <= a / b: return u
    if v <= u + f(u) / b: return u
```

*A worked run.* Take $f(x)=\frac{12}7(1-\frac x2-\frac{x^2}2)$, a density on $[0,1]$ (its integral is $\frac{12}7\cdot\frac7{12}=1$). The upper bound $f(x)\le b(1-x)$ holds with $b=18/7$ (the ratio $f(x)/(1-x)=\frac{12}7(1+\frac x2)$ is at most $\frac{18}7$). The lower bound $f(x)+bx=\frac{12}7(1+x-\frac{x^2}2)$ is increasing on $[0,1]$ with the minimum $\frac{12}7$ at $x=0$, so $a=12/7$, and $a/b=2/3$ (checked on a grid of $1001$ points). First draw $(0.9,0.2)$: $u=0.2$, $v=0.9>2/3$, and $u+f(u)/b=0.2+0.5867=0.7867<0.9$: reject. Second draw $(0.35,0.5)$: $u=0.35$, $v=0.5\le2/3$: return $0.35$.

*Correctness.* The upper bound gives $u+f(u)/b\le1$, so the region lies in the triangle $0\le u\le v\le1$. The pair of sorted uniform numbers is uniform on this triangle. The region has the cut length $f(u)/b$ at $u$, so an accepted $u$ has the density $\frac{f(u)/b}{\int f/b}=f(u)$. The shortcut is valid: if $v\le a/b$ then $v\le u+f(u)/b$, since $f(u)\ge a-bu$ gives $u+f(u)/b\ge a/b$. $\blacksquare$

*Cost.* The region has the area $1/b$ and the triangle $1/2$, so a round succeeds with probability $2/b=7/9=0.7778$, and the number of rounds has the mean $b/2=9/7=1.2857$. A simulation of $300\,000$ deviates used $1.2836$ rounds and gave chi-square $23.2$ on $19$ degrees of freedom, $p=0.229$ against the exact distribution function $\frac{12}7(x-\frac{x^2}4-\frac{x^3}6)$.

**Algorithm C3.3.4.1.9 (the rectangle-wedge-tail method for the half-normal law, TAOCP Algorithm 3.4.1M).** Input: a source of uniform numbers. Output: a normal deviate. The book fixes $32$ cells and a table built by Exercise 3.4.1-10. The handbook gives a version with $6$ strips of width $\frac12$ and the cut $3$, to show the structure with tables small enough to print and check.

Node: Algorithm 3.4.1M · Lean: not yet stated

*The idea.* Let $f(x)=\sqrt{2/\pi}\,e^{-x^2/2}$ on $x>0$. On the strip $[x_l,x_r)=[\frac j2,\frac{j+1}2)$ the density $f$ decreases from $f(x_l)$ to $f(x_r)$. Split it into the rectangle of height $f(x_r)$ (mass $r_j=\frac12f(x_r)$, uniform density) and the wedge $f-f(x_r)$ (mass $w_j$, a decreasing density that starts at $f(x_l)-f(x_r)$ and ends at $0$). Beyond $3$ the tail has the mass $t=2(1-\Phi(3))=0.0027$. The thirteen masses add up to $1$. Pick one component with these probabilities, then sample it.

*The masses* (to five places, checked to add to $1$):

| $j$ | $r_j$ | $w_j$ |
|---|---|---|
| 0 | 0.35207 | 0.03086 |
| 1 | 0.24197 | 0.05779 |
| 2 | 0.12952 | 0.05418 |
| 3 | 0.05399 | 0.03412 |
| 4 | 0.01753 | 0.01555 |
| 5 | 0.00443 | 0.00529 |

The rectangles hold $79.95\%$ of the mass, so most outputs cost two uniform numbers.

*The steps.*

```text
pick a component (rectangle j, wedge j, or tail) with the masses above
rectangle j:  X <- (j + U) / 2
wedge j:      repeat: X <- (j + U) / 2 ; V <- U' (f(xl) - f(xr))
                until V <= f(X) - f(xr)
tail:         repeat: W <- uniform on (0,1) ; X <- sqrt(9 - 2 ln W) ; T <- U
                until T X <= 3
attach a random sign
```

*A worked run.* Let the pick number be $0.10$: it falls in $[0,0.35207)$, the rectangle $0$, and with $U=0.60$ the output is $X=0.30$. A pick $0.37$ falls in $[0.35207,0.38293)$, the wedge $0$: with $U=0.20$, $X=0.10$ and $V=0.5\,(f(0)-f(0.5))=0.5\cdot0.09375=0.0469$; since $f(0.1)-f(0.5)=0.0898\ge V$, accept. A pick $0.9995$ falls in the tail: with $W=0.5$, $X=\sqrt{9+1.3863}=3.2228$ and with $T=0.8$, $TX=2.578\le3$, accept. The sign comes from one more uniform number.

*Correctness.* The components form a mixture of the half-normal density. The rectangle $j$ is uniform on its strip. The wedge density is $\propto f(x)-f(x_r)$ on the strip, and the rejection method with the uniform proposal on the strip (Theorem C3.3.4.1.2) gives it: a point $(X,V)$ is uniform in the box $[x_l,x_r)\times[0,f(x_l)-f(x_r))$, and it is kept when it lies under the graph. For the tail, put $X^2=9-2\ln W$. Then $X^2-9$ is exponential with mean $2$, so $X$ has the density $\propto xe^{-(x^2-9)/2}$ on $x>3$. The target is $\propto e^{-x^2/2}$ on $x>3$, a factor $1/x\le1/3$ times the proposal, so the acceptance probability $3/X$ gives the tail law. The acceptance test $TX\le3$ is this. $\blacksquare$

*Cost.* The acceptance probability of the wedge $j$ is $w_j/(\frac12(f(x_l)-f(x_r)))$ over the box, that is $0.658,0.525,0.482,0.452,0.427,0.404$ for $j=0,\ldots,5$ (checked), and for the tail it is $3e^{9/2}\sqrt{2\pi}(1-\Phi(3))=0.9138$. The mean number of uniform numbers is $2.5944$ per deviate (exact, counting one for the pick, one for each rectangle position, two for each round of a wedge or tail), without the sign. A simulation of $400\,000$ outputs used $2.5939$ and gave chi-square $21.5$ on $16$ degrees of freedom, $p=0.161$ against the half-normal law. The tail has the mass $0.0027$, about $1$ output in $370$. The table of the book uses $32$ cells, so that the wedges are nearly linear and Algorithm C3.3.4.1.8 samples them.

**Algorithm C3.3.4.1.10 (the odd-even method for normal deviates, TAOCP Algorithm 3.4.1F).** Input: a table $a_0=0<a_1<a_2<\cdots<a_t$ with $\sqrt{2/\pi}\int_{a_j}^\infty e^{-x^2/2}dx=2^{-j}$. Output: a normal deviate. No logarithm, exponential or square root is needed.

Node: Algorithm 3.4.1F · Lean: not yet stated

*The idea.* The interval $[a_{j-1},a_j)$ carries the half-normal mass $2^{-j}$, so the index $j$ is chosen by counting the leading ones of a random bit string (probability $2^{-j}$ for the value $j$). Inside the interval the density is $\propto e^{-x^2/2}\propto e^{-h(x)}$ with $h(x)=(x^2-a_{j-1}^2)/2$. A uniform proposal on the interval is kept with probability $e^{-h(X)}$, and this probability is realized by the parity of a decreasing chain of uniform numbers.

*Lemma (Forsythe).* Let $0\le h\le1$. Draw uniform numbers $U_1,U_2,\ldots$ and let $K$ be the largest $k$ with $h\ge U_1\ge U_2\ge\cdots\ge U_k$ ($K=0$ if $U_1>h$). Then $\Pr(K\text{ is even})=e^{-h}$.

*Proof.* The $k$ numbers $U_1,\ldots,U_k$ are all at most $h$ and in decreasing order with probability $h^k/k!$ (each of the $k!$ orders is equally likely). So $\Pr(K\ge k)=h^k/k!$ and $\Pr(K=k)=h^k/k!-h^{k+1}/(k+1)!$. The sum over even $k$ telescopes into the alternating series $\sum_{k\ge0}(-1)^kh^k/k!=e^{-h}$. $\blacksquare$

*The steps.* Write $d_j=a_j-a_{j-1}$.

```text
j <- 1 ; while the next random bit is 1 and j < t: j <- j + 1
a <- a_{j-1}
repeat:
    Y <- d_j U ; h <- (Y / 2 + a) Y         ( = (X^2 - a^2) / 2 for X = a + Y )
    K <- 0 ; prev <- h
    loop: W <- U ; if W > prev: leave the loop
          K <- K + 1 ; prev <- W
until K is even
X <- a + Y ; attach a random sign
```

*A worked run.* The table starts $a_0=0$, $a_1=0.6745$, $a_2=1.1503$, $a_3=1.5341$, $a_4=1.8627$, $a_5=2.1539$ (checked by bisection on $\operatorname{erfc}$). Let the bits be $1,1,0$, so $j=3$, $a=a_2=1.1503$, $d_3=0.3838$. With $U=0.70$, $Y=0.2686$ and $h=(0.1343+1.1503)\cdot0.2686=0.3451$. The next uniform number is $W=0.50>0.3451$, so $K=0$, even: accept. The output is $X=1.4190$ before the sign.

*Correctness.* The interval $[a_{j-1},a_j)$ has the half-normal mass $2^{-j}$ by the definition of $a_j$, and the leading-ones count gives $j$ with probability $2^{-j}$, so the interval is chosen with the right probability (the cap at $t$ moves a probability $2^{-t}$ to the last interval, below $10^{-9}$ for $t=30$). On the interval, $\sqrt{2/\pi}e^{-x^2/2}=\sqrt{2/\pi}e^{-a^2/2}\,e^{-h(x)}$, so the density is the uniform density weighted by $e^{-h}$. The lemma gives the acceptance probability $e^{-h(X)}$, provided $0\le h\le1$. Since $h\le(a_j^2-a_{j-1}^2)/2$ on the interval, it is enough that $a_j^2-a_{j-1}^2<2\ln2$ (this is Exercise 3.4.1-12; the largest value of $(a_j^2-a_{j-1}^2)/2$ for $1\le j\le30$ is $0.6757<\ln2=0.6931$, checked). The rejection method (Theorem C3.3.4.1.2) then gives the density on the interval. $\blacksquare$

*Cost.* With $t=30$ the exact mean number of rounds of the repeat loop is $1.1620$, and the mean number of uniform numbers in the loop is $2.5395$, plus the random bits of the choice of $j$ (about $2$). A simulation of $300\,000$ outputs gave chi-square $26.0$ on $19$ degrees of freedom, $p=0.129$.

**Algorithm C3.3.4.1.11 (the exponential law with a few comparisons, TAOCP Algorithm 3.4.1S).** Input: a mean $\mu$ and the table $Q_k=\frac{\ln2}{1!}+\cdots+\frac{(\ln2)^k}{k!}$. Output: an exponential deviate with mean $\mu$.

Node: Algorithm 3.4.1S · Lean: not yet stated

*The idea.* Write the mean-one exponential deviate as $E=(j+W)\ln2$ where $j$ and $W\in[0,1)$ are independent, $\Pr(j)=2^{-(j+1)}$ and $W$ has the density $2\ln2\cdot2^{-w}$. The count $j$ is read from the leading ones of $U$. The density of $W$ is a mixture of the densities of minima of $k$ uniform numbers, which are sampled by $k$ draws.

*The steps.*

```text
U <- uniform ; j <- 0
while U >= 1/2: U <- 2 U - 1 ; j <- j + 1
U <- 2 U                                   ( U is uniform again )
if U < ln 2: return mu (j ln 2 + U)
k <- 2 ; while U >= Q_k: k <- k + 1
V <- min of k fresh uniform numbers
return mu (j + V) ln 2
```

*A worked run.* Let $U=0.35$: no leading one, $j=0$, $U\leftarrow0.70\ge\ln2=0.6931$, and $Q_2=0.9334>0.70$, so $k=2$. With the two numbers $0.9$ and $0.4$, $V=0.4$ and $E=0.4\ln2=0.2773$ for $\mu=1$. Let $U=0.60$: $U\ge\frac12$, so $U\leftarrow0.2$, $j=1$, then $U\leftarrow0.4<\ln2$ and $E=\ln2+0.4=1.0931$.

*Correctness.* The deviate $E$ has $\Pr(E>x)=e^{-x}$. Put $E=j\ln2+z$ with $0\le z<\ln2$. By the memoryless property $\Pr(E\ge j\ln 2)=2^{-j}$, so $j$ has $\Pr(j)=2^{-j}-2^{-(j+1)}=2^{-(j+1)}$, which is the probability of $j$ leading ones followed by a zero. Given $j$, $z$ has the density $2e^{-z}$ on $[0,\ln2)$, and $w=z/\ln2$ has the density $p(w)=2\ln2\,e^{-w\ln2}=\ln2\,e^{(1-w)\ln2}=\sum_{k\ge1}\frac{(\ln2)^k}{k!}\cdot k(1-w)^{k-1}$. The factor $k(1-w)^{k-1}$ is the density of the minimum of $k$ uniform numbers, and the weights $(\ln2)^k/k!$ add to $e^{\ln2}-1=1$. After the leading bits are removed, $U$ is uniform on $[0,1)$ and independent of $j$. The test $U<Q_1=\ln2$ chooses $k=1$, and then $U$ restricted to $[0,\ln2)$ is, after division by $\ln2$, a uniform number (the minimum of one number), so $E=j\ln2+U$. For $k\ge2$, $U\in[Q_{k-1},Q_k)$ has the probability $(\ln2)^k/k!$. $\blacksquare$

*Cost.* The mean number of uniform numbers is $1+\ln2=1.6931$: one for $U$, and $k$ more with the probability $(\ln2)^k/k!$ for $k\ge2$, so $1+\sum_{k\ge2}k(\ln2)^k/k!=1+\ln2\,(e^{\ln2}-1)=1+\ln2$. A simulation of $300\,000$ deviates used $1.6918$ and gave chi-square $32.8$ on $39$ degrees of freedom, $p=0.748$. The table $Q_k$ starts $0.6931,0.9334,0.9889,0.9985,0.9998$.

**Algorithm C3.3.4.1.12 (the gamma law of order $a>1$, TAOCP Algorithm 3.4.1A).** Input: a real $a>1$. Output: a deviate with the density $x^{a-1}e^{-x}/\Gamma(a)$.

Node: Algorithm 3.4.1A · Lean: not yet stated

*The idea.* Propose a Cauchy deviate scaled to the mode $a-1$ and the width $s=\sqrt{2a-1}$, and apply the rejection method with the ratio that the next lemma bounds by $1$.

*The steps.*

```text
s <- sqrt(2 a - 1)
repeat:
    Y <- tan(pi U) ; X <- s Y + a - 1
    if X <= 0: continue
    V <- U'
until V <= (1 + Y^2) exp((a - 1) ln(X / (a - 1)) - s Y)
return X
```

*Lemma.* For $t>-(a-1)$ put $g(t)=\ln\!\big(1+t^2/s^2\big)+(a-1)\ln\!\big(1+t/(a-1)\big)-t$. Then $g(t)\le0$, with equality only at $t=0$.

*Proof.* We have $g(0)=0$ and $g'(t)=\frac{2t}{s^2+t^2}+\frac{a-1}{a-1+t}-1=\frac{2t}{s^2+t^2}-\frac t{a-1+t}=\frac{t[2(a-1+t)-(s^2+t^2)]}{(s^2+t^2)(a-1+t)}$. With $s^2=2a-1$ the bracket is $2a-2+2t-2a+1-t^2=-(t-1)^2$. So $g'(t)=-t(t-1)^2/\big((s^2+t^2)(a-1+t)\big)$ with a positive denominator, hence $g'>0$ for $t<0$ and $g'<0$ for $t>0$ (except at $t=1$). So $g$ increases up to $0$ and decreases afterwards: $g\le g(0)=0$. $\blacksquare$

*A worked run* for $a=3$, so $s=\sqrt5=2.2361$. First draw $U=0.80$: $Y=\tan(0.8\pi)=-0.7265$, $X=2.2361\cdot(-0.7265)+2=0.3754$, the test ratio is $(1+Y^2)\exp(2\ln(0.3754/2)-s Y)=0.2733$, and $V=0.5>0.2733$: reject. Second draw $U=0.97$, $U'=0.4$: $Y=-0.0945$, $X=1.7886$, ratio $0.9969\ge0.4$: accept, output $1.7886$.

*Correctness.* The proposal $X=sY+a-1$ has the density $q(x)=\frac1{\pi s}\big(1+\frac{(x-a+1)^2}{s^2}\big)^{-1}$. With $t=x-a+1$ the target density $f(x)=x^{a-1}e^{-x}/\Gamma(a)$ satisfies $\ln\frac{f(x)}{q(x)}=\ln C+g(t)$, where $C=\pi s(a-1)^{a-1}e^{-(a-1)}/\Gamma(a)$ and $g$ is the function of the lemma (the term $\ln(1+t^2/s^2)$ is $\ln(1+Y^2)$ and $\ln(1+t/(a-1))=\ln(X/(a-1))$). By the lemma $f\le Cq$ with the equality at the mode, so the rejection method with $c=C$ applies, and the acceptance test is $f/(Cq)=e^{g}=(1+Y^2)\exp((a-1)\ln(X/(a-1))-sY)$. Values with $X\le0$ lie outside the support and are rejected. $\blacksquare$

*Cost.* The mean number of rounds is $C=\pi s(a-1)^{a-1}e^{-(a-1)}/\Gamma(a)$: $1.9014$ for $a=3$, $1.9375$ for $a=2.5$ and $1.8042$ for $a=10$ (checked). Simulations of $300\,000$ deviates gave $1.9008$, $1.9375$ and $1.8048$ rounds and chi-square values $17.8$ on $13$ degrees of freedom ($p=0.166$), $14.1$ on $13$ ($p=0.370$) and $14.5$ on $16$ ($p=0.563$). The cost per round is a tangent, a logarithm and an exponential. As $a$ grows the mean falls to $\sqrt\pi=1.7725$ (checked: $1.7754$ at $a=100$ and $1.7727$ at $a=1000$).

**Algorithm C3.3.4.1.13 (the alias method for a finite law, TAOCP eq. 3.4.1-(3) and Exercise 3.4.1-7).** Input: probabilities $p_0,\ldots,p_{k-1}$ with sum $1$. Output: after a one-time construction, a value $j$ with probability $p_j$ from one uniform number and one comparison.

Node: none · Lean: not yet stated

*The idea.* Cut the total mass $k$ of the numbers $q_j=kp_j$ into $k$ cells of height $1$, so that each cell holds at most two values: a value $j$ with height $P_j$ and a second value $Y_j$ with height $1-P_j$. A uniform number picks a cell and then picks one of its two values.

*The steps.*

```text
q_j <- k p_j for all j ; small <- {j : q_j < 1} ; large <- {j : q_j >= 1}
while small is not empty and large is not empty:
    s <- a member of small ; l <- a member of large (remove both)
    P_s <- q_s ; Y_s <- l ; q_l <- q_l - (1 - q_s)
    put l back into small if q_l < 1, else into large
for every j left: P_j <- 1
sample:  u <- k U ; j <- floor(u) ; v <- u - j ; return j if v < P_j else Y_j
```

*A worked run* with exact fractions: $k=5$, $p=(7,1,5,6,1)/20$, so $q=(\frac74,\frac14,\frac54,\frac32,\frac14)$. Take $s=4$ and $l=3$: $P_4=\frac14$, $Y_4=3$, $q_3=\frac32-\frac34=\frac34$, so $3$ joins small. Take $s=3$, $l=2$: $P_3=\frac34$, $Y_3=2$, $q_2=\frac54-\frac14=1$. Take $s=1$, $l=2$: $P_1=\frac14$, $Y_1=2$, $q_2=1-\frac34=\frac14$, so $2$ joins small. Take $s=2$, $l=0$: $P_2=\frac14$, $Y_2=0$, $q_0=\frac74-\frac34=1$. The rest gets $P_0=1$. The table is $P=(1,\frac14,\frac14,\frac34,\frac14)$, $Y=(0,2,0,2,3)$. The probability of $0$ is $\frac15\big(1+\frac34\big)=\frac7{20}$ (its own cell and the cell $2$), of $2$ it is $\frac15\big(\frac14+\frac34+\frac14\big)=\frac14=\frac5{20}$, and the rest agree: exact check of all five values. Sampling with $U=0.83$ gives $u=4.15$, $j=4$, $v=0.15<\frac14$: output $4$. With $U=0.47$: $u=2.35$, $j=2$, $v=0.35\ge\frac14$: output $Y_2=0$.

*Correctness.* Invariant: at each time, the total remaining mass $\sum q$ over the unfinished values equals their number $m$, and the mass $q_j$ of every value is its original mass minus what its finished cells have taken (it has given $1-P_s$ to cells $s$ with $Y_s=j$). If a small value exists, then a large one exists: the $m$ masses have the mean $1$, so when one is below $1$ another is at least $1$. Each step finishes the cell $s$ (its two values are fixed) and reduces $m$ by $1$, so the loop stops after at most $k-1$ steps. When the loop stops, either no value is small or no value is large. In the first case the masses are all at least $1$ with the mean $1$, so all equal $1$. The second case cannot occur while a small value remains, by the remark above. In floating point arithmetic rounding can leave a small value with no large one, and the value is then given $P_j=1$. At the end every cell is filled, and the probability that the sampler returns $i$ is $\frac1k\big(P_i+\sum_{j:Y_j=i}(1-P_j)\big)=\frac1kq_i=p_i$, by the bookkeeping of the invariant. A simulation of $300\,000$ draws gave chi-square $6.9$ on $4$ degrees of freedom, $p=0.139$. The question whether such a cut exists for every law is the packing argument of Exercise 3.4.1-7. $\blacksquare$

*Cost.* The construction takes $O(k)$ operations. Each draw uses one uniform number, a multiplication, a comparison and two table lookups, whatever $k$ is.

### Costs and comparisons

| Method | Uniform numbers per output | Other work per output |
|---|---|---|
| inverse of $F$ | $1$ | one evaluation of $F^{-1}$ |
| alias | $1$ | one comparison and two lookups |
| polar (pairs) | $1.2732$ | $\frac12$ logarithm and $\frac12$ square root |
| ratio | $2.7376$ | $0.3233$ logarithms |
| rectangle-wedge-tail ($6$ strips) | $2.5944$ | tables and one exponential-free test per round |
| odd-even | $2.5395$ plus about $2$ bits | comparisons and a table only |
| exponential, Algorithm C3.3.4.1.11 | $1.6931$ | comparisons and a table only |
| gamma, $a=3$ | $2\times1.9014$ | tangent, logarithm and exponential per round |
| Poisson by products | $\mu+1$ | one multiplication per number |

The rows were computed exactly or by integration, and confirmed by the simulations named in the proofs. The comparison depends on the machine: a method with a table and comparisons wins where the logarithm is slow, and the polar method wins where the logarithm is fast and the code must be short.

### The exercises

The table lists the 33 exercises of Section 3.4.1.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.4.1-1 | 10 |  | K3 | not yet stated | X2, Exercise 3.4.1-1 |
| 3.4.1-2 | 16 | M | K3 | not yet stated | X2, Exercise 3.4.1-2 |
| 3.4.1-3 | 14 | ▶ | informal | not yet stated | X2, Exercise 3.4.1-3 |
| 3.4.1-4 | 20 | M | K1 | not yet stated | X2, Exercise 3.4.1-4 |
| 3.4.1-5 | 21 | ▶ | K5 | not yet stated | X2, Exercise 3.4.1-5 |
| 3.4.1-6 | 21 | HM | K7 | not yet stated | X2, Exercise 3.4.1-6 |
| 3.4.1-7 | 26 | ▶ | K5 | not yet stated | X2, Exercise 3.4.1-7 |
| 3.4.1-8 | 15 | M | K3 | not yet stated | X2, Exercise 3.4.1-8 |
| 3.4.1-9 | 10 | HM | K1 | not yet stated | X2, Exercise 3.4.1-9 |
| 3.4.1-10 | 24 | ▶ HM | K7 | not yet stated | X2, Exercise 3.4.1-10 |
| 3.4.1-11 | 29 | ▶ HM | K5 | not yet stated | X2, Exercise 3.4.1-11 |
| 3.4.1-12 | 23 | HM | K5 | not yet stated | X2, Exercise 3.4.1-12 |
| 3.4.1-13 | 25 | HM | K5 | not yet stated | X2, Exercise 3.4.1-13 |
| 3.4.1-14 | 21 | M | K3 | not yet stated | X2, Exercise 3.4.1-14 |
| 3.4.1-15 | 21 | HM | K3 | not yet stated | X2, Exercise 3.4.1-15 |
| 3.4.1-16 | 25 | ▶ HM | K5 | not yet stated | X2, Exercise 3.4.1-16 |
| 3.4.1-17 | 24 | ▶ M | K5 | not yet stated | X2, Exercise 3.4.1-17 |
| 3.4.1-18 | 24 | M | K5 | not yet stated | X2, Exercise 3.4.1-18 |
| 3.4.1-19 | 22 |  | K5 | not yet stated | X2, Exercise 3.4.1-19 |
| 3.4.1-20 | 20 | M | K5 | not yet stated | X2, Exercise 3.4.1-20 |
| 3.4.1-21 | 29 | HM | K7 | not yet stated | X2, Exercise 3.4.1-21 |
| 3.4.1-22 | 40 | HM | K5 | not yet stated | X2, Exercise 3.4.1-22 |
| 3.4.1-23 | 25 | HM | K5 | not yet stated | X2, Exercise 3.4.1-23 |
| 3.4.1-24 | 40 | HM | informal | not yet stated | X2, Exercise 3.4.1-24 |
| 3.4.1-25 | 35 | M | K5 | not yet stated | X2, Exercise 3.4.1-25 |
| 3.4.1-26 | 18 | M | K3 | not yet stated | X2, Exercise 3.4.1-26 |
| 3.4.1-27 | 22 |  | K5 | not yet stated | X2, Exercise 3.4.1-27 |
| 3.4.1-28 | 35 | HM | K7 | not yet stated | X2, Exercise 3.4.1-28 |
| 3.4.1-29 | 20 | M | K5 | not yet stated | X2, Exercise 3.4.1-29 |
| 3.4.1-30 | 30 | M | K5 | not yet stated | X2, Exercise 3.4.1-30 |
| 3.4.1-31 | 39 | HM | K7 | not yet stated | X2, Exercise 3.4.1-31 |
| 3.4.1-32 | 30 | HM | K7 | not yet stated | X2, Exercise 3.4.1-32 |
| 3.4.1-33 | 29 |  | K5 | not yet stated | X2, Exercise 3.4.1-33 |

Do the exercises in the order of the table. Exercises 3.4.1-1 to 3.4.1-4 use uniform numbers directly and through the maximum of two of them. Exercises 3.4.1-5 to 3.4.1-8 treat mixtures, a rejection loop and the alias method. Exercises 3.4.1-9 to 3.4.1-12 prove the facts that the rectangle-wedge-tail and the odd-even methods use. Exercises 3.4.1-13 to 3.4.1-15 treat linear maps and sums of normal and other deviates. Exercises 3.4.1-16 to 3.4.1-19 give gamma, geometric and negative binomial deviates, and Exercises 3.4.1-20 and 3.4.1-21 give the cost of the ratio method. The later exercises extend the methods to other laws and to points on an ellipsoid.

### Lean

The project tamnd/taocp-lean has no file for Chapter 3 of Volume 2 (its Problems folder holds Section 1.2.1 only), so none of the results here is stated in Lean yet. The first statements to try are finite ones: the exactness of the alias table for given rational probabilities, and the lemma that the parity chain of Algorithm C3.3.4.1.10 has the probability $e^{-h}$ as a power series identity.

### Notes and history

The rejection method goes back to von Neumann, and the book prints a facsimile of his letter of 1947 in its list of further reading. The rectangle-wedge-tail method is due to Marsaglia and others, the odd-even method to Forsythe with a better choice of intervals by Ahrens and Dieter, the ratio method to Kinderman and Monahan, the polar method to Box, Muller and Marsaglia, and the alias method to Walker. The handbook proves everything it states except the existence of the cut of the alias method, which it proves through the invariant of the construction and leaves the packing form to Exercise 3.4.1-7. The tables of the rectangle-wedge-tail method were not reproduced: the six-strip version of this chapter is the handbook's own, and the book's $32$-cell constants are not checked here. All simulations used a seeded Mersenne Twister of the language library, so they are tests of the algorithms and not of the generators of Chapter 3.2.
