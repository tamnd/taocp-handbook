---
title: Divisibility and the greatest common divisor
sources: [GKP94, Knu97]
reads_with: [GKP94:4.1]
requires: [P1, P2.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Divisibility and the greatest common divisor

### Statement

Which factors do two integers have in common, and how can the largest one be found without factoring either number? The first tool is the relation "divides", and the second is division with remainder, which says how far a number is from being a multiple of another. From these come the greatest common divisor, a procedure that finds it (Euclid's algorithm), and a form of that procedure that writes the divisor as a sum of multiples of the two inputs. All letters stand for integers.

**Definition P2.5.1 (divisor).** An integer $a$ divides an integer $b$ when $b = ak$ for some integer $k$. The notation is $a \mid b$. Then $a$ is a divisor of $b$, and $b$ is a multiple of $a$. When $a$ does not divide $b$, the notation is $a \nmid b$.

**Example P2.5.2.** $7 \mid 91$, since $91 = 7 \cdot 13$. Also $-7 \mid 91$, since $91 = (-7)(-13)$, so divisors come in pairs of opposite sign. But $7 \nmid 100$: the multiples of $7$ near $100$ are $98$ and $105$, and $100$ is neither of them. The divisors of $12$ are $\pm 1$, $\pm 2$, $\pm 3$, $\pm 4$, $\pm 6$ and $\pm 12$.

**Example P2.5.3.** Zero needs a word of care. Each integer $a$ divides $0$, since $0 = a \cdot 0$. In the other direction, $0 \mid b$ only when $b = 0$, since $0 \cdot k = 0$ for each $k$. So $0$ is a multiple of every integer, and the only multiple of $0$ is $0$ itself.

The relation obeys a few rules that every later proof uses without comment.

**Lemma P2.5.4 (rules of divisibility).** For all integers $a$, $b$, $c$, $x$ and $y$:

- (i) $a \mid a$;
- (ii) if $a \mid b$ and $b \mid c$, then $a \mid c$;
- (iii) if $a \mid b$ and $a \mid c$, then $a \mid bx + cy$;
- (iv) if $a \mid b$ and $b \ne 0$, then $|a| \le |b|$;
- (v) if $a \mid b$ and $b \mid a$, then $|a| = |b|$.

Lean: `dvd_refl`, `dvd_trans`, `Dvd.dvd.linear_comb`, `Nat.le_of_dvd` and `Nat.dvd_antisymm` in Mathlib and the Lean core.

*Proof.* (i) $a = a \cdot 1$. (ii) If $b = ak$ and $c = bl$, then $c = a(kl)$. (iii) If $b = ak$ and $c = al$, then $bx + cy = a(kx + ly)$. (iv) If $b = ak$ and $b \ne 0$, then $k \ne 0$, so $|k| \ge 1$ and $|b| = |a||k| \ge |a|$. (v) If $a = 0$, then $b = 0$, since $a \mid b$ means $b = 0 \cdot k$. If $a \ne 0$, then $b \ne 0$ in the same way, and (iv) gives $|a| \le |b|$ and $|b| \le |a|$. $\square$

When $a$ is not a multiple of $m$, it still lies between two consecutive multiples of $m$, and the gap to the lower one is the remainder.

**Theorem P2.5.5 (division with remainder).** Let $a$ and $m$ be integers with $m > 0$. There is exactly one pair of integers $q$ and $r$ with
$$a = qm + r, \qquad 0 \le r < m.$$
The pair is $q = \lfloor a/m \rfloor$ and $r = a \bmod m$.

Lean: `Int.mul_ediv_add_emod`, `Int.emod_nonneg` and `Int.emod_lt_of_pos` in the Lean core.

*Proof.* Existence. Put $q = \lfloor a/m \rfloor$ and $r = a - qm = a \bmod m$. The floor satisfies $q \le a/m < q + 1$. Multiply by $m > 0$: $qm \le a < qm + m$. Subtract $qm$: $0 \le r < m$. Uniqueness. Let $a = qm + r = q'm + r'$ with both remainders in $[0, m)$. Then $m(q - q') = r' - r$, and $|r' - r| < m$. A multiple of $m$ with absolute value less than $m$ is $0$. So $r = r'$, and then $q = q'$. $\square$

The numbers $q$ and $r$ are the quotient and the remainder. Section 4.3 studied $a \bmod m$ for real $a$ and $m$; here only integers occur.

Now to the main object. Two integers that are not both zero have only finitely many common divisors, so one of them is largest.

**Definition P2.5.6 (greatest common divisor).** Let $m$ and $n$ be integers that are not both $0$. Their greatest common divisor $\gcd(m, n)$ is the largest integer that divides both $m$ and $n$. Put $\gcd(0, 0) = 0$.

**Example P2.5.7.** The positive divisors of $84$ are $1, 2, 3, 4, 6, 7, 12, 14, 21, 28, 42, 84$. Those of $120$ are $1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 30, 40, 60, 120$. The common ones are $1, 2, 3, 4, 6, 12$. So $\gcd(84, 120) = 12$.

**Example P2.5.8.** For $n \ne 0$, $\gcd(n, 0) = |n|$, because each integer divides $0$ and the largest divisor of $n$ is $|n|$. Also $\gcd(m, n) = \gcd(n, m) = \gcd(-m, n)$, because $m$ and $-m$ have the same divisors. And $1$ always divides both numbers, so $\gcd(m, n) \ge 1$ when $m$ and $n$ are not both $0$.

The next lemma is the reason Euclid's algorithm works: replacing $m$ by its remainder modulo $n$ changes the pair but not its common divisors.

**Lemma P2.5.9 (the step of Euclid).** Let $n > 0$. An integer $d$ divides both $m$ and $n$ if and only if $d$ divides both $n$ and $m \bmod n$. Hence
$$\gcd(m, n) = \gcd(n, m \bmod n).$$

Lean: `Nat.gcd_rec` in the Lean core, in the form $\gcd(m, n) = \gcd(n \bmod m, m)$.

*Proof.* Write $m = qn + r$ with $r = m \bmod n$. If $d \mid m$ and $d \mid n$, then $d \mid m - qn = r$ by rule (iii). If $d \mid n$ and $d \mid r$, then $d \mid qn + r = m$ by the same rule. So the two pairs have the same common divisors and the same largest common divisor. $\square$

Applying the lemma repeatedly shrinks the numbers until one of them is $0$.

**Algorithm P2.5.10 (Euclid).** The input is two integers $m \ge 0$ and $n \ge 0$. The output is $\gcd(m, n)$.

```text
gcd(m, n):
    while n != 0:
        (m, n) := (n, m mod n)
    return m
```

Lean: `Nat.gcd` in the Lean core.

*Proof.* The loop keeps $\gcd(m, n)$ fixed by the step of Euclid, and it shrinks $n$, since $m \bmod n < n$. A strictly decreasing sequence of nonnegative integers is finite, so the loop stops. At the end $n = 0$, and $\gcd(m, 0) = m$. $\square$

The algorithm gives more than the value of the gcd. With a little bookkeeping it writes the gcd as a combination of the two inputs, and that fact is what makes the gcd useful.

**Theorem P2.5.11 (Bézout's identity).** For all integers $m$ and $n$, there are integers $a$ and $b$ with
$$am + bn = \gcd(m, n).$$
Each common divisor of $m$ and $n$ divides $\gcd(m, n)$. When $m$ and $n$ are not both $0$, the value $\gcd(m, n)$ is the least positive integer of the form $am + bn$.

Lean: `Nat.gcd_eq_gcd_ab` and `Nat.dvd_gcd` in Mathlib and the Lean core.

*Proof.* The extended algorithm below finds $a$ and $b$. If $d \mid m$ and $d \mid n$, then $d \mid am + bn = \gcd(m, n)$ by rule (iii). The proof section also gives a proof that uses no algorithm. $\square$

**Algorithm P2.5.12 (extended Euclid).** The input is two integers $m \ge 0$ and $n \ge 0$. The output is $g = \gcd(m, n)$ and integers $a$ and $b$ with $am + bn = g$. The algorithm keeps two rows $(r, a, b)$, each with the property $r = am + bn$.

```text
xgcd(m, n):
    (r0, a0, b0) := (m, 1, 0)
    (r1, a1, b1) := (n, 0, 1)
    while r1 != 0:
        q := floor(r0 / r1)
        (r0, a0, b0, r1, a1, b1) := (r1, a1, b1, r0 - q*r1, a0 - q*a1, b0 - q*b1)
    return (r0, a0, b0)
```

Lean: `Nat.xgcd` in Mathlib.

*Proof.* The idea is that the property $r = am + bn$ is linear, so it survives subtraction of rows. The column $r$ runs exactly as $(m, n)$ runs in Euclid's algorithm, so it stops with $r_0 = \gcd(m, n)$. The new row is the old row $0$ minus $q$ times the old row $1$, so the property passes from the old rows to the new one. $\square$

Two integers whose gcd is $1$ have no common factor at all, and this case is so common that it gets a name.

**Definition P2.5.13 (relatively prime).** Two integers $m$ and $n$ are relatively prime, or coprime, when $\gcd(m, n) = 1$. The notation of GKP94 and of TAOCP is $m \perp n$.

**Example P2.5.14.** $8 \perp 15$, since the positive divisors of $8$ are $1, 2, 4, 8$, and only $1$ of them divides $15$. But $15 \not\perp 21$, since $3$ divides both.

**Example P2.5.15.** For each $n$, $n \perp n + 1$. A common divisor $d$ divides $(n + 1) - n = 1$, so $d = \pm 1$. Also $1 \perp n$ for each $n$, and $0 \perp n$ only for $n = \pm 1$.

Coprimality allows a factor to be cancelled from a divisibility, which is the form in which Bézout's identity is used from here on.

**Corollary P2.5.16 (cancelling a coprime factor).** If $a \mid bc$ and $a \perp b$, then $a \mid c$.

Lean: `Nat.Coprime.dvd_of_dvd_mul_left` in the Lean core.

*Proof.* Bézout gives $xa + yb = 1$. Multiply by $c$: $c = xac + ybc$. The number $a$ divides $xac$, and it divides $ybc$ because $a \mid bc$. So $a \mid c$. $\square$

Common divisors have a mirror image, the common multiples, and the two are tied by a simple product.

**Definition P2.5.17 (least common multiple).** Let $m > 0$ and $n > 0$. Their least common multiple $\operatorname{lcm}(m, n)$ is the least positive integer that is a multiple of both $m$ and $n$.

**Example P2.5.18.** The positive multiples of $6$ are $6, 12, 18, 24, \dots$, and those of $10$ are $10, 20, 30, \dots$. The first common one is $30$, so $\operatorname{lcm}(6, 10) = 30$. Notice that $\gcd(6, 10) \cdot \operatorname{lcm}(6, 10) = 2 \cdot 30 = 60 = 6 \cdot 10$; the theorem below says this is no accident.

**Example P2.5.19.** Two extreme cases. If $m \mid n$, then $\operatorname{lcm}(m, n) = n$. If $m \perp n$, then $\operatorname{lcm}(m, n) = mn$. For instance $\operatorname{lcm}(8, 15) = 120$ and $\operatorname{lcm}(4, 12) = 12$.

**Theorem P2.5.20 (gcd times lcm).** For $m > 0$ and $n > 0$,
$$\gcd(m, n) \cdot \operatorname{lcm}(m, n) = mn,$$
and each common multiple of $m$ and $n$ is a multiple of $\operatorname{lcm}(m, n)$.

Lean: `Nat.gcd_mul_lcm` and `Nat.lcm_dvd` in the Lean core.

*Proof.* See the proof section. $\square$

### Proof

**Euclid's algorithm is correct and stops.** The idea is an invariant: the gcd of the pair does not change. Let $(m_0, n_0)$ be the input, and let $(m_j, n_j)$ be the pair after $j$ passes of the loop. The invariant is
$$\gcd(m_j, n_j) = \gcd(m_0, n_0).$$
It holds for $j = 0$. If it holds for $j$ and $n_j \ne 0$, then the next pair is $(n_j, m_j \bmod n_j)$, and the step of Euclid says that this pair has the same gcd. So the invariant holds for $j + 1$. Next, $n_{j+1} = m_j \bmod n_j < n_j$. The values $n_0 > n_1 > n_2 > \cdots$ are nonnegative integers, so there are at most $n_0 + 1$ of them, and the loop stops. It stops at a pass $t$ with $n_t = 0$. Then the output is $m_t = \gcd(m_t, 0) = \gcd(m_0, n_0)$.

**A bound on the number of passes.** The count $n_0 + 1$ is very weak, and a much better bound comes from one fact: the remainder is less than half of the larger number. Let $m_0 \ge n_0 > 0$. If $0 < n \le m$, then $m \bmod n < m/2$. Indeed, if $n \le m/2$, then $m \bmod n < n \le m/2$. If $n > m/2$, then $\lfloor m/n \rfloor = 1$ and $m \bmod n = m - n < m/2$. Now look at two passes. They take $(m, n)$ to $(m \bmod n, \, n \bmod (m \bmod n))$, so the first entry of the pair falls from $m$ to less than $m/2$ in two passes, once $n \le m$. (After the first pass the pair always has $n < m$.) So after $2k + 1$ passes the first entry is at most $m_0 / 2^k$ or the loop has stopped. The first entry is a positive integer after each pass. So $1 \le m_0/2^k$ for each such $k$, and the number of passes is at most $2 \lg m_0 + 2$. Chapter 10 gives the exact worst case: consecutive Fibonacci numbers.

**Bézout's identity without the algorithm.** The idea is to look at the smallest positive combination of $m$ and $n$ and to show that it divides both. Let $m$ and $n$ be not both $0$. Let $S$ be the set of positive integers of the form $am + bn$. The set is not empty: it holds $m^2 + n^2$. By well ordering $S$ has a least element $g = am + bn$. Divide $m$ by $g$: $m = qg + r$ with $0 \le r < g$. Then
$$r = m - qg = (1 - qa)m + (-qb)n.$$
If $r > 0$, then $r \in S$ and $r < g$, which is false. So $r = 0$ and $g \mid m$. In the same way $g \mid n$. So $g$ is a common divisor, and $g \le \gcd(m, n)$. On the other side, $\gcd(m, n)$ divides $am + bn = g$, so $\gcd(m, n) \le g$ by rule (iv). Hence $g = \gcd(m, n)$. This proves all three claims of the theorem. The case $m = n = 0$ is trivial: $\gcd(0, 0) = 0 = 1 \cdot 0 + 1 \cdot 0$.

**The extended algorithm is correct.** The idea is again an invariant, now for the coefficients. Write the two rows after $j$ passes as $(r_0, a_0, b_0)$ and $(r_1, a_1, b_1)$. The invariant is
$$r_0 = a_0 m + b_0 n, \qquad r_1 = a_1 m + b_1 n.$$
It holds at the start, since $m = 1 \cdot m + 0 \cdot n$ and $n = 0 \cdot m + 1 \cdot n$. A pass replaces row $0$ by row $1$, and row $1$ by row $0$ minus $q$ times row $1$. A difference of two rows with the property has the property, since the property is linear. So the invariant holds after each pass. The column $r$ changes as $(m, n)$ changes in Euclid's algorithm, since $r_0 - q r_1 = r_0 \bmod r_1$ when $q = \lfloor r_0 / r_1 \rfloor$. So the loop stops, and at the end $r_0 = \gcd(m, n) = a_0 m + b_0 n$.

**The gcd times the lcm.** The idea is to remove the gcd from both numbers and see what is left. Let $g = \gcd(m, n)$ and write $m = g m'$ and $n = g n'$. Then $m' \perp n'$: a common divisor $d > 1$ of $m'$ and $n'$ would make $gd$ a common divisor of $m$ and $n$ larger than $g$. Put $L = g m' n' = m n' = m' n$. It is a common multiple of $m$ and $n$. Let $c$ be any common multiple, $c = m u = n v$. Then $g m' u = g n' v$, so $m' u = n' v$. Hence $n' \mid m' u$, and since $n' \perp m'$, the corollary gives $n' \mid u$. Write $u = n' w$. Then $c = m n' w = L w$. So each common multiple is a multiple of $L$. In particular each positive common multiple is at least $L$, and $L = \operatorname{lcm}(m, n)$. Finally $g L = g \cdot g m' n' = mn$.

### Examples

**Example P2.5.21.** Euclid's algorithm on $m = 1517$ and $n = 943$. Each row shows the pair before a pass, the quotient and the new remainder.

| pass | $m$ | $n$ | $\lfloor m/n \rfloor$ | $m \bmod n$ |
|---|---|---|---|---|
| 1 | 1517 | 943 | 1 | 574 |
| 2 | 943 | 574 | 1 | 369 |
| 3 | 574 | 369 | 1 | 205 |
| 4 | 369 | 205 | 1 | 164 |
| 5 | 205 | 164 | 1 | 41 |
| 6 | 164 | 41 | 4 | 0 |

After six passes the pair is $(41, 0)$, so $\gcd(1517, 943) = 41$. Indeed $1517 = 37 \cdot 41$ and $943 = 23 \cdot 41$, and $37 \perp 23$. Five of the six quotients equal $1$. That is the slow case of the algorithm: the remainders shrink only by a little at each pass.

**Example P2.5.22.** The extended algorithm on the same input shows how the coefficients are carried. Each row is a triple $(r, a, b)$ with $r = 1517a + 943b$. Each new row is the row two places up minus $q$ times the row one place up.

| row | $q$ | $r$ | $a$ | $b$ |
|---|---|---|---|---|
| start 0 | | 1517 | 1 | 0 |
| start 1 | | 943 | 0 | 1 |
| 1 | 1 | 574 | 1 | -1 |
| 2 | 1 | 369 | -1 | 2 |
| 3 | 1 | 205 | 2 | -3 |
| 4 | 1 | 164 | -3 | 5 |
| 5 | 1 | 41 | 5 | -8 |
| 6 | 4 | 0 | -23 | 37 |

The output is the row with $r = 41$: $5 \cdot 1517 - 8 \cdot 943 = 7585 - 7544 = 41$. The last row is a check: $-23 \cdot 1517 + 37 \cdot 943 = -34891 + 34891 = 0$. Its entries are $\mp n/g$ and $\pm m/g$, here $-943/41 = -23$ and $1517/41 = 37$.

**Example P2.5.23.** The numbers $a$ and $b$ of Bézout are not unique. If $am + bn = g$, then also
$$(a + k n/g) m + (b - k m/g) n = g$$
for each integer $k$, because the added terms $kmn/g$ and $-kmn/g$ cancel. For $m = 1517$ and $n = 943$ the pairs are $(5 + 23k, -8 - 37k)$, for example $(28, -45)$ and $(-18, 29)$. The extended algorithm gives one pair with small entries.

**Example P2.5.24.** The corollary solves a linear equation in two unknowns. Find all integer solutions of $1517x = 943y$. Divide by $41$: $37x = 23y$. Then $37 \mid 23y$ and $37 \perp 23$, so $37 \mid y$. Write $y = 37t$. Then $x = 23t$. The solutions are $(x, y) = (23t, 37t)$ for integers $t$, and the least positive common multiple $1517 \cdot 23 = 943 \cdot 37 = 34891$ is $\operatorname{lcm}(1517, 943)$.

**Example P2.5.25.** The step of Euclid reappears in Section 1.2.8. Equation 1.2.8(9) says that $d$ divides $F_m$ and $F_n$ if and only if it divides $F_{m \bmod n}$ and $F_n$. Equation 1.2.8(8), the same claim with $F_{m+n}$ in place of $F_m$, is the step that leads to it. With the invariant of Euclid's algorithm this gives eq. 1.2.8(7): $\gcd(F_m, F_n) = F_{\gcd(m, n)}$. The argument is the proof of correctness above, with $F_m$ in place of $m$. Chapter 10 gives it in full.

### Exercises

Exercises 1 and 3 are hand runs of the two algorithms. Exercises 2 and 4 test the rules of divisibility and the step of Euclid on formulas. Exercise 6 is a coin problem about Bézout's identity, and Exercises 5 and 7 go further: three numbers instead of two, and a bound on the coefficients.

1. [10] Run Euclid's algorithm on $m = 2310$ and $n = 1001$. Give each pair and the result.
2. [M18] Find $\gcd(n^2 + 1, n + 1)$ for each integer $n \ge 0$.
3. [15] Run the extended algorithm on $m = 391$ and $n = 299$. Give integers $a$ and $b$ with $391a + 299b = \gcd(391, 299)$.
4. [M20] Prove that $\gcd(km, kn) = k \gcd(m, n)$ for each integer $k \ge 0$.
5. [M22] Prove that $\operatorname{lcm}(a, b, c) = abc / \gcd(ab, bc, ca)$ for positive $a$, $b$ and $c$. Show by an example that $\gcd(a, b, c) \cdot \operatorname{lcm}(a, b, c)$ need not equal $abc$.
6. [12] A machine takes coins of $6$ and $15$ units only. Which amounts from $0$ to $60$ can it take, with any number of coins of each kind? Which amounts can it take in general?
7. [M24] Let $m > n > 0$. Prove that the extended algorithm returns $a$ and $b$ with $|a| \le n/g$ and $|b| \le m/g$, where $g = \gcd(m, n)$.

### Lean

The Lean library proves the statements of this section for the natural numbers, with integer versions alongside. The gcd is defined by Euclid's algorithm itself, so the step of Euclid and the fact that every common divisor divides the gcd are library theorems; Mathlib adds the extended algorithm with Bézout's identity, the lcm with the product formula, and cancellation of a coprime factor.

Division with remainder on the integers in Lean agrees with the floor and the $\bmod$ of Chapter 4 when the divisor is positive, which is the only case used here. TAOCP's $x \bmod y$ for real arguments and for $y < 0$ is defined separately in the Lean notation file of the TAOCP project, with a proof that it agrees with the integer remainder when $x$ is an integer and $y$ a natural number.

Algorithm 1.1E is also written in TAOCP's step format in Lean, and the project proves that it terminates and that its output from $m$ and $n$ is the gcd. The proof of correctness in the proof section above is the argument that the Lean proof follows.

### Notes and history

Euclid's algorithm is in Book VII of Euclid's *Elements*, about 300 BC, in a form with subtraction in place of division. It is the first algorithm of TAOCP: Algorithm 1.1E, with the flow chart and the proof by induction of Section 1.1. Algorithm 1.2.1E is the extended algorithm, and Section 1.2.1 uses it as the main example of a proof by assertions on a flow chart. The bound on the number of passes is crude. Section 4.5.3 of TAOCP finds the exact worst case, a theorem of Lamé from 1844, and the average number of passes. Bézout's identity is named after Étienne Bézout, who proved the corresponding fact for polynomials in 1779. The identity for integers is older; Bachet gave it in 1624.

The proof of Bézout by the least element of a set is the usual one in modern texts. The proof by the algorithm is the one TAOCP prefers, since it gives $a$ and $b$ and a cost. The extended algorithm comes back in Section 4.5.2 of TAOCP, and in the computation of inverses in Section 5.3 of this chapter.
