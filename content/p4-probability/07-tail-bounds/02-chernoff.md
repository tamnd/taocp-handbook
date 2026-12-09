---
title: Chernoff and Hoeffding bounds
sources: [MiUp17, Knu97]
reads_with: [MiUp17:4.1, MiUp17:4.2, MiUp17:4.3, MiUp17:4.5]
requires: [P2.1, P2.6, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Chernoff and Hoeffding bounds

### Statement

Chebyshev's inequality applies Markov's inequality to $(S - \mu)^2$, and the second moment of a sum of independent terms is easy to find because variances add. Markov's inequality may be applied to any increasing function of $S$, and the function $e^{tS}$ has the same virtue: its mean for a sum of independent terms is a product. The parameter $t$ is free, so one chooses it to make the bound as small as possible, and the result is exponentially small in the mean. This is the method of Chernoff.

It needs independence of all the terms at once, which Section 3.1 defined only for two variables.

**Definition P4.7.17 (mutually independent variables).** Random variables $X_1, \dots, X_n$ on the same finite probability space are mutually independent if $$\Pr(X_1 = a_1, \dots, X_n = a_n) = \Pr(X_1 = a_1) \cdots \Pr(X_n = a_n)$$ for all real numbers $a_1, \dots, a_n$.

**Example P4.7.18.** The indicators of the $n$ trials of Definition P4.1.43 are mutually independent, because the probability of any pattern of successes and failures is the product of the probabilities of its terms. So are the hash values $h(1), \dots, h(n)$ of $n$ keys hashed independently and uniformly into $m$ slots: each of the $m^n$ outcomes has probability $m^{-n}$, which is the product of the $n$ factors $\frac1m$.

**Example P4.7.19.** Pairwise independence is weaker. Let $x_1, x_2$ be independent fair bits. The variables $x_1$, $x_2$ and $x_1 \oplus x_2$ are pairwise independent (Example P4.3.46), but $\Pr(x_1 = 1, x_2 = 1, x_1 \oplus x_2 = 1) = 0$, while the product of the three probabilities is $\frac18$. So they are not mutually independent, and the sum $x_1 + x_2 + (x_1 \oplus x_2)$ is $0$ with probability $\frac14$ and $2$ with probability $\frac34$, never $3$, which a sum of three independent fair bits would be with probability $\frac18$.

Mutual independence gives the product rule for any number of variables, by the argument of Theorem P4.3.27.

**Lemma P4.7.20 (the product rule for many variables).** Let $X_1, \dots, X_n$ be mutually independent and let $f_1, \dots, f_n$ be real functions. Then $\mathrm{E}[f_1(X_1) \cdots f_n(X_n)] = \mathrm{E}[f_1(X_1)] \cdots \mathrm{E}[f_n(X_n)]$.

Lean: Mathlib has `ProbabilityTheory.iIndepFun.mgf_sum`, the case $f_i(x) = e^{tx}$, for a family of independent real variables (proved in Mathlib).

*Proof.* Group the outcomes by the values of the $n$ variables, as in Theorem P4.3.20. Then $\mathrm{E}[\prod_i f_i(X_i)] = \sum_{a_1, \dots, a_n} \prod_i f_i(a_i) \Pr(X_1 = a_1, \dots, X_n = a_n)$, and by independence this is $\sum_{a_1, \dots, a_n} \prod_i f_i(a_i) \Pr(X_i = a_i)$. The sum of a product of functions of separate indices is the product of the sums, so the result is $\prod_i \sum_{a} f_i(a) \Pr(X_i = a) = \prod_i \mathrm{E}[f_i(X_i)]$. $\square$

The functions that matter here are the exponentials, and their means have a name.

**Definition P4.7.21 (moment generating function).** For a random variable $X$ on a finite space, $M_X(t) = \mathrm{E}[e^{tX}]$ for real $t$.

**Example P4.7.22.** For an indicator with success probability $p$, $M_X(t) = 1 - p + p e^t$. It is the probability generating function of Section 4.1 evaluated at $z = e^t$, which is how the two are related in general: $M_X(t) = G_X(e^t)$ when $X$ takes values in the non-negative integers.

**Example P4.7.23.** A Poisson variable with parameter $\mu$ has $G(z) = e^{\mu(z - 1)}$ (Theorem P4.4.45), so $M_N(t) = e^{\mu(e^t - 1)}$. This function reappears below as the bound that every sum of independent indicators with mean $\mu$ obeys.

**Corollary P4.7.24 (the generating function of a sum).** If $X_1, \dots, X_n$ are mutually independent and $S = X_1 + \cdots + X_n$, then $M_S(t) = M_{X_1}(t) \cdots M_{X_n}(t)$. In particular, the number of successes in $n$ independent trials with success probability $p$ has $M(t) = (1 - p + p e^t)^n$.

Lean: `ProbabilityTheory.iIndepFun.mgf_sum` (proved in Mathlib).

*Proof.* Since $e^{tS} = \prod_i e^{t X_i}$, the lemma with $f_i(x) = e^{tx}$ gives the product. $\square$

The next step bounds each factor by a function of the mean alone. It uses the shape of $e^{tx}$ on an interval: a convex function lies below its chord.

**Lemma P4.7.25 (the factor of a bounded variable).** Let $0 \le X \le 1$. Then for every real $t$, $$M_X(t) \le 1 + (e^t - 1)\mathrm{E}[X] \le \exp\bigl((e^t - 1)\mathrm{E}[X]\bigr).$$ The first inequality is an equality when $X$ takes only the values $0$ and $1$.

Lean: no statement in the project (not yet stated). Mathlib has `Real.add_one_le_exp` for the second inequality (proved in Mathlib).

*Proof.* The function $x \mapsto e^{tx}$ is convex, so on $[0, 1]$ it lies below its chord from $(0, 1)$ to $(1, e^t)$: $e^{tx} \le 1 + (e^t - 1)x$ for $0 \le x \le 1$. Put $x = X(\omega)$ at each outcome and take the mean to get the first inequality. The second is the inequality $1 + y \le e^y$ for every real $y$, with $y = (e^t - 1)\mathrm{E}[X]$. To prove it, note that $k(y) = e^y - 1 - y$ has $k(0) = 0$ and $k'(y) = e^y - 1$, which is negative for $y < 0$ and positive for $y > 0$; so $k$ falls to its value $0$ at $y = 0$ and then rises, and $k \ge 0$ everywhere. If $X \in \{0, 1\}$ the chord and the function agree at both values, so the first inequality is an equality. $\square$

**Theorem P4.7.26 (the method of Chernoff).** Let $X_1, \dots, X_n$ be mutually independent with $0 \le X_i \le 1$, let $S = \sum X_i$ and $\mu = \mathrm{E}[S]$. For every real $t$, $\mathrm{E}[e^{tS}] \le \exp\bigl((e^t - 1)\mu\bigr)$. Hence, for every real $a$, $$\Pr(S \ge a) \le \exp\bigl(-ta + (e^t - 1)\mu\bigr) \ \text{ for every } t > 0, \qquad \Pr(S \le a) \le \exp\bigl(-ta + (e^t - 1)\mu\bigr) \ \text{ for every } t < 0.$$

Lean: Mathlib has `ProbabilityTheory.measure_ge_le_exp_mul_mgf`, the step from the moment generating function to the upper tail, for a real random variable and $t \ge 0$ (proved in Mathlib).

*Proof.* By the corollary and the lemma, $\mathrm{E}[e^{tS}] = \prod_i M_{X_i}(t) \le \prod_i \exp((e^t - 1)\mathrm{E}[X_i]) = \exp((e^t - 1)\mu)$. For $t > 0$ the event $S \ge a$ is the event $e^{tS} \ge e^{ta}$, and Markov's inequality (Theorem P4.3.56) bounds its probability by $e^{-ta}\mathrm{E}[e^{tS}]$. For $t < 0$ the event $S \le a$ is the event $tS \ge ta$, that is $e^{tS} \ge e^{ta}$, and the same argument applies. $\square$

The right side is smallest where its exponent has zero derivative in $t$. The exponent $-ta + (e^t - 1)\mu$ has derivative $-a + \mu e^t$, which vanishes at $e^t = a/\mu$. With $a = (1 + \delta)\mu$ this is $t = \ln(1 + \delta)$, and with $a = (1 - \delta)\mu$ it is $t = \ln(1 - \delta)$, which has the right sign in each case. Substituting gives the bounds of Chernoff in their standard form.

**Theorem P4.7.27 (Chernoff bounds).** Let $X_1, \dots, X_n$ be mutually independent with values in $[0, 1]$, $S = \sum X_i$ and $\mu = \mathrm{E}[S]$. Let $\delta > 0$.

(a) If $\mu \le \mu_+$ and $\mu_+ > 0$ then $\displaystyle \Pr\bigl(S \ge (1 + \delta)\mu_+\bigr) \le \left(\frac{e^{\delta}}{(1 + \delta)^{1 + \delta}}\right)^{\mu_+}$.

(b) If $\delta < 1$ and $0 < \mu_- \le \mu$ then $\displaystyle \Pr\bigl(S \le (1 - \delta)\mu_-\bigr) \le \left(\frac{e^{-\delta}}{(1 - \delta)^{1 - \delta}}\right)^{\mu_-}$.

In particular, with $\mu_+ = \mu_- = \mu$ these are bounds on the deviation of $S$ from its own mean.

Lean: no statement in the project (not yet stated).

*Proof.* For (a) take $a = (1 + \delta)\mu_+$ and $t = \ln(1 + \delta) > 0$ in the theorem. The exponent is $-(1 + \delta)\mu_+ \ln(1 + \delta) + \delta\mu$, and since $\mu \le \mu_+$ this is at most $\mu_+\bigl(\delta - (1 + \delta)\ln(1 + \delta)\bigr)$, whose exponential is the claim. For (b) take $a = (1 - \delta)\mu_-$ and $t = \ln(1 - \delta) < 0$. Then $e^t - 1 = -\delta$, and since $\mu \ge \mu_-$ the exponent is $-(1 - \delta)\mu_-\ln(1 - \delta) - \delta\mu \le \mu_-\bigl(-\delta - (1 - \delta)\ln(1 - \delta)\bigr)$. $\square$

The reason for $\mu_\pm$ is practical: the mean of a count is often not known exactly, but a bound on it is, and the bounds remain true with the bound in place of the mean.

**Example P4.7.28.** Let $S$ be the number of heads in $20$ tosses of a fair coin, so $\mu = 10$. Take $\delta = 0.6$ in (b): $\Pr(S \le 4) \le \bigl(e^{-0.6}/0.4^{0.4}\bigr)^{10} \approx 0.0968$. The exact value is $\frac{1 + 20 + 190 + 1140 + 4845}{2^{20}} = \frac{6196}{1048576} \approx 0.00591$.

**Example P4.7.29.** Let $S$ count the number of keys that fall in a given slot when $n = 1000$ keys are hashed into $m = 100$ slots, so $\mu = 10$. Take $\delta = 1$ in (a): $\Pr(S \ge 20) \le (e/4)^{10} \approx 0.0210$. The exact value is $\Pr(\mathrm{Bin}(1000, \frac1{100}) \ge 20) \approx 0.00329$. A chain of length $20$ or more has probability below $2.1$ percent in any given slot, and the bound does not need the binomial terms.

The two forms are awkward to compare and to invert, so the next theorem gives forms in which the exponent is a simple expression in $\delta^2\mu$.

**Theorem P4.7.30 (standard forms).** With the hypotheses of the previous theorem, and $\mu > 0$:

(a) $\Pr(S \ge (1 + \delta)\mu) \le e^{-\delta^2\mu/3}$ for $0 < \delta \le 1$;

(b) $\Pr(S \le (1 - \delta)\mu) \le e^{-\delta^2\mu/2}$ for $0 < \delta < 1$;

(c) $\Pr(|S - \mu| \ge \delta\mu) \le 2e^{-\delta^2\mu/3}$ for $0 < \delta < 1$;

(d) $\Pr(S \ge R) \le 2^{-R}$ for every $R \ge 6\mu$.

Lean: no statement in the project (not yet stated).

*Proof.* (a) By the theorem on Chernoff bounds it suffices to show $f(\delta) = \delta - (1 + \delta)\ln(1 + \delta) + \delta^2/3 \le 0$ on $[0, 1]$. Here $f(0) = 0$ and $f'(\delta) = -\ln(1 + \delta) + \frac{2\delta}3$, so $f'(0) = 0$. The second derivative $f''(\delta) = -\frac1{1 + \delta} + \frac23$ is negative for $\delta < \frac12$ and positive for $\delta > \frac12$, so $f'$ decreases on $[0, \frac12]$ and increases on $[\frac12, 1]$. On $[0, \frac12]$ it is therefore at most $f'(0) = 0$, and on $[\frac12, 1]$ it is at most $\max(f'(\frac12), f'(1))$, where $f'(\frac12) < 0$ already and $f'(1) = \frac23 - \ln 2 < 0$ because $\ln 2 > 0.69$. So $f' \le 0$ on $[0, 1]$, and $f$ is non-increasing from $f(0) = 0$.

(b) By the theorem it suffices to show $-\delta - (1 - \delta)\ln(1 - \delta) \le -\delta^2/2$, that is $(1 - \delta)\ln(1 - \delta) \ge -\delta + \delta^2/2$. For $0 < \delta < 1$, $\ln(1 - \delta) = -\sum_{k \ge 1}\delta^k/k$, so $$(1 - \delta)\ln(1 - \delta) = -\sum_{k \ge 1}\frac{\delta^k}{k} + \sum_{k \ge 1}\frac{\delta^{k+1}}{k} = -\delta + \sum_{k \ge 2}\delta^k\Bigl(\frac1{k-1} - \frac1k\Bigr) = -\delta + \sum_{k \ge 2}\frac{\delta^k}{k(k-1)},$$ and the sum is at least its first term $\delta^2/2$.

(c) The event $|S - \mu| \ge \delta\mu$ is the union of the events in (a) and (b), and each has probability at most $e^{-\delta^2\mu/3}$, since $\delta^2/2 \ge \delta^2/3$. Add the two bounds.

(d) Write $R = (1 + \delta)\mu$ with $\delta \ge 5$. The bound of Chernoff in (a) is $e^{\delta\mu}(1 + \delta)^{-(1 + \delta)\mu} = e^{R - \mu}(\mu/R)^R \le (e\mu/R)^R \le (e/6)^R \le 2^{-R}$, because $e/6 < 0.46 < \frac12$. $\square$

**Example P4.7.31.** For $S = \mathrm{Bin}(1000, \frac1{100})$ and $\mu = 10$, form (a) with $\delta = 1$ gives $e^{-10/3} \approx 0.0357$, a little worse than $(e/4)^{10} \approx 0.0210$ of the exact form. Form (d) with $R = 60 = 6\mu$ gives $2^{-60} \approx 8.7 \cdot 10^{-19}$, and the exact $\Pr(S \ge 60)$ is $1.8 \cdot 10^{-27}$, while the unsimplified bound $e^{R - \mu}(\mu/R)^R$ gives $1.1 \cdot 10^{-25}$ and the intermediate $(e\mu/R)^R$ gives $2.3 \cdot 10^{-21}$. Each simplification loses in the exponent, and the simplified forms are easy to invert, as the next example shows.

**Example P4.7.32.** Let $S = \mathrm{Bin}(n, \frac12)$ with $n = 400$, so $\mu = 200$. Part (c) with $\delta = 0.25$ gives $\Pr(S \notin (150, 250)) \le 2e^{-0.0625 \cdot 200/3} = 2e^{-4.17} \approx 0.031$, and Chebyshev's inequality gives $\frac{100}{50^2} = 0.04$. For $\delta = 0.5$ part (c) gives $2e^{-0.25 \cdot 200/3} = 2e^{-16.7} \approx 1.2 \cdot 10^{-7}$ against Chebyshev's $\frac{100}{100^2} = 0.01$. The standard deviation is $10$, so the two deviations are $5$ and $10$ standard deviations. The bounds are close at the first, and the exponential bound is better by a factor of about $10^5$ at the second.

When all the terms have the same mean $p$, nothing forces the multiplicative form of the bound, and a sharper estimate keeps the whole factor $1 - p + pe^t$ of the indicator instead of passing to the exponential. The result is stated with the relative entropy $$D(\alpha \,\|\, p) = \alpha\ln\frac\alpha p + (1 - \alpha)\ln\frac{1 - \alpha}{1 - p}.$$

**Theorem P4.7.33 (Chernoff bound with the relative entropy).** Let $X_1, \dots, X_n$ be mutually independent with values in $[0, 1]$ and $\mathrm{E}[S] = np$ with $0 < p < 1$, where $S = \sum X_i$. Then $$\Pr(S \ge \alpha n) \le e^{-n D(\alpha \| p)} \ \text{ for } p < \alpha < 1, \qquad \Pr(S \le \alpha n) \le e^{-n D(\alpha \| p)} \ \text{ for } 0 < \alpha < p.$$

Lean: no statement in the project (not yet stated).

*Proof.* Let $p_i = \mathrm{E}[X_i]$. By the lemma on bounded variables and the corollary, $\mathrm{E}[e^{tS}] \le \prod_i (1 + (e^t - 1)p_i)$. The factors $y_i = 1 + (e^t - 1)p_i$ are positive, and their arithmetic mean is $A = 1 + (e^t - 1)p > 0$. The inequality $1 + u \le e^u$ of the lemma, with $u = y_i/A - 1$, gives $y_i/A \le e^{y_i/A - 1}$, and the product over $i$ gives $\prod_i y_i/A^n \le e^{\sum_i (y_i/A - 1)} = e^0 = 1$, since the $y_i$ add up to $nA$. So $\prod_i (1 + (e^t - 1)p_i) \le (1 - p + pe^t)^n$: the geometric mean of the factors is at most their arithmetic mean. Markov's inequality gives, for $t > 0$, $\Pr(S \ge \alpha n) \le e^{-t\alpha n}(1 - p + pe^t)^n$, and for $t < 0$ the same bound for $\Pr(S \le \alpha n)$. Choose $e^t = \dfrac{\alpha(1 - p)}{p(1 - \alpha)}$, which exceeds $1$ when $\alpha > p$ and is below $1$ when $\alpha < p$. Then $pe^t = \frac{\alpha(1 - p)}{1 - \alpha}$, so $1 - p + pe^t = \frac{1 - p}{1 - \alpha}$, and the bound is $\left[\left(\frac{p(1 - \alpha)}{\alpha(1 - p)}\right)^{\alpha}\frac{1 - p}{1 - \alpha}\right]^n = \left[\left(\frac p\alpha\right)^{\alpha}\left(\frac{1 - p}{1 - \alpha}\right)^{1 - \alpha}\right]^n = e^{-nD(\alpha \| p)}$. $\square$

As a function of $\alpha$, $D(\alpha \| p)$ vanishes at $\alpha = p$ together with its first derivative, and its second derivative is $1/(\alpha(1 - \alpha))$, so for $\alpha = p + \varepsilon$ with small $\varepsilon$ the exponent is about $n\varepsilon^2/(2p(1-p))$, the exponent that a normal law with the variance of the sum would give. The next bound does not depend on $p$ at all.

**Lemma P4.7.34 (Hoeffding).** Let $a \le X \le b$ and $\mathrm{E}[X] = 0$. Then $\mathrm{E}[e^{sX}] \le e^{s^2(b - a)^2/8}$ for every real $s$.

Lean: Mathlib proves `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc`, which states this lemma for a variable $X$ with values in $[a, b]$ and the centred variable $X - \mathrm{E}[X]$ (proved in Mathlib).

*Proof.* If $X$ is $0$ at every outcome of positive weight there is nothing to prove. Otherwise, since the mean is $0$, the least value $a'$ and the greatest value $b'$ that $X$ takes with positive weight satisfy $a \le a' < 0 < b' \le b$. The bound for $[a', b']$ is at most the bound for $[a, b]$, because $b' - a' \le b - a$, so it suffices to prove the lemma when $a$ and $b$ are themselves values of $X$, with $a < 0 < b$. Convexity of $x \mapsto e^{sx}$ gives, on $[a, b]$, $e^{sx} \le \frac{b - x}{b - a}e^{sa} + \frac{x - a}{b - a}e^{sb}$. Taking the mean and using $\mathrm{E}[X] = 0$, $\mathrm{E}[e^{sX}] \le \frac{b}{b - a}e^{sa} - \frac{a}{b - a}e^{sb}$. Put $\theta = -\frac a{b - a} \in (0, 1)$ and $u = s(b - a)$. Then $\frac b{b - a} = 1 - \theta$, $sa = -\theta u$ and $sb = (1 - \theta)u$, so the bound is $e^{-\theta u}(1 - \theta + \theta e^u) = e^{\varphi(u)}$ with $\varphi(u) = -\theta u + \ln(1 - \theta + \theta e^u)$. Now $\varphi(0) = 0$, $\varphi'(u) = -\theta + w$ with $w = \frac{\theta e^u}{1 - \theta + \theta e^u} \in (0, 1)$, so $\varphi'(0) = 0$, and $\varphi''(u) = \frac{dw}{du} = w(1 - w) \le \frac14$. Integrate twice from $0$. Since $\varphi'(0) = 0$ and $\varphi'' \le \frac14$, one has $\varphi'(v) \le \frac v4$ for $v \ge 0$ and $\varphi'(v) \ge \frac v4$ for $v \le 0$; integrating from $0$ to $u$, in either direction, gives $\varphi(u) = \varphi(u) - \varphi(0) \le \frac{u^2}8$. Since $u^2/8 = s^2(b - a)^2/8$ the lemma follows. $\square$

**Theorem P4.7.35 (Hoeffding's inequality).** Let $X_1, \dots, X_n$ be mutually independent with $a_i \le X_i \le b_i$, let $S = \sum X_i$ and $\mu = \mathrm{E}[S]$, and put $c = \sum_i (b_i - a_i)^2$. Then for every $x > 0$, $$\Pr(S - \mu \ge x) \le e^{-2x^2/c}, \qquad \Pr(S - \mu \le -x) \le e^{-2x^2/c}, \qquad \Pr(|S - \mu| \ge x) \le 2e^{-2x^2/c}.$$

Lean: Mathlib has `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun`, whose constants are $e^{-x^2/(2\sum c_i)}$ with $c_i = ((b_i - a_i)/2)^2$, equal to the bound above (proved in Mathlib).

*Proof.* The centred variable $X_i - \mathrm{E}[X_i]$ has mean $0$ and lies in an interval of length $b_i - a_i$, so Hoeffding's lemma bounds $\mathrm{E}[e^{s(X_i - \mathrm{E}[X_i])}]$ by $e^{s^2(b_i - a_i)^2/8}$. Since $e^{s(S - \mu)} = \prod_i e^{s(X_i - \mathrm{E}[X_i])}$, the product rule for many variables with $f_i(x) = e^{s(x - \mathrm{E}[X_i])}$ gives $\mathrm{E}[e^{s(S - \mu)}] \le e^{s^2c/8}$. For $s > 0$, Markov's inequality gives $\Pr(S - \mu \ge x) \le e^{-sx + s^2c/8}$. The exponent is smallest at $s = 4x/c$, where it equals $-\frac{4x^2}c + \frac{2x^2}c = -\frac{2x^2}c$. The lower tail is the upper tail of the variables $-X_i$, which lie in $[-b_i, -a_i]$ and have the same $c$. The third bound adds the two. $\square$

**Corollary P4.7.36 (estimating a probability).** Let $X$ be the number of successes in $n$ independent trials with the unknown success probability $p$. Then for every $\varepsilon > 0$, $\Pr(|X/n - p| \ge \varepsilon) \le 2e^{-2n\varepsilon^2}$. So $n \ge \dfrac{\ln(2/\eta)}{2\varepsilon^2}$ trials make the error at least $\varepsilon$ have probability at most $\eta$.

Lean: no statement in the project (not yet stated).

*Proof.* Apply Hoeffding's inequality with $a_i = 0$, $b_i = 1$, $c = n$ and $x = n\varepsilon$: the bound is $2e^{-2n^2\varepsilon^2/n}$. $\square$

**Example P4.7.37.** To estimate a probability within $\varepsilon = 0.05$ with confidence $1 - \eta = 0.99$, Hoeffding's corollary asks for $n \ge \frac{\ln 200}{0.005} \approx 1059.7$, so $n = 1060$ trials. Chebyshev's inequality needs $\frac{1}{4n\varepsilon^2} \le \eta$, that is $n \ge 10000$. The exponential bound is nearly ten times more economical. It is still conservative: for $p = \frac12$ the exact probability $\Pr(|X/n - \frac12| \ge 0.05)$ is at most $0.01$ for every $n$ from $681$ to $1100$ (at $n = 670$ it is $0.0096$, at $n = 680$ it is again above $0.01$, because the tail of a lattice law does not fall steadily), so the corollary asks for about $1.6$ times as many trials as $p = \frac12$ needs.

The bounds of this section compare as follows on cases with exact tails. The columns are the exact tail, the bound of Cantelli (Exercise 7.1-3), which is Chebyshev's inequality in one-sided form with $\sigma^2/(\sigma^2 + x^2)$, the multiplicative Chernoff bound of the theorem on Chernoff bounds, the bound with the relative entropy, and Hoeffding's bound.

| tail | exact | Cantelli | Chernoff (a), (b) | entropy | Hoeffding |
|---|---|---|---|---|---|
| $\mathrm{Bin}(10, \frac12)$, $X \ge 8$ | 0.0547 | 0.2174 | 0.4677 | 0.1455 | 0.1653 |
| $\mathrm{Bin}(100, \frac12)$, $X \ge 60$ | 0.02844 | 0.2000 | 0.3909 | 0.1335 | 0.1353 |
| $\mathrm{Bin}(100, \frac12)$, $X \ge 70$ | $3.93 \cdot 10^{-5}$ | 0.0588 | 0.0286 | $2.67 \cdot 10^{-4}$ | $3.35 \cdot 10^{-4}$ |
| $\mathrm{Bin}(20, \frac12)$, $X \le 4$ | 0.00591 | 0.1220 | 0.0968 | 0.0212 | 0.0273 |
| $\mathrm{Bin}(1000, \frac1{100})$, $X \ge 20$ | 0.00329 | 0.0901 | 0.0210 | 0.0200 | 0.8187 |
| $\mathrm{Bin}(1000, \frac1{100})$, $X \le 5$ | 0.0661 | 0.2837 | 0.2156 | 0.2129 | 0.9512 |

Four things stand out. The multiplicative Chernoff bound is weaker than Cantelli's at the moderate deviations of the first two rows, though better in the other four, because it was derived by replacing $1 - p + pe^t$ by $e^{p(e^t - 1)}$, a replacement that loses little only when $p$ is small. The entropy bound keeps the factor, uses the number of terms and is below Cantelli's in every row, by a factor of $220$ in the third. Hoeffding's bound is close to the entropy bound at $p = \frac12$, where the range of a term is its natural scale. Finally Hoeffding's bound sees the range of each term and nothing else, so for the rare successes of the last two rows, where the variance $9.9$ is a hundredth of the range $1000$, it is almost useless, and the bounds that use the mean are close to the truth.

### Proof

Each theorem of the section has the same three steps, and the differences lie in the second. The first step is Markov's inequality applied to $e^{tS}$, which holds for every $t$ of the right sign. The second is a bound for $\mathrm{E}[e^{tS}]$ as a product of one factor per term, by independence, with each factor bounded in terms of what is known about the term: its mean for the bounds of Chernoff, its range for Hoeffding. The third is the choice of $t$, the root of the derivative of the exponent, which gives the exponent in the forms stated. The restriction to values in $[0, 1]$ is not a loss, since a variable with values in $[a, b]$ is rescaled by $(X - a)/(b - a)$, and Hoeffding's lemma shows what range alone can give.

### Examples

**Example P4.7.38.** For ten fair dice the bounds of the section are compared with Chebyshev's inequality at deviation $x$ from the mean $35$. Hoeffding's one-sided bound is $e^{-2x^2/250}$, since each die has range $5$ and $c = 10 \cdot 25 = 250$. Chebyshev's two-sided bound is $\frac{175}{6x^2}$. At $x = 10$ they are $0.4493$ and $0.2917$; at $x = 16$ they are $0.1290$ and $0.1139$; and at $x = 17$ they are $0.0991$ and $0.1009$. From $x = 17$ on Hoeffding wins, and at $x = 30$ it gives $7.5 \cdot 10^{-4}$ against $0.0324$. Hoeffding's constant is that of the worst variable with range $5$, which has the variance $\frac{25}4 = 6.25$, more than twice the $\frac{35}{12} \approx 2.92$ of a die, so the bound wins only from $x = 17$, about $3.1$ standard deviations.

**Example P4.7.39.** A Poisson variable meets the bound of the method of Chernoff with equality in the moment generating function, since $M_N(t) = e^{\mu(e^t - 1)}$ is exactly the function that the lemma on bounded variables produces. For $\mu = 10$ the bound (a) with $\delta = 1$ is again $(e/4)^{10} \approx 0.0210$, and the exact value is $\Pr(N \ge 20) \approx 0.00345$. This is close to the $0.00329$ of the binomial law with the same mean in the example above, in line with the Poisson limit of Theorem P4.4.48, and it shows that the bound loses its factor of six in the passage from the mean of $e^{tS}$ to a tail, since the lemma is exact for a Poisson variable.

### Exercises

Exercises 1 and 6 compute each bound for a small tail, and Exercise 2 tests the lemma on bounded variables. Exercises 3 and 4 prove the bound for the Poisson law and the form of part (a) for $\delta \ge 1$ by the method of the proofs. Exercise 5 shows that the entropy bound contains Hoeffding's, and Exercise 8 proves Hoeffding's lemma for signs by a different route. Exercise 7 uses the corollary to size a sample, and Exercise 9 asks the reader to find where Hoeffding's bound beats Chebyshev's.

1. [M15] For $X \sim \mathrm{Bin}(10, \frac12)$ find $\Pr(X \ge 8)$ exactly, and the bounds of Chebyshev (using the symmetry of the law), of the Chernoff theorem with $\delta = 0.6$, and of Hoeffding.
2. [M15] Let $X$ be uniform on $\{0, \frac12, 1\}$. Find $M_X(1)$, $1 + (e - 1)\mathrm{E}[X]$ and $\exp((e - 1)\mathrm{E}[X])$ and check the two inequalities of the lemma on bounded variables. For which $X$ is the first an equality for all $t$?
3. [M20] Let $N$ have the Poisson law with parameter $\mu$. Prove that $\Pr(N \ge (1 + \delta)\mu) \le (e^{\delta}/(1 + \delta)^{1 + \delta})^{\mu}$ for $\delta > 0$.
4. [M20] Prove that $\Pr(S \ge (1 + \delta)\mu) \le e^{-\delta\mu/3}$ for $\delta \ge 1$, under the hypotheses of the Chernoff theorem.
5. [M25] Prove that $D(\alpha \| p) \ge 2(\alpha - p)^2$ for $0 < \alpha, p < 1$, and deduce that for indicators the entropy bound implies Hoeffding's bound $e^{-2n(\alpha - p)^2}$.
6. [M15] Find the exact value of $\Pr(X \le 4)$ for $X \sim \mathrm{Bin}(20, \frac12)$ and compare it with the relative entropy bound, the bound of part (b) and Hoeffding's bound.
7. [M25] Find the number of trials that Hoeffding's corollary and Chebyshev's inequality each require to estimate an unknown probability within $0.05$ with probability at least $0.99$, and explain why Chebyshev's inequality must be used with $p(1 - p) \le \frac14$.
8. [M20] Prove Hoeffding's lemma for $X = \pm 1$ with probability $\frac12$ each, by showing $\cosh s \le e^{s^2/2}$ from the power series, and deduce $\Pr(S \ge x) \le e^{-x^2/(2n)}$ for a sum $S$ of $n$ independent such signs.
9. [M25] For ten fair dice, find the largest integer deviation $x$ at which Chebyshev's two-sided bound is smaller than Hoeffding's one-sided bound, and explain how the answer depends on the variance of a die.

### Lean

Mathlib has the moment generating function of a real random variable, the formula $M_{S}(t) = \prod M_{X_i}(t)$ for independent variables, the bound $\Pr(X \ge \varepsilon) \le e^{-t\varepsilon}M_X(t)$, Hoeffding's lemma, and Hoeffding's inequality for independent sub-Gaussian variables. It states them for general measure spaces, so applying them to a finite probability space means building a measure from the weights. The project has none of these statements. A finite statement would take the average over a finite set and the exponential of a sum, and the proof would go through the lemma on bounded variables and the inequality of the means. The relative entropy bound and the standard forms (a) to (d) are not in Mathlib; they follow from its Chernoff bound by the real analysis of the proofs above.

### Notes and history

The method of bounding a tail by the mean of an exponential is due to Chernoff, whose 1952 paper gave the exponent of the relative entropy for sums of independent variables. Hoeffding's inequality and his lemma are from his paper of 1963. The three standard forms with the constants $\frac13$, $\frac12$ and $6\mu$ are those used in the analysis of randomized algorithms. TAOCP treats the tails of a distribution in Section 1.2.10, and the bounds of this section are the tools for the kind of tail estimate that it calls for. The bound (a) is often written with $r = 1 + \delta$ as $(e^{r-1}/r^r)^\mu$. The order follows `MiUp17` Sections 4.1 to 4.3 and 4.5, with different examples.
