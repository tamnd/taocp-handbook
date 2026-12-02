---
title: Floors and ceilings
sources: [Knu97, GKP94]
reads_with: [GKP94:3.1, GKP94:3.2]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Floors and ceilings

### Statement

A count of steps is an integer, but its formula often is not: halving $n$ items leaves $n/2$, a whole number only when $n$ is even. The floor and the ceiling round a real number down or up to an integer. Both exist because the real numbers are Archimedean: for each real $x$ there are integers below $x$ and integers above $x$, and a nonempty set of integers with an upper bound has a largest element. All the laws of this section follow from one pair of inequalities, the bracket $\lfloor x \rfloor \le x < \lfloor x \rfloor + 1$. The art is to turn each claim about floors into a claim about inequalities between an integer and a real number, where the floor goes away.

**Definition P2.4.27 (floor and ceiling).** Let $x$ be real. The *floor* $\lfloor x \rfloor$ is the largest integer that is at most $x$. The *ceiling* $\lceil x \rceil$ is the smallest integer that is at least $x$.

Lean: Mathlib `Int.floor` and `Int.ceil`, written `⌊x⌋` and `⌈x⌉`, in each `FloorRing`, in particular for `ℝ` and `ℚ` (proved in Mathlib). TAOCP/Notation (tamnd/taocp-lean main) uses these Mathlib functions for $\lfloor x \rfloor$ and $\lceil x \rceil$.

**Example P2.4.28.** For positive numbers the floor drops the digits after the point, $\lfloor 3.7 \rfloor = 3$, and the ceiling rounds up, $\lceil 3.2 \rceil = 4$. For negative numbers the floor is not "drop the digits after the point": $\lfloor -3.7 \rfloor = -4$, because $-4 \le -3.7 < -3$, and $\lceil -3.2 \rceil = -3$. For an integer both are the number itself: $\lfloor 5 \rfloor = \lceil 5 \rceil = 5$.

**Example P2.4.29.** Since $2^9 = 512 < 1000 < 1024 = 2^{10}$, $\lg 1000$ lies between $9$ and $10$, so $\lfloor \lg 1000 \rfloor = 9$ and $\lceil \lg 1000 \rceil = 10$. Likewise $\lfloor \pi \rfloor = 3$, $\lceil \sqrt{2} \rceil = 2$ and $\lfloor -\sqrt{2} \rfloor = -2$.

**Theorem P2.4.30 (basic laws).** Let $x$ and $y$ be real and let $n$ be an integer.

1. $\lfloor x \rfloor = n$ if and only if $n \le x < n + 1$, if and only if $x - 1 < n \le x$. Also $\lceil x \rceil = n$ if and only if $n - 1 < x \le n$, if and only if $x \le n < x + 1$.
2. $x - 1 < \lfloor x \rfloor \le x \le \lceil x \rceil < x + 1$.
3. $n \le x \iff n \le \lfloor x \rfloor$; $\; x < n \iff \lfloor x \rfloor < n$; $\; x \le n \iff \lceil x \rceil \le n$; $\; n < x \iff n < \lceil x \rceil$.
4. $\lfloor x + n \rfloor = \lfloor x \rfloor + n$ and $\lceil x + n \rceil = \lceil x \rceil + n$.
5. $\lfloor -x \rfloor = -\lceil x \rceil$ and $\lceil -x \rceil = -\lfloor x \rfloor$.
6. $\lceil x \rceil - \lfloor x \rfloor = [x \notin \mathbb{Z}]$.
7. If $x \le y$, then $\lfloor x \rfloor \le \lfloor y \rfloor$ and $\lceil x \rceil \le \lceil y \rceil$.

Lean: `Int.floor_eq_iff`, `Int.ceil_eq_iff`, `Int.floor_le`, `Int.lt_floor_add_one`, `Int.le_ceil`, `Int.ceil_lt_add_one`, `Int.le_floor`, `Int.floor_lt`, `Int.ceil_le`, `Int.lt_ceil`, `Int.floor_add_intCast`, `Int.ceil_add_intCast`, `Int.floor_neg`, `Int.ceil_neg`, `Int.floor_mono`, `Int.floor_le_ceil` and `Int.ceil_le_floor_add_one` (proved in Mathlib).

*Proof.* Every part comes from part 1, the bracket $n \le x < n + 1$. Part 1 restates the definition: $n = \lfloor x \rfloor$ means $n \le x$ and $n + 1 > x$, since $n + 1$ is the next integer. The second form moves $1$ to the other side. The ceiling is the mirror case. Part 2 collects the inequalities of part 1. For part 3, if $n \le x$ then $n$ is one of the integers at most $x$, so $n \le \lfloor x \rfloor$; conversely $n \le \lfloor x \rfloor \le x$. The second claim of part 3 is the negation of the first, and the other two are the mirror images. For part 4, $\lfloor x \rfloor + n$ is an integer with $\lfloor x \rfloor + n \le x + n < \lfloor x \rfloor + n + 1$, so it is $\lfloor x + n \rfloor$ by part 1. For part 5, $\lceil x \rceil - 1 < x \le \lceil x \rceil$ gives $-\lceil x \rceil \le -x < -\lceil x \rceil + 1$, so $\lfloor -x \rfloor = -\lceil x \rceil$; replace $x$ by $-x$ for the second law. For part 6, if $x$ is an integer both sides are $0$. If not, $\lfloor x \rfloor < x < \lfloor x \rfloor + 1$, so $\lceil x \rceil = \lfloor x \rfloor + 1$ by part 1. For part 7, $\lfloor x \rfloor \le x \le y$, so $\lfloor x \rfloor \le \lfloor y \rfloor$ by part 3. $\square$

Part 4 lets an integer pass through a floor. The next theorem says when a function applied after a floor can be moved inside it, which gives the laws for quotients and roots.

**Theorem P2.4.31 (continuous increasing functions).** Let $f$ be a continuous and strictly increasing function on an interval $I$ of real numbers. Suppose that $f(y)$ is an integer only when $y$ is an integer. Then for each $x \in I$ with $\lfloor x \rfloor \in I$,

$$\lfloor f(x) \rfloor = \lfloor f(\lfloor x \rfloor) \rfloor,$$

and for each $x \in I$ with $\lceil x \rceil \in I$, $\lceil f(x) \rceil = \lceil f(\lceil x \rceil) \rceil$.

Lean: not yet stated in Lean in this general form; special cases are `Int.floor_div_natCast` and `Real.floor_real_sqrt_eq_nat_sqrt` (proved in Mathlib).

*Proof.* Rounding $x$ down lowers $\lfloor f(x) \rfloor$ only if $f$ crosses an integer between $\lfloor x \rfloor$ and $x$, and the hypothesis forbids this, because $f$ takes integer values only at integers and none lies in that interval. If $x$ is an integer there is nothing to prove. Otherwise $\lfloor x \rfloor < x$, so $f(\lfloor x \rfloor) < f(x)$, and part 7 of the basic laws gives $\lfloor f(\lfloor x \rfloor) \rfloor \le \lfloor f(x) \rfloor$. Suppose the inequality is strict, and let $m = \lfloor f(x) \rfloor$. Then $m \le f(x)$, and $m > \lfloor f(\lfloor x \rfloor) \rfloor$ gives $m > f(\lfloor x \rfloor)$ by part 3. By the intermediate value theorem there is $y$ with $\lfloor x \rfloor < y \le x$ and $f(y) = m$. By the assumption, $y$ is an integer. But there is no integer in the interval $(\lfloor x \rfloor, x]$, since the next integer after $\lfloor x \rfloor$ is larger than $x$. This contradiction proves the law for floors. The law for ceilings has the mirror proof. $\square$

**Example P2.4.32.** The hypothesis on integer values cannot be left out. Let $f(x) = 2x$ and $x = \frac{1}{2}$. Then $\lfloor f(x) \rfloor = 1$ but $\lfloor f(\lfloor x \rfloor) \rfloor = \lfloor 0 \rfloor = 0$. The function takes the integer value $1$ at the point $\frac{1}{2}$, which is not an integer.

Taking $f(t) = (t + m)/n$ drops an inner floor from a quotient.

**Corollary P2.4.33 (nested floors).** Let $x$ be real, let $m$ be an integer and let $n$ be a positive integer. Then

$$\Bigl\lfloor \frac{x + m}{n} \Bigr\rfloor = \Bigl\lfloor \frac{\lfloor x \rfloor + m}{n} \Bigr\rfloor, \qquad \Bigl\lceil \frac{x + m}{n} \Bigr\rceil = \Bigl\lceil \frac{\lceil x \rceil + m}{n} \Bigr\rceil.$$

In particular $\lfloor \lfloor y \rfloor / n \rfloor = \lfloor y / n \rfloor$ for each real $y$, and so $\lfloor \lfloor x/a \rfloor / b \rfloor = \lfloor x/(ab) \rfloor$ for each real $a > 0$ and each positive integer $b$.

Lean: `Int.floor_div_natCast` states $\lfloor y/n \rfloor = \lfloor y \rfloor / n$, where the division on the right is the integer division `Int.ediv` (proved in Mathlib).

*Proof.* The function $f(t) = (t + m)/n$ is continuous and strictly increasing on $\mathbb{R}$. If $f(t) = k$ is an integer, then $t = kn - m$ is an integer. The theorem applies on $I = \mathbb{R}$. For the last claim take $y = x/a$ and $n = b$. $\square$

For integers the floor of a quotient is the quotient of division with remainder, as the next theorem shows.

**Theorem P2.4.34 (integer quotients).** Let $n$ be an integer and $m$ a positive integer. Then $q = \lfloor n/m \rfloor$ is the unique integer with $n = qm + r$ and $0 \le r < m$. Also

$$\Bigl\lceil \frac{n}{m} \Bigr\rceil = \Bigl\lfloor \frac{n + m - 1}{m} \Bigr\rfloor = \Bigl\lfloor \frac{n - 1}{m} \Bigr\rfloor + 1.$$

Lean: `Rat.floor_intCast_div_natCast` states $\lfloor n/m \rfloor = n / m$ with the integer division on the right; `Int.sub_floor_div_mul_nonneg` and `Int.sub_floor_div_mul_lt` give $0 \le r < m$ (proved in Mathlib).

*Proof.* The first claim is the bracket multiplied by $m$, and the ceiling formulas follow by comparing integer upper bounds. Let $q = \lfloor n/m \rfloor$ and $r = n - qm$. The bracket $q \le n/m < q + 1$, multiplied by $m > 0$, gives $qm \le n < qm + m$, that is $0 \le r < m$. If also $n = q'm + r'$ with $0 \le r' < m$, then $q' \le n/m < q' + 1$, so $q' = \lfloor n/m \rfloor = q$ by part 1 of the basic laws. For the ceiling, let $k$ be an integer. Then $\lceil n/m \rceil \le k$ holds if and only if $n \le km$, by part 3. For integers this is the same as $n < km + 1$, which is the same as $n + m - 1 < (k+1)m$, that is $(n + m - 1)/m < k + 1$. By part 3 this holds if and only if $\lfloor (n + m - 1)/m \rfloor \le k$. Integers with the same integer upper bounds are equal. The last form is part 4 of the basic laws: $\lfloor (n + m - 1)/m \rfloor = \lfloor (n - 1)/m + 1 \rfloor$. $\square$

Roots behave like quotients: $t \mapsto t^{1/k}$ is increasing and takes integer values only at integers.

**Theorem P2.4.35 (floors of roots).** Let $k \ge 1$ be an integer.

1. For each integer $n \ge 0$, $\lfloor n^{1/k} \rfloor$ is the unique integer $a \ge 0$ with $a^k \le n < (a+1)^k$.
2. For each real $x \ge 0$, $\lfloor \lfloor x \rfloor^{1/k} \rfloor = \lfloor x^{1/k} \rfloor$ and $\lceil \lceil x \rceil^{1/k} \rceil = \lceil x^{1/k} \rceil$.

Lean: for $k = 2$, `Real.floor_real_sqrt_eq_nat_sqrt` states $\lfloor \sqrt{n} \rfloor = $ `Nat.sqrt n`, and `Nat.sqrt_le'` and `Nat.lt_succ_sqrt'` give $a^2 \le n < (a+1)^2$ for $a = $ `Nat.sqrt n` (proved in Mathlib).

*Proof.* Part 1 is the bracket raised to the $k$th power, and part 2 is the theorem on continuous increasing functions. For part 1, let $a = \lfloor n^{1/k} \rfloor$. Then $a \le n^{1/k} < a + 1$, and the $k$th power is increasing on the nonnegative reals, so $a^k \le n < (a+1)^k$. Conversely, an integer $a \ge 0$ with $a^k \le n < (a+1)^k$ satisfies $a \le n^{1/k} < a + 1$, so it is the floor. For part 2, apply the theorem on continuous increasing functions to $f(t) = t^{1/k}$ on $I = [0, \infty)$. If $f(t) = j$ is an integer, then $t = j^k$ is an integer. $\square$

The number of integers in an interval is a difference of two floors or ceilings, which is how floors enter the analysis of loops and of divisibility.

**Theorem P2.4.36 (counting integers in an interval).** Let $\alpha \le \beta$ be real. The number of integers in the interval

$$[\alpha, \beta] \text{ is } \lfloor \beta \rfloor - \lceil \alpha \rceil + 1, \qquad [\alpha, \beta) \text{ is } \lceil \beta \rceil - \lceil \alpha \rceil, \qquad (\alpha, \beta] \text{ is } \lfloor \beta \rfloor - \lfloor \alpha \rfloor,$$

and, when $\alpha < \beta$, the number in $(\alpha, \beta)$ is $\lceil \beta \rceil - \lfloor \alpha \rfloor - 1$. For integers $n \ge 0$ and $m \ge 1$, the number of multiples of $m$ among $1, 2, \ldots, n$ is $\lfloor n/m \rfloor$.

Lean: `Int.card_Icc`, `Int.card_Ico`, `Int.card_Icc_of_le` and `Int.card_Ico_of_le` for integer end points, and `Nat.Ioc_filter_dvd_card_eq_div` for the multiples (proved in Mathlib).

*Proof.* Part 3 of the basic laws turns each end point into an integer, and integers are counted by subtraction. By part 3, an integer $k$ satisfies $\alpha \le k$ if and only if $\lceil \alpha \rceil \le k$, and $k \le \beta$ if and only if $k \le \lfloor \beta \rfloor$. So the integers in $[\alpha, \beta]$ are the integers from $\lceil \alpha \rceil$ to $\lfloor \beta \rfloor$. There are $\lfloor \beta \rfloor - \lceil \alpha \rceil + 1$ of them. This number is not negative, since $\lceil \alpha \rceil < \alpha + 1 \le \beta + 1 < \lfloor \beta \rfloor + 2$. In the same way, $k < \beta$ if and only if $k \le \lceil \beta \rceil - 1$, and $\alpha < k$ if and only if $\lfloor \alpha \rfloor + 1 \le k$. These give the other three counts; the condition $\alpha < \beta$ for the open interval excludes the case $\alpha = \beta \in \mathbb{Z}$, where the formula gives $-1$. The multiples of $m$ in $[1, n]$ are $jm$ with $1/m \le j \le n/m$, and there are $\lfloor n/m \rfloor - \lceil 1/m \rceil + 1 = \lfloor n/m \rfloor$ of them. $\square$

**Example P2.4.37.** The interval $[\sqrt{2}, \pi]$ contains $\lfloor \pi \rfloor - \lceil \sqrt{2} \rceil + 1 = 3 - 2 + 1 = 2$ integers, namely $2$ and $3$. Among the numbers $1, \ldots, 1000$ there are $\lfloor 1000/7 \rfloor = 142$ multiples of $7$. By inclusion and exclusion, there are $\lfloor 1000/3 \rfloor + \lfloor 1000/5 \rfloor - \lfloor 1000/15 \rfloor = 333 + 200 - 66 = 467$ numbers divisible by $3$ or by $5$, because the multiples of $15$ are counted twice otherwise.

### Proof

Each proof of this section follows one plan. A statement about $\lfloor x \rfloor$ is replaced by a statement about an integer $n$ and the bracket $n \le x < n + 1$, and the floor sign disappears. Part 3 of the basic laws is the tool for this: "$n \le \lfloor x \rfloor$" and "$n \le x$" are the same statement when $n$ is an integer. Two integers are equal when they have the same integer upper bounds, so a claim $\lfloor u \rfloor = \lfloor v \rfloor$ follows from "$n \le u \iff n \le v$ for each integer $n$". The proof of the formula for $\lceil n/m \rceil$ is an example.

The theorem on continuous increasing functions is the one result with a different flavor. It uses the intermediate value theorem, and it explains when an inner floor can be removed, namely when the outer function cannot reach a new integer between $\lfloor x \rfloor$ and $x$.

### Examples

**Example P2.4.38.** The integer square root by Newton's method uses the corollary on nested floors. Let $n \ge 1$ and $s = \lfloor \sqrt{n} \rfloor$. Start with any integer $x_0 \ge s$, for example $x_0 = n$, and put $x_{j+1} = \lfloor (x_j + \lfloor n/x_j \rfloor)/2 \rfloor$. Stop at the first $j$ with $x_{j+1} \ge x_j$. Then $x_j = s$. For the proof, first note that $x_{j+1} = \lfloor (x_j + n/x_j)/2 \rfloor$ by the corollary on nested floors, applied to the real number $n/x_j$, the integer $x_j$ and the divisor $2$. By the inequality of the arithmetic and geometric means, $(x_j + n/x_j)/2 \ge \sqrt{n}$, so $x_{j+1} \ge s$ at every step. If $x_j > s$, then $x_j \ge s + 1 > \sqrt{n}$, so $n/x_j < x_j$ and $\lfloor n/x_j \rfloor \le x_j - 1$, which gives $x_{j+1} \le \lfloor (2x_j - 1)/2 \rfloor = x_j - 1$. So the sequence decreases while it is above $s$, and it cannot go below $s$. For $n = 1000$ the values are $1000, 500, 251, 127, 67, 40, 32, 31$, and the next value is $\lfloor (31 + 32)/2 \rfloor = 31$, so $\lfloor \sqrt{1000} \rfloor = 31$. Indeed $31^2 = 961 \le 1000 < 1024 = 32^2$.

**Example P2.4.39.** Binary search in a table of $n$ items looks at the middle position $\lfloor (l + u)/2 \rfloor$ of the current range $l \ldots u$. A range of $N = u - l + 1$ items splits into parts of $\lfloor (N-1)/2 \rfloor$ and $\lceil (N-1)/2 \rceil$ items around the middle. By the corollary on nested floors, $\lfloor \lfloor N/2 \rfloor / 2 \rfloor = \lfloor N/4 \rfloor$, and after $j$ halvings at most $\lfloor N / 2^j \rfloor$ items are left. So the search ends after at most $\lfloor \lg N \rfloor + 1$ comparisons, the number of binary digits of $N$ (Section 4.1).

**Example P2.4.40.** The year $Y$ of the Gregorian calendar is a leap year when $4 \mid Y$, except when $100 \mid Y$ and $400 \nmid Y$. By the theorem on counting, the number of leap years among the years $1, \ldots, Y$ is $\lfloor Y/4 \rfloor - \lfloor Y/100 \rfloor + \lfloor Y/400 \rfloor$. For $Y = 2000$ this is $500 - 20 + 5 = 485$. Such counts enter every formula for the day of the week.

**Example P2.4.41.** The integers in $(\alpha, \beta]$ number $\lfloor \beta \rfloor - \lfloor \alpha \rfloor$, and this count is additive: for $\alpha \le \beta \le \gamma$ the counts for $(\alpha, \beta]$ and $(\beta, \gamma]$ add up to the count for $(\alpha, \gamma]$. Such half open intervals tile the line, so formulas with floors are cleanest with intervals open on one side.

### Exercises

Exercises 1 and 5 are warm-ups, and Exercises 2 to 4 prove first laws from the bracket. Exercises 6 and 9 test the theorem on continuous increasing functions, and Exercise 6 asks which of two similar statements it supports. Exercises 7 and 8 use the counting theorem, and Exercise 10 compares a floor of a square with a square of a floor.

1. [05] Find $\lfloor -0.5 \rfloor$, $\lceil -0.5 \rceil$ and $\lfloor \lceil 2.3 \rceil - 0.5 \rfloor$.

2. [10] Prove that $\lfloor x \rfloor + \lfloor -x \rfloor = -[x \notin \mathbb{Z}]$ for each real $x$.

3. [M12] Prove that $\lfloor x + y \rfloor$ is $\lfloor x \rfloor + \lfloor y \rfloor$ or $\lfloor x \rfloor + \lfloor y \rfloor + 1$, and that $\lceil x + y \rceil$ is $\lceil x \rceil + \lceil y \rceil - 1$ or $\lceil x \rceil + \lceil y \rceil$. Give examples of all four cases.

4. [M15] Prove that $\lfloor 2x \rfloor = 2 \lfloor x \rfloor$ if $x - \lfloor x \rfloor < \frac{1}{2}$, and $\lfloor 2x \rfloor = 2 \lfloor x \rfloor + 1$ otherwise.

5. [10] A disk stores data in blocks of $m$ bytes, numbered from $0$. Prove that a file of $n \ge 1$ bytes needs $\lceil n/m \rceil$ blocks, and that byte number $j$ of the file, counted from $0$, lies in block $\lfloor j/m \rfloor$.

6. [M15] Prove or disprove, for all real $x \ge 0$: (a) $\lfloor \sqrt{\lceil x \rceil} \rfloor = \lfloor \sqrt{x} \rfloor$; (b) $\lceil \sqrt{\lfloor x \rfloor} \rceil = \lceil \sqrt{x} \rceil$.

7. [M15] How many of the integers $1, 2, \ldots, 1000$ are perfect squares or perfect cubes?

8. [M20] Let $\alpha > 0$ be real and $N \ge 0$ an integer. Prove that the number of integers $k \ge 1$ with $\lfloor k\alpha \rfloor \le N$ is $\lceil (N+1)/\alpha \rceil - 1$.

9. [M15] Prove that $\lfloor \sqrt{\lfloor \sqrt{x} \rfloor} \rfloor = \lfloor x^{1/4} \rfloor$ for each real $x \ge 0$.

10. [M22] Find all real $x$ with $\lfloor x^2 \rfloor = \lfloor x \rfloor^2$.

### Lean

Mathlib defines the floor and the ceiling in every ordered ring with a floor function, and the real and rational numbers are such rings; TAOCP/Notation uses these two functions for $\lfloor x \rfloor$ and $\lceil x \rceil$ and adds no definition of its own. The library has the bracket, the rules for moving an integer across a floor, the floor of a negative, monotonicity, the bounds for a sum and the floor of a quotient, which it states with integer division. It also has the floor of a square root as the integer square root, and the counts of the integers in an interval and of the multiples of $m$. All of these are proved in Mathlib.

The theorem on continuous increasing functions is stated in Lean only through its two main cases, the quotient and the square root.

### Notes and history

The words floor and ceiling and the signs $\lfloor x \rfloor$ and $\lceil x \rceil$ were introduced by Kenneth Iverson in 1962, in his language APL. Before that the floor was written $[x]$, after Gauss, and the bracket is still common in number theory. The sign $[x]$ has no ceiling, and many formulas need both.

TAOCP 1.2.4 gives the definitions and first laws of floors and ceilings and leaves most proofs to its exercises. GKP94, Sections 3.1 and 3.2, prove the same laws and the rule for continuous increasing functions, and they use the rule to count the integers in intervals. The integer square root of the first example is the Newton iteration for $x^2 = n$ carried out with integer arithmetic only.
