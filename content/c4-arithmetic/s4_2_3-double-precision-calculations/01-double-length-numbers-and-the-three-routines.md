---
title: Double-length numbers and the routines for sum, product and quotient
follows: "4.2.3"
nodes: [4.2.3-def-double, 4.2.3-lemma-dropped, 4.2.3-alg-dadd, Program 4.2.3A, 4.2.3-alg-dmul, Program 4.2.3M, 4.2.3-alg-ddiv, Program 4.2.3D, 4.2.3-ex-hand-dadd, 4.2.3-note-dekker]
sources: [Knu97]
reads_with: []
requires: [P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Double-length numbers and the routines for sum, product and quotient

### Overview

A double-length floating point number has a fraction of $2p$ digits that is stored in two words of $p$ digits, and an exponent of its own. The book fixes the format of the MIX computer: two bytes for the exponent and eight bytes for the fraction. The routines of the section do not round. They keep the leading $2p$ digits of the exact result and let a small error pass, and the book explains why: a routine that rounds correctly would take about twice the space and half again the time, double precision is mostly used for intermediate steps, and the study of the short cuts shows how bad single-precision routines go wrong.

This chapter uses a general base $b$ and a word of $p$ digits, with an exponent of any size. It proves two exact identities, the first for the product and the second for the quotient, which show what the two routines drop and what the dropped part is worth. It gives one routine for each operation, in pseudocode, and runs each by hand in base $10$ with $p=3$. The three MIX subroutines are described in words: the book lists them in full and this chapter does not repeat the listings. The last part ties the section to the error-free sum of Section 4.2.2. Exercise 4.2.3-1 to Exercise 4.2.3-9 belong to this section.

### The ideas

**Two words make one fraction.** A fraction $f$ of $2p$ digits is $f_m+\epsilon f_l$ with $\epsilon=b^{-p}$, where $f_m$ and $f_l$ are the two words read as fractions. Every operation works on the words and passes carries between them.

**Order by size first.** In signed-magnitude arithmetic the sign of a sum is the sign of the operand of larger magnitude. The routine for the sum orders the operands by magnitude, not only by exponent, so the subtraction of the smaller from the larger never goes negative.

**Drop what cannot reach the answer.** In a product of two double-length fractions the part $\epsilon^2f_lg_l$ is below $\epsilon^2$, so it is at the edge of the $2p$ digits that are kept. The routine for the product skips it.

**Divide by one word and correct.** A quotient by $v_m+\epsilon v_l$ is the quotient by $v_m$ times one minus a small correction, and the correction needs only a short product.

### Definitions, results and proofs

**Definition C4.4.2.3.1 (a double-length number, TAOCP eq. 4.2.3-(1)).** Fix a base $b$ and a word size $p$, and put $\epsilon=b^{-p}$ and $N=b^{2p}$. A double-length number is a sign $s=\pm1$, an integer exponent $e$ and an integer $n$ with $N/b\le n<N$, or the number zero. Its value is $s\,(n/N)\,b^{e}$. Write $n=m\,b^p+l$ with $0\le l<b^p$; then $m$ and $l$ are the two words, $n/N=f_m+\epsilon f_l$ with $f_m=m/b^p$ and $f_l=l/b^p$, and $1/b\le f_m<1$ and $0\le f_l<1$.

Node: 4.2.3-def-double · Lean: not yet stated

*Explanation.* The book also stores an excess in the exponent and puts the sign in the first word only. The sign of the second word is ignored. This chapter writes the sign apart, which changes no result, and drops the excess.

*Example.* Let $b=10$ and $p=3$. The value $70.8221$ is the triple $(+,\,2,\,708221)$ with the words $m=708$ and $l=221$. The value $0.0117$ is $(+,\,-1,\,117000)$ with $m=117$ and $l=0$.

**Lemma C4.4.2.3.2 (what the product and the quotient drop, TAOCP eq. 4.2.3-(2)).** Let $u=u_m+\epsilon u_l$ and $v=v_m+\epsilon v_l$ be fractions with $0\le u_l,v_l<1$. (a) Then $uv=u_mv_m+\epsilon(u_mv_l+u_lv_m)+\epsilon^2u_lv_l$ and $0\le\epsilon^2u_lv_l<\epsilon^2$. (b) If $v_m\ge1/b$ put $x=\epsilon v_l/v_m$. Then $0\le x<\epsilon b$, and $u/v=(u/v_m)(1-x)+(u/v_m)\,x^2/(1+x)$, where $0\le x^2/(1+x)<(\epsilon b)^2$.

Node: 4.2.3-lemma-dropped · Lean: not yet stated

*Proof.* (a) Expand the product, and use $u_l,v_l<1$. (b) $v_l<1$ and $v_m\ge1/b$ give $x<\epsilon b$. Next, $v=v_m(1+x)$, so $u/v=(u/v_m)/(1+x)$, and $1/(1+x)-(1-x)=(1-(1-x)(1+x))/(1+x)=x^2/(1+x)$. Last, $x^2/(1+x)\le x^2<(\epsilon b)^2$. $\square$

*Explanation.* Part (a) says that the product routine may skip the product of the two low words: the term is below $\epsilon^2=b^{-2p}$, which is one unit in the last place of a fraction of $2p$ digits. The other losses of the routine come from cutting the middle terms, and the book leaves their total to Exercise 4.2.3-7. Part (b) is why the quotient routine can stop after one correction: the next term is below $(\epsilon b)^2$ times the quotient.

*Example.* Let $b=10$ and $p=3$. With $u_l=0.221$ and $v_l=0.074$ the dropped term of (a) is $10^{-6}\cdot0.221\cdot0.074=1.6354\cdot10^{-8}$. With $v_m=0.365$ and $v_l=0.074$ the number $x$ of (b) is $0.001\cdot0.074/0.365=2.03\cdot10^{-4}$ and $x^2/(1+x)=4.11\cdot10^{-8}$, far below the bound $(\epsilon b)^2=10^{-4}$.

### Algorithms and programs

**Algorithm C4.4.2.3.3 (sum of two double-length numbers, TAOCP Program 4.2.3A).** Input: two double-length numbers $u=(s_u,e_u,n_u)$ and $v=(s_v,e_v,n_v)$, normalized. Output: a normalized double-length number that is the sum with the digits beyond the $2p$ kept ones dropped. Subtraction is the sum with the sign of $v$ changed.

Node: 4.2.3-alg-dadd · Lean: not yet stated

*The idea.* Put the operand of larger magnitude first. Shift the other one to the right until the exponents agree, and drop the digits that fall off. Add or subtract the integers, then normalize. The sign of the result is the sign of the first operand.

*The steps.*

```text
if v = 0: return u;  if u = 0: return v
if (e_u, n_u) < (e_v, n_v): swap u and v      # now |u| >= |v|
d   <- e_u - e_v
n_s <- floor(n_v / b^d)                      # 0 when d >= 2p
if s_u = s_v: n <- n_u + n_s  else: n <- n_u - n_s
e <- e_u
if n >= N: n <- floor(n / b); e <- e + 1     # carry out of the leading place
while 0 < n < N/b: n <- n * b; e <- e - 1    # normalization
if n = 0: return zero
return (s_u, e, n)
```

*A worked run.* Base $10$, $p=3$, so $N=10^6$. (1) $u=(+,2,708221)$ is $70.8221$ and $v=(+,0,365074)$ is $0.365074$. Then $d=2$, $n_s=\lfloor365074/100\rfloor=3650$, $n=708221+3650=711871$, and the result is $(+,2,711871)=71.1871$. The exact sum is $71.187174$. (2) $u=(+,2,708221)$ and $v=(-,2,708104)$. Then $d=0$, $n=708221-708104=117$, and the loop of the normalization multiplies by $10$ three times to $117000$ with $e=-1$. The result is $(+,-1,117000)=0.0117$, which is exact. (3) $u=(+,1,500000)=5$ and $v=(-,0,499999)$. Then $d=1$, $n_s=\lfloor499999/10\rfloor=49999$ and $n=500000-49999=450001$. The result is $4.50001$. The exact difference is $4.500001$, so the routine is high by $0.9$ unit in the last place, because the digit $9$ that fell off the shifted operand was dropped before the subtraction and not after it.

*Correctness.* The integer $n_s$ is the shifted $n_v$ with the dropped digits cut off, so $n_s\le n_v b^{-d}$. Since $|u|\ge|v|$ the integer $n$ is not negative, and the sign of the result is $s_u$. The carry rule moves $n$ below $N$ and the loop moves it to at least $N/b$.

*Cost.* One comparison, one shift of $2p$ digits, one addition or subtraction of $2p$-digit integers and the shifts of the normalization. The shifts of the loop can be as many as $2p-1$ after a subtraction.

**Program C4.4.2.3.4 (the MIX subroutine for the sum, TAOCP Program 4.2.3A).** The book codes this routine for the two-word format with the registers A and X as a double accumulator. This chapter gives no listing. Four design points are in the text. (a) The sign is decided before the addition by ordering the operands by magnitude. (b) Because the sign of the lower half could come out wrong, the program inserts one extra digit $1$ at the left of the lower half of the operand that has the correct sign, and removes it after the addition. That digit can be $0$, $1$ or $2$ after the addition, and the three cases are handled at once. (c) The order of the last two additions matters, since MIX gives a zero sum a sign by its own rule. (d) The normalization at the end is a routine of its own that the other two programs share, and it does not round. Exercise 4.2.3-5 asks for the change to a nine-byte accumulator.

Node: Program 4.2.3A · Lean: not yet stated

**Algorithm C4.4.2.3.5 (product of two double-length numbers, TAOCP Program 4.2.3M).** Input: normalized $u=(s_u,e_u,n_u)$ and $v=(s_v,e_v,n_v)$. Output: the normalized product with the digits beyond $2p$ dropped and with the product of the two low words left out.

Node: 4.2.3-alg-dmul · Lean: not yet stated

*The idea.* Split each integer into its two words. The high words give $m_um_v$ exactly. The two cross products are each $p$ digits times $p$ digits and are needed only down to the digit of weight $b^{-2p}$. The product of the low words is skipped, as Lemma C4.4.2.3.2 allows.

*The steps.*

```text
if u = 0 or v = 0: return zero
(m_u, l_u) <- divmod(n_u, b^p);  (m_v, l_v) <- divmod(n_v, b^p)
n <- m_u*m_v + floor((m_u*l_v + l_u*m_v) / b^p)
e <- e_u + e_v
if n < N/b: n <- n * b; e <- e - 1            # at most one shift
return (s_u*s_v, e, n)
```

*A worked run.* Base $10$, $p=3$. (1) $u=(+,2,708221)$ and $v=(+,0,365074)$. The words are $m_u=708$, $l_u=221$, $m_v=365$, $l_v=74$. Then $m_um_v=258420$, $m_ul_v=52392$, $l_um_v=80665$, the sum of the last two is $133057$ and its floor division by $1000$ is $133$. So $n=258553$, $e=2$, and the result is $25.8553$. The exact product is $25.8553073354$. The difference of $7.3354\cdot10^{-8}$ in the fraction is the sum of $5.7\cdot10^{-8}$ from the floor division and $1.6354\cdot10^{-8}$ from the skipped term of Lemma C4.4.2.3.2(a). (2) $u=(+,0,212345)$ and $v=(+,0,431000)$. Then $m_um_v=212\cdot431=91372$, the cross sum is $0\cdot212+345\cdot431=148695$ with floor $148$, so $n=91520$. This is below $N/b=100000$, so one shift gives $n=915200$ and $e=-1$. The result is $(+,-1,915200)=0.09152$, and the exact product is $0.091520695$: the shift brings in a zero where the exact product has a $6$.

*Correctness.* The value $n/N$ is the sum of the three terms of Lemma C4.4.2.3.2(a) with the third dropped and the middle two cut to the digit of weight $b^{-2p}$. The integer $n$ is at least $m_um_v\ge(b^{p-1})^2=N/b^2$, and it is at most $N$ times the exact product fraction, which is below $1$. So $N/b^2\le n<N$, and one shift to the left at most is needed, as in Theorem C4.4.2.1.9.

*Cost.* Three multiplications of $p$-digit integers and a few additions, against four for the full product. The exponent sum can exceed one word in the book's format, so the routine adds the two exponents as integers of a field and not in an index register.

**Program C4.4.2.3.6 (the MIX subroutine for the product, TAOCP Program 4.2.3M).** The book computes the three partial products with the MUL instruction, adds them with the carries, and passes the result to the normalization routine of the sum. This chapter gives no listing. The text names the accuracy of the subroutine: since it uses only the digits to the left of the vertical line of the diagram of the partial products, the last byte can be wrong by as much as $2$. Exercise 4.2.3-4 asks how to move the line one place to the right, and Exercise 4.2.3-3 asks why the additions of the subroutine cannot overflow.

Node: Program 4.2.3M · Lean: not yet stated

**Algorithm C4.4.2.3.7 (quotient of two double-length numbers, TAOCP Program 4.2.3D).** Input: normalized $u$ and $v\ne0$. Output: the normalized quotient, with the digits beyond $2p$ dropped.

Node: 4.2.3-alg-ddiv · Lean: not yet stated

*The idea.* Divide by the high word of $v$ to get a $2p$-digit quotient, and use Lemma C4.4.2.3.2(b): subtract the correction $x$ times the quotient, which needs only the high word of the quotient, the low word of $v$ and a division by a $p$-digit integer.

*The steps.*

```text
if u = 0: return zero
(m_v, l_v) <- divmod(n_v, b^p)               # m_v >= b^(p-1), so m_v > 0
q   <- floor(n_u * b^p / (b * m_v))          # (f_u / b) / f_(v,m), in units of 1/N
w_m <- floor(q / b^p)                        # high word of q
x   <- floor(w_m * l_v / m_v)                # the correction, in units of 1/N
q   <- q - x
e   <- e_u - e_v + 1
(e, n) <- normalize(e, q)                    # shifts left while n < N/b
return (s_u*s_v, e, n)
```

*A worked run.* Base $10$, $p=3$. Take $u=(+,2,708221)=70.8221$ and $v=(+,0,365074)=0.365074$. Then $m_v=365$ and $l_v=74$. First $q=\lfloor708221\cdot1000/(10\cdot365)\rfloor=194033$, so $w_m=194$. Next $x=\lfloor194\cdot74/365\rfloor=\lfloor39.33\rfloor=39$. So $q=194033-39=193994$, $e=2-0+1=3$, and the result is $(+,3,193994)=193.994$. The exact quotient is $193.9938204\ldots$. The routine is high by $1.8\cdot10^{-7}$ in the fraction. This is $0.18$ unit of the last place, from the term $x^2/(1+x)$, which is about $4.1\cdot10^{-8}$ of the quotient as in the example of Lemma C4.4.2.3.2, and from the cut of $x$ and of $q$.

*Correctness.* The value of $u/v$ is $(f_u/b)/(f_v)\cdot b^{e_u-e_v+1}$, and Lemma C4.4.2.3.2(b) gives $(f_u/b)/f_v=((f_u/b)/f_{v,m})(1-x')$ plus a term below $(\epsilon b)^2$ times the quotient, with $x'=\epsilon f_{v,l}/f_{v,m}$. The routine computes the first factor by the integer division, and $x=\lfloor w_ml_v/m_v\rfloor$ is $x'$ times that factor, in units of $1/N$ with the high word of the factor in place of the factor.

*Cost.* Two divisions of integers of $2p$ and $p$ digits, one multiplication of $p$-digit integers, and the normalization.

**Program C4.4.2.3.8 (the MIX subroutine for the quotient, TAOCP Program 4.2.3D).** The book codes the division with two DIV instructions for the quotient and a third for the correction, and it does the lower half of the final subtraction with a different trick for the sign than the sum does. This chapter gives no listing. The book gives these average running times in units of $u$: the single-precision routines of Section 4.2.1 take $45.5$ for the sum, $49.5$ for the difference, $48$ for the product and $52$ for the quotient, and the double-precision routines take $84$, $88$, $109$ and $126.5$. The ratios are $1.85$, $1.78$, $2.27$ and $2.43$, so a double-precision product or quotient costs more than twice a single-precision one.

Node: Program 4.2.3D · Lean: not yet stated

**Example C4.4.2.3.9 (the three hand runs together).** The runs above use $b=10$ and $p=3$, and each of the results $71.1871$, $0.0117$, $4.50001$, $25.8553$, $0.09152$ and $193.994$ was computed by a python3 program with integer arithmetic that follows the pseudocode, and compared with the exact value as a fraction.

Node: 4.2.3-ex-hand-dadd · Lean: not yet stated

*Explanation.* Only $0.0117$ is exact. The results $71.1871$, $4.50001$, $25.8553$ and $193.994$ differ from the exact value by less than one unit of their last place, namely by $0.74$, $0.9$, $0.07$ and $0.18$ units. The result $0.09152$ is off by $0.695\cdot10^{-6}$, which is $6.95$ units of its last place $10^{-7}$: the normalization shifts a zero into the low digit, and the digits that were lost were never computed.

### The exercises

The table lists the 9 exercises of Section 4.2.3.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.2.3-1 | 16 |  | K3 | not yet stated | X2, Exercise 4.2.3-1 |
| 4.2.3-2 | 20 |  | K2 | not yet stated | X2, Exercise 4.2.3-2 |
| 4.2.3-3 | 20 | M | K1 | not yet stated | X2, Exercise 4.2.3-3 |
| 4.2.3-4 | 22 |  | K6 | not yet stated | X2, Exercise 4.2.3-4 |
| 4.2.3-5 | 24 | ▶ | K6 | not yet stated | X2, Exercise 4.2.3-5 |
| 4.2.3-6 | 23 |  | K6 | not yet stated | X2, Exercise 4.2.3-6 |
| 4.2.3-7 | 30 | ▶ M | K7 | not yet stated | X2, Exercise 4.2.3-7 |
| 4.2.3-8 | 28 | M | K7 | not yet stated | X2, Exercise 4.2.3-8 |
| 4.2.3-9 | 42 | M | K9 | not yet stated | X2, Exercise 4.2.3-9 |

Rows marked K1 ask for a proof, K2 for a decision, K3 for a value, K6 for a program and K7 for an analysis. Exercises 4.2.3-2 to 4.2.3-6 refer to the MIX subroutines of the book and need the listings of the book.

### Lean

The project tamnd/taocp-lean has no file for Section 4.2.3: its folder of problems holds only the sections of Volume 1. No double-length number is stated in Lean here. The identities and the hand runs of this chapter are checked by a python3 program with exact integer and rational arithmetic, not by a proof assistant.

### Notes and history

**The pair $(w,r)$ as a double-length number.** Theorem C4.4.2.2.11 gives, for $b=2$ and $|u|\ge|v|$, floats $w=u\oplus v$ and $r$ with $w+r=u+v$ exactly, and by Theorem C4.4.2.2.5 the error is at most $2^{-p}|u+v|$. So the pair $(w,r)$ holds the sum in about $2p$ digits, and it is made of two single-length floats with only single-length operations. Dekker proposed to do the whole double-precision arithmetic with single-precision floating binary operations in this way. The exponent range stays that of single precision. How to add two such pairs is the subject of Exercise 4.2.3-9, a research problem.

Node: 4.2.3-note-dekker · Lean: not yet stated

**History.** The book remarks that the first edition of the section dates from the 1960s, and that later machines made double precision less necessary than it was. It says that a fourth edition would rename Section 4.2.1 as "Normalized Calculations" and replace this section by a discussion of exceptional numbers: the subnormal numbers, the infinities and the NaNs of the standard IEEE 754. For the extension of the methods to a fraction of three words the book cites Ikebe, 1965.
