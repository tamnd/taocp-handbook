---
title: The number of partitions
follows: "5.1.1"
sources: [Knu98, FlSe09, GrKn90, dBr81]
reads_with: [FlSe09:B.7, GrKn90:3, dBr81:6]
requires: [P3, P5.3, P5.7, P5.8, P5.10, P5.11]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The number of partitions

### Statement

A partition of $n$ is a way to write $n$ as a sum of positive integers when the order of the summands does not matter. The number $p(n)$ of them grows faster than any power of $n$ and slower than any exponential $c^n$, and the exact rate is $\exp(\pi\sqrt{2n/3})$ divided by $4\sqrt3\,n$. The route to this statement has two parts. The first is the behaviour of the generating function $P(z)=\prod_{k\ge1}(1-z^k)^{-1}$ as $z=e^{-w}$ tends to $1$, which is a harmonic sum over $k$ and is handled by the Mellin transform exactly as the trie sums of Section 12.1. The second is Cauchy's integral on a circle through the saddle point.

**Definition P5.12.35 (partition).** A partition of a positive integer $n$ is a multiset of positive integers, called the parts, whose sum is $n$. The partition of $0$ is the empty multiset.

Node: none · Lean: `Nat.Partition`

**Example P5.12.36 (the partitions of $4$).** The multisets of positive integers with sum $4$ are $\{4\}$, $\{3,1\}$, $\{2,2\}$, $\{2,1,1\}$ and $\{1,1,1,1\}$, five in all.

**Example P5.12.37 (the partitions of $5$).** They are $\{5\}$, $\{4,1\}$, $\{3,2\}$, $\{3,1,1\}$, $\{2,2,1\}$, $\{2,1,1,1\}$ and $\{1,1,1,1,1\}$, seven in all. The multiset $\{3,2\}$ is the same partition as $\{2,3\}$.

**Definition P5.12.38 (the partition function).** The number $p(n)$ is the number of partitions of $n$. Its generating function is $P(z)=\sum_{n\ge0}p(n)z^n=\prod_{k\ge1}(1-z^k)^{-1}$, which converges for $|z|<1$.

Node: none · Lean: `Nat.Partition.hasProd_genFun`

**Example P5.12.39 (the first values).** $p(0),\dots,p(10)$ are $1,1,2,3,5,7,11,15,22,30,42$. The value $p(10)=42$ comes from the pentagonal recurrence, which follows from Euler's pentagonal theorem, Theorem P3.7.53, on multiplying $P(z)$ by $\prod_k(1-z^k)=\sum_j(-1)^jz^{j(3j-1)/2}$: $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+p(n-12)+\cdots$, by $p(10)=p(9)+p(8)-p(5)-p(3)=30+22-7-3$.

**Example P5.12.40 (a large value).** $p(100)=190569292$ and $p(1000)=24061467864032622473692149727991$. The recurrence for $p(n)$ has one term for each generalised pentagonal number $j(3j-1)/2\le n$, about $2\sqrt{2n/3}$ of them, so it gives all values up to $n=1000$ with $33\,475$ terms in all, but it does not show how fast the sequence grows.

The product is the factorisation of Theorem P3.7.38: a partition has $m_k$ parts equal to $k$, and the factor $1/(1-z^k)=\sum_mz^{km}$ counts the choice of $m_k$.

**Theorem P5.12.41 (the logarithm of the partition product).** For $\operatorname{Re}w>0$,
$$\ln P(e^{-w})=\sum_{k\ge1}\sum_{m\ge1}\frac{e^{-kmw}}m,$$
and, as $w\to0$ with $|\arg w|\le\pi/4$,
$$\ln P(e^{-w})=\frac{\pi^2}{6w}+\frac12\ln\frac w{2\pi}-\frac w{24}+O\bigl(|w|^{3/2}\bigr).$$

Node: none · Lean: not yet stated

For real $w=t>0$ the error is in fact far smaller than $t^{3/2}$, by a classical theorem that is quoted here and not proved. Dedekind's transformation formula (Dedekind, 1877) says that the function $\eta(\tau)=e^{\pi i\tau/12}\prod_{k\ge1}(1-e^{2\pi ik\tau})$ of the upper half plane satisfies $\eta(-1/\tau)=\sqrt{-i\tau}\,\eta(\tau)$, with the principal square root. At $\tau=it/(2\pi)$ one has $e^{2\pi i\tau}=e^{-t}$, $-1/\tau=2\pi i/t$ and $\sqrt{-i\tau}=\sqrt{t/2\pi}$, so $\eta(\tau)=e^{-t/24}/P(e^{-t})$ and $\eta(-1/\tau)=e^{-\pi^2/(6t)}/P(e^{-4\pi^2/t})$. Taking logarithms in the formula gives
$$\ln P(e^{-t})-\Bigl(\frac{\pi^2}{6t}+\frac12\ln\frac t{2\pi}-\frac t{24}\Bigr)=\ln P(e^{-4\pi^2/t})\qquad(t>0),$$
and the right side lies between $e^{-4\pi^2/t}$ and $e^{-4\pi^2/t}/(1-e^{-4\pi^2/t})^2$, by $x\le-\ln(1-x)\le x/(1-x)$ for the factor $k=1$ and $0\le-\ln(1-x)\le x/(1-e^{-4\pi^2/t})$ for all the factors, with $x=e^{-4\pi^2k/t}$. Example P5.12.47 checks this consequence numerically. The theorem above needs only the power $|w|^{3/2}$, for complex $w$, and its proof does not use the transformation formula.

**Theorem P5.12.42 (an upper bound).** For every $n\ge1$, $p(n)<\exp\bigl(\pi\sqrt{2n/3}\bigr)$.

Node: none · Lean: not yet stated

**Theorem P5.12.43 (Hardy and Ramanujan).** As $n\to\infty$,
$$p(n)=\frac{e^{\pi\sqrt{2n/3}}}{4\sqrt3\,n}\Bigl(1+O\bigl(n^{-1/2}\bigr)\Bigr).$$

Node: none · Lean: not yet stated

### Proof

*Proof of the logarithm of the partition product.* The idea is to write $\ln P(e^{-w})$ as a sum of $e^{-kmw}/m$, whose Mellin transform is $\Gamma(s)\zeta(s)\zeta(s+1)$, and to read the expansion off the poles at $1$, $0$ and $-1$. For $\operatorname{Re}w>0$ one has $|e^{-kw}|<1$, so $-\ln(1-e^{-kw})=\sum_{m\ge1}e^{-kmw}/m$, and summing over $k$ gives the double series. It converges absolutely, since $\sum_{k,m}e^{-km\operatorname{Re}w}/m=\sum_m\frac1{m(e^{m\operatorname{Re}w}-1)}<\infty$. Write $L(w)$ for its sum.

The inversion theorem P5.11.11 for $e^{-y}$, as in Example P5.11.12, reads $e^{-y}=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s)y^{-s}ds$ for $c>0$ and $y>0$. Both sides are analytic in $y$ on $\operatorname{Re}y>0$, the right side because $|y^{-s}|\le|y|^{-c}e^{|t\arg y|}$ with $|\arg y|<\frac\pi2$ is beaten by the decay of $\Gamma$ in Theorem P5.11.14 (d), locally uniformly in $y$. So the formula holds for $\operatorname{Re}y>0$. Use it with $y=kmw$ and $1<c\le2$. For $\operatorname{Re}s>1$ the sum $\sum_{k,m}m^{-1}(km)^{-s}=\zeta(s)\zeta(s+1)$ converges absolutely, and $|w^{-s}|=|w|^{-c}e^{t\arg w}\le|w|^{-c}e^{\pi|t|/4}$ for $s=c+it$ and $|\arg w|\le\frac\pi4$. This is dominated by the decay $e^{-\pi|t|/2}$ of $\Gamma$, so the sum and the integral may be exchanged:
$$L(w)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s)\zeta(s)\zeta(s+1)w^{-s}ds\qquad(1<c\le2).$$

Move the line to $\operatorname{Re}s=-\frac32$. The integrand is meromorphic in the strip. The poles are at $s=1$, $s=0$ and $s=-1$ only: $\zeta(s)$ has a pole at $1$ only, $\zeta(s+1)$ at $0$ only, and $\Gamma$ has poles at $0,-1,-2,\ldots$, of which $-2$ is cancelled by the zero $\zeta(-2)=0$ and lies outside the strip anyway. To move the line, the integrand must be small on the horizontal segments $-\frac32\le\sigma\le c$, $t=\pm T$, and integrable on the new line, and both follow from a polynomial bound for $\zeta$.

The growth of the zeta function. Lemma P5.11.27 continues $\zeta$ to $\operatorname{Re}s>-1$ with a polynomial bound, and the new line needs the same argument with two more terms. Apply Theorem P5.3.24 with $p=4$ to $f(x)=x^{-s}$ on $[1,N]$, for $\operatorname{Re}s>1$, to the real and imaginary parts separately. Here $f'''(x)=-s(s+1)(s+2)x^{-s-3}$ and $f^{(4)}(x)=s(s+1)(s+2)(s+3)x^{-s-4}$, and $B_2=\frac16$, $B_4=-\frac1{30}$. Let $N\to\infty$: the terms at $N$ tend to $0$, and
$$\zeta(s)=\frac1{s-1}+\frac12+\frac s{12}-\frac{s(s+1)(s+2)}{720}-\frac{s(s+1)(s+2)(s+3)}{24}\int_1^\infty\bar B_4(x)x^{-s-4}dx.$$
The integral converges for $\operatorname{Re}s>-3$ and is analytic there, so the right side is the continuation of $\zeta$ to $\operatorname{Re}s>-3$. For $-2\le\sigma\le3$ the integral is at most $\frac1{30}\int_1^\infty x^{-2}dx=\frac1{30}$, since $|\bar B_4|\le\frac1{30}$, and $|s|\le|t|+3\le4|t|$ for $|t|\ge1$. Hence
$$|\zeta(\sigma+it)|\le C_0|t|^4\qquad(-2\le\sigma\le3,\ |t|\ge1)$$
for an absolute constant $C_0$. The same formula gives $\zeta(0)=-\frac12$, $\zeta(-1)=-\frac1{12}$ and $\zeta(-2)=0$ directly.

Theorem P5.11.14 (d), uniform for $\sigma$ in $[-\frac32,c]$, gives $|\Gamma(\sigma+it)|\le C_1|t|^{c}e^{-\pi|t|/2}$ there for $|t|\ge1$, and $|w^{-s}|=|w|^{-\sigma}e^{t\arg w}\le|w|^{-\sigma}e^{\pi|t|/4}$. So on the horizontal segments the integrand is $O(T^{c+8}e^{-\pi T/4})$ times a factor depending on $w$ only, and their contribution tends to $0$ as $T\to\infty$. The integral on $\operatorname{Re}s=c$ minus the integral on $\operatorname{Re}s=-\frac32$ is therefore the sum of the residues. On the new line the integrand is $\Gamma(-\frac32+it)\zeta(-\frac32+it)\zeta(-\frac12+it)w^{-s}$, which is $O(|t|^{-2}|t|^4|t|^4e^{-\pi|t|/2}e^{\pi|t|/4})$ for $|t|\ge1$ and continuous for $|t|\le1$, with the factor $|w|^{3/2}$ taken out. So the integral on the new line is $O(|w|^{3/2})$.

The residues. At $s=1$ the pole of $\zeta$ is simple with residue $1$, so the residue is $\Gamma(1)\zeta(2)w^{-1}=\pi^2/(6w)$, by $\zeta(2)=\pi^2/6$. At $s=0$ one has $\Gamma(s)=\frac1s-\gamma+O(s)$, $\zeta(s+1)=\frac1s+\gamma+O(s)$, $\zeta(s)=\zeta(0)+\zeta'(0)s+O(s^2)$ and $w^{-s}=1-s\ln w+O(s^2)$. The product of the first two is $s^{-2}(1+O(s^2))$, so the residue is the coefficient of $s$ in $(\zeta(0)+\zeta'(0)s)(1-s\ln w)$, which is $\zeta'(0)-\zeta(0)\ln w$. With $\zeta(0)=-\frac12$ and $\zeta'(0)=-\frac12\ln2\pi$ this is $\frac12\ln(w/2\pi)$. At $s=-1$ the residue of $\Gamma$ is $-1$, so the residue of the integrand is $-\zeta(-1)\zeta(0)w=-(-\frac1{12})(-\frac12)w=-w/24$. The three residues add to the right side of the theorem, since $L(w)$ is the integral on $\operatorname{Re}s=c$, which is the sum of the residues plus the integral on the new line. $\square$

*Proof of the upper bound.* The idea is the saddle point bound, Theorem P5.10.3, with a simple upper bound for $P$ in place of $P$. For $0<r=e^{-t}<1$ that theorem gives $p(n)\le P(r)r^{-n}$, which here is plain, as all the terms of $P(r)$ are positive. By the double series, $\ln P(e^{-t})=\sum_{m\ge1}\frac1{m}\sum_{k\ge1}e^{-kmt}=\sum_m\frac1{m(e^{mt}-1)}$, and $e^x-1>x$ gives $\ln P(e^{-t})<\sum_m\frac1{m^2t}=\frac{\pi^2}{6t}$. Hence $\ln p(n)<\frac{\pi^2}{6t}+nt$ for every $t>0$. The right side is smallest at $t=\pi/\sqrt{6n}$, where it equals $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$. $\square$

*Proof of the theorem of Hardy and Ramanujan.* The idea is the Gaussian estimate of Theorem P5.10.4 on the circle through the saddle point, with the logarithm theorem in place of a Taylor expansion of $\ln P$. That theorem would give the leading term with a relative error $o(1)$. The computation below is the same, carried one order further so as to give the error $O(n^{-1/2})$. By Cauchy's formula on the circle $|z|=r=e^{-t}$,
$$p(n)=\frac1{2\pi i}\oint\frac{P(z)}{z^{n+1}}dz=\frac1{2\pi}\int_{-\pi}^{\pi}P(re^{i\phi})\,r^{-n}e^{-in\phi}d\phi.$$
Take $t=\pi/\sqrt{6n}$ and put $N=nt=\pi^2/(6t)=\pi\sqrt{n/6}$. Then $2N=\pi\sqrt{2n/3}$, and $N$, $1/t$ and $\sqrt n$ are all of the same order. With $w=t-i\phi$, so that $re^{i\phi}=e^{-w}$, the integrand is $\exp\bigl(\ln P(e^{-w})+nw\bigr)$. The circle is cut into the region A, $|\phi|\le t$, and the region B, $t\le|\phi|\le\pi$.

The region A. Here $|\arg w|\le\frac\pi4$, so by the logarithm theorem
$$P(e^{-w})e^{nw}=\sqrt{\frac w{2\pi}}\,\exp\Bigl(\frac{\pi^2}{6w}+nw\Bigr)\bigl(1+O(t)\bigr),$$
since $e^{-w/24}=1+O(t)$ and $e^{O(t^{3/2})}=1+O(t)$. Put $\phi=tu$ with $|u|\le1$, so that $w=t(1-iu)$ and $d\phi=t\,du$. Then
$$\frac{\pi^2}{6w}+nw=N\Bigl(\frac1{1-iu}+1-iu\Bigr)=N\,h(u),\qquad h(u)=\frac{2+u^2-iu^3}{1+u^2}.$$
One finds $\operatorname{Re}h=2-\frac{u^2}{1+u^2}\le2-\frac{u^2}2$ for $|u|\le1$, and
$$h(u)-2=-\frac{u^2}{1-iu}=-u^2-iu^3+\varepsilon,\qquad\varepsilon=\frac{u^4}{1-iu},\quad|\varepsilon|\le u^4.$$
The contribution of the region A is therefore
$$I_A=\frac t{2\pi}\sqrt{\frac t{2\pi}}\,e^{2N}\int_{-1}^1\sqrt{1-iu}\;e^{N(h(u)-2)}du\,\bigl(1+O(t)\bigr).$$
Split the integral at $|u|=\delta=\ln N/\sqrt N$. On $\delta\le|u|\le1$ the integrand has modulus at most $\sqrt2\,e^{-Nu^2/2}\le\sqrt2\,e^{-(\ln N)^2/2}=O(N^{-3})$, so this part is $O(N^{-3})$. On $|u|\le\delta$ put $v=\sqrt N\,u$, so that $|v|\le\ln N$ and
$$N(h-2)=-v^2+a,\qquad a=-\frac{iv^3}{\sqrt N}+N\varepsilon,\quad|a|\le\frac{|v|^3}{\sqrt N}+\frac{v^4}N=O\Bigl(\frac{(\ln N)^3}{\sqrt N}\Bigr).$$
Hence $e^a=1+a+O(|a|^2)$ with $|a|^2=O(v^6/N)$. Also $\sqrt{1-iu}=1-\frac{iv}{2\sqrt N}+O(v^2/N)$. Multiply, the integrand is $e^{-v^2}$ times
$$1+\Bigl(-\frac{iv}{2\sqrt N}-\frac{iv^3}{\sqrt N}\Bigr)+O\Bigl(\frac{1+v^6}N\Bigr),$$
because the product of the two linear terms and the term $N\varepsilon$ are also $O((1+v^6)/N)$. The term in the bracket is odd in $v$, and $|v|\le\ln N$ is symmetric, so it integrates to $0$. Completing the range of $v$ to the whole line costs $O(e^{-(\ln N)^2})$. Hence
$$\int_{|u|\le\delta}\sqrt{1-iu}\,e^{N(h-2)}du=\frac1{\sqrt N}\Bigl(\sqrt\pi+O\bigl(\tfrac1N\bigr)\Bigr)=\sqrt{\frac\pi N}\Bigl(1+O\bigl(\tfrac1N\bigr)\Bigr).$$
Finally $\sqrt{\pi/N}=\sqrt{6t/\pi}$, so that
$$I_A=\Bigl(\frac t{2\pi}\Bigr)^{3/2}\sqrt{\frac{6t}\pi}\;e^{2N}\bigl(1+O(t)\bigr)=\frac{\sqrt3\,t^2}{2\pi^2}e^{2N}\bigl(1+O(t)\bigr)=\frac{e^{2N}}{4\sqrt3\,n}\bigl(1+O(n^{-1/2})\bigr),$$
by $t^2=\pi^2/(6n)$, which gives $\sqrt3t^2/(2\pi^2)=\sqrt3/(12n)=1/(4\sqrt3\,n)$.

The region B. Let $q=re^{i\phi}$. From $\ln P(z)=\sum_{k,m}z^{km}/m$,
$$\ln P(r)-\ln|P(q)|=\sum_{k,m\ge1}\frac{r^{km}(1-\cos km\phi)}m\ge D(\phi),\qquad D(\phi)=\sum_{k\ge1}r^k(1-\cos k\phi),$$
because all the terms are nonnegative and $D$ collects the terms with $m=1$. Summing the geometric series, $D(\phi)=\frac r{1-r}-\operatorname{Re}\frac q{1-q}$ and $\operatorname{Re}\frac q{1-q}=\frac{r\cos\phi-r^2}{1+r^2-2r\cos\phi}$. The derivative of this fraction with respect to $\cos\phi$ is $r(1-r^2)/(1+r^2-2r\cos\phi)^2>0$, so $D$ is increasing in $|\phi|$ on $[0,\pi]$ and $D(\phi)\ge D(t)$ for $|\phi|\ge t$. At $\phi=t$ one has $q=e^{-w}$ with $w=t(1-i)$, and $\frac q{1-q}=\frac1{e^w-1}=\frac1w-\frac12+\frac w{12}+O(t^3)$. Its real part is $\frac1{2t}-\frac12+\frac t{12}+O(t^3)$, while $\frac r{1-r}=\frac1t-\frac12+\frac t{12}+O(t^3)$. So $D(t)=\frac1{2t}+O(t^3)\ge\frac1{3t}$ for small $t$. Therefore $|P(q)|\le P(r)e^{-1/(3t)}$ on B, and
$$|I_B|\le P(r)r^{-n}e^{-1/(3t)}=\exp\Bigl(\ln P(e^{-t})+nt-\frac1{3t}\Bigr)\le C\sqrt t\,e^{2N}e^{-1/(3t)},$$
by the logarithm theorem at $w=t$, where $\frac{\pi^2}{6t}+nt=2N$. Relative to $I_A\asymp t^2e^{2N}$ this is $O(t^{-3/2}e^{-1/(3t)})$, smaller than any power of $t$. Hence $p(n)=I_A+I_B=\frac{e^{2N}}{4\sqrt3n}(1+O(n^{-1/2}))$. $\square$

### Examples

**Example P5.12.44 (the estimate against the numbers).** Put $C=\pi\sqrt{2/3}=2.56509966$ and $\ell(n)=e^{C\sqrt n}/(4\sqrt3\,n)$. The ratios $p(n)/\ell(n)$ are
$$\begin{array}{c|ccccc}n&10&100&1000&10^4&10^5\\\hline p(n)/\ell(n)&0.87310&0.956285&0.986045&0.995573&0.998599\end{array}$$
with $\ell(100)=1.9928089\cdot10^8$ against $p(100)=190569292$, and $\ell(1000)=2.4401996\cdot10^{31}$ against $p(1000)=2.4061468\cdot10^{31}$. The error is relative $0.044$ at $n=100$, which is about $0.44/\sqrt n$.

**Example P5.12.45 (the next term, an observation).** The numbers $(1-p(n)/\ell(n))\sqrt n$ are $0.40128$, $0.43715$, $0.44129$, $0.44265$ and $0.44309$ for $n=10$, $10^2$, $10^3$, $10^4$ and $10^5$. They increase towards $1/C+C/48=0.443288$, and $\sqrt n$ times the difference from this number is $-0.0614$, $-0.0631$, $-0.0637$ and $-0.0638$ for $n=10^2,\dots,10^5$, nearly constant. So over the range $10\le n\le10^5$ of the table the numbers behave like $p(n)=\ell(n)\bigl(1-(1/C+C/48)/\sqrt n+O(1/n)\bigr)$. This is an observation on these five values, not a theorem of this section: the proof above gives only the order $n^{-1/2}$ of the error, because the terms of order $t$ and $1/N$ that would fix the constant are absorbed in its error terms.

**Example P5.12.46 (the bound).** At $n=100$, $e^{C\sqrt n}=e^{25.65}=1.4\cdot10^{11}$, against $p(100)=1.9\cdot10^8$. The ratio is $724.5$, and the factor $4\sqrt3\,n=693$ that the saddle point method supplies accounts for it up to the relative error $0.044$ of the previous example.

**Example P5.12.47 (the logarithm theorem for real $w$).** Computed with $80$ digits, the difference $\ln P(e^{-t})-\bigl(\frac{\pi^2}{6t}+\frac12\ln\frac t{2\pi}-\frac t{24}\bigr)$ is $5.1225\cdot10^{-35}$ at $t=\frac12$, $7.1572\cdot10^{-18}$ at $t=1$, $2.6753\cdot10^{-9}$ at $t=2$ and $5.1727\cdot10^{-5}$ at $t=4$, and at each of these points it differs from $\ln P(e^{-4\pi^2/t})$ by less than $10^{-80}$, as the consequence of Dedekind's formula says. So the exponent $\frac32$ in the theorem comes from the choice of the line $\operatorname{Re}s=-\frac32$, not from the true error, which for real $w$ is exponentially small.

### Exercises

The first three exercises compute small and large values of $p(n)$ by hand and by the estimate. Exercises 4 and 5 look again at the poles of $\Gamma(s)\zeta(s)\zeta(s+1)$. Exercise 6 applies the logarithm theorem to partitions into distinct parts, Exercise 7 proves by counting that $\ln p(n)$ grows at least like a multiple of $\sqrt n$, and Exercise 8 is the monotonicity used on the region B. Exercises 9 and 10 change the product: fewer factors in one, every factor squared in the other.

1. [10] List the partitions of $6$ and confirm $p(6)=11$.
2. [M20] Use the pentagonal recurrence to compute $p(11)$ and $p(12)$ from $p(0),\dots,p(10)$.
3. [M20] Compute $C=\pi\sqrt{2/3}$ and $\ell(100)$ to $5$ places, and find the ratio $p(100)/\ell(100)$.
4. [M22] Show that $\Gamma(s)\zeta(s)\zeta(s+1)$ has no pole at any of $s=-2,-3,-4,-5$, using the trivial zeros of $\zeta$, and conclude that the line $\operatorname{Re}s=-\frac32$ of the proof could be moved to $\operatorname{Re}s=-M$ for any larger $M$ as long as the growth of $\zeta$ is controlled.
5. [M24] Find the residue of $\Gamma(s)\zeta(s)\zeta(s+1)w^{-s}$ at $s=-1$ from $\zeta(-1)=-\frac1{12}$ and $\zeta(0)=-\frac12$, and check $-w/24$.
6. [M25] Let $q(n)$ count the partitions of $n$ into distinct parts, with $Q(z)=\prod_k(1+z^k)=P(z)/P(z^2)$. Show that $\ln Q(e^{-t})=\frac{\pi^2}{12t}-\frac12\ln2+\frac t{24}+O(t^{3/2})$.
7. [M22] Let $n\ge1$ and let $k$ be the largest integer with $k(k+1)/2\le n$. Show that $p(n)\ge2^{k-1}$, by attaching a partition of $n$ to each subset of $\{2,\dots,k\}$, and deduce $p(n)>2^{\sqrt{2n}-3}$. Compare the exponent with that of the theorem of Hardy and Ramanujan.
8. [M15] Prove that $\operatorname{Re}\frac q{1-q}$ is increasing in $\cos\phi$ for $q=re^{i\phi}$.
9. [HM30] Show that the number of partitions of $n$ into parts at most $k$ is $n^{k-1}/(k!(k-1)!)\,(1+O(1/n))$ for fixed $k$.
10. [M24] State the expansion of $\ln\prod_k(1-e^{-kw})^{-2}$ that follows from the theorem, and find the exponent and the order of the saddle point estimate for the coefficients of $\prod_k(1-z^k)^{-2}$ by minimising $\frac{\pi^2}{3t}+nt$.

### Lean

Mathlib has the generating function of the partitions as a product: `Nat.Partition.hasProd_genFun` and `Nat.Partition.genFun_eq_tprod`, and `Nat.Partition.powerSeriesMk_card_restricted_eq_tprod` for the restricted partitions. The inputs from the zeta function are there too: `riemannZeta_zero` for $\zeta(0)=-\frac12$, `deriv_riemannZeta_zero` for $\zeta'(0)=-\frac12\ln2\pi$, `riemannZeta_two` and `hasSum_zeta_two` for $\zeta(2)=\pi^2/6$, and `riemannZeta_neg_nat_eq_bernoulli'` for $\zeta(-1)=-\frac1{12}$. The Mellin inversion `mellinInv_mellin_eq` and the gamma function `Complex.Gamma_eq_integral` give the integral representation of the proof. The project has no statement about the asymptotics of $p(n)$, and the contour shift, the saddle point and the product $\prod(1-z^k)^{-1}$ as an analytic function on the disc are not stated in this form.

### Notes and history

The asymptotic formula was found by Hardy and Ramanujan in 1918, with a convergent series for $p(n)$ proved by Rademacher in 1937. Uspensky obtained the leading term in 1920 by another method. Erdős gave an elementary proof in 1942 of the form $p(n)\sim\frac an\,e^{\pi\sqrt{2n/3}}$, with a constant $a$ that his method did not determine. The saddle point argument above uses only the neighbourhood of $z=1$ on the circle, which is why the relative error is of order $n^{-1/2}$; the circle method of Hardy and Ramanujan adds the contributions of the other roots of unity and gives far smaller errors. The Mellin approach to $\ln P(e^{-w})$ extends to products $\prod(1-z^k)^{-a_k}$ with $a_k\ge0$: Meinardus proved in 1954 an asymptotic formula for their coefficients, under hypotheses that include a simple pole of $\sum_ka_kk^{-s}$ at a positive point, its continuation to a wider half plane with polynomial growth, and a bound for the product on the circle away from the saddle point. That theorem is quoted here without proof. The recurrence of Euler by the pentagonal numbers, which is Theorem P3.7.53, is the practical way to compute $p(n)$, and it was used for the numbers of this section.
