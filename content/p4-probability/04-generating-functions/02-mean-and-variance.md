---
title: Mean, variance and cumulants from the generating function
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [GKP94:8.3, GKP94:8.4, MiUp17:2.4, SeFl13:3.2]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Mean, variance and cumulants from the generating function

### Statement

A mean or a variance needs less than the full distribution. The series of Definition P4.4.1 gives both by two derivatives at $z = 1$, which is the method of TAOCP Section 1.2.10, and when the series is a product of simple factors they are sums over the factors. So the number of left-to-right maxima and the number of inversions of a permutation are analysed with no list of permutations.

**Theorem P4.4.21 (the mean and the variance by derivatives).** Let $X$ be a variable with values in $\{0, 1, 2, \dots\}$ and series $G = G_X$. Then $\mathrm{E}[X] = G'(1)$ and $\mathrm{E}[X(X - 1)] = G''(1)$. If $\mathrm{E}[X^2]$ is finite,
$$\mathrm{Var}[X] = G''(1) + G'(1) - G'(1)^2.$$
When $X$ takes infinitely many values, $G'(1)$ means the limit of $G'(z)$ for $z \to 1$ from below.

*Proof.* The derivatives bring down the factors $k$ and $k(k-1)$ of the moments. For $0 \le z < 1$ the series may be differentiated term by term, so $G'(z) = \sum_{k \ge 1} k p_k z^{k-1}$ and $G''(z) = \sum_{k \ge 2} k (k - 1) p_k z^{k-2}$. Each term is non-negative and does not decrease when $z$ grows. So the sum does not decrease, and it tends to the sum of the terms at $z = 1$, which is $\sum k p_k = \mathrm{E}[X]$ in the first case and $\sum k (k - 1) p_k = \mathrm{E}[X(X-1)]$ in the second. (When $X$ has finitely many values this is the value of the polynomial.) Then $\mathrm{E}[X^2] = G''(1) + G'(1)$, and Theorem P4.3.38 gives $\mathrm{Var}[X] = \mathrm{E}[X^2] - \mathrm{E}[X]^2$. $\square$

The hypothesis on $\mathrm{E}[X^2]$ can fail while the mean exists. For $\Pr(X = k) = c k^{-3}$, $k \ge 1$, the sum $\sum k p_k = c \sum k^{-2}$ is finite but $\sum k^2 p_k = c \sum k^{-1}$ diverges, so $G'(1)$ exists and $G''(z)$ is unbounded as $z \to 1$.

Lean: the project defines `TAOCP.S1_2_10.mean` as $G'(1)$ for a polynomial over $\mathbb{Q}$ and `TAOCP.S1_2_10.var` as $G''(1) + G'(1) - G'(1)^2$, and proves `TAOCP.S1_2_10.eq10_mean`, which says that the mean is the sum of $k$ times the coefficient. Mathlib has `Polynomial.derivative` and `Polynomial.derivative_mul`.

**Example P4.4.22 (one die).** For $D(z) = \frac{z + \cdots + z^6}{6}$, $D'(1) = \frac{1 + 2 + \cdots + 6}{6} = \frac72$ and $D''(1) = \frac{0 + 2 + 6 + 12 + 20 + 30}{6} = \frac{70}{6}$. So $\mathrm{Var} = \frac{70}{6} + \frac72 - \frac{49}4 = \frac{35}{12}$, which is the value found in Section 3.3.

**Example P4.4.23 (the indicator).** For $G(z) = q + pz$, $G'(1) = p$ and $G''(1) = 0$. So $\mathrm{Var} = 0 + p - p^2 = pq$.

The series of a sum is a product, so the next question is what the product does to the two derivatives: means and variances add.

**Theorem P4.4.24 (a product of series).** Let $X$ and $Y$ be independent with series $G$ and $H$. Then the mean of $X + Y$ is $G'(1) + H'(1)$, and the variance is the sum of the two variances.

The proof differentiates the product $GH$ twice and watches the cross terms $2G'(1)H'(1)$ cancel. Independence enters only through Theorem P4.4.7, and it cannot be dropped: for $Y = X$ a fair indicator, $\mathrm{Var}[2X] = 1$, not $\frac14 + \frac14$.

*Proof.* By Theorem P4.4.7 the series of $X + Y$ is $GH$. Differentiate: $(GH)' = G'H + GH'$, and at $z = 1$ with $G(1) = H(1) = 1$ the value is $G'(1) + H'(1)$. For the variance, differentiate again: $(GH)'' = G''H + 2G'H' + GH''$, so $(GH)''(1) = G''(1) + 2G'(1)H'(1) + H''(1)$. Then $(GH)''(1) + (GH)'(1) - (GH)'(1)^2 = G''(1) + 2 G'(1) H'(1) + H''(1) + G'(1) + H'(1) - (G'(1) + H'(1))^2$. The squared sum is $G'(1)^2 + 2 G'(1) H'(1) + H'(1)^2$. The cross terms cancel and the rest is $\mathrm{Var}[X] + \mathrm{Var}[Y]$. $\square$

**Example P4.4.25 (the binomial law).** The series $(q + pz)^n$ has the mean $np$ and the variance $npq$, by $n$ applications of this theorem to $q + pz$. Directly, $G'(1) = np (q + p)^{n-1} = np$ and $G''(1) = n(n-1) p^2$, so $\mathrm{Var} = n(n-1) p^2 + np - n^2 p^2 = np - np^2 = npq$.

**Example P4.4.26 (three indicators).** The indicators of probability $\frac12$, $\frac13$, $\frac14$ have the product series $\frac{6 + 11z + 6z^2 + z^3}{24}$ (Example P4.4.19). The mean is $\frac{11 + 12 + 3}{24} = \frac{13}{12}$, which is also $\frac12 + \frac13 + \frac14$, as the theorem says. The variance is $\frac14 + \frac29 + \frac3{16} = \frac{36 + 32 + 27}{144} = \frac{95}{144}$.

The logarithm turns a product of series into a sum, so with $z = e^t$ the coefficients of $\ln G_X(e^t)$ form a whole sequence of quantities that add for independent variables, of which the mean is the first and the variance the second.

**Definition P4.4.27 (the cumulants).** Let $X$ have finitely many values. The function $M(t) = G_X(e^t) = \mathrm{E}[e^{tX}]$ has $M(0) = 1$, so $\ln M(t)$ is a power series in $t$. Its coefficients define the cumulants $\kappa_r$ by
$$\ln G_X(e^t) = \sum_{r \ge 1} \kappa_r \frac{t^r}{r!}.$$

**Theorem P4.4.28 (the first cumulants).** $\kappa_1 = \mathrm{E}[X]$, $\kappa_2 = \mathrm{Var}[X]$ and $\kappa_3 = \mathrm{E}[(X - \mu)^3]$ with $\mu = \mathrm{E}[X]$. For independent $X$ and $Y$, $\kappa_r(X + Y) = \kappa_r(X) + \kappa_r(Y)$ for every $r$.

*Proof.* The first three cumulants come from expanding the logarithm, and additivity from the logarithm of a product. Write $m_r = \mathrm{E}[X^r]$, so $M(t) = 1 + u$ with $u = m_1 t + m_2 \frac{t^2}{2} + m_3 \frac{t^3}{6} + \cdots$. Then $\ln(1 + u) = u - \frac{u^2}2 + \frac{u^3}3 - \cdots$. The coefficient of $t$ is $m_1$. The coefficient of $t^2$ is $\frac{m_2}{2} - \frac{m_1^2}{2}$, so $\kappa_2 = m_2 - m_1^2$. The coefficient of $t^3$ is $\frac{m_3}{6} - \frac{m_1 m_2}{2} + \frac{m_1^3}{3}$, so $\kappa_3 = m_3 - 3 m_1 m_2 + 2 m_1^3$. Expanding $\mathrm{E}[(X - \mu)^3] = m_3 - 3 \mu m_2 + 3 \mu^2 m_1 - \mu^3$ with $\mu = m_1$ gives the same number. For a sum, $G_{X+Y}(e^t) = G_X(e^t) G_Y(e^t)$ by the product rule, and the logarithm of a product is the sum of the logarithms. Comparing coefficients gives the additivity. $\square$

**Example P4.4.29 (the indicator).** For $G(z) = q + pz$, $\kappa_3 = \mathrm{E}[(X - p)^3] = p q^3 - q p^3 = pq (q^2 - p^2) = pq (q - p)$. For $p = \frac13$ this is $\frac29 \cdot \frac13 = \frac2{27}$. The binomial law with $n = 6$ and $p = \frac13$ has $\kappa_3 = 6 \cdot \frac2{27} = \frac49$, and the sum $\sum_k (k - 2)^3 \Pr(X = k)$ over the seven probabilities gives the same $\frac49$, which is positive because the long tail of the law lies on the right.

**Example P4.4.30 (a symmetric variable).** A variable that is uniform on $\{0, 1, \dots, k - 1\}$ has a distribution that is unchanged by $x \mapsto k - 1 - x$. So $X - \mu$ and $\mu - X$ have the same law, $\mathrm{E}[(X - \mu)^3] = 0$, and $\kappa_3 = 0$.

Two statistics of a permutation now show the method. In each the work is to find independent variables whose sum is the statistic; the series is then a product at once.

**Theorem P4.4.31 (left-to-right maxima).** Let $L_n$ be the number of left-to-right maxima of a uniform permutation of $\{1, \dots, n\}$. Then
$$G_{L_n}(z) = \prod_{k=1}^{n} \frac{z + k - 1}{k} = \frac{z (z + 1) \cdots (z + n - 1)}{n!}.$$
The coefficient of $z^k$ is $\frac1{n!} {n \brack k}$, where ${n \brack k}$ is the number of permutations with $k$ maxima. The mean is $H_n$ and the variance is $H_n - H_n^{(2)}$.

*Proof.* Whether position $k$ holds a maximum depends only on the relative rank of the $k$th key among the first $k$, and the relative ranks are independent. By Theorem P4.3.52 the number of maxima is the sum of independent indicators $J_1, \dots, J_n$ with $\Pr(J_k = 1) = \frac1k$. The series of $J_k$ is $\frac{k - 1}{k} + \frac1k z$. The product rule gives the formula. By the theorem on products, the mean is $\sum \frac1k = H_n$ and the variance is $\sum \frac1k \left(1 - \frac1k\right) = H_n - H_n^{(2)}$. $\square$

Lean: the project has the series of the number of changes of the maximum in Algorithm 1.2.10M, which is one less than the number of left-to-right maxima, as `TAOCP.S1_2_10.pgf`. It proves the mean $H_n - 1$ of the number of changes as `TAOCP.S1_2_10.eq14` and the variance $H_n - H_n^{(2)}$ as `TAOCP.S1_2_10.eq16_var`. Mathlib has `harmonic`, and `Nat.stirlingFirst` for the Stirling numbers of the first kind.

**Example P4.4.32 (six keys).** For $n = 6$ the numerator is $z (z + 1)(z + 2)(z + 3)(z + 4)(z + 5) = z^6 + 15 z^5 + 85 z^4 + 225 z^3 + 274 z^2 + 120 z$. Listing the $720$ permutations gives the counts $120, 274, 225, 85, 15, 1$ for $1, \dots, 6$ maxima. The mean is $H_6 = \frac{49}{20}$ and the variance is $H_6 - H_6^{(2)} = \frac{49}{20} - \frac{5369}{3600} = \frac{3451}{3600}$.

**Example P4.4.33 (the third cumulant).** For $n = 5$, $\kappa_3 = \sum_{k=1}^5 \frac1k \left(1 - \frac1k\right)\left(1 - \frac2k\right) = \frac{28493}{108000}$ by the additivity and the cumulant of an indicator. The third central moment of the distribution $24, 50, 35, 10, 1$ over $120$ is the same number.

Inversions yield to the same method with a different coding of the permutation, in which every summand is uniform.

**Theorem P4.4.34 (inversions).** Let $I_n$ be the number of inversions of a uniform permutation of $\{1, \dots, n\}$. Then
$$G_{I_n}(z) = \prod_{k=1}^{n} \frac{1 + z + \cdots + z^{k-1}}{k}.$$
The mean is $\frac{n(n-1)}{4}$, the variance is $\frac{n(n-1)(2n+5)}{72}$, and $\kappa_3 = 0$.

*Proof.* The inversion table codes a permutation by independent digits. By Exercise 3.3-5 the number of inversions is $c_1 + \cdots + c_n$, where the $c_k$ are independent and $c_k$ is uniform on $\{0, \dots, k - 1\}$. The series of $c_k$ is $\frac{1 + z + \cdots + z^{k-1}}{k}$, and the product rule gives the formula. The variable $c_k$ has the mean $\frac{k-1}{2}$, so the mean of the sum is $\sum_k \frac{k - 1}{2} = \frac{n(n-1)}{4}$. The variance of $c_k$ is $\frac{k^2 - 1}{12}$, and the sum is the value of Exercise 3.3-5. The third cumulant of each $c_k$ is $0$ by Example P4.4.30, and the cumulants add. $\square$

**Example P4.4.35 (five keys).** The product $(1)(1 + z)(1 + z + z^2)(1 + z + z^2 + z^3)(1 + z + \cdots + z^4)$ has the coefficients $1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1$, of sum $120$. A list of the $120$ permutations gives the same counts. The mean is $5$ and the variance is $\frac{25}{6}$. For $n = 6$ the mean is $\frac{15}2$ and the variance is $\frac{85}{12}$.

**Example P4.4.36 (descents, statement only).** The number of descents of a permutation of $\{1, \dots, n\}$ is the number of positions $i$ with $\sigma_i > \sigma_{i+1}$. A list of the permutations gives, for $n = 4$, the counts $1, 11, 11, 1$ for $0, 1, 2, 3$ descents, and for $n = 5$ the counts $1, 26, 66, 26, 1$ for $0, \dots, 4$. The series for $n = 4$ is $\frac{1 + 11 z + 11 z^2 + z^3}{24}$, with the mean $\frac32$. The series are not derived here; TAOCP Section 5.1.3 treats these counts as the runs of a permutation.

Waiting times and counts of rare events give three more laws. The wait for a first success comes first, since Section 4.3 uses it again.

**Definition P4.4.37 (the geometric law).** A variable $T$ has the geometric law with parameter $p$, $0 < p \le 1$, if $\Pr(T = k) = q^{k-1} p$ for $k = 1, 2, 3, \dots$, with $q = 1 - p$. It is the number of independent trials up to and including the first success, when each trial succeeds with probability $p$.

**Theorem P4.4.38 (the geometric law).** The series is $G_T(z) = \dfrac{pz}{1 - qz}$, the mean is $\frac1p$ and the variance is $\frac{q}{p^2}$.

*Proof.* The series is a geometric series in $qz$, and the derivatives follow by the quotient rule. It is $\sum_{k \ge 1} p q^{k-1} z^k = pz \sum_{j \ge 0} (qz)^j = \frac{pz}{1 - qz}$, and it sums to $1$ at $z = 1$. Its first derivative is $\frac{p (1 - qz) + pz q}{(1 - qz)^2} = \frac{p}{(1 - qz)^2}$, so $G'(1) = \frac{p}{p^2} = \frac1p$. The second derivative is $\frac{2pq}{(1 - qz)^3}$, so $G''(1) = \frac{2q}{p^2}$. Then $\mathrm{Var} = \frac{2q}{p^2} + \frac1p - \frac1{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$. $\square$

**Example P4.4.39 (waiting for a six).** A fair die has $p = \frac16$. The number of rolls up to the first six has the mean $6$ and the variance $\frac{5/6}{1/36} = 30$. The probability that the first six comes at roll $3$ is $\left(\frac56\right)^2 \cdot \frac16 = \frac{25}{216}$.

**Example P4.4.40 (a fair coin).** For $p = \frac12$ the series is $\frac{z}{2 - z}$, the mean is $2$ and the variance is $2$. The probability that the first head comes at toss $5$ or later is $\left(\frac12\right)^4 = \frac1{16}$, the sum of the tail $\sum_{k \ge 5} 2^{-k}$.

**Theorem P4.4.41 (the negative binomial law).** Let $T_r$ be the number of independent trials up to and including the $r$th success. Then $G_{T_r}(z) = \left(\dfrac{pz}{1 - qz}\right)^r$, $\Pr(T_r = k) = \binom{k-1}{r-1} p^r q^{k-r}$ for $k \ge r$, the mean is $\frac rp$ and the variance is $\frac{rq}{p^2}$.

*Proof.* The waiting times between successes are $r$ independent geometric variables, so the series is the $r$th power and the mean and the variance are $r$ times those of one. The coefficient of $z^k$ in $p^r z^r (1 - qz)^{-r}$ is $p^r q^{k-r}$ times the coefficient of $w^{k-r}$ in $(1 - w)^{-r}$. That coefficient is $\binom{k - r + r - 1}{r - 1} = \binom{k-1}{r-1}$ (P2 Chapter 6, the negative binomial series). $\square$

**Example P4.4.42 (three heads).** For $r = 3$ and $p = \frac12$, $\Pr(T_3 = 5) = \binom42 2^{-5} = \frac{6}{32} = \frac3{16}$. A list of the sequences of $5$ tosses with $3$ heads and a head at the last toss has $6$ words. The mean is $6$ and the variance is $6$.

**Example P4.4.43 (a count of words).** The number of binary words of length $7$ with exactly $3$ ones and a one at the end is $\binom{6}{2} = 15$. This is the coefficient in the series of $T_3$ for $k = 7$, $p = \frac12$, multiplied by $2^7$.

The Poisson law counts rare events: many trials, each with a small chance of success. It is a limit of the binomial law.

**Definition P4.4.44 (the Poisson law).** A variable $N$ has the Poisson law with parameter $\mu > 0$ if $\Pr(N = k) = e^{-\mu} \frac{\mu^k}{k!}$ for $k = 0, 1, 2, \dots$.

**Theorem P4.4.45 (the Poisson law).** The series is $G_N(z) = e^{\mu (z - 1)}$, the mean is $\mu$ and the variance is $\mu$. For independent Poisson variables with the parameters $\mu$ and $\nu$ the sum is Poisson with the parameter $\mu + \nu$.

*Proof.* $\sum_k e^{-\mu} \frac{(\mu z)^k}{k!} = e^{-\mu} e^{\mu z}$, which is $1$ at $z = 1$. The derivatives are $G' = \mu G$ and $G'' = \mu^2 G$, so $G'(1) = \mu$, $G''(1) = \mu^2$, and $\mathrm{Var} = \mu^2 + \mu - \mu^2 = \mu$. For the sum, $e^{\mu (z - 1)} e^{\nu (z - 1)} = e^{(\mu + \nu)(z - 1)}$, and Theorem P4.4.4 (b) says that this series belongs to the Poisson law with parameter $\mu + \nu$. $\square$

**Example P4.4.46 (the table of a law).** For $\mu = 2$ the probabilities are $e^{-2} \cdot 1, 2, 2, \frac43, \frac23$ for $k = 0, \dots, 4$. The probability of $0$ is $e^{-2} \approx 0.1353$, and the probability of at least one is $1 - e^{-2} \approx 0.8647$.

**Example P4.4.47 (a sum).** Two independent Poisson variables with parameters $\frac12$ and $\frac32$ give a Poisson variable with parameter $2$, so the probability that their sum is $2$ is $2 e^{-2} \approx 0.2707$.

**Theorem P4.4.48 (the Poisson limit of the binomial law).** For fixed $\mu > 0$ and $k \ge 0$, $\binom nk \left(\frac\mu n\right)^k \left(1 - \frac\mu n\right)^{n-k} \to e^{-\mu} \frac{\mu^k}{k!}$ when $n \to \infty$.

*Proof.* Split the probability into four factors, each with a limit: $\frac{\mu^k}{k!} \cdot \frac{n (n - 1) \cdots (n - k + 1)}{n^k} \cdot \left(1 - \frac\mu n\right)^n \cdot \left(1 - \frac\mu n\right)^{-k}$. The second factor is $\prod_{j=0}^{k-1} \left(1 - \frac jn\right)$, which tends to $1$. The fourth factor tends to $1$. The third factor tends to $e^{-\mu}$, which is the standard limit of $\left(1 + \frac xn\right)^n$. $\square$

**Example P4.4.49 (the speed of the limit).** For $\mu = 3$ and $k = 2$ the limit is $\frac92 e^{-3} \approx 0.224042$. The binomial probability is $0.233474$ for $n = 10$, $0.225153$ for $n = 100$ and $0.224154$ for $n = 1000$.

**Example P4.4.50 (the series).** The series of the binomial law with $p = \frac\mu n$ is $\left(1 + \frac{\mu (z - 1)}{n}\right)^n$, which tends to $e^{\mu (z - 1)}$. This is the series of the Poisson law, in agreement with the theorem.

### Proof

The proofs for the number of maxima and the number of inversions both rest on a bijection (the relative ranks, Theorem P4.3.51) that turns a statistic of a permutation into a sum of independent variables, whose series is then a product. The method is to look for a coding of the objects by independent coordinates in which the statistic is a sum.

The third central moment adds for independent variables, as do all the cumulants, but the fourth central moment does not: the quantity that adds is the fourth cumulant $\kappa_4 = \mathrm{E}[(X - \mu)^4] - 3 \mathrm{Var}[X]^2$. For one fair indicator the fourth central moment is $\frac1{16}$, and for the sum of two independent ones it is $\frac12$, not $\frac18$.

### Examples

**Example P4.4.51 (the series at a point).** For $n = 4$ the series $\frac{z (z + 1)(z + 2)(z + 3)}{24}$ at $z = 2$ is $\frac{2 \cdot 3 \cdot 4 \cdot 5}{24} = 5$. This is $\mathrm{E}[2^{L_4}]$. A list of the $24$ permutations with $6, 11, 6, 1$ having $1, 2, 3, 4$ maxima gives $\frac{2 \cdot 6 + 4 \cdot 11 + 8 \cdot 6 + 16}{24} = \frac{120}{24} = 5$.

**Example P4.4.52 (the geometric tail).** The probability that a geometric variable with parameter $p$ exceeds $m$ is $q^m$. The series of Theorem P4.4.13 for the tail is $\sum_m q^m z^m = \frac{1}{1 - qz}$, and Theorem P4.4.13 gives $\frac{1 - G(z)}{1 - z} = \frac{1 - qz - pz}{(1 - z)(1 - qz)} = \frac1{1 - qz}$. At $z = 1$ the value is $\frac1p$, the mean.

### Exercises

Exercises 1, 2 and 4 apply the derivative rules, and Exercises 3 and 10 the product for inversions. Exercises 5, 7 and 9 draw coefficients, a parity and a recurrence from a series. Exercise 6 asks for the fourth cumulant, and Exercise 8 for the property that characterizes the geometric law.

1. [10] Find the mean and the variance of the number of heads in $10$ tosses of a coin with head probability $\frac15$ from the series.
2. [M15] Find the mean and the variance of the number of left-to-right maxima of a permutation of $8$ keys, as exact fractions.
3. [M20] Find the series of the number of inversions of a permutation of $4$ keys, expand it, and check it against the list of the $24$ permutations by the numbers $1, 3, 5, 6, 5, 3, 1$.
4. [M20] The number of rolls of a fair die up to the first roll that shows a number at most $2$ has which law? Find its series, mean and variance, and the probability that it is at least $4$.
5. [M22] Prove that the series of the negative binomial law with $r = 2$ has the coefficient $(k - 1) p^2 q^{k-2}$, and find $\Pr(T_2 = 6)$ for $p = \frac13$.
6. [M20] Prove that $\kappa_4 = \mathrm{E}[(X - \mu)^4] - 3 \mathrm{Var}[X]^2$, and find $\kappa_4$ of one indicator with $p = \frac12$.
7. [M25] Let $N$ be Poisson with parameter $\mu$. Prove that $\Pr(N \text{ is even}) = \frac{1 + e^{-2\mu}}{2}$ from its series, and find the value for $\mu = 1$ to $4$ decimals.
8. [M25] Prove that the geometric law has no memory: $\Pr(T > m + j \mid T > m) = \Pr(T > j)$ for $m, j \ge 0$ when $\Pr(T > m) > 0$. Prove that a law on $\{1, 2, \dots\}$ with this property for all such $m$ and $j$ is a geometric law.
9. [M15] Prove from the product form of $G_{L_n}$ that the numbers ${n \brack k}$ satisfy ${n+1 \brack k} = n {n \brack k} + {n \brack k-1}$ and that $\sum_k {n \brack k} = n!$.
10. [M25] Find the mean and the variance of the number of inversions of a permutation of $9$ keys, and the probability that it equals its mean $18$.

### Lean

For a polynomial over the rationals, the project defines the mean as $G'(1)$ and the variance as $G''(1) + G'(1) - G'(1)^2$, and proves the rules for the product of two series. For the number of changes of the maximum in Algorithm 1.2.10M it proves the mean $H_n - 1$ and the variance $H_n - H_n^{(2)}$. Mathlib has the harmonic numbers, the Stirling numbers of the first kind, the derivative of a polynomial and the moment generating function of a real random variable. The project defines the cumulant of a real function but proves nothing about it, and has no series of the number of inversions.

### Notes and history

Thiele introduced the cumulants in the nineteenth century under the name half-invariants. The geometric, negative binomial and Poisson laws and their series appear in the work of De Moivre, Pascal and Poisson. TAOCP derives the series of the maxima in Section 1.2.10 and the series of the inversions in Section 5.1.1. The text follows `GKP94` Sections 8.3 and 8.4 and `SeFl13` Section 3.2.
