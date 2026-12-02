---
title: The moment method
sources: [MiUp17, Knu97]
reads_with: [MiUp17:3.2, MiUp17:4.1]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The moment method

### Statement

Chebyshev's inequality (Theorem P4.3.59) says that a variable is unlikely to lie more than a few standard deviations from its mean. For a sum of many independent terms the standard deviation grows like $\sqrt n$ while the mean grows like $n$, so the inequality already gives something real. Its other use runs in the opposite direction and is less obvious: a variable with a large mean and a small variance cannot be zero very often, and that is how one proves that a count, such as the number of collisions of a hash function, is positive. Both uses need only the first two moments, so both are called the moment method.

The first result adds up the variances, which is what makes Chebyshev's inequality strong for sums.

**Theorem P4.7.1 (Chebyshev for sums).** Let $X_1, \dots, X_n$ be pairwise independent random variables with means $\mu_i$ and variances $\sigma_i^2$, and let $S = X_1 + \cdots + X_n$, $\mu = \sum_i \mu_i$, $\sigma^2 = \sum_i \sigma_i^2$. Then for every $t > 0$, $$\Pr(|S - \mu| \ge t) \le \frac{\sigma^2}{t^2}.$$ In particular, if $X$ is the number of successes in $n$ independent trials with success probability $p$ and $q = 1 - p$, then $\Pr(|X - np| \ge t) \le \dfrac{npq}{t^2}$.

Lean: Mathlib has `ProbabilityTheory.IndepFun.variance_sum` for the variance of a sum of pairwise independent variables and `ProbabilityTheory.meas_ge_le_variance_div_sq` for Chebyshev's inequality (proved in Mathlib).

*Proof.* By linearity (Theorem P4.3.23) the mean of $S$ is $\mu$. The variance of a sum of pairwise independent variables is the sum of the variances (Theorem P4.3.44), so $\mathrm{Var}[S] = \sigma^2$. Chebyshev's inequality (Theorem P4.3.59) applied to $S$ gives the first claim. The number of successes is a sum of $n$ independent indicators, each with mean $p$ and variance $pq$, so $\mu = np$ and $\sigma^2 = npq$. $\square$

The bound is easy to test on a case small enough to compute by hand, and it shows how far it can be from the truth.

**Example P4.7.2.** Toss a fair coin $20$ times. The number of heads $X$ has $\mu = 10$ and $\sigma^2 = 5$, so $\Pr(|X - 10| \ge 5) \le \frac{5}{25} = \frac15$. The exact value is the sum of the binomial terms for $X \le 5$ and $X \ge 15$, which is $2 \cdot \frac{1 + 20 + 190 + 1140 + 4845 + 15504}{2^{20}} = \frac{5425}{131072} \approx 0.0414$. The bound is safe and larger than the truth by a factor of almost five.

The factor grows with $n$, and this is the weakness that the rest of the chapter removes.

**Example P4.7.3.** For $n$ tosses of a fair coin and $\varepsilon = 0.1$, the theorem gives $\Pr(|X - n/2| \ge 0.1 n) \le \frac{1}{4 n \varepsilon^2} = \frac{25}{n}$. For $n = 100, 400, 1600$ the bounds are $0.25$, $0.0625$ and $0.0156$. The exact probabilities are $0.0569$, $0.0000743$ and $1.2 \cdot 10^{-15}$. The bound falls by a factor of $4$ each time $n$ is multiplied by $4$, while the truth falls by a factor of about $770$ and then by a factor of about $6 \cdot 10^{10}$. Chebyshev's inequality captures the correct size of the fluctuation, a multiple of $\sqrt n$, and badly overstates how rare a large multiple is.

Now the other direction. A bound on $\Pr(X = 0)$ needs two things: a variable that is not often far below its mean, and a variable whose mean is positive. Chebyshev's inequality with $t = \mu$ gives $\Pr(X = 0) \le \sigma^2/\mu^2$, and a short argument sharpens this.

**Lemma P4.7.4 (Cauchy and Schwarz).** For random variables $U$ and $V$ on a finite probability space, $\mathrm{E}[UV]^2 \le \mathrm{E}[U^2]\,\mathrm{E}[V^2]$.

Lean: Mathlib has `Finset.sum_mul_sq_le_sq_mul_sq` for finite sums, which is the case of a uniform finite space (proved in Mathlib).

*Proof.* If $\mathrm{E}[V^2] = 0$ then $V = 0$ at every outcome of positive weight, so $\mathrm{E}[UV] = 0$ and the claim holds. Otherwise let $\lambda$ be any real number. Since $(U - \lambda V)^2 \ge 0$ at every outcome, linearity and monotonicity (Theorems P4.3.23 and P4.3.24) give $0 \le \mathrm{E}[U^2] - 2\lambda\,\mathrm{E}[UV] + \lambda^2\,\mathrm{E}[V^2]$. Take $\lambda = \mathrm{E}[UV]/\mathrm{E}[V^2]$, which makes the right side $\mathrm{E}[U^2] - \mathrm{E}[UV]^2/\mathrm{E}[V^2]$, and multiply by $\mathrm{E}[V^2]$. $\square$

**Theorem P4.7.5 (the second moment method).** Let $X \ge 0$ be a random variable with $\mu = \mathrm{E}[X] > 0$. Then $$\Pr(X > 0) \ge \frac{\mu^2}{\mathrm{E}[X^2]}, \qquad\text{that is,}\qquad \Pr(X = 0) \le \frac{\mathrm{Var}[X]}{\mathrm{Var}[X] + \mu^2} \le \frac{\mathrm{Var}[X]}{\mu^2}.$$ Equality holds in the first inequality when $X$ takes only the value $0$ and one positive value.

Lean: no statement in the project (not yet stated).

*Proof.* Let $I$ be the indicator of the event $\{X > 0\}$. At each outcome $X = XI$, because $X \ne 0$ only where $I = 1$. So $\mu = \mathrm{E}[XI]$, and the lemma with $U = X$ and $V = I$ gives $\mu^2 \le \mathrm{E}[X^2]\,\mathrm{E}[I^2] = \mathrm{E}[X^2]\Pr(X > 0)$. Since $\mathrm{E}[X^2] \ge \mu^2 > 0$ one may divide, and the first claim follows. Then $\Pr(X = 0) = 1 - \Pr(X > 0) \le 1 - \mu^2/\mathrm{E}[X^2] = \mathrm{Var}[X]/\mathrm{E}[X^2]$, and $\mathrm{E}[X^2] = \mathrm{Var}[X] + \mu^2$ by Theorem P4.3.38, which is the middle form. The last form holds because the denominator $\mathrm{Var}[X] + \mu^2$ is at least $\mu^2$. For equality, let $X = c > 0$ with probability $p$ and $X = 0$ otherwise. Then $\mu = cp$, $\mathrm{E}[X^2] = c^2 p$, and $\mu^2/\mathrm{E}[X^2] = p = \Pr(X > 0)$. $\square$

Compare the two forms on the number of heads in four fair tosses, with $\mu = 2$ and $\mathrm{Var}[X] = 1$. The truth is $\Pr(X = 0) = \frac1{16}$. The last form gives $\frac14$, and the middle form gives $\frac{1}{1 + 4} = \frac15$. The middle form is never worse than the last, and it is never above $1$, while $\sigma^2/\mu^2$ is useless once $\sigma \ge \mu$.

The method has a concrete use in hashing. Hash $n$ keys independently and uniformly into $m$ slots, and call two keys a collision when they land in the same slot. The collision indicators are only pairwise independent, as Example P4.3.55 shows for three keys, but pairwise independence is all that the variance of a sum uses.

**Theorem P4.7.6 (collisions of a hash).** Let $n \ge 2$ keys be hashed independently and uniformly into $m \ge 1$ slots, and let $X$ be the number of pairs of keys in the same slot. Then $\mathrm{E}[X] = \binom n2 / m$, $\mathrm{Var}[X] = \binom n2 \frac1m \bigl(1 - \frac1m\bigr)$, and $$\Pr(\text{no two keys share a slot}) = \Pr(X = 0) \le \frac{m - 1}{m - 1 + \binom n2}.$$ In particular, if $\binom n2 \ge m - 1$ then two keys share a slot with probability at least $\frac12$.

Lean: no statement in the project (not yet stated).

*Proof.* For a pair $\{i, j\}$ of keys let $C_{ij}$ be the indicator of the event $h(i) = h(j)$. Given $h(i)$, the key $j$ must hit one slot out of $m$, so $\Pr(C_{ij} = 1) = \frac1m$ and $\mathrm{Var}[C_{ij}] = \frac1m(1 - \frac1m)$. Take two different pairs. If they have no key in common, the four hash values are independent and so are the two events. If they share a key, the pairs are $\{i, j\}$ and $\{i, k\}$ with three different keys, and $\Pr(h(i) = h(j) = h(k)) = m \cdot \frac1{m^3} = \frac1{m^2}$, which is the product of the two probabilities. So the indicators are pairwise independent, and $X = \sum C_{ij}$ over the $\binom n2$ pairs has the stated mean and variance by Theorem P4.3.44. Write $\mu = \binom n2/m$, so that $\mathrm{Var}[X] = \mu(1 - \frac1m)$. The second moment method gives $$\Pr(X = 0) \le \frac{\mu (1 - 1/m)}{\mu(1 - 1/m) + \mu^2} = \frac{1 - 1/m}{(1 - 1/m) + \mu},$$ and multiplying numerator and denominator by $m$ gives $\frac{m - 1}{m - 1 + \binom n2}$. If $\binom n2 \ge m - 1$ the fraction is at most $\frac12$. $\square$

**Example P4.7.7.** With $m = 365$ slots the condition $\binom n2 \ge 364$ first holds for $n = 28$, since $\binom{28}2 = 378$ and $\binom{27}2 = 351$. So $28$ keys collide with probability at least $\frac12$. The exact probability of no repeat, from Theorem P4.1.52, is $0.5243$ for $n = 22$ and $0.4927$ for $n = 23$, so the true threshold is $23$. The bound is off by $5$ keys and needs no product of $n$ factors. For $n = 60$ it gives $\frac{364}{364 + 1770} \approx 0.171$ where the truth is $0.0059$: with a mean number of collisions near $4.85$ the count is rarely zero, and two moments cannot see how rarely.

The second use of the method is on the model of balls and bins, which Chapter 6 develops for occupancy and hashing and which Section 7.3 uses again.

**Definition P4.7.8 (balls and bins).** Throw $N$ balls into $m$ bins, each ball independently and uniformly. The outcomes are the $m^N$ functions from balls to bins, all equally likely, and the load $B_b$ of bin $b$ is the number of balls in it. For an integer $k \ge 1$ let $H_k$ be the number of heavy bins, those with load at least $k$.

**Example P4.7.9.** Throw $N = 3$ balls into $m = 2$ bins. The load $B_1$ is $0, 1, 2, 3$ in $1, 3, 3, 1$ of the eight placements, a binomial law. With $k = 2$ exactly one bin is heavy in every placement: the loads are $(0, 3), (1, 2), (2, 1), (3, 0)$, and each has a bin with at least two balls, since two bins hold only three balls and cannot both hold fewer than two.

**Example P4.7.10.** Throw $N = 3$ balls into $m = 3$ bins. Of the $27$ placements, $6$ give the loads $(1, 1, 1)$ in some order of the balls, $18$ give a bin with two balls, one with one ball and an empty one, and $3$ put all balls in one bin. So the largest load is $1, 2, 3$ with probabilities $\frac6{27}, \frac{18}{27}, \frac3{27}$.

The mean and variance of $H_k$ need the probability that one bin is heavy and the probability that two given bins are.

**Theorem P4.7.11 (heavy bins).** Let $m \ge 2$. Put $$b = \sum_{j \ge k} \binom Nj \Bigl(\frac1m\Bigr)^j \Bigl(1 - \frac1m\Bigr)^{N - j}, \qquad r = \sum_{a, c \ge k} \frac{N!}{a!\,c!\,(N - a - c)!} \Bigl(\frac1m\Bigr)^{a + c} \Bigl(1 - \frac2m\Bigr)^{N - a - c},$$ where the second sum runs over all $a, c \ge k$ with $a + c \le N$. Then $b = \Pr(B_1 \ge k)$ and $r = \Pr(B_1 \ge k, B_2 \ge k)$, and $$\mathrm{E}[H_k] = m b, \qquad \mathrm{Var}[H_k] = m b (1 - b) + m (m - 1)(r - b^2).$$ Consequently $$\frac{(mb)^2}{\mathrm{E}[H_k^2]} \le \Pr(\text{some bin has load} \ge k) \le m b.$$

Lean: no statement in the project (not yet stated).

*Proof.* Each ball falls in bin $1$ with probability $\frac1m$, independently, so $B_1$ is the number of successes in $N$ independent trials and has the binomial law (Theorem P4.1.46). Summing its terms for $j \ge k$ gives $b$. For two bins, choose the $a$ balls of bin $1$ and then the $c$ balls of bin $2$ among the others in $\binom Na \binom{N-a}{c} = \frac{N!}{a!\,c!\,(N-a-c)!}$ ways. Each such choice has probability $(\frac1m)^a (\frac1m)^c (1 - \frac2m)^{N-a-c}$, since the remaining balls avoid both bins. Summing over $a, c \ge k$ gives $r$. Let $J_b$ be the indicator of the event $B_b \ge k$. By symmetry between bins, $\mathrm{E}[J_b] = b$, $\mathrm{Var}[J_b] = b(1-b)$, and $\mathrm{Cov}[J_b, J_c] = r - b^2$ for $b \ne c$. Since $H_k = \sum_b J_b$, Theorem P4.3.44 gives $\mathrm{Var}[H_k] = m b(1-b) + m(m-1)(r - b^2)$, because the $m(m-1)$ ordered pairs of bins contribute $2 \sum_{b < c} \mathrm{Cov} = m(m-1)(r - b^2)$. The event that some bin is heavy is $\{H_k > 0\}$. Its probability is at least $(mb)^2/\mathrm{E}[H_k^2]$ by the second moment method, and at most $\mathrm{E}[H_k] = mb$ by Markov's inequality (Theorem P4.3.56) with $a = 1$, as $H_k$ is a non-negative integer. $\square$

The formulas can be checked by listing all placements, which is possible for small $N$ and $m$.

**Example P4.7.12.** Take $N = m = 4$ and $k = 2$. Then $b = \frac{67}{256}$ and $r = \frac{3}{128}$, so $\mathrm{E}[H_2] = \frac{67}{64}$ and $\mathrm{Var}[H_2] = \frac{951}{4096}$. Listing the $256$ placements gives $H_2 = 0, 1, 2$ in $24, 196, 36$ of them. The mean is $\frac{196 + 72}{256} = \frac{67}{64}$ and $\mathrm{E}[H_2^2] = \frac{196 + 144}{256} = \frac{85}{64}$, so the variance is $\frac{85}{64} - \frac{67^2}{64^2} = \frac{951}{4096}$. Two of the counts need no formula: the $24$ placements with no heavy bin are the $4!$ ways to put one ball in each bin, and the $36$ with two heavy bins put two balls in each of two bins, in $\binom42 \cdot \binom42 = 36$ ways. The lower bound is $\frac{(67/64)^2}{85/64} \approx 0.8252$ against the true $\Pr(H_2 \ge 1) = \frac{232}{256} \approx 0.9063$.

**Example P4.7.13.** For $N = m = 6$ and $k = 3$, listing all $46656$ placements gives $H_3 = 0, 1, 2$ in $29520, 16836, 300$ of them. The mean is $\frac{1453}{3888} \approx 0.3737$, below $1$. Chebyshev's form $\sigma^2/\mu^2$ is $1.77$ and tells nothing, but the second moment method gives $\Pr(H_3 = 0) \le 0.6387$, against the true $\frac{205}{324} \approx 0.6327$. When the mean is small the count is nearly an indicator, a variable that takes one positive value, and that is the case of equality in the theorem.

The same two bounds trap the probability that the largest of $100$ loads reaches a given size, when $100$ balls are thrown into $100$ bins.

**Example P4.7.14.** For $N = m = 100$ the formulas give the following. The last column is the exact probability that some bin has load at least $k$, computed from the exponential formula of Exercise 7.3-6.

| $k$ | $\mathrm{E}[H_k]$ | $\mathrm{Var}[H_k]$ | lower bound | upper bound | exact |
|---|---|---|---|---|---|
| 3 | 7.937 | 4.009 | 0.9402 | 1 | 0.99999 |
| 4 | 1.837 | 1.457 | 0.6985 | 1 | 0.8738 |
| 5 | 0.3432 | 0.3222 | 0.2677 | 0.3432 | 0.2984 |
| 6 | 0.05345 | 0.05272 | 0.05141 | 0.05345 | 0.05240 |

For $k = 6$ the two bounds pin the probability between $0.0514$ and $0.0535$. So a largest load of $6$ or more occurs in one run out of nineteen, and the table also shows where the method stops working: for $k = 3$ and $4$ the mean exceeds $1$, the upper bound is vacuous, and the lower bound loses the weight of the many bins that are heavy together.

### Proof

Every result of this section comes from one inequality, $\mathrm{E}[(U - \lambda V)^2] \ge 0$, used twice. With $U = X - \mu$ and $V = 1$ it is the statement that a variance is not negative and underlies Chebyshev's inequality. With $U = X$ and $V$ the indicator of positivity it gives the second moment method. The collision theorem and the heavy bin theorem add nothing to the method; they only supply the mean and the variance, and the work lies in the variance. For collisions the indicators are pairwise independent, so the covariances vanish. For heavy bins the indicators are not independent, since a ball in one bin is not in another, and the covariance $r - b^2$ is computed from the multinomial counts. The covariance $r - b^2$ is negative in every example of this section, because a ball that lies in one bin does not lie in another, and that is why the variance of $H_k$ is smaller than $m b(1-b)$.

### Examples

**Example P4.7.15.** For ten fair dice let $S$ be the sum. Then $\mu = 35$ and $\sigma^2 = 10 \cdot \frac{35}{12} = \frac{175}{6} \approx 29.17$, so Chebyshev's inequality for sums gives $\Pr(|S - 35| \ge 10) \le 0.2917$. The exact value is $\frac{392975}{5038848} \approx 0.0780$, from the product of ten copies of the series of one die (Theorem P4.4.7). The bound is about four times too large.

**Example P4.7.16.** The factor lost by the second moment bound is the same as for Chebyshev. For $n$ fair tosses, $\mu = \frac n2$ and $\mathrm{Var}[X] = \frac n4$, so the middle form gives $\Pr(X = 0) \le \frac{1}{n + 1}$, and the truth is $2^{-n}$. At $n = 10$ the bound is $0.0909$ and the truth is $0.00098$.

### Exercises

Exercises 1 and 2 apply the two theorems to small cases, and Exercise 6 does the same for balls in bins. Exercises 3 and 5 prove two further inequalities by the method of the proofs, Exercise 3 on one side of a deviation and Exercise 5 on a deviation of positive size from below. Exercise 4 shows how much the second moment method loses when the truth is exponentially small, and Exercise 7 finds when it loses nothing.

1. [M15] A fair coin is tossed $36$ times. Find the Chebyshev bound for $\Pr(|X - 18| \ge 6)$, where $X$ is the number of heads, and the exact value as a decimal to four places.
2. [M15] Hash $n$ keys into $m = 1000$ slots. Find the least $n$ for which the theorem on collisions guarantees a collision with probability at least $\frac12$, and find the least $n$ for which the probability of a collision is at least $\frac12$, using Theorem P4.1.52.
3. [M25] Let $X$ have mean $\mu$ and variance $\sigma^2$, and let $t > 0$. Prove Cantelli's inequality $\Pr(X - \mu \ge t) \le \dfrac{\sigma^2}{\sigma^2 + t^2}$. Hint: for $u > 0$ apply Markov's inequality to $(X - \mu + u)^2$ and choose $u$.
4. [M15] For $n$ fair tosses, show that the middle form of the second moment bound gives $\Pr(X = 0) \le \frac1{n+1}$, and compare it with the truth for $n = 10$.
5. [M25] Let $X \ge 0$ and $0 \le \theta \le 1$. Prove that $\Pr(X > \theta \mu) \ge (1 - \theta)^2 \mu^2/\mathrm{E}[X^2]$, where $\mu = \mathrm{E}[X] > 0$. Hint: split $\mathrm{E}[X]$ at the value $\theta\mu$.
6. [M22] For $N = m = 3$ and $k = 2$, find $\mathrm{E}[H_2]$ and $\mathrm{Var}[H_2]$ from the formulas of the theorem on heavy bins, and check them by listing the $27$ placements.
7. [M22] Show that equality holds in the first inequality of the second moment method only if $X$ takes the value $0$ and at most one other value, with probability $1$.

### Lean

Mathlib states Chebyshev's inequality and the additivity of the variance of pairwise independent variables for general measures, and the Cauchy and Schwarz inequality for finite sums, so the first theorem and the lemma are available there. The project does not state the second moment method, the collision bound or the formulas for heavy bins. A statement would use the finite average `TAOCP.avg` over the $m^N$ placements and would follow the proofs above: the lemma applied to the sum over placements gives the inequality, and the indicators are functions on the finite set of placements. The Lean statement would not need measure theory, but it would need the pairwise independence of collision indicators as a counting fact about functions on a finite set.

### Notes and history

Chebyshev's inequality dates from the 1860s, and the one-sided form of Exercise 3 is due to Cantelli. The inequality of Exercise 5 is due to Paley and Zygmund, who proved it in 1932. The second moment method as a way of showing that a random structure exists or that a count is positive became standard in the study of random graphs in the 1960s. Its use for hash functions with only pairwise independence is the idea that lets a short random seed replace a fully random function. TAOCP states the cost of hashing and searching by a mean and a variance, as in Sections 1.2.10 and 6.4, and this section is the first step from those two numbers to a probability. The order follows `MiUp17` Sections 3.2 and 4.1, with different examples.
