---
title: Residue representation and the Chinese remainder theorem
follows: "4.3.2"
nodes: [4.3.2-def-residue, 4.3.2-thm-ring, Theorem 4.3.2C, 4.3.2-ex-three-moduli]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Residue representation and the Chinese remainder theorem

### Overview

Carries are what make multiplication slow, and they come from the positional system: the digits of a number are tied together by the radix. A residue representation cuts the ties. An integer $u$ is written as the list of its remainders $(u\bmod m_1,\ldots,u\bmod m_r)$ for fixed moduli, and the ring operations are done in each place separately. Two things have to be settled before this is a number system: that the operations on lists really compute the operations on integers, and that a list determines the integer. The first is a short calculation with congruences; the second is the Chinese remainder theorem, which says that the list fixes $u$ inside any window of $m=m_1\cdots m_r$ consecutive integers.

### The ideas

A product $uv$ has the same remainder modulo $m_j$ as $(u\bmod m_j)(v\bmod m_j)$, and likewise for sums and differences. So the list of $u+v$, $u-v$ or $uv$ comes from the two lists by $r$ independent one-place computations, and no place waits for another.

For the converse, count. If the moduli are pairwise coprime, two integers of one window with the same list are equal, because their difference is divisible by every $m_j$ and hence by $m$. A window holds $m$ integers and there are exactly $m$ lists, so a list that is hit by at most one integer is hit by exactly one. Every list therefore stands for one integer of the window, which may be $[0,m)$ or, for odd $m$, a window centred at $0$ that lets negative numbers in.

Counting only shows that a solution exists. A second proof builds it from the numbers $M_j$ that are $1$ modulo $m_j$ and $0$ modulo the others, at the price of numbers as large as $m$.

### Definitions, results and proofs

The first definition fixes what is stored, and the theorem after it says that arithmetic on the stored lists is the arithmetic of the integers.

**Definition C4.4.3.2.1 (residue representation, TAOCP Section 4.3.2).** Let $m_1,\ldots,m_r$ be positive integers that are pairwise coprime, and let $m=m_1\cdots m_r$. The residue representation of an integer $u$ is the list $(u_1,\ldots,u_r)$ with $u_j=u\bmod m_j$ and $0\le u_j<m_j$.

Node: 4.3.2-def-residue · Lean: not yet stated

The list is the image of $u$ under the map $\mathbb Z\to\mathbb Z/m_1\times\cdots\times\mathbb Z/m_r$. Since each $m_j$ divides $m$, the list depends on $u$ only through $u\bmod m$.

For the moduli $(3,5,7)$ and $u=52$ the list is $(1,2,3)$, because $52=17\cdot3+1=10\cdot5+2=7\cdot7+3$. A negative number has a list as well: for $u=-1$ it is $(2,4,6)$.

**Theorem C4.4.3.2.2 (the ring operations in each coordinate, TAOCP Section 4.3.2, eqs. (2) to (4)).** For integers $u,v$ with lists $(u_j)$ and $(v_j)$, the lists of $u+v$, $u-v$ and $uv$ are $((u_j+v_j)\bmod m_j)$, $((u_j-v_j)\bmod m_j)$ and $((u_jv_j)\bmod m_j)$.

Node: 4.3.2-thm-ring · Lean: not yet stated

Reduction modulo each $m_j$ commutes with the three ring operations, so the list of a result is found without ever forming the numbers. Division is missing from the theorem for a reason: the residues of a quotient are not determined by the residues of the operands.

With the moduli $(3,5,7)$, take $u=52$ with list $(1,2,3)$ and $v=-1$ with list $(2,4,6)$. The sum list is $(3\bmod3,6\bmod5,9\bmod7)=(0,1,2)$, and indeed $u+v=51$ has $51\bmod3=0$, $51\bmod5=1$, $51\bmod7=2$. The product list is $(2,8\bmod5,18\bmod7)=(2,3,4)$, and $uv=-52$ has $-52\bmod3=2$, $-52\bmod5=3$, $-52\bmod7=4$.

*Proof.* The one fact needed is that congruences can be added, subtracted and multiplied: if $x\equiv x'$ and $y\equiv y'$ modulo $m_j$, then $x\pm y\equiv x'\pm y'$ and $xy\equiv x'y'$. Apply this with $x'=u\bmod m_j$ and $y'=v\bmod m_j$. Two integers with the same remainder modulo $m_j$ are congruent, and conversely, so the remainder of the result is the remainder of the operation on the remainders. $\square$

Lists are useful only if they can be read back, and this is the reason the moduli have to be coprime.

**Theorem C4.4.3.2.3 (the Chinese remainder theorem, TAOCP Theorem 4.3.2C).** Suppose the positive integers $m_1,\ldots,m_r$ are pairwise coprime and $m=m_1\cdots m_r$. For any integers $a,u_1,\ldots,u_r$, the window $a\le u<a+m$ holds one and only one integer $u$ with $u\equiv u_j\pmod{m_j}$ for $1\le j\le r$.

Node: Theorem 4.3.2C · Lean: not yet stated

The integers with the given residues form one class modulo $m$, and a window of $m$ consecutive integers meets each class once. The choice $a=0$ gives $[0,m)$, and for odd $m$ the choice $a=-(m-1)/2$ gives a window symmetric about $0$.

The constructive proof is easiest to follow in a case. For $(m_1,m_2,m_3)=(3,5,7)$ the product is $m=105$, and the window starts at $a=0$. The numbers $M_j$ taken modulo $105$ are $M_1=35^2\bmod105=70$, $M_2=21^4\bmod105=21$ and $M_3=15^6\bmod105=15$. They satisfy $70\equiv1\pmod3$, $21\equiv1\pmod5$ and $15\equiv1\pmod7$, and each vanishes modulo the other two moduli. For the list $(1,2,3)$ the sum is $1\cdot70+2\cdot21+3\cdot15=157$, and $157\bmod105=52$, the number that gave the list in the definition above.

*Proof.* Uniqueness is the easy half. If $u$ and $v$ both satisfy the conditions, then $u-v$ is a multiple of each $m_j$, and since the $m_j$ are pairwise coprime, $m\mid u-v$. Both lie in a window of length $m$, so $|u-v|<m$ and $u=v$.

Existence can be shown in two ways. The first turns uniqueness into existence by counting. The $m$ integers of the window have pairwise different lists $(u\bmod m_1,\ldots,u\bmod m_r)$, by uniqueness, and there are exactly $m_1\cdots m_r=m$ lists with $0\le u_j<m_j$, so each list occurs once.

The second proof is a formula. Because $m_j$ and $m/m_j$ are coprime, the number $M_j=(m/m_j)^{\varphi(m_j)}$ satisfies $M_j\equiv1\pmod{m_j}$ by Euler's theorem, and $M_j\equiv0\pmod{m_k}$ for $k\ne j$. Put $u=a+\bigl((u_1M_1+\cdots+u_rM_r-a)\bmod m\bigr)$. The mod is in $[0,m)$, so $u$ lies in the window. Modulo $m_j$ every term of the sum except $u_jM_j\equiv u_j$ vanishes, so $u\equiv u_j$. $\square$

**Example C4.4.3.2.4 (a number from its residues modulo 3, 5 and 7).** Find $u$ with $0\le u<105$ and $u\equiv2\pmod3$, $u\equiv3\pmod5$, $u\equiv4\pmod7$. The numbers $M_j$ of the second proof give $2\cdot70+3\cdot21+4\cdot15=263$ and $263\bmod105=53$. Check: $53=17\cdot3+2$, $53=10\cdot5+3$, $53=7\cdot7+4$.

Node: 4.3.2-ex-three-moduli · Lean: not yet stated

The list $(2,3,4)$ stands for $53$ in the window $[0,105)$ and for $53-105=-52$ in the window $-52\le u\le52$, which is the product found above. The same list names different integers in different windows, so a program must fix the window in advance.

### Algorithms and programs

**Algorithm C4.4.3.2.5 (the ring operations on lists).** Input: two lists $u=(u_j)$, $v=(v_j)$ with $0\le u_j,v_j<m_j$ and an operation of $+,-,\times$. Output: the list of the result.

Node: 4.3.2-alg-ring · Lean: not yet stated

Do the operation in each coordinate and reduce it by the modulus of that coordinate.

```text
for j from 1 to r:
    w[j] <- (u[j] op v[j]) mod m[j]
```

Take the moduli $(3,5,7)$, $u=10$ with list $(1,0,3)$ and $v=12$ with list $(0,2,5)$.

| $j$ | $m_j$ | $u_j$ | $v_j$ | $(u_j+v_j)\bmod m_j$ | $u_jv_j\bmod m_j$ |
|---|---|---|---|---|---|
| 1 | 3 | 1 | 0 | 1 | 0 |
| 2 | 5 | 0 | 2 | 2 | 0 |
| 3 | 7 | 3 | 5 | 1 | 1 |

The sum list $(1,2,1)$ is the list of $22$. The product list $(0,0,1)$ is the list of $15$, not of $120$: the product left the range $[0,105)$, and the list alone does not show it. This is the first sign of the weakness named in the introduction, that overflow is invisible.

The algorithm is correct because after pass $j$ the entry $w_j$ is $(u\ \text{op}\ v)\bmod m_j$, by Theorem C4.4.3.2.2. The coordinates do not interact, so the passes may run at the same time, and the whole list costs $O(r)$ operations. For a number of $n$ places in radix $b$, taking $r\approx n$ moduli below $b$ gives time linear in $n$ for all three operations, against $n^2$ for the product of Section 4.3.1. What the conversion into and out of the representation costs is the subject of the next two files.

### The exercises

Exercise 4.3.2-1, a number from three residues, is Example C4.4.3.2.4 with other data. Exercise 4.3.2-2 tests whether the proof of the theorem needs the numbers to be integers, and Exercise 4.3.2-3 asks what survives when the moduli have common factors. The table of all 14 exercises of Section 4.3.2 is in the last file of this chapter.

### Lean

The handbook's Lean project does not yet contain statements for this file. Mathlib has the theorem for two coprime moduli, for a list of pairwise coprime moduli, and as a ring isomorphism of $\mathbb Z/mn$ with $\mathbb Z/m\times\mathbb Z/n$. That isomorphism is exactly the statement that the map from an integer to its list is a ring homomorphism, so the ring operations on lists are covered in that form; the construction by the numbers $M_j$ is not.

### Notes and history

Sun Tsu and Ch'in Chiu-Shao in China are the early authors of special and general cases of the theorem, and the first general statement with a proof is dated to Ch'in Chiu-Shao, 1247. Residue arithmetic for machines was first published by Svoboda and Valach (1955), and found again independently by Garner (1959).
