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

Section 4.5.4 has four goals. The first is the plain method: divide $N$ by $2,3,5,\dots$ until the remaining number is $1$ or is known to be prime. The method needs about $\sqrt{p}$ divisions when the two largest prime factors are near $p$, and the section measures this with the distribution of the largest prime factor of a random integer. The second goal is a set of faster methods for large $N$: Pollard's rho method, which finds a prime factor $p$ in about $\sqrt p$ steps by looking for a repeated value of a pseudorandom sequence modulo $p$; Fermat's difference of squares with sieves, which is quick when $N=uv$ with $u$ and $v$ close; and the congruence $x^2\equiv y^2\pmod N$ found through the continued fraction of $\sqrt{kN}$ or by random squares. The third goal is to decide primality without factoring: the converse of Fermat's theorem when $n-1$ is factored, the strong probable-prime test whose error is at most $1/4$ per trial, and the polynomial-time test of Agrawal, Kayal and Saxena. The fourth goal is the use of the hardness of factoring in the RSA scheme and the search of large primes with the Lucas-Lehmer test. The section needs Section 4.5.2 for the gcd, Section 4.5.3 for continued fractions, and from Section 1.2.4 and 3.2.1.2 the theorem of Fermat and the order of an element. This chapter writes $x\perp y$ for $\gcd(x,y)=1$ and $\lg$ for the logarithm to base $2$.

### The ideas

**Every integer is a product of primes in one way.** The product $N=p_1p_2\cdots p_t$ with $p_1\le\dots\le p_t$ prime is unique, so to factor $N$ means to find the list. A divisor found by any method is split again until all parts are prime.

**Division stops at the square root.** If $n$ is not prime then $n$ has a divisor $d$ with $d^2\le n$. So the divisions by $d$ can stop as soon as the quotient $\lfloor n/d\rfloor$ is not larger than $d$. The trial divisors need not be prime: a composite divisor never divides $n$ if all smaller primes were removed.

**A random sequence falls into a cycle.** A map of a finite set into itself, iterated from a start value, repeats after about the square root of the size of the set. Modulo $N=pq$ the sequence repeats earlier modulo the smaller prime, and the gcd of $N$ with a difference of two terms shows the repeat.

**A product of two close factors is a difference of squares.** If $N=uv$ then $N=x^2-y^2$ with $x=(u+v)/2$ and $y=(v-u)/2$. Tables of the squares modulo small numbers rule out most values of $x$ without the test of $x^2-N$.

**Fermat's theorem fails on most composite numbers.** If $x^{n-1}\not\equiv1\pmod n$ then $n$ is not prime. A converse needs the factorization of $n-1$, and a strengthening that looks at the square roots of $1$ on the way detects all composite numbers with probability at least $3/4$ per random base.

**A congruence of squares gives a factor.** If $x^2\equiv y^2\pmod N$ and $x\not\equiv\pm y$ then $\gcd(x-y,N)$ is a proper divisor of $N$. Such pairs come from products of relations $x_i^2\equiv\pm\prod p_j^{e_{ij}}$ whose exponent vectors add to an even vector.

**Special numbers have special tests.** The Mersenne number $2^q-1$ is prime if and only if a short sequence of squares modulo $2^q-1$ ends in $0$. The proof works in the ring $\mathbb Z[\sqrt3]$ with the unit $2+\sqrt3$.

### Definitions, results and proofs

**Definition C4.4.5.4.1 (primes and the prime factorization, TAOCP Eq. 4.5.4-(1)).** A positive integer $p>1$ is prime if its only positive divisors are $1$ and $p$. Every integer $N\ge1$ can be written in exactly one way as $N=p_1p_2\cdots p_t$ with $t\ge0$ and primes $p_1\le p_2\le\dots\le p_t$. This list is the prime factorization of $N$.

Node: 4.5.4-(1) · Lean: `Nat.primeFactorsList`, `Nat.prod_primeFactorsList`, `Nat.primeFactorsList_unique`, from Mathlib

For $N=1$ the list is empty and $t=0$. The factorization of $3036$ is $2\cdot2\cdot3\cdot11\cdot23$, with $t=5$. Existence follows by induction: if $N>1$ is not prime it is a product $ab$ with $1<a,b<N$ and each part has a factorization. Uniqueness follows from the fact that a prime dividing a product divides one of the factors (Euclid's lemma, a consequence of Theorem C4.4.5.2.3). The count $t$ is also called $\Omega(N)$, and it satisfies $1\le t\le\lg N$ for $N\ge2$ because every $p_i\ge2$.

**Lemma C4.4.5.4.2 (the stopping rule of trial division, TAOCP Section 4.5.4, text before Algorithm 4.5.4A).** Let $n\ge2$ have no prime factor smaller than $d$, where $d\ge2$. If $n\bmod d\ne0$ and $\lfloor n/d\rfloor\le d$, then $n$ is prime.

Node: 4.5.4-lem-stop · Lean: not yet stated

*Proof.* Suppose $n$ is not prime and let $p_1$ be its smallest prime factor. Then $n\ge p_1^2$ and $p_1\ge d$. Because $d\nmid n$ and $p_1$ is prime, $p_1\ne d$ unless $d=p_1$ divides $n$, which is excluded. So $p_1\ge d+1$ and $n\ge(d+1)^2=d^2+2d+1$. On the other hand $\lfloor n/d\rfloor\le d$ gives $n<(d+1)d=d^2+d$. This is a contradiction. $\square$

The lemma holds even when $d$ is not prime, because only the hypothesis "no prime factor less than $d$" is used.

**Theorem C4.4.5.4.3 (counting the primes, TAOCP Eqs. 4.5.4-(3) and (4)).** Let $\pi(x)$ be the number of primes $\le x$ and $\mathrm{L}(x)=\int_2^x dt/\ln t$. For some constant $A>0$, $\pi(x)=\mathrm{L}(x)+O\bigl(x\,e^{-A\sqrt{\log x}}\bigr)$, and for every fixed $r\ge0$ $$\pi(x)=\frac{x}{\ln x}+\frac{x}{(\ln x)^2}+\frac{2!\,x}{(\ln x)^3}+\dots+\frac{r!\,x}{(\ln x)^{r+1}}+O\Bigl(\frac{x}{(\log x)^{r+2}}\Bigr).$$

Node: 4.5.4-(3) · Lean: `Nat.primeCounting` (the function $\pi$ only; the asymptotic law is not in Mathlib)

The first form is the prime number theorem with the error term of de la Vallée Poussin. It is quoted without proof: the proof needs complex analysis and is outside the scope of the handbook. The second form follows from the first by repeated integration by parts of $\int_2^x dt/\ln t$. For the cost of trial division the consequence is that dividing by all primes up to $\sqrt N$ takes $\pi(\sqrt N)\approx2\sqrt N/\ln N$ divisions. Python gives $\pi(10^3)=168$, $\pi(10^6)=78498$ and $\pi(10^7)=664579$. The first term $x/\ln x$ alone is $144.8$ at $x=10^3$ and $72382$ at $x=10^6$, which is $8\%$ low. The sum of the four first terms of the series is $78545$ at $x=10^6$, which is $47$ above $\pi(10^6)$. So a table of $168$ primes below $1000$ serves for every $N<10^6$.

**Theorem C4.4.5.4.4 (the largest prime factor of a random integer, TAOCP Eqs. 4.5.4-(6), (7)).** Let $P(n)$ be the largest prime factor of $n$. For $0<\alpha\le1$ the fraction of the integers $n\le x$ with $P(n)\le x^\alpha$ tends to $F(\alpha)$ as $x\to\infty$, where $F(\alpha)=1$ for $\alpha\ge1$ and $$F(\alpha)=\int_0^\alpha F\Bigl(\frac t{1-t}\Bigr)\frac{dt}t\qquad(0<\alpha\le1).$$ In particular $F(\alpha)=1+\ln\alpha$ for $\tfrac12\le\alpha\le1$, so the probability that a random $n\le x$ has a prime factor larger than $\sqrt x$ is $\ln2\approx0.693$. The second largest prime factor satisfies $P_2(n)\le x^\beta$ with the limit probability $G(\beta)=\int_0^\beta\bigl(G(\tfrac t{1-t})-F(\tfrac t{1-t})\bigr)\frac{dt}t$ for $0\le\beta\le\tfrac12$, and $G(\beta)=1$ for $\beta\ge\tfrac12$.

Node: 4.5.4-(6) · Lean: not yet stated

*Heuristic derivation of the equation.* The integers $n\le x$ whose largest prime factor $p$ lies between $x^t$ and $x^{t+dt}$ have the form $n=pm$ with $m\le x/p\approx x^{1-t}$ and $P(m)\le p$. The primes in that range number about $x^t\,dt/t$ (Theorem C4.4.5.4.3). The condition $P(m)\le p=(x^{1-t})^{t/(1-t)}$ holds for the fraction $F(t/(1-t))$ of the $m\le x^{1-t}$. So the number of such $n$ is about $(x^t\,dt/t)\,x^{1-t}F(t/(1-t))=x\,F(t/(1-t))\,dt/t$. This is $x\,dF(t)$, and integration gives the equation. The argument can be made rigorous, and the error is $O(1/\log x)$ (Ramaswami); the handbook quotes this.

*Proof of the closed form on $[\frac12,1]$.* For $\tfrac12\le t\le1$ the argument $t/(1-t)\ge1$ and $F=1$ there. For $\alpha\ge\tfrac12$ split the integral at $\alpha$ and use $F(1)=1$: $F(\alpha)=F(1)-\int_\alpha^1F(\tfrac t{1-t})\tfrac{dt}t=1-\int_\alpha^1\tfrac{dt}t=1+\ln\alpha$. $\square$

*Check.* For $\alpha=e^{-1/2}=0.6065$ the formula gives $F=0.5$, and for $\alpha=e^{-1/10}=0.9048$ it gives $0.9$. These are two entries of the table of percentage points of the section. A count with Python for all $n\le10^6$ gives the fraction $0.656$ of $n$ with $P(n)>\sqrt{10^6}$, against $\ln2=0.693$, and the fraction $0.535$ of $n$ with $P(n)\le10^{6\alpha}$ for $\alpha=e^{-1/2}$, against $0.5$. The convergence is slow, as the error term $O(1/\log x)$ says.

The consequence for trial division: for about $69\%$ of the integers the last prime factor is larger than $\sqrt N$ and the method has to run to the end.

**Theorem C4.4.5.4.5 (the number of prime factors, TAOCP Eqs. 4.5.4-(8) and (9)).** Let $t(N)$ be the number of prime factors of $N$ counted with multiplicity. For $N$ chosen at random in $1\le N\le x$, the probability that $t\le\ln\ln x+c\sqrt{\ln\ln x}$ tends to $\frac1{\sqrt{2\pi}}\int_{-\infty}^ce^{-u^2/2}du$. The mean of $t-\ln\ln x$ tends to $\gamma+\sum_p\bigl(\ln(1-\tfrac1p)+\tfrac1{p-1}\bigr)=1.03465\ldots$, where the sum is over the primes.

Node: 4.5.4-(8) · Lean: not yet stated

The theorem is quoted without proof. It says that $t$ is close to a normal law whose mean and variance both equal $\ln\ln x$, so that about $99.73\%$ of the large $N\le x$ have $|t-\ln\ln x|\le3\sqrt{\ln\ln x}$ (the normal integral $\operatorname{erf}(3/\sqrt2)=0.9973$). The numbers are small: $\ln\ln10^6=2.63$, and for all $n\le10^6$ the mean of $t(n)-\ln\ln10^6$ is $1.0008$ by Python, near the limit $1.0347$. So a typical integer below $10^6$ has about $3.6$ prime factors, and trial division strips them quickly except the last.

**Lemma C4.4.5.4.6 (the collision lemma for the rho method, TAOCP 4.5.4 after Eq. (11), Exercise 3.1-7).** Let $y_0,y_1,\dots$ be a sequence with $y_{i+1}=g(y_i)$ for a function $g$ on a finite set. Let $\mu$ be the length of its preperiod and $\lambda$ its period. That is, $y_i=y_j$ with $i<j$ holds if and only if $i\ge\mu$ and $\lambda\mid j-i$. Let $\ell(m)$ be the largest power of $2$ with $\ell(m)\le m$. Let $M=\max(\mu+1,\lambda)$ and let $2^e$ be the least power of $2$ with $2^e\ge M$. Then $m=2^e-1+\lambda$ is a value with $y_m=y_{\ell(m)-1}$, and $m<3M$.

Node: 4.5.4-alg-rho-lemma · Lean: not yet stated

*Proof.* The index $\ell(m)-1$ is the checkpoint: the rho method stores $y_{\ell(m)-1}$ and compares it with $y_m$ for $m$ up to the next power of $2$. Take $m=2^e-1+\lambda$. Since $\lambda\le M\le2^e$, it follows that $m<2^{e+1}-1+1$, so $\ell(m)=2^e$ (as $2^e\le m$ because $\lambda\ge1$) and the checkpoint is $y_{2^e-1}$. The index $2^e-1\ge M-1\ge\mu$, so $y_{2^e-1}$ lies on the cycle. Also $m-(2^e-1)=\lambda$. So $y_m=y_{2^e-1}$. Finally $2^e<2M$ (the least power of $2$ that is $\ge M$ is less than $2M$) and $\lambda\le M$, so $m<2M+M=3M$. $\square$

The lemma says that the rho method finds the repeat within $3M$ steps, where $M$ is about the larger of the preperiod and the period. A random function on $p$ points has $M$ of order $\sqrt p$. For the sequence $x\mapsto x^2+1$ modulo a prime $p$ this is the reason for the cost $O(\sqrt p)$ of Algorithm 4.5.4B below. The example of the algorithm shows the lemma on $N=2021$.

**Theorem C4.4.5.4.7 (Fermat's difference of squares, TAOCP Eqs. 4.5.4-(12) and (13)).** Let $N$ be odd and positive. The factorizations $N=uv$ with $u\ge v\ge1$ correspond one to one to the pairs of integers $(x,y)$ with $x>0$, $y\ge0$ and $N=x^2-y^2$, by $x=(u+v)/2$, $y=(u-v)/2$ and $u=x+y$, $v=x-y$. The factorization is trivial ($v=1$) if and only if $x=(N+1)/2$.

Node: 4.5.4-(12) · Lean: not yet stated

*Proof.* If $N=uv$ with $u,v$ both odd, then $u\pm v$ are even, so $x$ and $y$ are integers, and $x^2-y^2=\bigl((u+v)^2-(u-v)^2\bigr)/4=uv=N$. Conversely $x^2-y^2=(x+y)(x-y)=N$ gives $u=x+y\ge v=x-y\ge1$ (since $N>0$ forces $x>y\ge0$) with $uv=N$. The two maps are inverse to each other. For $v=1$, $x=(N+1)/2$. $\square$

The search starts at $x=\lceil\sqrt N\rceil$ because $x^2\ge N$. It stops at the first $x$ for which $x^2-N$ is a perfect square. This $x$ gives the factor $v=x-y$ that is the largest one with $v\le\sqrt N$, because $x=(u+v)/2$ is smallest when $u$ and $v$ are closest. So the method is fast when $N$ has two factors near $\sqrt N$ and slow when $N$ has a small factor. It needs at most $(N+1)/2-\lceil\sqrt N\rceil+1$ values of $x$ before it gives the trivial factorization.

**Lemma C4.4.5.4.8 (the residue sieve, TAOCP Eq. 4.5.4-(14)).** Let $N$ be odd and let $m\ge2$. If $x^2-N=y^2$ for integers $x,y$, then $x\bmod m$ lies in the set $S_m=\{r\in\{0,\dots,m-1\}:\ r^2-N\ \text{is a square modulo}\ m\}$.

Node: 4.5.4-(14) · Lean: not yet stated

*Proof.* Reduce $x^2-N=y^2$ modulo $m$: $(x\bmod m)^2-N\equiv(y\bmod m)^2$. $\square$

Several moduli together keep the residue classes $x$ with $x\bmod m_i\in S_{m_i}$ for every $i$, and by the Chinese remainder theorem the fraction that survives is the product of the fractions $|S_{m_i}|/m_i$ when the $m_i$ are pairwise coprime. For $N=3589$ and the moduli $3,5,7,8,11$ the sets are $S_3=\{1,2\}$, $S_5=\{0,2,3\}$, $S_7=\{0,3,4\}$, $S_8=\{1,3,5,7\}$ and $S_{11}=\{1,2,5,6,9,10\}$. The fraction is $\frac23\cdot\frac35\cdot\frac37\cdot\frac48\cdot\frac6{11}=\frac{18}{385}=0.0468$. So the sieve removes about $95\%$ of the values of $x$ before any square root is taken.

**Theorem C4.4.5.4.9 (the converse of Fermat's theorem, TAOCP 4.5.4, Primality testing, Lucas).** Let $n>1$ be an integer. If some integer $x$ satisfies $x^{n-1}\equiv1\pmod n$ and $x^{(n-1)/p}\not\equiv1\pmod n$ for every prime $p$ that divides $n-1$, then $n$ is prime.

Node: 4.5.4-(16) · Lean: `lucas_primality`, `reverse_lucas_primality`, `lucas_primality_iff`

*Proof.* The congruence $x^{n-1}\equiv1$ shows that $x$ is a unit modulo $n$. Let $d$ be the order of $x$ modulo $n$. Then $d\mid n-1$. If $d<n-1$, then $d$ divides $(n-1)/p$ for some prime $p\mid n-1$ (take $p$ a prime factor of $(n-1)/d$), and $x^{(n-1)/p}\equiv1$, a contradiction. So $d=n-1$. The powers $x^0,\dots,x^{n-2}$ are $n-1$ distinct units modulo $n$. So $\varphi(n)\ge n-1$. Only $n-1$ residues $1,\dots,n-1$ exist besides $0$, so $\varphi(n)=n-1$, and then every $1\le k<n$ is coprime to $n$. So $n$ is prime. $\square$

The converse also holds for a prime $n$: some $x$ is a primitive root. So the test is complete, but it needs the prime factorization of $n-1$. This leads to the recursive primality certificate of the algorithm 4.5.4-alg-lucas-proof below. Exercise 4.5.4-17 bounds the number of nodes of such a certificate.

**Definition C4.4.5.4.10 (pseudoprimes and Carmichael numbers, TAOCP 4.5.4 after Eq. (16)).** A composite integer $n$ is a *pseudoprime to the base $x$* if $x^{n-1}\equiv1\pmod n$. A composite $n$ is a *Carmichael number* if $x^{n-1}\equiv1\pmod n$ for every $x$ with $\gcd(x,n)=1$.

Node: 4.5.4-def-carmichael · Lean: `Nat.IsCarmichael`, `Nat.FermatPsp`, `Nat.ProbablePrime`

*Example 1.* The number $341=11\cdot31$ is a pseudoprime to the base $2$: $2^{10}=1024=3\cdot341+1$ gives $2^{10}\equiv1\pmod{341}$, and $10\mid340$. It is not a pseudoprime to the base $3$, since $3^{340}\equiv56\pmod{341}$.

*Example 2.* The number $1105=5\cdot13\cdot17$ is a Carmichael number. Take $x$ coprime to $1105$. Then $x^4\equiv1\pmod5$, $x^{12}\equiv1\pmod{13}$ and $x^{16}\equiv1\pmod{17}$, and $\operatorname{lcm}(4,12,16)=48$ divides $1104=23\cdot48$. So $x^{1104}\equiv1$ modulo each prime and, by the Chinese remainder theorem, modulo $1105$. The Carmichael numbers below $5000$ are $561,1105,1729,2465,2821$ (Python). Mathlib has `Nat.isCarmichael_561` and `Nat.isCarmichael_1105`, and `Nat.IsCarmichael.three_le_card_primeFactors` (a Carmichael number has at least three prime factors).

A Carmichael number defeats every Fermat test with a base coprime to $n$. This is why the stronger test of Theorem C4.4.5.4.11 is used.

**Theorem C4.4.5.4.11 (the strong probable prime test, TAOCP Algorithm 4.5.4P and Exercise 4.5.4-22).** Let $n$ be odd, $n-1=2^kq$ with $q$ odd, and $x$ an integer. Say that $n$ *passes the test with base $x$* if $x^q\equiv1\pmod n$ or $x^{2^jq}\equiv-1\pmod n$ for some $0\le j<k$. Every odd prime $n$ passes the test for every $x$ with $n\nmid x$. If $n$ is an odd composite, then the number of $x$ with $1\le x<n$ for which $n$ passes is less than $n/4$.

Node: 4.5.4-thm-strong-test · Lean: not yet stated

*Proof of the first claim.* Let $y_j=x^{2^jq}\bmod n$ for $0\le j\le k$. By Fermat's theorem $y_k=x^{n-1}\equiv1$. Let $j$ be the least index with $y_j\equiv1$. If $j=0$, then $x^q\equiv1$ and $n$ passes. If $j\ge1$, then $y_{j-1}^2\equiv1$ and $y_{j-1}\not\equiv1$. In the field $\mathbb Z/n$ the equation $u^2=1$ has only the roots $\pm1$, so $y_{j-1}\equiv-1$ with $j-1<k$, and $n$ passes. $\square$

The bound $1/4$ for composites is quoted (Exercise 4.5.4-22 asks for the proof of it). A Python count over all odd composites $n<3000$ and all bases $1\le x<n$ shows that the largest fraction of bases for which $n$ passes is $450/1891=0.2380$ at $n=1891=31\cdot61$, below $1/4$. So $25$ random bases leave an error below $(1/4)^{25}=8.9\cdot10^{-16}$ for any odd composite.

**Theorem C4.4.5.4.12 (primality in polynomial time, AKS, TAOCP 4.5.4 Theorem A).** Let $n>1$ and $r$ be integers with $\gcd(n,r)=1$, and suppose that $n$ has order greater than $(\lg n)^2$ modulo $r$. Then $n$ is prime exactly when $(z+a)^n\equiv z^n+a$ in the ring $(\mathbb Z/n)[z]/(z^r-1)$ for every integer $a$ in the range $0\le a\le\sqrt r\,\lg n$.

Node: Theorem 4.5.4A · Lean: not yet stated

The theorem is quoted without proof (Agrawal, Kayal and Saxena, 2002). Two small cases show how the condition works.

*Example 1.* Take $n=31$. Then $\lg^2 31=24.54$. For $r=29$ the order of $31\equiv2$ modulo $29$ is $28>24.54$. The bound for $a$ is $\sqrt{29}\cdot\lg31=26.7$, so $a\le26$. A Python check of the congruence for all $0\le a\le26$ shows that it holds, as the theorem says for a prime.

*Example 2.* Take $n=33$ and $r=43$. The order of $33$ modulo $43$ is $42>\lg^233=25.45$. The congruence fails at $a=1$: the coefficient of $z^3$ in $(z+1)^{33}$ is $\binom{33}3=5456\equiv11\pmod{33}$, and $11\ne0$. So $33$ is composite, which agrees with $33=3\cdot11$. Note $5456=165\cdot33+11$.

**Lemma C4.4.5.4.13 (congruent squares split $N$, TAOCP Eq. 4.5.4-(18)).** Let $N>1$ be an integer and let $x,y$ be integers with $x^2\equiv y^2\pmod N$ and $x\not\equiv\pm y\pmod N$. Then $\gcd(x-y,N)$ is a proper divisor of $N$, that is, $1<\gcd(x-y,N)<N$, and so is $\gcd(x+y,N)$.

Node: 4.5.4-(18) · Lean: not yet stated

*Proof.* Let $g=\gcd(x-y,N)$. If $g=N$, then $x\equiv y$, which is excluded. If $g=1$, then $x-y$ is invertible modulo $N$ and $N\mid(x-y)(x+y)$ gives $N\mid x+y$, so $x\equiv-y$, excluded. So $1<g<N$. The same argument with $x+y$ in place of $x-y$ shows $1<\gcd(x+y,N)<N$. $\square$

*Example.* $N=77$, $x=10$, $y=32$: $10^2=100\equiv23$ and $32^2=1024=13\cdot77+23$, so $x^2\equiv y^2$. Also $10\not\equiv\pm32$. Then $\gcd(10-32,77)=\gcd(22,77)=11$ and $\gcd(42,77)=7$.

*Example.* The condition $x\not\equiv\pm y$ cannot be dropped. With $N=15$, $x=14$, $y=1$ we have $x^2\equiv y^2$ and $x\equiv-y$, and $\gcd(13,15)=1$, $\gcd(15,15)=15$ are both trivial. With $x=4$, $y=1$ we have $16\equiv1$, $4\not\equiv\pm1$, and $\gcd(3,15)=3$, $\gcd(5,15)=5$ split $15$.

**Lemma C4.4.5.4.14 (combining relations, TAOCP Eqs. 4.5.4-(19) to (21)).** Let $p_1,\dots,p_m$ be primes and put $p_0=-1$. Suppose that integers $X_1,\dots,X_s$ and exponent vectors $e_i=(e_{i0},\dots,e_{im})$ with $X_i^2\equiv\prod_jp_j^{e_{ij}}\pmod N$ are given. If a nonempty set $T$ of the relations has $\sum_{i\in T}e_{ij}$ even for every $j$, then with $x=\prod_{i\in T}X_i$ and $y=\prod_jp_j^{(\sum_{i\in T}e_{ij})/2}$ we have $x^2\equiv y^2\pmod N$. Such a set $T$ exists if $s>m+1$, and it is found by Gaussian elimination of the $s$ vectors $e_i\bmod2$ over the field with two elements.

Node: 4.5.4-(19) · Lean: not yet stated

*Proof.* $x^2=\prod_{i\in T}X_i^2\equiv\prod_{i\in T}\prod_jp_j^{e_{ij}}=\prod_jp_j^{\sum_Te_{ij}}=y^2$. The vectors $e_i\bmod2$ lie in a space of dimension $m+1$ over $\mathbb F_2$. If $s>m+1$, they are linearly dependent, and a dependence is a nonempty $T$ with an even sum. $\square$

The pair $(x,y)$ then splits $N$ by Lemma C4.4.5.4.13 unless $x\equiv\pm y$. For a product of two odd primes the congruence $x^2\equiv y^2$ has four solutions $y$ for a given $x$ (when $\gcd(x,N)=1$), and two of them are $\pm x$. So if the relations are independent random draws, each dependence splits $N$ with probability $1/2$.

**Theorem C4.4.5.4.15 (heuristic cost of the continued fraction method, TAOCP Eq. 4.5.4-(22)).** Let $N$ be the number to factor. The continued fraction method with the factor base of the $m$ smallest suitable primes, and $m$ chosen to balance the sieve against the elimination, finds a factor of $N$ in $\exp\bigl(\sqrt{2\ln N\ln\ln N}\,(1+o(1))\bigr)$ steps. This is a heuristic, not a theorem.

Node: 4.5.4-(22) · Lean: not yet stated

The statement is quoted from the book and is a heuristic estimate: the proof would need that the numbers $d_n<2\sqrt N$ behave like random integers of that size, and no proof is known. For $N=10^{30}$ the exponent is $\sqrt{2\cdot69.08\cdot4.235}=24.2$, which is a number of steps of order $10^{10.5}$. Trial division needs about $\sqrt N=10^{15}$ divisions.

**Theorem C4.4.5.4.16 (Dixon's random squares, TAOCP Theorem 4.5.4D).** Let $c>\sqrt8$ be a constant and $\epsilon(N)=c\sqrt{\ln\ln N/\ln N}$. Some algorithm runs in time $O(N^{\epsilon(N)})$ and finds a proper factor of $N$ with probability $1-O(1/N)$ for every $N$ with at least two distinct prime factors. The algorithm draws $X$ at random in $0\le X<N$, keeps the values for which $X^2\bmod N$ has all its prime factors in a factor base of the primes $\le y$ with $\ln y\approx\sqrt{\tfrac12\ln N\ln\ln N}$, and combines them by Lemma C4.4.5.4.14. Its time is $\exp\bigl(\sqrt{8\ln N\ln\ln N}\,(1+o(1))\bigr)$.

Node: Theorem 4.5.4D · Lean: not yet stated

The theorem is quoted without proof. Lemma C4.4.5.4.14 shows how the relations are used, and Algorithm 4.5.4-alg-dixon below runs one case by hand.

**Definition C4.4.5.4.17 (the cube scheme of public-key encoding, TAOCP 4.5.4 after Eq. (25)).** Let $N=pq$ with $p,q$ distinct primes such that $\gcd(3,(p-1)(q-1))=1$. A message $x$ with $0\le x<N$ is encoded as $y=x^3\bmod N$. The secret key is an integer $d$ with $3d\equiv1\pmod{\lambda}$, where $\lambda$ is a multiple of $\operatorname{lcm}(p-1,q-1)$, for instance $\lambda=(p-1)(q-1)$. The decoding is $x=y^d\bmod N$.

Node: 4.5.4-def-cube-scheme · Lean: not yet stated

*Example.* $p=11$, $q=17$, $N=187$, $(p-1)(q-1)=160$. We have $\gcd(3,160)=1$ and $3\cdot107=321=2\cdot160+1$, so $d=107$. For the message $x=42$ the code is $42^3=74088=396\cdot187+36$, so $y=36$. The decoding is $36^{107}\bmod187=42$. With $\lambda=\operatorname{lcm}(10,16)=80$ the inverse of $3$ modulo $80$ is $27$ (since $3\cdot27=81$) and $36^{27}\bmod187=42$ also. A small message such as $x=5$ has $x^3=125<N$ and the cube root of $125$ is found without the key. This is why short messages are padded.

**Theorem C4.4.5.4.18 (the cube scheme works, TAOCP 4.5.4 after Eq. (25)).** In the setting of Definition C4.4.5.4.17, the map $x\mapsto x^3\bmod N$ is a bijection of $\{0,\dots,N-1\}$ and $(x^3)^d\equiv x\pmod N$ for every $x$.

Node: 4.5.4-thm-cube-scheme · Lean: `Nat.ModEq.pow_totient`, `Nat.pow_totient_mod_eq_one`, `Int.ModEq.pow_card_sub_one_eq_one` (Fermat and Euler only; the correctness of the scheme is not yet stated)

*Proof.* Write $3d=1+k\lambda$ with $k\ge0$. Take a prime $r\in\{p,q\}$. If $r\mid x$, both $x^{3d}$ and $x$ are $\equiv0\pmod r$. Otherwise $x^{r-1}\equiv1\pmod r$ by Fermat's theorem, and $r-1\mid\lambda$, so $x^{3d}=x\cdot(x^{\lambda})^k\equiv x\pmod r$. By the Chinese remainder theorem $x^{3d}\equiv x\pmod N$. This shows that $x\mapsto x^3$ has the left inverse $y\mapsto y^d$ on a finite set, so it is a bijection. $\square$

An enemy who knows $N$ and the code must find $d$, and this is as hard as factoring $N$ in the following sense: knowing $\lambda$ (or $(p-1)(q-1)$) with $N$ gives $p$ and $q$ as the roots of $t^2-(N+1-(p-1)(q-1))t+N$. For $N=187$ and $160$ the sum is $187+1-160=28=11+17$ and the product is $187$.

**Theorem C4.4.5.4.19 (Rabin's square-root scheme, TAOCP 4.5.4 after Eq. (25)).** Let $N=pq$ with $p\equiv q\equiv3\pmod4$ distinct primes. Let $f=(p^{q-1}-q^{p-1})\bmod N$. Then $f^2\equiv1\pmod N$ and $f\not\equiv\pm1$. If $y\equiv x^2\pmod N$ with $\gcd(x,N)=1$, then $y$ has exactly four square roots modulo $N$, namely $\pm x$ and $\pm fx$. Anyone who knows two roots $x,x'$ with $x'\not\equiv\pm x$ finds $p$ and $q$ by $\gcd(x-x',N)$.

Node: 4.5.4-thm-rabin · Lean: not yet stated

*Proof.* Modulo $p$, $q^{p-1}\equiv1$ and $p^{q-1}\equiv0$ (as $q-1\ge1$), so $f\equiv-1\pmod p$. Modulo $q$, $p^{q-1}\equiv1$ and $q^{p-1}\equiv0$, so $f\equiv1\pmod q$. Hence $f^2\equiv1$ modulo both primes, thus modulo $N$, and $f\not\equiv\pm1$ since its residues modulo $p$ and $q$ differ. For roots: modulo a prime $r$ a nonzero square has exactly the two roots $\pm x$ in the field $\mathbb Z/r$. By the Chinese remainder theorem the four sign choices modulo $p$ and $q$ give four roots. The root with signs $(+,+)$ is $x$ and the signs $(-,+)$ give $fx$, because $f\equiv-1\pmod p$ and $f\equiv1\pmod q$. The other two are the negatives. The last claim is Lemma C4.4.5.4.13. $\square$

*Example.* $N=77=7\cdot11$. $p^{q-1}=7^{10}$ and $q^{p-1}=11^6$, and $f=(7^{10}-11^6)\bmod77=34$. Check: $34^2=1156=15\cdot77+1$. Take $x=10$, so $y=100\bmod77=23$. The four roots of $23$ are $10$, $f\cdot10=340\bmod77=32$, $-10\equiv67$ and $-32\equiv45$. Indeed $32^2=1024\equiv23$ and $45^2=2025=26\cdot77+23$. Then $\gcd(10-32,77)=11$ and $\gcd(10+32,77)=7$.

**Definition C4.4.5.4.20 (Mersenne numbers and the Lucas-Lehmer sequence, TAOCP Eqs. 4.5.4-(27), (31) and (38)).** The *Mersenne number* is $M_q=2^q-1$ for an integer $q\ge2$. If $M_q$ is prime, then $q$ is prime. Put $\omega=2+\sqrt3$, $V_n=\omega^n+\omega^{-n}$ for $n\ge0$, and $L_0=4$, $L_{k+1}=(L_k^2-2)\bmod M_q$.

Node: 4.5.4-(27) · Lean: `mersenne`, `Nat.Prime.of_mersenne`, `LucasLehmerTest`

The sequence $V_n$ satisfies $V_0=2$, $V_1=\omega+\omega^{-1}=(2+\sqrt3)+(2-\sqrt3)=4$, and $V_{2m}=\omega^{2m}+\omega^{-2m}=V_m^2-2$ because $\omega\omega^{-1}=1$. So $V_{2^k}=L_k$ before reduction, and $L_k\equiv V_{2^k}\pmod{M_q}$. Since $V_n=U_{n+1}-U_{n-1}$ for the Lucas numbers $U$ with $U_{n+1}=4U_n-U_{n-1}$, every $V_n$ is an integer (Python confirms the recurrence for $n\le40$). The test uses the number $L_{q-2}\bmod M_q$.

*Example.* For $q=5$, $M_5=31$: $L_0=4$, $L_1=14$, $L_2=194\bmod31=8$, $L_3=62\bmod31=0$. So the list is $[4,14,8,0]$.

**Theorem C4.4.5.4.21 (the Lucas-Lehmer test, TAOCP Theorem L).** For an odd prime $q$ put $M=2^q-1$. Then $M$ is prime if and only if $L_{q-2}\equiv0\pmod M$.

Node: Theorem 4.5.4L · Lean: `lucas_lehmer_sufficiency`, `lucas_lehmer_necessity`

*Proof of sufficiency.* Let $L_{q-2}\equiv0$, that is $V_{2^{q-2}}\equiv0\pmod M$. Suppose that $M$ is composite and let $p$ be its least prime factor, so $p^2\le M$, and in fact $p^2<M$ since $M$ is not a square ($M\equiv3\pmod4$). Let $R=(\mathbb Z/p)[\sqrt3]=\mathbb Z/p[t]/(t^2-3)$, a ring with $p^2$ elements, and let $R^\times$ be its group of units, with at most $p^2-1$ elements. The element $\omega=2+\sqrt3$ is a unit of $R$ ($\omega\cdot(2-\sqrt3)=1$). From $\omega^{2^{q-2}}+\omega^{-2^{q-2}}\equiv0$ it follows that $\omega^{2^{q-1}}=-1$ and $\omega^{2^q}=1$ in $R$. Since $-1\ne1$ in $R$ ($p$ is odd; $p\ne2$ because $M$ is odd), the order of $\omega$ is exactly $2^q$. The order divides $|R^\times|\le p^2-1$. So $2^q\le p^2-1<M<2^q$, a contradiction. So $M$ is prime.

*Proof of necessity.* Let $M$ be prime. Since $q\ge3$, $M=2^q-1\equiv7\pmod8$ and $2^q\equiv2\pmod3$ (as $q$ is odd), so $M\equiv1\pmod3$. By Euler's criterion $2^{(M-1)/2}\equiv1\pmod M$, since $2$ is a square modulo $M\equiv7\pmod8$. By quadratic reciprocity, with $M\equiv3\pmod4$ and $3\equiv3\pmod4$, we get $\bigl(\frac3M\bigr)=-\bigl(\frac M3\bigr)=-\bigl(\frac13\bigr)=-1$. So $3$ is a non-residue modulo $M$, $F=\mathbb Z/M[\sqrt3]$ is a field with $M^2$ elements, and the Frobenius map $u\mapsto u^M$ fixes $\mathbb Z/M$ and sends $\sqrt3$ to $\sqrt3\cdot3^{(M-1)/2}=-\sqrt3$. So $(1+\sqrt3)^M=1-\sqrt3$. Now $(1+\sqrt3)^{M+1}=(1-\sqrt3)(1+\sqrt3)=1-3=-2$. Also $(1+\sqrt3)^2=4+2\sqrt3=2\omega$, so $(1+\sqrt3)^{M+1}=(2\omega)^{(M+1)/2}=2^{(M+1)/2}\omega^{(M+1)/2}$, and $2^{(M+1)/2}\equiv2$ by the criterion above. So $2\omega^{(M+1)/2}=-2$ and $\omega^{(M+1)/2}=-1$. With $(M+1)/2=2^{q-1}$ this gives $\omega^{2^{q-1}}=-1$, so $\omega^{2^{q-2}}$ squares to $-1$, i.e. $\omega^{2^{q-2}}+\omega^{-2^{q-2}}=\omega^{-2^{q-2}}(\omega^{2^{q-1}}+1)=0$. So $V_{2^{q-2}}\equiv0$ and $L_{q-2}\equiv0\pmod M$. $\square$

### Algorithms and programs

**Algorithm C4.4.5.4.22 (trial division by a wheel, TAOCP 4.5.4 first method).** Input: an integer $N\ge2$. Output: the prime factors of $N$ with multiplicity.

Node: Algorithm 4.5.4A · Lean: not yet stated

*The idea.* Divide by the candidates $d=2,3,5,7,11,13,\dots$ in increasing order. A candidate need not be prime. It must include every prime. The wheel $2,3,5$ followed by $7,11,13,17,19,23,25,29,31,35,\dots$ (steps $+2,+4,+2,+4,\dots$ after $5$) holds all primes and skips the multiples of $2$ and $3$. When a division leaves a quotient not larger than $d$, the rest is prime by Lemma C4.4.5.4.2.

*The steps.*

```text
n <- N;  d <- first wheel term (2)
loop:
    (q, r) <- divmod(n, d)
    if r = 0:  output d;  n <- q;  continue        # same d again
    if q > d:  d <- next wheel term;  continue
    break
if n > 1:  output n                                   # n is prime
```

*Invariant.* At the top of the loop $n$ has no prime factor smaller than $d$, and $N$ equals $n$ times the product of the printed factors. The test $q>d$ is the stopping rule of Lemma C4.4.5.4.2.

*A worked run.* $N=3036$. The rows are the values at each division.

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

The output is $2,2,3,11$ and then $n=23$ is prime, so $3036=2^2\cdot3\cdot11\cdot23$ after $9$ divisions. For the prime $N=3037$ the run takes $20$ divisions and stops at $d=55$ with $q=55$. For $N=5183=71\cdot73$ it takes $26$ divisions.

*Cost.* The number of divisions is at most the number of wheel terms up to $\sqrt{n}$ plus the number $t$ of prime factors, so it is $O(\sqrt N)$ and about $\sqrt N/3$ for a prime. A table of the primes replaces the wheel and cuts the count to $\pi(\sqrt N)$ (Theorem C4.4.5.4.3).

**Algorithm C4.4.5.4.23 (Pollard's rho method, TAOCP Eqs. 4.5.4-(10) and (11)).** Input: an odd composite integer $N$ and a start value $x_0$. Output: a proper divisor of $N$, or failure.

Node: Algorithm 4.5.4B · Lean: not yet stated

*The idea.* Take the sequence $x_{i+1}=(x_i^2+1)\bmod N$. If $p\mid N$ is a prime, the sequence modulo $p$ is eventually periodic with a short period, about $\sqrt p$ steps, long before the sequence modulo $N$ repeats. At the first index $m$ with $x_m\equiv x_s\pmod p$ we have $p\mid\gcd(x_m-x_s,N)$. The value $x_s$ is a stored checkpoint that moves to $x_m$ each time $m$ reaches a power of two, as in Lemma C4.4.5.4.6.

*The steps.*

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

*Invariant.* If $m$ counts the passes, then at the test of pass $m$ the stored value is $s=x_{\ell(m)-1}$, where $\ell(m)$ is the largest power of $2$ with $\ell(m)\le m$. Indeed $s$ moves to $x_m$ when $m=2^e-1$, so it is $x_{2^e-1}$ for $2^e\le m<2^{e+1}$.

*A worked run.* $N=2021$, $x_0=2$, $x\mapsto x^2+1$.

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

At $m=8$: $910-1555=-645=-3\cdot5\cdot43$, so $\gcd(645,2021)=43$, and $2021=43\cdot47$. Modulo $43$ the sequence is $2,5,26,32,36,7,7,\dots$, with preperiod $\mu=5$ and period $\lambda=1$. So $M=\max(\mu+1,\lambda)=6$, $2^e=8$ and Lemma C4.4.5.4.6 gives $m=2^e-1+\lambda=8$, the index found. Modulo $47$ the sequence has $\mu=8$ and $\lambda=4$, and the same lemma would need $m=19$, so the factor $43$ comes first.

*Cost.* One multiplication, one reduction and one gcd per pass. By Lemma C4.4.5.4.6 the number of passes for a prime factor $p$ is below $3M$, and $M$ is of order $\sqrt p$ for a random map. The method finds a factor $p\le\sqrt N$ in $O(\sqrt p)$ passes, so about $N^{1/4}$ for $N=pq$ with $p\approx q$. The result $g=N$ is possible when all prime factors collide at the same pass. Then the run restarts with a different $x_0$ or another polynomial.

**Algorithm C4.4.5.4.24 (Fermat's method with additions only, TAOCP Eqs. 4.5.4-(12) and (13)).** Input: an odd integer $N>1$ that is not a perfect square. Output: factors $u\ge v$ with $uv=N$.

Node: Algorithm 4.5.4C · Lean: not yet stated

*The idea.* Search for $x,y$ with $x^2-y^2=N$ (Theorem C4.4.5.4.7) without a multiplication or a square root. Keep $a=2x+1$, $b=2y+1$ and $r=x^2-y^2-N$. A step $x\to x+1$ adds $a$ to $r$ and then $2$ to $a$. A step $y\to y+1$ subtracts $b$ from $r$ and adds $2$ to $b$. When $r$ is positive, $y$ is too small.

*The steps.*

```text
x <- floor(sqrt(N));  a <- 2*x + 1;  b <- 1;  r <- x*x - N
loop:
    if r = 0:  return u = (a + b - 2)/2,  v = (a - b)/2
    r <- r + a;  a <- a + 2          # x <- x + 1
    while r > 0:  r <- r - b;  b <- b + 2    # raise y until r <= 0
```

At $r=0$, $x=(a-1)/2$ and $y=(b-1)/2$, so $u=x+y=(a+b-2)/2$ and $v=x-y=(a-b)/2$.

*Invariant.* $r=x^2-y^2-N$ with $a=2x+1$ and $b=2y+1$ at every test. After the inner loop $r\le0$, and $y$ is the least value with $y^2\ge x^2-N$.

*A worked run.* $N=3589$, $\lfloor\sqrt N\rfloor=59$.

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

At $x=67$, $y=30$: $67^2-30^2=4489-900=3589$. So $u=97$, $v=37$ and $3589=37\cdot97$.

*Cost.* The loops run $x$ from $\lfloor\sqrt N\rfloor$ to $(u+v)/2$ and $y$ up to $(u-v)/2$, so the number of additions is $O(u+v)$. For $N=3589$ it is $8$ steps of $x$ and $30$ steps of $y$. A prime $N$ needs about $N/2$ steps.

**Algorithm C4.4.5.4.25 (Fermat's method with a sieve, TAOCP 4.5.4 Eq. (14) and after).** Input: an odd integer $N>1$ that is not a perfect square, and pairwise coprime moduli $m_1,\dots,m_r$. Output: $x$ and $y$ with $x^2-y^2=N$, found at the first $x\ge\lceil\sqrt N\rceil$ that works.

Node: Algorithm 4.5.4D · Lean: not yet stated

*The idea.* For each modulus $m_i$, list the set $S_{m_i}$ of Lemma C4.4.5.4.8. Only the $x$ with $x\bmod m_i\in S_{m_i}$ for all $i$ need a square-root test.

*The steps.*

```text
for each m_i:  S_i <- { c in 0..m_i-1 : (c*c - N) mod m_i is a square mod m_i }
x <- ceil(sqrt(N))
loop:
    if x mod m_i in S_i for every i:
        t <- x*x - N
        if t is a perfect square y*y:  return (x, y)
    x <- x + 1
```

*Invariant.* No $x'$ with $\lceil\sqrt N\rceil\le x'<x$ has $x'^2-N$ a perfect square. The sieve only skips $x'$ that Lemma C4.4.5.4.8 excludes.

*A worked run.* $N=3589$, moduli $3,5,7,8,11$, sets as listed after Lemma C4.4.5.4.8. The first candidate is $x=60$. For $x=60,\dots,67$ the residues are as follows. A $1$ means that $x\bmod m\in S_m$.

| $x$ | 60 | 61 | 62 | 63 | 64 | 65 | 66 | 67 |
|---|---|---|---|---|---|---|---|---|
| mod 3 | 0 | 1 | 2 | 0 | 1 | 2 | 0 | 1 |
| in $S_3$ | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| in $S_5$ | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| in $S_7$ | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| in $S_8$ | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| in $S_{11}$ | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| all | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

Only $x=67$ survives and $67^2-3589=4489-3589=900=30^2$. So $3589=(67-30)(67+30)=37\cdot97$. The sieve replaced $8$ square-root tests by one.

*Cost.* The density of survivors is $\prod|S_{m_i}|/m_i=18/385\approx0.047$ for these moduli, so about $1$ value in $21$ needs the test.

**Program C4.4.5.4.26 (a bit-parallel pass of the sieve, own design).** Input: the tables of Algorithm C4.4.5.4.25 and the word length $w$ (bits per word). Output: a word whose bit $i$ is $1$ exactly when $x_0+i$ passes every modulus.

Node: 4.5.4-prog-sieve-pass · Lean: not yet stated

*The idea.* For each modulus $m$ keep a table $W_m[0..m-1]$ of words. Bit $i$ of $W_m[c]$ is $1$ if $(c+i)\bmod m\in S_m$. A block of $w$ values starting at $x_0$ uses the word $W_m[x_0\bmod m]$. Moving to the next block adds $w$ to $x_0$, so each modulus keeps a pointer $c_m=x_0\bmod m$ and updates it by $c_m\leftarrow(c_m+w)\bmod m$.

*The steps.*

```text
for each block start x0:
    word <- all ones
    for each modulus m:
        word <- word AND W_m[c_m]
        c_m  <- c_m + (w mod m);  if c_m >= m: c_m <- c_m - m
    for each set bit i of word:  test x0 + i by the square-root test
    x0 <- x0 + w
```

*A worked run.* Take $w=8$ and $x_0=60$, with bit $0$ written on the left. The words are the rows $W_m[x_0\bmod m]$: for $m=3$ it is $01101101$, for $m=5$ it is $10110101$, for $m=7$ it is $10010011$, for $m=8$ it is $01010101$ and for $m=11$ it is $11001101$. The AND is $00000001$. Only bit $7$ is set, so only $x=67$ is tested. This agrees with the table of Algorithm C4.4.5.4.25.

*Cost.* Per modulus the pass does one load, one AND, one addition and one conditional subtraction (counted as two operations), so $5r$ word operations for $r$ moduli, plus about $2$ for the loop and the zero test. This is $5r+2$ operations for $w$ values. This count is the writer's own, for a simple machine, and the tables take $\sum m_i$ words.

**Algorithm C4.4.5.4.27 (a primality certificate by Lucas's converse, TAOCP 4.5.4, Primality testing).** Input: a prime $n$ and the prime factorization of $n-1$. Output: a certificate that can be checked with $O(\log n)$ modular multiplications per prime factor, recursively.

Node: 4.5.4-alg-lucas-proof · Lean: `lucas_primality`, `reverse_lucas_primality`

*The idea.* The certificate for $n$ is a base $x$, the primes $p_1,\dots,p_t$ of $n-1$, and a certificate for each $p_i$ (none for $p=2$). Theorem C4.4.5.4.9 says that if $x$ passes the order test, then $n$ is prime.

*The steps.*

```text
certify(n):
    if n = 2:  return trivial
    factor n - 1 into primes p_1, ..., p_t
    find x with  x^(n-1) = 1 (mod n)  and  x^((n-1)/p_i) != 1 (mod n)  for all i
    return (n, x, [certify(p_i) for each distinct p_i])
```

*Invariant.* Every node of the certificate tree is an odd prime or $2$, and the check at a node needs only the checks of its children.

*A worked run.* $n=463$ and $n-1=462=2\cdot3\cdot7\cdot11$. Take $x=3$. Then $3^{462}\equiv1$, $3^{231}\equiv462\ne1$, $3^{154}\equiv21\ne1$, $3^{66}\equiv412\ne1$ and $3^{42}\equiv158\ne1$ modulo $463$. So $463$ is prime if $3,7,11$ are prime (and $2$). The base $x=2$ fails: $2^{231}\equiv1\pmod{463}$, so its order divides $231$ and the test at $p=2$ fails. For the children: $n=7$, $x=3$, $6=2\cdot3$: $3^6\equiv1$, $3^3\equiv6\ne1$, $3^2\equiv2\ne1$ modulo $7$. $n=11$, $x=2$, $10=2\cdot5$: $2^{10}\equiv1$, $2^5\equiv10$, $2^2=4$ modulo $11$, and for $5$: $4=2^2$ with $x=2$, $2^4\equiv1$, $2^2\equiv4\ne1$ modulo $5$. For $n=3$: $x=2$, $2^2\equiv1$ and $2^1\ne1$. The tree has the nodes $463,7,11,5,3$ besides $2$. The number of primitive roots modulo $463$ is $\varphi(462)=120$.

*Cost.* A node with $t$ distinct prime factors in $n-1$ takes $t+1$ modular exponentiations of $O(\log n)$ multiplications. The tree has size $O(\log n)$ nodes (Exercise 4.5.4-17).

**Algorithm C4.4.5.4.28 (the strong probable prime test, TAOCP Algorithm 4.5.4P).** Input: an odd integer $n>2$ and a base $x$ with $1<x<n-1$. Output: "composite" or "probably prime".

Node: Algorithm 4.5.4P · Lean: `Nat.ProbablePrime` (the Fermat test only; the strong test is not yet stated)

*The idea.* Write $n-1=2^kq$ with $q$ odd. Square $x^q$ up to $k-1$ times. A prime passes by Theorem C4.4.5.4.11. A composite fails with probability more than $3/4$ for a random base.

*The steps.*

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

*Invariant.* At the top of the loop $y=x^{2^jq}\bmod n$ with $0\le j<k$ and $y\ne1$. A value $y=1$ after a squaring, with the previous $y\ne\pm1$, means that $n$ has a square root of $1$ other than $\pm1$, and then $n$ is not prime.

*A worked run.* $n=561$, $x=2$: $k=4$, $q=35$. The values of $y$ are $263,166,67,1$. The last square gives $y=1$ while $67\ne-1$. So $561$ is composite, although it is a Carmichael number and passes every Fermat test with a base coprime to it. Next $n=2047=23\cdot89$ and $x=2$: $2046=2\cdot1023$, so $k=1$, $q=1023$ and $2^{1023}\equiv1$, so the test says "probably prime". Here $2$ is a strong liar. For $n=97$: $96=2^5\cdot3$. Base $2$ gives $y=8,64,22,96$ and stops at $96=n-1$. Base $5$ gives $28,8,64,22,96$ and also stops. The Fermat number $F_5=2^{32}+1$ shows a weak base: $2^{F_5-1}\equiv1$, but $5^{F_5-1}\bmod F_5=2179108346\ne1$, so $F_5$ is composite ($F_5=641\cdot6700417$).

*Cost.* One modular exponentiation of about $\lg n$ squarings, and at most $k$ further squarings. For $25$ random bases the error is below $(1/4)^{25}\approx8.9\cdot10^{-16}$.

**Algorithm C4.4.5.4.29 (relations from the continued fraction of $\sqrt N$, TAOCP Eqs. 4.5.4-(19) to (22)).** Input: an integer $N$ that is not a square and a factor base $\{-1,p_1,\dots,p_m\}$. Output: congruences $P^2\equiv\pm\prod p_j^{e_j}\pmod N$.

Node: Algorithm 4.5.4E · Lean: not yet stated

*The idea.* Let $a_0=\lfloor\sqrt N\rfloor$. The continued fraction of $\sqrt N$ gives numbers $P_{n-1}$ with $P_{n-1}^2\equiv(-1)^nd_n\pmod N$ and $0<d_n<2\sqrt N$ (Exercise 4.5.3-12(c)). Small values $d_n$ are likely to factor over a small base. The identity is $P_{n-1}^2-NQ_{n-1}^2=(-1)^nd_n$, so a prime $p\nmid N$ that divides $d_n$ must have $N$ as a square modulo $p$ (Exercise 4.5.4-14), and such primes only enter the base.

*The steps.*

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

*Invariant.* After the update at index $n$, $m=m_n$, $d=d_n$, $a=a_n$ and $P\equiv P_{n-1}$, with $P_{n-1}^2\equiv(-1)^nd_n\pmod N$.

*A worked run.* $N=6499=67\cdot97$, $a_0=80$, base $\{-1,2,3,5\}$.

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

Check: $161^2=25921=4\cdot6499-75$, so $161^2\equiv-75$. The relations $n=3$ and $n=7$ have the exponent vectors $(1,0,1,2)$ and $(1,0,3,0)$ on $(-1,2,3,5)$. Their sum $(2,0,4,2)$ is even. So $x=161\cdot1048\bmod6499=6253$ and $y=(-1)^{1}3^{2}5=-45\equiv\pm45$, and $6253^2\equiv45^2\pmod N$. Then $\gcd(6253-45,6499)=97$ and $\gcd(6253+45,6499)=67$, so $6499=67\cdot97$. The prime $7$ cannot divide any $d_n$, because $N\equiv3\pmod7$ is not a square modulo $7$ ($N^3\equiv6\equiv-1\pmod7$).

*Cost.* One step of the recurrence is $O(1)$ arithmetic operations on numbers of the size of $N$. The numbers $d_n$ stay below $2\sqrt N$, which is the reason for the method. The heuristic count of steps is Theorem C4.4.5.4.15.

**Algorithm C4.4.5.4.30 (Dixon's random squares).** Input: an odd composite $N$ that is not a prime power, and the base of the primes $p_1,\dots,p_m$. Output: a proper factor of $N$, or failure.

Node: 4.5.4-alg-dixon · Lean: not yet stated

*The idea.* Take random $X$, compute $V=X^2\bmod N$ and keep the $X$ for which $V$ is smooth over the base. With more than $m$ relations (the base has no $-1$ here) a dependence gives $x^2\equiv y^2$ (Lemma C4.4.5.4.14).

*The steps.*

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

*Invariant.* Each stored $(X,e)$ has $X^2\equiv\prod p_j^{e_j}\pmod N$.

*A worked run.* $N=2021=43\cdot47$ with the base $\{2,3,5,7\}$. The draws are

| $X$ | $V=X^2\bmod2021$ | smooth? |
|---|---|---|
| 60 | 1579 | no |
| 103 | 504 | $2^3\cdot3^2\cdot7$ |
| 91 | 197 | no |
| 128 | 216 | $2^3\cdot3^3$ |
| 77 | 1887 | no ($3\cdot629$) |
| 156 | 84 | $2^2\cdot3\cdot7$ |

The three vectors modulo $2$ are $504\mapsto(1,0,0,1)$, $216\mapsto(1,1,0,0)$ and $84\mapsto(0,1,0,1)$, and their sum is even. The sum of the exponents is $[8,6,0,2]$. So $x=103\cdot128\cdot156\bmod2021=1347$ and $y=2^4\cdot3^3\cdot7=3024\equiv1003$. Then $\gcd(1347-1003,2021)=43$ and $\gcd(1347+1003,2021)=47$.

*Cost.* The expected number of draws is $m$ times the inverse of the probability of a smooth $V$, and the elimination takes $O(m^3)$ bit operations. The balance is Theorem C4.4.5.4.16.

**Algorithm C4.4.5.4.31 (the Lucas-Lehmer test, TAOCP Theorem L).** Input: an odd prime $q$. Output: whether $2^q-1$ is prime.

Node: 4.5.4-alg-lucas-lehmer · Lean: `LucasLehmerTest`, `lucasLehmerResidue`, `lucas_lehmer_sufficiency`, `lucas_lehmer_necessity`

*The idea.* Square and subtract $2$, $q-2$ times, working modulo $M=2^q-1$. Theorem C4.4.5.4.21 says that $M$ is prime exactly when the result is $0$.

*The steps.*

```text
M <- 2^q - 1;  L <- 4
repeat q - 2 times:  L <- (L*L - 2) mod M
return (L = 0)
```

*Invariant.* After $k$ rounds, $L\equiv V_{2^k}\pmod M$.

*A worked run.* The lists $[L_0,\dots,L_{q-2}]$ are as follows.

| $q$ | $M$ | $L_0,\dots,L_{q-2}$ | result |
|---|---|---|---|
| 3 | 7 | 4, 0 | prime |
| 5 | 31 | 4, 14, 8, 0 | prime |
| 7 | 127 | 4, 14, 67, 42, 111, 0 | prime |
| 11 | 2047 | 4, 14, 194, 788, 701, 119, 1877, 240, 282, 1736 | composite |

For $q=11$ the last value is $1736\ne0$, and $2047=23\cdot89$. By the test the Mersenne exponents below $300$ are $2,3,5,7,13,17,19,31,61,89,107,127$ (the case $q=2$, $M=3$, is separate). The primes $q=67$ and $q=257$, which are not exponents, give composite $M$.

*Cost.* $q-2$ squarings of $q$-bit numbers, and the reduction modulo $2^q-1$ is done with shifts and one addition because $2^q\equiv1$. This is far cheaper than a general modular reduction.

**Example C4.4.5.4.32 (a hand run of the methods on one number, TAOCP 4.5.4).** The number $2^{34}+1$ is $4x^4+1$ with $x=2^8$. Euler's identity $4x^4+1=(2x^2+2x+1)(2x^2-2x+1)$ gives $2^{34}+1=(2^{17}+2^9+1)(2^{17}-2^9+1)=131585\cdot130561$.

Node: 4.5.4-ex-hand-run · Lean: not yet stated

Algorithm C4.4.5.4.22 splits each factor. For $131585$: the first division by $2,3$ fails and $d=5$ gives $131585=5\cdot26317$. For $130561$ the first factor is found at $d=137$ and the cofactor is $953$. So $2^{34}+1=5\cdot137\cdot953\cdot26317$ (Python confirms the product, and that $26317$, $137$, $953$, $5$ are prime). The identity is of the form of Theorem C4.4.5.4.7 with the difference of squares $(2x^2+1)^2-(2x)^2$.

### The exercises

The table lists the 47 exercises of Section 4.5.4. The ratings and markers come from the printed volume and agree with the map. The kinds are those of the X2 solutions where one is written, and the classification of the writer otherwise. The Solution column links the solution in X2 where it is written.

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

Exercises 4.5.4-1 to 4.5.4-3 are on trial division. Exercises 4.5.4-4 and 4.5.4-21 analyse the number of steps of the rho method. Exercises 4.5.4-5 to 4.5.4-7 treat Fermat's method and its sieve, and Exercise 4.5.4-8 the sieve of Eratosthenes. Exercise 4.5.4-9 characterizes the Carmichael numbers through $\lambda(n)$. Exercises 4.5.4-10, 4.5.4-15, 4.5.4-17, 4.5.4-26 and 4.5.4-27 are on proofs of primality: Selfridge's test, the sequences of Lucas and Lehmer, the size of a certificate, Pocklington's test and numbers of the form $5\cdot2^n+1$. Exercises 4.5.4-11 to 4.5.4-14, 4.5.4-28 to 4.5.4-31, 4.5.4-36 and 4.5.4-37 are on the continued fraction method and Dixon's method. Exercise 4.5.4-16 is the open question on Mersenne primes, and Exercise 4.5.4-18 asks about the second largest prime factor. Exercises 4.5.4-19 and 4.5.4-20 treat the $p-1$ and $p+1$ methods of Pollard. Exercises 4.5.4-22 to 4.5.4-24 are on the error bound of the strong test, the Jacobi symbol and a test of Adleman, and Exercise 4.5.4-25 on Riemann's formula for $\pi(x)$. Exercises 4.5.4-32 to 4.5.4-35, 4.5.4-43 to 4.5.4-45 and 4.5.4-47 concern the schemes of RSA and Rabin and attacks on them, and Exercise 4.5.4-46 is Adleman's method for discrete logarithms. Exercises 4.5.4-38 and 4.5.4-39 are on useless primes and chains of primes. Exercise 4.5.4-40 is Shamir's fast factoring on a machine with unit-cost arithmetic, Exercise 4.5.4-41 the method of Lagarias, Miller and Odlyzko to compute $\pi(N^3)$ and Exercise 4.5.4-42 a method of Lenstra for divisors in a residue class.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section. Mathlib has the following, and each name was checked against the Mathlib source and compiled with `#check`. The factorization into primes is `Nat.primeFactorsList`, with `Nat.prod_primeFactorsList` (the product of the list is $n$ for $n\ne0$) and `Nat.primeFactorsList_unique` (a list of primes with product $n$ is a permutation of that list); this is Definition C4.4.5.4.1. The function $\pi(x)$ is `Nat.primeCounting`. The converse of Fermat's theorem is `lucas_primality`, its reverse is `reverse_lucas_primality`, and `lucas_primality_iff` states both (Theorem C4.4.5.4.9 and the remark after it). Carmichael numbers are `Nat.IsCarmichael`, with `Nat.isCarmichael_561`, `Nat.isCarmichael_1105` and `Nat.IsCarmichael.three_le_card_primeFactors`; the predicates `Nat.ProbablePrime` and `Nat.FermatPsp` describe the Fermat test. Fermat's and Euler's theorems are `Int.ModEq.pow_card_sub_one_eq_one`, `Nat.ModEq.pow_totient` and `Nat.pow_totient_mod_eq_one`, and quadratic reciprocity is `jacobiSym.quadratic_reciprocity` and `legendreSym.quadratic_reciprocity`. The Lucas-Lehmer test is in `Mathlib/NumberTheory/LucasLehmer.lean`: `mersenne`, `LucasLehmerTest`, `lucasLehmerResidue`, the theorem `lucas_lehmer_sufficiency` (the test implies that `mersenne p` is prime for $1<p$) and `lucas_lehmer_necessity` (for $3\le p$ and a prime `mersenne p` the test succeeds). The lemma `Nat.Prime.of_mersenne` says that a prime `mersenne p` has a prime exponent $p$. The following are not stated in Lean yet: the rho method, Fermat's difference of squares, the strong probable prime test, the AKS theorem, Dixon's method, the continued fraction method, the correctness of RSA and of the Rabin scheme, the asymptotic law for $\pi(x)$, and Dickman's function.

### Notes and history

The method of difference of squares goes back to Fermat (1643). Pollard published the rho method in 1975, and the method based on $p-1$ in 1974. Lucas gave the test for Mersenne numbers in 1878 and Lehmer improved it in 1930. Euler showed in 1772 that $2^{31}-1$ is prime. The method of random squares is due to Dixon, who found it in 1978 and published it in 1981. The public-key scheme with $N=pq$ and a cube was proposed by Rivest, Shamir and Adleman in 1977, and the square-root variant by Rabin in 1979. The primality test of Agrawal, Kayal and Saxena (2002) was the first one that is both deterministic and polynomial in $\log n$.

The handbook differs from the book in several points. The proof of Theorem C4.4.5.4.21 is the handbook's own and works in the ring $\mathbb Z[\sqrt3]$ modulo a prime. The collision lemma, Lemma C4.4.5.4.6, is stated with explicit constants. The algorithms are in handbook pseudocode, with a word-operation version of the sieve instead of a program for a machine, and every worked example uses numbers of the handbook. The theorems on the distribution of prime factors, the heuristic cost of the continued fraction method, Dixon's theorem and the AKS theorem are quoted without proof.
