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
reviewed_by: []
---
## The potency of a generator

### Overview

Section 3.2.1.3 of TAOCP studies the multiplier $a=z^k+1$, where $z$ is the radix of the machine and $m=z^e$. With $c=1$ it has full period by Theorem 3.2.1.2A, and it costs a shift and two adds on MIX. The section explains that it is a poor choice, with the potency, the least $s$ with $(a-1)^s\equiv0 \pmod m$. The sequence from $X_0=0$ is a polynomial of degree $s$ in $n$ with binomial coefficients, so a small $s$ gives a simple pattern. The text uses Theorem 3.2.1.2A and the jump formula of Section 3.2.1.

### The ideas

**Shift and add.** A multiplier $a=z^k+1$ turns $aX$ into $X$ shifted by $k$ digits plus $X$. On MIX with byte size $B$ and $a=B^2+1$ this is one shift and one add.

**The potency.** Put $b=a-1$. If $a$ meets the conditions of Theorem 3.2.1.2A, every prime of $m$ divides $b$, so some power of $b$ is a multiple of $m$. The least such exponent is the potency $s$. For $a=z^k+1$ and $m=z^e$ the potency is $\lceil e/k\rceil$, small unless $k$ is small.

**The polynomial in $n$.** From $X_0=0$ the sequence is $X_n\equiv c\sum_{j=1}^{s}\binom nj b^{j-1}$. A degree-$s$ polynomial in $n$ with small integer coefficients is not a random-looking function of $n$ when $s$ is small.

**The planes.** With potency $2$ the second difference $X_n-2X_{n+1}+X_{n+2}$ is a constant mod $m$. The triples lie on at most four parallel planes.

### Definitions, results and proofs

**Equation (the multiplier $z^k+1$, TAOCP eqs. 3.2.1.3-(1) and (2)).** For radix $z$, word size $m=z^e$ and $2\le k<e$, the multiplier $a=z^k+1$ gives $X_{n+1}=((z^k+1)X_n+1) \bmod z^e$ with $c=1$.

Node: 3.2.1.3-(1) · Lean: not yet stated

*Explanation.* Here $b=z^k$. Every prime of $m=z^e$ divides $z$, hence $b$, so condition (ii) of Theorem 3.2.1.2A holds. If $4\mid m$ then $z$ is even and $k\ge2$, so $4\mid z^2\mid b$ and condition (iii) holds. With $c=1$, condition (i) holds. So the sequence has the full period $m$ for every $X_0$.

*Example.* Take $z=2$, $e=6$, $k=5$: $m=64$, $a=33$, $c=1$. The sequence from $0$ begins $0,1,34,35,4,5,38,39,8,9,\ldots$ and has period $64$ (checked by a program).

**Equation (the shift-and-add step, TAOCP eq. 3.2.1.3-(2)).** The step is $X_{n+1}=(X_n\cdot z^k+X_n+1) \bmod z^e$, and no multiplication is needed.

Node: 3.2.1.3-(2) · Lean: not yet stated

*Explanation.* The term $X_n z^k \bmod z^e$ is the shift of the digits of $X_n$ by $k$ places, with the top $k$ digits dropped.

*Example.* With $z=10$, $e=5$, $k=2$ and $X_n=48613$: the shift gives $61300$, adding $X_n$ gives $109913$, and keeping five digits and adding $1$ gives $9914$. A direct computation gives $(101\cdot48613+1) \bmod 10^5=9914$.

**Program C3.3.2.1.3.1 (the step for $a=B^2+1$, $c=1$, TAOCP Program 3.2.1.3-(3)).** The input is the word `X` and the output is rA $=(X(B^2+1)+1) \bmod w$ with $w=B^5$.

Node: 3.2.1.3-(3) · Lean: not yet stated

*The idea.* Shift $X$ two bytes left, add $1$ and add $X$. Overflow of an addition drops the high byte, which is the reduction mod $w$.

*The steps.* All memory is zero except `X`.

```text
      LDA   X          rA <- X
      SLA   2          rA <- X * B^2 mod w   (the two top bytes are lost)
      INCA  1          rA <- rA + 1          (overflow gives 0 if rA was w-1)
      ADD   X          rA <- rA + X mod w
```

*A worked run.* Decimal MIX with $B=10$, so $w=10^5$ and the shift by two bytes is a shift by two digits. Take `X` $=48613$.

| After | rA | Overflow |
|---|---|---|
| LDA X | 48613 | off |
| SLA 2 | 61300 | off |
| INCA 1 | 61301 | off |
| ADD X | 09914 | on |

The sum $61301+48613=109914$ does not fit in five digits, so the low five digits $09914=9914$ stay and the toggle goes on.

*Correctness.* The shift gives $X B^2 \bmod w$. The increment and the add each add a number less than $w$ to a number less than $w$ and keep the low five bytes, which is the sum mod $w$. The final value is $(XB^2+1+X) \bmod w=(aX+1) \bmod w$ with $a=B^2+1$. The multiplier satisfies the conditions of Theorem 3.2.1.2A, as for any $B$: $c=1$, every prime of $B^5$ divides $B$ and so $B^2$, and $4\mid B^2$ when $B$ is even.

*Cost.* The times are $2$, $2$, $1$ and $2$, so the step takes $7u$. The step with a multiplication takes $16u$ (Section 3.2.1.1).

**Definition C3.3.2.1.3.2 (potency, TAOCP Section 3.2.1.3).** For a sequence of full period with $b=a-1$, the potency is the least $s\ge1$ with $b^s\equiv0 \pmod m$.

Node: 3.2.1.3-def-potency · Lean: not yet stated

*Explanation.* The number $s$ exists since every prime of $m$ divides $b$. A large $s$ means that $b$ has few factors of the primes of $m$, so $a$ is far from $1$ in the sense of $m$.

*Example.* For $m=64$, $a=33$: $b=32=2^5$, $b^2=1024\equiv0$, and $b\not\equiv0$, so $s=2$. For $m=64$, $a=5$: $b=4$, $4^2=16\not\equiv0$ and $4^3=64\equiv0$, so $s=3$. For $a=1$ the potency is $1$.

**Theorem C3.3.2.1.3.3 (the binomial expansion, TAOCP eq. 3.2.1.3-(5)).** Let the sequence have full period and potency $s$, and let $X_0=0$. Then $X_n\equiv c\sum_{j=1}^{s}\binom nj b^{j-1} \pmod m$ for all $n\ge0$.

Node: 3.2.1.3-(5) · Lean: not yet stated

*Explanation.* The assumption $X_0=0$ loses nothing: a full period contains $0$, so any sequence is a shift of one that starts at $0$. The formula shows that $X_n$ is a polynomial of degree $s$ in $n$ with integer coefficients $c\,b^{j-1}$, and for $s=2$ it is $cn+cb\binom n2$.

*Example.* Take $m=64$, $a=5$, $c=1$ ($b=4$, $s=3$). Then $X_n\equiv n+4\binom n2+16\binom n3 \pmod{64}$. For $n=3$: $3+12+16=31$, and the sequence $0,1,6,31,28,13$ has $X_3=31$. For $n=4$: $4+24+64=92\equiv28$, and $X_4=28$. For $m=64$, $a=33$, $c=1$: $X_n\equiv n+32\binom n2$, and $n=3$ gives $3+96=99\equiv35$, which is $X_3$.

*Proof.* By Section 3.2.1, $X_n\equiv cS_n$ with $S_n=1+a+\cdots+a^{n-1}$ for $X_0=0$. As an integer identity, $a^n-1=(b+1)^n-1=\sum_{j=1}^n\binom njb^j$, and dividing by $b$ gives $S_n=\sum_{j=1}^n\binom njb^{j-1}$. Terms with $j-1\ge s$ are multiples of $b^s$, hence of $m$. Terms with $j>n$ are zero since $\binom nj=0$. So the sum can stop at $j=s$. $\blacksquare$

**Theorem C3.3.2.1.3.4 (potency two puts the triples on four planes, TAOCP Section 3.2.1.3).** If the potency is $2$, then $X_n-2X_{n+1}+X_{n+2}\equiv cb \pmod m$ for all $n$. So each point $(X_n,X_{n+1},X_{n+2})$ lies on one of the four planes $x-2y+z=d+m$, $d$, $d-m$, $d-2m$, where $d=cb \bmod m$.

Node: 3.2.1.3-thm-planes · Lean: not yet stated

*Explanation.* The points of a three-dimensional generator are far from filling the cube. Four planes contain all of them. Here $X_0=0$ is not assumed.

*Example.* For $m=64$, $a=33$, $c=1$ we have $d=32$. The values of $X_n-2X_{n+1}+X_{n+2}$ for $n=0,\ldots,61$ are $32$ or $-32$ only (checked by a program), so two of the four planes occur here. For the start $0,1,34$: $0-2+34=32$.

*Proof.* The sequence of the theorem with a general start is a shift of one with $X_0=0$ by the full period, so assume $X_0=0$. By Theorem 3.2.1.3-(5), $X_n\equiv cn+cb\binom n2$. The second difference of $n$ is $0$ and that of $\binom n2$ is $1$. So $X_n-2X_{n+1}+X_{n+2}\equiv cb \pmod m$. The integer $x-2y+z$ lies in $[-2(m-1),2(m-1)]$ and is congruent to $d$ mod $m$. The multiples of $m$ added to $d$ with $0\le d<m$ that fit are $-2m,-m,0,m$. So the value is one of $d-2m$, $d-m$, $d$, $d+m$. $\blacksquare$

**Theorem C3.3.2.1.3.5 (the potency from the factorization, TAOCP exercise 3.2.1.3-5).** Let $m=p_1^{e_1}\cdots p_r^{e_r}$ and let $a$ satisfy Theorem 3.2.1.2A. Let $f_i$ be the exponent of $p_i$ in $b=a-1$. Then the potency is $\max_i\lceil e_i/f_i\rceil$. For $m=2^e$ with $e\ge2$ the largest potency is $\lceil e/2\rceil$, reached when $a\bmod8=5$, and for $e\ge5$ only then.

Node: 3.2.1.3-thm-formula · Lean: not yet stated

*Explanation.* The potency measures how much of the prime powers of $m$ the number $b$ has. The more $b$ is divisible by each prime, the smaller the potency. In the binary case the multiplier is forced to be $1 \bmod4$ and the best choice has $v_2(b)=2$, that is $a\bmod8=5$.

*Example.* For $m=2^{35}$ and $a=3141592621$ we have $b=3141592620=4\cdot785398155$, so $f=2$ and the potency is $\lceil35/2\rceil=18$. For $a=2^{23}+2^{13}+2^7+1$ we have $b=2^7(2^{16}+2^6+1)$, so $f=7$ and the potency is $\lceil35/7\rceil=5$.

*Proof.* $b^s\equiv0 \pmod m$ if and only if $sf_i\ge e_i$ for each $i$, since $p_i^{sf_i}$ is the exact power of $p_i$ in $b^s$. The least such $s$ is $\max_i\lceil e_i/f_i\rceil$. For $m=2^e$ with $e\ge2$ condition (iii) gives $f\ge2$, so the potency $\lceil e/f\rceil$ is at most $\lceil e/2\rceil$, and it is $\lceil e/2\rceil$ for $f=2$. Also $f=2$ holds if and only if $b\equiv4 \pmod 8$, that is $a\equiv5 \pmod 8$. For $f\ge3$ the value $\lceil e/f\rceil$ may equal $\lceil e/2\rceil$ only when $e\le4$, so for "reached exactly when" we assume $e\ge5$. $\blacksquare$

**Example C3.3.2.1.3.6 (potency for $m=2^{35}$ and $a=2^k+1$, TAOCP Section 3.2.1.3).** Here $b=2^k$ and the potency is $\lceil35/k\rceil$ for $2\le k<35$. The values are: $k=2$: $18$; $3$: $12$; $4$: $9$; $5$: $7$; $6$: $6$; $7,8$: $5$; $9,10,11$: $4$; $12$ to $17$: $3$; $18$ to $34$: $2$. A potency of $5$ or more needs $k\le8$.

Node: 3.2.1.3-ex-2-35 · Lean: not yet stated

*Explanation.* The advice of the section is that a potency of at least $5$ is needed. Then $a=2^k+1\le257$, a small multiplier, which Section 3.3.4 rules out for another reason.

*Example.* For $k=5$, $a=33$, $b=32$, $b^7=2^{35}\equiv0$ and $b^6=2^{30}\not\equiv0 \pmod{2^{35}}$, so the potency is $7$. For $k=17$, $b^3=2^{51}\equiv0$ and $b^2=2^{34}\not\equiv0$: potency $3$.

*Proof.* $2^{ks}\equiv0 \pmod{2^{35}}$ if and only if $ks\ge35$. $\blacksquare$

### Algorithms and programs

The program of this section is the shift-and-add step above. It is run by hand and timed there.

### The exercises

The table lists the 8 exercises of Section 3.2.1.3.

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

For exercise 6 the useful fact is that the largest exponent of a prime in $m$ bounds the potency: a potency of $4$ or more needs a prime that divides $m$ at least four times. Among the numbers $2^e\pm1$ for $e=16,\ldots,36$ and $10^e\pm1$ for $e=6,\ldots,12$ (the rows of Table 3.2.1.1-table-1), only $2^{27}+1=3^4\cdot19\cdot87211$ and $10^9-1=3^4\cdot37\cdot333667$ have such a prime power. So for the other moduli $w\pm1$ of the table the potency is at most $3$, and the multiplicative method with $c=0$ is the choice there.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section. Nothing is stated in Lean yet.

### Notes and history

Potency is a necessary condition and not a sufficient one: it only rejects bad generators. The spectral test of Section 3.3.4 is the test that a generator must pass.
