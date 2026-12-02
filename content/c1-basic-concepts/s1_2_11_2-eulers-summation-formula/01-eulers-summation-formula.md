---
title: Euler's summation formula
follows: "1.2.11.2"
nodes: [TA4YMH1RQQ, TAJZCN62RC, TAVWN7C9JT, TAZDCDM2GZ, TA81DXSQMW, TA0NZSEGE3, TAJ8XDASNC, TA995SXDS1, TAWQZ5D7S0, TA1Z5A2RTV, TAQEFSKTG5, TAQ1B81939, TAXBHY0X7D, TADJEMRBFT, TAC48KZF81, TA96315216, TAMPNGG8K6, TA2ESFXPF9, TA7RWZC321]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.5, C1.1.2.6, C1.1.2.7, C1.1.2.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Euler's summation formula

### Overview

The sum $\sum f(k)$ and the integral $\int f$ are close for a smooth function, and Section 1.2.11.2 says exactly how they differ: by a short list of boundary terms and a remainder. The boundary terms use the derivatives of $f$ at the two ends, with the Bernoulli numbers $B_k$ as coefficients, and the remainder is an integral that can be bounded in terms of $f^{(m)}$. So the section first builds the Bernoulli numbers and polynomials, which the proof needs, then proves the formula and bounds the remainder. Two applications follow. For $f(x) = 1/x$ the formula gives the series for $H_n$ and the value of Euler's constant $\gamma$, and for $f(x) = \ln x$ it gives Stirling's series for $\ln n!$ and, after exponentiation, the series for $n!$. The reader needs sums and factorials (Sections 1.2.3 to 1.2.5), binomial coefficients (Section 1.2.6), the harmonic numbers (Section 1.2.7), generating functions (Section 1.2.9) and the notation $O$ of Section 1.2.11.1.

### The ideas

On one unit interval, the trapezoid average $\frac12(f(k) + f(k+1))$ differs from $\int f$ by an integral of $f'$ against the sawtooth $\{x\} - \frac12$, and this is one integration by parts (eq. (2)). Adding the intervals gives the first summation formula, eq. (3). Integrating by parts again and again replaces the sawtooth by the Bernoulli polynomials, each the integral of the one before, and each step pulls one more boundary term out of the integral; this is eq. (10).

The Bernoulli numbers arise as the coefficients of a single generating function, $z/(e^z - 1) = \sum B_k z^k/k!$ (eq. (4)). From this one definition follow the values (5), the vanishing of the odd ones (6), the recursion (7) and the properties (8) and (9) of the polynomials. The proof of Euler's formula needs only two of them, $B_m(0) = B_m(1)$ for $m \ge 2$ and $B_m' = mB_{m-1}$, because the first makes the boundary terms of neighbouring intervals telescope and the second makes each integration by parts raise the index by one.

A formula with an exact remainder is useful only if the remainder is controlled. The periodic function $B_m(\{x\})$ has a Fourier series, and its coefficients give the bound $4\,m!/(2\pi)^m$ (eq. (12)). For even $m$ the same series shows that $B_m(\{x\}) - B_m$ never changes sign, so the remainder after the correction of index $m$ has the sign of the next correction and is no larger than it (eq. (13)).

Those bounds are all that is true, and all that is needed. The Bernoulli numbers grow faster than any geometric sequence, so for fixed $n$ the series for $H_n$ and for $\ln n!$ diverge, and yet each truncation is correct to within its first omitted term. The best place to stop is just before the smallest term.

One constant is not given by the formula. The series for $\ln n!$ contains an unknown constant $\sigma$, which Wallis' product shows to be $\frac12\ln 2\pi$. This chapter proves that value (Theorem C1.1.2.11.2.20), and adds two results that Section 1.2.11.1 uses: the extension of Stirling's series from integers to real arguments (Theorem C1.1.2.11.2.21), and the series with a shift $s$ (Theorem C1.1.2.11.2.22).

### Definitions, results and proofs

The proof of the summation formula starts with the sawtooth function, so that is defined first.

**Definition C1.1.2.11.2.1 (the fractional part, TAOCP eq. 1.2.11.2(1)).** For a real number $x$ let $\lfloor x \rfloor$ be the greatest integer not larger than $x$. The fractional part of $x$ is

$$\{x\} = x - \lfloor x \rfloor.$$

Node: TA4YMH1RQQ · Lean: `TAOCP.S1_2_11.fract_eq`

The value $\{x\}$ lies in $[0, 1)$, and the function has period $1$: on each interval $[k, k+1)$ it rises with slope $1$ from $0$ toward $1$, so its graph is a sawtooth with jumps at the integers. For a negative $x$ the value is still non-negative, so $\{-0.25\} = 0.75$ and not $0.25$. Three values show the pattern: $\{3.7\} = 0.7$, $\{5\} = 0$ and $\{-2.25\} = -2.25 - (-3) = 0.75$. Shifting by the period changes nothing: $\{-2.25 + 1\} = \{-1.25\} = 0.75$, as the period requires.

*Proof.* By the definition of the floor, $\lfloor x \rfloor \le x < \lfloor x \rfloor + 1$, so $0 \le \{x\} < 1$. Since $\lfloor x + 1 \rfloor = \lfloor x \rfloor + 1$, it follows that $\{x + 1\} = \{x\}$. On $[k, k+1)$ the floor is $k$, so $\{x\} = x - k$. $\square$

The sawtooth, shifted down by $\frac12$, measures the error of the trapezoid rule on one interval.

**Lemma C1.1.2.11.2.2 (one interval, TAOCP eq. 1.2.11.2(2)).** Let $k$ be an integer and let $f$ have a continuous derivative on $[k, k+1]$. Then

$$\int_k^{k+1} \Bigl(\{x\} - \tfrac12\Bigr) f'(x)\, dx = \tfrac12\bigl(f(k) + f(k+1)\bigr) - \int_k^{k+1} f(x)\, dx.$$

Node: TAJZCN62RC · Lean: `TAOCP.S1_2_11.eq2_euler`

The left side measures how far the trapezoid rule on one interval is from the exact integral. The weight $\{x\} - \frac12$ runs from $-\frac12$ to $+\frac12$ and has mean $0$ on the interval, and the whole proof is one integration by parts. For $f(x) = x^2$ and $k = 1$ the left side is $\int_1^2 (x - \frac32)\, 2x\, dx = \bigl[\frac23 x^3 - \frac32 x^2\bigr]_1^2 = (\frac{16}{3} - 6) - (\frac23 - \frac32) = \frac16$, and the right side is $\frac12(1 + 4) - \frac73 = \frac52 - \frac73 = \frac16$.

*Proof.* On $[k, k+1)$ the value $\{x\} - \frac12$ is $x - k - \frac12$. Integrate by parts with $u = x - k - \frac12$ and $dv = f'(x)\, dx$:

$$\int_k^{k+1} \Bigl(x - k - \tfrac12\Bigr) f'(x)\, dx = \Bigl[\Bigl(x - k - \tfrac12\Bigr) f(x)\Bigr]_k^{k+1} - \int_k^{k+1} f(x)\, dx.$$

The bracket is $\frac12 f(k+1) + \frac12 f(k)$. $\square$

Adding the lemma over many intervals gives the first two terms of the series that the whole section builds.

**Theorem C1.1.2.11.2.3 (the first summation formula, TAOCP eq. 1.2.11.2(3)).** Let $n \ge 2$ be an integer and let $f$ have a continuous derivative on $[1, n]$. Then

$$\sum_{1 \le k < n} f(k) = \int_1^n f(x)\, dx - \tfrac12\bigl(f(n) - f(1)\bigr) + \int_1^n \Bigl(\{x\} - \tfrac12\Bigr) f'(x)\, dx.$$

Node: TAVWN7C9JT · Lean: `TAOCP.S1_2_11.eq3_euler`

The sum has $n - 1$ terms and omits $f(n)$. On the right, the integral and half the jump of $f$ across the interval are the first two terms of the series that Theorem C1.1.2.11.2.10 builds, and the last integral is the error of that two-term approximation, small when $f'$ is small. For $f(x) = 1/x$ and $n = 10$ the sum is $H_9 = 2.8289682540$, the integral is $\ln 10 = 2.3025850930$ and the middle term is $-\frac12(\frac1{10} - 1) = 0.45$. With $f'(x) = -x^{-2}$ the last integral is $0.0763831610$, by numerical integration, which is exactly what the other two parts leave: $2.3025850930 + 0.45 + 0.0763831610 = 2.8289682540$.

*Proof.* Add Lemma C1.1.2.11.2.2 over $k = 1, \ldots, n-1$. The left sides add to $\int_1^n (\{x\} - \frac12) f'$, and the right sides add to $\sum_{k=1}^{n-1} \frac12 (f(k) + f(k+1)) - \int_1^n f$. The first sum is $\sum_{1 \le k < n} f(k) + \frac12 (f(n) - f(1))$, because each value $f(k)$ with $1 < k < n$ appears twice with weight $\frac12$. Move the boundary part to the other side. $\square$

To continue, the integration by parts must be repeated, and for that one needs polynomials whose derivative is the previous one. They come from the Bernoulli numbers, which are defined by a generating function.

**Definition C1.1.2.11.2.4 (the Bernoulli numbers, TAOCP eq. 1.2.11.2(4)).** The Bernoulli numbers $B_0, B_1, B_2, \ldots$ are the coefficients of the following power series. The left side has the value $1$ at $z = 0$.

$$\frac{z}{e^z - 1} = \sum_{k \ge 0} B_k\, \frac{z^k}{k!}.$$

Node: TAZDCDM2GZ · Lean: `TAOCP.S1_2_11.eq4_bernoulli`

The function $z/(e^z - 1)$ is analytic near $0$. Its only singularities are the points $\pm 2\pi i, \pm 4\pi i, \ldots$, where $e^z = 1$ and $z \ne 0$, so the series converges for $|z| < 2\pi$. This gives $|B_k|/k! \approx 2/(2\pi)^k$ for large even $k$, and the numbers $B_k$ grow faster than any geometric sequence (Theorem C1.1.2.11.2.12 gives the exact form). They are rational, as the first three show. Write $(e^z - 1)/z = 1 + z/2 + z^2/6 + z^3/24 + \cdots$; its reciprocal is $1 - (z/2 + z^2/6) + (z/2)^2 + O(z^3) = 1 - z/2 + z^2/12 + O(z^3)$. So $B_0 = 1$, $B_1 = -\frac12$ and $B_2 = 2! \cdot \frac1{12} = \frac16$.

*Proof that the definition is sound.* The series $(e^z - 1)/z = \sum_{k \ge 0} z^k/(k+1)!$ has constant term $1$. A power series with a non-zero constant term has a reciprocal power series, and its coefficients are rational when the original ones are. So the numbers $B_k$ exist, they are unique, and they are rational. $\square$

The numbers needed later are listed next, and the following two theorems show where the list comes from.

**Theorem C1.1.2.11.2.5 (the first Bernoulli numbers, TAOCP eq. 1.2.11.2(5)).** The odd numbers $B_k$ with $3 \le k \le 11$ are $0$. The even-index numbers with $0 \le k \le 12$ and the number $B_1$ are

$$B_0 = 1,\ B_1 = -\tfrac12,\ B_2 = \tfrac16,\ B_4 = -\tfrac1{30},\ B_6 = \tfrac1{42},\ B_8 = -\tfrac1{30},\ B_{10} = \tfrac5{66},\ B_{12} = -\tfrac{691}{2730}.$$

Node: TA81DXSQMW · Lean: `TAOCP.S1_2_11.eq5_bernoulli`

The signs of the non-zero numbers $B_{2i}$ alternate, and their size first falls and then grows without bound. The values come from the recursion of Theorem C1.1.2.11.2.7 and the vanishing of Theorem C1.1.2.11.2.6, and each new number needs all the earlier ones. For example, the relation $\sum_{k=0}^{n-1} \binom{n}{k} B_k = 0$ with $n = 5$ reads $1 + 5(-\frac12) + 10 \cdot \frac16 + 10 B_3 + 5 B_4 = 0$. Since $B_3 = 0$, this gives $5 B_4 = -(1 - \frac52 + \frac53) = -\frac16$, so $B_4 = -\frac1{30}$. As a check on the last entry, $B_{12}/12! = -5.28 \cdot 10^{-10}$ agrees in size with $2\,\zeta(12)/(2\pi)^{12} = 5.28 \cdot 10^{-10}$ from Theorem C1.1.2.11.2.12.

*Proof.* Definition C1.1.2.11.2.4 gives $B_0 = 1$ and $B_1 = -\frac12$, and the expansion worked out after it gives $B_2 = \frac16$. Theorem C1.1.2.11.2.6 gives the zeros. For the even numbers use the recursion in the form $B_{n-1} = -\frac1n \sum_{k=0}^{n-2} \binom nk B_k$ with $n = 5, 7, 9, 11, 13$, each an exact rational computation. For $n = 7$: $1 + 7(-\frac12) + 21 \cdot \frac16 + 35 \cdot (-\frac1{30}) + 7 B_6 = 0$, that is $1 - \frac72 + \frac72 - \frac76 + 7B_6 = 0$, so $B_6 = \frac1{42}$. The steps $n = 9, 11, 13$ give $B_8$, $B_{10}$ and $B_{12}$ in the same way. $\square$

**Theorem C1.1.2.11.2.6 (the odd Bernoulli numbers, TAOCP eq. 1.2.11.2(6)).** For every odd $k \ge 3$, $B_k = 0$.

Node: TA0NZSEGE3 · Lean: `TAOCP.S1_2_11.eq6_bernoulli`

Apart from $B_1$ there are no odd Bernoulli numbers to compute, and this is why the formulas of the section contain only even powers of $1/n$ after the first term. The idea of the proof is a symmetry: once the term $B_1 z = -z/2$ is moved to the other side, the generating function is even. The recursion confirms the first case: for $n = 4$ it gives $1 + 4(-\frac12) + 6 \cdot \frac16 + 4 B_3 = 0$, the first three terms add to $0$, and $B_3 = 0$.

*Proof.* Let $g(z) = z/(e^z - 1) + z/2$. Then

$$g(z) = \frac z2 \cdot \frac{e^z + 1}{e^z - 1} = \frac z2 \cdot \frac{e^{z/2} + e^{-z/2}}{e^{z/2} - e^{-z/2}}.$$

The factor $(e^{z/2} + e^{-z/2})/(e^{z/2} - e^{-z/2})$ is odd in $z$, and the factor $z/2$ is odd, so $g$ is even. The series of $g$ is $\sum_k B_k z^k/k!$ with the term $B_1 z = -z/2$ replaced by $0$. An even function has no odd powers, so $B_k = 0$ for odd $k \ge 3$. $\square$

**Theorem C1.1.2.11.2.7 (the recursion, TAOCP eq. 1.2.11.2(7)).** For every integer $n \ge 0$, with $\delta_{n1} = 1$ for $n = 1$ and $\delta_{n1} = 0$ otherwise,

$$\sum_{k=0}^{n} \binom nk B_k = B_n + \delta_{n1}, \qquad\text{so that}\qquad \sum_{k=0}^{n-1} \binom nk B_k = 0 \quad (n \ge 2).$$

Node: TAJ8XDASNC · Lean: `TAOCP.S1_2_11.eq7_bernoulli`

The relation gives $B_{n-1}$ from $B_0, \ldots, B_{n-2}$, because the coefficient of $B_{n-1}$ is $\binom n{n-1} = n$. For $n = 1$ the sum over $k < n$ is $B_0 = 1$ and not $0$, and the term $\delta_{n1}$ records this one exception. For $n = 6$: $\binom60 B_0 + \binom61 B_1 + \binom62 B_2 + \binom64 B_4 = 1 - 3 + \frac{15}6 - \frac{15}{30} = 0$, with the terms for $k = 3$ and $k = 5$ vanishing. For $n = 7$ the sum is $1 - \frac72 + \frac{21}6 - \frac{35}{30} + 7 B_6 = -\frac16 + 7 B_6$, which is $0$ for $B_6 = \frac1{42}$.

*Proof.* The idea is to clear the denominator in the definition and compare coefficients. Multiply the series of Definition C1.1.2.11.2.4 by $e^z - 1 = \sum_{j \ge 1} z^j/j!$:

$$z = (e^z - 1) \sum_{k \ge 0} B_k \frac{z^k}{k!} = \sum_{n \ge 1} \frac{z^n}{n!} \sum_{k=0}^{n-1} \binom nk B_k.$$

The coefficient of $z^n/n!$ in the Cauchy product is $\sum_{j+k = n,\, j \ge 1} \frac{n!}{j!\,k!} B_k = \sum_{k=0}^{n-1} \binom nk B_k$. The left side $z$ has the coefficient $1$ for $n = 1$ and $0$ for $n \ge 2$. So $\sum_{k=0}^{n-1} \binom nk B_k = \delta_{n1}$ for $n \ge 1$. Add $B_n$ to both sides for the first form. For $n = 0$ both sides of the first form are $B_0$. $\square$

With the numbers in hand, the polynomials come from the same generating function with one more variable.

**Definition C1.1.2.11.2.8 (the Bernoulli polynomials, TAOCP eq. 1.2.11.2(8)).** For an integer $m \ge 0$ the Bernoulli polynomial of degree $m$ is the first display below. It has the generating function of the second display.

$$B_m(x) = \sum_{k=0}^{m} \binom mk B_k\, x^{m-k}, \qquad \frac{z\, e^{xz}}{e^z - 1} = \sum_{m \ge 0} B_m(x)\, \frac{z^m}{m!}.$$

Node: TA995SXDS1 · Lean: `TAOCP.S1_2_11.eq8_bernoulli`

The polynomial $B_m(x)$ is the "umbral" power $(x + B)^m$, where after expansion the power $B^k$ is replaced by the number $B_k$. It has degree $m$, leading coefficient $1$ and constant term $B_m$, and the generating function is the tool for Theorem C1.1.2.11.2.9. The first ones are $B_0(x) = 1$, $B_1(x) = x - \frac12$, $B_2(x) = x^2 - x + \frac16$ and $B_3(x) = x^3 - \frac32 x^2 + \frac12 x$; for the last, $\binom30 x^3 + \binom31 B_1 x^2 + \binom32 B_2 x + B_3 = x^3 - \frac32 x^2 + \frac12 x + 0$.

*Proof that the two forms agree.* The series of $e^{xz}$ is $\sum_j x^j z^j/j!$. Multiply it by the series of Definition C1.1.2.11.2.4. The coefficient of $z^m/m!$ in the Cauchy product is $\sum_{j+k=m} \frac{m!}{j!\,k!} x^j B_k = \sum_k \binom mk B_k x^{m-k}$. $\square$

Everything that the proof of Euler's formula needs to know about these polynomials follows from the two definitions, by differentiating the sum or by comparing generating functions.

**Theorem C1.1.2.11.2.9 (the properties of $B_m(x)$, TAOCP eq. 1.2.11.2(9)).** For every $m \ge 0$:

- $B_m(0) = B_m$;
- $B_m'(x) = m\, B_{m-1}(x)$ for $m \ge 1$;
- $B_m(x + 1) - B_m(x) = m\, x^{m-1}$ for $m \ge 1$;
- $B_m(1) = B_m(0) = B_m$ for $m \ge 2$.

Node: TAWQZ5D7S0 · Lean: `TAOCP.S1_2_11.eq9_bernoulli`, `TAOCP.S1_2_11.bernoulli_poly_zero_one`

The second property says that each polynomial is the integral of the one before, with the constant of integration chosen so that the mean on $[0, 1]$ is $0$. The fourth says that $B_m(\{x\})$ is continuous for $m \ge 2$. These two are all that Theorem C1.1.2.11.2.10 uses. The third property gives the sums of powers (see exercise 4 below). For $m = 3$, $B_3'(x) = 3x^2 - 3x + \frac12 = 3 B_2(x)$ and $B_3(1) = 1 - \frac32 + \frac12 = 0 = B_3$. For $m = 2$, $B_2(x+1) - B_2(x) = (x^2 + 2x + 1) - (x + 1) - x^2 + x = 2x$.

*Proof.* The first property is the case $x = 0$ of Definition C1.1.2.11.2.8, since only the term $k = m$ survives. For the second, differentiate the sum term by term and use $\binom mk (m-k) = m \binom{m-1}k$:

$$B_m'(x) = \sum_{k=0}^{m-1} \binom mk (m-k) B_k\, x^{m-1-k} = m \sum_{k=0}^{m-1} \binom{m-1}k B_k\, x^{m-1-k} = m\, B_{m-1}(x).$$

For the third, subtract the generating functions of Definition C1.1.2.11.2.8 for $x + 1$ and for $x$:

$$\frac{z\, e^{(x+1)z} - z\, e^{xz}}{e^z - 1} = z\, e^{xz} = \sum_{m \ge 1} m\, x^{m-1}\, \frac{z^m}{m!}.$$

Compare the coefficients of $z^m/m!$. For the fourth, put $x = 0$ in the third property. Then $B_m(1) - B_m(0) = m \cdot 0^{m-1} = 0$ for $m \ge 2$. $\square$

Now the polynomials can be put to work. Repeating the integration by parts of Lemma C1.1.2.11.2.2 gives the complete formula, with the remainder defined in the next block.

**Theorem C1.1.2.11.2.10 (Euler's summation formula, TAOCP eq. 1.2.11.2(10)).** Let $a < b$ be integers, let $m \ge 1$, and let $f$ have a continuous derivative of order $m$ on $[a, b]$. Let $R_m(a, b)$ be the remainder of Definition C1.1.2.11.2.11. Then

$$\sum_{a \le k < b} f(k) = \int_a^b f(x)\, dx + \sum_{k=1}^{m} \frac{B_k}{k!}\bigl(f^{(k-1)}(b) - f^{(k-1)}(a)\bigr) + R_m(a, b).$$

Node: TA1Z5A2RTV · Lean: not yet stated

The case $a = 1$ and $b = n$ is the form of eq. 1.2.11.2(10), with $R_{mn} = R_m(1, n)$. The term $k = 1$ is $B_1 (f(b) - f(a)) = -\frac12 (f(b) - f(a))$, the boundary term of eq. (3). The next terms are $\frac1{12} (f'(b) - f'(a))$, then $-\frac1{720} (f'''(b) - f'''(a))$, and so on, and only odd derivatives appear because $B_k = 0$ for odd $k \ge 3$. The sum of the corrections need not converge as $m \to \infty$; the remainder is the exact difference at each $m$. A test with $f(x) = x^3$, $a = 1$, $b = 5$ and $m = 3$: the sum is $1 + 8 + 27 + 64 = 100$ and the integral is $(625 - 1)/4 = 156$. The terms are $-\frac12 (125 - 1) = -62$ for $k = 1$, $\frac1{12} (75 - 3) = 6$ for $k = 2$ and $0$ for $k = 3$. Because $f''' = 6$ is constant, the remainder is $R_3 = \int_1^5 B_3(\{x\})\, dx = 0$, and the total is $156 - 62 + 6 = 100$. A case where the remainder does not vanish, $f(x) = 1/x$ with $n = 10$ and $m = 4$, is worked in Theorem C1.1.2.11.2.14.

*Proof.* The proof is an induction on $m$ whose step is one more integration by parts, and the two properties of Theorem C1.1.2.11.2.9 are exactly what makes the step work. For $m = 1$ the statement is Theorem C1.1.2.11.2.3 with the limits $a$ and $b$ (the same proof), since $B_1(\{x\}) = \{x\} - \frac12$ and $R_1(a, b) = \int_a^b (\{x\} - \frac12) f'$.

Assume the statement for $m$, and let $f$ have $m + 1$ continuous derivatives. Put $g = f^{(m)}$. On $[k, k+1]$ with integer $k$ the function $B_m(\{x\})$ is $B_m(x - k)$, and by Theorem C1.1.2.11.2.9, $\frac d{dx} B_{m+1}(x - k) = (m+1) B_m(x - k)$. Integrate by parts:

$$\int_k^{k+1} B_m(x - k)\, g(x)\, dx = \Bigl[\tfrac{1}{m+1} B_{m+1}(x - k)\, g(x)\Bigr]_k^{k+1} - \tfrac1{m+1} \int_k^{k+1} B_{m+1}(x - k)\, g'(x)\, dx.$$

Since $m + 1 \ge 2$, Theorem C1.1.2.11.2.9 gives $B_{m+1}(1) = B_{m+1}(0) = B_{m+1}$. The bracket is $\frac{B_{m+1}}{m+1} (g(k+1) - g(k))$. Sum over $k = a, \ldots, b-1$. The brackets telescope, and

$$\int_a^b B_m(\{x\})\, f^{(m)}\, dx = \frac{B_{m+1}}{m+1} \bigl(f^{(m)}(b) - f^{(m)}(a)\bigr) - \frac1{m+1} \int_a^b B_{m+1}(\{x\})\, f^{(m+1)}\, dx.$$

Multiply by $(-1)^{m+1}/m!$. The left side becomes $R_m(a, b)$. The right side becomes $(-1)^{m+1} \frac{B_{m+1}}{(m+1)!} (f^{(m)}(b) - f^{(m)}(a)) + R_{m+1}(a, b)$. The factor $(-1)^{m+1}$ is $1$ when $m + 1$ is even. When $m + 1$ is odd, it is at least $3$, and $B_{m+1} = 0$ by Theorem C1.1.2.11.2.6. So in all cases $(-1)^{m+1} B_{m+1} = B_{m+1}$, and

$$R_m(a, b) = \frac{B_{m+1}}{(m+1)!} \bigl(f^{(m)}(b) - f^{(m)}(a)\bigr) + R_{m+1}(a, b). \tag{$*$}$$

Substitute this in the formula for $m$. The new term is the term $k = m + 1$ of the sum, so the formula holds for $m + 1$. $\square$

The relation $(*)$ from the proof will be used again, so the remainder deserves a definition of its own.

**Definition C1.1.2.11.2.11 (the remainder, TAOCP eq. 1.2.11.2(11)).** Let $m \ge 1$ and let $f$ have a continuous derivative of order $m$ on $[a, b]$. Write $R_{mn}$ for $R_m(1, n)$, and write $C_{k}(a, b) = \frac{B_k}{k!}\bigl(f^{(k-1)}(b) - f^{(k-1)}(a)\bigr)$ for the $k$-th correction term of Theorem C1.1.2.11.2.10. The remainder of order $m$ is

$$R_m(a, b) = \frac{(-1)^{m+1}}{m!} \int_a^b B_m(\{x\})\, f^{(m)}(x)\, dx.$$

Node: TAQEFSKTG5 · Lean: not yet stated

The remainder is defined by an integral, and Theorem C1.1.2.11.2.10 shows that it equals the exact error of the formula. The relation $(*)$ of its proof says $R_m = C_{m+1} + R_{m+1}$, and for even $m \ge 2$ it gives $R_m = R_{m+1}$ because $C_{m+1} = 0$: the remainder after an even number of corrections equals the remainder after the next odd one. For $f(x) = 1/x$, $m = 2$ and $n = 10$ the second derivative is $2x^{-3}$, so $R_{2,10} = -\frac12 \int_1^{10} B_2(\{x\}) \cdot 2 x^{-3}\, dx = -\int_1^{10} B_2(\{x\})\, x^{-3}\, dx$, and numerical integration gives $-0.0061168390$. This is $H_9 - (\ln 10 + 0.45 + 0.0825) = 2.8289682540 - 2.8350850930$, the exact error of the two-term formula of Theorem C1.1.2.11.2.14.

*Proof of the relation $R_m = R_{m+1}$ for even $m$.* For even $m \ge 2$ the index $m + 1$ is odd and at least $3$. Then $B_{m+1} = 0$, and $(*)$ reads $R_m = R_{m+1}$. $\square$

A remainder that can be written down is of no use until it is shown to be small, and this is where the Fourier series of $B_m(\{x\})$ enters.

**Theorem C1.1.2.11.2.12 (the size of the remainder, TAOCP eq. 1.2.11.2(12)).** Let $m \ge 2$. Then:

- $|B_m(\{x\})| \le 4\, m!/(2\pi)^m$ for all real $x$;
- for even $m$, $B_m = (-1)^{m/2+1}\, 2\, m!\, \zeta(m)/(2\pi)^m$, where $\zeta(m) = \sum_{k \ge 1} k^{-m}$;
- for even $m$, $|B_m(\{x\})| \le |B_m|$, and $B_m(\{x\}) - B_m$ is zero or has the sign $(-1)^{m/2}$;
- if $f$ has $m$ continuous derivatives on $[a, b]$, then $|R_m(a, b)| \le \frac{4}{(2\pi)^m} \int_a^b |f^{(m)}(x)|\, dx$, and for even $m$ also $|R_m(a, b)| \le \frac{|B_m|}{m!} \int_a^b |f^{(m)}(x)|\, dx$.

Node: TAQ1B81939 · Lean: not yet stated

The bound shows that the remainder is of the size of the correction term with the same index, so a truncated series has an error of the order of its last term. The closed form for even $m$ says how the Bernoulli numbers grow: $|B_{2j}|/(2j)! \approx 2/(2\pi)^{2j}$. The numbers $B_{2j}$ themselves grow like $(2j)!/(2\pi)^{2j}$, and no geometric bound holds. The table of the largest values of $|B_m(x)|/m!$ on $[0, 1]$ shows how close the bound is.

| $m$ | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| largest $\lvert B_m(x)\rvert/m!$ | 0.083333 | 0.0080188 | 0.0013889 | 0.00020382 | $3.3069 \cdot 10^{-5}$ |
| bound $4/(2\pi)^m$ | 0.10132 | 0.016126 | 0.0025665 | 0.00040847 | $6.5010 \cdot 10^{-5}$ |

For even $m$ the largest value is $|B_m|/m!$, as the third item says; for $m = 2$ it is $|B_2|/2! = \frac1{12}$. The closed form gives $B_6 = 2 \cdot 720 \cdot \zeta(6)/(2\pi)^6 = 0.0238095 = \frac1{42}$.

*Proof.* Step 1: the Fourier series. Let $m \ge 2$. The function $x \mapsto B_m(\{x\})$ has period $1$. It is continuous, because $B_m(1) = B_m(0)$ by Theorem C1.1.2.11.2.9, and it is piecewise smooth, so its Fourier series $\sum_k c_k e^{2\pi i k x}$ converges to it at every point. The coefficients are $c_k^{(m)} = \int_0^1 B_m(x)\, e^{-2\pi i k x}\, dx$. For $k = 0$: $\int_0^1 B_m = \frac1{m+1} (B_{m+1}(1) - B_{m+1}(0)) = 0$. For $k \ne 0$ and $m \ge 2$ integrate by parts. The boundary term vanishes, since $B_m(1) = B_m(0)$ and the exponential is $1$ at both ends. Then

$$c_k^{(m)} = \frac{m}{2\pi i k}\, c_k^{(m-1)}.$$

For $m = 1$: $c_k^{(1)} = \int_0^1 (x - \frac12) e^{-2\pi i k x}\, dx = -\frac1{2\pi i k}$. By induction $c_k^{(m)} = -m!/(2\pi i k)^m$. So for $m \ge 2$,

$$B_m(\{x\}) = -m! \sum_{k \ne 0} \frac{e^{2\pi i k x}}{(2\pi i k)^m}.$$

Step 2: the bounds. Take absolute values: $|B_m(\{x\})| \le m! \cdot 2 \sum_{k \ge 1} (2\pi k)^{-m} = 2\, m!\, \zeta(m)/(2\pi)^m$. Since $\zeta(m) \le \zeta(2) = \pi^2/6 < 2$, this is less than $4\, m!/(2\pi)^m$.

Step 3: even $m$. Pair $k$ with $-k$. Since $(\pm 2\pi i k)^m = (-1)^{m/2} (2\pi k)^m$, the two terms add to a cosine:

$$B_m(\{x\}) = (-1)^{m/2+1}\, 2\, m! \sum_{k \ge 1} \frac{\cos 2\pi k x}{(2\pi k)^m}.$$

At $x = 0$ this is the formula for $B_m$. The cosines are at most $1$, so $|B_m(\{x\})| \le |B_m|$. Also $B_m(\{x\}) - B_m = (-1)^{m/2+1} 2\, m! \sum_k (\cos 2\pi k x - 1)/(2\pi k)^m$, and each term of the sum is at most $0$. So the difference has the sign $(-1)^{m/2}$ or is zero.

Step 4: the bounds for $R_m$ follow from the definition and the bounds on $B_m(\{x\})$. $\square$

The sign information in the third item is stronger than a bound, because it tells on which side of the truth a truncation lies.

**Theorem C1.1.2.11.2.13 (the remainder has the sign of the next term, TAOCP eq. 1.2.11.2(13)).** Let $m \ge 2$ be even, let $f$ have continuous derivatives up to order $m + 4$ on $[a, b]$, and suppose that $f^{(m+2)}$ and $f^{(m+4)}$ are both $\ge 0$ on $[a, b]$ or both $\le 0$. Then:

- $R_m(a, b) = \theta\, C_{m+2}(a, b) = \theta\, \frac{B_{m+2}}{(m+2)!} \bigl(f^{(m+1)}(b) - f^{(m+1)}(a)\bigr)$ for some $\theta$ with $0 \le \theta \le 1$;
- if the same signs hold on $[a, \infty)$, $f^{(m+1)}(x) \to 0$ and $\int_a^\infty |f^{(m)}|\, dx < \infty$, then $T = \lim_{b \to \infty} R_m(a, b)$ exists, and $T = -\theta\, \frac{B_{m+2}}{(m+2)!}\, f^{(m+1)}(a)$ for some $\theta$ with $0 \le \theta \le 1$.

Node: TAXBHY0X7D · Lean: not yet stated

The error of the formula after the correction with index $m$ lies between $0$ and the next correction, so the best place to stop a series of this kind is just before its smallest term, and the error is then at most that term. The hypothesis holds for $1/x$, for $\ln x$ and for any function whose derivatives of order $m + 2$ and $m + 4$ have one common sign on the interval. For $f(x) = 1/x$ and $n = 10$ the derivatives alternate in sign with the order, so the condition holds for even $m$, and the ratios $R_{m,10}/C_{m+2}$ are $0.734$ for $m = 2$, $0.558$ for $m = 4$ and $0.421$ for $m = 6$, all in $[0, 1]$ and falling as the series is cut later.

*Proof.* The idea is to write the remainder as an integral of $B_k(\{x\}) - B_k$ against $f^{(k)}$, a weight of one sign by Theorem C1.1.2.11.2.12, and to compare two such integrals whose weights have opposite signs.

Step 1: a formula for $R_{k-1}$ with even $k \ge 2$. From $(*)$ with $m = k - 1$, $R_{k-1} = C_k + R_k$. The definition gives $R_k = -\frac1{k!} \int B_k(\{x\}) f^{(k)}\, dx$ for even $k$, and $C_k = \frac{B_k}{k!} \int_a^b f^{(k)}\, dx$. So

$$R_{k-1}(a, b) = -\frac1{k!} \int_a^b \bigl(B_k(\{x\}) - B_k\bigr)\, f^{(k)}(x)\, dx. \tag{$**$}$$

Step 2: signs. By Theorem C1.1.2.11.2.12, $B_k(\{x\}) - B_k$ is zero or has the sign $(-1)^{k/2}$, and $B_k$ has the sign $(-1)^{k/2+1}$. So the factor $-(B_k(\{x\}) - B_k)$ has the sign of $B_k$. If $f^{(k)}$ has one sign on $[a, b]$, then $R_{k-1}$ is zero or has the sign of $B_k f^{(k)}$. The correction $C_k$ has the same sign, since $f^{(k-1)}(b) - f^{(k-1)}(a) = \int f^{(k)}$ has the sign of $f^{(k)}$.

Step 3: the ratio. For even $m$, $R_m = R_{m+1}$ and $R_m = C_{m+2} + R_{m+2}$, with $R_{m+2} = R_{m+3}$. Apply Step 2 with $k = m + 2$ to $R_{m+1} = R_m$: this has the sign of $B_{m+2} f^{(m+2)}$, the sign of $C_{m+2}$. So $R_m / C_{m+2} \ge 0$. Apply Step 2 with $k = m + 4$ to $R_{m+3} = R_{m+2}$: this has the sign of $B_{m+4} f^{(m+4)}$. The numbers $B_{m+2}$ and $B_{m+4}$ have opposite signs, and $f^{(m+2)}$, $f^{(m+4)}$ have the same sign. So $R_{m+2}$ has the sign opposite to $C_{m+2}$, and $R_{m+2}/C_{m+2} \le 0$. Hence $R_m/C_{m+2} = 1 + R_{m+2}/C_{m+2} \le 1$. If $C_{m+2} = 0$, then $f^{(m+2)} \equiv 0$ and $(**)$ shows $R_m = 0$, and any $\theta$ works.

Step 4: the tail. Apply the first part on $[a, b]$. The ratio $\theta_b$ is in $[0, 1]$. The integral $R_m(a, b)$ converges when $b \to \infty$ by Theorem C1.1.2.11.2.12 and the integrability of $f^{(m)}$. Also $C_{m+2}(a, b) \to -\frac{B_{m+2}}{(m+2)!} f^{(m+1)}(a)$. So the limit $T$ lies between $0$ and this number, which is the claim. $\square$

The formula and the bounds are now general. The first application is the function $1/x$, which gives the harmonic numbers.

**Theorem C1.1.2.11.2.14 (the formula for $1/x$, TAOCP eq. 1.2.11.2(14)).** For integers $n \ge 2$ and $m \ge 1$,

$$H_{n-1} = \ln n + \sum_{k=1}^{m} (-1)^{k-1} \frac{B_k}{k} \Bigl(\frac1{n^k} - 1\Bigr) + R_{mn}, \qquad R_{mn} = -\int_1^n \frac{B_m(\{x\})}{x^{m+1}}\, dx.$$

Node: TADJEMRBFT · Lean: not yet stated

This is Theorem C1.1.2.11.2.10 with $f(x) = 1/x$, where $\sum_{1 \le k < n} 1/k$ is $H_{n-1}$. The corrections have the factor $B_k/k$ and the powers of $n$ appear with negative exponents, while the constants $-(-1)^{k-1} B_k/k$ are the same for all $n$ and add up to Euler's constant in the next theorem. For $n = 10$ the sum is $H_9 = 2.8289682540$. With $m = 2$ the formula gives $\ln 10 + \frac{B_1}1 (\frac1{10} - 1) - \frac{B_2}{2}(\frac1{100} - 1) = 2.302585 + 0.45 + 0.082500 = 2.835085$, an error of $-0.0061168$. With $m = 4$ the value is $2.8267526$ and the error is $+0.0022157$, and with $m = 6$ it is $2.8307208$ and the error is $-0.0017526$. Each error equals $R_{m,10}$, and the errors alternate in sign while they shrink slowly, which is the behaviour Theorem C1.1.2.11.2.13 predicts.

*Proof.* The derivative is $f^{(k-1)}(x) = (-1)^{k-1} (k-1)!\, x^{-k}$. So $C_k = \frac{B_k}{k!} (-1)^{k-1} (k-1)! (n^{-k} - 1) = (-1)^{k-1} \frac{B_k}{k} (n^{-k} - 1)$. The integral is $\ln n$. For the remainder, $f^{(m)}(x) = (-1)^m m!\, x^{-m-1}$ and $(-1)^{m+1}/m! \cdot (-1)^m m! = -1$. $\square$

Letting $n$ grow in this formula isolates the constant that the harmonic numbers approach.

**Theorem C1.1.2.11.2.15 (Euler's constant, TAOCP eq. 1.2.11.2(15)).** The limit $\gamma = \lim_{n \to \infty} (H_n - \ln n)$ exists. For every $m \ge 1$ the first display below holds. For even $m = 2j$ there is a $\theta$ with $0 \le \theta \le 1$ such that the second display holds.

$$\gamma = \sum_{k=1}^{m} (-1)^k \frac{B_k}{k} + R_{m\infty}, \qquad R_{m\infty} = -\int_1^\infty \frac{B_m(\{x\})}{x^{m+1}}\, dx,$$

$$\gamma = \frac12 + \sum_{i=1}^{j} \frac{B_{2i}}{2i} + \theta\, \frac{B_{2j+2}}{2j+2}.$$

Node: TAC48KZF81 · Lean: not yet stated

The series $\frac12 + \frac1{12} - \frac1{120} + \frac1{252} - \frac1{240} + \cdots$ does not converge, since its terms fall at first and then grow. Each partial sum after an even index estimates $\gamma$ with an error between $0$ and the next term, so the accuracy is limited by the smallest term; a better value comes from the formula at a larger $n$, which Theorem C1.1.2.11.2.16 gives. The partial sums with $m = 2, 4, 6, 8$ are $0.583333$, $0.575000$, $0.578968$ and $0.574802$, against $\gamma = 0.5772157$. The errors $-0.0061$, $+0.0022$, $-0.0018$ and $+0.0024$ alternate in sign and do not shrink, since the series has been used past its smallest term. For $m = 4$, $\gamma - 0.575 = 0.0022157 = \theta \cdot \frac1{252}$ with $\theta = 0.558$.

*Proof.* The idea is to let $n \to \infty$ in Theorem C1.1.2.11.2.14, where everything depending on $n$ except the remainder disappears. For $m \ge 2$ Theorem C1.1.2.11.2.12 bounds $|B_m(\{x\})|$ by a constant, and $|f^{(m)}(x)| = m!\, x^{-m-1}$ is integrable on $[1, \infty)$. For $m = 1$ use $|B_1(\{x\})| \le \frac12$. So $R_{mn} \to R_{m\infty}$. In Theorem C1.1.2.11.2.14 let $n \to \infty$. The terms $n^{-k}$ go to $0$. So $H_{n-1} - \ln n \to -\sum_{k=1}^m (-1)^{k-1} \frac{B_k}k + R_{m\infty} = \sum_{k=1}^{m} (-1)^k \frac{B_k}{k} + R_{m\infty}$. Since $H_n - \ln n = H_{n-1} - \ln n + 1/n$, the limit of $H_n - \ln n$ exists and has the same value. For the formula with $\theta$ use $m = 2j$. The term $k = 1$ is $-B_1 = \frac12$, and the terms with odd $k \ge 3$ vanish. Theorem C1.1.2.11.2.13 with $a = 1$ and the tail form gives $R_{m\infty} = -\theta \frac{B_{m+2}}{(m+2)!} f^{(m+1)}(1)$. Here $f^{(m+1)}(1) = -(m+1)!$, so $R_{m\infty} = \theta B_{m+2}/(m+2)$. $\square$

Subtracting $\gamma$ from the formula for $H_{n-1}$ leaves a series in $1/n$ alone, which is the useful form for computing.

**Theorem C1.1.2.11.2.16 (the series for $H_n$, TAOCP eq. 1.2.11.2(16)).** Let $n \ge 1$ and $j \ge 1$. There is a number $\theta$ with $0 \le \theta \le 1$ such that the first display holds. For $j = 2$ it reads as the second display.

$$H_n = \ln n + \gamma + \frac1{2n} - \sum_{i=1}^{j} \frac{B_{2i}}{2i\, n^{2i}} - \theta\, \frac{B_{2j+2}}{(2j+2)\, n^{2j+2}},$$

$$H_n = \ln n + \gamma + \frac1{2n} - \frac1{12 n^2} + \frac1{120 n^4} - \frac{\theta}{252 n^6}.$$

Node: TA96315216 · Lean: not yet stated

This is the series of Section 1.2.7. The error is at most the first omitted term and has its sign. Convergence is not claimed: for $n$ fixed and $j$ large the terms eventually grow, so one chooses $j$ so that the next term is small. For $n = 10$ the value is $H_{10} = 2.9289682540$, while $\ln 10 + \gamma + \frac1{20} - \frac1{1200} + \frac1{1200000}$ is $2.9289682579$. The difference is $-3.93 \cdot 10^{-9}$ and $\frac1{252 \cdot 10^6} = 3.97 \cdot 10^{-9}$, so $\theta = 0.99$: the bound is nearly attained. For $n = 5$ the difference is $-2.44 \cdot 10^{-7}$ and the bound is $2.54 \cdot 10^{-7}$.

*Proof.* Put $m = 2j$ in Theorem C1.1.2.11.2.14 and subtract Theorem C1.1.2.11.2.15 for the same $m$:

$$H_{n-1} - \ln n - \gamma = \sum_{k=1}^{m} (-1)^{k-1} \frac{B_k}{k\, n^k} + \bigl(R_{mn} - R_{m\infty}\bigr).$$

Here $R_{mn} - R_{m\infty} = -T$ with $T = \lim_N R_m(n, N)$, the tail of Theorem C1.1.2.11.2.13. For $f = 1/x$ the derivatives of order $m + 2$ and $m + 4$ have the same sign, and $f^{(m+1)}(n) = -(m+1)!/n^{m+2}$. So $T = \theta B_{m+2}/((m+2) n^{m+2})$ with $0 \le \theta \le 1$. The terms with $k = 1$ and with even $k = 2i$ are $-\frac1{2n}$ and $-\frac{B_{2i}}{2i\, n^{2i}}$; the other terms vanish. Add $1/n$ to pass from $H_{n-1}$ to $H_n$. $\square$

The second application is $\ln x$. Its sum is $\ln (n-1)!$, and the same derivation gives a formula whose limit exposes the unknown constant in Stirling's series.

**Theorem C1.1.2.11.2.17 (the formula for $\ln x$, TAOCP eq. 1.2.11.2(17)).** Let $n \ge 2$ and $m \ge 2$ be integers, and let $R_{mn} = \frac1m \int_1^n B_m(\{x\})\, x^{-m}\, dx$. Then

$$\ln (n-1)! = n \ln n - n + 1 - \tfrac12 \ln n + \sum_{k=2}^{m} \frac{(-1)^k B_k}{k(k-1)} \bigl(n^{1-k} - 1\bigr) + R_{mn}.$$

Node: TAMPNGG8K6 · Lean: not yet stated

This is Theorem C1.1.2.11.2.10 with $f(x) = \ln x$. The sum $\sum_{1 \le k < n} \ln k$ is $\ln (n-1)!$, the integral is $n \ln n - n + 1$, the term with $k = 1$ is $B_1 \ln n = -\frac12 \ln n$, and the terms with $k \ge 2$ use the derivatives of $1/x$. For $n = 10$, $\ln 9! = 12.8018275$ and the terms before the sum give $10 \ln 10 - 10 + 1 - \frac12 \ln 10 = 12.8745584$. With $m = 2$ the value is $12.7995584$, with $m = 4$ it is $12.8023334$ and with $m = 6$ it is $12.8015397$. The errors are $+0.00227$, $-0.00051$ and $+0.00029$, each equal to $R_{m,10}$, and they again alternate and shrink.

*Proof.* For $k \ge 2$, $f^{(k-1)}(x) = (-1)^{k-2} (k-2)!\, x^{1-k}$. So $C_k = \frac{B_k}{k!} (-1)^k (k-2)! (n^{1-k} - 1) = \frac{(-1)^k B_k}{k(k-1)} (n^{1-k} - 1)$. For the remainder, $f^{(m)}(x) = (-1)^{m-1} (m-1)!\, x^{-m}$ and $\frac{(-1)^{m+1}}{m!} (-1)^{m-1} (m-1)! = \frac1m$. $\square$

Letting $n$ grow now gives Stirling's series, with the constant $\sigma$ defined as a limit.

**Theorem C1.1.2.11.2.18 (Stirling's series for $\ln n!$, TAOCP eq. 1.2.11.2(18)).** The limit $\sigma = \lim_{n \to \infty} \bigl(\ln n! - (n + \frac12)\ln n + n\bigr)$ exists. For even $m = 2j$ the error of the series below is $\theta$ times the first omitted term $B_{2j+2}/((2j+2)(2j+1)\, n^{2j+1})$, with $0 \le \theta \le 1$. The first terms of the series are $\frac1{12 n} - \frac1{360 n^3} + \frac1{1260 n^5} - \frac1{1680 n^7}$. For every $m \ge 2$,

$$\ln n! = \bigl(n + \tfrac12\bigr) \ln n - n + \sigma + \sum_{k=2}^{m} \frac{(-1)^k B_k}{k(k-1)\, n^{k-1}} + O(n^{-m}).$$

Node: TA2ESFXPF9 · Lean: not yet stated

The formula does not determine $\sigma$; it only shows that the limit exists, and Theorem C1.1.2.11.2.20 proves that $\sigma = \frac12 \ln 2\pi$. With this value, $0.9189385332$, and $n = 10$, the true value is $\ln 10! = 15.1044125731$. The sum through $\frac1{360 n^3}$ gives $15.1044125652$, an error of $+7.9 \cdot 10^{-9}$ against the first omitted term $+\frac1{1260 n^5} = 7.9 \cdot 10^{-9}$. Through $\frac1{1260 n^5}$ the error is $-5.9 \cdot 10^{-11}$ and the next term is $-\frac1{1680 n^7} = -6.0 \cdot 10^{-11}$, so each truncation is within a few percent of the theorem's prediction. The same formula also estimates the constant itself: the partial sums of $\sigma = 1 + \sum_{k=2}^m (-1)^{k+1} B_k/(k(k-1)) + R_{m\infty}$ for $m = 2, 4, 6$ are $0.91667$, $0.91944$ and $0.91865$.

*Proof.* Step 1: the constant. Theorem C1.1.2.11.2.17 gives $\ln (n-1)! - (n - \frac12) \ln n + n = 1 - \sum_{k=2}^m \frac{(-1)^k B_k}{k(k-1)} + \sum_{k=2}^m \frac{(-1)^k B_k}{k(k-1)\, n^{k-1}} + R_{mn}$. By Theorem C1.1.2.11.2.12 and $\int_1^\infty x^{-m}\, dx < \infty$ for $m \ge 2$, the remainder $R_{mn}$ tends to $R_{m\infty}$. So the left side has a limit, and it is the constant $\sigma$, because $\ln n! = \ln (n-1)! + \ln n$. Thus $\sigma = 1 + \sum_{k=2}^m \frac{(-1)^{k+1} B_k}{k(k-1)} + R_{m\infty}$.

Step 2: the series. Subtract the formula for the constant. Then $\ln (n-1)! = (n - \frac12)\ln n - n + \sigma + \sum_{k=2}^m \frac{(-1)^k B_k}{k(k-1)\, n^{k-1}} - T_m(n)$, with $T_m(n) = R_{m\infty} - R_{mn}$ the tail. Add $\ln n$.

Step 3: the error. By Theorem C1.1.2.11.2.12 with $m + 1$ in place of $m$, and $f^{(m+1)}(x) = (-1)^m m!\, x^{-m-1}$, the tail satisfies $|T_{m+1}(n)| \le \frac{4\, m!}{(2\pi)^{m+1}} \int_n^\infty x^{-m-1}\, dx = O(n^{-m})$. So the series through $k = m + 1$ has the error $O(n^{-m})$. The term with $k = m + 1$ is itself $O(n^{-m})$, so the series through $k = m$ has the error $O(n^{-m})$.

Step 4: the sign. For even $m$ apply Theorem C1.1.2.11.2.13 with $f = \ln x$, whose derivatives of order $m + 2$ and $m + 4$ have the same sign. Then $T_m(n) = -\theta\, \frac{B_{m+2}}{(m+2)!} f^{(m+1)}(n)$ and $f^{(m+1)}(n) = m!/n^{m+1}$, so $-T_m(n) = \theta\, \frac{B_{m+2}}{(m+2)(m+1)\, n^{m+1}}$, which is $\theta$ times the term with $k = m + 2$. $\square$

Exponentiating the series gives the form in which Stirling's formula is usually quoted.

**Theorem C1.1.2.11.2.19 (Stirling's series for $n!$, TAOCP eq. 1.2.11.2(19)).** As $n \to \infty$,

$$n! = \sqrt{2\pi n}\,\Bigl(\frac ne\Bigr)^n \Bigl(1 + \frac1{12 n} + \frac1{288 n^2} - \frac{139}{51840\, n^3} - \frac{571}{2488320\, n^4} + O\bigl(n^{-5}\bigr)\Bigr).$$

Node: TA7RWZC321 · Lean: `TAOCP.S1_2_11.eq19_stirling`

This is the exponential of eq. (18) with $\sigma = \frac12 \ln 2\pi$, and the coefficients are those of $\exp\bigl(\frac t{12} - \frac{t^3}{360} + \cdots\bigr)$ with $t = 1/n$. The next coefficient is $\frac{163879}{209018880} \approx 0.00078$, and the proof below can be pushed one step further with one more term of the exponent. For $n = 10$ the exact ratio $n!/(\sqrt{2\pi n} (n/e)^n)$ is $1.00836535913$, while the polynomial gives $1 + 0.008333333 + 0.000347222 - 0.000002681 - 0.000000229 = 1.00836535128$. The difference $7.85 \cdot 10^{-9}$ times $n^5$ is $0.000785$, close to the next coefficient $0.00078$. For $n = 5$ the ratio is $1.01678398583$ and the polynomial gives $1.01678373778$. Even for $n = 1$ the series gives $1.0839$ against the true ratio $1.0844$.

*Proof.* The idea is to exponentiate the series of eq. (18) and multiply out. Let $t = 1/n$. By Theorem C1.1.2.11.2.18 with $m = 5$ and Theorem C1.1.2.11.2.20, $\ln n! - \ln(\sqrt{2\pi n} (n/e)^n) = S(t) = \frac t{12} - \frac{t^3}{360} + O(t^5)$. Exponentiate. Since $e^{O(t^5)} = 1 + O(t^5)$,

$$e^{S(t)} = e^{t/12}\, e^{-t^3/360} \bigl(1 + O(t^5)\bigr).$$

The first factor is $1 + \frac t{12} + \frac{t^2}{288} + \frac{t^3}{10368} + \frac{t^4}{497664} + O(t^5)$. The second is $1 - \frac{t^3}{360} + O(t^6)$. Multiply them. The coefficient of $t^3$ is $\frac1{10368} - \frac1{360} = \frac{5 - 144}{51840} = -\frac{139}{51840}$. The coefficient of $t^4$ is $\frac1{497664} - \frac1{12 \cdot 360} = \frac{5 - 576}{2488320} = -\frac{571}{2488320}$. The coefficients of $t$ and $t^2$ are $\frac1{12}$ and $\frac1{288}$. $\square$

The proof just given used the value of $\sigma$, which the summation formula cannot supply, so that value comes next.

**Theorem C1.1.2.11.2.20 (the value of $\sigma$, TAOCP Section 1.2.11.2).** The constant of Theorem C1.1.2.11.2.18 is $\sigma = \frac12 \ln 2\pi$. Also $\binom{2n}{n} \sqrt{\pi n}/4^n \to 1$.

Node: none

Euler's formula gives the form of $\ln n!$ and leaves one constant open. The central binomial coefficient is the link: it is a ratio of three factorials in which the factors of the form $n^{n+1/2} e^{-n}$ cancel and only $e^\sigma$ is left, and Wallis' integrals give the value of the same ratio independently. The ratio $\binom{2n}n \sqrt{\pi n}/4^n$ is $0.98758$ for $n = 10$ and $0.99875$ for $n = 100$, close to $1 - \frac1{8n}$, which is $0.98750$ and $0.99875$.

*Proof.* Step 1: Wallis. Let $W_k = \int_0^{\pi/2} \sin^k x\, dx$. Integration by parts gives $W_k = \frac{k-1}k W_{k-2}$, with $W_0 = \frac\pi2$ and $W_1 = 1$. So $W_{2n} = \frac\pi2 \binom{2n}n 4^{-n}$ and $W_{2n+1} = 4^n / \bigl((2n+1)\binom{2n}n\bigr)$. On $[0, \pi/2]$ the power $\sin^k x$ falls with $k$, so $W_{2n+1} \le W_{2n} \le W_{2n-1} = \frac{2n+1}{2n} W_{2n+1}$. Thus $W_{2n}/W_{2n+1} \to 1$, that is

$$\frac\pi2\, \binom{2n}n^2\, \frac{2n+1}{16^n} \to 1, \qquad\text{so}\qquad \binom{2n}n \sim \frac{4^n}{\sqrt{\pi n}}.$$

Step 2: Stirling. Theorem C1.1.2.11.2.18 with $m = 2$ gives $n! = e^\sigma \sqrt n\, (n/e)^n (1 + O(1/n))$. Then

$$\binom{2n}n = \frac{(2n)!}{n!^2} = \frac{e^\sigma \sqrt{2n}\, (2n/e)^{2n}}{e^{2\sigma}\, n\, (n/e)^{2n}} (1 + O(1/n)) = \frac{\sqrt 2\, 4^n}{e^\sigma \sqrt n}(1 + O(1/n)).$$

Compare with Step 1: $\sqrt 2\, e^{-\sigma} = 1/\sqrt\pi$, so $e^\sigma = \sqrt{2\pi}$ and $\sigma = \frac12 \ln 2\pi$. The second claim is Step 1. $\square$

Section 1.2.11.1 needs Stirling's series for $\Gamma$ at real arguments, not only for factorials, and the next two results supply it.

**Theorem C1.1.2.11.2.21 (Stirling's series for real arguments, TAOCP Section 1.2.11.2, exercise 6).** For a fixed integer $M \ge 1$ and real $y \to \infty$,

$$\ln \Gamma(y) = \bigl(y - \tfrac12\bigr) \ln y - y + \tfrac12 \ln 2\pi + \sum_{k=2}^{M} \frac{(-1)^k B_k}{k(k-1)\, y^{k-1}} + O\bigl(y^{-M}\bigr).$$

Node: none

At an integer $y = n$ the left side is $\ln (n-1)! = \ln n! - \ln n$, and the right side is the series of Theorem C1.1.2.11.2.18 minus $\ln n$, so the theorem extends that series from the integers to all large real $y$. The integer case cannot reach non-integer $y$ by itself, and the proof adds two ingredients: the difference $\Gamma(y+1)/\Gamma(y) = y$, and the behaviour of $\Gamma(x + s)/\Gamma(x)$ for $0 < s < 1$, which convexity controls. For $y = 5.5$ the value is $\ln \Gamma(5.5) = 3.9578139676$, and the series gives $3.9578305095$ with $M = 2$, $3.9578138137$ with $M = 4$ and $3.9578139714$ with $M = 6$. The last error is $-3.7 \cdot 10^{-9}$, and the first omitted term for $M = 6$ is $-\frac1{1680\, y^7} = -3.9 \cdot 10^{-9}$.

*Proof.* Let $A_M(y)$ be the right side without the $O$ term, and let $D_M(y) = \ln \Gamma(y) - A_M(y)$. The idea is to know $D_M$ on the integers from Theorem C1.1.2.11.2.18, to show that it changes slowly from $y$ to $y+1$, and to move from the integers to any real $y$ by summing these small changes.

Step 1: the difference of $A_M$. Put $e_M(y) = A_M(y + 1) - A_M(y) - \ln y$. Since $\Gamma(n) = (n-1)!$, Theorem C1.1.2.11.2.18 gives $D_M(n) = O(n^{-M})$ on the integers, and $e_M(n) = D_M(n) - D_M(n+1) = O(n^{-M})$. The function $e_M(y)$ has a Taylor expansion $\sum_{j \le J} e_j y^{-j} + O(y^{-J-1})$ for each $J$. A series whose values on the integers are $O(n^{-M})$ has no term below $y^{-M}$. So $e_M(y) = O(y^{-M})$ for real $y$. Apply this with $M + 1$ in place of $M$: $e_{M+1}(y) = O(y^{-M-1})$, and $D_{M+1}(y + 1) - D_{M+1}(y) = -e_{M+1}(y) = O(y^{-M-1})$.

Step 2: the limit along a shift. Claim: $D_{M+1}(y + N) \to 0$ when $N \to \infty$ through the integers, for each real $y > 0$. Write $y = x + r$ with $x \in (0, 1]$ and $r$ a non-negative integer. It is enough to treat $y = x$. For $x = 1$ this is Theorem C1.1.2.11.2.18. Let $0 < x < 1$. The function $\ln\Gamma$ is convex on $(0, \infty)$, because $\Gamma(a) = \int_0^\infty t^{a-1}e^{-t}\, dt$ and Hölder's inequality gives $\Gamma(\lambda a + (1-\lambda) b) \le \Gamma(a)^\lambda \Gamma(b)^{1-\lambda}$. Since $N + x = (1-x) N + x (N+1)$, convexity gives $\Gamma(N + x) \le \Gamma(N)^{1-x} \Gamma(N+1)^x = \Gamma(N)\, N^x$. Since $N + 1 = x (N + x) + (1-x)(N + x + 1)$, convexity gives $\Gamma(N + 1) \le \Gamma(N+x)^x \Gamma(N + x + 1)^{1-x} = \Gamma(N+x)\,(N+x)^{1-x}$. Together,

$$N^{1-x} (N+x)^{x-1} \le \frac{\Gamma(N + x)}{\Gamma(N)\, N^x} \le 1.$$

The left side tends to $1$. So $\ln\Gamma(N + x) - \ln\Gamma(N) - x \ln N \to 0$. A Taylor expansion gives $A_{M+1}(N + x) - A_{M+1}(N) - x \ln N \to 0$. Subtract: $D_{M+1}(N + x) - D_{M+1}(N) \to 0$, and $D_{M+1}(N) \to 0$ by Step 1. So $D_{M+1}(N + x) \to 0$.

Step 3: the sum. For each $N$, $D_{M+1}(y) = D_{M+1}(y + N) - \sum_{k=0}^{N-1} \bigl(D_{M+1}(y + k + 1) - D_{M+1}(y + k)\bigr)$. Let $N \to \infty$. Then $|D_{M+1}(y)| \le \sum_{k \ge 0} O\bigl((y + k)^{-M-1}\bigr) = O(y^{-M})$. Finally $A_{M+1} - A_M$ is the term with $k = M + 1$, which is $O(y^{-M})$. So $D_M(y) = O(y^{-M})$. $\square$

The last step is the shift: the same series with $y = x + s$ re-expanded in powers of $1/x$, with Bernoulli polynomials in place of the numbers.

**Theorem C1.1.2.11.2.22 (Stirling's series with a shift, TAOCP Section 1.2.11.2).** Let $s$ be a fixed real number and $m \ge 1$. As $x \to \infty$,

$$\ln \Gamma(x + s) = \bigl(x + s - \tfrac12\bigr)\ln x - x + \tfrac12 \ln 2\pi + \sum_{j=1}^{m} \frac{(-1)^{j+1} B_{j+1}(s)}{j(j+1)}\, x^{-j} + O\bigl(x^{-m-1}\bigr).$$

Node: none

For $s = 0$ the sum has the terms $k = j + 1$ of Theorem C1.1.2.11.2.21, so this is the same series, and for $s \ne 0$ the numbers $B_{j+1}$ are replaced by the polynomials $B_{j+1}(s)$. The theorem is the tool of Lemma C1.1.2.11.1.21, which turns it into the expansion of $\Gamma(x + s)/\Gamma(x)$ in powers of $1/x$. For $s = 0.3$ and $x = 10$ the errors with $m = 1, 2, 3, 5$ are $-6.9 \cdot 10^{-5}$, $1.0 \cdot 10^{-6}$, $1.1 \cdot 10^{-7}$ and $-5.6 \cdot 10^{-10}$. Multiplied by $x^{m+1}$ they are $-0.0069$, $0.0010$, $0.0011$ and $-0.00056$, and the scaled errors stay bounded, as the $O$ term requires. At $x = 40$ the scaled errors for $m = 1, 2, 3, 5$ are $-0.0070$, $0.00093$, $0.0011$ and $-0.00058$, almost unchanged.

*Proof.* The idea is to substitute $y = x + s$ in Theorem C1.1.2.11.2.21 and re-expand, and then to identify the coefficients with the Bernoulli polynomials by differentiating in $s$, because both sides then satisfy the same differential relation in $s$ and agree at $s = 0$.

Step 1: change of variable. Put $y = x + s$ in Theorem C1.1.2.11.2.21 with $M = m + 1$:

$$\ln \Gamma(x + s) = \bigl(x + s - \tfrac12\bigr)\bigl(\ln x + \ln(1 + \tfrac sx)\bigr) - x - s + \tfrac12 \ln 2\pi + \sum_{k=2}^{m+1} \frac{(-1)^k B_k}{k(k-1)}\, (x + s)^{1-k} + O(x^{-m-1}).$$

Expand $\ln(1 + s/x)$ and $(x + s)^{1-k} = x^{1-k} (1 + s/x)^{1-k}$ in powers of $1/x$ with the error $O(x^{-m-1})$. The result is $(x + s - \frac12)\ln x - x + \frac12 \ln 2\pi + \sum_{j=1}^{m} c_j(s)\, x^{-j} + O(x^{-m-1})$, where $c_j(s)$ is a polynomial in $s$. It remains to show $c_j(s) = (-1)^{j+1} B_{j+1}(s)/(j(j+1))$.

Step 2: the formal series. With $u = 1/x$ let $\Lambda(s, u)$ be the formal power series in $u$ that is the expansion of

$$\Lambda(s, u) = \Bigl(\frac1u + s - \frac12\Bigr) \ln(1 + su) - s + \sum_{k \ge 2} \frac{(-1)^k B_k}{k(k-1)} \Bigl(\frac u{1 + su}\Bigr)^{k-1}.$$

Its coefficient of $u^j$ is $c_j(s)$. Let $\Phi(s, u) = \sum_{j \ge 1} \frac{(-1)^{j+1} B_{j+1}(s)}{j(j+1)} u^j$. Both are formal series in $u$ with polynomial coefficients in $s$. At $s = 0$ the logarithm and the term $-s$ vanish, and $\Lambda(0, u) = \sum_{k \ge 2} \frac{(-1)^k B_k}{k(k-1)} u^{k-1} = \Phi(0, u)$, since $B_{j+1}(0) = B_{j+1}$. To show $\Lambda = \Phi$, differentiate in $s$.

Step 3: the derivative of $\Phi$. By Theorem C1.1.2.11.2.9, $\partial_s B_{j+1}(s) = (j+1) B_j(s)$. So $\partial_s \Phi = \sum_{j \ge 1} \frac{(-1)^{j+1}}{j} B_j(s)\, u^j$.

Step 4: the derivative of $\Lambda$. Let $v = u/(1 + su)$, which is the expansion of $1/(x + s)$. Then $\partial_s v = -v^2$. The first two parts of $\Lambda$ have the derivative $\ln(1 + su) + (\frac1u + s - \frac12) \frac u{1 + su} - 1 = \ln(1 + su) - \frac v2$. For $k \ge 2$ the derivative of $\frac{(-1)^k B_k}{k(k-1)} v^{k-1}$ is $\frac{(-1)^{k+1} B_k}{k} v^k$. Since $B_1 = -\frac12$, the term $-\frac v2$ equals $\frac{(-1)^{1+1} B_1}{1} v$. So

$$\partial_s \Lambda = \ln(1 + su) + \sum_{k \ge 1} \frac{(-1)^{k+1} B_k}{k}\, v^k.$$

Step 5: the coefficient identity. By Steps 3 and 4 it is enough to show

$$\sum_{j \ge 1} \frac{(-1)^{j+1}}{j} B_j(s)\, u^j = \ln(1 + su) + \sum_{i \ge 1} \frac{(-1)^{i+1} B_i}{i} \Bigl(\frac u{1 + su}\Bigr)^i.$$

Take the coefficient of $u^j$. On the left it is $\frac{(-1)^{j+1}}j \sum_{i=0}^{j} \binom ji B_i\, s^{j-i}$, by Definition C1.1.2.11.2.8. On the right, $(1 + su)^{-i} = \sum_l \binom{-i}{l} s^l u^l$ and $\binom{-i}{l} = (-1)^l \binom{i+l-1}{l}$. So the term with index $i \ge 1$ contributes, with $l = j - i$, the amount $\frac{(-1)^{i+1} B_i}{i} (-1)^{j-i} \binom{j-1}{j-i} s^{j-i} = (-1)^{j+1} \frac{B_i}{i} \binom{j-1}{i-1} s^{j-i}$. Since $\frac1j \binom ji = \frac1i \binom{j-1}{i-1}$, this equals the term $i$ on the left. The term $i = 0$ on the left is $(-1)^{j+1} s^j/j$, the coefficient of $u^j$ in $\ln(1 + su)$. So the identity holds.

Step 6: the conclusion. The series $\Lambda - \Phi$ has $\partial_s(\Lambda - \Phi) = 0$ and value $0$ at $s = 0$. A polynomial in $s$ with zero derivative and zero value at $0$ is zero. So every coefficient of $\Lambda - \Phi$ vanishes, and $c_j(s) = (-1)^{j+1} B_{j+1}(s)/(j(j+1))$. $\square$

### Algorithms and programs

Section 1.2.11.2 has no algorithm and no program. The recursion of Theorem C1.1.2.11.2.7 is nevertheless a short procedure for the Bernoulli numbers: start with $B_0 = 1$ and use $B_{n-1} = -\frac1n \sum_{k=0}^{n-2}\binom nk B_k$ for $n = 2, 3, \ldots$ in exact rational arithmetic. A reader can reproduce the values of Theorem C1.1.2.11.2.5 and the checks of this chapter with this procedure and the closed form of Theorem C1.1.2.11.2.12.

### The exercises

Exercises 1 and 2 are the foundation: exercise 1 is the recursion of Theorem C1.1.2.11.2.7, and exercise 2 asks why the Bernoulli polynomials must have the two properties that the proof of Theorem C1.1.2.11.2.10 uses, so it is the best test of that proof. Exercise 3 sharpens the sign statement of Theorem C1.1.2.11.2.13 for a function with one derivative of constant sign, and exercise 4 turns the third property of Theorem C1.1.2.11.2.9 into formulas for sums of powers. Exercises 5 and 6 are the value of $\sigma$ and Stirling's series for real arguments, Theorems C1.1.2.11.2.20 and C1.1.2.11.2.21. Exercises 7 to 9 apply the summation formula to new functions, and each gives an expansion that can be checked on numbers.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.11.2-1 | 18 | M | K1 | not yet stated | X1, 1.2.11.2-1 |
| 1.2.11.2-2 | 20 | HM | K1 | not yet stated | X1, 1.2.11.2-2 |
| 1.2.11.2-3 | 20 | HM | K1 | not yet stated | X1, 1.2.11.2-3 |
| 1.2.11.2-4 | 20 | ▶ HM | K3 | not yet stated | X1, 1.2.11.2-4 |
| 1.2.11.2-5 | 30 | HM | K1 | not yet stated | X1, 1.2.11.2-5 |
| 1.2.11.2-6 | 30 | ▶ HM | K1 | not yet stated | X1, 1.2.11.2-6 |
| 1.2.11.2-7 | 32 | ▶ HM | K4 | not yet stated | X1, 1.2.11.2-7 |
| 1.2.11.2-8 | 23 | M | K4 | not yet stated | X1, 1.2.11.2-8 |
| 1.2.11.2-9 | 25 | ▶ M | K4 | not yet stated | X1, 1.2.11.2-9 |

For several of the exercises the results above give a direct route, and each remark below uses nothing else.

For exercise 2, the derivative rule of Theorem C1.1.2.11.2.9 fixes $B_m(x)$ up to an additive constant, and the condition $B_{m+1}(1) = B_{m+1}(0)$ gives $\int_0^1 B_m(x)\, dx = \frac{B_{m+1}(1) - B_{m+1}(0)}{m+1} = 0$, which fixes the constant. The proof of Theorem C1.1.2.11.2.10 uses exactly these two properties, because the boundary terms of the integration by parts cancel only when $B_{m+1}(1) = B_{m+1}(0)$; a sequence with the first property alone gives a formula with extra terms.

For exercise 3, let $m$ be even and let $f^{(m)}$ have one sign, say $f^{(m)} \ge 0$. By Step 1 of the proof of Theorem C1.1.2.11.2.13, $R_{m-1} = \frac{1}{m!} \int (B_m - B_m(\{x\}))\, f^{(m)}\, dx$ and $R_m = R_{m-1} - C_m$. By Theorem C1.1.2.11.2.12, $0 \le (B_m - B_m(\{x\}))/B_m \le 2$. So $R_{m-1}/C_m$ lies in $[0, 2]$, and $|R_m| = |C_m| \cdot |1 - R_{m-1}/C_m| \le |C_m|$.

For exercise 4, Theorem C1.1.2.11.2.9 gives $B_{m+1}(k + 1) - B_{m+1}(k) = (m+1) k^m$. Add this over $0 \le k < n$ to get $S_m(n) = \sum_{0 \le k < n} k^m = \frac{B_{m+1}(n) - B_{m+1}}{m+1}$. For $m = 3$ and $n = 10$ the value is $(B_4(10) - B_4)/4 = 2025 = 0^3 + 1^3 + \cdots + 9^3$.

For exercise 7, apply Theorem C1.1.2.11.2.10 with $f(x) = x \ln x$ and add $f(n)$. The result is $\ln \prod_{k \le n} k^k = (\frac{n^2}2 + \frac n2 + \frac1{12}) \ln n - \frac{n^2}4 + \ln \mathcal A + O(n^{-2})$, where $\mathcal A = 1.2824271291\ldots$ is the constant of Glaisher and Kinkelin. For $n = 10, 100, 1000$ the error times $n^2$ is $0.0013869$, $0.0013889$ and $0.0013889$, close to $\frac1{720}$, the next correction term.

For exercise 8, put $N = an^2 + bn$ in Theorem C1.1.2.11.2.18 and expand $\ln N = \ln a + 2 \ln n + \ln(1 + \frac b{an})$. The result is $\ln\bigl((an^2+bn)!\bigr) = (an^2 + bn + \frac12)(\ln a + 2 \ln n) - an^2 + \frac{b^2}{2a} + \frac12 \ln 2\pi + \bigl(\frac b{2a} - \frac{b^3}{6a^2}\bigr) \frac1n + O(n^{-2})$. Carried one step further, the same expansion gives the coefficient $\frac1{12a} - \frac{b^2}{4a^2} + \frac{b^4}{12a^3}$ of $n^{-2}$. For $a = 2$, $b = 3$ this is $\frac{31}{96} = 0.32292$, and the residual times $n^2$ is $0.2990$, $0.3203$ and $0.3227$ for $n = 10, 100, 1000$.

For exercise 9, apply Theorem C1.1.2.11.2.19 to $(2n)!$ and to $n!^2$. The result is $\binom{2n}n = \frac{4^n}{\sqrt{\pi n}} \bigl(1 - \frac1{8n} + \frac1{128 n^2} + \frac5{1024 n^3} + O(n^{-4})\bigr)$. For $n = 10$ and $n = 100$ the relative error times $n^4$ is $-0.0008$ and $-0.00066$.

### Lean

The Lean file states and proves the elementary part of the section: the sawtooth, the two summation formulas for one interval and for a range, the generating-function definition of the Bernoulli numbers and polynomials with their basic properties, and the leading term of Stirling's formula, that $n!$ divided by $\sqrt{2\pi n}\,(n/e)^n$ tends to $1$. Euler's formula with a general number of corrections, the bounds on the remainder and the series for $\ln n!$ are not stated in Lean, so for those the proofs above are the only argument.

Several statements are weaker than the text. The formulas for one interval and for a range assume that $f$ has a continuous derivative on the whole real line, and the second is stated for $n \ge 1$ as a sum over $1 \le k < n$. The generating function is stated without division, as the product of the series of $B_k/k!$ with $e^z - 1$ being $z$. For the first Bernoulli numbers the file gives $B_0$ to $B_4$, not all up to $B_{12}$. Of the properties of the polynomials it proves the derivative rule $B_{m+1}'(x) = (m+1)B_m(x)$ and $B_m(1) = B_m(0)$ for $m \ge 2$, and not the difference rule. For Stirling's formula it proves only the limit, with none of the correction terms.

### Notes and history

The formula was found by L. Euler, in papers of 1732 to 1736, and independently by C. Maclaurin, who printed it in his *Treatise of Fluxions* of 1742. The Bernoulli numbers appear in the work of Jakob Bernoulli on sums of powers, printed in 1713 after his death. Exercise 4 gives the form of that result in the notation of this section.

A. de Moivre found the series for $\ln n!$ with an unknown constant, and J. Stirling found that the constant is $\frac12 \ln 2\pi$. Both results were printed in 1730. Wallis' product was printed in 1656.

The series of Theorems C1.1.2.11.2.16 and C1.1.2.11.2.18 are asymptotic series in the sense that H. Poincaré defined in 1886. For fixed $n$ they diverge, since the closed form of Theorem C1.1.2.11.2.12 shows that $|B_{2j}|$ grows like $(2j)!/(2\pi)^{2j}$. They are useful all the same because of the bound "between $0$ and the next term".

Theorem C1.1.2.11.2.22 is not an equation of the section. It is the form of Stirling's series that Section 1.2.11.1 uses to expand $\Gamma(x + s)/\Gamma(x)$, and this chapter proves it for that reason.
