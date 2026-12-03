---
title: Sums with a peak
follows: "1.2.11.3"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.6, dBr81:4, GrKn90:2.4]
requires: [P2, P3, P5.1, P5.2, P5.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Sums with a peak

### Statement

The sums that TAOCP meets, $\sum_k\binom nk^2x^k$, the partial sums of a row of Pascal's triangle, $\sum_k (1-k^2/n^2)^n$, have terms that rise to a peak and fall away, like the integrand of Section 5.1, but they are sums. Two tools turn them into integrals. One compares the sum with the integral of the same function, at a price that is of the size of the largest term, which is a factor $n^{-1/2}$ smaller than the sum. The other writes the sum as an integral exactly, by a generating function, and applies the theorems of Sections 5.1 and 5.2 with no loss.

The price of the comparison is measured by the total variation of the summand.

**Definition P5.5.30 (total variation).** For a function $\psi$ on an interval $K$, the total variation of $\psi$ on $K$ is
$$V(\psi; K) = \sup\sum_{i=1}^{r}|\psi(t_i) - \psi(t_{i-1})|,$$
where the supremum is over all $r$ and all $t_0 < t_1 < \cdots < t_r$ in $K$. Write $V(\psi) = V(\psi; \mathbb R)$. If $V(\psi) < \infty$, then $\psi$ has bounded variation.

**Example P5.5.31.** If $\psi$ is monotone on $[a, b]$ then every sum in the definition telescopes in absolute value to at most $|\psi(b) - \psi(a)|$ and the choice $t_0 = a$, $t_1 = b$ reaches it, so $V(\psi; [a,b]) = |\psi(b) - \psi(a)|$. For $\psi(t) = t^2$ on $[1, 3]$ it is $8$.

**Example P5.5.32.** If $\psi$ is nonnegative, equal to $0$ outside a bounded interval, nondecreasing up to a point $m$ and nonincreasing after it, then $V(\psi) = 2\psi(m)$: the rise contributes $\psi(m)$ and the fall contributes $\psi(m)$. For $\psi(t) = e^{-t^2}$ this gives $V(\psi) = 2$, while $\sin t$ on $[0, 3\pi]$ rises by $1$, falls by $2$, rises by $2$ and falls by $1$ between its turning points, so its variation is $6$.

Two facts are used. If $\psi$ is continuously differentiable on $K$ then $V(\psi; K) = \int_K|\psi'|$. If $f$ and $g$ are bounded functions of bounded variation then $V(fg) \le \sup|f|\,V(g) + \sup|g|\,V(f)$, because $|f(t)g(t) - f(s)g(s)| \le |f(t)||g(t) - g(s)| + |g(s)||f(t) - f(s)|$ and the terms are summed separately.

**Lemma P5.5.33 (a sum against an integral).** Let $\psi$ be integrable on $\mathbb R$ with $V(\psi) < \infty$. Then $\sum_{k\in\mathbb Z}\psi(k)$ converges absolutely and
$$\Bigl|\sum_{k\in\mathbb Z}\psi(k) - \int_{-\infty}^{\infty}\psi(y)\,dy\Bigr| \le V(\psi).$$
If in addition $\psi \ge 0$ is nondecreasing up to a point $m$ and nonincreasing after it, the bound can be replaced by $\psi(m)$.

Lean: no statement in the project (not yet stated).

**Example P5.5.34.** For $\psi(y) = e^{-y^2/n}$ the lemma gives $|\sum_ke^{-k^2/n} - \sqrt{\pi n}| \le 1$, since the largest term is $\psi(0) = 1$. The actual difference is below $10^{-30}$ for $n = 10$ and $n = 100$, far smaller than the bound.

**Example P5.5.35.** For $\psi(y) = \max(0, 1 - |y|/N)$ with $N$ a positive integer, the sum is $\sum_{|k|<N}(1 - |k|/N) = N$ and the integral is $N$, so the difference is $0$. For $\psi = 1$ on $[\frac1{10}, \frac9{10})$ and $0$ elsewhere, the sum is $0$, the integral is $\frac45$ and the bound $\psi(m) = 1$ is nearly reached.

With the lemma the sums with a peak follow from the integrals.

**Theorem P5.5.36 (a sum with a peak).** Let $J$ be an interval and let $h : J \to \mathbb R$ be continuous and unimodal, which means that it is nondecreasing on $J \cap (-\infty, x_0]$ and nonincreasing on $J \cap [x_0, \infty)$ for some $x_0 \in J$, with $h_0 = h(x_0)$. Let $g$ be bounded on $J$ with bounded variation $V_J(g)$. For $n \ge 1$ put $T(n) = \sum_{k \in \mathbb Z,\ k/n \in J}g(k/n)\,e^{nh(k/n)}$ and $I(n) = \int_Jg\,e^{nh}dx$, assuming that the integral converges absolutely. Then
$$\bigl|T(n) - n\,I(n)\bigr| \le e^{nh_0}\bigl(V_J(g) + 2\sup_J|g|\bigr).$$
If $h$ and $g$ also satisfy the hypotheses of Theorem P5.5.4 with $g(x_0) \ne 0$ and $h''(x_0) = -c$, then
$$T(n) = g(x_0)\,e^{nh_0}\sqrt{\frac{2\pi n}{c}}\,\bigl(1 + o(1)\bigr),$$
and the factor is $1 + O(n^{-1/2})$ if $g$ and $h$ are also smooth near $x_0$ as in Theorem P5.5.19.

Lean: no statement in the project (not yet stated).

**Example P5.5.37.** Let $J = [-1, 1]$, $g = 1$, $h(x) = \ln(1 - x^2)$, so that $T(n) = \sum_{k=-n}^{n}(1 - k^2/n^2)^n$. Here $x_0 = 0$, $h_0 = 0$ and $c = 2$, so $T(n) \sim \sqrt{\pi n}$. The computed relative error $T(n)/\sqrt{\pi n} - 1$ is $-3.56 \cdot 10^{-2}$ for $n = 10$, $-3.73 \cdot 10^{-3}$ for $n = 100$ and $-3.75 \cdot 10^{-4}$ for $n = 1000$. The theorem allows a relative error of order $n^{-1/2}$, and the true error is of order $n^{-1}$ and comes from the correction of Section 5.2 for the integral, not from the sum: with $h_4 = -12$ in the expansion of $\ln(1-x^2)$ and $c = 2$, the correction is $h_4/(8c^2) = -\frac38$, and $-0.375/n$ fits the three values.

**Example P5.5.38.** Let $g = 1$ and $h(x) = -x^2$ on $\mathbb R$. Then $T(n) = \sum_k e^{-k^2/n}$ and the theorem gives $\sqrt{\pi n}$ with an error at most $1$. By the Poisson summation formula the true value is $\sqrt{\pi n}\,(1 + 2e^{-\pi^2n} + 2e^{-4\pi^2n} + \cdots)$, which is not proved here, and the computed values agree with $\sqrt{\pi n}$ to $30$ digits for $n = 10$ and $n = 100$. So the error of the theorem is an upper bound that the smoothness of $g$ and $h$ makes pessimistic by an exponential factor.

The second way to a sum with a peak is a generating function that turns the sum into an integral with no loss.

**Theorem P5.5.39 (the sums $\sum_k\binom nk^2x^k$).** For $x > 0$ put $S_n(x) = \sum_{k=0}^n\binom nk^2x^k$ and $s = \sqrt x$. Then
$$S_n(x) = \frac1{2\pi}\int_{-\pi}^{\pi}\bigl(1 + x + 2\sqrt x\cos\theta\bigr)^n\,d\theta,$$
and
$$S_n(x) = \frac{(1+\sqrt x)^{2n+1}}{2x^{1/4}\sqrt{\pi n}}\Bigl(1 + \frac{x - 4\sqrt x + 1}{16\sqrt x}\cdot\frac1n + O(n^{-2})\Bigr).$$

Lean: no statement in the project (not yet stated).

**Example P5.5.40.** For $x = 1$ the sum is $\binom{2n}n$ (Vandermonde's identity) and the theorem gives $\binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}}\bigl(1 - \frac1{8n} + O(n^{-2})\bigr)$, the formula that Stirling's series also gives. The computed relative errors are

| $x$ | $n$ | one term | two terms |
|---|---|---|---|
| $1$ | $10$ | $-1.242 \cdot 10^{-2}$ | $8.40 \cdot 10^{-5}$ |
| $1$ | $100$ | $-1.249 \cdot 10^{-3}$ | $7.87 \cdot 10^{-7}$ |
| $4$ | $10$ | $-9.113 \cdot 10^{-3}$ | $2.648 \cdot 10^{-4}$ |
| $4$ | $100$ | $-9.351 \cdot 10^{-4}$ | $2.415 \cdot 10^{-6}$ |

**Example P5.5.41.** For $x = 4$ the leading term is $3^{2n+1}/(2\sqrt2\sqrt{\pi n})$ and the correction is $(4 - 8 + 1)/32 = -\frac3{32}$. Since $S_n(x) = x^nS_n(1/x)$ (replace $k$ by $n - k$), the value for $x = \frac14$ is $4^{-n}$ times the value for $x = 4$, and the formula respects this: $(1 + \frac12)^{2n+1}/(2\cdot 2^{-1/2}\sqrt{\pi n}) = 4^{-n}\cdot3^{2n+1}/(2\sqrt2\sqrt{\pi n})$, and the correction $(\frac14 - 2 + 1)/(16\cdot\frac12) = -\frac3{32}$ is the same. The computed relative errors for $x = \frac14$ coincide with those for $x = 4$.

The binomial sums with no second factor have no such integral, and a different peak argument applies: the ratio of consecutive terms is nearly constant on the left of the peak.

**Theorem P5.5.42 (a partial sum of a row).** Let $0 < a < \frac12$ and let $m = m(n)$ be integers with $m/n \to a$. Then
$$\sum_{k=0}^{m}\binom nk = \frac{1-a}{1-2a}\binom nm\,\bigl(1 + o(1)\bigr),\qquad \binom nm = \frac{e^{n\mathcal H(m/n)}}{\sqrt{2\pi n\,\frac mn(1 - \frac mn)}}\bigl(1 + O(n^{-1})\bigr),$$
where $\mathcal H(a) = -a\ln a - (1-a)\ln(1-a)$. In addition, for $0 < a \le \frac12$ and $an$ an integer, $\sum_{k\le an}\binom nk \le e^{n\mathcal H(a)}$.

Lean: no statement in the project (not yet stated).

**Example P5.5.43.** For $n = 100$ and $m = 30$ the sum is $\sum_{k\le30}\binom{100}k = 4.976 \cdot 10^{25}$, whose logarithm to base $2$ is $85.363$, and $e^{n\mathcal H(0.3)} = 2^{88.129}$ is the upper bound. The formula $\frac{0.7}{0.4}\binom{100}{30}$ has relative error $-3.20 \cdot 10^{-2}$, and for $n = 1000$, $m = 300$ and $n = 10000$, $m = 3000$ the errors are $-3.68 \cdot 10^{-3}$ and $-3.74 \cdot 10^{-4}$, of order $1/n$.

**Example P5.5.44.** For $a = \frac14$ the factor is $\frac{3/4}{1/2} = \frac32$: the sum of the first quarter of the row exceeds its last term by half. For $a \to \frac12$ the factor tends to infinity, which signals that the peak of the whole row at $n/2$ is then inside the range of summation; the sum is then of order $2^n$ and a Gaussian integral replaces the geometric series.

### Proof

*Proof of the lemma on a sum against an integral.* Write $\sum_k\psi(k) - \int\psi = \sum_k\int_k^{k+1}\bigl(\psi(k) - \psi(y)\bigr)dy$. For $y \in [k, k+1]$, $|\psi(k) - \psi(y)| \le V(\psi; [k,k+1])$, so the modulus is at most $\sum_kV(\psi;[k,k+1]) \le V(\psi)$, since the variation is additive over adjacent intervals, which follows from the definition by adding the points $k$ to a partition. Absolute convergence of the sum follows in the same way from $|\psi(k)| \le \int_k^{k+1}|\psi| + V(\psi;[k,k+1])$.

For the unimodal case let $j = \lfloor m\rfloor$. If $k \le j - 1$ then $\psi(k) \le \int_k^{k+1}\psi$, and if $k \ge j + 2$ then $\psi(k) \le \int_{k-1}^k\psi$, because $\psi$ is nondecreasing to the left of $m$ and nonincreasing to the right. Thus
$$\sum_{k\ne j,\,j+1}\psi(k) \le \int_{-\infty}^{j}\psi + \int_{j+1}^{\infty}\psi = \int\psi - \int_j^{j+1}\psi,$$
and between $j$ and $j + 1$ the function $\psi$ is at least $\min(\psi(j), \psi(j+1))$ since it is unimodal, so $\psi(j) + \psi(j+1) - \int_j^{j+1}\psi \le \max(\psi(j), \psi(j+1)) \le \psi(m)$. This gives $\sum\psi(k) \le \int\psi + \psi(m)$. In the other direction, if $k + 1 \le j$ then $\int_k^{k+1}\psi \le \psi(k+1)$, and if $k \ge j + 1$ then $\int_k^{k+1}\psi \le \psi(k)$. So $\int_{-\infty}^{j}\psi + \int_{j+1}^\infty\psi \le \sum_{k\le j}\psi(k) + \sum_{k\ge j+1}\psi(k) = \sum\psi(k)$, and $\int\psi = \int_{-\infty}^j + \int_{j}^{j+1} + \int_{j+1}^\infty \le \sum\psi(k) + \psi(m)$, since $\int_j^{j+1}\psi \le \psi(m)$. $\square$

*Proof of the theorem on a sum with a peak.* Let $f_n(x) = e^{nh(x)}$ for $x \in J$ and $f_n(x) = 0$ for $x \notin J$. It is nonnegative, nondecreasing up to $x_0$ and nonincreasing after, so $V(f_n) = 2e^{nh_0}$ as in the second example of the definition, and $\sup f_n = e^{nh_0}$. Let $\tilde g$ be $g$ on $J$ and constant outside, equal to the value of $g$ at the nearest end of $J$ (the limit if the end is not in $J$). Then $V(\tilde g) = V_J(g)$ and $\sup|\tilde g| = \sup_J|g|$. The function $\varphi_n = \tilde gf_n$ equals $ge^{nh}$ on $J$ and $0$ outside, and $V(\varphi_n) \le \sup|\tilde g|\,V(f_n) + \sup f_n\,V(\tilde g) = e^{nh_0}(2\sup_J|g| + V_J(g))$. Apply the lemma to $\psi(y) = \varphi_n(y/n)$, which has $V(\psi) = V(\varphi_n)$ and $\int\psi\,dy = n\int\varphi_n\,dx = nI(n)$, and $\sum_k\psi(k) = T(n)$. This is the first claim.

For the second claim, Theorem P5.5.4 gives $nI(n) = n\,g(x_0)e^{nh_0}\sqrt{2\pi/(nc)}(1 + o(1)) = g(x_0)e^{nh_0}\sqrt{2\pi n/c}\,(1 + o(1))$. The error of the first claim is at most $e^{nh_0}(V_J(g) + 2\sup|g|)$, which is $O(n^{-1/2})$ times $g(x_0)e^{nh_0}\sqrt{2\pi n/c}$, so it is absorbed in the $o(1)$. If $g$ and $h$ are smooth near $x_0$ then $I(n)$ has the factor $1 + O(n^{-1})$ by Theorem P5.5.19, and the total factor is $1 + O(n^{-1/2})$. $\square$

*Proof of the theorem on $\sum_k\binom nk^2x^k$.* The product $(1 + z)^n(1 + x/z)^n$ is $\sum_{i,j}\binom ni\binom njz^{i}x^jz^{-j}$, and the coefficient of $z^0$ is $\sum_k\binom nk^2x^k$ (take $i = j = k$). The coefficient of $z^0$ in a Laurent polynomial $F(z)$ is $\frac1{2\pi}\int_{-\pi}^{\pi}F(\sqrt xe^{i\theta})\,d\theta$, because $\frac1{2\pi}\int_{-\pi}^{\pi}e^{ir\theta}d\theta$ is $1$ for $r = 0$ and $0$ for every other integer $r$. For $z = \sqrt xe^{i\theta}$, $x/z = \sqrt xe^{-i\theta}$, so $F = (1 + \sqrt xe^{i\theta})^n(1 + \sqrt xe^{-i\theta})^n = |1 + \sqrt xe^{i\theta}|^{2n} = (1 + x + 2\sqrt x\cos\theta)^n$. This is the first formula.

Now the integral is $\int e^{nh}g\,d\theta$ with $g = \frac1{2\pi}$ and $h(\theta) = \ln(1 + x + 2s\cos\theta)$, $s = \sqrt x$, on $J = (-\pi, \pi)$. The function $h$ is infinitely differentiable. Since $\cos\theta < 1$ for $\theta \ne 0$ in $J$, $h$ has a unique maximum at $\theta = 0$, with $h_0 = \ln(1 + s)^2 = 2\ln(1+s)$, and $\sup_{|\theta|\ge\delta}h = \ln(1 + x + 2s\cos\delta) < h_0$. Put $b = 2s/(1+s)^2$, so that $1 + x + 2s\cos\theta = (1+s)^2(1 - b(1 - \cos\theta))$. Hence $h(\theta) = h_0 + \ln\bigl(1 - b(1-\cos\theta)\bigr)$. Expanding $1 - \cos\theta = \frac{\theta^2}2 - \frac{\theta^4}{24} + O(\theta^6)$ and $\ln(1 - w) = -w - \frac{w^2}2 + O(w^3)$,
$$h(\theta) - h_0 = -\frac b2\theta^2 + \Bigl(\frac b{24} - \frac{b^2}{8}\Bigr)\theta^4 + O(\theta^6).$$
So $c = -h''(0) = b$, $h'''(0) = 0$ and $h^{(4)}(0) = b - 3b^2$. Theorem P5.5.19 with $g_0 = \frac1{2\pi}$, $g_1 = g_2 = 0$ gives
$$S_n(x) = \frac{e^{nh_0}}{2\pi}\sqrt{\frac{2\pi}{nb}}\Bigl(1 + \frac1n\cdot\frac{h_4}{8c^2} + O(n^{-2})\Bigr),\qquad\frac{h_4}{8c^2} = \frac{1 - 3b}{8b}.$$
Now $e^{nh_0} = (1+s)^{2n}$, and $\frac1{2\pi}\sqrt{2\pi/(nb)} = \frac1{\sqrt{2\pi nb}} = \frac{1+s}{2\sqrt{\pi n}\,s^{1/2}}$ because $2\pi nb = 4\pi ns/(1+s)^2$. And $\frac{1-3b}{8b} = \frac{(1+s)^2 - 6s}{16s} = \frac{1 - 4s + s^2}{16s}$. With $s^2 = x$ and $s^{1/2} = x^{1/4}$ this is the second formula. $\square$

*Proof of the theorem on a partial sum of a row.* Write $t_k = \binom nk$ and $m = m(n)$ with $m/n \to a \in (0, \frac12)$, so that $m < n/2$ for $n$ large. For $1 \le k \le m$, $t_{k-1}/t_k = k/(n - k + 1)$, which increases with $k$, so for $0 \le j \le m$
$$\frac{t_{m-j}}{t_m} = \prod_{i=0}^{j-1}\frac{m - i}{n - m + i + 1} \le \rho_n^j,\qquad\rho_n = \frac{m}{n - m + 1},$$
and $\rho_n \to \rho = a/(1-a) < 1$. For fixed $j$ the product tends to $\rho^j$, because each factor does. Given $\varepsilon > 0$ choose $\rho' $ with $\rho < \rho' < 1$ and $J$ with $\sum_{j\ge J}\rho'^j < \varepsilon$; for $n$ large $\rho_n \le \rho'$. Then $\bigl|\sum_{j=0}^{m}t_{m-j}/t_m - \sum_{j=0}^{J-1}\rho^j\bigr| \le \sum_{j<J}\bigl|t_{m-j}/t_m - \rho^j\bigr| + \sum_{j\ge J}\rho'^j$, which is less than $2\varepsilon$ for $n$ large, because the first sum has a fixed number of terms that tend to $0$. Also $\sum_{j<J}\rho^j$ is within $\varepsilon$ of $\frac1{1-\rho}$ for large $J$. So $\sum_{k\le m}t_k = t_m\bigl(\frac1{1-\rho} + o(1)\bigr)$ and $\frac1{1-\rho} = \frac{1-a}{1-2a}$.

The formula for $t_m$ is Stirling's formula $r! = \sqrt{2\pi r}\,(r/e)^r(1 + O(1/r))$ applied to $n!$, $m!$ and $(n-m)!$, all three tending to infinity with $m/n \to a$ and $n - m \sim (1-a)n$: $\binom nm = \frac{\sqrt{2\pi n}\,(n/e)^n}{\sqrt{2\pi m}\,(m/e)^m\sqrt{2\pi(n-m)}\,((n-m)/e)^{n-m}}(1 + O(n^{-1}))$, in which the powers of $e$ cancel and $n^n/(m^m(n-m)^{n-m}) = \exp\bigl(n\mathcal H(m/n)\bigr)$.

For the bound let $an$ be an integer and $0 < a \le \frac12$. Then $a/(1-a) \le 1$, so for $k \le an$, $a^k(1-a)^{n-k} = (1-a)^n\bigl(\frac a{1-a}\bigr)^k \ge (1-a)^n\bigl(\frac a{1-a}\bigr)^{an} = a^{an}(1-a)^{n-an}$. Hence $1 = \sum_{k=0}^n\binom nka^k(1-a)^{n-k} \ge \sum_{k\le an}\binom nk a^k(1-a)^{n-k} \ge a^{an}(1-a)^{(1-a)n}\sum_{k\le an}\binom nk$, and $a^{-an}(1-a)^{-(1-a)n} = e^{n\mathcal H(a)}$. $\square$

### Examples

**Example P5.5.45 (the central term).** For $x = 1$ and $n = 100$ the sum is $\binom{200}{100} = 9.0549 \cdot 10^{58}$ and the largest term is $\binom{100}{50}^2 = 1.0179 \cdot 10^{58}$, which is $0.1124$ of the sum. The theorem predicts that the largest term is a fraction $2/\sqrt{\pi n} = 0.1128$ of the sum, because $\binom n{n/2}^2 \sim 4^n\cdot\frac{2}{\pi n}$ by the formula for $\binom nm$ above and $S_n(1) \sim 4^n/\sqrt{\pi n}$.

### Exercises

1. [M05] Find $V(\psi; [0, 2\pi])$ for $\psi(t) = \sin t$, and $V(\psi; [0, 3])$ for $\psi(t) = t^2 - 2t$.
2. [M25] Show that the bound $\psi(m)$ of the lemma cannot be replaced by $c\,\psi(m)$ with $c < 1$, and that the bound $V(\psi)$ cannot be replaced by $cV(\psi)$ with $c < \frac12$.
3. [M22] Find the leading term of $\sum_{k=-n}^{n}\bigl(1 - k^2/n^2\bigr)^{n}$ and compare it with the sum for $n = 100$, using the value $17.6584$.
4. [M24] Find the leading term and the correction in $1/n$ for $S_n(2) = \sum_k\binom nk^22^k$ and compare them with the sum for $n = 100$.
5. [M23] Show that for fixed integer $j \ge 0$, $\sum_k\binom nk\binom n{k+j} \sim 4^n/\sqrt{\pi n}$, by an integral over $\theta$.
6. [M22] Find the leading term of $\sum_{k\le 3n/10}\binom nk$ for $n = 1000$ and compare it with the sum and with the bound $e^{n\mathcal H(0.3)}$.
7. [M22] Prove that for $0 < a < p$ with $an$ an integer, $\sum_{k\le an}\binom nkp^k(1-p)^{n-k} \le \bigl(p/a\bigr)^{an}\bigl((1-p)/(1-a)\bigr)^{(1-a)n}$.

### Lean

Lean: no statement in the project (not yet stated).

### Notes and history

The comparison of a sum with an integral by total variation is the first term of the Euler-Maclaurin formula, with the remainder bounded by the variation of the summand. The integral representation of $\sum_k\binom nk^2x^k$ as a constant term is the standard way to pass from a sum with a peak to a Laplace integral. The bound on the partial sums of a row is the form of the Chernoff bound that is used in the analysis of algorithms.
