---
title: The gamma function
follows: "1.2.5"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.6, dBr81:3.7, GrKn90:2.3]
requires: [P2, P3, P5.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The gamma function

### Statement

The factorial is defined on the integers, but Stirling's formula needs to differentiate it, integrate it and evaluate it between the integers. The cure is a function of a real variable that equals $(n-1)!$ at $n$ and obeys the same recurrence. Such functions are plentiful, since any values between the integers can be joined smoothly, so the question is which one is right. The integral below is the answer, and Theorem P5.4.10 says why no other choice with a reasonable shape exists.

**Definition P5.4.1 (the gamma function).** For $x > 0$ let $\Gamma(x) = \displaystyle\int_0^\infty t^{x-1} e^{-t}\,dt$.

Node: none · Lean: `Real.Gamma`, from Mathlib

The integral converges, and the two ends of the range need different arguments. Near $t = 0$ the integrand is at most $t^{x-1}$, whose integral over $(0, 1]$ is $1/x$. For $t \ge 1$ write $t^{x-1}e^{-t} = (t^{x-1}e^{-t/2})\,e^{-t/2}$; the first factor is bounded because $t^{x-1}e^{-t/2} \to 0$ as $t \to \infty$, so the integral over $[1, \infty)$ is at most a constant times $\int_1^\infty e^{-t/2}\,dt$.

**Example P5.4.2.** The first two values come straight from the definition: $\Gamma(1) = \int_0^\infty e^{-t}\,dt = 1$, and $\Gamma(2) = \int_0^\infty t e^{-t}\,dt = \bigl[-te^{-t}\bigr]_0^\infty + \int_0^\infty e^{-t}\,dt = 1$.

**Example P5.4.3.** Replacing $t$ by $at$ with $a > 0$ gives $\int_0^\infty t^{x-1}e^{-at}\,dt = \Gamma(x)/a^x$. For $x = 7$ and $a = 2$ this is $\Gamma(7)/2^7 = 720/128 = 5.625$, and numerical integration of $t^6 e^{-2t}$ gives $5.625$ as well.

The integration by parts in the second example works for every $x$, and it is the whole story.

**Theorem P5.4.4 (the functional equation).** For $x > 0$, $\Gamma(x + 1) = x\,\Gamma(x)$. Hence $\Gamma(n + 1) = n!$ for every integer $n \ge 0$.

Node: none · Lean: `Real.Gamma_add_one`, `Real.Gamma_nat_eq_factorial`, from Mathlib

**Example P5.4.5.** The equation reduces $\Gamma$ at a half integer to $\Gamma(\frac12) = \sqrt\pi$ (Theorem P5.4.19 below): $\Gamma(\tfrac72) = \frac52\cdot\frac32\cdot\frac12\,\Gamma(\tfrac12) = \frac{15}{8}\sqrt\pi = 3.3233510$. So $\Gamma$ at half integers is a rational multiple of $\sqrt\pi$, and the values $\Gamma(\tfrac32) = 0.8862269$ and $\Gamma(\tfrac52) = 1.3293404$ continue the sequence $\Gamma(1) = \Gamma(2) = 1$, $\Gamma(3) = 2$ smoothly, with a dip below $1$ between $1$ and $2$.

**Example P5.4.6.** The functional equation also runs backwards. Since $\Gamma(x) = \Gamma(x+1)/x$ and $\Gamma(1) = 1$, the value $\Gamma(0.1) = \Gamma(1.1)/0.1$ is large, $9.5135077$, and $\Gamma(x) \sim 1/x$ as $x \to 0^+$.

The recurrence does not determine $\Gamma$: if $f$ satisfies it, so does $f(x)(1 + \sin 2\pi x)$. Wiggles of this kind are ruled out by a convexity property, which $\Gamma$ has.

**Lemma P5.4.7 (log-convexity).** The function $\ln\Gamma$ is convex on $(0, \infty)$: for $x, y > 0$ and $0 < \lambda < 1$, $\Gamma(\lambda x + (1-\lambda) y) \le \Gamma(x)^\lambda\,\Gamma(y)^{1-\lambda}$.

Node: none · Lean: `Real.convexOn_log_Gamma`, from Mathlib

**Example P5.4.8.** With $x = 1$, $y = 2$, $\lambda = \frac12$ the lemma says $\Gamma(\frac32) \le \sqrt{\Gamma(1)\Gamma(2)} = 1$, which is true since $\Gamma(\frac32) = 0.886$. With $x = 2$, $y = 4$: $\Gamma(3) = 2 \le \sqrt{1\cdot 6} = 2.449$.

**Example P5.4.9.** The lemma is a real restriction, because a function can satisfy the recurrence and still fail it. The function $f(x) = \Gamma(x)(1 + \frac12\sin 2\pi x)$ has $f(1) = 1$ and $f(x+1) = xf(x)$, but it is not log-convex: $f(\frac32) = \Gamma(\frac32)\cdot 1 = 0.886$ while $f(\frac54) = \Gamma(\frac54)\cdot\frac32 = 1.3596$ and $f(\frac74) = \Gamma(\frac74)\cdot\frac12 = 0.4595$, and $\ln f(\frac32) = -0.121$ exceeds $\frac12(\ln f(\frac54) + \ln f(\frac74)) = \frac12(0.3068 - 0.7777) = -0.2354$. This $f$ is not $\Gamma$, since $\Gamma(\frac54) = 0.9064$, and the next theorem shows that log-convexity is what separates the two.

**Theorem P5.4.10 (Bohr and Mollerup; Gauss's limit formula).** Let $f : (0, \infty) \to (0, \infty)$ satisfy $f(1) = 1$, $f(x+1) = xf(x)$ and let $\ln f$ be convex. Then for every $x > 0$
$$f(x) = \lim_{n \to \infty} P_n(x), \qquad P_n(x) = \frac{n!\,n^x}{x(x+1)\cdots(x+n)}.$$
In particular $f = \Gamma$, so $\Gamma$ is the only such function, and $\Gamma(x) = \lim_{n\to\infty} P_n(x)$ for all $x > 0$.

Node: none · Lean: `Real.eq_Gamma_of_log_convex`, `Real.GammaSeq_tendsto_Gamma`, from Mathlib

**Example P5.4.11.** For $x = \frac12$ the sequence $P_n(\frac12)$ is $1.70928$ for $n = 10$, $1.76584$ for $n = 100$ and $1.77179$ for $n = 1000$, against $\sqrt\pi = 1.77245$. The errors $-0.0632$, $-0.00661$ and $-0.000664$ shrink like $c/n$ with $c \approx -0.66$, so the limit formula is correct but slow.

**Example P5.4.12.** For $x = 1$ and $x = 2$ the products telescope and the limit can be seen exactly: $P_n(1) = n!\,n/(n+1)! = n/(n+1) \to 1 = \Gamma(1)$, and $P_n(2) = n!\,n^2/\bigl(2\cdot3\cdots(n+2)\bigr) = n^2/((n+1)(n+2)) \to 1 = \Gamma(2)$.

Rewriting $n^x$ as a telescoping product turns the limit into the product of Euler.

**Corollary P5.4.13 (the Euler product).** For $x > 0$, $\displaystyle\Gamma(x) = \frac1x\prod_{k=1}^{\infty}\frac{(1 + 1/k)^x}{1 + x/k}$.

Node: none · Lean: not yet stated

**Example P5.4.14.** For $x = 1$ the factor of index $k$ is $\frac{1 + 1/k}{1 + 1/k} = 1$ and the product is $1$. For $x = 2$ it is $\frac{(1 + 1/k)^2}{(k+2)/k} = \frac{(k+1)^2}{k(k+2)}$, and the partial product to $k = n$ is $\frac{2(n+1)}{n+2}$, so $\Gamma(2) = \frac12\cdot 2 = 1$.

**Example P5.4.15.** For $x = \frac12$ the first three factors, $\frac{\sqrt{2}}{1.5}$, $\frac{\sqrt{1.5}}{1.25}$ and $\frac{\sqrt{4/3}}{7/6}$, that is $0.9428$, $0.9798$ and $0.9897$, approach $1$ quickly. The product of all of them is $\sqrt\pi/2 = 0.8862$, since $\frac1x = 2$.

The integrals $\int_0^1 t^{x-1}(1-t)^{y-1}dt$ turn up as often as $\Gamma$ itself, and they reduce to it.

**Theorem P5.4.16 (the Beta integral).** For $x, y > 0$ let $B(x, y) = \displaystyle\int_0^1 t^{x-1}(1-t)^{y-1}\,dt$. Then $B(x, y) = \dfrac{\Gamma(x)\Gamma(y)}{\Gamma(x+y)}$. Also $B(x, y) = \displaystyle\int_0^\infty \frac{u^{x-1}}{(1+u)^{x+y}}\,du$.

Node: none · Lean: `Complex.Gamma_mul_Gamma_eq_betaIntegral`, from Mathlib

**Example P5.4.17.** $B(2, 3) = \int_0^1 t(1-t)^2\,dt = \frac12 - \frac23 + \frac14 = \frac1{12}$, and $\Gamma(2)\Gamma(3)/\Gamma(5) = \frac{1\cdot 2}{24} = \frac1{12}$.

**Example P5.4.18.** The case $x = y = \frac12$ gives $B(\frac12, \frac12) = \int_0^1 \frac{dt}{\sqrt{t(1-t)}}$, and the value of this integral is the number that the next theorem needs.

**Theorem P5.4.19 (the value at one half).** $\Gamma(\frac12) = \sqrt\pi$.

Node: none · Lean: `Real.Gamma_one_half_eq`, from Mathlib

**Example P5.4.20.** The value gives the Gaussian integral: $\int_0^\infty e^{-s^2}\,ds = \frac12\Gamma(\frac12) = \frac{\sqrt\pi}{2} = 0.8862269$ (substitute $t = s^2$). And $\Gamma(\frac52) = \frac34\sqrt\pi = 1.3293404$.

**Example P5.4.21.** The volume of the unit ball in $\mathbb R^3$ is $\pi^{3/2}/\Gamma(\frac52) = \pi^{3/2}\cdot\frac{4}{3\sqrt\pi} = \frac{4\pi}{3}$, as it should be. The same formula $\pi^{n/2}/\Gamma(\frac n2 + 1)$ gives $\pi$ for $n = 2$ and $5.2637890$ for $n = 5$.

The second form of the Beta integral, with $y = 1 - x$, relates the values of $\Gamma$ at $x$ and at $1-x$.

**Theorem P5.4.22 (the reflection formula).** For $0 < x < 1$, $\Gamma(x)\,\Gamma(1-x) = \dfrac{\pi}{\sin \pi x}$.

Node: none · Lean: `Real.Gamma_mul_Gamma_one_sub`, from Mathlib

**Example P5.4.23.** At $x = \frac12$ both sides give $\pi$, since $\Gamma(\frac12)^2 = \pi$. At $x = \frac14$, $\Gamma(\frac14)\Gamma(\frac34) = \pi\sqrt2 = 4.4428829$.

**Example P5.4.24.** At $x = \frac13$, $\Gamma(\frac13)\Gamma(\frac23) = 2.6789385 \cdot 1.3541179 = 3.6275987 = \frac{2\pi}{\sqrt3}$. The formula gives one of the two values once the other is known, but not either by itself.

So far $\Gamma(x)$ and $\Gamma(1-x)$ are both defined only for $0 < x < 1$. The functional equation, run backwards, removes the restriction by continuing $\Gamma$ to negative arguments.

**Definition P5.4.25 (continuation to negative arguments).** For real $x \notin \{0, -1, -2, \dots\}$ choose an integer $n \ge 0$ with $x + n > 0$ and put $\Gamma(x) = \dfrac{\Gamma(x+n)}{x(x+1)\cdots(x+n-1)}$.

The exclusion is needed because at $0, -1, -2, \dots$ one factor of the denominator vanishes. The right side does not depend on $n$: if $x + n > 0$ then $\Gamma(x+n+1) = (x+n)\Gamma(x+n)$ turns the expression for $n+1$ into the one for $n$. The functional equation $\Gamma(x+1) = x\Gamma(x)$ then holds for every real $x \notin \{0, -1, \dots\}$.

**Example P5.4.26.** $\Gamma(-\frac12) = \Gamma(\frac12)/(-\frac12) = -2\sqrt\pi = -3.5449077$, negative because there is one negative factor in the denominator.

**Example P5.4.27.** $\Gamma(-\frac32) = \Gamma(\frac12)/\bigl((-\frac32)(-\frac12)\bigr) = \frac43\sqrt\pi = 2.3632718$. The sign alternates between consecutive intervals $(-n-1, -n)$.

**Theorem P5.4.28 (reflection for all non-integers; duplication).** The reflection formula $\Gamma(x)\Gamma(1-x) = \pi/\sin\pi x$ holds for every real $x \notin \mathbb Z$. For $x > 0$,
$$\Gamma(x)\,\Gamma\bigl(x + \tfrac12\bigr) = 2^{1-2x}\sqrt\pi\;\Gamma(2x).$$

Node: none · Lean: `Real.Gamma_mul_Gamma_one_sub`, `Real.Gamma_mul_Gamma_add_half`, from Mathlib

**Example P5.4.29.** At $x = -\frac12$, outside $(0, 1)$: $\Gamma(-\frac12)\Gamma(\frac32) = -2\sqrt\pi\cdot\frac{\sqrt\pi}{2} = -\pi$, and $\pi/\sin(-\frac\pi2) = -\pi$.

**Example P5.4.30.** Duplication at $x = 3$: $\Gamma(3)\Gamma(\frac72) = 2\cdot\frac{15\sqrt\pi}{8} = \frac{15\sqrt\pi}{4}$, and $2^{-5}\sqrt\pi\,\Gamma(6) = \frac{120}{32}\sqrt\pi = \frac{15\sqrt\pi}{4}$.

### Proof

The proofs of the first three results are short; the real work is in the limit formula and in the reflection formula.

The functional equation is one integration by parts, with care over the boundary term.

*Proof.* For $0 < \varepsilon < A$ integrate by parts with $u = t^x$ and $dv = e^{-t}dt$:
$$\int_\varepsilon^A t^x e^{-t}\,dt = \bigl[-t^x e^{-t}\bigr]_\varepsilon^A + x\int_\varepsilon^A t^{x-1}e^{-t}\,dt.$$
As $\varepsilon \to 0$ and $A \to \infty$, the boundary term tends to $0$, because $x > 0$ and $t^xe^{-t} \to 0$ at $\infty$. (For $x = 0$ the term would tend to $1$, which is why the equation starts at $x > 0$.) The integrals tend to $\Gamma(x+1)$ and $\Gamma(x)$. So $\Gamma(x+1) = x\Gamma(x)$. With $\Gamma(1) = 1$, induction on $n$ gives $\Gamma(n+1) = n\Gamma(n) = n\cdot(n-1)! = n!$. $\square$

Log-convexity is Hölder's inequality: the integrand of $\Gamma$ at a weighted mean of $x$ and $y$ is a weighted geometric mean of the two integrands.

*Proof.* Put $p = 1/\lambda$ and $q = 1/(1-\lambda)$, so $1/p + 1/q = 1$. Write the integrand of $\Gamma(\lambda x + (1-\lambda)y)$ as a product of two factors,
$$t^{\lambda x + (1-\lambda) y - 1}e^{-t} = \bigl(t^{x-1}e^{-t}\bigr)^{\lambda}\bigl(t^{y-1}e^{-t}\bigr)^{1-\lambda}.$$
Hölder's inequality $\int gh \le (\int g^p)^{1/p}(\int h^q)^{1/q}$, applied to $g = (t^{x-1}e^{-t})^\lambda$ and $h = (t^{y-1}e^{-t})^{1-\lambda}$, gives $\Gamma(\lambda x + (1-\lambda)y) \le \Gamma(x)^\lambda\Gamma(y)^{1-\lambda}$. Taking logarithms, $\ln\Gamma$ is convex. $\square$

The proof of the limit formula squeezes $f(x)$ between two expressions that differ by a factor near $1$. Convexity supplies the squeeze, through chords at the integer spacings $n-1$, $n$, $n+1$, and the recurrence turns it into the product $P_{n-1}(x)$.

*Proof.* Put $g = \ln f$, convex. The slope $\bigl(g(b) - g(a)\bigr)/(b - a)$ of a chord of a convex function does not decrease when $a$ or $b$ increases. Fix $0 < x \le 1$ and an integer $n \ge 2$, and compare the chords from $n-1$ to $n$, from $n$ to $n+x$ and from $n$ to $n+1$. From $f(n) = (n-1)f(n-1)$ the first has slope $\ln(n-1)$ and the last has slope $\ln n$. So
$$\ln(n-1) \le \frac{g(n+x) - g(n)}{x} \le \ln n, \qquad\text{that is}\qquad (n-1)^x f(n) \le f(n+x) \le n^x f(n).$$
Next apply the recurrence $n$ times: $f(n+x) = (x+n-1)(x+n-2)\cdots x\,f(x)$, and $f(n) = (n-1)!$. Then
$$\frac{(n-1)^x\,(n-1)!}{x(x+1)\cdots(x+n-1)} \le f(x) \le \frac{n^x\,(n-1)!}{x(x+1)\cdots(x+n-1)}.$$
The left side is $P_{n-1}(x)$, and the right side is $P_{n-1}(x)\,\bigl(n/(n-1)\bigr)^x$. The factor $(n/(n-1))^x \to 1$, so $f(x) = \lim P_{n-1}(x)$ for $0 < x \le 1$.

Finally pass to larger $x$. Use $P_n(x+1) = x\,P_n(x)\cdot\frac{n}{n+x+1}$, which is checked by cancelling common factors in the definition. If $f(x) = \lim P_n(x)$, then $\lim P_n(x+1) = xf(x) = f(x+1)$. By induction the limit formula holds for all $x > 0$.

The function $\Gamma$ itself satisfies the three hypotheses (Definition P5.4.1, the functional equation, the lemma), so $\Gamma(x) = \lim P_n(x)$ as well. Hence $f = \Gamma$. $\square$

The product of Euler is the same limit with $n^x$ written as a product.

*Proof.* Write $x(x+1)\cdots(x+n) = x\,n!\,\prod_{k=1}^n(1 + x/k)$, so $P_n(x) = n^x\big/\bigl(x\prod_{k=1}^n(1 + x/k)\bigr)$. The product $\prod_{k=1}^{n-1}(1 + 1/k) = \prod_{k=1}^{n-1}\frac{k+1}{k} = n$ telescopes, so $n^x = \prod_{k=1}^{n-1}(1+1/k)^x$. Hence
$$P_n(x) = \frac{1}{x}\prod_{k=1}^{n-1}\frac{(1+1/k)^x}{1 + x/k}\cdot\frac{1}{1 + x/n},$$
and the last factor tends to $1$. Let $n \to \infty$ and use Theorem P5.4.10. $\square$

For the Beta integral, multiply two gamma integrals and change variables from $(s, t)$ to (sum, proportion); the product separates into a gamma integral and a Beta integral.

*Proof.* By the definition and positivity of the integrands (Tonelli's theorem), $\Gamma(x)\Gamma(y) = \iint_{s, t > 0} s^{x-1}t^{y-1}e^{-s-t}\,ds\,dt$. Substitute $s = uv$, $t = u(1-v)$ with $u \in (0, \infty)$ and $v \in (0, 1)$. This is a bijection onto the quadrant, and its Jacobian is $\bigl|\det\begin{pmatrix} v & u \\ 1-v & -u\end{pmatrix}\bigr| = u$. So
$$\Gamma(x)\Gamma(y) = \int_0^\infty\!\!\int_0^1 u^{x-1}v^{x-1}u^{y-1}(1-v)^{y-1}e^{-u}\,u\,dv\,du = \int_0^\infty u^{x+y-1}e^{-u}\,du\int_0^1 v^{x-1}(1-v)^{y-1}\,dv,$$
that is $\Gamma(x)\Gamma(y) = \Gamma(x+y)B(x, y)$. For the second form substitute $t = u/(1+u)$, so $1 - t = 1/(1+u)$ and $dt = du/(1+u)^2$; the integrand becomes $u^{x-1}(1+u)^{-(x-1)-(y-1)-2} = u^{x-1}(1+u)^{-x-y}$. $\square$

At $x = y = \frac12$ the Beta integral is an arcsine integral that a trigonometric substitution evaluates.

*Proof.* Put $x = y = \frac12$ in the Beta integral: $\Gamma(\frac12)^2 = \Gamma(1)B(\frac12, \frac12)$. In $B(\frac12, \frac12) = \int_0^1 dt/\sqrt{t(1-t)}$ substitute $t = \sin^2\theta$, $dt = 2\sin\theta\cos\theta\,d\theta$, and $\sqrt{t(1-t)} = \sin\theta\cos\theta$ on $0 < \theta < \frac\pi2$. The integral is $\int_0^{\pi/2}2\,d\theta = \pi$. Since $\Gamma(\frac12) > 0$, $\Gamma(\frac12) = \sqrt\pi$. $\square$

The reflection formula needs a partial fraction series for $1/\sin\pi x$, which comes from a Fourier series, the tool of Section 3.1; the integral $\int_0^\infty u^{x-1}/(1+u)\,du$ is then expanded to meet it.

*Proof.* Step 1, a series for $\pi/\sin\pi x$. For $0 < a < 1$ expand $\cos ax$ on $[-\pi, \pi]$. Its Fourier coefficients are $\frac1\pi\int_{-\pi}^{\pi}\cos ax\cos kx\,dx$, and the product-to-sum formula gives
$$\frac1\pi\int_{-\pi}^{\pi}\cos ax\cos kx\,dx = \frac1\pi\Bigl[\frac{\sin(a+k)\pi}{a+k} + \frac{\sin(a-k)\pi}{a-k}\Bigr] = \frac{(-1)^k\sin\pi a}{\pi}\cdot\frac{2a}{a^2 - k^2},$$
since $\sin(a \pm k)\pi = (-1)^k\sin\pi a$; for $k = 0$ the constant term is $\frac{\sin \pi a}{\pi a}$. The periodic extension of $\cos ax$ is continuous, because $\cos a\pi = \cos(-a\pi)$, and the coefficients are $O(1/k^2)$, hence absolutely summable. As in the proof of Theorem P5.3.13, the Fourier series converges to the function everywhere. At $x = 0$ the value is $1$, so
$$\frac{\pi}{\sin\pi a} = \frac1a + \sum_{k \ge 1}(-1)^k\,\frac{2a}{a^2 - k^2}.\tag{1}$$

Step 2, the integral. The second form of the Beta integral with $y = 1 - x$ gives $\Gamma(x)\Gamma(1-x) = B(x, 1-x) = \int_0^\infty \frac{u^{x-1}}{1+u}\,du$, since $\Gamma(1) = 1$. Split at $u = 1$ and put $u = 1/v$ on $[1, \infty)$: $\int_1^\infty\frac{u^{x-1}}{1+u}du = \int_0^1\frac{v^{-x}}{1+v}\,dv$. Now expand $\frac1{1+u} = \sum_{k \ge 0}(-u)^k$ for $0 < u < 1$. The partial sums are bounded by $1$ in absolute value, so dominated convergence (the dominating function is $u^{x-1}$ and $u^{-x}$, integrable on $(0, 1)$) allows termwise integration:
$$\int_0^1\frac{u^{x-1}}{1+u}du + \int_0^1\frac{u^{-x}}{1+u}du = \sum_{k\ge0}\frac{(-1)^k}{k + x} + \sum_{k\ge0}\frac{(-1)^k}{k + 1 - x}.$$
Reindex the second sum by $k \to k - 1$: it is $-\sum_{k \ge 1}(-1)^k/(k - x)$. The total is $\frac1x + \sum_{k\ge1}(-1)^k\bigl(\frac{1}{k+x} - \frac1{k-x}\bigr) = \frac1x + \sum_{k\ge1}(-1)^k\frac{2x}{x^2 - k^2}$, which is (1) with $a = x$. $\square$

Extending reflection to all non-integers means stepping by $1$.

*Proof.* Suppose $\Gamma(x)\Gamma(1-x) = \pi/\sin\pi x$ holds for some non-integer $x$. By the functional equation $\Gamma(x-1) = \Gamma(x)/(x-1)$ and $\Gamma(2-x) = (1-x)\Gamma(1-x)$, so $\Gamma(x-1)\Gamma(2-x) = -\Gamma(x)\Gamma(1-x) = -\pi/\sin\pi x = \pi/\sin\pi(x-1)$. Hence the formula passes from $x$ to $x - 1$, and likewise from $x$ to $x+1$ (the same computation read backwards). Every non-integer is reached from $(0, 1)$ by such steps. $\square$

Duplication is a Beta integral again: the symmetry of $B(x, x)$ about $t = \frac12$ lets a substitution turn it into $B(x, \frac12)$.

*Proof.* The integral $B(x, x) = \int_0^1(t(1-t))^{x-1}dt$ is symmetric about $t = \frac12$, so it equals $2\int_0^{1/2}(t(1-t))^{x-1}dt$. On $[0, \frac12]$ substitute $s = 4t(1-t)$, which increases from $0$ to $1$, with $ds = 4(1-2t)\,dt = 4\sqrt{1-s}\,dt$ (since $(1-2t)^2 = 1 - s$) and $t(1-t) = s/4$. Then
$$B(x, x) = 2\int_0^1\Bigl(\frac s4\Bigr)^{x-1}\frac{ds}{4\sqrt{1-s}} = 2^{1-2x}B\bigl(x, \tfrac12\bigr).$$
By Theorem P5.4.16 this reads $\dfrac{\Gamma(x)^2}{\Gamma(2x)} = 2^{1-2x}\dfrac{\Gamma(x)\Gamma(\frac12)}{\Gamma(x+\frac12)}$. Cancel $\Gamma(x)$, cross-multiply and use $\Gamma(\frac12) = \sqrt\pi$. $\square$

### Examples

**Example P5.4.31 (a Beta integral for a trigonometric integral).** The substitution $t = \sin^2\theta$ turns $B(x, y)$ into $2\int_0^{\pi/2}\sin^{2x-1}\theta\cos^{2y-1}\theta\,d\theta$. With $x = \frac72$ and $y = \frac12$ this gives $\int_0^{\pi/2}\sin^6\theta\,d\theta = \frac12 B(\frac72, \frac12) = \frac{\Gamma(\frac72)\Gamma(\frac12)}{2\,\Gamma(4)} = \frac{\frac{15}{8}\pi}{12} = \frac{5\pi}{32} = 0.4908739$, and numerical integration agrees.

**Example P5.4.32 (a value at one sixth).** Duplication at $x = \frac16$ gives $\Gamma(\frac16)\Gamma(\frac23) = 2^{2/3}\sqrt\pi\,\Gamma(\frac13)$, so $\Gamma(\frac16) = 2^{2/3}\sqrt\pi\,\Gamma(\frac13)/\Gamma(\frac23) = 5.5663160$. The same value comes from $\Gamma(\frac16)\Gamma(\frac56) = 2\pi$ and $\Gamma(\frac56) = 1.1287870$.

**Example P5.4.33 (the tripling of the argument).** Theorem P5.4.10 yields a new functional equation with no integral. The function $F(x) = 3^x\,\Gamma(\frac x3)\Gamma(\frac{x+1}{3})\Gamma(\frac{x+2}{3})$ satisfies $F(x+1) = xF(x)$, because the three arguments shift to $\frac{x+1}3, \frac{x+2}3, \frac{x+3}3$ and $\Gamma(\frac{x+3}3) = \frac x3\Gamma(\frac x3)$ while $3^{x+1} = 3\cdot3^x$. It is log-convex as a product of log-convex functions. By Theorem P5.4.10, $F(x) = F(1)\,\Gamma(x)$, and $F(1) = 3\,\Gamma(\frac13)\Gamma(\frac23)\Gamma(1) = 2\pi\sqrt3$. So $\Gamma(\frac x3)\Gamma(\frac{x+1}3)\Gamma(\frac{x+2}3) = 2\pi\sqrt3\,3^{-x}\Gamma(x)$. At $x = 2.5$ both sides equal $0.9280547$.

### Exercises

Exercises 1 to 3 evaluate integrals with the definition and the Beta integral, and Exercise 4 asks where $\Gamma$ turns. Exercise 6 is the best test of the proof of Theorem P5.4.10, since it isolates the one fact that convexity supplies. Exercises 7 to 9 lead further, to the Weierstrass product, the volume of a ball and a second proof of duplication, and Exercise 10 is a Beta integral in disguise.

1. [10] Find $\Gamma(\frac{11}2)$ and $\Gamma(-\frac72)$ in terms of $\sqrt\pi$.
2. [M20] Show that $\int_0^\infty e^{-t^k}dt = \Gamma(1 + \frac1k)$ for $k > 0$, and find the value for $k = 4$ to seven digits.
3. [M22] Show that $\int_0^{\pi/2}\sin^a\theta\cos^b\theta\,d\theta = \frac12B(\frac{a+1}2, \frac{b+1}2)$ for $a, b > -1$. Deduce that $\int_0^{\pi/2}\sin^{2n}\theta\,d\theta = \frac\pi2\binom{2n}{n}4^{-n}$.
4. [M24] Show that there is a point $x_0 \in (1, 2)$ such that $\Gamma$ decreases on $(0, x_0]$ and increases on $[x_0, \infty)$. Find $x_0$ to four digits and $\Gamma(x_0)$.
5. [M22] Prove from Theorem P5.4.10 that $\Gamma(\frac12)^2 = \lim_{n\to\infty}\dfrac{4^{n+1}(n!)^2\,n}{((2n+1)!!)^2}$, with $(2n+1)!! = 1\cdot3\cdots(2n+1)$, and evaluate the expression for $n = 100$.
6. [M24] The proof of Theorem P5.4.10 uses convexity only to show that $f(n+x)/(n^xf(n)) \to 1$ for $0 < x \le 1$. Prove that $\Gamma$ is the only positive function on $(0, \infty)$ with $f(1) = 1$, $f(x+1) = xf(x)$ and this property, and show that the function of Example P5.4.9 does not have it.
7. [M28] Let $\gamma$ be Euler's constant (Definition P5.3.35). Show that $\dfrac1{\Gamma(x)} = x\,e^{\gamma x}\prod_{k\ge1}\bigl(1 + \frac xk\bigr)e^{-x/k}$, and check the value at $x = \frac12$.
8. [M25] The ball of radius $1$ in $\mathbb R^n$ has volume $V_n = \pi^{n/2}/\Gamma(\frac n2+1)$. Prove this by computing $\int_{\mathbb R^n}e^{-|\mathbf x|^2}d\mathbf x$ in two ways, and find $V_{10}$.
9. [M30] Derive the duplication formula from the limit formula of Theorem P5.4.10 by computing $P_{2n+1}(2x)$ in terms of $P_n(x)$ and $P_n(x + \frac12)$.
10. [M26] For which real $c$ is $\int_0^\infty t^{x-1}(1 + t)^{-c}\,dt$ finite? Evaluate it as a ratio of gamma values, and compute it for $x = 2$, $c = 5$.

### Lean

Mathlib proves almost all of this section: the recurrence, the log-convexity, the theorem of Bohr and Mollerup, Gauss's limit formula, the Beta relation (for complex arguments), the value at one half, and the reflection and duplication formulas. Its proof of the Bohr and Mollerup theorem goes through the same squeeze as the proof above, in logarithmic form. The Euler product in the form above and the tripling formula have no Lean statement. Mathlib defines $\Gamma$ on all reals and gives it the value $0$ at the non-positive integers, so its reflection formula is stated for every real argument, with the convention that division by zero gives $0$; at the non-integers its $\Gamma$ is the continuation of Definition P5.4.25.

The project restates the results that TAOCP 1.2.5 uses, each derived from the Mathlib theorem: `TAOCP.S1_2_5.eq14` is the recurrence, `TAOCP.S1_2_5.eq15` the limit formula and `TAOCP.S1_2_5.eq16` the reflection formula.

### Notes and history

Euler found the integral and the product for the factorial of a non-integer in 1729 and 1730, and Legendre gave $\Gamma$ its name and its symbol. Gauss gave the limit formula, and Weierstrass built his theory of entire functions on the reciprocal product of Exercise 7. The reflection formula is due to Euler and the duplication formula to Legendre. The characterization by log-convexity is the theorem of Bohr and Mollerup of 1922. It is the quickest route from the recurrence to the other properties, and the tripling example shows how a new functional equation follows from it without any integral.
