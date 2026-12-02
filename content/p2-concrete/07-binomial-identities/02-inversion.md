---
title: Orthogonality and binomial inversion
sources: [GKP94, Knu97]
reads_with: [GKP94:5.3]
requires: [P1, P2.3, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Orthogonality and binomial inversion

### Statement

Often a sequence $f(0), f(1), f(2), \dots$ is unknown, but the sums $g(n) = \sum_k \binom{n}{k} f(k)$ are known for each $n \ge 0$, and the task is to get $f$ back. Everything here rests on one identity, the orthogonality relation, which solves that task, gives the $n$th difference of a function as a sum, and shows that the $r$th difference of a polynomial of degree $r$ is a constant.

**Theorem P2.7.18 (orthogonality).** Let $r$ be a nonnegative integer and let $n$ be an integer. Then
$$\sum_k \binom{r}{k}\binom{k}{n}(-1)^{r-k} = [n = r].$$

Lean: not in Mathlib in this form; the case $n = 0$ is `Int.alternating_sum_range_choose` (proved in Mathlib).

*Proof.* This is the negated form of Section 7.1 with $s = 0$, whose right side is $\binom{0}{n-r}$, and that is $1$ for $n = r$ and $0$ otherwise. $\square$

The sign $(-1)^{r-k}$ may also be written $(-1)^{k-r}$, since $r - k$ and $k - r$ have the same parity. The name comes from linear algebra. Let $P$ be the matrix with the entry $\binom{i}{j}$ in row $i$ and column $j$, for $0 \le i, j \le N$, and let $Q$ be the matrix with the entry $(-1)^{i-j}\binom{i}{j}$. The theorem says $QP = I$, the identity matrix, so $Q$ is the inverse of $P$. Multiplying by $P$ is the operation to be undone, so it gets a name.

**Definition P2.7.19 (binomial transform).** Let $f(0), f(1), f(2), \dots$ be a sequence of numbers. Its *binomial transform* is the sequence $g$ with $g(n) = \sum_k \binom{n}{k} f(k)$ for each $n \ge 0$. The sum has the terms $0 \le k \le n$, so it is finite.

**Example P2.7.20.** For $f(k) = 1$ the binomial theorem gives $g(n) = \sum_k \binom{n}{k} = 2^n$. For $f(k) = x^k$ it gives $g(n) = (1 + x)^n$. In this sense the binomial transform adds $1$ to the base of a power.

**Example P2.7.21.** The transform is linear, so it is enough to know it on sequences with a single nonzero term. For $f(k) = [k = 1]$ the sum has one term, and $g(n) = \binom{n}{1} = n$. For $f(k) = [k = 2]$, $g(n) = \binom{n}{2}$. So $f = (0, 1, 2, 0, 0, \dots)$ has the transform $g(n) = n + 2\binom{n}{2} = n^2$.

Orthogonality says that the alternating transform undoes the transform; the proof substitutes one formula into the other and lets orthogonality kill every term but one.

**Theorem P2.7.22 (binomial inversion).** Let $f$ and $g$ be sequences indexed by the nonnegative integers. Then $g(n) = \sum_k \binom{n}{k} f(k)$ for every $n \ge 0$ if and only if $f(n) = \sum_k \binom{n}{k}(-1)^{n-k} g(k)$ for every $n \ge 0$.

Lean: not in Mathlib in this form; the difference forms below are in Mathlib.

*Proof.* Assume the first set of equations. Fix $n \ge 0$. Put the formula for $g(k)$ into the right side of the second equation. The sums over $k$ and $j$ are finite, so they may change places:
$$\sum_k \binom{n}{k}(-1)^{n-k}\sum_j \binom{k}{j} f(j) = \sum_j f(j)\sum_k \binom{n}{k}\binom{k}{j}(-1)^{n-k} = \sum_j f(j)[j = n] = f(n),$$
by orthogonality with $r = n$. For the converse, assume the second set of equations and compute in the same way:
$$\sum_k \binom{n}{k}\sum_j \binom{k}{j}(-1)^{k-j} g(j) = \sum_j g(j)(-1)^{n-j}\sum_k \binom{n}{k}\binom{k}{j}(-1)^{n-k}.$$
Here $(-1)^{k-j} = (-1)^{n-j}(-1)^{n-k}$, because $(n - j) + (n - k) = (k - j) + 2(n - k)$. Orthogonality makes the inner sum $[j = n]$, and the sign is then $(-1)^0 = 1$. So the right side is $g(n)$. $\square$

The alternating transform has a second meaning: the $n$th power of the difference operator $\Delta$ of Chapter 3 is exactly such a sum.

**Definition P2.7.23 (repeated difference).** Let $f$ be a function on the real numbers, or on the integers. Chapter 3 defines $\Delta f(x) = f(x+1) - f(x)$. Define $\Delta^0 f = f$ and $\Delta^{m+1} f = \Delta(\Delta^m f)$ for $m \ge 0$. The function $\Delta^m f$ is the *$m$th difference* of $f$.

**Example P2.7.24.** Each difference of a polynomial lowers its degree, so for a square the differences die out after two steps. Let $f(x) = x^2$. Then $\Delta f(x) = (x+1)^2 - x^2 = 2x + 1$, $\Delta^2 f(x) = 2(x+1) + 1 - (2x + 1) = 2$, and $\Delta^m f = 0$ for $m \ge 3$. A table of values shows the same thing: the values $0, 1, 4, 9, 16$ have the differences $1, 3, 5, 7$, then $2, 2, 2$, then $0, 0$.

**Example P2.7.25.** Exponentials are the opposite case: a difference never lowers them. Let $f(x) = 2^x$. Then $\Delta f(x) = 2^{x+1} - 2^x = 2^x$, so $\Delta^m f = f$ for every $m$. In the same way $\Delta^m c^x = (c - 1)^m c^x$ for a real $c > 0$.

**Theorem P2.7.26 (difference formula).** For every function $f$, every $x$ and every integer $n \ge 0$,
$$\Delta^n f(x) = \sum_k \binom{n}{k}(-1)^{n-k} f(x + k).$$

Lean: Mathlib `fwdDiff_iter_eq_sum_shift` (proved in Mathlib), with the step $h$ of `fwdDiff h` equal to $1$.

*Proof.* One more difference subtracts two shifted copies of the sum for $n$, and the addition formula merges their coefficients. Use induction on $n$. For $n = 0$ both sides are $f(x)$. Assume the formula for $n$. Then
$$\Delta^{n+1} f(x) = \Delta^n f(x+1) - \Delta^n f(x) = \sum_k \binom{n}{k}(-1)^{n-k} f(x+1+k) - \sum_k \binom{n}{k}(-1)^{n-k} f(x+k).$$
In the first sum put $k - 1$ in place of $k$, so it becomes $\sum_k \binom{n}{k-1}(-1)^{n+1-k} f(x+k)$. In the second sum write $-(-1)^{n-k} = (-1)^{n+1-k}$. The coefficient of $f(x+k)$ is then $\left(\binom{n}{k-1} + \binom{n}{k}\right)(-1)^{n+1-k}$, which is $\binom{n+1}{k}(-1)^{n+1-k}$ by the addition formula. $\square$

Inverting the difference formula shows that a function value is a binomial transform of its differences.

**Theorem P2.7.27 (Newton's forward formula).** For every function $f$, every $x$ and every integer $n \ge 0$,
$$f(x + n) = \sum_k \binom{n}{k}\Delta^k f(x).$$

Lean: Mathlib `shift_eq_sum_fwdDiff_iter` (proved in Mathlib).

*Proof.* Fix $x$ and put $g(n) = f(x + n)$ and $F(k) = \Delta^k f(x)$. The difference formula says $F(n) = \sum_k \binom{n}{k}(-1)^{n-k} g(k)$ for every $n \ge 0$. Binomial inversion turns this into $g(n) = \sum_k \binom{n}{k} F(k)$, which is the claim. $\square$

For a polynomial the differences stop, and the last nonzero one is a constant that carries the leading coefficient, because each $\Delta$ lowers the degree by one and multiplies the top coefficient by the old degree.

**Theorem P2.7.28 (difference of a polynomial).** Let $r \ge 0$ be an integer and let $p(x) = b_0 + b_1 x + \cdots + b_r x^r$ be a polynomial with real coefficients. Then $\Delta^r p(x) = r!\, b_r$ for every $x$, and $\Delta^m p = 0$ for every $m > r$. In particular
$$\sum_k \binom{r}{k}(-1)^{r-k} p(k) = r!\, b_r.$$

Lean: Mathlib `Polynomial.fwdDiff_iter_degree_eq_factorial`, `fwdDiff_iter_eq_factorial` and `Polynomial.fwdDiff_iter_eq_zero_of_degree_lt` (proved in Mathlib).

*Proof.* For $j \ge 1$ the binomial theorem gives $\Delta x^j = (x+1)^j - x^j = j x^{j-1} + (\text{terms of degree less than } j - 1)$, and $\Delta x^0 = 0$. So if $q$ is a polynomial of degree at most $d$ with the coefficient $c$ at $x^d$, and $d \ge 1$, then $\Delta q$ is a polynomial of degree at most $d - 1$ with the coefficient $d\,c$ at $x^{d-1}$. If $d = 0$, then $q$ is a constant and $\Delta q = 0$. Apply this $m$ times, for $m \le r$: the function $\Delta^m p$ is a polynomial of degree at most $r - m$ with the coefficient $r(r-1)\cdots(r-m+1)\, b_r$ at $x^{r-m}$. For $m = r$ this is the constant $r!\, b_r$, and one more difference gives $0$. The last formula is the difference formula with $n = r$ and $x = 0$. $\square$

An alternating sum whose summand is a polynomial in $k$ times $\binom rk(-1)^k$ needs only the degree and the top coefficient of that polynomial. This gives a sum with a free step $t$.

**Corollary P2.7.29 (a sum with a free step).** For every integer $r \ge 0$ and all real $s$ and $t$,
$$\sum_k \binom{r}{k}\binom{s - kt}{r}(-1)^k = t^r.$$

Lean: not in Mathlib in this form.

*Proof.* The function $p(k) = \binom{s-kt}{r} = \frac{1}{r!}(s - kt)(s - kt - 1)\cdots(s - kt - r + 1)$ is a polynomial in $k$ of degree at most $r$. Each of its $r$ factors has the coefficient $-t$ at $k$, so the coefficient of $k^r$ is $(-t)^r/r!$. Write $(-1)^k = (-1)^r(-1)^{r-k}$. The theorem on the difference of a polynomial gives the sum $(-1)^r \cdot r! \cdot (-t)^r/r! = t^r$. $\square$

Inversion also solves a counting problem: sorted by the set of elements they move, the permutations make $n!$ a binomial transform of the numbers of permutations that move everything.

**Definition P2.7.30 (derangement).** A *derangement* of a finite set $S$ is a permutation $\pi$ of $S$ with $\pi(i) \ne i$ for every $i \in S$, that is, a permutation with no fixed point. Let $D_n$ be the number of derangements of $\{1, 2, \dots, n\}$. The empty permutation of the empty set has no fixed point, so $D_0 = 1$.

**Example P2.7.31.** For $n = 3$ write a permutation as the list $\pi(1)\pi(2)\pi(3)$. The six permutations are $123$, $132$, $213$, $231$, $312$ and $321$. Only $231$ and $312$ move every element, so $D_3 = 2$. For $n = 1$ the only permutation fixes $1$, so $D_1 = 0$, and for $n = 2$ the only derangement is $21$, so $D_2 = 1$.

**Example P2.7.32.** For $n = 4$ a list is still short, and it shows the two shapes that a derangement can have. The derangements are $2143$, $2341$, $2413$, $3142$, $3412$, $3421$, $4123$, $4312$ and $4321$, so $D_4 = 9$. Three of them, $2143$, $3412$ and $4321$, are products of two exchanges, and the other six are single cycles of length $4$.

**Theorem P2.7.33 (derangements).** For every integer $n \ge 0$, $n! = \sum_k \binom{n}{k} D_k$, and
$$D_n = \sum_k \binom{n}{k}(-1)^{n-k} k! = n!\sum_{j=0}^{n}\frac{(-1)^j}{j!}.$$

Lean: Mathlib `card_derangements_eq_numDerangements` and `numDerangements_sum` (proved in Mathlib); the second has the sum in a form with `Nat.ascFactorial`.

*Proof.* Sort the $n!$ permutations of $\{1, \dots, n\}$ by the set $M$ of the elements that they move. A permutation that moves exactly the elements of $M$ is the identity on the complement of $M$, and on $M$ it is a derangement of $M$. Conversely each derangement of $M$, extended by the identity, gives such a permutation. A derangement of a set with $k$ elements is a derangement of $\{1, \dots, k\}$ after a renaming, so there are $D_k$ of them. There are $\binom{n}{k}$ sets $M$ with $k$ elements, so $n! = \sum_k \binom{n}{k} D_k$. Binomial inversion with $g(n) = n!$ and $f(k) = D_k$ gives the first formula for $D_n$. For the second, $\binom{n}{k}k! = n!/(n-k)!$, and the index $j = n - k$ gives $D_n = \sum_{j=0}^{n} (-1)^j n!/j!$. $\square$

Since $\binom nk=n^{\underline k}/k!$, the same relation expresses $n!$ in falling powers of $n$, with the partial sums of the series for $e^{-1}$ as coefficients; no other coefficients work, because the equations for $n = 0, 1, 2, \dots$ form a triangular system.

**Corollary P2.7.34 (factorials in falling powers).** Let $a_k = \sum_{j=0}^{k} (-1)^j/j!$. Then $n! = \sum_k a_k\, n^{\underline{k}}$ for every integer $n \ge 0$. The numbers $a_k$ are the only numbers with this property.

Lean: not in Mathlib.

*Proof.* The theorem gives $D_k = k!\, a_k$, and $\binom{n}{k} = n^{\underline{k}}/k!$, so $n! = \sum_k \binom{n}{k} D_k = \sum_k a_k n^{\underline{k}}$. For the uniqueness, let $(c_k)$ be numbers with $\sum_k c_k n^{\underline{k}} = n!$ for every $n \ge 0$. For $k > n$ the falling power $n^{\underline{k}}$ has the factor $n - n = 0$. So the equation for $n = m$ reads $c_0 m^{\underline{0}} + \cdots + c_m m^{\underline{m}} = m!$, with $m^{\underline{m}} = m! \ne 0$, and it determines $c_m$ from $c_0, \dots, c_{m-1}$. By induction on $m$ the numbers $c_m$ are determined, so they are the $a_m$. $\square$

### Proof

The proofs of this section are one idea used four times. Orthogonality says that the matrices $\left(\binom{i}{j}\right)$ and $\left((-1)^{i-j}\binom{i}{j}\right)$ are inverse to each other, so an equation of the form "$g$ is the binomial transform of $f$" can be solved for $f$, and the solution is the alternating transform of $g$. Binomial inversion, Newton's forward formula, the count of derangements and the expansion of $n!$ in falling powers all solve such an equation. The only other ingredient is that a difference lowers the degree of a polynomial by one.

### Examples

**Example P2.7.35.** The simplest transform gives the simplest test of inversion. The binomial transform of $f(k) = 1$ is $g(n) = 2^n$. Inversion gives $1 = \sum_k \binom{n}{k}(-1)^{n-k}2^k$, which is the binomial theorem for $(2 - 1)^n$. For $n = 3$ the terms are $-1$, $6$, $-12$ and $8$, with the sum $1$.

**Example P2.7.36.** Find numbers $f(k)$ with $\sum_k \binom{n}{k} f(k) = n^2$ for all $n \ge 0$. Inversion gives $f(k) = \sum_j \binom{k}{j}(-1)^{k-j} j^2 = \Delta^k x^2$ at $x = 0$. The table of differences of $0, 1, 4, 9, \dots$ starts with $f(0) = 0$, $f(1) = 1$, $f(2) = 2$, and $f(k) = 0$ for $k \ge 3$. So $n^2 = \binom{n}{1} + 2\binom{n}{2}$, which is Example P2.7.21 read backwards.

**Example P2.7.37.** The difference formula with $f(x) = x^3$, $n = 3$ and $x = 0$ gives $\sum_k \binom3k(-1)^{3-k}k^3 = -0 + 3 \cdot 1 - 3 \cdot 8 + 27 = 6$. The theorem on polynomials predicts $3! \cdot 1 = 6$. With $f(x) = x^3$ and $n = 4$ the same sum is $0 - 4 + 6 \cdot 8 - 4 \cdot 27 + 64 = 0$, as the theorem predicts for $m > r$.

**Example P2.7.38.** The corollary with a free step, for $r = 2$, $s = 5$ and $t = 3$, says $\binom52 - 2\binom{2}{2} + \binom{-1}{2} = 3^2$. The terms are $10$, $-2$ and $\binom{-1}{2} = \frac{(-1)(-2)}{2} = 1$, with the sum $9$. The third term has a negative upper index, and the identity needs it.

**Example P2.7.39.** A short table checks both formulas of the theorem. The first values of $D_n$ are $D_0 = 1$, $D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$, $D_5 = 44$, $D_6 = 265$, $D_7 = 1854$ and $D_8 = 14833$. For $n = 4$ the identity $n! = \sum_k \binom{n}{k}D_k$ reads $1 \cdot 1 + 4 \cdot 0 + 6 \cdot 1 + 4 \cdot 2 + 1 \cdot 9 = 24$. The formula $D_5 = 5!\left(1 - 1 + \frac12 - \frac16 + \frac1{24} - \frac1{120}\right) = 60 - 20 + 5 - 1 = 44$ agrees.

**Example P2.7.40.** The numbers of the corollary on factorials start with $a_0 = 1$, $a_1 = 0$, $a_2 = \frac12$, $a_3 = \frac13$, $a_4 = \frac38$ and $a_5 = \frac{11}{30}$. For $n = 3$ the expansion reads $1 + 0 \cdot 3 + \frac12 \cdot 6 + \frac13 \cdot 6 = 6 = 3!$. The terms with $k > 3$ vanish because $3^{\underline{k}} = 0$.

### Exercises

Exercises 1 to 3 are about derangements: Exercise 1 computes one value in two ways, and Exercises 2 and 3 prove recurrences, the second by a count on the image of one element. Exercises 4 to 6 use inversion and the theorem on polynomials, and are best done by finding the degree and the top coefficient before any summing. Exercise 7 reads the counts of partial derangements as an average, and Exercise 8 turns the formula for $D_n$ into an approximation with an error bound.

1. [10] Compute $D_6$ from the formula of the theorem on derangements, and check it with the recurrence of Exercise 2.
2. [M15] Prove that $D_n = n D_{n-1} + (-1)^n$ for every $n \ge 1$.
3. [M20] Prove that $D_{n+1} = n(D_n + D_{n-1})$ for every $n \ge 1$ by a count. Look at the element that the derangement sends to $n + 1$.
4. [M20] Use binomial inversion to find numbers $f(k)$ with $\sum_k \binom{n}{k} f(k) = n^3$ for every $n \ge 0$, and check the result for $n = 2$ and $n = 3$.
5. [M15] Compute $\sum_k \binom5k(-1)^k k^5$ and $\sum_k \binom5k(-1)^k (k^2 + 1)^2$ without adding up the terms.
6. [M20] Let $r \ge 0$ be an integer and let $a$ and $b$ be real numbers. Prove that $\sum_k \binom{r}{k}(-1)^k(a + bk)^r = (-b)^r r!$.
7. [M22] A permutation of $\{1, \dots, n\}$ with exactly $j$ fixed points is called a partial derangement. Show that there are $\binom{n}{j}D_{n-j}$ of them, and prove that $\sum_j j\binom{n}{j}D_{n-j} = n!$ for $n \ge 1$. What does this say about the average number of fixed points of a permutation?
8. [HM22] Use the series $e^{-1} = \sum_{j \ge 0}(-1)^j/j!$ to prove that $|D_n - n!/e| < 1/(n+1)$ for every $n \ge 0$. Deduce that $D_n$ is the integer nearest to $n!/e$ for every $n \ge 1$.

### Lean

Mathlib has the difference operator and proves the difference formula, Newton's forward formula (there called the Gregory-Newton formula), the theorem on polynomials with the vanishing of the higher differences, and the count of derangements with its sum formula. It also proves the limit $D_n/n! \to 1/e$.

Orthogonality and binomial inversion with integer lower indices are not in Mathlib in this form, and they have no statement for the book's coefficient. Mathlib has only the alternating row sum $\sum_m (-1)^m\binom{n}{m} = [n = 0]$, which it states over the integers because the sum has negative terms.

### Notes and history

Binomial inversion goes back to the calculus of finite differences of the eighteenth century, and Newton's forward formula is in Newton's work on interpolation of the 1670s. Euler counted the derangements in 1753, and the problem is older: Pierre Rémond de Montmort posed it in 1708 as a problem about a card game, and Nicolaus Bernoulli solved it. The inclusion and exclusion principle gives the formula for $D_n$ in one step, and P3 has that principle; the proof above uses inversion instead, because inversion is the subject here.

TAOCP states orthogonality as eq. 1.2.6(33), the theorem on polynomials as eq. 1.2.6(34) and the corollary with a free step as eq. 1.2.6(35). Eqs. 1.2.6(31) and 1.2.6(32) are the expansion of $n!$ in falling powers, which the corollary on factorials proves by a count of derangements. Volume 3 meets the same numbers in the analysis of sorting, where the number of fixed points of a random permutation has mean $1$ (Exercise 7). The difference operator returns in Chapter 8, where the $m$th difference of $x^n$ at $0$ gives the Stirling numbers of the second kind, and in Chapter 11, where it gives the Bernoulli numbers. GKP94 Section 5.3 develops the same tricks under the heading of the inversion of sums, and its Section 2.6 is the finite calculus of Chapter 3.
