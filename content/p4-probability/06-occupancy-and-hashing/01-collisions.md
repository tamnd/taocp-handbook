---
title: Collisions and empty bins
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:5.1, MiUp17:5.2, GKP94:8.5]
requires: [P2.1, P2.6, P2.7, P2.8, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Collisions and empty bins

### Statement

Throw $n$ balls into $m$ bins, each ball independently and uniformly. The outcome is the sequence $(x_1, \dots, x_n)$ in which $x_i$ is the bin of ball $i$, so the space is the space of samples with replacement of Definition P4.1.49, with $m^n$ equally likely outcomes. Two quantities describe what happens to the bins.

**Definition P4.6.1 (loads and colliding pairs).** In the space of the $m^n$ sequences $x = (x_1, \dots, x_n)$ with entries in $\{1, \dots, m\}$, the load of bin $j$ is $N_j(x) = \#\{ i : x_i = j \}$. A pair $\{i, k\}$ of balls with $i < k$ collides when $x_i = x_k$, and $C(x)$ is the number of colliding pairs.

Each bin that holds $N_j$ balls contains $\binom{N_j}{2}$ colliding pairs, and every colliding pair lies in exactly one bin, so
$$C = \sum_{j=1}^{m} \binom{N_j}{2}.$$

**Example P4.6.2 (four bins, three balls).** Take $m = 4$ and $n = 3$, with $64$ sequences. The three balls share one bin in $4$ sequences, where $C = 3$. Exactly two of them share a bin in $3 \cdot 4 \cdot 3 = 36$ sequences, where $C = 1$: choose which ball is alone, then its bin, then the bin of the other two. All three bins differ in $4 \cdot 3 \cdot 2 = 24$ sequences, where $C = 0$. The three counts add up to $4 + 36 + 24 = 64$.

**Example P4.6.3 (two bins, four balls).** Take $m = 2$ and $n = 4$, with $16$ sequences. The loads $(4, 0)$ or $(0, 4)$ occur in $2$ sequences and give $C = 6$. The loads $(3, 1)$ or $(1, 3)$ occur in $2 \cdot 4 = 8$ sequences and give $C = 3 + 0 = 3$. The loads $(2, 2)$ occur in $\binom42 = 6$ sequences and give $C = 1 + 1 = 2$. The counts add up to $2 + 8 + 6 = 16$.

The mean and the variance of $C$ have a closed form, because the indicators of the pair events are easy to multiply.

**Theorem P4.6.4 (the colliding pairs).** In the space of the $m^n$ sequences,
$$\mathrm{E}[C] = \frac{1}{m}\binom{n}{2}, \qquad \mathrm{Var}[C] = \binom{n}{2} \frac1m \Bigl(1 - \frac1m\Bigr).$$
The indicators of the events "the pair $\{i, k\}$ collides" are pairwise independent but not mutually independent.

*Proof.* Let $I_{ik}$ be the indicator that $x_i = x_k$, so $C = \sum_{i<k} I_{ik}$. For a fixed pair, $\Pr(x_i = x_k) = \sum_{b=1}^{m} \Pr(x_i = b) \Pr(x_k = b) = m \cdot \frac1{m^2} = \frac1m$, by independence of the two entries. By linearity (Theorem P4.3.23), $\mathrm{E}[C] = \binom n2 \frac1m$.

Take two different pairs. If they are disjoint, $\{i, k\}$ and $\{i', k'\}$, the events $x_i = x_k$ and $x_{i'} = x_{k'}$ depend on disjoint sets of independent entries, so they are independent. If the pairs share one ball, say $\{i, k\}$ and $\{i, l\}$, then both events hold exactly when $x_i = x_k = x_l$, which has probability $m \cdot \frac1{m^3} = \frac1{m^2} = \frac1m \cdot \frac1m$, so they are independent as well. Hence $\mathrm{Cov}[I_{ik}, I_{i'k'}] = 0$ for different pairs, and Theorem P4.3.44 gives $\mathrm{Var}[C] = \sum_{i<k} \mathrm{Var}[I_{ik}] = \binom n2 \frac1m (1 - \frac1m)$.

The three events of the pairs inside a triple $\{i, k, l\}$ are not mutually independent: all three hold exactly when $x_i = x_k = x_l$, with probability $\frac1{m^2}$, while the product of the three probabilities is $\frac1{m^3}$. $\square$

Lean: not yet stated in the project. Mathlib states the additivity of the expectation as `MeasureTheory.integral_add` (proved in Mathlib).

**Example P4.6.5 (the table above).** For $m = 4$ and $n = 3$ the theorem says $\mathrm{E}[C] = \frac14 \cdot 3 = \frac34$ and $\mathrm{Var}[C] = 3 \cdot \frac14 \cdot \frac34 = \frac9{16}$. The distribution found above gives $\mathrm{E}[C] = \frac{4 \cdot 3 + 36 \cdot 1}{64} = \frac34$ and $\mathrm{E}[C^2] = \frac{4 \cdot 9 + 36 \cdot 1}{64} = \frac98$, so $\mathrm{Var}[C] = \frac98 - \frac9{16} = \frac9{16}$.

**Example P4.6.6 (twenty-three birthdays).** For $m = 365$ and $n = 23$ the mean is $\frac{253}{365} = 0.6932$ and the variance is $\frac{253}{365} \cdot \frac{364}{365} = 0.6913$, so the standard deviation is $0.8314$. A random group of $23$ people contains on average a little less than one pair with a common birthday, and the number of such pairs varies by less than one around that mean. A mean below one does not make a collision unlikely, because a collision is an event that $C \ge 1$; this is the sense of the next theorem.

The probability of no collision is the probability $P_{m,n}$ of Theorem P4.1.52, and the bounds of Theorem P4.1.55 are $1 - a \le P_{m,n} \le e^{-a}$ with $a = \mathrm{E}[C] = \frac{n(n-1)}{2m}$. The next theorem sharpens the exponential bound on both sides by the sum of the squares of the numbers $\frac im$.

**Theorem P4.6.7 (the birthday bounds).** Let $a = \frac{n(n-1)}{2m}$ and $b = \frac{(n-1) n (2n-1)}{6 m^2}$. Then
$$P_{m,n} \le \exp\Bigl(-a - \frac b2\Bigr),$$
and if $n - 1 \le \frac m2$, also
$$P_{m,n} \ge \exp(-a - b).$$

*Proof.* By Theorem P4.1.52, $\ln P_{m,n} = \sum_{i=0}^{n-1} \ln(1 - \frac im)$. For the upper bound put $f(x) = \ln(1 - x) + x + \frac{x^2}2$ on $[0, 1)$. Then $f(0) = 0$ and $f'(x) = -\frac1{1-x} + 1 + x = -\frac{x^2}{1-x} \le 0$, so $f(x) \le 0$, which says $\ln(1 - x) \le -x - \frac{x^2}2$. For the lower bound put $g(x) = \ln(1 - x) + x + x^2$ on $[0, \frac12]$. Then $g(0) = 0$ and $g'(x) = -\frac1{1-x} + 1 + 2x = \frac{x(1 - 2x)}{1 - x} \ge 0$, so $g(x) \ge 0$, which says $\ln(1 - x) \ge -x - x^2$. Apply the first inequality with $x = \frac im$ for $0 \le i \le n-1$ and add, using $\sum_{i=0}^{n-1} i = \frac{n(n-1)}2$ and $\sum_{i=0}^{n-1} i^2 = \frac{(n-1) n (2n-1)}6$. This gives $\ln P_{m,n} \le -a - \frac b2$. The second inequality applies when every $\frac im \le \frac12$, that is when $n - 1 \le \frac m2$, and gives $\ln P_{m,n} \ge -a - b$. $\square$

Lean: not yet stated in the project. Mathlib has `Real.add_one_le_exp`, but not the two inequalities for the logarithm used here.

**Example P4.6.8 (the birthday problem).** For $m = 365$ and $n = 23$, $a = 0.69315$ and $b = 0.02849$. The theorem gives $0.48596 \le P_{365, 23} \le 0.49293$, and the exact value is $0.49270$, so the true probability of a repeat is $0.50730$. The upper bound is within $0.0003$ of the exact value and the lower bound within $0.007$, so the correction $\frac b2$ in the exponent already settles the first three digits.

The probability of a collision passes the value $\frac12$ at a number of balls of order $\sqrt m$. The next theorem pins this number down to a window of width three, with no assumption on $m$.

**Theorem P4.6.9 (the birthday threshold).** For $m \ge 1$ let $n_m$ be the least $n$ with $P_{m,n} < \frac12$, and let $\alpha = \sqrt{2 m \ln 2}$. Then
$$\alpha - 1 < n_m < \alpha + 2.$$

*Proof.* The probability $P_{m,n}$ does not increase with $n$, since each new factor $1 - \frac nm$ is at most $1$. So it is enough to show that $P_{m,n} < \frac12$ for $n \ge \alpha + 1$ and that $P_{m,n} \ge \frac12$ for $n \le \alpha - 1$.

If $n \ge \alpha + 1$ then $n(n-1) \ge (\alpha + 1)\alpha > \alpha^2 = 2 m \ln 2$, and Theorem P4.1.55 gives $P_{m,n} \le \exp(-\frac{n(n-1)}{2m}) < e^{-\ln 2} = \frac12$. The least integer that is at least $\alpha + 1$ is smaller than $\alpha + 2$.

Now let $n \le \alpha - 1$, with $n \ge 1$. Then $n - 1 \le \alpha - 2 \le \frac m2$, because $\frac m2 + 2 \ge 2 \sqrt m > \alpha$ by the inequality of the arithmetic and geometric means, so the lower bound of the previous theorem applies. Then $n(n-1) \le (\alpha - 1)(\alpha - 2) = \alpha^2 - 3 \alpha + 2$, so $a \le \ln 2 - \frac{3 \alpha - 2}{2m}$. Also $b \le \frac{n^3}{3 m^2} \le \frac{\alpha^3}{3 m^2} = \frac{2 \ln 2}{3m} \alpha$, because $(n-1)(2n-1) \le 2 n^2$ and $\alpha^2 = 2 m \ln 2$. So
$$a + b \le \ln 2 - \frac{\alpha}{m} \Bigl( \frac32 - \frac{2 \ln 2}{3} \Bigr) + \frac1m \le \ln 2 - \frac{\alpha}{m}\cdot 1.03 + \frac1m \le \ln 2,$$
since $\alpha \ge \sqrt{2 \ln 2} > 1.17$ gives $1.03 \alpha \ge 1.2 > 1$. Hence $P_{m,n} \ge e^{-a-b} \ge \frac12$. For $n = 0$ the probability is $1$. $\square$

Lean: not yet stated in the project. The proof uses only the two bounds above and the monotonicity of the product.

The window has width three because $n_m$ is an integer and the proof gives away a constant in each direction. The true position inside the window is finer than the theorem. Write the product through the gamma function, $P_{m,x} = \Gamma(m+1) / \bigl(\Gamma(m+1-x)\, m^x\bigr)$ for real $x$, and let $x^*$ be the root of $P_{m,x} = \frac12$ near $\alpha$. For $m = 10^2, 10^3, 10^4, 10^6$ the root satisfies $x^* - \alpha = 0.2772, 0.2716, 0.2698, 0.2690$, and in each of these four cases $n_m$ is the least integer above $x^*$. The four differences are close to $\frac12 - \frac{\ln 2}3 = 0.26895$. This is a numerical observation for these four values of $m$ only, and the text does not prove that the difference tends to this constant; a proof needs the expansion of $\ln P_{m,n}$ to the second order, which is the subject of P5 Chapter 6.

The counts of empty bins have a different character. Their mean is a simple power, and their variance has a closed form that shows they are concentrated.

**Definition P4.6.10 (the empty bins).** In the space of the $m^n$ sequences, $Z$ is the number of bins $j$ with $N_j = 0$. Let $Z_j$ be the indicator that bin $j$ is empty, so $Z = Z_1 + \cdots + Z_m$.

**Example P4.6.11 (four bins, three balls).** For $m = 4$, $n = 3$ the three balls occupy one, two or three bins in $4$, $36$ and $24$ sequences, as above, so $Z = 3$, $2$, $1$ with these counts. Then $\mathrm{E}[Z] = \frac{3 \cdot 4 + 2 \cdot 36 + 1 \cdot 24}{64} = \frac{108}{64} = \frac{27}{16}$.

**Example P4.6.12 (two bins, four balls).** For $m = 2$, $n = 4$, the bin $2$ is empty and the bin $1$ is not in one sequence of the sixteen, and the same with the roles exchanged, so $Z = 1$ in $2$ sequences and $Z = 0$ in $14$. Then $\mathrm{E}[Z] = \frac2{16} = \frac18$.

**Theorem P4.6.13 (the empty bins).** Put $u = \bigl(1 - \frac1m\bigr)^n$. Then $\mathrm{E}[Z] = m u$ and
$$\mathrm{Var}[Z] = m u + m(m-1) \Bigl(1 - \frac2m\Bigr)^n - m^2 u^2.$$
For $0 \le k \le m$,
$$\Pr(Z = k) = \frac{1}{m^n} \binom mk \sum_{i=0}^{m-k} (-1)^i \binom{m-k}{i} (m-k-i)^n.$$
In addition, $\mathrm{Var}[Z] \le \mathrm{E}[Z]$, and for $m \ge 2$,
$$m u \Bigl(1 - u \bigl(1 + \tfrac{n}{m-1}\bigr)\Bigr) \le \mathrm{Var}[Z] \le m u \Bigl(1 - u \bigl(1 + \tfrac{n}{m-1}\bigr)\Bigr) + \frac{m u^2 n^2}{2 (m-1)^3}.$$

*Proof.* Bin $j$ is empty when all $n$ balls avoid it, which has probability $(1 - \frac1m)^n$ by independence. By linearity $\mathrm{E}[Z] = m u$. Two different bins $j$ and $j'$ are both empty when every ball falls in the other $m - 2$ bins, so $\mathrm{E}[Z_j Z_{j'}] = (1 - \frac2m)^n$. Then
$$\mathrm{E}[Z^2] = \sum_j \mathrm{E}[Z_j] + \sum_{j \ne j'} \mathrm{E}[Z_j Z_{j'}] = m u + m(m-1) \Bigl(1 - \frac2m\Bigr)^n,$$
and $\mathrm{Var}[Z] = \mathrm{E}[Z^2] - (mu)^2$.

For the law of $Z$, count the sequences that use exactly the bins of a given set $J$ of $s = m - k$ bins. Among the $s^n$ sequences with entries in $J$, remove those that miss at least one bin of $J$, by inclusion and exclusion (Theorem P4.1.24): the number that miss a given set of $i$ bins of $J$ is $(s - i)^n$, so the number that use every bin of $J$ is $\sum_{i=0}^{s} (-1)^i \binom si (s-i)^n$. Choosing the set of the $k$ empty bins in $\binom mk$ ways and dividing by $m^n$ gives the formula.

For the inequalities write $1 - \frac2m = (1 - \frac1m)^2 \bigl(1 - \frac1{(m-1)^2}\bigr)$, because $(m-1)^2 - 1 = m(m-2)$. Hence $(1 - \frac2m)^n = u^2 (1 - t)^n$ with $t = \frac1{(m-1)^2}$. Since $(1 - t)^n \le 1$, $\mathrm{E}[Z_j Z_{j'}] \le u^2 = \mathrm{E}[Z_j] \mathrm{E}[Z_{j'}]$, so every covariance of two different bins is at most $0$, and Theorem P4.3.44 gives $\mathrm{Var}[Z] \le \sum_j \mathrm{Var}[Z_j] = m u (1 - u) \le m u$. For the two-sided estimate, the Bonferroni inequalities (Theorem P4.1.27) applied to $n$ independent events of probability $t$ give $1 - nt \le (1-t)^n \le 1 - nt + \binom n2 t^2 \le 1 - nt + \frac{n^2 t^2}2$. Insert this in $\mathrm{Var}[Z] = m u + m(m-1) u^2 (1-t)^n - m^2 u^2$. The terms with $1 - nt$ add up to $m u - m u^2 - m u^2 \frac{n}{m-1} = m u \bigl(1 - u(1 + \frac n{m-1})\bigr)$, because $m(m-1) \cdot \frac{n}{(m-1)^2} = \frac{m n}{m-1}$, and the last term contributes at most $m(m-1) u^2 \frac{n^2}{2 (m-1)^4} = \frac{m u^2 n^2}{2(m-1)^3}$. $\square$

Lean: not yet stated in the project. Mathlib has `Nat.stirlingSecond` and the inclusion and exclusion formula `Finset.inclusion_exclusion_card_biUnion` (proved in Mathlib).

**Example P4.6.14 (three bins, four balls).** For $m = 3$ and $n = 4$ the formula gives $\Pr(Z = 0) = \frac{3^4 - 3 \cdot 2^4 + 3}{81} = \frac{36}{81}$, $\Pr(Z = 1) = \frac{3 (2^4 - 2)}{81} = \frac{42}{81}$ and $\Pr(Z = 2) = \frac{3}{81}$. Listing the $81$ sequences gives the same three counts. The mean is $3 \cdot (\frac23)^4 = \frac{16}{27}$ and the variance is $\frac{16}{27} + 6 \cdot \frac1{81} - 9 \cdot \frac{256}{6561} = \frac{230}{729}$; the law gives $\mathrm{E}[Z^2] = \frac{42 + 12}{81} = \frac23$ and $\frac23 - \frac{256}{729} = \frac{230}{729}$ again.

The estimate for $u$ itself is the one that every later section uses.

**Theorem P4.6.15 (the exponential estimate).** For $m \ge 2$ and $n \ge 0$,
$$e^{-n/(m-1)} \le \Bigl(1 - \frac1m\Bigr)^n \le e^{-n/m}.$$

*Proof.* The right inequality is $1 - x \le e^{-x}$ with $x = \frac1m$, raised to the power $n$. For the left inequality note that $1 - \frac1m = \frac{m-1}{m} = \frac1{1 + \frac1{m-1}} \ge e^{-1/(m-1)}$, since $1 + y \le e^y$ for $y = \frac1{m-1}$. Raise to the power $n$. $\square$

Lean: `Real.add_one_le_exp` is $1 + y \le e^y$ (proved in Mathlib).

### Proof

The proofs of this section use one idea in two forms. A count over bins or pairs is written as a sum of indicators, so that the mean is a sum of probabilities of small events and the variance is a sum of covariances of pairs of small events. The point of the theorem on colliding pairs is that the covariances all vanish, although the events are not mutually independent; the point of the theorem on empty bins is that the covariances do not vanish but are all non-positive, which gives a one-sided bound without computing them. In both cases the mutual independence that Chapter 2 studies is not needed, and only the pairwise behaviour of the events enters the variance.

### Examples

**Example P4.6.16 (the threshold for several tables).** The exact threshold, the least $n$ with $P_{m,n} < \frac12$, sits inside the window of the threshold theorem for tables of very different sizes, and its place in the window moves.

| $m$ | $n_m$ | $\alpha = \sqrt{2 m \ln 2}$ | window $(\alpha - 1, \alpha + 2)$ |
|---|---|---|---|
| $100$ | $13$ | $11.774$ | $(10.774, 13.774)$ |
| $365$ | $23$ | $22.494$ | $(21.494, 24.494)$ |
| $1000$ | $38$ | $37.233$ | $(36.233, 39.233)$ |
| $10^6$ | $1178$ | $1177.41$ | $(1176.41, 1179.41)$ |

The exact product puts $n_m$ in the window for every $m$ from $1$ to $20000$ (in exact fractions up to $m = 400$, and with floating point logarithms beyond), as the theorem says it must. The difference $n_m - \alpha$ is $1.226$ for $m = 100$ and $0.59$ for $m = 10^6$. It does not settle, because $n_m$ jumps by one each time the real root passes an integer.

**Example P4.6.17 (a table of $2^{32}$ values).** For $m = 2^{32}$ the threshold is $n_m = 77164$, from a floating point sum of logarithms, and $\alpha = 77162.74$. A hash function with $32$ bits of output has a collision with probability more than $\frac12$ among $77164$ random keys, which is about one key for every $56000$ values of the range: thirty-two bits are far too few to name a few hundred thousand objects without a clash.

**Example P4.6.18 (as many balls as bins).** For $m = n = 1000$, $u = (0.999)^{1000} = 0.36770$, so $\mathrm{E}[Z] = 367.70$, close to $\frac me = 367.88$. The variance is $97.228$, so the standard deviation is $9.86$, and the two-sided estimate of the theorem gives $97.160 \le \mathrm{Var}[Z] \le 97.22804$, which pins the variance down to five digits. By Chebyshev's inequality (Theorem P4.3.59) the probability that $Z$ differs from $367.70$ by $30$ or more is at most $\frac{97.228}{900} = 0.108$. With a thousand balls in a thousand bins, about $37\%$ of the bins stay empty, and this fraction hardly varies from one experiment to the next.

**Example P4.6.19 (two tables).** For $m = n = 10$ the exponential estimate gives $e^{-10/9} = 0.3292 \le 0.9^{10} = 0.3487 \le e^{-1} = 0.3679$. For $m = n = 1000$ it gives $0.36751 \le 0.36770 \le 0.36788$. The factor $e^{-n/m}$ is the right size as soon as $m$ is moderately large.

### Exercises

Exercises 1 to 4 concern colliding pairs: a small exact case, the threshold window, equal triples, and a second moment bound on the probability of no collision. Exercises 5 to 8 concern the waiting time for the first collision, the law of the empty bins, the sign of their covariance, and the bins that hold one ball.

1. [10] Find $P_{5,3}$, the mean of $C$ and the variance of $C$ for $n = 3$ balls in $m = 5$ bins.
2. [M20] Find the window of the threshold theorem for $m = 1000$, and the exact threshold $n_m$ by computing $P_{1000, n}$ for the integers in the window.
3. [M20] Let $T$ be the number of triples $i < k < l$ with $x_i = x_k = x_l$. Find $\mathrm{E}[T]$, and the least $n$ for which $\mathrm{E}[T] \ge 1$ when $m = 365$.
4. [M25] Prove that $\Pr(C = 0) \le \frac{m-1}{\binom n2}$ using Chebyshev's inequality and the theorem on colliding pairs. For $m = 365$ and $n = 40$ compare it with the exact value of $P_{m,n}$.
5. [M25] Let $W$ be the least $n$ for which $x_1, \dots, x_n$ has a repeat. Prove that $\mathrm{E}[W] = \sum_{n=0}^{m} P_{m,n}$ and compute it for $m = 3$ and $m = 4$.
6. [M20] For $m = 4$ and $n = 5$, find the law of $Z$ by the formula of the theorem, and check the mean and the variance against the closed forms.
7. [M22] Prove that $\Pr(Z_j = Z_{j'} = 1) \le \Pr(Z_j = 1) \Pr(Z_{j'} = 1)$ for $j \ne j'$, and deduce that $\mathrm{Var}[Z] \le \mathrm{E}[Z]$.
8. [M25] Let $S$ be the number of bins that hold exactly one ball. Prove that $\mathrm{E}[S] = n (1 - \frac1m)^{n-1}$ and check it for $m = 4$, $n = 3$. Show that for $n = m - 1$ it equals $\mathrm{E}[Z]$.

### Lean

The project proves the average of a finite sum by the additivity `TAOCP.avg_add`, and Mathlib has the corresponding statement for the expectation. The statements of this section, on the mean and the variance of the colliding pairs, on the birthday bounds and on the empty bins, are not yet stated in the project. Each is a finite sum over the functions from `Fin n` to `Fin m`, and the numerator of $P_{m,n}$ is the number of injective such functions, which Mathlib gives as `Fintype.card_embedding_eq` and `Nat.descFactorial` (proved in Mathlib).

### Notes and history

The birthday problem in its usual form is credited to Richard von Mises (1939). The expected number of empty bins and the Poisson approximation for the loads are treated in `MiUp17` Sections 5.1 and 5.2, hashing in `GKP94` Section 8.5, and the occupancy problem with its asymptotics in `SeFl13` Chapter 9. TAOCP uses the birthday problem in Section 3.3.2 as a test of a random number generator and gives its probability in Section 6.4 for hashing. The text follows these sources with its own examples and exercises.
