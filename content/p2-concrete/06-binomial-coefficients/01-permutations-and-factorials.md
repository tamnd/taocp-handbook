---
title: Permutations and factorials
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1]
requires: [P1, P2.1, P2.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Permutations and factorials

### Statement

Most counts of choices in the later volumes start from one question: in how many ways can objects be put in a row? Answering it produces the factorial $n!$ and the falling power $n^{\underline{k}}$ of Section 3.1, which are eqs. 1.2.5(1) to 1.2.5(6) of TAOCP, and it gives a way to bound $n!$ using nothing but products and inequalities. The sharp estimate, Stirling's approximation (eq. 1.2.5(7)), needs calculus and is in P5.

**Definition P2.6.1 (permutation).** A permutation of $n$ distinct objects is a row in which each of them appears exactly once. Two permutations are equal when they have the same object in each place.

**Example P2.6.2.** The permutations of the three letters $a$, $b$, $c$ are
$$abc, \quad acb, \quad bac, \quad bca, \quad cab, \quad cba.$$
There are six of them, and TAOCP lists them as eq. 1.2.5(1).

**Example P2.6.3.** A permutation of $\{1, 2, \dots, n\}$ can be written as the list of its entries, for example $3\,1\,4\,2$ for $n = 4$. Such a list is the same thing as a one to one map $\pi$ of $\{1, \dots, n\}$ onto itself: $\pi(i)$ is the entry in place $i$. Here $\pi(1) = 3$, $\pi(2) = 1$, $\pi(3) = 4$ and $\pi(4) = 2$. TAOCP uses both views: the list is convenient for counting, and the map is the one that lets two permutations be composed.

**Definition P2.6.4 (k-arrangement).** Let $0 \le k \le n$. A $k$-arrangement of $n$ distinct objects is a row of $k$ of them, all different. A permutation is an $n$-arrangement. TAOCP writes $p_{nk}$ for the number of $k$-arrangements.

**Example P2.6.5.** The $2$-arrangements of $a$, $b$, $c$, $d$ are $ab$, $ac$, $ad$, $ba$, $bc$, $bd$, $ca$, $cb$, $cd$, $da$, $db$, $dc$. There are $12 = 4 \cdot 3$ of them. The order counts here: $ab$ and $ba$ are different arrangements, and that is why $12$ and not $6$ appears.

**Example P2.6.6.** There is exactly one $0$-arrangement of $n$ objects, the empty row, so $p_{n0} = 1$ for each $n \ge 0$, also for $n = 0$.

**Theorem P2.6.7 (the number of k-arrangements).** For $0 \le k \le n$,
$$p_{nk} = n(n - 1) \cdots (n - k + 1) = n^{\underline{k}}.$$
This is eq. 1.2.5(2). The product has $k$ factors; for $k = 0$ it is the empty product $1$.

Lean: `Fintype.card_embedding_eq` in Mathlib, which counts the one to one maps from a set of size $k$ to a set of size $n$ as `n.descFactorial k`.

*Proof.* Build the row one place at a time and induct on $k$. For $k = 0$ both sides are $1$. Let $k \ge 1$. A $k$-arrangement is a $(k - 1)$-arrangement followed by one more object, and for each of the $p_{n,k-1}$ rows of length $k - 1$ the last object can be any of the $n - (k - 1)$ objects not yet in the row. So $p_{nk} = p_{n,k-1}(n - k + 1)$, and the induction hypothesis gives the product. $\square$

**Definition P2.6.8 (factorial).** For $n \ge 0$, the factorial of $n$ is
$$n! = 1 \cdot 2 \cdot 3 \cdots n = \prod_{k=1}^{n} k.$$
For $n = 0$ the product is empty, so $0! = 1$. These are eqs. 1.2.5(4) and 1.2.5(5).

**Example P2.6.9.** The first values are
$$0! = 1, \; 1! = 1, \; 2! = 2, \; 3! = 6, \; 4! = 24, \; 5! = 120, \; 6! = 720, \; 7! = 5040, \; 8! = 40320, \; 9! = 362880, \; 10! = 3628800.$$
The growth is fast: $20! = 2432902008176640000$ already has $19$ digits, and $25!$ has $26$.

**Example P2.6.10.** The value $0! = 1$ is forced, not chosen. It is the value of the empty product, it is the only value that keeps $n! = n \cdot (n - 1)!$ true for $n = 1$, since $1! = 1 \cdot 0!$, and it agrees with the count of arrangements, because there is one way to arrange zero objects.

**Corollary P2.6.11 (the number of permutations).** There are $n!$ permutations of $n$ distinct objects, and
$$n! = n \cdot (n - 1)! \quad (n \ge 1), \qquad n^{\underline{k}} = \frac{n!}{(n - k)!} \quad (0 \le k \le n).$$
These are eqs. 1.2.5(3) and 1.2.5(6); the second formula is the count of arrangements written with factorials.

Lean: `Fintype.card_perm`, `Nat.factorial_succ` and `Nat.factorial_mul_descFactorial` in Mathlib.

*Proof.* The corollary is the theorem read at $k = n$, plus two ways of cutting the product $n!$. Put $k = n$: $p_{nn} = n(n - 1) \cdots 1 = n!$. The recurrence is the product with its factor $n$ split off. For the quotient, $n! = n(n - 1) \cdots (n - k + 1) \cdot (n - k)!$, since the first $k$ factors of $n!$ from the top are $n^{\underline{k}}$ and the rest is $(n - k)!$. $\square$

**Theorem P2.6.12 (bounds on n!).** For each $n \ge 1$,
$$n^{n/2} \le n! \le \left( \frac{n + 1}{2} \right)^n, \qquad 2^{n-1} \le n! \le n^n.$$

Lean: `Nat.factorial_le_pow` (the bound $n! \le n^n$) in Mathlib; the other three are not yet stated as named theorems.

*Proof.* Pair the factor $k$ of $n!$ with $n + 1 - k$ and bound each product for the first pair; compare factors with $2$ and with $n$ for the second. The Proof part gives the details. $\square$

### Proof

There are two ways to build all permutations. The count above builds a permutation from left to right; a second construction, which builds permutations of $n$ from those of $n - 1$, pays off in later volumes. Take a permutation of $1, \dots, n - 1$, and insert the number $n$ into one of the $n$ gaps: before the first entry, between two entries, or after the last. Each permutation of $1, \dots, n$ arises exactly once: remove $n$ from it, and the rest is the permutation of $1, \dots, n - 1$ that it came from, while the place of $n$ tells which gap was used. So the number $P_n$ of permutations satisfies $P_n = n P_{n-1}$ with $P_1 = 1$, and $P_n = n!$ again. For $n = 3$, the permutation $1\,2$ gives $3\,1\,2$, $1\,3\,2$, $1\,2\,3$, and $2\,1$ gives $3\,2\,1$, $2\,3\,1$, $2\,1\,3$.

The bounds of Theorem P2.6.12 come from pairing factors. The factors of $n!$ range from $1$ to $n$, and the product of two numbers with a fixed sum is smallest when they are far apart and largest when they are equal. So pair the factors from the two ends. Write
$$(n!)^2 = \prod_{k=1}^{n} k \cdot \prod_{k=1}^{n} (n + 1 - k) = \prod_{k=1}^{n} k(n + 1 - k).$$
Each factor $k(n + 1 - k)$ lies between $n$ and $((n + 1)/2)^2$. For the lower end,
$$k(n + 1 - k) - n = (k - 1)(n - k) \ge 0, \qquad 1 \le k \le n.$$
For the upper end:
$$\left( \frac{n + 1}{2} \right)^2 - k(n + 1 - k) = \left( k - \frac{n + 1}{2} \right)^2 \ge 0.$$
So $n^n \le (n!)^2 \le ((n + 1)/2)^{2n}$, and square roots give the first pair of bounds.

The second pair is cruder. For the lower bound, $n! = 1 \cdot 2 \cdot 3 \cdots n$ has $n - 1$ factors $\ge 2$ after the factor $1$. For the upper bound, each of the $n$ factors is at most $n$.

The upper bound $((n + 1)/2)^n$ is better than $n^n$ for $n \ge 2$, and the lower bound $n^{n/2}$ is better than $2^{n-1}$ for $n \ge 3$. Still, neither pair is close to $n!$ for large $n$: the true size is about $\sqrt{2\pi n}\,(n/e)^n$, which lies between the two bounds of the first pair, and P5 proves it.

### Examples

**Example P2.6.13.** Prizes. A club gives a first, a second and a third prize to three different members out of $10$. An award is a $3$-arrangement of the $10$ members, so there are $10^{\underline{3}} = 10 \cdot 9 \cdot 8 = 720$ awards, and the quotient formula $10!/7! = 3628800/5040 = 720$ agrees.

**Example P2.6.14.** A deck of $52$ cards can be shuffled into $52!$ orders. That number has $68$ digits; it is about $8.07 \cdot 10^{67}$. No shuffle ever made is likely to repeat an earlier one. For the same reason the analysis of sorting in TAOCP Volume 3 averages over the $n!$ permutations and never lists them.

**Example P2.6.15.** The bounds for $n = 10$ show how loose they are. The theorem gives
$$10^5 = 100000 \le 10! = 3628800 \le 5.5^{10} \approx 25329516.$$
The two bounds differ by a factor of about $250$, and $10!$ is about $2.3$ times their geometric mean $1591525$. The crude pair is far worse: $2^9 = 512 \le 10! \le 10^{10}$.

**Example P2.6.16.** Digits of $n!$. The number of decimal digits of $n!$ lies between $\lfloor \tfrac{n}{2} \log_{10} n \rfloor + 1$ and $\lfloor n \log_{10} \tfrac{n+1}{2} \rfloor + 1$. For $n = 20$ the range is $14$ to $21$ digits, and the true count is $19$.

**Example P2.6.17.** The adjacent pair. How many permutations of $1, \dots, n$ have $1$ and $2$ next to each other, for $n \ge 2$? Glue $1$ and $2$ into one block. The block and the other $n - 2$ numbers form $n - 1$ objects, with $(n - 1)!$ arrangements, and inside the block the order is $1\,2$ or $2\,1$. So the answer is $2(n - 1)!$. For $n = 3$ it is $4$: $1\,2\,3$, $2\,1\,3$, $3\,1\,2$, $3\,2\,1$.

### Exercises

Exercises 1 and 2 apply the count of arrangements, the first with and without repetition. Exercises 3 and 5 are algebra with factorials, practice for Section 6.3, and Exercise 6 is a symmetry argument. Exercise 4 needs an induction that starts late, and Exercise 7 turns the bounds into estimates of the kind sorting needs.

1. [10] In how many ways can three different prizes go to $10$ people, if nobody gets two prizes? In how many ways if a person may get several prizes?
2. [12] How many words of four letters, all different, can be formed from an alphabet of $26$ letters?
3. [M15] Prove that $(n + 1)! - n! = n \cdot n!$, and deduce that $\sum_{k=0}^{n-1} k \cdot k! = n! - 1$ for $n \ge 1$.
4. [M18] Find the least $n$ with $n! > 2^n$ and the least $n$ with $n! > 3^n$, and prove that the inequalities hold for all larger $n$.
5. [M20] Prove that $(2n)!/n!$ is a multiple of $2^n$, and that $(2n)!/(2^n n!)$ is the product $1 \cdot 3 \cdot 5 \cdots (2n - 1)$ of the first $n$ odd numbers.
6. [M20] Prove that the number of permutations of $1, \dots, n$ in which $1$ comes before $2$ (in any place) is $n!/2$ for $n \ge 2$.
7. [M22] Use the bounds of the theorem to show that $\lg n! \ge \tfrac{n}{2} \lg n$, and find the least $n$ with $n! > 10^{100}$.

### Lean

Mathlib has the factorial, with the notation `n !`, and the falling power, as the product $n(n - 1) \cdots (n - k + 1)$; both are defined on natural numbers. It proves the recurrence, the quotient form, the bound $n! \le n^n$ and the growth $n \le n!$. For the counts it states that a finite type with $m$ elements has $m!$ permutations and that the one to one maps from a set of size $k$ to a set of size $n$ number $n^{\underline{k}}$. The three other bounds of the theorem are not stated there as separate theorems.

For a real or polynomial argument the falling power is a polynomial, and the rising power $x^{\overline{k}}$ is its companion; a lemma identifies the polynomial evaluated at a natural number with the falling power of Mathlib. TAOCP's $\binom{r}{k}$ in TAOCP/Notation is built on that polynomial (Section 6.2).

### Notes and history

The counting of arrangements is very old. Rules equivalent to $n! = n \cdot (n - 1)!$ appear in Indian and Hebrew texts many centuries older than modern algebra, and the notes of TAOCP Section 1.2.5 give the details. The sign $n!$ is due to Christian Kramp, in 1808. TAOCP calls the product $n(n - 1) \cdots (n - k + 1)$ the falling factorial power and writes it $n^{\underline{k}}$, the notation of GKP94 that Section 3.1 uses.

The insertion method of the Proof part is the basis of several algorithms in TAOCP that list or generate permutations, in Section 7.2.1.2 of Volume 4A. The bound $\lg n! \ge \tfrac{n}{2}\lg n$ of Exercise 7 shows that sorting by comparisons needs at least $\tfrac{n}{2}\lg n$ comparisons in the worst case, a number of the order of $n \lg n$ (Section 5.3.1 of TAOCP).
