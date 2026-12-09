---
title: The probability generating function
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [GKP94:8.3, MiUp17:2.4, SeFl13:3.1]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The probability generating function

### Statement

A random variable that counts something, such as the number of comparisons or the number of swaps, has values in $\{0, 1, 2, \dots\}$, and its distribution is the list $p_k = \Pr(X = k)$. The sum of two independent variables convolves the two lists, which is awkward. Written as the coefficients of power series, the lists turn the convolution into a product, and the question is whether the series lose anything. They do not, as Theorem P4.4.4 shows.

**Definition P4.4.1 (the probability generating function).** Let $X$ be a random variable with values in $\{0, 1, 2, \dots\}$ and let $p_k = \Pr(X = k)$. The probability generating function of $X$ is
$$G_X(z) = \sum_{k \ge 0} p_k z^k = \mathrm{E}[z^X].$$
When $X$ takes finitely many values, $G_X$ is a polynomial. In general it is a power series that converges for $|z| \le 1$, because $\sum p_k = 1$.

The two forms agree: $\mathrm{E}[z^X]$ sums $\Pr(\omega) z^{X(\omega)}$ over the outcomes, and those with $X(\omega) = k$ add up to $p_k z^k$.

**Example P4.4.2 (the sum of two coins).** Let $X$ be the number of heads in two tosses of a coin with head probability $\frac13$. Then $p_0 = \frac49$, $p_1 = \frac49$, $p_2 = \frac19$, and $G_X(z) = \frac{4 + 4z + z^2}{9} = \left(\frac{2 + z}{3}\right)^2$.

**Example P4.4.3 (the larger of two three-sided dice).** Let $M$ be the larger number on two fair dice with faces $1, 2, 3$. Of the nine pairs, $1$, $3$ and $5$ have the maximum $1$, $2$ and $3$. So $G_M(z) = \frac{z + 3z^2 + 5z^3}{9}$, and $G_M(1) = 1$.

Before the series can replace the distribution, it must determine it; three basic facts say so.

**Theorem P4.4.4 (the basic properties).** (a) $G_X(1) = 1$ and $0 \le G_X(z) \le 1$ for $0 \le z \le 1$. (b) If $X$ and $Y$ have the same series $G_X(z) = G_Y(z)$ for all $z$ in $[0, 1)$, then $X$ and $Y$ have the same distribution. (c) For an integer $b \ge 0$, $G_{X + b}(z) = z^b G_X(z)$.

Part (b) makes the series a faithful copy of the distribution, and later proofs use it to identify a law from its series. Its proof lets $z$ shrink to $0$, so that the lowest differing coefficient dominates.

*Proof.* (a) $G_X(1) = \sum p_k = 1$. For $0 \le z \le 1$ each term satisfies $0 \le p_k z^k \le p_k$, so the sum lies between $0$ and $1$. (c) The variable $X + b$ takes the value $k + b$ with probability $p_k$, so $G_{X+b}(z) = \sum p_k z^{k + b}$.

(b) Let $q_k = \Pr(Y = k)$ and $r_k = p_k - q_k$. Then $H(z) = \sum r_k z^k$ is $0$ on $[0, 1)$, and $\sum |r_k| \le 2$. Suppose some $r_k \ne 0$, and let $j$ be the least such $k$. For $0 < z < 1$, $0 = H(z) / z^j = r_j + \sum_{k > j} r_k z^{k - j}$. The absolute value of the sum is at most $z \sum |r_k| \le 2z$, which tends to $0$ when $z \to 0$. So $r_j = 0$, which is a contradiction. Hence all $r_k$ vanish. $\square$

Lean: Mathlib has the polynomial ring `Polynomial` with `Polynomial.eval` and `Polynomial.coeff`, and the power series ring `PowerSeries`. The project defines the series of the number of changes of the maximum in Algorithm 1.2.10M (the number of left-to-right maxima minus one) as `TAOCP.S1_2_10.pgf` and proves its value at $1$ as `TAOCP.S1_2_10.eq11`.

**Example P4.4.5 (equal series).** The variable $Y$ that is $0$ with probability $\frac14$, $1$ with probability $\frac12$ and $2$ with probability $\frac14$ has $G_Y(z) = \left(\frac{1 + z}{2}\right)^2$. By Theorem P4.4.4 (b) no other distribution has this series, so $Y$ has the law of the number of heads in two fair tosses.

**Example P4.4.6 (the shift).** Let $T$ be the number of tails in $3$ tosses of a fair coin, so $G_T(z) = \frac{(1 + z)^3}{8}$. The number $T + 2$ has $G_{T + 2}(z) = \frac{z^2 (1 + z)^3}{8} = \frac{z^2 + 3z^3 + 3z^4 + z^5}{8}$: adding $2$ moves every coefficient up two places.

Now the main use of the series: when independent variables add, their series multiply.

**Theorem P4.4.7 (the sum of independent variables).** Let $X$ and $Y$ be independent variables with values in $\{0, 1, 2, \dots\}$. Then $G_{X + Y}(z) = G_X(z) \, G_Y(z)$. For independent $X_1, \dots, X_n$, $G_{X_1 + \cdots + X_n} = G_{X_1} \cdots G_{X_n}$. If the $X_i$ have the same law as $X$, then $G_{X_1 + \cdots + X_n} = G_X^n$.

Independence turns the probability of a sum into a convolution, and the product of two series is built from exactly that convolution.

*Proof.* For $n \ge 0$ the event $X + Y = n$ is the disjoint union of the events $X = j, Y = n - j$ for $j = 0, \dots, n$. By independence, $\Pr(X + Y = n) = \sum_{j=0}^{n} p_j q_{n-j}$. This is the coefficient of $z^n$ in the product of the two series, since the product of $\sum p_j z^j$ and $\sum q_k z^k$ collects the terms with $j + k = n$. For the product of $n$ variables, use induction: $X_1 + \cdots + X_{n-1}$ is a function of $X_1, \dots, X_{n-1}$, so it is independent of $X_n$ (Theorem P4.3.14). The last claim is the case of equal factors. $\square$

Lean: the project proves the product rule for the combination of two series with the mean and variance as `TAOCP.S1_2_10.theoremA_mean` and `TAOCP.S1_2_10.theoremA_var`. Mathlib has the multiplication of polynomials as `Polynomial.coeff_mul`.

**Example P4.4.8 (the sum of two dice).** The series of one fair die is $D(z) = \frac{z + z^2 + \cdots + z^6}{6}$. The sum of two dice has $D(z)^2 = \frac{z^2 (1 + z + \cdots + z^5)^2}{36}$. The square of $1 + z + \cdots + z^5$ has the coefficients $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$, so $\Pr(S = 9) = \frac{4}{36}$, the coefficient of $z^7$ in the square. The coefficients add to $36$.

**Example P4.4.9 (three digits).** Let $S$ be the sum of three independent digits, each uniform on $\{0, \dots, 9\}$. Then $G_S(z) = \frac{(1 + z + \cdots + z^9)^3}{1000}$. The coefficient of $z^{13}$ is $75$, so $\Pr(S = 13) = \frac{75}{1000}$. A list of the $1000$ triples confirms the $75$, and Example P4.4.12 finds it without a list.

The most used special case is a sum of identical coin tosses.

**Theorem P4.4.10 (the binomial law).** The number of heads $X$ in $n$ independent tosses of a coin with head probability $p$ and tail probability $q = 1 - p$ has $G_X(z) = (q + pz)^n$, and $\Pr(X = k) = \binom nk p^k q^{n-k}$.

*Proof.* The number of heads is the sum of $n$ independent indicators, each $1$ with probability $p$ and $0$ with probability $q$, so each with the series $q + pz$, and by the product rule the sum has the series $(q + pz)^n$. The binomial theorem expands this as $\sum_k \binom nk q^{n-k} p^k z^k$, and the coefficient is the probability of $k$ heads. $\square$

**Example P4.4.11 (four tosses).** For $n = 4$ and $p = \frac13$, $(q + pz)^4 = \frac{(2 + z)^4}{81} = \frac{16 + 32z + 24z^2 + 8z^3 + z^4}{81}$. So $\Pr(X = 2) = \frac{24}{81} = \frac8{27}$.

**Example P4.4.12 (the coefficient by a closed form).** A single coefficient is often wanted without expanding the whole product. The series of the sum of three digits is $\frac{1}{1000} \left(\frac{1 - z^{10}}{1 - z}\right)^3$. Expand $(1 - z^{10})^3 = 1 - 3z^{10} + \cdots$ and $(1 - z)^{-3} = \sum_m \binom{m + 2}{2} z^m$. The coefficient of $z^{13}$ in the product is $\binom{15}{2} - 3 \binom{5}{2} = 105 - 30 = 75$. The first term counts the solutions of $a + b + c = 13$ in non-negative integers, and the second removes those with a digit of at least $10$.

Tail probabilities $\Pr(X > k)$ are often easier to find than the probabilities themselves, and one division by $1 - z$ links them to the series.

**Theorem P4.4.13 (the tail series).** For a variable $X$ with finitely many values, $\sum_{k \ge 0} \Pr(X > k) z^k = \dfrac{1 - G_X(z)}{1 - z}$.

*Proof.* Multiplying by $1 - z$ takes differences, and the differences of the tail probabilities are the probabilities with the sign changed. Let $t_k = \Pr(X > k)$ and $t_{-1} = 0$. Then $(1 - z) \sum_{k \ge 0} t_k z^k = \sum_{k \ge 0} (t_k - t_{k-1}) z^k$. For $k \ge 1$ the difference is $t_k - t_{k-1} = -\Pr(X = k) = -p_k$. For $k = 0$ it is $t_0 = 1 - p_0$. So the sum is $1 - p_0 - \sum_{k \ge 1} p_k z^k = 1 - G_X(z)$. $\square$

**Example P4.4.14 (the tail of the larger of two dice).** For $M$ above, the tail probabilities $\Pr(M > 0), \Pr(M > 1), \Pr(M > 2)$ are $1$, $\frac89$, $\frac59$. The series is $1 + \frac89 z + \frac59 z^2$. Multiply by $1 - z$ to get $1 - \frac19 z - \frac39 z^2 - \frac59 z^3 = 1 - G_M(z)$.

**Example P4.4.15 (the number of heads in three fair tosses).** The tail probabilities for $k = 0, 1, 2$ are $\frac78$, $\frac12$, $\frac18$. The series $\frac78 + \frac12 z + \frac18 z^2$ times $1 - z$ is $\frac78 + \left(\frac12 - \frac78\right) z + \left(\frac18 - \frac12\right) z^2 - \frac18 z^3 = \frac78 - \frac38 z - \frac38 z^2 - \frac18 z^3$. This is $1 - G(z)$ with $G(z) = \frac{1 + 3z + 3z^2 + z^3}{8}$.

Whether a count is even, or divisible by $3$, asks for the sum of the $p_k$ over a residue class, and evaluating the series at roots of unity picks out that class.

**Theorem P4.4.16 (the parity and the residue of a variable).** For a variable $X$ with finitely many values, $\Pr(X \text{ is even}) = \frac{G_X(1) + G_X(-1)}{2}$. More generally, let $\omega = e^{2\pi i / m}$. Then $\Pr(X \equiv r \pmod m) = \frac1m \sum_{s=0}^{m-1} \omega^{-rs} G_X(\omega^s)$.

*Proof.* The idea is that the powers of a root of unity cancel over a full period, except when the exponent is a multiple of $m$. For an integer $k$, $\sum_{s=0}^{m-1} \omega^{(k - r) s}$ equals $m$ if $k \equiv r \pmod m$, and $0$ otherwise. In the second case $\omega^{k-r} \ne 1$ and the sum is $\frac{\omega^{(k-r)m} - 1}{\omega^{k-r} - 1} = 0$. Multiply by $p_k$ and sum over $k$: $\sum_s \omega^{-rs} G_X(\omega^s) = \sum_k p_k \sum_s \omega^{(k-r)s} = m \Pr(X \equiv r)$. For $m = 2$ and $r = 0$ this is the first formula. $\square$

**Example P4.4.17 (even numbers of heads).** For $5$ tosses with head probability $\frac13$, $G(z) = \left(\frac{2 + z}{3}\right)^5$. Then $G(1) = 1$ and $G(-1) = \frac1{243}$, so $\Pr(\text{even}) = \frac{1 + 1/243}{2} = \frac{122}{243}$. Direct summation of $\binom5k 2^{5-k}/243$ over $k = 0, 2, 4$ gives $\frac{32 + 80 + 10}{243} = \frac{122}{243}$.

**Example P4.4.18 (a count modulo $3$).** Six tosses of a fair coin have $G(z) = \left(\frac{1 + z}{2}\right)^6$. With $\omega = e^{2\pi i / 3}$, $1 + \omega = -\omega^2$, so $G(\omega) = \frac{\omega^{12}}{64} = \frac1{64}$, and the same for $\omega^2$. So $\Pr(X \equiv 0 \pmod 3) = \frac13 \left(1 + \frac2{64}\right) = \frac{22}{64}$. The direct count is $\binom60 + \binom63 + \binom66 = 22$ words out of $64$.

### Proof

The series turns the convolution of a sum of independent variables into a product, and Theorem P4.4.4 (b) says that nothing is lost. The product rule has a hypothesis, and two cases show what it does.

Independence is needed. If $X$ is $0$ or $1$ with probability $\frac12$ each and $Y = X$, then $X + Y = 2X$ has the series $\frac{1 + z^2}{2}$, while $G_X G_Y = \frac{1 + 2z + z^2}{4}$.

Independence is not necessary for the product rule to hold in a particular case. Let $X$ and $Y$ have the joint table, in ninths, $\Pr(X = a, Y = b) = \frac19 n_{ab}$ with $n_{00} = 1$, $n_{02} = 2$, $n_{10} = 2$, $n_{11} = 1$, $n_{21} = 2$, $n_{22} = 1$ and $n_{ab} = 0$ for the other three pairs. Each variable is uniform on $\{0, 1, 2\}$, and the sum has the probabilities $\frac19 (1, 2, 3, 2, 1)$ for $0, \dots, 4$, which are the coefficients of $\left(\frac{1 + z + z^2}{3}\right)^2$. So $G_{X+Y} = G_X G_Y$. The variables are not independent, since $\Pr(X = 0, Y = 1) = 0$ and $\Pr(X = 0) \Pr(Y = 1) = \frac19$. The product rule is a consequence of independence, and the converse fails.

### Examples

**Example P4.4.19 (a sum of indicators with different probabilities).** Three independent indicators have the probabilities $\frac12$, $\frac13$ and $\frac14$ of the value $1$. The series of their sum is $\frac{1 + z}{2} \cdot \frac{2 + z}{3} \cdot \frac{3 + z}{4} = \frac{6 + 11 z + 6 z^2 + z^3}{24}$. So the sum is $0, 1, 2, 3$ with the probabilities $\frac14$, $\frac{11}{24}$, $\frac14$, $\frac1{24}$. These add to $1$.

**Example P4.4.20 (the symmetry of a sum).** Let $S$ be the sum of $3$ independent variables, each uniform on $\{0, 1, 2, 3\}$. The series of $1 + z + z^2 + z^3$ cubed has the coefficients $1, 3, 6, 10, 12, 12, 10, 6, 3, 1$. They read the same from both ends, because $P(z) = (1 + z + z^2 + z^3)^3$ satisfies $z^9 P(1/z) = P(z)$, as each factor does with the exponent $3$ in place of $9$. So $\Pr(S = k) = \Pr(S = 9 - k)$.

### Exercises

Exercises 1, 2 and 7 practise the product rule and the tail series. Exercises 3, 4 and 6 use roots of unity and closed forms, each checked by a count. Exercise 5 generalizes Example P4.4.20, and Exercise 8 asks for the shape of $G_X$ on $[0, 1)$.

1. [10] Find the series of the number of heads in $3$ tosses of a coin with head probability $\frac14$, and the probability of at least two heads.
2. [M15] Let $X$ be the absolute difference of the numbers on two fair dice with faces $1, 2, 3, 4$. Find $G_X$ and the series of the tail probabilities $\Pr(X > k)$, and check the tail theorem on it.
3. [M20] Prove that the number of heads in $6$ fair tosses is $\equiv 0 \pmod 3$ with probability $\frac{11}{32}$ by the roots of unity, and check by a count.
4. [M20] Find the number of $4$-tuples $(a_1, a_2, a_3, a_4)$ with $0 \le a_i \le 5$ and $a_1 + a_2 + a_3 + a_4 = 14$. Use the series, and check by the closed form with binomial coefficients.
5. [M22] Let $X_1, \dots, X_n$ be independent and uniform on $\{0, 1, \dots, m - 1\}$. Prove that $\Pr(S = k) = \Pr(S = n(m - 1) - k)$ for $S = X_1 + \cdots + X_n$.
6. [M15] The number of words of length $n$ over $\{\mathsf a, \mathsf b, \mathsf c\}$ with an even number of letters $\mathsf a$ is $\frac{3^n + 1}{2}$. Prove this by the series of one letter, and give the value for $n = 5$.
7. [M20] Let $X_1, \dots, X_n$ be independent with the same law and $p_0 = \Pr(X_1 = 0)$, $p_1 = \Pr(X_1 = 1)$, $p_2 = \Pr(X_1 = 2)$. Find $\Pr(S = 0)$, $\Pr(S = 1)$ and $\Pr(S = 2)$ for the sum $S$.
8. [M20] Prove that $G_X$ is non-decreasing and convex on $[0, 1)$ for every variable $X$ with values in $\{0, 1, 2, \dots\}$, and prove that it is strictly increasing on $(0, 1)$ unless $\Pr(X = 0) = 1$.

### Lean

Mathlib has polynomials and power series, with the coefficients of a product. For the number of changes of the maximum in Algorithm 1.2.10M, the project defines the series and proves that its value at $1$ is $1$, and proves the mean and variance rules for a product of two series. Its finite average gives the distribution of a variable on a finite space as a count, but it has no series of such a variable.

### Notes and history

De Moivre and Laplace used such series to count the ways of throwing a given total with dice, and the systematic use for sums of independent variables belongs to the nineteenth century. TAOCP Section 1.2.10 uses the series to find the mean and the variance of the number of changes in the maximum search, and Section 5.1.1 uses it for the inversions. The text follows `GKP94` Section 8.3 and `SeFl13` Section 3.1.
