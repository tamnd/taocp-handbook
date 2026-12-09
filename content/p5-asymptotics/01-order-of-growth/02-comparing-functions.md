---
title: Comparing functions
follows: "1.2.11.1"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.1, GKP94:9.2, dBr81:1, GrKn90:1.1]
requires: [P2, P5.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Comparing functions

### Statement

Which grows faster, $n^{10}$ or $1.01^n$? Small values do not tell. The answer comes from a ranking of the common functions of the analysis of algorithms, and this section builds the ranking from two inequalities, then asks which operations preserve the relation $\sim$, and ends with limits as a quick test and four bounds that later chapters use without comment. All functions are defined for large $n$ and have real values. The letters $a$, $b$ and $c$ are real constants.

The ranking starts at the bottom, with the logarithm, which is smaller than every positive power of $n$.

**Lemma P5.1.28 (the logarithm is below every power).** For each $\varepsilon > 0$ and each $n \ge 1$, $\ln n \le n^{\varepsilon}/\varepsilon$. So for $a > 0$ and every real $b$, $(\ln n)^b = o(n^a)$.

Lean: Mathlib `Real.isLittleO_pow_log_id_atTop` gives $(\ln x)^k = o(x)$ for a natural number $k$ (proved in Mathlib); the step to $n^a$ is a change of variable.

*Proof.* The idea is the inequality $\ln y \le y - 1$ for $y > 0$. It holds because $y - 1 - \ln y$ has the derivative $1 - 1/y$, which is negative for $y < 1$ and positive for $y > 1$, so the function has its minimum $0$ at $y = 1$. Put $y = n^{\varepsilon}$. Then $\varepsilon \ln n \le n^{\varepsilon} - 1 < n^{\varepsilon}$, which is the first claim. For the second claim, let $b > 0$ and take $\varepsilon = a/(2b)$. Then $(\ln n)^b \le \varepsilon^{-b} n^{a/2}$, and $n^{a/2}/n^a = n^{-a/2} \to 0$. If $b \le 0$ then $(\ln n)^b \le 1$ for $n \ge 3$ and $1 = o(n^a)$. $\square$

**Example P5.1.29.** With $\varepsilon = 1$ the lemma gives $\ln n \le n$. With $\varepsilon = \frac12$ it gives $\ln n \le 2\sqrt{n}$, so $n \ln n \le 2 n^{3/2}$. At $n = 100$ the two sides are $n \ln n = 460.5$ and $2n^{3/2} = 2000$.

**Example P5.1.30.** The statement $(\ln n)^3 = o(n)$ is true, and the lemma proves it, but it sets in late. The numbers $(\ln n)^3$ and $n$ cross twice: $(\ln n)^3 \ge n$ for $7 \le n \le 93$, and $(\ln n)^3 < n$ for $n \le 6$ and for all $n \ge 94$ (the values at the crossings are $(\ln 93)^3 = 93.12$ and $(\ln 94)^3 = 93.78$). So the least $n_0$ in a witness $(1, n_0)$ for $(\ln n)^3 = O(n)$ is $94$.

Above the powers come the exponentials. The proof of the next lemma turns an exponential into a polynomial of high degree by the binomial theorem.

**Lemma P5.1.31 (a power is below an exponential).** For $c > 1$ and each real $a$, $n^a = o(c^n)$.

Lean: Mathlib `Real.isLittleO_pow_exp_atTop` gives $x^k = o(e^x)$ for a natural number $k$ (proved in Mathlib).

*Proof.* The term $\binom{n}{k} d^k$ of $(1 + d)^n$ is a polynomial of degree $k$ in $n$, and $k$ may exceed $a$. If $a \le 0$ then $n^a \le 1$ and $c^n \to \infty$. Let $a > 0$, write $c = 1 + d$ with $d > 0$, and choose an integer $k > a$. For $n \ge k$ the binomial theorem gives $c^n \ge \binom{n}{k} d^k$, since all terms are positive. Also $\binom{n}{k} = \prod_{i=0}^{k-1} \frac{n - i}{k - i} \ge (n/k)^k$, because $(n - i)/(k - i) \ge n/k$ when $n \ge k$. So $n^a / c^n \le k^k d^{-k} n^{a - k}$, which tends to $0$ because $a - k < 0$. $\square$

The lemma does not say when the exponential wins; a large base wins early and a base near $1$ late.

**Example P5.1.32.** The inequality $n^3 < 2^n$ holds for all $n \ge 10$: it holds at $n = 10$ since $1000 < 1024$, and if $n^3 < 2^n$ holds for some $n \ge 10$ then $(n+1)^3 = n^3 (1 + 1/n)^3 \le n^3 (1.1)^3 < 1.332\, n^3 < 2 \cdot 2^n$. It fails for $2 \le n \le 9$, for example $9^3 = 729 > 512 = 2^9$.

**Example P5.1.33.** With a base close to $1$ the crossing comes much later. $1.1^n \le n^2$ at $n = 95$ and $1.1^n > n^2$ for $96 \le n < 400$. A reader who sees a table up to $n = 90$ would think that $n^2$ wins.

At the top of the usual scale sit the factorial and $n^n$.

**Lemma P5.1.34 (an exponential is below the factorial, and the factorial is below $n^n$).** For each real $c > 0$, $c^n = o(n!)$. Also $n! \le n^n$, and $n!/n^n \le 1/n$ for $n \ge 1$.

*Proof.* Past $2c$, each step multiplies the ratio by at most $\frac12$. Let $N$ be an integer with $N \ge 2c$. For $n > N$,
$$\frac{c^n}{n!} = \frac{c^N}{N!} \prod_{j=N+1}^{n} \frac{c}{j} \le \frac{c^N}{N!}\, 2^{-(n - N)},$$
since each factor $c/j$ is at most $c/N \le \frac12$. The right side tends to $0$. For the second claim, $n!/n^n = \prod_{k=1}^{n} (k/n)$, a product of numbers in $(0, 1]$ whose first factor is $1/n$. So the product is at most $1/n$. $\square$

**Example P5.1.35.** The proof gives an explicit bound. For $c = 3$ take $N = 6$. Then $3^n/n! \le (3^6/720)\, 2^{-(n-6)} = 1.0125 \cdot 2^{6-n}$. At $n = 10$ the exact ratio is $59049/3628800 = 0.01627$ and the bound is $0.0633$.

**Example P5.1.36.** For $n = 10$ the ratio $n!/n^n$ is $3628800/10^{10} = 0.000363$, below the bound $1/10$ by a large factor. The true behavior $n!/n^n \approx \sqrt{2\pi n}\, e^{-n}$ is proved in Chapter 4.

The three lemmas fix an order that can now be named.

**Definition P5.1.37 (order of growth).** Say that $f$ *grows more slowly* than $g$ when $f = o(g)$. The functions $1$, $\ln n$, $n^a$ with $a > 0$, $c^n$ with $c > 1$, $n!$ and $n^n$ form a *scale*: in this list each function is $o$ of the next, and $(\ln n)^b$, $n^a (\ln n)^b$ and $n^a c^n$ fit between by the two lemmas.

**Example P5.1.38.** $\ln\ln n = o(\ln n)$, $\ln n = o(\sqrt{n})$, $n^{10} = o(1.01^n)$, $1.01^n = o(2^n)$, $2^n = o(n!)$ and $n! = o(n^n)$. The last follows from $n!/n^n \le 1/n$.

**Example P5.1.39.** A function can sit strictly between two rungs. The order of $n^{\ln n}$ is between the powers and the exponentials: $n^{\ln n} = e^{(\ln n)^2}$. For each $a$, $n^a = e^{a \ln n} = o(e^{(\ln n)^2})$ because $a \ln n = o((\ln n)^2)$, and $e^{(\ln n)^2} = o(c^n)$ for $c > 1$ because $(\ln n)^2 = o(n)$ and $c^n = e^{n \ln c}$. At $n = 20$ the values are $n^{\ln n} = 20^{2.996} = 7.9 \cdot 10^3$ and $2^n = 1.05 \cdot 10^6$.

In a calculation one wants to replace a piece of a formula by a simpler piece that is asymptotic to it, and that is allowed only for operations that respect $\sim$. Which are they?

**Proposition P5.1.40 (properties of $\sim$).** Let $f$, $g$, $h$, $f_1$, $g_1$ be functions. In all claims the functions have no zero for large $n$.

1. $f \sim f$; if $f \sim g$ then $g \sim f$; if $f \sim g$ and $g \sim h$ then $f \sim h$.
2. If $f \sim f_1$ and $g \sim g_1$ then $f g \sim f_1 g_1$.
3. If $f \sim g$ and $f$, $g$ are positive for large $n$, then $f^a \sim g^a$ for each real $a$.
4. If $f \sim g$ and $g = o(h)$, then $f = o(h)$. If $f \sim g$ and $g = O(h)$, then $f = O(h)$.
5. If $f \sim g$ and $g \to \infty$ (or $f \to \infty$), with $f$, $g$ positive, then $\ln f \sim \ln g$.

Lean: `Asymptotics.IsEquivalent.trans`, `Asymptotics.IsEquivalent.mul`, `Asymptotics.IsEquivalent.inv` and `Asymptotics.IsEquivalent.trans_isBigO` (proved in Mathlib).

*Proof.* Because no function has a zero for large $n$, $f \sim g$ means $f = g(1 + \rho)$ with $\rho(n) \to 0$, so every claim is a calculation with such a factor.

Claim 1: reflexivity is $\rho = 0$. Symmetry: $g = f/(1 + \rho) = f(1 + \rho')$ with $\rho' = -\rho/(1 + \rho) \to 0$. Transitivity: $f = g(1 + \rho)$ and $g = h(1 + \sigma)$ give $f = h(1 + \rho)(1 + \sigma) = h(1 + \tau)$ with $\tau = \rho + \sigma + \rho\sigma \to 0$. Claim 2: $f g = f_1 g_1 (1 + \rho)(1 + \sigma)$. Claim 3: $f^a = g^a (1 + \rho)^a$ and $(1 + \rho)^a \to 1$. Claim 4: $|f| = |g||1 + \rho| \le 2|g|$ for large $n$, so $f = O(g)$, and $O(g)$ followed by $o(h)$ is $o(h)$, and similarly for $O$. Claim 5: $\ln f = \ln g + \ln(1 + \rho)$ and $\ln(1 + \rho) \to 0$, so $\ln f / \ln g = 1 + o(1)/\ln g \to 1$ since $\ln g \to \infty$. If $f \to \infty$ instead, then $g = f/(1 + \rho) \to \infty$ too. $\square$

**Example P5.1.41.** $\binom{n}{2} = n(n-1)/2$. Then $n - 1 \sim n$ and $n \sim n$, so $\binom{n}{2} \sim n^2/2$. At $n = 100$ the exact value is $4950$ and $n^2/2 = 5000$. Relative to $n^2/2$ the error is $1/n = 1\%$.

**Example P5.1.42.** Claim 5 and $n^2 + n \sim n^2$ give $\ln(n^2 + n) \sim 2 \ln n$. In fact $\ln(n^2 + n) - 2 \ln n = \ln(1 + 1/n) \to 0$, and at $n = 100$ the two values are $9.2203$ and $9.2103$.

The list leaves out sums, differences and exponentials, because each of them can fail.

**Proposition P5.1.43 (what $\sim$ does not respect).** The relation $\sim$ does not respect sums, differences or exponentials. For a sum: $n + 1 \sim n$ and $-n \sim -n$, but $(n + 1) + (-n) = 1$ and $n + (-n) = 0$, and $1 \not\sim 0$. For an exponential: $n + 1 \sim n$, but $e^{n+1}/e^n = e$, so $e^{n+1} \not\sim e^n$. For an outer function: $h_1 \sim h_2$ does not give $F(h_1(n)) \sim F(h_2(n))$ for every function $F$.

*Proof.* The computations in the statement are the proof: each exhibits a pair for which the conclusion fails. For the third claim take $h_1(n) = n^2 + n$, $h_2(n) = n^2$ and $F(x) = e^x$: then $h_1 \sim h_2$ but $F(h_1(n))/F(h_2(n)) = e^n \to \infty$. $\square$

The sum fails by cancellation, and the exponential magnifies an absolute difference that $\sim$ ignores. Without cancellation a sum is safe.

**Example P5.1.44.** If $f \sim f_1$ and $g \sim g_1$ with $f, g > 0$ then $f + g \sim f_1 + g_1$. Indeed $(f + g) - (f_1 + g_1) = f_1 \rho + g_1 \sigma$, and $|f_1 \rho + g_1 \sigma| \le \max(|\rho|, |\sigma|)(f_1 + g_1)$, which is $o(f_1 + g_1)$. For example $n^2 + 3 \sim n^2$ and $n + \ln n \sim n$ give $(n^2 + 3) + (n + \ln n) \sim n^2 + n$.

**Example P5.1.45.** Differences of nearly equal quantities are the dangerous case. Here $\sqrt{n^2 + n} \sim n$ and $n \sim n$, but $\sqrt{n^2 + n} - n \to \frac12$ and not $0$. With $n = 100$: $\sqrt{10100} - 100 = 0.49876$.

Often the quickest test is a limit.

**Theorem P5.1.46 (the limit test).** Let $g(n) \ne 0$ for large $n$ and let $f/g$ have the limit $L$ as $n \to \infty$.

1. If $L$ is finite then $f = O(g)$.
2. If $L = 0$ then $f = o(g)$, and if $L = \pm\infty$ then $g = o(f)$.
3. If $L$ is finite and not zero then $f = \Theta(g)$.
4. If $L = 1$ then $f \sim g$.

The converses fail: $f = O(g)$ does not give a limit.

Lean: Mathlib `Asymptotics.isLittleO_iff_tendsto` and `Asymptotics.isEquivalent_of_tendsto_one` (proved in Mathlib).

*Proof.* Each claim is the definition of a limit with a good choice of $\varepsilon$. A convergent sequence is bounded. So $|f/g| \le M$ for large $n$, which is claim 1. If $L = 0$ then for each $\varepsilon$, $|f/g| \le \varepsilon$ for large $n$, which is the definition of $o$. If $|f/g| \to \infty$ then $|g/f| \to 0$ and $g = o(f)$. In claim 3, $|f/g| \to |L| > 0$, so $|f/g| \ge |L|/2$ for large $n$, and with claim 1 this is $\Theta$. In claim 4, $(f - g)/g = f/g - 1 \to 0$. The example $n(2 + (-1)^n)$ in Section 1.1 shows that $f = O(g)$ may hold with no limit. $\square$

**Example P5.1.47.** $\frac{n^2 + n}{n^2} = 1 + \frac1n \to 1$, so $n^2 + n \sim n^2$. And $\frac{\ln(n+1)}{\ln n} = 1 + \frac{\ln(1 + 1/n)}{\ln n} \to 1$, so $\ln(n + 1) \sim \ln n$. At $n = 10^4$ the ratio is $1.0000109$.

**Example P5.1.48.** The converse of claim 1 fails. Let $f(n) = n$ for even $n$ and $f(n) = 1$ for odd $n$. Then $f(n) \le n$, so $f = O(n)$ with the witness $(1, 1)$. The ratio $f(n)/n$ is $1$ for even $n$ and $1/n$ for odd $n$, so it has no limit, and $f \ne \Omega(n)$ since $f(n)/n \to 0$ along the odd $n$. The limit test decides nothing here, and the claim $f = O(n)$ is still true.

The limit test needs a closed form for $f/g$, and the factorial, the harmonic number and the power sum have none. The next theorem brackets each of them, and one binomial coefficient, between explicit expressions.

**Theorem P5.1.49 (four bounds).** For $n \ge 1$:

1. $n \ln n - n + 1 \le \ln n! \le n \ln n$. So $\ln n! = \Theta(n \ln n)$ with the witness $L = \frac12$, $M = 1$, $n_0 = 8$, and $\ln n! \sim n \ln n$.
2. $\ln(n + 1) \le H_n \le 1 + \ln n$, where $H_n = \sum_{k=1}^{n} 1/k$. So $H_n = \Theta(\ln n)$ for $n \ge 2$ and $H_n \sim \ln n$.
3. For $a \ge 0$, $\frac{n^{a+1}}{a+1} \le \sum_{k=1}^{n} k^a \le \frac{(n+1)^{a+1} - 1}{a+1}$. So $\sum_{k=1}^n k^a = \Theta(n^{a+1})$ and $\sum_{k=1}^n k^a \sim n^{a+1}/(a+1)$.
4. $\frac{4^n}{2n+1} \le \binom{2n}{n} \le 4^n$.

Lean: item 2 is Mathlib `log_add_one_le_harmonic` and `harmonic_le_one_add_log` (proved in Mathlib); items 1, 3 and 4 are not yet stated.

*Proof.* Items 1 to 3 squeeze each term of a sum between integrals of a monotone function over unit intervals; item 4 compares one binomial coefficient with its row sum.

Item 1: $\ln n! = \sum_{k=1}^{n} \ln k$. The function $\ln x$ increases, so $\ln k \le \int_k^{k+1} \ln x\,dx$ and $\ln k \ge \int_{k-1}^{k} \ln x\,dx$ for $k \ge 2$. Adding the second one for $2 \le k \le n$ gives $\ln n! \ge \int_1^n \ln x\,dx = n \ln n - n + 1$. The upper bound is $\ln k \le \ln n$ for each of the $n$ terms. For $n \ge 8$, $\ln n \ge 2$, so $n \le \frac12 n \ln n$, and $\ln n! \ge \frac12 n \ln n + 1$. Together with $\ln n! \le n \ln n$ this gives the witness. For the equivalence, $\ln n! = n \ln n + O(n)$ and $n = o(n \ln n)$.

Item 2: the function $1/x$ decreases, so $1/k \ge \int_k^{k+1} dx/x$ gives $H_n \ge \ln(n + 1)$, and $1/k \le \int_{k-1}^{k} dx/x$ for $k \ge 2$ gives $H_n \le 1 + \ln n$. For $n \ge 2$, $\ln(n+1) \ge \ln n$ and $1 + \ln n \le (1 + 1/\ln 2) \ln n$; so $H_n = \Theta(\ln n)$. Also $\ln(n+1) \sim \ln n$ and $1 + \ln n \sim \ln n$ give $H_n \sim \ln n$ by the squeeze: if $u \le H_n \le w$ with $u \sim v$ and $w \sim v$ then $H_n \sim v$.

Item 3: the function $x^a$ increases, so $k^a \ge \int_{k-1}^{k} x^a\,dx$ and $k^a \le \int_k^{k+1} x^a\,dx$. Summing over $1 \le k \le n$ gives $\int_0^n x^a\,dx \le \sum k^a \le \int_1^{n+1} x^a\,dx$. The equivalence follows from $(n+1)^{a+1} \sim n^{a+1}$.

Item 4: $\binom{2n}{n}$ is the largest of the $2n + 1$ terms $\binom{2n}{k}$, whose sum is $4^n$. So $4^n \le (2n+1) \binom{2n}{n}$, and $\binom{2n}{n} \le 4^n$ since it is one term of the sum. $\square$

**Example P5.1.50.** The first bound of Theorem P5.1.49 at three values of $n$:

| $n$ | $n \ln n - n + 1$ | $\ln n!$ | $n \ln n$ |
|---|---|---|---|
| 8 | 9.636 | 10.605 | 16.636 |
| 10 | 14.026 | 15.104 | 23.026 |
| 100 | 361.517 | 363.739 | 460.517 |

At $n = 100$ the lower bound is $2.22$ below $\ln n!$. At $n = 8$ the value $\ln 8! = 10.605$ is at least $\frac12 \cdot 8 \ln 8 = 8.318$, which confirms the witness. The ratio $\ln n!/(n \ln n)$ is $0.790$ at $n = 100$, so the equivalence is slow: the error term $n$ is only a factor $\ln n$ below the main term.

**Example P5.1.51.** The other three bounds at small values. For $n = 10$ the harmonic number is $H_{10} = 2.928968$, and the bounds $\ln 11 = 2.397895$ and $1 + \ln 10 = 3.302585$ hold. At $n = 100$: $\ln 101 = 4.615121 \le H_{100} = 5.187378 \le 5.605170$. The sum $\sum_{k=1}^{100} \sqrt{k} = 671.4629$ lies between $\frac23 \cdot 100^{3/2} = 666.667$ and $\frac23(101^{3/2} - 1) = 676.025$. And $\binom{20}{10} = 184756$ lies between $4^{10}/21 = 49932.2$ and $4^{10} = 1048576$.

### Proof

Three tools carry the proofs of this section. The first is the inequality $\ln y \le y - 1$, which gives a bound with a constant. The second is the comparison of a sum with an integral for a monotone function, which gives the first three bounds of the four-bounds theorem and is the first step of Euler-Maclaurin summation in Chapter 3. The third is the factorization $f = g(1 + \rho)$ with $\rho \to 0$, which turns each claim about $\sim$ into the algebra of limits.

### Examples

**Example P5.1.52 (the ratio of two costs).** A first sort uses $n \lg n$ comparisons and a second uses $\frac32 n \lg n - n$. For each of them $c(n)/(n \lg n)$ has a limit, $1$ and $\frac32$, so the two costs are $\Theta(n \lg n)$, and the second is not asymptotic to the first. Their ratio tends to $\frac32$: at $n = 1024$ the costs are $10240$ and $14336$ with ratio $1.4$.

**Example P5.1.53 (a hidden constant).** The function $f(n) = 10^6 n$ is $O(n^2)$ with the witness $(1, 10^6)$, and it is smaller than $n^2$ only for $n > 10^6$. The notation states the behavior at infinity and says nothing about the range of $n$ that a program uses, so a claim that an algorithm is fast because its cost is $O(g(n))$ needs the witness.

### Exercises

Exercises 1, 2 and 7 work with the scale, Exercises 4 to 6 and 8 with the four bounds and their methods, and Exercises 3, 9 and 10 ask what $\sim$ carries through factorials, iterated logarithms and exponentials.

1. [M15] Find the least $n_0$ such that $n^3 \le 2^n$ for all $n \ge n_0$, and prove it.
2. [M20] Prove that $n^a (\ln n)^b = o(n^c)$ for $a < c$ and all real $b$.
3. [M22] Prove that $\ln n! \sim n \ln n$. Decide whether this gives $n! \sim n^n$, using $n!/n^n \le 1/n$.
4. [M20] Find $L$, $M$ and $n_0$ with $L\, n^{3/2} \le \sum_{k=1}^{n} \sqrt{k} \le M\, n^{3/2}$ for $n \ge n_0$.
5. [M22] Prove that $\ln\binom{2n}{n} = n \ln 4 + O(\ln n)$ and give the witness.
6. [M24] Prove that $\sum_{k=1}^{n} k \ln k = \Theta(n^2 \ln n)$, with a witness.
7. [M20] Show that $n^a = O(n^b)$ if and only if $a \le b$, and $n^a = \Theta(n^b)$ if and only if $a = b$.
8. [M25] Show that $1 \le \sum_{k=1}^{n} 1/k^2 \le 2 - 1/n$ for $n \ge 1$, and conclude $\sum 1/k^2 = \Theta(1)$.
9. [M25] Let $f \sim g$ with $f, g > 0$ and $f, g \to \infty$. Show that $\ln\ln f \sim \ln\ln g$, and test it for $f = n^2 + n$, $g = n^2$.
10. [HM28] Let $f \sim g$ with $f$ and $g$ real. Show that $e^{f} \sim e^{g}$ if and only if $f - g \to 0$.

### Lean

Mathlib has the scale lemmas for natural exponents: a power of the logarithm is $o(x)$, and a power of $x$ is $o(e^x)$. The project uses the first in its proof of eq. 1.2.11.3(18). The statement for real exponents $a$ follows by the change of variable $x \mapsto x^a$. Mathlib also has the calculus of $\sim$, the limit test, the two bounds on the harmonic number, and the leading term of Stirling's formula, which the project restates. The bounds with explicit constants in this section, such as $\ln n! \ge \frac12 n \ln n$ for $n \ge 8$, are not stated in Lean.

### Notes and history

The order of the scale, from the logarithm to the factorial, is the working knowledge of every analysis of algorithms, and TAOCP Section 1.2.11.1 uses it in the examples that follow eq. 1.2.11.1(10). The definition of $\Omega$ with its own constant is in the same section. The bounds on $\ln n!$ by the integral of the logarithm go back to the work of James Stirling and Abraham de Moivre in the 1730s, who found the exact leading constant; Chapter 4 proves it. The bounds $\ln(n+1) \le H_n \le 1 + \ln n$ are the first terms of the Euler-Maclaurin expansion of Chapter 3, where the constant $\gamma$ between the two bounds is defined.

A warning that dBr81 makes at length is the use of $\sim$ for functions that cross zero or that oscillate. The definition $f - g = o(g)$ of this section avoids the quotient and agrees with $f/g \to 1$ when $g$ has no zero.
