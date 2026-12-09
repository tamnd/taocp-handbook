---
title: Solutions to Chapter 3
sources: [GKP94, MiUp17]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 3: Random variables, expectation and variance

### Section 3.1: Random variables

**Exercise 3.1-1.** Count the outcomes of each value. The pairs with product $12$ are $(2, 6)$, $(3, 4)$, $(4, 3)$, $(6, 2)$, so the probability is $\frac4{36} = \frac19$. The $36$ products take $18$ different values.

**Exercise 3.1-2.** The distribution is a table of counts divided by $24$. Counting the $24$ permutations by their inversions gives the counts $1, 3, 5, 6, 5, 3, 1$ for $0, 1, \dots, 6$ inversions, and the sum of the counts is $24$, so the probabilities $\frac1{24}, \frac3{24}, \frac5{24}, \frac6{24}, \frac5{24}, \frac3{24}, \frac1{24}$ add to $1$.

**Exercise 3.1-3.** Indicators are functions on $\Omega$, so an identity between them can be checked one outcome at a time. At an outcome $\omega$ each indicator is $0$ or $1$. The product $I_A I_B$ is $1$ exactly when both are $1$, that is when $\omega \in A \cap B$. The value $1 - I_A$ is $1$ exactly when $\omega \notin A$. For the union, $I_{A \cup B} = 1 - (1 - I_A)(1 - I_B) = I_A + I_B - I_A I_B$. For three events, $I_{A \cup B \cup C} = 1 - (1 - I_A)(1 - I_B)(1 - I_C) = I_A + I_B + I_C - I_A I_B - I_A I_C - I_B I_C + I_A I_B I_C$.

**Exercise 3.1-4.** The idea is that a set of values is a disjoint union of single values, so the two conditions differ only by a sum. If the condition holds for all sets $U, V$, take $U = \{a\}$ and $V = \{b\}$ to get Definition P4.3.11. Conversely, let $X$ and $Y$ be independent. The event $\{X \in U, Y \in V\}$ is the disjoint union of the events $\{X = a, Y = b\}$ over $a \in U$ and $b \in V$ (only the finitely many values that the variables take matter). By independence the probability is $\sum_{a \in U} \sum_{b \in V} \Pr(X = a) \Pr(Y = b)$, which factors into $\Pr(X \in U) \Pr(Y \in V)$.

**Exercise 3.1-5.** One pair of values is enough to refute independence. The pair $(M_1, M_2) = (2, 5)$ comes from $(2, 5)$ and $(5, 2)$, so the probability is $\frac2{36} = \frac1{18}$. The product is $\frac9{36} \cdot \frac9{36} = \frac1{16}$. The two numbers differ, so $M_1$ and $M_2$ are not independent.

**Exercise 3.1-6.** List the $24$ permutations and count. Among the $24$ permutations, $6, 11, 6, 1$ have $1, 2, 3, 4$ left-to-right maxima. The probabilities are $\frac6{24}$, $\frac{11}{24}$, $\frac6{24}$, $\frac1{24}$.

**Exercise 3.1-7.** Given $X = a$, the value of $Z$ is fixed by $Y$, and $Y$ is uniform. For $a, c \in \{0, \dots, m - 1\}$, the event $\{X = a, (X + Y) \bmod m = c\}$ is the event $\{X = a, Y = (c - a) \bmod m\}$. By independence its probability is $\frac1m \cdot \frac1m$. Summing over $a$ gives $\Pr((X + Y) \bmod m = c) = \frac1m$. So the joint probability is the product of $\frac1m$ and $\frac1m$, and the two variables are independent with $Z$ uniform.

**Exercise 3.1-8.** Add one die to the distribution of two. The distribution of the sum $S$ of two dice has the counts $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ for $2, \dots, 12$. The sum of three dice is $S + D$ with a third die $D$ independent of $S$. The count for the value $v$ is the sum of the counts of $S$ at $v - 1, \dots, v - 6$. This gives $1, 3, 6, 10, 15, 21, 25, 27, 27, 25, 21, 15, 10, 6, 3, 1$ for $3, \dots, 18$. For $v = 10$ the counts of $S = 4, \dots, 9$ are $3 + 4 + 5 + 6 + 5 + 4 = 27$, so the probability is $\frac{27}{216} = \frac18$.

### Section 3.2: Expectation

**Exercise 3.2-1.** The two methods are Theorem P4.3.20 and Theorem P4.3.30. By values, $\frac{1 \cdot 1 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 + 5 \cdot 9 + 6 \cdot 11}{36} = \frac{161}{36}$. By tail sums, $\Pr(M_2 \ge k) = 1 - \frac{(k-1)^2}{36}$ for $k = 1, \dots, 6$, and the sum is $\frac{36 + 35 + 32 + 27 + 20 + 11}{36} = \frac{161}{36}$.

**Exercise 3.2-2.** The list and linearity must agree. The counts of fixed points $0, 1, 2, 3, 5$ occur $44, 45, 20, 10, 1$ times. The sum of count times frequency is $45 + 40 + 30 + 5 = 120$, so the mean is $\frac{120}{120} = 1$. By linearity the mean is $5 \cdot \frac15 = 1$.

**Exercise 3.2-3.** The formula is that of Example P4.3.26, and the list is the distribution given. The formula gives $\frac{5 \cdot 4}{4} = 5$. The sum of count times frequency is $4 + 18 + 45 + 80 + 110 + 120 + 105 + 72 + 36 + 10 = 600$, and $\frac{600}{120} = 5$.

**Exercise 3.2-4.** Count adjacent equal pairs with one indicator per position. For $i < n$ the probability that $w_i = w_{i+1}$ is $\frac1m$, since the letter $w_{i+1}$ must equal $w_i$. By linearity the mean is $\frac{n - 1}{m}$. For $n = 4$ and $m = 3$ it is $1$. Over the $81$ words there are $81$ equal adjacent pairs in all, and $\frac{81}{81} = 1$.

**Exercise 3.2-5.** Here the product rule holds because odd moments of a symmetric variable vanish, not because of independence. For $X$ uniform on $\{-1, 0, 1\}$, $\mathrm{E}[X \cdot X^2] = \mathrm{E}[X^3] = \frac{-1 + 0 + 1}{3} = 0$, and $\mathrm{E}[X] \mathrm{E}[X^2] = 0 \cdot \frac23 = 0$. So the product rule holds. The variables are not independent: $\Pr(X = 1, X^2 = 0) = 0$ and $\Pr(X = 1) \Pr(X^2 = 0) = \frac13 \cdot \frac13$.

**Exercise 3.2-6.** The idea is a symmetry that turns minima into maxima. The map $x \mapsto 6 - x$ on the entries is a bijection of the permutations of $\{1, \dots, 5\}$ that turns left-to-right minima into left-to-right maxima. So the mean is $H_5 = \frac{137}{60}$. The permutations with $1, \dots, 5$ left-to-right maxima number $24, 50, 35, 10, 1$, which gives $\frac{24 + 100 + 105 + 40 + 5}{120} = \frac{274}{120} = \frac{137}{60}$.

**Exercise 3.2-7.** This is Theorem P4.3.32 with $p = \frac13$ and $n = 6$. By Theorem P4.3.32 the mean is $3 \left(1 - \left(\frac23\right)^6\right) = 3 \cdot \frac{665}{729} = \frac{665}{243} \approx 2.737$. The limit is $\frac1p = 3$.

**Exercise 3.2-8.** Count the empty slots with one indicator per slot. Let $E_s$ be the event that slot $s$ stays empty. Each key avoids slot $s$ with probability $1 - \frac1m$, and the keys are independent, so $\Pr(E_s) = (1 - \frac1m)^n$. The number of empty slots is $\sum_s I_{E_s}$, so by linearity its mean is $m (1 - \frac1m)^n$. For $n = m = 4$ the value is $4 \cdot \left(\frac34\right)^4 = \frac{81}{64}$. This is the value of Example P4.3.36, and the $256$ assignments have $324$ empty slots in all, so the mean is $\frac{324}{256} = \frac{81}{64}$.

### Section 3.3: Variance

**Exercise 3.3-1.** Use the computational form of Theorem P4.3.38 for one die, additivity for two. For one die, $\mathrm{E}[R^2] = \frac{91}{6}$, so $\mathrm{Var}[R] = \frac{91}{6} - \frac{49}{4} = \frac{35}{12}$. The sum of two dice has the variance $2 \cdot \frac{35}{12} = \frac{35}{6}$ by Theorem P4.3.44. By the distribution, $\mathrm{E}[S^2] = \frac{4 + 18 + 48 + 100 + 180 + 294 + 320 + 324 + 300 + 242 + 144}{36} = \frac{1974}{36} = \frac{329}{6}$, and $\frac{329}{6} - 49 = \frac{35}{6}$.

**Exercise 3.3-2.** The shift $b$ cancels in the deviation, and the factor $a$ comes out squared. Subtracting the mean removes $b$. The mean of $aX + b$ is $a \mu + b$, so $(aX + b) - (a \mu + b) = a (X - \mu)$. The mean square is $a^2 \mathrm{E}[(X - \mu)^2]$. For $a = 2$ and $b = 3$ the variance is $4 \cdot \frac{35}{12} = \frac{35}{3}$.

**Exercise 3.3-3.** Do the eight words by hand, then the general case by Theorem P4.3.44. The counts of heads $0, 1, 2, 3$ occur $1, 3, 3, 1$ times, so $\mathrm{E}[X] = \frac{12}{8} = \frac32$ and $\mathrm{E}[X^2] = \frac{3 + 12 + 9}{8} = 3$, and the variance is $3 - \frac94 = \frac34$. For $n$ tosses, $X = \sum_i I_i$ with independent indicators of variance $p (1 - p)$, so $\mathrm{Var}[X] = n p (1 - p)$. For $n = 3$ and $p = \frac12$ this is $\frac34$.

**Exercise 3.3-4.** Compare the variance of the sum with the sum of the variances. The sum $x_1 + x_2 + (x_1 \oplus x_2)$ is $0, 2, 2, 2$ for $(x_1, x_2) = (0, 0), (0, 1), (1, 0), (1, 1)$. The mean is $\frac32$ and $\mathrm{E}[\text{sum}^2] = \frac{12}{4} = 3$, so the variance is $\frac34$. The three variances are $\frac14$ each, and their sum is $\frac34$. The variables are pairwise independent, so the covariances are $0$.

**Exercise 3.3-5.** The idea is that the inversions split into independent terms, one for each position. The number $c_k$ of entries to the left of position $k$ that are larger than $\sigma_k$ is $k - r_k$, where $r_k$ is the relative rank, because the $k - 1$ entries to the left are smaller than $\sigma_k$ in $r_k - 1$ cases. By Theorem P4.3.51 the variables $r_k$ are independent and uniform on $\{1, \dots, k\}$, so the variables $c_k = k - r_k$ are independent and uniform on $\{0, \dots, k - 1\}$ (Theorem P4.3.14). Each inversion is a pair $j < k$ with $\sigma_j > \sigma_k$, so the number of inversions is $\sum_k c_k$. A variable uniform on $k$ consecutive integers has the variance $\frac{k^2 - 1}{12}$, since the variance does not change if the values are shifted to $-\frac{k-1}{2}, \dots, \frac{k-1}{2}$ and the mean square of these is $\frac{k^2 - 1}{12}$. The sum of the variances is $\frac1{12} \left(\frac{n (n+1) (2n+1)}{6} - n\right) = \frac{n (2n^2 + 3n - 5)}{72} = \frac{n (n-1) (2n + 5)}{72}$. For $n = 4$ the value is $\frac{13}{6}$, and for $n = 5$ it is $\frac{25}{6}$, which agree with the distributions.

**Exercise 3.3-6.** Use the counts as weights for the second moment. The sum of count squared times frequency is $45 + 4 \cdot 20 + 9 \cdot 10 + 25 \cdot 1 = 240$, so $\mathrm{E}[F^2] = \frac{240}{120} = 2$ and $\mathrm{Var}[F] = 2 - 1 = 1$.

**Exercise 3.3-7.** The covariance of $R$ and $S$ is $\frac{329}{12} - \frac{294}{12} = \frac{35}{12}$. For the minimum $M_1$ and the maximum $M_2$, $M_1 M_2 = R B$, so $\mathrm{E}[M_1 M_2] = \frac{49}{4}$. The means are $\mathrm{E}[M_2] = \frac{161}{36}$ and $\mathrm{E}[M_1] = 7 - \frac{161}{36} = \frac{91}{36}$. So the covariance is $\frac{49}{4} - \frac{91 \cdot 161}{1296} = \frac{15876 - 14651}{1296} = \frac{1225}{1296}$, which is $\left(\frac{35}{36}\right)^2$.

**Exercise 3.3-8.** Pairwise independence is all that Theorem P4.3.44 needs. Let $C_{12}$, $C_{13}$, $C_{23}$ be the indicators of a collision of each pair. Each has probability $\frac14$. For two different pairs, for example $\{1, 2\}$ and $\{1, 3\}$, both collisions mean $h_1 = h_2 = h_3$, which has probability $\frac{4}{64} = \frac1{16} = \frac14 \cdot \frac14$. So the indicators are pairwise independent (for two events this is independence). By Theorem P4.3.44 the variance of the number of collisions is $3 \cdot \frac14 \cdot \frac34 = \frac9{16}$. Counting the $64$ assignments gives the same variance.

### Section 3.4: The inequalities of Markov and Chebyshev

**Exercise 3.4-1.** Markov's inequality gives the bound, and a two-valued variable attains it. By Markov's inequality, $\Pr(X \ge 6) \le \frac26 = \frac13$. The variable that is $6$ with probability $\frac13$ and $0$ otherwise has the mean $2$ and reaches the bound.

**Exercise 3.4-2.** Chebyshev's bound needs only the variance, and the exact value needs a count. The variance is $\frac{35}{6}$ and $t = 3$, so the bound is $\frac{35}{54} \approx 0.648$. The values of $S$ with $|S - 7| \ge 3$ are $2, 3, 4, 10, 11, 12$, with $1 + 2 + 3 + 3 + 2 + 1 = 12$ outcomes. The exact probability is $\frac{12}{36} = \frac13$.

**Exercise 3.4-3.** This is Markov's inequality for $X^2$. The event $|X| \ge a$ equals the event $X^2 \ge a^2$. Markov's inequality for $X^2 \ge 0$ gives $\Pr(X^2 \ge a^2) \le \mathrm{E}[X^2] / a^2$. The variable that is $\pm a$ with probability $\frac p2$ each and $0$ otherwise has $\mathrm{E}[X^2] = p a^2$ and $\Pr(|X| \ge a) = p$, so the bound is reached.

**Exercise 3.4-4.** The exact value is a sum of binomial terms, and Chebyshev's bound is far above it. The exact probability is the sum of $\binom{100}{k} / 2^{100}$ over $k \le 40$ and $k \ge 60$, which is $0.0569$ to four places. The Chebyshev bound is $\frac{25}{100} = 0.25$.

**Exercise 3.4-5.** Put the mass on $\mu \pm t$ and on $\mu$. Let $p = \frac{\sigma^2}{t^2} \le 1$. Let $X = \mu + t$ and $X = \mu - t$ with probability $\frac p2$ each, and $X = \mu$ otherwise. The mean is $\mu$ and the variance is $p t^2 = \sigma^2$. The event $|X - \mu| \ge t$ has the probability $p = \frac{\sigma^2}{t^2}$.

**Exercise 3.4-6.** Compare the exact value with both bounds. The probability is $\frac{10 + 1}{120} = \frac{11}{120} \approx 0.0917$. Markov's inequality gives $\Pr(F \ge 3) \le \frac13$. The event $F \ge 3$ is contained in $|F - 1| \ge 2$, so Chebyshev's inequality gives at most $\frac14$. Both bounds hold, and Chebyshev's is better.

**Exercise 3.4-7.** Chebyshev's inequality needs the distance from the mean to the threshold. The mean is $H_{1000} \approx 7.4855$ and the variance is $5.8415$. The event $L \ge 15$ is contained in $|L - 7.4855| \ge 7.5145$, and $7.5145^2 \approx 56.47$. Chebyshev's inequality gives $\Pr(L \ge 15) \le \frac{5.8415}{56.47} \approx 0.103$.

**Exercise 3.4-8.** Solve the bound of Corollary P4.3.62 for $n$. The bound is $\frac{1}{4 n \varepsilon^2}$ with $\varepsilon = 0.01$. The condition $\frac{1}{4 n \cdot 10^{-4}} \le 0.05$ means $n \ge \frac{1}{4 \cdot 10^{-4} \cdot 0.05} = 50000$. So $50000$ tosses are enough by this bound.
