---
title: Open addressing
sources: [GKP94, MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:5.4, SeFl13:8, GKP94:8.5]
requires: [P2.1, P2.6, P2.7, P2.8, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Open addressing

### Statement

A table with no chains stores each key in a cell of the table itself. A key has a probe sequence, an order in which the cells are tried, and it goes into the first cell of its sequence that is empty. A search follows the same sequence until it meets the key or an empty cell. With $m$ cells and $n < m$ keys some cell is always empty, so every search ends.

**Definition P4.6.58 (open addressing).** A table has $m$ cells, numbered $1, \dots, m$. Each key has a probe sequence, a list of cells that contains every cell. To insert a key, look at its cells in order and put the key in the first empty one. The cost of a search is the number of cells looked at, counting the last one: a successful search stops at the cell that holds the key, and an unsuccessful one stops at the first empty cell of the sequence of the new key. No key is ever removed.

**Example P4.6.59 (four cells).** In a table with $m = 4$ let the first key have the probe sequence $(3, 1, 2, 4)$ and the second $(3, 4, 1, 2)$. The first key goes to the cell $3$, and the second finds the cell $3$ occupied and goes to the cell $4$. A successful search for the first key costs $1$ and for the second $2$. A new key with the sequence $(4, 3, 2, 1)$ has an unsuccessful search that looks at the cells $4, 3, 2$ and stops at the empty cell $2$, at the cost $3$.

**Example P4.6.60 (a full table minus one).** With $m = 3$ and keys with the sequences $(1,2,3)$ and $(1,3,2)$, the cells $1$ and $3$ are occupied. A new key with the sequence $(1, 3, 2)$ looks at the cells $1, 3, 2$, so the unsuccessful search costs $3 = m$, which is the largest possible cost.

The cost of a successful search is the cost that was paid when the key was inserted.

**Theorem P4.6.61 (insertion and search).** The successful search for a key costs exactly as many cells as the unsuccessful search that ended with its insertion. So the mean cost of a successful search for a uniformly chosen one of the $n$ keys is $\frac1n (U_0 + U_1 + \cdots + U_{n-1})$, where $U_i$ is the cost of the unsuccessful search for the new key when $i$ keys are in the table.

*Proof.* When the key was inserted its probe sequence met the cells $p_1, \dots, p_{t-1}$ occupied and the cell $p_t$ empty, and the key went into $p_t$, at the cost $t$. Since no key is removed the cells $p_1, \dots, p_{t-1}$ are still occupied by other keys and $p_t$ holds the key, so a later search along the same sequence stops at $p_t$ after $t$ cells. The mean follows by averaging over the keys, in the order of their insertion. $\square$

Lean: the project proves this as `TAOCP.S6_4.probes_put_of_vacant`, which says that a successful search after the insertion makes exactly as many probes as the unsuccessful search that preceded it.

**Example P4.6.62 (the two tables above).** In the first table the second key was inserted at the cost $2$, and a search for it costs $2$. In the second table a search for the key with the sequence $(1,3,2)$ costs $2$, because the cell $1$ is occupied and the key is in the cell $3$.

Two models of the probe sequences are standard: an idealized one that is easy to analyse, and the practical one that TAOCP Section 6.4 studies at length.

**Definition P4.6.63 (uniform probing).** In uniform probing the probe sequence of each key is a uniform random permutation of the $m$ cells (Chapter 5), and the sequences of different keys are independent. In the space of the $n + 1$ sequences of a table of $n$ keys and one new key there are $(m!)^{n+1}$ equally likely outcomes.

**Example P4.6.64 (three cells).** For $m = 3$ the six permutations of the cells $1, 2, 3$ are equally likely, so the first key goes into each of the three cells with the probability $\frac13$, namely into the first cell of its sequence. The second key looks at the cell of the first key first with the probability $\frac13$, and then goes to the second cell of its sequence, which is one of the other two cells with the probability $\frac12$ each.

**Example P4.6.65 (two keys in four cells).** For $m = 4$ and $n = 2$ the pair of sequences of two keys has $24^2 = 576$ outcomes. The set of the two occupied cells is each of the $\binom42 = 6$ pairs of cells with the probability $\frac16$, by a listing of the $576$ outcomes.

**Definition P4.6.66 (linear probing).** In linear probing the probe sequence of a key with the hash value $h$ is the cells $h, h+1, \dots, m, 1, \dots, h-1$, and the hash values of different keys are independent and uniform in $\{1, \dots, m\}$. So the cell after the cell $m$ is the cell $1$.

**Example P4.6.67 (five cells).** For $m = 5$ let the hash values be $3, 3, 4, 3$. The first key goes to the cell $3$ at the cost $1$. The second looks at $3, 4$ and goes to the cell $4$ at the cost $2$. The third has the hash value $4$ and looks at $4, 5$, so it goes to the cell $5$ at the cost $2$. The fourth looks at $3, 4, 5$ and then at the cell $1$, which is empty, at the cost $4$.

**Example P4.6.68 (four cells).** For $m = 4$ let the hash values be $1, 2, 3$. No key collides, the cells $1, 2, 3$ are occupied, and the unsuccessful search for a new key with the hash value $1$ looks at the cells $1, 2, 3, 4$ and costs $4$, while with the hash value $4$ it costs $1$.

Uniform probing has a short exact analysis.

**Theorem P4.6.69 (unsuccessful search under uniform probing).** Let $n < m$ keys be in the table and let $U$ be the cost of the unsuccessful search for a new key. Then $\Pr(U > k) = \binom nk / \binom mk$ for $k \ge 0$,
$$\mathrm{E}[U] = \frac{m+1}{m-n+1}, \qquad \mathrm{Var}[U] = \frac{(m+1) n (m-n)}{(m-n+1)^2 (m-n+2)}.$$
With $\alpha = \frac nm$, $\mathrm{E}[U] = \frac1{1 - \alpha} - \frac{n}{(m-n)(m-n+1)}$.

*Proof.* The occupied cells form a uniform $n$-subset. Indeed, relabeling the cells by a permutation $\pi$ in every probe sequence is a bijection of the space that keeps the uniform law, and it sends the occupied set $S$ to $\pi(S)$, so $\Pr(S = A)$ is the same for all sets $A$ of size $n$. The probe sequence of the new key is a uniform permutation, independent of $S$, so for a given $S$ the number of sequences of $k$ distinct cells that lie in $S$ is $\frac{n!}{(n-k)!}$ out of $\frac{m!}{(m-k)!}$. Now $U > k$ means that the first $k$ cells of the new sequence are occupied, so
$$\Pr(U > k) = \frac{n!/(n-k)!}{m!/(m-k)!} = \frac{n! (m-k)!}{m! (n-k)!} = \binom{m-k}{m-n} \Big/ \binom mn,$$
which is also $\binom nk / \binom mk$. By the tail sum (Theorem P4.3.30), $\mathrm{E}[U] = \sum_{k=0}^{n} \Pr(U > k)$. Put $r = m - n$. The hockey stick identity $\sum_{j=r}^{m} \binom jr = \binom{m+1}{r+1}$ gives $\sum_{k=0}^{n} \binom{m-k}{r} = \binom{m+1}{r+1}$, and $\binom{m+1}{r+1} / \binom mn = \frac{m+1}{r+1}$. So $\mathrm{E}[U] = \frac{m+1}{r+1}$.

For the variance use $\mathrm{E}[U^2] = \sum_{k \ge 0} (2k+1) \Pr(U > k)$, the tail sum for $U^2$: it follows from $U^2 = \sum_{k=0}^{U-1} (2k+1) = \sum_{k \ge 0} (2k+1) [U > k]$ by taking the mean of each term. Since $k = (m+1) - (m+1-k)$ and $(m+1-k) \binom{m-k}{r} = (r+1) \binom{m+1-k}{r+1}$,
$$\sum_{k=0}^{n} k \binom{m-k}{r} = (m+1) \binom{m+1}{r+1} - (r+1) \binom{m+2}{r+2},$$
by the hockey stick identity again, and the division by $\binom mn$ gives $\sum_k k \Pr(U > k) = \frac{(m+1)^2}{r+1} - \frac{(m+1)(m+2)}{r+2}$. Hence $\mathrm{E}[U^2] = \frac{2 (m+1)^2}{r+1} - \frac{2 (m+1)(m+2)}{r+2} + \frac{m+1}{r+1}$. Subtract $\mathrm{E}[U]^2 = \frac{(m+1)^2}{(r+1)^2}$ and put everything over $(r+1)^2 (r+2)$. The numerator is $(m+1)$ times $2(m+1)(r+1)(r+2) - 2(m+2)(r+1)^2 + (r+1)(r+2) - (m+1)(r+2)$, which expands to $m r - r^2 = r (m - r) = r n$. This is the stated variance.

For the last formula, $\frac1{1-\alpha} = \frac m{m-n}$ and $\frac m{r} - \frac{m+1}{r+1} = \frac{m (r+1) - (m+1) r}{r (r+1)} = \frac{m - r}{r(r+1)} = \frac n{r(r+1)}$. $\square$

Lean: the project proves the mean as `TAOCP.S6_4.mean_uCost` and `TAOCP.S6_4.meanU_eq`, for $N$ occupied cells among $M$ with all occupied sets equally likely. The variance is not stated.

**Example P4.6.70 (ten cells, five keys).** For $m = 10$ and $n = 5$, $\mathrm{E}[U] = \frac{11}6 = 1.833$ and $\mathrm{Var}[U] = \frac{11 \cdot 5 \cdot 5}{36 \cdot 7} = \frac{275}{252} = 1.091$. The value $\frac1{1 - \alpha} = 2$ is what a probe sequence of independent random cells would give, and the difference is $\frac{5}{5 \cdot 6} = \frac16$. The sequences without repeats waste no probe on a cell already tried.

**Example P4.6.71 (four cells, two keys).** For $m = 4$ and $n = 2$, $\Pr(U > 1) = \frac24$, $\Pr(U > 2) = \frac{1}{6}$ and $\Pr(U > 3) = 0$, so $\mathrm{E}[U] = 1 + \frac12 + \frac16 = \frac53$, as $\frac{m+1}{m-n+1} = \frac53$. The variance is $\frac{5 \cdot 2 \cdot 2}{9 \cdot 4} = \frac59$.

For $(m, n) = (3, 1), (3, 2), (4, 2), (4, 3), (5, 2)$ a list of all the outcomes gives the uniform law of the occupied set and the law, the mean and the variance of $U$ of the theorem, which is a useful test of the two hockey stick computations.

The average over all the keys follows from the theorem on insertion and search.

**Theorem P4.6.72 (successful search under uniform probing).** For $1 \le n \le m$ the mean cost of a successful search for a uniformly chosen key is
$$\frac{m+1}{n} \bigl( H_{m+1} - H_{m-n+1} \bigr),$$
and it lies between $\frac{m+1}{n} \ln \frac{m+2}{m-n+2}$ and $\frac{m+1}{n} \ln \frac{m+1}{m-n+1}$.

*Proof.* By the theorem on insertion and search and the mean of the previous theorem, the mean is $\frac1n \sum_{i=0}^{n-1} \frac{m+1}{m-i+1}$. The denominators $m - i + 1$ run over the integers from $m - n + 2$ to $m + 1$, so the sum is $(m+1)(H_{m+1} - H_{m-n+1})$. Since $\frac1j$ decreases, $\int_j^{j+1} \frac{dx}x \le \frac1j \le \int_{j-1}^j \frac{dx}x$, and adding over $j$ from $m - n + 2$ to $m + 1$ gives $\ln \frac{m+2}{m-n+2} \le H_{m+1} - H_{m-n+1} \le \ln \frac{m+1}{m-n+1}$. $\square$

Lean: the project proves this as `TAOCP.S6_4.meanSucc_eq`, for the mean over the keys in the order of their insertion.

**Example P4.6.73 (a full table of four cells).** For $m = n = 4$ the mean cost is $\frac54 (H_5 - H_1) = \frac54 \cdot \frac{137 - 60}{60} = \frac{77}{48}$. A listing of all the $24^4$ choices of four probe sequences gives the same value.

**Example P4.6.74 (a table that is nine tenths full).** For $m = 100$ and $n = 90$ the mean cost is $2.4435$, between the bounds $2.4016$ and $2.4882$. The expression $\frac{1}{\alpha} \ln \frac1{1 - \alpha}$ with $\alpha = 0.9$ is $2.5584$, which is the limit when $m \to \infty$ with fixed $\alpha$ and is $5\%$ too large for $m = 100$.

For linear probing the cost depends on how the keys cluster, and the exact analysis is harder. One quantity has a simple exact answer.

**Theorem P4.6.75 (the empty cells of linear probing).** In linear probing with $n \le m$ keys, each cell is empty with the probability $1 - \frac nm$.

*Proof.* Shifting every hash value by the same number $r$, modulo $m$, is a bijection of the uniform space of the hash sequences. By the rule of linear probing the table obtained from the shifted sequence is the table obtained from the original one with every cell shifted by $r$, since the rule looks only at the differences of cells. So each cell is empty with the same probability $\varepsilon$. Exactly $m - n$ cells are empty in every outcome, so by linearity $m \varepsilon = m - n$. $\square$

Lean: the project proves this as `TAOCP.S6_4.lp_empty_prob`, which counts the hash sequences that leave cell $0$ empty, and `TAOCP.S6_4.lp_empty_count`.

**Example P4.6.76 (ten cells).** With $m = 10$ and $n = 4$ keys each cell is empty with probability $0.6$. Fix $m = 3$ and $n = 2$ and list the nine hash sequences $(a, b)$. If $b = a$ or $b = a + 1$ the occupied cells are $a, a+1$ and the empty cell is $a + 2$. If $b = a - 1$ the occupied cells are $a, a - 1$ and the empty cell is $a + 1$. Over the nine sequences each of the three cells is empty exactly three times, so the probability is $\frac13 = 1 - \frac23$.

**Example P4.6.77 (four cells).** For $m = 4$ and $n = 2$ the cell $1$ is empty for the eight hash sequences $(2,2)$, $(2,3)$, $(2,4)$, $(3,2)$, $(3,3)$, $(3,4)$, $(4,2)$, $(4,3)$ out of $16$, which is the probability $\frac12 = 1 - \frac24$. The sequence $(4,4)$ is not among them, because the second key moves from the cell $4$ to the cell $1$.

The empty cells do not give the cost of a search, because the cost depends on the lengths of the runs of occupied cells. The cost can be found exactly for the first few values of $n$.

**Theorem P4.6.78 (unsuccessful search under linear probing, small cases).** Let $m \ge 3$ and let $U_n$ be the mean cost of the unsuccessful search for a new key with a uniform hash value, when $n$ keys are in the table. Then
$$U_0 = 1, \qquad U_1 = 1 + \frac1m, \qquad U_2 = 1 + \frac2m + \frac3{m^2}, \qquad U_{m-1} = \frac{m+1}2.$$

*Proof.* The cost is $1 + \sum_{t \ge 1} I_t$, where $I_t$ is the indicator that the first $t$ cells of the probe sequence of the new key are all occupied. For $n = 0$ the table is empty and the cost is $1$. For $n = 1$ the key sits in a cell, and the new key meets it with the probability $\frac1m$, so $U_1 = 1 + \frac1m$.

For $n = 2$, $\mathrm{E}[I_1] = \frac2m$ since the new hash value is uniform and independent of the table, and two of the $m$ cells are occupied. The event $I_2$ needs the occupied cells to be two neighbours $c, c + 1$ and the new hash value to be $c$. Let the first key be in the cell $a$. The second key goes to the cell $a + 1$ if its hash value is $a$ or $a + 1$, and to the cell $a - 1$ if its hash value is $a - 1$, and to a cell that is not a neighbour of $a$ otherwise. Since $m \ge 3$ the cells $a - 1, a + 1$ are two cells, and the occupied cells are neighbours with the probability $\frac3m$. So $\mathrm{E}[I_2] = \frac3m \cdot \frac1m$, and $I_3 = 0$ because only two cells are occupied. This gives $U_2$.

For $n = m - 1$ exactly one cell $e$ is empty, and by the theorem on the empty cells it is uniform. The cost of the new key with the hash value $h$ is the distance from $h$ to $e$ along the circle, plus one, and it is uniform on $\{1, \dots, m\}$ since $h$ is uniform. Its mean is $\frac{m+1}2$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.6.79 (five cells).** For $m = 5$, $U_1 = 1.2$, $U_2 = 1 + 0.4 + 0.12 = 1.52$ and $U_4 = 3$. Uniform probing gives $1.2$, $1.5$ and $3$ for $n = 1, 2, 4$. The two methods agree for $n = 1$, differ slightly for $n = 2$ and agree again at $n = m - 1$.

**Example P4.6.80 (ten cells).** For $m = 10$ linear probing has $U_5 = 1.9536$, $U_8 = 4.0221$ and $U_9 = 5.5$, and uniform probing has $1.8333$, $3.6667$ and $5.5$. The successful searches under linear probing, which average $U_0, \dots, U_{n-1}$ by the theorem on insertion and search, cost $1.2732$ for $n = 5$ and $1.7224$ for $n = 8$, against $1.2537$ and $1.6315$ for uniform probing.

For general $n$ the mean cost of linear probing has an exact formula as a finite sum, and when $n = \alpha m$ with a fixed load factor $\alpha < 1$ and $m \to \infty$ it tends to $\frac12 (1 + \frac1{(1 - \alpha)^2})$ for an unsuccessful search and to $\frac12 (1 + \frac1{1 - \alpha})$ for a successful one. These limits are stated here and not proved. The exact formula is derived in TAOCP Section 6.4, with the companion section on linear probing in C6, and the passage to the limit, which needs the asymptotics of sums of the type of Ramanujan's $Q$ function, is in P5 Chapter 6. No claim is made here about the size of the error for finite $m$. For $m = 10$ and $n = 5$ the formulas give $2.5$ and $1.5$ against the exact $1.9536$ and $1.2732$, which shows that a table of ten cells is far from the limit.

### Proof

The theorem on insertion and search uses that a table never loses a key, so the work of a search is fixed at the moment of insertion, and an average over the keys is an average of insertion costs. The theorems on uniform probing use that the occupied cells are a uniform subset of fixed size, which turns the tail $\Pr(U > k)$ into a ratio of two counts, and they reduce the mean and the variance to sums of binomial coefficients that the hockey stick identity evaluates. The theorem on the empty cells of linear probing uses the rotation of the circle of cells, together with the fact that the number of empty cells is not random. The small cases of linear probing write the cost as one plus a sum of indicators of runs of occupied cells.

### Examples

**Example P4.6.81 (an unsuccessful search of six cells).** For $m = 6$ and $n = 3$ the tail is $\Pr(U > k) = 1, \frac12, \frac15, \frac1{20}$ for $k = 0, 1, 2, 3$, so $\mathrm{E}[U] = 1 + \frac12 + \frac15 + \frac1{20} = \frac74$, which is $\frac{m+1}{m-n+1} = \frac74$.

**Example P4.6.82 (the two methods compared).** For $m = 8$ and $n = 6$ the unsuccessful search costs $3$ probes on average under uniform probing and $3.2171$ under linear probing, and the successful searches cost $1.4935$ and $1.5438$. The gap in the unsuccessful search is $0$, $0.0112$, $0.0391$, $0.0896$, $0.1624$, $0.2171$, $0$ for $n = 1, \dots, 7$, so it grows with the load and vanishes again at $n = m - 1$. The gap in the successful search is $0$, $0$, $0.0037$, $0.0126$, $0.0280$, $0.0504$, $0.0742$ for $n = 1, \dots, 7$. It is at most the gap in the unsuccessful search for $n \le 6$, because it is the average of the earlier unsuccessful gaps, and it keeps growing at $n = 7$ for the same reason: the earlier insertions paid for the clusters, and a successful search repeats their cost.

### Exercises

Exercises 1 and 2 deal with the law of the unsuccessful search, Exercises 3 and 4 with the successful search under uniform probing, Exercises 5 to 7 with the means and the variance, and Exercise 8 with linear probing.

1. [10] For $m = 6$ and $n = 3$ find the variance of the cost of an unsuccessful search under uniform probing, and the probabilities of the costs $1, 2, 3, 4$.
2. [M15] Prove that $\Pr(U = k) = \dfrac{n (n-1) \cdots (n-k+2)\,(m-n)}{m (m-1) \cdots (m-k+1)}$ for $k \ge 1$, and check that for $m = 4$ and $n = 2$ the three probabilities are $\frac12, \frac13, \frac16$.
3. [M20] (a) For $m = n = 3$ find the mean cost of a successful search under uniform probing and check it against the two logarithmic bounds. (b) For $m = 4$ and $n = 3$ show that the mean is $\frac{47}{36}$.
4. [M25] Let $n = \lfloor \alpha m \rfloor$ with $0 < \alpha < 1$. Prove that the mean cost of an unsuccessful search tends to $\frac1{1 - \alpha}$ and that of a successful search to $\frac1\alpha \ln \frac1{1 - \alpha}$ when $m \to \infty$.
5. [M22] Prove that under linear probing the mean cost of a successful search is $1 + \frac1{2m}$ for $n = 2$ and $1 + \frac1m + \frac1{m^2}$ for $n = 3$, and check the second value for $m = 4$, where it is $\frac{21}{16}$.
6. [M22] Probe sequences made of independent uniform cells give an unsuccessful search that is geometric with the success probability $1 - \alpha$. Compare its variance with the variance of the theorem for $m = 10$ and $n = 5$.
7. [M20] Prove $\mathrm{E}[U] = 1 + \frac n{m - n + 1}$ without the tail sum, by writing the cost as one plus the number of occupied cells that come before every empty cell in the probe sequence.
8. [M20] Explain why uniform probing and linear probing have the same mean cost of an unsuccessful search when $n = m - 1$, and check it for $m = 5$, where both give $3$.

### Lean

The project has a model of open addressing in `TAOCP.S6_4`, with the statements named in the theorems above for the insertion rule, the mean of uniform probing and the empty cells of linear probing. The variance of uniform probing and the cost of linear probing for a table of general size are not stated in the project. The theorem on the small cases of linear probing is not yet stated in the project.

### Notes and history

Linear probing was first analysed by Knuth in 1962, who found the limits quoted above. Uniform probing is the idealized model of TAOCP Section 6.4, where it serves as the yardstick for the practical methods. The full analysis of linear probing, with the exact distribution of the cost, is not given here. `SeFl13` Chapter 9 treats hashing with open addressing among its applications of words and mappings; the text follows it and TAOCP Section 6.4 with its own examples and exercises.
