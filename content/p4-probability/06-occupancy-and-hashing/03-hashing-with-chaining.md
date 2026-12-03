---
title: Hashing with chaining
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:5.4, SeFl13:8, GKP94:8.5]
requires: [P2.1, P2.6, P2.7, P2.8, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Hashing with chaining

### Statement

A table with $m$ slots stores each key in the list, or chain, of the slot that the hash function gives it. To look for a key, compute its slot and run along its chain. The cost is the number of keys on the chain that are compared with the sought key, and it depends on the lengths of the chains, which are the loads of the occupancy model of Section 6.1.

**Definition P4.6.37 (hashing with chaining).** Let $n$ keys be inserted one after another into a table of $m$ chains, key $i$ going to the chain $x_i$, where $x = (x_1, \dots, x_n)$ is a uniform sequence in $\{1, \dots, m\}^n$, and let each new key be put at the end of its chain. The length of the chain $j$ is the load $N_j$. A search for a key that is not in the table, whose chain is $j$, costs $N_j$ comparisons. A search for the key $i$ costs $1 + \#\{ l < i : x_l = x_i \}$ comparisons, the position of the key in its chain. The ratio $\alpha = \frac nm$ is the load factor.

**Example P4.6.38 (four keys, three chains).** Let $m = 3$ and $x = (2, 1, 2, 2)$. The chain $1$ holds the key $2$, the chain $2$ holds the keys $1, 3, 4$ in this order, and the chain $3$ is empty. The unsuccessful searches in the three chains cost $1, 3, 0$ comparisons, which is $\frac43 = \alpha$ on average. The successful searches for the keys $1, 2, 3, 4$ cost $1, 1, 2, 3$, which is $\frac74$ on average.

**Example P4.6.39 (three keys, two chains).** Let $m = 2$ and $x = (1, 1, 2)$. The chain $1$ holds the keys $1, 2$ and the chain $2$ holds the key $3$. The unsuccessful searches cost $2$ and $1$, which is $\frac32 = \alpha$ on average, and the successful searches cost $1, 2, 1$, whose total is $4$.

The load of one chain is a count of successes in independent trials, and the loads of different chains are slightly negatively correlated.

**Theorem P4.6.40 (the loads).** The load $N_j$ of a chain has the binomial law,
$$\Pr(N_j = k) = \binom nk \Bigl(\frac1m\Bigr)^k \Bigl(1 - \frac1m\Bigr)^{n-k},$$
with $\mathrm{E}[N_j] = \frac nm$ and $\mathrm{Var}[N_j] = \frac nm (1 - \frac1m)$. For $i \ne j$, $\mathrm{Cov}[N_i, N_j] = -\frac n{m^2}$, and $N_1 + \cdots + N_m = n$.

*Proof.* The load $N_j$ is the number of balls $a$ with $x_a = j$, a count of successes in $n$ independent trials with the success probability $\frac1m$, so Theorem P4.1.46 and the binomial series (Theorem P4.4.10) give the law, the mean and the variance. For the covariance, $N_i N_j$ is the number of ordered pairs $(a, b)$ with $x_a = i$ and $x_b = j$. Since $i \ne j$ these have $a \ne b$, and each such pair has probability $\frac1{m^2}$, so $\mathrm{E}[N_i N_j] = \frac{n(n-1)}{m^2}$. Then $\mathrm{Cov}[N_i, N_j] = \frac{n(n-1)}{m^2} - \frac{n^2}{m^2} = -\frac n{m^2}$. Every ball is in one chain, so the loads add up to $n$. $\square$

Lean: not yet stated in the project. Mathlib defines the binomial measure as `ProbabilityTheory.binomial`.

**Example P4.6.41 (three chains, four keys).** For $m = 3$ and $n = 4$ the loads are $(4,0,0)$ in $3$ sequences, $(3,1,0)$ in $24$, $(2,2,0)$ in $18$ and $(2,1,1)$ in $36$ of the $81$. The products $N_1 N_2$ added over all $81$ sequences give $108$, so $\mathrm{E}[N_1 N_2] = \frac{108}{81} = \frac43$. With $\mathrm{E}[N_1] = \mathrm{E}[N_2] = \frac43$ the covariance is $\frac43 - \frac{16}9 = -\frac49$, which is $-\frac{n}{m^2}$ as the theorem says.

**Example P4.6.42 (a chain of ten keys).** For $m = n = 10$ the load of a chain has the mean $1$ and the variance $0.9$, and the covariance of two loads is $-0.1$. The variance of the sum of all ten loads is $10 \cdot 0.9 + 90 \cdot (-0.1) = 0$, as it must be, since the sum is the constant $10$.

The next theorem gives the costs of the searches, averaged over the random table.

**Theorem P4.6.43 (the cost of a search).** (a) For a key that is not in the table, whose chain is uniform and independent of the table, the mean cost is $\alpha = \frac nm$, and the variance is $\frac nm(1 - \frac1m)$. (b) For every table, the sum of the costs of the successful searches for the $n$ keys is $n + C$, where $C = \sum_j \binom{N_j}{2}$ is the number of colliding pairs. So the average cost of a successful search for a uniformly chosen key has the mean and the variance
$$1 + \frac{n-1}{2m}, \qquad \frac{n-1}{2nm}\Bigl(1 - \frac1m\Bigr).$$

*Proof.* (a) The chain of the new key is uniform and independent of $x$, so it is the chain of a fixed index; the cost is a load $N_j$, with the mean and variance of the previous theorem.

(b) A chain with $N$ keys has the keys at the positions $1, 2, \dots, N$, so the costs of its keys add up to $\frac{N(N+1)}2 = N + \binom N2$. Summing over the chains gives $n + C$. Divide by $n$: the average cost is $1 + \frac Cn$, and the mean and the variance of $C$ are in the theorem on colliding pairs (Section 6.1), $\mathrm{E}[C] = \frac{n(n-1)}{2m}$ and $\mathrm{Var}[C] = \frac{n(n-1)}{2m}(1 - \frac1m)$. So the mean is $1 + \frac{n-1}{2m}$, and the variance is $\frac{\mathrm{Var}[C]}{n^2} = \frac{n-1}{2nm}(1 - \frac1m)$. $\square$

Lean: not yet stated in the project.

**Example P4.6.44 (the two tables above).** In the table with $m = 3$ and $x = (2, 1, 2, 2)$ the number of colliding pairs is $C = \binom32 = 3$, and the sum of the costs of the successful searches is $4 + 3 = 7$, as found above. In the table with $m = 2$ and $x = (1, 1, 2)$, $C = 1$ and the sum is $3 + 1 = 4$.

**Example P4.6.45 (a full table).** For $m = n = 10$ the mean cost of a successful search is $1 + \frac9{20} = 1.45$, the variance of the average over the keys is $\frac{9}{200} \cdot \frac{9}{10} = 0.0405$, and the standard deviation is $0.2012$. For $m = n = 1000$ the mean is $1.4995$. A table that is full on average has a cost near $1.5$ per successful search, however large it is.

Both parts are exact, so a complete list of small tables must reproduce them, and it does: for every $m \le 4$ and $n \le 6$ with $m^n \le 20000$, the mean over all the tables of the average successful cost is $1 + \frac{n-1}{2m}$, its variance is the value above, and the mean unsuccessful cost is $\frac nm$.

For a fixed load factor, the load of a chain is close to a Poisson variable, with an error of order $\frac1m$ that has an explicit bound.

**Theorem P4.6.46 (the Poisson limit for the load of a chain).** Let $N$ be the load of a chain and let $Y$ have the Poisson law with parameter $\alpha = \frac nm$ (Definition P4.4.44). For every set $A$ of non-negative integers,
$$\bigl| \Pr(N \in A) - \Pr(Y \in A) \bigr| \le \frac{n}{m^2}.$$

*Proof.* The load is the sum $N = X_1 + \cdots + X_n$ of the independent indicators $X_a = [x_a = j]$, each with $\Pr(X_a = 1) = p = \frac1m$. The idea is to couple each indicator with a Poisson variable so that they differ rarely. Let $Y_a$ have the Poisson law with parameter $p$. Define $X_a$ from $Y_a$ as follows: if $Y_a \ge 1$, put $X_a = 1$; if $Y_a = 0$, put $X_a = 0$ with the probability $\frac{1-p}{e^{-p}}$ (which is at most $1$, since $1 - p \le e^{-p}$) and $X_a = 1$ otherwise, using a fresh random choice. Then $\Pr(X_a = 0) = e^{-p} \cdot \frac{1-p}{e^{-p}} = 1 - p$, so $X_a$ is an indicator with the right law. The two variables differ exactly when $Y_a = 0$ and $X_a = 1$, or $Y_a \ge 2$, so
$$\Pr(X_a \ne Y_a) = \bigl(e^{-p} - (1-p)\bigr) + \bigl(1 - e^{-p} - p e^{-p}\bigr) = p (1 - e^{-p}) \le p^2.$$
Take the $n$ pairs $(X_a, Y_a)$ independent. The sum $Y = Y_1 + \cdots + Y_n$ has the series $e^{np(z-1)}$ by the product rule (Theorem P4.4.7), the series of the Poisson law with parameter $np = \alpha$. If all $X_a = Y_a$ then $N = Y$, so $|\Pr(N \in A) - \Pr(Y \in A)| \le \Pr(N \ne Y) \le \sum_a \Pr(X_a \ne Y_a) \le np^2 = \frac n{m^2}$. $\square$

Lean: not yet stated in the project. Mathlib has the Poisson law and the limit of the binomial law to it in a general form, but not this bound.

**Example P4.6.47 (ten chains, ten keys).** For $m = n = 10$ the load has the probabilities $0.3487, 0.3874, 0.1937, 0.0574, 0.0112$ for $k = 0, \dots, 4$, and the Poisson law with parameter $1$ has $0.3679, 0.3679, 0.1839, 0.0613, 0.0153$. The largest difference between the two probabilities of one set, which is half the sum of the absolute differences over all $k$, is $0.0293$, below the bound $0.1$.

**Example P4.6.48 (larger tables).** For $m = n = 100$ the distance is $0.00278$ against the bound $0.01$, and for $m = n = 1000$ it is $0.000276$ against $0.001$. The bound is too large by the factor of $3.6$ but has the right order $\frac1m$.

The chain that is searched is a typical one, but the table is only as good as its worst chain, so the longest chain matters too.

**Definition P4.6.49 (the longest chain).** In the space of the $m^n$ sequences, $L = \max_j N_j$ is the length of the longest chain.

**Example P4.6.50 (three chains, four keys).** For $m = 3$ and $n = 4$ the loads $(4,0,0)$, $(3,1,0)$, $(2,2,0)$ and $(2,1,1)$ occur $3$, $24$, $18$ and $36$ times, so $L = 4$ in $3$ sequences, $L = 3$ in $24$ and $L = 2$ in $18 + 36 = 54$.

**Example P4.6.51 (four chains, three keys).** For $m = 4$ and $n = 3$ the loads $(3,0,0,0)$, $(2,1,0,0)$ and $(1,1,1,0)$ occur $4$, $36$ and $24$ times, so $L = 3, 2, 1$ with these counts.

**Theorem P4.6.52 (the law of the longest chain).** For $k \ge 0$,
$$\Pr(L \le k) = \frac{n!}{m^n} \, [z^n] \Bigl( \sum_{i=0}^{k} \frac{z^i}{i!} \Bigr)^m.$$
For $k \ge 1$, $\Pr(L \ge k) \le m \binom nk m^{-k} \le m \frac{\alpha^k}{k!}$.

*Proof.* The number of sequences with the loads $(n_1, \dots, n_m)$ is the multinomial coefficient $\frac{n!}{n_1! \cdots n_m!}$. The event $L \le k$ is the union of the cases with every $n_j \le k$. The sum of $\frac{1}{n_1! \cdots n_m!}$ over the vectors with $n_j \le k$ and total $n$ is the coefficient of $z^n$ in the $m$-th power of $\sum_{i \le k} \frac{z^i}{i!}$, since the coefficient of $z^n$ in a product collects exactly the products of one coefficient from each factor with the exponents adding up to $n$. Multiply by $n!$ and divide by $m^n$.

For the bound, $L \ge k$ means that some chain has at least $k$ keys, so some set of $k$ keys is in one chain. For a fixed chain $j$ and a fixed set of $k$ keys the probability that all of them are in the chain $j$ is $m^{-k}$. The number of pairs of a chain and a set of $k$ keys is $m \binom nk$, and the union bound (Theorem P4.1.27) gives the first inequality. The second follows from $\binom nk \le \frac{n^k}{k!}$ and $\alpha = \frac nm$. $\square$

Lean: not yet stated in the project.

**Example P4.6.53 (eight chains, eight keys).** For $m = n = 8$ the law of $L$ is $\Pr(L = 1) = \frac{315}{131072}$, $\Pr(L = 2) = \frac{522585}{1048576} = 0.4984$, $\Pr(L = 3) = \frac{53655}{131072} = 0.4093$, $\Pr(L = 4) = 0.0800$, $\Pr(L = 5) = 0.00916$, $\Pr(L = 6) = 0.00065$, $\Pr(L = 7) = 0.000027$ and $\Pr(L = 8) = \frac1{2097152}$. The sum $\Pr(L \ge 5) = \frac{20637}{2097152} = 0.00984$ is far below the union bound $\frac8{5!} = 0.0667$.

For every $m \le 5$ and $n \le 7$ with $m^n \le 80000$, forty pairs $(m, n)$ in all, the formula gives the same law as a count of all the sequences.

The formula is a polynomial computation, so it gives the law of $L$ in exact fractions for tables far too large to list. For tables that are full on average ($m = n$) the mean and the variance of $L$ are as follows, beside the quantity $\ln m / \ln \ln m$ that governs the growth of $L$ for large $m$. The mean grows slowly and the variance stays below $0.6$, so the longest chain of a full table is a nearly fixed number, about four for a hundred chains.

| $m = n$ | $\mathrm{E}[L]$ | $\mathrm{Var}[L]$ | $\ln m / \ln\ln m$ |
|---|---|---|---|
| $4$ | $2.125$ | $0.3281$ | $4.244$ |
| $8$ | $2.597$ | $0.4688$ | $2.84$ |
| $16$ | $3.078$ | $0.5564$ | $2.72$ |
| $32$ | $3.533$ | $0.5571$ | $2.79$ |
| $64$ | $3.958$ | $0.5900$ | $2.92$ |
| $100$ | $4.233$ | $0.5697$ | $3.02$ |

For $m = 3$, $n = 4$ the same method gives $\mathrm{E}[L] = \frac{64}{27}$ and $\mathrm{Var}[L] = \frac{224}{729}$, and for $m = 4$, $n = 3$ it gives $\frac{27}{16}$ and $\frac{87}{256}$, which agree with the direct count above.

The upper bound gives a bound of the right form for the size of the longest chain when $n = m$.

**Theorem P4.6.54 (a bound for the longest chain).** Let $n = m \ge 3$ and $k = \lceil \frac{3 \ln m}{\ln \ln m} \rceil$. Then $\Pr(L \ge k) \le \frac1m$.

*Proof.* By the previous theorem with $\alpha = 1$, $\Pr(L \ge k) \le \frac m{k!}$, so it is enough to show that $k! \ge m^2$. From $e^k = \sum_j \frac{k^j}{j!} \ge \frac{k^k}{k!}$ it follows that $k! \ge (k/e)^k = e^{g(k)}$ with $g(t) = t (\ln t - 1)$. The function $g$ increases for $t \ge 1$, because $g'(t) = \ln t$. Put $x = \ln m > 1$ and $y = \ln x > 0$, so that $k \ge t_0 = \frac{3x}y \ge 1$, and $g(k) \ge g(t_0)$. Since $\ln t_0 = \ln 3 + y - \ln y$,
$$g(t_0) = \frac{3x}{y} \bigl( y + \ln 3 - 1 - \ln y \bigr) = 3x + \frac{3x}y (\ln 3 - 1 - \ln y).$$
Now $g(t_0) \ge 2x$ is equivalent to $\frac y3 - \ln y \ge 1 - \ln 3$, and the function $h(y) = \frac y3 - \ln y$ has the derivative $\frac13 - \frac1y$, so it has the least value $h(3) = 1 - \ln 3$ at $y = 3$. Hence $g(k) \ge 2x = 2 \ln m$ and $k! \ge m^2$. $\square$

Lean: Mathlib has `Real.pow_div_factorial_le_exp`, which is $\frac{x^k}{k!} \le e^x$ for $x \ge 0$ (proved in Mathlib).

**Example P4.6.55 (the bound and the truth).** For $m = 100$ the theorem gives $k = 10$, so $\Pr(L \ge 10) \le 0.01$, while the exact law has $\mathrm{E}[L] = 4.23$, $\Pr(L \ge 7) = 0.0071$ and $\Pr(L \ge 6) = 0.0524$. For $m = 1000$ the theorem gives $k = 11$ and for $m = 10^6$ it gives $k = 16$. The theorem also bounds the mean: since $L \le n$ in every outcome, $\mathrm{E}[L] \le (k - 1) + n \Pr(L \ge k) \le (k - 1) + 1 = k$, so $\mathrm{E}[L] \le \lceil 3 \ln m / \ln \ln m \rceil$ whenever $n = m \ge 3$.

The factor $3$ is not the truth. Gonnet proved in 1981 that $\mathrm{E}[L]$ is asymptotic to $\frac{\ln m}{\ln \ln m}$ when $n = m$; this result is stated here and not proved. Its upper half is the bound above with a better constant. Its lower half, that the longest chain is at least $(1 - \varepsilon) \frac{\ln m}{\ln \ln m}$ with a probability that tends to $1$, needs the second moment method applied to the number of chains with many keys. Chapter 7 gives the tools for a fixed table, the exact second moment bound for the heavy bins in Theorem P4.7.11 and the upper bound for the maximum load in Theorem P4.7.44, and the asymptotic estimates that turn them into the lower half belong to P5. The table above shows how slowly the limit is reached: the quotient $\mathrm{E}[L] / (\ln m / \ln \ln m)$ is $0.91$ for $m = 8$ and $1.40$ for $m = 100$, still on its way to $1$.

### Proof

The three results on search costs rest on one device: a quantity that looks like a function of the whole table, the average cost of a successful search, is the number of keys plus the number of colliding pairs, so the variable $C$ of Section 6.1 carries both its mean and its variance. The Poisson theorem rests on a second device, the coupling, in which two laws are put on one space so that the probability of a disagreement bounds the distance between them. The theorem on the longest chain rests on counting the sequences by their load vectors, which turns a maximum into a coefficient of a power of a polynomial.

### Examples

**Example P4.6.56 (a table at load factor $3$).** A table with $m = 100$ chains and $n = 300$ keys has the load $\alpha = 3$. An unsuccessful search costs $3$ comparisons on average, with the variance $3 \cdot 0.99 = 2.97$, and a successful search costs $1 + \frac{299}{200} = 2.495$ on average. The load of a chain differs from the Poisson law with parameter $3$ by at most $0.03$ in total variation, by the bound $\frac n{m^2}$, and by $0.0025$ in a computation of the exact distance.

**Example P4.6.57 (a table of a thousand chains).** Hash $n = 1000$ keys into $m = 1000$ chains. A successful search costs $1.4995$ comparisons on average and an unsuccessful one costs $1$. By the bound of this section the longest chain has fewer than $k = 11$ keys with probability at least $0.999$. So a search costs one or two comparisons on average, and in at least $999$ tables out of a thousand no search, successful or not, costs more than ten.

### Exercises

Exercises 1 to 3 compute the costs of a table of small size, Exercises 4 and 5 deal with the covariance of the loads and the cost of an insertion, and Exercises 6 to 8 are about the longest chain and the Poisson approximation.

1. [10] Eight keys are hashed to five chains. Find the mean cost of an unsuccessful search and of a successful search.
2. [M20] Keys are put at the front of their chains instead of at the end. Show that the sum of the costs of the successful searches for the $n$ keys is again $n + C$ in every table, so that the mean and the variance of the average cost do not change.
3. [M22] For $m = 4$, $n = 3$, list the $64$ sequences by their loads and verify the theorem on the cost of a search by computing $\mathrm{E}[C]$ and $\mathrm{Var}[C]$ from the list.
4. [M22] Find $\mathrm{Var}[N_1 + N_2]$ in two ways, by the covariance of the loads and from the fact that $N_1 + N_2 = n - (N_3 + \cdots + N_m)$.
5. [M25] Prove that the probability that a chain has at least two keys is at most $\binom n2 \frac1{m^2}$ and compare it with the exact value $1 - (1 - \frac1m)^n - \frac nm (1 - \frac1m)^{n-1}$ for $m = n = 10$.
6. [M20] Using the formula for the law of $L$, find $\Pr(L \le 2)$ for $m = n = 5$ and check it by counting sequences with the loads $(1,1,1,1,1)$, $(2,1,1,1,0)$ and $(2,2,1,0,0)$.
7. [M20] For $m = n = 100$ find the bound $\frac m{k!}$ on $\Pr(L \ge k)$ for $k = 5, 6, 7$, and compare it with the exact values $0.2984$, $0.0524$ and $0.0071$ of the law of $L$. For which $k$ is the bound useful?
8. [M30] Prove that $\mathrm{E}[L] \le \frac nm + \sqrt{n (1 - \frac1m)}$ for every $m$ and $n$, by bounding the largest of the numbers $N_j - \frac nm$ by the square root of the sum of their squares, and compare it with $\mathrm{E}[L] = 4.23$ for $m = n = 100$.

### Lean

The project has no statement on hashing with chaining. For the open addressing methods in Section 6.4 the project has a model of the tables and the exact means. Mathlib has the binomial measure, `Real.pow_div_factorial_le_exp`, the harmonic numbers and the descending factorial, but no Poisson approximation with a bound.

### Notes and history

Hashing with chaining was proposed by H. P. Luhn in 1953, and its exact averages are treated in TAOCP Section 6.4. The longest chain was studied by Gonnet in 1981, who found the mean $\frac{\ln m}{\ln \ln m}$ to the first order. A bound of order $\sum p_a^2$ on the distance between a sum of independent indicators and the Poisson law is due to Le Cam (1960); the coupling proof given here is a later and shorter route to it. `MiUp17` Section 5.4 treats the Poisson approximation, `GKP94` Section 8.5 the costs of chaining, and `SeFl13` Chapter 9 the occupancy distributions. The text follows these sources with its own examples and exercises.
