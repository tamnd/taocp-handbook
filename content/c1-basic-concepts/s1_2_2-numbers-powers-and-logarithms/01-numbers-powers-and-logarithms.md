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

What does $2^{\sqrt2}$ mean? Multiplying $2$ by itself $\sqrt2$ times makes no sense, and yet the book needs powers with every real exponent, and logarithms as their inverses, from this section on. Section 1.2.2 answers in three moves. A real number is a decimal expansion, which is read as a sequence of bounds that squeeze the number between rationals. A power $b^x$ is built in stages, first for integer $x$ by a recursion, then for fractions by roots, and then for real $x$ by squeezing the value between powers with finite decimal exponents. The logarithm is the inverse of the power, and the three rules for logarithms are the laws of exponents read backwards. The section ends with a method that computes $\log_{10} x$ one binary digit at a time, using one squaring for each digit. The book leaves most proofs of the laws to the exercises; this chapter carries them out, because later sections use the laws without comment. The reader needs only the induction of Section 1.2.1.

### The ideas

The book does not construct the real numbers by cuts or by Cauchy sequences. It takes an expansion $n + 0.d_1 d_2 d_3 \ldots$ as the definition and reads it as a sequence of bounds: each new digit cuts an interval of width $10^{-k}$ into ten parts and picks one. This chapter adds one fact that the book takes for granted, namely that every real number has exactly one such expansion, so that no two expansions name the same number.

The same squeeze defines the powers. For an integer exponent, $b^n$ is a product, and induction gives the laws of exponents. For a fraction $p/q$ the power is the $q$th root of $b^p$. For a real exponent $x$, let $t_k$ be $x$ cut off after $k$ places. Then $b^{t_k}$ is a known number that rises with $k$, and $b^{t_k + 10^{-k}}$ is a known number that falls with $k$. The gap between the two shrinks to zero, so exactly one number lies between all the pairs, and that number is $b^x$.

Read the squeeze backwards and it produces logarithms. Given $y$, choose the integer $n$ and then the digits $d_1, d_2, \ldots$ one at a time, each as large as possible while $b^{t_k}$ stays at or below $y$. The limit is $\log_b y$. This proves that the logarithm exists, and it is also a first method of computation, since it only compares $y$ with powers of $b$. The three rules of the logarithm then come from the laws of exponents: $b^{x+y} = b^x b^y$ gives $\log_b(xy) = \log_b x + \log_b y$, the law $(b^x)^y = b^{xy}$ gives $\log_b(c^y) = y \log_b c$, and a change of base multiplies every logarithm by the constant $\log_b c$.

The last idea is that squaring doubles a logarithm. If $1 \le x < 10$, then $\log_{10} x$ lies in $[0, 1)$, and the first binary digit of a number in $[0,1)$ is $1$ exactly when the number is at least $\tfrac12$. Squaring $x$ doubles the logarithm, so that digit is $1$ exactly when $x^2 \ge 10$, and dividing by $10$ then removes it. Repeating the step gives all the bits. The invariant of eq. 1.2.2(19), proved by induction as in Section 1.2.1, is what makes this correct.

### Definitions, results and proofs

Everything starts from the number systems that the rest of the book takes for granted, and from a notation for intervals that cannot be confused with a pair of numbers.

**Definition C1.1.2.2.1 (the number systems, TAOCP Section 1.2.2).** The integers are $\ldots, -2, -1, 0, 1, 2, \ldots$. A rational number is a quotient $p/q$ of two integers with $q > 0$. A real number is a number that a decimal expansion names (see eq. 1.2.2(1) below). A complex number is $z = x + iy$ with $x$ and $y$ real and $i^2 = -1$. For real $u \le v$, the closed interval $[u \ldotp\ldotp v]$ is the set of $x$ with $u \le x \le v$, the open interval $(u \ldotp\ldotp v)$ is the set with $u < x < v$, and the two half-open intervals $[u \ldotp\ldotp v)$ and $(u \ldotp\ldotp v]$ keep one end point. The end point $-\infty$ or $\infty$ is allowed on an open end.

Node: 1.2.2-def-numbers · Lean: not yet stated

The five sets nest: the integers lie inside the rational numbers, which lie inside the real numbers, which lie inside the complex numbers. One rational number has many names, since $2/4$ and $1/2$ are equal; it is in lowest terms when $p$ and $q$ have no common factor. The book works with real numbers and turns to complex numbers only when the real ones make a topic harder. The notation with two dots keeps an interval $(1 \ldotp\ldotp 2)$ apart from the pair $(1, 2)$.

A few cases fix the notation. The number $-7/3$ is rational with $p = -7$ and $q = 3$, and $0.5$ is rational because $0.5 = 1/2$. The interval $[0 \ldotp\ldotp \infty)$ is the set of nonnegative real numbers, and $(1 \ldotp\ldotp 2]$ contains $2$ but not $1$. The number $\sqrt{2}$ is real but not rational, and the reason is the model for several arguments below. Suppose $\sqrt2 = p/q$ in lowest terms. Then $p^2 = 2q^2$, so $p$ is even, $p = 2r$, and $4r^2 = 2q^2$ gives $q^2 = 2r^2$, so $q$ is even too, which contradicts the lowest terms. The proof that $\log_{10} 2$ is irrational below has the same shape.

A real number is more than a point on a line: it comes with digits. The next definition says which strings of digits are allowed, and the theorem after it says what they mean.

**Definition C1.1.2.2.2 (a real number as a decimal expansion, TAOCP eq. 1.2.2(1)).** A decimal expansion is an expression $n + 0.d_1 d_2 d_3 \ldots$, where $n$ is an integer, each $d_i$ is one of the digits $0, 1, \ldots, 9$, and the digits are not all equal to $9$ from some place on. The real number that it names is the one that satisfies the bounds of eq. 1.2.2(2).

Node: TAVBEJT77H · Lean: not yet stated

The integer part $n$ may be negative, and the digits after the point always count upward from it. So $-0.5$ is $-1 + 0.5000\ldots$, with integer part $-1$. The ban on a tail of nines fixes the form of the expansion: without it, $0.4999\ldots$ and $0.5000\ldots$ would be two names for one number. The next theorem shows that, with the ban, each real number has exactly one expansion.

Three examples show what the definition admits. The fraction $3/8$ has the expansion $0 + 0.375000\ldots$, and $1/7$ has the repeating expansion $0 + 0.142857\,142857\ldots$. The string $1 + 0.2399999\ldots$ with an endless tail of nines is excluded; the number it would name is $1 + 0.24000\ldots = 1.24$, which has its own expansion.

**Theorem C1.1.2.2.3 (the bounds of a decimal expansion, TAOCP eq. 1.2.2(2)).** Let $x$ be a real number. For each integer $k \ge 0$ let $t_k = n + d_1/10 + \cdots + d_k/10^k$ (so $t_0 = n$). Each real number $x$ has exactly one such expansion. The expansion $x = n + 0.d_1 d_2 \ldots$ means that
$$t_k \le x < t_k + \frac{1}{10^k} \qquad \text{for each } k \ge 0.$$

Node: TA6FMM8TYB · Lean: `TAOCP.S1_2_2.eq2`

The bounds say that $t_k$ is $x$ cut off after $k$ places, always rounded down. They are the real meaning of an infinite string of digits, since an infinite sum cannot be written out. Uniqueness is the reason for the rule about the tail of nines, and it is what lets the book compare two real numbers by comparing digits from the left (exercise 1.2.2-6). The bounds return in eq. 1.2.2(7), with the exponent in the place of $x$.

For $x = 22/7 = 3.142857\ldots$, the table shows $t_k$ and $t_k + 10^{-k}$ for $k = 0, \ldots, 4$, and in every row $x$ lies in the interval, with the interval shrinking by a factor of ten each time.

| $k$ | $t_k$ | $t_k + 10^{-k}$ | $t_k \le 22/7 <$ upper bound? |
|---|---|---|---|
| 0 | 3 | 4 | yes |
| 1 | 3.1 | 3.2 | yes |
| 2 | 3.14 | 3.15 | yes |
| 3 | 3.142 | 3.143 | yes |
| 4 | 3.1428 | 3.1429 | yes |

Each $t_k$ equals $\lfloor 10^k x \rfloor / 10^k$; for example $10^4 \cdot 22/7 = 31428.57\ldots$, whose floor is $31428$. This is also the idea of the proof: the digits of $x$ are the successive floors of $10^k x$, and the expansion is forced because an integer is determined by being at most $y$ and above $y-1$.

*Proof.* Existence. For $k \ge 0$ let $a_k = \lfloor 10^k x \rfloor$, the greatest integer not above $10^k x$ (Section 1.2.4 treats the floor function in detail). Put $n = a_0$ and $d_k = a_k - 10 a_{k-1}$ for $k \ge 1$. From $a_{k-1} \le 10^{k-1} x < a_{k-1} + 1$ it follows that $10 a_{k-1} \le 10^k x < 10 a_{k-1} + 10$. Since $a_k$ is the greatest integer at most $10^k x$, it lies in $[10 a_{k-1}, 10 a_{k-1} + 9]$, so $0 \le d_k \le 9$. By induction on $k$, $a_k = 10^k t_k$, which gives $t_k \le x < t_k + 10^{-k}$. It remains to show that the digits do not all equal $9$ from a place $K$ on. Suppose they do. Then for $k > K$, $a_k = 10^{k-K} a_K + (10^{k-K} - 1)$, and so $x \ge a_k / 10^k = a_K/10^K + 10^{-K} - 10^{-k}$ for each $k > K$. Letting $k$ grow gives $x \ge (a_K + 1)/10^K$. But $x < (a_K + 1)/10^K$, a contradiction.

Uniqueness. Let $n + 0.d_1 d_2 \ldots$ be any expansion of $x$ with the bounds of the theorem. Then $10^k t_k$ is an integer, and $10^k t_k \le 10^k x < 10^k t_k + 1$. The only integer with this property is $\lfloor 10^k x \rfloor$. So $10^k t_k = a_k$ for each $k$, and $n$ and each digit $d_k = 10^k t_k - 10 \cdot 10^{k-1} t_{k-1}$ are fixed by $x$. $\square$

Complex numbers enter only through their size, so the next definition is short.

**Definition C1.1.2.2.4 (the absolute value of a complex number, TAOCP eq. 1.2.2(3)).** For $z = x + iy$ with real $x$ and $y$, the absolute value is $|z| = \sqrt{x^2 + y^2}$. The conjugate of $z$ is $\bar z = x - iy$.

Node: TAKY3A91VT · Lean: `TAOCP.S1_2_2.eq3`

The absolute value is the distance of the point $(x, y)$ from the origin of the plane, and for real $z$ it is the usual absolute value. The conjugate satisfies $z \bar z = x^2 + y^2 = |z|^2$, since $(x + iy)(x - iy) = x^2 - i^2 y^2 = x^2 + y^2$. This identity gives the main property of the absolute value, $|zw| = |z|\,|w|$ for all complex $z$ and $w$, which many later bounds rest on.

For $z = 3 + 4i$ the definition gives $|z| = \sqrt{9 + 16} = 5$ and $z \bar z = 25$. For $z = 1 + 2i$ and $w = 3 - i$ the product is $zw = 3 - i + 6i - 2i^2 = 5 + 5i$, so $|zw| = \sqrt{50} = 5\sqrt2$, and indeed $|z| = \sqrt5$, $|w| = \sqrt{10}$ and $\sqrt5 \cdot \sqrt{10} = \sqrt{50}$.

*Proof of the product rule.* The idea is to pass through the conjugate, which turns the square root into a product. The conjugate of a product is the product of the conjugates: $\overline{zw} = \bar z \bar w$, by a direct expansion of $(x + iy)(u + iv) = (xu - yv) + i(xv + yu)$ and of $(x - iy)(u - iv) = (xu - yv) - i(xv + yu)$. Then $|zw|^2 = zw\,\overline{zw} = z \bar z\, w \bar w = |z|^2 |w|^2$. Both sides are nonnegative, so the square roots agree: $|zw| = |z||w|$. $\square$

With the numbers in place, powers come next. The recursion below is the starting point, and the rest of the section extends it step by step.

**Definition C1.1.2.2.5 (integer powers, TAOCP eq. 1.2.2(4)).** Let $b$ be a positive real number. The power $b^n$ for an integer $n$ is given by $b^0 = 1$, then $b^n = b^{n-1} b$ for $n > 0$, and $b^n = b^{n+1}/b$ for $n < 0$.

Node: TAQFZ535TS · Lean: `TAOCP.S1_2_2.eq4`, `TAOCP.S1_2_2.ipow`

Upward, the rule builds each positive power from the one before it by one multiplication; downward, it builds each negative power from the one after it by one division. The downward rule is forced if $b^{n} = b^{n-1}b$ is to hold for all $n$: solve for $b^{n-1}$ and put $n = 0$ to get $b^{-1} = 1/b$. So this is the only definition that keeps the upward rule true everywhere. The recursion makes sense for any nonzero base; the book fixes $b > 0$ because roots are taken later.

With $b = 2$ the upward rule gives $2^1 = 2$, $2^2 = 4$, $2^3 = 8$, and the downward rule gives $2^{-1} = 2^0/2 = 1/2$, $2^{-2} = 2^{-1}/2 = 1/4$, $2^{-3} = 1/8 = 0.125$. For $b = 3/2$ and $n = 4$ the power is $81/16 = 5.0625$. A negative base shows that the recursion does not need $b>0$: for $-3$ it gives $(-3)^{-3} = ((-3)^{-2})/(-3) = (1/9)/(-3) = -1/27$, because $(-3)^3 = -27$.

A recursion fixes each value, but it does not yet say how two powers combine. That is what makes powers worth having, and for integer exponents it follows from the recursion alone.

**Theorem C1.1.2.2.6 (the laws of exponents for integers, TAOCP eq. 1.2.2(5)).** Let $b > 0$ and let $x$ and $y$ be integers. Then
$$b^{x+y} = b^x b^y, \qquad (b^x)^y = b^{xy}.$$

Node: TAHES3Y1A1 · Lean: `TAOCP.S1_2_2.eq5_int`

These two laws are the reason that the notation $b^n$ is useful. The first turns a sum of exponents into a product of powers, and the second turns the power of a power into a product of exponents. The section extends them from integers to fractions and then to all real $x$ and $y$, and the logarithm rules below are the same laws read in the other direction.

A numerical check shows the pattern. With $b = 2$, $x = 5$ and $y = -3$, the first law gives $2^{x+y} = 2^2 = 4$ and $2^5 \cdot 2^{-3} = 32/8 = 4$. With $x = -2$ and $y = 3$, the second law gives $(2^{-2})^3 = (1/4)^3 = 1/64$ and $2^{-6} = 1/64$.

*Proof.* The recursion is the only tool, and each law is proved by induction on $y$, upward from $y = 0$ and then downward. First, $b^{n+1} = b^n b$ for all integers $n$. For $n \ge 0$ this is the definition at $n + 1 > 0$. For $n < 0$ the definition at $n$ says $b^n = b^{n+1}/b$, which is the same statement.

The law $b^{x+y} = b^x b^y$, for a fixed $x$. For $y \ge 0$ use induction on $y$. The case $y = 0$ says $b^x = b^x \cdot 1$. If it holds for $y$, then $b^{x+y+1} = b^{x+y} b = b^x b^y b = b^x b^{y+1}$. For $y < 0$ use induction downward from $y = 0$. If $b^{x+y+1} = b^x b^{y+1}$, then $b^{x+y} = b^{x+y+1}/b = b^x b^{y+1}/b = b^x b^y$.

The law $(b^x)^y = b^{xy}$, for a fixed $x$. Let $c = b^x$. For $y \ge 0$ use induction on $y$. The case $y = 0$ says $c^0 = 1 = b^0$. If $c^y = b^{xy}$, then $c^{y+1} = c^y c = b^{xy} b^x = b^{xy + x} = b^{x(y+1)}$ by the first law. For $y < 0$ use induction downward. If $c^{y+1} = b^{x(y+1)}$, then $c^y = c^{y+1}/c = b^{xy + x}/b^x = b^{xy}$. $\square$

Fractions are the next step, and here a real number is needed for the first time that need not be rational: $2^{1/2}$ is not a quotient of integers.

**Definition C1.1.2.2.7 (rational powers, TAOCP eq. 1.2.2(6)).** Let $b > 0$ and let $p/q$ be a rational number with $q > 0$. Then $b^{p/q}$ is the positive number $v$ with $v^q = b^p$, that is, the $q$th root of $b^p$.

Node: TA6T2TS35A · Lean: `TAOCP.S1_2_2.eq6`, `TAOCP.S1_2_2.eq6_pow`, `TAOCP.S1_2_2.eq6_root`

A definition like this is good only if three things hold: the root $v$ exists and is unique; the value does not depend on how the rational number is written, since $p/q = ap/aq$; and the laws of exponents still hold. The three proofs follow. The idea of the definition is due to Oresme, and it is the basis of the later definition for real exponents.

For example, $8^{2/3}$ is the cube root of $8^2 = 64$, which is $4$. The value $(0.125)^{-2/3}$ is the cube root of $(0.125)^{-2} = 64$, so it is again $4$. Writing the exponent in two ways gives the same power: $4^{3/2}$ is the square root of $64$, which is $8$, and $4^{6/4}$ is the fourth root of $4^6 = 4096$, which is $8$ again.

*Proof that the root exists and is unique.* Uniqueness is easy and existence uses the least upper bound. Let $u > 0$ and let $m \ge 1$ be an integer. Uniqueness: if $0 < v < w$ then $v^m < w^m$, because each factor of $v$ is below the matching factor of $w$, so there is at most one positive $v$ with $v^m = u$. Existence: let $S$ be the set of positive $v$ with $v^m \le u$. It is not empty, since it contains $\min(1, u)$, and it is bounded above by $\max(1, u)$ (a number $v > \max(1, u)$ has $v^m \ge v > u$). Let $s$ be its least upper bound. Suppose $s^m < u$. For $0 < \varepsilon < 1$, the difference $(s + \varepsilon)^m - s^m = \varepsilon \sum_{j=0}^{m-1} (s+\varepsilon)^j s^{m-1-j} \le \varepsilon m (s+1)^{m-1}$. For small $\varepsilon$ this is less than $u - s^m$, so $s + \varepsilon \in S$, which contradicts that $s$ is an upper bound. Suppose $s^m > u$. For $0 < \varepsilon < s$, $s^m - (s - \varepsilon)^m \le \varepsilon m s^{m-1}$, so for small $\varepsilon$, $(s - \varepsilon)^m > u$. Each $v \in S$ has $v^m \le u < (s - \varepsilon)^m$, so $v < s - \varepsilon$. Then $s - \varepsilon$ is an upper bound smaller than $s$, which is a contradiction. So $s^m = u$. $\square$

*Proof that the value does not depend on the writing.* Let $w$ be the $q$th root of $b^p$, so $w^q = b^p$. For an integer $a \ge 1$, $w^{aq} = (w^q)^a = (b^p)^a = b^{ap}$ by the law for integers. So $w$ is also the $aq$th root of $b^{ap}$, and $b^{ap/aq} = b^{p/q}$. If $p/q = p'/q'$, then $b^{p/q} = b^{pq'/qq'}$ and $b^{p'/q'} = b^{p'q/q'q}$, and the two exponents are equal as integer pairs because $pq' = p'q$. $\square$

*Proof of the laws for rational exponents.* The trick is a common denominator and a common root: with one number $c$, both exponents become integer powers of $c$, and the integer laws apply. Write two rational numbers with a common denominator $D$: $x = P/D$ and $y = R/D$. Let $c = b^{1/D^2}$, the positive number with $c^{D^2} = b$. Then $b^{P/D} = c^{DP}$, since $(c^{DP})^D = c^{D^2 P} = b^P$. In the same way $b^{R/D} = c^{DR}$, and $b^{(P+R)/D} = c^{D(P+R)}$. So the first law holds: $b^x b^y = c^{DP} c^{DR} = c^{D(P+R)} = b^{x+y}$ by the integer law. For the second law, $(b^x)^y = (c^{DP})^{R/D}$. The positive number $c^P$ satisfies $(c^P)^D = c^{PD}$, so $(c^{DP})^{1/D} = c^P$, and then $(c^{DP})^{R/D} = (c^P)^R = c^{PR}$. On the other side, $b^{xy} = b^{PR/D^2} = c^{PR}$, because $(c^{PR})^{D^2} = (c^{D^2})^{PR} = b^{PR}$. The two sides agree. $\square$

Roots cover every rational exponent, but $2^{\sqrt2}$ still has no meaning. For an irrational exponent the decimal expansion of the exponent does the work, through the bounds of eq. 1.2.2(2).

**Definition C1.1.2.2.8 (real powers, TAOCP eq. 1.2.2(7)).** Let $b > 1$ and let $x = n + 0.d_1 d_2 \ldots$ be a real number, with $t_k$ as in eq. 1.2.2(2). Then $b^x$ is the unique real number that satisfies the bounds below. For $b = 1$ the power is $b^x = 1$. For $0 < b < 1$ the power is $b^x = (1/b)^{-x}$.
$$b^{t_k} \le b^x < b^{t_k + 10^{-k}} \qquad \text{for each } k \ge 0.$$


Node: TA5VGG8ZP8 · Lean: `TAOCP.S1_2_2.eq7`, `TAOCP.S1_2_2.eq7_digits`, `TAOCP.S1_2_2.rpow_eq_one_div_rpow_neg`

The numbers $t_k$ and $t_k + 10^{-k}$ are rational, so both bounds are rational powers, which are already defined. The lower bounds rise with $k$ and the upper bounds fall with $k$. The definition claims that exactly one real number lies in all these intervals, and that it deserves to be called $b^x$. That claim has two parts: the widths of the intervals go to zero, which needs a bound, and nested intervals with vanishing widths have a common point, which is the completeness of the real numbers.

To see the squeeze at work, take $b = 2$ and $x = \pi = 3.14159265\ldots$. The intervals for the first values of $k$ are, to five decimals,

| $k$ | $t_k$ | lower bound $2^{t_k}$ | upper bound $2^{t_k + 10^{-k}}$ |
|---|---|---|---|
| 0 | 3 | 8 | 16 |
| 1 | 3.1 | 8.57419 | 9.18959 |
| 2 | 3.14 | 8.81524 | 8.87656 |
| 3 | 3.141 | 8.82135 | 8.82747 |
| 4 | 3.1415 | 8.82441 | 8.82502 |

The value of $2^\pi$ is $8.82498\ldots$, and it lies inside every interval. The width falls by a factor of about $10$ at each step, as the proof below predicts.

*Proof that the definition makes sense.* Two things are needed: the intervals are nested, and their widths tend to zero, which Bernoulli's inequality gives. Let $b > 1$. First, $b^r$ is strictly increasing in the rational $r$. If $t > 0$ is rational, $t = p/q$ with $p, q > 0$, then $b^p > 1$, and the $q$th root $v$ of $b^p$ is above $1$, since $v \le 1$ would give $v^q \le 1$. So for rational $r < s$, $b^s/b^r = b^{s - r} > 1$ by the rational laws. The lower bounds $b^{t_k}$ do not fall with $k$, since $t_k \le t_{k+1}$. The upper bounds do not rise: $t_{k+1} + 10^{-k-1} = t_k + (d_{k+1} + 1) 10^{-k-1} \le t_k + 10^{-k}$. Each interval is nonempty since $t_k < t_k + 10^{-k}$.

Now the width. For $N = 10^k$ and $c = b^{1/N}$ write $c = 1 + y$ with $y > 0$. Bernoulli's inequality says $(1 + y)^N \ge 1 + Ny$ (induction on $N$: $(1+y)^{N+1} \ge (1 + Ny)(1 + y) \ge 1 + (N+1)y$). So $b = c^N \ge 1 + Ny$, which gives $y \le (b - 1)/N$, that is
$$b^{1/10^k} - 1 \le \frac{b - 1}{10^k}.$$
Hence the width of the $k$th interval is $b^{t_k}(b^{10^{-k}} - 1) \le b^{n+1}(b - 1)/10^k$, using $t_k \le n + 1$. This goes to zero.

A sequence of nested closed intervals of widths that go to zero has exactly one common point, by the completeness of the real numbers. This point is $b^x$. If $x$ is itself rational, the rational power $b^x$ lies in all the intervals, because $t_k \le x < t_k + 10^{-k}$ and $b^r$ is strictly increasing in rational $r$; so the new definition agrees with the old one. $\square$

The laws of exponents must now be carried over to real exponents, and the proofs for rational exponents do not help, because an irrational exponent has no common denominator with anything. What helps is a second description of $b^x$ that respects products: for $b > 1$, the number $b^x$ is the least upper bound of the powers $b^r$ with $r$ rational and $r \le x$. Each such $b^r$ is at most $b^x$: if $r < x$, then $r < t_k$ for large $k$, since $t_k > x - 10^{-k}$, and so $b^r \le b^{t_k} \le b^x$; if $r = x$ the two numbers are equal. And the rational powers $b^{t_k}$, with $t_k \le x$, come within the width of the $k$th interval of $b^x$, which tends to zero. Rational exponents just below a rational $q$ give the same supremum, because $b^{q - 10^{-k}} = b^q / b^{10^{-k}}$ and $b^{10^{-k}} \to 1$ by the bound above; so for every real $z$ the supremum of $b^r$ over rational $r < z$ is also $b^z$.

*Proof of the laws for real exponents.* Let $b > 1$. For the first law, every rational $r \le x$ and $s \le y$ give $r + s \le x + y$, so $b^{r+s} \le b^{x+y}$. Conversely, each rational $q < x + y$ is such a sum: since $q - y < x$, there is a rational $r$ with $q - y < r < x$, and then $s = q - r < y$. So the products $b^r b^s = b^{r+s}$ have the supremum $b^{x+y}$, and since the least upper bound of the products of two sets of positive numbers is the product of their least upper bounds, $b^x b^y = b^{x+y}$. For the second law let $x > 0$, so that $b^x > 1$. First take a rational $r = p/q$ with $q > 0$; then $(b^{xp/q})^q = b^{xp}$ by the first law applied $q$ times, and $b^{xp} = (b^x)^p$ by the first law applied $|p|$ times, so $b^{xp/q}$ is the $q$th root of $(b^x)^p$, that is, $(b^x)^r = b^{xr}$. For real $y$, both sides are suprema: $(b^x)^y$ is the supremum of $(b^x)^r = b^{xr}$ over rational $r \le y$, and $b^{xy}$ is the supremum of $b^s$ over rational $s \le xy$. Each $b^{xr}$ is at most $b^{xy}$, because $xr \le xy$ and $b^t$ is increasing in real $t$ (for $t < u$ the first law gives $b^u = b^t b^{u-t}$, and $b^{u-t} \ge b^{t_k} > 1$ for a truncation $t_k > 0$ of $u - t$). Conversely each rational $s < xy$ has a rational $r$ with $s/x < r < y$, so $b^s \le b^{xr}$, and the rational $s < xy$ already have the supremum $b^{xy}$. The two suprema agree. The cases $x < 0$, $x = 0$ and $b < 1$ reduce to this one by $b^{-x} = 1/b^x$ and by the definition $b^x = (1/b)^{-x}$. $\square$

The squeeze is also a way to compute. The next example uses it on the number $2$, and it prepares the value of $\log_{10} 2$.

**Example C1.1.2.2.9 (two powers of 10 near 2, TAOCP eq. 1.2.2(8)).** The two numbers $10^{0.30102999}$ and $10^{0.30103000}$ surround the number $2$:
$$10^{0.30102999} = 1.9999999739\ldots, \qquad 10^{0.30103000} = 2.0000000199\ldots$$

Node: TAJFAWPZ3F · Lean: not yet stated

Each exponent is a rational number with a finite decimal expansion, so each power is computed by roots. The two results lie on opposite sides of $2$, and the exponents differ by $10^{-8}$. Since $10^x$ is strictly increasing in $x$, any exponent $x$ with $10^x = 2$ lies between $0.30102999$ and $0.30103000$, which gives eight correct decimal places of $x$.

With forty digits of precision the two values are $1.99999997392\ldots$ and $2.00000001997\ldots$. Their relative distances from $2$ are about $1.3 \times 10^{-8}$ and $10^{-8}$. The law of exponents gives a check: $10^{0.30103000} / 10^{0.30102999} = 10^{0.00000001} = 1 + 2.3026 \times 10^{-8} + \ldots$, and the quotient of the two numbers above is $2.00000001997/1.99999997392 = 1.0000000230\ldots$, in agreement.

*Proof.* Each claim is an exact statement about integers. Write $0.30102999 = 30102999/10^8$. By eq. 1.2.2(6), $10^{30102999/10^8}$ is below $2$ if and only if $10^{30102999} < 2^{10^8}$, because the $10^8$th power is strictly increasing. In the same way, $10^{30103000/10^8} > 2$ if and only if $10^{30103000} > 2^{10^8}$. These two comparisons of integers can be decided by exact arithmetic, and the digits shown above come from a computation with 40 digits of precision. $\square$

The squeeze run backwards defines the logarithm.

**Definition C1.1.2.2.10 (the logarithm, TAOCP eq. 1.2.2(9)).** Let $b > 0$, $b \ne 1$, and $y > 0$. The logarithm of $y$ to the base $b$, written $\log_b y$, is the real number $x$ with $b^x = y$. It exists, and it is unique. By the definition,
$$y = b^{\log_b y}, \qquad x = \log_b(b^x).$$

Node: TAGZ83HEKX · Lean: `TAOCP.S1_2_2.eq9_rpow_logb`, `TAOCP.S1_2_2.eq9_logb_rpow`

The two equations say that $x \mapsto b^x$ and $y \mapsto \log_b y$ are inverse to each other. The base $1$ is excluded because $1^x = 1$ takes only one value. The proof of existence reads eq. 1.2.2(7) from right to left: given the value, find the exponent digit by digit. Section 1.2.2 later turns the same procedure into a way to compute a logarithm.

Some values: $\log_2 8 = 3$ since $2^3 = 8$; $\log_{10} 0.001 = -3$; $\log_{1/2} 8 = -3$ because $(1/2)^{-3} = 8$; and $\log_2 10 = 3.3219\ldots$ since $2^{3.3219} \approx 10$. For every admissible $b$, $\log_b 1 = 0$ and $\log_b b = 1$. The value $\log_b(-1)$ is not defined, because $b^x > 0$ for each real $x$.

*Proof.* Let first $b > 1$ and $y > 0$. Uniqueness: $b^x$ is strictly increasing in $x$ (shown in the proof of eq. 1.2.2(7), and by the first law for real exponents), so two exponents with the same power are equal. Existence: choose the integer $n$ as the largest integer with $b^n \le y$. Such an $n$ exists, since the powers $b^n$ grow without bound as $n \to \infty$ and fall to $0$ as $n \to -\infty$. Suppose that $t_{k-1}$ has been chosen with $b^{t_{k-1}} \le y < b^{t_{k-1} + 10^{-(k-1)}}$. Choose $d_k$ as the largest digit in $\{0, \ldots, 9\}$ with $b^{t_{k-1} + d_k/10^k} \le y$. Digit $0$ works. If $d_k < 9$, the maximality gives $y < b^{t_k + 10^{-k}}$. If $d_k = 9$, then $t_k + 10^{-k} = t_{k-1} + 10^{-(k-1)}$ and the bound is the one known from the step before. So $b^{t_k} \le y < b^{t_k + 10^{-k}}$ for each $k$. Let $x$ be the number $n + 0.d_1 d_2 \ldots$ if the digits do not end in an endless tail of $9$s. If they do end in nines from the place $K$, then $y \ge b^{t_k}$ for all $k$ and $b^{t_k} \to b^{t_K + 10^{-K}}$, which contradicts $y < b^{t_K + 10^{-K}}$. So the expansion is valid. Both $y$ and $b^x$ lie in the interval $[b^{t_k}, b^{t_k + 10^{-k}})$ for each $k$, the widths go to zero, and so $y = b^x$.

For $0 < b < 1$, $b^x = (1/b)^{-x}$ by definition, so $y = b^x$ if and only if $-x$ is the logarithm of $y$ to the base $1/b$. This gives existence and uniqueness. The two displayed equations are the definition itself. $\square$

The example above now fixes the first digits of the most used logarithm in the book.

**Example C1.1.2.2.11 (the value of $\log_{10} 2$, TAOCP eq. 1.2.2(10)).** From eq. 1.2.2(8),
$$\log_{10} 2 = 0.30102999\ldots$$

Node: TAT7EWGNPG · Lean: not yet stated

The exponent $x$ with $10^x = 2$ is greater than $0.30102999$ and less than $0.30103000$, since the two powers in eq. 1.2.2(8) lie on the two sides of $2$ and $10^x$ is strictly increasing. By eq. 1.2.2(2), these two bounds fix the first eight digits after the point: $0.30102999$. The next digits are $56\ldots$, so the full value is $0.3010299956\ldots$. This number is irrational (exercise 1.2.2-10, proved below). It also shows that a few digits of an exponent do not always fix the digits of the power: for each $k$, if $x$ agrees with $\log_{10} 2$ in its first $k$ places, then $10^x$ can be just below $2$ or at least $2$, so no finite number of digits of $x$ tells whether the expansion of $10^x$ starts with $1.999$ or with $2.000$ (exercise 1.2.2-11).

The value gives quick estimates. Since $10^{0.30103} \approx 2$, the number $2^{10} = 1024$ has $\log_{10} 1024 = 10 \log_{10} 2 = 3.0103$, and $\log_{10} 5 = 1 - \log_{10} 2 = 0.69897$.

*Proof that $\log_{10} 2$ is irrational.* The argument is the one for $\sqrt2$, with prime factors in place of parity. Suppose $\log_{10} 2 = p/q$ with positive integers $p$ and $q$. Then $10^{p/q} = 2$, so $10^p = 2^q$. The left side is divisible by $5$ and the right side is not, since its only prime factor is $2$. This is a contradiction. $\square$

Each law of exponents, read through the logarithm, becomes a rule for computing with logarithms. The first law gives the rule for a product.

**Theorem C1.1.2.2.12 (the logarithm of a product, TAOCP eq. 1.2.2(11)).** Let $b > 0$, $b \ne 1$, $x > 0$ and $y > 0$. Then
$$\log_b(xy) = \log_b x + \log_b y.$$

Node: TAVXQEFH0N · Lean: `TAOCP.S1_2_2.eq11`

The logarithm turns a product into a sum, which was the reason tables of logarithms were made: with a table of $\log_{10}$, a multiplication becomes an addition and two lookups. The rule also gives $\log_b(x/y) = \log_b x - \log_b y$ (exercise 1.2.2-15), since $\log_b(1/y) = -\log_b y$.

For instance $\log_{10} 6 = \log_{10} 2 + \log_{10} 3 = 0.30103 + 0.47712 = 0.77815$, and a direct computation gives $\log_{10} 6 = 0.778151\ldots$. In base $2$, $\log_2 12 = \log_2 3 + \log_2 4 = 1.58496 + 2 = 3.58496$.

*Proof.* The law of exponents gives the result as soon as the logarithms are named. Let $u = \log_b x$ and $v = \log_b y$, so that $b^u = x$ and $b^v = y$. By the first law of exponents, $xy = b^u b^v = b^{u+v}$. So $b$ to the power $u + v$ is $xy$. By uniqueness of the logarithm, $\log_b(xy) = u + v$. $\square$

The second law, $(b^x)^y = b^{xy}$, gives the rule for a power in the same way.

**Theorem C1.1.2.2.13 (the logarithm of a power, TAOCP eq. 1.2.2(12)).** Let $b > 0$, $b \ne 1$, $c > 0$ and let $y$ be real. Then
$$\log_b(c^y) = y \log_b c.$$

Node: TAD8ZTHRVQ · Lean: `TAOCP.S1_2_2.eq12`

The exponent comes down in front of the logarithm, which makes the logarithm a tool for big powers: the logarithm of $2^{1000}$ is $1000$ times the logarithm of $2$. It also counts digits: the positive integer $N$ has $\lfloor \log_{10} N \rfloor + 1$ decimal digits.

For example $\log_{10}(2^{10}) = 10 \times 0.30103 = 3.0103$, and $2^{10} = 1024$ has $4$ digits. A larger case is $\log_{10}(3^{1000}) = 1000 \times 0.4771212547\ldots = 477.12\ldots$, so $3^{1000}$ has $478$ digits.

*Proof.* This uses the second law of exponents in the same way. Let $L = \log_b c$, so $c = b^L$. By the second law, $c^y = (b^L)^y = b^{Ly}$. So $b$ to the power $Ly$ is $c^y$, and by uniqueness $\log_b(c^y) = Ly = y \log_b c$. $\square$

Base $2$ occurs so often in the analysis of algorithms that it gets its own symbol.

**Definition C1.1.2.2.14 (the binary logarithm, TAOCP eq. 1.2.2(13)).** The binary logarithm of $x > 0$ is $\lg x = \log_2 x$.

Node: TAR1FK2HA8 · Lean: `TAOCP.S1_2_2.eq13`

Binary logarithms count halvings: a number of size $n$ that is halved at each step reaches $1$ in about $\lg n$ steps. For this reason $\lg$ measures the depth of a binary tree, the number of comparisons in a binary search, and the number of bits of an integer. A $\log$ with no base is rare in the book; it appears mostly where a change of base alters only a constant factor, as inside $O$-notation.

Here $\lg 32 = 5$, $\lg 1024 = 10$, $\lg(1/8) = -3$ and $\lg 1000 = 9.9658\ldots$ (a little below $10$, since $2^{10} = 1024$ is a little above $1000$). A positive integer $N$ has $\lfloor \lg N \rfloor + 1$ bits; for $N = 1000$ that is $10$ bits, since $2^9 = 512 \le 1000 < 1024 = 2^{10}$.

Printed tables gave $\log_{10}$, calculus prefers $\ln$, and an analysis of algorithms wants $\lg$. The third rule says that one logarithm is enough.

**Theorem C1.1.2.2.15 (the change of the base, TAOCP eq. 1.2.2(14)).** Let $b, c > 0$ with $b \ne 1$ and $c \ne 1$, and let $x > 0$. Then
$$\log_c x = \frac{\log_b x}{\log_b c}.$$

Node: TAV0DK3C55 · Lean: `TAOCP.S1_2_2.eq14`

Two logarithms of the same number differ by a constant factor that depends only on the two bases, so a table of logarithms to one base gives the logarithms to every base by one multiplication. The special cases are $\lg x = \log_{10} x / \log_{10} 2$ and $\log_{10} x = \ln x/\ln 10$. With $x = b$ the rule gives $\log_c b = 1/\log_b c$ (exercise 1.2.2-20).

Take $\lg 1000 = \log_{10} 1000 / \log_{10} 2 = 3/0.30103 = 9.9658$, and $\log_2 10 = 1/\log_{10} 2 = 3.3219$. A change of base also shows that $\log_8 x = \lg x/\lg 8 = \tfrac13 \lg x$, with the factor $\tfrac13$ and not $\tfrac12$ (compare exercise 1.2.2-18).

*Proof.* Apply $\log_b$ to an identity that holds by definition. By eq. 1.2.2(9), $x = c^{\log_c x}$. Apply $\log_b$ and use the rule for a power: $\log_b x = \log_b (c^{\log_c x}) = (\log_c x)(\log_b c)$. Divide by $\log_b c$, which is not zero since $c \ne 1$. $\square$

One more base is needed, the one with the simplest calculus.

**Definition C1.1.2.2.16 (the natural logarithm, TAOCP eq. 1.2.2(15)).** The natural logarithm is $\ln x = \log_e x$, where $e = 2.718281828459045\ldots$ is the base of natural logarithms.

Node: TA0T0P4C7M · Lean: `TAOCP.S1_2_2.eq15`

The number $e$ is not defined at this point of the book. A standard definition is $e = \lim_{n \to \infty} (1 + 1/n)^n$, and with this base the area under the curve $y = 1/t$ from $t = 1$ to $t = x$ equals $\ln x$ for each $x > 1$. These two facts belong to calculus and are not proved here. For the purposes of this chapter $\ln$ is a logarithm like the others, and every rule above holds for it; in analysis it is the logarithm with the simplest derivative and series.

The limit that defines $e$ has a familiar reading: one unit of money at one hundred percent yearly interest, paid in $n$ equal installments, grows to $(1 + 1/n)^n$. For $n = 1, 2, 4, 12, 365, 10000$ the values are $2$, $2.25$, $2.4414$, $2.6130$, $2.7146$ and $2.7181$, which approach $e$ slowly. The value $\ln 10 = 2.302585\ldots$ gives $\log_{10} 7 = \ln 7/\ln 10 = 1.945910/2.302585 = 0.845098$.

The definition of the logarithm already contains a method of computation, and the next theorem states it in exact form.

**Theorem C1.1.2.2.17 (a bound that gives the digits of a logarithm, TAOCP eq. 1.2.2(16)).** Let $b > 1$, $y > 0$, and let $k \ge 0$ be an integer. Let $m = \lfloor 10^k \log_b y \rfloor$. Then $m$ is the one integer with the property below, and $m/10^k$ is $\log_b y$ rounded down to $k$ decimal places.
$$b^m \le y^{10^k} < b^{m+1}.$$


Node: TA34KYJZZN · Lean: `TAOCP.S1_2_2.eq16`

This is the simplest method to find a logarithm, and it needs only exact powers: raise $y$ to the power $10^k$ and see between which two powers of $b$ the result lies. It is impractical, since $y^{10^k}$ is a huge number, but it is exact, and it explains the faster method that follows.

Take $y = 2$ and $b = 10$. For $k = 1$, $2^{10} = 1024$ lies between $10^3$ and $10^4$, so $m = 3$ and $\log_{10} 2 \in [0.3, 0.4)$. For $k = 2$, $2^{100} = 1.2676\ldots \times 10^{30}$, so $m = 30$ and $\log_{10} 2 \in [0.30, 0.31)$. For $k = 3$, $2^{1000} = 1.0715\ldots \times 10^{301}$, so $m = 301$ and $\log_{10} 2 \in [0.301, 0.302)$. The same procedure for $y = 3$ uses $3^{10} = 59049$, which gives $m = 4$, then $3^{100} = 5.15\ldots \times 10^{47}$, which gives $m = 47$, and $3^{1000} = 1.32\ldots \times 10^{477}$, which gives $m = 477$, and so $\log_{10} 3 = 0.477\ldots$.

*Proof.* The idea is that taking logarithms turns the two inequalities into the definition of a floor. Put $x = \log_b y$. By the rule for a power, $\log_b(y^{10^k}) = 10^k x$. Since $b > 1$, the function $s \mapsto b^s$ is strictly increasing, and so is its inverse. An integer $m$ satisfies $b^m \le y^{10^k} < b^{m+1}$ if and only if $m \le 10^k x < m + 1$, that is $m = \lfloor 10^k x \rfloor$. $\square$

A logarithm can be expanded in binary instead of decimal, and that expansion is what the squaring method produces.

**Definition C1.1.2.2.18 (the binary expansion of a logarithm, TAOCP eq. 1.2.2(17)).** For $x > 0$, the binary expansion of $\log_{10} x$ is the representation below, where $n$ is an integer and each $b_k$ is $0$ or $1$ (the bits).
$$\log_{10} x = n + \frac{b_1}{2} + \frac{b_2}{4} + \frac{b_3}{8} + \cdots,$$


Node: TA3K5VA1YD · Lean: `TAOCP.S1_2_2.eq17`

This is eq. 1.2.2(1) in base $2$ in place of base $10$, applied to a logarithm. The integer part $n$ is the exponent of the power of $10$ in the scientific form of $x$: it is the integer with $1 \le x / 10^n < 10$. The fractional part is $\log_{10}(x/10^n)$, a number in $[0, 1)$, and the bits $b_k$ are its binary digits. The rule on the tail is the same as for decimal digits: the bits are not all $1$ from some place on (exercise 1.2.2-5 asks for the matching definition of the real numbers).

For example, $\log_{10} 2 = 0.3010299956\ldots$ has the bits $0100110100010000010011010\ldots$, which the method of eq. 1.2.2(18) produces (see the run below). So $\log_{10} 2 = 0/2 + 1/4 + 0/8 + 0/16 + 1/32 + 1/64 + \ldots = 0.25 + 0.03125 + 0.015625 + \ldots$. For $x = 3000$ the integer part is $n = 3$, since $3000 / 10^3 = 3$, and $\log_{10} 3000 = 3 + \log_{10} 3 = 3.4771\ldots$.

The next theorem is the fact on which the method rests.

**Theorem C1.1.2.2.19 (the invariant of the squaring method, TAOCP eq. 1.2.2(19)).** Let $x > 0$, let $n$ be the integer with $1 \le x/10^n < 10$, and let $x_0 = x/10^n$. Define $b_k$ and $x_k$ for $k \ge 1$ by the rule of eq. 1.2.2(18) (see the algorithm below). Then for each $k \ge 0$,
$$1 \le x_k = \frac{x^{2^k}}{10^{2^k (n + b_1/2 + \cdots + b_k/2^k)}} < 10.$$

Node: TA73S9TGH1 · Lean: `TAOCP.S1_2_2.eq19`, `TAOCP.S1_2_2.eq19_book`

The statement is a loop invariant in the sense of Section 1.2.1. At each step $x_k$ is the original $x$ raised to the $2^k$th power and divided by the power of $10$ that just brings it back into $[1, 10)$, and the exponent of $10$ is $2^k$ times the part of the logarithm found so far. The invariant is what makes the method correct.

Take $x = 3$, so $n = 0$ and $x_0 = 3$. After $k = 3$ steps the bits are $b_1 b_2 b_3 = 0\,1\,1$, so $b_1/2 + b_2/4 + b_3/8 = 3/8$, and the invariant says $x_3 = 3^8 / 10^{8 \cdot 3/8} = 6561/1000 = 6.561$, the value in the table of the worked run below.

*Proof.* The point is that squaring doubles the exponent, so that one division by $10$ keeps the number in range exactly when a bit $1$ is taken out. The proof is an induction on $k$. For $k = 0$, $x_0 = x/10^n$, and the statement is $1 \le x/10^n < 10$, which is how $n$ was chosen. Suppose the formula holds for $k - 1$, and write $s_{k-1} = n + b_1/2 + \cdots + b_{k-1}/2^{k-1}$, so $x_{k-1} = x^{2^{k-1}}/10^{2^{k-1} s_{k-1}}$ and $1 \le x_{k-1} < 10$. Then $x_{k-1}^2 = x^{2^k}/10^{2^k s_{k-1}}$ and $1 \le x_{k-1}^2 < 100$. If $x_{k-1}^2 < 10$, then $b_k = 0$ and $x_k = x_{k-1}^2$. Then $s_k = s_{k-1}$, the formula holds, and $1 \le x_k < 10$. If $x_{k-1}^2 \ge 10$, then $b_k = 1$ and $x_k = x_{k-1}^2/10$. Then $s_k = s_{k-1} + 1/2^k$, so $10^{2^k s_k} = 10^{2^k s_{k-1}} \cdot 10$, and the formula holds. Also $1 \le x_k < 10$ since $10 \le x_{k-1}^2 < 100$. $\square$

### Algorithms and programs

The invariant of eq. 1.2.2(19) becomes an algorithm as soon as the bits are read off as the loop runs.

**Algorithm C1.1.2.2.20 (the bits of a common logarithm, TAOCP eq. 1.2.2(18)).** The input is a real number $x > 0$ and a number $K \ge 0$ of bits. The output is the integer $n$ and the bits $b_1, \ldots, b_K$ of eq. 1.2.2(17), the first $K$ places of the binary expansion of $\log_{10} x$.

Node: TAZ9CREP22 · Lean: `TAOCP.S1_2_2.xSeq`, `TAOCP.S1_2_2.bBit`, `TAOCP.S1_2_2.eSeq`

Suppose $1 \le z < 10$. Then $\log_{10} z \in [0, 1)$ and $\log_{10}(z^2) = 2 \log_{10} z \in [0, 2)$. Doubling a binary fraction moves its first bit to the integer place, so the first bit of $\log_{10} z$ is $1$ exactly when $z^2 \ge 10$. In that case dividing $z^2$ by $10$ takes away the integer part, and the new number lies again in $[1, 10)$; its logarithm is the fraction that remains after the first bit. The same step then applies to the new number.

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

The loop keeps one variable $z$ in the place of the sequence $x_0, x_1, \ldots$, so that $z = x_k$ after pass $k$.

Take $x = 3$, so $n = 0$ and $z = 3$. The table lists $x_k$ (exact up to $k = 5$, then rounded to 15 significant digits), the bit, and the partial sum $s_k = b_1/2 + \cdots + b_k/2^k$, against the true value $\log_{10} 3 = 0.4771212547\ldots$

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

The first eight bits of $\log_{10} 3$ are $0\,1\,1\,1\,1\,0\,1\,0$. The last column never drops below $0$ and stays below $2^{-k}$, as the proof below shows; it stays put on a pass that produces a $0$ and shrinks on a pass that produces a $1$. Eight squarings have fixed $\log_{10} 3$ to within $2^{-8} \approx 0.0039$, a little better than two decimal places.

*Proof of correctness.* The invariant is the statement of eq. 1.2.2(19): after pass $k$, $1 \le z = x^{2^k}/10^{2^k s_k} < 10$, where $s_k = n + b_1/2 + \cdots + b_k/2^k$. The theorem above proves that the invariant holds at the start ($k = 0$) and is kept by each pass. Now take the logarithm to the base $10$ of the invariant: $0 \le 2^k (\log_{10} x - s_k) < 1$. So
$$s_k \le \log_{10} x < s_k + \frac{1}{2^k}.$$
This is the property of the output: the bits $b_1, \ldots, b_K$ are the first $K$ bits of $\log_{10} x$, and they fix $\log_{10} x$ to an interval of width $2^{-K}$. The same inequality for each $K$ shows that the infinite sequence of bits is the binary expansion of $\log_{10} x$. The algorithm stops, since the loop runs exactly $K$ times.

The cost is easy to count. The loop has $K$ passes, and each has one squaring, one comparison with $10$, and at most one division by $10$. So the total is $K$ squarings, $K$ comparisons and at most $K$ divisions by $10$ (a shift of the decimal point on a decimal computer). To get $m$ decimal places of $\log_{10} x$ takes $K \approx m \lg 10 = 3.32\,m$ passes. This is far less work than the method of eq. 1.2.2(16), which raises $y$ to a power with $10^m$ in the exponent.

A real machine keeps $z$ to a fixed number of digits, so the question is how rounding errors affect the bits. Suppose that each computed square is $z'_{k-1}{}^2 (1 + \eta_k)$ with $|\log_{10}(1 + \eta_k)| \le c$, that the division by $10$ is exact, that the first value has $|\log_{10}(z'_0/z_0)| \le c$, and that each computed $z'_k$ stays in $[1, 10)$. Let $L = \log_{10} x$, $\ell_k = \log_{10} z'_k$ and $T_k = 2^k(L - s_k)$, where $s_k = n + b_1/2 + \cdots + b_k/2^k$. Then $\ell_k = 2\ell_{k-1} + \log_{10}(1 + \eta_k) - b_k$ and $T_k = 2T_{k-1} - b_k$. So $E_k = \ell_k - T_k$ satisfies $E_k = 2E_{k-1} + \log_{10}(1 + \eta_k)$ with $|E_0| \le c$, and therefore $|E_K| \le c(2^K + 2^{K-1} + \cdots + 1) = c(2^{K+1} - 1) < 2^{K+1} c$. Now $L - s_K = (\ell_K - E_K)/2^K$ and $0 \le \ell_K < 1$, so
$$-2c < L - s_K < 2^{-K} + 2c.$$
The computed bits give $\log_{10} x$ with an error below $2^{-K} + 2c$. Exercise 1.2.2-27 asks for the same bound with separate errors for rounding down and rounding up. The early errors are the costly ones, because an error of the first pass is doubled at each later pass; this is why a program keeps extra digits.

### The exercises

Exercises 1.2.2-1 to 4 take a minute each and are worth doing first, because each one tests a fine point of a definition: that there is no smallest positive rational, the ban on a tail of nines, and the meaning of a negative exponent. The rules of the logarithm become automatic only with practice, and exercises 15 to 18, 20 and 21 supply it; exercise 18 is the place to notice that a change of base gives the factor $1/\lg 8 = 1/3$. The proofs of this chapter are best tested on the exercises that ask for them, so try exercise 7 (the integer laws), exercise 9 (rational exponents), exercise 13 (the bound that squeezes a real power) and exercise 8 (roots, built digit by digit) before reading the proofs above; exercise 8 asks for a proof different from the one given here. Exercise 11 is the one to do after Example C1.1.2.2.11, since it turns the remark about $1.999$ and $2.000$ into a count of digits. Exercise 22 shows why $\lg x$ is close to $\ln x + \log_{10} x$, and exercise 23 proves the rule for a product a second time, from the area under $1/u$. Exercise 27 is the error analysis given at the end of the algorithm, with separate bounds for rounding down and up; exercise 24 moves the squaring method to base $2$, and exercises 25, 26 and 28 lead further, to methods for logarithms and powers that use only shifts, additions and subtractions, in the line of Briggs described in the notes.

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

### Lean

The Lean file for this section proves the bounds of eq. (2), the laws of exponents for integer and for real exponents, the existence and uniqueness of positive roots, the rules of the logarithm, the bound of eq. (16) and the invariant of eq. (19), and it defines the loop of eq. (18). It works with the real numbers, powers and logarithms of Mathlib, which are built differently from those of this chapter, so each statement has to be read with that difference in mind.

Mathlib defines the real power of a positive base as $b^x = e^{x \ln b}$, not by the squeeze of eq. (7). Lean proves that this power lies between the two bounds of the squeeze and that the integer power agrees with the recursion of eq. (4), but it does not prove that only one number lies between all the bounds, so the definition of the book is not proved equivalent in full. Mathlib's logarithm to the base $b$ is the quotient $\ln x/\ln b$, and Lean proves that it inverts the power, without stating existence and uniqueness as separate facts. The rules for the logarithm of a product and of a power hold in Lean for every base $b$, which is more than the handbook's $b > 0$, $b \ne 1$ allows, because both sides are divided by the same number $\ln b$ and Mathlib takes a quotient by $0$ to be $0$. Mathlib's natural logarithm is defined at every real number, with the value $\ln|x|$ at a negative $x$ and the value $0$ at $0$, so each statement keeps the hypothesis $0 < x$ where it matters.

Three more statements are weaker than the text. For eq. (2), Lean has the two bounds with $\lfloor 10^k x \rfloor / 10^k$ and not the uniqueness of the expansion. For eq. (16), it gives the integer $m = \lfloor 10^k x \rfloor$ with the two bounds and does not say that $m$ is the only such integer. For eq. (17), it states the bound $0 \le \log_{10} x - s_k < 2^{-k}$ that eq. (19) yields, where $s_k$ is the sum of $n$ and the first $k$ bits, and it does not define the infinite expansion. The invariant of eq. (19) is stated twice, once from a start value $x_0$ in $[1, 10)$ and once in the form of the book with $x_0 = x/10^n$.

The loop of eq. (18) works on exact real numbers, so Lean cannot run it on an example such as the run for $x = 3$ above. The number systems and intervals, the expansion of eq. (1) with its uniqueness, and the two numerical facts of eqs. (8) and (10) are not stated in Lean at all. Exercises 1 to 4, 7 to 23, 29 and 30 have statements and solutions in the Lean repository, and the table gives the name of each solved theorem; exercises 5, 6 and 24 to 28 have none.

### Notes and history

The definition of $b^{p/q}$ as a root is due to Nicole Oresme (about 1360). John Wallis (1655) and Isaac Newton (1669) showed how to define $b^x$ for a real exponent by a sequence of rational exponents. Logarithms were first printed by John Napier in 1614, after he had worked out the natural logarithm, in a slightly changed form, around 1590. Henry Briggs published tables of base $10$ in 1624, and his method, a series of root extractions, is the ancestor of the shift-and-add method of exercise 1.2.2-25. F. Cajori traced the history of the logarithm and the exponential in seven papers in volume 20 (1913) of the American Mathematical Monthly. The symbol $\lg$ for the binary logarithm was suggested by E. M. Reingold.

Defining the real numbers by decimal expansions suits teaching. Modern analysis defines them by Dedekind cuts (1872) or by Cauchy sequences (G. Cantor, 1872), and proves that each real number has a decimal expansion with the uniqueness rule of this chapter. In a modern text the existence of the logarithm is shorter: $b^x$ is continuous and strictly increasing with range $(0, \infty)$, so it has an inverse. This chapter follows the digit method of the book because the same method is the algorithm of eq. 1.2.2(16) and eq. 1.2.2(18).

The squaring method of eq. 1.2.2(18) is a form of the old method of finding the digits of a logarithm by repeated squaring. Methods that use shifts and additions only, in the style of Briggs, are in exercises 1.2.2-25 and 28. Methods of the same kind compute the trigonometric functions: the CORDIC method of J. E. Volder (1959) and the pseudo-division of J. E. Meggitt (1962).
