---
title: Long numbers, floating point, round trips and fast conversion
follows: "4.4"
nodes: [4.4-alg-block-convert, 4.4-alg-float-convert, 4.4-thm-exactness, 4.4-alg-fast]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.1, C4.4.2, C4.3.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Long numbers, floating point, round trips and fast conversion

### Overview

The earlier files convert numbers that fit in a machine word. This file treats three larger problems. A number of many words is converted by blocks, with a divisor $10^n$ that fits a word. A floating point number is converted by finding its decimal exponent first. A conversion from one floating point system to another and back may or may not return the original number, and a precision condition decides which. At the end, a divide and conquer scheme converts a number of $n$ digits in $O(M(n)\log n)$ steps, where $M(n)$ bounds the cost of a product.

### The ideas

**Treat a block as a digit.** If $W=B^n$ is a power of the new radix below the word size $w$, a two-word number $t<Ww$ divided by $W$ is one machine division, so the long number is divided by $W$ one word at a time, and each remainder is a block of $n$ digits.

**The exponent first, then the digits.** A floating point number is a fraction and an exponent. The decimal exponent $E$ is estimated from the binary one with a multiplication by $\log_{10}2$, and the estimate is too large by at most one.

**Rounding twice loses nothing if the middle format is fine enough.** The relative spacing of $P$ digits of radix $B$ must not exceed the relative spacing of $p$ digits of radix $b$.

**Halve the number, halve the problem.** Split the digit string in two halves and combine them with a precomputed power $10^{2^j}$. The cost is dominated by the products.

### Definitions, results and proofs

**Theorem C4.4.4.16 (the round trip is the identity when the middle format is fine enough).** Let $b,B\ge2$ and $p,P\ge1$ be integers with $B^{P-1}\ge b^p$. Let $\operatorname{round}_b(x,p)$ be the nearest number of $p$ digits of radix $b$ to $x$, with unbounded exponent range. Then $\operatorname{round}_b(\operatorname{round}_B(u,P),p)=u$ for every positive number $u$ of $p$ digits of radix $b$.

Node: 4.4-thm-exactness · Lean: `TAOCP.S4_4.roundtrip`, `TAOCP.S4_4.roundtrip_sharp` (partial)

*Explanation.* The theorem is the "if" half of Exercise 4.4-18. The converse is a theorem of Matula. If $\log_Bb$ is irrational and the exponent range is unlimited, the round trip is the identity for all $u$ only if $B^{P-1}\ge b^p$. The theorem above needs no assumption about the logarithm. In the standard case $b=2$ and $B=10$, the condition reads $10^{P-1}\ge2^p$: a 24-bit binary number needs $P=9$ decimal digits, because $10^8\ge2^{24}=16777216$ and $10^7<2^{24}$. A 53-bit number needs $P=17$, because $10^{16}\ge2^{53}\approx9.007\cdot10^{15}>10^{15}$.

*Examples.* Let $b=2$, $p=5$, $B=10$. The condition $10^{P-1}\ge32$ holds for $P=3$. All 224 binary numbers $m\cdot2^{e-5}$ with $16\le m<32$ and $-6\le e\le7$ (16 values of $m$, 14 values of $e$) return to themselves with $P=3$. A test with $P=2$ finds 30 numbers among them that do not. With $P=2$ the condition fails, and $\tfrac{27}{256}=0.10546875$ and $\tfrac{29}{256}=0.11328125$ both round to $0.11$ in two digits. Both are 5-bit numbers, so at most one of them can be recovered. As a second pair let $b=10$, $p=2$, $B=2$. The condition $2^{P-1}\ge100$ holds from $P=8$ on, and a test of all numbers $m\cdot10^{e-2}$ with $10\le m<100$ and $-6\le e\le7$ finds failures for $P=7$ and none for $P=8$.

*Proof.* Let $U=\operatorname{round}_B(u,P)$. If $U=u$ the claim holds. Otherwise $u$ is not a power of $B$, so $B^{E-1}<u<B^E$ for one integer $E$. The numbers of $P$ digits of radix $B$ on both sides of $u$ are $B^{E-P}$ apart, so $|U-u|\le\tfrac12B^{E-P}=\tfrac12B^{E-1}B^{1-P}<\tfrac12uB^{1-P}\le\tfrac12ub^{-p}$. The first strict step uses $B^{E-1}<u$ and the last step uses $B^{P-1}\ge b^p$. Next let $b^{e-1}\le u<b^e$. The numbers of $p$ digits of radix $b$ are spaced $b^{e-p}$ in this interval, so the neighbour above $u$ is at distance $b^{e-p}>ub^{-p}$, using $u<b^e$. The neighbour below is at distance $b^{e-p}>ub^{-p}$ if $u>b^{e-1}$, and at distance $b^{e-p-1}=ub^{-p}$ if $u=b^{e-1}$. So both neighbours are at distance at least $ub^{-p}$ from $u$, and every other $p$-digit number is farther. Since $|U-u|<\tfrac12ub^{-p}$, the distance from $U$ to any $p$-digit number other than $u$ is more than $\tfrac12ub^{-p}$, which is more than $|U-u|$. So $u$ is the unique nearest, and $\operatorname{round}_b(U,p)=u$. $\square$

### Algorithms and programs

**Algorithm C4.4.4.17 (a long integer by blocks of a power of the new radix).** Input: an integer $u\ge0$ of $m$ words in radix $w$, high word first, and $W=B^n<w$, so that the division of a two-word number $t<Ww$ by $W$ is one machine division with a one-word quotient. Output: the blocks of $n$ digits of radix $B$, lowest block first.

Node: 4.4-alg-block-convert · Lean: not yet stated

*The idea.* Divide the long number by $W$ again and again. Each division has a one-word divisor, so it is one pass over the words with a division of a two-word number by a one-word number for each word. The remainder of a pass is a block of the answer.

*The steps.*

```text
block_convert(u[0..m-1], w, W):          # u[0] is the high word
    blocks <- empty list
    while some u[i] is not zero:
        r <- 0
        for i from 0 to m - 1:
            t <- r * w + u[i]
            u[i] <- floor(t / W)
            r <- t mod W
        append r to blocks
    return blocks                        # empty list means u = 0
```

*Invariant.* After $j$ passes, $u_{\text{start}}=u\cdot W^{j}+\sum_{i<j}\text{blocks}_iW^i$, where $u$ is the current word string. In a pass $r<W$ before each step, so $t<Ww$ and every quotient word is below $w$ (since $t/W<w$).

*A worked run.* Let $w=256$, $B=10$, $W=10^4$, and $u=(200,100,50,25)$, the number $200\cdot256^3+100\cdot256^2+50\cdot256+25=3362009625$. In the first pass the values of $t$ are $200$, $51300$, $332850$, $729625$. The quotient words are $0,5,33,72$ and the remainders are $200,1300,2850,9625$. So the word string becomes $(0,5,33,72)$ and the first block is 9625. The second pass has $t=0,5,1313,336200$, gives $(0,0,0,33)$ and the block 6200. The third pass has $t=0,0,0,33$, gives $(0,0,0,0)$ and the block 33. The blocks are $9625,6200,33$. Printed from the last block with the others padded to four digits, the number is $33\,6200\,9625$. The check is $33\cdot10^8+6200\cdot10^4+9625=3362009625$.

*Cost.* A pass costs $m$ divisions. The number of passes is the number of blocks, about $m\log_Bw/n$. The total is $O(m^2)$ word operations, with the constant $\log_Bw/n$ which is small if $n$ is as large as the word allows. The opposite direction, from blocks of $10^n$ to radix $w$, is the Horner method with the multiplier $W$ and costs the same order.

*Explanation.* The same scheme works in all four directions of the first file when the divisor or multiplier is a block power. A fraction in radix $w$ is converted by repeated multiplication of the word string by $W$, and the integer part of each product is a block.

**Algorithm C4.4.4.18 (a floating point number to decimal, the exponent first).** Input: a positive number $u=f\cdot2^e$ with $\tfrac12\le f<1$, given exactly, and a digit count $P$. Output: integers $N,E$ with $10^{P-1}\le N<10^P$ such that $N\cdot10^{E-P}$ is the nearest $P$-digit decimal number to $u$.

Node: 4.4-alg-float-convert · Lean: not yet stated

*The idea.* Find $E$ with $10^{E-1}\le u<10^{E}$. Scale $u$ by $10^{-E}$ into $[0.1,1)$ and round to $P$ digits. If the rounding reaches 1, the digits become $10\ldots0$ and $E$ grows by 1.

*The steps.*

```text
float_to_decimal(u, e, P):               # u = f * 2^e exactly
    E <- ceil(e * log10(2))              # estimate, too large by 0 or 1
    if u < 10^(E - 1): E <- E - 1        # exact comparison
    s <- u / 10^E                        # in [0.1, 1), exact rational
    N <- round(s * 10^P)                 # nearest integer
    if N = 10^P: N <- 10^(P - 1); E <- E + 1
    return N, E
```

*Invariant.* After the correction, $10^{E-1}\le u<10^E$.

*Correctness.* Let $E^*$ be the true exponent and $x=e\log_{10}2$. Since $\tfrac12\le f<1$, $x-\log_{10}2\le\log_{10}u<x$. From $x>\log_{10}u\ge E^*-1$ follows $\lceil x\rceil\ge E^*$. From $x<\log_{10}u+\log_{10}2<E^*+1$ follows $\lceil x\rceil\le E^*+1$. So the estimate is $E^*$ or $E^*+1$, and it is too large exactly when $u<10^{E-1}$, which the test finds. The carry case: $N=10^P$ means $s\cdot10^P\ge10^P-\tfrac12$, so the nearest $P$-digit number is $10^{E}$, written as $N=10^{P-1}$ with $E+1$. The rounding of $s\cdot10^P$ is exact because $s$ is rational.

*A worked run.* Let $u=2^{-10}=0.0009765625$, so $f=\tfrac12$ and $e=-9$, and let $P=3$. Then $x=-9\cdot0.30103=-2.709$ and $\lceil x\rceil=-2$. The test $u<10^{-3}$ is true, so $E=-3$. Then $s=0.9765625$ and $N=\operatorname{round}(976.5625)=977$. The result is $0.977\cdot10^{-3}$. Next, $u=\tfrac{1023}{1024}=0.9990234375$ with $P=2$: here $E=0$, $N=\operatorname{round}(99.9\ldots)=100=10^2$, so $N=10$ and $E=1$, which is $0.10\cdot10^1$. With $P=3$ the same $u$ gives $N=999$. Last, $5\cdot2^{40}=5497558138880$ with $P=4$ has $E=13$ and $N=5498$.

*Cost.* One multiplication by a constant, one comparison, one scaling by a power of 10 and one rounding. For a binary format with a bounded exponent range, the powers $10^k$ can sit in a table.

*Explanation.* If the scaling is done with limited precision, its error adds to the final rounding, and the result need not be the nearest $P$-digit number. An ideal conversion needs an exact intermediate result or an error analysis (Exercise 4.4-17).

**Algorithm C4.4.4.19 (decimal digits to binary by splitting).** Input: a decimal integer of $n=2^k$ digits, with leading zeros allowed. Output: its binary form. Let $M(n)$ bound the cost of the product of two binary integers of at most $4n$ bits (the size of $n$ decimal digits), with $M(2n)\ge2M(n)$ and $M(1)\ge1$.

Node: 4.4-alg-fast · Lean: not yet stated

*The idea.* Write the digit string as $\text{hi}\cdot10^{n/2}+\text{lo}$ with two strings of $n/2$ digits, convert both halves in the same way, and combine them with one product. The powers $10^{2^j}$ come by squaring.

*The steps.*

```text
fast_convert(d[0..n-1]):                 # n = 2^k, d[0] is the high digit
    P[0] <- 10
    for j from 1 to k - 1: P[j] <- P[j-1] * P[j-1]     # P[j] = 10^(2^j)
    return convert(d, n)

convert(d, n):
    if n <= 2: return the direct value of the digits
    hi <- convert(first n/2 digits, n/2)
    lo <- convert(last n/2 digits, n/2)
    return hi * 10^(n/2) + lo            # 10^(n/2) is the table entry P[lg n - 1]
```

*Invariant.* The call on a string of $n$ digits returns its value in binary. This holds for $n\le2$ by the direct case and passes to $n$ through $\text{value}=\text{hi}\cdot10^{n/2}+\text{lo}$.

*A worked run.* Convert the eight digits $40960721$. The powers are $P_0=10$, $P_1=100$, $P_2=10^4$, and the two squarings $10\cdot10$ and $100\cdot100$ give $P_1$ and $P_2$. The halves are $4096$ and $0721$. The half $4096$ splits into $40$ and $96$, and $0721$ into $07$ and $21$; these four pairs convert directly. Then $40\cdot100+96=4096$ ($1000_{16}$) and $7\cdot100+21=721$ ($2D1_{16}$), and the last product gives $4096\cdot10^4+721=40960721$, which is $27102D1_{16}$. In all, 3 products form the answer from the four pairs and 2 squarings prepare the powers.

*Cost.* Let $T(n)$ be the cost. The powers cost $\sum_{j}M(2^j)\le2M(n/4)\le M(n)$ (here $2^j\le n/4$, and the sum is geometric by $M(2m)\ge2M(m)$). The combination step on $n$ digits costs one product of numbers of at most $n/2$ digits, so at most $M(n/2)\le\tfrac12M(n)$, plus an addition of $O(n)\le aM(n)$ steps for a constant $a$ (as $M(n)\ge nM(1)$). So $T(n)\le2T(n/2)+cM(n)$ with $c=\tfrac12+a$. Unrolling down to the strings of 2 digits gives $T(n)\le\tfrac n2T(2)+c\sum_{j=0}^{k-2}2^jM(n/2^j)$. By $M(2m)\ge2M(m)$ each term satisfies $2^jM(n/2^j)\le M(n)$. So $T(n)\le\tfrac n2T(2)+ckM(n)+M(n)=O(M(n)\log n)$, where the last $M(n)$ is the cost of the powers. For other $n$, pad with leading zeros to the next power of two.

*Explanation.* With the product of Schönhage and Strassen, $M(n)=O(n\log n\log\log n)$, so the conversion is $O(n\log^2n\log\log n)$. The same bound holds for binary to decimal. There the number is divided by $10^{n/2}$ to give a quotient and a remainder, and the division is done with the Newton reciprocal of Section 4.3.3. This direction is stated here without proof. The procedure above and its cost are the subject of Exercise 4.4-14.

A program for Algorithm C4.4.4.17 needs the memory of the long number and one word for the remainder. In MIX the division of the two-word number $r\cdot w+u_i$ by $W$ is one DIV instruction with the register pair $rAX$ holding $t$, and the remainder is left in register X. Exercise 4.4-13 asks for a MIX routine for the fraction counterpart, a fraction of $m$ words printed as 180 decimal digits.

### The exercises

Exercise 4.4-13 asks for a MIX routine that converts a multiple-precision fraction to decimal and prints it in blocks. Exercise 4.4-14 asks for the proof that the conversion of $n$-digit decimal integers takes $O(M(n)\log n)$ steps. Exercise 4.4-15 asks whether this bound can be lowered. Exercise 4.4-16 asks for a linear iterative array for the conversion from decimal to binary. Exercise 4.4-17 asks for ideal floating point conversion subroutines. Exercise 4.4-18 asks for the proof of Matula's condition in both directions. The table below lists all exercises of the section.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.4-1 | 25 | ▶ | K1 | not yet stated | X2, Exercise 4.4-1 |
| 4.4-2 | 25 |  | K1 | not yet stated | X2, Exercise 4.4-2 |
| 4.4-3 | 25 | ▶ | K1 | not yet stated | X2, Exercise 4.4-3 |
| 4.4-4 | 21 | M | K1 | not yet stated | X2, Exercise 4.4-4 |
| 4.4-5 | 20 | M | K1 | not yet stated | X2, Exercise 4.4-5 |
| 4.4-6 | 30 |  | K1 | not yet stated | X2, Exercise 4.4-6 |
| 4.4-7 | 18 | M | K1 | not yet stated | X2, Exercise 4.4-7 |
| 4.4-8 | 24 |  | K1 | not yet stated | X2, Exercise 4.4-8 |
| 4.4-9 | 29 | ▶ M | K1 | not yet stated | X2, Exercise 4.4-9 |
| 4.4-10 | 22 |  | K1 | not yet stated | X2, Exercise 4.4-10 |
| 4.4-11 | 16 |  | K1 | not yet stated | X2, Exercise 4.4-11 |
| 4.4-12 | 22 | ▶ | K1 | not yet stated | X2, Exercise 4.4-12 |
| 4.4-13 | 25 | ▶ | K1 | not yet stated | X2, Exercise 4.4-13 |
| 4.4-14 | 27 | ▶ M | K1 | not yet stated | X2, Exercise 4.4-14 |
| 4.4-15 | 47 | M | K9 | not yet stated | X2, Exercise 4.4-15 |
| 4.4-16 | 41 |  | K9 | not yet stated | X2, Exercise 4.4-16 |
| 4.4-17 | 40 | M | K1 | not yet stated | X2, Exercise 4.4-17 |
| 4.4-18 | 34 | HM | K1 | not yet stated | X2, Exercise 4.4-18 |
| 4.4-19 | 23 | ▶ M | K1 | not yet stated | X2, Exercise 4.4-19 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_4.lean`, in the namespace `TAOCP.S4_4`. All its theorems are proved, with no `sorry`. The round trip is covered for fractions with a fixed number of places, not for floating point numbers: `roundtrip` says that a fraction $a/b^m$ rounded to $M$ places in radix $B$ and back to $m$ places in radix $b$ is $a$ again when $b^m\le B^M$, and `roundtrip_sharp` says that the bound cannot be lowered. The theorem `taranto_roundtrip` gives the same with the procedure of Exercise 4.4-3. The conversion by blocks, the floating point conversion and the fast conversion by splitting are not stated. The other statements of the file are described in Part 1 of this section.

### Notes and history

The exercises of the section credit the splitting method to A. Schönhage and the round trip condition, in both directions, to David W. Matula, whose papers on in-and-out conversion appeared in 1968. F. L. Bauer and K. Samelson discussed the conversion of floating point numbers between binary and decimal in 1953.
