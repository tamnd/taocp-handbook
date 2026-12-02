---
title: Partition identities
follows: "7.2.1.4"
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Partition identities

### Statement

Two different restrictions on the parts of a partition can give the same count for every $n$. Such a coincidence is worth a proof for two reasons: the series proof is a short computation with the products of Section 7.2, and the proof by a bijection says what the coincidence is.

**Definition P3.7.71 (restricted partitions).** A partition is *odd* if all its parts are odd, and *distinct* if no part occurs twice. For an integer $m \ge 2$ a partition is *$m$-regular* if no part is divisible by $m$, and *$m$-limited* if no part occurs $m$ or more times. Let $O(n)$ and $D(n)$ be the numbers of odd and of distinct partitions of $n$.

Lean: `Nat.Partition.odds` and `Nat.Partition.distincts` for the two sets (defined in Mathlib); `Nat.Partition.restricted` and `Nat.Partition.countRestricted` for the other two.

**Example P3.7.72.** The partitions of $7$ into distinct parts are $7$, $61$, $52$, $43$, $421$, and those into odd parts are $7$, $511$, $331$, $31111$, $1111111$, so $D(7) = O(7) = 5$.

**Example P3.7.73.** For $m = 2$ the two new notions are the odd partitions and the distinct partitions, so the definition generalises the pair of Euler's theorem below. For $m = 3$ and $n = 6$, the $3$-regular partitions are $51$, $42$, $411$, $222$, $2211$, $21111$, $111111$, and the $3$-limited ones are $6$, $51$, $42$, $411$, $33$, $321$, $2211$, seven each.

**Theorem P3.7.74 (Euler).** For every $n \ge 0$, $O(n) = D(n)$.

Lean: `Nat.Partition.card_odds_eq_card_distincts` (proved in Mathlib).

**Example P3.7.75.** For $n = 4$ the odd partitions are $31$ and $1111$, and the distinct ones are $4$ and $31$, two each. For $n = 9$ there are eight of each kind: the odd ones are $9$, $711$, $531$, $51111$, $333$, $33111$, $3111111$, $1^9$, and the distinct ones are $9$, $81$, $72$, $63$, $54$, $621$, $531$, $432$.

**Theorem P3.7.76 (Glaisher).** For every $m \ge 2$ and every $n \ge 0$, the number of $m$-regular partitions of $n$ equals the number of $m$-limited partitions of $n$. The common series is $\prod_{k \ge 1}\dfrac{1 - z^{mk}}{1 - z^k}$.

Lean: `Nat.Partition.card_restricted_eq_card_countRestricted` (proved in Mathlib).

**Example P3.7.77.** For $m = 2$ the series is $\prod(1 - z^{2k})/(1 - z^k) = \prod(1 + z^k)$, the series of the distinct partitions. For $m = 3$ the series begins $1 + z + 2z^2 + 2z^3 + 4z^4 + 5z^5 + 7z^6 + \cdots$.

Self-conjugate partitions give a third family with the same count. The count is read off the diagonal hooks of the Ferrers diagram.

**Theorem P3.7.78 (self-conjugate partitions).** The number of self-conjugate partitions of $n$ equals the number of partitions of $n$ into distinct odd parts. Both have the series
$$\sum_{k \ge 0}\frac{z^{k^2}}{(1 - z^2)(1 - z^4)\cdots(1 - z^{2k})} = \prod_{k \ge 1}(1 + z^{2k-1}).$$

Lean: no statement in the project (not yet stated).

**Example P3.7.79.** The self-conjugate partitions of $10$ are $(5,2,1,1,1)$ and $(4,3,2,1)$, and the partitions of $10$ into distinct odd parts are $91$ and $73$, two each. The diagonal hooks of $(4,3,2,1)$ have lengths $7$ and $3$.

**Example P3.7.80.** The self-conjugate partitions of $9$ are $(5,1,1,1,1)$ and $(3,3,3)$, and the distinct odd partitions of $9$ are $9$ and $531$. For $n = 7$ the one self-conjugate partition is $(4,1,1,1)$, and the one distinct odd partition is $7$.

The pentagonal theorem also says something about the distinct partitions themselves.

**Corollary P3.7.81 (even and odd distinct partitions).** Let $D_0(n)$ and $D_1(n)$ be the numbers of distinct partitions of $n$ with an even and with an odd number of parts. Then $D_0(n) - D_1(n)$ is $(-1)^k$ if $n = k(3k \pm 1)/2$ for some $k \ge 0$, and $0$ otherwise.

Lean: no statement in the project (not yet stated).

**Example P3.7.82.** For $n = 7 = 2(3\cdot 2 + 1)/2$ with $k = 2$ the difference is $+1$: the distinct partitions $61, 52, 43$ have two parts and $7$, $421$ have one and three, so $D_0 = 3$ and $D_1 = 2$.

**Example P3.7.83.** For $n = 12$ and $k = 3$ the difference is $-1$, and indeed $D_0(12) = 7$ and $D_1(12) = 8$. For $n = 15 = 3(3\cdot 3 + 1)/2$ the difference is again $-1$, with $D_0(15) = 13$ and $D_1(15) = 14$.

The last family is symmetric polynomials. The multiplicities $m_j$ of a partition occur in the monomials of the complete symmetric sums, and these link the Stirling numbers to the partitions of Section 7.2.

**Definition P3.7.84 (symmetric sums).** For variables $x_1, \dots, x_r$ let $h_n(x_1, \dots, x_r)$ be the sum of all monomials of degree $n$ in them, $e_k(x_1, \dots, x_r)$ the sum of the products of $k$ distinct variables, and $P_i = x_1^i + \dots + x_r^i$ the power sums. Set $h_0 = e_0 = 1$, and $h_n = 0$ for $n < 0$.

Lean: `TAOCP.S1_2_9.hh` and `TAOCP.S1_2_9.powSum` (defined in the project); `MvPolynomial.esymm` for $e_k$ (in Mathlib).

**Example P3.7.85.** $h_2(x, y) = x^2 + xy + y^2$, $e_2(x, y, z) = xy + xz + yz$, and $P_3(x, y) = x^3 + y^3$.

**Example P3.7.86.** With all variables equal to $1$ and $r$ of them, $h_n$ counts the monomials, which is $\binom{n + r - 1}{n}$, and $e_k = \binom rk$. For $r = 3$: $h_2 = 6$, $e_2 = 3$, $P_i = 3$.

**Theorem P3.7.87 (series of the symmetric sums).** Let $H(z) = \sum_n h_n z^n$ and $E(z) = \sum_k e_k z^k$ with $r$ variables. Then
$$H(z) = \prod_{i=1}^{r}\frac{1}{1 - x_i z},\qquad E(z) = \prod_{i=1}^{r}(1 + x_i z),\qquad H(z)E(-z) = 1,$$
and for $n \ge 1$ (Newton's identity) $n\,h_n = \sum_{i=1}^{n}P_i\,h_{n-i}$.

Lean: `TAOCP.S1_2_9.eq33`, `TAOCP.S1_2_9.eq36` and `TAOCP.S1_2_9.eq39` in the project for the first and the Newton identity; the two relations between $e$ and power sums are `MvPolynomial.NewtonIdentities.psum_eq_mul_esymm_sub_sum` and `MvPolynomial.NewtonIdentities.mul_esymm_eq_sum` (Mathlib).

**Example P3.7.88.** For $x = (1, 2, 3)$ the power sums are $P_1, P_2, P_3 = 6, 14, 36$, and Newton's identity gives $h_1 = 6$, $2h_2 = 6\cdot 6 + 14 = 50$, so $h_2 = 25$, and $3h_3 = 6\cdot 25 + 14\cdot 6 + 36 = 270$, so $h_3 = 90$.

**Example P3.7.89.** For $x = (1, 1)$, $H(z) = (1 - z)^{-2}$ and $h_n = n + 1$. Newton's identity at $n = 2$ reads $2h_2 = P_1h_1 + P_2h_0 = 2\cdot 2 + 2 = 6$, so $h_2 = 3$.

**Theorem P3.7.90 (Stirling numbers as symmetric sums).** For $0 \le m \le n$,
$${n \brace m} = h_{n-m}(1, 2, \dots, m).$$
For the unsigned Stirling numbers of the first kind $\bigl[{n \atop j}\bigr]$, defined by $x(x+1)\cdots(x+n-1) = \sum_j \bigl[{n \atop j}\bigr]\,x^j$, one has $e_k(1, 2, \dots, m) = \bigl[{m+1 \atop m+1-k}\bigr]$.

Lean: no statement in the project (not yet stated); the Stirling numbers are `Nat.stirlingSecond` and `Nat.stirlingFirst` in Mathlib.

**Example P3.7.91.** $h_n(1, 2, 3)$ for $n = 0, 1, 2, 3, 4$ is $1, 6, 25, 90, 301$, and ${n+3 \brace 3}$ for the same $n$ is $1, 6, 25, 90, 301$.

**Example P3.7.92.** $e_k(1, 2, 3)$ for $k = 0, \dots, 3$ is $1, 6, 11, 6$, and $\bigl[{4 \atop 4-k}\bigr]$ is $\bigl[{4 \atop 4}\bigr], \bigl[{4 \atop 3}\bigr], \bigl[{4 \atop 2}\bigr], \bigl[{4 \atop 1}\bigr] = 1, 6, 11, 6$.

### Proof

*Proof.* The first proof multiplies series. By Theorem P3.7.38, $\sum O(n)z^n = \prod_{k \ge 1}(1 - z^{2k-1})^{-1}$ and $\sum D(n) z^n = \prod_{k \ge 1}(1 + z^k)$. Since $1 + z^k = (1 - z^{2k})/(1 - z^k)$, Lemma P3.7.35 gives $\prod_{k \ge 1}(1 + z^k) = \prod_{k \ge 1}(1 - z^{2k})\cdot\prod_{k \ge 1}(1 - z^k)^{-1}$. In the second product split $k$ into even and odd: $\prod_{k}(1 - z^k)^{-1} = \prod_{k}(1 - z^{2k})^{-1}\cdot\prod_{k}(1 - z^{2k-1})^{-1}$. The factors with even $k$ cancel the first product, and what is left is $\prod_k (1 - z^{2k-1})^{-1}$. $\square$

The bijection behind the series is also short, and it says where the equality comes from.

*Proof.* Let $\lambda$ be an odd partition of $n$ in which the odd number $j$ occurs $m_j$ times. Write $m_j$ in binary, $m_j = 2^{a_1} + \dots + 2^{a_s}$ with distinct $a_i$, and replace the $m_j$ copies of $j$ by the $s$ distinct numbers $2^{a_1}j, \dots, 2^{a_s}j$. The sum is unchanged, since $m_j j = \sum 2^{a_i}j$. The numbers produced from different odd $j$ are different, because $2^a j = 2^b j'$ with $j, j'$ odd forces $a = b$ and $j = j'$ (compare the highest power of $2$ dividing both sides). So the result is a distinct partition. Conversely every positive integer is uniquely $2^a j$ with $j$ odd, and a distinct partition lists, for each odd $j$, a set of exponents $a$; the sum $\sum 2^a$ over this set is a positive integer $m_j$ whose binary expansion is the set. So the number $j$ is taken $m_j$ times, and the two maps are inverse. $\square$

*Proof.* The idea is the one of the first proof of Euler's theorem: write both series as products and cancel. By Theorem P3.7.38 the $m$-regular partitions have the series $\prod_{k \not\equiv 0 \,(m)}(1 - z^k)^{-1}$. The $m$-limited partitions use each size $k$ at most $m - 1$ times, so the factor for the size $k$ is $1 + z^k + \dots + z^{(m-1)k} = (1 - z^{mk})/(1 - z^k)$, and their series is $\prod_{k \ge 1}(1 - z^{mk})/(1 - z^k)$. In the denominator $\prod_{k \ge 1}(1 - z^k)$ the factors with $m \mid k$ are exactly the factors $1 - z^{mk}$, $k \ge 1$, of the numerator, so by Lemma P3.7.35 they cancel, and what is left is $\prod_{m \nmid k}(1 - z^k)^{-1}$, the series of the $m$-regular partitions. $\square$

For the self-conjugate partitions both series are computed from the Durfee decomposition, and they agree term by term.

*Proof.* A partition $\lambda$ with Durfee square of side $k$ corresponds to the pair $(\alpha, \beta)$ of Section 7.2: $\alpha$ has at most $k$ parts and $\beta$ has parts at most $k$, and every such pair occurs once. The conjugate $\lambda'$ has the Durfee square of the same side and the pair $(\beta', \alpha')$. So $\lambda$ is self-conjugate if and only if $\beta = \alpha'$, and then the pair is determined by $\alpha$, an arbitrary partition with at most $k$ parts (its conjugate $\beta$ has parts at most $k$ as required). The sum is $n = k^2 + 2|\alpha|$, and by Theorem P3.7.44 the series of $\alpha$ in the variable $z^2$ is $\prod_{j \le k}(1 - z^{2j})^{-1}$. This gives the left side of the series.

For the distinct odd partitions with exactly $k$ parts, write the parts as $2a_i + 1$ with $a_1 > a_2 > \dots > a_k \ge 0$ and put $b_i = a_i - (k - i)$. Then $b_1 \ge b_2 \ge \dots \ge b_k \ge 0$ is an arbitrary partition with at most $k$ parts, and the sum of the parts is $2\sum a_i + k = 2\sum b_i + k(k-1) + k = 2|b| + k^2$. The series of these is again $z^{k^2}\prod_{j \le k}(1 - z^{2j})^{-1}$. Summing over $k$, the left side is the series of the distinct odd partitions. The right side, $\prod_k(1 + z^{2k-1})$, is the series of the distinct odd partitions by Theorem P3.7.38 with $A$ the odd numbers. $\square$

The corollary is the pentagonal theorem read in the signs of its proof.

*Proof.* In the proof of Theorem P3.7.53 the coefficient of $z^n$ in $\prod_k(1 - z^k)$ was shown to be the sum of $(-1)^j$ over the distinct partitions of $n$ with $j$ parts, which is $D_0(n) - D_1(n)$. The theorem says it is $(-1)^k$ when $n = k(3k - 1)/2$ for some integer $k$, positive or negative, and $0$ otherwise. For negative $k$, $k(3k-1)/2$ is $k'(3k'+1)/2$ with $k' = -k > 0$, and $(-1)^k = (-1)^{k'}$. $\square$

For the symmetric sums the series is a product of the series of the variables.

*Proof.* Expanding $1/(1 - x_iz) = \sum_{a \ge 0}x_i^az^a$ and multiplying the $r$ series, the coefficient of $z^n$ is the sum of all $x_1^{a_1}\cdots x_r^{a_r}$ with $\sum a_i = n$, which is $h_n$. Expanding $\prod(1 + x_iz)$, the coefficient of $z^k$ is the sum over the $k$-element subsets of $\{1, \dots, r\}$ of $\prod_{i \in S}x_i z$, which is $e_k z^k$. Then $H(z)E(-z) = \prod_i\frac{1 - x_iz}{1 - x_iz} = 1$.

For Newton's identity differentiate the logarithm of $H$ with respect to $z$: $\log H(z) = -\sum_i\log(1 - x_iz)$, so $H'(z)/H(z) = \sum_i\frac{x_i}{1 - x_iz} = \sum_{n \ge 1}P_n z^{n-1}$, because $\frac{x_i}{1 - x_iz} = \sum_{n \ge 1}x_i^nz^{n-1}$. Hence $H'(z) = H(z)\sum_{i \ge 1}P_iz^{i-1}$. The coefficient of $z^{n-1}$ on the left is $n h_n$ and on the right it is $\sum_{i=1}^{n}P_i h_{n-i}$. $\square$

The Stirling numbers are identified by their recurrence.

*Proof.* Let $T(n, m) = h_{n-m}(1, \dots, m)$ with the convention $h_j = 0$ for $j < 0$ and, for $m = 0$, $h_0() = 1$, $h_j() = 0$ for $j > 0$ (no variables). Sorting the monomials of degree $j$ in $x_1, \dots, x_m$ by whether $x_m$ occurs gives $h_j(x_1, \dots, x_m) = h_j(x_1, \dots, x_{m-1}) + x_mh_{j-1}(x_1, \dots, x_m)$, since the monomials containing $x_m$ are $x_m$ times a monomial of degree $j - 1$. Put $x_i = i$ and $j = n - m$ for $m \ge 1$: $T(n, m) = T(n-1, m-1) + m\,T(n-1, m)$, because $(n-1) - (m-1) = n - m$ and $(n - 1) - m = j - 1$. The Stirling numbers satisfy the same recurrence ${n \brace m} = {n-1 \brace m-1} + m{n-1 \brace m}$ for $n, m \ge 1$: in a partition of $\{1, \dots, n\}$ into $m$ blocks either $n$ is alone, leaving a partition of $n - 1$ elements into $m - 1$ blocks, or $n$ lies in a block with others, and removing it leaves a partition of $n - 1$ elements into $m$ blocks, with $m$ choices for the block to which it returns. Both families have $T(0, 0) = {0 \brace 0} = 1$, and $T(n, 0) = {n \brace 0} = 0$ for $n \ge 1$, and $T(0, m) = {0 \brace m} = 0$ for $m \ge 1$. By induction on $n$ the two families agree.

For the first kind, $x(x+1)\cdots(x + m) = x\prod_{i=1}^{m}(x + i)$, and expanding $\prod_{i=1}^{m}(x + i)$ means choosing from each factor either $x$ or $i$. The terms that choose $i$ from the factors of a set $S$ of $k$ indices and $x$ from the other $m - k$ give $\bigl(\prod_{i \in S}i\bigr)x^{m-k}$, and summing over $S$ gives $\prod_{i=1}^{m}(x + i) = \sum_k e_k(1, \dots, m)\,x^{m-k}$. So the coefficient of $x^{m+1-k}$ in $x(x+1)\cdots(x+m)$ is $e_k$, and by definition it is $\bigl[{m+1 \atop m+1-k}\bigr]$. $\square$

### Examples

**Example P3.7.93 (Euler's bijection at $n = 7$).** The odd partitions are mapped one by one. $7 \mapsto 7$. $5 + 1 + 1$: $5$ occurs once and $1$ twice, $2 = 10_2$, so the parts are $5$ and $2$, giving $52$. $3 + 3 + 1$: $3$ twice gives $6$, so $61$. $3 + 1 + 1 + 1 + 1$: $1$ four times is $100_2$, giving $4$, so $43$. $1^7$: $7 = 111_2$ gives $4 + 2 + 1$, so $421$. The five images $7, 52, 61, 43, 421$ are the five distinct partitions of $7$.

**Example P3.7.94 (Glaisher's identity at $m = 3$).** Map each $3$-regular partition of $6$ to a $3$-limited one by merging three equal parts into one part three times as large, as long as some part occurs three or more times. Then $51, 42, 411, 2211$ stay as they are, $222 \mapsto 6$, $21111 \mapsto 321$ (the four ones become $3 + 1$), and $111111 \mapsto 33$. The seven images are the seven $3$-limited partitions of $6$.

### Exercises

1. [10] List the eight partitions of $9$ into odd parts and the eight into distinct parts, and apply the binary map of the proof to each odd partition to check that its image is distinct.
2. [M22] Prove Glaisher's theorem by a bijection. From an $m$-regular partition, merge $m$ equal parts $k$ into one part $mk$, and repeat as long as some part occurs $m$ or more times. In the other direction, split a part $mk$ into $m$ parts $k$, and repeat as long as some part is divisible by $m$. Show that the first process ends with an $m$-limited partition, that the second ends with an $m$-regular one, and that they are inverse; check them on the partitions of $6$ with $m = 3$.
3. [M20] Use the corollary on even and odd distinct partitions to predict $D_0(n) - D_1(n)$ for $n = 7$, $12$, $15$ and $22$, and verify $n = 7$ and $n = 12$ by listing the partitions.
4. [M22] Find the self-conjugate partitions of $10$ and the distinct odd partitions of $10$, and match them by the diagonal hooks: for each self-conjugate $\lambda$ with Durfee side $k$, the $i$-th hook has length $2(\lambda_i - i) + 1$.
5. [M20] Prove that $h_n(1, 2) = 2^{n+1} - 1$ and that $h_n(\underbrace{1, \dots, 1}_{r}) = \binom{n + r - 1}{n}$.
6. [M20] Use Newton's identity to compute $h_1, h_2, h_3, h_4$ for $x = (1, 2, 3)$ from $P_i = 1 + 2^i + 3^i$ and compare with the values ${n+3 \brace 3}$ for $n = 1, \dots, 4$.
7. [M25] Prove that for $n \ge 1$, $\sum_{i=0}^{n}(-1)^ie_ih_{n-i} = 0$. Apply it to $x = (1, \dots, m)$ to obtain $\sum_i(-1)^i\bigl[{m+1 \atop m+1-i}\bigr]\,{n - i + m \brace m} = 0$, and check it for $m = 2$ and $n = 2$.
8. [M28] Prove that the series of the partitions of $n$ in which every part occurs at least twice is $\prod_{k \ge 1}\dfrac{1 + z^{3k}}{1 - z^{2k}}$. Hint: the factor for the size $k$ is $1 + z^{2k}/(1 - z^k)$, and $1 - z^k + z^{2k} = (1 + z^{3k})/(1 + z^k)$. Deduce that the number of such partitions of $n$ is the number of pairs of a partition of $n_1$ into distinct multiples of $3$ and a partition of $n_2$ into even parts with $n_1 + n_2 = n$, and check $n = 6$ by listing the four partitions $33$, $222$, $2211$, $1^6$.

### Lean

Mathlib has Euler's theorem (`Nat.Partition.card_odds_eq_card_distincts`) and Glaisher's theorem (`Nat.Partition.card_restricted_eq_card_countRestricted`) for every $m$, together with the Newton identities for multivariate polynomials and the Stirling numbers of both kinds. The project proves the series of the complete symmetric sums, the product $\prod(1 - x_iz)^{-1}$ and the Newton identity for them, as the equations of Section 1.2.9 of TAOCP. The binary bijection, the self-conjugate theorem and the identification of ${n \brace m}$ with $h_{n-m}(1, \dots, m)$ have no Lean statement yet.

### Notes and history

Euler proved the equality of the odd and the distinct partitions by the series argument above. The generalisation to every $m$ is due to J. W. L. Glaisher (1883). The binary correspondence is the standard bijection for Euler's theorem, and its general form for $m$ is the one of the second exercise.

The identification of ${n \brace m}$ with a symmetric sum closes the circle of the chapter: the sum $h_{n-m}(1, \dots, m)$ adds up monomials $1^{a_1}2^{a_2}\cdots m^{a_m}$ with $\sum a_i = n - m$, that is, one weight for each way of choosing multiplicities, which is the language of the partitions of Section 7.2. TAOCP Section 1.2.9 introduces the series $\prod(1 - x_iz)^{-1}$ in the same way.
