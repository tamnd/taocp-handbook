---
title: The four methods of conversion
follows: "4.4"
nodes: [4.4-def-conversion, 4.4-thm-terminating, 4.4-ex-table, 4.4-(3), 4.4-alg-int-division, 4.4-alg-int-multiplication, 4.4-alg-frac-multiplication, 4.4-alg-frac-division, 4.4-note-hardware]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The four methods of conversion

### Overview

A number written in radix $b$ is to be written in radix $B$. The integer part and the fractional part are converted apart. An integer is converted either by dividing again and again by $B$ and keeping the remainders, or by evaluating its digit polynomial with the arithmetic of the new radix. A fraction is converted either by multiplying again and again by $B$ and keeping the integer parts, or by evaluating its digit polynomial in $1/b$ with the arithmetic of the new radix. This file gives the four procedures with their invariants, hand runs and costs, decides which fractions have a finite form in the new radix, and shows how an integer can be converted by the fraction method.

### The ideas

**The old radix or the new radix does the arithmetic.** Division by $B$ is easy when the numbers are in radix $b$ and $B$ is a single digit or a small number. Evaluating a polynomial in $b$ is easy when the arithmetic is done in radix $B$ and $b$ is small. The routine that fits the machine is the one whose arithmetic the machine has.

**Integers go from the right, fractions go from the left.** Division by $B$ gives the lowest digit first. Multiplication of a fraction by $B$ gives the highest digit first.

**A finite fraction may have no finite image.** The decimal fraction $0.1$ has an infinite binary form. Rounding to a fixed number of places is then part of the method, and a carry can run through all the places.

**An integer is a fraction in disguise.** If $u<B^n<w$, then $u$ is within a rounding error of the fraction $(q+1)/w$ where $q=\lfloor wu/B^n\rfloor$, and the digits of $u$ appear from the left when that fraction is multiplied by $B$ repeatedly.

### Definitions, results and proofs

**Definition C4.4.4.1 (the conversion problem).** Let $b,B\ge2$ be integers. A number $x\ge0$ is given by its radix-$b$ digits, $x=\sum_{i\le m}u_ib^i$ with $0\le u_i<b$, where $i$ runs over a finite set of integers and the digits $u_i$ with $i<0$ are the fractional digits. Radix conversion finds the digits $U_j$, $0\le U_j<B$, with $x=\sum_jU_jB^j$, or, when the radix-$B$ form is infinite or too long, the digits of a rounded value with a stated number $M$ of places after the radix point. The integer part $\lfloor x\rfloor$ and the fraction part $\{x\}=x-\lfloor x\rfloor$ are converted apart, and the digits are joined at the radix point.

Node: 4.4-def-conversion · Lean: `TAOCP.S4_4.val`, `TAOCP.S4_4.fracVal`

*Explanation.* The sign is handled outside the conversion, and only nonnegative numbers enter. The mixed-radix generalization, where the radix changes from place to place, is Exercise 4.4-1 and Exercise 4.4-2.

*Examples.* The decimal integer $1000$ in radix 8 is $(1750)_8$, since $1000=1\cdot512+7\cdot64+5\cdot8+0$. The decimal fraction $0.1$ in radix 2 is $(0.0001100110011\ldots)_2$.

**Theorem C4.4.4.2 (which fractions have a finite form).** Let $x=p/q$ with $\gcd(p,q)=1$ and $q\ge1$. The number $x$ has a terminating radix-$B$ form $(0.U_{-1}\ldots U_{-M})_B$ if and only if every prime factor of $q$ divides $B$.

Node: 4.4-thm-terminating · Lean: `TAOCP.S4_4.Ex4.statement` (partial)

*Explanation.* Only the primes of the reduced denominator matter, not their powers: $1/16$ terminates in radix 2 just as $1/2$ does. A terminating radix-$b$ fraction has a denominator that divides a power of $b$, and Exercise 4.4-4 asks what this says about the passage from radix $b$ to radix $B$.

*Examples.* The fraction $1/10=1/(2\cdot5)$ terminates in radix 10, radix 20 and radix 30, but not in radix 2, because 5 does not divide 2. The fraction $1/3$ terminates in radix 3, 6, 9, 12, 15, and in no other radix up to 16. The table lists for the denominators $q$ the radices $B\le16$ in which $1/q$ terminates (the test is that every prime of $q$ divides $B$):

| $q$ | primes of $q$ | radices $B\le16$ with a finite form of $1/q$ |
|---|---|---|
| 3 | 3 | 3, 6, 9, 12, 15 |
| 6 | 2, 3 | 6, 12 |
| 7 | 7 | 7, 14 |
| 10 | 2, 5 | 10 |
| 12 | 2, 3 | 6, 12 |
| 16 | 2 | 2, 4, 6, 8, 10, 12, 14, 16 |

*Proof.* A terminating form means $x=N/B^M$ for an integer $N$. If $p/q=N/B^M$ then $pB^M=Nq$, so $q\mid pB^M$, and $\gcd(p,q)=1$ gives $q\mid B^M$. Every prime factor of $q$ then divides $B$. Conversely, if every prime factor of $q$ divides $B$, write $q=\prod r_i^{a_i}$ with $r_i\mid B$. For $M\ge\max a_i$ one has $q\mid B^M$, since $r_i^{a_i}\mid r_i^M\mid B^M$ and the prime powers are coprime. Then $x=p(B^M/q)/B^M$ has integer numerator $N=pB^M/q$ and the digits of $N$ in radix $B$, padded to $M$ places, are the digits of $x$ ($N<B^M$ when $x<1$). $\square$

**Example C4.4.4.3 (the digits of $0.1$, $1/3$, $1000$ and $11/16$ in five radices).** The table gives each number in the radices 2, 3, 8, 10 and 16, as computed by the four methods with exact rational arithmetic. A bar marks the period of a repeating form.

Node: 4.4-ex-table · Lean: not yet stated

| radix | $0.1$ | $1/3$ | $1000$ | $11/16$ |
|---|---|---|---|---|
| 2 | $0.0\overline{0011}$ | $0.\overline{01}$ | $1111101000$ | $0.1011$ |
| 3 | $0.\overline{0022}$ | $0.1$ | $1101001$ | $0.\overline{2001}$ |
| 8 | $0.0\overline{6314}$ | $0.\overline{25}$ | $1750$ | $0.54$ |
| 10 | $0.1$ | $0.\overline{3}$ | $1000$ | $0.6875$ |
| 16 | $0.1\overline{9}$ | $0.\overline{5}$ | $3E8$ | $0.B$ |

The integer column always terminates. In the fraction columns Theorem C4.4.4.2 decides each entry: $0.1$ terminates only in radix 10, since $5$ divides no other radix of the table, and $11/16$ terminates in every radix of the table that is even. A form repeats from the first place when the denominator is coprime to the radix, as for $11/16$ in radix 3, and after a preperiod otherwise, as for $0.1$ in radices 2, 8 and 16.

**Theorem C4.4.4.4 (an integer from the left by a fraction, TAOCP eqs. 4.4-(2) and 4.4-(3)).** Let $B\ge2$, $n\ge1$, and let $w>B^n$ be an integer. For an integer $0\le u<B^n$ let $wu=B^nq+r$ with $0\le r<B^n$. Then the first $n$ radix-$B$ digits of the fraction $(q+1)/w$ are the $n$ digits of $u$, padded with leading zeros, and $(q+1)/w<1$.

Node: 4.4-(3) · Lean: `TAOCP.S4_4.fracDigitsNat`, `TAOCP.S4_4.val_fracDigitsNat` (partial)

*Explanation.* The fraction $(q+1)/w$ is $u/B^n$ plus a small excess $(B^n-r)/(wB^n)$. The condition $w>B^n$ keeps the excess below one unit of the $n$th place, since $B^n-r\le B^n<w$, so the excess never changes a digit of $u$. The fraction $(q+1)/w$ is a single-word quantity when $w$ is the word size, so the loop is $n$ multiplications by $B$ with no division. A leading digit is not lost, but $n$ must be fixed before the start. The method needs $u<B^n$ with $B^n<w$ and so applies to numbers of up to $\log_Bw$ digits.

*Examples.* Take $B=10$, $n=4$, $w=2^{16}=65536$ and $u=1234$. Then $wu=80871424=10^4\cdot8087+1424$, so $q=8087$, $r=1424$ and $(q+1)/w=8088/65536=1011/8192=0.1234130859375$. Multiplying by 10 four times gives the integer parts $1,2,3,4$, the digits of $u$. For $u=7$ with the same $w$ and $n=4$: $wu=458752=10^4\cdot45+8752$, so $q=45$, $(q+1)/w=46/65536=0.000701904\ldots$ and the four digits are $0,0,0,7$, with the leading zeros kept.

*Proof.* From $wu=B^nq+r$ follows $B^n(q+1)/w=u+(B^n-r)/w$. Since $1\le B^n-r\le B^n<w$, the correction $\theta=(B^n-r)/w$ satisfies $0<\theta<1$. So $B^n(q+1)/w$ lies in $(u,u+1)$ and $\lfloor B^n(q+1)/w\rfloor=u$. The first $n$ digits of the radix-$B$ fraction $x$ are the digits of $\lfloor B^nx\rfloor$ written with $n$ places, so they are the digits of $u$. For $(q+1)/w<1$: since $u\le B^n-1$, $q\le w(B^n-1)/B^n=w-w/B^n<w-1$, so $q\le w-2$ and $q+1<w$. $\square$

### Algorithms and programs

**Algorithm C4.4.4.5 (the integer by repeated division by $B$).** Input: an integer $u\ge0$, given in radix $b$, and the radix $B$. Output: the digits $U_0,U_1,\ldots,U_{M-1}$ of $u$ in radix $B$, lowest first.

Node: 4.4-alg-int-division · Lean: `TAOCP.S4_4.divDigits`, `TAOCP.S4_4.val_divDigits`, `TAOCP.S4_4.divDigits_lt`

*The idea.* The remainder of $u$ on division by $B$ is its lowest radix-$B$ digit. The quotient has the remaining digits.

*The steps.*

```text
int_by_division(u, B):
    j <- 0
    while u > 0:
        U[j] <- u mod B
        u    <- floor(u / B)
        j    <- j + 1
    return U[0 .. j-1]
```

*Invariant.* With $u_0$ the input and $u_j$ the value of $u$ after $j$ passes, $u_0=\sum_{i<j}U_iB^i+B^ju_j$ and $0\le U_i<B$.

*Correctness.* For $j=0$ the sum is empty and $u_0=u_0$. If the invariant holds for $j$, then $u_j=B\lfloor u_j/B\rfloor+(u_j\bmod B)=Bu_{j+1}+U_j$, which gives it for $j+1$. The values $u_j$ decrease strictly while positive, so the loop ends with $u_M=0$ and $u_0=\sum_{i<M}U_iB^i$. The digits are in range because they are remainders.

*A worked run.* Take $u=1000$ and $B=8$, with the arithmetic in radix 10.

| pass $j$ | $u_j$ | $U_j=u_j\bmod8$ | $u_{j+1}=\lfloor u_j/8\rfloor$ |
|---|---|---|---|
| 0 | 1000 | 0 | 125 |
| 1 | 125 | 5 | 15 |
| 2 | 15 | 7 | 1 |
| 3 | 1 | 1 | 0 |

The digits from the last pass to the first are $1,7,5,0$, so $1000=(1750)_8$.

*Cost.* The number of passes is the number $M$ of radix-$B$ digits, $M=\lfloor\log_Bu\rfloor+1$. Each pass divides an $m$-digit radix-$b$ number by the single digit $B$ in $O(m)$ digit operations when $B$ is a single digit of the machine, so the total is $O(mM)$, which is quadratic in the length.

**Algorithm C4.4.4.6 (the integer by evaluating its digit polynomial in the new radix).** Input: the digits $u_m,\ldots,u_1,u_0$ of an integer in radix $b$. Output: the radix-$B$ digits of $u=\sum u_ib^i$, found with the arithmetic of radix $B$.

Node: 4.4-alg-int-multiplication · Lean: `TAOCP.S4_4.horner`, `TAOCP.S4_4.hornerB`, `TAOCP.S4_4.val_hornerB`, `TAOCP.S4_4.hornerB_eq`

*The idea.* Horner's rule evaluates the polynomial with $m$ multiplications by $b$ and $m$ additions. Each partial value is an integer in radix $B$.

*The steps.*

```text
int_by_horner(u[m], ..., u[0], b):
    v <- 0                                  # in radix B
    for i from m down to 0:
        v <- v * b + u[i]                   # one product by the small number b
    return v
```

*Invariant.* After the pass for the index $i$, $v=\sum_{i\le k\le m}u_kb^{k-i}$, the value of the leading digits $(u_m\ldots u_i)_b$.

*Correctness.* Before the first pass $v=0$, the value of the empty string of digits. The step multiplies the old value by $b$ and adds $u_i$, which is the induction step. At the end $i=0$ and $v=u$.

*A worked run.* Convert $(1750)_8$ to radix 10 with the arithmetic in radix 10, $b=8$.

| digit $u_i$ | $v\cdot8+u_i$ | $v$ |
|---|---|---|
| 1 | $0\cdot8+1$ | 1 |
| 7 | $1\cdot8+7$ | 15 |
| 5 | $15\cdot8+5$ | 125 |
| 0 | $125\cdot8+0$ | 1000 |

*Cost.* There are $m$ passes, each a product of a number of up to $M$ radix-$B$ digits by the single number $b$, so $O(mM)$ digit operations. The method suits input from a keyboard: each digit is used the moment it is read.

**Algorithm C4.4.4.7 (the fraction by repeated multiplication by $B$).** Input: a fraction $0\le u<1$, exact in radix $b$, the radix $B$ and the number $M$ of places wanted. Output: the digits $U_{-1},\ldots,U_{-M}$ of the value $u$ rounded to $M$ places, as a carry bit and $M$ digits.

Node: 4.4-alg-frac-multiplication · Lean: `TAOCP.S4_4.mulDigits`, `TAOCP.S4_4.mulDigits_spec`, `TAOCP.S4_4.roundNum` (partial)

*The idea.* The integer part of $uB$ is the first digit after the point. The fraction part $\{uB\}$ has the rest.

*The steps.*

```text
frac_by_multiplication(u, B, M):
    for j from 1 to M:
        t <- u * B                          # arithmetic in radix b
        U[-j] <- floor(t)
        u <- t - floor(t)
    if u > 1/2:                             # round the last digit up
        add 1 to U[-M] in radix B, propagating carries
        a carry out of U[-1] gives the integer part 1
    return carry, U[-1 .. -M]
```

*Invariant.* After $j$ passes, $u_0=\sum_{k=1}^jU_{-k}B^{-k}+B^{-j}u_j$ with $0\le u_j<1$, where $u_0$ is the input.

*Correctness.* For $j=0$ the claim is trivial. The step writes $Bu_j=U_{-(j+1)}+u_{j+1}$ with integer part $U_{-(j+1)}\in\{0,\ldots,B-1\}$, which gives the invariant for $j+1$. After $M$ passes the truncated digits differ from $u$ by $B^{-M}u_M<B^{-M}$, and adding one unit of the last place when $u_M>\tfrac12$ gives an error of at most $\tfrac12B^{-M}$.

*A worked run.* Convert $u=0.1$ to radix 2 with $M=8$, with the arithmetic in radix 10.

| pass $j$ | $2u_{j-1}$ | digit | $u_j$ |
|---|---|---|---|
| 1 | 0.2 | 0 | 0.2 |
| 2 | 0.4 | 0 | 0.4 |
| 3 | 0.8 | 0 | 0.8 |
| 4 | 1.6 | 1 | 0.6 |
| 5 | 1.2 | 1 | 0.2 |
| 6 | 0.4 | 0 | 0.4 |
| 7 | 0.8 | 0 | 0.8 |
| 8 | 1.6 | 1 | 0.6 |

The truncated digits are $00011001$ with the leftover $u_8=0.6>\tfrac12$, so the last digit is raised: $00011010$. The value is $26/256=0.1015625$, an error of $0.0015625\le\tfrac12\cdot2^{-8}=0.001953\ldots$. The leftovers $0.2,0.4,0.8,0.6$ repeat with period 4, so the infinite form is $0.0\overline{0011}$.

A second run shows the carry. Take $u=0.999$, $B=2$, $M=8$. After 8 passes the digits are $11111111$ and $u_8=0.744>\tfrac12$, since $0.999\cdot256=255.744$. Raising the last digit carries through all places and the result is $(1.00000000)_2$.

*Cost.* One multiplication by the single digit $B$ of an $m$-digit radix-$b$ number per output digit, so $O(mM)$. A carry can run through all $M$ digits, and when the input has $m$ places and $b^m\ge2B^M$ the answer can round up to $1$.

**Algorithm C4.4.4.8 (the fraction by evaluating its digit polynomial in $1/b$).** Input: the digits $u_{-1},\ldots,u_{-m}$ of a fraction in radix $b$. Output: its value in radix $B$, found with the arithmetic of radix $B$.

Node: 4.4-alg-frac-division · Lean: `TAOCP.S4_4.fracVal`, `TAOCP.S4_4.fracVal_mul_pow`, `TAOCP.S4_4.fracVal_eq_sum` (partial)

*The idea.* Horner's rule in the variable $1/b$ starts from the last digit and divides by $b$ at each pass.

*The steps.*

```text
frac_by_horner(u[-1], ..., u[-m], b):
    v <- 0                                  # in radix B
    for i from m down to 1:
        v <- (v + u[-i]) / b                # one division by the small number b
    return v
```

*Invariant.* After the pass for the index $i$, $v=\sum_{k=1}^{m-i+1}u_{-(i+k-1)}b^{-k}$, which is the value of $(0.u_{-i}u_{-i-1}\ldots u_{-m})_b$.

*Correctness.* The step is $v'=(v+u_{-i})/b$. If $v=(0.u_{-i-1}\ldots u_{-m})_b$ then $(u_{-i}+v)/b=(0.u_{-i}u_{-i-1}\ldots)_b$.

*A worked run.* Convert $(0.1011)_2$ to decimal, $b=2$. The digits are used from the right, $1,1,0,1$:

| pass | $v$ before | digit | $(v+\text{digit})/2$ |
|---|---|---|---|
| 1 | 0 | 1 | 0.5 |
| 2 | 0.5 | 1 | 0.75 |
| 3 | 0.75 | 0 | 0.375 |
| 4 | 0.375 | 1 | 0.6875 |

The result $0.6875=11/16$. A second run shows the rounding hazard. Convert $(0.12)_{10}$ to binary with $b=10$ and a register of 8 places, truncating after each division. The first pass gives $(0+2)/10=0.2$, stored as $51/256=0.19921875$. The second gives $(0.19921875+1)/10=0.119921875$, stored as $30/256=0.1171875$. The exact value $0.12\cdot256=30.72$ also has the integer part 30, so here the truncations did no harm, but each division can lose up to one unit of the last place, and the losses add up over $m$ passes.

*Cost.* One division by the single number $b$ per input digit. When $b$ is not a power of $B$ the division is inexact and an error analysis is part of any use of the method.

**Analysis C4.4.4.9 (the conversion on a machine with a binary or a decimal word).** Which of the four methods is cheapest depends on the operations of the machine. This block counts the operations per digit for a binary machine with a word of $w$ values that converts to and from decimal.

Node: 4.4-note-hardware · Lean: not yet stated

*The idea.* Each method needs one operation by $B$ or by $b$ per digit. The cost is set by whether that operation is a division, a product, or a few shifts and additions.

*Binary to decimal.* The division method spends one division per output digit. When the word is large, the digits can be taken in blocks: a block of $k$ decimal digits is one division by $10^k$ (the third file). The integer-from-the-left theorem replaces the divisions by one division and $n$ products, and gives the digits from the left. On a machine with no division at all, Exercise 4.4-9 finds $\lfloor u/10\rfloor$ by shifts and additions, and the decimal doubling of the second file runs the Horner method with no product either.

*Division by a product (TAOCP eq. 4.4-(5)).* A machine with a fast product and a slow division can avoid the division. Let $x$ approximate $1/B$ with $1/B<x\le1/B+1/w$ and let $0\le u\le w$. The product $\lfloor ux\rfloor$ is either $\lfloor u/B\rfloor$ or $\lfloor u/B\rfloor+1$ (Exercise 4.4-7), so $\lfloor u/B\rfloor=\lfloor ux\rfloor-[\,u<B\lfloor ux\rfloor\,]$, where the bracket is 1 when the condition holds and 0 otherwise. A check with $B=10$, $w=65536$ and $x=6554/65536\approx0.100006$ (which satisfies $\tfrac1{10}<x\le\tfrac1{10}+\tfrac1w$): for $u=16389$, $\lfloor ux\rfloor=1639$ although $\lfloor u/10\rfloor=1638$, and the test $16389<16390$ is true, so the correction gives 1638. For $u=65535$, $\lfloor ux\rfloor=6553=\lfloor u/10\rfloor$ and $65535\ge65530$, so no correction is made. Exercise 4.4-8 asks for a program that uses this and no division instruction.

*Decimal to binary.* The Horner method is the usual choice: the product by 10 is one instruction or two shifts and an addition, and the decimal digits are used as they arrive. A decimal fraction is converted by reading its digits as an integer and dividing once by the power of 10, which replaces $m$ inexact divisions by one.

*A decimal machine.* On a machine whose word holds decimal digits, the roles turn around: decimal to binary is the division method in radix 10 with $B=2$ or a power of 2, and binary to decimal is the Horner method with the arithmetic in radix 10.

### The exercises

The exercises of this file are Exercise 4.4-1 and Exercise 4.4-2 (mixed radices), Exercise 4.4-3 (the number of places of a fraction chosen from a tolerance), Exercise 4.4-4 (the two consequences of the terminating theorem), Exercise 4.4-5 (the freedom of the constant in the integer-from-the-left trick), Exercise 4.4-6 (the radices $-2$), Exercise 4.4-7, Exercise 4.4-8 and Exercise 4.4-9 (the quotient by 10 without a division instruction). The table of all exercises of the section is in the third file.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_4.lean`, in the namespace `TAOCP.S4_4`. All its theorems are proved, with no `sorry`. A digit list is a list of natural numbers, and `val` is the value of an integer with the least significant digit first. A fraction is a list with the first digit after the point first, and `fracVal` is its value in $\mathbb Q$. The four methods are pure functions on these lists. Method 1a is `divDigits`, with `val_divDigits`, `divDigits_lt`, `divDigits_last` (no leading zero) and `length_divDigits` (the number of digits is $\lfloor\log_Bu\rfloor+1$), and `divDigits_eq_digits` shows that it agrees with `Nat.digits`. Method 1b is `horner` and, with the arithmetic in radix $B$, `hornerB`, proved correct by `horner_eq_val`, `val_hornerB` and `hornerB_eq`. Method 2a is `mulDigits` on an exact rational, with `mulDigits_spec`, `val_mulDigits` and the remainder `mulRem`. It gives the truncation, and the rounding to $M$ places is `roundNum`, so the carry bit of the algorithm is not modelled. Method 2b is `fracVal`, proved equal to the integer value over $b^m$ by `fracVal_mul_pow`. The integer-from-the-left theorem is covered only through the loop of program (4): `val_fracDigitsNat` says that its digits are the integer $\lfloor B^nx/w\rfloor$ for $x<w$. The terminating theorem is covered by Exercise 4.4-4, stated in `TAOCP.S4_4.Ex4.statement` for the form $a/b^k$, which is the same condition on the prime factors of $b$ and $B$. The file also has the mixed radix versions of the first two methods (`mrDiv`, `mrVal_mrDiv`, `mrHornerB`, `mrVal_mrHornerB`). The table of examples, the hardware count, the MIX programs and the cycle counts are left out. The folders `TAOCP/Problems/S4_4` and `TAOCP/Solutions/S4_4` state and prove exercises 3, 4 and 7. Exercise 3 (the fewest places within a tolerance) is `taranto` with `taranto_spec`, and Exercise 7 is a bound on $\lfloor ux\rfloor$ for $x$ near $\alpha$.

### Notes and history

The section of TAOCP on radix conversion reports that al-Kashi of Samarkand, in his Key to Arithmetic (1427), explained the integer methods by division and by Horner's rule and the fraction method by multiplication, and that Oughtred's Clavis Mathematicæ of 1667 gave a method for sexagesimal and decimal fractions. Legendre (1798) noted that an integer is converted to binary conveniently by repeated division by 64. Goldstine and von Neumann discussed radix conversion at length in 1946 to justify binary machines. The integer-from-the-left trick is due to P. A. Samet (1971).
