---
title: Generating functions, their operations and the table of series
follows: "1.2.9"
nodes: [TA07MBSY30, TANA9671WF, TAEPGHJ1Y5, TA059AA1H6, TAT7S423VY, TAJBVBEXFN, TAQ6GWNMKX, TA8DWZ3VPQ, TA54TKPC2N, TA6JYSV9R7, TARXNJTW3G, TA5Q2B1361, TA8FPN2QPA, TA2DNG0JNM, TATED5YGAF, TACR2S4P0N, TAXVG6PSGJ, TANVNW1BVM, TARVM5FZ9C, TAZ98BYBEG, TA4DCTDG01, TARSKE6CZN, TAZVKN94SN, TA93N0K6KQ, TAXQBKD1NT, TAGPCNSJ3Z, TAHV8R3EM0, TAYPTWYHRJ, TA03QCETCT, TAHZ4TRZBF, TAPN7720F9, TA5HXMXEAY, TAN3JGMDYC, TAT8F54AWF, TAZJA16JA6, TAZRSZ59NG, TAWHSX3VCR, TAYSX7K3S7, TA27DQ7W0M]
sources: []
reads_with: []
requires: [P1, P2, P3, P5, C1.1.2.6, C1.1.2.8]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Generating functions, their operations and the table of series

### Overview

A recurrence says how a sequence $a_0, a_1, a_2, \ldots$ grows, but it hides the sequence behind a chain of earlier terms. Section 1.2.9 gives the way out: write the terms as the coefficients of one power series $G(z) = \sum a_n z^n$, and the recurrence becomes an equation for $G$ that ordinary algebra can solve. For that the section needs a dictionary between operations on sequences (sums, shifts, convolutions, multiplication of the $n$th term by $c^n$ or by $n$, division by $n$) and operations on series (sum, product with a power of $z$, product, the change $z \to cz$, the derivative, the integral). It needs a short table of series, among them the binomial series, the exponential, the logarithm and the series of the Stirling and Bernoulli numbers, and a way to read off one coefficient, Cauchy's integral. The long example at the end finds the sum $h_m$ of all products of $m$ of the numbers $x_1, \ldots, x_n$, repeats allowed, as a polynomial in the power sums $S_j = \sum x_k^j$. The binomial coefficients of Section 1.2.6, the harmonic numbers of Section 1.2.7 and the Fibonacci numbers of Section 1.2.8 are the main sources of examples.

### The ideas

Two series are equal exactly when all their coefficients are equal, so a series is nothing more than a sequence written in a form that can be multiplied, and an identity between series is an identity between sequences. The gain is greatest when the sequence is defined inductively, because then the series often satisfies a short equation that a few lines of algebra solve.

None of this needs convergence. A formal power series is a sequence of coefficients together with the sum and product defined by the rules for polynomials, and every identity of the operations below, and of the end of the section, is an identity between formal series. For a real or complex $z$ the same identity holds as an identity between numbers whenever all the series involved converge, which they do for $|z|$ small enough. Two facts about convergence are enough: if a series converges at $z_0$, it converges for every $|z| < |z_0|$, and it converges at some $z \ne 0$ exactly when $\sqrt[n]{|a_n|}$ is bounded. The section remarks that convergence is of little help in finding a solution, since a solution found by manipulation can be checked in another way, and the proofs here follow that stance.

Each operation on sequences has a partner on series, and each partner is verified by looking at one coefficient. Adding sequences adds the series. Shifting the index multiplies by a power of $z$. A convolution of two sequences is the product of the series. The factor $c^n$ in the $n$th term is the change $z \to cz$, the factor $n$ is the operator $z\,d/dz$, and division by $n$ is an integral. Because of this dictionary a sum such as $\sum_{k \le n} a_k$ becomes the product with $1/(1-z)$, and a statement about all $n$ at once becomes one equation between functions.

The table of series is the working set, and its entries are not independent. Each is obtained from earlier ones: the exponential from a differential equation, the Stirling series from their recurrences, and the series with a more general exponent from Lagrange's theorem. The proofs below keep to that order, so that later entries use only earlier ones.

### Definitions, results and proofs

The first thing to fix is what a generating function is, and the answer is almost a tautology; its content lies in what can be done with it afterwards.

**Definition C1.1.2.9.1 (the generating function of a sequence, TAOCP eq. 1.2.9(1)).** For a sequence $\langle a_n \rangle = a_0, a_1, a_2, \ldots$ of numbers, its generating function is the series

$$G(z) = a_0 + a_1 z + a_2 z^2 + \cdots = \sum_{n \ge 0} a_n z^n.$$

Node: TA07MBSY30 · Lean: `TAOCP.ogf`, `TAOCP.S1_2_9.eq1`

Because two series are equal when all coefficients agree, the map from sequences to series is one to one, since $[z^n]G = a_n$ by definition of equality, and $G$ carries the sequence and nothing else. Series are added and multiplied by the rules for polynomials, so they form a ring, and a series with constant term $1$ has an inverse in that ring. The Fibonacci numbers $0, 1, 1, 2, 3, 5, \ldots$ give the series $z + z^2 + 2z^3 + 3z^4 + 5z^5 + \cdots = z/(1 - z - z^2)$ of Section 1.2.8, a first example where a sequence with a recurrence has a series with a closed form.

The first operation is the simplest, and it says that the passage from sequences to series respects linear combinations.

**Theorem C1.1.2.9.2 (addition, TAOCP eq. 1.2.9(2)).** Let $G$ and $H$ be the generating functions of $\langle a_n \rangle$ and $\langle b_n \rangle$, and let $\alpha, \beta$ be numbers. Then

$$\alpha \sum_{n \ge 0} a_n z^n + \beta \sum_{n \ge 0} b_n z^n = \sum_{n \ge 0} (\alpha a_n + \beta b_n) z^n.$$

Node: TANA9671WF · Lean: `TAOCP.S1_2_9.eq2`

A sequence built as a combination of simpler sequences therefore has a series built as the same combination of their series. For $\langle 2^n + 3^n \rangle = 2, 5, 13, 35, 97, \ldots$ the series is $\frac1{1-2z} + \frac1{1-3z} = \frac{2 - 5z}{1 - 5z + 6z^2}$, which begins $2 + 5z + 13z^2 + 35z^3 + 97z^4$; the rational form is what a closed formula for the sequence will later be read from (exercise 1.2.9-1).

*Proof.* Multiplying a series by a number multiplies each coefficient, and adding two series adds coefficients, so the coefficient of $z^n$ on the left is $\alpha a_n + \beta b_n$. $\square$

Shifts come next, since a recurrence relates a term to terms with smaller index, and a shift of index must have a counterpart in the series.

**Theorem C1.1.2.9.3 (shift to the right, TAOCP eq. 1.2.9(3)).** For each integer $m \ge 0$,

$$z^m \sum_{n \ge 0} a_n z^n = \sum_{n \ge m} a_{n-m} z^n.$$

Node: TAEPGHJ1Y5 · Lean: `TAOCP.S1_2_9.eq3`

A product with $z^m$ puts $m$ zeros in front of the sequence; reading $a_n$ as $0$ for $n < 0$, the right side becomes a sum over all $n \ge 0$. For the constant sequence, $z^2/(1-z) = z^2 + z^3 + z^4 + \cdots$ is the series of $0, 0, 1, 1, 1, \ldots$.

*Proof.* The idea is only a renaming of the index. The term $a_k z^k$ becomes $a_k z^{k+m}$. With $n = k + m$, which ranges over $n \ge m$, the term is $a_{n-m} z^n$. $\square$

**Theorem C1.1.2.9.4 (shift to the left, TAOCP eq. 1.2.9(4)).** For each integer $m \ge 0$, the series $(G(z) - a_0 - \cdots - a_{m-1} z^{m-1})/z^m$ generates $a_m, a_{m+1}, \ldots$, that is,

$$z^{-m} \sum_{n \ge m} a_n z^n = \sum_{n \ge 0} a_{n+m} z^n.$$

Node: TA059AA1H6 · Lean: `TAOCP.S1_2_9.eq4`

The left shift discards the first $m$ terms, and it is the step that turns a recurrence into an equation for $G$. Take $G = 1/(1-z)$ and $m = 2$: then $(1/(1-z) - 1 - z)/z^2 = z^2/((1-z)z^2) = 1/(1-z)$, which says that dropping two terms from $1, 1, 1, \ldots$ leaves the same sequence.

*Proof.* Again the index is renamed. The term $a_n z^n$ with $n \ge m$ becomes $a_n z^{n-m}$, and with $k = n - m \ge 0$ it is $a_{k+m} z^k$. $\square$

With the two shifts available, the first series of the table can be derived by the method that the rest of the section repeats: shift, combine, solve.

**Theorem C1.1.2.9.5 (the geometric series, TAOCP eq. 1.2.9(5)).**

$$\frac1{1-z} = 1 + z + z^2 + \cdots.$$

Node: TAT7S423VY · Lean: `TAOCP.S1_2_9.eq5`

This is the series of the constant sequence $1, 1, 1, \ldots$ and the most used entry of the table. The change $z \to cz$ turns it into the series $1/(1 - cz)$ of $1, c, c^2, \ldots$. For $z = \frac12$ the partial sums of $1 + \frac12 + \frac14 + \cdots$ approach $2 = 1/(1 - \frac12)$, and for $c = 3$ the series is $1/(1 - 3z) = 1 + 3z + 9z^2 + \cdots$.

*Proof.* The idea is to shift the series and subtract it from itself. Let $G$ be the series of $1, 1, 1, \ldots$. By eq. (3), $zG$ is the series of $0, 1, 1, \ldots$, so $(1 - z)G$ has the coefficients $1, 0, 0, \ldots$ and $(1 - z)G = 1$. The series $1 - z$ has constant term $1$, so it has an inverse, and that inverse is $G$. $\square$

Products are the heart of the matter, because they turn the interplay of several sequences into one series.

**Theorem C1.1.2.9.6 (the product of two series, TAOCP eq. 1.2.9(6)).** The product $G(z)H(z)$ of the generating functions of $\langle a_n \rangle$ and $\langle b_n \rangle$ is the generating function of $\langle c_n \rangle$ with

$$c_n = \sum_{k=0}^n a_k b_{n-k}.$$

Node: TAJBVBEXFN · Lean: `TAOCP.S1_2_9.eq6`

The sequence $c$ is the convolution of $a$ and $b$, and the rule is the definition of the product of polynomials. Eq. (3) is the special case in which $b$ is $0, \ldots, 0, 1, 0, \ldots$. With $a_n = b_n = F_n$ the coefficient is $c_6 = 20$ (Section 1.2.8), and with $a_n = b_n = 1$ it is $c_n = n + 1$, so $1/(1-z)^2 = \sum (n+1) z^n$.

*Proof.* Each product $a_i z^i \cdot b_j z^j$ has degree $i + j$, so the coefficient of $z^n$ collects the products $a_i b_j$ with $i + j = n$. These pairs are $(k, n-k)$ for $0 \le k \le n$, and the sum over them is $c_n$. $\square$

One case of the product occurs so often that it earns a statement: multiplication by $1/(1-z)$.

**Theorem C1.1.2.9.7 (partial sums, TAOCP eq. 1.2.9(7)).**

$$\frac1{1-z} G(z) = a_0 + (a_0 + a_1) z + (a_0 + a_1 + a_2) z^2 + \cdots.$$

Node: TAQ6GWNMKX · Lean: `TAOCP.S1_2_9.eq7`

Division by $1 - z$ therefore means taking a running total. For $a_n = n$ the series is $z/(1-z)^2$, and dividing once more by $1 - z$ gives $z/(1-z)^3$ with coefficients $0, 1, 3, 6, 10, \ldots$, which are the running totals $0,\ 0+1,\ 0+1+2,\ 0+1+2+3, \ldots$.

*Proof.* By eq. (5), $1/(1-z)$ has all coefficients equal to $1$, and eq. (6) with $b_k = 1$ gives $c_n = \sum_{k=0}^n a_k$. $\square$

The same argument extends from two factors to any finite number, and then, under a condition that keeps each coefficient a finite sum, to infinitely many.

**Theorem C1.1.2.9.8 (a product of three series, TAOCP eq. 1.2.9(8)).** The product $F(z) G(z) H(z)$ of the series of $\langle a_n \rangle$, $\langle b_n \rangle$, $\langle c_n \rangle$ is the series of $\langle d_n \rangle$ with

$$d_n = \sum_{\substack{i, j, k \ge 0 \\ i + j + k = n}} a_i b_j c_k.$$

Node: TA8DWZ3VPQ · Lean: `TAOCP.S1_2_9.eq8`

The coefficient picks one term from each factor with the exponents adding to $n$. If all three sequences are $1, 1, 1, \ldots$, then $d_n$ counts the triples of nonnegative integers with sum $n$; for $n = 3$ there are $10$, and indeed $[z^3](1-z)^{-3} = \binom52 = 10$.

*Proof.* Group the product as $F \cdot (GH)$ and use eq. (6) twice. The coefficient of $z^n$ in $F \cdot (GH)$ is $\sum_{i + m = n} a_i e_m$ with $e_m = \sum_{j + k = m} b_j c_k$. Substituting $e_m$ gives a double sum over all $(i, j, k)$ with $i + j + k = n$, and each triple occurs once. $\square$

**Theorem C1.1.2.9.9 (a product of many series, TAOCP eq. 1.2.9(9)).** Let $a_{j0}, a_{j1}, \ldots$ be sequences for $j = 0, 1, 2, \ldots$ such that the product makes sense, which is so when $a_{j0} = 1$ and $a_{jk} = 0$ for $0 < k < j$ (or for another condition that makes each coefficient a finite sum). Then

$$\prod_{j \ge 0} \sum_{k \ge 0} a_{jk} z^k = \sum_{n \ge 0} z^n \sum_{\substack{k_0, k_1, \ldots \ge 0 \\ k_0 + k_1 + \cdots = n}} a_{0 k_0} a_{1 k_1} \cdots.$$

Node: TA54TKPC2N · Lean: `TAOCP.S1_2_9.eq9`

The rule is that of three factors: choose a term from each factor so that the degrees add to $n$. The condition makes each coefficient a finite sum, since factor $j$ differs from $1$ only from degree $j$ on. As an example, the product $\prod_{j \ge 1} (1 + z^j)$ has $a_{j0} = a_{jj} = 1$ and all other $a_{jk} = 0$, so the coefficient of $z^n$ counts the ways to write $n$ as a sum of distinct positive integers. For $n = 6$ they are $6$, $5+1$, $4+2$ and $3+2+1$, four in all, and the expansion begins $1 + z + z^2 + 2z^3 + 2z^4 + 3z^5 + 4z^6 + 5z^7 + \cdots$.

*Proof.* The idea is that for a fixed $n$ the infinite product is really a finite one. Only the factors with $j \le n$ can contribute to the coefficient of $z^n$ by a term other than $a_{j0} = 1$, so the infinite product has the same coefficient of $z^n$ as the product of the first $n + 1$ factors. For a finite product, the formula follows from the proof of eq. (8) by induction on the number of factors. $\square$

Binomial coefficients enter when a recurrence carries them, and the series to use then is not the ordinary one.

**Definition C1.1.2.9.10 (the binomial convolution, TAOCP eq. 1.2.9(10)).** The binomial convolution of $\langle a_n \rangle$ and $\langle b_n \rangle$ is the sequence

$$c_n = \sum_k \binom nk a_k b_{n-k}.$$

Node: TA6JYSV9R7 · Lean: `TAOCP.S1_2_9.eq11`

The sum has $n + 1$ terms, because the binomial coefficient is $0$ outside $0 \le k \le n$. With $a_n = b_n = 1$ it gives $c_n = \sum_k \binom nk = 2^n$. With $a = b = \langle 1, 1, 2, 5 \rangle$, the first four terms of a sequence, it gives $c_3 = 1 \cdot 5 + 3 \cdot 1 \cdot 2 + 3 \cdot 2 \cdot 1 + 5 \cdot 1 = 22$. The theorem that follows says which series turns this convolution into a product.

**Theorem C1.1.2.9.11 (the product of exponential generating functions, TAOCP eq. 1.2.9(11)).** If $c_n$ is given by eq. (10), then

$$\Bigl( \sum_n \frac{a_n}{n!} z^n \Bigr) \Bigl( \sum_n \frac{b_n}{n!} z^n \Bigr) = \sum_n \frac{c_n}{n!} z^n.$$

Node: TARXNJTW3G · Lean: `TAOCP.S1_2_9.eq11`

The series $\sum a_n z^n/n!$ is the exponential generating function of $\langle a_n \rangle$, and the theorem says that the product of two such series is the exponential generating function of the binomial convolution (exercise 1.2.9-2). With $a_n = b_n = 1$ both series are $e^z$, and $e^z e^z = e^{2z} = \sum 2^n z^n/n!$, so $c_n = 2^n$, as computed above.

*Proof.* The idea is that the factorials in the definition absorb the binomial coefficient. By eq. (6) the coefficient of $z^n$ in the product is $\sum_{k=0}^n \frac{a_k}{k!} \frac{b_{n-k}}{(n-k)!}$. Since $\frac{1}{k!(n-k)!} = \frac1{n!} \binom nk$, the sum equals $\frac1{n!} \sum_k \binom nk a_k b_{n-k} = c_n / n!$. $\square$

Substituting $-z$ for $z$ multiplies the term of degree $n$ by $(-1)^n$, and this can be used to separate even and odd terms.

**Theorem C1.1.2.9.12 (even and odd terms, TAOCP eq. 1.2.9(12)).**

$$\tfrac12 (G(z) + G(-z)) = a_0 + a_2 z^2 + a_4 z^4 + \cdots, \qquad \tfrac12 (G(z) - G(-z)) = a_1 z + a_3 z^3 + a_5 z^5 + \cdots.$$

Node: TA5Q2B1361 · Lean: `TAOCP.S1_2_9.eq12_even`, `TAOCP.S1_2_9.eq12_odd`

The odd terms change sign under $z \to -z$ and the even terms do not, so the half sum keeps the even terms and the half difference keeps the odd ones. For $G = 1/(1-z)$ one gets $\frac12 (\frac1{1-z} + \frac1{1+z}) = \frac1{1-z^2} = 1 + z^2 + z^4 + \cdots$ and $\frac12 (\frac1{1-z} - \frac1{1+z}) = \frac z{1-z^2} = z + z^3 + \cdots$.

*Proof.* Since $G(-z) = \sum (-1)^n a_n z^n$, the coefficient of $z^n$ in $G(z) + G(-z)$ is $a_n (1 + (-1)^n)$, which is $2a_n$ for even $n$ and $0$ for odd $n$. In the difference the coefficient is $a_n (1 - (-1)^n)$, which is $0$ for even and $2a_n$ for odd $n$. $\square$

Two classes of terms are the case $m = 2$ of a more general selection, by residue class of the index modulo $m$, and the tool is the sum over roots of unity.

**Theorem C1.1.2.9.13 (terms in one residue class, TAOCP eq. 1.2.9(13)).** Let $m \ge 1$ and $\omega = e^{2\pi i / m}$. For $0 \le r < m$,

$$\sum_{\substack{n \ge 0 \\ n \bmod m = r}} a_n z^n = \frac1m \sum_{0 \le k < m} \omega^{-kr} G(\omega^k z).$$

Node: TA8FPN2QPA · Lean: `TAOCP.S1_2_9.eq13`

The key is that the sum of a power of $\omega$ over all $m$th roots of unity is $m$ when the exponent is a multiple of $m$ and $0$ otherwise, so the sum keeps exactly the terms with $n \equiv r$. For $m = 3$ and $r = 1$, with $\omega = -\frac12 + \frac{\sqrt3}2 i$, the series $a_1 z + a_4 z^4 + a_7 z^7 + \cdots$ equals $\frac13 (G(z) + \omega^{-1} G(\omega z) + \omega^{-2} G(\omega^2 z))$ (exercise 1.2.9-14). To test the formula, take $G = 1/(1-z)$, $m = 3$, $r = 1$ and $z = \frac12$: the left side is $z/(1 - z^3) = 0.571429$, and evaluating the right side with complex arithmetic gives $0.571429$ as well.

*Proof.* Because $G(\omega^k z)$ contains the term $a_n \omega^{kn} z^n$, the coefficient of $z^n$ on the right is $a_n \cdot \frac1m \sum_{k=0}^{m-1} \omega^{k(n - r)}$. If $m \mid n - r$, then $\omega^{n - r} = 1$ and the sum is $m$. Otherwise $q = \omega^{n-r} \ne 1$ and $q^m = 1$, so $\sum_{k=0}^{m-1} q^k = (q^m - 1)/(q - 1) = 0$. Hence the coefficient is $a_n$ if $n \equiv r \pmod m$ and $0$ otherwise. $\square$

The operations so far act on coefficients one at a time. Calculus supplies two more, which change the coefficients by factors depending on the index.

**Theorem C1.1.2.9.14 (the derivative, TAOCP eq. 1.2.9(14)).**

$$G'(z) = a_1 + 2a_2 z + 3a_3 z^2 + \cdots = \sum_{k \ge 0} (k+1) a_{k+1} z^k.$$

Node: TA2DNG0JNM · Lean: `TAOCP.S1_2_9.eq14`, `TAOCP.S1_2_9.eq14_mul_X`

The derivative is taken term by term, and it obeys $(GH)' = G'H + GH'$. Since $zG'(z)$ generates $\langle n a_n \rangle$, multiplying the $n$th term by a polynomial in $n$ amounts to applying a differential operator to $G$. From $G = 1/(1-z)$ one gets $G' = 1/(1-z)^2$ with coefficients $k+1$, as in eq. (16), and $zG' = z/(1-z)^2$ generates $\langle n \rangle = 0, 1, 2, 3, \ldots$.

*Proof.* The term $a_n z^n$ has derivative $n a_n z^{n-1}$, and only $n \ge 1$ matters because the constant term goes to $0$. The renaming $k = n - 1$ gives the form of the theorem. $\square$

**Theorem C1.1.2.9.15 (the integral, TAOCP eq. 1.2.9(15)).**

$$\int_0^z G(t)\,dt = a_0 z + \tfrac12 a_1 z^2 + \tfrac13 a_2 z^3 + \cdots = \sum_{k \ge 1} \frac1k a_{k-1} z^k.$$

Node: TATED5YGAF · Lean: `TAOCP.S1_2_9.eq15`, `TAOCP.S1_2_9.integral`, `TAOCP.S1_2_9.derivative_integral`

The integral is again taken term by term; it has constant term $0$ and divides the coefficient of $z^k$ by $k$. The derivative of the integral of $G$ is $G$, and the integral of $G'$ is $G - a_0$, so integration undoes differentiation on series with constant term $0$. The integral of $1/(1-z)$ has the terms $z + \frac12 z^2 + \frac13 z^3 + \cdots$, which is eq. (17).

*Proof.* The integral of $t^{n}$ from $0$ to $z$ is $z^{n+1}/(n+1)$. With $k = n + 1$ the term $a_{k-1} t^{k-1}$ becomes $a_{k-1} z^k / k$. $\square$

Differentiating the geometric series gives the first series with a polynomial coefficient.

**Theorem C1.1.2.9.16 (the series of $1/(1-z)^2$, TAOCP eq. 1.2.9(16)).**

$$\frac1{(1-z)^2} = 1 + 2z + 3z^2 + \cdots = \sum_{k \ge 0} (k+1) z^k.$$

Node: TACR2S4P0N · Lean: `TAOCP.S1_2_9.eq16`, `TAOCP.S1_2_9.eq16_derivative`

The series is the derivative of eq. (5), and also its square: the number of pairs $(i, j)$ with $i + j = k$ is $k + 1$. The coefficients for $k = 0, \ldots, 4$ are $1, 2, 3, 4, 5$, and at $z = \frac12$ the series is $\sum (k+1) 2^{-k} = 4 = 1/(1 - \frac12)^2$.

*Proof.* The derivative of $\sum z^k$ is $\sum (k+1) z^k$ by eq. (14), so it remains to see that the derivative of $(1-z)^{-1}$ is $(1-z)^{-2}$. Differentiate the identity $(1 - z) \cdot (1-z)^{-1} = 1$ by the product rule: $-(1-z)^{-1} + (1-z)((1-z)^{-1})' = 0$, hence $((1-z)^{-1})' = (1-z)^{-2}$. $\square$

Integration gives the logarithm, the second basic series, and a division by $1 - z$ afterwards gives the harmonic numbers.

**Theorem C1.1.2.9.17 (the logarithm of $1/(1-z)$, TAOCP eq. 1.2.9(17)).**

$$\ln \frac1{1-z} = z + \tfrac12 z^2 + \tfrac13 z^3 + \cdots = \sum_{k \ge 1} \frac1k z^k.$$

Node: TAXVG6PSGJ · Lean: `TAOCP.S1_2_9.lnInvOneSub`, `TAOCP.S1_2_9.eq17`, `TAOCP.S1_2_9.eq17_real`

The logarithm of a series with constant term $1$ is the series with constant term $0$ whose derivative is $G'/G$. For $G = 1/(1-z)$ this derivative is $1/(1-z)$, so the logarithm is the integral of eq. (5). At $z = \frac12$ the value is $\ln 2 = 0.693147$, and the first four terms of the series already give $0.6823$.

*Proof.* The idea is that two series with the same constant term and the same derivative are equal. Since $\ln \frac1{1-z} = -\ln (1-z)$ and the derivative of $\ln (1-z)$ is $-1/(1-z)$, the left side has derivative $\frac{1}{1-z}$. By eq. (15) the integral of $\sum z^n$ is $\sum z^{k}/k$, which also has derivative $1/(1-z)$. Both sides have constant term $0$, so they are equal. $\square$

**Theorem C1.1.2.9.18 (the harmonic numbers, TAOCP eq. 1.2.9(18)).**

$$\frac1{1-z} \ln \frac1{1-z} = z + \tfrac32 z^2 + \tfrac{11}6 z^3 + \cdots = \sum_{k \ge 0} H_k z^k.$$

Node: TANVNW1BVM · Lean: `TAOCP.S1_2_9.eq18`

The coefficients of the logarithm are $1/k$, and dividing by $1 - z$ forms their running totals, which are the harmonic numbers of Section 1.2.7. The first coefficients are $H_1 = 1$, $H_2 = \frac32$, $H_3 = \frac{11}6$ and $H_4 = \frac{25}{12}$.

*Proof.* By eq. (7), the product with $1/(1-z)$ has the coefficient $\sum_{j=1}^k 1/j$ by eq. (17), which is $H_k$, with $H_0 = 0$. $\square$

The third basic series generalizes the geometric series from the exponent $-1$ to any exponent.

**Theorem C1.1.2.9.19 (the binomial series, TAOCP eq. 1.2.9(19)).** For each number $r$,

$$(1 + z)^r = 1 + rz + \frac{r(r-1)}2 z^2 + \cdots = \sum_{k \ge 0} \binom rk z^k.$$

Node: TARVM5FZ9C · Lean: `TAOCP.S1_2_9.eq19`, `TAOCP.S1_2_9.eq19_real`

For a nonnegative integer $r$ the series is the polynomial of the binomial theorem. For other $r$ it is infinite and defines $(1+z)^r$ as a series, with $\binom rk = r(r-1) \cdots (r-k+1)/k!$ as in Section 1.2.6, and it converges for $|z| < 1$. With $r = \frac12$ one gets $\sqrt{1 + z} = 1 + \frac12 z - \frac18 z^2 + \frac1{16} z^3 - \cdots$; at $z = 0.21$ the first four terms give $1 + 0.105 - 0.0055125 + 0.000579 = 1.100066$, which is close to $\sqrt{1.21} = 1.1$.

*Proof.* The idea is to show that the series satisfies the differential equation that $(1+z)^r$ satisfies, and that this fixes it. Let $B(z) = \sum \binom rk z^k$. By eq. (14) the coefficient of $z^k$ in $(1 + z) B'(z)$ is $(k+1) \binom r{k+1} + k \binom rk$. Since $(k+1) \binom r{k+1} = (r - k) \binom rk$, this equals $r \binom rk$, so $(1+z) B' = r B$. For $|z| < 1$ the function $f(z) = (1 + z)^{-r} B(z)$ has derivative $-r (1+z)^{-r-1} B + (1+z)^{-r} B' = (1+z)^{-r-1} ((1+z) B' - r B) = 0$, so $f(z) = f(0) = 1$, that is $B(z) = (1+z)^r$. $\square$

When $r$ is a negative integer the coefficients can be written with positive entries, and this form is the one used in counting.

**Theorem C1.1.2.9.20 (a negative power of $1 - z$, TAOCP eq. 1.2.9(20)).** For each integer $n \ge 0$,

$$\frac1{(1-z)^{n+1}} = \sum_{k \ge 0} \binom{-n-1}k (-z)^k = \sum_{k \ge 0} \binom{n+k}n z^k.$$

Node: TAZ98BYBEG · Lean: `TAOCP.S1_2_9.eq20`

This is eq. (19) with $r = -n - 1$ and $z$ replaced by $-z$, and the rule for negating the upper index (Section 1.2.6) turns the coefficient into a binomial coefficient with positive entries. For $n = 0$ it is eq. (5), and for $n = 1$ it is eq. (16). The coefficient $\binom{n+k}n$ counts the ways to write $k$ as an ordered sum of $n + 1$ nonnegative integers, which agrees with the expansion of a product of $n+1$ geometric series. For $n = 2$ it gives $\binom{2+k}2 = 1, 3, 6, 10, 15, \ldots$, so $1/(1-z)^3 = 1 + 3z + 6z^2 + 10z^3 + 15z^4 + \cdots$.

*Proof.* Put $r = -n - 1$ and replace $z$ by $-z$ in eq. (19); the coefficient of $z^k$ is $\binom{-n-1}k (-1)^k$. The rule of negation says $\binom{-n-1}k = (-1)^k \binom{n+k}k$, and $\binom{n+k}k = \binom{n+k}n$ by symmetry. $\square$

The next series shows how far the binomial theorem can be bent: the exponent $r$ is kept, but the base is replaced by the solution of an equation.

**Theorem C1.1.2.9.21 (the generalized binomial series, TAOCP eq. 1.2.9(21)).** Let $t$ be a number and $x$ the continuous function of $z$ with $x^{t+1} = x^t + z$ and $x = 1$ at $z = 0$. Then for each number $r$,

$$x^r = 1 + rz + \frac{r(r - 2t - 1)}2 z^2 + \cdots = \sum_{k \ge 0} \binom{r - kt}k \frac r{r - kt} z^k.$$

Node: TA4DCTDG01 · Lean: not yet stated

For $t = 0$ the series is eq. (19). For $k \ge 1$ the coefficient is read as $\frac rk \binom{r - kt - 1}{k - 1}$, which is the same number when $r \ne kt$ and the correct value when $r = kt$. The book proves the identity in exercise 1.2.6-25; the proof below is a different one, through Lagrange's theorem, which in turn rests on Cauchy's formula, eq. (32). As an example, take $t = 1$, so that $x^2 = x + z$ and $x = \frac12 (1 + \sqrt{1 + 4z})$. For $r = 3$ one finds $x^3 = x \cdot x^2 = x^2 + zx = x + z + zx$, and expanding gives $1 + 3z + 0 z^2 + z^3 - 3z^4 + 9z^5 - \cdots$. The formula gives the coefficients $\frac3k \binom{2 - k}{k-1}$: $k = 1$ gives $3 \binom 10 = 3$; $k = 2$ gives $\frac32 \binom 01 = 0$; $k = 3$ gives $1 \cdot \binom{-1}2 = 1$; and $k = 4$ gives $\frac34 \binom{-2}3 = \frac34 \cdot (-4) = -3$. The case $k = 3$ has $r = kt$, where the quotient $r/(r - kt)$ is undefined, and the form $\frac rk \binom{r - kt - 1}{k-1}$ still gives the right coefficient $1$.

*Proof.* The idea is to move the equation for $x$ into the form $w = z \varphi(w)$, to which Lagrange's theorem applies. Put $x = 1 + w$. The equation becomes $(1 + w)^t w = z$, that is $w = z \varphi(w)$ with $\varphi(w) = (1 + w)^{-t}$. Lagrange's theorem, proved below, says that for each series $H(w)$ and each $k \ge 1$, $[z^k] H(w(z)) = \frac1k [w^{k-1}] H'(w) \varphi(w)^k$. Take $H(w) = (1+w)^r$. Then $H' \varphi^k = r (1+w)^{r - 1 - tk}$, and by eq. (19), $[w^{k-1}] (1+w)^{r-1-tk} = \binom{r - 1 - tk}{k-1}$. So $[z^k] x^r = \frac rk \binom{r - kt - 1}{k-1}$. For $r \ne kt$ the identity $\binom{s}{k} = \frac sk \binom{s-1}{k-1}$ with $s = r - kt$ turns this into $\binom{r-kt}k \frac r{r-kt}$.

It remains to prove Lagrange's theorem. Let $w(z)$ be the series with $w = z \varphi(w)$ and $\varphi(0) \ne 0$; it exists and is unique, because the coefficients can be solved for one at a time. For $z$ small, the map $z \mapsto w$ has $w(z) = z \varphi(0) + \cdots$ and is one to one near $0$. By eq. (32), $[z^k] H(w(z)) = \frac1{2\pi i} \oint H(w(z)) z^{-k-1} dz$. Change the variable to $w$, with $z = w/\varphi(w)$ and $dz = (1/\varphi - w \varphi'/\varphi^2) dw$. The integral becomes $\frac1{2\pi i} \oint H \varphi^k w^{-k-1} dw - \frac1{2\pi i} \oint H w^{-k} \varphi^{k-1} \varphi' dw$ over a small circle in $w$. In the second integral $\varphi^{k-1} \varphi' dw = \frac1k d(\varphi^k)$, and an integration by parts on a closed curve gives $-\frac1k \oint H w^{-k} d(\varphi^k) = \frac1k \oint \varphi^k (H' w^{-k} - k H w^{-k-1}) dw$. The term with $H w^{-k-1}$ cancels the first integral. What remains is $\frac1{2\pi i} \cdot \frac1k \oint H' \varphi^k w^{-k} dw = \frac1k [w^{k-1}] H' \varphi^k$. $\square$

Now the exponential, the series on which the whole second half of the table rests.

**Theorem C1.1.2.9.22 (the exponential series, TAOCP eq. 1.2.9(22)).**

$$e^z = 1 + z + \frac1{2!} z^2 + \cdots = \sum_{k \ge 0} \frac{z^k}{k!}.$$

Node: TARSKE6CZN · Lean: `TAOCP.S1_2_9.eq22`, `TAOCP.S1_2_9.eq22_real`

The exponential is the exponential generating function of $1, 1, 1, \ldots$ and equals its own derivative, and the rule $e^{a z} e^{b z} = e^{(a+b)z}$ is eq. (11) applied to powers. At $z = 1$ the partial sums $1 + 1 + \frac12 + \frac16 + \frac1{24} + \frac1{120} = 2.71667$ approach $e = 2.71828$.

*Proof.* The function $e^z$ is the solution of $y' = y$ with $y(0) = 1$. Write $y = \sum c_k z^k$. By eq. (14), $(k+1) c_{k+1} = c_k$ and $c_0 = 1$, so $c_k = 1/k!$ by induction on $k$. $\square$

Powers of $e^z - 1$ and of the logarithm lead to the Stirling numbers, and in both cases the proof compares two sequences that satisfy the same differential recurrence.

**Theorem C1.1.2.9.23 (the powers of $e^z - 1$, TAOCP eq. 1.2.9(23)).** For each integer $n \ge 0$,

$$(e^z - 1)^n = z^n + \frac1{n+1} \Bigl\{ {n+1 \atop n} \Bigr\} z^{n+1} + \cdots = n! \sum_k \Bigl\{ {k \atop n} \Bigr\} \frac{z^k}{k!}.$$

Node: TAZVKN94SN · Lean: `TAOCP.S1_2_9.eq23`, `TAOCP.S1_2_9.coeff_exp_sub_one_pow`

The numbers $\{k, n\}$ are the Stirling numbers of the second kind, the numbers of partitions of a $k$-element set into $n$ nonempty subsets. The theorem says that $(e^z-1)^n / n!$ is their exponential generating function in $k$, and the first two terms displayed are the start of the sum (exercise 1.2.9-5). For $n = 2$ one finds $(e^z - 1)^2 = z^2 + z^3 + \frac7{12} z^4 + \cdots$, since $\{2, 2\} = 1$, $\{3, 2\} = 3$ and $\{4, 2\} = 7$ give $2! \cdot \{k, 2\} / k!$ equal to $1$, $\frac66 = 1$ and $\frac{14}{24} = \frac7{12}$. The second term of the displayed form is $\frac13 \{3, 2\} = 1$, which agrees.

*Proof.* The idea is that both sides satisfy the same first order differential equation in $z$ with the same starting value, which determines them step by step in $n$. Let $M_n(z) = \sum_k \{k, n\} z^k / k!$. The recurrence $\{k+1, n\} = n \{k, n\} + \{k, n-1\}$ and eq. (14) give $M_n' = \sum_k \{k+1, n\} z^k/k! = n M_n + M_{n-1}$. Put $N_n = (e^z - 1)^n / n!$. Its derivative is $e^z (e^z - 1)^{n-1} / (n-1)! = ((e^z - 1) + 1)(e^z-1)^{n-1}/(n-1)! = n N_n + N_{n-1}$. So both sequences obey the same equation. For $n = 0$, $M_0 = 1 = N_0$ since $\{k, 0\} = 0$ for $k > 0$. Suppose $M_{n-1} = N_{n-1}$ for some $n \ge 1$. Then $M_n$ and $N_n$ both solve $y' = n y + N_{n-1}$ with $y(0) = 0$. Their difference $D$ has $D' = nD$ and $D(0) = 0$, so each coefficient of $D$ is $0$ by induction on the degree. Hence $M_n = N_n$, which is the claim. $\square$

**Theorem C1.1.2.9.24 (the series of $\ln (1 + z)$, TAOCP eq. 1.2.9(24)).**

$$\ln (1 + z) = z - \tfrac12 z^2 + \tfrac13 z^3 - \cdots = \sum_{k \ge 1} \frac{(-1)^{k+1}}k z^k.$$

Node: TA93N0K6KQ · Lean: `TAOCP.S1_2_9.eq24`, `TAOCP.S1_2_9.eq24_real`

This is eq. (17) with $z$ replaced by $-z$ and a change of sign, since $\ln (1+z) = -\ln \frac1{1+z}$; equivalently, it is the integral of $1/(1+z) = 1 - z + z^2 - \cdots$. At $z = 1$ the series is $1 - \frac12 + \frac13 - \cdots = \ln 2 = 0.693147$, so it converges, but slowly. At $z = \frac12$ the value is $\ln 1.5 = 0.405465$, and the terms $0.5 - 0.125 + 0.041667 - 0.015625 + 0.00625$ add up to $0.4073$.

*Proof.* By eq. (17) with $-z$ in place of $z$, $\ln \frac1{1+z} = \sum (-z)^k / k$. Then $\ln (1 + z) = -\sum (-1)^k z^k/k = \sum (-1)^{k+1} z^k / k$. $\square$

The harmonic numbers of eq. (18) are the case $m = 0$ of a family, in which $1/(1-z)$ is raised to higher powers before it multiplies the logarithm.

**Theorem C1.1.2.9.25 (a logarithm times a power, TAOCP eq. 1.2.9(25)).** For each integer $m \ge 0$,

$$\frac1{(1-z)^{m+1}} \ln \frac1{1-z} = \sum_{k \ge 1} (H_{m+k} - H_m) \binom{m+k}k z^k.$$

Node: TAXQBKD1NT · Lean: `TAOCP.S1_2_9.eq25`

For $m = 0$ this is eq. (18). In general the coefficient is a binomial coefficient times a difference of harmonic numbers. Take $m = 1$, so that the series is $\frac1{(1-z)^2} \ln \frac1{1-z} = z + \frac52 z^2 + \frac{13}3 z^3 + \cdots$. The formula gives $(H_2 - H_1) \binom21 = \frac12 \cdot 2 = 1$ for $k = 1$, $(H_3 - H_1) \binom32 = \frac56 \cdot 3 = \frac52$ for $k = 2$, and $(H_4 - H_1) \binom43 = \frac{13}{12} \cdot 4 = \frac{13}3$ for $k = 3$. A direct product confirms the middle value: in $(1 + 2z + 3z^2)(z + \frac12 z^2 + \frac13 z^3)$ the coefficient of $z^2$ is $\frac12 + 2 = \frac52$.

*Proof.* The idea is to differentiate eq. (20) with respect to the exponent, which brings down the logarithm. Let $s$ be a variable. By eq. (19), $(1 - z)^{-s} = \sum_k \binom{s + k - 1}k z^k$, where $\binom{s+k-1}k = s(s+1) \cdots (s+k-1)/k!$ is a polynomial in $s$. The derivative of the left side with respect to $s$ is $-\ln(1-z) (1-z)^{-s} = (1-z)^{-s} \ln \frac1{1-z}$. The derivative of the right side is, by the product rule for $s(s+1)\cdots(s+k-1)$, $\sum_k \frac{s(s+1)\cdots(s+k-1)}{k!} \sum_{j=0}^{k-1} \frac1{s + j} z^k$. Put $s = m + 1$: the product becomes $\binom{m+k}k$, and $\sum_{j=0}^{k-1} \frac1{m+1+j} = H_{m+k} - H_m$. $\square$

**Theorem C1.1.2.9.26 (the powers of the logarithm, TAOCP eq. 1.2.9(26)).** For each integer $n \ge 0$,

$$\Bigl( \ln \frac1{1-z} \Bigr)^n = z^n + \frac1{n+1} \Bigl[ {n+1 \atop n} \Bigr] z^{n+1} + \cdots = n! \sum_k \Bigl[ {k \atop n} \Bigr] \frac{z^k}{k!}.$$

Node: TAGPCNSJ3Z · Lean: `TAOCP.S1_2_9.eq26`, `TAOCP.S1_2_9.coeff_lnInvOneSub_pow`

The numbers $[k, n]$ are the Stirling numbers of the first kind, the numbers of permutations of $k$ objects with $n$ cycles, and the theorem is the partner of eq. (23). For $n = 2$ one finds $(\ln \frac1{1-z})^2 = z^2 + z^3 + \frac{11}{12} z^4 + \cdots$, with $[2, 2] = 1$, $[3, 2] = 3$ and $[4, 2] = 11$, so that $2 \cdot 3/3! = 1$ and $2 \cdot 11/4! = \frac{11}{12}$. Squaring directly confirms this: $(z + \frac12 z^2 + \frac13 z^3)^2$ has the $z^4$ coefficient $2 \cdot \frac13 + \frac14 = \frac{11}{12}$.

*Proof.* The idea is again to compare two sequences with the same differential recurrence, this time $(1 - z)y' = g$. Let $L_n(z) = \sum_k [k, n] z^k / k!$. The recurrence is $[k+1, n] = k [k, n] + [k, n-1]$. By eq. (14), $L_n' = \sum_k [k+1, n] z^k / k! = \sum_k k [k, n] z^k / k! + L_{n-1} = z L_n' + L_{n-1}$, so $(1 - z) L_n' = L_{n-1}$, and $L_n(0) = 0$ for $n \ge 1$. Let $\ell = \ln \frac1{1-z}$, so that $\ell' = 1/(1-z)$. Then $(\ell^n / n!)' = \ell^{n-1}\ell'/(n-1)! = \frac{1}{1 - z} \cdot \ell^{n-1}/(n-1)!$, so $\ell^n/n!$ satisfies the same equation with the same value $0$ at $z = 0$. A series $y$ with $(1-z) y' = g$ and given $y(0)$ is unique, since the coefficients are found one by one from $(k+1) y_{k+1} - k y_k = g_k$. By induction on $n$ from $L_0 = 1 = \ell^0$, $L_n = \ell^n / n!$. $\square$

The first kind also has a polynomial identity, which says that the Stirling numbers are the coefficients of a rising power.

**Theorem C1.1.2.9.27 (the rising power, TAOCP eq. 1.2.9(27)).** For each integer $n \ge 0$,

$$z (z + 1) \cdots (z + n - 1) = \sum_k \Bigl[ {n \atop k} \Bigr] z^k.$$

Node: TAHV8R3EM0 · Lean: `TAOCP.S1_2_9.eq27`

This is an identity between polynomials, and it says that the Stirling numbers of the first kind are the coefficients of the rising power of $z$. For $n = 3$ one has $z (z+1)(z+2) = z^3 + 3z^2 + 2z$. The coefficients $[3, 3] = 1$, $[3, 2] = 3$ and $[3, 1] = 2$ are the numbers of permutations of three objects with three, two and one cycle, and they add up to $3! = 6$.

*Proof.* The proof is an induction on $n$ that multiplies by one more factor. For $n = 0$ the product is $1 = [0, 0]$. Suppose that the identity holds for $n$, and multiply by $(z + n)$. The coefficient of $z^k$ in $(z + n) \sum_j [n, j] z^j$ is $[n, k-1] + n [n, k]$, which is $[n+1, k]$ by the recurrence of the first kind. $\square$

**Theorem C1.1.2.9.28 (a column of the Stirling numbers of the second kind, TAOCP eq. 1.2.9(28)).** For each integer $n \ge 0$,

$$\frac{z^n}{(1 - z)(1 - 2z) \cdots (1 - nz)} = \sum_k \Bigl\{ {k \atop n} \Bigr\} z^k.$$

Node: TAYPTWYHRJ · Lean: `TAOCP.S1_2_9.eq28`

For fixed $n$ the ordinary generating function of $\{k, n\}$ in $k$ is a rational function, the counterpart of eq. (23) with $z^k$ in place of $z^k/k!$. For $n = 2$, $z^2 / ((1-z)(1-2z)) = z^2 + 3z^3 + 7z^4 + 15z^5 + 31z^6 + \cdots$, and indeed $\{k, 2\} = 2^{k-1} - 1$ for $k = 2, \ldots, 6$ is $1, 3, 7, 15, 31$.

*Proof.* The idea is to read the factor $(1 - nz)$ as a recurrence in $k$. Let $Q_n$ be the left side, so that $Q_0 = 1$ and $(1 - nz) Q_n = z Q_{n-1}$. In the coefficient of $z^k$ this reads $q_{n,k} - n q_{n,k-1} = q_{n-1,k-1}$, that is $q_{n,k} = n q_{n,k-1} + q_{n-1,k-1}$. This is the recurrence $\{k, n\} = n \{k-1, n\} + \{k-1, n-1\}$ of the second kind. The initial values agree: $q_{0,k} = [k = 0] = \{k, 0\}$ and $q_{n,0} = 0 = \{0, n\}$ for $n \ge 1$. By induction on $k$ and $n$, $q_{n,k} = \{k, n\}$. $\square$

The last numbers of the table are defined by an inverse, and the definition needs to be turned into a recurrence before it can be used.

**Theorem C1.1.2.9.29 (the Bernoulli numbers, TAOCP eq. 1.2.9(29)).** The Bernoulli numbers $B_k$ are defined by the series below, and they satisfy $B_0 = 1$ and $\sum_{k=0}^{m} \binom{m+1}k B_k = 0$ for $m \ge 1$:

$$\frac z{e^z - 1} = 1 - \tfrac12 z + \tfrac1{12} z^2 + \cdots = \sum_{k \ge 0} \frac{B_k z^k}{k!}.$$

Node: TA03QCETCT · Lean: `TAOCP.S1_2_9.eq29`

The series $(e^z - 1)/z = 1 + z/2 + z^2/6 + \cdots$ has constant term $1$, hence an inverse, and the coefficients of the inverse define $B_k$; the recurrence then gives them one at a time. The numbers are studied further in Section 1.2.11.2. From the recurrence, $B_0 = 1$, $2 B_1 + B_0 = 0$ gives $B_1 = -\frac12$, and then $B_2 = \frac16$, $B_3 = 0$, $B_4 = -\frac1{30}$ and $B_5 = 0$. In the series the coefficient of $z^2$ is $B_2 / 2! = \frac1{12}$, as displayed.

*Proof.* By definition $\frac z{e^z-1} \cdot \frac{e^z - 1}z = 1$, and $\frac{e^z-1}z = \sum_{j \ge 0} z^j/(j+1)!$. The coefficient of $z^m$ in the product is $\sum_{k=0}^m \frac{B_k}{k!} \frac1{(m-k+1)!}$, which is $1$ for $m = 0$ and $0$ for $m \ge 1$. Multiplying by $(m+1)!$ and using $\frac{(m+1)!}{k!(m+1-k)!} = \binom{m+1}k$ gives $\sum_{k=0}^{m} \binom{m+1}k B_k = 0$ for $m \ge 1$. $\square$

The series of eq. (21) has an exponential partner, in which the equation for $x$ uses $e$ in place of a power.

**Theorem C1.1.2.9.30 (the series with $x = e^{zx^t}$, TAOCP eq. 1.2.9(30)).** Let $t$ be a number and $x$ the continuous function of $z$ with $x = e^{z x^t}$ and $x = 1$ at $z = 0$. Then for each number $r$,

$$x^r = 1 + rz + \frac{r(r + 2t)}2 z^2 + \cdots = \sum_{k \ge 0} \frac{r (r + kt)^{k-1}}{k!} z^k.$$

Node: TAHZ4TRZBF · Lean: not yet stated

The method is Lagrange's theorem again (see exercise 2.3.4.4-29). With $t = 1$ and $r = 1$ the coefficients are $(1 + k)^{k-1}/k! = 1, 1, \frac32, \frac83, \frac{125}{24}, \frac{54}5$ for $k = 0, \ldots, 5$, and a direct iteration of $x = e^{zx}$ starting from $x = 1$ gives the same series $1 + z + \frac32 z^2 + \frac83 z^3 + \frac{125}{24} z^4 + \frac{54}5 z^5$.

*Proof.* The idea is to take the logarithm, which puts the equation into the form that Lagrange's theorem needs. Let $u = \ln x$. Then $u = z x^t = z e^{tu}$, so $u = z \varphi(u)$ with $\varphi(u) = e^{tu}$. By Lagrange's theorem (in the proof of eq. (21)), with $H(u) = e^{ru}$: $[z^k] x^r = \frac1k [u^{k-1}] r e^{ru} e^{tku} = \frac rk \cdot \frac{(r + tk)^{k-1}}{(k-1)!} = \frac{r (r+kt)^{k-1}}{k!}$. $\square$

One more piece of notation, which the rest of the section uses constantly, names the coefficient that a series carries at a given degree.

**Definition C1.1.2.9.31 (the coefficient of $z^n$, TAOCP eq. 1.2.9(31)).** For a series $G$, $[z^n] G(z)$ is the coefficient of $z^n$ in $G(z)$.

Node: TAPN7720F9 · Lean: not yet stated

The notation is well defined because the coefficients of a series are unique. If $G$ is the series of eq. (1), then $[z^n] G(z) = a_n$; by eq. (7), $[z^n] G(z)/(1-z) = \sum_{k=0}^n a_k$; and by eq. (6), $[z^n] G H = \sum_k [z^k] G \, [z^{n-k}] H$. Three values show how it is read: $[z^4] \frac1{1 - z - z^2} = F_5 = 5$, $[z^3] (1 + z)^5 = \binom53 = 10$, and $[z^n] e^z = 1/n!$.

A coefficient can also be extracted by integration, which is the method of choice when the series is known as a function and its coefficients are to be estimated.

**Theorem C1.1.2.9.32 (Cauchy's formula for a coefficient, TAOCP eq. 1.2.9(32)).** If the series $G(z) = \sum a_n z^n$ converges at $z = z_0$ and $0 < r < |z_0|$, then

$$[z^n] G(z) = \frac1{2\pi i} \oint_{|z| = r} \frac{G(z)\,dz}{z^{n+1}}.$$

Node: TA5HXMXEAY · Lean: not yet stated

An integral over a circle picks one coefficient out of the function, which is why it is used mostly to estimate coefficients. As a test, let $G = 1/(1 - z - z^2)$ and $n = 3$, and take $r = 0.4$, which is smaller than the radius of convergence $1/\phi = 0.618$. A numerical integral with 4000 equally spaced points on the circle gives $3.000000$ to six places, and $[z^3] G = F_4 = 3$.

*Proof.* The idea is that the integral of a power of $z$ over a circle around $0$ vanishes unless the power is $-1$. For $|z| = r < |z_0|$ the series converges uniformly, so the integral of the sum is the sum of the integrals. The integral of $z^m$ over the circle is $0$ for each integer $m \ne -1$, since $z^m$ has the antiderivative $z^{m+1}/(m+1)$. For $m = -1$ the parametrization $z = r e^{i\theta}$ gives $\int_{-\pi}^{\pi} (r e^{i\theta})^{-1} d(r e^{i\theta}) = i \int_{-\pi}^{\pi} d\theta = 2\pi i$. Hence $\oint G(z) z^{-n-1} dz = \sum_k a_k \oint z^{k - n - 1} dz = 2\pi i \, a_n$. $\square$

The rest of the section applies this machinery to one problem: the sums of products of numbers with repeats allowed, which have no closed form in $n$ but which can be expressed through the power sums. The first step is to name the objects.

**Definition C1.1.2.9.33 (the complete symmetric functions, TAOCP eq. 1.2.9(33)).** For numbers $x_1, \ldots, x_n$ and an integer $m \ge 0$, the sum of all products of $m$ of them, with repeats allowed, is

$$h_m = \sum_{1 \le j_1 \le \cdots \le j_m \le n} x_{j_1} \cdots x_{j_m}.$$

Node: TAN3JGMDYC · Lean: `TAOCP.S1_2_9.eq33`

Each monomial of degree $m$ in the $x$'s occurs once in the sum, so $h_m$ has $\binom{n + m - 1}m$ terms, the number of multisets of size $m$ chosen from $n$ objects; for $n = 3$ and $m = 2$ that is $6$. For $m = 0$ the only term is the empty product, so $h_0 = 1$. For $m = 1$ the sum is $x_1 + \cdots + x_n$, and for $m = 2$ and $m = 3$ it is the sum $\sum_{i \le j} x_i x_j$ of eq. 1.2.3(13) and the sum $\sum_{i \le j \le k} x_i x_j x_k$ of exercise 1.2.3-29. For $x = (1, 2, 3)$ one finds $h_1 = 6$, $h_2 = 1 + 4 + 9 + 2 + 3 + 6 = 25$, $h_3 = 90$ and $h_4 = 301$.

The $h_m$ are symmetric in the $x$'s but depend on $n$ in a complicated way. The power sums are simpler, and the goal is to express the first through the second.

**Definition C1.1.2.9.34 (the power sums, TAOCP eq. 1.2.9(34)).** For an integer $j \ge 1$,

$$S_j = \sum_{k=1}^n x_k^j.$$

Node: TAT8F54AWF · Lean: `TAOCP.S1_2_9.powSum`

In this notation $h_2 = \frac12 S_1^2 + \frac12 S_2$ and $h_3 = \frac16 S_1^3 + \frac12 S_1 S_2 + \frac13 S_3$, and what the rest of the section wants is a formula of this kind for every $h_m$, in terms of $S_1, \ldots, S_m$ only, with no dependence on $n$. For $x = (1, 2, 3)$ the power sums are $S_1 = 6$, $S_2 = 14$, $S_3 = 36$ and $S_4 = 98$, so that $h_2 = \frac12 \cdot 36 + \frac12 \cdot 14 = 25$ and $h_3 = \frac16 \cdot 216 + \frac12 \cdot 6 \cdot 14 + \frac13 \cdot 36 = 36 + 42 + 12 = 90$, which agree with the values of the sums $h_2$ and $h_3$ found above. The two formulas are the cases $m = 2, 3$ of eq. (38).

The generating function of the sequence $h_0, h_1, h_2, \ldots$ is the tool that carries out the program.

**Definition C1.1.2.9.35 (the generating function of the complete symmetric functions, TAOCP eq. 1.2.9(35)).**

$$G(z) = 1 + h_1 z + h_2 z^2 + \cdots = \sum_{k \ge 0} h_k z^k.$$

Node: TAZJA16JA6 · Lean: `TAOCP.S1_2_9.hSeries`, `TAOCP.S1_2_9.hh`

This is the series of the sequence $h_0, h_1, h_2, \ldots$ with the numbers $x_1, \ldots, x_n$ as parameters. Its constant term is $1$, so its logarithm exists, and that is what makes the next step possible. For $n = 1$ and $x_1 = 1$ one has $h_m = 1$ and $G = 1/(1-z)$, and for $x = (1, 2, 3)$ one has $G = 1 + 6z + 25 z^2 + 90 z^3 + 301 z^4 + 966 z^5 + \cdots$.

**Theorem C1.1.2.9.36 (the product form, TAOCP eq. 1.2.9(36)).**

$$G(z) = \frac1{(1 - x_1 z)(1 - x_2 z) \cdots (1 - x_n z)}.$$

Node: TAZRSZ59NG · Lean: `TAOCP.S1_2_9.eq36`

The product form shows that $G$ is $1$ over a polynomial in $z$ of degree at most $n$. By eq. (5) with the change $z \to x_k z$, each factor $1/(1 - x_k z)$ generates the powers of $x_k$, and the product of the $n$ series collects, for each monomial, one term of the sum. For $x = (1, 2, 3)$ the product $1/((1-z)(1-2z)(1-3z)) = 1 + 6z + 25z^2 + 90z^3 + \cdots$ agrees with the series above, and its coefficient of $z^2$ is $h_2 = 25$.

*Proof.* The idea is that choosing a power of $x_k$ from each factor is the same as choosing a monomial. By eq. (5) with $z \to x_k z$, $1/(1 - x_k z) = \sum_{e \ge 0} x_k^e z^e$. By eq. (9) for a finite product, the coefficient of $z^m$ in the product of the $n$ series is the sum of $x_1^{e_1} \cdots x_n^{e_n}$ over all $e_1 + \cdots + e_n = m$, so it contains each monomial of degree $m$ once. A product $x_{j_1} \cdots x_{j_m}$ with $j_1 \le \cdots \le j_m$ is the monomial with exponents $e_i$ equal to the number of $j$'s equal to $i$, so the sum is $h_m$. $\square$

Taking the logarithm turns the product into a sum of simple series, and the power sums appear at once.

**Theorem C1.1.2.9.37 (the logarithm, TAOCP eq. 1.2.9(37)).**

$$\ln G(z) = \ln \frac1{1 - x_1 z} + \cdots + \ln \frac1{1 - x_n z} = \sum_{k \ge 1} \frac{S_k z^k}k.$$

Node: TAWHSX3VCR · Lean: `TAOCP.S1_2_9.derivative_hSeries`

The logarithm turns a product into a sum, and each logarithm is a series by eq. (17) with $x_j z$ in place of $z$. The sum over $j$ of the coefficient $x_j^k/k$ is $S_k / k$, so the logarithm of $G$ is written with the power sums alone. For $x = (1, 2, 3)$ the coefficient of $z$ in $\ln G$ is $S_1 = 6$, and that of $z^2$ is $S_2/2 = 7$; a direct expansion confirms this, since $\ln (1 + 6z + 25z^2 + \cdots) = 6z + 25z^2 - \frac12 (6z)^2 + \cdots = 6z + 7z^2 + \cdots$.

*Proof.* The logarithm of a product of series with constant term $1$ is the sum of the logarithms, since both sides have constant term $0$ and the derivative of the logarithm of $G$ is $G'/G$, which is additive over products by the product rule. Then eq. (17) gives $\ln \frac1{1 - x_j z} = \sum_k x_j^k z^k / k$, and the sum over $j$ is $\sum_k S_k z^k / k$. $\square$

Now the exponential brings $G$ back, and the coefficients of $G$ come out as polynomials in the $S_k$.

**Theorem C1.1.2.9.38 (the symmetric functions by power sums, TAOCP eq. 1.2.9(38)).** For each integer $m \ge 0$,

$$h_m = \sum_{\substack{k_1, \ldots, k_m \ge 0 \\ k_1 + 2k_2 + \cdots + m k_m = m}} \frac{S_1^{k_1}}{1^{k_1} k_1!} \frac{S_2^{k_2}}{2^{k_2} k_2!} \cdots \frac{S_m^{k_m}}{m^{k_m} k_m!}.$$

Node: TAYSX7K3S7 · Lean: not yet stated

This answers the question of the section. There is one term for each partition of $m$, a way to write $m$ as an unordered sum of positive integers, with $k_j$ the number of parts equal to $j$, so the number of terms is $p(m)$, and the formula does not depend on the number $n$ of variables. For the partition $10 = 3 + 3 + 2 + 1 + 1$ one has $k_1 = 2$, $k_2 = 1$, $k_3 = 2$ and all other $k_j = 0$, so the term of $h_{10}$ is $\frac{S_1^2}{1^2 \cdot 2!} \cdot \frac{S_2}{2 \cdot 1!} \cdot \frac{S_3^2}{3^2 \cdot 2!} = \frac1{72} S_1^2 S_2 S_3^2$. Since $10$ has $42$ partitions, $h_{10}$ has $42$ terms. For $m = 4$ the five terms give $h_4 = \frac1{24} S_1^4 + \frac14 S_1^2 S_2 + \frac18 S_2^2 + \frac13 S_1 S_3 + \frac14 S_4$. For $x = (1, 2, 3)$, with $S = 6, 14, 36, 98$, the five terms are $54$, $126$, $24.5$, $72$ and $24.5$, and they sum to $301 = h_4$, the value found directly above.

*Proof.* The idea is to exponentiate eq. (37) and expand each exponential factor separately. By eq. (37), $G(z) = e^{\ln G(z)} = \exp \bigl( \sum_{k \ge 1} S_k z^k / k \bigr)$. The exponential of a sum is the product of the exponentials, so $G = \prod_{k \ge 1} e^{S_k z^k/k}$. By eq. (22), the factor with index $j$ is $e^{S_j z^j / j} = \sum_{k_j \ge 0} \frac{S_j^{k_j} z^{j k_j}}{j^{k_j} k_j!}$. By eq. (9), the coefficient of $z^m$ in the product is the sum, over all sequences $k_1, k_2, \ldots$ with $k_1 + 2k_2 + 3k_3 + \cdots = m$, of the product of the coefficients. Such a sequence has $k_j = 0$ for $j > m$, which is the stated formula. $\square$

The sum over partitions grows quickly with $m$, so a recurrence that computes each $h_n$ from the earlier ones is worth having; it comes from differentiating instead of exponentiating.

**Theorem C1.1.2.9.39 (the recursion for the symmetric functions, TAOCP eq. 1.2.9(39)).** For each integer $n \ge 1$, where $n$ is now an index and the count of the numbers $x_k$ is arbitrary,

$$h_n = \frac1n (S_1 h_{n-1} + S_2 h_{n-2} + \cdots + S_n h_0).$$

Node: TA27DQ7W0M · Lean: `TAOCP.S1_2_9.eq39`

The recurrence computes $h_n$ from the earlier values and is cheaper than the sum over partitions. It also works in the other direction, giving $S_n$ from the $h$'s: $S_1 = h_1$, $S_2 = 2h_2 - h_1^2$ and $S_3 = 3h_3 - 3h_1 h_2 + h_1^3$ (exercise 1.2.9-11). It is one form of Newton's identities between power sums and symmetric functions. For $x = (1, 2, 3)$ with $S = 6, 14, 36, 98$ one finds $h_1 = 6$, $h_2 = \frac12 (6 \cdot 6 + 14) = 25$, $h_3 = \frac13 (6 \cdot 25 + 14 \cdot 6 + 36) = \frac{270}3 = 90$, $h_4 = \frac14 (6 \cdot 90 + 14 \cdot 25 + 36 \cdot 6 + 98) = \frac{1204}4 = 301$ and $h_5 = 966$. The values agree with those from the product form.

*Proof.* The idea is to differentiate the logarithm of eq. (37), which removes the logarithm and leaves a product with $G$. From eq. (37), $\ln G(z) = \sum S_k z^k / k$, and differentiating gives $G'(z)/G(z) = \sum_{k \ge 1} S_k z^{k-1}$, so $G'(z) = G(z) \sum_{k \ge 1} S_k z^{k-1}$. The coefficient of $z^{n-1}$ on the left is $n h_n$ by eq. (14). On the right it is $\sum_{k=1}^n S_k h_{n-k}$ by eq. (6). Divide by $n$. $\square$

### Algorithms and programs

Section 1.2.9 has no algorithm and no program. Eq. (39) is a recurrence that computes $h_1, \ldots, h_n$ from the power sums in about $n^2$ operations, but the section states it as a formula only.

### The exercises

Exercises 1.2.9-4, 9, 1 and 2 are the place to start, since each is a direct use of one equation of the section and trains the habit of translating a sequence into a series and back. Exercises 5, 7 and 14 then prove eqs. (23), (38) and (13) by the methods used in the proofs above, and they test whether those methods have been understood. Exercises 3 and 6 use the derivative as an operator on the coefficients, exercise 12 needs a series in two variables, and exercise 13 brings in the Laplace transform. Exercises 8, 10, 11 and 18 are about partitions and symmetric functions and continue the end of the section, 9 being the right preparation. Exercises 15, 16, 17, 20 and 22 each ask for a closed form built by combining the rules of the section, and exercises 24 and 25 use the notation $[z^n]G(z)$ for the same purpose. Exercises 19 (Gauss) and 23 are the hardest proofs. Exercises 21 and 26 ask for an exploration with no fixed answer, so they come last.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.9-1 | 12 | M | K3 | not yet stated | X1, 1.2.9-1 |
| 1.2.9-2 | 13 | ▶ M | K1 | not yet stated | X1, 1.2.9-2 |
| 1.2.9-3 | 21 | HM | K1 | not yet stated | X1, 1.2.9-3 |
| 1.2.9-4 | 01 | M | K1 | not yet stated | X1, 1.2.9-4 |
| 1.2.9-5 | 20 | M | K1 | not yet stated | X1, 1.2.9-5 |
| 1.2.9-6 | 15 | ▶ HM | K3 | not yet stated | X1, 1.2.9-6 |
| 1.2.9-7 | 15 | M | K1 | not yet stated | X1, 1.2.9-7 |
| 1.2.9-8 | 23 | M | K3 | not yet stated | X1, 1.2.9-8 |
| 1.2.9-9 | 11 | M | K3 | not yet stated | X1, 1.2.9-9 |
| 1.2.9-10 | 25 | ▶ M | K3 | not yet stated | X1, 1.2.9-10 |
| 1.2.9-11 | 25 | ▶ M | K3 | not yet stated | X1, 1.2.9-11 |
| 1.2.9-12 | 20 | ▶ M | K3 | not yet stated | X1, 1.2.9-12 |
| 1.2.9-13 | 22 | HM | K3 | not yet stated | X1, 1.2.9-13 |
| 1.2.9-14 | 21 | HM | K1 | not yet stated | X1, 1.2.9-14 |
| 1.2.9-15 | 28 | M | K3 | not yet stated | X1, 1.2.9-15 |
| 1.2.9-16 | 22 | M | K3 | not yet stated | X1, 1.2.9-16 |
| 1.2.9-17 | 25 | M | K3 | not yet stated | X1, 1.2.9-17 |
| 1.2.9-18 | 25 | ▶ M | K3 | not yet stated | X1, 1.2.9-18 |
| 1.2.9-19 | 32 | HM | K1 | not yet stated | X1, 1.2.9-19 |
| 1.2.9-20 | 21 | M | K3 | not yet stated | X1, 1.2.9-20 |
| 1.2.9-21 | 30 | HM | informal | not yet stated | X1, 1.2.9-21 |
| 1.2.9-22 | 21 | M | K3 | not yet stated | X1, 1.2.9-22 |
| 1.2.9-23 | 33 | M | K1 | not yet stated | X1, 1.2.9-23 |
| 1.2.9-24 | 22 | M | K1 | not yet stated | X1, 1.2.9-24 |
| 1.2.9-25 | 23 | ▶ M | K3 | not yet stated | X1, 1.2.9-25 |
| 1.2.9-26 | 40 | M | informal | not yet stated | X1, 1.2.9-26 |

### Lean

The Lean file for this section states most of the table of series, and it does so for formal power series over a ring, or over the rationals where a division is needed, so that no identity needs a condition of convergence. That is the model used throughout this chapter. The file leaves out the generalized binomial series (eq. (21)), the series with $x = e^{zx^t}$ (eq. (30)), the notation for a coefficient (eq. (31)), Cauchy's formula (eq. (32)) and the formula for the symmetric functions through the power sums (eq. (38)); Lagrange's theorem and Cauchy's formula have no counterpart in the Mathlib library in the form needed here. The handbook proves these five on paper only.

Where the Lean statement differs from the one in this chapter, the differences are small, but a reader comparing the two should know them. Equations that divide by $1 - z$ or by $z^m$ (the shift of eq. (4), and eqs. (5), (16), (20) and (28)) are stated without the division, as a product equal to $1$ or to $z^n$. The product of eq. (9) is stated for finitely many factors. The binomial convolution of eq. (10) has no statement of its own and appears inside eq. (11). Eq. (12) is stated over the rationals and eq. (13) over the complex numbers. For several of the series, among them the exponential and the logarithms, the file also states the analytic form for real $x$ with $|x| < 1$. Eq. (19) is stated as a formal series only for a natural exponent, and for a real exponent as a convergent sum, so the formal series with a real exponent is not covered. For eq. (29) the file states that the series of $B_k/k!$ times $e^z - 1$ is $z$, and not the recurrence for the $B_k$ that follows from it. The symmetric functions are set up in the opposite order from the text: the product of eq. (36) is the definition, its coefficients give $h_m$, and eq. (37) is stated in its differentiated form.

The statement the file names as one about the coefficient notation says only that $[z^n]\,G(z)/(1-z)$ is the partial sum $a_0 + \cdots + a_n$; it is a use of the notation, not its definition, so it is not attached to eq. (31).

### Notes and history

Abraham de Moivre introduced generating functions to solve linear recurrences, in a paper of 1722. James Stirling (1730) added the derivative and the integral. Leonhard Euler used them for partitions in papers of 1741 and 1750, and the product of eq. (9) for $p(n)$ is exercise 1.2.9-8. Pierre Simon Laplace gave the method its form in 1812. Augustin Louis Cauchy gave the integral of eq. (32) in 1826, and Joseph Louis Lagrange gave his theorem in 1770. The treatment of series without convergence is by E. T. Bell (1923) and Ivan Niven (1969).

For a gentle start, the section points to G. Pólya, "On picture writing" (1956), to Chapter 7 of *Concrete Mathematics* and to the book *generatingfunctionology* of H. S. Wilf (second edition, 1994). The section closes with a remark of Wilf (1989), who likens a generating function to a clothesline on which a sequence is hung up for display. Sums of harmonic numbers that extend eqs. (25) and (26) are in papers of D. A. Zave (1976) and J. Spiess (1990).
