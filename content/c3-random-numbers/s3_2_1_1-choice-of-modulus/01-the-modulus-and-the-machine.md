---
title: The modulus and the machine
follows: "3.2.1.1"
nodes: [3.2.1.1-(1), 3.2.1.1-(2), 3.2.1.1-thm-w-plus-1, 3.2.1.1-thm-w-minus-1, 3.2.1.1-(4), 3.2.1.1-table-1]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C3.2.1, C1.1.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The modulus and the machine

### Overview

The period of a linear congruential sequence is at most $m$, so $m$ must be large, but speed matters as well, and on MIX a remainder by division is slow. The way out is to choose moduli for which the remainder comes free: the word size $w$, where the low half of a product is the remainder, and $w+1$ and $w-1$, where the two halves of a product are combined by one subtraction or one addition. The same halves explain why $m=w$ is cheap and also why it is weak, since the residues mod a divisor of $m$ form a sequence of their own. The choice of the multiplier in Section 3.2.1.2 needs the prime factors of $m$, so the section tabulates those of $w\pm1$. The reader needs the MIX instructions of C1 (Section 1.3.1) and the sequence of Section 3.2.1.

### The ideas

A MIX word has a sign and five bytes of size $B$, so the largest magnitude is $w-1$ with $w=B^5$. The product of two words fills ten bytes, and MUL puts the upper five in register A and the lower five in register X. The lower half is exactly the product mod $w$, so with $m=w$ a step of the generator costs one multiplication and one shift.

For $m=w+1$ the same two halves still help. Write the product as $aX=qw+r$ with $0\le r<w$. Since $w\equiv-1 \pmod{w+1}$, the product satisfies $aX\equiv r-q$; the halves are in two registers after MUL, so one subtraction gives $r-q$, and one correction by $w+1$ brings it into $0\ldots w$. For $m=w-1$ the congruence is $w\equiv1$ and the subtraction becomes an addition, $aX\equiv r+q \pmod{w-1}$, at the cost of a possible carry.

The cheap modulus has a price. If $d$ divides $m$, then $X_n \bmod d$ is itself a linear congruential sequence with modulus $d$. With $d=2^k$ the low $k$ bits repeat with a period of at most $2^k$, which is poor for the low bits and harmless for the high bits. When $m=w\pm1$ the divisors of $m$ are odd and not powers of $2$, so the low bits have no short period. The residues mod the small prime factors of $m$ can still be poor: for $m=2^{32}+1=641\cdot6700417$ the residues mod $641$ form a sequence with period at most $641$. That is why the prime factors of $w\pm1$ are tabulated.

A prime modulus is another option. For $w=2^{31}$ the largest prime below $w$ is $w-1=2^{31}-1=2147483647$ itself. The largest prime below $2^e$ is $65521=2^{16}-15$ for $e=16$ and $4294967291=2^{32}-5$ for $e=32$.

### Definitions, results and proofs

The modulus $w+1$ comes first, because its remainder trick shows the pattern in its simplest form: the product is split into two halves, and the congruence $w\equiv-1$ turns the split into a difference.

**Theorem C3.3.2.1.1.1 (the remainder mod $w+1$ by the two halves, TAOCP Section 3.2.1.1).** Let $0\le a,X<w$ and write $aX=qw+r$ with $0\le r<w$. Then $aX=q(w+1)+(r-q)$ with $-(w-2)\le r-q\le w-1$, so that $-w<r-q<w$. So the remainder of $aX$ mod $w+1$ is $r-q$ when $r-q\ge0$ and $r-q+(w+1)$ when $r-q<0$. In the second case the result lies in $1\ldots w$, and it equals $w$ exactly when $r-q=-1$.

Node: 3.2.1.1-thm-w-plus-1 · Lean: not yet stated

The point is that the difference of the halves never overflows a word, so one test of its sign decides the correction. The result $w$ cannot be stored in a word, so the generator has to reject that value, which costs one value in $w+1$.

Take $w=10^5$, $a=97531$ and $X=99002$. Then $aX=9655764062=96557\cdot10^5+64062$, so $q=96557$, $r=64062$ and $r<q$, and the result is $64062-96557+100001=67506$. To check it, note that $96556\cdot100001=9655696556$ and $9655764062-9655696556=67506$, so the quotient is $96556$ and the remainder is $67506$. The edge case is $a=42$, $X=97620$, where $aX=4100040=41\cdot10^5+40$, so $r-q=-1$ and the result is $w=100000$. Indeed $41\cdot100001=4100041$, so $4100040=40\cdot100001+100000$.

The proof has one idea: $q$ is at most $w-2$ because $aX$ is at most $(w-1)^2$, and that bound keeps $r-q$ inside the range of a word.

*Proof.* First, $q(w+1)+(r-q)=qw+q+r-q=qw+r=aX$. For the bounds, $0\le aX\le(w-1)^2=w(w-2)+1<w(w-1)$, so $0\le q\le w-2$, and $0\le r\le w-1$. Hence $r-q\ge-(w-2)>-w$ and $r-q\le w-1<w$. A number congruent to $r-q$ mod $w+1$ and in $0\ldots w$ is the remainder. If $r-q\ge0$ then $r-q\le w-1$ is in range. If $r-q<0$ then $r-q+w+1\ge w+1-(w-2)=3>0$ and $r-q+w+1\le w$, so it is in range too. The value is $w$ when $r-q=-1$. $\blacksquare$

With $w-1$ in place of $w+1$ the signs change, and so does the danger: a sum can overflow where a difference could not.

**Theorem C3.3.2.1.1.2 (the remainder mod $w-1$ by the two halves, TAOCP Section 3.2.1.1, exercise 3.2.1.1-8).** For $0\le a,X<w$ let $aX=qw+r$ as before. Then $aX\equiv q+r \pmod{w-1}$, and $q+r\le 2w-3$. So $(aX) \bmod (w-1)$ is $q+r$ if $q+r<w-1$ and $q+r-(w-1)$ otherwise.

Node: 3.2.1.1-thm-w-minus-1 · Lean: not yet stated

The proof repeats the idea above with $w\equiv1$. The sum of the halves can reach $2w-3$ while a word holds at most $w-1$, so a program for this modulus must catch the carry of the addition. Exercise 3.2.1.1-8 asks for the MIX program, and this chapter states only the number theory.

For $w=10^5$, $a=97531$, $X=99002$ the halves are $q=96557$ and $r=64062$, so $q+r=160619\ge99999$ and the remainder is $160619-99999=60620$. To check, $96557\cdot99999=9655603443$ and $9655764062-9655603443=160619$, which is $99999+60620$, so $aX=96558\cdot99999+60620$.

*Proof.* $w\equiv1 \pmod{w-1}$, so $aX=qw+r\equiv q+r$. The product $aX\le(w-1)^2=w^2-2w+1$ gives $q\le w-2$ and $r\le w-1$, so $q+r\le2w-3$. If $q+r<w-1$ it is the remainder. If $w-1\le q+r\le 2w-3$ then $0\le q+r-(w-1)\le w-2$, so it is in range. $\blacksquare$

The two tricks make the step cheap. What the modulus costs in quality is a separate question, and it depends on the divisors of $m$.

**Theorem C3.3.2.1.1.3 (residues mod a divisor of the modulus, TAOCP eqs. 3.2.1.1(3) and (4)).** Let $d\mid m$ and $Y_n=X_n \bmod d$. Then $Y_{n+1}=(aY_n+c) \bmod d$. So $\langle Y_n\rangle$ is a linear congruential sequence with modulus $d$, and its period is at most $d$.

Node: 3.2.1.1-(4) · Lean: not yet stated

A generator mod $m$ contains a generator mod $d$ for each divisor $d$. For a binary machine with $m=2^e$ and $d=2^k$ the low $k$ bits of $X_n$ repeat with a period at most $2^k$. In particular the lowest bit is constant or alternates, since a sequence with $d=2$ has period at most $2$, so the low bits of a generator mod $w$ must not be used alone.

The sequence $m=16$, $a=5$, $c=3$, $X_0=1$ is $1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1, \ldots$. Its residues mod $4$ are $1, 0, 3, 2, 1, 0, 3, 2, \ldots$, with period $4$, and the rule of the theorem is $Y_{n+1}=(5Y_n+3) \bmod 4=(Y_n+3) \bmod 4$: $1\to0\to3\to2\to1$. The residues mod $2$ are $1, 0, 1, 0, \ldots$, the shortest period possible for a sequence that is not constant.

*Proof.* Write $X_{n+1}=aX_n+c-tm$ for the integer $t=\lfloor(aX_n+c)/m\rfloor$. Reduce mod $d$. Since $d\mid m$, the term $tm$ is $0$ mod $d$. So $X_{n+1}\equiv aX_n+c\equiv aY_n+c \pmod d$, and $Y_{n+1}$ is the remainder of this number. $\blacksquare$

The small prime factors of $m$ are therefore the places where a generator can hide a short cycle, and the next section needs them for the full-period theorem. The table gives them for the usual word sizes.

**Table (prime factors of $w\pm1$, TAOCP Table 3.2.1.1-1).** The table lists the complete factorization of $2^e-1$ and of $2^e+1$ for the word sizes $e=16,\ldots,36$ of binary machines, and of $10^e-1$ and $10^e+1$ for $e=6,\ldots,12$ of decimal machines.

Node: 3.2.1.1-table-1 · Lean: not yet stated

The exponent $e$ stands in the middle column. In the row $e=32$, $2^{32}+1=641\cdot6700417$, so a generator with $m=2^{32}+1$ has residues mod $641$ that form a linear congruential sequence of that short modulus. In the row $e=31$, $2^{31}-1=2147483647$ is prime, so it has no such small divisor.

| $2^e-1$ | $e$ | $2^e+1$ |
|---|---|---|
| $3 \cdot 5 \cdot 17 \cdot 257$ | 16 | $65537$ |
| $131071$ | 17 | $3 \cdot 43691$ |
| $3^3 \cdot 7 \cdot 19 \cdot 73$ | 18 | $5 \cdot 13 \cdot 37 \cdot 109$ |
| $524287$ | 19 | $3 \cdot 174763$ |
| $3 \cdot 5^2 \cdot 11 \cdot 31 \cdot 41$ | 20 | $17 \cdot 61681$ |
| $7^2 \cdot 127 \cdot 337$ | 21 | $3^2 \cdot 43 \cdot 5419$ |
| $3 \cdot 23 \cdot 89 \cdot 683$ | 22 | $5 \cdot 397 \cdot 2113$ |
| $47 \cdot 178481$ | 23 | $3 \cdot 2796203$ |
| $3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17 \cdot 241$ | 24 | $97 \cdot 257 \cdot 673$ |
| $31 \cdot 601 \cdot 1801$ | 25 | $3 \cdot 11 \cdot 251 \cdot 4051$ |
| $3 \cdot 2731 \cdot 8191$ | 26 | $5 \cdot 53 \cdot 157 \cdot 1613$ |
| $7 \cdot 73 \cdot 262657$ | 27 | $3^4 \cdot 19 \cdot 87211$ |
| $3 \cdot 5 \cdot 29 \cdot 43 \cdot 113 \cdot 127$ | 28 | $17 \cdot 15790321$ |
| $233 \cdot 1103 \cdot 2089$ | 29 | $3 \cdot 59 \cdot 3033169$ |
| $3^2 \cdot 7 \cdot 11 \cdot 31 \cdot 151 \cdot 331$ | 30 | $5^2 \cdot 13 \cdot 41 \cdot 61 \cdot 1321$ |
| $2147483647$ | 31 | $3 \cdot 715827883$ |
| $3 \cdot 5 \cdot 17 \cdot 257 \cdot 65537$ | 32 | $641 \cdot 6700417$ |
| $7 \cdot 23 \cdot 89 \cdot 599479$ | 33 | $3^2 \cdot 67 \cdot 683 \cdot 20857$ |
| $3 \cdot 43691 \cdot 131071$ | 34 | $5 \cdot 137 \cdot 953 \cdot 26317$ |
| $31 \cdot 71 \cdot 127 \cdot 122921$ | 35 | $3 \cdot 11 \cdot 43 \cdot 281 \cdot 86171$ |
| $3^3 \cdot 5 \cdot 7 \cdot 13 \cdot 19 \cdot 37 \cdot 73 \cdot 109$ | 36 | $17 \cdot 241 \cdot 433 \cdot 38737$ |

| $10^e-1$ | $e$ | $10^e+1$ |
|---|---|---|
| $3^3 \cdot 7 \cdot 11 \cdot 13 \cdot 37$ | 6 | $101 \cdot 9901$ |
| $3^2 \cdot 239 \cdot 4649$ | 7 | $11 \cdot 909091$ |
| $3^2 \cdot 11 \cdot 73 \cdot 101 \cdot 137$ | 8 | $17 \cdot 5882353$ |
| $3^4 \cdot 37 \cdot 333667$ | 9 | $7 \cdot 11 \cdot 13 \cdot 19 \cdot 52579$ |
| $3^2 \cdot 11 \cdot 41 \cdot 271 \cdot 9091$ | 10 | $101 \cdot 3541 \cdot 27961$ |
| $3^2 \cdot 21649 \cdot 513239$ | 11 | $11^2 \cdot 23 \cdot 4093 \cdot 8779$ |
| $3^3 \cdot 7 \cdot 11 \cdot 13 \cdot 37 \cdot 101 \cdot 9901$ | 12 | $73 \cdot 137 \cdot 99990001$ |

*Proof.* Each row is a product of primes that multiplies out to the number in its header, and a reader can confirm a row by multiplying. Every factor in the table is below $2^{31}$, and $46341^2>2^{31}-1$, so a factor is prime as soon as no integer from $2$ to $46340$ divides it, and each listed factor passes this test. For the most used modulus, $2147483647$ has no divisor from $2$ to $46340$, so it is prime. $\blacksquare$

### Algorithms and programs

Section 3.2.1.1 has two programs, for the moduli $w$ and $w+1$. The programs below are written for this handbook, and in every run the MIX word has the sign $+$ and five bytes of size $B$.

**Program C3.3.2.1.1.4 (the step with $m=w$, TAOCP Program 3.2.1.1-(1)).** The input is the memory words `X`, `MULT` $=a$ and `INCR` $=c$. The output is rA $=(aX+c) \bmod w$.

Node: 3.2.1.1-(1) · Lean: not yet stated

Load $X$, multiply by $a$, keep the low half, and add $c$. At the start all other memory is zero, rX is zero and the overflow toggle is off.

```text
      LDA   X          rA <- X
      MUL   MULT       rAX <- X * a    (rA = high half q, rX = low half r)
      SLAX  5          rA <- r          (the five bytes of rX move into rA)
      ADD   INCR       rA <- (r + c) mod w   (overflow toggle may turn on)
```

Take decimal MIX with $B=100$, so a word holds ten decimal digits and $w=10^{10}$, and the inputs `X` $=4861312345$, `MULT` $=2917756789$, `INCR` $=7654398765$. The product is $2917756789\cdot4861312345=14184127098073260205$, so $q=1418412709$ and $r=8073260205$, and $8073260205+7654398765=15727658970$ overflows to $5727658970$.

| After | rA | rX | Overflow |
|---|---|---|---|
| LDA X | 4861312345 | 0 | off |
| MUL MULT | 1418412709 | 8073260205 | off |
| SLAX 5 | 8073260205 | 0 | off |
| ADD INCR | 5727658970 | 0 | on |

After MUL, the ten-byte number in rAX is $aX$ with the high half $q$ in rA and the low half $r$ in rX. The instruction SLAX 5 moves rX into rA and fills rX with zeros, keeping the sign of rA, which is $+$, so rA holds $r=aX \bmod w$. ADD then gives $(r+c) \bmod w$ as the table shows, with the toggle on when the sum reached $w$ or more. If the toggle must stay off, a JOV after the program turns it off. The times are $2u$ for LDA, $10u$ for MUL, $2u$ for SLAX and $2u$ for ADD, so the program takes $16u$.

The modulus $w+1$ needs the subtraction of the halves and a correction, and the correction is where the program has to be careful about the size of a word.

**Program C3.3.2.1.1.5 (the step with $m=w+1$, TAOCP Program 3.2.1.1-(2)).** The input is the memory words `X` and `MULT` $=a$, with $c=0$. The memory has `WM1` $=w-1$ and a free word `HI`. The output is rA $=(aX) \bmod (w+1)$, or the toggle on if this value is $w$.

Node: 3.2.1.1-(2) · Lean: not yet stated

Take the two halves of the product, subtract the high half from the low half, and add $w+1$ if the result is negative. Since $w+1$ does not fit in a word, add $2$ and then $w-1$. At the start all other memory is zero and the overflow toggle is off.

```text
      LDA   X          rA <- X
      MUL   MULT       rA = q, rX = r
      STA   HI         HI <- q
      SLAX  5          rA <- r
      SUB   HI         rA <- r - q
      JANN  DONE       jump if r - q >= 0
      INCA  2          rA <- r - q + 2
      ADD   WM1        rA <- r - q + w + 1   (overflow toggle on if this is w)
DONE  ...
```

Take decimal MIX with $B=100$, $w=10^{10}$, `WM1` $=9999999999$, and three inputs.

| Input | After MUL (rA, rX) | After SLAX, SUB (rA) | Jump | Final rA | Toggle |
|---|---|---|---|---|---|
| $X=4861312345$, $a=2917756789$ | 1418412709, 8073260205 | 6654847496 | taken | 6654847496 | off |
| $X=9900212345$, $a=9753134567$ | 9655810324, 2659629615 | $-6996180709$ | not taken | 3003819292 | off |
| $X=1138888889$, $a=360$ | 41, 40 | $-1$ | not taken | 0 | on |

In the first row, $8073260205-1418412709=6654847496$, and $2917756789\cdot4861312345 \bmod 10000000001$ is $6654847496$, so no correction is needed. In the second row the difference $-6996180709$ is negative, so $-6996180709+2=-6996180707$ and $-6996180707+9999999999=3003819292$. The third row is the edge case of Theorem C3.3.2.1.1.1: $40-41=-1$, then $1$, then $1+9999999999=10000000000$, which does not fit in ten digits. So rA holds $0$, the overflow toggle is on, and the true value is $w$.

The invariant is the bound of Theorem C3.3.2.1.1.1. After MUL and STA, HI holds $q$ and rA holds $q$ too, and SLAX 5 makes rA $=r$. SUB gives $r-q$ with no overflow because $-w<r-q<w$. If $r-q\ge0$ the result is final. Otherwise INCA 2 gives $r-q+2$ with no overflow, and ADD of $w-1$ gives $r-q+w+1$, which is in $1\ldots w$. It overflows exactly when it equals $w$, and then the five low bytes are all zero and the toggle is on. The times are $2$ (LDA), $10$ (MUL), $2$ (STA), $2$ (SLAX), $2$ (SUB) and $1$ (JANN), so the path with $r\ge q$ takes $19u$; the other path adds $1$ (INCA) and $2$ (ADD), and takes $22u$.

### The exercises

The exercises are about the programs of this section and their variants. Exercise 8 asks for the MIX program for $m=w-1$, which this chapter leaves to the reader after proving Theorem C3.3.2.1.1.2, and it is the natural one to do first. The others cover the shortest code for the step with $m=w$, a subroutine form, the high and low halves of a product, a modulus of $2^{32}$ on a two's-complement machine, modular sums and differences, the rule with $-c$ in place of $+c$, patterns in the factor table, computing $aX \bmod m$ in a high-level language, and generators with huge moduli that suit hand computation.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.1.1-1 | 12 | M | K6 | not yet stated | X2, Exercise 3.2.1.1-1 |
| 3.2.1.1-2 | 16 |  | K6 | not yet stated | X2, Exercise 3.2.1.1-2 |
| 3.2.1.1-3 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 3.2.1.1-3 |
| 3.2.1.1-4 | 21 | ▶ | informal | not yet stated | X2, Exercise 3.2.1.1-4 |
| 3.2.1.1-5 | 20 |  | K6 | not yet stated | X2, Exercise 3.2.1.1-5 |
| 3.2.1.1-6 | 20 | ▶ | informal | not yet stated | X2, Exercise 3.2.1.1-6 |
| 3.2.1.1-7 | 24 | M | informal | not yet stated | X2, Exercise 3.2.1.1-7 |
| 3.2.1.1-8 | 20 | ▶ | K6 | not yet stated | X2, Exercise 3.2.1.1-8 |
| 3.2.1.1-9 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.1.1-9 |
| 3.2.1.1-10 | 26 | M | K3 | not yet stated | X2, Exercise 3.2.1.1-10 |
| 3.2.1.1-11 | 30 | M | K5 | not yet stated | X2, Exercise 3.2.1.1-11 |
| 3.2.1.1-12 | 28 | ▶ M | K5 | not yet stated | X2, Exercise 3.2.1.1-12 |
| 3.2.1.1-13 | 24 | M | K5 | not yet stated | X2, Exercise 3.2.1.1-13 |
| 3.2.1.1-14 | 25 | M | K1 | not yet stated | X2, Exercise 3.2.1.1-14 |

### Lean

None of the results of this section has a Lean statement, so the Node lines carry no Lean names. A formal version of the remainder tricks would state the identity $aX=q(w+1)+(r-q)$ over the integers, with $q$ and $r$ the quotient and remainder of $aX$ by $w$, and it would prove the bounds of Theorem C3.3.2.1.1.1. That covers the arithmetic only. The two MIX programs depend on a model of registers, shifts and the overflow toggle, and no such model exists for this volume, so their correctness on the machine rests on the hand runs above.

### Notes and history

The advice of the section is that the low-order digits of a sequence mod $w$ are weak, which Theorem C3.3.2.1.1.3 explains, and that a user who takes the high-order digits is not hurt. The moduli $w\pm1$ avoid a power of the base as a divisor, at the price of a slower step and, for $w+1$, a value $w$ that a word cannot hold.
