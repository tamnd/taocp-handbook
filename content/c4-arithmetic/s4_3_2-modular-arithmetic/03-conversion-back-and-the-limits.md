---
title: Conversion back, comparison and the theorem of Szabó
follows: "4.3.2"
nodes: [4.3.2-cor-compare, Theorem 4.3.2S, 4.3.2-alg-mixed, 4.3.2-note-use]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.3.1, C4.4.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Conversion back, comparison and the theorem of Szabó

### Overview

A list of residues is of no use to a person or to a printer until it is turned back into a number in positional notation, and it cannot even be compared with another list until then. The formula in the constructive proof of the Chinese remainder theorem does the conversion, but with numbers as large as $m$, which is what the representation was meant to avoid. Garner's method uses only arithmetic modulo the single moduli, and its result is a mixed-radix number, whose digits order two numbers by the usual lexicographic rule. The question this raises is whether the conversion can be avoided when only the order is wanted; the theorem of Szabó says that it cannot, at least not by a simple function of one residue. The file ends with what the system is good for and where it fails.

### The ideas

Every $u$ with $0\le u<m$ can be written $u=v_1+v_2m_1+v_3m_1m_2+\cdots+v_rm_1\cdots m_{r-1}$ with $0\le v_j<m_j$, a mixed radix whose radixes are the moduli. The digits are found one at a time, lowest first. Modulo $m_j$ every term with a higher digit vanishes, because it is a multiple of $m_1\cdots m_j$, so the congruence $u\equiv u_j\pmod{m_j}$ involves only $v_1,\ldots,v_j$, and once $v_1,\ldots,v_{j-1}$ are known it forces $v_j$. The step for $v_j$ therefore subtracts the known digits and multiplies by the inverses $c_{ij}$ of $m_i$ modulo $m_j$.

All of this is arithmetic modulo $m_j$, the arithmetic that the representation already has.

The order comes free. The weights $m_1\cdots m_{j-1}$ increase with $j$ and each $v_j<m_j$, so the order of two numbers in $[0,m)$ is the lexicographic order of their digits read from $v_r$ down to $v_1$.

### Definitions, results and proofs

Mixed-radix digits behave like decimal digits in one respect that matters here: the digit with the largest weight decides.

**Corollary C4.4.3.2.12 (comparison by the digits).** For $0\le u,u'<m$ with digits $(v_j)$ and $(v'_j)$, $u<u'$ if and only if $(v_r,\ldots,v_1)$ is lexicographically smaller than $(v'_r,\ldots,v'_1)$.

Node: 4.3.2-cor-compare · Lean: not yet stated

The residues carry no such order, so a comparison of two lists costs a conversion of both.

The worked run of the conversion below gives $52$ the digits $(v_3,v_2,v_1)=(3,2,1)$ and $104$ the digits $(6,4,2)$. The comparison finds $3<6$, so $52<104$. When the top digits agree, the next digit decides. The residues of $19$ are $(1,4,5)$, with digits $v_1=1$, $v_2=(4-1)\cdot2\bmod5=1$, and $v_3=1$ from $(5-1)\cdot5\bmod7=6$ and $(6-1)\cdot3\bmod7=1$, so $19=(1\cdot5+1)\cdot3+1$. The residues of $23$ are $(2,3,2)$, with $v_1=2$, $v_2=(3-2)\cdot2=2$, and $v_3=1$ from $(2-2)\cdot5=0$ and $(0-2)\cdot3\bmod7=1$, so $23=(1\cdot5+2)\cdot3+2$. The digits $(1,1,1)$ and $(1,2,2)$ tie on $v_3$ and give $19<23$ by $v_2$.

*Proof.* If $v_r\ne v'_r$, the number with the larger $v_r$ is larger, because the rest of each number is below $m_1\cdots m_{r-1}$, the weight of $v_r$. If $v_r=v'_r$, cancel that term and repeat with the next digit. $\square$

Is there a cheaper way to compare? The theorem of Szabó answers no for a natural family of attempts: a test that looks at the residues $u_2,\ldots,u_r$ in full and at only a coarse summary of $u_1$.

**Theorem C4.4.3.2.13 (the theorem of Szabó, TAOCP Theorem 4.3.2S).** Let $m_1,\ldots,m_r$ be pairwise coprime with $m_1<\sqrt m$, and let $L$ be any integer with $m_1\le L\le m-m_1$. Let $g$ be a function on $\{0,\ldots,m_1-1\}$ that takes fewer than $m_1$ values. Then there are integers $u,v$ with $0\le u<L\le v<m$ such that $g(u\bmod m_1)=g(v\bmod m_1)$ and $u\equiv v\pmod{m_j}$ for $2\le j\le r$.

Node: Theorem 4.3.2S · Lean: not yet stated

Suppose a test of the size of $u$ uses the residues $u_2,\ldots,u_r$ and only a summary $g(u_1)$ of $u_1$ that forgets something. The theorem says that the test fails for the threshold $L$: it gives the same answer for a number below $L$ and for one at or above $L$. The same holds with any $m_j$ in place of $m_1$ provided $m_j<\sqrt m$.

A small case shows how the two numbers are found. Take $m_1=3$ and $m_2=5$, so $m=15$ and $m_1<\sqrt{15}$. Let $g$ forget the difference between the residues $0$ and $1$ modulo $3$, and take $L=7$. The pair $(u,v)=(3,13)$ has $3<7\le13<15$, the residues modulo $3$ are $0$ and $1$, which $g$ cannot tell apart, and $3\equiv13\pmod5$. So any rule that depends on $g(u\bmod3)$ and $u\bmod5$ answers alike for $3$ and $13$, which lie on opposite sides of $L=7$.

*Proof.* The idea is to find some pair that $g$ and the other residues cannot separate, and then to slide it, by multiples of $m_1$ and by wrapping around modulo $m$, until it straddles $L$.

Since $g$ takes fewer than $m_1$ values, two different residues $a\ne b$ modulo $m_1$ have $g(a)=g(b)$. By the Chinese remainder theorem there are integers $u\ne v$ in $[0,m)$ with $u\equiv a$, $v\equiv b\pmod{m_1}$ and the same residue modulo each of $m_2,\ldots,m_r$; swapping the two if necessary, $u<v$. Among all pairs $(u,v)$ with $0\le u<v<m$ that satisfy the two conditions, take one with $u$ least. If $u\ge m_1$, then $(u-m_1,v-m_1)$ would satisfy them with a smaller first entry, so $u<m_1\le L$. If also $v\ge L$, the pair $(u,v)$ satisfies the claim. Otherwise $v<L$, and a second pair is built. The difference $v-u>0$ is a multiple of $m_2\cdots m_r=m/m_1$, so $v\ge m/m_1>m_1$, since $m_1<\sqrt m$. Put $u''=v-m_1$ and $v''=u+m-m_1$. Then $u''\equiv v$ and $v''\equiv u\pmod{m_1}$, so $g$ agrees on them. Modulo each $m_j$ with $j\ge2$ both are congruent to $u-m_1$. Also $0<u''<L$ because $m_1<v<L$, and $L\le m-m_1\le v''<m$ because $0\le u<m_1$. So $(u'',v'')$ satisfies the claim. $\square$

### Algorithms and programs

The method of Garner turns the idea of the mixed radix into a procedure.

**Algorithm C4.4.3.2.14 (the conversion of residues to mixed-radix digits, TAOCP Section 4.3.2, eqs. (23) to (26)).** Input: pairwise coprime moduli $m_1,\ldots,m_r$ with the constants $c_{ij}$ for $i<j$ such that $c_{ij}m_i\equiv1\pmod{m_j}$, and a list $(u_1,\ldots,u_r)$. Output: digits $(v_1,\ldots,v_r)$ with $u=\sum_{j}v_j\,m_1\cdots m_{j-1}$ in $[0,m)$ and $u\equiv u_j\pmod{m_j}$ for all $j$.

Node: 4.3.2-alg-mixed · Lean: not yet stated

Build $u$ from the low digits. After $v_1,\ldots,v_{j-1}$ are known, the partial number $x_{j-1}=\sum_{i<j}v_im_1\cdots m_{i-1}$ is fixed, and $v_j$ is the one digit that makes $x_{j-1}+v_jm_1\cdots m_{j-1}\equiv u_j\pmod{m_j}$.

```text
for j from 1 to r:
    t <- u[j]
    for i from 1 to j-1:
        t <- ((t - v[i]) * c[i][j]) mod m[j]
    v[j] <- t
u <- v[r]
for j from r-1 down to 1:
    u <- u * m[j] + v[j]
```

Take the moduli $(3,5,7)$. The constants are $c_{12}=2$ (since $2\cdot3\equiv1\pmod5$), $c_{13}=5$ (since $5\cdot3=15\equiv1\pmod7$) and $c_{23}=3$ (since $3\cdot5=15\equiv1\pmod7$). For the list $(1,2,3)$:

| $j$ | $i$ | $t$ before | step | $t$ after | digit |
|---|---|---|---|---|---|
| 1 | | 1 | | | $v_1=1$ |
| 2 | 1 | 2 | $(2-1)\cdot2\bmod5$ | 2 | $v_2=2$ |
| 3 | 1 | 3 | $(3-1)\cdot5\bmod7$ | 3 | |
| 3 | 2 | 3 | $(3-2)\cdot3\bmod7$ | 3 | $v_3=3$ |

Then $u=(3\cdot5+2)\cdot3+1=52$. For the list $(2,4,6)$ the digits are $v_1=2$; $v_2=(4-2)\cdot2\bmod5=4$; and for $j=3$ the steps $(6-2)\cdot5\bmod7=6$ and $(6-4)\cdot3\bmod7=6$, so $v_3=6$. Then $u=(6\cdot5+4)\cdot3+2=104$, and indeed $104\equiv(2,4,6)$ and $104<105$. This list is the representation of $-1$, and the window $-52\le u\le52$ takes $104-105=-1$.

After pass $j$ of the outer loop, $x_j=\sum_{i\le j}v_im_1\cdots m_{i-1}$ satisfies $0\le x_j<m_1\cdots m_j$ and $x_j\equiv u_i\pmod{m_i}$ for $i\le j$. Put $t_0=u_j$ and $t_k=(t_{k-1}-v_k)c_{kj}\bmod m_j$. Then $t_k\equiv(u_j-x_k)(m_1\cdots m_k)^{-1}\pmod{m_j}$ for $0\le k<j$, by induction on $k$: subtracting $v_k$ removes the term $v_km_1\cdots m_{k-1}$, and multiplying by $c_{kj}=m_k^{-1}$ divides by $m_k$. In detail, for $k=0$ the claim is $t_0=u_j$, since $x_0=0$. If it holds for $k-1$, then $t_{k-1}-v_k\equiv(u_j-x_{k-1}-v_km_1\cdots m_{k-1})(m_1\cdots m_{k-1})^{-1}=(u_j-x_k)(m_1\cdots m_{k-1})^{-1}$, and the product with $c_{kj}=m_k^{-1}$ gives the claim for $k$. So the digit $v_j=t_{j-1}$ is $(u_j-x_{j-1})(m_1\cdots m_{j-1})^{-1}\bmod m_j$, the one value in $[0,m_j)$ that makes $x_j=x_{j-1}+v_jm_1\cdots m_{j-1}\equiv u_j\pmod{m_j}$. The congruences modulo $m_i$ for $i<j$ survive because the new term is a multiple of $m_i$, and the bound $x_j<m_1\cdots m_j$ follows from $x_{j-1}<m_1\cdots m_{j-1}$ and $v_j\le m_j-1$. The second loop is Horner's rule for the mixed-radix sum, and at $j=r$ the number $u=x_r$ lies in $[0,m)$.

The inner step runs $1+2+\cdots+(r-1)=r(r-1)/2$ times, each a modular subtraction and a modular multiplication, and the second loop makes $r-1$ products of a growing number by a single-precision modulus. The total is $O(r^2)$ one-place operations. The constants $c_{ij}$ come from Euclid's extended algorithm (Section 4.5.2), once for the chosen moduli.

The quadratic count drops to $r-1$ rounds in parallel: start with $(v_1,\ldots,v_r)\leftarrow(u_1,\ldots,u_r)$, and at time $j$, for $j=1,\ldots,r-1$, set $v_k\leftarrow(v_k-v_j)c_{jk}\bmod m_k$ for all $k$ with $j<k\le r$ at once. The digit $v_j$ is final when time $j$ begins, since only the times $i<j$ change it. Exercise 4.3.2-7 rewrites the formulas with only $r-1$ constants.

**Analysis C4.4.3.2.15 (the uses and limits of the system, TAOCP Section 4.3.2).** The ring operations take $O(r)$ one-place operations, the conversion back takes $O(r^2)$, and comparison, the test of overflow and division need the conversion or more. So the system pays when many exact additions, subtractions and multiplications of large integers run between two conversions, with few divisions, comparisons and tests of overflow. It does not pay for a single product of two numbers given in positional notation.

Node: 4.3.2-note-use · Lean: not yet stated

The reason is the count of one-place operations: the two conversions into the representation and the one out cost more than the single product saves. A standard use is a linear system with rational coefficients solved exactly. With prime moduli, the system is solved over each field $\mathbb Z/m_j$ on its own, and the answer is put together at the end by the conversion. A determinant with integer entries is found the same way, from its values modulo each prime, once $m$ exceeds twice a bound on its absolute value.

The limits are the three operations left out. Exercise 4.3.2-12 shows that detecting overflow of a sum is as hard as comparing two numbers, and the theorem of Szabó says that a summary of one residue cannot replace the comparison. The quotient of two lists has no simple form in general. If the quotient is known to be exact and the divisor is coprime to every modulus, however, division is a product by the inverse of the divisor in each coordinate.

With the moduli $(3,5,7)$, the list $(2,4,6)$ of $104$ divided by $13$ becomes $(2\cdot1,4\cdot2,6\cdot6)\bmod(3,5,7)=(2,3,1)$, the list of $8=104/13$, since the inverses of $13$ modulo $3,5,7$ are $1,2,6$: $13\equiv1\pmod3$, $13\cdot2=26\equiv1\pmod5$ and $13\cdot6=78\equiv1\pmod7$.

### The exercises

Exercises 4.3.2-7 and 4.3.2-8, on variants of the conversion and a proof of it, test the correctness argument of Algorithm C4.4.3.2.14 most directly. Exercise 4.3.2-9 goes back from the digits to the residues. Exercises 4.3.2-10 and 4.3.2-11 treat a symmetric representation and division by two, Exercise 4.3.2-12 is the question of overflow behind Analysis C4.4.3.2.15, and Exercises 4.3.2-13 and 4.3.2-14 lead further, to automorphic numbers and to a product modulo $2^q-1$ by a cyclic convolution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.3.2-1 | 20 |  | K3 | not yet stated | X2, Exercise 4.3.2-1 |
| 4.3.2-2 | 20 | M | K2 | not yet stated | X2, Exercise 4.3.2-2 |
| 4.3.2-3 | 26 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.2-3 |
| 4.3.2-4 | 20 |  | K3 | not yet stated | X2, Exercise 4.3.2-4 |
| 4.3.2-5 | 23 | ▶ M | K3 | not yet stated | X2, Exercise 4.3.2-5 |
| 4.3.2-6 | 22 | M | K1 | not yet stated | X2, Exercise 4.3.2-6 |
| 4.3.2-7 | 21 | ▶ M | K7 | not yet stated | X2, Exercise 4.3.2-7 |
| 4.3.2-8 | 21 | M | K1 | not yet stated | X2, Exercise 4.3.2-8 |
| 4.3.2-9 | 20 | M | K5 | not yet stated | X2, Exercise 4.3.2-9 |
| 4.3.2-10 | 25 | M | K5 | not yet stated | X2, Exercise 4.3.2-10 |
| 4.3.2-11 | 23 | M | K5 | not yet stated | X2, Exercise 4.3.2-11 |
| 4.3.2-12 | 10 | M | K1 | not yet stated | X2, Exercise 4.3.2-12 |
| 4.3.2-13 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.3.2-13 |
| 4.3.2-14 | 30 | ▶ M | K5 | not yet stated | X2, Exercise 4.3.2-14 |

### Lean

The handbook's Lean project does not yet contain statements for this file. The one ingredient that Mathlib supplies is the inverse of a number modulo $n$ when the two are coprime, which is what the constants $c_{ij}$ are; the mixed-radix conversion, the comparison and the theorem of Szabó are not formalised.

### Notes and history

The conversion to mixed-radix digits with the constants $c_{ij}$ is due to H. L. Garner (1959), and A. S. Fraenkel gave another parallel method in 1964. Residue arithmetic for machines was first published by Svoboda and Valach in 1955. The theorem on the size of a number is due to N. Szabó (1961); the proof above is the argument of Theorem 4.3.2S. The exact solution of linear systems by prime moduli is due to Borosh and Fraenkel (1966), with later improvements by Fraenkel and Loewenthal (1971).
