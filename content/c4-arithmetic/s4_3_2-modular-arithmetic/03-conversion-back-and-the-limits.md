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

A list of residues is only useful if it can be turned back into a number in positional notation. The formula of the constructive proof of the Chinese remainder theorem works with numbers as large as $m$. The method of Garner uses only arithmetic modulo the single moduli, and its result is a mixed-radix number, whose digits also order two modular numbers by the usual lexicographic rule. The theorem of Szabó says that no simple function of one residue can replace this conversion for the order. The file ends with the uses and the limits of the system.

### The ideas

**A mixed radix with the moduli as radixes.** Every $u$ with $0\le u<m$ can be written $u=v_1+v_2m_1+v_3m_1m_2+\cdots+v_rm_1\cdots m_{r-1}$ with $0\le v_j<m_j$. The digits $v_j$ are found one at a time. The digit $v_j$ is forced by the congruence modulo $m_j$ once $v_1,\ldots,v_{j-1}$ are known.

**All the work is modulo $m_j$.** The step for $v_j$ subtracts the known digits and multiplies by the inverses $c_{ij}$ of $m_i$ modulo $m_j$, and it does so modulo $m_j$ only. This is the arithmetic that the representation already has.

**Order from the digits.** Since the weights $m_1\cdots m_{j-1}$ increase and each $v_j<m_j$, the order of two numbers in $[0,m)$ is the lexicographic order of the digits read from $v_r$ down to $v_1$.

### Definitions, results and proofs

**Corollary C4.4.3.2.12 (comparison by the digits).** For $0\le u,u'<m$ with digits $(v_j)$ and $(v'_j)$, $u<u'$ if and only if $(v_r,\ldots,v_1)$ is lexicographically smaller than $(v'_r,\ldots,v'_1)$.

Node: 4.3.2-cor-compare · Lean: not yet stated

*Explanation.* The digits are a positional notation, so they order numbers as ordinary digits do. The residues carry no such order, so a comparison costs a conversion.

*Example.* The worked run of the conversion below gives $52$ the digits $(v_3,v_2,v_1)=(3,2,1)$ and $104$ the digits $(6,4,2)$. The comparison finds $3<6$, so $52<104$. For the numbers $19$ and $23$: the residues of $19$ are $(1,4,5)$ with digits $v_1=1$, $v_2=(4-1)\cdot2\bmod5=1$, $v_3$: $(5-1)\cdot5\bmod7=6$, $(6-1)\cdot3\bmod7=1$, so $v_3=1$, and $19=(1\cdot5+1)\cdot3+1$. For $23$ the residues are $(2,3,2)$ with $v_1=2$, $v_2=(3-2)\cdot2=2$, $v_3$: $(2-2)\cdot5=0$, $(0-2)\cdot3\bmod7=1$, so $v_3=1$, and $23=(1\cdot5+2)\cdot3+2$. The digits $(1,1,1)$ and $(1,2,2)$ give $19<23$ by the second digit.

*Proof.* If $v_r\ne v'_r$ the number with the larger $v_r$ is larger, since the rest is below $m_1\cdots m_{r-1}$. If $v_r=v'_r$ cancel that term and repeat. $\square$

**Theorem C4.4.3.2.13 (the theorem of Szabó, TAOCP Theorem 4.3.2S).** Let $m_1,\ldots,m_r$ be pairwise coprime with $m_1<\sqrt m$, and let $L$ be any integer with $m_1\le L\le m-m_1$. Let $g$ be a function on $\{0,\ldots,m_1-1\}$ that takes fewer than $m_1$ values. Then there are integers $u,v$ with $0\le u<L\le v<m$ such that $g(u\bmod m_1)=g(v\bmod m_1)$ and $u\equiv v\pmod{m_j}$ for $2\le j\le r$.

Node: Theorem 4.3.2S · Lean: not yet stated

*Explanation.* The theorem says that if a test of the size of $u$ uses the residues $u_2,\ldots,u_r$ and only a summary $g(u_1)$ of $u_1$ that forgets something, then it fails for the threshold $L$: it gives the same answer for a number below $L$ and a number at or above $L$. The same holds for any $m_j$ in place of $m_1$ with $m_j<\sqrt m$.

*Example.* Take $m_1=3$, $m_2=5$, so $m=15$ and $m_1<\sqrt{15}$. Let $g$ forget the difference between the residues $0$ and $1$ modulo $3$. Take $L=7$. The pair $(u,v)=(3,13)$ has $3<7\le13<15$, both residues modulo $3$ are in $\{0,1\}$ ($0$ and $1$), and $3\equiv13\pmod5$. So the rule "the answer depends on $g(u\bmod3)$ and $u\bmod5$" gives the same answer for $3$ and $13$, which lie on the two sides of $L=7$.

*Proof.* Since $g$ takes fewer than $m_1$ values, two different residues $a\ne b$ modulo $m_1$ have $g(a)=g(b)$. By the Chinese remainder theorem there are integers $u\ne v$ in $[0,m)$ with $u\equiv a$, $v\equiv b\pmod{m_1}$ and the same residue modulo each of $m_2,\ldots,m_r$. Among all pairs $(u,v)$ with $0\le u<v<m$ that satisfy the two conditions, take one with $u$ least. If $u\ge m_1$, then $(u-m_1,v-m_1)$ would satisfy them with a smaller first entry, so $u<m_1\le L$. If also $v\ge L$, the pair $(u,v)$ satisfies the claim. Otherwise $v<L$. The difference $v-u>0$ is a multiple of $m_2\cdots m_r=m/m_1$, so $v\ge m/m_1>m_1$, since $m_1<\sqrt m$. Put $u''=v-m_1$ and $v''=u+m-m_1$. Then $u''\equiv v$ and $v''\equiv u\pmod{m_1}$, so $g$ agrees on them. Modulo each $m_j$ with $j\ge2$ both are congruent to $u-m_1$. Also $0<u''<L$ because $m_1<v<L$, and $v''\ge m-m_1\ge L$ and $v''<m$ because $u<m_1$. So $(u'',v'')$ satisfies the claim. $\square$

### Algorithms and programs

**Algorithm C4.4.3.2.14 (the conversion of residues to mixed-radix digits, TAOCP Section 4.3.2, eqs. (23) to (26)).** Input: pairwise coprime moduli $m_1,\ldots,m_r$ with the constants $c_{ij}$ for $i<j$ such that $c_{ij}m_i\equiv1\pmod{m_j}$, and a list $(u_1,\ldots,u_r)$. Output: digits $(v_1,\ldots,v_r)$ with $u=\sum_{j}v_j\,m_1\cdots m_{j-1}$ in $[0,m)$ and $u\equiv u_j\pmod{m_j}$ for all $j$.

Node: 4.3.2-alg-mixed · Lean: not yet stated

*The idea.* Build $u$ from the low digits. After $v_1,\ldots,v_{j-1}$ are known, the partial number $x_{j-1}=\sum_{i<j}v_im_1\cdots m_{i-1}$ is fixed, and $v_j$ is the one digit that makes $x_{j-1}+v_jm_1\cdots m_{j-1}\equiv u_j\pmod{m_j}$.

*The steps.*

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

*A worked run.* Take the moduli $(3,5,7)$. The constants are $c_{12}=2$ (since $2\cdot3\equiv1\pmod5$), $c_{13}=5$ ($5\cdot3=15\equiv1\pmod7$) and $c_{23}=3$ ($3\cdot5=15\equiv1\pmod7$). For the list $(1,2,3)$:

| $j$ | $i$ | $t$ before | step | $t$ after | digit |
|---|---|---|---|---|---|
| 1 | | 1 | | | $v_1=1$ |
| 2 | 1 | 2 | $(2-1)\cdot2\bmod5$ | 2 | $v_2=2$ |
| 3 | 1 | 3 | $(3-1)\cdot5\bmod7$ | 3 | |
| 3 | 2 | 3 | $(3-2)\cdot3\bmod7$ | 3 | $v_3=3$ |

Then $u=(3\cdot5+2)\cdot3+1=52$. For the list $(2,4,6)$ the digits are $v_1=2$; $v_2=(4-2)\cdot2\bmod5=4$; for $j=3$: $(6-2)\cdot5\bmod7=6$ and $(6-4)\cdot3\bmod7=6$, so $v_3=6$. Then $u=(6\cdot5+4)\cdot3+2=104$, and indeed $104\equiv(2,4,6)$ and $104<105$. The window $-52\le u\le52$ takes $104-105=-1$.

*Invariant.* After the pass $j$ of the outer loop, the number $x_j=\sum_{i\le j}v_im_1\cdots m_{i-1}$ satisfies $0\le x_j<m_1\cdots m_j$ and $x_j\equiv u_i\pmod{m_i}$ for $i\le j$.

*Correctness.* Define $t_0=u_j$ and $t_k=(t_{k-1}-v_k)c_{kj}\bmod m_j$ for $k<j$. By induction, $t_k\equiv(u_j-x_k)\,(m_1\cdots m_k)^{-1}\pmod{m_j}$ with the inverse taken modulo $m_j$. For $k=0$ this is $t_0=u_j$ since $x_0=0$. If it holds for $k-1$, then $t_{k-1}-v_k\equiv(u_j-x_{k-1}-v_km_1\cdots m_{k-1})(m_1\cdots m_{k-1})^{-1}=(u_j-x_k)(m_1\cdots m_{k-1})^{-1}$, and the product with $c_{kj}=m_k^{-1}$ gives the claim for $k$. So the digit $v_j=t_{j-1}$ is $(u_j-x_{j-1})(m_1\cdots m_{j-1})^{-1}\bmod m_j$. It is the one value in $[0,m_j)$ that makes $x_j=x_{j-1}+v_jm_1\cdots m_{j-1}\equiv u_j\pmod{m_j}$. The congruences modulo $m_i$, $i<j$, are kept since the new term is a multiple of $m_i$. The bound $x_j<m_1\cdots m_j$ follows from $x_{j-1}<m_1\cdots m_{j-1}$ and $v_j\le m_j-1$. The second loop is Horner's rule for the mixed-radix sum. At $j=r$ the number $u=x_r$ is in $[0,m)$.

*Cost.* The inner step runs $1+2+\cdots+(r-1)=r(r-1)/2$ times, each a modular subtraction and a modular multiplication, and the second loop makes $r-1$ products of a growing number by a single-precision modulus. The total is $O(r^2)$ one-place operations. The constants $c_{ij}$ come from Euclid's extended algorithm (Section 4.5.2) once for the chosen moduli.

*Parallel form.* Start with $(v_1,\ldots,v_r)\leftarrow(u_1,\ldots,u_r)$. At time $j$, for $j=1,\ldots,r-1$, set $v_k\leftarrow(v_k-v_j)c_{jk}\bmod m_k$ for all $k$ with $j<k\le r$ at once. The digit $v_j$ is final when time $j$ begins, since only times $i<j$ change it. This takes $r-1$ rounds, against $r(r-1)/2$ steps in sequence. Exercise 4.3.2-7 rewrites the formulas with only $r-1$ constants.

**Analysis C4.4.3.2.15 (the uses and limits of the system, TAOCP Section 4.3.2).** The ring operations take $O(r)$ one-place operations, the conversion back takes $O(r^2)$, and comparison, the test of overflow and division need the conversion or more. So the system pays when many exact additions, subtractions and multiplications of large integers run between two conversions, with few divisions, comparisons and tests of overflow. It does not pay for a single product of two numbers given in positional notation.

Node: 4.3.2-note-use · Lean: not yet stated

*The idea.* Count the one-place operations of each kind of step and see which steps dominate a given program.

*Uses.* A standard use is a linear system with rational coefficients solved exactly: with prime moduli, the system is solved over each field $\mathbb Z/m_j$ on its own, and the answer is put together at the end by the conversion. A determinant with integer entries is found the same way, from its values modulo each prime, once $m$ exceeds twice a bound on its absolute value.

*Limits.* Exercise 4.3.2-12 shows that detecting overflow of a sum is as hard as comparing two numbers, and the theorem of Szabó says that a summary of one residue cannot replace the comparison. The quotient of two lists has no simple form in general. If the quotient is known to be exact and the divisor is coprime to every modulus, the division is a product by the inverse of the divisor in each coordinate.

*Example (an exact division).* With the moduli $(3,5,7)$, take $u=104$ with list $(2,4,6)$ and divide by $13$, which is coprime to $3$, $5$ and $7$. The inverses of $13$ modulo $3,5,7$ are $1,2,6$, since $13\equiv1$, $13\cdot2=26\equiv1\pmod5$ and $13\cdot6=78\equiv1\pmod7$. The list becomes $(2\cdot1\bmod3,4\cdot2\bmod5,6\cdot6\bmod7)=(2,3,1)$, which is the list of $8=104/13$.

### The exercises

The table lists the 14 exercises of Section 4.3.2.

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

The exercises of this file are Exercise 4.3.2-7 and Exercise 4.3.2-8 (variants and a proof of the conversion), Exercise 4.3.2-9 (the way back from the digits to the residues), Exercise 4.3.2-10 and Exercise 4.3.2-11 (a symmetric representation and the division by two), Exercise 4.3.2-12 (overflow) and Exercise 4.3.2-13 and Exercise 4.3.2-14 (automorphic numbers and a product modulo $2^q-1$ by a cyclic convolution).

### Lean

The handbook's Lean project has no statement for this file yet. The step of the conversion needs the inverse of $m_i$ modulo $m_j$. Mathlib has it as `ZMod.unitOfCoprime`, and `ZMod.coe_mul_inv_eq_one` states that $x\cdot x^{-1}=1$ in `ZMod n` when $x$ and $n$ are coprime. The mixed-radix digits and the theorem of Szabó are not yet stated.

### Notes and history

The conversion to mixed-radix digits with the constants $c_{ij}$ is due to H. L. Garner (1958), and A. S. Fraenkel gave another parallel method in 1964. Residue arithmetic for machines was first published by Svoboda and Valach in 1955. The theorem on the size of a number is due to N. Szabó (1961); the proof above follows the argument of the book. The exact solution of linear systems by prime moduli is due to Borosh and Fraenkel (1966), with later improvements by Fraenkel and Loewenthal (1971).
