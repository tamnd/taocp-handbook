---
title: The mod operation
sources: [Knu97, GKP94]
reads_with: [GKP94:3.4]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The mod operation

### Statement

Divide an integer $x$ by a positive integer $y$ and a quotient and a remainder come out. Angles, clock times and memory addresses all reduce in this way, and they are not always integers or positive. The remedy is to define the remainder $x \bmod y$ for all real numbers $x$ and $y$, with no condition on the signs and a value also for $y = 0$. One formula does it, and the floor of Section 4.2 does all the work. The general form pays off in the distributive law $c(x \bmod y) = (cx) \bmod (cy)$, which moves freely between integers and reals.

**Definition P2.4.42 (mod).** Let $x$ and $y$ be real. If $y \ne 0$, then

$$x \bmod y = x - y \Bigl\lfloor \frac{x}{y} \Bigr\rfloor.$$

If $y = 0$, then $x \bmod 0 = x$. The number $\lfloor x/y \rfloor$ is the *quotient* and $x \bmod y$ is the *remainder*. The operation $\bmod$ binds like multiplication: $a + b \bmod c$ means $a + (b \bmod c)$.

Lean: `TAOCP.kmod x y`, defined as `x - y * ⌊x / y⌋` over a field with a `FloorRing`, in TAOCP/Notation (tamnd/taocp-lean main); `TAOCP.kmod_def` unfolds it, and `TAOCP.kmod_zero` states $x \bmod 0 = x$. Since Lean defines $x/0 = 0$, the one formula already gives the value for $y = 0$.

**Example P2.4.43.** The four sign combinations for integers show where the sign of the remainder comes from: $7 \bmod 3 = 7 - 3 \cdot 2 = 1$, $(-7) \bmod 3 = -7 - 3 \cdot (-3) = 2$, $7 \bmod (-3) = 7 - (-3)(-3) = -2$ and $(-7) \bmod (-3) = -7 - (-3) \cdot 2 = -1$. The remainder has the sign of the divisor $y$, not the sign of $x$.

**Example P2.4.44.** Nothing changes for reals: $5.5 \bmod 2 = 5.5 - 2 \cdot 2 = 1.5$, $2.25 \bmod 0.5 = 2.25 - 0.5 \cdot 4 = 0.25$ and $(-2.25) \bmod 0.5 = -2.25 - 0.5 \cdot (-5) = 0.25$. Also $\pi \bmod 1 = 0.14159\ldots$ and $x \bmod 0 = x$ for each $x$, for example $13 \bmod 0 = 13$.

**Theorem P2.4.45 (range of the remainder).** Let $x$ and $y \ne 0$ be real. Then $x - x \bmod y = y \lfloor x/y \rfloor$ is an integer multiple of $y$, and

$$0 \le x \bmod y < y \quad \text{if } y > 0, \qquad y < x \bmod y \le 0 \quad \text{if } y < 0.$$

In particular $x \bmod y = x$ when $0 \le x < y$, and $|x \bmod y| < |y|$.

Lean: `TAOCP.floor_mul_add_kmod` states $y \lfloor x/y \rfloor + x \bmod y = x$; for $y > 0$ the range is `Int.sub_floor_div_mul_nonneg` and `Int.sub_floor_div_mul_lt` (proved in Mathlib). The range for $y < 0$ is not yet stated for `TAOCP.kmod`.

*Proof.* Multiply the bracket for $x/y$ by $y$, and reverse the inequalities when $y$ is negative. The first claim is the definition. Let $q = \lfloor x/y \rfloor$, so $0 \le x/y - q < 1$. If $y > 0$, multiply by $y$: $0 \le x - qy < y$. If $y < 0$, multiplication by $y$ reverses the inequalities: $y < x - qy \le 0$. If $0 \le x < y$, then $\lfloor x/y \rfloor = 0$ and $x \bmod y = x$. $\square$

The range and the multiple of $y$ pin the remainder down, and this is the form to use in proofs.

**Theorem P2.4.46 (characterization of the remainder).** Let $y \ne 0$, and let $J_y$ be the interval $[0, y)$ if $y > 0$ and $(y, 0]$ if $y < 0$. For each real $x$ the remainder $x \bmod y$ is the unique $r \in J_y$ such that $x - r$ is an integer multiple of $y$. As a consequence, for real $x$, $x'$ and each integer $k$:

1. $(x + ky) \bmod y = x \bmod y$;
2. $(x \bmod y) \bmod y = x \bmod y$;
3. $x \bmod y = x' \bmod y$ if and only if $x - x'$ is an integer multiple of $y$;
4. $x \bmod y = 0$ if and only if $x/y$ is an integer.

Lean: for integers, `Int.emod_emod` and `Int.add_mul_emod_self_right` (proved in Lean core); for `TAOCP.kmod` these consequences are not yet stated.

*Proof.* Two points of $J_y$ cannot differ by a nonzero multiple of $y$, because $J_y$ is too short. By the theorem on the range, $r = x \bmod y$ has the two properties. Let $r, r' \in J_y$ with $x - r = ky$ and $x - r' = k'y$ for integers $k$ and $k'$. Then $r' - r = (k - k')y$. Both $r$ and $r'$ lie in an interval of length $|y|$ that is open at one end, so $|r' - r| < |y|$, and $|k - k'| < 1$. So $k = k'$ and $r = r'$. For part 1, $x \bmod y$ is in $J_y$ and $(x + ky) - x \bmod y$ is a multiple of $y$, so it is the remainder of $x + ky$. Part 2 is the case where $x$ is replaced by $x \bmod y$, which differs from $x$ by a multiple of $y$. For part 3, if $x - x' = ky$, part 1 gives the equality. Conversely, if the remainders are equal, then $x - x' = (x - x \bmod y) - (x' - x' \bmod y)$ is a difference of two multiples of $y$. Part 4 is part 3 with $x' = 0$. $\square$

The case $y = 1$ separates a number into its integer and fractional parts.

**Definition P2.4.47 (fractional part).** The *fractional part* of a real number $x$ is $x \bmod 1 = x - \lfloor x \rfloor$. It is often written $\{x\}$, when no confusion with a set is possible. So $x = \lfloor x \rfloor + x \bmod 1$ and $0 \le x \bmod 1 < 1$.

Lean: Mathlib `Int.fract x`, with `Int.self_sub_floor` ($x - \lfloor x \rfloor = $ `Int.fract x`), `Int.floor_add_fract`, `Int.fract_nonneg`, `Int.fract_lt_one` and `Int.fract_add_intCast` (proved in Mathlib).

**Example P2.4.48.** For a negative number the fractional part is not the digits after the point: $3.25 \bmod 1 = 0.25$, while $(-3.25) \bmod 1 = -3.25 - (-4) = 0.75$. For each $x$ that is not an integer, $x \bmod 1 + (-x) \bmod 1 = 1$.

**Example P2.4.49.** The fractional parts of $n\sqrt{2}$ for $n = 1, 2, 3, 4$ are $0.41421$, $0.82843$, $0.24264$ and $0.65685$, to five places. Since $\sqrt{2}$ is irrational, no two of the numbers $n\sqrt{2} \bmod 1$ are equal: from $n\sqrt{2} - m\sqrt{2} \in \mathbb{Z}$ with $n \ne m$ it would follow that $\sqrt{2}$ is rational. Such sequences return in uniform distribution and in hashing by multiplication.

Scaling respects the remainder, and here the convention $x \bmod 0 = x$ is needed.

**Theorem P2.4.50 (distributive law).** For all real $c$, $x$ and $y$,

$$c\,(x \bmod y) = (cx) \bmod (cy).$$

Lean: for integers and $c > 0$, `Int.mul_fmod_mul_of_pos` (proved in Lean core); for `TAOCP.kmod` the law is not yet stated.

*Proof.* The quotient $x/y$ is unchanged when both numbers are multiplied by $c \ne 0$, and the convention settles the degenerate cases. If $y = 0$, both sides are $cx$, since $x \bmod 0 = x$ and $(cx) \bmod 0 = cx$. If $c = 0$, both sides are $0$: the left side is $0$, and the right side is $0 \bmod 0 = 0$. If $c \ne 0$ and $y \ne 0$, then $cx/(cy) = x/y$, so $(cx) \bmod (cy) = cx - cy \lfloor x/y \rfloor = c(x - y\lfloor x/y \rfloor)$. $\square$

**Example P2.4.51.** The law turns a remainder of decimals into a remainder of integers. Take $c = 10$: $10(3.5 \bmod 1.5) = 35 \bmod 15 = 5$, so $3.5 \bmod 1.5 = 0.5$. With $c = -1$ the law gives $x \bmod (-y) = -\bigl((-x) \bmod y\bigr)$, so the remainders for a negative divisor follow from the remainders for a positive one: $7 \bmod (-3) = -\bigl((-7) \bmod 3\bigr) = -2$.

Programming languages differ on the remainder of negative integers, so it matters which operation agrees with the definition.

**Theorem P2.4.52 (integer remainders).** Let $a$ and $b$ be integers. Then $a \bmod b$ is an integer. If $b > 0$, then $\lfloor a/b \rfloor$ and $a \bmod b$ are the quotient and the remainder of the division of $a$ by $b$ with $0 \le a \bmod b < b$. For all $b$, including $b \le 0$, $a \bmod b$ equals the remainder of Lean's floor division `Int.fmod a b`.

Lean: `TAOCP.kmod_intCast_natCast` states that `kmod a d` is `a % d` (the remainder `Int.emod`) for a natural number $d$; `Int.fmod_def` states `a.fmod b = a - b * a.fdiv b`, `Int.fmod_zero` gives the value for $b = 0$, and `Int.fmod_eq_emod_of_nonneg` and `Int.emod_def` relate the two remainders for $b \ge 0$ (proved in Lean core and in TAOCP/Notation). A bridge from `TAOCP.kmod` to `Int.fmod` for negative divisors is not yet stated.

*Proof.* The quotient $\lfloor a/b \rfloor$ is an integer, so $a - b\lfloor a/b \rfloor$ is an integer. For $b > 0$ this is the theorem on integer quotients of Section 4.2. Lean's `Int.fdiv a b` is defined as the floor of $a/b$ for $b \ne 0$ and as $0$ for $b = 0$, and `Int.fmod a b` is $a - b \cdot$ `Int.fdiv a b`, which is the definition of this section in both cases. $\square$

**Example P2.4.53.** Programming languages differ for negative operands. For the pairs $(a, b) = (7, 3), (-7, 3), (7, -3), (-7, -3)$, the operation of this section gives the remainders $1, 2, -2, -1$. Lean's `Int.emod` (the operator `%` on `Int`, also used by Mathlib) gives $1, 2, 1, 2$: its remainder is never negative. The truncating remainder `Int.tmod`, which is the `%` of C and Java, gives $1, -1, 1, -1$: its remainder has the sign of $a$. All three agree when $a \ge 0$ and $b > 0$.

Sums and nested remainders reduce to the characterization, since each step changes a number by a multiple of $z$.

**Proposition P2.4.54 (sums and nested remainders).** Let $x$, $x'$ and $z$ be real.

1. $(x + x') \bmod z = \bigl(x \bmod z + x' \bmod z\bigr) \bmod z$.
2. For each nonzero integer $m$, $(x \bmod mz) \bmod z = x \bmod z$.

Lean: for integers, `Int.add_emod`, `Int.emod_emod_of_dvd` and `Int.fmod_fmod_of_dvd` (proved in Lean core).

*Proof.* Both parts check that two numbers differ by a multiple of $z$ and then invoke part 3 of the characterization. If $z = 0$, both parts say $x + x' = x + x'$ and $x = x$. Let $z \ne 0$. For part 1, $x - x \bmod z$ and $x' - x' \bmod z$ are integer multiples of $z$, so the two numbers $x + x'$ and $x \bmod z + x' \bmod z$ differ by a multiple of $z$. Part 3 of the characterization gives equal remainders. For part 2, $x - x \bmod mz$ is an integer multiple of $mz$, so it is an integer multiple of $z$; part 3 of the characterization again gives the claim. $\square$

### Proof

The definition of $x \bmod y$ is one line, and each law of this section follows from the bracket $0 \le x/y - \lfloor x/y \rfloor < 1$ of Section 4.2. The theorem on the range multiplies the bracket by $y$; the characterization adds uniqueness; the distributive law notes that the quotient $x/y$ does not change when both numbers are multiplied by $c$. The value $x \bmod 0 = x$ is the one that keeps the distributive law true for $c = 0$ and for $y = 0$, and it agrees with Lean's convention $x/0 = 0$.

A remainder is determined by two facts: the difference $x - r$ is a multiple of $y$, and $r$ lies in the half open interval $J_y$. Each law about sums, products or nested remainders checks the first fact and reads off the second.

### Examples

**Example P2.4.55.** A clock shows the hour $h \bmod 12$, and $t$ hours after the hour $h$ it shows $(h + t) \bmod 12$; with $12 \bmod 12 = 0$, the clock face shows $0$ in the place of $12$. The days of the week work in the same way: since $100 \bmod 7 = 2$, the day $100$ days after a Monday is a Wednesday. Part 1 of the proposition on sums says that the clock can add the hours in any order and reduce at any time.

**Example P2.4.56.** An angle $\theta$ in radians reduces to the interval $[0, 2\pi)$ as $\theta \bmod 2\pi$. For $\theta = 10$, $\lfloor 10/2\pi \rfloor = 1$ and $10 \bmod 2\pi = 10 - 2\pi = 3.71681$. A program that computes $\sin \theta$ for large $\theta$ makes this reduction first, and the rounding error of $2\pi$ times the quotient limits its accuracy.

**Example P2.4.57.** A memory address $a$ must often be a multiple of $8$. The smallest multiple of $8$ that is at least $a$ is $8\lceil a/8 \rceil$, and the gap to it is $(-a) \bmod 8$, by Exercise 9. For $a = 1234567$, $a \bmod 8 = 7$, so $(-a) \bmod 8 = 1$, and the aligned address is $1234568$.

**Example P2.4.58.** The algorithm of Euclid replaces the pair $(m, n)$ by $(n, m \bmod n)$ until the second number is $0$. For $(544, 119)$ the remainders are $544 \bmod 119 = 68$, $119 \bmod 68 = 51$, $68 \bmod 51 = 17$ and $51 \bmod 17 = 0$, so the last nonzero number is $17$. Chapter 5 proves that it is the greatest common divisor, and Exercise 7 shows that the remainders shrink fast.

### Exercises

Exercises 1 and 2 are drills with the signs of the operands, and Exercises 6 and 10 use the distributive law to avoid a computation. Exercises 3, 4 and 9 relate $x \bmod y$ to $(-x) \bmod y$, to the fractional part and to the ceiling. Exercise 5 asks for a proof for integers and a counterexample for reals, Exercise 7 is the estimate behind Euclid's algorithm, and Exercise 8 introduces the sawtooth function.

1. [05] Find $13 \bmod 5$, $(-13) \bmod 5$, $13 \bmod (-5)$, $(-13) \bmod (-5)$ and $13 \bmod 0$.

2. [08] Find $7.5 \bmod 2$, $(-7.5) \bmod 2$ and $7.5 \bmod (-2)$.

3. [M12] Let $y \ne 0$. Prove that $x \bmod y + (-x) \bmod y$ is $0$ when $x/y$ is an integer and $y$ otherwise.

4. [08] Prove that $x \bmod y = y\,(x/y \bmod 1)$ for all real $x$ and $y \ne 0$.

5. [M15] Prove that $(ab) \bmod n = \bigl((a \bmod n)(b \bmod n)\bigr) \bmod n$ for all integers $a$, $b$ and $n$. Show by an example that the rule fails for some real $a$ and $b$ with $n = 1$.

6. [10] Use the distributive law to find $3.7 \bmod 0.4$.

7. [M15] Let $0 < y \le x$. Prove that $x \bmod y < x/2$.

8. [M12] The *sawtooth function* is $((x)) = x \bmod 1 - \frac{1}{2}$ when $x$ is not an integer, and $((x)) = 0$ when $x$ is an integer. Prove that $((-x)) = -((x))$ and $((x + 1)) = ((x))$ for each real $x$.

9. [M10] Let $y > 0$. Prove that $y \lceil x/y \rceil - x = (-x) \bmod y$ for each real $x$.

10. [M10] Prove that $x \bmod (-y) = -\bigl((-x) \bmod y\bigr)$ for all real $x$ and $y$.

### Lean

TAOCP/Notation defines the operation of this section in a field with a linear order and a floor function, exactly by the formula of the definition. It proves that the operation unfolds to that formula, that $x \bmod 0 = x$, that $y \lfloor x/y \rfloor + x \bmod y = x$, and that for a natural divisor it agrees with the integer remainder `Int.emod`. The fractional part is Mathlib's, with the lemmas that $x = \lfloor x \rfloor + \{x\}$ and $0 \le \{x\} < 1$ and its behaviour under adding an integer.

Lean core has two remainders on the integers, and only one of them is $a \bmod b$. The remainder written `%` is never negative, so it differs from $a \bmod b$ when $b < 0$. The remainder of floor division, `Int.fmod`, is $a \bmod b$ for all integers $a$ and $b$, and agrees with `%` when $b \ge 0$. The range of the remainder for $y < 0$, the characterization and the distributive law are not yet stated for the operation of TAOCP/Notation, only for the integer remainders of the library.

### Notes and history

Gauss introduced congruences in 1801, and the remainder of a division is as old as arithmetic. The binary operation $x \bmod y$ for all real arguments is younger. TAOCP 1.2.4 defines it by the formula of this section, with the convention $x \bmod 0 = x$, and points out the distributive law; GKP94, Section 3.4, studies the operation further. The sign conventions of programming languages were settled one language at a time. Most hardware divides with truncation, so C and Java give the remainder the sign of the dividend, while Python, Haskell (`mod`) and Lean's `Int.fmod` follow the floor and the sign of the divisor, as this section does.
