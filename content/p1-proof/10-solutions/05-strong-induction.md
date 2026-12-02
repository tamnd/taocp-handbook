---
title: Solutions to Chapter 5
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 5: Strong induction and well ordering

### Section 5.1: Strong induction

**Exercise 5.1-1.** Base cases: $12 = 3 \cdot 4$, $13 = 2 \cdot 4 + 5$, $14 = 4 + 2 \cdot 5$, $15 = 3 \cdot 5$. Step: for $k \ge 16$ the amount $k - 4 \ge 12$ is payable by the hypothesis, and one more stamp of $4$ pays $k$. The amounts $1, 2, 3, 6, 7, 11$ cannot be paid, and the amounts up to $11$ show no others.

**Exercise 5.1-2.** Base cases: $12 = 4 \cdot 3$, $13 = 2 \cdot 3 + 7$, $14 = 2 \cdot 7$. Step: for $k \ge 15$ the amount $k - 3 \ge 12$ is payable, and a stamp of $3$ pays $k$. The amounts that cannot be paid are $1, 2, 4, 5, 8, 11$.

**Exercise 5.1-3.** Remove the largest power of $2$ that fits, and what is left is too small to need that power again. Use strong induction on $n \ge 1$, and let $2^m \le n < 2^{m+1}$. If $n = 2^m$, then $n$ is itself a power of $2$, and this covers the base $n = 1$. Otherwise $1 \le n - 2^m < 2^m$, so by the hypothesis $n - 2^m$ is a sum of distinct powers of $2$; each of them is at most $n - 2^m < 2^m$, so adding $2^m$ gives a sum of distinct powers equal to $n$. For $75$ the largest power is $64$, then $75 - 64 = 11$ with largest power $8$, then $3 = 2 + 1$. So $75 = 64 + 8 + 2 + 1$.

**Exercise 5.1-4.** A factor of $n$ is a smaller number, and its prime divisor divides $n$. Use strong induction on $n \ge 2$. If $n$ is prime, it is its own prime divisor. If not, $n = ab$ with $2 \le a < n$; by the hypothesis $a$ has a prime divisor $p$, and $p \mid a$ and $a \mid n$ give $p \mid n$. The least prime divisor of $2023$ is $7$, since $2023 = 7 \cdot 289$ and $2$, $3$, $5$ do not divide it. The least prime divisor of $30031$ is $59$, since $30031 = 59 \cdot 509$ and no smaller prime divides it.

**Exercise 5.1-5.** Both factors of a composite $n$ are smaller than $n$, so the strong hypothesis covers both at once. Use strong induction on $n \ge 2$. A prime $n$ is a product of one prime. Otherwise $n = ab$ with $2 \le a, b < n$, the hypothesis writes $a$ and $b$ as products of primes, and the two products together give $n$. $1001 = 7 \cdot 11 \cdot 13$ and $1024 = 2^{10}$, ten factors of $2$.

**Exercise 5.1-6.** Halving $n$ lowers $\lfloor \log_2 n \rfloor$ by exactly $1$. Use strong induction on $n \ge 1$. Base: $T(1) = 1 = \lfloor \log_2 1 \rfloor + 1$. Step: let $n \ge 2$ and $2^m \le n < 2^{m+1}$, so $m \ge 1$ and $\lfloor \log_2 n \rfloor = m$. Then $2^{m-1} \le n/2 < 2^m$, and since $2^{m-1}$ is an integer, $2^{m-1} \le \lfloor n/2 \rfloor < 2^m$, that is, $\lfloor \log_2 \lfloor n/2 \rfloor \rfloor = m - 1$. As $\lfloor n/2 \rfloor < n$, the hypothesis gives $T(n) = (m - 1 + 1) + 1 = m + 1$. For $n = 1000$, $2^9 = 512 \le 1000 < 1024 = 2^{10}$, so $\lfloor \log_2 1000 \rfloor = 9$ and $T(1000) = 10$. The sequence $1000, 500, 250, 125, 62, 31, 15, 7, 3, 1$ confirms it with ten terms.

**Exercise 5.1-7.** As in Exercise 3, remove the largest Fibonacci number that fits. Use strong induction on $n \ge 1$, and let $m \ge 2$ be the largest index with $F_m \le n$, so $F_m \le n < F_{m+1}$. If $n = F_m$, this is the sum, and it covers the base $n = 1 = F_2$. Otherwise $1 \le n - F_m < F_{m+1} - F_m = F_{m-1}$, so by the hypothesis $n - F_m$ is a sum of Fibonacci numbers with distinct indices at least $2$. Each of these numbers is less than $F_{m-1}$, and the Fibonacci numbers do not decrease, so each index is less than $m - 1$; adding $F_m$ therefore repeats no index. For $100$ the largest Fibonacci number at most $100$ is $F_{11} = 89$, then $11$ has largest $F_6 = 8$, then $3 = F_4$. So $100 = 89 + 8 + 3$.

**Exercise 5.1-8.** Let $n = p_1 \cdots p_t$ be a product of $t$ primes. Each $p_i \ge 2$, so $n \ge 2^t$ (an induction on $t$: the case $t = 1$ is $p_1 \ge 2$, and multiplying by one more factor of at least $2$ doubles the bound). So $t \le \log_2 n$. For $n = 1024$, $t = 10$ and the bound is attained.

**Exercise 5.1-9.** Strong from weak: let $Q(n)$ say that $P(j)$ holds for all $a \le j \le n$, with $Q(a - 1)$ true (an empty condition). A step $Q(k) \to Q(k + 1)$ is the strong hypothesis for $k + 1$, so weak induction proves $Q(n)$ for all $n \ge a - 1$ and hence $P(n)$ for $n \ge a$. Weak from strong: suppose $P(a)$ and $P(k) \to P(k + 1)$ for $k \ge a$. Let $k \ge a$ and assume $P(j)$ for all $a \le j < k$. If $k = a$, then $P(k)$ is the base. If $k > a$, then $P(k - 1)$ holds, and the step gives $P(k)$.

**Exercise 5.1-10.** The step writes $k$ as $(k - 2) + 2$, and it uses the hypothesis for $k - 2$, which needs $2 \le k - 2$, that is, $k \ge 4$. For $k = 2$ the number $k - 2 = 0$ is not in the range of the claim, and for $k = 3$ the number $k - 2 = 1$ is not in the range. So the step does not cover $k = 2$ and $k = 3$, and indeed $3$ is a counterexample to the claim.

### Section 5.2: Well ordering

**Exercise 5.2-1.** The set $\mathbb Z$ of integers has no least element, since $n - 1 < n$, and $\mathbb Q$ has none for the same reason. The set $\{1/n : n \ge 1\}$ of positive rationals is bounded below by $0$ but has no least element, since $1/(n + 1) < 1/n$.

**Exercise 5.2-2.** $100 = 14 \cdot 7 + 2$. $-100 = (-15) \cdot 7 + 5$, since $-15 \cdot 7 = -105$. $0 = 0 \cdot 5 + 0$. $3 = 0 \cdot 5 + 3$. So the pairs $(q, r)$ are $(14, 2)$, $(-15, 5)$, $(0, 0)$ and $(0, 3)$.

**Exercise 5.2-3.** Suppose the claim is false, and let $m$ be the least $n$ with $n \ge 2^n$. Since $0 < 1$, $m \ge 1$. Since $m - 1 < m$, $m - 1 < 2^{m-1}$, which gives $m \le 2^{m-1}$. Then $2^m = 2 \cdot 2^{m-1} \ge 2m \ge m + 1 > m$, contrary to $m \ge 2^m$.

**Exercise 5.2-4.** Let $a = qb + r = q'b + r'$ with $0 \le r, r' < b$. Then $(q - q')b = r' - r$ and $|r' - r| < b$. A multiple of $b$ of absolute value below $b$ is $0$, so $q = q'$ and $r = r'$. If only $|r| < b$ is required, then $7 = 1 \cdot 5 + 2 = 2 \cdot 5 + (-3)$ gives two pairs.

**Exercise 5.2-5.** Let $S$ be a set of natural numbers with no least element, and let $P(n)$ be "$n \notin S$". Take a natural number $k$ and assume $P(j)$ for all $j < k$. If $k \in S$, then $k$ would be a least element of $S$, since no smaller number is in $S$. So $k \notin S$. By strong induction no number is in $S$, so $S$ is empty; a nonempty set has a least element.

**Exercise 5.2-6.** Suppose some integer $n$ has $0 < n < 1$. The set of such integers is nonempty and has a least element $m$. Then $0 < m^2 < m$, since $0 < m < 1$, so $m^2$ is an integer with $0 < m^2 < 1$ and $m^2 < m$. This contradicts the choice of $m$.

**Exercise 5.2-7.** Suppose $\sqrt 3$ is rational. Then the set $S$ of positive integers $q$ with $q\sqrt 3$ an integer is nonempty. Let $q$ be least, $p = q\sqrt 3$. Since $1 < \sqrt 3 < 2$, $q < p < 2q$. Let $q' = p - q$, so $0 < q' < q$. Then $q'\sqrt 3 = 3q - p$ is an integer, so $q' \in S$, which contradicts the choice of $q$.

**Exercise 5.2-8.** Let $S$ be nonempty with $s \le B$ for all $s \in S$. The set $T = \{B - s : s \in S\}$ is a nonempty set of natural numbers. Let $B - s^*$ be its least element. For $s \in S$, $B - s^* \le B - s$ gives $s \le s^*$. So $s^*$ is the greatest element of $S$.

**Exercise 5.2-9.** A remainder is either already at most half of the number two places back, or the next division has quotient $1$ and takes away more than half. Let $s_0 = m$, $s_1 = n \le m$ and, as long as $s_i > 0$, $s_{i+1} = s_{i-1} \bmod s_i$. Each remainder is smaller than the divisor, so $s_{i+1} < s_i$. Now $s_{i+2} = s_i \bmod s_{i+1}$. If $s_{i+1} \le s_i/2$, then $s_{i+2} < s_{i+1} \le s_i/2$; if $s_{i+1} > s_i/2$, then $s_i = 1 \cdot s_{i+1} + (s_i - s_{i+1})$ with $0 \le s_i - s_{i+1} < s_{i+1}$, so the remainder is $s_i - s_{i+1} < s_i/2$. In both cases $s_{i+2} < s_i/2$. The remainders $r_i$ of the exercise are $s_{i+1}$, so $r_{i+2} < r_i/2$, so the divisions number at most about $2 \log_2 n$.

**Exercise 5.2-10.** Suppose some natural number is not in $S$. The set of such numbers is nonempty, so it has a least element $c$. Since $0 \in S$, $c \ne 0$. All of $0, \dots, c - 1$ are in $S$ by the choice of $c$, so $c = (c - 1) + 1 \in S$ by the property of $S$, a contradiction.

### Section 5.3: The greatest common divisor and Euclid's algorithm

**Exercise 5.3-1.** For $(544, 119)$: $544 = 4 \cdot 119 + 68$, $119 = 1 \cdot 68 + 51$, $68 = 1 \cdot 51 + 17$, $51 = 3 \cdot 17 + 0$. The answer is $17$ in four divisions. For $(2024, 1024)$: $2024 = 1 \cdot 1024 + 1000$, $1024 = 1 \cdot 1000 + 24$, $1000 = 41 \cdot 24 + 16$, $24 = 1 \cdot 16 + 8$, $16 = 2 \cdot 8 + 0$. The answer is $8$ in five divisions.

**Exercise 5.3-2.** $240 = 5 \cdot 46 + 10$, $46 = 4 \cdot 10 + 6$, $10 = 1 \cdot 6 + 4$, $6 = 1 \cdot 4 + 2$, $4 = 2 \cdot 2 + 0$. The gcd is $2$. Going back: $2 = 6 - 4 = 6 - (10 - 6) = 2 \cdot 6 - 10 = 2(46 - 4 \cdot 10) - 10 = 2 \cdot 46 - 9 \cdot 10 = 2 \cdot 46 - 9(240 - 5 \cdot 46) = 47 \cdot 46 - 9 \cdot 240$. So $x = -9$ and $y = 47$, and $-2160 + 2162 = 2$.

**Exercise 5.3-3.** Let $m = qn + r$. A common divisor $d$ of $m$ and $n$ divides $m - qn = r$, so it is a common divisor of $n$ and $r$. A common divisor of $n$ and $r$ divides $qn + r = m$. The two sets of common divisors are equal, so their greatest elements are equal.

**Exercise 5.3-4.** From $17 \cdot 11 + 31 \cdot (-6) = 187 - 186 = 1$ the inverse of $17$ modulo $31$ is $11$. For $5$ modulo $12$: $5 \cdot 5 = 25 = 2 \cdot 12 + 1$, so the inverse is $5$.

**Exercise 5.3-5.** By the proof of Bezout's identity, $\gcd(a, b)$ is the least positive number of the form $ax + by$. The least positive number of the form $kax + kby = k(ax + by)$ is $k$ times that. So $\gcd(ka, kb) = k \gcd(a, b)$.

**Exercise 5.3-6.** Write $1$ as a combination of $a$ and $b$ and multiply by $c$. Let $ax + by = 1$. Then $c = acx + bcy$, and $a$ divides both terms, since $a \mid bc$. So $a \mid c$.

**Exercise 5.3-7.** Let $mx + ny = 1$ and $mx' + n'y' = 1$. Multiplying, $1 = m(xmx' + xn'y' + nyx') + nn'(yy')$. So $1$ is a combination of $m$ and $nn'$, and every common divisor divides $1$. Hence $\gcd(m, nn') = 1$.

**Exercise 5.3-8.** By the key lemma, $\gcd(F_{k+1}, F_k) = \gcd(F_k, F_{k-1}) = \cdots = \gcd(F_2, F_1) = \gcd(1, 1) = 1$. For the divisions, induct on $k \ge 2$. For $k = 2$: $F_3 = 2 = 2 \cdot 1 + 0$, one division, $= k - 1$. Step: for the pair $(F_{k+2}, F_{k+1})$ with $k \ge 2$, $F_{k+2} = 1 \cdot F_{k+1} + F_k$ with $0 < F_k < F_{k+1}$, so the first division gives remainder $F_k$, and the algorithm continues on $(F_{k+1}, F_k)$, which takes $k - 1$ divisions. The total is $k = (k + 1) - 1$.

**Exercise 5.3-9.** Claim: if $n = p_1 \cdots p_s = q_1 \cdots q_t$ with all $p_i$ and $q_j$ prime, then $s = t$ and after a reordering $p_i = q_i$. Strong induction on $n \ge 2$. The prime $p_1$ divides $q_1 \cdots q_t$. By Euclid's lemma (applied $t - 1$ times, by induction on the number of factors) $p_1 \mid q_j$ for some $j$, and then $p_1 = q_j$ since $q_j$ is prime and $p_1 \ge 2$. Reorder so that $j = 1$ and cancel: $n/p_1 = p_2 \cdots p_s = q_2 \cdots q_t$. If $n/p_1 = 1$, both products are empty and $s = t = 1$. Otherwise $n/p_1 < n$ is at least $2$ and the hypothesis gives $s - 1 = t - 1$ and the same primes after a reordering.

**Exercise 5.3-10.** The combinations of $m$ and $n$ are exactly the multiples of their gcd. If $mx + ny = c$, then $g = \gcd(m, n)$ divides the left side, so $g \mid c$. Conversely, Bezout's identity gives $mx_0 + ny_0 = g$, and multiplying by $c/g$ gives a solution. For $15x + 21y = 9$: $\gcd(15, 21) = 3$ divides $9$, so there are solutions. Dividing by $3$ gives $5x + 7y = 3$, solved by $x = 2$, $y = -1$, since $10 - 7 = 3$. If $(x, y)$ is any solution, then $5(x - 2) = -7(y + 1)$, so $7 \mid 5(x - 2)$, and $7 \mid x - 2$ by Euclid's lemma. So $x = 2 + 7t$ and $y = -1 - 5t$ for an integer $t$, and these solve the equation for each $t$, since $5(2 + 7t) + 7(-1 - 5t) = 3$. For $t = 1$: $15 \cdot 9 + 21 \cdot (-6) = 135 - 126 = 9$.
