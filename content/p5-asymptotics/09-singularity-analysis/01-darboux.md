---
title: Darboux's method
follows: "2.3.4.4"
sources: [Knu97, FlSe09, GrKn90]
reads_with: [FlSe09:B.1, GrKn90:3]
requires: [P3, P5.4, P5.7, P5.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Darboux's method

### Statement

A generating function $f(z) = \sum a_nz^n$ with radius of convergence $\rho$ tells the size of $a_n$ only up to a subexponential factor: the Cauchy-Hadamard formula gives $|a_n|^{1/n}$ near $1/\rho$ for infinitely many $n$, and that is all. The functions $1/(1-z)$, $1/(1-z)^2$ and $\sqrt{1-z}$ all have $\rho = 1$, and their coefficients are $1$, $n+1$ and a quantity of order $n^{-3/2}$. What separates them is the way each one fails to be analytic at $z = 1$, so the first task is to say what failing to be analytic at a point of the circle means.

**Definition P5.9.1 (regular point and singularity).** Let $f(z) = \sum a_nz^n$ have radius of convergence $\rho$ with $0 < \rho < \infty$, and let $|\zeta| = \rho$. The point $\zeta$ is a regular point of $f$ if there are a number $\varepsilon > 0$ and a function $g$ analytic in the disc $|z - \zeta| < \varepsilon$ with $g = f$ on the part of this disc that lies in $|z| < \rho$. Otherwise $\zeta$ is a singularity of $f$.

Node: none · Lean: no statement in the project (not yet stated).

The definition asks for an analytic extension to a full neighbourhood, so a point where $f$ stays bounded or even continuous can still be a singularity, as long as no analytic function takes over beyond it.

**Example P5.9.2.** For $f(z) = 1/(1-z)$ the radius is $1$. A point $\zeta \ne 1$ of the circle is regular, because $1/(1-z)$ itself is analytic in the disc $|z - \zeta| < |1 - \zeta|$. The point $1$ is a singularity, because an analytic $g$ near $1$ would be bounded there, while $f(x) \to \infty$ as $x \to 1^-$.

**Example P5.9.3.** For $f(z) = \sqrt{1-z}$ (the principal branch, which is analytic in $|z| < 1$) the point $1$ is again the only singularity of the circle, although $f$ is continuous at $1$ and $f(1) = 0$. If $g$ were analytic near $1$ and equal to $f$ inside the disc, then $g'$ would be bounded near $1$, whereas $f'(x) = -\frac12(1-x)^{-1/2} \to -\infty$.

For counting problems the singularity that decides the size of $a_n$ is usually the one on the positive real axis, and a classical theorem says that it must exist when no coefficient is negative.

**Theorem P5.9.4 (Pringsheim).** Let $f(z) = \sum a_nz^n$ with all $a_n \ge 0$ and radius of convergence $\rho$, $0 < \rho < \infty$. Then $\rho$ is a singularity of $f$.

Node: none · Lean: no statement in the project (not yet stated).

The idea of the proof is to expand $f$ about a point of $(0, \rho)$ close to $\rho$. If $\rho$ were regular, the expansion would converge on a disc that reaches past $\rho$, and since all its coefficients are nonnegative sums, they can be rearranged to give convergence of $\sum a_nx^n$ at a point $x > \rho$.

**Example P5.9.5.** The Fibonacci numbers have the generating function $z/(1 - z - z^2)$, whose coefficients are nonnegative. The denominator vanishes first on the positive axis at $\rho = (\sqrt5 - 1)/2 = 0.6180\ldots$, and the other zero is $-(1+\sqrt5)/2$, farther from the origin. The theorem confirms that the singularity at $\rho$ cannot be avoided, and the coefficients grow like $\rho^{-n} = ((1+\sqrt5)/2)^n$.

**Example P5.9.6.** The sign condition cannot be dropped. For $f(z) = 1/(1+z)$ the radius is $1$ and the coefficients $(-1)^n$ alternate, and $1$ is a regular point, because $1/(1+z)$ is analytic in $|z - 1| < 2$. The only singularity of the circle is $-1$.

The simplest singularity is the one that the function $(1-z)^{-\alpha}$ has at $1$, and its coefficients are the model for everything that follows. Write
$$\binom{n+\alpha-1}{n} = \frac{\alpha(\alpha+1)\cdots(\alpha+n-1)}{n!}$$
for real $\alpha$ and $n \ge 0$. It is the number of ways to choose $n$ items with repetition from $\alpha$ kinds when $\alpha$ is a positive integer, and by the binomial theorem it is the coefficient in the expansion of $(1-z)^{-\alpha}$ for all real $\alpha$.

**Theorem P5.9.7 (the coefficients of $(1-z)^{-\alpha}$).** Let $\alpha$ be real. For $|z| < 1$, with the principal branch,
$$(1-z)^{-\alpha} = \sum_{n \ge 0}\binom{n+\alpha-1}{n}z^n.$$
If $\alpha \in \{0, -1, -2, \dots\}$ the coefficients vanish for $n > -\alpha$. Otherwise
$$\binom{n+\alpha-1}{n} = \frac{\Gamma(n+\alpha)}{\Gamma(\alpha)\,\Gamma(n+1)} = \frac{n^{\alpha-1}}{\Gamma(\alpha)}\Bigl(1 + \frac{\alpha(\alpha-1)}{2n} + O\bigl(n^{-2}\bigr)\Bigr)\qquad(n \to \infty).$$

Node: none · Lean: `Complex.one_add_cpow_hasFPowerSeriesOnBall_zero`, from Mathlib (the series, with $-z$ for $z$ and $-\alpha$ for $a$); the asymptotic statement is not yet stated.

Here $\Gamma$ is the gamma function of Chapter 4, extended to negative non-integers by Definition P5.4.25, and $1/\Gamma$ is taken to be $0$ at $0, -1, -2, \dots$, which is how the formula $n^{\alpha-1}/\Gamma(\alpha)$ keeps its meaning for every real $\alpha$.

**Example P5.9.8.** For $\alpha = 3$ the coefficient is $\binom{n+2}{2} = \frac{n^2}{2}\bigl(1 + \frac3n + \frac2{n^2}\bigr)$. The theorem gives $n^2/\Gamma(3) = n^2/2$ times $1 + \frac{3\cdot2}{2n} = 1 + \frac3n$, and the remainder is $\frac{1}{n^2}$, which is exactly the $O(n^{-2})$ of the statement.

**Example P5.9.9.** For $\alpha = \frac12$ the coefficient is $\binom{n-1/2}{n} = 4^{-n}\binom{2n}{n}$, and $\Gamma(\frac12) = \sqrt\pi$ gives $\frac1{\sqrt{\pi n}}\bigl(1 - \frac1{8n} + O(n^{-2})\bigr)$, the estimate of Theorem P5.4.54. For $\alpha = -\frac12$ the function is $\sqrt{1-z}$, its coefficient for $n \ge 1$ is $-\frac{1}{2n-1}4^{-n}\binom{2n}{n}$, and the theorem gives $-\frac{1}{2\sqrt\pi}n^{-3/2}\bigl(1 + \frac{3}{8n}\bigr)$, because $\Gamma(-\frac12) = -2\sqrt\pi$.

Darboux's idea is that a function which is $(1-z)^{-\alpha}$ times something harmless has coefficients that behave like those of $(1-z)^{-\alpha}$. The word harmless needs a meaning that survives two difficulties: the harmless factor changes the constant and the lower terms, and the error must be controlled by something about the boundary of the disc, because the function is known nowhere else. Smoothness on the circle is what controls it. The tool is the following lemma, the power-series form of the Riemann-Lebesgue lemma.

**Lemma P5.9.10 (smooth boundary values).** Let $F$ be analytic in $|z| < 1$ and let $r \ge 0$ be an integer such that the derivative $F^{(r)}$ extends to a continuous function on $|z| \le 1$. Then $[z^n]F = o(n^{-r})$.

Node: none · Lean: no statement in the project (not yet stated).

**Example P5.9.11.** The function $F(z) = (1-z)^{3/2}$ has $F'(z) = -\frac32(1-z)^{1/2}$, which is continuous on the closed disc, and $F''(z) = \frac34(1-z)^{-1/2}$, which is not. So Lemma P5.9.10 gives $[z^n]F = o(n^{-1})$ and no more, while the truth is $\frac{3}{4\sqrt\pi}\,n^{-5/2}$.

**Example P5.9.12.** The function $F(z) = \sum_{n \ge 1} z^n/n^{3/2}$ is continuous on the closed disc, and $F'(x) = \sum x^{n-1}n^{-1/2} \to \infty$ as $x \to 1^-$. The lemma applies with $r = 0$ and says that the coefficients tend to $0$, which they do, far more quickly than the lemma can show.

The lemma loses powers of $n$ when the smoothness is fractional, and that loss is the weakness of Darboux's method. Section 9.2 removes it. Within its limits the method is strong enough for the following theorem, which has the exact form that the proof needs.

**Theorem P5.9.13 (Darboux's method).** Let $f$ be analytic in $|z| < 1$, and let $\zeta_1, \dots, \zeta_s$ be distinct points of the circle $|z| = 1$. Suppose that every other point of the circle is a regular point of $f$, and that for each $j$ there are a real number $\alpha_j$, a radius $\varepsilon > 0$ and a function $G_j$ analytic in $|z - \zeta_j| < \varepsilon$ such that
$$f(z) = \Bigl(1 - \frac{z}{\zeta_j}\Bigr)^{-\alpha_j}G_j(z)\qquad(|z| < 1,\ |z - \zeta_j| < \varepsilon),$$
with the principal branch of the power. Expand $G_j$ near $\zeta_j$ in powers of $1 - z/\zeta_j$: $G_j(z) = \sum_{k \ge 0}g_{jk}(1 - z/\zeta_j)^k$. Let $\alpha = \max_j\alpha_j$, let $m > \alpha$ be an integer and put $r = \lceil m - \alpha\rceil - 1$. Then
$$[z^n]f = \sum_{j=1}^{s}\zeta_j^{-n}\sum_{k=0}^{m-1}g_{jk}\binom{n+\alpha_j-k-1}{n} + o\bigl(n^{-r}\bigr).$$

Node: none · Lean: not yet stated

The term with $j$ and $k$ has the order $n^{\alpha_j-k-1}$. Since $m - \alpha - 1 \le r < m - \alpha$, the error $o(n^{-r})$ is at most $o(n^{\alpha-m+1})$, the order of the terms with $\alpha_j = \alpha$ and $k = m - 2$, while every term with $k = m - 1$ has the order $n^{\alpha_j-m} \le n^{\alpha-m}$ and so lies inside the error. Those last terms are written only because they make the formula uniform; the information is in the terms with $k \le m - 2$. Section 9.2 shows that the true error is of the order of the first term left out. The leading behaviour is the content of the next statement.

**Corollary P5.9.14 (the leading term).** Under the hypotheses of the theorem, with $\alpha = \max_j\alpha_j$ and the convention $1/\Gamma(\alpha_j) = 0$ for $\alpha_j \in \{0, -1, -2, \dots\}$,
$$[z^n]f = n^{\alpha-1}\sum_{j\,:\,\alpha_j = \alpha}\frac{g_{j0}\,\zeta_j^{-n}}{\Gamma(\alpha)} + o\bigl(n^{\alpha-1}\bigr).$$
In particular, if there is only one singularity $\zeta$, with $\alpha \notin \{0, -1, -2, \dots\}$ and $G(\zeta) \ne 0$, then $[z^n]f \sim G(\zeta)\,\zeta^{-n}n^{\alpha-1}/\Gamma(\alpha)$.

Node: none · Lean: not yet stated

**Example P5.9.15.** Take $f(z) = e^z/\sqrt{1-z}$, so $\zeta = 1$, $\alpha = \frac12$, $G(z) = e^z$ and $g_0 = G(1) = e$. The corollary gives $[z^n]f \sim e/\sqrt{\pi n}$. The exact coefficient is $\sum_{k=0}^n 4^{-(n-k)}\binom{2(n-k)}{n-k}/k!$, and for $n = 10, 100, 1000$ it is $0.506673$, $0.153947$ and $0.0485157$, against $0.484975$, $0.153363$ and $0.0484975$ for $e/\sqrt{\pi n}$. The relative errors $4.5\%$, $0.38\%$ and $0.038\%$ fall like $1/n$, as the next term of the theorem predicts, and Exercise 6 finds that term.

**Example P5.9.16.** The function $f(z) = (1-z)^{-1/2}(1+z)^{-1}$ has two singularities, $\zeta_1 = 1$ with $\alpha_1 = \frac12$, $G_1(z) = (1+z)^{-1}$, and $\zeta_2 = -1$ with $\alpha_2 = 1$, $G_2(z) = (1-z)^{-1/2}$. The larger exponent belongs to $-1$, so the corollary gives $[z^n]f = (-1)^n2^{-1/2} + o(1)$: the coefficients do not tend to $0$ but oscillate near $\pm0.7071$. The more singular point wins even though $f$ is infinite at both. With $m = 3$ the theorem has $r = 1$ and the error is $o(n^{-1})$. The terms at $-1$ add up to exactly $(-1)^n2^{-1/2}$, and the term at $1$ with $k = 0$ is $\frac12\binom{n-1/2}{n} \sim \frac1{2\sqrt{\pi n}}$. The ratio of $a_n - (-1)^n2^{-1/2}$ to $1/(2\sqrt{\pi n})$ is $0.9636$, $0.99626$ and $0.99963$ at $n = 10$, $100$ and $1000$.

The weakness of the corollary is that the leading terms of several singularities with the same exponent can cancel. The function $(1-z^2)^{-1/2}$ has $\alpha_1 = \alpha_2 = \frac12$ at $\pm1$, with $g_{10} = g_{20} = 2^{-1/2}$, and the corollary gives $[z^n]f = \frac{1}{\sqrt{2\pi n}}(1 + (-1)^n) + o(n^{-1/2})$. For odd $n$ it only says $o(n^{-1/2})$, and the truth is $0$; for even $n$ it says $\sqrt{2/(\pi n)}$, and the truth is $4^{-n/2}\binom{n}{n/2}$, which has this size.

### Proof

*Proof of the theorem of Pringsheim.* Suppose that $\rho$ is regular, with $g$ analytic in $|z - \rho| < \varepsilon$, and shrink $\varepsilon$ so that $\varepsilon < \rho$. The functions $f$ and $g$ agree where both are defined, so together they define an analytic function $F$ on $U = \{|z| < \rho\} \cup \{|z - \rho| < \varepsilon\}$. Put $a = \rho - \varepsilon/4$. The disc $|z - a| < \varepsilon/2$ lies in $U$: a point of it with $|z| \ge \rho$ satisfies $|z - \rho| \le |z - a| + |a - \rho| < \varepsilon/2 + \varepsilon/4 < \varepsilon$. By the Taylor expansion of Theorem P5.8.8, applied to the closed disc of radius $7\varepsilon/16$ about $a$, the Taylor series of $F$ at $a$ converges for $|z - a| < 7\varepsilon/16$, and in particular at the real point $x = \rho + \varepsilon/8$, since $x - a = 3\varepsilon/8 < 7\varepsilon/16$. Inside $|z| < \rho$ the derivatives of $f$ come from termwise differentiation, so
$$F^{(k)}(a) = \sum_{n \ge k}a_n\,n(n-1)\cdots(n-k+1)\,a^{n-k} \ge 0,$$
and the convergence at $x$ says that
$$\sum_{k \ge 0}\frac{(x-a)^k}{k!}\sum_{n \ge k}a_n\,n(n-1)\cdots(n-k+1)\,a^{n-k} < \infty.$$
Every term is nonnegative, so the order of summation may be exchanged. Since $\frac{1}{k!}n(n-1)\cdots(n-k+1) = \binom nk$, the sum becomes $\sum_na_n\sum_{k=0}^n\binom nk(x-a)^ka^{n-k} = \sum_na_nx^n$ by the binomial theorem. So $\sum a_nx^n$ converges at $x > \rho$, which contradicts the definition of $\rho$. $\square$

*Proof of Theorem P5.9.7.* The function $(1-z)^{-\alpha} = \exp(-\alpha\operatorname{Log}(1-z))$ is analytic in $|z| < 1$, because $\operatorname{Re}(1-z) > 0$ there. Differentiating, $\frac{d}{dz}(1-z)^{-\alpha} = \alpha(1-z)^{-\alpha-1}$, and by induction the $n$th derivative is $\alpha(\alpha+1)\cdots(\alpha+n-1)(1-z)^{-\alpha-n}$. At $z = 0$ this is $\alpha(\alpha+1)\cdots(\alpha+n-1)$, and Taylor's theorem in the disc $|z| < 1$ gives the series. When $\alpha$ is a non-positive integer one of the factors $\alpha, \alpha+1, \dots, \alpha+n-1$ is $0$ as soon as $n > -\alpha$.

Let $\alpha \notin \{0, -1, -2, \dots\}$. By the functional equation of Theorem P5.4.4 and its continuation to negative arguments, $\Gamma(n+\alpha) = \alpha(\alpha+1)\cdots(\alpha+n-1)\,\Gamma(\alpha)$, which gives the first formula, with $\Gamma(\alpha) \ne 0$. For the asymptotics take $n$ so large that $n + \alpha > 1$ and write, with $\mu$ of Definition P5.4.34,
$$\ln\Gamma(x) = \Bigl(x - \tfrac12\Bigr)\ln x - x + \tfrac12\ln2\pi + \mu(x),\qquad \mu(x) = \frac1{12x} + O(x^{-3})$$
(Theorem P5.4.40 with $m = 1$). Apply this at $x = n + \alpha$ and $x = n + 1$ and subtract; the constants $\frac12\ln 2\pi$ cancel, and $-(n+\alpha) + (n+1) = 1 - \alpha$, so
$$\ln\frac{\Gamma(n+\alpha)}{\Gamma(n+1)} = \Bigl(n+\alpha-\tfrac12\Bigr)\ln(n+\alpha) - \Bigl(n+\tfrac12\Bigr)\ln(n+1) + 1 - \alpha + \mu(n+\alpha) - \mu(n+1).$$
Now $\mu(n+\alpha) - \mu(n+1) = \frac1{12}\bigl(\frac1{n+\alpha} - \frac1{n+1}\bigr) + O(n^{-3}) = O(n^{-2})$. For the two logarithms put $t = 1/n$ and use $\ln(1+u) = u - \frac{u^2}2 + O(u^3)$:
$$\Bigl(n+\alpha-\tfrac12\Bigr)\bigl(\ln n + \alpha t - \tfrac12\alpha^2t^2 + O(t^3)\bigr) = \Bigl(n+\alpha-\tfrac12\Bigr)\ln n + \alpha + \Bigl(\alpha\bigl(\alpha-\tfrac12\bigr) - \tfrac12\alpha^2\Bigr)t + O(t^2),$$
because $n\cdot\alpha t = \alpha$, $n\cdot(-\frac12\alpha^2t^2) = -\frac12\alpha^2t$ and $(\alpha-\frac12)\alpha t$ are the only terms that survive to order $t$. In the same way
$$\Bigl(n+\tfrac12\Bigr)\bigl(\ln n + t - \tfrac12t^2 + O(t^3)\bigr) = \Bigl(n+\tfrac12\Bigr)\ln n + 1 + \Bigl(-\tfrac12 + \tfrac12\Bigr)t + O(t^2).$$
Subtracting, the coefficient of $t$ is $\alpha^2 - \frac12\alpha - \frac12\alpha^2 = \frac12\alpha(\alpha-1)$, and the constants are $\alpha - 1$, which the term $1 - \alpha$ cancels. Hence
$$\ln\frac{\Gamma(n+\alpha)}{\Gamma(n+1)} = (\alpha-1)\ln n + \frac{\alpha(\alpha-1)}{2n} + O(n^{-2}),$$
and exponentiating, with $e^u = 1 + u + O(u^2)$, gives the claim. $\square$

*Proof of the lemma.* Put $\Phi = F^{(r)}$ and $\Phi(z) = \sum_{k \ge 0}c_kz^k$, so that $c_k = \frac{(k+r)!}{k!}[z^{k+r}]F$. For $0 < s < 1$ the coefficient formula of Theorem P5.7.88 gives $c_ks^k = \frac1{2\pi}\int_0^{2\pi}\Phi(se^{i\theta})e^{-ik\theta}\,d\theta$. A function that is continuous on the compact set $|z| \le 1$ is uniformly continuous, so $\Phi(se^{i\theta}) \to \Phi(e^{i\theta})$ uniformly in $\theta$ as $s \to 1$, and
$$c_k = \frac1{2\pi}\int_0^{2\pi}\Phi(e^{i\theta})e^{-ik\theta}\,d\theta.$$
For $k \ge 1$ shift the variable by $\pi/k$. The integrand is periodic, and $e^{-ik(\theta + \pi/k)} = -e^{-ik\theta}$, so $c_k = -\frac1{2\pi}\int\Phi(e^{i(\theta+\pi/k)})e^{-ik\theta}\,d\theta$. Taking the average of the two expressions,
$$|c_k| = \Bigl|\frac1{4\pi}\int_0^{2\pi}\bigl(\Phi(e^{i\theta}) - \Phi(e^{i(\theta+\pi/k)})\bigr)e^{-ik\theta}\,d\theta\Bigr| \le \frac12\max_\theta\bigl|\Phi(e^{i\theta}) - \Phi(e^{i(\theta+\pi/k)})\bigr|,$$
and the maximum tends to $0$ as $k \to \infty$ by uniform continuity. So $c_k \to 0$. Finally $[z^n]F = c_{n-r}\,(n-r)!/n!$ and $(n-r)!/n! = \bigl(n(n-1)\cdots(n-r+1)\bigr)^{-1} \sim n^{-r}$, so $[z^n]F = o(n^{-r})$. $\square$

*Proof of Darboux's theorem.* The idea is to subtract from $f$ the singular parts that are known exactly, and to show that what is left has $r$ continuous derivatives on the closed disc, so that the lemma applies. For each $j$ let
$$S_j(z) = \sum_{k=0}^{m-1}g_{jk}\Bigl(1 - \frac z{\zeta_j}\Bigr)^{k-\alpha_j},$$
with the principal branch. It is analytic on the plane with the ray $\{\zeta_jt : t \ge 1\}$ removed, because $1 - z/\zeta_j$ lies in $(-\infty, 0]$ exactly when $z/\zeta_j \in [1, \infty)$. This ray meets the circle only at $\zeta_j$. By Theorem P5.9.7 with $z$ replaced by $z/\zeta_j$ and $\alpha$ by $\alpha_j - k$, $[z^n](1 - z/\zeta_j)^{k-\alpha_j} = \zeta_j^{-n}\binom{n+\alpha_j-k-1}{n}$. So $[z^n]\sum_jS_j$ is the double sum of the theorem, and it remains to show that $F = f - \sum_jS_j$ has $[z^n]F = o(n^{-r})$.

The function $F$ is analytic in $|z| < 1$. By Lemma P5.9.10 it suffices to show that $F^{(r)}$ has a limit at every point $\xi$ of the circle as $z \to \xi$ within the disc; then $F^{(r)}$ extends continuously to $|z| \le 1$. If $\xi$ is none of the $\zeta_j$, then $f$ is regular at $\xi$ by hypothesis and every $S_j$ is analytic near $\xi$, so $F$ extends analytically across a neighbourhood of $\xi$ and the limit exists. Now let $\xi = \zeta_j$. Near $\zeta_j$ the other singular parts $S_i$ ($i \ne j$) are analytic, and by the choice of the $g_{jk}$,
$$f - S_j = \Bigl(1 - \frac z{\zeta_j}\Bigr)^{-\alpha_j}\Bigl(G_j(z) - \sum_{k<m}g_{jk}\Bigl(1 - \frac z{\zeta_j}\Bigr)^k\Bigr) = \Bigl(1 - \frac z{\zeta_j}\Bigr)^{\beta_j}H_j(z),$$
where $\beta_j = m - \alpha_j$ and $H_j$ is analytic near $\zeta_j$: the bracket is a power series in $w = 1 - z/\zeta_j$ that starts with $w^m$, so the bracket equals $w^mH_j$. By the Leibniz rule the $r$th derivative of $w^{\beta_j}H_j$ is a sum of terms $c\,w^{\beta_j-q}H_j^{(r-q)}$ with $0 \le q \le r$. Since $\beta_j - q \ge \beta_j - r \ge (m - \alpha) - r > 0$ (because $r < m - \alpha$ by the choice of $r$), each term tends to $0$ as $z \to \zeta_j$, so the limit of $F^{(r)}$ at $\zeta_j$ exists and is the limit of $-\sum_{i \ne j}S_i^{(r)}$. Hence Lemma P5.9.10 gives $[z^n]F = o(n^{-r})$. $\square$

*Proof of the corollary.* The term of the theorem with indices $j$ and $k$ is $\zeta_j^{-n}g_{jk}\binom{n+\alpha_j-k-1}{n}$, and by Theorem P5.9.7 it equals $\zeta_j^{-n}g_{jk}\,n^{\alpha_j-k-1}\bigl(1/\Gamma(\alpha_j-k) + O(1/n)\bigr)$, which is $O(n^{\alpha_j-k-1})$ and in particular $o(n^{\alpha-1})$ unless $k = 0$ and $\alpha_j = \alpha$. Take an integer $m$ with $m \ge 2$ and $m > \alpha$, as the theorem requires; then $r = \lceil m - \alpha\rceil - 1 \ge m - \alpha - 1 \ge 1 - \alpha$, so the error of the theorem is $o(n^{-r}) = o(n^{\alpha-1})$. What survives is the term $k = 0$ of each $j$ with $\alpha_j = \alpha$, $\zeta_j^{-n}g_{j0}\,n^{\alpha-1}\bigl(1/\Gamma(\alpha) + O(1/n)\bigr)$, and the $O(1/n)$ is absorbed in the error. For one singularity, $g_{10} = G(\zeta)$. $\square$

### Examples

The corollary needs only the singular form of $f$ at the nearest points of the circle. Here are three further functions, with the quantities that the theorem asks for.

**Example P5.9.17.** For $f(z) = (1 - z - z^2)^{-1/2}$ factor $1 - z - z^2 = (1 - \varphi z)(1 + z/\varphi)$ with $\varphi = (1 + \sqrt5)/2$. The zeros are $1/\varphi = 0.618\ldots$ and $-\varphi$, so the singularity nearest to the origin is $1/\varphi$, with $\alpha = \frac12$, and the factor $(1 + z/\varphi)^{-1/2}$ is analytic there with the value $(1 + \varphi^{-2})^{-1/2}$. Scaling the disc to radius $1$ (replace $z$ by $z/\varphi$ in the theorem) gives
$$[z^n]f \sim \frac{\varphi^n}{\sqrt{\pi n}\,(1+\varphi^{-2})^{1/2}} = \frac{\varphi^{n+1/2}}{5^{1/4}\sqrt{\pi n}},$$
since $1 + \varphi^{-2} = \sqrt5/\varphi$. The estimate is too large, by $1.97\%$ of the exact coefficient at $n = 10$, $0.194\%$ at $n = 100$ and $0.0194\%$ at $n = 1000$. The other zero, of modulus $\varphi > 1/\varphi$, contributes terms of the order of $\varphi^{-n}$ and does not matter: it lies outside the disc of convergence, so Darboux's method never sees it.

**Example P5.9.18.** The function $f(z) = \sqrt{1-z}\,e^z$ has $\alpha = -\frac12$, $G = e^z$ and $g_0 = e$, so $[z^n]f \sim e\,n^{-3/2}/\Gamma(-\frac12) = -\frac{e}{2\sqrt\pi}\,n^{-3/2}$. The coefficients are negative for large $n$ although the constant term of $f$ is $1$. At $n = 10, 100, 1000$ the exact coefficients exceed the estimate in absolute value by $26\%$, $1.9\%$ and $0.19\%$ of the estimate, about $1.9/n$.

**Example P5.9.19.** A pole is the case of an integer $\alpha$. If $f$ has a pole of order $p$ at $1$ and is otherwise analytic on the closed disc, $f(z) = (1-z)^{-p}G(z)$ with $G(1) \ne 0$, then $[z^n]f \sim G(1)\,n^{p-1}/(p-1)!$. For $f(z) = e^{-z}/(1-z)^2$ the estimate is $n/e$, and the exact coefficient is $\sum_{k \le n}(-1)^k(n-k+1)/k!$; Exercise 4 asks for the constant term.

### Exercises

1. [10] Use Theorem P5.9.7 to estimate $[z^{50}](1-z)^{-3/2}$, with and without the $1/n$ correction, and compare with the exact value $(2n+1)4^{-n}\binom{2n}{n}$ at $n = 50$.
2. [M15] Find the singularities on the circle of convergence of $f(z) = (1+z)^{-3/2}(1-z)^{1/3}$, the values of $\alpha_j$ and $g_{j0}$, and the leading term of $[z^n]f$.
3. [M20] Prove that $\binom{n+\alpha-1}{n} = \frac{n^{\alpha-1}}{\Gamma(\alpha)}\Bigl(1 + \frac{\alpha(\alpha-1)}{2n} + \frac{\alpha(\alpha-1)(\alpha-2)(3\alpha-1)}{24n^2} + O(n^{-3})\Bigr)$, and check it for $\alpha = 3$ and $\alpha = \frac12$.
4. [M22] For $f(z) = e^{-z}(1-z)^{-2}$ find $[z^n]f$ in the form $an + b + o(1)$, and compare with the exact values at $n = 10$ and $n = 20$.
5. [M22] Find the asymptotics of $[z^n]\bigl((1-z)^{-1/2}(1+z)^{-1}\bigr)$ for even and odd $n$ separately, through the term of order $n^{-1/2}$.
6. [M25] Take $m = 4$ in Darboux's theorem for $e^z(1-z)^{-1/2}$, write the three terms with $k = 0, 1, 2$, and check numerically at $n = 100$ that the exact coefficient differs from their sum by far less than from the sum of the first two.
7. [M20] The function $f(z) = \ln\frac1{1-z}$ is not of the form that Theorem P5.9.13 requires. Apply Lemma P5.9.10 with $r = 0$ to $F(z) = (1-z)\ln\frac1{1-z}$ instead, state what it gives, and compare with the exact coefficients of $F$.
8. [M24] Let $f(z) = \sum a_nz^n$ have radius $1$, a pole of order $p$ at $z = 1$, and be otherwise analytic in $|z| \le 1$. Prove, by subtracting the principal part at $1$ and without Lemma P5.9.10, that $a_n$ equals a polynomial in $n$ of degree $p - 1$ plus $O(R^{-n})$ for some $R > 1$, and that $a_n = \frac{c}{(p-1)!}\,n^{p-1}(1 + O(1/n))$, where $c = \lim_{z \to 1}(1-z)^pf(z)$.
9. [HM28] Let $f(z) = (1-z)^{-\alpha}G(z)$ with $G$ entire. Prove that for every $r$ the coefficients satisfy the formula of Theorem P5.9.13 with an error $o(n^{-r})$ once $m$ is large enough, and apply this to $f(z) = e^{-z}/(1-z)$, the generating function of $d_n/n!$ for the derangement numbers: show that $d_n/n! = e^{-1} + o(n^{-r})$ for every $r$.
10. [HM30] Show that the lemma cannot be improved to $o(n^{-r-1})$: find an analytic $F$ in $|z| < 1$ with $F^{(r)}$ continuous on the closed disc and $[z^n]F$ not $o(n^{-r-1})$.

### Lean

Mathlib has the binomial series: `Complex.one_add_cpow_hasFPowerSeriesOnBall_zero` says that $(1+x)^a$ is the sum of the series with coefficients $\binom an$ on the unit ball, for every complex $a$, and `binomialSeries_radius_eq_one` says that the radius is exactly $1$ when $a$ is not a natural number. Putting $-z$ for $x$ and $-\alpha$ for $a$ gives the first part of Theorem P5.9.7. Gamma and its functional equation are there too, as `Real.Gamma_add_one`, and the Cauchy-Hadamard formula is `FormalMultilinearSeries.radius_eq_liminf`. What the project does not have is anything about the size of the coefficients: no Stirling expansion for $\Gamma(n+\alpha)/\Gamma(n+1)$, no Pringsheim theorem, no Riemann-Lebesgue lemma for power series (Mathlib has the lemma for Fourier integrals on the line, `Real.tendsto_integral_exp_smul_cocompact`, not for Fourier coefficients on the circle), and no Darboux theorem. So the asymptotic statements of this section are proved on paper only, and they rest on the results of Chapters 7 and 8 about analytic functions, which are not formalised in the project either.

### Notes and history

Darboux published his method in 1878. The loss of powers of $n$ in Lemma P5.9.10, which comes from asking for continuous derivatives, was removed for algebraic and logarithmic singularities by Flajolet and Odlyzko in 1990 with the contour method of the next section.
