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
reviewed_by: [auditor@claude-opus-5-5]
---
## Double-length numbers and the routines for sum, product and quotient

### Overview

A double-length floating point number has a fraction of $2p$ digits that is stored in two words of $p$ digits, and an exponent of its own. The book fixes the format of the MIX computer: two bytes for the exponent and eight bytes for the fraction. The routines of the section do not round. They cut the exact result to $2p$ digits and accept a small error. The book gives three reasons: correct rounding would cost much more space and time, a double result usually feeds a single-precision answer, and the errors of the short cuts are worth studying for their own sake.

This chapter uses a general base $b$ and a word of $p$ digits, with an exponent of any size. It proves two exact identities, the first for the product and the second for the quotient, which show what the two routines drop and what the dropped part is worth. It gives one routine for each operation, in pseudocode, with its invariant and a proved bound on its error, and runs each by hand in base $10$ with $p=3$. The three MIX subroutines are described in words: the book lists them in full and this chapter does not repeat the listings. The last part ties the section to the error-free sum of Section 4.2.2. Exercise 4.2.3-1 to Exercise 4.2.3-9 belong to this section.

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

*Explanation.* Part (a) says that the product routine may skip the product of the two low words: the term is below $\epsilon^2=b^{-2p}$, which is one unit in the last place of a fraction of $2p$ digits. The other losses of the routine come from cutting the middle terms, and the book leaves their total to Exercise 4.2.3-7. Part (b) bounds what the quotient routine gives up when it stops after one correction: the next term is below $(\epsilon b)^2=b^{2-2p}$ times the quotient. That is up to $b^2$ units of the last of $2p$ digits, and the analysis after Algorithm C4.4.2.3.7 shows a case where it costs about $50$ units.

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

*Invariant.* After the swap $|u|\ge|v|$, by the order of normalized numbers (Theorem C4.4.2.1.4). After the shift $n_s\le n_vb^{-d}<n_s+1$, so $n_s\,b^{e_u-2p}$ is $|v|$ cut to the last place of $u$. Before the carry rule, $n\,b^{e_u-2p}$ differs from $|u+v|$ by less than $b^{e_u-2p}$: it is low when the signs agree and high when they differ. Each pass of the loop multiplies $n$ by $b$ and lowers $e$ by one, which keeps the value.

*Correctness.* Since $|u|\ge|v|$ and $n_s\le n_vb^{-d}$, the integer $n$ is not negative, and the sign of the result is $s_u$. The carry rule moves $n$ below $N$ and the loop moves it to at least $N/b$.

*Accuracy.* Let a unit be one unit in the last place of the result. (i) If the signs agree, the result is low by less than one unit. Without a carry the only loss is $n_vb^{-d}-n_s<1$. With a carry that loss is less than $1/b$ of the new unit, and the cut of the last digit loses at most $(b-1)/b$ of it. (ii) If the signs differ, the result is high by less than $b^{e_u-2p}$, the last place of $u$, because the left shifts lose nothing. For $d=0$ the result is exact. For $d\ge2$ the exact difference is at least $b^{e_u-1}-b^{e_u-2}\ge b^{e_u-2}$, so at most one shift follows and the error is below $b$ units. For $d=1$ a cancellation can leave a tiny result, and then the relative error can reach $b-1$. Take $u=(+,1,100000)=1$ and $v=(-,0,999999)$. Then $n_s=99999$, $n=1$, five passes of the loop give $(+,-4,100000)=0.00001$, and the exact difference is $0.000001$, so the result is ten times too large. Exhaustive runs of the formats $(b,p)=(2,2)$, $(2,3)$, $(3,2)$, $(4,2)$ and $(10,1)$ confirm the three bounds, and the ratio $b-1$ is reached for $d=1$. Exercise 4.2.3-5 keeps one more digit of the shifted operand, which makes the case $d=1$ exact before the normalization.

*Cost.* One comparison, one shift of $2p$ digits, one addition or subtraction of $2p$-digit integers and the shifts of the normalization. The shifts of the loop can be as many as $2p-1$ after a subtraction.

**Program C4.4.2.3.4 (the MIX subroutine for the sum, TAOCP Program 4.2.3A).** The book's subroutine takes $v$ in the registers A and X and $u$ in two words of memory, and leaves the sum in both places; a second entry changes the sign of $v$ first and so subtracts. This chapter gives no listing and describes the steps in words. The subroutine compares $|v|$ with $|u|$ and exchanges them if needed, so that the sign of $u$ is the sign of the answer. It removes the exponents and shifts the fraction of $v$ right by $d+1$ bytes, so each half of the shifted $v$ has a free byte at the left. The low halves are added first. When the signs differ this partial sum could get the wrong sign, so the subroutine writes a marker byte $1$ in front of the low half of $u$. After the addition the marker has become $0$, $1$ or $2$, and taking $1$ away from it gives the borrow, nothing, or the carry for the high halves in one step. The high halves are added last. MIX keeps the old sign of register A when a sum is zero, and the order of the last two additions is chosen so that this rule leaves the sign of the answer. The end of the subroutine is a normalization that shifts left until the leading byte is not zero. It does not round, and the other two subroutines use it too. Exercise 4.2.3-5 asks for an accumulator of nine bytes in place of eight.

Node: Program 4.2.3A · Lean: not yet stated

**Algorithm C4.4.2.3.5 (product of two double-length numbers, TAOCP Program 4.2.3M).** Input: normalized $u=(s_u,e_u,n_u)$ and $v=(s_v,e_v,n_v)$. Output: the normalized product, cut to $2p$ digits, with the product of the two low words left out.

Node: 4.2.3-alg-dmul · Lean: not yet stated

*The idea.* Split each integer into its two words. The high words give $m_um_v$ exactly. The two cross products are each $p$ digits times $p$ digits and are needed only down to one digit beyond the $2p$ kept ones. That extra digit is a guard: when the product is below $1/b$ and has to be shifted left once, the guard digit moves into the last place instead of a zero. The product of the low words is skipped, as Lemma C4.4.2.3.2 allows.

*The steps.*

```text
if u = 0 or v = 0: return zero
(m_u, l_u) <- divmod(n_u, b^p);  (m_v, l_v) <- divmod(n_v, b^p)
g <- m_u*m_v*b + floor((m_u*l_v + l_u*m_v) / b^(p-1))   # 2p+1 digits
if g >= N: n <- floor(g / b); e <- e_u + e_v
else:      n <- g;            e <- e_u + e_v - 1        # the guard digit is kept
return (s_u*s_v, e, n)
```

*A worked run.* Base $10$, $p=3$. (1) $u=(+,2,708221)$ and $v=(+,0,365074)$. The words are $m_u=708$, $l_u=221$, $m_v=365$, $l_v=74$. Then $m_um_v=258420$, $m_ul_v=52392$, $l_um_v=80665$, the sum of the last two is $133057$ and its floor division by $100$ is $1330$. So $g=2584200+1330=2585530\ge N$, $n=258553$, $e=2$, and the result is $25.8553$. The exact product is $25.8553073354$. The difference of $7.3354\cdot10^{-8}$ in the fraction is the sum of $5.7\cdot10^{-8}$ from the floor division and $1.6354\cdot10^{-8}$ from the skipped term of Lemma C4.4.2.3.2(a). (2) $u=(+,0,212345)$ and $v=(+,0,431000)$. Then $m_um_v=212\cdot431=91372$, the cross sum is $212\cdot0+345\cdot431=148695$ with floor $1486$ after the division by $100$, so $g=913720+1486=915206$. This is below $N$, so $n=915206$ and $e=-1$. The result is $(+,-1,915206)=0.0915206$, and the exact product is $0.091520695$. Without the guard digit the routine would compute $91520$, shift in a zero and return $0.0915200$, which is low by almost $7$ units of the last place.

*Invariant.* The value $g/(bN)$ is the sum of the three terms of Lemma C4.4.2.3.2(a) with the third dropped and the middle two cut to the digit of weight $b^{-2p-1}$. So $g/(bN)\le f_uf_v$, and $bN f_uf_v-g$ is the cut, below $1$, plus $l_ul_v/b^{2p-1}$, below $b$.

*Correctness.* The integer $g$ is at least $b\,m_um_v\ge b\,(b^{p-1})^2=N/b$, and it is at most $bN f_uf_v<bN$. If $g\ge N$ the cut $n=\lfloor g/b\rfloor$ lies in $[N/b,N)$. If $g<N$ then $n=g$ lies in $[N/b,N)$ already. In both cases the result is normalized after at most one shift, as Theorem C4.4.2.1.9 predicts.

*Accuracy.* The result is never above the exact product. In units of its last place it is low by less than $2+1/b$ when $g\ge N$, and by less than $b+1$ when $g<N$. Proof: in units of $1/N$ the invariant gives a loss below $(1+b)/b=1+1/b$, and the cut of $g$ by $b$ adds less than $1$. When $g<N$ the last place is $1/(bN)$, and the loss is below $1+b$ of these units. The skipped product of the low words causes the larger bound: it is worth up to $b$ units of the last place of a product below $1/b$. Exhaustive runs of the formats $(2,3)$, $(2,4)$, $(3,2)$, $(4,2)$ and $(10,1)$ and a sample of $(10,2)$ stay inside these bounds. The worst cases are $2.28$, $2.63$, $3.04$, $4.27$, $8.1$ and $10.5$ units, against bounds of $3$, $3$, $4$, $5$, $11$ and $11$.

*Cost.* Three multiplications of $p$-digit integers and a few additions, against four for the full product. In the book's format the sum $e_u+e_v$ can be too large for the two bytes of an index register, so the program adds the exponents in a word of memory.

**Program C4.4.2.3.6 (the MIX subroutine for the product, TAOCP Program 4.2.3M).** The book's subroutine uses three MUL instructions, for $u_mv_l$, for $|v_mu_l|$ and for $u_mv_m$. It keeps only the high word of each cross product, each moved one byte to the right so that their sum fits in a word. That sum is added at the right place to $u_mv_m$, and the subroutine ends in the normalization of the sum. This chapter gives no listing. Because it keeps nothing to the right of the leading words of the cross products, the last byte of the result can be wrong by up to $2$, by the book's count. Exercise 4.2.3-4 keeps one more byte of the cross products, and Exercise 4.2.3-3 asks why none of the additions can overflow.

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

*Invariant.* Let $A=n_ub^{p-1}/m_v$, the exact value of $(f_u/b)/f_{v,m}$ in units of $1/N$. After the first division $A-1<q\le A$, and $w_m$ is the high word of $q$, with $q/b^p-1<w_m\le q/b^p$. The correction $x$ is $Ax'$ with $x'=\epsilon f_{v,l}/f_{v,m}$, computed from $w_m$ in place of $A/b^p$ and cut to an integer.

*Accuracy.* Let $T=N(f_u/b)/f_v$ be the exact quotient fraction in units of $1/N$ and $Q$ the value of $q-x$ before the normalization. Then $-1-b^2<Q-T<b+1$. Proof: by Lemma C4.4.2.3.2(b), $T=A-Ax'+Ax'^2/(1+x')$. The cut of $q$ contributes a value in $(-1,0]$. The term $Ax'$ exceeds the computed $x$ by $(A/b^p-w_m)\,l_v/m_v$, which is below $l_v/m_v<b$, plus a cut below $1$. The term $Ax'^2/(1+x')$ is dropped, and $A<N$ with $x'<b^{1-p}$ gives $Ax'^2<b^2$. When $Q\ge N/b$ these are units of the last place of the result. When the normalization shifts once, the error is $b$ times as many units. Exhaustive runs of the formats $(2,3)$, $(2,4)$, $(3,2)$, $(4,2)$ and $(10,1)$ and a sample of $(10,2)$ stay inside the bounds.

*A bad case.* Take $u=(+,0,500000)$ and $v=(+,0,100999)$, so $m_v=100$ and $l_v=999$. Then $q=500000$, $w_m=500$, $x=\lfloor500\cdot999/100\rfloor=4995$ and $q-x=495005$, so the result is $4.95005$. The exact quotient is $4.9505440648\ldots$, which is $49.4$ units of the last place higher. Almost all of it is the dropped term $Ax'^2/(1+x')=49.406\ldots$, since $x'=0.00999$ is near its largest value. The book can drop this term because its format is different: after the exponent is shifted out, the high word holds five bytes of the fraction and the low word only three, followed by two zero bytes. With $\epsilon=b^{-5}$ the fraction ends at $b^{-8}$, so the bound $(\epsilon b)^2=b^{-8}$ is one unit of the last byte. In the model of this chapter, where the low word holds a full $p$ digits, a careful routine would add the second term of the series or use a longer low word.

*Cost.* Two divisions of integers of $2p$ and $p$ digits, one multiplication of $p$-digit integers, and the normalization.

**Program C4.4.2.3.8 (the MIX subroutine for the quotient, TAOCP Program 4.2.3D).** The book's subroutine shifts the fraction of $u$ right by one byte, as the single-precision division of Section 4.2.1 does. Two DIV instructions by $v_m$ then give the high and the low word of $(u_m+\epsilon u_l)/v_m$. A third DIV gives an approximation to $v_l/v_m$, and one MUL by $w_m$ gives the correction. The low half of the final subtraction settles its sign with a forced minus sign and a carry, which is a different device from the marker byte of the sum. This chapter gives no listing. By the book's table of average running times, each double-precision subroutine takes longer than the single-precision one of Section 4.2.1 by these ratios: $1.85$ for the sum, $1.78$ for the difference, $2.27$ for the product and $2.43$ for the quotient. A double-precision product or quotient costs more than twice a single-precision one.

Node: Program 4.2.3D · Lean: not yet stated

**Example C4.4.2.3.9 (the three hand runs together).** The runs above use $b=10$ and $p=3$, and each of the results $71.1871$, $0.0117$, $4.50001$, $25.8553$, $0.0915206$ and $193.994$ was computed by a python3 program with integer arithmetic that follows the pseudocode, and compared with the exact value as a fraction.

Node: 4.2.3-ex-hand-dadd · Lean: not yet stated

*Explanation.* Only $0.0117$ is exact. The other five results differ from the exact value by less than one unit of their last place: $71.1871$ by $0.74$ units, $4.50001$ by $0.9$, $25.8553$ by $0.07$, $0.0915206$ by $0.95$ and $193.994$ by $0.18$. The guard digit of Algorithm C4.4.2.3.5 matters in the fifth run. Without it the routine returns $0.0915200$, which is $6.95$ units low, because the normalization shifts a zero into a digit that was never computed.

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
| 4.2.3-9 | 42 | M | K7 | not yet stated | X2, Exercise 4.2.3-9 |

Rows marked K1 ask for a proof, K2 for a decision, K3 for a value, K6 for a program and K7 for an analysis. Exercises 4.2.3-2 to 4.2.3-6 refer to the MIX subroutines of the book and need the listings of the book.

### Lean

The project tamnd/taocp-lean has no file for Section 4.2.3: its folder of problems holds only the sections of Volume 1. No double-length number is stated in Lean here. The identities and the hand runs of this chapter are checked by a python3 program with exact integer and rational arithmetic, not by a proof assistant.

### Notes and history

**The pair $(w,r)$ as a double-length number.** Theorem C4.4.2.2.13 gives, for $b=2$ and $|u|\ge|v|$, floats $w=u\oplus v$ and $r=(u\ominus w)\oplus v$ with $w+r=u+v$ exactly, and by Theorem C4.4.2.2.6 the error $|r|$ is at most $2^{-p}|u+v|$. So the pair $(w,r)$ holds the sum in about $2p$ digits, and it is made of two single-length floats with only single-length operations. T. J. Dekker proposed in 1971 to do the whole double-precision arithmetic with single-precision floating binary operations in this way. The exponent range stays that of single precision. Exercise 4.2.3-9 states his rule for adding two such pairs and asks, as a project rated M42, how accurate and how fast it is when pairs of pairs are used for quadruple precision.

Node: 4.2.3-note-dekker · Lean: not yet stated

**History.** The book remarks that the first edition of the section dates from the 1960s, and that later machines made double precision less necessary than it was. It says that a fourth edition would rename Section 4.2.1 as "Normalized Calculations" and replace this section by a discussion of exceptional numbers: the subnormal numbers, the infinities and the NaNs of the standard IEEE 754. For the extension of the methods to a fraction of three words the book cites Ikebe, 1965.
