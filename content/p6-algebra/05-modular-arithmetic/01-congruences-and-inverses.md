---
title: Congruences and inverses
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:2, GaGe13:5]
requires: [P1, P2.5, P6.3, P6.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Congruences and inverses

### Statement

Chapter 3 introduced $\mathbb{Z}/n$ as a ring, and proved that a residue is a unit exactly when it is prime to $n$. A program needs more than that: a fixed way to write each residue, a count of what each operation costs, a procedure that produces an inverse when one exists, and a guarantee that no intermediate number is larger than the machine can hold. This section supplies all four, and then solves every linear congruence $ax \equiv b$ with the same tool.

The usual representative of a class is the least nonnegative one. Everything else follows from the fact that reduction is a ring homomorphism, so that one may reduce at any moment of a computation without changing the final residue.

**Definition P6.5.1 (least residue and the operations of $\mathbb{Z}/n$).** Let $n \ge 2$. The least residue $a \bmod n$ of an integer $a$ is the remainder of $a$ on division by $n$, so $0 \le a \bmod n < n$. For residues $a, b \in \{0, 1, \dots, n-1\}$ put $a \oplus b = (a + b) \bmod n$ and $a \otimes b = (ab) \bmod n$.

These are the sum and the product of the ring $\mathbb{Z}/n$, because $a \mapsto a \bmod n$ is a ring homomorphism $\mathbb{Z} \to \mathbb{Z}/n$ (Example P6.3.31). In particular $a \equiv a'$ and $b \equiv b'$ modulo $n$ give $a + b \equiv a' + b'$ and $ab \equiv a'b'$, and a long expression in sums, differences and products may be reduced after each operation or only at the end, with the same result.

**Example P6.5.2 (the clock arithmetic of the modulus 26).** With $n = 26$ the sum $17 \oplus 19$ is $36 \bmod 26 = 10$ and the product $17 \otimes 19$ is $323 \bmod 26 = 11$, since $323 = 12 \cdot 26 + 11$. The additive inverse of $17$ is $26 - 17 = 9$, and indeed $17 \oplus 9 = 0$.

**Example P6.5.3 (a machine word).** A computer that keeps integers in $w$ bits adds and multiplies modulo $n = 2^w$ and says nothing about it: the carry out of the top bit is the part of $a + b$ that the reduction discards. With $w = 8$, $200 \oplus 100 = 300 \bmod 256 = 44$ and $200 \otimes 100 = 20000 \bmod 256 = 32$. Here no division is performed, because reducing modulo $2^w$ keeps the low $w$ bits, and this is why the modulus $2^w$ is so cheap in practice.

How much work is one operation? The residues are less than $n$, so the sum is less than $2n$ and the product less than $n^2$, and that decides the count.

**Proposition P6.5.4 (the cost of the operations).** Let $a, b \in \{0, \dots, n-1\}$. Then $a \oplus b$ takes one addition and at most one subtraction of $n$; the negative $-a \bmod n$ takes one subtraction; $a \otimes b$ takes one multiplication and one division with remainder of an integer below $n^2$ by $n$.

Lean: no statement in the project (not yet stated).

*Proof.* The sum satisfies $0 \le a + b \le 2n - 2$. If $a + b < n$ it is already the least residue, and otherwise $0 \le a + b - n < n$ is. The negative is $0$ for $a = 0$ and $n - a$ for $0 < a < n$. The product is an integer in $[0, (n-1)^2]$, and its least residue is the remainder of the division by $n$. $\square$

The proposition counts operations on integers of the size of $n$ and $n^2$; the cost of those operations in bits depends on the machine and is not the concern of this chapter.

Division is the operation that needs a procedure. By Theorem P6.3.17 a residue $a$ has an inverse exactly when $\gcd(a, n) = 1$, and the proof there goes through the Bezout identity. The extended algorithm of Chapter 4 (Algorithm P6.4.7) computes the coefficients of that identity, and for this purpose half of its work is wasted. If $sn + ta = 1$ then $ta \equiv 1$ modulo $n$, and the cofactor $s$ of $n$ is never used. So the algorithm may drop the column $s$ altogether.

**Algorithm P6.5.5 (inverse modulo $n$).** The input is $n \ge 2$ and $a$ with $0 < a < n$. The output is the inverse of $a$ modulo $n$ in $\{1, \dots, n-1\}$, or the message that none exists, together with $g = \gcd(a, n)$.

```text
inverse(a, n):
    (r0, t0) := (n, 0)
    (r1, t1) := (a, 1)
    while r1 != 0:
        q := r0 div r1
        (r0, t0, r1, t1) := (r1, t1, r0 - q*r1, t0 - q*t1)
    # now r0 = gcd(a, n)
    if r0 != 1: return "no inverse", r0
    if t0 < 0: t0 := t0 + n
    return t0
```

Lean: no statement of the algorithm in the project (not yet stated); Mathlib computes the coefficients with `Nat.xgcd`.

*Proof of correctness.* The invariant is $r \equiv t a \pmod n$ for each row $(r, t)$ of the table. It holds for $(n, 0)$ because $n \equiv 0$, and for $(a, 1)$ trivially. A pass replaces the rows $(r_0, t_0)$ and $(r_1, t_1)$ by $(r_1, t_1)$ and $(r_0 - q r_1, t_0 - q t_1)$, and the invariant is preserved because it is linear in the row. The $r$ column is the remainder sequence of Euclid's algorithm on $(n, a)$, so it ends with $r_0 = \gcd(a, n)$, and the loop ends because the remainders fall (Algorithm P6.4.4). If the final $r_0$ is $1$, then $t_0 a \equiv 1$, so $t_0$ or $t_0 + n$ is the inverse, and the proposition below shows that $t_0 + n$ lies in $[1, n-1]$ when $t_0 < 0$. If $r_0 = g > 1$, then $a$ is not a unit by Theorem P6.3.17. $\square$

**Example P6.5.6 (the inverse of $17$ modulo $3120$).** The rows $(r, t)$ and the quotients $q$ of the passes are these.

| pass | $r_0$ | $t_0$ | $r_1$ | $t_1$ | $q$ |
|---|---|---|---|---|---|
| 0 | 3120 | 0 | 17 | 1 | 183 |
| 1 | 17 | 1 | 9 | $-183$ | 1 |
| 2 | 9 | $-183$ | 8 | 184 | 1 |
| 3 | 8 | 184 | 1 | $-367$ | 8 |
| 4 | 1 | $-367$ | 0 | 3120 | |

The final $r_0$ is $1$ and the final $t_0$ is $-367$, so the inverse is $-367 + 3120 = 2753$. The check is $17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$. The numbers $17$ and $3120$ are the public exponent and the modulus $\varphi(3233)$ of a classical small example in public-key cryptography, but nothing here depends on that.

**Example P6.5.7 (an element with no inverse).** For $a = 21$ and $n = 36$ the rows are $(36, 0), (21, 1), (15, -1), (6, 2), (3, -5), (0, 12)$, with quotients $1, 1, 2, 2$. The algorithm stops with $r_0 = 3$. So $\gcd(21, 36) = 3$ and $21$ has no inverse modulo $36$. The last pair of the table still has a meaning: $-5 \cdot 21 = -105 \equiv 3 \pmod{36}$, which is the invariant $r \equiv ta$ at the row $(3, -5)$.

The same algorithm solves every equation of the form $ax \equiv b$. When $a$ is not a unit the equation may have no solution or several, and the next theorem says which.

**Theorem P6.5.8 (linear congruences).** Let $n \ge 2$, let $a, b$ be integers, and let $g = \gcd(a, n)$. The congruence $ax \equiv b \pmod n$ has a solution if and only if $g$ divides $b$. If $g \mid b$, the solutions form exactly one residue class modulo $n/g$, so there are exactly $g$ solutions among the residues modulo $n$, namely $x_0, x_0 + n/g, \dots, x_0 + (g-1)n/g$, where
$$x_0 = \Bigl(\tfrac{b}{g}\Bigr) \Bigl(\tfrac{a}{g}\Bigr)^{-1} \bmod \tfrac{n}{g}.$$

Lean: no statement in the project (not yet stated). Mathlib proves the ingredient that a number is a combination of $a$ and $b$ exactly when the gcd divides it, as `Int.gcd_dvd_iff`.

The theorem reduces the general case to the case of a unit, by cancelling $g$. The proof shows why that is possible.

*Proof.* Suppose $x$ is a solution, so $ax - b = ny$ for some integer $y$. Then $b = ax - ny$ is divisible by $g$, because $g$ divides $a$ and $n$. This is the necessity. Now let $g \mid b$, and write $a = g a'$, $b = g b'$, $n = g n'$. The congruence $ax \equiv b \pmod n$ means that $n$ divides $ax - b = g(a'x - b')$, which is the same as $n'$ dividing $a'x - b'$, since $n = g n'$ and $g \ne 0$. So the congruence is equivalent to $a'x \equiv b' \pmod{n'}$. Here $\gcd(a', n') = 1$, since a common divisor $d$ of $a'$ and $n'$ would make $gd$ a common divisor of $a$ and $n$, which exceeds $g$ if $d > 1$. So $a'$ is a unit modulo $n'$ (Theorem P6.3.17, or $n' = 1$, when every integer is a solution), and multiplying by its inverse gives $x \equiv b' a'^{-1} \pmod{n'}$; each step is reversible. The solutions are the integers congruent to $x_0$ modulo $n'$, and among $0, 1, \dots, n-1$ these are $x_0 + jn'$ for $0 \le j < g$. $\square$

**Example P6.5.9 ($18x \equiv 30$ modulo $42$).** Here $g = \gcd(18, 42) = 6$ and $6 \mid 30$, so the congruence has $6$ solutions modulo $42$. Dividing by $6$ gives $3x \equiv 5 \pmod 7$. The inverse of $3$ modulo $7$ is $5$, so $x \equiv 5 \cdot 5 = 25 \equiv 4 \pmod 7$. The solutions modulo $42$ are $4, 11, 18, 25, 32, 39$. Check one: $18 \cdot 25 = 450 = 10 \cdot 42 + 30$.

**Example P6.5.10 ($18x \equiv 31$ modulo $42$).** The same $g = 6$ does not divide $31$, so there is no solution: the left side is always a multiple of $6$ modulo $42$, since $42$ is a multiple of $6$, and $31$ is not. The condition $g \mid b$ is the whole obstruction.

### Proof

Three results remain, and each rests on one observation. The first says that the table of the algorithm stays small. The reason is that the cofactors alternate in sign and grow like the denominators of a continued fraction, while the remainders fall, so that each cofactor times the previous remainder is below $n$.

**Proposition P6.5.11 (the size of the cofactors).** Let $0 < a < n$, and let the algorithm run through the rows $(r_i, t_i)$ for $i = 0, 1, \dots, L+1$, with $(r_0, t_0) = (n, 0)$, $(r_1, t_1) = (a, 1)$, $r_L = g = \gcd(a, n)$ and $r_{L+1} = 0$. Let $q_i$ be the quotient of the division of $r_{i-1}$ by $r_i$, so that $t_{i+1} = t_{i-1} - q_i t_i$. Then:

1. $(-1)^{i-1} t_i \ge 0$ for all $i \ge 0$, so that the signs of the $t_i$ alternate;
2. $|t_i| \, r_{i-1} + |t_{i-1}| \, r_i = n$ for $1 \le i \le L+1$;
3. $|t_i| \le n/r_{i-1} \le n$ for $1 \le i \le L$, and $|t_L| \le n/(2g)$.

In particular no number in the table exceeds $n$ in absolute value, and if $g = 1$ the inverse is $t_L$ when $t_L > 0$ and $t_L + n$ when $t_L < 0$.

Lean: no statement in the project (not yet stated).

*Proof.* Write $u_i = (-1)^{i-1} t_i$. Then $u_0 = 0$ and $u_1 = 1$. For $i \ge 1$ the recurrence $t_{i+1} = t_{i-1} - q_i t_i$ becomes $u_{i+1} = (-1)^i t_{i+1} = (-1)^i t_{i-1} - q_i (-1)^i t_i = u_{i-1} + q_i u_i$, because $(-1)^i = (-1)^{i-2}$ and $-(-1)^i = (-1)^{i-1}$. All $q_i$ are at least $1$, since $r_{i-1} > r_i$ for $i \ge 2$ and $r_0 = n > a = r_1$. So by induction every $u_i$ is at least $0$, which is the first claim, and $|t_i| = u_i$.

For the second claim write $r_i = s_i n + t_i a$ with the cofactors $s_i$ of the full extended algorithm, $s_0 = 1$, $s_1 = 0$. Put $D_i = s_{i-1} t_i - s_i t_{i-1}$. Then $D_1 = 1$, and $D_{i+1} = s_i (t_{i-1} - q_i t_i) - (s_{i-1} - q_i s_i) t_i = s_i t_{i-1} - s_{i-1} t_i = -D_i$, so $D_i = (-1)^{i-1}$. Eliminating $a$ between the formulas for $r_{i-1}$ and $r_i$ gives $t_i r_{i-1} - t_{i-1} r_i = n (s_{i-1} t_i - s_i t_{i-1}) = (-1)^{i-1} n$. Multiply by $(-1)^{i-1}$. Since $(-1)^{i-1} t_i = u_i$ and $(-1)^{i-1} t_{i-1} = -u_{i-1}$, this reads $u_i r_{i-1} + u_{i-1} r_i = n$, which is the second claim.

All terms of that sum are nonnegative, so $u_i r_{i-1} \le n$, which is $|t_i| \le n/r_{i-1}$, and $r_{i-1} \ge 1$ gives the bound $n$. For $i = L$ the remainder $r_{L-1}$ is $q_L g$, and $q_L \ge 2$ because $r_L < r_{L-1}$. Hence $|t_L| \le n/(2g)$. If $g = 1$ and $t_L < 0$, then $-n/2 \le t_L < 0$, so $t_L + n$ lies in $[n/2, n)$. $\square$

**Example P6.5.12 (the cofactors of the table for $17$ modulo $3120$).** The signs of $t$ are $+, -, +, -$ in the rows $1, 2, 3, 4$ and $0$ in row $0$, as claimed. The identity of part 2 at $i = 3$ reads $|184| \cdot 9 + |{-183}| \cdot 8 = 1656 + 1464 = 3120$. The bound of part 3 says $|t_L| \le 3120/2 = 1560$, and $t_L = -367$ is well inside it.

The meaning is practical: if $n$ fits in a machine word, so does every number the inverse algorithm computes apart from the products $q r_1$, which are at most $n$ as well. Cost in divisions follows from the theorem of Lamé.

**Corollary P6.5.13 (the number of divisions).** The inverse algorithm makes at most $1 + \log_\varphi a$ divisions, with $\varphi = (1 + \sqrt 5)/2$.

Lean: no statement in the project (not yet stated).

*Proof.* The remainder sequence is that of Euclid's algorithm on $(n, a)$ with $n > a \ge 1$, so Corollary P6.4.17 applies. $\square$

For $n$ near $2^{64}$ this is at most about $1 + 64 \ln 2/\ln\varphi \approx 93$ divisions; the worst case is a pair of neighbouring Fibonacci numbers, and a typical inverse needs fewer.

Inverses come one at a time, but a program often needs many, for instance to normalize a list of points. One inversion is enough for all of them, because the inverse of a product is the product of the inverses.

**Proposition P6.5.14 (inverting many residues at once).** Let $a_1, \dots, a_k$ be units modulo $n$. Their inverses can be computed with one inversion and $3(k-1)$ multiplications modulo $n$.

Lean: no statement in the project (not yet stated).

*Proof.* Form the prefix products $P_0 = 1$ and $P_i = P_{i-1} a_i$ for $i = 1, \dots, k$, which costs $k - 1$ multiplications, since $P_1 = a_1$. Invert $P_k$ once, and call the result $I_k$. Then go downwards, keeping $I_i = P_i^{-1}$. Since $P_i = P_{i-1} a_i$, the inverse is $P_i^{-1} = P_{i-1}^{-1} a_i^{-1}$, and multiplying by $a_i$ or by $P_{i-1}$ isolates either factor: $P_{i-1}^{-1} = a_i P_i^{-1}$ and $a_i^{-1} = P_{i-1} P_i^{-1}$. So each step downward makes two multiplications, $I_{i-1} = a_i I_i$ and $a_i^{-1} = P_{i-1} I_i$. The step for $i = 1$ needs no multiplication for $I_0$, and $P_0 = 1$ gives $a_1^{-1} = I_1$ at once. That is $2(k-1)$ multiplications downwards, and $(k-1) + 2(k-1) = 3(k-1)$ in all. $\square$

**Example P6.5.15 (four inverses modulo $101$).** Take $a = (3, 5, 7, 11)$. The prefix products are $3, 15, 105 \equiv 4, 44$. The inverse of $44$ modulo $101$ is $62$, since $44 \cdot 62 = 2728 = 27 \cdot 101 + 1$. Then $11^{-1} = 4 \cdot 62 \bmod 101 = 46$, and $P_3^{-1} = 62 \cdot 11 \bmod 101 = 76$. Next $7^{-1} = 15 \cdot 76 \bmod 101 = 29$ and $P_2^{-1} = 76 \cdot 7 \bmod 101 = 27$. Next $5^{-1} = 3 \cdot 27 \bmod 101 = 81$ and $P_1^{-1} = 27 \cdot 5 \bmod 101 = 34 = 3^{-1}$. The inverses are $34, 81, 29, 46$, and each satisfies $a_i a_i^{-1} \equiv 1$: for instance $5 \cdot 81 = 405 = 4 \cdot 101 + 1$. Four inversions would have cost four runs of the algorithm; this used one run and nine multiplications.

The last result concerns the modulus $2^w$, where the algorithm is not needed. The inverse of an odd number can be found by a Newton iteration, in which the number of correct low-order bits doubles at each step. The inverse is the solution of $ax - 1 = 0$, and the iteration is Newton's method applied to $1/x - a = 0$, but no calculus is used.

**Theorem P6.5.16 (the inverse modulo $2^w$).** Let $a$ be odd and let $x_0 = 1$. Define $x_{j+1} = x_j (2 - a x_j)$. Then $a x_j \equiv 1 \pmod{2^{2^j}}$ for each $j \ge 0$. So $x_j$, reduced modulo $2^w$, is the inverse of $a$ modulo $2^w$ as soon as $2^j \ge w$.

Lean: no statement in the project (not yet stated).

The point of the iteration is its error term, which is the square of the previous one, as for any Newton iteration. *Proof.* Put $\varepsilon_j = 1 - a x_j$. Then $1 - a x_{j+1} = 1 - a x_j (2 - a x_j) = 1 - 2 a x_j + (a x_j)^2 = (1 - a x_j)^2$, so $\varepsilon_{j+1} = \varepsilon_j^2$. For $j = 0$, $\varepsilon_0 = 1 - a$ is even because $a$ is odd, so $2 \mid \varepsilon_0$, which is the claim for $j = 0$. If $2^{2^j} \mid \varepsilon_j$, then $2^{2^{j+1}} = (2^{2^j})^2 \mid \varepsilon_j^2 = \varepsilon_{j+1}$. For the last sentence, the claim for $j$ with $2^j \ge w$ gives $a x_j \equiv 1$ modulo $2^{2^j}$, hence modulo $2^w$. $\square$

**Example P6.5.17 (the inverse of $1000003$ modulo $2^{32}$).** The table gives $x_j$ reduced modulo $2^{2^j}$, the modulus up to which $x_j$ is correct, and the value of $a x_j$ modulo that modulus.

| $j$ | $2^{2^j}$ | $x_j \bmod 2^{2^j}$ | $a x_j \bmod 2^{2^j}$ |
|---|---|---|---|
| 0 | $2$ | 1 | 1 |
| 1 | $4$ | 3 | 1 |
| 2 | $16$ | 11 | 1 |
| 3 | $256$ | 107 | 1 |
| 4 | $65536$ | 39531 | 1 |
| 5 | $2^{32}$ | 2021759595 | 1 |

Each value is the reduction of the next, as it must be: $11 \bmod 4 = 3$, $107 \bmod 16 = 11$, $39531 \bmod 256 = 107$. So five steps, each with two multiplications and a subtraction modulo $2^{32}$, give the inverse $2021759595$ of $1000003$ with no division at all, while the algorithm above needs $11$ divisions of $32$-bit numbers on the pair $(2^{32}, 1000003)$, and a division is slower than a multiplication on most machines.

### Examples

**Example P6.5.18 (a long expression reduced as it goes).** To find $7^5 \cdot 13 - 9^3 \bmod 11$ reduce at each step: $7^2 = 49 \equiv 5$, $7^4 \equiv 25 \equiv 3$, $7^5 \equiv 21 \equiv 10$; then $10 \cdot 13 \equiv 10 \cdot 2 = 20 \equiv 9$; and $9^3 = 729 \equiv 3$ since $9 \equiv -2$ and $-8 \equiv 3$. So the value is $9 - 3 = 6$. The direct computation $7^5 \cdot 13 - 9^3 = 16807 \cdot 13 - 729 = 217762$ has $217762 = 19796 \cdot 11 + 6$, in agreement.

**Example P6.5.19 (division is multiplication by the inverse).** To solve $7x \equiv 3 \pmod{40}$ invert $7$ with the algorithm. The rows are $(40, 0), (7, 1), (5, -5), (2, 6), (1, -17), (0, 40)$, so $7^{-1} \equiv -17 \equiv 23$ and $x \equiv 3 \cdot 23 = 69 \equiv 29$. The check is $7 \cdot 29 = 203 = 5 \cdot 40 + 3$.

**Example P6.5.20 (the units of a small modulus, by the table).** Modulo $15$ the algorithm finds an inverse for each of $1, 2, 4, 7, 8, 11, 13, 14$ and the message $g > 1$ for $3, 5, 6, 9, 10, 12$. The inverses are $1, 8, 4, 13, 2, 11, 7, 14$, so $2$ and $8$, $7$ and $13$ are paired, and $1, 4, 11, 14$ are their own inverses. Four self-inverse units modulo $15$ contrast with the two modulo a prime, a difference that Section 5.2 explains.

### Exercises

Exercises 1 to 3 are hand runs of the inverse algorithm and of the linear congruence theorem. Exercises 4 and 7 test the proof of the size of the cofactors, and Exercise 5 adds an unexpected case to it. Exercises 6, 8 and 9 work with the machine modulus $2^w$ and with Newton's iteration, and Exercise 10 uses the tricks of this section in a small cryptographic setting.

1. [10] Find the inverse of $29$ modulo $100$, giving the table of the algorithm, and check the result.
2. [15] Solve $14x \equiv 21 \pmod{35}$ and $14x \equiv 20 \pmod{35}$, listing all solutions modulo $35$.
3. [M20] Show that $a x \equiv b \pmod n$ with $\gcd(a, n) = 1$ has exactly one solution modulo $n$, and use Theorem P6.3.17 to explain why $x \mapsto ax$ permutes $\mathbb{Z}/n$ in this case. What does $x \mapsto ax$ do when $\gcd(a, n) = g > 1$?
4. [12] Run the inverse algorithm on $a = 1$ and on $a = n - 1$. Show that the table has two passes or one, and find the inverse in each case.
5. [M20] The proposition on the size of the cofactors gives $|t_L| \le n/(2g)$. Show that for each odd $n \ge 3$ the choice $a = 2$ gives $|t_L| = (n-1)/2$, so that the bound is nearly attained, and write out the table for $n = 11$.
6. [M22] Prove that $a^2 \equiv 1 \pmod 8$ for each odd $a$. Deduce that $x_0 = a$ is already correct modulo $8$ in Newton's iteration for the inverse modulo $2^w$, and count how many steps this saves for $w = 64$.
7. [M25] Show that the number of divisions of the inverse algorithm for $(a, n)$ is the length of the continued fraction expansion of $n/a$ (see Chapter 4, Section 4.2), and give $t_L$ in terms of its convergents. Check with $n = 3120$ and $a = 17$.
8. [M28] Let $n \ge 2$. Show that for a unit $a$ modulo $n$ the iteration $x_{j+1} = x_j (2 - a x_j)$ with $x_0$ an inverse of $a$ modulo $n$ computes the inverse of $a$ modulo $n^{2^j}$. Use it to find the inverse of $7$ modulo $10^4$ from the inverse of $7$ modulo $10$.
9. [M25] Let $a$ be odd with $a - 1 = 2^v c$, $c$ odd. Show that Newton's iteration from $x_0 = 1$ gives $a x_j \equiv 1 \pmod{2^{v 2^j}}$, and that the sequence modulo $2^w$ is constant from the first $j$ with $v 2^j \ge w$ on. For $a = 12345$ and $w = 16$ find $v$ and the least such $j$, and compare it with the bound $\lceil \log_2 w \rceil$ of the theorem.
10. [M20] A program must invert $k$ residues modulo a prime $p$, with $k$ of the order of $1000$. Compare the cost of inverting each residue by the algorithm, by Fermat's theorem $a^{p-2}$ (Section 5.3), and by the method of the proposition on many inverses, measuring the cost in multiplications and counting a division as one multiplication; take $p \approx 2^{31}$.

### Lean

Mathlib has the ring `ZMod n` and the unit group `(ZMod n)ˣ`, the extended algorithm on natural numbers (`Nat.xgcd`, with `Nat.gcd_eq_gcd_ab`), and the inverse in `ZMod n`, with `ZMod.mul_inv_eq_gcd` showing that $a \cdot a^{-1}$ is $\gcd(a, n)$ in general and $1$ when $a$ is a unit. The linear congruence theorem and the bound on the cofactors are not stated in the project; the bound concerns the intermediate numbers of one particular algorithm, which a Lean file would have to define step by step, and it does not change what the inverse is. The Newton iteration is likewise not stated; its proof above is the one line $\varepsilon_{j+1} = \varepsilon_j^2$, which is an identity of commutative rings.

### Notes and history

The extended Euclidean algorithm for the inverse is the standard method in every text that treats computation modulo $n$; `Sho09` develops it with the linear congruences in its chapter on congruences, and `GaGe13` treats the same material for a general Euclidean domain. TAOCP uses it in Section 4.3.2 to invert the moduli of a residue system and in Section 3.2.1.2 for the multipliers of a generator. The bound $|t_L| \le n/(2g)$ is the usual one, and the proof by the sign pattern of the cofactors is the one used for continuants in Chapter 12 of P2. Inverting a list of residues with a single inversion is attributed to Peter Montgomery, who used it in elliptic curve factoring programs. The doubling of correct bits in the iteration for the inverse modulo $2^w$ is the observation that Newton's method for a reciprocal squares its error; it is the case of the lifting of roots that goes back to Hensel, and Section 5.3 proves the general lifting theorem.
