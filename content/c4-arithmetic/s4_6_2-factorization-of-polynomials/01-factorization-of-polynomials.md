---
title: Factorization of polynomials
follows: "4.6.2"
nodes: [4.6.2-def-squarefree, 4.6.2-(5), 4.6.2-thm-gcd-derivative, 4.6.2-(7), 4.6.2-(9), 4.6.2-(8), 4.6.2-(14), 4.6.2-(13), 4.6.2-thm-berlekamp, 4.6.2-(16), 4.6.2-thm-distinct-degree, 4.6.2-(20), 4.6.2-(21), 4.6.2-thm-hensel, 4.6.2-thm-bound, 4.6.2-thm-recombine, 4.6.2-(24), 4.6.2-alg-squarefree, 4.6.2-alg-build-q, Algorithm 4.6.2N, Algorithm 4.6.2B, 4.6.2-ex-f2, Algorithm 4.6.2D, 4.6.2-alg-random-split, 4.6.2-alg-hensel-lift, Algorithm 4.6.2F, 4.6.2-alg-modular-gcd]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.6.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Factorization of polynomials

### Overview

Section 4.6.2 factors polynomials. It has four parts. The first part works over a prime field $\mathbb F_p$: it removes repeated factors with the derivative, then finds the irreducible factors either by Berlekamp's null space method or by separating the factors by degree. The second part factors a polynomial over $\mathbb Z$: it factors modulo a prime $p$, lifts the factors to a power $p^e$ with Hensel's lemma, and tries products of lifted factors against the true polynomial. The third part computes a gcd over $\mathbb Z$ from gcds modulo primes. The fourth part states that the same plan works for several variables. The section uses the division and gcd algorithms of Section 4.6.1, the Chinese remainder theorem of Section 4.3.2, and the powering of Section 4.6.3 for large $p$.

### The ideas

**A factor shows up in the derivative.** If $v^2$ divides $u$ then $v$ divides $u'$. So $\gcd(u,u')$ detects repeated factors. Over $\mathbb F_p$ one case needs care: $u'$ can be zero without $u$ being constant, and then $u$ is a $p$-th power. The identity $v(x)^p=v(x^p)$ settles that case.

**A squarefree polynomial is a product of fields.** If $u=p_1\cdots p_r$ with distinct irreducible $p_j$, the Chinese remainder theorem says that a polynomial of degree below $\deg u$ is the same as a tuple of residues modulo the $p_j$. Choose the residues to be constants $s_j\in\mathbb F_p$. The polynomial $v$ obtained from such a tuple has $v^p\equiv v\pmod u$, and every polynomial with $v^p\equiv v$ arises this way. The map $v\mapsto v^p$ is linear over $\mathbb F_p$, so these $v$ form a vector space. Its size is $p^r$. A matrix $Q$ describes the map, and the dimension of the null space of $Q-I$ is $r$.

**A solution $v$ cuts $u$ into pieces.** If $s_1\ne s_2$ then $\gcd(u,v-s_1)$ contains $p_1$ and not $p_2$. Trying all $s$ from $0$ to $p-1$ splits $u$ into pieces. For a large $p$ that is too slow. Then one gcd with $v^{(p-1)/2}-1$ keeps about half of the factors, and a few random $v$ finish the job.

**Degree is a second handle.** An irreducible polynomial of degree $d$ divides $x^{p^m}-x$ exactly when $d\mid m$. So $\gcd(x^{p^d}-x,u)$ collects the factors of degree dividing $d$, and a loop on $d$ separates the factors by degree. A product of several factors of the same degree is split with the random trick above, applied inside the field of $p^d$ elements.

**Over $\mathbb Z$ a small prime is enough.** A factorization $u=vw$ over $\mathbb Z$ gives $u\equiv vw\pmod p$ for every $p$. Hensel's lemma lifts a factorization modulo $p$ with coprime factors to a unique one modulo $p^e$. When $p^e$ is larger than twice a bound on the coefficients of every possible factor, a true factor is the lifted product reduced to the range $(-p^e/2,p^e/2)$. So the work is: factor mod $p$, lift, and try the subsets of the lifted factors. The number of subsets is $2^{r-1}$ at most, and this is the weak point of the method.

**A gcd needs no factoring.** The gcd of $u$ and $v$ modulo a prime $p$ is a multiple of the true gcd reduced modulo $p$. If $p$ does not divide $\gcd(\ell(u),\ell(v))$, the true gcd keeps its degree modulo $p$, so a gcd of degree $0$ modulo one such prime proves that $u$ and $v$ are coprime over $\mathbb Z$. A gcd of larger degree is a candidate. Only a few primes are unlucky.

**The order of this chapter.** The book gives Berlekamp's method first with the Chinese remainder theorem. This chapter keeps that order and gives short proofs of the facts that the algorithms rest on, in its own wording.

### Definitions, results and proofs

**Definition C4.4.6.2.1 (squarefree polynomial, factorization into distinct irreducibles, TAOCP eqs. 4.6.2(1) to 4.6.2(4)).** Let $F$ be a field. A polynomial $u\in F[x]$ is squarefree when no polynomial $d$ of positive degree has $d^2\mid u$. For $F=\mathbb F_p$ and a monic $u$ the factorization $u=p_1^{e_1}\cdots p_r^{e_r}$ has distinct monic irreducible $p_j$ and exponents $e_j\ge1$. The derivative is $u'=\sum_k k\,u_kx^{k-1}$, taken modulo $p$.

Node: 4.6.2-def-squarefree · Lean: `Polynomial.Separable`, `Polynomial.separable_def` and, over a perfect field, `PerfectField.separable_iff_squarefree`, from Mathlib

*Explanation.* The book uses the letter $p$ for the prime and $p_j$ for the irreducible factors. This chapter writes the factors as $p_j$ only inside the factorization and uses $q$ for one irreducible polynomial elsewhere. The product rule $(vw)'=v'w+vw'$ holds for the derivative modulo $p$, because it holds for the formal derivative over any commutative ring.

*Example.* Over $\mathbb F_5$ take $u=(x^2+2)^2(x+3)=x^5+3x^4+4x^3+2x^2+4x+2$. It is not squarefree, because $(x^2+2)^2\mid u$. The polynomial $x^2+2$ is irreducible over $\mathbb F_5$, since $-2\equiv3$ is not a square modulo $5$ (the squares are $0,1,4$). The exponents of $u$ are $e_1=2$ for $x^2+2$ and $e_2=1$ for $x+3$.

**Theorem C4.4.6.2.2 (the $p$-th power of a polynomial, TAOCP eq. 4.6.2(5)).** Let $p$ be prime and $v\in\mathbb F_p[x]$. Then $v(x)^p=v(x^p)$. Hence if $u'=0$ and $u\in\mathbb F_p[x]$ then $u(x)=v(x)^p$ for a polynomial $v$ with $v(x^p)=u(x)$.

Node: 4.6.2-(5) · Lean: `ZMod.expand_card` (it states `expand (ZMod p) p f = f ^ p`), from Mathlib

*Explanation.* The identity is used all through the section. It says that raising to the $p$-th power is a ring homomorphism of $\mathbb F_p[x]$, the Frobenius map, and that on coefficients it is the identity. The second sentence is the case that comes up when $\gcd(u,u')=u$.

*Example.* Over $\mathbb F_5$ let $v=x^2+2x+3$. Then $v^5=x^{10}+2x^5+3=v(x^5)$. Its derivative is $10x^9+10x^4=0$, as the theorem predicts.

*Proof.* The binomial coefficient $\binom pk$ is divisible by $p$ for $0<k<p$, because $p$ divides $p!$ and not $k!\,(p-k)!$. So $(a+b)^p=a^p+b^p$ in every commutative ring of characteristic $p$. By induction on the number of terms, $(\sum_k c_kx^k)^p=\sum_kc_k^px^{kp}$. Fermat's little theorem gives $c_k^p=c_k$ for each $c_k\in\mathbb F_p$. So $v(x)^p=\sum_kc_kx^{kp}=v(x^p)$. If $u'=0$ then $ku_k=0$ in $\mathbb F_p$ for all $k$, so $u_k=0$ unless $p\mid k$. Hence $u(x)=\sum_ju_{jp}x^{jp}=v(x^p)$ with $v(y)=\sum_ju_{jp}y^j$, and the first part gives $v(x^p)=v(x)^p$. $\square$

**Theorem C4.4.6.2.3 (a polynomial is squarefree if and only if it is coprime to its derivative, TAOCP eqs. 4.6.2(2) to 4.6.2(4)).** Let $u\in\mathbb F_p[x]$ be nonzero. Then $u$ is squarefree if and only if $\gcd(u,u')=1$.

Node: 4.6.2-thm-gcd-derivative · Lean: `Polynomial.separable_def` and `PerfectField.separable_iff_squarefree`, from Mathlib, with the instance `PerfectField.ofFinite` for a finite field

*Explanation.* The theorem gives the first test of the section. If the gcd $d$ is $1$, the polynomial is squarefree and the next steps apply. If $1\ne d\ne u$ then $d$ is a proper factor and both $d$ and $u/d$ are smaller problems. If $d=u$ then $u'=0$ and the previous theorem gives a $p$-th power. The statement can fail over a field that is not perfect, so the proof uses the $p$-th power theorem, which rests on the Frobenius map being the identity on $\mathbb F_p$.

*Example.* For $u=(x^2+2)^2(x+3)$ over $\mathbb F_5$ the derivative is $u'=2x^3+2x^2+4x+4$ and $\gcd(u,u')=x^2+2$. It is neither $1$ nor $u$, so $u$ is not squarefree and $x^2+2$ is a proper factor. The quotient is $u/\gcd=x^3+3x^2+2x+1=(x^2+2)(x+3)$, which is squarefree: its gcd with its derivative is $1$.

*Proof.* Suppose $u=v^2w$ with $\deg v>0$. Then $u'=2vv'w+v^2w'$ is a multiple of $v$, so $v\mid\gcd(u,u')$ and the gcd is not $1$. Conversely suppose the gcd is not $1$. Let $q$ be an irreducible common divisor of $u$ and $u'$. Write $u=qw$. Then $u'=q'w+qw'$, so $q\mid q'w$. If $q\nmid w$ then $q\mid q'$ because $q$ is irreducible, and $\deg q'<\deg q$ forces $q'=0$. By the previous theorem $q=g(x)^p$ for a polynomial $g$ of positive degree, which contradicts the irreducibility of $q$ (it has the proper factor $g$, as $p\ge2$). So $q\mid w$ and $q^2\mid u$. Hence $u$ is not squarefree. $\square$

**Theorem C4.4.6.2.4 (the Chinese remainder theorem for polynomials, TAOCP exercise 4.6.2-3, used in eq. 4.6.2(7)).** Let $F$ be a field and let $u_1,\dots,u_r\in F[x]$ be nonconstant and pairwise coprime. For any $w_1,\dots,w_r\in F[x]$ there is exactly one $v\in F[x]$ with $\deg v<\deg u_1+\cdots+\deg u_r$ and $v\equiv w_j\pmod{u_j}$ for $1\le j\le r$.

Node: 4.6.2-(7) · Lean: not yet stated

*Explanation.* This is the tool that turns a squarefree $u=p_1\cdots p_r$ into the tuple $(s_1,\dots,s_r)$ of constants. The proof here is the dimension count. Mathlib has a Chinese remainder theorem for ideals (`Ideal.quotientInfRingEquivPiQuotient`), which this chapter did not connect to the polynomial form.

*Example.* Over $\mathbb F_5$ let $u_1=x+1$, $u_2=x^2+2$, $w_1=3$ and $w_2=x+1$. Here $\deg u_1+\deg u_2=3$. The polynomial $v=x^2+x+3$ has $v(-1)=1-1+3=3$, so $v\equiv3\pmod{x+1}$. Modulo $x^2+2$ one has $x^2\equiv-2$, so $v\equiv-2+x+3=x+1$. A search over all $125$ polynomials of degree below $3$ finds this $v$ and no other.

*Proof.* Let $N=\sum_j\deg u_j$ and let $V$ be the space of polynomials of degree below $N$, of dimension $N$ over $F$. The map $\phi:V\to\prod_jF[x]/(u_j)$ with $\phi(v)=(v\bmod u_1,\dots,v\bmod u_r)$ is $F$-linear, and its target has dimension $\sum_j\deg u_j=N$. If $\phi(v)=0$ then every $u_j$ divides $v$, and since the $u_j$ are pairwise coprime their product divides $v$. The product has degree $N$ and $\deg v<N$, so $v=0$. Hence $\phi$ is injective, and it is bijective because the dimensions agree. Each target tuple $(w_j\bmod u_j)$ has one preimage. $\square$

**Theorem C4.4.6.2.5 (the polynomial $x^p-x$, TAOCP eqs. 4.6.2(9) and 4.6.2(10)).** In $\mathbb F_p[x]$ one has $x^p-x=\prod_{s=0}^{p-1}(x-s)$. Consequently $v^p-v=\prod_{s=0}^{p-1}(v-s)$ for every polynomial $v\in\mathbb F_p[x]$, and the $p$ factors $v-s$ are pairwise coprime.

Node: 4.6.2-(9) · Lean: `FiniteField.roots_X_pow_card_sub_X`, from Mathlib (the roots of $X^q-X$ over a finite field with $q$ elements are all its elements)

*Explanation.* The identity shows that a solution of $v^p\equiv v\pmod u$ is congruent to a constant modulo each irreducible factor of $u$, and that the gcds $\gcd(u,v-s)$ over all $s$ multiply to $u$.

*Example.* For $p=5$ the product $x(x-1)(x-2)(x-3)(x-4)$ equals $x^5-10x^4+35x^3-50x^2+24x$ over $\mathbb Z$. Reduced modulo $5$ that is $x^5+0x^4+0x^3+0x^2+4x=x^5-x$.

*Proof.* Each $s\in\{0,\dots,p-1\}$ satisfies $s^p=s$ by Fermat, so each $x-s$ divides $x^p-x$. The $p$ polynomials $x-s$ are pairwise coprime, since two of them differ by a nonzero constant. So their product, which is monic of degree $p$, divides $x^p-x$, which is monic of degree $p$. Hence they are equal. For the second claim substitute $v$ for $x$. Two factors $v-s$ and $v-s'$ differ by the nonzero constant $s'-s$, so a common divisor is a unit. $\square$

**Theorem C4.4.6.2.6 (the solutions of $v^p\equiv v$, TAOCP eq. 4.6.2(8)).** Let $u=p_1\cdots p_r$ be squarefree and monic over $\mathbb F_p$, with $p_j$ irreducible and distinct. A polynomial $v$ with $\deg v<\deg u$ satisfies $v^p\equiv v\pmod u$ if and only if there are constants $s_1,\dots,s_r\in\mathbb F_p$ with $v\equiv s_j\pmod{p_j}$ for all $j$. So there are exactly $p^r$ solutions, and they form a vector space over $\mathbb F_p$.

Node: 4.6.2-(8) · Lean: not yet stated

*Explanation.* This is the heart of Berlekamp's method. The solutions that are constants are the $p$ trivial ones. Any other solution carries information about the factors. The space has dimension $r$ because $p^r=p^{\dim}$.

*Example.* Over $\mathbb F_5$ let $u=(x+1)(x^2+2)(x^2+x+1)=x^5+2x^4+4x^3+4x+2$. Both quadratic factors are irreducible, since $-2\equiv3$ and $1-4\equiv2$ are not squares modulo $5$. So $r=3$. Among the $5^5=3125$ polynomials of degree below $5$, a direct check of $v^5\equiv v\pmod u$ finds exactly $125=5^3$ solutions.

*Proof.* If $v\equiv s_j\pmod{p_j}$ with $s_j\in\mathbb F_p$, then $v^p\equiv s_j^p=s_j\equiv v\pmod{p_j}$ for each $j$. The $p_j$ are pairwise coprime, so $v^p\equiv v\pmod u$. Conversely suppose $v^p\equiv v\pmod u$. Then $u$ divides $v^p-v=\prod_s(v-s)$. Each $p_j$ is irreducible, hence prime in $\mathbb F_p[x]$, so it divides some factor $v-s_j$. That is $v\equiv s_j\pmod{p_j}$. By the Chinese remainder theorem each tuple $(s_1,\dots,s_r)\in\mathbb F_p^r$ gives exactly one $v$ of degree below $\deg u$, so there are $p^r$ solutions. The set of solutions is closed under addition and under multiplication by constants, because $(v_1+v_2)^p=v_1^p+v_2^p$ and $(cv)^p=c^pv^p=cv^p$. $\square$

**Theorem C4.4.6.2.7 (splitting by $\gcd(u,v-s)$, TAOCP eq. 4.6.2(14)).** Let $u$ be monic and squarefree over $\mathbb F_p$ and let $v$ satisfy $v^p\equiv v\pmod u$. Then $u=\prod_{s=0}^{p-1}\gcd(u,v-s)$, with pairwise coprime factors. If $v\equiv s_j\pmod{p_j}$ for the irreducible factors $p_j$ of $u$, then $\gcd(u,v-s)$ is the product of those $p_j$ with $s_j=s$.

Node: 4.6.2-(14) · Lean: not yet stated

*Explanation.* The theorem says that one solution $v$ cuts $u$ into at most $p$ pieces, and that it cuts $u$ into at least two nonconstant pieces as soon as $v$ takes two different values $s_j$ on the factors. A $v$ that is a constant gives no cut.

*Example.* In the $\mathbb F_5$ example above take $v=x^3+2x^2+2x$. The gcds $\gcd(u,v-s)$ for $s=0,1,2,3,4$ are $1$, $x^2+2$, $1$, $1$, $x^3+2x^2+2x+1$. Their product is $x^5+2x^4+4x^3+4x+2=u$. So $v$ takes the value $1$ on $x^2+2$ and the value $4$ on the other two factors.

*Proof.* A prime $p_j$ divides $v-s$ if and only if $s_j=s$, since $v\equiv s_j\pmod{p_j}$ and $s_j\equiv s$ implies $s_j=s$ for constants. Hence $\gcd(u,v-s)=\prod_{j:s_j=s}p_j$, because $u$ is squarefree and a divisor of $u$ is a product of some $p_j$. Each $p_j$ has exactly one value $s_j$, so each $p_j$ occurs in exactly one gcd, and the product of the $p$ gcds is $u$. $\square$

**Theorem C4.4.6.2.8 (the matrix of the Frobenius map, TAOCP eqs. 4.6.2(11) to 4.6.2(13)).** Let $u$ be monic of degree $n$ over $\mathbb F_p$. Define $Q=(q_{k,j})_{0\le k,j<n}$ by $x^{pk}\equiv\sum_jq_{k,j}x^j\pmod u$. A polynomial $v=\sum_{j<n}v_jx^j$ satisfies $v^p\equiv v\pmod u$ if and only if $(v_0,\dots,v_{n-1})\,Q=(v_0,\dots,v_{n-1})$.

Node: 4.6.2-(13) · Lean: not yet stated

*Explanation.* The map $v\mapsto v^p\bmod u$ is $\mathbb F_p$-linear on the space of polynomials of degree below $n$, and $Q$ is its matrix with respect to the basis $1,x,\dots,x^{n-1}$ in the row convention of the book. The row $k$ of $Q$ is the image of the basis vector $x^k$. So the solutions are the left eigenvectors of $Q$ for the eigenvalue $1$, which is the null space of $Q-I$.

*Example.* Over $\mathbb F_5$ with $u=x^5+2x^4+4x^3+4x+2$ the rows of $Q$ are $x^{5k}\bmod u$ for $k=0,\dots,4$, written as coefficient lists from $x^0$ up to $x^4$:

| $k$ | $x^{5k}\bmod u$, coefficients $(q_{k,0},\dots,q_{k,4})$ |
|---|---|
| $0$ | $(1,0,0,0,0)$ |
| $1$ | $(3,1,0,1,3)$ |
| $2$ | $(2,4,4,2,1)$ |
| $3$ | $(0,2,4,0,2)$ |
| $4$ | $(3,1,2,3,0)$ |

The vector $v=(0,2,2,1,0)$, the polynomial $x^3+2x^2+2x$, satisfies $vQ=2\cdot(3,1,0,1,3)+2\cdot(2,4,4,2,1)+(0,2,4,0,2)=(6+4+0,\,2+8+2,\,0+8+4,\,2+4+0,\,6+2+2)=(10,12,12,6,10)\equiv(0,2,2,1,0)=v$ modulo $5$.

*Proof.* Since $(a+b)^p=a^p+b^p$ and $(cv)^p=cv^p$ for $c\in\mathbb F_p$, the map $\sigma(v)=v^p\bmod u$ is linear. By eq. (5), $\sigma(v)=\sum_kv_kx^{pk}\bmod u$, which is $\sum_kv_k\sum_jq_{k,j}x^j$. Its coefficient vector is $(v_0,\dots,v_{n-1})Q$. Hence $v^p\equiv v$ means $vQ=v$ as coefficient vectors, since both sides have degree below $n$. $\square$

**Theorem C4.4.6.2.9 (the number of irreducible factors, TAOCP Algorithm 4.6.2B, step B3).** Let $u$ be monic and squarefree of degree $n$ over $\mathbb F_p$, with $r$ irreducible factors, and let $Q$ be its matrix. Then the null space $\{v:v(Q-I)=0\}$ has dimension $r$, so the rank of $Q-I$ is $n-r$. The polynomial $u$ is irreducible if and only if the rank is $n-1$.

Node: 4.6.2-thm-berlekamp · Lean: not yet stated

*Explanation.* The count of factors comes from linear algebra alone, before any factor is known. The book's historical note credits the rank statement to Butler, and says it is implicit in earlier work of Petr. The previous two theorems imply it. The null space always holds the constant solution $(1,0,\dots,0)$, which is why the first output vector of the null space algorithm is always that one.

*Example.* For the $\mathbb F_5$ polynomial above the matrix $Q-I$ has rank $2$, and its null space has dimension $3$ with basis $(1,0,0,0,0)$, $(0,2,2,1,0)$ and $(0,0,1,0,1)$. So $u$ has $3$ irreducible factors. For $u=x^7+1$ over $\mathbb F_2$ the matrix is a permutation matrix and the dimension is $3$, again equal to the number of factors.

*Proof.* The null space of $Q-I$ is the solution space of $v^p\equiv v\pmod u$ by the previous theorem. The solution space has $p^r$ elements by the theorem on the solutions, and it is a vector space over $\mathbb F_p$ of some dimension $m$, so it has $p^m$ elements. Hence $m=r$, and $\operatorname{rank}(Q-I)=n-r$. The last statement is the case $r=1$. $\square$

**Theorem C4.4.6.2.10 (the shift register for $x^k\bmod u$, TAOCP eq. 4.6.2(16)).** Let $u=x^n+u_{n-1}x^{n-1}+\cdots+u_0$ and $x^k\equiv\sum_{j<n}a_{k,j}x^j\pmod u$. Then $a_{k+1,j}=a_{k,j-1}-a_{k,n-1}u_j$ for $0\le j<n$, with $a_{k,-1}=0$.

Node: 4.6.2-(16) · Lean: not yet stated

*Explanation.* Multiplying by $x$ shifts the coefficients up by one place and reduces the overflow term $a_{k,n-1}x^n$ with $x^n\equiv-\sum_{j<n}u_jx^j$. The recurrence is a linear feedback shift register, the same device as in the random number generators of Section 3.2.2. One step costs $n$ multiplications modulo $p$.

*Example.* Over $\mathbb F_5$ with $u=x^5+2x^4+4x^3+0x^2+4x+2$ (coefficients $u_0,\dots,u_4=2,4,0,4,2$) and $x^4=(0,0,0,0,1)$ as $(a_{4,0},\dots,a_{4,4})$: here $a_{4,4}=1$, so $a_{5,j}=a_{4,j-1}-1\cdot u_j$. That gives $a_{5,0}=-2=3$, $a_{5,1}=0-4=1$, $a_{5,2}=0-0=0$, $a_{5,3}=0-4=1$, $a_{5,4}=0-2=3$. So $x^5\equiv3x^4+x^3+x+3$.

*Proof.* The congruence $x^{k+1}\equiv x\sum_{j<n}a_{k,j}x^j=\sum_{j<n}a_{k,j}x^{j+1}$ has the top term $a_{k,n-1}x^n\equiv-a_{k,n-1}\sum_{j<n}u_jx^j$. Collecting the coefficient of $x^j$ gives $a_{k,j-1}$ from the shifted sum and $-a_{k,n-1}u_j$ from the reduced top term. $\square$

**Theorem C4.4.6.2.11 (the splitting power, TAOCP eq. 4.6.2(20)).** Let $p$ be an odd prime and let $u=p_1\cdots p_r$ be monic and squarefree over $\mathbb F_p$. Let $v$ satisfy $v^p\equiv v\pmod u$ and $v\equiv s_j\pmod{p_j}$. Then $p_j$ divides $\gcd\bigl(u,\,v^{(p-1)/2}-1\bigr)$ if and only if $s_j^{(p-1)/2}=1$ in $\mathbb F_p$. If $v$ is chosen uniformly among the $p^r$ solutions, then the gcd equals $u$ with probability $\bigl(\tfrac{p-1}{2p}\bigr)^r$ and equals $1$ with probability $\bigl(\tfrac{p+1}{2p}\bigr)^r$. For $r\ge2$ the gcd is a proper factor of $u$ with probability at least $4/9$.

Node: 4.6.2-(20) · Lean: not yet stated

*Explanation.* This is the replacement of the loop over $s=0,\dots,p-1$ by a single gcd. The exponent $(p-1)/2$ separates the squares of $\mathbb F_p^{\times}$ from the nonsquares, so each factor lands in the gcd or outside it with chance about one half, and the factors decide independently.

*Example.* Take $p=5$ and the polynomial $u$ of the examples above, with $r=3$. Among the $125$ solutions $v$ of $v^5\equiv v$, the exponent is $2$. The gcd is $u$ for $8$ solutions, equal to $1$ for $27$ solutions, and a proper factor for the remaining $90$ solutions. These counts are $2^3$, $3^3$ and $125-8-27$, and the probabilities are $(2/5)^3=8/125$ and $(3/5)^3=27/125$. The proper-factor probability is $90/125=18/25$, which is above $4/9$.

*Proof.* The first claim: $p_j\mid v^{(p-1)/2}-1$ means $s_j^{(p-1)/2}\equiv1\pmod{p_j}$, and both sides are constants, so the congruence is an equality in $\mathbb F_p$. The polynomial $y^{(p-1)/2}-1$ has at most $(p-1)/2$ roots in $\mathbb F_p$, and each square $s=c^2$ with $c\ne0$ is a root by Fermat's theorem, because $s^{(p-1)/2}=c^{p-1}=1$. There are exactly $(p-1)/2$ nonzero squares, so the roots are exactly the nonzero squares. So $(p-1)/2$ values of $s$ keep the factor in the gcd and $(p+1)/2$ values (zero and the nonsquares) drop it. By the Chinese remainder theorem the tuple $(s_1,\dots,s_r)$ is uniform on $\mathbb F_p^r$. The gcd is $u$ when every $s_j$ is a square, which has probability $\bigl(\tfrac{p-1}{2p}\bigr)^r$, and it is $1$ when no $s_j$ is, probability $\bigl(\tfrac{p+1}{2p}\bigr)^r$. For $r\ge2$ both terms decrease as $r$ grows, so the failure probability is at most the value at $r=2$, which is $\frac{(p-1)^2+(p+1)^2}{4p^2}=\frac12+\frac1{2p^2}$. This is largest for $p=3$, where it is $\frac12+\frac1{18}=\frac59$. So the success probability is at least $\frac49$. $\square$

**Theorem C4.4.6.2.12 (degrees of the irreducible factors of $x^{p^m}-x$, TAOCP exercise 4.6.2-16(c)).** Let $q\in\mathbb F_p[x]$ be monic irreducible of degree $d$. Then $q\mid x^{p^m}-x$ if and only if $d\mid m$. Hence $x^{p^m}-x$ is the product of all monic irreducible polynomials whose degree divides $m$, each once.

Node: 4.6.2-thm-distinct-degree · Lean: not yet stated

*Explanation.* Powering $x$ by $p$ repeatedly modulo $u$ gives $x^{p^m}\bmod u$ one step at a time. Taking $\gcd(x^{p^m}-x,u)$ for $m=1,2,\dots$ collects, one degree at a time, the factors of degree $m$ (after the smaller degrees have been divided out).

*Example.* Over $\mathbb F_3$ the polynomial $x^9-x$ has degree $9$. The monic irreducible polynomials of degree $1$ are $x,x+1,x+2$, and of degree $2$ they are $x^2+1,\ x^2+x+2,\ x^2+2x+2$. The product of these $6$ polynomials is $x^9-x$ (this is verified by multiplying them), with degree $3\cdot1+3\cdot2=9$.

*Proof.* Let $K=\mathbb F_p[x]/(q)$, a field with $p^d$ elements, and let $\theta$ be the class of $x$. Let $\sigma(a)=a^p$, a ring homomorphism of $K$ fixing $\mathbb F_p$. Then $q\mid x^{p^m}-x$ means $\sigma^m(\theta)=\theta$. Since every element of $K$ is a polynomial in $\theta$ with coefficients in $\mathbb F_p$, this is equivalent to $\sigma^m=\mathrm{id}$. The multiplicative group $K^\times$ has $p^d-1$ elements, so $a^{p^d}=a$ for all $a\in K$, that is, $\sigma^d=\mathrm{id}$. The set of integers $k$ with $\sigma^k=\mathrm{id}$ is closed under subtraction, so it is the set of multiples of its least positive element $t$. Then $t\mid d$. Every element of $K$ is a root of $y^{p^t}-y$, which has at most $p^t$ roots, so $p^d\le p^t$ and $t=d$. Hence $\sigma^m=\mathrm{id}$ if and only if $d\mid m$. For the second sentence, $x^{p^m}-x$ is squarefree because its derivative is $-1$, and each of its irreducible divisors has degree dividing $m$ by the first part, and each such irreducible polynomial divides it. $\square$

**Theorem C4.4.6.2.13 (the Cantor and Zassenhaus identity, TAOCP eq. 4.6.2(21)).** Let $p$ be an odd prime and let $g$ be a product of distinct monic irreducible polynomials of degree $d$ over $\mathbb F_p$. For every polynomial $t$, $g=\gcd(g,t)\cdot\gcd\bigl(g,\,t^{(p^d-1)/2}+1\bigr)\cdot\gcd\bigl(g,\,t^{(p^d-1)/2}-1\bigr)$, and the three factors are pairwise coprime. For each irreducible factor $q$ of $g$ the polynomial $q$ divides exactly one of the three factors.

Node: 4.6.2-(21) · Lean: not yet stated

*Explanation.* The three pieces correspond to the three kinds of value that $t\bmod q$ can take in the field with $p^d$ elements: zero, a nonzero square, a nonsquare. For $d=1$ every factor of $g$ is linear, so every $t$ satisfies $t^p\equiv t\pmod g$, and the identity is the splitting power theorem with $v=t$.

*Example.* Over $\mathbb F_3$ let $g=(x^2+1)(x^2+x+2)=x^4+x^3+x+2$. Both quadratic factors are irreducible, so $d=2$ and $(p^d-1)/2=4$. For $t=x$ the gcd of $g$ with $t^4-1$ is $x^2+1$, for $t=x+1$ it is $1$ and for $t=x+2$ it is $x^2+x+2$. So $t=x$ and $t=x+2$ split $g$, and $t=x+1$ does not (there $g$ divides $t^4+1$, so both factors fall in the same class).

*Proof.* Let $K=\mathbb F_p[x]/(q)$ and $a=t\bmod q$. The group $K^\times$ has even order $p^d-1$ and $a^{p^d-1}=1$ for $a\ne0$. So $b=a^{(p^d-1)/2}$ satisfies $b^2=1$ and $b=\pm1$ in the field $K$. Hence for each $q$ exactly one of $a=0$, $b=-1$, $b=1$ holds, which means $q$ divides exactly one of $t$, $t^{(p^d-1)/2}+1$, $t^{(p^d-1)/2}-1$. A product of distinct irreducibles is the product of its gcds with pairwise coprime polynomials that cover each factor once. $\square$

**Theorem C4.4.6.2.14 (Hensel's lemma, TAOCP exercise 4.6.2-22).** Let $p$ be prime and $e\ge1$. Let $u,V,W,a,b\in\mathbb Z[x]$ satisfy $u\equiv VW\pmod{p^e}$ and $aV+bW\equiv1\pmod p$, with $V$ monic, $\deg a<\deg W$, $\deg b<\deg V$, $\deg u=\deg V+\deg W$ and $p\nmid\ell(u)$. Then there are polynomials $V',W'\equiv V,W\pmod{p^e}$ with $u\equiv V'W'\pmod{p^{e+1}}$, with $V'$ monic of the degree of $V$ and $W'$ of the degree of $W$. They are unique modulo $p^{e+1}$ among such pairs. The same $a$ and $b$ serve for $V',W'$.

Node: 4.6.2-thm-hensel · Lean: not yet stated; Mathlib has only the root form of Hensel's lemma for $\mathbb Z_p$ (`hensels_lemma`), not the factor form

*Explanation.* The theorem is the induction step that lifts a factorization mod $p$ to any power of $p$. The two polynomials $a,b$ certify that the factors are coprime mod $p$, which is what a squarefree $u$ gives (the extended gcd of $V$ and $W$ modulo $p$). The degree bounds on $a,b$ make the solution of the correction equation unique.

*Example.* Take $u=x^4+x^3-3x^2+14x-4$, $p=7$, $V=x^2+3x+6$, $W=x^2+5x+4$. Then $u-VW=-28-28x-28x^2-7x^3$, which is divisible by $7$. With $a=1+6x$ and $b=4+x$ one has $aV+bW\equiv1\pmod7$. The correction is $f=6$, $g=6x$, so $V'=V+7\cdot6=x^2+3x+48$ and $W'=W+7\cdot6x=x^2+47x+4$. The product satisfies $u\equiv V'W'\pmod{49}$.

*Proof.* Write $u-VW=p^eh$ with $h\in\mathbb Z[x]$. Both $u$ and $VW$ have degree at most $\deg u$, so $\deg h\le\deg u$. Look for $V'=V+p^ef$ and $W'=W+p^eg$. Then $V'W'=VW+p^e(fW+gV)+p^{2e}fg\equiv u+p^e(fW+gV-h)\pmod{p^{e+1}}$ because $2e\ge e+1$. So it is enough to solve $fW+gV\equiv h\pmod p$ with $\deg f<\deg V$ and $\deg g\le\deg W$. Divide $hb$ by $V$ modulo $p$: $hb\equiv cV+f$ with $\deg f<\deg V$. Then $h-fW\equiv h-hbW+cVW\equiv h(1-bW)+cVW\equiv haV+cVW\pmod p$. So $g=ha+cW$ reduced modulo $p$ satisfies $gV\equiv h-fW$, and $\deg g\le\deg u-\deg V=\deg W$ because $\deg h\le\deg u$ and $\deg(fW)<\deg u$. For uniqueness, two solutions $(f,g)$ and $(f',g')$ give $(f-f')W\equiv(g'-g)V\pmod p$. Since $aV+bW\equiv1$, $V$ and $W$ are coprime modulo $p$, so $V\mid f-f'$ and $\deg(f-f')<\deg V$, giving $f=f'$ and then $g=g'$. Since $\deg f<\deg V$ the new $V'$ is again monic of the same degree. The leading coefficient of $W'$ is congruent to $\ell(u)$ modulo $p^{e+1}$, because $V'W'\equiv u$ and $V'$ is monic, and it is not divisible by $p$, so $W'$ keeps its degree. Also $V'\equiv V$ and $W'\equiv W\pmod p$, so $a,b$ still satisfy the condition. $\square$

**Theorem C4.4.6.2.15 (a bound on the coefficients of factors, TAOCP exercise 4.6.2-20).** Let $u=u_nx^n+\cdots+u_0\in\mathbb Z[x]$ with $u_n\ne0$ and let $\|u\|=(\sum_ju_j^2)^{1/2}$. Let $M(u)=|u_n|\prod_j\max(1,|\alpha_j|)$ over the complex roots $\alpha_j$. Then (i) $M(u)\le\|u\|$, (ii) $M$ is multiplicative, so $M(v)\le M(u)$ for every factor $v$ of $u$ in $\mathbb Z[x]$, and (iii) if $v=v_mx^m+\cdots+v_0$ divides $u$ in $\mathbb Z[x]$ then $|v_j|\le\binom mj\|u\|$ for every $j$. The book states the sharper form $|v_j|\le\binom{m-1}{j}\|u\|+\binom{m-1}{j-1}|u_n|$.

Node: 4.6.2-thm-bound · Lean: `Polynomial.mahlerMeasure_mul`, `Polynomial.leadingCoeff_le_mahlerMeasure` and `Polynomial.norm_coeff_le_choose_mul_mahlerMeasure` (for $p\in\mathbb C[X]$ it gives $\|p_n\|\le\binom{\deg p}{n}M(p)$), and `Polynomial.mahlerMeasure_le_sqrt_sum_sq_norm_coeff` (the bound $M(u)\le\|u\|$, item (i)), from Mathlib

*Explanation.* The bound tells how large $p^e$ must be: for a proper factor of $u$ of degree $m\le n-1$ the coefficients are at most $\binom{n-1}{\lfloor(n-1)/2\rfloor}\|u\|$, and $p^e$ must exceed twice this number times the leading coefficient. This chapter proves the weaker form (iii) completely. The sharper form of the book comes from a finer count of the symmetric functions of the roots (exercise 4.6.2-20, parts (c) and (d)) and is used here only as a remark. Since $\binom mj=\binom{m-1}j+\binom{m-1}{j-1}$, the sharper form replaces $\|u\|$ by $|u_n|$ in the second term.

*Example.* For $u=x^4+4$ one has $\|u\|=\sqrt{17}\approx4.123$. A factor of degree $m=2$ has coefficients bounded by $\binom21\sqrt{17}\approx8.25$ at $j=1$ and by $\sqrt{17}$ at $j=0,2$. The true factors $x^2+2x+2$ and $x^2-2x+2$ have coefficients $2,\pm2,1$, well inside the bound. A factor of degree $1$ has constant term at most $\sqrt{17}\approx4.12$, and the true factorization has none, since $x^4+4$ has no integer root.

*Proof.* (ii) If $u=vw$ then the roots of $u$ are those of $v$ and of $w$ and $\ell(u)=\ell(v)\ell(w)$, so $M(u)=M(v)M(w)$. Both are at least $1$ for a nonzero integer polynomial, since $|\ell|\ge1$ and each factor $\max(1,|\alpha|)\ge1$. So $M(v)\le M(u)$. (i) First, for a complex number $\alpha$ and a polynomial $w=\sum w_kx^k$ with complex coefficients, $\|(x-\alpha)w\|=\|(\bar\alpha x-1)w\|$. The coefficient of $x^k$ in the first product is $w_{k-1}-\alpha w_k$ and in the second it is $\bar\alpha w_{k-1}-w_k$. Their squared absolute values are $|w_{k-1}|^2+|\alpha|^2|w_k|^2-2\mathrm{Re}(\bar\alpha w_{k-1}\bar w_k)$ and $|\alpha|^2|w_{k-1}|^2+|w_k|^2-2\mathrm{Re}(\bar\alpha w_{k-1}\bar w_k)$. Summed over all $k$ the two give the same total $(1+|\alpha|^2)\|w\|^2-2\mathrm{Re}\bigl(\bar\alpha\sum_kw_{k-1}\bar w_k\bigr)$. Now replace, one after another, each factor $x-\alpha_j$ with $|\alpha_j|>1$ in $u=u_n\prod(x-\alpha_j)$ by $\bar\alpha_jx-1$. The norm does not change, and the new polynomial has leading coefficient of absolute value $|u_n|\prod_{|\alpha_j|>1}|\alpha_j|=M(u)$. A leading coefficient is at most the norm, so $M(u)\le\|u\|$. (iii) By Vieta, $v_{m-j}=\pm v_m\,e_j(\beta_1,\dots,\beta_m)$ for the roots $\beta_i$ of $v$ and the $j$-th elementary symmetric function $e_j$. It is a sum of $\binom mj$ products of $j$ roots, and $|v_m|\prod_{i\in S}|\beta_i|\le M(v)$ for each such product. Hence $|v_{m-j}|\le\binom mjM(v)\le\binom mjM(u)\le\binom mj\|u\|$. $\square$

**Theorem C4.4.6.2.16 (recovering a factor from the lifted factors, TAOCP Algorithm 4.6.2F and the text before it).** Let $u\in\mathbb Z[x]$ be primitive with leading coefficient $\ell$, and let $p\nmid\ell$ be a prime such that $u$ is squarefree mod $p$. Let $B$ bound the absolute values of the coefficients of every proper factor of $u$ in $\mathbb Z[x]$, and let $p^e>2|\ell|B$. Suppose $u\equiv\ell V_1\cdots V_r\pmod{p^e}$ with the $V_i$ monic and $V_i\bmod p$ irreducible. If $v$ is a factor of $u$ in $\mathbb Z[x]$ with leading coefficient $\ell_v$, then there is a subset $S\subseteq\{1,\dots,r\}$ such that the symmetric reduction of $\ell\prod_{i\in S}V_i$ modulo $p^e$ (coefficients in $[-p^e/2,p^e/2)$) is exactly $(\ell/\ell_v)\,v$. So its primitive part is $v$ up to sign.

Node: 4.6.2-thm-recombine · Lean: not yet stated

*Explanation.* The theorem justifies the recombination step: only products of the lifted factors need be tried, and for each one a single trial division decides. The multiplication by $\ell$ is the device of the book for a leading coefficient other than $1$, and it costs a factor $|\ell|$ in the size of $p^e$.

*Example.* Let $u=2x^3+x^2+5x-3$ with $\ell=2$ and $p=7$. Modulo $7$ it factors as $u\equiv2(x+3)(x^2+x+3)$. Lifting to $49$ gives $V_1=x+24$ and $V_2=x^2+x+3$ with $2V_1V_2\equiv u\pmod{49}$. Then $\ell V_1=2x+48$, whose symmetric reduction is $2x-1$, and indeed $u=(2x-1)(x^2+x+3)$. The size condition holds: $\|u\|=\sqrt{39}\approx6.245$, a proper factor has degree at most $2$, its coefficients are at most $\binom21\cdot6.245\approx12.49$, so $B=12$ and $2|\ell|B=48<49$.

*Proof.* Let $u=vw$ in $\mathbb Z[x]$. Since $p\nmid\ell$, also $p\nmid\ell_v$ and $p\nmid\ell(w)$. The polynomial $A=v/\ell_v$ reduced modulo $p^e$ is monic and divides $u/\ell$ modulo $p^e$, with cofactor $w/\ell(w)$ reduced. Modulo $p$ the polynomial $A$ is a monic divisor of $\prod V_i$, and since $u$ is squarefree mod $p$ and $\mathbb F_p[x]$ has unique factorization, $A\equiv\prod_{i\in S}V_i\pmod p$ for one subset $S$. The polynomials $A$ and $A'=\prod_{i\in S}V_i$ are both monic divisors of $u/\ell$ modulo $p^e$, congruent modulo $p$, and their cofactors are congruent modulo $p$ as well (the cofactors are determined mod $p$ by $u$ and the divisor). The uniqueness part of Hensel's lemma, applied at each of the moduli $p,p^2,\dots,p^e$, gives $A\equiv A'\pmod{p^e}$. Hence $\ell A'\equiv\ell v/\ell_v\pmod{p^e}$. Since $\ell_v\mid\ell$, the right side $(\ell/\ell_v)v$ is an integer polynomial with coefficients of absolute value at most $|\ell|B$ when $v$ is proper (if $v=u$ the claim is trivial with $S$ everything). As $p^e>2|\ell|B$, the symmetric reduction recovers it exactly. $\square$

**Theorem C4.4.6.2.17 (a gcd modulo a prime is a multiple of the true gcd, TAOCP eq. 4.6.2(24)).** Let $u,v\in\mathbb Z[x]$ be primitive with $d=\gcd(u,v)$ over $\mathbb Z$, and let $p$ be a prime that does not divide $\gcd(\ell(u),\ell(v))$. Let $q$ be the monic gcd of $u\bmod p$ and $v\bmod p$. Then $d\bmod p$ divides $q$, and $\deg d\le\deg q$. If $q=1$ then $d=1$ (the gcd over $\mathbb Z$ is $1$).

Node: 4.6.2-(24) · Lean: not yet stated

*Explanation.* This is the test that makes one cheap gcd modulo a prime enough to prove coprimality over $\mathbb Z$. A degree larger than the true degree signals an unlucky prime, which divides the leading coefficient of some remainder in the exact computation. Only finitely many primes are unlucky.

*Example.* Let $U=(x^2+x+1)(2x-3)(x+4)$ and $V=(x^2+x+1)(x-5)(3x+1)$. The true gcd is $x^2+x+1$. Modulo $13$, $17$ and $19$ the gcd is $x^2+x+1$, of the right degree. Modulo $11$ the gcd is $x^3+5x^2+5x+4=(x^2+x+1)(x+4)$, of degree $3$. The prime $11$ is unlucky: the factor $x+4$ of $U$ and the factor $3x+1$ of $V$ have the same root $7$ modulo $11$, because $11$ divides $3\cdot(-4)+1=-11$.

*Proof.* The product $d\cdot(u/d)=u$ reduces modulo $p$, so $d\bmod p$ divides $u\bmod p$ and $v\bmod p$, hence it divides their monic gcd $q$. A common divisor $d$ has a leading coefficient dividing both leading coefficients, hence dividing their gcd, so $p\nmid\ell(d)$ and $\deg(d\bmod p)=\deg d\le\deg q$. If $q=1$ then $\deg d=0$, and $d$, being a common divisor of primitive polynomials, is a unit. $\square$

### Algorithms and programs

**Algorithm C4.4.6.2.18 (the squarefree split over $\mathbb F_p$).** The input is a nonconstant monic $u\in\mathbb F_p[x]$. The output is the list of pairs $(q,m)$ where $q$ is a monic irreducible factor and $m$ is its multiplicity in $u$.

Node: 4.6.2-alg-squarefree · Lean: not yet stated

*The idea.* A squarefree polynomial can be factored by Berlekamp's method or by the distinct-degree method. A general $u$ is reduced to squarefree parts through the derivative. Let $d=\gcd(u,u')$ and $w=u/d$. The polynomial $w$ is the product of those irreducible factors whose multiplicity in $u$ is not divisible by $p$, each once. The polynomial $d$ holds the rest: it has $q^{m-1}$ for such a factor and $q^m$ for factors whose multiplicity is divisible by $p$. So the multiplicity of $q$ in $u$ is the multiplicity in $d$ plus $1$ when $q\mid w$. If $u'=0$, then $u$ is a $p$-th power and the exponents are multiplied by $p$.

*The steps.*

```text
SPLIT(u):
  if deg u = 0: return empty list
  if u' = 0:
      v := polynomial with v(x^p) = u(x)          # coefficients u[0], u[p], u[2p], ...
      return [(q, p*m) for (q, m) in SPLIT(v)]
  d := gcd(u, u')
  w := u / d
  L := SPLIT(d)                                     # deg d < deg u
  result := empty
  for each irreducible q found by FACTOR_SQUAREFREE(w):   # BERLEKAMP or DISTINCT_DEGREE below
      m := multiplicity of q in L, or 0
      add (q, 1 + m) to result
  for each (q, m) in L with q not a factor of w:
      add (q, m) to result
  return result
```

*Invariant.* At every call, $u$ equals the product of $q^m$ over the returned pairs.

*A worked run.* Over $\mathbb F_5$ let $u=(x+1)^5(x+2)^2$. The derivative is $2(x+1)^5(x+2)$, so $d=(x+1)^5(x+2)$ and $w=x+2$. The recursive call on $d$: $d'=(x+1)^5$, hence $\gcd(d,d')=(x+1)^5$, the quotient is $x+2$, and the call on $(x+1)^5$ has derivative $0$ with $v=x+1$, giving $(x+1,5)$. So $d$ splits into $(x+1,5)$ and $(x+2,1)$. Back in the top call, $w=x+2$ gives the irreducible factor $x+2$, which is in $L$ with $m=1$, so its multiplicity is $1+1=2$. The factor $x+1$ is not a factor of $w$, so it is copied from $L$ with multiplicity $5$. The result is $(x+1,5),(x+2,2)$, and indeed $(x+1)^5(x+2)^2=u$.

*Correctness.* Write $u=\prod q^{e_q}$ and consider one irreducible $q$. The derivative of $u$ is divisible by $q^{e_q-1}$ always, and by $q^{e_q}$ exactly when $p\mid e_q$. So the multiplicity of $q$ in $d$ is $e_q-1$ if $p\nmid e_q$ and $e_q$ if $p\mid e_q$. The polynomial $w=u/d$ then contains $q$ once if $p\nmid e_q$ and not at all if $p\mid e_q$. This gives the rule for the returned multiplicity. The call on $d$ terminates because $\deg d<\deg u$ when $u'\ne0$: if $d=u$ then $u\mid u'$ forces $u'=0$. The case $u'=0$ uses the $p$-th power theorem.

*Cost.* One gcd per level and at most $n$ levels, since the degree of the argument falls at each call. Each gcd takes $O(n^2)$ operations in $\mathbb F_p$.

**Algorithm C4.4.6.2.19 (building the matrix $Q$).** The input is a monic $u$ of degree $n$ over $\mathbb F_p$. The output is the matrix $Q$ with rows $x^{pk}\bmod u$ for $k=0,\dots,n-1$.

Node: 4.6.2-alg-build-q · Lean: not yet stated

*The idea.* Compute $s=x^p\bmod u$ by repeated squaring, then each further row is the previous row times $s$, reduced mod $u$. For a small prime one can instead run the shift-register recurrence for $x^k$ and read the rows $k=0,p,2p,\dots$.

*The steps.*

```text
BUILD_Q(u):
  s := x^p mod u              # by repeated squaring, or n*p shifts when p is small
  row := [1]                  # x^0
  for k from 0 to n-1:
      Q[k] := row padded to length n
      row := (row * s) mod u
  return Q
```

*Invariant.* After the iteration with index $k$, `row` equals $x^{p(k+1)}\bmod u$.

*A worked run.* Over $\mathbb F_5$ with $u=x^5+2x^4+4x^3+4x+2$, the shift register gives $x^5\equiv3x^4+x^3+x+3$, which is the row $k=1$, $(3,1,0,1,3)$. Multiplying by $s=3x^4+x^3+x+3$ and reducing gives the row $k=2$, $(2,4,4,2,1)$, and so on up to $k=4$, $(3,1,2,3,0)$, as in the table above.

*Correctness.* By induction $\text{row}=x^{pk}\bmod u$, and multiplication by $s\equiv x^p$ modulo $u$ adds $p$ to the exponent.

*Cost.* The first step takes $O(n^2\log p)$ operations in $\mathbb F_p$. Each later row takes one polynomial product and one reduction, $O(n^2)$. So $O(n^3+n^2\log p)$ in all.

**Algorithm C4.4.6.2.20 (the null space of a matrix, TAOCP Algorithm 4.6.2N).** The input is an $n\times n$ matrix $A$ over $\mathbb F_p$. The output is a basis of the left null space $\{v:vA=0\}$.

Node: Algorithm 4.6.2N · Lean: not yet stated

*The idea.* Do column operations only, since they leave the left null space unchanged. Go through the rows from the top. A row with a nonzero entry in a column not used yet gives a pivot there, and that column is used to clear the rest of the row. A row with no such entry gives one basis vector.

*The steps.*

```text
NULLSPACE(A):                               # A is n x n over F_p, columns are modified
  used := set of pivot columns, empty;  pivrow[j] := none for all j
  basis := empty list
  for k from 0 to n-1:
      find a column j not in used with A[k][j] != 0
      if found:
          scale column j so that A[k][j] = -1
          for every other column i with A[k][i] != 0:
              column i := column i + A[k][i] * column j
          add j to used;  pivrow[j] := k
      else:
          v := zero vector of length n;  v[k] := 1
          for every j in used: v[pivrow[j]] := A[k][j]
          append v to basis
  return basis
```

*Invariant.* After row $k$ is processed, every used column has the entry $-1$ in its pivot row and $0$ in every other earlier pivot row, and every column not used has $0$ in all rows up to $k$.

*A worked run.* Take $p=2$ and $u=x^7+1$. The rows of $Q$ are $x^{2k}\bmod u$, that is $1,x^2,x^4,x^6,x,x^3,x^5$, a permutation matrix, and $A=Q-I$ has rows (coefficients of $x^0$ to $x^6$)

| $k$ | row $k$ of $A$ |
|---|---|
| 0 | 0000000 |
| 1 | 0110000 |
| 2 | 0010100 |
| 3 | 0001001 |
| 4 | 0100100 |
| 5 | 0001010 |
| 6 | 0000011 |

Row $0$ is zero, so it gives the vector $(1,0,0,0,0,0,0)$. Rows $1,2,3$ pivot at columns $1,2,3$, and row $4$ after the column operations has entries only in the pivot columns $1$ and $2$ (that is $0110000$), so it gives $v=e_4+e_1+e_2$, the polynomial $x+x^2+x^4$. Row $5$ pivots at column $5$. Row $6$ has entries $0001010$ in the used columns $3$ and $5$, giving $v=e_6+e_3+e_5$, the polynomial $x^3+x^5+x^6$. The null space has dimension $3$.

*Correctness.* Column operations multiply $A$ on the right by an invertible matrix $E$, so $vA=0$ if and only if $v(AE)=0$. At the end every unused column is zero. A used column has the single nonzero entry $-1$ at its pivot row. An output vector for a nonpivot row $k$ has $v[k]=1$ and $v[\mathrm{pivrow}[j]]=A[k][j]$ at pivot rows. Its product with a used column $j$ is $A[k][j]-A[k][j]=0$, and its product with an unused column is $0$. The vectors are independent because the vector from row $k$ is the only one with a nonzero entry at the nonpivot index $k$. The number of pivots equals the rank of $A$ because the pivot columns are independent and the others vanish, so the number of output vectors is $n-\operatorname{rank}A$.

*Cost.* Each of the $n$ rows costs $O(n)$ column operations of length $n$ in the worst case, so $O(n^3)$ operations in $\mathbb F_p$.

**Algorithm C4.4.6.2.21 (Berlekamp's factorization of a squarefree polynomial, TAOCP Algorithm 4.6.2B).** The input is a monic squarefree $u$ over $\mathbb F_p$. The output is its irreducible factors.

Node: Algorithm 4.6.2B · Lean: not yet stated

*The idea.* The null space of $Q-I$ gives $r$ independent solutions of $v^p\equiv v$, one of which is the constant $1$. Any other solution $v$ splits $u$ by $\gcd(u,v-s)$ for $s\in\mathbb F_p$. Use the solutions one after another to refine the splitting until there are $r$ pieces.

*The steps.*

```text
BERLEKAMP(u):
  n := deg u;  Q := BUILD_Q(u)
  basis := NULLSPACE(Q - I)           # r vectors, the first is the constant 1
  r := length of basis
  if r = 1: return [u]
  pieces := [u]
  for each v in basis except the constant:
      for each s in 0..p-1:
          for each piece w in pieces with deg w > 1:
              g := gcd(w, v - s)
              if 0 < deg g < deg w: replace w by g and w/g
      if length of pieces = r: return pieces
```

*Invariant.* The product of the pieces is $u$, and each piece is a product of some of the irreducible factors of $u$.

*A worked run.* Over $\mathbb F_2$ take $u=x^7+1$, with $r=3$ from the run above. The first nonconstant solution is $v=x^4+x^2+x$. For $s=0$ the gcd with $u$ is $x^3+x+1$ and for $s=1$ it is $x^4+x^2+x+1=(x+1)(x^3+x^2+1)$. So the pieces are $x^3+x+1$ and $x^4+x^2+x+1$. The second solution $v=x^6+x^5+x^3$ does nothing to $x^3+x+1$ and splits $x^4+x^2+x+1$: $\gcd(\cdot,v)=x^3+x^2+1$ and $\gcd(\cdot,v-1)=x+1$. The three pieces $x+1$, $x^3+x+1$, $x^3+x^2+1$ are the factors, and $r=3$ stops the loop.

*Correctness.* Suppose that after all basis vectors and all $s$ have been used, two irreducible factors $p_j\ne p_k$ are still in the same piece. Then every basis vector $v$ has $s_j(v)=s_k(v)$, since otherwise $\gcd(\text{piece},v-s)$ for $s=s_j(v)$ would have separated them. A linear combination of vectors with equal values at $j$ and $k$ again has equal values, so every solution of $v^p\equiv v$ has $s_j=s_k$. But by the Chinese remainder theorem there is a solution with $s_j=0$ and $s_k=1$. This contradiction shows that the pieces end as the $r$ irreducible factors.

*Cost.* The matrix and the null space take $O(n^3+n^2\log p)$ operations in $\mathbb F_p$. The splitting loop does $O(rp)$ gcds of degree at most $n$ in the worst case, each $O(n^2)$, so the loop is practical only for small $p$. For large $p$ use the next algorithm for the splitting.

**Algorithm C4.4.6.2.22 (random splitting with the exponent $(p-1)/2$, TAOCP eq. 4.6.2(20)).** The input is a squarefree monic $u$ over $\mathbb F_p$ with $p$ odd, together with the basis of solutions of $v^p\equiv v$ and the number $r$ of factors. The output is the irreducible factors.

Node: 4.6.2-alg-random-split · Lean: not yet stated

*The idea.* Form a random solution $v=\sum a_jv^{[j]}$ and replace each piece $w$ by $\gcd(w,v^{(p-1)/2}-1)$ and the quotient. By the splitting-power theorem each attempt splits a piece with $r\ge2$ factors with probability at least $4/9$, so $O(\log r)$ attempts are expected to be enough.

*The steps.*

```text
RANDOM_SPLIT(u, basis, r):
  pieces := [u]
  while length of pieces < r:
      choose a_j in 0..p-1 at random;  v := sum of a_j * basis[j]
      e := (p - 1) / 2
      for each piece w in pieces with deg w > 1:
          g := gcd(w, (v mod w)^e mod w  -  1)
          if 0 < deg g < deg w: replace w by g and w/g
  return pieces
```

*Invariant.* As for the previous algorithm, the pieces multiply to $u$.

*A worked run.* Over $\mathbb F_5$ with $u=x^5+2x^4+4x^3+4x+2$ and $e=2$, the solution $v=x^3+2x^2+2x$ has $v^2\equiv1\pmod u$, so the gcd is $u$ itself and nothing is split: this is one of the $8$ solutions counted above. The solution $v=x^4+x^2$ gives $\gcd(u,v^2-1)=x^2+x+1$, so the pieces are $x^2+x+1$ and $u/(x^2+x+1)=x^3+x^2+2x+2$. The sum $v=(x^3+2x^2+2x)+(x^4+x^2)$ gives $\gcd(u,v^2-1)=x+1$ and splits the cubic piece once more, so two attempts reach $r=3$ pieces.

*Correctness.* The pieces are always products of irreducible factors and the loop stops when there are $r$ of them. It terminates with probability $1$ by the probability bound.

*Cost.* Each attempt costs one power $v^e\bmod w$ in $O(\deg(w)^2\log p)$ operations per piece, so $O(n^2\log p)$ per attempt, and $O(\log r)$ expected attempts.

**Algorithm C4.4.6.2.23 (distinct-degree factorization, TAOCP Algorithm 4.6.2D).** The input is a monic squarefree $u$ over $\mathbb F_p$. The output is, for each degree $d$, the product $g_d$ of the irreducible factors of $u$ of degree $d$.

Node: Algorithm 4.6.2D · Lean: not yet stated

*The idea.* Keep $w=x^{p^d}\bmod v$, where $v$ is what remains of $u$. At step $d$ the gcd $\gcd(w-x,v)$ is the product of the remaining factors of degree $d$, since the smaller degrees have been removed. The loop stops when $2d>\deg v$, because then the remaining $v$ is irreducible or $1$.

*The steps.*

```text
DISTINCT_DEGREE(u):
  v := u;  w := x;  d := 0;  output := empty
  while 2*(d+1) <= deg v:
      d := d + 1
      w := (w^p) mod v                  # now w = x^(p^d) mod v
      g := gcd(w - x, v)
      if deg g > 0:
          add (d, g) to output
          v := v / g;  w := w mod v
  if deg v > 0: add (deg v, v) to output
  return output
```

*Invariant.* At the top of the loop, $v$ has no irreducible factor of degree at most $d$, and $w=x^{p^d}\bmod v$.

*A worked run.* Over $\mathbb F_3$ take $u=x^7+x^6+x^4+x=x(x+1)(x^2+1)(x^3+2x+1)$, which is squarefree. At $d=1$, $w=x^3$ and $g=\gcd(x^3-x,u)=x^2+x$. Then $v=x^5+x^2+2x+1$ of degree $5$. At $d=2$, $w=x^{9}\bmod v=2x^4+x^3+x^2+2x+2$ and $g=\gcd(w-x,v)=x^2+1$. Then $v=x^3+2x+1$ has degree $3<4$, so the loop stops and the last $v$ is output with degree $3$. The output is degree $1$: $x(x+1)$; degree $2$: $x^2+1$; degree $3$: $x^3+2x+1$.

*Correctness.* By the degree theorem, $\gcd(x^{p^d}-x,v)$ is the product of the irreducible factors of $v$ whose degree divides $d$. By the invariant the factors of degree below $d$ are gone, so the gcd holds the factors of degree exactly $d$. When the loop ends, $2(d+1)>\deg v$ and $v$ has no irreducible factor of degree at most $d$. A reducible $v$ would have a factor of degree at most $\deg v/2<d+1$, so $v$ is irreducible or $1$.

*Cost.* Each step raises $w$ to the $p$-th power modulo $v$ in $O(n^2\log p)$ operations and does one gcd of cost $O(n^2)$. With at most $n/2$ steps this is $O(n^3\log p)$ operations in $\mathbb F_p$.

A polynomial $g_d$ with more than one factor of degree $d$ is split by the same loop as in the previous algorithm, with the identity of the Cantor and Zassenhaus theorem: choose a random $t$ of degree below $2d$, take $\gcd(g,t^{(p^d-1)/2}-1)$, and repeat on the pieces.

*Example.* Over $\mathbb F_3$ the polynomial $g=x^2+x$ has degree $1$ factors, $d=1$ and exponent $1$. The gcd of $g$ with $t-1$ for $t=x$, $x+1$, $x+2$ is $1$, $x$, $x+1$. So $t=x+1$ and $t=x+2$ split $g$ and $t=x$ does not. For $d=2$ and $g=x^4+x^3+x+2$ over $\mathbb F_3$, of the $81$ polynomials $t$ of degree below $4$, exactly $40$ split $g$ (a proper factor from $\gcd(g,t^4-1)$), and $40/81$ equals $\tfrac12-\tfrac1{2\cdot3^4}$.

**Algorithm C4.4.6.2.24 (lifting a two-factor factorization, TAOCP exercise 4.6.2-22).** The input is $u\in\mathbb Z[x]$, a prime $p$, polynomials $V,W$ with $u\equiv VW\pmod p$ and $V$ monic, and the target exponent $E$. The output is $V,W$ with $u\equiv VW\pmod{p^E}$.

Node: 4.6.2-alg-hensel-lift · Lean: not yet stated

*The idea.* Find $a,b$ with $aV+bW\equiv1\pmod p$ once, then apply the proof of Hensel's lemma $E-1$ times. Each round fixes one more power of $p$.

*The steps.*

```text
HENSEL_LIFT(u, p, V, W, E):
  find a, b over F_p with a*V + b*W = 1, deg a < deg W, deg b < deg V   # extended gcd
  for e from 1 to E-1:
      h := (u - V*W) / p^e                       # exact division over Z
      f := (h*b) mod V   (arithmetic mod p)
      g := (h - f*W) / V (arithmetic mod p)      # exact over F_p
      V := V + p^e * f;  W := W + p^e * g
  return V, W
```

*Invariant.* Before the round $e$, $u\equiv VW\pmod{p^e}$ and $V$ is monic with the same degree as at the start.

*A worked run.* Take $u=x^4+x^3-3x^2+14x-4$, $p=7$, $V=x^2+3x+6$, $W=x^2+5x+4$, $a=1+6x$, $b=4+x$, $E=3$. Round $e=1$ has $h=-4-4x-4x^2-x^3$, $f=6$ and $g=6x$, so $V=x^2+3x+48$ and $W=x^2+47x+4$. Round $e=2$ has $h=-4-46x-4x^2-x^3$ again with $f=6$, $g=6x$, so $V=x^2+3x+342$ and $W=x^2+341x+4$ modulo $343$. In the symmetric range these are $x^2+3x-1$ and $x^2-2x+4$, and their product is $u$ over $\mathbb Z$.

*Correctness.* This is the proof of the Hensel theorem.

*Cost.* Each round does $O(n^2)$ multiplications of integers below $p^{E}$ and $O(n^2)$ operations modulo $p$, so $O(En^2)$ arithmetic operations in all. The size of the integers grows with $E\log p$.

**Algorithm C4.4.6.2.25 (factoring a primitive squarefree integer polynomial, TAOCP Algorithm 4.6.2F).** The input is a primitive squarefree $u\in\mathbb Z[x]$ of degree $n$ with leading coefficient $\ell$. The output is its irreducible factors in $\mathbb Z[x]$.

Node: Algorithm 4.6.2F · Lean: not yet stated

*The idea.* Pick a prime $p\nmid\ell$ for which $u$ is squarefree mod $p$ and factor mod $p$ with the methods above. Lift the factorization to $p^e$ with $p^e>2|\ell|B$ by Hensel's lemma. Then search the subsets of the lifted factors in order of size. Each subset gives a candidate by the recombination theorem, and a trial division by the candidate decides.

*The steps.*

```text
FACTOR_Z(u):
  choose p not dividing l with gcd(u mod p, u' mod p) = 1
  (V_1, ..., V_r) := monic irreducible factors of u mod p
  choose e with p^e > 2*|l|*B,  B := C(n-1, floor((n-1)/2)) * ||u||   # bound theorem, m = n-1
  lift (V_1, ..., V_r) to modulus p^e                    # repeated HENSEL_LIFT
  found := empty;  rest := u;  d := 1          # l(rest) replaces l after a factor is removed
  while 2*d <= r:
      for each subset S of the remaining factors with |S| = d
          (when 2*d = r keep only the subsets that contain V_1):
          c := symmetric reduction mod p^e of l(rest) * product of V_i for i in S
          if pp(c) divides rest over Z:
              add pp(c) to found;  rest := rest / pp(c);  remove S from the factors;  r := r - d
              restart the scan at the same d
      d := d + 1
  add rest to found if it has positive degree
  return found
```

*Invariant.* The product of the factors in `found` and `rest` is $u$, and $\mathrm{rest}\equiv\ell(\mathrm{rest})\prod V_i\pmod{p^e}$ over the remaining lifted factors.

*A worked run.* Take $u=x^4+4$, $p=5$. Modulo $5$, $x^4+4=x^4-1=(x-1)(x-2)(x-3)(x-4)$, so $r=4$. Here $n-1=3$ and $B=\binom31\sqrt{17}\approx12.37$, so $B=12$ and $p^e>24$ is enough, and $e=2$ gives $25$. Lifting gives the roots $6,8,17,19$ modulo $25$, the four solutions of $a^4\equiv-4$. The subsets of size $1$ give $x-6$, $x-8$, $x-17$, $x-19$, and none divides $u$. For $d=2=r/2$ only the subsets that contain the factor $x-6$ are tried. The pair $\{6,8\}$ gives $x^2-14x+48\equiv x^2+11x-2$, which does not divide $u$. The pair $\{6,17\}$ gives $x^2-23x+102\equiv x^2+2x+2$, which divides $u$. So $x^2+2x+2$ is found and the rest is $x^2-2x+2$. Now $r=2$ and $2d>r$, so the scan stops with the factors $x^2+2x+2$ and $x^2-2x+2$.

*Correctness.* By the recombination theorem every proper factor of the current polynomial shows up as a candidate for some subset of the lifted factors. A candidate that divides the current polynomial and is found at the smallest size $d$ is irreducible: a proper factorization of it would correspond to two subsets of smaller sizes, which were all tried without success. When the scan ends, the rest is irreducible by the same argument, since any factorization splits the remaining lifted factors into two subsets and one has at most half of them. Trial division makes a false candidate impossible. The restriction to subsets containing the first factor when $2d=r$ is valid because a subset and its complement give a factor and its cofactor, and exactly one of them contains the first factor.

*Cost.* The subset scan has up to $2^{r-1}$ candidates, each with one trial division, and this is the weak point of the method. For random polynomials $r$ is small. The Hensel steps cost $O(en^2)$ word operations. For the case $r$ large, the book mentions the algorithm of Lenstra, Lenstra and Lovász, with polynomial running time.

**Algorithm C4.4.6.2.26 (a gcd over $\mathbb Z$ from a gcd modulo a prime, TAOCP eqs. 4.6.2(24) to 4.6.2(27)).** The input is primitive $u,v\in\mathbb Z[x]$. The output is $\gcd(u,v)$.

Node: 4.6.2-alg-modular-gcd · Lean: not yet stated

*The idea.* Let $\gamma=\gcd(\ell(u),\ell(v))$. Pick a prime $p\nmid\gamma$ and compute the monic gcd $q$ modulo $p$. If $q=1$ stop. Otherwise form the candidate $c=$ symmetric reduction of $\gamma q$ and test it by trial division of $u$ and $v$ over $\mathbb Z$ (after taking the primitive part). A failed test means an unlucky prime or a coefficient bound that exceeded $p$; try another prime, or combine several by the Chinese remainder theorem.

*The steps.*

```text
MODULAR_GCD(u, v):
  gamma := gcd(l(u), l(v))
  repeat:
      choose a new prime p not dividing gamma
      q := monic gcd of (u mod p, v mod p)
      if q = 1: return 1
      if deg q is larger than the smallest degree seen so far: continue
      c := symmetric reduction of gamma * q mod p        # or CRT over several primes
      c := primitive part of c
      if c divides u and c divides v over Z: return c
```

*Invariant.* Every common divisor of $u,v$ over $\mathbb Z$ reduces to a divisor of $q$, so $\deg q\ge\deg\gcd(u,v)$ for every admissible prime.

*A worked run.* For $U=(x^2+x+1)(2x-3)(x+4)$ and $V=(x^2+x+1)(x-5)(3x+1)$ one has $\gamma=\gcd(2,3)=1$. The prime $11$ gives $q=x^3+5x^2+5x+4$. This candidate divides $U$ but leaves the remainder $99x^2+99x+99$ on dividing $V$, so $11$ is rejected. The prime $13$ gives $q=x^2+x+1$, which divides both polynomials, so the gcd is $x^2+x+1$.

*Correctness.* A candidate $c$ that divides both $u$ and $v$ divides the true gcd $d$. By the theorem, $\deg d\le\deg q=\deg c$, so $c$ and $d$ have the same degree and agree up to a constant, and the primitive part is the gcd. If the prime is unlucky, or $p$ is too small for the coefficients of $\gamma d$ to lie in the symmetric range, the candidate fails the division and the loop tries another prime. Only finitely many primes are unlucky and the coefficient bound is finite, so some prime succeeds.

*Cost.* One gcd modulo $p$ per prime, $O(n^2)$ word operations, and one trial division per prime. Unlucky primes are rare.

**Example C4.4.6.2.27 (factoring a polynomial over $\mathbb F_2$ by hand, added by C4).** Over $\mathbb F_2$ let $u=x^8+x^7+x^5+x^4+x^3+1$. The squarefree split, the matrix $Q$, the null space and Berlekamp's splitting give $u=(x+1)(x^2+x+1)^2(x^3+x+1)$.

Node: 4.6.2-ex-f2 · Lean: not yet stated

*The squarefree split.* Modulo $2$ the terms $ku_kx^{k-1}$ of the derivative with even $k$ vanish, so $u'=x^6+x^4+x^2$. Euclid's algorithm gives $d=\gcd(u,u')=x^4+x^2+1$ and $w=u/d=x^4+x^3+x^2+1$. The derivative of $d$ is $0$, so $d=v(x^2)=v(x)^2$ with $v=x^2+x+1$. This $v$ has no root in $\mathbb F_2$, so it is irreducible, and it enters $u$ with multiplicity $2$. The polynomial $w$ has $\gcd(w,w')=1$, so it is squarefree, and its factors enter $u$ once.

*The matrix.* For $w$ of degree $4$ the rows of $Q$ are $x^{2k}\bmod w$ for $k=0,1,2,3$: $1$, $x^2$, $x^4\equiv x^3+x^2+1$ and $x^6\equiv x^3+x^2+x$. As coefficient lists from $x^0$ to $x^3$ the rows of $Q-I$ are $0000$, $0110$, $1001$ and $0110$.

*The null space.* Row $0$ is zero and gives the constant vector $1000$. Row $1$ takes the pivot in column $1$, and adding column $1$ to column $2$ clears the row. Row $2$ is then $1001$; it takes the pivot in column $0$, and adding column $0$ to column $3$ clears it. Row $3$ is then $0100$, with its only entry in the pivot column $1$ of row $1$, so it gives the vector $0101$, that is $v=x^3+x$. The null space has dimension $2$, so $w$ has two irreducible factors.

*The splitting.* $\gcd(w,x^3+x)=x+1$ and $\gcd(w,x^3+x+1)=x^3+x+1$. The cubic has no root in $\mathbb F_2$, so it is irreducible, as the count of factors also says. Hence $w=(x+1)(x^3+x+1)$ and $u=(x+1)(x^2+x+1)^2(x^3+x+1)$. Multiplying out the right side gives back the eight coefficients $1,1,0,1,1,1,0,0,1$ of $u$ from $x^8$ down to $x^0$.

### The exercises

The table lists the 41 exercises of Section 4.6.2. The ratings and the marks are those of the printed book, and the kinds are those of the solution files of X2. The triangle marks an exercise that the book recommends, and M and HM mark mathematical and higher mathematical content.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.6.2-1 | 24 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.2-1 |
| 4.6.2-2 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.2-2 |
| 4.6.2-3 | 25 | M | K1 | not yet stated | X2, Exercise 4.6.2-3 |
| 4.6.2-4 | 28 | HM | K3 | not yet stated | X2, Exercise 4.6.2-4 |
| 4.6.2-5 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.2-5 |
| 4.6.2-6 | 21 | M | K1 | not yet stated | X2, Exercise 4.6.2-6 |
| 4.6.2-7 | 22 | M | K1 | not yet stated | X2, Exercise 4.6.2-7 |
| 4.6.2-8 | 20 | HM | K1 | not yet stated | X2, Exercise 4.6.2-8 |
| 4.6.2-9 | 20 |  | K5 | not yet stated | X2, Exercise 4.6.2-9 |
| 4.6.2-10 | 21 | ▶ | K3 | not yet stated | X2, Exercise 4.6.2-10 |
| 4.6.2-11 | 22 |  | K3 | not yet stated | X2, Exercise 4.6.2-11 |
| 4.6.2-12 | 22 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.2-12 |
| 4.6.2-13 | 25 | M | K3 | not yet stated | X2, Exercise 4.6.2-13 |
| 4.6.2-14 | 25 | M | K5 | not yet stated | X2, Exercise 4.6.2-14 |
| 4.6.2-15 | 27 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.2-15 |
| 4.6.2-16 | 30 | M | K1 | not yet stated | X2, Exercise 4.6.2-16 |
| 4.6.2-17 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.2-17 |
| 4.6.2-18 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.2-18 |
| 4.6.2-19 | 20 | M | K1 | not yet stated | X2, Exercise 4.6.2-19 |
| 4.6.2-20 | 33 | HM | K1 | not yet stated | X2, Exercise 4.6.2-20 |
| 4.6.2-21 | 32 | HM | K1 | not yet stated | X2, Exercise 4.6.2-21 |
| 4.6.2-22 | 24 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.2-22 |
| 4.6.2-23 | 23 | HM | K1 | not yet stated | X2, Exercise 4.6.2-23 |
| 4.6.2-24 | 20 | M | K5 | not yet stated | X2, Exercise 4.6.2-24 |
| 4.6.2-25 | 25 | M | K3 | not yet stated | X2, Exercise 4.6.2-25 |
| 4.6.2-26 | 20 |  | K5 | not yet stated | X2, Exercise 4.6.2-26 |
| 4.6.2-27 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.2-27 |
| 4.6.2-28 | 25 | M | K3 | not yet stated | X2, Exercise 4.6.2-28 |
| 4.6.2-29 | 22 | M | K1 | not yet stated | X2, Exercise 4.6.2-29 |
| 4.6.2-30 | 25 | M | K1 | not yet stated | X2, Exercise 4.6.2-30 |
| 4.6.2-31 | 30 | HM | K1 | not yet stated | X2, Exercise 4.6.2-31 |
| 4.6.2-32 | 30 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.2-32 |
| 4.6.2-33 | 18 | M | K2 | not yet stated | X2, Exercise 4.6.2-33 |
| 4.6.2-34 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.2-34 |
| 4.6.2-35 | 22 | M | K5 | not yet stated | X2, Exercise 4.6.2-35 |
| 4.6.2-36 | 27 | M | K5 | not yet stated | X2, Exercise 4.6.2-36 |
| 4.6.2-37 | 24 | HM | K1 | not yet stated | X2, Exercise 4.6.2-37 |
| 4.6.2-38 | 27 | HM | K1 | not yet stated | X2, Exercise 4.6.2-38 |
| 4.6.2-39 | 42 | HM | K1 | not yet stated | X2, Exercise 4.6.2-39 |
| 4.6.2-40 | 20 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.2-40 |
| 4.6.2-41 | 47 | M | K9 | not yet stated | X2, Exercise 4.6.2-41 |

Exercises 1 and 2 count polynomials with a linear factor and the squarefree polynomials modulo $p$. Exercises 3 to 8 prove the tools of the section: the Chinese remainder theorem, the generating function and average number of irreducible factors, Lagrange's identity, the splitting identity and the independence of the null space vectors. Exercises 9 to 15 are hand computations and a square root algorithm: the table of reciprocals modulo $101$, the factorization of the example of degree $8$ in eq. 4.6.2(22) modulo $2$ and $5$, the number and the form of the factors of $x^4+1$ modulo each prime, Zassenhaus's computation of the useful values of $s$, and the square root modulo a prime. Exercises 16 and 17 are about finite fields. Exercises 18 to 25 are about factoring over the integers: reduction to the monic case, Eisenstein's criterion, the coefficient bounds in one and several variables, Hensel's lemma and its use, finiteness of the bad primes, and factorization over the rationals. Exercises 26 to 31 are about the degrees of the factors and the distinct-degree method: the set of possible degrees by bit strings, the irreducibility of almost every integer polynomial, the lucky case, the probability bound of the identity, the trace trick for $p=2$, and the number of irreducible polynomials with a given value. Exercise 32 is about cyclotomic polynomials. Exercises 33 to 36 are about squarefree factorization. Exercises 37 to 41 are the cycle type of a random permutation, Perron's criterion, succinct proofs of irreducibility, Wang's leading coefficient trick and an open question on the size of factors.

### Lean

The project tamnd/taocp-lean has no file for Section 4.6.2. Each Mathlib name below was checked with `#check` against Mathlib. The Frobenius identity is `ZMod.expand_card` (it states `expand (ZMod p) p f = f ^ p`). The roots of $X^q-X$ over a finite field with $q$ elements are all its elements: `FiniteField.roots_X_pow_card_sub_X`. Separability: `Polynomial.separable_def` says that $f$ is separable when it is coprime to its derivative, `PerfectField.separable_iff_squarefree` says that separable and squarefree agree over a perfect field, and the instance `PerfectField.ofFinite` makes every finite field perfect, so the squarefree test of this chapter is the case of `ZMod p`. The Chinese remainder theorem for ideals is `Ideal.quotientInfRingEquivPiQuotient`, and the polynomial form has not been connected to it. For Hensel's lemma Mathlib has `hensels_lemma`, which turns an approximate root $a$ in the $p$-adic integers, with $\|F(a)\|<\|F'(a)\|^2$, into an exact root. The factor form used in this chapter, with the pair $a,b$, was not found, so it is not yet stated. A Berlekamp or Cantor and Zassenhaus statement was not found either. For the coefficient bound, `Polynomial.mahlerMeasure_mul` states that the Mahler measure is multiplicative over $\mathbb C[X]$, `Polynomial.leadingCoeff_le_mahlerMeasure` bounds the leading coefficient by it, and `Polynomial.norm_coeff_le_choose_mul_mahlerMeasure` is the Mignotte form $\|p_n\|\le\binom{\deg p}{n}M(p)$. Mathlib defines the measure by an integral, and `Polynomial.mahlerMeasure_eq_leadingCoeff_mul_prod_roots` shows that it equals the product $|u_n|\prod_j\max(1,|\alpha_j|)$ of this chapter, so these lemmas are items (ii) and (iii) of the bound theorem above. Item (i), $M(u)\le\|u\|$, is `Polynomial.mahlerMeasure_le_sqrt_sum_sq_norm_coeff`, proved there by Jensen's inequality and Parseval's identity instead of the root reflection of this chapter. The proofs of this chapter were not formalized. Their examples were checked with short Python scripts that use only the standard library.

### Notes and history

The handbook proves the polynomial Frobenius identity, the squarefree test, the Chinese remainder theorem for polynomials, the count of solutions of $v^p\equiv v$ and the number of factors by the rank of $Q-I$, the splitting power with the $4/9$ bound, the degree theorem behind distinct-degree factorization, the Cantor and Zassenhaus identity, Hensel's lemma with uniqueness, the weaker Mignotte form of the coefficient bound, the recombination step and the modular gcd test. It does not prove the sharper binomial bound of the book (Exercise 4.6.2-20), the bounds for several variables (Exercise 4.6.2-21), the probability bound for $d>1$ (Exercise 4.6.2-29; the case $d=2$, $p=3$ was checked on all $81$ polynomials), the running time claims for the Lenstra, Lenstra and Lovász method, or the claim of the book about fast algorithms for large $p$. The multivariate paragraph of the book, which works modulo $x_j-a_j$ in the role of $p$, is not covered.

The book's historical notes say that Legendre (1785) found the linear factors of a polynomial modulo $p$ by means of $\gcd(x^{p-1}-1,f)$ and gcds with $(x+s)^{(p-1)/2}\pm1$, that the degree-separation technique was found by Gauss before 1800 and by Galois (1830), and was explained by Serret in 1866. Berlekamp found the null space method in 1967 (Bell System Technical Journal 46). His randomized method for large $p$ appeared in 1970 (Mathematics of Computation 24) and was refined by Moenck (1977), Rabin (1980) and Cantor and Zassenhaus (1981). Butler observed in 1954 that $Q-I$ has rank $n-r$, and the book says this is implicit in earlier work of Petr (1937). Zassenhaus (1969) determined the useful values of $s$ in Berlekamp's method. For the integers, the book names Newton (1707) for linear and quadratic factors, and N. Bernoulli (1708) and von Schubert (1793) for a finite method that finds the factors of any given degree, rediscovered by Kronecker about 90 years later, and says that those methods are very inefficient from degree five on. The book names W. S. Brown and G. E. Collins for the Chinese remainder approach to the gcd, and Moses and Yun for Hensel's method for it, and Wang for the multivariate case.

The outline of this volume lists the items of Section 4.6.2 under labels of its own (equations and algorithm letters). The map of the project has nodes for the 41 exercises of this section only, so the other Node lines of this chapter use the outline labels and are not found in the map.
