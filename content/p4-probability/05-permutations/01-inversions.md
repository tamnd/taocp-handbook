---
title: Inversions, insertion and bubble sort
follows: "5.1.1"
sources: [GKP94, SeFl13, Knu98]
reads_with: [SeFl13:7.1, SeFl13:7.2, GKP94:8.2]
requires: [P2.8, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Inversions, insertion and bubble sort

### Statement

A sorting method that moves keys only a step at a time has to undo every pair of keys that stand in the wrong order, and it cannot do less. So the number of such pairs is a natural measure of how far a permutation is from sorted, and the average cost of the simplest sorting methods is its mean. Chapter 4 found the mean and the variance of this number through the product form of its series (Theorem P4.4.34), borrowing from Exercise 3.3-5 the fact that makes the product possible. This section proves that fact in a stronger form, as a bijection that records for every key how many larger keys stand to its left, and then spends it: on the exact law of the number of inversions, on the cost of straight insertion and on the cost of bubble sort.

**Definition P4.5.1 (inversion and inversion table).** Let $\sigma = \sigma_1 \sigma_2 \cdots \sigma_n$ be a permutation of $\{1, \dots, n\}$. An inversion of $\sigma$ is a pair of positions $i < j$ with $\sigma_i > \sigma_j$, and $\mathrm{inv}(\sigma)$ is the number of inversions. For a value $j$ with $1 \le j \le n$, let $b_j(\sigma)$ be the number of values larger than $j$ that stand to the left of $j$ in $\sigma$. The inversion table of $\sigma$ is $(b_1, \dots, b_n)$.

Every inversion has a smaller value on its right, and it is counted once, by that value, so $\mathrm{inv}(\sigma) = b_1 + \cdots + b_n$. Also $b_j \le n - j$, since only $n - j$ values exceed $j$.

Lean: the project defines the number of inversions as `TAOCP.S5_1_1.inv` and the table as `TAOCP.S5_1_1.invTable`, and proves `TAOCP.S5_1_1.inv_eq_sum_invTable` and the bound `TAOCP.S5_1_1.invTable_le`. Mathlib has no inversion table.

**Example P4.5.2 (a table).** For $\sigma = 3\,5\,1\,4\,2$ the value $1$ has the larger values $3, 5$ on its left, the value $2$ has $3, 5, 4$, the value $3$ has none, the value $4$ has $5$, and the value $5$ has none. So the table is $(2, 3, 0, 1, 0)$, with $b_j \le 5 - j$ in every place, and its sum is $6$. The six inversions are the position pairs of $(3,1), (3,2), (5,1), (5,4), (5,2), (4,2)$.

**Example P4.5.3 (the extremes).** The identity $1\,2 \cdots n$ has the table $(0, \dots, 0)$. The reversal $n \cdots 2\, 1$ has $b_j = n - j$ for every $j$, the largest value that the bound allows, so its table is $(n-1, n-2, \dots, 1, 0)$ and its number of inversions is $\binom n2$.

The tables of different permutations are different, and every table that respects the bounds occurs. This is the central fact.

**Theorem P4.5.4 (the inversion table).** The map $\sigma \mapsto (b_1, \dots, b_n)$ is a bijection from the permutations of $\{1, \dots, n\}$ onto the sequences with $0 \le b_j \le n - j$ for $1 \le j \le n$.

Lean: the project proves this bijection as `TAOCP.S5_1_1.invTableFin_bijective`.

The table is read off one value at a time, and the proof builds the permutation the same way, from the largest value down, because inserting a smaller value never changes the order of larger values among themselves.

*Proof.* Both sets have $n!$ elements, since the number of sequences is $(n)(n-1)\cdots(1)$, so it is enough to build a permutation from each table and to see that this construction inverts the map. Given $(b_1, \dots, b_n)$, start with the list $(n)$. For $j = n-1, n-2, \dots, 1$ in this order, insert $j$ into the current list, which holds the $n - j$ values larger than $j$, so that exactly $b_j$ of them stand to its left. This is possible in exactly one way, because $0 \le b_j \le n - j$ and the gaps of a list of $n-j$ items, counted from the left, are numbered $0, \dots, n-j$. The list that results is a permutation with the table $(b_1, \dots, b_n)$, since later insertions put smaller values into the list and leave the left-right order of the larger values, in particular the number of larger values on the left of $j$, as it was when $j$ was inserted. Conversely, the insertion of $j$ into a list that already has the larger values in the order they have in $\sigma$ is forced by $b_j(\sigma)$, so $\sigma$ is the list that its own table builds. Hence the map is onto, and since the two sets have the same size it is one to one. $\square$

**Example P4.5.5 (building from a table).** Take $n = 4$ and $(b_1, b_2, b_3, b_4) = (2, 0, 1, 0)$. Start with $(4)$. Insert $3$ with one larger value on its left: $(4, 3)$. Insert $2$ with none on its left: $(2, 4, 3)$. Insert $1$ with two on its left: $(2, 4, 1, 3)$. The permutation $2\,4\,1\,3$ has $3 = 2 + 0 + 1$ inversions, as it should, and its own table is $(2, 0, 1, 0)$.

**Example P4.5.6 (the count).** For $n = 3$ the tables are $(b_1, b_2, b_3)$ with $b_1 \in \{0,1,2\}$, $b_2 \in \{0, 1\}$ and $b_3 = 0$, which is six of them, and the permutations $123, 213, 132, 231, 312, 321$ have the tables $(0,0,0), (1,0,0), (0,1,0), (2,0,0), (1,1,0), (2,1,0)$ in this order. All six differ, as the theorem says.

Now probability enters. A uniform permutation puts the same weight $\frac1{n!}$ on every table, and the set of tables is a product of ranges.

**Theorem P4.5.7 (the law of the number of inversions).** Let $\sigma$ be a uniform permutation of $\{1, \dots, n\}$. The entries $b_1, \dots, b_n$ of its inversion table are independent, and $b_j$ is uniform on $\{0, 1, \dots, n - j\}$. The number $I_n = \mathrm{inv}(\sigma)$ has the series
$$G_{I_n}(z) = \prod_{m=1}^{n} \frac{1 + z + \cdots + z^{m-1}}{m},$$
the mean $\dfrac{n(n-1)}{4}$ and the variance $\dfrac{n(n-1)(2n+5)}{72}$.

Lean: the product form is `TAOCP.S5_1_1.genFun_eq_prod` and the mean is `TAOCP.S5_1_1.mean_inv`; the variance is not stated in the project.

The variance of a sum of independent variables is the sum of the variances, so the whole proof is the variance of one uniform variable.

*Proof.* By the theorem above each table has probability $\frac1{n!}$, and a table is an arbitrary point of a product of ranges of sizes $n, n-1, \dots, 1$. So $\Pr(b_1 = a_1, \dots, b_n = a_n) = \prod_j \frac{1}{n - j + 1}$ for every admissible $(a_j)$, and this is the product of the numbers $\Pr(b_j = a_j) = \frac1{n-j+1}$, which are the marginal probabilities (sum over the other coordinates, each of which ranges freely). That proves independence and uniformity. Since $I_n = \sum_j b_j$, Theorem P4.4.7 gives the series as the product of the series of the $b_j$, and as $j$ runs from $1$ to $n$ the number $m = n - j + 1$ runs from $n$ down to $1$. For the moments take $U$ uniform on $\{0, \dots, m - 1\}$. Then $\mathrm{E}[U] = \frac{m-1}{2}$ and $\mathrm{E}[U^2] = \frac1m \sum_{u=0}^{m-1} u^2 = \frac{(m-1)(2m-1)}{6}$, so
$$\mathrm{Var}[U] = \frac{(m-1)(2m-1)}{6} - \frac{(m-1)^2}{4} = \frac{(m-1)\bigl(2(2m-1) - 3(m-1)\bigr)}{12} = \frac{(m-1)(m+1)}{12} = \frac{m^2 - 1}{12}.$$
Add over $m = 1, \dots, n$. The means give $\sum_m \frac{m-1}{2} = \frac{n(n-1)}{4}$. For the variances, $\sum_{m=1}^n m^2 = \frac{n(n+1)(2n+1)}{6}$, so
$$\sum_{m=1}^{n} \frac{m^2-1}{12} = \frac1{12}\Bigl(\frac{n(n+1)(2n+1)}{6} - n\Bigr) = \frac{n(2n^2 + 3n - 5)}{72} = \frac{n(n-1)(2n+5)}{72},$$
because $2n^2 + 3n - 5 = (n-1)(2n+5)$. $\square$

The proof is that of Theorem P4.4.34, with the independence now derived from a bijection that is stated and proved here instead of being taken from an exercise.

**Example P4.5.8 (the law for six keys).** Multiplying out the six factors $1, 1+z, \dots, 1 + z + \cdots + z^5$ gives the counts of the permutations of $\{1, \dots, 6\}$ with $0, 1, \dots, 15$ inversions: $1, 5, 14, 29, 49, 71, 90, 101, 101, 90, 71, 49, 29, 14, 5, 1$, of sum $720$. A list of the $720$ permutations gives the same counts. The mean is $\frac{15}{2}$ and the variance is $\frac{6 \cdot 5 \cdot 17}{72} = \frac{85}{12}$, so the typical spread is about $2.7$ inversions around a mean of $7.5$.

The multiplication can be done one factor at a time, and then it is a recurrence for the counts.

**Theorem P4.5.9 (the counts of inversions).** Let $N_n(k)$ be the number of permutations of $\{1, \dots, n\}$ with $k$ inversions. Then $N_1(0) = 1$, and for $n \ge 2$
$$N_n(k) = \sum_{i=0}^{n-1} N_{n-1}(k - i),$$
with $N_{n-1}(k) = 0$ for $k < 0$. Also $N_n(k) = N_n\bigl(\binom n2 - k\bigr)$.

Lean: no statement in the project (not yet stated).

*Proof.* The generating polynomial $\sum_k N_n(k) z^k$ is $n!\,G_{I_n}(z)$, which is $(1 + z + \cdots + z^{n-1})$ times the same polynomial for $n - 1$. The coefficient of $z^k$ in the product is $\sum_{i=0}^{n-1} N_{n-1}(k - i)$, which is the recurrence. For the symmetry, reverse the permutation: $\sigma_1 \cdots \sigma_n \mapsto \sigma_n \cdots \sigma_1$. A pair of positions is an inversion of the reversed word exactly when it is not an inversion of $\sigma$, so $\mathrm{inv}$ becomes $\binom n2 - \mathrm{inv}$, and reversal is a bijection of the permutations. $\square$

**Example P4.5.10 (a row from the one before).** Row $n = 4$ is $1, 3, 5, 6, 5, 3, 1$, and row $5$ has $N_5(3) = N_4(3) + N_4(2) + N_4(1) + N_4(0) + N_4(-1) = 6 + 5 + 3 + 1 + 0 = 15$. The symmetry says that row $5$ reads the same backwards, with $N_5(4) = N_5(6) = 20$ and $N_5(5) = 22$ in the middle, and the sum $1 + 4 + 9 + 15 + 20 + 22 + 20 + 15 + 9 + 4 + 1$ is $120$.

**Example P4.5.11 (what the symmetry says about the mean).** Reversal sends $I_n$ to $\binom n2 - I_n$, so the law is symmetric about $\frac12 \binom n2 = \frac{n(n-1)}{4}$, which is the mean found above. The mean could therefore have been written down without any calculation, and only the variance needed work.

Chebyshev's inequality (Theorem P4.3.59) now says how reliably the mean predicts the cost. For $n = 100$ the mean is $2475$ and the variance is $\frac{100 \cdot 99 \cdot 205}{72} = 28187.5$, a standard deviation of about $168$. So $\Pr(|I_{100} - 2475| \ge 500) \le \frac{28187.5}{250000} \approx 0.113$, and a hundred random keys have between $1975$ and $2975$ inversions with probability at least $0.88$.

### Straight insertion

Straight insertion sorts a list by taking the keys from the second to the last and inserting each into the sorted prefix to its left, moving the larger prefix keys one place to the right.

**Example P4.5.12 (the loop of straight insertion).** Input: an array $a_1, \dots, a_n$ of distinct keys.

```
for j = 2 to n:
    x = a[j]; i = j - 1
    while i >= 1 and a[i] > x:
        a[i+1] = a[i]; i = i - 1      (one shift)
    a[i+1] = x
```

**Theorem P4.5.13 (the cost of straight insertion).** On a permutation $\sigma$ the algorithm makes exactly $\mathrm{inv}(\sigma)$ shifts. The number of comparisons of keys is $\mathrm{inv}(\sigma) + (n - 1) - (L'(\sigma) - 1)$, where $L'(\sigma)$ is the number of left-to-right minima of $\sigma$, that is, of positions whose key is smaller than all keys to its left. On a uniform permutation the number of shifts has the mean $\frac{n(n-1)}{4}$ and the variance $\frac{n(n-1)(2n+5)}{72}$, and the number of comparisons has the mean $\frac{n(n-1)}{4} + n - H_n$.

Lean: the project proves `TAOCP.S5_2_1.moves_eq_invs` (shifts equal inversions) and `TAOCP.S5_2_1.mean_moves` (the mean number of shifts); the comparisons are not stated.

The proof counts, for each key, what happens when it is the one inserted; the sum over keys is the inversion count because it is a count by the smaller member of each pair.

*Proof.* When the algorithm reaches $j$, the prefix $a_1, \dots, a_{j-1}$ holds the first $j-1$ keys of $\sigma$ in sorted order. The key $x = \sigma_j$ is shifted past exactly the prefix keys that exceed $x$, because the loop runs left through the prefix and stops at the first key that does not exceed $x$, and the prefix is sorted. These keys are the keys larger than $x$ that stand to the left of $x$ in $\sigma$, so the shifts at step $j$ number $b_x(\sigma)$, and over all steps (with the first key shifting nothing, since nothing stands to its left) the total is $\sum_x b_x = \mathrm{inv}(\sigma)$. For the comparisons, step $j$ compares $x$ with each of the $b_x$ keys it passes, and then with one more key that does not exceed $x$, unless $x$ has passed the whole prefix: when $b_x = j - 1$, the loop ends because $i$ reaches $0$ and no further comparison is made. So step $j$ costs $b_x + 1$ comparisons, except that it costs $b_x$ when $x$ is smaller than all of the $j - 1$ keys before it. The number of exceptions is the number of left-to-right minima at positions $2, \dots, n$, which is $L' - 1$ since position $1$ is always a minimum. Summing gives $\mathrm{inv} + (n - 1) - (L' - 1)$. The mean and the variance of the shifts are those of the theorem on the law of the number of inversions. For the comparisons, the map $\sigma_i \mapsto n + 1 - \sigma_i$ takes a permutation with $k$ left-to-right minima to one with $k$ left-to-right maxima, so $L'$ has the law of $L_n$ and $\mathrm{E}[L'] = H_n$ by Theorem P4.3.52. Linearity of the mean gives $\frac{n(n-1)}{4} + (n-1) - (H_n - 1) = \frac{n(n-1)}{4} + n - H_n$. $\square$

**Example P4.5.14 (one run).** Insert in the array $3\,5\,1\,4\,2$. Step $j = 2$ takes $5$, compares it with $3$, and shifts nothing. Step $3$ takes $1$ and shifts $5$ and $3$, two comparisons and no failure, because $1$ runs off the left end. Step $4$ takes $4$ and shifts $5$ with one comparison, then compares with $3$ and stops: two comparisons, one shift. Step $5$ takes $2$, shifts $5$, $4$ and $3$, compares with $1$ and stops: four comparisons, three shifts. The totals are $0 + 2 + 1 + 3 = 6$ shifts, the number of inversions found above, and $1 + 2 + 2 + 4 = 9$ comparisons, which is $6 + 4 - (2 - 1) = 9$ since the minima of $3\,5\,1\,4\,2$ are $3$ and $1$.

**Example P4.5.15 (the mean cost for ten keys).** For $n = 10$ the mean number of shifts is $\frac{10 \cdot 9}{4} = 22.5$, and the mean number of comparisons is $22.5 + 10 - H_{10} = 32.5 - \frac{7381}{2520} \approx 29.57$. The comparisons exceed the shifts by $n - H_n$, about $7$, so almost every insertion pays one comparison beyond the keys it passes; the exceptions, which are the new minima, are the only discount, and there are only $H_n - 1 \approx 1.9$ of them on average.

### Bubble sort

Bubble sort looks at the pairs of neighbours from left to right, exchanges every pair that is out of order, and repeats until a pass makes no exchange. A large key is carried to the right during a pass, and a small key moves left only one place, which is the whole story of its cost.

**Theorem P4.5.16 (the cost of bubble sort).** On a permutation $\sigma$ the total number of exchanges of neighbours made by bubble sort is exactly $\mathrm{inv}(\sigma)$. The number $R(\sigma)$ of passes that make at least one exchange equals $\max_j b_j(\sigma)$. For a uniform permutation of $\{1, \dots, n\}$ and $0 \le r \le n - 1$,
$$\Pr(R \le r) = \prod_{m=1}^{n} \frac{\min(m, r+1)}{m} = \frac{(r+1)!\,(r+1)^{n-r-1}}{n!}.$$

Lean: no statement in the project (not yet stated).

The first claim is that an exchange of neighbours that are out of order removes one inversion and nothing else. The second is that one pass lowers every positive entry of the inversion table by exactly one, and then the third is the law of a maximum of independent variables.

*Proof.* Exchange the neighbours at positions $i$ and $i+1$ when $a_i > a_{i+1}$. The relative order of these two keys is reversed, so that pair stops being an inversion. For any third key the positions relative to the two exchanged keys stay on the same side, so every other pair keeps its status. So one exchange lowers $\mathrm{inv}$ by exactly $1$, the final list is sorted and has no inversion, and the number of exchanges is $\mathrm{inv}(\sigma)$.

Now follow one pass, which compares the positions $(i, i+1)$ for $i = 1, \dots, n-1$ in this order. After the comparison at $i$, position $i+1$ holds the largest of the keys that stood in positions $1, \dots, i+1$ before the pass, because it holds the larger of the two keys compared and the left one was the largest of the first $i$; and position $i$ is not touched again. Take a key $x$ with $b_x > 0$. The pass has not touched its position before the comparison that has $x$ on the right, and then the left member is the largest key that was to the left of $x$, which exceeds $x$. So the two are exchanged and $x$ moves one place to the left, where it stays for the rest of the pass. Exactly one larger key, the one that was carried, has passed from the left of $x$ to the right of it, and no key passes $x$ in the other direction. So $b_x$ drops by $1$. A key $x$ with $b_x = 0$ is the maximum of the keys to its left; it is exchanged only with smaller keys, so its table entry stays $0$. Therefore a pass lowers each positive entry by $1$ and leaves zeros alone. It makes an exchange exactly when some entry is positive, so the number of passes with an exchange is the largest entry at the start, $R = \max_j b_j$.

For the law, the entries $b_j$ are independent and uniform on $\{0, \dots, n-j\}$, so with $m = n - j + 1$ ranging over $1, \dots, n$ the event $\{R \le r\}$ is the intersection of independent events, each of probability $\frac{\min(m, r+1)}{m}$. For $m \le r + 1$ the factor is $1$, and for $m \ge r + 2$ the factors are $\frac{r+1}{m}$, whose product over $m = r+2, \dots, n$ is $(r+1)^{n-r-1} \frac{(r+1)!}{n!}$. $\square$

**Example P4.5.17 (four keys).** For $n = 4$ the formula gives $\Pr(R \le 0) = \frac1{24}$, $\Pr(R \le 1) = \frac{2! \cdot 2^2}{24} = \frac{8}{24}$, $\Pr(R \le 2) = \frac{3! \cdot 3}{24} = \frac{18}{24}$ and $\Pr(R \le 3) = 1$. So $1, 7, 10, 6$ of the $24$ permutations need $0, 1, 2, 3$ passes with exchanges, and a list of the $24$ permutations with bubble sort run on each gives these four counts. Since $\mathrm{E}[R] = \sum_{r=0}^{n-1} \Pr(R > r)$ (Theorem P4.3.30), the mean is $3 - \frac{1 + 8 + 18}{24} = \frac{15}{8}$.

**Example P4.5.18 (five keys).** For $n = 5$ the values $\Pr(R \le r)$ are $\frac{1}{120}, \frac{16}{120}, \frac{54}{120}, \frac{96}{120}$ for $r = 0, \dots, 3$, and the mean is $4 - \frac{167}{120} = \frac{313}{120} \approx 2.61$. Bubble sort therefore uses on average $65$ percent of the largest number $n - 1 = 4$ of passes with exchanges, while its exchanges total only $\frac{n(n-1)}{4} = 5$ on average: the exchanges are exactly the shifts of insertion, but they are spread over many passes, and each pass pays $n - 1$ comparisons however little it does.

### Proof

The method of the section is a change of coordinates. A permutation is a complicated object, but its inversion table is a point of a product of intervals, and in those coordinates the uniform measure is a product measure. Two statistics then become simple: the number of inversions is a sum of the coordinates, and the number of useful passes of bubble sort is their maximum. The same is true of the number of left-to-right maxima in the coordinates of the relative ranks of Theorem P4.3.51, where it is a sum of indicators, and this is why the two products $\prod \frac{z + k - 1}{k}$ and $\prod \frac{1 + \cdots + z^{k-1}}{k}$ look alike. What a good coordinate system does not give is independence between two statistics that live in different coordinates: Exercise 5.1-8 shows that the number of inversions and the number of left-to-right maxima are not independent, although each is a sum of independent variables in its own coordinates.

### Examples

**Example P4.5.19 (the inverse permutation).** The inverse $\sigma^{-1}$ has the same number of inversions as $\sigma$, because a pair of values $u < v$ is an inversion of $\sigma^{-1}$ exactly when $v$ stands to the left of $u$ in $\sigma$, and that is an inversion of $\sigma$. For $\sigma = 2\,3\,1$ the inverse is $3\,1\,2$, and both have $2$ inversions. The permutation $3\,5\,1\,4\,2$ of the first example is its own inverse, so there the statement says nothing.

**Example P4.5.20 (a small count by tables).** The permutations of $\{1, \dots, n\}$ with exactly two inversions have tables with one entry equal to $2$, in a place $j \le n - 2$, or two entries equal to $1$, in two of the places $1, \dots, n-1$. There are $(n - 2) + \binom{n-1}{2} = \frac{(n-2)(n+1)}{2}$ of them. For $n = 6$ this is $14$, the third entry of row $6$ of the table above.

### Exercises

Exercises 1 and 2 use the table by hand, and Exercise 4 the symmetry. Exercises 3 and 5 prove statements about the law, and Exercise 6 is the sentinel version of insertion. Exercise 7 is the law of the passes of bubble sort for six keys, and Exercise 8 shows that two statistics that are sums of independent coordinates need not be independent.

1. [10] Find the inversion table of $6\,2\,5\,1\,4\,3$, and find the permutation of $\{1, \dots, 6\}$ whose table is $(3, 0, 2, 1, 1, 0)$.
2. [M15] Prove that the number of permutations of $\{1, \dots, n\}$ with exactly one inversion is $n - 1$, and that the number with exactly three inversions is $\frac{n(n^2 - 7)}{6}$ for $n \ge 3$. Check $n = 4$ and $n = 5$ against the table of counts.
3. [M20] Prove that $\mathrm{inv}(\sigma^{-1}) = \mathrm{inv}(\sigma)$ for every permutation. Show also that the entry $b_j(\sigma^{-1})$ is the number of entries to the right of position $j$ in $\sigma$ that are smaller than $\sigma_j$.
4. [M20] Prove that the reversal and the complement $\sigma_i \mapsto n + 1 - \sigma_i$ both send $\mathrm{inv}$ to $\binom n2 - \mathrm{inv}$, and that their composite preserves $\mathrm{inv}$. List the $6$ permutations of $\{1,2,3,4\}$ with exactly $3$ inversions, and say which of them the composite fixes.
5. [M25] Compute row $7$ of the table of counts from row $6$, check that the sum is $5040$, and check the variance $\frac{133}{12}$ from the row.
6. [M25] Suppose that a sentinel $a_0$ smaller than every key is placed in front of the array, so that the loop of straight insertion tests only $a[i] > x$. Find the number of comparisons as a function of $\mathrm{inv}$, its mean and its variance, and compute them for $n = 6$.
7. [M25] Find the law of $R$ for $n = 6$, the counts of permutations with $0, 1, \dots, 5$ passes with exchanges, and the mean.
8. [M25] For $n = 3$ list the pairs (number of inversions, number of left-to-right maxima) for the six permutations, and show that the two numbers are not independent. Show that they are not independent for every $n \ge 2$, by comparing $\Pr(I_n = 0, L_n = n)$ with the product $\Pr(I_n = 0) \Pr(L_n = n)$.

### Lean

The project defines the number of inversions of a permutation of `Fin n` and its inversion table, proves that the table is a bijection onto the product of the ranges $\{0, \dots, n - j\}$ and that the number of inversions is the sum of the entries, and from this the product form of the series and the mean $\frac{n(n-1)}{4}$. The fact of Example P4.5.19, that a permutation and its inverse have equally many inversions, is `TAOCP.S5_1_1.inv_symm`. It also proves that straight insertion on a list makes exactly as many shifts as there are inversions, and that the mean is $\frac{n(n-1)}{4}$. The variance of the number of inversions is not stated, and neither is the cost of bubble sort or the comparisons of insertion; the proofs above are the only proofs of these here. Mathlib has no inversion table, and no theorem of this section.

### Notes and history

The counts $N_n(k)$ are called the Mahonian numbers, after MacMahon. Straight insertion and bubble sort are in the early literature of sorting, and their analysis through inversions is in TAOCP Sections 5.2.1 and 5.2.2; the average number of passes of bubble sort is treated in Section 5.2.2, where the formula above for $\Pr(R \le r)$ is the starting point of the asymptotic study that belongs in P5. The text follows `SeFl13` Sections 7.1 and 7.2 for the inversion table and `GKP94` Section 8.2 for the moments, with own examples.
