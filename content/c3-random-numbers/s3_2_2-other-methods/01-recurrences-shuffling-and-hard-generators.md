---
title: Recurrences, shuffling and hard generators
follows: "3.2.2"
nodes: [3.2.2-(3), 3.2.2-thm-quadratic, 3.2.2-(4), 3.2.2-(5), 3.2.2-(7), 3.2.2-thm-additive, Algorithm 3.2.2A, Program 3.2.2A, 3.2.2-table-1, 3.2.2-(7'), 3.2.2-(8), 3.2.2-thm-linear, 3.2.2-(10), 3.2.2-cor-windows, 3.2.2-(12), Algorithm 3.2.2M, 3.2.2-thm-shuffle, Algorithm 3.2.2B, 3.2.2-(14), 3.2.2-(15), 3.2.2-def-discard, 3.2.2-(16), 3.2.2-analysis-cost]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C3.1, C3.2.1, C3.2.1.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Recurrences, shuffling and hard generators

### Overview

A generator that remembers one number cannot have a period longer than its modulus, and Section 3.2.1 spent its effort on reaching that bound. Section 3.2.2 looks for generators that do better: the quadratic recurrence, the Fibonacci recurrences and the additive generator with lags $(24,55)$, linear recurrences modulo a prime, the shift-register bit generator and the inversive generator. It then turns to methods that improve a given sequence, by shuffling it, by subtracting two of them, or by discarding most of its terms, and ends with the squaring generators, whose randomness rests on the difficulty of factoring. The periods are decided by the theory of Section 3.2.1.2, the finite fields of P6 and the loops of Section 3.1.

### The ideas

A recurrence $X_{n+1}=f(X_n)$ on $m$ values has a period of at most $m$, because there are only $m$ states. If the next value depends on the last $k$ values, $X_n=f(X_{n-1},\ldots,X_{n-k})$, the state is a block of $k$ values, there are $m^k$ states, and the period can be as large as that. The additive and the linear recurrences below reach $2^{e-1}(2^k-1)$ and $p^k-1$.

For a linear recurrence the state is a vector of $k$ residues and one step is a matrix. Over $\mathbb F_2$ or $\mathbb F_p$ this matrix acts on the vector as multiplication by $x$ in $\mathbb F_p[x]/(f)$, where $f$ is the characteristic polynomial of the recurrence. So the period is the order of $x$ modulo $f$, and it is as large as possible exactly when $x$ is a primitive element of the field. This one observation explains the additive generator, the linear recurrence and the shift register, and it is why the lags of an additive generator cannot be chosen at random.

Shuffling and subtracting change a sequence in different ways. A shuffle outputs the numbers of a sequence in another order, so it creates no new values; the difference of two sequences creates values that neither has. In both cases the output is determined by the two parts together, so its period divides the least common multiple of their periods, and in the cases that matter the period is that multiple.

The last group of generators has a different goal. Squaring modulo a product of two primes gives a bit sequence that is as hard to predict as it is to factor the modulus. Section 3.5 gives the argument, and only the cycle structure is proved here.

### Definitions, results and proofs

The simplest way to leave the linear method is to add a square term.

**Definition C3.3.2.2.1 (the quadratic congruential generator, TAOCP eq. 3.2.2-(3)).** For a modulus $m$ and integers $d,a,c$, the quadratic generator is the sequence $X_{n+1}=(dX_n^2+aX_n+c) \bmod m$.

Node: 3.2.2-(3) · Lean: not yet stated

With $d=0$ this is the linear method. In general the sequence is a loop of the function $x\mapsto dx^2+ax+c$ on $\{0,\ldots,m-1\}$, so Section 3.1 applies, and the question is for which $(d,a,c)$ the loop has length $m$. Theorem 3.2.1.2A answers it in the linear case, and the theorem below answers it for $m=2^k$. Two examples with $m=16$ show both outcomes. For $d=2$, $a=3$, $c=1$ the sequence from $X_0=0$ is $0,1,6,11,4,13,10,7,8,9,14,3,12,5,2,15$ and then returns to $0$, so the period is $16$. For $d=2$, $a=5$, $c=1$ it is $0,1,8,9$ and then $0$ again, with period $4$.

**Theorem C3.3.2.2.2 (a quadratic generator of full period, TAOCP Section 3.2.2, exercise 3.2.2-8).** Let $m=2^k$ with $k\ge2$. If $c$ is odd, $d$ is even and $a-1-d\equiv0 \pmod 4$, then the sequence $X_{n+1}=(dX_n^2+aX_n+c) \bmod m$ has period $m$ for every $X_0$. For $k=2,\ldots,5$ these three conditions are also necessary.

Node: 3.2.2-thm-quadratic · Lean: not yet stated

The conditions say that $d$ and $a-1$ are even and agree modulo $4$, and that $c$ is odd; for $d=0$ they become the conditions of Theorem 3.2.1.2A for $m=2^k$. The first example above has $c=1$, $d=2$ and $a-1-d=0$, so it is covered. The second has $a-1-d=2$, which is not a multiple of $4$, so the theorem does not apply, and indeed the period is only $4$. The necessity can be tested exhaustively for small $k$: run all $m^3$ triples $(d,a,c)$ modulo $4,8,16,32$ from $X_0=0$. The period is $m$ exactly when the three conditions hold, and the numbers of triples with full period are $4,32,256,2048$.

*Proof.* Sufficiency is the case $m=2^k$ of exercise 3.2.2-8, whose solution is in X2, Exercise 3.2.2-8. Necessity for $k=2,\ldots,5$ is the exhaustive count above.

Quadratic recurrences have a notorious special case, which is also a relative of the middle-square method.

**Definition C3.3.2.2.3 (Coveyou's generator, TAOCP eq. 3.2.2-(4)).** For $m=2^e$ and $X_0\equiv2 \pmod 4$, the sequence is $X_{n+1}=X_n(X_n+1) \bmod 2^e$.

Node: 3.2.2-(4) · Lean: not yet stated

The step has no additive constant and needs one multiplication of $X_n$ by $X_n+1$. Every term stays congruent to $2$ modulo $4$. The method is a disguised middle-square method, as the proof below shows, yet unlike the middle-square method it has a long period. For $e=5$ and $X_0=2$ the sequence is $2,6,10,14,18,22,26,30,2,\ldots$, since $2\cdot3=6$, $6\cdot7=42\equiv10$ and $10\cdot11=110\equiv14$; the period is $8=2^{e-2}$. The same period law holds for $e=6,7,8$, with periods $16,32,64$, from $X_0=2$ and from $X_0=6$.

*Proof.* The period $2^{e-2}$ for $e\ge4$ is exercise 3.2.2-9, which derives it from the quadratic theorem above; its solution is in X2, Exercise 3.2.2-9. The link with the middle-square method can be shown directly. Let $Y_n=2^eX_n$ with $0\le X_n<2^e$, a number of $2e$ bits whose low $e$ bits are zero. Then $Y_n^2+2^eY_n=2^{2e}(X_n^2+X_n)$. Write $X_n(X_n+1)=2^eh+X_{n+1}$ with $0\le X_{n+1}<2^e$, so that the number equals $2^{3e}h+2^{2e}X_{n+1}$. Its bits in positions $e$ to $3e-1$, the middle $2e$ bits, read $2^eX_{n+1}=Y_{n+1}$. For $e=6$ and $X_n=10$ this is $10\cdot11=110=64+46$, so $X_{n+1}=46$, and the middle $12$ bits of $Y_n^2+2^6Y_n$ read $46\cdot 64$. $\blacksquare$

Section 3.2.1 had a state of one number; the next step is to let the sum of two earlier terms drive the recurrence, which costs no multiplication at all.

**Definition C3.3.2.2.4 (Fibonacci and lag-$k$ recurrences, TAOCP eqs. 3.2.2-(5) and (6)).** The Fibonacci generator is $X_{n+1}=(X_n+X_{n-1}) \bmod m$. The lag generator with lag $k$ is $X_{n+1}=(X_n+X_{n-k}) \bmod m$.

Node: 3.2.2-(5) · Lean: not yet stated

These generators keep $2$ and $k+1$ values and are fast because they have no multiplication. The Fibonacci generator fails the tests of Chapter 3.3, so it serves as a bad example, but its period shows what a two-value state can do. The state is a pair, so the period is at most $m^2$, and in practice it exceeds $m$. For $m=10$ and $(X_0,X_1)=(0,1)$ the terms are $0,1,1,2,3,5,8,3,1,4,5,9,\ldots$ and the pair $(0,1)$ comes back after $60$ steps, six times the modulus. For $m=10$, lag $2$ and start $1,2,3$ the recurrence $X_{n+1}=X_n+X_{n-2}$ gives $1,2,3,4,6,9,3,9,8,1,0,8,9,9,7$.

The lag generators with two lags are the useful ones, and their analysis is the main result of the section.

**Definition C3.3.2.2.5 (the additive generator with lags $(l,k)$, TAOCP eq. 3.2.2-(7)).** Let $m=2^e$ be even and $0<l<k$. The additive generator is $X_n=(X_{n-l}+X_{n-k}) \bmod m$ for $n\ge k$, with $X_0,\ldots,X_{k-1}$ chosen freely and not all even. The pair $(24,55)$ is the classical choice.

Node: 3.2.2-(7) · Lean: not yet stated

The key is to look at the lowest bit alone. The bit sequence $b_n=X_n \bmod 2$ obeys $b_n=b_{n-l}+b_{n-k}$ over $\mathbb F_2$, so it is a linear recurrence of order $k$, and the lags must be chosen so that this recurrence has a long period. As an example take $(l,k)=(2,5)$, $m=16$ and $X_0,\ldots,X_4=3,1,4,1,5$. The next terms are $4,6,8,7,13,11,3,3,10,0,5$, because $X_5=X_3+X_0=1+3=4$, $X_6=X_4+X_1=5+1=6$ and $X_7=X_5+X_2=4+4=8$.

**Theorem C3.3.2.2.6 (the period of the additive generator, TAOCP Section 3.2.2 and exercise 3.2.2-30).** Let $P(x)=x^k+x^{k-l}+1$ over $\mathbb F_2$, the characteristic polynomial of the bit recurrence. If $P$ is a primitive polynomial, then the bit sequence $b_n$ has period $2^k-1$ for every start that is not all even. Hence the period of $X_n$ modulo $2^e$ is a multiple of $2^k-1$. Exercise 3.2.2-30 shows that the period is exactly $2^{e-1}(2^k-1)$; only the multiple is proved here.

Node: 3.2.2-thm-additive · Lean: not yet stated

A polynomial of degree $k$ is primitive when $x$ generates the non-zero elements of the field with $2^k$ elements, and a lag pair is good when $P$ has this property. The tables of the book are written with the trinomial $x^k+x^l+1$; exercise 3.2.2-24 shows that the lags $(l,k)$ and $(k-l,k)$ give the same period, so either form may be tested.

For $(l,k)=(2,5)$ the polynomial is $x^5+x^3+1$, whose powers $x^e$ first equal $1$ at $e=31$, so it is primitive. The bit sequence from $3,1,4,1,5$ begins $1,1,0,1,1$ and has period $31$. The periods of $X_n$ modulo $2,4,8,16$ are $31,62,124,248$, that is $2^{e-1}\cdot31$, which is the value that exercise 3.2.2-30 predicts. For lags $(1,4)$ the polynomial $x^4+x^3+1$ is primitive, and the period modulo $16$ is $120=8\cdot15$.

For the lags $(24,55)$, $(38,89)$ and $(30,127)$ of the table below, both $x^k+x^{k-l}+1$ and $x^k+x^l+1$ are primitive. For $k=55$ the number $2^{55}-1$ has the six prime factors $q\in\{23,31,89,881,3191,201961\}$, and one checks that $x^{2^{55}-1}\equiv1$ while $x^{(2^{55}-1)/q}\not\equiv1$ for each of them. For $k=89$ and $k=127$ the number $2^k-1$ is prime, so it is enough to check that $x^{2^k}\equiv x$. Then $x$ has order exactly $2^k-1$ modulo the polynomial, so the powers of $x$ give $2^k-1$ distinct non-zero residues, which means that every non-zero residue is invertible and the polynomial is irreducible as well.

*Proof.* The idea is to turn the shift of a sequence into multiplication in a field. The sequence $b$ satisfies $b_{n+k}=b_{n+k-l}+b_n$, whose characteristic polynomial is $P$. Let $V$ be the set of all sequences over $\mathbb F_2$ that satisfy this recurrence. A sequence of $V$ is determined by $k$ consecutive terms, so $V$ has $2^k$ elements. Let $T$ be the shift, $(Tb)_n=b_{n+1}$, a linear map of $V$ with $P(T)=0$. Because $P$ is primitive it is irreducible; the minimal polynomial of $T$ divides $P$ and has positive degree, so it equals $P$. Hence $F=\mathbb F_2[T]$ is a field with $2^k$ elements, isomorphic to $\mathbb F_2[x]/(P)$ by $T\mapsto x$, and $V$ is a vector space over $F$ with $2^k$ elements, so of dimension $1$. For $b\neq0$ in $V$ and $N\ge1$, $T^Nb=b$ holds iff $(T^N-1)b=0$ iff $T^N=1$ in $F$, because $F$ is a field and $b\ne0$. The order of $T$ in $F^\times$ is the order of $x$ modulo $P$, which is $2^k-1$ because $P$ is primitive. So $T^Nb=b$ iff $(2^k-1)\mid N$, and $b$ has period $2^k-1$. A start with some odd value gives $b\ne0$. Finally $X_n$ reduces to $b_n$ modulo $2$, so the period of $b_n$ divides the period of $X_n$. $\blacksquare$

How far can the lags go?

**Table (lags that give a long period modulo 2, TAOCP Table 3.2.2-1).** The book lists pairs $(l,k)$ for which the trinomial $x^k+x^l+1$ is primitive modulo $2$, from $k=55$ up to $k$ in the tens of thousands. The handbook uses three of them, $(24,55)$, $(38,89)$ and $(30,127)$, and refers to the book for the rest.

Node: 3.2.2-table-1 · Lean: not yet stated

The entries are the output of a search for primitive trinomials, and there is nothing to prove about them beyond the test above, which the reader can run on any pair. The advice that goes with the table is to take large lags, for instance $(30,127)$, so that blocks of $k$ consecutive values are close to independent. To use $(38,89)$ a program keeps $89$ numbers and adds the number $38$ places back to the number $89$ places back; the period modulo $2^e$ is then $2^{e-1}(2^{89}-1)$ by the theorem above and exercise 3.2.2-30.

Multiplication can replace addition, and then the same argument works on the second bit.

**Definition C3.3.2.2.7 (the multiplicative lagged generator, TAOCP eq. 3.2.2-(7')).** Let $4\mid m$. The generator is $X_n=(X_{n-l}X_{n-k}) \bmod m$, with all of $X_0,\ldots,X_{k-1}$ odd and not all congruent to $1$ modulo $4$.

Node: 3.2.2-(7') · Lean: not yet stated

The product depends on every bit of both factors, so the high bits are mixed better than in the additive case. The second-lowest bit follows the same recurrence as the lowest bit of the additive generator, and this is what makes the period computable. For $(l,k)=(2,5)$, $m=16$ and start $3,5,7,1,9$ the next terms are $3,13,5,13,13,7,9,3,5,7,3$. The bit $t_n=((X_n-1)/2) \bmod 2$ gives $1,0,1,0,0,1,0,0,0,0,1,0,1,0,1,1$ for $n=0,\ldots,15$, and $t_n=t_{n-2}+t_{n-5} \pmod 2$ holds for $n=5,\ldots,15$.

*Proof.* For odd $x,y$, $xy-1=(x-1)(y-1)+(x-1)+(y-1)$, and $(x-1)(y-1)$ is a multiple of $4$, so $(xy-1)/2\equiv(x-1)/2+(y-1)/2 \pmod 2$. Now $X_n=X_{n-l}X_{n-k}-jm$ for some integer $j$, and $m/2$ is even, so reducing modulo $m$ changes $(X_n-1)/2$ by the even number $jm/2$. Hence $t_n=t_{n-l}+t_{n-k}$. $\blacksquare$

Recurrences with more than two terms, and moduli other than $2^e$, need the full theory of Theorem 3.2.1.2B extended from $k=1$ to $k$ terms.

**Theorem C3.3.2.2.8 (linear recurrences modulo a prime, TAOCP eqs. 3.2.2-(8) and (9)).** Let $p$ be prime and $X_n=(a_1X_{n-1}+\cdots+a_kX_{n-k}) \bmod p$ with $a_k\ne0$ and $(X_0,\ldots,X_{k-1})\neq0$. Let $f(x)=x^k-a_1x^{k-1}-\cdots-a_k$. (a) The period is $p^k-1$ for some start iff $f$ is primitive modulo $p$, that is, iff $f$ is irreducible and $x$ has order $p^k-1$ modulo $f$. Then every non-zero start has this period. (b) The number of primitive polynomials of degree $k$ modulo $p$ is $\varphi(p^k-1)/k$. (c) Let $r=(p^k-1)/(p-1)$. If $f$ is irreducible, then $f$ is primitive iff (i) $(-1)^{k+1}a_k$ is a primitive root modulo $p$ (for $p=2$ this holds always), and (iii) $x^{r/q} \bmod f$ has positive degree for every prime $q\mid r$. In that case also (ii) $x^r\equiv(-1)^{k+1}a_k \pmod f$ holds.

Node: 3.2.2-thm-linear · Lean: not yet stated

Part (a) says that $p^k-1$ is the best period of $k$ terms, and (b) says that a random trial finds a good $f$ with probability about $\varphi(p^k-1)/(kp^k)$. Part (c) is the practical test: it needs $x^n \bmod f$, computed by repeated squaring (Section 4.6.2), and the prime factors of $r$. The book states (i) to (iii) for every $f$ with $a_k\ne0$, not only for irreducible $f$. For $(p,k)=(5,2),(3,3),(7,2),(3,4),(5,3),(2,5)$ the three conditions together agree with the period of every such $f$, with no exception. The proof below assumes that $f$ is irreducible, which is how (c) is stated here.

Take $p=5$, $k=2$ and $(a_1,a_2)=(1,3)$, so $f=x^2-x-3\equiv x^2+4x+2$ and $r=6$, with the primes $2$ and $3$. Condition (i): $(-1)^{3}\cdot3\equiv2$, which is a primitive root modulo $5$, since its powers are $2,4,3,1$. Condition (ii) holds: $x^6\equiv2 \pmod f$. Condition (iii): $x^3\equiv4x+3$ and $x^2\equiv x+3$ both have degree $1$. So $f$ is primitive, and the sequence $X_n=X_{n-1}+3X_{n-2}$ has period $24=5^2-1$. Part (b) predicts $\varphi(24)/2=4$ primitive polynomials of degree $2$ modulo $5$, and they are $(a_1,a_2)\in\{(1,3),(2,2),(3,2),(4,3)\}$. The same count gives $4$ for $(p,k)=(3,3)$, $8$ for $(7,2)$, $2$ for $(2,4)$, $6$ for $(2,5)$ and $8$ for $(3,4)$, and each agrees with a direct count of the polynomials whose sequence has period $p^k-1$.

*Proof.* The idea of (a) is that the orbit of one non-zero sequence under the shift fills all of the space, and this forces the ring $\mathbb F_p[x]/(f)$ to be a field. Let $V$ be the set of sequences that satisfy the recurrence, $p^k$ sequences, and $T$ the shift. Assume the period of some $v\ne0$ is $p^k-1$. The orbit $\{T^iv\}$ then has $p^k-1$ distinct non-zero vectors, so it contains every non-zero vector of $V$. Since $a_k\ne0$, $T$ is injective. The minimal polynomial $g$ of $T$ divides $f$, and since $v,Tv,\ldots$ span $V$, which has dimension $k$, $\deg g\ge k$, so $g=f$. The map $\mathbb F_p[x]/(f)\to V$, $h\mapsto h(T)v$ is injective by the minimality of $f$, and both sides have $p^k$ elements, so it is a bijection. The non-zero elements of the ring are therefore the images of the powers $x^i$, so each non-zero element is invertible, the ring is a field, $f$ is irreducible, and $x$ generates its multiplicative group: $f$ is primitive. Conversely, if $f$ is primitive, $F=\mathbb F_p[x]/(f)$ is a field and $T$ acts as $x$. For $v\ne0$, $T^Nv=v$ iff $x^N=1$ iff $(p^k-1)\mid N$.

For (b), let $F$ have $p^k$ elements. A primitive polynomial is the minimal polynomial of a generator of $F^\times$, and $F^\times$ has $\varphi(p^k-1)$ generators. A primitive polynomial of degree $k$ has $k$ roots in $F$, and all of them are generators, since they are the conjugates $\alpha^{p^i}$ and have the same order because $\gcd(p^i,p^k-1)=1$. So the generators split into groups of $k$, one group for each primitive polynomial.

For (c), the idea is to test the primitivity of $\alpha$ by the prime factors of $p^k-1$, and to split these into those of $p-1$ and those of $r$. Let $f$ be irreducible, $\alpha$ the class of $x$ and $N=p^k-1=r(p-1)$. The conjugates of $\alpha$ are $\alpha^{p^i}$, and their product is $\alpha^{1+p+\cdots+p^{k-1}}=\alpha^r$. By the relation between roots and coefficients this product is $(-1)^k$ times the constant term of $f$, that is $(-1)^{k+1}a_k=:g$. So $\alpha^r=g\in\mathbb F_p^\times$, which is (ii). The element $\alpha$ is primitive iff $\alpha^{N/q}\ne1$ for every prime $q\mid N$. For $q\mid(p-1)$, $\alpha^{N/q}=g^{(p-1)/q}$, and this is $\ne1$ for all such $q$ iff $g$ is a primitive root. For $q\mid r$, $\alpha^{N/q}=(\alpha^{r/q})^{p-1}$. An element $y$ of $F$ with $y^{p-1}=1$ lies in $\mathbb F_p$, because the $p-1$ roots of $z^{p-1}-1$ are all in $\mathbb F_p$. So $\alpha^{N/q}=1$ iff $\alpha^{r/q}\in\mathbb F_p$ iff $x^{r/q}\bmod f$ is constant. Each prime $q$ of $N$ divides $p-1$ or $r$, so the two tests cover them all. $\blacksquare$

For $p=2$ the field arithmetic is a shift and an exclusive or, and that is how a computer runs these recurrences one bit at a time.

**Definition C3.3.2.2.9 (the shift-register bit generator, TAOCP eq. 3.2.2-(10)).** Let $f(x)=x^k+a_{1}x^{k-1}+\cdots+a_k$ be a polynomial over $\mathbb F_2$ and $A=(a_1\ldots a_k)_2$ its mask, so that the mask $(00101)_2$ stands for $x^5+x^2+1$. The state is a $k$-bit word $X$. One step doubles $X$. If the doubling lost a $1$ in the top place, the new word is combined with $A$ by the exclusive or. The output bit is the low bit of $X$.

Node: 3.2.2-(10) · Lean: not yet stated

Doubling is multiplication by $x$. The top bit that leaves is the coefficient of $x^k$, and $x^k=a_1x^{k-1}+\cdots+a_k$ in $\mathbb F_2[x]/(f)$, so the exclusive or with $A$ performs the reduction. The state is the polynomial $X(x)$ of degree less than $k$, and $X_n=x^nX_0 \bmod f$. For $k=5$, $A=00101$ and $X_0=00001$ the states are $00001$, $00010$, $00100$, $01000$, $10000$, then $00101$, $01010$, $10100$, $01101$, $11010$, $10001$, $00111$, and so on through the $31$ states of the period. The low bits give $1000010010110011111000110111010$, and then the sequence repeats.

**Corollary C3.3.2.2.10 (the period and the windows, TAOCP Section 3.2.2 and exercise 3.2.2-16).** If $f$ is primitive, the states $X_n$ have period $2^k-1$ and run through all non-zero words. The output bits obey $b_{n+k}=a_1b_{n+k-1}+\cdots+a_kb_n$ (exercise 3.2.2-16). Every block of $k$ consecutive bits of the period occurs exactly once, except the block of zeros.

Node: 3.2.2-cor-windows · Lean: not yet stated

A window of $k$ consecutive output bits carries as much information as a state of the register, so distinct states give distinct windows. For $k$ near $30$ or more the blocks therefore look as independent as a generator can make them, and Section 3.5 uses this. For $x^5+x^2+1$ the $31$ blocks of $5$ output bits that start at the positions $0,\ldots,30$ of the sequence above are all distinct and none is $00000$, and the recurrence $b_{n+5}=b_{n+2}+b_n$ holds for $n=0,\ldots,25$.

*Proof.* The state after $n$ steps is $x^nX_0$ modulo $f$. When $f$ is primitive, $x$ has order $2^k-1$, so $X_n$ has period $2^k-1$ and $x^0,\ldots,x^{2^k-2}$ are all the non-zero residues. The recurrence of the bits is exercise 3.2.2-16, and the rest of the proof does not use it. The output bit is the constant coefficient of the state, a non-zero linear function $L$, so $b_n=L(x^nX_0)$. The window $(b_n,\ldots,b_{n+k-1})$ is $(L(s),L(xs),\ldots,L(x^{k-1}s))$ with $s=x^nX_0$, and it is a linear function of $s$. This function is injective. Indeed $f$ is irreducible, so $\mathbb F_2[x]/(f)$ is a field, and for $s\ne0$ the elements $s,xs,\ldots,x^{k-1}s$ are $s$ times a basis, hence a basis. A zero window would make $L$ vanish on a basis, so $L=0$, a contradiction. So the $2^k-1$ different non-zero states give $2^k-1$ different non-zero windows. $\blacksquare$

Finally, a generator can avoid the lattice structure by using inverses in place of products.

**Definition C3.3.2.2.11 (the inversive congruential generator, TAOCP eq. 3.2.2-(12)).** Let $p$ be prime and $a\ne0$. The state set is $\{0,1,\ldots,p-1,\infty\}$, with $0^{-1}=\infty$, $\infty^{-1}=0$ and $x^{-1}$ the inverse modulo $p$ otherwise. The sequence is $X_{n+1}=(aX_n^{-1}+c)$ reduced modulo $p$, with $a\cdot\infty+c=\infty$.

Node: 3.2.2-(12) · Lean: not yet stated

The point $\infty$ is added so that the map is defined everywhere. The map $x\mapsto (cx+a)/x$ is a fractional linear map with determinant $-a\ne0$, so it permutes the $p+1$ points of the projective line. Hence every inversive sequence is purely periodic, with period at most $p+1$, and a zero is followed by $\infty$ and then by $c$. Exercise 3.2.2-35 shows that many pairs $(a,c)$ give the period $p+1$, and exercise 3.2.2-37 shows that the points have no lattice structure.

Take $p=7$. For $(a,c)=(1,1)$ the sequence from $0$ is $0,\infty,1,2,\ldots$, since $1^{-1}+1=2$. Of the $42$ pairs with $a\ne0$, exactly $12$ give the period $p+1=8$ from $0$: they are $(1,1)$, $(1,3)$, $(1,4)$, $(1,6)$, $(2,2)$, $(2,3)$, $(2,4)$, $(2,5)$, $(4,1)$, $(4,2)$, $(4,5)$ and $(4,6)$. For $(a,c)=(2,1)$ the sequence is $0,\infty,1,3,4,5,0$, with period $6$, so a pair can fail to reach the maximum.

*Proof.* The map is $x\mapsto c+a/x$ on the projective line. Its inverse is $y\mapsto a/(y-c)$, again defined on the whole line with $y-c=0\mapsto\infty$ and $\infty\mapsto0$. A bijection on a finite set has only cycles, so the sequence is purely periodic. $\blacksquare$

### Algorithms and programs

The additive generator is meant to be fast, so how it is programmed matters as much as its period.

**Algorithm C3.3.2.2.12 (the additive generator with a cyclic table, TAOCP Algorithm 3.2.2A).** Input: lags $(l,k)$, the modulus $m=2^e$ and the first $k$ terms. Output: $X_k,X_{k+1},\ldots$, one per call.

Node: Algorithm 3.2.2A · Lean: not yet stated

The last $k$ values live in a table of $k$ cells used as a cycle. The new value $X_n$ replaces the oldest, $X_{n-k}$, and the partner $X_{n-l}$ sits in another cell; two pointers move through the table together, and no cell is ever copied. The table is $Y[0..k-1]$. At the start the cell $Y[k-1-i]$ holds $X_i$ for $0\le i<k$. The cell $r$ holds the oldest term $X_{n-k}$, and the term $X_{n-t}$ sits in the cell $(r+t) \bmod k$. Start with $r=k-1$ and $s=l-1$, the cell of $X_{n-l}$ for $n=k$. Each call does two things.

1. Compute $Y[r]\leftarrow(Y[r]+Y[s]) \bmod m$ and output $Y[r]$.
2. Decrease $r$ and $s$ by $1$. If one is negative, set it to $k-1$.

Let $m=10^5$, $(l,k)=(2,5)$ and $X_0,\ldots,X_4=70125,3894,99871,45006,81230$. The table starts as $Y=[81230,45006,99871,3894,70125]$ with $r=4$ and $s=1$, and six calls give the following.

| Call | $r$ | $s$ | Sum | Output | Table after the call |
|---|---|---|---|---|---|
| 1 | 4 | 1 | $70125+45006=115131$ | 15131 | 81230, 45006, 99871, 3894, 15131 |
| 2 | 3 | 0 | $3894+81230=85124$ | 85124 | 81230, 45006, 99871, 85124, 15131 |
| 3 | 2 | 4 | $99871+15131=115002$ | 15002 | 81230, 45006, 15002, 85124, 15131 |
| 4 | 1 | 3 | $45006+85124=130130$ | 30130 | 81230, 30130, 15002, 85124, 15131 |
| 5 | 0 | 2 | $81230+15002=96232$ | 96232 | 96232, 30130, 15002, 85124, 15131 |
| 6 | 4 | 1 | $15131+30130=45261$ | 45261 | 96232, 30130, 15002, 85124, 45261 |

The outputs are $X_5,\ldots,X_{10}$, and each is $X_{n-2}+X_{n-5} \bmod10^5$; for instance $X_5=X_3+X_0=45006+70125$, which is $115131$ reduced modulo $10^5$.

The correctness rests on this invariant: before the call that outputs $X_n$, the term $X_{n-t}$ sits in the cell $(r+t) \bmod k$ for $1\le t\le k$, and $s=(r+l) \bmod k$. At the start $n=k$ and $r=k-1$, and the term $X_{k-t}$ sits in the cell $t-1=(k-1+t) \bmod k$, so the invariant holds, and $s=(k-1+l) \bmod k=l-1$. The call writes $X_n=X_{n-l}+X_{n-k}$ into the cell of $X_{n-k}$, which is the cell $r$. Then $n$ grows by $1$ and $r$ falls by $1$ modulo $k$. A term that was $X_{n-t}$ is now $X_{n'-(t+1)}$ and sits in the cell $(r+t) \bmod k=(r'+(t+1)) \bmod k$, as the invariant asks, and the new term $X_n=X_{n'-1}$ sits in the cell $r=(r'+1) \bmod k$. The pointer $s$ falls with $r$, so $s=(r+l) \bmod k$ stays true, and the cells $r$ and $s$ differ because $0<l<k$. Each number costs one addition, one table write and a few index steps, and the program below makes this exact.

**Program C3.3.2.2.13 (the additive generator in MIX, TAOCP Program 3.2.2A).** Input: the table `Y` of $k$ words in cells `Y+0` to `Y+k-1`, with index register $5$ holding $s$ and index register $6$ holding $r$. Output: rA holds the new number $X_n$. The code assumes that the rest of the program does not change registers $5$ and $6$. The constants in the code are $k=5$.

Node: Program 3.2.2A · Lean: not yet stated

The three data instructions are a load, an add and a store, and each pointer update ends with a test of the sign of its index register.

```text
GEN   LDA   Y,6        rA <- Y[r]
      ADD   Y,5        rA <- Y[r] + Y[s]; an overflow drops the carry, that is, mod w
      STA   Y,6        Y[r] <- rA
      DEC5  1          s <- s - 1
      J5NN  *+2        skip the reset when s >= 0
      ENT5  4          s <- k - 1
      DEC6  1          r <- r - 1
      J6NN  *+2        skip the reset when r >= 0
      ENT6  4          r <- k - 1
```

Take decimal MIX with $B=100$, so $w=10^{10}$, and the table of the run above times $10^5$: `Y` $=[8123000000,4500600000,9987100000,389400000,7012500000]$, rI5 $=1$, rI6 $=4$. In call 1, LDA gives $7012500000$, and ADD of $Y[1]=4500600000$ gives $11513100000$, which overflows, so rA $=1513100000$ and the overflow toggle is on. STA writes $1513100000$ into $Y[4]$, DEC5 gives rI5 $=0$ and J5NN jumps, and DEC6 gives rI6 $=3$ and J6NN jumps. In call 2, rA $=389400000+8123000000=8512400000$ with no overflow, rI5 becomes $-1$ so that ENT5 sets rI5 $=4$, and rI6 becomes $2$. The outputs are those of the table above times $10^5$, because $(10^5x+10^5y) \bmod 10^{10}=10^5((x+y) \bmod 10^5)$.

The program is the algorithm: LDA, ADD and STA are the first step, and each pair DEC and J..NN followed by ENT is the second step with $k-1=4$. When the sum is too large, ADD keeps the low five bytes, so rA is $(Y[r]+Y[s]) \bmod w$. For the time, LDA, ADD and STA take $2u$ each, DEC5, DEC6, J5NN and J6NN take $1u$ each, and each ENT takes $1u$ and runs once in every $5$ calls for each register. So a call takes $6+4+2/k=10.4u$ on average, including the store of the new number. For comparison, the multiplication step of Section 3.2.1.1 takes $16u$ and the shift-and-add step of Section 3.2.1.3 takes $7u$, so that with the store of the result they take $18u$ and $9u$.

A different way to improve a sequence is to shuffle it, and the cost of a shuffle is small beside that of a good generator.

**Algorithm C3.3.2.2.14 (shuffling one sequence with another, TAOCP Algorithm 3.2.2M).** Input: two generators of sequences $X_0,X_1,\ldots$ and $Y_0,Y_1,\ldots$ of numbers in $[0,m)$, with $m$ the modulus of $\langle Y_n\rangle$, and a table size $k$. Output: a new sequence.

Node: Algorithm 3.2.2M · Lean: not yet stated

A table of $k$ values of $X$ is the buffer: the $Y$ number picks a cell, the cell gives the output, and a fresh $X$ number takes its place. Fill $V[0..k-1]$ with $X_0,\ldots,X_{k-1}$. To produce one output:

1. Take the next $X$ and the next $Y$.
2. Set $j\leftarrow\lfloor kY/m\rfloor$.
3. Output $V[j]$ and set $V[j]\leftarrow X$.

Let $X_{n+1}=(9X_n+5) \bmod 16$ with $X_0=3$, and $Y_{n+1}=(13Y_n+7) \bmod 16$ with $Y_0=6$. The $X$ sequence is $3,0,5,2,7,4,9,6,11,8,\ldots$ and the $Y$ sequence is $6,5,8,15,10,9,12,3,\ldots$. With $k=4$ the table starts as $V=[3,0,5,2]$.

| Output no. | $X$ | $Y$ | $j=\lfloor4Y/16\rfloor$ | Output | $V$ after |
|---|---|---|---|---|---|
| 1 | 7 | 6 | 1 | 0 | 3, 7, 5, 2 |
| 2 | 4 | 5 | 1 | 7 | 3, 4, 5, 2 |
| 3 | 9 | 8 | 2 | 5 | 3, 4, 9, 2 |
| 4 | 6 | 15 | 3 | 2 | 3, 4, 9, 6 |
| 5 | 11 | 10 | 2 | 9 | 3, 4, 11, 6 |
| 6 | 8 | 9 | 2 | 11 | 3, 4, 8, 6 |
| 7 | 13 | 12 | 3 | 6 | 3, 4, 8, 13 |
| 8 | 10 | 3 | 0 | 3 | 10, 4, 8, 13 |

The first 24 outputs are $0,7,5,2,9,11,6,3,13,15,10,4,1,3,14,8,5,7,2,12,9,11,6,0$. Notice how unevenly the table is used: the $7$ that enters cell $1$ at output 1 leaves at output 2, while the $3$ in cell $0$ waits until output 8, because the $Y$ sequence does not point there before that.

The invariant is that $V$ always holds $k$ numbers that were produced by $\langle X_n\rangle$ and not yet output, and that each number produced by $\langle X_n\rangle$ is output at most once. A step removes one cell and puts one new number in it, so the invariant holds. The index $j$ lies in $[0,k)$ because $0\le Y<m$. Each output costs one number of each sequence, a multiplication with a floor, and two table accesses.

What can be said about the period of the output? It cannot exceed what the two generators allow, and the next theorem says exactly when it reaches it.

**Theorem C3.3.2.2.15 (the period of the output of Algorithm 3.2.2M, TAOCP Section 3.2.2 and exercise 3.2.2-15).** Let $\langle X_n\rangle$ be purely periodic with period $p$ and $\langle Y_n\rangle$ be purely periodic with period $q$, and let every value $0,\ldots,k-1$ occur as $\lfloor kY_n/m\rfloor$ in one period of $\langle Y_n\rangle$. Then the output sequence is eventually periodic, and its period divides $\operatorname{lcm}(p,q)$.

Node: 3.2.2-thm-shuffle · Lean: not yet stated

The book states that the period is the least common multiple in most practical cases; the statement above proves what holds under the single assumption that every cell is hit. The period can be a proper divisor, and it is short when $X$ and $Y$ are related. Take $X_{n+1}=(9X_n+5) \bmod 16$ from $3$, with period $16$, and $Y_{n+1}=(4Y_n+1) \bmod 9$ from $2$, with period $9$. The values $\lfloor4Y/9\rfloor$ cover $0,1,2,3$, so with $k=4$ the theorem applies, and the output has period $144=\operatorname{lcm}(16,9)$. With the $Y$ of the table above, which has period $16$ modulo $16$ and shares its modulus with $X$, the output period is only $16$. With $Y_{n+1}=(5Y_n+1) \bmod 8$ from $0$, of period $8$, and $m=8$, the output period is $16=\operatorname{lcm}(16,8)$.

*Proof.* The idea is that after one full period of the index sequence the table has forgotten its starting contents. Let $L=\operatorname{lcm}(p,q)$ and let $j_n=\lfloor kY_n/m\rfloor$. Both $\langle X_n\rangle$ and $\langle j_n\rangle$ have periods dividing $L$. After step $n$ the cell $j$ holds the $X$ value of the last step $i\le n$ with $j_i=j$, or its initial content if there was no such step. For $n\ge L$ every cell has been hit in the last $L$ steps by the assumption, since these steps contain a full period of $\langle j_n\rangle$. So the table after step $n$ is determined by the values $X_i$ and $j_i$ for $n-L<i\le n$, and these are the same for $n$ and for $n+L$. The output at step $n+1$ is the cell $j_{n+1}$ of that table. So the output at step $n+1+L$ equals the output at step $n+1$ for $n\ge L$. $\blacksquare$

The shuffle needs two generators. A single one will do if its own output chooses the cell.

**Algorithm C3.3.2.2.16 (shuffling by one sequence and a table, TAOCP Algorithm 3.2.2B).** Input: one generator $\langle X_n\rangle$ with modulus $m$ and a table size $k$. Output: a new sequence.

Node: Algorithm 3.2.2B · Lean: not yet stated

The last output serves as the index of the next one, so one generator is enough. Fill $V[0..k-1]$ with $X_0,\ldots,X_{k-1}$ and set $Y\leftarrow X_k$. To produce one output:

1. Set $j\leftarrow\lfloor kY/m\rfloor$.
2. Set $Y\leftarrow V[j]$ and output $Y$.
3. Set $V[j]$ to the next number of $\langle X_n\rangle$.

Take $X_{n+1}=(9X_n+5) \bmod 16$ from $3$ again, with $k=4$. The start is $V=[3,0,5,2]$ and $Y=X_4=7$.

| Output no. | $j=\lfloor4Y/16\rfloor$ | Output | Next $X$ | $V$ after |
|---|---|---|---|---|
| 1 | 1 | 0 | 4 | 3, 4, 5, 2 |
| 2 | 0 | 3 | 9 | 9, 4, 5, 2 |
| 3 | 0 | 9 | 6 | 6, 4, 5, 2 |
| 4 | 2 | 5 | 11 | 6, 4, 11, 2 |
| 5 | 1 | 4 | 8 | 6, 8, 11, 2 |
| 6 | 1 | 8 | 13 | 6, 13, 11, 2 |
| 7 | 2 | 11 | 10 | 6, 13, 10, 2 |
| 8 | 2 | 10 | 15 | 6, 13, 15, 2 |

The 24 first outputs are $0,3,9,5,4,8,11,10,15,2,6,13,1,14,0,5,3,7,4,6,11,12,2,9$. Outputs 2 and 3 choose the same cell twice in a row: the output $3$ is below $4$, so it points at cell $0$ again, which now holds the fresh value $9$. A shuffle that uses its own output as the index can therefore revisit a cell at once.

The invariant is that $V$ holds $k$ numbers produced by $\langle X_n\rangle$ and not yet output, that $Y$ is the last output, and that $0\le Y<m$. A step outputs one table value and replaces it by the next $X$, so every number of $\langle X_n\rangle$ leaves the table in the order that the indices dictate, and each is output once. The cost is one generator step per output, plus a floor and two table accesses; the program below needs four instructions on top of the generator.

The state of the algorithm is the table, the value $Y$ and the phase of $\langle X_n\rangle$, so the output is eventually periodic. For the run above, $X$ has period $16$ and $k=4$, and the output has period $48$, three times the period of $\langle X_n\rangle$.

**Program C3.3.2.2.17 (shuffling in MIX, TAOCP Program 3.2.2-(14)).** The table `V` has $B$ cells, where $B$ is the byte size, and the generator is $X\leftarrow(XB^2+X+1) \bmod w$ with $w=B^5$. The word `Y` holds the previous output. After the code the new output is in `Y`.

Node: 3.2.2-(14) · Lean: not yet stated

The top byte of $Y$ is a number in $[0,B)$, which is already a usable index $j=\lfloor BY/w\rfloor$, so the line `LD6 Y(1:1)` obtains it with no arithmetic.

```text
SHUF  LD6   Y(1:1)     rI6 <- j, the top byte of Y
      LDA   V,6        rA <- V[j]
      STA   Y          Y <- V[j]  (the output)
      LDA   X          rA <- X
      SLA   2          rA <- X B^2 mod w
      INCA  1
      ADD   X          rA <- X B^2 + 1 + X mod w
      STA   X          X <- next number of the generator
      STA   V,6        V[j] <- X
```

Take $B=100$, the largest byte size that MIX allows, so $w=10^{10}$ and a byte is a pair of digits. Let `Y` $=4381265907$, `X` $=1234567891$ and $V[43]=2718281828$. The top byte of `Y` is $43$, so rI6 $=43$ and rA $=2718281828$, which goes to `Y`. Next rA $=1234567891$ is shifted by two bytes, four digits, to $5678910000$, since the digits $12\,34$ leave. INCA adds $1$ and ADD adds $1234567891$, giving $5678910001+1234567891=6913477892$ with no overflow. So `X` $=6913477892$ and $V[43]=6913477892$. This agrees with $(1234567891\cdot10001+1) \bmod 10^{10}=6913477892$.

The first three instructions perform the second step of the algorithm, and the remaining ones compute $(XB^2+X+1) \bmod w$ as in the program of Section 3.2.1.3 and store it into `X` and `V[j]`. The nine instructions take $2,2,2,2,2,1,2,2,2$ units, so $17u$ in all. The generator alone (LDA, SLA, INCA, ADD, STA) takes $9u$, so the shuffle adds $8u$: the LD6, the first LDA, the first STA and the last STA, $2u$ each.

Shuffling reorders a sequence; subtraction instead makes new values.

**Definition C3.3.2.2.18 (the difference of two generators, TAOCP eq. 3.2.2-(15)).** For $0\le X_n<m$ and $0\le Y_n<m'\le m$, put $Z_n=(X_n-Y_n) \bmod m$.

Node: 3.2.2-(15) · Lean: not yet stated

Unlike a shuffle, the difference produces values that neither input has, and it keeps the jump-ahead property of linear generators. If $\langle X_n\rangle$ has period $p$ and $\langle Y_n\rangle$ has period $q$ and both are purely periodic, then $Z_{n+L}=Z_n$ for $L=\operatorname{lcm}(p,q)$, so the period of $Z_n$ divides $L$. Exercises 3.2.2-13 and 3.2.2-14 give the exact period. Let $X_{n+1}=(9X_n+5) \bmod 16$ from $3$, of period $16$, $Y_{n+1}=(4Y_n+1) \bmod 9$ from $2$, of period $9$, and $m=16$. Then $Z_n$ begins $1,0,4,13,4,0,1,0,4,6,13,9$ and has period $144=16\cdot9$, so here the bound $\operatorname{lcm}(16,9)$ is reached.

A third way to improve a generator is to use less of it.

**Definition C3.3.2.2.19 (discarding terms, TAOCP Section 3.2.2).** Choose $t\ge s$. Run a generator $t$ steps at a time, use the first $s$ numbers of each block and discard the other $t-s$. For $(7)$ Lüscher's scheme takes $s=55$ and $t=500$.

Node: 3.2.2-def-discard · Lean: not yet stated

A step of $(7)$ maps the $55$ last values to the next $55$ values, so without discarding, $t=55$, the new vector is close to the old one. For larger $t$ the correlation between two consecutive used vectors falls. The price is a factor $t/s$ in time, which is about $9$ for $(55,500)$. With $(l,k)=(2,5)$ and $t=12$, $s=5$ the numbers used are $X_5,\ldots,X_9$, then $X_{17},\ldots,X_{21}$, then $X_{29},\ldots,X_{33}$; the used terms are those $n$ with $(n-5) \bmod 12<5$, and the factor is $12/5=2.4$.

The last family changes the question: the goal is not a long period but a proof that the output cannot be predicted.

**Definition C3.3.2.2.20 (the squaring generators, TAOCP eqs. 3.2.2-(16) and (17)).** Let $M=pq$ with primes $p\equiv q\equiv3 \pmod 4$, $X_0$ prime to $M$, and an $r$-bit mask $Z$ where $r$ is the number of bits of $M$. The sequence is $X_{n+1}=X_n^2 \bmod M$. The output bits are $B_n=X_n \bmod 2$ for $(16)$ and $B_n=(X_n\cdot Z) \bmod 2$, the parity of the number of common one bits, for $(17)$.

Node: 3.2.2-(16) · Lean: not yet stated

The claim of the book is that, for random $X_0$, $Z$ and large $M$, no fast test tells these bits from random bits unless it also factors numbers of that size quickly. The proof is in Section 3.5. The part that can be proved here is the cycle structure: when $X_0$ is the square of a unit, the sequence is purely periodic, since squaring permutes the squares. For $M=77=7\cdot11$, both primes $\equiv3 \pmod4$, the squares of units are the $15$ numbers $1,4,9,15,16,23,25,36,37,53,58,60,64,67,71$. The start $X_0=15$ gives $15,71,36,64,15,\ldots$ with period $4$ and low bits $1,1,0,0,1,1,0,0$. The mask $Z=(0010110)_2$ gives $0,0,1,0,0,0,1,0$ on the first eight terms, and the mask $(1010011)_2$ gives $0,1,0,1,0,1,0,1$, so different masks give different bit sequences from the same cycle.

*Proof.* Squaring permutes the squares for the following reason. The squares of units modulo a prime $p\equiv3 \pmod 4$ form a group $Q_p$ of order $(p-1)/2$, which is odd. In a group of odd order squaring is injective: $u^2=v^2$ gives $(uv^{-1})^2=1$, and an element of odd order whose square is $1$ is $1$. So squaring is a bijection of $Q_p$. By the Chinese remainder theorem the squares of units modulo $M$ are $Q_p\times Q_q$, and squaring acts on both factors, so it is a bijection there. For $M=77$ the group has $3\cdot5=15$ elements and is cyclic of order $15$, so squaring is doubling in $\mathbb Z_{15}$. The elements of order $1,3,5,15$ lie on cycles of length $1,2,4,4$, since $\operatorname{ord}_1(2)=1$, $\operatorname{ord}_3(2)=2$, $\operatorname{ord}_5(2)=4$ and $\operatorname{ord}_{15}(2)=4$. The cycles cover $1+2+4+8=15$ elements, that is one fixed point, one cycle of $2$ and three cycles of $4$. $\blacksquare$

The methods can now be compared by what one number costs.

**Analysis C3.3.2.2.21 (the cost of each method, TAOCP Section 3.2.2).** The times below are for MIX in units $u$, per number, and each includes the store of the new number.

Node: 3.2.2-analysis-cost · Lean: not yet stated

| Method | Program | Time per number |
|---|---|---|
| linear, $m=w$, with multiplication | Section 3.2.1.1 | $18u$ |
| linear, $a=B^2+1$, shift and add | Section 3.2.1.3 | $9u$ |
| additive, table of $5$ words | Program 3.2.2A | $10.4u$ |
| shuffle (Program 3.2.2-(14)) with the shift-and-add generator | Program 3.2.2-(14) | $17u$ |
| squaring modulo $M$ | not programmed | one multiplication and one division of numbers of $r$ bits |

The additive generator is the cheapest long-period method: it uses no multiplication, and its cost depends on $k$ only through the two wraps of the pointers. The shuffle adds $8u$ to its generator by the count above. The squaring generator pays a multiplication and a division of full-size numbers for each bit, which is the price of the proof that its output is hard to predict; the book puts the slowdown at a factor between $1000$ and $10^6$ against the fast methods.

### The exercises

Exercises 8 (the quadratic generator), 15 (the period of Algorithm 3.2.2M), 16 and 18 (the bit generator), 30 and 31 (the periods of $(7)$ and $(7')$) and 35 and 37 (the inversive generator) carry the theory that this chapter states or proves in part, so they are the ones that fill its gaps. Exercises 3 and 5 compare Algorithms 3.2.2M and 3.2.2B, and they are the best first test of the two run tables above. The rest follow the order of the table.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.2-1 | 12 | ▶ | informal | not yet stated | X2, Exercise 3.2.2-1 |
| 3.2.2-2 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.2-2 |
| 3.2.2-3 | 23 |  | K3 | not yet stated | X2, Exercise 3.2.2-3 |
| 3.2.2-4 | 00 |  | informal | not yet stated | X2, Exercise 3.2.2-4 |
| 3.2.2-5 | 20 | ▶ | informal | not yet stated | X2, Exercise 3.2.2-5 |
| 3.2.2-6 | 10 |  | informal | not yet stated | X2, Exercise 3.2.2-6 |
| 3.2.2-7 | 20 |  | K1 | not yet stated | X2, Exercise 3.2.2-7 |
| 3.2.2-8 | 39 | M | K1 | not yet stated | X2, Exercise 3.2.2-8 |
| 3.2.2-9 | 24 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.2-9 |
| 3.2.2-10 | 29 | M | K1 | not yet stated | X2, Exercise 3.2.2-10 |
| 3.2.2-11 | 36 | M | K1 | not yet stated | X2, Exercise 3.2.2-11 |
| 3.2.2-12 | 28 | ▶ M | K3 | not yet stated | X2, Exercise 3.2.2-12 |
| 3.2.2-13 | 20 | M | K1 | not yet stated | X2, Exercise 3.2.2-13 |
| 3.2.2-14 | 24 | M | K1 | not yet stated | X2, Exercise 3.2.2-14 |
| 3.2.2-15 | 27 | M | K1 | not yet stated | X2, Exercise 3.2.2-15 |
| 3.2.2-16 | 28 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.2-16 |
| 3.2.2-17 | 33 | M | K1 | not yet stated | X2, Exercise 3.2.2-17 |
| 3.2.2-18 | 22 | M | K1 | not yet stated | X2, Exercise 3.2.2-18 |
| 3.2.2-19 | 41 | M | K8 | not yet stated | X2, Exercise 3.2.2-19 |
| 3.2.2-20 | 40 | M | K8 | not yet stated | X2, Exercise 3.2.2-20 |
| 3.2.2-21 | 35 | M | K1 | not yet stated | X2, Exercise 3.2.2-21 |
| 3.2.2-22 | 24 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.2-22 |
| 3.2.2-23 | 20 | ▶ | informal | not yet stated | X2, Exercise 3.2.2-23 |
| 3.2.2-24 | 20 | M | K1 | not yet stated | X2, Exercise 3.2.2-24 |
| 3.2.2-25 | 26 |  | informal | not yet stated | X2, Exercise 3.2.2-25 |
| 3.2.2-26 | 48 | M | K9 | not yet stated | X2, Exercise 3.2.2-26 |
| 3.2.2-27 | 30 | M | K1 | not yet stated | X2, Exercise 3.2.2-27 |
| 3.2.2-28 | 40 |  | informal | not yet stated | X2, Exercise 3.2.2-28 |
| 3.2.2-29 | 40 | ▶ | K5 | not yet stated | X2, Exercise 3.2.2-29 |
| 3.2.2-30 | 37 | M | K1 | not yet stated | X2, Exercise 3.2.2-30 |
| 3.2.2-31 | 30 | M | K3 | not yet stated | X2, Exercise 3.2.2-31 |
| 3.2.2-32 | 21 | M | K3 | not yet stated | X2, Exercise 3.2.2-32 |
| 3.2.2-33 | 23 | ▶ M | K3 | not yet stated | X2, Exercise 3.2.2-33 |
| 3.2.2-34 | 25 | M | K1 | not yet stated | X2, Exercise 3.2.2-34 |
| 3.2.2-35 | 35 | HM | K3 | not yet stated | X2, Exercise 3.2.2-35 |
| 3.2.2-36 | 25 | M | K1 | not yet stated | X2, Exercise 3.2.2-36 |
| 3.2.2-37 | 32 | ▶ HM | K1 | not yet stated | X2, Exercise 3.2.2-37 |

### Lean

None of the results of this section has a Lean statement, so every claim above rests on the proofs and the hand computations in the text. A formal version would model the state of a linear recurrence as a vector of residues modulo $p$, the step as a linear map, and the period as the least positive $N$ with $T^Nv=v$. The part still missing is the link between this period and the order of $x$ modulo the characteristic polynomial, and that link is where the finite-field theory of P6 enters.

### Notes and history

The method $X_{n+1}=X_n(X_n+1) \bmod 2^e$ is due to R. R. Coveyou, the lag-$k$ recurrence to Green, Smith and Klem (1959) and the lags $(24,55)$ to Mitchell and Moore (1958). The multiplicative form $(7')$ is due to Marsaglia (1984), the shuffle of Algorithm 3.2.2M to MacLaren and Marsaglia (1965), Algorithm 3.2.2B to Bays and Durham (1976) and the inversive generator to Eichenauer and Lehn (1986). The idea of discarding numbers goes back to J. Todd and O. Taussky Todd (1956), and the scheme that uses $55$ numbers of every $500$ is due to Martin Lüscher (1994). Rule $(16)$ is due to Blum, Blum and Shub (1986), and rule $(17)$, the muddle-square method, to Leonid Levin; the proof that their bits are hard to predict is in Section 3.5. Lagged additive generators pass most of the tests of Section 3.3.2, but with small lags such as $(24,55)$ they fail two kinds of test: the birthday spacings test of Section 3.3.2, and random walk tests such as those of Vattulainen, Ala-Nissila and Kankaala, of which exercise 3.3.2-31 analyzes a simple case.

Three things are left to the exercises. The quadratic conditions and the period of Coveyou's sequence are exercises 3.2.2-8 and 3.2.2-9, and the exact period $2^{e-1}(2^k-1)$ of the additive generator is exercise 3.2.2-30, while the text proves only that it is a multiple of $2^k-1$. The criteria for the linear recurrence are proved for irreducible $f$ only.
