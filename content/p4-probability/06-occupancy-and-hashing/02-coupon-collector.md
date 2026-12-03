---
title: The coupon collector
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:5.3, GKP94:8.5, SeFl13:8]
requires: [P2.1, P2.6, P2.7, P2.8, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The coupon collector

### Statement

Keep throwing balls into $m$ bins until no bin is empty. The number of balls needed is the waiting time of a collector who buys one random coupon at a time and wants all $m$ kinds, and of a program that sends random keys to the slots of a table until the table has no free slot left. The answer is not $m$ but about $m \ln m$, and the extra factor $\ln m$ is the price of the last few bins, which are hit rarely.

**Definition P4.6.20 (the collecting time).** Throw balls independently and uniformly into $m$ bins, without end. The collecting time $T$ is the least $n$ such that every bin holds at least one of the first $n$ balls. For $k = 1, \dots, m$ the phase $T_k$ is the number of balls thrown from the moment when $k - 1$ bins are occupied until the $k$th bin is occupied, counting the ball that opens the $k$th bin. So $T = T_1 + \cdots + T_m$, with $T_1 = 1$.

**Example P4.6.21 (two bins).** For $m = 2$ the first ball opens a bin, and then every ball hits the other bin with probability $\frac12$. So $T = 1 + T_2$ with $\Pr(T_2 = j) = 2^{-j}$ for $j \ge 1$, and $\Pr(T = n) = 2^{-(n-1)}$ for $n \ge 2$. The sequence $1, 1, 1, 2$ has $T = 4$.

**Example P4.6.22 (three bins).** For $m = 3$ the sequence $2, 2, 1, 2, 3$ has $T = 5$: the phases are $T_1 = 1$, $T_2 = 2$ (the ball $2$ again, then the ball $1$) and $T_3 = 2$ (the ball $2$ again, then the ball $3$). The probability of $T = 3$ is $\frac{3!}{27} = \frac29$, since three distinct bins occur in $6$ of the $27$ sequences of length $3$.

The phases are independent and each is a geometric variable, which is what makes the problem easy.

**Theorem P4.6.23 (the phases).** The variables $T_1, \dots, T_m$ are independent, and $T_k$ has the geometric law (Definition P4.4.37) with parameter $p_k = \frac{m-k+1}{m}$.

*Proof.* Let $t_1, \dots, t_m \ge 1$ be integers with $t_1 = 1$ and $N = t_1 + \cdots + t_m$. The event that the phases have the lengths $t_1, \dots, t_m$ depends only on the first $N$ balls: it holds exactly when the balls at the places $s_k = t_1 + \cdots + t_k$ are the balls that hit a new bin, and no other ball does. Count the sequences $(x_1, \dots, x_N)$ with this property by choosing the balls one after another. During the phase $k$, exactly $k - 1$ bins are occupied. The $t_k - 1$ balls before the new one must fall in these bins, with $k - 1$ choices each, and the ball $s_k$ must fall in one of the $m - k + 1$ other bins. So the number of such sequences is $\prod_{k=1}^m (m-k+1)(k-1)^{t_k - 1}$, and dividing by $m^N$ gives
$$\Pr(T_1 = t_1, \dots, T_m = t_m) = \prod_{k=1}^{m} \frac{m-k+1}{m} \Bigl(\frac{k-1}{m}\Bigr)^{t_k - 1} = \prod_{k=1}^m p_k (1 - p_k)^{t_k - 1}.$$
This is the product of the geometric probabilities $\Pr(T_k = t_k)$. Summing over all the other $t_j$ shows that each factor is the law of $T_k$, because each geometric series sums to $1$ (the sum over $t_k \ge 1$ of $p_k(1 - p_k)^{t_k - 1}$ is $1$ when $p_k > 0$). So the joint law is the product of the marginal laws, which is the definition of independence. In particular $T$ is finite with probability $1$. $\square$

Lean: not yet stated in the project.

**Example P4.6.24 (the last phase).** In the last phase only one bin is missing, so $p_m = \frac1m$ and the phase takes $m$ balls on average, as long as all the other phases together. For $m = 3$ the phases have the parameters $1$, $\frac23$, $\frac13$ and the means $1$, $\frac32$, $3$, which add up to $\frac{11}2$.

**Example P4.6.25 (a phase is geometric).** For $m = 3$ the probability that $T_2 = 2$ is $\frac13 \cdot \frac23 = \frac29$, since the second ball repeats the first bin and the third ball is new, and the probability that $T_3 = 1$ is $\frac13$. The product $\Pr(T_2 = 2) \Pr(T_3 = 1) = \frac2{27}$ is the probability that the first four balls fall in the bins $a, a, b, c$ with $a, b, c$ all different. There are $3 \cdot 2 \cdot 1 = 6$ such sequences among $81$, and $\frac6{81} = \frac2{27}$.

The mean and the variance are now sums.

**Theorem P4.6.26 (the mean and variance of the collecting time).** With $H_m = \sum_{j=1}^m \frac1j$ and $H_m^{(2)} = \sum_{j=1}^m \frac1{j^2}$,
$$\mathrm{E}[T] = m H_m, \qquad \mathrm{Var}[T] = m^2 H_m^{(2)} - m H_m.$$
In addition, $m \ln m < m H_m \le m \ln m + m$, and $\mathrm{Var}[T] < \frac{\pi^2}{6} m^2$.

*Proof.* By the theorem on the geometric law (Theorem P4.4.38) the phase $T_k$ has mean $\frac1{p_k} = \frac m{m-k+1}$ and variance $\frac{1 - p_k}{p_k^2} = \frac{(k-1) m}{(m-k+1)^2}$. Write $j = m - k + 1$, which runs from $m$ down to $1$. The means add up to $\sum_{j=1}^m \frac mj = m H_m$. For independent variables the variances add (Theorem P4.4.24), so
$$\mathrm{Var}[T] = \sum_{j=1}^{m} \frac{m (m - j)}{j^2} = m^2 H_m^{(2)} - m H_m.$$
For the bounds on $H_m$, compare the sum with the integral of $\frac1x$: $\frac1j > \int_j^{j+1} \frac{dx}x$ gives $H_m > \ln(m+1) > \ln m$, and $\frac1j \le \int_{j-1}^{j} \frac{dx}x$ for $j \ge 2$ gives $H_m \le 1 + \ln m$. Finally $H_m^{(2)} < \sum_{j \ge 1} \frac1{j^2} = \frac{\pi^2}6$, and $m H_m > 0$. $\square$

Lean: Mathlib has `harmonic`, with `log_add_one_le_harmonic` and `harmonic_le_one_add_log`, which are the two bounds on $H_m$ (proved in Mathlib). The project does not state the collecting time.

**Example P4.6.27 (two and three bins).** For $m = 2$, $\mathrm{E}[T] = 2 \cdot \frac32 = 3$ and $\mathrm{Var}[T] = 4 \cdot \frac54 - 3 = 2$, which are the values for $1 + T_2$ with $T_2$ geometric with parameter $\frac12$. For $m = 3$, $\mathrm{E}[T] = \frac{11}2$ and $\mathrm{Var}[T] = 9 \cdot \frac{49}{36} - \frac{11}2 = \frac{27}4$.

**Example P4.6.28 (a die).** To see all six faces of a fair die takes $6 H_6 = 14.7$ rolls on average. The variance is $36 \cdot \frac{5369}{3600} - 14.7 = 38.99$, so the standard deviation is $6.24$: a collection of all faces is complete after $15 \pm 6$ rolls, with a long tail to the right.

The law of $T$ itself is a count of surjections.

**Theorem P4.6.29 (the law of the collecting time).** For $n \ge m$,
$$\Pr(T = n) = \frac{m}{m^n} \sum_{i=0}^{m-1} (-1)^i \binom{m-1}{i} (m-1-i)^{n-1} = \frac{m!}{m^n} \Bigl\{ {n-1 \atop m-1} \Bigr\},$$
where $\bigl\{ {a \atop b} \bigr\}$ is the Stirling number of the second kind. For $n \ge 1$,
$$\Pr(T > n) = \sum_{k=1}^{m-1} (-1)^{k+1} \binom mk \Bigl(1 - \frac km\Bigr)^n.$$

*Proof.* The event $T = n$ means that the first $n - 1$ balls occupy exactly $m - 1$ bins and the ball $n$ falls in the remaining one. Choose the missing bin in $m$ ways. The number of sequences of length $n - 1$ that use every one of $m - 1$ given bins is $\sum_{i} (-1)^i \binom{m-1}{i} (m-1-i)^{n-1}$ by inclusion and exclusion, as in Section 6.1, and this number is $(m-1)! \bigl\{ {n-1 \atop m-1} \bigr\}$ because the surjections of $n-1$ balls onto $m - 1$ bins are the ordered partitions into $m - 1$ non-empty blocks. Multiplying by $m$ and dividing by $m^n$ gives the first formula.

For the tail, $T > n$ means that after $n$ balls some bin is empty. Let $A_j$ be the event that bin $j$ is empty after $n$ balls, so that $\Pr(\bigcap_{j \in J} A_j) = (1 - \frac{|J|}{m})^n$. Inclusion and exclusion (Theorem P4.1.24) gives $\Pr(\bigcup_j A_j) = \sum_{k=1}^{m} (-1)^{k+1} \binom mk (1 - \frac km)^n$, and the term with $k = m$ is $0$ for $n \ge 1$. $\square$

Lean: Mathlib has `Nat.stirlingSecond` and `Finset.inclusion_exclusion_card_biUnion` (proved in Mathlib).

**Example P4.6.30 (five bins).** For $m = 5$ the law of the collecting time is $\Pr(T = 5) = \frac{120}{3125} = 0.0384$, $\Pr(T = 6) = \frac{120 \cdot 10}{15625} = 0.0768$, $\Pr(T = 7) = \frac{312}{3125} = 0.09984$ and $\Pr(T = 8) = \frac{336}{3125} = 0.10752$. The mean is $5 H_5 = \frac{137}{12} = 11.42$. The four probabilities add up to $\Pr(T \le 8) = 0.32256$, so more than two thirds of the probability lies beyond $8$, and the law has a long right tail.

**Example P4.6.31 (three bins).** For $m = 3$ the formula gives $\Pr(T = n) = \frac{2 (2^{n-2} - 1)}{3^{n-1}}$, so $\frac29$, $\frac29$, $\frac{14}{81}$, $\frac{10}{81}$, $\frac{62}{729}$ for $n = 3, \dots, 7$.

The exact law can also be computed without any formula, by following the number of occupied bins: with $k$ bins occupied the next ball keeps the number at $k$ with probability $\frac km$ and raises it to $k + 1$ with probability $\frac{m-k}m$. This recursion, and for $m = 2, 3, 4$ a count of all the sequences of length $7$, agree with the first formula for $m = 2, \dots, 7$ and $n < 30$, and with the tail formula in the same range.

The tail formula is exact but hard to read. Two cruder bounds say that $T$ stays within a multiple of $m$ of $m \ln m$.

**Theorem P4.6.32 (the concentration of the collecting time).** Let $m \ge 2$, let $c \ge 0$ be real and let $n$ be an integer. If $n \ge m(\ln m + c)$, then $\Pr(T > n) \le e^{-c}$. If $n \le m(\ln m - c)$, then $\Pr(T \le n) \le 2 e^{-c}$.

The number $n$ must be a whole number in the first bound. For $m = 2$ and $c = 0.3$ the real number $m(\ln m + c)$ is $1.986$, and every outcome has $T \ge 2 > 1.986$, so the probability that $T$ exceeds this real number is $1$, not at most $e^{-0.3} = 0.74$.

*Proof.* Let $Z_n$ be the number of empty bins after $n$ balls, so $T > n$ exactly when $Z_n \ge 1$. For the first bound, $n \ge m(\ln m + c) \ge 0$, and Markov's inequality (Theorem P4.3.56) with the theorem on empty bins of Section 6.1 and the exponential estimate give $\Pr(T > n) = \Pr(Z_n \ge 1) \le \mathrm{E}[Z_n] = m (1 - \frac1m)^n \le m e^{-n/m} \le m e^{-\ln m - c} = e^{-c}$.

For the second bound, if $n < 0$ then $\Pr(T \le n) = 0$, so let $n \ge 0$. Then $T \le n$ exactly when $Z_n = 0$. Let $\mu = \mathrm{E}[Z_n]$. Since $\mathrm{Var}[Z_n] \le \mu$ by Section 6.1, Chebyshev's inequality (Theorem P4.3.59) gives $\Pr(Z_n = 0) \le \Pr(|Z_n - \mu| \ge \mu) \le \frac{\mathrm{Var}[Z_n]}{\mu^2} \le \frac1\mu$. By the exponential estimate, $\mu \ge m e^{-n/(m-1)}$, so
$$\Pr(Z_n = 0) \le \frac{e^{n/(m-1)}}m \le \frac{e^{m(\ln m - c)/(m-1)}}{m} = m^{1/(m-1)} e^{-cm/(m-1)} \le 2 e^{-c},$$
because $e^{-cm/(m-1)} \le e^{-c}$ and $\ln m \le (m-1) \ln 2$ for $m \ge 2$. $\square$

Lean: not yet stated in the project.

**Example P4.6.33 (a hundred bins).** For $m = 100$ and $n = 761 = m (\ln m + 3.0)$ rounded up, the first bound gives $\Pr(T > 761) \le e^{-3} = 0.0498$. The exact value, from the recursion on the number of occupied bins, is $0.04666$. The union bound itself gives $100 (0.99)^{761} = 0.04769$, and the Bonferroni lower bound $m u - \binom m2 (1 - \frac2m)^n$, with $u = (1 - \frac1m)^n$, gives $0.046644$. So the lower bound is within $0.00002$ of the exact value, and the upper bounds are too large by $0.001$ and $0.003$: at this depth in the tail two terms of inclusion and exclusion are almost the whole answer. The mean is $100 H_{100} = 518.74$ and the median of $T$ is $497$, a little below the mean.

**Example P4.6.34 (a table of $1024$ slots).** To fill every slot with probability at least $0.99$, the first bound with $e^{-c} = 0.01$ asks for $n = 1024 (\ln 1024 + \ln 100) = 11814$ random keys, rounded up. The exact least $n$ with $\Pr(T > n) \le 0.01$ is $11803$ (from the recursion), so the union bound wastes eleven keys out of twelve thousand.

The law of $T$ also has a limit when $m$ grows, and it is stated here without proof. Fix a real $c$ and let $n = \lceil m (\ln m + c) \rceil$. Then $\Pr(T > n)$ tends to $1 - \exp(-e^{-c})$ as $m \to \infty$; this is the Gumbel law, and its proof, which needs the inclusion and exclusion sums $S_k$ of every order, belongs to the asymptotic analysis of the coupon collector in P5 Chapter 6. The first two sums can be handled with the tools of this chapter, and they already show most of the limit. By the exponential estimate, $S_1 = m (1 - \frac1m)^n$ lies between $m e^{-n/(m-1)}$ and $m e^{-n/m}$. Since $m(\ln m + c) \le n < m(\ln m + c) + 1$, the upper end lies between $e^{-c - 1/m}$ and $e^{-c}$, and the two ends differ by the factor $e^{-n/(m(m-1))}$, which tends to $1$ because $\frac{n}{m(m-1)} \to 0$; so $S_1 \to e^{-c}$. In the same way, for $m \ge 3$, $(1 - \frac2m)^n$ lies between $e^{-2n/(m-2)}$ and $e^{-2n/m}$, because $1 - \frac2m = 1 / (1 + \frac2{m-2})$, and with $\binom m2 / m^2 \to \frac12$ this gives $S_2 = \binom m2 (1 - \frac2m)^n \to \frac{e^{-2c}}2$. The Bonferroni inequalities of Theorem P4.1.27, $S_1 - S_2 \le \Pr(T > n) \le S_1$, then give
$$e^{-c} - \tfrac12 e^{-2c} - o(1) \le \Pr(T > n) \le e^{-c} + o(1).$$
For $m = 1000$ and $c = 1$, with $n = 7908$, the exact value is $0.30715$, the limit is $1 - \exp(-e^{-1}) = 0.30780$, and the Bonferroni interval of the two sums is $[0.29983, 0.36634]$. The limit lies inside the interval, as it must, since $1 - e^{-x}$ lies between $x - \frac{x^2}2$ and $x$ for $x = e^{-c} \ge 0$.

### Proof

The proofs of this section turn on one change of viewpoint. The time $T$ is awkward as a function of the whole sequence, but it is simple when cut at the moments when the number of occupied bins grows: between two such moments the process forgets everything except the number of occupied bins, so each piece is a geometric waiting time and the pieces are independent. The product count in the proof of the theorem on phases is the multiplication rule of Chapter 2 in the language of counting.

The tail theorem uses the same quantity in two ways. The upper tail is a union bound over the bins, which is accurate when the probability is small, and the lower tail is a second moment bound on the number of empty bins, which is accurate when the mean number of empty bins is large. Between $m \ln m - cm$ and $m \ln m + cm$ lies the transition from one regime to the other.

### Examples

**Example P4.6.35 (the test of TAOCP Section 3.3.2).** The coupon collector's test takes a sequence of random integers in $\{0, \dots, d-1\}$ and records the length of each segment that is needed to see all $d$ values. If the generator is good the lengths follow the law of $T$ for $m = d$. For $d = 5$ the probability of a segment of length exactly $5$ is $\frac{24}{625} = 0.0384$, and of length $6$ is $0.0768$. A generator that gives the length $5$ in $10\%$ of the segments is far from these values. The mean $\frac{137}{12}$ is the expected segment length that a correct generator gives.

**Example P4.6.36 (a deck of coupons).** A collector who wants only half of the $m = 52$ kinds needs $m (H_{52} - H_{26}) = 35.55$ coupons on average, a little less than $52 \ln 2 = 36.04$. The first half of the collection is cheap, and the last coupon alone costs $52$ draws on average.

### Exercises

Exercises 1 to 3 compute the mean, variance and law of the collecting time for small $m$, and Exercise 4 collects half of the kinds. Exercises 5 and 7 test the bounds on the tail, Exercise 6 proves an identity for the harmonic numbers from the tail formula, and Exercise 8 asks for the size of a table.

1. [10] Find the mean, the variance and the standard deviation of the number of rolls of a fair die needed to see all six faces.
2. [M20] For $m = 3$, find the generating function of $T$ from the phases and use it to find the mean and the variance of $T$. Check the coefficients of $z^3$, $z^4$ and $z^5$ against the law $\frac29, \frac29, \frac{14}{81}$.
3. [M22] Prove that for $m = 4$, $\Pr(T = n) = \frac{24}{4^n} \bigl\{ {n-1 \atop 3} \bigr\}$, and find $\Pr(T = 6)$.
4. [M22] Let $T^{(k)}$ be the number of balls needed until $k$ bins are occupied. Prove that $\mathrm{E}[T^{(k)}] = m (H_m - H_{m-k})$ and find the value for $m = 52$ and $k = 26$.
5. [M20] For $m = 100$ and $n = 761$ the first bound of the concentration theorem gives $\Pr(T > n) \le 0.0498$. Prove that $\Pr(T > n) \ge m u - \binom m2 (1 - \frac2m)^n$ and find its value for these numbers.
6. [M25] Prove from the tail formula and $\mathrm{E}[T] = \sum_{n \ge 0} \Pr(T > n)$ that $H_m = \sum_{k=1}^m (-1)^{k+1} \binom mk \frac1k$. Check it for $m = 3$.
7. [M22] Prove that the bin that receives the ball $T$, the last bin to be occupied, is uniformly distributed among the $m$ bins, and find its probability for $m = 3$.
8. [M25] A table has $m = 1024$ slots, and keys are sent to uniform random slots. Find by the first bound of the concentration theorem the number of keys after which every slot is used with probability at least $0.99$.

### Lean

Mathlib has the harmonic numbers with the two logarithmic bounds, the Stirling numbers of the second kind, and the inclusion and exclusion formula for the cardinality of a union. The geometric law and the sum of independent variables are stated for series in the project (Chapter 4), and the collecting time itself is not stated.

### Notes and history

The coupon collector's problem goes back to De Moivre. The limit law with the double exponential was found by Erdos and Renyi in 1961. TAOCP uses the problem in Section 3.3.2 as a test of random numbers. `MiUp17` treats the problem in Chapters 2, 3 and 5, with the geometric phases, Chebyshev's inequality and the Poisson approximation, and `SeFl13` Chapter 9 gives its asymptotics. The text follows these sources with its own examples and exercises.
