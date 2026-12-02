---
title: The exponential generating function
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2, GKP94:7.5]
requires: [P3.1, P3.2, P3.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The exponential generating function

### Statement

Split $n$ labelled cards into a set of $k$ and a set of $n-k$, and a binomial coefficient $\binom nk$ counts the splittings. The ordinary product of series knows nothing of this coefficient, but dividing each term by $n!$ absorbs it.

**Definition P3.4.1 (exponential generating function).** The *exponential generating function* of a sequence $\langle a_n \rangle$ is the series
$$\widehat A(z) = \sum_{n \ge 0} a_n \frac{z^n}{n!}.$$
It is also written $\mathrm{egf}\, a$. The sequence is recovered by $a_n = n!\,[z^n]\widehat A(z)$.

Lean: `TAOCP.egf a` for `a : ℕ → R` with `[Algebra ℚ R]`, and `TAOCP.coeff_egf` for the coefficient (proved in the Lean project).

**Example P3.4.2.** The sequence $a_n = 1$ has $\widehat A = \sum z^n/n! = e^z$. The sequence $a_n = c^n$ has $\widehat A = \sum (cz)^n/n! = e^{cz}$, so $1, 2, 4, 8, \dots$ has the series $e^{2z}$.

**Example P3.4.3.** Dividing by $n!$ can also cancel a factorial in the sequence. The sequence $a_n = n!$ has $\widehat A = \sum z^n = 1/(1-z)$. The finite sequence $a_n = [n = 3]$ has $\widehat A = z^3/6$, and the sequence $a_n = n$ has $\widehat A = \sum_{n \ge 1} z^n/(n-1)! = z e^z$.

One sequence thus has two series, the ordinary series of Chapter 1 and the exponential series, which differ by the factor $1/n!$ in each coefficient. The ordinary series suits a sum over parts that are placed in a row, and the exponential series suits a sum over parts that share a set of labels; Section 4.2 makes this precise.

**Theorem P3.4.4 (the dictionary).** Let $\widehat A(z)$ be the exponential generating function of $\langle a_n \rangle$, and let $c$ be a number.

1. $\widehat A\,'(z)$ is the series of the sequence $a_{n+1}$.
2. $z \widehat A\,'(z)$ is the series of $n a_n$. For a polynomial $q$ the series $q(\theta)\widehat A$, with $\theta = z\,d/dz$, belongs to $q(n) a_n$.
3. $\int_0^z \widehat A(t)\,dt$ is the series of the sequence that is $0$ at $n = 0$ and $a_{n-1}$ at $n \ge 1$.
4. $\widehat A(cz)$ is the series of $c^n a_n$.
5. $\tfrac12(\widehat A(z) + \widehat A(-z))$ is the series of the sequence that equals $a_n$ for even $n$ and $0$ for odd $n$. The series $\tfrac12(\widehat A(z) - \widehat A(-z))$ does the same for odd $n$.

Lean: no statement in the project (not yet stated). The derivative of $e^z$ is `PowerSeries.derivative_exp` (proved in Mathlib).

Compare with the dictionary of Section 3.2. For ordinary series the derivative multiplies a coefficient by its index and the shift is a division by $z$; for exponential series the derivative is the shift, and nothing else changes. That is why the recurrence $a_{n+1} = \sum_k \binom nk a_k$ becomes the equation $\widehat A\,' = e^z \widehat A$, with no division by $n$ in it.

**Example P3.4.5.** Let $a_n = 2^n$, so that $\widehat A = e^{2z}$. Then $z\widehat A\,' = 2z e^{2z}$ is the series of $n 2^n$. For $n = 3$ the coefficient of $z^3$ is $2 \cdot 4/2 = 4$, and $3!\cdot 4 = 24 = 3 \cdot 8$. The integral $\int_0^z e^{2t}\,dt = (e^{2z} - 1)/2$ has the coefficient $2^{n-1}/n!$ at $z^n$ for $n \ge 1$, which is the series of $2^{n-1}$.

**Example P3.4.6.** Rule 5 splits a series by parity. The even part of $e^z$ is $\cosh z = \sum z^{2k}/(2k)!$, the series of $1, 0, 1, 0, 1, \dots$. The series $e^{3z}$ gives $3^n$ by rule 4 applied to $e^z$. Then $\tfrac12(e^{3z} - e^{-3z}) = \sinh 3z$ is the series of the sequence $3^n$ for odd $n$ and $0$ for even $n$: $0, 3, 0, 27, 0, 243$.

**Theorem P3.4.7 (the product of two series).** Let $\widehat A$ and $\widehat B$ be the series of $\langle a_n \rangle$ and $\langle b_n \rangle$. Then $\widehat A \widehat B$ is the series of the sequence
$$c_n = \sum_{k=0}^{n} \binom nk a_k b_{n-k},$$
the *binomial convolution* of $a$ and $b$. For $m$ factors, $\widehat A^{\,m}$ is the series of
$$\sum_{n_1 + \cdots + n_m = n} \binom{n}{n_1, \dots, n_m} a_{n_1} \cdots a_{n_m}.$$

Lean: `TAOCP.S1_2_9.eq11` (proved in the Lean project).

The sum over $k$ has a combinatorial reading that Section 4.2 uses all the time. A pair of structures on disjoint label sets, with $k$ labels for the first and $n - k$ for the second, can be formed by choosing the $k$ labels in $\binom nk$ ways, and the product of the series counts these pairs.

**Example P3.4.8.** Take $a_n = b_n = 1$. Then $c_n = \sum_k \binom nk = 2^n$, and the product is $e^z e^z = e^{2z}$. For three factors, $\widehat A^3 = e^{3z}$ and the multinomial sum for $n = 3$ is $\binom{3}{3,0,0}\cdot 3 + \binom{3}{2,1,0} \cdot 6 + \binom{3}{1,1,1} = 3 + 18 + 6 = 27 = 3^3$.

**Example P3.4.9.** Take $a_n = n$ and $b_n = 1$. The series are $ze^z$ and $e^z$, and the product is $z e^{2z}$, whose coefficient of $z^n/n!$ is $n 2^{n-1}$. The convolution is $\sum_k \binom nk k$, and for $n = 4$ it is $0 + 4 + 12 + 12 + 4 = 32 = 4 \cdot 2^3$.

**Theorem P3.4.10 (binomial inversion).** If $b_n = \sum_{k} \binom nk a_k$ for all $n \ge 0$, then $a_n = \sum_k (-1)^{n-k} \binom nk b_k$ for all $n \ge 0$.

Lean: no statement in the project (not yet stated). The ordinary version is Theorem P3.2.58.

The first formula says $\widehat B = e^z \widehat A$, and $e^{-z}$ undoes the factor $e^z$. This gives a second proof of the inversion of the binomial transform of Section 2.3, in one line.

**Example P3.4.11.** Let $b_n = 3^n$. Then $a_n = \sum_k (-1)^{n-k}\binom nk 3^k = (3 - 1)^n = 2^n$, as it must be, since $\sum_k \binom nk 2^k = 3^n$.

**Example P3.4.12 (derangements).** Let $D_n$ be the number of permutations of $\{1, \dots, n\}$ with no fixed point. A permutation of $n$ objects has some set of $n - k$ fixed points, and the other $k$ objects form a derangement. So $\sum_k \binom nk D_k = n!$. Binomial inversion gives $D_n = \sum_k (-1)^{n-k}\binom nk k!$. For $n = 4$: $24 - 4 \cdot 6 + 6 \cdot 2 - 4 \cdot 1 + 1 = 9$.

**Theorem P3.4.13 (derangements).** The exponential generating function of the derangement numbers is
$$\widehat D(z) = \frac{e^{-z}}{1 - z}.$$
Hence $D_n = n! \sum_{k=0}^{n} (-1)^k/k!$, and $D_n = n D_{n-1} + (-1)^n$ for $n \ge 1$. For $n \ge 1$, $D_n$ is the integer nearest to $n!/e$.

Lean: `numDerangements` and `card_derangements_eq_numDerangements` (proved in Mathlib); the sum formula is `numDerangements_sum` in another form, with ascending factorials.

TAOCP Section 1.2.5 counts derangements by inclusion and exclusion, and Section 3.2 turned the recurrence into a differential equation without solving it. The exponential series gives the formula, the recurrence and the approximation in a few lines each.

**Example P3.4.14.** The values $D_0, \dots, D_8$ are $1, 0, 1, 2, 9, 44, 265, 1854, 14833$. For $n = 6$: $6!/e = 720/e = 264.87\ldots$, and the nearest integer is $265$.

**Example P3.4.15.** The number of permutations of $\{1,\dots,n\}$ with exactly $j$ fixed points is $\binom nj D_{n-j}$. For $n = 4$ and $j = 0, 1, 2, 3, 4$ it is $9, 8, 6, 0, 1$. The sum is $24 = 4!$, as every permutation has some number of fixed points, and no permutation of four points has exactly three.

**Theorem P3.4.16 (the Bell numbers).** Let $B_n$ be the number of partitions of an $n$-element set into non-empty blocks. Then $B_0 = 1$ and
$$B_{n+1} = \sum_{k=0}^{n} \binom nk B_k,$$
and the exponential generating function of $\langle B_n \rangle$ is $\widehat B(z) = e^{e^z - 1}$.

Lean: no statement in the project; Mathlib has `Nat.stirlingSecond`, and the Bell numbers are the sum of its row (not yet stated). The Mathlib declaration `Multiset.bell` counts something else, the number of ways to partition a set with a given multiset of block sizes.

The recurrence comes from the block that contains the last element. The equation $\widehat B\,' = e^z \widehat B$ is the same recurrence in the language of series, and the series $e^{e^z - 1}$ solves it.

**Example P3.4.17.** $B_0, \dots, B_6 = 1, 1, 2, 5, 15, 52, 203$. The partitions of $\{1, 2, 3\}$ are $123$, $12|3$, $13|2$, $1|23$ and $1|2|3$, five in all. Check of $B_4$: $\binom30 B_0 + \binom31 B_1 + \binom32 B_2 + \binom33 B_3 = 1 + 3 + 6 + 5 = 15$.

**Example P3.4.18.** The series $e^{e^z - 1} = 1 + z + 2\,\frac{z^2}{2!} + 5\,\frac{z^3}{3!} + \cdots$ can be expanded directly from $e^z - 1 = z + z^2/2 + z^3/6$. Its square is $z^2 + z^3 + \cdots$, and the series is $1 + (z + z^2/2 + z^3/6) + \tfrac12 (z^2 + z^3) + \tfrac16 z^3 + \cdots$. The coefficient of $z^3$ is $\tfrac16 + \tfrac12 + \tfrac16 = \tfrac56$, and $3!\cdot\tfrac56 = 5$.

### Proof

Each rule of the dictionary is a comparison of one coefficient. Rule 1: the coefficient of $z^n$ in $\widehat A\,'$ is $(n+1)\,a_{n+1}/(n+1)! = a_{n+1}/n!$. Rule 2: the coefficient of $z^n$ in $z\widehat A\,'$ is $n\, a_n/n!$. The step to $q(\theta)$ follows from the rule for $\theta^j$ by linearity. Rule 3: the integral has the coefficient $a_{n-1}/((n-1)!\,n) = a_{n-1}/n!$ at $z^n$ for $n \ge 1$. Rule 4: the coefficient of $z^n$ in $\widehat A(cz)$ is $a_n c^n/n!$. Rule 5: $\widehat A(-z)$ has the coefficient $(-1)^n a_n/n!$, so the half sum keeps the terms with $n$ even and drops the others. The half difference does the opposite. $\square$

The product rule is the Cauchy product of the two series with the factorials moved out of the way. The coefficient of $z^n$ in $\widehat A \widehat B$ is
$$\sum_{k=0}^n \frac{a_k}{k!}\cdot\frac{b_{n-k}}{(n-k)!} = \frac{1}{n!}\sum_{k=0}^n \binom nk a_k b_{n-k}.$$
Multiplied by $n!$ this is $c_n$. For $m$ factors use induction on $m$ and the identity $\binom{n}{k}\binom{k}{n_1, \dots, n_{m-1}} = \binom{n}{n_1, \dots, n_{m-1}, n - k}$ with $k = n_1 + \cdots + n_{m-1}$. $\square$

Binomial inversion is the observation that $e^{-z}$ is the inverse of $e^z$. The first formula says $\widehat B = e^z\widehat A$, by the product rule with $b = 1$. By $e^z e^{-z} = 1$ (Theorem P3.2.12), $\widehat A = e^{-z}\widehat B$. The product rule with the sequence $(-1)^n$ gives $a_n = \sum_k \binom nk (-1)^{n-k} b_k$. $\square$

For derangements, the relation $\sum_k \binom nk D_k = n!$, which holds because a permutation is a set of $n-k$ fixed points together with a derangement of the other $k$ points, already says what $\widehat D$ is, and the rest is expansion. It says $e^z \widehat D = \sum n!\,z^n/n! = 1/(1-z)$, so $\widehat D = e^{-z}/(1-z)$. The product rule for $e^{-z}$ and $1/(1-z)$ gives $D_n = \sum_k \binom nk (-1)^{n-k}k!$, that is $D_n = n!\sum_{j=0}^{n}(-1)^j/j!$ with $j = n - k$. For the recurrence, $(1-z)\widehat D = e^{-z}$. The coefficient of $z^n$ for $n \ge 1$ gives $D_n/n! - D_{n-1}/(n-1)! = (-1)^n/n!$, and multiplication by $n!$ gives $D_n = nD_{n-1} + (-1)^n$. For the approximation, the real number $1/e$ is $\sum_{j \ge 0}(-1)^j/j!$. Then $n!/e - D_n = n!\sum_{j > n}(-1)^j/j!$. The terms of this alternating series decrease in absolute value, so the sum is smaller than the first term in absolute value: $|n!/e - D_n| < n!/(n+1)! = 1/(n+1) \le \tfrac12$ for $n \ge 1$. $\square$

For the Bell numbers, the idea is to find the recurrence from the block of the last element, and then to show that $e^{e^z-1}$ obeys the same recurrence. Consider the partitions of $\{1, \dots, n+1\}$. Let $k$ be the number of elements that are not in the block of $n+1$. Choose these $k$ elements among the first $n$ in $\binom nk$ ways. They form a partition of a $k$-set in $B_k$ ways, and the rest of $\{1,\dots,n\}$ together with $n+1$ is the last block. Each partition is formed once. The sum over $k$ is the recurrence. In series: $\widehat B\,'$ is the series of $B_{n+1}$, and $e^z\widehat B$ is the series of $\sum_k \binom nk B_k$, so $\widehat B\,' = e^z\widehat B$. Let $E = e^{H}$ with $H = e^z - 1$, a series with constant term $0$. By Theorem P3.2.28, $E' = H' E = e^z E$, and $E(0) = 1$. The recurrence $c_{n+1} = \sum_k \binom nk c_k$ with $c_0 = 1$ determines the sequence of coefficients $c_n = n!\,[z^n]$ of any solution, so $\widehat B = E$. $\square$

### Examples

**Example P3.4.19 (a recurrence solved by series).** Let $a_0 = 0$ and $a_{n+1} = 2a_n + 3^n$ for $n \ge 0$. The series satisfies $\widehat A\,' = 2\widehat A + e^{3z}$, because $3^n$ has the series $e^{3z}$. Write $\widehat A = e^{2z}U$. Then $\widehat A\,' = 2\widehat A + e^{2z}U'$, so $e^{2z}U' = e^{3z}$ and $U' = e^{z}$. With $U(0) = 0$ this gives $U = e^z - 1$, so $\widehat A = e^{3z} - e^{2z}$ and $a_n = 3^n - 2^n$. Check: $a_1 = 1$, $a_2 = 2 + 3 = 5 = 9 - 4$, $a_3 = 10 + 9 = 19 = 27 - 8$.

**Example P3.4.20 (a subset with a list).** Let $a_n$ be the number of pairs $(S, L)$ where $S \subseteq \{1, \dots, n\}$ and $L$ is a list that contains each element of $S$ once. There are $\binom nk$ sets $S$ of size $k$ and $k!$ lists for each. So $a_n = \sum_k \binom nk k!$, and the product rule gives $\widehat A = e^z/(1-z)$. The values are $1, 2, 5, 16, 65, 326, 1957$. From $(1 - z)\widehat A = e^z$ the coefficient of $z^n$ gives $a_n/n! - a_{n-1}/(n-1)! = 1/n!$, that is $a_n = n a_{n-1} + 1$. Check: $5 \cdot 65 + 1 = 326$.

### Exercises

Exercises 1 to 3 apply the dictionary and binomial inversion, 4 and 6 give relations among derangement numbers, and 7 and 8 solve a recurrence and a word count by series. Exercise 5 applies the product rule to the Bell numbers, and Exercise 9 links them to a real series by the identity of Section 4.3.

1. [M15] Find the exponential generating functions of the sequences $n^2$ and $n^3$ with the rule for $q(\theta)$, and check the coefficients for $n = 4$.
2. [M15] Find $a_n$ when $\widehat A = 1/(1 - 2z)$, and when $\widehat A = 1/(1 - z)^2$. Check $n = 3$ in both.
3. [M20] Let $b_n = \sum_k \binom nk (-1)^k a_k$. Prove that $a_n = \sum_k \binom nk (-1)^k b_k$ with exponential series. Check it for $a_n = 2^n$.
4. [M20] Prove that $D_n = (n-1)(D_{n-1} + D_{n-2})$ for $n \ge 2$, and check $D_6$.
5. [M25] Let $c_n = \sum_k \binom nk B_k B_{n-k}$ with the Bell numbers $B_k$. Find the series of $c_n$, and compute $c_0, \dots, c_4$.
6. [M22] Prove that $\sum_k \binom nk 2^{n-k} D_k = \sum_{k=0}^{n} n!/k!$, and check $n = 3$.
7. [M25] Solve $a_0 = 0$, $a_{n+1} = 3a_n + n$ with exponential series and check $a_4$.
8. [M24] Let $a_n$ be the number of words of length $n$ over $\{0, 1, 2\}$ with an even number of zeros. Find $\widehat A$ with rule 5 of the dictionary and a closed form for $a_n$. Check $n = 3$ by listing the words.
9. [M28] Prove that $B_n = \frac{1}{e}\sum_{k \ge 0} k^n/k!$ as an identity of real numbers, with the identity $x^n = \sum_k {n \brace k} x^{\underline k}$ of Section 4.3. Check it for $n = 4$: the sum is $15e = 40.774\ldots$.

### Lean

The project defines the ordinary and exponential series of a sequence and proves the product rule for exponential series and the series of the Bernoulli numbers (used in Section 4.3). Mathlib supplies the exponential series, its derivative and the law $e^ze^w = e^{z+w}$, and counts derangements, with the recurrence $D_{n+2} = (n+1)(D_n + D_{n+1})$. The series $e^{-z}/(1-z)$, the Bell numbers and binomial inversion are not stated in Lean.

### Notes and history

TAOCP Section 1.2.9 defines the exponential generating function and states the rule for the product. The derangement numbers have the name of the problem of the matches in the older literature. TAOCP Section 1.3.3 uses permutations without fixed points, and Section 7.2.1.5 of TAOCP generates the partitions of a set, which the Bell numbers count. Exercise 9 is the formula that is called Dobinski's formula.

The series $e^{e^z - 1}$ is the first example of the composition of two series that has a combinatorial meaning: a set of non-empty sets. Chapter 5 proves the general rule behind it.
