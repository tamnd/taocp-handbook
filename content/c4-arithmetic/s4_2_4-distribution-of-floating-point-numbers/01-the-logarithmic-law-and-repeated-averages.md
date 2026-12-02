---
title: The logarithmic law and repeated averages
follows: "4.2.4"
nodes: [4.2.4-table-1, 4.2.4-(1), 4.2.4-law-log, 4.2.4-ex-leading-one, 4.2.4-(2), 4.2.4-(4), 4.2.4-(6), 4.2.4-(8), Lemma 4.2.4Q, 4.2.4-(19), 4.2.4-(25), Theorem 4.2.4F, 4.2.4-ex-pm-table, 4.2.4-note-literature]
sources: [Knu97]
reads_with: []
requires: [P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The logarithmic law and repeated averages

### Overview

Write a positive number as $10^e f$ with $1\le f<10$. The number $f$ is the leading part and its first digit is the leading digit. A program that works on measured data, on factorials or on the results of earlier computations does not meet all leading digits equally often: the digit $d$ leads with the frequency $\log_{10}(1+1/d)$, so the digit $1$ leads in $30.1$ cases in a hundred and the digit $9$ in $4.6$. This is the logarithmic law, and Section 4.2.4 uses it to price floating point arithmetic, since the number of left shifts in a normalization, the chance of a fraction overflow and the loss of accuracy in a product all depend on it.

The law has to be earned, because it cannot be a probability on the integers. The plan is to derive it from two assumptions, to see why neither can be a true probability, and then to prove the result that repairs the gap: the averages of the averages of the indicator of "leading part below $r$" approach $\log_{10}r$. Exercises 4.2.4-1 to 4.2.4-20 belong to the section.

### The ideas

The logarithm is the right scale. The leading part $f$ of $u$ satisfies $\log_{10}f=(\log_{10}u)\bmod 1$, and a flat spread of $\log_{10}f$ over $[0,1)$ is the logarithmic law. The numbers $2^n$ show it at once: $\log_{10}2$ is irrational, so the fractional parts of $n\log_{10}2$ spread evenly, and the leading digits follow the law.

A change of unit must not matter. Data in meters and in feet should have the same law, and if the law of the leading part does not change when every number is multiplied by a constant, the law is logarithmic.

The integers, however, have no flat limit. The average of $[\text{leading part}<r]$ over the first $N$ integers rises and falls as $N$ grows from $10^n$ to $10^{n+1}$, so it has no limit. Averaging again smooths the swing; after a few rounds it is a few percent, and in the limit it vanishes.

Two tables in the book list exponent differences and shifts measured in real programs. They are data and not theorems. A model in which the fractions follow the logarithmic law predicts some of the same quantities, so a table computed from the model stands here in place of the measurements.

### Definitions, results and proofs

The measurements come first, because they are what the law has to explain.

**Observed data and a model (TAOCP Tables 4.2.4-1 and 4.2.4-2).** D. W. Sweeney traced every floating addition and subtraction in six large numerical programs, more than $250{,}000$ operations in all, and published the counts in 1965. About one instruction in ten of those programs was an addition or a subtraction. One operand was zero in about $9$ percent of the cases, and the result was zero in about $1.4$ percent. The book's tables give the observed frequencies of the exponent difference $d=|e_u-e_v|$ for the bases $2$, $10$, $16$ and $64$, and of the normalization shifts. The average number of left shifts was about $0.9$ for base $2$, about $0.2$ for the bases $10$ and $16$, and about $0.1$ for base $64$.

The logarithmic law predicts the same quantities. Take two operands whose fractions $f_u$ and $f_v$ in $[1/b,1)$ are independent and follow the law in base $b$, so that $\log_bf$ is uniform on $[-1,0)$. Let the exponents differ by $d$, and ignore rounding. With equal signs the sum needs a right shift when $f_u+b^{-d}f_v\ge1$. With opposite signs and $d=0$ the difference needs $k$ left shifts when $b^{-k-1}\le|f_u-f_v|<b^{-k}$. Numerical integration gives these probabilities, and a seeded sample of $200{,}000$ pairs agrees with it.

| $b$ | $\log_b2$ | right shift, $d=0$ | $d=1$ | $d=2$ | left shifts $0$ | $1$ | $2$ | $\ge3$ | mean |
|---|---|---|---|---|---|---|---|---|---|
| $2$ | $1.0000$ | $1.0000$ | $0.6548$ | $0.2883$ | $0.0000$ | $0.2475$ | $0.3080$ | $0.4444$ | $2.691$ |
| $10$ | $0.3010$ | $0.2715$ | $0.0175$ | $0.0017$ | $0.7285$ | $0.2385$ | $0.0297$ | $0.0034$ | $0.308$ |
| $16$ | $0.2500$ | $0.1975$ | $0.0078$ | $0.0005$ | $0.8025$ | $0.1825$ | $0.0140$ | $0.0010$ | $0.213$ |
| $64$ | $0.1667$ | $0.0933$ | $0.0009$ | $0.0000$ | $0.9067$ | $0.0915$ | $0.0017$ | $0.0000$ | $0.095$ |

Node: 4.2.4-table-1 · Lean: not yet stated

The column $\log_b2$ is the chance that the leading digit in base $b$ is $1$, and the last five columns are for opposite signs with $d=0$, the case that needs the most left shifts. The table explains why a right shift is rare for the large bases unless $d=0$, and why base $2$ needs many more left shifts than base $64$. The measured averages lie below the last column because they include cases with equal signs or with $d>0$. Exercise 4.2.4-14 asks for the chance of a right shift as a formula in the frequencies of the exponent differences.

The model is only as good as the law, so the law itself comes next. The first step turns a question about digits into a question about a logarithm.

**Theorem C4.4.2.4.1 (the leading digit by the logarithm, TAOCP eq. 4.2.4-(1)).** Let $u>0$ and let $d$ be an integer with $1\le d\le10$. The leading digit of $u$ is less than $d$ if and only if $(\log_{10}u)\bmod 1<\log_{10}d$.

Node: 4.2.4-(1) · Lean: not yet stated

*Proof.* Write $u=10^ef$ with $1\le f<10$. Then $\log_{10}u=e+\log_{10}f$ and $0\le\log_{10}f<1$, so $(\log_{10}u)\bmod 1=\log_{10}f$. The leading digit of $u$ is $\lfloor f\rfloor$, and $\lfloor f\rfloor<d$ if and only if $f<d$, since $d$ is an integer. Last, $f<d$ if and only if $\log_{10}f<\log_{10}d$, because $\log_{10}$ increases. $\square$

Any rule that makes the fractional part of the logarithm flat therefore fixes the distribution of the digits. For $u=0.0472$, the logarithm is $-1.3261$ to four places and $(\log_{10}u)\bmod 1=0.6739$. This lies between $\log_{10}4=0.6021$ and $\log_{10}5=0.6990$, so the leading digit is at least $4$ and less than $5$, and it is $4$.

**Theorem C4.4.2.4.2 (the logarithmic law, TAOCP Section 4.2.4B).** Suppose that $(\log_{10}u)\bmod 1$ is uniform on $[0,1)$. Then $\Pr(\text{leading digit}=d)=\log_{10}(1+1/d)$ for $d=1,\dots,9$, and $\Pr(10^{(\log_{10}u)\bmod 1}<r)=\log_{10}r$ for $1\le r\le10$.

Node: 4.2.4-law-log · Lean: not yet stated

*Proof.* By Theorem C4.4.2.4.1 the leading digit is less than $d$ with the probability $\log_{10}d$, the length of the interval from $0$ to $\log_{10}d$. So the digit equals $d$ with the probability $\log_{10}(d+1)-\log_{10}d=\log_{10}(1+1/d)$. The second claim says that $\log_{10}f<\log_{10}r$ has the probability $\log_{10}r$. $\square$

The nine probabilities add to $\log_{10}10=1$, and they fall from $0.3010$ at $d=1$ to $0.0458$ at $d=9$. The probability that the leading digit is $1$ or $2$ is $\log_{10}3=0.4771$, and the probability that it is at least $5$ is $1-\log_{10}5=0.3010$, so a single digit, the $1$, leads as often as the five digits $5$ to $9$ together.

Do real sequences obey the law? A direct count can say, and it also shows where the law fails.

**Example C4.4.2.4.3 (leading digits of powers and other sequences).** Count the leading digits of $2^n$ for $1\le n\le1000$. The counts for the digits $1$ to $9$ are $301,176,125,97,79,69,56,52,45$, and the law predicts $301.0,176.1,124.9,96.9,79.2,66.9,58.0,51.2,45.8$. Count the digit $1$ among $n=1,\dots,100$: it leads in $28$ of the numbers $3^n$, in $30$ of the numbers $7^n$ and in $32$ of the Catalan numbers $\frac1{n+1}\binom{2n}n$, where the law predicts $30.1$. The numbers $n^n$ for $n\le100$ do not fit: the digit $1$ leads $39$ times and the digit $9$ never.

Node: 4.2.4-ex-leading-one · Lean: not yet stated

The digits come from exact integers in base $10$, so no rounding enters, and the counts for $2^n$ differ from the law by at most $2.1$ in a thousand. For $2^n$, $3^n$ and $7^n$ the law holds in the limit because $\log_{10}2$, $\log_{10}3$ and $\log_{10}7$ are irrational, so the fractional parts of $n\log_{10}c$ are equidistributed. For a hundred terms a difference of two from $30.1$ is small: a random sample of $100$ draws with the chance $0.301$ has a standard deviation of $\sqrt{100\cdot0.301\cdot0.699}=4.6$. The numbers $n^n$ show that a fast-growing sequence need not follow the law over a short range. For them $\log_{10}n^n=n\log_{10}n$ changes only slowly from one term to the next, so the fractional parts come in runs and do not spread evenly over a hundred terms.

The second argument for the law asks what a law of leading parts must satisfy if it does not depend on the unit of measurement.

**Theorem C4.4.2.4.4 (invariance under a change of scale, TAOCP eqs. 4.2.4-(2) and (3)).** Let $X=(\log_{10}u)\bmod 1$ for a random positive $u$, and suppose the law of $X$ has a distribution function $G$ with $G(a)=\Pr(X<a)$. If for every $c>0$ the number $cu$ has the same law of $X$ as $u$, then $G(a)=a$ on $[0,1]$. So the leading part $f$ has $\Pr(f<r)=\log_{10}r$.

Node: 4.2.4-(2) · Lean: not yet stated

The idea is that multiplying by a constant slides $X$ around the circle $[0,1)$, so invariance says that the probability of an arc depends only on its length; an additive equation then forces a linear function.

*Proof.* Multiplying $u$ by $c=10^t$ with $0\le t<1$ replaces $X$ by $(X+t)\bmod 1$. Fix $a$ and $b$ with $a+b\le1$ and take $t=1-a$. Then $(X+t)\bmod 1\in[0,b)$ holds when $X\in[a,a+b)$ and only then, so $\Pr(a\le X<a+b)=\Pr(X'<b)$ with $X'$ distributed as $X$. So $G(a+b)-G(a)=G(b)$. Also $G(0)=0$ and $G(1)=1$, and $G$ does not decrease. A nondecreasing solution of $G(a+b)=G(a)+G(b)$ on $[0,1]$ is linear: by induction $G(k/q)=kG(1/q)$ and $G(1/q)=1/q$, which fixes $G$ at the rationals, and monotony fixes it everywhere. So $G(a)=a$. $\square$

A law that depended on the unit would be an accident of the unit, and the theorem says that only one law passes the test. The book argues with the function $p(r)=\Pr(10f\le r)$ extended by $p(10^nr)=p(r)+n$, derives $p(rd)=p(r)+p(d)$, and then needs continuity; the proof above works with $G$ on intervals instead, and needs only that $G$ does not decrease, which every distribution function satisfies. A scale factor of $2$, for instance, moves $X$ by $\log_{10}2=0.30103$. It maps the numbers of leading digit $1$, those with $X<0.30103$, onto those with $0.30103\le X<0.60206$, which lead with $2$ or $3$. Under $G(a)=a$ both sets have the share $0.30103$, and indeed $\log_{10}4-\log_{10}2=\log_{10}2$.

Both arguments assume a probability, and for numbers that occur in real programs there is none to be had.

**The limit of the argument (TAOCP eqs. 4.2.4-(4) and (5)).** To make the argument a statement of probability, let $F(u)=\Pr(U\le u)$ for a random positive number $U$. Then $\Pr(10f_U\le r)$ is the sum of $F(10^mr)-F(10^m)$ over all integers $m$. The argument by scale asks that this sum be $\log_{10}r$. The same argument in base $b$ asks that the sum of $F(b^mr)-F(b^m)$ be $\log_br$ for $1<r\le b$. No distribution function $F$ meets this demand for every base $b\ge2$ at once, which is Exercise 4.2.4-7.

Node: 4.2.4-(4) · Lean: not yet stated

So the law can only be an approximation for real data, and the rest of the section avoids the difficulty by looking at the positive integers, with a limit of averages in place of a probability. The averages must be defined first.

**Definition C4.4.2.4.5 (repeated averages, TAOCP eqs. 4.2.4-(6), (7) and (9)).** Fix a real number $r$ with $1<r<10$. Let $P_0(n)=1$ if the leading part of the integer $n\ge1$ is less than $r$, and $P_0(n)=0$ otherwise. Put $P_{m+1}(n)=\frac1n\sum_{k=1}^{n}P_m(k)$ for $m\ge0$, and for a real $x\ge1$ put $P_m(x)=P_m(\lfloor x\rfloor)$.

Node: 4.2.4-(6) · Lean: not yet stated

The number $P_1(n)$ is the exact probability that a random integer from $1$ to $n$ has its leading part below $r$, the notion of Definition 3.5A of the book, and each further step averages the previous sequence. To see the first values, take $r=2$, so that $P_0(n)=1$ exactly when the leading digit of $n$ is $1$. The values of $P_0$ for $n=1,\dots,12$ are $1,0,0,0,0,0,0,0,0,1,1,1$. Then $P_1(10)=2/10$ and $P_1(12)=4/12$, and $P_2(3)=(1+1/2+1/3)/3=11/18$.

The first average already shows that no limit exists, and it shows how the values swing.

**Theorem C4.4.2.4.6 (limits of the first average, TAOCP eq. 4.2.4-(8)).** Let $1<r<10$ and $1\le s\le10$. Then $\lim_{n\to\infty}P_1(10^ns)=\frac1s\left(\frac{r-1}{9}+\min(s,r)-1\right)$. That is $1+\frac{r-10}{9s}$ for $s\le r$ and $\frac{10(r-1)}{9s}$ for $s\ge r$. In particular $P_1(n)$ has no limit.

Node: 4.2.4-(8) · Lean: not yet stated

The proof counts the good integers decade by decade; the full decades below $10^n$ give a geometric sum, and only the last, partial decade depends on $s$.

*Proof.* Let $N=\lfloor10^ns\rfloor$. Count the integers $k\le N$ with $P_0(k)=1$ by decade. In the decade $10^j\le k<10^{j+1}$ with $j<n$ the integers with leading part below $r$ are those with $k<10^jr$, and there are $\lceil10^jr\rceil-10^j=10^j(r-1)+\theta_j$ of them, with $0\le\theta_j<1$. These sum to $(r-1)(10^n-1)/9+O(n)$. In the last decade, from $10^n$ to $N$, the integers with $k<10^nr$ number $\min(N+1,\lceil10^nr\rceil)-10^n=10^n(\min(s,r)-1)+O(1)$. Divide the total by $N=10^ns+O(1)$ and let $n\to\infty$. The two cases of the formula are $\min(s,r)=s$ and $\min(s,r)=r$. For no limit: at $s=1$ the value is $(r-1)/9$, at $s=r$ it is $10(r-1)/(9r)$, and these differ because $1<r<10$. So $P_1$ has subsequences with two different limits. $\square$

The values of $P_1(n)$ at the points $10^ns$ swing between the two limits as $s$ goes from $1$ to $r$ to $10$; the calculation is credited to Franel, 1917. For $r=2$ the limit is $1/9=0.1111$ at $s=1$, $0.4074$ at $s=1.5$, $0.5556$ at $s=2$, $0.3704$ at $s=3$, $0.2222$ at $s=5$, $0.1587$ at $s=7$ and $0.1111$ at $s=10$. Direct computation of $P_1(10^5s)$ gives the same values to four places. The target $\log_{10}2=0.3010$ is far from most of them, and the swing, from $0.11$ to $0.56$, is large.

Averaging again should damp this swing, and the next lemma describes what the later averages do.

**Lemma C4.4.2.4.7 (the limits of the repeated averages, TAOCP Lemma Q).** Let $1<r<10$. Define $S_0(s)=1-[s>r]$ and, for $m\ge1$ and $1\le s\le10$, $S_m(s)=\frac1s\left(\frac19\int_1^{10}S_{m-1}(t)\,dt+\int_1^sS_{m-1}(t)\,dt\right)$. Then for every $m\ge1$ and every $\epsilon>0$ there is an $N$ such that $|P_m(10^ns)-S_m(s)|<\epsilon$ for all $n>N$ and all $1\le s\le10$. Each $S_m$ is continuous for $m\ge1$.

Node: Lemma 4.2.4Q · Lean: not yet stated

The proof follows B. J. Flehinger's plan. Split the average into decades: on the decade that starts at $10^j$ the terms follow the curve $S_{m-1}$, so their sum is a Riemann sum. The decades weigh $1,10,100,\ldots$, so the early ones, where the approximation is poor, do not count in the limit. The induction on $m$ then has three steps: each decade is close to an integral, the decades add up, and the division by $N$ turns the sum into the average.

*Proof.* First, $0\le S_m\le1$ for all $m$: this holds for $S_0$, and if $0\le S_{m-1}\le1$ then the recurrence gives $0\le sS_m(s)\le1+(s-1)=s$. Each $S_m$ with $m\ge1$ is continuous on $[1,10]$, because it is $1/s$ times a constant plus an integral of a bounded function.

For $m=1$ the recurrence gives $S_1(s)=\frac1s\left(\frac{r-1}9+\min(s,r)-1\right)$. This is the limit of Theorem C4.4.2.4.6, and the proof of that theorem shows $|P_1(10^ns)-S_1(s)|\le C\,n/10^n$ with a constant $C$ that does not depend on $s$.

Let $m\ge2$ and assume the claim for $m-1$. Put $\eta_j=\sup_{1\le t\le10}|P_{m-1}(10^jt)-S_{m-1}(t)|$, so $\eta_j\to0$. For $j\ge0$ and $1\le q\le10$ let $A_j(q)=10^{-j}\sum P_{m-1}(k)$ over the integers $k$ with $10^j\le k<10^jq$, and let $I(q)=\int_1^qS_{m-1}(t)\,dt$.

Each block is close to an integral. Write $k=10^jt$, so $t$ runs over a grid of step $h=10^{-j}$ in $[1,q)$, with at most $9\cdot10^j+1$ points. Replacing each $P_{m-1}(10^jt)$ by $S_{m-1}(t)$ changes $A_j(q)$ by at most $(9+h)\eta_j$. The sum $h\sum S_{m-1}(t)$ over the grid is a Riemann sum for $I(q)$. Let $\omega(h)$ be the largest change of $S_{m-1}$ over a distance $h$; it tends to $0$ because $S_{m-1}$ is uniformly continuous on $[1,10]$. Each grid cell contributes an error of at most $h\,\omega(h)$, and the last partial cell at most $h$. So $\delta_j=\sup_q|A_j(q)-I(q)|\le10\eta_j+9\,\omega(10^{-j})+10^{-j}$, and $\delta_j\to0$. Also $\delta_j\le D$ for one constant $D$, since $0\le A_j\le10$ and $0\le I\le9$.

Now add the blocks. Let $N=\lfloor10^ns\rfloor$. The integers from $1$ to $N$ are the full decades $[10^j,10^{j+1})$ for $j<n$ and the part $[10^n,N]$, which differs from $[10^n,10^ns)$ by at most one integer. So
$$NP_m(N)=\sum_{j<n}10^jA_j(10)+10^nA_n(s)+\theta,\qquad|\theta|\le1.$$
Replace each $A_j(10)$ by $I(10)$ and $A_n(s)$ by $I(s)$. Since $\sum_{j<n}10^j=(10^n-1)/9$, the result is $10^n\bigl(I(10)/9+I(s)\bigr)$ with an error of at most $E_n=\sum_{j\le n}10^j\delta_j+I(10)/9+1$. Given $\epsilon>0$ choose $J$ with $\delta_j<\epsilon$ for $j\ge J$. Then $E_n\le D\,10^J/9+\epsilon\,10^{n+1}/9+2$, so $E_n/10^n<2\epsilon$ for all large $n$.

Last, divide. Here $N=10^ns-\phi$ with $0\le\phi<1$ and $s\ge1$, so $N\ge10^n-1$. Then
$$\Bigl|P_m(10^ns)-S_m(s)\Bigr|\le\frac{E_n}N+\Bigl|\frac{10^n}N-\frac{10^n}{10^ns}\Bigr|\bigl(I(10)/9+I(s)\bigr),$$
and both terms are small for large $n$, whatever $s$ is: the first is below $3\epsilon$, and the second is at most $10\cdot\frac{10^n\phi}{N\,10^ns}\le10/N$. This proves the claim for $m$. $\square$

So $P_m(n)$ has no limit but follows the curve $S_m$ along the points $10^ns$, and since the curve is not flat for any finite $m$, no limit exists for any $m$. What remains is to show that the curves become flat as $m$ grows, which is Theorem C4.4.2.4.10. For $r=2$ direct computation gives $P_2(10^5s)=0.2414,0.2540,0.3126,0.3586,0.3287,0.2882,0.2414$ at $s=1,1.5,2,3,5,7,10$, and the recurrence gives $S_2(s)=0.2413,0.2540,0.3126,0.3586,0.3287,0.2882,0.2413$ at the same points.

To see the flattening, the recurrence for $S_m$ has to be solved. It splits into a smooth part and a part that jumps at $r$, and each has a closed form.

**Theorem C4.4.2.4.8 (closed forms, TAOCP eqs. 4.2.4-(19) and (22)).** Write $S_m=Q_m+R_m[s>r]$ and put $c_m=\frac19\int_1^{10}S_{m-1}(t)\,dt-1$. Then $R_m(s)=-1+\frac rs\sum_{j=0}^{m-1}\frac1{j!}\left(\ln\frac sr\right)^j$ and $Q_m(s)=1+\frac1s\sum_{j=0}^{m-1}\frac{c_{m-j}}{j!}(\ln s)^j$.

Node: 4.2.4-(19) · Lean: not yet stated

*Proof.* Put $Q_0=1$ and $R_0=-1$, so $S_0=Q_0+R_0[s>r]$. Let $S_{m-1}=Q_{m-1}+R_{m-1}[s>r]$ and $\int_1^sS_{m-1}=\int_1^sQ_{m-1}+[s>r]\int_r^sR_{m-1}$. By the recurrence of Lemma C4.4.2.4.7 this gives $R_m(s)=\frac1s\int_r^sR_{m-1}(t)\,dt$ and $Q_m(s)=\frac1s\left(c_m+1+\int_1^sQ_{m-1}(t)\,dt\right)$. For $R_m$: $R_1(s)=-1+r/s$. If the formula holds for $m-1$, then $\int_r^sR_{m-1}=-(s-r)+r\sum_{j=0}^{m-2}\frac1{(j+1)!}\ln^{j+1}\frac sr$, and division by $s$ gives the formula for $m$. For $Q_m$: if the formula holds for $m-1$ then $\int_1^sQ_{m-1}=s-1+\sum_{j=0}^{m-2}\frac{c_{m-1-j}}{(j+1)!}\ln^{j+1}s$, so $c_m+1+\int_1^sQ_{m-1}=s+c_m+\sum_{i=1}^{m-1}\frac{c_{m-i}}{i!}\ln^is$, which is $s\,Q_m(s)$. $\square$

The sum for $R_m$ is a partial sum of the series of $\exp\ln(s/r)=s/r$, so $R_m$ tends to $-1+1=0$, and the jump disappears. The numbers $c_m$ remain to be found. For $r=2$ the first of them are $c_1=-0.88889$, $c_2=-0.75865$, $c_3=-0.69934$, $c_4=-0.69236$, $c_5=-0.69721$, $c_6=-0.69932$, $c_7=-0.69926$ and $c_8=-0.69900$, from the recurrence of the next theorem. They settle near $\log_{10}2-1=-0.69897$, which is the value that the next theorem proves.

**Theorem C4.4.2.4.9 (the coefficients, TAOCP eqs. 4.2.4-(23), (25) and the limit).** The numbers $c_m$ satisfy $c_1=(r-10)/9$ and $c_{m+1}=\frac19\left(\sum_{k=1}^{m}\frac{c_{m+1-k}}{k!}(\ln10)^k+r\sum_{k=0}^{m}\frac1{k!}\left(\ln\frac{10}r\right)^k-10\right)$. Their generating function is $C(z)=\sum_{m\ge1}c_mz^m=-\frac z{1-z}\cdot\frac{(10/r)^{z-1}-1}{10^{z-1}-1}$, and $\lim_{m\to\infty}c_m=\log_{10}r-1$.

Node: 4.2.4-(25) · Lean: not yet stated

The limit of the coefficients is read off the pole of $C(z)$ at $z=1$: a pole of order one with a known residue makes the coefficients tend to a constant, provided no other singularity lies as near.

*Proof.* The value $c_1=(r-10)/9$ is $\frac19\int_1^{10}S_0-1$ with $S_0=1$ on $[1,r]$ and $0$ on $(r,10]$. For the recurrence, use Theorem C4.4.2.4.8 and integrate. First $\int_1^{10}Q_m=9+\sum_{j=0}^{m-1}c_{m-j}\frac{(\ln10)^{j+1}}{(j+1)!}$, from $\int_1^{10}\frac{\ln^jt}t\,dt=\frac{(\ln10)^{j+1}}{j+1}$. Next $\int_r^{10}R_m=-(10-r)+r\sum_{j=0}^{m-1}\frac{(\ln(10/r))^{j+1}}{(j+1)!}$. Then $c_{m+1}=\frac19(\int_1^{10}Q_m+\int_r^{10}R_m)-1$ is the stated formula. Multiply by $9$ and add $c_{m+1}$ to both sides, so that $c_{m+1}$ becomes the term $k=0$ of the first sum: $10c_{m+1}=\sum_{k=0}^{m}\frac{c_{m+1-k}}{k!}(\ln10)^k+r\sum_{k=0}^m\frac{(\ln(10/r))^k}{k!}-10$. The right side is the coefficient of $z^{m+1}$ in $C(z)10^z+\frac{z}{1-z}\left(r(10/r)^z-10\right)$, and the equation holds for all $m\ge0$ with both sides zero at $z^0$. So $10C(z)=10^zC(z)+\frac z{1-z}(r(10/r)^z-10)$. Solve for $C(z)$ and write $r(10/r)^z-10=10((10/r)^{z-1}-1)$ and $10-10^z=-10(10^{z-1}-1)$. This is the formula. As $z\to1$ the quotient of the two brackets tends to $\ln(10/r)/\ln10=1-\log_{10}r$. So $C(z)+\frac{1-\log_{10}r}{1-z}$ is analytic at $z=1$, and the only other possible singularities of $C$ are at the points $1+2\pi ik/\ln10$ with $k\ne0$, at distance at least $|1+2\pi i/\ln10|>1$ from $0$. So the function $C(z)+\frac{1-\log_{10}r}{1-z}$ is analytic in a disk of radius greater than $1$, its coefficients tend to zero, and $c_m\to-(1-\log_{10}r)$. $\square$

The same argument shows that $c_m-(\log_{10}r-1)$ is the coefficient of an analytic function in a disk of radius greater than one, so it decays geometrically; the rate is Exercise 4.2.4-10. For $r=2$, the sum of the first forty coefficients from the recurrence can be compared with the closed form of the generating function. At $z=0.3$ the two are $-0.361858211218$ and $-0.361858211218$, and at $z=0.5$ they agree to ten digits.

Now every ingredient is in place for the theorem that the section is built to reach.

**Theorem C4.4.2.4.10 (the repeated averages approach the logarithmic law, TAOCP Theorem F).** Let $1<r<10$. For every $\epsilon>0$ there is an $M$ such that $|S_m(s)-\log_{10}r|<\epsilon$ for all $m>M$ and all $1\le s\le10$. So $\lim_{n\to\infty}P_m(10^ns)$ is within $\epsilon$ of $\log_{10}r$ for large $m$, whatever $s$ is.

Node: Theorem 4.2.4F · Lean: not yet stated

The proof treats the two parts of the closed form separately. The jump part $R_m$ dies because its series converges to $s/r$. In the smooth part, $c_k$ is nearly the constant $L=\log_{10}r-1$ for large $k$, and the weights $\ln^js/j!$ form a convergent exponential series, so the sum is nearly $L$ times the full series, which is $Ls$.

*Proof.* Take $S_m=Q_m+R_m[s>r]$ with the closed forms of Theorem C4.4.2.4.8. The series $\sum_j\frac1{j!}\ln^j(s/r)$ converges to $s/r$ uniformly for $1\le s\le10$, so $R_m\to-1+1=0$ uniformly. For $Q_m$ write $Q_m(s)=1+\frac1s\sum_{j=0}^{m-1}\frac{c_{m-j}}{j!}(\ln s)^j$. Put $L=\log_{10}r-1$ and $c_k=L+\epsilon_k$. By Theorem C4.4.2.4.9, $\epsilon_k\to0$, so $|\epsilon_k|\le E$ for one constant $E$. The weights $w_j=\ln^js/j!$ are positive and add to at most $e^{\ln10}=10$. The sum in $Q_m$ is $L\sum_{j<m}w_j+\sum_{j<m}\epsilon_{m-j}w_j$. The first part tends to $Ls$ uniformly, since the tail $\sum_{j\ge m}w_j\le\sum_{j\ge m}\ln^j10/j!$ tends to $0$. In the second part fix $J$. The terms with $j\le J$ have $m-j\ge m-J$, so they add to at most $10\max_{k\ge m-J}|\epsilon_k|$, which tends to $0$ as $m$ grows. The terms with $j>J$ add to at most $E\sum_{j>J}\ln^j10/j!$, which is small once $J$ is large. So the sum tends to $Ls$, uniformly in $s$. Then $Q_m(s)\to1+(\log_{10}r-1)=\log_{10}r$ uniformly. Add the two limits. $\square$

The probability of a leading part below $r$ has no limit for the integers, but the average of the average of the average comes as close as one asks to the logarithm, and that closes the gap left by the two arguments of probability. The speed is surprising. For $r=2$ the values of $S_m(s)$ at $s=1,1.5,2,3,5,7,10$ are, from the closed forms and checked against a direct computation of $P_m(10^5s)$ (the two differ by at most $0.0009$): for $m=1$, $0.1111,0.4074,0.5556,0.3704,0.2222,0.1587,0.1111$; for $m=3$, $0.3007,0.2800,0.2806,0.3020,0.3201,0.3166,0.3007$; for $m=4$, $0.3076,0.3012,0.2957,0.2942,0.3021,0.3070,0.3076$. Over all integers $n$ from $10^5$ to $10^6$ the values of $P_3(n)$ lie between $0.2783$ and $0.3205$, and those of $P_4(n)$ between $0.2940$ and $0.3085$, around the target $0.30103$. So two more averages cut the swing from $0.45$ to $0.04$.

Node: 4.2.4-ex-pm-table · Lean: not yet stated

### Algorithms and programs

The section has no algorithm. The numerical values above come from one short program, which computes $P_m(n)$ for all $n\le n_{\max}$ with one pass for each $m$.

```
P := array with P[k] = 1 if the leading part of k is below r, else 0, for k = 1 .. nmax
repeat m times:
    t := 0
    for k := 1 to nmax:
        t := t + P[k]          # P[k] still holds the old average
        P[k] := t / k          # P[k] now holds the new average
```

One array is enough because each entry is read before it is overwritten. Precisely, during pass number $i$, just after the line for $k$, the variable $t$ is $P_{i-1}(1)+\dots+P_{i-1}(k)$, the entries $P[1],\dots,P[k]$ hold $P_i(1),\dots,P_i(k)$, and the later entries still hold $P_{i-1}$.

For $r=2$ and $n_{\max}=12$ the array starts as $1,0,0,0,0,0,0,0,0,1,1,1$. The first pass gives $P_1(1)=1$, $P_1(2)=1/2$, $P_1(3)=1/3$, down to $P_1(9)=1/9$, then $P_1(10)=2/10$, $P_1(11)=3/11$ and $P_1(12)=4/12$. The second pass starts with $t=1$, $1+1/2$, $1+1/2+1/3$, so $P_2(1)=1$, $P_2(2)=3/4$ and $P_2(3)=11/18$, as in the example after Definition C4.4.2.4.5.

The setup reads the leading part of each $k$, and each pass costs $n_{\max}$ additions and $n_{\max}$ divisions, so $m$ passes cost $m\,n_{\max}$ of each, with memory for one array of $n_{\max}$ numbers. The checks after Theorem C4.4.2.4.6, Lemma C4.4.2.4.7 and Theorem C4.4.2.4.10 use $n_{\max}=10^6$ in double precision and compare $P_m(10^5s)$ with the closed forms.

### The exercises

Exercise 4.2.4-1 needs the two tables of the book, and Exercises 4.2.4-3 to 4.2.4-6 and 4.2.4-11 are short questions on leading digits that test the first half of the section. Exercises 4.2.4-13 to 4.2.4-15 extend the model table above, and 4.2.4-14 is the formula for the chance of a right shift. Exercise 4.2.4-7 proves that no distribution function can meet the demand of the argument by scale in all bases, and 4.2.4-10 gives the rate at which the coefficients $c_m$ approach their limit. Exercises 4.2.4-8, 4.2.4-9 and 4.2.4-16 go with the repeated averages. Exercise 4.2.4-17 gives the harmonic probability, under which the law holds exactly over the integers, and 4.2.4-18 shows that any reasonable probability on the integers must give the law. Exercise 4.2.4-2 asks for new measurements and 4.2.4-20 for a sharper form of Lemma C4.4.2.4.7, and both are open-ended.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.2.4-1 | 13 |  | K3 | not yet stated | X2, Exercise 4.2.4-1 |
| 4.2.4-2 | 42 |  | informal | not yet stated | X2, Exercise 4.2.4-2 |
| 4.2.4-3 | 15 |  | K8 | not yet stated | X2, Exercise 4.2.4-3 |
| 4.2.4-4 | 18 | M | K1 | not yet stated | X2, Exercise 4.2.4-4 |
| 4.2.4-5 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 4.2.4-5 |
| 4.2.4-6 | 23 |  | K7 | not yet stated | X2, Exercise 4.2.4-6 |
| 4.2.4-7 | 28 | HM | K7 | not yet stated | X2, Exercise 4.2.4-7 |
| 4.2.4-8 | 23 | HM | K7 | not yet stated | X2, Exercise 4.2.4-8 |
| 4.2.4-9 | 25 | HM | K7 | not yet stated | X2, Exercise 4.2.4-9 |
| 4.2.4-10 | 28 | ▶ HM | K7 | not yet stated | X2, Exercise 4.2.4-10 |
| 4.2.4-11 | 15 | M | K1 | not yet stated | X2, Exercise 4.2.4-11 |
| 4.2.4-12 | 25 | HM | K7 | not yet stated | X2, Exercise 4.2.4-12 |
| 4.2.4-13 | 20 | ▶ M | K8 | not yet stated | X2, Exercise 4.2.4-13 |
| 4.2.4-14 | 30 | ▶ HM | K7 | not yet stated | X2, Exercise 4.2.4-14 |
| 4.2.4-15 | 28 | HM | K7 | not yet stated | X2, Exercise 4.2.4-15 |
| 4.2.4-16 | 28 | HM | K7 | not yet stated | X2, Exercise 4.2.4-16 |
| 4.2.4-17 | 25 | ▶ HM | K7 | not yet stated | X2, Exercise 4.2.4-17 |
| 4.2.4-18 | 30 | ▶ HM | K7 | not yet stated | X2, Exercise 4.2.4-18 |
| 4.2.4-19 | 25 | HM | K7 | not yet stated | X2, Exercise 4.2.4-19 |
| 4.2.4-20 | 40 | HM | informal | not yet stated | X2, Exercise 4.2.4-20 |

### Lean

Nothing about Section 4.2.4 is stated in Lean. The law, the limits of the repeated averages and the generating function rest on the proofs above, and the counts and the table values agree with exact integer or double precision computation, which prove nothing in general.

### Notes and history

The leading digit law was seen by the astronomer Simon Newcomb in 1881, from the wear of the first pages of tables of logarithms, and again by Frank Benford in 1938, who counted $20{,}229$ numbers from many sources. The measurements are those of D. W. Sweeney, published in 1965. R. Hamming gave the argument by a change of scale, and R. A. Raimi proposed in 1969 to leave the usual notion of a distribution function. The limits of $P_1$ along the points $10^ns$ go back to J. Franel, 1917. The proofs of Lemma C4.4.2.4.7 and Theorem C4.4.2.4.10 are simplified versions of the method of B. J. Flehinger, 1966. Raimi (1976) and Schatte (1988) wrote surveys of the literature. For real numbers, the book cites Schatte (1973) for the result that products of independent identically distributed random variables approach the logarithmic law, and sums only in the sense of repeated averages, then Barlow and Bareiss (1985), and Berger, Bunimovich and Hill (2004). Exercise 4.2.4-17 gives the harmonic probability of M. Tsuji, under which the law holds exactly over the integers, and Exercise 4.2.4-18 shows that any reasonable notion of probability on the integers that gives the leading digits a value must give the law.

Node: 4.2.4-note-literature · Lean: not yet stated
