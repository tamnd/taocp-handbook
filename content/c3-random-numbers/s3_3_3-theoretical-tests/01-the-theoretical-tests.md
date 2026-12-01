---
title: The theoretical tests
follows: "3.3.3"
nodes: [3.3.3-def-sawtooth, Theorem 3.3.3P, 3.3.3-def-dedekind, 3.3.3-(17), Lemma 3.3.3B, 3.3.3-alg-dedekind, Theorem 3.3.3D, Theorem 3.3.3K, 3.3.3-(39)]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C3.2.1, C3.2.1.2, C3.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The theoretical tests

### Overview

A theoretical test (also called an a priori test) does not run the generator. It uses the arithmetic of the recurrence to compute, for the whole period, a quantity that an empirical test of Section 3.3.2 would estimate from a sample. Section 3.3.3 of TAOCP does this for two quantities of a full-period linear congruential sequence $X_{n+1}=(aX_n+c)\bmod m$: the share of steps with $X_{n+1}<X_n$, and the serial correlation coefficient. The first needs only a sum of remainders. The second needs the generalized Dedekind sums, a family of sums of products of sawtooth values, and the reciprocity law that evaluates them as fast as Euclid's algorithm runs. The section uses the full-period conditions of Section 3.2.1.2, the potency of Section 3.2.1.3 and the serial correlation coefficient of Section 3.3.2. It prepares the spectral test of Section 3.3.4, which deals with all dimensions at once.

### The ideas

**Sum over the period, not over a sample.** If the period is the whole set $\{0,\ldots,m-1\}$, then a property of pairs $(X_n,X_{n+1})$ is a property of the pairs $(x,s(x))$ with $s(x)=(ax+c)\bmod m$ and $x$ running over all residues. Sums over $x$ of a function of $x$ and $s(x)$ can be done exactly, because $s$ is a permutation.

**A sum of floors becomes a sum of sawtooth values.** The functions $\lfloor x\rfloor$ and $\lceil x\rceil$ have jumps and no symmetry. The sawtooth function $((x))$ is odd and has period $1$, so sums of such terms can be rearranged, and the reciprocity law of Dedekind sums is one such rearrangement.

**Reciprocity gives Euclid's algorithm.** A Dedekind sum $\sigma(h,k,c)$ equals an explicit rational function of $h,k,c$ minus a second Dedekind sum $\sigma(k \bmod h,h,c\bmod h)$ with smaller arguments. Iterating this is the division loop of Euclid's algorithm, so the sum costs $O(\log k)$ steps and not $k$.

**The partial quotients decide the size.** Unrolling the iteration shows that $\sigma(h,k,c)$ is, up to terms of the size of the partial quotients, an alternating sum of those quotients. A multiplier $a$ for which $a/m$ has only small partial quotients has a small $\sigma(a,m,c)$ and a small serial correlation, whatever $c$ is.

**A small correlation is necessary and not sufficient.** The correlation is one number for one lag. A generator with a very small value of it can still have a lattice structure that the spectral test of Section 3.3.4 finds at once.

### Definitions, results and proofs

**Definition C3.3.3.3.1 (the sawtooth function and the indicator of integers, TAOCP eqs. 3.3.3-(6), 3.3.3-(7)).** For real $x$ let $\delta(x)=1$ if $x$ is an integer and $\delta(x)=0$ otherwise. The sawtooth function is

Node: 3.3.3-def-sawtooth · Lean: not yet stated

$$((x))=x-\lfloor x\rfloor-\tfrac12+\tfrac12\delta(x).$$
So $((x))=x-\lfloor x\rfloor-\frac12$ for non-integers $x$, and $((x))=0$ for integers $x$.

*Explanation.* The graph is a staircase of slanted segments of slope $1$, from $-\frac12$ to $+\frac12$ on each interval between two integers, with the value $0$ at the jump. The jump value is the midpoint of the two one-sided limits. This is what makes the next two properties hold with no exception at the integers: $((-x))=-((x))$ and $((x+n))=((x))$ for every integer $n$ (TAOCP eqs. 3.3.3-(8) and 3.3.3-(9)).

*Example.* $((7/3))=\frac73-2-\frac12=-\frac16$. $((-2/5))=-\frac25-(-1)-\frac12=\frac1{10}$, and $((2/5))=\frac25-0-\frac12=-\frac1{10}$, so $((-2/5))=-((2/5))$. $((3))=0$. A program with exact fractions confirmed the four values.

*Proof of the two properties.* If $x$ is an integer, both sides of $((-x))=-((x))$ are $0$. Otherwise write $x=n+f$ with $n$ an integer and $0<f<1$. Then $-x=(-n-1)+(1-f)$ with $0<1-f<1$, so $((-x))=(1-f)-\frac12=-(f-\frac12)=-((x))$. For the period, $\lfloor x+n\rfloor=\lfloor x\rfloor+n$ and $\delta(x+n)=\delta(x)$, so $((x+n))=((x))$. $\blacksquare$

**Theorem C3.3.3.3.2 (the share of descents over a full period, TAOCP Theorem 3.3.3P).** Let $m\ge1$, let $0\le c<m$, let $\gcd(a,m)=1$ and write $d=\gcd(a-1,m)$ and $s(x)=(ax+c)\bmod m$. Then the number of $x$ with $0\le x<m$ and $s(x)<x$ is $\tfrac12\bigl(m+2(c\bmod d)-d\bigr)$. If $\langle X_n\rangle$ has full period $m$, then this count over the period is the number of $n$ with $X_{n+1}<X_n$ among $m$ consecutive steps, so the probability $\Pr(X_{n+1}<X_n)$ over the period is $\frac12+\frac{2(c\bmod d)-d}{2m}$.

Node: Theorem 3.3.3P · Lean: not yet stated

*Explanation.* For a random sequence the probability is near $\frac12$. The theorem says that it is exactly $\frac12$ when $c\bmod d=d/2$ and that the deviation is at most $d/(2m)$ in absolute value. So the deviation is small unless $d=\gcd(a-1,m)$ is a large fraction of $m$, that is, unless the generator has low potency (Section 3.2.1.3). Two extreme cases: $a=1$ gives $d=m$ and the count $c$, since $s(x)=x+c \bmod m$ goes down only when it wraps, and that happens for exactly $c$ values of $x$; and $d=1$ gives the count $\frac{m-1}2$ for odd $m$ (with $c\bmod 1=0$).

*Example.* For $m=64$, $a=21$, $c=5$ the number $d=\gcd(20,64)=4$ and $c\bmod d=1$. The count is $\frac12(64+2-4)=31$, so the probability is $31/64\approx0.484$. For $m=40$, $a=21$, $c=7$ the number $d=\gcd(20,40)=20$ and $c\bmod d=7$, and the count is $\frac12(40+14-20)=17$, so the probability is $0.425$. For $m=100$, $a=21$, $c=3$ the number $d=20$ and the count is $\frac12(100+6-20)=43$, probability $0.43$. A program counted the descents directly for the three generators and found $31$, $17$ and $43$. In the second and third cases $d$ is a half and a fifth of $m$, the situation of a generator with low potency.

*Proof.* The proof is by the sum of the differences $x-s(x)$, which is $0$ because $s$ permutes $\{0,\ldots,m-1\}$ ($\gcd(a,m)=1$). Put $b=a-1$ and $r(x)=(bx+c)\bmod m$. Since $x-s(x)\equiv x-ax-c=-(bx+c)\equiv -r(x)\pmod m$ and $|x-s(x)|<m$, there are three cases. If $r(x)=0$, then $x-s(x)=0$. If $r(x)\ne0$ and $s(x)<x$, then $x-s(x)>0$ and the only value in $(0,m)$ congruent to $-r(x)$ is $m-r(x)$. If $r(x)\ne0$ and $s(x)>x$, then $x-s(x)=-r(x)$. Let $N$ be the number of $x$ with $s(x)<x$. Summing, $0=\sum_x(x-s(x))=\sum_{\text{descents}}(m-r(x))-\sum_{\text{ascents}}r(x)=mN-\sum_x r(x)$, where the terms with $r(x)=0$ add nothing to either side. So $N=\frac1m\sum_{0\le x<m}r(x)$.

It remains to sum $r(x)$. The map $x\mapsto bx \bmod m$ on $\{0,\ldots,m-1\}$ has image the multiples of $d$, namely $m/d$ values, and each value is taken $d$ times, since the kernel is $\{x : bx\equiv0\}=\{0,\frac md,\ldots\}$, a set of $d$ elements. So $r(x)=(bx+c)\bmod m$ takes the values $c_0+dj$, $0\le j<m/d$, with $c_0=c\bmod d$, each exactly $d$ times. The sum is $d\sum_{j<m/d}(c_0+dj)=d\bigl(\frac md c_0+d\frac{(m/d)(m/d-1)}2\bigr)=mc_0+\frac{m(m-d)}2$. Dividing by $m$ gives $N=c_0+\frac{m-d}2$, which is the claim. For $a=1$ the number $b$ is $0$ and $d=m$, and the formula holds with $N=c$. $\blacksquare$

**Definition C3.3.3.3.3 (the generalized Dedekind sum, TAOCP eq. 3.3.3-(16)).** For integers $h$, $k>0$ and $c$, define
$$\sigma(h,k,c)=12\sum_{0\le j<k}\Bigl(\Bigl(\frac jk\Bigr)\Bigr)\Bigl(\Bigl(\frac{hj+c}k\Bigr)\Bigr).$$

Node: 3.3.3-def-dedekind · Lean: not yet stated

*Explanation.* For $c=0$ this is the classical Dedekind sum (with the factor $12$). The term for $j=0$ is $0$, so the sum has $k-1$ terms. The value is a rational number of the form $A+B/k$ with integers $A$ and $B$, and Exercise 3.3.3-17 asks for an algorithm that produces it in that form. The sum arises in the serial correlation because $((x))$ is a shifted version of $x-\lfloor x\rfloor$.

*Example.* For $(h,k,c)=(5,17,3)$ the sum has $16$ nonzero terms. A program with exact fractions found $\sigma(5,17,3)=\frac{33}{17}$, and for $(h,k,c)=(21,64,5)$ it found $\sigma(21,64,5)=\frac94$.

**Theorem C3.3.3.3.4 (the serial correlation over the full period, TAOCP eqs. 3.3.3-(14) and 3.3.3-(17)).** Let $\gcd(a,m)=1$ and $0<c<m$, let $s(x)=(ax+c)\bmod m$, and let $x'$ be the residue with $s(x')=0$. The serial correlation coefficient of Definition C3.3.3.2.20 for the $m$ numbers of one period, read cyclically (so that the pairs are $(x,s(x))$ for all $x$), is

Node: 3.3.3-(17) · Lean: not yet stated

$$C=\frac{m\sum_{x}x\,s(x)-\bigl(\sum_xx\bigr)^2}{m\sum_xx^2-\bigl(\sum_xx\bigr)^2}=\frac{m\,\sigma(a,m,c)-3+6(m-x'-c)}{m^2-1}.$$
Hence $C=\sigma(a,m,c)/m+\varepsilon$ with $|\varepsilon|<6/m$.

*Explanation.* The first expression is the definition. The second replaces the sum of the products $x\,s(x)$, which has $m$ terms, by one Dedekind sum, which the algorithm of the next part finds in $O(\log m)$ steps. Since $m$ is large in practice, $C\approx\sigma(a,m,c)/m$.

*Example.* Take $m=64$, $a=21$, $c=5$. The residue $x'=15$ gives $s(15)=(315+5)\bmod64=0$. Then $C=(64\cdot\frac94-3+6(64-15-5))/(64^2-1)=\frac{144-3+264}{4095}=\frac{405}{4095}=\frac9{91}\approx0.0989$. The program computed the first expression of $C$ directly from the $64$ pairs and found the same fraction $\frac9{91}$. The approximation is $\sigma/m=\frac9{256}\approx0.0352$, and the difference $0.0637$ is below $6/m=0.0938$. As a second test, the same direct computation for $m=2^{16}$ and for $(a,c)=(1021,1)$ and $(75,74)$ matched the second expression exactly (as fractions). The formula needs $c\ne0$: for $m=7$, $a=3$, $c=0$ the direct value is $C=\frac14$ and the second expression gives $\frac{11}{16}$. A program compared the two expressions for all $a$ coprime to $m$ and all $0<c<m$ with $2\le m\le40$ ($12621$ cases) and found no difference, and the largest value of $m|\varepsilon|/6$ was $0.967$. These runs check the formula. They are not a proof.

*Proof.* Not given here. The derivation expresses $s(x)$ with the sawtooth function, $s(x)=m\bigl(\bigl(\frac{ax+c}m\bigr)\bigr)+\frac m2$ for $x\ne x'$, and $s(x')=0$, then uses the sums $\sum x=\frac{m(m-1)}2$ and $\sum x^2=\frac{(m-1)m(2m-1)}6$. The derivation is Exercise 3.3.3-5, and its solution is in X2, Exercise 3.3.3-5. The second expression is a quoted result here.

*Proof of the bound on $\varepsilon$, given the second expression.* Every sawtooth value has absolute value at most $\frac12$, and the term $j=0$ is $0$, so $|\sigma(a,m,c)|\le12(m-1)\cdot\frac14=3(m-1)$. Since $0<c<m$, the residue $x'$ is not $0$, so $1\le x'\le m-1$ and $k=m-x'-c$ satisfies $2-m\le k\le m-2$. Subtracting $\sigma/m$ from the second expression gives $\varepsilon=\dfrac{\sigma-3m+6mk}{m(m^2-1)}$. The numerator is at most $3(m-1)-3m+6m(m-2)=6m^2-12m-3<6(m^2-1)$ and at least $-3(m-1)-3m+6m(2-m)=-6m^2+6m+3>-6(m^2-1)$. Hence $|\varepsilon|<6/m$. $\square$

**Lemma C3.3.3.3.5 (reciprocity law for Dedekind sums, TAOCP Lemma 3.3.3B).** Let $h$, $k$, $c$ be integers with $0\le c<k$, $0<h\le k$ and $\gcd(h,k)=1$. Then

Node: Lemma 3.3.3B · Lean: not yet stated

$$\sigma(h,k,c)+\sigma(k,h,c)=\frac hk+\frac kh+\frac1{hk}+\frac{6c^2}{hk}-6\Bigl\lfloor\frac ch\Bigr\rfloor-3e(h,c),$$
where $e(h,c)=[c=0]+[c\bmod h\ne0]$ (a bracket is $1$ if the statement is true and $0$ otherwise).

*Explanation.* Write $f(h,k,c)$ for the right-hand side. The sum $\sigma(k,h,c)$ equals $\sigma(k\bmod h,h,c\bmod h)$, since the sawtooth function has period $1$ and the argument $\frac{kj+c}h$ changes by an integer when $k$ or $c$ changes by a multiple of $h$. So $\sigma(h,k,c)=f(h,k,c)-\sigma(k\bmod h,h,c\bmod h)$, with the new first argument smaller than the old one.

*Example.* For $(h,k,c)=(5,17,3)$ the correction is $e(5,3)=0+1=1$ and $f=\frac5{17}+\frac{17}5+\frac1{85}+\frac{54}{85}-0-3=\frac{114}{85}$. The two sums are $\sigma(5,17,3)=\frac{33}{17}$ and $\sigma(17,5,3)=-\frac35$, and $\frac{33}{17}-\frac35=\frac{165-51}{85}=\frac{114}{85}$ as claimed. A program tested the identity on all $19021$ triples with $1\le h\le k\le45$, $\gcd(h,k)=1$ and $0\le c<k$, with exact fractions, and found no exception.

*Proof.* Not given here. The book reduces the lemma to the case $c=0$ by Exercise 3.3.3-6, and proves that case with sums over complex $k$th roots of unity (a proof of L. Carlitz). An elementary proof of the case $c=0$ from the reciprocity law of Exercise 1.2.4-45 is Exercise 3.3.3-7. The case $c=0$ is the classical reciprocity law of Dedekind. This is a quoted result. $\square$

**Theorem C3.3.3.3.6 (the closed form in the partial quotients, TAOCP Theorem 3.3.3D).** Let $0<h\le k$, $0\le c<k$, $\gcd(h,k)=1$. Put $m_1=k$, $m_2=h$, $c_1=c$ and for $j\ge1$ form the tableau $a_j=\lfloor m_j/m_{j+1}\rfloor$, $b_j=\lfloor c_j/m_{j+1}\rfloor$, $m_{j+2}=m_j\bmod m_{j+1}$, $c_{j+1}=c_j\bmod m_{j+1}$, until $m_{t+1}=1$ (so that $m_{t+2}=0$ and $c_{t+1}=0$). Let $s$ be the least index with $c_s=0$, and let $h'$ be the integer with $hh'\equiv1\pmod k$ and $0<h'\le k$. Then
$$\sigma(h,k,c)=\frac{h+h'}k+\sum_{1\le j\le t}(-1)^{j+1}\Bigl(a_j-6b_j+\frac{6c_j^2}{m_jm_{j+1}}\Bigr)+3\bigl((-1)^s+\delta_{s1}\bigr)-2+(-1)^t.$$

Node: Theorem 3.3.3D · Lean: not yet stated

*Explanation.* The numbers $a_1,\ldots,a_t$ are the partial quotients of $h/k$, the quotients of the division steps of Euclid's algorithm on $(k,h)$. The theorem says that $\sigma$ is the alternating sum $a_1-a_2+a_3-\cdots$, plus terms that are bounded by $a_j$ again, plus $O(1)$. This is why small partial quotients mean a small sum. The term $\frac{h+h'}k$ is in $(0,2]$.

*Example.* Take $(h,k,c)=(5,17,3)$. The tableau is $m=(17,5,2,1)$, $c=(3,3,1,0)$, so $t=3$, $a=(3,2,2)$ and $b=(0,1,1)$, and $s=4$ because $c_4=0$ is the first zero. Also $h'=7$, since $5\cdot7=35\equiv1\pmod{17}$. The sum has the terms $+(3-0+\frac{54}{85})$, $-(2-6+\frac{27}5)$, $+(2-6+3)$, and the constant is $3((-1)^4+0)-2+(-1)^3=0$. So $\sigma=\frac{12}{17}+\bigl(3+\frac{54}{85}\bigr)+\bigl(4-\frac{27}5\bigr)-1=\frac{60+510+54-459}{85}=\frac{165}{85}=\frac{33}{17}$, which agrees with the two earlier computations. A program tested the formula on all $19021$ triples of the previous example and found no exception.

*Proof.* Not given here. The book finds the pattern for $t=4$ by adding up the terms of $t$ applications of Lemma 3.3.3B, and states the general case. The partial sum $\frac{1}{m_1m_2}-\frac1{m_2m_3}+\cdots$ is evaluated by the continuant identities of Section 4.5.3. This is a quoted result, checked by the program above. The algorithm above does not need it. $\square$

**Theorem C3.3.3.3.7 (a bound on a Dedekind sum, TAOCP Theorem 3.3.3K).** Under the assumptions of Theorem 3.3.3D,
$$-\frac12\sum_{\substack{1\le j\le t\\ j\ \mathrm{odd}}}a_j-\sum_{\substack{1\le j\le t\\ j\ \mathrm{even}}}a_j\ \le\ \sigma(h,k,c)\ \le\ \sum_{\substack{1\le j\le t\\ j\ \mathrm{odd}}}a_j+\frac12\sum_{\substack{1\le j\le t\\ j\ \mathrm{even}}}a_j-\frac12.$$

Node: Theorem 3.3.3K · Lean: not yet stated

*Explanation.* The bounds depend only on the partial quotients of $h/k$, not on $c$. With $h=a$ and $k=m$ they bound the serial correlation $C\approx\sigma(a,m,c)/m$ for every increment $c$ at once.

*Example.* For $(21,64,5)$ the quotients are $a=(3,21)$. The odd-indexed sum is $3$ and the even-indexed sum is $21$, so the bounds are $-\frac32-21=-22.5$ and $3+\frac{21}2-\frac12=13$, and $\sigma=\frac94$ lies between them. The table gives four generators with the values computed by the algorithm of the next part and the bounds of the theorem. All have $c$ odd and $a\equiv1\pmod4$, so they have full period (Section 3.2.1.2). The last column is $\sigma/m$, which is $C$ up to an error below $6/m$.

| $m$ | $a$ | $c$ | $t$ | $\sum a_j$ | $\sigma(a,m,c)$ | bounds of Theorem 3.3.3K | $\sigma/m$ |
|---|---|---|---|---|---|---|---|
| $2^{32}$ | $1664525$ | $1$ | $12$ | $2833$ | $2349.9697$ | $[-1538,2711]$ | $5.47\cdot10^{-7}$ |
| $2^{32}$ | $1664525$ | $12345$ | $12$ | $2833$ | $2554.4583$ | $[-1538,2711]$ | $5.95\cdot10^{-7}$ |
| $2^{32}$ | $22695477$ | $1$ | $13$ | $275$ | $228.1303$ | $[-148,264]$ | $5.31\cdot10^{-8}$ |
| $2^{32}$ | $22695477$ | $12345$ | $13$ | $275$ | $177.7246$ | $[-148,264]$ | $4.14\cdot10^{-8}$ |
| $2^{31}$ | $1103515245$ | $1$ | $22$ | $75$ | $19.5692$ | $[-52,60]$ | $9.11\cdot10^{-9}$ |
| $2^{31}$ | $1103515245$ | $12345$ | $22$ | $75$ | $18.6041$ | $[-52,60]$ | $8.66\cdot10^{-9}$ |
| $2^{48}$ | $25214903917$ | $1$ | $16$ | $11287$ | $11087.1217$ | $[-5694,11236]$ | $3.94\cdot10^{-11}$ |
| $2^{48}$ | $25214903917$ | $12345$ | $16$ | $11287$ | $11142.5353$ | $[-5694,11236]$ | $3.96\cdot10^{-11}$ |

Each row was computed by the algorithm with exact fractions and rounded to the digits shown. The values are all inside the bounds. The bounds are of the size of $\sum a_j$ and so are the values of $\sigma$ in the first, second and fourth pair of rows, while for $a=1103515245$ the value of $\sigma$ is far below the upper bound. The value of $c$ changes $\sigma$ by a few percent only. Every $C$ in the table is below $6\cdot10^{-7}$, far below $1/\sqrt m$.

*Proof.* Not given here. The book cites D. E. Knuth, Acta Arithmetica 33 (1977), 297-325, where the bounds are proved and shown to be nearly best possible for large partial quotients. This is a quoted result. A program tested the inequality on all $19021$ triples of the previous examples, and found no exception. The smallest distance to a bound among those triples was $\frac1{22}$, at $(h,k,c)=(1,44,22)$. $\square$

**Estimate (the correlation of a general multiplier, TAOCP eq. 3.3.3-(39)).** One application of Lemma 3.3.3B gives $\sigma(a,m,c)\approx\frac ma+\frac{6c^2}{am}-\frac{6c}a-\sigma(m,a,c)$, and $|\sigma(m,a,c)|<a$ (Exercise 3.3.3-12). Hence
$$C\approx\frac1a\Bigl(1-6\frac cm+6\Bigl(\frac cm\Bigr)^2\Bigr),\qquad\text{with an error below }\frac{a+6}m.$$

Node: 3.3.3-(39) · Lean: not yet stated

*Explanation.* This was the first theoretical result on the randomness of congruential generators. It is correct and it was widely misused. First, the main term is about $\frac1a$ and the error bound is about $\frac am$. The two are equal at $a=\sqrt m$, and for larger $a$ the bound is larger than the estimate, so the estimate says nothing. People concluded that $a$ near $\sqrt m$ is best, but a typical multiplier of any size has a $C$ far below $1/\sqrt m$ (Theorem 3.3.3K). Second, the factor $1-6x+6x^2$ vanishes at $x=\frac12\pm\frac{\sqrt3}6$, so it seems that this $c$ makes $C$ vanish. For a good multiplier the value of $c$ has little effect. Third, a small $C$ over the full period does not ensure that $C$ is small on a block of $1000$ consecutive terms, and it does not ensure that the other tests succeed.

*Example.* Take $m=2^{20}$ and $c$ odd. The table lists, for four pairs $(a,c)$ with $a\equiv1\pmod4$, the exact $C$ (computed by the sum and verified against the second expression of the previous theorem as a fraction), and the estimate. The value $c=221591$ is the odd integer nearest to $(\frac12-\frac{\sqrt3}6)m$.

| $a$ | $c$ | partial quotients of $a/m$ (and their sum) | exact $C$ | estimate (39) |
|---|---|---|---|---|
| $1021$ | $1$ | $1027,113,2,4$ ($1146$) | $8.76\cdot10^{-4}$ | $9.79\cdot10^{-4}$ |
| $1021$ | $221591$ | the same | $-8.84\cdot10^{-5}$ | $-2.65\cdot10^{-9}$ |
| $615949$ | $1$ | $1,1,2,2,1,3,1,1,22,7,46$ ($87$) | $5.14\cdot10^{-5}$ | $1.62\cdot10^{-6}$ |
| $615949$ | $221591$ | the same | $-1.95\cdot10^{-5}$ | $-4.39\cdot10^{-12}$ |

For $a=1021$ the estimate with the special $c$ is nearly $0$ while the true value is $-8.84\cdot10^{-5}$, which is within the error bound $(a+6)/m\approx9.8\cdot10^{-4}$ of (39), so there is no contradiction, and it is more than $10^4$ times the estimate in absolute value. For $a=615949$ the estimate is not informative at all, since the error bound is above $0.58$.

*Proof.* Not given here. The estimate comes from one use of Lemma 3.3.3B in $\sigma(a,m,c)$, the formula (17) for $C$ and the bound on $|\sigma(m,a,c)|$ of Exercise 3.3.3-12, with the terms that do not depend on $a$ and $c$ in a simple way gathered in the error. The constant $a+6$ of the error is a quoted result. A program compared the exact $C$ with the estimate for all $a$ coprime to $m$ and $0<c<m$ with $2\le m<120$ ($342983$ cases) and found the difference below $(a+6)/m$ in every case, the largest ratio being $0.967$. $\square$

### Algorithms and programs

**Algorithm C3.3.3.3.8 (a Dedekind sum by reciprocity, handbook 3.3.3-alg-dedekind).** Input: integers $h$, $k$, $c$ with $0<h\le k$, $\gcd(h,k)=1$ and $0\le c<k$. Output: the rational number $\sigma(h,k,c)$.

Node: 3.3.3-alg-dedekind · Lean: not yet stated

*The idea.* Apply Lemma 3.3.3B again and again. Each application peels off the explicit term $f$ and replaces the problem by a smaller one with the sign reversed. The remaining sum ends when the first argument is $0$, because $\sigma(0,1,0)=0$.

*The steps.*

```text
acc <- 0 ; sgn <- +1
while h > 0:
    acc <- acc + sgn * f(h, k, c)
    (h, k, c) <- (k mod h, h, c mod h)
    sgn <- -sgn
return acc
```

Here $f(h,k,c)=\frac hk+\frac kh+\frac1{hk}+\frac{6c^2}{hk}-6\lfloor c/h\rfloor-3e(h,c)$. All arithmetic uses exact fractions.

*A worked run.* Take $(h,k,c)=(5,17,3)$.

| Pass | $(h,k,c)$ at the top | sign | $f(h,k,c)$ | $acc$ after the pass |
|---|---|---|---|---|
| 1 | $(5,17,3)$ | $+$ | $\frac{114}{85}$ | $\frac{114}{85}$ |
| 2 | $(2,5,3)$ | $-$ | $-\frac35$ | $\frac{114}{85}+\frac{51}{85}=\frac{165}{85}$ |
| 3 | $(1,2,1)$ | $+$ | $0$ | $\frac{165}{85}=\frac{33}{17}$ |

After pass $3$ the triple is $(2\bmod1,1,1\bmod1)=(0,1,0)$, the loop stops, and the result is $\frac{33}{17}$, which equals the direct sum of the definition. A second run, $(h,k,c)=(21,64,5)$, has two passes: $(21,64,5)$ with $f=\frac{41}{84}$, then $(64\bmod21,21,5\bmod21)=(1,21,5)$ with sign $-$ and $f=-\frac{37}{21}$. The result is $\frac{41}{84}+\frac{37}{21}=\frac{41+148}{84}=\frac{189}{84}=\frac94$. The program printed the same two lists of values.

*Correctness.* The invariant at the top of the loop is: the wanted sum equals $acc+sgn\cdot\sigma(h,k,c)$, and the triple $(h,k,c)$ satisfies $0<h\le k$ (or $h=0$ at the end), $\gcd(h,k)=1$ and $0\le c<k$. It holds at the start with $acc=0$ and $sgn=1$. A pass adds $sgn\cdot f$ and replaces $\sigma(h,k,c)$ by $f-\sigma(k\bmod h,h,c\bmod h)$ with the sign changed, which is Lemma 3.3.3B together with the period property. The new triple has $0\le k\bmod h<h$, $\gcd(k\bmod h,h)=\gcd(k,h)=1$ and $0\le c\bmod h<h$, so the hypotheses hold again. The first argument is the remainder of a division, so it decreases and the loop stops with $h=0$, which for $\gcd=1$ means $k=1$ and $c=0$. Then $\sigma(0,1,0)=12\cdot((0))((0))=0$, so the wanted sum is $acc$. When $k=1$ at the start, the triple is $(1,1,0)$, and one pass gives $f(1,1,0)=1+1+1-3=0$ as it should.

*Cost.* The sequence $k,h,k\bmod h,\ldots$ is the sequence of remainders of Euclid's algorithm on $(k,h)$, and the loop makes one pass per division step. The number of division steps is at most $\log_\varphi k$ (Theorem 4.5.3F of the book, quoted), where $\varphi=\frac{1+\sqrt5}2$. For $m=2^{32}$ this is at most $46$ passes. A pass costs a constant number of arithmetic operations on fractions with numerators and denominators of $O(\log k)$ bits. Exercise 3.3.3-17 asks for a version in integers only with constant storage.

*Use for a generator.* To find the serial correlation of the full period of a generator $(a,c,m)$ with $\gcd(a,m)=1$ and $0<c<m$, run the algorithm on $(h,k,c)=(a,m,c)$ to get $\sigma$, find $x'=(-c\,a^{-1})\bmod m$ (the one residue that maps to $0$) and evaluate the second expression of the theorem on the serial correlation. For $(m,a,c)=(64,21,5)$ this gives $x'=15$ and $C=\frac9{91}$ as in the example of that theorem. The cost is $O(\log m)$ passes plus one modular inverse.

### The exercises

The table lists the 28 exercises of Section 3.3.3.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.3.3-1 | 10 | M | K3 | not yet stated | X2, Exercise 3.3.3-1 |
| 3.3.3-2 | 22 | HM | K3 | not yet stated | X2, Exercise 3.3.3-2 |
| 3.3.3-3 | 23 | M | K1 | not yet stated | X2, Exercise 3.3.3-3 |
| 3.3.3-4 | 19 | ▶ M | K3 | not yet stated | X2, Exercise 3.3.3-4 |
| 3.3.3-5 | 21 | M | K1 | not yet stated | X2, Exercise 3.3.3-5 |
| 3.3.3-6 | 27 | M | K1 | not yet stated | X2, Exercise 3.3.3-6 |
| 3.3.3-7 | 24 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.3-7 |
| 3.3.3-8 | 34 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.3-8 |
| 3.3.3-9 | 40 | M | K1 | not yet stated | X2, Exercise 3.3.3-9 |
| 3.3.3-10 | 20 | M | K1 | not yet stated | X2, Exercise 3.3.3-10 |
| 3.3.3-11 | 30 | M | K1 | not yet stated | X2, Exercise 3.3.3-11 |
| 3.3.3-12 | 24 | M | K1 | not yet stated | X2, Exercise 3.3.3-12 |
| 3.3.3-13 | 24 | M | K1 | not yet stated | X2, Exercise 3.3.3-13 |
| 3.3.3-14 | 20 | ▶ M | K3 | not yet stated | X2, Exercise 3.3.3-14 |
| 3.3.3-15 | 21 | M | K1 | not yet stated | X2, Exercise 3.3.3-15 |
| 3.3.3-16 | 24 | M | K1 | not yet stated | X2, Exercise 3.3.3-16 |
| 3.3.3-17 | 22 | M | K5 | not yet stated | X2, Exercise 3.3.3-17 |
| 3.3.3-18 | 23 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.3-18 |
| 3.3.3-19 | 23 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.3-19 |
| 3.3.3-20 | 29 | M | K1 | not yet stated | X2, Exercise 3.3.3-20 |
| 3.3.3-21 | 23 | ▶ HM | K3 | not yet stated | X2, Exercise 3.3.3-21 |
| 3.3.3-22 | 22 | ▶ M | K3 | not yet stated | X2, Exercise 3.3.3-22 |
| 3.3.3-23 | 28 | M | K3 | not yet stated | X2, Exercise 3.3.3-23 |
| 3.3.3-24 | 29 | M | K3 | not yet stated | X2, Exercise 3.3.3-24 |
| 3.3.3-25 | 25 | ▶ M | K3 | not yet stated | X2, Exercise 3.3.3-25 |
| 3.3.3-26 | 21 | M | K3 | not yet stated | X2, Exercise 3.3.3-26 |
| 3.3.3-27 | 32 | M | K3 | not yet stated | X2, Exercise 3.3.3-27 |
| 3.3.3-28 | 35 | M | K3 | not yet stated | X2, Exercise 3.3.3-28 |

Do the exercises in the order of the table. Exercises 1 to 3 are about the sawtooth function, 4 ties the number $d$ of Theorem 3.3.3P to the potency, and 5 is the derivation of (17). Exercises 6 to 9 prove the reciprocity law and a reciprocity law with three arguments. Exercises 10 to 13 and 15 extend the Dedekind sums to other arguments, and 12 is the bound used in (39). Exercise 14 shows that a correlation over the period can differ greatly from the correlation of a block. Exercises 16 and 17 give the integer form of the algorithm. Exercise 18 sums over part of the range, and exercises 19 and 20 apply Dedekind sums to the serial test and to three consecutive descents. The second set, exercises 21 to 28, replaces the integer averages by averages over real numbers, which are approximate and easier.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section, and nothing of this section is stated in Lean yet. The finite statements are the natural first ones: the identity of Theorem 3.3.3P for given $m$, $a$, $c$ (a computation), the oddness and periodicity of the sawtooth function, and Lemma 3.3.3B for a range of $(h,k,c)$.

### Notes and history

Quoted without proof here: the second expression for $C$ (derived in Exercise 3.3.3-5), Lemma 3.3.3B (Carlitz, with Exercises 3.3.3-6 and 3.3.3-7), Theorem 3.3.3D, Theorem 3.3.3K and the error term of (39). Each was checked by program with exact fractions on the ranges stated above. The proof of Theorem 3.3.3P, the bound $|\varepsilon|<6/m$ given the second expression for $C$, and the correctness and cost of the algorithm are given in full. The handbook's proof of Theorem 3.3.3P differs from the book's, which sums floors by the formula of Exercise 1.2.4-37 and then by sawtooth values: the handbook compares the differences $x-s(x)$ with remainders and sums the remainders by a coset count.

The book credits the estimate (39) to R. R. Coveyou (JACM 7 (1960), who averaged over real $x$) and M. Greenberger (Math. Comp. 15 (1961), a rigorous error term), and Theorem 3.3.3D to the work of U. Dieter (Math. Comp. 25 (1971)). It also states that the average of $\sum a_j$ over multipliers coprime to $m$ is $\frac6{\pi^2}(\ln m)^2+O\bigl((\log m)(\log\log m)^4\bigr)$ (Exercise 4.5.3-35), so that a random multiplier has a small serial correlation with high probability. The reference for Dedekind sums that the book gives is the monograph of Rademacher and Grosswald (1972). The outline of this volume put the discrepancy of a sequence in this section. In the book, the discrepancy and its bound by the spectral test are in Section 3.3.4, and the chapter on that section defines it.
