---
title: Choosing the moduli
follows: "4.3.2"
nodes: [4.3.2-def-moduli-2k, 4.3.2-alg-greedy]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Choosing the moduli

### Overview

The range $m=m_1\cdots m_r$ should be as large as possible for the work done, and the one-place operations should be cheap. Two rules serve this. The first takes the largest odd numbers below the word size that are pairwise coprime. The second takes moduli of the form $2^e-1$, for which the reduction is a shift and an end-around carry, and it needs the rule for $\gcd(2^e-1,2^f-1)$. This file gives both, with the proofs of the operations and the conversion into the representation.

### The ideas

**Odd moduli make a symmetric range.** If all $m_j$ are odd, $m$ is odd and every list stands for exactly one integer in $-m/2<u<m/2$. The range is symmetric about $0$, and a negative number has the list of its residues.

**Addition needs no division.** For $0\le u_j,v_j<m_j$, the sum modulo $m_j$ is $u_j+v_j$ minus $m_j$ when the sum is at least $m_j$, and the difference is $u_j-v_j$ plus $m_j$ when $u_j<v_j$. Only the product needs a division.

**Powers of two minus one.** Since $2^e\equiv1\pmod{2^e-1}$, a number is congruent to the sum of its blocks of $e$ bits. This is the rule of casting out nines in radix $2^e$.

### Definitions, results and proofs

**Definition C4.4.3.2.4 (moduli of the form $2^e-1$ and their relaxed residues, TAOCP Section 4.3.2).** A modulus is $m_j=2^{e_j}-1$. A relaxed residue of $u$ modulo $m_j$ is any integer $u_j$ with $0\le u_j<2^{e_j}$ and $u_j\equiv u\pmod{m_j}$. So $u_j=m_j$ is allowed as another name of $u_j=0$.

Node: 4.3.2-def-moduli-2k · Lean: not yet stated

*Explanation.* The relaxed residue is any $e_j$-bit number. The change does not touch Theorem C, since the list is read modulo $m_j$.

*Example.* Modulo $2^3-1=7$, the numbers $3$ and $10$ have the relaxed residue $3$ and $3$ (as $10\bmod7=3$), and $0$ and $7$ both stand for the class of $0$. The only values with two names are $0$ and $7$, so there are $8$ values for $7$ classes.

**Lemma C4.4.3.2.5 (the gcd of two numbers of this form, TAOCP Section 4.3.2, eqs. (19) and (20)).** For positive integers $e,f$: $(2^e-1)\bmod(2^f-1)=2^{e\bmod f}-1$ and $\gcd(2^e-1,2^f-1)=2^{\gcd(e,f)}-1$. In particular $2^e-1$ and $2^f-1$ are coprime if and only if $e$ and $f$ are coprime.

Node: 4.3.2-lem-gcd-2k · Lean: Nat.pow_sub_one_mod_pow_sub_one, Nat.pow_sub_one_gcd_pow_sub_one

*Proof.* Write $e=qf+s$ with $0\le s<f$. Since $2^f\equiv1\pmod{2^f-1}$, we have $2^e=(2^f)^q2^s\equiv2^s$, so $2^e-1\equiv2^s-1$. The number $2^s-1$ is in $[0,2^f-1)$ because $s<f$, so it is the remainder. This proves the first claim. For the second, let $g(e,f)=\gcd(2^e-1,2^f-1)$. By the first claim and $\gcd(x,y)=\gcd(y,x\bmod y)$, $g(e,f)=g(f,e\bmod f)$ for $f\ge1$. The Euclidean algorithm on $(e,f)$ goes through the same pairs. It ends with $g(d,0)=\gcd(2^d-1,0)=2^d-1$ where $d=\gcd(e,f)$. $\square$

*Example.* $\gcd(2^{12}-1,2^{18}-1)=\gcd(4095,262143)=63=2^6-1$, and $\gcd(12,18)=6$. Also $(2^{12}-1)\bmod(2^5-1)=4095\bmod31=3=2^{12\bmod5}-1=2^2-1$. For $e=16,15,13,11$ the exponents are pairwise coprime, so the four numbers $2^{16}-1,2^{15}-1,2^{13}-1,2^{11}-1$ are pairwise coprime. Their product is $36005160689752065$, which is larger than $2^{54}$ and smaller than $2^{55}$.

**Theorem C4.4.3.2.6 (the operations on relaxed residues, TAOCP Section 4.3.2, eqs. (16) to (18)).** Let $e\ge1$, $0\le u,v<2^e$. Define $u\oplus v=(u+v)\bmod2^e+[u+v\ge2^e]$, $u\otimes v=(uv\bmod2^e)\oplus\lfloor uv/2^e\rfloor$ and $u\ominus v=(u-v)\bmod2^e-[u<v]$. Each result lies in $[0,2^e)$ and is congruent to $u+v$, $uv$ and $u-v$ modulo $2^e-1$.

Node: 4.3.2-thm-end-around · Lean: not yet stated

*Proof.* Put $M=2^e-1$. If $u+v<2^e$ then $u\oplus v=u+v$. Otherwise $u+v=2^e+t$ with $0\le t\le2^e-2$, since $u+v\le2^{e+1}-2$, and $u\oplus v=t+1\le2^e-1$, while $u+v=2^e+t\equiv1+t\pmod M$. For the product let $uv=h2^e+l$ with $0\le l<2^e$. Since $uv\le(2^e-1)^2<2^{2e}$, also $h<2^e$. Then $uv\equiv h+l\pmod M$ and $l\oplus h$ is in range and congruent to $h+l$ by the first part. For the difference, if $u\ge v$ the result is $u-v$. If $u<v$ then $(u-v)\bmod2^e=u-v+2^e\ge1$, and the result $u-v+2^e-1\equiv u-v\pmod M$ lies in $[0,2^e-1)$. $\square$

*Example.* With $e=5$ ($M=31$): $25\oplus20$ has the sum $45=32+13$, so the result is $13+1=14$, and $45\bmod31=14$. The product $25\otimes20$ has $500=15\cdot32+20$, so it is $20\oplus15=35\bmod32+1=4$, and $500\bmod31=4$. Also $16\oplus15=31$, which names the class $0$. An exhaustive run over all $32\cdot32$ pairs for $e=5$ confirmed the three claims for $\oplus$ and $\otimes$.

**Lemma C4.4.3.2.7 (the conversion into the representation, TAOCP Section 4.3.2, eqs. (21) and (22)).** If $u=a_tA^t+\cdots+a_1A+a_0$ with $A=2^e$ and $0\le a_k<2^e$, then $u\equiv a_t+\cdots+a_0\pmod{2^e-1}$, and the relaxed residue is $a_t\oplus\cdots\oplus a_0$.

Node: 4.3.2-lem-casting-out · Lean: not yet stated

*Proof.* $A\equiv1\pmod{2^e-1}$. Each $\oplus$ keeps the class and stays in $[0,2^e)$ by the theorem. $\square$

*Example.* Take $u=1000$ and the moduli $31,15,7$ (exponents $5,4,3$, pairwise coprime, $m=3255$). With $e=5$ the blocks are $31,8$ (since $1000=31\cdot32+8$), and $31\oplus8=(39\bmod32)+1=8$. With $e=4$ the blocks are $3,14,8$, and $3\oplus14=(17\bmod16)+1=2$, $2\oplus8=10$. With $e=3$ the blocks are $1,7,5,0$ and the sums are $1\oplus7=1$, $1\oplus5=6$, $6\oplus0=6$. The list is $(8,10,6)$, and indeed $1000\bmod31=8$, $1000\bmod15=10$, $1000\bmod7=6$.

### Algorithms and programs

**Algorithm C4.4.3.2.8 (the greedy choice of odd moduli, TAOCP Section 4.3.2, eq. (13)).** Input: a word size $w$ and the number $r$ of moduli. Output: odd pairwise coprime moduli below $w$, chosen from the top.

Node: 4.3.2-alg-greedy · Lean: not yet stated

*The idea.* Scan the odd numbers downwards from $w-1$ or $w-2$ and keep a number if it is coprime to every number kept before.

*The steps.*

```text
M <- empty list
c <- largest odd number below w
while length(M) < r:
    if gcd(c, x) = 1 for every x in M: append c to M
    c <- c - 2
```

*A worked run.* For $w=60$ the scan starts at $59$. Keep $59$. Keep $57$ (gcd with $59$ is $1$). Keep $55$. Keep $53$. Reject $51=3\cdot17$ (gcd with $57=3\cdot19$ is $3$). Keep $49$. Keep $47$, because $\gcd(47,x)=1$ for all of $59,57,55,53,49$. The first six moduli are $59,57,55,53,49,47$, and the program confirms the next two as $43,41$. The product of the first four is $9803145$, and the product of the first six is $22576642935$, against $60^6=46656000000$.

*Invariant.* The list $M$ is pairwise coprime and contains the largest odd numbers that were accepted by the rule. The loop ends after at most $w/2$ steps.

*Cost.* Each step computes at most $|M|$ gcds, by Euclid's algorithm of Section 4.5.2, so the cost is $O(w\,r\log w)$ operations.

**Remark C4.4.3.2.9.** The greedy list is not always the best. Exercise 4.3.2-5 asks whether it gives the largest product of odd pairwise coprime numbers below a bound.

### The exercises

The exercises of this file are Exercise 4.3.2-4 (continue the greedy list), Exercise 4.3.2-5 (the optimality of the greedy list), and Exercise 4.3.2-6 (the inverse of $2^e-1$ modulo $2^f-1$). The table of all 14 exercises of Section 4.3.2 is in the last file of this chapter.

### Lean

The handbook's Lean project has no statement for this file yet. Mathlib has both parts of the Lemma on the gcd: `Nat.pow_sub_one_mod_pow_sub_one` states $(a^c-1)\bmod(a^b-1)=a^{c\bmod b}-1$ and `Nat.pow_sub_one_gcd_pow_sub_one` states $\gcd(a^b-1,a^c-1)=a^{\gcd(b,c)}-1$. Both names were read in a Mathlib source.

### Notes and history

The use of moduli of the form $2^e-1$ was suggested for hardware by Fraenkel in 1961, and Schönhage showed several advantages in 1966, as the section reports.
