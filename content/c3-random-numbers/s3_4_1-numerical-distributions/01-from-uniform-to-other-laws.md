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
reviewed_by: [auditor@claude-opus-5-5]
---
## From uniform numbers to other laws

### Overview

A computer supplies one kind of randomness, independent numbers uniform on $[0,1)$, and a program usually wants something else: a choice among a few cases, a normal deviate, an exponential waiting time, a Poisson count. Section 3.4.1 shows how to manufacture each of these from the uniform source, and the question that decides between methods is always the same: how many uniform numbers, logarithms and square roots does one output cost. The section treats a choice among finitely many values (including Walker's alias method), the two general devices for a continuous law (inverting the distribution function and rejection), the normal law by four methods (polar, rectangle-wedge-tail, odd-even and ratio), and the exponential, gamma and integer laws (binomial, Poisson, geometric). It needs the laws of Section 3.3.1 only through the word "uniform", and Section 3.4.2 uses its random integers.

### The ideas

The cleanest transformation is the one that costs a single uniform number: if $F$ is a distribution function, then $F^{-1}(U)$ has the law $F$. It is exact, but it needs $F^{-1}$ in a usable form, and for most laws of interest (the normal law is the standard example) no such form exists. Something else is needed.

A picture helps. A point that is uniform in a region of the plane has a first coordinate whose density is the length of the vertical cut of the region, so a density and a region under its graph carry the same information. To sample a density it is therefore enough to sample points uniformly under its graph, and that can be done by throwing points into a simple region that contains the graph and keeping those that fall under it. This is the rejection method. The polar method and the ratio method are two cleverly chosen regions, one a disc in the plane of two normal coordinates and the other a region in the plane of $(u,v)$ whose ratio $v/u$ is the deviate.

A second idea is to cut a law into easy parts. A density of the form $\sum_ip_if_i$ is sampled by choosing $i$ with probability $p_i$ and then sampling $f_i$. The rectangle-wedge-tail method slices the half-normal density into rectangles (sampled uniformly), wedges (nearly linear, sampled by a cheap comparison) and a tail. Walker's alias method does the same for a finite law: it cuts $k$ probabilities into $k$ pieces of equal size, each holding at most two values, so that one uniform number and one comparison suffice.

A third idea removes the transcendental functions. A rejection test $U\le e^{-h}$ seems to need an exponential, but the length of a decreasing chain of uniform numbers has an even length with probability exactly $e^{-h}$, and a chain needs only comparisons. Carried further, the exponential law itself can be produced from comparisons and a short table of constants.

Every method has a price, the mean number of uniform numbers per output together with the logarithms, square roots and table lookups, and the means below are computed exactly and set beside simulations. Each simulation drew $300\,000$ outputs, unless the text says otherwise, from a Mersenne Twister started afresh as `random.Random(341)`. To test a simulated law against the exact one, a continuous law was cut into $k$ cells of equal probability (the cell of $x$ is $\lfloor kF(x)\rfloor$), a discrete law into the classes named in the text with the tail in the last class, and a chi-square statistic was formed. A $p$-value that is not small means that the sample gives no reason to doubt the law.

### Definitions, results and proofs

The first result covers continuous and finite laws in one statement, and it is the basis of the table search for a finite law.

**Theorem C3.3.4.1.1 (the inverse of the distribution function, TAOCP Section 3.4.1).** Let $F$ be a distribution function, that is, non-decreasing, right continuous, with limits $0$ and $1$. For $0<u<1$ put $F^{-1}(u)=\inf\{x:F(x)\ge u\}$. If $U$ is uniform on $(0,1)$, then $X=F^{-1}(U)$ satisfies $\Pr(X\le x)=F(x)$ for every $x$.

Node: 3.4.1-thm-inverse · Lean: not yet stated

For a finite law with values $x_1<\cdots<x_k$ and probabilities $p_1,\ldots,p_k$ the theorem says: return $x_j$ for the first $j$ with $U<p_1+\cdots+p_j$, which is a search in a table of partial sums. Exercises 3.4.1-1 and 3.4.1-14 use the same change of variables.

The exponential law with mean $\mu$ has $F(x)=1-e^{-x/\mu}$ and $F^{-1}(u)=-\mu\ln(1-u)$, so for $\mu=1$ and $U=0.37$ the output is $-\ln0.63=0.4620$. For the finite law with values $10,20,30$ and probabilities $0.2,0.5,0.3$ the partial sums are $0.2,0.7,1.0$, and $U=0.64$ gives the value $20$ because $0.2\le0.64<0.7$. As a test of the continuous case, $300\,000$ values of $-\ln(1-U)$ compared with $F(x)=1-e^{-x}$ in $40$ cells gave chi-square $49.0$ on $39$ degrees of freedom, $p=0.132$.

*Proof.* The idea is to turn the event $F^{-1}(u)\le x$ into the event $u\le F(x)$, whose probability is known. If $u\le F(x)$, then $x$ belongs to the set whose infimum is $F^{-1}(u)$, so $F^{-1}(u)\le x$. Conversely suppose $F^{-1}(u)\le x$. The set $\{y:F(y)\ge u\}$ is an interval that is not empty and bounded below, because the limits of $F$ are $0$ and $1$ and $u\in(0,1)$. By right continuity the infimum $z=F^{-1}(u)$ belongs to the set: $F(z)=\lim_{y\downarrow z}F(y)\ge u$. Since $F$ is non-decreasing and $z\le x$, $F(x)\ge F(z)\ge u$. So the two events are the same, and $\Pr(X\le x)=\Pr(U\le F(x))=F(x)$. $\blacksquare$

When $F^{-1}$ is out of reach, the picture of a density as a region leads to the next result.

**Theorem C3.3.4.1.2 (the rejection method, TAOCP eq. 3.4.1-(17)).** Let $f$ and $g$ be densities on the same set and let $c\ge1$ with $f(y)\le c\,g(y)$ for all $y$. Repeat: draw $Y$ with density $g$ and $U$ uniform on $(0,1)$ independent of $Y$, and stop at the first round with $c\,g(Y)\,U\le f(Y)$. The value $X=Y$ of the last round has the density $f$, and the number of rounds is geometric with mean $c$.

Node: 3.4.1-thm-rejection · Lean: not yet stated

The density $g$ is the proposal and must be easy to sample; the constant $c$ is the price, since the method needs $c$ rounds on the average. Only the ratio $f/(cg)$ is used, so $f$ need not be normalized, and a constant factor in $f$ simply goes into $c$.

Let $f(x)=\sqrt{2/\pi}\,e^{-x^2/2}$ for $x>0$ (the half-normal law) and $g(x)=e^{-x}$. Then $f/g=\sqrt{2/\pi}\,e^{x-x^2/2}$ has its maximum at $x=1$, so $c=\sqrt{2e/\pi}=1.3155$, and $f(y)/(c\,g(y))=e^{-(y-1)^2/2}$. The test is $U\le e^{-(Y-1)^2/2}$. A run of $300\,000$ outputs used $1.3124$ rounds per output, close to $c=1.3155$, and its chi-square value against the half-normal law in $20$ cells was $22.2$ on $19$ degrees of freedom, $p=0.274$.

*Proof.* Look at one round first. For a set $B$, $\Pr(Y\in B\text{ and accept})=\int_Bg(y)\frac{f(y)}{c\,g(y)}dy=\frac1c\int_Bf$, because given $Y=y$ the acceptance probability is $\Pr(U\le f(y)/(cg(y)))=f(y)/(cg(y))\le1$. With $B$ the whole set the acceptance probability of a round is $1/c$. The rounds are independent, so the first accepted round is number $r$ with probability $(1-1/c)^{r-1}/c$, and its mean is $c$. The law of $X$ is the law of $Y$ in an accepted round: $\Pr(X\in B)=\frac{\frac1c\int_Bf}{1/c}=\int_Bf$. $\blacksquare$

The remaining laws of the section are built from these two devices and from sums of exponential deviates. Four of them are fixed here.

**Definition C3.3.4.1.3 (the beta, binomial, Poisson and geometric laws, TAOCP Section 3.4.1).** The beta law with parameters $a,b>0$ has the density $x^{a-1}(1-x)^{b-1}/B(a,b)$ on $(0,1)$. The binomial law $(t,p)$ gives $n$ the probability $\binom tnp^n(1-p)^{t-n}$ for $0\le n\le t$. The Poisson law with mean $\mu$ gives $n\ge0$ the probability $e^{-\mu}\mu^n/n!$. The geometric law with success probability $p$ gives $n\ge1$ the probability $p(1-p)^{n-1}$.

Node: 3.4.1-def-others · Lean: not yet stated

Each of these has a short generator. The binomial law is the number of successes in $t$ independent trials of probability $p$, so draw $t$ uniform numbers and count those below $p$. The geometric law is the number of trials up to and including the first success, and $X=\lceil\ln U/\ln(1-p)\rceil$ produces it (Exercise 3.4.1-17 studies the law). The Poisson and beta laws need the two theorems that follow.

The binomial law $(6,0.3)$ by $6$ comparisons per output, $300\,000$ outputs, in the classes $0$ to $6$, gave chi-square $4.7$ on $6$ degrees of freedom, $p=0.579$. The geometric law with $p=0.3$ by the logarithm, in the classes $1$ to $11$ and $\ge12$, gave $12.7$ on $11$ degrees of freedom, $p=0.311$.

The Poisson law first. Its generator multiplies uniform numbers until the product falls below $e^{-\mu}$, and the proof reads the product as a clock.

**Theorem C3.3.4.1.4 (the Poisson law by a product, TAOCP Section 3.4.1).** Let $U_1,U_2,\ldots$ be independent uniform numbers and $N$ the largest $n\ge0$ with $U_1U_2\cdots U_n>e^{-\mu}$ (the empty product is $1$). Then $N$ has the Poisson law with mean $\mu$. The mean number of uniform numbers used is $\mu+1$.

Node: 3.4.1-def-others · Lean: not yet stated

The sum $S_n=-\ln(U_1\cdots U_n)$ is a sum of $n$ exponential deviates with mean $1$, so it is the $n$th arrival time of a Poisson process of rate $1$. The event $U_1\cdots U_n>e^{-\mu}$ is $S_n<\mu$, hence $N$ counts the arrivals before time $\mu$. The method is exact, but it costs $\mu+1$ uniform numbers, so it serves for small $\mu$ only.

Take $\mu=0.7$, so $e^{-\mu}=0.4966$. The numbers $0.83,0.61,0.52$ give the products $0.83$, $0.5063$ and $0.2633$. The first two are above $0.4966$ and the third is not, so $N=2$ after $3$ uniform numbers. A run of $300\,000$ outputs for $\mu=0.7$ used $1.698$ numbers per output against the predicted $1.7$, and gave chi-square $5.0$ on $6$ degrees of freedom in the classes $0$ to $5$ and $\ge6$, $p=0.539$. For $\mu=4.5$ it used $5.498$ numbers ($5.5$ predicted), and chi-square $19.2$ on $15$ degrees of freedom in the classes $0$ to $14$ and $\ge15$, $p=0.204$.

*Proof.* The proof compares two functions of $\mu$ that have the same derivative and the same value at $0$. The variable $S_n=E_1+\cdots+E_n$ with $E_i=-\ln U_i$ has the density $x^{n-1}e^{-x}/(n-1)!$: the exponential law has the density $e^{-x}$, and the density of a sum is the convolution, which gives this form by induction. Put $G_n(\mu)=\Pr(S_n<\mu)=\int_0^\mu x^{n-1}e^{-x}dx/(n-1)!$. Then $N\ge n$ iff $S_n<\mu$, so $\Pr(N\ge n)=G_n(\mu)$. Let $H_n(\mu)=\sum_{k\ge n}e^{-\mu}\mu^k/k!$. Its derivative is $\sum_{k\ge n}\big(-e^{-\mu}\mu^k/k!+e^{-\mu}\mu^{k-1}/(k-1)!\big)=e^{-\mu}\mu^{n-1}/(n-1)!$, because the sum telescopes. This equals $G_n'(\mu)$, and $G_n(0)=H_n(0)=0$ for $n\ge1$, so $G_n=H_n$. Therefore $\Pr(N=n)=\Pr(N\ge n)-\Pr(N\ge n+1)=e^{-\mu}\mu^n/n!$. The number of uniform numbers is $N+1$, with mean $\mu+1$. $\blacksquare$

For the beta law the same idea of reading structure off a sum applies, now with a change of variables.

**Theorem C3.3.4.1.5 (the beta law from two gamma deviates, TAOCP Section 3.4.1).** Let $X$ and $Y$ be independent with the gamma densities $x^{a-1}e^{-x}/\Gamma(a)$ and $y^{b-1}e^{-y}/\Gamma(b)$ on $(0,\infty)$. Then $X/(X+Y)$ has the beta law with parameters $a,b$, and it is independent of $X+Y$.

Node: 3.4.1-def-others · Lean: not yet stated

So a beta deviate costs two gamma deviates, which Algorithm C3.3.4.1.12 supplies for orders above $1$. For integer $a$ the gamma law of order $a$ is a sum of $a$ exponential deviates, that is, $-\ln(U_1\cdots U_a)$, so for integer $a$ and $b$ the cost is $a+b$ uniform numbers and two logarithms.

For $a=2$, $b=3$ take the uniform numbers $0.5,0.8$ for $X=-\ln(0.5\cdot0.8)=0.9163$ and $0.9,0.4,0.7$ for $Y=-\ln(0.9\cdot0.4\cdot0.7)=1.3783$. The beta deviate is $0.9163/2.2946=0.3993$. A run of $300\,000$ values against the exact beta$(2,3)$ law, $F(x)=\sum_{j=2}^4\binom4jx^j(1-x)^{4-j}$, in $20$ cells gave chi-square $11.3$ on $19$ degrees of freedom, $p=0.914$.

*Proof.* The key is that the joint density factors once $x$ and $y$ are replaced by their sum and their ratio. Change variables $(x,y)\mapsto(s,w)$ with $s=x+y$ and $w=x/(x+y)$, so $x=sw$, $y=s(1-w)$, with the Jacobian $s$. The joint density becomes $\frac{(sw)^{a-1}(s(1-w))^{b-1}e^{-s}}{\Gamma(a)\Gamma(b)}s=\frac{s^{a+b-1}e^{-s}}{\Gamma(a)\Gamma(b)}\,w^{a-1}(1-w)^{b-1}$. This is a product of a function of $s$ and a function of $w$, so $s$ and $w$ are independent, and the factor in $w$ is the beta density with the constant $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$. $\blacksquare$

### Algorithms and programs

The normal law comes first, because it tests the general devices hardest: the polar and ratio methods choose a region, the rectangle-wedge-tail method cuts the density, and the odd-even method avoids every transcendental function. Numbers in the runs are rounded to four places.

The polar method is the quickest to understand, because the plane does the work.

**Algorithm C3.3.4.1.6 (the polar method for normal deviates, TAOCP Algorithm 3.4.1P).** Input: a source of uniform numbers. Output: two independent normal deviates with mean $0$ and variance $1$.

Node: Algorithm 3.4.1P · Lean: not yet stated

A point $(V_1,V_2)$ uniform in the unit disc has an angle that is uniform and independent of its squared radius $S$, and $S$ is itself uniform on $(0,1)$. Then $\sqrt{-2\ln S}$ is the length of a normal pair, and $(V_1,V_2)/\sqrt S$ is its direction, so no sine or cosine is needed.

```text
repeat:
    V1 <- 2 U - 1 ; V2 <- 2 U' - 1        (two fresh uniform numbers)
    S <- V1^2 + V2^2
until 0 < S < 1
F <- sqrt(-2 ln(S) / S)
return (V1 F, V2 F)
```

In a run, the first pair of uniform numbers is $(0.95,0.90)$, so $V_1=0.90$, $V_2=0.80$ and $S=1.45\ge1$: the point lies outside the disc and is rejected. The second pair is $(0.62,0.35)$, with $V_1=0.24$, $V_2=-0.30$, $S=0.1476$, $F=\sqrt{-2\ln0.1476/0.1476}=5.0916$, and the output is $(1.2220,-1.5275)$. As a check on the output, $1.2220^2+1.5275^2=3.8265=-2\ln0.1476$, as the construction requires.

The correctness proof follows the three steps of the idea. In a round, $(V_1,V_2)$ is uniform in the square $[-1,1)^2$, so given $S<1$ it is uniform in the unit disc. In polar coordinates $(r,\theta)$ the area element is $r\,dr\,d\theta$, so the density of $(r,\theta)$ on the disc is $r/\pi$ on $0\le r\le1$, $0\le\theta<2\pi$. This is a product, so $r$ and $\theta$ are independent, $\theta$ is uniform, and $S=r^2$ has $\Pr(S\le s)=s$: it is uniform on $(0,1)$. Put $R^2=-2\ln S$. Then $\Pr(R^2>t)=\Pr(S<e^{-t/2})=e^{-t/2}$, so $R$ has the density $re^{-r^2/2}$ on $r>0$. The output is $(R\cos\theta,R\sin\theta)$, since $V_1/\sqrt S=\cos\theta$. The pair $(R,\theta)$ has the density $re^{-r^2/2}/(2\pi)$, and the area element $r\,dr\,d\theta=dx\,dy$ turns this into $\frac1{2\pi}e^{-(x^2+y^2)/2}$ on the plane, which is the product of two normal densities. $\blacksquare$

A round succeeds with probability $\pi/4$, the area ratio of disc and square, so the mean number of rounds is $4/\pi=1.2732$. Each round uses two uniform numbers and each success gives two deviates, so the cost is $4/\pi=1.2732$ uniform numbers per deviate, with one logarithm and one square root per pair. A simulation of $300\,000$ deviates used $1.2722$ rounds per pair and gave chi-square $15.2$ on $21$ degrees of freedom in $22$ cells, $p=0.812$, against the normal law.

The polar method needs a logarithm and a square root for every pair. The ratio method takes a region whose shape comes from the density itself and decides most points by two cheap inequalities.

**Algorithm C3.3.4.1.7 (the ratio method for normal deviates, TAOCP Algorithm 3.4.1R).** Input: a source of uniform numbers. Output: one normal deviate with mean $0$ and variance $1$.

Node: Algorithm 3.4.1R · Lean: not yet stated

Take a point $(u,v)$ uniform in the region $C=\{0<u\le e^{-x^2/4},\ x=v/u\}$. Its ratio $x=v/u$ is normal, as the theorem below shows. The region lies in the rectangle $0<u\le1$, $|v|\le\sqrt{2/e}$, so the point is sampled by rejection from the rectangle.

*Theorem (ratio of uniforms).* Let $f\ge0$ with $I=\int f<\infty$ and $C=\{(u,v):0<u\le\sqrt{f(v/u)}\}$. Then $C$ has the area $I/2$, and if $(U,V)$ is uniform in $C$, then $V/U$ has the density $f/I$.

*Proof.* Use the variables $(u,x)$ with $v=ux$, whose Jacobian is $u$. The area of $C$ is $\int dx\int_0^{\sqrt{f(x)}}u\,du=\int f(x)/2\,dx=I/2$. A point uniform in $C$ has the density $2/I$ in the plane, hence the density $(2/I)u$ in the coordinates $(u,x)$, so the density of $x$ is $\frac2I\int_0^{\sqrt{f(x)}}u\,du=f(x)/I$. $\blacksquare$

For $f(x)=e^{-x^2/2}$ the condition $u\le\sqrt{f(x)}$ is $x^2\le-4\ln u$. The coordinate $u$ is at most $1$, and $v=ux$ satisfies $|v|\le|x|e^{-x^2/4}$, a function with its maximum $\sqrt{2/e}=0.8578$ at $x^2=2$. This gives the rectangle. To avoid the logarithm in most rounds, the algorithm uses $1-u\le-\ln u\le1/u-1$ for $0<u\le1$, which follows from $\ln t\le t-1$ applied to $t=u$ and to $t=1/u$. With $c=\sqrt{2/e}$ the steps are these.

```text
repeat:
    u <- uniform on (0,1) ; v <- c (2 U' - 1) ; x <- v / u
    if x^2 <= 4 (1 - u): return x               (inside, no logarithm)
    if x^2 >= 4 / u - 4: continue               (outside, no logarithm)
    if x^2 <= -4 ln(u): return x
```

In a run, the first draw is $u=0.30$ and $U'=0.95$, so $v=0.7720$, $x=2.5733$, $x^2=6.6218$. The bounds are $4(1-u)=2.8$ and $4/u-4=9.3333$, so neither quick test decides; the logarithm gives $-4\ln0.30=4.8159<6.6218$, and the point is rejected. The second draw is $u=0.55$, $U'=0.62$, so $v=0.2059$, $x=0.3743$ and $x^2=0.1401\le4(1-0.55)=1.8$: the point is accepted without a logarithm, and the output is $0.3743$.

For correctness, the theorem of ratio of uniforms with $f=e^{-x^2/2}$ says that a point uniform in $C$ has a ratio $x$ with the normal density. The point drawn is uniform in the rectangle, and the accepted point is uniform in $C$ because $C$ lies in the rectangle (the rejection method, Theorem C3.3.4.1.2, with uniform densities). The quick tests never contradict the exact one, since $1-u\le-\ln u\le1/u-1$: if $x^2\le4(1-u)$ then $x^2\le-4\ln u$, and if $x^2\ge4/u-4$ then $x^2\ge-4\ln u$, with equality only on the boundary, a set of probability $0$. $\blacksquare$

The area of $C$ is $\sqrt{2\pi}/2=1.2533$ and the rectangle has the area $2\sqrt{2/e}=1.7155$, so a round succeeds with probability $\sqrt{\pi e}/4=0.7306$, and the algorithm uses $2/0.7306=2.7376$ uniform numbers per deviate. The region accepted by the first test has the area $\int_0^1 4u\sqrt{1-u}\,du=16/15$, so $62.2\%$ of the rounds end at the first test. A logarithm is needed in $23.6\%$ of the rounds, which is $0.3233$ times per deviate (by numerical integration). A simulation of $400\,000$ deviates used $2.7334$ numbers and $0.3221$ logarithms per deviate and gave chi-square $22.3$ on $21$ degrees of freedom in $22$ cells, $p=0.380$. Exercises 3.4.1-20 and 3.4.1-21 make the same count for the sharper tests of the book.

The wedges of the rectangle-wedge-tail method are decreasing and nearly linear, and a nearly linear density has a sampler of its own that avoids evaluating the density in most rounds.

**Algorithm C3.3.4.1.8 (a nearly linear density, TAOCP Algorithm 3.4.1L).** Input: a density $f$ on $[0,1]$ and constants $a,b>0$ with $a-bx\le f(x)\le b-bx$ for $0\le x\le1$. Output: a deviate with the density $f$. (The book states it on $[s,s+h]$; the change of variable $x\mapsto s+hx$ gives that form.)

Node: Algorithm 3.4.1L · Lean: not yet stated

Take two uniform numbers, order them as $u\le v$, and accept $u$ when $v\le u+f(u)/b$. The pair $(u,v)$ is then uniform in the region $\{u\le v\le u+f(u)/b\}$, whose cut at $u$ has the length $f(u)/b$. When $v\le a/b$ the acceptance is certain, because $a/b\le u+f(u)/b$ by the lower bound, and $f$ need not be evaluated.

```text
loop:
    u <- U ; v <- U'
    if u > v: swap u, v
    if v <= a / b: return u
    if v <= u + f(u) / b: return u
```

Take $f(x)=\frac{12}7(1-\frac x2-\frac{x^2}2)$, a density on $[0,1]$ since its integral is $\frac{12}7\cdot\frac7{12}=1$. The factorization $1-\frac x2-\frac{x^2}2=(1-x)(1+\frac x2)$ shows that $f(x)\le b(1-x)$ holds with $b=18/7$, because $f(x)/(1-x)=\frac{12}7(1+\frac x2)$ is at most $\frac{18}7$. The lower bound concerns $f(x)+bx=\frac{12}7(1+x-\frac{x^2}2)$, which is increasing on $[0,1]$ with the minimum $\frac{12}7$ at $x=0$, so $a=12/7$ and $a/b=2/3$. The first draw is $(0.9,0.2)$: $u=0.2$ and $v=0.9>2/3$, and $u+f(u)/b=0.2+0.5867=0.7867<0.9$, so the pair is rejected. The second draw is $(0.35,0.5)$: $u=0.35$ and $v=0.5\le2/3$, so the algorithm returns $0.35$ without evaluating $f$.

The upper bound gives $u+f(u)/b\le1$, so the region lies in the triangle $0\le u\le v\le1$. The pair of sorted uniform numbers is uniform on this triangle. The region has the cut length $f(u)/b$ at $u$, so an accepted $u$ has the density $\frac{f(u)/b}{\int f/b}=f(u)$. The shortcut is valid: if $v\le a/b$ then $v\le u+f(u)/b$, since $f(u)\ge a-bu$ gives $u+f(u)/b\ge a/b$. $\blacksquare$

The region has the area $1/b$ and the triangle $1/2$, so a round succeeds with probability $2/b=7/9=0.7778$, and the number of rounds has the mean $b/2=9/7=1.2857$. A simulation of $300\,000$ deviates used $1.2832$ rounds and gave chi-square $20.0$ on $19$ degrees of freedom, $p=0.398$, against the exact distribution function $\frac{12}7(x-\frac{x^2}4-\frac{x^3}6)$.

With this tool the rectangle-wedge-tail method can be stated. The book fixes $32$ cells and a table built by Exercise 3.4.1-10. The version here uses $6$ strips of width $\frac12$ and the cut $3$, so that the tables are small enough to print and to check by hand while the structure stays the same.

**Algorithm C3.3.4.1.9 (the rectangle-wedge-tail method for the half-normal law, TAOCP Algorithm 3.4.1M).** Input: a source of uniform numbers. Output: a normal deviate.

Node: Algorithm 3.4.1M · Lean: not yet stated

Let $f(x)=\sqrt{2/\pi}\,e^{-x^2/2}$ on $x>0$. On the strip $[x_l,x_r)=[\frac j2,\frac{j+1}2)$ the density decreases from $f(x_l)$ to $f(x_r)$. Split it into the rectangle of height $f(x_r)$ (mass $r_j=\frac12f(x_r)$, uniform density) and the wedge $f-f(x_r)$ (mass $w_j$, a decreasing density that starts at $f(x_l)-f(x_r)$ and ends at $0$). Beyond $3$ the tail has the mass $t=2(1-\Phi(3))=0.0027$. The thirteen masses add up to $1$, so one component is picked with these probabilities and then sampled. The masses, to five places, are as follows.

| $j$ | $r_j$ | $w_j$ |
|---|---|---|
| 0 | 0.35207 | 0.03086 |
| 1 | 0.24197 | 0.05779 |
| 2 | 0.12952 | 0.05418 |
| 3 | 0.05399 | 0.03412 |
| 4 | 0.01753 | 0.01555 |
| 5 | 0.00443 | 0.00529 |

The rectangles hold $79.95\%$ of the mass, so most outputs cost two uniform numbers, one to pick and one to place.

```text
pick a component (rectangle j, wedge j, or tail) with the masses above
rectangle j:  X <- (j + U) / 2
wedge j:      repeat: X <- (j + U) / 2 ; V <- U' (f(xl) - f(xr))
                until V <= f(X) - f(xr)
tail:         repeat: W <- uniform on (0,1) ; X <- sqrt(9 - 2 ln W) ; T <- U
                until T X <= 3
attach a random sign
```

Three picks show the three kinds of component. A pick $0.10$ falls in $[0,0.35207)$, the rectangle $0$, and with $U=0.60$ the output is $X=0.30$. A pick $0.37$ falls in $[0.35207,0.38293)$, the wedge $0$: with $U=0.20$ and $U'=0.5$, $X=0.10$ and $V=0.5\,(f(0)-f(0.5))=0.5\cdot0.09375=0.0469$; since $f(0.1)-f(0.5)=0.0898\ge V$, the point is accepted. A pick $0.9995$ falls in the tail: with $W=0.5$, $X=\sqrt{9+1.3863}=3.2228$ and with $T=0.8$, $TX=2.578\le3$, so it is accepted. The sign comes from one more uniform number.

The components form a mixture that equals the half-normal density. The rectangle $j$ is uniform on its strip. The wedge density is proportional to $f(x)-f(x_r)$ on the strip, and the rejection method with the uniform proposal on the strip (Theorem C3.3.4.1.2) gives it: a point $(X,V)$ is uniform in the box $[x_l,x_r)\times[0,f(x_l)-f(x_r))$, and it is kept when it lies under the graph. The tail loop is also a rejection loop; that it gives exactly the half-normal law beyond $3$ is Exercise 3.4.1-11, whose solution is in X2. $\blacksquare$

Relative to the box, the acceptance probability of the wedge $j$ is $w_j/(\frac12(f(x_l)-f(x_r)))$, that is $0.658,0.525,0.482,0.452,0.427,0.404$ for $j=0,\ldots,5$, and for the tail it is $0.9138$ (Exercise 3.4.1-11). Counting one uniform number for the pick, one for each rectangle position and two for each round of a wedge or the tail, the mean is $2.5944$ per deviate without the sign. A simulation of $400\,000$ outputs used $2.5900$ and gave chi-square $18.2$ on $16$ degrees of freedom in $17$ cells, $p=0.312$, against the half-normal law. The tail has the mass $0.0027$, about $1$ output in $370$, so its cost hardly matters. With the $32$ cells of the book the wedges are nearly linear, and Algorithm C3.3.4.1.8 samples them.

The odd-even method keeps the cut into intervals but removes every transcendental function from the loop.

**Algorithm C3.3.4.1.10 (the odd-even method for normal deviates, TAOCP Algorithm 3.4.1F).** Input: a table $a_0=0<a_1<a_2<\cdots<a_t$ with $\sqrt{2/\pi}\int_{a_j}^\infty e^{-x^2/2}dx=2^{-j}$. Output: a normal deviate. No logarithm, exponential or square root is needed.

Node: Algorithm 3.4.1F · Lean: not yet stated

The interval $[a_{j-1},a_j)$ carries the half-normal mass $2^{-j}$, so the index $j$ is chosen by counting the leading ones of a random bit string, which gives the value $j$ with probability $2^{-j}$. Inside the interval the density is proportional to $e^{-x^2/2}\propto e^{-h(x)}$ with $h(x)=(x^2-a_{j-1}^2)/2$. A uniform proposal on the interval is kept with probability $e^{-h(X)}$, and this probability is realized by the parity of a decreasing chain of uniform numbers. The chain is the content of a lemma of Forsythe.

*Lemma (Forsythe).* Let $0\le h\le1$. Draw uniform numbers $U_1,U_2,\ldots$ and let $K$ be the largest $k$ with $h\ge U_1\ge U_2\ge\cdots\ge U_k$ ($K=0$ if $U_1>h$). Then $\Pr(K\text{ is even})=e^{-h}$.

*Proof.* The $k$ numbers $U_1,\ldots,U_k$ are all at most $h$ and in decreasing order with probability $h^k/k!$, because each of the $k!$ orders is equally likely. So $\Pr(K\ge k)=h^k/k!$ and $\Pr(K=k)=h^k/k!-h^{k+1}/(k+1)!$. The sum over even $k$ telescopes into the alternating series $\sum_{k\ge0}(-1)^kh^k/k!=e^{-h}$. $\blacksquare$

With $d_j=a_j-a_{j-1}$ the steps are these.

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

The table starts $a_0=0$, $a_1=0.6745$, $a_2=1.1503$, $a_3=1.5341$, $a_4=1.8627$, $a_5=2.1539$; each entry solves $\operatorname{erfc}(a_j/\sqrt2)=2^{-j}$. Let the bits be $1,1,0$, so $j=3$, $a=a_2=1.1503$ and $d_3=0.3838$. With $U=0.70$, $Y=0.2686$ and $h=(0.1343+1.1503)\cdot0.2686=0.3451$. The next uniform number is $W=0.50>0.3451$, so $K=0$, which is even, and the proposal is accepted. The output is $X=1.4190$ before the sign.

For correctness, the interval $[a_{j-1},a_j)$ has the half-normal mass $2^{-j}$ by the definition of $a_j$, and the leading-ones count gives $j$ with probability $2^{-j}$, so the interval is chosen with the right probability. The cap at $t$ moves a probability $2^{-t}$ to the last interval, which is below $10^{-9}$ for $t=30$. On the interval, $\sqrt{2/\pi}e^{-x^2/2}=\sqrt{2/\pi}e^{-a^2/2}\,e^{-h(x)}$, so the density is the uniform density weighted by $e^{-h}$. The lemma gives the acceptance probability $e^{-h(X)}$, provided $0\le h\le1$. Since $h\le(a_j^2-a_{j-1}^2)/2$ on the interval, it is enough that $a_j^2-a_{j-1}^2<2\ln2$ (this is Exercise 3.4.1-12), and the largest value of $(a_j^2-a_{j-1}^2)/2$ for $1\le j\le30$ is $0.6757<\ln2=0.6931$. The rejection method (Theorem C3.3.4.1.2) then gives the density on the interval. $\blacksquare$

With $t=30$ the exact mean number of rounds of the repeat loop is $1.1620$, and the mean number of uniform numbers in the loop is $2.5395$, plus the random bits of the choice of $j$ (about $2$). A simulation of $300\,000$ outputs, with one uniform number for each bit, used $1.1611$ rounds and $2.5384$ uniform numbers in the loop per output and gave chi-square $17.7$ on $19$ degrees of freedom against the half-normal law, $p=0.545$.

The same two ideas, a split by powers of $2$ and a minimum of uniform numbers, give the exponential law without a logarithm.

**Algorithm C3.3.4.1.11 (the exponential law with a few comparisons, TAOCP Algorithm 3.4.1S).** Input: a mean $\mu$ and the table $Q_k=\frac{\ln2}{1!}+\cdots+\frac{(\ln2)^k}{k!}$. Output: an exponential deviate with mean $\mu$.

Node: Algorithm 3.4.1S · Lean: not yet stated

Write the mean-one exponential deviate as $E=(j+W)\ln2$ where $j$ and $W\in[0,1)$ are independent, $\Pr(j)=2^{-(j+1)}$ and $W$ has the density $2\ln2\cdot2^{-w}$. The count $j$ is read from the leading ones of $U$. The density of $W$ is a mixture of the densities of minima of $k$ uniform numbers, and a minimum of $k$ numbers is sampled by $k$ draws.

```text
U <- uniform ; j <- 0
while U >= 1/2: U <- 2 U - 1 ; j <- j + 1
U <- 2 U                                   ( U is uniform again )
if U < ln 2: return mu (j ln 2 + U)
k <- 2 ; while U >= Q_k: k <- k + 1
V <- min of k fresh uniform numbers
return mu (j + V) ln 2
```

Let $U=0.35$. There is no leading one, so $j=0$ and $U\leftarrow0.70\ge\ln2=0.6931$; since $Q_2=0.9334>0.70$, $k=2$. With the two numbers $0.9$ and $0.4$, $V=0.4$ and $E=0.4\ln2=0.2773$ for $\mu=1$. Let $U=0.60$ instead: $U\ge\frac12$, so $U\leftarrow0.2$ and $j=1$, then $U\leftarrow0.4<\ln2$ and $E=\ln2+0.4=1.0931$.

The deviate $E$ has $\Pr(E>x)=e^{-x}$. Put $E=j\ln2+z$ with $0\le z<\ln2$. By the memoryless property $\Pr(E\ge j\ln 2)=2^{-j}$, so $j$ has $\Pr(j)=2^{-j}-2^{-(j+1)}=2^{-(j+1)}$, which is the probability of $j$ leading ones followed by a zero. Given $j$, $z$ has the density $2e^{-z}$ on $[0,\ln2)$, and $w=z/\ln2$ has the density $p(w)=2\ln2\,e^{-w\ln2}=\ln2\,e^{(1-w)\ln2}=\sum_{k\ge1}\frac{(\ln2)^k}{k!}\cdot k(1-w)^{k-1}$. The factor $k(1-w)^{k-1}$ is the density of the minimum of $k$ uniform numbers, and the weights $(\ln2)^k/k!$ add to $e^{\ln2}-1=1$. After the leading bits are removed, $U$ is uniform on $[0,1)$ and independent of $j$. The test $U<Q_1=\ln2$ chooses $k=1$, and then $U$ restricted to $[0,\ln2)$ is, after division by $\ln2$, a uniform number (the minimum of one number), so $E=j\ln2+U$. For $k\ge2$, $U\in[Q_{k-1},Q_k)$ has the probability $(\ln2)^k/k!$. $\blacksquare$

The mean number of uniform numbers is $1+\ln2=1.6931$: one for $U$, and $k$ more with the probability $(\ln2)^k/k!$ for $k\ge2$, so $1+\sum_{k\ge2}k(\ln2)^k/k!=1+\ln2\,(e^{\ln2}-1)=1+\ln2$. A simulation of $300\,000$ deviates used $1.6919$ and gave chi-square $23.2$ on $39$ degrees of freedom, $p=0.979$. The table $Q_k$ starts $0.6931,0.9334,0.9889,0.9985,0.9998$.

The gamma law has no inverse in closed form and no short chain of comparisons, so the algorithm falls back on rejection with a proposal that has heavy tails: a Cauchy deviate.

**Algorithm C3.3.4.1.12 (the gamma law of order $a>1$, TAOCP Algorithm 3.4.1A).** Input: a real $a>1$. Output: a deviate with the density $x^{a-1}e^{-x}/\Gamma(a)$.

Node: Algorithm 3.4.1A · Lean: not yet stated

Propose a Cauchy deviate scaled to the mode $a-1$ and the width $s=\sqrt{2a-1}$, and apply the rejection method with the ratio that the next lemma bounds by $1$.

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

*Proof.* The point is that the derivative of $g$ factors, with a square in the numerator. First $g(0)=0$, and $g'(t)=\frac{2t}{s^2+t^2}+\frac{a-1}{a-1+t}-1=\frac{2t}{s^2+t^2}-\frac t{a-1+t}=\frac{t[2(a-1+t)-(s^2+t^2)]}{(s^2+t^2)(a-1+t)}$. With $s^2=2a-1$ the bracket is $2a-2+2t-2a+1-t^2=-(t-1)^2$. So $g'(t)=-t(t-1)^2/\big((s^2+t^2)(a-1+t)\big)$ with a positive denominator, hence $g'>0$ for $t<0$ and $g'<0$ for $t>0$ (except at $t=1$). So $g$ increases up to $0$ and decreases afterwards, and $g\le g(0)=0$. $\blacksquare$

For $a=3$, so $s=\sqrt5=2.2361$, the first draw is $U=0.80$: $Y=\tan(0.8\pi)=-0.7265$ and $X=2.2361\cdot(-0.7265)+2=0.3754$. The test ratio is $(1+Y^2)\exp(2\ln(0.3754/2)-s Y)=0.2733$, and $V=0.5>0.2733$, so the draw is rejected. The second draw is $U=0.97$, $U'=0.4$: $Y=-0.0945$, $X=1.7886$ and the ratio is $0.9969\ge0.4$, so the output is $1.7886$.

The proposal $X=sY+a-1$ has the density $q(x)=\frac1{\pi s}\big(1+\frac{(x-a+1)^2}{s^2}\big)^{-1}$. With $t=x-a+1$ the target density $f(x)=x^{a-1}e^{-x}/\Gamma(a)$ satisfies $\ln\frac{f(x)}{q(x)}=\ln C+g(t)$, where $C=\pi s(a-1)^{a-1}e^{-(a-1)}/\Gamma(a)$ and $g$ is the function of the lemma (the term $\ln(1+t^2/s^2)$ is $\ln(1+Y^2)$ and $\ln(1+t/(a-1))=\ln(X/(a-1))$). By the lemma $f\le Cq$ with equality at the mode, so the rejection method with $c=C$ applies, and the acceptance test is $f/(Cq)=e^{g}=(1+Y^2)\exp((a-1)\ln(X/(a-1))-sY)$. Values with $X\le0$ lie outside the support and are rejected. $\blacksquare$

The mean number of rounds is $C=\pi s(a-1)^{a-1}e^{-(a-1)}/\Gamma(a)$, which is $1.9014$ for $a=3$, $1.9375$ for $a=2.5$ and $1.8042$ for $a=10$. Simulations of $300\,000$ deviates gave $1.9009$, $1.9371$ and $1.8054$ rounds and chi-square values $17.3$ on $13$ degrees of freedom ($p=0.186$), $12.4$ on $13$ ($p=0.493$) and $17.3$ on $16$ ($p=0.364$). A round costs a tangent, and a logarithm and an exponential when $X>0$. A round with $X\le0$ uses one uniform number and the others use two, so for $a=3$, where $\Pr(X>0)=\frac12+\frac1\pi\arctan\frac{a-1}s=0.7323$, the mean is $1.9014\cdot1.7323=3.2938$ uniform numbers per deviate; the simulation above used $3.2932$. As $a$ grows the mean number of rounds falls to $\sqrt\pi=1.7725$, and it is $1.7754$ at $a=100$ and $1.7727$ at $a=1000$.

The last algorithm is for a finite law, where the inverse method needs a search through the table and the alias method needs none.

**Algorithm C3.3.4.1.13 (the alias method for a finite law, TAOCP eq. 3.4.1-(3)).** Input: probabilities $p_0,\ldots,p_{k-1}$ with sum $1$, and two tables $P_0,\ldots,P_{k-1}$ and $Y_0,\ldots,Y_{k-1}$ made for them once. Output: a value $j$ with probability $p_j$, from one uniform number and one comparison.

Node: none · Lean: not yet stated

Cut the total mass $k$ of the numbers $q_j=kp_j$ into $k$ cells of height $1$, so that each cell holds at most two values: the value $j$ with height $P_j$ and a second value $Y_j$ with height $1-P_j$. A uniform number picks a cell and then picks one of its two values. That such a cut exists for every law, and how to make the tables in $O(k)$ steps, is Exercise 3.4.1-7; its solution is in X2.

```text
u <- k U ; j <- floor(u) ; v <- u - j
if v < P_j: return j
return Y_j
```

Take $k=5$ and $p=(7,1,5,6,1)/20$, so $q=(\frac74,\frac14,\frac54,\frac32,\frac14)$. One table for this law is $P=(1,\frac14,\frac14,\frac34,\frac14)$ and $Y=(0,2,0,2,3)$; the entry $Y_0$ is never used, since $P_0=1$. Adding up where each value appears shows that the table is exact: The value $0$ comes from its own cell and from the cell $2$, with the probability $\frac15\big(1+\frac34\big)=\frac7{20}$. The value $2$ comes from its own cell and from the cells $1$ and $3$, with $\frac15\big(\frac14+\frac34+\frac14\big)=\frac5{20}$. The value $3$ gets $\frac15\big(\frac34+\frac34\big)=\frac6{20}$, and the values $1$ and $4$ get $\frac15\cdot\frac14=\frac1{20}$ each. Sampling with $U=0.83$ gives $u=4.15$, $j=4$ and $v=0.15<\frac14$, so the output is $4$. With $U=0.47$, $u=2.35$, $j=2$ and $v=0.35\ge\frac14$, so the output is $Y_2=0$.

The cell $j=\lfloor kU\rfloor$ is uniform on $\{0,\ldots,k-1\}$, and given $j$ the fraction $v$ is uniform on $[0,1)$. So the sampler returns $i$ with the probability $\frac1k\big(P_i+\sum_{j:Y_j=i}(1-P_j)\big)$, and the output has the law $p$ exactly when this sum is $q_i=kp_i$ for every $i$. Exercise 3.4.1-7 builds tables that meet this condition. A simulation of $300\,000$ draws with the table above gave chi-square $2.2$ on $4$ degrees of freedom, $p=0.693$. $\blacksquare$

The tables take $O(k)$ operations, once. Each draw then uses one uniform number, a multiplication, a comparison and two table lookups, whatever $k$ is.

### Costs and comparisons

The table puts the costs side by side; each row is exact or comes from an integral, and the simulations above agree with it.

| Method | Uniform numbers per output | Other work per output |
|---|---|---|
| inverse of $F$ | $1$ | one evaluation of $F^{-1}$ |
| alias | $1$ | one comparison and two lookups |
| polar (pairs) | $1.2732$ | $\frac12$ logarithm and $\frac12$ square root |
| ratio | $2.7376$ | $0.3233$ logarithms |
| rectangle-wedge-tail ($6$ strips) | $2.5944$ | a table search; an exponential per wedge round, a logarithm and a square root per tail round |
| odd-even | $2.5395$ plus about $2$ bits | comparisons and a table only |
| exponential, Algorithm C3.3.4.1.11 | $1.6931$ | comparisons and a table only |
| gamma, $a=3$ | $3.2938$ | a tangent per round, a logarithm and an exponential per round with $X>0$ |
| Poisson by products | $\mu+1$ | one multiplication per number |

The best choice depends on the machine: a method with a table and comparisons wins where the logarithm is slow, and the polar method wins where the logarithm is fast and the code must be short.

### The exercises

Do the exercises in the order of the table. Exercises 3.4.1-1 to 3.4.1-4 use uniform numbers directly and through the maximum of two of them, and make a good start. Exercises 3.4.1-5 to 3.4.1-8 treat mixtures, a rejection loop and the alias method, and Exercise 3.4.1-7 supplies the tables that Algorithm C3.3.4.1.13 assumes. Exercises 3.4.1-9 to 3.4.1-12 prove the facts that the rectangle-wedge-tail and odd-even methods rest on, so they are the natural companions of those two algorithms. Exercises 3.4.1-13 to 3.4.1-15 treat linear maps and sums of normal and other deviates. Exercises 3.4.1-16 to 3.4.1-19 give gamma, geometric and negative binomial deviates, and Exercises 3.4.1-20 and 3.4.1-21 count the cost of the ratio method with the sharper tests. The later exercises extend the methods to other laws and to points on an ellipsoid.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.4.1-1 | 10 |  | K3 | not yet stated | X2, Exercise 3.4.1-1 |
| 3.4.1-2 | 16 | M | K3 | not yet stated | X2, Exercise 3.4.1-2 |
| 3.4.1-3 | 14 | ▶ | informal | not yet stated | X2, Exercise 3.4.1-3 |
| 3.4.1-4 | 20 | M | K1 | not yet stated | X2, Exercise 3.4.1-4 |
| 3.4.1-5 | 21 | ▶ | K5 | not yet stated | X2, Exercise 3.4.1-5 |
| 3.4.1-6 | 21 | HM | K7 | not yet stated | X2, Exercise 3.4.1-6 |
| 3.4.1-7 | 20 | ▶ | K5 | not yet stated | X2, Exercise 3.4.1-7 |
| 3.4.1-8 | 15 | M | K3 | not yet stated | X2, Exercise 3.4.1-8 |
| 3.4.1-9 | 10 | HM | K1 | not yet stated | X2, Exercise 3.4.1-9 |
| 3.4.1-10 | 24 | ▶ HM | K7 | not yet stated | X2, Exercise 3.4.1-10 |
| 3.4.1-11 | 27 | ▶ HM | K5 | not yet stated | X2, Exercise 3.4.1-11 |
| 3.4.1-12 | 23 | HM | K5 | not yet stated | X2, Exercise 3.4.1-12 |
| 3.4.1-13 | 25 | HM | K5 | not yet stated | X2, Exercise 3.4.1-13 |
| 3.4.1-14 | 21 | M | K3 | not yet stated | X2, Exercise 3.4.1-14 |
| 3.4.1-15 | 21 | HM | K3 | not yet stated | X2, Exercise 3.4.1-15 |
| 3.4.1-16 | 22 | ▶ HM | K5 | not yet stated | X2, Exercise 3.4.1-16 |
| 3.4.1-17 | 24 | ▶ M | K5 | not yet stated | X2, Exercise 3.4.1-17 |
| 3.4.1-18 | 24 | M | K5 | not yet stated | X2, Exercise 3.4.1-18 |
| 3.4.1-19 | 22 |  | K5 | not yet stated | X2, Exercise 3.4.1-19 |
| 3.4.1-20 | 20 | M | K5 | not yet stated | X2, Exercise 3.4.1-20 |
| 3.4.1-21 | 29 | HM | K7 | not yet stated | X2, Exercise 3.4.1-21 |
| 3.4.1-22 | 40 | HM | K5 | not yet stated | X2, Exercise 3.4.1-22 |
| 3.4.1-23 | 23 | HM | K5 | not yet stated | X2, Exercise 3.4.1-23 |
| 3.4.1-24 | 40 | HM | informal | not yet stated | X2, Exercise 3.4.1-24 |
| 3.4.1-25 | 25 | M | K5 | not yet stated | X2, Exercise 3.4.1-25 |
| 3.4.1-26 | 18 | M | K3 | not yet stated | X2, Exercise 3.4.1-26 |
| 3.4.1-27 | 22 |  | K5 | not yet stated | X2, Exercise 3.4.1-27 |
| 3.4.1-28 | 35 | HM | K7 | not yet stated | X2, Exercise 3.4.1-28 |
| 3.4.1-29 | 20 | M | K5 | not yet stated | X2, Exercise 3.4.1-29 |
| 3.4.1-30 | 30 | M | K5 | not yet stated | X2, Exercise 3.4.1-30 |
| 3.4.1-31 | 39 | HM | K7 | not yet stated | X2, Exercise 3.4.1-31 |
| 3.4.1-32 | 30 | HM | K7 | not yet stated | X2, Exercise 3.4.1-32 |
| 3.4.1-33 | 20 |  | K5 | not yet stated | X2, Exercise 3.4.1-33 |

### Lean

The arguments of this chapter concern densities, integrals and independent real random variables, so a Lean statement of the continuous results (the inverse method, rejection, the polar and ratio methods) would need measure theory, and the proofs above stand without a formal counterpart. The finite parts are the natural ones to formalize first: that an alias table is exact for given rational probabilities, which is the sum check of the worked run in general, and that the parity chain of Algorithm C3.3.4.1.10 has probability $e^{-h}$, which is a power series identity.

### Notes and history

The rejection method goes back to von Neumann: it first appears in a letter of his from May 1947, of which a facsimile was printed in 1987 in a special issue of *Los Alamos Science* in memory of Stanislaw Ulam. The rectangle-wedge-tail method is due to Marsaglia, the odd-even method to Forsythe with a better choice of intervals by Ahrens and Dieter, the ratio method to Kinderman and Monahan, the polar method to Box, Muller and Marsaglia, and the alias method to Walker.

Two facts are left to exercises of the section: the tail loop of the rectangle-wedge-tail method (Exercise 3.4.1-11) and the existence and construction of the alias tables (Exercise 3.4.1-7). The six-strip version of the rectangle-wedge-tail method is a simplification for hand work, and the $32$-cell constants of the book come from the construction of Exercise 3.4.1-10. Every simulation quoted here drew its uniform numbers from a Mersenne Twister started afresh with seed $341$, so the simulations test the algorithms and not the generators of Section 3.2.
