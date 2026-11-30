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
reviewed_by: []
---
## Some asymptotic calculations

### Overview

Section 1.2.11.3 of TAOCP defines three sums. $P(n)$ and $Q(n)$ have $n+1$ and $n$ terms, and $R(n)$ has infinitely many terms. Each term is a product of fractions that are close to $1$ at first and then fall. The question is how large each sum is when $n$ is large. The answer is the same for the three sums to first order: each is close to $\sqrt{\pi n/2}$. The sums differ in the second term, which is $-\frac23$ for $P$, $-\frac13$ for $Q$ and $+\frac13$ for $R$.

The section proves the result for $Q$ and $R$ through the incomplete gamma function $\gamma(a, x)$. Eq. (4) says that $Q + R$ is $n!\, e^n/n^n$. Eq. (9) says that $R$ is $n!\, e^n/n^n$ times $\gamma(n, n)/(n-1)!$. Theorem A then gives the size of $\gamma(x+1, x+y)/\Gamma(x+1)$ for large $x$. The proof of Theorem A splits the integral at $t = x$, treats the upper tail by the substitution $v = u - \ln(1+u)$ and treats the short middle part by a Taylor expansion. The sum $P(n)$ needs another idea: it compares a sum with an integral by the trapezoid form of Euler's formula.

### The ideas

**$Q$ and $R$ are two halves of one exponential series.** The terms of $Q$ are the first $n$ terms of $e^n$, and the terms of $R$ are the rest, each scaled by $n!/n^n$. This gives eq. (4) at once. The size of $Q + R$ is $\sqrt{2\pi n}$ by Stirling's formula, so each of the two is about half of this.

**The incomplete gamma function measures the cut.** The partial sum of the series for $e^x$ equals $e^x$ times the fraction of $\Gamma(n)$ that the integral of $e^{-t} t^{n-1}$ misses beyond $x$. This is eq. (5) and eq. (9). With $x = n$ the cut is at the peak of the integrand, and the fraction is close to $\frac12$.

**Near its peak the integrand is a Gaussian.** The function $e^{-t} t^x$ has its peak at $t = x$. A change of variable that turns $t^x e^{-t}$ into $e^{-xv}$ moves the work to a power series in $\sqrt v$. Watson's lemma then turns each power into a gamma value.

**A short interval needs only a Taylor series.** The piece of the integral from $x$ to $x + y$ has a length that does not grow. There the exponent is $-u^2/(2x) + u^3/(3x^2) + \cdots$, and a few terms are enough.

**A sum can be turned into an integral.** The terms of $P(n)$ are close to $j^{n+1/2} e^{-j}$ after Stirling's formula. The sum of these is the integral plus the half of the last term plus a small remainder. The integral is again a value of $\gamma$.

C1 follows the order of the section. It adds Watson's lemma (Lemma C1.1.2.11.3.15), the asymptotic forms of $R$ and $Q$ with four terms (Theorem C1.1.2.11.3.22) and the asymptotic form of $P$ (Theorem C1.1.2.11.3.23). These three are in the section only as text or as exercises.

### Definitions, results and proofs

**Definition C1.1.2.11.3.1 (the sum $P(n)$, TAOCP eq. 1.2.11.3(1)).** For an integer $n \ge 1$ let

$$P(n) = \sum_{k=0}^{n} \frac{(n-k)^k\, (n-k)!}{n!} = 1 + \frac{n-1}{n} + \frac{(n-2)^2}{n(n-1)} + \cdots.$$

Node: TACDQGD0S2 · Lean: not yet stated

*Explanation.* The term $k = 0$ is $1$. The term $k = n$ is $0^n \cdot 0!/n! = 0$ for $n \ge 1$. The sum has $n$ nonzero terms. The terms are positive and they first fall slowly and then fast.

*Example.* For $n = 5$ the terms for $k = 0, \ldots, 5$ are $1$, $\frac45$, $\frac9{20}$, $\frac2{15}$, $\frac1{120}$ and $0$. The sum is $P(5) = \frac{287}{120} = 2.391667$. The exact values for small $n$ are $P(1) = 1$, $P(2) = \frac32$, $P(3) = \frac{11}6$ and $P(4) = \frac{17}8$.

*Proof.* The definition is a formula, and a formula has no proof. The check of the terms for $n = 5$ is a calculation: for $k = 2$ the term is $3^2 \cdot 3!/5! = 54/120 = \frac9{20}$, and for $k = 4$ the term is $1^4 \cdot 1!/5! = \frac1{120}$. $\square$

**Definition C1.1.2.11.3.2 (the sum $Q(n)$, TAOCP eq. 1.2.11.3(2)).** For an integer $n \ge 1$ let

$$Q(n) = \sum_{k=1}^{n} \frac{n!}{(n-k)!\, n^k} = 1 + \frac{n-1}{n} + \frac{n-2}{n}\cdot\frac{n-1}{n} + \cdots.$$

Node: TAWARCR6R7 · Lean: not yet stated

*Explanation.* The $k$-th term is $\frac nn \cdot \frac{n-1}{n} \cdots \frac{n-k+1}{n}$, a product of $k$ factors. The first factor is $1$. The last term has $k = n$ and equals $n!/n^n$.

*Example.* For $n = 5$ the terms are $1$, $\frac45$, $\frac{12}{25}$, $\frac{24}{125}$ and $\frac{24}{625}$. The sum is $Q(5) = \frac{1569}{625} = 2.5104$. Also $Q(1) = 1$, $Q(2) = \frac32$, $Q(3) = \frac{17}9$ and $Q(4) = \frac{71}{32}$.

*Proof.* The factor form follows from $n!/(n-k)! = n(n-1)\cdots(n-k+1)$. For $n = 5$ and $k = 3$ the product is $\frac55\cdot\frac45\cdot\frac35 = \frac{12}{25}$. $\square$

**Definition C1.1.2.11.3.3 (the sum $R(n)$, TAOCP eq. 1.2.11.3(3)).** For an integer $n \ge 1$ let

$$R(n) = \sum_{k \ge 0} \frac{n!\, n^k}{(n+k)!} = 1 + \frac{n}{n+1} + \frac{n}{n+1}\cdot\frac{n}{n+2} + \cdots.$$

Node: TARR5ZVXYG · Lean: not yet stated

*Explanation.* The $k$-th term is a product of $k$ factors $\frac{n}{n+j}$ with $1 \le j \le k$. Each factor is below $1$, so the terms decrease. The ratio of the term $k+1$ to the term $k$ is $n/(n+k+1)$, so the series converges.

*Example.* For $n = 5$ the first terms are $1$, $0.833333$, $0.595238$, $0.372024$, $0.206680$, $0.103340$. The sum of the whole series is $R(5) = 3.188665$.

*Proof.* The term $k$ of the sum is $\frac{n!\, n^k}{(n+k)!}$. For $k \ge 1$ the term equals $\prod_{j=1}^{k} \frac{n}{n+j}$, since $(n+k)!/n! = (n+1)\cdots(n+k)$. The series converges by the comparison with a geometric series: for $k \ge n$ the ratio of two terms is at most $n/(2n+1) < \frac12$. $\square$

**Theorem C1.1.2.11.3.4 (the sum of $Q$ and $R$, TAOCP eq. 1.2.11.3(4)).** For every integer $n \ge 1$,

$$Q(n) + R(n) = \frac{n!\, e^n}{n^n}.$$

Node: TA49N7ZT9R · Lean: not yet stated

*Explanation.* The right side is about $\sqrt{2\pi n}$ by Stirling's formula, since $n! \approx \sqrt{2\pi n}\,(n/e)^n$. If $Q$ and $R$ have the same size, each is about $\sqrt{2\pi n}/2 = \sqrt{\pi n/2}$. The proof shows that the two sums are two parts of the series of $e^n$.

*Example.* For $n = 5$, $Q(5) + R(5) = 2.510400 + 3.188665 = 5.699065$. The right side is $5!\, e^5/5^5 = 120 \cdot 148.413159/3125 = 5.699065$.

*Proof.* In $Q(n)$ put $j = n - k$. Then $j$ runs from $0$ to $n - 1$, and $\frac{n!}{(n-k)!\, n^k} = \frac{n!}{n^n}\cdot\frac{n^{j}}{j!}$ since $n^{-k} = n^{j-n}$. So $Q(n) = \frac{n!}{n^n} \sum_{j=0}^{n-1} \frac{n^j}{j!}$. In $R(n)$ put $j = n + k$. Then $\frac{n!\, n^k}{(n+k)!} = \frac{n!}{n^n}\cdot\frac{n^{j}}{j!}$ and $j$ runs from $n$ to infinity. The two ranges of $j$ do not overlap, and together they are all $j \ge 0$. So $Q(n) + R(n) = \frac{n!}{n^n} \sum_{j \ge 0} \frac{n^j}{j!} = \frac{n!}{n^n}\, e^n$. $\square$

**Theorem C1.1.2.11.3.5 (the partial sum of the series of $e^x$, TAOCP eq. 1.2.11.3(5)).** For every integer $n \ge 1$ and every real $x$,

$$e^x - \sum_{k=0}^{n-1} \frac{x^k}{k!} = \frac{1}{(n-1)!} \int_0^x (x - t)^{n-1}\, e^t\, dt.$$

Node: TAC9XV0GX3 · Lean: not yet stated

*Explanation.* This is Taylor's formula for $e^x$ with the remainder in integral form. It says that the tail of the exponential series is an integral. The substitution $t \to x - t$ turns it into $e^x \int_0^x e^{-t} t^{n-1}\, dt/(n-1)!$, which is the incomplete gamma function of the next definition.

*Example.* For $n = 4$ and $x = 3$ the left side is $e^3 - (1 + 3 + \frac92 + \frac92) = 20.085537 - 13 = 7.085537$. The right side is $\frac16 \int_0^3 (3-t)^3 e^t\, dt$. The integral has the value $42.513222$, and one sixth of it is $7.085537$.

*Proof.* Let $E_n(x)$ be the right side. For $n = 1$ it is $\int_0^x e^t\, dt = e^x - 1$, which is the left side. For $n \ge 1$ integrate $E_{n+1}$ by parts with $u = (x-t)^n/n!$ and $dv = e^t\, dt$:

$$E_{n+1}(x) = \Bigl[\frac{(x-t)^n}{n!}\, e^t\Bigr]_0^x + \frac{1}{(n-1)!} \int_0^x (x-t)^{n-1}\, e^t\, dt = -\frac{x^n}{n!} + E_n(x).$$

So $E_{n+1}(x) = E_n(x) - x^n/n!$. If $E_n(x) = e^x - \sum_{k<n} x^k/k!$, then $E_{n+1}(x) = e^x - \sum_{k<n+1} x^k/k!$. The claim follows by induction on $n$. $\square$

**Definition C1.1.2.11.3.6 (the incomplete gamma function, TAOCP eq. 1.2.11.3(6)).** For $a > 0$ and $x \ge 0$ let

$$\gamma(a, x) = \int_0^x e^{-t}\, t^{a-1}\, dt.$$

Node: TAM8ZK8DEJ · Lean: not yet stated

*Explanation.* The integral converges at $0$ for $a > 0$, since $t^{a-1}$ is integrable there. As $x \to \infty$ the value tends to $\Gamma(a) = \int_0^\infty e^{-t} t^{a-1}\, dt$. This is why $\gamma$ has its name. By the substitution $t \to x - t$ in Theorem C1.1.2.11.3.5, for an integer $n \ge 1$,

$$\sum_{k=0}^{n-1} \frac{x^k}{k!} = e^x\Bigl(1 - \frac{\gamma(n, x)}{(n-1)!}\Bigr).$$

*Example.* $\gamma(1, x) = 1 - e^{-x}$, and $\gamma(2, 1) = \int_0^1 t e^{-t}\, dt = 1 - 2/e = 0.264241$. For $n = 3$ and $x = 2$ the displayed relation says $1 + 2 + 2 = e^2 (1 - \gamma(3,2)/2)$, and indeed $\gamma(3, 2)/2 = 0.323324 = 1 - 5e^{-2}$.

*Proof.* Put $s = x - t$ in the right side of Theorem C1.1.2.11.3.5 to get $\frac{1}{(n-1)!} \int_0^x s^{n-1} e^{x-s}\, ds = \frac{e^x\, \gamma(n, x)}{(n-1)!}$. Then $\sum_{k<n} x^k/k! = e^x - e^x \gamma(n,x)/(n-1)!$. For the first claim: $0 \le e^{-t} t^{a-1} \le t^{a-1}$ on $(0, 1]$ and $\int_0^1 t^{a-1}\, dt = 1/a$. Therefore $\gamma(a, x)$ exists for $a > 0$ and increases with $x$. $\square$

**Theorem C1.1.2.11.3.7 (the power series of $\gamma$, TAOCP eq. 1.2.11.3(7)).** For $a > 0$ and $x \ge 0$,

$$\gamma(a, x) = \sum_{k \ge 0} \frac{(-1)^k\, x^{k+a}}{k!\,(k+a)} = \frac{x^a}{a} - \frac{x^{a+1}}{a+1} + \frac{x^{a+2}}{2!\,(a+2)} - \cdots.$$

Node: TAHHR66KSW · Lean: not yet stated

*Explanation.* The series is the integral of the series of $e^{-t}$, term by term. It converges for all $x$ and it is useful for small $x$. For large $x$ it has large terms of both signs and loses digits.

*Example.* For $a = 2$ and $x = 1$ the series is $\frac12 - \frac13 + \frac18 - \frac1{30} + \frac1{144} - \cdots$. The partial sums are $0.5$, $0.1667$, $0.2917$, $0.2583$, $0.2653$, and the limit is $1 - 2/e = 0.264241$.

*Proof.* On $[0, x]$ the series $e^{-t} = \sum_k (-t)^k/k!$ converges uniformly, and $t^{a-1}$ is integrable. So the series times $t^{a-1}$ can be integrated term by term. Since $\int_0^x t^{k+a-1}\, dt = x^{k+a}/(k+a)$, the claim follows. $\square$

**Theorem C1.1.2.11.3.8 (the series of $e^x \gamma$, TAOCP eq. 1.2.11.3(8)).** For $a > 0$ and $x \ge 0$,

$$e^x\, \gamma(a, x) = \sum_{k \ge 0} \frac{x^{k+a}}{a(a+1)\cdots(a+k)} = \frac{x^a}{a} + \frac{x^{a+1}}{a(a+1)} + \cdots.$$

Node: TADV1EVMP5 · Lean: not yet stated

*Explanation.* All terms are positive. There is no loss of digits for any $x$. This is the series that gives $R(n)$ in the next theorem.

*Example.* For $a = 2$ and $x = 1$ the series is $\frac12 + \frac16 + \frac1{24} + \cdots = \sum_{k \ge 2} 1/k! = e - 2 = 0.718282$. The left side is $e \cdot 0.264241 = 0.718282$.

*Proof.* Let $S(x)$ be the sum of the series. The ratio of two terms is $x/(a+k+1)$, so the series converges for all $x$, and it can be differentiated term by term. The derivative of $x^{k+a}/(a \cdots (a+k))$ is $x^{k+a-1}/(a \cdots (a+k-1))$ for $k \ge 1$, and $x^{a-1}$ for $k = 0$. So $S'(x) = x^{a-1} + S(x)$. Hence $(e^{-x} S)' = e^{-x} x^{a-1}$. As $x \to 0$ the value $e^{-x} S(x)$ tends to $0$, since $S(x) \sim x^a/a$. Integrating from $0$ gives $e^{-x} S(x) = \gamma(a, x)$. $\square$

**Theorem C1.1.2.11.3.9 ($R$ in terms of $\gamma$, TAOCP eq. 1.2.11.3(9)).** For every integer $n \ge 1$,

$$R(n) = \frac{n!\, e^n}{n^n}\cdot\frac{\gamma(n, n)}{(n-1)!}.$$

Node: TADZYKRXBK · Lean: not yet stated

*Explanation.* With Theorem C1.1.2.11.3.4 and the relation after Definition C1.1.2.11.3.6 this gives $Q(n) = \frac{n!\, e^n}{n^n}\bigl(1 - \gamma(n,n)/(n-1)!\bigr)$. So both $Q$ and $R$ depend on the one number $\gamma(n, n)/(n-1)!$, which is the part of the Gamma integral that lies to the left of its peak.

*Example.* For $n = 5$: $5!\, e^5/5^5 = 5.699065$ and $\gamma(5, 5)/4! = 0.559507$. The product is $3.188665 = R(5)$.

*Proof.* Put $a = x = n$ in Theorem C1.1.2.11.3.8. Since $n(n+1)\cdots(n+k) = (n+k)!/(n-1)!$,

$$e^n\, \gamma(n, n) = (n-1)!\, n^n \sum_{k \ge 0} \frac{n^k}{(n+k)!}.$$

Multiply by $n!/\bigl(n^n (n-1)!\bigr)$. The right side becomes $n! \sum_k n^k/(n+k)! = R(n)$. $\square$

**Theorem C1.1.2.11.3.10 (the split of the ratio, TAOCP eq. 1.2.11.3(10)).** For $x > 0$ and real $y$ with $x + y > 0$,

$$\frac{\gamma(x+1, x+y)}{\Gamma(x+1)} = 1 - \frac{1}{\Gamma(x+1)} \int_x^\infty e^{-t}\, t^x\, dt + \frac{1}{\Gamma(x+1)} \int_x^{x+y} e^{-t}\, t^x\, dt.$$

Node: TAVKMMJZAZ · Lean: not yet stated

*Explanation.* The first integral is the upper tail beyond the peak at $t = x$. The second integral is signed: it is negative when $y < 0$. The tail needs a change of variable. The middle part has a bounded length and needs a Taylor series. For the sums, $x = n - 1$ and $y = 1$.

*Example.* For $x = 4$ and $y = 1$ the left side is $\gamma(5, 5)/\Gamma(5) = 0.559507$. The tail is $0.628837$ and the middle part is $0.188344$. So $1 - 0.628837 + 0.188344 = 0.559507$.

*Proof.* By definition $\gamma(x+1, x+y) = \Gamma(x+1) - \int_{x+y}^\infty e^{-t} t^x\, dt$. Write $\int_{x+y}^\infty = \int_x^\infty - \int_x^{x+y}$. This holds for both signs of $y$. Divide by $\Gamma(x+1)$. $\square$

**Lemma C1.1.2.11.3.11 (the change of variable $v = u - \ln(1+u)$, TAOCP eq. 1.2.11.3(13)).** Let $v = u - \ln(1+u)$ for $u \ge 0$. Then $v$ is a continuous, strictly increasing function of $u$ with $v(0) = 0$ and $v \to \infty$ as $u \to \infty$. For every real $x$ and every $u > 0$,

$$(1+u)^x\, e^{-xu} = e^{-xv}, \qquad du = \Bigl(1 + \frac1u\Bigr) dv.$$

Node: TAVKJ30ZB5 · Lean: not yet stated

*Explanation.* The substitution removes the factor $(1+u)^x$ from the integrand, since all of its dependence on $x$ goes into the exponent $-xv$. The price is the factor $1 + 1/u$, which is large near $u = 0$ and must be written as a function of $v$ (Lemma C1.1.2.11.3.13).

*Example.* For $u = \frac12$ the value is $v = 0.5 - \ln 1.5 = 0.0945349$. For $x = 2$: $(1.5)^2 e^{-1} = 0.827728$ and $e^{-2v} = 0.827728$. The slope is $dv/du = u/(1+u) = \frac13$, so $du/dv = 3 = 1 + 1/u$.

*Proof.* The derivative is $dv/du = 1 - \frac1{1+u} = \frac{u}{1+u}$. It is positive for $u > 0$, so $v$ is strictly increasing. Also $v(0) = 0$, and $v \to \infty$ since $\ln(1+u) = o(u)$. Take exponentials of $x \ln(1+u) - xu = -xv$ to get the first equation. The inverse of $dv/du = u/(1+u)$ is $du/dv = (1+u)/u = 1 + 1/u$. $\square$

**Theorem C1.1.2.11.3.12 (the tail integral after the substitution, TAOCP eq. 1.2.11.3(11)).** For $x > 0$ let $I_1 = \int_x^\infty e^{-t}\, t^x\, dt$. Let $u$ be the function of $v$ that Lemma C1.1.2.11.3.11 defines. Then

$$I_1 = e^{-x} x^x \int_0^\infty x\, e^{-xu}(1+u)^x\, du = e^{-x} x^x \int_0^\infty x\, e^{-xv}\Bigl(1 + \frac1u\Bigr) dv.$$

Node: TAK2P03SBW · Lean: not yet stated

*Explanation.* The first form puts the lower limit at $0$ and shows the factor $e^{-x}x^x$ that sets the scale. The second form is a Laplace integral: the weight is $x e^{-xv}$, which has total mass $1$, and the function that it averages is $1 + 1/u$.

*Example.* For $x = 10$ the ratio $I_1/(e^{-x} x^x)$ has the value $4.660216$. A direct quadrature of $\int_0^\infty 10\, e^{-10u}(1+u)^{10}\, du$ gives the same value.

*Proof.* Put $t = x(1+u)$. Then $dt = x\, du$, $t$ runs from $x$ to $\infty$ as $u$ runs from $0$ to $\infty$, and $e^{-t} t^x = e^{-x}\, e^{-xu}\, x^x (1+u)^x$. This is the first form. The second form follows from Lemma C1.1.2.11.3.11, which gives $e^{-xu}(1+u)^x\, du = e^{-xv}(1 + 1/u)\, dv$. $\square$

**Lemma C1.1.2.11.3.13 (the series for $1 + 1/u$, TAOCP eq. 1.2.11.3(12)).** Let $w = \sqrt{2v}$ with $v = u - \ln(1+u)$. For small $w > 0$ there is a unique $u > 0$. It has the first series below, and $1 + 1/u$ has the second series, with $w = \sqrt{2v}$.

$$u = w + \tfrac13 w^2 + \tfrac1{36} w^3 - \tfrac1{270} w^4 + \tfrac1{4320} w^5 + O(w^6).$$

$$1 + \frac1u = \frac{1}{\sqrt2}\, v^{-1/2} + \frac23 + \frac{\sqrt2}{12}\, v^{1/2} - \frac{4}{135}\, v + \frac{\sqrt2}{432}\, v^{3/2} + O(v^2).$$

Node: TAG5N33C8A · Lean: not yet stated

*Explanation.* The coefficient of $v$ is $-\frac4{135}$. The terms come in powers of $v^{1/2}$, since $v \approx u^2/2$ near $0$. The second display is the series that Theorem C1.1.2.11.3.16 integrates term by term.

*Example.* For $v = 0.01$ the exact root is $u = 0.14816512$. The series for $u$ with the five terms gives $0.14816512$. The second display gives $1 + 1/u = 7.7492266$ against the exact value $7.7492267$. The difference is $1.3 \cdot 10^{-7}$, and the next term $\frac4{2835} v^2$ is $1.4 \cdot 10^{-7}$.

*Proof.* The expansion $\ln(1+u) = u - u^2/2 + u^3/3 - \cdots$ gives $w^2 = 2v = u^2 - \frac23 u^3 + \frac12 u^4 - \frac25 u^5 + \cdots$. So $w = u\, h(u)$ with $h(u) = \sqrt{1 - \frac23 u + \frac12 u^2 - \cdots}$. The function $h$ is analytic near $0$ with $h(0) = 1$. Its first terms are

$$w = u - \tfrac13 u^2 + \tfrac7{36} u^3 - \tfrac{73}{540} u^4 + \tfrac{1331}{12960} u^5 - \cdots.$$

Since $dw/du = 1$ at $u = 0$, the inverse function is analytic near $0$, and $u = \sum_{k \ge 1} c_k w^k$. Put this series in the display above and compare the coefficients of $w^k$. For $k = 1$ it gives $c_1 = 1$. For $k = 2$ it gives $c_2 - \frac13 = 0$, so $c_2 = \frac13$. For $k = 3$ it gives $c_3 - \frac23 c_2 + \frac7{36} = 0$, so $c_3 = \frac29 - \frac7{36} = \frac1{36}$. For $k = 4$ it gives $c_4 - \frac13(2c_3 + c_2^2) + \frac7{12} c_2 - \frac{73}{540} = 0$, so $c_4 = \frac16 - \frac7{36} + \frac{73}{540} = -\frac1{270}$. The same step for $k = 5$ gives $c_5 = \frac1{4320}$. The uniqueness of $u$ holds since $v$ is strictly increasing (Lemma C1.1.2.11.3.11).

For the second display write $u = w\bigl(1 + \frac13 w + \frac1{36} w^2 - \frac1{270} w^3 + \frac1{4320} w^4 + \cdots\bigr)$. The reciprocal of the bracket is $1 - \frac13 w + \frac1{12} w^2 - \frac2{135} w^3 + \frac1{864} w^4 + O(w^5)$. So $\frac1u = \frac1w - \frac13 + \frac1{12} w - \frac2{135} w^2 + \frac1{864} w^3 + O(w^4)$. Add $1$ and put $w = \sqrt{2v}$. The powers are $w^{-1} = v^{-1/2}/\sqrt2$, $w = \sqrt2\, v^{1/2}$, $w^2 = 2v$ and $w^3 = 2\sqrt2\, v^{3/2}$. The coefficients become $\frac{\sqrt2}{12}$, $-\frac2{135}\cdot 2 = -\frac4{135}$ and $\frac{2\sqrt2}{864} = \frac{\sqrt2}{432}$. The constant is $1 - \frac13 = \frac23$. $\square$

**Theorem C1.1.2.11.3.14 (a Laplace integral of a power, TAOCP eq. 1.2.11.3(14)).** For $\alpha > -1$ and $x > 0$,

$$\int_0^\infty x\, e^{-xv}\, v^\alpha\, dv = \frac{\Gamma(\alpha+1)}{x^\alpha}.$$

Node: TAJ7BS8GDF · Lean: not yet stated

*Explanation.* This is the only integral that the method needs. It turns the power $v^\alpha$ into the power $x^{-\alpha}$ and a gamma value.

*Example.* For $\alpha = \frac12$ and $x = 4$ the integral is $\int_0^\infty 4 e^{-4v} \sqrt v\, dv = 0.443113$. The right side is $\Gamma(\frac32)/\sqrt4 = 0.886227/2 = 0.443113$.

*Proof.* Put $s = xv$. Then $x\, dv = ds$ and $v^\alpha = s^\alpha x^{-\alpha}$. So the integral is $x^{-\alpha} \int_0^\infty e^{-s} s^\alpha\, ds = x^{-\alpha}\, \Gamma(\alpha+1)$. The integral converges since $\alpha + 1 > 0$. $\square$

**Lemma C1.1.2.11.3.15 (Watson's lemma, TAOCP Section 1.2.11.3, exercises 19 and 20).** Let $g$ be a function on $(0, \infty)$ with $\int_0^\infty e^{-s_0 v} |g(v)|\, dv < \infty$ for some $s_0 > 0$. Let $\alpha > -1$, $r > 0$ and $m \ge 1$. First claim: if $g(v) = O(v^\alpha)$ for $0 < v \le r$, then $\int_0^\infty e^{-sv}\, g(v)\, dv = O(s^{-1-\alpha})$ as $s \to \infty$. Second claim: if $g$ is bounded on $[r, \infty)$ and $g(v) = \sum_{j=0}^{m-1} a_j\, v^{(j-1)/2} + O(v^{(m-1)/2})$ for $0 < v \le r$, then as $s \to \infty$

$$\int_0^\infty s\, e^{-sv}\, g(v)\, dv = \sum_{j=0}^{m-1} a_j\, \Gamma\bigl(\tfrac{j+1}{2}\bigr)\, s^{-(j-1)/2} + O\bigl(s^{-(m-1)/2}\bigr).$$

Node: none

*Explanation.* Only the values of $g$ near $v = 0$ decide the integral, since the weight $e^{-sv}$ kills the rest. The second claim says that the expansion of $g$ near $0$ can be integrated term by term. This is the tool of Theorem C1.1.2.11.3.16. The condition on $s_0$ says that the integral exists, and it holds for every $g$ that grows at most like a power.

*Example.* Let $g(v) = \sqrt v\, e^{-v}$. Then $\int_0^\infty e^{-sv} g(v)\, dv = \Gamma(\frac32)(s+1)^{-3/2}$. For $s = 50$ the value is $0.0024333$, and $s^{3/2}$ times it is $0.8603$. This is bounded, as the first claim says with $\alpha = \frac12$, and it tends to $\Gamma(\frac32) = 0.8862$.

*Proof.* For the first claim split the integral at $r$. On $(0, r]$ let $|g(v)| \le K v^\alpha$. Then $\int_0^r e^{-sv} |g|\, dv \le K \int_0^\infty e^{-sv} v^\alpha\, dv = K\, \Gamma(\alpha+1)\, s^{-1-\alpha}$. On $[r, \infty)$ and for $s \ge s_0$ the bound $e^{-sv} \le e^{-(s - s_0) r}\, e^{-s_0 v}$ holds. So $\int_r^\infty e^{-sv} |g|\, dv \le e^{-(s-s_0) r} \int_0^\infty e^{-s_0 v} |g|\, dv = O(e^{-sr})$. This is $O(s^{-1-\alpha})$, since an exponential beats every power.

For the second claim let $h(v) = g(v) - \sum_{j<m} a_j v^{(j-1)/2}$. On $(0, r]$ the bound is $h = O(v^{(m-1)/2})$, with $\alpha = (m-1)/2 > -1$. On $[r, \infty)$ the function $h$ grows at most like a power of $v$, so $e^{-v} h$ is integrable and the first claim applies. It gives $\int e^{-sv} h\, dv = O(s^{-1-(m-1)/2})$, and the factor $s$ gives $O(s^{-(m-1)/2})$. The remaining terms are exact by Theorem C1.1.2.11.3.14 with $\alpha = (j-1)/2$, which is above $-1$ for $j \ge 0$. $\square$

**Theorem C1.1.2.11.3.16 (the size of the tail integral, TAOCP eq. 1.2.11.3(15)).** As $x \to \infty$,

$$I_1 = e^{-x} x^x \Bigl(\sqrt{\frac{\pi x}{2}} + \frac23 + \frac{\sqrt{2\pi}}{24}\, x^{-1/2} - \frac{4}{135}\, x^{-1} + \frac{\sqrt{2\pi}}{576}\, x^{-3/2} + O(x^{-2})\Bigr).$$

Node: TA7TJQDG3J · Lean: not yet stated

*Explanation.* The leading term is $\sqrt{\pi x/2}$, and it is half of $\Gamma(x+1)/(e^{-x}x^x) \approx \sqrt{2\pi x}$. So the tail is about half of the whole integral, as the symmetry of the peak suggests. The constant $\frac23$ is the first correction.

*Example.* For $x = 10$ the bracket has the five terms $3.963327$, $0.666667$, $0.033028$, $-0.002963$ and $0.000138$. Their sum is $4.660196$. The exact value is $4.660216$. The difference is $2 \cdot 10^{-5}$, well inside $O(x^{-2})$.

*Proof.* Apply Lemma C1.1.2.11.3.15 to the second form of Theorem C1.1.2.11.3.12 with $s = x$ and $g(v) = 1 + 1/u(v)$. By Lemma C1.1.2.11.3.13, $g$ has the expansion with $m = 5$ and the error $O(v^2)$ on a short interval $(0, r]$. On $[r, \infty)$ the function $u(v)$ is at least $u(r) > 0$, so $g \le 1 + 1/u(r)$ is bounded. The coefficients $a_0, \ldots, a_4$ are $\frac1{\sqrt2}$, $\frac23$, $\frac{\sqrt2}{12}$, $-\frac4{135}$ and $\frac{\sqrt2}{432}$. The gamma values are $\Gamma(\frac12) = \sqrt\pi$, $\Gamma(1) = 1$, $\Gamma(\frac32) = \frac{\sqrt\pi}{2}$, $\Gamma(2) = 1$ and $\Gamma(\frac52) = \frac{3\sqrt\pi}{4}$. The products are $\frac{\sqrt\pi}{\sqrt2}x^{1/2} = \sqrt{\pi x/2}$, then $\frac23$, then $\frac{\sqrt2}{12}\cdot\frac{\sqrt\pi}{2} = \frac{\sqrt{2\pi}}{24}$, then $-\frac4{135}$ and $\frac{\sqrt2}{432}\cdot\frac{3\sqrt\pi}4 = \frac{\sqrt{2\pi}}{576}$. The error is $O(x^{-2})$. $\square$

**Lemma C1.1.2.11.3.17 (the middle integral after the shift, TAOCP eq. 1.2.11.3(16)).** For $x > 0$ and real $y$ with $x + y > 0$, let $I_2 = \int_x^{x+y} e^{-t}\, t^x\, dt$. Then

$$I_2 = e^{-x} x^x \int_0^y e^{-u}\Bigl(1 + \frac ux\Bigr)^x du.$$

Node: TA3GKQW5EX · Lean: not yet stated

*Explanation.* The shift $t = x + u$ puts the peak at $u = 0$. The factor $e^{-u}(1 + u/x)^x$ is $1$ at $u = 0$ and it falls slowly when $x$ is large. For $y < 0$ the integral over $u$ is oriented from $0$ down to $y$, and it is negative.

*Example.* For $x = 10$ and $y = 1$ the ratio $I_2/(e^{-x} x^x)$ is $0.984342$. For $y = -1$ the ratio is $-0.982723$.

*Proof.* Put $t = x + u$. Then $dt = du$ and $e^{-t} t^x = e^{-x}\, e^{-u}\, x^x (1 + u/x)^x$. The limits $t = x$ and $t = x + y$ become $u = 0$ and $u = y$. $\square$

**Theorem C1.1.2.11.3.18 (the size of the middle integral, TAOCP eq. 1.2.11.3(17)).** For fixed real $y$, as $x \to \infty$,

$$I_2 = e^{-x} x^x \Bigl(y - \frac{y^3}{6}\, x^{-1} + \Bigl(\frac{y^4}{12} + \frac{y^5}{40}\Bigr) x^{-2} + O(x^{-3})\Bigr).$$

Node: TA2HMW6KBH · Lean: not yet stated

*Explanation.* The first term is the length $y$ of the interval. The correction is of order $1/x$ and has the sign of $-y^3$. Both $y > 0$ and $y < 0$ are allowed.

*Example.* For $x = 10$ and $y = 1$ the bracket is $1 - 0.016667 + 0.001083 = 0.984417$, and the exact ratio is $0.984342$. For $y = -1$ the bracket is $-1 + 0.016667 + 0.000583 = -0.982750$, and the exact ratio is $-0.982723$. The differences are of the size $x^{-3}$ times a constant.

*Proof.* Let $|u| \le |y|$. The series of the logarithm gives $x \ln(1 + u/x) = u - \frac{u^2}{2x} + \frac{u^3}{3x^2} - \cdots$, so

$$e^{-u}\Bigl(1+\frac ux\Bigr)^x = \exp\Bigl(-\frac{u^2}{2x} + \frac{u^3}{3x^2} + O(x^{-3})\Bigr),$$

and the $O$ is uniform for $|u| \le |y|$. Expand the exponential: $\exp(\epsilon) = 1 + \epsilon + \epsilon^2/2 + O(\epsilon^3)$ with $\epsilon = O(1/x)$. The result is $1 - \frac{u^2}{2x} + \frac{u^3}{3x^2} + \frac{u^4}{8x^2} + O(x^{-3})$. Integrate from $0$ to $y$: the terms give $y$, $-\frac{y^3}{6x}$, $\frac{y^4}{12x^2}$ and $\frac{y^5}{40x^2}$. The integral of an $O(x^{-3})$ function over an interval of fixed length is $O(x^{-3})$. Lemma C1.1.2.11.3.17 supplies the factor $e^{-x}x^x$. $\square$

**Theorem C1.1.2.11.3.19 (the scale factor, TAOCP eq. 1.2.11.3(18)).** As $x \to \infty$,

$$\frac{e^{-x} x^x}{\Gamma(x+1)} = \frac{1}{\sqrt{2\pi}}\Bigl(x^{-1/2} - \frac{1}{12}\, x^{-3/2} + \frac{1}{288}\, x^{-5/2} + O(x^{-7/2})\Bigr).$$

Node: TAW2XR1EWM · Lean: not yet stated

*Explanation.* This is the reciprocal of Stirling's series for the real argument $x$. The theorem is the link between the sizes of $I_1$ and $I_2$ and the ratio of the incomplete gamma function to the complete one.

*Example.* For $x = 10$ the exact value is $0.12511004$. The three terms give $0.12510970$. The difference is $3.4 \cdot 10^{-7}$. The next term of the series is $x^{-7/2}/\sqrt{2\pi}$ times $\frac1{360} - \frac1{10368} = 0.00268$, and this is $3.4 \cdot 10^{-7}$ at $x = 10$.

*Proof.* Theorem C1.1.2.11.2.21 gives $\ln \Gamma(x) = (x - \frac12)\ln x - x + \frac12 \ln 2\pi + \frac{B_2}{2x} + \frac{B_4}{12 x^3} + O(x^{-5})$ with $B_2 = \frac16$, $B_3 = 0$ and $B_4 = -\frac1{30}$. Since $\Gamma(x+1) = x\,\Gamma(x)$, $\ln \Gamma(x+1) = (x + \frac12) \ln x - x + \frac12 \ln 2\pi + \frac{1}{12x} + O(x^{-3})$. So $\Gamma(x+1) = \sqrt{2\pi x}\, x^x e^{-x}\, e^{1/(12x) + O(x^{-3})}$. Take the reciprocal. Then $\frac{e^{-x}x^x}{\Gamma(x+1)} = \frac{1}{\sqrt{2\pi x}}\, e^{-1/(12x) + O(x^{-3})}$. Let $\tau = 1/(12x)$. Then $e^{-\tau} = 1 - \tau + \frac{\tau^2}2 + O(\tau^3)$, and $\tau^2/2 = \frac{1}{288x^2}$. $\square$

**Theorem C1.1.2.11.3.20 (Theorem A, TAOCP Theorem 1.2.11.3A and eq. 1.2.11.3(19)).** For fixed $y$ and large $x$,

$$\frac{\gamma(x+1, x+y)}{\Gamma(x+1)} = \frac12 + \frac{y - \frac23}{\sqrt{2\pi}}\, x^{-1/2} + \frac{1}{\sqrt{2\pi}}\Bigl(\frac{23}{270} - \frac{y}{12} - \frac{y^3}{6}\Bigr) x^{-3/2} + O(x^{-5/2}).$$

Node: TAADTS71HC · Lean: not yet stated

*Explanation.* At the peak the ratio is $\frac12$, as it must be. The shift $y$ moves the cut to the right of the peak when $y > 0$ and so raises the ratio, by about $y/\sqrt{2\pi x}$. The terms of order $x^{-1}$ and $x^{-2}$ cancel.

*Example.* For $y = 1$: at $x = 100$ the exact ratio is $0.5132328$ and the three terms give $0.5132323$. At $x = 1000$ the values are $0.50420314$ and $0.50420314$. The scaled difference $x^{5/2}$ times (exact minus formula) is $0.0468$ at $x = 100$ and $0.0471$ at $x = 1000$. This is a constant, so the error is of order $x^{-5/2}$. For $y = 0$ the ratio at $x = 100$ is $0.4734378$, and the formula gives $0.4734378$.

*Proof.* Write $c = 1/\sqrt{2\pi}$ and $C = c\,(x^{-1/2} - \frac1{12} x^{-3/2} + \frac1{288} x^{-5/2})$. By Theorem C1.1.2.11.3.10, the ratio is $1 - C\, J_1 + C\, J_2$, where $J_1 = I_1/(e^{-x}x^x)$ and $J_2 = I_2/(e^{-x}x^x)$ are the brackets of Theorems C1.1.2.11.3.16 and C1.1.2.11.3.18. Collect the powers of $x$ in $C J_1$:

- $x^0$: $c \sqrt{\pi/2} = \frac12$.
- $x^{-1/2}$: $\frac23 c$.
- $x^{-1}$: $c \cdot \frac{\sqrt{2\pi}}{24} - \frac{c}{12}\sqrt{\frac\pi2} = \frac1{24} - \frac1{24} = 0$.
- $x^{-3/2}$: $c\bigl(-\frac4{135} - \frac1{12}\cdot\frac23\bigr) = -\frac{23}{270}\, c$.
- $x^{-2}$: $\frac{1}{576} - \frac{1}{288} + \frac1{576} = 0$.

In $C J_2$ the powers $x^{-1/2}$ and $x^{-3/2}$ have the coefficients $c\, y$ and $-c\bigl(\frac{y^3}6 + \frac y{12}\bigr)$. The error of $J_1$ is $O(x^{-2})$ and the factor $C = O(x^{-1/2})$ turns it into $O(x^{-5/2})$. The error of $J_2$ is $O(x^{-3})$, and the error of $C$ is $O(x^{-7/2})$ times a bracket of size $O(\sqrt x)$, so $O(x^{-3})$. So $1 - CJ_1 + CJ_2$ has the constant $1 - \frac12 = \frac12$, the term $c\,(y - \frac23) x^{-1/2}$ and the term $c\bigl(\frac{23}{270} - \frac y{12} - \frac{y^3}6\bigr) x^{-3/2}$. $\square$

**Theorem C1.1.2.11.3.21 (the terms of $P(n)$ after Stirling's formula, TAOCP eq. 1.2.11.3(20)).** For $n \ge 1$,

$$P(n) = \frac{1}{n!} \sum_{j=1}^{n} j^{\,n-j}\, j! = \frac{\sqrt{2\pi}}{n!} \sum_{j=1}^{n} j^{\,n+1/2}\, e^{-j}\Bigl(1 + \frac{1}{12j} + O(j^{-2})\Bigr).$$

Node: TAEEFV9391 · Lean: not yet stated

*Explanation.* The first form has the index $j = n - k$ of Definition C1.1.2.11.3.1. The second form replaces $j!\, j^{-j}$ by its Stirling series, so that $P(n)$ becomes a sum of the type $\sum j^{n+1/2} e^{-j}$. The $O$-term holds uniformly for $j \ge 1$.

*Example.* For $n = 5$ the terms $j^{n-j} j!/n!$ for $j = 1, \ldots, 5$ are $\frac1{120}$, $\frac{16}{120}$, $\frac{54}{120}$, $\frac{96}{120}$ and $\frac{120}{120}$, and they sum to $\frac{287}{120}$. With the factor $1 + \frac1{12j} + \frac1{288j^2}$ the second form gives $2.391824$. Without the correction, with the factor $1$, it gives $2.340366$.

*Proof.* In Definition C1.1.2.11.3.1 put $j = n - k$. The term for $k$ is $j^{n-j}\, j!/n!$, and $k = n$ ($j = 0$) gives $0$ for $n \ge 1$. This is the first form. Next, $j^{n-j} j! = j^n \cdot j!\, j^{-j}$, and by Theorem C1.1.2.11.2.19, $j!\, j^{-j} = \sqrt{2\pi j}\, e^{-j}\bigl(1 + \frac1{12j} + O(j^{-2})\bigr)$. So $j^{n-j} j! = \sqrt{2\pi}\, j^{n+1/2} e^{-j}\bigl(1 + \frac1{12j} + O(j^{-2})\bigr)$. The $O$ is uniform for $j \ge 1$, since the ratio $j!\,j^{-j} e^{j}/\sqrt{2\pi j}$ is a bounded function that tends to $1$. $\square$

**Theorem C1.1.2.11.3.22 (the size of $R(n)$ and $Q(n)$, TAOCP Section 1.2.11.3, text after Theorem A).** As $n \to \infty$,

$$R(n) = \sqrt{\frac{\pi n}{2}} + \frac13 + \frac{\sqrt{2\pi}}{24}\, n^{-1/2} + \frac{4}{135}\, n^{-1} + O(n^{-3/2}),$$

$$Q(n) = \sqrt{\frac{\pi n}{2}} - \frac13 + \frac{\sqrt{2\pi}}{24}\, n^{-1/2} - \frac{4}{135}\, n^{-1} + O(n^{-3/2}).$$

Node: none

*Explanation.* The two sums have the same size, and they differ by $\frac23 + \frac{8}{135 n} + O(n^{-3/2})$. The sum is $\sqrt{2\pi n}\,(1 + \frac1{12n} + \cdots)$, as Theorem C1.1.2.11.3.4 and Stirling's formula say.

*Example.* The scaled error $n^{3/2}$ times (exact minus four terms) is $0.00306$, $0.00403$ and $0.00426$ for $R$ at $n = 10$, $100$, $1000$. For $Q$ it is $0.00496$, $0.00460$ and $0.00444$. For $n = 100$: $R(100) = 12.877219$, $Q(100) = 12.209961$ and $\sqrt{50\pi} = 12.533141$.

*Proof.* Take $x = n - 1$ and $y = 1$ in Theorem C1.1.2.11.3.20. The ratio $\gamma(n, n)/(n-1)!$ is $\frac12 + \frac c3 (n-1)^{-1/2} + c\bigl(\frac{23}{270} - \frac1{12} - \frac16\bigr)(n-1)^{-3/2} + O(n^{-5/2})$, with $c = 1/\sqrt{2\pi}$. Since $(n-1)^{-1/2} = n^{-1/2}\bigl(1 + \frac1{2n} + O(n^{-2})\bigr)$ and $(n-1)^{-3/2} = n^{-3/2}\bigl(1 + O(n^{-1})\bigr)$, and since $\frac{23}{270} - \frac14 = -\frac{89}{540}$, the ratio is

$$\frac12 + \frac c3\, n^{-1/2} + c\Bigl(\frac16 - \frac{89}{540}\Bigr) n^{-3/2} + O(n^{-5/2}) = \frac12 + \frac c3\, n^{-1/2} + \frac{c}{540}\, n^{-3/2} + O(n^{-5/2}).$$

By Theorem C1.1.2.11.2.19, $n!\, e^n/n^n = c^{-1} n^{1/2}\bigl(1 + \frac1{12n} + \frac1{288n^2} + O(n^{-3})\bigr)$. Multiply by the ratio and use Theorem C1.1.2.11.3.9. The coefficients are: $n^{1/2}$: $\frac{1}{2c} = \sqrt{\pi/2}$; $n^0$: $\frac13$; $n^{-1/2}$: $\frac1{2c}\cdot\frac1{12} = \frac{\sqrt{2\pi}}{24}$; $n^{-1}$: $\frac13 \cdot \frac1{12} + \frac1{540} = \frac1{36} + \frac1{540} = \frac4{135}$. The error is $O(n^{-3/2})$. This is the claim for $R$. For $Q$ subtract $R$ from the expansion of $n!\,e^n/n^n$ (Theorem C1.1.2.11.3.4): it is $\sqrt{2\pi n} + \frac{\sqrt{2\pi}}{12}\, n^{-1/2} + O(n^{-3/2})$ and has no terms of integer order in $n$. So $Q$ has $\sqrt{2\pi n} - \sqrt{\pi n/2} = \sqrt{\pi n/2}$, the constant $-\frac13$, the term $\bigl(\frac{1}{12} - \frac1{24}\bigr)\sqrt{2\pi}\, n^{-1/2} = \frac{\sqrt{2\pi}}{24} n^{-1/2}$, and the term $-\frac4{135} n^{-1}$. $\square$

**Theorem C1.1.2.11.3.23 (the size of $P(n)$, TAOCP Section 1.2.11.3, exercise 14).** As $n \to \infty$,

$$P(n) = \sqrt{\frac{\pi n}{2}} - \frac23 + O(n^{-1/2}).$$

Node: none

*Explanation.* The leading term is the same as for $Q$ and $R$, and the constant is $-\frac23$. The next term is $\frac{11}{24}\sqrt{\pi/(2n)}$, and this value comes from the full form of exercise 14. The proof uses a trapezoid form of Euler's formula and Theorem C1.1.2.11.3.20 with $y = -\frac12$.

*Example.* The difference $P(n) - \sqrt{\pi n/2} + \frac23$ is $0.18217$ at $n = 10$, $0.057662$ at $n = 100$ and $0.018192$ at $n = 1000$. Times $\sqrt n$ the values are $0.5761$, $0.5766$ and $0.5753$. These agree with $\frac{11}{24}\sqrt{\pi/2} = 0.5744$.

*Proof.* Let $N = n + \frac12$ and $f(t) = t^N e^{-t}$. The proof has four steps.

*Step 1: sum and integral.* By Lemma C1.1.2.11.2.2 applied on each interval $[j, j+1]$ and summed over $0 \le j < n$,

$$\sum_{j=0}^{n} f(j) = \int_0^n f\, dt + \tfrac12\bigl(f(0) + f(n)\bigr) + \int_0^n \bigl(\{t\} - \tfrac12\bigr) f'(t)\, dt.$$

The function $\frac12 B_2(\{t\}) = \frac12(\{t\}^2 - \{t\} + \frac16)$ is continuous, has period $1$ and has the derivative $\{t\} - \frac12$ between integers. Integrate by parts. Since $f(0) = f'(0) = 0$,

$$\sum_{j=0}^{n} f(j) = \int_0^n f\, dt + \tfrac12 f(n) + \tfrac1{12} f'(n) - \int_0^n \tfrac12 B_2(\{t\})\, f''(t)\, dt.$$

Since $|B_2(\{t\})| \le \frac16$, the last integral has the absolute value at most $\frac1{12}\int_0^n |f''|\, dt$.

*Step 2: the integral of $|f''|$.* The second derivative is $f'' = f \cdot \bigl((N-t)^2 - N\bigr)/t^2$. So $f'' \ge 0$ for $t \le t_1 = N - \sqrt N$ and $f'' \le 0$ for $t_1 \le t \le N + \sqrt N$. Since $n = N - \frac12 \ge t_1$, the function $f'$ rises from $0$ to $f'(t_1)$ on $[0, t_1]$ and falls on $[t_1, n]$. So $\int_0^n |f''|\, dt = 2 f'(t_1) - f'(n) \le 2 f'(t_1)$. Also $f'(t_1) = f(t_1)\bigl(\frac{N}{t_1} - 1\bigr) = f(t_1) \frac{\sqrt N}{N - \sqrt N}$, and $f(t_1) \le f(N) = N^N e^{-N}$, because $f$ has its maximum at $t = N$. So $\int_0^n |f''|\, dt = O\bigl(N^N e^{-N}\, N^{-1/2}\bigr)$. Also $f'(n) = \frac12 n^{N-1} e^{-n}$ is of size $f(n)/n$.

*Step 3: the integral.* The integral is $\int_0^n f\, dt = \gamma(N+1, n)$, and $n = N + y$ with $y = -\frac12$. By Theorem C1.1.2.11.3.20 and Theorem C1.1.2.11.2.19, $\gamma(N+1, n) = \Gamma(N+1)\bigl(\frac12 - \frac76 c\, N^{-1/2} + O(N^{-3/2})\bigr)$ and $\Gamma(N+1) = N^N e^{-N}\sqrt{2\pi N}\,(1 + O(1/N))$. So $\int_0^n f\, dt = N^N e^{-N}\bigl(\sqrt{\pi N/2} - \frac76 + O(N^{-1/2})\bigr)$. Now $N^N e^{-N} = n^N e^{-n}\,(1 + \frac1{2n})^{n + 1/2} e^{-1/2} = f(n)\,(1 + O(1/n))$, and $\sqrt{\pi N/2} = \sqrt{\pi n/2}\,(1 + O(1/n))$. Put these together with the terms $\frac12 f(n)$, $\frac1{12} f'(n)$ and the remainder of Step 2. The result is

$$\sum_{j=0}^{n} j^{N} e^{-j} = n^{N} e^{-n}\Bigl(\sqrt{\frac{\pi n}{2}} - \frac76 + \frac12 + O(n^{-1/2})\Bigr) = n^{N} e^{-n}\Bigl(\sqrt{\frac{\pi n}{2}} - \frac23 + O(n^{-1/2})\Bigr).$$

*Step 4: the factor of Stirling.* Write $j!\, j^{-j} = \sqrt{2\pi j}\, e^{-j}(1 + \epsilon_j)$. By Theorem C1.1.2.11.2.18 with $m = 2$ and $\sigma = \frac12 \ln 2\pi$, the number $\ln\bigl(j!/(\sqrt{2\pi j}\, j^j e^{-j})\bigr)$ equals $\frac1{12j} - \theta\,\frac1{360 j^3}$ with $0 \le \theta \le 1$, so it lies between $0$ and $\frac1{12j}$. So $0 \le \epsilon_j \le e^{1/(12j)} - 1 \le \frac{1}{10j}$. By Theorem C1.1.2.11.3.21, $P(n) = \frac{\sqrt{2\pi}}{n!}\bigl(T + E\bigr)$, with $T = \sum_{j=1}^n j^{N} e^{-j}$ and $0 \le E \le \frac1{10}\sum_{j=1}^n j^{n-1/2} e^{-j}$. The function $g(t) = t^{n-1/2} e^{-t}$ rises and then falls, so each term below the peak is at most the integral of $g$ over the next unit interval, each term above the peak is at most the integral over the previous unit interval, and two terms remain. Hence $\sum_{j=1}^n g(j) \le \int_0^n g\, dt + 2\max g \le \Gamma(n + \frac12) + 2\, g(n - \frac12)$. By Stirling's formula both terms are $O(n^{n} e^{-n})$, since $\Gamma(n+\frac12) = O\bigl(\sqrt n\, n^{n-1/2} e^{-n}\bigr)$ and $g(n - \frac12) = O(n^{n-1/2}e^{-n})$. Therefore $E = O(n^{N} e^{-n}\, n^{-1/2})$. Finally $\sqrt{2\pi}\, n^N e^{-n}/n! = 1 + O(1/n)$. So $P(n) = (1 + O(1/n)) \bigl(\sqrt{\pi n/2} - \frac23 + O(n^{-1/2})\bigr) = \sqrt{\pi n/2} - \frac23 + O(n^{-1/2})$. $\square$

### Algorithms and programs

Section 1.2.11.3 has no algorithm and no program. The sums have short exact procedures. $P(n)$ and $Q(n)$ are finite sums of rational numbers. $R(n)$ has terms $t_0 = 1$ and $t_k = t_{k-1}\, n/(n+k)$, and the ratio of two terms is below $\frac12$ once $k \ge n$, so a loop that stops when $t_k$ is below the wanted error finds $R(n)$. All the exact values and the checks in this chapter come from these procedures, from the identity of Theorem C1.1.2.11.3.4 and from numerical integration of the integrals $I_1$ and $I_2$.

### The exercises

The table has the exercises of Section 1.2.11.3. The kind is the class of spec 06.3, and the indexer of S0 fixes it in the map.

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
| 1.2.11.3-20 | 30 | HM | K1 | not yet stated | X1, 1.2.11.3-20 |

Notes on the exercises. Each note uses the results proved above.

- Exercise 1 is Theorem C1.1.2.11.3.5, proved by induction on $n$.
- Exercise 2 is Theorem C1.1.2.11.3.7, and exercise 3 is Theorem C1.1.2.11.3.8. A second proof of exercise 3 multiplies the series of Theorem C1.1.2.11.3.7 by $e^x = \sum x^j/j!$. The coefficient of $x^{k+a}$ is $\frac1{k!}\sum_{j=0}^{k} (-1)^j \binom kj \frac1{j+a}$. This equals $\frac{1}{a(a+1)\cdots(a+k)}$ by partial fractions.
- Exercise 4 is Lemma C1.1.2.11.3.11.
- Exercise 5: Step 2 of the proof of Theorem C1.1.2.11.3.23 bounds the remainder of the Euler step by $\frac1{12}\int_0^n |f''|\, dt = O(n^{n} e^{-n})$.
- Exercise 6 asks for one equation in the book's treatment of the sum for $P(n)$. Steps 1 to 3 of the proof of Theorem C1.1.2.11.3.23 give that treatment in full: the sum becomes an integral and edge terms, and Theorem A evaluates the integral.
- Exercise 7: put $u = s\, x^{1/4}$ and expand the exponent $-\frac{u^2}{2x} + \frac{u^3}{3x^2} - \frac{u^4}{4x^3} + \cdots$ in powers of $x^{-1/4}$. The result is
$$\int_0^{y x^{1/4}} e^{-u}\Bigl(1 + \frac ux\Bigr)^x du = y x^{1/4} - \frac{y^3}{6} x^{-1/4} + \frac{y^5}{40} x^{-3/4} + \frac{y^4}{12} x^{-1} - \frac{y^7}{336} x^{-5/4} - \frac{y^6}{36} x^{-3/2} + \Bigl(\frac{y^9}{3456} - \frac{y^5}{20}\Bigr) x^{-7/4} + O(x^{-2}).$$
For $x = 10^4$ and $y = 2$ the integral is $19.8675942842$ and the seven terms give $19.8675942675$. The difference is $1.7 \cdot 10^{-8}$, which is $x^{-2}$ times $1.67$, and the next term has the coefficient $\frac{y^8}{192} = 1.33$.
- Exercise 8: for $0 \le u \le f(x)$ the remainder of the series of $x \ln(1 + u/x) - u$ after the term $u^m/(m x^{m-1})$ is $O(u^{m+1}/x^m)$. This is $O(x^{r(m+1) - m})$. The truncated exponent is at most $0$ for large $x$, so $e^{B} - 1 = O(\text{remainder})$ multiplies a bounded integrand. Integrating over a length $O(x^r)$ gives the error $O(x^{r(m+2) - m})$. This is $O(x^{-s})$ exactly when $m(1 - r) \ge s + 2r$, which is the stated value of $m$. For Tricomi's case $r = \frac12$ and $s = 0$ give $m = 2$, and the substitution $u = t\sqrt{2x}$ gives the second form.
- Exercise 9: Let $T = px$ and $c_x = (p e^{1-p})^x/\sqrt{2\pi x}$. For $p < 1$, including negative $p$ with integer $x$,
$$\frac{\gamma(x+1, px)}{\Gamma(x+1)} = c_x\, \frac{p}{1-p}\Bigl(1 - \frac1{12x} - \frac1{(1-p)^2 x} + O(x^{-2})\Bigr).$$
For $p > 1$ the ratio is $1 - c_x \frac{p}{p-1}\bigl(1 - \frac1{12x} - \frac1{(p-1)^2 x} + O(x^{-2})\bigr)$. For $p = 1$ Theorem C1.1.2.11.3.20 with $y = 0$ applies. The proof integrates by parts twice with $e^{-t} t^x = g$ and $g = g'\, t/(x - t)$. This gives $\int_0^T g = g(T) \frac{T}{x - T} - \int_0^T g \frac{x}{(x-t)^2}\, dt$, and the last integral is $g(T) \frac{xT}{(x-T)^3}(1 + O(1/x))$. Then divide by $\Gamma(x+1)$ and use Theorem C1.1.2.11.3.19. For $p = 2$ and $x = 40$ the exact value of the ratio, divided by $c_x \frac{p}{1-p}$, is $0.97559$, and the bracket is $0.97292$. The difference times $x^2$ is $4.27$.
- Exercise 10: with $T = px$ and $\delta = py/(p-1)$ the integral is $g(T) \int_0^\delta \exp\bigl(x \ln(1 + s/T) - s\bigr) ds$. Since $x \ln(1 + s/T) = s/p + O(1/x)$, the exponent is $s(1-p)/p + O(1/x)$, and the integral of the leading part is $\frac{p}{1-p}(e^{-y} - 1)$. So the leading term of the difference over $\Gamma(x+1)$ is $c_x\,\frac{p}{1-p}\,(e^{-y} - 1)$. For $x = 40$, $p = \frac12$ and $y = 1$ the exact ratio to this term is $0.985$. The second term of the expansion is not worked out in this chapter.
- Exercise 11: for $0 < x < 1$ the factor $x^k$ makes the terms of both sums geometric. The $k$-th term of $Q_x(n)$ and of $R_x(n)$ is $x^k\bigl(1 - \frac{k(k+1)}{2n} + O(k^4 n^{-2})\bigr)$. Since $\sum_k k(k+1) x^k = \frac{2x}{(1-x)^3}$, both sums equal $\frac{1}{1-x} - \frac{x}{(1-x)^3\, n} + O(n^{-2})$. For $x = \frac12$ and $n = 1000$ the sums are $1.996020$ and $1.996032$, and the formula gives $1.996000$. The case $x > 1$ is not worked out in this chapter.
- Exercise 12: put $s = t^2/2$. Then $\int_0^x e^{-t^2/2}\, dt = \frac{1}{\sqrt2}\,\gamma\bigl(\frac12, \frac{x^2}{2}\bigr)$ for $x \ge 0$. So $a = \frac12$, $b = \frac1{\sqrt2}$ and $y = \frac{x^2}2$. For $x = 1$ both sides are $0.855624$.
- Exercise 13: Theorem C1.1.2.11.3.22 gives $R(n) - Q(n) = \frac23 + \frac{8}{135 n} + O(n^{-3/2})$. This is the form of Ramanujan's result up to the size of the remainder. The sharp bounds $\frac2{21} \le \theta(n) \le \frac8{45}$ are not proved in this chapter. The value $\theta(n)$ defined by the identity is $0.148$, $0.127$, $0.109$, $0.1024$ and $0.0967$ for $n = 1, 2, 5, 10, 50$, and all five lie in the interval.
- Exercise 14: Part (a) is the substitution $j \to n - j$ in the sum. It gives $(n-k)^{n+\alpha} e^{-(n-k)} = n^{n+\alpha} e^{-n}\, (1 - k/n)^\alpha \exp\bigl(n\ln(1 - k/n) + k\bigr)$, and $n \ln(1 - k/n) + k = -\frac{k^2}{2n} - \frac{k^3}{3n^2} - \cdots$. Part (e) is the result. For $\alpha = \frac12$ its first terms $\sqrt{\pi n/2} - \frac16 - \alpha = \sqrt{\pi n/2} - \frac23$ are the terms of Step 3 of Theorem C1.1.2.11.3.23. For $n = 100$ and $\alpha = \frac12$ the sum divided by the four terms of part (e) is $0.99995$. The tail bounds of parts (b) to (d) are not written out in this chapter.
- Exercise 15: put $t = n + z$. The integral is $e^n n^{-n} \int_n^\infty t^n e^{-t}\, dt = e^n n^{-n}\bigl(n! - \gamma(n+1, n)\bigr)$. Integration by parts gives $\gamma(n+1, n) = n\,\gamma(n, n) - n^n e^{-n}$. So the integral is $\frac{n!\, e^n}{n^n}\bigl(1 - \frac{\gamma(n,n)}{(n-1)!}\bigr) + 1$. By Theorems C1.1.2.11.3.4 and C1.1.2.11.3.9 the first part is $Q(n)$. So the integral is $1 + Q(n)$. For $n = 5$ it is $3.5104 = 1 + Q(5)$.
- Exercise 16: write $Q(k) = \sum_{j \ge 1} k^{\underline j}/k^j$, where $k^{\underline j}$ is the falling power and $k^{\underline j} = 0$ for $j > k$. Let $g(k) = k^{n-1} Q(k)$ for $0 \le k \le n$, with $g(0) = 0$. Split the terms into $j \le n - 1$ and $j \ge n$. For $j \le n-1$ the term $k^{n-1-j} k^{\underline j}$ is a polynomial in $k$ of degree $n - 1$, and it is $0$ at $k = 0$. The $n$-th difference of a polynomial of degree below $n$ is $0$, and $\sum_k (-1)^k \binom nk p(k)$ is that difference up to the sign $(-1)^n$. For $j \ge n$ and $0 \le k \le n$ the only nonzero term is $j = k = n$, and it is $n^{-1}\, n! = (n-1)!$. So the sum is $(-1)^n \binom nn (n-1)! = (-1)^n (n-1)!$. For $n = 4$ both sides are $6$.
- Exercise 17: put $j = n + k$. The $k$-th term of $S(n)$ is $\frac{(j-1)!\, j^{\,n-j}}{(n-1)!} = \frac{j^{\,n-1}\, j!\, j^{-j}}{(n-1)!}$, so $S(n) = \frac{\sqrt{2\pi}}{(n-1)!} \sum_{j \ge n} j^{\,n - 1/2} e^{-j}(1 + \epsilon_j)$ with $0 \le \epsilon_j \le \frac1{10j}$. This is the sum of Theorem C1.1.2.11.3.21 turned around, and the proof of Theorem C1.1.2.11.3.23 applies to it. Take $N = n - \frac12$ and the upper sum. The integral from $n$ to $\infty$ is $\Gamma(N+1) - \gamma(N+1, N + \frac12)$, and Theorem A with $y = \frac12$ gives $N^N e^{-N}\bigl(\sqrt{\pi N/2} + \frac16 + O(N^{-1/2})\bigr)$. The edge term $+\frac12 f(n)$ adds $\frac12$. So $S(n) = \sqrt{\pi n/2} + \frac23 + O(n^{-1/2})$. The values are $S(10) = 4.612017$ and $S(100) = 13.194341$, against $4.629994$ and $13.199808$ from the two terms. The sum $P(n) + S(n)$ is close to $2\sqrt{\pi n/2}$, so $S$ is to $P$ as $R$ is to $Q$.
- Exercise 18: both identities are $\sum_k \binom nk k^k (n-k)^{n-k} = n^n\bigl(1 + Q(n)\bigr)$ and $\sum_k \binom nk (k+1)^k (n-k)^{n-k} = (n+1)^n\, Q(n+1)$, with $0^0 = 1$. Exact arithmetic confirms them for $1 \le n \le 8$. For $n = 4$ the first sum is $824 = 256 \cdot (1 + \frac{71}{32})$ and the second is $1569 = 5^4 \cdot Q(5)$. A proof is not given in this chapter.
- Exercise 19 is Lemma C1.1.2.11.3.15, first claim.
- Exercise 20: by exercise 15 and $z = nu$, $1 + Q(n) = n \int_0^\infty (1+u)^n e^{-nu}\, du$. By Lemma C1.1.2.11.3.11 this is $n \int_0^\infty e^{-nv}\, \frac{du}{dv}\, dv$. With $w = \sqrt{2v}$ and $dv = w\, dw$ the derivative is $\frac{du}{dv} = \frac1w\frac{du}{dw} = \sum_k k c_k w^{k-2} = \sum_k k c_k (2v)^{(k-2)/2}$. The function $du/dv = 1 + 1/u$ is bounded for $v \ge r$. The second claim of Lemma C1.1.2.11.3.15 with $s = n$ and the terms $k = 1, \ldots, m-1$ gives $\sum_{k=1}^{m-1} k c_k\, 2^{(k-2)/2}\, \Gamma(k/2)\, n^{1 - k/2} + O(n^{1 - m/2})$. Since $2^{(k-2)/2} n^{1-k/2} = (n/2)^{1-k/2}$, this is the claim. For $k = 1$ the term is $\sqrt{\pi n/2}$, and for $k = 2$ it is $\frac23$. For $n = 10$ the five terms $k = 1, \ldots, 5$ give $4.660196$, and $1 + Q(10) = 4.660216$.

### Lean

The Lean code of tamnd/taocp-lean at main has no declaration for Section 1.2.11.3. The Node lines say `not yet stated` for all items. Mathlib has these related results.

- `Real.Gamma` with `Real.Gamma_eq_integral`, `Real.Gamma_add_one` and `Real.Gamma_nat_eq_factorial`. These give $\Gamma(a) = \int_0^\infty e^{-t} t^{a-1}\, dt$, $\Gamma(a+1) = a\,\Gamma(a)$ and $\Gamma(n+1) = n!$. They are the facts about the complete gamma function that Definition C1.1.2.11.3.6 and Theorem C1.1.2.11.3.14 use.
- `Real.GammaIntegral_convergent`, which says that the integral of $e^{-t} t^{a-1}$ over $(0, \infty)$ converges for $a > 0$.
- `Stirling.tendsto_stirlingSeq_sqrt_pi`, the leading term of Stirling's formula, which fixes the size $\sqrt{2\pi n}$ of $n!\, e^n/n^n$.

Mathlib has no incomplete gamma function. A statement of Theorem A needs the definition $\gamma(a, x) = \int_0^x e^{-t} t^{a-1}\, dt$ as an interval integral, the $O$ notation of `TAOCP.BigOWith`, and the series of Lemma C1.1.2.11.3.13 as a statement about analytic functions. Watson's lemma is also not in Mathlib.

### Notes and history

The three sums have a long history. Ramanujan stated results equivalent to Theorem C1.1.2.11.3.22 for $Q$ and $R$ in the Journal of the Indian Mathematical Society in 1911 and 1912. His series for $\frac12\, n!\, e^n/n^n - Q(n)$ is $\frac13 + \frac4{135 n} - \frac{8}{2835 n^2} - \cdots$, which is the series for $\frac12(R - Q)$, since $\frac12\, n!\, e^n/n^n - Q(n) = \frac12\bigl(R(n) - Q(n)\bigr)$ by Theorem C1.1.2.11.3.4. The first two terms agree with Theorem C1.1.2.11.3.22. The third term $-\frac{8}{2835 n^2}$ is confirmed by exact computation at $n = 100$ and $n = 1000$. The method of this section, which splits the Gamma integral at its peak, is a longer path than needed. The substitution $t = x + u\sqrt{2x}$ gives the integral $I_1$ directly as a sum of Gaussian moments. Exercise 20 gives a shorter route for $Q$ through Watson's lemma.

The expansion of $\gamma(x+1, x+y)/\Gamma(x+1)$ was extended to complex arguments by Tricomi, in the Mathematische Zeitschrift in 1950. Exercise 8 gives his real result for the middle integral.

Three different methods appear in this section: the incomplete gamma function for $R$ and $Q$, the series inversion of Lemma C1.1.2.11.3.13 with Watson's lemma, and Euler's formula for $P$. Exercise 14 gives a fourth method that treats all three sums in one scheme.

The project has no errata of Section 1.2.11.3 to report.
