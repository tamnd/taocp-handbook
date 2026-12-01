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

A residue representation writes an integer $u$ as the list of its remainders $(u\bmod m_1,\ldots,u\bmod m_r)$ for fixed moduli. The ring operations are done in each coordinate. This file defines the representation, shows that it is a ring homomorphism, and proves the Chinese remainder theorem, which says that the list determines $u$ inside any window of $m=m_1\cdots m_r$ consecutive integers.

### The ideas

**Remainders are independent.** A product $uv$ has the same remainder modulo $m_j$ as $(u\bmod m_j)(v\bmod m_j)$. So the sum, the difference and the product of two numbers are found from the two lists of remainders, one coordinate at a time, with $r$ independent one-place computations.

**The window.** If the moduli are pairwise coprime, two integers in a window of length $m$ with the same list are equal. Since there are exactly $m$ lists and $m$ integers, every list occurs once. So a list stands for exactly one integer of the window, and the window may be $[0,m)$ or a window symmetric about $0$.

**Two proofs, two uses.** The pigeonhole proof says that a solution exists and gives only the method of trying all numbers. The construction by the numbers $M_j$ gives a formula, but with large numbers. The next file gives the practical method.

### Definitions, results and proofs

**Definition C4.4.3.2.1 (residue representation, TAOCP Section 4.3.2).** Let $m_1,\ldots,m_r$ be positive integers that are pairwise coprime, and let $m=m_1\cdots m_r$. The residue representation of an integer $u$ is the list $(u_1,\ldots,u_r)$ with $u_j=u\bmod m_j$ and $0\le u_j<m_j$.

Node: 4.3.2-def-residue · Lean: not yet stated

*Explanation.* The list is the image of $u$ under the map $\mathbb Z\to\mathbb Z/m_1\times\cdots\times\mathbb Z/m_r$. The map depends on $u$ only through $u\bmod m$, because $m_j\mid m$.

*Example.* For the moduli $(3,5,7)$ and $u=52$, the list is $(1,2,3)$, since $52=17\cdot3+1=10\cdot5+2=7\cdot7+3$. For $u=-1$ the list is $(2,4,6)$.

**Theorem C4.4.3.2.2 (the ring operations in each coordinate, TAOCP Section 4.3.2, eqs. (2) to (4)).** For integers $u,v$ with lists $(u_j)$ and $(v_j)$, the lists of $u+v$, $u-v$ and $uv$ are $((u_j+v_j)\bmod m_j)$, $((u_j-v_j)\bmod m_j)$ and $((u_jv_j)\bmod m_j)$.

Node: 4.3.2-thm-ring · Lean: not yet stated

*Explanation.* Reduction modulo each $m_j$ commutes with the three ring operations, so the list of a result is found without the numbers themselves. Division is not on the list: the residues of a quotient are not fixed by the residues of the operands in general.

*Example.* With the moduli $(3,5,7)$, take $u=52$ with list $(1,2,3)$ and $v=-1$ with list $(2,4,6)$. The sum list is $(3\bmod3,6\bmod5,9\bmod7)=(0,1,2)$, and $u+v=51$ has $51\bmod3=0$, $51\bmod5=1$, $51\bmod7=2$. The product list is $(2,8\bmod5,18\bmod7)=(2,3,4)$, and $uv=-52$ has $-52\bmod3=2$, $-52\bmod5=3$, $-52\bmod7=4$.

*Proof.* If $x\equiv x'$ and $y\equiv y'$ modulo $m_j$, then $x\pm y\equiv x'\pm y'$ and $xy\equiv x'y'$. Apply this with $x'=u\bmod m_j$ and $y'=v\bmod m_j$. Two integers with the same residue modulo $m_j$ are congruent, and conversely. $\square$

**Theorem C4.4.3.2.3 (the Chinese remainder theorem, TAOCP Theorem 4.3.2C).** Suppose the positive integers $m_1,\ldots,m_r$ are pairwise coprime and $m=m_1\cdots m_r$. For any integers $a,u_1,\ldots,u_r$, the window $a\le u<a+m$ holds one and only one integer $u$ with $u\equiv u_j\pmod{m_j}$ for $1\le j\le r$.

Node: Theorem 4.3.2C · Lean: not yet stated

*Explanation.* The integers with the given residues form one class modulo $m$, and a window of $m$ consecutive integers meets each class once. The number $a$ picks the window: $a=0$ gives $[0,m)$, and for odd $m$ the choice $a=-(m-1)/2$ gives a window symmetric about $0$.

*Example (the constructive method).* For $(m_1,m_2,m_3)=(3,5,7)$, $m=105$ and $a=0$. The numbers $M_j$ taken modulo $105$ are $M_1=35^2\bmod105=70$, $M_2=21^4\bmod105=21$ and $M_3=15^6\bmod105=15$. These satisfy $70\equiv1\pmod3$, $21\equiv1\pmod5$ and $15\equiv1\pmod7$, and each vanishes modulo the other two moduli. For the list $(1,2,3)$ the sum is $1\cdot70+2\cdot21+3\cdot15=157$, and $157\bmod105=52$, as in the example of the definition.

*Proof of uniqueness.* If $u$ and $v$ both satisfy the conditions, then $u-v$ is a multiple of each $m_j$. The $m_j$ are pairwise coprime, so $m\mid u-v$. Both lie in a window of length $m$, so $|u-v|<m$ and $u=v$.

*Proof of existence, first method.* By uniqueness, the $m$ integers of the window have pairwise different lists $(u\bmod m_1,\ldots,u\bmod m_r)$. There are exactly $m_1\cdots m_r=m$ lists with $0\le u_j<m_j$, so each list occurs once.

*Proof of existence, second method.* Because $m_j$ and $m/m_j$ are coprime, the number $M_j=(m/m_j)^{\varphi(m_j)}$ satisfies $M_j\equiv1\pmod{m_j}$ by Euler's theorem, and $M_j\equiv0\pmod{m_k}$ for $k\ne j$. Then $u=a+\bigl((u_1M_1+\cdots+u_rM_r-a)\bmod m\bigr)$ lies in the window, since the mod is in $[0,m)$, and is congruent to $u_jM_j\equiv u_j$ modulo $m_j$ as the other terms vanish. $\square$

**Example C4.4.3.2.4 (a number from its residues modulo 3, 5 and 7).** Find $u$ with $0\le u<105$ and $u\equiv2\pmod3$, $u\equiv3\pmod5$, $u\equiv4\pmod7$. The numbers $M_j$ of the second proof give $2\cdot70+3\cdot21+4\cdot15=263$ and $263\bmod105=53$. Check: $53=17\cdot3+2$, $53=10\cdot5+3$, $53=7\cdot7+4$. The list $(2,3,4)$ stands for $53$ and, in a window $-52\le u\le52$, for $53-105=-52$, which is the product of the example above.

Node: 4.3.2-ex-three-moduli · Lean: not yet stated

### Algorithms and programs

**Algorithm C4.4.3.2.5 (the ring operations on lists).** Input: two lists $u=(u_j)$, $v=(v_j)$ with $0\le u_j,v_j<m_j$ and an operation of $+,-,\times$. Output: the list of the result.

Node: 4.3.2-alg-ring · Lean: not yet stated

*The idea.* Do the operation in each coordinate and reduce it by the modulus of that coordinate.

```text
for j from 1 to r:
    w[j] <- (u[j] op v[j]) mod m[j]
```

*A worked run.* Take the moduli $(3,5,7)$, $u=10$ with list $(1,0,3)$ and $v=12$ with list $(0,2,5)$.

| $j$ | $m_j$ | $u_j$ | $v_j$ | $(u_j+v_j)\bmod m_j$ | $u_jv_j\bmod m_j$ |
|---|---|---|---|---|---|
| 1 | 3 | 1 | 0 | 1 | 0 |
| 2 | 5 | 0 | 2 | 2 | 0 |
| 3 | 7 | 3 | 5 | 1 | 1 |

The sum list $(1,2,1)$ is the list of $22$. The product list $(0,0,1)$ is the list of $15$, not of $120$: the product left the range $[0,105)$, and the list alone does not show it.

*Invariant.* After the pass $j$, $w_j=(u\ \text{op}\ v)\bmod m_j$ by the theorem. The coordinates do not interact, so the passes may run at the same time.

*Cost.* One one-place operation and one reduction for each coordinate, in all $O(r)$ operations. For a number of $n$ places in radix $b$, taking $r\approx n$ moduli below $b$ gives time linear in $n$ for the three operations, against $n^2$ for the product of Section 4.3.1. The cost of the conversion in and out is in the next file.

### The exercises

The exercises of this file are Exercise 4.3.2-1 (a number from three residues), Exercise 4.3.2-2 (the theorem for real numbers) and Exercise 4.3.2-3 (the theorem for moduli with common factors). The table of all 14 exercises of Section 4.3.2 is in the last file of this chapter.

### Lean

Nothing of this file is stated in the handbook's Lean project yet. Mathlib has the theorem in the forms `Nat.chineseRemainder` (two coprime moduli, with a solution given as a subtype of congruences), `Nat.chineseRemainderOfList` (a list of pairwise coprime moduli) and `ZMod.chineseRemainder` (the ring isomorphism of `ZMod (m * n)` with `ZMod m × ZMod n` for coprime `m` and `n`). These names were read in a Mathlib source. The ring operations of the residue list are the statement that this map is a ring homomorphism.

### Notes and history

The text names Sun Tsu and Ch'in Chiu-Shao as the early authors of special and general cases. The book dates the first general statement and proof to Ch'in Chiu-Shao in 1247. Residue arithmetic for machines was first published by Svoboda and Valach (1955), and found again on its own by Garner (1959).
