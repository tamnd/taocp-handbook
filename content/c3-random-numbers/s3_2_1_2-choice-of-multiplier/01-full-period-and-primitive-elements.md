---
title: Full period and primitive elements
follows: "3.2.1.2"
nodes: [Theorem 3.2.1.2A, Lemma 3.2.1.2P, Lemma 3.2.1.2Q, Lemma 3.2.1.2R, 3.2.1.2-def-lambda, Theorem 3.2.1.2B, Theorem 3.2.1.2C, 3.2.1.2-(9), Theorem 3.2.1.2D]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C3.2.1, C3.2.1.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Full period and primitive elements

### Overview

A long period is the first thing a generator needs. The period of a linear congruential sequence cannot pass $m$, and Theorem 3.2.1.2A says exactly when it equals $m$. Its proof rests on the exact power of a prime $p$ in $a^n-1$, which Lemma 3.2.1.2P and Lemma 3.2.1.2R compute. When $c=0$ the value $0$ must be avoided and the best period is smaller: Theorem 3.2.1.2B gives it as the Carmichael number $\lambda(m)$, and Theorems 3.2.1.2C and 3.2.1.2D say which multipliers reach it. The reader needs the sequence and its jump formula from Section 3.2.1 and the facts of P6 on orders and on a primitive root modulo a prime.

### The ideas

The sequence $X_{n+1}=(aX_n+c) \bmod m$ has $m$ possible values, so it repeats within $m$ steps, and a period of $m$ is the most that can be asked. It is not enough: $a=c=1$ gives period $m$ and the useless sequence $0,1,2,\ldots$. So a full period is a necessary property of a good generator and not a sufficient one, and the question is which $a$ and $c$ achieve it.

Write $f(x)=(ax+c) \bmod m$. A full period means that $f$ is a permutation of $\{0,\ldots,m-1\}$ with a single cycle. Reducing mod a divisor $d$ of $m$ gives the map $x\mapsto(ax+c) \bmod d$ (Theorem C3.3.2.1.1.3), which must then also be a single cycle, of length $d$. A cycle of length $d\ge2$ has no fixed point, and for $d\ge3$ its square is not the identity. These two facts, applied to $d=p$ and $d=4$, force the three conditions of the theorem.

For the converse the main tool is the exact power of $p$ in $a^n-1$. If $p$ divides $a-1$, and $p$ is odd or $4$ divides $a-1$, then $p$ divides $a^n-1$ exactly as often as $p$ divides $(a-1)n$. Hence $(a^n-1)/(a-1)$ is divisible by $p^e$ if and only if $p^e\mid n$, and the sequence mod $p^e$ first returns to its start at $n=p^e$.

For $c=0$ the sequence is $a^nX_0 \bmod m$. Since $0$ maps to itself, $X_0$ must be prime to $m$, and the period is then the order of $a$ modulo $m$. The best case is an element of the largest possible order, a primitive element.

### Definitions, results and proofs

The first lemma is the engine of the exact power: raising $x$ to the $p$th power raises the exponent of $p$ in $x-1$ by one, and only by one.

**Lemma C3.3.2.1.2.1 (the lift of a power, TAOCP Lemma 3.2.1.2P).** Let $p$ be a prime and $x$ an integer with $x\equiv1 \pmod p$ and $x\ne1$. If $p=2$ assume also $x\equiv1 \pmod 4$. Let $r\ge1$ be the exponent of $p$ in $x-1$. Then the exponent of $p$ in $x^p-1$ is exactly $r+1$.

Node: Lemma 3.2.1.2P · Lean: not yet stated

The condition $x\equiv1 \pmod 4$ for $p=2$ cannot be dropped: $x=3$ has $x-1=2$ and $x^2-1=8$, so the exponent jumps by two. For $p=3$ and $x=7$, $x-1=6$ has exponent $1$ and $7^3-1=342=2\cdot3^2\cdot19$ has exponent $2$. For $p=2$ and $x=5$, the number $5-1=4$ has exponent $2$, $5^2-1=24=2^3\cdot3$ has exponent $3$, and $5^4-1=624=2^4\cdot39$ has exponent $4$.

The proof expands $(1+up^r)^p$ and shows that every term after the second is divisible by a higher power of $p$ than the second.

*Proof.* Write $x=1+up^r$ with $p\nmid u$. The binomial formula gives $x^p=1+up^{r+1}+\sum_{k=2}^{p}\binom pk u^kp^{kr}$. For $2\le k\le p-1$ the coefficient $\binom pk$ is a multiple of $p$, so the term is divisible by $p^{1+kr}$ and $1+kr\ge1+2r\ge r+2$. The term $k=p$ is $u^pp^{pr}$, and $pr\ge r+2$ holds when $(p-1)r\ge2$. This is true for $p\ge3$ since $r\ge1$, and for $p=2$ since $r\ge2$. So $x^p\equiv1+up^{r+1} \pmod{p^{r+2}}$, and $p\nmid u$. $\blacksquare$

The modulus $m$ is a product of prime powers, and the sequence mod $m$ is assembled from the sequences mod those powers. The next lemma says how.

**Lemma C3.3.2.1.2.2 (periods of coprime parts, TAOCP Lemma 3.2.1.2Q).** Let $m=m_1m_2$ with $\gcd(m_1,m_2)=1$ and $\gcd(a,m)=1$. The period of the sequence mod $m$ is the least common multiple of the periods of the sequences mod $m_1$ and mod $m_2$ with the same $a$, $c$ and the starting value reduced.

Node: Lemma 3.2.1.2Q · Lean: not yet stated

A sequence mod $m$ is a pair of sequences, one mod $m_1$ and one mod $m_2$, and the pair returns to its start when both components do. For a prime factorization $m=p_1^{e_1}\cdots p_t^{e_t}$, repeating the lemma gives the period as the lcm of the $t$ periods mod $p_j^{e_j}$. The lemma in the book needs no condition on $a$, since it speaks of the length of the final cycle of any sequence; the form here keeps $\gcd(a,m)=1$ so that the sequences are purely periodic and the proof stays short.

Take $m=15$, $a=4$, $c=1$, $X_0=0$. Mod $3$ the rule is $x\mapsto(x+1) \bmod 3$ with period $3$, and mod $5$ it is $x\mapsto(4x+1) \bmod 5$ with orbit $0,1,0,\ldots$ and period $2$. So the period mod $15$ is $\operatorname{lcm}(3,2)=6$, and a direct run gives $0,1,5,6,10,11,0$, six steps. A second case, $a=7$, $c=2$, $X_0=1$ has periods $3$ (mod 3) and $4$ (mod 5), and the period mod $15$ is $12$.

*Proof.* The sequence is purely periodic since $\gcd(a,m)=1$ (the pure periodicity theorem of Section 3.2.1). So $X_n=X_0$ if and only if the period divides $n$, and the same holds for the two reduced sequences. By the Chinese remainder theorem, $X_n=X_0$ if and only if $X_n\equiv X_0$ mod $m_1$ and mod $m_2$. That is, the period of $X$ divides $n$ if and only if both $\lambda_1\mid n$ and $\lambda_2\mid n$, or $\operatorname{lcm}(\lambda_1,\lambda_2)\mid n$. The least such positive $n$ is the period, and it equals the lcm. $\blacksquare$

With these two lemmas the sequence mod a prime power can be studied alone. The question is when the sum $S_n=(a^n-1)/(a-1)$ first becomes divisible by $p^e$.

**Lemma C3.3.2.1.2.3 (the first zero of $(a^n-1)/(a-1)$, TAOCP Lemma 3.2.1.2R).** Let $p$ be a prime and $e\ge1$, with $e\ge2$ when $p=2$. Let $a\ge2$ and $S_n=1+a+\cdots+a^{n-1}=(a^n-1)/(a-1)$. The least positive $n$ with $S_n\equiv0 \pmod{p^e}$ exists and equals $p^e$ if and only if $a\equiv1 \pmod p$ for $p>2$, or $a\equiv1 \pmod 4$ for $p=2$.

Node: Lemma 3.2.1.2R · Lean: `TAOCP.S3_2_1_2.geomS_pow_dvd_iff`, `TAOCP.S3_2_1_2.geomS_dvd_iff`

For such an $a$ the exponent of $p$ in $S_n$ is the exponent of $p$ in $n$, so $S_n$ is a multiple of $p^e$ if and only if $p^e\mid n$. Theorem 3.2.1.2A is built on this. Without the condition the first zero comes earlier or never. For $p=3$, $e=2$ and $a=7$ the values $S_n \bmod 9$ for $n=1,\ldots,9$ are $1,8,3,4,2,6,7,5,0$, and the first zero is at $n=9$. For $a=2$, which is not $\equiv1 \bmod3$, they are $1,3,7,6,4,0,1,3,7$, and the first zero is at $n=6$. For $p=2$, $e=3$, the multiplier $a=5\equiv1 \pmod 4$ has its first zero of $S_n \bmod 8$ at $n=8$, while $a=3$ has $S_1,\ldots,S_4=1,4,13,40$, so $S_4\equiv0 \pmod 8$ and the first zero is at $n=4$.

The proof has two halves. When the condition holds, Lemma 3.2.1.2P gives the exact exponent; when it fails, Fermat's theorem (for odd $p$) or a short calculation (for $p=2$) produces an earlier zero.

*Proof.* Assume the condition. Let $b=a-1\ne0$ and $v$ the exponent of $p$. The first claim is $v(a^n-1)=v(b)+v(n)$ for all $n\ge1$. Write $n=p^kn'$ with $p\nmid n'$. By Lemma 3.2.1.2P and induction on $k$, $v(a^{p^k}-1)=v(b)+k$; the hypotheses of that lemma persist because $a^{p^k}\equiv1$ mod $p$ (and mod 4 for $p=2$). Let $y=a^{p^k}$, so $y\equiv1 \pmod p$. Then $(y^{n'}-1)/(y-1)=1+y+\cdots+y^{n'-1}\equiv n'\not\equiv0 \pmod p$. So $v(y^{n'}-1)=v(y-1)$, and $v(a^n-1)=v(b)+k$. Divide by $b$: $v(S_n)=v(n)$. Hence $S_n\equiv0 \pmod{p^e}$ if and only if $p^e\mid n$, and the least such $n$ is $p^e$.

Conversely suppose $p>2$ and $p\nmid a-1$. If $p\mid a$ then $S_n\equiv1 \pmod p$ and there is no zero. Otherwise $S_n\equiv0 \pmod{p^e}$ implies $a^n\equiv1 \pmod p^e$, since $a-1$ is a unit mod $p$. If the least such $n$ were $p^e$, then $a^{p^e}\equiv1 \pmod p$, and Fermat's little theorem gives $a^{p^e}\equiv a \pmod p$, so $a\equiv1$, a contradiction. For $p=2$, $e\ge2$, $a\equiv3 \pmod 4$ ($a$ odd): $a^2\equiv1 \pmod 8$, so $v(a^2-1)\ge3$ and by Lemma 3.2.1.2P repeatedly $v(a^{2^k}-1)\ge k+2$. Then $v(S_{2^{e-1}})\ge(e+1)-1=e$, since $v(a-1)=1$. So the first zero is at most $2^{e-1}<2^e$. For $a$ even, $S_n$ is odd and there is no zero. $\blacksquare$

Now the three conditions can be proved necessary and sufficient.

**Theorem C3.3.2.1.2.4 (full period, TAOCP Theorem 3.2.1.2A).** The sequence $X_{n+1}=(aX_n+c) \bmod m$ with $0\le a,c,X_0<m$ has period $m$ if and only if three conditions hold: (i) $c$ is prime to $m$; (ii) $b=a-1$ is a multiple of every prime that divides $m$; (iii) $b$ is a multiple of $4$ if $4\mid m$. When they hold, the period is $m$ for every $X_0$.

Node: Theorem 3.2.1.2A · Lean: `TAOCP.S3_2_1_2.theoremA`, `TAOCP.S3_2_1_2.lcgPeriod_eq_of_conditions`

The conditions are easy to test, and they leave room for many multipliers only when some prime divides $m$ to a high power. If $m$ is squarefree and odd, (ii) forces $a\equiv1 \pmod m$ and so $a=1$, the useless case. For $m=3^e$ the conditions are $a\equiv1 \pmod 3$ and $c$ not a multiple of $3$.

For $m=90=2\cdot3^2\cdot5$ the conditions are $c$ prime to $90$ and $a\equiv1 \pmod{30}$. Take $a=31$, $c=7$. From $X_0=5$ the sequence starts $5, 72, 79, 26, 3, 10, 47, 24, 31, 68, 45, 52,\ldots$ and the period is $90$; from $X_0=0$ it is also $90$. Two failures show that each condition is needed. For $m=12$ the only multiplier is $a=1$, since $a\equiv1 \pmod 4$ and $\pmod 3$. The choice $a=7$, $c=5$ satisfies (i) and (ii) but not (iii): from $X_0=0$ the sequence is $0,5,4,9,8,1,0,\ldots$ with period $6$, since $7\not\equiv1 \pmod 4$. Likewise for $m=16$, $a=7$, $c=3$ the period is $4$, while $a=5$, $c=3$ gives $16$.

Sufficiency reduces the claim to Lemma 3.2.1.2R prime power by prime power. Necessity uses only the single-cycle picture of the ideas: a fixed point or a square equal to the identity would be impossible in a cycle of length $p$ or $4$.

*Proof.* Sufficiency. Assume (i) to (iii). Then $a$ is prime to $m$, since every prime of $m$ divides $a-1$. Let $p^e$ be a prime power exactly dividing $m$. The sequence mod $p^e$ obeys $X_n\equiv a^nX_0+cS_n$. So $X_n\equiv X_0 \pmod{p^e}$ if and only if $(a^n-1)X_0+cS_n\equiv0$, that is $S_n(bX_0+c)\equiv0$. Now $bX_0+c\equiv c\not\equiv0 \pmod p$ by (i) and (ii), so $bX_0+c$ is a unit mod $p^e$, and the condition is $S_n\equiv0 \pmod{p^e}$. For $a=1$ this is $n\equiv0 \pmod{p^e}$ directly. For $p^e=2$ and $a$ odd, $S_1=1$ and $S_2=1+a$ is even, so the least $n$ is $2$. For $a\ge2$ and $p^e\ne2$ Lemma 3.2.1.2R applies: $p$ divides $a-1$, and if $p=2$ and $e\ge2$ then $4\mid m$, so $4\mid a-1$ by (iii). So the least $n$ is $p^e$, and the period mod $p^e$ is $p^e$. By Lemma 3.2.1.2Q, repeated, the period mod $m$ is $\operatorname{lcm}$ of the prime powers, which is $m$.

Necessity. Let the period be $m$. The values $X_0,\ldots,X_{m-1}$ are distinct, so they are all residues. Fix a divisor $d\ge2$ of $m$ and let $f_d(x)=(ax+c) \bmod d$. The reduced sequence visits all $d$ residues, and it is purely periodic, so $f_d$ is one cycle of length $d$. A cycle of length $d\ge2$ has no fixed point. Take $d=p$ prime. If $p\nmid a-1$, then $(a-1)x\equiv-c$ has a solution mod $p$, a fixed point. So $p\mid a-1$ (this is (ii)). Then $f_p(x)=x+c$ has a fixed point if $p\mid c$, so $p\nmid c$ (this is (i)). Take $d=4$ with $4\mid m$. By (ii), $a$ is odd. If $a\equiv3 \pmod 4$ then $f_4(f_4(x))=a^2x+(a+1)c\equiv x \pmod 4$, so $f_4^2$ is the identity. In a single cycle of length $4$ the square moves every point. This is a contradiction, so $a\equiv1 \pmod 4$ (this is (iii)). $\blacksquare$

For $c=0$ the picture changes: the period is an order, and the largest possible order needs a name.

**Definition C3.3.2.1.2.5 (order, primitive element, Carmichael number, TAOCP Section 3.2.1.2).** For $a$ prime to $m$ the order of $a$ modulo $m$ is the least $k\ge1$ with $a^k\equiv1 \pmod m$. The number $\lambda(m)$ is the largest order that occurs among the $a$ prime to $m$. An element of order $\lambda(m)$ is a primitive element mod $m$.

Node: 3.2.1.2-def-lambda · Lean: not yet stated

The sequence $a^n \bmod m$ cycles with the order of $a$, and $\lambda(m)$ is the best cycle that a multiplicative generator can have. The order of every $a$ divides $\lambda(m)$: orders mod $m$ are the orders of elements of a finite abelian group, and in such a group the maximal order is a multiple of all the orders. Mod $7$ the orders of $1,\ldots,6$ are $1,3,6,3,6,2$, so $\lambda(7)=6$ and the primitive elements are $3$ and $5$. Mod $16$ the orders of $3,5,7,9,11,13,15$ are $4,4,2,2,4,4,2$, so $\lambda(16)=4$, and mod $9$ the orders of $2,4,5,7,8$ are $6,3,6,3,2$, so $\lambda(9)=6$.

To compute $\lambda(m)$ and to find primitive elements, one needs the answer for a prime power first.

**Theorem C3.3.2.1.2.6 (primitive elements of a prime power, TAOCP Theorem 3.2.1.2C).** Let $a$ be prime to $p$. Put $\ell(2)=1$, $\ell(4)=2$, $\ell(2^e)=2^{e-2}$ for $e\ge3$, and $\ell(p^e)=p^{e-1}(p-1)$ for odd $p$. Then every $a$ prime to $p$ has order dividing $\ell(p^e)$ mod $p^e$. The order equals $\ell(p^e)$ in exactly these cases. For $p=2$: $e=1$ and $a$ odd; $e=2$ and $a\equiv3 \pmod 4$; $e=3$ and $a\bmod8\in\{3,5,7\}$; $e\ge4$ and $a\bmod8\in\{3,5\}$. For odd $p$: $a$ has order $p-1$ mod $p$ and, when $e\ge2$, $a^{p-1}\not\equiv1 \pmod{p^2}$.

Node: Theorem 3.2.1.2C · Lean: not yet stated

The test for a power of an odd prime is a test mod $p$ plus one more test mod $p^2$. The test mod $p$ needs the factorization of $p-1$: $a$ is primitive mod $p$ if $a^{(p-1)/q}\not\equiv1$ for each prime $q\mid p-1$. For powers of $2$ the test is the residue of $a$ mod $8$.

The extra test mod $p^2$ cannot be dropped. Mod $25$, $a=2$ has $2^4=16\not\equiv1$, so it is primitive mod $25$, with order $20$. The element $7\equiv2 \pmod 5$ is primitive mod $5$, but $7^4=2401\equiv1 \pmod{25}$, so its order mod $25$ is $4$, not $20$. Mod $32$ the elements of order $8$ are $3,5,11,13,19,21,27,29$, which are exactly the odd numbers with $a\bmod8\in\{3,5\}$. Mod $49$, $10$ has order $6$ mod $7$ and $10^6\equiv8 \pmod{49}$, so it has order $42$.

For powers of $2$ the proof follows the exponent of $2$ in $a^{2^k}-1$ with Lemma 3.2.1.2P, and for odd $p$ it does the same with $y=a^{p-1}$.

*Proof.* Powers of two. For $e=1,2$ and $3$ the claim is a direct table (odd $a$ mod $8$ has $a^2\equiv1$). Let $e\ge4$ and $a$ odd. If $a\equiv3,5 \pmod 8$ then $a^2\equiv9\equiv8+1 \pmod{16}$, so $v(a^2-1)=3$, and Lemma 3.2.1.2P gives $v(a^{2^k}-1)=k+2$ for $k\ge1$. So $a^{2^k}\equiv1 \pmod{2^e}$ if and only if $k\ge e-2$, and the order is $2^{e-2}$. If $a\equiv1,7 \pmod 8$ then $a^2\equiv1 \pmod{16}$, so $v(a^{2^k}-1)\ge k+3$, and $a^{2^{e-3}}\equiv1 \pmod{2^e}$: the order is at most $2^{e-3}$. In all cases the order divides $2^{e-2}$.

Odd $p$. Euler's theorem gives $a^{p^{e-1}(p-1)}\equiv1 \pmod{p^e}$, so the order divides $\ell(p^e)$. Let $a$ have order $p-1$ mod $p$ and, for $e\ge2$, $a^{p-1}\not\equiv1 \pmod{p^2}$. For $e=1$ the order is $p-1=\ell(p)$ by assumption, so let $e\ge2$. Put $y=a^{p-1}$. Then $v(y-1)=1$ and Lemma 3.2.1.2P gives $v(y^s-1)=1+v(s)$ for all $s\ge1$ (for $s$ with $p\nmid s$ use the sum argument of Lemma 3.2.1.2R). The order $t$ of $a$ mod $p^e$ is a multiple of $p-1$, the order mod $p$. Write $t=(p-1)s$. Then $y^s\equiv1 \pmod{p^e}$, so $1+v(s)\ge e$ and $p^{e-1}\mid s$. So $t\ge(p-1)p^{e-1}$ and $t=\ell(p^e)$. Conversely, if $a$ has order $\ell(p^e)$ mod $p^e$, then $a^{t}\equiv1 \pmod p$ for the order $t$ mod $p$, so $a^{tp^{e-1}}\equiv1 \pmod{p^e}$ and $t p^{e-1}\ge\ell(p^e)$ forces $t=p-1$. If $e\ge2$ and $a^{p-1}\equiv1 \pmod{p^2}$, then Lemma 3.2.1.2P (applied $e-2$ times, to a number whose exponent is at least 2) gives $a^{(p-1)p^{e-2}}\equiv1 \pmod{p^e}$, again smaller than $\ell(p^e)$. $\blacksquare$

Theorem 3.2.1.2C determines the largest order for one prime power. The Carmichael number of a general modulus combines these by a least common multiple.

**Equation (the values of $\lambda$, TAOCP eq. 3.2.1.2-(9)).** $\lambda(p^e)=\ell(p^e)$ as in Theorem 3.2.1.2C, and for $m=p_1^{e_1}\cdots p_t^{e_t}$, $\lambda(m)=\operatorname{lcm}(\lambda(p_1^{e_1}),\ldots,\lambda(p_t^{e_t}))$.

Node: 3.2.1.2-(9) · Lean: not yet stated

The orders mod a prime power divide $\ell$, and some element reaches $\ell$, so the maximum is $\ell$. For a product of coprime parts the Chinese remainder theorem allows any choice of the residue mod each part, so the largest order is the lcm of the largest orders. Hence $\lambda(10)=\operatorname{lcm}(\lambda(2),\lambda(5))=\operatorname{lcm}(1,4)=4$, $\lambda(100)=\operatorname{lcm}(2,20)=20$, $\lambda(10^4)=\operatorname{lcm}(4,500)=500$ and $\lambda(10^5)=\operatorname{lcm}(8,2500)=5000$. Mod $10$ the orders of $1,3,7,9$ are $1,4,4,2$, so the value $4$ is reached by $3$ and $7$.

*Proof.* Some element has order $\ell(p^e)$: for $p=2$ the numbers $1$, $3$, $3$ and $5$ in the cases $e=1,2,3$ and $e\ge4$ (Theorem 3.2.1.2C). For odd $p$ take a primitive root $g$ mod $p$ (a fact of P6). If $g^{p-1}\equiv1 \pmod{p^2}$ replace $g$ by $g+p$. Then $(g+p)^{p-1}\equiv g^{p-1}+(p-1)g^{p-2}p \pmod{p^2}$, and $p\nmid(p-1)g^{p-2}$, so $(g+p)^{p-1}\not\equiv1 \pmod{p^2}$. Theorem 3.2.1.2C shows that the chosen element has order $\ell(p^e)$. For the product, let $m_1,m_2$ be coprime and let $a_1,a_2$ have the largest orders $\lambda_1,\lambda_2$. For each prime $q$ take the exponent of $q$ from the larger of $\lambda_1,\lambda_2$. This splits $\operatorname{lcm}(\lambda_1,\lambda_2)=uv$ with $u\mid\lambda_1$, $v\mid\lambda_2$ and $\gcd(u,v)=1$. The power $a_1^{\lambda_1/u}$ has order $u$ and $a_2^{\lambda_2/v}$ has order $v$. By the Chinese remainder theorem there is $a$ with these residues, and its order is $uv$. No order mod $m_1m_2$ can exceed the lcm. Induction on the number of parts finishes the proof. $\blacksquare$

The multiplicative generator can now be described completely.

**Theorem C3.3.2.1.2.7 (multiplicative generators, TAOCP Theorem 3.2.1.2B).** The sequence $X_{n+1}=aX_n \bmod m$ with $\gcd(a,m)=1$ and $\gcd(X_0,m)=1$ has period equal to the order of $a$ modulo $m$, so it is at most $\lambda(m)$. The period is exactly $\lambda(m)$ if and only if $a$ is a primitive element modulo $m$. For other $X_0$ with $\gcd(a,m)=1$ the period is the order of $a$ mod $m/\gcd(X_0,m)$ and divides $\lambda(m)$.

Node: Theorem 3.2.1.2B · Lean: not yet stated

The period of a multiplicative generator is smaller than $m$, because when $X_0$ is prime to $m$ the cycle contains only residues prime to $m$. For $a$ prime to $m$ the best period is $\lambda(m)$, which is $m-1$ when $m$ is prime. Take $m=7$ and $X_0=1$. With $a=3$, a primitive element, the sequence is $1,3,2,6,4,5,1,\ldots$ with period $6=\lambda(7)$. With $a=2$ from $X_0=2$ it is $2,4,1,2,\ldots$ with period $3$, the order of $2$. For $m=12$, $a=3$ (not prime to $12$) and $X_0=4$ the sequence is $4,0,0,\ldots$ and has collapsed, which is why the hypothesis $\gcd(a,m)=1$ is there.

*Proof.* By the jump formula of Section 3.2.1 with $c=0$, $X_n=a^nX_0 \bmod m$. Then $X_n=X_0$ if and only if $m\mid X_0(a^n-1)$, that is $m'\mid a^n-1$ where $m'=m/\gcd(X_0,m)$. The least such $n$ is the order of $a$ mod $m'$. If $\gcd(X_0,m)=1$ then $m'=m$. The order mod $m'$ divides the order mod $m$, which divides $\lambda(m)$ (by the lcm of Equation 3.2.1.2-(9)). So the period is at most $\lambda(m)$, and it equals $\lambda(m)$ when $X_0$ is prime to $m$ if and only if the order of $a$ is $\lambda(m)$. $\blacksquare$

On a decimal machine the modulus is a power of $10$, and the theory gives a clean answer.

**Theorem C3.3.2.1.2.8 (the modulus $10^e$, TAOCP Theorem 3.2.1.2D).** For $e\ge4$, $\lambda(10^e)=5\cdot10^{e-2}$. For $e\ge5$ and $a$ prime to $10$, the multiplicative generator mod $10^e$ with $X_0$ prime to $10$ reaches the period $5\cdot10^{e-2}$ if and only if $a\bmod8\in\{3,5\}$ and $a^4\not\equiv1 \pmod{25}$.

Node: Theorem 3.2.1.2D · Lean: not yet stated

The best period is $5\cdot10^{e-2}$, one twentieth of the range $m$, and the multipliers that reach it are a fixed share of all residues, as the count below shows. The multiplier $a=3$ satisfies $3\bmod8=3$ and $3^4=81\equiv6 \pmod{25}$. Its order is $500$ mod $10^4$, $5000$ mod $10^5$ and $50000$ mod $10^6$, which are the values $5\cdot10^{e-2}$ for $e=4,5,6$.

To count the multipliers, take the two conditions in turn. Mod $8$ two classes out of eight pass. Mod $25$ the $20$ units form a cyclic group, and the solutions of $a^4\equiv1$ are its $4$ elements of order dividing $4$, so $16$ classes of $25$ pass. So $2\cdot16=32$ classes of the $200$ classes mod $200$ pass, a share of $16$ percent. For $e=5$ that is $16000$ of the $100000$ residues $a$, and for $e=6$ it is $160000$ of the $10^6$ residues.

The proof splits the order into its $2$-part and its $5$-part, which are controlled by Theorem 3.2.1.2C and Lemma 3.2.1.2P.

*Proof.* By Equation 3.2.1.2-(9), $\lambda(10^e)=\operatorname{lcm}(2^{e-2},4\cdot5^{e-1})$ for $e\ge3$. For $e\ge4$, $2^{e-2}\ge4$, so the lcm is $2^{e-2}5^{e-1}=5\cdot10^{e-2}$. Now let $e\ge5$. The order of $a$ mod $10^e$ is the lcm of the orders mod $2^e$ and mod $5^e$. The order mod $5^e$ divides $4\cdot5^{e-1}$ and the order mod $2^e$ divides $2^{e-2}$ with $2^{e-2}\ge8$. For the lcm to equal $2^{e-2}5^{e-1}$ the power of $2$ must come from the order mod $2^e$, which must be $2^{e-2}$, that is $a\bmod8\in\{3,5\}$ (Theorem 3.2.1.2C). The power $5^{e-1}$ must come from the order mod $5^e$. Put $y=a^4$, so $y\equiv1 \pmod5$ and let $s=v_5(y-1)\ge1$. By Lemma 3.2.1.2P, $v_5(y^k-1)=s+v_5(k)$, so the $5$-part of the order of $y$ is $5^{\max(e-s,0)}$, and the $5$-part of the order of $a$ is the same since $4$ is prime to $5$. It equals $5^{e-1}$ if and only if $s=1$, that is $y\not\equiv1 \pmod{25}$. $\blacksquare$

### Algorithms and programs

This section has no algorithm or program: the tests of the theorems are conditions on $a$ and $c$ that can be checked by hand, as in the examples above.

### The exercises

Begin with exercises 1 to 6, which apply Theorem C3.3.2.1.2.4 to single moduli and test whether its three conditions have been understood. Exercises 8 to 16 fill in the number theory behind the lemmas and Theorem C3.3.2.1.2.6, and so reward a reader who has followed the proofs above. Exercises 17 and 18 return to the decimal modulus of Theorem C3.3.2.1.2.8, and exercise 20 treats the period of an arbitrary sequence.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.1.2-1 | 10 |  | K3 | `TAOCP.S3_2_1_2.Ex1.solved` | X2, Exercise 3.2.1.2-1 |
| 3.2.1.2-2 | 10 |  | K2 | `TAOCP.S3_2_1_2.Ex2.solved` | X2, Exercise 3.2.1.2-2 |
| 3.2.1.2-3 | 13 |  | K1 | `TAOCP.S3_2_1_2.Ex3.statement` | X2, Exercise 3.2.1.2-3 |
| 3.2.1.2-4 | 20 | M | K3 | `TAOCP.S3_2_1_2.Ex4.solved` | X2, Exercise 3.2.1.2-4 |
| 3.2.1.2-5 | 14 |  | K3 | not yet stated | X2, Exercise 3.2.1.2-5 |
| 3.2.1.2-6 | 20 | ▶ | K3 | not yet stated | X2, Exercise 3.2.1.2-6 |
| 3.2.1.2-7 | 23 | ▶ M | K3 | not yet stated | X2, Exercise 3.2.1.2-7 |
| 3.2.1.2-8 | 20 | M | K1 | not yet stated | X2, Exercise 3.2.1.2-8 |
| 3.2.1.2-9 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.1.2-9 |
| 3.2.1.2-10 | 21 | M | K3 | not yet stated | X2, Exercise 3.2.1.2-10 |
| 3.2.1.2-11 | 28 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.1.2-11 |
| 3.2.1.2-12 | 26 | M | K1 | not yet stated | X2, Exercise 3.2.1.2-12 |
| 3.2.1.2-13 | 22 | M | K1 | not yet stated | X2, Exercise 3.2.1.2-13 |
| 3.2.1.2-14 | 18 | M | K1 | not yet stated | X2, Exercise 3.2.1.2-14 |
| 3.2.1.2-15 | 29 | M | K1 | not yet stated | not yet written |
| 3.2.1.2-16 | 24 | ▶ M | K1 | not yet stated | not yet written |
| 3.2.1.2-17 | 26 | M | K3 | not yet stated | not yet written |
| 3.2.1.2-18 | 25 | M | K1 | not yet stated | not yet written |
| 3.2.1.2-19 | 40 |  | K8 | not yet stated | not yet written |
| 3.2.1.2-20 | 24 | ▶ M | K1 | not yet stated | not yet written |
| 3.2.1.2-21 | 25 | M | K1 | not yet stated | not yet written |
| 3.2.1.2-22 | 25 | ▶ M | informal | not yet stated | not yet written |

### Lean

The Lean files for this section prove the half of Theorem 3.2.1.2A that matters most for a user of a generator: if the three conditions hold, the sequence has period $m$. The statement of the full equivalence is also written down, but its necessity half is not proved. Of Lemma 3.2.1.2R the files prove the part used by sufficiency, that $p^k$ divides $1+a+\cdots+a^{n-1}$ if and only if $p^k$ divides $n$, together with the same statement for a general modulus; the converse part, which says that without the condition the first zero comes earlier, is left out. Lemmas 3.2.1.2P and 3.2.1.2Q and everything about orders and $\lambda(m)$, which means Theorems 3.2.1.2B, C and D, have no Lean statement. Separate files state the first four exercises of this section; the first, second and fourth are proved, and the third, on the modulus $10^e$ with $a\equiv1 \pmod{20}$, is stated only.

### Notes and history

The first proof of Theorem 3.2.1.2A for $m=2^e$ is credited to Greenberger (1961), the sufficiency in the general case to Hull and Dobell (1962), and Theorem 3.2.1.2B to Gauss (1801). The proofs of this chapter are not the proofs of the book: the exact power of $p$ in $a^n-1$ drives sufficiency, and the single-cycle argument drives necessity.
