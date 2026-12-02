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

A sequence in which each term is the sum of the two before it looks too simple to hold much, yet the Fibonacci numbers $F_n$ carry identities, a divisibility law and an exact formula, and the rest of TAOCP draws on all three. Section 1.2.8 proves Cassini's identity, the addition formula, a matrix form, and Lucas's theorem that $\gcd(F_m, F_n) = F_{\gcd(m,n)}$, whose proof is Euclid's algorithm run on the indices. Then it packs the whole sequence into the generating function $G(z) = z/(1 - z - z^2)$, splits that fraction into partial fractions, and reads off the closed form $F_n = (\phi^n - \hat\phi^n)/\sqrt5$ with the golden ratio $\phi$ and its conjugate $\hat\phi$. The same function gives two more results: $F_n$ is the integer nearest to $\phi^n/\sqrt5$, and the sum $\sum_k F_k F_{n-k}$ has a closed form. The reader needs induction (Section 1.2.1), the greatest common divisor (Section 1.1) and the binomial coefficients (Section 1.2.6); generating functions are developed in general in Section 1.2.9.

### The ideas

The identities of the section come in two kinds of proof. One is induction on $n$ with the rule $F_{n+2} = F_{n+1} + F_n$. The other uses the $2 \times 2$ matrix $A$ with rows $(1, 1)$ and $(1, 0)$, whose powers have the Fibonacci numbers as entries: the determinant of $A^n$ gives Cassini's identity, and the rule $A^{m+n} = A^m A^n$ gives the addition formula.

The theorem on greatest common divisors is Euclid's algorithm in disguise. The addition formula shows that a number dividing $F_m$ and $F_n$ divides $F_{m+n}$, and, because consecutive Fibonacci numbers have no common factor, the converse holds too. So the pairs $(F_m, F_n)$ and $(F_{m+n}, F_n)$ have the same common divisors. Subtracting $n$ from $m$ as often as possible turns the pair into $(F_r, F_n)$ with $r = m \bmod n$, which is one step of Euclid's algorithm on the indices with the common divisors unchanged, and at the end the pair is $(F_g, F_0)$ with $g = \gcd(m, n)$.

For the closed form, let $G(z) = \sum F_n z^n$. Multiply by $z$ and by $z^2$ and subtract both from $G(z)$: the rule of the sequence kills every term but one, and $(1 - z - z^2) G(z) = z$. The step that the book takes with "if $G(z)$ exists" is made exact by working with formal power series, which are objects of algebra and need no convergence; dividing by $1 - z - z^2$ is allowed because this polynomial has constant term $1$. The polynomial factors as $(1 - \phi z)(1 - \hat\phi z)$, so $z/(1 - z - z^2)$ is a difference of two fractions with one factor each, and each is a geometric series. The coefficient of $z^n$ is then a difference of two powers, and because the second power is small, $F_n$ is near $\phi^n/\sqrt5$.

The generating function also does something that no induction on the rule suggests: it adds the products $F_k F_{n-k}$. That sum is the coefficient of $z^n$ in $G(z)^2$, and squaring the partial fractions brings in $1/(1 - \phi z)^2$, whose coefficients $(n+1)\phi^n$ carry a factor linear in $n$. So the answer is a combination of Fibonacci numbers with coefficients that grow with $n$, and the identity $\phi^n = F_n \phi + F_{n-1}$ converts the powers of $\phi$ back into Fibonacci numbers.

### Definitions, results and proofs

The section starts with the sequence itself, listed before it is defined, since a reader should be able to test every formula that follows on small values.

**Example C1.1.2.8.1 (the first Fibonacci numbers, TAOCP eq. 1.2.8(1)).** The sequence of the Fibonacci numbers begins

$$0, 1, 1, 2, 3, 5, 8, 13, 21, 34, \ldots$$

Node: TA1E5QGY2H · Lean: not yet stated

Each number after the first two is the sum of the two before it. The sequence starts at index $0$ with value $0$, and $F_1 = F_2 = 1$ are equal, so it is strictly increasing only from $F_2$ on. The first 25 values, from $F_0$ to $F_{24}$, are $0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657, 46368$, and each is the sum of its two predecessors, for instance $17711 = 10946 + 6765$. Later values are $F_{30} = 832040$ and $F_{40} = 102334155$.

*Proof.* The statement is a list of values, and the next definition gives the rule that produces them. The rule reproduces the list: $F_2 = 1 + 0 = 1$, $F_3 = 1 + 1 = 2$, $F_4 = 2 + 1 = 3$, $F_5 = 3 + 2 = 5$, $F_6 = 5 + 3 = 8$, $F_7 = 13$, $F_8 = 21$, $F_9 = 34$. $\square$

**Definition C1.1.2.8.2 (the Fibonacci numbers, TAOCP eq. 1.2.8(2)).** The Fibonacci numbers are the integers given by

$$F_0 = 0, \qquad F_1 = 1, \qquad F_{n+2} = F_{n+1} + F_n \quad (n \ge 0).$$

Node: TA3CRES79K · Lean: not yet stated

A recursion of order two needs two starting values, and then it defines one integer for each $n \ge 0$. The numbers carry the name of Leonardo of Pisa, called Fibonacci, who put them in a problem about rabbits in 1202. A pair gives birth to a pair each month from the age of one month, so a pair born in one month bears its first pair in the month after next, and no rabbit dies. Start with one pair that is old enough to breed; the number of pairs after $n$ months is $F_{n+2}$, because each month's total is the previous total plus one new pair for each pair that was alive two months before, and those are exactly the pairs old enough to breed. The same recursion counts the ways to write $n$ as an ordered sum of $1$s and $2$s, which is $F_{n+1}$ (exercise 1.2.8-16 is the related sum of binomial coefficients). In the rabbit problem the counts at the end of months $0, 1, 2, 3, 4, \ldots$ are $1, 2, 3, 5, 8, \ldots$, and after $12$ months the count is $F_{14} = 377$.

The rule can also be run backwards, as $F_n = F_{n+2} - F_{n+1}$, and this defines $F_n$ for negative $n$: $F_1 = F_3 - F_2 = 2 - 1 = 1$, $F_0 = F_2 - F_1 = 0$, $F_{-1} = F_1 - F_0 = 1$, $F_{-2} = F_0 - F_{-1} = -1$, $F_{-3} = F_{-1} - F_{-2} = 2$. In general $F_{-n} = (-1)^{n+1} F_n$ (exercise 1.2.8-8).

*Proof that the rule has one solution.* The two starting values and the rule fix $F_n$ for $n = 2, 3, \ldots$ in turn, so there is at most one sequence, and one exists because the rule gives each value from the two before it. By induction on $n$ each $F_n$ is a nonnegative integer, and $F_n \ge 1$ for $n \ge 1$, since $F_{n+2} = F_{n+1} + F_n \ge 1 + 0$ when $n \ge 0$. $\square$

The next number appears in every closed form, and it arises from the equation that the recursion suggests.

**Definition C1.1.2.8.3 (the golden ratio, TAOCP eq. 1.2.8(3)).** The golden ratio is the number

$$\phi = \frac{1 + \sqrt5}{2} = 1.6180339887\ldots$$

Node: TAPK7STDZ5 · Lean: not yet stated

The number $\phi$ is the positive root of $x^2 = x + 1$ (eq. 1.2.1(5)), the equation obtained by looking for solutions $x^n$ of the Fibonacci rule. Dividing by $x$ gives $x = 1 + 1/x$, so $1/\phi = \phi - 1 = 0.6180339887\ldots$. The old Greek name is the extreme and mean ratio: cut a segment into parts $A > B$ so that the whole is to $A$ as $A$ is to $B$, and this ratio is $\phi$. It belongs in a section on the Fibonacci numbers because the ratios $F_{n+1}/F_n$ tend to $\phi$ and $F_n$ is close to $\phi^n/\sqrt5$. The ratios for $n = 1, \ldots, 10$ are $1, 2, 1.5, 1.667, 1.6, 1.625, 1.615, 1.619, 1.6176, 1.6182$. They lie alternately above and below $\phi$, and the last is $89/55 = 1.61818$ against $\phi = 1.61803$.

*Proof that $\phi^2 = \phi + 1$.* Squaring gives $\phi^2 = (1 + 2\sqrt5 + 5)/4 = (3 + \sqrt5)/2 = 1 + (1 + \sqrt5)/2$. Numerically, $\phi^2 = 2.6180340 = \phi + 1$. $\square$

With the sequence and its ratio in hand, the first identity says that a Fibonacci number is nearly the geometric mean of its neighbours.

**Theorem C1.1.2.8.4 (Cassini's identity, TAOCP eq. 1.2.8(4)).** For each integer $n \ge 1$,

$$F_{n+1} F_{n-1} - F_n^2 = (-1)^n.$$

Node: TA6QETC2S6 · Lean: not yet stated

The product of the two neighbours of $F_n$ differs from $F_n^2$ by only $1$, with alternating sign. For $n \ge 2$ divide by $F_n F_{n-1}$: the ratios $F_{n+1}/F_n$ and $F_n/F_{n-1}$ differ by exactly $(-1)^n/(F_n F_{n-1})$, so successive ratios jump back and forth by amounts that shrink fast, and that is why they close in on a limit from both sides. The identity has an immediate consequence: $F_n$ and $F_{n+1}$ have no common factor greater than $1$, because a common divisor divides $(-1)^n$. Kepler noticed the identity in 1608 and Cassini published it in 1680. For $n = 5$, $F_6 F_4 - F_5^2 = 8 \cdot 3 - 25 = -1 = (-1)^5$, and for $n = 10$, $F_{11} F_9 - F_{10}^2 = 89 \cdot 34 - 55^2 = 3026 - 3025 = 1 = (-1)^{10}$. For $n = 1, \ldots, 8$ the differences are $-1, 1, -1, 1, -1, 1, -1, 1$.

The idea of the proof is that the quantity $D_n = F_{n+1} F_{n-1} - F_n^2$ changes sign and keeps its size when $n$ increases by one.

*Proof by induction on $n$.* For $n = 1$, $F_2 F_0 - F_1^2 = 0 - 1 = -1 = (-1)^1$. Suppose that the identity holds for some $n \ge 1$ and write $D_n = F_{n+1} F_{n-1} - F_n^2$. Replace $F_{n+2}$ by $F_{n+1} + F_n$ in $D_{n+1}$:

$$D_{n+1} = F_{n+2} F_n - F_{n+1}^2 = (F_{n+1} + F_n) F_n - F_{n+1}^2 = F_{n+1}(F_n - F_{n+1}) + F_n^2.$$

Since $F_n - F_{n+1} = -F_{n-1}$, this equals $-F_{n+1}F_{n-1} + F_n^2 = -D_n$. By hypothesis $D_n = (-1)^n$, so $D_{n+1} = (-1)^{n+1}$. $\square$

*Proof of the consequence.* Let $d$ be a positive common divisor of $F_n$ and $F_{n+1}$. It divides $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$, so $d = 1$. $\square$

A matrix gives a second view, in which Cassini's identity is a statement about a determinant.

**Theorem C1.1.2.8.5 (the matrix form, TAOCP eq. 1.2.8(5)).** For each integer $n \ge 1$,

$$\begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n.$$

Node: TASB15C6AK · Lean: not yet stated

Multiplying the column $(F_{n+1}, F_n)^T$ by the matrix $A$ with rows $(1, 1)$ and $(1, 0)$ gives $(F_{n+1} + F_n, F_{n+1})^T = (F_{n+2}, F_{n+1})^T$, so $A$ is a machine that produces the next pair of Fibonacci numbers and $A^n$ produces the $n$-th. The determinant of $A$ is $-1$, so that of the power is $(-1)^n$, which is Cassini's identity, and the rule $A^{m+n} = A^m A^n$ gives the addition formula, eq. 1.2.8(6). It also gives a fast way to compute $F_n$ with about $\lg n$ matrix multiplications, by repeated squaring. For $n = 7$ the matrix is $\begin{pmatrix} 21 & 13 \\ 13 & 8 \end{pmatrix}$, with $F_8 = 21$, $F_7 = 13$ and $F_6 = 8$, and its determinant is $21 \cdot 8 - 13^2 = 168 - 169 = -1 = (-1)^7$.

*Proof by induction on $n$.* For $n = 1$ the matrix $\begin{pmatrix} F_2 & F_1 \\ F_1 & F_0 \end{pmatrix}$ is $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix} = A$. Suppose that $A^n$ has the form of the theorem. Then

$$A^{n+1} = A^n A = \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} F_{n+1} + F_n & F_{n+1} \\ F_n + F_{n-1} & F_n \end{pmatrix} = \begin{pmatrix} F_{n+2} & F_{n+1} \\ F_{n+1} & F_n \end{pmatrix},$$

by the rule of the sequence. $\square$

*Second proof of eq. 1.2.8(4).* The determinant of a product of square matrices is the product of the determinants, so $\det A^n = (\det A)^n = (-1)^n$. The determinant of the matrix of the theorem is $F_{n+1}F_{n-1} - F_n^2$. $\square$

The multiplication rule for powers of $A$ yields the formula that splits a Fibonacci number of large index into two of smaller index.

**Theorem C1.1.2.8.6 (the addition formula, TAOCP eq. 1.2.8(6)).** For each integer $m \ge 1$ and each integer $n \ge 0$,

$$F_{n+m} = F_m F_{n+1} + F_{m-1} F_n.$$

Node: TAV7KXZ6R3 · Lean: not yet stated

A Fibonacci number with a large index is a combination of two with smaller indices, and the coefficients are Fibonacci numbers again, much as in the addition formula for the sine. The first cases are $F_{n+3} = 2F_{n+1} + F_n$ and $F_{n+4} = 3F_{n+1} + 2F_n$. An induction on $k$ with $m = kn$ gives $F_n \mid F_{kn}$: for example $F_3 = 2$ divides $F_6 = 8$ and $F_9 = 34$, $F_4 = 3$ divides $F_8 = 21$ and $F_{12} = 144$, and $F_5 = 5$ divides $F_{10} = 55$ and $F_{15} = 610$. This is the start of the theory of divisibility of the sequence. With $n = 5$ and $m = 7$, $F_{12} = F_7 F_6 + F_6 F_5 = 13 \cdot 8 + 8 \cdot 5 = 104 + 40 = 144$. With $m = 3$ the formula reads $F_{n+3} = F_3 F_{n+1} + F_2 F_n = 2F_{n+1} + F_n$, and for $n = 6$ this is $2 \cdot 13 + 8 = 34 = F_9$.

The induction runs on $m$ and needs two earlier cases at each step, as the recursion itself does.

*Proof by induction on $m$.* Fix $n \ge 0$. For $m = 1$ the formula is $F_{n+1} = F_1 F_{n+1} + F_0 F_n = F_{n+1}$. For $m = 2$ it is $F_{n+2} = F_2 F_{n+1} + F_1 F_n = F_{n+1} + F_n$, which is the rule of the sequence. Let $m \ge 2$ and suppose that the formula holds for $m$ and for $m - 1$. Add the two instances:

$$F_{n+m+1} = F_{n+m} + F_{n+m-1} = (F_m + F_{m-1}) F_{n+1} + (F_{m-1} + F_{m-2}) F_n = F_{m+1} F_{n+1} + F_m F_n.$$

This is the formula for $m + 1$. $\square$

*Second proof, by the matrix.* For $n \ge 1$ and $m \ge 1$, the entry at the top right of $A^{m+n} = A^m A^n$ is $F_{m+n} = F_{m+1} F_n + F_m F_{n-1}$, the top row of $A^m$ times the right column of $A^n$. Exchange the names $m$ and $n$ to get the formula of the theorem. For $n = 0$ the formula is trivial. $\square$

The divisibility $F_n \mid F_{kn}$ suggests that the divisibility of Fibonacci numbers mirrors that of their indices, and it does so exactly.

**Theorem C1.1.2.8.7 (the gcd of two Fibonacci numbers, TAOCP eq. 1.2.8(7)).** For all integers $m, n \ge 0$,

$$\gcd(F_m, F_n) = F_{\gcd(m, n)}.$$

Node: TATXFT35X5 · Lean: not yet stated

The greatest common divisor of two Fibonacci numbers is a Fibonacci number whose index is the gcd of the indices. For coprime indices, $F_m$ and $F_n$ have no common factor, as in $\gcd(F_8, F_9) = \gcd(21, 34) = 1 = F_1$. Two more cases: $\gcd(F_{12}, F_{18}) = \gcd(144, 2584) = 8 = F_6$ with $\gcd(12, 18) = 6$, and $\gcd(F_{15}, F_{20}) = \gcd(610, 6765) = 5 = F_5$. The theorem also settles when $F_m$ divides $F_n$. If $m \mid n$ then $F_m \mid F_n$ by the addition formula, and for $m \ge 3$ the converse is true: $F_m \mid F_n$ gives $F_m = \gcd(F_m, F_n) = F_g$ with $g = \gcd(m, n) \le m$, and if $g < m$ then $F_g \le F_{m-1} < F_m$, which is impossible, so $g = m$ and $m \mid n$. The condition $m \ge 3$ is needed, since $F_2 = 1$ divides every $F_n$. Rather than attack the greatest common divisor directly, it pays to prove more: Theorem 1.2.8A below describes every common divisor, and the equation is its last sentence.

*Proof.* See the proof of Theorem 1.2.8A below; the equation is its last sentence. $\square$

The stronger statement follows Euclid's algorithm step by step, and it needs two lemmas that say what one step does to the common divisors.

**Theorem C1.1.2.8.8 (Lucas, TAOCP Theorem 1.2.8A).** Let $m, n \ge 0$ and $g = \gcd(m, n)$. A positive integer $d$ divides both $F_m$ and $F_n$ if and only if $d$ divides $F_g$. In particular $\gcd(F_m, F_n) = F_g$.

Node: TA1TWRTPFK · Lean: not yet stated

This is a statement about all common divisors. The two lemmas below, eq. 1.2.8(8) and (9), say that the common divisors of $(F_m, F_n)$ do not change when $m$ is replaced by $m + n$ or by $m \bmod n$. Euclid's algorithm on $(m, n)$ ends with the pair $(g, 0)$, and the common divisors of $(F_g, F_0) = (F_g, 0)$ are the divisors of $F_g$. The theorem is due to Édouard Lucas (1876). Take $m = 12$ and $n = 18$. The common divisors of $144$ and $2584$ are $1, 2, 4, 8$, the divisors of $F_6 = 8$. Euclid's algorithm on the indices goes $(12, 18) \to (18, 12) \to (12, 6) \to (6, 0)$, and the pairs of Fibonacci numbers are $(144, 2584)$, then $(2584, 144)$, then $(144, 8)$, then $(8, 0)$. The pair $(144, 8)$ has the common divisors $1, 2, 4, 8$ again, as every pair on the way must.

*Proof.* For a pair $(m, n)$ of nonnegative integers let $D(m, n)$ be the set of positive integers that divide both $F_m$ and $F_n$. By eq. 1.2.8(9), if $n \ge 1$ then $D(m, n) = D(m \bmod n, n)$. The claim is $D(m, n) = D(\gcd(m, n), 0)$, and it is proved by strong induction on $n$, the smaller of the pair after one step. If $n = 0$ then $\gcd(m, 0) = m$ and the claim is trivial. If $n \ge 1$ then $D(m, n) = D(n, m \bmod n)$ by the lemma and the symmetry of $D$, and $\gcd(m, n) = \gcd(n, m \bmod n)$ by the lemma of Algorithm 1.1E. Since $m \bmod n < n$, the hypothesis gives $D(n, m \bmod n) = D(\gcd(n, m \bmod n), 0)$, and so $D(m, n) = D(g, 0)$.

Now $D(g, 0)$ is the set of positive divisors of $F_g$, since every integer divides $F_0 = 0$. This is the first statement. For the second, $F_g$ is one of the common divisors. If $g \ge 1$ then $F_g \ge 1$, and every positive divisor of $F_g$ is at most $F_g$, so the greatest common divisor is $F_g$. If $g = 0$ then $m = n = 0$ and $\gcd(0, 0) = 0 = F_0$. $\square$

The first lemma needs the addition formula for one direction and Cassini's identity for the other.

**Lemma C1.1.2.8.9 (the first step of Theorem 1.2.8A, TAOCP eq. 1.2.8(8)).** For all integers $m, n \ge 0$ and each positive integer $d$,

$$d \mid F_m \text{ and } d \mid F_n \iff d \mid F_{m+n} \text{ and } d \mid F_n.$$

Node: TAKVSF4GGN · Lean: not yet stated

Adding $n$ to $m$ does not change the common divisors with $F_n$. From left to right this follows from the addition formula: if $d$ divides $F_m$ and $F_n$, it divides $F_{m+n}$. From right to left the addition formula shows that a common divisor of $F_{m+n}$ and $F_n$ divides $F_m F_{n+1}$; it divides $F_n$, so it has no factor in common with $F_{n+1}$ by Cassini's identity, and therefore it divides $F_m$. For $n = 6$ and $m = 4$, $F_n = 8$, $F_m = 3$ and $F_{m+n} = F_{10} = 55$, and the pairs $(3, 8)$ and $(55, 8)$ both have only $1$ as a common divisor. For $m = 3$ and $n = 6$, $F_3 = 2$, $F_6 = 8$ and $F_9 = 34$, and the pairs $(2, 8)$ and $(34, 8)$ both have the common divisors $1, 2$, so the lemma holds when the common divisor is not trivial as well.

*Proof.* If $m = 0$ then $F_m = 0$ and both sides say "$d \mid F_n$". Let $m \ge 1$. By the addition formula with $m$ and $n$,

$$F_{m+n} = F_m F_{n+1} + F_{m-1} F_n.$$

($\Rightarrow$) If $d \mid F_m$ and $d \mid F_n$, then $d$ divides each of the two products on the right, so $d \mid F_{m+n}$. ($\Leftarrow$) Let $d \mid F_{m+n}$ and $d \mid F_n$. Then $d$ divides $F_{m+n} - F_{m-1}F_n = F_m F_{n+1}$. By Cassini's identity $\gcd(F_n, F_{n+1}) = 1$, and since $d \mid F_n$, $\gcd(d, F_{n+1})$ divides $\gcd(F_n, F_{n+1}) = 1$. A number that divides a product and has no factor in common with one of the factors divides the other factor, so $d \mid F_m$. $\square$

Euclid's algorithm subtracts $n$ from $m$ many times in a row, and the second lemma takes all these steps at once.

**Lemma C1.1.2.8.10 (the second step of Theorem 1.2.8A, TAOCP eq. 1.2.8(9)).** For integers $m \ge 0$ and $n \ge 1$ and each positive integer $d$,

$$d \mid F_m \text{ and } d \mid F_n \iff d \mid F_{m \bmod n} \text{ and } d \mid F_n.$$

Node: TA1FRXMQ74 · Lean: not yet stated

Write $m = kn + r$ with $r = m \bmod n$. The first lemma says that the common divisors with $F_n$ are the same for the indices $r$, $r + n$, $r + 2n$, and so on up to $r + kn = m$, so the remainder can be used as Euclid's algorithm uses it. For $m = 17$ and $n = 5$, $r = 2$, and $F_{17} = 1597$, $F_5 = 5$, $F_2 = 1$: the pairs $(1597, 5)$ and $(1, 5)$ both have only $1$ as a common divisor. For $m = 20$ and $n = 5$, $r = 0$ and the pair $(F_{20}, F_5) = (6765, 5)$ has the common divisors $1, 5$, exactly as $(F_0, F_5) = (0, 5)$ does. The second case is the edge case in which the remainder is $0$ and the pair ends in $F_0$.

*Proof.* For an integer $j \ge 0$ let $P(j)$ be the statement "$d \mid F_j$ and $d \mid F_n$". The first lemma, with $m$ replaced by $j$, says that $P(j) \iff P(j + n)$. By induction on $k$, $P(r) \iff P(r + kn)$ for each $k \ge 0$, and with $m = r + kn$ this is the claim. $\square$

The second half of the section turns from divisibility to the closed form. The tool is the generating function, which holds the sequence in one object.

**Definition C1.1.2.8.11 (the generating function of the Fibonacci numbers, TAOCP eq. 1.2.8(10)).** The generating function of the Fibonacci numbers is the formal power series

$$G(z) = F_0 + F_1 z + F_2 z^2 + F_3 z^3 + \cdots = z + z^2 + 2z^3 + 3z^4 + 5z^5 + \cdots$$

Node: TAJ026XQAQ · Lean: not yet stated

The coefficient of $z^n$ is the $n$-th term, so algebra on the function is algebra on the sequence. A formal power series is an infinite sum that is never evaluated: two are equal when they have the same coefficients, and they are added and multiplied by the rules for polynomials. In this setting the question whether $G(z)$ exists has the answer yes at once. For real or complex $z$ the series also converges when $|z| < 1/\phi = 0.618\ldots$, because $F_n \le \phi^{n-1}$ (eq. 1.2.1(3)) and a geometric series with ratio $\phi |z| < 1$ converges. At $z = \frac13$ the terms of $\sum F_n 3^{-n}$ shrink like $(\phi/3)^n$, and the first 80 of them already agree with $0.6$ to 21 decimal places; the closed form of the next theorem gives $\frac13 / (1 - \frac13 - \frac19) = \frac13 \cdot \frac95 = \frac35$, as it should.

*Proof.* The statement is a definition, so there is nothing to prove except that the series makes sense, and for that it is enough that the coefficients $F_n$ are integers, which holds by the definition of the sequence. $\square$

The recursion now shows its worth: written as an equation for $G$, it can be solved.

**Theorem C1.1.2.8.12 (the closed form of the generating function, TAOCP eq. 1.2.8(11)).** The generating function satisfies

$$G(z) = \frac{z}{1 - z - z^2}.$$

Node: TAG6CC9W9B · Lean: not yet stated

The quotient is a rational function, so the whole sequence $F_0, F_1, F_2, \ldots$ is described by one fraction with a quadratic denominator. The denominator $1 - z - z^2$ is the rule $F_{n+2} - F_{n+1} - F_n = 0$ written as a polynomial, and the numerator $z$ comes from the starting values. Every sequence with a linear recursion with constant coefficients has a generating function of this form, a polynomial divided by a polynomial, which is the general method of Section 1.2.9 and goes back to de Moivre (1722). To see the closed form at work, expand $z/(1 - z - z^2) = z(1 + (z + z^2) + (z + z^2)^2 + \cdots)$ and collect the terms with $z^1$ to $z^5$: they are $z$, then $z \cdot z = z^2$, then $z(z^2 + z^2) = 2z^3$, then $z(z^3 + 2z^3) = 3z^4$, then $5z^5$, which are $F_1, \ldots, F_5$.

*Proof.* Multiply $G(z)$ by $1 - z - z^2$ in the ring of formal power series. The coefficient of $z^n$ in the product is $F_n - F_{n-1} - F_{n-2}$, where terms with a negative index are $0$. For $n = 0$ it is $F_0 = 0$, for $n = 1$ it is $F_1 - F_0 = 1$, and for $n \ge 2$ it is $F_n - F_{n-1} - F_{n-2} = 0$. So $(1 - z - z^2)G(z) = z$. The polynomial $1 - z - z^2$ has constant term $1$, so it has an inverse in the ring of formal power series, and $G(z) = z/(1 - z - z^2)$. $\square$

To read off the coefficients, the denominator has to be factored.

**Theorem C1.1.2.8.13 (the partial fractions of the generating function, TAOCP eq. 1.2.8(12)).** With $\hat\phi = (1 - \sqrt5)/2$,

$$G(z) = \frac1{\sqrt5} \Bigl( \frac1{1 - \phi z} - \frac1{1 - \hat\phi z} \Bigr).$$

Node: TANX9HQRXX · Lean: not yet stated

The denominator of $G$ is a product of two factors with one root each, which is why a partial fraction decomposition exists. The two fractions on the right are geometric series, and a geometric series has a power of a fixed number as its coefficient, so this form leads to the closed form of $F_n$. TAOCP leaves the decomposition to a short calculation, and the calculation is the check below, which needs only $\phi + \hat\phi = 1$ and $\phi \hat\phi = -1$, proved in the next definition. At $z = \frac13$, $\frac1{1 - \phi/3} = 2.1708$ and $\frac1{1 - \hat\phi/3} = 0.8292$ to four digits, the difference is $1.3416$, and $1.3416/\sqrt5 = 0.6 = \frac35$, the value of the closed form at $z = \frac13$.

*Proof.* The product of the two denominators is $(1 - \phi z)(1 - \hat\phi z) = 1 - (\phi + \hat\phi) z + \phi\hat\phi z^2 = 1 - z - z^2$, by the next definition. Put the two fractions over this common denominator:

$$\frac1{1 - \phi z} - \frac1{1 - \hat\phi z} = \frac{(1 - \hat\phi z) - (1 - \phi z)}{(1 - \phi z)(1 - \hat\phi z)} = \frac{(\phi - \hat\phi) z}{1 - z - z^2}.$$

Since $\phi - \hat\phi = \sqrt5$, the factor $1/\sqrt5$ cancels it, and the result is $z/(1 - z - z^2) = G(z)$. $\square$

The decomposition uses the second root of $x^2 = x + 1$, whose properties are needed in turn.

**Definition C1.1.2.8.14 (the conjugate of the golden ratio, TAOCP eq. 1.2.8(13)).** The conjugate of $\phi$ is the number

$$\hat\phi = 1 - \phi = \frac{1 - \sqrt5}{2} = -0.6180339887\ldots$$

Node: TAQ5FQ0YDD · Lean: not yet stated

The number $\hat\phi$ is the other root of $x^2 = x + 1$. The two roots satisfy $\phi + \hat\phi = 1$ and $\phi\hat\phi = -1$, as the sum and the product of the roots of $x^2 - x - 1$, so $\hat\phi = -1/\phi$ and $|\hat\phi| < 1$. The last fact is why $\hat\phi^n$ is small for large $n$. Numerically, with $\phi = 1.6180340$, $\hat\phi = -0.6180340$, $\phi + \hat\phi = 1$ and $\phi\hat\phi = -1.0000000$. The powers $\hat\phi^2 = 0.3819660$, $\hat\phi^3 = -0.2360680$ and $\hat\phi^4 = 0.1458980$ shrink quickly, and $\hat\phi^2 = 0.3819660 = \hat\phi + 1$ confirms the equation.

*Proof of the sum and the product.* $\phi + \hat\phi = (1 + \sqrt5 + 1 - \sqrt5)/2 = 1$ and $\phi\hat\phi = (1 - 5)/4 = -1$. For the equation, $\hat\phi^2 = \hat\phi \cdot \hat\phi = \hat\phi (1 - \phi) = \hat\phi - \hat\phi\phi = \hat\phi + 1$. $\square$

Now the geometric series can be expanded, and the closed form of the sequence follows.

**Theorem C1.1.2.8.15 (Binet's formula, TAOCP eq. 1.2.8(14)).** For each integer $n \ge 0$,

$$F_n = \frac{1}{\sqrt5} (\phi^n - \hat\phi^n).$$

Node: TA1S39F0N4 · Lean: not yet stated

The Fibonacci numbers are an explicit expression in two powers: the numbers inside are irrational, but their difference is an integer. Daniel Bernoulli found the formula in 1728, and Abraham de Moivre (1722) solved general linear recurrences the same way. For $n = 10$, $\phi^{10} = 122.99187$ and $\hat\phi^{10} = 0.00813$, so the difference is $122.98374$ and $122.98374/\sqrt5 = 55.00000 = F_{10}$. For $n = 5$, $\phi^5 = 11.09017$ and $\hat\phi^5 = -0.09017$, and $(11.09017 + 0.09017)/2.23607 = 5.00000$.

*Proof from the generating function.* By eq. 1.2.8(12), $G(z)$ is the difference of two geometric series. The series $1/(1 - \phi z)$ is $\sum \phi^n z^n$, as multiplication by $1 - \phi z$ confirms, and the same holds for $\hat\phi$. So $G(z) = \frac1{\sqrt5}\sum_n (\phi^n - \hat\phi^n) z^n$. Two formal series are equal exactly when their coefficients are equal, and by the definition of $G$ the coefficient of $z^n$ is $F_n$. $\square$

*Second proof, by induction.* This proof does not use the generating function, so it checks the derivation. The formula holds for $n = 0$, since $(1 - 1)/\sqrt5 = 0$, and for $n = 1$, since $(\phi - \hat\phi)/\sqrt5 = 1$. Let $n \ge 0$ and suppose that it holds for $n$ and $n + 1$. Both $\phi$ and $\hat\phi$ satisfy $x^2 = x + 1$, so $x^{n+2} = x^{n+1} + x^n$ for $x = \phi$ and for $x = \hat\phi$. Subtracting the two equations and dividing by $\sqrt5$ shows that the sequence of the right sides satisfies the rule of the Fibonacci numbers, so it equals $F_{n+2}$. $\square$

The second power is small, which gives a way to compute $F_n$ by rounding.

**Theorem C1.1.2.8.16 (the nearest integer, TAOCP eq. 1.2.8(15)).** For each integer $n \ge 0$, $F_n$ is the integer nearest to $\phi^n/\sqrt5$. More exactly, $\phi^n/\sqrt5 - F_n = \hat\phi^n/\sqrt5$, which has absolute value less than $\frac12$, and the sign $(-1)^n$.

Node: TAQBM3B4M9 · Lean: not yet stated

Since $|\hat\phi| < 1$, the quantity $|\hat\phi^n/\sqrt5|$ is at most $1/\sqrt5 = 0.447$ and tends to $0$, so a computer can find $F_n$ with one power and a rounding. The error has the size $\phi^{-n}/\sqrt5$; for $n = 30$, $\phi^{30}/\sqrt5$ differs from $F_{30}$ by only $2.4 \times 10^{-7}$. The sign shows that $\phi^n/\sqrt5$ lies above $F_n$ for even $n$ and below it for odd $n$ (exercise 1.2.8-10). The table shows both effects.

| $n$ | $F_n$ | $\phi^n/\sqrt5$ | $\hat\phi^n/\sqrt5$ |
|---|---|---|---|
| 0 | 0 | 0.4472136 | 0.4472136 |
| 1 | 1 | 0.7236068 | $-0.2763932$ |
| 2 | 1 | 1.1708204 | 0.1708204 |
| 5 | 5 | 4.9596748 | $-0.0403252$ |
| 10 | 55 | 55.0036361 | 0.0036361 |
| 11 | 89 | 88.9977528 | $-0.0022472$ |
| 20 | 6765 | 6765.0000296 | 0.0000296 |

The row $n = 0$ is the extreme case: the rounding still gives $0$, because $0.447 < \frac12$.

*Proof.* By Binet's formula, $\phi^n/\sqrt5 - F_n = \hat\phi^n/\sqrt5$. For $n \ge 0$ the bound $0 < |\hat\phi|^n \le 1$ holds, so $|\hat\phi^n/\sqrt5| \le 1/\sqrt5 < \frac12$, since $\sqrt5 > 2$. An integer that differs from a real number $x$ by less than $\frac12$ is the integer nearest to $x$. The sign of $\hat\phi^n$ is $(-1)^n$, since $\hat\phi < 0$. $\square$

The last two results use the generating function for something a recursion alone does not give, a sum of products. The first step squares the partial fractions.

**Theorem C1.1.2.8.17 (the square of the generating function, TAOCP eq. 1.2.8(16)).** In the ring of formal power series,

$$G(z)^2 = \frac15 \Bigl( \frac1{(1 - \phi z)^2} + \frac1{(1 - \hat\phi z)^2} - \frac2{1 - z - z^2} \Bigr).$$

Node: TAXSMB21MZ · Lean: not yet stated

The square of a difference has the two squares and a cross term, and the cross term here contains the product of the two fractions, which is $1/(1 - z - z^2)$. Each of the three terms on the right has a simple series, so the coefficients of $G(z)^2$ can be read off: a product of two sequences in the sense of convolution, explained in Section 1.2.9, has become a sum of three simple sequences. At $z = \frac13$, $G(z)^2 = 0.36$. On the right, $\frac1{(1 - \phi/3)^2} = 4.7125$, $\frac1{(1 - \hat\phi/3)^2} = 0.6875$ and $\frac2{1 - z - z^2} = 3.6$, so $4.7125 + 0.6875 - 3.6 = 1.8000$ and $\frac15 \cdot 1.8 = 0.36$.

*Proof.* Square the partial fractions of eq. 1.2.8(12): with $a = 1/(1 - \phi z)$ and $b = 1/(1 - \hat\phi z)$, $G^2 = \frac15 (a - b)^2 = \frac15 (a^2 + b^2 - 2ab)$. The product is $ab = 1/((1 - \phi z)(1 - \hat\phi z)) = 1/(1 - z - z^2)$, as in the proof of the partial fractions. $\square$

To state the coefficients in terms of Fibonacci numbers, one more fact is needed, about the powers of $\phi$.

**Lemma C1.1.2.8.18 (a power of $\phi$ in the basis $\phi$, $1$).** For each integer $n \ge 1$, $\phi^n = F_n \phi + F_{n-1}$, and the same holds for $\hat\phi$. Consequently $\phi^n + \hat\phi^n = F_n + 2F_{n-1}$.

Node: none · Lean: not yet stated

Each power of $\phi$ is a combination of $\phi$ and $1$ with integer coefficients, and the coefficients are Fibonacci numbers (exercise 1.2.8-11). The lemma puts the sum $\phi^n + \hat\phi^n$, which appears when eq. 1.2.8(16) is used, into the form of Fibonacci numbers. For $n = 4$, $\phi^4 = 3\phi + 2 = 6.8541$ and $F_4 \phi + F_3 = 3 \cdot 1.6180340 + 2 = 6.8541020$, and $\phi^4 + \hat\phi^4 = 6.8541020 + 0.1458980 = 7 = F_4 + 2F_3 = 3 + 4$.

*Proof.* For $n = 1$, $\phi = F_1 \phi + F_0$. Let $n \ge 1$ and suppose that $\phi^n = F_n\phi + F_{n-1}$. Multiply by $\phi$ and use $\phi^2 = \phi + 1$: $\phi^{n+1} = F_n(\phi + 1) + F_{n-1}\phi = (F_n + F_{n-1})\phi + F_n = F_{n+1}\phi + F_n$. The proof for $\hat\phi$ is the same, since $\hat\phi^2 = \hat\phi + 1$. Add the two equations and use $\phi + \hat\phi = 1$: $\phi^n + \hat\phi^n = F_n \cdot 1 + 2F_{n-1}$. $\square$

With the square of $G$ and the lemma, the coefficient of $z^n$ in $G^2$ can be computed, and it is a sum of products.

**Theorem C1.1.2.8.19 (the convolution of the Fibonacci numbers, TAOCP eq. 1.2.8(17)).** For each integer $n \ge 1$,

$$\sum_{k=0}^{n} F_k F_{n-k} = \frac15 \bigl( (n+1)(\phi^n + \hat\phi^n) - 2F_{n+1} \bigr) = \frac15 (n+1)(F_n + 2F_{n-1}) - \frac25 F_{n+1} = \frac15 (n-1) F_n + \frac25 n F_{n-1}.$$

Node: TAF9PG9N45 · Lean: not yet stated

The sum of the products $F_k F_{n-k}$ is a convolution, and the coefficient of $z^n$ in $G(z)^2$ is exactly this sum. The closed form is not a Fibonacci number but a combination of two Fibonacci numbers with coefficients that are linear in $n$. The factor $n$ comes from the series of $1/(1 - \phi z)^2$, which is the first example of the rule that a repeated root of the denominator brings a factor of $n$. For $n = 6$ the sum is $F_0F_6 + F_1F_5 + F_2F_4 + F_3F_3 + F_4F_2 + F_5F_1 + F_6F_0 = 0 + 5 + 3 + 4 + 3 + 5 + 0 = 20$, and the last form gives $\frac15(5 \cdot 8 + 12 \cdot 5) = \frac15(40 + 60) = 20$. The sums for $n = 1, \ldots, 8$ are $0, 1, 2, 5, 10, 20, 38, 71$.

The proof reads the coefficient of $z^n$ from each of the three terms of the square, and the lemma turns the result into Fibonacci numbers.

*Proof.* By the product rule for series (Section 1.2.9), the coefficient of $z^n$ in $G(z)^2$ is the convolution $\sum_{k=0}^n F_kF_{n-k}$. Read the same coefficient from eq. 1.2.8(16). The series $1/(1 - \phi z)^2$ is the square of $\sum \phi^n z^n$, so its coefficient of $z^n$ is $\sum_{k=0}^n \phi^k\phi^{n-k} = (n+1)\phi^n$, and the same holds for $\hat\phi$. The coefficient of $z^n$ in $1/(1 - z - z^2)$ is $F_{n+1}$, since $z/(1 - z - z^2) = G(z)$ and the shift by one place moves the coefficient. Hence the coefficient of $z^n$ in $G^2$ is $\frac15((n+1)\phi^n + (n+1)\hat\phi^n - 2F_{n+1})$. By the lemma, $\phi^n + \hat\phi^n = F_n + 2F_{n-1}$ for $n \ge 1$, which gives the second form. For the third form use $F_{n+1} = F_n + F_{n-1}$:

$$(n+1)(F_n + 2F_{n-1}) - 2(F_n + F_{n-1}) = (n-1) F_n + 2n F_{n-1}.$$

Divide by $5$. $\square$

### Algorithms and programs

Section 1.2.8 has no algorithm and no program, but it leans on Algorithm 1.1E twice. The proof of Lucas's theorem follows Euclid's algorithm on the indices, and the history of the section records a bound of E. Leger (1837) on the work of that algorithm: for inputs $m, n \le F_k$, the division step of Algorithm 1.1E is done no more than $k - 1$ times. The full statement and its proof are Theorem 4.5.3F of the book. The matrix of eq. 1.2.8(5) gives a fast way to compute $F_n$ by repeated squaring, which is a use of the theorem and not an algorithm of the book.

### The exercises

Begin with exercises 1.2.8-1, 4 and 5, to get used to the numbers, and then 1.2.8-2, which puts the rounding formula of eq. 1.2.8(15) to work on $F_{1000}$. Exercises 1.2.8-6, 7 and 8 are about the matrix form, composite indices and the extension to negative indices; 1.2.8-9 asks which identities of the section survive with negative indices, and 1.2.8-17 is the general form of Cassini's identity in that setting. Exercises 1.2.8-11, 12, 13 and 20 use the lemma $\phi^n = F_n\phi + F_{n-1}$ or the generating function, so they train the method of the section, and 1.2.8-14 and 15 apply the same method with an extra term in the recursion. Exercises 1.2.8-16, 22, 23 and 25 connect the numbers with binomial coefficients. Exercises 1.2.8-26 and 27 give the behaviour of $F_p$ modulo a prime $p$, and 1.2.8-32 is the remainder of one Fibonacci number by another. Exercises 1.2.8-34, 35, 41 and 42 are about the Fibonacci number system and the phi number system, and they are best done together. Exercise 1.2.8-30, rated 38, is the hardest of the section and needs the Fibonomial coefficients of 1.2.8-29. Exercises 1.2.8-37 and 38 are the game of chips of Gaskell and Whinihan, whose key is the Fibonacci number system of exercise 34. Exercises 1.2.8-3 and 38 ask for programs.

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

### Lean

No theorem of this section is stated in Lean yet; the Lean side has only the extension of the Fibonacci numbers to all integer indices, with the rule $F_{-n} = (-1)^{n+1}F_n$, and a notation for generating functions as formal power series. The statements that will be written can rest on Mathlib, which already has the sequence on the natural numbers and on the integers, the golden ratio and its conjugate with the equation $x^2 = x + 1$, Binet's formula, Cassini's identity, the addition formula, coprimality of consecutive terms, and $\gcd(F_m, F_n) = F_{\gcd(m,n)}$. It has no statement of the matrix form or of the generating function $z/(1 - z - z^2)$, and these have to be stated in its libraries for matrices and power series; the nearest-integer result is a statement about rounding combined with Binet's formula. One choice of fidelity matters for Theorem 1.2.8A. The book's form, that for each $d$ the statement "$d$ divides both $F_m$ and $F_n$" is equivalent to "$d$ divides $F_{\gcd(m,n)}$", is about all common divisors and so is stronger than the equation for the gcd that Mathlib has, and a Lean statement should keep the stronger form.

### Notes and history

The sequence is older than Leonardo of Pisa. Indian writers on poetic meter knew it first: a meter of total length $n$ made of short syllables (one beat) and long syllables (two beats) can be built in $F_{n+1}$ ways, and Gopala (before 1135) and Hemacandra (about 1150) list these counts. Johannes Kepler wrote about the numbers in 1611 and noticed that the ratios of neighbours tend to a limit. The limit $\phi$ of the ratios $F_{n+1}/F_n$ was already known to Simon Jacob (died 1564), a German teacher of arithmetic.

The name "Fibonacci numbers" is due to Édouard Lucas, who found the great theorems of the sequence in the 1870s, including Theorem 1.2.8A (1876) and the proof that $2^{127} - 1$ is prime (1876), which used the related sequence $L_n = \phi^n + \hat\phi^n$. Binet's name is attached to eq. 1.2.8(14), but the formula was known to Daniel Bernoulli and Leonhard Euler about a century before Jacques Binet (1843). The method by generating functions goes back to Abraham de Moivre. Cassini's identity was found by Johannes Kepler before J. D. Cassini published it in 1680. The golden ratio has a long literature: Euclid has the extreme and mean ratio in the Elements, and H. S. M. Coxeter gives a survey. The identity of exercise 1.2.8-41 is from Yuri Matiyasevich (1990).

The bound of E. Leger (1837) on the steps of Euclid's algorithm was the first application of the sequence to an algorithm, and Theorem 4.5.3F gives it in full. Later chapters use the numbers for Fibonacci search (Section 6.2.1), for merge sorting with polyphase merging (Section 5.4.2) and for the Fibonacci heaps of the literature. They also come up in the exercises on the Zeckendorf representation (exercise 1.2.8-34), which writes each positive integer as a sum of non-adjacent Fibonacci numbers in exactly one way.
