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
reviewed_by: []
---
## Recurrences, shuffling and hard generators

### Overview

Section 3.2.2 of TAOCP reviews the sources of random numbers that are not linear congruential. It opens with a warning: a good generator changed at random is usually a worse generator. It then gives the quadratic recurrence, the Fibonacci recurrences and the additive generator with lags $(24,55)$, the linear recurrences modulo a prime, the shift-register bit generator, the inversive generator, two ways of shuffling, the difference of two generators, the discarding of numbers, and the squaring generators whose randomness rests on the difficulty of factoring. The section uses the period theory of Section 3.2.1.2, the finite fields of P6 and the loops of Section 3.1.

### The ideas

**More memory, longer period.** A recurrence $X_{n+1}=f(X_n)$ on $m$ values has a period of at most $m$. A recurrence $X_n=f(X_{n-1},\ldots,X_{n-k})$ remembers $k$ values, so its state set has $m^k$ elements and its period can reach $m^k$. The additive and the linear recurrences below reach $2^{e-1}(2^k-1)$ and $p^k-1$.

**The state is a vector, the step is linear.** For a linear recurrence the state is a vector of $k$ residues and one step is a matrix. Over $\mathbb F_2$ or $\mathbb F_p$ the matrix acts as multiplication by $x$ in $\mathbb F_p[x]/(f)$. So the period is the order of $x$ modulo the characteristic polynomial $f$, and the period is maximal when $x$ is a primitive element. This one idea gives the additive generator, the linear recurrence and the shift register.

**Shuffling and combining change the order, not the values.** A shuffle outputs the numbers of a sequence in another order. The difference of two sequences makes new values from old ones. The period of the result divides the least common multiple of the periods of the parts, and in the cases that matter it equals it.

**Hard generators.** Squaring modulo a product of two primes gives a bit sequence that is as hard to predict as it is to factor the modulus. Section 3.5 gives the proof of this claim. Here only the cycle structure is proved.

### Definitions, results and proofs

**Definition C3.3.2.2.1 (the quadratic congruential generator, TAOCP eq. 3.2.2-(3)).** For a modulus $m$ and integers $d,a,c$, the quadratic generator is the sequence $X_{n+1}=(dX_n^2+aX_n+c) \bmod m$.

Node: 3.2.2-(3) · Lean: not yet stated

*Explanation.* With $d=0$ this is the linear method. The sequence is a loop of the function $x\mapsto dx^2+ax+c$ on $\{0,\ldots,m-1\}$, so Section 3.1 applies. The question is for which $(d,a,c)$ the loop has length $m$. The linear case answers it with Theorem 3.2.1.2A. The theorem below answers it for $m=2^k$.

*Example.* Take $m=16$, $d=2$, $a=3$, $c=1$. From $X_0=0$ the sequence is $0,1,6,11,4,13,10,7,8,9,14,3,12,5,2,15$ and then it returns to $0$: the period is $16$, checked by a program. Take $d=2$, $a=5$, $c=1$ instead: the sequence is $0,1,8,9$ and then $0$, the period is $4$.

**Theorem C3.3.2.2.2 (a quadratic generator of full period, TAOCP exercise 3.2.2-8, see Exercise 3.2.2-8).** Let $m=2^k$ with $k\ge2$. If $c$ is odd, $d$ is even and $a-1-d\equiv0 \pmod 4$, then the sequence $X_{n+1}=(dX_n^2+aX_n+c) \bmod m$ has period $m$ for every $X_0$. A program check shows that these three conditions are also necessary for $k=2,\ldots,5$. The handbook proves only the sufficiency.

Node: 3.2.2-thm-quadratic · Lean: not yet stated

*Explanation.* The three conditions say that $a-1$ and $d$ are even and agree modulo $4$, and that $c$ is odd. For $d=0$ they become the conditions of Theorem 3.2.1.2A for $m=2^k$. The point of the proof is that one step adds $c$ plus a multiple of $4$ whose size is controlled by binomial coefficients.

*Example.* The first example above has $c=1$, $d=2$ and $a-1-d=0$: it is covered, and it has period $16$. The second has $a-1-d=2$, which is not a multiple of $4$: the conditions fail, and the period is $4$. A program ran all triples $(d,a,c)$ modulo $4,8,16,32$ from $X_0=0$ and found that the period is $m$ exactly when the three conditions hold. The numbers of triples with full period are $4,32,256,2048$.

*Proof.* Write $d=2d'$ and $a-1-d=4t$. Then $f(x)=dx^2+ax+c=x+c+d\,x(x+1)+4tx$. Since $x(x+1)/2$ is an integer, $f(x)=x+c+4\varphi(x)$ with $\varphi(x)=d'\,x(x+1)/2+tx$ an integer for every integer $x$. Let $x_0,x_1,\ldots$ be integers with $x_{i+1}=f(x_i)$ and no reduction. Then
$$x_n-x_0=nc+4\sum_{i<n}\varphi(x_i).\tag{$*$}$$
Everything is an integer identity, so it holds modulo any power of $2$. The claim to prove by induction on $j\ge2$ is: for every integer start $x_0$ and every $n\ge0$, $x_n\equiv x_0 \pmod{2^j}$ if and only if $2^j\mid n$. The theorem is the case $j=k$ for the start $X_0$.

For $j=2$, equation $(*)$ gives $x_n-x_0\equiv nc \pmod 4$, and $c$ is odd, so $x_n\equiv x_0 \pmod 4$ iff $4\mid n$.

Let $j\ge2$ and assume the claim for $j$. Fix $x_0$. The terms $x_0,\ldots,x_{2^j-1}$ are distinct modulo $2^j$: if $x_i\equiv x_{i'} \pmod{2^j}$ with $i<i'$, the claim for the start $x_i$ gives $2^j\mid i'-i$, which is impossible for $0<i'-i<2^j$. So these $2^j$ terms are all the residues modulo $2^j$, each once. The value $\varphi(x) \bmod 2^{j-1}$ depends only on $x \bmod 2^j$, because $(x+2^j)(x+2^j+1)/2=x(x+1)/2+2^{j-1}(2x+2^j+1)$. Hence for $n=2^j$,
$$\sum_{i<2^j}\varphi(x_i)\equiv\sum_{x=0}^{2^j-1}\varphi(x)=d'\binom{2^j+1}{3}+t\,2^{j-1}(2^j-1)\pmod{2^{j-1}}.$$
The second term is a multiple of $2^{j-1}$. The first term is $d'\,2^{j-1}(2^{2j}-1)/3$ with $(2^{2j}-1)/3$ an integer, so it is a multiple of $2^{j-1}$ as well. So the sum is $\equiv0 \pmod{2^{j-1}}$, and $4\sum\equiv0 \pmod{2^{j+1}}$. By $(*)$, $x_{2^j}-x_0\equiv2^jc\equiv2^j \pmod{2^{j+1}}$, which is not $0$. So $x_{2^j}\not\equiv x_0 \pmod{2^{j+1}}$.

For $n=2^{j+1}$ the $2^{j+1}$ terms cover each residue modulo $2^j$ twice, so the sum is $\equiv0 \pmod{2^{j-1}}$ twice over, and $4\sum\equiv0 \pmod{2^{j+1}}$, while $nc\equiv0$. So $x_{2^{j+1}}\equiv x_0 \pmod{2^{j+1}}$. The same holds for every start, so $x_{n+2^{j+1}}\equiv x_n$ for all $n$: the sequence modulo $2^{j+1}$ has a period that divides $2^{j+1}$. If $x_n\equiv x_0 \pmod{2^{j+1}}$, then also modulo $2^j$, so $2^j\mid n$. Write $n=2^ju$. If $u$ were odd, the period $2^{j+1}$ would give $x_n\equiv x_{2^j}\not\equiv x_0 \pmod{2^{j+1}}$. So $u$ is even. Conversely a multiple of $2^{j+1}$ is a multiple of the period. So $x_n\equiv x_0 \pmod{2^{j+1}}$ iff $2^{j+1}\mid n$. $\blacksquare$

**Definition C3.3.2.2.3 (Coveyou's generator, TAOCP eq. 3.2.2-(4)).** For $m=2^e$ and $X_0\equiv2 \pmod 4$, the sequence is $X_{n+1}=X_n(X_n+1) \bmod 2^e$.

Node: 3.2.2-(4) · Lean: not yet stated

*Explanation.* The step has no addition of a constant and needs one multiplication of $X_n$ by $X_n+1$. Every term stays congruent to $2$ modulo $4$. The generator is a degenerate middle-square method, as the next fact shows, and unlike the middle-square method it has a long period.

*Example.* With $e=5$ and $X_0=2$: $2,6,10,14,18,22,26,30,2,\ldots$ since $2\cdot3=6$, $6\cdot7=42\equiv10$, $10\cdot11=110\equiv14$. The period is $8=2^{e-2}$. For $e=6$ the period is $16$, for $e=7$ it is $32$, for $e=8$ it is $64$ (checked by a program, for $X_0=2$ and $X_0=6$).

*Proof (period).* Write $X_n=4q_n+2$. Then $X_n(X_n+1)=16q_n^2+20q_n+6=4(4q_n^2+5q_n+1)+2$, so $q_{n+1}=4q_n^2+5q_n+1$, taken modulo $2^{e-2}$. This is a quadratic generator with $d=4$, $a=5$, $c=1$. The conditions of the theorem hold: $c$ is odd, $d$ is even and $a-1-d=0$. For $e\ge4$ the modulus $2^{e-2}$ is at least $4$, so the period of $q_n$ is $2^{e-2}$, and so is the period of $X_n$, since $X_n=4q_n+2$ determines $q_n$ modulo $2^{e-2}$. $\blacksquare$

*Proof (the middle-square link).* Let $Y_n=2^eX_n$ with $0\le X_n<2^e$, a number of $2e$ bits whose low $e$ bits are zero. Then $Y_n^2+2^eY_n=2^{2e}(X_n^2+X_n)$. Write $X_n(X_n+1)=2^eh+X_{n+1}$ with $0\le X_{n+1}<2^e$. The number is $2^{3e}h+2^{2e}X_{n+1}$. Its bits in positions $e$ to $3e-1$, the middle $2e$ bits, form $2^{e}X_{n+1}=Y_{n+1}$. For $e=6$ and $X_n=10$ a program confirms it: $10\cdot11=110=64+46$, $X_{n+1}=46$, and the middle $12$ bits of $Y_n^2+2^6Y_n$ read $46\cdot 64$. $\blacksquare$

**Definition C3.3.2.2.4 (Fibonacci and lag-$k$ recurrences, TAOCP eqs. 3.2.2-(5) and (6)).** The Fibonacci generator is $X_{n+1}=(X_n+X_{n-1}) \bmod m$. The lag generator with lag $k$ is $X_{n+1}=(X_n+X_{n-k}) \bmod m$.

Node: 3.2.2-(5) · Lean: not yet stated

*Explanation.* These generators keep $2$ and $k+1$ values. They are fast, since they have no multiplication. The Fibonacci generator fails the tests of Chapter 3.3, and it serves as a bad example. The state of the Fibonacci recurrence is a pair, so its period is at most $m^2$, and in practice it exceeds $m$.

*Example.* For $m=10$ and $(X_0,X_1)=(0,1)$ the terms are $0,1,1,2,3,5,8,3,1,4,5,9,\ldots$, and the pair $(0,1)$ comes back after $60$ steps. For $m=10$, lag $2$ and start $1,2,3$ the terms are $1,2,3,4,6,9,3,9,8,1,0,8,9,9,7$, since $X_{n+1}=X_n+X_{n-2}$.

**Definition C3.3.2.2.5 (the additive generator with lags $(l,k)$, TAOCP eq. 3.2.2-(7)).** Let $m=2^e$ be even and $0<l<k$. The additive generator is $X_n=(X_{n-l}+X_{n-k}) \bmod m$ for $n\ge k$, with $X_0,\ldots,X_{k-1}$ chosen freely and not all even. The pair $(24,55)$ is the classical choice.

Node: 3.2.2-(7) · Lean: not yet stated

*Explanation.* The bit sequence $b_n=X_n \bmod 2$ obeys $b_n=b_{n-l}+b_{n-k}$ over $\mathbb F_2$, so it is a linear recurrence of order $k$. The lags are chosen so that this recurrence has a long period.

*Example.* With $(l,k)=(2,5)$, $m=16$ and $X_0,\ldots,X_4=3,1,4,1,5$ the next terms are $4,6,8,7,13,11,3,3,10,0,5$: $X_5=X_3+X_0=1+3=4$, $X_6=X_4+X_1=5+1=6$, $X_7=X_5+X_2=4+4=8$.

**Theorem C3.3.2.2.6 (the period of the additive generator, TAOCP Section 3.2.2 and exercise 3.2.2-30).** Let $P(x)=x^k+x^{k-l}+1$ over $\mathbb F_2$. If its reciprocal $x^k+x^l+1$ is a primitive polynomial, then the bit sequence $b_n$ has period $2^k-1$ for every start that is not all even. Hence the period of $X_n$ modulo $2^e$ is a multiple of $2^k-1$. Exercise 3.2.2-30 of the book shows that the period is exactly $2^{e-1}(2^k-1)$. The handbook proves the multiple and checks the exact value on small cases.

Node: 3.2.2-thm-additive · Lean: not yet stated

*Explanation.* This is the reason for the lags. A polynomial of degree $k$ is primitive when $x$ generates the non-zero elements of the field with $2^k$ elements. The reciprocal of a primitive polynomial is primitive, so $P$ and its reciprocal are primitive together.

*Example.* For $(l,k)=(2,5)$ the polynomial is $x^5+x^3+1$, its reciprocal is $x^5+x^2+1$, and both are primitive. The bit sequence from $3,1,4,1,5$ is $1,1,0,1,1,\ldots$ and has period $31$. The measured periods of $X_n$ modulo $2,4,8,16$ are $31,62,124,248$, that is $2^{e-1}\cdot31$. For lags $(1,4)$ the polynomial $x^4+x^3+1$ is primitive, and the period modulo $16$ is $120=8\cdot15$. For the lags $(24,55)$, $(38,89)$ and $(30,127)$ of Table 3.2.2-table-1 a program checked that $x^k+x^l+1$ is primitive: for $k=55$ it computes $x^{2^{55}-1}=1$ and $x^{(2^{55}-1)/q}\ne1$ for the six primes $q\in\{23,31,89,881,3191,201961\}$ of $2^{55}-1$. For $k=89$ and $k=127$, $2^k-1$ is prime, so it is enough to check that $x^{2^k}\equiv x$.

*Proof.* The sequence $b$ satisfies $b_{n+k}=b_{n+k-l}+b_n$, whose characteristic polynomial is $P$. Let $V$ be the set of all sequences over $\mathbb F_2$ that satisfy this recurrence. A sequence of $V$ is determined by $k$ consecutive terms, so $V$ has $2^k$ elements. Let $T$ be the shift, $(Tb)_n=b_{n+1}$. It is linear and $P(T)=0$ on $V$. The polynomial $Q$, the reciprocal of $P$, is primitive, hence irreducible, and so is $P$. The minimal polynomial of $T$ divides $P$ and has a positive degree, so it equals $P$. So $F=\mathbb F_2[T]$ is a field with $2^k$ elements, and $V$ is a vector space over $F$ of size $2^k$, so of dimension $1$. For $b\neq0$ in $V$ and $N\ge1$, $T^Nb=b$ iff $(T^N-1)b=0$ iff $T^N=1$ in $F$. The order of $T$ in $F^\times$ is the order of a root of $P$, which is the inverse of a root of $Q$, and a primitive $Q$ has roots of order $2^k-1$. So $T^Nb=b$ iff $(2^k-1)\mid N$. Thus $b$ has period $2^k-1$. A start with some odd value gives $b\ne0$. The sequence $X_n$ reduces to $b_n$ modulo $2$, so the period of $b_n$ divides the period of $X_n$. $\blacksquare$

**Table (lags that give a long period modulo 2, TAOCP Table 3.2.2-1).** The pairs $(l,k)$ are $(24,55)$, $(38,89)$, $(37,100)$, $(30,127)$, $(83,258)$, $(107,378)$, $(273,607)$, $(1029,2281)$, $(576,3217)$, $(4187,9689)$, $(7083,19937)$, $(9739,23209)$. This is 12 pairs. The book gives each as a trinomial that is primitive modulo $2$.

Node: 3.2.2-table-1 · Lean: not yet stated

*Explanation.* The table is the output of a search for primitive trinomials. The handbook does not repeat the search. The check of three pairs is in the example of the previous theorem. The advice of the book is to take large lags, for instance $(30,127)$, so that the bias on blocks of $k$ values is small.

*Example.* To use $(38,89)$ the program keeps $89$ numbers, adds the number $38$ places back to the number $89$ places back, and the period modulo $2^e$ is $2^{e-1}(2^{89}-1)$ by the theorem above and exercise 3.2.2-30.

*Proof.* There is no theorem to prove: the entries are facts about polynomials. The handbook checked the three pairs named above, with the test of the example of the theorem, and did not check the other nine.

**Definition C3.3.2.2.7 (the multiplicative lagged generator, TAOCP eq. 3.2.2-(7')).** Let $4\mid m$. The generator is $X_n=(X_{n-l}X_{n-k}) \bmod m$, with all of $X_0,\ldots,X_{k-1}$ odd and not all congruent to $1$ modulo $4$.

Node: 3.2.2-(7') · Lean: not yet stated

*Explanation.* The product depends on every bit of both factors, so the high bits are mixed better than in the additive case. The second-lowest bit follows the same recurrence as the lowest bit of the additive generator.

*Example.* With $(l,k)=(2,5)$, $m=16$ and start $3,5,7,1,9$ the next terms are $3,13,5,13,13,7,9,3,5,7,3$. The value $t_n=((X_n-1)/2) \bmod 2$ gives $1,0,1,0,0,1,0,0,0,0,1,0,1,0,1,1$ and $t_n=t_{n-2}+t_{n-5} \pmod 2$ holds for $n=5,\ldots,15$.

*Proof.* For odd $x,y$ we have $xy-1=(x-1)(y-1)+(x-1)+(y-1)$, and $(x-1)(y-1)$ is a multiple of $4$. So $(xy-1)/2\equiv(x-1)/2+(y-1)/2 \pmod 2$. Applied to $X_n=X_{n-l}X_{n-k} \bmod m$ with $4\mid m$ it gives $t_n=t_{n-l}+t_{n-k}$. $\blacksquare$

**Theorem C3.3.2.2.8 (linear recurrences modulo a prime, TAOCP eqs. 3.2.2-(8) and (9)).** Let $p$ be prime and $X_n=(a_1X_{n-1}+\cdots+a_kX_{n-k}) \bmod p$ with $a_k\ne0$ and $(X_0,\ldots,X_{k-1})\neq0$. Let $f(x)=x^k-a_1x^{k-1}-\cdots-a_k$. (a) The period is $p^k-1$ for some start iff $f$ is primitive modulo $p$, that is, iff $f$ is irreducible and $x$ has order $p^k-1$ modulo $f$. Then every non-zero start has this period. (b) The number of primitive polynomials of degree $k$ modulo $p$ is $\varphi(p^k-1)/k$. (c) Let $r=(p^k-1)/(p-1)$. If $f$ is irreducible, then $f$ is primitive iff (i) $(-1)^{k+1}a_k$ is a primitive root modulo $p$ (for $p=2$ this holds always), and (iii) $x^{r/q} \bmod f$ has positive degree for every prime $q\mid r$. In that case also (ii) $x^r\equiv(-1)^{k+1}a_k \pmod f$ holds.

Node: 3.2.2-thm-linear · Lean: not yet stated

*Explanation.* This is the extension of Theorem 3.2.1.2B from $k=1$ to $k$ terms. Part (a) says the best period of $k$ terms is $p^k-1$, and (b) says that a random trial finds a good $f$ with probability about $\varphi(p^k-1)/(kp^k)$. Part (c) gives a test that needs $x^n \bmod f$, computed by repeated squaring (Section 4.6.2), and the prime factors of $r$. The book states (i) to (iii) for every $f$ and not only irreducible $f$. A program checked this stronger form: for every $f$ with $a_k\ne0$ it agrees with the measured period for $(p,k)=(5,2),(3,3),(7,2),(3,4),(5,3),(2,5)$ (no disagreement). The proof below assumes that $f$ is irreducible.

*Example.* Take $p=5$, $k=2$, $(a_1,a_2)=(1,3)$, so $f=x^2-x-3\equiv x^2+4x+2$. Then $r=6$ with primes $2$ and $3$. (i) $(-1)^{3}\cdot3\equiv2$, which is a primitive root modulo $5$ ($2,4,3,1$). (ii) $x^6\equiv2 \pmod f$. (iii) $x^3\equiv4x+3$ and $x^2\equiv x+3$ have degree $1$. So $f$ is primitive and the sequence $X_n=X_{n-1}+3X_{n-2}$ has period $24$. There are $\varphi(24)/2=4$ primitive polynomials modulo $5$ of degree $2$: $(a_1,a_2)\in\{(1,3),(2,2),(3,2),(4,3)\}$. Other counts that a program confirms: $4$ for $(p,k)=(3,3)$, $8$ for $(7,2)$, $2$ for $(2,4)$, $6$ for $(2,5)$, $8$ for $(3,4)$.

*Proof.* (a) Let $V$ be the set of sequences that satisfy the recurrence, $p^k$ sequences, and $T$ the shift. Assume the period of some $v\ne0$ is $p^k-1$. The orbit $\{T^iv\}$ then has $p^k-1$ distinct non-zero vectors, so it contains every non-zero vector of $V$. Since $a_k\ne0$, $T$ is injective. The minimal polynomial $g$ of $T$ divides $f$. The vectors $v,Tv,\ldots$ span $V$ of dimension $k$, so $\deg g\ge k$, and $g=f$. The map $\mathbb F_p[x]/(f)\to V$, $h\mapsto h(T)v$ is a bijection (injective by minimality of $f$, same size). The non-zero elements of the ring are the images of $x^i$, so each non-zero element is invertible. So the ring is a field, $f$ is irreducible, and $x$ generates its multiplicative group: $f$ is primitive. Conversely, if $f$ is primitive, $F=\mathbb F_p[x]/(f)$ is a field and $T$ acts as $x$. For $v\ne0$, $T^Nv=v$ iff $x^N=1$ iff $(p^k-1)\mid N$.

(b) Let $F$ have $p^k$ elements. A primitive polynomial is the minimal polynomial of a generator of $F^\times$, and $F^\times$ has $\varphi(p^k-1)$ generators. A primitive polynomial of degree $k$ has $k$ roots in $F$, and all are generators (they are the conjugates $\alpha^{p^i}$, of the same order since $\gcd(p^i,p^k-1)=1$). So the generators split into groups of $k$.

(c) Let $f$ be irreducible, $\alpha$ the class of $x$ and $N=p^k-1=r(p-1)$. The conjugates of $\alpha$ are $\alpha^{p^i}$, and their product is $\alpha^{1+p+\cdots+p^{k-1}}=\alpha^r$, which equals the constant term of $f$ times $(-1)^k$, that is $(-1)^{k+1}a_k=:g$. So $\alpha^r=g\in\mathbb F_p^\times$, which is (ii). The element $\alpha$ is primitive iff $\alpha^{N/q}\ne1$ for every prime $q\mid N$. For $q\mid(p-1)$: $\alpha^{N/q}=g^{(p-1)/q}$, and this is $\ne1$ for all such $q$ iff $g$ is a primitive root. For $q\mid r$: $\alpha^{N/q}=(\alpha^{r/q})^{p-1}$, and an element $y$ of $F$ with $y^{p-1}=1$ lies in $\mathbb F_p$, since the $p-1$ roots of $z^{p-1}-1$ are all in $\mathbb F_p$. So $\alpha^{N/q}=1$ iff $\alpha^{r/q}\in\mathbb F_p$ iff $x^{r/q}\bmod f$ is constant. Each prime $q$ of $N$ divides $p-1$ or $r$, so the two tests cover them all. $\blacksquare$

**Definition C3.3.2.2.9 (the shift-register bit generator, TAOCP eq. 3.2.2-(10)).** Let $f(x)=x^k+a_{1}x^{k-1}+\cdots+a_k$ be a polynomial over $\mathbb F_2$ and $A=(a_1\ldots a_k)_2$ its mask, so that the mask $(00101)_2$ stands for $x^5+x^2+1$. The state is a $k$-bit word $X$. One step doubles $X$. If the doubling lost a $1$ in the top place, the new word is combined with $A$ by the exclusive or. The output bit is the low bit of $X$.

Node: 3.2.2-(10) · Lean: not yet stated

*Explanation.* Doubling is multiplication by $x$. The top bit that leaves is the coefficient of $x^k$, and $x^k=a_1x^{k-1}+\cdots+a_k$ in $\mathbb F_2[x]/(f)$, so the exclusive or with $A$ performs the reduction. The state is the polynomial $X(x)$ of degree less than $k$, and $X_n=x^nX_0 \bmod f$.

*Example.* Take $k=5$, $A=00101$ and $X_0=00001$. The states are $00001$, $00010$, $00100$, $01000$, $10000$, then $00101$, $01010$, $10100$, $01101$, $11010$, $10001$, $00111$, and so on, the $31$ states of the period. The low bits give the sequence $1000010010110011111000110111010$ and then it repeats.

**Corollary C3.3.2.2.10 (the period and the windows, TAOCP Section 3.2.2 and exercise 3.2.2-16).** If $f$ is primitive, the states $X_n$ have period $2^k-1$ and run through all non-zero words. The output bits obey $b_{n+k}=a_1b_{n+k-1}+\cdots+a_kb_n$. Every block of $k$ consecutive bits of the period occurs exactly once, except the block of zeros.

Node: 3.2.2-cor-windows · Lean: not yet stated

*Explanation.* The windows of $k$ bits are the same as the states of a linear recurrence, so they are all different. For $k$ near $30$ or more the blocks look as independent as a generator can make them. Section 3.5 uses this.

*Example.* For $x^5+x^2+1$ the $31$ blocks of $5$ output bits that start at the positions $0,\ldots,30$ of the sequence above are all distinct, and none is $00000$ (checked by a program). The recurrence $b_{n+5}=b_{n+2}+b_n$ holds for $n=0,\ldots,25$.

*Proof.* The state after $n$ steps is $x^nX_0$ modulo $f$. When $f$ is primitive, $x$ has order $2^k-1$, so $X_n$ has period $2^k-1$ and $x^0,\ldots,x^{2^k-2}$ are all non-zero residues. The output bit is a linear function $L$ of the state, and $b_{n+k}=L(x^{n+k}X_0)$ with $x^k=a_1x^{k-1}+\cdots+a_k$, giving the recurrence. The window $(b_n,\ldots,b_{n+k-1})$ is a linear function of the state $s=x^nX_0$. It is injective: if the window is zero, the recurrence gives $b_{n+i}=L(x^is)=0$ for all $i\ge0$, so $L$ vanishes on $\mathbb F_2[x]s$, which is the whole field since $s\ne0$, and $L\ne0$ is a contradiction. So the $2^k-1$ different non-zero states give $2^k-1$ different non-zero windows. $\blacksquare$

**Definition C3.3.2.2.11 (the inversive congruential generator, TAOCP eq. 3.2.2-(12)).** Let $p$ be prime and $a\ne0$. The state set is $\{0,1,\ldots,p-1,\infty\}$, with $0^{-1}=\infty$, $\infty^{-1}=0$ and $x^{-1}$ the inverse modulo $p$ otherwise. The sequence is $X_{n+1}=(aX_n^{-1}+c)$ reduced modulo $p$, with $a\cdot\infty+c=\infty$.

Node: 3.2.2-(12) · Lean: not yet stated

*Explanation.* The map $x\mapsto (cx+a)/x$ is a fractional linear map with determinant $-a\ne0$, so it is a permutation of the $p+1$ points of the projective line. So every inversive sequence is purely periodic, with period at most $p+1$. A zero is followed by $\infty$, then by $c$. Exercise 3.2.2-35 of the book shows that many $(a,c)$ give the period $p+1$, and exercise 3.2.2-37 shows that the points have no lattice structure.

*Example.* Take $p=7$. For $(a,c)=(1,1)$ the sequence from $0$ is $0,\infty,1,2,\ldots$, since $1^{-1}+1=2$. A program found that $12$ of the $42$ pairs with $a\ne0$ give the period $p+1=8$ from $0$, among them $(1,1)$, $(1,3)$, $(2,2)$ and $(4,1)$. For $(a,c)=(2,1)$ the sequence is $0,\infty,1,3,4,5,0$, with period $6$.

*Proof (the permutation claim).* The map is $x\mapsto c+a/x$ on the projective line. Its inverse is $y\mapsto a/(y-c)$, again defined on the whole line with $y-c=0\mapsto\infty$ and $\infty\mapsto0$. A bijection on a finite set has only cycles, so the sequence is purely periodic. $\blacksquare$

### Algorithms and programs

**Algorithm C3.3.2.2.12 (the additive generator with a cyclic table, TAOCP Algorithm 3.2.2A).** Input: lags $(l,k)$, the modulus $m=2^e$ and the first $k$ terms. Output: $X_k,X_{k+1},\ldots$, one per call.

Node: Algorithm 3.2.2A · Lean: not yet stated

*The idea.* Keep the last $k$ values in a table of $k$ cells, used as a cycle. The new value $X_n$ replaces the oldest $X_{n-k}$, and the partner $X_{n-l}$ sits in another cell. Two pointers move through the table together. No cell moves.

*The steps.* The table is $Y[0..k-1]$. At the start the cell $Y[k-1-i]$ holds $X_i$, for $0\le i<k$. Time runs down the cells: the cell $r$ holds the oldest term $X_{n-k}$, and the term $X_{n-t}$ sits in the cell $(r+t) \bmod k$. Start with $r=k-1$ and $s=l-1$, which is the cell of $X_{n-l}$ for $n=k$.

1. Compute $Y[r]\leftarrow(Y[r]+Y[s]) \bmod m$ and output $Y[r]$.
2. Decrease $r$ and $s$ by $1$. If one is negative, set it to $k-1$.

*A worked run.* Let $m=10^5$, $(l,k)=(2,5)$ and $X_0,\ldots,X_4=70125,3894,99871,45006,81230$. The table starts as $Y=[81230,45006,99871,3894,70125]$ with $r=4$ and $s=1$.

| Call | $r$ | $s$ | Sum | Output | Table after the call |
|---|---|---|---|---|---|
| 1 | 4 | 1 | $70125+45006=115131$ | 15131 | 81230, 45006, 99871, 3894, 15131 |
| 2 | 3 | 0 | $3894+81230=85124$ | 85124 | 81230, 45006, 99871, 85124, 15131 |
| 3 | 2 | 4 | $99871+15131=115002$ | 15002 | 81230, 45006, 15002, 85124, 15131 |
| 4 | 1 | 3 | $45006+85124=130130$ | 30130 | 81230, 30130, 15002, 85124, 15131 |
| 5 | 0 | 2 | $81230+15002=96232$ | 96232 | 96232, 30130, 15002, 85124, 15131 |
| 6 | 4 | 1 | $15131+30130=45261$ | 45261 | 96232, 30130, 15002, 85124, 45261 |

These are $X_5,\ldots,X_{10}$, and each is $X_{n-2}+X_{n-5} \bmod10^5$ (a program checked the first seven outputs against the recurrence).

*Correctness.* Invariant: before the call that outputs $X_n$, the term $X_{n-t}$ sits in the cell $(r+t) \bmod k$ for $1\le t\le k$, and $s=(r+l) \bmod k$. At the start $n=k$, $r=k-1$ and the term $X_{k-t}$ sits in the cell $t-1=(k-1+t) \bmod k$, so the invariant holds, and $s=(k-1+l) \bmod k=l-1$. The call writes $X_n=X_{n-l}+X_{n-k}$ into the cell of $X_{n-k}$, which is the cell $r$. Then $n$ grows by $1$ and $r$ falls by $1$ modulo $k$. A term that was $X_{n-t}$ is now $X_{n'-(t+1)}$ and sits in the cell $(r+t) \bmod k=(r'+(t+1)) \bmod k$, as the invariant asks, and the new term $X_n=X_{n'-1}$ sits in the cell $r=(r'+1) \bmod k$. The pointer $s$ falls with $r$, so $s=(r+l) \bmod k$ stays true. The cells $r$ and $s$ differ, since $0<l<k$.

*Cost.* One addition and one table cell write per number, and a few index steps. The next section shows it in MIX.

**Program C3.3.2.2.13 (the additive generator in MIX, TAOCP Program 3.2.2A).** Input: the table `Y` of $k$ words in cells `Y+0` to `Y+k-1`, with index register $5$ holding $s$ and index register $6$ holding $r$. Output: rA holds the new number $X_n$. The code assumes that the rest of the program does not change registers $5$ and $6$. The constants in the code are $k=5$.

Node: Program 3.2.2A · Lean: not yet stated

*The idea.* The three data instructions are a load, an add and a store. The pointer updates end each with a test of the sign of the index register.

*The steps.*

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

*A worked run.* Take decimal MIX, $w=10^5$, with the table and the registers of the run above: `Y` $=[81230,45006,99871,3894,70125]$, rI5 $=1$, rI6 $=4$. Call 1: LDA gives $70125$, ADD $Y[1]=45006$ gives $115131$, which overflows, so rA $=15131$ and the overflow toggle is on; STA writes $15131$ into $Y[4]$; DEC5 gives rI5 $=0$ and J5NN jumps; DEC6 gives rI6 $=3$ and J6NN jumps. Call 2: rA $=3894+81230=85124$, no overflow; rI5 becomes $-1$, so ENT5 sets rI5 $=4$; rI6 becomes $2$. The outputs are those of the table above.

*Correctness.* The program is the algorithm: LDA, ADD and STA are the first step. The pair DEC and J..NN followed by ENT is the second step, with $k-1=4$. Since ADD keeps the low five bytes when the sum is too large, rA is $(Y[r]+Y[s]) \bmod w$.

*Cost.* LDA, ADD and STA take $2u$ each. DEC5 and DEC6 take $1u$ each, J5NN and J6NN $1u$ each, and each ENT takes $1u$ and runs once in every $5$ calls for each register. So a call takes $10u$ plus $2/k$ on average, $10.4u$ here. The step with a multiplication, the program of Section 3.2.1.3, takes $16u$ and the shift-and-add step $7u$.

**Algorithm C3.3.2.2.14 (shuffling one sequence with another, TAOCP Algorithm 3.2.2M).** Input: two generators of sequences $X_0,X_1,\ldots$ and $Y_0,Y_1,\ldots$ of numbers in $[0,m)$, with $m$ the modulus of $\langle Y_n\rangle$, and a table size $k$. Output: a new sequence.

Node: Algorithm 3.2.2M · Lean: not yet stated

*The idea.* A table of $k$ values of $X$ is the buffer. The $Y$ number picks a cell, the cell gives the output, and a fresh $X$ number takes its place.

*The steps.* Fill $V[0..k-1]$ with $X_0,\ldots,X_{k-1}$. To produce one output:

1. Take the next $X$ and the next $Y$.
2. Set $j\leftarrow\lfloor kY/m\rfloor$.
3. Output $V[j]$ and set $V[j]\leftarrow X$.

*A worked run.* Let $X_{n+1}=(9X_n+5) \bmod 16$ with $X_0=3$, and $Y_{n+1}=(13Y_n+7) \bmod 16$ with $Y_0=6$. The $X$ sequence is $3,0,5,2,7,4,9,6,11,8,\ldots$ and the $Y$ sequence is $6,5,8,15,10,9,12,3,\ldots$. Take $k=4$ and $V=[3,0,5,2]$.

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

The first 24 outputs are $0,7,5,2,9,11,6,3,13,15,10,4,1,3,14,8,5,7,2,12,9,11,6,0$.

*Correctness.* Invariant: $V$ always holds $k$ numbers that were produced by $\langle X_n\rangle$ and not yet output, and each number that $\langle X_n\rangle$ produced is output at most once. A step removes one cell and puts one new number in it, so the invariant holds. The index $j$ is in $[0,k)$ since $0\le Y<m$. Each output step costs one number of each sequence.

*Cost.* The cost is that of two generator steps, a multiplication and a floor, and two table accesses.

**Theorem C3.3.2.2.15 (the period of the output of Algorithm 3.2.2M, TAOCP Section 3.2.2 and exercise 3.2.2-15).** Let $\langle X_n\rangle$ be purely periodic with period $p$ and $\langle Y_n\rangle$ be purely periodic with period $q$, and let every value $0,\ldots,k-1$ occur as $\lfloor kY_n/m\rfloor$ in one period of $\langle Y_n\rangle$. Then the output sequence is eventually periodic, and its period divides $\operatorname{lcm}(p,q)$.

Node: 3.2.2-thm-shuffle · Lean: not yet stated

*Explanation.* The book states that the period is the lcm in most practical cases. The statement above proves the part that holds under the one assumption that every cell is hit. Sequences that are not independent can give a period that is a proper divisor, and a short period is possible if $X$ and $Y$ are related.

*Example.* Let $X_{n+1}=(9X_n+5) \bmod 16$, period $16$, from $3$. Let $Y_{n+1}=(4Y_n+1) \bmod 9$ from $2$, period $9$, which gives $\lfloor4Y/9\rfloor$ values $0,1,2,3$ all hit. With $k=4$ the output has period $144=\operatorname{lcm}(16,9)$ (found by a program). With $Y$ of the table above (period $16$ mod $16$) the period is $16$. With $Y_{n+1}=(5Y_n+1) \bmod 8$ from $0$, period $8$, and $m=8$, the period of the output is $16=\operatorname{lcm}(16,8)$.

*Proof.* Let $L=\operatorname{lcm}(p,q)$ and let $j_n=\lfloor kY_n/m\rfloor$. Both $\langle X_n\rangle$ and $\langle j_n\rangle$ have periods dividing $L$. The cell $j$ holds, after step $n$, the $X$ value of the last step $i\le n$ with $j_i=j$, or its initial content if there was no such step. After $n\ge L$ steps, each cell has been hit in the last $L$ steps by the assumption, since the last $L$ steps contain a full period of $\langle j_n\rangle$. So the table after step $n$ is determined by the values $X_i$ and $j_i$ for $n-L<i\le n$, and these are the same for $n$ and $n+L$. The output at step $n+1$ is the cell $j_{n+1}$ of that table. So the output at step $n+1+L$ equals the output at step $n+1$ for $n\ge L$. $\blacksquare$

**Algorithm C3.3.2.2.16 (shuffling by one sequence and a table, TAOCP Algorithm 3.2.2B).** Input: one generator $\langle X_n\rangle$ with modulus $m$ and a table size $k$. Output: a new sequence.

Node: Algorithm 3.2.2B · Lean: not yet stated

*The idea.* The last output also serves as the index of the next one, so one generator is enough.

*The steps.* Fill $V[0..k-1]$ with $X_0,\ldots,X_{k-1}$ and set $Y\leftarrow X_k$. To produce one output:

1. Set $j\leftarrow\lfloor kY/m\rfloor$.
2. Set $Y\leftarrow V[j]$ and output $Y$.
3. Set $V[j]$ to the next number of $\langle X_n\rangle$.

*A worked run.* Take $X_{n+1}=(9X_n+5) \bmod 16$ from $3$ again, with $k=4$. The start is $V=[3,0,5,2]$ and $Y=X_4=7$.

| Output no. | $j=\lfloor4Y/16\rfloor$ | Output | Next $X$ | $V$ after |
|---|---|---|---|---|
| 1 | 1 | 0 | 4 | 3, 4, 5, 2 |
| 2 | 0 | 3 | 9 | 9, 4, 5, 2 |
| 3 | 0 | 9 | 6 | 6, 4, 5, 2 |
| 4 | 2 | 5 | 11 | 6, 4, 11, 2 |
| 5 | 1 | 4 | 8 | 6, 8, 11, 2 |
| 6 | 2 | 11 | 13 | 6, 8, 13, 2 |
| 7 | 2 | 13 | 10 | 6, 8, 10, 2 |
| 8 | 1 | 8 | 15 | 6, 15, 10, 2 |

The 24 first outputs are $0,3,9,5,4,8,11,10,15,2,6,13,1,14,0,5,3,7,4,6,11,12,2,9$.

*Correctness.* Invariant: $V$ holds $k$ numbers produced by $\langle X_n\rangle$ and not yet output, $Y$ is the last output, and $0\le Y<m$. A step outputs one table value and replaces it by the next $X$. So all numbers of $\langle X_n\rangle$ leave the table in the order that the indices dictate, and every one of them is output once.

*Cost.* One generator step per output, plus a floor and two table accesses. Program 3.2.2-(14) below uses four instructions on top of the generator.

*Note on the period.* The state of the algorithm is $(V,Y,\text{the phase of }\langle X_n\rangle)$. So the output is eventually periodic. In the run above with $X$ of period $16$ and $k=4$ a program measured the output period $48$, which is three times the period of $\langle X_n\rangle$. No short formula is claimed.

**Program C3.3.2.2.17 (shuffling in MIX, TAOCP Program 3.2.2-(14)).** The table `V` has $B$ cells, where $B$ is the byte size, and the generator is $X\leftarrow(XB^2+X+1) \bmod w$ with $w=B^5$. The word `Y` holds the previous output. After the code the new output is in `Y`.

Node: 3.2.2-(14) · Lean: not yet stated

*The idea.* The top byte of $Y$ is a number in $[0,B)$, a ready index $j=\lfloor BY/w\rfloor$. The line `LD6 Y(1:1)` takes it with no arithmetic.

*The steps.*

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

*A worked run.* Take $B=100$ (the largest byte size that MIX allows) and so $w=10^{10}$, where a byte is a pair of digits. Let `Y` $=4381265907$, `X` $=1234567891$ and $V[43]=2718281828$. The top byte of `Y` is $43$, so rI6 $=43$ and rA $=2718281828$, which goes to `Y`. Next, rA $=1234567891$, shifted by two bytes (four digits): $5678910000$ (the digits $12\,34$ leave). INCA adds $1$, ADD adds $1234567891$: $5678910001+1234567891=6913477892$, with no overflow. So `X` $=6913477892$ and $V[43]=6913477892$. A direct computation gives $(1234567891\cdot10001+1) \bmod 10^{10}=6913477892$.

*Correctness.* The first three instructions perform the second step of the algorithm. The remaining ones compute $(XB^2+X+1) \bmod w$ as in the program of Section 3.2.1.3, and store it into `X` and `V[j]`.

*Cost.* The nine instructions take $2,2,2,2,2,1,2,2,2$ units, so $17u$ in all. The generator alone (LDA, SLA, INCA, ADD, STA) takes $9u$, so the shuffle adds $8u$: the LD6, the first LDA, the first STA and the last STA, $2u$ each.

**Definition C3.3.2.2.18 (the difference of two generators, TAOCP eq. 3.2.2-(15)).** For $0\le X_n<m$ and $0\le Y_n<m'\le m$, put $Z_n=(X_n-Y_n) \bmod m$.

Node: 3.2.2-(15) · Lean: not yet stated

*Explanation.* Unlike a shuffle, the difference makes values that neither input has. It keeps the jump-ahead property of linear generators. If $\langle X_n\rangle$ has period $p$ and $\langle Y_n\rangle$ has period $q$, then $Z_n$ has a period that divides $\operatorname{lcm}(p,q)$, since $Z_{n+L}=Z_n$ for $L=\operatorname{lcm}(p,q)$ when both inputs are purely periodic. Exercises 3.2.2-13 and 3.2.2-14 of the book give the exact period.

*Example.* Let $X_{n+1}=(9X_n+5) \bmod 16$ from $3$ (period $16$), $Y_{n+1}=(4Y_n+1) \bmod 9$ from $2$ (period $9$) and $m=16$. Then $Z_n$ begins $1,0,4,13,4,0,1,0,4,6,13,9$ and has period $144$ (found by a program).

**Definition C3.3.2.2.19 (discarding terms, TAOCP Section 3.2.2).** Choose $t\ge s$. Run a generator $t$ steps at a time, use the first $s$ numbers of each block and discard the other $t-s$. For $(7)$ the scheme with $s=55$ and $t=500$ is used in the book.

Node: 3.2.2-def-discard · Lean: not yet stated

*Explanation.* A step of $(7)$ maps the $55$ last values to the next $55$ values. Without discarding ($t=55$) the new vector is close to the old one. For larger $t$ the correlation between two consecutive used vectors falls. The price is a factor $t/s$ in time, and the factor is about $9$ for $(55,500)$.

*Example.* With $(l,k)=(2,5)$ and $t=12$, $s=5$ the outputs used are the terms $X_5,\ldots,X_9$, then $X_{17},\ldots,X_{21}$, then $X_{29},\ldots,X_{33}$: the used terms are $n$ with $(n-5) \bmod 12<5$. The factor is $12/5=2.4$.

**Definition C3.3.2.2.20 (the squaring generators, TAOCP eqs. 3.2.2-(16) and (17)).** Let $M=pq$ with primes $p\equiv q\equiv3 \pmod 4$, $X_0$ prime to $M$, and an $r$-bit mask $Z$ where $r$ is the number of bits of $M$. The sequence is $X_{n+1}=X_n^2 \bmod M$. The output bits are $B_n=X_n \bmod 2$ for $(16)$ and $B_n=(X_n\cdot Z) \bmod 2$, the parity of the number of common one bits, for $(17)$.

Node: 3.2.2-(16) · Lean: not yet stated

*Explanation.* The claim of the book is that, for random $X_0$, $Z$ and large $M$, no fast test tells these bits from random bits unless it also factors numbers of that size quickly. The proof is in Section 3.5. The part that is easy to prove is the cycle structure. When $X_0$ is a square of a unit, the sequence is purely periodic, since squaring permutes the squares.

*Example.* Take $M=77=7\cdot11$, both primes $\equiv3 \pmod4$. The squares of units modulo $77$ are $15$ numbers: $1,4,9,15,16,23,25,36,37,53,58,60,64,67,71$. The start $X_0=15$ gives $15,71,36,64,15,\ldots$ with period $4$, and the low bits $1,1,0,0,1,1,0,0$. The mask $Z=(0010110)_2$ gives $0,0,1,0,0,0,1,0$ on the first eight terms. The mask $(1010011)_2$ gives $0,1,0,1,0,1,0,1$.

*Proof (squaring permutes the squares).* The squares of units modulo a prime $p\equiv3 \pmod 4$ form a group $Q_p$ of order $(p-1)/2$, which is odd. In a group of odd order $s$, squaring is injective: $u^2=v^2$ gives $(uv^{-1})^2=1$, and an element of odd order whose square is $1$ is $1$. So squaring is a bijection of $Q_p$. By the Chinese remainder theorem the squares of units modulo $M$ are $Q_p\times Q_q$ and squaring acts on both factors, so it is a bijection there. For $M=77$ the group has $3\cdot5=15$ elements and is cyclic of order $15$. Squaring is then doubling in $\mathbb Z_{15}$. The elements of order $1,3,5,15$ lie on cycles of length $1,2,4,4$, since $\operatorname{ord}_1(2)=1$, $\operatorname{ord}_3(2)=2$, $\operatorname{ord}_5(2)=4$, $\operatorname{ord}_{15}(2)=4$. The cycles are $1+2+4+8=15$ elements: one fixed point, one cycle of $2$ and three cycles of $4$. $\blacksquare$

**Analysis C3.3.2.2.21 (the cost of each method, TAOCP Section 3.2.2).** The times below are for MIX in units $u$, per number.

Node: 3.2.2-analysis-cost · Lean: not yet stated

| Method | Program | Time per number |
|---|---|---|
| linear, $m=w$, with multiplication | Section 3.2.1.1 | $16u$ |
| linear, $a=B^2+1$, shift and add | Section 3.2.1.3 | $7u$ |
| additive, table of $5$ words | Program 3.2.2A | $10.4u$ |
| shuffle (Program 3.2.2-(14)) with the shift-and-add generator | Program 3.2.2-(14) | $17u$ |
| squaring modulo $M$ | not programmed | one multiplication and one division of numbers of $r$ bits |

*Explanation.* The additive generator is the cheapest long-period method: it uses no multiplication and the cost does not depend on $k$ except through the two wraps. The squaring generator pays a multiplication and a division of full-size numbers for each bit. The factor of $1000$ to $10^6$ mentioned in the book is that cost. The shuffle adds $8u$ to its generator by the count in the program above.

### The exercises

The table lists the 37 exercises of Section 3.2.2.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.2-1 | 12 | ▶ | informal | not yet stated | X2, Exercise 3.2.2-1 |
| 3.2.2-2 | 20 | M | K1 | not yet stated | X2, Exercise 3.2.2-2 |
| 3.2.2-3 | 23 |  | K3 | not yet stated | X2, Exercise 3.2.2-3 |
| 3.2.2-4 | 10 |  | informal | not yet stated | X2, Exercise 3.2.2-4 |
| 3.2.2-5 | 20 | ▶ | informal | not yet stated | X2, Exercise 3.2.2-5 |
| 3.2.2-6 | 10 |  | informal | not yet stated | X2, Exercise 3.2.2-6 |
| 3.2.2-7 | 20 |  | K1 | not yet stated | X2, Exercise 3.2.2-7 |
| 3.2.2-8 | 39 | M | K1 | not yet stated | X2, Exercise 3.2.2-8 |
| 3.2.2-9 | 24 | M | K1 | not yet stated | X2, Exercise 3.2.2-9 |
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
| 3.2.2-23 | 20 |  | informal | not yet stated | X2, Exercise 3.2.2-23 |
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

Do the exercises in the order of the table. Exercises 8 (the quadratic generator), 15 (the period of Algorithm 3.2.2M), 16 and 18 (the bit generator), 30 and 31 (the periods of $(7)$ and $(7')$) and 35 and 37 (the inversive generator) carry the theory that this chapter proves in part. Exercises 3 and 5 compare Algorithms 3.2.2M and 3.2.2B and are the best first test of the two run tables above.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section. A Lean model of the linear recurrence states the shift as a linear map on `Fin k → ZMod p` and the period as the least positive $N$ with $T^N v=v$. The link between the order of $x$ modulo $f$ and the period of the shift is not in Lean yet. Nothing of this section is stated in Lean yet.

### Notes and history

The book credits the quadratic method with $m=2^e$ to Coveyou, the lags $(24,55)$ to Mitchell and Moore (1958), the shuffle of Algorithm 3.2.2M to MacLaren and Marsaglia, Algorithm 3.2.2B to Bays and Durham, the discarding of terms to Lüscher, and the inversive generator to Eichenauer and Lehn. The squaring generators are credited to Blum, Blum and Shub. The proof that their bits are hard to predict is in Section 3.5. The book also records that lagged Fibonacci generators fail a simple random walk test (exercise 3.3.2-31). A later section of this volume returns to it.

The handbook proves the sufficiency of the quadratic conditions and not their necessity. It proves that the period of the additive generator is a multiple of $2^k-1$, and not the exact value $2^{e-1}(2^k-1)$, which exercise 3.2.2-30 gives. It proves the criteria of the linear recurrence test for irreducible $f$, and it checked the full criteria by program on small $(p,k)$.
