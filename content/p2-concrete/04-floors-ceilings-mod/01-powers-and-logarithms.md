---
title: Powers and logarithms
sources: [Knu97, GKP94]
reads_with: [GKP94:9.1]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## Powers and logarithms

### Statement

This section defines $b^x$ for a real number $b > 0$ and a real exponent $x$. It does so in three steps. Integer exponents need only the field operations. Rational exponents need roots, and roots need the completeness of the real numbers: each nonempty set of reals with an upper bound has a least upper bound. Real exponents need a limit. At each step the new definition agrees with the old one where both apply, and the laws of exponents stay true. The logarithm is the inverse function of $x \mapsto b^x$.

**Definition P2.4.1 (integer powers).** Let $b$ be a number and $n$ an integer. For $n \ge 0$ the power $b^n$ is $1$ when $n = 0$ and $b^{n-1} \cdot b$ when $n > 0$. For $n < 0$ and $b \ne 0$ the power is $b^n = 1/b^{-n}$. The number $b$ is the *base* and $n$ is the *exponent*. In particular $0^0 = 1$.

Lean: Mathlib `b ^ n` for `n : ℕ` (`Monoid.npow`, with `pow_zero` and `pow_succ`) and for `n : ℤ` (`zpow`, with `zpow_neg`) (proved in Mathlib).

**Example P2.4.2.** $2^{-3} = 1/2^3 = \frac{1}{8}$, $(-3)^3 = (-3)(-3)(-3) = -27$, and $\bigl(\frac{1}{2}\bigr)^{-4} = 1/\frac{1}{16} = 16$. A negative base with an integer exponent is no problem: the sign of $(-3)^n$ is $(-1)^n$.

**Example P2.4.3.** The value $0^0 = 1$ is a convention, and it is the convention that keeps formulas short. With it, a polynomial $\sum_{0 \le k \le n} a_k x^k$ has the value $a_0$ at $x = 0$, and the binomial theorem $(x + y)^n = \sum_k \binom{n}{k} x^k y^{n-k}$ holds also for $x = 0$. The power $0^n$ for $n < 0$ has no value.

**Theorem P2.4.4 (laws of exponents).** Let $b$ and $c$ be numbers and let $m$ and $n$ be integers. Then

$$b^{m+n} = b^m b^n, \qquad (b^m)^n = b^{mn}, \qquad (bc)^n = b^n c^n,$$

for all $b, c$ when $m, n \ge 0$, and for $b, c \ne 0$ when $m$ or $n$ is negative.

Lean: Mathlib `pow_add`, `pow_mul` and `mul_pow` for natural exponents, and `zpow_add₀`, `zpow_mul` and `mul_zpow` for integer exponents and a nonzero base (proved in Mathlib).

*Proof.* First let $m, n \ge 0$. The first law holds for $n = 0$, and $b^{m+n+1} = b^{m+n} b = b^m b^n b = b^m b^{n+1}$, so it holds for all $n$ by induction. The second law follows from the first by induction on $n$: $(b^m)^{n+1} = b^{mn} b^m = b^{mn + m}$. The third law uses the commutative law: $(bc)^{n+1} = b^n c^n bc = b^{n+1} c^{n+1}$. Now let $b, c \ne 0$. The definition gives $b^{-n} = 1/b^n$ for every integer $n$, also for $n < 0$. For the first law with $m \ge 0 > n$ and $m + n \ge 0$, the natural case gives $b^{m+n} b^{-n} = b^m$, so $b^{m+n} = b^m / b^{-n} = b^m b^n$. The other cases of signs reduce to the natural case in the same way, by moving the negative powers to the other side. The second and third laws for negative exponents follow from $1/(xy) = (1/x)(1/y)$. $\square$

**Definition P2.4.5 (rational powers).** Let $b > 0$ be real and let $r = p/q$ be rational with integers $p$ and $q \ge 1$. The power $b^{p/q}$ is the unique real $y > 0$ with $y^q = b^p$. In particular $b^{1/q}$ is the positive $q$th root of $b$.

Lean: Mathlib defines `b ^ x` for real `b` and `x` (`Real.rpow`); `Real.rpow_intCast` and `Real.rpow_natCast` show that it agrees with the integer power, and `Real.pow_rpow_inv_natCast` shows that $b^{1/q}$ is the $q$th root (proved in Mathlib).

**Example P2.4.6.** $8^{2/3} = 4$, because $4 > 0$ and $4^3 = 64 = 8^2$. Also $27^{-1/3} = \frac{1}{3}$, because $\bigl(\frac{1}{3}\bigr)^3 = \frac{1}{27} = 27^{-1}$. The fraction need not be in lowest terms: $8^{4/6}$ is the positive $y$ with $y^6 = 8^4 = 4096$, and this is again $4$.

**Example P2.4.7.** The definition needs $b > 0$. For $b = -8$ the fraction $\frac{1}{3}$ suggests the value $-2$, since $(-2)^3 = -8$. The fraction $\frac{2}{6}$ has the same value, and it asks for $y$ with $y^6 = (-8)^2 = 64$, which gives $y = 2$ for $y > 0$ or $y = -2$. No single choice gives a function of the rational number $r$ that keeps all the laws of exponents.

**Theorem P2.4.8 (laws of rational exponents).** The power $b^{p/q}$ is well defined: there is exactly one $y > 0$ with $y^q = b^p$, and $y$ depends only on the number $p/q$. For $b, c > 0$ and rational $r$ and $s$,

$$b^{r+s} = b^r b^s, \qquad (b^r)^s = b^{rs}, \qquad (bc)^r = b^r c^r.$$

For $b > 1$ and rational $r < s$, $b^r < b^s$.

Lean: special cases of `Real.rpow_add`, `Real.rpow_mul` and `Real.mul_rpow`; monotonicity is `Real.rpow_lt_rpow_left_iff` (proved in Mathlib).

*Proof.* For $y, z > 0$ and $q \ge 1$, $y < z$ implies $y^q < z^q$, by induction on $q$. So there is at most one $y > 0$ with $y^q = a$ for a given $a > 0$. For existence, let $S = \{y > 0 : y^q \le a\}$. The set contains $\min(1, a)$ and has the upper bound $\max(1, a)$, so it has a least upper bound $y_0 > 0$. If $y_0^q < a$, a number slightly larger than $y_0$ is still in $S$; if $y_0^q > a$, a number slightly smaller is still an upper bound. Both contradict the choice of $y_0$, so $y_0^q = a$. (The words "slightly larger" use the bound $(y + h)^q \le y^q + h \cdot q(y+1)^{q-1}$ for $0 < h \le 1$, which follows from the binomial theorem.) Now let $p/q = p'/q'$, so $pq' = p'q$. If $y^q = b^p$ and $z^{q'} = b^{p'}$, then $y^{qq'} = b^{pq'} = b^{p'q} = z^{qq'}$, so $y = z$. So the power depends only on the number $r$.

For the laws, write $r = p/q$ and $s = p'/q$ with one denominator. Then $(b^r b^s)^q = b^p b^{p'} = b^{p+p'}$ by the integer laws, so $b^r b^s$ is the positive $q$th root of $b^{p+p'}$, which is $b^{r+s}$. The other two laws follow in the same way: take the power with the exponent equal to the product of the denominators, and use the integer laws and the uniqueness of positive roots. For monotonicity, let $b > 1$. Then $b^{1/q} > 1$, since a positive $y \le 1$ has $y^q \le 1 < b$. So $b^{s-r} = (b^{1/q})^{p' - p} > 1$ when $p' > p$, and $b^s = b^r b^{s-r} > b^r$. $\square$

**Definition P2.4.9 (real powers).** Let $b > 1$ and let $x$ be real. The power $b^x$ is the least upper bound of the set $\{b^r : r \text{ rational}, r \le x\}$. For $b = 1$ let $1^x = 1$, and for $0 < b < 1$ let $b^x = (1/b)^{-x}$.

Lean: `Real.rpow`, with `Real.rpow_def_of_pos` ($b^x = e^{x \ln b}$ for $b > 0$, proved in Mathlib). Mathlib defines the power through the exponential function and not through a least upper bound. The two definitions agree, because both are continuous in $x$ and both agree with the rational power; this agreement is not yet stated in Lean.

**Example P2.4.10.** The set has an upper bound: if $n$ is an integer with $n \ge x$, then $b^r \le b^n$ for each rational $r \le x$. For rational $x$ the least upper bound is $b^x$ itself, by the monotonicity in the theorem above, so the new definition agrees with the old one. For $x = \sqrt{2}$, the rationals $1.414 < \sqrt{2} < 1.415$ give $2.66475 < 2^{\sqrt{2}} < 2.66660$, to five decimal places. The true value is $2.66514$.

**Example P2.4.11.** The rationals $1.58496$ and $1.58497$ give $2^{1.58496} = 2.999995$ and $2^{1.58497} = 3.000016$, to six decimal places. Since $x \mapsto 2^x$ is increasing, the real number $x$ with $2^x = 3$ lies between $1.58496$ and $1.58497$. This number is $\lg 3$, defined below.

**Theorem P2.4.12 (laws of real exponents).** Let $b, c > 0$ and let $x$ and $y$ be real. Then $b^{x+y} = b^x b^y$, $(b^x)^y = b^{xy}$ and $(bc)^x = b^x c^x$. For $b > 1$ the function $x \mapsto b^x$ is strictly increasing and continuous, it tends to $0$ as $x \to -\infty$ and to $\infty$ as $x \to \infty$, and so it is a bijection from $\mathbb{R}$ onto the positive reals.

Lean: `Real.rpow_add`, `Real.rpow_mul`, `Real.mul_rpow`, `Real.strictMono_rpow_of_base_gt_one` and `Real.continuous_const_rpow` (proved in Mathlib).

*Proof.* Let $b > 1$. The key fact is that $b^{1/n} \to 1$ as $n \to \infty$. Write $b^{1/n} = 1 + t_n$ with $t_n > 0$. Bernoulli's inequality $(1 + t)^n \ge 1 + nt$ for $t \ge 0$, which follows by induction on $n$, gives $b \ge 1 + n t_n$, so $0 < t_n \le (b - 1)/n$.

Let $x$ be real and let $r \le x \le s$ be rationals with $s - r \le 1/n$. Then $0 \le b^s - b^r = b^r (b^{s-r} - 1) \le b^s t_n$. So the least upper bound of the $b^r$ with $r \le x$ equals the greatest lower bound of the $b^s$ with $s \ge x$. The product law follows: for rationals $r \le x$ and $r' \le y$, $b^r b^{r'} = b^{r+r'} \le b^{x+y}$, so $b^x b^y \le b^{x+y}$; the same argument with rationals above $x$ and $y$ gives $b^x b^y \ge b^{x+y}$. For $x < y$, choose rationals $x < r < s < y$; then $b^x \le b^r < b^s \le b^y$. For continuity at $x$, $|b^{x+h} - b^x| = b^x |b^h - 1|$, and for $|h| \le 1/n$ this is at most $b^x \max(t_n, 1 - b^{-1/n}) \le b^x t_n$, which tends to $0$. For the limits, $b^n = (1 + (b-1))^n \ge 1 + n(b-1) \to \infty$, and $b^{-n} = 1/b^n \to 0$. The intermediate value theorem now shows that each $y > 0$ is a value $b^x$. The law $(b^x)^y = b^{xy}$ holds for rational $y$ by the rational laws and continuity in $x$; for real $y$ it follows by continuity in $y$. The law for $(bc)^x$ follows in the same way. The cases $b = 1$ and $b < 1$ reduce to $b > 1$ by the definition. $\square$

**Definition P2.4.13 (logarithm).** Let $b > 0$ with $b \ne 1$, and let $y > 0$. The *logarithm* of $y$ to the base $b$ is the unique real number $x = \log_b y$ with $b^x = y$.

Lean: `Real.logb b y`, defined as $\ln y / \ln b$; `Real.rpow_logb` states $b^{\log_b y} = y$ (proved in Mathlib).

**Example P2.4.14.** $\log_2 1024 = 10$, $\log_{10} 0.001 = -3$, and $\log_{1/2} 8 = -3$ because $\bigl(\frac{1}{2}\bigr)^{-3} = 8$. A logarithm is an exponent: the question "$\log_b y = ?$" is the question "to which power must $b$ be raised to give $y$?".

**Example P2.4.15.** From $2^{10} = 1024 > 10^3$ it follows that $10 \log_{10} 2 > 3$, so $\log_{10} 2 > 0.3$. In the same way $2^{13} = 8192 < 10^4$ gives $\log_{10} 2 < \frac{4}{13} = 0.3077$. To five places, $\log_{10} 2 = 0.30103$.

**Theorem P2.4.16 (laws of logarithms).** Let $b > 0$ with $b \ne 1$, let $x, y > 0$ and let $c$ be real. Then

$$\log_b (xy) = \log_b x + \log_b y, \qquad \log_b (x^c) = c \log_b x, \qquad \log_b 1 = 0, \qquad \log_b b = 1.$$

For $b > 1$ the function $\log_b$ is strictly increasing and continuous on the positive reals; for $0 < b < 1$ it is strictly decreasing.

Lean: `Real.logb_mul`, `Real.logb_rpow`, `Real.logb_self_eq_one`, `Real.logb_lt_logb_iff`, and for the natural logarithm `Real.log_mul`, `Real.log_rpow` and `Real.log_pow` (proved in Mathlib).

*Proof.* Let $u = \log_b x$ and $v = \log_b y$. Then $b^{u+v} = b^u b^v = xy$, so $\log_b(xy) = u + v$. Also $b^{cu} = (b^u)^c = x^c$, so $\log_b(x^c) = cu$. The values at $1$ and $b$ come from $b^0 = 1$ and $b^1 = b$. The inverse of a strictly increasing continuous bijection from $\mathbb{R}$ onto the positive reals is strictly increasing and continuous. For $b < 1$, $\log_b y = -\log_{1/b} y$. $\square$

**Definition P2.4.17 (binary and natural logarithms).** The *binary logarithm* is $\lg x = \log_2 x$. The number $e$ is $\sum_{k \ge 0} 1/k! = 2.71828\,18284\,59\ldots$, which is also the limit of $(1 + 1/n)^n$. The *natural logarithm* is $\ln x = \log_e x$. The *common logarithm* is $\log_{10} x$.

Lean: `Real.log` is the natural logarithm, and `Real.logb 2` is the binary logarithm; `Real.exp 1` is $e$, with the bounds `Real.exp_one_gt_d9` and `Real.exp_one_lt_d9` (proved in Mathlib).

**Example P2.4.18.** $\lg x$ counts the halvings: $\lg 1024 = 10$, and $\lg 10^6 = 19.93$, so a million can be halved $19$ times and stay at least $1$, and the $20$th halving takes it below $1$. Binary search in a sorted table of a million entries needs about $20$ comparisons for this reason.

**Example P2.4.19.** $\ln 2 = 0.69315$ and $\ln 10 = 2.30259$, to five places. The natural logarithm is the one with the simplest derivative, $\frac{d}{dx} \ln x = \frac{1}{x}$, and its value $\ln n$ is close to the harmonic number $H_n$ of Chapter 3.

**Theorem P2.4.20 (change of base).** Let $b, c > 0$ with $b, c \ne 1$, and let $x > 0$. Then

$$\log_c x = \frac{\log_b x}{\log_b c}.$$

In particular $\lg x = \ln x / \ln 2$, and $\log_b c \cdot \log_c b = 1$.

Lean: `Real.log_div_log` ($\ln x / \ln b = \log_b x$) (proved in Mathlib).

*Proof.* Let $u = \log_c x$ and $w = \log_b c$. Then $x = c^u = (b^w)^u = b^{wu}$, so $\log_b x = wu$, and $u = \log_b x / w$. Here $w \ne 0$ because $c \ne 1$. For the last claim take $x = b$. $\square$

**Theorem P2.4.21 (number of digits).** Let $b \ge 2$ and $n \ge 1$ be integers. The representation of $n$ in radix $b$ with a nonzero leading digit has exactly $d$ digits, where $d$ is the unique integer with $b^{d-1} \le n < b^d$. So $d = \lfloor \log_b n \rfloor + 1 = \lceil \log_b (n+1) \rceil$, where $\lfloor x \rfloor$ is the largest integer $\le x$ and $\lceil x \rceil$ is the smallest integer $\ge x$ (Section 4.2).

Lean: `Nat.length_digits` states `(b.digits n).length = Nat.log b n + 1` for $b > 1$ and $n \ne 0$; `Nat.log b n` is $\lfloor \log_b n \rfloor$, with `Nat.pow_log_le_self` and `Nat.lt_pow_succ_log_self`, and `Real.floor_logb_natCast` connects `Real.logb` to the integer logarithm (proved in Mathlib).

*Proof.* A number with the $d$ digits $a_{d-1} \ldots a_1 a_0$ in radix $b$ is $\sum_{0 \le j < d} a_j b^j$ with $0 \le a_j < b$. If $a_{d-1} \ge 1$, it is at least $b^{d-1}$. It is at most $\sum_{0 \le j < d} (b-1) b^j = b^d - 1 < b^d$. So $b^{d-1} \le n < b^d$, and there is only one such $d$ because the intervals $[b^{d-1}, b^d)$ are disjoint. Take logarithms: $d - 1 \le \log_b n < d$, which says $d - 1 = \lfloor \log_b n \rfloor$. For the ceiling, $n < b^d$ means $n + 1 \le b^d$, and $b^{d-1} \le n$ means $b^{d-1} < n + 1$. So $d - 1 < \log_b(n+1) \le d$, which says $d = \lceil \log_b(n+1) \rceil$. $\square$

### Proof

The proofs of this section follow the order of the definitions, and the order matters. Each law for real exponents is reduced to the law for rational exponents, which is reduced to the law for integer exponents, which is a matter of induction. Two facts about the real numbers do the work between the steps. Completeness gives the roots, and so the rational powers. The estimate $b^{1/n} - 1 \le (b-1)/n$, from Bernoulli's inequality, shows that the rational powers below $x$ and the rational powers above $x$ squeeze one number between them, and so gives the real powers with their continuity.

A shorter route, the one Mathlib takes, defines $\ln$ first as an integral or as the inverse of the exponential series, and then sets $b^x = e^{x \ln b}$. The laws of exponents then follow from the single law $e^{u+v} = e^u e^v$. The route of this section needs no series and no integrals, and it shows why $b^x$ for irrational $x$ is the number that a computer approximates when it uses rational exponents.

### Examples

**Example P2.4.22.** The binary digits of $\lg 3$ come from repeated squaring. Since $3 = 2 \cdot 1.5$, $\lg 3 = 1 + \lg 1.5$, and $\lg 1.5$ lies in $[0, 1)$. For a number $y$ in $[1, 2)$ write $\lg y = 0.c_1 c_2 c_3 \ldots$ in binary. Then $\lg(y^2) = 2 \lg y = c_1 . c_2 c_3 \ldots$, so $c_1 = 1$ exactly when $y^2 \ge 2$. In that case replace $y$ by $y^2/2$, whose binary logarithm is $0.c_2 c_3 \ldots$; otherwise replace $y$ by $y^2$. Start with $y = 1.5$:

| step | $y^2$ | bit | new $y$ |
|---|---|---|---|
| 1 | $2.2500$ | $1$ | $1.1250$ |
| 2 | $1.2656$ | $0$ | $1.2656$ |
| 3 | $1.6018$ | $0$ | $1.6018$ |
| 4 | $2.5658$ | $1$ | $1.2829$ |
| 5 | $1.6458$ | $0$ | $1.6458$ |
| 6 | $2.7087$ | $1$ | $1.3543$ |
| 7 | $1.8343$ | $0$ | $1.8343$ |
| 8 | $3.3645$ | $1$ | $1.6823$ |

So $\lg 1.5 = 0.10010101\ldots_2$, and the eight bits give $\frac{1}{2} + \frac{1}{16} + \frac{1}{64} + \frac{1}{256} = 0.58203$. The true value is $\lg 1.5 = 0.58496$, and the next bits $1, 1, 0, 0, \ldots$ close the gap. Each step costs one multiplication, and each step gives one bit. The rounding errors of the squarings grow, so a real program carries a few extra digits. This is the method of equations 1.2.2(16) to 1.2.2(19).

**Example P2.4.23.** The number $3^{100}$ has $\lfloor 100 \log_{10} 3 \rfloor + 1$ decimal digits. With $\log_{10} 3 = 0.4771213$, the product is $47.71213$, so $3^{100}$ has $48$ digits. Its leading digit comes from the fractional part: $3^{100} = 10^{47} \cdot 10^{0.71213}$ and $10^{0.71213} = 5.15$, so the leading digit is $5$. Indeed $3^{100} = 515377520732011331036461129765621272702107522001$.

**Example P2.4.24.** To solve $2^x = 1000$, take logarithms: $x = \lg 1000 = 3 / \log_{10} 2 = 9.96578$. So $2^9 = 512 < 1000 < 1024 = 2^{10}$, and $1000$ has $\lfloor 9.96578 \rfloor + 1 = 10$ binary digits: $1000 = 1111101000_2$. The constant $1/\log_{10} 2 = \lg 10 = 3.32193$ converts decimal digits to bits: a number with $k$ decimal digits has about $3.32 k$ bits.

**Example P2.4.25.** The change of base shows that all logarithms are proportional. For each $b > 1$, $\log_b n = \ln n / \ln b$. So a running time of $5 \lg n$ steps is the same as $7.213 \ln n$ steps, and statements about the growth of a logarithm, such as $\log_b n / n \to 0$, do not depend on the base. This is the reason that the base of a logarithm is often left out inside $O$-notation.

**Example P2.4.26.** The laws of exponents fail for a negative base with rational exponents, as the example after the definition of rational powers shows. They also fail for complex exponents with a careless choice of branch: the formula $(b^x)^y = b^{xy}$ with $b = e^{2\pi i}$, $x = 1$ and $y = \frac{1}{2}$ suggests $1 = 1^{1/2} = e^{\pi i} = -1$. Within this section all bases are positive and all exponents real, and no such trouble arises.

### Exercises

1. [10] Find $16^{3/4}$, $27^{-2/3}$, $\log_3 \frac{1}{81}$ and $\log_4 32$.

2. [12] Let $b > 0$, $b \ne 1$, $x > 0$ and let $k \ne 0$ be real. Prove that $\log_{b^k} x = \frac{1}{k} \log_b x$.

3. [M18] Prove that $\lg 3$ is irrational.

4. [M15] Which is larger, $2^{100}$ or $3^{63}$? Decide with the value $\lg 3 = 1.58496\ldots$, and check that the error in that value cannot change the answer.

5. [M20] How many decimal digits does $2^{1000}$ have, and what is its leading digit? Use $\log_{10} 2 = 0.30102\,99957$.

6. [M20] Let $n \ge 1$ have $d$ binary digits. Prove that $n^2$ has $2d - 1$ or $2d$ binary digits, and give an example of each case.

7. [M18] Use the method of repeated squaring of the first example in the Examples part to find the first four bits after the binary point of $\lg 5$.

8. [HM22] Prove that $n^{1/n} \to 1$ as $n \to \infty$. (Hint: write $n^{1/n} = 1 + t_n$ and use one term of the binomial theorem.)

9. [M12] From $\log_{10} 2 = 0.30103$ and $\log_{10} 3 = 0.47712$, find $\log_{10} 5$ and $\log_{10} 72$ to five places.

### Lean

Mathlib has all the results of this section, but it builds them in a different order. The integer powers are `Monoid.npow` and `zpow`, with the laws `pow_add`, `pow_mul`, `mul_pow`, `zpow_add₀`, `zpow_mul` and `mul_zpow`. The real power `Real.rpow` is defined by `Real.rpow_def_of_pos` as $e^{x \ln b}$ for $b > 0$; its laws are `Real.rpow_add`, `Real.rpow_mul` and `Real.mul_rpow`, and its agreement with the integer power is `Real.rpow_natCast` and `Real.rpow_intCast`. Bernoulli's inequality is `one_add_mul_le_pow`. The logarithm to the base $b$ is `Real.logb`, with `Real.rpow_logb`, `Real.logb_mul`, `Real.logb_rpow`, `Real.logb_self_eq_one` and the change of base `Real.log_div_log`. The number of digits is `Nat.length_digits`, in terms of the integer logarithm `Nat.log`, and `Real.floor_logb_natCast` relates $\lfloor \log_b r \rfloor$ to `Int.log`. All of these are proved in Mathlib.

The construction of $b^x$ as a least upper bound of rational powers (Definition P2.4.9, the counterpart of equations 1.2.2(7) and 1.2.2(8)) is not stated in Lean in that form. Its agreement with `Real.rpow` is a short exercise with `Real.continuous_const_rpow` and the density of the rationals.

### Notes and history

Napier published the first table of logarithms in 1614, and Briggs replaced Napier's awkward scale with the base $10$ a few years later. For three centuries the common logarithm was a tool of calculation: a product became a sum of two entries in a table. The method of repeated squaring in the first example is close to the methods of the table makers. The natural logarithm and the number $e$ took their modern form with Euler, who also gave $b^x$ its modern meaning as a function of a real variable.

In computer science the binary logarithm is the common one, because halving is the basic step of many algorithms. The short notation $\lg$ for $\log_2$ is the one of TAOCP, and this handbook keeps it. TAOCP 1.2.2 builds the real powers from the decimal expansion of the exponent; this section uses least upper bounds of rational powers, which give the same function. GKP94, Section 9.1, puts the logarithm in its place in the scale of growth: it grows more slowly than each power $n^\epsilon$ with $\epsilon > 0$.
