---
title: Differences, falling powers and definite sums
sources: [GKP94, Knu97]
reads_with: [GKP94:2.6, GKP94:5.3]
requires: [P1, P2.1, P2.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Differences, falling powers and definite sums

### Statement

A sum of $n$ terms is usually harder to handle than the difference of two values, and the aim of finite calculus is to turn the first into the second. Calculus does this with the antiderivative; the discrete version needs an operator that plays the part of $d/dx$, and functions on which it acts as simply as $d/dx$ acts on $x^m$. Both are built here, and the fundamental theorem at the end shows that they do the job.

Throughout, a function is a map $f$ from a set $D$ of real or complex numbers to the complex numbers, where $D$ contains $x + 1$ for each $x \in D$. The main cases are $D = \mathbb{Z}$, $D = \mathbb{R}$, and $D$ equal to a coset $x_0 + \mathbb{Z}$.

**Definition P2.3.1 (difference and shift operators).** Let $f$ be a function. The *difference* of $f$ is the function $\Delta f$ with $\Delta f(x) = f(x+1) - f(x)$. The *shift* of $f$ is the function $E f$ with $E f(x) = f(x+1)$. Write $I$ for the identity operator, $I f = f$. Then $\Delta = E - I$. The powers of the operators are their iterates: $\Delta^0 f = f$, $\Delta^{n+1} f = \Delta(\Delta^n f)$, and $E^n f(x) = f(x+n)$ for $n \ge 0$.

Lean: Mathlib `fwdDiff h f`, with the notation `Δ_[h] f` and the value `f (n + h) - f n`; the operator of this section is `Δ_[1]`, and its iterate is `Δ_[1]^[n]`.

**Example P2.3.2.** The first test is the square. Let $f(x) = x^2$. Then $\Delta f(x) = (x+1)^2 - x^2 = 2x + 1$, $\Delta^2 f(x) = 2(x+1) + 1 - (2x+1) = 2$ and $\Delta^3 f = 0$. The derivative of $x^2$ is $2x$, not $2x + 1$, so the ordinary powers do not behave well under $\Delta$; the falling powers below repair this.

**Example P2.3.3.** The exponential is the second test. Let $c$ be a number and $f(x) = c^x$ on the integers. Then $\Delta f(x) = c^{x+1} - c^x = (c - 1) c^x$. For $c = 2$ this gives $\Delta 2^x = 2^x$, so $2^x$ plays the part that $e^x$ plays in calculus: it equals its own difference. For $c = 1$ the function is constant and its difference is $0$.

The rules below are used in every later proof: linearity, the commuting of $\Delta$ with the shift, and the converse of "a constant has difference zero".

**Proposition P2.3.4 (rules of the difference operator).** Let $f$ and $g$ be functions on $D$ and let $a$, $b$ be constants. Then:

1. $\Delta(af + bg) = a \Delta f + b \Delta g$, and the same holds for $E$.
2. $\Delta c = 0$ for a constant function $c$.
3. $\Delta E = E \Delta$, so $\Delta^m E^n = E^n \Delta^m$ for all $m, n \ge 0$.
4. If $D = \mathbb{Z}$ and $\Delta f = 0$, then $f$ is constant.

Lean: Mathlib `fwdDiff_add`, `fwdDiff_const_smul` and `fwdDiff_const` (proved in Mathlib).

*Proof.* Parts 1 to 3 are computations from the definition, and part 4 is an induction in both directions. For part 1, $\Delta(af + bg)(x) = af(x+1) + bg(x+1) - af(x) - bg(x) = a \Delta f(x) + b \Delta g(x)$. Part 2 is $c - c = 0$. For part 3, both $\Delta E f(x)$ and $E \Delta f(x)$ are equal to $f(x+2) - f(x+1)$. The general form follows by induction on $m + n$. For part 4, $\Delta f = 0$ says $f(x+1) = f(x)$ for every integer $x$. Induction upward from $0$ gives $f(n) = f(0)$ for $n \ge 0$, and induction downward gives $f(-n) = f(0)$ for $n \ge 0$. $\square$

Part 4 needs $D = \mathbb{Z}$. On $D = \mathbb{R}$ the function $\sin 2\pi x$ has difference $0$ and is not constant; a function with $\Delta f = 0$ on $\mathbb{R}$ is exactly a function of period $1$.

Example P2.3.2 shows what is wanted: polynomials of each degree whose differences are as clean as the derivatives of $x^m$. The products $x(x-1)(x-2)\cdots$ with descending factors do it, because shifting $x$ to $x+1$ changes only the two ends of such a product. The twin with ascending factors is useful as well.

**Definition P2.3.5 (falling and rising powers).** Let $x$ be a number and $m \ge 0$ an integer. The *falling power* $x^{\underline{m}}$ ("$x$ to the $m$ falling") and the *rising power* $x^{\overline{m}}$ ("$x$ to the $m$ rising") are the products

$$x^{\underline{m}} = \prod_{0 \le j < m} (x - j) = x(x-1)\cdots(x-m+1), \qquad x^{\overline{m}} = \prod_{0 \le j < m} (x + j) = x(x+1)\cdots(x+m-1).$$

For $m = 0$ each product is empty, so $x^{\underline{0}} = x^{\overline{0}} = 1$. These are equations 1.2.5(18) and 1.2.5(19) of TAOCP. Both are polynomials in $x$ of degree $m$ with leading coefficient $1$.

Lean: Mathlib `descPochhammer R m` and `ascPochhammer R m` (the polynomials), with `Nat.descFactorial n m` and `Nat.ascFactorial` on the natural numbers; `descPochhammer_eval_eq_descFactorial` links the two (proved in Mathlib).

**Example P2.3.6.** Let $x = 7$ and $m = 3$. Then $7^{\underline{3}} = 7 \cdot 6 \cdot 5 = 210$ and $7^{\overline{3}} = 7 \cdot 8 \cdot 9 = 504$. The number $7^{\underline{3}}$ counts the ordered lists of $3$ different objects chosen from $7$: there are $7$ choices for the first, $6$ for the second and $5$ for the third. For each $n \ge 0$ the definitions give $n^{\underline{n}} = n!$ and $1^{\overline{n}} = n!$.

**Example P2.3.7.** Expanded, the products are polynomials with integer coefficients: $x^{\underline{2}} = x^2 - x$, $x^{\underline{3}} = x^3 - 3x^2 + 2x$ and $x^{\overline{3}} = x^3 + 3x^2 + 2x$. Let $n$ and $m$ be integers with $0 \le n < m$. Then the product $n^{\underline{m}}$ contains the factor $n - n = 0$, so $n^{\underline{m}} = 0$; for example $3^{\underline{5}} = 3 \cdot 2 \cdot 1 \cdot 0 \cdot (-1) = 0$. A negative $x$ never meets a zero factor, so $(-3)^{\underline{2}} = (-3)(-4) = 12$.

Reversing the order of the factors, or changing the sign of $x$, turns one kind of power into the other; the proposition records this, with the formula in factorials for integers.

**Proposition P2.3.8 (falling and rising powers).** Let $x$ be a number and $m \ge 0$ an integer. Then

$$x^{\overline{m}} = (x + m - 1)^{\underline{m}} = (-1)^m (-x)^{\underline{m}}, \qquad x^{\underline{m}} = (x - m + 1)^{\overline{m}} = (-1)^m (-x)^{\overline{m}}.$$

If $x = n$ is an integer with $n \ge m$, then $n^{\underline{m}} = n!/(n-m)!$. If $x = n \ge 1$, then $n^{\overline{m}} = (n + m - 1)!/(n-1)!$.

Lean: Mathlib `descPochhammer_eval_eq_ascPochhammer` (the shift form), `ascPochhammer_eval_neg_eq_descPochhammer` (the sign form) and `Nat.descFactorial_eq_div` (the quotient of factorials); all proved in Mathlib.

*Proof.* The idea is to read the same list of factors in two ways. The factors of $x^{\overline{m}}$ are $x, x+1, \dots, x+m-1$. Read from the top they are $(x+m-1), (x+m-1) - 1, \dots, (x+m-1) - (m-1)$, which are the factors of $(x+m-1)^{\underline{m}}$. Also $x + j = (-1)(-x - j)$ for each $j$, so the product of the $m$ factors $x + j$ is $(-1)^m$ times the product of the factors $-x - j$, which is $(-x)^{\underline{m}}$. The second chain follows from the first: put $x - m + 1$ for $x$ in the first equation, and put $-x$ for $x$ in the second. For the factorials, $n! = n^{\underline{m}} \cdot (n-m)!$, since the first $m$ factors of $n(n-1)\cdots 1$ form $n^{\underline{m}}$ and the rest form $(n-m)!$. The formula for $n^{\overline{m}}$ follows from $n^{\overline{m}} = (n+m-1)^{\underline{m}}$. $\square$

The proposition is equation 1.2.5(20). The quotient $x!/(x-m)!$ in equation 1.2.5(21) uses the factorial of a noninteger, which is the gamma function: $x! = \Gamma(x+1)$, treated in P5. Integer exponents are all that this chapter needs, and for those the products above suffice.

The derivative rule for $x^m$ also holds for negative $m$, and sums such as $\sum 1/((k+1)(k+2))$ will need exponents below zero. The definition is not a free choice: it is the only one that keeps the law of exponents, as the remarks after Theorem P2.3.12 explain.

**Definition P2.3.9 (falling powers with negative exponents).** Let $m \ge 1$ be an integer and let $x$ be a number that is not one of $-1, -2, \dots, -m$. Then

$$x^{\underline{-m}} = \frac{1}{(x+1)(x+2)\cdots(x+m)}, \qquad x^{\overline{-m}} = \frac{1}{(x-1)(x-2)\cdots(x-m)},$$

where the second needs $x \notin \{1, \dots, m\}$.

Lean: not yet stated; Mathlib has `descPochhammer` only for exponents in $\mathbb{N}$.

**Example P2.3.10.** The first cases are $x^{\underline{-1}} = 1/(x+1)$ and $x^{\underline{-2}} = 1/((x+1)(x+2))$. For $x = 3$ these are $1/4$ and $1/20$. For $x = 0$ the definition gives $0^{\underline{-m}} = 1/m!$. So $0^{\underline{m}}$ is $1$ for $m = 0$ and $0$ for $m > 0$, but it is $1/m!$ for $m < 0$.

**Example P2.3.11.** Multiply $x^{\underline{3}} = x(x-1)(x-2)$ by $(x-3)^{\underline{-2}} = 1/((x-2)(x-1))$. The product is $x = x^{\underline{1}}$, and $1 = 3 + (-2)$. The next theorem proves this law in general. The plain rule $x^{\underline{m}} x^{\underline{n}} = x^{\underline{m+n}}$ fails: $x^{\underline{1}} x^{\underline{1}} = x^2$, but $x^{\underline{2}} = x^2 - x$. The second factor has to start where the first one stopped.

**Theorem P2.3.12 (law of exponents for falling powers).** For all integers $m$ and $n$,

$$x^{\underline{m+n}} = x^{\underline{m}} \, (x - m)^{\underline{n}},$$

for each number $x$ at which the three falling powers are defined.

Lean: Mathlib `descPochhammer_mul` gives the case $m, n \ge 0$ as an identity of polynomials (proved in Mathlib); the case of negative exponents is not yet stated.

*Proof.* The idea is to peel one factor at a time: a single step rule, valid for every integer exponent, lets an induction on $n$ run in both directions from $n = 0$. The step rule is $x^{\underline{k}} = (x - k + 1) \, x^{\underline{k-1}}$, and it holds for every integer $k$ as an identity of rational functions of $x$. For $k \ge 1$ it is the definition: the last factor of $x^{\underline{k}}$ is $x - k + 1$. For $k = 0$ it says $1 = (x+1) \cdot \frac{1}{x+1}$. For $k = -j$ with $j \ge 1$ it says $\frac{1}{(x+1)\cdots(x+j)} = (x + j + 1) \cdot \frac{1}{(x+1)\cdots(x+j+1)}$, which is true.

Now fix $m$ and use induction on $n$, upward and downward from $0$. For $n = 0$ the claim is $x^{\underline{m}} = x^{\underline{m}}$. Suppose the claim holds for $n$. The step rule for $x$ and $k = m + n + 1$, then the claim for $n$, then the step rule for $x - m$ and $k = n + 1$ give

$$x^{\underline{m+n+1}} = (x - m - n) \, x^{\underline{m+n}} = x^{\underline{m}} \cdot (x - m - n)(x - m)^{\underline{n}} = x^{\underline{m}} (x - m)^{\underline{n+1}}.$$

For the downward step, the same two step rules, read from right to left, give $x^{\underline{m+n-1}} = x^{\underline{m+n}}/(x - m - n + 1)$ and $(x-m)^{\underline{n-1}} = (x-m)^{\underline{n}}/(x - m - n + 1)$ as rational functions. Divide the claim for $n$ by $x - m - n + 1$ to get the claim for $n - 1$. So the law holds as an identity of rational functions. Two rational functions that are equal take equal values at each $x$ where both are defined, which proves the law for numbers. $\square$

With the law of exponents, the difference of a falling power takes one line.

**Theorem P2.3.13 (difference of a falling power).** For every integer $m$,

$$\Delta x^{\underline{m}} = m \, x^{\underline{m-1}},$$

at each $x$ where $x^{\underline{m}}$ and $(x+1)^{\underline{m}}$ are defined. In the same way $\Delta x^{\overline{m}} = m (x+1)^{\overline{m-1}}$ for $m \ge 1$.

Lean: for $m \ge 1$ the identity of polynomials follows from `descPochhammer_succ_eval` and `descPochhammer_mul`; the form for binomial coefficients is `fwdDiff_choose` (proved in Mathlib). The statement for all integers $m$ is not yet stated.

*Proof.* The values $x^{\underline{m}}$ and $(x+1)^{\underline{m}}$ share every factor except one at each end. To see this, apply the law of exponents twice, once with the split $m = 1 + (m-1)$ at the point $x + 1$ and once with the split $m = (m-1) + 1$ at the point $x$:

$$(x+1)^{\underline{m}} = (x+1) \, x^{\underline{m-1}}, \qquad x^{\underline{m}} = x^{\underline{m-1}} \, (x - m + 1).$$

Subtract: $\Delta x^{\underline{m}} = x^{\underline{m-1}} \bigl((x+1) - (x - m + 1)\bigr) = m \, x^{\underline{m-1}}$. For the rising power, $(x+1)^{\overline{m}}$ and $x^{\overline{m}}$ share the $m - 1$ factors $(x+1)\cdots(x+m-1)$, and the remaining factors are $x + m$ and $x$. So $\Delta x^{\overline{m}} = (x+1)^{\overline{m-1}} \bigl((x+m) - x\bigr) = m (x+1)^{\overline{m-1}}$. $\square$

The theorem is the discrete form of $\frac{d}{dx} x^m = m x^{m-1}$, and like it, it holds for negative $m$. For $m = -1$ it reads $\Delta \frac{1}{x+1} = \frac{1}{x+2} - \frac{1}{x+1} = \frac{-1}{(x+1)(x+2)} = -x^{\underline{-2}}$, which agrees.

Dividing the falling power by $m!$ gives an even simpler difference, and a function that counts subsets.

**Definition P2.3.14 (binomial coefficient).** For a number $x$ and an integer $m$, the binomial coefficient is $\binom{x}{m} = x^{\underline{m}}/m!$ when $m \ge 0$ and $\binom{x}{m} = 0$ when $m < 0$. This is the definition of TAOCP 1.2.6(3). Chapter 6 develops it.

Lean: `TAOCP.binom r k` in TAOCP/Notation (tamnd/taocp-lean main), for $r$ in a field and $k \in \mathbb{Z}$, with the bridge `TAOCP.binom_natCast` to Mathlib `Nat.choose`; Mathlib also has `Ring.choose` for a binomial ring.

**Example P2.3.15.** Two values show the two faces of the definition. The coefficient $\binom{7}{3} = 210/6 = 35$ counts the subsets of size $3$ of a set of $7$ elements: each subset gives $3! = 6$ ordered lists. For $x = 1/2$, $\binom{1/2}{2} = \frac{(1/2)(-1/2)}{2} = -\frac{1}{8}$, so the upper index need not be an integer.

**Example P2.3.16.** For $0 \le n < m$ the coefficient $\binom{n}{m}$ is $0$, since $n^{\underline{m}} = 0$. Also $\binom{x}{0} = 1$ and $\binom{x}{1} = x$ for every $x$, and $\binom{-1}{m} = (-1)(-2)\cdots(-m)/m! = (-1)^m$ for $m \ge 0$.

**Corollary P2.3.17 (difference of a binomial coefficient).** For every number $x$ and every integer $m$, $\Delta \binom{x}{m} = \binom{x}{m-1}$; that is, $\binom{x+1}{m} = \binom{x}{m} + \binom{x}{m-1}$.

Lean: Mathlib `fwdDiff_choose` and `Nat.choose_succ_succ'` for natural numbers, `Ring.choose_succ_succ` in a binomial ring (proved in Mathlib).

*Proof.* The case $m \ge 1$ is the previous theorem divided by $m!$. For $m \ge 1$, $\Delta \binom{x}{m} = m \, x^{\underline{m-1}}/m! = x^{\underline{m-1}}/(m-1)! = \binom{x}{m-1}$. For $m = 0$ both sides are $0$, since $\binom{x}{0} = 1$ is constant and $\binom{x}{-1} = 0$. For $m < 0$ both sides are $0$. $\square$

The corollary is the addition formula for binomial coefficients, Pascal's rule, here proved for every upper index $x$.

It remains to connect the difference to sums: a function whose difference is $f$ should measure the sums of $f$.

**Definition P2.3.18 (indefinite and definite sums).** Let $f$ be a function. A function $g$ is an *indefinite sum* of $f$ if $\Delta g = f$. For integers $a$ and $b$ and a function $f$ on $\mathbb{Z}$, the *definite sum* of $f$ from $a$ to $b$ is

$$\sum\nolimits_a^b f(x) \, \delta x = \begin{cases} \sum_{a \le k < b} f(k), & a \le b, \\ -\sum_{b \le k < a} f(k), & a > b. \end{cases}$$

The upper limit $b$ is not in the range of the sum when $a \le b$. This half-open form is the natural one, since the sum from $a$ to $b$ and the sum from $b$ to $c$ then join without overlap or gap.

Lean: Mathlib `Finset.sum` over `Finset.Ico a b`; Mathlib has no definite sum with the sign rule for $a > b$, and the handbook does not state one yet.

**Example P2.3.19.** The function $g(x) = x^{\underline{2}}/2 = x(x-1)/2$ satisfies $\Delta g(x) = x$, by the theorem with $m = 2$. So $g$ is an indefinite sum of $x$. The definite sum $\sum_0^n x \, \delta x = 0 + 1 + \cdots + (n-1)$ is $n(n-1)/2$, which the next theorem gives as $g(n) - g(0)$. For $n = 5$ this is $10 = 0 + 1 + 2 + 3 + 4$.

**Example P2.3.20.** The function $2^x$ is an indefinite sum of itself, so $\sum_0^n 2^x \, \delta x = 2^n - 2^0 = 2^n - 1$, the geometric sum of Chapter 2. The sign rule gives $\sum_3^1 f(x) \, \delta x = -(f(1) + f(2))$, so that $\sum_1^3 + \sum_3^1 = 0$, as for integrals.

**Theorem P2.3.21 (fundamental theorem of finite calculus).** Let $f$ and $g$ be functions on $\mathbb{Z}$.

1. If $\Delta g = f$, then $\sum_a^b f(x) \, \delta x = g(b) - g(a)$ for all integers $a$ and $b$.
2. The function $G(x) = \sum_0^x f(t) \, \delta t$ satisfies $\Delta G = f$, and each indefinite sum of $f$ is $G + C$ for a constant $C$.
3. For all integers $a$, $b$ and $c$, $\sum_a^b f(x) \, \delta x + \sum_b^c f(x) \, \delta x = \sum_a^c f(x) \, \delta x$.

Lean: Mathlib `Finset.sum_range_sub` gives part 1 for $a = 0 \le b$ (proved in Mathlib); `Finset.sum_Ico_sub` gives the form on `Finset.Ico a b` for $0 \le a \le b$.

*Proof.* Part 1 is the telescoping sum, and parts 2 and 3 follow once an indefinite sum is exhibited. For part 1 with $a \le b$, the sum $\sum_{a \le k < b} (g(k+1) - g(k))$ telescopes (Chapter 1): each $g(k)$ with $a < k < b$ appears once with each sign, and $g(b) - g(a)$ is left. For $a > b$, the definition and the case just proved give $-\sum_{b \le k < a} f(k) = -(g(a) - g(b)) = g(b) - g(a)$. Part 3 follows from part 1 for any indefinite sum $g$, but one has to exist, so part 2 is proved first, directly. Let $x \ge 0$. Then $G(x+1) - G(x) = \sum_{0 \le k < x+1} f(k) - \sum_{0 \le k < x} f(k) = f(x)$. Let $x < 0$. Then $G(x) = -\sum_{x \le k < 0} f(k)$ and $G(x+1) = -\sum_{x+1 \le k < 0} f(k)$, so again $G(x+1) - G(x) = f(x)$. If $\Delta g = f$ too, then $\Delta(g - G) = 0$, and $g - G$ is constant by the rules of the difference operator. Now part 3 is $(g(b) - g(a)) + (g(c) - g(b)) = g(c) - g(a)$ with $g = G$. $\square$

**Corollary P2.3.22 (sums of falling powers).** Let $a \le b$ be integers and let $m \ne -1$ be an integer. If $m < -1$, assume that $a \ge 0$. Then

$$\sum_{a \le k < b} k^{\underline{m}} = \frac{b^{\underline{m+1}} - a^{\underline{m+1}}}{m+1}.$$

In particular $\sum_{0 \le k < n} k^{\underline{m}} = n^{\underline{m+1}}/(m+1)$ for $m \ge 0$ and $n \ge 0$.

Lean: for $m \ge 0$ and natural numbers, the form with binomial coefficients is Mathlib `Nat.sum_Icc_choose`, and the case $m = 1$ is `Finset.sum_range_id_mul_two` (both proved in Mathlib). The case $m < 0$ is not yet stated.

*Proof.* The function $x^{\underline{m+1}}/(m+1)$ is an indefinite sum of $x^{\underline{m}}$, and the fundamental theorem does the rest. By the theorem on the difference of a falling power, $g(x) = x^{\underline{m+1}}/(m+1)$ satisfies $\Delta g(x) = x^{\underline{m}}$. For $m \ge 0$ this holds at every integer. For $m < -1$ the falling powers $x^{\underline{m}}$ and $x^{\underline{m+1}}$ are defined at every integer $x \ge 0$, and that is the range used when $a \ge 0$. $\square$

The case $m = -1$ is the exception, just as $\int x^{-1} \, dx$ is for integrals: the division by $m + 1$ breaks down, and Section 3.2 fills the gap with the harmonic numbers. The same idea applied to binomial coefficients gives the two sums over the upper index that TAOCP needs.

**Corollary P2.3.23 (sums over the upper index).** Let $r$ be a number and let $m, n \ge 0$ be integers. Then

$$\sum_{0 \le k \le n} \binom{k}{m} = \binom{n+1}{m+1}, \qquad \sum_{0 \le k \le n} \binom{r + k}{k} = \binom{r + n + 1}{n}.$$

These are equations 1.2.6(11) and 1.2.6(10).

Lean: Mathlib `Nat.sum_Icc_choose` (the first identity) and `Nat.sum_range_add_choose` (the second for a natural number $r$); both proved in Mathlib. The second for a real $r$ is not yet stated.

*Proof.* In each identity the work is to find an indefinite sum; Pascal's rule supplies it. The corollary on the difference of a binomial coefficient, with $m + 1$ in place of $m$, says that $\binom{x}{m+1}$ is an indefinite sum of $\binom{x}{m}$. The fundamental theorem gives $\sum_{0 \le k < n+1} \binom{k}{m} = \binom{n+1}{m+1} - \binom{0}{m+1} = \binom{n+1}{m+1}$. For the second identity let $g(k) = \binom{r + k}{k - 1}$. Then

$$\Delta g(k) = \binom{r + k + 1}{k} - \binom{r + k}{k - 1} = \binom{r + k}{k},$$

by Pascal's rule $\binom{y+1}{k} = \binom{y}{k} + \binom{y}{k-1}$ at $y = r + k$. The fundamental theorem gives $\sum_{0 \le k < n+1} \binom{r+k}{k} = g(n+1) - g(0) = \binom{r+n+1}{n} - \binom{r}{-1} = \binom{r+n+1}{n}$. $\square$

### Proof

Two facts carry every proof in the section. The first is the telescoping sum of Chapter 1, which is the fundamental theorem in disguise: a sum of differences is a difference. The second is the law of exponents for falling powers. Once that law holds for all integer exponents, the difference of $x^{\underline{m}}$ is one line, because $x^{\underline{m}}$ and $(x+1)^{\underline{m}}$ share the factor $x^{\underline{m-1}}$ and differ only in one end factor. In calculus the derivative of $x^m$ needs the binomial theorem or a limit; here no limit appears and the computation is exact.

The negative falling powers are not a free choice. If the law of exponents is to hold for all integers, then $x^{\underline{0}} = x^{\underline{-m}} (x + m)^{\underline{m}}$ forces $x^{\underline{-m}} = 1/(x+m)^{\underline{m}}$, which is the definition; Exercise 6 asks for this argument. The same remark explains the shift $x - m$ in the second factor of the law: the falling power $x^{\underline{m}}$ uses up the values $x, x-1, \dots, x-m+1$, so the next factor must start at $x - m$.

To sum $f$ over $a \le k < b$, then, write $f$ as a combination of functions with known indefinite sums and apply the fundamental theorem. The known ones so far are $x^{\underline{m}}$ for $m \ne -1$, $\binom{x}{m}$ and $c^x$ for $c \ne 1$. Section 3.2 adds products of such functions, and Section 3.3 writes any polynomial in falling powers.

### Examples

Each example recognizes the term as a falling power, a binomial coefficient or an exponential, and reads off the indefinite sum.

**Example P2.3.24.** Find $\sum_{0 \le k < n} k(k-1)(k-2)$. The term is $k^{\underline{3}}$, so the corollary on sums of falling powers gives $n^{\underline{4}}/4 = n(n-1)(n-2)(n-3)/4$. For $n = 5$ the terms are $0, 0, 0, 6, 24$, with sum $30$, and $5 \cdot 4 \cdot 3 \cdot 2/4 = 30$.

**Example P2.3.25.** Find $\sum_{0 \le k < n} \frac{1}{(k+1)(k+2)}$. The term is $k^{\underline{-2}}$, so $m = -2$ and $a = 0$, which satisfies the hypothesis of the corollary for negative $m$. The corollary gives

$$\sum_{0 \le k < n} k^{\underline{-2}} = \frac{n^{\underline{-1}} - 0^{\underline{-1}}}{-1} = 1 - \frac{1}{n+1} = \frac{n}{n+1}.$$

For $n = 3$ the sum is $\frac{1}{2} + \frac{1}{6} + \frac{1}{12} = \frac{3}{4}$, which agrees. As $n \to \infty$ the sum tends to $1$. In the same way $\sum_{k \ge 0} k^{\underline{-m}} = \frac{1}{(m-1) \cdot (m-1)!}$ for each $m \ge 2$ (Exercise 9).

**Example P2.3.26.** Find $\sum_{1 \le k \le n} k(k+1)$. The term is the rising power $k^{\overline{2}}$. By the proposition on falling and rising powers, $k^{\overline{2}} = (k+1)^{\underline{2}}$, so the sum is $\sum_{2 \le j \le n+1} j^{\underline{2}}$ with $j = k + 1$. The corollary gives $\frac{(n+2)^{\underline{3}} - 2^{\underline{3}}}{3} = \frac{(n+2)(n+1)n}{3}$, since $2^{\underline{3}} = 0$. For $n = 3$: $2 + 6 + 12 = 20 = 5 \cdot 4 \cdot 3/3$.

**Example P2.3.27.** The second identity of the last corollary needs the form $\binom{r+k}{k}$, so the coefficient is first rewritten by symmetry. Find $\sum_{0 \le k \le n} \binom{k+3}{3}$. Here $\binom{k+3}{3} = \binom{k+3}{k}$ for integers $k \ge 0$, so the second identity of the corollary on sums over the upper index with $r = 3$ gives $\binom{n+4}{n} = \binom{n+4}{4}$. For $n = 2$: $1 + 4 + 10 = 15 = \binom{6}{4}$. With $r = 1/2$ the same identity gives $\binom{1/2}{0} + \binom{3/2}{1} + \binom{5/2}{2} = \binom{7/2}{2}$, that is $1 + \frac{3}{2} + \frac{15}{8} = \frac{35}{8}$, which is true; the upper index need not be an integer.

**Example P2.3.28.** Let $c \ne 1$. Since $\Delta c^x = (c-1) c^x$, the function $c^x/(c - 1)$ is an indefinite sum of $c^x$, and $\sum_{a \le k < b} c^k = \frac{c^b - c^a}{c - 1}$. For $c = 3$, $a = 2$, $b = 5$: $9 + 27 + 81 = 117 = (243 - 9)/2$.

### Exercises

Exercises 1 and 2 drill the definitions, and Exercises 3, 7, 8 and 12 each ask for one sum by the recipe of the Examples. Exercises 4, 6 and 11 test the foundations: what $\Delta f = g$ determines, why the negative powers are defined as they are, and where part 4 of Proposition P2.3.4 fails on the real line. Exercises 5, 9 and 10 lead further, to a falling power at $1/2$, an infinite series and the backward difference.

1. [10] Compute $6^{\underline{4}}$, $6^{\overline{4}}$, $(-2)^{\underline{3}}$ and $4^{\underline{-2}}$.
2. [12] Write $1/x$ as a falling power of $x - 1$, and use the theorem on the difference of a falling power to find $\Delta(1/x)$. Check the result directly.
3. [M15] Let $c \ne 1$. Use finite calculus to find $\sum_{0 \le k < n} k^{\underline{0}} c^k$, and check the case $c = 3$, $n = 4$.
4. [M18] Find all functions $f: \mathbb{Z} \to \mathbb{C}$ with $\Delta f = f$, and all functions with $\Delta f = 2f$.
5. [M20] Show that $(1/2)^{\underline{m}} = (-1)^{m-1} \frac{(2m-2)!}{2^{2m-1} (m-1)!}$ for every integer $m \ge 1$.
6. [M15] Assume that a family of rational functions $p_m(x)$, one for each integer $m$, satisfies $p_m(x) = x^{\underline{m}}$ for $m \ge 0$ and the law $p_{m+n}(x) = p_m(x) p_n(x - m)$ for all integers $m$ and $n$. Show that $p_{-m}(x) = x^{\underline{-m}}$ for $m \ge 1$.
7. [M20] Find a closed form for $\sum_{0 \le k < n} k(k+1)(k+2)$ by writing the term as a falling power.
8. [M20] Find a closed form for $\sum_{1 \le k \le n} \frac{1}{k(k+1)(k+2)}$.
9. [HM20] Let $m \ge 2$. Show that $\sum_{k \ge 0} k^{\underline{-m}} = \frac{1}{(m-1)\,(m-1)!}$.
10. [M22] Let $\nabla f(x) = f(x) - f(x-1)$ be the backward difference. Show that $\nabla x^{\overline{m}} = m x^{\overline{m-1}}$ for $m \ge 1$, and deduce that $\sum_{1 \le k \le n} k^{\overline{m}} = \frac{n^{\overline{m+1}}}{m+1}$ for $m \ge 0$ and $n \ge 0$.
11. [M15] Let $g$ and $h$ be two functions on $\mathbb{R}$ with $\Delta g = \Delta h$. Show that $g - h$ has period $1$. Give $g$ and $h$ with $\Delta g = \Delta h = 2x + 1$ such that $g - h$ is not constant.
12. [M20] Let $r$ be a number and $n \ge 0$ an integer. Show that $\sum_{0 \le k \le n} (-1)^k \binom{r}{k} = (-1)^n \binom{r - 1}{n}$.

### Lean

Mathlib has the difference operator with a step $h$; this chapter uses $h = 1$. It proves linearity, the difference of a constant, the difference of a binomial coefficient on the natural numbers and the telescoping sum. Falling and rising powers are there as polynomials over any ring, with the law of exponents for nonnegative exponents and the link between the two kinds, and the two sums over the upper index are proved for natural numbers.

Mathlib has nothing with a negative exponent, since its falling powers are indexed by the natural numbers, and no definite sum with the sign rule for $a > b$. The project library tamnd/taocp-lean supplies the binomial coefficient of TAOCP 1.2.6(3) for an upper index in a field and an integer lower index, with a bridge to the Mathlib coefficient, but it states none of the theorems of this section, so the identities with a noninteger upper index have no Lean statement.

### Notes and history

The calculus of finite differences is as old as the calculus itself. Newton used differences for interpolation in the 1670s, and Brook Taylor wrote the first book on the subject, *Methodus Incrementorum*, in 1715. The systematic theory of the operators $\Delta$ and $E$, with the identity $E = I + \Delta$, comes from the nineteenth century British school of the calculus of operations; George Boole's *A Treatise on the Calculus of Finite Differences* (1860) is the classic account.

The notations $x^{\underline{m}}$ and $x^{\overline{m}}$ are fairly recent. TAOCP 1.2.5 traces them to Capelli and Toscano, and *Concrete Mathematics* made them standard in computer science. The extension to negative exponents and the notation $\sum_a^b f(x) \, \delta x$ follow GKP94, Section 2.6. The name "Pochhammer symbol" used in Mathlib comes from the symbol $(x)_m$ of the theory of hypergeometric functions, where it usually means the rising power.
