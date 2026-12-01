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

Section 3.2.1.1 of TAOCP chooses the modulus. The period of a linear congruential sequence is at most $m$, so $m$ must be large. Speed matters too, and on MIX a remainder by division is slow, so the section looks for moduli that make the remainder free: the word size $w$, where the low half of a product is the remainder, and $w+1$, where a short trick with the two halves of a product gives the remainder. A table of the prime factors of $w\pm1$ is given for later use, because the choice of the multiplier in Section 3.2.1.2 needs the prime factors of $m$. The section ends with the warning that the low-order bits of a sequence mod $w$ are periodic with a short period. It uses the MIX instructions of C1 (Section 1.3.1) and the sequence of Section 3.2.1.

### The ideas

**The word size is the free modulus.** A MIX word has a sign and five bytes of size $B$, so the largest magnitude is $w-1$ with $w=B^5$. The product of two words fills ten bytes, and MUL puts the upper five in register A and the lower five in register X. The lower half is exactly the product mod $w$. So $m=w$ costs one multiplication and one shift.

**The modulus $w+1$ needs a trick.** Write the product as $aX=qw+r$ with $0\le r<w$. Since $w\equiv-1 \pmod{w+1}$, the product satisfies $aX\equiv r-q$. The two halves are in two registers after MUL, so one subtraction gives $r-q$, and one correction by $w+1$ brings it into $0\ldots w$.

**The modulus $w-1$ is the same with a plus.** Now $w\equiv1$, so $aX\equiv r+q \pmod{w-1}$.

**The price of $m=w$.** If $d$ divides $m$, then $X_n \bmod d$ is itself a linear congruential sequence with modulus $d$. With $d=2^k$ the low $k$ bits repeat with a period of at most $2^k$. This is poor for the low bits and harmless for the high bits. When $m=w\pm1$ the divisors of $m$ are odd and not powers of $2$, so the low bits have no short period. The numbers mod the small prime factors of $m$ can still be poor (for $m=2^{32}+1=641\cdot6700417$, the residues mod $641$). That is why the prime factors of $w\pm1$ are tabulated.

**A prime modulus.** The largest prime below $w$ is another choice. For $w=2^{31}$ it is $2^{31}-1$ itself, which is prime. The largest prime below $2^e$ is $65521=2^{16}-15$ for $e=16$, $2147483647=2^{31}-1$ for $e=31$ and $4294967291=2^{32}-5$ for $e=32$.

### Definitions, results and proofs

**Theorem C3.3.2.1.1.1 (the remainder mod $w+1$ by the two halves, TAOCP Section 3.2.1.1).** Under the conditions above, $aX=q(w+1)+(r-q)$ with $-w\le r-q<w$. So the remainder of $aX$ mod $w+1$ is $r-q$ when $r-q\ge0$ and $r-q+(w+1)$ when $r-q<0$. In the second case the result lies in $1\ldots w$, and it equals $w$ exactly when $r-q=-1$.

Node: 3.2.1.1-thm-w-plus-1 · Lean: not yet stated

*Explanation.* This is the correctness of the formula above. The point of the proof is that $q\le w-1$ (as $aX<w^2$), so $r-q\ge-(w-1)$, and $r-q<w$ since $r<w$ and $q\ge0$. So the difference never overflows a word, and one test of its sign decides the correction. The result $w$ cannot be stored in a word. The book rejects this value in the sequence, which is a loss of one value in $w+1$.

*Example.* Take $w=10^5$ and $a=97531$, $X=99002$. Then $aX=9655764062=96557\cdot10^5+64062$, so $q=96557$, $r=64062$ and $r<q$. The result is $64062-96557+100001=67506$. Check: $96556\cdot100001=9655696556$ and $9655764062-9655696556=67506$, so the quotient is $96556$ and the remainder is $67506$. The edge case: $a=42$, $X=97620$ gives $aX=4100040=41\cdot10^5+40$, so $r-q=-1$ and the result is $w=100000$. Check: $41\cdot100001=4100041$, so $4100040=40\cdot100001+100000$.

*Proof.* First, $q(w+1)+(r-q)=qw+q+r-q=qw+r=aX$. The bounds: $0\le q\le w-1$ because $aX\le(w-1)^2=w(w-2)+1$, which gives $q\le w-2$, and $0\le r\le w-1$. So $r-q\ge-(w-2)>-w$ and $r-q\le w-1<w$. A number congruent to $r-q$ mod $w+1$ and in $0\ldots w$ is the remainder. If $r-q\ge0$ then $r-q\le w-1$ is in range. If $r-q<0$ then $r-q+w+1\ge w+1-(w-2)=3>0$ and $r-q+w+1\le w$, so it is in range too. The value is $w$ when $r-q=-1$. $\blacksquare$

**Theorem C3.3.2.1.1.2 (the remainder mod $w-1$ by the two halves, TAOCP Section 3.2.1.1, exercise 3.2.1.1-8).** For $0\le a,X<w$ let $aX=qw+r$ as before. Then $aX\equiv q+r \pmod{w-1}$, and $q+r\le 2w-3$. So $(aX) \bmod (w-1)$ is $q+r$ if $q+r<w-1$ and $q+r-(w-1)$ otherwise.

Node: 3.2.1.1-thm-w-minus-1 · Lean: not yet stated

*Explanation.* The proof is the same idea as before with $w\equiv1$. The sum of the halves can overflow: a word holds at most $w-1$, and the sum can reach $2w-3$. So a program for this modulus must catch the carry of the addition. Exercise 3.2.1.1-8 asks for the MIX program, and this chapter states only the number theory.

*Example.* With $w=10^5$, $a=97531$, $X=99002$ the halves are $q=96557$ and $r=64062$, so $q+r=160619\ge99999$ and the remainder is $160619-99999=60620$. Check: $96557\cdot99999=9655603443$ and $9655764062-9655603443=160619$, which is $99999+60620$, so $aX=96558\cdot99999+60620$.

*Proof.* $w\equiv1 \pmod{w-1}$, so $aX=qw+r\equiv q+r$. The product $aX\le(w-1)^2=w^2-2w+1$ gives $q\le w-2$ and $r\le w-1$, so $q+r\le2w-3$. If $q+r<w-1$ it is the remainder. If $w-1\le q+r\le 2w-3$ then $0\le q+r-(w-1)\le w-2$, so it is in range. $\blacksquare$

**Theorem C3.3.2.1.1.3 (residues mod a divisor of the modulus, TAOCP eqs. 3.2.1.1(3) and (4)).** Let $d\mid m$ and $Y_n=X_n \bmod d$. Then $Y_{n+1}=(aY_n+c) \bmod d$. So $\langle Y_n\rangle$ is a linear congruential sequence with modulus $d$, and its period is at most $d$.

Node: 3.2.1.1-(4) · Lean: not yet stated

*Explanation.* The theorem says that a generator mod $m$ contains a generator mod $d$ for each divisor $d$. For a binary machine with $m=2^e$ and $d=2^k$ the low $k$ bits of $X_n$ repeat with a period at most $2^k$. In particular the lowest bit is constant or alternates, since a sequence with $d=2$ has period at most $2$. This is why the low bits of a generator mod $w$ must not be used alone.

*Example.* The sequence $m=16$, $a=5$, $c=3$, $X_0=1$ is $1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1, \ldots$ Its residues mod $4$ are $1, 0, 3, 2, 1, 0, 3, 2, \ldots$, period $4$, and the rule of the theorem is $Y_{n+1}=(5Y_n+3) \bmod 4=(Y_n+3) \bmod 4$: $1\to0\to3\to2\to1$. The residues mod $2$ are $1, 0, 1, 0, \ldots$

*Proof.* Write $X_{n+1}=aX_n+c-tm$ for the integer $t=\lfloor(aX_n+c)/m\rfloor$. Reduce mod $d$. Since $d\mid m$, the term $tm$ is $0$ mod $d$. So $X_{n+1}\equiv aX_n+c\equiv aY_n+c \pmod d$, and $Y_{n+1}$ is the remainder of this number. $\blacksquare$

**Table (prime factors of $w\pm1$, TAOCP Table 3.2.1.1-1).** The table lists the complete factorization of $2^e-1$ and of $2^e+1$ for the word sizes $e=16,\ldots,36$ of binary machines, and of $10^e-1$ and $10^e+1$ for $e=6,\ldots,12$ of decimal machines.

Node: 3.2.1.1-table-1 · Lean: not yet stated

*Explanation.* The table is for the next section, where the full period needs the prime factors of $m$. A program rebuilt it: it finds the factors with a Miller-Rabin test and Pollard's rho method, and it multiplies the factors back to compare with $2^e\pm1$ or $10^e\pm1$. The exponent $e$ is in the middle column.

*Example.* Row $e=32$: $2^{32}+1=641\cdot6700417$, so a generator with $m=2^{32}+1$ has residues mod $641$ that form a linear congruential sequence of that short modulus. Row $e=31$: $2^{31}-1=2147483647$ is prime, so it has no such small divisor.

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

*Proof of the table.* Each row is a product of primes that multiplies out to the number in its header. The primality of $2147483647$ was also checked by trial division by every integer from $2$ to $46340$, and $46341^2>2147483647$. $\blacksquare$

### Algorithms and programs

The section has two programs, for the moduli $w$ and $w+1$. This chapter writes its own programs. The MIX word has the sign $+$ and five bytes of size $B$ in all the runs.

**Program C3.3.2.1.1.4 (the step with $m=w$, TAOCP Program 3.2.1.1-(1)).** The input is the memory words `X`, `MULT` $=a$ and `INCR` $=c$. The output is rA $=(aX+c) \bmod w$.

Node: 3.2.1.1-(1) · Lean: not yet stated

*The idea.* Load $X$, multiply by $a$, keep the low half, add $c$.

*The steps.* All other memory is zero, rX is zero and the overflow toggle is off at the start.

```text
      LDA   X          rA <- X
      MUL   MULT       rAX <- X * a    (rA = high half q, rX = low half r)
      SLAX  5          rA <- r          (the five bytes of rX move into rA)
      ADD   INCR       rA <- (r + c) mod w   (overflow toggle may turn on)
```

*A worked run.* Decimal MIX with $B=100$, so a word holds ten decimal digits and $w=10^{10}$, and the inputs `X` $=4861312345$, `MULT` $=2917756789$, `INCR` $=7654398765$. The product is $2917756789\cdot4861312345=14184127098073260205$, so $q=1418412709$ and $r=8073260205$, and $8073260205+7654398765=15727658970$ overflows to $5727658970$.

| After | rA | rX | Overflow |
|---|---|---|---|
| LDA X | 4861312345 | 0 | off |
| MUL MULT | 1418412709 | 8073260205 | off |
| SLAX 5 | 8073260205 | 0 | off |
| ADD INCR | 5727658970 | 0 | on |

*Correctness.* After MUL, the ten-byte number in rAX is $aX$ with the high half $q$ in rA and the low half $r$ in rX. The instruction SLAX 5 moves rX into rA and fills rX with zeros, keeping the sign of rA, which is $+$. So rA holds $r=aX \bmod w$. ADD then gives $(r+c) \bmod w$ as shown above. If the toggle must stay off, the program is followed by a JOV that turns it off.

*Cost.* The times are $2u$ for LDA, $10u$ for MUL, $2u$ for SLAX and $2u$ for ADD, so the program takes $16u$.

**Program C3.3.2.1.1.5 (the step with $m=w+1$, TAOCP Program 3.2.1.1-(2)).** The input is the memory words `X` and `MULT` $=a$, with $c=0$. The memory has `WM1` $=w-1$ and a free word `HI`. The output is rA $=(aX) \bmod (w+1)$, or the toggle on if this value is $w$.

Node: 3.2.1.1-(2) · Lean: not yet stated

*The idea.* Take the two halves of the product, subtract the high half from the low half, and add $w+1$ if the result is negative. Since $w+1$ does not fit in a word, add $2$ and then $w-1$.

*The steps.* All other memory is zero and the overflow toggle is off at the start.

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

*A worked run.* Decimal MIX with $B=100$, $w=10^{10}$, `WM1` $=9999999999$, and three inputs.

| Input | After MUL (rA, rX) | After SLAX, SUB (rA) | Jump | Final rA | Toggle |
|---|---|---|---|---|---|
| $X=4861312345$, $a=2917756789$ | 1418412709, 8073260205 | 6654847496 | taken | 6654847496 | off |
| $X=9900212345$, $a=9753134567$ | 9655810324, 2659629615 | $-6996180709$ | not taken | 3003819292 | off |
| $X=1138888889$, $a=360$ | 41, 40 | $-1$ | not taken | 0 | on |

The first row: $8073260205-1418412709=6654847496$, and $2917756789\cdot4861312345 \bmod 10000000001$ is $6654847496$. The second row: $2659629615-9655810324=-6996180709$, then $-6996180709+2=-6996180707$, then $-6996180707+9999999999=3003819292$. The third row: $40-41=-1$, then $1$, then $1+9999999999=10000000000$, which does not fit in ten digits. So rA holds $0$ and the overflow toggle is on, and the true value is $w$.

*Correctness.* After MUL and STA, HI holds $q$ and rA holds $q$ too. SLAX 5 makes rA $=r$. SUB gives $r-q$ with no overflow because $-w<r-q<w$ (Theorem C3.3.2.1.1.1). If $r-q\ge0$ the result is final. Else INCA 2 gives $r-q+2$ with no overflow, and ADD of $w-1$ gives $r-q+w+1$, which is in $1\ldots w$. It overflows exactly when it equals $w$, and then the five low bytes are all zero and the toggle is on.

*Cost.* The times are $2$ (LDA), $10$ (MUL), $2$ (STA), $2$ (SLAX), $2$ (SUB) and $1$ (JANN), so the path with $r\ge q$ takes $19u$. The other path adds $1$ (INCA) and $2$ (ADD), so it takes $22u$.

### The exercises

The table lists the 14 exercises of Section 3.2.1.1.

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

The exercises are about the programs of this section and their variants: the shortest MIX code for the step with $m=w$, a subroutine form, the high and low halves of a product, a modulus of $2^{32}$ on a two's-complement machine, modular sums and differences, the rule with $-c$ in place of $+c$, patterns in the factor table, the program for $m=w-1$, computing $aX \bmod m$ in a high-level language, and generators with huge moduli that suit hand computation.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section. A Lean model would state the identity $aX=q(w+1)+(r-q)$ over `Int` with $q$ and $r$ the quotient and remainder of $aX$ by $w$. A model of the MIX registers for the two programs does not exist for Volume 2. Nothing is stated in Lean yet.

### Notes and history

The advice of the section is that the low-order digits of a sequence mod $w$ are weak, which Theorem C3.3.2.1.1.3 explains, and that a user who takes the high-order digits is not hurt. The moduli $w\pm1$ avoid a power of the base as a divisor, at the price of a slower step and, for $w+1$, a value $w$ that a word cannot hold.
