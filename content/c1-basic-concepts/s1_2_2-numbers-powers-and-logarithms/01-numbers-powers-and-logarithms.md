---
title: Numbers, powers and logarithms
follows: "1.2.2"
nodes: [1.2.2-def-numbers, TAVBEJT77H, TA6FMM8TYB, TAKY3A91VT, TAQFZ535TS, TAHES3Y1A1, TA6T2TS35A, TA5VGG8ZP8, TAJFAWPZ3F, TAGZ83HEKX, TAT7EWGNPG, TAVXQEFH0N, TAD8ZTHRVQ, TAR1FK2HA8, TAV0DK3C55, TA0T0P4C7M, TA34KYJZZN, TA3K5VA1YD, TAZ9CREP22, TA73S9TGH1]
sources: []
reads_with: []
requires: [P1, P2, P7, C1.1.2.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Numbers, powers and logarithms

### Overview

Section 1.2.2 of TAOCP lists the kinds of number that the book uses: integers, rational numbers, real numbers and complex numbers. It defines a real number by its decimal expansion and gives the bounds that the expansion means. Then it defines the power $b^x$ in four steps: for integer $x$ by a recursion, for fractions $x$ by roots, for real $x$ by squeezing between the powers with finite decimal exponents, and for a base $b < 1$ by a reduction to $b > 1$. The logarithm $\log_b y$ is the inverse of this power. The section proves nothing in detail, and it leaves the proofs of the laws to the exercises. It derives the rules for the logarithm of a product, of a power and of a change of base, and it introduces $\lg$ and $\ln$. It ends with a way to compute $\log_{10} x$ in binary, one bit for each squaring. The section uses the induction of Section 1.2.1. The handbook proves the laws here in full, because the later sections use them without comment.

### The ideas

**A real number is a decimal expansion.** The book does not build the real numbers from the rational numbers by cuts or by Cauchy sequences. It takes an expansion $n + 0.d_1 d_2 d_3 \ldots$ as the definition and reads it as a sequence of bounds that squeeze the number. Each new digit cuts the interval of width $10^{-k}$ into ten parts and picks one. C1 follows this plan and proves one fact that the book takes for granted: each number has exactly one such expansion, so no two expansions mean the same number.

**Every power is a squeeze.** For an integer exponent, $b^n$ is a product, and the laws of exponents come from induction. For a fraction $p/q$, the power is the $q$th root of $b^p$. For a real exponent, take the decimal truncations $t_k$ of the exponent. Then $b^{t_k}$ is a known number that rises with $k$, and $b^{t_k + 10^{-k}}$ is a known number that falls with $k$. The gap between the two shrinks to zero, so exactly one number lies between all the pairs. That number is $b^x$.

**A logarithm reads the squeeze backwards.** Given $y$, find the integer $n$ and the digits $d_1, d_2, \ldots$ one at a time, so that $b$ to the power of each truncation stays at or below $y$. The limit is $\log_b y$. This is a proof that the logarithm exists. It is also the first method of computation, because it is an algorithm: compare $y$ with powers of $b$.

**The three rules of the logarithm are the laws of exponents in a different dress.** The law $b^{x+y} = b^x b^y$ gives $\log_b(xy) = \log_b x + \log_b y$. The law $(b^x)^y = b^{xy}$ gives $\log_b(c^y) = y \log_b c$. A change of the base multiplies the logarithm by a constant, and two bases compare through one number, $\log_b c$.

**Squaring gives the bits of a logarithm.** If $1 \le x < 10$, then $\log_{10} x$ is in $[0, 1)$. Squaring $x$ doubles the logarithm. So the first binary digit of $\log_{10} x$ is $1$ exactly when $x^2 \ge 10$, and then dividing by $10$ takes away the digit. Repeating this gives all the bits. The method is correct by the invariant of eq. 1.2.2(19), which C1 proves by induction as in Section 1.2.1.

The order of C1 differs a little from the order of the book. C1 proves first that a real number has a unique expansion, then the laws for integer powers, then the existence of roots, which the book states without proof. The proof of the existence of the logarithm and the law of the real power are also given in full here.

### Definitions, results and proofs

**Definition C1.1.2.2.1 (the number systems, TAOCP Section 1.2.2).** The integers are $\ldots, -2, -1, 0, 1, 2, \ldots$. A rational number is a quotient $p/q$ of two integers with $q > 0$. A real number is a number that a decimal expansion names (see eq. 1.2.2(1) below). A complex number is $z = x + iy$ with $x$ and $y$ real and $i^2 = -1$. For real $u \le v$, the closed interval $[u \ldotp\ldotp v]$ is the set of $x$ with $u \le x \le v$, the open interval $(u \ldotp\ldotp v)$ is the set with $u < x < v$, and the two half-open intervals $[u \ldotp\ldotp v)$ and $(u \ldotp\ldotp v]$ keep one end point. The end point $-\infty$ or $\infty$ is allowed on an open end.

Node: 1.2.2-def-numbers · Lean: not yet stated

*Explanation.* The five sets nest: the integers are inside the rational numbers, which are inside the real numbers, which are inside the complex numbers. The same rational number has many names, since $2/4$ and $1/2$ are equal. A rational number is in lowest terms when $p$ and $q$ have no common factor. The book works with real numbers, and it uses the complex numbers only when the real numbers make a topic harder. The interval notation with two dots avoids the confusion between an interval $(1 \ldotp\ldotp 2)$ and the pair $(1, 2)$. In Lean, the integers are `ℤ`, the rational numbers are `ℚ`, the real numbers are `ℝ` and the complex numbers are `ℂ`, and the interval $[u \ldotp\ldotp v]$ is `Set.Icc u v`.

*Example.* The number $-7/3$ is rational with $p = -7$ and $q = 3$. The number $0.5$ is rational, since $0.5 = 1/2$. The number $\sqrt{2}$ is real and not rational (a proof is in the next block). The interval $[0 \ldotp\ldotp \infty)$ is the set of the nonnegative real numbers. The interval $(1 \ldotp\ldotp 2]$ contains $2$ and does not contain $1$.

For the claim that $\sqrt2$ is not rational: suppose $\sqrt2 = p/q$ in lowest terms. Then $p^2 = 2q^2$, so $p$ is even, $p = 2r$, and $4r^2 = 2q^2$ gives $q^2 = 2r^2$, so $q$ is even too. This contradicts the lowest terms. The same style of proof appears in the exercise on $\log_{10} 2$ below.

**Definition C1.1.2.2.2 (a real number as a decimal expansion, TAOCP eq. 1.2.2(1)).** A decimal expansion is an expression $n + 0.d_1 d_2 d_3 \ldots$, where $n$ is an integer, each $d_i$ is one of the digits $0, 1, \ldots, 9$, and the digits are not all equal to $9$ from some place on. The real number that it names is the one that satisfies the bounds of eq. 1.2.2(2).

Node: TAVBEJT77H · Lean: not yet stated

*Explanation.* The integer part $n$ may be negative, and the digits after the point are always counted upward from the integer part. So $-0.5$ is the number $-1 + 0.5000\ldots$, and its integer part is $-1$. The ban on a tail of nines is a rule of form: it makes the expansion unique. Without the rule, $0.4999\ldots$ and $0.5000\ldots$ would be two names for one number. The next block proves that the expansions of this form are in one-to-one match with the real numbers.

*Example.* The fraction $3/8$ has the expansion $0 + 0.375000\ldots$. The fraction $1/7$ has the expansion $0 + 0.142857\,142857\ldots$, a repeating block. The number $-0.5$ is $-1 + 0.5000\ldots$. The string $1 + 0.2399999\ldots$ with an endless tail of nines is not an expansion in this sense. The number that it would name is $1 + 0.24000\ldots = 1.24$, and that one has its own expansion.

**Theorem C1.1.2.2.3 (the bounds of a decimal expansion, TAOCP eq. 1.2.2(2)).** Let $x$ be a real number. For each integer $k \ge 0$ let $t_k = n + d_1/10 + \cdots + d_k/10^k$ (so $t_0 = n$). Each real number $x$ has exactly one such expansion. The expansion $x = n + 0.d_1 d_2 \ldots$ means that
$$t_k \le x < t_k + \frac{1}{10^k} \qquad \text{for each } k \ge 0.$$


Node: TA6FMM8TYB · Lean: `TAOCP.S1_2_2.eq2` (partial)

*Explanation.* The bounds say that $t_k$ is $x$ cut off after $k$ places, always rounded down. The pair of bounds is the real meaning of the infinite string of digits, since an infinite sum cannot be written out. The uniqueness is the reason to have the rule about the tail of nines, and it is what lets the book compare two real numbers by comparing digits from the left (exercise 1.2.2-6). The bounds are used in eq. 1.2.2(7) with the exponent in the place of $x$.

*Example.* Take $x = 22/7 = 3.142857\ldots$. The values $t_k$ and $t_k + 10^{-k}$ for $k = 0, \ldots, 4$ are

| $k$ | $t_k$ | $t_k + 10^{-k}$ | $t_k \le 22/7 <$ upper bound? |
|---|---|---|---|
| 0 | 3 | 4 | yes |
| 1 | 3.1 | 3.2 | yes |
| 2 | 3.14 | 3.15 | yes |
| 3 | 3.142 | 3.143 | yes |
| 4 | 3.1428 | 3.1429 | yes |

Each $t_k$ equals $\lfloor 10^k x \rfloor / 10^k$. For example $10^4 \cdot 22/7 = 31428.57\ldots$, and its floor is $31428$.

*Proof.* Existence. For $k \ge 0$ let $a_k = \lfloor 10^k x \rfloor$, the greatest integer not above $10^k x$ (Section 1.2.4 treats the floor function in detail). Put $n = a_0$ and $d_k = a_k - 10 a_{k-1}$ for $k \ge 1$. From $a_{k-1} \le 10^{k-1} x < a_{k-1} + 1$ we get $10 a_{k-1} \le 10^k x < 10 a_{k-1} + 10$. Since $a_k$ is the greatest integer at most $10^k x$, it lies in $[10 a_{k-1}, 10 a_{k-1} + 9]$, so $0 \le d_k \le 9$. By induction on $k$, $a_k = 10^k t_k$, which gives $t_k \le x < t_k + 10^{-k}$. It remains to show that the digits do not all equal $9$ from a place $K$ on. Suppose they do. Then for $k > K$ we have $a_k = 10^{k-K} a_K + (10^{k-K} - 1)$, and so $x \ge a_k / 10^k = a_K/10^K + 10^{-K} - 10^{-k}$ for each $k > K$. Letting $k$ grow gives $x \ge (a_K + 1)/10^K$. But $x < (a_K + 1)/10^K$. This is a contradiction.

Uniqueness. Let $n + 0.d_1 d_2 \ldots$ be any expansion of $x$ with the bounds of the theorem. Then $10^k t_k$ is an integer, and $10^k t_k \le 10^k x < 10^k t_k + 1$. The only integer with this property is $\lfloor 10^k x \rfloor$. So $10^k t_k = a_k$ for each $k$, and $n$ and each digit $d_k = 10^k t_k - 10 \cdot 10^{k-1} t_{k-1}$ are fixed by $x$. $\square$

**Definition C1.1.2.2.4 (the absolute value of a complex number, TAOCP eq. 1.2.2(3)).** For $z = x + iy$ with real $x$ and $y$, the absolute value is $|z| = \sqrt{x^2 + y^2}$. The conjugate of $z$ is $\bar z = x - iy$.

Node: TAKY3A91VT · Lean: `TAOCP.S1_2_2.eq3`

*Explanation.* The absolute value is the distance of the point $(x, y)$ from the origin of the plane. For real $z$ it is the usual absolute value. The conjugate satisfies $z \bar z = x^2 + y^2 = |z|^2$, since $(x + iy)(x - iy) = x^2 - i^2 y^2 = x^2 + y^2$. This identity gives the main property of the absolute value: $|zw| = |z|\,|w|$ for all complex $z$ and $w$. The book does not use complex numbers much, but the product rule is the base of many bounds later.

*Example.* For $z = 3 + 4i$ we get $|z| = \sqrt{9 + 16} = 5$ and $z \bar z = 25$. For $z = 1 + 2i$ and $w = 3 - i$, the product is $zw = 3 - i + 6i - 2i^2 = 5 + 5i$, so $|zw| = \sqrt{50} = 5\sqrt2$. The values are $|z| = \sqrt5$ and $|w| = \sqrt{10}$, and $\sqrt5 \cdot \sqrt{10} = \sqrt{50}$.

*Proof of the product rule.* The conjugate of a product is the product of the conjugates: $\overline{zw} = \bar z \bar w$, by a direct expansion of $(x + iy)(u + iv) = (xu - yv) + i(xv + yu)$ and of $(x - iy)(u - iv) = (xu - yv) - i(xv + yu)$. Then $|zw|^2 = zw\,\overline{zw} = z \bar z\, w \bar w = |z|^2 |w|^2$. Both sides are nonnegative, so the square roots agree: $|zw| = |z||w|$. $\square$

**Definition C1.1.2.2.5 (integer powers, TAOCP eq. 1.2.2(4)).** Let $b$ be a positive real number. The power $b^n$ for an integer $n$ is given by $b^0 = 1$, then $b^n = b^{n-1} b$ for $n > 0$, and $b^n = b^{n+1}/b$ for $n < 0$.

Node: TAQFZ535TS · Lean: `TAOCP.S1_2_2.eq4`, `TAOCP.S1_2_2.ipow`

*Explanation.* The rule has two parts. Upward, it builds each positive power from the one before it by one multiplication. Downward, it builds each negative power from the one after it by one division. The downward rule is forced if the rule $b^{n} = b^{n-1}b$ is to hold for all $n$: solve for $b^{n-1}$ and put $n = 0$ to get $b^{-1} = 1/b$. So the definition is the only one that keeps the upward rule true everywhere. The base $b$ may be any nonzero number in this definition; the book fixes $b > 0$ for the later use of roots. In Lean the power with an integer exponent is `zpow`, written `b ^ n` with `n : ℤ`.

*Example.* With $b = 2$ the upward rule gives $2^1 = 2$, $2^2 = 4$, $2^3 = 8$. The downward rule gives $2^{-1} = 2^0/2 = 1/2$, $2^{-2} = 2^{-1}/2 = 1/4$, $2^{-3} = 1/8 = 0.125$. For $b = 3/2$ and $n = 4$: $81/16 = 5.0625$. For the negative base $-3$, the same rules give $(-3)^{-3} = -1/27$, because $(-3)^3 = -27$ and the downward rule gives $(-3)^{-3} = ((-3)^{-2})/(-3) = (1/9)/(-3) = -1/27$.

**Theorem C1.1.2.2.6 (the laws of exponents for integers, TAOCP eq. 1.2.2(5)).** Let $b > 0$ and let $x$ and $y$ be integers. Then
$$b^{x+y} = b^x b^y, \qquad (b^x)^y = b^{xy}.$$

Node: TAHES3Y1A1 · Lean: `TAOCP.S1_2_2.eq5_int`

*Explanation.* The two laws are the reason that the notation $b^n$ is useful. The first turns a sum of exponents into a product of powers, and the second turns the power of a power into a product of exponents. Section 1.2.2 first proves them for integers, and extends them to fractions and then to all real $x$ and $y$. The logarithm rules below are the same laws read in the other direction.

*Example.* Take $b = 2$, $x = 5$, $y = -3$. Then $2^{x+y} = 2^2 = 4$, and $2^5 \cdot 2^{-3} = 32/8 = 4$. For the second law, $x = -2$ and $y = 3$ give $(2^{-2})^3 = (1/4)^3 = 1/64$ and $2^{-6} = 1/64$.

*Proof.* First, $b^{n+1} = b^n b$ for all integers $n$. For $n \ge 0$ this is the definition at $n + 1 > 0$. For $n < 0$ the definition at $n$ says $b^n = b^{n+1}/b$, which is the same statement.

The law $b^{x+y} = b^x b^y$, for a fixed $x$. For $y \ge 0$ use induction on $y$. The case $y = 0$ says $b^x = b^x \cdot 1$. If it holds for $y$, then $b^{x+y+1} = b^{x+y} b = b^x b^y b = b^x b^{y+1}$. For $y < 0$ use induction downward from $y = 0$. If $b^{x+y+1} = b^x b^{y+1}$, then $b^{x+y} = b^{x+y+1}/b = b^x b^{y+1}/b = b^x b^y$.

The law $(b^x)^y = b^{xy}$, for a fixed $x$. Let $c = b^x$. For $y \ge 0$ use induction on $y$. The case $y = 0$ says $c^0 = 1 = b^0$. If $c^y = b^{xy}$, then $c^{y+1} = c^y c = b^{xy} b^x = b^{xy + x} = b^{x(y+1)}$ by the first law. For $y < 0$ use induction downward. If $c^{y+1} = b^{x(y+1)}$, then $c^y = c^{y+1}/c = b^{xy + x}/b^x = b^{xy}$. $\square$

**Definition C1.1.2.2.7 (rational powers, TAOCP eq. 1.2.2(6)).** Let $b > 0$ and let $p/q$ be a rational number with $q > 0$. Then $b^{p/q}$ is the positive number $v$ with $v^q = b^p$, that is, the $q$th root of $b^p$.

Node: TA6T2TS35A · Lean: `TAOCP.S1_2_2.eq6`, `TAOCP.S1_2_2.eq6_pow`, `TAOCP.S1_2_2.eq6_root`

*Explanation.* The definition is only good if three things hold. First, the root $v$ must exist and be unique. Second, the value must not depend on the way that the rational number is written, since $p/q = ap/aq$. Third, the laws of exponents must still hold. The three claims are proved below. The root of a positive number is the first place where a real number is needed that is not rational, since $2^{1/2}$ is not rational. The idea of the definition is due to Oresme, and it is the basis of the later definition for real exponents.

*Example.* $8^{2/3}$ is the cube root of $8^2 = 64$, which is $4$. The value $(0.125)^{-2/3}$ is the cube root of $(0.125)^{-2} = 64$, so it is again $4$. Also $4^{3/2}$ is the square root of $64$, which is $8$, and $4^{6/4}$ is the fourth root of $4^6 = 4096$, which is $8$ again.

*Proof that the root exists and is unique.* Let $u > 0$ and let $m \ge 1$ be an integer. Uniqueness: if $0 < v < w$ then $v^m < w^m$, because each factor of $v$ is below the matching factor of $w$, so there is at most one positive $v$ with $v^m = u$. Existence: let $S$ be the set of positive $v$ with $v^m \le u$. It is not empty, since it contains $\min(1, u)$, and it is bounded above by $\max(1, u)$ (a number $v > \max(1, u)$ has $v^m \ge v > u$). Let $s$ be its least upper bound. Suppose $s^m < u$. For $0 < \varepsilon < 1$, the difference $(s + \varepsilon)^m - s^m = \varepsilon \sum_{j=0}^{m-1} (s+\varepsilon)^j s^{m-1-j} \le \varepsilon m (s+1)^{m-1}$. For small $\varepsilon$ this is less than $u - s^m$, so $s + \varepsilon \in S$, which contradicts that $s$ is an upper bound. Suppose $s^m > u$. For $0 < \varepsilon < s$, $s^m - (s - \varepsilon)^m \le \varepsilon m s^{m-1}$, so for small $\varepsilon$ we get $(s - \varepsilon)^m > u$. Each $v \in S$ has $v^m \le u < (s - \varepsilon)^m$, so $v < s - \varepsilon$. Then $s - \varepsilon$ is an upper bound smaller than $s$, which is a contradiction. So $s^m = u$. $\square$

*Proof that the value does not depend on the writing.* Let $w$ be the $q$th root of $b^p$, so $w^q = b^p$. For an integer $a \ge 1$, $w^{aq} = (w^q)^a = (b^p)^a = b^{ap}$ by the law for integers. So $w$ is also the $aq$th root of $b^{ap}$, and $b^{ap/aq} = b^{p/q}$. If $p/q = p'/q'$, then $b^{p/q} = b^{pq'/qq'}$ and $b^{p'/q'} = b^{p'q/q'q}$, and the two exponents are equal as integer pairs because $pq' = p'q$. $\square$

*Proof of the laws for rational exponents.* Write two rational numbers with a common denominator $D$: $x = P/D$ and $y = R/D$. Let $c = b^{1/D^2}$, the positive number with $c^{D^2} = b$. Then $b^{P/D} = c^{DP}$, since $(c^{DP})^D = c^{D^2 P} = b^P$. In the same way $b^{R/D} = c^{DR}$, and $b^{(P+R)/D} = c^{D(P+R)}$. So the first law holds: $b^x b^y = c^{DP} c^{DR} = c^{D(P+R)} = b^{x+y}$ by the integer law. For the second law, $(b^x)^y = (c^{DP})^{R/D}$. The positive number $c^P$ satisfies $(c^P)^D = c^{PD}$, so $(c^{DP})^{1/D} = c^P$, and then $(c^{DP})^{R/D} = (c^P)^R = c^{PR}$. On the other side, $b^{xy} = b^{PR/D^2} = c^{PR}$, because $(c^{PR})^{D^2} = (c^{D^2})^{PR} = b^{PR}$. The two sides agree. $\square$

**Definition C1.1.2.2.8 (real powers, TAOCP eq. 1.2.2(7)).** Let $b > 1$ and let $x = n + 0.d_1 d_2 \ldots$ be a real number, with $t_k$ as in eq. 1.2.2(2). Then $b^x$ is the unique real number that satisfies the bounds below. For $b = 1$ the power is $b^x = 1$. For $0 < b < 1$ the power is $b^x = (1/b)^{-x}$.
$$b^{t_k} \le b^x < b^{t_k + 10^{-k}} \qquad \text{for each } k \ge 0.$$


Node: TA5VGG8ZP8 · Lean: `TAOCP.S1_2_2.eq7`, `TAOCP.S1_2_2.eq7_digits`, `TAOCP.S1_2_2.rpow_eq_one_div_rpow_neg` (partial)

*Explanation.* The numbers $t_k$ and $t_k + 10^{-k}$ are rational, so the two bounds are rational powers, which are defined. The lower bounds rise with $k$ and the upper bounds fall with $k$. The definition claims that exactly one real number lies in all these intervals, and that this number is the right value of $b^x$. The claim has two parts: the width of the $k$th interval goes to zero, and the nested intervals have one common point. The second part is the completeness of the real numbers. The first part needs a bound on the width.

*Example.* Take $b = 2$ and $x = \pi = 3.14159265\ldots$. The intervals for the first values of $k$ are (to 5 decimals)

| $k$ | $t_k$ | lower bound $2^{t_k}$ | upper bound $2^{t_k + 10^{-k}}$ |
|---|---|---|---|
| 0 | 3 | 8 | 16 |
| 1 | 3.1 | 8.57419 | 9.18959 |
| 2 | 3.14 | 8.81524 | 8.87656 |
| 3 | 3.141 | 8.82135 | 8.82747 |
| 4 | 3.1415 | 8.82441 | 8.82502 |

The value of $2^\pi$ is $8.82498\ldots$, and it is inside each interval. The width falls by a factor of about $10$ at each step, as the proof below predicts.

*Proof that the definition makes sense.* Let $b > 1$. First, $b^r$ is strictly increasing in the rational $r$. If $t > 0$ is rational, $t = p/q$ with $p, q > 0$, then $b^p > 1$, and the $q$th root $v$ of $b^p$ is above $1$, since $v \le 1$ would give $v^q \le 1$. So for rational $r < s$ we have $b^s/b^r = b^{s - r} > 1$ by the rational laws. The lower bounds $b^{t_k}$ do not fall with $k$, since $t_k \le t_{k+1}$. The upper bounds do not rise: $t_{k+1} + 10^{-k-1} = t_k + (d_{k+1} + 1) 10^{-k-1} \le t_k + 10^{-k}$. Each interval is nonempty since $t_k < t_k + 10^{-k}$.

Now the width. For $N = 10^k$ and $c = b^{1/N}$ write $c = 1 + y$ with $y > 0$. Bernoulli's inequality says $(1 + y)^N \ge 1 + Ny$ (induction on $N$: $(1+y)^{N+1} \ge (1 + Ny)(1 + y) \ge 1 + (N+1)y$). So $b = c^N \ge 1 + Ny$, which gives $y \le (b - 1)/N$, that is
$$b^{1/10^k} - 1 \le \frac{b - 1}{10^k}.$$
Hence the width of the $k$th interval is $b^{t_k}(b^{10^{-k}} - 1) \le b^{n+1}(b - 1)/10^k$, using $t_k \le n + 1$. This goes to zero.

A sequence of nested closed intervals of widths that go to zero has exactly one common point, by the completeness of the real numbers. This point is $b^x$. If $x$ is itself rational, the rational power $b^x$ lies in all the intervals, because $t_k \le x < t_k + 10^{-k}$ and $b^r$ is strictly increasing in rational $r$; so the new definition agrees with the old one. $\square$

*The laws for real exponents.* Let $b > 1$. The number $b^x$ equals the least upper bound of the set of $b^r$ with $r$ rational and $r \le x$. Indeed, each such $b^r$ is at most $b^x$: if $r < x$, then $r < t_k$ for large $k$, since $t_k \ge x - 10^{-k}$, and $b^r \le b^{t_k} \le b^x$; if $r = x$ the two numbers are equal. And the numbers $b^{t_k}$ themselves come as close to $b^x$ as the width of the interval allows. With this fact the laws follow. For the first law, the set of the sums $r + s$ with $r \le x$ and $s \le y$ rational contains each rational $q < x + y$ (split $q$ as $r + s$ with $r$ slightly below $x$, using $y - (q - x) > 0$ room). So $b^x b^y = \sup b^r \cdot \sup b^s = \sup b^{r+s} = b^{x+y}$. The first step uses that a product of two suprema of positive sets is the supremum of the products. For the second law, with $x > 0$, first prove $(b^x)^r = b^{xr}$ for rational $r = p/q$: $(b^x)^p = b^{xp}$ by the first law applied $p$ times, and $(b^{xp/q})^q = b^{xp}$ by the first law applied $q$ times, so $b^{xp/q}$ is the $q$th root of $(b^x)^p$. For real $y$, both $(b^x)^y$ and $b^{xy}$ are suprema: $(b^x)^y = \sup (b^x)^r = \sup b^{xr}$ over rational $r \le y$, and $b^{xy} = \sup b^s$ over rational $s \le xy$. Each $b^{xr}$ is at most $b^{xy}$, since $xr \le xy$ and $b^t$ is increasing in real $t$ (by the first law and $b^t > 1$ for $t > 0$). Conversely each rational $s < xy$ has a rational $r$ with $s/x < r < y$, so $b^s \le b^{xr}$. The two suprema agree. The cases $x < 0$, $x = 0$ and $b < 1$ reduce to this one by $b^{-x} = 1/b^x$ and by the definition $b^x = (1/b)^{-x}$.

**Example C1.1.2.2.9 (two powers of 10 near 2, TAOCP eq. 1.2.2(8)).** The two numbers $10^{0.30102999}$ and $10^{0.30103000}$ surround the number $2$:
$$10^{0.30102999} = 1.9999999739\ldots, \qquad 10^{0.30103000} = 2.0000000199\ldots$$

Node: TAJFAWPZ3F · Lean: not yet stated

*Explanation.* The example shows how the squeeze of eq. 1.2.2(7) is used to learn a number. Each exponent is a rational number with a finite decimal expansion, so each power is computed by roots. The two results are on opposite sides of $2$, and the exponents differ by $10^{-8}$. Since $10^x$ is strictly increasing in $x$, any exponent $x$ with $10^x = 2$ lies between $0.30102999$ and $0.30103000$. This gives eight correct decimal places of $x$.

*Example.* The first value is $1.99999997392\ldots$ and the second is $2.00000001997\ldots$ (computed with 40 digits of precision). Their relative distance from $2$ is about $1.3 \times 10^{-8}$ and $10^{-8}$. A check by the law of exponents: $10^{0.30103000} / 10^{0.30102999} = 10^{0.00000001} = 1 + 2.3026 \times 10^{-8} + \ldots$, and the quotient of the two numbers above is $2.00000001997/1.99999997392 = 1.0000000230\ldots$. The two agree.

*Proof.* Each claim is an exact statement about integers. Write $0.30102999 = 30102999/10^8$. By eq. 1.2.2(6), $10^{30102999/10^8}$ is below $2$ if and only if $10^{30102999} < 2^{10^8}$, because the $10^8$th power is strictly increasing. In the same way, $10^{30103000/10^8} > 2$ if and only if $10^{30103000} > 2^{10^8}$. These two comparisons of integers can be decided by exact arithmetic, and the digits shown above come from a computation with 40 digits of precision. $\square$

**Definition C1.1.2.2.10 (the logarithm, TAOCP eq. 1.2.2(9)).** Let $b > 0$, $b \ne 1$, and $y > 0$. The logarithm of $y$ to the base $b$, written $\log_b y$, is the real number $x$ with $b^x = y$. It exists, and it is unique. By the definition,
$$y = b^{\log_b y}, \qquad x = \log_b(b^x).$$

Node: TAGZ83HEKX · Lean: `TAOCP.S1_2_2.eq9_rpow_logb`, `TAOCP.S1_2_2.eq9_logb_rpow`

*Explanation.* The two equations say that $x \mapsto b^x$ and $y \mapsto \log_b y$ are inverse to each other. The base $1$ is excluded, since $1^x = 1$ takes only one value. The proof of existence reads eq. 1.2.2(7) from right to left: given the value, find the exponent digit by digit. The proof is a method, and Section 1.2.2 uses the same method later as a way to compute a logarithm.

*Example.* $\log_2 8 = 3$, since $2^3 = 8$. $\log_{10} 0.001 = -3$. $\log_{1/2} 8 = -3$, because $(1/2)^{-3} = 8$. $\log_2 10 = 3.3219\ldots$, since $2^{3.3219} \approx 10$. $\log_b 1 = 0$ for each admissible $b$, and $\log_b b = 1$. The value $\log_b(-1)$ is not defined, since $b^x > 0$ for each real $x$.

*Proof.* Let first $b > 1$ and $y > 0$. Uniqueness: $b^x$ is strictly increasing in $x$ (shown in the proof of eq. 1.2.2(7), and by the first law for real exponents), so two exponents with the same power are equal. Existence: choose the integer $n$ as the largest integer with $b^n \le y$. Such an $n$ exists, since the powers $b^n$ grow without bound as $n \to \infty$ and fall to $0$ as $n \to -\infty$. Suppose that $t_{k-1}$ has been chosen with $b^{t_{k-1}} \le y < b^{t_{k-1} + 10^{-(k-1)}}$. Choose $d_k$ as the largest digit in $\{0, \ldots, 9\}$ with $b^{t_{k-1} + d_k/10^k} \le y$. Digit $0$ works. If $d_k < 9$, the maximality gives $y < b^{t_k + 10^{-k}}$. If $d_k = 9$, then $t_k + 10^{-k} = t_{k-1} + 10^{-(k-1)}$ and the bound is the one known from the step before. So $b^{t_k} \le y < b^{t_k + 10^{-k}}$ for each $k$. Let $x$ be the number $n + 0.d_1 d_2 \ldots$ if the digits do not end in an endless tail of $9$s. If they do end in nines from the place $K$, then $y \ge b^{t_k}$ for all $k$ and $b^{t_k} \to b^{t_K + 10^{-K}}$, which contradicts $y < b^{t_K + 10^{-K}}$. So the expansion is valid. Both $y$ and $b^x$ lie in the interval $[b^{t_k}, b^{t_k + 10^{-k}})$ for each $k$, the widths go to zero, and so $y = b^x$.

For $0 < b < 1$ we have $b^x = (1/b)^{-x}$ by definition, so $y = b^x$ if and only if $-x$ is the logarithm of $y$ to the base $1/b$. This gives existence and uniqueness. The two displayed equations are the definition itself. $\square$

**Example C1.1.2.2.11 (the value of $\log_{10} 2$, TAOCP eq. 1.2.2(10)).** From eq. 1.2.2(8),
$$\log_{10} 2 = 0.30102999\ldots$$

Node: TAT7EWGNPG · Lean: not yet stated

*Explanation.* The exponent $x$ with $10^x = 2$ is greater than $0.30102999$ and less than $0.30103000$, since the two powers in eq. 1.2.2(8) lie on the two sides of $2$ and $10^x$ is strictly increasing. By eq. 1.2.2(2), these two bounds fix the first eight digits after the point: $0.30102999$. The next digits are $56\ldots$, so the full value is $0.3010299956\ldots$. This number is irrational, which is exercise 1.2.2-10 and is proved below. The number also shows that a few digits of an exponent do not always fix the digits of the power. If $x$ agrees with $\log_{10} 2$ in its first $k$ places, then $10^x$ can be just below $2$ or at least $2$, for each $k$. So no finite number of digits of $x$ tells whether the expansion of $10^x$ starts with $1.999$ or with $2.000$ (exercise 1.2.2-11).

*Example.* The value gives quick estimates. Since $10^{0.30103} \approx 2$, we get $2^{10} = 1024$ and $\log_{10} 1024 = 3.0103$. Also $\log_{10} 5 = 1 - \log_{10} 2 = 0.69897$.

*Proof that $\log_{10} 2$ is irrational.* Suppose $\log_{10} 2 = p/q$ with positive integers $p$ and $q$. Then $10^{p/q} = 2$, so $10^p = 2^q$. The left side is divisible by $5$ and the right side is not, since its only prime factor is $2$. This is a contradiction. $\square$

**Theorem C1.1.2.2.12 (the logarithm of a product, TAOCP eq. 1.2.2(11)).** Let $b > 0$, $b \ne 1$, $x > 0$ and $y > 0$. Then
$$\log_b(xy) = \log_b x + \log_b y.$$

Node: TAVXQEFH0N · Lean: `TAOCP.S1_2_2.eq11`

*Explanation.* The logarithm turns a product into a sum. This was the reason for the invention of logarithm tables: a table of $\log_{10}$ makes a multiplication into an addition and two lookups. The rule also gives $\log_b(x/y) = \log_b x - \log_b y$ (exercise 1.2.2-15), since $\log_b(1/y) = -\log_b y$.

*Example.* $\log_{10} 6 = \log_{10} 2 + \log_{10} 3 = 0.30103 + 0.47712 = 0.77815$. A direct computation gives $\log_{10} 6 = 0.778151\ldots$. Also $\log_2 12 = \log_2 3 + \log_2 4 = 1.58496 + 2 = 3.58496$.

*Proof.* Let $u = \log_b x$ and $v = \log_b y$, so that $b^u = x$ and $b^v = y$. By the first law of exponents, $xy = b^u b^v = b^{u+v}$. So $b$ to the power $u + v$ is $xy$. By uniqueness of the logarithm, $\log_b(xy) = u + v$. $\square$

**Theorem C1.1.2.2.13 (the logarithm of a power, TAOCP eq. 1.2.2(12)).** Let $b > 0$, $b \ne 1$, $c > 0$ and let $y$ be real. Then
$$\log_b(c^y) = y \log_b c.$$

Node: TAD8ZTHRVQ · Lean: `TAOCP.S1_2_2.eq12`

*Explanation.* The exponent comes down in front of the logarithm. This rule is what makes a logarithm a tool for big powers: the logarithm of $2^{1000}$ is $1000$ times the logarithm of $2$. It also gives the number of digits of a large integer: the positive integer $N$ has $\lfloor \log_{10} N \rfloor + 1$ decimal digits.

*Example.* $\log_{10}(2^{10}) = 10 \times 0.30103 = 3.0103$, and $2^{10} = 1024$ has $4$ digits. $\log_{10}(3^{1000}) = 1000 \times 0.4771212547\ldots = 477.12\ldots$, so $3^{1000}$ has $478$ digits.

*Proof.* Let $L = \log_b c$, so $c = b^L$. By the second law of exponents, $c^y = (b^L)^y = b^{Ly}$. So $b$ to the power $Ly$ is $c^y$, and by uniqueness $\log_b(c^y) = Ly = y \log_b c$. $\square$

**Definition C1.1.2.2.14 (the binary logarithm, TAOCP eq. 1.2.2(13)).** The binary logarithm of $x > 0$ is $\lg x = \log_2 x$.

Node: TAR1FK2HA8 · Lean: `TAOCP.S1_2_2.eq13`

*Explanation.* Binary logarithms count halvings. A number of size $n$ that is halved at each step reaches $1$ in about $\lg n$ steps. For this reason the binary logarithm measures the depth of a binary tree, the number of comparisons in a binary search, and the number of bits of an integer. The book uses the short symbol $\lg$ for it from this section on. A $\log$ with no base is rare in the book. It appears mostly where the base changes only a constant factor, as inside the $O$-notation. In Lean, `Real.logb 2` is the binary logarithm.

*Example.* $\lg 32 = 5$, $\lg 1024 = 10$, $\lg(1/8) = -3$, $\lg 1000 = 9.9658\ldots$ (since $2^{10} = 1024$ is a little above $1000$). A positive integer $N$ has $\lfloor \lg N \rfloor + 1$ bits: $N = 1000$ has $10$ bits, since $2^9 = 512 \le 1000 < 1024 = 2^{10}$.

**Theorem C1.1.2.2.15 (the change of the base, TAOCP eq. 1.2.2(14)).** Let $b, c > 0$ with $b \ne 1$ and $c \ne 1$, and let $x > 0$. Then
$$\log_c x = \frac{\log_b x}{\log_b c}.$$

Node: TAV0DK3C55 · Lean: `TAOCP.S1_2_2.eq14`

*Explanation.* Two logarithms of the same number differ by a constant factor that depends only on the two bases. So a table of logarithms to one base gives the logarithms to every base, by one multiplication. The special cases are $\lg x = \log_{10} x / \log_{10} 2$ and $\log_{10} x = \ln x/\ln 10$. With $x = b$ the rule gives $\log_c b = 1/\log_b c$ (exercise 1.2.2-20).

*Example.* $\lg 1000 = \log_{10} 1000 / \log_{10} 2 = 3/0.30103 = 9.9658$. $\log_2 10 = 1/\log_{10} 2 = 3.3219$. $\log_8 x = \lg x/\lg 8 = \tfrac13 \lg x$, which shows that the claim $\log_8 x = \tfrac12 \lg x$ of exercise 1.2.2-18 is false.

*Proof.* By eq. 1.2.2(9), $x = c^{\log_c x}$. Apply $\log_b$ and use the rule for a power: $\log_b x = \log_b (c^{\log_c x}) = (\log_c x)(\log_b c)$. Divide by $\log_b c$, which is not zero since $c \ne 1$. $\square$

**Definition C1.1.2.2.16 (the natural logarithm, TAOCP eq. 1.2.2(15)).** The natural logarithm is $\ln x = \log_e x$, where $e = 2.718281828459045\ldots$ is the base of natural logarithms.

Node: TA0T0P4C7M · Lean: `TAOCP.S1_2_2.eq15`

*Explanation.* The book does not define $e$ at this point. A standard definition is $e = \lim_{n \to \infty} (1 + 1/n)^n$, and with this base the area under the curve $y = 1/t$ from $t = 1$ to $t = x$ equals $\ln x$ for each $x > 1$. These two facts are proofs of calculus, and C1 does not repeat them. For the use here, $\ln$ is a logarithm like the other ones, and each rule above holds for it. In analysis and in the later sections of the book, $\ln$ is the logarithm with the simplest derivative and series. In Lean, `Real.log` is the natural logarithm, and `Real.logb b x` equals `Real.log x / Real.log b`, which is the rule of the change of base.

*Example.* The compound interest of one unit of money at the rate $r = 1$ (one hundred percent) per year, with $n$ payments, is $(1 + 1/n)^n$. For $n = 1, 2, 4, 12, 365, 10000$ the values are $2$, $2.25$, $2.4414$, $2.6130$, $2.7146$ and $2.7181$. They approach $e$. The value $\ln 10 = 2.302585\ldots$ gives $\log_{10} 7 = \ln 7/\ln 10 = 1.945910/2.302585 = 0.845098$.

**Theorem C1.1.2.2.17 (a bound that gives the digits of a logarithm, TAOCP eq. 1.2.2(16)).** Let $b > 1$, $y > 0$, and let $k \ge 0$ be an integer. Let $m = \lfloor 10^k \log_b y \rfloor$. Then $m$ is the one integer with the property below, and $m/10^k$ is $\log_b y$ rounded down to $k$ decimal places.
$$b^m \le y^{10^k} < b^{m+1}.$$


Node: TA34KYJZZN · Lean: `TAOCP.S1_2_2.eq16` (partial)

*Explanation.* This is the simplest method to find a logarithm, and it needs only exact powers. Raise $y$ to the power $10^k$ and see between which two powers of $b$ the result lies. The method is impractical, since $y^{10^k}$ is a huge number, but it is exact and it explains the next method.

*Example.* Take $y = 2$ and $b = 10$. For $k = 1$: $2^{10} = 1024$ lies between $10^3$ and $10^4$, so $m = 3$ and $\log_{10} 2 \in [0.3, 0.4)$. For $k = 2$: $2^{100} = 1.2676\ldots \times 10^{30}$, so $m = 30$ and $\log_{10} 2 \in [0.30, 0.31)$. For $k = 3$: $2^{1000} = 1.0715\ldots \times 10^{301}$, so $m = 301$ and $\log_{10} 2 \in [0.301, 0.302)$. For $y = 3$: $3^{10} = 59049$ gives $m = 4$, $3^{100} = 5.15\ldots \times 10^{47}$ gives $m = 47$, and $3^{1000} = 1.32\ldots \times 10^{477}$ gives $m = 477$, and so $\log_{10} 3 = 0.477\ldots$.

*Proof.* Put $x = \log_b y$. By the rule for a power, $\log_b(y^{10^k}) = 10^k x$. Since $b > 1$, the function $s \mapsto b^s$ is strictly increasing, and so is its inverse. An integer $m$ satisfies $b^m \le y^{10^k} < b^{m+1}$ if and only if $m \le 10^k x < m + 1$, that is $m = \lfloor 10^k x \rfloor$. $\square$

**Definition C1.1.2.2.18 (the binary expansion of a logarithm, TAOCP eq. 1.2.2(17)).** For $x > 0$, the binary expansion of $\log_{10} x$ is the representation below, where $n$ is an integer and each $b_k$ is $0$ or $1$ (the bits).
$$\log_{10} x = n + \frac{b_1}{2} + \frac{b_2}{4} + \frac{b_3}{8} + \cdots,$$


Node: TA3K5VA1YD · Lean: `TAOCP.S1_2_2.eq17` (partial)

*Explanation.* This is eq. 1.2.2(1) in base $2$ instead of base $10$, applied to a logarithm. The integer part $n$ is the exponent of the power of $10$ in the scientific form of $x$: it is the integer with $1 \le x / 10^n < 10$. The fractional part is $\log_{10}(x/10^n)$, a number in $[0, 1)$, and the bits $b_k$ are its binary digits. The rule on the tail is the same as for decimal digits: the bits are not all $1$ from some place on (exercise 1.2.2-5 asks for the matching definition of the real numbers).

*Example.* $\log_{10} 2 = 0.3010299956\ldots$ has the bits $0100110100010000010011010\ldots$ (computed by the method of eq. 1.2.2(18); see the run below). So $\log_{10} 2 = 0/2 + 1/4 + 0/8 + 0/16 + 1/32 + 1/64 + \ldots = 0.25 + 0.03125 + 0.015625 + \ldots$. For $x = 3000$: $n = 3$, since $3000 / 10^3 = 3$, and $\log_{10} 3000 = 3 + \log_{10} 3 = 3.4771\ldots$.

**Theorem C1.1.2.2.19 (the invariant of the squaring method, TAOCP eq. 1.2.2(19)).** Let $x > 0$, let $n$ be the integer with $1 \le x/10^n < 10$, and let $x_0 = x/10^n$. Define $b_k$ and $x_k$ for $k \ge 1$ by the rule of eq. 1.2.2(18) (see the algorithm below). Then for each $k \ge 0$,
$$1 \le x_k = \frac{x^{2^k}}{10^{2^k (n + b_1/2 + \cdots + b_k/2^k)}} < 10.$$

Node: TA73S9TGH1 · Lean: `TAOCP.S1_2_2.eq19`, `TAOCP.S1_2_2.eq19_book`

*Explanation.* The statement is a loop invariant, in the sense of Section 1.2.1. It says that at each step the number $x_k$ is the original $x$ raised to the $2^k$th power and divided by the power of $10$ that is just enough to bring it back into $[1, 10)$. The exponent of $10$ is $2^k$ times the part of the logarithm found so far. The invariant gives the correctness of the method.

*Example.* Take $x = 3$, so $n = 0$ and $x_0 = 3$. After $k = 3$ steps the bits are $b_1 b_2 b_3 = 0\,1\,1$, so $b_1/2 + b_2/4 + b_3/8 = 3/8$. The invariant says $x_3 = 3^8 / 10^{8 \cdot 3/8} = 6561/1000 = 6.561$. This is the value in the table of the worked run below.

*Proof.* Induction on $k$. For $k = 0$, $x_0 = x/10^n$, and the statement is $1 \le x/10^n < 10$, which is how $n$ was chosen. Suppose the formula holds for $k - 1$, and write $s_{k-1} = n + b_1/2 + \cdots + b_{k-1}/2^{k-1}$, so $x_{k-1} = x^{2^{k-1}}/10^{2^{k-1} s_{k-1}}$ and $1 \le x_{k-1} < 10$. Then $x_{k-1}^2 = x^{2^k}/10^{2^k s_{k-1}}$ and $1 \le x_{k-1}^2 < 100$. If $x_{k-1}^2 < 10$, then $b_k = 0$ and $x_k = x_{k-1}^2$. Then $s_k = s_{k-1}$, the formula holds, and $1 \le x_k < 10$. If $x_{k-1}^2 \ge 10$, then $b_k = 1$ and $x_k = x_{k-1}^2/10$. Then $s_k = s_{k-1} + 1/2^k$, so $10^{2^k s_k} = 10^{2^k s_{k-1}} \cdot 10$, and the formula holds. Also $1 \le x_k < 10$ since $10 \le x_{k-1}^2 < 100$. $\square$

### Algorithms and programs

**Algorithm C1.1.2.2.20 (the bits of a common logarithm, TAOCP eq. 1.2.2(18)).** The input is a real number $x > 0$ and a number $K \ge 0$ of bits. The output is the integer $n$ and the bits $b_1, \ldots, b_K$ of eq. 1.2.2(17), the first $K$ places of the binary expansion of $\log_{10} x$.

Node: TAZ9CREP22 · Lean: `TAOCP.S1_2_2.xSeq`, `TAOCP.S1_2_2.bBit`, `TAOCP.S1_2_2.eSeq` (partial)

*The idea.* If $1 \le z < 10$, then $\log_{10} z \in [0, 1)$ and $\log_{10}(z^2) = 2 \log_{10} z \in [0, 2)$. Doubling a binary fraction moves its first bit to the integer place. So the first bit of $\log_{10} z$ is $1$ exactly when $z^2 \ge 10$. In that case divide $z^2$ by $10$ to take away the integer part, and the new number lies again in $[1, 10)$. Its logarithm is the fraction that remains after the first bit. The step repeats on the new number.

*The steps.*

```text
Log10Bits(x, K):                       -- x > 0, K >= 0
  n := the integer with 1 <= x / 10^n < 10
  z := x / 10^n
  for k := 1 to K:
    z := z * z
    if z >= 10:  b[k] := 1;  z := z / 10
    else:        b[k] := 0
  return n, b[1..K]
```

The book writes the same rule as two equations with two cases. The loop above keeps one variable $z$ in the place of the sequence $x_0, x_1, \ldots$, so that $z = x_k$ after pass $k$.

*A worked run.* Take $x = 3$, so $n = 0$ and $z = 3$. The table lists $x_k$ (exact up to $k = 5$, then rounded to 15 significant digits), the bit, and the partial sum $s_k = b_1/2 + \cdots + b_k/2^k$. The true value is $\log_{10} 3 = 0.4771212547\ldots$

| $k$ | $x_{k-1}^2$ | $b_k$ | $x_k$ | $s_k$ | $\log_{10} 3 - s_k$ |
|---|---|---|---|---|---|
| 0 | | | 3 | 0 | |
| 1 | 9 | 0 | 9 | 0 | 0.47712 |
| 2 | 81 | 1 | 8.1 | 0.25 | 0.22712 |
| 3 | 65.61 | 1 | 6.561 | 0.375 | 0.10212 |
| 4 | 43.046721 | 1 | 4.3046721 | 0.4375 | 0.03962 |
| 5 | 18.53020188851841 | 1 | 1.853020188851841 | 0.46875 | 0.00837 |
| 6 | 3.43368382029251 | 0 | 3.43368382029251 | 0.46875 | 0.00837 |
| 7 | 11.7901845777386 | 1 | 1.17901845777386 | 0.4765625 | 0.00056 |
| 8 | 1.39008452377145 | 0 | 1.39008452377145 | 0.4765625 | 0.00056 |

The first eight bits of $\log_{10} 3$ are $0\,1\,1\,1\,1\,0\,1\,0$. The gap in the last column is always at least $0$ and less than $2^{-k}$, as the proof below shows. The pass $k = 3$ checks the invariant: $x_3 = 3^8/10^3 = 6.561$. The Lean definition of the algorithm works on real numbers, so this chapter shows no `#eval` to compare.

*Proof of correctness.* The invariant is the statement of eq. 1.2.2(19): after pass $k$, $1 \le z = x^{2^k}/10^{2^k s_k} < 10$, where $s_k = n + b_1/2 + \cdots + b_k/2^k$. The theorem above proves that the invariant holds at the start ($k = 0$) and is kept by each pass. Now take the logarithm to the base $10$ of the invariant: $0 \le 2^k (\log_{10} x - s_k) < 1$. So
$$s_k \le \log_{10} x < s_k + \frac{1}{2^k}.$$
This is the property of the output: the bits $b_1, \ldots, b_K$ are the first $K$ bits of $\log_{10} x$, and they fix $\log_{10} x$ to an interval of width $2^{-K}$. The same inequality for each $K$ shows that the infinite sequence of bits is the binary expansion of $\log_{10} x$. The algorithm stops, since the loop runs exactly $K$ times.

*The cost.* The loop has $K$ passes. Each pass has one squaring, one comparison with $10$, and at most one division by $10$. So the total cost is $K$ squarings, $K$ comparisons and at most $K$ divisions by $10$ (a shift of the decimal point, in a decimal computer). To get $m$ decimal places of $\log_{10} x$ takes $K \approx m \lg 10 = 3.32\,m$ passes. This is much less work than the method of eq. 1.2.2(16), which raises $y$ to a power with $10^m$ in the exponent.

*The effect of rounding.* A real machine keeps $z$ to a fixed number of digits. Suppose that each computed square is $z'_{k-1}{}^2 (1 + \eta_k)$ with $|\log_{10}(1 + \eta_k)| \le c$, that the division by $10$ is exact, that the first value has $|\log_{10}(z'_0/z_0)| \le c$, and that each computed $z'_k$ stays in $[1, 10)$. Let $L = \log_{10} x$, $\ell_k = \log_{10} z'_k$ and $T_k = 2^k(L - s_k)$, where $s_k = n + b_1/2 + \cdots + b_k/2^k$. Then $\ell_k = 2\ell_{k-1} + \log_{10}(1 + \eta_k) - b_k$ and $T_k = 2T_{k-1} - b_k$. So $E_k = \ell_k - T_k$ satisfies $E_k = 2E_{k-1} + \log_{10}(1 + \eta_k)$ with $|E_0| \le c$, and therefore $|E_K| \le c(2^K + 2^{K-1} + \cdots + 1) = c(2^{K+1} - 1) < 2^{K+1} c$. Now $L - s_K = (\ell_K - E_K)/2^K$ and $0 \le \ell_K < 1$, so
$$-2c < L - s_K < 2^{-K} + 2c.$$
The computed bits give $\log_{10} x$ with an error below $2^{-K} + 2c$. Exercise 1.2.2-27 asks for the same bound with separate errors for rounding down and rounding up. The early errors are the costly ones: an error of the first pass is doubled at each later pass, and this is why a program keeps extra digits.

### The exercises

The table has the exercises of Section 1.2.2. The kind is the class of spec 06.3 that C1 proposes, and the Lean column names the solved theorem of tamnd/taocp-lean at main, when one exists. The marker ▶ is the book's mark of a recommended exercise.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.2-1 | 00 |  | K2 | `TAOCP.S1_2_2.Ex1.solved` | X1, 1.2.2-1 |
| 1.2.2-2 | 00 |  | K2 | `TAOCP.S1_2_2.Ex2.solved` | X1, 1.2.2-2 |
| 1.2.2-3 | 02 |  | K3 | `TAOCP.S1_2_2.Ex3.solved` | X1, 1.2.2-3 |
| 1.2.2-4 | 05 | ▶ | K3 | `TAOCP.S1_2_2.Ex4.solved` | X1, 1.2.2-4 |
| 1.2.2-5 | 05 |  | informal | not yet stated | X1, 1.2.2-5 |
| 1.2.2-6 | 10 |  | informal | not yet stated | X1, 1.2.2-6 |
| 1.2.2-7 | 23 | M | K1 | `TAOCP.S1_2_2.Ex7.solved` | X1, 1.2.2-7 |
| 1.2.2-8 | 25 |  | K1 | `TAOCP.S1_2_2.Ex8.solved` | X1, 1.2.2-8 |
| 1.2.2-9 | 23 | M | K1 | `TAOCP.S1_2_2.Ex9.solved` | X1, 1.2.2-9 |
| 1.2.2-10 | 18 |  | K1 | `TAOCP.S1_2_2.Ex10.solved` | X1, 1.2.2-10 |
| 1.2.2-11 | 10 | ▶ | K2 | `TAOCP.S1_2_2.Ex11.solved` | X1, 1.2.2-11 |
| 1.2.2-12 | 02 |  | K1 | `TAOCP.S1_2_2.Ex12.solved` | X1, 1.2.2-12 |
| 1.2.2-13 | 23 | ▶ M | K1 | `TAOCP.S1_2_2.Ex13.solved` | X1, 1.2.2-13 |
| 1.2.2-14 | 15 |  | K1 | `TAOCP.S1_2_2.Ex14.solved` | X1, 1.2.2-14 |
| 1.2.2-15 | 10 |  | K2 | `TAOCP.S1_2_2.Ex15.solved` | X1, 1.2.2-15 |
| 1.2.2-16 | 00 |  | K3 | `TAOCP.S1_2_2.Ex16.solved` | X1, 1.2.2-16 |
| 1.2.2-17 | 05 | ▶ | informal | `TAOCP.S1_2_2.Ex17.solved` | X1, 1.2.2-17 |
| 1.2.2-18 | 10 |  | K2 | `TAOCP.S1_2_2.Ex18.solved` | X1, 1.2.2-18 |
| 1.2.2-19 | 20 | ▶ | K2 | `TAOCP.S1_2_2.Ex19.solved` | X1, 1.2.2-19 |
| 1.2.2-20 | 10 |  | K3 | `TAOCP.S1_2_2.Ex20.solved` | X1, 1.2.2-20 |
| 1.2.2-21 | 15 |  | K3 | `TAOCP.S1_2_2.Ex21.solved` | X1, 1.2.2-21 |
| 1.2.2-22 | 20 | ▶ | K1 | `TAOCP.S1_2_2.Ex22.solved` | X1, 1.2.2-22 |
| 1.2.2-23 | 25 | M | K1 | `TAOCP.S1_2_2.Ex23.solved` | X1, 1.2.2-23 |
| 1.2.2-24 | 15 |  | informal | not yet stated | X1, 1.2.2-24 |
| 1.2.2-25 | 22 |  | informal | not yet stated | X1, 1.2.2-25 |
| 1.2.2-26 | 27 | M | informal | not yet stated | X1, 1.2.2-26 |
| 1.2.2-27 | 25 | ▶ M | informal | not yet stated | X1, 1.2.2-27 |
| 1.2.2-28 | 30 | M | informal | not yet stated | X1, 1.2.2-28 |
| 1.2.2-29 | 20 | HM | K3 | `TAOCP.S1_2_2.Ex29.solved` | X1, 1.2.2-29 |
| 1.2.2-30 | 12 |  | K3 | `TAOCP.S1_2_2.Ex30.solved` | X1, 1.2.2-30 |

The order to do them. First do 1.2.2-1, 2, 3 and 4. They are quick checks of the definitions of the section: the smallest positive rational, a tail of nines, a negative power and a negative fractional power. Then do 1.2.2-12, 14, 15, 16, 17, 18, 20 and 21, which are short exercises on the rules of the logarithm; exercise 1.2.2-14 is the proof of eq. 1.2.2(12) that C1 gives above. Exercises 1.2.2-7, 9, 13 and 8 are the proofs that the book leaves out: the laws for integer exponents, the laws for rational exponents, the bound of Bernoulli that squeezes a real power, and the existence of the root. C1 proves each of these in the text, in its own form, so a reader can compare. Exercises 1.2.2-10 and 11 are about $\log_{10} 2$: it is irrational, and so no finite number of digits of the exponent decides the digits of the power. Exercises 1.2.2-19, 22 and 30 apply the logarithm to the size of a number, to the approximation $\lg x \approx \ln x + \log_{10} x$ and to a simplification. Exercise 1.2.2-29 is a calculus exercise about the best base. Exercises 1.2.2-24 to 28 belong to the computation of logarithms: 24 changes the method of eq. 1.2.2(18) to base $2$, 25 and 26 give a second method with shifts and additions and its error, 27 is the error bound of the squaring method, whose first form is proved in this chapter, and 28 is the matching method for the power $b^x$.

### Lean

The Lean code of tamnd/taocp-lean at main has the file `TAOCP/V1/S1_2_2.lean`, in the namespace `TAOCP.S1_2_2`. It states eqs. (2) to (9) and (11) to (17) and (19), and it defines the loop of eq. (18). The Node lines name the declarations. Where the Lean statement is weaker than the handbook, the Node line says "partial".

Not yet stated: the number systems and the intervals (the first definition), the expansion of eq. (1) with its uniqueness, and the two numerical examples of eqs. (8) and (10). The definition of the loop of eq. (18) works on real numbers, so it has no run with `#eval`.

The points where Lean differs from the book are these.

- Eq. (2) is stated as the two bounds with $\lfloor 10^k x \rfloor / 10^k$. The uniqueness of the expansion is not stated.
- Eqs. (4) and (5): `TAOCP.S1_2_2.ipow` follows the recursion of the book, and `TAOCP.S1_2_2.eq4` shows that it agrees with the integer power of Mathlib. `TAOCP.S1_2_2.eq5_int` is the law for integer exponents, and `TAOCP.S1_2_2.eq5_add` and `TAOCP.S1_2_2.eq5_mul` are the same laws for real exponents.
- Eq. (7): `x ^ y` for real $y$ is the power of Mathlib, which `Real.rpow` defines with `Real.exp` and `Real.log`, not by the squeeze of the book. The statements `TAOCP.S1_2_2.eq7` and `TAOCP.S1_2_2.eq7_digits` show that this power lies between the two bounds of the squeeze. They do not say that only one number lies between all the bounds, so they do not state the definition of the book in full.
- Eq. (9): the logarithm is `Real.logb`, which Mathlib defines as `Real.log x / Real.log b`. The two statements say that the power and the logarithm are inverse. The existence and the uniqueness of the logarithm are not stated as such.
- Eqs. (11) and (12) in Lean need only $x, y > 0$ and $c > 0$, and they hold for each base $b$. The handbook asks for $b > 0$ and $b \ne 1$, so the Lean statements are more general.
- Eq. (16): the statement gives the integer $m = \lfloor 10^k x \rfloor$ with the two bounds, and it does not say that $m$ is the only such integer.
- Eq. (17): the statement is the bound that eq. (19) gives, $0 \le \log_{10} x - s_k < 2^{-k}$ for the sum $s_k$ of $n$ and the first $k$ bits. It does not define the infinite expansion.
- Eq. (18): the numbers are `TAOCP.S1_2_2.xSeq`, the bits are `TAOCP.S1_2_2.bBit` and the exponent sum is `TAOCP.S1_2_2.eSeq`. They work on `ℝ`, so they are not computable.
- Eq. (19): `TAOCP.S1_2_2.eq19` starts from $x_0$ with $1 \le x_0 < 10$, and `TAOCP.S1_2_2.eq19_book` has the form of the book with $x_0 = x / 10^n$.

The other Mathlib names that the statements use are `Real.logb`, `Real.log`, `Real.exp`, `Int.floor` and the norm `‖z‖` on `ℂ`. Mathlib's `Real.log` is defined on all nonzero reals as the logarithm of the absolute value, and $\log 0 = 0$. The book's logarithm is defined only for $x > 0$, so each statement keeps the hypothesis $0 < x$ where it matters. The binary logarithm $\lg$ is `Real.logb 2`, by `TAOCP.S1_2_2.eq13`.

The exercises 1.2.2-1 to 4, 7 to 23, 29 and 30 have statements in `TAOCP/Problems/S1_2_2/` and solutions in `TAOCP/Solutions/S1_2_2/`. The name in the table is the theorem `solved` of the solution file. The exercises 5, 6 and 24 to 28 are not yet stated.

### Notes and history

The definition of $b^{p/q}$ as a root is due to Nicole Oresme (about 1360). John Wallis (1655) and Isaac Newton (1669) gave the way to define $b^x$ for a real exponent by a sequence of rational exponents. Logarithms were first printed by John Napier in 1614, after he worked out the natural logarithm, in a slightly changed form, around 1590. Henry Briggs published tables of base $10$ in 1624, and the method of Briggs, with a series of root extractions, is the ancestor of the shift-and-add method of exercise 1.2.2-25. F. Cajori traced the history of the logarithm and the exponential in seven papers in volume 20 (1913) of the American Mathematical Monthly. The short symbol $\lg$ for the binary logarithm was suggested by E. M. Reingold.

The definition of the real numbers by decimal expansions is for teaching. Modern analysis defines them by Dedekind cuts (1872) or by Cauchy sequences (G. Cantor, 1872), and proves that each real number has a decimal expansion with the uniqueness rule of this chapter. The proof of the existence of the logarithm in this chapter is the proof for the uniqueness and the existence of an inverse function from the order and the completeness of the real numbers. In a modern text it is shorter: $b^x$ is continuous and strictly increasing with range $(0, \infty)$, so it has an inverse. The account here follows the digit method of the book, because the same digit method is the algorithm of eq. 1.2.2(16) and eq. 1.2.2(18).

The squaring method of eq. 1.2.2(18) is a form of the old method of finding the digits of a logarithm by repeated squaring. Methods that use shifts and additions only, in the style of Briggs, are in exercises 1.2.2-25 and 28. Methods of the same kind compute the trigonometric functions: the CORDIC method of J. E. Volder (1959) and the pseudo-division of J. E. Meggitt (1962).

The project has no errata of Section 1.2.2 to report for the statements of the text. The value of $10^{0.30102999}$ in eq. 1.2.2(8), to twelve significant digits, is $1.99999997392\ldots$, as given in the example of that block.
