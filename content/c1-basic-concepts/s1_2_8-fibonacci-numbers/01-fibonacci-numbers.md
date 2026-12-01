---
title: Fibonacci numbers, their identities and their closed form
follows: "1.2.8"
nodes: [TA1E5QGY2H, TA3CRES79K, TAPK7STDZ5, TA6QETC2S6, TASB15C6AK, TAV7KXZ6R3, TATXFT35X5, TA1TWRTPFK, TAKVSF4GGN, TA1FRXMQ74, TAJ026XQAQ, TAG6CC9W9B, TANX9HQRXX, TAQ5FQ0YDD, TA1S39F0N4, TAQBM3B4M9, TAXSMB21MZ, TAF9PG9N45]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.1, C1.1.2.4, C1.1.2.6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Fibonacci numbers, their identities and their closed form

### Overview

Section 1.2.8 of TAOCP introduces the Fibonacci numbers $F_n$ by the rule that each number is the sum of the two before it. It tells their history, and it proves the main facts that the rest of the book uses: Cassini's identity, the addition formula, the matrix form, and Lucas's theorem that $\gcd(F_m, F_n) = F_{\gcd(m,n)}$. The proof of Lucas's theorem follows the steps of Euclid's algorithm. Then the section builds the generating function $G(z) = z/(1 - z - z^2)$ of the sequence, expands it in partial fractions, and reads off the closed form $F_n = (\phi^n - \hat\phi^n)/\sqrt5$ with the golden ratio $\phi$ and its conjugate $\hat\phi$. Two more results come from the same function: $F_n$ is the integer nearest to $\phi^n/\sqrt5$, and the sum $\sum_k F_k F_{n-k}$ has a closed form. The section uses induction (Section 1.2.1), the greatest common divisor (Section 1.1) and the binomial coefficients (Section 1.2.6). It looks forward to Section 1.2.9, which treats generating functions in general.

### The ideas

**Each fact has a short proof by induction, and also a second proof.** The identities of the section are of two kinds. Some compare a term with the earlier terms: Cassini's identity and the addition formula. Their proofs are inductions on $n$ with the rule $F_{n+2} = F_{n+1} + F_n$. The other proof uses a matrix. The $2 \times 2$ matrix with rows $(1, 1)$ and $(1, 0)$ has the Fibonacci numbers as the entries of its powers. The determinant of the power gives Cassini's identity, and the rule $A^{m+n} = A^m A^n$ gives the addition formula.

**The gcd theorem is Euclid's algorithm in disguise.** The addition formula shows that a number that divides $F_m$ and $F_n$ divides $F_{m+n}$. Together with the fact that $F_n$ and $F_{n+1}$ have no common factor, this gives the converse. So the pair $(F_m, F_n)$ and the pair $(F_{m+n}, F_n)$ have the same common divisors. Subtract $n$ from $m$ as often as possible, and the pair becomes $(F_r, F_n)$ with $r = m \bmod n$. This is one step of Euclid's algorithm on the indices, and the common divisors are not changed. At the end the pair is $(F_g, F_0)$ with $g = \gcd(m, n)$.

**A generating function packs the whole sequence into one object.** Let $G(z) = \sum F_n z^n$. Multiply by $z$ and by $z^2$, and subtract from $G(z)$. By the rule of the sequence, all terms vanish except one, and $(1 - z - z^2) G(z) = z$. This is a closed form. The step "if $G(z)$ exists" in the book is made exact by working with formal power series: the series is an object of algebra, and the division by $1 - z - z^2$ is allowed since the constant term of this polynomial is $1$.

**Partial fractions turn the closed form into the formula of Binet.** The polynomial $1 - z - z^2$ is a product $(1 - \phi z)(1 - \hat\phi z)$. The fraction $z/(1 - z - z^2)$ is the difference of two fractions with one factor each, and each of them is a geometric series. The coefficient of $z^n$ is then a difference of two powers. The second power is small, and so $F_n$ is near $\phi^n/\sqrt5$.

C1 proves the identities of the section in the order of the book, but it adds a proof with the matrix and a lemma $\phi^n = F_n \phi + F_{n-1}$, which the last result needs. For Lucas's theorem C1 proves the full statement of the book (the common divisors) and then the form with $\gcd$. The book gives the closed form by the generating function, and C1 also proves it by induction, as a check of the derivation.

### Definitions, results and proofs

**Example C1.1.2.8.1 (the first Fibonacci numbers, TAOCP eq. 1.2.8(1)).** The sequence of the Fibonacci numbers begins

$$0, 1, 1, 2, 3, 5, 8, 13, 21, 34, \ldots$$

Node: TA1E5QGY2H · Lean: not yet stated

*Explanation.* Each number after the first two is the sum of the two before it. The list is the first picture of the sequence, and it is the reader's first test for each formula: put in small values and compare. The sequence starts at index $0$ with the value $0$. The values $F_1 = F_2 = 1$ are equal, so the sequence is not strictly increasing until $F_2$.

*Example.* The first 25 values, from $F_0$ to $F_{24}$, are $0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657, 46368$. Each is the sum of the two before it: $17711 = 10946 + 6765$. Some later values are $F_{30} = 832040$ and $F_{40} = 102334155$.

*Proof.* The statement is a list of values, and the next definition gives the rule that produces them. Check the list with the rule: $F_2 = 1 + 0 = 1$, $F_3 = 1 + 1 = 2$, $F_4 = 2 + 1 = 3$, $F_5 = 3 + 2 = 5$, $F_6 = 5 + 3 = 8$, $F_7 = 13$, $F_8 = 21$, $F_9 = 34$. $\square$

**Definition C1.1.2.8.2 (the Fibonacci numbers, TAOCP eq. 1.2.8(2)).** The Fibonacci numbers are the integers given by

$$F_0 = 0, \qquad F_1 = 1, \qquad F_{n+2} = F_{n+1} + F_n \quad (n \ge 0).$$

Node: TA3CRES79K · Lean: not yet stated

*Explanation.* This is a recursion of order two, so it needs two starting values. It defines one integer for each $n \ge 0$. The numbers get the name of Leonardo of Pisa, called Fibonacci, who put them in a problem on the growth of a population of rabbits in 1202. In the problem, a pair gives birth to a pair each month from the age of one month, and no rabbit dies. Start with one newborn pair. The number of pairs after $n$ months is $F_{n+2}$, because each month's total is the previous total plus one new pair for each pair that was alive two months before. The same recursion counts the ways to write $n$ as an ordered sum of $1$s and $2$s, which is $F_{n+1}$ (exercise 1.2.8-16 is the related sum of binomial coefficients). The rule $F_{n+2} = F_{n+1} + F_n$ can be run backwards, as $F_n = F_{n+2} - F_{n+1}$, and this defines $F_n$ for negative $n$: $F_{-1} = 1$, $F_{-2} = -1$, and in general $F_{-n} = (-1)^{n+1} F_n$ (exercise 1.2.8-8). In Lean, `Nat.fib` is the sequence on the natural numbers, `Int.fib` of Mathlib is the extension to all integers, and `TAOCP.fibInt` of the project is the same extension. The recursion is `Nat.fib_add_two`.

*Example.* In the rabbit problem the count of pairs at the end of month $n$ is $F_{n+2}$, that is $1, 2, 3, 5, 8, \ldots$ for $n = 0, 1, 2, 3, 4, \ldots$. After $12$ months the count is $F_{14} = 377$. For the rule run backwards: $F_1 = F_3 - F_2 = 2 - 1 = 1$, $F_0 = F_2 - F_1 = 0$, $F_{-1} = F_1 - F_0 = 1$, $F_{-2} = F_0 - F_{-1} = -1$, $F_{-3} = F_{-1} - F_{-2} = 2$.

*Proof that the rule has one solution.* The two starting values and the rule fix $F_n$ for $n = 2, 3, \ldots$ in turn, so there is at most one sequence. A sequence exists, since the rule gives the next value from the two before it. By induction on $n$, each $F_n$ is a nonnegative integer, and $F_n \ge 1$ for $n \ge 1$, since $F_{n+2} = F_{n+1} + F_n \ge 1 + 0$ when $n \ge 0$. $\square$

**Definition C1.1.2.8.3 (the golden ratio, TAOCP eq. 1.2.8(3)).** The golden ratio is the number

$$\phi = \frac{1 + \sqrt5}{2} = 1.6180339887\ldots$$

Node: TAPK7STDZ5 · Lean: not yet stated

*Explanation.* The number $\phi$ is the positive root of $x^2 = x + 1$ (eq. 1.2.1(5)). Dividing by $x$ gives $x = 1 + 1/x$, so $1/\phi = \phi - 1 = 0.6180339887\ldots$. The old Greek name is the "extreme and mean ratio": a segment is cut in two parts $A$ and $B$ with $A > B$, so that the ratio of the whole to the larger part is the ratio of the larger part to the smaller part. This ratio is $\phi$. The reason that $\phi$ is in a section on the Fibonacci numbers is that the ratios $F_{n+1}/F_n$ tend to $\phi$ and that $F_n$ is close to $\phi^n/\sqrt5$. In Mathlib, `Real.goldenRatio` is this number and `Real.goldenRatio_sq` is the equation $\phi^2 = \phi + 1$.

*Example.* The ratios $F_{n+1}/F_n$ for $n = 1, \ldots, 10$ are $1, 2, 1.5, 1.667, 1.6, 1.625, 1.615, 1.619, 1.6176, 1.6181$. The last is $89/55 = 1.61818$, and $\phi = 1.61803$. The ratios are alternately above and below $\phi$. As a check of the equation, $\phi^2 = 2.6180340$ and $\phi + 1 = 2.6180340$.

*Proof that $\phi^2 = \phi + 1$.* By the square, $\phi^2 = (1 + 2\sqrt5 + 5)/4 = (3 + \sqrt5)/2 = 1 + (1 + \sqrt5)/2$. $\square$

**Theorem C1.1.2.8.4 (Cassini's identity, TAOCP eq. 1.2.8(4)).** For each integer $n \ge 1$,

$$F_{n+1} F_{n-1} - F_n^2 = (-1)^n.$$

Node: TA6QETC2S6 · Lean: not yet stated

*Explanation.* The product of the two neighbors of $F_n$ differs from $F_n^2$ by only $1$, with the sign alternating. So the ratio $F_{n+1}/F_n$ is nearly equal to $F_n/F_{n-1}$, which is another way to see that the ratios have a limit. The identity has a consequence that the book uses at once: $F_n$ and $F_{n+1}$ have no common factor greater than $1$, since a common divisor divides $(-1)^n$. It was noticed by Kepler (1608) and published by Cassini (1680). The proof is by induction, and the book also gives a proof with a matrix (see eq. 1.2.8(5)). In Mathlib the identity is `Int.fib_succ_mul_fib_pred_sub_fib_sq` for the integer-indexed sequence `Int.fib`, with the sign `(-1) ^ |n|`, and `Nat.fib_coprime_fib_succ` is the consequence on common factors.

*Example.* For $n = 5$: $F_6 F_4 - F_5^2 = 8 \cdot 3 - 25 = -1 = (-1)^5$. For $n = 10$: $F_{11} F_9 - F_{10}^2 = 89 \cdot 34 - 55^2 = 3026 - 3025 = 1 = (-1)^{10}$. The sequence of the differences for $n = 1, \ldots, 8$ is $-1, 1, -1, 1, -1, 1, -1, 1$.

*Proof by induction on $n$.* For $n = 1$: $F_2 F_0 - F_1^2 = 0 - 1 = -1 = (-1)^1$. Suppose that the identity holds for an $n \ge 1$. Write $D_n = F_{n+1} F_{n-1} - F_n^2$. Replace $F_{n+2}$ by $F_{n+1} + F_n$ in $D_{n+1}$:

$$D_{n+1} = F_{n+2} F_n - F_{n+1}^2 = (F_{n+1} + F_n) F_n - F_{n+1}^2 = F_{n+1}(F_n - F_{n+1}) + F_n^2.$$

Since $F_n - F_{n+1} = -F_{n-1}$, this is $-F_{n+1}F_{n-1} + F_n^2 = -D_n$. By the hypothesis $D_n = (-1)^n$, so $D_{n+1} = (-1)^{n+1}$. $\square$

*Proof of the consequence.* Let $d$ be a positive common divisor of $F_n$ and $F_{n+1}$. It divides $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$, so $d = 1$. $\square$

**Theorem C1.1.2.8.5 (the matrix form, TAOCP eq. 1.2.8(5)).** For each integer $n \ge 1$,

$$\begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n.$$

Node: TASB15C6AK · Lean: not yet stated

*Explanation.* Multiplying a column $(F_{n+1}, F_n)^T$ by the matrix $A$ with rows $(1, 1)$ and $(1, 0)$ gives $(F_{n+1} + F_n, F_{n+1})^T = (F_{n+2}, F_{n+1})^T$. So $A$ is a machine that makes the next pair of Fibonacci numbers, and the power $A^n$ makes the $n$-th. The theorem has two uses in the book. The determinant of $A$ is $-1$, and the determinant of the power is $(-1)^n$, which is Cassini's identity. The rule $A^{m+n} = A^m A^n$ gives the addition formula, eq. 1.2.8(6). It also gives a fast way to compute $F_n$ with about $\lg n$ matrix multiplications, by repeated squaring. This is the method that Mathlib's `Nat.fastFib` uses with $F_{2n}$ and $F_{2n+1}$.

*Example.* For $n = 7$ the matrix is $\begin{pmatrix} 21 & 13 \\ 13 & 8 \end{pmatrix}$, with $F_8 = 21$, $F_7 = 13$ and $F_6 = 8$. The determinant is $21 \cdot 8 - 13^2 = 168 - 169 = -1 = (-1)^7$. For $n = 1$ the matrix is $A$ itself, $\begin{pmatrix} F_2 & F_1 \\ F_1 & F_0 \end{pmatrix}$.

*Proof by induction on $n$.* The case $n = 1$ is $A = \begin{pmatrix} F_2 & F_1 \\ F_1 & F_0 \end{pmatrix}$, which is $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$. Suppose that $A^n$ has the form of the theorem. Then

$$A^{n+1} = A^n A = \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} F_{n+1} + F_n & F_{n+1} \\ F_n + F_{n-1} & F_n \end{pmatrix} = \begin{pmatrix} F_{n+2} & F_{n+1} \\ F_{n+1} & F_n \end{pmatrix},$$

by the rule of the sequence. $\square$

*Second proof of eq. 1.2.8(4).* The determinant of a product of square matrices is the product of the determinants. So $\det A^n = (\det A)^n = (-1)^n$. The determinant of the matrix of the theorem is $F_{n+1}F_{n-1} - F_n^2$. $\square$

**Theorem C1.1.2.8.6 (the addition formula, TAOCP eq. 1.2.8(6)).** For each integer $m \ge 1$ and each integer $n \ge 0$,

$$F_{n+m} = F_m F_{n+1} + F_{m-1} F_n.$$

Node: TAV7KXZ6R3 · Lean: not yet stated

*Explanation.* The formula says that a Fibonacci number with a large index is a combination of two with smaller indices, and the coefficients are Fibonacci numbers again. It is the sequence's version of the addition formula for the sine. The first cases are $F_{n+3} = 2F_{n+1} + F_n$ and $F_{n+4} = 3F_{n+1} + 2F_n$. An induction on $k$ with $m = kn$ gives $F_n \mid F_{kn}$. For example, $F_3 = 2$ divides $F_6 = 8$ and $F_9 = 34$, $F_4 = 3$ divides $F_8 = 21$ and $F_{12} = 144$, and $F_5 = 5$ divides $F_{10} = 55$ and $F_{15} = 610$. This is the start of the theory of the divisibility of the sequence. In Mathlib the formula is `Nat.fib_add`, which has the form $F_{m+n+1} = F_m F_n + F_{m+1} F_{n+1}$, and the version for integer indices is `Int.fib_add`.

*Example.* With $n = 5$ and $m = 7$: $F_{12} = F_7 F_6 + F_6 F_5 = 13 \cdot 8 + 8 \cdot 5 = 104 + 40 = 144$. With $m = 3$: $F_{n+3} = F_3 F_{n+1} + F_2 F_n = 2F_{n+1} + F_n$, and for $n = 6$ this is $2 \cdot 13 + 8 = 34 = F_9$.

*Proof by induction on $m$.* Fix $n \ge 0$. For $m = 1$ the formula is $F_{n+1} = F_1 F_{n+1} + F_0 F_n = F_{n+1}$. For $m = 2$ it is $F_{n+2} = F_2 F_{n+1} + F_1 F_n = F_{n+1} + F_n$, which is the rule of the sequence. Let $m \ge 2$ and suppose that the formula holds for $m$ and for $m - 1$. Add the two instances:

$$F_{n+m+1} = F_{n+m} + F_{n+m-1} = (F_m + F_{m-1}) F_{n+1} + (F_{m-1} + F_{m-2}) F_n = F_{m+1} F_{n+1} + F_m F_n.$$

This is the formula for $m + 1$. $\square$

*Second proof, by the matrix.* For $n \ge 1$ and $m \ge 1$, the entry at the top right of $A^{m+n} = A^m A^n$ is $F_{m+n} = F_{m+1} F_n + F_m F_{n-1}$ (the top row of $A^m$ times the right column of $A^n$). Exchange the names $m$ and $n$ to get the formula of the theorem. For $n = 0$ the formula is trivial. $\square$

**Theorem C1.1.2.8.7 (the gcd of two Fibonacci numbers, TAOCP eq. 1.2.8(7)).** For all integers $m, n \ge 0$,

$$\gcd(F_m, F_n) = F_{\gcd(m, n)}.$$

Node: TATXFT35X5 · Lean: not yet stated

*Explanation.* The greatest common divisor of two Fibonacci numbers is a Fibonacci number, and the index is the gcd of the indices. The case $\gcd(m, n) = 1$ shows that $F_m$ and $F_n$ have no common factor when $m$ and $n$ have none. Another case: $F_m$ divides $F_n$ when $m$ divides $n$, as in the explanation of the addition formula, and for $m \ge 3$ the converse is true. Indeed $F_m \mid F_n$ gives $F_m = \gcd(F_m, F_n) = F_g$ with $g = \gcd(m, n) \le m$. For $m \ge 3$ and $g < m$ the value $F_g \le F_{m-1}$ is less than $F_m$, so $g = m$ and $m \mid n$. The condition $m \ge 3$ is needed: $F_2 = 1$ divides every $F_n$. In Mathlib this is `Nat.fib_gcd`, and the version on the integers is `Int.gcd_fib`. The equation is stated here with the proof of Theorem 1.2.8A, which is the stronger statement of the book: the set of the common divisors is the set of the divisors of $F_{\gcd(m,n)}$.

*Example.* $\gcd(F_{12}, F_{18}) = \gcd(144, 2584) = 8 = F_6$, and $\gcd(12, 18) = 6$. Also $\gcd(F_{15}, F_{20}) = \gcd(610, 6765) = 5 = F_5$. For coprime indices, $\gcd(F_8, F_9) = \gcd(21, 34) = 1 = F_1$.

*Proof.* See the proof of Theorem 1.2.8A below. The equation is its last sentence. $\square$

**Theorem C1.1.2.8.8 (Lucas, TAOCP Theorem 1.2.8A).** Let $m, n \ge 0$ and $g = \gcd(m, n)$. A positive integer $d$ divides both $F_m$ and $F_n$ if and only if $d$ divides $F_g$. In particular $\gcd(F_m, F_n) = F_g$.

Node: TA1TWRTPFK · Lean: not yet stated

*Explanation.* This is the strong form of the gcd theorem, and it is a statement about all common divisors, not only the greatest. The proof runs Euclid's algorithm on the indices. The two lemmas, eq. 1.2.8(8) and (9), say that the common divisors of $(F_m, F_n)$ do not change when $m$ is replaced by $m + n$ (the first lemma) or by $m \bmod n$ (the second). Euclid's algorithm on $(m, n)$ ends with the pair $(g, 0)$, and the common divisors of $(F_g, F_0) = (F_g, 0)$ are the divisors of $F_g$. The theorem is by Édouard Lucas (1876).

*Example.* Take $m = 12$ and $n = 18$. The common divisors of $144$ and $2584$ are $1, 2, 4, 8$, which are the divisors of $F_6 = 8$. The steps of Euclid's algorithm on the indices are $(12, 18) \to (18, 12) \to (12, 6) \to (6, 0)$. At each step the pair of Fibonacci numbers has the same common divisors: $(F_{12}, F_{18}) = (144, 2584)$, then $(F_{18}, F_{12}) = (2584, 144)$, then $(F_{12}, F_6) = (144, 8)$, then $(F_6, F_0) = (8, 0)$. The common divisors of $(144, 8)$ are again $1, 2, 4, 8$.

*Proof.* For a pair $(m, n)$ of nonnegative integers, let $D(m, n)$ be the set of the positive integers that divide both $F_m$ and $F_n$. By eq. 1.2.8(9), if $n \ge 1$ then $D(m, n) = D(m \bmod n, n)$. The claim is $D(m, n) = D(\gcd(m, n), 0)$. The proof is by strong induction on $n$ (the smaller of the pair after one step). If $n = 0$, then $\gcd(m, 0) = m$, and the claim is trivial. If $n \ge 1$, then $D(m, n) = D(n, m \bmod n)$ by the lemma and the symmetry of $D$, and $\gcd(m, n) = \gcd(n, m \bmod n)$ by the lemma of Algorithm 1.1E. Since $m \bmod n < n$, the hypothesis gives $D(n, m \bmod n) = D(\gcd(n, m \bmod n), 0)$. So $D(m, n) = D(g, 0)$.

Now $D(g, 0)$ is the set of the positive divisors of $F_g$, since each integer divides $F_0 = 0$. This is the first statement. For the second, $F_g$ is one of the common divisors. If $g \ge 1$, then $F_g \ge 1$, and every positive divisor of $F_g$ is at most $F_g$. So the greatest common divisor is $F_g$. If $g = 0$ then $m = n = 0$, and $\gcd(0, 0) = 0 = F_0$. $\square$

**Lemma C1.1.2.8.9 (the first step of Theorem 1.2.8A, TAOCP eq. 1.2.8(8)).** For all integers $m, n \ge 0$ and each positive integer $d$,

$$d \mid F_m \text{ and } d \mid F_n \iff d \mid F_{m+n} \text{ and } d \mid F_n.$$

Node: TAKVSF4GGN · Lean: not yet stated

*Explanation.* Adding $n$ to $m$ does not change the common divisors with $F_n$. The direction from left to right follows from the addition formula: if $d$ divides $F_m$ and $F_n$, then $d$ divides $F_{m+n}$. The other direction needs that $F_n$ and $F_{n+1}$ have no common factor, which is Cassini's identity. The reason is as follows. From the addition formula, a common divisor of $F_{m+n}$ and $F_n$ divides $F_m F_{n+1}$. The common divisor is a divisor of $F_n$, so it has no factor in common with $F_{n+1}$, and so it divides $F_m$.

*Example.* Let $n = 6$ and $m = 4$, so $F_n = 8$ and $F_m = 3$, $F_{m+n} = F_{10} = 55$. The common divisors of $(3, 8)$ are $\{1\}$, and the common divisors of $(55, 8)$ are $\{1\}$. With $m = 3$, $n = 6$: $F_3 = 2$, $F_6 = 8$, $F_9 = 34$. The common divisors of $(2, 8)$ are $1, 2$, and of $(34, 8)$ they are $1, 2$.

*Proof.* If $m = 0$, then $F_m = 0$ and both sides say "$d \mid F_n$". Let $m \ge 1$. By the addition formula with $m$ and $n$,

$$F_{m+n} = F_m F_{n+1} + F_{m-1} F_n.$$

($\Rightarrow$) If $d \mid F_m$ and $d \mid F_n$, then $d$ divides each of the two products on the right, so $d \mid F_{m+n}$. ($\Leftarrow$) Let $d \mid F_{m+n}$ and $d \mid F_n$. Then $d$ divides $F_{m+n} - F_{m-1}F_n = F_m F_{n+1}$. By Cassini's identity, $\gcd(F_n, F_{n+1}) = 1$. Since $d \mid F_n$, $\gcd(d, F_{n+1})$ divides $\gcd(F_n, F_{n+1}) = 1$. A number that divides a product and has no factor in common with one of the factors divides the other factor, so $d \mid F_m$. $\square$

**Lemma C1.1.2.8.10 (the second step of Theorem 1.2.8A, TAOCP eq. 1.2.8(9)).** For integers $m \ge 0$ and $n \ge 1$ and each positive integer $d$,

$$d \mid F_m \text{ and } d \mid F_n \iff d \mid F_{m \bmod n} \text{ and } d \mid F_n.$$

Node: TA1FRXMQ74 · Lean: not yet stated

*Explanation.* This is the version of the first lemma that corresponds to a whole run of subtractions. Write $m = kn + r$ with $r = m \bmod n$. The first lemma says that the common divisors with $F_n$ are the same for the indices $r$, $r + n$, $r + 2n$, and so on up to $r + kn = m$. The lemma is the reason why the proof of Theorem 1.2.8A can use the remainder, as Euclid's algorithm does.

*Example.* Take $m = 17$ and $n = 5$, so $r = 2$. The values are $F_{17} = 1597$, $F_5 = 5$, $F_2 = 1$. The common divisors of $(1597, 5)$ are $\{1\}$, and of $(1, 5)$ also $\{1\}$. With $m = 20$ and $n = 5$: $r = 0$, $F_{20} = 6765$ and $F_5 = 5$. The common divisors of $(6765, 5)$ are $1, 5$, and of $(F_0, F_5) = (0, 5)$ also $1, 5$.

*Proof.* For an integer $j \ge 0$ let $P(j)$ be the statement "$d \mid F_j$ and $d \mid F_n$". The first lemma, with $m$ replaced by $j$, says that $P(j) \iff P(j + n)$. By induction on $k$, $P(r) \iff P(r + kn)$ for each $k \ge 0$. With $m = r + kn$ this is the claim. $\square$

**Definition C1.1.2.8.11 (the generating function of the Fibonacci numbers, TAOCP eq. 1.2.8(10)).** The generating function of the Fibonacci numbers is the formal power series

$$G(z) = F_0 + F_1 z + F_2 z^2 + F_3 z^3 + \cdots = z + z^2 + 2z^3 + 3z^4 + 5z^5 + \cdots$$

Node: TAJ026XQAQ · Lean: not yet stated

*Explanation.* A generating function holds a whole sequence in one object. The coefficient of $z^n$ is the $n$-th term, and algebra on the function is algebra on the sequence. A formal power series is an infinite sum that is never evaluated: two such series are equal if they have the same coefficients, and they are added and multiplied by the rules of polynomials. This is the setting where the question "does $G(z)$ exist?" of the book has the answer yes at once. For the real or complex value of $z$ the series converges when $|z| < 1/\phi = 0.618\ldots$, since $F_n \le \phi^{n-1}$ (eq. 1.2.1(3)) and a geometric series with ratio $\phi |z| < 1$ converges. Section 1.2.9 builds a theory of the formal series. The project has `TAOCP.ogf`, with `TAOCP.coeff_ogf` for the coefficient, in `PowerSeries` of Mathlib.

*Example.* The first six terms are $0 + z + z^2 + 2z^3 + 3z^4 + 5z^5$. At $z = \frac13$ the sum is $\sum F_n 3^{-n} = 0.6$ to the precision of the first 80 terms. This is the value that the closed form of the next theorem gives, $\frac13 / (1 - \frac13 - \frac19) = \frac13 \cdot \frac95 = \frac35$.

*Proof.* The statement is a definition, so there is no proof. The only fact to check is that the series makes sense, and for this it is enough that the coefficients $F_n$ are integers, which holds by the definition of the sequence. $\square$

**Theorem C1.1.2.8.12 (the closed form of the generating function, TAOCP eq. 1.2.8(11)).** The generating function satisfies

$$G(z) = \frac{z}{1 - z - z^2}.$$

Node: TAG6CC9W9B · Lean: not yet stated

*Explanation.* The quotient is a rational function, and so the whole sequence $F_0, F_1, F_2, \ldots$ is described by one fraction with a quadratic denominator. The denominator $1 - z - z^2$ is the rule $F_{n+2} - F_{n+1} - F_n = 0$ written as a polynomial. The numerator $z$ comes from the starting values. Any sequence with a linear recursion with constant coefficients has a generating function of this form, a polynomial divided by a polynomial. This is the general method of Section 1.2.9, and it is the method of de Moivre (1722).

*Example.* Expand $z/(1 - z - z^2)$ as a power series by long division: $z/(1 - z - z^2) = z(1 + (z + z^2) + (z + z^2)^2 + \cdots)$. The terms with $z^1$ to $z^5$ are $z$, then $z \cdot z = z^2$, then $z(z^2 + z^2) = 2z^3$, then $z(z^3 + 2z^3) = 3z^4$, then $5z^5$. These are $F_1, \ldots, F_5$.

*Proof.* Compute the product of $G(z)$ with $1 - z - z^2$ in the ring of formal power series. The coefficient of $z^n$ in $(1 - z - z^2)G(z)$ is $F_n - F_{n-1} - F_{n-2}$, where terms with a negative index are $0$. For $n = 0$ it is $F_0 = 0$. For $n = 1$ it is $F_1 - F_0 = 1$. For $n \ge 2$ it is $F_n - F_{n-1} - F_{n-2} = 0$. So $(1 - z - z^2)G(z) = z$. The polynomial $1 - z - z^2$ has constant term $1$, so it has an inverse in the ring of formal power series, and $G(z) = z/(1 - z - z^2)$. $\square$

**Theorem C1.1.2.8.13 (the partial fractions of the generating function, TAOCP eq. 1.2.8(12)).** With $\hat\phi = (1 - \sqrt5)/2$,

$$G(z) = \frac1{\sqrt5} \Bigl( \frac1{1 - \phi z} - \frac1{1 - \hat\phi z} \Bigr).$$

Node: TANX9HQRXX · Lean: not yet stated

*Explanation.* The denominator of $G$ is a product of two factors with one root each, and this is the reason for the partial fractions. The two fractions on the right are geometric series, and a geometric series has a power of a fixed number as its coefficient. So this form leads to the closed form of $F_n$. The book says that the partial fractions come "after a little calculation". The calculation is the check below, with the two facts that $\phi + \hat\phi = 1$ and $\phi \hat\phi = -1$.

*Example.* At $z = \frac13$: $\frac1{1 - \phi/3} = 2.1708$ and $\frac1{1 - \hat\phi/3} = 0.8292$ to four digits. The difference is $1.3416$ and $1.3416/\sqrt5 = 0.6$. This is $\frac35$, the value of the closed form at $z = \frac13$.

*Proof.* The product of the two denominators is $(1 - \phi z)(1 - \hat\phi z) = 1 - (\phi + \hat\phi) z + \phi\hat\phi z^2 = 1 - z - z^2$, by the next definition. Put the two fractions over this common denominator:

$$\frac1{1 - \phi z} - \frac1{1 - \hat\phi z} = \frac{(1 - \hat\phi z) - (1 - \phi z)}{(1 - \phi z)(1 - \hat\phi z)} = \frac{(\phi - \hat\phi) z}{1 - z - z^2}.$$

Since $\phi - \hat\phi = \sqrt5$, the factor $1/\sqrt5$ cancels it, and the result is $z/(1 - z - z^2) = G(z)$. $\square$

**Definition C1.1.2.8.14 (the conjugate of the golden ratio, TAOCP eq. 1.2.8(13)).** The conjugate of $\phi$ is the number

$$\hat\phi = 1 - \phi = \frac{1 - \sqrt5}{2} = -0.6180339887\ldots$$

Node: TAQ5FQ0YDD · Lean: not yet stated

*Explanation.* The number $\hat\phi$ is the other root of $x^2 = x + 1$. The two roots satisfy $\phi + \hat\phi = 1$ and $\phi\hat\phi = -1$, as the sum and the product of the roots of $x^2 - x - 1$. So $\hat\phi = -1/\phi$, and $|\hat\phi| < 1$. This last fact is why $\hat\phi^n$ is small for large $n$. In Mathlib, `Real.goldenConj` is this number, with `Real.goldenRatio_add_goldenConj`, `Real.goldenRatio_mul_goldenConj`, `Real.goldenConj_sq` and `Real.goldenConj_neg`.

*Example.* With $\phi = 1.6180340$: $\hat\phi = -0.6180340$, $\phi + \hat\phi = 1$, and $\phi\hat\phi = -1.0000000$. The powers are $\hat\phi^2 = 0.3819660$, $\hat\phi^3 = -0.2360680$ and $\hat\phi^4 = 0.1458980$, which get small. The check of the equation: $\hat\phi^2 = 0.3819660 = \hat\phi + 1$.

*Proof of the sum and the product.* $\phi + \hat\phi = (1 + \sqrt5 + 1 - \sqrt5)/2 = 1$. $\phi\hat\phi = (1 - 5)/4 = -1$. For the equation, $\hat\phi^2 = \hat\phi \cdot \hat\phi = \hat\phi (1 - \phi) = \hat\phi - \hat\phi\phi = \hat\phi + 1$. $\square$

**Theorem C1.1.2.8.15 (Binet's formula, TAOCP eq. 1.2.8(14)).** For each integer $n \ge 0$,

$$F_n = \frac{1}{\sqrt5} (\phi^n - \hat\phi^n).$$

Node: TA1S39F0N4 · Lean: not yet stated

*Explanation.* The Fibonacci numbers are an explicit expression in two powers. The numbers inside are irrational, but the difference is an integer. The formula was found in the early 18th century, by Daniel Bernoulli (1728), and Abraham de Moivre (1722) solved general linear recurrences in the same way. In Mathlib the formula is `Real.coe_fib_eq`.

*Example.* For $n = 10$: $\phi^{10} = 122.99187$ and $\hat\phi^{10} = 0.00813$. The difference is $122.98374$, and $122.98374/\sqrt5 = 55.00000$. This is $F_{10}$. For $n = 5$: $\phi^5 = 11.09017$, $\hat\phi^5 = -0.09017$, and $(11.09017 + 0.09017)/2.23607 = 5.00000$.

*Proof from the generating function.* By eq. 1.2.8(12), $G(z)$ is the difference of two geometric series. The series $1/(1 - \phi z)$ is $\sum \phi^n z^n$ (check by multiplication by $1 - \phi z$), and the same holds for $\hat\phi$. So $G(z) = \frac1{\sqrt5}\sum_n (\phi^n - \hat\phi^n) z^n$. Two formal series are equal exactly when they have the same coefficients, and by the definition of $G$ the coefficient of $z^n$ is $F_n$. $\square$

*Second proof, by induction.* The formula holds for $n = 0$: $(1 - 1)/\sqrt5 = 0$. It holds for $n = 1$: $(\phi - \hat\phi)/\sqrt5 = 1$. Let $n \ge 0$ and suppose that it holds for $n$ and $n + 1$. Both $\phi$ and $\hat\phi$ satisfy $x^2 = x + 1$, so $x^{n+2} = x^{n+1} + x^n$ for $x = \phi$ and $x = \hat\phi$. Subtracting the two equations and dividing by $\sqrt5$ shows that the sequence of the right sides satisfies the rule of the Fibonacci numbers. So it equals $F_{n+2}$. $\square$

**Theorem C1.1.2.8.16 (the nearest integer, TAOCP eq. 1.2.8(15)).** For each integer $n \ge 0$, $F_n$ is the integer nearest to $\phi^n/\sqrt5$. More exactly, $\phi^n/\sqrt5 - F_n = \hat\phi^n/\sqrt5$, which has absolute value less than $\frac12$, and the sign $(-1)^n$.

Node: TAQBM3B4M9 · Lean: not yet stated

*Explanation.* The second term of Binet's formula is small. Since $|\hat\phi| < 1$, the quantity $|\hat\phi^n/\sqrt5|$ is at most $1/\sqrt5 = 0.447$, and it tends to $0$ as $n$ grows. So a computer can find $F_n$ by one power and a rounding. The error is of the size $\phi^{-n}/\sqrt5$, and for $n = 30$ the number $\phi^{30}/\sqrt5$ differs from $F_{30}$ by only $2.4 \times 10^{-7}$. The sign shows that $\phi^n/\sqrt5$ is above $F_n$ for even $n$ and below it for odd $n$ (exercise 1.2.8-10).

*Example.*

| $n$ | $F_n$ | $\phi^n/\sqrt5$ | $\hat\phi^n/\sqrt5$ |
|---|---|---|---|
| 0 | 0 | 0.4472136 | 0.4472136 |
| 1 | 1 | 0.7236068 | $-0.2763932$ |
| 2 | 1 | 1.1708204 | 0.1708204 |
| 5 | 5 | 4.9596748 | $-0.0403252$ |
| 10 | 55 | 55.0036361 | 0.0036361 |
| 11 | 89 | 88.9977528 | $-0.0022472$ |
| 20 | 6765 | 6765.0000296 | 0.0000296 |

For $n = 0$ the rounding gives $0$, since $0.447 < \frac12$.

*Proof.* By Binet's formula, $\phi^n/\sqrt5 - F_n = \hat\phi^n/\sqrt5$. For $n \ge 0$ the bound $0 < |\hat\phi|^n \le 1$ holds, so $|\hat\phi^n/\sqrt5| \le 1/\sqrt5 < \frac12$, since $\sqrt5 > 2$. An integer that differs from a real number $x$ by less than $\frac12$ is the integer nearest to $x$. The sign of $\hat\phi^n$ is the sign of $\hat\phi$ to the $n$, which is $(-1)^n$ since $\hat\phi < 0$. $\square$

**Theorem C1.1.2.8.17 (the square of the generating function, TAOCP eq. 1.2.8(16)).** In the ring of formal power series,

$$G(z)^2 = \frac15 \Bigl( \frac1{(1 - \phi z)^2} + \frac1{(1 - \hat\phi z)^2} - \frac2{1 - z - z^2} \Bigr).$$

Node: TAXSMB21MZ · Lean: not yet stated

*Explanation.* The square of a sum of two terms has the two squares and the cross term, and the cross term here has the product of the two fractions, which is $1/(1 - z - z^2)$. The right side has three terms, each with a simple series, so the coefficients of $G(z)^2$ can be read off. This is the use of the closed form: a product of two sequences, in the sense of convolution, is turned into a sum of three simple sequences. The convolution of two series is explained in Section 1.2.9.

*Example.* At $z = \frac13$: $G(z)^2 = 0.36$. On the right: $\frac1{(1 - \phi/3)^2} = 4.7125$, $\frac1{(1 - \hat\phi/3)^2} = 0.6875$, $\frac2{1 - z - z^2} = 3.6$. The sum of the first two minus the third is $4.7125 + 0.6875 - 3.6 = 1.8000$, and $\frac15 \cdot 1.8 = 0.36$.

*Proof.* Square the partial fractions of eq. 1.2.8(12): with $a = 1/(1 - \phi z)$ and $b = 1/(1 - \hat\phi z)$, the square is $G^2 = \frac15 (a - b)^2 = \frac15 (a^2 + b^2 - 2ab)$. The product is $ab = 1/((1 - \phi z)(1 - \hat\phi z)) = 1/(1 - z - z^2)$, as in the proof of the partial fractions. $\square$

**Lemma C1.1.2.8.18 (a power of $\phi$ in the basis $\phi$, $1$).** For each integer $n \ge 1$, $\phi^n = F_n \phi + F_{n-1}$, and the same holds for $\hat\phi$. Consequently $\phi^n + \hat\phi^n = F_n + 2F_{n-1}$.

Node: none · Lean: not yet stated

*Explanation.* Each power of $\phi$ is a combination of $\phi$ and $1$ with integer coefficients, and the coefficients are Fibonacci numbers (this is exercise 1.2.8-11). The lemma is needed to put the sum $\phi^n + \hat\phi^n$, which appears after the use of eq. 1.2.8(16), in the form of Fibonacci numbers.

*Example.* For $n = 4$: $\phi^4 = 3\phi + 2 = 6.8541$, and $F_4 \phi + F_3 = 3 \cdot 1.6180340 + 2 = 6.8541020$. The sum $\phi^4 + \hat\phi^4 = 6.8541020 + 0.1458980 = 7 = F_4 + 2F_3 = 3 + 4$.

*Proof.* For $n = 1$: $\phi = F_1 \phi + F_0$. Let $n \ge 1$ and suppose that $\phi^n = F_n\phi + F_{n-1}$. Multiply by $\phi$ and use $\phi^2 = \phi + 1$: $\phi^{n+1} = F_n(\phi + 1) + F_{n-1}\phi = (F_n + F_{n-1})\phi + F_n = F_{n+1}\phi + F_n$. The proof for $\hat\phi$ is the same, since $\hat\phi^2 = \hat\phi + 1$. Add the two equations and use $\phi + \hat\phi = 1$: $\phi^n + \hat\phi^n = F_n \cdot 1 + 2F_{n-1}$. $\square$

**Theorem C1.1.2.8.19 (the convolution of the Fibonacci numbers, TAOCP eq. 1.2.8(17)).** For each integer $n \ge 1$,

$$\sum_{k=0}^{n} F_k F_{n-k} = \frac15 \bigl( (n+1)(\phi^n + \hat\phi^n) - 2F_{n+1} \bigr) = \frac15 (n+1)(F_n + 2F_{n-1}) - \frac25 F_{n+1} = \frac15 (n-1) F_n + \frac25 n F_{n-1}.$$

Node: TAF9PG9N45 · Lean: not yet stated

*Explanation.* The sum of the products $F_k F_{n-k}$ is a convolution, and the coefficient of $z^n$ in $G(z)^2$ is exactly this sum. The theorem finds a closed form for it. It is not a Fibonacci number, but a combination of two Fibonacci numbers with coefficients that are linear in $n$. The first term has a factor $n$ that comes from the series of $1/(1 - \phi z)^2$. This is the first example of the rule that a repeated root of the denominator gives a factor of $n$.

*Example.* For $n = 6$: $F_0F_6 + F_1F_5 + F_2F_4 + F_3F_3 + F_4F_2 + F_5F_1 + F_6F_0 = 0 + 5 + 3 + 4 + 3 + 5 + 0 = 20$. The formula gives $\frac15(5 \cdot 8 + 12 \cdot 5) = \frac15(40 + 60) = 20$. The first values of the sum for $n = 1, \ldots, 8$ are $0, 1, 2, 5, 10, 20, 38, 71$.

*Proof.* The coefficient of $z^n$ in $G(z)^2$ is the convolution $\sum_{k=0}^n F_kF_{n-k}$ by the product rule for series (Section 1.2.9). Read the coefficient from eq. 1.2.8(16). The series $1/(1 - \phi z)^2$ is the square of $\sum \phi^n z^n$, so the coefficient of $z^n$ in it is $\sum_{k=0}^n \phi^k\phi^{n-k} = (n+1)\phi^n$. The same holds for $\hat\phi$. The coefficient of $z^n$ in $1/(1 - z - z^2)$ is $F_{n+1}$, since $z/(1 - z - z^2) = G(z)$ and the shift by one place moves the coefficient. Hence the coefficient of $z^n$ in $G^2$ is $\frac15((n+1)\phi^n + (n+1)\hat\phi^n - 2F_{n+1})$. By the lemma, $\phi^n + \hat\phi^n = F_n + 2F_{n-1}$ for $n \ge 1$. This gives the second form. For the third form use $F_{n+1} = F_n + F_{n-1}$:

$$(n+1)(F_n + 2F_{n-1}) - 2(F_n + F_{n-1}) = (n-1) F_n + 2n F_{n-1}.$$

Divide by $5$. $\square$

### Algorithms and programs

Section 1.2.8 has no algorithm and no program. It mentions Algorithm 1.1E twice. Its proof of Lucas's theorem follows the steps of Euclid's algorithm on the indices, and the history of the section names the bound of E. Leger (1837) on the work of the algorithm: for inputs $m, n \le F_k$, the division step of Algorithm 1.1E is done no more than $k - 1$ times. The full statement and its proof are Theorem 4.5.3F of the book. The fast way to compute $F_n$ with the matrix of eq. 1.2.8(5), by repeated squaring, is not an algorithm of the book, but it is a good use of the theorem.

### The exercises

The table has the exercises of Section 1.2.8. The kind is the class of spec 06.3 that C1 proposes, and the indexer of S0 fixes it in the map. The book marks no exercise of this section as recommended in the text that C1 reads.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.8-1 | 10 | | K3 | not yet stated | X1, 1.2.8-1 |
| 1.2.8-2 | 20 | ▶ | K3 | not yet stated | X1, 1.2.8-2 |
| 1.2.8-3 | 25 | | K5 | not yet stated | X1, 1.2.8-3 |
| 1.2.8-4 | 14 | ▶ | K3 | not yet stated | X1, 1.2.8-4 |
| 1.2.8-5 | 20 | | K3 | not yet stated | X1, 1.2.8-5 |
| 1.2.8-6 | 10 | HM | K1 | not yet stated | X1, 1.2.8-6 |
| 1.2.8-7 | 15 | ▶ | K1 | not yet stated | X1, 1.2.8-7 |
| 1.2.8-8 | 15 | | K3 | not yet stated | X1, 1.2.8-8 |
| 1.2.8-9 | 20 | M | K2 | not yet stated | X1, 1.2.8-9 |
| 1.2.8-10 | 15 | | K2 | not yet stated | X1, 1.2.8-10 |
| 1.2.8-11 | 20 | M | K1 | not yet stated | X1, 1.2.8-11 |
| 1.2.8-12 | 26 | ▶ M | K3 | not yet stated | X1, 1.2.8-12 |
| 1.2.8-13 | 22 | ▶ M | K3 | not yet stated | X1, 1.2.8-13 |
| 1.2.8-14 | 28 | M | K3 | not yet stated | X1, 1.2.8-14 |
| 1.2.8-15 | 22 | M | K3 | not yet stated | X1, 1.2.8-15 |
| 1.2.8-16 | 20 | ▶ M | K1 | not yet stated | X1, 1.2.8-16 |
| 1.2.8-17 | 24 | M | K1 | not yet stated | X1, 1.2.8-17 |
| 1.2.8-18 | 20 | | K2 | not yet stated | X1, 1.2.8-18 |
| 1.2.8-19 | 27 | ▶ M | K3 | not yet stated | X1, 1.2.8-19 |
| 1.2.8-20 | 16 | M | K3 | not yet stated | X1, 1.2.8-20 |
| 1.2.8-21 | 25 | M | K3 | not yet stated | X1, 1.2.8-21 |
| 1.2.8-22 | 20 | ▶ M | K1 | not yet stated | X1, 1.2.8-22 |
| 1.2.8-23 | 23 | M | K1 | not yet stated | X1, 1.2.8-23 |
| 1.2.8-24 | 20 | HM | K3 | not yet stated | X1, 1.2.8-24 |
| 1.2.8-25 | 21 | M | K1 | not yet stated | X1, 1.2.8-25 |
| 1.2.8-26 | 20 | ▶ M | K1 | not yet stated | X1, 1.2.8-26 |
| 1.2.8-27 | 20 | M | K1 | not yet stated | X1, 1.2.8-27 |
| 1.2.8-28 | 21 | M | K3 | not yet stated | X1, 1.2.8-28 |
| 1.2.8-29 | 23 | ▶ M | K1 | not yet stated | X1, 1.2.8-29 |
| 1.2.8-30 | 38 | ▶ M | K1 | not yet stated | X1, 1.2.8-30 |
| 1.2.8-31 | 20 | M | K1 | not yet stated | X1, 1.2.8-31 |
| 1.2.8-32 | 24 | M | K1 | not yet stated | X1, 1.2.8-32 |
| 1.2.8-33 | 24 | HM | K1 | not yet stated | X1, 1.2.8-33 |
| 1.2.8-34 | 24 | ▶ M | K1 | not yet stated | X1, 1.2.8-34 |
| 1.2.8-35 | 24 | M | K1 | not yet stated | X1, 1.2.8-35 |
| 1.2.8-36 | 32 | ▶ M | informal | not yet stated | X1, 1.2.8-36 |
| 1.2.8-37 | 35 | ▶ M | K3 | not yet stated | X1, 1.2.8-37 |
| 1.2.8-38 | 35 | | K5 | not yet stated | X1, 1.2.8-38 |
| 1.2.8-39 | 24 | M | K3 | not yet stated | X1, 1.2.8-39 |
| 1.2.8-40 | 25 | M | K3 | not yet stated | X1, 1.2.8-40 |
| 1.2.8-41 | 25 | ▶ M | K1 | not yet stated | X1, 1.2.8-41 |
| 1.2.8-42 | 26 | M | K1 | not yet stated | X1, 1.2.8-42 |

The order to do them: 1.2.8-1, 4 and 5 first, to get used to the numbers. Then 1.2.8-6, 7 and 8, which are about the matrix form, about composite indices and about the extension to negative indices. Exercise 1.2.8-9 asks which of the identities of the section survive with negative indices, and 1.2.8-17 is the general form of Cassini's identity in that setting. Exercises 1.2.8-11, 12, 13 and 20 use the lemma $\phi^n = F_n\phi + F_{n-1}$ or the generating function, and they train the method of the section. Exercises 1.2.8-14 and 15 are the same method with an extra term in the recursion. Exercises 1.2.8-16, 22, 23 and 25 connect the numbers with binomial coefficients. Exercises 1.2.8-26 and 27 give the behavior of $F_p$ modulo a prime $p$, and 1.2.8-32 is the remainder of one Fibonacci number by another. Exercises 1.2.8-34, 35, 41 and 42 are about the Fibonacci number system and the phi number system, and they are done together. Exercise 1.2.8-30 is the hardest of the set that has a proof, and it comes after 1.2.8-29, the Fibonomial coefficients. Exercises 1.2.8-37 and 38 are the game of chips of Gaskell and Whinihan, and the Fibonacci number system of exercise 34 is its key. Exercises 1.2.8-3 and 38 ask for programs.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 6a92ed9) has no declaration for an item of Section 1.2.8 yet, so each Node line of this chapter says "not yet stated". It has `TAOCP.fibInt`, the extension of the Fibonacci numbers to all integers, with `TAOCP.fibInt_natCast` and `TAOCP.fibInt_neg_natCast`, in `TAOCP/Notation/Fibonacci.lean`, and `TAOCP.ogf` and `TAOCP.coeff_ogf_mul` for generating functions in `TAOCP/Notation/GenFun.lean`. The Mathlib names that the statements will use are these. Each name was found in the source of Mathlib at the time of writing.

- The sequence: `Nat.fib`, with `Nat.fib_zero`, `Nat.fib_one` and `Nat.fib_add_two` for eq. 1.2.8(2). For all integer indices there is `Int.fib`, with `Int.fib_add_two`, `Int.fib_neg_natCast` for $F_{-n} = (-1)^{n+1}F_n$ and `Int.fib_neg`.
- The golden ratio and its conjugate: `Real.goldenRatio` and `Real.goldenConj`, with `Real.goldenRatio_sq` and `Real.goldenConj_sq` for the equation $x^2 = x + 1$, `Real.goldenRatio_add_goldenConj` and `Real.goldenRatio_mul_goldenConj` for the sum $1$ and the product $-1$, and `Real.goldenConj_neg` for the sign.
- Binet's formula, eq. 1.2.8(14): `Real.coe_fib_eq`, with `Real.coe_fib_eq'` as the same formula for the functions of $n$, and `Real.coe_intFib_eq` for all integer indices.
- Cassini's identity and the addition formula: `Int.fib_succ_mul_fib_pred_sub_fib_sq` for the integer-indexed sequence, `Nat.fib_add` and `Int.fib_add` for the addition formula, and `Nat.fib_coprime_fib_succ` for the consequence on common factors.
- The gcd theorem: `Nat.fib_gcd` for $\gcd(F_m, F_n) = F_{\gcd(m,n)}$ and `Int.gcd_fib`. The divisibility `Int.fib_dvd` is the statement that $m \mid n$ gives $F_m \mid F_n$. Mathlib has no statement of the form "the set of common divisors is the set of divisors of $F_g$", so a Lean form of Theorem 1.2.8A is stated with `Nat.fib_gcd` and the divisibility of a common divisor.
- Mathlib has no theorem for the matrix form of eq. 1.2.8(5) and for the generating function $z/(1 - z - z^2)$ of the sequence. They are stated in `PowerSeries` and in `Matrix` of Mathlib. The nearest integer, eq. 1.2.8(15), is a statement with `round` and `Real.coe_fib_eq`.

Theorem 1.2.8A has the divisors as a set, and this is a statement about all common divisors. The fidelity choice for a Lean statement is the form "for each $d$, $d \mid F_m \wedge d \mid F_n \leftrightarrow d \mid F_{\gcd(m,n)}$", which is the book's form and is stronger than `Nat.fib_gcd`.

### Notes and history

The sequence is older than Leonardo of Pisa. Indian writers on poetic meter knew it first. A meter of total length $n$ made of short syllables (one beat) and long syllables (two beats) can be built in $F_{n+1}$ ways, and Gopala (before 1135) and Hemacandra (about 1150) list these counts. Johannes Kepler (1611) wrote about the numbers, and he noticed that the ratios of the neighbors tend to a limit. The limit $\phi$ of the ratios $F_{n+1}/F_n$ was already known to Simon Jacob (died 1564), a German teacher of arithmetic.

The name "Fibonacci numbers" is due to Édouard Lucas, who found the great theorems of the sequence in the 1870s, including Theorem 1.2.8A (1876) and the proof that the number $2^{127} - 1$ is prime (1876), which used the related sequence $L_n = \phi^n + \hat\phi^n$. Binet's name is attached to eq. 1.2.8(14), but the formula was known to Daniel Bernoulli and Leonhard Euler about a century before Jacques Binet (1843). The method by generating functions goes back to Abraham de Moivre. Cassini's identity was found by Johannes Kepler before J. D. Cassini published it in 1680. The golden ratio has a long literature: Euclid has the extreme and mean ratio in the Elements, and H. S. M. Coxeter gives a survey. The identity of exercise 1.2.8-41 is from Yuri Matiyasevich (1990).

The bound of E. Leger (1837) on the steps of Euclid's algorithm was the first application of the sequence to an algorithm, and Theorem 4.5.3F gives it in full. Later chapters use the numbers for the Fibonacci search (Section 6.2.1), for the merge sort with polyphase merging (Section 5.4.2) and for the Fibonacci heaps of the literature. The numbers also come up in the exercises on the Zeckendorf representation (exercise 1.2.8-34), which writes each positive integer as a sum of non-adjacent Fibonacci numbers in exactly one way.

The project has no errata of Section 1.2.8 to report.
