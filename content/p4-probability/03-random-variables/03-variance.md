---
title: Variance
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.2, MiUp17:3.1, MiUp17:3.2]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Variance

### Statement

The mean of a cost does not say how much the cost varies from run to run: two algorithms can have the same mean and very different spread. The variance measures the spread by the mean square of the distance from the mean. For a sum, the variance needs the covariances of the terms as well as their variances, and this rule gives the variance of the number of fixed points, of left-to-right maxima and of inversions in a random permutation.

**Definition P4.3.37 (variance).** Let $\mu = \mathrm{E}[X]$. The variance of $X$ is $\mathrm{Var}[X] = \mathrm{E}[(X - \mu)^2]$. The standard deviation is $\sqrt{\mathrm{Var}[X]}$.

Squares make the definition awkward to use, so the first theorem gives a form that is easier to compute and states how the variance responds to a change of scale.

**Theorem P4.3.38 (the computational form).** $\mathrm{Var}[X] = \mathrm{E}[X^2] - \mathrm{E}[X]^2$. For real numbers $a$ and $b$, $\mathrm{Var}[aX + b] = a^2 \mathrm{Var}[X]$. The variance is not negative.

*Proof.* Expand and use linearity. $(X - \mu)^2 = X^2 - 2 \mu X + \mu^2$ and use linearity: $\mathrm{E}[X^2] - 2 \mu \cdot \mu + \mu^2 = \mathrm{E}[X^2] - \mu^2$. The mean of $aX + b$ is $a \mu + b$, so $(aX + b) - (a \mu + b) = a (X - \mu)$, and the square has the factor $a^2$. The variance is the mean of a square, and each term of the sum is not negative. $\square$

Lean: Mathlib proves this form as `ProbabilityTheory.variance_eq_sub` (proved in Mathlib). The project defines the variance of a probability generating function as `TAOCP.S1_2_10.var`.

**Example P4.3.39.** For one die, the computational form gives $\mathrm{E}[R^2] = \frac{91}{6}$ and $\mathrm{E}[R] = \frac72$, so $\mathrm{Var}[R] = \frac{91}{6} - \frac{49}{4} = \frac{35}{12}$. For $2R + 3$ the variance is $4 \cdot \frac{35}{12} = \frac{35}{3}$: doubling the scale multiplies it by $4$ and the shift by $3$ does nothing.

**Example P4.3.40.** An indicator $I_A$ with $\Pr(A) = p$ has $I_A^2 = I_A$, so $\mathrm{Var}[I_A] = p - p^2 = p (1 - p)$. For $p = \frac12$ the variance is $\frac14$, and this is the largest value of $p (1 - p)$: a question with a certain answer has no spread, and one with an even chance has the most.

To handle sums one needs a measure of how two variables move together.

**Definition P4.3.41 (covariance).** $\mathrm{Cov}[X, Y] = \mathrm{E}[XY] - \mathrm{E}[X] \mathrm{E}[Y]$. The variables are uncorrelated if the covariance is $0$.

**Example P4.3.42.** For the red die $R$ and the sum $S$, $\mathrm{Cov}[R, S] = \frac{329}{12} - \frac{294}{12} = \frac{35}{12}$. This equals $\mathrm{Var}[R]$, because $S = R + B$ and $B$ is independent of $R$, so only the shared part $R$ contributes.

**Example P4.3.43.** The variables $X$ and $X^2$ of Example P4.3.29 are uncorrelated but not independent. Independent variables are uncorrelated by Theorem P4.3.27, and this example shows that the converse fails.

The covariances are exactly what the variance of a sum needs.

**Theorem P4.3.44 (the variance of a sum).** For random variables $X_1, \dots, X_n$,
$$\mathrm{Var}[X_1 + \cdots + X_n] = \sum_{i} \mathrm{Var}[X_i] + 2 \sum_{i < j} \mathrm{Cov}[X_i, X_j].$$
If the variables are pairwise independent, the covariances are $0$, and the variance of the sum is the sum of the variances.

*Proof.* The idea is to centre every variable first, so that the variance of the sum is the mean of a square. Let $Y_i = X_i - \mathrm{E}[X_i]$. The mean of $\sum Y_i$ is $0$, so the variance of $\sum X_i$ is $\mathrm{E}[(\sum Y_i)^2] = \sum_i \mathrm{E}[Y_i^2] + 2 \sum_{i < j} \mathrm{E}[Y_i Y_j]$. The term $\mathrm{E}[Y_i^2]$ is $\mathrm{Var}[X_i]$. The term $\mathrm{E}[Y_i Y_j] = \mathrm{E}[X_i X_j] - \mathrm{E}[X_i] \mathrm{E}[X_j]$ is the covariance. For independent $X_i, X_j$ it is $0$ by Theorem P4.3.27. $\square$

Lean: Mathlib proves the case of two independent variables as `ProbabilityTheory.IndepFun.variance_add` (proved in Mathlib).

**Example P4.3.45.** The simplest use is to independent terms. The number of heads in $n$ tosses of a coin with head probability $p$ is a sum of $n$ independent indicators, so its variance is $n p (1 - p)$. For $n = 3$ and $p = \frac12$ the value is $\frac34$, and a list of the eight words agrees: the counts $0, 1, 2, 3$ occur $1, 3, 3, 1$ times, $\mathrm{E}[X^2] = 3$, and $3 - \frac94 = \frac34$. The sum of two dice has the variance $2 \cdot \frac{35}{12} = \frac{35}{6}$.

**Example P4.3.46 (pairwise is enough).** The proof used independence only for pairs, so a pairwise independent family will do. Let $x_1, x_2$ be two independent bits. The three variables $x_1$, $x_2$ and $x_1 \oplus x_2$ are pairwise independent (Example P4.2.19) and each has the variance $\frac14$. Their sum is $0, 2, 2, 2$ on the four outcomes, with mean $\frac32$ and $\mathrm{E}[\text{sum}^2] = 3$, so the variance is $3 - \frac94 = \frac34 = 3 \cdot \frac14$. The sum rule holds although the three are not mutually independent.

The indicators of fixed points are dependent, so here the covariances are needed.

**Theorem P4.3.47 (the variance of the number of fixed points).** For $n \ge 2$, the number $F$ of fixed points of a uniform permutation has $\mathrm{Var}[F] = 1$.

*Proof.* The covariance of two indicators is small and positive, and there are enough pairs for it to matter. Write $F = \sum_i I_i$ with $I_i = I_{A_i}$. Each has variance $\frac1n (1 - \frac1n)$. For $i \ne j$ the product $I_i I_j$ is the indicator of "both are fixed", with probability $\frac{(n-2)!}{n!} = \frac1{n(n-1)}$. So $\mathrm{Cov}[I_i, I_j] = \frac1{n(n-1)} - \frac1{n^2} = \frac{1}{n^2 (n-1)}$. By Theorem P4.3.44, $\mathrm{Var}[F] = n \cdot \frac{n - 1}{n^2} + 2 \binom n2 \cdot \frac{1}{n^2 (n - 1)} = \frac{n - 1}{n} + \frac1n = 1$. $\square$

**Example P4.3.48.** For $n = 4$ the counts $0, 1, 2, 4$ occur $9, 8, 6, 1$ times, so $\mathrm{E}[F^2] = \frac{8 + 24 + 16}{24} = 2$ and $\mathrm{Var}[F] = 2 - 1 = 1$. For $n = 5$ the counts $0, 1, 2, 3, 5$ occur $44, 45, 20, 10, 1$ times, and the same computation gives $1$. For $n = 3$ the counts $0, 1, 3$ occur $2, 3, 1$ times, and $\mathrm{E}[F^2] = \frac{3 + 9}{6} = 2$. So the variance is $1$ also for $n = 3$.

For left-to-right maxima the covariances vanish, and the reason is that a permutation can be described by relative ranks, which are independent.

**Definition P4.3.49 (relative rank).** For a permutation $\sigma$ of $\{1, \dots, n\}$ and $1 \le k \le n$, the relative rank $r_k$ is the number of indices $j \le k$ with $\sigma_j \le \sigma_k$. So $1 \le r_k \le k$, and $r_k = k$ exactly when $\sigma_k$ is a left-to-right maximum.

**Example P4.3.50.** For $\sigma = 3\,1\,4\,2$ the relative ranks are $r = (1, 1, 3, 2)$. The permutation $2\,4\,1\,3$ has $r = (1, 2, 1, 3)$.

**Theorem P4.3.51 (independence of the relative ranks).** The map $\sigma \mapsto (r_1, \dots, r_n)$ is a bijection from the permutations of $\{1, \dots, n\}$ to the sequences with $1 \le r_k \le k$. So for a uniform $\sigma$ the relative ranks are independent, and $r_k$ is uniform on $\{1, \dots, k\}$.

*Proof.* The idea is to count: the two sets have the same size, so injectivity suffices, and injectivity follows by peeling off the last entry. There are $n!$ permutations and $1 \cdot 2 \cdots n = n!$ sequences, so it is enough to prove that the map is injective, by induction on $n$. For $n = 1$ there is one permutation. Let $n > 1$. The relative ranks $r_1, \dots, r_{n-1}$ of $\sigma$ are the relative ranks of the prefix $\sigma_1, \dots, \sigma_{n-1}$, and they depend only on the order pattern of the prefix, which is the permutation $\tau$ of $\{1, \dots, n-1\}$ that has the same order. By the induction hypothesis $r_1, \dots, r_{n-1}$ determine $\tau$. The rank $r_n$ says how many of the entries $\sigma_1, \dots, \sigma_n$ are at most $\sigma_n$, so it says where $\sigma_n$ lies in the order of the prefix. So the order pattern of the whole sequence is determined, and it is $\sigma$ itself, since $\sigma$ is a permutation of $\{1, \dots, n\}$. For the second claim, each sequence has the probability $\frac1{n!}$, which is the product of the numbers $\frac1k$. So $\Pr(r_1 = a_1, \dots, r_n = a_n) = \prod_k \Pr(r_k = a_k)$ with $\Pr(r_k = a) = \frac1k$. $\square$

**Theorem P4.3.52 (the number of left-to-right maxima).** Let $L$ be the number of left-to-right maxima of a uniform permutation of $\{1, \dots, n\}$. Then $\mathrm{E}[L] = H_n$ and $\mathrm{Var}[L] = H_n - H_n^{(2)}$, where $H_n^{(2)} = \sum_{k=1}^{n} \frac1{k^2}$.

*Proof.* The relative ranks make the indicators independent. Write $L = \sum_k J_k$ with $J_k = [r_k = k]$. By Theorem P4.3.51 the indicators $J_k$ are independent, as functions of independent variables (Theorem P4.3.14), and $\Pr(J_k = 1) = \frac1k$. By Theorem P4.3.44 and Example P4.3.40, $\mathrm{Var}[L] = \sum_k \frac1k (1 - \frac1k) = H_n - H_n^{(2)}$. $\square$

**Example P4.3.53.** For $n = 4$, $H_4 = \frac{25}{12}$ and $H_4^{(2)} = 1 + \frac14 + \frac19 + \frac1{16} = \frac{205}{144}$, so $\mathrm{Var}[L] = \frac{300 - 205}{144} = \frac{95}{144}$. The distribution $6, 11, 6, 1$ gives $\mathrm{E}[L^2] = \frac{6 + 44 + 54 + 16}{24} = 5$, and $5 - \frac{625}{144} = \frac{95}{144}$. A list of the $24$ permutations confirms the independence of the four indicators: all $16$ patterns of $(J_1, J_2, J_3, J_4)$ have the product probability.

### Proof

The method is to write the count as a sum of indicators, find the covariances of the indicators, and add. The covariance of two indicators is $\Pr(A \cap B) - \Pr(A) \Pr(B)$, so the variance of a count depends on the probabilities of pairs. For the fixed points the covariances are small and positive, and they bring the variance up to exactly $1$. For left-to-right maxima they are $0$, because of the bijection of relative ranks. The same method gives the variance of the number of inversions through the inversion table, as Exercise 3.3-5 shows.

### Examples

**Example P4.3.54 (inversions, small cases).** For $n = 3$ the numbers of inversions $0, 1, 1, 2, 2, 3$ have the mean $\frac32$ and $\mathrm{E}[X^2] = \frac{19}{6}$, so the variance is $\frac{19}{6} - \frac94 = \frac{11}{12}$. For $n = 4$ the distribution $1, 3, 5, 6, 5, 3, 1$ gives the variance $\frac{13}{6}$. Both agree with the formula $\frac{n (n-1) (2n + 5)}{72}$ of Exercise 3.3-5.

**Example P4.3.55 (collisions of a hash).** Hash $3$ keys into $4$ slots. The collision indicators of the three pairs are pairwise independent: for two different pairs the three keys involved share one key, and the probability that all three keys fall in the same slot is $\frac1{16} = \frac14 \cdot \frac14$. So the variance of the number of collisions is $3 \cdot \frac14 \cdot \frac34 = \frac9{16}$. A list of the $64$ assignments gives the mean $\frac34$ and the variance $\frac9{16}$.

### Exercises

Exercises 1 to 3 and 6 compute variances directly and by the rules of this section. Exercise 4 checks Example P4.3.46, and Exercise 7 computes covariances, including one for a dependent pair. Exercises 5 and 8 are the longer ones: each proves independence first and then deduces a variance.

1. [M10] Find the variance of one die and of the sum of two dice, and check the second by the distribution of Example P4.3.2.
2. [M15] Prove $\mathrm{Var}[aX + b] = a^2 \mathrm{Var}[X]$ and evaluate it for $X$ the number on a die, $a = 2$, $b = 3$.
3. [M20] Find the variance of the number of heads in $3$ tosses of a fair coin by a list of the eight words, and in $n$ tosses with head probability $p$ by Theorem P4.3.44.
4. [M20] Check Example P4.3.46: find the variance of $x_1 + x_2 + (x_1 \oplus x_2)$ and compare it with the sum of the three variances.
5. [M30] Let $c_k$ be the number of entries to the left of position $k$ that are larger than $\sigma_k$. Prove that $c_1, \dots, c_n$ are independent with $c_k$ uniform on $\{0, \dots, k - 1\}$, and deduce that the number of inversions has the variance $\frac{n (n-1) (2n + 5)}{72}$.
6. [M20] Find the variance of the number of fixed points for $n = 5$ from the counts $44, 45, 20, 10, 0, 1$.
7. [M20] Find $\mathrm{Cov}[R, S]$ for the red die and the sum of two dice, and the covariance of the maximum and the minimum.
8. [M25] Hash $3$ keys into $4$ slots. Prove that the collision indicators of two different pairs are independent, and find the variance of the number of collisions.

### Lean

Mathlib defines the variance and proves the computational form of Theorem P4.3.38 and the sum rule for two independent variables (proved in Mathlib). The project's Lean files define the mean and variance of a probability generating function and prove how both behave under products. They do not state the variance of the number of left-to-right maxima.

### Notes and history

The name standard deviation is due to Karl Pearson (1894), and the name variance to Fisher (1918). The idea of measuring the spread by a mean square is older, from Gauss and Laplace. The variance of a sum of independent variables underlies the early proofs of the law of large numbers. The variance of the number of left-to-right maxima, $H_n - H_n^{(2)}$, is the kind of result that Section 1.2.10 obtains from generating functions, and Chapter 4 of this volume derives it again in that way. `GKP94` Section 8.2 and `MiUp17` Section 3.1 treat the same ground with other examples.
