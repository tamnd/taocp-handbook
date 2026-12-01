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
reviewed_by: []
---
## The logarithmic law and repeated averages

### Overview

Write a positive number as $10^e f$ with $1\le f<10$. The number $f$ is the leading part of the number, and its first digit is the leading digit. A program that works on measured data, on factorials or on the results of earlier computations does not meet all leading digits equally often. The digit $d$ leads with the frequency $\log_{10}(1+1/d)$, so the digit $1$ leads in $30.1$ cases in a hundred and the digit $9$ in $4.6$.

The book calls this the logarithmic law and uses it to price floating point arithmetic: the number of left shifts in a normalization, the chance of a fraction overflow and the loss of accuracy in a product all depend on the law. This chapter proves the law from two assumptions, explains why neither assumption is a true probability on the integers, and then proves the central result of the section: the averages of the averages of the indicator of "leading part below $r$" approach $\log_{10}r$. The proof uses an integral recurrence and a generating function. Exercise 4.2.4-1 to Exercise 4.2.4-20 belong to this section.

### The ideas

**The logarithm is the right scale.** The leading part $f$ of $u$ satisfies $\log_{10}f=(\log_{10}u)\bmod 1$. A flat spread of $\log_{10}f$ over the interval from $0$ to $1$ is the logarithmic law. The numbers $2^n$ show it at once: $\log_{10}2$ is irrational, so the fractional parts of $n\log_{10}2$ spread evenly, and the leading digits follow the law.

**A change of unit must not matter.** Data in meters and in feet should have the same law. If the law of the leading part does not change when every number is multiplied by a constant, the law is logarithmic.

**The integers have no flat limit.** The average of $[\text{leading part}<r]$ over the first $N$ integers rises and falls as $N$ grows from $10^n$ to $10^{n+1}$, so it has no limit. Averaging again smooths the swing. After a few rounds the swing is a few percent, and in the limit it vanishes.

**The tables are data.** The tables of the book list the exponent difference and the shifts for real programs. They are data, not theorems, and this chapter quotes only the facts that the book states in words.

### Definitions, results and proofs

**Observed data (TAOCP tables 1 and 2).** The book reports a count of more than $250{,}000$ additions in real programs, run by Sweeney. A zero operand occurred in about $9$ percent of them and a zero result in about $1.4$ percent. Table 1 of the book lists how often the exponents of the two operands differ by $0,1,2,\dots$ for the bases $2,10,16$ and $64$. Table 2 lists the normalization shifts of the sum. The average number of left shifts in a normalization was about $0.9$ for base $2$, about $0.2$ for the bases $10$ and $16$, and about $0.1$ for base $64$. In the same count the leading digit of the fraction was $1$ in more than $30$ percent of the cases. This chapter does not copy the tables: they are measurements of programs of the 1960s.

Node: 4.2.4-table-1 · Lean: not yet stated

**Theorem C4.4.2.4.1 (the leading digit by the logarithm, TAOCP eq. 4.2.4-(1)).** Let $u>0$ and let $d$ be an integer with $1\le d\le10$. The leading digit of $u$ is less than $d$ if and only if $(\log_{10}u)\bmod 1<\log_{10}d$.

Node: 4.2.4-(1) · Lean: not yet stated

*Proof.* Write $u=10^ef$ with $1\le f<10$. Then $\log_{10}u=e+\log_{10}f$ and $0\le\log_{10}f<1$, so $(\log_{10}u)\bmod 1=\log_{10}f$. The leading digit of $u$ is $\lfloor f\rfloor$, and $\lfloor f\rfloor<d$ if and only if $f<d$, since $d$ is an integer. Last, $f<d$ if and only if $\log_{10}f<\log_{10}d$, because $\log_{10}$ increases. $\square$

*Explanation.* The theorem turns a question on digits into a question on the fractional part of a logarithm. Any rule that makes this fractional part flat makes the digits follow the next law.

*Example.* Take $u=0.0472$. Then $\log_{10}u=-1.3261$ to four places, and $(\log_{10}u)\bmod 1=0.6739$. The values $\log_{10}4=0.6021$ and $\log_{10}5=0.6990$ enclose $0.6739$, so the leading digit is not less than $4$ and is less than $5$. It is $4$.

**Theorem C4.4.2.4.2 (the logarithmic law, TAOCP eq. 4.2.4-(1)).** Suppose that $(\log_{10}u)\bmod 1$ is uniform on $[0,1)$. Then $\Pr(\text{leading digit}=d)=\log_{10}(1+1/d)$ for $d=1,\dots,9$, and $\Pr(10^{(\log_{10}u)\bmod 1}<r)=\log_{10}r$ for $1\le r\le10$.

Node: 4.2.4-law-log · Lean: not yet stated

*Proof.* By Theorem C4.4.2.4.1 the leading digit is less than $d$ with the probability $\log_{10}d$, the length of the interval from $0$ to $\log_{10}d$. So the digit equals $d$ with the probability $\log_{10}(d+1)-\log_{10}d=\log_{10}(1+1/d)$. The second claim is the statement that $\log_{10}f<\log_{10}r$ has the probability $\log_{10}r$. $\square$

*Explanation.* The nine probabilities add to $\log_{10}10=1$, and they fall from $0.3010$ at $d=1$ to $0.0458$ at $d=9$. A table of logarithms is used most at the front pages for the same reason.

*Example.* The probability that the leading digit is $1$ or $2$ is $\log_{10}3=0.4771$, and the probability that it is at least $5$ is $1-\log_{10}5=0.3010$.

**Example C4.4.2.4.3 (leading digits of powers and factorials, checked by a program).** Count the leading digits of $2^n$ for $1\le n\le1000$. The counts for the digits $1$ to $9$ are $301,176,125,97,79,69,56,52,45$, and the law predicts $301.0,176.1,124.9,96.9,79.2,66.9,58.0,51.2,45.8$. Count the digit $1$ among $n=1,\dots,100$: it leads in $28$ of the numbers $3^n$, in $30$ of the numbers $7^n$ and in $30$ of the numbers $n!$, where the law predicts $30.1$.

Node: 4.2.4-ex-leading-one · Lean: not yet stated

*Explanation.* The program writes each number in base $10$ with python3 integers, so no rounding enters. The powers of $2$ agree with the law to within about two units in a thousand because $\log_{10}2$ is irrational. For a hundred terms the counts of $3^n$ differ from the prediction by two, which is the size of a random sample of that length. The counts of $n!$ are less regular: in the same hundred numbers the digit $8$ leads ten times where the law predicts $5.1$.

**Theorem C4.4.2.4.4 (invariance under a change of scale, TAOCP eqs. 4.2.4-(2) and (3)).** Let $X=(\log_{10}u)\bmod 1$ for a random positive $u$, and suppose the law of $X$ has a distribution function $G$ with $G(a)=\Pr(X<a)$. If for every $c>0$ the number $cu$ has the same law of $X$ as $u$, then $G(a)=a$ on $[0,1]$. So the leading part $f$ has $\Pr(f<r)=\log_{10}r$.

Node: 4.2.4-(2) · Lean: not yet stated

*Proof.* Multiplying $u$ by $c=10^t$ with $0\le t<1$ replaces $X$ by $(X+t)\bmod 1$. Fix $a$ and $b$ with $a+b\le1$ and take $t=1-a$. Then $(X+t)\bmod 1\in[0,b)$ holds when $X\in[a,a+b)$ and only then, so $\Pr(a\le X<a+b)=\Pr(X'<b)$ with $X'$ distributed as $X$. So $G(a+b)-G(a)=G(b)$. Also $G(0)=0$ and $G(1)=1$ and $G$ does not decrease. A nondecreasing solution of $G(a+b)=G(a)+G(b)$ on $[0,1]$ is linear: by induction $G(k/q)=kG(1/q)$ and $G(1/q)=1/q$, which fixes $G$ at the rationals, and monotony fixes it everywhere. So $G(a)=a$. $\square$

*Explanation.* Values in meters and in feet differ by a factor, and a law that depends on the unit would be an accident of the unit. The theorem shows that only one law passes this test.

*Example.* A scale factor of $2$ moves $X$ by $\log_{10}2=0.30103$. Doubling maps the numbers of leading digit $1$, those with $X<0.30103$, onto the numbers with $0.30103\le X<0.60206$, which have leading digit $2$ or $3$. Under $G(a)=a$ both sets have the share $0.30103$, and indeed $\log_{10}4-\log_{10}2=\log_{10}2$.

**The limit of the argument (TAOCP eq. 4.2.4-(4)).** The proof above uses a distribution on the real numbers, and the book points out that the same idea does not give a true probability on the integers: there is no uniform distribution over all integers, and a distribution function that fits the argument for every base at the same time does not exist, which is Exercise 4.2.4-7. The rest of the section replaces the missing probability by a limit of averages.

Node: 4.2.4-(4) · Lean: not yet stated

**Definition C4.4.2.4.5 (repeated averages, TAOCP eqs. 4.2.4-(6), (7) and (9)).** Fix a real number $r$ with $1<r<10$. Let $P_0(n)=1$ if the leading part of the integer $n\ge1$ is less than $r$, and $P_0(n)=0$ otherwise. Put $P_{m+1}(n)=\frac1n\sum_{k=1}^{n}P_m(k)$ for $m\ge0$, and for a real $x\ge1$ put $P_m(x)=P_m(\lfloor x\rfloor)$.

Node: 4.2.4-(6) · Lean: not yet stated

*Explanation.* The number $P_1(n)$ is the exact probability that a random integer from $1$ to $n$ has its leading part below $r$, the notion of Definition 3.5A of the book. Each further step averages the previous sequence.

*Example.* Take $r=2$, so $P_0(n)=1$ exactly when the leading digit of $n$ is $1$. The first values of $P_0$ are $1,0,0,0,0,0,0,0,0,1,1,1,\dots$ for $n=1,\dots,12$. Then $P_1(10)=2/10$ and $P_1(12)=4/12$, and $P_2(3)=(1+1/2+1/3)/3=11/18$.

**Theorem C4.4.2.4.6 (limits of the first average, TAOCP eq. 4.2.4-(8)).** Let $1<r<10$ and $1\le s\le10$. Then $\lim_{n\to\infty}P_1(10^ns)=\frac1s\left(\frac{r-1}{9}+\min(s,r)-1\right)$. That is $1+\frac{r-10}{9s}$ for $s\le r$ and $\frac{10(r-1)}{9s}$ for $s\ge r$. In particular $P_1(n)$ has no limit.

Node: 4.2.4-(8) · Lean: not yet stated

*Proof.* Let $N=\lfloor10^ns\rfloor$. Count the integers $k\le N$ with $P_0(k)=1$ by decade. In the decade $10^j\le k<10^{j+1}$ with $j<n$ the integers with leading part below $r$ are those with $k<10^jr$, and there are $\lceil10^jr\rceil-10^j=10^j(r-1)+\theta_j$ of them, with $0\le\theta_j<1$. These sum to $(r-1)(10^n-1)/9+O(n)$. In the last decade, from $10^n$ to $N$, the integers with $k<10^nr$ number $\min(N+1,\lceil10^nr\rceil)-10^n=10^n(\min(s,r)-1)+O(1)$. Divide the total by $N=10^ns+O(1)$ and let $n\to\infty$. The two cases of the formula are $\min(s,r)=s$ and $\min(s,r)=r$. For no limit: at $s=1$ the value is $(r-1)/9$, at $s=r$ it is $10(r-1)/(9r)$, and these differ because $1<r<10$. So $P_1$ has subsequences with two different limits. $\square$

*Explanation.* The values of $P_1(n)$ at the points $10^ns$ swing between the two limits as $s$ goes from $1$ to $r$ to $10$. The book credits the calculation to Franel, 1917.

*Example.* Let $r=2$. The limit is $1/9=0.1111$ at $s=1$, $0.4074$ at $s=1.5$, $0.5556$ at $s=2$, $0.3704$ at $s=3$, $0.2222$ at $s=5$, $0.1587$ at $s=7$ and $0.1111$ at $s=10$. The program computes $P_1(10^5s)$ and finds the same values to four places. The target $\log_{10}2=0.3010$ is not near most of them.

**Lemma C4.4.2.4.7 (the limits of the repeated averages, TAOCP Lemma Q).** Let $1<r<10$. Define $S_0(s)=1-[s>r]$ and, for $m\ge1$ and $1\le s\le10$, $S_m(s)=\frac1s\left(\frac19\int_1^{10}S_{m-1}(t)\,dt+\int_1^sS_{m-1}(t)\,dt\right)$. Then for every $m\ge1$ and every $\epsilon>0$ there is an $N$ such that $|P_m(10^ns)-S_m(s)|<\epsilon$ for all $n>N$ and all $1\le s\le10$. Each $S_m$ is continuous for $m\ge1$.

Node: Lemma 4.2.4Q · Lean: not yet stated

*Proof.* For $m=1$ the recurrence gives $S_1(s)=\frac1s\left(\frac{r-1}9+\min(s,r)-1\right)$, which is the limit of Theorem C4.4.2.4.6, and that theorem gives the claim with a bound that does not depend on $s$. For $m>1$ split the average that defines $P_m(10^ns)$ by decades. The decade from $10^j$ to $10^{j+1}$ holds terms $P_{m-1}(k)$ that are close to $S_{m-1}(k/10^j)$ for $j$ large, by the claim for $m-1$. The sum over the decade is then a Riemann sum for $10^j\int_1^{10}S_{m-1}(t)\,dt$, and the last partial decade gives $10^n\int_1^sS_{m-1}(t)\,dt$. The full decades add to $\sum_{j<n}10^j=(10^n-1)/9$. Divide by $10^ns$. The terms with a small $j$ are bounded and are divided by $10^{n-j}$, so they vanish. The bookkeeping of the errors is the argument of Flehinger that the book follows, and this chapter leaves it to the book. $\square$

*Explanation.* The lemma says that $P_m(n)$ has no limit but follows the curve $S_m$ along the points $10^ns$. The curve is not flat, so no limit exists, for every $m$. The curves tend to flat as $m$ grows, and Theorem C4.4.2.4.10 below proves that.

*Example.* For $r=2$ the program gives $P_2(10^5s)=0.2414,0.2540,0.3126,0.3586,0.3287,0.2882,0.2414$ at $s=1,1.5,2,3,5,7,10$. The recurrence gives $S_2(s)=0.2413,0.2540,0.3126,0.3586,0.3287,0.2882,0.2413$ at the same points.

**Theorem C4.4.2.4.8 (closed forms, TAOCP eqs. 4.2.4-(19) and (22)).** Write $S_m=Q_m+R_m[s>r]$ and put $c_m=\frac19\int_1^{10}S_{m-1}(t)\,dt-1$. Then $R_m(s)=-1+\frac rs\sum_{j=0}^{m-1}\frac1{j!}\left(\ln\frac sr\right)^j$ and $Q_m(s)=1+\frac1s\sum_{j=0}^{m-1}\frac{c_{m-j}}{j!}(\ln s)^j$.

Node: 4.2.4-(19) · Lean: not yet stated

*Proof.* Put $Q_0=1$ and $R_0=-1$, so $S_0=Q_0+R_0[s>r]$. Let $S_{m-1}=Q_{m-1}+R_{m-1}[s>r]$ and $\int_1^sS_{m-1}=\int_1^sQ_{m-1}+[s>r]\int_r^sR_{m-1}$. By the recurrence of Lemma C4.4.2.4.7 this gives $R_m(s)=\frac1s\int_r^sR_{m-1}(t)\,dt$ and $Q_m(s)=\frac1s\left(c_m+1+\int_1^sQ_{m-1}(t)\,dt\right)$. For $R_m$: $R_1(s)=-1+r/s$. If the formula holds for $m-1$, then $\int_r^sR_{m-1}=-(s-r)+r\sum_{j=0}^{m-2}\frac1{(j+1)!}\ln^{j+1}\frac sr$, and division by $s$ gives the formula for $m$. For $Q_m$: if the formula holds for $m-1$ then $\int_1^sQ_{m-1}=s-1+\sum_{j=0}^{m-2}\frac{c_{m-1-j}}{(j+1)!}\ln^{j+1}s$, so $c_m+1+\int_1^sQ_{m-1}=s+c_m+\sum_{i=1}^{m-1}\frac{c_{m-i}}{i!}\ln^is$, which is $s\,Q_m(s)$. $\square$

*Explanation.* The sum for $R_m$ is a partial sum of the series of $\exp\ln(s/r)=s/r$, so $R_m$ tends to $-1+1=0$. The numbers $c_m$ remain to be found.

*Example.* For $r=2$ the first coefficients are $c_1=-0.88889$, $c_2=-0.75865$, $c_3=-0.69934$, $c_4=-0.69236$, $c_5=-0.69721$, $c_6=-0.69932$, $c_7=-0.69926$ and $c_8=-0.69900$, and the program evaluates them from the recurrence below. The value of $\log_{10}2-1$ is $-0.69897$.

**Theorem C4.4.2.4.9 (the coefficients, TAOCP eqs. 4.2.4-(23), (25) and the limit).** The numbers $c_m$ satisfy $c_1=(r-10)/9$ and $c_{m+1}=\frac19\left(\sum_{k=1}^{m}\frac{c_{m+1-k}}{k!}(\ln10)^k+r\sum_{k=0}^{m}\frac1{k!}\left(\ln\frac{10}r\right)^k-10\right)$. Their generating function is $C(z)=\sum_{m\ge1}c_mz^m=-\frac z{1-z}\cdot\frac{(10/r)^{z-1}-1}{10^{z-1}-1}$, and $\lim_{m\to\infty}c_m=\log_{10}r-1$.

Node: 4.2.4-(25) · Lean: not yet stated

*Proof.* The value $c_1=(r-10)/9$ is $\frac19\int_1^{10}S_0-1$ with $S_0=1$ on $[1,r]$ and $0$ on $(r,10]$. For the recurrence, use Theorem C4.4.2.4.8 and integrate. First $\int_1^{10}Q_m=9+\sum_{j=0}^{m-1}c_{m-j}\frac{(\ln10)^{j+1}}{(j+1)!}$, from $\int_1^{10}\frac{\ln^jt}t\,dt=\frac{(\ln10)^{j+1}}{j+1}$. Next $\int_r^{10}R_m=-(10-r)+r\sum_{j=0}^{m-1}\frac{(\ln(10/r))^{j+1}}{(j+1)!}$. Then $c_{m+1}=\frac19(\int_1^{10}Q_m+\int_r^{10}R_m)-1$ is the stated formula. Multiply by $9$ and add $c_{m+1}$ to both sides, so that $c_{m+1}$ becomes the term $k=0$ of the first sum: $10c_{m+1}=\sum_{k=0}^{m}\frac{c_{m+1-k}}{k!}(\ln10)^k+r\sum_{k=0}^m\frac{(\ln(10/r))^k}{k!}-10$. The right side is the coefficient of $z^{m+1}$ in $C(z)10^z+\frac{z}{1-z}\left(r(10/r)^z-10\right)$, and the equation holds for all $m\ge0$ with both sides zero at $z^0$. So $10C(z)=10^zC(z)+\frac z{1-z}(r(10/r)^z-10)$. Solve for $C(z)$ and write $r(10/r)^z-10=10((10/r)^{z-1}-1)$ and $10-10^z=-10(10^{z-1}-1)$. This is the formula. As $z\to1$ the quotient of the two brackets tends to $\ln(10/r)/\ln10=1-\log_{10}r$. So $C(z)+\frac{1-\log_{10}r}{1-z}$ is analytic at $z=1$, and the only other possible singularities of $C$ are at the points $1+2\pi ik/\ln10$ with $k\ne0$, at distance at least $|1+2\pi i/\ln10|>1$ from $0$. So the function $C(z)+\frac{1-\log_{10}r}{1-z}$ is analytic in a disk of radius greater than $1$, its coefficients tend to zero, and $c_m\to-(1-\log_{10}r)$. $\square$

*Explanation.* The proof gives the limit and shows that the difference $c_m-(\log_{10}r-1)$ is the coefficient of an analytic function in a disk of radius greater than one. How fast it decays is Exercise 4.2.4-10, and this chapter does not give the rate.

*Example.* For $r=2$ the program sums the series of the first forty coefficients from the recurrence and compares it with the closed form of the generating function. At $z=0.3$ the two are $-0.361858211218$ and $-0.361858211218$, and at $z=0.5$ they agree to ten digits.

**Theorem C4.4.2.4.10 (the repeated averages approach the logarithmic law, TAOCP Theorem F).** Let $1<r<10$. For every $\epsilon>0$ there is an $M$ such that $|S_m(s)-\log_{10}r|<\epsilon$ for all $m>M$ and all $1\le s\le10$. So $\lim_{n\to\infty}P_m(10^ns)$ is within $\epsilon$ of $\log_{10}r$ for large $m$, whatever $s$ is.

Node: Theorem 4.2.4F · Lean: not yet stated

*Proof.* Take $S_m=Q_m+R_m[s>r]$ with the closed forms of Theorem C4.4.2.4.8. The series $\sum_j\frac1{j!}\ln^j(s/r)$ converges to $s/r$ uniformly for $1\le s\le10$, so $R_m\to-1+1=0$ uniformly. For $Q_m$ write $Q_m(s)=1+\frac1s\sum_{j=0}^{m-1}\frac{c_{m-j}}{j!}(\ln s)^j$. By Theorem C4.4.2.4.9 the $c_k$ are bounded and $c_k\to\log_{10}r-1$ as $k\to\infty$. The weights $\ln^js/j!$ add to at most $\exp(\ln10)=10$, and their tails beyond a fixed $j$ are uniformly small. So the sum tends to $(\log_{10}r-1)\sum_{j\ge0}\frac{\ln^js}{j!}=(\log_{10}r-1)s$, uniformly in $s$. Then $Q_m(s)\to1+(\log_{10}r-1)=\log_{10}r$ uniformly. Add the two limits. $\square$

*Explanation.* The theorem is the repair of the missing limit. The probability of the leading part $<r$ has no limit for the integers, but the average of the average of the average comes as close as one asks to the logarithm.

*Example.* For $r=2$ the values of $S_m(s)$ at $s=1,1.5,2,3,5,7,10$ are, from the closed forms and checked against a direct computation of $P_m(10^5s)$ (the two differ by at most $0.0009$): for $m=1$, $0.1111,0.4074,0.5556,0.3704,0.2222,0.1587,0.1111$; for $m=3$, $0.3007,0.2800,0.2806,0.3020,0.3201,0.3166,0.3007$; for $m=4$, $0.3076,0.3012,0.2957,0.2942,0.3021,0.3070,0.3076$. Over a fine grid of $s$ the values of $P_3(10^5s)$ lie between $0.278$ and $0.320$, and those of $P_4(10^5s)$ between $0.294$ and $0.308$, around the target $0.30103$.

Node: 4.2.4-ex-pm-table · Lean: not yet stated

### Algorithms and programs

The section has no algorithm of the book. The program of this chapter is short. It computes $P_m(N)$ for all $N\le N_{\max}$ by one pass for each $m$.

```
P := array of indicators of "the leading part of k is below r", k = 1 .. Nmax
repeat m times:
    t := 0
    for k := 1 to Nmax: t := t + P[k]; P[k] := t / k
```

The cost is $m\,N_{\max}$ additions and divisions. The checks of the examples under Theorem C4.4.2.4.6 and Lemma C4.4.2.4.7 use $N_{\max}=10^6$ and compares $P_m$ at $10^5s$ with the closed forms.

### The exercises

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.2.4-1 | 13 |  | K3 | not yet stated | X2, Exercise 4.2.4-1 |
| 4.2.4-2 | 42 |  | K8 | not yet stated | X2, Exercise 4.2.4-2 |
| 4.2.4-3 | 15 |  | K3 | not yet stated | X2, Exercise 4.2.4-3 |
| 4.2.4-4 | 18 | M | K3 | not yet stated | X2, Exercise 4.2.4-4 |
| 4.2.4-5 | 20 | ▶ M | K3 | not yet stated | X2, Exercise 4.2.4-5 |
| 4.2.4-6 | 23 |  | K3 | not yet stated | X2, Exercise 4.2.4-6 |
| 4.2.4-7 | 28 | HM | K1 | not yet stated | X2, Exercise 4.2.4-7 |
| 4.2.4-8 | 23 | HM | K2 | not yet stated | X2, Exercise 4.2.4-8 |
| 4.2.4-9 | 25 | HM | K1 | not yet stated | X2, Exercise 4.2.4-9 |
| 4.2.4-10 | 28 | ▶ HM | K4 | not yet stated | X2, Exercise 4.2.4-10 |
| 4.2.4-11 | 15 | M | K1 | not yet stated | X2, Exercise 4.2.4-11 |
| 4.2.4-12 | 25 | HM | K1 | not yet stated | X2, Exercise 4.2.4-12 |
| 4.2.4-13 | 20 | ▶ M | K3 | not yet stated | X2, Exercise 4.2.4-13 |
| 4.2.4-14 | 30 | ▶ HM | K7 | not yet stated | X2, Exercise 4.2.4-14 |
| 4.2.4-15 | 28 | HM | K1 | not yet stated | X2, Exercise 4.2.4-15 |
| 4.2.4-16 | 28 | HM | K1 | not yet stated | X2, Exercise 4.2.4-16 |
| 4.2.4-17 | 25 | ▶ HM | K1 | not yet stated | X2, Exercise 4.2.4-17 |
| 4.2.4-18 | 30 | HM | K1 | not yet stated | X2, Exercise 4.2.4-18 |
| 4.2.4-19 | 25 | HM | K1 | not yet stated | X2, Exercise 4.2.4-19 |
| 4.2.4-20 | 40 | HM | K9 | not yet stated | X2, Exercise 4.2.4-20 |

Rows marked K1 ask for a proof, K2 for a decision, K3 for a value, K4 for an estimate, K7 for an analysis, K8 for a computation by machine and K9 for research. Exercise 4.2.4-1 needs Tables 1 and 2 of the book, and Exercise 4.2.4-2 asks for new measurements.

### Lean

The project tamnd/taocp-lean has no file for Section 4.2.4: its folder of problems holds only the sections of Volume 1. The law, the limits of the repeated averages and the generating function are not stated in Lean here. The counts and the values of the tables of this chapter are checked by python3 programs, not by a proof assistant.

### Notes and history

**Literature.** The leading digit was seen by Newcomb in 1881, from the wear of the first pages of tables of logarithms, and again by Benford in 1938, who counted $20{,}229$ numbers from many sources. Hamming gave the argument by scale. The proofs of Lemma C4.4.2.4.7 and Theorem C4.4.2.4.10 are simplified versions of the method of Flehinger, 1966. Raimi wrote surveys in 1976, and Schatte in 1988. For real numbers, the book cites Schatte (1973) for the result that products of independent identically distributed random variables approach the logarithmic law, Barlow and Bareiss (1985), and Berger, Bunimovich and Hill (2004). Exercise 4.2.4-17 gives a notion of probability under which the law holds exactly over the integers, and Exercise 4.2.4-18 shows that any reasonable notion must give it.

Node: 4.2.4-note-literature · Lean: not yet stated
