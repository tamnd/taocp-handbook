---
title: Floating point numbers, normalization and the four operations
follows: "4.2.1"
nodes: [4.2.1-(1), 4.2.1-def-range, 4.2.1-(5), 4.2.1-thm-order, 4.2.1-def-rounding, 4.2.1-ex-toy-format, 4.2.1-thm-add-cases, 4.2.1-thm-sub-cases, 4.2.1-thm-mul-shift, Algorithm 4.2.1N, Algorithm 4.2.1A, Algorithm 4.2.1M, 4.2.1-ex-hand-add, Program 4.2.1A, Program 4.2.1M, 4.2.1-note-hardware, 4.2.1-note-history]
sources: [Knu97]
reads_with: []
requires: [P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Floating point numbers, normalization and the four operations

### Overview

A fixed point number keeps its radix point where the programmer put it, so a program that handles both the mass of an electron and the speed of light must rescale by hand. A floating point number carries the position of the point with it: the pair $(e,f)$ of an exponent $e$ and a fraction $f$ stands for $f\,b^{e-q}$. Section 4.2.1 builds the four operations on such pairs. Addition is the long algorithm, multiplication and division are short, and normalization, which finishes every operation and does the rounding, is shared by all three.

The question for each algorithm is how much work remains after the raw result is formed, and the answers are the results of this chapter. Addition returns the exact sum rounded once, as if it had been computed with unlimited digits. A product or a quotient needs at most one shift to the left before rounding, and only a product can need a shift to the right, after a rounding overflow. A sum of two numbers of the same sign needs no shift to the left and at most one to the right. Each result is proved and each algorithm is run by hand with $b=10$, $q=50$ and $p=4$. Exact rational arithmetic confirms the claim about addition on every pair of normalized numbers in five small formats, $(b,p)=(2,3),(2,4),(3,2),(4,2),(10,2)$.

The MIX subroutines of the section are described by their memory, a short trace and their cost, without listings. Exercises 4.2.1-1 to 4.2.1-19 belong to this section.

### The ideas

The exponent and the fraction are separate numbers: the fraction holds the digits and the exponent holds the scale. Operations act on the two parts separately, and a final step puts the pair back in standard form.

Without a rule a value has many pairs, since $(50,.1234)$ and $(51,.01234)$ are the same value. Normalization removes the choice by requiring a nonzero leading digit. Then each value has one pair, the order of two nonzero numbers is the order of their pairs read as (exponent, absolute value of fraction), and the relative error of every rounding is bounded.

Addition is alignment, addition, renormalization. The number with the smaller exponent is shifted right until the exponents agree, the fractions are added, and the result is normalized. If the exponents differ by $p+2$ or more, the smaller number is too small to change the rounded sum.

One rounding is enough, and it must be only one. If every digit that the shift produces is kept in the sum, the exact sum is available, and rounding it once gives the answer with the least possible error; rounding earlier to a shorter fraction can give a different result.

Multiplication and division need little renormalization. The product of two fractions in $[1/b,1)$ lies in $[1/b^2,1)$, so one left shift is enough. The quotient is scaled by $1/b$ before the division so that it lies in the same interval.

### Definitions, results and proofs

The first definition fixes what a pair means, and the three after it say which pairs are allowed, which are standard, and how they are ordered.

**Definition C4.4.2.1.1 (floating point number, TAOCP eq. 4.2.1(1) and (2)).** Fix a base $b\ge2$, an excess $q$ and a number $p$ of digits. A floating point number is a pair $(e,f)$ with an integer exponent $e$ and a fraction $f$ with $|f|<1$ such that $b^pf$ is an integer. Its value is $f\,b^{e-q}$.

Node: 4.2.1-(1) · Lean: not yet stated

The condition on $f$ says that the fraction is a signed string of $p$ digits after the radix point, so $-b^p<b^pf<b^p$. "Floating binary" means $b=2$ and "floating decimal" means $b=10$. The excess $q$ lets the exponent be stored as a non-negative number even when the value is small. MIX packs a number into one word, a sign, one byte for $e$ and four bytes for $f$, so that $b$ is the byte size, $p=4$ and $q=\lfloor b/2\rfloor$ (TAOCP eq. 4.2.1(4)).

Take $b=10$, $q=50$, $p=8$. The speed of light $299\,792\,458$ m/s is $0.299792458\cdot10^9$; rounded to $8$ digits the fraction is $.29979246$ and $e-q=9$, so the pair is $(59,+.29979246)$. The mass of the electron, $9.1093837\cdot10^{-31}$ kg, is $.91093837\cdot10^{-30}$ and the pair is $(20,+.91093837)$.

An exponent is a stored byte, so it has a finite range, and a result can fall outside it.

**Definition C4.4.2.1.2 (range of the exponent, overflow and underflow).** The exponent $e$ must lie in a fixed range $0\le e\le E$. A result whose exponent would be greater than $E$ is an exponent overflow, and one whose exponent would be less than $0$ is an exponent underflow.

Node: 4.2.1-def-range · Lean: not yet stated

The range is part of the format, like the base and the digit count. A routine must test it after the result is rounded and normalized, not before; the list of common faults below gives the reasons. Let $b=10$, $q=50$, $E=99$. The product of $(99,+.5000)$ and $(99,+.5000)$ has the raw exponent $99+99-50=148$ and the fraction $.25$, which needs no shift, so $148$ stays above $99$ and an exponent overflow is signalled. The product of $(1,+.1000)$ and $(1,+.1000)$ has the raw exponent $1+1-50=-48$, and an exponent underflow is signalled.

Within the range, the representation is still not unique. The next definition picks one pair for each value.

**Definition C4.4.2.1.3 (normalized number, TAOCP eq. 4.2.1(5)).** A pair $(e,f)$ is called normalized when $1/b\le|f|<1$, that is, if the leading digit of $f$ is not zero. The number $0$ is normalized if its exponent is the smallest possible, $e=0$.

Node: 4.2.1-(5) · Lean: not yet stated

Zero needs an exception because no nonzero digit can lead the fraction $0$. With the smallest exponent it sits below every nonzero normalized number in the order of the next theorem. For example $(50,+.1000)$ is normalized and $(50,+.0999)$ is not, and $(50,+.1000)$ and $(51,+.0100)$ both have the value $0.1$, of which the first is normalized.

The point of normalizing is that magnitudes can be compared without computing values.

**Theorem C4.4.2.1.4 (order of normalized numbers).** Let $u=(e_u,f_u)$ and $v=(e_v,f_v)$ be normalized and nonzero. If $e_u>e_v$ then $|u|>|v|$. If $e_u=e_v$ then $|u|>|v|$ exactly when $|f_u|>|f_v|$.

Node: 4.2.1-thm-order · Lean: not yet stated

*Proof.* The smallest value with exponent $e_u$ is at least as large as the largest value with exponent $e_v$, because a leading digit of at least $1$ at the larger exponent outweighs any fraction below $1$ at the smaller. If $e_u>e_v$, then $|u|\ge b^{-1}b^{e_u-q}\ge b^{-1}b^{e_v+1-q}=b^{e_v-q}$, using $|f_u|\ge1/b$ and $e_u\ge e_v+1$. And $|v|=|f_v|b^{e_v-q}<b^{e_v-q}$ because $|f_v|<1$. So $|u|\ge b^{e_v-q}>|v|$. For equal exponents the values are the fractions times the same positive factor. $\square$

So $(51,+.1000)$ is greater than $(50,+.9999)$: with $q=50$ the values are $1$ and $0.9999$.

Every operation ends by rounding, so the rounding rule has to be exact, including what happens on a tie.

**Definition C4.4.2.1.5 (rounding to $p$ digits, the rounding step of TAOCP Algorithm 4.2.1N).** To round a real fraction $f$ to $p$ digits is to replace it by the nearest multiple of $b^{-p}$. If $f$ is exactly halfway between two multiples, and $b$ is even, the multiple $f'$ chosen is the one for which $b^pf'+b/2$ is odd.

Node: 4.2.1-def-rounding · Lean: not yet stated

The tie rule depends on the base. For $b=2$ and $b=10$ the number $b/2$ is odd, so the rule chooses the multiple whose last digit is even. For $b=4$ or $b=100$ the number $b/2$ is even and the rule chooses the multiple whose last digit is odd. For odd $b$ a sum or a product has no tie, because its exact value has a power of $b$ as denominator and $b^pf$ cannot then end in exactly one half. A quotient can tie: with $b=3$, $p=2$, $f_u=\tfrac59$ and $f_v=\tfrac69$ the scaled quotient $\tfrac5{18}$ becomes $\tfrac56$ after one shift to the left, and $9\cdot\tfrac56=7.5$ lies halfway between $7$ and $8$, so an odd base needs a tie rule too. Rounding may give $|f'|=1$, a rounding overflow, which the normalization handles.

In base $10$ with $p=4$ the fraction $.12345$ is halfway between $.1234$ and $.1235$, and the rule picks the one with even last digit, $.1234$. The fraction $.12355$ rounds to $.1236$, and $.12346$ rounds to $.1235$ with no tie. In base $100$ with $p=1$ the fraction $0.015$ is halfway between $0.01$ and $0.02$, and the rule chooses $0.01$ because $1+50$ is odd.

A format has only finitely many numbers, and a small one can be listed completely. It shows how the spacing of floating point numbers behaves, which is what makes the error bounds of Section 4.2.2 work.

**Example C4.4.2.1.6 (all the numbers of a small format).** Let $b=2$, $p=3$, $q=2$ and $0\le e\le3$. The normalized positive numbers are the $16$ values $f\,2^{e-2}$ with $f\in\{4,5,6,7\}/8$. They are $\tfrac18,\tfrac5{32},\tfrac3{16},\tfrac7{32},\tfrac14,\tfrac5{16},\tfrac38,\tfrac7{16},\tfrac12,\tfrac58,\tfrac34,\tfrac78,1,\tfrac54,\tfrac32,\tfrac74$. The gap to the next number is $\tfrac1{32}$ below $\tfrac14$, then $\tfrac1{16}$ up to $\tfrac12$, $\tfrac18$ up to $1$ and $\tfrac14$ above. The gap relative to the number is between $\tfrac17$ and $\tfrac14$, and the gap from $0$ to the smallest positive number $\tfrac18$ is four times the gap above it.

Node: 4.2.1-ex-toy-format · Lean: not yet stated

The $15$ gaps are $\tfrac1{32},\tfrac1{16},\tfrac18,\tfrac14$, occurring $4,4,4,3$ times. Within one exponent the relative gap is $\tfrac1{8f}$, which is $\tfrac14$ at $f=\tfrac12$ and $\tfrac17$ at $f=\tfrac78$; the last pair of each exponent, from $f=\tfrac78$ to the next exponent, has the same gap as the others of its exponent, so its relative gap is also $\tfrac17$. The first positive value is $\tfrac12\cdot2^{-2}=\tfrac18$ and the gap above it is $\tfrac1{32}$. The relative gap is at most $b^{1-p}=\tfrac14$ and at least $\tfrac1{b^p-1}=\tfrac17$, so rounding to the nearest number makes a relative error of at most $\tfrac18$. The hole between $0$ and $\tfrac18$ is the price of normalization, which has no numbers below the smallest normalized one.

The cost of normalizing a sum depends on whether the operands cancel, so addition splits by sign. Same signs come first, where nothing can cancel.

**Theorem C4.4.2.1.7 (sum of two numbers of the same sign).** Let $u$ and $v$ be normalized with the same sign and $e_u\ge e_v$, and put $d=e_u-e_v$ and $f_w=f_u+f_vb^{-d}$. Then $1/b\le|f_w|<2$. So a sum of two numbers of the same sign never needs a shift to the left, and it needs a shift to the right of one place at most.

Node: 4.2.1-thm-add-cases · Lean: not yet stated

The bound $1/b\le|f_w|$ is immediate because adding a number of the same sign cannot shrink the larger fraction. The delicate point is that a rounding overflow does not force a second shift to the right.

*Proof.* $|f_w|=|f_u|+|f_v|b^{-d}\ge|f_u|\ge1/b$, and $|f_w|<1+1$. If $|f_w|\ge1$ one shift to the right gives $|f_w|/b<2/b\le1$, and then $|f_w|/b\ge1/b$. A rounding overflow adds no second shift. If $|f_w|\ge1$, then $|f_w|\le|f_u|+|f_v|\le2(1-b^{-p})$, so the shifted fraction is at most $2(1-b^{-p})/b\le1-b^{-p}$, and since $1-b^{-p}$ is a multiple of $b^{-p}$ the rounding gives at most $1-b^{-p}$. If $|f_w|<1$, the only shift to the right is the one after a rounding overflow. $\square$

For numbers of the same sign, then, the loop of left shifts in the normalization never runs. For opposite signs it can run up to $p$ times, and the next theorem says exactly when the loss of leading digits is harmless.

**Theorem C4.4.2.1.8 (difference of two numbers of opposite signs).** Let $u$ and $v$ be normalized with opposite signs and $e_u\ge e_v$, $d=e_u-e_v$ and $f_w=f_u+f_vb^{-d}$. (a) If $d\ge2$ then $|f_w|\ge1/b^2$, so at most one shift to the left is needed. (b) If $d\le1$ and $|f_w|<1/b$, then $f_w$ is a multiple of $b^{-p-1}$ and the shifted fraction needs no rounding: the result is exact.

Node: 4.2.1-thm-sub-cases · Lean: not yet stated

*Proof.* (a) $|f_w|\ge|f_u|-|f_v|b^{-d}>1/b-b^{-2}=(b-1)/b^2\ge1/b^2$. (b) The number $f_u$ is a multiple of $b^{-p}$ and $f_vb^{-d}$ with $d\le1$ is a multiple of $b^{-p-1}$, so $f_w$ is a multiple of $b^{-p-1}$. If $|f_w|<1/b$ then one shift to the left multiplies it by $b$, which makes it a multiple of $b^{-p}$ with $|f|<1$. That is a $p$-digit fraction. Further shifts keep it so. $\square$

In $(50,+.1000)\oplus(49,-.9990)$ one has $d=1$ and $.1000-.09990=.00010$. The result is below $.1$, so it is exact: $.0001=(\,.1000\,)\cdot10^{-3}$ and the pair is $(47,+.1000)$. Massive cancellation costs three shifts but no error.

Multiplication and division have a simpler story, because their fractions always lie in a known interval.

**Theorem C4.4.2.1.9 (shifts in multiplication and division, TAOCP eq. 4.2.1(9)).** Let $u$ and $v$ be normalized and nonzero. The product fraction $f_uf_v$ satisfies $1/b^2\le|f_uf_v|<1$. The quotient fraction $(b^{-1}f_u)/f_v$ satisfies $1/b^2<|(b^{-1}f_u)/f_v|<1$. So normalizing a product needs at most one shift to the left, and normalizing a quotient needs at most one shift to the left and no shift to the right.

Node: 4.2.1-thm-mul-shift · Lean: not yet stated

*Proof.* Product: $|f_u|,|f_v|\in[1/b,1)$ so the product is in $[1/b^2,1)$. Quotient: $|f_u|/|f_v|$ is greater than $(1/b)/1$ and less than $1/(1/b)=b$. So after the division by $b$ the value is greater than $1/b^2$ and less than $1$. $\square$

The exponent rules go with these formulas: $e_w=e_u+e_v-q$ for the product, and $e_w=e_u-e_v+q+1$ for the quotient, where the extra $+1$ is the exponent of the scaling by $b^{-1}$. A rounding overflow cannot happen in a quotient (Exercise 4.2.1-12), but it can happen in a product, even though the largest product $(1-b^{-p})^2=1-2b^{-p}+b^{-2p}$ is more than half a unit below $1$. The danger is a product in $[1/b^2,1/b)$: its shift to the left brings a digit of the long product into the last place, and the rounding of the shifted fraction can carry into the first place. Exercise 4.2.1-11 asks for an example.

### Algorithms and programs

The three algorithms form a chain. Normalization is the common last step, so it comes first.

**Algorithm C4.4.2.1.10 (normalization of a raw exponent and a raw fraction, TAOCP Algorithm 4.2.1N, as pseudocode).** Input: an integer $e$ and a real fraction $f$ with $|f|<b$, in a floating point format $(b,p)$. Output: the normalized pair $(e',f')$ that is the rounded value of $f\,b^{e}$, or a signal of overflow or underflow.

Node: Algorithm 4.2.1N · Lean: not yet stated

Bring the leading digit of $f$ to the first place after the point, which scales $f$ and moves $e$ the other way. Round to $p$ digits. If the rounding carried into a new leading digit, scale once more. Only then test the exponent.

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

Take $b=10$, $p=4$, and four raw pairs, one for each way the algorithm can go. (1) $e=52$, $f=0.0004567891$: three shifts to the left give $a=.4567891$, $e=49$, and the rounding gives $.4568$, so the result is $(49,+.4568)$. (2) $e=52$, $f=3.77777$: $a\ge1$, so $a=.377777$, $e=53$, and the rounding gives $.3778$. (3) $e=52$, $f=0.99996$: $a=.99996$ is neither below $1/b$ nor at least $1$, and the rounding gives $1.0000$, a rounding overflow, so $a=.1000$ and $e=53$. (4) $e=52$, $f=-0.00001234$: four shifts to the left give $e=48$ and the exact $-.1234$.

The invariant is that $s\,a\,b^{e}$ equals $f\,b^{e_0}$ up to the rounding already done, since each shift changes $a$ by a factor $b^{\pm1}$ and $e$ by $\mp1$. When the left loop ends, $1/b\le a<1$. A fraction overflow with $|f|<b$ gives $1/b\le a<1$ after one shift to the right. The rounding then gives $a'$ in $[1/b,1]$, since $1/b$ is a multiple of $b^{-p}$ and the rounding does not decrease below it. If $a'=1$ then the new $a$ is $1/b$ exactly, and the second rounding is exact, so the loop runs at most twice.

The cost is one shift per leading zero digit of $f$. By the theorems above, the raw fraction of a sum of numbers of the same sign needs no shift to the left, that of a product or a quotient at most one, and that of a sum of numbers of opposite signs at most $p$. A rounding overflow adds one shift to the right. Exercise 4.2.1-10 asks for one in a sum, and Exercise 4.2.1-12 proves that a quotient has none.

With normalization in hand, addition reduces to alignment.

**Algorithm C4.4.2.1.11 (floating point addition of two normalized numbers, TAOCP Algorithm 4.2.1A and eq. 4.2.1(6), as pseudocode).** Input: normalized numbers $u=(e_u,f_u)$ and $v=(e_v,f_v)$ in the format $(b,q,p)$. Output: the normalized number $w=u\oplus v$. For $u\ominus v$ replace $f_v$ by $-f_v$.

Node: Algorithm 4.2.1A · Lean: not yet stated

Make the larger exponent the working exponent and shift the other fraction to the right by the difference. Add the fractions with all the digits that the shift creates, and normalize once.

```text
if e_u < e_v: swap (e_u, f_u) with (e_v, f_v)
d <- e_u - e_v
if d >= p + 2:
    f_w <- f_u                       # v is too small to matter
else:
    f_w <- f_u + f_v / b^d           # all digits kept: up to 2p+1 after the point
return normalize(e_u, f_w)
```

Take base $10$, $p=4$. (1) $(50,+.1234)\oplus(48,+.5678)$: $d=2$, $f_v/100=.005678$, the sum is $.129078$ and the normalization rounds it to $.1291$, giving $(50,+.1291)$. (2) $(50,+.1000)\oplus(49,-.9990)$: $d=1$, $f_v/10=-.09990$, the sum $.00010$ is shifted left three places and the pair is $(47,+.1000)$, exact. (3) $(60,+.3000)\oplus(50,+.5000)$: $d=10\ge p+2=6$, so $f_w=f_u$ and the result is $(60,+.3000)$. (4) $(50,+.1234)\oplus(46,+.5000)$: $d=4$, the sum is $.12345$, a tie, and the rule picks the even last digit: $(50,+.1234)$. (5) $(50,+.1235)\oplus(46,+.5000)$: the sum $.12355$ is a tie and the last digit is made even: $(50,+.1236)$. The last two runs show that the tie rule decides the result in both directions.

The aim is that the result is the exact sum $u+v$ rounded once. For $d\le p+1$ the shifted $f_vb^{-d}$ has at most $p+d\le2p+1$ digits, so the sum in the algorithm is exact and the call of normalization rounds it once. For $d\ge p+2$ let $t=|f_v|b^{-d}<b^{-p-2}$, and the claim is that $v$ is then too small to move the rounded result. If $u$ and $v$ have the same sign then $f_u<f_u+t<\min(1,f_u+b^{-p}/2)$ and the nearest multiple of $b^{-p}$ is $f_u$ with no tie. If the signs differ and $f_u-t\ge1/b$ the same holds from below. If $f_u=1/b$ and the exact sum falls below $1/b$, the grid of normalized numbers there has the spacing $b^{-p-1}$, and $t<b^{-p-2}\le b^{-p-1}/2$, so again $f_u$ is the nearest. So $f_w=f_u$ is the rounded sum in all cases. Running the algorithm on every pair of normalized numbers, of both signs, in the formats $(b,p,\text{exponent range})=(2,3,0..6)$, $(2,4,0..6)$, $(3,2,0..5)$, $(4,2,0..5)$ and $(10,2,0..3)$ and comparing with the exact sum rounded once, the two agree on all $3136+12544+5184+20736+518400$ pairs.

The cost is one comparison and one subtraction for the alignment, a shift of $d\le p+1$ places, one addition of $2p+1$ digits, and the cost of the normalization. When the accumulator is shorter than $2p+1$ digits a shorter sum is possible with care, and Exercise 4.2.1-5 asks for the proof. Exercises 4.2.1-4 and 4.2.1-8 ask for more runs, and Exercise 4.2.1-13 for the variant with directed rounding of interval arithmetic.

Multiplication and division share one algorithm, since each is only a rule for the exponent and a rule for the fraction.

**Algorithm C4.4.2.1.12 (floating point multiplication and division of normalized numbers, TAOCP Algorithm 4.2.1M and eq. 4.2.1(9), as pseudocode).** Input: normalized $u$ and $v$, and $v\ne0$ for a division. Output: the normalized $w=u\otimes v$ or $w=u\oslash v$.

Node: Algorithm 4.2.1M · Lean: not yet stated

Multiply the fractions and add the exponents, or divide the fractions and subtract the exponents. In both cases correct the exponent for the excess $q$ and normalize.

```text
if multiplication:
    e_w <- e_u + e_v - q;     f_w <- f_u * f_v
else:                                  # division, v nonzero
    e_w <- e_u - e_v + q + 1; f_w <- (f_u / b) / f_v
return normalize(e_w, f_w)
```

Take base $10$, $q=50$, $p=4$. (1) $(52,+.2500)\otimes(53,+.3000)$: $e_w=52+53-50=55$, $f_w=.075$. One shift to the left gives $.7500$ and $e=54$, so the result is $(54,+.7500)$ and the value is $0.75\cdot10^{4}=7500=25\cdot300$. (2) $(50,+.1000)\oslash(50,+.9999)$: $e_w=50-50+50+1=51$, $f_w=.01/.9999=.0100010001\ldots$, one shift to the left gives $.100010001\ldots$ and $e=50$, and the rounding gives $(50,+.1000)$. (3) A raw exponent can look out of range and be in range: $(99,+.1000)\otimes(51,+.1000)$ has $e_w=99+51-50=100$ and $f_w=.01$, and the shift to the left gives $(99,+.1000)$, which is in range for $E=99$.

The values of the pairs are $f_ub^{e_u-q}\cdot f_vb^{e_v-q}=f_uf_v\,b^{(e_u+e_v-q)-q}$ and $f_ub^{e_u-q}/(f_vb^{e_v-q})=(f_u/f_v)b^{e_u-e_v}=(b^{-1}f_u/f_v)\,b^{(e_u-e_v+q+1)-q}$. By the theorem on the shifts the fraction is in $[1/b^2,1)$, so normalization is correct. The cost is one multiplication or division of $p$-digit fractions, one addition of exponents, at most one shift and the rounding; the product of two $p$-digit fractions has $2p$ digits. Exercises 4.2.1-11 and 4.2.1-12 treat the rounding overflow, and Exercise 4.2.1-16 a complex division that avoids a needless overflow.

**Example C4.4.2.1.13 (a hand run in base 10 with four digits).** The five runs of the addition and the three runs of the multiplication and the division above all use $b=10$, $q=50$, $p=4$. Together they cover a sum with a tie in each direction, a sum with cancellation, a sum with a negligible operand, a product that needs a shift, a quotient and a raw exponent that moves into range.

Node: 4.2.1-ex-hand-add · Lean: not yet stated

The two MIX subroutines put these algorithms on a machine with a word of five bytes, and their cost is what a programmer pays for the accuracy.

**Program C4.4.2.1.14 (addition, subtraction and normalization in MIX, TAOCP Program 4.2.1A).** One subroutine with the entries FADD, FSUB and NORM codes the addition and the normalization. No listing is given here. The numbers have the one-word format of TAOCP eq. 4.2.1(4). The operand $u$ is in the cell ACC and $v$ in rA, the overflow toggle is off on entry, and the byte size $b$ is a multiple of $4$. The result goes to rA and to ACC, so a chain of floating operations reads like a chain of fixed point ones (TAOCP eq. 4.2.1(7) and (8)). NORM expects the raw exponent in rI2 and the raw fraction in the register pair rAX.

Node: Program 4.2.1A · Lean: not yet stated

Four points shape the code. The unpacking, the ordering of the exponents and the choice of the result exponent take one comparison of the exponent bytes and two branches that mirror each other. The sum needs $2p+1=9$ places but rA holds $5$ bytes, so the pair rAX carries the shifted fraction, and a long stretch of code repairs the low part when the signs differ; dropping a little accuracy would halve the routine, and Section 4.2.2 shows why that is a bad trade. NORM is shared by the multiplication, the division and the conversion of an integer (TAOCP eq. 4.2.1(10)), which only sets a raw exponent and clears rX before the jump to NORM. A tie is recognized by a last byte of exactly $b/2$ with rX zero, and the test of the last kept byte for oddness uses the instruction JXO of Section 4.5.2.

Take $b=100$ and $q=50$. Let ACC hold $u=+\,51\,12\,00\,00\,00$, the value $12$, and rA hold $v=+\,50\,50\,00\,00\,00$, the value $0.5$, and call FADD. The exponent byte of $v$ is the smaller, so FU gets $+\,12\,00\,00\,00\,00$, FV gets $+\,50\,00\,00\,00\,00$, rI2 gets $51$ and rI1 gets $51-50=1$. The shift of rAX one byte to the right gives rA $=00\,50\,00\,00\,00$, the addition of FU gives rA $=12\,50\,00\,00\,00$, and rX is zero, so the program jumps to NORM. The leading byte $12$ is nonzero, the last byte $00$ is below $50$, and the packing gives $+\,51\,12\,50\,00\,00$, the value $0.125\cdot100=12.5$.

The time of FADD depends on the exponent difference, the signs and the number of shifts in NORM; Section 4.2.4 studies the distribution of these data, and Exercise 4.2.1-19 asks for the formula. NORM alone, entered at its first instruction, takes $15u$ when the raw fraction is normalized and the rounding does not round up, $5u$ or $6u$ more when it rounds up, and $7u$ more for each shift to the left. A zero fraction takes $5u$.

**Program C4.4.2.1.15 (multiplication and division in MIX, TAOCP Program 4.2.1M).** The subroutines FMUL and FDIV take $u$ from ACC and $v$ from rA as above, use the cells TEMP, FU and FV, and end with a jump to NORM. No listing is given here.

Node: Program 4.2.1M · Lean: not yet stated

FMUL stores each fraction as four bytes followed by a zero byte and multiplies the two as integers, so the ten-byte product in rAX holds the whole raw fraction $f_uf_v$ with the radix point at its left. FDIV compares $|f_u|$ with $|f_v|$ first. If $|f_u|<|f_v|$ it divides directly and uses the exponent $e_u-e_v+q$, one less than in the formula above; otherwise it shifts $f_u$ one byte to the right and uses $e_u-e_v+q+1$. Either way the quotient in rA is normalized, so the rounding sees five significant bytes, and rX holds the remainder, which must not be cleared. A zero or unnormalized divisor makes the DIV instruction overflow, and FDIV then halts.

Take $b=100$ and $q=50$. Let ACC hold $u=+\,51\,25\,00\,00\,00$, the value $25$, and rA hold $v=+\,52\,30\,00\,00\,00$, the value $3000$, and call FMUL. Then rI2 gets $51+52-50=53$, FU gets $+\,25\,00\,00\,00\,00$, and the shift of rA one byte to the left gives rA $=+\,30\,00\,00\,00\,00$. MUL forms the integer $30\cdot100^4\cdot25\cdot100^4=750\cdot100^8=7\cdot100^9+50\cdot100^8$, so rA $=07\,50\,00\,00\,00$ and rX $=0$. NORM finds the leading byte $07$ nonzero, does not round up, and packs $+\,53\,07\,50\,00\,00$, the value $0.075\cdot100^3=75000=25\cdot3000$.

FMUL takes $27u$ up to the jump to NORM. FDIV takes $33u$ when $|f_u|<|f_v|$ and $36u$ otherwise. With NORM in its common case of $15u$, a product costs $42u$ and a quotient $48u$ or $51u$. A product can add $7u$ for its one shift to the left and $5u$ or $6u$ for a round-up, and a quotient never shifts in NORM. The built-in FMUL and FDIV of the floating point attachment of MIX take $9u$ and $11u$.

Most errors in floating point routines are not wrong formulas but small lapses in the order of the steps. Seven of them recur, and each has a reason.

*The sign gets lost.* A shift that passes the sign, or a zero result with the wrong sign, can reverse a result. Exercise 4.2.1-6 asks for the sign of a zero sum in MIX.

*The exponent is tested on the raw value.* The raw exponent is only a guess until the normalization has shifted and rounded. The product $(99,+.1000)\otimes(51,+.1000)$ in the run above has the raw exponent $100$ and the exponent $99$ after one shift, so a test before the normalization signals a false overflow. A test before the rounding also misses a true one: with $E=99$ the raw pair $(99,+.99996)$ passes, but its rounding overflow makes it $(100,+.1000)$.

*An underflow becomes zero with no signal.* Setting an underflowed result to zero loses all its significant digits, and later steps cannot tell. With $b=10$, $q=50$, $p=4$ and $E=99$, take $u=v=(10,+.1000)$ and $w=(99,+.1000)$. The product $u\otimes v$ has the exponent $-31$ after the shift, so $(u\otimes v)\otimes w$ becomes $0$. But $v\otimes w=(58,+.1000)$ and $u\otimes(v\otimes w)=(17,+.1000)$, the true value $10^{-34}$. Exercise 4.2.1-9 builds a worse case: the two quotients of TAOCP eq. 4.2.1(11), which are equal in exact arithmetic, come out far apart.

*Digits other than zero are shifted in.* A shift to the left must bring zeros in at the right, so the register for the low part must be cleared before the shift of an integer.

*A rounding overflow is ignored.* A fraction such as $.99996$ rounds to $1$ with $p=4$, and the pair must be scaled once more, as the third raw pair of the run of the normalization shows. One argument for keeping $.9999$ instead says that the interval of values that $.9999$ stands for lies inside the interval for $1.000$, but the argument does not fit the view of floating point arithmetic that Section 4.2.2 takes.

*The value is rounded twice.* A first rounding at the wrong place followed by a second rounding at the right place can give a different result from one rounding. In base $10$ with $p=4$ the exact sum $.123451$ rounds to $.1235$, but a first rounding to five digits gives $.12345$, a tie, and the second rounding gives $.1234$. So the alignment shift of the addition must keep its digits until the sum is formed, or keep only the few that Exercise 4.2.1-5 allows.

*Too few digits in the middle.* The accuracy bounds of Section 4.2.2 hold for correctly rounded results, so every routine should return one, with no exceptions for rare cases.

### The exercises

Exercises 4.2.1-1 to 4.2.1-3, rated 10 to 12, are quick drills to do first. Exercises 4.2.1-4 and 4.2.1-8 add more runs of the addition algorithm, and Exercise 4.2.1-5, on the length of the accumulator, is the best test of the proof that one rounding of the exact sum is enough. Exercises 4.2.1-10 to 4.2.1-12 take up the rounding overflow in sums, products and quotients, which is the finest point of the shift theorems. Exercises 4.2.1-14, 4.2.1-15 and 4.2.1-19 refer to the MIX subroutines and need their listings in the book.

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
| 4.2.1-17 | 40 |  | informal | not yet stated | X2, Exercise 4.2.1-17 |
| 4.2.1-18 | 25 |  | K5 | not yet stated | X2, Exercise 4.2.1-18 |
| 4.2.1-19 | 24 |  | K7 | not yet stated | X2, Exercise 4.2.1-19 |

### Lean

Nothing in this section has a Lean statement, and no floating point number is defined in the Lean project. The results above rest on the proofs and on the exact enumeration of small formats, not on a proof assistant, so a reader who wants machine-checked floating point must look elsewhere.

### Notes and history

Most computers for science have floating point in the hardware, and MIX has an optional attachment with the operations FADD, FSUB, FMUL, FDIV, FLOT, FCMP and FIX. Two tricks with an addition are worth knowing, and TAOCP eq. 4.2.1(12) and (13) code them in MIX. The first rounds a number to an integer by adding a constant that has the unit of the last place at the integer position. In base $10$ with $p=8$ and $q=50$, add the constant $10^7=(58,+.10000000)$ and subtract it again. Then $37.62$ becomes $10000038$ and then $38$; $37.5$ gives $10000038$ by the rule of the tie and so $38$ again; $38.5$ also gives $38$; and $0.4$ gives $0$. The method holds for $0\le x<9\cdot10^7$ and it follows the tie rule of the format. The second trick converts an integer to floating point by shifting it and adding zero, which forces the normalization.

Node: 4.2.1-note-hardware · Lean: not yet stated

The book traces floating point to the Babylonian radix $60$ arithmetic with an understood exponent, to Torres y Quevedo in 1914, Zuse in 1936 and Stibitz in 1939 for the machines, and to the first published routines of Wilkes, Wheeler and Gill in 1951. Manufacturers adopted the ANSI and IEEE standard 754 in the late 1980s. The book notes that "gradual underflow", in which the fraction may stay unnormalized at the smallest exponent, is outside the simple error formulas of Section 4.2.2.

Node: 4.2.1-note-history · Lean: not yet stated
