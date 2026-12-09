---
title: Random sums and branching
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [GKP94:8.3, MiUp17:2.4, SeFl13:3.2]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Random sums and branching

### Statement

Many costs are sums with a random number of terms: a loop runs a random number of times and each pass has a random cost, or a search visits a random number of nodes and each node has a random size. The product rule of Section 4.1 does not apply, since the number of factors is random. But the series of such a sum is a composition of two series, and the chain rule then gives its mean and variance.

**Definition P4.4.53 (a random sum).** Let $X_1, X_2, \dots$ be independent variables with values in $\{0, 1, 2, \dots\}$ and the same series $G$. Let $N$ be a variable with values in $\{0, 1, 2, \dots\}$ and series $F$, independent of all the $X_i$. The random sum is $S = X_1 + \cdots + X_N$, which is $0$ when $N = 0$.

**Example P4.4.54 (coins and a die).** Roll a fair die to get $N$, and toss a fair coin $N$ times. Let $S$ be the number of heads. Here $N$ is uniform on $\{1, \dots, 6\}$, and $X_i$ is the indicator of a head.

**Example P4.4.55 (dice and a coin).** Toss a fair coin twice to get $N$, the number of heads, and then roll a die $N$ times. Let $S$ be the total of the dice, with $S = 0$ when $N = 0$.

Both examples ask for the series of $S$ and neither is a sum with a fixed number of terms; the next theorem supplies the series and solves them.

**Theorem P4.4.56 (the series of a random sum).** The series of $S$ is $G_S(z) = F(G(z))$. If $\nu = \mathrm{E}[N]$, $\mu = \mathrm{E}[X_1]$, $\sigma^2 = \mathrm{Var}[X_1]$ and $\tau^2 = \mathrm{Var}[N]$ are finite, then
$$\mathrm{E}[S] = \nu \mu, \qquad \mathrm{Var}[S] = \nu \sigma^2 + \tau^2 \mu^2.$$

The variance has two terms because $S$ varies for two reasons: the terms vary, which gives $\nu \sigma^2$, and the number of terms varies, which gives $\tau^2 \mu^2$.

*Proof.* Conditioning on $N$ turns the random sum into an ordinary one. The events $N = n$ for $n \ge 0$ partition the space. Given $N = n$, the sum $S$ is $X_1 + \cdots + X_n$, since $N$ is independent of the $X_i$. So $\Pr(S = k) = \sum_n \Pr(N = n) \Pr(X_1 + \cdots + X_n = k)$. Multiply by $z^k$ and sum over $k$. By Theorem P4.4.7 the series of $X_1 + \cdots + X_n$ is $G(z)^n$, so $G_S(z) = \sum_n \Pr(N = n) G(z)^n = F(G(z))$. The sums are sums of non-negative terms, so their order does not matter.

For the moments, differentiate $H = F \circ G$ by the chain rule: $H' = F'(G) G'$ and $H'' = F''(G) G'^2 + F'(G) G''$. Since $G(1) = 1$, $H'(1) = \nu \mu$ and $H''(1) = F''(1) \mu^2 + \nu G''(1)$. By Theorem P4.4.21, $F''(1) = \tau^2 + \nu^2 - \nu$ and $G''(1) = \sigma^2 + \mu^2 - \mu$. So $H''(1) + H'(1) - H'(1)^2 = (\tau^2 + \nu^2 - \nu) \mu^2 + \nu (\sigma^2 + \mu^2 - \mu) + \nu \mu - \nu^2 \mu^2$. The terms $\nu^2 \mu^2$ and $\nu \mu$ cancel, and $-\nu \mu^2 + \nu \mu^2$ cancel. What remains is $\tau^2 \mu^2 + \nu \sigma^2$. $\square$

Lean: the project has the rule for the mean and the variance of the product of two series as `TAOCP.S1_2_10.theoremA_mean` and `TAOCP.S1_2_10.theoremA_var`. Mathlib has `Polynomial.comp` and the chain rule `Polynomial.derivative_comp`. The project has no declaration of the composition of two probability series.

**Example P4.4.57 (coins and a die, solved).** Here $F(z) = \frac{z + \cdots + z^6}{6}$ and $G(z) = \frac{1 + z}{2}$. So $G_S(z) = \frac16 \sum_{n=1}^{6} \left(\frac{1 + z}{2}\right)^n$, with the coefficients $\frac{21}{128}, \frac5{16}, \frac{33}{128}, \frac16, \frac{29}{384}, \frac1{48}, \frac1{384}$ for $0, \dots, 6$ heads. The mean is $\frac72 \cdot \frac12 = \frac74$. The variance is $\frac72 \cdot \frac14 + \frac{35}{12} \cdot \frac14 = \frac78 + \frac{35}{48} = \frac{77}{48}$. A sum over the $2 + 4 + 8 + 16 + 32 + 64 = 126$ pairs of a number $n$ and a toss word, with the weight $\frac1{6 \cdot 2^n}$, gives the same mean and variance.

**Example P4.4.58 (dice and a coin, solved).** Here $F(z) = \left(\frac{1 + z}{2}\right)^2$ and $G(z) = \frac{z + \cdots + z^6}{6}$, so $\nu = 1$, $\tau^2 = \frac12$, $\mu = \frac72$ and $\sigma^2 = \frac{35}{12}$. The mean is $\frac72$ and the variance is $\frac{35}{12} + \frac12 \cdot \frac{49}4 = \frac{70 + 147}{24} = \frac{217}{24}$. A sum over the $1 + 6 + 36 = 43$ cases (no die, one die, two dice) with their weights gives the same.

The geometric law of Section 4.2 counts the trials up to the first success; its shifted cousin counts the heads that come before the first tail, and has an even simpler series.

**Definition P4.4.59 (the number of heads before the first tail).** Toss a coin with head probability $p$ and tail probability $q = 1 - p$ until the first tail. Let $W$ be the number of heads before it, so $\Pr(W = k) = p^k q$ for $k \ge 0$.

**Example P4.4.60 (a fair coin).** For $p = \frac12$, $\Pr(W = k) = 2^{-(k+1)}$, which is $\frac12, \frac14, \frac18, \dots$.

**Example P4.4.61 (a loaded coin).** For $p = \frac23$, $\Pr(W = 0) = \frac13$, $\Pr(W = 1) = \frac29$, $\Pr(W = 2) = \frac4{27}$.

**Theorem P4.4.62 (heads before the first tail).** $G_W(z) = \dfrac{q}{1 - pz}$, $\mathrm{E}[W] = \frac pq$ and $\mathrm{Var}[W] = \frac{p}{q^2}$. The variable $W + 1$ is geometric with parameter $q$.

*Proof.* The series is $\sum_k q p^k z^k = \frac{q}{1 - pz}$. The derivatives are $G' = \frac{qp}{(1 - pz)^2}$ and $G'' = \frac{2 q p^2}{(1 - pz)^3}$, so $G'(1) = \frac{qp}{q^2} = \frac pq$ and $G''(1) = \frac{2p^2}{q^2}$. The variance is $\frac{2p^2}{q^2} + \frac pq - \frac{p^2}{q^2} = \frac{p^2 + pq}{q^2} = \frac{p}{q^2}$, since $p + q = 1$. For the last claim, $G_{W+1}(z) = \frac{qz}{1 - pz}$, which is the series of the geometric law with the success probability $q$. $\square$

**Example P4.4.63 (the loaded coin).** For $p = \frac23$, $\mathrm{E}[W] = 2$ and $\mathrm{Var}[W] = \frac{2/3}{1/9} = 6$. The probability of at least three heads before the first tail is $p^3 = \frac8{27}$.

**Example P4.4.64 (the fair coin).** For $p = \frac12$ the mean is $1$ and the variance is $2$.

Theorem P4.4.56 needs $N$ independent of all the terms, which excludes the most natural random number of terms: the number of rolls that it takes to reach some goal, since the rolls decide when to stop. For the mean alone, Wald's identity manages with a weaker condition.

**Theorem P4.4.65 (the identity of Wald).** Let $X_1, X_2, \dots$ be independent with the same law, values in $\{0, 1, 2, \dots\}$ and mean $\mu$ (the law may have infinitely many values). Let $N$ be a variable with values in $\{0, 1, 2, \dots\}$ such that for each $i \ge 1$ the event $N \ge i$ is independent of $X_i$. Then $\mathrm{E}[X_1 + \cdots + X_N] = \mu \, \mathrm{E}[N]$, where both sides may be infinite.

*Proof.* The idea is to count a term only if the process has not stopped before it. Let the event $N \ge i$ switch the term $X_i$ on: $S = \sum_{i \ge 1} X_i [N \ge i]$, with the bracket of Iverson. Each term is non-negative, so the expectation of the sum is the sum of the expectations. By independence $\mathrm{E}[X_i [N \ge i]] = \mu \Pr(N \ge i)$. The tail sum is $\sum_{i \ge 1} \Pr(N \ge i) = \sum_{i \ge 1} \sum_{k \ge i} \Pr(N = k) = \sum_{k \ge 1} k \Pr(N = k) = \mathrm{E}[N]$, where the order of the sums of non-negative terms does not matter (this is Theorem P4.3.30 without the bound on the values). $\square$

The condition is met when $N$ is independent of all $X_i$ (Theorem P4.4.56), and when $N$ is a stopping time: the decision to take a term $i$ depends on the terms $X_1, \dots, X_{i-1}$ only. The event $N \ge i$ is then a function of $X_1, \dots, X_{i-1}$, which is independent of $X_i$.

Lean: Mathlib has `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral` for the mean of a product of independent variables, and the project has no declaration of the identity of Wald.

**Example P4.4.66 (stop at the first six).** Roll a fair die until the first six, and let $S$ be the sum of all the rolls, including the six. The event $N \ge i$ says that the first $i - 1$ rolls are not sixes, so it is independent of the roll $i$. The number of rolls $N$ has $\mathrm{E}[N] = 6$ and each roll has the mean $\frac72$, so $\mathrm{E}[S] = 21$. A first-step analysis gives the same mean: let $m$ be the mean. The first roll is $6$ with probability $\frac16$ and stops. Otherwise it is $r \in \{1, \dots, 5\}$ and the process starts again. So $m = \frac16 \cdot 6 + \frac16 (1 + 2 + 3 + 4 + 5) + \frac56 m$, which gives $\frac m6 = 1 + \frac{15}{6}$ and $m = 21$. The same method for the second moment: $m_2 = \frac16 \cdot 36 + \frac16 \sum_{r=1}^{5} (r^2 + 2 r m + m_2) = 6 + \frac{55 + 2 \cdot 21 \cdot 15}{6} + \frac56 m_2$, so $m_2 = 721$ and $\mathrm{Var}[S] = 721 - 441 = 280$.

**Example P4.4.67 (stop at two tails in a row).** Toss a fair coin until two tails come in a row, and let $S$ be the number of heads. The event $N \ge i$ depends on the first $i - 1$ tosses, so Wald's identity applies, with $\mu = \frac12$. Let $e_0$ be the mean number of future tosses when the last toss was not a tail, and $e_1$ the mean when it was a tail. Then $e_0 = 1 + \frac12 e_0 + \frac12 e_1$ and $e_1 = 1 + \frac12 e_0$, so $e_0 = 6$. By Wald's identity $\mathrm{E}[S] = \frac12 \cdot 6 = 3$. A first-step check of the number of heads: let $h_0$ be the mean number of future heads when the last toss was not a tail (or at the start), and $h_1$ the mean when the last toss was a tail. Then $h_0 = \frac12 (1 + h_0) + \frac12 h_1$ and $h_1 = \frac12 (1 + h_0)$. So $h_0 = \frac12 + \frac{h_0}{2} + \frac14 + \frac{h_0}4$, which gives $\frac{h_0}{4} = \frac34$ and $h_0 = 3$.

**Example P4.4.68 (a condition that fails).** Toss a fair coin, let $X_i$ be the indicator of a head at toss $i$, and let $N$ be the number of tosses before the first head. Then $X_1, \dots, X_N$ are all $0$, so $S = 0$. But $\mu \mathrm{E}[N] = \frac12 \cdot 1 = \frac12$, since $N$ has the same law as the number of tails before the first head, with mean $\frac qp = 1$. The event $N \ge i$ says that tosses $1, \dots, i$ are all tails. It involves the toss $i$, so it is not independent of $X_i$, and the identity does not apply.

Composition also governs a population in which each individual has a random number of children, since each generation is a random sum of the numbers of children of the previous one.

**Definition P4.4.69 (a branching process).** Start with one individual. Each individual has a random number of children with the series $G$, independently of all the others. Let $Z_n$ be the number of individuals in generation $n$, with $Z_0 = 1$.

**Example P4.4.70 (offspring $0$, $1$, $2$).** Let $G(z) = \left(\frac{1 + z}{2}\right)^2$, so each individual has $0$, $1$, $2$ children with probabilities $\frac14, \frac12, \frac14$.

**Example P4.4.71 (offspring $0$ or $3$).** Let $G(z) = \frac{1 + 3 z^3}{4}$, so an individual has no child with probability $\frac14$ and three children with probability $\frac34$.

**Theorem P4.4.72 (the generations).** The series of $Z_n$ is the $n$th iterate $G_n$ of $G$, defined by $G_0(z) = z$ and $G_{n}(z) = G_{n-1}(G(z)) = G(G_{n-1}(z))$. If $\mu$ is the mean number of children, then $\mathrm{E}[Z_n] = \mu^n$.

*Proof.* The generation $n$ is the sum of the numbers of children of the $Z_{n-1}$ individuals of generation $n - 1$. These numbers are independent of $Z_{n-1}$ and have the series $G$, so by the theorem on random sums $G_n = G_{n-1} \circ G$. The composition of functions is associative, so the iterate is also $G \circ G_{n-1}$. By the chain rule at $z = 1$ the mean satisfies $\mathrm{E}[Z_n] = \mathrm{E}[Z_{n-1}] \mu$, which gives $\mu^n$ by induction. $\square$

**Example P4.4.73 (offspring $0$, $1$, $2$, solved).** $G_2(z) = G(G(z)) = \left(\frac{1 + \left(\frac{1 + z}{2}\right)^2}{2}\right)^2$. Its coefficients are $\frac{25}{64}, \frac5{16}, \frac7{32}, \frac1{16}, \frac1{64}$ for $0, \dots, 4$ individuals. They add to $\frac{25 + 20 + 14 + 4 + 1}{64} = 1$. A sum over the $3$ cases of generation $1$ (zero, one or two children) and the children of each gives the same numbers. The mean is $1$ and the variance is $1$, which is twice the variance $\frac12$ of one generation.

**Example P4.4.74 (offspring $0$ or $3$, solved).** The probability that generation $2$ is empty is $G(G(0)) = G\left(\frac14\right) = \frac{1 + 3/64}{4} = \frac{67}{256}$. The mean size of generation $2$ is $\left(\frac94\right)^2 = \frac{81}{16}$.

The mean $\mu^n$ leaves open whether the population dies out, and a mean of $1$ can hide either outcome. The series decides the question.

**Theorem P4.4.75 (extinction).** Let $G(0) > 0$. The probability $q_n = \Pr(Z_n = 0)$ increases with $n$, and its limit $\pi$ is the smallest root of $s = G(s)$ in $[0, 1]$. If the mean of the offspring is at most $1$, then $\pi = 1$.

*Proof.* Iterating $G$ from $0$ climbs to the smallest fixed point, and convexity rules out a fixed point below $1$ when $\mu \le 1$. By the previous theorem $q_n = G_n(0) = G(G_{n-1}(0)) = G(q_{n-1})$ with $q_0 = 0$. The series $G$ is non-decreasing on $[0, 1]$, and $q_1 = G(0) \ge 0 = q_0$. If $q_n \ge q_{n-1}$, then $q_{n+1} = G(q_n) \ge G(q_{n-1}) = q_n$. So the sequence is non-decreasing, and bounded by $1$, so it has a limit $\pi$. Since $G$ is continuous on $[0, 1]$, $\pi = G(\pi)$. If $s \in [0, 1]$ is a root, then $q_0 = 0 \le s$, and $q_n \le s$ implies $q_{n+1} = G(q_n) \le G(s) = s$. So $\pi \le s$, and $\pi$ is the smallest root.

For the last claim, assume $\mu \le 1$ and suppose that $G(s) = s$ for some $s < 1$. The series $G$ is convex on $[0, 1]$, since $G'' \ge 0$ there, so it lies above its tangent at $1$: $G(s) \ge 1 + \mu (s - 1) \ge s$, where the last step uses $\mu \le 1$ and $s - 1 < 0$. Since $G(s) = s$, both steps are equalities. A convex function that meets the tangent line at $s$ and at $1$ equals it on $[s, 1]$, because it lies below the chord and above the tangent, and here the chord is the tangent. So $G'' = 0$ on $(s, 1)$. Each term of $G''(z) = \sum_{k \ge 2} k (k - 1) p_k z^{k-2}$ is non-negative, so $p_k = 0$ for $k \ge 2$ and $G(z) = p_0 + p_1 z$. Then $G(s) = s$ and $G(1) = 1$ give the slope $1$, so $p_1 = 1$ and $p_0 = 0$, which contradicts $G(0) > 0$. So the only root is $1$. $\square$

**Example P4.4.76 (offspring $0$ or $3$, the limit).** The roots of $s = \frac{1 + 3 s^3}{4}$ satisfy $3 s^3 - 4 s + 1 = (s - 1)(3 s^2 + 3 s - 1) = 0$. The smallest root in $[0, 1]$ is $\frac{-3 + \sqrt{21}}{6} \approx 0.2638$. The values $q_1 = \frac14$, $q_2 = \frac{67}{256} \approx 0.2617$ approach it.

**Example P4.4.77 (offspring $0$, $1$, $2$ with mean $1$).** The equation $s = \left(\frac{1 + s}{2}\right)^2$ becomes $(1 - s)^2 = 0$, so the only root is $1$, and the population dies out with probability $1$ although its mean size stays $1$.

### Proof

The key step of the section is Theorem P4.4.56, and what follows is the chain rule. The variance formula can also be proved by conditioning on $N$: $\mathrm{Var}[S] = \mathrm{E}[\mathrm{Var}[S \mid N]] + \mathrm{Var}[\mathrm{E}[S \mid N]]$, with $\mathrm{Var}[S \mid N] = N \sigma^2$ and $\mathrm{E}[S \mid N] = N \mu$. This gives $\nu \sigma^2 + \tau^2 \mu^2$ at once. The proof by series avoids conditional variances.

Example P4.4.68 shows that the condition of Wald's identity cannot be dropped: if the decision to stop looks at the term that it adds, the mean of the sum can differ from the product of the means.

The hypothesis $G(0) > 0$ of Theorem P4.4.75 matters in the same way. For $G(z) = z$, where every individual has exactly one child, the mean is $1$ but nobody ever dies, so $\pi = 0$ and not $1$.

### Examples

Composing the series of two familiar laws can give a familiar law back.

**Example P4.4.78 (a geometric number of geometric terms).** Let $N$ be geometric with parameter $a$ and let each $X_i$ be geometric with parameter $b$. The series of $S$ is $F(G(z)) = \dfrac{a G}{1 - (1 - a) G}$ with $G = \dfrac{bz}{1 - (1 - b) z}$. This is $\dfrac{abz}{1 - (1 - b) z - (1 - a) b z} = \dfrac{abz}{1 - (1 - ab) z}$, which is the series of the geometric law with parameter $ab$. For $a = \frac12$ and $b = \frac13$ the law has the parameter $\frac16$, the mean $6$ (the product $2 \cdot 3$ of the means) and the variance $30$.

**Example P4.4.79 (a thinned count).** An item is kept with probability $p$ independently. If $n$ items arrive, the number kept has the series $(q + pz)^n$. For $n = 3$ and $p = \frac13$ the series is $\frac{(2 + z)^3}{27}$, with the mean $1$ and the variance $\frac23$.

### Exercises

Exercises 1, 2, 6 and 8 apply the formulas of the section. Exercises 3 and 7 check Wald's identity by a second method, and Exercise 9 asks why its condition holds. Exercises 4 and 10 study branching, and Exercise 5 thins a Poisson count.

1. [M15] Toss a fair coin twice to get $N$, the number of heads, and then toss a fair coin $N$ more times. Find the series, the mean and the variance of the number of heads in the second stage.
2. [M20] A loop runs $N$ times, where $N$ is uniform on $\{0, 1, 2, 3, 4\}$, and each pass costs $1$ with probability $\frac13$ and $0$ otherwise. Find the series of the total cost, its mean and its variance, and check the mean and the variance by the formula of the theorem.
3. [M22] Toss a fair coin until three tails come in a row. Find the mean number of tosses by a first-step analysis, and the mean number of heads by the identity of Wald. Check the second number by a first-step analysis of the heads.
4. [M25] An individual has $0$, $1$ or $2$ children with the probabilities $\frac14$, $\frac14$, $\frac12$. Find the series of the second generation, the probability that generation $2$ is empty, and the probability that the population dies out.
5. [M20] Let $N$ be Poisson with parameter $\mu$, and keep each of the $N$ items with probability $p$ independently. Prove that the number kept is Poisson with parameter $p \mu$.
6. [M20] Let $N$ be geometric with parameter $\frac14$, and roll a fair die $N$ times. Find the mean and the variance of the total, by the formulas for a random sum.
7. [M25] A fair die is rolled until a number at least $5$ shows. Let $S$ be the sum of all rolls including the last. Find $\mathrm{E}[S]$ by the identity of Wald, and check the result by conditioning on the last roll.
8. [M20] Let $W$ be the number of heads before the first tail for a coin with head probability $p = \frac35$. Find $\Pr(W \ge 4)$, the mean and the variance of $W$.
9. [M15] Toss a fair coin until the first head, and let $N$ be the number of tosses including the head. Let $S$ be the number of heads among the tosses $1, \dots, N$. Find $\mathrm{E}[N]$ and $\mathrm{E}[S]$, and say why the condition of Wald's identity holds.
10. [M25] The size $Z_n$ of generation $n$ of a branching process with the mean $\mu \ne 1$ and the variance $\sigma^2$ of the offspring has $\mathrm{Var}[Z_n] = \sigma^2 \mu^{n-1} \dfrac{\mu^n - 1}{\mu - 1}$. Prove this by induction with the formula for a random sum, and check it for $n = 2$ with the offspring $0, 1, 2$ with probabilities $\frac14, \frac14, \frac12$.

### Lean

Mathlib has the composition of polynomials and its chain rule. The project proves the mean and variance rules for a product of two series, but has nothing on the composition of probability series, Wald's identity or branching processes.

### Notes and history

The composition rule for the series of a random sum comes from the work on branching processes in the nineteenth century, where it was applied to the extinction of family names. Wald's identity comes from the sequential analysis of the nineteen forties. The text follows `GKP94` Section 8.3 and `MiUp17` Section 2.4.
