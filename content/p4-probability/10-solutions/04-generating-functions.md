---
title: Solutions to Chapter 4
sources: [GKP94, MiUp17, SeFl13]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 4: Generating functions and recurrences in probability

### Section 4.1: The probability generating function

**Exercise 4.1-1.** The series is $\left(\frac34 + \frac z4\right)^3 = \frac{27 + 27z + 9z^2 + z^3}{64}$. The probability of at least two heads is $\frac{9 + 1}{64} = \frac5{32}$.

**Exercise 4.1-2.** Of the $16$ ordered pairs, $4$ have difference $0$, $6$ have difference $1$, $4$ have difference $2$ and $2$ have difference $3$. So $G_X(z) = \frac{4 + 6z + 4z^2 + 2z^3}{16}$. The tail probabilities $\Pr(X > 0), \Pr(X > 1), \Pr(X > 2)$ are $\frac{12}{16}, \frac6{16}, \frac2{16}$, and the series is $\frac{12 + 6z + 2z^2}{16}$. Multiply by $1 - z$: $\frac{12 - 6z - 4z^2 - 2z^3}{16}$. The result is $1 - G_X(z)$, since $1 - \frac{4}{16} = \frac{12}{16}$.

**Exercise 4.1-3.** A sum over the cube roots of unity keeps every third coefficient. Let $\omega = e^{2\pi i/3}$ and $G(z) = \left(\frac{1 + z}2\right)^6$. The probability is $\frac13 \left( G(1) + G(\omega) + G(\omega^2) \right)$. Since $1 + \omega = -\omega^2$ and $1 + \omega^2 = -\omega$, $(1 + \omega)^6 = (1 + \omega^2)^6 = 1$, so $G(\omega) = G(\omega^2) = \frac1{64}$. The probability is $\frac13 \cdot \frac{64 + 1 + 1}{64} = \frac{22}{64} = \frac{11}{32}$. The count is $\binom60 + \binom63 + \binom66 = 1 + 20 + 1 = 22$ out of $64$.

**Exercise 4.1-4.** The number is the coefficient of $z^{14}$ in $\left(\frac{1 - z^6}{1 - z}\right)^4 = (1 - z^6)^4 (1 - z)^{-4}$. The coefficient of $z^k$ in $(1 - z)^{-4}$ is $\binom{k+3}3$. So the number is $\binom{17}3 - 4 \binom{11}3 + 6 \binom53 = 680 - 660 + 60 = 80$. Counting the $6^4$ tuples directly also gives $80$.

**Exercise 4.1-5.** The series of one variable is a palindrome, and a product of palindromes is one. The series of one variable is $g(z) = \frac{1 + z + \cdots + z^{m-1}}{m}$, and $z^{m-1} g(1/z) = g(z)$. So $G = g^n$ satisfies $z^{n(m-1)} G(1/z) = G(z)$. The coefficient of $z^k$ on the left is the coefficient of $z^{n(m-1) - k}$ in $G$, and on the right it is the coefficient of $z^k$. So $\Pr(S = k) = \Pr(S = n(m-1) - k)$.

**Exercise 4.1-6.** A marker $z$ on each $\mathsf a$ turns the count into a coefficient problem. Mark each letter $\mathsf a$ by $z$ and each other letter by $1$. One letter has the series $2 + z$, and $n$ letters have $(2 + z)^n$, whose coefficient of $z^k$ is the number of words with $k$ letters $\mathsf a$. The words with an even $k$ number $\frac{(2 + 1)^n + (2 - 1)^n}{2} = \frac{3^n + 1}2$, since $\frac{G(1) + G(-1)}{2}$ keeps the even coefficients. For $n = 5$ the number is $\frac{243 + 1}{2} = 122$, and among the $243$ words exactly $122$ have an even number of letters $\mathsf a$.

**Exercise 4.1-7.** The series is $(p_0 + p_1 z + p_2 z^2 + \cdots)^n$. The coefficient of $z^0$ is $p_0^n$. The coefficient of $z^1$ is $n p_0^{n-1} p_1$. The coefficient of $z^2$ comes from one factor with $z^2$, which gives $n p_0^{n-1} p_2$, or two factors with $z$, which gives $\binom n2 p_0^{n-2} p_1^2$. So $\Pr(S = 2) = n p_0^{n-1} p_2 + \binom n2 p_0^{n-2} p_1^2$.

**Exercise 4.1-8.** Nonnegative coefficients make every derivative nonnegative on $[0, 1)$. Write $G(z) = \sum p_k z^k$ with $p_k \ge 0$. For $0 \le z < 1$, $G'(z) = \sum_{k \ge 1} k p_k z^{k-1} \ge 0$ and $G''(z) = \sum_{k \ge 2} k (k-1) p_k z^{k-2} \ge 0$. So $G$ is non-decreasing and convex. If $p_k > 0$ for some $k \ge 1$, then $G'(z) \ge k p_k z^{k-1} > 0$ for $0 < z < 1$, so $G$ is strictly increasing on $(0, 1)$. Otherwise $p_k = 0$ for all $k \ge 1$, so $p_0 = 1$.

### Section 4.2: Mean and variance from the series

**Exercise 4.2-1.** The series is $\left(\frac45 + \frac z5\right)^{10}$. The mean is $10 \cdot \frac15 = 2$ and the variance is $10 \cdot \frac15 \cdot \frac45 = \frac85$.

**Exercise 4.2-2.** The mean is $H_8 = \frac{761}{280}$. The variance is $H_8 - H_8^{(2)} = \frac{761}{280} - \frac{1077749}{705600} = \frac{839971}{705600}$, which is $1.1904$ to four decimals.

**Exercise 4.2-3.** The series is $\frac1{24}(1 + z)(1 + z + z^2)(1 + z + z^2 + z^3)$. The product of the first two factors is $1 + 2z + 2z^2 + z^3$. Multiplying by $1 + z + z^2 + z^3$ gives each coefficient as the sum of four consecutive coefficients of $1 + 2z + 2z^2 + z^3$, padded with zeros: $1, 3, 5, 6, 5, 3, 1$. The sum is $24$. These are the counts of the $24$ permutations of Exercise 3.1-2.

**Exercise 4.2-4.** A roll shows a number at most $2$ with probability $p = \frac13$, so $T$ is geometric. The series is $\frac{z/3}{1 - 2z/3} = \frac{z}{3 - 2z}$, the mean is $3$ and the variance is $\frac{2/3}{1/9} = 6$. The event $T \ge 4$ means that the first three rolls fail, so $\Pr(T \ge 4) = \left(\frac23\right)^3 = \frac8{27}$.

**Exercise 4.2-5.** $T_2 = k$ means that trial $k$ succeeds and exactly one of the trials $1, \dots, k-1$ succeeds. There are $k - 1$ places for that success, each with the probability $p^2 q^{k-2}$. So $\Pr(T_2 = k) = (k - 1) p^2 q^{k-2}$. For $p = \frac13$ and $k = 6$ the value is $5 \cdot \frac19 \cdot \left(\frac23\right)^4 = \frac{80}{729}$.

**Exercise 4.2-6.** Centring at the mean leaves only $\kappa_1$ changed, so expand the logarithm of the centred series. Let $Y = X - \mu$, with $\mathrm{E}[Y] = 0$, $\mathrm{E}[Y^2] = \sigma^2$ and $m_j = \mathrm{E}[Y^j]$. Shifting $X$ by $\mu$ changes only $\kappa_1$, since $\ln \mathrm{E}[e^{tX}] = \mu t + \ln \mathrm{E}[e^{tY}]$. Now $\mathrm{E}[e^{tY}] = 1 + u$ with $u = \frac{\sigma^2 t^2}{2} + \frac{m_3 t^3}{6} + \frac{m_4 t^4}{24} + \cdots$. In $\ln(1 + u) = u - \frac{u^2}2 + \cdots$ the coefficient of $t^4$ is $\frac{m_4}{24} - \frac12 \cdot \frac{\sigma^4}{4} = \frac{m_4}{24} - \frac{\sigma^4}{8}$. The cumulant is $4!$ times this, which is $m_4 - 3 \sigma^4$. For one indicator with $p = \frac12$, $Y = \pm \frac12$, $m_4 = \frac1{16}$ and $\sigma^2 = \frac14$, so $\kappa_4 = \frac1{16} - \frac3{16} = -\frac18$.

**Exercise 4.2-7.** The probability is $\sum_{k \text{ even}} e^{-\mu} \frac{\mu^k}{k!} = e^{-\mu} \cdot \frac{e^{\mu} + e^{-\mu}}{2} = \frac{1 + e^{-2\mu}}{2}$. For $\mu = 1$ the value is $\frac{1 + 0.135335}{2} = 0.5677$.

**Exercise 4.2-8.** The tail of the geometric law is a power, and a power is exactly what the memoryless rule forces. Since $\Pr(T > m) = q^m$ for the geometric law, $\Pr(T > m + j \mid T > m) = \frac{q^{m+j}}{q^m} = q^j = \Pr(T > j)$. Conversely, let $s_m = \Pr(T > m)$, so $s_0 = 1$, and let the property hold. Then $s_{m+1} = s_m s_1$ whenever $s_m > 0$, so by induction $s_m = s_1^m$ for all $m$ (if $s_1 = 0$, then $s_m = 0$ for $m \ge 1$ and $T = 1$, which is geometric with $p = 1$). The law is on $\{1, 2, \dots\}$, so $s_m \to 0$, and $s_1 < 1$. Put $q = s_1$ and $p = 1 - q$. Then $\Pr(T = k) = s_{k-1} - s_k = q^{k-1} p$.

**Exercise 4.2-9.** Splitting off one factor gives the recurrence. Let $P_n(z) = z (z + 1) \cdots (z + n - 1) = n! \, G_{L_n}(z) = \sum_k {n \brack k} z^k$. Then $P_{n+1}(z) = (z + n) P_n(z)$. The coefficient of $z^k$ on the left is ${n+1 \brack k}$, and on the right it is ${n \brack k-1} + n {n \brack k}$. This is the recurrence. At $z = 1$, $\sum_k {n \brack k} = P_n(1) = 1 \cdot 2 \cdots n = n!$.

**Exercise 4.2-10.** For $n = 9$ the mean is $\frac{9 \cdot 8}{4} = 18$ and the variance is $\frac{9 \cdot 8 \cdot 23}{72} = 23$. The number of permutations with $18$ inversions is the coefficient of $z^{18}$ in $\prod_{k=1}^{9} (1 + z + \cdots + z^{k-1})$, which is $29228$ (the product of the nine factors, expanded by the same window sums as in Exercise 4.2-3). The probability is $\frac{29228}{362880} = \frac{7307}{90720} = 0.0805$.

### Section 4.3: Random sums and branching

**Exercise 4.3-1.** A random sum has the series $F(G(z))$. Here $N$ is the number of heads in two fair tosses, $F(z) = \left(\frac{1 + z}2\right)^2$, and each term has $G(z) = \frac{1 + z}2$. So $G_S(z) = F(G(z)) = \left(\frac{1 + (1 + z)/2}{2}\right)^2 = \left(\frac{3 + z}4\right)^2 = \frac{9 + 6z + z^2}{16}$. The numbers are $\nu = 1$, $\tau^2 = \frac12$, $\mu = \frac12$, $\sigma^2 = \frac14$. The mean is $\nu \mu = \frac12$ and the variance is $\nu \sigma^2 + \tau^2 \mu^2 = \frac14 + \frac18 = \frac38$. The series gives the same: it is a binomial law with $n = 2$ and $p = \frac14$, with the mean $\frac12$ and the variance $2 \cdot \frac14 \cdot \frac34 = \frac38$.

**Exercise 4.3-2.** The series of $N$ is $F(z) = \frac{1 + z + z^2 + z^3 + z^4}{5}$ and each pass has $G(z) = \frac{2 + z}{3}$. So $G_S(z) = \frac15 \sum_{k=0}^{4} \left(\frac{2 + z}3\right)^k = \frac{211 + 131 z + 51 z^2 + 11 z^3 + z^4}{405}$. For $N$, $\nu = 2$ and $\tau^2 = \frac{25 - 1}{12} = 2$. For a pass, $\mu = \frac13$ and $\sigma^2 = \frac29$. The formula gives mean $\nu \mu = \frac23$ and variance $\nu \sigma^2 + \tau^2 \mu^2 = \frac49 + \frac29 = \frac23$. The derivatives of the series at $1$ give the same two numbers.

**Exercise 4.3-3.** Condition on the current run, then use Wald's identity. Let $e_0, e_1, e_2$ be the mean number of tosses still to come when the current run of tails has length $0, 1, 2$. Then $e_0 = 1 + \frac12 e_0 + \frac12 e_1$, $e_1 = 1 + \frac12 e_0 + \frac12 e_2$ and $e_2 = 1 + \frac12 e_0$. Substituting, $e_1 = 1 + \frac12 e_0 + \frac12 + \frac14 e_0 = \frac32 + \frac34 e_0$, and $e_0 = 1 + \frac12 e_0 + \frac34 + \frac38 e_0$, so $\frac18 e_0 = \frac74$ and $e_0 = 14$. The event $N \ge i$ depends on the first $i - 1$ tosses, so it is independent of toss $i$, and Wald's identity gives $\mathrm{E}[\text{heads}] = \frac12 \cdot 14 = 7$. For the check let $h_0, h_1, h_2$ be the mean number of heads still to come. Then $h_0 = \frac12 (1 + h_0) + \frac12 h_1$, $h_1 = \frac12 (1 + h_0) + \frac12 h_2$ and $h_2 = \frac12 (1 + h_0)$. So $h_1 = \frac34 (1 + h_0)$ and $h_0 = \frac12 (1 + h_0) + \frac38 (1 + h_0) = \frac78 (1 + h_0)$, which gives $h_0 = 7$.

**Exercise 4.3-4.** Generation $n$ has the series $G$ composed $n$ times. Let $G(z) = \frac{1 + z + 2z^2}{4}$. The second generation has the series $G(G(z)) = \frac14 \left( 1 + G + 2 G^2 \right)$. With $G^2 = \frac{1 + 2z + 5z^2 + 4z^3 + 4z^4}{16}$ the coefficients are $\frac{11}{32}, \frac18, \frac9{32}, \frac18, \frac18$ for $z^0, \dots, z^4$, and they add to $1$. So the probability that generation $2$ is empty is $\frac{11}{32}$. The mean $\frac54$ exceeds $1$. The extinction probability is the smallest root in $[0, 1]$ of $s = \frac{1 + s + 2s^2}{4}$, that is $2s^2 - 3s + 1 = (2s - 1)(s - 1) = 0$. So it is $\frac12$.

**Exercise 4.3-5.** Composing the two series thins the Poisson law. Let $N$ have $F(z) = e^{\mu (z - 1)}$ and let each item be kept with probability $p$, so $G(z) = q + pz$ with $q = 1 - p$. Then $F(G(z)) = e^{\mu (q + pz - 1)} = e^{\mu p (z - 1)}$. This is the series of the Poisson law with parameter $p \mu$.

**Exercise 4.3-6.** A geometric $N$ with parameter $\frac14$ has $\nu = 4$ and $\tau^2 = \frac{3/4}{1/16} = 12$. A die has $\mu = \frac72$ and $\sigma^2 = \frac{35}{12}$. The mean of the total is $\nu \mu = 14$. The variance is $\nu \sigma^2 + \tau^2 \mu^2 = \frac{35}{3} + 147 = \frac{476}{3}$.

**Exercise 4.3-7.** A roll is at least $5$ with probability $\frac13$, so $\mathrm{E}[N] = 3$. The event $N \ge i$ says that the first $i - 1$ rolls are at most $4$, and it is independent of roll $i$. By Wald's identity $\mathrm{E}[S] = 3 \cdot \frac72 = \frac{21}2$. For the check, $S$ is the sum of the $N - 1$ rolls that are at most $4$ and the last roll. The mean of $N - 1$ is $2$, and each earlier roll is uniform on $\{1, 2, 3, 4\}$, with mean $\frac52$. They give $5$. The last roll is $5$ or $6$ with mean $\frac{11}2$. The total is $5 + \frac{11}2 = \frac{21}2$.

**Exercise 4.3-8.** By the theorem on heads before the first tail with $p = \frac35$ and $q = \frac25$: $\Pr(W \ge 4) = p^4 = \frac{81}{625}$, $\mathrm{E}[W] = \frac pq = \frac32$ and $\mathrm{Var}[W] = \frac p{q^2} = \frac{3/5}{4/25} = \frac{15}{4}$.

**Exercise 4.3-9.** Every toss up to the first head is a tail, so the head count is $1$ whatever $N$ is. $N$ is geometric with $p = \frac12$, so $\mathrm{E}[N] = 2$. Among the tosses $1, \dots, N$ the first $N - 1$ are tails and the last is a head, so $S = 1$ and $\mathrm{E}[S] = 1$. Wald's identity gives $\mathrm{E}[S] = \frac12 \cdot 2 = 1$. The condition holds because the event $N \ge i$ says that tosses $1, \dots, i - 1$ are tails, and this is independent of toss $i$.

**Exercise 4.3-10.** The generation $Z_n$ is the sum of $Z_{n-1}$ independent offspring numbers with the mean $\mu$ and the variance $\sigma^2$. By the formula for a random sum, $\mathrm{Var}[Z_n] = \mathrm{E}[Z_{n-1}] \sigma^2 + \mathrm{Var}[Z_{n-1}] \mu^2 = \mu^{n-1} \sigma^2 + \mu^2 V_{n-1}$ with $V_n = \mathrm{Var}[Z_n]$. For $n = 1$, $V_1 = \sigma^2 = \sigma^2 \mu^0 \frac{\mu - 1}{\mu - 1}$. Assume the formula for $n - 1$. Then $V_n = \sigma^2 \mu^{n-1} + \sigma^2 \mu^{n} \frac{\mu^{n-1} - 1}{\mu - 1} = \sigma^2 \mu^{n-1} \cdot \frac{(\mu - 1) + \mu (\mu^{n-1} - 1)}{\mu - 1} = \sigma^2 \mu^{n-1} \frac{\mu^n - 1}{\mu - 1}$. For the offspring $0, 1, 2$ with probabilities $\frac14, \frac14, \frac12$: $\mu = \frac54$, $\mathrm{E}[X^2] = \frac14 + 2 = \frac94$ and $\sigma^2 = \frac94 - \frac{25}{16} = \frac{11}{16}$. The formula for $n = 2$ gives $\frac{11}{16} \cdot \frac54 \cdot \frac{25/16 - 1}{1/4} = \frac{11}{16} \cdot \frac54 \cdot \frac94 = \frac{495}{256}$. The coefficients of the series of $Z_2$ in Exercise 4.3-4 give the mean $\frac{25}{16}$ and the variance $\frac{495}{256}$, which agrees.

### Section 4.4: Waiting for a pattern in coin tosses

**Exercise 4.4-1.** For $\mathsf{HTHTH}$ the shifts $j = 2$ ($\mathsf{HTH}$) and $j = 4$ ($\mathsf H$) match, and $j = 1$ and $j = 3$ do not. So $c_A(w) = 1 + w^2 + w^4$ and the mean is $32 + 8 + 2 = 42$. For $\mathsf{HHHT}$ no shift $j = 1, 2, 3$ matches, since the last letter $\mathsf T$ is not the first letter $\mathsf H$ and so on. So $c_A = 1$ and the mean is $16$.

**Exercise 4.4-2.** Here $c_A = 1$, so $Q_A(z) = \frac{z^3/8}{(1 - z) + z^3/8} = \frac{z^3}{8 - 8z + z^3}$. The coefficients obey $q_n = q_{n-1} - \frac18 q_{n-3}$ for $n > 3$, with $q_3 = \frac18$ and $q_1 = q_2 = 0$. So $q_4 = \frac18$, $q_5 = \frac18 - 0 = \frac18$ and $q_6 = \frac18 - \frac18 \cdot \frac18 = \frac7{64}$. The mean is $2^3 c_A(\frac12) = 8$. Counting the words of length $5$ and $6$ directly gives $\frac18$ and $\frac7{64}$.

**Exercise 4.4-3.** Let $A = \mathsf{HTTH}$ and $B = \mathsf{HHTT}$. For $A$ the shift $j = 3$ matches and $j = 1, 2$ do not, so $c_{AA} = 1 + \frac18 = \frac98$. For $B$ no shift matches, so $c_{BB} = 1$. The tail $\mathsf H$ of $A$ is the head of $B$ (shift $3$), and the tails $\mathsf{TH}$, $\mathsf{TTH}$ are not, so $c_{AB} = \frac18$. The tail $\mathsf{HTT}$ of $B$ is the head of $A$ (shift $1$), the tails $\mathsf{TT}$ and $\mathsf T$ are not, so $c_{BA} = \frac12$. The ratio is $\frac{p_A}{p_B} = \frac{1 - 1/2}{9/8 - 1/8} = \frac12$, so $p_A = \frac13$. The mean is $16 \left(\frac13 \cdot \frac98 + \frac23 \cdot \frac12\right) = 16 \cdot \frac{17}{24} = \frac{34}3$.

**Exercise 4.4-4.** The patterns $\mathsf{HHH}$ and $\mathsf{TTT}$ have $c_A = 1 + w + w^2$ and the mean $8 \cdot \frac74 = 14$. The patterns $\mathsf{HTH}$ and $\mathsf{THT}$ have $c_A = 1 + w^2$ and the mean $8 \cdot \frac54 = 10$. The other four patterns, $\mathsf{HHT}$, $\mathsf{HTT}$, $\mathsf{THH}$, $\mathsf{TTH}$, have $c_A = 1$ and the mean $8$.

**Exercise 4.4-5.** Symmetry between heads and tails settles the race. Exchanging $\mathsf H$ and $\mathsf T$ in every toss maps the sequences of tosses one to one and keeps the probabilities. It maps the sequences in which $A$ occurs first to the sequences in which $B$ occurs first. So $p_A = p_B$, and $p_A + p_B = 1$ since the race ends with probability $1$ (Section 4.4). Hence $p_A = p_B = \frac12$. For $A = \mathsf{HHT}$ and $B = \mathsf{TTH}$: $c_{AA} = c_{BB} = 1$, and $c_{AB} = c_{BA} = \frac14$ (the single tail letter matches the single head letter). The mean is $8 \left(\frac12 \cdot 1 + \frac12 \cdot \frac14\right) = 5$.

**Exercise 4.4-6.** Here $c_A = 1$ and $Q_A(z) = \frac{z^2/4}{1 - z + z^2/4} = \frac{z^2}{(2 - z)^2} = \left(\frac{z}{2 - z}\right)^2$. This is the square of the series of a geometric law with parameter $\frac12$. So $T_A$ is the sum of two independent geometric variables, each with the mean $2$ and the variance $2$. The mean is $4$, which agrees with $2^2 c_A(\frac12)$, and the variance is $4$. Summing the exact probabilities over the first $600$ tosses gives the same mean and variance.

**Exercise 4.4-7.** Let $r = \lfloor n/m \rfloor$. The tosses $1, \dots, rm$ form $r$ disjoint blocks of $m$ tosses. If $T_A > n$, no block equals $A$, since a block equal to $A$ is an occurrence that ends at a toss at most $rm \le n$. The blocks are independent and each equals $A$ with probability $2^{-m}$. So $P_n \le (1 - 2^{-m})^{r}$.

**Exercise 4.4-8.** Write $M(X, Y) = 4 c_{X,Y}(\frac12)$, an integer for words of length $3$. The table has the row $X$ and the column $Y$.

| | HHH | HHT | HTH | HTT | THH | THT | TTH | TTT |
|---|---|---|---|---|---|---|---|---|
| HHH | 7 | 3 | 1 | 1 | 0 | 0 | 0 | 0 |
| HHT | 0 | 4 | 2 | 2 | 1 | 1 | 1 | 1 |
| HTH | 1 | 1 | 5 | 1 | 2 | 2 | 0 | 0 |
| HTT | 0 | 0 | 0 | 4 | 1 | 1 | 3 | 3 |
| THH | 3 | 3 | 1 | 1 | 4 | 0 | 0 | 0 |
| THT | 0 | 0 | 2 | 2 | 1 | 5 | 1 | 1 |
| TTH | 1 | 1 | 1 | 1 | 2 | 2 | 4 | 0 |
| TTT | 0 | 0 | 0 | 0 | 1 | 1 | 3 | 7 |

By the theorem, $p_A = \frac12$ exactly when $c_{AA} - c_{AB} = c_{BB} - c_{BA}$, that is $M(A, A) - M(A, B) = M(B, B) - M(B, A)$. For these pairs the mean is $4 (c_{AA} + c_{BA}) = M(A, A) + M(B, A)$. Among the $28$ pairs exactly ten qualify.

| Pair | Common difference | Mean |
|---|---|---|
| HHH, HHT | 4 | 7 |
| HHH, TTT | 7 | 7 |
| HHT, TTH | 3 | 5 |
| HTH, HTT | 4 | 5 |
| HTH, THH | 3 | 6 |
| HTH, THT | 3 | 7 |
| HTT, THH | 3 | 5 |
| HTT, THT | 3 | 6 |
| THH, THT | 4 | 5 |
| TTH, TTT | 4 | 7 |

The difference is in quarters.

**Exercise 4.4-9.** By the theorem $\mathrm{E}[T_A] = \sum 2^{m - j}$ over the shifts $j$ with a matching tail, and $0 \le j \le m - 1$. Every exponent $m - j$ is at least $1$, so every term is an even integer.
