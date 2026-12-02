---
title: Combinations and the definition of the binomial coefficient
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1]
requires: [P1, P2.1, P2.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Combinations and the definition of the binomial coefficient

### Statement

Rows count order, but most selections in practice do not: a hand of cards, a committee, a set of positions in a word. Counting those unordered selections gives the binomial coefficient $\binom{n}{k}$, and TAOCP then extends the symbol to every real upper index $r$ and every integer lower index $k$, so that identities need fewer side conditions. The results are eqs. 1.2.6(1) to 1.2.6(6) of TAOCP.

**Definition P2.6.18 (k-combination).** Let $S$ be a set with $n$ elements and let $k \ge 0$. A $k$-combination of $S$ is a subset of $S$ with exactly $k$ elements.

**Example P2.6.19.** The $2$-combinations of $\{a, b, c, d\}$ are
$$\{a, b\}, \; \{a, c\}, \; \{a, d\}, \; \{b, c\}, \; \{b, d\}, \; \{c, d\}.$$
There are $6$, against the $12$ $2$-arrangements of the same four letters found in Section 6.1: each subset $\{x, y\}$ gives the two rows $xy$ and $yx$, so $12 = 6 \cdot 2$. That ratio is the idea of the theorem below.

**Example P2.6.20.** The edge cases are these. For each $n$, the set $S$ has one $0$-combination, the empty set, and one $n$-combination, $S$ itself. If $k > n$ there is no $k$-combination at all.

**Theorem P2.6.21 (the number of combinations).** Let $0 \le k \le n$. A set of $n$ elements has exactly
$$\frac{n(n - 1) \cdots (n - k + 1)}{k!} = \frac{n^{\underline{k}}}{k!}$$
$k$-combinations. This is eq. 1.2.6(2). The number is written $\binom{n}{k}$, read "$n$ choose $k$".

Lean: `Finset.card_powersetCard` in Mathlib, which gives the number of subsets of size $k$ of a finite set $s$ as `s.card.choose k`.

*Proof.* The idea is to count the $k$-arrangements of $S$ in two ways, and to forget the order. By Section 6.1 there are $n^{\underline{k}}$ of them. Each is a row of $k$ different elements, so it determines the set $A$ of its elements, a $k$-combination; conversely, each $k$-combination $A$ comes from exactly $k!$ rows, the permutations of $A$. So $n^{\underline{k}} = k! \cdot c$, where $c$ is the number of $k$-combinations. Divide by $k!$. $\square$

The quotient $n^{\underline{k}}/k!$ is an integer because it counts something; the formula alone does not show this. The Proof part gives a second reason, through the addition formula of Section 6.3.

The counting argument needs natural $n$ and $k$, but the formula makes sense far beyond them, and the next definition uses that.

**Definition P2.6.22 (binomial coefficient).** Let $r$ be a real number and let $k$ be an integer. The binomial coefficient is
$$\binom{r}{k} = \frac{r(r - 1) \cdots (r - k + 1)}{k!} = \frac{r^{\underline{k}}}{k!} \quad (k \ge 0), \qquad \binom{r}{k} = 0 \quad (k < 0).$$
This is eq. 1.2.6(3). The upper index $r$ can be any real or complex number, while the lower index $k$ is always an integer.

**Example P2.6.23.** The first cases are eq. 1.2.6(4):
$$\binom{r}{0} = 1, \qquad \binom{r}{1} = r, \qquad \binom{r}{2} = \frac{r(r - 1)}{2}.$$
They hold for every $r$. For $k = 0$ the numerator is the empty product and $0! = 1$, so $\binom{r}{0} = 1$ also when $r = 0$ and when $r$ is negative.

**Example P2.6.24.** Upper indices that are not natural numbers:
$$\binom{-3}{2} = \frac{(-3)(-4)}{2} = 6, \qquad \binom{1/2}{2} = \frac{\tfrac12 \cdot (-\tfrac12)}{2} = -\frac{1}{8}, \qquad \binom{5/2}{3} = \frac{\tfrac52 \cdot \tfrac32 \cdot \tfrac12}{6} = \frac{5}{16}.$$
Such values count no subsets. They are useful all the same, because they let many identities hold without side conditions, and they are the coefficients of the binomial series of Section 6.4.

**Theorem P2.6.25 (agreement with the count).** If $n$ and $k$ are integers with $0 \le k \le n$, the value of the definition is the number of $k$-combinations of an $n$-set. If $n \ge 0$ and $k > n$, then $\binom{n}{k} = 0$.

Lean: `TAOCP.binom_natCast` in TAOCP/Notation (tamnd/taocp-lean main), the bridge `binom (n : R) k = n.choose k`, with `Nat.choose_eq_zero_of_lt` in Mathlib.

*Proof.* For $0 \le k \le n$ the definition is the formula of the theorem above. For $k > n \ge 0$ the product $n(n - 1) \cdots (n - k + 1)$ has the factor $n - n = 0$, since $n - k + 1 \le 0 \le n$. $\square$

So for natural $n$ and $k$ the value $\binom{n}{k}$ is the number of $k$-combinations, also for $k > n$, where both are $0$.

**Theorem P2.6.26 (factorial form).** For integers $n \ge 0$ and $0 \le k \le n$,
$$\binom{n}{k} = \frac{n!}{k!\,(n - k)!}.$$
This is eq. 1.2.6(5).

Lean: `Nat.choose_eq_factorial_div_factorial` and `Nat.choose_mul_factorial_mul_factorial` in Mathlib.

*Proof.* Write the falling power with factorials. By Section 6.1, $n^{\underline{k}} = n!/(n - k)!$, and dividing both sides by $k!$ gives the claim. $\square$

**Theorem P2.6.27 (symmetry).** For every integer $n \ge 0$ and every integer $k$,
$$\binom{n}{k} = \binom{n}{n - k}.$$
This is eq. 1.2.6(6).

Lean: `Nat.choose_symm` (for $k \le n$) in Mathlib.

*Proof.* The factorial form is symmetric in $k$ and $n - k$, and that settles the range where it applies. If $0 \le k \le n$, then $0 \le n - k \le n$ too, and the factorial form gives the same value $n!/(k!(n - k)!)$ for both sides. If $k < 0$, then $n - k > n$, so both sides are $0$, the left by definition and the right by the theorem of agreement. If $k > n$, the same holds with the roles of $k$ and $n - k$ swapped. $\square$

**Remark P2.6.28.** Symmetry needs $n \ge 0$. For $n = -1$ and $k = 0$ the left side is $\binom{-1}{0} = 1$, but the right side is $\binom{-1}{-1} = 0$, since the lower index is negative. For an upper index $r$ that is not an integer, the right side has no meaning at all, because $r - k$ is not an integer. The Proof part gives a bijective reason for symmetry, which also shows why it needs a finite set.

### Proof

**The bijection behind symmetry.** Choosing the $k$ elements to keep is the same as choosing the $n - k$ to throw away. Let $S$ be a set of $n$ elements and map each $k$-subset $A$ of $S$ to its complement $S \setminus A$. The complement has $n - k$ elements, and taking the complement twice gives $A$ back, so the map is a bijection between the $k$-subsets and the $(n - k)$-subsets, and the two counts are equal. The proof needs a finite set $S$, so it cannot reach a negative or fractional upper index, where the remark above shows that the identity fails.

**A second proof of the count.** The idea is to show that two families of numbers obey the same recurrence and the same start. Section 6.3 proves the addition formula $\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}$ from the definition. The same formula holds for the numbers $c_{nk}$ of $k$-subsets of $\{1, \dots, n\}$: such a subset either omits $n$, and then it is a $k$-subset of $\{1, \dots, n - 1\}$, or it contains $n$, and then the rest is a $(k - 1)$-subset of $\{1, \dots, n - 1\}$. Both families also agree for $n = 0$: $\binom{0}{k}$ and $c_{0k}$ are $1$ for $k = 0$ and $0$ otherwise. So induction on $n$ shows $c_{nk} = \binom{n}{k}$ for all $n \ge 0$ and all integers $k$. This proof also shows that each $\binom{n}{k}$ is an integer.

**The definition is a polynomial in r.** The last property of the definition looks ahead. For fixed $k \ge 0$, the value $\binom{r}{k}$ is a polynomial in $r$ of degree $k$, with leading coefficient $1/k!$. Its roots are $r = 0, 1, \dots, k - 1$. For example,
$$\binom{r}{3} = \frac{r(r - 1)(r - 2)}{6} = \frac{r^3 - 3r^2 + 2r}{6}.$$
This is the basis of Section 6.4: two polynomials in $r$ that agree at every natural number are equal, so many identities proved by counting for $n \in \mathbb{N}$ hold for every real $r$.

### Examples

**Example P2.6.29.** Pascal's triangle. Row $n$ lists $\binom{n}{0}, \binom{n}{1}, \dots, \binom{n}{n}$. The rows $0$ to $10$ are below. Each entry inside a row is the sum of the entry above it and the entry above and to the left, by the addition formula of Section 6.3, and each row reads the same from both ends, by symmetry.

| $n$ | $k=0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $0$ | 1 |  |  |  |  |  |  |  |  |  |  |
| $1$ | 1 | 1 |  |  |  |  |  |  |  |  |  |
| $2$ | 1 | 2 | 1 |  |  |  |  |  |  |  |  |
| $3$ | 1 | 3 | 3 | 1 |  |  |  |  |  |  |  |
| $4$ | 1 | 4 | 6 | 4 | 1 |  |  |  |  |  |  |
| $5$ | 1 | 5 | 10 | 10 | 5 | 1 |  |  |  |  |  |
| $6$ | 1 | 6 | 15 | 20 | 15 | 6 | 1 |  |  |  |  |
| $7$ | 1 | 7 | 21 | 35 | 35 | 21 | 7 | 1 |  |  |  |
| $8$ | 1 | 8 | 28 | 56 | 70 | 56 | 28 | 8 | 1 |  |  |
| $9$ | 1 | 9 | 36 | 84 | 126 | 126 | 84 | 36 | 9 | 1 |  |
| $10$ | 1 | 10 | 45 | 120 | 210 | 252 | 210 | 120 | 45 | 10 | 1 |

**Example P2.6.30.** Card hands. A hand of $5$ cards from a deck of $52$ is a $5$-combination, so there are $\binom{52}{5} = 52 \cdot 51 \cdot 50 \cdot 49 \cdot 48/120 = 2598960$ hands. The order in which the cards arrive does not count; if it did, there would be $52^{\underline{5}} = 311875200$ rows, which is $5! = 120$ times as many.

**Example P2.6.31.** Lattice paths. A path from $(0, 0)$ to $(6, 4)$ that uses unit steps to the right and up has $10$ steps, and $4$ of them go up. The path is fixed by the choice of which $4$ of the $10$ steps go up, so there are $\binom{10}{4} = 210$ paths. Symmetry says that this is also $\binom{10}{6}$, the number of ways to choose the $6$ steps to the right.

**Example P2.6.32.** The value of $\binom{r}{k}$ for negative $k$ is $0$ by definition, also when $r$ is negative. For example $\binom{-2}{1} = -2$, but $\binom{-2}{-3} = 0$. Since $-2 - 1 = -3$, symmetry would claim that these two are equal, so this is a second case where it fails for a negative upper index.

### Exercises

Exercises 1, 2 and 5 compute from the definition and by counting hands, and Exercise 4 counts lattice paths through a given point. Exercises 3 and 6 ask what the formula $n^{\underline{k}}/k!$ says about the size and the zeros of $\binom{r}{k}$, and Exercise 7 is a counting problem with a restriction, a good test of the idea of choosing positions.

1. [10] Compute $\binom{10}{3}$, $\binom{10}{7}$, $\binom{-3}{2}$ and $\binom{5/2}{3}$ from the definition.
2. [12] How many hands of $5$ cards from a deck of $52$ have all five cards in the same suit?
3. [M18] Let $n \ge 1$. Prove that $\binom{n}{k+1} / \binom{n}{k} = (n - k)/(k + 1)$ for $0 \le k < n$. Use this to show that the entries of row $n$ of Pascal's triangle increase up to the middle and then decrease, and find the largest entry.
4. [M15] How many lattice paths from $(0, 0)$ to $(6, 4)$ with unit steps right and up pass through the point $(3, 2)$?
5. [M12] Write $\binom{r}{4}$ as a polynomial in $r$ with rational coefficients, and check it at $r = 4$, $r = 5$ and $r = -1$.
6. [M15] Prove that $\binom{r}{k} = 0$ for an integer $k \ge 0$ and a real $r$ if and only if $r \in \{0, 1, \dots, k - 1\}$.
7. [M22] Prove that the number of $k$-subsets of $\{1, 2, \dots, n\}$ that contain no two consecutive numbers is $\binom{n - k + 1}{k}$. How many $4$-subsets of $\{1, \dots, 12\}$ have this property?

### Lean

TAOCP/Notation defines the book's symbol for an upper index in a field and an integer lower index. It divides the falling power, taken as a polynomial, by $k!$ for $k \ge 0$, and it is $0$ for $k < 0$. Three facts are proved directly: the definition itself for $k \ge 0$, the value $0$ for $k < 0$ and $\binom{r}{0} = 1$. A bridge theorem says that for natural $n$ and $k$, in a field of characteristic zero, the symbol equals Mathlib's `Nat.choose`.

Mathlib has two related functions, and neither allows a negative lower index. `Nat.choose n k` takes natural numbers only and is $0$ for $k > n$. `Ring.choose r k` takes an element $r$ of a binomial ring, such as $\mathbb{Z}$ or a field of characteristic zero, and a natural number $k$, and it reduces to `Nat.choose` for natural $r$. Mathlib proves the count of subsets, the factorial form and symmetry for natural numbers, so it covers Theorems P2.6.21, P2.6.26 and P2.6.27 on $0 \le k \le n$ but not the extension to real $r$ and negative $k$.

### Notes and history

Pascal's triangle is much older than Pascal. It is in Chinese texts of the thirteenth century and in Persian and Indian works before that. Blaise Pascal wrote a full treatise on its properties in 1654, published in 1665, and the name comes from that treatise. The notation $\binom{n}{k}$ is due to Andreas von Ettingshausen (1826).

The extension to every real $r$ and to negative $k$ is the convention of TAOCP and of GKP94. Older books often define $\binom{n}{k}$ only for $0 \le k \le n$, and they need side conditions in each identity. Section 6.3 shows the gain: the addition formula and several summation formulas hold for every real $r$ and every integer $k$. The price is that symmetry, the most familiar identity of all, needs an extra hypothesis.
