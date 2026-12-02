---
title: Sums of floors
sources: [Knu97, GKP94]
reads_with: [GKP94:3.5, GKP94:3.3]
requires: [P1, P2.1, P2.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Sums of floors

### Statement

A sum of floors looks hard, because the floor has no algebra of its own. Yet such sums decide how an input is split among parts, how often a loop runs and how a congruential generator spreads its values. This section does it for four kinds of sums, with three methods. A sum can be shown to be periodic and then checked on one period. A floor can be written as a count, $\lfloor y \rfloor = \sum_{1 \le j \le y} 1$ for $y \ge 0$, and the order of summation changed. A floor $\lfloor (a + b)/m \rfloor$ with an integer $a$ can be split by the remainder of $a$. Splitting $n$ into nearly equal parts is the recurrence of merge sort, and the sum of $\lfloor (nk + x)/m \rfloor$ serves the analysis of hashing and of random number generators.

**Theorem P2.4.59 (Hermite's identity).** For each real $x$ and each integer $n \ge 1$,

$$\sum_{0 \le k < n} \Bigl\lfloor x + \frac{k}{n} \Bigr\rfloor = \lfloor nx \rfloor.$$

Lean: `Int.sum_floor_add_div` states `∑ i ∈ Finset.range n, ⌊x + i / n⌋ = ⌊n * x⌋` in each linearly ordered field with a floor (proved in Mathlib).

*Proof.* The idea is periodicity: both sides jump by $1$ at the same places, so their difference does not change when $x$ moves by $\frac{1}{n}$, and it can be checked on one short interval. Let $g(x)$ be the left side minus the right side. Replace $x$ by $x + \frac{1}{n}$. On the left, the term with index $k$ becomes the term with index $k + 1$ for $k < n - 1$, and the last term becomes $\lfloor x + 1 \rfloor = \lfloor x \rfloor + 1$, which is the old first term plus $1$. So the left side grows by $1$. On the right, $\lfloor nx + 1 \rfloor = \lfloor nx \rfloor + 1$, which also grows by $1$. So $g(x + \frac{1}{n}) = g(x)$, and $g$ has period $\frac{1}{n}$. For $0 \le x < \frac{1}{n}$, each term $x + \frac{k}{n}$ lies in $[0, 1)$ and $nx$ lies in $[0, 1)$, so all the floors are $0$ and $g(x) = 0$. Each real $x$ differs from a number in $[0, \frac{1}{n})$ by an integer multiple of $\frac{1}{n}$, namely $\frac{1}{n}\lfloor nx \rfloor$. So $g = 0$ everywhere. $\square$

**Example P2.4.60.** For $x = 0.7$ and $n = 3$ the three terms are $\lfloor 0.7 \rfloor + \lfloor 1.0\overline{3} \rfloor + \lfloor 1.3\overline{6} \rfloor = 0 + 1 + 1 = 2$, and $\lfloor 2.1 \rfloor = 2$. For $n = 2$ the identity reads $\lfloor x \rfloor + \lfloor x + \frac{1}{2} \rfloor = \lfloor 2x \rfloor$. So $\lfloor x + \frac{1}{2} \rfloor$, the integer nearest to $x$ (with ties rounded up), equals $\lfloor 2x \rfloor - \lfloor x \rfloor$.

With $x = n/m$, Hermite's identity says how an integer $n$ divides into $m$ parts that differ by at most one.

**Theorem P2.4.61 (splitting into nearly equal parts).** Let $n$ be an integer and $m \ge 1$ an integer. Then

$$n = \sum_{0 \le k < m} \Bigl\lfloor \frac{n + k}{m} \Bigr\rfloor = \sum_{0 \le k < m} \Bigl\lceil \frac{n - k}{m} \Bigr\rceil.$$

The $m$ parts $\lfloor (n + k)/m \rfloor$ are in increasing order. Each part is $\lfloor n/m \rfloor$ or $\lceil n/m \rceil$, and exactly $n \bmod m$ of them are equal to $\lfloor n/m \rfloor + 1$.

Lean: `Int.sum_range_add_ediv` states `∑ i ∈ Finset.range n, (m + i) / n = m` for `0 < n`, with the integer division (proved in Mathlib).

*Proof.* The sum is Hermite's identity, and the size of the parts comes from the remainder of $n$. Hermite's identity with $x = n/m$ and $m$ terms gives $\sum_{0 \le k < m} \lfloor n/m + k/m \rfloor = \lfloor n \rfloor = n$. For the ceilings, $\lceil (n - k)/m \rceil = -\lfloor (-n + k)/m \rfloor$ by part 5 of the basic laws of Section 4.2, and the first form for $-n$ gives the sum $-(-n) = n$. For the parts, write $n = qm + r$ with $q = \lfloor n/m \rfloor$ and $0 \le r < m$. Then $\lfloor (n + k)/m \rfloor = q + \lfloor (r + k)/m \rfloor$, and $0 \le r + k < 2m$, so the part is $q + [k \ge m - r]$. The parts increase with $k$, and exactly $r$ of the indices $0 \le k < m$ satisfy $k \ge m - r$. If $r = 0$, all parts are $q = n/m$; if $r > 0$, the parts are $q$ and $q + 1 = \lceil n/m \rceil$. $\square$

**Example P2.4.62.** Splitting $17$ into $5$ parts gives $\lfloor 17/5 \rfloor = 3$, $\lfloor 18/5 \rfloor = 3$, $\lfloor 19/5 \rfloor = 3$, $\lfloor 20/5 \rfloor = 4$ and $\lfloor 21/5 \rfloor = 4$. The sum is $17$, and $17 \bmod 5 = 2$ of the parts are $4$. For $m = 2$ the theorem says $\lfloor n/2 \rfloor + \lceil n/2 \rceil = n$, the split of merge sort.

The next summand is not linear in $k$, and the counting method evaluates it.

**Theorem P2.4.63 (sum of square roots).** For each integer $n \ge 0$, with $a = \lfloor \sqrt{n} \rfloor$,

$$\sum_{0 \le k < n} \lfloor \sqrt{k} \rfloor = na - \frac{a(a+1)(2a+1)}{6} = na - \frac{a^3}{3} - \frac{a^2}{2} - \frac{a}{6}.$$

Lean: the summand is `Nat.sqrt k`, by `Real.floor_real_sqrt_eq_nat_sqrt` (proved in Mathlib); the sum is not yet stated in Lean.

*Proof.* Write each floor as a count and swap the order of summation. For $k \ge 0$, $\lfloor \sqrt{k} \rfloor$ is the number of integers $j \ge 1$ with $j \le \sqrt{k}$, that is with $j^2 \le k$. So

$$\sum_{0 \le k < n} \lfloor \sqrt{k} \rfloor = \sum_{0 \le k < n} \sum_{j \ge 1} [j^2 \le k] = \sum_{j \ge 1} \sum_{0 \le k < n} [j^2 \le k].$$

The inner sum counts the integers $k$ with $j^2 \le k < n$. There are $n - j^2$ of them when $j^2 \le n$, that is when $j \le a$, and none when $j > a$. So the sum is $\sum_{1 \le j \le a} (n - j^2) = na - \frac{a(a+1)(2a+1)}{6}$, by the sum of squares of Chapter 3. $\square$

**Example P2.4.64.** For $n = 10$, $a = 3$. The terms $\lfloor \sqrt{k} \rfloor$ for $k = 0, \ldots, 9$ are $0, 1, 1, 1, 2, 2, 2, 2, 2, 3$, with the sum $16$. The formula gives $30 - \frac{3 \cdot 4 \cdot 7}{6} = 30 - 14 = 16$.

The last sum has a linear numerator, and $\gcd(m, n)$ decides how many different remainders $nk \bmod m$ occur.

**Theorem P2.4.65 (sum of floors of a linear function).** Let $m \ge 1$ and $n$ be integers, let $x$ be real, and let $d = \gcd(m, n)$. Then

$$\sum_{0 \le k < m} \Bigl\lfloor \frac{nk + x}{m} \Bigr\rfloor = d \Bigl\lfloor \frac{x}{d} \Bigr\rfloor + \frac{(m-1)(n-1)}{2} + \frac{d - 1}{2}.$$

Lean: not yet stated in Lean; the case $n = 1$ is a case of Hermite's identity, `Int.sum_floor_add_div` (proved in Mathlib).

*Proof.* Split off the integer part of $nk/m$ and use the remainder $nk \bmod m$, whose values are known; Hermite's identity finishes the rest. The proof uses two facts about the greatest common divisor from Chapter 5: $m = dm'$ and $n = dn'$ with $\gcd(m', n') = 1$, and if $m'$ divides $n'j$ then $m'$ divides $j$. By the second fact, the numbers $n'k \bmod m'$ for $k$ in a block of $m'$ consecutive integers are distinct, so they are $0, 1, \ldots, m' - 1$ in some order. The range $0 \le k < m$ consists of $d$ such blocks. Since $nk \bmod m = d\,(n'k \bmod m')$ by the distributive law of Section 4.3, the numbers $nk \bmod m$ for $0 \le k < m$ take each value $dj$ with $0 \le j < m'$ exactly $d$ times.

Now write $nk = m \lfloor nk/m \rfloor + nk \bmod m$. Part 4 of the basic laws of Section 4.2 gives

$$\Bigl\lfloor \frac{nk + x}{m} \Bigr\rfloor = \Bigl\lfloor \frac{nk}{m} \Bigr\rfloor + \Bigl\lfloor \frac{nk \bmod m + x}{m} \Bigr\rfloor.$$

Sum the first part over $k$: $\sum_k \lfloor nk/m \rfloor = \sum_k (nk - nk \bmod m)/m = \frac{n(m-1)}{2} - \frac{1}{m} \cdot d \sum_{0 \le j < m'} dj = \frac{n(m-1)}{2} - \frac{m - d}{2}$, since $d^2 m'(m'-1)/(2m) = d(m'-1)/2 = (m - d)/2$. Sum the second part: it is $d \sum_{0 \le j < m'} \lfloor (dj + x)/m \rfloor = d \sum_{0 \le j < m'} \lfloor x/m + j/m' \rfloor = d \lfloor m'x/m \rfloor = d \lfloor x/d \rfloor$, by Hermite's identity with $m'$ terms. Add: $d\lfloor x/d \rfloor + \frac{n(m-1) - m + d}{2}$, and $n(m-1) - m + d = (m-1)(n-1) + (d - 1)$. $\square$

**Example P2.4.66.** Take $m = 4$, $n = 6$ and $x = 1$, so $d = 2$. The terms are $\lfloor 1/4 \rfloor = 0$, $\lfloor 7/4 \rfloor = 1$, $\lfloor 13/4 \rfloor = 3$ and $\lfloor 19/4 \rfloor = 4$, with the sum $8$. The formula gives $2 \lfloor 1/2 \rfloor + \frac{3 \cdot 5}{2} + \frac{1}{2} = 0 + 8 = 8$. With $d = 2$ the correction $\frac{d-1}{2}$ is what turns $7.5$ into the integer $8$.

The right side of the theorem is symmetric in $m$ and $n$, and that gives a reciprocity law.

**Corollary P2.4.67 (reciprocity law).** For integers $m, n \ge 1$ and real $x$,

$$\sum_{0 \le k < m} \Bigl\lfloor \frac{nk + x}{m} \Bigr\rfloor = \sum_{0 \le k < n} \Bigl\lfloor \frac{mk + x}{n} \Bigr\rfloor.$$

Lean: not yet stated in Lean.

*Proof.* The right side of the theorem does not change when $m$ and $n$ are exchanged, since $\gcd(m, n) = \gcd(n, m)$. $\square$

**Example P2.4.68.** For $m = 3$, $n = 5$ and $x = 0$, the left side is $\lfloor 0 \rfloor + \lfloor 5/3 \rfloor + \lfloor 10/3 \rfloor = 0 + 1 + 3 = 4$, and the right side is $0 + 0 + 1 + 1 + 2 = 4$. The left side has $3$ terms and the right side has $5$, so the law can shorten a computation.

### Proof

The four theorems use three methods. Hermite's identity uses periodicity: both sides jump by $1$ at the same points, so their difference has period $\frac{1}{n}$ and is checked on one period. The sum of square roots uses a count: a floor is the number of integers below a bound, and the order of the double sum is changed, as in Chapter 1. The sum of a linear function uses the remainder: the integer part $nk$ of the numerator is split off, and what is left depends only on $nk \bmod m$, whose values are known.

The reciprocity law has a picture. For $x = 0$ the sum $\sum_{0 \le k < m} \lfloor nk/m \rfloor$ counts the points $(k, j)$ of the integer lattice with $0 \le k < m$ and $1 \le j \le nk/m$, that is the points below the diagonal of the rectangle with the corners $(0, 0)$ and $(m, n)$. Turn the rectangle by a half turn, $(k, j) \mapsto (m - k, n - j)$, and count the image points by rows instead of columns. The count becomes the sum for $(n, m)$. For $x = 0$ the formula of the theorem is half the number $(m-1)(n-1)$ of lattice points inside the rectangle, with a correction for the $d - 1$ lattice points inside the diagonal.

### Examples

**Example P2.4.69.** Merge sort sorts $n$ items by sorting $\lceil n/2 \rceil$ and $\lfloor n/2 \rfloor$ items and merging, and the splitting theorem guarantees that the two halves have $n$ items together. A $k$-way merge sort splits $n$ into the $k$ parts $\lfloor (n + j)/k \rfloor$ for $0 \le j < k$, and the theorem says that these parts differ by at most $1$ and add up to $n$. For $n = 100$ and $k = 3$ the parts are $33, 33, 34$.

**Example P2.4.70.** Hermite's identity gives a formula for the binary digits of $n$. Apply the case $n = 2$ to $x = n/2^{j+1}$: $\lfloor n/2^{j+1} + \frac{1}{2} \rfloor = \lfloor n/2^j \rfloor - \lfloor n/2^{j+1} \rfloor$. Bit $j$ of $n$ is $\lfloor n/2^j \rfloor - 2\lfloor n/2^{j+1} \rfloor$, the remainder of $\lfloor n/2^j \rfloor$ by $2$. For $n = 13 = 1101_2$: $\lfloor 13/1 \rfloor - 2 \lfloor 13/2 \rfloor = 13 - 12 = 1$, $6 - 6 = 0$, $3 - 2 = 1$ and $1 - 0 = 1$.

**Example P2.4.71.** A linear congruential generator computes $X_{k+1} = (aX_k + c) \bmod m$. The theorem on linear sums gives the average of the integer parts $\lfloor (nk + x)/m \rfloor$ over a full period, and the sum $\sum_{0 \le k < m} (nk \bmod m) = m(m - d)/2$ from its proof gives the average of the remainders. For $m = 12$, $n = 5$ and $x = 2$, the sum $\sum_{0 \le k < 12} \lfloor (5k + 2)/12 \rfloor$ is $2 + \frac{11 \cdot 4}{2} + 0 = 24$, which a direct count confirms.

**Example P2.4.72.** The sum of square roots grows like $\frac{2}{3} n^{3/2}$. For $n = 100$, $a = 10$, and the sum is $1000 - 385 = 615$, while $\frac{2}{3} \cdot 1000 = 666.7$. The difference is about $\frac{n}{2}$, as Exercise 10 shows.

### Exercises

Exercises 1, 5 and 6 test the splitting theorem, the linear sum and the count of remainders behind it by hand. Exercises 2 and 9 are variants of Hermite's identity; Exercises 3 and 4 adapt the proof of the square-root sum to ceilings and to cube roots. Exercise 7 changes the order of summation with divisors, Exercise 8 proves the linear sum for ceilings, and Exercise 10, rated 25, bounds the error in the approximation of the square-root sum.

1. [05] Split $100$ into $7$ nearly equal parts with the formula of the splitting theorem.

2. [M18] Prove that $\sum_{k \ge 0} \lfloor (n + 2^k)/2^{k+1} \rfloor = n$ for each integer $n \ge 0$.

3. [M15] Prove that $\sum_{0 \le k < n} \lceil \sqrt{k} \rceil = \sum_{0 \le k < n} \lfloor \sqrt{k} \rfloor + n - \lceil \sqrt{n} \rceil$ for each integer $n \ge 0$.

4. [M20] Let $n \ge 0$ and $a = \lfloor n^{1/3} \rfloor$. Prove that $\sum_{0 \le k < n} \lfloor k^{1/3} \rfloor = na - \bigl(\frac{a(a+1)}{2}\bigr)^2$.

5. [M12] Evaluate $\sum_{0 \le k < 12} \lfloor (8k + 5)/12 \rfloor$ in two ways: by the theorem on linear sums, and term by term.

6. [M15] Let $m \ge 1$ and $n$ be integers and $d = \gcd(m, n)$. Prove that exactly $d$ of the numbers $nk$ with $0 \le k < m$ are multiples of $m$.

7. [M18] Let $\tau(j)$ be the number of positive divisors of $j$. Prove that $\sum_{1 \le k \le n} \lfloor n/k \rfloor = \sum_{1 \le j \le n} \tau(j)$, and check it for $n = 10$.

8. [M22] Let $m \ge 1$ and $n$ be integers, $x$ real, and $d = \gcd(m, n)$. Prove that $\sum_{0 \le k < m} \lceil (nk + x)/m \rceil = d\lceil x/d \rceil + \frac{(m-1)(n+1)}{2} - \frac{d-1}{2}$.

9. [M18] Let $n \ge 1$ be odd. Prove that $\sum_{0 \le k < n} \lfloor x + 2k/n \rfloor = \lfloor nx \rfloor + \frac{n-1}{2}$ for each real $x$.

10. [M25] Let $S(n) = \sum_{0 \le k < n} \lfloor \sqrt{k} \rfloor$. Prove that $S(n) = \frac{2}{3} n^{3/2} - \frac{n}{2} + R(n)$ with $|R(n)| \le \frac{\sqrt{n} + 1}{6}$ for each $n \ge 1$.

### Lean

Mathlib has Hermite's identity and the splitting of an integer into nearly equal parts, both for sums over a range of indices; they are proved there. It also has the integer square root, which is the floor of the real square root. The remainder of Section 4.3 is the operation of TAOCP/Notation.

Three results are not stated in Lean: the sum of the square roots, the sum of floors of a linear function and the reciprocity law. The first is a direct induction on $n$ for the integer square root. The second needs facts about the greatest common divisor that Chapter 5 uses, and the third follows from the second.

### Notes and history

Hermite published his identity in 1884. The sum of $\lfloor (nk + x)/m \rfloor$ and its reciprocity law belong to the circle of ideas around Dedekind sums, which Dedekind introduced in the study of modular functions and which return in TAOCP's analysis of the serial correlation of linear congruential generators. The lattice point proof of reciprocity goes back to Eisenstein's proof of quadratic reciprocity, which counts lattice points under a diagonal in the same way. GKP94, Section 3.5, treats the same sums and the same reciprocity law.

The table lists the results of TAOCP 1.2.2 and 1.2.4 that this chapter proves, with the numbers of this handbook.

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.2(1), 1.2.2(2) | Definition P2.4.9, Examples P2.4.10 and P2.4.11 |
| 1.2.2(4), 1.2.2(5) | Definition P2.4.1, Theorem P2.4.4 |
| 1.2.2(6) | Definition P2.4.5, Theorem P2.4.8 |
| 1.2.2(7), 1.2.2(8) | Definition P2.4.9, Theorem P2.4.12 |
| 1.2.2(9), 1.2.2(10) | Definition P2.4.13, Example P2.4.15 |
| 1.2.2(11), 1.2.2(12) | Theorem P2.4.16 |
| 1.2.2(13), 1.2.2(15) | Definition P2.4.17 |
| 1.2.2(14) | Theorem P2.4.20 |
| 1.2.2(16) to 1.2.2(19) | Example P2.4.22 |
| 1.2.4, floor and ceiling | Definition P2.4.27, Theorem P2.4.30 |
| 1.2.4(1), 1.2.4(3) | Definition P2.4.42, Examples P2.4.43 and P2.4.44 |
| 1.2.4(2) | Theorem P2.4.45 |
| 1.2.4(4) | Definition P2.4.47 |
| 1.2.4, the distributive law | Theorem P2.4.50 |
| 1.2.4, the floor sums of exercises 35 to 44 | Theorems P2.4.59, P2.4.61, P2.4.63 and P2.4.65, Corollary P2.4.67 |
