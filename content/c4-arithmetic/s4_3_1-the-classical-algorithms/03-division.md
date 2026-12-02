---
title: Division
follows: "4.3.1"
nodes: [4.3.1-(2), Theorem 4.3.1A, Theorem 4.3.1B, 4.3.1-lem-scaling, 4.3.1-lem-second-place, Algorithm 4.3.1D, Program 4.3.1D]
sources: [Knu97]
reads_with: []
requires: [P2, C4.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Division

### Overview

Long division of an $(m+n)$-place integer by an $n$-place integer finds one quotient place at a time, and each place needs a guess, a multiplication, a subtraction and sometimes a repair. The guess may use only the two leading places of the running remainder and the leading place of the divisor, so that it costs one division of a two-place number by a one-place number. The questions are how good such a guess is, and what to do when it is not good enough. A scaling of both numbers makes the guess nearly exact, a test with the next place of the divisor makes it exact up to one, and a rare addition repairs the last case. The section proves each of these claims, assembles the algorithm, runs it by hand on two inputs, and gives a MIX program for its inner loop.

### The ideas

Let $U$ be the current remainder window, an integer of $n+1$ places with $U<bV$, where $V$ is the divisor. The next quotient place is $q=\lfloor U/V\rfloor$, which lies in $0,\ldots,b-1$, and $U-qV$ is the new remainder, below $V$. To find $q$ without dividing by all of $V$, write $U=(u_nu_{n-1}\ldots u_0)_b$ and $V=(v_{n-1}\ldots v_0)_b$ with $v_{n-1}\ne0$, and guess
$$\hat q=\min\Bigl(\Bigl\lfloor\frac{u_nb+u_{n-1}}{v_{n-1}}\Bigr\rfloor,\;b-1\Bigr).$$
The guess never undershoots (Theorem 4.3.1A), but it can overshoot by a lot when $v_{n-1}$ is small, because the divisor is then known only to a coarse relative accuracy. When $v_{n-1}\ge\lfloor b/2\rfloor$ the overshoot is at most $2$ (Theorem 4.3.1B).

So the divisor should be made large at the top. Multiply $U$ and $V$ by $d=\lfloor b/(v_{n-1}+1)\rfloor$. The quotient does not change, and the new leading place of the divisor is at least $\lfloor b/2\rfloor$, so the guess is always good. A second test, with the next place of the divisor, brings the error down to at most one. A last guess that is one too large is rare; it shows when the multiply-subtract step gives a negative number, and one addition of $V$ repairs it.

### Definitions, results and proofs

The guess has to be named before its quality can be stated.

**Definition C4.4.3.1.11 (the estimate of a quotient place, TAOCP eq. 4.3.1-(2)).** With $U$ and $V$ as above and $U<bV$, put $q=\lfloor U/V\rfloor$ and $\hat q=\min(\lfloor(u_nb+u_{n-1})/v_{n-1}\rfloor,\,b-1)$.

Node: 4.3.1-(2) · Lean: `TAOCP.S4_3_1.qhat`

The condition $U<bV$ gives $q\le b-1$. The numerator $x=u_nb+u_{n-1}$ is the number formed by the two leading places of $U$, and it equals $\lfloor U/b^{n-1}\rfloor$. The estimate is the quotient of $x$ by the leading place $w=v_{n-1}$ of $V$, cut at $b-1$.

Take $b=10$ and $n=3$. For $V=665$ and $U=5000$ the places of $U$ are $u_3u_2u_1u_0=5,0,0,0$, so $x=50$, $w=6$, $\hat q=\min(8,9)=8$, and $q=\lfloor5000/665\rfloor=7$; the guess is one too large. For $V=199$ and $U=900$ the places are $0,9,0,0$, so $x=9$, $w=1$, $\hat q=9$, and $q=\lfloor900/199\rfloor=4$. Here the guess is too large by $5$, because $w=1$ is small, and this is the case that scaling is meant to cure.

**Theorem C4.4.3.1.12 (the estimate never undershoots, TAOCP Theorem 4.3.1A).** In the setting of the definition, $\hat q\ge q$.

Node: Theorem 4.3.1A · Lean: `TAOCP.S4_3_1.quot_le_qhat`

The idea is that replacing $U$ by its leading places and $V$ by its leading place can only make the quotient larger. The proof is by contradiction, where the book bounds $u-\hat qv$ from above directly with the same two facts.

*Proof.* If $\hat q=b-1$, then $q\le b-1=\hat q$. Otherwise $\hat q=\lfloor x/w\rfloor$. Suppose $q\ge\hat q+1$. Then $U\ge(\hat q+1)V\ge(\hat q+1)\,w\,b^{n-1}$. Also $U<(x+1)b^{n-1}$, since $x=\lfloor U/b^{n-1}\rfloor$. Together, $(\hat q+1)w<x+1$, so $(\hat q+1)w\le x$ and $\hat q+1\le x/w$. Since $\hat q+1$ is an integer, $\hat q+1\le\lfloor x/w\rfloor=\hat q$, a contradiction. $\square$

An estimate that is never too small is useful, because the only repair needed is a decrease. How far it can fall short of being exact is the next question.

**Theorem C4.4.3.1.13 (the estimate after scaling, TAOCP Theorem 4.3.1B).** If in addition $v_{n-1}\ge\lfloor b/2\rfloor$, then $\hat q-2\le q\le\hat q$.

Node: Theorem 4.3.1B · Lean: `TAOCP.S4_3_1.trial_quotient_bounds`

The proof compares $\hat q$ with a lower estimate $\lfloor x/(w+1)\rfloor$, which uses the largest value that $V$ can have given its leading place; the book bounds $\hat q-q$ through the ratio $u/(v-b^{n-1})$ instead. The upper bound is Theorem 4.3.1A.

*Proof.* For the lower bound let $k=\lfloor x/(w+1)\rfloor$. From $V<(w+1)b^{n-1}$ and $U\ge x\,b^{n-1}$ it follows that $U/V>x/(w+1)\ge k$, so $q\ge k$. Suppose $\hat q\ge k+3$. From $\hat q\le\lfloor x/w\rfloor$ it follows that $x\ge\hat qw\ge(k+3)w$. From $k=\lfloor x/(w+1)\rfloor$ it follows that $x\le(k+1)(w+1)-1$. Together, $(k+3)w\le(k+1)(w+1)-1=kw+k+w$, so $2w\le k$. But $k\le\hat q-3\le b-4$. So $2w\le b-4$, and $w\le b/2-2<\lfloor b/2\rfloor$, which contradicts the assumption. Hence $\hat q\le k+2\le q+2$. $\square$

In the second example above the leading place $w=1$ is below $\lfloor b/2\rfloor=5$, and the error $\hat q-q=5$ exceeds $2$. After the scaling of the next lemma, $d=\lfloor10/2\rfloor=5$, the same pair becomes $V'=995$, $U'=4500$, with $x=45$, $w=9$, $\hat q=\min(5,9)=5$, and $q=\lfloor4500/995\rfloor=4$. The error is $1$, within the bound of the theorem.

It remains to show that a scaling factor with this effect always exists.

**Lemma C4.4.3.1.14 (the scaling, TAOCP exercise 4.3.1-23).** Let $V$ have $n$ places with $w=v_{n-1}\ge1$ and let $d=\lfloor b/(w+1)\rfloor$. Then $dV$ has $n$ places, and its leading place is at least $\lfloor b/2\rfloor$.

Node: 4.3.1-lem-scaling · Lean: `TAOCP.S4_3_1.normalize_bounds`

The factor $d$ is the largest one that keeps $dV$ within $n$ places, so it makes the leading place as large as possible; the claim is that this is at least $\lfloor b/2\rfloor$. The book leaves the proof to Exercise 4.3.1-23, and the proof below is the handbook's own.

*Proof.* From $d(w+1)\le b$ it follows that $dV<d(w+1)b^{n-1}\le b^n$. The leading place of $dV$ is at least $dw$, since $V\ge wb^{n-1}$. Put $h=\lfloor b/2\rfloor$. If $w\ge h$, then $dw\ge w\ge h$, because $d\ge1$. If $w\le h-1$, suppose $dw\le h-1$. Then $d\le(h-1)/w$. Also $d+1>b/(w+1)$ by the floor, and $b\ge2h$. So $(h-1+w)(w+1)>wb\ge2hw$. Expanding, $w^2-hw+h-1>0$, which is $(w-1)(w-h+1)>0$. For $1\le w\le h-1$ the first factor is $\ge0$ and the second is $\le0$, so the product is not positive. This is a contradiction, so $dw\ge h$. $\square$

For $b=10$ and $V=101$, $w=1$ and $d=5$, and $dV=505$ with leading place $5=\lfloor10/2\rfloor$, so the bound is attained. For $V=133$, $d=\lfloor10/2\rfloor=5$ and $dV=665$.

Scaling makes the error at most $2$. A cheap test with the next place of the divisor removes most of what is left.

**Lemma C4.4.3.1.15 (the test with the second place, TAOCP exercises 4.3.1-19 and 4.3.1-20).** Let $V$ satisfy $w\ge\lfloor b/2\rfloor$, let $U<bV$, let $x=u_nb+u_{n-1}$, and let $\hat r=x-\hat qw$ for a trial value $\hat q\le b-1$. (a) If $\hat q\,v_{n-2}>b\hat r+u_{n-2}$, then $q<\hat q$. (b) If $\hat q\,v_{n-2}\le b\hat r+u_{n-2}$, or $\hat r\ge b$, then $q\ge\hat q-1$.

Node: 4.3.1-lem-second-place · Lean: `TAOCP.S4_3_1.quot_lt_of_test`, `TAOCP.S4_3_1.trial_eq_or_succ`

Part (a) compares $\hat q$ times the two leading places of $V$ with the three leading places of $U$, which is a sharper version of the same estimate and so can detect an overshoot. The book leaves the two parts to Exercises 4.3.1-19 and 4.3.1-20, and the proofs here are the handbook's own.

*Proof.* (a) Put $V_2=wb+v_{n-2}$ and $U_3=xb+u_{n-2}$, the numbers of the two and three leading places. The hypothesis, with $\hat qw=x-\hat r$, gives $\hat qV_2=b(x-\hat r)+\hat qv_{n-2}>bx+u_{n-2}=U_3$, so $\hat qV_2\ge U_3+1$. Then $\hat qV\ge\hat qV_2b^{n-2}\ge(U_3+1)b^{n-2}>U$, since $U<(U_3+1)b^{n-2}$. So $q<\hat q$. (b) If $\hat r\ge b$, then $x=\hat qw+\hat r\ge\hat qw+b$, and $x/(w+1)\ge(\hat qw+b)/(w+1)=\hat q+(b-\hat q)/(w+1)>\hat q$ since $\hat q<b$. As $U/V>x/(w+1)$ (from the proof of Theorem 4.3.1B), $q\ge\hat q$. If $\hat q\,v_{n-2}\le b\hat r+u_{n-2}$ then $\hat qV_2\le U_3$. From $V<(V_2+1)b^{n-2}$ it follows that $\hat qV<\hat qV_2b^{n-2}+\hat qb^{n-2}\le U_3b^{n-2}+\hat qb^{n-2}\le U+\hat qb^{n-2}$. So $U>\hat qV-\hat qb^{n-2}$, and $U/V>\hat q-\hat qb^{n-2}/V\ge\hat q-\hat q/(wb)>\hat q-1$, because $V\ge wb^{n-1}$ and $\hat q<b$ and $w\ge1$. Hence $q\ge\hat q-1$. $\square$

The two parts together give a procedure. Start from the estimate $\hat q$ of the definition. While $\hat r<b$ and $\hat q\,v_{n-2}>b\hat r+u_{n-2}$, replace $\hat q$ by $\hat q-1$ and $\hat r$ by $\hat r+w$. By Theorem 4.3.1A and part (a), the value never drops below $q$. When the loop ends, part (b) gives $q\le\hat q\le q+1$, and with $w\ge\lfloor b/2\rfloor$ the loop runs at most twice, by Theorem 4.3.1B. The reader can test this for small cases by listing all $V$ with $w\ge\lfloor b/2\rfloor$ and all $U<bV$: for $(b,n)=(2,3),(3,3),(4,3),(5,3),(6,3),(7,3),(3,4)$ the loop always ends with $q\le\hat q\le q+1$, and Theorems 4.3.1A and 4.3.1B hold before it.

### Algorithms and programs

**Algorithm C4.4.3.1.16 (long division with scaling and a corrected trial quotient, TAOCP Algorithm 4.3.1D).** Input: $u=(u_{m+n-1}\ldots u_0)_b$ and $v=(v_{n-1}\ldots v_0)_b$ with $n\ge2$ and $v_{n-1}\ne0$. Output: the quotient $q=(q_m\ldots q_0)_b$ and the remainder $r$ of $n$ places with $u=qv+r$, $0\le r<v$. (For $n=1$ use short division, Exercise 4.3.1-16.)

Node: Algorithm 4.3.1D · Lean: not yet stated

Scale both numbers by $d$, and keep a window of $n+1$ places that slides from the top of $u'$ down. At each window, guess $\hat q$ and refine it by the test of the second place, multiply and subtract, and in the rare event of a negative result add the divisor back. At the end, divide the low $n$ places by $d$.

```text
d  <- floor(b / (v[n-1] + 1))
u' <- d*u  (m+n+1 places, u'[m+n] may be 0)
v' <- d*v  (n places)
for j from m down to 0:
    x  <- u'[j+n]*b + u'[j+n-1]
    qh <- min(floor(x / v'[n-1]), b-1)
    rh <- x - qh*v'[n-1]
    while rh < b and qh*v'[n-2] > b*rh + u'[j+n-2]:
        qh <- qh - 1
        rh <- rh + v'[n-1]
    t <- (u'[j+n] ... u'[j]) - qh*v'
    if t < 0:                         # then qh was one too large
        qh <- qh - 1
        t  <- t + v'
    (u'[j+n] ... u'[j]) <- t
    q[j] <- qh
r <- (u'[n-1] ... u'[0]) / d       # exact short division
```

The first run shows the test with the second place at work. Take $b=10$, $u=10000$ and $v=133$, so $m=2$ and $n=3$. Then $d=\lfloor10/2\rfloor=5$, $u'=050000$ (places $u'_5\ldots u'_0=0,5,0,0,0,0$) and $v'=665$.

| $j$ | window | $x$ | first $\hat q$, $\hat r$ | test $\hat q\cdot6>10\hat r+u'_{j+1}$ | final $\hat q$ | window minus $\hat q\cdot665$ |
|---|---|---|---|---|---|---|
| 2 | 0500 | 5 | 0, 5 | $0>50$: no | 0 | 0500 |
| 1 | 5000 | 50 | 8, 2 | $48>20$: yes, so $\hat q=7$, $\hat r=8$; $42>80$: no | 7 | 0345 |
| 0 | 3450 | 34 | 5, 4 | $30>45$: no | 5 | 0125 |

The window of the row $j$ is $u'_{j+3}u'_{j+2}u'_{j+1}u'_j$, taken after the result of the row above was stored. The quotient places are $q_2=0$, $q_1=7$, $q_0=5$. The last window leaves $125$ in the low three places, and $125/d=125/5=25=r$. So $10000=75\cdot133+25$, which is true since $75\cdot133=9975$. In the row $j=1$ the first guess $8$ was wrong, and the test with the second place corrected it, so the multiply-subtract step ran once and no add-back was needed.

The second run needs the add-back, which is the case that the test cannot catch when the divisor has a zero next place. Take $b=10$, $u=13010$ and $v=1001$, so $m=1$ and $n=4$. Then $d=\lfloor10/2\rfloor=5$, $u'=065050$ (places $u'_5\ldots u'_0=0,6,5,0,5,0$) and $v'=5005$, with $v'_3=5$ and $v'_2=0$.

| $j$ | window | $x$ | first $\hat q$, $\hat r$ | test $\hat q\cdot0>10\hat r+u'_{j+2}$ | window minus $\hat q\cdot5005$ | repair | $q_j$ |
|---|---|---|---|---|---|---|---|
| 1 | 06505 | 6 | 1, 1 | $0>15$: no | 01500 | none | 1 |
| 0 | 15000 | 15 | 3, 0 | $0>0$: no | $-15$ | add $5005$: 04990 | 2 |

In the row $j=0$ the test with the second place cannot help, because $v'_2=0$. The trial value $3$ is one too large: $3\cdot5005=15015$ exceeds the window $15000$. A machine with five places holds the negative result as $10^5-15=99985$, and the sum $99985+5005=104990$ loses its carry and leaves $04990$. So $q_0=2$, and $r=4990/5=998$. Indeed $12\cdot1001+998=12012+998=13010$.

The add-back is uncommon. For $b=8$, $n=3$, $m=1$, take every $v$ with $64\le v<512$ and every $u$ with $v\le u<8^4$: there are $3412416$ quotient places in all, and $66912$ of them need the addition, which is $1.96\%$. The count can be reproduced by running the algorithm on all these pairs.

The invariant behind the algorithm is the one that makes each window a legal input for the theorems above. The window before the step $j$ is $U_j=(u'_{j+n}\ldots u'_j)_b$, and the number formed by its top $n$ places is below $v'$, so $U_j<bv'$. At $j=m$ this holds: $\lfloor u'/b^{m+1}\rfloor<d\,b^{n-1}\le dv=v'$. Under the invariant, Theorems 4.3.1A and 4.3.1B and the two lemmas apply, because $v'_{n-1}\ge\lfloor b/2\rfloor$, so after the `while` loop $q_j\le\hat q\le q_j+1$ for the true $q_j=\lfloor U_j/v'\rfloor$. If $\hat q=q_j$, the subtraction gives $U_j-q_jv'\in[0,v')$. If $\hat q=q_j+1$, the subtraction gives a negative number, and the repair gives $U_j-q_jv'$. In both cases the new window has the top place $0$ and its low $n$ places are below $v'$, which is the invariant for $j-1$ after the shift. At the end $u'=q\,v'+r'$ with $r'<v'$ and $u'=du$, $v'=dv$, so $u=qv+r'/d$ with $r'/d<v$, and $d\mid r'$ since $d\mid u'$ and $d\mid v'$.

The scaling costs $O(m+n)$ and each of the $m+1$ steps costs $O(n)$ for the multiply-subtract, with the guess in $O(1)$ and $O(1)$ more if the loop runs. So the time is $O((m+1)n)$ one-place operations, the same order as the product of the quotient with the divisor. The add-back adds $O(n)$ and is rare.

The multiply-subtract step is the inner loop and the place where a machine program matters most.

**Program C4.4.3.1.17 (the multiply-subtract step, TAOCP Program 4.3.1D).** The inner loop of the algorithm: subtract $\hat q\cdot v'$ from the window starting at the place $j$ of $u'$, with a borrow that is absorbed.

Node: Program 4.3.1D · Lean: not yet stated

The array $U$ holds $u'$ and $V$ holds $v'$ with $V+n=0$ (an extra zero place). QHAT holds $\hat q$, WM1 holds $b-1$ and CARRY is a scratch word. The register I2 holds $j$ on entry. Register I1 runs from $-n$ and I3 equals $i+j$. At LOOP, CARRY holds the number carried to the place $i+j$, which is the high part of $\hat qv'_{i-1}$ plus the borrow. After the loop CARRY is $1$ if the whole window turned negative, and $0$ otherwise.

```text
START  ENN1  N          I1 <- -n
       ENT3  0,2        I3 <- j
       STZ   CARRY      carry <- 0
LOOP   LDA   V+N,1      A <- v'[i]       (i runs 0..n, with v'[n] = 0)
       MUL   QHAT       rAX <- qhat * v'[i]
       SLC   5          A <- low part, X <- high part
       ADD   CARRY      A <- low + carry
       JNOV  *+2
       INCX  1          wrapped: high part + 1
       SUB   U,3        A <- low + carry - u'[i+j]
       JANP  DIG        if A <= 0 there is no borrow
       SUB   WM1        A <- A - (b-1)
       DECA  1          A <- A - b  (a borrow: the digit is u' - A + b)
       INCX  1          the high part gets the borrow
DIG    STA   U,3(1:5)   u'[i+j] <- |A|
       STX   CARRY
       INC1  1
       INC3  1
       J1NP  LOOP
```

A pass costs $2+10+2+2+1+2+1+2+2+1+1+1=27$ cycles, plus $1$ for each wrap (`INCX` after `JNOV`), plus $4$ for each borrow (`SUB WM1`, `DECA`, `INCX`). The set-up costs $4$ cycles (`ENN1`, `ENT3`, and `STZ` with $2$). With $K$ wraps and $B$ borrows over the $n+1$ passes the time is $T=4+27(n+1)+K+4B$.

To trace the program, take byte size $100$, $b=10^{10}$, $n=2$, $j=0$ in I2, $\hat q=b-1$ and WM1 $=b-1$, with $u'=(u'_0,u'_1,u'_2)=(3,2,7)$ and $v'=(v'_0,v'_1,v'_2)=(9999999999,5,0)$. The window $7b^2+2b+3$ minus $(b-1)(6b-1)$ is $b^2+9b+2$, so the program leaves $(u'_0,u'_1,u'_2)=(2,9,1)$ with CARRY $=0$. Place by place, $(b-1)^2=(b-2)b+1$ gives the digit $2$ with high part $b-2$; then $5(b-1)=4b+(b-5)$ plus the carry $b-2$ wraps (one wrap) and the digit $2$ is subtracted with a borrow (one borrow), giving the digit $9$; the last place gives $1$. So $K=1$, $B=1$ and $T=4+81+1+4=90$.

### The exercises

Exercise 4.3.1-16 on short division, and Exercises 4.3.1-17 to 4.3.1-21 on the proofs behind the two lemmas and on the rarity of a wrong final guess, are the best test of this file; Exercise 4.3.1-22 asks for an example of the add-back, as in the second run above. Exercise 4.3.1-23 is the inequality for the scaling factor, and 4.3.1-24 asks for the probability that the scaling factor is $1$. Exercises 4.3.1-25 and 4.3.1-26 are MIX routines for the scaling and the unscaling, and 4.3.1-27 is the divisibility of the remainder by $d$. Exercise 4.3.1-29 is a claim about the top place of the window and 4.3.1-30 divides in place. Exercises 4.3.1-28, 4.3.1-31 to 4.3.1-33 and 4.3.1-40 lead further: a division method of Svoboda, balanced ternary, the radix $2i$, square roots and exact division. The table of all $43$ exercises of Section 4.3.1 is in the last file of this chapter.

### Lean

The Lean file models the divisor and dividend by their leading digits and a tail of $k$ digits, with the quotient taken over the integers. It proves Theorems 4.3.1A and 4.3.1B as stated, short division correct (Exercise 4.3.1-16), and Exercises 4.3.1-17 to 4.3.1-21 on the trial quotient. The scaling lemma is covered only in part: the file proves the inequality $\lfloor b/2\rfloor\le vd<(v+1)d\le b$ for a single place $v$ (Exercise 4.3.1-23), and not the statement about $dV$ with $n$ places. The test with the second place is proved as part (a), and as the case of part (b) without the condition $\hat r\ge b$. Algorithm C4.4.3.1.16 as a whole, with its scaling and add-back steps, and the MIX program are not formalized.

### Notes and history

The scaling is known as normalization of the divisor. The test with the second place makes the repair rare: the book bounds its chance by a quantity of the order $2/b$ (Exercise 4.3.1-21), and the share $1.96\%$ of the count above is for $b=8$ and those small sizes only. Theorems 4.3.1A and 4.3.1B are due to D. A. Pope and M. L. Stein (1960). The MIX routine here covers the multiply-subtract step only; the printed Program D also has the trial quotient, the add-back and the loop on $j$, and the routines for scaling and unscaling are Exercises 4.3.1-25 and 4.3.1-26. For very long numbers the division goes faster through the reciprocal by Newton's iteration and the fast products of Section 4.3.3.
