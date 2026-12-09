---
title: Saddle points and the Gaussian estimate
follows: "5.1.2"
sources: [Knu98, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.4, dBr81:6, GrKn90:3]
requires: [P2, P3, P5.4, P5.5, P5.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Saddle points and the Gaussian estimate

### Statement

Take the series $e^z=\sum z^k/k!$. Its coefficient of $z^n$ is $1/n!$, and no singularity says anything about it, because there is none. The information is in the size of the function on circles, and the coefficient formula, Theorem P5.7.88, turns that size into a coefficient. For $f(z)=\sum_{k\ge0}f_kz^k$ convergent in $|z|<R$, for $0<r<R$ and every integer $n\ge0$, it reads
$$f_n=\frac1{2\pi r^n}\int_{-\pi}^{\pi}f(re^{i\theta})\,e^{-in\theta}\,d\theta,$$
where the interval $[0,2\pi]$ of that theorem has been moved to $[-\pi,\pi]$, which changes nothing because the integrand has period $2\pi$. The symmetric interval puts the point $z=r$ in the middle, and the integrand will turn out to be concentrated near that point. For $f(z)=(1+z)^2$ and $n=1$ the integrand is $(1+2re^{i\theta}+r^2e^{2i\theta})e^{-i\theta}$, only the middle term has a nonzero mean, and the right side is $\frac1{2\pi r}\cdot2\pi\cdot2r=2$ for every $r$. For $f=e^z$ with $r=1$ the imaginary part of the integral vanishes by symmetry, and $f_1=1$ becomes $\frac1{2\pi}\int_{-\pi}^{\pi}e^{\cos\theta}\cos(\sin\theta-\theta)\,d\theta=1$.

The radius $r$ is free, and the whole method is a way of choosing it. Two facts guide the choice. If the coefficients are nonnegative, then $|f(re^{i\theta})|\le f(r)$, so no point of the circle gives more than $f(r)$, and the point $\theta=0$ gives exactly that. And the phase $e^{-in\theta}$ makes the integrand oscillate, so only a thin neighbourhood of $\theta=0$ can contribute much; how thin depends on $r$, and the right $r$ is the one that makes the oscillation cancel to first order.

Both facts are statements about a probability distribution that every series with nonnegative coefficients carries. The weights $f_kr^k/f(r)$ add up to $1$, and the radius that is wanted is the one at which this distribution has mean $n$.

**Definition P5.10.1 (the saddle radius).** Let $f(z)=\sum f_kz^k$ have $f_k\ge0$, not all zero, and radius of convergence $R$. For $0<r<R$ put
$$a(r)=\frac{rf'(r)}{f(r)},\qquad b(r)=r\,a'(r).$$
A number $r\in(0,R)$ with $a(r)=n$ is a saddle radius of $f$ for $n$.

Node: none · Lean: not yet stated

For $f=e^z$ one finds $a(r)=r$ and $b(r)=r$, so the saddle radius for $n$ is $r=n$. For $f=e^{z+z^2/2}$ one finds $a(r)=r+r^2$ and $b(r)=r+2r^2$; the saddle radius for $n=10$ solves $r^2+r=10$, which is $r=\frac{\sqrt{41}-1}2=2.70156\ldots$, and there $b=17.298\ldots$.

The names $a$ and $b$ stand for the mean and the variance, and the next lemma says so.

**Lemma P5.10.2 (a saddle radius is a mean).** Let $f$ be as in the Definition and put $p_k(r)=f_kr^k/f(r)$ for $0<r<R$. Then $\sum_kp_k(r)=1$, and
$$a(r)=\sum_kk\,p_k(r),\qquad b(r)=\sum_k\bigl(k-a(r)\bigr)^2p_k(r).$$
So $a$ and $b$ are the mean and the variance of the distribution $p_k(r)$. If $f$ has two nonzero coefficients, then $b(r)>0$ and $a$ is strictly increasing on $(0,R)$. If $R=\infty$, $f_0>0$ and $f$ is not a polynomial, then $a$ maps $(0,\infty)$ onto $(0,\infty)$, so that each $n>0$ has exactly one saddle radius.

Node: none · Lean: not yet stated

For $f=e^z$ the distribution is the Poisson law with mean $r$, whose variance is also $r$. For $f=1/(1-z)$ it is the geometric law $p_k=(1-r)r^k$, whose mean is $\frac r{1-r}$ and whose variance is $\frac r{(1-r)^2}$; both agree with $a$ and $b=ra'$ computed from the definition, and the saddle radius for $n$ is $r=\frac n{n+1}$.

The mean and the variance give the best bound for the coefficient that the radius can give, and they say why it is the best.

**Theorem P5.10.3 (the saddle point bound).** Let $f$ have nonnegative coefficients and two nonzero ones at least. For every $r\in(0,R)$ and every $n\ge0$,
$$f_n\le\frac{f(r)}{r^n}.$$
The function $r\mapsto f(r)/r^n$ has at most one minimum on $(0,R)$, and it is attained exactly at the saddle radius for $n$ when there is one.

Node: none · Lean: not yet stated

Take $f=e^z$, $n=10$, where $1/10!=2.7557\cdot10^{-7}$. The bound $e^r/r^{10}$ is $7.2\cdot10^{-3}$ at $r=2$, $1.52\cdot10^{-5}$ at $r=5$, $2.2026\cdot10^{-6}$ at $r=10$ and $4.7\cdot10^{-5}$ at $r=20$, so the best radius is indeed $r=n=10$. The bound at the best radius exceeds the coefficient by the factor $7.993$, which is close to $\sqrt{2\pi\cdot10}=7.927$; the Gaussian estimate below explains why that factor is $\sqrt{2\pi b}$. In the same way $f=(1+z)^{2n}$ gives $\binom{2n}n\le(1+r)^{2n}/r^n$, which is least at $r=1$ and gives $\binom{2n}{n}\le4^n$, too large by the factor $\sqrt{\pi n}$.

The name has a reason. The function $F(z)=f(z)z^{-n}$ is analytic in $0<|z|<R$, so $|F|$ has neither a local maximum nor a local minimum there, and a critical point of $F$ is a saddle of the surface $|F|$. At the saddle radius the modulus is smallest along the real axis, by the theorem, and largest along the circle, by $|f(re^{i\theta})|\le f(r)$. The circle goes over the pass: the modulus rises to its peak at the saddle and falls away on both sides, so the mass of the integral sits near one point. When the integrand has this shape the coefficient is a Gaussian integral.

**Theorem P5.10.4 (the Gaussian estimate).** For $n=1,2,\ldots$ let $F_n(z)=\sum_kF_{n,k}z^k$ have nonnegative coefficients and radius of convergence $R_n$, and let $r_n\in(0,R_n)$ be a saddle radius of $F_n$ for $n$. Write $b_n=b_{F_n}(r_n)$ and assume $b_n>0$. Suppose there are numbers $\theta_n\in(0,\pi]$ with the following three properties.

1. $b_n\theta_n^2\to\infty$.
2. $F_n(r_ne^{i\theta})\ne0$ for $|\theta|\le\theta_n$, and if $g_n(\theta)$ is the continuous logarithm of $F_n(r_ne^{i\theta})$ on $|\theta|\le\theta_n$ that is real at $\theta=0$, then $M_n=\max_{|\theta|\le\theta_n}|g_n'''(\theta)|$ satisfies $M_n\theta_n^3\to0$.
3. $\displaystyle\sqrt{b_n}\;\max_{\theta_n\le|\theta|\le\pi}\frac{|F_n(r_ne^{i\theta})|}{F_n(r_n)}\to0$.

Then, as $n\to\infty$,
$$[z^n]F_n(z)=\frac{F_n(r_n)}{r_n^{\,n}\sqrt{2\pi b_n}}\,\bigl(1+o(1)\bigr).$$

Node: none · Lean: not yet stated

For a single function, $F_n=f$ for all $n$ and the theorem reads $f_n\sim f(r_n)r_n^{-n}/\sqrt{2\pi b(r_n)}$. The three conditions say, in order, that the Gaussian window is wide compared with its own width, that inside the window the exponent is a quadratic up to a small error, and that outside the window the integrand is negligible. In the language of the Lemma, the estimate says that $\Pr(K=n)\sim1/\sqrt{2\pi\operatorname{Var}K}$ for a variable $K$ with mean $n$: the mass at the mean of a smooth distribution is the height of its Gaussian.

The index $n$ does two jobs in the theorem: it numbers the functions, and it is the exponent of the coefficient. The proof never uses that the two are the same, and it works for each index separately, with limits taken only at the end. So the theorem holds for any sequence of indices: if $F_j$ has a saddle radius $r_j$ for an integer $n_j$, and the three conditions hold as $j\to\infty$ with $b_j=b_{F_j}(r_j)$, then $[z^{n_j}]F_j=F_j(r_j)\,r_j^{-n_j}(2\pi b_j)^{-1/2}(1+o(1))$. This form handles the coefficients $[z^{\alpha j}]f^j$ of Exercise 10.2-9, and the estimates along the even $n$ only, where the odd coefficients vanish.

The conditions hold for $e^z$, and the estimate is then Stirling's formula; the three conditions are checked in the Examples below. They can also fail, and the failures are instructive.

**Example P5.10.5.** The function $e^{z^2}$ has $a(r)=2r^2$ and $b(r)=ra'(r)=4r^2$, so the saddle radius for $n$ is $r=\sqrt{n/2}$ and $b=2n$. The Gaussian formula gives $e^{n/2}\,(n/2)^{-n/2}/\sqrt{4\pi n}$. For $n=2m$ the true coefficient is $1/m!$, and by Stirling's formula $1/m!\sim e^m m^{-m}/\sqrt{2\pi m}$, which is twice the formula; for odd $n$ the coefficient is $0$. At $n=100$ the ratio of the true coefficient to the estimate is $1.9967$, and at $n=101$ it is $0$. Condition 3 fails, because $|e^{z^2}|$ takes the value $f(r)$ at $z=-r$ as well as at $z=r$: the circle has two peaks of equal height, and the factor $e^{-in\theta}=\pm1$ at the second peak makes the two contributions add for even $n$ and cancel for odd $n$.

**Example P5.10.6.** For $f=1/(1-z)$ the saddle radius for $n$ is $r=\frac n{n+1}$, and $b=n(n+1)$. Then $f(r)r^{-n}=(n+1)(1+\frac1n)^n$, and the Gaussian formula gives $(1+\frac1n)^n\sqrt{\frac{n+1}{2\pi n}}\to\frac e{\sqrt{2\pi}}=1.0844$, whereas the coefficient is $1$. The estimate is wrong by a constant factor, and the reason is that conditions 1 and 2 cannot both hold. For $g(\theta)=-\ln(1-re^{i\theta})$ one has $|g'''(0)|=\frac{r(1+r)}{(1-r)^3}\approx2n^3$, so condition 2 needs $\theta_n\ll1/n$, while condition 1 needs $\theta_n\gg b_n^{-1/2}\approx1/n$. The pole at $z=1$ is at distance $1/(n+1)$ from the saddle point, which is as close as the width of the Gaussian window itself.

These two examples show what to look for. Periodicity of the exponents defeats condition 3, and a singularity near the saddle point defeats conditions 1 and 2. The next section proves that for large powers $[z^n]f^n$ neither happens when $f$ has nonnegative coefficients and the exponents are coprime.

### Proof

The lemma on the mean is a differentiation of the weights, the bound is convexity in $\ln r$, and the Gaussian estimate is the Laplace method of Theorem P5.5.4 carried over to the circle, where the exponent is complex and its third-order Taylor remainder is bounded by hand.

*Proof of the Lemma (a saddle radius is a mean).* The weights are nonnegative and add to $f(r)/f(r)=1$. Inside the disc of convergence a power series can be differentiated termwise, so $rf'(r)=\sum kf_kr^k$, and dividing by $f(r)$ gives $a=\sum kp_k$. Differentiating $p_k=f_kr^k/f(r)$ gives $rp_k'=kp_k-p_k\,rf'/f=(k-a)p_k$. Hence
$$b=ra'=\sum_kk\,rp_k'=\sum_kk(k-a)p_k=\sum_k(k-a)^2p_k,$$
because $\sum(k-a)p_k=a-a=0$ allows the subtraction of $a\sum(k-a)p_k$. A sum of squares with nonnegative weights is $0$ only if the whole weight sits at the single point $a$, and two nonzero coefficients put weight on two different integers. So $b>0$, and $a$ is strictly increasing because $a'=b/r>0$.

Now let $R=\infty$, $f_0>0$ and $f$ not a polynomial. As $r\to0$, $p_0=f_0/f(r)\to1$, so $a(r)=rf'(r)/f(r)\to0$. Let $K$ be a random variable with $\Pr(K=k)=p_k(r)$. For each $m$ the polynomial $\sum_{k<m}f_kr^k$ is $o(f(r))$ as $r\to\infty$, since $f$ has infinitely many nonzero coefficients and so $f(r)/r^m\to\infty$ for every $m$; hence $\Pr(K\ge m)\to1$, and $a(r)\ge m\Pr(K\ge m)$ gives $\liminf a(r)\ge m$ for every $m$. So $a$ is a continuous increasing function from $(0,\infty)$ onto $(0,\infty)$. $\square$

*Proof of the Theorem (the saddle point bound).* The series $f(r)=\sum f_kr^k$ has nonnegative terms, so each term is at most the sum, $f_nr^n\le f(r)$. For the second statement put $r=e^s$ and $\varphi(s)=\ln f(e^s)-ns$. Then $\varphi'(s)=a(e^s)-n$ and $\varphi''(s)=e^sa'(e^s)=b(e^s)>0$. So $\varphi$ is strictly convex, and it has at most one minimum, which is where $\varphi'=0$, that is, where $a(r)=n$. Since $\varphi$ is convex and $\varphi'=0$ there, the point is the global minimum of $\varphi$, and $f(r)/r^n=e^{\varphi}$. $\square$

*Proof of the Theorem (the Gaussian estimate).* Fix $n$ and drop the index. By the coefficient formula,
$$[z^n]F=\frac{F(r)}{2\pi r^n}\bigl(I_1+I_2\bigr),\qquad I_1=\int_{|\theta|\le\theta_n}\frac{F(re^{i\theta})}{F(r)}e^{-in\theta}d\theta,$$
and $I_2$ is the same integral over $\theta_n<|\theta|\le\pi$. By condition 3, $|I_2|\le2\pi\max|F(re^{i\theta})|/F(r)=o(b^{-1/2})$.

For $I_1$ let $A(z)=zF'(z)/F(z)$. Then $g(\theta)=\ln F(re^{i\theta})$ has $g'(\theta)=iA(re^{i\theta})$, so $g'(0)=ia(r)=in$, and $g''(\theta)=i\cdot A'(z)\cdot iz=-zA'(z)$, so $g''(0)=-rA'(r)=-b$. Taylor's formula with the integral remainder, which holds for a complex-valued function, gives
$$g(\theta)=g(0)+in\theta-\frac b2\theta^2+\varepsilon(\theta),\qquad|\varepsilon(\theta)|=\Bigl|\int_0^\theta\frac{(\theta-t)^2}2g'''(t)\,dt\Bigr|\le\frac{M\,|\theta|^3}6.$$
The linear term is exactly $in\theta$, and it cancels the factor $e^{-in\theta}$; this is what the choice of the saddle radius is for. Hence $F(re^{i\theta})e^{-in\theta}/F(r)=e^{-b\theta^2/2+\varepsilon(\theta)}$ and, with $\delta=M\theta_n^3/6\to0$,
$$I_1=\int_{|\theta|\le\theta_n}e^{-b\theta^2/2}\,e^{\varepsilon(\theta)}\,d\theta.$$
For $\delta\le1$ one has $|e^{\varepsilon}-1|\le e^{\delta}-1\le(e-1)\delta\le2\delta$, by the convexity of $e^x$ on $[0,1]$. Therefore
$$I_1=(1+O(\delta))\int_{|\theta|\le\theta_n}e^{-b\theta^2/2}\,d\theta.$$
The Gaussian integral over the whole line is $\sqrt{2\pi/b}$, by Example P5.4.20 and the substitution $s=\theta\sqrt{b/2}$, and the tail is small: with $x=\sqrt b\,\theta_n$ and $\int_x^\infty e^{-t^2/2}dt\le\int_x^\infty\frac tx e^{-t^2/2}dt=\frac{e^{-x^2/2}}x$,
$$\int_{|\theta|\le\theta_n}e^{-b\theta^2/2}d\theta=\sqrt{\frac{2\pi}b}\Bigl(1-O\bigl(\tfrac{e^{-x^2/2}}{x}\bigr)\Bigr)=\sqrt{\frac{2\pi}b}\,(1+o(1)),$$
because $x^2=b\theta_n^2\to\infty$ by condition 1. So $I_1=\sqrt{2\pi/b}\,(1+o(1))$, and $I_1+I_2=\sqrt{2\pi/b}\,(1+o(1))$, since $I_2=o(b^{-1/2})$. Multiplying by $F(r)/(2\pi r^n)$ gives the claim. $\square$

Now the checks promised above. For $f=e^z$ take $r_n=n$, $b_n=n$ and $\theta_n=n^{-2/5}$. Condition 1: $b_n\theta_n^2=n^{1/5}\to\infty$. Condition 2: $f$ has no zero, the logarithm is $g(\theta)=ne^{i\theta}$ with $g'''=-ine^{i\theta}$, so $M_n=n$ and $M_n\theta_n^3=n^{-1/5}\to0$. Condition 3: $|e^{ne^{i\theta}}|/e^n=e^{-n(1-\cos\theta)}$, and $1-\cos\theta\ge\frac{2\theta^2}{\pi^2}$ for $|\theta|\le\pi$, since $1-\cos\theta=2\sin^2\frac\theta2$ and $\sin\frac\theta2\ge\frac\theta\pi$ on $[0,\pi]$; so for $|\theta|\ge\theta_n$ the ratio is at most $\exp(-2n^{1/5}/\pi^2)$, and $\sqrt n\exp(-2n^{1/5}/\pi^2)\to0$.

### Examples

The three conditions were checked for $e^z$ at the end of the proof, and the theorem gives
$$\frac1{n!}=\frac{e^n}{n^n\sqrt{2\pi n}}\bigl(1+o(1)\bigr),$$
which is Stirling's formula, with the constant $\sqrt{2\pi}$ now coming from the Gaussian integral, not from Wallis' product. The ratio of the exact coefficient to the estimate is $0.99170$ at $n=10$, $0.99584$ at $n=20$ and $0.99917$ at $n=100$, against $1-\frac1{12n}=0.99167$, $0.99583$ and $0.99917$. The two rows differ by about $\frac1{288n^2}$, so the error is the one that Stirling's series of Chapter 4 predicts, $e^{-\mu(n)}=1-\frac1{12n}+O(n^{-2})$. It decays like $1/n$, and that is the speed that the proof explains: the cubic and quartic terms of the exponent contribute at relative order $1/n$.

The distribution view gives a second reading of the same computation. For the Poisson law with mean $n$ the probability of the value $n$ is $e^{-n}n^n/n!$, and the theorem says that it is $\sim1/\sqrt{2\pi n}$. At $n=100$ the exact probability is $0.039861$ against $1/\sqrt{200\pi}=0.039894$. A Poisson variable of large mean is close to a Gaussian, so the probability of its exact mean is the height of the Gaussian density at its center times the spacing $1$ of the values.

The next example shows that the radius must be the saddle radius to the accuracy of the Gaussian width, and no more.

**Example P5.10.7.** For $f=e^z$ and $r=n+d$ the linear term of the exponent is $id\theta$ and not $0$. The same proof gives $[z^n]e^z\approx\frac{e^r}{r^n\sqrt{2\pi r}}\,e^{-d^2/(2r)}$ for $d=O(\sqrt n)$, a Gaussian in the distance from the saddle point (Exercise 8). At $n=10000$ and $d=\sqrt n=100$ the formula, multiplied by $n!$, is $0.99668$, and at $d=2\sqrt n$ it is $1.00305$. A radius off by a few times $\sqrt n$ in $n$ therefore still gives the right order of magnitude, with a factor $e^{-d^2/2n}$ to correct, and the saddle radius makes the factor $1$.

### Exercises

Exercises 1 and 2 are practice with $a$, $b$ and the bound. Exercises 3 and 7 use the bound and the Stirling bounds of Chapter 4 to give inequalities with explicit constants. Exercises 4 and 5 are the two failure examples again, with the factor computed in a different way, and Exercise 6 prepares the Bell numbers. Exercise 8 is the proof of the theorem with a linear term in the exponent, and it is the hardest.

1. [10] Find $a(r)$, $b(r)$ and the saddle radius for $f(z)=e^{z^2/2}$. For $n=20$ compute the radius, $b$ and the bound $f(r)/r^n$.
2. [M15] For $f=(1-z)^{-m}$ show that $a(r)=\frac{mr}{1-r}$ and $b(r)=\frac{mr}{(1-r)^2}$, that the saddle radius for $n$ is $\frac n{n+m}$, and that the bound of the theorem is $(1+\frac mn)^n(1+\frac nm)^m$. For $m=n$ compare it with $\binom{2n-1}n$.
3. [M20] Let $K$ be Poisson with mean $\lambda$ and let $n>\lambda$. Use the method of the theorem (minimize over $r>1$ the quantity $r^{-n}E[r^K]$) to prove $\Pr(K\ge n)\le e^{-\lambda}(e\lambda/n)^n$, and compare it with the exact tail for $\lambda=10$, $n=20$.
4. [M24] Let $f(z)=g(z^d)$, where $g$ has nonnegative coefficients and $g_0>0$. Show that the Gaussian formula for $[z^{dm}]f$, taken with the saddle radius of $f$ for $n=dm$, is $1/d$ times the Gaussian formula for $[w^m]g$, and deduce that for $g=e^w$ the formula is $1/d$ of the true coefficient in the limit $m\to\infty$. Compute the ratio of the true coefficient to the Gaussian formula for $e^{z^3}$ at $n=3m=60$.
5. [M22] For $f=1/(1-z)$ prove that the Gaussian formula divided by the coefficient tends to $e/\sqrt{2\pi}$, and find the value at $n=1000$ to $6$ digits.
6. [M18] Write $f(e^s)=\exp\kappa(s)$ with $\kappa(s)=\ln f(e^s)$. Show that $a(e^s)=\kappa'(s)$ and $b(e^s)=\kappa''(s)$, and compute $a$ and $b$ for $f=e^{e^z-1}$.
7. [M22] By Chapter 4, $n!=\sqrt{2\pi n}(n/e)^ne^{\mu(n)}$ with $\frac1{12n}-\frac1{360n^3}\le\mu(n)\le\frac1{12n}$. Use this to find the smallest $n$ for which the Gaussian estimate of $[z^n]e^z$ has relative error below $10^{-4}$.
8. [M28] Let $f=e^z$, $r=n+d$ with $d=c\sqrt n$ for a fixed real $c$. Prove that the ratio of $1/n!$ to $e^rr^{-n}(2\pi r)^{-1/2}e^{-d^2/(2r)}$ tends to $1$, by Stirling's formula and an expansion of $n\ln(1+d/n)$, and say how the proof of the theorem would show it.

### Lean

The Lean files of the project state Stirling's formula, `TAOCP.S1_2_11.eq19_stirling`, and Mathlib has the Gaussian integral `integral_gaussian`, the leading term of Stirling's formula `Stirling.tendsto_stirlingSeq_sqrt_pi` and the inequality $\cos x\le1-\frac2{\pi^2}x^2$ for $|x|\le\pi$ as `Real.cos_le_one_sub_mul_cos_sq`, which is the inequality used in condition 3 above. Mathlib also has the Cauchy power series of a function differentiable on a disc, `DifferentiableOn.hasFPowerSeriesOnBall`, from which the coefficient integral follows. The saddle radius, the mean and variance of the weights and the Gaussian estimate have no Lean statement in the project, so the theorems of this section are proved here on paper only, and no part of the error terms is machine checked.

### Notes and history

The saddle point method for integrals goes back to Riemann, and Debye gave it its modern form in 1909, for the asymptotics of special functions. Hayman's paper of 1956 on admissible functions is the systematic treatment of coefficients of entire functions. The probabilistic reading of the saddle radius, with the weights $f_kr^k/f(r)$, is the tilting of large deviation theory; the bound $f_n\le f(r)/r^n$ is the same as the Chernoff bound. The treatment here replaces Hayman's conditions by the third-derivative condition of the theorem, which is easy to check and is enough for the examples of the next two sections.
