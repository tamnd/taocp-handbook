---
title: Some asymptotic calculations
follows: "1.2.11.3"
nodes: [TACDQGD0S2, TAWARCR6R7, TARR5ZVXYG, TA49N7ZT9R, TAC9XV0GX3, TAM8ZK8DEJ, TAHHR66KSW, TADV1EVMP5, TADZYKRXBK, TAVKMMJZAZ, TAVKJ30ZB5, TAK2P03SBW, TAG5N33C8A, TAJ7BS8GDF, TA7TJQDG3J, TA3GKQW5EX, TA2HMW6KBH, TAW2XR1EWM, TAYSC8E1TP, TAEEFV9391, TAADTS71HC]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.5, C1.1.2.9, C1.1.2.10, C1.1.2.11.1, C1.1.2.11.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Some asymptotic calculations

### Overview

Three sums look alike. $P(n)$ and $Q(n)$ have $n+1$ and $n$ terms, $R(n)$ has infinitely many, and in each the terms are products of fractions that stay close to $1$ for a while and then fall away. How large is each when $n$ is large? To first order the answer is the same for all three, $\sqrt{\pi n/2}$, and the sums part company only in the second term, which is $-\frac23$ for $P$, $-\frac13$ for $Q$ and $+\frac13$ for $R$. Section 1.2.11.3 finds these sizes with three different tools, and the interest of the section lies as much in the tools as in the result, since the same toolbox (Stirling's series, Euler's summation formula, a change of variable near a peak) serves for many sums met in the analysis of algorithms.

For $Q$ and $R$ the route goes through the incomplete gamma function $\gamma(a,x)$. Eq. (4) says that $Q+R$ equals $n!\,e^n/n^n$, eq. (9) writes $R$ as that number times $\gamma(n,n)/(n-1)!$, and Theorem A gives the size of $\gamma(x+1,x+y)/\Gamma(x+1)$ for large $x$. Its proof cuts the Gamma integral at its peak $t=x$, handles the upper tail by the substitution $v=u-\ln(1+u)$, and handles the short middle piece by a Taylor expansion. The sum $P(n)$ needs another idea, the comparison of a sum with an integral by Euler's formula, and it ends in the same incomplete gamma function.

### The ideas

The first observation is that $Q$ and $R$ are two halves of one exponential series. The terms of $Q$ are, after a rescaling by $n!/n^n$, the first $n$ terms of the series for $e^n$, and the terms of $R$ are the remaining ones. That gives eq. (4) at once. Stirling's formula puts the size of $Q+R$ at $\sqrt{2\pi n}$, so if the two parts are about equal, each is about $\sqrt{\pi n/2}$; the work is to find out how unequal they are.

A partial sum of the series for $e^x$ is $e^x$ times the part of the integral of $e^{-t}t^{n-1}$ that lies on one side of $x$, and this is how the incomplete gamma function enters (eqs. (5) and (9)). With $x=n$ the cut falls at the peak of the integrand, so the fraction is close to $\frac12$ and the whole question is the size of the deviation from $\frac12$.

Near its peak at $t=x$ the integrand $e^{-t}t^x$ looks like a Gaussian. A change of variable that turns $t^xe^{-t}$ into $e^{-xv}$ moves all the dependence on $x$ into one exponential and leaves a function of $v$ that has a power series in $\sqrt v$. Watson's lemma then turns each power of $v$ into a gamma value and a power of $x$. For the short piece of the integral between $x$ and $x+y$ no such trick is needed, because its length stays bounded and a few terms of the Taylor series of the exponent suffice.

The sum $P(n)$ is treated differently. After Stirling's formula its terms are close to $j^{n+1/2}e^{-j}$, and Euler's formula replaces the sum of these by the integral, plus half the last term, plus a small remainder. The integral is again a value of $\gamma$, so Theorem A applies to it too.

Two tools that the section uses without a number of their own get a statement and a proof below, because the tail estimate rests on them: the change of variable, Lemma C1.1.2.11.3.11, and Watson's lemma, Lemma C1.1.2.11.3.16. The five-term forms of $P$, $Q$ and $R$ are Theorems C1.1.2.11.3.27 to C1.1.2.11.3.29.

### Definitions, results and proofs

To compare the three sums, the first thing needed is a definition of each in a form that shows its terms.

**Definition C1.1.2.11.3.1 (the sum $P(n)$, TAOCP eq. 1.2.11.3(1)).** For an integer $n \ge 1$ let

$$P(n) = \sum_{k=0}^{n} \frac{(n-k)^k\, (n-k)!}{n!} = 1 + \frac{n-1}{n} + \frac{(n-2)^2}{n(n-1)} + \cdots.$$

Node: TACDQGD0S2 · Lean: `TAOCP.S1_2_11.P`

The term $k=0$ is $1$ and the term $k=n$ is $0^n\cdot 0!/n! = 0$, so $P(n)$ has $n$ nonzero terms. They are positive, they fall slowly at first and then fast, and that is the shape that the asymptotic analysis has to capture. For $n=5$ the terms for $k=0,\ldots,5$ are $1$, $\frac45$, $\frac9{20}$, $\frac2{15}$, $\frac1{120}$ and $0$, so $P(5)=\frac{287}{120}\approx 2.391667$; the term for $k=2$, for instance, is $3^2\cdot 3!/5! = 54/120=\frac9{20}$, and the term for $k=4$ is $1^4\cdot1!/5!=\frac1{120}$. The first values are $P(1)=1$, $P(2)=\frac32$, $P(3)=\frac{11}6$ and $P(4)=\frac{17}8$, which already show a slow growth.

The second sum has a simpler look, a product of factors that decrease by steps of $1/n$.

**Definition C1.1.2.11.3.2 (the sum $Q(n)$, TAOCP eq. 1.2.11.3(2)).** For an integer $n \ge 1$ let

$$Q(n) = \sum_{k=1}^{n} \frac{n!}{(n-k)!\, n^k} = 1 + \frac{n-1}{n} + \frac{n-2}{n}\cdot\frac{n-1}{n} + \cdots.$$

Node: TAWARCR6R7 · Lean: `TAOCP.S1_2_11.Q`

Since $n!/(n-k)! = n(n-1)\cdots(n-k+1)$, the $k$-th term is the product $\frac nn\cdot\frac{n-1}{n}\cdots\frac{n-k+1}{n}$ of $k$ factors, of which the first is $1$, and the last term, with $k=n$, is $n!/n^n$. For $n=5$ and $k=3$ the product is $\frac55\cdot\frac45\cdot\frac35=\frac{12}{25}$, and the five terms are $1$, $\frac45$, $\frac{12}{25}$, $\frac{24}{125}$ and $\frac{24}{625}$, with sum $Q(5)=\frac{1569}{625}=2.5104$. The values for $n=1,2,3,4$ are $1$, $\frac32$, $\frac{17}9$ and $\frac{71}{32}$.

The third sum continues in the other direction, with factors that decrease because the denominators grow.

**Definition C1.1.2.11.3.3 (the sum $R(n)$, TAOCP eq. 1.2.11.3(3)).** For an integer $n \ge 1$ let

$$R(n) = \sum_{k \ge 0} \frac{n!\, n^k}{(n+k)!} = 1 + \frac{n}{n+1} + \frac{n}{n+1}\cdot\frac{n}{n+2} + \cdots.$$

Node: TARR5ZVXYG · Lean: `TAOCP.S1_2_11.R`

Because $(n+k)!/n! = (n+1)\cdots(n+k)$, the term $k\ge1$ is the product $\prod_{j=1}^{k}\frac{n}{n+j}$ of $k$ factors, each below $1$, so the terms decrease. The series converges: the ratio of the term $k+1$ to the term $k$ is $n/(n+k+1)$, which for $k\ge n$ is at most $n/(2n+1)<\frac12$, so a geometric series dominates the tail. For $n=5$ the first terms are $1$, $0.833333$, $0.595238$, $0.372024$, $0.206680$, $0.103340$, and the whole series sums to $R(5)=3.188665$. Although $R$ has infinitely many terms against the $n$ terms of $Q$, the two sums turn out to have the same size, because the terms of $R$ fall off quickly.

The relation between $Q$ and $R$ is exact, and it is the starting point of everything that follows.

**Theorem C1.1.2.11.3.4 (the sum of $Q$ and $R$, TAOCP eq. 1.2.11.3(4)).** For every integer $n \ge 1$,

$$Q(n) + R(n) = \frac{n!\, e^n}{n^n}.$$

Node: TA49N7ZT9R · Lean: `TAOCP.S1_2_11.eq4_QR`

By Stirling's formula, $n!\approx\sqrt{2\pi n}\,(n/e)^n$, so the right side is about $\sqrt{2\pi n}$; if $Q$ and $R$ have the same size, each is about $\sqrt{2\pi n}/2=\sqrt{\pi n/2}$. The proof shows that the two sums are the two pieces into which the index $j$ splits the series for $e^n$. For $n=5$, $Q(5)+R(5)=2.510400+3.188665=5.699065$, and $5!\,e^5/5^5=120\cdot148.413159/3125=5.699065$ as well.

*Proof.* The idea is to rewrite both sums in terms of a single index $j$ so that each term becomes $\frac{n!}{n^n}\cdot\frac{n^j}{j!}$. In $Q(n)$ put $j=n-k$. Then $j$ runs from $0$ to $n-1$, and $n^{-k}=n^{j-n}$ gives $\frac{n!}{(n-k)!\,n^k}=\frac{n!}{n^n}\cdot\frac{n^j}{j!}$, so $Q(n)=\frac{n!}{n^n}\sum_{j=0}^{n-1}\frac{n^j}{j!}$. In $R(n)$ put $j=n+k$; then $\frac{n!\,n^k}{(n+k)!}=\frac{n!}{n^n}\cdot\frac{n^j}{j!}$ and $j$ runs from $n$ to infinity. The two ranges of $j$ do not overlap, and together they cover all $j\ge0$, so $Q(n)+R(n)=\frac{n!}{n^n}\sum_{j\ge0}\frac{n^j}{j!}=\frac{n!}{n^n}e^n$. $\square$

The proof shows that $Q$ is a partial sum of the exponential series, and the tail of that series is what the incomplete gamma function describes. For that the exponential series needs its remainder in integral form.

**Theorem C1.1.2.11.3.5 (Taylor's formula with the integral remainder, TAOCP eq. 1.2.11.3(5)).** Let $n \ge 0$ be an integer and let $f$ have $n+1$ continuous derivatives on an interval that contains $0$ and $x$. Then

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!}\, x^k + \int_0^x \frac{t^n}{n!}\, f^{(n+1)}(x - t)\, dt.$$

Node: TAC9XV0GX3 · Lean: not yet stated

The sum is the Taylor polynomial of degree $n$ at $0$, and the integral is its error written exactly, with no unknown intermediate point. The section needs only the case $f=e^x$, where every derivative is $e^x$; with $n-1$ in place of $n$ the formula then reads

$$e^x - \sum_{k=0}^{n-1} \frac{x^k}{k!} = \frac{1}{(n-1)!} \int_0^x t^{n-1}\, e^{x-t}\, dt = \frac{e^x}{(n-1)!} \int_0^x e^{-t}\, t^{n-1}\, dt.$$

So the tail of the exponential series is $e^x$ times an integral of $e^{-t}t^{n-1}$, which is the incomplete gamma function of the next definition. Two cases show that the formula is exact and not only asymptotic. For $f=e^x$, $n=3$ and $x=3$ the left side of the display is $e^3-(1+3+\frac92+\frac92)=20.085537-13=7.085537$, and one sixth of $\int_0^3t^3e^{3-t}\,dt=42.513222$ is the same number. For $f(x)=\ln(1+x)$ with $n=1$ and $x=1$ the formula says $\ln2=0+1-\int_0^1t\,(2-t)^{-2}\,dt$, and indeed that integral is $1-\ln2=0.306853$.

*Proof.* The proof is an induction on $n$ whose step is one integration by parts. For $n=0$ the claim is $f(x)=f(0)+\int_0^xf'(x-t)\,dt$, which is the fundamental theorem of calculus after the change $s=x-t$. Suppose the claim holds for $n-1$, with the remainder $\int_0^x\frac{t^{n-1}}{(n-1)!}f^{(n)}(x-t)\,dt$. Integrate it by parts with $U=f^{(n)}(x-t)$ and $dV=t^{n-1}\,dt/(n-1)!$, so that $dU=-f^{(n+1)}(x-t)\,dt$ and $V=t^n/n!$. This gives

$$\int_0^x \frac{t^{n-1}}{(n-1)!} f^{(n)}(x - t)\, dt = \frac{x^n}{n!} f^{(n)}(0) + \int_0^x \frac{t^n}{n!} f^{(n+1)}(x - t)\, dt.$$

The first term on the right is the term $k=n$ of the sum, so the claim holds for $n$. For the case $f=e^x$ replace $n$ by $n-1$, put $f^{(n)}(x-t)=e^{x-t}$ and take $e^x$ out of the integral. $\square$

With the remainder in hand, the function that measures the tail can be named.

**Definition C1.1.2.11.3.6 (the incomplete gamma function, TAOCP eq. 1.2.11.3(6)).** For $a > 0$ and $x \ge 0$ let

$$\gamma(a, x) = \int_0^x e^{-t}\, t^{a-1}\, dt.$$

Node: TAM8ZK8DEJ · Lean: not yet stated

The integral converges at $0$ for $a>0$ because $0\le e^{-t}t^{a-1}\le t^{a-1}$ on $(0,1]$ and $\int_0^1t^{a-1}\,dt=1/a$; hence $\gamma(a,x)$ exists and increases with $x$. As $x\to\infty$ it tends to $\Gamma(a)=\int_0^\infty e^{-t}t^{a-1}\,dt$, which explains the name. The case $f=e^x$ of Theorem C1.1.2.11.3.5 gives $e^x-\sum_{k<n}x^k/k!=e^x\gamma(n,x)/(n-1)!$, that is, for an integer $n\ge1$,

$$\sum_{k=0}^{n-1} \frac{x^k}{k!} = e^x\Bigl(1 - \frac{\gamma(n, x)}{(n-1)!}\Bigr).$$

For $n=1$ this is $\gamma(1,x)=1-e^{-x}$, and $\gamma(2,1)=\int_0^1te^{-t}\,dt=1-2/e=0.264241$. For $n=3$ and $x=2$ the relation says $1+2+2=e^2\bigl(1-\gamma(3,2)/2\bigr)$, and indeed $\gamma(3,2)/2=0.323324=1-5e^{-2}$.

Two series for $\gamma$ follow, one with alternating signs and one with positive terms, and the second turns out to be the useful one.

**Theorem C1.1.2.11.3.7 (the power series of $\gamma$, TAOCP eq. 1.2.11.3(7)).** For $a > 0$ and $x \ge 0$,

$$\gamma(a, x) = \sum_{k \ge 0} \frac{(-1)^k\, x^{k+a}}{k!\,(k+a)} = \frac{x^a}{a} - \frac{x^{a+1}}{a+1} + \frac{x^{a+2}}{2!\,(a+2)} - \cdots.$$

Node: TAHHR66KSW · Lean: not yet stated

The series is the integral of the series of $e^{-t}$, taken term by term. It converges for every $x$ and serves for small $x$; for large $x$ its terms are large and of both signs, so digits are lost. For $a=2$ and $x=1$ it is $\frac12-\frac13+\frac18-\frac1{30}+\frac1{144}-\cdots$, with partial sums $0.5$, $0.1667$, $0.2917$, $0.2583$, $0.2653$ that oscillate toward the limit $1-2/e=0.264241$.

*Proof.* The idea is that uniform convergence permits integration term by term. On $[0,x]$ the series $e^{-t}=\sum_k(-t)^k/k!$ converges uniformly, and $t^{a-1}$ is integrable, so the series multiplied by $t^{a-1}$ can be integrated term by term. Since $\int_0^xt^{k+a-1}\,dt=x^{k+a}/(k+a)$, the claim follows. $\square$

The alternating signs can be removed by a factor $e^x$.

**Theorem C1.1.2.11.3.8 (the series of $e^x \gamma$, TAOCP eq. 1.2.11.3(8)).** For $a > 0$ and $x \ge 0$,

$$e^x\, \gamma(a, x) = \sum_{k \ge 0} \frac{x^{k+a}}{a(a+1)\cdots(a+k)} = \frac{x^a}{a} + \frac{x^{a+1}}{a(a+1)} + \cdots.$$

Node: TADV1EVMP5 · Lean: not yet stated

All terms are positive, so there is no loss of digits for any $x$, and this is the series that gives $R(n)$ in the next theorem. For $a=2$ and $x=1$ it is $\frac12+\frac16+\frac1{24}+\cdots=\sum_{k\ge2}1/k!=e-2=0.718282$, and the left side is $e\cdot0.264241=0.718282$.

*Proof.* The proof turns the series into the solution of a differential equation. Let $S(x)$ be the sum of the series. The ratio of two successive terms is $x/(a+k+1)$, so the series converges for all $x$ and may be differentiated term by term. The derivative of $x^{k+a}/(a\cdots(a+k))$ is $x^{k+a-1}/(a\cdots(a+k-1))$ for $k\ge1$ and $x^{a-1}$ for $k=0$, so $S'(x)=x^{a-1}+S(x)$. Hence $(e^{-x}S)'=e^{-x}x^{a-1}$. As $x\to0$ the value $e^{-x}S(x)$ tends to $0$, since $S(x)\sim x^a/a$. Integrating from $0$ gives $e^{-x}S(x)=\gamma(a,x)$. $\square$

Now $R(n)$ can be written with $\gamma$.

**Theorem C1.1.2.11.3.9 ($R$ in terms of $\gamma$, TAOCP eq. 1.2.11.3(9)).** For every integer $n \ge 1$,

$$R(n) = \frac{n!\, e^n}{n^n}\cdot\frac{\gamma(n, n)}{(n-1)!}.$$

Node: TADZYKRXBK · Lean: not yet stated

Together with Theorem C1.1.2.11.3.4 and the relation after Definition C1.1.2.11.3.6 this gives $Q(n)=\frac{n!\,e^n}{n^n}\bigl(1-\gamma(n,n)/(n-1)!\bigr)$. So both $Q$ and $R$ are determined by one number, $\gamma(n,n)/(n-1)!$, the part of the Gamma integral that lies left of its peak; the problem is reduced to the size of this ratio. For $n=5$, $5!\,e^5/5^5=5.699065$ and $\gamma(5,5)/4!=0.559507$, and the product $3.188665$ is $R(5)$.

*Proof.* Put $a=x=n$ in Theorem C1.1.2.11.3.8. Since $n(n+1)\cdots(n+k)=(n+k)!/(n-1)!$,

$$e^n\, \gamma(n, n) = (n-1)!\, n^n \sum_{k \ge 0} \frac{n^k}{(n+k)!}.$$

Multiply by $n!/\bigl(n^n(n-1)!\bigr)$; the right side becomes $n!\sum_kn^k/(n+k)!=R(n)$. $\square$

The question now is how large $\gamma(n,n)/(n-1)!$ is. Theorem A answers it for the more general ratio $\gamma(x+1,x+y)/\Gamma(x+1)$, and its proof begins with an exact splitting at the peak of the integrand.

**Theorem C1.1.2.11.3.10 (the split of the ratio, TAOCP eq. 1.2.11.3(10)).** For $x > 0$ and real $y$ with $x + y > 0$,

$$\frac{\gamma(x+1, x+y)}{\Gamma(x+1)} = 1 - \frac{1}{\Gamma(x+1)} \int_x^\infty e^{-t}\, t^x\, dt + \frac{1}{\Gamma(x+1)} \int_x^{x+y} e^{-t}\, t^x\, dt.$$

Node: TAVKMMJZAZ · Lean: not yet stated

The first integral is the upper tail beyond the peak at $t=x$, and the second is a signed integral over a piece of length $y$, negative when $y<0$. The two need different treatment: the tail needs a change of variable, and the bounded middle piece needs only a Taylor series. For the three sums, $x=n-1$ and $y=1$ serve for $Q$ and $R$. For $x=4$ and $y=1$ the left side is $\gamma(5,5)/\Gamma(5)=0.559507$, the tail is $0.628837$ and the middle piece is $0.188344$, and indeed $1-0.628837+0.188344=0.559507$.

*Proof.* By definition $\gamma(x+1,x+y)=\Gamma(x+1)-\int_{x+y}^\infty e^{-t}t^x\,dt$. Write $\int_{x+y}^\infty=\int_x^\infty-\int_x^{x+y}$, which holds for both signs of $y$, and divide by $\Gamma(x+1)$. $\square$

To handle the tail, the substitution that removes $(1+u)^x$ from the integrand is needed first.

**Lemma C1.1.2.11.3.11 (the change of variable $v = u - \ln(1+u)$, TAOCP Section 1.2.11.3, text before eq. (11)).** Let $v = u - \ln(1+u)$ for $u \ge 0$. Then $v$ is a continuous, strictly increasing function of $u$ with $v(0) = 0$ and $v \to \infty$ as $u \to \infty$. For every real $x$ and every $u > 0$,

$$(1+u)^x\, e^{-xu} = e^{-xv}, \qquad du = \Bigl(1 + \frac1u\Bigr) dv.$$

Node: none

All the dependence of the integrand on $x$ goes into the exponent $-xv$. The price is the factor $1+1/u$, which is large near $u=0$ and must be written as a function of $v$, which Lemma C1.1.2.11.3.13 does. For $u=\frac12$ one finds $v=0.5-\ln1.5=0.0945349$; with $x=2$ both $(1.5)^2e^{-1}$ and $e^{-2v}$ equal $0.827728$, and the slope $dv/du=u/(1+u)=\frac13$ gives $du/dv=3=1+1/u$.

*Proof.* The derivative is $dv/du=1-\frac1{1+u}=\frac u{1+u}$, positive for $u>0$, so $v$ is strictly increasing. Also $v(0)=0$, and $v\to\infty$ since $\ln(1+u)=o(u)$. Exponentiating $x\ln(1+u)-xu=-xv$ gives the first equation, and inverting $dv/du=u/(1+u)$ gives $du/dv=(1+u)/u=1+1/u$. $\square$

The substitution applies directly to the upper tail.

**Theorem C1.1.2.11.3.12 (the tail integral after the substitution, TAOCP eq. 1.2.11.3(11)).** For $x > 0$ let $I_1 = \int_x^\infty e^{-t}\, t^x\, dt$. Let $u$ be the function of $v$ that Lemma C1.1.2.11.3.11 defines. Then

$$I_1 = e^{-x} x^x \int_0^\infty x\, e^{-xu}(1+u)^x\, du = e^{-x} x^x \int_0^\infty x\, e^{-xv}\Bigl(1 + \frac1u\Bigr) dv.$$

Node: TAK2P03SBW · Lean: not yet stated

The first form moves the lower limit to $0$ and shows the factor $e^{-x}x^x$ that sets the scale. The second is a Laplace integral: its weight $xe^{-xv}$ has total mass $1$, so $I_1/(e^{-x}x^x)$ is the mean value of $1+1/u$ under that weight. For $x=10$ this ratio is $4.660216$, and a direct quadrature of $\int_0^\infty10\,e^{-10u}(1+u)^{10}\,du$ gives the same value.

*Proof.* Put $t=x(1+u)$. Then $dt=x\,du$, $t$ runs from $x$ to $\infty$ as $u$ runs from $0$ to $\infty$, and $e^{-t}t^x=e^{-x}e^{-xu}x^x(1+u)^x$, which is the first form. The second form follows from Lemma C1.1.2.11.3.11, which gives $e^{-xu}(1+u)^x\,du=e^{-xv}(1+1/u)\,dv$. $\square$

To use Watson's lemma, $1+1/u$ must be expanded in powers of $\sqrt v$.

**Lemma C1.1.2.11.3.13 (the series for $1 + 1/u$, TAOCP eq. 1.2.11.3(12)).** Let $w = \sqrt{2v}$ with $v = u - \ln(1+u)$. For small $w > 0$ there is a unique $u > 0$. It has the first series below, and $1 + 1/u$ has the second series, with $w = \sqrt{2v}$.

$$u = w + \tfrac13 w^2 + \tfrac1{36} w^3 - \tfrac1{270} w^4 + \tfrac1{4320} w^5 + O(w^6).$$

$$1 + \frac1u = \frac{1}{\sqrt2}\, v^{-1/2} + \frac23 + \frac{\sqrt2}{12}\, v^{1/2} - \frac{4}{135}\, v + \frac{\sqrt2}{432}\, v^{3/2} + O(v^2).$$

Node: TAG5N33C8A · Lean: not yet stated

Powers of $v^{1/2}$ appear because $v\approx u^2/2$ near $0$, so $u$ is a series in $w=\sqrt{2v}$, and the second display is the series that Theorem C1.1.2.11.3.17 integrates term by term. A numerical test with $v=0.01$ shows how good five terms are. The exact root is $u=0.14816512$, and the five-term series for $u$ gives the same digits. The second display gives $1+1/u=7.7492266$ against the exact $7.7492267$, a difference of $1.3\cdot10^{-7}$, and the first omitted term $\frac4{2835}v^2$ is $1.4\cdot10^{-7}$, so the error is the size of the next term, as it should be.

*Proof.* The idea is to invert a power series. The expansion $\ln(1+u)=u-u^2/2+u^3/3-\cdots$ gives $w^2=2v=u^2-\frac23u^3+\frac12u^4-\frac25u^5+\cdots$. So $w=u\,h(u)$ with $h(u)=\sqrt{1-\frac23u+\frac12u^2-\cdots}$, which is analytic near $0$ with $h(0)=1$. Its first terms are

$$w = u - \tfrac13 u^2 + \tfrac7{36} u^3 - \tfrac{73}{540} u^4 + \tfrac{1331}{12960} u^5 - \cdots.$$

Since $dw/du=1$ at $u=0$, the inverse function is analytic near $0$, and $u=\sum_{k\ge1}c_kw^k$. Put this series in the display above and compare the coefficients of $w^k$. For $k=1$ this gives $c_1=1$. For $k=2$ it gives $c_2-\frac13=0$, so $c_2=\frac13$. For $k=3$ it gives $c_3-\frac23c_2+\frac7{36}=0$, so $c_3=\frac29-\frac7{36}=\frac1{36}$. For $k=4$ it gives $c_4-\frac13(2c_3+c_2^2)+\frac7{12}c_2-\frac{73}{540}=0$, so $c_4=\frac1{18}-\frac7{36}+\frac{73}{540}=-\frac1{270}$. The same step for $k=5$ gives $c_5=\frac1{4320}$. The root $u$ is unique because $v$ is strictly increasing (Lemma C1.1.2.11.3.11).

For the second display write $u=w\bigl(1+\frac13w+\frac1{36}w^2-\frac1{270}w^3+\frac1{4320}w^4+\cdots\bigr)$. The reciprocal of the bracket is $1-\frac13w+\frac1{12}w^2-\frac2{135}w^3+\frac1{864}w^4+O(w^5)$, so $\frac1u=\frac1w-\frac13+\frac1{12}w-\frac2{135}w^2+\frac1{864}w^3+O(w^4)$. Add $1$ and put $w=\sqrt{2v}$. The powers are $w^{-1}=v^{-1/2}/\sqrt2$, $w=\sqrt2\,v^{1/2}$, $w^2=2v$ and $w^3=2\sqrt2\,v^{3/2}$, so the coefficients become $\frac{\sqrt2}{12}$, $-\frac2{135}\cdot2=-\frac4{135}$ and $\frac{2\sqrt2}{864}=\frac{\sqrt2}{432}$. The constant is $1-\frac13=\frac23$. $\square$

The series is valid only for small $v$, so the part of the integral at large $v$ must be shown to be negligible.

**Theorem C1.1.2.11.3.14 (the far part of the tail integral, TAOCP eq. 1.2.11.3(13)).** Let $u$ be the function of $v$ that Lemma C1.1.2.11.3.11 defines, and let $r > 0$ be fixed. Then the integral below is $O(e^{-rx})$ as $x \to \infty$. More precisely, for every $x > 0$,

$$0 < \int_r^\infty x\, e^{-xv}\Bigl(1 + \frac1u\Bigr) dv \le \Bigl(1 + \frac{1}{u(r)}\Bigr) e^{-rx}.$$

Node: TAVKJ30ZB5 · Lean: not yet stated

The integral of Theorem C1.1.2.11.3.12 can therefore be cut at a small $r$, where the series of Lemma C1.1.2.11.3.13 holds. The piece beyond $r$ falls faster than every power $x^{-k}$, so any error term of the form $O(x^{-k})$ absorbs it. With $r=\frac12$ and $x=10$ the root of $u-\ln(1+u)=\frac12$ is $u(\frac12)=1.357677$, so the constant is $1+1/u(\frac12)=1.736552$. The integral is $0.0112019$ and the bound is $1.736552\,e^{-5}=0.0117008$, which is close, since the weight $e^{-xv}$ is largest at the lower limit.

*Proof.* Because $v(u)$ is strictly increasing, its inverse $u(v)$ is increasing too. For $v\ge r$ this gives $u(v)\ge u(r)>0$ and $0<1+1/u(v)\le1+1/u(r)$. Hence the integral is positive and at most $\bigl(1+1/u(r)\bigr)\int_r^\infty x\,e^{-xv}\,dv=\bigl(1+1/u(r)\bigr)e^{-rx}$. $\square$

What remains is a single Laplace integral, that of a power of $v$.

**Theorem C1.1.2.11.3.15 (a Laplace integral of a power, TAOCP eq. 1.2.11.3(14)).** For $\alpha > -1$ and $x > 0$,

$$\int_0^\infty x\, e^{-xv}\, v^\alpha\, dv = \frac{\Gamma(\alpha+1)}{x^\alpha}.$$

Node: TAJ7BS8GDF · Lean: not yet stated

This is the only integral that the method needs: it turns the power $v^\alpha$ into the power $x^{-\alpha}$ and a gamma value. For $\alpha=\frac12$ and $x=4$ the integral $\int_0^\infty4e^{-4v}\sqrt v\,dv$ is $0.443113$, and the right side is $\Gamma(\frac32)/\sqrt4=0.886227/2=0.443113$.

*Proof.* Put $s=xv$. Then $x\,dv=ds$ and $v^\alpha=s^\alpha x^{-\alpha}$, so the integral is $x^{-\alpha}\int_0^\infty e^{-s}s^\alpha\,ds=x^{-\alpha}\Gamma(\alpha+1)$, which converges since $\alpha+1>0$. $\square$

The next lemma says that a function whose expansion at $0$ is known may be integrated against $e^{-sv}$ term by term.

**Lemma C1.1.2.11.3.16 (Watson's lemma, TAOCP Section 1.2.11.3, exercises 19 and 20).** Let $g$ be a function on $(0, \infty)$ with $\int_0^\infty e^{-s_0 v} |g(v)|\, dv < \infty$ for some $s_0 > 0$. Let $\alpha > -1$, $r > 0$ and $m \ge 1$. First claim: if $g(v) = O(v^\alpha)$ for $0 < v \le r$, then $\int_0^\infty e^{-sv}\, g(v)\, dv = O(s^{-1-\alpha})$ as $s \to \infty$. Second claim: if $g$ is bounded on $[r, \infty)$ and $g(v) = \sum_{j=0}^{m-1} a_j\, v^{(j-1)/2} + O(v^{(m-1)/2})$ for $0 < v \le r$, then as $s \to \infty$

$$\int_0^\infty s\, e^{-sv}\, g(v)\, dv = \sum_{j=0}^{m-1} a_j\, \Gamma\bigl(\tfrac{j+1}{2}\bigr)\, s^{-(j-1)/2} + O\bigl(s^{-(m-1)/2}\bigr).$$

Node: none

The weight $e^{-sv}$ kills everything except the values of $g$ near $v=0$, so only the expansion of $g$ there matters, and the second claim says that it can be integrated term by term. This is the tool for Theorem C1.1.2.11.3.17. The hypothesis on $s_0$ only makes the integral exist, and it holds for every $g$ of at most power growth. As a test take $g(v)=\sqrt v\,e^{-v}$, for which $\int_0^\infty e^{-sv}g(v)\,dv=\Gamma(\frac32)(s+1)^{-3/2}$. At $s=50$ this is $0.0024333$, and $s^{3/2}$ times it is $0.8603$; the product stays bounded, as the first claim with $\alpha=\frac12$ says, and tends to $\Gamma(\frac32)=0.8862$.

*Proof.* Both claims split the integral at $r$ and show that the far part is exponentially small. For the first claim let $|g(v)|\le Kv^\alpha$ on $(0,r]$. Then $\int_0^re^{-sv}|g|\,dv\le K\int_0^\infty e^{-sv}v^\alpha\,dv=K\,\Gamma(\alpha+1)\,s^{-1-\alpha}$. On $[r,\infty)$ and for $s\ge s_0$ the bound $e^{-sv}\le e^{-(s-s_0)r}e^{-s_0v}$ holds, so $\int_r^\infty e^{-sv}|g|\,dv\le e^{-(s-s_0)r}\int_0^\infty e^{-s_0v}|g|\,dv=O(e^{-sr})$. This is $O(s^{-1-\alpha})$, since an exponential beats every power.

For the second claim let $h(v)=g(v)-\sum_{j<m}a_jv^{(j-1)/2}$. On $(0,r]$ the bound is $h=O(v^{(m-1)/2})$, with $\alpha=(m-1)/2>-1$. On $[r,\infty)$ the function $h$ grows at most like a power of $v$, so $e^{-v}h$ is integrable and the first claim applies. It gives $\int e^{-sv}h\,dv=O(s^{-1-(m-1)/2})$, and the factor $s$ gives $O(s^{-(m-1)/2})$. The remaining terms are exact by Theorem C1.1.2.11.3.15 with $\alpha=(j-1)/2$, which exceeds $-1$ for $j\ge0$. $\square$

Now the tail integral can be evaluated.

**Theorem C1.1.2.11.3.17 (the size of the tail integral, TAOCP eq. 1.2.11.3(15)).** As $x \to \infty$,

$$I_1 = e^{-x} x^x \Bigl(\sqrt{\frac{\pi x}{2}} + \frac23 + \frac{\sqrt{2\pi}}{24}\, x^{-1/2} - \frac{4}{135}\, x^{-1} + \frac{\sqrt{2\pi}}{576}\, x^{-3/2} + O(x^{-2})\Bigr).$$

Node: TA7TJQDG3J · Lean: not yet stated

The leading term $\sqrt{\pi x/2}$ is half of $\Gamma(x+1)/(e^{-x}x^x)\approx\sqrt{2\pi x}$, so the tail beyond the peak carries about half of the whole integral, as the symmetry of a peak suggests; the constant $\frac23$ is the first correction to this symmetry. For $x=10$ the five terms are $3.963327$, $0.666667$, $0.033028$, $-0.002963$ and $0.000138$, with sum $4.660196$ against the exact $4.660216$. The difference is $2\cdot10^{-5}$, or $0.002\,x^{-2}$, small against the size $x^{-2}$ that the error term allows.

*Proof.* The idea is to feed the series of Lemma C1.1.2.11.3.13 to Watson's lemma. Apply Lemma C1.1.2.11.3.16 to the second form of Theorem C1.1.2.11.3.12 with $s=x$ and $g(v)=1+1/u(v)$. By Lemma C1.1.2.11.3.13, $g$ has the expansion with $m=5$ and error $O(v^2)$ on a short interval $(0,r]$. On $[r,\infty)$ the proof of Theorem C1.1.2.11.3.14 gives $0<g\le1+1/u(r)$, so $g$ is bounded there, and the part of the integral beyond $r$ is $O(e^{-rx})$ by that theorem. The coefficients $a_0,\ldots,a_4$ are $\frac1{\sqrt2}$, $\frac23$, $\frac{\sqrt2}{12}$, $-\frac4{135}$ and $\frac{\sqrt2}{432}$, and the gamma values are $\Gamma(\frac12)=\sqrt\pi$, $\Gamma(1)=1$, $\Gamma(\frac32)=\frac{\sqrt\pi}2$, $\Gamma(2)=1$ and $\Gamma(\frac52)=\frac{3\sqrt\pi}4$. The products are $\frac{\sqrt\pi}{\sqrt2}x^{1/2}=\sqrt{\pi x/2}$, then $\frac23$, then $\frac{\sqrt2}{12}\cdot\frac{\sqrt\pi}2=\frac{\sqrt{2\pi}}{24}$, then $-\frac4{135}$ and $\frac{\sqrt2}{432}\cdot\frac{3\sqrt\pi}4=\frac{\sqrt{2\pi}}{576}$. The error is $O(x^{-2})$. $\square$

The middle piece of Theorem C1.1.2.11.3.10 still has to be sized, and a shift of variable puts its peak at $0$.

**Lemma C1.1.2.11.3.18 (the middle integral after the shift, TAOCP eq. 1.2.11.3(16)).** For $x > 0$ and real $y$ with $x + y > 0$, let $I_2 = \int_x^{x+y} e^{-t}\, t^x\, dt$. Then

$$I_2 = e^{-x} x^x \int_0^y e^{-u}\Bigl(1 + \frac ux\Bigr)^x du.$$

Node: TA3GKQW5EX · Lean: not yet stated

After the shift $t=x+u$ the factor $e^{-u}(1+u/x)^x$ equals $1$ at $u=0$ and falls slowly for large $x$; for $y<0$ the integral runs from $0$ down to $y$ and is negative. For $x=10$ the ratio $I_2/(e^{-x}x^x)$ is $0.984342$ at $y=1$ and $-0.982723$ at $y=-1$, so the two signs give nearly equal and opposite values, with the asymmetry that Theorem C1.1.2.11.3.19 explains.

*Proof.* Put $t=x+u$. Then $dt=du$ and $e^{-t}t^x=e^{-x}e^{-u}x^x(1+u/x)^x$, and the limits $t=x$ and $t=x+y$ become $u=0$ and $u=y$. $\square$

**Theorem C1.1.2.11.3.19 (the size of the middle integral, TAOCP eq. 1.2.11.3(17)).** For fixed real $y$, as $x \to \infty$,

$$I_2 = e^{-x} x^x \Bigl(y - \frac{y^3}{6}\, x^{-1} + \Bigl(\frac{y^4}{12} + \frac{y^5}{40}\Bigr) x^{-2} + O(x^{-3})\Bigr).$$

Node: TA2HMW6KBH · Lean: not yet stated

The first term is the length $y$ of the interval, and the correction of order $1/x$ has the sign of $-y^3$, and both signs of $y$ are allowed. For $x=10$ and $y=1$ the bracket is $1-0.016667+0.001083=0.984417$ against the exact $0.984342$, and for $y=-1$ it is $-1+0.016667+0.000583=-0.982750$ against $-0.982723$. The differences have the size of $x^{-3}$ times a constant.

*Proof.* The idea is to expand the exponent in powers of $1/x$, which is legitimate because $u$ stays in a bounded interval. For $|u|\le|y|$ the series of the logarithm gives $x\ln(1+u/x)=u-\frac{u^2}{2x}+\frac{u^3}{3x^2}-\cdots$, so

$$e^{-u}\Bigl(1+\frac ux\Bigr)^x=\exp\Bigl(-\frac{u^2}{2x}+\frac{u^3}{3x^2}+O(x^{-3})\Bigr),$$

and the $O$ is uniform for $|u|\le|y|$. Expand the exponential, $\exp(\epsilon)=1+\epsilon+\epsilon^2/2+O(\epsilon^3)$ with $\epsilon=O(1/x)$, to get $1-\frac{u^2}{2x}+\frac{u^3}{3x^2}+\frac{u^4}{8x^2}+O(x^{-3})$. Integrate from $0$ to $y$: the terms give $y$, $-\frac{y^3}{6x}$, $\frac{y^4}{12x^2}$ and $\frac{y^5}{40x^2}$, and the integral of an $O(x^{-3})$ function over an interval of fixed length is $O(x^{-3})$. Lemma C1.1.2.11.3.18 supplies the factor $e^{-x}x^x$. $\square$

The two pieces are measured against $e^{-x}x^x$, while the ratio in Theorem A is measured against $\Gamma(x+1)$, so the link between the two scales is needed.

**Theorem C1.1.2.11.3.20 (the scale factor, TAOCP eq. 1.2.11.3(18)).** As $x \to \infty$,

$$\frac{e^{-x} x^x}{\Gamma(x+1)} = \frac{1}{\sqrt{2\pi}}\Bigl(x^{-1/2} - \frac{1}{12}\, x^{-3/2} + \frac{1}{288}\, x^{-5/2} + O(x^{-7/2})\Bigr).$$

Node: TAW2XR1EWM · Lean: not yet stated

This is the reciprocal of Stirling's series for the real argument $x$. For $x=10$ the exact value is $0.12511004$ and the three terms give $0.12510970$. The difference $3.4\cdot10^{-7}$ is the size of the next term, which is $x^{-7/2}/\sqrt{2\pi}$ times $\frac1{360}-\frac1{10368}=0.00268$.

*Proof.* The idea is to take logarithms, where Stirling's series is additive. Theorem C1.1.2.11.2.21 gives $\ln\Gamma(x)=(x-\frac12)\ln x-x+\frac12\ln2\pi+\frac{B_2}{2x}+\frac{B_4}{12x^3}+O(x^{-5})$ with $B_2=\frac16$, $B_3=0$ and $B_4=-\frac1{30}$. Since $\Gamma(x+1)=x\,\Gamma(x)$, $\ln\Gamma(x+1)=(x+\frac12)\ln x-x+\frac12\ln2\pi+\frac1{12x}+O(x^{-3})$, so $\Gamma(x+1)=\sqrt{2\pi x}\,x^xe^{-x}\,e^{1/(12x)+O(x^{-3})}$. Take the reciprocal: $\frac{e^{-x}x^x}{\Gamma(x+1)}=\frac1{\sqrt{2\pi x}}\,e^{-1/(12x)+O(x^{-3})}$. Let $\tau=1/(12x)$. Then $e^{-\tau}=1-\tau+\frac{\tau^2}2+O(\tau^3)$ and $\tau^2/2=\frac1{288x^2}$. $\square$

Everything is now in place for the theorem on which the section turns.

**Theorem C1.1.2.11.3.21 (Theorem A, TAOCP Theorem 1.2.11.3A).** For fixed $y$ and large $x$,

$$\frac{\gamma(x+1, x+y)}{\Gamma(x+1)} = \frac12 + \frac{y - \frac23}{\sqrt{2\pi}}\, x^{-1/2} + \frac{1}{\sqrt{2\pi}}\Bigl(\frac{23}{270} - \frac{y}{12} - \frac{y^3}{6}\Bigr) x^{-3/2} + O(x^{-5/2}).$$

Node: TAADTS71HC · Lean: not yet stated

At the peak the ratio is $\frac12$, as symmetry demands. A shift $y>0$ moves the cut to the right of the peak and raises the ratio by about $y/\sqrt{2\pi x}$, and the terms of order $x^{-1}$ and $x^{-2}$ vanish. Take $y=1$. At $x=100$ the exact ratio is $0.5132328$ and the three terms give $0.5132323$; at $x=1000$ the values are $0.50420314$ and $0.50420314$. The difference of exact and formula, multiplied by $x^{5/2}$, is $0.0468$ at $x=100$ and $0.0471$ at $x=1000$. That product is nearly constant, which shows that the error is of order $x^{-5/2}$ and no smaller. For $y=0$ and $x=100$ both the exact ratio and the formula give $0.4734378$.

*Proof.* The proof combines the three estimates by multiplying series, and the cancellations are the point. Write $c=1/\sqrt{2\pi}$ and $C=c\,(x^{-1/2}-\frac1{12}x^{-3/2}+\frac1{288}x^{-5/2})$, the scale factor of Theorem C1.1.2.11.3.20. By Theorem C1.1.2.11.3.10 the ratio is $1-CJ_1+CJ_2$, where $J_1=I_1/(e^{-x}x^x)$ and $J_2=I_2/(e^{-x}x^x)$ are the brackets of Theorems C1.1.2.11.3.17 and C1.1.2.11.3.19. Collect the powers of $x$ in $CJ_1$:

- $x^0$: $c\sqrt{\pi/2}=\frac12$.
- $x^{-1/2}$: $\frac23c$.
- $x^{-1}$: $c\cdot\frac{\sqrt{2\pi}}{24}-\frac c{12}\sqrt{\frac\pi2}=\frac1{24}-\frac1{24}=0$.
- $x^{-3/2}$: $c\bigl(-\frac4{135}-\frac1{12}\cdot\frac23\bigr)=-\frac{23}{270}\,c$.
- $x^{-2}$: $\frac1{576}-\frac1{288}+\frac1{576}=0$.

In $CJ_2$ the powers $x^{-1/2}$ and $x^{-3/2}$ have the coefficients $c\,y$ and $-c\bigl(\frac{y^3}6+\frac y{12}\bigr)$. The error of $J_1$ is $O(x^{-2})$ and the factor $C=O(x^{-1/2})$ turns it into $O(x^{-5/2})$. The error of $J_2$ is $O(x^{-3})$, and the error of $C$ is $O(x^{-7/2})$ times a bracket of size $O(\sqrt x)$, so the product is $O(x^{-3})$. Hence $1-CJ_1+CJ_2$ has the constant $1-\frac12=\frac12$, the term $c\,(y-\frac23)x^{-1/2}$ and the term $c\bigl(\frac{23}{270}-\frac y{12}-\frac{y^3}6\bigr)x^{-3/2}$. $\square$

The same expansion has a probabilistic reading that answers an old question about where the Gamma density divides its mass equally.

**Theorem C1.1.2.11.3.22 (the expansion of the ratio, TAOCP eq. 1.2.11.3(19)).** For fixed real $y$, as $x \to \infty$,

$$\frac{\gamma(x+1, x+y)}{\Gamma(x+1)} = \frac12 + \frac{y - \frac23}{\sqrt{2\pi}}\, x^{-1/2} + \frac{1}{\sqrt{2\pi}}\Bigl(\frac{23}{270} - \frac{y}{12} - \frac{y^3}{6}\Bigr) x^{-3/2} + O(x^{-5/2}).$$

Node: TAYSC8E1TP · Lean: not yet stated

The ratio is the probability that a gamma random variable with shape $x+1$ is at most $x+y$. The term of order $x^{-1/2}$ vanishes at $y=\frac23$, so the median, where the ratio is $\frac12$, lies at $x+\frac23+o(1)$ and not at the peak $x$ of the density. At $y=\frac23$ the coefficient of $x^{-3/2}$ is $\frac{23}{270}-\frac1{18}-\frac4{81}=-\frac8{405}$, and since the derivative of the right side in $y$ is about $x^{-1/2}/\sqrt{2\pi}$, the median is close to $x+\frac23+\frac8{405x}$. For $x=100$ and $y=\frac23$ the exact ratio is $0.49999219$ and the formula gives $0.49999212$; the exact median is $100.666863$ and $100+\frac23+\frac8{40500}=100.666864$.

*Proof.* The statement is that of Theorem C1.1.2.11.3.21, which is the whole proof; only the value at $y=\frac23$ needs a computation: $\frac{23}{270}-\frac1{18}-\frac4{81}=\frac{69-45-40}{810}=-\frac8{405}$. $\square$

The theory of $\gamma$ is now complete, and what remains is to apply it, first to $P(n)$, which has to be brought into the form $\sum j^{n+1/2}e^{-j}$.

**Theorem C1.1.2.11.3.23 (the terms of $P(n)$ after Stirling's formula, TAOCP eq. 1.2.11.3(20)).** For $n \ge 1$,

$$P(n) = \frac{1}{n!} \sum_{j=1}^{n} j^{\,n-j}\, j! = \frac{\sqrt{2\pi}}{n!} \sum_{j=1}^{n} j^{\,n+1/2}\, e^{-j}\Bigl(1 + \frac{1}{12j} + O(j^{-2})\Bigr).$$

Node: TAEEFV9391 · Lean: not yet stated

The first form uses the index $j=n-k$ of Definition C1.1.2.11.3.1. The second replaces $j!\,j^{-j}$ by its Stirling series, so that $P(n)$ becomes a sum of the type $\sum j^{n+1/2}e^{-j}$, and the $O$-term holds uniformly for $j\ge1$. For $n=5$ the terms $j^{n-j}j!/n!$ for $j=1,\ldots,5$ are $\frac1{120}$, $\frac{16}{120}$, $\frac{54}{120}$, $\frac{96}{120}$ and $\frac{120}{120}$, with sum $\frac{287}{120}$. With the factor $1+\frac1{12j}+\frac1{288j^2}$ the second form gives $2.391824$, and without the correction, with the factor $1$, it gives $2.340366$, so even at $n=5$ the correction accounts for most of the error of the crude form.

*Proof.* In Definition C1.1.2.11.3.1 put $j=n-k$. The term for $k$ becomes $j^{n-j}j!/n!$, and $k=n$ (that is, $j=0$) gives $0$ for $n\ge1$; this is the first form. Next, $j^{n-j}j!=j^n\cdot j!\,j^{-j}$, and by Theorem C1.1.2.11.2.19, $j!\,j^{-j}=\sqrt{2\pi j}\,e^{-j}\bigl(1+\frac1{12j}+O(j^{-2})\bigr)$. So $j^{n-j}j!=\sqrt{2\pi}\,j^{n+1/2}e^{-j}\bigl(1+\frac1{12j}+O(j^{-2})\bigr)$. The $O$ is uniform for $j\ge1$, since $j!\,j^{-j}e^j/\sqrt{2\pi j}$ is a bounded function of $j$ that tends to $1$. $\square$

To compare this sum with an integral, Euler's summation formula is used, with the Bernoulli polynomial $B_2$.

**Theorem C1.1.2.11.3.24 (the sum of $k^{n+1/2} e^{-k}$ by Euler's formula, TAOCP eq. 1.2.11.3(21)).** Let $n \ge 1$ be an integer, let $f(t) = t^{n+1/2} e^{-t}$ and let $B_2(t) = t^2 - t + \frac16$. Then

$$\sum_{k=0}^{n} k^{n+1/2} e^{-k} = \int_0^n t^{n+1/2} e^{-t}\, dt + \frac12\, n^{n+1/2} e^{-n} + \frac1{24}\, n^{n-1/2} e^{-n} - R, \qquad R = \int_0^n \tfrac12 B_2(\{t\})\, f''(t)\, dt.$$

Node: 1.2.11.3-(21) · Lean: not yet stated

This is Euler's summation formula of Section 1.2.11.2 with $m=2$, applied to $f$ on $[0,n]$. The term $\frac12f(n)$ is half of the last term, and $\frac1{24}n^{n-1/2}e^{-n}$ is $\frac1{12}f'(n)$. The formula is useful because the integral is a value of the incomplete gamma function and $R$ is small. The case $n=10$ checks every piece: the sum is $4984849.6397$, the integral is $4261043.0906$, the half term is $717835.9183$, the term with $\frac1{24}$ is $5981.9660$ and $R=11.3352$, and indeed $4261043.0906+717835.9183+5981.9660-11.3352=4984849.6397$. A direct quadrature of the integral that defines $R$ gives the same $11.3352$, so $R$ is about $2\cdot10^{-6}$ of the sum.

*Proof.* The proof applies the first-order Euler formula and integrates by parts once. Write $N=n+\frac12$. Lemma C1.1.2.11.2.2, applied on each interval $[j,j+1]$ and summed over $0\le j<n$, gives

$$\sum_{k=0}^{n}f(k)=\int_0^nf\,dt+\tfrac12\bigl(f(0)+f(n)\bigr)+\int_0^n\bigl(\{t\}-\tfrac12\bigr)f'(t)\,dt.$$

The function $\frac12B_2(\{t\})$ is continuous, has period $1$, equals $\frac1{12}$ at the integers and has the derivative $\{t\}-\frac12$ between them. Integration by parts gives $\int_0^n(\{t\}-\frac12)f'\,dt=\frac1{12}\bigl(f'(n)-f'(0)\bigr)-R$. Here $f(0)=f'(0)=0$ since $N>1$. Finally $f'(t)=f(t)(N/t-1)$, so $f'(n)=f(n)/(2n)=\frac12n^{n-1/2}e^{-n}$ and $\frac1{12}f'(n)=\frac1{24}n^{n-1/2}e^{-n}$. $\square$

Only the integral matters at the first order, and it is exactly the function $\gamma$ of Definition C1.1.2.11.3.6.

**Theorem C1.1.2.11.3.25 (the sum as an incomplete gamma value, TAOCP eq. 1.2.11.3(22)).** As $n \to \infty$,

$$\sum_{k=0}^{n} k^{n+1/2} e^{-k} = \gamma\bigl(n + \tfrac32, n\bigr) + \frac12\, n^{n+1/2} e^{-n} + O(n^n e^{-n}).$$

Node: 1.2.11.3-(22) · Lean: not yet stated

The integral of Theorem C1.1.2.11.3.24 is $\gamma(n+\frac32,n)$, and the term with $\frac1{24}$ and the remainder $R$ are both smaller than the half term by a factor of order $n^{-1/2}$, so they go into the $O$. The value $\gamma(n+\frac32,n)$ is the case $x=n+\frac12$, $y=-\frac12$ of Theorem A. The size of what the $O$ hides can be seen directly: the difference of the two sides without the $O$ term, divided by $n^ne^{-n}$, is $0.013151$ for $n=10$ and $0.0041660$ for $n=100$. These are close to $\frac1{24\sqrt n}$, which is $0.013176$ and $0.0041667$, so the term with $\frac1{24}$ is most of the difference and $R$ is much smaller.

*Proof.* Let $N=n+\frac12$ and $f(t)=t^Ne^{-t}$. The term $\frac1{24}n^{n-1/2}e^{-n}$ is at most $n^ne^{-n}$, so it remains to show that $R=O(n^ne^{-n})$. The idea is to bound $\int|f''|$ by following the sign changes of $f''$. Since $|B_2(\{t\})|\le\frac16$, $|R|\le\frac1{12}\int_0^n|f''|\,dt$. The second derivative is $f''(t)=f(t)\bigl((N-t)^2-N\bigr)/t^2$. Let $t_1=N-\sqrt N$. Then $f''\ge0$ on $(0,t_1]$ and $f''\le0$ on $[t_1,n]$, since $n<N+\sqrt N$. So $f'$ rises from $0$ to $f'(t_1)$ and then falls to $f'(n)>0$, and $\int_0^n|f''|\,dt=2f'(t_1)-f'(n)\le2f'(t_1)$. Next $f'(t_1)=f(t_1)(N/t_1-1)=f(t_1)\sqrt N/(N-\sqrt N)$, and $f(t_1)\le f(N)=N^Ne^{-N}$, since $f$ has its maximum at $t=N$. Also $N^Ne^{-N}=n^Ne^{-n}(1+\frac1{2n})^Ne^{-1/2}\le n^Ne^{-n}e^{1/(4n)}$, since $\ln(1+z)\le z$. Hence $\int_0^n|f''|\,dt=O(n^Ne^{-n}n^{-1/2})=O(n^ne^{-n})$. $\square$

The proofs below pass between the scales $N^Ne^{-N}$ and $n^Ne^{-n}$ with $N=n+\frac12$, and one small lemma does it.

**Lemma C1.1.2.11.3.26 (a power with a shifted base, TAOCP eq. 1.2.11.3(23)).** For fixed real $\alpha$ and $\beta$, as $n \to \infty$,

$$(n + \alpha)^{n+\beta} = n^{n+\beta}\, e^{\alpha} \Bigl(1 + \frac{\alpha(\beta - \alpha/2)}{n} + O(n^{-2})\Bigr).$$

Node: 1.2.11.3-(23) · Lean: not yet stated

The factor $(1+\alpha/n)^n$ tends to $e^\alpha$, and the lemma gives the first correction. With $\alpha=\beta=\frac12$ it says $N^Ne^{-N}=n^Ne^{-n}\bigl(1+\frac1{8n}+O(n^{-2})\bigr)$. For $n=100$, $\alpha=\frac12$ and $\beta=1$ the exact ratio $(n+\alpha)^{n+\beta}/(n^{n+\beta}e^\alpha)$ is $1.0037487$, against $1+\frac{0.5\cdot0.75}{100}=1.00375$. For $\alpha=-1$ and $\beta=0$ the ratio is $0.9949791$ against $1+\frac{(-1)(1/2)}{100}=0.995$, which shows that the formula holds for a negative shift as well.

*Proof.* For $n>2|\alpha|$ take logarithms. The series of the logarithm gives $(n+\beta)\ln(1+\alpha/n)=(n+\beta)\bigl(\frac\alpha n-\frac{\alpha^2}{2n^2}+O(n^{-3})\bigr)=\alpha+\frac{\alpha\beta-\alpha^2/2}n+O(n^{-2})$. So the logarithm of the ratio is $z=\alpha(\beta-\alpha/2)/n+O(n^{-2})$, and $e^z=1+z+O(z^2)$. $\square$

With these tools the three sums can be sized, starting with the hardest, $P(n)$.

**Theorem C1.1.2.11.3.27 (the size of $P(n)$, TAOCP eq. 1.2.11.3(24)).** As $n \to \infty$,

$$P(n) = \sqrt{\frac{\pi n}{2}} - \frac23 + \frac{11}{24}\sqrt{\frac{\pi}{2n}} + \frac{4}{135 n} - \frac{71}{1152}\sqrt{\frac{\pi}{2n^3}} + O(n^{-2}).$$

Node: 1.2.11.3-(24) · Lean: not yet stated

The leading term is the same as for $Q$ and $R$ below, and the constant is $-\frac23$. The proof below derives the first three terms. The last two need one more term in every expansion of the proof, and they follow from exercise 14, which treats sums of the form $\sum_kk^{n+\alpha}e^{-k}$ in general; here they are tested numerically. For $n=100$ the exact value is $P(100)=11.9241371$, and the five terms $12.5331414$, $-0.6666667$, $0.0574436$, $0.0002963$ and $-0.0000772$ sum to $11.9241373$. The difference, multiplied by $n^2$, is $-0.0003$, $-0.0019$ and $-0.0025$ for $n=10$, $100$ and $1000$, so it stays bounded as the claim requires. With the first four terms only, the difference times $n^{3/2}$ is $-0.07735$, $-0.07743$ and $-0.07732$, close to $-\frac{71}{1152}\sqrt{\pi/2}=-0.07724$, which tests the last term.

*Proof.* Let $N=n+\frac12$, $c=1/\sqrt{2\pi}$, $f(t)=t^Ne^{-t}$ and $A=\sum_{k=0}^nf(k)$. The idea is to write $P(n)$ as $\sqrt{2\pi}/n!$ times $A$ plus a small correction, then to find $A$ from Theorem A.

The first step controls the correction. Write $k!\,k^{-k}=\sqrt{2\pi k}\,e^{-k}(1+\epsilon_k)$. By Theorem C1.1.2.11.2.18 with $m=2$, $\ln(1+\epsilon_k)=\frac1{12k}-\frac\theta{360k^3}$ with $0\le\theta\le1$, so it lies between $0$ and $\frac1{12k}$, and $0\le\epsilon_k\le e^{1/(12k)}-1\le\frac1{10k}$. By Theorem C1.1.2.11.3.23, $P(n)=\frac{\sqrt{2\pi}}{n!}(A+E)$ with $0\le E\le\frac1{10}\sum_{k=1}^ng(k)$ and $g(t)=t^{n-1/2}e^{-t}$. The function $g$ rises and then falls. Each term below the peak is at most the integral of $g$ over the next unit interval, each term above the peak is at most the integral over the previous one, and at most two terms remain. So $\sum_{k=1}^ng(k)\le\Gamma(n+\frac12)+2g(n-\frac12)=O(n^ne^{-n})$, and $E=O(n^ne^{-n})$.

The second step sizes the main sum. By Theorem C1.1.2.11.3.25, $A=\gamma(N+1,n)+\frac12f(n)+O(n^ne^{-n})$. Theorem A with $x=N$ and $y=-\frac12$ gives $\gamma(N+1,n)=\Gamma(N+1)\bigl(\frac12-\frac76cN^{-1/2}+O(N^{-3/2})\bigr)$, and Theorem C1.1.2.11.3.20 gives $\Gamma(N+1)=c^{-1}N^{1/2}N^Ne^{-N}\bigl(1+O(1/N)\bigr)$. By Lemma C1.1.2.11.3.26, $N^Ne^{-N}=f(n)\bigl(1+O(1/n)\bigr)$, and $N^{1/2}=n^{1/2}\bigl(1+O(1/n)\bigr)$. So $\gamma(N+1,n)=f(n)\bigl(\sqrt{\pi n/2}-\frac76+O(n^{-1/2})\bigr)$ and $A=f(n)\bigl(\sqrt{\pi n/2}-\frac23+O(n^{-1/2})\bigr)$.

The third step gives the first two terms. By Theorem C1.1.2.11.2.19, $\sqrt{2\pi}\,f(n)/n!=\sqrt{2\pi n}\,n^ne^{-n}/n!=1+O(1/n)$. Since $n^ne^{-n}=f(n)n^{-1/2}$, the first two steps give $P(n)=\bigl(1+O(1/n)\bigr)\bigl(\sqrt{\pi n/2}-\frac23+O(n^{-1/2})\bigr)=\sqrt{\pi n/2}-\frac23+O(n^{-1/2})$.

The fourth step finds the term of order $n^{-1/2}$, which needs every error of that order in the third step to be known up to $O(n^{-1})$. Three facts serve. First, $E=\frac1{12}\sum_{k\le n}g(k)+O(n^{n-1/2}e^{-n})$ by Theorem C1.1.2.11.2.19, and the method of the first two steps with Theorem A at $x=n-\frac12$, $y=\frac12$ gives $\sum_{k\le n}g(k)=n^{n-1/2}e^{-n}\bigl(\sqrt{\pi n/2}+O(1)\bigr)$. Second, $\Gamma(N+1)/n!=n^{1/2}\bigl(1+\frac3{8n}+O(n^{-2})\bigr)$ by Theorems C1.1.2.11.3.20 and C1.1.2.11.2.19 and Lemma C1.1.2.11.3.26 with $\alpha=\frac12$ and $\beta=1$. Third, the remainder $R$ of Theorem C1.1.2.11.3.24 is $O(n^{n-1/2}e^{-n})$, smaller by a factor $\sqrt n$ than the bound in the proof of Theorem C1.1.2.11.3.25, and one more integration by parts proves it. Let $B_3(t)=t^3-\frac32t^2+\frac12t$. Then $B_3'=3B_2$, and $B_3(\{t\})$ is continuous because $B_3(0)=B_3(1)=0$, so $R=-\frac16\int_0^nB_3(\{t\})f'''(t)\,dt$; on $[0,1]$, $|B_3|$ is at most $\frac{\sqrt3}{36}$, its value at $t=\frac12-\frac{\sqrt3}6$. Now $f'''(t)=e^{-t}t^{N-3}q(t)$ with a cubic polynomial $q$, so $[0,n]$ splits into at most four intervals on each of which $f''$ is monotonic, and $\int_0^n|f'''|\,dt\le8\max_{0<t\le n}|f''(t)|$. To bound $f''(t)=e^{-t}t^{N-2}\bigl((N-t)^2-N\bigr)$, let $n\ge4$ and take two ranges. For $0<t<N/2$ the factor $t^{N-2}e^{-t}$ increases, since $N/2\le N-2$, and $|(N-t)^2-N|\le N^2$, so $|f''(t)|\le N^2(N/2)^{N-2}e^{-N/2}=4f(N)(\sqrt e/2)^N\le8f(N)/N$, because $N(\sqrt e/2)^N<2$ for every $N>0$. For $N/2\le t\le n$ the inequality $\ln s\le s-1-\frac12(1-s)^2$, valid for $0<s\le1$, with $s=t/N$ gives $f(t)\le f(N)\,e^{-(N-t)^2/(2N)}$; with $z=(N-t)^2/N$ and $t^2\ge N^2/4$ this yields $|f''(t)|\le\frac4Nf(N)\,|z-1|\,e^{-z/2}\le4f(N)/N$, since $|z-1|e^{-z/2}\le1$ for $z\ge0$. Hence $|R|\le\frac16\cdot\frac{\sqrt3}{36}\cdot64\,\frac{f(N)}N<0.52\,\frac{f(N)}N$, and $f(N)/N\le N^Ne^{-N}/n\le n^{n-1/2}e^{-n}e^{1/(4n)}$ by the bound on $N^Ne^{-N}$ in the proof of Theorem C1.1.2.11.3.25. The true remainder is far below this bound: $R/(n^{n-1/2}e^{-n})$ is $7.9\cdot10^{-5}$ at $n=10$ and $7.0\cdot10^{-6}$ at $n=100$. With these facts, the leading part $\frac12\Gamma(N+1)$ of $\gamma(N+1,n)$ contributes $\frac{\sqrt{2\pi}}{n!}\cdot\frac12\Gamma(N+1)=\sqrt{\pi n/2}+\frac38\sqrt{\pi/(2n)}+O(n^{-3/2})$, and $\frac{\sqrt{2\pi}}{n!}E$ contributes $\frac1{12}\sqrt{\pi/(2n)}$. The terms $-\frac76$ and $\frac12$ change only by $O(1/n)$. The coefficient of $\sqrt{\pi/(2n)}$ is therefore $\frac38+\frac1{12}=\frac{11}{24}$. $\square$

The sums $Q$ and $R$ are easier, because Theorem A applies to them directly through $\rho=\gamma(n,n)/(n-1)!$.

**Theorem C1.1.2.11.3.28 (the size of $Q(n)$, TAOCP eq. 1.2.11.3(25)).** As $n \to \infty$,

$$Q(n) = \sqrt{\frac{\pi n}{2}} - \frac13 + \frac1{12}\sqrt{\frac{\pi}{2n}} - \frac{4}{135 n} + \frac1{288}\sqrt{\frac{\pi}{2n^3}} + O(n^{-2}).$$

Node: 1.2.11.3-(25) · Lean: not yet stated

So $Q$ lies above $P$ by about $\frac13$ and below $R$ by about $\frac23$. The terms with half-integer powers of $n$ are the same for $Q$ and $R$, since they come from $\frac12\,n!\,e^n/n^n$, while the terms with integer powers have opposite signs. For $n=100$ the exact value is $Q(100)=12.2099606$ and the five terms give $12.2099604$; the difference multiplied by $n^2$ is $0.0019$, $0.0025$ and $0.0027$ for $n=10$, $100$ and $1000$, bounded as it should be.

*Proof.* The idea is that $Q$ and $R$ split the number $M=n!\,e^n/n^n$ in the proportions $1-\rho$ and $\rho$, and Theorem A gives $\rho$. Let $c=1/\sqrt{2\pi}$, $\rho=\gamma(n,n)/(n-1)!$ and $M=n!\,e^n/n^n$. By Theorems C1.1.2.11.3.4 and C1.1.2.11.3.9, $R(n)=M\rho$ and $Q(n)=M(1-\rho)$. Theorem A with $x=n-1$ and $y=1$ gives $\rho=\frac12+\frac c3(n-1)^{-1/2}-\frac{89}{540}c\,(n-1)^{-3/2}+O(n^{-5/2})$, since $\frac{23}{270}-\frac1{12}-\frac16=-\frac{89}{540}$. Now $(n-1)^{-1/2}=n^{-1/2}\bigl(1+\frac1{2n}+O(n^{-2})\bigr)$ and $(n-1)^{-3/2}=n^{-3/2}\bigl(1+O(1/n)\bigr)$. Since $\frac16-\frac{89}{540}=\frac1{540}$,

$$\rho=\frac12+\frac c3\,n^{-1/2}+\frac c{540}\,n^{-3/2}+O(n^{-5/2}).$$

By Theorem C1.1.2.11.2.19, $M=c^{-1}n^{1/2}\bigl(1+\frac1{12n}+\frac1{288n^2}+O(n^{-3})\bigr)$. Multiply term by term. The product $\frac12M$ is $\sqrt{\pi n/2}+\frac1{12}\sqrt{\pi/(2n)}+\frac1{288}\sqrt{\pi/(2n^3)}+O(n^{-5/2})$, since $\frac1{2c}=\sqrt{\pi/2}$. The product $M\cdot\frac c3n^{-1/2}$ is $\frac13+\frac1{36n}+O(n^{-2})$, the product $M\cdot\frac c{540}n^{-3/2}$ is $\frac1{540n}+O(n^{-2})$, and the product of $M$ and $O(n^{-5/2})$ is $O(n^{-2})$. Since $\frac1{36}+\frac1{540}=\frac4{135}$, the difference $M(1-\rho)=\frac12M-\bigl(M\rho-\frac12M\bigr)$ is the claim. $\square$

**Theorem C1.1.2.11.3.29 (the size of $R(n)$, TAOCP eq. 1.2.11.3(26)).** As $n \to \infty$,

$$R(n) = \sqrt{\frac{\pi n}{2}} + \frac13 + \frac1{12}\sqrt{\frac{\pi}{2n}} + \frac{4}{135 n} + \frac1{288}\sqrt{\frac{\pi}{2n^3}} + O(n^{-2}).$$

Node: 1.2.11.3-(26) · Lean: not yet stated

Together with Theorem C1.1.2.11.3.28 this gives $R(n)-Q(n)=\frac23+\frac8{135n}+O(n^{-2})$ and $R(n)+Q(n)=\sqrt{2\pi n}\,\bigl(1+\frac1{12n}+\frac1{288n^2}\bigr)+O(n^{-5/2})$, the second being Stirling's series for $n!\,e^n/n^n$, which is a consistency check on both. For $n=100$ the exact value is $R(100)=12.8772193$ and the five terms give $12.8772196$; the difference multiplied by $n^2$ is $-0.0041$, $-0.0032$ and $-0.0029$ for $n=10$, $100$ and $1000$. The quantity $n\bigl(R(n)-Q(n)-\frac23\bigr)$ is $0.05866$, $0.05920$ and $0.05925$, approaching $\frac8{135}=0.05926$.

*Proof.* In the proof of Theorem C1.1.2.11.3.28, $R(n)=M\rho=\frac12M+\bigl(M\rho-\frac12M\bigr)$. The four products found there give the claim, now with the plus sign on $\frac13+\frac4{135n}$. $\square$

### Algorithms and programs

Section 1.2.11.3 has no algorithm and no program, but each sum has a short exact procedure, and these produced the values quoted in this chapter. $P(n)$ and $Q(n)$ have finitely many rational terms, so exact arithmetic gives them. For $R(n)$ the terms satisfy $t_0=1$ and $t_k=t_{k-1}\,n/(n+k)$, and the ratio of two terms is below $\frac12$ once $k\ge n$, so a loop that stops when $t_k$ falls below the wanted error finds $R(n)$. The remaining values come from the identity of Theorem C1.1.2.11.3.4 and from numerical integration of the integrals $I_1$ and $I_2$.

### The exercises

Work through the twenty exercises of Section 1.2.11.3 in four groups. Exercises 1 to 6 and 19 ask for the lemmas that the section of the book leaves to the reader, and so they test the proofs above: Taylor's formula with remainder, the two series for $\gamma$, the bound on the far part of the tail integral, the remainder in the sum for $P(n)$ and the shift lemma. Exercise 4, with rating 10, is the easiest and the best start, since it shows in the smallest setting why the far part of a Laplace integral can be ignored. Exercises 7 to 10 extend Theorem A beyond a fixed shift $y$: they let the cut move away from the peak, by an amount that grows with $x$ or in proportion to $x$, and they show how the expansion changes when the integrand is no longer near its maximum. Exercises 11, 12, 15, 16, 17 and 18 apply the same methods to relatives of $P$, $Q$ and $R$; exercise 12 is a change of variable, exercises 15 and 16 give exact identities for $Q$ that need no asymptotics, and exercise 18 concerns two sums of binomial terms that can be expressed through $Q$. Exercises 13, 14 and 20 are the hardest and the most instructive: exercise 20 rederives the size of $Q$ with Watson's lemma, as a shorter route than the one in the text, exercise 14 treats the whole family of sums $\sum_kk^{n+\alpha}e^{-k}$ at once and supplies the two terms of Theorem C1.1.2.11.3.27 that the proof above does not reach, and exercise 13, with rating 42, asks for bounds on Ramanujan's $\theta(n)$, defined by $R(n)-Q(n)=\frac23+\frac8{135(n+\theta(n))}$, that hold for every $n\ge1$ and not only for large $n$. Theorems C1.1.2.11.3.28 and C1.1.2.11.3.29 show only that $\theta(n)$ stays bounded, and the interval $\frac2{21}\le\theta(n)\le\frac8{45}$ contains the values $0.148$, $0.127$, $0.109$, $0.1024$ and $0.0967$ for $n=1,2,5,10,50$. The solutions are in volume X1.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.11.3-1 | 20 | HM | K1 | not yet stated | X1, 1.2.11.3-1 |
| 1.2.11.3-2 | 20 | HM | K1 | not yet stated | X1, 1.2.11.3-2 |
| 1.2.11.3-3 | 20 | M | K1 | not yet stated | X1, 1.2.11.3-3 |
| 1.2.11.3-4 | 10 | ▶ HM | K1 | not yet stated | X1, 1.2.11.3-4 |
| 1.2.11.3-5 | 24 | HM | K1 | not yet stated | X1, 1.2.11.3-5 |
| 1.2.11.3-6 | 20 | ▶ HM | K1 | not yet stated | X1, 1.2.11.3-6 |
| 1.2.11.3-7 | 30 | ▶ HM | K3 | not yet stated | X1, 1.2.11.3-7 |
| 1.2.11.3-8 | 30 | HM | K1 | not yet stated | X1, 1.2.11.3-8 |
| 1.2.11.3-9 | 36 | ▶ HM | K3 | not yet stated | X1, 1.2.11.3-9 |
| 1.2.11.3-10 | 34 | HM | K3 | not yet stated | X1, 1.2.11.3-10 |
| 1.2.11.3-11 | 35 | ▶ HM | K3 | not yet stated | X1, 1.2.11.3-11 |
| 1.2.11.3-12 | 20 | HM | K3 | not yet stated | X1, 1.2.11.3-12 |
| 1.2.11.3-13 | 42 | HM | K1 | not yet stated | X1, 1.2.11.3-13 |
| 1.2.11.3-14 | 39 | ▶ HM | K1 | not yet stated | X1, 1.2.11.3-14 |
| 1.2.11.3-15 | 20 | HM | K1 | not yet stated | X1, 1.2.11.3-15 |
| 1.2.11.3-16 | 24 | M | K1 | not yet stated | X1, 1.2.11.3-16 |
| 1.2.11.3-17 | 29 | HM | K3 | not yet stated | X1, 1.2.11.3-17 |
| 1.2.11.3-18 | 25 | M | K3 | not yet stated | X1, 1.2.11.3-18 |
| 1.2.11.3-19 | 30 | HM | K1 | not yet stated | X1, 1.2.11.3-19 |
| 1.2.11.3-20 | 30 | ▶ HM | K1 | not yet stated | X1, 1.2.11.3-20 |

### Lean

The Lean file defines the three sums over the real numbers and proves one identity about them, eq. (4), $Q(n)+R(n)=n!\,e^n/n^n$ for $n\ge1$. $P$ and $Q$ are finite sums of rational terms, with the quotient $n!/(n-k)!$ taken as the exact natural number that counts descending products, and $R$ is an infinite sum of real terms. The file also checks the small value $P(2)=Q(2)=\frac32$ computed above.

Nothing else of the section is formalized. The incomplete gamma function, Theorem A, Watson's lemma and the asymptotic series for $P$, $Q$ and $R$ are not stated in Lean, so everything in this chapter that concerns the size of the sums rests on the proofs written here and on the numerical checks. This matters for the reader in one respect: eq. (4) is the only exact bridge between $Q$ and $R$, and it is the one result of the chapter that a machine has checked.

### Notes and history

Ramanujan stated results equivalent to Theorems C1.1.2.11.3.28 and C1.1.2.11.3.29 for $Q$ and $R$ in the Journal of the Indian Mathematical Society in 1911 and 1912. His series for $\frac12\,n!\,e^n/n^n-Q(n)$ is $\frac13+\frac4{135n}-\frac8{2835n^2}-\cdots$, which is the series for $\frac12(R-Q)$, because Theorem C1.1.2.11.3.4 gives $\frac12\,n!\,e^n/n^n-Q(n)=\frac12\bigl(R(n)-Q(n)\bigr)$. The first two terms agree with Theorems C1.1.2.11.3.28 and C1.1.2.11.3.29. The third term $-\frac8{2835n^2}$ is borne out by the exact values: $\bigl(\frac12\,n!\,e^n/n^n-Q(n)-\frac13-\frac4{135n}\bigr)n^2$ equals $-0.002841$ at $n=100$ and $-0.0028238$ at $n=1000$, against $-\frac8{2835}=-0.0028219$. Ramanujan treated $I_1$ with the substitution $t=x+u\sqrt{2x}$, which turns it directly into a sum of Gaussian moments. The method of this section, which splits the Gamma integral at its peak, is due to R. Furch, in the Zeitschrift für Physik in 1939. His question was the shift $y$ for which $\gamma(x+1,x+y)$ is half of $\Gamma(x+1)$, and Theorem C1.1.2.11.3.22 shows that this shift tends to $\frac23$. The asymptotic value of $P(n)$ was first found by H. B. Demuth in his Stanford thesis of 1956, by another method. Exercise 20 gives a shorter route for $Q$ through Watson's lemma.

The expansion of $\gamma(x+1,x+y)/\Gamma(x+1)$ was extended to complex arguments by Tricomi, in the Mathematische Zeitschrift in 1950. Exercise 8 gives his real result for the middle integral.

The section thus uses three methods: the incomplete gamma function for $R$ and $Q$, the series inversion of Lemma C1.1.2.11.3.13 with Watson's lemma for the tail, and Euler's formula for $P$. Exercise 14 gives a fourth method that treats all three sums in one scheme.
