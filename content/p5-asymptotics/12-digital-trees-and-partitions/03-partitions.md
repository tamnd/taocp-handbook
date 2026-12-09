---
title: The number of partitions
follows: "5.1.1"
sources: [Knu98, FlSe09, GrKn90, dBr81]
reads_with: [FlSe09:B.7, GrKn90:3, dBr81:6]
requires: [P3, P5.4, P5.7, P5.8, P5.10, P5.11]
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

**Example P5.12.39 (the first values).** $p(0),\dots,p(10)$ are $1,1,2,3,5,7,11,15,22,30,42$. The value $p(10)=42$ follows from the pentagonal recurrence of Theorem P3.7.53, $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+p(n-12)+\cdots$, by $p(10)=p(9)+p(8)-p(5)-p(3)=30+22-7-3$.

**Example P5.12.40 (a large value).** $p(100)=190569292$ and $p(1000)=24061467864032622473692149727991$. The recurrence needs about $\sqrt n$ terms for each $n$, so it gives all values up to $n=1000$ with about $60\,000$ additions, but it does not show how fast the sequence grows.

The product is the factorisation of Theorem P3.7.38: a partition has $m_k$ parts equal to $k$, and the factor $1/(1-z^k)=\sum_mz^{km}$ counts the choice of $m_k$.

**Theorem P5.12.41 (the logarithm of the partition product).** For $\operatorname{Re}w>0$,
$$\ln P(e^{-w})=\sum_{k\ge1}\sum_{m\ge1}\frac{e^{-kmw}}m,$$
and, as $w\to0$ with $|\arg w|\le\pi/4$,
$$\ln P(e^{-w})=\frac{\pi^2}{6w}+\frac12\ln\frac w{2\pi}-\frac w{24}+O\bigl(|w|^{3/2}\bigr).$$

Node: none · Lean: not yet stated

For real $w=t>0$ the error is, in fact, very small. The modular relation of Dedekind's function $\eta$ gives $\ln P(e^{-t})-\bigl(\frac{\pi^2}{6t}+\frac12\ln\frac t{2\pi}-\frac t{24}\bigr)=\ln P(e^{-4\pi^2/t})$, which is $e^{-4\pi^2/t}$ up to a relative error of order $e^{-4\pi^2/t}$. At $t=\frac12$ the error computed to $60$ digits is $5.1225\cdot10^{-35}$, as is $e^{-8\pi^2}$. The theorem needs only the power $|w|^{3/2}$, for complex $w$, and its proof does not use the modular relation.

**Theorem P5.12.42 (an upper bound).** For every $n\ge1$, $p(n)<\exp\bigl(\pi\sqrt{2n/3}\bigr)$.

Node: none · Lean: not yet stated

**Theorem P5.12.43 (Hardy and Ramanujan).** As $n\to\infty$,
$$p(n)=\frac{e^{\pi\sqrt{2n/3}}}{4\sqrt3\,n}\Bigl(1+O\bigl(n^{-1/2}\bigr)\Bigr).$$

Node: none · Lean: not yet stated

### Proof

*Proof of the logarithm of the partition product.* For $\operatorname{Re}w>0$ one has $|e^{-kw}|<1$, so $-\ln(1-e^{-kw})=\sum_{m\ge1}e^{-kmw}/m$, and summing over $k$ gives the double series. It converges absolutely, since $\sum_{k,m}e^{-km\operatorname{Re}w}/m=\sum_m\frac1{m(e^{m\operatorname{Re}w}-1)}<\infty$. Write $L(w)$ for its sum.

The Mellin inversion formula for $e^{-y}$ reads $e^{-y}=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s)y^{-s}ds$ for $c>0$, $\operatorname{Re}y>0$. Use it with $y=kmw$ and $c>1$. For $\operatorname{Re}s>1$ the sum $\sum_{k,m}m^{-1}(km)^{-s}=\zeta(s)\zeta(s+1)$ converges absolutely, and $|w^{-s}|=|w|^{-c}e^{t\arg w}\le|w|^{-c}e^{\pi|t|/4}$ for $s=c+it$ and $|\arg w|\le\frac\pi4$. This is dominated by the decay $e^{-\pi|t|/2}$ of $\Gamma$, so the sum and the integral may be exchanged:
$$L(w)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s)\zeta(s)\zeta(s+1)w^{-s}ds\qquad(c>1).$$

Move the line to $\operatorname{Re}s=-\frac32$. The integrand is meromorphic in the strip. The poles are at $s=1$, $s=0$ and $s=-1$ only: $\zeta(s)$ has a pole at $1$ only, $\zeta(s+1)$ at $0$ only, and $\Gamma$ has poles at $0,-1,-2,\ldots$, of which $-2$ is cancelled by the zero $\zeta(-2)=0$ and lies outside the strip anyway. The horizontal pieces of the contour at height $\pm T$ tend to $0$, since the integrand is bounded by a power of $|T|$ times $e^{-\pi|T|/4}$, by the next paragraph. The integral on $\operatorname{Re}s=c$ minus the integral on $\operatorname{Re}s=-\frac32$ is the sum of the residues.

The growth of the zeta function on the new line. The functional equation $\zeta(s)=2^s\pi^{s-1}\sin(\pi s/2)\Gamma(1-s)\zeta(1-s)$, the bound $|\sin(\pi s/2)|\le e^{\pi|t|/2}$, the decay $|\Gamma(\sigma+it)|=O(|t|^{\sigma-1/2}e^{-\pi|t|/2})$ and the boundedness of $\zeta$ on $\operatorname{Re}s\ge\frac32$ give $\zeta(-\frac32+it)=O(|t|^2)$ and $\zeta(-\frac12+it)=O(|t|)$ for $|t|\ge1$. Here $\operatorname{Re}(1-s)$ is $\frac52$ and $\frac32$, and $\sigma-\frac12$ is $2$ and $1$. On $\operatorname{Re}s=-\frac32$ the integrand is $\Gamma(-\frac32+it)\zeta(-\frac32+it)\zeta(-\frac12+it)w^{-s}$ with $|\Gamma(-\frac32+it)|=O(|t|^{-2}e^{-\pi|t|/2})$. So it is $O(|t|\,e^{-\pi|t|/2}e^{\pi|t|/4})$, uniformly continuous near $t=0$, with $|w^{-s}|=|w|^{3/2}e^{t\arg w}$. The integral on the new line is $O(|w|^{3/2})$.

The residues. At $s=1$ the pole of $\zeta$ is simple with residue $1$, so the residue is $\Gamma(1)\zeta(2)w^{-1}=\pi^2/(6w)$, by $\zeta(2)=\pi^2/6$. At $s=0$ one has $\Gamma(s)=\frac1s-\gamma+O(s)$, $\zeta(s+1)=\frac1s+\gamma+O(s)$, $\zeta(s)=\zeta(0)+\zeta'(0)s+O(s^2)$ and $w^{-s}=1-s\ln w+O(s^2)$. The product of the first two is $s^{-2}(1+O(s^2))$, so the residue is the coefficient of $s$ in $(\zeta(0)+\zeta'(0)s)(1-s\ln w)$, which is $\zeta'(0)-\zeta(0)\ln w$. With $\zeta(0)=-\frac12$ and $\zeta'(0)=-\frac12\ln2\pi$ this is $\frac12\ln(w/2\pi)$. At $s=-1$ the residue of $\Gamma$ is $-1$, so the residue of the integrand is $-\zeta(-1)\zeta(0)w=-(-\frac1{12})(-\frac12)w=-w/24$. The three residues add to the right side of the theorem, since $L(w)$ is the integral on $\operatorname{Re}s=c$, which is the sum of the residues plus the integral on the new line. $\square$

*Proof of the upper bound.* For $0<r=e^{-t}<1$, $p(n)r^n\le P(r)$, as all the terms of $P(r)$ are positive. By the double series, $\ln P(e^{-t})=\sum_{m\ge1}\frac1{m}\sum_{k\ge1}e^{-kmt}=\sum_m\frac1{m(e^{mt}-1)}$, and $e^x-1>x$ gives $\ln P(e^{-t})<\sum_m\frac1{m^2t}=\frac{\pi^2}{6t}$. Hence $\ln p(n)<\frac{\pi^2}{6t}+nt$ for every $t>0$. The right side is smallest at $t=\pi/\sqrt{6n}$, where it equals $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$. $\square$

*Proof of the theorem of Hardy and Ramanujan.* By Cauchy's formula on the circle $|z|=r=e^{-t}$,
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

**Example P5.12.45 (the next term).** The numbers $(1-p(n)/\ell(n))\sqrt n$ are $0.4013,\ 0.43715,\ 0.44129,\ 0.44265,\ 0.44309$ for $n=10,\ 10^2,\ \ldots,\ 10^5$, and they approach $1/C+C/48=0.443288$. So the error term of the theorem has the form $-(1/C+C/48)/\sqrt n$ in these numbers, with a next correction of order $1/n$. The proof above does not determine this constant, which comes from the terms of order $1/N$ that were absorbed in $O(1/N)$.

**Example P5.12.46 (the bound).** At $n=100$, $e^{C\sqrt n}=e^{25.65}=1.3\cdot10^{11}$, against $p(100)=1.9\cdot10^8$. The ratio is about $725$, and the factor $4\sqrt3\,n=693$ that the saddle point method supplies accounts for it up to the relative error $0.044$ of the previous example.

**Example P5.12.47 (the logarithm theorem for real $w$).** For $t=\frac12$ the three-term expression $\frac{\pi^2}{6t}+\frac12\ln\frac t{2\pi}-\frac t{24}$ differs from $\ln P(e^{-t})$ by $5.1225\cdot10^{-35}$, so the exponent $\frac32$ in the theorem comes from the choice of the line $\operatorname{Re}s=-\frac32$, not from the true error, which for real $w$ is exponentially small.

### Exercises

Exercises 1 to 3 are drill. Exercises 4 and 5 are about the residues and the double series. Exercises 6 to 10 change the weights in the product.

1. [10] List the partitions of $6$ and confirm $p(6)=11$.
2. [M20] Use the pentagonal recurrence to compute $p(11)$ and $p(12)$ from $p(0),\dots,p(10)$.
3. [M20] Compute $C=\pi\sqrt{2/3}$ and $\ell(100)$ to $5$ places, and find the ratio $p(100)/\ell(100)$.
4. [M22] Show that $\Gamma(s)\zeta(s)\zeta(s+1)$ has no pole at any of $s=-2,-3,-4,-5$, using the trivial zeros of $\zeta$, and conclude that the line $\operatorname{Re}s=-\frac32$ of the proof could be moved to $\operatorname{Re}s=-M$ for any larger $M$ as long as the growth of $\zeta$ is controlled.
5. [M24] Find the residue of $\Gamma(s)\zeta(s)\zeta(s+1)w^{-s}$ at $s=-1$ from $\zeta(-1)=-\frac1{12}$ and $\zeta(0)=-\frac12$, and check $-w/24$.
6. [M25] Let $q(n)$ count the partitions of $n$ into distinct parts, with $Q(z)=\prod_k(1+z^k)=P(z)/P(z^2)$. Show that $\ln Q(e^{-t})=\frac{\pi^2}{12t}-\frac12\ln2+\frac t{24}+O(t^{3/2})$.
7. [M25] Show that $\sum_{n}p(n)e^{-nt}\le e^{\pi^2/(6t)}$ for all $t>0$, and deduce the bound $p(n)<e^{\pi\sqrt{2n/3}}$ again, by choosing $t$.
8. [HM28] Prove that $\operatorname{Re}\frac q{1-q}$ is increasing in $\cos\phi$ for $q=re^{i\phi}$.
9. [HM30] Show that the number of partitions of $n$ into parts at most $k$ is $n^{k-1}/(k!(k-1)!)\,(1+O(1/n))$ for fixed $k$.
10. [M24] State the expansion of $\ln\prod_k(1-e^{-kw})^{-2}$ that follows from the theorem, and find the exponent and the order of the saddle point estimate for the coefficients of $\prod_k(1-z^k)^{-2}$ by minimising $\frac{\pi^2}{3t}+nt$.

### Lean

Mathlib has the generating function of the partitions as a product: `Nat.Partition.hasProd_genFun` and `Nat.Partition.genFun_eq_tprod`, and `Nat.Partition.powerSeriesMk_card_restricted_eq_tprod` for the restricted partitions. The inputs from the zeta function are there too: `riemannZeta_zero` for $\zeta(0)=-\frac12$, `deriv_riemannZeta_zero` for $\zeta'(0)=-\frac12\ln2\pi$, `riemannZeta_two` and `hasSum_zeta_two` for $\zeta(2)=\pi^2/6$, `riemannZeta_one_sub` for the functional equation, and `riemannZeta_neg_nat_eq_bernoulli'` for $\zeta(-1)=-\frac1{12}$. The Mellin inversion `mellinInv_mellin_eq` and the gamma function `Complex.Gamma_eq_integral` give the integral representation of the proof. The project has no statement about the asymptotics of $p(n)$, and the contour shift, the saddle point and the product $\prod(1-z^k)^{-1}$ as an analytic function on the disc are not stated in this form.

### Notes and history

The asymptotic formula was found by Hardy and Ramanujan in 1918, with a convergent series for $p(n)$ proved by Rademacher in 1937. Uspensky obtained the leading term in 1920 by another method. Erdős gave an elementary proof of the leading asymptotics in 1942. The saddle point argument above is of the same kind as the first part of the work of Hardy and Ramanujan: it takes the first term of the circle method only, which is why the relative error is of order $n^{-1/2}$ and not smaller than every power of $n$. The Mellin approach to $\ln P(e^{-w})$ is the standard way to expose the pole structure, and it works for every product $\prod(1-z^k)^{-a_k}$ whose Dirichlet series $\sum a_kk^{-s}$ has a pole at some positive point. The recurrence of Euler by the pentagonal numbers, which is Theorem P3.7.53, is the practical way to compute $p(n)$, and it was used for the numbers of this section.
