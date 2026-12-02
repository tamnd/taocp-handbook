---
title: Records and Eulerian numbers
follows: "1.2.10"
sources: [GKP94, Knu97]
reads_with: [GKP94:6.2]
requires: [P3.1, P3.2, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Records and Eulerian numbers

### Statement

A scan for the largest of $n$ distinct numbers keeps a current maximum and replaces it each time a larger number appears. How often the replacement happens depends on the order of the numbers, so over all orders it is a statistic on permutations. This section counts it, finds that the answer is the polynomial that Section 6.1 gave for the cycles, and then turns from the entries that beat their predecessors to the places where the word goes down.

**Definition P3.6.45 (record).** Let $w = w_1 w_2 \cdots w_n$ be a permutation of $[n]$ written as a word. A place $k$ is a *record* of $w$ if $w_k > w_i$ for every $i < k$, that is, if $w_k$ is a left-to-right maximum. The number of records is $\operatorname{rec}(w)$.

Lean: `TAOCP.S1_2_10.changes` (proved in the Lean project, as the number of times the scan of Algorithm M replaces the maximum; this is $\operatorname{rec}$ minus one, because the first entry is taken as the starting maximum and is not a replacement).

**Example P3.6.46.** In $2\,7\,4\,5\,1\,8\,3\,6$ the records are $2$, $7$ and $8$, so $\operatorname{rec} = 3$. The first entry of every word is a record, and so is the entry $n$.

**Example P3.6.47.** The identity $1\,2 \cdots n$ has $n$ records and the reversal $n \cdots 2\,1$ has one. A word with exactly one record must begin with $n$, so there are $(n-1)!$ such words.

The records can be counted by a table that records, for each place, how large the entry is compared with those before it.

**Theorem P3.6.48 (the rank table).** For $w \in S_n$ and $k \in [n]$ let $r_k$ be the number of places $i \le k$ with $w_i \le w_k$. Then $1 \le r_k \le k$, the map $w \mapsto (r_1, \dots, r_n)$ is a bijection from $S_n$ onto the sequences with $1 \le r_k \le k$, and the place $k$ is a record of $w$ if and only if $r_k = k$.

Lean: no statement in the project (not yet stated).

**Theorem P3.6.49 (the polynomial of the records).** For $n \ge 1$,
$$\sum_{w \in S_n} u^{\operatorname{rec}(w)} = u(u+1)(u+2)\cdots(u+n-1).$$

Lean: `TAOCP.S1_2_10.N_eq_stirling` (proved in the Lean project, for the number of replacements of the maximum, which is the number of records minus one).

Compare this with the corollary of Section 6.1: the number of permutations of $[n]$ with $k$ records equals the number with $k$ cycles, the Stirling number of the first kind. The correspondence of Section 6.1 explains the coincidence; it sends the cycles to the records one for one.

**Corollary P3.6.50 (records).** The number of permutations of $[n]$ with exactly $k$ records is the same as the number with exactly $k$ cycles. The events "place $k$ is a record", for $k = 1, \dots, n$, are independent and have the probabilities $1/k$. Hence the mean of $\operatorname{rec}$ over $S_n$ is $H_n = 1 + \tfrac12 + \cdots + \tfrac1n$ and the variance is $H_n - H_n^{(2)}$ with $H_n^{(2)} = 1 + \tfrac14 + \cdots + \tfrac1{n^2}$.

Lean: no statement in the project (not yet stated).

Records are one statistic of the order, and descents are another. A descent is a place at which the word goes down.

**Definition P3.6.51 (descent, ascending run).** A *descent* of $w \in S_n$ is a place $i \in [n-1]$ with $w_i > w_{i+1}$, and $\operatorname{des}(w)$ is the number of descents. The word cut after each descent falls into blocks, which are the maximal ascending blocks, called the *runs* of $w$. The Eulerian number $\langle n, k\rangle$ is the number of permutations of $[n]$ with exactly $k$ descents.

Lean: `TAOCP.S5_1_3.des` and `TAOCP.S5_1_3.eulerian` (proved in the Lean project, for functions on `Fin n` and for permutations of `Fin n` respectively).

**Example P3.6.52.** The word $2\,7\,4\,5\,1\,8\,3\,6$ has the descents at the places $2$, $5$ and $7$ (since $7 > 4$, $5 > 1$ and $8 > 3$), so $\operatorname{des} = 3$, and it falls into the four runs $2\,7 \mid 4\,5 \mid 1\,8 \mid 3\,6$.

**Example P3.6.53.** The identity has no descent and is one run; the reversal has $n - 1$ descents and $n$ runs of length one. Every word has exactly $\operatorname{des} + 1$ runs, because the cuts are the descents. So the number of permutations of $[n]$ with $k$ runs is $\langle n, k-1\rangle$.

The Eulerian numbers form a triangle with a simple recurrence, found by inserting the largest entry.

**Theorem P3.6.54 (the recurrence).** For $n \ge 2$ and $0 \le k \le n - 1$,
$$\langle n, k\rangle = (k+1)\,\langle n-1, k\rangle + (n-k)\,\langle n-1, k-1\rangle,$$
with $\langle m, j\rangle = 0$ for $j < 0$ or $j \ge m$ when $m \ge 1$. Also $\langle n, 0\rangle = 1$ and $\langle n, k\rangle = \langle n, n-1-k\rangle$.

Lean: the recurrence is stated as the proposition `TAOCP.S5_1_3.eulerianRecurrence` in the Lean project, and the symmetry is proved as `TAOCP.S5_1_3.eulerian_symm`.

The next theorem connects the Eulerian numbers with the powers $(m+1)^n$. Put $A_n(t) = \sum_k \langle n, k\rangle\, t^k$, the *Eulerian polynomial*, and $A_0(t) = 1$.

**Theorem P3.6.55 (powers and descents).** For $n \ge 0$, in the ring of formal power series in $t$,
$$\sum_{m \ge 0} (m+1)^n\, t^m = \frac{A_n(t)}{(1-t)^{n+1}}.$$
Equivalently, for every $m \ge 0$,
$$(m+1)^n = \sum_{k=0}^{n-1} \langle n, k\rangle \binom{m - k + n}{n}.$$

Lean: no statement in the project (not yet stated).

**Corollary P3.6.56 (a polynomial identity).** For every $n \ge 1$, as polynomials in $x$,
$$x^n = \sum_{k=0}^{n-1} \langle n, k\rangle \binom{x + k}{n}.$$

Lean: no statement in the project (not yet stated).

**Theorem P3.6.57 (the series of the Eulerian polynomials).** In the ring $\mathbb Q[[t, z]]$,
$$\sum_{n \ge 0} A_n(t)\,\frac{z^n}{n!} = \frac{t - 1}{t - e^{(t-1)z}}.$$

Lean: no statement in the project (not yet stated).

**Theorem P3.6.58 (mean and variance of the descents).** For $n \ge 2$ the number of descents over $S_n$ has mean $(n-1)/2$ and variance $(n+1)/12$. Hence the number of runs has mean $(n+1)/2$ and the same variance.

Lean: no statement in the project (not yet stated).

### Proof

Theorem (the rank table). The idea is to read the word from the left and to remember, at each step, the position of the new entry among the entries so far. Fix $w$ and $k$. The number $r_k$ counts the place $k$ itself and the earlier entries below $w_k$, so $1 \le r_k \le k$. The entry $w_k$ is larger than all earlier ones exactly when all $k$ entries up to place $k$ are at most $w_k$, that is, when $r_k = k$. For the bijection, let $\sigma_k$ be the standardization of the prefix $w_1 \cdots w_k$: the permutation of $[k]$ with the same relative order. Its last entry is $r_k$, and $\sigma_k$ is obtained from $\sigma_{k-1}$ by adding $1$ to every entry that is at least $r_k$ and appending $r_k$. Conversely, for each sequence $(r_1, \dots, r_n)$ with $1 \le r_k \le k$ these steps build $\sigma_1, \sigma_2, \dots, \sigma_n$ with $\sigma_n = w$, and no other choice is possible, since the last entry of $\sigma_k$ must be $r_k$ and removing it and lowering the larger entries gives back $\sigma_{k-1}$. So the map is injective and onto the sequences with $1 \le r_k \le k$, whose number is $n!$. $\square$

Theorem (the polynomial of the records). By the rank table the weight $u^{\operatorname{rec}(w)}$ is the product over $k$ of $u^{[r_k = k]}$, where $[P]$ is $1$ if $P$ holds and $0$ otherwise, and $w$ runs over all sequences with $1 \le r_k \le k$. A sum over such a box of a product of factors, each depending on one coordinate, is the product of the sums. For the coordinate $k$ the sum is $u + (k-1)$, since one of the $k$ values, $r_k = k$, gets the factor $u$ and the other $k - 1$ values get $1$. So the sum is $\prod_{k=1}^n (u + k - 1)$. $\square$

Corollary (records). The polynomial is the same as the polynomial for the cycles in the corollary of Section 6.1, so the coefficients agree: the number of permutations with $k$ records is the number with $k$ cycles. For the independence, the rank table is a bijection onto a box, so choosing $w$ uniformly makes $r_1, \dots, r_n$ independent and $r_k$ uniform on $[k]$. The event that place $k$ is a record is $r_k = k$, which has probability $1/k$ and depends on $r_k$ only. For the mean and the variance, $\operatorname{rec}$ is the sum of $n$ independent indicator variables with the probabilities $1/k$. The mean is $\sum 1/k = H_n$. The variance of an indicator with probability $p$ is $p(1-p)$, and variances of independent variables add, so the variance is $\sum_k (1/k - 1/k^2) = H_n - H_n^{(2)}$. $\square$

Theorem (the recurrence). The idea is to insert the entry $n$ into a permutation of $[n-1]$ and to see how the descents change. Every permutation of $[n]$ arises exactly once, by deleting $n$ from it, from a permutation $v$ of $[n-1]$ and one of the $n$ places for the insertion: before the first entry, between two entries, or after the last entry. Let $v$ have $d$ descents. Inserting $n$ at the end adds no descent. Inserting it between $v_i$ and $v_{i+1}$ replaces the pair $v_i v_{i+1}$ by $v_i\,n\,v_{i+1}$, which has the descent $n > v_{i+1}$ and no descent between $v_i$ and $n$; so if $v_i > v_{i+1}$ was a descent the count is unchanged, and if it was an ascent the count goes up by one. Inserting $n$ at the front adds the descent $n > v_1$. So the number of insertions that keep $d$ is the $d$ descents together with the end, which is $d + 1$, and the other $n - (d+1) = n - 1 - d$ insertions raise it to $d + 1$. A permutation of $[n]$ with $k$ descents therefore comes from a permutation of $[n-1]$ with $k$ descents, in $k + 1$ ways, or from one with $k - 1$ descents, in $n - 1 - (k-1) = n - k$ ways. This is the recurrence. The identity is the only permutation without a descent, so $\langle n, 0\rangle = 1$. Reversing the word turns each descent into an ascent and conversely, and the word has $n - 1$ adjacent pairs, so reversal maps the permutations with $k$ descents onto those with $n-1-k$ descents; this gives the symmetry. $\square$

Theorem (powers and descents). The idea is to count the words $x \in \{0, 1, \dots, m\}^n$, of which there are $(m+1)^n$, by sorting them into permutations. For such a word $x$ list the places $1, \dots, n$ in the order of increasing value $x_i$, places with equal value being listed in increasing order. This list is a permutation $w$ of $[n]$, and the values along it form a weakly increasing sequence $y_j = x_{w_j}$, that is, $y_1 \le y_2 \le \cdots \le y_n$. If $w_j > w_{j+1}$ is a descent of $w$ then $y_j < y_{j+1}$, because equal values are listed in increasing order of the places. So $y_j < y_{j+1}$ at every descent of $w$. Conversely, let $w$ be a permutation and $y$ a sequence in $\{0, \dots, m\}$ with $y_1 \le \cdots \le y_n$ and $y_j < y_{j+1}$ at each descent of $w$. Define $x$ by $x_{w_j} = y_j$. Sorting the places of $x$ gives back $w$, since the places are in the order of increasing $x$ and any two places with the same value are $w_j, w_{j+1}$ with $y_j = y_{j+1}$, which are not a descent, so $w_j < w_{j+1}$ as the rule requires. Thus $x \mapsto (w, y)$ is a bijection from the words onto the pairs $(w, y)$ of this kind. For a fixed $w$ with $d$ descents the number of sequences $y$ is the number of weakly increasing sequences $z_j = y_j - (\text{number of descents of } w \text{ before the place } j)$ in $\{0, \dots, m - d\}$; the shift is allowed because $y$ increases by at least $1$ at each descent, and it is reversible. There are $\binom{m - d + n}{n}$ weakly increasing sequences of length $n$ in a set of $m - d + 1$ values. Summing over $w$ gives $(m+1)^n = \sum_k \langle n, k\rangle \binom{m-k+n}{n}$. For the series, $\sum_{m \ge 0} \binom{m - k + n}{n} t^m = t^k/(1-t)^{n+1}$, because $\binom{j + n}{n}$ is the coefficient of $t^j$ in $(1-t)^{-n-1}$ and the term is $0$ for $m < k$, where the top $m - k + n$ lies between $1$ and $n - 1$ and so is smaller than the bottom $n$. Multiplying by $\langle n, k\rangle$ and summing over $k$ gives $A_n(t)/(1-t)^{n+1}$. For $n = 0$ both sides equal $1/(1-t)$. $\square$

Corollary (a polynomial identity). By the symmetry, $\langle n, k\rangle = \langle n, n-1-k\rangle$, so the second form of the theorem reads $(m+1)^n = \sum_k \langle n, k\rangle \binom{m + 1 + k}{n}$, because replacing $k$ by $n - 1 - k$ turns $m - k + n$ into $m + k + 1$. The two sides are polynomials in $x = m + 1$ and agree for all $x = 1, 2, 3, \dots$, hence they agree identically. $\square$

Theorem (the series of the Eulerian polynomials). The idea is to multiply the first form of the previous theorem by $z^n/n!$ and sum over $n$. Let $F(t, z) = \sum_n A_n(t)\,z^n/n!$. The left-hand sides give $\sum_{n}\sum_m (m+1)^n t^m z^n/n! = \sum_m t^m e^{(m+1)z} = e^z \sum_m (t e^z)^m = e^z/(1 - te^z)$; the interchange of the sums is allowed in $\mathbb Q[[t, z]]$ because the coefficient of each $t^m z^n$ is the single term $(m+1)^n/n!$. The right-hand sides give $\sum_n A_n(t) (z/(1-t))^n/n!/(1-t) = F(t, z/(1-t))/(1-t)$, where the substitution is allowed because $1/(1-t)$ is a series in $t$. So $F(t, z/(1-t)) = (1-t)\,e^z/(1 - te^z)$. Replacing $z$ by $(1-t)z$, which undoes the substitution, gives $F(t, z) = (1-t)\,e^{(1-t)z}/(1 - te^{(1-t)z})$. Multiplying the numerator and the denominator by $e^{(t-1)z}$ gives $(1-t)/(e^{(t-1)z} - t) = (t-1)/(t - e^{(t-1)z})$. The denominator has constant term $t - 1$, a unit of $\mathbb Q[[t]]$, so the quotient is a series in $\mathbb Q[[t, z]]$. $\square$

Theorem (mean and variance of the descents). The idea is to write $\operatorname{des}$ as a sum of indicators and to find their covariances. Let $X_i = 1$ if $w_i > w_{i+1}$ and $0$ otherwise, for $i = 1, \dots, n-1$. Swapping the two entries in the places $i$ and $i+1$ is a bijection of $S_n$ that exchanges $X_i = 1$ and $X_i = 0$, so $P(X_i = 1) = 1/2$ and the mean of $\operatorname{des}$ is $(n-1)/2$. For $i + 1 < j$ the four places $i, i+1, j, j+1$ are distinct, and the four combinations of swapping or not swapping within the two pairs permute $S_n$; for each $w$ exactly one of the four words has $X_i = X_j = 1$, so $P(X_i = X_j = 1) = 1/4 = P(X_i = 1)P(X_j = 1)$, and the covariance is $0$. For adjacent places, $X_i = X_{i+1} = 1$ means $w_i > w_{i+1} > w_{i+2}$, one of the $6$ orders of three entries, so the probability is $1/6$ and the covariance is $1/6 - 1/4 = -1/12$. The variance of the sum is the sum of the variances $(n-1)\cdot\tfrac14$ plus twice the sum of the covariances of the $n - 2$ adjacent pairs: $(n-1)/4 - (n-2)/6 = (n+1)/12$. The runs are $\operatorname{des} + 1$, which shifts the mean by $1$ and leaves the variance. $\square$

### Examples

**Example P3.6.59 (the Eulerian triangle).** The recurrence gives each row from the one above. From the row $1, 26, 66, 26, 1$ for $n = 5$ the middle entries of the row $n = 6$ are $\langle 6, 1\rangle = 2\cdot 26 + 5\cdot 1 = 57$ and $\langle 6, 2\rangle = 3 \cdot 66 + 4 \cdot 26 = 302$, and the row is $1, 57, 302, 302, 57, 1$ with sum $720$. The rows for $n = 1, \dots, 7$ are:

| $n$ | $\langle n, 0\rangle, \langle n, 1\rangle, \dots$ |
|---|---|
| $1$ | $1$ |
| $2$ | $1, 1$ |
| $3$ | $1, 4, 1$ |
| $4$ | $1, 11, 11, 1$ |
| $5$ | $1, 26, 66, 26, 1$ |
| $6$ | $1, 57, 302, 302, 57, 1$ |
| $7$ | $1, 120, 1191, 2416, 1191, 120, 1$ |

Each row reads the same backwards, as the symmetry demands, and adds up to $n!$, because every permutation has some number of descents.

**Example P3.6.60 (a scan for the maximum).** Algorithm M of TAOCP, which scans $n$ distinct numbers and replaces the maximum when a larger number appears, makes $\operatorname{rec} - 1$ replacements. For $n = 10$ the mean is $H_{10} - 1 = 4861/2520 \approx 1.929$ and the variance is $H_{10} - H_{10}^{(2)} = 350339/254016 \approx 1.379$. The mean grows like $\ln n$, so a scan for the maximum of a million numbers replaces the maximum about $13.4$ times on average, because $H_n \approx \ln n + 0.5772$.

**Example P3.6.61 (the identity of the powers, for $n = 3$).** With the row $1, 4, 1$ the polynomial identity reads $x^3 = \binom{x}{3} + 4\binom{x+1}{3} + \binom{x+2}{3}$. At $x = 2$ the right side is $0 + 4 + 4 = 8$, and at $x = 3$ it is $1 + 16 + 10 = 27$. The identity writes the power $x^n$ as a combination of binomial coefficients with the Eulerian numbers as coefficients.

**Example P3.6.62 (the polynomial from the powers).** The theorem on powers gives $A_n(t) = (1-t)^{n+1}\sum_m (m+1)^n t^m$, a way to find the row without the recurrence. For $n = 3$ the series is $1 + 8t + 27t^2 + 64t^3 + 125t^4 + \cdots$ and $(1-t)^4 = 1 - 4t + 6t^2 - 4t^3 + t^4$. The product has the coefficients $1$, $8 - 4 = 4$, $27 - 32 + 6 = 1$, $64 - 108 + 48 - 4 = 0$ and $125 - 256 + 162 - 32 + 1 = 0$, so $A_3(t) = 1 + 4t + t^2$ and the higher coefficients vanish, as they must.

### Exercises

Exercise 1 is practice with the three statistics. Exercises 2 and 3 are short consequences of the rank table and of the correspondence of Section 6.1. Exercise 4 uses the recurrence, and Exercises 5 and 8 use the connection with powers. Exercise 6 is a surprise: the alternating sum of the Eulerian numbers is a tangent number. Exercise 7 expresses the Stirling numbers of the second kind through the Eulerian numbers. Exercise 9 turns the recurrence into a differential equation for $A_n(t)$ and gets the mean of the descents a second time, and Exercise 10 uses records at both ends.

1. [10] For $w = 3\,1\,6\,2\,8\,5\,4\,7$, find $\operatorname{rec}(w)$, the rank table $(r_1, \dots, r_8)$ and the number of runs.
2. [12] How many permutations of $[7]$ have exactly $6$ records? How many have exactly $1$?
3. [15] A *right-to-left minimum* of $w$ is a place $k$ with $w_k < w_i$ for all $i > k$. Show that the number of permutations of $[n]$ with $k$ right-to-left minima equals the number with $k$ records.
4. [10] Find the row $n = 8$ of the Eulerian triangle from the row $n = 7$.
5. [M20] Prove that $\langle n, 1\rangle = 2^n - n - 1$ for $n \ge 2$, using the theorem on powers and descents.
6. [M25] Put $t = -1$ in the series of the Eulerian polynomials and show that $\sum_k (-1)^k \langle n, k\rangle = n!\,[z^n]\tanh z$ for $n \ge 1$. Find the values for $n = 1, \dots, 5$, and show that the sum is $0$ for even $n \ge 2$.
7. [M25] Prove that $k!\,{n \brace k} = \sum_{j} \langle n, j\rangle \binom{j}{n-k}$ for $1 \le k \le n$, where ${n \brace k}$ is the Stirling number of the second kind. Count the surjective words in $\{0, \dots, k-1\}^n$ with the correspondence $x \mapsto (w, y)$ in the proof of the theorem on powers.
8. [M20] Prove that $\langle n, k\rangle = \sum_{j=0}^{k} (-1)^j \binom{n+1}{j}(k+1-j)^n$.
9. [M22] Show that the recurrence for the Eulerian numbers is equivalent to $A_n(t) = \bigl(1 + (n-1)t\bigr)A_{n-1}(t) + t(1-t)A_{n-1}'(t)$ for $n \ge 2$. Differentiate at $t = 1$ and find the mean of $\operatorname{des}$ over $S_n$ again, without the indicators of the proof.
10. [M25] A place $k$ is a *cut* of $w \in S_n$ if it is a record and a right-to-left minimum at the same time. Find the number of permutations of $[n]$ for which the place $k$ is a cut, and the mean number of cuts for $n = 10$.

### Lean

The Lean project defines the number of replacements of the scan of Algorithm M (`TAOCP.S1_2_10.changes`) and proves that for the list of the values $0, \dots, n-1$ the number of orders with $k$ replacements is the Stirling number of the first kind (`TAOCP.S1_2_10.N_eq_stirling`). It defines the descents and the Eulerian numbers (`TAOCP.S5_1_3.des`, `TAOCP.S5_1_3.eulerian`), proves the symmetry and the sum $n!$ (`TAOCP.S5_1_3.eulerian_symm`, `TAOCP.S5_1_3.sum_eulerian`), and states the recurrence as a proposition (`TAOCP.S5_1_3.eulerianRecurrence`). The Lean project has no statement of the theorem on powers and descents, of the series of the Eulerian polynomials or of the variance of the descents. Mathlib has no Eulerian numbers.

### Notes and history

TAOCP counts the replacements of the maximum in Section 1.2.10, where the answer is in terms of $H_n$, and treats the Eulerian numbers and the runs in Section 5.1.3. The identity of the powers in the corollary is due to Worpitzky, and the numbers are named for Euler. The approach through words and sorting, which turns the identity into a count, is a standard device for results of this kind.

The equal distribution of the records and the cycles is a consequence of the fundamental correspondence of Section 6.1. The records and the descents are not equidistributed: for $n = 4$ the numbers of permutations with $k = 1, 2, 3, 4$ records are $6, 11, 6, 1$, and the numbers with $k = 0, 1, 2, 3$ descents are $1, 11, 11, 1$. The symbolic method of Chapter 5 gives a more systematic route to series of this kind.
