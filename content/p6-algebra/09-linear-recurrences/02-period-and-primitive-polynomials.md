---
title: The period and primitive polynomials
sources: [Sho09, LiNi97, Knu97b]
reads_with: [Sho09:18, LiNi97:8]
requires: [P1, P2.5, P6.1, P6.3, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The period and primitive polynomials

### Statement

Over a finite field a recurrence of order $k$ has only finitely many states, so each sequence it produces must repeat. How soon it repeats is the practical question for a generator, and the answer is in the minimal polynomial: the length of the cycle is the least power of $x$ that is congruent to $1$ modulo that polynomial. For the field with two elements the best possible cycle has $2^k - 1$ terms, and it occurs exactly for the primitive polynomials. In this section $F$ is a finite field with $q$ elements, and $V(f)$, $E$, $m_s$ and $\operatorname{Ann}(s)$ are as in Section 9.1.

**Definition P6.9.30 (period).** A number $t \ge 1$ is a period of the sequence $s$ when $s_{n+t} = s_n$ for all $n \ge 0$. The least period, when there is one, is the period of $s$.

**Example P6.9.31 (the register of order 4).** The sequence $1,0,0,0,1,0,0,1,1,0,1,0,1,1,1,\dots$ over $\mathbb{Z}/2$ of Section 9.1 has the periods $15, 30, 45, \dots$ and no other, since its fifteen first terms contain no shorter repetition. Its period is $15 = 2^4 - 1$.

**Example P6.9.32 (Fibonacci modulo 3).** The Fibonacci numbers modulo $3$ are $0,1,1,2,0,2,2,1,\;0,1,1,\dots$ and the pair $(0,1)$ returns after eight steps, so the period is $8$. Modulo $5$ the period is $20$, modulo $7$ it is $16$, and modulo $11$ it is $10$.

The sequences with a period are those that return to their start. A sequence that has a period is determined by one block of $t$ terms, but a sequence with a recurrence is determined by only $k$, so a period is a statement about the state: if the state at time $t$ equals the state at time $0$, then the whole sequence repeats. The way to measure the period is to find which power of $x$ acts as the identity.

**Definition P6.9.33 (order of a polynomial).** Let $f \in F[x]$ have $f(0) \ne 0$. The order of $f$, written $\operatorname{ord}(f)$, is the least $t \ge 1$ with $f \mid x^t - 1$. For a constant $f \ne 0$ the order is $1$.

For an irreducible $f$ this is the order of Definition P6.7.54; here $f$ may be any polynomial with $f(0) \ne 0$, because the minimal polynomial of a sequence need not be irreducible. The order exists. Because $f(0) \ne 0$, the class of $x$ in $R = F[x]/(f)$ is a unit: from $f = x g + f(0)$ one gets $x \cdot (-g/f(0)) \equiv 1$. The group of the units of the finite ring $R$ is finite, so $x$ has a finite order there (Lemma P6.1.48), and that order is the least $t$ with $x^t \equiv 1$, which means $f \mid x^t - 1$.

**Example P6.9.34 (small orders over $\mathbb{Z}/2$).** The order of $x^2 + x + 1$ is $3$, because $x^3 - 1 = (x - 1)(x^2 + x + 1)$ and $x - 1$ and $x^2 - 1 = (x+1)^2$ are not multiples. Similarly the order of $x^3 + x + 1$ is $7$, of $x^4 + x^3 + x^2 + x + 1$ is $5$ (it divides $x^5 - 1$), of $x^4 + x^2 + 1$ is $6$ and of $x^4 + 1 = (x+1)^4$ is $4$.

**Example P6.9.35 (over $\mathbb{Z}/3$).** The polynomial $x^2 + 1$ has order $4$, since $x^4 - 1 = (x^2 - 1)(x^2 + 1)$ while $x^2 + 1$ divides neither $x^2 - 1$ nor $x - 1$ nor $x^3 - 1 = (x-1)^3$. The polynomial $x^2 - x - 1$, which has no root in $\mathbb{Z}/3$ and is therefore irreducible, has order $8$: this is the period of the Fibonacci numbers modulo $3$ found above, and the next theorem explains why.

**Theorem P6.9.36 (the period).** Let $s$ be a sequence over $F$ whose minimal polynomial $m = m_s$ exists and has $m(0) \ne 0$. Then $t$ is a period of $s$ if and only if $m \mid x^t - 1$. Hence the period of $s$ is $\operatorname{ord}(m)$, and every period is a multiple of it. If $s \in V(f)$ with $f(0) \ne 0$, then $m_s(0) \ne 0$, and the period of $s$ divides $\operatorname{ord}(f)$.

Node: none · Lean: not yet stated

*Proof.* The statement $s_{n+t} = s_n$ for all $n$ says $((E^t - 1)s)_n = 0$ for all $n$, that is, $x^t - 1 \in \operatorname{Ann}(s) = (m)$. This is $m \mid x^t - 1$, and the least such $t$ is $\operatorname{ord}(m)$. If $f(0) \ne 0$ and $m \mid f$, then $m(0) \ne 0$, since a factor of a polynomial with nonzero constant term has a nonzero constant term. Finally $m \mid f \mid x^{\operatorname{ord}(f)} - 1$, so $\operatorname{ord}(f)$ is a period of $s$ and a multiple of its least period. $\square$

**Example P6.9.37 (a table of periods).** Take $f = x^4 + x^2 + 1 = (x^2 + x + 1)^2$ over $\mathbb{Z}/2$, of order $6$. The $16$ sequences of $V(f)$ have the periods $1$ (the zero sequence), $3$ (the three nonzero sequences of $V(x^2 + x + 1)$, whose minimal polynomial has order $3$) and $6$ (the other twelve). The counts $1 + 3 + 12 = 16$ agree with $|V(f)| = 2^4$.

**Example P6.9.38 (Fibonacci modulo 5).** The polynomial $x^2 - x - 1$ over $\mathbb{Z}/5$ equals $(x - 3)^2$, and its order is $20$. Indeed $(x-3)^2$ divides $x^t - 1$ exactly when $3$ is a root of $x^t - 1$ and of its derivative $t x^{t-1}$ (Theorem P6.3.74), which means $3^t = 1$ and $5 \mid t$; the order of $3$ in $(\mathbb{Z}/5)^{\times}$ is $4$, so $t$ must be a multiple of $20$. The period $20$ of the Fibonacci numbers modulo $5$ follows.

**Theorem P6.9.39 (the longest period of a recurrence).** Let $f \in F[x]$ have degree $k \ge 1$ and $f(0) \ne 0$. Then there is a sequence in $V(f)$ with the minimal polynomial $f$, namely the solution that starts with $k - 1$ zeros and a one, and its period is $\operatorname{ord}(f)$. So $\operatorname{ord}(f)$ is the largest period of a solution, and every period of a solution divides it.

Node: none · Lean: not yet stated

*Proof.* Let $s$ be the solution with $s_0 = \cdots = s_{k-2} = 0$ and $s_{k-1} = 1$. Its minimal polynomial $m$ divides $f$. Suppose $\deg m = d < k$. Then $s$ satisfies the recurrence of order $d$ given by $m$ (with $d \ge 1$ since $s \ne 0$), and its first $d$ terms $s_0, \dots, s_{d-1}$ are zero because $d \le k - 1$. By the proposition on the space of solutions applied to $m$, the sequence is zero, which contradicts $s_{k-1} = 1$. So $m = f$, and the period of $s$ is $\operatorname{ord}(f)$ by the theorem above. $\square$

The order of a polynomial of degree $k$ cannot exceed the number of states, and the case of equality is the best generator.

**Definition P6.9.40 (primitive polynomial).** A monic polynomial $f \in F[x]$ of degree $k \ge 1$ is primitive when $f(0) \ne 0$ and $\operatorname{ord}(f) = q^k - 1$.

**Example P6.9.41 (primitive polynomials of degree 4 over $\mathbb{Z}/2$).** The polynomial $x^4 + x + 1$ is primitive, since its order is $15 = 2^4 - 1$, and so is $x^4 + x^3 + 1$, whose order is also $15$. The polynomial $x^4 + x^3 + x^2 + x + 1$ is irreducible but not primitive, since its order is $5$; $x^4+x^2+1$ is neither irreducible nor primitive.

**Example P6.9.42 (a polynomial over $\mathbb{Z}/3$).** The polynomial $x^2 - x - 1$ over $\mathbb{Z}/3$ has order $8 = 3^2 - 1$, so it is primitive, and the Fibonacci numbers modulo $3$ have the longest period that a recurrence of order $2$ allows. Modulo $5$ the period is $20$, and it is not primitive because $20 < 24$.

**Theorem P6.9.43 (maximal period).** Let $f$ be monic of degree $k \ge 1$ over $F$ with $q$ elements and $f(0) \ne 0$. Then $\operatorname{ord}(f) \le q^k - 1$. The following are equivalent: (a) $f$ is primitive; (b) some nonzero solution in $V(f)$ has the period $q^k - 1$; (c) $f$ is irreducible and $x$ generates the group of the nonzero elements of the field $F[x]/(f)$. If they hold, every nonzero solution has the period $q^k - 1$, and every nonzero block of $k$ elements occurs exactly once among the $q^k - 1$ blocks $(s_n, \dots, s_{n+k-1})$ with $0 \le n < q^k - 1$.

Node: none · Lean: not yet stated

The idea is that the period of a sequence is the order of a unit of the ring $F[x]/(m)$, that this ring has $q^{\deg m}$ elements of which $0$ is not a unit, and that the order can reach this bound only when every nonzero element is a power of $x$, which makes the ring a field.

*Proof.* Put $R = F[x]/(f)$, which has $q^k$ elements by Theorem P6.3.107. The powers $x^0, \dots, x^{t-1}$ with $t = \operatorname{ord}(f)$ are $t$ different units, because $x^i = x^j$ with $i < j < t$ gives $x^{j-i} = 1$ with $0 < j - i < t$. Since $0$ is not a unit of $R$, $t \le q^k - 1$.

(a) implies (c): if $t = q^k - 1$, the powers of $x$ are all the $q^k - 1$ nonzero elements of $R$, and all of them are units. So $R$ is a field, and $f$ is irreducible by Theorem P6.3.107; also $x$ generates the nonzero elements. (c) implies (a): the order of $x$ is the number of the nonzero elements, $q^k - 1$, which is the order of $f$.

(a) implies (b): by the theorem on the longest period there is a solution with period $\operatorname{ord}(f) = q^k - 1$. (b) implies (a): let $s \in V(f)$ be nonzero with period $q^k - 1$, and $m = m_s$, of degree $d \le k$ with $d \ge 1$. The period is $\operatorname{ord}(m)$, which is at most $q^d - 1$ by the first paragraph applied to $m$. So $q^k - 1 \le q^d - 1$, hence $d = k$ and $m = f$ because $m \mid f$ and both are monic. Then $\operatorname{ord}(f) = q^k - 1$.

Now let $f$ be primitive and $s \in V(f)$ nonzero. Then $f$ is irreducible, and $m_s$ divides $f$ and is not $1$, so $m_s = f$ and $s$ has period $q^k - 1$. For the blocks, let $u_n$ be the block at $n$. Suppose $u_i = u_j$ with $0 \le i < j < q^k - 1$. The state determines the future by $u_{n+1} = A u_n$, so $u_{i+r} = u_{j+r}$ for all $r$, and $s_{n + (j - i)} = s_n$ for $n \ge i$. Since $A$ is invertible ($f(0) \ne 0$), the state also determines the past, so the same holds for all $n \ge 0$, and $j - i$ is a period smaller than $q^k - 1$, a contradiction. So the $q^k - 1$ blocks are distinct. None of them is zero, since the zero block gives the zero sequence. There are $q^k - 1$ nonzero blocks in all, so each occurs once. $\square$

**Example P6.9.44 (the blocks of $x^4 + x + 1$).** One period of the sequence from $1,0,0,0$ is $100010011010111$. Its fifteen cyclic blocks of length $4$, from the first, are $1000, 0001, 0010, 0100, 1001, 0011, 0110, 1101, 1010, 0101, 1011, 0111, 1111, 1110, 1100$, and these are the fifteen nonzero words of four bits, each once.

**Example P6.9.45 (a failure of the criterion).** For $x^4 + x^3 + x^2 + x + 1$, of order $5$, the same count gives only $5$ different blocks in a period of $5$, so ten of the fifteen nonzero states never occur in this sequence; they lie on two other cycles of length $5$, since the three cycles together give $15$ states.

To decide whether a given polynomial is primitive there is no need to compute its order from the definition.

**Proposition P6.9.46 (the test).** Let $N = q^k - 1$ and let $f$ be monic of degree $k \ge 1$. Then $f$ is primitive if and only if $x^N \equiv 1 \pmod f$ and $x^{N/r} \not\equiv 1 \pmod f$ for each prime $r$ dividing $N$.

Node: none · Lean: not yet stated

*Proof.* If $f$ is primitive then $x^N \equiv 1$ and $\operatorname{ord}(f) = N$ does not divide $N/r < N$. Conversely if $x^N \equiv 1$ then $f(0) \ne 0$ (else $x$ would not be a unit), and the order $d$ of $x$ divides $N$ by Lemma P6.1.48. If $d < N$, the number $N/d > 1$ has a prime divisor $r$, and then $d$ divides $N/r$, so $x^{N/r} \equiv 1$, contrary to the hypothesis. So $d = N$. $\square$

**Example P6.9.47 (the test on a quartic).** For $f = x^4 + x + 1$ over $\mathbb{Z}/2$, $N = 15 = 3 \cdot 5$. From $x^4 \equiv x + 1$: $x^5 \equiv x^2 + x$, $x^3 \not\equiv 1$ and $x^5 \not\equiv 1$. And $x^{10} \equiv x^4 + x^2 \equiv x^2 + x + 1$, so $x^{15} \equiv (x^2 + x + 1)(x^2 + x) = x^4 + x \equiv 1$. So $f$ is primitive.

**Example P6.9.48 (the test fails).** For $f = x^4 + x^3 + x^2 + x + 1$ one has $x^5 \equiv 1$ since $f(x)(x - 1) = x^5 - 1$, so the test fails for the prime $r = 3$, where $N/r = 5$.

How many polynomials pass the test? Theorem P6.7.57 answers this through the orders of all irreducible polynomials; the proof below goes straight to the generators of one cyclic group. It needs three facts of Chapter 7. There is a field $K \supseteq F$ with $q^k$ elements, for instance $F[x]/(g)$ for an irreducible $g$ of degree $k$, which exists by Theorem P6.7.48 and gives a field by Theorem P6.7.7. Every irreducible polynomial of degree $k$ over $F$ has $k$ distinct roots in $K$, by Theorems P6.7.41 and P6.7.51. And the group $K^{\times}$ is cyclic, by Theorem P6.7.26.

**Theorem P6.9.49 (the number of primitive polynomials).** The number of primitive polynomials of degree $k$ over a field with $q$ elements is $\varphi(q^k - 1)/k$.

Node: none · Lean: not yet stated

*Proof.* Let $G$ be the set of the generators of the cyclic group $K^{\times}$ of order $q^k - 1$, so $|G| = \varphi(q^k - 1)$ by Corollary P6.1.71. For $\gamma \in G$ let $m_\gamma$ be the monic generator of the kernel of the evaluation $F[x] \to K$, $g \mapsto g(\gamma)$. The image $F[\gamma]$ contains all powers of $\gamma$, hence all of $K$, and it is isomorphic to $F[x]/(m_\gamma)$ by the first isomorphism theorem (Theorem P6.3.100). So $q^{\deg m_\gamma} = q^k$ and $\deg m_\gamma = k$. The polynomial $m_\gamma$ is irreducible, since $F[x]/(m_\gamma)$ embeds in a field and so has no zero divisors, and the isomorphism sends $x$ to $\gamma$, whose order is $q^k - 1$, so $\operatorname{ord}(m_\gamma) = q^k - 1$ and $m_\gamma$ is primitive.

Conversely, let $f$ be a primitive polynomial of degree $k$. It is irreducible by the theorem on the maximal period, so it has $k$ distinct roots in $K$. Each root $r$ has $m_r = f$, because $f(r) = 0$ and $f$ is irreducible; and $F[x]/(f) \cong F[r]$ sends $x$ to $r$, so $r$ has the order $\operatorname{ord}(f) = q^k - 1$ and lies in $G$. So the elements $\gamma \in G$ with $m_\gamma = f$ are exactly the $k$ roots of $f$. Hence $G$ is split into the sets of $k$ roots of the primitive polynomials, and $|G| = k$ times the number of the primitive polynomials. $\square$

**Example P6.9.50 (small cases over $\mathbb{Z}/2$).** For $k = 1, \dots, 8$ the number is $1, 1, 2, 2, 6, 6, 18, 16$, from $\varphi(1) = 1$, $\varphi(3)/2 = 1$, $\varphi(7)/3 = 2$, $\varphi(15)/4 = 2$, $\varphi(31)/5 = 6$, $\varphi(63)/6 = 6$, $\varphi(127)/7 = 18$ and $\varphi(255)/8 = 16$. For $k = 5$ and $k = 7$ the number $2^k - 1$ is prime, and the primitive polynomials are exactly the irreducible polynomials other than $x$ and $x+1$, whose number is $(2^k - 2)/k$, namely $6$ and $18$.

**Example P6.9.51 (other fields).** Over $\mathbb{Z}/3$ the numbers for $k = 1, 2, 3, 4$ are $1, 2, 4, 8$, and over $\mathbb{Z}/5$ for $k = 1, 2, 3$ they are $2, 4, 20$. For $k = 1$ the count is $\varphi(q - 1)$: the primitive polynomials of degree $1$ are $x - g$ with $g$ a primitive root modulo $q$.

### Proof

Call a nonzero solution of $V(f)$, with $f$ primitive of degree $k$ over $\mathbb{Z}/2$, an $m$-sequence, and let $P = 2^k - 1$ be its period.

**Theorem P6.9.52 (balance and the window property).** In one period of an $m$-sequence, read cyclically, each nonzero block of $j \le k$ bits occurs exactly $2^{k-j}$ times, and the block of $j$ zeros occurs $2^{k-j} - 1$ times. In particular a period contains $2^{k-1}$ ones and $2^{k-1} - 1$ zeros.

Node: none · Lean: not yet stated

*Proof.* By the theorem on the maximal period the $P$ blocks of length $k$ starting at the places $0, \dots, P - 1$ are the $2^k - 1$ nonzero words, each once. A block of $j$ bits $w$ occurs at the place $n$ exactly when the block of $k$ bits at $n$ has the prefix $w$. There are $2^{k-j}$ words of $k$ bits with the prefix $w$. If $w \ne 0$ all of them are nonzero and occur once each; if $w$ is the word of $j$ zeros, one of the words, $0^k$, is missing. Take $j = 1$ for the counts of ones and zeros. $\square$

**Example P6.9.53 (the register of order 4).** In $100010011010111$, read cyclically, each of the pairs $01$, $10$, $11$ occurs $4$ times, the pair $10$ at the places $0, 4, 8, 10$, and $00$ occurs $3$ times. The period has $8$ ones and $7$ zeros.

**Theorem P6.9.54 (shift and add).** Let $s$ be an $m$-sequence of period $P$ and $0 < j < P$. Then there is an $i$ with $s_n + s_{n+j} = s_{n+i}$ for all $n$, with $0 < i < P$.

Node: none · Lean: not yet stated

*Proof.* The sequence $u_n = s_n + s_{n+j}$ lies in $V(f)$, since $V(f)$ is closed under sums and under the shift. It is not zero: if $s_{n+j} = s_n$ for all $n$, then $j$ would be a period smaller than $P$. The first block of $u$ is a nonzero word, so it equals the block of $s$ at some place $i$ with $0 \le i < P$. Two solutions of $V(f)$ with the same first block are equal, so $u_n = s_{n+i}$ for all $n$. Here $i \ne 0$, because $i = 0$ would give $s_{n+j} = 0$ for all $n$. $\square$

**Corollary P6.9.55 (autocorrelation).** Let $\epsilon_n = (-1)^{s_n}$. Then $\sum_{n=0}^{P-1} \epsilon_n \epsilon_{n+j} = -1$ for $0 < j < P$, and $\sum_n \epsilon_n^2 = P$.

Node: none · Lean: not yet stated

*Proof.* $\epsilon_n\epsilon_{n+j} = (-1)^{s_n + s_{n+j}} = (-1)^{s_{n+i}} = \epsilon_{n+i}$, and the sum of $\epsilon_n$ over a period is the number of zeros minus the number of ones, $(2^{k-1} - 1) - 2^{k-1} = -1$; shifting by $i$ does not change it, since the sequence has period $P$. $\square$

The corollary says that the sequence agrees with each of its shifts in $2^{k-1} - 1$ places out of $P$ and disagrees in $2^{k-1}$ places.

**Theorem P6.9.56 (runs).** In one period of an $m$-sequence with $k \ge 2$, read cyclically, the runs of ones and the runs of zeros of length $j$, for $1 \le j \le k - 2$, number $2^{k-j-2}$ each. There is one run of $k - 1$ zeros, one run of $k$ ones, and no other run.

Node: none · Lean: not yet stated

*Proof.* A run of ones of length exactly $j \le k - 2$ is an occurrence of the block $0\,1^j\,0$ of $j + 2 \le k$ bits. By the window property it occurs $2^{k-j-2}$ times, since the block is not all zeros. The same holds for runs of zeros, with the block $1\,0^j\,1$.

The block $0^k$ never occurs, and $0^{k-1}$ occurs $2^1 - 1 = 1$ times. Each run of at least $k - 1$ zeros contains $0^{k-1}$, so there is exactly one such run, and it has length exactly $k - 1$ because a longer one contains $0^k$. The block $1^k$ occurs once, and each run of at least $k$ ones contains it, so there is one such run; it has length $k$, since a run of length $k + 1$ contains $1^k$ at two places. Finally $1^{k-1}$ occurs $2$ times, and the single occurrence of $1^k$ at the place $n$ already contains it at $n$ and at $n + 1$. So every occurrence of $1^{k-1}$ lies inside the run of $k$ ones, and no run of ones has length $k - 1$. $\square$

### Examples

**Example P6.9.57 (the flaw of the window property).** Every block of $k$ bits except $0^k$ appears once, so a test that looks at blocks of $k$ bits at all places finds a sequence of the best possible evenness. But the blocks of $5$ bits of the register $x^4 + x + 1$ satisfy $s_n + s_{n+1} + s_{n+4} = 0$, so only $15$ of the $32$ blocks of $5$ bits occur, each once, and the other $17$ never occur. The serial test of TAOCP Section 3.3.2, applied to blocks of $k + 1$ bits, detects this at once. In the same way the numbers formed from $k$ consecutive bits of a shift register, $w_n = \sum_i s_{n+i}2^{k-1-i}$, satisfy $w_{n+1} \equiv 2w_n \pmod{2^k}$ up to the new low bit, so successive numbers are strongly related.

**Example P6.9.58 (an m-sequence of period 31).** For $x^5 + x^2 + 1$, primitive of order $31$, the sequence from $1,0,0,0,0$ has $16$ ones and $15$ zeros in a period. Read cyclically, it has $4$ runs of ones and $4$ runs of zeros of length $1$, $2$ of each of length $2$, one of each of length $3$, one run of $4$ zeros and one run of $5$ ones, as the theorem on runs says.

### Exercises

1. [10] Find the order of $x^3 + x^2 + 1$, $x^3 + 1$ and $x^3 + x^2 + x + 1$ over $\mathbb{Z}/2$, and say which of them are primitive.
2. [15] Use the test of the proposition to decide whether $x^5 + x^3 + 1$, $x^5 + x + 1$ and $x^6 + x + 1$ are primitive over $\mathbb{Z}/2$.
3. [M15] Show that the order of $x^2 + 1$ over $\mathbb{Z}/p$ is $4$ for every odd prime $p$. Find the periods of the $9$ sequences of $V(x^2 + 1)$ over $\mathbb{Z}/3$.
4. [M25] Let $a \in (\mathbb{Z}/p)^{\times}$ have order $d$. Prove that the order of $(x - a)^2$ in $\mathbb{Z}/p[x]$ is $dp$, and use it to find the period of the Fibonacci numbers modulo $5$.
5. [M25] Let $f$ be irreducible of degree $k$ over $F$ with $\operatorname{ord}(f) = e$. Show that every nonzero solution of $V(f)$ has the period $e$, that $e$ divides $q^k - 1$, and that the nonzero solutions fall into $(q^k - 1)/e$ classes of sequences that are shifts of each other.
6. [M25] Prove that $f$ is primitive if and only if its reciprocal polynomial $f^*(x) = x^k f(1/x)/f(0)$ is primitive. Given that $x^5 + x^2 + 1$, $x^5 + x^3 + x^2 + x + 1$ and $x^5 + x^4 + x^2 + x + 1$ are primitive over $\mathbb{Z}/2$, list all primitive polynomials of degree $5$.
7. [M25] Let $f = x^e g$ with $g(0) \ne 0$ and $e \ge 1$. Show that a solution of $V(f)$ is periodic from the start if and only if it lies in $V(g)$, and that each solution is eventually periodic with a period dividing $\operatorname{ord}(g)$. Find the four sequences of $V(x^2 + x)$ over $\mathbb{Z}/2$.
8. [M25] Let $f$ be a polynomial of degree $k$ over $F$ and $R = F[x]/(f)$. Let $\lambda : R \to F$ be a linear map and $u \in R$. Show that $t_n = \lambda(x^n u)$ lies in $V(f)$. Explain how a register that multiplies a state by $x$ in $R$ and outputs one coordinate produces sequences of $V(f)$.
9. [M20] Show that a primitive polynomial of degree $k \ge 2$ over $\mathbb{Z}/2$ has an odd number of nonzero terms, and that a trinomial $x^k + x^a + 1$ is primitive if and only if $x^k + x^{k-a} + 1$ is.

### Lean

Mathlib has the order of an element, `orderOf`, with the theorem `orderOf_dvd_card` that the order divides the cardinality of a finite group, which is the fact that bounds $\operatorname{ord}(f)$ here, and it has finite fields with their cyclic multiplicative groups. The order of a polynomial, primitive polynomials, and the theorems of this section are not stated in the project, so the proofs are on paper.

### Notes and history

The theory of the period of a linear recurrence over a finite field, in terms of the order of a polynomial, is classical, and the chapter on linear recurring sequences of `LiNi97` (Chapter 8) gives it in full with its history. Shift registers of maximal length were studied for communications by Golomb, whose three postulates on balance, runs and autocorrelation are the properties proved here. TAOCP Section 3.2.2 uses sequences of this kind for random bits, and the example on the flaw of the window property shows why a block of $k + 1$ consecutive bits is the place to look for their weakness.
