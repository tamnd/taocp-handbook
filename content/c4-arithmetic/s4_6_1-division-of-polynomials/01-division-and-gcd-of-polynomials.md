---
title: Division and greatest common divisors of polynomials
follows: "4.6.1"
nodes: [4.6-def-polynomial, 4.6-note-operations, 4.6.1-thm-division, Algorithm 4.6.1D, 4.6.1-def-ufd, Lemma 4.6.1G, Lemma 4.6.1H, 4.6.1-(3), 4.6.1-def-gcd, 4.6.1-(7), 4.6.1-alg-euclid-field, 4.6.1-(8), Algorithm 4.6.1R, 4.6.1-thm-gcd-pseudo, Algorithm 4.6.1E, Algorithm 4.6.1C, 4.6.1-thm-subresultant, 4.6.1-(25), 4.6.1-(26), 4.6.1-(27), 4.6.1-(28), 4.6.1-def-resultant, 4.6.1-thm-sturm, 4.6.1-ex-coefficient-growth]
sources: [Knu97]
reads_with: []
requires: [P2, P6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Division and greatest common divisors of polynomials

### Overview

Section 4.6 treats polynomials as the next step above numbers: a polynomial over a ring has coefficients in the ring and an indeterminate $x$, and its sum, difference and product are the carry-free relatives of the operations of Section 4.3.1. Section 4.6.1 asks for the quotient and the remainder of a division, then for the greatest common divisor. Over a field the answer is Euclid's algorithm. Over the integers, or over any ring with unique factorization, the section builds pseudo-division, the content and the primitive part, and the subresultant algorithm. It proves a bound for the coefficients, defines the resultant, and ends with Sturm's count of real roots. The text uses long division from Section 4.3.1, Euclid's algorithm from Section 4.5.2 and the unique factorization of integers from Section 4.5.

### The ideas

**A polynomial is a number without carries.** Put $x=b$ in $u_nx^n+\cdots+u_0$ and the digits $u_k$ become the digits of a number in radix $b$. Addition and multiplication of polynomials are the same operations on the digits, with every carry suppressed. So the product of $x+1$ and $x^2+x+1$ is $x^3+2x^2+2x+1$, with the coefficients $1,2,2,1$. Radix $2$ would carry them into $10101$, which is $3\cdot7=21$. Modulo $2$ the product is $x^3+1$.

**Division needs the leading coefficient to be invertible.** Long division of $u$ by $v$ subtracts $q_kx^kv(x)$ with $q_k=u_{n+k}/v_n$. Over a field the division by $v_n$ always works, and it gives a unique quotient and remainder. Over $\mathbb Z$ the division by $v_n$ fails, so the method multiplies $u$ by a power of $v_n$ first. This is pseudo-division.

**Gcd needs content and primitive part.** Over $\mathbb Z$ the gcd of two polynomials is a product of two things: the gcd of the contents and the gcd of the primitive parts. Gauss's lemma says that the primitive polynomials form a set closed under products. That gives the structure: the gcd of primitive polynomials may be computed with pseudo-division, and a division by the content of each remainder keeps the coefficients small.

**The subresultant algorithm avoids the content.** Taking the primitive part of each remainder costs many integer gcds. The subresultant algorithm instead divides each remainder by a number $g h^{\delta}$ that is known in advance and known to divide it exactly. The proof shows that each coefficient of each remainder is a determinant of a matrix whose entries are coefficients of the input. Hadamard's inequality then bounds the coefficient.

**Without the cure, the digits grow exponentially.** If each remainder replaces the divisor with no division by a content, the coefficients of the $k$-th polynomial grow like $N^{a_k}$ with $a_k=2a_{k-1}+a_{k-2}$: the exponent, and so the number of digits, multiplies by about $1+\sqrt2$ at each step. In the reduced algorithms the number of digits grows only a little faster than linearly.

**Resultant and Sturm.** The matrix of the proof, taken with all its rows and columns, is the Sylvester matrix of the two polynomials. Its determinant is zero if and only if they have a common factor of positive degree. The signs of a remainder sequence with negated remainders count the real roots of a polynomial in an interval.

### Definitions, results and proofs

**Definition C4.4.6.1.1 (polynomial, degree, leading coefficient, TAOCP eqs. 4.6(1) to 4.6(4)).** Let $S$ be a commutative ring with a unit element $1$. A polynomial over $S$ is an expression $u(x)=u_nx^n+\cdots+u_1x+u_0$ with $u_k\in S$. Adding leading terms $0x^{n+1}$ does not change it. If $u_n\ne0$ then $\deg(u)=n$ and $\ell(u)=u_n$, and $u$ is monic when $\ell(u)=1$. For the zero polynomial $\deg(0)=-\infty$ and $\ell(0)=0$. The sum is the sum of the coefficients of like powers. The product has the coefficients $w_k=u_0v_k+u_1v_{k-1}+\cdots+u_kv_0$, where $u_i=0$ for $i>\deg u$ and $v_j=0$ for $j>\deg v$.

Node: 4.6-def-polynomial · Lean: not yet stated

*Explanation.* The ring $S$ may be $\mathbb Z$, $\mathbb Q$, the integers mod $m$, or a ring of polynomials in other variables, which gives polynomials in several variables. The degree of a product is $\deg u+\deg v$ when $S$ has no zero divisors, because $\ell(u)\ell(v)\ne0$ then. In a ring with zero divisors the degree of the product can be smaller.

*Example 1.* Modulo $10$ take $u=4x+7$ and $v=6x+5$. Then $w_0=7\cdot5=35\equiv5$, $w_1=4\cdot5+7\cdot6=62\equiv2$, $w_2=4\cdot6=24\equiv4$. So $uv=4x^2+2x+5$ modulo $10$, of degree $2$.

*Example 2.* Modulo $6$ take $u=2x+1$ and $v=3x+1$. Then $w_2=6\equiv0$, $w_1=2+3=5$, $w_0=1$, so $uv=5x+1$ has degree $1<1+1$. The ring $\mathbb Z/6$ has the zero divisors $2$ and $3$.

**Analysis C4.4.6.1.2 (the operations and the carry, TAOCP Section 4.6).** Polynomial arithmetic modulo $b$ on the coefficient list is multiple-precision arithmetic in radix $b$ with all carries removed. The coefficients of a product over $\mathbb Z$ can be much larger than the factors. A polynomial of high degree with few nonzero terms is better stored as a list of its nonzero terms (Section 2.2.4), and a polynomial in several variables is best seen as a polynomial whose coefficients are polynomials.

Node: 4.6-note-operations · Lean: not yet stated

*Explanation.* The product by the rule above takes $(r+1)(s+1)$ multiplications of coefficients for degrees $r$ and $s$. The fast products of Section 4.3.3 apply to polynomials too, and Exercise 4.6-5 asks for the method of Karatsuba modulo $2$.

*Example.* Modulo $2$ the product of $x^2+x+1$ by $x+1$ is $x^3+x^2+x+x^2+x+1=x^3+1$. In binary notation the same digits $111$ and $11$ give $10101$, with carries. Over $\mathbb Z$ the product has the coefficients $1,2,2,1$: the middle coefficients are the sums that the carries would have moved.

**Theorem C4.4.6.1.3 (division with remainder, TAOCP eq. 4.6.1(1)).** Let $S$ be a field, $u,v$ polynomials over $S$ with $v\ne0$. There is exactly one pair $(q,r)$ of polynomials with $u=qv+r$ and $\deg r<\deg v$. Write $r=u\bmod v$.

Node: 4.6.1-thm-division · Lean: not yet stated

*Explanation.* This is the division theorem for integers with the degree in the place of the size. The algorithm below finds the pair and so proves existence. The uniqueness is the argument that the degree of a nonzero product $(q_1-q_2)v$ is at least $\deg v$.

*Example.* Over the field $\mathbb F_7$ with $u=3x^5+x^4+4x^2+6$ and $v=2x^2+5x+3$ the pair is $q=5x^3+2x^2+5x+4$ and $r=1$. The run of the division algorithm below computes it, and the program of the check multiplies back.

*Proof.* Existence: induction on $\deg u-\deg v$. If $\deg u<\deg v$ take $q=0$, $r=u$. Otherwise let $d=\deg u-\deg v$ and $c=\ell(u)/\ell(v)$, which exists in a field. The polynomial $u_1=u-cx^dv$ has degree below $\deg u$, since the leading terms cancel. By induction $u_1=q_1v+r$ with $\deg r<\deg v$, and then $u=(q_1+cx^d)v+r$. Uniqueness: let $(q_1,r_1)$ and $(q_2,r_2)$ both work. Then $(q_1-q_2)v=r_2-r_1$. If $q_1\ne q_2$, the left side has degree $\deg(q_1-q_2)+\deg v\ge\deg v$, because a field has no zero divisors. The right side has degree below $\deg v$, a contradiction. So $q_1=q_2$ and $r_1=r_2$. $\blacksquare$

**Definition C4.4.6.1.4 (unique factorization domain, unit, prime, primitive polynomial, TAOCP eq. 4.6.1(2)).** A unique factorization domain (UFD) is a commutative ring $S$ with $1$ and with no zero divisors ($uv\ne0$ for nonzero $u,v$), such that every nonzero element is a unit or a product $p_1\cdots p_t$ of primes, with the product unique up to the order of the factors and unit multiples. A unit has a reciprocal in $S$. A prime is a nonunit $p$ such that $p=qr$ forces $q$ or $r$ to be a unit. A set of elements is relatively prime when no prime divides all of them. A polynomial over $S$ is primitive when its coefficients are relatively prime.

Node: 4.6.1-def-ufd · Lean: not yet stated

*Explanation.* Every field is a UFD with no primes. $\mathbb Z$ is a UFD with the units $\pm1$ and the primes $\pm2,\pm3,\pm5,\ldots$. The polynomials over a UFD form a UFD (Exercise 4.6.1-10), whose primes are called irreducible polynomials. Here "primitive" has no relation to the primitive polynomials modulo $p$ of Section 3.2.2.

*Example 1.* In $\mathbb Z[x]$ write $6x^2-6=2\cdot3\cdot(x-1)\cdot(x+1)$. The four factors are irreducible, so the factorization has the two constant primes $2,3$ and two linear primes. Over $\mathbb Q$ the constants are units, and the factorization is $6(x-1)(x+1)$ with $6$ a unit, two irreducible factors.

*Example 2.* The polynomial $6x^2+10x+15$ is primitive: the primes $2,3,5$ each miss one coefficient ($15$ is odd, $10$ is not a multiple of $3$, $6$ is not a multiple of $5$). The polynomial $6x^2+10x+14$ is not primitive: $2$ divides all three coefficients.

**Lemma C4.4.6.1.5 (Gauss, TAOCP Lemma 4.6.1G).** The product of two primitive polynomials over a UFD is primitive.

Node: Lemma 4.6.1G · Lean: not yet stated

*Explanation.* The lemma says that a prime of $S$ cannot divide all coefficients of the product unless it divides all coefficients of one factor. It makes the coefficient ring of the gcd computation behave like a field of fractions.

*Example.* Take $u=2x+3$ and $v=3x+2$ over $\mathbb Z$. The product $6x^2+13x+6$ is primitive. The proof below with $p=2$ takes $j=0$ (the smallest index with $u_j$ odd, $u_0=3$) and $k=1$ (the smallest index with $v_k$ odd, since $v_0=2$ is even and $v_1=3$). Then the coefficient of $x^{1}$ in the product is $u_0v_1+u_1v_0=9+4=13$, which is odd.

*Proof.* Let $u,v$ be primitive and $p$ a prime. Let $j$ be the smallest index with $p\nmid u_j$ and $k$ the smallest with $p\nmid v_k$. They exist because $u,v$ are primitive. The coefficient of $x^{j+k}$ in $uv$ is $u_jv_k+\sum_{i<j}u_iv_{j+k-i}+\sum_{i>j}u_iv_{j+k-i}$. In the first sum $u_i$ is divisible by $p$, since $i<j$. In the second sum $j+k-i<k$, so $v_{j+k-i}$ is divisible by $p$. The term $u_jv_k$ is not divisible by $p$ since $p$ is prime. So $p$ does not divide the coefficient of $x^{j+k}$. As $p$ was arbitrary, $uv$ is primitive. $\blacksquare$

**Lemma C4.4.6.1.6 (content and primitive part, TAOCP Lemma 4.6.1H and eqs. 4.6.1(3) and 4.6.1(4)).** Every nonzero polynomial $u$ over a UFD $S$ is $u=c\cdot v$ with $c\in S$ and $v$ primitive, and the pair is unique up to a unit: $c_1v_1=c_2v_2$ gives $c_1=ac_2$ and $v_2=av_1$ with $a$ a unit. Write $u=\operatorname{cont}(u)\cdot\operatorname{pp}(u)$. Then $\operatorname{cont}(uv)=a\operatorname{cont}(u)\operatorname{cont}(v)$ and $\operatorname{pp}(uv)=b\operatorname{pp}(u)\operatorname{pp}(v)$ with units $a,b$, $ab=1$.

Node: Lemma 4.6.1H · Lean: not yet stated

Node: 4.6.1-(3) · Lean: not yet stated

*Explanation.* For $S=\mathbb Z$ the convention is that $\operatorname{pp}(u)$ has a positive leading coefficient. Then the equations hold with $a=b=1$. For a field, $\operatorname{cont}(u)=\ell(u)$ and $\operatorname{pp}(u)$ is monic. For $u=0$ both are $0$.

*Example.* Over $\mathbb Z$ let $u=-12x^2+18x-30$ and $v=10x+15$. Then $\operatorname{cont}(u)=-6$ and $\operatorname{pp}(u)=2x^2-3x+5$, $\operatorname{cont}(v)=5$ and $\operatorname{pp}(v)=2x+3$. The product $uv=-120x^3-30x-450$ has $\operatorname{cont}(uv)=-30=(-6)(5)$ and $\operatorname{pp}(uv)=4x^3+x+15=(2x^2-3x+5)(2x+3)$, which is primitive by Lemma 4.6.1G.

*Proof.* Existence: if $u$ is not primitive, some prime $p$ divides every coefficient, so $u=p\,u_1$. Each division by a prime lowers the total number of prime factors (with multiplicity) of the first nonzero coefficient, so the process stops with a primitive polynomial. Uniqueness: let $c_1v_1=c_2v_2$ with $v_1,v_2$ primitive and let $p$ be a prime. Write $p^{e_i}$ for the exact power of $p$ in $c_i$. The coefficients of $c_1v_1$ have the exact power $p^{e_1}$ as the minimum over them, because some coefficient of $v_1$ is not divisible by $p$. The same holds for $c_2v_2$ with $e_2$. So $e_1=e_2$ for every $p$, and $c_1=ac_2$ with a unit $a$ by unique factorization. Then $c_2(av_1-v_2)=0$, so $v_2=av_1$. For the product, $uv=\operatorname{cont}(u)\operatorname{cont}(v)\operatorname{pp}(u)\operatorname{pp}(v)$ and the product of the primitive parts is primitive (Lemma 4.6.1G), so uniqueness identifies the content and the primitive part of $uv$. $\blacksquare$

**Definition C4.4.6.1.7 (greatest common divisor, TAOCP Section 4.6.1).** In a UFD a greatest common divisor of $u,v$ is a common divisor $w$ such that every common divisor of $u$ and $v$ divides $w$. Two such elements differ by a unit. Over a field of coefficients the monic one is called the gcd.

Node: 4.6.1-def-gcd · Lean: not yet stated

*Explanation.* The ambiguity by units is the reason that the algorithms below state their results "up to a unit". For polynomials over a field, any nonzero constant is a unit, so the gcd is made unique by dividing by the leading coefficient.

*Example.* Over $\mathbb Z$ the polynomials $u=6x^3-6x=6x(x-1)(x+1)$ and $v=4x^2-4=4(x-1)(x+1)$ have the greatest common divisors $\pm2(x^2-1)$.

**Equation (gcd of content and primitive parts, TAOCP eq. 4.6.1(7)).** For $u,v$ over a UFD, $\operatorname{cont}(\gcd(u,v))=a\gcd(\operatorname{cont}(u),\operatorname{cont}(v))$ and $\operatorname{pp}(\gcd(u,v))=b\gcd(\operatorname{pp}(u),\operatorname{pp}(v))$ with units $a,b$.

Node: 4.6.1-(7) · Lean: not yet stated

*Explanation.* The gcd problem for arbitrary polynomials splits into a gcd in $S$ and a gcd of primitive polynomials.

*Example.* For $u=6x^3-6x$ and $v=4x^2-4$ the contents are $6$ and $4$ with $\gcd=2$, and the primitive parts $x^3-x$ and $x^2-1$ have gcd $x^2-1$. The product is $2(x^2-1)$, as in the example above.

*Proof.* Let $c=\gcd(\operatorname{cont}u,\operatorname{cont}v)$ and $g=\gcd(\operatorname{pp}u,\operatorname{pp}v)$. Then $cg$ divides $u$ and $v$. Let $w$ divide both. From $u=wt$ and the multiplicativity of content and primitive part, $\operatorname{cont}(w)$ divides $\operatorname{cont}(u)$ and $\operatorname{pp}(w)$ divides $\operatorname{pp}(u)$, up to units. The same holds for $v$. So $\operatorname{cont}(w)\mid c$ and $\operatorname{pp}(w)\mid g$, and $w\mid cg$. $\blacksquare$

**Equation (pseudo-division, TAOCP eq. 4.6.1(8)).** Let $S$ be a commutative ring with identity and $u,v\in S[x]$ with $v\ne0$, $m=\deg u\ge n=\deg v$. There are polynomials $q,r$ over $S$ with $\ell(v)^{m-n+1}u=qv+r$ and $\deg r<n$. When $S$ has no zero divisors the pair is unique.

Node: 4.6.1-(8) · Lean: not yet stated

*Explanation.* Algorithm D divides only by $\ell(v)$, and it runs $m-n+1$ times. So multiplying $u$ by $\ell(v)^{m-n+1}$ before the division cancels every denominator. The quotient $q$ and the remainder $r$ are polynomial functions of the coefficients of $u$ and $v$.

*Example.* Over $\mathbb Z$ take $u=2x^4-3x^3+x-5$ and $v=3x^2+x-2$, so $m=4$, $n=2$. Then $27u=(18x^2-33x+23)v+(-62x-89)$, and the factor is $3^{3}=27$. The run of the pseudo-division algorithm below shows how.

*Proof.* Existence: induction on $m-n$ with the step $u\mapsto\ell(v)u-\ell(u)x^{m-n}v$, which has degree below $m$. If $m<n$, take $q=0$, $r=u$, and the exponent of $\ell(v)$ is $0$. Uniqueness for a domain: if $(q_1,r_1)$ and $(q_2,r_2)$ both work then $(q_1-q_2)v=r_2-r_1$ has the degree argument as in the first theorem, since $\ell(q_1-q_2)\ell(v)\ne0$. $\blacksquare$

**Theorem C4.4.6.1.8 (gcd under pseudo-division, TAOCP Section 4.6.1, text after Algorithm R).** Let $u,v$ be primitive over a UFD with $\deg u\ge\deg v$, and let $r$ be the pseudo-remainder of eq. 4.6.1(8). Then $\gcd(u,v)=v$ if $r=0$, and otherwise $\gcd(u,v)=\gcd(v,\operatorname{pp}(r))$ up to a unit.

Node: 4.6.1-thm-gcd-pseudo · Lean: not yet stated

*Explanation.* This justifies Algorithm E. It is the polynomial counterpart of $\gcd(a,b)=\gcd(b,a\bmod b)$, with two repairs: the multiplication by $\ell(v)^{m-n+1}$ and the removal of the content of $r$.

*Example.* Over $\mathbb Z$ take $u=x^3-x$ and $v=x^2-1$, so $m-n+1=2$ and $\ell(v)=1$. Then $r=0$ and $\gcd(u,v)=v$. For $u=x^2+1$ and the primitive $v=2x+1$ the relation is $4u=(2x-1)v+5$. The remainder $5$ is a constant, so $\gcd(u,v)=1$.

*Proof.* Write $k=m-n+1$. A common divisor of $u$ and $v$ divides $v$ and, by $\ell(v)^{k}u=qv+r$, also $r$. Conversely let $w$ divide $v$ and $r$. Then $w$ divides $\ell(v)^ku$. A divisor of the primitive polynomial $v$ is primitive. Write $\ell(v)^ku=wt$. Taking the primitive part of both sides with Lemmas 4.6.1G and 4.6.1H, $u=a\,w\operatorname{pp}(t)$ with a unit $a$, because $u$ is primitive. So $w\mid u$, and the common divisors of $(u,v)$ and $(v,r)$ agree. If $r\ne0$, a common divisor $w$ of $v$ and $r$ is primitive, and it divides $\operatorname{pp}(r)$ by the same argument. So $\gcd(v,r)=\gcd(v,\operatorname{pp}(r))$. $\blacksquare$

**Theorem C4.4.6.1.9 (the subresultant remainders, TAOCP eqs. 4.6.1(16) to (24) and Algorithm C).** Let $u_1=u$ and $u_2=v$ be primitive polynomials over a UFD with $n_1\ge n_2$, where $n_j=\deg u_j$ and $\delta_j=n_j-n_{j+1}$. Define $g_1=h_1=1$, $g_j=\ell(u_j)$ and $h_j=h_{j-1}^{1-\delta_{j-1}}g_j^{\delta_{j-1}}$ for $j\ge2$, and let $u_{j+2}$ be defined by $g_{j+1}^{\delta_j+1}u_j=u_{j+1}q_j+g_jh_j^{\delta_j}u_{j+2}$ with $\deg u_{j+2}<n_{j+1}$. Then every $h_j$ lies in $S$ and every $u_j$ has coefficients in $S$. Each coefficient of $u_{j+1}$ is, up to sign, the determinant of a square matrix of order $n_1+n_2-2n_j+2$ whose rows are the shifted copies $x^iu_1$ and $x^iu_2$ of the two input polynomials ($n_2-n_j+1$ copies of $u_1$ and $n_1-n_j+1$ copies of $u_2$), restricted to the first $n_1+n_2-2n_j+1$ columns and one more column, the column of the power of $x$ that the coefficient belongs to.

Node: 4.6.1-thm-subresultant · Lean: not yet stated

*Explanation.* The claim says that the number $g_jh_j^{\delta_j}$ by which Algorithm C divides really divides the pseudo-remainder, and that every polynomial of the sequence is a determinant of the input. The consequence is the bound of the coefficients (eq. 4.6.1(26) below). For random input each $\delta_j$ with $j\ge2$ is $1$: a $\delta_j>1$ with $j\ge2$ needs a determinant in the coefficients of $u$ and $v$ to vanish.

*Example.* Let $u_1=3x^6+2x^5-4x^4+x^3+5x^2-2x+7$ and $u_2=2x^5-x^4+3x^3+4x^2-x+5$. For $j=2$ the degrees are $n_1=6$, $n_2=5$, and the matrix has order $6+5-10+2=3$: the rows are $u_1$, $xu_2$ and $u_2$. In the columns of $x^6,x^5,x^4$ it is
$$\det\begin{pmatrix}3&2&-4\\2&-1&3\\0&2&-1\end{pmatrix}=-27,$$
the leading coefficient of $u_3$. Replacing the last column by the column of $x^3$, $x^2$, $x$ and $1$ in turn gives $-41,-2,-31,-7$. So the five coefficients of $u_3$ are $-27,-41,-2,-31,-7$, as in the table of Example 4.6.1-ex-coefficient-growth. For $j=3$ ($n_3=4$) the order is $5$: two copies of $u_1$ and three of $u_2$, with the first four columns and one more. The shifted rows fill the columns of $x^7,\ldots,x^0$. The first four columns together with the column of $x^3,x^2,x^1,x^0$ in turn give $1637,365,568,1102$, the coefficients of $u_4$ in the table. A program computed these determinants.

*Proof for the coefficients of $u_3$.* Here $j=2$, the matrix has the rows $x^iu_2$ for $i=\delta_1,\ldots,0$ and the row $u_1$. The relation is $g_2^{\delta_1+1}u_1=u_2q_1+u_3$, because $g_1h_1^{\delta_1}=1$. Multiply the row of $u_1$ in the matrix by $g_2^{\delta_1+1}$: the determinant is multiplied by $g_2^{\delta_1+1}$. Subtract multiples of the rows of $u_2$ with the coefficients of $q_1$: the row of $u_1$ becomes the row of $u_3$ and the determinant is unchanged. The first $\delta_1+1$ columns of the $\delta_1+1$ rows of copies of $u_2$ form a triangular block with $g_2$ on the diagonal, and $u_3$ has zeros under it because $\deg u_3<n_2$. So $g_2^{\delta_1+1}\det M_0=\pm g_2^{\delta_1+1}r_t$ where $r_t$ is the coefficient of $u_3$ in the chosen column, and $\det M_0=\pm r_t$. $\blacksquare$

*Remark.* The step for general $j$ repeats the argument with the earlier remainders as rows and tracks the factors $g_k$ and $h_k$. The simplification of the factors in the relations (19) and (23) is Exercise 4.6.1-24. The handbook does not prove it. It checked the statement on the examples above.

**Equation (the bound of Hadamard, TAOCP eq. 4.6.1(25)).** For a real $n\times n$ matrix $A=(a_{ij})$, $|\det A|\le\prod_{i=1}^n\bigl(\sum_{j=1}^na_{ij}^2\bigr)^{1/2}$.

Node: 4.6.1-(25) · Lean: not yet stated

*Explanation.* The determinant is the volume of the box that the rows span, and it cannot exceed the product of the lengths of the sides. The bound turns the determinant form of the subresultant theorem into a bound on the size of each coefficient.

*Example.* For $A=\begin{pmatrix}3&-1&2\\0&4&1\\5&2&-2\end{pmatrix}$ the determinant is $-75$. The row lengths are $\sqrt{14}$, $\sqrt{17}$, $\sqrt{33}$, whose product is $\sqrt{7854}\approx88.62$, so $75\le88.62$. For a matrix with orthogonal rows the two sides are equal.

*Proof.* Let $a_1,\ldots,a_n$ be the rows. If they are dependent the determinant is $0$. Otherwise apply the process of Gram and Schmidt: $b_1=a_1$ and $b_i=a_i-\sum_{k<i}c_{ik}b_k$ with $c_{ik}=\langle a_i,b_k\rangle/\langle b_k,b_k\rangle$. The vectors $b_i$ are pairwise orthogonal, and the rows $b_i$ come from the rows $a_i$ by adding multiples of earlier rows, so $\det A=\det B$. For orthogonal rows $BB^{T}$ is diagonal with entries $\|b_i\|^2$, so $(\det B)^2=\prod\|b_i\|^2$. Finally $\|a_i\|^2=\|b_i\|^2+\sum_{k<i}c_{ik}^2\|b_k\|^2\ge\|b_i\|^2$. Hence $|\det A|=\prod\|b_i\|\le\prod\|a_i\|$. $\blacksquare$

*Remark.* This proof uses the process of Gram and Schmidt. The hint of Exercise 4.6.1-15 goes through the matrix $AA^{T}$ instead.

**Equation (the bound of the coefficients, TAOCP eq. 4.6.1(26)).** If $\deg u=m$, $\deg v=n$ and all coefficients of $u$ and $v$ have absolute value at most $N$, then every coefficient of every polynomial computed by Algorithm C, and by Algorithm E, is at most $N^{m+n}(m+1)^{n/2}(n+1)^{m/2}$ in absolute value.

Node: 4.6.1-(26) · Lean: not yet stated

*Explanation.* The bound has the size of one determinant of order about $m+n$. In digits it grows linearly in $m+n$. This is what makes the subresultant algorithm usable for polynomials of high degree.

*Example.* For the pair $u_1,u_2$ of the example above, $N=7$, $m=6$, $n=5$, and the bound is $7^{11}\cdot7^{5/2}\cdot6^{3}\approx5.54\cdot10^{13}$. The largest coefficient among $u_3,\ldots,u_7$ of the subresultant sequence is $46\,346\,484$, the constant $u_7$. The bound holds with a wide margin.

*Proof.* A coefficient of a polynomial of the subresultant sequence is $\pm\det M_0$ by the subresultant theorem. The matrix $M_0$ has at most $n$ rows that are shifted copies of $u$ (length at most $\sqrt{m+1}\,N$) and at most $m$ rows that are copies of $v$ (length at most $\sqrt{n+1}\,N$), where the counts $n_2-n_j+1\le n$ and $n_1-n_j+1\le m$ hold since $n_j\ge1$ for a coefficient of a nonconstant polynomial. Hadamard's inequality gives $|\det M_0|\le(\sqrt{m+1}N)^{n}(\sqrt{n+1}N)^{m}=N^{m+n}(m+1)^{n/2}(n+1)^{m/2}$. The polynomials of Algorithm E are the same ones up to constant factors that divide them, so their coefficients are no larger. $\blacksquare$

**Equation (the growth without correction, TAOCP eq. 4.6.1(27)).** If each pseudo-remainder replaces the divisor at once, with no division by a content or by a factor $g h^{\delta}$, and $\delta_1=\delta_2=\cdots=1$, then every coefficient of $u_k$ is a polynomial of degree $a_k$ in the coefficients of $u_1,u_2$, with $a_1=a_2=1$ and $a_{k+1}=2a_k+a_{k-1}$. So $a_k=\bigl((1+\sqrt2)^{k-1}+(1-\sqrt2)^{k-1}\bigr)/2$, which grows like $(1+\sqrt2)^{k}$. For $m=n+1$ the polynomial $u_{n+1}$ has degree $1$, and its coefficients are bounded by about $N^{0.5(2.414)^n}$, where eq. 4.6.1(26) gives a bound with about $2n$ in the exponent of $N$.

Node: 4.6.1-(27) · Lean: not yet stated

*Explanation.* The exponent multiplies by $1+\sqrt2\approx2.414$ at each step, so the number of digits grows exponentially in the number of steps. This is why the plain remainder sequence of algebra textbooks is not used for computation.

*Example.* The exponents are $a_1,\ldots,a_9=1,1,3,7,17,41,99,239,577$. For the pair of the example 4.6.1-ex-coefficient-growth ($m=6$, $n=5$) the plain sequence $u_3,u_4,u_5,u_6$ has the largest coefficients $41$, $6548$, $709\,509\,456$ and $2\,026\,822\,031\,211\,503\,324\,160$, with $2,4,9,22$ digits. The bound $7^{41}$ for $u_6$ has $35$ digits, so $22$ digits is within it.

*Proof.* For $\delta=1$ one pseudo-division step gives $u_{k+1}=\ell(u_k)^2u_{k-1}-(\alpha x+\beta)\,u_k$, where $\alpha$ and $\beta$ are the two coefficients of the quotient. Each of them is a coefficient of $u_{k-1}$ times $\ell(u_k)$, or a similar product, so it has degree at most $a_k+a_{k-1}$. If each coefficient of $u_{k-1}$ has degree $a_{k-1}$ and each of $u_k$ has degree $a_k$, then the first term has degree $2a_k+a_{k-1}$. In the second term the quotient coefficients have degree $a_k+a_{k-1}$ and $u_k$ adds $a_k$, so the degree is again $2a_k+a_{k-1}$. The closed form satisfies the recurrence and the two starting values: $a_k=\bigl(\lambda^{k-1}+\mu^{k-1}\bigr)/2$ with $\lambda,\mu=1\pm\sqrt2$, the roots of $z^2=2z+1$. For $m=n+1$ the degrees fall by $1$ from $n_1=n+1$, so $u_{n+1}$ has degree $1$ and $a_{n+1}=\bigl((1+\sqrt2)^n+(1-\sqrt2)^n\bigr)/2\approx0.5(2.414)^n$, because $|1-\sqrt2|<1$. $\blacksquare$

**Equation (a common factor in Algorithm C, TAOCP eq. 4.6.1(28)).** Let $u_1,u_2,u_3,\ldots$ be the sequence of Algorithm C for $u_1,u_2$, with $\deg u_{j+1}=\deg u_j-1$ for all $j$. Let $w$ be a primitive polynomial with $\ell=\ell(w)$. The same algorithm on $wu_1,wu_2$ gives the sequence $wu_1,\ wu_2,\ \ell^{2}wu_3,\ \ell^{4}wu_4,\ \ell^{6}wu_5,\ \ldots$

Node: 4.6.1-(28) · Lean: not yet stated

*Explanation.* Algorithm E would give $w$ times the old sequence, because it removes contents. Algorithm C keeps the extra factor $\ell^{2k-4}$ in the $k$-th polynomial. The factors are small compared with the saving of the primitive-part computations. The case of general $\delta_j$ is Exercise 4.6.1-13.

*Example.* Take $u_1=x^4-2x^3+3x^2+x-5$, $u_2=2x^3+x^2-4x+3$ and $w=2x+3$, so $\ell=2$. The sequence for $(u_1,u_2)$ is $u_3=25x^2-22x-5$, $u_4=-183x+555$, $u_5=8478$. For $(wu_1,wu_2)$ the sequence is $wu_1$, $wu_2$, $200x^3+124x^2-304x-60=4wu_3$, $-5856x^2+8976x+26640=16wu_4$ and $1085184x+1627776=64wu_5$. The factors are $4,16,64=\ell^2,\ell^4,\ell^6$.

*Proof.* Write $g_j,h_j$ for the values of the run on $(u_1,u_2)$ and $u_j'$ for the polynomials of the run on $(wu_1,wu_2)$. The pair $wu_1,wu_2$ is primitive by Lemma 4.6.1G, so the first step changes nothing. Claim: $u_j'=\ell^{e_j}wu_j$ with $e_1=e_2=0$ and $e_j=2j-4$ for $j\ge3$. Since every $\delta_j$ is $1$, the update gives $h_j=g_j$ for $j\ge2$, and the relation of the first run reads $g_{j+1}^2u_j=u_{j+1}q_j+c_ju_{j+2}$ with $c_1=1$ and $c_j=g_j^2$ for $j\ge2$. In the second run $\ell(u_j')=\ell^{e_j+1}g_j$. Multiply the first relation by $\ell^{2e_{j+1}+2+e_j}w$: $\ell(u_{j+1}')^2u_j'=u_{j+1}'\cdot\ell^{e_{j+1}+2+e_j}q_j+\ell^{2e_{j+1}+2+e_j}c_jwu_{j+2}$. The pseudo-remainder over a domain is unique, so the last term is the pseudo-remainder of the second run. Its divisor is $1$ for $j=1$ and $\ell(u_j')^2=\ell^{2e_j+2}g_j^2$ for $j\ge2$. So $e_3=2e_2+2+e_1=2$, and for $j\ge2$, $e_{j+2}=2e_{j+1}+2+e_j-(2e_j+2)=2e_{j+1}-e_j$. This recurrence keeps the difference $e_{j+2}-e_{j+1}=e_{j+1}-e_j$, which is $e_4-e_3=2\cdot2-0-2=2$. So $e_j=2j-4$ for $j\ge3$. $\blacksquare$

**Definition C4.4.6.1.10 (resultant, Sylvester matrix, TAOCP Section 4.6.1).** For $u=u_mx^m+\cdots+u_0$ and $v=v_nx^n+\cdots+v_0$ the Sylvester matrix $\operatorname{Syl}(u,v)$ is the square matrix of order $m+n$ whose first $n$ rows are the coefficient lists of $x^{n-1}u,\ldots,xu,u$ and whose last $m$ rows are those of $x^{m-1}v,\ldots,xv,v$, written in the columns of $x^{m+n-1},\ldots,x^0$. The resultant is $\operatorname{Res}(u,v)=\det\operatorname{Syl}(u,v)$.

Node: 4.6.1-def-resultant · Lean: not yet stated

*Explanation.* The theorem that goes with it is: over a field, with $u_mv_n\ne0$, $\operatorname{Res}(u,v)=0$ if and only if $u$ and $v$ have a common factor of positive degree. So the gcd of two polynomials is "almost always" a constant: the resultant is a nonzero polynomial in the coefficients, so it vanishes only on a thin set. For monic $u,v$ with roots $\alpha_i$ and $\beta_j$ in an extension field, $\operatorname{Res}(u,v)=\prod_{i,j}(\alpha_i-\beta_j)$ (the handbook only checks this product on the examples below).

*Example.* For $u=x^2-3x+2$ (roots $1,2$) the matrix with $v=x^2-7x+12$ (roots $3,4$) is
$$\begin{pmatrix}1&-3&2&0\\0&1&-3&2\\1&-7&12&0\\0&1&-7&12\end{pmatrix}$$
and the determinant is $12=(1-3)(1-4)(2-3)(2-4)$. With $v=x^2-6x+8$ (roots $2,4$) the determinant is $0$, and $\gcd=x-2$. With $v=x^2-1$ it is $0$, and $\gcd=x-1$. For $u=x^3+x+1$ and $v=x^2-x+2$ (degrees $3,2$, order $5$) it is $1$, so they are coprime.

*Proof of the criterion.* Let $K$ be the field and suppose $u_mv_n\ne0$. A vector of coefficients $(a_{n-1},\ldots,a_0,b_{m-1},\ldots,b_0)$ times the matrix is the coefficient list of $au+bv$, with $\deg a<n$ and $\deg b<m$. So $\det\operatorname{Syl}=0$ if and only if there are $a,b$, not both zero, with $\deg a<n$, $\deg b<m$ and $au+bv=0$. If $u,v$ have a common factor $w$ of positive degree, take $a=v/w$ and $b=-u/w$: both are nonzero, with degrees $n-\deg w<n$ and $m-\deg w<m$. Conversely, suppose such $a,b$ exist, and suppose $\gcd(u,v)=1$. Then $au=-bv$ shows $v\mid au$, so $v\mid a$ (unique factorization in $K[x]$). Since $\deg a<n=\deg v$, $a=0$. Then $bv=0$, so $b=0$: a contradiction. So the gcd has positive degree. $\blacksquare$

**Theorem C4.4.6.1.11 (Sturm, TAOCP eq. 4.6.1(29) and the text after it).** Let $u$ be a real polynomial with distinct complex roots. Put $u_0=u$ and $u_1=u'$, and compute the sequence with remainders of the opposite sign, $c_ju_{j-1}=u_jq_j-d_ju_{j+1}$ with $c_j,d_j>0$ and $\deg u_{k+1}=0$. Let $V(a)$ be the number of changes of sign in $u_0(a),\ldots,u_{k+1}(a)$ with zeros left out. For any real $a<b$, the number of roots of $u$ in $a<x\le b$ is $V(a)-V(b)$.

Node: 4.6.1-thm-sturm · Lean: not yet stated

*Explanation.* The sequence is the remainder sequence of Euclid's algorithm with each remainder negated and scaled by a positive number. Distinct roots mean $\gcd(u,u')=1$ (Section 4.6.2), so the last polynomial is a nonzero constant. The count is for the half open interval, so a root at $b$ is counted and a root at $a$ is not.

*Example.* For $u=x^3-3x+1$ take $u_1=3x^2-3$. Dividing, $u_0=\tfrac x3u_1+(-2x+1)$, so $u_2=2x-1$ is the negated remainder. Then $u_1=(\tfrac32x+\tfrac34)u_2-\tfrac94$, so $u_3=\tfrac94$. The values at the points $-2,-1,0,\tfrac12,1,2$ give $V=3,2,2,1,1,0$. So the numbers of roots in $(-2,-1]$, $(-1,0]$, $(0,\tfrac12]$, $(\tfrac12,1]$, $(1,2]$ are $1,0,1,0,1$. The roots are $-1.879$, $0.347$ and $1.532$ (to three decimals), one in each of the first, third and fifth interval. At $x=\tfrac12$, $u_2$ is zero, and the sequence $-\tfrac38,\ -\tfrac94,\ 0,\ \tfrac94$ has one change when the zero is left out.

*Proof.* Two consecutive polynomials $u_{j-1},u_j$ never vanish at the same point: if they did, the relation $c_ju_{j-1}=u_jq_j-d_ju_{j+1}$ would give $u_{j+1}=0$ there, and then every later polynomial vanishes by the same relation, but $u_{k+1}$ is a nonzero constant. The count $V$ can change only where some $u_j$ vanishes. Let $x_0$ be a root of $u_j$ with $1\le j\le k$. The relation gives $u_{j-1}(x_0)=-(d_j/c_j)u_{j+1}(x_0)$ and both are nonzero, so they have opposite signs. Then the signs $u_{j-1},u_j,u_{j+1}$ have exactly one change, whatever the sign of $u_j$ near $x_0$ is. So passing $x_0$ does not change $V$. Let $x_0$ be a root of $u_0$. Then $u_1(x_0)=u'(x_0)\ne0$, since the roots are distinct. If $u_1(x_0)>0$ the polynomial $u_0$ increases through $0$: the signs of $(u_0,u_1)$ are $(-,+)$ just before $x_0$, one change, and $(+,+)$ just after, none. If $u_1(x_0)<0$ they are $(+,-)$ then $(-,-)$. At $x_0$ itself, with the zero left out, the signs are those of just after. So $V$ drops by exactly $1$ as $x$ passes a root of $u_0$, and the drop is counted at the root. The sum over the roots in $(a,b]$ is $V(a)-V(b)$. $\blacksquare$

**Example C4.4.6.1.12 (growth of the coefficients, added by C4).** Take $u=3x^6+2x^5-4x^4+x^3+5x^2-2x+7$ and $v=2x^5-x^4+3x^3+4x^2-x+5$ over $\mathbb Z$. They are primitive. The three methods give these sequences of polynomials after the first two.

| step | plain remainders (no correction) | Algorithm E (primitive part) | Algorithm C (divide by $gh^\delta$) |
|---|---|---|---|
| 3 | $-27,-41,-2,-31,-7$ | $27,41,2,31,7$ | $-27,-41,-2,-31,-7$ |
| 4 | $6548,1460,2272,4408$ | $1637,365,568,1102$ | $1637,365,568,1102$ |
| 5 | $650337984,-29451600,709509456$ | $55756,-2525,60829$ | $55756,-2525,60829$ |
| 6 | $-2026822031211503324160,\ 1053814457586799991808$ | $1389835,-722623$ | $-1389835,722623$ |

Node: 4.6.1-ex-coefficient-growth · Lean: not yet stated

*Explanation.* The plain sequence reaches $22$ digits after four remainders. Algorithms E and C reach $7$ digits. For this pair every polynomial of Algorithm C is primitive, so the two reduced algorithms give the same polynomials up to sign, and the work that differs is only the gcd of the coefficients, which E does and C does not. The pair $(wu_1,wu_2)$ of eq. 4.6.1(28) is a case where they differ. In each of the four steps $\delta=1$, so $h=g$ and the divisor $gh^{\delta}$ of Algorithm C is $g^2$.

### Algorithms and programs

**Algorithm C4.4.6.1.13 (division of polynomials over a field, TAOCP Algorithm 4.6.1D).** Input: $u$ of degree $m$ and $v$ of degree $n$ over a field, $v_n\ne0$, $m\ge n$. Output: the quotient $q$ of degree $m-n$ and the remainder $r$ of degree below $n$ with $u=qv+r$.

Node: Algorithm 4.6.1D · Lean: not yet stated

*The idea.* Take the top term of $u$, cancel it with a multiple of $x^kv$, and repeat on what is left, from the top degree down.

*The steps.*

```text
w <- 1 / v[n]
for k from m-n down to 0:
    q[k] <- u[n+k] * w
    for i from 0 to n-1:
        u[k+i] <- u[k+i] - q[k] * v[i]
for i from 0 to n-1:
    r[i] <- u[i]
return q, r
```

*A worked run.* Over $\mathbb F_7$ with $u=3x^5+x^4+0x^3+4x^2+0x+6$ and $v=2x^2+5x+3$, so $m=5$, $n=2$ and $w=2^{-1}=4$. The table lists the coefficients of $u$ in the positions $n+k-1$ down to $0$ after each pass.

| $k$ | $q_k$ | coefficients of $u$ left after the pass, from degree $n+k-1$ down |
|---|---|---|
| $3$ | $3\cdot4=12\equiv5$ | $4,6,4,0,6$ |
| $2$ | $4\cdot4=16\equiv2$ | $3,5,0,6$ |
| $1$ | $3\cdot4=12\equiv5$ | $1,6,6$ |
| $0$ | $1\cdot4=4$ | $0,1$ |

The first pass subtracts $5x^3v=5\cdot(2,5,3)=(3,4,1)$ from the top three coefficients $(3,1,0)$ and leaves $(0,-3,-1)\equiv(0,4,6)$. So $q=5x^3+2x^2+5x+4$ and $r=0x+1=1$. The program of the check multiplies back: $qv+r=u$ modulo $7$.

*Correctness.* Invariant: before the pass for $k$, the polynomial $u_{\rm cur}=u-\bigl(\sum_{j>k}q_jx^j\bigr)v$ has no terms above $x^{n+k}$, and the array holds its coefficients. The invariant holds for $k=m-n$ with the empty sum. The pass sets $q_k=u_{n+k}/v_n$ and subtracts $q_kx^kv$, which kills the term $x^{n+k}$ (the entry $u_{n+k}$ is not touched by the loop on $i<n$ and is never read again). So the invariant holds for $k-1$. After $k=0$ the polynomial has degree below $n$, and its coefficients are $r$. The relation $u=qv+r$ is the invariant at the end.

*Cost.* The loop runs $m-n+1$ times. Each pass does one multiplication by $w$ and $n$ multiplications and $n$ subtractions. So $n(m-n+1)$ multiply-subtracts and $m-n+1$ multiplications, plus one reciprocal. For $m=5$, $n=2$ that is $8$ multiply-subtracts and $4$ multiplications. If $v$ is monic, $w=1$ and the multiplications by $w$ disappear. Exercise 4.6.1-27 speeds up a division whose remainder is known to be zero.

**Algorithm C4.4.6.1.14 (Euclid's algorithm over a field, TAOCP Section 4.6.1, added by C4 as pseudocode).** Input: nonzero polynomials $u,v$ over a field. Output: the monic gcd.

Node: 4.6.1-alg-euclid-field · Lean: not yet stated

*The idea.* Replace $(u,v)$ by $(v,u\bmod v)$ until the remainder is $0$. The last nonzero polynomial is a gcd, and dividing it by its leading coefficient makes it monic.

*The steps.*

```text
while v != 0:
    r <- u mod v        (algorithm D)
    u <- v
    v <- r
return u / lead(u)
```

*A worked run.* Over $\mathbb F_5$ let $u=x^5+x^4+2x^3+2x^2+x+1$ and $v=x^4+x^3+3x^2+x+2$ (the product of $x^2+1$ with $x^3+x^2+x+1$ and with $x^2+x+2$).

| pass | $u$ | $v$ | quotient | remainder $u\bmod v$ |
|---|---|---|---|---|
| 1 | $x^5+x^4+2x^3+2x^2+x+1$ | $x^4+x^3+3x^2+x+2$ | $x$ | $4x^3+x^2+4x+1$ |
| 2 | $x^4+x^3+3x^2+x+2$ | $4x^3+x^2+4x+1$ | $4x+3$ | $4x^2+4$ |
| 3 | $4x^3+x^2+4x+1$ | $4x^2+4$ | $x+4$ | $0$ |

The last nonzero polynomial is $4x^2+4$. Multiplied by $4^{-1}=4$ it is $x^2+1$, which is the gcd.

*Correctness.* Invariant: $\gcd(u,v)$ equals the gcd of the original pair. A common divisor of $u,v$ divides $r=u-qv$ and $v$, and conversely. The degree of $v$ decreases at each pass, so the loop stops. At the end $v=0$ and $\gcd(u,0)=u$.

*Cost.* A pass with $\deg u=a$, $\deg v=b$ costs $b(a-b+1)$ multiply-subtracts. The degrees of the remainders decrease by at least $1$, so there are at most $\deg v+1$ passes, and the total is $O(\deg u\cdot\deg v)$ operations. In the example the three passes cost $4\cdot2$, $3\cdot2$ and $2\cdot2$ multiply-subtracts, so $18$ in all. Exercise 4.6.1-4 gives the average behavior modulo $p$ and Exercise 4.6.1-5 the chance that two polynomials are coprime. Exercise 4.6.1-2 is a run modulo $7$, Exercise 4.6.1-3 extends the algorithm to find the cofactors, and Exercise 4.6.1-26 reads its quotients as a continued fraction.

**Algorithm C4.4.6.1.15 (pseudo-division, TAOCP Algorithm 4.6.1R).** Input: $u$ of degree $m$, $v$ of degree $n\le m$ over a commutative ring with $\ell(v)\ne0$. Output: $q$ and $r$ with $\ell(v)^{m-n+1}u=qv+r$ and $\deg r<n$.

Node: Algorithm 4.6.1R · Lean: not yet stated

*The idea.* The same loop as division, but each pass first multiplies the remaining part of $u$ by $v_n$, so that the top coefficient of $u$ is a multiple of $v_n$ and no division is needed. The quotient coefficient takes the power of $v_n$ that the later passes have not yet applied.

*The steps.*

```text
P[0] <- 1;  for k from 1 to m-n:  P[k] <- P[k-1] * v[n]
for k from m-n down to 0:
    t <- u[n+k]
    q[k] <- t * P[k]
    for i from 0 to n+k-1:  u[i] <- v[n] * u[i]
    for i from 0 to n-1:    u[k+i] <- u[k+i] - t * v[i]
for i from 0 to n-1:  r[i] <- u[i]
return q, r
```

*A worked run.* Over $\mathbb Z$ with $u=2x^4-3x^3+0x^2+x-5$ and $v=3x^2+x-2$: $m=4$, $n=2$, $v_n=3$, $P=(1,3,9)$.

| $k$ | $t=u_{n+k}$ | $q_k=tP_k$ | $u$ after the pass, from degree $n+k-1$ down |
|---|---|---|---|
| $2$ | $2$ | $18$ | $-11,4,3,-15$ |
| $1$ | $-11$ | $-33$ | $23,-13,-45$ |
| $0$ | $23$ | $23$ | $-62,-89$ |

The first pass multiplies the four lower coefficients $(-3,0,1,-5)$ by $3$ to get $(-9,0,3,-15)$. Then it subtracts $t\cdot(1,-2)=(2,-4)$ from the first two entries, since $x^2v$ has the coefficients $3,1,-2$ and the top one cancels. This gives $(-11,4,3,-15)$. The result is $q=18x^2-33x+23$ and $r=-62x-89$, with $27u=qv+r$.

*Correctness.* Let $t_k=u_{n+k}$ be the entry read in the pass for $k$, and let $A_k$ be the polynomial held in the array after that pass, with $A_{m-n+1}=u$. Invariant: $v_n^{\,m-n+1-k}\,u=\bigl(\sum_{j\ge k}t_jv_n^{\,j-k}x^j\bigr)v+A_k$ and $\deg A_k<n+k$. For $k=m-n+1$ the sum is empty. The pass sets $A_k=v_nA_{k+1}-t_kx^kv$, whose coefficient of $x^{n+k}$ is $v_nt_k-t_kv_n=0$. Multiplying the invariant for $k+1$ by $v_n$ and moving $t_kx^kv$ gives the invariant for $k$. At $k=0$ the exponent is $m-n+1$, the quotient is $\sum_jt_jv_n^{\,j}x^j$, which is the stored $q_j=t_jP_j$, and $r=A_0$.

*Cost.* The table of powers needs $m-n$ multiplications. The pass for $k$ needs one multiplication for $q_k$, $n+k$ for the scaling and $n$ for the products $tv_i$, in all $2n+k+1$. Over $k=0,\ldots,m-n$ the total is $(m-n)+(m-n+1)(2n+1)+\tfrac12(m-n)(m-n+1)$ multiplications. For $m=4$, $n=2$ this is $2+15+3=20$. The sizes of the integers grow: $q_k$ contains $v_n^{k}$. Exercise 4.6.1-1 is a pseudo-division by hand, and Exercise 4.6.1-14 finds a factor $\ell(v)$ in the remainder when the degrees drop by $2$ or more.

**Algorithm C4.4.6.1.16 (generalized Euclid for primitive polynomials, TAOCP Algorithm 4.6.1E).** Input: nonzero $u,v$ over a UFD $S$, with an algorithm for the gcd in $S$ and for exact division in $S$. Output: a gcd of $u$ and $v$.

Node: Algorithm 4.6.1E · Lean: not yet stated

*The idea.* Split off the gcd $d$ of the contents. Then run the Euclid loop with pseudo-division on the primitive parts. After each division keep only the primitive part of the remainder, which keeps the integers small, and multiply by $d$ at the end.

*The steps.*

```text
d <- gcd(cont(u), cont(v))
u <- pp(u);  v <- pp(v)
if deg(u) < deg(v):  swap u and v
loop:
    r <- pseudo-remainder of u by v        (algorithm R)
    if r = 0:  break
    if deg(r) = 0:  v <- 1;  break
    u <- v;  v <- pp(r)
return d * v
```

*A worked run.* Take the pair of the example of growth. Both are primitive, so $d=1$. The loop runs five times, each time with $\delta=1$.

| pass | $u$ | $v$ | content of $r$ | $\operatorname{pp}(r)$ |
|---|---|---|---|---|
| 1 | $3,2,-4,1,5,-2,7$ | $2,-1,3,4,-1,5$ | $-1$ | $27,41,2,31,7$ |
| 2 | $2,-1,3,4,-1,5$ | $27,41,2,31,7$ | $4$ | $1637,365,568,1102$ |
| 3 | $27,41,2,31,7$ | $1637,365,568,1102$ | $-729$ | $55756,-2525,60829$ |
| 4 | $1637,365,568,1102$ | $55756,-2525,60829$ | $-2679769$ | $1389835,-722623$ |
| 5 | $55756,-2525,60829$ | $1389835,-722623$ | constant $\ne0$ | |

At pass $5$ the remainder has degree $0$, so $v\leftarrow1$ and the result is $1$: the polynomials are coprime over $\mathbb Z$ and over $\mathbb Q$. The content takes the sign that makes the primitive part start with a positive coefficient. So the pseudo-remainder of pass $1$ is $-27,-41,-2,-31,-7$, and the pseudo-remainders of passes $2$ to $4$ are $4$, $-729$ and $-2679769$ times the polynomials of the last column. Here $4=2^2$, $729=27^2$ and $2679769=1637^2$ are the squares of the leading coefficients of $u$ in those passes, as the factor $gh^{\delta}=g^2$ of Algorithm C predicts. The program of the check prints each remainder.

*Correctness.* Invariant: at the top of the loop, $u,v$ are primitive, and $d\cdot\gcd(u,v)$ is a gcd of the original pair, up to a unit. By Equation (7) the content and the primitive part separate, which holds the invariant after step one. By the theorem on pseudo-division, $\gcd(u,v)=\gcd(v,\operatorname{pp}(r))$ and both are primitive. If $r=0$ the answer is $v$. If $\deg r=0$ then $r$ is a nonzero element of $S$ and $\operatorname{pp}(r)=1$, so $\gcd=1$. The degree of $v$ decreases at each pass, so the loop stops.

*Cost.* Each pass costs one pseudo-division and one gcd of the coefficients of $r$ with the exact divisions by that gcd. For random input the degrees fall by $1$ per pass, so there are about $\deg v$ passes. The coefficient size is bounded by eq. 4.6.1(26). The gcds of coefficients are what Algorithm C removes. Exercise 4.6.1-9 extends the algorithm to find cofactors $U,V$ with $uV+Uv$ of degree $0$.

**Algorithm C4.4.6.1.17 (the subresultant gcd, TAOCP Algorithm 4.6.1C).** Input and output as for E.

Node: Algorithm 4.6.1C · Lean: not yet stated

*The idea.* Run the pseudo-division loop of E, but instead of the primitive part divide each remainder by the exact factor $g\,h^{\delta}$, which the subresultant theorem proves to divide it. Keep $g$ (the leading coefficient of the old divisor) and $h$ with the update $h\leftarrow h^{1-\delta}g^{\delta}$.

*The steps.*

```text
d <- gcd(cont(u), cont(v))
u <- pp(u);  v <- pp(v)
g <- 1;  h <- 1
loop:
    delta <- deg(u) - deg(v)
    r <- pseudo-remainder of u by v        (algorithm R)
    if r = 0:  break
    if deg(r) = 0:  v <- 1;  break
    u <- v
    v <- r / (g * h^delta)                 (exact division)
    g <- lead(u)
    h <- h^(1 - delta) * g^delta           (an exact quotient in S)
return d * pp(v)
```

*A worked run.* The same pair as in the run of Algorithm E. Each row shows the state at the top of the loop.

| pass | $u$ | $v$ | $g$ | $h$ |
|---|---|---|---|---|
| 1 | $3,2,-4,1,5,-2,7$ | $2,-1,3,4,-1,5$ | $1$ | $1$ |
| 2 | $2,-1,3,4,-1,5$ | $-27,-41,-2,-31,-7$ | $2$ | $2$ |
| 3 | $-27,-41,-2,-31,-7$ | $1637,365,568,1102$ | $-27$ | $-27$ |
| 4 | $1637,365,568,1102$ | $55756,-2525,60829$ | $1637$ | $1637$ |
| 5 | $55756,-2525,60829$ | $-1389835,722623$ | $55756$ | $55756$ |

In pass $1$ the pseudo-remainder is $-27,-41,-2,-31,-7$ and the divisor $gh^\delta=1$. In pass $2$ the pseudo-remainder of $(2,-1,3,4,-1,5)$ by $(-27,-41,\ldots)$ is $6548,1460,2272,4408$. It is divisible by $gh^{\delta}=2\cdot2=4$, and the quotient is $1637,365,568,1102$. Each $\delta$ is $1$, so $h=g$ at each pass. At pass $5$ the pseudo-remainder is the constant $144\,078\,776\,393\,519\,424=55756^2\cdot46\,346\,484$, which is $gh^{\delta}u_7$, and $v\leftarrow1$. The answer is $d\cdot\operatorname{pp}(1)=1$. The pseudocode does not divide this last remainder, because only its degree matters.

*Correctness.* Invariant: at the top of the loop, $(u,v)=(u_j,u_{j+1})$ of the theorem on subresultant remainders, $g=g_j$ and $h=h_j$. The pseudo-division gives the relation (16) with $g_{j+1}^{\delta_j+1}u_j=u_{j+1}q_j+(\text{remainder})$, and the theorem says that the remainder equals $g_jh_j^{\delta_j}u_{j+2}$ with $u_{j+2}$ in $S[x]$. The update of $g$ and $h$ restores the invariant for $j+1$. The gcd of the pairs is preserved up to a unit and a constant, because $u_{j+2}$ differs from the primitive part of the remainder by a constant factor. Therefore the final $d\cdot\operatorname{pp}(v)$ is a gcd. The degrees fall, so the loop stops.

*Cost.* Each pass costs a pseudo-division and at most $n$ exact divisions by $gh^{\delta}$, and no gcd of coefficients. In the example the five pseudo-divisions have $n=5,4,3,2,1$ and $m-n=1$, so $4n+4$ multiplications each by the count of the pseudo-division algorithm: $24+20+16+12+8=80$ multiplications in all, plus the exact divisions. By eq. 4.6.1(26) the integers have at most about $(m+n)\log_{10}N+\tfrac n2\log_{10}(m+1)+\tfrac m2\log_{10}(n+1)$ digits. For input with a nontrivial gcd the sequence of eq. (28) shows the extra factors. Exercise 4.6.1-21 asks to prove the time $O(n^4(\log Nn)^2)$ for two polynomials of degree $n$ with coefficients bounded by $N$. Exercises 4.6.1-11, 4.6.1-12, 4.6.1-13, 4.6.1-24 and 4.6.1-25 study the matrices, the factors and an improvement of the algorithm.

### The exercises

The table lists the 5 exercises of Section 4.6 and the 27 exercises of Section 4.6.1. The ratings and the marks are those of the printed book, and the kinds are those of the solution files of X2.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.6-1 | 10 |  | K3 | not yet stated | X2, Exercise 4.6-1 |
| 4.6-2 | 17 |  | K1 | not yet stated | X2, Exercise 4.6-2 |
| 4.6-3 | 20 | M | K3 | not yet stated | X2, Exercise 4.6-3 |
| 4.6-4 | 21 | ▶ | K5 | not yet stated | X2, Exercise 4.6-4 |
| 4.6-5 | 21 | ▶ M | K5 | not yet stated | X2, Exercise 4.6-5 |
| 4.6.1-1 | 10 |  | K8 | not yet stated | X2, Exercise 4.6.1-1 |
| 4.6.1-2 | 15 |  | K8 | not yet stated | X2, Exercise 4.6.1-2 |
| 4.6.1-3 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.1-3 |
| 4.6.1-4 | 30 | ▶ M | K3 | not yet stated | X2, Exercise 4.6.1-4 |
| 4.6.1-5 | 22 | M | K3 | not yet stated | X2, Exercise 4.6.1-5 |
| 4.6.1-6 | 23 | M | K5 | not yet stated | X2, Exercise 4.6.1-6 |
| 4.6.1-7 | 10 | M | K3 | not yet stated | X2, Exercise 4.6.1-7 |
| 4.6.1-8 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.1-8 |
| 4.6.1-9 | 25 | M | K1 | not yet stated | X2, Exercise 4.6.1-9 |
| 4.6.1-10 | 28 | M | K1 | not yet stated | X2, Exercise 4.6.1-10 |
| 4.6.1-11 | 22 | M | K8 | not yet stated | X2, Exercise 4.6.1-11 |
| 4.6.1-12 | 24 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.1-12 |
| 4.6.1-13 | 22 | M | K1 | not yet stated | X2, Exercise 4.6.1-13 |
| 4.6.1-14 | 29 | M | K1 | not yet stated | X2, Exercise 4.6.1-14 |
| 4.6.1-15 | 26 | M | K1 | not yet stated | X2, Exercise 4.6.1-15 |
| 4.6.1-16 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 4.6.1-16 |
| 4.6.1-17 | 32 | M | K5 | not yet stated | X2, Exercise 4.6.1-17 |
| 4.6.1-18 | 24 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.1-18 |
| 4.6.1-19 | 39 | M | K5 | not yet stated | X2, Exercise 4.6.1-19 |
| 4.6.1-20 | 40 | M | informal | not yet stated | X2, Exercise 4.6.1-20 |
| 4.6.1-21 | 25 | M | K5 | not yet stated | X2, Exercise 4.6.1-21 |
| 4.6.1-22 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.1-22 |
| 4.6.1-23 | 22 | M | K3 | not yet stated | X2, Exercise 4.6.1-23 |
| 4.6.1-24 | 21 | M | K5 | not yet stated | X2, Exercise 4.6.1-24 |
| 4.6.1-25 | 24 | M | K5 | not yet stated | X2, Exercise 4.6.1-25 |
| 4.6.1-26 | 26 | ▶ M | K5 | not yet stated | X2, Exercise 4.6.1-26 |
| 4.6.1-27 | 23 | M | K3 | not yet stated | X2, Exercise 4.6.1-27 |

Exercises 4.6-1 to 4.6-3 are hand computations with the rules of the section (arithmetic modulo 10, a true or false check on degrees, and a bound for the product coefficients). Exercises 4.6-4 and 4.6-5 speed up the product modulo 2 by packing coefficients into words and by Karatsuba's method. In 4.6.1, Exercises 1 and 2 are a pseudo-division and a gcd modulo 7, Exercise 3 is the extended Euclid algorithm over a field, and Exercises 4 and 5 are the average behavior of Euclid's algorithm modulo $p$ and the chance that two polynomials are coprime. Exercise 6 asks whether the binary gcd of Section 4.5.2 carries over to polynomials. Exercises 7 to 10 are about units, irreducibility over $\mathbb Z$ and $\mathbb Q$, a Bezout-type test of coprimality and unique factorization of polynomials. Exercises 11, 12 and 24 work with the matrix of the subresultant proof, and Exercise 12 is the Sylvester criterion. Exercise 13 is eq. 4.6.1(28), and Exercise 14 finds a factor $\ell(v)$ in a pseudo-remainder. Exercise 15 proves Hadamard's inequality and Exercise 16 shows that a nonzero multivariate polynomial rarely vanishes on a random point. Exercises 17 to 19 take division to string polynomials and to matrices, Exercise 20 asks for an investigation of approximate gcds, and Exercise 21 bounds the running time of Algorithm C. Exercises 22 and 23 are Sturm's theorem and its case with all roots real, Exercise 25 improves Algorithm C, Exercise 26 gives the polynomial analog of best approximation by continued fractions, and Exercise 27 speeds up a division with zero remainder.

### Lean

The project tamnd/taocp-lean has no file for Section 4.6 or Section 4.6.1. Mathlib has statements that match several items, and each name below was compiled with `#check` against the Mathlib of the project. Division by a monic polynomial: `Polynomial.modByMonic_add_div`, `Polynomial.degree_modByMonic_lt` and the uniqueness `Polynomial.div_modByMonic_unique`. Over a field, `Polynomial.degree_mod_lt` gives $\deg(p\bmod q)<\deg q$ for $q\ne0$. Gauss's lemma and the content: `Polynomial.IsPrimitive.mul` (the product of primitive polynomials is primitive), `Polynomial.content_mul` and `Polynomial.eq_C_content_mul_primPart`, under the hypotheses on the coefficient ring that the file `Mathlib/RingTheory/Polynomial/Content.lean` states. The Sylvester matrix and the resultant: `Polynomial.sylvester` and `Polynomial.resultant` in `Mathlib/RingTheory/Polynomial/Resultant/Basic.lean`. Over a field, `Polynomial.resultant_eq_zero_iff` says that the resultant is zero if and only if one polynomial is nonzero and the two are not coprime (`IsCoprime`), which is the criterion of this chapter. For a monic first polynomial, `Polynomial.isUnit_resultant_iff_isCoprime` gives the version over a general commutative ring. Mathlib defines the Sturm sequence as `Polynomial.sturmSeq` in `Mathlib/Algebra/Polynomial/Sturm/Sequence.lean`, and that file proves only algebraic properties of the sequence: the counting theorem of Sturm is not in Lean yet. A search of the Mathlib source found no pseudo-division, no subresultant sequence and no Hadamard inequality for determinants, so these are not in Lean yet.

### Notes and history

The handbook proves the division theorem, Gauss's lemma, the structure of content and primitive part, the correctness of pseudo-division and of the primitive-part algorithm, Hadamard's inequality, the criterion of the resultant and Sturm's theorem. It proves only the first case of the determinant form of the subresultant theorem. The general step is left to Exercise 4.6.1-24 and its neighbors, and the handbook checked it by program on the examples. The product formula of the resultant in terms of roots is only checked on examples. The row operations on the matrix in the proof of the subresultant theorem are a proof device, not an algorithm of the section.

Gauss proved the lemma on primitive polynomials over the integers in article 42 of the *Disquisitiones Arithmeticae* (1801). Simon Stevin used Euclid's algorithm for polynomials in *L'Arithmétique* (1585). The subresultant algorithm is due to G. E. Collins (*J. ACM* 14, 1967), with the improvements of W. S. Brown and J. F. Traub (*J. ACM* 18, 1971). J. Sylvester introduced the determinant of the resultant in 1840. J. Hadamard proved his inequality in 1893. C. Sturm published his theorem in 1835. W. Habicht (1948) gave the structure theory of subresultants that later treatments use, and the fraction-free Gaussian elimination of E. H. Bareiss (*Math. Comp.* 22, 1968) is a method for determinants of the same kind.

*Erratum.* In the general step of the proof that each $h_j$ lies in $S$ (the text between eqs. 4.6.1(22) and 4.6.1(23)), the first row of the block of $C$ rows should have the index $n_2-n_j-1$, like the other blocks. The printed index $n_2+n_j-1$ does not fit the case $j=3$ of eqs. 4.6.1(21) and 4.6.1(22), where the block is $C_1,C_0$ and $n_2-n_3-1=1$.

The outline of this volume lists an item "Algorithm 4.6.1T". The section has no algorithm with that name, so the chapter does not cover one.
