---
title: Solutions to Chapter 12
sources: [Knu98, FlSe09, GrKn90, dBr81]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 12: Digital trees and partitions

### Section 12.1: Random tries and Patricia trees

**Exercise 12.1-1.** Put $n=4$ in the binomial forms. For the size, $s_4=\sum_{k=2}^4(-1)^k\binom4k\frac{k-1}{1-2^{1-k}}=6\cdot2-4\cdot\frac83+\frac{24}7=12-\frac{32}3+\frac{24}7=\frac{100}{21}$. For the depth, $4D_4=6\cdot4-4\cdot4+\frac{32}7=\frac{88}7$, so $D_4=\frac{22}7$. A Patricia tree of $4$ keys has $3$ internal nodes and the trie has $s_4$, so the mean number of one-way nodes is $\frac{100}{21}-3=\frac{37}{21}$.

**Exercise 12.1-2.** The terms for $n=3$ are $k=2$: $3\cdot1\cdot2=6$, and $k=3$: $-1\cdot2\cdot\frac43=-\frac83$, with sum $\frac{10}3$. For $n=5$ the four terms are $20$, $-\frac{80}3$, $\frac{120}7$ and $-\frac{64}{15}$, which over the denominator $105$ are $2100-2800+1800-448=652$, so $s_5=\frac{652}{105}$.

**Exercise 12.1-3.** Integrate by parts. Since $g'(x)=xe^{-x}$, $\int_0^\infty g(x)x^{s-1}dx=\bigl[g(x)x^s/s\bigr]_0^\infty-\frac1s\int_0^\infty xe^{-x}x^sdx$. The boundary term vanishes at $0$ because $g(x)=O(x^2)$ and $\operatorname{Re}s>-2$, and at $\infty$ because $g\to1$ and $\operatorname{Re}s<0$. What is left is $-\Gamma(s+2)/s$. At $s=-1$ this is $-\Gamma(1)/(-1)=1$. Directly, $\int_0^\infty g(x)x^{-2}dx=[-g/x]_0^\infty+\int_0^\infty g'(x)/x\,dx=0+\int_0^\infty e^{-x}dx=1$.

**Exercise 12.1-4.** The idea is that only the base of the logarithm changes. At level $d$ there are $M^d$ words, each is below a node with probability computed with $p=M^{-d}$, so $s_n=\sum_dM^d\bigl(1-(1-p)^n-np(1-p)^{n-1}\bigr)$. The Poisson form is $F_M(x)=\sum_dM^dg(x/M^d)$, whose transform is $-\Gamma(s+2)/(s(1-M^{1+s}))$ on $(-2,-1)$. The poles on $\operatorname{Re}s=-1$ are at $-1+2\pi ik/\ln M$. At $s=-1$ the denominator is $1-M^{1+s}=-(s+1)\ln M+\cdots$, so the residue is $-1/\ln M$, which gives the term $x/\ln M$, and the other poles give $x\,\delta(\log_Mx)$ with $\delta$ of period $1$ and mean $0$, by the argument of Section 12.1. The return from $F_M(n)$ to $s_n$ costs $O(1)$ by the same inequality. The values of $1/\ln M$ are $0.910239$, $0.721348$ and $0.360674$ for $M=3,4,16$.

**Exercise 12.1-5.** The one-way nodes are the nodes of the trie that are not nodes of the Patricia tree, so their number is $s_n-(n-1)$, with mean $n/\ln2+n\delta_S(\log_2n)-n+O(1)=n(1/\ln2-1)+n\delta_S+O(1)$. For $n=4$ it is $\frac{100}{21}-3=\frac{37}{21}$.

**Exercise 12.1-6.** The terms for $k$ and $-k$ are complex conjugates, because $\overline{\Gamma(s)}=\Gamma(\bar s)$ and $\overline{\chi_k}=\chi_{-k}$, so the series is real. It has no term with $k=0$ and each term $e^{-2\pi iku}$ with $k\ne0$ has integral $0$ over a period, so the mean is $0$ (the series converges absolutely, by the decay of $\Gamma$, and may be integrated termwise).

**Exercise 12.1-7.** By the reflection formula $\Gamma(iy)\Gamma(1-iy)=\pi/\sin(\pi iy)=\pi/(i\sinh\pi y)$ and $\Gamma(1-iy)=-iy\,\Gamma(-iy)$, so $|\Gamma(iy)|^2=\Gamma(iy)\Gamma(-iy)=\pi/(y\sinh\pi y)$. Then $|\Gamma(1+iy)|^2=y^2|\Gamma(iy)|^2=\pi y/\sinh\pi y$. For $y=2\pi/\ln2=9.0647$ the coefficient of $e^{\mp2\pi iu}$ in $\delta_S$ has modulus $\frac1{\ln2}|\Gamma(1+iy)|/|1-iy|=7.81836\cdot10^{-7}$, computed with mpmath at $40$ digits.

**Exercise 12.1-8.** A node at level $d$ has exactly two keys below it with probability $\binom n2p^2(1-p)^{n-2}$, $p=2^{-d}$, so the mean number of such nodes is $\sum_d2^d\binom n2p^2(1-p)^{n-2}$. The Poisson form is $H(x)=\sum_d2^dh(x/2^d)$ with $h(y)=\frac12y^2e^{-y}$, and $h^*(s)=\frac12\Gamma(s+2)$ for $\operatorname{Re}s>-2$, so $H^*(s)=\Gamma(s+2)/(2(1-2^{1+s}))$ on $(-2,-1)$. The pole at $s=-1$ has residue $-1/(2\ln2)$, which gives $x/(2\ln2)$, and the other poles of the same line give the periodic term. At $n=1000$ the exact sum is $721.3534$ and $n/(2\ln2)=721.3475$.

**Exercise 12.1-9.** The new key follows its own prefixes, and it reads a bit at its prefix $w$ of length $d$ exactly when $w$ is an internal node, that is, when at least two of the $n$ keys begin with $w$. This has probability $1-(1-p)^n-np(1-p)^{n-1}$, $p=2^{-d}$, so the mean number of bits read is $u_n=\sum_{d\ge0}\bigl(1-(1-p)^n-np(1-p)^{n-1}\bigr)$. The Poisson form $\sum_dg(x/2^d)$ has the transform $-\Gamma(s+2)/(s(1-2^s))$ on $(-2,0)$. At $s=0$ one has $1-2^s=-s\ln2(1+\frac12s\ln2+\cdots)$ and $\Gamma(2+s)=1+(1-\gamma)s+\cdots$, so the residue of the transform times $x^{-s}$ is $\frac1{\ln2}\bigl(1-\gamma-\frac12\ln2-\ln x\bigr)$ and its negative gives $\log_2x+\frac{\gamma-1}{\ln2}+\frac12$. The other poles are at $\chi_k$ and give $\delta$. The constant is $-0.10995$. The return from the Poisson form to $n$ is $O(1/n)$ by the inequality of the section.

**Exercise 12.1-10.** The transform is $F^*(s)=-\Gamma(s+2)/(s(1-2^{1+s}))$ on $(-2,-1)$. The function $\Gamma(s+2)$ has no poles to the right of $-2$, and $1/(1-2^{1+s})$ has its poles only on the line $\operatorname{Re}s=-1$. So the only poles with $\operatorname{Re}s>-1$ are the simple pole of $1/s$ at $s=0$, with residue $-\Gamma(2)/(1-2)=1$, and the poles on $\operatorname{Re}s=-1$ give $x/\ln2+x\delta_S$. By the lemma on shifting the line, with decay as in the section, the contributions are $x/\ln2+x\delta_S(\log_2x)-1+O(x^{-M})$ for every $M$. At $x=10$ the value $F(10)=13.42695255$ differs from $x/\ln2+x\delta_S-1$ by $2.1642\cdot10^{-8}$.

### Section 12.2: Radix exchange sorting and digital search trees

**Exercise 12.2-1.** The idea is to use the formula $B_n=nD_n$ and then check by the recurrence. From the table, $D_4=\frac{22}7$, so $B_4=\frac{88}7$. The recurrence is $B_4=4+\frac18\bigl(\binom42B_2+\binom43B_3+B_4\bigr)=4+\frac18(24+32+B_4)$, so $\frac78B_4=11$ and $B_4=\frac{88}7$.

**Exercise 12.2-2.** The recurrence at $n=3$ is $B_3=3+\frac14\bigl(\binom32B_2+B_3\bigr)=3+\frac14(12+B_3)$ with $B_2=4$ (from $B_2=2+\frac12B_2$). Thus $\frac34B_3=6$ and $B_3=8$.

**Exercise 12.2-3.** Here $a_n=n(n-1)$, so $A(z)=z^2e^z$ and $\tilde a(z)=z^2$, with $\tilde a_2=2$ and $\tilde a_k=0$ for $k\ge3$. The first formula gives $x_n=\binom n2\cdot2/(1-\frac12)=2n(n-1)$. For $n=3$ the recurrence is $x_3=6+\frac14(3x_2+x_3)$ with $x_2=4$, so $\frac34x_3=9$ and $x_3=12=2\cdot3\cdot2$.

**Exercise 12.2-4.** The idea is that the Poisson transform of $B_n$ needs only $\tilde a$ for $a_n=n[n\ge2]$. Here $A(z)=ze^z-z$, so $\tilde a(z)=z-ze^{-z}=z(1-e^{-z})$. The second formula of the binary recurrence gives $\sum_nB_ne^{-z}z^n/n!=\sum_d2^d\frac z{2^d}\bigl(1-e^{-z/2^d}\bigr)=zU(z)$.

**Exercise 12.2-5.** Euler's identity at $x=2^{-(k-1)}$ with $k=2$ reads $Q_0=1=Q_\infty\sum_m2^{-m}/Q_m$. Numerically $Q_\infty=0.2887881$ and the sum is $\sum_m2^{-m}/Q_m=3.4627\ldots$, whose product with $Q_\infty$ is $1.0000$ (the product computed with mpmath to $60$ digits is $1$ to $10$ places).

**Exercise 12.2-6.** The terms of $T_4=\sum_{k=2}^4(-1)^k\binom4kQ_{k-2}$ are $6\cdot1$, $-4\cdot\frac12$, $1\cdot\frac38$, with sum $\frac{35}8$. By the recurrence at $n=3$, $T_4=3+\frac14\bigl(T_0+3T_1+3T_2+T_3\bigr)=3+\frac14\bigl(3+\frac52\bigr)=3+\frac{11}8=\frac{35}8$.

**Exercise 12.2-7.** The idea is to count pairs. Since $\frac1{2^k-1}=\sum_{j\ge1}2^{-kj}$, $\alpha=\sum_{k,j\ge1}2^{-kj}=\sum_{m\ge1}d(m)2^{-m}$, where $d(m)$ is the number of ways to write $m=kj$. The terms $d(m)2^{-m}$ for $m\le40$ give $\alpha=1.606695$, and the direct sum of $1/(2^k-1)$ gives $1.6066952$.

**Exercise 12.2-8.** Take $1+T_n/n=1+\log_2n+c_T+\bigl(\log_2n+O(1)\bigr)/n$ with $c_T=-1.7166440$. At $n=1000$, $1+9.9657843-1.7166440=9.2491$. The $\log_2n/n$ term adds $0.0100$, and the remaining $O(1)/n$ is about $0.001$ (the numbers of the section give the difference $1.0$), so the sum is $9.2601$ as computed from the exact $T_{1000}$.

**Exercise 12.2-9.** The idea is to factor $e^{-mp}-(1-p)^m$ as a geometric difference. Since $1-p\le e^{-p}$, the left inequality holds. For the right one, $e^{-mp}-(1-p)^m=\bigl(e^{-p}-(1-p)\bigr)\sum_{j=0}^{m-1}e^{-jp}(1-p)^{m-1-j}$. Each term of the sum is at most $e^{-(m-1)p}$, and $e^{-p}-1+p\le\frac12p^2$ by Taylor's formula with remainder, so the difference is at most $\frac12mp^2e^{-(m-1)p}$.

**Exercise 12.2-10.** Near $s=0$ the factors of the denominator $\prod_{i\ge0}(1-2^{1+s-i})$ are: for $i=0$, $1-2^{1+s}=-(1+2s\ln2+\cdots)$; for $i=1$, $1-2^s=-s\ln2\,(1+\frac12s\ln2+\cdots)$; and for $i\ge2$ the product $\prod_{j\ge1}(1-2^{s-j})=Q_\infty(1-\alpha s\ln2+\cdots)$. The product of the three is $s\ln2\,Q_\infty\bigl(1+(\frac52-\alpha)s\ln2+\cdots\bigr)$. The numerator is $Q_\infty\Gamma(s)x^{-s}=Q_\infty\frac1s(1-\gamma s-s\ln x+\cdots)$. So the integrand is $\frac1{s^2\ln2}\bigl(1-(\gamma+\ln x+(\frac52-\alpha)\ln2)s+\cdots\bigr)$, with residue $-\log_2x-\frac\gamma{\ln2}-\frac52+\alpha$. The negative of it is $\log_2x+\frac\gamma{\ln2}+\frac52-\alpha=\log_2x+1.72605$. Numerically, the difference between $\Phi(x)$ and $x\log_2x+x(c_T+\delta_T)+\log_2x$ is $1.77346$, $1.73085$, $1.72653$, $1.72610$ for $x=10,10^2,10^3,10^4$, computed with mpmath at $80$ digits, which tends to the constant.

### Section 12.3: The number of partitions

**Exercise 12.3-1.** The idea is to sort by the largest part. Largest part $6$: $6$. Largest part $5$: $5+1$. Largest part $4$: $4+2$, $4+1+1$. Largest part $3$: $3+3$, $3+2+1$, $3+1+1+1$. Largest part $2$: $2+2+2$, $2+2+1+1$, $2+1+1+1+1$. Largest part $1$: $1+1+1+1+1+1$. The counts $1+1+2+3+3+1$ add to $11$.

**Exercise 12.3-2.** The recurrence is $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+p(n-12)+\cdots$. For $n=11$, $p(11)=p(10)+p(9)-p(6)-p(4)=42+30-11-5=56$. For $n=12$, $p(12)=p(11)+p(10)-p(7)-p(5)+p(0)=56+42-15-7+1=77$.

**Exercise 12.3-3.** $C=\pi\sqrt{2/3}=2.56510$, $e^{10C}=1.3\cdot10^{11}$ and $\ell(100)=e^{10C}/(4\sqrt3\cdot100)=1.99281\cdot10^8$. The ratio is $190569292/199280890=0.95628$.

**Exercise 12.3-4.** The idea is to look at the trivial zeros. Write $\Gamma(s)\zeta(s)\zeta(s+1)$. At $s=-n$ with $n\ge2$ the gamma function has a simple pole, and one of $n$ and $n-1$ is an even integer at least $2$, so one of $\zeta(-n)$ and $\zeta(-n+1)$ is a trivial zero of the zeta function. The zero cancels the pole. So there is no pole at $-2,-3,-4,-5,\ldots$, and the integrand has no poles with $\operatorname{Re}s<-1$. Moving the line to $\operatorname{Re}s=-M$, for which the growth of $\zeta$ is polynomial in $|t|$ by the functional equation, leaves a remainder $O(|w|^M)$ for every $M$. So, for $|\arg w|\le\frac\pi4$, the error of the three-term expression is smaller than any power of $|w|$, in agreement with the size $e^{-4\pi^2/t}$ for real $w$.

**Exercise 12.3-5.** The gamma function has at $s=-1$ the residue $-1$, and $\zeta(-1)=-\frac1{12}$, $\zeta(0)=-\frac12$, $w^{-s}=w$. So the residue of $\Gamma(s)\zeta(s)\zeta(s+1)w^{-s}$ is $-1\cdot(-\frac1{12})(-\frac12)w=-\frac w{24}$.

**Exercise 12.3-6.** The idea is that $P(z)=Q(z)P(z^2)$. Then $\ln Q(e^{-t})=\ln P(e^{-t})-\ln P(e^{-2t})$. By the theorem at $w=t$ and $w=2t$ the difference is $\frac{\pi^2}{6t}-\frac{\pi^2}{12t}+\frac12\ln\frac t{2t}-\frac t{24}+\frac{2t}{24}+O(t^{3/2})=\frac{\pi^2}{12t}-\frac12\ln2+\frac t{24}+O(t^{3/2})$.

**Exercise 12.3-7.** The sum $\sum_np(n)e^{-nt}=P(e^{-t})$ and $\ln P(e^{-t})=\sum_m\frac1{m(e^{mt}-1)}<\sum_m\frac1{m^2t}=\frac{\pi^2}{6t}$, so $P(e^{-t})<e^{\pi^2/(6t)}$. Since every term of the sum is nonnegative, $p(n)e^{-nt}<e^{\pi^2/(6t)}$, that is, $p(n)<\exp(\frac{\pi^2}{6t}+nt)$. Choosing $t=\pi/\sqrt{6n}$ gives $p(n)<e^{\pi\sqrt{2n/3}}$.

**Exercise 12.3-8.** Let $c=\cos\phi$ and $f(c)=\frac{rc-r^2}{1+r^2-2rc}$, the real part of $q/(1-q)$. The derivative is $f'(c)=\frac{r(1+r^2-2rc)+2r(rc-r^2)}{(1+r^2-2rc)^2}=\frac{r(1-r^2)}{(1+r^2-2rc)^2}$, which is positive for $0<r<1$. So $f$ is increasing in $\cos\phi$, that is, decreasing in $|\phi|$ on $[0,\pi]$.

**Exercise 12.3-9.** The idea is a partial fraction expansion. The generating function of the partitions into parts at most $k$ is $\prod_{j=1}^k(1-z^j)^{-1}$. It has a pole of order $k$ at $z=1$ with leading coefficient $1/k!$, since $\prod_j(1-z^j)\sim k!\,(1-z)^k$. The other poles are at roots of unity of order at most $k$, of multiplicity less than $k$. The pole of order $k$ at $1$ contributes $\frac1{k!}\binom{n+k-1}{k-1}=\frac{n^{k-1}}{k!(k-1)!}(1+O(1/n))$, and the other poles contribute $O(n^{k-2})$. For $k=3$ the exact numbers are $884$ for $n=100$ and $83834$ for $n=1000$, against $n^2/12=833.3$ and $83333.3$.

**Exercise 12.3-10.** The logarithm of $\prod_k(1-e^{-kw})^{-2}$ is $2\ln P(e^{-w})=\frac{\pi^2}{3w}+\ln\frac w{2\pi}-\frac w{12}+O(|w|^{3/2})$. In the saddle point integral the exponent is $\frac{\pi^2}{3t}+nt$, smallest at $t=\pi/\sqrt{3n}$ with the value $2\pi\sqrt{n/3}$. The prefactor is $w/2\pi$ instead of $\sqrt{w/2\pi}$, which changes the power of $t$ from $t^2$ to $t^{5/2}$, so the coefficients are $\sim e^{2\pi\sqrt{n/3}}/(4\cdot3^{3/4}n^{5/4})$. The ratio of the exact coefficient to this expression is $0.9357$ at $n=100$, $0.9791$ at $n=1000$ and $0.9879$ at $n=3000$.
