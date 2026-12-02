---
title: Choosing the moduli
follows: "4.3.2"
nodes: [4.3.2-def-moduli-2k, 4.3.2-(19), 4.3.2-(16), 4.3.2-(22), 4.3.2-(13)]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Choosing the moduli

### Overview

The theory of the last file works for any pairwise coprime moduli, but on a machine some choices are far better than others. The range $m=m_1\cdots m_r$ should be as large as possible for the work done, and each one-place operation should be cheap. Two rules serve these aims. The first takes the largest odd numbers below the word size that are pairwise coprime, which gives the biggest range for a given $r$. The second takes moduli of the form $2^e-1$, for which reduction is a shift and an end-around carry, and to use it the moduli must be known to be coprime, which needs a rule for $\gcd(2^e-1,2^f-1)$. The rule turns out to be $\gcd(2^e-1,2^f-1)=2^{\gcd(e,f)}-1$, and the operations on such residues and the conversion of a binary number into its list are as cheap as the shift suggests.

### The ideas

Odd moduli make a symmetric range. If all $m_j$ are odd, then $m$ is odd and every list stands for exactly one integer with $-m/2<u<m/2$, so a negative number is just a list of residues like any other.

Addition modulo $m_j$ needs no division. For $0\le u_j,v_j<m_j$, the sum modulo $m_j$ is $u_j+v_j$ with $m_j$ subtracted when the sum reaches $m_j$, and the difference is $u_j-v_j$ with $m_j$ added when $u_j<v_j$. Only the product needs a real division.

Even that can be avoided with moduli $2^e-1$. Since $2^e\equiv1\pmod{2^e-1}$, a number is congruent to the sum of its blocks of $e$ bits. This is casting out nines, carried over from radix $10$ to radix $2^e$, and it means that the remainder is found by adding.

### Definitions, results and proofs

An ordinary remainder modulo $2^e-1$ wastes one pattern of the $e$ bits and makes the end-around carry awkward, so the definition allows that pattern.

**Definition C4.4.3.2.6 (moduli of the form $2^e-1$ and their relaxed residues, TAOCP Section 4.3.2).** A modulus is $m_j=2^{e_j}-1$. A relaxed residue of $u$ modulo $m_j$ is any integer $u_j$ with $0\le u_j<2^{e_j}$ and $u_j\equiv u\pmod{m_j}$. So $u_j=m_j$ is allowed as another name of $u_j=0$.

Node: 4.3.2-def-moduli-2k · Lean: not yet stated

Modulo $2^3-1=7$ the relaxed residues are the $8$ numbers $0,\ldots,7$. The number $10$ has the single relaxed residue $3$, and $14$ has the two relaxed residues $0$ and $7$. Only the class of $0$ has two names, so $8$ values cover $7$ classes. The change does not touch the Chinese remainder theorem C4.4.3.2.3, since a list of relaxed residues is still read modulo the $m_j$.

**Lemma C4.4.3.2.7 (the gcd of two numbers of this form, TAOCP Section 4.3.2, eqs. (19) and (20)).** For positive integers $e,f$: $(2^e-1)\bmod(2^f-1)=2^{e\bmod f}-1$ and $\gcd(2^e-1,2^f-1)=2^{\gcd(e,f)}-1$. In particular $2^e-1$ and $2^f-1$ are coprime if and only if $e$ and $f$ are coprime.

Node: 4.3.2-(19) · Lean: `Nat.pow_sub_one_mod_pow_sub_one` and `Nat.pow_sub_one_gcd_pow_sub_one`, from Mathlib

The remainder of $2^e-1$ on division by $2^f-1$ copies the remainder of $e$ on division by $f$. So Euclid's algorithm on the two numbers runs in step with Euclid's algorithm on the exponents, and a list of pairwise coprime exponents gives pairwise coprime moduli.

For example, $\gcd(2^{12}-1,2^{18}-1)=\gcd(4095,262143)=63=2^6-1$, and $\gcd(12,18)=6$. The first claim is visible in $(2^{12}-1)\bmod(2^5-1)=4095\bmod31=3=2^{12\bmod5}-1=2^2-1$. For $e=16,15,13,11$ the exponents are pairwise coprime, so the numbers $2^{16}-1$, $2^{15}-1$, $2^{13}-1$, $2^{11}-1$ are pairwise coprime. Their product is $36005160689752065$, larger than $2^{54}$ and smaller than $2^{55}$, so four moduli of at most $16$ bits cover a range of more than $54$ bits.

*Proof.* The key is that $2^f\equiv1$ modulo $2^f-1$, so powers of $2^f$ can be dropped. Write $e=qf+s$ with $0\le s<f$. Then $2^e=(2^f)^q2^s\equiv2^s$, so $2^e-1\equiv2^s-1$. The number $2^s-1$ is in $[0,2^f-1)$ because $s<f$, so it is the remainder. This proves the first claim. For the second, let $g(e,f)=\gcd(2^e-1,2^f-1)$. By the first claim and $\gcd(x,y)=\gcd(y,x\bmod y)$, $g(e,f)=g(f,e\bmod f)$ for $f\ge1$. Euclid's algorithm on $(e,f)$ goes through the same pairs, and it ends with $g(d,0)=\gcd(2^d-1,0)=2^d-1$ where $d=\gcd(e,f)$. $\square$

**Theorem C4.4.3.2.8 (the operations on relaxed residues, TAOCP Section 4.3.2, eqs. (16) to (18)).** Let $e\ge1$, $0\le u,v<2^e$. Define $u\oplus v=(u+v)\bmod2^e+[u+v\ge2^e]$, $u\otimes v=(uv\bmod2^e)\oplus\lfloor uv/2^e\rfloor$ and $u\ominus v=(u-v)\bmod2^e-[u<v]$. Each result lies in $[0,2^e)$ and is congruent to $u+v$, $uv$ and $u-v$ modulo $2^e-1$.

Node: 4.3.2-(16) · Lean: not yet stated

Since $2^e\equiv1$, a carry out of the top bit is worth $1$ in the class, so it is added back at the bottom, as in the end-around carry of ones' complement arithmetic. The high half of a product is added to its low half for the same reason, and a borrow out of the top is paid at the bottom.

Take $e=5$, so the modulus is $31$. For $25\oplus20$ the sum is $45=32+13$, so the result is $13+1=14$, and $45\bmod31=14$. For $25\otimes20$, $500=15\cdot32+20$, so the result is $20\oplus15=35\bmod32+1=4$, and $500\bmod31=4$. One more case matters: $16\oplus15=31$, which is the second name of the class $0$, so a result may be the modulus itself and not only $0$.

*Proof.* Put $M=2^e-1$. For the sum, if $u+v<2^e$ then $u\oplus v=u+v$. Otherwise $u+v=2^e+t$ with $0\le t\le2^e-2$, since $u+v\le2^{e+1}-2$, and $u\oplus v=t+1\le2^e-1$, while $u+v=2^e+t\equiv1+t\pmod M$. For the product let $uv=h2^e+l$ with $0\le l<2^e$. Since $uv\le(2^e-1)^2<2^{2e}$, also $h<2^e$. Then $uv\equiv h+l\pmod M$, and $l\oplus h$ is in range and congruent to $h+l$ by the first part. For the difference, if $u\ge v$ the result is $u-v$. If $u<v$ then $(u-v)\bmod2^e=u-v+2^e\ge1$, and the result $u-v+2^e-1\equiv u-v\pmod M$ lies in $[0,2^e-1)$. $\square$

**Lemma C4.4.3.2.9 (the conversion into the representation, TAOCP Section 4.3.2, eqs. (21) and (22)).** If $u=a_tA^t+\cdots+a_1A+a_0$ with $A=2^e$ and $0\le a_k<2^e$, then $u\equiv a_t+\cdots+a_0\pmod{2^e-1}$, and the relaxed residue is $a_t\oplus\cdots\oplus a_0$.

Node: 4.3.2-(22) · Lean: not yet stated

The residue of a binary number modulo $2^e-1$ is the end-around sum of its blocks of $e$ bits.

Take $u=1000$ and the moduli $31,15,7$, with exponents $5,4,3$ that are pairwise coprime and $m=3255$. With $e=5$ the blocks are $31,8$, since $1000=31\cdot32+8$, and $31\oplus8=(39\bmod32)+1=8$. With $e=4$ the blocks are $3,14,8$, and $3\oplus14=(17\bmod16)+1=2$, then $2\oplus8=10$. With $e=3$ the blocks are $1,7,5,0$, and the sums are $1\oplus7=1$, $1\oplus5=6$, $6\oplus0=6$. The list is $(8,10,6)$, and indeed $1000\bmod31=8$, $1000\bmod15=10$, $1000\bmod7=6$.

*Proof.* Because $A\equiv1\pmod{2^e-1}$, $a_kA^k\equiv a_k$ for each $k$. Each $\oplus$ keeps the class and stays in $[0,2^e)$ by the theorem. $\square$

### Algorithms and programs

The last question of the file is how to choose the moduli when the word size is given and the exponents $2^e-1$ are not used.

**Algorithm C4.4.3.2.10 (the greedy choice of odd moduli, TAOCP Section 4.3.2, eq. (13)).** Input: a word size $w$ and the number $r$ of moduli. Output: odd pairwise coprime moduli below $w$, chosen from the top.

Node: 4.3.2-(13) · Lean: not yet stated

The largest moduli give the largest product, so scan the odd numbers downwards from $w-1$ or $w-2$ and keep a number if it is coprime to every number kept before.

```text
M <- empty list
c <- largest odd number below w
while length(M) < r and c >= 3:
    if gcd(c, x) = 1 for every x in M: append c to M
    c <- c - 2
```

For $w=60$ the scan starts at $59$. It keeps $59$, $57$, $55$ and $53$, each coprime to those before it. It rejects $51=3\cdot17$, since $\gcd(51,57)=3$ and $57=3\cdot19$, then keeps $49$ and $47$, because $\gcd(47,x)=1$ for all of $59,57,55,53,49$. The first six moduli are $59,57,55,53,49,47$. The scan goes on with $45$ (rejected, $\gcd(45,57)=3$), then $43$ and $41$ (both kept). The product of the first four is $9803145$, and the product of the first six is $22576642935$, against $60^6=46656000000$, so six coprime moduli below $60$ keep nearly half of the range $60^6$ that six unrestricted digits would give.

At the top of the loop $M$ is pairwise coprime, and every odd number from $c+2$ up to the start that is not in $M$ has a common factor with some member of $M$. Each pass lowers $c$ by $2$, so the loop stops after at most $w/2$ passes, with fewer than $r$ moduli if the odd numbers run out. Each pass computes at most $|M|$ gcds by Euclid's algorithm of Section 4.5.2, so the cost is $O(w\,r\log w)$ operations.

**Remark C4.4.3.2.11.** The greedy rule keeps each large number it can, but nothing in it looks at the product of the whole list. Exercise 4.3.2-5 asks whether it reaches the largest product of odd pairwise coprime numbers below a bound.

### The exercises

Exercise 4.3.2-4 continues the greedy list and is a good check on the algorithm. Exercise 4.3.2-5 is the question raised in Remark C4.4.3.2.11, whether greedy is optimal, and Exercise 4.3.2-6 goes beyond Lemma C4.4.3.2.7 to the inverse of $2^e-1$ modulo $2^f-1$. The table of all 14 exercises of Section 4.3.2 is in the last file of this chapter.

### Lean

The handbook's Lean project does not yet contain statements for this file. Mathlib supplies both halves of the lemma on the gcd, the remainder formula $(a^c-1)\bmod(a^b-1)=a^{c\bmod b}-1$ and the gcd formula $\gcd(a^b-1,a^c-1)=a^{\gcd(b,c)}-1$, for any base $a$, which covers the case $a=2$ used here. The relaxed operations and the greedy choice are not formalised.

### Notes and history

Fraenkel proposed moduli $2^e-1$ in 1961 (JACM 8), and Schönhage showed their advantages in 1966 (Computing 1).
