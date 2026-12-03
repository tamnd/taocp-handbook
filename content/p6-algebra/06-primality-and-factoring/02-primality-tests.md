---
title: Primality tests
sources: [Sho09, Knu97b]
reads_with: [Sho09:10]
requires: [P1, P2.5, P6.1, P6.3, P6.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Primality tests

### Statement

Fermat's theorem says that $b^{n-1} \equiv 1 \pmod n$ when $n$ is prime and $b$ is not a multiple of $n$. Read backwards it is a test: if the congruence fails for some $b$, then $n$ is certainly composite, and the test never needs a factor. The test costs one modular power, and the question is how often a composite number slips through. The answer has two parts, a bad one and a good one. The bad one is that some composite numbers slip through for every base; the good one is that a small change of the test makes the proportion of fooling bases at most a quarter for every composite number.

**Definition P6.6.26 (Fermat pseudoprime).** Let $b \ge 2$. A composite number $n$ is a Fermat pseudoprime to the base $b$ if $b^{n-1} \equiv 1 \pmod n$. A base $b$ with $\gcd(b, n) = 1$ and $b^{n-1} \not\equiv 1$ is a Fermat witness for $n$.

**Example P6.6.27 (341 and base 2).** $341 = 11 \cdot 31$ and $2^{10} = 1024 = 3 \cdot 341 + 1$, so $2^{340} = (2^{10})^{34} \equiv 1 \pmod{341}$. The number $341$ is the smallest Fermat pseudoprime to base $2$, and it is detected by the base $3$: $3^{340} \equiv 56 \pmod{341}$.

**Example P6.6.28 (91 and base 3).** $91 = 7 \cdot 13$ and $3^6 = 729 = 8 \cdot 91 + 1$, so $3^{90} = (3^6)^{15} \equiv 1$. Base $2$ detects it: $2^{12} = 4096 = 45 \cdot 91 + 1$, so $2^{90} = (2^{12})^7 \cdot 2^6 \equiv 2^6 = 64$.

The pseudoprimes to a fixed base are rare but not very rare: the odd ones to base $2$ number $3$ below $10^3$, $22$ below $10^4$ and $78$ below $10^5$. The next theorem says that for most composite numbers a random base is a witness with probability at least one half.

**Theorem P6.6.29 (the Fermat test is right half the time).** Let $n$ be composite, and suppose some unit $b$ modulo $n$ has $b^{n-1} \not\equiv 1$. Then at most half of the units modulo $n$ are Fermat liars, that is, satisfy $a^{n-1} \equiv 1$.

Node: none · Lean: not yet stated

The condition cannot be dropped, and the numbers that violate it have a name.

**Definition P6.6.30 (Carmichael number).** A composite number $n$ is a Carmichael number if $a^{n-1} \equiv 1 \pmod n$ for every $a$ with $\gcd(a, n) = 1$.

**Example P6.6.31 (561).** $561 = 3 \cdot 11 \cdot 17$ is the smallest. Its units are $320$ in number, and every one of them is a Fermat liar.

**Example P6.6.32 (1105 and 1729).** $1105 = 5 \cdot 13 \cdot 17$ and $1729 = 7 \cdot 13 \cdot 19$ are the next two Carmichael numbers; $2465$, $2821$ and $6601$ follow. There are $7$ below $10^4$ and $16$ below $10^5$, and they are known to be infinite in number.

A Carmichael number is recognized by its factors, without any base.

**Theorem P6.6.33 (Korselt's criterion).** A composite number $n$ is a Carmichael number if and only if $n$ is squarefree and $p - 1$ divides $n - 1$ for every prime $p$ dividing $n$.

Node: none · Lean: `Nat.isCarmichael_iff_korselt`, from Mathlib

For $561$: $n - 1 = 560$ is divisible by $2$, $10$ and $16$, the values of $p - 1$. For $1729$: $1728$ is divisible by $6$, $12$ and $18$. For $15 = 3 \cdot 5$ the criterion fails, since $4 \nmid 14$, and indeed $2^{14} \equiv 4 \pmod{15}$.

The test of Miller and Rabin repairs the weakness by looking at the whole chain of squarings that leads to $a^{n-1}$, not only at its end. Write $n - 1 = 2^s d$ with $d$ odd. For a prime $n$ the chain $a^d, a^{2d}, a^{4d}, \dots, a^{2^s d}$ ends at $1$, and the only square roots of $1$ modulo a prime are $\pm1$, so either the chain starts with $1$ or it reaches $-1$ just before it first becomes $1$. A composite number often breaks this pattern by passing from a number other than $\pm1$ to $1$, and that is evidence of compositeness that the Fermat test throws away.

**Definition P6.6.34 (strong liar and strong witness).** Let $n \ge 3$ be odd and $n - 1 = 2^s d$ with $d$ odd. A base $a$ with $1 \le a \le n - 1$ is a strong liar for $n$ if $a^d \equiv 1 \pmod n$ or $a^{2^r d} \equiv -1 \pmod n$ for some $r$ with $0 \le r < s$. Otherwise $a$ is a strong witness. A composite number that has the strong liar $a$ is a strong pseudoprime to the base $a$.

**Example P6.6.35 (561 has few strong liars).** For $n = 561$, $d = 35$ and $s = 4$. The base $2$ gives the chain $2^{35} \equiv 263$, $2^{70} \equiv 166$, $2^{140} \equiv 67$, $2^{280} \equiv 1$. The chain reaches $1$ without passing through $-1 = 560$, so $2$ is a strong witness, although $561$ is a Fermat pseudoprime to base $2$. Only $10$ of the $560$ bases are strong liars.

**Example P6.6.36 (2047 and base 2).** $2047 = 23 \cdot 89$ and $2046 = 2 \cdot 1023$, so $d = 1023$, $s = 1$, and $2^{1023} \equiv 1$, which makes $2$ a strong liar. The base $3$ gives $3^{1023} \equiv 1565 \ne \pm1$, so $3$ is a strong witness.

**Algorithm P6.6.37 (Miller and Rabin).** The input is an odd $n \ge 3$ and a base $a$ with $1 \le a \le n - 1$. The output is "composite" when $a$ is a strong witness, and "probably prime" when it is a strong liar.

Node: none · Lean: not yet stated

```text
miller_rabin(n, a):
    d := n - 1;  s := 0
    while d is even:  d := d / 2;  s := s + 1
    x := a^d mod n
    if x = 1 or x = n - 1:  return "probably prime"
    repeat s - 1 times:
        x := x^2 mod n
        if x = n - 1:  return "probably prime"
    return "composite"
```

The run for $n = 97$ and $a = 5$ has $96 = 2^5 \cdot 3$, so $s = 5$ and $d = 3$. Then $x = 5^3 = 125 \equiv 28$, and the four squarings give $8$, $64$, $22$ and $96 = -1$, where the algorithm stops with "probably prime", as it must for a prime. The run for $n = 561$ and $a = 2$ computes $x = 263$ and then the three squarings $166$, $67$, $1$, none equal to $560$, and answers "composite".

The correctness for a prime and the bounds for a composite are the content of three theorems.

**Theorem P6.6.38 (primes pass).** If $n$ is an odd prime, every $a$ with $1 \le a \le n - 1$ is a strong liar.

Node: none · Lean: not yet stated

**Theorem P6.6.39 (the bound one half).** If $n$ is an odd composite number, then at most half of the units modulo $n$ are strong liars, and every strong liar is a unit. Hence the number of strong liars among $1, \dots, n-1$ is at most $\varphi(n)/2$.

Node: none · Lean: not yet stated

**Theorem P6.6.40 (the bound one quarter).** If $n$ is an odd composite number and $n \ne 9$, then at most $\varphi(n)/4$ of the bases $1, \dots, n - 1$ are strong liars. For $n = 9$ the bound is $\varphi(9)/3 = 2$.

Node: none · Lean: not yet stated

The bound cannot be improved: for $n = 91$ the strong liars number $18$ and $\varphi(91) = 72$. The odd composite numbers below $300000$ that attain it are $15$, $91$, $703$, $1891$, $8911$, $12403$, $38503$, $79003$, $88831$, $146611$, $188191$, $218791$, $269011$ and $286903$. All of them except $8911$ have the form $p(2p - 1)$ with $p$ and $2p - 1$ prime and $p \equiv 3 \pmod 4$, such as $12403 = 79 \cdot 157$, and $8911 = 7 \cdot 19 \cdot 67$ is a Carmichael number.

**Corollary P6.6.41 (repeated tests).** If $a_1, \dots, a_k$ are chosen independently and uniformly from $1, \dots, n - 1$ and $n$ is an odd composite number, then the probability that all $k$ are strong liars is at most $4^{-k}$.

Node: none · Lean: not yet stated

Random bases leave a small chance of error. Below a fixed limit a few fixed bases leave none, and the limits come from a search through the strong pseudoprimes.

**Proposition P6.6.42 (deterministic bases).** For every odd composite $n$ below $2047$ the base $2$ is a strong witness, and $2047$ is the least strong pseudoprime to base $2$. For every odd composite $n$ below $1\,373\,653$ one of the bases $2, 3$ is a strong witness, and $1373653 = 829 \cdot 1657$ is a strong pseudoprime to both. For every odd composite $n$ below $25\,326\,001$ one of the bases $2, 3, 5$ is a strong witness, and $25326001 = 2251 \cdot 11251$ is a strong pseudoprime to all three.

Node: none · Lean: not yet stated

The proposition is not proved by a theory but by exhaustion, and its range is part of its statement; for $n = 1373653$ the chain for the base $2$ is $2^{343413} \equiv 890592$, then $-1$, and for the base $3$ it is $3^{343413} \equiv 1$, and the base $5$ is a witness. For $n = 25326001$ the base $7$ is a witness.

### Proof

**The Fermat theorem on half the units.** Let $G$ be the group of units modulo $n$ and $F = \{a \in G : a^{n-1} = 1\}$. It is a subgroup: $1 \in F$, and if $a^{n-1} = b^{n-1} = 1$ then $(ab^{-1})^{n-1} = 1$. By hypothesis $F \ne G$, so by Lagrange's theorem (Theorem P6.1.42) $|F|$ divides $|G|$ and is smaller, hence $|F| \le |G|/2$. $\square$

**Korselt's criterion.** Suppose first that $n = p_1 \cdots p_k$ is squarefree and $p_i - 1 \mid n - 1$ for each $i$. For a unit $a$ and each $i$, the little Fermat theorem gives $a^{p_i - 1} \equiv 1 \pmod{p_i}$, hence $a^{n-1} \equiv 1 \pmod{p_i}$. The $p_i$ are distinct primes, so $a^{n-1} \equiv 1 \pmod n$ by the Chinese remainder theorem (Theorem P6.5.27). Thus $n$ is a Carmichael number. Conversely let $n$ be a Carmichael number. If a prime $p$ had $p^2 \mid n$, take $b = 1 + n/p$. It is a unit, since $p \mid n/p$ makes $b \equiv 1 \pmod r$ for each prime $r \mid n$. By the binomial theorem $b^{n-1} = 1 + (n-1)(n/p) + (\text{terms divisible by } (n/p)^2)$, and $n \mid (n/p)^2$ because $p^2 \mid n$, so $b^{n-1} \equiv 1 + (n-1)n/p \pmod n$. Since $p \nmid n - 1$, the number $(n-1)n/p$ is not a multiple of $n$, so $b^{n-1} \not\equiv 1$, a contradiction. So $n$ is squarefree. Let $p \mid n$ and write $n = pm$ with $p \nmid m$. A primitive root $g$ modulo $p$ exists (Theorem P6.5.48). By the Chinese remainder theorem choose $a$ with $a \equiv g \pmod p$ and $a \equiv 1 \pmod m$. It is a unit, so $a^{n-1} \equiv 1 \pmod p$, which means $g^{n-1} \equiv 1$, and the order $p - 1$ of $g$ divides $n - 1$. $\square$

**Primes pass.** Let $n$ be prime, $n - 1 = 2^s d$, and $a$ not divisible by $n$. By Fermat $a^{2^s d} \equiv 1$. Let $r$ be the least index in $0, \dots, s$ with $a^{2^r d} \equiv 1$. If $r = 0$ then $a$ is a strong liar. Otherwise $x = a^{2^{r-1}d}$ has $x^2 \equiv 1$ and $x \not\equiv 1$. In the field $\mathbb{Z}/n$ the polynomial $X^2 - 1 = (X - 1)(X + 1)$ has no other roots, so $x \equiv -1$ with $r - 1 < s$, and $a$ is a strong liar. $\square$

**The bound one half.** A strong liar $a$ has $a^{2^r d} \equiv \pm1$ for some $r < s$ or $a^d \equiv 1$, so some power of $a$ is $\pm1$, and $a$ is a unit. Also $a^{n-1} = (a^{2^r d})^{2^{s-r}} \equiv 1$ because $s - r \ge 1$. So the strong liars lie in the group $F$ of Fermat liars. The idea is to find a proper subgroup that contains them, because a proper subgroup has at most half of the elements. The proper subgroup depends on the shape of $n$.

If $n = p^e$ with $e \ge 2$, then $b = 1 + p$ is a unit and $b^{n-1} \equiv 1 + (n-1)p \pmod{p^2}$ by the binomial theorem; since $p \nmid n - 1$, this is not $1$ modulo $p^2$, hence not modulo $n$, as $p^2 \mid n$. So $F \ne G$ and the strong liars are in the proper subgroup $F$.

If $n$ is not a prime power, write $n = uv$ with $u, v > 1$ coprime. Let $v_0$ be the largest $r$ in $\{0, \dots, s - 1\}$ for which some unit $a_0$ has $a_0^{2^r d} \equiv -1 \pmod n$; the value $r = 0$ qualifies, with $a_0 = n - 1$, since $d$ is odd. Put $m = 2^{v_0} d$ and $L' = \{a \in G : a^m \equiv \pm1\}$. It is a subgroup, because $\pm1$ is closed under products and inverses. A strong liar with $a^d \equiv 1$ has $a^m \equiv 1$. A strong liar with $a^{2^r d} \equiv -1$ has $r \le v_0$ by the choice of $v_0$, and $a^m = (a^{2^r d})^{2^{v_0 - r}}$ equals $-1$ for $r = v_0$ and $1$ for $r < v_0$. So the strong liars lie in $L'$. To see that $L' \ne G$, choose by the Chinese remainder theorem $a \equiv a_0 \pmod u$ and $a \equiv 1 \pmod v$; it is a unit, and $a^m \equiv -1 \pmod u$ and $\equiv 1 \pmod v$. If $a^m \equiv 1 \pmod n$ then $-1 \equiv 1 \pmod u$, so $u \mid 2$, impossible for odd $u > 1$. If $a^m \equiv -1 \pmod n$ then $1 \equiv -1 \pmod v$, impossible likewise. So $a \notin L'$ and, by Lagrange, the strong liars number at most $|G|/2$. $\square$

**The bound one quarter: a count.** The aim is the exact number of strong liars, from which the bound follows by arithmetic. Let $n = \prod_{i=1}^{\omega} p_i^{e_i}$ be odd, $\varphi_i = \varphi(p_i^{e_i}) = p_i^{e_i - 1}(p_i - 1) = 2^{k_i} o_i$ with $o_i$ odd and $k_i \ge 1$, and $n - 1 = 2^s d$. By the Chinese remainder theorem a unit modulo $n$ is a tuple of units modulo the $p_i^{e_i}$, and each of these groups $G_i$ is cyclic of order $\varphi_i$ (Theorem P6.5.54). Two facts about a cyclic group of order $\varphi$ are needed. The map $x \mapsto x^M$ has kernel of size $\gcd(M, \varphi)$ and image the subgroup of order $\varphi / \gcd(M, \varphi)$. And $-1$, the unique element of order $2$, lies in a subgroup of order $u$ exactly when $u$ is even. Hence $x^M = 1$ has $\gcd(M, \varphi)$ solutions, and $x^M = -1$ has either none or $\gcd(M, \varphi)$ of them. For $M = 2^r d$ with $d$ odd, $\gcd(M, \varphi_i) = 2^{\min(r, k_i)}\gcd(d, o_i)$, and $-1$ is an $M$-th power in $G_i$ exactly when $\varphi_i / \gcd(M, \varphi_i)$ is even, that is, when $k_i > r$.

Put $g = \prod_i \gcd(d, o_i)$ and $t = \min(s, k_1, \dots, k_\omega)$. The strong liars are the units with $a^d \equiv 1$ or $a^{2^r d} \equiv -1$ for some $r < s$, and these events are disjoint, because once a term of the chain is $1$ or $-1$ every later term is $1$, and $1 \ne -1$ modulo an odd $n$. Modulo $n$, the congruence $a^M \equiv 1$ or $-1$ holds exactly when it holds modulo every $p_i^{e_i}$, so the counts multiply. The number with $a^d \equiv 1$ is $g$. The number with $a^{2^r d} \equiv -1$ is $\prod_i 2^r \gcd(d, o_i) = 2^{\omega r} g$ if $k_i > r$ for all $i$, that is, if $r < \min k_i$, and $0$ otherwise. With $r < s$ as well the range is $0 \le r \le t - 1$. So the number of strong liars is $g\left(1 + \sum_{r=0}^{t-1} 2^{\omega r}\right)$. For $n = 91 = 7 \cdot 13$: $\varphi_1 = 6 = 2 \cdot 3$, $\varphi_2 = 12 = 4 \cdot 3$, $90 = 2 \cdot 45$, so $s = 1$, $d = 45$, $g = 3 \cdot 3 = 9$, $t = 1$, and the count is $9(1 + 1) = 18$.

**The bound one quarter: the arithmetic.** Let $\rho = \prod_i o_i / g$, an integer since $\gcd(d, o_i) \mid o_i$, and $\sigma = \sum k_i - \omega t \ge 0$. Then $\varphi(n) = 2^{\sum k_i}\prod o_i = 2^{\omega t + \sigma} g \rho$, and the ratio of liars to units is $R = \left(1 + \sum_{r=0}^{t-1} 2^{\omega r}\right) / (2^{\omega t + \sigma}\rho)$. Write $S_t = 1 + \sum_{r<t} 2^{\omega r}$. Then $S_t \le 2^{\omega t + 1 - \omega}$: for $t = 1$, $S_1 = 2 = 2^{1}$, and $S_{t+1} = S_t + 2^{\omega t} \le 2^{\omega t + 1 - \omega} + 2^{\omega t} \le 2^{\omega t + 1}$ because $2^{1-\omega} + 1 \le 2$. Hence $R \le 2^{1 - \omega} / (2^\sigma \rho)$.

If $\omega \ge 3$ this gives $R \le 1/4$. If $\omega = 2$ it gives $R \le 1/4$ whenever $\sigma \ge 1$ or $\rho \ge 2$. The remaining case $\omega = 2$, $\sigma = 0$, $\rho = 1$ cannot occur. Indeed $\rho = 1$ means $o_i \mid d$, hence $o_i \mid n - 1$ for $i = 1, 2$. If $p_i^2 \mid n$ then $p_i \mid o_i \mid n - 1$, which is absurd, so $n = p_1 p_2$. Now $p_1 \equiv 1 \pmod{o_1}$, so $n - 1 \equiv p_2 - 1 \pmod{o_1}$, and $o_1 \mid n - 1$ gives $o_1 \mid p_2 - 1 = 2^{k_2}o_2$, hence $o_1 \mid o_2$. By symmetry $o_2 \mid o_1$, so $o_1 = o_2$. And $\sigma = 0$ means $k_1 = k_2 = t$. So $p_1 - 1 = p_2 - 1$, contradicting $p_1 \ne p_2$.

If $\omega = 1$, then $n = p^e$ with $e \ge 2$, and the bound above reads $R \le 1/(2^\sigma \rho) \le 1/\rho$; in fact $S_t = 1 + t$, since all the terms of the sum are $1$. Here $p^{e-1} \mid o_1$ and $p \nmid d$ (as $d \mid n - 1$), so $p^{e-1} \mid \rho$. Hence $R \le p^{1-e}$, which is at most $1/5$ for $p \ge 5$, at most $1/9$ for $p = 3$ and $e \ge 3$, and at most $1/3$ for $n = 9$. $\square$

The count of liars for $n = 9$ is $2$: the units $1$ and $8 = -1$.

**The corollary.** For $n \ne 9$ the liars among $1, \dots, n-1$ number at most $\varphi(n)/4 \le (n-1)/4$. For $n = 9$ they are $1$ and $8$, which is $2$ of $8$ bases. So one random base is a liar with probability at most $1/4$, and independent bases multiply. $\square$

### Examples

**Example P6.6.43 (how the bounds compare).** For $n = 91$ there are $36$ Fermat liars, which is exactly half of the $72$ units, and $18$ strong liars, a quarter. For $n = 15$ the Fermat liars are $1, 4, 11, 14$ and the strong liars are $1$ and $14$, which is $2$ out of $8$ units. For $561$ the Fermat test is useless, since all $320$ units are liars, but there are only $10$ strong liars, which is $1/32$ of the units.

**Example P6.6.44 (a witness gives a factor).** In the chain for $n = 561$ and $a = 2$ the number $67$ satisfies $67^2 \equiv 1$ and $67 \not\equiv \pm1$. Then $n \mid (67 - 1)(67 + 1) = 66 \cdot 68$, while $n$ divides neither factor, so $\gcd(66, 561) = 33$ and $\gcd(68, 561) = 17$ are proper factors. The test that proves $n$ composite has produced a factorization for free; Exercise 6 shows that this always happens when the chain reaches $1$ through a number other than $-1$.

**Example P6.6.45 (the threshold of base 2).** The number $2047$ is the least strong pseudoprime to base $2$, and the number of strong pseudoprimes to base $2$ up to $25326001$ is $256$. Of these, $13$ also pass the base $3$, the least being $1373653$, and only $25326001$ also passes the bases $3$ and $5$, so three bases decide primality for all $n < 25326001$.

**Example P6.6.46 (a pseudoprime for the Fermat test of every base).** The number $1729 = 7 \cdot 13 \cdot 19$ fools every unit. The strong chain for $a = 2$ is $2^{27} \equiv 645$, $2^{54} \equiv 1065$, $2^{108} \equiv 1$. It passes from $1065$ to $1$, so $2$ is a strong witness and $1065$ is a square root of $1$ that gives the factorization $\gcd(1064, 1729) = 7 \cdot 19 = 133$.

The count of liars from the proof of the bound one quarter reproduces these numbers. For $561 = 3 \cdot 11 \cdot 17$ the values $\varphi_i$ are $2 = 2 \cdot 1$, $10 = 2 \cdot 5$ and $16 = 2^4 \cdot 1$, and $560 = 2^4 \cdot 35$, so $g = 1 \cdot 5 \cdot 1 = 5$, $t = 1$, and there are $5(1 + 1) = 10$ strong liars. For the Carmichael number $8911 = 7 \cdot 19 \cdot 67$ the values are $6 = 2 \cdot 3$, $18 = 2 \cdot 9$ and $66 = 2 \cdot 33$, and $8910 = 2 \cdot 4455$ with $4455 = 3^4 \cdot 5 \cdot 11$, so $g = 3 \cdot 9 \cdot 33 = 891$, $t = 1$, and the count is $1782 = 7128/4 = \varphi(8911)/4$. Here $\omega = 3$, $\sigma = 0$ and $\rho = 1$, which is the only way three prime factors can reach the bound.

### Exercises

Exercises 1 and 2 drill pseudoprimes and Carmichael numbers, Exercises 3 and 4 construct pseudoprimes, and Exercise 5 counts the Fermat liars exactly, which is the simplest case of the count in the proof of the bound one quarter. Exercise 6 extracts a factor from a strong witness, Exercise 7 asks where equality holds in the bound one quarter, and Exercise 8 is a hand run of the test.

1. [10] Check that $341$ is a Fermat pseudoprime to base $2$ and is not one to base $3$, using only the congruence $2^{10} \equiv 1 \pmod{341}$ and a reduction of $3^{340}$ by squarings.
2. [M20] Show that a Carmichael number is odd and has at least three prime factors.
3. [M22] Show that if $6k + 1$, $12k + 1$ and $18k + 1$ are all prime, their product is a Carmichael number. Find the first four values of $k$ and the Carmichael numbers.
4. [M25] Show that if $m$ is an odd prime and $2^m - 1$ is composite, then $2^m - 1$ is a Fermat pseudoprime to base $2$. Find the exponents $m < 130$ for which this happens.
5. [M25] Let $n = pq$ with $p \ne q$ odd primes. Show that the number of Fermat liars among the units is $\gcd(n-1, p-1)\gcd(n-1, q-1)$, and compute it for $n = 91$, $341$ and $187$.
6. [M20] Let $n$ be odd, $a$ a unit, and suppose the chain $a^d, a^{2d}, \dots$ contains $x$ with $x^2 \equiv 1$ and $x \not\equiv \pm1 \pmod n$. Show that $\gcd(x - 1, n)$ is a proper factor of $n$, and find the factors of $561$ from $a = 5$.
7. [M25] Find all strong liars for $n = 91$ and show that the bound $\varphi(n)/4$ is attained. Which case of the proof of that bound does $91$ belong to?
8. [M22] Run the test on $n = 3277$ with the bases $2$ and $3$, and give the chains.

### Lean

Mathlib has the Fermat test and the Carmichael numbers but not the strong test. It defines `Nat.ProbablePrime n b` as $n \mid b^{n-1} - 1$ and `Nat.FermatPsp n b` as a probable prime to base $b$ that is composite, and `Nat.exists_infinite_pseudoprimes` gives infinitely many pseudoprimes to each base. Fermat's little theorem in `ZMod p` is `ZMod.pow_card_sub_one_eq_one`. The predicate `Nat.IsCarmichael` comes with Korselt's criterion, `Nat.isCarmichael_iff_korselt`, and with the facts of Exercise 2, `Nat.IsCarmichael.odd` and `Nat.IsCarmichael.three_le_card_primeFactors`. The strong liars and the bounds of one half and one quarter have no Lean statement. The bounds are statements about the group of units of $\mathbb{Z}/n$, and a formal proof of the count would rest on `ZMod.isCyclic_units_of_prime_pow`, the cyclicity of the units modulo an odd prime power, together with the Chinese remainder theorem.

### Notes and history

Fermat stated his theorem in a letter of 1640. The pseudoprimes to base $2$ were studied in the nineteenth century, and Carmichael gave the first list of numbers with the property of the definition in 1910; the criterion is due to Korselt in 1899, who did not know an example. That there are infinitely many Carmichael numbers was proved by Alford, Granville and Pomerance in 1994. The strong test is due to Miller, who showed in 1976 that it decides primality on the assumption of the extended Riemann hypothesis, and to Rabin, who showed in 1980 that it is a probabilistic test with an error probability at most $1/4$ per base; the count of the liars used here, and the extremal cases, are due to Monier and to Rabin. The thresholds $2047$, $1373653$ and $25326001$ of Proposition P6.6.42 come from the search of Pomerance, Selfridge and Wagstaff in 1980. In 2002 Agrawal, Kayal and Saxena gave a deterministic test that runs in polynomial time. TAOCP treats the tests of primality in Section 4.5.4.
