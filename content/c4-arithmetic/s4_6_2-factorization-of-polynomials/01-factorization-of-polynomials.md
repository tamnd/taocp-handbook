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

A gcd tells whether two polynomials share a factor, but not what the factors are. Section 4.6.2 answers the harder question, how to split a polynomial into irreducible factors, and the answer depends sharply on the coefficient ring. Over a prime field $\mathbb F_p$ the problem can be solved completely, by Berlekamp's null space method, which counts the factors before it finds any, or by separating the factors by degree and splitting each degree class with random choices. Over $\mathbb Z$ the problem is reduced to $\mathbb F_p$: factor modulo a prime, lift the factors to a power $p^e$ with Hensel's lemma, and recover the true factors by trying products of lifted factors against the original polynomial. The same modular idea gives a gcd over $\mathbb Z$ from gcds modulo primes, and the section ends by noting that the plan carries over to several variables. The reader needs the division and gcd algorithms of Section 4.6.1, the Chinese remainder theorem of Section 4.3.2, the finite fields of P6 and some linear algebra from P2; Section 4.6.3 supplies the powering that large primes require.

### The ideas

Repeated factors come first, because every later method assumes that there are none. If $v^2$ divides $u$, then $v$ divides $u'$, so $\gcd(u,u')$ reveals the repeated part. Over $\mathbb F_p$ one case needs care: $u'$ can vanish without $u$ being constant, and then $u$ is a $p$-th power. The identity $v(x)^p=v(x^p)$ settles that case.

Now let $u=p_1\cdots p_r$ be squarefree with distinct irreducible factors $p_j$. By the Chinese remainder theorem a polynomial of degree below $\deg u$ is the same thing as a tuple of residues modulo the $p_j$. Choose the residues to be constants $s_j\in\mathbb F_p$, and let $v$ be the polynomial that the tuple determines. Then $v^p\equiv v\pmod u$, because $s_j^p=s_j$, and conversely every solution of $v^p\equiv v$ arises this way. The map $v\mapsto v^p$ is linear over $\mathbb F_p$, so the solutions form a vector space of size $p^r$, and a matrix $Q$ describes the map. Hence the dimension of the null space of $Q-I$ is $r$, the number of irreducible factors, and linear algebra has counted them without finding one.

A solution $v$ also finds them. If $s_1\ne s_2$ then $\gcd(u,v-s_1)$ contains $p_1$ and not $p_2$, so trying $s=0,1,\dots,p-1$ cuts $u$ into pieces. For large $p$ that is too many gcds. Instead one gcd with $v^{(p-1)/2}-1$ keeps each factor with probability about one half, and a few random choices of $v$ finish the job.

Degree is a second handle. An irreducible polynomial of degree $d$ divides $x^{p^m}-x$ exactly when $d\mid m$, so $\gcd(x^{p^d}-x,u)$ collects the factors whose degree divides $d$, and a loop on $d$ separates the factors by degree. A class of several factors of the same degree is split with the same random trick, applied inside the field of $p^d$ elements.

Over $\mathbb Z$ a small prime is enough. A factorization $u=vw$ over $\mathbb Z$ gives $u\equiv vw\pmod p$ for every $p$, and Hensel's lemma lifts a factorization modulo $p$ with coprime factors to a unique one modulo $p^e$. When $p^e$ exceeds twice a bound on the coefficients of every factor of lower degree, multiplied by the leading coefficient of $u$ when $u$ is not monic, each true factor of lower degree comes from a product of lifted factors reduced to the range $[-p^e/2,p^e/2)$. So the work is to factor mod $p$, lift, and try subsets of the lifted factors. There can be $2^{r-1}$ subsets, and that is the weak point of the method.

A gcd over $\mathbb Z$ needs no factoring at all. The gcd of $u$ and $v$ modulo a prime $p$ is a multiple of the true gcd reduced modulo $p$. If $p$ does not divide $\gcd(\ell(u),\ell(v))$, the true gcd keeps its degree modulo $p$, so a gcd of degree $0$ modulo one such prime proves that $u$ and $v$ are coprime over $\mathbb Z$. A gcd of larger degree is only a candidate to be tested, and only finitely many primes give a candidate that fails.

### Definitions, results and proofs

Everything starts with what it means for a polynomial to have no repeated factor, and with the derivative as the test.

**Definition C4.4.6.2.1 (squarefree polynomial, factorization into distinct irreducibles, TAOCP eqs. 4.6.2(1) to 4.6.2(4)).** Let $F$ be a field. A polynomial $u\in F[x]$ is squarefree when no polynomial $d$ of positive degree has $d^2\mid u$. For $F=\mathbb F_p$ and a monic $u$ the factorization $u=p_1^{e_1}\cdots p_r^{e_r}$ has distinct monic irreducible $p_j$ and exponents $e_j\ge1$. The derivative is $u'=\sum_k k\,u_kx^{k-1}$, taken modulo $p$.

Node: 4.6.2-def-squarefree · Lean: `Polynomial.Separable`, `Polynomial.separable_def` and, over a perfect field, `PerfectField.separable_iff_squarefree`, from Mathlib

The letter $p$ names the prime, so the irreducible factors are written $p_j$ only inside a factorization and the letter $q$ names a single irreducible polynomial elsewhere. The product rule $(vw)'=v'w+vw'$ holds for this derivative because it holds for the formal derivative over any commutative ring.

For $u=(x^2+2)^2(x+3)=x^5+3x^4+4x^3+2x^2+4x+2$ over $\mathbb F_5$ the exponents are $e_1=2$ for $x^2+2$ and $e_2=1$ for $x+3$, so $u$ is not squarefree. The factor $x^2+2$ is irreducible because $-2\equiv3$ is not a square modulo $5$, the squares being $0,1,4$.

The derivative is useful only if the $p$-th powers can be handled, and they can, by the identity that the whole section leans on.

**Theorem C4.4.6.2.2 (the $p$-th power of a polynomial, TAOCP eq. 4.6.2(5)).** Let $p$ be prime and $v\in\mathbb F_p[x]$. Then $v(x)^p=v(x^p)$. Hence if $u'=0$ and $u\in\mathbb F_p[x]$ then $u(x)=v(x)^p$ for a polynomial $v$ with $v(x^p)=u(x)$.

Node: 4.6.2-(5) · Lean: `ZMod.expand_card` (it states `expand (ZMod p) p f = f ^ p`), from Mathlib

The identity says that raising to the $p$-th power is a ring homomorphism of $\mathbb F_p[x]$, the Frobenius map, and that it fixes every coefficient. The second sentence is the case that arises when $\gcd(u,u')=u$. The proof has two ingredients, the binomial theorem in characteristic $p$ and Fermat's little theorem for the coefficients.

*Proof.* The binomial coefficient $\binom pk$ is divisible by $p$ for $0<k<p$, because $p$ divides $p!$ and not $k!\,(p-k)!$. So $(a+b)^p=a^p+b^p$ in every commutative ring of characteristic $p$. By induction on the number of terms, $(\sum_k c_kx^k)^p=\sum_kc_k^px^{kp}$. Fermat's little theorem gives $c_k^p=c_k$ for each $c_k\in\mathbb F_p$. So $v(x)^p=\sum_kc_kx^{kp}=v(x^p)$. If $u'=0$ then $ku_k=0$ in $\mathbb F_p$ for all $k$, so $u_k=0$ unless $p\mid k$. Hence $u(x)=\sum_ju_{jp}x^{jp}=v(x^p)$ with $v(y)=\sum_ju_{jp}y^j$, and the first part gives $v(x^p)=v(x)^p$. $\square$

Over $\mathbb F_5$ take $v=x^2+2x+3$. Then $v^5=x^{10}+2x^5+3=v(x^5)$, and the derivative $10x^9+10x^4$ is $0$, as the theorem predicts for a $p$-th power.

With the $p$-th power case under control, the derivative gives an exact test for repeated factors.

**Theorem C4.4.6.2.3 (a polynomial is squarefree if and only if it is coprime to its derivative, TAOCP eqs. 4.6.2(2) to 4.6.2(4)).** Let $u\in\mathbb F_p[x]$ be nonzero. Then $u$ is squarefree if and only if $\gcd(u,u')=1$.

Node: 4.6.2-thm-gcd-derivative · Lean: `Polynomial.separable_def` and `PerfectField.separable_iff_squarefree`, from Mathlib, with the instance `PerfectField.ofFinite` for a finite field

The theorem gives a three-way test. If the gcd $d$ is $1$, the polynomial is squarefree and the later steps apply. If $1\ne d\ne u$ then $d$ is a proper factor, and both $d$ and $u/d$ are smaller problems. If $d=u$ then $u'=0$ and the previous theorem makes $u$ a $p$-th power. The statement can fail over a field that is not perfect, which is why the proof must go through the $p$-th power theorem and the fact that Frobenius is the identity on $\mathbb F_p$.

*Proof.* Suppose $u=v^2w$ with $\deg v>0$. Then $u'=2vv'w+v^2w'$ is a multiple of $v$, so $v\mid\gcd(u,u')$ and the gcd is not $1$. Conversely suppose the gcd is not $1$. Let $q$ be an irreducible common divisor of $u$ and $u'$, and write $u=qw$. Then $u'=q'w+qw'$, so $q\mid q'w$. If $q\nmid w$ then $q\mid q'$ because $q$ is irreducible, and $\deg q'<\deg q$ forces $q'=0$. By the previous theorem $q=g(x)^p$ for a polynomial $g$ of positive degree, which contradicts the irreducibility of $q$, since $g$ is a proper factor when $p\ge2$. So $q\mid w$ and $q^2\mid u$. Hence $u$ is not squarefree. $\square$

For $u=(x^2+2)^2(x+3)$ over $\mathbb F_5$ the derivative is $u'=2x^3+2x^2+4x+4$ and $\gcd(u,u')=x^2+2$. This is neither $1$ nor $u$, so $u$ has the proper factor $x^2+2$. The quotient $u/\gcd=x^3+3x^2+2x+1=(x^2+2)(x+3)$ is squarefree, and indeed its gcd with its derivative is $1$.

Berlekamp's method represents a squarefree $u$ as a product of fields, and for that it needs the Chinese remainder theorem for polynomials.

**Theorem C4.4.6.2.4 (the Chinese remainder theorem for polynomials, TAOCP exercise 4.6.2-3, used in eq. 4.6.2(7)).** Let $F$ be a field and let $u_1,\dots,u_r\in F[x]$ be nonconstant and pairwise coprime. For any $w_1,\dots,w_r\in F[x]$ there is exactly one $v\in F[x]$ with $\deg v<\deg u_1+\cdots+\deg u_r$ and $v\equiv w_j\pmod{u_j}$ for $1\le j\le r$.

Node: 4.6.2-(7) · Lean: not yet stated

This is the tool that turns a squarefree $u=p_1\cdots p_r$ into a tuple $(s_1,\dots,s_r)$ of constants. The proof is a dimension count: a linear map between spaces of the same dimension is onto as soon as it is one-to-one. Mathlib has a Chinese remainder theorem for ideals, but the polynomial form here is not derived from it.

*Proof.* Let $N=\sum_j\deg u_j$ and let $V$ be the space of polynomials of degree below $N$, of dimension $N$ over $F$. The map $\phi:V\to\prod_jF[x]/(u_j)$ with $\phi(v)=(v\bmod u_1,\dots,v\bmod u_r)$ is $F$-linear, and its target has dimension $\sum_j\deg u_j=N$. If $\phi(v)=0$ then every $u_j$ divides $v$, and since the $u_j$ are pairwise coprime their product divides $v$. The product has degree $N$ and $\deg v<N$, so $v=0$. Hence $\phi$ is injective, and it is bijective because the dimensions agree. Each target tuple $(w_j\bmod u_j)$ has one preimage. $\square$

Over $\mathbb F_5$ let $u_1=x+1$, $u_2=x^2+2$, $w_1=3$ and $w_2=x+1$, so that $N=3$. The polynomial $v=x^2+x+3$ has $v(-1)=1-1+3=3$, so $v\equiv3\pmod{x+1}$, and modulo $x^2+2$ one has $x^2\equiv-2$, so $v\equiv-2+x+3=x+1$. The theorem says that $v$ is the only polynomial of degree below $3$ with these residues: the $125$ polynomials of degree below $3$ correspond one-to-one to the $5\cdot25=125$ pairs of residues.

Next comes the polynomial that makes the constants appear.

**Theorem C4.4.6.2.5 (the polynomial $x^p-x$, TAOCP eqs. 4.6.2(9) and 4.6.2(10)).** In $\mathbb F_p[x]$ one has $x^p-x=\prod_{s=0}^{p-1}(x-s)$. Consequently $v^p-v=\prod_{s=0}^{p-1}(v-s)$ for every polynomial $v\in\mathbb F_p[x]$, and the $p$ factors $v-s$ are pairwise coprime.

Node: 4.6.2-(9) · Lean: `FiniteField.roots_X_pow_card_sub_X`, from Mathlib (the roots of $X^q-X$ over a finite field with $q$ elements are all its elements)

The identity shows that a solution of $v^p\equiv v\pmod u$ is congruent to a constant modulo each irreducible factor of $u$, and that the gcds $\gcd(u,v-s)$ over all $s$ multiply to $u$. Its proof compares two monic polynomials of degree $p$, one dividing the other.

*Proof.* Each $s\in\{0,\dots,p-1\}$ satisfies $s^p=s$ by Fermat, so each $x-s$ divides $x^p-x$. The $p$ polynomials $x-s$ are pairwise coprime, since two of them differ by a nonzero constant. So their product, which is monic of degree $p$, divides $x^p-x$, which is monic of degree $p$. Hence they are equal. For the second claim substitute $v$ for $x$. Two factors $v-s$ and $v-s'$ differ by the nonzero constant $s'-s$, so a common divisor is a unit. $\square$

For $p=5$ the product $x(x-1)(x-2)(x-3)(x-4)$ equals $x^5-10x^4+35x^3-50x^2+24x$ over $\mathbb Z$, and reduced modulo $5$ this is $x^5+4x=x^5-x$.

Now the solutions of $v^p\equiv v$ can be described completely.

**Theorem C4.4.6.2.6 (the solutions of $v^p\equiv v$, TAOCP eq. 4.6.2(8)).** Let $u=p_1\cdots p_r$ be squarefree and monic over $\mathbb F_p$, with $p_j$ irreducible and distinct. A polynomial $v$ with $\deg v<\deg u$ satisfies $v^p\equiv v\pmod u$ if and only if there are constants $s_1,\dots,s_r\in\mathbb F_p$ with $v\equiv s_j\pmod{p_j}$ for all $j$. So there are exactly $p^r$ solutions, and they form a vector space over $\mathbb F_p$.

Node: 4.6.2-(8) · Lean: not yet stated

This is the heart of Berlekamp's method. The $p$ constants are the trivial solutions, and any other solution carries information about the factors. Because the solutions form a space with $p^r$ elements, its dimension is $r$.

*Proof.* If $v\equiv s_j\pmod{p_j}$ with $s_j\in\mathbb F_p$, then $v^p\equiv s_j^p=s_j\equiv v\pmod{p_j}$ for each $j$. The $p_j$ are pairwise coprime, so $v^p\equiv v\pmod u$. Conversely suppose $v^p\equiv v\pmod u$. Then $u$ divides $v^p-v=\prod_s(v-s)$. Each $p_j$ is irreducible, hence prime in $\mathbb F_p[x]$, so it divides some factor $v-s_j$. That is $v\equiv s_j\pmod{p_j}$. By the Chinese remainder theorem each tuple $(s_1,\dots,s_r)\in\mathbb F_p^r$ gives exactly one $v$ of degree below $\deg u$, so there are $p^r$ solutions. The set of solutions is closed under addition and under multiplication by constants, because $(v_1+v_2)^p=v_1^p+v_2^p$ and $(cv)^p=c^pv^p=cv^p$. $\square$

Let $u=(x+1)(x^2+2)(x^2+x+1)=x^5+2x^4+4x^3+4x+2$ over $\mathbb F_5$. Both quadratics are irreducible, since $-2\equiv3$ and $1-4\equiv2$ are not squares modulo $5$, so $r=3$ and the theorem predicts $5^3=125$ solutions among the $5^5=3125$ polynomials of degree below $5$. This polynomial $u$ and its factors serve as the running example through the next theorems.

A solution is a tool only if it can be computed, and for that the condition $v^p\equiv v$ is turned into a statement about a matrix. First, though, the useful property of a solution, that it cuts $u$ into pieces.

**Theorem C4.4.6.2.7 (splitting by $\gcd(u,v-s)$, TAOCP eq. 4.6.2(14)).** Let $u$ be monic and squarefree over $\mathbb F_p$ and let $v$ satisfy $v^p\equiv v\pmod u$. Then $u=\prod_{s=0}^{p-1}\gcd(u,v-s)$, with pairwise coprime factors. If $v\equiv s_j\pmod{p_j}$ for the irreducible factors $p_j$ of $u$, then $\gcd(u,v-s)$ is the product of those $p_j$ with $s_j=s$.

Node: 4.6.2-(14) · Lean: not yet stated

So one solution $v$ cuts $u$ into at most $p$ pieces, and into at least two nonconstant pieces as soon as $v$ takes two different values $s_j$ on the factors. A constant $v$ gives no cut. The proof only has to say which $p_j$ divide $v-s$.

*Proof.* A prime $p_j$ divides $v-s$ if and only if $s_j=s$, since $v\equiv s_j\pmod{p_j}$ and two constants that are congruent modulo $p_j$ are equal. Hence $\gcd(u,v-s)=\prod_{j:s_j=s}p_j$, because $u$ is squarefree and a divisor of $u$ is a product of some of the $p_j$. Each $p_j$ has exactly one value $s_j$, so each $p_j$ occurs in exactly one gcd, and the product of the $p$ gcds is $u$. $\square$

In the $\mathbb F_5$ example take $v=x^3+2x^2+2x$. The gcds $\gcd(u,v-s)$ for $s=0,1,2,3,4$ are $1$, $x^2+2$, $1$, $1$ and $x^3+2x^2+2x+1$. Their product is $u$, so $v$ takes the value $1$ on $x^2+2$ and the value $4$ on the other two factors, and it separates the quadratic $x^2+2$ from the rest.

To find the solutions one needs a matrix.

**Theorem C4.4.6.2.8 (the matrix of the Frobenius map, TAOCP eqs. 4.6.2(11) to 4.6.2(13)).** Let $u$ be monic of degree $n$ over $\mathbb F_p$. Define $Q=(q_{k,j})_{0\le k,j<n}$ by $x^{pk}\equiv\sum_jq_{k,j}x^j\pmod u$. A polynomial $v=\sum_{j<n}v_jx^j$ satisfies $v^p\equiv v\pmod u$ if and only if $(v_0,\dots,v_{n-1})\,Q=(v_0,\dots,v_{n-1})$.

Node: 4.6.2-(13) · Lean: not yet stated

The map $v\mapsto v^p\bmod u$ is $\mathbb F_p$-linear on the space of polynomials of degree below $n$, and $Q$ is its matrix in the basis $1,x,\dots,x^{n-1}$, acting on row vectors: row $k$ of $Q$ is the image of the basis vector $x^k$. So the solutions are the left eigenvectors of $Q$ for the eigenvalue $1$, that is, the null space of $Q-I$.

*Proof.* Since $(a+b)^p=a^p+b^p$ and $(cv)^p=cv^p$ for $c\in\mathbb F_p$, the map $\sigma(v)=v^p\bmod u$ is linear. By eq. (5), $\sigma(v)=\sum_kv_kx^{pk}\bmod u$, which is $\sum_kv_k\sum_jq_{k,j}x^j$. Its coefficient vector is $(v_0,\dots,v_{n-1})Q$. Hence $v^p\equiv v$ means $vQ=v$ as coefficient vectors, since both sides have degree below $n$. $\square$

For $u=x^5+2x^4+4x^3+4x+2$ over $\mathbb F_5$ the rows of $Q$ are $x^{5k}\bmod u$ for $k=0,\dots,4$, written as coefficient lists from $x^0$ up to $x^4$:

| $k$ | $x^{5k}\bmod u$, coefficients $(q_{k,0},\dots,q_{k,4})$ |
|---|---|
| $0$ | $(1,0,0,0,0)$ |
| $1$ | $(3,1,0,1,3)$ |
| $2$ | $(2,4,4,2,1)$ |
| $3$ | $(0,2,4,0,2)$ |
| $4$ | $(3,1,2,3,0)$ |

The vector $v=(0,2,2,1,0)$, the polynomial $x^3+2x^2+2x$ of the last example, satisfies $vQ=2\cdot(3,1,0,1,3)+2\cdot(2,4,4,2,1)+(0,2,4,0,2)=(6+4+0,\,2+8+2,\,0+8+4,\,2+4+0,\,6+2+2)=(10,12,12,6,10)\equiv(0,2,2,1,0)=v$ modulo $5$, which confirms that it is a solution.

The number of solutions is the dimension of a null space, and so the rank of $Q-I$ counts the irreducible factors.

**Theorem C4.4.6.2.9 (the number of irreducible factors, TAOCP Algorithm 4.6.2B, step B3).** Let $u$ be monic and squarefree of degree $n$ over $\mathbb F_p$, with $r$ irreducible factors, and let $Q$ be its matrix. Then the null space $\{v:v(Q-I)=0\}$ has dimension $r$, so the rank of $Q-I$ is $n-r$. The polynomial $u$ is irreducible if and only if the rank is $n-1$.

Node: 4.6.2-thm-berlekamp · Lean: not yet stated

The count of factors comes from linear algebra alone, before any factor is known. Knuth credits the rank statement to Butler and notes that it is implicit in earlier work of Petr. The null space always contains the constant solution $(1,0,\dots,0)$, because row $0$ of $Q$ is $(1,0,\dots,0)$, so the first vector that the null space algorithm returns is always that one.

*Proof.* The null space of $Q-I$ is the solution space of $v^p\equiv v\pmod u$ by the previous theorem. The solution space has $p^r$ elements by the theorem on the solutions, and it is a vector space over $\mathbb F_p$ of some dimension $m$, so it has $p^m$ elements. Hence $m=r$, and $\operatorname{rank}(Q-I)=n-r$. The last statement is the case $r=1$. $\square$

For the $\mathbb F_5$ polynomial above the matrix $Q-I$ has rank $2$, and its null space has dimension $3$ with basis $(1,0,0,0,0)$, $(0,2,2,1,0)$ and $(0,0,1,0,1)$, so $u$ has $3$ irreducible factors, as constructed. For $u=x^7+1$ over $\mathbb F_2$ the matrix $Q$ is a permutation matrix, and the null space again has dimension $3$, which is the number of irreducible factors $x+1$, $x^3+x+1$ and $x^3+x^2+1$.

Filling the matrix $Q$ needs the powers $x^k\bmod u$, and one step of that computation is a shift.

**Theorem C4.4.6.2.10 (the shift register for $x^k\bmod u$, TAOCP eq. 4.6.2(16)).** Let $u=x^n+u_{n-1}x^{n-1}+\cdots+u_0$ and $x^k\equiv\sum_{j<n}a_{k,j}x^j\pmod u$. Then $a_{k+1,j}=a_{k,j-1}-a_{k,n-1}u_j$ for $0\le j<n$, with $a_{k,-1}=0$.

Node: 4.6.2-(16) · Lean: not yet stated

Multiplying by $x$ shifts the coefficients up by one place and reduces the overflow term $a_{k,n-1}x^n$ by $x^n\equiv-\sum_{j<n}u_jx^j$. The recurrence is a linear feedback shift register, the device behind the random number generators of Section 3.2.2, and one step costs $n$ multiplications modulo $p$.

*Proof.* The congruence $x^{k+1}\equiv x\sum_{j<n}a_{k,j}x^j=\sum_{j<n}a_{k,j}x^{j+1}$ has the top term $a_{k,n-1}x^n\equiv-a_{k,n-1}\sum_{j<n}u_jx^j$. Collecting the coefficient of $x^j$ gives $a_{k,j-1}$ from the shifted sum and $-a_{k,n-1}u_j$ from the reduced top term. $\square$

Over $\mathbb F_5$ take $u=x^5+2x^4+4x^3+0x^2+4x+2$, so that $(u_0,\dots,u_4)=(2,4,0,4,2)$, and start from $x^4=(0,0,0,0,1)$ as $(a_{4,0},\dots,a_{4,4})$. Here $a_{4,4}=1$, so $a_{5,j}=a_{4,j-1}-u_j$. That gives $a_{5,0}=-2=3$, $a_{5,1}=0-4=1$, $a_{5,2}=0-0=0$, $a_{5,3}=0-4=1$ and $a_{5,4}=0-2=3$, so $x^5\equiv3x^4+x^3+x+3$. This is row $1$ of the matrix $Q$ above.

Trying every $s$ from $0$ to $p-1$ is too slow for a large prime. A single gcd can replace the loop.

**Theorem C4.4.6.2.11 (the splitting power, TAOCP eq. 4.6.2(20)).** Let $p$ be an odd prime and let $u=p_1\cdots p_r$ be monic and squarefree over $\mathbb F_p$. Let $v$ satisfy $v^p\equiv v\pmod u$ and $v\equiv s_j\pmod{p_j}$. Then $p_j$ divides $\gcd\bigl(u,\,v^{(p-1)/2}-1\bigr)$ if and only if $s_j^{(p-1)/2}=1$ in $\mathbb F_p$. If $v$ is chosen uniformly among the $p^r$ solutions, then the gcd equals $u$ with probability $\bigl(\tfrac{p-1}{2p}\bigr)^r$ and equals $1$ with probability $\bigl(\tfrac{p+1}{2p}\bigr)^r$. For $r\ge2$ the gcd is a proper factor of $u$ with probability at least $4/9$.

Node: 4.6.2-(20) · Lean: not yet stated

The exponent $(p-1)/2$ separates the squares of $\mathbb F_p^{\times}$ from the nonsquares, so each factor lands in the gcd or outside it with chance about one half, and the factors decide independently because the tuple $(s_1,\dots,s_r)$ is uniform. The proof counts the squares and then bounds the failure probability by its value at $r=2$.

*Proof.* The first claim: $p_j\mid v^{(p-1)/2}-1$ means $s_j^{(p-1)/2}\equiv1\pmod{p_j}$, and both sides are constants, so the congruence is an equality in $\mathbb F_p$. The polynomial $y^{(p-1)/2}-1$ has at most $(p-1)/2$ roots in $\mathbb F_p$, and each square $s=c^2$ with $c\ne0$ is a root by Fermat's theorem, because $s^{(p-1)/2}=c^{p-1}=1$. There are exactly $(p-1)/2$ nonzero squares, so the roots are exactly the nonzero squares. So $(p-1)/2$ values of $s$ keep the factor in the gcd and $(p+1)/2$ values (zero and the nonsquares) drop it. By the Chinese remainder theorem the tuple $(s_1,\dots,s_r)$ is uniform on $\mathbb F_p^r$. The gcd is $u$ when every $s_j$ is a square, which has probability $\bigl(\tfrac{p-1}{2p}\bigr)^r$, and it is $1$ when no $s_j$ is, probability $\bigl(\tfrac{p+1}{2p}\bigr)^r$. For $r\ge2$ both terms decrease as $r$ grows, so the failure probability is at most the value at $r=2$, which is $\frac{(p-1)^2+(p+1)^2}{4p^2}=\frac12+\frac1{2p^2}$. This is largest for $p=3$, where it is $\frac12+\frac1{18}=\frac59$. So the success probability is at least $\frac49$. $\square$

Take $p=5$ and the polynomial $u$ above, with $r=3$, so that the exponent is $2$. Among the $125$ solutions $v$ of $v^5\equiv v$, the gcd is $u$ for $2^3=8$ of them and $1$ for $3^3=27$, and it is a proper factor for the remaining $125-8-27=90$. The probabilities are $(2/5)^3=8/125$ and $(3/5)^3=27/125$, and the chance of a proper factor, $90/125=18/25$, is well above the guaranteed $4/9$.

The second method for splitting separates the factors by degree, and it rests on a fact about the polynomials $x^{p^m}-x$.

**Theorem C4.4.6.2.12 (degrees of the irreducible factors of $x^{p^m}-x$, TAOCP exercise 4.6.2-16(c)).** Let $q\in\mathbb F_p[x]$ be monic irreducible of degree $d$. Then $q\mid x^{p^m}-x$ if and only if $d\mid m$. Hence $x^{p^m}-x$ is the product of all monic irreducible polynomials whose degree divides $m$, each once.

Node: 4.6.2-thm-distinct-degree · Lean: not yet stated

Powering $x$ by $p$ repeatedly modulo $u$ gives $x^{p^m}\bmod u$ one step at a time, and taking $\gcd(x^{p^m}-x,u)$ for $m=1,2,\dots$ collects the factors of degree $m$ one degree at a time, once the smaller degrees have been divided out. The proof works in the field $K=\mathbb F_p[x]/(q)$, where $q\mid x^{p^m}-x$ becomes a statement about the Frobenius map $a\mapsto a^p$.

*Proof.* Let $K=\mathbb F_p[x]/(q)$, a field with $p^d$ elements, and let $\theta$ be the class of $x$. Let $\sigma(a)=a^p$, a ring homomorphism of $K$ fixing $\mathbb F_p$. Then $q\mid x^{p^m}-x$ means $\sigma^m(\theta)=\theta$. Since every element of $K$ is a polynomial in $\theta$ with coefficients in $\mathbb F_p$, this is equivalent to $\sigma^m=\mathrm{id}$. The multiplicative group $K^\times$ has $p^d-1$ elements, so $a^{p^d}=a$ for all $a\in K$, that is, $\sigma^d=\mathrm{id}$. The set of integers $k$ with $\sigma^k=\mathrm{id}$ is closed under subtraction, so it is the set of multiples of its least positive element $t$. Then $t\mid d$. Every element of $K$ is a root of $y^{p^t}-y$, which has at most $p^t$ roots, so $p^d\le p^t$ and $t=d$. Hence $\sigma^m=\mathrm{id}$ if and only if $d\mid m$. For the second sentence, $x^{p^m}-x$ is squarefree because its derivative is $-1$, and each of its irreducible divisors has degree dividing $m$ by the first part, and each such irreducible polynomial divides it. $\square$

Over $\mathbb F_3$ the polynomial $x^9-x$ has degree $9$. The monic irreducible polynomials of degree $1$ are $x,x+1,x+2$ and those of degree $2$ are $x^2+1,\ x^2+x+2,\ x^2+2x+2$. Multiplying these $6$ polynomials gives $x^9-x$, and the degrees add up as $3\cdot1+3\cdot2=9$, so no irreducible polynomial of degree $1$ or $2$ is missing and none of other degree divides it.

Once the factors of one degree are collected, a product of several of them must still be split, and for that a variant of the splitting power works in any degree.

**Theorem C4.4.6.2.13 (the Cantor and Zassenhaus identity, TAOCP eq. 4.6.2(21)).** Let $p$ be an odd prime and let $g$ be a product of distinct monic irreducible polynomials of degree $d$ over $\mathbb F_p$. For every polynomial $t$, $g=\gcd(g,t)\cdot\gcd\bigl(g,\,t^{(p^d-1)/2}+1\bigr)\cdot\gcd\bigl(g,\,t^{(p^d-1)/2}-1\bigr)$, and the three factors are pairwise coprime. For each irreducible factor $q$ of $g$ the polynomial $q$ divides exactly one of the three factors.

Node: 4.6.2-(21) · Lean: not yet stated

The three pieces correspond to the three kinds of value that $t\bmod q$ can take in the field with $p^d$ elements: zero, a nonzero square, a nonsquare. For $d=1$ every factor of $g$ is linear, so every $t$ satisfies $t^p\equiv t\pmod g$, and the identity is the splitting power theorem with $v=t$.

*Proof.* Let $K=\mathbb F_p[x]/(q)$ and $a=t\bmod q$. The group $K^\times$ has even order $p^d-1$ and $a^{p^d-1}=1$ for $a\ne0$. So $b=a^{(p^d-1)/2}$ satisfies $b^2=1$ and $b=\pm1$ in the field $K$. Hence for each $q$ exactly one of $a=0$, $b=-1$, $b=1$ holds, which means $q$ divides exactly one of $t$, $t^{(p^d-1)/2}+1$, $t^{(p^d-1)/2}-1$. A product of distinct irreducibles is the product of its gcds with pairwise coprime polynomials that cover each factor once. $\square$

Over $\mathbb F_3$ let $g=(x^2+1)(x^2+x+2)=x^4+x^3+x+2$. Both quadratics are irreducible, so $d=2$ and $(p^d-1)/2=4$. For $t=x$ the gcd of $g$ with $t^4-1$ is $x^2+1$, for $t=x+2$ it is $x^2+x+2$, and for $t=x+1$ it is $1$. So $t=x$ and $t=x+2$ split $g$, while $t=x+1$ does not: $g$ divides $t^4+1$, so both factors fall in the same class, the nonsquares.

The integers need a different tool. Factoring modulo $p$ is a first step, and Hensel's lemma is what lifts it.

**Theorem C4.4.6.2.14 (Hensel's lemma, TAOCP exercise 4.6.2-22).** Let $p$ be prime and $e\ge1$. Let $u,V,W,a,b\in\mathbb Z[x]$ satisfy $u\equiv VW\pmod{p^e}$ and $aV+bW\equiv1\pmod p$, with $V$ monic, $\deg a<\deg W$, $\deg b<\deg V$, $\deg u=\deg V+\deg W$ and $p\nmid\ell(u)$. Then there are polynomials $V',W'\equiv V,W\pmod{p^e}$ with $u\equiv V'W'\pmod{p^{e+1}}$, with $V'$ monic of the degree of $V$ and $W'$ of the degree of $W$. They are unique modulo $p^{e+1}$ among such pairs. The same $a$ and $b$ serve for $V',W'$.

Node: 4.6.2-thm-hensel · Lean: not yet stated; Mathlib has only the root form of Hensel's lemma for $\mathbb Z_p$ (`hensels_lemma`), not the factor form

The theorem is the induction step that lifts a factorization mod $p$ to any power of $p$, and it is a Newton step in disguise: the error $u-VW$ is a multiple of $p^e$, and a correction of the same size removes it modulo the next power. The polynomials $a,b$ certify that $V$ and $W$ are coprime modulo $p$, which a squarefree $u$ guarantees (they come from the extended gcd of $V$ and $W$ modulo $p$). The degree bounds on $a,b$ make the correction unique.

*Proof.* Write $u-VW=p^eh$ with $h\in\mathbb Z[x]$. Both $u$ and $VW$ have degree at most $\deg u$, so $\deg h\le\deg u$. Look for $V'=V+p^ef$ and $W'=W+p^eg$. Then $V'W'=VW+p^e(fW+gV)+p^{2e}fg\equiv u+p^e(fW+gV-h)\pmod{p^{e+1}}$ because $2e\ge e+1$. So it is enough to solve $fW+gV\equiv h\pmod p$ with $\deg f<\deg V$ and $\deg g\le\deg W$. Divide $hb$ by $V$ modulo $p$: $hb\equiv cV+f$ with $\deg f<\deg V$. Then $h-fW\equiv h-hbW+cVW\equiv h(1-bW)+cVW\equiv haV+cVW\pmod p$. So $g=ha+cW$ reduced modulo $p$ satisfies $gV\equiv h-fW$, and $\deg g\le\deg u-\deg V=\deg W$ because $\deg h\le\deg u$ and $\deg(fW)<\deg u$. For uniqueness, two solutions $(f,g)$ and $(f',g')$ give $(f-f')W\equiv(g'-g)V\pmod p$. Since $aV+bW\equiv1$, $V$ and $W$ are coprime modulo $p$, so $V\mid f-f'$ and $\deg(f-f')<\deg V$, giving $f=f'$ and then $g=g'$. Since $\deg f<\deg V$ the new $V'$ is again monic of the same degree. The leading coefficient of $W'$ is congruent to $\ell(u)$ modulo $p^{e+1}$, because $V'W'\equiv u$ and $V'$ is monic, and it is not divisible by $p$, so $W'$ keeps its degree. Also $V'\equiv V$ and $W'\equiv W\pmod p$, so $a,b$ still satisfy the condition. $\square$

Take $u=x^4+x^3-3x^2+14x-4$, $p=7$, $V=x^2+3x+6$ and $W=x^2+5x+4$. Then $u-VW=-28-28x-28x^2-7x^3$ is divisible by $7$, so $h=-4-4x-4x^2-x^3$. With $a=1+6x$ and $b=4+x$ one has $aV+bW\equiv1\pmod7$. The correction is $f=6$, $g=6x$, so $V'=V+7\cdot6=x^2+3x+48$ and $W'=W+7\cdot6x=x^2+47x+4$, and $u\equiv V'W'\pmod{49}$.

A lifted factor is useful only if it can be turned into a factor over $\mathbb Z$, and for that the size of the coefficients of any true factor must be bounded.

**Theorem C4.4.6.2.15 (a bound on the coefficients of factors, TAOCP exercise 4.6.2-20).** Let $u=u_nx^n+\cdots+u_0\in\mathbb Z[x]$ with $u_n\ne0$ and let $\|u\|=(\sum_ju_j^2)^{1/2}$. Let $M(u)=|u_n|\prod_j\max(1,|\alpha_j|)$ over the complex roots $\alpha_j$. Then (i) $M(u)\le\|u\|$, (ii) $M$ is multiplicative, so $M(v)\le M(u)$ for every factor $v$ of $u$ in $\mathbb Z[x]$, and (iii) if $v=v_mx^m+\cdots+v_0$ divides $u$ in $\mathbb Z[x]$ then $|v_j|\le\binom mj\|u\|$ for every $j$.

Node: 4.6.2-thm-bound · Lean: `Polynomial.mahlerMeasure_mul`, `Polynomial.leadingCoeff_le_mahlerMeasure` and `Polynomial.norm_coeff_le_choose_mul_mahlerMeasure` (for $p\in\mathbb C[X]$ it gives $\|p_n\|\le\binom{\deg p}{n}M(p)$), and `Polynomial.mahlerMeasure_le_sqrt_sum_sq_norm_coeff` (the bound $M(u)\le\|u\|$, item (i)), from Mathlib

The bound says how large $p^e$ must be: a factor of $u$ of degree $m\le n-1$ has coefficients at most $\binom{n-1}{\lfloor(n-1)/2\rfloor}\|u\|$, and $p^e$ must exceed twice this number times the leading coefficient. Exercise 4.6.2-20 gives a sharper form, with $\binom{m-1}{j}\|u\|+\binom{m-1}{j-1}|u_n|$ in place of $\binom mj\|u\|$, from a finer count of symmetric functions of the roots; the proof here is for the weaker form (iii). The idea is to bound the product of the roots outside the unit disc by a norm, and the root reflection $x-\alpha\mapsto\bar\alpha x-1$ does this without changing the norm.

*Proof.* (ii) If $u=vw$ then the roots of $u$ are those of $v$ and of $w$ and $\ell(u)=\ell(v)\ell(w)$, so $M(u)=M(v)M(w)$. Both are at least $1$ for a nonzero integer polynomial, since $|\ell|\ge1$ and each factor $\max(1,|\alpha|)\ge1$. So $M(v)\le M(u)$. (i) First, for a complex number $\alpha$ and a polynomial $w=\sum w_kx^k$ with complex coefficients, $\|(x-\alpha)w\|=\|(\bar\alpha x-1)w\|$. The coefficient of $x^k$ in the first product is $w_{k-1}-\alpha w_k$ and in the second it is $\bar\alpha w_{k-1}-w_k$. Their squared absolute values are $|w_{k-1}|^2+|\alpha|^2|w_k|^2-2\mathrm{Re}(\bar\alpha w_{k-1}\bar w_k)$ and $|\alpha|^2|w_{k-1}|^2+|w_k|^2-2\mathrm{Re}(\bar\alpha w_{k-1}\bar w_k)$. Summed over all $k$ the two give the same total $(1+|\alpha|^2)\|w\|^2-2\mathrm{Re}\bigl(\bar\alpha\sum_kw_{k-1}\bar w_k\bigr)$. Now replace, one after another, each factor $x-\alpha_j$ with $|\alpha_j|>1$ in $u=u_n\prod(x-\alpha_j)$ by $\bar\alpha_jx-1$. The norm does not change, and the new polynomial has leading coefficient of absolute value $|u_n|\prod_{|\alpha_j|>1}|\alpha_j|=M(u)$. A leading coefficient is at most the norm, so $M(u)\le\|u\|$. (iii) By Vieta, $v_{m-j}=\pm v_m\,e_j(\beta_1,\dots,\beta_m)$ for the roots $\beta_i$ of $v$ and the $j$-th elementary symmetric function $e_j$. It is a sum of $\binom mj$ products of $j$ roots, and $|v_m|\prod_{i\in S}|\beta_i|\le M(v)$ for each such product. Hence $|v_{m-j}|\le\binom mjM(v)\le\binom mjM(u)\le\binom mj\|u\|$. $\square$

For $u=x^4+4$ one has $\|u\|=\sqrt{17}\approx4.123$. A factor of degree $m=2$ has coefficients bounded by $\binom21\sqrt{17}\approx8.25$ at $j=1$ and by $\sqrt{17}$ at $j=0,2$. The true factors $x^2+2x+2$ and $x^2-2x+2$ have coefficients $2,\pm2,1$, well inside the bound. A factor of degree $1$ would have a constant term of absolute value at most $\sqrt{17}$, but there is none, since $x^4+4$ has no integer root.

The bound fixes the modulus, and the next theorem says that with this modulus the lifted factors contain every true factor.

**Theorem C4.4.6.2.16 (recovering a factor from the lifted factors, TAOCP Algorithm 4.6.2F and the text before it).** Let $u\in\mathbb Z[x]$ be primitive of degree $n$ with leading coefficient $\ell$, and let $p\nmid\ell$ be a prime such that $u$ is squarefree mod $p$. Let $B$ bound the absolute values of the coefficients of every factor of $u$ in $\mathbb Z[x]$ of degree less than $n$, and let $p^e>2|\ell|B$. Suppose $u\equiv\ell V_1\cdots V_r\pmod{p^e}$ with the $V_i$ monic and $V_i\bmod p$ irreducible. If $v$ is a factor of $u$ in $\mathbb Z[x]$ of degree less than $n$, with leading coefficient $\ell_v$, then there is a subset $S\subseteq\{1,\dots,r\}$ such that the symmetric reduction of $\ell\prod_{i\in S}V_i$ modulo $p^e$ (coefficients in $[-p^e/2,p^e/2)$) is exactly $(\ell/\ell_v)\,v$. So its primitive part is $v$ up to sign.

Node: 4.6.2-thm-recombine · Lean: not yet stated

So only products of the lifted factors need be tried, and for each one a single trial division decides. Multiplying by $\ell$ is the device for a leading coefficient other than $1$, and it costs a factor $|\ell|$ in the size of $p^e$. The factor $u$ itself is left out on purpose: $B$ is asked to bound only the factors of lower degree, the coefficients of $u$ may exceed $|\ell|B$, and $u$ needs no recovery. The proof compares two monic divisors of $u/\ell$ that agree modulo $p$ and shows, with the uniqueness half of Hensel's lemma, that they agree modulo $p^e$.

*Proof.* Let $u=vw$ in $\mathbb Z[x]$. Since $p\nmid\ell$, also $p\nmid\ell_v$ and $p\nmid\ell(w)$. The polynomial $A=v/\ell_v$ reduced modulo $p^e$ is monic and divides $u/\ell$ modulo $p^e$, with cofactor $C=w/\ell(w)$ reduced. Modulo $p$ the polynomial $A$ is a monic divisor of $\prod V_i$, and since $u$ is squarefree mod $p$ and $\mathbb F_p[x]$ has unique factorization, $A\equiv A'\pmod p$ with $A'=\prod_{i\in S}V_i$ for one subset $S$. Let $C'=\prod_{i\notin S}V_i$. Then $AC\equiv u/\ell\equiv A'C'\pmod{p^e}$, and modulo $p$ this gives $C\equiv C'$ by cancelling $A\equiv A'$ in $\mathbb F_p[x]$. The pairs $(A,C)$ and $(A',C')$ are monic of the same degrees, and $A$ and $C$ are coprime modulo $p$ because $u$ is squarefree modulo $p$, so the polynomials $a,b$ of Hensel's lemma exist. Hensel's lemma is stated for integer polynomials, so let $U$ be a monic integer polynomial with $U\equiv\ell^{-1}u\pmod{p^e}$, where $\ell^{-1}$ is an inverse of $\ell$ modulo $p^e$; then $AC\equiv A'C'\equiv U\pmod{p^e}$. Suppose the two pairs agree modulo $p^k$ for some $k<e$. Then both are lifts of the pair $(A',C')$ from $p^k$ to a factorization of $U$ modulo $p^{k+1}$, each with a monic first factor and with the degrees kept, so the uniqueness part of Hensel's lemma makes them agree modulo $p^{k+1}$. Starting from $k=1$ this gives $A\equiv A'\pmod{p^e}$. Hence $\ell A'\equiv\ell v/\ell_v\pmod{p^e}$. Since $\ell_v\mid\ell$, the right side $(\ell/\ell_v)v$ is an integer polynomial with coefficients of absolute value at most $|\ell|B$, as $v$ has degree less than $n$. As $p^e>2|\ell|B$, the symmetric reduction recovers it exactly. $\square$

Let $u=2x^3+x^2+5x-3$ with $\ell=2$ and $p=7$. Modulo $7$ it factors as $u\equiv2(x+3)(x^2+x+3)$, and lifting to $49$ gives $V_1=x+24$ and $V_2=x^2+x+3$ with $2V_1V_2\equiv u\pmod{49}$. Then $\ell V_1=2x+48$, whose symmetric reduction is $2x-1$, and indeed $u=(2x-1)(x^2+x+3)$. The size condition holds: $\|u\|=\sqrt{39}\approx6.245$, a factor of degree less than $3$ has coefficients at most $\binom21\cdot6.245\approx12.49$, so $B=12$ and $2|\ell|B=48<49$.

Finally a result for gcds, which is the cheapest of the modular tools.

**Theorem C4.4.6.2.17 (a gcd modulo a prime is a multiple of the true gcd, TAOCP eq. 4.6.2(24)).** Let $u,v\in\mathbb Z[x]$ be primitive with $d=\gcd(u,v)$ over $\mathbb Z$, and let $p$ be a prime that does not divide $\gcd(\ell(u),\ell(v))$. Let $q$ be the monic gcd of $u\bmod p$ and $v\bmod p$. Then $d\bmod p$ divides $q$, and $\deg d\le\deg q$. If $q=1$ then $d=1$ (the gcd over $\mathbb Z$ is $1$).

Node: 4.6.2-(24) · Lean: not yet stated

One cheap gcd modulo a prime is therefore enough to prove coprimality over $\mathbb Z$. A degree larger than the true degree signals an unlucky prime, one that divides the leading coefficient of some remainder in the exact computation, and only finitely many primes are unlucky.

*Proof.* The product $d\cdot(u/d)=u$ reduces modulo $p$, so $d\bmod p$ divides $u\bmod p$ and $v\bmod p$, hence it divides their monic gcd $q$. A common divisor $d$ has a leading coefficient dividing both leading coefficients, hence dividing their gcd, so $p\nmid\ell(d)$ and $\deg(d\bmod p)=\deg d\le\deg q$. If $q=1$ then $\deg d=0$, and $d$, being a common divisor of primitive polynomials, is a unit. $\square$

Let $U=(x^2+x+1)(2x-3)(x+4)$ and $V=(x^2+x+1)(x-5)(3x+1)$, whose true gcd is $x^2+x+1$. Modulo $13$, $17$ and $19$ the gcd is $x^2+x+1$, of the right degree. Modulo $11$ it is $x^3+5x^2+5x+4=(x^2+x+1)(x+4)$, of degree $3$, so $11$ is an unlucky prime: the factor $x+4$ of $U$ and the factor $3x+1$ of $V$ have the same root $7$ modulo $11$, because $11$ divides $3\cdot(-4)+1=-11$.

### Algorithms and programs

The theorems above are the parts, and the algorithms assemble them. The first handles repeated factors, so that every later algorithm may assume a squarefree input.

**Algorithm C4.4.6.2.18 (the squarefree split over $\mathbb F_p$).** The input is a nonconstant monic $u\in\mathbb F_p[x]$. The output is the list of pairs $(q,m)$ where $q$ is a monic irreducible factor and $m$ is its multiplicity in $u$.

Node: 4.6.2-alg-squarefree · Lean: not yet stated

A squarefree polynomial can be factored by Berlekamp's method or by the distinct-degree method, and the derivative reduces a general $u$ to squarefree parts. Let $d=\gcd(u,u')$ and $w=u/d$. Then $w$ is the product, each taken once, of those irreducible factors whose multiplicity in $u$ is not divisible by $p$. The polynomial $d$ holds the rest: it has $q^{m-1}$ for such a factor and $q^m$ for a factor whose multiplicity is divisible by $p$. So the multiplicity of $q$ in $u$ is its multiplicity in $d$, plus $1$ when $q\mid w$. If $u'=0$ then $u$ is a $p$-th power and all exponents are multiplied by $p$.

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

Over $\mathbb F_5$ let $u=(x+1)^5(x+2)^2$. The derivative is $2(x+1)^5(x+2)$, so $d=(x+1)^5(x+2)$ and $w=x+2$. In the recursive call on $d$ the derivative is $d'=(x+1)^5$, hence $\gcd(d,d')=(x+1)^5$ and the quotient is $x+2$; the call on $(x+1)^5$ has derivative $0$ with $v=x+1$ and returns $(x+1,5)$. So $d$ splits into $(x+1,5)$ and $(x+2,1)$. Back in the top call, $w=x+2$ gives the irreducible factor $x+2$, which is in $L$ with $m=1$, so its multiplicity is $1+1=2$. The factor $x+1$ is not a factor of $w$, so it is copied from $L$ with multiplicity $5$. The result $(x+1,5),(x+2,2)$ is right, since $(x+1)^5(x+2)^2=u$. This run uses both branches, the $p$-th power and the gcd.

The invariant is that at every call $u$ equals the product of $q^m$ over the returned pairs. To see why, write $u=\prod q^{e_q}$ and consider one irreducible $q$. The derivative of $u$ is divisible by $q^{e_q-1}$ always, and by $q^{e_q}$ exactly when $p\mid e_q$: with $u=q^{e}w_0$ and $q\nmid w_0$, one has $u'=eq^{e-1}q'w_0+q^ew_0'$, and when $p\nmid e$ divisibility by $q^e$ would force $q\mid q'$, which is impossible for an irreducible $q$ with $q'\ne0$. So the multiplicity of $q$ in $d$ is $e_q-1$ if $p\nmid e_q$ and $e_q$ if $p\mid e_q$, and $w=u/d$ contains $q$ once if $p\nmid e_q$ and not at all if $p\mid e_q$. This gives the rule for the returned multiplicity. The call on $d$ terminates because $\deg d<\deg u$ when $u'\ne0$: if $d=u$ then $u\mid u'$ forces $u'=0$. The case $u'=0$ is the $p$-th power theorem.

The cost is one gcd per level and at most $n$ levels, since the degree of the argument falls at each call. Each gcd takes $O(n^2)$ operations in $\mathbb F_p$.

The matrix $Q$ is the input to Berlekamp's method, and the next algorithm builds it.

**Algorithm C4.4.6.2.19 (building the matrix $Q$).** The input is a monic $u$ of degree $n$ over $\mathbb F_p$. The output is the matrix $Q$ with rows $x^{pk}\bmod u$ for $k=0,\dots,n-1$.

Node: 4.6.2-alg-build-q · Lean: not yet stated

Compute $s=x^p\bmod u$ by repeated squaring, and then each further row is the previous row times $s$, reduced mod $u$. For a small prime one can instead run the shift-register recurrence for $x^k$ and read off the rows $k=0,p,2p,\dots$.

```text
BUILD_Q(u):
  s := x^p mod u              # by repeated squaring, or n*p shifts when p is small
  row := [1]                  # x^0
  for k from 0 to n-1:
      Q[k] := row padded to length n
      row := (row * s) mod u
  return Q
```

Over $\mathbb F_5$ with $u=x^5+2x^4+4x^3+4x+2$ the shift register gives $x^5\equiv3x^4+x^3+x+3$, which is the row $k=1$, $(3,1,0,1,3)$. Multiplying by $s=3x^4+x^3+x+3$ and reducing gives the row $k=2$, $(2,4,4,2,1)$, and so on up to $k=4$, $(3,1,2,3,0)$, as in the table above.

The invariant is that after the iteration with index $k$, `row` equals $x^{p(k+1)}\bmod u$. This follows by induction, because multiplication by $s\equiv x^p$ modulo $u$ adds $p$ to the exponent. The first step takes $O(n^2\log p)$ operations in $\mathbb F_p$, and each later row takes one polynomial product and one reduction, $O(n^2)$, so the total is $O(n^3+n^2\log p)$.

Given $Q-I$, the solutions of $v^p\equiv v$ are its left null space, which the next algorithm computes by column operations.

**Algorithm C4.4.6.2.20 (the null space of a matrix, TAOCP Algorithm 4.6.2N).** The input is an $n\times n$ matrix $A$ over $\mathbb F_p$. The output is a basis of the left null space $\{v:vA=0\}$.

Node: Algorithm 4.6.2N · Lean: not yet stated

Column operations leave the left null space unchanged, because they multiply $A$ on the right by an invertible matrix, so the method uses only these. Go through the rows from the top. A row with a nonzero entry in a column not used yet gives a pivot there, and that column is used to clear the rest of the row. A row with no such entry gives one basis vector.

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

Take $p=2$ and $u=x^7+1$. The rows of $Q$ are $x^{2k}\bmod u$, that is $1,x^2,x^4,x^6,x,x^3,x^5$, a permutation matrix, and $A=Q-I$ has rows (coefficients of $x^0$ to $x^6$)

| $k$ | row $k$ of $A$ |
|---|---|
| 0 | 0000000 |
| 1 | 0110000 |
| 2 | 0010100 |
| 3 | 0001001 |
| 4 | 0100100 |
| 5 | 0001010 |
| 6 | 0000011 |

Row $0$ is zero, so it gives the vector $(1,0,0,0,0,0,0)$. Rows $1,2,3$ pivot at columns $1,2,3$, and row $4$ after the column operations has entries only in the pivot columns $1$ and $2$ (that is $0110000$), so it gives $v=e_4+e_1+e_2$, the polynomial $x+x^2+x^4$. Row $5$ pivots at column $5$. Row $6$ has entries $0001010$ in the used columns $3$ and $5$, giving $v=e_6+e_3+e_5$, the polynomial $x^3+x^5+x^6$. The null space has dimension $3$, the number of irreducible factors of $x^7+1$.

For correctness, the invariant is that after row $k$ is processed, every used column has the entry $-1$ in its pivot row and $0$ in every other earlier pivot row, and every column not used has $0$ in all rows up to $k$. Column operations multiply $A$ on the right by an invertible matrix $E$, so $vA=0$ if and only if $v(AE)=0$. At the end every unused column is zero, and a used column has the single nonzero entry $-1$ at its pivot row. An output vector for a nonpivot row $k$ has $v[k]=1$ and $v[\mathrm{pivrow}[j]]=A[k][j]$ at pivot rows. Its product with a used column $j$ is $A[k][j]-A[k][j]=0$, and its product with an unused column is $0$. The vectors are independent because the vector from row $k$ is the only one with a nonzero entry at the nonpivot index $k$. The number of pivots equals the rank of $A$ because the pivot columns are independent and the others vanish, so the number of output vectors is $n-\operatorname{rank}A$.

Each of the $n$ rows costs $O(n)$ column operations of length $n$ in the worst case, so the total is $O(n^3)$ operations in $\mathbb F_p$.

With the null space in hand, the factors can be found.

**Algorithm C4.4.6.2.21 (Berlekamp's factorization of a squarefree polynomial, TAOCP Algorithm 4.6.2B).** The input is a monic squarefree $u$ over $\mathbb F_p$. The output is its irreducible factors.

Node: Algorithm 4.6.2B · Lean: not yet stated

The null space of $Q-I$ gives $r$ independent solutions of $v^p\equiv v$, one of which is the constant $1$. Any other solution $v$ splits $u$ by $\gcd(u,v-s)$ for $s\in\mathbb F_p$, so the solutions are used one after another to refine the splitting until there are $r$ pieces.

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

Over $\mathbb F_2$ take $u=x^7+1$, with $r=3$ from the run above. The first nonconstant solution is $v=x^4+x^2+x$. For $s=0$ the gcd with $u$ is $x^3+x+1$ and for $s=1$ it is $x^4+x^2+x+1=(x+1)(x^3+x^2+1)$, so the pieces are $x^3+x+1$ and $x^4+x^2+x+1$. The second solution $v=x^6+x^5+x^3$ leaves $x^3+x+1$ whole and splits $x^4+x^2+x+1$: $\gcd(\cdot,v)=x^3+x^2+1$ and $\gcd(\cdot,v-1)=x+1$. The three pieces $x+1$, $x^3+x+1$ and $x^3+x^2+1$ are the factors, and $r=3$ stops the loop.

The invariant is that the product of the pieces is $u$ and that each piece is a product of some of the irreducible factors of $u$. To see that the pieces end as the $r$ irreducible factors, suppose that after all basis vectors and all $s$ have been used, two irreducible factors $p_j\ne p_k$ are still in the same piece. Then every basis vector $v$ has $s_j(v)=s_k(v)$, since otherwise $\gcd(\text{piece},v-s)$ for $s=s_j(v)$ would have separated them. A linear combination of vectors with equal values at $j$ and $k$ again has equal values, so every solution of $v^p\equiv v$ has $s_j=s_k$. But by the Chinese remainder theorem there is a solution with $s_j=0$ and $s_k=1$, a contradiction.

The matrix and the null space take $O(n^3+n^2\log p)$ operations in $\mathbb F_p$. The splitting loop does $O(rp)$ gcds of degree at most $n$ in the worst case, each $O(n^2)$, so the loop is practical only for small $p$. For large $p$ the next algorithm does the splitting.

**Algorithm C4.4.6.2.22 (random splitting with the exponent $(p-1)/2$, TAOCP eq. 4.6.2(20)).** The input is a squarefree monic $u$ over $\mathbb F_p$ with $p$ odd, together with the basis of solutions of $v^p\equiv v$ and the number $r$ of factors. The output is the irreducible factors.

Node: 4.6.2-alg-random-split · Lean: not yet stated

Form a random solution $v=\sum a_jv^{[j]}$ and replace each piece $w$ by $\gcd(w,v^{(p-1)/2}-1)$ and the quotient. By the splitting power theorem each attempt splits a piece with $r\ge2$ factors with probability at least $4/9$, so $O(\log r)$ attempts are expected to be enough.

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

Over $\mathbb F_5$ with $u=x^5+2x^4+4x^3+4x+2$ and $e=2$, the solution $v=x^3+2x^2+2x$ has $v^2\equiv1\pmod u$, so the gcd is $u$ itself and nothing is split: this is one of the $8$ solutions counted above. The solution $v=x^4+x^2$ gives $\gcd(u,v^2-1)=x^2+x+1$, so the pieces are $x^2+x+1$ and $u/(x^2+x+1)=x^3+x^2+2x+2$. The sum $v=(x^3+2x^2+2x)+(x^4+x^2)$ gives $\gcd(u,v^2-1)=x+1$ and splits the cubic piece once more, so the second attempt of this run reaches $r=3$ pieces.

As in the previous algorithm, the pieces are always products of irreducible factors and the pieces multiply to $u$. The loop stops when there are $r$ pieces, and by the probability bound it terminates with probability $1$. Each attempt costs one power $v^e\bmod w$ in $O(\deg(w)^2\log p)$ operations per piece, so $O(n^2\log p)$ per attempt, and $O(\log r)$ attempts are expected.

Berlekamp's method needs the matrix and its null space even when $p$ is small. The other route, by degrees, avoids both.

**Algorithm C4.4.6.2.23 (distinct-degree factorization, TAOCP Algorithm 4.6.2D).** The input is a monic squarefree $u$ over $\mathbb F_p$. The output is, for each degree $d$, the product $g_d$ of the irreducible factors of $u$ of degree $d$.

Node: Algorithm 4.6.2D · Lean: not yet stated

Keep $w=x^{p^d}\bmod v$, where $v$ is what remains of $u$. At step $d$ the gcd $\gcd(w-x,v)$ is the product of the remaining factors of degree $d$, since the smaller degrees have been removed. The loop stops when $2d>\deg v$, because then the remaining $v$ is irreducible or $1$.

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

Over $\mathbb F_3$ take $u=x^7+x^6+x^4+x=x(x+1)(x^2+1)(x^3+2x+1)$, which is squarefree. At $d=1$, $w=x^3$ and $g=\gcd(x^3-x,u)=x^2+x$, so $v=x^5+x^2+2x+1$ of degree $5$. At $d=2$, $w=x^{9}\bmod v=2x^4+x^3+x^2+2x+2$ and $g=\gcd(w-x,v)=x^2+1$, so $v=x^3+2x+1$ has degree $3<4$ and the loop stops. The last $v$ is output with degree $3$, so the output is degree $1$: $x(x+1)$; degree $2$: $x^2+1$; degree $3$: $x^3+2x+1$. The cubic is never tested directly: the stopping rule shows that it has no factor of degree $1$ and no room for one of degree $2$.

The invariant is that at the top of the loop $v$ has no irreducible factor of degree at most $d$, and $w=x^{p^d}\bmod v$. By the degree theorem, $\gcd(x^{p^d}-x,v)$ is the product of the irreducible factors of $v$ whose degree divides $d$, and by the invariant the factors of degree below $d$ are gone, so the gcd holds the factors of degree exactly $d$. When the loop ends, $2(d+1)>\deg v$ and $v$ has no irreducible factor of degree at most $d$. A reducible $v$ would have a factor of degree at most $\deg v/2<d+1$, so $v$ is irreducible or $1$.

Each step raises $w$ to the $p$-th power modulo $v$ in $O(n^2\log p)$ operations and does one gcd of cost $O(n^2)$. With at most $n/2$ steps this is $O(n^3\log p)$ operations in $\mathbb F_p$.

A polynomial $g_d$ with more than one factor of degree $d$ is split by the same loop as in the previous algorithm, with the identity of Cantor and Zassenhaus: choose a random $t$ of degree below $2d$, take $\gcd(g,t^{(p^d-1)/2}-1)$, and repeat on the pieces. For $d=1$ over $\mathbb F_3$ and $g=x^2+x$ the exponent is $1$, and the gcds of $g$ with $t-1$ for $t=x$, $x+1$, $x+2$ are $1$, $x$, $x+1$. So $t=x+1$ and $t=x+2$ split $g$ and $t=x$ does not. For $d=2$ and $g=x^4+x^3+x+2$ over $\mathbb F_3$, exactly $40$ of the $81$ polynomials $t$ of degree below $4$ give a proper factor $\gcd(g,t^4-1)$. This is the count the theory predicts: the gcd is $g$ when both residues are nonzero squares in $\mathbb F_9$, that is $4\cdot4=16$ times, and it is $1$ when neither is, $5\cdot5=25$ times, and $81-16-25=40$, which equals $81\bigl(\tfrac12-\tfrac1{2\cdot3^4}\bigr)$.

The integer case needs the lifting step as an algorithm.

**Algorithm C4.4.6.2.24 (lifting a two-factor factorization, TAOCP exercise 4.6.2-22).** The input is $u\in\mathbb Z[x]$, a prime $p$, polynomials $V,W$ with $u\equiv VW\pmod p$ and $V$ monic, and the target exponent $E$. The output is $V,W$ with $u\equiv VW\pmod{p^E}$.

Node: 4.6.2-alg-hensel-lift · Lean: not yet stated

Find $a,b$ with $aV+bW\equiv1\pmod p$ once, and then apply the proof of Hensel's lemma $E-1$ times, each round fixing one more power of $p$.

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

Take $u=x^4+x^3-3x^2+14x-4$, $p=7$, $V=x^2+3x+6$, $W=x^2+5x+4$, $a=1+6x$, $b=4+x$ and $E=3$. Round $e=1$ has $h=-4-4x-4x^2-x^3$, $f=6$ and $g=6x$, so $V=x^2+3x+48$ and $W=x^2+47x+4$. Round $e=2$ has $h=-4-46x-4x^2-x^3$, again with $f=6$ and $g=6x$, so $V=x^2+3x+342$ and $W=x^2+341x+4$ modulo $343$. In the symmetric range these are $x^2+3x-1$ and $x^2-2x+4$, and their product is $u$ over $\mathbb Z$, so the lift has found the true factorization.

The invariant is that before round $e$ one has $u\equiv VW\pmod{p^e}$ and $V$ is monic with the same degree as at the start; this is the content of Hensel's lemma. Each round does $O(n^2)$ multiplications of integers below $p^{E}$ and $O(n^2)$ operations modulo $p$, so $O(En^2)$ arithmetic operations in all, and the size of the integers grows with $E\log p$.

Now the pieces fit together into a factorization over $\mathbb Z$.

**Algorithm C4.4.6.2.25 (factoring a primitive squarefree integer polynomial, TAOCP Algorithm 4.6.2F).** The input is a primitive squarefree $u\in\mathbb Z[x]$ of degree $n$ with leading coefficient $\ell$. The output is its irreducible factors in $\mathbb Z[x]$.

Node: Algorithm 4.6.2F · Lean: not yet stated

Pick a prime $p\nmid\ell$ for which $u$ is squarefree mod $p$ and factor mod $p$ with the methods above. Lift the factorization to $p^e$ with $p^e>2|\ell|B$ by Hensel's lemma. Then search the subsets of the lifted factors in order of size. Each subset gives a candidate by the recombination theorem, and a trial division by the candidate decides.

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

Take $u=x^4+4$ and $p=5$. Modulo $5$, $x^4+4=x^4-1=(x-1)(x-2)(x-3)(x-4)$, so $r=4$. Here $n-1=3$ and $B=\binom31\sqrt{17}\approx12.37$, so coefficients are at most $12$ and $p^e>24$ suffices, which $e=2$ gives with $25$. Lifting gives the roots $6,8,17,19$ modulo $25$, the four solutions of $a^4\equiv-4$. The subsets of size $1$ give $x-6$, $x-8$, $x-17$, $x-19$, and none divides $u$. For $d=2=r/2$ only the subsets that contain the factor $x-6$ are tried. The pair $\{6,8\}$ gives $x^2-14x+48\equiv x^2+11x-2$, which does not divide $u$. The pair $\{6,17\}$ gives $x^2-23x+102\equiv x^2+2x+2$, which divides $u$. So $x^2+2x+2$ is found and the rest is $x^2-2x+2$. Now $r=2$ and $2d>r$, so the scan stops with the factors $x^2+2x+2$ and $x^2-2x+2$. This is an example where $x^4+4$ factors over $\mathbb Z$ although it has no root, and where all four modular factors are linear: the true factors are pairs of them.

The loop keeps two facts: the factors in `found` and the polynomial `rest` multiply to $u$, and $\mathrm{rest}\equiv\ell(\mathrm{rest})\prod V_i\pmod{p^e}$ over the remaining lifted factors. So the recombination theorem applies to `rest` with the same $B$ and $p^e$, because a factor of `rest` of lower degree is a factor of $u$ of degree less than $n$ and $\ell(\mathrm{rest})$ divides $\ell$. Hence every factor of `rest` of lower degree shows up as a candidate for some subset of the remaining lifted factors. A candidate that divides the current polynomial and is found at the smallest size $d$ is irreducible: a proper factorization of it would correspond to two subsets of smaller sizes, which were all tried without success. When the scan ends, the rest is irreducible by the same argument, since any factorization splits the remaining lifted factors into two subsets and one has at most half of them. Trial division makes a false candidate impossible. The restriction to subsets containing the first factor when $2d=r$ is valid because a subset and its complement give a factor and its cofactor, and exactly one of them contains the first factor.

The subset scan has up to $2^{r-1}$ candidates, each with one trial division, and this is the weak point of the method. For random polynomials $r$ is small. The Hensel steps cost $O(en^2)$ word operations. When $r$ is large the lattice method of Lenstra, Lenstra and Lovász runs in polynomial time.

The last algorithm avoids factoring altogether.

**Algorithm C4.4.6.2.26 (a gcd over $\mathbb Z$ from a gcd modulo a prime, TAOCP eqs. 4.6.2(24) to 4.6.2(27)).** The input is primitive $u,v\in\mathbb Z[x]$. The output is $\gcd(u,v)$.

Node: 4.6.2-alg-modular-gcd · Lean: not yet stated

Let $\gamma=\gcd(\ell(u),\ell(v))$. Pick a prime $p\nmid\gamma$ and compute the monic gcd $q$ modulo $p$. If $q=1$ stop. Otherwise form the candidate $c$, the symmetric reduction of $\gamma q$, and test it by trial division of $u$ and $v$ over $\mathbb Z$ (after taking the primitive part). A failed test means an unlucky prime or a prime too small for the coefficients; try another prime, or combine several by the Chinese remainder theorem.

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

For $U=(x^2+x+1)(2x-3)(x+4)$ and $V=(x^2+x+1)(x-5)(3x+1)$ one has $\gamma=\gcd(2,3)=1$. The prime $11$ gives $q=x^3+5x^2+5x+4$. This candidate divides $U$ but leaves the remainder $99x^2+99x+99$ on dividing $V$, so $11$ is rejected. The prime $13$ gives $q=x^2+x+1$, which divides both polynomials, so the gcd is $x^2+x+1$. The run shows that a wrong candidate is caught by the trial division, and that an unlucky prime costs only one more gcd.

The invariant is that every common divisor of $u,v$ over $\mathbb Z$ reduces to a divisor of $q$, so $\deg q\ge\deg\gcd(u,v)$ for every admissible prime. A candidate $c$ that divides both $u$ and $v$ divides the true gcd $d$, and by the theorem $\deg d\le\deg q=\deg c$, so $c$ and $d$ have the same degree and agree up to a constant, and the primitive part is the gcd. If the prime is unlucky, or $p$ is too small for the coefficients of $\gamma d$ to lie in the symmetric range, the candidate fails the division and the loop tries another prime. Only finitely many primes are unlucky and the coefficient bound is finite, so some prime succeeds. Each prime costs one gcd modulo $p$, $O(n^2)$ word operations, and one trial division.

The last example runs the whole chain of Berlekamp's method by hand, with every number small enough to check.

**Example C4.4.6.2.27 (factoring a polynomial over $\mathbb F_2$ by hand, added by C4).** Over $\mathbb F_2$ let $u=x^8+x^7+x^5+x^4+x^3+1$. The squarefree split, the matrix $Q$, the null space and Berlekamp's splitting give $u=(x+1)(x^2+x+1)^2(x^3+x+1)$.

Node: 4.6.2-ex-f2 · Lean: not yet stated

The first step removes the repeated factor. Modulo $2$ the terms $ku_kx^{k-1}$ of the derivative with even $k$ vanish, so $u'=x^6+x^4+x^2$. Euclid's algorithm gives $d=\gcd(u,u')=x^4+x^2+1$ and $w=u/d=x^4+x^3+x^2+1$. The derivative of $d$ is $0$, so $d=v(x^2)=v(x)^2$ with $v=x^2+x+1$. This $v$ has no root in $\mathbb F_2$, so it is irreducible, and it enters $u$ with multiplicity $2$. The polynomial $w$ has $\gcd(w,w')=1$, so it is squarefree, and its factors enter $u$ once.

Next the matrix for $w$, of degree $4$. The rows of $Q$ are $x^{2k}\bmod w$ for $k=0,1,2,3$: $1$, $x^2$, $x^4\equiv x^3+x^2+1$ and $x^6\equiv x^3+x^2+x$. As coefficient lists from $x^0$ to $x^3$ the rows of $Q-I$ are $0000$, $0110$, $1001$ and $0110$.

Now the null space. Row $0$ is zero and gives the constant vector $1000$. Row $1$ takes the pivot in column $1$, and adding column $1$ to column $2$ clears the row. Row $2$ is then $1001$; it takes the pivot in column $0$, and adding column $0$ to column $3$ clears it. Row $3$ is then $0100$, with its only entry in the pivot column $1$ of row $1$, so it gives the vector $0101$, that is $v=x^3+x$. The null space has dimension $2$, so $w$ has two irreducible factors.

The splitting is one gcd each: $\gcd(w,x^3+x)=x+1$ and $\gcd(w,x^3+x+1)=x^3+x+1$. The cubic has no root in $\mathbb F_2$, so it is irreducible, as the count of factors also says. Hence $w=(x+1)(x^3+x+1)$ and $u=(x+1)(x^2+x+1)^2(x^3+x+1)$. Multiplying out the right side gives back the eight coefficients $1,1,0,1,1,1,0,0,1$ of $u$ from $x^8$ down to $x^0$.

### The exercises

Exercises 1 and 2 are the place to start: they count the polynomials with a linear factor and the squarefree polynomials modulo $p$, and they give a feel for how rare repeated factors are. Exercises 3 to 8 test the proofs of the section: the Chinese remainder theorem, the generating function and the average number of irreducible factors, Lagrange's identity, the splitting identity and the independence of the null space vectors. Exercises 9 to 15 are hand computations and a square root algorithm: the table of reciprocals modulo $101$, the factorization of the example of degree $8$ in eq. 4.6.2(22) modulo $2$ and $5$, the number and form of the factors of $x^4+1$ modulo each prime, Zassenhaus's computation of the useful values of $s$, and the square root modulo a prime. Exercises 16 and 17 are about finite fields, and part (c) of Exercise 16 is Theorem C4.4.6.2.12. Exercises 18 to 25 lead into factoring over the integers: reduction to the monic case, Eisenstein's criterion, the coefficient bounds in one and several variables, Hensel's lemma and its use, finiteness of the bad primes, and factorization over the rationals; Exercise 20 is the sharper bound of Theorem C4.4.6.2.15 and Exercise 22 is Hensel's lemma. Exercises 26 to 31 look at the degrees of the factors and at the distinct-degree method: the set of possible degrees by bit strings, the irreducibility of almost every integer polynomial, the lucky case, the probability bound of the identity, the trace trick for $p=2$, and the number of irreducible polynomials with a given value. Exercise 32 is about cyclotomic polynomials. Exercises 33 to 36 are about squarefree factorization, and Exercises 37 to 41 reach further: the cycle type of a random permutation, Perron's criterion, succinct proofs of irreducibility, Wang's leading coefficient trick and an open question on the size of factors.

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

### Lean

No Lean file of the project covers Section 4.6.2, so every Node line above that has Lean content points into Mathlib. Mathlib supplies the Frobenius identity for $\mathbb F_p[x]$, the fact that the roots of $X^q-X$ over a field with $q$ elements are all its elements, and the equivalence of squarefree and separable over a perfect field, with every finite field perfect, so that the squarefree test of this section is the case of $\mathbb Z/p$. It also supplies the Mahler measure with its multiplicativity, the bound of the leading coefficient by it, and the Mignotte form $\|p_n\|\le\binom{\deg p}{n}M(p)$ over $\mathbb C[X]$. Mathlib defines the measure by an integral and proves the bound $M(u)\le\|u\|$ with Jensen's inequality and Parseval's identity, which is a different proof from the root reflection used here; a lemma that expresses the measure as $|u_n|\prod_j\max(1,|\alpha_j|)$ connects the two definitions. What Mathlib lacks is the factor form of Hensel's lemma: it has Hensel's lemma for a root in the $p$-adic integers, and the lifting of a pair $V,W$ with the certificate $a,b$ is a different statement. The polynomial form of the Chinese remainder theorem is also missing, as are Berlekamp's method and the method of Cantor and Zassenhaus. None of the proofs of this chapter has been formalized, so the Lean statements record only what a reader can cite, not a check of the arguments given here.

### Notes and history

The chapter proves the polynomial Frobenius identity, the squarefree test, the Chinese remainder theorem for polynomials, the count of solutions of $v^p\equiv v$ and the number of factors by the rank of $Q-I$, the splitting power with the $4/9$ bound, the degree theorem behind distinct-degree factorization, the Cantor and Zassenhaus identity, Hensel's lemma with uniqueness, the weaker binomial form of the coefficient bound, the recombination step and the modular gcd test. It leaves out the sharper binomial bound of Exercise 4.6.2-20, the bounds for several variables (Exercise 4.6.2-21), the probability bound for $d>1$ (Exercise 4.6.2-29), the running time of the lattice method of Lenstra, Lenstra and Lovász, and the fast algorithms for large $p$ that the section mentions. The paragraph on several variables, which works modulo $x_j-a_j$ in the role of $p$, is not covered. For $d=2$ and $p=3$ the proportion $40/81$ of the example of the distinct-degree algorithm exceeds $4/9$.

The history in the section runs as follows. Legendre (1785) found the linear factors of a polynomial modulo $p$ by means of $\gcd(x^{p-1}-1,f)$ and gcds with $(x+s)^{(p-1)/2}\pm1$. The technique of separating factors by degree was known to Gauss before 1800, to Galois (1830), and was explained by Serret in 1866. Berlekamp found the null space method in 1967 (Bell System Technical Journal 46), and his randomized method for large $p$ appeared in 1970 (Mathematics of Computation 24); it was refined by Moenck (1977), Rabin (1980) and Cantor and Zassenhaus (1981). Butler observed in 1954 that $Q-I$ has rank $n-r$, and this is implicit in earlier work of Petr (1937). Zassenhaus (1969) determined the useful values of $s$ in Berlekamp's method. For the integers, Newton (1707) treated linear and quadratic factors, N. Bernoulli (1708) and von Schubert (1793) gave a finite method that finds the factors of any given degree, which Kronecker rediscovered about 90 years later, and these methods are very inefficient from degree five on. Brown and Collins introduced the Chinese remainder approach to the gcd, Moses and Yun applied Hensel's method to it, and Wang treated the multivariate case.
