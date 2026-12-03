---
title: Quadratic residues
sources: [Sho09, Knu97b]
reads_with: [Sho09:12]
requires: [P1, P2.5, P6.1, P6.3, P6.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Quadratic residues

### Statement

The tests of primality of Section 6.2 and the square roots of Section 6.3 need an answer to a plain question: when is $a$ a square modulo $n$? For a prime modulus the answer is a power of $a$, and for a product of primes it is a product of such answers. The same answer can be computed without knowing the factors of $n$, by an algorithm that looks like Euclid's, and that is what makes it useful to a program. All congruences are between integers, and $p$ always denotes an odd prime.

**Definition P6.6.1 (quadratic residue).** Let $n \ge 2$ and let $a$ be an integer with $\gcd(a, n) = 1$. Then $a$ is a quadratic residue modulo $n$ if $x^2 \equiv a \pmod n$ has a solution $x$, and a quadratic nonresidue otherwise.

**Example P6.6.2 (modulo 11).** The squares of $1, \dots, 10$ modulo $11$ are $1, 4, 9, 5, 3, 3, 5, 9, 4, 1$, so the residues are $\{1, 3, 4, 5, 9\}$ and the nonresidues are $\{2, 6, 7, 8, 10\}$. Each residue is hit twice, by $x$ and by $11 - x$.

**Example P6.6.3 (modulo 15).** The units modulo $15$ are $1, 2, 4, 7, 8, 11, 13, 14$ and their squares are $1, 4, 1, 4, 4, 1, 4, 1$, so only $1$ and $4$ are residues. Eight units and two residues: the proportion is far from one half, and the reason will be that $15 = 3 \cdot 5$ asks for a square modulo $3$ and modulo $5$ at once.

The pattern of the first example, half the units in each class, is the rule for a prime modulus, and the criterion that proves it gives the class as the value of a power.

**Theorem P6.6.4 (Euler's criterion).** Let $p$ be an odd prime and $p \nmid a$. Then $a^{(p-1)/2} \equiv 1 \pmod p$ if $a$ is a quadratic residue and $a^{(p-1)/2} \equiv -1 \pmod p$ if it is not. Exactly $(p-1)/2$ of the numbers $1, \dots, p-1$ are residues.

Node: none · Lean: `ZMod.euler_criterion`, from Mathlib

For $p = 11$ and $a = 3$ the power is $3^5 = 243 = 22 \cdot 11 + 1$, so $3$ is a residue, as the list shows ($5^2 = 25 \equiv 3$). For $a = 7$ the powers are $7^2 \equiv 5$, $7^4 \equiv 3$ and $7^5 \equiv 21 \equiv -1$, so $7$ is a nonresidue. The criterion turns a question about solutions of $x^2 \equiv a$ into the computation of one power, which costs $O(\log p)$ multiplications modulo $p$ by repeated squaring.

The criterion invites a notation that records the answer as a sign and makes it multiply.

**Definition P6.6.5 (Legendre symbol).** For an odd prime $p$ and an integer $a$ the Legendre symbol $\left(\frac{a}{p}\right)$ is $0$ if $p \mid a$, $1$ if $a$ is a quadratic residue modulo $p$ and $-1$ if it is a nonresidue.

**Example P6.6.6 (some values).** From the lists above, $\left(\frac{3}{11}\right) = 1$ and $\left(\frac{7}{11}\right) = -1$, and $\left(\frac{22}{11}\right) = 0$.

**Example P6.6.7 (a product).** $\left(\frac{3}{11}\right)\left(\frac{7}{11}\right) = -1 = \left(\frac{21}{11}\right)$, and indeed $21 \equiv 10$ is a nonresidue. The symbol multiplies, and the corollary below derives this from Euler's criterion.

**Corollary P6.6.8 (the symbol is a character).** For an odd prime $p$, $\left(\frac{a}{p}\right) \equiv a^{(p-1)/2} \pmod p$, $\left(\frac{ab}{p}\right) = \left(\frac{a}{p}\right)\left(\frac{b}{p}\right)$, and $\left(\frac{a}{p}\right)$ depends only on $a \bmod p$. In particular $\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2}$, so $-1$ is a residue exactly when $p \equiv 1 \pmod 4$.

Node: none · Lean: `legendreSym.eq_pow`, `legendreSym.mul`, `legendreSym.mod`, from Mathlib

Euler's criterion evaluates the symbol with one power modulo $p$. A cheaper route would trade the symbol of $q$ modulo $p$ for the symbol of $p$ modulo $q$, whose numerator can then be reduced modulo the smaller $q$, as in Euclid's algorithm. The law of quadratic reciprocity says that this trade costs at most a sign, which is a surprise, since nothing in the definition relates squares modulo $p$ to squares modulo $q$. The factor $2$ cannot be traded, because it is not an odd prime, so it needs a rule of its own, the second supplement.

**Theorem P6.6.9 (the second supplement).** For an odd prime $p$, $\left(\frac{2}{p}\right) = 1$ if $p \equiv \pm1 \pmod 8$ and $-1$ if $p \equiv \pm3 \pmod 8$.

Node: none · Lean: `legendreSym.at_two`, from Mathlib

**Theorem P6.6.10 (quadratic reciprocity).** Let $p$ and $q$ be distinct odd primes. Then $\left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}$. So the two symbols are equal when $p \equiv 1$ or $q \equiv 1 \pmod 4$, and opposite when both are $\equiv 3 \pmod 4$.

Node: none · Lean: `legendreSym.quadratic_reciprocity`, from Mathlib

For $p = 7$ and $q = 11$, both $\equiv 3 \pmod 4$, the theorem predicts opposite signs, and the lists give $\left(\frac{7}{11}\right) = -1$ and $\left(\frac{11}{7}\right) = \left(\frac{4}{7}\right) = 1$. For $p = 5$ and $q = 13$, with $13 \equiv 1 \pmod 4$, both symbols equal $-1$: $\left(\frac{13}{5}\right) = \left(\frac{3}{5}\right) = -1$ because the squares modulo $5$ are $1$ and $4$, and $\left(\frac{5}{13}\right) = -1$ because the squares modulo $13$ are $1, 3, 4, 9, 10, 12$.

The prime factors of a modulus are not always at hand, so the symbol is extended to composite denominators in the one way that keeps the rules.

**Definition P6.6.11 (Jacobi symbol).** Let $n = p_1^{e_1} \cdots p_k^{e_k}$ be odd and positive. The Jacobi symbol is $\left(\frac{a}{n}\right) = \prod_{i} \left(\frac{a}{p_i}\right)^{e_i}$, with $\left(\frac{a}{1}\right) = 1$.

**Example P6.6.12 (a composite denominator).** For $n = 15$ and $a = 2$: $\left(\frac{2}{15}\right) = \left(\frac{2}{3}\right)\left(\frac{2}{5}\right) = (-1)(-1) = 1$.

**Example P6.6.13 (a warning).** The value $1$ does not make $2$ a square modulo $15$: the residues modulo $15$ are only $1$ and $4$. A Jacobi symbol equal to $-1$ proves that $a$ is a nonresidue, because it is $-1$ at some prime factor, but the value $1$ proves nothing. Half of the units modulo $15$ have symbol $1$ and a quarter are squares.

**Theorem P6.6.14 (rules for the Jacobi symbol).** Let $m, n$ be odd and positive. Then $\left(\frac{a}{n}\right)$ depends only on $a \bmod n$, $\left(\frac{ab}{n}\right) = \left(\frac{a}{n}\right)\left(\frac{b}{n}\right)$, $\left(\frac{a}{mn}\right) = \left(\frac{a}{m}\right)\left(\frac{a}{n}\right)$, $\left(\frac{-1}{n}\right) = (-1)^{(n-1)/2}$, $\left(\frac{2}{n}\right) = (-1)^{(n^2-1)/8}$, and, when $\gcd(m, n) = 1$, $\left(\frac{m}{n}\right)\left(\frac{n}{m}\right) = (-1)^{\frac{m-1}{2}\cdot\frac{n-1}{2}}$.

Node: none · Lean: `jacobiSym.mod_left`, `jacobiSym.mul_left`, `jacobiSym.mul_right`, `jacobiSym.at_neg_one`, `jacobiSym.at_two`, `jacobiSym.quadratic_reciprocity`, from Mathlib

These rules are exactly what is needed to run a Euclidean algorithm on the pair $(a, n)$: reduce $a$ modulo $n$, pull out factors $2$, and swap.

**Algorithm P6.6.15 (the Jacobi symbol).** The input is an integer $a$ and an odd integer $n \ge 1$. The output is $\left(\frac{a}{n}\right)$.

Node: none · Lean: not yet stated

```text
jacobi(a, n):
    a := a mod n;  t := 1
    while a != 0:
        while a is even:
            a := a / 2
            if n mod 8 is 3 or 5:  t := -t
        (a, n) := (n, a)
        if a mod 4 = 3 and n mod 4 = 3:  t := -t
        a := a mod n
    if n = 1: return t
    return 0
```

For the pair $(158, 235)$, where $235 = 5 \cdot 47$, the run is short. Since $158 = 2 \cdot 79$ and $235 \equiv 3 \pmod 8$, one halving flips $t$ to $-1$. The swap gives $(a, n) = (235, 79)$, both $\equiv 3 \pmod 4$, so $t$ flips back to $1$, and $a = 235 \bmod 79 = 77$. The next swap gives $(79, 77)$ with no flip and $a = 2$. Halving $2$ with $n = 77 \equiv 5 \pmod 8$ flips $t$ to $-1$; the swap gives $(77, 1)$ and $a = 0$. The result is $t = -1$ with $n = 1$, so $\left(\frac{158}{235}\right) = -1$. The factors confirm it: $\left(\frac{158}{5}\right) = \left(\frac{3}{5}\right) = -1$ and $\left(\frac{158}{47}\right) = \left(\frac{17}{47}\right) = \left(\frac{47}{17}\right) = \left(\frac{13}{17}\right) = \left(\frac{17}{13}\right) = \left(\frac{4}{13}\right) = 1$, with product $-1$.

**Theorem P6.6.16 (cost of the Jacobi algorithm).** The algorithm is correct, and the outer loop runs at most $2\log_2 n + 1$ times, each time with one division, so it takes $O(\log n)$ divisions and $O(\log^2 n)$ bit operations.

Node: none · Lean: not yet stated

The last task of the section is the inverse of squaring: given that $a$ is a residue modulo $p$, find $x$.

**Algorithm P6.6.17 (square root modulo a prime).** The input is an odd prime $p$ and a residue $a$ with $p \nmid a$. The output is $x$ with $x^2 \equiv a \pmod p$.

Node: none · Lean: not yet stated

```text
sqrt_mod(a, p):
    write p - 1 = 2^e * q  with q odd
    find z with jacobi(z, p) = -1        # try z = 2, 3, 4, ...
    M := e;  c := z^q;  t := a^q;  R := a^((q+1)/2)     # all mod p
    while t != 1:
        find the least i with t^(2^i) = 1     # by squaring t repeatedly
        b := c^(2^(M-i-1))
        M := i;  c := b^2;  t := t * c;  R := R * b
    return R
```

For $p = 97$ and $a = 2$ one has $96 = 2^5 \cdot 3$, so $e = 5$ and $q = 3$, and $z = 5$ is a nonresidue because $\left(\frac{5}{97}\right) = \left(\frac{97}{5}\right) = \left(\frac{2}{5}\right) = -1$. The start is $c = 5^3 = 125 \equiv 28$, $t = 2^3 = 8$ and $R = 2^2 = 4$, with $M = 5$. The table gives the state after each pass of the loop.

| pass | $i$ | $b$ | $M$ | $c$ | $t$ | $R$ |
|---|---|---|---|---|---|---|
| start | | | 5 | 28 | 8 | 4 |
| 1 | 4 | 28 | 4 | 8 | 64 | 15 |
| 2 | 3 | 8 | 3 | 64 | 22 | 23 |
| 3 | 2 | 64 | 2 | 22 | 96 | 17 |
| 4 | 1 | 22 | 1 | 96 | 1 | 83 |

The result is $x = 83$, and $83^2 = 6889 = 71 \cdot 97 + 2$, so $83^2 \equiv 2$. The other root is $97 - 83 = 14$.

**Theorem P6.6.18 (the algorithm of Tonelli and Shanks).** For a residue $a$ the algorithm halts after at most $e - 1$ passes and returns a root of $a$. It uses $O(\log p)$ multiplications modulo $p$ for the powers and $O(e^2)$ for the passes. If the candidates for $z$ are drawn at random from $1, \dots, p-1$ instead of in the order $2, 3, 4, \dots$, a nonresidue is found after $2$ tries on average. When $p \equiv 3 \pmod 4$ the single power $a^{(p+1)/4}$ is a root.

Node: none · Lean: not yet stated

### Proof

**The facts of Euler's criterion.** Squaring on the units modulo $p$ is two to one: $x^2 \equiv y^2$ means $p \mid (x - y)(x + y)$, so $x \equiv \pm y$ because $p$ is prime, and $x \ne -x$ for $x \not\equiv 0$ since $p$ is odd. So the squares of $1, \dots, p-1$ take exactly $h = (p-1)/2$ values. Each square $a \equiv x^2$ satisfies $a^h \equiv x^{p-1} \equiv 1$ by the little Fermat theorem (Theorem P6.5.45). The polynomial $X^h - 1$ has at most $h$ roots in the field $\mathbb{Z}/p$ (Corollary P6.3.58), and the $h$ squares are roots, so the squares are precisely the roots. For a nonresidue $a$, Fermat gives $(a^h)^2 = a^{p-1} \equiv 1$, hence $a^h \equiv \pm1$ in the field $\mathbb{Z}/p$, and $a^h \not\equiv 1$ since $a$ is not a root, so $a^h \equiv -1$. This proves the criterion and the count. $\square$

**The corollary.** The congruence $\left(\frac{a}{p}\right) \equiv a^h \pmod p$ is the criterion, and it holds for $p \mid a$ as well, both sides being $0$. Two integers equal modulo $p$ give the same power, so the symbol depends on $a \bmod p$. Multiplicativity follows because $(ab)^h = a^h b^h$ and the values $0, \pm 1$ are distinct modulo $p$ ($p \ge 3$). For $a = -1$ the power is $(-1)^{(p-1)/2}$. $\square$

**The idea of reciprocity.** Euler's criterion cannot relate a power of $q$ modulo $p$ to a power of $p$ modulo $q$. The bridge is a counting of signs due to Gauss: the symbol $\left(\frac{a}{p}\right)$ is the parity of how many of the multiples $a, 2a, \dots$ land in the upper half of the residues. Eisenstein turns this parity into a count of lattice points, and the lattice points for $(p, q)$ and for $(q, p)$ together fill a rectangle.

**Lemma P6.6.19 (Gauss).** Let $p \nmid a$, $h = (p-1)/2$, and let $\mu$ be the number of $j \in \{1, \dots, h\}$ for which the residue $r_j$ of $ja$ modulo $p$ in $\{1, \dots, p-1\}$ exceeds $p/2$. Then $\left(\frac{a}{p}\right) = (-1)^\mu$.

Node: none · Lean: `ZMod.gauss_lemma`, from Mathlib

*Proof.* Put $s_j = r_j$ if $r_j < p/2$ and $s_j = p - r_j$ otherwise, so that $s_j \in \{1, \dots, h\}$ and $r_j \equiv \pm s_j$. The $s_j$ are distinct: $s_j = s_k$ gives $ja \equiv \pm ka$, hence $j \equiv \pm k \pmod p$, and $1 \le j, k \le h$ leaves $2 \le j + k \le p - 1$, so $j = k$. So $\{s_1, \dots, s_h\} = \{1, \dots, h\}$. Multiply the congruences $ja \equiv r_j$: the left side is $a^h h!$, and the right side is $\prod r_j \equiv (-1)^\mu \prod s_j = (-1)^\mu h!$. Cancelling $h!$, which is prime to $p$, gives $a^h \equiv (-1)^\mu$, and Euler's criterion finishes. $\square$

**Proof of the second supplement.** Take $a = 2$ in the lemma: $r_j = 2j$ for $j \le h$, and $2j > p/2$ exactly when $j > p/4$, so $\mu = h - \lfloor p/4 \rfloor$. For $p = 8m + 1, 8m + 3, 8m + 5, 8m + 7$ the pairs $(h, \lfloor p/4 \rfloor)$ are $(4m, 2m)$, $(4m + 1, 2m)$, $(4m + 2, 2m + 1)$ and $(4m + 3, 2m + 1)$, so $\mu = 2m$, $2m + 1$, $2m + 1$, $2m + 2$. It is even exactly for $p \equiv \pm1 \pmod 8$. $\square$

**Lemma P6.6.20 (Eisenstein).** If $a$ is odd and $p \nmid a$, then $\mu \equiv \sum_{j=1}^{h} \lfloor ja/p \rfloor \pmod 2$, with $\mu$ as in Gauss's lemma.

Node: none · Lean: `ZMod.eisenstein_lemma`, from Mathlib

*Proof.* Write $ja = p\lfloor ja/p \rfloor + r_j$ and add over $j \le h$: $a \sum j = p \sum \lfloor ja/p \rfloor + \sum r_j$. The residues $r_j$ below $p/2$ equal $s_j$, and the others equal $p - s_j$, so $\sum r_j = \sum s_j + \mu p - 2S$, where $S$ is the sum of the $s_j$ of the upper kind. Since $\sum s_j = \sum j = h(h+1)/2$, subtracting gives $(a - 1)\,h(h+1)/2 = p \sum \lfloor ja/p \rfloor + \mu p - 2S$. The left side is even because $a - 1$ is. Modulo $2$, with $p$ odd, this reads $0 \equiv \sum \lfloor ja/p \rfloor + \mu$. $\square$

**Proof of quadratic reciprocity.** Let $h = (p-1)/2$ and $k = (q-1)/2$. By the two lemmas ($p$ and $q$ are odd), $\left(\frac{q}{p}\right) = (-1)^{A}$ with $A = \sum_{j=1}^{h} \lfloor jq/p \rfloor$ and $\left(\frac{p}{q}\right) = (-1)^{B}$ with $B = \sum_{i=1}^{k} \lfloor ip/q \rfloor$. The claim is $A + B \equiv hk \pmod 2$, and in fact $A + B = hk$. Consider the $hk$ pairs $(j, i)$ with $1 \le j \le h$ and $1 \le i \le k$. Since $p \nmid jq$, no pair has $ip = jq$, so each pair has $ip < jq$ or $ip > jq$. For fixed $j$ the pairs of the first kind are the $i$ with $i < jq/p$, that is $i \le \lfloor jq/p \rfloor$; and this is at most $k$ because $jq/p < q/2$. So the first kind has $A$ pairs. Symmetrically, for fixed $i$ the pairs with $jq < ip$ are the $j \le \lfloor ip/q \rfloor$, which is at most $h$, so the second kind has $B$ pairs. Hence $A + B = hk$. $\square$

**Proof of the rules for the Jacobi symbol.** The first three rules are the definition together with the corollary, since the Jacobi symbol is a product of Legendre symbols and a product is multiplicative in each variable. For $-1$ and $2$ and for reciprocity, one needs that the exponents add. For odd $u, v$ one has $uv - 1 = (u-1)(v-1) + (u-1) + (v-1)$ with $4 \mid (u-1)(v-1)$, so $\frac{uv-1}{2} \equiv \frac{u-1}{2} + \frac{v-1}{2} \pmod 2$. Likewise $u^2v^2 - 1 = (u^2-1)(v^2-1) + (u^2-1) + (v^2-1)$ with $64 \mid (u^2-1)(v^2-1)$, so $\frac{u^2v^2-1}{8} \equiv \frac{u^2-1}{8} + \frac{v^2-1}{8} \pmod 2$. By induction on the number of prime factors, $\sum_i e_i \frac{p_i - 1}{2} \equiv \frac{n-1}{2}$ and $\sum_i e_i \frac{p_i^2-1}{8} \equiv \frac{n^2-1}{8} \pmod 2$. Then $\left(\frac{-1}{n}\right) = \prod (-1)^{e_i (p_i-1)/2} = (-1)^{(n-1)/2}$, and the same with the second supplement gives $\left(\frac{2}{n}\right)$. For reciprocity let $m = \prod q_j^{f_j}$ and $n = \prod p_i^{e_i}$ be coprime. Then $\left(\frac{m}{n}\right)\left(\frac{n}{m}\right) = \prod_{i,j}\left[\left(\frac{q_j}{p_i}\right)\left(\frac{p_i}{q_j}\right)\right]^{e_i f_j} = (-1)^{\sum_{i,j} e_i f_j \frac{p_i - 1}{2}\frac{q_j - 1}{2}}$, and the exponent is $\left(\sum_i e_i \frac{p_i-1}{2}\right)\left(\sum_j f_j \frac{q_j-1}{2}\right) \equiv \frac{n-1}{2}\cdot\frac{m-1}{2}$. $\square$

**Proof of the cost of the Jacobi algorithm.** Correctness first. The value $t \cdot \left(\frac{a}{n}\right)$ does not change in the loop: reducing $a$ modulo $n$ keeps the symbol; halving $a$ multiplies the symbol by $\left(\frac{2}{n}\right)$, which is $-1$ exactly when $n \equiv \pm3 \pmod 8$, and the algorithm flips $t$ then; and the swap multiplies by $(-1)^{\frac{a-1}{2}\frac{n-1}{2}}$ for odd coprime $a, n$, which is $-1$ exactly when both are $\equiv 3 \pmod 4$. If $a$ and $n$ are not coprime the symbol is $0$, and the loop ends with $a = 0$ and $n = \gcd(a, n) > 1$, which the last line returns. When the gcd is $1$ the loop ends with $a = 0$ and $n = 1$, where the symbol is $1$, so the result is $t$. For the count, let $n_t$ be the value of $n$ after $t$ passes, $n_0 = n$. In a pass, $a < n_{t-1}$ is stripped of factors $2$ to an odd $a' \le a$, which becomes the new $n_t = a'$, and the new $a$ is $n_{t-1} \bmod a'$. Now $r = N \bmod m$ satisfies $r < N/2$ for any $m \le N$: if $m \le N/2$ then $r < m \le N/2$, and otherwise $r = N - m < N/2$. So the new $a$ is below $n_{t-1}/2$ and $n_{t+1} \le a < n_{t-1}/2$ for the next pass. So $n_{2j} < n/2^j$ for $j \ge 1$. The last pass leaves $n_T = \gcd \ge 1$. If $T = 2j$ then $1 \le n_{2j} < n/2^j$ gives $j < \log_2 n$ and $T < 2\log_2 n$; if $T = 2j + 1$ the same bound on $n_{2j}$ (for $j \ge 1$) gives $T < 2\log_2 n + 1$, and $T = 1$ is trivial. $\square$

**Proof of the algorithm of Tonelli and Shanks.** Everything is modulo $p$. The idea is to keep an approximate root $R$ with $R^2 = at$, where $t$ is an error that lies in a smaller and smaller $2$-group, and to cancel it with a power of a generator $c$ of a $2$-group of the right size. The invariants are (I1) $R^2 = at$, (I2) $c$ has order exactly $2^M$, and (I3) $t^{2^{M-1}} = 1$. At the start $R^2 = a^{q+1} = a \cdot a^q = at$. The element $c = z^q$ has $c^{2^{e-1}} = z^{(p-1)/2} = -1$ by Euler's criterion, so its order is exactly $2^e$ (its $2^e$-th power is $1$ and its $2^{e-1}$-th power is not). And $t^{2^{e-1}} = a^{(p-1)/2} = 1$ because $a$ is a residue. Now a pass. Since $t \ne 1$ and (I3) holds, the least $i$ with $t^{2^i} = 1$ satisfies $1 \le i \le M - 1$, and $t^{2^{i-1}} = -1$ because it is a square root of $1$ in a field, different from $1$. The element $b = c^{2^{M-i-1}}$ has $b^2 = c^{2^{M-i}}$, whose order is $2^i$; so the new $c = b^2$ has order exactly $2^i = 2^{M'}$ and $(b^2)^{2^{i-1}} = -1$. The new $t' = t b^2$ has $t'^{2^{i-1}} = (-1)(-1) = 1$, which is (I3) for $M' = i$. And $R'^2 = R^2 b^2 = a t b^2 = a t'$, which is (I1). Since $M$ drops by at least $1$ in each pass and $M = 1$ forces $t^{1} = 1$ by (I3), the loop ends after at most $e - 1$ passes, and then $R^2 = a$. A pass finds $i$ by at most $M \le e$ squarings, hence the $O(e^2)$. A random $z$ is a nonresidue with probability $1/2$ by the count of Euler's criterion, so the number of draws is geometric with mean $2$. For $p \equiv 3 \pmod 4$ and $x = a^{(p+1)/4}$, $x^2 = a^{(p+1)/2} = a \cdot a^{(p-1)/2} = a$. $\square$

### Examples

**Example P6.6.21 (Gauss's lemma by hand).** For $p = 11$ and $a = 3$ the residues of $3, 6, 9, 12, 15$ are $3, 6, 9, 1, 4$, and those above $5.5$ are $6$ and $9$, so $\mu = 2$ and $\left(\frac{3}{11}\right) = 1$. For $p = 13$ and $a = 5$ the residues of $5j$ for $j \le 6$ are $5, 10, 2, 7, 12, 4$, the ones above $6.5$ are $10, 7, 12$, so $\mu = 3$ and $\left(\frac{5}{13}\right) = -1$, in agreement with the squares modulo $13$ listed above.

**Example P6.6.22 (the lattice count).** For $p = 11$ and $q = 7$ the two sums of Eisenstein's lemma are $\sum_{j=1}^{5}\lfloor 7j/11 \rfloor = 0 + 1 + 1 + 2 + 3 = 7$ and $\sum_{i=1}^{3}\lfloor 11i/7 \rfloor = 1 + 3 + 4 = 8$. Their sum is $15 = 5 \cdot 3$, the number of lattice points of the rectangle, and the odd value $7$ gives $\left(\frac{7}{11}\right) = -1$ while the even value $8$ gives $\left(\frac{11}{7}\right) = 1$.

**Example P6.6.23 (a residue test without a square root).** Is $91$ a square modulo $103$? Since $103$ is prime, the question is the value of $\left(\frac{91}{103}\right) = \left(\frac{7}{103}\right)\left(\frac{13}{103}\right)$. Both $7$ and $103$ are $\equiv 3 \pmod 4$, so $\left(\frac{7}{103}\right) = -\left(\frac{103}{7}\right) = -\left(\frac{5}{7}\right) = -\left(\frac{7}{5}\right) = -\left(\frac{2}{5}\right) = 1$. And $13 \equiv 1 \pmod 4$, so $\left(\frac{13}{103}\right) = \left(\frac{103}{13}\right) = \left(\frac{12}{13}\right) = \left(\frac{3}{13}\right) = \left(\frac{13}{3}\right) = \left(\frac{1}{3}\right) = 1$. The product is $1$, so $91$ is a residue modulo $103$, without a single square root having been computed.

**Example P6.6.24 (a modulus with a large power of 2).** For $p = 113$ one has $112 = 2^4 \cdot 7$. For $a = 2$ the algorithm takes $z = 3$ ($\left(\frac{3}{113}\right) = \left(\frac{113}{3}\right) = \left(\frac{2}{3}\right) = -1$) and starts with $c = 3^7 \equiv 40$, $t = 2^7 \equiv 15$, $R = 2^4 = 16$. One pass: $15^2 \equiv 112 = -1$, so $i = 2$; $b = 40^{2^{4-2-1}} = 40^2 \equiv 18$, the new $c = 18^2 \equiv 98$, $t = 15 \cdot 98 \equiv 1$, $R = 16 \cdot 18 \equiv 62$. Indeed $62^2 = 3844 = 34 \cdot 113 + 2$.

**Example P6.6.25 (the case $p \equiv 3 \pmod 4$).** For $p = 11$ and $a = 3$ the root is $3^{3} = 27 \equiv 5$, and $5^2 = 25 \equiv 3$.

The bound $2\log_2 n + 1$ of Theorem P6.6.16 is generous on small inputs. For every odd $n \le 3000$ and every $a$ with $0 \le a < n$ the loop makes at most $0.91\log_2 n$ passes, and the worst ratio comes from $(a, n) = (1227, 2185)$, which takes $10$ passes against $\log_2 2185 \approx 11.1$. The proof gives away a factor $2$ at once, because it lets the modulus halve only every second pass.

### Exercises

Exercises 1, 5 and 10 are hand runs of the algorithms, Exercises 2, 3 and 4 use the criterion and reciprocity on a whole family of primes, and Exercise 6 shows what the Jacobi symbol cannot decide, which is the reason the tests of Section 6.2 use powers rather than symbols. Exercises 7 and 8 give square roots without the full algorithm, and Exercise 9 counts roots modulo a composite number and is the best test of the Chinese remainder theorem.

1. [10] Use reciprocity to decide whether $50$ is a square modulo $101$ and whether $15$ is a square modulo $97$.
2. [M20] Show that the product of the quadratic residues among $1, \dots, p-1$ is $\equiv 1 \pmod p$ for $p \equiv 3 \pmod 4$ and $\equiv -1$ for $p \equiv 1 \pmod 4$.
3. [M22] Let $p \equiv 1 \pmod 4$. Show that the quadratic residues in $\{1, \dots, p-1\}$ add up to $p(p-1)/4$.
4. [M25] Show that $3$ is a quadratic residue modulo a prime $p > 3$ exactly when $p \equiv \pm1 \pmod{12}$.
5. [M20] Compute $\left(\frac{3571}{8081}\right)$ with the Jacobi algorithm and list the pair $(a, n)$ and the sign $t$ after each pass.
6. [M25] List the units $a$ modulo $21$ with $\left(\frac{a}{21}\right) = 1$ and the squares among them. Show that for $n = pq$ with distinct odd primes, exactly half of the units have Jacobi symbol $1$ and exactly a quarter are squares.
7. [M22] Let $p = 2^{2^k} + 1$ be a prime. Show that every quadratic nonresidue modulo $p$ is a primitive root.
8. [M25] Let $p \equiv 5 \pmod 8$ and let $a$ be a residue. Show that $x = a^{(p+3)/8}$ or $x = a^{(p+3)/8}\, 2^{(p-1)/4}$ is a root of $a$.
9. [M28] Let $n$ be odd with $k$ distinct prime factors. Show that $x^2 \equiv 1 \pmod n$ has exactly $2^k$ solutions, and that $x^2 \equiv a$ has $2^k$ solutions for each unit $a$ that is a residue modulo every prime power dividing $n$.
10. [20] Run the algorithm of Tonelli and Shanks for $p = 41$ and $a = 5$, and give a table of the state after each pass. Check the root by squaring.

### Lean

Mathlib has most of this section. It proves Euler's criterion for `ZMod p` and gives the Legendre symbol `legendreSym` with the congruence to the power $a^{(p-1)/2}$, the second supplement, and the law of quadratic reciprocity for two distinct odd primes. It also defines the Jacobi symbol `jacobiSym` by the product over the prime factors, as here, and proves its rules, among them the reduction of the numerator and the reciprocity law for odd arguments. Mathlib proves reciprocity through quadratic Gauss sums over finite fields, not through the lattice count above, but it also has the lemmas of Gauss and Eisenstein in the form used here. To evaluate `jacobiSym` it runs a private algorithm of the same kind as Algorithm P6.6.15, proved equal to the definition; that algorithm has no public name, and neither its cost nor the algorithm of Tonelli and Shanks is stated in the project, so a reader who wants a formal check of Theorems P6.6.16 and P6.6.18 has nothing to cite yet.

### Notes and history

Euler stated his criterion in the middle of the eighteenth century, and Legendre introduced his symbol in 1798 and tried to prove reciprocity; Gauss found the first complete proof in 1796, published it in 1801, and gave eight proofs in all. The proof here, through Gauss's lemma and a count of lattice points, is the one usually credited to Eisenstein. Jacobi's extension to composite denominators is from 1837. The algorithm for the square root is due to Tonelli in 1891 and, independently, Shanks in 1973. TAOCP uses the symbols in Section 4.5.4, in the tests of primality and the methods of factoring. `Sho09` treats the symbols, reciprocity and the square-root algorithm in its chapter on quadratic reciprocity and computing square roots.
