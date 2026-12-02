---
title: Hand methods and the doubling of decimal numbers
follows: "4.4"
nodes: [4.4-thm-bcd-double, 4.4-alg-binary-to-bcd, 4.4-alg-octal-to-decimal, 4.4-alg-decimal-to-octal, 4.4-thm-casting-nines, 4.4-alg-frac-hand]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Hand methods and the doubling of decimal numbers

### Overview

The Horner method turns a binary number into a decimal one if the machine can double a decimal number held four bits per digit. Bit operations can double all the digits at once, with no loop over the digits. The same idea gives two quick pencil-and-paper conversions between octal and decimal, because $8=10-2$ and $10=8+2$: one doubling and one addition or subtraction per digit. This file proves the digit rules, gives each procedure with its invariant, a hand run and its cost, proves the casting-out-nines check, and gives the fraction counterpart.

### The ideas

**Doubling by masks.** Adding 3 to each digit makes a bit of the digit tell whether the digit is at least 5. Subtracting a shifted copy of that bit pattern then supplies the correction 6 for the digits that must carry.

**Eight is ten minus two.** To multiply a decimal number by 8, shift it (multiply by 10) and subtract its double. To multiply an octal number by 10, shift it (multiply by 8) and add its double.

**Integers use the new radix and fractions use the old radix.** For integers, the doubling is done in the radix of the answer. For fractions, it is done in the radix of the input.

**Casting out nines.** Since $10\equiv1$ and $8\equiv-1\pmod9$, the decimal digit sum and the alternating sum of the octal digits must agree modulo 9.

### Definitions, results and proofs

**Theorem C4.4.4.10 (doubling a binary-coded decimal number with six operations, TAOCP Table 4.4-1).** Let $U=\sum_{i<k}d_i16^i$ with $0\le d_i\le9$ be a decimal number of $k$ digits written four bits per digit. Let $V=U+\sum_{i<k}3\cdot16^i$ (add 3 to every digit), let $H$ be $V$ with all bits cleared except the high bit of each nibble (the bit of weight 8), and let $G=H-(H\gg2)$. Then $2U+G$ is the binary-coded decimal form of $2\sum d_i10^i$, with $k+1$ digits at most.

Node: 4.4-thm-bcd-double · Lean: not yet stated

*Explanation.* The six operations are one addition of a constant, one and, one shift, one subtraction and two additions, whatever the number of digits $k$, as long as $k$ fits in a machine word.

*Examples.* For the digit 4: $4+3=7$, high bit clear, $G=0$, the result is $8$. For the digit 5: $5+3=8$, high bit set, $G=6$, the nibble is $2\cdot5+6=16$, which is the digit 0 with a carry. For the single digit 9: $2\cdot9+6=24=16+8$, the digit 8 and a carry, so $9\to18$.

*Proof.* Each digit satisfies $d_i+3\le12<16$, so the addition of 3 does not carry from one nibble to the next, and the nibble of $V$ is $d_i+3$. Its bit of weight 8 is set if and only if $d_i+3\ge8$, that is $d_i\ge5$. In $H$ the nibble is 8 for such a digit and 0 otherwise, and $H\gg2$ has the nibble 2 in the same place, because $8\gg2=2$ stays inside the nibble. So the nibble of $G$ is $8-2=6$ for $d_i\ge5$ and 0 otherwise. Now $2U+G$ has the nibble sum $2d_i+g_i$ plus a carry from the lower nibble. For $d_i\le4$ the sum is $2d_i\le8$, plus a carry at most 1, so at most 9, a decimal digit with no carry out. For $d_i\ge5$ it is $2d_i+6+c=(2d_i+c-10)+16$, which is the digit $2d_i+c-10\in\{0,\ldots,9\}$ (as $2d_i+c\le19$) and a carry of 1 to the next nibble. This is exactly the decimal doubling with carry. The carry out of the top nibble is the digit $k$. $\square$

**Theorem C4.4.4.11 (casting out nines).** For octal digits $o_k$, the number $N=\sum o_k8^k$ satisfies $N\equiv\sum(-1)^ko_k\pmod9$. For decimal digits $d_k$, $N=\sum d_k10^k\equiv\sum d_k\pmod9$. A decimal result $D$ of a conversion of an octal number $O$ is therefore wrong if the digit sum of $D$ and the alternating sum of $O$ (the lowest digit with the sign plus) differ modulo 9.

Node: 4.4-thm-casting-nines · Lean: not yet stated

*Explanation.* A random wrong answer passes the test with probability about $\tfrac19$, so about 8 errors in 9 are found. If the test fails, applying it to the value $v$ after each step locates the first wrong step, and a halving search over the steps does it with few checks.

*Examples.* For $1986$ and $(3702)_8$: the digit sum is $1+9+8+6=24\equiv6$ and the alternating sum is $2-0+7-3=6$. A wrong result $1996$ has digit sum $25\equiv7\ne6$, so the check finds the error. The wrong result $1896$ (two digits exchanged) has digit sum 24 and passes, so the check does not find it.

*Proof.* $8\equiv-1$ and $10\equiv1\pmod9$, so $8^k\equiv(-1)^k$ and $10^k\equiv1$. $\square$

### Algorithms and programs

**Algorithm C4.4.4.12 (binary to decimal by doubling).** Input: the bits $a_{m},\ldots,a_1,a_0$ of a binary integer. Output: its decimal digits, four bits per digit.

Node: 4.4-alg-binary-to-bcd · Lean: not yet stated

*The idea.* The Horner method with $b=2$ and the arithmetic of radix 10. The product by 2 is the doubling of Theorem C4.4.4.10, and the new bit is added to the lowest digit.

*The steps.*

```text
binary_to_bcd(a[m], ..., a[0]):
    V <- 0                                   # a BCD number
    for i from m down to 0:
        V <- bcd_double(V)                   # Theorem C4.4.4.10
        V <- V + a[i]                        # the low digit of a doubled number is even, so no carry
    return V
```

*Invariant.* After the pass for the index $i$, $V$ is the BCD form of the value of the bits $a_m\ldots a_i$.

*Correctness.* The doubling multiplies the value by 2, and the doubled value has an even lowest digit (it is $2d$ or $2d-10$), at most 8, so adding a bit never carries. The rest is the correctness of the Horner method.

*A worked run.* Convert $(10110101)_2$, with the arithmetic on words of 16 bits. The values of $V$ in hexadecimal notation, which shows the BCD digits, are:

| bit | $V$ after the pass | decimal value |
|---|---|---|
| 1 | 0x1 | 1 |
| 0 | 0x2 | 2 |
| 1 | 0x5 | 5 |
| 1 | 0x11 | 11 |
| 0 | 0x22 | 22 |
| 1 | 0x45 | 45 |
| 0 | 0x90 | 90 |
| 1 | 0x181 | 181 |

The step from $0x45$ to $0x90$ is one doubling: $V=0x45+0x33=0x78$, $H=0x08$, $G=0x08-0x02=0x06$, and $2U+G=0x8A+0x06=0x90$. So $(10110101)_2=181$.

*Cost.* $m+1$ passes with a fixed number of word operations each, so $O(m)$ word operations as long as the decimal result, at $4$ bits per digit, fits in one word. For longer numbers each pass is a loop over the words of $V$.

**Algorithm C4.4.4.13 (octal to decimal by doubling and subtracting).** Input: the octal digits $o_m\ldots o_1o_0$. Output: the decimal digits of the same number.

Node: 4.4-alg-octal-to-decimal · Lean: not yet stated

*The idea.* This is the Horner method with $b=8$ and the arithmetic of radix 10. Since $8=10-2$, the product $8v+o$ is the decimal string of $v$ followed by the digit $o$, minus $2v$.

*The steps.*

```text
octal_to_decimal(o[m], ..., o[0]):
    v <- o[m]
    for i from m - 1 down to 0:
        v <- (10 * v + o[i]) - 2 * v         # decimal arithmetic; 10v + o[i] is v with o[i] appended
    return v
```

*Invariant.* After the pass for the index $i$, $v$ is the decimal value of $(o_m\ldots o_i)_8$.

*Correctness.* $(10v+o)-2v=8v+o$, which is the Horner step for $b=8$.

*A worked run.* Convert $(3702)_8$.

| step | $10v+o$ (decimal string) | $2v$ | $v$ |
|---|---|---|---|
| start | | | 3 |
| digit 7 | 37 | 6 | 31 |
| digit 0 | 310 | 62 | 248 |
| digit 2 | 2482 | 496 | 1986 |

So $(3702)_8=1986$. A check: $3\cdot512+7\cdot64+0+2=1986$.

*Cost.* $m$ steps, each a doubling and a subtraction of numbers of at most about $m$ digits, so $O(m^2)$ digit operations.

**Algorithm C4.4.4.14 (decimal to octal by doubling and adding).** Input: the decimal digits $d_m\ldots d_0$. Output: the octal digits.

Node: 4.4-alg-decimal-to-octal · Lean: not yet stated

*The idea.* The Horner method with $b=10$ and the arithmetic of radix 8. Since $10=8+2$, the product $10v+d$ is $8v+d+2v$, where $8v+d$ is the octal string of $v$ followed by the digit $d$ (the digit may be 8 or 9, which is not an octal digit but is added as a number).

*The steps.*

```text
decimal_to_octal(d[m], ..., d[0]):
    v <- d[m]
    for i from m - 1 down to 0:
        v <- (8 * v + d[i]) + 2 * v         # octal arithmetic; 8v is v with a zero appended
    return v
```

*Invariant.* After the pass for the index $i$, $v$ is the octal form of the value of $(d_m\ldots d_i)_{10}$.

*Correctness.* $(8v+d)+2v=10v+d$.

*A worked run.* Convert $1986$ to octal. All numbers in the table are octal.

| step | $8v+d$ | $2v$ | $v$ |
|---|---|---|---|
| start | | | 1 |
| digit 9 | $10+9=21$ | 2 | 23 |
| digit 8 | $230+10=240$ | 46 | 306 |
| digit 6 | $3060+6=3066$ | 614 | 3702 |

In the first step $8v=10_8$ and $10_8+9=21_8$. In the second, $8\cdot23_8=230_8$ and $8=10_8$. In the last, $3066_8+614_8=3702_8$, because $6+4=10=12_8$ gives 2 and carry 1, $6+1+1=8=10_8$ gives 0 and carry 1, $0+6+1=7$ and the leading 3. The result is $(3702)_8$, the number of the previous run.

*Cost.* As for Algorithm C4.4.4.13, $O(m^2)$. To remember which procedure subtracts and which adds: the decimal number is smaller than its octal digit string read as decimal, so converting to decimal subtracts.

**Algorithm C4.4.4.15 (a fraction by hand, with the arithmetic of the input radix).** Input: a fraction $0\le u<1$ in radix $b\in\{8,10\}$ and the other radix $B$ of the pair $\{8,10\}$. Output: the first $M$ digits of $u$ in radix $B$, from the left, truncated.

Node: 4.4-alg-frac-hand · Lean: not yet stated

*The idea.* This is the multiplication method with the arithmetic of the input radix. The multiplication by $B$ is done by a shift and one doubling. Decimal to octal multiplies by $8=10-2$: shift, then subtract the double. Octal to decimal multiplies by $10=8+2$: shift, then add the double.

*The steps.*

```text
frac_by_hand(u, b, B, M):                   # {b, B} = {8, 10}; arithmetic in radix b
    for j from 1 to M:
        t <- shift(u) - 2u   if B = 8       # 10u - 2u = 8u, in decimal
        t <- shift(u) + 2u   if B = 10      # 8u + 2u = 10u, in octal
        emit floor(t) as a digit            # the digit may be 8, 9 or 10 in octal notation
        u <- t - floor(t)
```

*Invariant.* As in the multiplication method, after $j$ passes $u_0=\sum_{k\le j}U_{-k}B^{-k}+B^{-j}u_j$.

*Correctness.* The product $t=Bu$ is computed exactly, since $10u-2u=8u$ and $8u+2u=10u$.

*A worked run.* Convert $0.3$ to octal. Decimal arithmetic: $8u=10u-2u$.

| pass | $u$ | $10u-2u$ | digit | new $u$ |
|---|---|---|---|---|
| 1 | 0.3 | $3.0-0.6=2.4$ | 2 | 0.4 |
| 2 | 0.4 | $4.0-0.8=3.2$ | 3 | 0.2 |
| 3 | 0.2 | $2.0-0.4=1.6$ | 1 | 0.6 |
| 4 | 0.6 | $6.0-1.2=4.8$ | 4 | 0.8 |
| 5 | 0.8 | $8.0-1.6=6.4$ | 6 | 0.4 |

The value $0.4$ occurred after pass 1, so the digits 3, 1, 4, 6 repeat: $0.3=(0.2\overline{3146})_8$. Next convert $(0.14)_8$ to decimal. Octal arithmetic: $10u=8u+2u$, and $2\cdot0.14_8=0.30_8$.

| pass | $u$ (octal) | $8u+2u$ (octal) | digit | new $u$ |
|---|---|---|---|---|
| 1 | $0.14$ | $1.4+0.3=1.7$ | 1 | $0.7$ |
| 2 | $0.7$ | $7.0+1.6=10.6$ | $10_8=8$ | $0.6$ |
| 3 | $0.6$ | $6.0+1.4=7.4$ | 7 | $0.4$ |
| 4 | $0.4$ | $4.0+1.0=5.0$ | 5 | $0$ |

So $(0.14)_8=0.1875$, and indeed $\tfrac18+\tfrac4{64}=\tfrac3{16}=0.1875$.

*Cost.* One shift and one doubling with an addition or subtraction per output digit, on numbers of at most $m$ digits, so $O(mM)$ digit operations. By hand this is slower than the integer methods: every pass handles all $m$ places of the fraction, while the integer methods work on a prefix that grows one digit per step.

On a binary machine the doubling of Theorem C4.4.4.10 makes the binary-to-decimal Horner method cost a constant number of word operations per bit, with no division. The constants of the opposite conversion, from binary-coded decimal to binary, can be found by a similar masking idea (Exercise 4.4-19). The hand methods are for people, but they are also the model for hardware: a shift register and an adder that adds or subtracts a shifted copy of the number.

### The exercises

The exercises of this file are Exercise 4.4-10 (halving a binary-coded decimal number), Exercise 4.4-11 (a conversion of an octal integer to decimal), Exercise 4.4-12 (a pencil-and-paper conversion between ternary and decimal), and Exercise 4.4-19 (the conversion of binary-coded decimal to binary by masks). The table of all exercises of the section is in the third file.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_4.lean`, in the namespace `TAOCP.S4_4`. All its theorems are proved, with no `sorry`. None of the results of this part is stated in it: the doubling of a packed decimal number, casting out nines and the hand algorithms have no Lean name, so every Node line above says that it is not yet stated. The conversion methods of the file are described in Part 1 of this section.

### Notes and history

The section of TAOCP on radix conversion credits the octal to decimal method to Walter Soden (1953), the decimal to octal method to Charles P. Rozier (1962), and the doubling of a binary-coded decimal number by masks to Peter L. Montgomery.
