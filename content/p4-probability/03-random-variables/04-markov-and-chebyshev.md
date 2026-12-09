---
title: The inequalities of Markov and Chebyshev
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.2, MiUp17:3.1, MiUp17:3.2, MiUp17:3.3]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The inequalities of Markov and Chebyshev

### Statement

Often only the mean and the variance of a cost are known, and the question is how likely a large deviation is. Two inequalities answer it. Their bounds are weak, but they hold for every random variable, so they suffice for many arguments. Markov's inequality uses the mean alone, and Chebyshev's uses the variance as well; each is sharp, and both are applied below to the number of left-to-right maxima in a permutation of $1000$ keys.

**Theorem P4.3.56 (Markov).** Let $X \ge 0$ be a random variable and let $a > 0$. Then $\Pr(X \ge a) \le \dfrac{\mathrm{E}[X]}{a}$.

*Proof.* The idea is to compare $X$ with a simpler variable that has the same tail. At each outcome, $a [X \ge a] \le X$: if $X < a$ the left side is $0$ and $X \ge 0$, and if $X \ge a$ the left side is $a \le X$. Take the mean of both sides. By monotonicity (Theorem P4.3.24) and linearity, $a \Pr(X \ge a) \le \mathrm{E}[X]$. $\square$

Lean: Mathlib proves the form $\varepsilon \cdot \mu\{ \varepsilon \le f \} \le \int f$ for a nonnegative integrable $f$ as `MeasureTheory.mul_meas_ge_le_integral_of_nonneg` (proved in Mathlib).

**Example P4.3.57.** For one die, $\mathrm{E}[R] = \frac72$, so $\Pr(R \ge 5) \le \frac{7/2}{5} = \frac7{10}$. The true value is $\frac13$. For two dice and the sum, $\Pr(S \ge 10) \le \frac{7}{10}$, and the true value is $\frac16$. The bound is weak because it uses only the mean; it cannot tell a variable that is concentrated near $3.5$ from one that is $0$ or $6$.

**Example P4.3.58 (sharpness).** The bound can be attained. Let $X = a$ with probability $p$ and $X = 0$ otherwise. Then $\mathrm{E}[X] = a p$ and $\Pr(X \ge a) = p = \frac{\mathrm{E}[X]}{a}$. For $a = 6$ and $p = \frac13$ the mean is $2$, and the bound $\frac26 = \frac13$ is reached. So no better bound can hold for all variables with the same mean and the same $a$.

A bound on the distance from the mean follows from Markov's inequality applied to a square, and this brings in the variance.

**Theorem P4.3.59 (Chebyshev).** Let $X$ have the mean $\mu$ and the variance $\sigma^2$, and let $t > 0$. Then $\Pr(|X - \mu| \ge t) \le \dfrac{\sigma^2}{t^2}$.

*Proof.* The idea is to turn a statement about distance into one about a nonnegative variable. The variable $(X - \mu)^2$ is not negative, and $|X - \mu| \ge t$ holds exactly when $(X - \mu)^2 \ge t^2$. Apply Theorem P4.3.56 to $(X - \mu)^2$ and $t^2$: $\Pr((X - \mu)^2 \ge t^2) \le \mathrm{E}[(X - \mu)^2] / t^2 = \sigma^2 / t^2$. $\square$

Lean: Mathlib proves Chebyshev's inequality as `ProbabilityTheory.meas_ge_le_variance_div_sq` (proved in Mathlib).

**Example P4.3.60.** For the sum $S$ of two dice, $\mu = 7$ and $\sigma^2 = \frac{35}{6}$. For $t = 4$ the bound is $\frac{35}{96} \approx 0.365$, and the true probability of $|S - 7| \ge 4$ is $\frac{1 + 2 + 2 + 1}{36} = \frac16$. For $t = 3$ the bound is $\frac{35}{54} \approx 0.648$ and the true value is $\frac{12}{36} = \frac13$. In both cases the bound is about twice the truth, the price of knowing only two numbers.

**Example P4.3.61 (sharpness).** Let $0 < \sigma \le t$ and $p = \frac{\sigma^2}{t^2} \le 1$. Let $X = t$ and $X = -t$ with probability $\frac p2$ each, and $X = 0$ otherwise. Then $\mu = 0$, $\mathrm{Var}[X] = p t^2 = \sigma^2$, and $\Pr(|X| \ge t) = p = \frac{\sigma^2}{t^2}$. For $\sigma^2 = \frac14$ and $t = 1$ this is the variable that is $\pm 1$ with probability $\frac18$ each. So Chebyshev's bound cannot be improved for all variables with a given variance.

Chebyshev's inequality gives a first form of the law of large numbers: the proportion of heads in many tosses of a fair coin is near one half.

**Corollary P4.3.62 (the mean of tosses).** Let $X$ be the number of heads in $n$ tosses of a fair coin and let $\varepsilon > 0$. Then $\Pr\left(\left|\frac Xn - \frac12\right| \ge \varepsilon\right) \le \frac{1}{4 n \varepsilon^2}$.

*Proof.* The idea is to apply Chebyshev's inequality with the variance of a sum of independent tosses. The mean of $X$ is $\frac n2$ and the variance is $\frac n4$ by Example P4.3.45. The event is $|X - \frac n2| \ge n \varepsilon$, and Chebyshev's inequality gives $\frac{n/4}{n^2 \varepsilon^2}$. $\square$

**Example P4.3.63.** For $n = 100$ and $\varepsilon = 0.1$ the bound is $\frac14$. The exact value of $\Pr(|X - 50| \ge 10)$ is $0.0569$, from the sum of the binomial terms. The bound is safe and weak by a factor of about $4$. For the error $\varepsilon = 0.01$ and the bound $0.05$, the condition $\frac{1}{4 n \varepsilon^2} \le 0.05$ holds for $n \ge 50000$.

**Example P4.3.64 (left-to-right maxima of $1000$ keys).** Let $L$ be the number of left-to-right maxima of a uniform permutation of $1000$ keys. By Example P4.3.35 and Theorem P4.3.52 the mean is $H_{1000} \approx 7.4855$, and the variance is $H_{1000} - H_{1000}^{(2)} \approx 7.4855 - 1.6439 = 5.8415$. The standard deviation is about $2.417$. Chebyshev's inequality gives $\Pr(|L - 7.4855| \ge 5) \le \frac{5.8415}{25} \approx 0.234$. For $L \ge 15$ the distance from the mean is at least $7.5145$, and the bound is $\frac{5.8415}{56.47} \approx 0.103$. For $L \ge 20$ it is about $0.037$. Markov's inequality gives only $\Pr(L \ge 15) \le \frac{7.4855}{15} \approx 0.499$. So the variance buys a bound about five times better than the mean alone. A scan of $1000$ keys changes the current maximum about $6.5$ times, and at least $14$ changes have a probability of at most $0.103$.

### Proof

Markov's inequality compares $X$ with $a$ times the indicator of $\{X \ge a\}$, and Chebyshev's inequality is Markov's inequality for the square of the distance from the mean. Squaring brings in the variance, and a higher power would bring in a higher moment. The sharpness examples show that an argument that uses only the mean, or only the mean and the variance, cannot give a smaller bound.

### Examples

**Example P4.3.65 (Markov for a count).** A random permutation of $n$ elements has $\mathrm{E}[F] = 1$ fixed point. By Markov's inequality, $\Pr(F \ge k) \le \frac1k$ for every $k \ge 1$. For $n = 4$ the true value of $\Pr(F \ge 2)$ is $\frac{7}{24}$, below $\frac12$.

**Example P4.3.66 (Chebyshev for a count).** For the same $F$ with $\sigma^2 = 1$, $\Pr(|F - 1| \ge t) \le \frac1{t^2}$. For $n = 5$ and $t = 2$ the bound is $\frac14$, and the event $F \ge 3$ has the true probability $\frac{10 + 1}{120} = \frac{11}{120}$.

### Exercises

Exercises 1 to 3 try the inequalities on small cases, and Exercise 3 also asks for a variable that attains the bound. Exercise 5 extends the sharpness example of Chebyshev's inequality to any mean. Exercises 4 and 6 compare the bounds with exact values, and Exercises 7 and 8 apply them in the manner of Examples P4.3.64 and P4.3.63.

1. [M10] A random variable $X \ge 0$ has the mean $2$. Bound $\Pr(X \ge 6)$ and give a variable for which the bound is reached.
2. [M15] For the sum of two dice, find the Chebyshev bound and the exact value of $\Pr(|S - 7| \ge 3)$.
3. [M20] Prove that $\Pr(|X| \ge a) \le \mathrm{E}[X^2] / a^2$ for $a > 0$, and find a variable for which it is reached.
4. [M20] Find the exact value of $\Pr(|X - 50| \ge 10)$ for the number of heads in $100$ tosses of a fair coin, as a decimal to four places, and compare it with the Chebyshev bound.
5. [M25] For $0 < \sigma \le t$ and any mean $\mu$, give a variable with the mean $\mu$ and the variance $\sigma^2$ such that $\Pr(|X - \mu| \ge t) = \sigma^2 / t^2$.
6. [M20] For $n = 5$, find $\Pr(F \ge 3)$ for the number of fixed points of a random permutation from the counts $44, 45, 20, 10, 0, 1$, and compare it with the bounds of Markov and Chebyshev.
7. [M22] For a random permutation of $1000$ keys, give a Chebyshev bound on the probability that the number of left-to-right maxima is at least $15$.
8. [M25] Use Corollary P4.3.62 to find how many tosses of a fair coin make the proportion of heads differ from $\frac12$ by at least $0.01$ with probability at most $0.05$.

### Lean

Mathlib proves both inequalities for general measures (proved in Mathlib). The project's Lean files define the mean and the variance of a finite distribution through its generating function, with the formulas $G'(1)$ and $G''(1) + G'(1) - G'(1)^2$, but they do not state Chebyshev's inequality for the finite average. A statement would say that the average of the indicator of $|X - \mu| \ge t$ is at most the average of $(X - \mu)^2$ divided by $t^2$, and it would follow from the pointwise inequality and additivity of the average.

### Notes and history

Chebyshev published his inequality in 1867 as a step toward the law of large numbers, and Bienaymé had stated it in 1853. The inequality that now has Markov's name is the simpler step on which the proof of Chebyshev's rests. In the analysis of algorithms, TAOCP reports a cost by its mean and its standard deviation, as in Section 1.2.10, and the inequality of Chebyshev turns these two numbers into a guarantee. Chapters 6 to 9 of this volume use the bounds in the analysis of hashing and of random walks. `GKP94` Section 8.2 and `MiUp17` Sections 3.1 to 3.3 treat the same ground with other examples.
