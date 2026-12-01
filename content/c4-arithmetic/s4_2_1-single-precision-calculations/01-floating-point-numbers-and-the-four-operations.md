---
title: Floating point numbers, normalization and the four operations
follows: "4.2.1"
nodes: [4.2.1-def-notation, 4.2.1-def-range, 4.2.1-def-normalized, 4.2.1-def-rounding, 4.2.1-alg-fadd, 4.2.1-alg-normalize, Program 4.2.1A, 4.2.1-alg-fmul, Program 4.2.1M, 4.2.1-thm-mul-shift, 4.2.1-thm-add-cases, 4.2.1-ex-toy-format, 4.2.1-ex-hand-add, 4.2.1-note-hardware, 4.2.1-note-history]
sources: [Knu97]
reads_with: []
requires: [P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Floating point numbers, normalization and the four operations

### Overview

A fixed point number has its radix point in a place that the programmer knows. A floating point number carries the place of the radix point with it. The pair $(e,f)$ of an exponent $e$ and a fraction $f$ stands for the value $f\,b^{e-q}$, and the whole of Section 4.2.1 is about computing with such pairs. The section fixes the notation, defines a normalized pair, and then gives three algorithms: addition, which is the long one, multiplication and division, which are short, and normalization, which both of them call at the end and which does the rounding.

This chapter has one result for each algorithm. For addition it is that the algorithm returns the exact sum rounded once, as if the sum had been computed with unlimited digits. For multiplication and division it is that at most one shift to the left is needed, and none to the right. For the sum of two numbers with the same sign it is that no shift to the left is needed at all. Each result has a proof, and each algorithm is run by hand with the base $b=10$, the excess $q=50$ and $p=4$ digits. A python3 simulator in exact rational arithmetic ran the addition algorithm on every pair of normalized numbers in five small formats (the pairs $(b,p)=(2,3),(2,4),(3,2),(4,2),(10,2)$), and the result was the correctly rounded sum each time.

The MIX subroutines of the section are described in words only. The book lists them in full and this chapter does not repeat the listings. Exercise 4.2.1-1 to Exercise 4.2.1-19 belong to this section.

### The ideas

**The exponent and the fraction are separate numbers.** The fraction holds the digits and the exponent holds the scale. Doubling a value changes the exponent or the fraction, never both in a way that cannot be undone. All operations act on the two parts separately, and a final step puts the pair back in standard form.

**Normalization removes the choice.** Without a rule a value has many pairs: $(50,.1234)$ and $(51,.01234)$ are the same value. A normalized pair has a nonzero leading digit, so each value has one pair, the order of two numbers is the order of their pairs read as (exponent, fraction), and the relative error of every rounding is bounded.

**Addition is alignment, add, renormalize.** The number with the smaller exponent is shifted to the right until the exponents agree. The fractions are added and the result is renormalized. If the exponents differ by $p+2$ or more, the smaller number is too small to change the rounded sum.

**One rounding is enough.** If every digit that the shift produces is kept in the sum, the exact sum is available, and rounding it once gives the answer that has the least possible error. Rounding earlier, to a shorter fraction, can give a different result.

**Multiplication and division need little renormalization.** The product of two numbers in $[1/b,1)$ is in $[1/b^2,1)$, so one left shift at most. The quotient is scaled before the division so that it is also in $[1/b^2,1)$.

### Definitions, results and proofs

**Definition C4.4.2.1.1 (floating point number, TAOCP eq. 4.2.1-(1) and (2)).** Fix a base $b\ge2$, an excess $q$ and a number $p$ of digits. A floating point number is a pair $(e,f)$ with an integer exponent $e$ and a fraction $f$ with $|f|<1$ such that $b^pf$ is an integer. Its value is $f\,b^{e-q}$.

Node: 4.2.1-def-notation · Lean: not yet stated

*Explanation.* The condition on $f$ says that the fraction is a signed string of $p$ digits after the radix point, so $-b^p<b^pf<b^p$. The name "floating binary" means $b=2$ and "floating decimal" means $b=10$. The exponent has an excess $q$ so that it can be stored as a non-negative number even when the value is small.

*Example.* Take $b=10$, $q=50$, $p=8$. The speed of light $299\,792\,458$ m/s is $0.299792458\cdot10^9$. Rounded to $8$ digits, the fraction is $.29979246$ and $e-q=9$, so the pair is $(59,+.29979246)$. The mass of the electron, $9.1093837\cdot10^{-31}$ kg, is $.91093837\cdot10^{-30}$ and the pair is $(20,+.91093837)$.

**Definition C4.4.2.1.2 (range of the exponent, overflow and underflow).** The exponent $e$ must lie in a fixed range $0\le e\le E$. A result whose exponent would be greater than $E$ is an exponent overflow, and one whose exponent would be less than $0$ is an exponent underflow.

Node: 4.2.1-def-range · Lean: not yet stated

*Explanation.* The range is part of the format, as the base and the digit count are. A routine must test it after the result is rounded and normalized, not before. Section 4.2.1 of the book also discusses what to do on a violation, and this chapter lists the common faults in the part on algorithms.

*Example.* Let $b=10$, $q=50$, $E=99$. The product of $(99,+.5000)$ and $(99,+.5000)$ has the raw exponent $99+99-50=148$ and the fraction $.25$, so no shift can bring $148$ into $0\le e\le99$ and an exponent overflow is signalled. The product of $(1,+.1000)$ and $(1,+.1000)$ has the raw exponent $1+1-50=-48$ and an exponent underflow is signalled.

**Definition C4.4.2.1.3 (normalized number, TAOCP eq. 4.2.1-(5)).** A floating point number $(e,f)$ is normalized if $1/b\le|f|<1$, that is, if the leading digit of $f$ is not zero. The number $0$ is normalized if its exponent is the smallest possible, $e=0$.

Node: 4.2.1-def-normalized · Lean: not yet stated

*Explanation.* The value $0$ needs an exception because no nonzero digit can lead the fraction $0$. With the smallest exponent, the number $0$ sits below every nonzero normalized number in the order of the next theorem.

*Example.* $(50,+.1000)$ is normalized and $(50,+.0999)$ is not. Both $(50,+.1000)$ and $(51,+.0100)$ have the value $0.1$, and the first is normalized.

**Theorem C4.4.2.1.4 (order of normalized numbers).** Let $u=(e_u,f_u)$ and $v=(e_v,f_v)$ be normalized and nonzero. If $e_u>e_v$ then $|u|>|v|$. If $e_u=e_v$ then $|u|>|v|$ exactly when $|f_u|>|f_v|$.

Node: 4.2.1-def-normalized · Lean: not yet stated

*Proof.* If $e_u>e_v$, then $|u|\ge b^{-1}b^{e_u-q}\ge b^{-1}b^{e_v+1-q}=b^{e_v-q}$, using $|f_u|\ge1/b$ and $e_u\ge e_v+1$. And $|v|=|f_v|b^{e_v-q}<b^{e_v-q}$ because $|f_v|<1$. So $|u|\ge b^{e_v-q}>|v|$. For equal exponents the values are the fractions times the same positive factor. $\square$

*Example.* $(51,+.1000)$ is greater than $(50,+.9999)$: with $q=50$ the values are $1$ and $0.9999$.

**Definition C4.4.2.1.5 (rounding to $p$ digits, TAOCP Algorithm N step N5).** To round a real fraction $f$ to $p$ digits is to replace it by the nearest multiple of $b^{-p}$. If $f$ is exactly halfway between two multiples, and $b$ is even, the multiple $f'$ chosen is the one for which $b^pf'+b/2$ is odd.

Node: 4.2.1-def-rounding · Lean: not yet stated

*Explanation.* The rule on the tie depends on the base. For $b=2$ and $b=10$ the number $b/2$ is odd, so the rule chooses the multiple whose last digit is even. For $b=4$ or $b=100$ the number $b/2$ is even and the rule chooses the multiple whose last digit is odd. The section states the tie rule for even $b$ only. For odd $b$ no tie occurs in a sum, a product or a quotient of the numbers of the format when the result is a rational number with a power of $b$ in the denominator, as for a sum. Rounding may give $|f'|=1$: this is called a rounding overflow, and the algorithm of normalization handles it.

*Example.* In base $10$ with $p=4$, the fraction $.12345$ is halfway between $.1234$ and $.1235$. The multiple $.1234$ has the last digit $4$, which is even, so $.12345$ rounds to $.1234$. The fraction $.12355$ rounds to $.1236$. The fraction $.12346$ rounds to $.1235$ with no tie. In base $100$ with $p=1$ the fraction $0.015$ is halfway between $0.01$ and $0.02$, and the rule chooses $0.01$ because $1+50$ is odd.

**Example C4.4.2.1.6 (all the numbers of a small format).** Let $b=2$, $p=3$, $q=2$ and $0\le e\le3$. The normalized positive numbers are the $16$ values $f\,2^{e-2}$ with $f\in\{4,5,6,7\}/8$. They are $\tfrac18,\tfrac5{32},\tfrac3{16},\tfrac7{32},\tfrac14,\tfrac5{16},\tfrac38,\tfrac7{16},\tfrac12,\tfrac58,\tfrac34,\tfrac78,1,\tfrac54,\tfrac32,\tfrac74$. The gap to the next number is $\tfrac1{32}$ below $\tfrac14$, then $\tfrac1{16}$ up to $\tfrac12$, $\tfrac18$ up to $1$ and $\tfrac14$ above. The gap relative to the number is between $\tfrac17$ and $\tfrac14$, and the gap from $0$ to the smallest positive number $\tfrac18$ is four times the gap above it.

Node: 4.2.1-ex-toy-format · Lean: not yet stated

*A worked check.* A program lists the $16$ values and the $15$ gaps. The gaps $\tfrac1{32},\tfrac1{16},\tfrac18,\tfrac14$ occur $4,4,4,3$ times. The relative gap of a pair with the same exponent is $\tfrac1{8f}$ which is $\tfrac14$ at $f=\tfrac12$ and $\tfrac17$ at $f=\tfrac78$ (the last pair of each exponent, from $f=\tfrac78$ to the next exponent, has the same gap as the others of its exponent, so its relative gap is also $\tfrac17$). The first positive value is $\tfrac12\cdot2^{-2}=\tfrac18$ and the gap above it is $\tfrac1{32}$. 

*Explanation.* The relative gap is at most $b^{1-p}=\tfrac14$ and at least $\tfrac1{b^p-1}=\tfrac17$, so rounding to the nearest number makes a relative error of at most $\tfrac18$. The hole between $0$ and $\tfrac18$ is the effect of normalization, which loses the numbers below the smallest normalized one.

**Theorem C4.4.2.1.7 (sum of two numbers of the same sign).** Let $u$ and $v$ be normalized with the same sign and $e_u\ge e_v$, and put $d=e_u-e_v$ and $f_w=f_u+f_vb^{-d}$. Then $1/b\le|f_w|<2$. So a sum of two numbers of the same sign never needs a shift to the left, and it needs a shift to the right of one place at most.

Node: 4.2.1-thm-add-cases · Lean: not yet stated

*Proof.* $|f_w|=|f_u|+|f_v|b^{-d}\ge|f_u|\ge1/b$, and $|f_w|<1+1$. If $|f_w|\ge1$ one shift to the right gives $|f_w|/b<2/b\le1$, and then $|f_w|/b\ge1/b$. $\square$

*Explanation.* This is why the addition of numbers of the same sign is quick: the loop of left shifts in the normalization does not run. For numbers of opposite signs it can run up to $p$ times, as the next theorem and the second worked run of the addition show.

**Theorem C4.4.2.1.8 (difference of two numbers of opposite signs).** Let $u$ and $v$ be normalized with opposite signs and $e_u\ge e_v$, $d=e_u-e_v$ and $f_w=f_u+f_vb^{-d}$. (a) If $d\ge2$ then $|f_w|\ge1/b^2$, so at most one shift to the left is needed. (b) If $d\le1$ and $|f_w|<1/b$, then $f_w$ is a multiple of $b^{-p-1}$ and the shifted fraction needs no rounding: the result is exact.

Node: 4.2.1-thm-add-cases · Lean: not yet stated

*Proof.* (a) $|f_w|\ge|f_u|-|f_v|b^{-d}>1/b-b^{-2}=(b-1)/b^2\ge1/b^2$. (b) The number $f_u$ is a multiple of $b^{-p}$ and $f_vb^{-d}$ with $d\le1$ is a multiple of $b^{-p-1}$, so $f_w$ is a multiple of $b^{-p-1}$. If $|f_w|<1/b$ then one shift to the left multiplies it by $b$, which makes it a multiple of $b^{-p}$ with $|f|<1$. That is a $p$-digit fraction. Further shifts keep it so. $\square$

*Example.* $(50,+.1000)\oplus(49,-.9990)$: $d=1$, and $.1000-.09990=.00010$. The result is below $.1$, so it is exact: $.0001=(\,.1000\,)\cdot10^{-3}$ and the pair is $(47,+.1000)$.

**Theorem C4.4.2.1.9 (shifts in multiplication and division, TAOCP step M2).** Let $u$ and $v$ be normalized and nonzero. The product fraction $f_uf_v$ satisfies $1/b^2\le|f_uf_v|<1$. The quotient fraction $(b^{-1}f_u)/f_v$ satisfies $1/b^2<|(b^{-1}f_u)/f_v|<1$. So normalizing a product needs at most one shift to the left, and normalizing a quotient needs at most one shift to the left and no shift to the right.

Node: 4.2.1-thm-mul-shift · Lean: not yet stated

*Proof.* Product: $|f_u|,|f_v|\in[1/b,1)$ so the product is in $[1/b^2,1)$. Quotient: $|f_u|/|f_v|$ is greater than $(1/b)/1$ and less than $1/(1/b)=b$. So after the division by $b$ the value is greater than $1/b^2$ and less than $1$. $\square$

*Explanation.* The exponent rules go with these formulas: $e_w=e_u+e_v-q$ for the product, and $e_w=e_u-e_v+q+1$ for the quotient. The extra $+1$ in the quotient is the exponent of the scaling by $b^{-1}$. That rounding overflow cannot happen in the normalization of a quotient is Exercise 4.2.1-12. For a product it can happen, although the largest product $|f_uf_v|$ is $1-2b^{-p}+b^{-2p}$, which is less than $1$ and not within half a unit of $1$; this is Exercise 4.2.1-11.

### Algorithms and programs

**Algorithm C4.4.2.1.10 (normalization of a raw exponent and a raw fraction, TAOCP Section 4.2.1).** Input: an integer $e$ and a real fraction $f$ with $|f|<b$, in a floating point format $(b,p)$. Output: the normalized pair $(e',f')$ that is the rounded value of $f\,b^{e}$, or a signal of overflow or underflow.

Node: 4.2.1-alg-normalize · Lean: not yet stated

*The idea.* Bring the leading digit of $f$ to the first place after the point, which scales $f$ and moves $e$ the other way. Round to $p$ digits. If the rounding carried into a new leading digit, scale once more. Only then test the exponent.

*The steps.*

```text
if f = 0: return (0, 0)                  # the number zero, smallest exponent
s <- sign of f;  a <- |f|
if a >= 1:                               # fraction overflow
    a <- a / b;  e <- e + 1
else:
    while a < 1/b:                       # scale left
        a <- a * b;  e <- e - 1
loop:
    a' <- round(a to p digits)           # the tie rule of the definition
    if a' < 1: break
    a <- a' / b;  e <- e + 1             # rounding overflow, a' = 1, so a = 1/b
if e > E: signal exponent overflow
if e < 0: signal exponent underflow
return (e, s * a')
```

*A worked run.* Take $b=10$, $p=4$, and four raw pairs. (1) $e=52$, $f=0.0004567891$: three shifts to the left give $a=.4567891$, $e=49$, and the rounding gives $.4568$: the result is $(49,+.4568)$. (2) $e=52$, $f=3.77777$: $a\ge1$, so $a=.377777$, $e=53$, and the rounding gives $.3778$. (3) $e=52$, $f=0.99996$: $a=.99996$ is not below $1/b$ and not at least $1$. The rounding gives $1.0000$ which is a rounding overflow, so $a=.1000$ and $e=53$. (4) $e=52$, $f=-0.00001234$: four shifts to the left, $e=48$, and the exact $-.1234$. A program with exact fractions gives the same four results.

*Correctness.* Invariant: the number $s\,a\,b^{e}$ equals $f\,b^{e_0}$ up to the rounding already done. Each shift changes $a$ by a factor $b^{\pm1}$ and $e$ by $\mp1$. When the left loop ends, $1/b\le a<1$. A fraction overflow with $|f|<b$ gives $1/b\le a<1$ after one shift to the right. The rounding then gives $a'$ in $[1/b,1]$, since $1/b$ is a multiple of $b^{-p}$ and the rounding does not decrease below it. If $a'=1$ then $a=1/b$ exactly, and the second rounding is exact, so the loop runs at most twice.

*Cost.* One shift per leading zero digit of $f$. For the raw fraction of a sum of numbers of the same sign there is no shift to the left, for that of a product or a quotient at most one, and for that of a sum of numbers of opposite signs at most $p$ (by the theorems above).

**Algorithm C4.4.2.1.11 (floating point addition of two normalized numbers, TAOCP Section 4.2.1).** Input: normalized numbers $u=(e_u,f_u)$ and $v=(e_v,f_v)$ in the format $(b,q,p)$. Output: the normalized number $w=u\oplus v$. For $u\ominus v$ replace $f_v$ by $-f_v$.

Node: 4.2.1-alg-fadd · Lean: not yet stated

*The idea.* Make the larger exponent the working exponent and shift the other fraction to the right by the difference. Add the fractions with all the digits that the shift creates, and normalize once.

*The steps.*

```text
if e_u < e_v: swap (e_u, f_u) with (e_v, f_v)
d <- e_u - e_v
if d >= p + 2:
    f_w <- f_u                       # v is too small to matter
else:
    f_w <- f_u + f_v / b^d           # all digits kept: up to 2p+1 after the point
return normalize(e_u, f_w)
```

*A worked run.* Base $10$, $p=4$. (1) $(50,+.1234)\oplus(48,+.5678)$: $d=2$, $f_v/100=.005678$, the sum is $.129078$ and the normalization rounds it to $.1291$, giving $(50,+.1291)$. (2) $(50,+.1000)\oplus(49,-.9990)$: $d=1$, $f_v/10=-.09990$, the sum $.00010$ is shifted left three places and the pair is $(47,+.1000)$, exact. (3) $(60,+.3000)\oplus(50,+.5000)$: $d=10\ge p+2=6$, so $f_w=f_u$ and the result is $(60,+.3000)$. (4) $(50,+.1234)\oplus(46,+.5000)$: $d=4$, the sum is $.12345$ which is a tie, and the rule picks the even last digit: $(50,+.1234)$. (5) $(50,+.1235)\oplus(46,+.5000)$: the sum $.12355$ is a tie and the last digit is made even: $(50,+.1236)$. The simulator confirms the five results.

*Correctness.* The aim is that the result is the number obtained by rounding the exact sum $u+v$ once. For $d\le p+1$ the shifted $f_vb^{-d}$ has at most $p+d\le2p+1$ digits, so the sum in the algorithm is exact and the call of normalization rounds it once. For $d\ge p+2$ let $t=|f_v|b^{-d}<b^{-p-2}$. If $u$ and $v$ have the same sign then $f_u<f_u+t<\min(1,f_u+b^{-p}/2)$ and the nearest multiple of $b^{-p}$ is $f_u$ with no tie. If the signs differ and $f_u-t\ge1/b$ the same holds from below. If $f_u=1/b$ and the exact sum falls below $1/b$, the grid of normalized numbers there has the spacing $b^{-p-1}$, and $t<b^{-p-2}\le b^{-p-1}/2$ again so $f_u$ is the nearest. So $f_w=f_u$ is the rounded sum in all cases. A program ran the algorithm on every pair of normalized numbers in the formats $(b,p,\text{exponent range})=(2,3,0..6)$, $(2,4,0..6)$, $(3,2,0..5)$, $(4,2,0..5)$ and $(10,2,0..3)$ with the positive and negative fractions, and compared with the exact sum rounded once: the two agreed on all $3136+12544+5184+20736+518400$ pairs.

*Cost.* One comparison and one subtraction for the alignment, a shift of $d\le p+1$ places, one addition of $2p+1$ digits, and the cost of the normalization. When the book's accumulator is shorter than $2p+1$ digits, a shorter sum is possible with care, and Exercise 4.2.1-5 asks for the proof.

**Algorithm C4.4.2.1.12 (floating point multiplication and division of normalized numbers, TAOCP Section 4.2.1).** Input: normalized $u$ and $v$, and $v\ne0$ for a division. Output: the normalized $w=u\otimes v$ or $w=u\oslash v$.

Node: 4.2.1-alg-fmul · Lean: not yet stated

*The idea.* Multiply the fractions and add the exponents, or divide the fractions and subtract the exponents. In both cases correct the exponent for the excess $q$ and normalize.

*The steps.*

```text
if multiplication:
    e_w <- e_u + e_v - q;     f_w <- f_u * f_v
else:                                  # division, v nonzero
    e_w <- e_u - e_v + q + 1; f_w <- (f_u / b) / f_v
return normalize(e_w, f_w)
```

*A worked run.* Base $10$, $q=50$, $p=4$. (1) $(52,+.2500)\otimes(53,+.3000)$: $e_w=52+53-50=55$, $f_w=.075$. One shift to the left gives $.7500$ and $e=54$, so the result is $(54,+.7500)$ and the value is $0.75\cdot10^{4}=7500=25\cdot300$. (2) $(50,+.1000)\oslash(50,+.9999)$: $e_w=50-50+50+1=51$, $f_w=.01/.9999=.0100010001\ldots$, one shift to the left gives $.100010001\ldots$ and $e=50$, and the rounding gives $(50,+.1000)$. (3) The raw exponent can look out of range and be in range: $(99,+.1000)\otimes(51,+.1000)$ has $e_w=99+51-50=100$ and $f_w=.01$, and the shift to the left gives $(99,+.1000)$ which is in range for $E=99$.

*Correctness.* The values of the pair are $f_ub^{e_u-q}\cdot f_vb^{e_v-q}=f_uf_v\,b^{(e_u+e_v-q)-q}$ and $f_ub^{e_u-q}/(f_vb^{e_v-q})=(f_u/f_v)b^{e_u-e_v}=(b^{-1}f_u/f_v)\,b^{(e_u-e_v+q+1)-q}$. By the theorem on the shifts the fraction is in $[1/b^2,1)$ and normalization is correct.

*Cost.* One multiplication or division of $p$-digit fractions, one addition of exponents, at most one shift and the rounding. The product of two $p$-digit fractions has $2p$ digits.

**Example C4.4.2.1.13 (a hand run in base 10 with four digits).** The five runs of the addition and the three runs of the multiplication and the division above use $b=10$, $q=50$, $p=4$, and each was checked by the simulator.

Node: 4.2.1-ex-hand-add · Lean: not yet stated

**Program C4.4.2.1.14 (the MIX subroutines of the section, TAOCP Programs 4.2.1A and 4.2.1M).** The book codes the addition with its normalization and the multiplication and division as MIX subroutines. This chapter gives no listing. Some design points are stated here in words, and each was checked in the book. (a) The three steps of the unpacking and of the ordering of the exponents are merged. (b) The addition of the fractions needs $2p+1=9$ digits for $p=4$ but a MIX accumulator holds $5$ bytes, so the register pair rA and rX serves, and the first part of the addition routine is long. The book remarks that the routine could be about half as long if some accuracy was given up, and that the following section shows why that is a bad bargain. (c) The routine for the normalization is shared by the multiplication, the division and the conversion from an integer. (d) The division routine compares $|f_u|$ with $|f_v|$ and divides either directly or after scaling the numerator by $1/b$, so that the quotient in rA is never of the form $0ffff$ and keeps five significant bytes for the rounding. (e) The running time of the addition depends on the data. Section 4.2.4 analyses it, and Exercise 4.2.1-19 asks for it.

Node: Program 4.2.1A · Lean: not yet stated

Node: Program 4.2.1M · Lean: not yet stated

**Common faults.** Six faults are named in the section, and each has a short reason.

*Losing the sign.* A shift that passes the sign, or a zero result with the wrong sign, can reverse a result. See Exercise 4.2.1-6 for the sign of a zero sum.

*Checking the exponent too early.* The raw exponent is only a guess until the normalization has shifted and rounded. The product $(99,+.1000)\otimes(51,+.1000)$ in the run above has the raw exponent $100$ and the exponent $99$ after one shift. A check before the normalization signals a false overflow. The same holds for underflow in the other direction.

*Dropping underflow silently.* Setting an underflowed result to zero loses all the significant digits. The two products $(u\otimes v)\otimes w$ and $u\otimes(v\otimes w)$ can then differ greatly. See Exercise 4.2.1-9.

*Inserted garbage.* A shift to the left must bring zeros in at the right, so the register for the low part must be cleared before the shift of an integer.

*Rounding overflow.* A fraction such as $.99996$ rounds to $1$ with $p=4$, and the pair must be scaled once more, as the third raw pair of the run of the normalization shows. One argument for ignoring it says that $.9999$ and $1.000$ stand for intervals that contain each other, but the argument does not fit the view of floating point arithmetic that Section 4.2.2 takes.

*Rounding before the normalization.* A first rounding at the wrong place followed by a second rounding at the right place can give a different result from one rounding. The rounding of step A5 must wait for the end of the sum.

*Too few digits in the middle.* The accuracy bounds of Section 4.2.2 hold for correctly rounded results, so every routine should return one, with no exceptions for rare cases.

### The exercises

The table lists the 19 exercises of Section 4.2.1.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.2.1-1 | 10 |  | K3 | not yet stated | X2, Exercise 4.2.1-1 |
| 4.2.1-2 | 12 |  | K3 | not yet stated | X2, Exercise 4.2.1-2 |
| 4.2.1-3 | 11 |  | K1 | not yet stated | X2, Exercise 4.2.1-3 |
| 4.2.1-4 | 16 | ▶ | K3 | not yet stated | X2, Exercise 4.2.1-4 |
| 4.2.1-5 | 24 | ▶ | K1 | not yet stated | X2, Exercise 4.2.1-5 |
| 4.2.1-6 | 20 |  | K3 | not yet stated | X2, Exercise 4.2.1-6 |
| 4.2.1-7 | 27 |  | informal | not yet stated | X2, Exercise 4.2.1-7 |
| 4.2.1-8 | 20 |  | K3 | not yet stated | X2, Exercise 4.2.1-8 |
| 4.2.1-9 | 24 | M | K3 | not yet stated | X2, Exercise 4.2.1-9 |
| 4.2.1-10 | 12 |  | K3 | not yet stated | X2, Exercise 4.2.1-10 |
| 4.2.1-11 | 20 | ▶ M | K3 | not yet stated | X2, Exercise 4.2.1-11 |
| 4.2.1-12 | 25 | M | K1 | not yet stated | X2, Exercise 4.2.1-12 |
| 4.2.1-13 | 30 |  | K5 | not yet stated | X2, Exercise 4.2.1-13 |
| 4.2.1-14 | 25 |  | K6 | not yet stated | X2, Exercise 4.2.1-14 |
| 4.2.1-15 | 28 | ▶ | K6 | not yet stated | X2, Exercise 4.2.1-15 |
| 4.2.1-16 | 21 | HM | K5 | not yet stated | X2, Exercise 4.2.1-16 |
| 4.2.1-17 | 40 |  | K9 | not yet stated | X2, Exercise 4.2.1-17 |
| 4.2.1-18 | 25 |  | K5 | not yet stated | X2, Exercise 4.2.1-18 |
| 4.2.1-19 | 24 |  | K7 | not yet stated | X2, Exercise 4.2.1-19 |

Rows marked K3 ask for a value, K1 for a proof, K5 for an algorithm, K6 for a program and K7 for an analysis. Exercises 4.2.1-14, 4.2.1-15 and 4.2.1-19 refer to the MIX subroutines of the section and need the listings of the book.

### Lean

The project tamnd/taocp-lean has no file for Section 4.2.1: its folder of problems holds only the sections of Volume 1. No floating point number is stated in Lean here. The statements of this chapter are checked by a python3 program with exact rational arithmetic, not by a proof assistant.

### Notes and history

**Hardware and the integer tricks.** Most computers for science have floating point in the hardware, and MIX has an optional attachment with the operations FADD, FSUB, FMUL, FDIV, FLOT, FCMP and FIX. Two uses of an addition are worth knowing. The first rounds a number to an integer with an addition of a constant that has the unit of the last place at the integer position. In base $10$ with $p=8$ and $q=50$, add the constant $10^7=(58,+.10000000)$ and subtract it again. The simulator gives: $37.62$ becomes $10000038$ and then $38$, $37.5$ gives $10000038$ by the rule of the tie and so $38$ again, $38.5$ also gives $38$ and $0.4$ gives $0$. The method holds for $0\le x<9\cdot10^7$ and it follows the tie rule of the format. The second use converts an integer to floating point by shifting it and adding zero, which forces the normalization.

Node: 4.2.1-note-hardware · Lean: not yet stated

**History.** The book traces floating point to the Babylonian radix $60$ arithmetic with an understood exponent, to Torres y Quevedo in 1914, Zuse in 1936 and Stibitz in 1939 for the machines, and to the first published routines of Wilkes, Wheeler and Gill in 1951. Manufacturers adopted the ANSI and IEEE standard 754 in the late 1980s. The book notes that "gradual underflow", in which the fraction may stay unnormalized at the smallest exponent, is outside the simple error formulas of Section 4.2.2.

Node: 4.2.1-note-history · Lean: not yet stated
