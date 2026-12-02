---
title: Inversions
follows: "5.1.1"
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1]
requires: [P3.1, P3.2, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Inversions

### Statement

A sorting method puts a permutation in order by repairing pairs of entries that are in the wrong order, so the number of such pairs measures how much work there is to do. This section counts the permutations of $n$ objects by that number, finds that the count factors into $n$ simple pieces, and shows that its parity is tied to the cycles of Section 6.1.

**Definition P3.6.25 (inversion).** Let $w = w_1 w_2 \cdots w_n$ be a permutation of $[n]$, written as a word. An *inversion* of $w$ is a pair of places $i < k$ with $w_i > w_k$. The number of inversions is $\operatorname{inv}(w)$.

Lean: `TAOCP.S5_1_1.inv` (proved in the Lean project, as the number of pairs of places $i < k$ with $\sigma(i) > \sigma(k)$ for $\sigma$ in `Equiv.Perm (Fin n)`).

**Example P3.6.26.** The word $3\,1\,4\,2$ has the inversions $(3,1)$, $(3,2)$ and $(4,2)$, so $\operatorname{inv} = 3$. The identity has no inversion, and the reversal $n\,(n-1)\cdots 1$ has all $\binom n2$ pairs.

**Example P3.6.27.** For $5\,3\,1\,4\,2$ the entry $5$ forms an inversion with each of the four entries after it, $3$ with two of them ($1$ and $2$), $1$ with none and $4$ with one ($2$), so $\operatorname{inv} = 4 + 2 + 0 + 1 = 7$.

Counting the inversions one pair at a time is slow. The count becomes simple when the inversions are grouped by the smaller entry of the pair.

**Definition P3.6.28 (the inversion table).** The *inversion table* of $w \in S_n$ is $b = (b_1, \dots, b_n)$, where $b_j$ is the number of entries to the left of $j$ in $w$ that are larger than $j$.

Lean: `TAOCP.S5_1_1.invTable` (proved in the Lean project, indexed by the values from $0$).

**Example P3.6.29.** For $w = 5\,3\,1\,4\,2$ the entries to the left of $1$ that are larger are $5, 3$, so $b_1 = 2$; to the left of $2$ they are $5, 3, 4$, so $b_2 = 3$; for $3$ it is $5$, so $b_3 = 1$; for $4$ it is $5$, so $b_4 = 1$; and $b_5 = 0$. The table is $(2, 3, 1, 1, 0)$, with sum $7 = \operatorname{inv}(w)$.

**Example P3.6.30.** The table of $3\,1\,4\,2$ is $(1, 2, 0, 0)$, with sum $3$. The table of the identity is $(0, \dots, 0)$, and the table of the reversal is $(n-1, n-2, \dots, 1, 0)$.

The number $b_j$ cannot exceed $n - j$, because only $n - j$ entries are larger than $j$. The first theorem says that this is the only restriction, and that the table loses no information.

**Theorem P3.6.31 (the inversion table).** The map $w \mapsto (b_1, \dots, b_n)$ is a bijection from $S_n$ onto the set of sequences with $0 \le b_j \le n - j$ for each $j$. Also $\operatorname{inv}(w) = b_1 + \cdots + b_n$.

Lean: `TAOCP.S5_1_1.invTableEquiv` and `TAOCP.S5_1_1.inv_eq_sum_invTable` (proved in the Lean project).

This turns the worst object of the section, a permutation, into the simplest one, a list of $n$ numbers chosen independently, the $j$th from $n - j + 1$ values. The product $\prod_j (n - j + 1) = n!$ already explains why there are $n!$ permutations.

**Example P3.6.32.** The table $(3, 0, 2, 1, 1, 0)$ with $n = 6$ is allowed, since $3 \le 5$, $0 \le 4$, $2 \le 3$, $1 \le 2$, $1 \le 1$ and $0 \le 0$. Build the word by inserting $6$, then $5$, down to $1$, each with $b_j$ entries to its left: $6$; then $5$ with $b_5 = 1$ gives $6\,5$; then $4$ with $b_4 = 1$ gives $6\,4\,5$; then $3$ with $b_3 = 2$ gives $6\,4\,3\,5$; then $2$ with $b_2 = 0$ gives $2\,6\,4\,3\,5$; then $1$ with $b_1 = 3$ gives $2\,6\,4\,1\,3\,5$. The table of this word is again $(3, 0, 2, 1, 1, 0)$.

**Example P3.6.33.** In the box of tables for $n = 3$, $b_1 \in \{0, 1, 2\}$, $b_2 \in \{0, 1\}$ and $b_3 = 0$, there are $3 \cdot 2 \cdot 1 = 6$ tables, and they belong to the six permutations of $[3]$: $(0,0,0) \leftrightarrow 123$, $(1,0,0) \leftrightarrow 213$, $(2,0,0) \leftrightarrow 231$, $(0,1,0) \leftrightarrow 132$, $(1,1,0) \leftrightarrow 312$ and $(2,1,0) \leftrightarrow 321$.

Now the sum over all permutations of $q^{\operatorname{inv}(w)}$ is a sum over the box, and the sum over a box of a product is a product of sums.

**Theorem P3.6.34 (the generating function of the inversions).** For $n \ge 0$,
$$\sum_{w \in S_n} q^{\operatorname{inv}(w)} = \prod_{i=1}^{n}\bigl(1 + q + \cdots + q^{i-1}\bigr) = [n]_q!,$$
the $q$-factorial. The mean of $\operatorname{inv}$ over $S_n$ is $n(n-1)/4$ and its variance is $n(n-1)(2n+5)/72$. Writing $I_n(k)$ for the number of permutations with $k$ inversions, $I_n(k) = I_n(\binom n2 - k)$, and for $1 \le k < n$
$$I_n(k) = I_n(k-1) + I_{n-1}(k).$$

Lean: `TAOCP.S5_1_1.genFun_eq_prod` and `TAOCP.S5_1_1.mean_inv` (proved in the Lean project); the variance is not stated.

The mean $n(n-1)/4$ is half of the number $\binom n2$ of pairs of places, as symmetry demands: reversing a word turns each inversion into a non-inversion. The variance grows like $n^3/36$, so the standard deviation is about $n^{3/2}/6$, small against the mean, which grows like $n^2/4$: for large $n$ almost every permutation has close to $n^2/4$ inversions.

**Example P3.6.35.** For $n = 4$ the product is $1 \cdot (1+q)(1+q+q^2)(1+q+q^2+q^3) = 1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$. So of the $24$ permutations, $1$ has no inversion, $3$ have one, $5$ have two, $6$ have three, and the counts fall back symmetrically.

**Example P3.6.36.** The table below gives $I_n(k)$ for $n \le 6$ and $k \le \binom n2$, built from the recurrence; the row sums are $n!$.

| $n$ | $I_n(0), I_n(1), \dots$ |
|---|---|
| $3$ | $1, 2, 2, 1$ |
| $4$ | $1, 3, 5, 6, 5, 3, 1$ |
| $5$ | $1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1$ |
| $6$ | $1, 5, 14, 29, 49, 71, 90, 101, 101, 90, 71, 49, 29, 14, 5, 1$ |

For $n = 10$ the mean is $22.5$ and the variance is $10 \cdot 9 \cdot 25/72 = 31.25$, so the number of inversions of a random permutation of ten objects lies within about $5.6$ of $22.5$ in the usual sense of a standard deviation.

The recurrence says that for $1 \le k < n$ the entry $k$ of row $n$ is the entry $k-1$ of the same row plus the entry $k$ of the row above, so those entries are running sums of the row above. In row $6$, $I_6(3) = I_6(2) + I_5(3) = 14 + 15 = 29$. From $k = n$ on the recurrence fails, because the term $I_{n-1}(k-n)$ of the proof below no longer vanishes.

The inversions also give a rule for a quantity of a quite different kind. A permutation is *even* if $\operatorname{inv}(w)$ is even and *odd* if it is odd, and the next theorem shows that the parity can be read off the cycles.

**Definition P3.6.37 (sign).** The *sign* of $w \in S_n$ is $\operatorname{sign}(w) = (-1)^{\operatorname{inv}(w)}$.

Lean: `Equiv.Perm.sign` (proved in Mathlib); its relation to the number of inversions is not stated.

**Example P3.6.38.** The word $3\,1\,4\,2$ has $\operatorname{inv} = 3$ and sign $-1$; the word $5\,3\,1\,4\,2$ has $\operatorname{inv} = 7$ and sign $-1$; the word $2\,1\,3$ has sign $-1$ and the identity has sign $+1$.

**Example P3.6.39.** The word $4\,6\,2\,5\,1\,3$ has $\operatorname{inv} = 10$ and sign $+1$. Its cycles are $(1\,4\,5)(2\,6\,3)$, with $c = 2$ and $n - c = 4$, an even number.

**Theorem P3.6.40 (the sign and the cycles).** For every $w \in S_n$,
$$\operatorname{sign}(w) = (-1)^{\,n - c(w)}.$$
Consequently a cycle of length $m$ contributes the factor $(-1)^{m-1}$, a permutation whose cycles all have odd length is even, and for $n \ge 2$ exactly $n!/2$ permutations of $[n]$ are even.

Lean: `Equiv.Perm.sign_of_cycleType` (proved in Mathlib, for its own definition of the sign) and `two_mul_card_alternatingGroup` (proved in Mathlib, $2\,|A_n| = n!$); the identification of the sign with $(-1)^{\operatorname{inv}}$ is not stated.

The proof compares how the two quantities change when two entries of the word are swapped: both change parity every time, so their sum stays even, and the sum is even for the identity.

**Example P3.6.41.** The word $2\,3\,1$ is a $3$-cycle, so $\operatorname{sign} = (-1)^{3-1} = +1$, and indeed $\operatorname{inv} = 2$. The word $2\,1\,4\,3$ has two $2$-cycles, so $c = 2$ and $\operatorname{sign} = (-1)^{4-2} = +1$, and indeed $\operatorname{inv} = 2$.

**Example P3.6.42.** For $n = 3$ the permutations with an even number of inversions are $123$, $231$ and $312$ ($0$, $2$ and $2$ inversions), which are the identity and the two $3$-cycles, $3 = 3!/2$ of them; the odd ones are the three transpositions.

### Proof

Theorem (the inversion table). The idea is that the table records how each entry was inserted when the word is built from the largest entry down. For $j \in [n]$ let $w^{(j)}$ be the word obtained from $w$ by deleting every entry smaller than $j$. It is a permutation of $\{j, \dots, n\}$, and $w^{(n)} = n$, $w^{(1)} = w$. The entries to the left of $j$ in $w^{(j)}$ are exactly the entries of $w$ to the left of $j$ that are larger than $j$, so there are $b_j$ of them. Hence $w^{(j)}$ is obtained from $w^{(j+1)}$ by inserting $j$ with exactly $b_j$ entries on its left. The word $w^{(j+1)}$ has $n - j$ entries, so the insertion is possible exactly when $0 \le b_j \le n - j$, which proves the bound. Given a sequence $b$ with $0 \le b_j \le n - j$, build $w^{(n)}, w^{(n-1)}, \dots, w^{(1)}$ by inserting $j$ into $w^{(j+1)}$ with $b_j$ entries on its left, which can be done in exactly one way. The inserted entry $j$ is smaller than all the entries present, so it does not change the number of larger entries to the left of any $i > j$. Hence the table of the final word is $b$, and every word with the table $b$ is built in this way, since the construction was forced at each step. So the map is a bijection onto the box. For the sum, an inversion is a pair of entries $c$ before $a$ with $c > a$. Attach it to the smaller entry $a$. The inversions attached to $a$ are the entries larger than $a$ to its left, and there are $b_a$ of them. Adding over $a$ gives $\operatorname{inv}(w) = \sum_a b_a$. $\square$

Theorem (the generating function). By the previous theorem, $\sum_w q^{\operatorname{inv}(w)} = \sum_{b} q^{b_1 + \cdots + b_n}$ over the box, and a sum over a box of a product of powers is the product of the sums of the factors: $\prod_{j=1}^{n}\sum_{b=0}^{n-j} q^b$. Setting $i = n - j + 1$ gives the product $\prod_{i=1}^n (1 + \cdots + q^{i-1})$. For the mean and the variance, let $G = \prod g_i$ with $g_i(q) = 1 + \cdots + q^{i-1}$, and define for a polynomial $P$ with $P(1) > 0$ the mean $m(P) = P'(1)/P(1)$ and the variance $v(P) = P''(1)/P(1) + m(P) - m(P)^2$. The logarithmic derivative turns the product into a sum: $G'/G = \sum_i g_i'/g_i$, and $(G'/G)' = \sum_i (g_i'/g_i)'$. Since $G''/G = (G'/G)' + (G'/G)^2$, the variance is $v(G) = (G'/G)'(1) + (G'/G)(1)$, and the same holds for each $g_i$. Therefore $m(G) = \sum_i m(g_i)$ and $v(G) = \sum_i v(g_i)$. The factor $g_i$ has $g_i(1) = i$, $g_i'(1) = \sum_{k<i}k = i(i-1)/2$ and $g_i''(1) = \sum_{k<i}k(k-1) = (i-2)(i-1)i/3$. So $m(g_i) = (i-1)/2$ and $v(g_i) = \frac{(i-1)(i-2)}{3} + \frac{i-1}{2} - \frac{(i-1)^2}{4} = \frac{(i-1)(i+1)}{12}$. Adding, $m(G) = \sum_{i=1}^n \frac{i-1}{2} = \frac{n(n-1)}{4}$ and $v(G) = \frac1{12}\sum_{i=1}^n (i^2 - 1) = \frac1{12}\Bigl(\frac{n(n+1)(2n+1)}{6} - n\Bigr) = \frac{n(2n^2 + 3n - 5)}{72} = \frac{n(n-1)(2n+5)}{72}$. The symmetry $I_n(k) = I_n(\binom n2 - k)$ holds because reversing a word turns each of the $\binom n2$ pairs of places from an inversion into a non-inversion and conversely. For the recurrence, $(1 - q)G_n = (1 - q^n)G_{n-1}$ where $G_n = [n]_q!$, because $1 + \cdots + q^{n-1} = (1 - q^n)/(1-q)$. Comparing the coefficients of $q^k$ gives $I_n(k) - I_n(k-1) = I_{n-1}(k) - I_{n-1}(k - n)$, and for $k < n$ the last term is zero. $\square$

Theorem (the sign and the cycles). The idea is to show that $\operatorname{inv}(w) + (n - c(w))$ is even for the identity and keeps its parity when two entries of a word are swapped, and that every permutation is reached from the identity by swaps. First the effect on $\operatorname{inv}$. Let $w'$ be $w$ with the entries $a = w_i$ and $b = w_j$ swapped, $i < j$. Take a place $k$ outside $[i, j]$, holding $x$. The two pairs that join $k$ to $i$ and to $j$ compare $x$ with $a$ and with $b$, from the same side, both before and after the swap; the swap only exchanges which of the two pairs makes which comparison, so together they count the same number of inversions as before. Pairs that avoid both $i$ and $j$ do not change at all. Consider a place $k$ with $i < k < j$ and let $x = w_k$. The pairs $(i,k)$ and $(k,j)$ contribute $[a > x] + [x > b]$ before the swap and $[b > x] + [x > a]$ after it. If $x$ is smaller than both $a$ and $b$ the two values are $1 + 0$ and $1 + 0$, if $x$ is larger than both they are $0 + 1$ and $0 + 1$, and in both cases nothing changes. If $a < x < b$ they are $0$ before and $2$ after, and if $b < x < a$ they are $2$ before and $0$ after, a change of $\pm 2$. The pair $(i,j)$ changes by $\pm 1$. So $\operatorname{inv}$ changes by an odd number. By the theorem on multiplying by a transposition, $c$ changes by $\pm 1$. Hence $\operatorname{inv}(w) + n - c(w)$ changes by an even number, and its parity is unchanged. For the identity, $\operatorname{inv} = 0$ and $c = n$, so the quantity is $0$. Every word $w$ can be brought to the identity by at most $n - 1$ swaps: put the entry $1$ into the place $1$ by swapping, then $2$ into the place $2$, and so on. Undoing these swaps in reverse order, which are again swaps, leads from the identity to $w$. So $\operatorname{inv}(w) + n - c(w)$ is even for every $w$, that is $(-1)^{\operatorname{inv}(w)} = (-1)^{n - c(w)}$. For the consequences, $n - c(w) = \sum_{\text{cycles}}(m - 1)$ where $m$ runs over the lengths of the cycles, because the lengths add up to $n$. So a cycle of length $m$ contributes the factor $(-1)^{m-1}$, and if every $m$ is odd every exponent is even and the permutation is even. For the count, put $q = -1$ in the generating function: for $n \ge 2$ the factor $1 + q$ vanishes, so $\sum_w (-1)^{\operatorname{inv}(w)} = 0$ and as many permutations are even as odd; the two numbers add up to $n!$. $\square$

### Examples

**Example P3.6.43 (the sign of a long cycle).** The permutation $\pi = 2\,3\,4\,5\,1$, a $5$-cycle, has $\operatorname{inv} = 4$ (each of $2, 3, 4, 5$ is followed by the smaller entry $1$), so it is even, and the theorem gives $(-1)^{5-1} = +1$ as well. The permutation $2\,3\,4\,1$, a $4$-cycle, has $\operatorname{inv} = 3$ and the sign $(-1)^{4-1} = -1$. In general the rotation $2\,3 \cdots n\,1$ has $n - 1$ inversions, all with the last entry, in agreement with $(-1)^{n-1}$.

**Example P3.6.44 (the signed sum over all permutations by cycles).** Put $\operatorname{sign}(w) = (-1)^{n - c(w)}$ and use the cycle polynomial of Section 6.1: $\sum_w \operatorname{sign}(w)\,u^{c(w)} = (-1)^n\sum_w (-u)^{c(w)} = (-1)^n(-u)(-u+1)\cdots(-u+n-1) = u(u-1)\cdots(u-n+1)$. So the sign-weighted count of permutations by cycles is the falling factorial of $u$. For $n = 3$, $u(u-1)(u-2) = u^3 - 3u^2 + 2u$: the identity gives $+u^3$, the three transpositions give $-3u^2$, and the two $3$-cycles give $+2u$.

### Exercises

Exercises 1 and 2 are practice with the inversion table. Exercises 3 and 4 are short proofs from the definition and from the table, and Exercises 5 and 8 find recurrences for the counts by taking apart the table and the word. Exercise 6 is the best test of the proof of the theorem on the sign: it asks for the rule for the sign of a product. Exercise 7 shows that the number of inversions is the exact cost of the simplest sorting by neighbours. Exercises 9 and 10 lead furthest: a second statistic, the major index, turns out to have the same generating function as the inversions, and Exercise 10 proves it by inserting the largest entry, as the inversion table does.

1. [10] Find the inversion table and the number of inversions of $5\,1\,6\,3\,2\,4$, and check that the entries of the table add up to the number of inversions.
2. [10] Which permutation has the inversion table $(2, 4, 0, 1, 0, 0)$?
3. [M20] Prove that a permutation and its inverse have the same number of inversions, directly from the definition.
4. [M22] Show that the number of permutations of $[n]$ with exactly one inversion is $n - 1$, and with exactly two inversions it is $(n-2)(n+1)/2$ for $n \ge 2$. Use the inversion table.
5. [M20] Delete the entry $1$ from $w \in S_n$ and look at $b_1$. Prove from the inversion table, without the generating function, that $I_n(k) = \sum_{j=0}^{n-1} I_{n-1}(k-j)$ for $n \ge 2$, with $I_{n-1}(i) = 0$ for $i < 0$, and use it to find $I_6(4)$ from the row $n = 5$.
6. [M22] For permutations $\sigma, \tau$ of $[n]$ let $\sigma\tau$ be the composition, $(\sigma\tau)(x) = \sigma(\tau(x))$. Prove that $\operatorname{sign}(\sigma\tau) = \operatorname{sign}(\sigma)\operatorname{sign}(\tau)$. Use the theorem on the sign, the fact that the word of $\sigma\tau$ is the word of $\sigma$ with its places permuted by $\tau$, and the proof of that theorem.
7. [M25] A swap of two adjacent entries of a word changes the number of inversions by exactly $1$. Show that the least number of adjacent swaps that sort $w$ is $\operatorname{inv}(w)$.
8. [M22] Prove that $\sum q^{\operatorname{inv}(w)}$ over the permutations of $[n]$ whose first entry is $j$ equals $q^{j-1}[n-1]_q!$, and derive $[n]_q! = (1 + q + \cdots + q^{n-1})[n-1]_q!$ from it.
9. [M15] The *major index* of $w$ is the sum of the places $i$ with $w_i > w_{i+1}$. Compute $\sum q^{\operatorname{maj}(w)}$ over $S_3$ and over $S_4$ and compare with the generating function of the inversions.
10. [M30] Let $v$ be a permutation of $[n-1]$ with $k$ descents, and for $0 \le s \le n-1$ let $v^{(s)}$ be the word obtained by inserting $n$ with $s$ entries on its left. Prove that the $n$ numbers $\operatorname{maj}(v^{(s)}) - \operatorname{maj}(v)$ are $0, 1, \dots, n-1$ in some order: inserting at the end adds $0$, inserting into the gap of a descent, the descents taken from right to left, adds $1, \dots, k$, and inserting into the other gaps, the front included and taken from left to right, adds $k+1, \dots, n-1$. Conclude that $\sum_{w \in S_n} q^{\operatorname{maj}(w)} = [n]_q!$ for every $n \ge 1$, so that the major index and the number of inversions have the same distribution.

### Lean

The Lean project defines the inversions of a permutation of `Fin n`, the inversion table, and proves that the table is a bijection onto the box, that the number of inversions is the sum of the table, that a permutation and its inverse have the same number of inversions (Exercise 3), the product form of the generating function in $\mathbb N[X]$ and the mean $n(n-1)/4$. The variance is not stated, and neither is the recurrence of the counts. Mathlib has the sign of a permutation as a homomorphism to $\{\pm1\}$, with its value on a swap and on a cycle type, but the project does not state the equality of the sign with $(-1)^{\operatorname{inv}}$ for the inversions defined here. The theorem of this section that links the two, and the swap lemma on which it rests, are therefore not machine checked in the form given.

### Notes and history

TAOCP studies inversions in Section 5.1.1, with the table of this section, the product (the same one is Equation 5.1.1(8)) and the mean and variance. Counting by the major index instead of the inversions gives the same polynomial, a theorem of MacMahon; Exercise 10 proves it by insertion, and Foata later found a bijection of $S_n$ that carries the major index to the number of inversions. The product $[n]_q!$ is the $q$-factorial, and Chapter 11, on the $q$-analogues, returns to it with the $q$-binomial coefficients as counts of the inversions of words with repeated letters. The relation of the parity of the number of inversions to the cycles is the classical definition of the sign of a permutation; the proof here, by the effect of a swap on the two quantities, is one of several.
