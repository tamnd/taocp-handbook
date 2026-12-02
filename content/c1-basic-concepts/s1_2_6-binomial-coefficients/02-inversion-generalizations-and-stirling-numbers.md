---
title: Inversion, generalizations and Stirling numbers
follows: "1.2.6"
nodes: [TATGXMVC19, TA3X6XPRCT, TA6WYX552Z, TARZSHY1GN, TA1K1VBZZA, TA0Z00TTE3, TAWB5TM9W8, TAH8VPQ8EZ, TATAWVWG6A, TA79DJC3AM, TAEWGC3KRA, TAB75G84QN, TA2EH1FR0F, TAM0WWAGGJ, TA8J6AGPPG, TAW9C17PC7, TAT1JHV93G, TAZZEGMXBK, TAZ34427QM, TAC9T6MG0Q, TACGT944TN, TAHMGM6CV1, TAQHYWMM64, TASJDZVAFP, TAQSW9YHMT, TADTW32S6W, TAPNCH8JNK, TA2CK985V6, TANT3EY8C6, TA7NQT3SKN]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.1, C1.1.2.3, C1.1.2.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Inversion, generalizations and Stirling numbers

### Overview

A sum of binomial coefficients can often be undone: if $b_n$ is built from the numbers $a_k$ by a sum with coefficients $\binom{n}{k}$, then the same kind of sum with alternating signs recovers $a_n$ from the $b_k$. The fifth model problem shows why this matters. It asks for numbers $a_m$ defined only implicitly, by an equation that involves all of them at once, and inversion produces them explicitly in two lines. Applied to a polynomial, the same vanishing sum says that the $r$th difference of a polynomial of degree $r$ is a constant, a fact that already did the decisive work in the first file. Not every natural sum yields to such methods: a partial sum of a row of Pascal's triangle has no closed form, and it is useful to know where that boundary lies. The coefficient also has relatives, the hypergeometric series, the $q$-nomial coefficient and the multinomial coefficient, each of which keeps one of its properties. The largest family of identities belongs to the Stirling numbers, which convert between the powers $x^n$ and the falling powers $x^{\underline n}$ as the binomial coefficients convert between $x^n$ and $(x+1)^n$. Their two triangles are inverse to each other, and their diagonals are polynomials, which gives them a real upper index and leads to a duality between the two kinds and, through the gamma function, to expansions of $z^r$ and $z^{\underline r}$ for real $r$. Most proofs need only the first file, the falling powers of Section 1.2.5 and induction. Three facts come from outside: an algorithm that decides when a sum has a closed form, the convergence of the series (59), and the asymptotic series for the logarithm of the gamma function.

### The ideas

Inversion rests on a sum that vanishes. Eq. (33) says that $\sum_k\binom{r}{k}\binom{k}{n}(-1)^{r-k}$ is $1$ for $n = r$ and $0$ otherwise. So when a quantity is given as $b_k = \sum_j\binom{k}{j}a_j$, multiplying by $\binom{r}{k}(-1)^{r-k}$ and summing over $k$ leaves $a_r$ and nothing else. The same argument, applied to the two kinds of Stirling numbers, shows that their triangles are inverse to one another.

The rule for polynomials has the same source. The polynomials $\binom{k}{0}, \binom{k}{1}, \ldots, \binom{k}{r}$ have degrees $0, 1, \ldots, r$, so every polynomial of degree at most $r$ in $k$ is a unique combination of them, and the coefficient on $\binom{k}{r}$ is $r!$ times the coefficient of $k^r$. The same is true of $1, x^{\underline 1}, x^{\underline 2}, \ldots$, and that is why the Stirling numbers are well defined.

A third idea is used again and again to pass from integers to all reals. A polynomial that vanishes at infinitely many integers is zero, so an identity proved for integer values of a parameter is an identity of polynomials. The step from a difference rule to a polynomial is always the same: if $p(r+1) - p(r) = q(r)$ for two polynomials and $p(0)$ is given, then $p$ is determined.

That step is how the Stirling numbers get a real upper index. A row of either triangle is not a polynomial in anything, but a diagonal is: with $k$ fixed, $\left[{n \atop n-k}\right]$ satisfies a difference rule in $n$ that the recurrence (46) supplies, and so it is a polynomial in $n$ of degree at most $2k$. Once both kinds are polynomials along their diagonals, the two difference rules can be compared, and they turn out to be the same rule read in opposite directions. That is the duality (58), and it is the reason why so many statements about one kind have a twin for the other.

### Definitions, results and proofs

The first block is the model problem in which the inversion method is born: a sequence defined by an equation that is easy to state and hard to solve directly.

**Example C1.1.2.6.31 (the numbers $a_m$ with $n! = \sum_k a_k n^{\underline k}$, TAOCP eq. 1.2.6(31)).** There is exactly one sequence $a_0, a_1, a_2, \ldots$ of rationals such that for every integer $n \ge 0$
$$n! = a_0 + a_1n + a_2n(n-1) + a_3n(n-1)(n-2) + \cdots,$$
and it is $a_m = \sum_{0 \le j \le m}(-1)^j/j!$.

Node: TATGXMVC19 · Lean: not yet stated

The sum on the right ends at $k = n$, because $n^{\underline k} = 0$ for $k > n$. So the equation for $n$ involves $a_0, \ldots, a_n$, and the coefficient of $a_n$ is $n^{\underline n} = n! \ne 0$. The system is triangular, so it has a unique solution, and the question is how to find it without guessing. The answer was stated without proof as eq. 1.2.5(11), and $m!\,a_m$ is the number of derangements of $m$ objects. The first values are $a_0, \ldots, a_5 = 1, 0, \frac12, \frac13, \frac38, \frac{11}{30}$, and for $n = 3$ the right side is $a_0 + 3a_1 + 6a_2 + 6a_3 = 1 + 0 + 3 + 2 = 6 = 3!$.

*Proof.* Existence and uniqueness follow from the triangular shape. Since $n^{\underline k} = k!\binom{n}{k}$, the equation reads $n! = \sum_k\binom{n}{k}k!a_k$, which is eq. (32). Multiply by $\binom{m}{n}(-1)^{m-n}$ and sum over $n$ from $0$ to $m$. The right side becomes $\sum_k k!a_k\sum_n\binom{m}{n}\binom{n}{k}(-1)^{m-n}$, and the inner sum is $\delta_{km}$ by (33). So $\sum_n n!\binom{m}{n}(-1)^{m-n} = m!a_m$. Divide by $m!$ and use $\binom{m}{n}n!/m! = 1/(m-n)!$: $a_m = \sum_{n=0}^{m}(-1)^{m-n}/(m-n)! = \sum_{j=0}^{m}(-1)^j/j!$. $\square$

The first step of the proof is worth stating on its own, since it is the rewriting that makes the inversion possible.

**Lemma C1.1.2.6.32 (the binomial form of Example 5, TAOCP eq. 1.2.6(32)).** For every integer $n \ge 0$,
$$n! = \sum_k\binom{n}{k}k!\,a_k.$$

Node: TA3X6XPRCT · Lean: not yet stated

This is eq. (31) with the falling power written as a binomial coefficient. In this form the unknown $b_k = k!a_k$ enters through a sum of the type of eq. (33), and that is the reason for the rewriting: the equation is an instance of the general relation $c_n = \sum_k\binom{n}{k}b_k$ between a sequence and its binomial transform, and (33) gives the inverse transform. The numbers $k!a_k$ are $1, 0, 1, 2, 9, 44$, the derangement numbers, and for $n = 4$ the identity reads $\binom40 \cdot 1 + \binom42 \cdot 1 + \binom43 \cdot 2 + \binom44 \cdot 9 = 1 + 6 + 8 + 9 = 24 = 4!$.

*Proof.* By eq. 1.2.5(2) and the definition (3), $n^{\underline k} = n(n-1)\cdots(n-k+1) = k!\binom{n}{k}$ for every integer $k \ge 0$. Put this in (31). $\square$

What remains is to prove that the transform really can be inverted, which is the content of the vanishing sum.

**Theorem C1.1.2.6.33 (the inversion sum, TAOCP eq. 1.2.6(33)).** For integers $r \ge 0$ and $n$,
$$\sum_k\binom{r}{k}\binom{k}{n}(-1)^{r-k} = \binom{0}{n-r} = \delta_{nr}.$$

Node: TA6WYX552Z · Lean: not yet stated

This is eq. (23) with $s = 0$. The sum is nonzero only when the two indices match, so in the variable $n$ it acts as a Kronecker delta. Consequently, if $b_r = \sum_n\binom{r}{n}a_n$, then $\sum_r\binom{m}{r}(-1)^{m-r}b_r = a_m$, which is the inversion used in Example 5. For $r = 4$ and $n = 2$ the sum is $\binom{4}{2}\binom22 - \binom{4}{3}\binom32 + \binom44\binom42 = 6 - 12 + 6 = 0$, and for $r = n = 3$ it is $\binom33\binom33 = 1$, since the terms with $k < 3$ vanish.

*Proof.* Put $s = 0$ in (23): $\sum_k\binom{r}{k}\binom{k}{n}(-1)^{r-k} = \binom{0}{n-r}$. The value of $\binom{0}{j}$ is $1$ for $j = 0$ and $0$ for any other integer $j$, by definition (3) for $j > 0$ and because $\binom{0}{j} = 0$ for $j < 0$. $\square$

Applied to a polynomial, the inversion sum computes a difference, and the result is a rule that shortens many proofs.

**Theorem C1.1.2.6.34 (the polynomial rule, TAOCP eq. 1.2.6(34)).** For an integer $r \ge 0$ and any numbers $b_0, \ldots, b_r$,
$$\sum_k\binom{r}{k}(-1)^{r-k}(b_0 + b_1k + \cdots + b_rk^r) = r!\,b_r.$$

Node: TARZSHY1GN · Lean: not yet stated

The left side is the $r$th difference of a polynomial of degree at most $r$, and the rule says that it is the constant $r!$ times the leading coefficient. With $b_r = 0$ it shows that the $r$th difference of a polynomial of lower degree is zero, which is what the proof of Rothe's convolution in the first file needs. Exercise 29 of the book asks for the connection with exercise 1.2.3-33. For $r = 3$ and $p(k) = 2k^3 + k^2 - 5$ the sum is $-p(0) + 3p(1) - 3p(2) + p(3)$; the values of $p$ at $0, 1, 2, 3$ are $-5, -2, 15, 58$, so the sum is $5 - 6 - 45 + 58 = 12 = 3! \cdot 2$.

*Proof.* The idea is to expand the polynomial in the binomial basis, where (33) does the work. The polynomials $\binom{k}{j}$ for $0 \le j \le r$ have degree $j$ and leading coefficient $1/j!$, so they form a basis of the polynomials of degree at most $r$: subtract a multiple of $\binom{k}{r}$ to remove $k^r$, then of $\binom{k}{r-1}$, and so on. Hence $p(k) = \sum_{j=0}^{r}c_j\binom{k}{j}$ and $c_r = r!\,b_r$, since only $\binom{k}{r}$ has degree $r$. By (33), $\sum_k\binom{r}{k}(-1)^{r-k}\binom{k}{j} = \delta_{jr}$, so the sum is $c_r$. $\square$

The model case of the rule is a sum whose value is a pure power.

**Theorem C1.1.2.6.35 (a sum that equals a power, TAOCP eq. 1.2.6(35)).** For an integer $r \ge 0$ and real $s$, $t$,
$$\sum_k\binom{r}{k}\binom{s-kt}{r}(-1)^k = t^r.$$

Node: TA1K1VBZZA · Lean: not yet stated

The coefficient $\binom{s-kt}{r}$ is a polynomial in $k$ of degree $r$, so (34) applies and only the leading coefficient matters; the number $s$ plays no role in the value. For $r = 3$, $s = 10$, $t = 2$ the terms $(-1)^k\binom{3}{k}\binom{10-2k}{3}$ are $120$, $-3 \cdot 56 = -168$, $3 \cdot 20 = 60$ and $-\binom{4}{3} = -4$, and the sum is $8 = 2^3$.

*Proof.* The leading term of $\binom{s-kt}{r}$ in $k$ is $(-t)^rk^r/r!$, so its leading coefficient is $b_r = (-t)^r/r!$. By (34), $\sum_k\binom{r}{k}(-1)^{r-k}\binom{s-kt}{r} = r!\,b_r = (-t)^r$. Multiply by $(-1)^r$ to turn the sign $(-1)^{r-k}$ into $(-1)^k$. $\square$

The rule settles sums over a whole row. A partial sum over the first few terms of a row is a different matter, and it is worth seeing where the methods of this section stop.

**Observation (the partial row sum, TAOCP eq. 1.2.6(36)).** For integers $0 \le n < m$ the sum $\sum_{k=0}^{n}\binom{m}{k}$ has no known simple closed form in $m$ and $n$.

Node: TA0Z00TTE3 · Lean: not yet stated

The sum of the whole row is $2^m$ by (13) with $x = y = 1$, and with alternating signs the partial sum is $(-1)^n\binom{m-1}{n}$ by (18), so the absence of a formula here is not obvious. It can be made precise. Call a function $T(n)$ a closed form of the kind used in this section if $T(n+1)/T(n)$ is a rational function of $n$ and $m$; every product of factorials, powers and binomial coefficients whose arguments are linear in $n$ is of this kind. Gosper's algorithm decides, for a given term $t_k$ of this kind, whether some $T$ of this kind satisfies $T(n) - T(n-1) = t_n$, and finds it when it exists. Run on $t_k = (-1)^k\binom{m}{k}$ it returns $T(n) = (-1)^n\binom{m-1}{n}$, which is (18), and run on $t_k = \binom{m}{k}(k - m/2)$ it returns $-\frac m2\binom{m-1}{n}$, which is (38) below. Run on $t_k = \binom{m}{k}$ it reports that no such $T$ exists. This is the sense of the statement, with $m$ an indeterminate; the algorithm and its proof lie outside this section and are cited, not proved. What can be proved here is a recurrence, and it shows how far the sum is from a closed form: each step in $m$ doubles the sum and subtracts one more coefficient. For $m = 6$ the partial sums for $n = 0, \ldots, 6$ are $1, 7, 22, 42, 57, 63, 64$, and the last is $2^6$. The recurrence gives $S(7, 2) = 2 \cdot 22 - 15 = 29$, which is $1 + 7 + 21$.

*Proof.* What follows proves the recurrence $S(m+1, n) = 2S(m, n) - \binom{m}{n}$ for $S(m, n) = \sum_{k=0}^{n}\binom{m}{k}$; the absence of a closed form is the result of Gosper's algorithm described above. By the addition formula (9), $S(m+1, n) = \sum_{k=0}^{n}\binom{m}{k} + \sum_{k=0}^{n}\binom{m}{k-1} = S(m, n) + S(m, n-1)$, and $S(m, n-1) = S(m, n) - \binom{m}{n}$. $\square$

Partial sums with a negative upper index behave better, because the coefficients become polynomials in $k$ with alternating signs.

**Theorem C1.1.2.6.36 (a partial sum for a negative upper index, TAOCP eq. 1.2.6(37)).** For an integer $n \ge 0$,
$$\sum_{k=0}^{n}\binom{-2}{k} = (-1)^n\left\lceil\frac{n+1}{2}\right\rceil.$$

Node: TAWB5TM9W8 · Lean: not yet stated

With the upper index $-1$ the terms are $(-1)^k$ and the partial sums simply alternate between $1$ and $0$; the index $-2$ is the first case in which the partial sums grow, and they grow in a zigzag. For $n = 4$ the terms are $1, -2, 3, -4, 5$ and the sum is $3 = (+1)\lceil 5/2\rceil$; for $n = 5$ the sum is $3 - 6 = -3 = -\lceil 6/2\rceil$.

*Proof.* Negation makes the terms explicit, and then an induction that adds one term at a time, with a case for each parity of $n$, finishes the proof. By (17), $\binom{-2}{k} = (-1)^k\binom{k+1}{k} = (-1)^k(k+1)$. Let $s_n$ be the sum. For $n = 0$, $s_0 = 1 = \lceil 1/2\rceil$. Suppose the formula holds for $n$ and add the term $(-1)^{n+1}(n+2)$. If $n$ is even, $s_n = \frac n2 + 1$, so $s_{n+1} = \frac n2 + 1 - (n+2) = -(\frac n2 + 1) = -\lceil\frac{n+2}{2}\rceil$. If $n$ is odd, $s_n = -\frac{n+1}{2}$, so $s_{n+1} = -\frac{n+1}{2} + n + 2 = \frac{n+3}{2} = \lceil\frac{n+2}{2}\rceil$. $\square$

A weight can also repair a partial sum of a row, and the weight that works is the one that makes it telescope.

**Theorem C1.1.2.6.37 (a partial sum with a linear weight, TAOCP eq. 1.2.6(38)).** For real $m$ and an integer $n \ge 0$,
$$\sum_{k=0}^{n}\binom{m}{k}\left(k - \frac m2\right) = -\frac m2\binom{m-1}{n}.$$

Node: TAH8VPQ8EZ · Lean: not yet stated

This has the shape of (36) and, unlike (36), a closed form: the two partial sums of the row that occur cancel except for a boundary term. For $m = 6$ and $n = 2$ the terms are $-3$, $6 \cdot (-2) = -12$ and $15 \cdot (-1) = -15$, with sum $-30$, and the right side is $-3\binom{5}{2} = -30$.

*Proof.* The idea is to write both parts of the sum, $\sum k\binom{m}{k}$ and $\sum\binom{m}{k}$, through the partial sums of row $m - 1$; the weight $k - \frac m2$ is chosen so that those partial sums cancel. Let $A_j = \sum_{k=0}^{j}\binom{m-1}{k}$, with $A_{-1} = 0$. By (7), $k\binom{m}{k} = m\binom{m-1}{k-1}$, so $\sum_{k=0}^{n}k\binom{m}{k} = mA_{n-1}$. By (9), $\sum_{k=0}^{n}\binom{m}{k} = A_n + A_{n-1}$. Hence the sum is $mA_{n-1} - \frac m2(A_n + A_{n-1}) = \frac m2(A_{n-1} - A_n) = -\frac m2\binom{m-1}{n}$. $\square$

The coefficient has several relatives. The first one is the family of series in which every term is a rational multiple of the one before.

**Definition C1.1.2.6.38 (hypergeometric series, TAOCP eq. 1.2.6(39)).** For numbers $a_1, \ldots, a_m$, $b_1, \ldots, b_n$ and a variable $z$,
$$F\!\left(\begin{matrix}a_1, \ldots, a_m\\ b_1, \ldots, b_n\end{matrix}\,\middle|\,z\right) = \sum_{k \ge 0}\frac{a_1^{\overline k}\cdots a_m^{\overline k}}{b_1^{\overline k}\cdots b_n^{\overline k}}\frac{z^k}{k!}.$$

Node: TATAWVWG6A · Lean: not yet stated

A sum $\sum_kt_k$ in which $t_{k+1}/t_k$ is a rational function of $k$ is a series of this kind, which is why the book recommends it as the systematic tool for sums of binomial coefficients. The numerator and the denominator use the rising powers of eq. 1.2.5(19). Two cases show what the definition does. With a single upper parameter $a$ and no lower parameter the series is $(1-z)^{-a}$, and with $a = -n$ it ends after $n + 1$ terms. For instance $F(2\mid\frac12) = \sum_{k \ge 0}\frac{2^{\overline k}}{k!}2^{-k} = \sum_{k \ge 0}(k+1)2^{-k} = 4 = (1 - \frac12)^{-2}$, and $F(-3\mid z) = 1 - 3z + 3z^2 - z^3 = (1-z)^3$.

*Proof.* A definition has no proof; the two special cases are checked as follows. For one upper parameter, $a^{\overline k}/k! = \binom{a+k-1}{k} = (-1)^k\binom{-a}{k}$ by (17), because the rising power $a^{\overline k} = a(a+1)\cdots(a+k-1)$ equals $(a+k-1)^{\underline k}$. So $F(a\mid z) = \sum_k\binom{-a}{k}(-z)^k = (1-z)^{-a}$ for $|z| < 1$ by the binomial series (15). For $a = -n$ with $n \ge 0$ an integer, $(-n)^{\overline k} = (-1)^kn^{\underline k}$, and it vanishes for $k > n$, which gives $\sum_{k=0}^{n}\binom{n}{k}(-z)^k = (1-z)^n$. $\square$

The second relative replaces each integer in the product (3) by a geometric sum.

**Definition C1.1.2.6.39 (the $q$-nomial coefficient, TAOCP eq. 1.2.6(40)).** For a real number $r$, an integer $k \ge 0$ and a number $q \ne 1$ such that no factor of the denominator is zero, the $q$-nomial coefficient is
$$\binom{r}{k}_q = \frac{(1-q^r)(1-q^{r-1})\cdots(1-q^{r-k+1})}{(1-q^k)(1-q^{k-1})\cdots(1-q)}.$$

Node: TA79DJC3AM · Lean: not yet stated

Each integer $j$ in the product of (3) is replaced by the quotient $(1-q^j)/(1-q)$, and the coefficient tends to $\binom{r}{k}$ as $q \to 1$. For an integer $r = n \ge k$ it is a polynomial in $q$, whose coefficients count the combinations by a statistic. The book sends the properties of these polynomials, among them the $q$-nomial theorem $\prod_{j=0}^{n-1}(1 + q^jx) = \sum_k q^{k(k-1)/2}\binom{n}{k}_qx^k$, to exercise 58, and only the limit is proved here. For $r = 4$ and $k = 2$: $\binom{4}{2}_q = \frac{(1-q^4)(1-q^3)}{(1-q^2)(1-q)} = (1+q^2)(1+q+q^2) = 1 + q + 2q^2 + q^3 + q^4$, and at $q = 1$ this is $6 = \binom{4}{2}$.

*Proof.* For a real number $a$, $\lim_{q \to 1}\frac{1-q^a}{1-q} = a$, because $\frac{q^a - 1}{q - 1}$ is a difference quotient of $q \mapsto q^a$ at $q = 1$, and the derivative of $q^a$ at $1$ is $a$. Divide the top and the bottom of each of the $k$ factors by $1 - q$, as $\frac{1-q^{r-i}}{1-q^{k-i}} = \frac{(1-q^{r-i})/(1-q)}{(1-q^{k-i})/(1-q)}$ for $0 \le i < k$. The limit is $\prod_{i=0}^{k-1}\frac{r-i}{k-i} = \frac{r^{\underline k}}{k!} = \binom{r}{k}$. $\square$

The third relative counts arrangements of a multiset, the way $\binom{n}{k}$ counts arrangements of $k$ objects of one kind and $n-k$ of another.

**Definition C1.1.2.6.40 (the multinomial coefficient, TAOCP eq. 1.2.6(41)).** For integers $k_1, \ldots, k_m \ge 0$,
$$\binom{k_1 + k_2 + \cdots + k_m}{k_1, k_2, \ldots, k_m} = \frac{(k_1 + k_2 + \cdots + k_m)!}{k_1!\,k_2!\cdots k_m!}.$$

Node: TAEWGC3KRA · Lean: `Nat.multinomial`, from Mathlib

For $m = 2$ it is the binomial coefficient $\binom{k_1+k_2}{k_1}$. The meaning is the number of words of length $n = k_1 + \cdots + k_m$ that have exactly $k_i$ letters of the $i$th kind. The letters of the word $ABCC$ can be arranged in $\frac{4!}{1!\,1!\,2!} = 12$ ways, and for $(k_1, k_2, k_3) = (2, 2, 1)$ the coefficient is $\frac{5!}{2!\,2!\,1!} = 30$.

*Proof.* Take the $n!$ orderings of $n$ distinct letters, with $k_i$ of them marked with the color $i$. Two orderings give the same word of colors exactly when one is obtained from the other by permuting the letters inside each color class. Each word of colors comes from $k_1!\cdots k_m!$ orderings, so the number of words is the quotient. $\square$

With the multinomial coefficient in hand, the binomial theorem extends to any number of terms.

**Theorem C1.1.2.6.41 (the multinomial theorem, TAOCP eq. 1.2.6(42)).** For an integer $n \ge 0$ and elements $x_1, \ldots, x_m$ of a commutative ring,
$$(x_1 + x_2 + \cdots + x_m)^n = \sum_{k_1 + \cdots + k_m = n}\binom{n}{k_1, k_2, \ldots, k_m}x_1^{k_1}x_2^{k_2}\cdots x_m^{k_m}.$$

Node: TAB75G84QN · Lean: `Finset.sum_pow_eq_sum_piAntidiag`, from Mathlib

The sum is over the $m$-tuples of nonnegative integers with sum $n$, and the coefficient counts the ways to choose from which of the $n$ factors each $x_i$ is taken. For $m = 3$ and $n = 3$ the coefficients are $1$ (for $x_i^3$, three terms), $3$ (for $x_i^2x_j$, six terms) and $6$ (for $x_1x_2x_3$), and $3 \cdot 1 + 6 \cdot 3 + 6 = 27 = 3^3$, the value at $x_1 = x_2 = x_3 = 1$.

*Proof.* Induct on $m$, grouping the first $m-1$ terms into one. For $m = 1$ both sides are $x_1^n$. For $m \ge 2$ apply (13) to $(x_1 + \cdots + x_{m-1}) + x_m$: the power is $\sum_{j=0}^{n}\binom{n}{j}(x_1 + \cdots + x_{m-1})^jx_m^{n-j}$. By the case $m - 1$, $(x_1 + \cdots + x_{m-1})^j = \sum_{k_1 + \cdots + k_{m-1} = j}\frac{j!}{k_1!\cdots k_{m-1}!}x_1^{k_1}\cdots x_{m-1}^{k_{m-1}}$. Put $k_m = n - j$. Then $\binom{n}{j}\frac{j!}{k_1!\cdots k_{m-1}!} = \frac{n!}{j!\,(n-j)!}\frac{j!}{k_1!\cdots k_{m-1}!} = \frac{n!}{k_1!\cdots k_m!}$, and the pairs $(j, (k_1, \ldots, k_{m-1}))$ correspond to the tuples $(k_1, \ldots, k_m)$ with sum $n$. $\square$

The same grouping shows that a multinomial coefficient is a product of binomial coefficients.

**Theorem C1.1.2.6.42 (the multinomial coefficient as a product of binomial coefficients, TAOCP eq. 1.2.6(43)).** For integers $k_1, \ldots, k_m \ge 0$,
$$\binom{k_1 + \cdots + k_m}{k_1, \ldots, k_m} = \binom{k_1+k_2}{k_1}\binom{k_1+k_2+k_3}{k_1+k_2}\cdots\binom{k_1+\cdots+k_m}{k_1+\cdots+k_{m-1}}.$$

Node: TA2EH1FR0F · Lean: not yet stated

The product shows that every multinomial coefficient is an integer and that the methods for binomial coefficients apply to it. The book notes that both sides of the product rule (20) are the trinomial coefficient $\binom{r}{k,\,m-k,\,r-m}$. For $(k_1, k_2, k_3) = (1, 1, 2)$ the right side is $\binom{2}{1}\binom{4}{2} = 2 \cdot 6 = 12$, the value of $\frac{4!}{1!\,1!\,2!}$.

*Proof.* The product telescopes: the factorial in the numerator of each factor reappears in the denominator of the next one. Let $S_j = k_1 + \cdots + k_j$ with $S_0 = 0$. The factors of the product are $\binom{S_j}{S_{j-1}} = \frac{S_j!}{S_{j-1}!\,k_j!}$ for $j = 2, \ldots, m$. The $S_{j-1}!$ in the denominator of the factor for $j$ cancels the $S_{j-1}!$ in the numerator of the factor for $j - 1$, for $3 \le j \le m$, so the product is $\frac{S_m!}{S_1!\,k_2!\cdots k_m!} = \frac{S_m!}{k_1!\,k_2!\cdots k_m!}$, because $S_1 = k_1$. For $m = 1$ the product is empty and both sides are $1$. $\square$

The rest of the section studies the coefficients that convert powers into falling powers and back. The first kind is read off from the falling power itself.

**Definition C1.1.2.6.43 (the Stirling numbers of the first kind, TAOCP eq. 1.2.6(44)).** The numbers $\left[{n \atop k}\right]$, which are nonnegative integers with $\left[{n \atop k}\right] = 0$ unless $0 \le k \le n$ and with $\left[{n \atop n}\right] = 1$, are defined by
$$x^{\underline n} = x(x-1)\cdots(x-n+1) = \sum_k(-1)^{n-k}\left[{n \atop k}\right]x^k.$$

Node: TAM0WWAGGJ · Lean: `TAOCP.stirling1`

These are the absolute values of the coefficients of the polynomial $x^{\underline n}$ in the powers of $x$, with the sign $(-1)^{n-k}$ taken out. They count the permutations of $n$ objects that have $k$ cycles; exercise 64 treats the analogous meaning for the second kind. The table of the book lists them for $n \le 8$, and the row for $n = 5$ is $\left[{5 \atop k}\right] = 0, 24, 50, 35, 10, 1$ for $k = 0, \ldots, 5$. The row $n = 4$ gives $\binom{x}{4} = \frac{x^{\underline 4}}{4!} = \frac{1}{24}(x^4 - 6x^3 + 11x^2 - 6x)$, and the row $n = 3$, namely $0, 2, 3, 1$, gives $x(x-1)(x-2) = x^3 - 3x^2 + 2x$.

*Proof.* The product $x^{\underline n}$ is a monic polynomial of degree $n$ with integer coefficients, so the numbers exist, are integers, and $\left[{n \atop n}\right] = 1$. The coefficient of $x^0$ is $0$ for $n \ge 1$, as $x$ is a factor. The sign $(-1)^{n-k}$ and the nonnegativity follow from the recurrence $\left[{n+1 \atop m}\right] = n\left[{n \atop m}\right] + \left[{n \atop m-1}\right]$, which is derived in the proof of (46) from the identity $x^{\underline{n+1}} = x^{\underline n}(x-n)$ alone and which gives the claim by induction on $n$. $\square$

The second kind goes the other way, from powers to falling powers.

**Theorem C1.1.2.6.44 (the Stirling numbers of the second kind, TAOCP eq. 1.2.6(45)).** For every integer $n \ge 0$ there are unique numbers $\left\{{n \atop k}\right\}$, nonnegative integers that are zero unless $0 \le k \le n$ and with $\left\{{n \atop n}\right\} = 1$, such that
$$x^n = \sum_k\left\{{n \atop k}\right\}x^{\underline k}.$$

Node: TA8J6AGPPG · Lean: `TAOCP.stirling2`

Stirling introduced these numbers in 1730 for exactly this conversion. They count the partitions of an $n$-element set into $k$ nonempty blocks, as exercise 64 shows. The row $\left\{{4 \atop k}\right\} = 0, 1, 7, 6, 1$ gives $x^4 = x^{\underline 4} + 6x^{\underline 3} + 7x^{\underline 2} + x^{\underline 1}$, and in the binomial basis, since $x^{\underline k} = k!\binom{x}{k}$, $x^4 = 24\binom{x}{4} + 36\binom{x}{3} + 14\binom{x}{2} + \binom{x}{1}$. At $x = 3$ the term $x^{\underline 4}$ is $0$ and $6 \cdot 6 + 7 \cdot 6 + 3 = 81 = 3^4$, so the expansion is checked on an integer.

*Proof.* The polynomials $x^{\underline 0}, x^{\underline 1}, \ldots, x^{\underline n}$ are monic of degrees $0, \ldots, n$, so they are a basis of the polynomials of degree at most $n$ over the integers, by the same reduction as in (34). The monic polynomial $x^n$ has unique coefficients in this basis, and the coefficient of $x^{\underline n}$ is $1$. Nonnegativity is proved with the recurrence of (46). $\square$

Both kinds satisfy a recurrence like Pascal's rule, and it is the tool for every later proof.

**Theorem C1.1.2.6.45 (the addition formulas, TAOCP eq. 1.2.6(46)).** For integers $n, m \ge 0$, with $\left[{0 \atop m}\right] = \left\{{0 \atop m}\right\} = \delta_{m0}$ and the value $0$ for a negative lower index,
$$\left[{n+1 \atop m}\right] = n\left[{n \atop m}\right] + \left[{n \atop m-1}\right],\qquad\left\{{n+1 \atop m}\right\} = m\left\{{n \atop m}\right\} + \left\{{n \atop m-1}\right\}.$$

Node: TAW9C17PC7 · Lean: `TAOCP.stirling1_succ_succ`, `TAOCP.stirling2_succ_succ`

These are the Stirling analogues of Pascal's rule (9), and they build the two triangles of the book row by row. From $\left[{4 \atop k}\right] = 0, 6, 11, 6, 1$ one gets $\left[{5 \atop 3}\right] = 4 \cdot 6 + 11 = 35$, and from $\left\{{4 \atop k}\right\} = 0, 1, 7, 6, 1$ one gets $\left\{{5 \atop 3}\right\} = 3 \cdot 6 + 7 = 25$.

*Proof.* The first kind comes from $x^{\underline{n+1}} = x^{\underline n}(x - n)$. Write $c_{n,k} = (-1)^{n-k}\left[{n \atop k}\right]$ for the coefficient of $x^k$ in $x^{\underline n}$. Comparing the coefficients of $x^m$ in $x^{\underline{n+1}} = x\cdot x^{\underline n} - n\,x^{\underline n}$ gives $c_{n+1,m} = c_{n,m-1} - nc_{n,m}$, that is, $(-1)^{n+1-m}\left[{n+1 \atop m}\right] = (-1)^{n+1-m}\left[{n \atop m-1}\right] + (-1)^{n+1-m}n\left[{n \atop m}\right]$. This is the first formula. For $n = 0$, $x^{\underline 1} = x$ gives $\left[{1 \atop m}\right] = \delta_{m1}$, and the formula for $n = 0$ reads $\left[{1 \atop m}\right] = 0 + \left[{0 \atop m-1}\right] = \delta_{m1}$. Since $\left[{0 \atop m}\right] = \delta_{m0}$, induction on $n$ shows that all the numbers are nonnegative integers, which also completes the proof of (44).

The second kind comes from the identity $x\cdot x^{\underline k} = x^{\underline{k+1}} + kx^{\underline k}$, which holds because $x = (x - k) + k$. Then $x^{n+1} = x\sum_k\left\{{n \atop k}\right\}x^{\underline k} = \sum_k\left\{{n \atop k}\right\}(x^{\underline{k+1}} + kx^{\underline k})$. The coefficient of $x^{\underline m}$ is $\left\{{n \atop m-1}\right\} + m\left\{{n \atop m}\right\}$, and by the uniqueness of the expansion (45) it is $\left\{{n+1 \atop m}\right\}$. Induction on $n$ from $x^0 = x^{\underline 0}$ gives the nonnegativity and the integrality. $\square$

Next comes the property that makes the two triangles a pair: each is the inverse of the other, up to signs.

**Theorem C1.1.2.6.46 (the two inversion formulas, TAOCP eq. 1.2.6(47)).** For integers $m, n \ge 0$,
$$\sum_k\left[{n \atop k}\right]\left\{{k \atop m}\right\}(-1)^{n-k} = \delta_{mn},\qquad\sum_k\left\{{n \atop k}\right\}\left[{k \atop m}\right](-1)^{n-k} = \delta_{mn}.$$

Node: TAT1JHV93G · Lean: not yet stated

The two triangles, with the signs of (44) attached to the first, are inverse matrices. This is the Stirling counterpart of (33), which says the same of Pascal's triangle with alternating signs. In the second sum the sign can be $(-1)^{n-k}$ or $(-1)^{k-m}$, since the two differ by the constant $(-1)^{n-m}$, which is $1$ when $m = n$ and irrelevant otherwise, because the sum is then $0$. For $n = 5$, $m = 2$ the first sum has the terms $-50 \cdot 1$ for $k = 2$, $+35 \cdot 3$ for $k = 3$, $-10 \cdot 7$ for $k = 4$ and $+1 \cdot 15$ for $k = 5$, and $-50 + 105 - 70 + 15 = 0$; for $m = n = 5$ the sum is $1$.

*Proof.* The point is that each triangle expands a basis in terms of the other, and bases have unique coefficients. Put the expansion (45) into (44): $x^{\underline n} = \sum_k(-1)^{n-k}\left[{n \atop k}\right]x^k = \sum_k(-1)^{n-k}\left[{n \atop k}\right]\sum_m\left\{{k \atop m}\right\}x^{\underline m}$. Since the expansion of $x^{\underline n}$ in the falling powers is unique, the coefficient of $x^{\underline m}$ is $\delta_{mn}$, which is the first formula. In the same way, put (44) into (45): $x^n = \sum_k\left\{{n \atop k}\right\}\sum_m(-1)^{k-m}\left[{k \atop m}\right]x^m$, and the uniqueness of the expansion in powers gives $\sum_k\left\{{n \atop k}\right\}(-1)^{k-m}\left[{k \atop m}\right] = \delta_{mn}$. When $m = n$ the signs $(-1)^{k-m}$ and $(-1)^{n-k}$ agree, and when $m \ne n$ both sides vanish. $\square$

The edges of the triangles come next, since all the recurrences start from them.

**Theorem C1.1.2.6.47 (the special values at the edge of the triangles, TAOCP eq. 1.2.6(48)).** For every integer $n \ge 0$,
$$\binom{0}{n} = \left[{0 \atop n}\right] = \left\{{0 \atop n}\right\} = \delta_{n0},\qquad\binom{n}{n} = \left[{n \atop n}\right] = \left\{{n \atop n}\right\} = 1.$$

Node: TAZZEGMXBK · Lean: not yet stated

The first row of each triangle is the unit row, as for Pascal's triangle, and the diagonal is $1$. For instance $\binom{0}{3} = 0$, $\left[{0 \atop 0}\right] = 1$ and $\left\{{4 \atop 4}\right\} = 1$, and for $n = 4$ the coefficient of $x^4$ in both expansions is $1$.

*Proof.* For $n = 0$, $x^{\underline 0} = 1 = x^0$, so $\left[{0 \atop k}\right]$ and $\left\{{0 \atop k}\right\}$ are $1$ for $k = 0$ and $0$ otherwise. The value of $\binom{0}{n}$ is the same by (3). The numbers $\left[{n \atop n}\right]$ and $\left\{{n \atop n}\right\}$ are the leading coefficients of two monic polynomials, hence $1$, and $\binom{n}{n} = 1$ by (6). $\square$

The diagonal next to the edge already has a simple formula.

**Theorem C1.1.2.6.48 (the next diagonal, TAOCP eq. 1.2.6(49)).** For every integer $n \ge 0$,
$$\left[{n \atop n-1}\right] = \left\{{n \atop n-1}\right\} = \binom{n}{2}.$$

Node: TAZ34427QM · Lean: not yet stated

This is the first instance of the polynomial behavior of $\left[{n \atop n-m}\right]$ in $n$ that the book describes after (56). In the sixth row of the two tables, $\left[{6 \atop 5}\right] = 15 = \left\{{6 \atop 5}\right\} = \binom{6}{2}$.

*Proof.* The coefficient of $x^{n-1}$ in $x(x-1)\cdots(x-n+1)$ is the negative of the sum of the numbers $0, 1, \ldots, n-1$, which is $-\binom{n}{2}$. By (44) it is $(-1)^1\left[{n \atop n-1}\right]$. For the second kind, $x^n = x^{\underline n} + \left\{{n \atop n-1}\right\}x^{\underline{n-1}} + (\text{terms of degree} < n-1)$. The coefficient of $x^{n-1}$ on the left is $0$, so $0 = -\binom{n}{2} + \left\{{n \atop n-1}\right\}$. $\square$

The first columns are as easy, and they have a counting meaning.

**Theorem C1.1.2.6.49 (the first columns, TAOCP eq. 1.2.6(50)).** For every integer $n \ge 0$,
$$\left[{n+1 \atop 0}\right] = \left\{{n+1 \atop 0}\right\} = 0,\quad\left[{n+1 \atop 1}\right] = n!,\quad\left\{{n+1 \atop 1}\right\} = 1,\quad\left\{{n+1 \atop 2}\right\} = 2^n - 1.$$

Node: TAC9T6MG0Q · Lean: not yet stated

The first column of the first triangle counts the cyclic arrangements of $n + 1$ objects, and the second column of the second triangle counts the ways to split a set of $n + 1$ elements into two nonempty parts. For $n = 4$: $\left[{5 \atop 1}\right] = 24 = 4!$, $\left\{{5 \atop 1}\right\} = 1$ and $\left\{{5 \atop 2}\right\} = 15 = 2^4 - 1$.

*Proof.* The proof evaluates the defining expansions at small integers, where almost all falling powers vanish. Put $x = 0$ in $x^{\underline{n+1}}$ and in $x^{n+1}$: the first has the factor $x$ and the second vanishes, so the constant coefficient of (44) and the coefficient of $x^{\underline 0}$ in (45) are both $0$. The coefficient of $x$ in $x(x-1)\cdots(x-n)$ is $(-1)(-2)\cdots(-n) = (-1)^nn!$, which is $(-1)^{n}\left[{n+1 \atop 1}\right]$ by (44). Put $x = 1$ in (45): $1^{\underline k} = 0$ for $k \ge 2$ and $1^{\underline 1} = 1$, so $1 = \left\{{n+1 \atop 0}\right\} + \left\{{n+1 \atop 1}\right\} = \left\{{n+1 \atop 1}\right\}$. Put $x = 2$: $2^{\underline 1} = 2$, $2^{\underline 2} = 2$ and $2^{\underline k} = 0$ for $k \ge 3$, so $2^{n+1} = 2\left\{{n+1 \atop 1}\right\} + 2\left\{{n+1 \atop 2}\right\} = 2 + 2\left\{{n+1 \atop 2}\right\}$ and $\left\{{n+1 \atop 2}\right\} = 2^n - 1$. $\square$

Binomial coefficients and Stirling numbers can now be mixed. The first mixed sums expand a Stirling number of the first kind through binomial coefficients.

**Theorem C1.1.2.6.50 (the first expansion formulas, TAOCP eq. 1.2.6(51)).** For integers $m, n \ge 0$,
$$\sum_k\left[{n \atop k}\right]\binom{k}{m} = \left[{n+1 \atop m+1}\right],\qquad\sum_k\left[{n+1 \atop k+1}\right]\binom{k}{m}(-1)^{k-m} = \left[{n \atop m}\right].$$

Node: TACGT944TN · Lean: not yet stated

The first formula expands a Stirling number one step further in $n$ and in $m$ through the binomial coefficients, and the second is its inverse by the rule of (33). Together they play the role of (10) and (11) for the first kind. For $n = 5$, $m = 2$: $\sum_k\left[{5 \atop k}\right]\binom{k}{2} = 50 \cdot 1 + 35 \cdot 3 + 10 \cdot 6 + 1 \cdot 10 = 50 + 105 + 60 + 10 = 225 = \left[{6 \atop 3}\right]$. The inverse sum, $\sum_k\left[{6 \atop k+1}\right]\binom{k}{2}(-1)^{k}$ for $k = 2, \ldots, 5$, is $\left[{6 \atop 3}\right] - 3\left[{6 \atop 4}\right] + 6\left[{6 \atop 5}\right] - 10\left[{6 \atop 6}\right] = 225 - 255 + 90 - 10 = 50 = \left[{5 \atop 2}\right]$.

*Proof.* Let $T(n, m) = \sum_k\left[{n \atop k}\right]\binom{k}{m}$ with $\binom{k}{-1} = 0$. For $n = 0$, $T(0, m) = \binom{0}{m} = \delta_{m0} = \left[{1 \atop m+1}\right]$. For the step, (46) gives $T(n+1, m) = \sum_k\left(n\left[{n \atop k}\right] + \left[{n \atop k-1}\right]\right)\binom{k}{m} = nT(n, m) + \sum_k\left[{n \atop k}\right]\binom{k+1}{m}$, and by (9) the last sum is $T(n, m) + T(n, m-1)$. So $T(n+1, m) = (n+1)T(n, m) + T(n, m-1)$. By the induction hypothesis this is $(n+1)\left[{n+1 \atop m+1}\right] + \left[{n+1 \atop m}\right] = \left[{n+2 \atop m+1}\right]$, by (46), and for $m = 0$ the second term is $0 = \left[{n+1 \atop 0}\right]$ by (50). For the second formula, let $u_k = \left[{n \atop k}\right]$ and $v_m = \left[{n+1 \atop m+1}\right] = \sum_ku_k\binom{k}{m}$. Then $\sum_mv_m\binom{m}{j}(-1)^{m-j} = \sum_ku_k\sum_m\binom{k}{m}\binom{m}{j}(-1)^{m-j}$. The inner sum is $\delta_{kj}$ by (33), since $(-1)^{m-j}$ and $(-1)^{k-m}$ agree when $k = j$. So the sum is $u_j = \left[{n \atop j}\right]$. $\square$

The second kind has the same pair of formulas, and its first formula has a counting meaning.

**Theorem C1.1.2.6.51 (the second expansion formulas, TAOCP eq. 1.2.6(52)).** For integers $m, n \ge 0$,
$$\sum_k\left\{{k \atop m}\right\}\binom{n}{k} = \left\{{n+1 \atop m+1}\right\},\qquad\sum_k\left\{{k+1 \atop m+1}\right\}\binom{n}{k}(-1)^{n-k} = \left\{{n \atop m}\right\}.$$

Node: TAHMGM6CV1 · Lean: not yet stated

The first formula says that a partition of $n + 1$ elements into $m + 1$ blocks is built by choosing the block of the last element and partitioning what is left, which is the combinatorial meaning that exercise 64 proves. For $n = 5$, $m = 2$: $\sum_k\left\{{k \atop 2}\right\}\binom{5}{k} = 1 \cdot 10 + 3 \cdot 10 + 7 \cdot 5 + 15 \cdot 1 = 90 = \left\{{6 \atop 3}\right\}$. The inverse sum $\sum_k\left\{{k+1 \atop 3}\right\}\binom{5}{k}(-1)^{5-k}$ over $k = 2, \ldots, 5$ is $-1 \cdot 10 + 6 \cdot 10 - 25 \cdot 5 + 90 \cdot 1 = 15 = \left\{{5 \atop 2}\right\}$.

*Proof.* Let $U(n, m) = \sum_k\left\{{k \atop m}\right\}\binom{n}{k}$. By (9), $U(n+1, m) = U(n, m) + \sum_k\left\{{k+1 \atop m}\right\}\binom{n}{k}$, and by (46), $\left\{{k+1 \atop m}\right\} = m\left\{{k \atop m}\right\} + \left\{{k \atop m-1}\right\}$, so $U(n+1, m) = (m+1)U(n, m) + U(n, m-1)$. Since $U(0, m) = \delta_{m0} = \left\{{1 \atop m+1}\right\}$, induction on $n$ gives $U(n, m) = \left\{{n+1 \atop m+1}\right\}$, because $\left\{{n+2 \atop m+1}\right\} = (m+1)\left\{{n+1 \atop m+1}\right\} + \left\{{n+1 \atop m}\right\}$. For the second formula put $a_k = \left\{{k \atop m}\right\}$ and $b_n = \left\{{n+1 \atop m+1}\right\} = \sum_k\binom{n}{k}a_k$. By (33), $\sum_n\binom{r}{n}(-1)^{r-n}b_n = \sum_ka_k\sum_n\binom{r}{n}\binom{n}{k}(-1)^{r-n} = a_r$. $\square$

Powers themselves have an alternating-sum form in which the Stirling numbers of the second kind appear.

**Theorem C1.1.2.6.52 (powers as an alternating sum, TAOCP eq. 1.2.6(53)).** For integers $m, n \ge 0$,
$$\sum_k\binom{m}{k}(-1)^{m-k}k^n = m!\left\{{n \atop m}\right\}.$$

Node: TAQHYWMM64 · Lean: not yet stated

The left side is the $m$th finite difference of the power $k^n$ at $0$. It is $0$ for $m > n$ and $n!$ for $m = n$, and in general it is the number of surjections of an $n$-element set onto an $m$-element set, since $m!\left\{{n \atop m}\right\}$ counts the ways to partition into $m$ blocks and label them. For $m = 3$, $n = 4$: $\sum_k\binom{3}{k}(-1)^{3-k}k^4 = 3 \cdot 1 - 3 \cdot 16 + 81 = 36 = 3!\cdot\left\{{4 \atop 3}\right\} = 6 \cdot 6$.

*Proof.* By (45), $k^n = \sum_j\left\{{n \atop j}\right\}k^{\underline j} = \sum_j\left\{{n \atop j}\right\}j!\binom{k}{j}$. Multiply by $\binom{m}{k}(-1)^{m-k}$ and sum over $k$. By (33), $\sum_k\binom{m}{k}\binom{k}{j}(-1)^{m-k} = \delta_{jm}$, so only $j = m$ remains and the sum is $m!\left\{{n \atop m}\right\}$. $\square$

The Stirling numbers near the diagonal are given by binomial sums, and each kind is expressed through the other.

**Theorem C1.1.2.6.53 (the Stirling numbers as sums of binomial coefficients, TAOCP eq. 1.2.6(54)).** For integers $m, n \ge 0$,
$$\sum_k\binom{m-n}{m+k}\binom{m+n}{n+k}\left\{{m+k \atop k}\right\} = \left[{n \atop n-m}\right],\qquad\sum_k\binom{m-n}{m+k}\binom{m+n}{n+k}\left[{m+k \atop k}\right] = \left\{{n \atop n-m}\right\}.$$

Node: TASJDZVAFP · Lean: not yet stated

The numbers $\left[{n \atop n-m}\right]$ are, as functions of $n$, polynomials of degree at most $2m$ (see (57)). Each formula expresses such a polynomial in a basis built from the two binomial coefficients, with the numbers of the other kind as the coefficients, and the sums have the terms $k = 0, \ldots, m$ only. The proof uses the polynomials of (57) and the duality (58), which come later; their proofs do not use (54), so there is no circle. For $m = 2$, $n = 5$ the terms $\binom{-3}{2+k}\binom{7}{5+k}\left\{{2+k \atop k}\right\}$ are $0$, $(-10)(7)(1) = -70$ and $(15)(1)(7) = 105$ for $k = 0, 1, 2$, and the sum is $35 = \left[{5 \atop 3}\right]$. With $\left[{2+k \atop k}\right] = 1, 2, 11$ in place of $\left\{{2+k \atop k}\right\}$ the terms are $0$, $-140$, $165$ and the sum is $25 = \left\{{5 \atop 3}\right\}$.

*Proof.* The proof compares two polynomials of degree at most $2m$ at $2m+1$ points. Fix $m \ge 0$. By (57) and (58) below there are polynomials $P_m$ and $Q_m$ of degree at most $2m$ with $P_m(n) = \left[{n \atop n-m}\right]$ and $Q_m(n) = \left\{{n \atop n-m}\right\}$ for integers $n \ge 0$ and with $P_m(-i) = \left\{{m+i \atop i}\right\}$ and $Q_m(-i) = \left[{m+i \atop i}\right]$ for integers $i \ge 0$. Put $u = n + m$. By the symmetry (6), $\binom{m+n}{n+k} = \binom{m+n}{m-k}$, and with $j = m - k$ the first sum is $G(u) = \sum_{j=0}^{m}B_j(u)\left\{{2m-j \atop m-j}\right\}$, where $B_j(u) = \binom{u}{j}\binom{2m-u}{2m-j}$ is a polynomial of degree $2m$ in $u$. For integers $u, j$ with $0 \le u, j \le 2m$ one has $B_j(u) = \delta_{uj}$: the first factor needs $j \le u$ and the second needs $2m - j \le 2m - u$. Hence $G$ has degree at most $2m$ and takes the value $\left\{{2m-u \atop m-u}\right\}$ at $u = 0, \ldots, m$ and $0$ at $u = m+1, \ldots, 2m$. The polynomial $P_m(u - m)$ has the same degree bound and the same values: at $u \le m$, with $i = m - u$, it is $P_m(-i) = \left\{{m+i \atop i}\right\} = \left\{{2m-u \atop m-u}\right\}$, and at $u = m + n'$ with $1 \le n' \le m$ it is $\left[{n' \atop n'-m}\right] = 0$, because the lower index is negative or, for $n' = m \ge 1$, is $0$ and $\left[{m \atop 0}\right] = 0$. Two polynomials of degree at most $2m$ that agree at $2m + 1$ points are equal, so $G(u) = P_m(u - m)$, which is the first formula for $n \ge 0$ (and for every $n$ as a polynomial identity). The second formula is the same argument with the roles of $P_m$ and $Q_m$ exchanged, using $Q_m(-i) = \left[{m+i \atop i}\right]$. $\square$

A last mixed sum returns to the binomial coefficient after a passage through both triangles.

**Theorem C1.1.2.6.54 (a sum with Stirling numbers of the first kind, TAOCP eq. 1.2.6(55)).** For integers $m, n \ge 0$,
$$\sum_k\left\{{n+1 \atop k+1}\right\}\left[{k \atop m}\right](-1)^{k-m} = \binom{n}{m}.$$

Node: TAQSW9YHMT · Lean: not yet stated

Read the sum as a product of matrices. By (52) the shifted triangle $\left\{{n+1 \atop k+1}\right\}$ is Pascal's triangle times the triangle $\left\{{j \atop k}\right\}$, and by (47) the signed triangle of the first kind undoes the second kind, so Pascal's triangle is what remains. For $n = 5$, $m = 2$: $\left\{{6 \atop 3}\right\}\left[{2 \atop 2}\right] - \left\{{6 \atop 4}\right\}\left[{3 \atop 2}\right] + \left\{{6 \atop 5}\right\}\left[{4 \atop 2}\right] - \left\{{6 \atop 6}\right\}\left[{5 \atop 2}\right] = 90 - 195 + 165 - 50 = 10 = \binom{5}{2}$. The middle terms use $\left\{{6 \atop 4}\right\} = 65$ and $\left\{{6 \atop 5}\right\} = 15$ with $\left[{3 \atop 2}\right] = 3$ and $\left[{4 \atop 2}\right] = 11$.

*Proof.* By the first formula of (52), $\left\{{n+1 \atop k+1}\right\} = \sum_j\binom{n}{j}\left\{{j \atop k}\right\}$. Then the sum is $\sum_j\binom{n}{j}\sum_k\left\{{j \atop k}\right\}\left[{k \atop m}\right](-1)^{k-m}$. By the second formula of (47), the inner sum is $\delta_{jm}$ (the sign $(-1)^{k-m}$ differs from $(-1)^{j-k}$ by the constant $(-1)^{j-m}$, which is $1$ at $j = m$). So the result is $\binom{n}{m}$. $\square$

Two further sums, over a growing index, come from unrolling the recurrences of (46).

**Theorem C1.1.2.6.55 (two sums over a growing index, TAOCP eq. 1.2.6(56)).** For integers $m, n \ge 0$,
$$\sum_{k \le n}\left[{k \atop m}\right]\frac{n!}{k!} = \left[{n+1 \atop m+1}\right],\qquad\sum_{k \le n}\left\{{k \atop m}\right\}(m+1)^{n-k} = \left\{{n+1 \atop m+1}\right\}.$$

Node: TADTW32S6W · Lean: not yet stated

Each is obtained by unrolling one of the recurrences (46) in $n$ with the other index fixed, and each step multiplies the previous total by a factor, $n+1$ in the first sum and $m+1$ in the second. For $n = 4$, $m = 2$: $\sum_{k \le 4}\left[{k \atop 2}\right]\frac{4!}{k!} = 1 \cdot 12 + 3 \cdot 4 + 11 \cdot 1 = 35 = \left[{5 \atop 3}\right]$, and $\sum_{k \le 4}\left\{{k \atop 2}\right\}3^{4-k} = 1 \cdot 9 + 3 \cdot 3 + 7 = 25 = \left\{{5 \atop 3}\right\}$.

*Proof.* Let $f(n)$ be the first sum. For $n = 0$ it is $\left[{0 \atop m}\right] = \delta_{m0} = \left[{1 \atop m+1}\right]$. For the step, $f(n+1) = (n+1)f(n) + \left[{n+1 \atop m}\right]$, because the term $k = n + 1$ has the factor $\frac{(n+1)!}{(n+1)!} = 1$ and the terms $k \le n$ have the factor $\frac{(n+1)!}{k!} = (n+1)\frac{n!}{k!}$. By the hypothesis and (46), $f(n+1) = (n+1)\left[{n+1 \atop m+1}\right] + \left[{n+1 \atop m}\right] = \left[{n+2 \atop m+1}\right]$. For the second sum, call it $g(n)$. Then $g(0) = \left\{{0 \atop m}\right\} = \left\{{1 \atop m+1}\right\}$ and $g(n+1) = (m+1)g(n) + \left\{{n+1 \atop m}\right\} = (m+1)\left\{{n+1 \atop m+1}\right\} + \left\{{n+1 \atop m}\right\} = \left\{{n+2 \atop m+1}\right\}$ by (46). $\square$

The numbers $\left[{n \atop n-k}\right]$ with $k$ fixed lie on a diagonal, and the book describes them as polynomials in $n$. That extension is what allows a real upper index, and it is proved next.

**Theorem C1.1.2.6.56 (the diagonals as polynomials, TAOCP eq. 1.2.6(57)).** For every integer $k \ge 0$ there are polynomials $P_k$ and $Q_k$ of degree at most $2k$ with $P_k(n) = \left[{n \atop n-k}\right]$ and $Q_k(n) = \left\{{n \atop n-k}\right\}$ for all integers $n \ge 0$. For $k = 2$ and $k = 3$,
$$\left[{n \atop n-2}\right] = \binom{n}{4} + 2\binom{n+1}{4},\quad\left\{{n \atop n-2}\right\} = \binom{n+1}{4} + 2\binom{n}{4},$$
$$\left[{n \atop n-3}\right] = \binom{n}{6} + 8\binom{n+1}{6} + 6\binom{n+2}{6},\quad\left\{{n \atop n-3}\right\} = \binom{n+2}{6} + 8\binom{n+1}{6} + 6\binom{n}{6}.$$

Node: TAPNCH8JNK · Lean: not yet stated

The polynomials are built from the recurrences (46), written as difference equations in $n$. Their degree is in fact exactly $2k$, as $P_1(n) = \binom{n}{2}$ and the formulas below for $k = 2$ and $3$ suggest, but only the upper bound is used later, and only the bound is proved. They define $\left[{r \atop r-k}\right]$ and $\left\{{r \atop r-k}\right\}$ for real $r$, which the next three results use. For $n = 6$ the formulas give $\left[{6 \atop 4}\right] = 85 = \binom{6}{4} + 2\binom{7}{4} = 15 + 70$, $\left\{{6 \atop 4}\right\} = 65 = \binom{7}{4} + 2\binom{6}{4} = 35 + 30$, $\left[{6 \atop 3}\right] = 225 = \binom{6}{6} + 8\binom{7}{6} + 6\binom{8}{6} = 1 + 56 + 168$ and $\left\{{6 \atop 3}\right\} = 90 = \binom{8}{6} + 8\binom{7}{6} + 6\binom{6}{6} = 28 + 56 + 6$.

*Proof.* The first fact is that a polynomial can be summed. For a polynomial $p$ there is exactly one polynomial $q$ with $q(0) = 0$ and $q(r+1) - q(r) = p(r)$, of degree $\deg p + 1$ (and $q = 0$ for $p = 0$). Write $p(r) = \sum_jc_j\binom{r}{j}$ as in the proof of (34) and put $q(r) = \sum_jc_j\binom{r}{j+1}$, using $\binom{r+1}{j+1} - \binom{r}{j+1} = \binom{r}{j}$ from (9). If $q'$ is another solution then $q - q'$ vanishes at every integer $r \ge 0$, so it is zero.

Put $P_0 = Q_0 = 1$. For $k \ge 1$ let $P_k$ be the solution for $p(r) = rP_{k-1}(r)$ and $Q_k$ the solution for $p(r) = (r+1-k)Q_{k-1}(r)$. By induction the degrees are at most $2k$. The values at integers are checked next. $P_k(0) = 0 = \left[{0 \atop -k}\right]$ for $k \ge 1$, and $P_0(n) = 1 = \left[{n \atop n}\right]$. If $P_k(n) = \left[{n \atop n-k}\right]$ and $P_{k-1}(n) = \left[{n \atop n-k+1}\right]$, then $P_k(n+1) = P_k(n) + nP_{k-1}(n) = \left[{n \atop n-k}\right] + n\left[{n \atop n+1-k}\right] = \left[{n+1 \atop n+1-k}\right]$ by (46) with $m = n + 1 - k$. This also holds when $m \le 0$, where all the numbers are $0$ except for $n = 0$, $m = 0$. For the second kind $Q_k(n+1) = Q_k(n) + (n+1-k)Q_{k-1}(n) = \left\{{n \atop n-k}\right\} + m\left\{{n \atop m}\right\} = \left\{{n+1 \atop m}\right\}$ with $m = n + 1 - k$, in the same way.

The explicit cases follow by the same rule. $P_1(r) = \binom{r}{2}$ since $\binom{r+1}{2} - \binom{r}{2} = r = r\cdot P_0$. Let $f(r) = \binom{r}{4} + 2\binom{r+1}{4}$. Then $f(r+1) - f(r) = \binom{r}{3} + 2\binom{r+1}{3} = \frac{r(r-1)}{6}\left[(r-2) + 2(r+1)\right] = \frac{r^2(r-1)}{2} = rP_1(r)$ and $f(0) = 0$, so $f = P_2$. For $g(r) = \binom{r+1}{4} + 2\binom{r}{4}$, one gets $g(r+1) - g(r) = \binom{r+1}{3} + 2\binom{r}{3} = \frac{r(r-1)}{6}[(r+1) + 2(r-2)] = \frac{r(r-1)^2}{2} = (r-1)Q_1(r)$, with $Q_1 = P_1$ by the same computation, and $g(0) = 0$, so $g = Q_2$. For $k = 3$ let $F_3(r) = \binom{r}{6} + 8\binom{r+1}{6} + 6\binom{r+2}{6}$. Then $F_3(0) = 0$ and $F_3(r+1) - F_3(r) = \binom{r}{5} + 8\binom{r+1}{5} + 6\binom{r+2}{5}$, which has degree $5$. The polynomial $rP_2(r)$ also has degree at most $5$, and at $r = 0, 1, 2, 3, 4, 5$ both take the values $0, 0, 0, 6, 44, 175$. So they are equal, and $F_3 = P_3$. In the same way $G_3(r) = \binom{r+2}{6} + 8\binom{r+1}{6} + 6\binom{r}{6}$ has $G_3(0) = 0$ and $G_3(r+1) - G_3(r) = \binom{r+2}{5} + 8\binom{r+1}{5} + 6\binom{r}{5}$, and this agrees with $(r-2)Q_2(r)$ at $r = 0, \ldots, 5$ (values $0, 0, 0, 1, 14, 75$), so $G_3 = Q_3$. $\square$

With a real upper index available, the two kinds turn out to be one function seen from two sides.

**Theorem C1.1.2.6.57 (the duality of the two kinds, TAOCP eq. 1.2.6(58)).** With $\left[{r \atop r-k}\right] = P_k(r)$ and $\left\{{r \atop r-k}\right\} = Q_k(r)$ for real $r$, for all integers $n \ge m \ge 0$
$$\left\{{n \atop m}\right\} = \left[{-m \atop -n}\right].$$

Node: TA2CK985V6 · Lean: not yet stated

With $k = n - m$ the claim is $Q_k(n) = P_k(-m) = P_k(k - n)$: the two triangles are the same function after the reflection $r \mapsto k - r$ of the upper index. The book describes this as implicit in Stirling's original work. The proof works for each polynomial and is valid for all real arguments, so it also gives $\left[{n \atop m}\right] = \left\{{-m \atop -n}\right\}$. As a test take $k = 3$ and $n = 5$: $Q_3(5) = \left\{{5 \atop 2}\right\} = 15$ and $P_3(3 - 5) = P_3(-2) = \binom{-2}{6} + 8\binom{-1}{6} + 6\binom{0}{6} = 7 + 8 + 0 = 15$, where $\binom{-2}{6} = 7$ and $\binom{-1}{6} = 1$ by (17).

*Proof.* The claim is $Q_k(r) = P_k(k - r)$ for all $k \ge 0$ as polynomials, and the proof is an induction on $k$ that compares the difference rules of the two sides. For $k = 0$ both are $1$. Let $k \ge 1$ and assume $Q_{k-1}(r) = P_{k-1}(k - 1 - r)$. Put $H(r) = P_k(k - r)$. By the difference rule of $P_k$, $H(r+1) - H(r) = P_k(k-r-1) - P_k(k-r) = -(k-r-1)P_{k-1}(k-r-1) = (r+1-k)P_{k-1}(k-1-r) = (r+1-k)Q_{k-1}(r)$. This is the difference rule of $Q_k$. Also $H(0) = P_k(k) = \left[{k \atop 0}\right] = 0 = Q_k(0)$. So $H$ and $Q_k$ agree at all integers $r \ge 0$, and they are equal. The claim follows with $r = n$ and $k = n - m$. $\square$

The last two equations carry the expansions (45) and (44) from integer to real exponents. Here analysis enters, and the proofs rest on the second of the two.

**Theorem C1.1.2.6.58 (the generalized Stirling expansion of a power, TAOCP eq. 1.2.6(59)).** For real $r$ and complex $z$ with $\mathrm{Re}\,z > 0$, with the falling power $z^{\underline s} = \Gamma(z+1)/\Gamma(z-s+1)$ of Section 1.2.5, the series in the following display converges and its sum is $z^r$:
$$z^r = \sum_k\left\{{r \atop r-k}\right\}z^{\underline{r-k}}.$$

Node: TANT3EY8C6 · Lean: not yet stated

For $r = n$ a natural number the series is the finite sum (45), since $Q_k(n) = 0$ for $k > n$; for other $r$ no term vanishes, and the question of convergence is real. The statement has two parts of different depth. The polynomial facts above prove that the series is an asymptotic expansion of $z^r$ as $z \to +\infty$: cut after the term $k = M$, it differs from $z^r$ by $O(z^{r-M-1})$. That is what the proof below establishes. The convergence for $\mathrm{Re}\,z > 0$ needs estimates of the gamma function that this section does not develop; it is exercise 65, rated HM35, and it is cited here. For $r = \frac12$ and $z = 100$ the coefficients $\left\{{1/2 \atop 1/2-k}\right\}$ are $Q_k(\frac12) = 1, -\frac18, -\frac{7}{128}, -\frac{75}{1024}$, and the partial sums $\sum_{k \le M}Q_k(\frac12)z^{\underline{1/2-k}}$ for $M = 0, 1, 2, 3$ are $10.0125078$, $10.0000544$, $10.0000007$ and $10.00000002$. The errors $0.0125$, $5.4\times10^{-5}$, $7.2\times10^{-7}$ and $1.6\times10^{-8}$ fall by a factor of order $z$ at each step, as the asymptotic statement predicts. Near the edge of the half plane the convergence is slow: at $z = 1$, with the same $r$, the term for $k = 80$ is still about $-3.4\times10^{-6}$, and the partial sum through $k = 80$ is $1.00022$, approaching $z^{1/2} = 1$ from above.

*Proof.* What is proved is the asymptotic part, for real $z \to +\infty$. The idea is to substitute the expansion (60) of each falling power into the series and to show that everything except $z^r$ cancels; the cancellation is an identity between polynomials in $r$, and it holds because it holds for every natural $r$, where it is the composition of (44) and (45). Put $p_j(r) = (-1)^jP_j(r)$. By (60) below, for each fixed $M$, $z^{\underline{s}} = z^s\sum_{j \le M}p_j(s)z^{-j} + O(z^{s-M-1})$ for real $s$. The claim to prove is that for every $N \ge 0$, $\sum_{k+j=N}Q_k(r)p_j(r-k) = \delta_{N0}$, as a polynomial in $r$. For an integer $n \ge N$, expand $x^n$ by (45) as $\sum_{k=0}^{n}\left\{{n \atop n-k}\right\}x^{\underline{n-k}}$ and each $x^{\underline{n-k}}$ by (44) as $\sum_j(-1)^j\left[{n-k \atop n-k-j}\right]x^{n-k-j}$. The coefficient of $x^{n-N}$ is $\delta_{N0}$ on the left and $\sum_{k+j=N}Q_k(n)p_j(n-k)$ on the right, by (57). So the polynomial vanishes (for $N > 0$) or equals $1$ (for $N = 0$) at every integer $n \ge N$, hence it does so identically. Now take any real $r$ and a fixed $M$. Using the expansion of each $z^{\underline{r-k}}$ with $k \le M$, $\sum_{k \le M}Q_k(r)z^{\underline{r-k}} = \sum_{k \le M}Q_k(r)z^{r-k}\sum_{j \le M-k}p_j(r-k)z^{-j} + O(z^{r-M-1}) = z^r\sum_{N \le M}z^{-N}\sum_{k+j=N}Q_k(r)p_j(r-k) + O(z^{r-M-1}) = z^r + O(z^{r-M-1})$. This proves that the series is an asymptotic expansion of $z^r$. $\square$

The expansion of the falling power itself, on which that proof leans, is the last equation of the section.

**Theorem C1.1.2.6.59 (the generalized Stirling expansion of a falling power, TAOCP eq. 1.2.6(60)).** For a real number $r$ and an integer $m \ge 0$, as $z \to +\infty$,
$$z^{\underline r} = \sum_{k=0}^{m}\left[{r \atop r-k}\right](-1)^kz^{r-k} + O(z^{r-m-1}).$$

Node: TA7NQT3SKN · Lean: not yet stated

This is (44) for a real exponent with the sum cut at $m$, and here, unlike (59), the full series does not converge in general. For $r = \frac12$ the coefficients have absolute values about $3\times10^{12}$ at $k = 40$, $8\times10^{50}$ at $k = 80$ and $4\times10^{98}$ at $k = 120$; their $k$th roots, $2.05$, $4.33$ and $6.63$, grow roughly in proportion to $k$, so for each fixed $z$ the terms eventually grow. Only the truncated sum, with its error term, is a statement. The proof takes as input the asymptotic series for the logarithm of the gamma function with a shift, which is a standard result of analysis (Stirling's series with Bernoulli polynomials) and is cited here and not proved. For $a = 1$ it is the series behind Stirling's approximation, eq. 1.2.5(7). For $r = \frac12$ and $z = 100$ the coefficients $(-1)^k\left[{1/2 \atop 1/2-k}\right]$ are $1, \frac18, \frac{1}{128}, -\frac{5}{1024}$, and the sums $\sum_{k \le m}$ for $m = 0, 1, 2, 3$ are $10$, $10.0125$, $10.0125078125$ and $10.01250776367$. The exact value $\Gamma(101)/\Gamma(100.5)$ is $10.01250776361$, so three correction terms already fix ten digits.

*Proof.* The idea is to pass to logarithms, where the falling power becomes a difference of two values of $\ln\Gamma$ with a known asymptotic series, to exponentiate back, and then to identify the coefficients with the polynomials $P_k$ by looking at natural $r$. The input is: for fixed real $a$, as $z \to +\infty$, $\ln\Gamma(z+a) = (z + a - \frac12)\ln z - z + \frac12\ln 2\pi + \sum_{j=2}^{J}\frac{(-1)^jB_j(a)}{j(j-1)z^{j-1}} + O(z^{-J})$, where $B_j(a)$ is the Bernoulli polynomial. Take $a = 1$ and $a = 1 - r$ and subtract: $\ln\frac{\Gamma(z+1)}{\Gamma(z+1-r)} = r\ln z + \sum_{i=1}^{J}c_i(r)z^{-i} + O(z^{-J})$, where $c_i(r) = \frac{(-1)^{i+1}\left(B_{i+1}(1) - B_{i+1}(1-r)\right)}{(i+1)i}$ is a polynomial in $r$ of degree at most $i + 1$. Exponentiating a series of this kind, $z^{\underline r} = z^r\exp\left(\sum_ic_i(r)z^{-i}\right)$ has the form $z^r\sum_{k=0}^{m}p_k(r)z^{-k} + O(z^{r-m-1})$, where $p_k(r)$ is a finite sum of products $c_{i_1}\cdots c_{i_s}$ with $i_1 + \cdots + i_s = k$ and rational coefficients. Its degree is at most $\sum(i_t + 1) = k + s \le 2k$. So each $p_k$ is a polynomial of degree at most $2k$ in $r$. For an integer $r = n \ge 0$ the left side is the finite sum (44), $z^{\underline n} = \sum_k(-1)^k\left[{n \atop n-k}\right]z^{n-k}$, so by the uniqueness of the asymptotic coefficients $p_k(n) = (-1)^k\left[{n \atop n-k}\right] = (-1)^kP_k(n)$ for all integers $n \ge 0$. Two polynomials that agree at infinitely many points are equal, so $p_k = (-1)^kP_k$ and the expansion is the claim. $\square$

### Algorithms and programs

This section has no algorithm and no program. Its one procedure is the method of inversion of Example 5, done by hand; Gosper's algorithm, which decides whether a sum such as (36) has a closed form, lies outside the section.

### The exercises

Exercises 31 to 68 of Section 1.2.6 go with this file. Begin with exercises 36, 37 and 39, rated 10, which ask for sums along a row of Pascal's triangle and of the first Stirling triangle; exercise 38, rated HM30, asks for a sum of the same kind and shows how fast the difficulty rises. Exercises 54 and 55 are the matrix form of inversion: 54 inverts Pascal's triangle and 55 the two Stirling triangles, and doing 55 without looking at the proof of (47) is the best test of this file. Exercise 35 derives the recurrences (46) from the definitions alone, and exercise 64 gives the second kind its meaning as a count of partitions, which several explanations above quote.

The binomial theorem has relatives worth knowing. Exercises 32 and 33 carry it to rising and falling powers, and exercise 34 does the same for Abel's formula; exercises 50 to 52 return to Abel's formula (16), and are best read against the proof of the first file. Exercises 31, 47, 48, 49, 53 and 61 to 63 are further sums, good practice in choosing among the methods of both files before reaching for induction. Exercises 40 to 45 build the beta function and use it to give the coefficient a real lower index, and exercises 46, 67 and 68 estimate the size of the coefficients, which is what the analysis of algorithms needs most often. Exercise 56 introduces the combinatorial number system, 57 is Stirling's own generalization of the factorial, 58 proves the $q$-nomial theorem quoted after (40), 59 studies sequences that obey a binomial recurrence, 60 counts combinations with repetition, and 66 is an inequality on real numbers. Exercise 65, rated HM35, proves the convergence of (59) that is cited above; leave it for last.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.6-31 | 20 | ▶ M | K3 | not yet stated | X1, 1.2.6-31 |
| 1.2.6-32 | 20 | M | K1 | not yet stated | X1, 1.2.6-32 |
| 1.2.6-33 | 20 | M | K1 | not yet stated | X1, 1.2.6-33 |
| 1.2.6-34 | 23 | M | K1 | not yet stated | X1, 1.2.6-34 |
| 1.2.6-35 | 23 | M | K1 | not yet stated | X1, 1.2.6-35 |
| 1.2.6-36 | 10 | M | K3 | not yet stated | X1, 1.2.6-36 |
| 1.2.6-37 | 10 | M | K3 | not yet stated | X1, 1.2.6-37 |
| 1.2.6-38 | 30 | HM | K1 | not yet stated | X1, 1.2.6-38 |
| 1.2.6-39 | 10 | M | K3 | not yet stated | X1, 1.2.6-39 |
| 1.2.6-40 | 17 | HM | K1 | not yet stated | X1, 1.2.6-40 |
| 1.2.6-41 | 22 | HM | K1 | not yet stated | X1, 1.2.6-41 |
| 1.2.6-42 | 10 | HM | K2 | not yet stated | X1, 1.2.6-42 |
| 1.2.6-43 | 20 | HM | K1 | not yet stated | X1, 1.2.6-43 |
| 1.2.6-44 | 20 | HM | K1 | not yet stated | X1, 1.2.6-44 |
| 1.2.6-45 | 21 | HM | K2 | not yet stated | X1, 1.2.6-45 |
| 1.2.6-46 | 21 | ▶ M | K2 | not yet stated | X1, 1.2.6-46 |
| 1.2.6-47 | 21 | M | K1 | not yet stated | X1, 1.2.6-47 |
| 1.2.6-48 | 25 | ▶ M | K1 | not yet stated | X1, 1.2.6-48 |
| 1.2.6-49 | 20 | M | K2 | not yet stated | X1, 1.2.6-49 |
| 1.2.6-50 | 20 | M | K1 | not yet stated | X1, 1.2.6-50 |
| 1.2.6-51 | 21 | M | K1 | not yet stated | X1, 1.2.6-51 |
| 1.2.6-52 | 11 | HM | K1 | not yet stated | X1, 1.2.6-52 |
| 1.2.6-53 | 25 | M | K1 | not yet stated | X1, 1.2.6-53 |
| 1.2.6-54 | 21 | M | K2 | not yet stated | X1, 1.2.6-54 |
| 1.2.6-55 | 21 | M | K2 | not yet stated | X1, 1.2.6-55 |
| 1.2.6-56 | 20 | | K3 | not yet stated | X1, 1.2.6-56 |
| 1.2.6-57 | 22 | ▶ M | K1 | not yet stated | X1, 1.2.6-57 |
| 1.2.6-58 | 23 | M | K1 | not yet stated | X1, 1.2.6-58 |
| 1.2.6-59 | 25 | M | K1 | not yet stated | X1, 1.2.6-59 |
| 1.2.6-60 | 23 | ▶ M | K2 | not yet stated | X1, 1.2.6-60 |
| 1.2.6-61 | 25 | M | K2 | not yet stated | X1, 1.2.6-61 |
| 1.2.6-62 | 23 | ▶ M | K1 | not yet stated | X1, 1.2.6-62 |
| 1.2.6-63 | 30 | M | K1 | not yet stated | X1, 1.2.6-63 |
| 1.2.6-64 | 20 | ▶ M | K1 | not yet stated | X1, 1.2.6-64 |
| 1.2.6-65 | 35 | HM | K1 | not yet stated | X1, 1.2.6-65 |
| 1.2.6-66 | 30 | HM | K1 | not yet stated | X1, 1.2.6-66 |
| 1.2.6-67 | 20 | ▶ M | K1 | not yet stated | X1, 1.2.6-67 |
| 1.2.6-68 | 25 | M | K1 | not yet stated | X1, 1.2.6-68 |

### Lean

The Lean file for this section defines the two kinds of Stirling numbers as the unsigned numbers of Mathlib, and it proves the two recurrences of eq. (46) in the shifted form that Mathlib uses. Mathlib supplies the multinomial coefficient and the multinomial theorem, the expansion (45) of a power in falling powers for natural $x$, and the first column and the next diagonal of the first-kind triangle. It has no theorem for the inversion formulas (47), the polynomial behavior (57) or the duality (58), and no $q$-nomial coefficient, and its hypergeometric function covers only the case of (39) with two upper and one lower parameter. Eqs. (59) and (60) need the expansion of $\ln\Gamma$, which Mathlib does not have, so they cannot be stated in a form that is proved. So among the results of this file only the recurrences (46) are checked by machine, and everything else depends on the proofs given here.

### Notes and history

The inversion of Example 5 is an instance of what later literature calls binomial inversion: the relations $b_n = \sum_k\binom{n}{k}a_k$ and $a_n = \sum_k\binom{n}{k}(-1)^{n-k}b_k$ are equivalent, and eq. (33) is the identity behind it. The Stirling inversion (47) is its analogue for the two triangles.

Abraham de Moivre found the multinomial theorem (42) in a paper of 1697. The name $q$-nomial coefficient in (40) is the book's, and the same numbers are called Gaussian binomial coefficients, after Gauss. Hypergeometric series (39) go back to Euler and to Gauss, who gave them the notation $F$ in 1812. The method of Gosper (1978) and of Zeilberger (1990) for sums of hypergeometric terms is explained in the book of Petkovsek, Wilf and Zeilberger, *A = B*, of 1996.

The two kinds of Stirling numbers are named after James Stirling, who introduced the second kind in the *Methodus Differentialis* of 1730 for the expansion (45). The notation with brackets and braces is that of Jovan Karamata (1935). The asymptotic behavior of the numbers for large $n$ was studied by L. Moser and M. Wyman (1958) and later by N. M. Temme, H. S. Wilf and H.-K. Hwang. The duality (58) is hidden in Stirling's own treatment.
