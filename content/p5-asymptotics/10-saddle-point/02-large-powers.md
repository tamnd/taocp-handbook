---
title: Large powers and the Hayman conditions
follows: "1.2.5"
sources: [Knu97, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.4, dBr81:6, GrKn90:3]
requires: [P2, P3, P5.4, P5.7, P5.10]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Large powers and the Hayman conditions

### Statement

The Gaussian estimate of Section 10.1 comes with three conditions that have to be checked for each function, and checking them took a paragraph even for $e^z$. A whole family of counts needs no new check at all: the coefficients $[z^n]f(z)^n$ of a large power. The binomial coefficient $\binom{2n}n=[z^n](1+z)^{2n}$ is one, and so is the number of lattice paths of $n$ steps in $\{-1,0,1\}$ that come back to the start, which is $[z^n](1+z+z^2)^n$. In a large power the saddle radius does not move with $n$, because $a_{f^n}(r)=n\,a_f(r)$, and so the saddle radius of $f^n$ for $n$ is the root of $a_f(r)=1$. A fixed circle and a fixed function leave only one thing to check, and that is whether the circle has a second peak.

The second peak is the one that $e^{z^2}$ showed: if $f(z)=g(z^2)$, the circle has two equal maxima, at $z=\pm r$. Only this can go wrong, and it goes wrong exactly when all exponents of $f$ share a divisor.

**Lemma P5.10.8 (aperiodicity).** Let $f(z)=\sum f_kz^k$ have $f_k\ge0$ and $f_0>0$, let the greatest common divisor of the exponents $k$ with $f_k>0$ be $1$, and let $0<r<R$. Then $|f(re^{i\theta})|<f(r)$ for $0<|\theta|\le\pi$.

Node: none · Lean: not yet stated

For $f=(1+z)^2$ the exponents are $0,1,2$ with gcd $1$, and $|1+re^{i\theta}|^2<(1+r)^2$ for $\theta\ne0$ is the triangle inequality with equality only for $\theta=0$. For $f=1+z^2$ the exponents are $0,2$, the gcd is $2$, and $|f(re^{i\pi})|=1+r^2=f(r)$, so the conclusion fails at $\theta=\pi$.

Now the large power itself.

**Theorem P5.10.9 (large powers).** Let $f(z)=\sum f_kz^k$ have $f_k\ge0$, $f_0>0$, radius of convergence $R$ and exponents with greatest common divisor $1$. Suppose there is $\zeta\in(0,R)$ with $\zeta f'(\zeta)=f(\zeta)$. Then $\zeta$ is the only such number, $b=\zeta^2f''(\zeta)/f(\zeta)$ is positive, and as $n\to\infty$
$$[z^n]f(z)^n=\frac{1}{\sqrt{2\pi nb}}\Bigl(\frac{f(\zeta)}{\zeta}\Bigr)^n\bigl(1+o(1)\bigr).$$

Node: none · Lean: not yet stated

The growth rate $f(\zeta)/\zeta$ is the minimum of $f(r)/r$ over $0<r<R$, since $\zeta$ is the saddle radius of $f$ for $n=1$, and the factor $n^{-1/2}$ comes from the Gaussian window. Take $f=(1+z)^2$. The equation $\zeta f'=f$ reads $2\zeta(1+\zeta)=(1+\zeta)^2$, so $\zeta=1$; then $f(\zeta)/\zeta=4$ and $b=\zeta^2f''/f=2/4=\frac12$. The theorem gives $\binom{2n}n\sim4^n/\sqrt{\pi n}$, which is the estimate of Chapter 4. The ratio of the exact value to the estimate is $0.98758$ at $n=10$ and $0.99875$ at $n=100$, close to $1-\frac1{8n}$, which is $0.98750$ and $0.99875$; Exercise 7 finds this correction from the integral.

For $f=1+z+z^2$ the equation $\zeta f'=f$ gives $\zeta+2\zeta^2=1+\zeta+\zeta^2$, so $\zeta=1$, $f(\zeta)=3$ and $b=2/3$. The central trinomial coefficient $[z^n](1+z+z^2)^n$ is $\sim3^n/\sqrt{4\pi n/3}$. At $n=10$ the coefficient is $8953$ and the estimate is $9123.6$, and at $n=100$ the ratio is $0.998125=1-\frac3{16n}$. For $f=1/(1-z)$ one finds $\zeta=\frac12$, $f(\zeta)/\zeta=4$ and $b=2$, so $[z^n](1-z)^{-n}=\binom{2n-1}n\sim4^n/\sqrt{4\pi n}$, half of the central binomial coefficient, as it should be.

The hypotheses are all used. If $f=1+z$, then $a(r)=\frac r{1+r}<1$ for every $r$, no $\zeta$ exists, and $[z^n](1+z)^n=1$ has no estimate of the form $c^n/\sqrt n$. If $f=1+z^2$, the exponents have the divisor $2$ and the estimate fails by the factor $2$. In this case $\zeta=1$, $f(\zeta)/\zeta=2$, $b=1$, and the formula gives $2^n/\sqrt{2\pi n}$; the true coefficient is $[z^n](1+z^2)^n=\binom n{n/2}$ for even $n$, which is twice that in the limit (the ratio is $1.9950$ at $n=100$), and $0$ for odd $n$.

For $f=e^z$ the equation gives $\zeta=1$, $f(\zeta)/\zeta=e$ and $b=1$, so $[z^n]e^{nz}=n^n/n!\sim e^n/\sqrt{2\pi n}$, and Stirling's formula appears a second time. In Section 10.1 the circle for $e^z$ had radius $n$; replacing $z$ by $nz$ shrinks it to the fixed radius $1$, and the growth of the radius has turned into the growth of the power.

The function $e^h$ with a polynomial or entire exponent $h$ does not fit this pattern, because the saddle radius moves. A second test covers these functions. It asks for three numbers computed from the coefficients of $h$, namely
$$B(r)=\sum_kk^2h_kr^k,\qquad M(r)=\sum_kk^3h_kr^k,\qquad D(r,\theta)=\sum_kh_kr^k(1-\cos k\theta).$$
Here $B$ is the variance of $e^h$, $M$ bounds the third derivative of the exponent along the circle, and $D$ is the depth by which $\ln|e^h|$ falls below its peak at the angle $\theta$.

**Lemma P5.10.10 (a test for $e^{h}$).** Let $h(z)=\sum h_kz^k$ be entire with $h_k\ge0$ and not constant, and let $r_n$ be the saddle radius of $e^h$ for $n$. Suppose that, as $r\to\infty$,
$$M(r)=o\bigl(B(r)^{5/4}\bigr)\qquad\text{and}\qquad\min_{B(r)^{-5/12}\le|\theta|\le\pi}D(r,\theta)-\tfrac12\ln B(r)\to\infty.$$
Then the three conditions of the Gaussian estimate hold for $F_n=e^h$ with $\theta_n=B(r_n)^{-5/12}$, and
$$[z^n]e^{h(z)}=\frac{e^{h(r_n)}}{r_n^{\,n}\sqrt{2\pi B(r_n)}}\bigl(1+o(1)\bigr).$$

Node: none · Lean: not yet stated

For $h=z$ one has $B=M=r$ and $D=r(1-\cos\theta)\ge\frac{2r\theta^2}{\pi^2}$, which at $\theta\ge r^{-5/12}$ is at least $\frac2{\pi^2}r^{1/6}$ and beats $\frac12\ln r$; the lemma gives Stirling's formula a third time. For $h=z^2$ the second hypothesis fails, because $D(r,\pi)=r^2(1-\cos2\pi)=0$, and again the periodic circle is the reason.

The exponents $5/4$ and $5/12$ have no meaning of their own. The window $\theta_n$ must satisfy $B\theta^2\to\infty$ and $M\theta^3\to0$, and $\theta=B^{-5/12}$ fits between them as soon as $M=o(B^{5/4})$, which holds for every function of this chapter.

Stirling's formula carries more than its leading term, and the saddle point integral carries the next term as well. The correction is an exercise in moments of the Gaussian.

**Example P5.10.11.** For $[z^n]e^z$ with $r=n$ the integral $\frac1{2\pi}\int e^{n(e^{i\theta}-1-i\theta)}d\theta$ is, near $\theta=0$,
$$e^{-n\theta^2/2}\Bigl(1-\frac{in\theta^3}6+\frac{n\theta^4}{24}-\frac{n^2\theta^6}{72}+\cdots\Bigr),$$
where the cubic term in the exponent has been expanded and its square contributes $\frac12(\frac{-in\theta^3}6)^2=-\frac{n^2\theta^6}{72}$. The Gaussian density with variance $1/n$ has the moments $\langle\theta^4\rangle=3/n^2$ and $\langle\theta^6\rangle=15/n^3$, and the odd terms integrate to $0$. The correction is therefore $\frac n{24}\cdot\frac3{n^2}-\frac{n^2}{72}\cdot\frac{15}{n^3}=\frac1{8n}-\frac5{24n}=-\frac1{12n}$, so
$$\frac1{n!}=\frac{e^n}{n^n\sqrt{2\pi n}}\Bigl(1-\frac1{12n}+O(n^{-2})\Bigr).$$
This agrees to the order $1/n$ with the reciprocal of the series of Chapter 4, $n!=\sqrt{2\pi n}\,(n/e)^n(1+\frac1{12n}+\frac1{288n^2}-\frac{139}{51840n^3}+\cdots)$, whose reciprocal is $1-\frac1{12n}+\frac1{288n^2}+\frac{139}{51840n^3}-\cdots$. At $n=10$ the ratio of the exact coefficient to the leading estimate is $0.9917040$, and it differs from $1-\frac1{12n}+\frac1{288n^2}=0.9917014$ by $2.6\cdot10^{-6}$, which is the size of the next term, $\frac{139}{51840n^3}=2.7\cdot10^{-6}$. The computation above is formal, because the remainders of the Taylor expansions are not bounded here; what is proved is the leading term, and the series of Chapter 4 confirms the correction independently.

### Proof

The lemma on aperiodicity is the equality case of the triangle inequality. The theorem on large powers reduces to the Gaussian estimate with $F_n=f^n$ and the fixed radius $\zeta$, and the work is to find a window $\theta_n$ for which the three conditions hold. The lemma on $e^h$ is a direct reading of the three conditions.

*Proof of the Lemma (aperiodicity).* By the triangle inequality $|f(re^{i\theta})|\le\sum f_kr^k=f(r)$, with equality only if all the nonzero terms $f_kr^ke^{ik\theta}$ point in the same direction. The term $k=0$ is the positive number $f_0$, so the common direction is the positive real axis, and equality means $e^{ik\theta}=1$ for every $k$ with $f_k>0$, that is $k\theta\in2\pi\mathbb Z$. A finite set of these exponents already has gcd $1$, so there are integers $c_k$ with $\sum c_kk=1$, and then $\theta=\sum c_k(k\theta)\in2\pi\mathbb Z$. In the range $0<|\theta|\le\pi$ there is no such $\theta$. $\square$

*Proof of the Theorem (large powers).* The function $f$ has the nonzero coefficients $f_0$ and some $f_k$ with $k\ge1$, so Lemma (a saddle radius is a mean) of Section 10.1 applies: $a=rf'/f$ is strictly increasing, so $\zeta$ is the only root of $a=1$, and $b_f(\zeta)=\zeta a'(\zeta)>0$. The formula for $b$ comes from $a'=\bigl(f'+rf''\bigr)/f-rf'^2/f^2$, which gives $b=ra'=a+r^2f''/f-a^2$, and $a=1$ at $\zeta$. Let $F_n=f^n$ and $r_n=\zeta$. Then $a_{F_n}=na_f$, so $a_{F_n}(\zeta)=n$, and $b_n=nb$. The proof checks the three conditions of the Gaussian estimate (Theorem of Section 10.1) with $\theta_n=n^{-2/5}$.

By continuity choose $\varepsilon\in(0,\pi]$ so that $|f(\zeta e^{i\theta})-f(\zeta)|\le\frac12f(\zeta)$ for $|\theta|\le\varepsilon$. Then $f$ has no zero on that arc, and $g(\theta)=\ln f(\zeta e^{i\theta})$, taken as $\ln f(\zeta)+\operatorname{Log}\bigl(f(\zeta e^{i\theta})/f(\zeta)\bigr)$ with the principal logarithm, is smooth. Its derivatives at $0$ are $g'(0)=i$ and $g''(0)=-b$, by the computation in the proof of the Gaussian estimate. Let $M_f=\max_{|\theta|\le\varepsilon}|g'''|$, and reduce $\varepsilon$ if necessary so that $M_f\varepsilon\le\frac32b$. Take $n$ so large that $\theta_n\le\varepsilon$.

For $F_n=f^n$ the logarithm is $ng$, so $M_n\le nM_f$. Condition 1: $b_n\theta_n^2=bn^{1/5}\to\infty$. Condition 2: $M_n\theta_n^3\le M_fn^{1-6/5}\to0$. For condition 3 put $\rho(\theta)=|f(\zeta e^{i\theta})|/f(\zeta)$, so that the quantity in question is $\sqrt{nb}\,\max\rho^n$. On $\varepsilon\le|\theta|\le\pi$ the continuous function $\rho$ is less than $1$ by the Lemma on aperiodicity, hence at most $\rho_\varepsilon<1$ there, and $\sqrt{nb}\,\rho_\varepsilon^n\to0$. On $\theta_n\le|\theta|\le\varepsilon$, Taylor's formula for $g$ with the real part taken gives $\ln\rho(\theta)=\operatorname{Re}\bigl(g(\theta)-g(0)\bigr)\le-\frac b2\theta^2+\frac{M_f}6|\theta|^3$, because the linear term $i\theta$ has real part $0$. Since $M_f|\theta|\le M_f\varepsilon\le\frac32b$, the last term is at most $\frac b4\theta^2$, so $\rho^n\le e^{-nb\theta^2/4}\le e^{-bn^{1/5}/4}$ and $\sqrt{nb}\,e^{-bn^{1/5}/4}\to0$. The Gaussian estimate now gives $[z^n]f^n=\dfrac{f(\zeta)^n}{\zeta^n\sqrt{2\pi nb}}(1+o(1))$. $\square$

*Proof of the Lemma (a test for $e^h$).* For $F=e^h$ one has $a_F(r)=rh'(r)=\sum kh_kr^k$ and $b_F(r)=ra_F'(r)=\sum k^2h_kr^k=B(r)$. The saddle radius $r_n$ exists by Lemma (a saddle radius is a mean) of Section 10.1, since $e^h$ is entire and not a polynomial. Because $a_F$ is continuous and $a_F(r_n)=n\to\infty$, the radii $r_n$ tend to infinity, and $B(r_n)\ge a_F(r_n)=n$, because $k^2\ge k$. So $B(r_n)\to\infty$ and the hypotheses may be used along $r=r_n$. Put $\theta_n=B^{-5/12}$ with $B=B(r_n)$.

Condition 1: $B\theta_n^2=B^{1/6}\to\infty$. Condition 2: $e^h$ has no zero, the logarithm that is real at $0$ is $g(\theta)=h(re^{i\theta})=\sum h_kr^ke^{ik\theta}$, and $|g'''(\theta)|=\bigl|\sum h_kr^k(ik)^3e^{ik\theta}\bigr|\le M(r)$, so $M_n\theta_n^3\le M\,B^{-5/4}\to0$. Condition 3: $|e^{h(re^{i\theta})}|/e^{h(r)}=\exp\bigl(\operatorname{Re}h(re^{i\theta})-h(r)\bigr)=e^{-D(r,\theta)}$, since $\operatorname{Re}e^{ik\theta}=\cos k\theta$, and so $\sqrt B\,e^{-D}=\exp(\frac12\ln B-D)\to0$ uniformly for $\theta_n\le|\theta|\le\pi$ by the second hypothesis. The Gaussian estimate gives the conclusion. $\square$

### Examples

Large powers collect many counts under one formula. For a power $f^n$ with $f=(1+z)^m$ the theorem gives $\binom{mn}n$, and the answer is worth computing once in full. The equation $\zeta f'=f$ reads $m\zeta=1+\zeta$, so $\zeta=\frac1{m-1}$, and $f(\zeta)/\zeta=\bigl(\frac m{m-1}\bigr)^m(m-1)=\frac{m^m}{(m-1)^{m-1}}$. Since $f''/f=m(m-1)/(1+z)^2$ and $1+\zeta=\frac m{m-1}$, one gets $b=\zeta^2\,\frac{m(m-1)}{(1+\zeta)^2}=\frac1{(m-1)^2}\cdot m(m-1)\cdot\frac{(m-1)^2}{m^2}=\frac{m-1}m$. So
$$\binom{mn}n\sim\sqrt{\frac{m}{2\pi(m-1)n}}\;\Bigl(\frac{m^m}{(m-1)^{m-1}}\Bigr)^n.$$
For $m=2$ this is $4^n/\sqrt{\pi n}$ again, and for $m=3$ it is $\sqrt{\frac{3}{4\pi n}}\,(27/4)^n$; the ratio of the exact value of $\binom{3n}n$ to this is $0.99033$ at $n=10$ and $0.99903$ at $n=100$. The growth rate of $\binom{mn}n$ is that of the number of ways to choose $n$ objects out of $mn$, and it is the minimum over $r$ of $(1+r)^m/r$; the saddle point finds this minimum without any Stirling formula.

The next example shows the method on a function with a singularity. For $f=1/(1-z-z^2)$ one has $a(r)=\frac{r(1+2r)}{1-r-r^2}$, so $a=1$ gives $3\zeta^2+2\zeta=1$ and $\zeta=\frac13$, which is inside the disc of convergence $|z|<\frac{\sqrt5-1}2=0.618$. Then $f(\zeta)=\frac95$, the growth rate is $\frac{27}5$, and $b=\zeta^2f''(\zeta)/f(\zeta)=\frac{12}5$. So $[z^n](1-z-z^2)^{-n}\sim\bigl(\frac{27}5\bigr)^n/\sqrt{4.8\pi n}$, and the exact coefficient divided by this is $0.98324$ at $n=10$ and $0.99832$ at $n=100$. The coefficients of $f$ are Fibonacci numbers, $1/(1-z-z^2)=\sum F_{k+1}z^k$, and the exponents $0,1,2,\ldots$ all occur, so the theorem applies.

The nearest singularity of $f$ is at $0.618$ and the saddle point is at $\frac13$, well inside. Compare Example P5.10.6, where the saddle radius $\frac n{n+1}$ crept up to the pole as $n$ grew and spoiled the estimate. In a large power the saddle radius does not move, so a singularity outside it stays at a fixed distance, and it plays no role in the leading term.

### Exercises

Exercises 1, 2 and 8 apply the theorem, and Exercise 3 proves a weighted form of it. Exercises 4 and 5 test the hypotheses, one on an example with exponents $0,1,3$ and the other on the periodic case. Exercise 6 applies the test for $e^h$ to a function with no linear term, where the second peak of the circle is hardest to see. Exercise 7 recovers the correction $1-\frac1{8n}$ of the central binomial coefficient by moments, and Exercise 9 extends the theorem to $[z^{\alpha n}]f^n$ and so to the binomial coefficients $\binom n{\alpha n}$.

1. [10] Find $\zeta$, $f(\zeta)/\zeta$ and $b$ for $f=1+z+z^2$, and compute the estimate of $[z^{10}](1+z+z^2)^{10}$, which is $8953$, to four digits.
2. [M20] Prove $\binom{3n}n\sim\sqrt{\frac3{4\pi n}}\,(27/4)^n$ from the theorem, and give the exact values and the ratios at $n=1$ and $n=2$.
3. [M30] Let $\varphi$ be analytic in $|z|<R$. Prove that under the hypotheses of the theorem $[z^n]\varphi(z)f(z)^n\sim\varphi(\zeta)\,[z^n]f(z)^n$ (in the sense of the right side of the theorem), and apply it to $\binom{2n+1}n$.
4. [M22] Take $f=1+z+z^3$. Find $\zeta$, the growth rate $f(\zeta)/\zeta$ and $b$, and compare the estimate with $[z^{10}]f^{10}=4351$.
5. [M26] Let the exponents of $f$ have the greatest common divisor $d>1$, $f_0>0$, and let $d\mid n$. Show that the estimate of the theorem is $1/d$ of $[z^n]f^n$ in the limit, and check it for $f=1+z^2$.
6. [M30] Show that the test for $e^h$ applies to $h(z)=z^2+z^3$, which has no linear term, and compute the resulting estimate of $[z^{40}]e^{z^2+z^3}$.
7. [M26] Prove that $\binom{2n}n=\frac1{2\pi}\int_{-\pi}^{\pi}\bigl(2\cos\frac\theta2\bigr)^{2n}d\theta$. Expand $2n\ln\cos\frac\theta2$ to the fourth order and find the relative correction $-\frac1{8n}$ of the central binomial coefficient by moments.
8. [M24] The saddle point may be irrational and the growth rate still exact. For $f=1+z+\frac12z^2$ find $\zeta$, $f(\zeta)/\zeta$ and $b$ in closed form, and compare the estimate of $[z^n]f^n$ with the exact value at $n=10$ and $n=100$.
9. [M30] Let $f$ satisfy the hypotheses of the theorem except that $\zeta f'(\zeta)=\alpha f(\zeta)$ with $0<\alpha$, and let $n\to\infty$ through the integers for which $\alpha n$ is an integer. Prove $[z^{\alpha n}]f^n\sim\dfrac{(f(\zeta)\zeta^{-\alpha})^n}{\sqrt{2\pi nb}}$ with $b=\zeta a'(\zeta)$, and deduce for $0<\alpha<1$ that $\binom n{\alpha n}\sim\dfrac{\alpha^{-\alpha n}(1-\alpha)^{-(1-\alpha)n}}{\sqrt{2\pi n\alpha(1-\alpha)}}$.

### Lean

Nothing in the project or in Mathlib states a saddle point estimate, so the theorem on large powers and the test for $e^h$ are proved here on paper only. The pieces that exist are the leading term of Stirling's formula, `TAOCP.S1_2_11.eq19_stirling` in the project and `Stirling.tendsto_stirlingSeq_sqrt_pi` in Mathlib, which the third derivation of Stirling's formula in this section would have to agree with, and the inequality $\cos x\le1-\frac2{\pi^2}x^2$ for $|x|\le\pi$, `Real.cos_le_one_sub_mul_cos_sq`. The lemma on aperiodicity needs only Bezout's identity and the equality case of the triangle inequality, but no estimate for the coefficients of a power series from its values on a circle has been formalized.

### Notes and history

Hayman's paper of 1956 gave general conditions under which the Gaussian estimate holds for a function with nonnegative coefficients, and he called the functions that meet them admissible. His conditions ask for Gaussian behavior of $f(re^{i\theta})$ near $\theta=0$ and for smallness away from it, as here, and the functions $e^h$ of this chapter are admissible in his sense; the test for $e^h$ given above is a simpler sufficient condition, enough for the examples. The estimate of $[z^n]f^n$ with a fixed circle is, in the language of probability, the local limit theorem for a sum of $n$ independent variables, each with the law $f_k\zeta^k/f(\zeta)$, whose mean is $1$ at the saddle radius.
