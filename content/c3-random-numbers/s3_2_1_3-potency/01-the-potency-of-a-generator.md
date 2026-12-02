---
title: The potency of a generator
follows: "3.2.1.3"
nodes: [3.2.1.3-(1), 3.2.1.3-(2), 3.2.1.3-(3), 3.2.1.3-def-potency, 3.2.1.3-(5), 3.2.1.3-thm-planes, 3.2.1.3-thm-formula, 3.2.1.3-ex-2-35]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C3.2.1, C3.2.1.1, C3.2.1.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The potency of a generator

### Overview

On a machine with radix $z$ and $m=z^e$, the multiplier $a=z^k+1$ is attractive: with $c=1$ it has full period by Theorem 3.2.1.2A, and on MIX it costs a shift and two adds. It is nevertheless a poor choice, and the potency, the least $s$ with $(a-1)^s\equiv0 \pmod m$, measures how poor. The sequence from $X_0=0$ is a polynomial of degree $s$ in $n$ with binomial coefficients, so a small $s$ means a simple pattern that the points of the sequence must show. The reader needs Theorem 3.2.1.2A and the jump formula of Section 3.2.1.

### The ideas

A multiplier $a=z^k+1$ turns $aX$ into $X$ shifted by $k$ digits plus $X$, so on MIX with byte size $B$ and $a=B^2+1$ the product is one shift and one add. That closeness of $a$ to a power of the radix is also the weakness. Put $b=a-1$. If $a$ meets the conditions of Theorem 3.2.1.2A, every prime of $m$ divides $b$, so some power of $b$ is a multiple of $m$, and the least such exponent is the potency $s$. For $a=z^k+1$ and $m=z^e$ the potency is $\lceil e/k\rceil$, which is small unless $k$ is small.

To see what a small potency does, expand the sequence. From $X_0=0$ one has $X_n\equiv c\sum_{j=1}^{s}\binom nj b^{j-1}$, so $X_n$ is a polynomial of degree $s$ in $n$ with small integer coefficients, and such a function of $n$ cannot look random when $s$ is small. For $s=2$ the second difference $X_n-2X_{n+1}+X_{n+2}$ is a constant mod $m$, and then the triples $(X_n,X_{n+1},X_{n+2})$ lie on at most four parallel planes.

### Definitions, results and proofs

First the family of multipliers, and the check that it does have full period.

**Equation (the multiplier $z^k+1$, TAOCP eqs. 3.2.1.3-(1) and (2)).** For radix $z$, word size $m=z^e$ and $2\le k<e$, the multiplier $a=z^k+1$ gives $X_{n+1}=((z^k+1)X_n+1) \bmod z^e$ with $c=1$.

Node: 3.2.1.3-(1) · Lean: not yet stated

Here $b=z^k$. Every prime of $m=z^e$ divides $z$, hence $b$, so condition (ii) of Theorem 3.2.1.2A holds. If $4\mid m$ then $z$ is even and $k\ge2$, so $4\mid z^2\mid b$ and condition (iii) holds. With $c=1$, condition (i) holds. So the sequence has the full period $m$ for every $X_0$. For $z=2$, $e=6$, $k=5$ one gets $m=64$, $a=33$, $c=1$, and the sequence from $0$ begins $0,1,34,35,4,5,38,39,8,9,\ldots$ with period $64$.

The point of such a multiplier is that no multiplication is needed.

**Equation (the shift-and-add step, TAOCP eq. 3.2.1.3-(2)).** The step is $X_{n+1}=(X_n\cdot z^k+X_n+1) \bmod z^e$, and no multiplication is needed.

Node: 3.2.1.3-(2) · Lean: not yet stated

The term $X_n z^k \bmod z^e$ is the shift of the digits of $X_n$ by $k$ places, with the top $k$ digits dropped. With $z=10$, $e=5$, $k=2$ and $X_n=48613$ the shift gives $61300$, adding $X_n$ gives $109913$, and keeping five digits and adding $1$ gives $9914$. A direct computation gives $(101\cdot48613+1) \bmod 10^5=9914$.

On MIX the step is a short program, which shows how little the multiplier costs.

**Program C3.3.2.1.3.1 (the step for $a=B^2+1$, $c=1$, TAOCP Program 3.2.1.3-(3)).** The input is the word `X` and the output is rA $=(X(B^2+1)+1) \bmod w$ with $w=B^5$.

Node: 3.2.1.3-(3) · Lean: not yet stated

Shift $X$ two bytes left, add $1$ and add $X$. Overflow of an addition drops the high byte, which is the reduction mod $w$. At the start all memory is zero except `X`, which holds a nonnegative value, and the overflow toggle is off.

```text
      LDA   X          rA <- X
      SLA   2          rA <- X * B^2 mod w   (the two top bytes are lost)
      INCA  1          rA <- rA + 1          (no overflow: rA is a multiple of B^2)
      ADD   X          rA <- rA + X mod w
```

Take decimal MIX with $B=100$, so $w=10^{10}$ and the shift by two bytes is a shift by four digits, and let `X` $=7861312345$.

| After | rA | Overflow |
|---|---|---|
| LDA X | 7861312345 | off |
| SLA 2 | 3123450000 | off |
| INCA 1 | 3123450001 | off |
| ADD X | 0984762346 | on |

The sum $3123450001+7861312345=10984762346$ does not fit in ten digits, so the low ten digits $0984762346=984762346$ stay and the toggle goes on. A direct computation gives $(10001\cdot7861312345+1) \bmod 10^{10}=984762346$.

The shift gives $X B^2 \bmod w$. That value is a multiple of $B^2$, so it is at most $w-B^2$ and the increment cannot overflow. The add puts a number less than $w$ on a number less than $w$ and keeps the low five bytes, which is the sum mod $w$. The final value is $(XB^2+1+X) \bmod w=(aX+1) \bmod w$ with $a=B^2+1$. Exercise 3.2.1.3-1 asks why the period is full for every byte size $B$. The times are $2$, $2$, $1$ and $2$, so the step takes $7u$, against $16u$ for the step with a multiplication (Section 3.2.1.1).

The next definition measures what this speed costs in quality.

**Definition C3.3.2.1.3.2 (potency, TAOCP Section 3.2.1.3).** For a sequence of full period with $b=a-1$, the potency is the least $s\ge1$ with $b^s\equiv0 \pmod m$.

Node: 3.2.1.3-def-potency · Lean: not yet stated

The number $s$ exists since every prime of $m$ divides $b$. A large $s$ means that $b$ holds few factors of the primes of $m$, so $a$ is far from $1$ in the sense of $m$. For $m=64$, $a=33$ one has $b=32=2^5$, $b^2=1024\equiv0$ and $b\not\equiv0$, so $s=2$. For $m=64$, $a=5$ one has $b=4$, $4^2=16\not\equiv0$ and $4^3=64\equiv0$, so $s=3$. For $a=1$ the potency is $1$.

The potency matters because it is the degree of a polynomial.

**Theorem C3.3.2.1.3.3 (the binomial expansion, TAOCP eq. 3.2.1.3-(5)).** Let the sequence have full period and potency $s$, and let $X_0=0$. Then $X_n\equiv c\sum_{j=1}^{s}\binom nj b^{j-1} \pmod m$ for all $n\ge0$.

Node: 3.2.1.3-(5) · Lean: not yet stated

The assumption $X_0=0$ loses nothing: a full period contains $0$, so any sequence is a shift of one that starts at $0$. The formula shows that $X_n$ is a polynomial of degree $s$ in $n$ with integer coefficients $c\,b^{j-1}$, and for $s=2$ it is $cn+cb\binom n2$. Take $m=64$, $a=5$, $c=1$, so $b=4$ and $s=3$. Then $X_n\equiv n+4\binom n2+16\binom n3 \pmod{64}$. For $n=3$ this is $3+12+16=31$, and the sequence $0,1,6,31,28,13$ has $X_3=31$. For $n=4$ it is $4+24+64=92\equiv28$, and $X_4=28$. For $m=64$, $a=33$, $c=1$ the formula is $X_n\equiv n+32\binom n2$, and $n=3$ gives $3+96=99\equiv35$, which is $X_3$.

The proof expands $a^n=(b+1)^n$ by the binomial theorem, and the potency cuts the expansion off.

*Proof.* By Section 3.2.1, $X_n\equiv cS_n$ with $S_n=1+a+\cdots+a^{n-1}$ for $X_0=0$. As an integer identity, $a^n-1=(b+1)^n-1=\sum_{j=1}^n\binom njb^j$, and dividing by $b$ gives $S_n=\sum_{j=1}^n\binom njb^{j-1}$. Terms with $j-1\ge s$ are multiples of $b^s$, hence of $m$. Terms with $j>n$ are zero since $\binom nj=0$. So the sum can stop at $j=s$. $\blacksquare$

For $s=2$ the polynomial is quadratic, and its second difference is constant. That is the geometric statement that a three-dimensional generator can be caught on a few planes.

**Theorem C3.3.2.1.3.4 (potency two puts the triples on four planes, TAOCP Section 3.2.1.3).** If the potency is $2$, then $X_n-2X_{n+1}+X_{n+2}\equiv cb \pmod m$ for all $n$. So each point $(X_n,X_{n+1},X_{n+2})$ lies on one of the four planes $x-2y+z=d+m$, $d$, $d-m$, $d-2m$, where $d=cb \bmod m$.

Node: 3.2.1.3-thm-planes · Lean: not yet stated

Four planes contain all the points, so they are far from filling the cube. The start $X_0=0$ is not assumed. For $m=64$, $a=33$, $c=1$ the value is $d=cb \bmod m=32$, and the sequence begins $0,1,34,35,4$. The triple $(0,1,34)$ gives $0-2+34=32=d$, the triple $(1,34,35)$ gives $1-68+35=-32=d-m$, and the triple $(34,35,4)$ gives $34-70+4=-32=d-m$.

The proof takes the second difference of the polynomial, and then counts the multiples of $m$ that the integer $x-2y+z$ can differ from $d$ by.

*Proof.* The sequence of the theorem with a general start is a shift of one with $X_0=0$ by the full period, so assume $X_0=0$. By Theorem C3.3.2.1.3.3, $X_n\equiv cn+cb\binom n2$. The second difference of $n$ is $0$ and that of $\binom n2$ is $1$. So $X_n-2X_{n+1}+X_{n+2}\equiv cb \pmod m$. The integer $x-2y+z$ lies in $[-2(m-1),2(m-1)]$ and is congruent to $d$ mod $m$. The multiples of $m$ added to $d$ with $0\le d<m$ that fit are $-2m,-m,0,m$. So the value is one of $d-2m$, $d-m$, $d$, $d+m$. $\blacksquare$

The potency can be read from the prime factorization of $m$.

**Theorem C3.3.2.1.3.5 (the potency from the factorization, TAOCP exercise 3.2.1.3-5).** Let $m=p_1^{e_1}\cdots p_r^{e_r}$ and let $a$ satisfy Theorem 3.2.1.2A. Let $f_i$ be the exponent of $p_i$ in $b=a-1$. Then the potency is $\max_i\lceil e_i/f_i\rceil$.

Node: 3.2.1.3-thm-formula · Lean: not yet stated

The prime with the largest ratio $e_i/f_i$ decides. Take $m=10^6=2^6\cdot5^6$. For $a=1001$, $b=1000=2^3\cdot5^3$, so $f_1=f_2=3$ and the potency is $\max(2,2)=2$; indeed $b^2=10^6\equiv0$. For $a=141$, $b=140=2^2\cdot5\cdot7$, so $f_1=2$ and $f_2=1$, and the potency is $\max(\lceil6/2\rceil,\lceil6/1\rceil)=6$. The prime $5$ decides: $140^5$ holds only $5^5$, and $140^6$ holds $2^{12}\cdot5^6$.

*Proof.* The exact power of $p_i$ in $b^s$ is $p_i^{sf_i}$. So $m\mid b^s$ if and only if $sf_i\ge e_i$ for each $i$, that is $s\ge\lceil e_i/f_i\rceil$ for each $i$. The least such $s$ is the largest of these bounds. $\blacksquare$

The formula is easiest to read in the case of a binary machine.

**Example C3.3.2.1.3.6 (potency for $m=2^{35}$ and $a=2^k+1$, TAOCP Section 3.2.1.3).** Here $b=2^k$ and the potency is $\lceil35/k\rceil$ for $2\le k<35$. The values are: $k=2$: $18$; $3$: $12$; $4$: $9$; $5$: $7$; $6$: $6$; $7,8$: $5$; $9,10,11$: $4$; $12$ to $17$: $3$; $18$ to $34$: $2$. So $k\le8$ is the condition for a potency of $5$ or more.

Node: 3.2.1.3-ex-2-35 · Lean: not yet stated

A potency of at least $5$ is wanted, and for $m=2^{35}$ that confines $a=2^k+1$ to $a\le257$, a small multiplier, which Section 3.3.4 rules out for another reason. For $k=5$, $a=33$, $b=32$, $b^7=2^{35}\equiv0$ and $b^6=2^{30}\not\equiv0 \pmod{2^{35}}$, so the potency is $7$. For $k=17$, $b^3=2^{51}\equiv0$ and $b^2=2^{34}\not\equiv0$, so the potency is $3$.

*Proof.* $2^{ks}\equiv0 \pmod{2^{35}}$ if and only if $ks\ge35$. $\blacksquare$

### Algorithms and programs

The one program of this section is the shift-and-add step above, which is run by hand and timed there.

### The exercises

Do exercises 1 to 4 first: they apply the definition to single multipliers. Exercise 6 combines Theorem C3.3.2.1.3.5 with the factor table of Section 3.2.1.1, and exercise 8 is a case study of a generator that failed a test of triples.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.1.3-1 | 10 | M | K1 | not yet stated | X2, Exercise 3.2.1.3-1 |
| 3.2.1.3-2 | 10 |  | K3 | not yet stated | X2, Exercise 3.2.1.3-2 |
| 3.2.1.3-3 | 11 |  | K3 | not yet stated | X2, Exercise 3.2.1.3-3 |
| 3.2.1.3-4 | 15 |  | K1 | not yet stated | X2, Exercise 3.2.1.3-4 |
| 3.2.1.3-5 | 20 | M | K1 | not yet stated | X2, Exercise 3.2.1.3-5 |
| 3.2.1.3-6 | 20 | ▶ | K3 | not yet stated | X2, Exercise 3.2.1.3-6 |
| 3.2.1.3-7 | 20 | M | K1 | not yet stated | X2, Exercise 3.2.1.3-7 |
| 3.2.1.3-8 | 26 | ▶ M | K7 | not yet stated | X2, Exercise 3.2.1.3-8 |

### Lean

No result of this section has a formal proof, and the MIX program has no formal model, so its correctness rests on the hand run above.

### Notes and history

Potency is a necessary condition and not a sufficient one: it only rejects bad generators. The spectral test of Section 3.3.4 is the test that a generator must pass.
