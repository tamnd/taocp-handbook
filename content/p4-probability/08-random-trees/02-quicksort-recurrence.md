---
title: Quicksort and the recurrence for the mean and the variance
sources: [GKP94, MiUp17, SeFl13, Knu98]
reads_with: [SeFl13:1.5, SeFl13:6.1, SeFl13:6.3, MiUp17:2.5]
requires: [P2.2, P2.7, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Quicksort and the recurrence for the mean and the variance

### Statement

Quicksort sorts a file by choosing a pivot, splitting the other keys into those smaller and those larger than the pivot, and sorting the two parts in the same way. The splitting step is the root of a binary search tree, and the two recursive calls are its two subtrees. So the analysis of quicksort is the analysis of the random binary search tree of Section 8.1, seen through a recurrence instead of through the ancestors of a key. This section solves the recurrence for the mean by a summation factor, and then does what the recurrence for the variance needs: it finds the exact distribution of the depth of the last inserted key, which gives the toll of a first-order recurrence for the variance.

**Definition P4.8.34 (quicksort with the first key as pivot).** Let $\sigma$ be a sequence of $n$ distinct keys. If $n \le 1$ the sequence is sorted. If $n \ge 2$, the pivot is $\sigma_1$. Each of the other $n - 1$ keys is compared with the pivot, and the keys smaller than the pivot form the sequence $\sigma^-$ and the larger ones the sequence $\sigma^+$, each in the order of $\sigma$. The sorted file is the sorted $\sigma^-$, then the pivot, then the sorted $\sigma^+$. The number of comparisons is $C(\sigma) = 0$ for $n \le 1$ and
$$C(\sigma) = (n - 1) + C(\sigma^-) + C(\sigma^+) \quad (n \ge 2).$$

An implementation such as Algorithm Q of TAOCP Section 5.2.2 may use a few more comparisons in each call. The count here is the idealized one, with one comparison of every other key with the pivot, and Exercise 4 counts the calls.

**Example P4.8.35 (five keys).** For $\sigma = 3\,1\,4\,2\,5$ the pivot $3$ is compared with four keys, and $\sigma^- = 1\,2$, $\sigma^+ = 4\,5$. Each of these takes one more comparison, so $C(\sigma) = 4 + 1 + 1 = 6$.

**Example P4.8.36 (sorted keys).** For $\sigma = 1\,2\,3\,4\,5$ the pivot $1$ has $\sigma^- = \varnothing$ and $\sigma^+ = 2\,3\,4\,5$, and the same happens again for each call. So $C(\sigma) = 4 + 3 + 2 + 1 = 10$. Sorted input is the worst case.

The recursion of the definition is the recursion of the tree $T(\sigma)$ of Section 8.1, with the same sequences $\sigma^-$ and $\sigma^+$ for the two subtrees.

**Theorem P4.8.37 (comparisons and the path length).** For every sequence $\sigma$ of distinct keys, $C(\sigma) = I(T(\sigma))$, the internal path length of the binary search tree of $\sigma$.

Lean: the project defines quicksort with the first element as the pivot as `TAOCP.S5_2_2.quicksort` and proves that it sorts, as `TAOCP.S5_2_2.quicksort_perm` and `TAOCP.S5_2_2.quicksort_sorted`. It does not count the comparisons, so this identity is not stated.

*Proof.* The proof is by induction on the length $n$. For $n \le 1$ both sides are $0$. For $n \ge 2$ the tree $T(\sigma)$ has the subtrees $T(\sigma^-)$ and $T(\sigma^+)$, and each of the other $n - 1$ nodes is one level deeper in $T(\sigma)$ than in its own subtree. So $I(T(\sigma)) = (n - 1) + I(T(\sigma^-)) + I(T(\sigma^+))$, and by induction this is $(n - 1) + C(\sigma^-) + C(\sigma^+) = C(\sigma)$. $\square$

**Example P4.8.38 (five keys).** The tree of $3\,1\,4\,2\,5$ has the depths $0, 1, 1, 2, 2$, so $I = 6 = C(\sigma)$, the value found above.

**Example P4.8.39 (seven keys).** For $\sigma = 4\,7\,1\,9\,3\,8\,2$ the pivot $4$ has $\sigma^- = 1\,3\,2$ and $\sigma^+ = 7\,9\,8$, and $C = 6 + C(1\,3\,2) + C(7\,9\,8) = 6 + 3 + 3 = 12$. The depths in $T(\sigma)$ are $0, 1, 1, 2, 2, 3, 3$ for $4, 7, 1, 9, 3, 8, 2$, which also add up to $12$.

When $\sigma$ is a uniform permutation, the mean cost is the mean path length of Section 8.1. The recurrence gives a second proof, which does not use the ancestors, and which is the model for the variance.

**Theorem P4.8.40 (the mean number of comparisons).** Let $a_n = \mathrm{E}[C(\sigma)]$ for a uniform permutation $\sigma$ of $\{1, \dots, n\}$. Then $a_0 = a_1 = 0$ and
$$a_n = (n - 1) + \frac2n \sum_{k=0}^{n-1} a_k \quad (n \ge 1), \qquad a_n = 2(n+1)H_n - 4n.$$

Lean: the project states the recurrence as `TAOCP.S5_2_2.QuickRecurrence` and proves as `TAOCP.S5_2_2.quickRecurrence_iff` that it holds for exactly one sequence, the closed form `TAOCP.S5_2_2.quickMean`. The link between the recurrence and the comparisons of a random input is made for the search tree, as `TAOCP.S6_2_2.BTree.meanIpl_recurrence`.

*Proof.* By the theorem on the root in Section 8.1, given $\sigma_1 = r$ the sequences $\sigma^-$ and $\sigma^+$ have patterns that are uniform permutations of $r - 1$ and $n - r$ keys, and the cost depends only on the pattern. So $\mathrm{E}[C \mid \sigma_1 = r] = (n - 1) + a_{r-1} + a_{n-r}$, and averaging over the $n$ equally likely values of $r$, with $\sum_r a_{r-1} = \sum_r a_{n-r}$, gives the recurrence.

To solve it, multiply by $n$: $n a_n = n(n-1) + 2 \sum_{k<n} a_k$. The same equation for $n - 1$, valid for $n \ge 2$, is $(n-1)a_{n-1} = (n-1)(n-2) + 2\sum_{k<n-1} a_k$. Subtract, using $n(n-1) - (n-1)(n-2) = 2(n-1)$:
$$n a_n - (n-1) a_{n-1} = 2(n-1) + 2 a_{n-1}, \qquad\text{so}\qquad n a_n = (n+1) a_{n-1} + 2(n-1).$$
This also holds for $n = 1$, where it reads $a_1 = 2a_0$. Divide by $n$. The recurrence has the form of Theorem P2.2.14 with $T_n = a_n$ and the multiplier $r_n = \frac{n+1}{n}$, so that $P_n = \prod_{k=1}^n \frac{k+1}{k} = n + 1$. The summand is $d_n = \frac{2(n-1)}{n}$. Since $a_0 = 0$, the theorem gives
$$a_n = (n+1) \sum_{k=1}^n \frac{2(k-1)}{k(k+1)}.$$
The partial fractions are $\frac{2(k-1)}{k(k+1)} = \frac{4}{k+1} - \frac2k$. So the sum is $4(H_{n+1} - 1) - 2H_n = 2H_n + \frac{4}{n+1} - 4$, and
$$a_n = 2(n+1)H_n + 4 - 4(n+1) = 2(n+1)H_n - 4n. \qquad \square$$

**Example P4.8.41 (small files).** The values of $a_n$ for $n = 0, \dots, 6$ are $0, 0, 1, \frac83, \frac{29}{6}, \frac{37}{5}, \frac{103}{10}$. For $n = 5$ the recurrence gives $4 + \frac25 \bigl(0 + 0 + 1 + \frac83 + \frac{29}{6}\bigr) = 4 + \frac25 \cdot \frac{49}{6} = \frac{37}{5}$, and the closed form $12 H_5 - 20 = \frac{137}{5} - 20$ agrees.

**Example P4.8.42 (a thousand keys).** $a_{1000} = 2002 H_{1000} - 4000 \approx 10985.91$ comparisons, which is $10.99$ per key. A sorted file of the same size takes $499500$.

The same number comes from counting pairs, and this is a way to see why quicksort is fast: two keys are compared only when one of them is the first of all the keys between them.

**Theorem P4.8.43 (the pairs that are compared).** In quicksort of a uniform permutation of $\{1, \dots, n\}$ the keys $i < j$ are compared with each other with probability $\frac{2}{j - i + 1}$, and the comparison is made at most once.

Lean: no statement in the project (not yet stated).

*Proof.* A comparison is made between a pivot and a key in its subfile, and a key is in the subfile of the pivot exactly when the pivot is an ancestor of it. So $i$ and $j$ are compared exactly when one is an ancestor of the other. These two events are disjoint, and by the ancestor rule of Section 8.1 their probabilities are both $\frac{1}{j-i+1}$. A pair is compared at most once, since after the comparison the pivot is no longer in any subfile. $\square$

**Example P4.8.44 (neighbours and extremes).** Two keys $i$ and $i + 1$ that are neighbours in the sorted order are compared with probability $1$. They must be compared, because no other key can separate them. The keys $1$ and $n$ are compared with probability $\frac{2}{n}$, only if one of them is the first key.

**Example P4.8.45 (summing the pairs).** Summing $\frac{2}{j-i+1}$ over the $n - d$ pairs at the distance $d = j - i$, for $d = 1, \dots, n-1$, gives $2 \sum_{d=1}^{n-1} \frac{n - d}{d + 1} = 2 \sum_{d=1}^{n-1} \bigl(\frac{n+1}{d+1} - 1\bigr) = 2(n+1)(H_n - 1) - 2(n-1) = 2(n+1)H_n - 4n$.

The variance needs another idea. The root decomposition gives $\mathrm{Var}[C]$ in terms of the variances of the two parts and of the toll $n - 1$, which is a constant, but it also needs the covariances of the two parts' costs with the sizes of the parts, and these lead to a convolution of harmonic sums that is long to solve. The alternative is to build the tree by adding one key at a time. The last key $\sigma_n$ of $\sigma$ is inserted into the tree of the first $n - 1$ keys as a new leaf, and no other depth changes. So with $D_n$ the depth of $\sigma_n$ in $T(\sigma)$,
$$I(T(\sigma)) = I(T(\sigma_1 \cdots \sigma_{n-1})) + D_n.$$
The project proves this step as `TAOCP.S6_2_2.BTree.ipl_insert`. The tree of $\sigma_1 \cdots \sigma_{n-1}$ is that of its pattern $\pi$, a uniform permutation of $\{1, \dots, n-1\}$, and the rank $r$ of $\sigma_n$ among all $n$ keys is uniform on $\{1, \dots, n\}$ and independent of $\pi$, by Theorem P4.3.51 (the relative ranks $r_1, \dots, r_n$ are independent, $\pi$ is a function of $r_1, \dots, r_{n-1}$, and $r = r_n$). The new key falls into the gap $g = r - 1$ between the keys $g$ and $g + 1$ of the tree of $\pi$, which has $n$ gaps (the external nodes). Thus $D_n$ is the depth of the external node of the gap $r - 1$ in $T(\pi)$.

**Theorem P4.8.46 (the toll recurrence for the variance).** Let $v_n = \mathrm{Var}[I_n]$ for the random binary search tree of $n$ keys and let $s_n = \mathrm{Var}[D_n]$. Then $v_0 = v_1 = 0$ and for $n \ge 2$
$$v_n = \Bigl(1 + \frac2n\Bigr) v_{n-1} + s_n.$$

Lean: no statement in the project (not yet stated).

*Proof.* Write $I_n = I' + D_n$ with $I' = I(T(\pi))$, which has the law of $I_{n-1}$. Then $v_n = \mathrm{Var}[I'] + \mathrm{Var}[D_n] + 2\,\mathrm{Cov}[I', D_n]$. The conditional mean of $D_n$ given $\pi$ is the mean depth of an external node of $T(\pi)$ when the $n$ gaps are equally likely, and this is $\frac{E(T(\pi))}{n} = \frac{I' + 2(n-1)}{n}$ by the relation $E = I + 2m$ between the external and the internal path length of a tree with $m = n - 1$ nodes, which was proved in Section 8.1. So
$$\mathrm{Cov}[I', D_n] = \mathrm{Cov}\Bigl[I', \mathrm{E}[D_n \mid \pi]\Bigr] = \mathrm{Cov}\Bigl[I', \frac{I'}{n}\Bigr] = \frac{v_{n-1}}{n},$$
because $\mathrm{E}[I' D_n] = \mathrm{E}[I'\,\mathrm{E}[D_n \mid \pi]]$ and a constant added to one argument does not change a covariance. Therefore $v_n = v_{n-1} + s_n + \frac{2}{n} v_{n-1}$. $\square$

**Example P4.8.47 (four keys).** The values $v_2 = 0$ and $v_3 = \frac29$ follow from the trees: $I = 1$ always for $n = 2$, and for $n = 3$ the four paths have $I = 3$ and the two balanced trees have $I = 2$, so $\mathrm{E}[I^2] = \frac{4 \cdot 9 + 2 \cdot 4}{6} = \frac{22}{3}$ and $v_3 = \frac{22}{3} - \frac{64}{9} = \frac29$. The recurrence for $n = 4$ needs $s_4$, which is found in the next theorem.

**Example P4.8.48 (three keys).** For $n = 3$ the tree of the first two keys has $I' = 1$ whatever the pattern, so $I'$ is constant, the covariance is $0$ and $v_3 = s_3$. Each of the three gaps of that tree is equally likely, and their depths are $1, 2, 2$. So $\mathrm{Var}[D_3] = \frac{1 + 4 + 4}{3} - \bigl(\frac53\bigr)^2 = \frac{27 - 25}{9} = \frac29$, which is $v_3$.

The toll $s_n$ is the variance of one depth, and the depth of the last key has a distribution that is a product.

**Theorem P4.8.49 (the depth of the last key).** In a random binary search tree of $n \ge 2$ keys the depth $D_n$ of the key inserted last has the generating function
$$\prod_{k=1}^{n-1} \frac{k - 1 + 2z}{k + 1}.$$
So $D_n$ is the sum of $n - 1$ independent indicators with the probabilities $\frac{2}{k+1}$, $k = 1, \dots, n-1$. Its mean is $2H_n - 2$ and its variance is $s_n = 2H_n - 4H_n^{(2)} + 2$.

Lean: no statement in the project (not yet stated).

*Proof.* The idea is to condition on the value $r = \sigma_n$ of the last key, find a product for the two sides of $r$, and add over $r$ by Vandermonde's convolution. Given $\sigma_n = r$, the first $n - 1$ entries are the other keys in a uniform order, and by the ancestor rule the key $i < r$ is an ancestor of $r$ exactly when $i$ comes first among $i, \dots, r$. Since $r$ comes last, this means that $i$ comes first among $i, \dots, r-1$. Put $a = r - i$, $1 \le a \le r-1$. Reading the keys $r - 1, r - 2, \dots, 1$ in this order, the key $r - a$ is an ancestor exactly when it is smaller, in the order of arrival, than the $a - 1$ keys read before it. This is the event that it has relative rank $1$ among the first $a$ keys read, which has probability $\frac1a$, and by Theorem P4.3.51 these events are independent for $a = 1, \dots, r-1$. For the keys above $r$ the same argument gives independent events with the probabilities $\frac1b$, $b = 1, \dots, n - r$. The order of the keys below $r$ and the order of the keys above $r$ are independent, as in the proof of the theorem on the root in Section 8.1. So given $r$ the depth is a sum of independent indicators, with the generating function
$$\prod_{a=1}^{r-1} \frac{a - 1 + z}{a} \cdot \prod_{b=1}^{n-r} \frac{b - 1 + z}{b} = \binom{z + r - 2}{r - 1} \binom{z + n - r - 1}{n - r},$$
because $\prod_{a=1}^m \frac{a - 1 + z}{a} = \frac{z (z+1) \cdots (z + m - 1)}{m!} = \binom{z + m - 1}{m}$.

Average over the $n$ equally likely values of $r$ and put $m = r - 1$. By the upper negation $\binom{z + m - 1}{m} = (-1)^m \binom{-z}{m}$, and Vandermonde's convolution (Theorem P2.7.5), which holds for real upper arguments,
$$\frac1n \sum_{m=0}^{n-1} \binom{z+m-1}{m} \binom{z + n - m - 2}{n - 1 - m} = \frac{(-1)^{n-1}}{n} \sum_{m=0}^{n-1} \binom{-z}{m}\binom{-z}{n-1-m} = \frac{(-1)^{n-1}}{n} \binom{-2z}{n-1}.$$
The upper negation again gives $(-1)^{n-1}\binom{-2z}{n-1} = \binom{2z + n - 2}{n - 1} = \frac{2z (2z + 1) \cdots (2z + n - 2)}{(n-1)!}$. With the factor $\frac1n$ the denominator is $n! = \prod_{k=1}^{n-1}(k+1)$, so the generating function is $\prod_{k=1}^{n-1}\frac{k - 1 + 2z}{k+1}$. Each factor is $\frac{k-1}{k+1} + \frac{2}{k+1} z$, the generating function of an indicator with the probability $\frac{2}{k+1}$. The mean is $\sum_{k=1}^{n-1}\frac{2}{k+1} = 2(H_n - 1)$, and the variance is $\sum_{k=1}^{n-1} \frac{2}{k+1}\bigl(1 - \frac{2}{k+1}\bigr) = 2(H_n - 1) - 4(H_n^{(2)} - 1)$. $\square$

**Example P4.8.50 (four and five keys).** For $n = 4$ the product is $\frac{2z}{2} \cdot \frac{1 + 2z}{3} \cdot \frac{2 + 2z}{4} = \frac{z + 3z^2 + 2z^3}{6}$, so the last key has the depth $1, 2, 3$ with the probabilities $\frac16, \frac12, \frac13$. A list of the $24$ permutations gives $4, 12, 8$ out of $24$. The mean is $\frac{13}{6} = 2H_4 - 2$ and $s_4 = \frac{31}{6} - \frac{169}{36} = \frac{17}{36}$. For $n = 5$ the probabilities of the depths $1, 2, 3, 4$ are $\frac1{10}, \frac{11}{30}, \frac25, \frac2{15}$, which are the counts $12, 44, 48, 16$ out of $120$.

**Example P4.8.51 (the recurrence at four keys).** With $v_3 = \frac29$ and $s_4 = \frac{17}{36}$, the toll recurrence gives $v_4 = \frac32 \cdot \frac29 + \frac{17}{36} = \frac13 + \frac{17}{36} = \frac{29}{36}$.

The recurrence of the toll theorem is of the first order, and the summation factor of Theorem P2.2.14 solves it.

**Theorem P4.8.52 (the variance of the number of comparisons).** For every $n \ge 0$,
$$\mathrm{Var}[C_n] = 7n^2 + 13n - 2(n+1) H_n - 4(n+1)^2 H_n^{(2)}.$$

Lean: no statement in the project (not yet stated).

*Proof.* The recurrence $v_n = \frac{n+2}{n} v_{n-1} + s_n$ has the multiplier $r_n = \frac{n+2}{n}$, and $P_n = \prod_{k=1}^n \frac{k+2}{k} = \frac{(n+1)(n+2)}{2}$, so Theorem P2.2.14 gives $v_n = (n+1)(n+2) \sum_{k=1}^n \frac{s_k}{(k+1)(k+2)}$. The sum can be evaluated with harmonic sums, but it is shorter to check that the right side of the theorem satisfies the recurrence and the initial value, since these determine $v_n$.

Let $w_n = P(n) - 2(n+1)H_n - 4(n+1)^2 H_n^{(2)}$ with $P(n) = 7n^2 + 13n$. Then $w_0 = 0$ and $w_1 = 20 - 4 - 16 = 0$. For $n \ge 2$ compute $w_n - \frac{n+2}{n} w_{n-1}$ in three parts, using $H_n = H_{n-1} + \frac1n$ and $H_n^{(2)} = H_{n-1}^{(2)} + \frac1{n^2}$.

The harmonic part: $-2(n+1)H_n + 2(n+2) H_{n-1} = 2 H_{n-1} - \frac{2(n+1)}{n} = 2H_n - \frac2n - \frac{2n+2}{n} = 2H_n - 2 - \frac4n$.

The second harmonic part: $-4(n+1)^2 H_n^{(2)} + 4n(n+2) H_{n-1}^{(2)} = -4 H_{n-1}^{(2)} - \frac{4(n+1)^2}{n^2} = -4H_n^{(2)} + \frac4{n^2} - \frac{4(n+1)^2}{n^2} = -4 H_n^{(2)} - 4 - \frac8n$.

The polynomial part: $P(n - 1) = 7n^2 - n - 6$, and $\frac{n+2}{n}(7n^2 - n - 6) = 7n^2 + 13n - 8 - \frac{12}{n}$, so $P(n) - \frac{n+2}{n}P(n-1) = 8 + \frac{12}{n}$.

The sum of the three parts is $2H_n - 4H_n^{(2)} + (-2 - 4 + 8) + \frac{-4 - 8 + 12}{n} = 2H_n - 4H_n^{(2)} + 2 = s_n$. So $w_n$ satisfies the recurrence and $w_0 = v_0$, hence $w_n = v_n$ for all $n$. $\square$

**Example P4.8.53 (exact values).** The values of $\mathrm{Var}[C_n]$ for $n = 2, \dots, 9$ are $0, \frac29, \frac{29}{36}, \frac{46}{25}, \frac{3049}{900}, \frac{60574}{11025}, \frac{160599}{19600}, \frac{182789}{15876}$. For $n = 5$ the formula gives $175 + 65 - 12 H_5 - 144 H_5^{(2)} = 240 - \frac{137}{5} - \frac{5269}{25} = \frac{46}{25}$. A list of all permutations for each $n \le 9$ gives the same means $0, 1, \frac83, \frac{29}{6}, \frac{37}{5}, \frac{103}{10}, \frac{472}{35}, \frac{2369}{140}, \frac{2593}{126}$ and the same variances.

**Example P4.8.54 (a thousand keys).** $\mathrm{Var}[C_{1000}] \approx 409117.77$, a standard deviation of $639.6$, which is $5.8$ percent of the mean $10985.91$. By Chebyshev's inequality (Theorem P4.3.59), the cost differs from the mean by $1000$ or more with probability at most $0.409$, and by $2000$ or more with probability at most $0.103$. So the mean depth of a node is within $2$ of $10.99$ with probability at least $0.897$.

The closed form has an asymptotic form that needs two limits quoted from other volumes: $H_n = \ln n + \gamma + O(\frac1n)$ (Theorem P2.9.7) and $H_n^{(2)} = \frac{\pi^2}{6} - \frac1n + O(\frac1{n^2})$, which follows from the value $\zeta(2) = \frac{\pi^2}{6}$ (Theorem P2.9.32) and from $\frac1{n+1} \le \sum_{k>n} \frac{1}{k^2} \le \frac1n$.

**Corollary P4.8.55 (the size of the fluctuation).** As $n \to \infty$,
$$\mathrm{E}[C_n] = 2n \ln n + (2\gamma - 4) n + 2 \ln n + O(1), \qquad \mathrm{Var}[C_n] = \Bigl(7 - \frac{2\pi^2}{3}\Bigr) n^2 - 2n \ln n + \Bigl(17 - \frac{4\pi^2}{3} - 2\gamma\Bigr) n + O(\log n).$$
The standard deviation is $\sqrt{7 - 2\pi^2/3}\; n + O(\log n) \approx 0.648\,n$. Hence $C_n / \mathrm{E}[C_n] \to 1$ in probability.

Lean: no statement in the project (not yet stated).

*Proof.* In $\mathrm{E}[C_n] = 2(n+1)H_n - 4n$ substitute the expansion of $H_n$ and collect $2(n+1)(\ln n + \gamma) - 4n + O(1)$. For the variance, $-2(n+1)H_n = -2n \ln n - 2\gamma n + O(\log n)$, and $-4(n+1)^2 H_n^{(2)} = -4(n+1)^2\bigl(\frac{\pi^2}{6} - \frac1n + O(n^{-2})\bigr) = -\frac{2\pi^2}{3} (n^2 + 2n) + 4n + O(1)$. Adding $7n^2 + 13n$ gives the stated form, with the error of the order of the term $2 \ln n$ that was dropped. Since $7 - \frac{2\pi^2}{3} \approx 0.4203$ is positive, the standard deviation is of the order $n$, and the mean is of the order $n \ln n$. By Chebyshev's inequality $\Pr(|C_n - \mathrm{E}[C_n]| \ge \varepsilon\,\mathrm{E}[C_n]) \le \frac{\mathrm{Var}[C_n]}{\varepsilon^2 \mathrm{E}[C_n]^2} = O\bigl(\frac{1}{\varepsilon^2 \ln^2 n}\bigr) \to 0$. $\square$

**Example P4.8.56 (the error of the three terms).** For $n = 100$, $1000$ and $10000$ the three terms $\bigl(7 - \frac{2\pi^2}{3}\bigr)n^2 - 2n\ln n + \bigl(17 - \frac{4\pi^2}{3} - 2\gamma\bigr) n$ exceed $\mathrm{Var}[C_n]$ by $11.9$, $16.5$ and $21.2$. The excess grows by about $4.6 = 2 \ln 10$ for each factor of $10$, as the term $-2 \ln n$ that was dropped predicts.

**Example P4.8.57 (the relative fluctuation).** The ratio of the standard deviation to the mean is $0.058$ for $n = 1000$. By the corollary it is about $\frac{0.648}{2 \ln n + 2\gamma - 4}$, which is $0.059$ for $n = 1000$ and $0.026$ for $n = 10^6$. It falls slowly, since it is of the order $\frac1{\ln n}$.

The corollary is the first step of a finer description. The scaled variable $(C_n - \mathrm{E}[C_n])/n$ converges in distribution to a limit that is not normal, a result of Régnier and of Rösler that is outside this volume.

### Proof

The solution of the first recurrence by a summation factor is the method of P2 Chapter 2, and its role here is to remove the sum $\sum a_k$ by one subtraction before the factor is applied. The variance needs two steps that the mean does not. The first is a different decomposition of the tree, by the last key and not by the first, because the cost of a tree is then the cost of a smaller tree plus the depth of one new leaf, and the toll is a single depth instead of a convolution of two subtree costs. The second is the covariance step: the conditional mean of the toll given the smaller tree is a linear function of its path length, so the covariance is a fixed multiple of the variance, and the recurrence stays of the first order.

### Examples

**Example P4.8.58 (the same mean from the toll).** The depth of the last key has the mean $2H_n - 2$, so $\mathrm{E}[I_n] = \sum_{k=1}^n (2H_k - 2) = 2\bigl((n+1)H_n - n\bigr) - 2n = 2(n+1)H_n - 4n$, which is the mean of Section 8.1. This is the proof of the mean by the insertion process, and it needs only the sum of Theorem P2.9.13.

**Example P4.8.59 (the size of the toll).** For $n = 1000$ the toll has the mean $2H_{1000} - 2 \approx 12.97$ and the variance $s_{1000} \approx 10.39$, a standard deviation of $3.2$. A single depth fluctuates by a few levels, while the total $C_n$ has a standard deviation of $640$. The fluctuation of the total is not the sum of the fluctuations of $1000$ independent tolls, which would give $\sqrt{\sum_{k \le 1000} s_k} \approx 92$. It is larger because the tolls are positively correlated through the shape of the tree, and this is the factor $1 + \frac2n$ of the recurrence, which compounds over the $n$ steps to a factor of order $n^2$ in the variance.

### Exercises

Exercise 1 is a hand run, and its tree gives a second count of the same comparisons. In Exercise 2 exact fractions keep the check honest. Exercise 3 asks why a random pivot removes the assumption on the input, and the key is that each choice of pivot plays the role of the first key of a uniform order. In Exercise 4 a call on a subfile of two or more keys is a node that is not a leaf, so the leaves of Exercise 8.1-3 do the work. Exercises 5 and 6 rerun the two theorems on the variance at $n = 5$, and Exercise 7 is the covariance computation of the pair indicators at $n = 4$, a different route to the same $\frac{29}{36}$. Exercise 8 needs only the closed form and two inequalities for the harmonic numbers.

1. [10] Run quicksort with the first key as the pivot on $6\,2\,9\,4\,1\,8\,3\,7\,5$. Give the number of comparisons from the recursion of the definition, and again as the path length of the tree.
2. [M15] Compute $a_n = 2(n+1)H_n - 4n$ and $\mathrm{Var}[C_n]$ from the closed form for $n = 5$ and check them against the values in the table of the examples. Then compute the mean for $n = 10$.
3. [M20] A randomized quicksort chooses the pivot of every subfile uniformly among the keys of the subfile, independently of everything else. Show that for any fixed input of $n$ distinct keys the number of comparisons has the same distribution as $C(\sigma)$ for a uniform permutation $\sigma$, and so the mean and the variance are the values of this section.
4. [M20] Quicksort makes one call on a subfile of two or more keys for each partitioning step. Prove that for a uniform permutation of $n \ge 2$ keys the mean number of these calls is $\frac{2n-1}{3}$, using Exercise 8.1-3, and find the mean number of calls on subfiles of at most one key if every partitioning call makes a call on both of its parts, even when a part is empty.
5. [M20] Find the generating function of the depth of the last key for $n = 5$, expand it, and check the mean $2H_5 - 2$ and the variance $s_5$ against the expansion.
6. [M25] Use the toll recurrence to find $\mathrm{Var}[C_5]$ from $v_4$ and $s_5$, and check it against $\frac{46}{25}$.
7. [M25] The number of comparisons is the sum of the indicators $X_{ij}$ of the compared pairs. For $n = 4$ find $\mathrm{Var}[C_4]$ from the variances and the covariances of the three indicators that are not constant, and check that the value is $\frac{29}{36}$. Which pairs have an indicator that is constant?
8. [HM22] Prove that $\mathrm{Var}[C_n] \le 0.43\,n^2$ for $n \ge 500$, using $H_n \ge 0$ and the bound $H_n^{(2)} \ge \frac{\pi^2}{6} - \frac1n$.

### Lean

The project defines quicksort as `TAOCP.S5_2_2.quicksort` and proves that it returns a sorted rearrangement of its input (`TAOCP.S5_2_2.quicksort_perm`, `TAOCP.S5_2_2.quicksort_sorted`). It states the recurrence for the mean as `TAOCP.S5_2_2.QuickRecurrence`, with the closed form `TAOCP.S5_2_2.quickMean`, and proves `TAOCP.S5_2_2.quickRecurrence_iff`, which says that the closed form is the only solution. For the random search tree it finds the mean path length by the decomposition by the last key, `TAOCP.S6_2_2.BTree.ipl_insert`, which is the decomposition of the toll theorem, and deduces that the mean satisfies the recurrence, `TAOCP.S6_2_2.BTree.meanIpl_recurrence`. The pairs that are compared, the depth of the last key, the toll recurrence and the variance are not stated. Mathlib has the harmonic numbers `harmonic` with `harmonic_succ`, and the variance of a real random variable as `ProbabilityTheory.variance`. The solution of a recurrence by a summation factor is not in Mathlib in this form.

### Notes and history

Hoare introduced quicksort in 1961 and published the algorithm in 1962. The mean number of comparisons, $2(n+1)H_n - 4n$ up to the exact form of the partitioning, is derived in TAOCP Section 5.2.2 by a generating function that solves the recurrence as a differential equation. The solution here is by a summation factor, as in `GKP94`. Counting the compared pairs through the ancestors is the argument of `MiUp17` Section 2.5 in outline. The limiting distribution of $(C_n - \mathrm{E}[C_n])/n$ was shown to exist by Régnier in 1989, and Rösler in 1991 gave the equation that it satisfies. The text follows `SeFl13` Sections 1.5 and 6.3 in outline, with its own proofs and examples.
