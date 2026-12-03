---
title: The q-binomial coefficient and inversions
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1]
requires: [P2.7, P3.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The q-binomial coefficient and inversions

### Statement

The multinomial coefficient counts the arrangements of a multiset, and it counts them all alike. A sorting algorithm does not treat them alike: a word that is nearly sorted needs few exchanges, and a word in reverse order needs many. The number of pairs of letters that stand in the wrong order measures the difference, and the question of this section is how many arrangements of a multiset have each value of that measure.

**Definition P3.11.1 (inversions of a word).** Let $w = w_1 w_2 \cdots w_n$ be a word of integers. An *inversion* of $w$ is a pair of positions $i < j$ with $w_i > w_j$, and $\operatorname{inv}(w)$ is the number of inversions. For a multiset, $R(n_1, \dots, n_r)$ is the set of words that have $n_1$ letters $1$, $n_2$ letters $2$, and so on up to $n_r$ letters $r$; its words have length $n = n_1 + \cdots + n_r$.

Lean: no statement in the project (not yet stated).

**Example P3.11.2.** The word $1010010$ has three ones, and these have $4$, $3$ and $1$ zeros to their right, so $\operatorname{inv}(1010010) = 4 + 3 + 1 = 8$. A letter is compared only with letters that differ from it, so equal letters never form an inversion.

**Example P3.11.3.** In $3121$ the inversions are the pairs of positions $(1,2)$, $(1,3)$, $(1,4)$ and $(3,4)$, with letters $3>1$, $3>2$, $3>1$ and $2>1$, so $\operatorname{inv}(3121) = 4$. A sorted word has $0$ inversions, and a word of $n$ distinct letters in decreasing order has all $\binom n2$ pairs as inversions.

The set $R(n_1, \dots, n_r)$ with the weight $\operatorname{inv}$ is a weighted set in the sense of Definition P3.1.37, so its generating function $\sum_w q^{\operatorname{inv}(w)}$ is a polynomial whose coefficient of $q^m$ counts the words with $m$ inversions. The multinomial coefficient is the value of this polynomial at $q = 1$. To state the polynomial itself, replace in the formula for the multinomial coefficient each integer by the sum of the first so many powers of $q$.

**Definition P3.11.4 (q-integers and q-multinomial coefficients).** For an integer $m \ge 0$ let
$$[m]_q = 1 + q + \cdots + q^{m-1} = \frac{1 - q^m}{1 - q}, \qquad [m]_q! = [1]_q [2]_q \cdots [m]_q,$$
with $[0]_q = 0$ and $[0]_q! = 1$. For $n = n_1 + \cdots + n_r$ the *$q$-multinomial coefficient* is the rational function
$$\binom{n}{n_1, \dots, n_r}_q = \frac{[n]_q!}{[n_1]_q!\cdots[n_r]_q!}.$$
For $r = 2$ it is the $q$-binomial coefficient $\binom nk_q = \frac{[n]_q!}{[k]_q!\,[n-k]_q!}$ of Definition P2.7.68, with $k = n_1$.

Lean: no statement in the project (not yet stated).

The two forms of the $q$-binomial coefficient agree: the quotient of $(1-q^n)\cdots(1-q^{n-k+1})$ by $(1-q)\cdots(1-q^k)$ equals the quotient of $[n]_q\cdots[n-k+1]_q$ by $[1]_q\cdots[k]_q$, since $k$ factors $1-q$ cancel on top and bottom, and the latter is $[n]_q!/([k]_q![n-k]_q!)$.

**Example P3.11.5.** The first factorials are $[2]_q! = 1 + q$ and $[3]_q! = (1+q)(1+q+q^2) = 1 + 2q + 2q^2 + q^3$, and $[3]_q! = 6$ at $q = 1$. In general $[m]_q = m$ at $q = 1$, so every $q$-multinomial coefficient takes the value of the ordinary one.

**Example P3.11.6.** The coefficient $\binom{5}{2,2,1}_q = \frac{[5]_q!}{[2]_q![2]_q![1]_q!} = \frac{[5]_q[4]_q[3]_q}{[2]_q}$ simplifies, because $[4]_q/[2]_q = 1 + q^2$, to $(1+q^2)(1+q+q^2+q^3+q^4)(1+q+q^2) = 1 + 2q + 4q^2 + 5q^3 + 6q^4 + 5q^5 + 4q^6 + 2q^7 + q^8$. The coefficients add up to $30 = \frac{5!}{2!\,2!\,1!}$, as they must.

A quotient of polynomials need not be a polynomial. That these quotients are, and that their coefficients count inversions, is the main result of the section.

**Theorem P3.11.7 (the inversions of words).** For all $n_1, \dots, n_r \ge 0$,
$$\sum_{w \in R(n_1, \dots, n_r)} q^{\operatorname{inv}(w)} = \binom{n}{n_1, \dots, n_r}_q.$$
In particular the right side is a polynomial with nonnegative integer coefficients, and for two letters, with $k$ ones and $n - k$ zeros,
$$\sum_{w} q^{\operatorname{inv}(w)} = \binom nk_q.$$

Lean: `TAOCP.S5_1_2.genFun_mul_prod` (proved in the Lean project), in the form $\sum_w q^{\operatorname{inv}(w)}\cdot[n_1]_q!\cdots[n_r]_q! = [n]_q!$.

Two consequences come before the proof. The first is the generating function of the inversions of permutations, Theorem P3.6.34, which Chapter 6 proved with the inversion table and which TAOCP Section 5.1.1 treats; here it falls out as the special case with all $n_i = 1$.

**Corollary P3.11.8 (the inversions of permutations).** Regard a permutation of $\{1, \dots, n\}$ as a word in which each of $1, \dots, n$ occurs once. Then
$$\sum_{\pi} q^{\operatorname{inv}(\pi)} = [n]_q! = [1]_q [2]_q \cdots [n]_q,$$
so the number of permutations with $m$ inversions is the coefficient of $q^m$ in this product.

Lean: `TAOCP.S5_1_1.genFun_eq_prod` (proved in the Lean project).

The product form has a meaning. The polynomial $[i]_q/i$ is the generating function of a number drawn uniformly from $\{0, 1, \dots, i-1\}$, and a product of generating functions is the generating function of a sum of independent numbers. So the number of inversions of a uniformly random permutation of $n$ letters is distributed like $U_1 + U_2 + \cdots + U_n$ with $U_1, \dots, U_n$ independent and $U_i$ uniform on $\{0, \dots, i-1\}$. In the inversion table of Chapter 6 these numbers are the entries of the table, and Theorem P3.6.34 reads the mean and the variance of the distribution from them.

The second consequence turns the $q$-binomial coefficient into a count of partitions in a box, which is how the coefficients are often tabulated. Here a partition is a sequence $\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_k \ge 0$ of integers, and its size is $\lambda_1 + \cdots + \lambda_k$; Chapter 7 develops their theory.

**Theorem P3.11.9 (partitions in a box).** Let $0 \le k \le n$. The coefficient of $q^m$ in $\binom nk_q$ is the number of sequences $\lambda_1 \ge \cdots \ge \lambda_k \ge 0$ with $\lambda_1 \le n - k$ and $\lambda_1 + \cdots + \lambda_k = m$, that is, the number of partitions of $m$ into at most $k$ parts, each at most $n - k$.

Lean: no statement in the project (not yet stated).

**Example P3.11.10.** For $n = 4$ and $k = 2$ the sequences with $\lambda_1 \le 2$ are $00, 10, 20, 11, 21, 22$, of sizes $0, 1, 2, 2, 3, 4$, so the box theorem gives $\binom42_q = 1 + q + 2q^2 + q^3 + q^4$, the polynomial of Example P2.7.70.

**Example P3.11.11.** The word $1010010$ has $k = 3$ ones among $n = 7$ letters. The numbers of zeros to the right of the three ones are $4, 3, 1$. They form the partition $(4, 3, 1)$ of $8 = \operatorname{inv}(1010010)$ inside a box with $3$ parts of size at most $4$, which is the box of $\binom73_q$.

### Proof

The proof of the first theorem removes the last letter of a word. A last letter $0$ forms inversions with the ones before it and a last letter $1$ forms none, so the generating function of the words satisfies the first $q$-Pascal rule. Words with more than two letters reduce to words with two letters by singling out the smallest letter.

*Proof of the theorem on the inversions of words.* Begin with two letters, $0$ and $1$. Let $G_{n,k}(q) = \sum q^{\operatorname{inv}(w)}$ over the words of length $n$ with $k$ ones, where $G_{n,k} = 0$ unless $0 \le k \le n$. For $n = 0$ the only word is the empty word, so $G_{0,0} = 1$. Let $n \ge 1$ and divide the words by the last letter. If it is $1$, deleting it leaves an arbitrary word of length $n-1$ with $k-1$ ones, and no inversion is lost, because no letter is greater than $1$. If it is $0$, deleting it leaves an arbitrary word of length $n-1$ with $k$ ones, and the inversions lost are the pairs formed by the last $0$ with the ones to its left, which are $k$ in number. Hence
$$G_{n,k} = G_{n-1,k-1} + q^k G_{n-1,k} \qquad (n \ge 1,\ k \text{ arbitrary}).$$
For $k = 0$ no word ends in $1$ and for $k = n$ none ends in $0$, and the formula accounts for this through the terms that vanish. The $q$-binomial coefficients satisfy the same recurrence for $n \ge 1$ and every $k$ by Theorem P2.7.71 (the $q$-Pascal rules), and they agree with $G$ at $n = 0$. Induction on $n$ gives $G_{n,k} = \binom nk_q$ for all $n$ and $k$.

Now let $r \ge 3$ letters occur, with counts $n_1, \dots, n_r$. Given a word $w \in R(n_1, \dots, n_r)$ define a word $b$ of length $n$ by $b_i = 0$ if $w_i = 1$ and $b_i = 1$ otherwise, and let $w'$ be the word that remains when the letters $1$ are deleted from $w$. The word $b$ has $n_1$ zeros and $n - n_1$ ones, and $w'$ lies in $R(n_2, \dots, n_r)$, with the letters renamed $1, \dots, r - 1$. The map $w \mapsto (b, w')$ is a bijection onto the set of such pairs, because $w$ is rebuilt from $b$ by writing the letters of $w'$ in order into the positions where $b$ has a one and the letter $1$ into the others.

The inversions of $w$ split into two kinds. A pair $i < j$ with $w_j = 1$ is an inversion when $w_i > 1$, that is, when $b_i = 1$ and $b_j = 0$, so these are exactly the inversions of $b$. A pair with $w_j > 1$ is an inversion only if $w_i > w_j > 1$, so both letters survive in $w'$ and the pair corresponds to an inversion of $w'$, and every inversion of $w'$ arises so. Hence $\operatorname{inv}(w) = \operatorname{inv}(b) + \operatorname{inv}(w')$. The sum over all pairs $(b, w')$ factors into the two-letter sum and the sum for $r - 1$ letters. By the two-letter case and induction on $r$, the sum is
$$\binom{n}{n_1}_q \binom{n - n_1}{n_2, \dots, n_r}_q = \frac{[n]_q!}{[n_1]_q![n-n_1]_q!}\cdot\frac{[n-n_1]_q!}{[n_2]_q!\cdots[n_r]_q!} = \binom{n}{n_1, \dots, n_r}_q.$$
The coefficients are counts, so they are nonnegative integers. $\square$

For the corollary no new idea is needed.

*Proof of the corollary on the inversions of permutations.* Take $r = n$ and $n_1 = \cdots = n_n = 1$ in the theorem. Then $[1]_q! = 1$, so the multinomial coefficient is $[n]_q!$. $\square$

The box theorem is a change of bookkeeping, from a word to the list of how many zeros each one has to its right.

*Proof of the theorem on partitions in a box.* Let $w$ be a word with $k$ ones and $n - k$ zeros, and let $\lambda_j$ be the number of zeros to the right of the $j$th one from the left. The later of two ones has no more zeros on its right than the earlier, so $\lambda_1 \ge \cdots \ge \lambda_k \ge 0$, and $\lambda_1 \le n - k$. The $j$th one forms exactly $\lambda_j$ inversions, since an inversion is a one followed by a zero, so $\lambda_1 + \cdots + \lambda_k = \operatorname{inv}(w)$. Conversely a sequence with $n - k \ge \lambda_1 \ge \cdots \ge \lambda_k \ge 0$ comes from exactly one word: the $j$th one must have $n - k - \lambda_j$ zeros before it, and these numbers do not decrease, so they say where the ones go. The map is a bijection that sends $\operatorname{inv}$ to the size. The coefficient of $q^m$ in $\sum q^{\operatorname{inv}(w)}$ is the number of such sequences of size $m$, and by the first theorem this sum is $\binom nk_q$. $\square$

### Examples

**Example P3.11.12 (words by inversions).** The twelve words of $R(2,1,1)$, the arrangements of $1,1,2,3$, are grouped by their inversions in the table.

| $\operatorname{inv}$ | words |
|---|---|
| 0 | 1123 |
| 1 | 1132, 1213 |
| 2 | 1231, 1312, 2113 |
| 3 | 1321, 2131, 3112 |
| 4 | 2311, 3121 |
| 5 | 3211 |

The counts $1, 2, 3, 3, 2, 1$ are the coefficients of $\binom{4}{2,1,1}_q = \frac{[4]_q!}{[2]_q!} = [3]_q[4]_q = 1 + 2q + 3q^2 + 3q^3 + 2q^4 + q^5$. The coefficients read the same from both ends. Exercise 11.1-4 proves this for two letters by reversing the words, and the same reversal works for any multiset, because it exchanges inversions and non-inversions among the pairs of positions that carry different letters.

**Example P3.11.13 (permutations of four letters).** The product $[4]_q! = (1+q)(1+q+q^2)(1+q+q^2+q^3)$ equals $1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$. So of the $24$ permutations of $1,2,3,4$ exactly one has no inversion, three have one, five have two, and the most frequent value is $3$, shared by $6$ permutations. The five permutations with two inversions are $1342$, $1423$, $2143$, $2314$ and $3124$. The mean number of inversions is $3 = \frac{4\cdot 3}{4}$, as the distribution of $U_1 + \cdots + U_4$ predicts: the means of the $U_i$ are $0, \frac12, 1, \frac32$.

**Example P3.11.14 (a coefficient read as a box).** The polynomial $\binom63_q = 1 + q + 2q^2 + 3q^3 + 3q^4 + 3q^5 + 3q^6 + 2q^7 + q^8 + q^9$ has $3$ as the coefficient of $q^4$. The partitions of $4$ are $4$, $31$, $22$, $211$ and $1111$. The box of $\binom63_q$ allows at most $3$ parts of size at most $3$, which excludes $4$ and $1111$ and leaves the three partitions $31$, $22$ and $211$.

### Exercises

1. [10] Find the number of inversions of the word $314152$ and of its reversal, and show that the two numbers add up to the number of pairs of positions that carry different letters.
2. [M15] List the thirty words of $R(2,2,1)$ with their inversions only as far as needed to find how many have $0$, $1$, $7$ and $8$ inversions, and compare with the polynomial $1 + 2q + 4q^2 + 5q^3 + 6q^4 + 5q^5 + 4q^6 + 2q^7 + q^8$.
3. [M20] Divide the binary words with $k$ ones by their first letter and prove $\binom nk_q = \binom{n-1}{k}_q + q^{n-k}\binom{n-1}{k-1}_q$.
4. [M20] Reverse a binary word with $k$ ones and $n - k$ zeros. Show that $\operatorname{inv}$ of the reversed word is $k(n-k) - \operatorname{inv}(w)$, and deduce that $\binom nk_q$ has degree $k(n-k)$ and that its coefficients read the same in both directions.
5. [M15] Show that $\binom nk_q\binom kj_q = \binom nj_q\binom{n-j}{k-j}_q$ for $0 \le j \le k \le n$, and check it at $n=4$, $k=2$, $j=1$.
6. [M20] Show that for $n \ge 2$ exactly $\binom n2 - 1$ permutations of $n$ letters have two inversions, by reading the coefficient of $q^2$ in $[n]_q!$. Check it for $n = 4$ by multiplying out $[4]_q!$.
7. [M25] Prove that $\binom nk_{-1} = 0$ if $n$ is even and $k$ is odd, and $\binom nk_{-1} = \binom{\lfloor n/2\rfloor}{\lfloor k/2\rfloor}$ otherwise. Check $n = 5$, $k = 2$.
8. [M22] Show that the mean number of inversions of a random word of $R(n_1, \dots, n_r)$ is $\frac12\bigl(\binom n2 - \sum_i\binom{n_i}2\bigr)$, once by pairing each word with its reversal and once by differentiating the $q$-multinomial coefficient at $q = 1$. Check the value against Example P3.11.12.
9. [M30] Show that over the words with $k$ ones and $n-k$ zeros the number of inversions has mean $\frac{k(n-k)}{2}$ and variance $\frac{k(n-k)(n+1)}{12}$. Check the variance for $n=4$, $k=2$ against the list of the six words.

### Lean

Mathlib has no $q$-binomial coefficient and does not count permutations by inversions; it has the sign of a permutation, the parity of the number of inversions. The Lean project has the main theorem of the section. Its file on the permutations of a multiset defines the inversions of a word `Fin n → Fin m`, the $q$-integers `TAOCP.S5_1_2.qInt` and the $q$-factorials `TAOCP.S5_1_2.qFact` as polynomials with natural coefficients, and proves `TAOCP.S5_1_2.genFun_mul_prod`: the sum of $q^{\operatorname{inv}}$ over the words of a given content, times the product of the $q$-factorials of the contents, is $[n]_q!$. Written as a product it avoids the division, so it is the theorem on the inversions of words with the denominators cleared. The case of permutations is `TAOCP.S5_1_1.genFun_eq_prod`. The theorem on partitions in a box is not stated.

### Notes and history

The coefficient $\binom nk_q$ is due to Gauss, who studied it in 1808 and used it for quadratic Gauss sums, and it is still called a Gaussian polynomial. The count of permutations by inversions is classical; Chapter 6 proves it through the inversion table (Theorem P3.6.34), whose entries range independently over boxes, and the proof here obtains it instead as the case of distinct letters of the count for words. TAOCP Section 5.1.1 treats inversions of permutations and of multisets, and the factorization of a word into a two-letter word and a shorter word is the step that the proof of the theorem takes. Section 1.7 of Stanley's *Enumerative Combinatorics*, Volume 1, develops the $q$-binomial coefficient further and is the parallel reading.
