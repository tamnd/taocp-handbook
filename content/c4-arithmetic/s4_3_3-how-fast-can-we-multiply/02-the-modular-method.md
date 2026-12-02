---
title: The modular method of Schönhage
follows: "4.3.3"
nodes: [4.3.3-thm-modular-step, 4.3.3-lem-mersenne-inverse, 4.3.3-alg-mersenne-inverse, 4.3.3-thm-mersenne-convert]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.3.1, C4.4.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The modular method of Schönhage

### Overview

Section 4.3.2 showed that a product of residues costs one small product per modulus, but that the conversion into and out of residues looks expensive. For moduli of the form $2^e-1$ both conversions turn out to be cheap. The reduction to residues is casting out, and the return to a binary number is a Garner conversion in which the multiplications by the constants $c_{ij}$ can be done in time $O(f\log f)$, because the constants have a regular bit pattern. The result is a multiplication of time $O(n^{\log_36})=O(n^{1.631})$. That is weaker than the Toom-Cook algorithm and the transform of the next file, but the method puts the tools of Section 4.3.2 to work in one place.

### The ideas

The moduli are six numbers $2^e-1$ with pairwise coprime exponents, chosen so that their product exceeds $uv$ and so that each residue product is a product of numbers a little smaller than the input, one level down.

Because the residues are independent, no carries pass between the six products, and each is done by the algorithm of the level below.

The conversion back is Garner's, with a trick for the constants. The number $c_{ij}$ is the inverse of $2^{e_i}-1$ modulo $2^{e_j}-1$. This inverse is a sum of powers of $2$ in a regular pattern, so multiplying by it is a short sequence of cyclic shifts and additions.

### Definitions, results and proofs

The levels of the method need sizes that shrink by almost a factor of $3$ from one level to the next, with exponents that stay coprime. The definition gives the sizes.

**Definition C4.4.3.3.9 (the parameters of the level $k$).** Let $q_0=1$ and $q_{k+1}=3q_k-1$, so $q_k=\tfrac12(3^k+1)$. Let $p_k=18q_k+8$. At level $k$ the method multiplies numbers of $p_k$ bits and uses the six moduli $m_i=2^{e_i}-1$ with the exponents $6q_k-1$, $6q_k+1$, $6q_k+2$, $6q_k+3$, $6q_k+5$, $6q_k+7$.

Node: 4.3.3-def-modular-levels · Lean: `TAOCP.S4_3_3.qmod`, `TAOCP.S4_3_3.qmod_closed`, `TAOCP.S4_3_3.modP`, `TAOCP.S4_3_3.modP_eq`

For $k=0$ one has $q_0=1$, $p_0=26$ and the exponents $5,7,8,9,11,13$. For $k=1$ one has $q_1=2$, $p_1=44$ and the exponents $11,13,14,15,17,19$. The first values of $p_k$ are $26,44,98,260,746$, and $p_k=3^{k+2}+17$.

The next theorem says what these parameters achieve: the product is determined by six smaller products, and the recurrence for the time follows.

**Theorem C4.4.3.3.10 (the reduction of a product to six smaller products, TAOCP Section 4.3.3, eqs. (22) to (25)).** The six exponents are pairwise coprime (Exercise 4.3.3-6), and the product $m$ of the six moduli exceeds $2^{2p_k}$. For $k\ge1$, the product of two $p_k$-bit numbers is determined by six products of numbers with fewer than $p_{k-1}$ bits and by $O(p_k\log p_k)$ other operations. So the time $t_k$ for $p_k$ bits satisfies $t_k=6t_{k-1}+O(p_k\log p_k)$, and the time for $n$ bits is $O(n^{\log_36})$, which is $O(n^{1.631})$.

Node: 4.3.3-thm-modular-step · Lean: `TAOCP.S4_3_3.six_pairwise_coprime_qmod`, `TAOCP.S4_3_3.modular_bound`

The proof has three parts: the moduli are coprime and their product is large enough, the six products are small enough to be done one level down, and the conversion back costs only $O(p_k\log p_k)$, which is the theorem on the conversion below.

*Proof.* Pairwise coprimality of the exponents is Exercise 4.3.3-6. Pairwise coprime exponents give pairwise coprime moduli by the gcd lemma of Section 4.3.2, $\gcd(2^e-1,2^f-1)=2^{\gcd(e,f)}-1$. Next, $\sum e_i=36q_k+17$, and $\prod(2^{e_i}-1)>2^{\sum e_i}\bigl(1-\sum2^{-e_i}\bigr)\ge2^{36q_k+17}\cdot\tfrac12=2^{36q_k+16}=2^{2p_k}$, since $\sum2^{-e_i}<\tfrac12$: the smallest exponent is $5$, and $2^{-5}+2^{-7}+2^{-8}+2^{-9}+2^{-11}+2^{-13}<0.05$. So for $u,v<2^{p_k}$ the product $uv<2^{2p_k}<m$ is the unique number in $[0,m)$ with the six residues $u_iv_i\bmod m_i$.

Each residue $u_i=u\bmod m_i$ is found by adding the $e_i$-bit blocks of $u$ (casting out, as in Section 4.3.2), which takes $O(p_k)$ operations. The six products $u_iv_i$ are products of numbers of at most $6q_k+7$ bits, and $6q_k+7=18q_{k-1}+1<p_{k-1}$ because $q_k=3q_{k-1}-1$. The reduction $u_iv_i\bmod m_i$ takes $O(p_k)$ operations. The last step is the conversion of the six residues into the binary number, which the theorem on the conversion below does in $O(p_k\log p_k)$ operations. Summing, $t_k=6t_{k-1}+O(p_k\log p_k)$. Solving this recurrence for the bound $O(n^{\log_36})$ is Exercise 4.3.3-7, with $p_k=3^{k+2}+17$. For $n$ bits choose $k$ with $p_{k-1}<n\le p_k$, so $p_k<3n$. $\square$

The ratio of consecutive sizes is almost $3$, so each level divides the length by $3$ and makes $6$ products. That gives the exponent $\log_36\approx1.631$, worse than $\lg3$ for the simple recursion of the first file, but the structure is the one that the transform method of the third file improves.

The method runs only for $k\ge1$, but the six moduli of level $k=0$ show its steps on small numbers. Take $p_0=26$ and the numbers $u=12345678$ and $v=23456789$, which have 24 and 25 bits. The moduli are $31,127,255,511,2047,8191$.

| $m_i$ | $u\bmod m_i$ | $v\bmod m_i$ | $u_iv_i$ | $u_iv_i\bmod m_i$ |
|---|---|---|---|---|
| 31 | 21 | 19 | 399 | 27 |
| 127 | 8 | 16 | 128 | 1 |
| 255 | 108 | 104 | 11232 | 12 |
| 511 | 429 | 356 | 152724 | 446 |
| 2047 | 221 | 216 | 47736 | 655 |
| 8191 | 1841 | 5956 | 10964996 | 5438 |

The product of the six moduli is a 53-bit number, larger than $uv=289589963907942$, which has 49 bits. The conversion algorithm of Section 4.3.2 gives the digits $(27,77,229,503,1565,275)$ and then $uv=289589963907942$. The six products are of numbers of at most 13 bits, against the 25 bits of the factors.

The conversion needs, for each pair of moduli, the inverse of one modulo the other. For moduli of this form the inverse has a closed shape.

**Lemma C4.4.3.3.11 (the inverse of $2^e-1$ modulo $2^f-1$, TAOCP Section 4.3.3, eqs. (30) and (31)).** Let $e,f$ be coprime positive integers with $e<f$, and let $b$ be the least positive integer with $be\equiv1\pmod f$. Put $c=\sum_{0\le j<b}2^{je}$. Then $(2^e-1)c\equiv1\pmod{2^f-1}$.

Node: 4.3.3-lem-mersenne-inverse · Lean: not yet stated

The sum is geometric, which is the whole proof, and the exponent condition $be\equiv1\pmod f$ makes the power $2^{be}$ collapse to $2$.

*Proof.* The sum is geometric, $(2^e-1)c=2^{be}-1$. Since $2^f\equiv1\pmod{2^f-1}$, $2^{be}\equiv2^{be\bmod f}=2^1$. So $(2^e-1)c\equiv2-1=1$. $\square$

Take $e=3$ and $f=7$. Then $2^e-1=7$, $2^f-1=127$, and $3b\equiv1\pmod7$ gives $b=5$. The sum is $c=1+8+64+512+4096=4681$, and $4681=36\cdot127+109$, so $c\equiv109$. Indeed $7\cdot109=763=6\cdot127+1$.

The number $b$ is found with Euclid's algorithm in $O((\log f)^3)$ operations, or by trying $b=1,2,\ldots$ in $O(f\log f)$ operations in all, which is also within the budget. The binary form of $c$ has 1 bits at the places $0,e,2e,\ldots,(b-1)e$, taken modulo $f$ in the cyclic sense. A multiplication by $c$ should use this regular pattern, and the algorithm below does so.

With these inverses the conversion can be costed.

**Theorem C4.4.3.3.12 (the conversion of residues for the moduli $2^{e_i}-1$, TAOCP Section 4.3.3, eqs. (26) to (29)).** Let $e_1<\cdots<e_r$ be pairwise coprime, $m_i=2^{e_i}-1$, and let $w_1,\ldots,w_r$ be residues. The binary form of the number $w$ with $0\le w<m_1\cdots m_r$ and $w\equiv w_i\pmod{m_i}$ can be found in $O(r^2e_r\log e_r)$ operations.

Node: 4.3.3-thm-mersenne-convert · Lean: not yet stated

The proof is Garner's conversion of Section 4.3.2 with the cost of each multiplication by a constant $c_{ij}$ replaced by the cost of the shift-and-add algorithm below.

*Proof.* Use the conversion of Section 4.3.2 (eqs. (24) and (25) there). In the nested form it computes $w'_j=\bigl(\cdots((w_j-w'_1)c_{1j}-w'_2)c_{2j}-\cdots-w'_{j-1}\bigr)c_{(j-1)j}\bmod m_j$ for $j=2,\ldots,r$ with $w'_1=w_1\bmod m_1$, and then $w=\bigl(\cdots(w'_rm_{r-1}+w'_{r-1})m_{r-2}+\cdots+w'_2\bigr)m_1+w'_1$. The first part makes $\binom r2$ subtractions modulo $m_j$ at $O(e_r)$ operations each, and $\binom r2$ multiplications by constants $c_{ij}$ modulo $m_j$. Here $c_{ij}m_i\equiv1\pmod{m_j}$ with $m_i=2^{e_i}-1$ and $m_j=2^{e_j}-1$, so $c_{ij}$ is the inverse of the lemma with $e=e_i$ and $f=e_j$; the exponents are ordered, so $e_i<e_j$ for $i<j$. By the algorithm below, each such multiplication takes $O(e_j\log e_j)\le O(e_r\log e_r)$ operations, and the constants are never written down. The second part makes $r-1$ multiplications by $m_j=2^{e_j}-1$, each a shift, a subtraction and an addition, so $O(re_r)$ per multiplication on a number of $O(re_r)$ bits, and $O(r^2e_r)$ in all. The total is $O(r^2e_r\log e_r)$. $\square$

### Algorithms and programs

It remains to multiply by the inverse of the lemma in $O(f\log f)$ operations, with $b$ as a binary number and the constant $c$ never formed.

**Algorithm C4.4.3.3.13 (the product by the inverse of $2^e-1$ modulo $2^f-1$ in $O(f\log f)$ operations).** Input: coprime $e<f$, the number $b$ with $be\equiv1\pmod f$ and binary digits $b=(b_s\ldots b_1b_0)_2$, and $u$ with $0\le u<2^f$. Output: a number congruent to $cu$ modulo $2^f-1$, where $c$ is the inverse of the lemma. Write $M=2^f-1$.

Node: 4.3.3-alg-mersenne-inverse · Lean: not yet stated

Let $c[x]=\sum_{0\le j<x}2^{je}$. Then $c[2x]=c[x](1+2^{xe})$ and $c[x+y]=c[x]+2^{xe}c[y]$, so $c[b]u$ can be built by doubling and by adding, as in the binary method of exponentiation. A multiplication by $2^a$ modulo $M$ is a cyclic shift of the $f$-bit number by $a\bmod f$ places, so each step costs $O(f)$.

```text
a <- e;  d <- b0 * e;  w <- u;  v <- b0 * u        # a = 2^k e mod f; w = c[2^k] u; d = (b_k..b_0) e mod f
for k from 1 to s:
    w <- (w + shift(w, a)) mod M                   # w becomes c[2^k] u ; uses the old a
    a <- 2 * a mod f
    if b_k = 1:
        v <- (v + shift(w, d)) mod M               # uses the old d
        d <- (d + a) mod f
return v
```

Here `shift(x, t)` is $2^tx\bmod M$, the cyclic shift of $x$ by $t$ places.

After iteration $k$: $a=2^ke\bmod f$, $w\equiv c[2^k]u$, $d=\bigl((b_k\ldots b_0)_2\,e\bigr)\bmod f$ and $v\equiv c[(b_k\ldots b_0)_2]u\pmod M$. For $k=0$: $a=e$, $c[1]=1$, $d=b_0e$, and $v=b_0u=c[b_0]u$. For the step: $c[2^k]=c[2^{k-1}](1+2^{2^{k-1}e})$, and $2^{2^{k-1}e}\equiv2^a$ with the old $a=2^{k-1}e\bmod f$, so $w$ is updated correctly. If $b_k=1$, $c[B+2^k]=c[B]+2^{Be}c[2^k]$ with $B=(b_{k-1}\ldots b_0)_2$, and $2^{Be}\equiv2^d$ with the old $d$, so $v$ is updated correctly; $d$ is updated by $(B+2^k)e\equiv Be+2^ke$, which is $d+a$ with the new $a=2^ke\bmod f$. At the end $B=b$ and $v\equiv c[b]u=cu$.

Take $e=3$, $f=7$, $M=127$, $b=5=(101)_2$, $u=100$. Start: $a=3$, $d=3$, $w=100$, $v=100$. For $k=1$: $w=100+2^3\cdot100=900\equiv11$; $a=6$; $b_1=0$. For $k=2$: $w=11+2^6\cdot11=715\equiv80$; $a=12\bmod7=5$; $b_2=1$, so $v=100+2^3\cdot80=740\equiv105$ and $d=3+5=8\equiv1$. The result is $105$. Check: $109\cdot100=10900=85\cdot127+105$, so it is the product with the inverse found in the lemma. The number $d=1$ equals $5\cdot3\bmod7$, as the invariant says.

The loop runs $s+1=\lfloor\lg b\rfloor+1\le\lg f+1$ times. Each iteration does two additions and two shifts of $f$-bit numbers modulo $M$, and two small additions modulo $f$, so $O(f)$ operations, and the total is $O(f\log f)$.

The method now has all its parts: the reduction by casting out (Section 4.3.2), the six products of residues one level down, and the conversion of the theorem. The first levels, with $p_k=3^{k+2}+17$, look like this.

| $k$ | $p_k$ | bits of each factor | moduli (exponents) |
|---|---|---|---|
| 0 | 26 | at most 13 | $5,7,8,9,11,13$ |
| 1 | 44 | at most 19 | $11,13,14,15,17,19$ |
| 2 | 98 | at most 37 | $29,31,32,33,35,37$ |
| 3 | 260 | at most 91 | $83,85,86,87,89,91$ |

With six moduli at every level the exponent is $\log_36\approx1.631$, worse than that of the methods of the other files. The same idea extends to $n$-bit numbers with a number of moduli that grows with $n$, which gives a time of the same kind as the bound (21) of the Toom-Cook algorithm, and TAOCP points out that the Toom-Cook algorithm is always the better of the two. So the modular method is of interest as an application of the residue system more than as a routine.

### The exercises

Exercise 4.3.3-6, that the exponents are coprime in pairs, is the first thing to check by hand for a small $k$, and Exercise 4.3.3-7 carries out the solution of the recurrence that the proof of Theorem C4.4.3.3.10 leaves to the reader. The table of all exercises of the section is in the fourth file.

### Lean

The Lean development covers the parameters of the method and the two facts that need no algorithm: the sizes $q_k$ and $p_k$ with their closed forms, and the proof that the six exponents are pairwise coprime. It also proves the time bound as an abstract statement about the recurrence of Exercise 4.3.3-7, so the reduction to six smaller products is covered in part. The lemma on the inverse of $2^e-1$, the conversion of residues and the shift-and-add algorithm are not formalised; Mathlib supplies the gcd of numbers of the form $a^b-1$, which is the one ingredient from Section 4.3.2 that the proof uses. Exercise 6 of this section is stated and proved there as well.

### Notes and history

The method is due to A. Schönhage (Computing 1, 1966). The idea of choosing the moduli $2^e-1$ with coprime exponents is the one of Section 4.3.2, and the observation that the constants $c_{ij}$ have a regular bit pattern is the key step.
