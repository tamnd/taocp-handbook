---
title: Trial division, rho, difference of squares, primality tests and the Lucas-Lehmer test
follows: "4.5.4"
nodes: [4.5.4-(1), 4.5.4-lem-stop, 4.5.4-(3), 4.5.4-(6), 4.5.4-(8), 4.5.4-alg-rho-lemma, 4.5.4-(12), 4.5.4-(14), 4.5.4-(16), 4.5.4-def-carmichael, 4.5.4-thm-strong-test, Theorem 4.5.4A, 4.5.4-(18), 4.5.4-(19), 4.5.4-(22), Theorem 4.5.4D, 4.5.4-def-cube-scheme, 4.5.4-thm-cube-scheme, 4.5.4-thm-rabin, 4.5.4-(27), Theorem 4.5.4L, Algorithm 4.5.4A, Algorithm 4.5.4B, Algorithm 4.5.4C, Algorithm 4.5.4D, 4.5.4-prog-sieve-pass, 4.5.4-alg-lucas-proof, Algorithm 4.5.4P, Algorithm 4.5.4E, 4.5.4-alg-dixon, 4.5.4-alg-lucas-lehmer, 4.5.4-ex-hand-run]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.5.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Factoring integers and testing primes

### Overview

The oldest way to factor $N$ is to divide it by $2,3,5,\dots$ until what remains is $1$ or is known to be prime. It costs about $\sqrt p$ divisions when the two largest prime factors are near $p$, and the section first measures how often that is bad by studying the largest prime factor of a random integer. For large $N$ that is far too slow, so the section turns to methods that find a prime factor $p$ in about $\sqrt p$ steps or fewer by working modulo $N$: Pollard's rho method, which waits for a pseudorandom sequence to repeat modulo $p$; Fermat's difference of squares, with sieves, which is quick when $N=uv$ with $u$ and $v$ close; and the search for a congruence $x^2\equiv y^2\pmod N$, through the continued fraction of $\sqrt{kN}$ or through random squares. Deciding that a number is prime needs no factoring at all. Fermat's theorem has a converse when $n-1$ is factored, a strengthening of it errs with probability at most $1/4$ per trial, and the test of Agrawal, Kayal and Saxena is deterministic and runs in polynomial time. The section closes with the RSA scheme and with the Lucas-Lehmer test for $2^q-1$, whose proof is short enough to give in full. The reader needs the gcd, continued fractions, Fermat's theorem and the order of an element. The notation $x\perp y$ means $\gcd(x,y)=1$, and $\lg$ is the logarithm to base $2$.

### The ideas

A factoring method may stop at any proper divisor, because every positive integer is a product of primes in exactly one way: split what the method finds, split again, and the list of primes that comes out is the answer. Trial division rests on a second remark, that a composite $n$ has a divisor $d$ with $d^2\le n$. The divisions by $d$ can therefore stop as soon as the quotient $\lfloor n/d\rfloor$ is not larger than $d$, and the divisors need not be primes, since a composite divisor never divides $n$ once all smaller primes have been removed.

To do better than $\sqrt N$ the methods use the structure of the integers modulo $N$. A map of a finite set into itself, iterated from a start value, repeats after about the square root of the size of the set. If $N=pq$, the sequence repeats modulo the smaller prime long before it repeats modulo $N$, and the gcd of $N$ with the difference of two terms exposes the repeat. A different structure appears when $N=uv$ with $u$ and $v$ close: then $N=x^2-y^2$ with $x=(u+v)/2$ and $y=(v-u)/2$, and tables of squares modulo small numbers rule out most values of $x$ before $x^2-N$ is tested. The most general form of the same idea is a congruence of squares. If $x^2\equiv y^2\pmod N$ and $x\not\equiv\pm y$, then $\gcd(x-y,N)$ is a proper divisor of $N$, and such pairs can be assembled from relations $x_i^2\equiv\pm\prod p_j^{e_{ij}}$ whose exponent vectors add up to an even vector.

Primality is a different problem, because a certificate of compositeness can be much shorter than a factor. If $x^{n-1}\not\equiv1\pmod n$, then $n$ is not prime, and this Fermat test is wrong only for the rare pseudoprimes. A converse needs the factorization of $n-1$. A strengthening that also watches the square roots of $1$ met on the way to $x^{n-1}$ detects every odd composite with probability at least $3/4$ for a random base. For one family of numbers an exact test exists: $2^q-1$ is prime if and only if a short sequence of squares modulo $2^q-1$ ends in $0$, and the proof lives in the ring $\mathbb Z[\sqrt3]$ with the unit $2+\sqrt3$.

### Definitions, results and proofs

Everything below depends on the unique factorization of integers, so the section begins by stating it.

**Definition C4.4.5.4.1 (primes and the prime factorization, TAOCP Eq. 4.5.4-(1)).** A positive integer $p>1$ is prime if its only positive divisors are $1$ and $p$. Every integer $N\ge1$ can be written in exactly one way as $N=p_1p_2\cdots p_t$ with $t\ge0$ and primes $p_1\le p_2\le\dots\le p_t$. This list is the prime factorization of $N$.

Node: 4.5.4-(1) · Lean: `Nat.primeFactorsList`, `Nat.prod_primeFactorsList`, `Nat.primeFactorsList_unique`, from Mathlib

For $N=1$ the list is empty and $t=0$; the factorization of $3036$ is $2\cdot2\cdot3\cdot11\cdot23$, with $t=5$. Existence is an induction: if $N>1$ is not prime it is a product $ab$ with $1<a,b<N$, and each part has a factorization. Uniqueness comes from the fact that a prime dividing a product divides one of the factors (Euclid's lemma, a consequence of Theorem C4.4.5.2.3). The number $t$ is also written $\Omega(N)$, and $1\le t\le\lg N$ for $N\ge2$ because every $p_i\ge2$.

Trial division needs a rule for when to stop. The next lemma gives one that never has to mention primes among the divisors.

**Lemma C4.4.5.4.2 (the stopping rule of trial division, TAOCP Section 4.5.4, text before Algorithm 4.5.4A).** Let $n\ge2$ have no prime factor smaller than $d$, where $d\ge2$. If $n\bmod d\ne0$ and $\lfloor n/d\rfloor\le d$, then $n$ is prime.

Node: 4.5.4-lem-stop · Lean: not yet stated

*Proof.* The idea is to squeeze $n$ between two bounds that cannot both hold. Suppose $n$ is not prime and let $p_1$ be its smallest prime factor. Then $n\ge p_1^2$ and, by hypothesis, $p_1\ge d$. Because $d\nmid n$, $p_1\ne d$ (otherwise $d=p_1$ would divide $n$), so $p_1\ge d+1$ and $n\ge(d+1)^2=d^2+2d+1$. On the other hand $\lfloor n/d\rfloor\le d$ gives $n<(d+1)d=d^2+d$. The two bounds contradict each other. $\square$

Only the hypothesis "no prime factor less than $d$" enters the proof, so the lemma holds even when $d$ is not itself prime. That is what allows the wheel of Algorithm C4.4.5.4.22 to skip the work of keeping a table of primes.

How long does trial division take? The answer depends on how many primes lie below $\sqrt N$, and on how the largest prime factor of a random integer is distributed.

**Theorem C4.4.5.4.3 (counting the primes, TAOCP Eqs. 4.5.4-(3) and (4)).** Let $\pi(x)$ be the number of primes $\le x$ and $\mathrm{L}(x)=\int_2^x dt/\ln t$. For some constant $A>0$, $\pi(x)=\mathrm{L}(x)+O\bigl(x\,e^{-A\sqrt{\log x}}\bigr)$, and for every fixed $r\ge0$ $$\pi(x)=\frac{x}{\ln x}+\frac{x}{(\ln x)^2}+\frac{2!\,x}{(\ln x)^3}+\dots+\frac{r!\,x}{(\ln x)^{r+1}}+O\Bigl(\frac{x}{(\log x)^{r+2}}\Bigr).$$

Node: 4.5.4-(3) · Lean: `Nat.primeCounting` (the function $\pi$ only; the asymptotic law is not in Mathlib)

The first form is the prime number theorem with the error term of de la Vallée Poussin. Its proof needs complex analysis and is not given here. The second form follows from the first by repeated integration by parts in $\int_2^x dt/\ln t$. For trial division the consequence is that dividing by all primes up to $\sqrt N$ takes $\pi(\sqrt N)\approx2\sqrt N/\ln N$ divisions. The values $\pi(10^3)=168$, $\pi(10^6)=78498$ and $\pi(10^7)=664579$ show how good the series is. The first term $x/\ln x$ alone is $144.8$ at $x=10^3$ and $72382$ at $x=10^6$, about $8\%$ low. The sum of the first four terms of the series is $78545$ at $x=10^6$, only $47$ above $\pi(10^6)$. So a table of the $168$ primes below $1000$ serves for every $N<10^6$.

The count of divisions is a worst case. On average the work is decided by the size of the largest prime factor, and the next theorem says how that is distributed.

**Theorem C4.4.5.4.4 (the largest prime factor of a random integer, TAOCP Eqs. 4.5.4-(6), (7)).** Let $P(n)$ be the largest prime factor of $n$. For $0<\alpha\le1$ the fraction of the integers $n\le x$ with $P(n)\le x^\alpha$ tends to $F(\alpha)$ as $x\to\infty$, where $F(\alpha)=1$ for $\alpha\ge1$ and $$F(\alpha)=\int_0^\alpha F\Bigl(\frac t{1-t}\Bigr)\frac{dt}t\qquad(0<\alpha\le1).$$ In particular $F(\alpha)=1+\ln\alpha$ for $\tfrac12\le\alpha\le1$, so the probability that a random $n\le x$ has a prime factor larger than $\sqrt x$ is $\ln2\approx0.693$. The second largest prime factor satisfies $P_2(n)\le x^\beta$ with the limit probability $G(\beta)=\int_0^\beta\bigl(G(\tfrac t{1-t})-F(\tfrac t{1-t})\bigr)\frac{dt}t$ for $0\le\beta\le\tfrac12$, and $G(\beta)=1$ for $\beta\ge\tfrac12$.

Node: 4.5.4-(6) · Lean: not yet stated

The equation for $F$ comes from counting the integers by their largest prime factor. Take those $n\le x$ whose largest prime factor $p$ lies between $x^t$ and $x^{t+dt}$. They have the form $n=pm$ with $m\le x/p\approx x^{1-t}$ and $P(m)\le p$. By Theorem C4.4.5.4.3 there are about $x^t\,dt/t$ such primes. The condition $P(m)\le p=(x^{1-t})^{t/(1-t)}$ holds for the fraction $F(t/(1-t))$ of the $m\le x^{1-t}$. So the number of such $n$ is about $(x^t\,dt/t)\,x^{1-t}F(t/(1-t))=x\,F(t/(1-t))\,dt/t$. This is $x\,dF(t)$, and integration gives the equation. The argument can be made rigorous, with an error of $O(1/\log x)$ (Ramaswami); only the heuristic is given here.

The closed form on $[\tfrac12,1]$ needs no heuristic, because there the integrand is trivial.

*Proof of the closed form.* For $\tfrac12\le t\le1$ the argument $t/(1-t)\ge1$, so $F=1$ there. For $\alpha\ge\tfrac12$ split the integral at $\alpha$ and use $F(1)=1$: $F(\alpha)=F(1)-\int_\alpha^1F(\tfrac t{1-t})\tfrac{dt}t=1-\int_\alpha^1\tfrac{dt}t=1+\ln\alpha$. $\square$

For $\alpha=e^{-1/2}=0.6065$ the formula gives $F=0.5$, and for $\alpha=e^{-1/10}=0.9048$ it gives $0.9$; these are two entries of the table of percentage points in the section. A count over all $n\le10^6$ gives the fraction $0.656$ of the $n$ with $P(n)>\sqrt{10^6}$, against $\ln2=0.693$, and the fraction $0.535$ of the $n$ with $P(n)\le10^{6\alpha}$ for $\alpha=e^{-1/2}$, against $0.5$. The agreement is rough, as the error term $O(1/\log x)$ warns. The practical consequence is that for about $69\%$ of the integers the largest prime factor exceeds $\sqrt N$, so trial division must run to the end of its range.

The other quantity of interest is how many prime factors an integer has, because each one costs a pass of the method.

**Theorem C4.4.5.4.5 (the number of prime factors, TAOCP Eqs. 4.5.4-(8) and (9)).** Let $t(N)$ be the number of prime factors of $N$ counted with multiplicity. For $N$ chosen at random in $1\le N\le x$, the probability that $t\le\ln\ln x+c\sqrt{\ln\ln x}$ tends to $\frac1{\sqrt{2\pi}}\int_{-\infty}^ce^{-u^2/2}du$. The mean of $t-\ln\ln x$ tends to $\gamma+\sum_p\bigl(\ln(1-\tfrac1p)+\tfrac1{p-1}\bigr)=1.03465\ldots$, where the sum is over the primes.

Node: 4.5.4-(8) · Lean: not yet stated

This theorem is quoted without proof. It says that $t$ is nearly normal with mean and variance both $\ln\ln x$, so about $99.73\%$ of the large $N\le x$ have $|t-\ln\ln x|\le3\sqrt{\ln\ln x}$, the value $\operatorname{erf}(3/\sqrt2)=0.9973$ of the normal integral. The numbers involved are small. Here $\ln\ln10^6=2.63$, and over all $n\le10^6$ the mean of $t(n)-\ln\ln10^6$ is $1.0008$, near the limit $1.0347$. So a typical integer below $10^6$ has about $3.6$ prime factors, and trial division strips all but the last one quickly.

The next lemma belongs to Pollard's method and explains why one stored value is enough to detect a repeat.

**Lemma C4.4.5.4.6 (the collision lemma for the rho method, TAOCP 4.5.4 after Eq. (11), Exercise 3.1-7).** Let $y_0,y_1,\dots$ be a sequence with $y_{i+1}=g(y_i)$ for a function $g$ on a finite set. Let $\mu$ be the length of its preperiod and $\lambda$ its period. That is, $y_i=y_j$ with $i<j$ holds if and only if $i\ge\mu$ and $\lambda\mid j-i$. Let $\ell(m)$ be the largest power of $2$ with $\ell(m)\le m$. Let $M=\max(\mu+1,\lambda)$ and let $2^e$ be the least power of $2$ with $2^e\ge M$. Then $m=2^e-1+\lambda$ is a value with $y_m=y_{\ell(m)-1}$, and $m<3M$.

Node: 4.5.4-alg-rho-lemma · Lean: not yet stated

*Proof.* The rho method keeps one checkpoint, $y_{\ell(m)-1}$, and compares each new term with it, so the lemma has to show that the checkpoint falls on the cycle and that the new term is a full period past it. Take $m=2^e-1+\lambda$. Since $\lambda\le M\le2^e$, $m\le2^{e+1}-1<2^{e+1}$, and $2^e\le m$ because $\lambda\ge1$. Hence $\ell(m)=2^e$ and the checkpoint is $y_{2^e-1}$. The index $2^e-1\ge M-1\ge\mu$, so $y_{2^e-1}$ lies on the cycle. Also $m-(2^e-1)=\lambda$, so $y_m=y_{2^e-1}$. Finally $2^e<2M$, because the least power of $2$ that is at least $M$ is less than $2M$, and $\lambda\le M$, so $m<2M+M=3M$. $\square$

So the method finds the repeat within $3M$ steps, where $M$ is about the larger of the preperiod and the period. A random function on $p$ points has $M$ of order $\sqrt p$, and for $x\mapsto x^2+1$ modulo a prime $p$ this is the reason for the cost $O(\sqrt p)$ of Algorithm C4.4.5.4.23. The run of that algorithm on $N=2021$ shows the lemma at work.

Pollard's method looks for a factor by chance. Fermat's method looks for it by structure, and its idea is a different way to write $N$.

**Theorem C4.4.5.4.7 (Fermat's difference of squares, TAOCP Eqs. 4.5.4-(12) and (13)).** Let $N$ be odd and positive. The factorizations $N=uv$ with $u\ge v\ge1$ correspond one to one to the pairs of integers $(x,y)$ with $x>0$, $y\ge0$ and $N=x^2-y^2$, by $x=(u+v)/2$, $y=(u-v)/2$ and $u=x+y$, $v=x-y$. The factorization is trivial ($v=1$) if and only if $x=(N+1)/2$.

Node: 4.5.4-(12) · Lean: not yet stated

*Proof.* If $N=uv$ then $u$ and $v$ are both odd, so $u\pm v$ are even and $x,y$ are integers, and $x^2-y^2=\bigl((u+v)^2-(u-v)^2\bigr)/4=uv=N$. Conversely $x^2-y^2=(x+y)(x-y)=N$ gives $u=x+y\ge v=x-y\ge1$, since $N>0$ forces $x>y\ge0$, and $uv=N$. The two maps undo each other. For $v=1$, $x=(N+1)/2$. $\square$

A search for $x$ starts at $\lceil\sqrt N\rceil$, because $x^2\ge N$, and stops at the first $x$ for which $x^2-N$ is a perfect square. That $x$ is smallest when $u$ and $v$ are closest, so it produces the largest factor $v\le\sqrt N$. The method is therefore fast when $N$ has two factors near $\sqrt N$ and slow when $N$ has a small factor; in the worst case it tries $(N+1)/2-\lceil\sqrt N\rceil+1$ values of $x$ before it arrives at the trivial factorization.

Most values of $x$ can be discarded without computing a square root, and the next lemma is the observation that does it.

**Lemma C4.4.5.4.8 (the residue sieve, TAOCP Eq. 4.5.4-(14)).** Let $N$ be odd and let $m\ge2$. If $x^2-N=y^2$ for integers $x,y$, then $x\bmod m$ lies in the set $S_m=\{r\in\{0,\dots,m-1\}:\ r^2-N\ \text{is a square modulo}\ m\}$.

Node: 4.5.4-(14) · Lean: not yet stated

*Proof.* Reduce $x^2-N=y^2$ modulo $m$: $(x\bmod m)^2-N\equiv(y\bmod m)^2$. $\square$

Several moduli together keep only the classes with $x\bmod m_i\in S_{m_i}$ for every $i$. By the Chinese remainder theorem the fraction that survives is the product of the fractions $|S_{m_i}|/m_i$ when the $m_i$ are pairwise coprime. For $N=3589$ and the moduli $3,5,7,8,11$ the sets are $S_3=\{1,2\}$, $S_5=\{0,2,3\}$, $S_7=\{0,3,4\}$, $S_8=\{1,3,5,7\}$ and $S_{11}=\{1,2,5,6,9,10\}$, and the surviving fraction is $\frac23\cdot\frac35\cdot\frac37\cdot\frac48\cdot\frac6{11}=\frac{18}{385}=0.0468$. About $95\%$ of the values of $x$ are removed before any square root is taken.

Now to primality. Fermat's theorem gives a necessary condition for it, and the first question is whether the condition can be made sufficient.

**Theorem C4.4.5.4.9 (the converse of Fermat's theorem, TAOCP 4.5.4, Primality testing, Lucas).** Let $n>1$ be an integer. If some integer $x$ satisfies $x^{n-1}\equiv1\pmod n$ and $x^{(n-1)/p}\not\equiv1\pmod n$ for every prime $p$ that divides $n-1$, then $n$ is prime.

Node: 4.5.4-(16) · Lean: `lucas_primality`, `reverse_lucas_primality`, `lucas_primality_iff`

*Proof.* The idea is that such an $x$ has the largest order that any unit modulo $n$ can have, so there are as many units as there are nonzero residues. The congruence $x^{n-1}\equiv1$ shows that $x$ is a unit modulo $n$. Let $d$ be its order. Then $d\mid n-1$. If $d<n-1$, then $d$ divides $(n-1)/p$ for some prime $p\mid n-1$ (take $p$ a prime factor of $(n-1)/d$), so $x^{(n-1)/p}\equiv1$, contrary to hypothesis. So $d=n-1$, and the powers $x^0,\dots,x^{n-2}$ are $n-1$ distinct units modulo $n$. Hence $\varphi(n)\ge n-1$. The residues $1,\dots,n-1$ are the only candidates for units, so $\varphi(n)=n-1$, every $1\le k<n$ is coprime to $n$, and $n$ is prime. $\square$

The converse holds in the other direction too, since a prime $n$ has a primitive root, so the test is exact. Its price is the factorization of $n-1$, and that leads to the recursive certificate of Algorithm C4.4.5.4.27. Exercise 4.5.4-17 bounds the size of such a certificate.

Without the factorization of $n-1$ one is left with Fermat's theorem alone, and the question is how often it misleads.

**Definition C4.4.5.4.10 (pseudoprimes and Carmichael numbers, TAOCP 4.5.4 after Eq. (16)).** A composite integer $n$ is a *pseudoprime to the base $x$* if $x^{n-1}\equiv1\pmod n$. A composite $n$ is a *Carmichael number* if $x^{n-1}\equiv1\pmod n$ for every $x$ with $\gcd(x,n)=1$.

Node: 4.5.4-def-carmichael · Lean: `Nat.IsCarmichael`, `Nat.FermatPsp`, `Nat.ProbablePrime`

The number $341=11\cdot31$ is a pseudoprime to the base $2$, since $2^{10}=1024=3\cdot341+1$ gives $2^{10}\equiv1\pmod{341}$ and $10\mid340$. It is not a pseudoprime to the base $3$, because $3^{340}\equiv56\pmod{341}$, so a second base unmasks it.

The number $1105=5\cdot13\cdot17$ is the edge case in which no second base helps. Take $x$ coprime to $1105$. Then $x^4\equiv1\pmod5$, $x^{12}\equiv1\pmod{13}$ and $x^{16}\equiv1\pmod{17}$, and $\operatorname{lcm}(4,12,16)=48$ divides $1104=23\cdot48$. So $x^{1104}\equiv1$ modulo each prime and, by the Chinese remainder theorem, modulo $1105$. The Carmichael numbers below $5000$ are $561,1105,1729,2465,2821$. Every Carmichael number is a product of at least three distinct primes, which is why no product of two primes appears in this list.

Because a Carmichael number defeats the Fermat test for every base coprime to it, the test needs strengthening, and the next theorem does it.

**Theorem C4.4.5.4.11 (the strong probable prime test, TAOCP Algorithm 4.5.4P and Exercise 4.5.4-22).** Let $n$ be odd, $n-1=2^kq$ with $q$ odd, and $x$ an integer. Say that $n$ *passes the test with base $x$* if $x^q\equiv1\pmod n$ or $x^{2^jq}\equiv-1\pmod n$ for some $0\le j<k$. Every odd prime $n$ passes the test for every $x$ with $n\nmid x$. If $n$ is an odd composite, then the number of $x$ with $1\le x<n$ for which $n$ passes is less than $n/4$.

Node: 4.5.4-thm-strong-test · Lean: not yet stated

*Proof of the first claim.* The test follows the chain of squarings from $x^q$ up to $x^{n-1}$ and uses the fact that in a field the only square roots of $1$ are $\pm1$. Let $y_j=x^{2^jq}\bmod n$ for $0\le j\le k$. By Fermat's theorem $y_k=x^{n-1}\equiv1$. Let $j$ be the least index with $y_j\equiv1$. If $j=0$, then $x^q\equiv1$ and $n$ passes. If $j\ge1$, then $y_{j-1}^2\equiv1$ and $y_{j-1}\not\equiv1$. In the field $\mathbb Z/n$ the equation $u^2=1$ has only the roots $\pm1$, so $y_{j-1}\equiv-1$ with $j-1<k$, and $n$ passes. $\square$

The bound for composites is quoted; Exercise 4.5.4-22 asks for its proof. Over all odd composites $n<3000$ the largest value of the ratio (number of passing bases among $1\le x<n$)$/n$ is $450/1891=0.2380$, reached at $n=1891=31\cdot61$, below $1/4$ as the theorem says. For a random base the error is thus at most $1/4$ per trial, and $25$ random bases leave an error of at most $(1/4)^{25}\approx8.9\cdot10^{-16}$ for any odd composite.

The tests so far are either probabilistic or need a factorization. The next theorem is the one that removes both limits, at the price of a proof that is too long to give here.

**Theorem C4.4.5.4.12 (primality in polynomial time, AKS, TAOCP 4.5.4 Theorem A).** Let $n>1$ and $r$ be integers with $\gcd(n,r)=1$, and suppose that $n$ has order greater than $(\lg n)^2$ modulo $r$. Then $n$ is prime exactly when $(z+a)^n\equiv z^n+a$ in the ring $(\mathbb Z/n)[z]/(z^r-1)$ for every integer $a$ in the range $0\le a\le\sqrt r\,\lg n$.

Node: Theorem 4.5.4A · Lean: not yet stated

This is the theorem of Agrawal, Kayal and Saxena (2002), quoted without proof. The two small cases below show how the condition on $r$ is used and what a failure looks like.

For the prime $n=31$, $\lg^2 31=24.54$. Take $r=29$: the order of $31\equiv2$ modulo $29$ is $28>24.54$, and the range is $a\le\sqrt{29}\cdot\lg31=26.7$, so $a\le26$. The congruence holds for all $0\le a\le26$, as the theorem says it must for a prime.

For $n=33$ take $r=43$, where the order of $33$ modulo $43$ is $42>\lg^233=25.45$. The congruence fails already at $a=1$: the coefficient of $z^3$ in $(z+1)^{33}$ is $\binom{33}3=5456=165\cdot33+11\equiv11\pmod{33}$, and $11\ne0$. So $33$ is composite, which agrees with $33=3\cdot11$.

Back to factoring, and to the idea behind its most successful methods: a congruence of squares.

**Lemma C4.4.5.4.13 (congruent squares split $N$, TAOCP Eq. 4.5.4-(18)).** Let $N>1$ be an integer and let $x,y$ be integers with $x^2\equiv y^2\pmod N$ and $x\not\equiv\pm y\pmod N$. Then $\gcd(x-y,N)$ is a proper divisor of $N$, that is, $1<\gcd(x-y,N)<N$, and so is $\gcd(x+y,N)$.

Node: 4.5.4-(18) · Lean: not yet stated

*Proof.* Let $g=\gcd(x-y,N)$. If $g=N$, then $x\equiv y$, which is excluded. If $g=1$, then $x-y$ is invertible modulo $N$, and $N\mid(x-y)(x+y)$ gives $N\mid x+y$, so $x\equiv-y$, also excluded. Hence $1<g<N$. The same argument with $x+y$ in place of $x-y$ shows $1<\gcd(x+y,N)<N$. $\square$

For $N=77$, $x=10$, $y=32$, $10^2=100\equiv23$ and $32^2=1024=13\cdot77+23$, so $x^2\equiv y^2$, and $10\not\equiv\pm32$. Then $\gcd(10-32,77)=\gcd(22,77)=11$ and $\gcd(42,77)=7$, and $77$ is split.

The condition $x\not\equiv\pm y$ cannot be dropped. With $N=15$, $x=14$, $y=1$, $x^2\equiv y^2$ but $x\equiv-y$, and $\gcd(13,15)=1$, $\gcd(15,15)=15$ are both trivial. With $x=4$, $y=1$, $16\equiv1$ and $4\not\equiv\pm1$, and $\gcd(3,15)=3$ and $\gcd(5,15)=5$ split $15$.

A congruence of squares has to be found, and the way to find one is to multiply relations whose right sides are products of small primes.

**Lemma C4.4.5.4.14 (combining relations, TAOCP Eqs. 4.5.4-(19) to (21)).** Let $p_1,\dots,p_m$ be primes and put $p_0=-1$. Suppose that integers $X_1,\dots,X_s$ and exponent vectors $e_i=(e_{i0},\dots,e_{im})$ with $X_i^2\equiv\prod_jp_j^{e_{ij}}\pmod N$ are given. If a nonempty set $T$ of the relations has $\sum_{i\in T}e_{ij}$ even for every $j$, then with $x=\prod_{i\in T}X_i$ and $y=\prod_jp_j^{(\sum_{i\in T}e_{ij})/2}$ satisfy $x^2\equiv y^2\pmod N$. Such a set $T$ exists if $s>m+1$, and it is found by Gaussian elimination of the $s$ vectors $e_i\bmod2$ over the field with two elements.

Node: 4.5.4-(19) · Lean: not yet stated

*Proof.* The congruence is a calculation: $x^2=\prod_{i\in T}X_i^2\equiv\prod_{i\in T}\prod_jp_j^{e_{ij}}=\prod_jp_j^{\sum_Te_{ij}}=y^2$. For the existence of $T$, the vectors $e_i\bmod2$ lie in a space of dimension $m+1$ over $\mathbb F_2$, so $s>m+1$ of them are linearly dependent, and a dependence is a nonempty $T$ with an even sum. $\square$

The pair $(x,y)$ then splits $N$ by Lemma C4.4.5.4.13, unless $x\equiv\pm y$. For a product of two odd primes and $\gcd(x,N)=1$ the congruence $x^2\equiv y^2$ has four solutions $y$, two of which are $\pm x$. So if the relations behave like independent random draws, each dependence splits $N$ with probability $1/2$.

How many relations are needed, and how quickly can they be produced? The two theorems below give the answers for the continued fraction method and for Dixon's method, the first only as a heuristic.

**Theorem C4.4.5.4.15 (heuristic cost of the continued fraction method, TAOCP Eq. 4.5.4-(22)).** Let $N$ be the number to factor. The continued fraction method with the factor base of the $m$ smallest suitable primes, and $m$ chosen to balance the sieve against the elimination, finds a factor of $N$ in $\exp\bigl(\sqrt{2\ln N\ln\ln N}\,(1+o(1))\bigr)$ steps. This is a heuristic, not a theorem.

Node: 4.5.4-(22) · Lean: not yet stated

A proof would need the numbers $d_n<2\sqrt N$ to behave like random integers of that size, and no proof of that is known. The estimate still says something concrete. For $N=10^{30}$ the exponent is $\sqrt{2\cdot69.08\cdot4.235}=24.2$, which is about $10^{10.5}$ steps, against the $\sqrt N=10^{15}$ divisions of trial division.

**Theorem C4.4.5.4.16 (Dixon's random squares, TAOCP Theorem 4.5.4D).** Let $c>\sqrt8$ be a constant and $\epsilon(N)=c\sqrt{\ln\ln N/\ln N}$. Some algorithm runs in time $O(N^{\epsilon(N)})$ and finds a proper factor of $N$ with probability $1-O(1/N)$ for every $N$ with at least two distinct prime factors. The algorithm draws $X$ at random in $0\le X<N$, keeps the values for which $X^2\bmod N$ has all its prime factors in a factor base of the primes $\le y$ with $\ln y\approx\sqrt{\tfrac12\ln N\ln\ln N}$, and combines them by Lemma C4.4.5.4.14. Its time is $\exp\bigl(\sqrt{8\ln N\ln\ln N}\,(1+o(1))\bigr)$.

Node: Theorem 4.5.4D · Lean: not yet stated

Unlike the previous estimate, this one is a theorem, but its proof is not given here. Lemma C4.4.5.4.14 shows how the relations are used, and Algorithm C4.4.5.4.30 runs a small case by hand.

The last application of factoring is a use of its hardness. The cube scheme below is the smallest working example of a public-key code.

**Definition C4.4.5.4.17 (the cube scheme of public-key encoding, TAOCP 4.5.4 after Eq. (25)).** Let $N=pq$ with $p,q$ distinct primes such that $\gcd(3,(p-1)(q-1))=1$. A message $x$ with $0\le x<N$ is encoded as $y=x^3\bmod N$. The secret key is an integer $d$ with $3d\equiv1\pmod{\lambda}$, where $\lambda$ is a multiple of $\operatorname{lcm}(p-1,q-1)$, for instance $\lambda=(p-1)(q-1)$. The decoding is $x=y^d\bmod N$.

Node: 4.5.4-def-cube-scheme · Lean: not yet stated

Take $p=11$, $q=17$, $N=187$ and $(p-1)(q-1)=160$. Then $\gcd(3,160)=1$ and $3\cdot107=321=2\cdot160+1$, so $d=107$. The message $x=42$ is encoded as $42^3=74088=396\cdot187+36$, so $y=36$, and decoding gives $36^{107}\bmod187=42$. A smaller $\lambda$ works as well: with $\lambda=\operatorname{lcm}(10,16)=80$ the inverse of $3$ modulo $80$ is $27$, since $3\cdot27=81$, and $36^{27}\bmod187=42$ again. A message that is too small shows the weakness of the bare scheme: $x=5$ has $x^3=125<N$, so the cube root of $125$ is found without the key. This is why short messages are padded.

**Theorem C4.4.5.4.18 (the cube scheme works, TAOCP 4.5.4 after Eq. (25)).** In the setting of Definition C4.4.5.4.17, the map $x\mapsto x^3\bmod N$ is a bijection of $\{0,\dots,N-1\}$ and $(x^3)^d\equiv x\pmod N$ for every $x$.

Node: 4.5.4-thm-cube-scheme · Lean: `Nat.ModEq.pow_totient`, `Nat.pow_totient_mod_eq_one`, `Int.ModEq.pow_card_sub_one_eq_one` (Fermat and Euler only; the correctness of the scheme is not yet stated)

*Proof.* The key idea is to check $x^{3d}\equiv x$ separately modulo $p$ and modulo $q$ and then combine the two by the Chinese remainder theorem. Write $3d=1+k\lambda$ with $k\ge0$ and take a prime $r\in\{p,q\}$. If $r\mid x$, both $x^{3d}$ and $x$ are $\equiv0\pmod r$. Otherwise $x^{r-1}\equiv1\pmod r$ by Fermat's theorem, and $r-1\mid\lambda$, so $x^{3d}=x\cdot(x^{\lambda})^k\equiv x\pmod r$. By the Chinese remainder theorem $x^{3d}\equiv x\pmod N$. So $x\mapsto x^3$ has the left inverse $y\mapsto y^d$ on a finite set, and hence it is a bijection. $\square$

An enemy who knows $N$ and the code must find $d$, and this is as hard as factoring $N$ in the following sense: knowing $\lambda=(p-1)(q-1)$ together with $N$ gives $p$ and $q$ as the roots of $t^2-(N+1-(p-1)(q-1))t+N$. For $N=187$ and $160$ the sum is $187+1-160=28=11+17$ and the product is $187$.

Rabin's scheme replaces the cube by a square, and gains something that the cube scheme does not have: breaking it is exactly as hard as factoring.

**Theorem C4.4.5.4.19 (Rabin's square-root scheme, TAOCP 4.5.4 after Eq. (25)).** Let $N=pq$ with $p\equiv q\equiv3\pmod4$ distinct primes. Let $f=(p^{q-1}-q^{p-1})\bmod N$. Then $f^2\equiv1\pmod N$ and $f\not\equiv\pm1$. If $y\equiv x^2\pmod N$ with $\gcd(x,N)=1$, then $y$ has exactly four square roots modulo $N$, namely $\pm x$ and $\pm fx$. Anyone who knows two roots $x,x'$ with $x'\not\equiv\pm x$ finds $p$ and $q$ by $\gcd(x-x',N)$.

Node: 4.5.4-thm-rabin · Lean: not yet stated

*Proof.* The number $f$ is built to be $-1$ modulo one prime and $+1$ modulo the other. Modulo $p$, $q^{p-1}\equiv1$ and $p^{q-1}\equiv0$ (as $q-1\ge1$), so $f\equiv-1\pmod p$. Modulo $q$, $p^{q-1}\equiv1$ and $q^{p-1}\equiv0$, so $f\equiv1\pmod q$. Hence $f^2\equiv1$ modulo both primes, thus modulo $N$, and $f\not\equiv\pm1$ because its residues modulo $p$ and $q$ differ. For the roots, modulo a prime $r$ a nonzero square has exactly the two roots $\pm x$ in the field $\mathbb Z/r$, and by the Chinese remainder theorem the four sign choices modulo $p$ and $q$ give four roots. The signs $(+,+)$ give $x$, and the signs $(-,+)$ give $fx$, because $f\equiv-1\pmod p$ and $f\equiv1\pmod q$. The other two are the negatives. The last claim is Lemma C4.4.5.4.13. $\square$

Take $N=77=7\cdot11$. Then $p^{q-1}=7^{10}$ and $q^{p-1}=11^6$, and $f=(7^{10}-11^6)\bmod77=34$; indeed $34^2=1156=15\cdot77+1$. For $x=10$, $y=100\bmod77=23$, and the four roots of $23$ are $10$, $f\cdot10=340\bmod77=32$, $-10\equiv67$ and $-32\equiv45$. Check: $32^2=1024\equiv23$ and $45^2=2025=26\cdot77+23$. Knowing the two roots $10$ and $32$ gives $\gcd(10-32,77)=11$ and $\gcd(10+32,77)=7$, the factors of $77$.

The last results of the section concern the numbers $2^q-1$, where factoring is not needed at all.

**Definition C4.4.5.4.20 (Mersenne numbers and the Lucas-Lehmer sequence, TAOCP Eqs. 4.5.4-(27), (31) and (38)).** The *Mersenne number* is $M_q=2^q-1$ for an integer $q\ge2$. If $M_q$ is prime, then $q$ is prime. Put $\omega=2+\sqrt3$, $V_n=\omega^n+\omega^{-n}$ for $n\ge0$, and $L_0=4$, $L_{k+1}=(L_k^2-2)\bmod M_q$.

Node: 4.5.4-(27) · Lean: `mersenne`, `Nat.Prime.of_mersenne`, `LucasLehmerTest`

The sequence $V_n$ is the bridge between the recurrence and the ring $\mathbb Z[\sqrt3]$. It satisfies $V_0=2$ and $V_1=\omega+\omega^{-1}=(2+\sqrt3)+(2-\sqrt3)=4$, and $V_{2m}=\omega^{2m}+\omega^{-2m}=V_m^2-2$ because $\omega\omega^{-1}=1$. So $V_{2^k}$ is $L_k$ before reduction, and $L_k\equiv V_{2^k}\pmod{M_q}$. Every $V_n$ is an integer, because $V_n=U_{n+1}-U_{n-1}$ for the Lucas numbers $U$ with $U_{n+1}=4U_n-U_{n-1}$. The test uses the number $L_{q-2}\bmod M_q$.

For $q=5$, $M_5=31$: $L_0=4$, $L_1=14$, $L_2=194\bmod31=8$, $L_3=62\bmod31=0$, so the list is $[4,14,8,0]$ and ends in $0$.

**Theorem C4.4.5.4.21 (the Lucas-Lehmer test, TAOCP Theorem L).** For an odd prime $q$ put $M=2^q-1$. Then $M$ is prime if and only if $L_{q-2}\equiv0\pmod M$.

Node: Theorem 4.5.4L · Lean: `lucas_lehmer_sufficiency`, `lucas_lehmer_necessity`

The two directions need different ideas. For sufficiency, a zero at the end of the sequence forces $\omega$ to have order exactly $2^q$ modulo any prime factor $p$ of $M$, and that order is too large to fit in a group of $p^2-1$ elements. For necessity, the prime $M$ makes $\mathbb Z/M[\sqrt3]$ a field with $M^2$ elements, and the Frobenius map there computes $\omega^{(M+1)/2}$ exactly.

*Proof of sufficiency.* Let $L_{q-2}\equiv0$, that is $V_{2^{q-2}}\equiv0\pmod M$. Suppose that $M$ is composite and let $p$ be its least prime factor, so $p^2\le M$, and in fact $p^2<M$ because $M$ is not a square ($M\equiv3\pmod4$). Let $R=(\mathbb Z/p)[\sqrt3]=\mathbb Z/p[t]/(t^2-3)$, a ring with $p^2$ elements, and let $R^\times$ be its group of units, with at most $p^2-1$ elements. The element $\omega=2+\sqrt3$ is a unit of $R$, since $\omega\cdot(2-\sqrt3)=1$. From $\omega^{2^{q-2}}+\omega^{-2^{q-2}}\equiv0$ it follows that $\omega^{2^{q-1}}=-1$ and $\omega^{2^q}=1$ in $R$. Since $-1\ne1$ in $R$ ($p$ is odd, because $M$ is odd), the order of $\omega$ is exactly $2^q$. The order divides $|R^\times|\le p^2-1$. So $2^q\le p^2-1<M<2^q$, a contradiction, and $M$ is prime.

*Proof of necessity.* Let $M$ be prime. Since $q\ge3$, $M=2^q-1\equiv7\pmod8$, and $2^q\equiv2\pmod3$ because $q$ is odd, so $M\equiv1\pmod3$. By Euler's criterion $2^{(M-1)/2}\equiv1\pmod M$, since $2$ is a square modulo a prime $M\equiv7\pmod8$. By quadratic reciprocity, with $M\equiv3\pmod4$ and $3\equiv3\pmod4$, $\bigl(\frac3M\bigr)=-\bigl(\frac M3\bigr)=-\bigl(\frac13\bigr)=-1$. So $3$ is a non-residue modulo $M$, the ring $F=\mathbb Z/M[\sqrt3]$ is a field with $M^2$ elements, and the Frobenius map $u\mapsto u^M$ fixes $\mathbb Z/M$ and sends $\sqrt3$ to $\sqrt3\cdot3^{(M-1)/2}=-\sqrt3$. Hence $(1+\sqrt3)^M=1-\sqrt3$ and $(1+\sqrt3)^{M+1}=(1-\sqrt3)(1+\sqrt3)=1-3=-2$. Also $(1+\sqrt3)^2=4+2\sqrt3=2\omega$, so $(1+\sqrt3)^{M+1}=(2\omega)^{(M+1)/2}=2^{(M+1)/2}\omega^{(M+1)/2}$, and $2^{(M+1)/2}\equiv2$ by the criterion above. So $2\omega^{(M+1)/2}=-2$ and $\omega^{(M+1)/2}=-1$. With $(M+1)/2=2^{q-1}$ this says $\omega^{2^{q-1}}=-1$, and therefore $\omega^{2^{q-2}}+\omega^{-2^{q-2}}=\omega^{-2^{q-2}}(\omega^{2^{q-1}}+1)=0$. So $V_{2^{q-2}}\equiv0$ and $L_{q-2}\equiv0\pmod M$. $\square$

### Algorithms and programs

The algorithms follow the order of the section: trial division, the two methods of Pollard and Fermat with a bit-parallel sieve, the primality tests, the two methods that build a congruence of squares, and the Lucas-Lehmer test.

**Algorithm C4.4.5.4.22 (trial division by a wheel, TAOCP 4.5.4 first method).** Input: an integer $N\ge2$. Output: the prime factors of $N$ with multiplicity.

Node: Algorithm 4.5.4A · Lean: not yet stated

The method divides by the candidates $d=2,3,5,7,11,13,\dots$ in increasing order. A candidate need not be prime, but the list must contain every prime. The wheel $2,3,5$ followed by $7,11,13,17,19,23,25,29,31,35,\dots$, whose steps after $5$ alternate between $+2$ and $+4$, contains all primes and skips the multiples of $2$ and $3$. When a division leaves a quotient not larger than $d$, the rest is prime by Lemma C4.4.5.4.2.

```text
n <- N;  d <- first wheel term (2)
loop:
    (q, r) <- divmod(n, d)
    if r = 0:  output d;  n <- q;  continue        # same d again
    if q > d:  d <- next wheel term;  continue
    break
if n > 1:  output n                                   # n is prime
```

At the top of the loop $n$ has no prime factor smaller than $d$, and $N$ equals $n$ times the product of the printed factors. This invariant is what makes the test $q>d$ the stopping rule of Lemma C4.4.5.4.2. Each row of the run below is one division.

| $d$ | $n$ | $q$ | $r$ | action |
|---|---|---|---|---|
| 2 | 3036 | 1518 | 0 | output 2 |
| 2 | 1518 | 759 | 0 | output 2 |
| 2 | 759 | 379 | 1 | next $d$ |
| 3 | 759 | 253 | 0 | output 3 |
| 3 | 253 | 84 | 1 | next $d$ |
| 5 | 253 | 50 | 3 | next $d$ |
| 7 | 253 | 36 | 1 | next $d$ |
| 11 | 253 | 23 | 0 | output 11 |
| 11 | 23 | 2 | 1 | $q\le d$, stop |

The output is $2,2,3,11$, and then $n=23$ is prime, so $3036=2^2\cdot3\cdot11\cdot23$ after $9$ divisions. A prime pays the full price: $N=3037$ takes $20$ divisions and stops at $d=55$ with $q=55$. A product of two primes close to $\sqrt N$ is almost as bad, since $N=5183=71\cdot73$ takes $26$ divisions.

The number of divisions is at most the number of wheel terms up to $\sqrt n$ plus the number $t$ of prime factors, so it is $O(\sqrt N)$, and about $\sqrt N/3$ for a prime. A table of the primes in place of the wheel cuts the count to $\pi(\sqrt N)$ (Theorem C4.4.5.4.3).

Trial division spends its effort on every small number. Pollard's method spends it on a sequence that sooner or later repeats.

**Algorithm C4.4.5.4.23 (Pollard's rho method, TAOCP Eqs. 4.5.4-(10) and (11)).** Input: an odd composite integer $N$ and a start value $x_0$. Output: a proper divisor of $N$, or failure.

Node: Algorithm 4.5.4B · Lean: not yet stated

Take the sequence $x_{i+1}=(x_i^2+1)\bmod N$. If $p\mid N$ is a prime, the sequence modulo $p$ is eventually periodic, with a short period of about $\sqrt p$ steps, long before the sequence modulo $N$ repeats. At the first index $m$ with $x_m\equiv x_s\pmod p$, $p\mid\gcd(x_m-x_s,N)$. The value $x_s$ is a stored checkpoint that moves to $x_m$ each time $m$ reaches a power of two, which is the situation of Lemma C4.4.5.4.6.

```text
x <- x0;  s <- x0;  len <- 1;  left <- 1
loop:
    x <- (x*x + 1) mod N
    g <- gcd(x - s, N)
    if g = N:  return failure
    if g > 1:  return g
    left <- left - 1
    if left = 0:  s <- x;  len <- 2*len;  left <- len
```

If $m$ counts the passes, then at the test of pass $m$ the stored value is $s=x_{\ell(m)-1}$, where $\ell(m)$ is the largest power of $2$ with $\ell(m)\le m$. This holds because $s$ moves to $x_m$ when $m=2^e-1$, so it equals $x_{2^e-1}$ for $2^e\le m<2^{e+1}$.

The run takes $N=2021$, $x_0=2$ and $x\mapsto x^2+1$.

| $m$ | $x_m$ | stored $s$ | $\gcd(x_m-s,N)$ |
|---|---|---|---|
| 1 | 5 | 2 | 1 |
| 2 | 26 | 5 | 1 |
| 3 | 677 | 5 | 1 |
| 4 | 1584 | 677 | 1 |
| 5 | 996 | 677 | 1 |
| 6 | 1727 | 677 | 1 |
| 7 | 1555 | 677 | 1 |
| 8 | 910 | 1555 | 43 |

At $m=8$, $910-1555=-645=-3\cdot5\cdot43$, so $\gcd(645,2021)=43$ and $2021=43\cdot47$. The lemma predicts this index. Modulo $43$ the sequence is $2,5,26,32,36,7,7,\dots$, with preperiod $\mu=5$ and period $\lambda=1$, so $M=\max(\mu+1,\lambda)=6$, $2^e=8$, and $m=2^e-1+\lambda=8$. Modulo $47$ the sequence has $\mu=8$ and $\lambda=4$, and the lemma would need $m=19$ there, so the factor $43$ comes first. Which prime is found first depends only on which period is shorter.

Each pass costs one multiplication, one reduction and one gcd. By Lemma C4.4.5.4.6 the number of passes for a prime factor $p$ is below $3M$, and $M$ is of order $\sqrt p$ for a random map. So the method finds a factor $p\le\sqrt N$ in $O(\sqrt p)$ passes, about $N^{1/4}$ when $N=pq$ with $p\approx q$. The result $g=N$ is possible when all prime factors collide at the same pass, and then the run starts again with another $x_0$ or another polynomial.

Fermat's method has the opposite profile: it needs no luck, but it needs two factors near $\sqrt N$. The first version avoids multiplication altogether.

**Algorithm C4.4.5.4.24 (Fermat's method with additions only, TAOCP Eqs. 4.5.4-(12) and (13)).** Input: an odd integer $N>1$ that is not a perfect square. Output: factors $u\ge v$ with $uv=N$.

Node: Algorithm 4.5.4C · Lean: not yet stated

The task is to find $x,y$ with $x^2-y^2=N$ (Theorem C4.4.5.4.7) without a multiplication or a square root. The trick is to keep $a=2x+1$, $b=2y+1$ and $r=x^2-y^2-N$. A step $x\to x+1$ adds $a$ to $r$ and then $2$ to $a$, because $(x+1)^2-x^2=2x+1$. A step $y\to y+1$ subtracts $b$ from $r$ and adds $2$ to $b$. When $r$ is positive, $y$ is too small.

```text
x <- floor(sqrt(N));  a <- 2*x + 1;  b <- 1;  r <- x*x - N
loop:
    if r = 0:  return u = (a + b - 2)/2,  v = (a - b)/2
    r <- r + a;  a <- a + 2          # x <- x + 1
    while r > 0:  r <- r - b;  b <- b + 2    # raise y until r <= 0
```

At $r=0$, $x=(a-1)/2$ and $y=(b-1)/2$, so $u=x+y=(a+b-2)/2$ and $v=x-y=(a-b)/2$. At every test $r=x^2-y^2-N$ with $a=2x+1$ and $b=2y+1$, and after the inner loop $r\le0$, which makes $y$ the least value with $y^2\ge x^2-N$.

The run takes $N=3589$, with $\lfloor\sqrt N\rfloor=59$.

| $x$ | $a$ | $b$ | $r$ | $y$ |
|---|---|---|---|---|
| 59 | 119 | 1 | $-108$ | 0 |
| 60 | 121 | 9 | $-5$ | 4 |
| 61 | 123 | 25 | $-12$ | 12 |
| 62 | 125 | 33 | $-1$ | 16 |
| 63 | 127 | 41 | $-20$ | 20 |
| 64 | 129 | 47 | $-22$ | 23 |
| 65 | 131 | 53 | $-40$ | 26 |
| 66 | 133 | 57 | $-17$ | 28 |
| 67 | 135 | 61 | $0$ | 30 |

At $x=67$, $y=30$, $67^2-30^2=4489-900=3589$, so $u=97$, $v=37$ and $3589=37\cdot97$.

The loops run $x$ from $\lfloor\sqrt N\rfloor$ to $(u+v)/2$ and $y$ up to $(u-v)/2$, so the number of additions is $O(u+v)$. For $N=3589$ that is $8$ steps of $x$ and $30$ steps of $y$. A prime $N$ needs about $N/2$ steps, which is why the method is only good when a factorization near $\sqrt N$ exists.

The additions are cheap, but most values of $x$ are hopeless, and the residue sieve of Lemma C4.4.5.4.8 discards them in bulk.

**Algorithm C4.4.5.4.25 (Fermat's method with a sieve, TAOCP 4.5.4 Eq. (14) and after).** Input: an odd integer $N>1$ that is not a perfect square, and pairwise coprime moduli $m_1,\dots,m_r$. Output: $x$ and $y$ with $x^2-y^2=N$, found at the first $x\ge\lceil\sqrt N\rceil$ that works.

Node: Algorithm 4.5.4D · Lean: not yet stated

For each modulus $m_i$ list the set $S_{m_i}$ of the lemma; only the $x$ with $x\bmod m_i\in S_{m_i}$ for all $i$ need a square-root test.

```text
for each m_i:  S_i <- { c in 0..m_i-1 : (c*c - N) mod m_i is a square mod m_i }
x <- ceil(sqrt(N))
loop:
    if x mod m_i in S_i for every i:
        t <- x*x - N
        if t is a perfect square y*y:  return (x, y)
    x <- x + 1
```

At each pass no $x'$ with $\lceil\sqrt N\rceil\le x'<x$ has $x'^2-N$ a perfect square, because the sieve skips only the $x'$ that Lemma C4.4.5.4.8 excludes.

The run takes $N=3589$ and the moduli $3,5,7,8,11$ with the sets listed after the lemma. The first candidate is $x=60$. In the table below a $1$ means that $x\bmod m\in S_m$.

| $x$ | 60 | 61 | 62 | 63 | 64 | 65 | 66 | 67 |
|---|---|---|---|---|---|---|---|---|
| mod 3 | 0 | 1 | 2 | 0 | 1 | 2 | 0 | 1 |
| in $S_3$ | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| in $S_5$ | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| in $S_7$ | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| in $S_8$ | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| in $S_{11}$ | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| all | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

Only $x=67$ survives, and $67^2-3589=4489-3589=900=30^2$, so $3589=(67-30)(67+30)=37\cdot97$. The sieve replaced $8$ square-root tests by one. The density of survivors is $\prod|S_{m_i}|/m_i=18/385\approx0.047$, so about $1$ value in $21$ needs the test.

A sieve is only as fast as its inner loop. The program below tests $w$ values of $x$ at once with word operations.

**Program C4.4.5.4.26 (a bit-parallel pass of the sieve, own design).** Input: the tables of Algorithm C4.4.5.4.25 and the word length $w$ (bits per word). Output: a word whose bit $i$ is $1$ exactly when $x_0+i$ passes every modulus.

Node: 4.5.4-prog-sieve-pass · Lean: not yet stated

For each modulus $m$ keep a table $W_m[0..m-1]$ of words, where bit $i$ of $W_m[c]$ is $1$ if $(c+i)\bmod m\in S_m$. A block of $w$ values starting at $x_0$ then uses the single word $W_m[x_0\bmod m]$. Moving to the next block adds $w$ to $x_0$, so each modulus keeps a pointer $c_m=x_0\bmod m$ and updates it by $c_m\leftarrow(c_m+w)\bmod m$.

```text
for each block start x0:
    word <- all ones
    for each modulus m:
        word <- word AND W_m[c_m]
        c_m  <- c_m + (w mod m);  if c_m >= m: c_m <- c_m - m
    for each set bit i of word:  test x0 + i by the square-root test
    x0 <- x0 + w
```

Take $w=8$ and $x_0=60$, with bit $0$ written on the left. The words are the rows $W_m[x_0\bmod m]$: for $m=3$ it is $01101101$, for $m=5$ it is $10110101$, for $m=7$ it is $10010011$, for $m=8$ it is $01010101$ and for $m=11$ it is $11001101$. Their AND is $00000001$, so only bit $7$ is set and only $x=67$ is tested, in agreement with the table of Algorithm C4.4.5.4.25.

Per modulus the pass does one load, one AND, one addition and one conditional subtraction, counted as two operations, which makes $5r$ word operations for $r$ moduli. The loop and the zero test add about $2$ more, so a block of $w$ values costs $5r+2$ operations on a simple machine. The tables take $\sum m_i$ words.

Turning to primality, the first algorithm is the exact test of Theorem C4.4.5.4.9, which produces a certificate of primality that anyone can check.

**Algorithm C4.4.5.4.27 (a primality certificate by Lucas's converse, TAOCP 4.5.4, Primality testing).** Input: a prime $n$ and the prime factorization of $n-1$. Output: a certificate that can be checked with $O(\log n)$ modular multiplications per prime factor, recursively.

Node: 4.5.4-alg-lucas-proof · Lean: `lucas_primality`, `reverse_lucas_primality`

The certificate for $n$ consists of a base $x$, the primes $p_1,\dots,p_t$ of $n-1$, and a certificate for each $p_i$ (none for $p=2$). Theorem C4.4.5.4.9 says that if $x$ passes the order test, then $n$ is prime, provided each $p_i$ is.

```text
certify(n):
    if n = 2:  return trivial
    factor n - 1 into primes p_1, ..., p_t
    find x with  x^(n-1) = 1 (mod n)  and  x^((n-1)/p_i) != 1 (mod n)  for all i
    return (n, x, [certify(p_i) for each distinct p_i])
```

Every node of the certificate tree is an odd prime or $2$, and the check at a node needs only the checks of its children.

The run takes $n=463$, where $n-1=462=2\cdot3\cdot7\cdot11$. With $x=3$, $3^{462}\equiv1$, $3^{231}\equiv462\ne1$, $3^{154}\equiv21\ne1$, $3^{66}\equiv412\ne1$ and $3^{42}\equiv158\ne1$ modulo $463$, so $463$ is prime if $2,3,7,11$ are. The choice of base matters: $x=2$ fails, because $2^{231}\equiv1\pmod{463}$ shows that its order divides $231$, and the test at $p=2$ fails. The children are certified in the same way. For $n=7$, $x=3$, $6=2\cdot3$: $3^6\equiv1$, $3^3\equiv6\ne1$ and $3^2\equiv2\ne1$ modulo $7$. For $n=11$, $x=2$, $10=2\cdot5$: $2^{10}\equiv1$, $2^5\equiv10$ and $2^2=4$ modulo $11$; for $5$, with $x=2$, $2^4\equiv1$ and $2^2\equiv4\ne1$ modulo $5$. For $n=3$, $x=2$: $2^2\equiv1$ and $2^1\ne1$. The tree has the nodes $463,7,11,5,3$ besides $2$. There are $\varphi(462)=120$ primitive roots modulo $463$, so a random base works with probability $120/462$, about $0.26$.

A node with $t$ distinct prime factors in $n-1$ takes $t+1$ modular exponentiations of $O(\log n)$ multiplications each. The tree has size $O(\log n)$ nodes (Exercise 4.5.4-17).

When no factorization of $n-1$ is available, the practical test is the strong probable prime test.

**Algorithm C4.4.5.4.28 (the strong probable prime test, TAOCP Algorithm 4.5.4P).** Input: an odd integer $n>2$ and a base $x$ with $1<x<n-1$. Output: "composite" or "probably prime".

Node: Algorithm 4.5.4P · Lean: `Nat.ProbablePrime` (the Fermat test only; the strong test is not yet stated)

Write $n-1=2^kq$ with $q$ odd and square $x^q$ up to $k-1$ times. A prime passes by Theorem C4.4.5.4.11, and a composite fails for at least $3/4$ of the bases.

```text
find k, q with n - 1 = 2^k * q, q odd
y <- x^q mod n;  j <- 0
if y = 1:  return "probably prime"
loop:
    if y = n - 1:  return "probably prime"
    j <- j + 1
    if j = k:  return "composite"
    y <- y*y mod n
    if y = 1:  return "composite"
```

At the top of the loop $y=x^{2^jq}\bmod n$ with $0\le j<k$ and $y\ne1$. A value $y=1$ after a squaring, when the previous $y\ne\pm1$, means that $n$ has a square root of $1$ other than $\pm1$, and then $n$ is not prime.

The number $n=561$ with $x=2$ has $k=4$ and $q=35$, and the values of $y$ are $263,166,67,1$. The last square gives $y=1$ while $67\ne-1$, so $561$ is composite, although it is a Carmichael number that passes every Fermat test with a base coprime to it. This is the point of the strong test. Next $n=2047=23\cdot89$ with $x=2$: $2046=2\cdot1023$, so $k=1$, $q=1023$ and $2^{1023}\equiv1$, and the test says "probably prime". Here $2$ is a strong liar, and a second base would be needed. For the prime $n=97$, $96=2^5\cdot3$. Base $2$ gives $y=8,64,22,96$ and stops at $96=n-1$, and base $5$ gives $28,8,64,22,96$ and also stops. The Fermat number $F_5=2^{32}+1$ shows that a base can be blind while another sees: $2^{F_5-1}\equiv1$, but $5^{F_5-1}\bmod F_5=2179108346\ne1$, so $F_5$ is composite, as $F_5=641\cdot6700417$.

The cost is one modular exponentiation of about $\lg n$ squarings, and at most $k$ further squarings. For $25$ random bases the error is at most $(1/4)^{25}\approx8.9\cdot10^{-16}$.

The next two algorithms return to factoring and build the congruence of squares of Lemma C4.4.5.4.13, the first from the continued fraction of $\sqrt N$ and the second from random draws.

**Algorithm C4.4.5.4.29 (relations from the continued fraction of $\sqrt N$, TAOCP Eqs. 4.5.4-(19) to (22)).** Input: an integer $N$ that is not a square and a factor base $\{-1,p_1,\dots,p_m\}$. Output: congruences $P^2\equiv\pm\prod p_j^{e_j}\pmod N$.

Node: Algorithm 4.5.4E · Lean: not yet stated

Let $a_0=\lfloor\sqrt N\rfloor$. The continued fraction of $\sqrt N$ gives numbers $P_{n-1}$ with $P_{n-1}^2\equiv(-1)^nd_n\pmod N$ and $0<d_n<2\sqrt N$ (Exercise 4.5.3-12(c)). Because the $d_n$ are small, they have a good chance of factoring over a small base. The identity behind this is $P_{n-1}^2-NQ_{n-1}^2=(-1)^nd_n$, which shows that a prime $p\nmid N$ dividing $d_n$ must have $N$ as a square modulo $p$ (Exercise 4.5.4-14), so only such primes enter the base.

```text
m <- 0;  d <- 1;  a <- a0;  Pprev <- 1;  P <- a0 mod N
for n = 1, 2, 3, ...:
    m <- d*a - m
    d <- (N - m*m) / d
    a <- floor((a0 + m) / d)
    # now P = P_{n-1} (mod N)
    if d factors over the base:  record (P, (-1)^n * d, exponents)
    (Pprev, P) <- (P, (a*P + Pprev) mod N)
combine records by Lemma C4.4.5.4.14, then use Lemma C4.4.5.4.13
```

After the update at index $n$, $m=m_n$, $d=d_n$, $a=a_n$ and $P\equiv P_{n-1}$, with $P_{n-1}^2\equiv(-1)^nd_n\pmod N$. This is the invariant that every recorded relation relies on.

The run takes $N=6499=67\cdot97$, $a_0=80$ and the base $\{-1,2,3,5\}$.

| $n$ | $a_n$ | $P_{n-1}$ | $(-1)^nd_n$ | over $\{-1,2,3,5\}$ |
|---|---|---|---|---|
| 1 | 1 | 80 | $-99$ | no ($11$) |
| 2 | 1 | 81 | $62$ | no ($31$) |
| 3 | 1 | 161 | $-75$ | $-1\cdot3\cdot5^2$ |
| 4 | 1 | 242 | $73$ | no |
| 5 | 1 | 403 | $-66$ | no ($11$) |
| 6 | 1 | 645 | $89$ | no |
| 7 | 5 | 1048 | $-27$ | $-1\cdot3^3$ |
| 8 | 2 | 5885 | $54$ | $2\cdot3^3$ |

Check the third row: $161^2=25921=4\cdot6499-75$, so $161^2\equiv-75$. The relations $n=3$ and $n=7$ have the exponent vectors $(1,0,1,2)$ and $(1,0,3,0)$ on $(-1,2,3,5)$, and their sum $(2,0,4,2)$ is even. So $x=161\cdot1048\bmod6499=6253$ and $y=(-1)^{1}3^{2}5=-45\equiv\pm45$, and $6253^2\equiv45^2\pmod N$. Then $\gcd(6253-45,6499)=97$ and $\gcd(6253+45,6499)=67$, so $6499=67\cdot97$. Notice that the prime $7$ was left out of the base for a reason: $N\equiv3\pmod7$ is not a square modulo $7$ (as $N^3\equiv6\equiv-1\pmod7$), so $7$ cannot divide any $d_n$.

One step of the recurrence is $O(1)$ arithmetic operations on numbers of the size of $N$, and the $d_n$ stay below $2\sqrt N$, which is the reason for the method. The heuristic count of steps is Theorem C4.4.5.4.15.

**Algorithm C4.4.5.4.30 (Dixon's random squares).** Input: an odd composite $N$ that is not a prime power, and the base of the primes $p_1,\dots,p_m$. Output: a proper factor of $N$, or failure.

Node: 4.5.4-alg-dixon · Lean: not yet stated

Take random $X$, compute $V=X^2\bmod N$, and keep the $X$ for which $V$ is smooth over the base. Once there are more than $m$ relations (the base has no $-1$ here) a dependence gives $x^2\equiv y^2$ by Lemma C4.4.5.4.14.

```text
relations <- empty
while number of relations <= m:
    X <- random in 1..N-1;  V <- X*X mod N
    if V factors completely over the base:  add (X, exponent vector of V)
find a nonempty subset T whose exponent vectors sum to even entries (mod 2 elimination)
x <- product of X over T mod N;  y <- product of p_j^(sum/2) mod N
g <- gcd(x - y, N)
if 1 < g < N:  return g  else draw more relations
```

Each stored pair $(X,e)$ satisfies $X^2\equiv\prod p_j^{e_j}\pmod N$.

The run takes $N=2021=43\cdot47$ with the base $\{2,3,5,7\}$. The draws are

| $X$ | $V=X^2\bmod2021$ | smooth? |
|---|---|---|
| 60 | 1579 | no |
| 103 | 504 | $2^3\cdot3^2\cdot7$ |
| 91 | 197 | no |
| 128 | 216 | $2^3\cdot3^3$ |
| 77 | 1887 | no ($3\cdot629$) |
| 156 | 84 | $2^2\cdot3\cdot7$ |

and only three of the six are smooth. Their exponent vectors modulo $2$ are $504\mapsto(1,0,0,1)$, $216\mapsto(1,1,0,0)$ and $84\mapsto(0,1,0,1)$, and their sum is even. The sum of the exponents is $[8,6,0,2]$. So $x=103\cdot128\cdot156\bmod2021=1347$ and $y=2^4\cdot3^3\cdot7=3024\equiv1003$, and $\gcd(1347-1003,2021)=43$ and $\gcd(1347+1003,2021)=47$.

The expected number of draws is $m$ times the inverse of the probability that $V$ is smooth, and the elimination takes $O(m^3)$ bit operations. The balance between the two is Theorem C4.4.5.4.16.

The last algorithm needs no factoring and no randomness, only a recurrence.

**Algorithm C4.4.5.4.31 (the Lucas-Lehmer test, TAOCP Theorem L).** Input: an odd prime $q$. Output: whether $2^q-1$ is prime.

Node: 4.5.4-alg-lucas-lehmer · Lean: `LucasLehmerTest`, `lucasLehmerResidue`, `lucas_lehmer_sufficiency`, `lucas_lehmer_necessity`

Square and subtract $2$, $q-2$ times, working modulo $M=2^q-1$. By Theorem C4.4.5.4.21, $M$ is prime exactly when the result is $0$.

```text
M <- 2^q - 1;  L <- 4
repeat q - 2 times:  L <- (L*L - 2) mod M
return (L = 0)
```

After $k$ rounds $L\equiv V_{2^k}\pmod M$, which connects the loop to the theorem. The lists $[L_0,\dots,L_{q-2}]$ for the first cases are as follows.

| $q$ | $M$ | $L_0,\dots,L_{q-2}$ | result |
|---|---|---|---|
| 3 | 7 | 4, 0 | prime |
| 5 | 31 | 4, 14, 8, 0 | prime |
| 7 | 127 | 4, 14, 67, 42, 111, 0 | prime |
| 11 | 2047 | 4, 14, 194, 788, 701, 119, 1877, 240, 282, 1736 | composite |

For $q=11$ the last value is $1736\ne0$, and indeed $2047=23\cdot89$. This shows that a prime exponent is not enough. The test gives the Mersenne exponents $2,3,5,7,13,17,19,31,61,89,107,127$ below $300$, where the case $q=2$, $M=3$, is separate, and the primes $q=67$ and $q=257$, which are not exponents, give composite $M$.

The cost is $q-2$ squarings of $q$-bit numbers. The reduction modulo $2^q-1$ needs only shifts and one addition, because $2^q\equiv1$, and this is far cheaper than a general modular reduction.

The section ends with a number that several of the methods above can factor, so that they can be compared.

**Example C4.4.5.4.32 (a hand run of the methods on one number, TAOCP 4.5.4).** The number $2^{34}+1$ is $4x^4+1$ with $x=2^8$. Euler's identity $4x^4+1=(2x^2+2x+1)(2x^2-2x+1)$ gives $2^{34}+1=(2^{17}+2^9+1)(2^{17}-2^9+1)=131585\cdot130561$.

Node: 4.5.4-ex-hand-run · Lean: not yet stated

Algorithm C4.4.5.4.22 splits each factor. For $131585$ the divisions by $2,3$ fail and $d=5$ gives $131585=5\cdot26317$. For $130561$ the first factor is found at $d=137$ and the cofactor is $953$. So $2^{34}+1=5\cdot137\cdot953\cdot26317$, with all four factors prime. The identity is itself an instance of Theorem C4.4.5.4.7, the difference of squares $(2x^2+1)^2-(2x)^2$.

### The exercises

Exercises 4.5.4-1 to 4.5.4-3 are the place to start; they are trial division, and they fix the cost model that the rest of the section improves on. Exercises 4.5.4-5 to 4.5.4-7 do the same for Fermat's method and its sieve, and Exercise 4.5.4-8 treats the sieve of Eratosthenes. The analysis of the rho method is Exercise 4.5.4-4, with a harder companion in 4.5.4-21; they test the reading of Lemma C4.4.5.4.6.

For primality, Exercise 4.5.4-9 characterizes the Carmichael numbers through $\lambda(n)$ and so sharpens Definition C4.4.5.4.10. Exercise 4.5.4-22 asks for the proof of the bound $1/4$ that Theorem C4.4.5.4.11 only quotes, and Exercises 4.5.4-23 and 4.5.4-24 take up the Jacobi symbol and a test of Adleman. Proofs of primality are the subject of Exercises 4.5.4-10, 4.5.4-15, 4.5.4-17, 4.5.4-26 and 4.5.4-27: Selfridge's test, the sequences of Lucas and Lehmer, the size of a certificate, Pocklington's test and numbers of the form $5\cdot2^n+1$. Exercise 4.5.4-16, on whether there are infinitely many Mersenne primes, is open.

The methods built on congruences of squares are the largest group: Exercises 4.5.4-11 to 4.5.4-14, 4.5.4-28 to 4.5.4-31, 4.5.4-36 and 4.5.4-37 work with the continued fraction method and Dixon's method, and Exercise 4.5.4-14 supplies the fact about primes dividing $d_n$ that Algorithm C4.4.5.4.29 uses. Exercise 4.5.4-18 asks about the second largest prime factor, and Exercises 4.5.4-19 and 4.5.4-20 about the $p-1$ and $p+1$ methods of Pollard. Exercise 4.5.4-25 concerns Riemann's formula for $\pi(x)$.

The cryptographic exercises are 4.5.4-32 to 4.5.4-35, 4.5.4-43 to 4.5.4-45 and 4.5.4-47, on the schemes of RSA and Rabin and on attacks on them, with Exercise 4.5.4-46 on Adleman's method for discrete logarithms. Exercises 4.5.4-38 and 4.5.4-39 are on useless primes and chains of primes. Exercise 4.5.4-40 is Shamir's fast factoring on a machine with unit-cost arithmetic, 4.5.4-41 the method of Lagarias, Miller and Odlyzko for computing $\pi(N^3)$, and 4.5.4-42 a method of Lenstra for divisors in a residue class; these lead furthest from the section.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.5.4-1 | 10 |  | K1 | not yet stated | X2, Exercise 4.5.4-1 |
| 4.5.4-2 | 15 |  | K2 | not yet stated | X2, Exercise 4.5.4-2 |
| 4.5.4-3 | 20 | M | K1 | not yet stated | X2, Exercise 4.5.4-3 |
| 4.5.4-4 | 29 | M | K1 | not yet stated | X2, Exercise 4.5.4-4 |
| 4.5.4-5 | 21 |  | K8 | not yet stated | X2, Exercise 4.5.4-5 |
| 4.5.4-6 | 24 | M | K1 | not yet stated | X2, Exercise 4.5.4-6 |
| 4.5.4-7 | 25 |  | informal | not yet stated | X2, Exercise 4.5.4-7 |
| 4.5.4-8 | 23 | ▶ | K5 | not yet stated | X2, Exercise 4.5.4-8 |
| 4.5.4-9 | 25 | M | K1 | not yet stated | X2, Exercise 4.5.4-9 |
| 4.5.4-10 | 26 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.4-10 |
| 4.5.4-11 | 20 | M | K8 | not yet stated | X2, Exercise 4.5.4-11 |
| 4.5.4-12 | 28 | ▶ M | K5 | not yet stated | X2, Exercise 4.5.4-12 |
| 4.5.4-13 | 25 | HM | K1 | not yet stated | X2, Exercise 4.5.4-13 |
| 4.5.4-14 | 20 | M | K1 | not yet stated | X2, Exercise 4.5.4-14 |
| 4.5.4-15 | 34 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.4-15 |
| 4.5.4-16 | 50 | M | K9 | not yet stated | X2, Exercise 4.5.4-16 |
| 4.5.4-17 | 25 | M | K1 | not yet stated | X2, Exercise 4.5.4-17 |
| 4.5.4-18 | 23 | ▶ HM | K4 | not yet stated | X2, Exercise 4.5.4-18 |
| 4.5.4-19 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.5.4-19 |
| 4.5.4-20 | 40 | M | K5 | not yet stated | X2, Exercise 4.5.4-20 |
| 4.5.4-21 | 49 | M | K9 | not yet stated | X2, Exercise 4.5.4-21 |
| 4.5.4-22 | 30 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.4-22 |
| 4.5.4-23 | 35 | M | K1 | not yet stated | X2, Exercise 4.5.4-23 |
| 4.5.4-24 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.4-24 |
| 4.5.4-25 | 41 | HM | K1 | not yet stated | not yet written |
| 4.5.4-26 | 25 | ▶ M | K1 | not yet stated | not yet written |
| 4.5.4-27 | 30 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-28 | 27 | M | K1 | not yet stated | not yet written |
| 4.5.4-29 | 25 | M | K1 | not yet stated | not yet written |
| 4.5.4-30 | 35 | HM | K1 | not yet stated | not yet written |
| 4.5.4-31 | 20 | M | K1 | not yet stated | not yet written |
| 4.5.4-32 | 21 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-33 | 50 | M | K9 | not yet stated | not yet written |
| 4.5.4-34 | 30 | M | K5 | not yet stated | not yet written |
| 4.5.4-35 | 25 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-36 | 24 | HM | K7 | not yet stated | not yet written |
| 4.5.4-37 | 27 | M | K1 | not yet stated | not yet written |
| 4.5.4-38 | 25 |  | K3 | not yet stated | not yet written |
| 4.5.4-39 | 40 |  | K9 | not yet stated | not yet written |
| 4.5.4-40 | 36 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-41 | 28 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-42 | 35 | M | K5 | not yet stated | not yet written |
| 4.5.4-43 | 43 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-44 | 35 | M | K5 | not yet stated | not yet written |
| 4.5.4-45 | 41 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.4-46 | 30 | HM | K5 | not yet stated | not yet written |
| 4.5.4-47 | 50 | M | K9 | not yet stated | not yet written |

### Lean

The Lean files of the project do not cover this section, but Mathlib has a good deal of the number theory behind it. It proves the unique factorization of a positive integer into primes (Definition C4.4.5.4.1), defines the function $\pi(x)$ without its asymptotic law, and proves Lucas's converse of Fermat's theorem together with its reverse, so that a prime is exactly a number that has a witness of the kind in Theorem C4.4.5.4.9. It defines Carmichael numbers and Fermat pseudoprimes, proves that $561$ and $1105$ are Carmichael numbers and that a Carmichael number has at least three prime factors, and proves Fermat's and Euler's theorems and quadratic reciprocity, which are the tools of the proofs above. The Lucas-Lehmer test is proved in both directions for the recurrence $L_{k+1}=L_k^2-2$ of Definition C4.4.5.4.20, together with the fact that a prime $2^p-1$ has a prime exponent $p$.

Everything algorithmic is missing, and so is every probabilistic or asymptotic statement: the rho method, Fermat's difference of squares, the strong probable prime test with its bound $1/4$, the theorem of Agrawal, Kayal and Saxena, Dixon's method, the continued fraction method, the correctness of the RSA and Rabin schemes, the asymptotic law for $\pi(x)$ and the distribution of the largest prime factor. For the reader this means that the exact statements of the section, the converse of Fermat's theorem and the Lucas-Lehmer test, can be relied on in Lean, while the cost estimates rest on the proofs and the quoted theorems of this chapter.

### Notes and history

Fermat described the method of difference of squares in 1643. Pollard published the rho method in 1975, after the method based on $p-1$ in 1974. Lucas gave the test for Mersenne numbers in 1878, and Lehmer improved it in 1930; Euler had shown in 1772 that $2^{31}-1$ is prime. Dixon found the method of random squares in 1978 and published it in 1981. Rivest, Shamir and Adleman proposed the public-key scheme with $N=pq$ and a cube in 1977, and Rabin the square-root variant in 1979. The primality test of Agrawal, Kayal and Saxena (2002) was the first that is both deterministic and polynomial in $\log n$.
