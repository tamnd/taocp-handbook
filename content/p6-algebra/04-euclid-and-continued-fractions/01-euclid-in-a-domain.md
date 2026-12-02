---
title: Euclid's algorithm in a domain
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:4, GaGe13:3]
requires: [P1, P2.5, P6.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Euclid's algorithm in a domain

### Statement

Section 3.3 proved that a Euclidean domain has a gcd for each pair, and that Euclid's algorithm finds it. The question now is the cost: how many divisions the algorithm makes, and how large the Bezout coefficients are. The same three lines serve the integers and a polynomial ring $F[x]$, so the algorithm is stated once, for an arbitrary Euclidean domain, and run on both. All rings in this section are commutative with $1$.

**Definition P6.4.1 (remainder sequence).** Let $R$ be a Euclidean domain with the norm $N$, and let $a, b \in R$ with $b \ne 0$. A remainder sequence of $(a, b)$ is a list $r_0 = a$, $r_1 = b$, $r_2, \dots, r_{n+1} = 0$ with $r_{i+1} = r_{i-1} - q_i r_i$ for $1 \le i \le n$, where $r_i \ne 0$ for $i \le n$ and $N(r_{i+1}) < N(r_i)$ whenever $r_{i+1} \ne 0$. The number $n$ is the number of divisions, and $q_1, \dots, q_n$ are the quotients.

**Example P6.4.2 (integers).** For $(a, b) = (1547, 1001)$ the divisions are $1547 = 1 \cdot 1001 + 546$, $1001 = 1 \cdot 546 + 455$, $546 = 1 \cdot 455 + 91$ and $455 = 5 \cdot 91 + 0$. The remainder sequence is $1547, 1001, 546, 455, 91, 0$, the quotients are $1, 1, 1, 5$ and $n = 4$.

**Example P6.4.3 (polynomials).** In $\mathbb{Q}[x]$ take $a = x^3 - 1$ and $b = x^2 - 1$. Then $a = x \cdot b + (x - 1)$, and $b = (x + 1)(x - 1) + 0$. The remainder sequence is $x^3 - 1, x^2 - 1, x - 1, 0$, the quotients are $x$ and $x + 1$, and $n = 2$.

In a general Euclidean domain the quotient and the remainder of a division need not be unique, so the remainder sequence need not be either. The two cases of this section are free of the problem: in $\mathbb{Z}$ the nonnegative remainder is unique, and in $F[x]$ so is the division with remainder of Section 3.2.

**Algorithm P6.4.4 (Euclid).** The input is $a, b$ in a Euclidean domain. The output is a gcd of $a$ and $b$.

```text
euclid(a, b):
    while b != 0:
        (a, b) := (b, a - q*b)       # q is a quotient of a by b
    return a
```

*Proof of correctness.* The idea is that one pass changes the pair but not the ideal that it generates. The pair $(a, b)$ and the pair $(b, a - qb)$ generate the same ideal, because each element of the second pair is a combination of the elements of the first, and conversely $a = (a - qb) + qb$. So the ideal $(a, b)$ never changes, and $(a_0, b_0)$ denotes its value at the start. The norm of $b$ falls at each pass, since the new $b$ is a remainder, so the loop ends. At the end $b = 0$ and $(a, 0) = (a)$. So $(a) = (a_0, b_0)$ and $a$ is a gcd. $\square$

**Example P6.4.5 (the run on integers).** The pair $(1547, 1001)$ goes through $(1001, 546)$, $(546, 455)$, $(455, 91)$ and $(91, 0)$. The result is $91 = 7 \cdot 13$, which is right: $1547 = 7 \cdot 13 \cdot 17$ and $1001 = 7 \cdot 11 \cdot 13$.

**Example P6.4.6 (the run over $\mathbb{Z}/7$).** Let $a = x^4 + 2x^3 + 5x^2 + 5x + 1$ and $b = x^4 + 3x^3 + 4x^2 + 6x + 4$ in $\mathbb{Z}/7[x]$. The divisions are $a = 1 \cdot b + (6x^3 + x^2 + 6x + 4)$, then $b = (6x + 3)(6x^3 + x^2 + 6x + 4) + (6x + 6)$, then $6x^3 + x^2 + 6x + 4 = (x^2 + 5x + 3)(6x + 6) + 0$. The last nonzero remainder is $6x + 6 = 6(x + 1)$. The monic gcd is $x + 1$. The factorizations $a = (x + 1)(x^2 + 3x + 3)(x + 5)$ and $b = (x + 1)(x^2 + 2)(x + 2)$, confirm it: the other factors differ.

A gcd is defined only up to a unit, so a convention is needed: the nonnegative gcd in $\mathbb{Z}$ and the monic gcd in $F[x]$. The notation $\gcd(a, b)$ means this normalized element.

Euclid's algorithm returns only the gcd, but the Bezout coefficients are what invert residues and solve linear congruences. They come at the price of carrying two more numbers through each division.

**Algorithm P6.4.7 (the extended algorithm).** The input is $a, b$ in a Euclidean domain. The output is $d = \gcd(a, b)$ and $s, t$ with $sa + tb = d$. The algorithm keeps two rows $(r, s, t)$ and the invariant $r = sa + tb$ for each row.

```text
xeuclid(a, b):
    (r0, s0, t0) := (a, 1, 0)
    (r1, s1, t1) := (b, 0, 1)
    while r1 != 0:
        q := a quotient of r0 by r1
        (r0, s0, t0, r1, s1, t1) := (r1, s1, t1, r0 - q*r1, s0 - q*s1, t0 - q*t1)
    return (r0, s0, t0)
```

*Proof of correctness.* The invariant holds at the start, since $a = 1 \cdot a + 0 \cdot b$ and $b = 0 \cdot a + 1 \cdot b$, and it survives a pass because it is linear in the row: if $(r_0, s_0, t_0)$ and $(r_1, s_1, t_1)$ satisfy it, so does $(r_0 - q r_1, s_0 - q s_1, t_0 - q t_1)$. The $r$ column is the remainder sequence of Euclid's algorithm, so the final $r_0$ is the gcd, by the proof above. $\square$

**Example P6.4.8 (extended run on integers).** For $(a, b) = (3150, 1127)$ every row satisfies $r = 3150 s + 1127 t$.

| step | $r_0$ | $s_0$ | $t_0$ | $r_1$ | $s_1$ | $t_1$ | $q$ |
|---|---|---|---|---|---|---|---|
| 0 | 3150 | 1 | 0 | 1127 | 0 | 1 | 2 |
| 1 | 1127 | 0 | 1 | 896 | 1 | $-2$ | 1 |
| 2 | 896 | 1 | $-2$ | 231 | $-1$ | 3 | 3 |
| 3 | 231 | $-1$ | 3 | 203 | 4 | $-11$ | 1 |
| 4 | 203 | 4 | $-11$ | 28 | $-5$ | 14 | 7 |
| 5 | 28 | $-5$ | 14 | 7 | 39 | $-109$ | 4 |
| 6 | 7 | 39 | $-109$ | 0 | | | |

The gcd is $7$: $39 \cdot 3150 - 109 \cdot 1127 = 122850 - 122843 = 7$.

**Example P6.4.9 (extended run over $\mathbb{Z}/5$).** Take $a = x^5 + 3x^4 + x^3 + x^2 + 4x + 1$ and $b = x^4 + 2x^3 + x^2 + x + 3$ in $\mathbb{Z}/5[x]$. The quotients are $x + 1$, $2x + 3$, $2x + 1$ and $2x + 1$. The rows $(r, s, t)$ are $(a, 1, 0)$, $(b, 0, 1)$, $(3x^3 + 4x^2 + 3,\ 1,\ 4x + 4)$, $(4x^2 + 4,\ 3x + 2,\ 2x^2 + 4)$, $(2x + 4,\ 4x^2 + 3x + 4,\ x^3 + 3x^2 + x)$ and then $r = 0$. The last nonzero remainder is $2x + 4 = 2(x + 2)$. Multiplying the row by $2^{-1} = 3$ makes the gcd monic, and then $x + 2 = (2x^2 + 4x + 2) a + (3x^3 + 4x^2 + 3x) b$ in $\mathbb{Z}/5[x]$.

Over $F[x]$ the Bezout coefficients are small, and the next proposition says how small.

**Proposition P6.4.10 (small coefficients in $F[x]$).** Let $F$ be a field and $a, b \in F[x]$ both nonzero, with $\deg a \ge \deg b$, and let $d = \gcd(a, b)$. The extended algorithm produces $s, t$ with $sa + tb = d$ and $\deg s < \deg b - \deg d$ and $\deg t < \deg a - \deg d$, unless $b \mid a$.

*Proof.* The degrees of the cofactors grow exactly as those of the remainders fall, so in $t_{i-1} - q_i t_i$ the second term has the larger degree and nothing cancels. Let the rows be $(r_i, s_i, t_i)$ for $i = 0, 1, \dots, n$, with $r_0 = a$ and $r_1 = b$, and write $e_i = \deg r_i$. Then $e_0 \ge e_1 > e_2 > \cdots > e_n = \deg d$. If $b \mid a$ then $n = 1$ and the result is $s = 0$, $t = 1$. Otherwise $n \ge 2$. The claim is that $\deg s_i = e_1 - e_{i-1}$ and $\deg t_i = e_0 - e_{i-1}$ for $2 \le i \le n$. For $i = 2$ the row is $s_2 = 1$ and $t_2 = -q_1$, and $\deg q_1 = e_0 - e_1$. Let $2 \le i < n$ and assume the claim for $i$ and, when $i \ge 3$, for $i - 1$. The quotient $q_i$ has degree $e_{i-1} - e_i$. Then $\deg(q_i t_i) = (e_{i-1} - e_i) + (e_0 - e_{i-1}) = e_0 - e_i$. This is larger than $\deg t_{i-1} = e_0 - e_{i-2}$ for $i \ge 3$, and larger than $\deg t_1 = 0$ for $i = 2$, since $e_i < e_{i-2}$ and $e_2 < e_0$. So $\deg t_{i+1} = \deg(t_{i-1} - q_i t_i) = e_0 - e_i$. The same computation with $\deg s_i = e_1 - e_{i-1}$ gives $\deg(q_i s_i) = e_1 - e_i$, which is larger than $\deg s_{i-1}$ for $i \ge 3$, and $s_1 = 0$. So $\deg s_{i+1} = e_1 - e_i$. At the last row, $\deg s_n = e_1 - e_{n-1} < e_1 - e_n = \deg b - \deg d$ and $\deg t_n = e_0 - e_{n-1} < \deg a - \deg d$. Multiplying the row by the inverse of the leading coefficient of $r_n$ does not change the degrees. $\square$

**Example P6.4.11 (the bound).** In Example P6.4.9 $\deg a = 5$, $\deg b = 4$, $\deg d = 1$, so the bound says $\deg s < 3$ and $\deg t < 4$. The coefficients found have $\deg s = 2$ and $\deg t = 3$, so the bound is attained, in agreement with $\deg s_4 = e_1 - e_3 = 4 - 2$ and $\deg t_4 = e_0 - e_3 = 5 - 2$.

Division is the expensive step of Euclid's algorithm. The binary method gets by with subtraction and halving, using three facts: $\gcd(2a, b) = \gcd(a, b)$ for odd $b$, $\gcd(2a, 2b) = 2 \gcd(a, b)$ and $\gcd(a, b) = \gcd(a - b, b)$.

**Algorithm P6.4.12 (binary gcd).** The input is integers $a, b \ge 1$. The output is $\gcd(a, b)$.

```text
binary_gcd(a, b):
    k := 0
    while a and b are even:
        (a, b, k) := (a/2, b/2, k + 1)
    while a is even: a := a/2
    while b is even: b := b/2
    # now a and b are odd
    while a != b:
        if a > b:
            a := a - b
            while a is even: a := a/2
        else:
            b := b - a
            while b is even: b := b/2
    return a * 2^k
```

*Proof of correctness.* The invariant is $g = 2^k \gcd(a, b)$, where $g$ is the gcd of the input. It holds after the first loop. At least one of $a$ and $b$ is odd, so removing the factors $2$ from the other number keeps the gcd, since $\gcd(2a', b) = \gcd(a', b)$ for odd $b$. In the main loop both numbers are odd. If $a > b$ then $a - b$ is even and positive, and $\gcd(a - b, b) = \gcd(a, b)$. Halving $a - b$ keeps the gcd, since $b$ is odd. Both numbers stay odd and positive, so the invariant holds at every pass. The loop ends when $a = b$, where $\gcd(a, a) = a$, and it does end, because $a + b$ falls at each pass. $\square$

**Example P6.4.13 (a run).** Take $(a, b) = (840, 546)$. Both are even, so $(a, b, k) = (420, 273, 1)$, and halving $a$ twice gives $105$. In the main loop $a = 105 < b = 273$, so $b = 168$, and halving three times gives $b = 21$. Then $a > b$, so $a = 84$, and halving twice gives $a = 21$. Now $a = b = 21$ and the result is $21 \cdot 2 = 42$, which is $\gcd(840, 546)$. The main loop took two passes.

Each pass subtracts and then halves, so it cuts one of the two numbers by more than half; that bounds the number of passes.

**Proposition P6.4.14 (cost of the binary gcd).** The main loop of the binary gcd does at most $\log_2(ab)$ passes, where $a$ and $b$ are the odd numbers at the start of the loop.

*Proof.* The product $ab$ is the quantity to watch. At a pass with $a > b$ the new $a$ is at most $(a - b)/2 < a/2$, and $b$ does not change, so the product falls by a factor larger than $2$. The same holds for $b > a$. The product stays at least $1$. After $t$ passes it is at most $ab / 2^t$ and at least $1$, so $2^t \le ab$ and $t \le \log_2(ab)$. $\square$

**Example P6.4.15 (the count).** For the odd pair $(105, 273)$ of Example P6.4.13 the product is $28665$ and $\log_2 28665 \approx 14.8$, so at most $14$ passes can occur, but the run used $2$. The product fell from $28665$ to $2205$ and then to $441$.

### Proof

A division with quotient $1$ shrinks the numbers least, and the Fibonacci numbers are the pairs where every quotient is $1$. The theorem says that they are the worst case.

**Theorem P6.4.16 (Lamé).** Let $a > b \ge 1$ be integers, and let Euclid's algorithm on $(a, b)$ do $n$ divisions. Then $b \ge F_{n+1}$ and $a \ge F_{n+2}$, with the Fibonacci numbers $F_1 = F_2 = 1$.

*Proof.* Induct on $n$, peeling off the first division, since the rest of the run is a run on the pair $(b, r)$. For $n = 1$ the algorithm does one division, so $b \ge 1 = F_2$ and $a > b$ gives $a \ge 2 = F_3$. Let $n \ge 2$. The first division replaces $(a, b)$ by $(b, r)$ with $0 < r < b$, where $r > 0$ since a second division follows. The pair $(b, r)$ takes $n - 1$ divisions. By the induction hypothesis $b \ge F_{n+1}$ and $r \ge F_n$. Then $a = qb + r \ge b + r \ge F_{n+1} + F_n = F_{n+2}$, since $q \ge 1$ for $a > b$. $\square$

**Corollary P6.4.17 (the count of divisions).** If $a > b \ge 1$ and Euclid's algorithm does $n$ divisions, then $n \le 1 + \log_\varphi b$, where $\varphi = (1 + \sqrt 5)/2$.

*Proof.* The Fibonacci numbers grow at least as fast as the powers of $\varphi$, and this converts the theorem into a logarithm. The inequality $F_k \ge \varphi^{k - 2}$ holds for $k = 1$ and $k = 2$, since $F_1 = 1 \ge \varphi^{-1}$ and $F_2 = 1 = \varphi^0$. If it holds for $k$ and $k + 1$, then $F_{k+2} = F_{k+1} + F_k \ge \varphi^{k-1} + \varphi^{k-2} = \varphi^{k-2}(\varphi + 1) = \varphi^k$, since $\varphi^2 = \varphi + 1$. By the theorem $b \ge F_{n+1} \ge \varphi^{n-1}$, so $n - 1 \le \log_\varphi b$. $\square$

**Example P6.4.18 (the worst case).** The consecutive Fibonacci numbers $(144, 89)$ give ten divisions, with quotients $1, 1, 1, 1, 1, 1, 1, 1, 1, 2$ and remainders $55, 34, 21, 13, 8, 5, 3, 2, 1, 0$. So $n = 10$, $F_{11} = 89 = b$ and $F_{12} = 144 = a$, and the bound of the theorem is met with equality. The corollary gives $n \le 1 + \ln 89 / \ln \varphi \approx 1 + 9.33 = 10.33$, so $n \le 10$.

**Example P6.4.19 (a limit for four digits).** Since $F_{20} = 6765 \le 9999 < 10946 = F_{21}$, the theorem shows that no pair $a \le 9999$ takes more than $18$ divisions, and the pair $(6765, 4181)$ takes exactly $18$.

**Proposition P6.4.20 (cost over a field).** Let $F$ be a field and $a, b \in F[x]$ with $\deg a = m \ge \deg b = k \ge 0$. Euclid's algorithm does at most $k + 1$ divisions and at most $3(m + 1)(k + 1)$ multiplications in $F$, plus at most $k + 1$ inversions.

*Proof.* Price each division by the lengths of its quotient and divisor; the quotients are short in total. Write $e_i = \deg r_i$. The degrees of the remainders fall strictly. The remainder $r_2$ has degree at most $k - 1$, so there are at most $k$ nonzero remainders, and at most $k + 1$ divisions, counting the last one that leaves the remainder $0$. The division of $r_{i-1}$ by $r_i$ has a quotient with $e_{i-1} - e_i + 1$ coefficients. Each coefficient costs one multiplication for the quotient coefficient and $e_i$ multiplications to update the dividend. So the division costs at most $(e_{i-1} - e_i + 1)(e_i + 1)$ multiplications and one inversion, the inversion of the leading coefficient of $r_i$. For $i = 1$ this is $(m - k + 1)(k + 1) \le (m + 1)(k + 1)$. For $i \ge 2$ the factor $e_i + 1$ is at most $k$, and $\sum_{i=2}^{n} (e_{i-1} - e_i + 1) = (e_1 - e_n) + (n - 1) \le k + k$. So these divisions cost at most $2k^2 \le 2(m + 1)(k + 1)$ multiplications. The total is at most $3(m + 1)(k + 1)$. $\square$

**Example P6.4.21 (cost of the run over $\mathbb{Z}/7$).** For $m = k = 4$ the bound is $3 \cdot 25 = 75$ multiplications and at most $5$ divisions. The run of Example P6.4.6 used only $3$ divisions. Their quotients have $1$, $2$ and $3$ coefficients and their divisors have degree $4$, $3$ and $1$, so it took at most $(1)(5) + (2)(4) + (3)(2) = 19$ multiplications.

### Examples

**Example P6.4.22 (Euclid and the Fibonacci numbers).** For $m, n \ge 1$ the identity $\gcd(F_m, F_n) = F_{\gcd(m, n)}$ holds, so a gcd of two Fibonacci numbers reduces to a gcd of their indices. For $m = 12$ and $n = 18$ it says $\gcd(144, 2584) = F_6 = 8$. Indeed $2584 = 17 \cdot 144 + 136$, $144 = 136 + 8$ and $136 = 17 \cdot 8$.

**Example P6.4.23 (an inverse by the extended algorithm).** The extended algorithm on $(99, 35)$ has the quotients $2, 1, 4, 1, 5$ and ends with the row $(1, -6, 17)$. So $-6 \cdot 99 + 17 \cdot 35 = -594 + 595 = 1$, and $17$ is the inverse of $35$ modulo $99$.

### Exercises

Exercises 1 to 3 and 9 are hand runs of the plain and the extended algorithm. Exercise 4 compares two coefficient fields, and Exercise 5 relates $\gcd(x^m - 1, x^n - 1)$ to the gcd of the exponents. Exercises 6 and 7 test the cost results, and Exercise 8 runs the binary gcd. Exercise 10 extends the Bezout identity to many numbers.

1. [M15] Run Euclid's algorithm on $(2331, 1443)$. List the quotients and the remainders, and give $\gcd$.
2. [M20] Find $\gcd(247, 91)$ and integers $s, t$ with $247 s + 91 t = \gcd(247, 91)$, by the extended algorithm. Give the table of the rows.
3. [M20] Find integers $s, t, u$ with $60 s + 84 t + 105 u = \gcd(60, 84, 105)$.
4. [M22] Run Euclid's algorithm on $x^3 + 3x^2 + x + 3$ and $x^2 - 4$ in $\mathbb{Z}/5[x]$ and in $\mathbb{Q}[x]$. Give the monic gcd in each ring, and explain the difference.
5. [M25] Prove that $\gcd(x^m - 1, x^n - 1) = x^{\gcd(m, n)} - 1$ in $F[x]$ for each field $F$ and $m, n \ge 1$. Deduce that $\gcd(2^m - 1, 2^n - 1) = 2^{\gcd(m, n)} - 1$, and compute $\gcd(2^{30} - 1, 2^{42} - 1)$.
6. [M20] Show that Euclid's algorithm on $(F_{n+2}, F_{n+1})$ takes exactly $n$ divisions for $n \ge 1$. Find the largest $n$ for which some pair $a > b \ge 1$ with $a \le 100$ takes $n$ divisions, and name such a pair.
7. [M22] The subtractive form of Euclid replaces the larger number by the difference, until the two numbers are equal. Show that it needs $a - 1$ subtractions on $(a, 1)$ and, in general, that the number of subtractions of the run on $(a, b)$ is the sum of the quotients of the division form minus $1$.
8. [M25] Run the binary gcd on $(1176, 756)$. List the pairs $(a, b)$ after each pass of the main loop, and the final value of $k$.
9. [M20] Find the inverse of $35$ modulo $99$ with the extended algorithm on a different order of the arguments, $(35, 99)$, and show that the result agrees modulo $99$ with the inverse $17$ of Example P6.4.23.
10. [M30] Let $a_1, \dots, a_k$ be integers, not all zero. Show that the gcd of all of them is $\gcd(a_1, \gcd(a_2, \dots))$, and that it is the smallest positive value of $s_1 a_1 + \cdots + s_k a_k$. Show how to find the $s_i$ with $k - 1$ runs of the extended algorithm.

### Lean

Mathlib has the class `EuclideanDomain`, with a gcd and the Bezout identity for every instance (`EuclideanDomain.gcd`, `EuclideanDomain.gcd_eq_gcd_ab`). For the natural numbers and the integers it has the extended algorithm `Nat.xgcd`, with coefficients `Nat.gcdA` and `Nat.gcdB`, and the identities `Nat.gcd_eq_gcd_ab` and `Int.gcd_eq_gcd_ab`. The identity $\gcd(F_m, F_n) = F_{\gcd(m, n)}$ for the Fibonacci numbers `Nat.fib` is `Nat.fib_gcd`.
### Notes and history

Euclid's algorithm is in Book VII of the *Elements*, in a subtractive form. TAOCP treats the algorithm and the binary method in Section 4.5.2, the worst case in Section 4.5.3, and the polynomial case in Section 4.6.1. The theorem of Lamé dates from 1844. `Sho09` covers the algorithm and its extended form, and `GaGe13` gives the cost bounds for polynomials, each in its chapter on Euclid's algorithm. The proposition on small coefficients is the usual argument on degrees. The proof of the theorem of Lamé is by induction on the number of divisions, which differs from the proof by continuants in Chapter 12 of P2.
