---
title: Radix, complements, negative and complex bases, balanced ternary and mixed radix
follows: "4.1"
nodes: [4.1-(1), 4.1-(2), 4.1-(3), 4.1-thm-tens-shift, 4.1-(4), 4.1-def-binary-complements, 4.1-(5), 4.1-thm-digits, 4.1-def-negative-base, 4.1-(6), 4.1-def-quater-imaginary, 4.1-thm-quater-split, 4.1-ex-quater-product, 4.1-def-twindragon, 4.1-thm-twindragon-cover, 4.1-def-balanced-ternary, 4.1-(8), 4.1-thm-balanced-properties, 4.1-(9), 4.1-ex-mixed-units, 4.1-(10), 4.1-alg-digits, 4.1-alg-quater-digits, 4.1-alg-twindragon-digits, 4.1-alg-balanced-add, 4.1-ex-balanced-product, 4.1-alg-mixed-digits]
sources: [Knu97]
reads_with: []
requires: [P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Radix, complements, negative and complex bases, balanced ternary and mixed radix

### Overview

A number system is a rule that turns a string of digits into a number. Section 4.1 of TAOCP is about the rule of positional notation and about the choices inside it: which radix, which digits, how to write a negative number, and what changes when the radix is negative, complex or not fixed. The first half of the section is the notation that every machine uses: radix $b$, the digits $0,\ldots,b-1$, and the three ways to hold a sign in a word. The second half shows that these choices are not forced. The radix $-2$ needs no sign. The radix $2i$ writes every complex number with the digits $0$ to $3$. The radix $i-1$ writes every Gaussian integer with the digits $0$ and $1$. Balanced ternary uses the digits $-1$, $0$, $1$ and makes the sign and the rounding of a number easy to read.

This chapter proves that each of these systems represents every number of its kind in exactly one way (or in a stated finite number of ways), and it gives the conversion and the addition as algorithms. Each algorithm has an invariant, a run on a small input and a cost. Every number printed in a table or in an example is computed by a program in python3 with exact integer arithmetic. The history paragraphs of the section are not repeated here. Exercise 4.1-1 to Exercise 4.1-34 belong to this section, and the table of the exercises says what each one asks.

### The ideas

**A string of digits is a polynomial evaluated at the radix.** The string $a_m\ldots a_0$ stands for $\sum a_kb^k$. Everything in the section is a question about this polynomial: for which $b$ and which digit sets does every number have a string, and is the string unique.

**The last digit decides everything.** In the radix $b$, the last digit $a_0$ is the only digit that is not a multiple of $b$ in the sum. So $a_0\equiv n \pmod{|b|}$, and after the digit is removed the rest of the string is a string for $(n-a_0)/b$. All the conversion algorithms below are this one remark, repeated.

**A complement notation is arithmetic modulo a power of the radix.** In a word of $p$ digits, ten's complement works modulo $10^p$ and nines' complement works modulo $10^p-1$. The negative of $x$ is the word that, added to $x$, gives $0$ modulo the same number. Then the same adder serves for both signs.

**A negative or complex radix hides the sign inside the digits.** The sign of $(-2)^k$ alternates, so a string of binary digits reaches negative numbers. The radix $2i$ has $(2i)^2=-4$, so the even places form a number in the radix $-4$ and the odd places form another one: the real and the imaginary parts are separate.

**Balanced digits are symmetric.** With the digits $-1,0,1$ in radix $3$ the largest value below the position $m$ is less than $3^m/2$. So the leading nonzero digit decides the sign and the first position of difference decides the order.

**A mixed radix changes the radix at each place.** Division by the radix of the place gives the digit and the quotient. This is how a number of milliseconds becomes weeks, days, hours, minutes, seconds and milliseconds.

### Definitions, results and proofs

**Definition C4.4.1.1 (positional notation, TAOCP eq. 4.1(1)).** Let $b$ be a number, called the radix, and let the digits $a_k$ be numbers taken from a set of digits. The string $(\ldots a_2a_1a_0.a_{-1}a_{-2}\ldots)_b$ stands for the number $\cdots+a_2b^2+a_1b+a_0+a_{-1}b^{-1}+a_{-2}b^{-2}+\cdots$. The dot is the radix point. The digit $a_k$ with large $k$ is more significant than the digit with small $k$, so $a_0$ at the left of the point is the least significant of the integer digits.

Node: 4.1-(1) · Lean: not yet stated

*Explanation.* The usual systems take $b$ an integer greater than $1$ and the digits $0\le a_k<b$. The systems of the sections below take $b$ negative, complex, or not constant. The digits need not be the integers $0,\ldots,b-1$ either.

*Example.* $(101.011)_2=4+1+\tfrac14+\tfrac18=5\tfrac38=5.375$, and $(2F.8)_{16}=2\cdot16+15+\tfrac8{16}=47.5$. In the second string the letter F is the digit fifteen.

**Definition C4.4.1.2 (signed magnitude, TAOCP eq. 4.1(2)).** A word of $p$ digits and a sign holds the number $\pm(a_{p-1}\ldots a_0)_b$. The sign and the magnitude are separate.

Node: 4.1-(2) · Lean: not yet stated

*Explanation.* This is the form that people write. It has two zeros, $+0$ and $-0$, and a program that compares or tests for zero must handle both. Shifting the digits to the right divides the magnitude by $b$ and drops the remainder, so $-47$ shifted right by one place is $-4$ in decimal: it rounds toward zero.

*Example.* With $p=6$ digits, $-4821$ is the sign "$-$" and the digits $004821$.

**Definition C4.4.1.3 (ten's complement, TAOCP eq. 4.1(3)).** A word of $p$ decimal digits with no sign holds an integer $x$ with $-10^p/2\le x<10^p/2$ as the digit string of $x \bmod 10^p$. A word with leading digit $5,\ldots,9$ is read as negative.

Node: 4.1-(3) · Lean: not yet stated

*Explanation.* Calculation is done modulo $10^p$, so the same adder adds and subtracts, and there is only one zero. The cost is the asymmetry of the range: the word $500\ldots0$ stands for $-5\cdot10^{p-1}$, and the negative of this number, $+5\cdot10^{p-1}$, has no word. So changing $x$ to $-x$ can overflow.

*Example.* For $p=6$ the number $-4821$ is the word $10^6-4821=995179$. Adding $7000$ gives $995179+007000=1002179$, and the carry out of the left end is dropped, so the word is $002179=+2179$. This is $7000-4821$.

**Theorem C4.4.1.4 (a shift to the right in ten's complement).** In ten's complement with $p$ digits, shifting the word of $x$ one place to the right, and putting the digit $0$ at the left if $x\ge0$ and the digit $9$ if $x<0$, gives the word of $\lfloor x/10\rfloor$.

Node: 4.1-thm-tens-shift · Lean: not yet stated

*Proof.* If $x\ge0$ the word is $x$ itself, and the shift gives $\lfloor x/10\rfloor$. If $x<0$ the word is $W=10^p+x$. The shift drops the last digit and puts $9$ at the left, so the result is $\lfloor W/10\rfloor+9\cdot10^{p-1}$. Now $\lfloor(10^p+x)/10\rfloor=10^{p-1}+\lfloor x/10\rfloor$, because $10^p/10$ is an integer. The result is $10^p+\lfloor x/10\rfloor$, and this is the word of $\lfloor x/10\rfloor$. $\square$

*Example.* $x=-45$ gives the word $999955$. The shift gives $999995$, which is the word of $-5=\lfloor-4.5\rfloor$. The shift rounds toward $-\infty$, not toward $0$.

**Definition C4.4.1.5 (nines' complement, TAOCP eq. 4.1(4)).** A word of $p$ decimal digits holds an integer $x$ with $-(10^p-1)/2\le x\le(10^p-1)/2$ as the digit string of $x$ if $x\ge0$ and of $10^p-1+x$ if $x<0$. Each digit of the word of $-x$ is $9$ minus the digit of $x$. Calculation is done modulo $10^p-1$: a carry out of the left end is added at the right end.

Node: 4.1-(4) · Lean: not yet stated

*Explanation.* The word of a negative number in nines' complement is one less than its word in ten's complement (Exercise 4.1-5 asks why). There are two zeros, $00\ldots0$ and $99\ldots9$. The end-around carry is the rule of the arithmetic modulo $w-1$ with $w=10^p$: a sum $s$ with $w\le s<2w$ has the word $s-w+1$, because $s-(w-1)=s-w+1$.

*Example.* With $p=6$: $-4821$ is $995178$. Adding $007000$ gives $1002178$, the carry $1$ moves to the right end and the word is $002179$, again $+2179$. The sum $-4821+4821$ gives $995178+004821=999999$, which is the second zero.

**Definition C4.4.1.6 (binary complement notations).** In a word of $n$ bits, two's complement arithmetic is modulo $2^n$ and ones' complement arithmetic is modulo $2^n-1$. The word of $-x$ is $2^n-x$ in two's complement, and $2^n-1-x$ in ones' complement, the word of $x$ with every bit flipped. In radix $3$ the twos' complement notation complements with respect to the word $(22\ldots2)_3=3^n-1$ of $n$ digits: the word of $-x$ is $3^n-1-x$, each trit $t$ replaced by $2-t$, and the arithmetic is modulo $3^n-1$.

Node: 4.1-def-binary-complements · Lean: not yet stated

*Explanation.* These are the radix $2$ cases of the two notations above. In both a machine that adds two words needs no sign test. The place of the apostrophe tells the modulus: "two's" complements with respect to one power of $2$, "ones'" with respect to a row of ones, and "twos'" with respect to a row of twos.

*Example.* With $n=8$ bits, $-37$ is $256-37=219=(11011011)_2$ in two's complement, and $255-37=218=(11011010)_2$ in ones' complement. With $n=4$ trits, the twos' complement word of $5=(0012)_3$ is $(2210)_3=80-5=75$.

**Theorem C4.4.1.7 (grouping of digits, TAOCP eq. 4.1(5)).** Let $b\ge2$ and $k\ge1$ be integers. For the string $(\ldots a_2a_1a_0.a_{-1}a_{-2}\ldots)_b$, put $A_j=(a_{kj+k-1}\ldots a_{kj+1}a_{kj})_b$ for each integer $j$. Then the string has the value of $(\ldots A_2A_1A_0.A_{-1}A_{-2}\ldots)_{b^k}$.

Node: 4.1-(5) · Lean: not yet stated

*Proof.* The value $\sum_ia_ib^i$ is split by the block of $i$: put $i=kj+r$ with $0\le r<k$. The sum becomes $\sum_j\bigl(\sum_{r=0}^{k-1}a_{kj+r}b^r\bigr)(b^k)^j=\sum_jA_j(b^k)^j$, and $A_j$ is the value of a string of $k$ digits, so $0\le A_j<b^k$ when $0\le a_i<b$. $\square$

*Example.* $(3A7)_{16}=935$, and in binary this is $0011\,1010\,0111$. The same bits grouped by two from the right are $11\,10\,10\,01\,11$, which is $(32213)_4=3\cdot256+2\cdot64+2\cdot16+1\cdot4+3=935$. The point is that no multiplication is needed to go from radix $2$ to radix $16$ or $4$: the groups are copied.

**Theorem C4.4.1.8 (the digits of an integer, with a positive or a negative radix).** Let $b$ be an integer with $|b|\ge2$. If $b\le-2$, every integer $n$ has exactly one string $a_m\ldots a_0$ with $0\le a_k<|b|$ and $a_m\ne0$ (the empty string for $n=0$) such that $n=\sum a_kb^k$. If $b\ge2$, every integer $n\ge0$ has exactly one such string, and no negative integer has one.

Node: 4.1-thm-digits · Lean: not yet stated

*Proof plan.* The existence comes from the algorithm of the next part, so the proof shows that the algorithm ends. The uniqueness comes from the last digit.

*Proof.* Put $a=n\bmod|b|$ with $0\le a<|b|$ and $q=(n-a)/b$, an integer. Then $n=qb+a$, and a string of $n$ is the string of $q$ followed by $a$. For the ending, let $|n|\ge2$. Then $|q|\le(|n|+|b|-1)/|b|$, and this is less than $|n|$ because $|n|(|b|-1)>|b|-1$. So $|q|<|n|$ whenever $|n|\ge2$. If $n=1$ then $a=1$ and $q=0$. If $n=-1$ and $b<0$ then $a=|b|-1$ and $q=1$, and one more step gives $0$. If $b>0$ and $n\ge0$ then $q=\lfloor n/b\rfloor\ge0$, so no negative number appears. So the process reaches $0$, and the digits found are the string. Its leading digit is nonzero, because the last quotient before $0$ is a nonzero number less than $|b|$, so it is the digit itself.

For the uniqueness, take two strings with the same value $n$, and pad the shorter one with zeros on the left. Every power $b^k$ with $k\ge1$ is a multiple of $|b|$, so $n\equiv a_0\pmod{|b|}$ for each string. As $0\le a_0<|b|$ the last digit is $n\bmod|b|$ and is the same in both. The strings without the last digit have the value $(n-a_0)/b$ and are shorter by one digit, so they are equal by induction on the length. If $b\ge2$ and $n<0$, every term of the sum is $\ge0$, so no string exists. $\square$

*Example.* In the radix $-2$, the $8$-digit strings are $256$ strings. A program evaluates them all: the values are $256$ distinct integers, from $-170$ to $85$. As the interval $-170\le n\le85$ holds exactly $256$ integers, each integer of it has exactly one $8$-digit string.

**Definition C4.4.1.9 (a negative radix).** The system of radix $-10$, the negadecimal system, writes the integers with the digits $0$ to $9$ and the weights $\ldots,-1000,100,-10,1$. The radix $-2$ is the negabinary system.

Node: 4.1-def-negative-base · Lean: not yet stated

*Explanation.* By the theorem every integer, positive, zero or negative, has a unique string without a sign. The digit $a_0$ is even or odd as $n$ is, as in radix $2$ or $10$. The sign of $n$ is not read from the leading digit, but from the parity of the length of the string: in radix $-2$ the string of length $m$ has the leading weight $(-2)^{m-1}$, and the lower places cannot outweigh it. So a string of odd length stands for a positive number and a string of even length for a negative number, and the strings of a given length fill an interval that is not centered at $0$.

**Example C4.4.1.10 (a number and its negative in the radix $-10$, compare TAOCP eq. 4.1(6) and (7)).** $2024=(18184)_{-10}$, since $10000-8000+100-80+4=2024$. And $-2024=(2036)_{-10}$, since $-2000+0-30+6=-2024$.

Node: 4.1-(6) · Lean: not yet stated

The two strings have different lengths and no digit in common place by place: the negative of $n$ has no simple digit rule, unlike in the radix $10$. The book makes the same point with a ten-digit number in its eq. (6) and (7). In radix $-2$, $37=(1100101)_{-2}$ since $64-32+4+1=37$, and $-37=(101111)_{-2}$ since $-32-8+4-2+1=-37$.

**Definition C4.4.1.11 (the quater-imaginary system, radix $2i$).** The string $(\ldots d_2d_1d_0.d_{-1}d_{-2}\ldots)_{2i}$ with the digits $d_k\in\{0,1,2,3\}$ stands for $\sum d_k(2i)^k$.

Node: 4.1-def-quater-imaginary · Lean: not yet stated

*Explanation.* The powers of $2i$ are $1,\ 2i,\ -4,\ -8i,\ 16,\ \ldots$: the even powers are the real numbers $(-4)^j$, and the odd powers are $2i$ times them. So a string with the digits $0$ to $3$ reaches the real part with the digits at the even places and the imaginary part with the digits at the odd places.

*Example.* $(13)_{2i}=1\cdot2i+3=3+2i$, and $(21)_{2i}=2\cdot2i+1=1+4i$.

**Theorem C4.4.1.12 (the real and the imaginary part of a quater-imaginary number).** For every string, $\sum_kd_k(2i)^k=A+2i\,B$, where $A=\sum_jd_{2j}(-4)^j$ and $B=\sum_jd_{2j+1}(-4)^j$. So $A$ is the value of the digits at the even places and $B$ is the value of the digits at the odd places, both read in the radix $-4$. A Gaussian integer $a+bi$ with $b$ even has a finite string of this form, with $A=a$ and $B=b/2$. A Gaussian integer with $b$ odd has a finite string with one digit $2$ at the place $-1$, and the rest of the string made with $A=a$ and $B=(b+1)/2$.

Node: 4.1-thm-quater-split · Lean: not yet stated

*Proof.* For $k=2j$ the power is $(2i)^{2j}=(-4)^j$. For $k=2j+1$ it is $2i\,(-4)^j$. Summing over $k$ gives the first statement. If $b$ is even, take for the digits at the even places the radix $-4$ string of $a$ and for those at the odd places the radix $-4$ string of $b/2$. These exist by the theorem on the digits, with the digit set $0$ to $3$. If $b$ is odd, the digit $2$ at the place $-1$ contributes $2/(2i)=-i$, so the rest of the string must give $a+(b+1)i$, and $b+1$ is even. $\square$

*Explanation of the carries.* Since $(2i)^{k+2}=-4(2i)^k$, a digit $d\ge4$ at the place $k$ equals $d-4$ at the place $k$ plus $-1$ at the place $k+2$. A digit $d<0$ equals $d+4$ at the place $k$ plus $+1$ at the place $k+2$. So the carry goes two places to the left, and it is $-1$ after a digit that is too large, and $+1$ after a digit that is too small.

**Example C4.4.1.13 (a product in the radix $2i$).** The product of $(13)_{2i}$ and $(21)_{2i}$, that is of $3+2i$ and $1+4i$. The column sums of the digit products, from the right, are $3$ at the place $0$, $3\cdot2+1\cdot1=7$ at the place $1$, and $1\cdot2=2$ at the place $2$. The digit $7$ at the place $1$ is replaced by $3$ and a carry $-1$ goes to the place $3$. The digit $-1$ there is replaced by $3$ and a carry $+1$ goes to the place $5$. The result is $(103233)_{2i}$. The digits at the places $5,4,3,2,1,0$ are $1,0,3,2,3,3$, so the value is $32i+0+3(-8i)+2(-4)+3(2i)+3=-5+14i$. This agrees with $(3+2i)(1+4i)=3+12i+2i-8=-5+14i$.

Node: 4.1-ex-quater-product · Lean: not yet stated

**Definition C4.4.1.14 (the radix $i-1$ and the twindragon, TAOCP Fig. 1).** The string $(\ldots a_2a_1a_0.a_{-1}a_{-2}\ldots)_{i-1}$ with the digits $a_k\in\{0,1\}$ stands for $\sum a_k(i-1)^k$. The set $S$ is the set of the numbers $\sum_{k\ge1}a_k(i-1)^{-k}$ for all infinite sequences of $0$s and $1$s.

Node: 4.1-def-twindragon · Lean: not yet stated

*Explanation.* The first powers are $1,\ i-1,\ -2i,\ 2i+2,\ -4,\ \ldots$. The number $i-1$ has absolute value $\sqrt2$, so each place has the weight $\sqrt2$ times smaller than the one to the left, and the set $S$ of the numbers with the integer part $0$ is a bounded set of the plane. It has a fractal outline, and the book calls it the twindragon.

*Example.* $(11)_{i-1}=i-1+1=i$, and $(111011010)_{i-1}=5+3i$, a value that the algorithm of the next part finds.

**Theorem C4.4.1.15 (the structure of $S$ and the finite strings).** (a) $(i-1)S=S\cup(S+1)$. (b) Every Gaussian integer $a+bi$ has a finite string of $0$s and $1$s in the radix $i-1$.

Node: 4.1-thm-twindragon-cover · Lean: not yet stated

*Proof of (a).* A point of $(i-1)S$ is $(i-1)\sum_{k\ge1}a_k(i-1)^{-k}=a_1+\sum_{k\ge1}a_{k+1}(i-1)^{-k}$. The sum is any point of $S$, and $a_1$ is $0$ or $1$. So the point is in $S$ or in $S+1$, and each point of $S\cup(S+1)$ is reached.

*Proof of (b).* Let $z=a+bi$ be a Gaussian integer. The digit is $d=(a+b)\bmod2$. Then $z-d$ has an even sum of coordinates, and $(z-d)/(i-1)=(z-d)(-1-i)/2$ is again a Gaussian integer: for $z-d=a'+bi$ it is $\frac{-a'+b}2+\frac{-a'-b}2i$. A string of $z$ is the string of $z'=(z-d)/(i-1)$ followed by $d$. Since $|z'|\le(|z|+1)/\sqrt2$, the bound $|z'|<|z|$ holds as soon as $|z|>1+\sqrt2\approx2.414$. So after finitely many steps the number has $a^2+b^2\le5$, and it stays in this set, because $(\sqrt5+1)/\sqrt2<2.29$. A program follows the $21$ Gaussian integers with $a^2+b^2\le5$ and each one reaches $0$, the longest runs being $8$ digits (for $-2-i$ and $-1-2i$). When $z'=0$ the process stops. $\square$

The proof that $S$ covers a whole neighbourhood of $0$, so that every complex number (not only a Gaussian integer) has a string, is Exercise 4.1-18, and this chapter does not prove it.

**Definition C4.4.1.16 (balanced ternary).** The string $(\ldots d_2d_1d_0.d_{-1}\ldots)_3$ with the digits $d_k\in\{-1,0,1\}$ stands for $\sum d_k3^k$. The digit $-1$ is written $\bar1$ or T.

Node: 4.1-def-balanced-ternary · Lean: not yet stated

*Explanation.* Every integer has such a string, and it is found like the ordinary ternary string with the digit $2$ replaced by $-1$ and a carry of $1$ to the next place. The weights are the powers of $3$, and a number of $n$ digits ranges over $-(3^n-1)/2,\ldots,(3^n-1)/2$ without gap.

*Example.* $100=(11\text{T}01)_3=81+27-9+0+1$, and $-37=(\text{TT}0\text{T})_3=-27-9+0-1$. For a fraction, $\tfrac37=(0.110\text{TT}0\,110\text{TT}0\ldots)_3$ with the period $110\text{TT}0$ of six trits. A program checks that the first $14$ trits sum to $2049844/3^{14}=0.428571\ldots$, which differs from $3/7$ by less than $3\cdot10^{-8}$.

**Example C4.4.1.17 (conversion to balanced ternary by a shift, TAOCP eq. 4.1(8)).** Write $x$ in ordinary ternary, add the number $(11\ldots1.11\ldots)_3$ with enough ones, and subtract $1$ from each digit of the sum. For $x=65.25$ with five ones to the left of the point the added number is $121+\tfrac12$, and $65.25+121.5=186.75=(20220.2020\ldots)_3$. Subtracting $1$ from each digit gives $65.25=(1\text{T}11\text{T}.1\text{T}1\text{T}\ldots)_3$.

Node: 4.1-(8) · Lean: not yet stated

*Why it works.* Adding $c=\sum_k3^k$ over the places used, and then lowering each of these digits by $1$, subtracts $c$ again, so the value is $x$. The digits of $x+c$ in ordinary ternary are $0$, $1$ or $2$, so the lowered digits are $-1$, $0$ or $1$. The number of ones must be large enough that $x+c$ has no digit to the left of the last one: here $(11111)_3=121$ and $65+121=186<3^5=243$. *Check.* $81-27+9+3-1=65$, and $(0.1\text{T}1\text{T}\ldots)_3=\sum_{j\ge1}(3^{1-2j}-3^{-2j})=\sum_{j\ge1}2\cdot9^{-j}=\tfrac14$.

**Theorem C4.4.1.18 (properties of balanced ternary).** (a) Replacing each digit by its negative gives the negative of the number. (b) For a finite string, the sign of the number is the sign of its leading nonzero digit, and two numbers are compared by the first place from the left where the strings differ. (c) The nearest integer to a number is the integer part of its string, with the digits to the right of the point removed.

Node: 4.1-thm-balanced-properties · Lean: not yet stated

*Proof.* (a) Each term $d_k3^k$ changes sign. (b) Let $m$ be the place of the leading nonzero digit $d_m$. The terms at the places below $m$ have the sum of absolute values at most $\sum_{k<m}3^k=3^m/2$, so they cannot cancel $d_m3^m$, which has absolute value $3^m$. So the number has the sign of $d_m$. For two strings equal to the left of $m$ and with $d_m<d'_m$, the difference of the numbers is $(d_m-d'_m)3^m$ plus a part that is at most $2\cdot3^m/2=3^m$ in absolute value, and the part is smaller than $3^m$ for finite strings. As $d_m-d'_m\le-1$ the difference is negative. (c) The fraction part is $f=\sum_{k\ge1}d_{-k}3^{-k}$ and $|f|\le\sum_{k\ge1}3^{-k}=\tfrac12$. So the number is within $\tfrac12$ of its integer part, and the value $\tfrac12$ is reached only by the infinite string $0.111\ldots$. $\square$

*Example.* The number $-37.7=-38+0.3$ has the integer part $-38=(\text{TTT}1)_3$, since $-27-9-3+1=-38$, and the fraction $0.3$ is less than $\tfrac12$. So $-38$ is the nearest integer, and no carry is needed to round.

**Definition C4.4.1.19 (a mixed radix, TAOCP eq. 4.1(9)).** Let $b_0,b_1,b_2,\ldots$ be integers greater than $1$. The string of integer digits $a_n\ldots a_1a_0$ with $0\le a_k<b_k$ in the mixed radix with the radices $b_0,b_1,\ldots$ stands for $a_0+a_1b_0+a_2b_0b_1+\cdots+a_nb_0b_1\cdots b_{n-1}$.

Node: 4.1-(9) · Lean: not yet stated

*Explanation.* The place $k$ has the weight $b_0\cdots b_{k-1}$. The ordinary radix is the case where all $b_k$ are equal. Digits with a fraction part use the radices $b_{-1},b_{-2},\ldots$ in the book, and each digit to the right of the point is divided by the product of the radices to its left. This chapter treats the integer case.

**Example C4.4.1.20 (a time in mixed radix).** Take the radices $b_0,\ldots,b_4=1000,60,60,24,7$ and a rest for the weeks. The weights are $1,\ 1000,\ 60000,\ 3600000,\ 86400000$ and $604800000$. The digits $250,15,40,5,3$ and the rest $2$ give $250+15\cdot1000+40\cdot60000+5\cdot3600000+3\cdot86400000+2\cdot604800000=1489215250$ milliseconds: two weeks, three days, five hours, forty minutes, fifteen seconds and $250$ milliseconds.

Node: 4.1-ex-mixed-units · Lean: not yet stated

The conversion back from milliseconds is the last algorithm of the next part.

**Theorem C4.4.1.21 (the factorial number system, TAOCP eq. 4.1(10)).** Every integer $n\ge1$ has exactly one representation $n=c_kk!+c_{k-1}(k-1)!+\cdots+c_22!+c_1$ with $0\le c_j\le j$ for $1\le j\le k$ and $c_k\ne0$. The integers $0\le n<(k+1)!$ are exactly the numbers of this form with at most $k$ digits.

Node: 4.1-(10) · Lean: not yet stated

*Proof.* The system is the mixed radix with $b_0=2,b_1=3,b_2=4,\ldots$, that is $b_{j-1}=j+1$, and the weight of the digit $c_j$ is $b_0\cdots b_{j-2}=j!$. Existence: put $c_1=n\bmod2$ and $n_1=\lfloor n/2\rfloor$, then $c_2=n_1\bmod3$ and $n_2=\lfloor n_1/3\rfloor$, and so on, until $n_k=0$. Then $n=c_1+2(c_2+3(c_3+\cdots))$, and the expansion of the nested form is the sum of the theorem. Uniqueness and the count: there are $2\cdot3\cdots(k+1)=(k+1)!$ strings with the digits $0\le c_j\le j$ ($j=1..k$). The values $\sum c_jj!$ are at most $\sum jj!=(k+1)!-1$ (a telescoping sum, $jj!=(j+1)!-j!$). Uniqueness follows as for the integer radix: $c_1\equiv n\pmod2$ fixes $c_1$, and the rest is the string of $(n-c_1)/2$ in the radices $3,4,\ldots$, one place shorter. So the $(k+1)!$ strings give $(k+1)!$ different values in $[0,(k+1)!-1]$, which are all the integers there. $\square$

*Example.* $1000=(1\,2\,1\,2\,2\,0)$ with the digits $c_6\ldots c_1$: $1\cdot720+2\cdot120+1\cdot24+2\cdot6+2\cdot2+0\cdot1=720+240+24+12+4=1000$.

### Algorithms and programs

**Algorithm C4.4.1.22 (the digits of an integer in an integer radix, added by C4).** Input: an integer $n$ and an integer radix $b$ with $|b|\ge2$ ($n\ge0$ if $b>0$). Output: the digits $a_0,a_1,\ldots$ of $n$, least significant first.

Node: 4.1-alg-digits · Lean: not yet stated

*The idea.* The last digit is $n\bmod|b|$. Remove it and divide what is left by $b$. Repeat until the number is $0$.

*The steps.*

```text
digits <- empty list
while n != 0:
    a <- n mod |b|            # 0 <= a < |b|
    append a to digits
    n <- (n - a) / b          # exact division
return digits                 # empty list means n = 0
```

*A worked run.* $n=2024$, $b=-10$. The pairs (current $n$, digit $a$, next $n$) are $(2024,4,-202)$, $(-202,8,21)$, $(21,1,-2)$, $(-2,8,1)$, $(1,1,0)$. The digits from the first are $4,8,1,8,1$, so the string is $(18184)_{-10}$. With $b=2$ and $n=37$ the digits are $1,0,1,0,0,1$ and the string is $100101$.

*Correctness.* Invariant: $n_0=\sum_{j<k}a_jb^j+b^k\,n_k$, where $n_0$ is the input, $a_j$ the digits already appended and $n_k$ the current number after $k$ steps. It holds for $k=0$. The step sets $n_{k+1}=(n_k-a_k)/b$, so $n_k=a_k+b\,n_{k+1}$ and $b^kn_k=a_kb^k+b^{k+1}n_{k+1}$: the invariant holds for $k+1$. When the loop stops, $n_k=0$ and $n_0$ is the sum of the digits. The proof of the theorem on the digits shows that the loop ends and that the digits are in range.

*Cost.* The number of steps is the number of digits, $\log_{|b|}|n|+O(1)$. For $b\ge2$ it is $\lfloor\log_b n\rfloor+1$, and for $b<0$ the extra places come from the alternating signs: with $b=-2$ a program finds at most $\log_2|n|+2.59$ digits for $|n|<2\cdot10^5$. Each step has one division by $|b|$. For $|b|=2^k$ the division is a shift and a mask. Exercise 4.1-1 is a drill on this algorithm with $b=-2$, and Exercise 4.1-19 generalizes it to other digit sets.

**Algorithm C4.4.1.23 (the digits of a Gaussian integer in the radix $2i$, added by C4).** Input: integers $a,b$. Output: the digit string of $a+bi$ in the radix $2i$ with the digits $0$ to $3$.

Node: 4.1-alg-quater-digits · Lean: not yet stated

*The idea.* Split the number into the real part $A=a$ and half the imaginary part $B$, and write both in the radix $-4$ with the algorithm above. The digits of $A$ go to the even places and those of $B$ to the odd places. If $b$ is odd, use the digit $2$ at the place $-1$ to make the imaginary part even.

*The steps.*

```text
tail <- 0
if b is odd:
    tail <- 2                 # the digit at place -1, worth -i
    b <- b + 1
A <- digits of a in radix -4
B <- digits of b/2 in radix -4
interleave: place 2j gets A[j], place 2j+1 gets B[j], missing digits are 0
return the string, and the digit tail after the point if it is not 0
```

*A worked run.* For $3+2i$: $b=2$ is even, $A=3$ has the digit list $[3]$ and $B=1$ has $[1]$. The place $0$ gets $3$ and the place $1$ gets $1$, so the string is $(13)_{2i}$. For $7-3i$: $b=-3$ is odd, so tail $=2$ and $b\leftarrow-2$. The radix $-4$ digits of $7$ are $3,3,1$ (from the right: $3+3\cdot(-4)+1\cdot16=7$). The digits of $B=-1$ are $3,1$ ($3+1\cdot(-4)=-1$). The places $0,1,2,3,4$ get $3,3,3,1,1$. The string is $(11333.2)_{2i}$, with value $16-8i-12+6i+3+2/(2i)=7-3i$.

*Correctness.* The value of the interleaved string is $A+2iB$ by the theorem on the real and imaginary part. With $b$ even this is $a+bi$. With $b$ odd it is $a+(b+1)i$, and the digit $2$ at the place $-1$ adds $-i$, so the total is $a+bi$.

*Cost.* Two runs of the algorithm for the digits, each of length about $\log_4$ of the size of the part, so $O(\log(|a|+|b|))$ divisions and an interleave of the same size. Exercises 4.1-3 and 4.1-14 use the radix $2i$.

**Algorithm C4.4.1.24 (the digits of a Gaussian integer in the radix $i-1$, added by C4).** Input: integers $a,b$. Output: the digits $0,1$ of $a+bi$, least significant first.

Node: 4.1-alg-twindragon-digits · Lean: not yet stated

*The idea.* The digit is the parity of $a+b$, since $i-1$ divides $a+bi$ exactly when $a+b$ is even. Subtract it, divide by $i-1$ and repeat.

*The steps.*

```text
digits <- empty list
while (a, b) != (0, 0):
    d <- (a + b) mod 2
    a <- a - d
    (a, b) <- ((b - a) / 2, (-a - b) / 2)     # (a + bi)/(i - 1)
    append d to digits
return digits
```

*A worked run.* For $5+3i$ the successive pairs $(a,b)$ and digits $d$ are: $(5,3)\to d=0\to(-1,-4)$; $(-1,-4)\to1\to(-1,3)$; $(-1,3)\to0\to(2,-1)$; $(2,-1)\to1\to(-1,0)$; $(-1,0)\to1\to(1,1)$; $(1,1)\to0\to(0,-1)$; $(0,-1)\to1\to(0,1)$; $(0,1)\to1\to(1,0)$; $(1,0)\to1\to(0,0)$. The digits are $0,1,0,1,1,0,1,1,1$, so $5+3i=(111011010)_{i-1}$. A program checks it, and checks all the $6561$ Gaussian integers with $|a|,|b|\le40$: each run ends and each string gives the number back, the longest string having $17$ digits.

*Correctness.* Invariant: $z_0=\sum_{j<k}d_j(i-1)^j+(i-1)^kz_k$. The step $z_{k+1}=(z_k-d_k)/(i-1)$ keeps it, and the division is exact since $d_k\equiv a+b$ makes $a-d+bi$ divisible by $i-1$. Termination: part (b) of the theorem on the structure of $S$.

*Cost.* The number of steps is about $2\log_2|z|$, since the absolute value shrinks by about $\sqrt2$ at each step. Each step is a parity test and two additions and shifts. Exercises 4.1-16 to 4.1-18 study the radix $i-1$ and the radix $i+1$.

**Algorithm C4.4.1.25 (addition of two numbers in balanced ternary, added by C4 as pseudocode).** Input: two strings of $n$ trits $x_{n-1}\ldots x_0$ and $y_{n-1}\ldots y_0$. Output: a string of $n+1$ trits for $x+y$.

Node: 4.1-alg-balanced-add · Lean: not yet stated

*The idea.* Add the two trits and the carry. The sum $s$ is between $-3$ and $3$. Choose the carry $c\in\{-1,0,1\}$ so that $s-3c$ is a trit.

*The steps.*

```text
c <- 0
for k from 0 to n-1:
    s <- x[k] + y[k] + c
    if s >= 2:   c' <- 1
    elif s <= -2: c' <- -1
    else:        c' <- 0
    z[k] <- s - 3*c'
    c <- c'
z[n] <- c
return z
```

*A worked run.* $x=47=(1\text{TT}1\text{T})_3$ and $y=-29=(\text{T}0\text{T}1)_3$ padded to $5$ trits as $0\text{T}0\text{T}1$. From the right the triples (trit of $x$, trit of $y$, carry) and results are: $(-1,1,0)$, $s=0$, $z_0=0$; $(1,-1,0)$, $s=0$, $z_1=0$; $(-1,0,0)$, $s=-1$, $z_2=-1$; $(-1,-1,0)$, $s=-2$, so $c'=-1$ and $z_3=-2+3=1$; $(1,0,-1)$, $s=0$, $z_4=0$. The last carry is $0$. The string is $(0\,1\,\text{T}\,0\,0)$ with the places from $4$ to $0$, that is $27-9=18$, and $47-29=18$.

*Correctness.* The carry is in $\{-1,0,1\}$ so $|s|\le3$, and $z_k=s-3c'$ is a trit: $s=2,3,-2,-3$ give $-1,0,1,0$, and $s\in\{-1,0,1\}$ gives itself. Invariant: $\sum_{j<k}(x_j+y_j)3^j=\sum_{j<k}z_j3^j+c_k3^k$. It holds for $k=0$, and each step adds $(x_k+y_k)3^k=(s-c_k)3^k=(z_k+3c')3^k-c_k3^k$. At $k=n$ the invariant is the result with $z_n=c_n$.

*Cost.* $n$ steps, each with an addition of three small numbers and a table lookup. A carry can still run through the whole word, as in $(1111)_3+(0001)_3=40+1=(1\text{TTTT})_3$, where each place passes a carry $1$ to the next. Exercise 4.1-2 asks for balanced ternary forms, and Exercise 4.1-11 asks for the same kind of adder in the radix $-2$.

**Example C4.4.1.26 (a product in balanced ternary).** The product is the sum of copies of $x$ shifted by the places of the trits of $y$: a trit $1$ gives $x$, a trit $-1$ gives the trit-wise negative of $x$, and $0$ gives nothing. The sums use the algorithm above. For $x=14=(1\text{TTT})_3$ and $y=-11=(\text{TT}1)_3$ the three terms are $x$, $-3x=-42$ and $-9x=-126$, and their sum is $-154=(\text{T}1010\text{T})_3$, since $-243+81+9-1=-154$. A program checks this product.

Node: 4.1-ex-balanced-product · Lean: not yet stated

**Algorithm C4.4.1.27 (conversion of an integer to a mixed radix, added by C4).** Input: an integer $n\ge0$ and radices $b_0,\ldots,b_{m-1}$. Output: digits $a_0,\ldots,a_{m-1}$ and a rest $r$ with $n=\sum a_kb_0\cdots b_{k-1}+r\,b_0\cdots b_{m-1}$.

Node: 4.1-alg-mixed-digits · Lean: not yet stated

*The idea.* Divide by the radix of the place. The remainder is the digit and the quotient moves to the next place.

*The steps.*

```text
for k from 0 to m-1:
    a[k] <- n mod b[k]
    n <- n div b[k]
return a[0..m-1] and n as the rest
```

*A worked run.* For $n=1489215250$ and $b=[1000,60,60,24,7]$: $1489215250=1489215\cdot1000+250$, $1489215=24820\cdot60+15$, $24820=413\cdot60+40$, $413=17\cdot24+5$, $17=2\cdot7+3$, and the rest is $2$. So the time is $2$ weeks, $3$ days, $5$ hours, $40$ minutes, $15$ seconds, $250$ ms. For $n=1000$ and $b=[2,3,4,5,6,7]$ the digits are $0,2,2,1,2,1$ and the rest is $0$: the factorial digits $c_1,\ldots,c_6$ of the example above.

*Correctness.* Invariant: $n_0=\sum_{j<k}a_jw_j+w_kn_k$ with $w_j=b_0\cdots b_{j-1}$. The step uses $n_k=a_k+b_kn_{k+1}$ and $w_{k+1}=w_kb_k$.

*Cost.* $m$ divisions of the current number by a small radix. Exercises 4.1-10, 4.1-26 and 4.1-29 study the mixed radix further.

### The exercises

The table lists the 34 exercises of Section 4.1.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.1-1 | 15 |  | K3 | not yet stated | X2, Exercise 4.1-1 |
| 4.1-2 | 24 | ▶ | K3 | not yet stated | X2, Exercise 4.1-2 |
| 4.1-3 | 20 |  | K3 | not yet stated | X2, Exercise 4.1-3 |
| 4.1-4 | 15 |  | K3 | not yet stated | X2, Exercise 4.1-4 |
| 4.1-5 | 00 |  | K1 | not yet stated | X2, Exercise 4.1-5 |
| 4.1-6 | 16 |  | K3 | not yet stated | X2, Exercise 4.1-6 |
| 4.1-7 | 20 | M | K2 | not yet stated | X2, Exercise 4.1-7 |
| 4.1-8 | 10 | M | K1 | not yet stated | X2, Exercise 4.1-8 |
| 4.1-9 | 15 | ▶ | K3 | not yet stated | X2, Exercise 4.1-9 |
| 4.1-10 | 22 | M | K1 | not yet stated | X2, Exercise 4.1-10 |
| 4.1-11 | 22 |  | K5 | not yet stated | X2, Exercise 4.1-11 |
| 4.1-12 | 23 |  | K5 | not yet stated | X2, Exercise 4.1-12 |
| 4.1-13 | 21 | ▶ M | K2 | not yet stated | X2, Exercise 4.1-13 |
| 4.1-14 | 14 |  | K3 | not yet stated | X2, Exercise 4.1-14 |
| 4.1-15 | 24 | M | K3 | not yet stated | X2, Exercise 4.1-15 |
| 4.1-16 | 24 | M | K5 | not yet stated | X2, Exercise 4.1-16 |
| 4.1-17 | 30 | M | K2 | not yet stated | X2, Exercise 4.1-17 |
| 4.1-18 | 32 | HM | K1 | not yet stated | X2, Exercise 4.1-18 |
| 4.1-19 | 23 | ▶ | K1 | not yet stated | X2, Exercise 4.1-19 |
| 4.1-20 | 28 | HM | K1 | not yet stated | X2, Exercise 4.1-20 |
| 4.1-21 | 22 | ▶ M | K2 | not yet stated | X2, Exercise 4.1-21 |
| 4.1-22 | 25 | HM | K1 | not yet stated | X2, Exercise 4.1-22 |
| 4.1-23 | 30 | HM | K1 | not yet stated | X2, Exercise 4.1-23 |
| 4.1-24 | 35 | M | K3 | not yet stated | X2, Exercise 4.1-24 |
| 4.1-25 | 25 | M | K1 | not yet stated | X2, Exercise 4.1-25 |
| 4.1-26 | 30 | ▶ HM | K1 | not yet stated | X2, Exercise 4.1-26 |
| 4.1-27 | 21 | M | K1 | not yet stated | X2, Exercise 4.1-27 |
| 4.1-28 | 24 | ▶ M | K1 | not yet stated | X2, Exercise 4.1-28 |
| 4.1-29 | 35 | M | K1 | not yet stated | X2, Exercise 4.1-29 |
| 4.1-30 | 39 | M | K1 | not yet stated | X2, Exercise 4.1-30 |
| 4.1-31 | 35 | ▶ M | K1 | not yet stated | X2, Exercise 4.1-31 |
| 4.1-32 | 40 | M | K3 | not yet stated | X2, Exercise 4.1-32 |
| 4.1-33 | 40 | M | K1 | not yet stated | X2, Exercise 4.1-33 |
| 4.1-34 | 22 | ▶ | K5 | not yet stated | X2, Exercise 4.1-34 |

Rows marked K3 ask for a value, K1 for a proof, K5 for an algorithm and K2 for a decision. The rating and the markers are those of the map, checked against the printed book. X2 has no solutions of Section 4.1 yet, so the last column names the place where they will be. The first rows are drills on the systems of this chapter, and the rows with a high rating are research-level.

### Lean

The project tamnd/taocp-lean has no file for Section 4.1: its folder of problems holds only the sections of Volume 1. Mathlib has the digits of a natural number in a natural radix as `Nat.digits` with `Nat.ofDigits`, and the statement that `Nat.ofDigits b (Nat.digits b n) = n` is `Nat.ofDigits_digits`. This is the positive-radix case of the theorem on the digits. The negative radices, the radices $2i$ and $i-1$, balanced ternary and the mixed radix are not stated in Lean yet.

### Notes and history

The section of the book also tells the history of numeration. This chapter keeps none of it. It proves the statements for the integers, and it states the covering of $\mathbb C$ by the twindragon without proof (Exercise 4.1-18).

In the factorial system the digit $c_j$ has the weight $j!$ and the bound $c_j\le j$. The condition $c_k\ne0$ on the leading digit makes the string unique.
