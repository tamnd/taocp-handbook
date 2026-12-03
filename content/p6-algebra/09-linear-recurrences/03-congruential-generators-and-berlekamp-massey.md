---
title: Congruential generators and the Berlekamp-Massey algorithm
sources: [Knu97b, Sho09, LiNi97]
reads_with: [Sho09:18, LiNi97:8]
requires: [P1, P6.1, P6.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Congruential generators and the Berlekamp-Massey algorithm

### Statement

The linear congruential method computes each number from the one before it by a multiplication and an addition modulo $m$. The state is one residue, the number of states is $m$, and so no period can be longer than $m$. Whether a given multiplier and increment reach that bound turns out to depend only on the primes that divide $m$, and a multiplier that reaches it can still be poor, in a way that one number, its potency, measures. Behind both answers lies a linear recurrence, so the section ends by turning the question around: given the first terms of a sequence, find the shortest linear recurrence that produces them.

**Definition P6.9.59 (linear congruential generator).** Let $m \ge 2$ and let $a, c, X_0$ be integers with $0 \le a, c, X_0 < m$. The sequence $X_{n+1} = (aX_n + c) \bmod m$ is the linear congruential sequence with modulus $m$, multiplier $a$, increment $c$ and seed $X_0$. The map $T(x) = ax + c$ on $\mathbb{Z}/m$ is its step. The sequence has full period when $X_0, X_1, \dots, X_{m-1}$ are different and $X_m = X_0$, so that the sequence is periodic with period $m$ and every residue occurs once in a period. The second condition is needed only once: for $m = 2$, $a = 0$, $c = 1$ and $X_0 = 0$ the first two terms $0, 1$ are different, but the sequence stays at $1$ forever.

**Example P6.9.60 (a full period).** With $m = 100$, $a = 21$, $c = 1$, $X_0 = 0$ the sequence begins $0, 1, 22, 63, 24, 5, 6, 27, 68, 29, 10, 11, \dots$ and runs through all $100$ residues before it returns to $0$.

**Example P6.9.61 (a short period).** With $m = 10$, $a = 3$, $c = 1$, $X_0 = 0$ the sequence is $0, 1, 4, 3, 0, \dots$ with period $4$; every seed leads to a cycle of length at most $4$.

Put $b = a - 1$ and $S_n = 1 + a + \cdots + a^{n-1}$, an integer for each $n \ge 0$ (with $S_0 = 0$). Induction on $n$ gives $X_n \equiv a^n X_0 + c S_n \pmod m$. Since $a^n - 1 = b S_n$, it follows that
$$X_n - X_0 \equiv (a^n - 1)X_0 + cS_n = S_n\,(bX_0 + c) \pmod m. \tag{1}$$

**Lemma P6.9.62 (the geometric sum).** Let $p$ be a prime and $a$ an integer with $a \equiv 1 \pmod p$, and if $p = 2$ assume $a \equiv 1 \pmod 4$. Then the exponent of $p$ in $S_n$ equals the exponent of $p$ in $n$, for each $n \ge 1$. If only $a \equiv 1 \pmod p$ is assumed, then $S_n \equiv n \pmod p$.

Node: none · Lean: `TAOCP.S3_2_1_2.geomS_pow_dvd_iff`

The idea is to cut $n$ into a power of $p$ and a part prime to $p$, and to see that each multiplication by $p$ in the exponent multiplies $S_n$ by exactly one more factor $p$.

*Proof.* Since $a \equiv 1 \pmod p$, each term of $S_n$ is $\equiv 1$, so $S_n \equiv n \pmod p$; this is the last claim, and it gives the lemma for $p \nmid n$. Next, for each $n \ge 1$ the identity $S_{pn} = S_n \cdot Q$ holds with $Q = 1 + A + \cdots + A^{p-1}$ and $A = a^n$: the exponents $0, \dots, pn - 1$ are written as $i n + j$ with $0 \le i < p$ and $0 \le j < n$. Write $A = 1 + u$. By the assumption on $a$, $p \mid u$, and for $p = 2$ even $4 \mid u$, because $a^n - 1 = (a-1)S_n$. Expanding $(1 + u)^i = 1 + iu + u^2(\cdots)$ gives
$$Q = \sum_{i=0}^{p-1} (1+u)^i \equiv p + u\,\frac{p(p-1)}{2} \pmod{u^2}.$$
If $p$ is odd, $(p-1)/2$ is an integer, so $Q \equiv p \pmod{pu}$ and also modulo $p^2$ because $p \mid u$ and $p^2 \mid u^2$; hence $p \,\|\, Q$. If $p = 2$ then $Q = 1 + A = 2 + u$ with $4 \mid u$, so $2 \,\|\, Q$. In both cases the exponent of $p$ in $S_{pn}$ is one more than in $S_n$. Now write $n = p^e n'$ with $p \nmid n'$. Then $S_n$ has the same exponent of $p$ as $S_{n'}$ plus $e$, and $S_{n'}$ is prime to $p$. $\square$

**Example P6.9.63 (the lemma at $p = 3$).** For $a = 4$, $S_n = (4^n - 1)/3$, and $S_3 = 21 = 3 \cdot 7$, $S_6 = 1365 = 3 \cdot 5 \cdot 7 \cdot 13$, $S_9 = 87381 = 3^2 \cdot 9709$. The exponent of $3$ in $S_3, S_6, S_9$ is $1, 1, 2$, the exponent in $3, 6, 9$.

**Example P6.9.64 (the lemma at $p = 2$).** For $a = 5$, $S_2 = 6$, $S_4 = 156 = 4 \cdot 39$, $S_8 = 97656 = 8 \cdot 12207$, with exponents $1, 2, 3$ of $2$, the exponents of $2$ in $2, 4, 8$. The assumption $4 \mid a - 1$ cannot be dropped: for $a = 3$, $S_2 = 4$ has exponent $2$ while $n = 2$ has exponent $1$.

**Lemma P6.9.65 (reduction).** Let the step $T$ on $\mathbb{Z}/m$ be a single cycle of length $m$, and let $d \mid m$. Then the step $T_d(x) = ax + c$ on $\mathbb{Z}/d$ is a single cycle of length $d$.

Node: none · Lean: not yet stated

*Proof.* The reduction map $\pi : \mathbb{Z}/m \to \mathbb{Z}/d$ is onto and satisfies $\pi T = T_d \pi$. So $T_d$ is onto, hence a permutation of the finite set $\mathbb{Z}/d$. The orbit of $0 \in \mathbb{Z}/m$ under $T$ is all of $\mathbb{Z}/m$, so the orbit of $\pi(0)$ under $T_d$, which is $\pi$ of that orbit, is all of $\mathbb{Z}/d$. A permutation with an orbit that fills the set is a cycle of full length. $\square$

**Theorem P6.9.66 (the period of a linear congruential sequence).** The sequence $X_{n+1} = (aX_n + c) \bmod m$ has full period if and only if all three conditions hold: (i) $\gcd(c, m) = 1$; (ii) $a - 1$ is divisible by each prime that divides $m$; (iii) $a - 1$ is divisible by $4$ when $4$ divides $m$. When the conditions hold, the period is $m$ for every seed $X_0$; when they fail, no seed gives full period.

Node: none · Lean: `TAOCP.S3_2_1_2.lcgPeriod_eq_of_conditions`

Since $X_{n+1} = T(X_n)$, full period from the seed $X_0$ says that $X_0, T(X_0), \dots, T^{m-1}(X_0)$ are all the $m$ residues and that $T^m(X_0) = X_0$; so $T$ is a permutation of $\mathbb{Z}/m$ that is a single cycle of length $m$. Conversely, if $T$ is such a cycle, every seed gives full period. So full period is a property of $T$ alone and does not depend on the seed.

*Proof.* Sufficiency. Assume (i) to (iii). By (ii), $a \equiv 1$ modulo each prime of $m$, so $\gcd(a, m) = 1$, and $T$ is a permutation of $\mathbb{Z}/m$ with inverse $x \mapsto a^{-1}(x - c)$. Fix a seed $X_0$ and an exponent $n \ge 1$. By (1), $X_n = X_0$ if and only if $m \mid S_n(bX_0 + c)$. For each prime $p \mid m$, $p \mid b$ by (ii) and $p \nmid c$ by (i), so $p \nmid bX_0 + c$. Hence $m \mid S_n(bX_0 + c)$ if and only if $m \mid S_n$. Let $p^e$ be the exact power of $p$ in $m$. Then $p^e \mid S_n$ if and only if $p^e \mid n$: if $p$ is odd, or $p = 2$ with $e \ge 2$, then $4 \mid a - 1$ for $p = 2$ by (iii) and the lemma applies, giving that the exponent of $p$ in $S_n$ is that in $n$; if $p = 2$ and $e = 1$, then $a$ is odd and $S_n \equiv n \pmod 2$ by the lemma's last claim. By the Chinese remainder theorem, $m \mid S_n$ if and only if $m \mid n$. So $X_n = X_0$ for $n \ge 1$ if and only if $m \mid n$. Now suppose $X_i = X_j$ with $0 \le i < j < m$. Since $T$ is injective, applying $T^{-1}$ $i$ times gives $X_0 = X_{j-i}$ with $0 < j - i < m$, which is impossible. So $X_0, \dots, X_{m-1}$ are different, and $X_m = X_0$.

Necessity. Suppose $T$ is a single cycle of length $m$. For a prime $p \mid m$, the lemma on reduction shows that $T_p$ is a single cycle on $\mathbb{Z}/p$. If $p \mid c$, then $T_p(0) = 0$ is a fixed point, which a cycle of length $p \ge 2$ does not have; so $p \nmid c$ for each prime $p \mid m$, which is (i). Next, if $a \equiv 0 \pmod p$ then $T_p$ is constant, not a permutation. If $a \not\equiv 0, 1 \pmod p$, then $x = c/(1 - a)$ is a fixed point of $T_p$ in $\mathbb{Z}/p$. Both are impossible, so $a \equiv 1 \pmod p$, which is (ii). Finally let $4 \mid m$. Then $T_4$ is a cycle of length $4$ on $\mathbb{Z}/4$, and $a$ is odd by (ii). If $a \equiv 3 \pmod 4$, then $T_4^2(x) = a^2 x + (a+1)c \equiv x \pmod 4$, since $a^2 \equiv 1$ and $4 \mid a + 1$. A cycle of length $4$ does not square to the identity, so $a \equiv 1 \pmod 4$, which is (iii). $\square$

**Example P6.9.67 (the conditions checked).** Brute force over a full period gives: $(a, c, m) = (21, 1, 100)$, $(1, 7, 10)$, $(17, 5, 64)$, $(7, 1, 6)$ and $(31, 1, 90)$ have full period; $(3, 1, 10)$ and $(11, 3, 64)$ do not. For $(11, 3, 64)$ the condition (iii) fails, since $11 \equiv 3 \pmod 4$; for $(3, 1, 10)$ the prime $5$ does not divide $a - 1 = 2$. The case $(31, 1, 90)$ has $90 = 2 \cdot 3^2 \cdot 5$ and $a - 1 = 30$, divisible by $2$, $3$ and $5$.

**Example P6.9.68 (two moduli).** For $m = 2^e$ with $e \ge 2$ the conditions say that $c$ is odd and $a \equiv 1 \pmod 4$. For $m = 10^e$ with $e \ge 2$ they say that $c$ is prime to $10$ and $a \equiv 1 \pmod{20}$; for $e = 1$ they force $a = 1$, since $a - 1$ must be divisible by $10$.

**Corollary P6.9.69 (consequences of full period).** Let the conditions hold. (a) If $m$ is a prime $p$, then $a = 1$ and $X_n = X_0 + nc \bmod p$. (b) For each divisor $d$ of $m$ the sequence $X_n \bmod d$ has period exactly $d$. In particular, for $m = 2^e$ the lowest $k$ bits of $X_n$ have period $2^k$, and the lowest bit alternates.

Node: none · Lean: not yet stated

*Proof.* (a) is condition (ii) with $0 \le a < p$. (b) By the reduction lemma, $T_d$ is a single cycle of length $d$, and $X_n \bmod d$ is the orbit of $X_0 \bmod d$ under it. $\square$

**Example P6.9.70 (the low bits).** For $m = 2^{32}$, $a = 1664525$, $c = 1013904223$, $a \equiv 1 \pmod 4$ and $c$ is odd, so the period is $2^{32}$; from $X_0 = 7$ the three lowest bits, as numbers, are $7, 2, 1, 4, 3, 6, 5, 0, 7, 2, \dots$ with period $8$.

**Example P6.9.71 (a prime modulus).** For $m = 7$, $a = 1$, $c = 3$ the sequence is $X_0, X_0 + 3, X_0 + 6, \dots$ and visits all residues, and no other multiplier gives full period for $m = 7$.

The multiplier controls how much the sequence resembles a polynomial in $n$. Suppose the conditions hold. Every prime of $m$ divides $b$, so some power of $b$ is $\equiv 0 \pmod m$.

**Definition P6.9.72 (potency).** For $b = a - 1$ with every prime of $m$ dividing $b$, the potency of $a$ modulo $m$ is the least $s \ge 1$ with $b^s \equiv 0 \pmod m$.

**Example P6.9.73 (potencies).** For $m = 2^8$, $a = 17$ gives $b = 16$, $b^2 = 256$ and potency $2$; $a = 5$ gives $b = 4$, $b^4 = 256$ and potency $4$. For $m = 100$, $a = 21$ has $b = 20$, $b^2 = 400 \equiv 0$, so the potency is $2$.

**Example P6.9.74 (the large multipliers).** For $m = 2^{32}$ the multipliers $1664525$ and $69069$ have $b = 4 \cdot (\text{odd})$, so $b^s \equiv 0 \pmod{2^{32}}$ exactly for $2s \ge 32$: the potency is $16$. The same holds for $a = 1103515245$ modulo $2^{31}$.

**Theorem P6.9.75 (the potency).** Let $s$ be the potency of $a$ modulo $m$ and $d = bX_0 + c$. Then for all $n \ge 0$

Node: none · Lean: `TAOCP.S3_2_1_3.lcg_zero_modEq_sum`, `TAOCP.S3_2_1_3.potency_eq_sup`
$$X_n \equiv X_0 + d \sum_{j=1}^{s} \binom{n}{j} b^{j-1} \pmod m,$$
so $X_n$ is a polynomial in $n$ of degree at most $s$ modulo $m$, and the $s + 2$ consecutive values satisfy $\sum_{j=0}^{s+1} (-1)^{s+1-j}\binom{s+1}{j} X_{n+j} \equiv 0 \pmod m$. If $m = \prod p^{e_p}$ and $a \ne 1$, then $s = \max_p \lceil e_p / v_p(b) \rceil$, where $v_p$ is the exponent of $p$; for $a = 1$ the potency is $1$.

*Proof.* Let $\Delta X_n = X_{n+1} - X_n$, taking the integer values $X_n$ defined by the recurrence with the reduction modulo $m$ left out. Then $\Delta X_n = a\,\Delta X_{n-1}$ for $n \ge 1$, since the increments cancel, so $\Delta X_n = a^n \Delta X_0 = a^n d$. Since $\Delta(a^n) = b a^n$, induction on $j$ gives $\Delta^j X_n = b^{j-1} a^n d$ for $j \ge 1$. Newton's formula $X_n = \sum_{j \ge 0} \binom{n}{j} \Delta^j X_0$ is an identity of integers. The terms with $j \ge s + 1$ are multiples of $b^s$, hence of $m$, and the formula follows after reduction. The same vanishing, $\Delta^{s+1} X_n \equiv 0$, expands to the relation among $X_n, \dots, X_{n+s+1}$. For the last claim, let $b \ne 0$; then $b^s \equiv 0 \pmod m$ means $p^{e_p} \mid b^s$ for each $p$, that is, $s\,v_p(b) \ge e_p$, and the least such $s$ is the largest of the numbers $\lceil e_p / v_p(b) \rceil$. For $b = 0$ already $b^1 = 0$. $\square$

**Example P6.9.76 (the formula for $m = 100$).** For $a = 21$, $c = 1$, $X_0 = 3$: $b = 20$, $d = 61$ and $s = 2$, so $X_n \equiv 3 + 61\,n + 61 \cdot 20 \binom{n}{2} \pmod{100}$, and this agrees with the sequence for $n = 0, \dots, 49$.

**Example P6.9.77 (what a small potency costs).** For $m = 256$, $a = 17$, $c = 5$ the potency is $2$ and $X_{n+3} - 3X_{n+2} + 3X_{n+1} - X_n \equiv 0 \pmod{256}$ for all $n$. The left side is an integer between $-4 \cdot 255$ and $4 \cdot 255$, so it is $256j$ with $-3 \le j \le 3$, and all seven values occur. So the $256$ points $(X_n, X_{n+1}, X_{n+2}, X_{n+3})$ of a period lie on only seven parallel hyperplanes of the $4$-dimensional space, a structure that the spectral test of TAOCP Section 3.3.4, the subject of Chapter 10, measures in general. A multiplier with a large potency, such as $a = 1664525$ modulo $2^{32}$ with potency $16$, has no relation of this kind among few consecutive terms.

### Proof

In this part $F$ is an arbitrary field.

**Definition P6.9.78 (connection polynomial and length).** A polynomial $C(z) = 1 + c_1 z + \cdots + c_L z^L$ over $F$, in which $c_L = 0$ is allowed, is a recurrence of length $L$. It generates $s_0, \dots, s_{n-1}$ if $s_i + c_1 s_{i-1} + \cdots + c_L s_{i-L} = 0$ for $L \le i < n$. The discrepancy of $C$ at $n$ is $d_C(n) = s_n + c_1 s_{n-1} + \cdots + c_L s_{n-L}$ for $n \ge L$. The linear complexity $L_n$ of $s_0, \dots, s_{n-1}$ is the least length of a recurrence that generates them.

A recurrence of length $L$ in this sense is $s_i = -c_1 s_{i-1} - \cdots - c_L s_{i-L}$, the recurrence of order $L$ whose characteristic polynomial is $x^L + c_1 x^{L-1} + \cdots + c_L$, the reciprocal of $C$ without the division by a constant term. If $s_0 = \cdots = s_{n-1} = 0$ then $C = 1$ generates them with $L = 0$, and $L_n = 0$.

**Example P6.9.79 (Fibonacci).** The numbers $0, 1, 1, 2, 3, 5, 8, 13$ are generated by $C = 1 - z - z^2$, and $L_n = 0$ for $n = 1$ and $L_n = 2$ for $n \ge 2$.

**Example P6.9.80 (the leading zeros).** The bits $0, 0, 1, 1, 0, 1$ over $\mathbb{Z}/2$ satisfy $s_i = s_{i-1} + s_{i-2}$ for $3 \le i \le 5$, so $C = 1 + z + z^2$ read as a recurrence of length $3$ (with $c_3 = 0$) generates them. As a recurrence of length $2$ it would also need the equation at $i = 2$, which reads $s_2 + s_1 + s_0 = 1 \ne 0$. The linear complexity of these six bits is $3$.

**Lemma P6.9.81 (Massey).** Let $C$ of length $L$ generate $s_0, \dots, s_{n-1}$ but not $s_n$. Then every recurrence that generates $s_0, \dots, s_n$ has length at least $n + 1 - L$.

Node: none · Lean: not yet stated

*Proof.* Let $d = d_C(n) \ne 0$. Let $D = 1 + d_1 z + \cdots + d_{L'} z^{L'}$ generate $s_0, \dots, s_n$, and suppose $L' + L \le n$. For $1 \le j \le L$ the index $n - j \ge n - L \ge L'$ is in the range where $D$ applies, so $s_{n-j} = -\sum_{i=1}^{L'} d_i s_{n-j-i}$. Hence $\sum_{j=1}^L c_j s_{n-j} = -\sum_{j}\sum_{i} c_j d_i s_{n-i-j}$. For $1 \le i \le L'$ the index $n - i$ satisfies $L \le n - i < n$, where $C$ applies, so $s_{n-i} = -\sum_{j=1}^{L} c_j s_{n-i-j}$; and $D$ applies at $n \ge L'$, so $s_n = -\sum_i d_i s_{n-i} = \sum_i\sum_j d_i c_j s_{n-i-j}$. Adding the two formulas gives $d = s_n + \sum_j c_j s_{n-j} = 0$, a contradiction. So $L' + L > n$. $\square$

**Algorithm P6.9.82 (Berlekamp and Massey).** Input: $s_0, \dots, s_{N-1}$ over $F$. Start with $C = 1$, $B = 1$, $L = 0$, $m = 1$, $b = 1$. For $n = 0, 1, \dots, N - 1$:

1. $d \leftarrow s_n + \sum_{i=1}^{L} c_i s_{n-i}$.
2. If $d = 0$, set $m \leftarrow m + 1$.
3. If $d \ne 0$ and $2L \le n$, set $T \leftarrow C$, $C \leftarrow C - (d/b) z^m B$, $L \leftarrow n + 1 - L$, $B \leftarrow T$, $b \leftarrow d$, $m \leftarrow 1$.
4. If $d \ne 0$ and $2L > n$, set $C \leftarrow C - (d/b) z^m B$ and $m \leftarrow m + 1$.

Output $C$ and $L$.

Node: none · Lean: not yet stated

**Theorem P6.9.83 (correctness).** After the pass with the index $n$, the polynomial $C$ is a recurrence of length $L$ that generates $s_0, \dots, s_n$, and $L = L_{n+1}$ is the linear complexity of $s_0, \dots, s_n$. The new length is $L_{n+1} = L_n$ if $d = 0$ or $2L_n > n$, and $L_{n+1} = n + 1 - L_n$ if $d \ne 0$ and $2L_n \le n$.

Node: none · Lean: not yet stated

The idea is that $B$ is the recurrence as it stood just before the last change of length, $b$ is its discrepancy at that moment, and $z^m B$ is a correction that removes the current discrepancy without disturbing the earlier terms.

*Proof.* The following statements hold at the start of the pass with index $n$, and the proof is by induction on $n$. Let $n_B$ be the index of the pass in which $B$ was last set, with $n_B = -1$ at the start, and let $L_B$ be the length of $B$ ($L_B = 0$ at the start). (1) $C$ has constant term $1$, length $L = L_n$ and generates $s_0, \dots, s_{n-1}$. (2) $B$ has length $L_B$, generates $s_0, \dots, s_{n_B - 1}$, and $d_B(n_B) = b \ne 0$ when $n_B \ge 0$. (3) $L = n_B + 1 - L_B$ and $m = n - n_B$. At the start, $n = 0$, $L = 0 = -1 + 1 - 0$ and $m = 1$, and all of (1) to (3) hold.

Suppose they hold at $n$ and $d = d_C(n)$. If $d = 0$, then $C$ generates $s_0, \dots, s_n$, and $L_{n+1} \ge L_n = L$, so $L_{n+1} = L$; (3) holds with $m + 1$.

Let $d \ne 0$. Put $C' = C - (d/b) z^m B$ and $L' = \max(L, n + 1 - L)$. Since $C$ generates $s_0, \dots, s_{n-1}$ and not $s_n$, the lemma of Massey gives $L_{n+1} \ge n + 1 - L$, and $L_{n+1} \ge L_n = L$, so $L_{n+1} \ge L'$. It remains to show that $C'$ has length at most $L'$ and generates $s_0, \dots, s_n$. By (3), $m + L_B = n - n_B + L_B = n + 1 - L$. So the degree of $z^m B$ is at most $n + 1 - L \le L'$, and $C'$ has the constant term $1$ because $m \ge 1$. If $2L > n$, then $L' = L \ge n + 1 - L = m + L_B$ as well. Now let $L' \le i \le n$. The discrepancy of $C'$ at $i$ is $d_C(i) - (d/b)\, d_B(i - m)$, with $d_B(j) = \sum_u B_u s_{j-u}$ for $j \ge L_B$. For $i < n$: $d_C(i) = 0$ since $L \le L' \le i < n$, and $d_B(i - m) = 0$ since $L_B \le i - m < n_B$ (here $i \ge L' \ge m + L_B$ and $i < n$ gives $i - m < n_B$). For $i = n$ with $L' \le n$: if $L = 0$ then $L' = n + 1 > n$ and there is no such $i$. If $L \ge 1$ then $n_B \ge L_B$ by (3), so $d_B(n_B) = b$ by (2), and the discrepancy at $n$ is $d - (d/b)\,b = 0$. So $C'$ generates $s_0, \dots, s_n$ and has length at most $L'$; hence $L_{n+1} = L'$.

In the case $2L \le n$, $L' = n + 1 - L$ and the algorithm sets $B \leftarrow C$ (which generates $s_0, \dots, s_{n-1}$ and has discrepancy $d$ at $n$), $n_B \leftarrow n$, $L_B \leftarrow L$, $b \leftarrow d$, $m \leftarrow 1$, $L \leftarrow n + 1 - L$; then (1) to (3) hold at $n + 1$ with $L = n_B + 1 - L_B$ and $m = (n + 1) - n_B$. In the case $2L > n$, $L' = L$ and $B, b, n_B, L_B$ are unchanged while $m$ increases by $1$, so (3) still holds. $\square$

**Example P6.9.84 (an output of a register).** For $1, 0, 0, 0, 1, 0, 0, 1$ over $\mathbb{Z}/2$, the discrepancies are $1, 1, 0, 0, 1, 0, 0, 1$ and the lengths after each step are $1, 1, 1, 1, 4, 4, 4, 4$. The result is $C = 1 + z^3 + z^4$, that is, $s_n = s_{n-3} + s_{n-4}$, the recurrence $s_{n+4} = s_{n+1} + s_n$ with characteristic polynomial $x^4 + x + 1$.

**Example P6.9.85 (Fibonacci modulo 101).** For the Fibonacci numbers modulo $101$, $0, 1, 1, 2, 3, 5, 8, 13$, the lengths after each step are $0, 2, 2, 2, 2, 2, 2, 2$ and the output is $C = 1 + 100z + 100z^2 = 1 - z - z^2$.

**Corollary P6.9.86 (what $2k$ terms determine).** Suppose that the whole sequence $s$ satisfies a recurrence of length $k$, and $N \ge 2k$. Then the polynomial $C$ that the algorithm outputs on $s_0, \dots, s_{N-1}$ generates every term of $s$.

Node: none · Lean: not yet stated

*Proof.* The length $L$ of $C$ is $L_N \le k$. Suppose $C$ fails first at an index $n \ge N$: it generates $s_0, \dots, s_{n-1}$ but not $s_n$. A recurrence $D$ of length $k$ generates $s_0, \dots, s_n$, so by the lemma of Massey $k \ge n + 1 - L \ge n + 1 - k$, giving $n \le 2k - 1 < N$, a contradiction. $\square$

**Example P6.9.87 (an m-sequence).** The first $8$ output bits $1, 0, 0, 0, 1, 0, 0, 1$ of the register with polynomial $x^4 + x + 1$ determine the register: the algorithm returns $x^4 + x + 1$ in the form above, and every later bit follows. With only $7$ bits the corollary does not apply, and in the exercises a sequence is shown for which $2k - 1$ terms are not enough.

**Example P6.9.88 (a sequence that is not periodic from the start).** For $0, 1, 1, 1, 1, \dots$ over $\mathbb{Z}/2$ the first three terms give $C = 1 + z + z^2$ and so predict $0$ next, while four terms give $C = 1 + z$ with the right continuation.

The work per pass is $O(L) = O(n)$ operations in $F$, so the total is $O(N^2)$. A sequence of period $P$ satisfies $s_{n} = s_{n-P}$, a recurrence of length $P$, so its linear complexity is at most $P$.

### Examples

**Example P6.9.89 (the potency of $a = 5$).** The generator with $m = 2^{e}$, $a = 5$, $c = 1$ has full period by the theorem. Its potency is $\lceil e/2 \rceil$: for $e = 2, \dots, 12$ it is $1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6$, and for $e = 32$ it is $16$, the same as for $a = 1664525$.

**Example P6.9.90 (a modulus with several primes).** For $m = 90$, $a = 31$, $c = 7$ the conditions hold, since $\gcd(7, 90) = 1$ and $30$ is divisible by $2$, $3$ and $5$; the potency is $2$ because $30^2 = 900 = 10 \cdot 90$.

### Exercises

1. [10] Decide, by the theorem, whether the following have full period: $(a, c, m) = (13, 7, 64)$, $(21, 4, 100)$, $(11, 3, 66)$, $(31, 7, 90)$.
2. [M15] Show that for a prime modulus $p$ the sequence has full period if and only if $a = 1$ and $c \ne 0$, and that for $m = 2^e$ with $e \ge 2$ it has full period if and only if $c$ is odd and $a \equiv 1 \pmod 4$.
3. [M20] For $a \equiv 3 \pmod 4$ prove that $S_n$ is odd for odd $n$ and that for even $n$ the exponent of $2$ in $S_n$ is $v_2(a + 1) + v_2(n) - 1$. Compute it for $a = 3$ and $n = 2, 4, 8$.
4. [M20] Find the potency of $a = 21$ modulo $100$, $a = 31$ modulo $90$ and $a = 69069$ modulo $2^{32}$.
5. [M20] Show that if the conditions of the theorem hold for $m = 2^e$, then the lowest bit of $X_n$ alternates and the lowest $k$ bits have period $2^k$ for $1 \le k \le e$. List one period of the lowest two bits for $(a, c, m) = (5, 3, 16)$ and $X_0 = 1$.
6. [M25] Let $m = 2^e$ with $e \ge 3$, $c = 0$, $a \equiv 3$ or $5 \pmod 8$ and $X_0$ odd. Prove that the period of the sequence is $2^{e-2}$.
7. [M20] Let $m = m_1 m_2$ with $\gcd(m_1, m_2) = 1$. Show that the sequence modulo $m$ has full period if and only if the sequences modulo $m_1$ and modulo $m_2$ both have full period. Check that the three conditions of the theorem split in the same way.
8. [M20] Run the algorithm by hand on $1, 1, 0, 1, 0, 0, 1, 1$ over $\mathbb{Z}/2$ and give $C$ and $L_n$ for $n = 1, \dots, 8$.
9. [M20] Show from the proof of correctness that $L_{n+1} \in \{L_n, n + 1 - L_n\}$, and that the linear complexity of $0, \dots, 0, 1$ ($n$ zeros followed by a one) is $n + 1$.
10. [M25] Let $s = 0, 1, 1, 1, 1, \dots$ over $\mathbb{Z}/2$, which satisfies a recurrence of order $2$. Show that the algorithm on the first $3 = 2k - 1$ terms gives a recurrence that fails on the fourth term, and find the output for $4$ terms.

### Lean

The project proves the half of the theorem on the period that a programmer uses: under the three conditions the sequence has period $m$ from every seed. Its period is the least eventual period, so it is a statement about the cycle the sequence falls into, and the necessity of the conditions is stated but not yet proved. The lemma on the geometric sum appears there in the form "$p^e$ divides $S_n$ if and only if $p^e$ divides $n$", which is exactly what the proof of sufficiency uses, and for odd $p$ it rests on the lifting-the-exponent lemma of Mathlib, `Nat.emultiplicity_pow_sub_pow`. For the potency the project proves the formula with the binomial coefficients for the seed $X_0 = 0$ only, and the value $\max_p \lceil e_p / v_p(b) \rceil$ for $b \ne 0$. The lemma of Massey, the algorithm and its correctness are not yet stated.

### Notes and history

The conditions on $a$, $c$ and $m$ are due to Hull and Dobell (1962), who proved them in the form used by TAOCP Section 3.2.1.2. The potency of a multiplier is the subject of TAOCP Section 3.2.1.3. The algorithm for the shortest linear recurrence of a sequence is due to Berlekamp (1968), in a decoding setting, and Massey (1969) recognized it as a method for shift registers; the proof of the lemma given here follows the argument of Massey. The algorithm is also a form of the Euclidean algorithm for polynomials.
