---
title: The q-binomial theorem and the q-Vandermonde identity
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1]
requires: [P2.7, P3.1, P3.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The q-binomial theorem and the q-Vandermonde identity

### Statement

The binomial theorem expands $(1+x)^n$ in the coefficients $\binom nk$, and the identity of Vandermonde, Theorem P3.2.45, comes from comparing coefficients in $(1+x)^r(1+x)^s = (1+x)^{r+s}$. Both have versions in which $1 + x$ is replaced by a product of factors $1 + q^i x$, and the coefficients become $q$-binomial coefficients. Theorem P2.7.73 proves the finite product formula by induction with the $q$-Pascal rules. The inversion theorem of Section 11.1 gives a proof by counting, which also shows what the extra power of $q$ in the formula measures.

**Theorem P3.11.15 (the q-binomial theorem).** For every $n \ge 0$, as polynomials in $q$ and $x$,
$$\prod_{i=0}^{n-1}(1 + q^i x) = \sum_{k=0}^{n} q^{\binom k2}\binom nk_q\, x^k.$$

Lean: `TAOCP.S1_2_6.Ex58.solved` (proved in the Lean project), for complex $q$ and $x$ with $q^j \ne 1$ for $1 \le j \le n$.

**Example P3.11.16.** For $n = 3$ the product $(1+x)(1+qx)(1+q^2x)$ has coefficient $1 + q + q^2$ at $x$, coefficient $q + q^2 + q^3$ at $x^2$ and $q^3$ at $x^3$. The theorem gives the same, since $\binom31_q = 1 + q + q^2$, $q^{\binom22}\binom32_q = q(1 + q + q^2)$ and $q^{\binom32} = q^3$.

**Example P3.11.17.** For $x = 1$ the product $\prod_{i=0}^{n-1}(1+q^i)$ is the generating function, by the sum of the exponents, of the subsets of $\{0, \dots, n-1\}$. For $n = 3$ it is $2(1 + q)(1 + q^2) = 2 + 2q + 2q^2 + 2q^3$, and the theorem splits the eight subsets by size, with $\binom30_q = 1$, $\binom31_q = 1 + q + q^2$, $q\binom32_q = q + q^2 + q^3$ and $q^3$.

Putting $-x$ for $x$ and then $x = 1$ gives a vanishing sum, because the factor with $i = 0$ is $1 - x$.

**Corollary P3.11.18 (an alternating sum).** For $n \ge 1$,
$$\sum_{k=0}^{n}(-1)^k q^{\binom k2}\binom nk_q = 0.$$

Lean: no statement in the project (not yet stated).

**Example P3.11.19.** For $n = 3$: $1 - (1 + q + q^2) + q(1 + q + q^2) - q^3 = 0$. The terms for $k = 1$ and $k = 2$ are $-(1+q+q^2)$ and $+q(1+q+q^2)$, whose sum is $-(1 + q + q^2) + (q + q^2 + q^3) = -1 + q^3$, and the ends contribute $1 - q^3$.

For a fixed $n$ the theorem is a statement about polynomials. The two series below keep one of $n$ and $k$ fixed and let the other grow, as in the series of Chapter 1: the first is the $q$-analogue of $(1-x)^{-n} = \sum\binom{n+k-1}{k}x^k$ of Theorem P3.1.18, and the second is the $q$-analogue of $\sum_m \binom mk x^m = x^k/(1-x)^{k+1}$.

**Theorem P3.11.20 (the series forms).** In the ring of power series in $x$ with coefficients that are polynomials in $q$, for $n \ge 1$ in the first formula and $k \ge 0$ in the second,
$$\frac{1}{\prod_{i=0}^{n-1}(1 - q^i x)} = \sum_{k \ge 0}\binom{n+k-1}{k}_q x^k, \qquad \sum_{m \ge 0}\binom mk_q x^m = \frac{x^k}{\prod_{i=0}^{k}(1 - q^i x)}.$$

Lean: no statement in the project (not yet stated).

**Example P3.11.21.** For $n = 2$ the product $(1-x)(1-qx)$ has inverse $\sum_k (1 + q + \cdots + q^k)x^k$, since $1/((1-x)(1-qx))$ is the product of two geometric series and the coefficient of $x^k$ is $\sum_{j=0}^k q^j$. This agrees with $\binom{k+1}{k}_q = [k+1]_q$.

**Example P3.11.22.** For $k = 1$ the second series is $\sum_m [m]_q x^m = \frac{x}{(1-x)(1-qx)}$. The coefficient of $x^3$ on the right is the coefficient of $x^2$ in the example above, $1 + q + q^2$, and $[3]_q$ is the same.

The same polynomials appear in the limit $n \to \infty$, where the product becomes infinite. A power series in $q$ is determined by its coefficients, and the coefficient of $q^m$ in $\binom nk_q$ stops changing once $n - k \ge m$. The next theorem makes this exact, and it gives the classical expansions of Euler.

**Theorem P3.11.23 (Euler's expansions).** Let $k \ge 0$. For each $m$ and each $n \ge m + k$, the coefficient of $q^m$ in $\binom nk_q$ equals the coefficient of $q^m$ in $\dfrac{1}{(1-q)(1-q^2)\cdots(1-q^k)}$. Let $E_k \in \mathbb{Z}[[q]]$ be the series $\sum q^{s_1 + \cdots + s_k}$ over all sets $\{s_1 < \cdots < s_k\}$ of nonnegative integers. Then
$$E_k = \frac{q^{\binom k2}}{(1-q)(1-q^2)\cdots(1-q^k)}.$$

Lean: no statement in the project (not yet stated).

The series $E_k$ is the coefficient of $x^k$ in the infinite product $\prod_{i \ge 0}(1 + q^i x)$, and $E_k$ makes sense as a series because only finitely many sets $S$ have a given sum. Multiplying $E_k$ by $q^k$ adds $1$ to each element, so $q^kE_k$ is the sum of $q^{s_1+\cdots+s_k}$ over the sets of $k$ distinct positive integers, which is the generating function of the partitions into $k$ distinct parts. Summing over $k$, the theorem gives the generating function of all partitions into distinct parts, $\prod_{i \ge 1}(1 + q^i) = \sum_{k \ge 0} q^{\binom{k+1}{2}}/((1-q)\cdots(1-q^k))$.

**Example P3.11.24.** The distinct-part partitions of $6$ are $6$, $5+1$, $4+2$ and $3+2+1$, four in all, with $1$, $2$, $2$ and $3$ parts. The term of the sum for $k$ contributes the coefficient of $q^{6 - \binom{k+1}{2}}$ in $1/((1-q)\cdots(1-q^k))$: for $k = 1$ it is $q^5$ in $1/(1-q)$, which is $1$; for $k = 2$ it is $q^3$ in $1/((1-q)(1-q^2))$, which is $2$ (the partitions $2+1$ and $1+1+1$); for $k = 3$ it is $q^0$, which is $1$. The total is $1 + 2 + 1 = 4$.

**Example P3.11.25.** For $k = 2$ the coefficient of $q^m$ in $\binom n2_q$ stabilizes at $\lfloor m/2\rfloor + 1$, the number of partitions of $m$ into parts of size at most $2$ (the number of $2$s is $0, \dots, \lfloor m/2\rfloor$). For $n = 6$ the polynomial is $1 + q + 2q^2 + 2q^3 + 3q^4 + 2q^5 + 2q^6 + q^7 + q^8$, and the first coefficients $1, 1, 2, 2, 3$ for $m = 0, \dots, 4 = n - k$ are the stabilized ones.

The product form is also the tool for a $q$-analogue of the identity of Vandermonde. Split a word of length $m+n$ into a left part of length $n$ and a right part of length $m$, and count inversions inside each part and across the cut.

**Theorem P3.11.26 (the q-Vandermonde identity).** For $m, n \ge 0$ and every integer $k$,
$$\binom{m+n}{k}_q = \sum_{j}q^{(k-j)(m-j)}\binom{n}{k-j}_q\binom mj_q.$$

Lean: no statement in the project (not yet stated).

At $q = 1$ this is the identity of Vandermonde, $\binom{m+n}k = \sum_j\binom n{k-j}\binom mj$. The power of $q$ is the number of pairs formed by a one in the left part and a zero in the right part.

**Example P3.11.27.** For $m = 2$, $n = 3$, $k = 2$ the three terms are $j = 0$: $q^{4}\binom32_q = q^4(1+q+q^2)$; $j = 1$: $q\binom31_q\binom21_q = q(1 + q + q^2)(1 + q) = q + 2q^2 + 2q^3 + q^4$; $j = 2$: $1$. The sum is $1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6 = \binom52_q$.

**Example P3.11.28.** For $k = 1$ only $j = 0$ and $j = 1$ occur. The identity reads $[m+n]_q = q^{m}[n]_q + [m]_q$, which is $1 + q + \cdots + q^{m+n-1}$ split after $m$ terms.

Inversions are not the only statistic with the distribution of $\binom nk_q$. The major index of MacMahon sums the positions of the descents instead of counting pairs.

**Definition P3.11.29 (descents and major index).** A *descent* of a word $w = w_1 \cdots w_n$ is a position $i$ with $1 \le i \le n - 1$ and $w_i > w_{i+1}$. The *major index* $\operatorname{maj}(w)$ is the sum of the descents.

Lean: no statement in the project (not yet stated).

**Example P3.11.30.** The word $1010010$ has descents at the positions $1$, $3$ and $6$, so $\operatorname{maj}(1010010) = 10$, while $\operatorname{inv}(1010010) = 8$. The statistics differ on this word.

**Example P3.11.31.** The word $3121$ has descents at $1$ and $3$, so $\operatorname{maj}(3121) = 4$, and $\operatorname{inv}(3121) = 4$ as well. A sorted word has no descent and $\operatorname{maj} = 0$, and the decreasing word of $n$ distinct letters has all positions $1, \dots, n-1$ as descents, so $\operatorname{maj} = \binom n2 = \operatorname{inv}$.

The statistics differ on single words, so the claim of the next theorem is about whole classes: summed over all words with a given number of ones, the two give the same polynomial. For permutations the same claim is MacMahon's theorem $\sum_\pi q^{\operatorname{maj}(\pi)} = [n]_q!$, proved in Exercise 6.2-10 by inserting the largest letter; binary words need a different induction, because their letters repeat.

**Theorem P3.11.32 (MacMahon: the major index of binary words).** For $0 \le k \le n$,
$$\sum_{w} q^{\operatorname{maj}(w)} = \binom nk_q,$$
the sum over all words of length $n$ with $k$ ones and $n - k$ zeros. So $\operatorname{maj}$ and $\operatorname{inv}$ have the same distribution on this set.

Lean: no statement in the project (not yet stated).

### Proof

The $q$-binomial theorem is a sum over subsets, and a subset of $\{0, \dots, n-1\}$ is a binary word, so the only work is to compare the sum of the elements with the number of inversions.

*Proof of the $q$-binomial theorem.* Multiplying out the product, each factor $1 + q^i x$ contributes $1$ or $q^i x$, so
$$\prod_{i=0}^{n-1}(1 + q^i x) = \sum_{S \subseteq \{0, \dots, n-1\}} q^{\sigma(S)} x^{|S|}, \qquad \sigma(S) = \sum_{s \in S} s.$$
The coefficient of $x^k$ is therefore $\sum q^{\sigma(S)}$ over the sets $S$ with $k$ elements. Fix $k$. To a set $S$ with elements $s_1 < \cdots < s_k$ assign the word $w_S$ of length $n$ that has a one in position $p_j = s_j + 1$ for $j = 1, \dots, k$ and a zero elsewhere. This is a bijection between the $k$-element subsets and the words with $k$ ones. In $w_S$ the $j$th one has $n - p_j$ letters to its right, of which $k - j$ are ones, so it has $n - p_j - (k - j)$ zeros to its right and
$$\operatorname{inv}(w_S) = \sum_{j=1}^k (n - p_j - k + j) = kn - \sum_j p_j - k^2 + \binom{k+1}{2}.$$
Since $\sigma(S) = \sum_j (p_j - 1)$, solving for $\sum_j p_j$ gives
$$\sigma(S) = kn - k^2 + \binom{k+1}{2} - k - \operatorname{inv}(w_S) = \binom k2 + k(n-k) - \operatorname{inv}(w_S).$$
Next, reversal turns inversions into non-inversions. A pair of positions that carry different letters is either an inversion (a one before a zero) or not, and there are $k(n-k)$ such pairs, one for each one and each zero. Reversing the word exchanges the two cases for each pair. Hence $\operatorname{inv}$ of the reversed word is $k(n-k) - \operatorname{inv}(w)$, and reversal is a bijection of the words with $k$ ones. So
$$\sum_{S} q^{\sigma(S)} = q^{\binom k2}\sum_{w} q^{k(n-k) - \operatorname{inv}(w)} = q^{\binom k2}\sum_{w} q^{\operatorname{inv}(w^{\text{rev}})} = q^{\binom k2}\sum_{w'} q^{\operatorname{inv}(w')} = q^{\binom k2}\binom nk_q,$$
the last step by Theorem P3.11.7. $\square$

For the corollary no counting is needed.

*Proof of the corollary on an alternating sum.* Replace $x$ by $-x$ in the theorem to get $\prod_{i=0}^{n-1}(1 - q^i x) = \sum_k (-1)^k q^{\binom k2}\binom nk_q x^k$, and put $x = 1$. For $n \ge 1$ the factor with $i = 0$ is $1 - x = 0$, so the left side is $0$. $\square$

Both series forms follow from the $q$-Pascal rules, the first with the second rule and the second with the first, because each multiplies the series by one factor and shifts the index.

*Proof of the series forms.* For the first form let $H_n(x) = \prod_{i=0}^{n-1}(1 - q^i x)^{-1}$ and $H_n = \sum_k h_{n,k}x^k$. Each factor $1 - q^ix$ has the inverse $\sum_{j \ge 0}q^{ij}x^j$, a geometric series, so $H_n$ is a power series in $x$ whose coefficients are polynomials in $q$. Since $H_n(1 - q^{n-1}x) = H_{n-1}$ for $n \ge 2$, the coefficient of $x^k$ gives $h_{n,k} - q^{n-1}h_{n,k-1} = h_{n-1,k}$, that is
$$h_{n,k} = h_{n-1,k} + q^{n-1}h_{n,k-1} \qquad (n \ge 2,\ k \ge 1).$$
The polynomials $c_{n,k} = \binom{n+k-1}{k}_q$ satisfy the same recurrence, because by the second $q$-Pascal rule with upper index $n + k - 1$, $c_{n,k} = q^{n-1}\binom{n+k-2}{k-1}_q + \binom{n+k-2}{k}_q = q^{n-1}c_{n,k-1} + c_{n-1,k}$. Both families also agree at $k = 0$, where $h_{n,0} = 1 = \binom{n-1}{0}_q$, and at $n = 1$, where $H_1 = \sum x^k$ and $c_{1,k} = \binom kk_q = 1$. The recurrence determines $h_{n,k}$ from the entries with smaller $n$ or smaller $k$, so $h_{n,k} = c_{n,k}$.

For the second form let $V_k(x) = \sum_{m \ge 0}\binom mk_q x^m$. For $k = 0$ every coefficient is $1$, so $V_0 = 1/(1-x)$. For $k \ge 1$ the term $m = 0$ vanishes, and for $m \ge 1$ the first $q$-Pascal rule gives $\binom mk_q = \binom{m-1}{k-1}_q + q^k\binom{m-1}{k}_q$. Multiply by $x^m$ and sum over $m \ge 1$:
$$V_k = xV_{k-1} + q^k xV_k, \qquad\text{so}\qquad V_k = \frac{x}{1 - q^kx}V_{k-1}.$$
Induction on $k$ gives $V_k = x^k/\prod_{i=0}^{k}(1 - q^ix)$. $\square$

The proof of Euler's expansions compares the finite product with the infinite one modulo a power of $q$.

*Proof of Euler's expansions.* The definition gives $\binom nk_q = \prod_{i=1}^{k}\frac{1 - q^{n-k+i}}{1 - q^i}$. Each numerator is $1 - q^{n-k+i} \equiv 1 \pmod{q^{n-k+1}}$, because $n - k + i \ge n - k + 1$. The denominators are invertible in $\mathbb{Z}[[q]]$. So $\binom nk_q \equiv 1/\prod_{i=1}^k(1 - q^i) \pmod{q^{n-k+1}}$, which is the first claim, for coefficients of $q^m$ with $m \le n - k$.

For the second claim let $e_{k,n} = \sum q^{\sigma(S)}$ over the $k$-element subsets of $\{0, \dots, n-1\}$. By the proof of the $q$-binomial theorem, $e_{k,n} = q^{\binom k2}\binom nk_q$. A $k$-element set of nonnegative integers that is not contained in $\{0, \dots, n-1\}$ has a largest element at least $n$, so its sum is at least $n$. Hence $E_k \equiv e_{k,n} \pmod{q^n}$. Combined with the first claim, $E_k \equiv q^{\binom k2}/\prod_{i=1}^k(1-q^i) \pmod{q^{n-k+1}}$ for every $n$. The difference of the two sides of the claim is divisible by arbitrarily high powers of $q$, so it is $0$. $\square$

The $q$-Vandermonde identity is the inversion theorem applied to a word cut in two.

*Proof of the $q$-Vandermonde identity.* For $k < 0$ or $k > m + n$ both sides are $0$. Let $0 \le k \le m + n$ and let $w = uv$ be a word with $k$ ones, $u$ of length $n$ and $v$ of length $m$. Let $v$ contain $j$ ones, so that $u$ contains $k - j$ ones and $v$ contains $m - j$ zeros. A pair of positions inside $u$ is an inversion of $w$ exactly when it is one of $u$, and the same holds in $v$. A pair with the first position in $u$ and the second in $v$ is an inversion exactly when it is a one in $u$ followed by a zero in $v$, and there are $(k-j)(m-j)$ such pairs, whatever the arrangement of $u$ and $v$. Hence $\operatorname{inv}(w) = \operatorname{inv}(u) + \operatorname{inv}(v) + (k-j)(m-j)$. For fixed $j$ the pairs $(u, v)$ range over all words $u$ of length $n$ with $k-j$ ones and all words $v$ of length $m$ with $j$ ones. By the inversion theorem the words of $w$ with this $j$ contribute $q^{(k-j)(m-j)}\binom n{k-j}_q\binom mj_q$, the two factors being the sums of $q^{\operatorname{inv}}$ over the choices of $u$ and of $v$. Summing over $j$ gives the sum over all words $w$ with $k$ ones, which is $\binom{m+n}k_q$ by the inversion theorem. $\square$

The proof of MacMahon's theorem has the same form as the proof of the inversion theorem, with one complication: appending a letter changes the major index by an amount that depends on the previous letter, so the induction has to follow the words that end in a one.

*Proof of MacMahon's theorem.* Let $M_{n,k} = \sum q^{\operatorname{maj}(w)}$ over the words of length $n$ with $k$ ones, with $M_{n,k} = 0$ unless $0 \le k \le n$, and let $N_{n,k}$ be the same sum over those words that end in $1$. Then $M_{0,0} = 1$, $M_{1,0} = M_{1,1} = 1$, and these equal $\binom nk_q$.

Let $n \ge 2$. Appending a letter $a$ to a word $u$ of length $n-1$ adds at most one descent, at the position $n-1$, and it does so exactly when $u$ ends in $1$ and $a = 0$. Words ending in $1$ are $u1$ with $u$ arbitrary of length $n - 1$ with $k - 1$ ones, and $\operatorname{maj}(u1) = \operatorname{maj}(u)$, so $N_{n,k} = M_{n-1,k-1}$. Words ending in $0$ are $u0$ with $k$ ones in $u$, and $\operatorname{maj}(u0) = \operatorname{maj}(u) + (n-1)$ if $u$ ends in $1$, and $\operatorname{maj}(u)$ otherwise. So the sum over the words ending in $0$ is $M_{n-1,k} + (q^{n-1} - 1)N_{n-1,k}$. Together,
$$M_{n,k} = M_{n-1,k-1} + M_{n-1,k} + (q^{n-1} - 1)M_{n-2,k-1}\qquad (n \ge 2).$$
Assume $M_{n',k'} = \binom{n'}{k'}_q$ for all $n' < n$ and all $k'$. The right side is then
$$\binom{n-1}{k-1}_q + \binom{n-1}{k}_q + (q^{n-1} - 1)\binom{n-2}{k-1}_q.$$
Now $(q^{n-1} - 1)\binom{n-2}{k-1}_q = (q^k - 1)\binom{n-1}{k}_q$. For $1 \le k \le n - 1$ this holds because $\binom{n-1}{k}_q = \frac{[n-1]_q}{[k]_q}\binom{n-2}{k-1}_q$, and $q^k - 1 = (q-1)[k]_q$, $q^{n-1} - 1 = (q-1)[n-1]_q$. For $k \le 0$ both sides vanish, since $q^0 - 1 = 0$ and $\binom{n-2}{k-1}_q = 0$, and for $k \ge n$ both binomial coefficients are $0$. With this, the right side is $\binom{n-1}{k-1}_q + q^k\binom{n-1}{k}_q$, which is $\binom nk_q$ by the first $q$-Pascal rule. $\square$

### Examples

**Example P3.11.33 (the two statistics on four letters).** The six words with two ones and two zeros have these statistics.

| word | 0011 | 0101 | 0110 | 1001 | 1010 | 1100 |
|---|---|---|---|---|---|---|
| descents | none | 2 | 3 | 1 | 1, 3 | 2 |
| $\operatorname{maj}$ | 0 | 2 | 3 | 1 | 4 | 2 |
| $\operatorname{inv}$ | 0 | 1 | 2 | 2 | 3 | 4 |

Both rows of values are the multiset $\{0, 1, 2, 2, 3, 4\}$, the exponents of $\binom42_q = 1 + q + 2q^2 + q^3 + q^4$, although the words that realize each value differ: the word $0101$ has $\operatorname{inv} = 1$ and $\operatorname{maj} = 2$, and $1001$ has $\operatorname{inv} = 2$ and $\operatorname{maj} = 1$.

**Example P3.11.34 (the recurrence for the major index).** For $n = 3$ and $k = 1$ the recurrence reads $M_{3,1} = M_{2,0} + M_{2,1} + (q^2 - 1)M_{1,0} = 1 + (1 + q) + (q^2 - 1) = 1 + q + q^2$. The three words $001$, $010$, $100$ have $\operatorname{maj} = 0, 2, 1$, and the sum of $q^{\operatorname{maj}}$ is $1 + q^2 + q$, as predicted. The term $q^2 - 1$ comes from the one word $u = 01$ that ends in $1$: appending $0$ creates a descent at position $2$ and turns the weight $q^0$ of $u$ into the weight $q^2$ of $010$, and this is the only word where the descent appears.

**Example P3.11.35 (a q-Vandermonde term).** The term $j = 1$ of Example P3.11.27 counts the words $w = uv$ with $|u| = 3$, $|v| = 2$, two ones in all and one of them in $v$. Take $u = 010$ and $v = 10$: then $\operatorname{inv}(u) = 1$, $\operatorname{inv}(v) = 1$, and the cross pairs are the one of $u$ against the zero of $v$, so $(k-j)(m-j) = 1$. The word $01010$ has $1 + 1 + 1 = 3$ inversions, which can be checked directly: the ones at positions $2$ and $4$ have $2$ and $1$ zeros to their right.

### Exercises

1. [10] Expand $\prod_{i=0}^{3}(1 + q^i x)$ by multiplying out and compare the coefficient of $x^2$ with $q\binom42_q$.
2. [M15] Prove $\binom{n+1}{k+1}_q = \sum_{m=k}^{n} q^{m-k}\binom mk_q$ for $0 \le k \le n$, and check it for $n = 3$, $k = 1$.
3. [M20] Prove $\prod_{i=1}^{n}(1 + q^i) = \sum_k q^{\binom{k+1}{2}}\binom nk_q$ and use it to find the number of partitions of $5$ into distinct parts, none exceeding $3$, from the product with $n = 3$.
4. [M22] Prove $\sum_{j}q^{j^2}\binom nj_q^2 = \binom{2n}{n}_q$ from the $q$-Vandermonde identity, and check $n = 2$.
5. [M24] Compare the coefficients of $x^k$ in $\prod_{i=0}^{m+n-1}(1 + q^ix) = \prod_{i=0}^{n-1}(1+q^ix)\cdot\prod_{i=0}^{m-1}(1 + q^i\cdot q^nx)$ to obtain $\binom{m+n}{k}_q = \sum_j q^{j(n-k+j)}\binom{n}{k-j}_q\binom mj_q$, and show that this is the identity of the section after $j \to k - j$ and an exchange of $m$ and $n$.
6. [M24] Prove that $\prod_{i \ge 0}(1 - q^ix)^{-1}$ has the coefficient $\dfrac{1}{(1-q)(1-q^2)\cdots(1-q^k)}$ at $x^k$, in the sense of Euler's expansions, and check the coefficient of $x^2q^4$.
7. [M28] Let $0 \le d \le k \le n$. Prove that the sum of $q^{\operatorname{maj}(w)}$ over the binary words $w$ of length $n$ with $k$ ones and exactly $d$ descents is $q^{d^2}\binom kd_q\binom{n-k}d_q$. (Cut the word just after each descent into $d + 1$ blocks of the form $0^a1^b$, and read the descents as two sets of partial sums.) Sum over $d$ and use the $q$-Vandermonde identity to obtain a second proof of MacMahon's theorem.
8. [M30] Prove Gauss's sum: $\sum_k (-1)^k\binom nk_q$ is $0$ for odd $n$ and $\prod_{i=1}^{n/2}(1 - q^{2i-1})$ for even $n$. Check $n = 4$. (Hint: let $f_n(x) = \sum_k\binom nk_qx^k$ and show $f_{n+1}(x) = (1+x)f_n(x) - x(1-q^n)f_{n-1}(x)$.)

### Lean

Mathlib has no $q$-binomial coefficient. The Lean project proves the $q$-binomial theorem as the exercise `TAOCP.S1_2_6.Ex58.solved`, with the coefficient `TAOCP.S1_2_6.Ex58.qbinom` defined as a product of quotients of complex numbers, and the $q$-Pascal rule `TAOCP.S1_2_6.Ex58.qbinom_succ_succ` as the step of its induction; so it follows the proof of Theorem P2.7.73, not the counting proof here. The series forms, Euler's expansions, the $q$-Vandermonde identity and the theorem on the major index are not stated. The theorem at $q = 1$ is in Mathlib as the binomial theorem and the identity of Vandermonde (`Nat.add_choose_eq`), and for the factors $1 + q^i x$ a Lean proof would start from the product over `Finset.range n` and the expansion by `Finset.prod_one_add`, whose sum over subsets is the first line of the proof above.

### Notes and history

The finite $q$-binomial theorem with these coefficients is due to Gauss. The infinite products and the two expansions of Euler belong to Euler's study of partitions in the eighteenth century, and the identity $\prod_{i \ge 1}(1+q^i) = \sum_k q^{\binom{k+1}2}/((1-q)\cdots(1-q^k))$ is the form in which the generating function of the partitions into distinct parts is usually written. The major index is due to MacMahon (1913), who proved that it has the distribution of the inversions on permutations, the statement of Exercise 6.2-10; Foata (1968) found a bijection that carries one statistic to the other on words. The proof above avoids the bijection and follows a recurrence, in the manner of the proof of the theorem on the inversions of words, and Exercise 7 gives a second proof that refines the count by the number of descents. The same equality of distributions holds on the words of any multiset, with the $q$-multinomial coefficient of Section 11.1 on the right.

The two proofs of the $q$-binomial theorem, the induction of P2 Section 7.4 and the counting proof above, show two ways to read the same identity. The first uses only the $q$-Pascal rules. The second shows that the factor $q^{\binom k2}$ is the smallest sum of $k$ distinct nonnegative integers, and that the polynomial $\binom nk_q$ records the excess of the sum over this minimum, or equivalently over the maximum, through the number of inversions.
