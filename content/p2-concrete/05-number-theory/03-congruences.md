---
title: Congruences
sources: [GKP94, Knu97]
reads_with: [GKP94:4.5, GKP94:4.6, GKP94:4.7]
requires: [P1, P2.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Congruences

### Statement

A clock ignores whole turns: only the remainder modulo $12$ matters. A congruence is the exact form of this idea, an equation that holds up to a multiple of a fixed modulus, and it lets one add, multiply and solve while keeping only remainders. Section 1.2.4 of TAOCP defines it by eq. 1.2.4(5) and states four laws, A to D. The modulus $m$ is a positive integer.

**Definition P2.5.44 (congruence).** Let $m \ge 1$. Two integers $a$ and $b$ are congruent modulo $m$ when $m \mid a - b$. The notation is $a \equiv b \pmod{m}$. The number $m$ is the modulus.

**Example P2.5.45.** $38 \equiv 3 \pmod{7}$, since $38 - 3 = 35 = 5 \cdot 7$. Also $-4 \equiv 3 \pmod{7}$, since $-4 - 3 = -7$. But $38 \not\equiv 4 \pmod{7}$, since $34$ is not a multiple of $7$.

**Example P2.5.46.** Modulo $2$, the integers fall into two classes: $a \equiv 0$ for even $a$ and $a \equiv 1$ for odd $a$. Modulo $1$, all integers are congruent, since $1$ divides each difference. A clock shows the hour modulo $12$: $9$ hours after $7$ o'clock it is $4$ o'clock, since $16 \equiv 4 \pmod{12}$.

The definition above speaks of divisibility and TAOCP's of remainders; the two agree, and every integer is congruent to exactly one remainder.

**Lemma P2.5.47 (two forms of the definition).** $a \equiv b \pmod{m}$ if and only if $a \bmod m = b \bmod m$. In particular $a \equiv a \bmod m \pmod{m}$, and each integer is congruent to exactly one of $0, 1, \dots, m - 1$.

Lean: `Nat.ModEq`, defined by $a \bmod n = b \bmod n$, and `Nat.modEq_iff_dvd` in Mathlib.

*Proof.* Write $a = qm + r$ and $b = q'm + r'$ with remainders $r = a \bmod m$ and $r' = b \bmod m$ in $[0, m)$. Then $a - b = (q - q')m + (r - r')$. So $m \mid a - b$ if and only if $m \mid r - r'$. Since $|r - r'| < m$, this holds if and only if $r = r'$. $\square$

The second form is the definition of eq. 1.2.4(5). TAOCP states it for real $a$, $b$ and $m$, with the $\bmod$ of Section 4.3. For integers the two forms agree, by the lemma, and the rest of this chapter uses integers only.

**Theorem P2.5.48 (an equivalence relation).** Congruence modulo $m$ is reflexive, symmetric and transitive: $a \equiv a$; if $a \equiv b$, then $b \equiv a$; if $a \equiv b$ and $b \equiv c$, then $a \equiv c$, all modulo $m$.

Lean: `Nat.ModEq.refl`, `Nat.ModEq.symm` and `Nat.ModEq.trans` in Mathlib.

*Proof.* $m \mid 0$; if $m \mid a - b$, then $m \mid b - a$; if $m \mid a - b$ and $m \mid b - c$, then $m \mid (a - b) + (b - c) = a - c$. $\square$

The classes of the relation are the residue classes modulo $m$. By the lemma there are exactly $m$ of them, one for each remainder.

Law A makes calculation modulo $m$ legitimate: congruence is compatible with arithmetic.

**Theorem P2.5.49 (Law A: addition and multiplication).** If $a \equiv b$ and $x \equiv y \pmod{m}$, then
$$a + x \equiv b + y, \qquad a - x \equiv b - y, \qquad ax \equiv by \pmod{m}.$$
Hence $a^n \equiv b^n \pmod{m}$ for each $n \ge 0$.

Lean: `Nat.ModEq.add`, `Nat.ModEq.mul` and `Nat.ModEq.pow` in Mathlib; `Int.ModEq.sub` for the difference.

*Proof.* Write each congruence as a divisibility. Let $a - b = km$ and $x - y = lm$. Then $(a \pm x) - (b \pm y) = (k \pm l)m$. For the product,
$$ax - by = a(x - y) + (a - b)y = (al + ky)m.$$
The rule for powers follows by induction on $n$ from the rule for products. $\square$

Division is the delicate operation: a factor can be cancelled from a congruence when it is coprime to the modulus.

**Theorem P2.5.50 (Law B: cancellation).** If $ax \equiv by$ and $a \equiv b \pmod{m}$, and if $a \perp m$, then $x \equiv y \pmod{m}$.

Lean: `Nat.ModEq.cancel_left_div_gcd` in Mathlib, in the general form: from $ca \equiv cb \pmod{m}$ it gives $a \equiv b \pmod{m / \gcd(m, c)}$.

*Proof.* By Law A, $by \equiv ay$, so $ax \equiv ay$, that is $m \mid a(x - y)$. Since $a \perp m$, the corollary of Section 5.1 on cancelling a coprime factor gives $m \mid x - y$. $\square$

Law C scales the modulus.

**Theorem P2.5.51 (Law C: scaling the modulus).** Let $n \ne 0$. Then $a \equiv b \pmod{m}$ if and only if $an \equiv bn \pmod{m|n|}$.

Lean: `Nat.ModEq.mul_left_cancel_iff'` in Mathlib.

*Proof.* $m \mid a - b$ if and only if $m|n| \mid (a - b)|n|$, since $n \ne 0$ can be cancelled in $(a - b)|n| = k m |n|$. And $(a - b)|n| = \pm(an - bn)$. $\square$

TAOCP states Law C with the modulus $mn$ for each $n \ne 0$, since its congruence allows a negative modulus. This chapter keeps the modulus positive, so it writes $m|n|$.

Law D splits a modulus into coprime parts.

**Theorem P2.5.52 (Law D: splitting the modulus).** Let $r \perp s$. Then $a \equiv b \pmod{rs}$ if and only if $a \equiv b \pmod{r}$ and $a \equiv b \pmod{s}$.

Lean: `Nat.modEq_and_modEq_iff_modEq_mul` in Mathlib.

*Proof.* If $rs \mid a - b$, then $r \mid a - b$ and $s \mid a - b$. For the other direction, let $a - b = kr$ with $s \mid kr$. Since $s \perp r$, the corollary of Section 5.1 gives $s \mid k$, so $rs \mid kr = a - b$. $\square$

When can one undo a multiplication by $a$ modulo $m$? The answer is an inverse.

**Definition P2.5.53 (inverse modulo m).** An inverse of $a$ modulo $m$ is an integer $a'$ with $a a' \equiv 1 \pmod{m}$.

**Example P2.5.54.** Modulo $7$, the inverse of $3$ is $5$, since $3 \cdot 5 = 15 = 2 \cdot 7 + 1$. The inverses of $1, 2, 3, 4, 5, 6$ modulo $7$ are $1, 4, 5, 2, 3, 6$. Each nonzero class modulo $7$ has an inverse.

**Example P2.5.55.** Not every class has one. Modulo $12$, the number $4$ has no inverse. The products $4a$ are $0, 4, 8, 12, 16, \dots$, and modulo $12$ they are always $0$, $4$ or $8$, never $1$. The classes with inverses modulo $12$ are $1, 5, 7, 11$, and each is its own inverse: $5^2 = 25$, $7^2 = 49$, $11^2 = 121$ are all $\equiv 1$. These are the classes coprime to $12$, as the next theorem explains.

**Theorem P2.5.56 (existence of inverses).** The integer $a$ has an inverse modulo $m$ if and only if $a \perp m$. The inverse is unique modulo $m$, and the extended algorithm of Section 5.1 computes it.

Lean: `ZMod.coe_mul_inv_eq_one` and `ZMod.unitOfCoprime` in Mathlib.

*Proof.* If $a \perp m$, Bézout gives $a a' + m b = 1$, so $a a' \equiv 1$. If $a a' \equiv 1$, then $a a' + m b = 1$ for some $b$, and each common divisor of $a$ and $m$ divides $1$. If $a a' \equiv 1 \equiv a a''$, then Law B, with $a \perp m$, gives $a' \equiv a''$. $\square$

The general linear congruence $ax \equiv b$ reduces to an inverse after dividing out $\gcd(a, m)$, and the number of solutions depends on that gcd.

**Theorem P2.5.57 (linear congruences).** Let $d = \gcd(a, m)$. The congruence $ax \equiv b \pmod{m}$ has a solution if and only if $d \mid b$. In that case it has exactly $d$ solutions modulo $m$. They are
$$x \equiv x_0 + k \frac{m}{d} \pmod{m}, \qquad k = 0, 1, \dots, d - 1,$$
where $x_0$ is any one solution.

Lean: not yet stated as one theorem; the parts are `Nat.ModEq.cancel_left_div_gcd` and `ZMod.coe_mul_inv_eq_one`.

*Proof.* See the proof section. $\square$

The Chinese remainder theorem says that congruences to coprime moduli do not interfere.

**Theorem P2.5.58 (Chinese remainder theorem).** Let $m_1, \dots, m_k$ be positive and pairwise coprime, and let $M = m_1 m_2 \cdots m_k$. For all integers $a_1, \dots, a_k$, the system
$$x \equiv a_1 \pmod{m_1}, \quad \dots, \quad x \equiv a_k \pmod{m_k}$$
has a solution, and the solution is unique modulo $M$.

Lean: `Nat.chineseRemainder` for two moduli and `Nat.chineseRemainderOfList` for a list in Mathlib; `ZMod.chineseRemainder` states the ring isomorphism $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$.

*Proof.* See the proof section. $\square$

### Proof

**Linear congruences.** Divide the congruence by $d$ and multiply by an inverse. First let $d \mid b$. Write $a = d a_1$, $b = d b_1$ and $m = d m_1$. Then $a_1 \perp m_1$, as in the proof of the gcd times the lcm in Section 5.1. By Law C with $n = d$,
$$ax \equiv b \pmod{m} \iff a_1 x \equiv b_1 \pmod{m_1}.$$
Since $a_1 \perp m_1$, the number $a_1$ has an inverse $a_1'$ modulo $m_1$. Multiply by it (Law A), and in the other direction multiply by $a_1$: the congruence holds if and only if $x \equiv a_1' b_1 \pmod{m_1}$. So the solutions form one class $x_0 + m_1 \mathbb{Z}$ modulo $m_1$. Modulo $m = d m_1$ this class splits into the $d$ classes $x_0 + k m_1$ for $0 \le k < d$. They are different modulo $m$, since the differences $(k - k') m_1$ with $0 < |k - k'| < d$ are not multiples of $d m_1$.

Now let $d \nmid b$. If $ax \equiv b$, then $b = ax - lm$ for some $l$, and $d$ divides the right side. So no solution exists.

**The Chinese remainder theorem.** Uniqueness. If $x$ and $y$ both solve the system, then $x \equiv y \pmod{m_j}$ for each $j$. Law D, applied $k - 1$ times, joins these congruences to $x \equiv y \pmod{M}$. Each step is allowed: $m_1 \cdots m_{j-1}$ is coprime to $m_j$, since a prime divisor of the product divides one of the factors $m_i$ by Euclid's lemma, and $m_i \perp m_j$.

Existence. Build, for each $j$, a number that is $1$ modulo $m_j$ and $0$ modulo the other moduli, and weight it by $a_j$. Put $M_j = M / m_j$. Then $M_j \perp m_j$, by the same argument. Let $M_j'$ be an inverse of $M_j$ modulo $m_j$. Put
$$x = a_1 M_1 M_1' + a_2 M_2 M_2' + \cdots + a_k M_k M_k'.$$
Modulo $m_j$, each term with $i \ne j$ is $\equiv 0$, since $m_j \mid M_i$. The term with $i = j$ is $\equiv a_j \cdot 1$. So $x \equiv a_j \pmod{m_j}$ for each $j$.

There is also a short proof of existence by counting. The map from the classes modulo $M$ to the lists of classes modulo $m_1, \dots, m_k$ is one to one, by uniqueness. Both sets have $M$ elements. A one to one map between two finite sets of the same size is onto, so each list of classes is reached. This proof gives no formula for $x$.

### Examples

**Example P2.5.59.** The inverse of $23$ modulo $37$ comes from the extended algorithm. Section 5.1 gave $5 \cdot 1517 - 8 \cdot 943 = 41$. Divide by $41$: $5 \cdot 37 - 8 \cdot 23 = 1$. So $23 \cdot (-8) \equiv 1 \pmod{37}$, and the inverse is $-8 \equiv 29$. Check: $23 \cdot 29 = 667 = 18 \cdot 37 + 1$.

**Example P2.5.60.** Solve $35x \equiv 14 \pmod{91}$. Here $d = \gcd(35, 91) = 7$ and $7 \mid 14$, so there are $7$ solutions modulo $91$. Divide by $7$: $5x \equiv 2 \pmod{13}$. The inverse of $5$ modulo $13$ is $8$, since $40 = 3 \cdot 13 + 1$. So $x \equiv 16 \equiv 3 \pmod{13}$. The solutions modulo $91$ are
$$x \equiv 3, 16, 29, 42, 55, 68, 81 \pmod{91}.$$
Check one: $35 \cdot 3 = 105 = 91 + 14$.

**Example P2.5.61.** Solve $x \equiv 2 \pmod{5}$, $x \equiv 3 \pmod{7}$, $x \equiv 4 \pmod{9}$. The moduli are pairwise coprime, and $M = 315$. Then $M_1 = 63$, $M_2 = 45$, $M_3 = 35$. The inverses: $63 \equiv 3 \pmod{5}$ has inverse $2$; $45 \equiv 3 \pmod{7}$ has inverse $5$; $35 \equiv 8 \pmod{9}$ has inverse $8$. So
$$x \equiv 2 \cdot 63 \cdot 2 + 3 \cdot 45 \cdot 5 + 4 \cdot 35 \cdot 8 = 252 + 675 + 1120 = 2047 \equiv 157 \pmod{315}.$$
Check: $157 = 31 \cdot 5 + 2 = 22 \cdot 7 + 3 = 17 \cdot 9 + 4$.

**Example P2.5.62.** Casting out nines. Since $10 \equiv 1 \pmod{9}$, Law A gives $10^k \equiv 1$, and a number is congruent modulo $9$ to the sum of its decimal digits. So $123456789 \equiv 45 \equiv 0 \pmod{9}$. In the same way $10 \equiv -1 \pmod{11}$, and a number is congruent modulo $11$ to the alternating sum of its digits, starting with the units digit: $918082 \equiv 2 - 8 + 0 - 8 + 1 - 9 = -22 \equiv 0 \pmod{11}$, and indeed $918082 = 11 \cdot 83462$.

**Example P2.5.63.** Cancellation fails without the coprime condition. From $6x \equiv 6y \pmod{9}$ one may not cancel $6$ to get $x \equiv y \pmod{9}$: for $x = 3$ and $y = 0$, both sides are $18 \equiv 0$ and $0$. Law C with $n = 3$ turns $6x \equiv 6y \pmod{9}$ into $2x \equiv 2y \pmod{3}$, and Law B with $2 \perp 3$ then gives $x \equiv y \pmod{3}$. This is the general rule of the Lean statement of Law B: the modulus $9$ becomes $9 / \gcd(9, 6) = 3$.

### Exercises

Exercises 1, 2 and 6 apply the laws to numbers and to all primes. Exercises 3, 4 and 5 run the algorithms by hand: an inverse, a linear congruence and a Chinese remainder system. Exercises 7 and 8 test the proofs, the second by placing Law D inside a statement about the lcm.

1. [10] Decide, with a reason, whether $1000 \equiv -1 \pmod{7}$ and whether $2^{10} \equiv 1 \pmod{11}$.
2. [M15] Prove that $p^2 \equiv 1 \pmod{24}$ for each prime $p > 3$.
3. [15] Find the inverse of $17$ modulo $60$ with the extended algorithm.
4. [20] Find all solutions of $91x \equiv 35 \pmod{154}$.
5. [20] Find the least positive $x$ with $x \equiv 1 \pmod{4}$, $x \equiv 2 \pmod{9}$ and $x \equiv 3 \pmod{25}$.
6. [M18] Since $1001 = 7 \cdot 11 \cdot 13$, show that a number is congruent modulo $1001$ to the alternating sum of its blocks of three decimal digits, from the right. Use this to find $123456789$ modulo $7$, $11$ and $13$.
7. [M22] Prove that $x^2 \equiv 1 \pmod{p}$ has only the solutions $x \equiv \pm 1$ for a prime $p$. Then find all solutions of $x^2 \equiv 1 \pmod{105}$.
8. [M24] Prove that $a \equiv b \pmod{r}$ and $a \equiv b \pmod{s}$ hold together if and only if $a \equiv b \pmod{\operatorname{lcm}(r, s)}$. Show that Law D is a special case.

### Lean

Mathlib has two views of congruence. For natural numbers and integers a congruence is a relation defined by equal remainders, with a theorem that gives divisibility of the difference. Laws A, C and D are library theorems for it, and Law B appears in a stronger form that divides the modulus by the gcd of the modulus and the cancelled factor, as in Example P2.5.63.

The other view is the ring of residue classes modulo $n$, where a congruence is an equation and a coprime element has an inverse. The Chinese remainder theorem exists in both views, as a function that returns a solution and as a ring isomorphism between the classes modulo $mn$ and pairs of classes. TAOCP's congruence for real numbers, eq. 1.2.4(5), is defined in the TAOCP project through its version of $\bmod$, and for an integer and a natural modulus it reduces to integer congruence.

### Notes and history

Gauss introduced the sign $\equiv$ and the word "modulus" in the *Disquisitiones Arithmeticae* of 1801. The Chinese remainder theorem is older by far: a problem of the kind of Example P2.5.61 is in the *Sunzi Suanjing*, a Chinese text of about the fourth or fifth century. Qin Jiushao gave a general method in 1247.

TAOCP uses congruences in many places. The random number generators of Section 3.2.1 are defined by $X_{n+1} = (aX_n + c) \bmod m$, and their period depends on Laws A to D. Section 4.3.2 does arithmetic on large numbers by the Chinese remainder theorem: it keeps a number as its residues modulo several coprime moduli, and then it adds and multiplies each residue on its own. Section 4.5.2 computes inverses by the extended algorithm.
