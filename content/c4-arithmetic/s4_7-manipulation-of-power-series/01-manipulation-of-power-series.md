---
title: Manipulation of power series
follows: "4.7"
nodes: [4.7-def-series, 4.7-(2), 4.7-(3), 4.7-(4), 4.7-(9), 4.7-thm-lagrange, 4.7-(16), 4.7-(18), 4.7-(20), 4.7-(21), 4.7-(26), 4.7-(27), 4.7-(29), 4.7-(31), 4.7-alg-product, 4.7-alg-quotient, 4.7-alg-power, 4.7-alg-exp-log, Algorithm 4.7L, Algorithm 4.7T, Algorithm 4.7N, 4.7-(17), 4.7-alg-brent-traub, 4.7-ex-reversion-run]
sources: [Knu97]
reads_with: []
requires: [P2, P6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Manipulation of power series

### Overview

A program cannot hold an infinite series, but it can hold the first $N$ coefficients, and for almost every operation that is enough: the coefficient of $z^n$ in the answer depends only on coefficients of index at most $n$ in the data. Section 4.7 turns this observation into algorithms. Sums, products and quotients follow from the rule for multiplying polynomials. A power $V(z)^\alpha$, an exponential and a logarithm follow from a differential equation that the result satisfies, and this avoids the binomial theorem altogether. The longest part of the section is reversion: given $z=t+V_2t^2+\cdots$, find $t$ as a series in $z$. The section gives the formula of Lagrange for it and three algorithms, the Lagrangian method, the matrix method of Thacher, and a doubling method that applies Newton's iteration to series. It ends with the iteration of a series by itself, which leads to the function of Schröder and to the method of Brent and Traub, and with a remark on series that solve a polynomial equation. The reader needs the polynomial arithmetic of Section 4.6, the habit of Section 4.3.1 of building a quotient one digit at a time (here from the lowest coefficient up), and the generating functions of Section 1.2.9.

### The ideas

A series, for the purposes of a program, is a polynomial with a tail that is never read. Write $U(z)=U_0+U_1z+U_2z^2+\cdots$ and keep the coefficients of index below a chosen $N$. Because $W_n$ in a sum, a product, a quotient or a power needs only the input coefficients of index at most $n$, a program can compute $W_0,W_1,\ldots$ in turn while the input coefficients are still arriving; such a program is called online.

Division shows the pattern. The rule $W=U/V$ with $V_0\ne0$ is the product rule solved for its newest unknown, so no long division is needed: each coefficient costs one multiplication for every earlier coefficient and one division by $V_0$. Powers follow the same pattern with a twist. If $W=V^\alpha$, then $W'V=\alpha WV'$, and comparing coefficients gives a recurrence for $W_n$ with about $2n$ multiplications. The same device gives $e^V$ and $\ln V$, which satisfy $W'=V'W$ and $VL'=V'$.

Reversion is where the closed form pays off. The coefficient of $z^n$ in the reverted series is $\frac1n[t^{n-1}]P(t)^{-n}$ with $P(t)=V(t)/t$, so the task reduces to negative powers of one series, and the rule for powers makes each step cheap. Thacher's method instead keeps a table of the powers $t^m$ expressed in $z$ and extends it one column at a time, and Newton's method doubles the number of correct coefficients in each round.

Iteration brings in conjugation. If $V(U(z))=u\,V(z)$, then $U^{[n]}(z)=V^{[-1]}(u^nV(z))$, so every iterate costs one composition, whatever $n$ is. The function $V$ is found one coefficient at a time from a triangular system, provided that $u$ is neither $0$ nor a root of unity, and the method of Brent and Traub finds many coefficients at once by doubling. When $u=1$ the conjugation fails, and a differential equation takes its place once more: a single series $V$ with $V(U)=U'V$ pins down every iterate of $U$.

### Definitions, results and proofs

Every algorithm below works with truncated series, so the first task is to say exactly what is computed and what is discarded.

**Definition C4.4.7.1 (power series, truncation, TAOCP Section 4.7).** Let $K$ be a field. A power series over $K$ is an infinite sequence $U=(U_0,U_1,U_2,\ldots)$ of elements of $K$, written $U(z)=\sum_{n\ge0}U_nz^n$, and $[z^n]U(z)=U_n$. The sum is $(U+V)_n=U_n+V_n$. The product is given by eq. (2) below. For a positive integer $N$, the truncation modulo $z^N$ is the list $(U_0,\ldots,U_{N-1})$, and $U=V+O(z^N)$ means that $U_n=V_n$ for $n<N$. A polynomial is a series with finitely many nonzero coefficients.

Node: 4.7-def-series · Lean: `PowerSeries`, from Mathlib

A series here is a formal object: it has no value at a point and no question of convergence. The first $N$ coefficients of a sum or a product depend only on the first $N$ coefficients of the factors, so truncations modulo $z^N$ form a ring, and the machine arithmetic of Section 4.7 is exact arithmetic in $K[z]/(z^N)$. The field matters from eq. (9) on, because the division by $n$ there needs $n\ne0$ in $K$; the book works over a field such as $\mathbb Q$.

For $N=4$ the series $1+z+z^2+z^3+\cdots$ and $1-z$ have the truncations $(1,1,1,1)$ and $(1,-1,0,0)$. Their product modulo $z^4$ is $(1,0,0,0)$, so each is the inverse of the other. Truncation also forgets: a polynomial of degree $3$ read modulo $z^2$ loses its terms of degree $2$ and $3$, as in $5-z+2z^2+7z^3=5-z+O(z^2)$.

The product is the first operation to make explicit.

**Equation (the convolution rule, TAOCP eq. 4.7-(2)).** For $W=UV$, $W_n=\sum_{k=0}^nU_kV_{n-k}$ for $n=0,1,2,\ldots$.

Node: 4.7-(2) · Lean: `PowerSeries.coeff_mul`, from Mathlib

This is the rule of Section 4.6 for the product of polynomials with the bound on the degree removed. The sum has $n+1$ terms and uses only $U_0,\ldots,U_n$ and $V_0,\ldots,V_n$, which is the property that makes the arithmetic online. The Lean lemma writes the same sum over the pairs $(i,j)$ with $i+j=n$.

Let $U=3+z-2z^2+4z^3+z^4$ and $V=2+z+3z^2-z^3+z^4$. Then $W_0=3\cdot2=6$, $W_1=3\cdot1+1\cdot2=5$, $W_2=3\cdot3+1\cdot1+(-2)\cdot2=6$, $W_3=3\cdot(-1)+1\cdot3+(-2)\cdot1+4\cdot2=6$ and $W_4=3\cdot1+1\cdot(-1)+(-2)\cdot3+4\cdot1+1\cdot2=2$. So $UV=6+5z+6z^2+6z^3+2z^4+O(z^5)$, and each coefficient used no entry of index above its own.

*Proof.* The idea is to multiply term by term and collect by degree. The product of $U_jz^j$ and $V_kz^k$ contributes $U_jV_kz^{j+k}$, so the coefficient of $z^n$ is the sum of $U_jV_k$ over $j+k=n$, which is the sum of eq. (2) once the index $j$ is called $k$, so that the other index becomes $n-k$. Since $j+k=n$ forces $j,k\le n$, no coefficient of index above $n$ enters. $\blacksquare$

Division is the inverse of this operation, and the triangular shape of eq. (2) is what makes it easy.

**Equation (the quotient rule, TAOCP eq. 4.7-(3)).** Let $V_0\ne0$. There is exactly one series $W$ with $WV=U$, and its coefficients are $W_n=\bigl(U_n-\sum_{k=0}^{n-1}W_kV_{n-k}\bigr)/V_0$ for $n\ge0$. If $V_0=0$ then $V$ has no inverse series, and $U/V$ exists as a series for some but not all $U$.

Node: 4.7-(3) · Lean: `PowerSeries.coeff_inv`, from Mathlib

Interchange $U$ and $W$ in eq. (2) and solve for $W_n$. The unknown $W_n$ meets only the factor $V_0$, so the system is triangular and the recurrence yields $W_0,W_1,\ldots$ in order. It is online: $W_n$ needs $U_n$, $V_0,\ldots,V_n$ and the earlier $W_k$. The Mathlib lemma covers the case $U=1$ over a field.

Take $U$ and $V$ as in the example of eq. (2), so $V_0=2$. The table shows each step; the sum column is $\sum_{k<n}W_kV_{n-k}$.

| $n$ | $U_n$ | $\sum_{k<n}W_kV_{n-k}$ | $W_n=(U_n-\text{sum})/2$ |
|---|---|---|---|
| $0$ | $3$ | $0$ | $3/2$ |
| $1$ | $1$ | $\tfrac32\cdot1=\tfrac32$ | $-1/4$ |
| $2$ | $-2$ | $\tfrac32\cdot3-\tfrac14\cdot1=\tfrac{17}4$ | $-25/8$ |
| $3$ | $4$ | $\tfrac32(-1)-\tfrac14\cdot3-\tfrac{25}8\cdot1=-\tfrac{43}8$ | $75/16$ |
| $4$ | $1$ | $\tfrac32\cdot1-\tfrac14(-1)-\tfrac{25}8\cdot3+\tfrac{75}{16}\cdot1=-\tfrac{47}{16}$ | $63/32$ |

So $U/V=\tfrac32-\tfrac14z-\tfrac{25}8z^2+\tfrac{75}{16}z^3+\tfrac{63}{32}z^4+O(z^5)$. The denominators are powers of $2=V_0$, as the recurrence predicts. To check one entry by hand, multiply back: the coefficient of $z^1$ in $WV$ is $\tfrac32\cdot1-\tfrac14\cdot2=1=U_1$.

*Proof.* The coefficient of $z^n$ in $WV=U$ is $\sum_{k=0}^nW_kV_{n-k}=U_n$ by eq. (2), which reads $W_nV_0=U_n-\sum_{k<n}W_kV_{n-k}$. Since $V_0\ne0$, this has exactly one solution $W_n$ once $W_0,\ldots,W_{n-1}$ are fixed, and induction on $n$ gives one series $W$ and no other. If $V_0=0$, every product $WV$ has constant term $0$, so $WV=1$ has no solution. $\blacksquare$

Powers need one more preparation, because a series that starts with a zero constant term cannot be raised to a general power in the same way.

**Equation (reduction of a power to the case $V_0=1$, TAOCP eqs. 4.7-(4) and (5)).** Let $V_m$ be the first nonzero coefficient of $V$ and $V=V_mz^m\bigl(1+(V_{m+1}/V_m)z+\cdots\bigr)$. Then $V^\alpha=V_m^\alpha z^{m\alpha}\bigl(1+(V_{m+1}/V_m)z+\cdots\bigr)^\alpha$, and this is a power series if and only if $m\alpha$ is a nonnegative integer.

Node: 4.7-(4) · Lean: not yet stated

The first factor $V_m^\alpha z^{m\alpha}$ is a monomial, a series exactly when its exponent is a nonnegative integer. For non-integer $\alpha$ the number $V_m^\alpha$ is a choice (a square root has two values), so the result is determined only up to that choice. Equation (5) of the book is the remaining case, the power of a series that starts with $1$, which is the subject of the next theorem.

Let $V=9z^2+6z^3+2z^4+5z^5+z^6$ and $\alpha=\tfrac12$. Then $m=2$, $m\alpha=1$ and $V_m^{\alpha}=\pm3$; take $+3$. The inner series is $1+\tfrac23z+\tfrac29z^2+\tfrac59z^3+\tfrac19z^4$, and by eq. (9) below its square root is $1+\tfrac13z+\tfrac1{18}z^2+\tfrac7{27}z^3-\tfrac7{216}z^4+O(z^5)$. So $V^{1/2}=3z+z^2+\tfrac16z^3+\tfrac79z^4-\tfrac7{72}z^5+O(z^6)$. Squaring gives $9z^2+6z^3+2z^4+5z^5+O(z^6)$, which agrees with $V$ through $z^5$, as it must.

*Proof.* The factorization is the definition of $V_m$. The monomial factor is a series in $z$ exactly when $m\alpha$ is a nonnegative integer, because the inner series has constant term $1$ and so cannot cancel or lower the power of $z$ in front of it. For non-integer $\alpha$, the power of the product is defined as the product of the powers of the two factors, the monomial and the inner series taken separately; for integer $\alpha$ this is the usual rule $(ab)^\alpha=a^\alpha b^\alpha$. $\blacksquare$

With $V_0=1$ the power can be computed without the binomial theorem, and this is the main tool of the section.

**Theorem C4.4.7.2 (Euler's rule for a power, TAOCP eqs. 4.7-(7) to (9)).** Let $V_0=1$ and $W=V^\alpha$ with $W_0=1$. Then $W'V=\alpha WV'$, and for $n\ge1$
$$W_n=\sum_{k=1}^n\Bigl(\frac{(\alpha+1)k}{n}-1\Bigr)V_kW_{n-k}=\frac{(\alpha+1-n)V_1W_{n-1}+(2\alpha+2-n)V_2W_{n-2}+\cdots+n\alpha V_nW_0}{n}.$$

Node: 4.7-(9) · Lean: not yet stated

Repeated squaring and the binomial series both need many products of whole series. Here $W_n$ costs $n$ products $V_kW_{n-k}$, $n$ multiplications by the small numbers $(\alpha+1)k-n$ and one division by $n$, about $2n$ multiplications in all. The case $\alpha=-1$ is the quotient rule with $U=1$, and Algorithm L below uses the rule with $\alpha=-n$.

Take $V=1+2z+5z^2+z^3$ and $\alpha=\tfrac12$, so the factor is $(\alpha+1)k-n=\tfrac32k-n$. The table lists the terms of each sum.

| $n$ | the terms $((\alpha+1)k-n)V_kW_{n-k}$ for $k=1..n$ | sum | $W_n$ |
|---|---|---|---|
| $1$ | $\tfrac12\cdot2\cdot1=1$ | $1$ | $1$ |
| $2$ | $-\tfrac12\cdot2\cdot1=-1,\ 1\cdot5\cdot1=5$ | $4$ | $2$ |
| $3$ | $-\tfrac32\cdot2\cdot2=-6,\ 0\cdot5\cdot1=0,\ \tfrac32\cdot1\cdot1=\tfrac32$ | $-\tfrac92$ | $-\tfrac32$ |
| $4$ | $-\tfrac52\cdot2\cdot(-\tfrac32)=\tfrac{15}2,\ -1\cdot5\cdot2=-10,\ \tfrac12\cdot1\cdot1=\tfrac12,\ 2\cdot0=0$ | $-2$ | $-\tfrac12$ |

So $\sqrt V=1+z+2z^2-\tfrac32z^3-\tfrac12z^4+O(z^5)$, and its square is $1+2z+5z^2+z^3+0z^4+O(z^5)$, which is $V$. A negative exponent works the same way: with $\alpha=-3$ the rule gives $V^{-3}=1-6z+9z^2+37z^3-186z^4+O(z^5)$, and multiplying by $V^3$ returns $1+O(z^5)$.

*Proof.* The argument differentiates the defining relation and compares coefficients. Take $\alpha$ a positive or negative integer. The series $W=V^\alpha$ has $W_0=1$. The chain rule for the formal derivative gives $W'=\alpha V^{\alpha-1}V'$, and multiplying by $V$ gives $W'V=\alpha WV'$, the relation (7). Now equate the coefficients of $z^{n-1}$ on the two sides. On the left it is $\sum_{k=0}^nkW_kV_{n-k}$ and on the right $\alpha\sum_{k=0}^n(n-k)W_kV_{n-k}$, which is eq. (8). Put $j=n-k$ and separate the term $j=0$ of the left sum, which is $nW_nV_0=nW_n$. Then $nW_n+\sum_{j=1}^n(n-j)V_jW_{n-j}=\alpha\sum_{j=1}^njV_jW_{n-j}$. Move the sum to the right: $nW_n=\sum_{j=1}^n\bigl(\alpha j-(n-j)\bigr)V_jW_{n-j}=\sum_{j=1}^n\bigl((\alpha+1)j-n\bigr)V_jW_{n-j}$. Divide by $n$. The expanded form writes out the terms $k=1$ and $k=n$: the first coefficient is $(\alpha+1)-n$ and the last is $(\alpha+1)n-n=n\alpha$. Because $V_0=1$, the equation for $W_n$ has $W_n$ only on the left, so the recurrence determines $W_1,W_2,\ldots$ from $W_0=1$, and only one series satisfies it. For any other $\alpha$ in $K$, define the power as $W=B(V-1)$, where $B(x)=\sum_{j\ge0}\binom\alpha jx^j$ is the binomial series; the substitution is legitimate because $V-1$ has constant term $0$. The coefficient of $x^j$ in $(1+x)B'(x)$ is $(j+1)\binom\alpha{j+1}+j\binom\alpha j=(\alpha-j)\binom\alpha j+j\binom\alpha j=\alpha\binom\alpha j$, so $(1+x)B'=\alpha B$. Put $x=V-1$ and multiply by $V'$: the chain rule gives $VW'=\alpha WV'$, and $W_0=B(0)=1$. So the binomial power satisfies the same relation, and by the uniqueness just shown the recurrence computes it for every $\alpha$. $\blacksquare$

The next theorem is the reason for the earlier ones: it expresses the reversion of a series through negative powers.

**Theorem C4.4.7.3 (the inversion formula of Lagrange, TAOCP eq. 4.7-(12)).** Let $K$ have characteristic $0$. Let $z=V(t)=t+V_2t^2+V_3t^3+\cdots=t\,P(t)$ with $P(t)=1+V_2t+V_3t^2+\cdots$, and let $t=W(z)=z+W_2z^2+\cdots$ be the series with $V(W(z))=z$. Then for $n\ge1$
$$W_n=\frac1n[t^{n-1}]\,P(t)^{-n}.$$

Node: 4.7-thm-lagrange · Lean: not yet stated

The formula turns a reversion into $N$ coefficient extractions from negative powers of the single series $P$. Exercise 4.7-8 gives the general form with a series $G(t)$ in place of $t$, and Exercise 4.7-16 proves the formula by another route. The proof below uses residues of Laurent series.

The formula is easiest to use when $1/P$ has a simple form. Let $z=t+t^2+t^3$, so $P=1+t+t^2$. Since $1/(1+t+t^2)=(1-t)/(1-t^3)$, $P^{-n}=(1-t)^n(1-t^3)^{-n}$. For $n=4$ the coefficient of $t^3$ in $(1-4t+6t^2-4t^3+t^4)(1+4t^3+\cdots)$ is $-4+4=0$, so $W_4=0$. For $n=5$ the coefficient of $t^4$ in $(1-5t+10t^2-10t^3+5t^4-t^5)(1+5t^3+\cdots)$ is $5-25=-20$, so $W_5=-20/5=-4$. In the same way $W_1,W_2,W_3=1,-1,1$. Composing $z=t+t^2+t^3$ with the series $z-z^2+z^3+0z^4-4z^5$ returns $z+O(z^6)$, so the formula and the direct reversion agree.

*Proof.* The coefficient $W_n$ is a residue in $z$; the substitution $z=V(t)$ turns it into a residue in $t$, and one integration by parts lowers the exponent from $-n-1$ to $-n$. Work in the field of Laurent series $K((t))$ and let $\operatorname{res}f=[t^{-1}]f$. Three facts hold. (a) $\operatorname{res}(f')=0$, because the derivative of $t^k$ is $kt^{k-1}$, and $t^{-1}$ is never of this form. (b) If $f=ct^m(1+\cdots)$ with $c\ne0$, then $\operatorname{res}(f'/f)=m$, because $f'/f=m/t+(\text{a series})$. (c) If $V=tP$ as above and $f=\sum_{k\ge-M}f_kz^k$, then $\operatorname{res}_zf=\operatorname{res}_t\,f(V(t))V'(t)$. To prove (c), take $f=z^k$. For $k\ge0$ both sides are $0$, since $V^kV'$ is a power series. For $k\le-2$, $V^kV'=(V^{k+1})'/(k+1)$ has residue $0$ by (a), and $z^k$ has residue $0$. For $k=-1$, $V'/V$ has residue $1$ by (b) with $m=1$, and $z^{-1}$ has residue $1$. A general $f$ is a limit of finite sums, and only finitely many terms reach $t^{-1}$, so (c) holds. Now $W_n=\operatorname{res}_z\bigl(W(z)z^{-n-1}\bigr)$. By (c) with $z=V(t)$ and $W(V(t))=t$, $W_n=\operatorname{res}_t\bigl(t\,V^{-n-1}V'\bigr)$. Since $(V^{-n})'=-nV^{-n-1}V'$, this is $-\tfrac1n\operatorname{res}_t\bigl(t\,(V^{-n})'\bigr)$. By (a) applied to $(tV^{-n})'=V^{-n}+t(V^{-n})'$, $\operatorname{res}(t(V^{-n})')=-\operatorname{res}(V^{-n})$. So $W_n=\tfrac1n\operatorname{res}_tV^{-n}=\tfrac1n[t^{-1}]t^{-n}P^{-n}=\tfrac1n[t^{n-1}]P^{-n}$. $\blacksquare$

The formula gives each coefficient separately. The matrix method wants all of them from a table, and the lemma below says what the table contains.

**Lemma C4.4.7.4 (the mechanism of the matrix method, TAOCP eq. 4.7-(16)).** Let $t=W_1z+W_2z^2+\cdots$ be a series with $W_1\ne0$ and let $T_{mn}=[z^n]\,t^m$ for $1\le m\le n$. Then $T_{1n}=W_n$, $T_{mm}=W_1^m$, and for $m\ge2$ $T_{mn}=\sum_{j=1}^{n-m+1}T_{1j}\,T_{m-1,n-j}$. If $U(z)=V(t)$ with $V=t+V_2t^2+\cdots$, then $U_n=T_{1n}+V_2T_{2n}+\cdots+V_nT_{nn}$.

Node: 4.7-(16) · Lean: not yet stated

The triangle of the numbers $T_{mn}$ is the table of the powers of $t$ in terms of $z$, and its row $m=1$ holds the unknown coefficients. The relation $U_n=\sum_mV_mT_{mn}$ is the coefficient of $z^n$ in $V(t)$, and Algorithm T solves it for $T_{1n}$ column by column.

Take $t=2z-11z^2+115z^3$. Then $T_{22}=2\cdot2=4$ and $T_{23}=T_{11}T_{12}+T_{12}T_{11}=2(-11)+(-11)2=-44$, and squaring $t$ directly gives the same $-44$ for the coefficient of $z^3$, namely $2\cdot2\cdot(-11)$.

*Proof.* The power $t^m=t\cdot t^{m-1}$ has coefficient of $z^n$ equal to $\sum_jT_{1j}[z^{n-j}]t^{m-1}$ by eq. (2). The factor $t^{m-1}$ has order $m-1$, so the terms with $n-j<m-1$ vanish, which restricts $j\le n-m+1$. The first coefficient of $t^m$ is $W_1^m$ since $t=W_1z+\cdots$. The last statement is the coefficient of $z^n$ in $V(t)=\sum_mV_mt^m$ with $V_1=1$, together with $T_{mn}=0$ for $m>n$. $\blacksquare$

Reversion undoes one application of a series; the natural next question is how to apply a series to itself many times.

**Definition C4.4.7.5 (iterate, TAOCP eq. 4.7-(18)).** For a series $f$ with $f(0)=0$ let $f^{[0]}(x)=x$ and $f^{[n]}(x)=f(f^{[n-1]}(x))$ for $n\ge1$. Then $f^{[m+n]}=f^{[m]}\circ f^{[n]}$ for $m,n\ge0$. If $f=U_1z+\cdots$ with $U_1\ne0$, the series $f$ has a compositional inverse $f^{[-1]}$, found by reversion, and eq. (18) holds for all integers $m,n$.

Node: 4.7-(18) · Lean: not yet stated

In this notation the reversion of a series is its iterate of order $-1$. The Mathlib function for the compositional inverse is defined for a series with invertible linear coefficient. The next two results ask how to compute $f^{[n]}$ for any $n$ with a few compositions.

Let $f(z)=z+z^2$. Then $f^{[2]}(z)=f(z)+f(z)^2=z+2z^2+2z^3+z^4$, and one more composition gives $f^{[3]}(z)=z+3z^2+6z^3+9z^4+10z^5+8z^6+O(z^7)$. The coefficient of $z^2$ is $n$ in $f^{[n]}$ for $n=1,2,3$, and also for $n=4$, where $f^{[4]}=z+4z^2+12z^3+30z^4+64z^5+118z^6+O(z^7)$. This suggests that $f^{[n]}=z+nz^2+\cdots$ in general, which follows from $f=z+z^2+\cdots$ by induction on the order of composition.

**Theorem C4.4.7.6 (the closed form of an iterate, TAOCP eqs. 4.7-(19) and (20)).** Let $V=z+V_2z^2+\cdots$ and $W=V^{[-1]}$. For a nonzero constant $u$ let $U(z)=W(u\,V(z))$. Then $U^{[n]}(z)=W(u^nV(z))$ for every integer $n$.

Node: 4.7-(20) · Lean: not yet stated

The series $U$ is conjugate to the map $x\mapsto ux$ by $V$: in the coordinate $V$, iterating $U$ is multiplying by $u$. So the cost is one composition for any $n$, negative $n$ included, and $\sqrt u$ in place of $u$ defines a half iterate $U^{[1/2]}$, with two choices $\pm\sqrt u$.

Take $U=4z+z^2$, so $u=4$ and $V=z-\tfrac1{12}z^2+\tfrac1{90}z^3-\tfrac1{560}z^4+\tfrac1{3150}z^5-\cdots$ (see eq. (21) below), and $W=V^{[-1]}=z+\tfrac1{12}z^2+\tfrac1{360}z^3+\tfrac1{20160}z^4+\cdots$. The iterate $U^{[2]}=W(16V)$ equals $16z+20z^2+8z^3+z^4$ through $z^7$, and this is exactly $U(U(z))=4(4z+z^2)+(4z+z^2)^2$. The iterate $U^{[3]}=W(64V)=64z+336z^2+672z^3+660z^4+352z^5+104z^6+16z^7+O(z^8)$ agrees with $U(U(U(z)))$ through $z^7$. For the half iterate take $\sqrt u=2$: $U^{[1/2]}=W(2V)=2z+\tfrac16z^2-\tfrac1{90}z^3+\tfrac1{720}z^4-\tfrac7{32400}z^5+\cdots$, and composing it with itself gives $4z+z^2+O(z^8)$. The half iterate has fractional coefficients although $U$ has integer ones, so an iterate of fractional order can leave the integers even when $U$ does not.

*Proof.* The proof is an induction that uses only $V(W(x))=x$. For $n=1$ the claim is the definition. If $U^{[n]}=W(u^nV)$, then $U^{[n+1]}=U(U^{[n]})=W\bigl(uV(W(u^nV))\bigr)=W(u^{n+1}V)$. For $n=0$, $W(V)=z$. For a negative $n$, the series $W(u^{-1}V)$ is a right inverse of $U$, since $U(W(u^{-1}V))=W(uV(W(u^{-1}V)))=W(V)=z$. A right inverse of a series with nonzero linear coefficient is also its two-sided inverse and is unique, so $U^{[-1]}=W(u^{-1}V)$, and the induction continues in the negative direction. $\blacksquare$

The theorem assumed that $V$ is known. The next one says when it exists and how to find it.

**Theorem C4.4.7.7 (the function of Schröder, TAOCP eq. 4.7-(21)).** Let $U=U_1z+U_2z^2+\cdots$ with $U_1\ne0$. The equation $V(U(z))=U_1V(z)$ has a unique solution $V=z+V_2z^2+\cdots$ if $U_1$ is not a root of unity. The coefficients are found one at a time from $(U_1^k-U_1)V_k=-(\text{terms with }V_2,\ldots,V_{k-1})$. If $U_1^{k-1}=1$ for some $k\ge2$, the equation for $V_k$ may have no solution.

Node: 4.7-(21) · Lean: not yet stated

With the series $V$, the Schröder function of $U$, eq. (20) gives all the iterates. The method of the proof is slow, one composition per coefficient, and the doubling method of Brent and Traub below finds $V$ much faster.

For $U=4z+z^2$ the equation for $V_2$ is $U_1^2V_2+U_2=U_1V_2$, that is $16V_2+1=4V_2$, so $V_2=-\tfrac1{12}$. The next is $64V_3+2\cdot4\cdot1\cdot V_2+0=4V_3$, that is $60V_3=-8V_2=\tfrac23$, so $V_3=\tfrac1{90}$. The same way gives $V_4=-\tfrac1{560}$, $V_5=\tfrac1{3150}$, $V_6=-\tfrac1{16632}$ and $V_7=\tfrac1{84084}$, and the series satisfies $V(U(z))=4V(z)$ through $z^7$.

*Proof.* In $V(U(z))=\sum_jV_jU(z)^j$ the coefficient of $z^k$ gets the term $V_kU_1^k$ from $j=k$. Terms with $j<k$ contribute combinations of $V_2,\ldots,V_{k-1}$ and the $U_i$, and for $j>k$ the power $U^j$ has order $j>k$ and contributes nothing. The right side has coefficient $U_1V_k$. So $(U_1^k-U_1)V_k=-\bigl(\text{terms in }V_j,\ j<k\bigr)$. For $k\ge2$ the factor $U_1^k-U_1=U_1(U_1^{k-1}-1)$ is nonzero when $U_1\ne0$ and $U_1$ is not a root of unity, and then $V_k$ is determined. For $k=1$ the equation reads $U_1V_1=U_1V_1$, so $V_1=1$ is a free normalization. $\blacksquare$

The proof breaks exactly when $U_1$ is a root of unity, and the simplest such case, $U_1=1$, needs another equation.

**Equation (the series $V$ for $U_1=1$, TAOCP eqs. 4.7-(27) and (28)).** Let $U=z+U_kz^k+U_{k+1}z^{k+1}+\cdots$ with $k\ge2$ and $U_k\ne0$. Over a field of characteristic $0$ there is a unique series $V=z^k+V_{k+1}z^{k+1}+\cdots$ with $V(U(z))=U'(z)V(z)$ (eq. (27)), every iterate of $U$ satisfies the same equation with the same $V$, and for every integer $n$ the iterate $U^{[n]}$ is the unique series $P=z+nU_kz^k+\cdots$ with $V(P(z))=P'(z)V(z)$ (eq. (28)).

Node: 4.7-(27) · Lean: not yet stated

Here the Schröder function does not exist, because $U_1=1$ is a root of unity, and the pair of equations (27) and (28) takes its place. The series $V$ acts as a vector field: it generates the flow $n\mapsto U^{[n]}$. Exercise 4.7-14 asks for the details of the method.

Let $U=z+z^2+2z^3$, so $k=2$ and $U_2=1$. Solving (27) coefficient by coefficient gives $V=z^2+z^3-\tfrac72z^4+\tfrac{11}3z^5+\tfrac{43}6z^6-\tfrac{523}{15}z^7+\cdots$; the unknown $V_j$ first affects the coefficient of $z^{j+1}$, where it appears as $(j-2)V_j$, so each coefficient is found from the one before. Substituting shows $V(U)-U'V=0$ through $z^8$. For $n=2$ the series $P=z+2z^2+\cdots$ with $V(P)=P'V$ is $P=z+2z^2+6z^3+11z^4+22z^5+30z^6+36z^7+O(z^8)$, and for $n=3$ it is $P=z+3z^2+12z^3+39z^4+128z^5+380z^6+1072z^7+O(z^8)$. These agree through $z^7$ with $U(U(z))$ and $U(U(U(z)))$ computed by composition.

*Proof.* The expression $V(U)-U'V$ is linear in each newest unknown, so (27) and (28) are triangular systems, as the equation of Schröder was; only the diagonal factor changes. Write $U=z+\varepsilon$ with $\varepsilon=U_kz^k+\cdots$. Taylor's formula for formal series gives $V(U)-U'V=\varepsilon V'-\varepsilon'V+\sum_{r\ge2}V^{(r)}\varepsilon^r/r!$. A term $V_jz^j$ of $V$, with $j\ge k$, contributes $U_kV_j(j-k)z^{j+k-1}$ plus terms of higher order to $\varepsilon V'-\varepsilon'V$, and only terms of order at least $j+2k-2>j+k-1$ to the sum over $r\ge2$. So no coefficient below $z^{2k-1}$ receives anything, and the coefficient of $z^{j+k-1}$ is $(j-k)U_kV_j$ plus terms in $V_k,\ldots,V_{j-1}$. For $j=k$ the factor is $0$, which leaves $V_k=1$ as a normalization; for $j>k$ it is not $0$, so $V_{k+1},V_{k+2},\ldots$ are determined one at a time, and this proves (27). Next, let $U$ and $\hat U$ satisfy $V(U)=U'V$ and $V(\hat U)=\hat U'V$. Then $V(U(\hat U))=U'(\hat U)V(\hat U)=U'(\hat U)\hat U'V=(U\circ\hat U)'V$ by the chain rule, so the solutions are closed under composition. They are also closed under inversion: put $z=U^{[-1]}(x)$ in $V(U(z))=U'(z)V(z)$ and use $(U^{[-1]})'(x)=1/U'(U^{[-1]}(x))$, which comes from differentiating $U(U^{[-1]}(x))=x$, to get $V(U^{[-1]})=(U^{[-1]})'V$. Hence $U^{[n]}$ satisfies the equation for every integer $n$, and $U^{[n]}=z+nU_kz^k+\cdots$ by induction on $n$, because composing $z+az^k+\cdots$ with $z+bz^k+\cdots$ gives $z+(a+b)z^k+\cdots$. For the uniqueness in (28), let $P=z+\delta$ with $\delta=P_kz^k+\cdots$ and exchange the roles of the two series: $V(P)-P'V=\delta V'-\delta'V+\sum_{r\ge2}V^{(r)}\delta^r/r!$, and a term $P_iz^i$ of $\delta$ enters first at $z^{i+k-1}$, with the factor $(k-i)P_i$. For $i>k$ the factor is not $0$, so $P_{k+1},P_{k+2},\ldots$ are determined by $P_k$, and two solutions with $P_k=nU_k$ coincide. $\blacksquare$

Two more cases reduce to the ones already treated.

**Equations (the cases $U_1=0$ and $U_0\ne0$, TAOCP eqs. 4.7-(29) and (30)).** If $U=U_kz^k+U_{k+1}z^{k+1}+\cdots$ with $k\ge2$, $U_k\ne0$, and $V$ solves $V(U(z))=U_kV(z)^k$, then $U^{[n]}(z)=V^{[-1]}\bigl(U_k^{(k^n-1)/(k-1)}V(z)^{k^n}\bigr)$. If $U(z)=U_0+U_1z+\cdots$ has a fixed point $\alpha$ with $U(\alpha)=\alpha$, put $\hat U(z)=U(\alpha+z)-\alpha$. Then $U^{[n]}(z)=\hat U^{[n]}(z-\alpha)+\alpha$.

Node: 4.7-(29) · Lean: not yet stated

The first formula is the Schröder conjugation for the map $x\mapsto U_kx^k$, where the multiplier becomes a power; since $U$ has no inverse, it concerns $n\ge0$, and $V=V_1z+\cdots$ with $V_1\ne0$ so that $V^{[-1]}$ exists. The second moves a fixed point to $0$ by a translation, which makes sense for a series that converges near $\alpha$, a polynomial for instance. One example of each shows how they are used, and both are proved by the induction of Theorem C4.4.7.6 once more.

Let $U=2z^2$. Then $k=2$, $U_k=2$ and $V(z)=z$ solves $V(U)=2V^2$, so the formula gives $U^{[n]}=2^{2^n-1}z^{2^n}$. For $n=2$ this is $8z^4=2(2z^2)^2$, and for $n=3$ it is $128z^8=2(8z^4)^2$, both correct by direct composition. For the translation, let $U=2z-z^2$. It has the fixed point $\alpha=1$, and $\hat U=U(1+z)-1=-z^2$, whose iterates are $-z^{2^n}$ for $n\ge1$. So $U^{[n]}=1-(z-1)^{2^n}$. For $n=2$ this is $U(U(z))=4z-6z^2+4z^3-z^4=1-(z-1)^4$, and for $n=3$ the coefficients $8,-28,56,-70,56,-28,8,-1$ of $z,\ldots,z^8$ in $1-(z-1)^8$ agree with the triple composition.

*Proof.* Let $c_n=U_k^{(k^n-1)/(k-1)}$, so $c_0=1$ and $c_{n+1}=U_kc_n^k$, because $1+k(k^n-1)/(k-1)=(k^{n+1}-1)/(k-1)$. If $V(U^{[n]})=c_nV^{k^n}$, which holds for $n=0$, then $V(U^{[n+1]})=V(U(U^{[n]}))=U_kV(U^{[n]})^k=U_kc_n^kV^{k^{n+1}}=c_{n+1}V^{k^{n+1}}$; applying $V^{[-1]}$ gives eq. (29). For eq. (30), the definition of $\hat U$ reads $U(\alpha+w)=\alpha+\hat U(w)$. If $U^{[n]}(\alpha+w)=\alpha+\hat U^{[n]}(w)$, then $U^{[n+1]}(\alpha+w)=U(\alpha+\hat U^{[n]}(w))=\alpha+\hat U^{[n+1]}(w)$, and $w=z-\alpha$ gives the formula. $\blacksquare$

The last item of the section concerns series that are not given by a formula at all but by an equation.

**Equation (algebraic equations, TAOCP eq. 4.7-(31)).** A series $W$ may satisfy $A_n(z)W^n+\cdots+A_1(z)W+A_0(z)=0$ with polynomials $A_j$. The book names the methods of Kung and Traub and of the Chudnovskys for the efficient computation of the coefficients of such a $W$.

Node: 4.7-(31) · Lean: not yet stated

The fast methods are in the cited papers. For a small case the plainest method already works: rewrite the equation as a fixed point and iterate. The equation $W^2-W+z=0$ has exactly one series solution $S$ with $S_0=0$, because the coefficient of $z^n$ reads $S_n=[n=1]+[z^n]S^2$ and $[z^n]S^2$ involves only $S_1,\ldots,S_{n-1}$; so $S$ is the fixed point of $W\leftarrow z+W^2$. If $W$ agrees with $S$ through $z^p$, then $W^2-S^2=(W-S)(W+S)$ has order at least $p+2$, since $W+S$ has no constant term; hence each pass fixes one more coefficient, and seven passes from $W=0$ give $W=z+z^2+2z^3+5z^4+14z^5+42z^6+132z^7+O(z^8)$. These are the Catalan numbers, and the formula of Lagrange says why: $z=S-S^2$ is a reversion with $P(t)=1-t$, so $S_n=\frac1n[t^{n-1}](1-t)^{-n}=\frac1n\binom{2n-2}{n-1}$. The solution is the series of $\tfrac12(1-\sqrt{1-4z})$, the root of the quadratic that vanishes at $z=0$.

### Algorithms and programs

All algorithms below work on lists of coefficients over a field, in exact rational arithmetic, with indices starting at $0$. A line `read V[n]` means that the coefficient arrives at that moment, so the algorithm is online. The first two turn the rules of eqs. (2) and (3) into code.

**Algorithm C4.4.7.8 (the product of two series, TAOCP eq. 4.7-(2) as a program, added by C4 as pseudocode).** Input: $U_0..U_{N-1}$ and $V_0..V_{N-1}$. Output: $W_0..W_{N-1}$ with $W=UV+O(z^N)$.

Node: 4.7-alg-product · Lean: not yet stated

The algorithm evaluates the convolution of eq. (2) once for each $n$.

```text
for n from 0 to N-1:
    s <- 0
    for k from 0 to n:
        s <- s + U[k] * V[n-k]
    W[n] <- s
```

Take $N=4$, $U=2-z+3z^2$ and $V=1+4z-2z^3$. The table lists the products of each pass.

| $n$ | the products $U_kV_{n-k}$ for $k=0..n$ | $W_n$ |
|---|---|---|
| $0$ | $2\cdot1$ | $2$ |
| $1$ | $2\cdot4,\ (-1)\cdot1$ | $7$ |
| $2$ | $2\cdot0,\ (-1)\cdot4,\ 3\cdot1$ | $-1$ |
| $3$ | $2(-2),\ (-1)\cdot0,\ 3\cdot4,\ 0\cdot1$ | $8$ |

So $UV=2+7z-z^2+8z^3+O(z^4)$.

The invariant is that before the pass for $n$, the list $W[0..n-1]$ holds the coefficients of $UV$ of index below $n$. The inner loop adds exactly the terms of eq. (2), so the pass writes the correct $W_n$, and all loops are finite.

The pass for $n$ does $n+1$ multiplications and $n$ additions, so the total is $\sum_{n=0}^{N-1}(n+1)=N(N+1)/2$ multiplications. For $N=4$ that is $10$, the $1+2+3+4$ products of the table. The method is quadratic in $N$; the fast products of Section 4.3.3 apply to series with the same truncation.

**Algorithm C4.4.7.9 (the quotient of two series, TAOCP eq. 4.7-(3) as a program, added by C4 as pseudocode).** Input: $U_0..U_{N-1}$ and $V_0..V_{N-1}$ with $V_0\ne0$. Output: $W_0..W_{N-1}$ with $WV=U+O(z^N)$.

Node: 4.7-alg-quotient · Lean: not yet stated

The algorithm solves eq. (2) for the newest coefficient of $W$ and multiplies by the stored reciprocal of $V_0$.

```text
r <- 1 / V[0]
for n from 0 to N-1:
    s <- U[n]
    for k from 0 to n-1:
        s <- s - W[k] * V[n-k]
    W[n] <- s * r
```

Take $N=4$, $U=1+2z^2-z^3$ and $V=4+z-2z^2+3z^3$, so $V_0=4$ and $r=\tfrac14$.

| $n$ | $U_n$ | $\sum_{k<n}W_kV_{n-k}$ | $W_n$ |
|---|---|---|---|
| $0$ | $1$ | $0$ | $\tfrac14$ |
| $1$ | $0$ | $\tfrac14\cdot1=\tfrac14$ | $-\tfrac1{16}$ |
| $2$ | $2$ | $\tfrac14(-2)-\tfrac1{16}\cdot1=-\tfrac9{16}$ | $\tfrac{41}{64}$ |
| $3$ | $-1$ | $\tfrac14\cdot3-\tfrac1{16}(-2)+\tfrac{41}{64}\cdot1=\tfrac{97}{64}$ | $-\tfrac{161}{256}$ |

Multiplying $W$ by $V$ returns $1+0z+2z^2-z^3$, which is $U$ through $z^3$, and this check is one the reader can do by eq. (2).

The invariant is that before the pass for $n$, $W[0..n-1]$ satisfies $\sum_{k=0}^{m}W_kV_{m-k}=U_m$ for every $m<n$. The pass for $n$ sets $W_n$ so that the equation for $m=n$ holds, which is the proof of eq. (3), and the algorithm stops after $N$ passes.

The pass for $n$ has $n$ multiplications for the sum and one multiplication by $r$. The total is $N(N-1)/2$ multiplications for the sums, $N$ multiplications by $r$ and one reciprocal; for $N=4$ that is $6+4$ multiplications and one reciprocal. If $U$ and $V$ are integer lists, the denominators are powers of $V_0$, so $V_0^{n+1}W_n$ is an integer, and Exercise 4.7-2 asks for a recurrence that stays in the integers.

**Algorithm C4.4.7.10 (a power of a series by Euler's rule, TAOCP eq. 4.7-(9) as a program, added by C4 as pseudocode).** Input: $V_0=1$, $V_1..V_{N-1}$ and an exponent $\alpha$ in the field. Output: $W_0..W_{N-1}$ with $W=V^\alpha+O(z^N)$.

Node: 4.7-alg-power · Lean: not yet stated

The relation $W'V=\alpha WV'$ is linear and triangular in the unknown coefficients, so each coefficient is a weighted sum of products of known ones.

```text
W[0] <- 1
for n from 1 to N-1:
    s <- 0
    for k from 1 to n:
        s <- s + ((alpha + 1) * k - n) * V[k] * W[n-k]
    W[n] <- s / n
```

Take $V=1-z+3z^2+2z^4$ and $\alpha=-2$, so $(\alpha+1)k-n=-k-n$ and the run computes $V^{-2}$.

| $n$ | the terms $(-k-n)V_kW_{n-k}$, $k=1..n$ | sum | $W_n$ |
|---|---|---|---|
| $1$ | $-2\cdot(-1)\cdot1=2$ | $2$ | $2$ |
| $2$ | $-3(-1)\cdot2=6,\ -4\cdot3\cdot1=-12$ | $-6$ | $-3$ |
| $3$ | $-4(-1)(-3)=-12,\ -5\cdot3\cdot2=-30,\ -6\cdot0=0$ | $-42$ | $-14$ |
| $4$ | $-5(-1)(-14)=-70,\ -6\cdot3(-3)=54,\ -7\cdot0\cdot2=0,\ -8\cdot2\cdot1=-16$ | $-32$ | $-8$ |

So $V^{-2}=1+2z-3z^2-14z^3-8z^4+O(z^5)$. The same list comes from the quotient rule applied to $1/V$ and then squared, which gives an independent check.

The invariant is that before the pass for $n$, $W[0..n-1]$ agrees with $V^\alpha$ through $z^{n-1}$. The pass is the recurrence of Theorem C4.4.7.2, so $W_n$ is correct, and for $\alpha=-1$ it is the quotient rule.

The pass for $n$ has $n$ products $V_kW_{n-k}$, $n$ multiplications by the scalar $(\alpha+1)k-n$ and one division by $n$, about $2n$ multiplications. The total is $N(N-1)$ multiplications for $N$ coefficients, which is $20$ for $N=5$, the same as the $2+4+6+8$ of the run.

**Algorithm C4.4.7.11 (the exponential and the logarithm of a series, added by C4).** Input for the exponential: $V_0=0$ and $V_1..V_{N-1}$. Output: $W_0..W_{N-1}$ with $W=e^V+O(z^N)$. Input for the logarithm: $V_0=1$ and $V_1..V_{N-1}$. Output: $L_0..L_{N-1}$ with $L=\ln V+O(z^N)$.

Node: 4.7-alg-exp-log · Lean: not yet stated

Both series are fixed by a differential equation, as the power was. By the chain rule $W=e^V$ satisfies $W'=V'W$ with $W_0=1$, and $L=\ln V$, the composition of $\ln(1+x)$ with $V-1$, satisfies $VL'=V'$ with $L_0=0$. Compare the coefficients of $z^{n-1}$. For the exponential, the left side gives $nW_n$ and the right side $\sum_{k=1}^nkV_kW_{n-k}$, so $nW_n=\sum_{k=1}^nkV_kW_{n-k}$. For the logarithm, $\sum_{k=1}^nkL_kV_{n-k}=nV_n$; the term $k=n$ is $nL_n$ because $V_0=1$, and moving the others to the right gives $L_n=V_n-\frac1n\sum_{k=1}^{n-1}kL_kV_{n-k}$. Each recurrence finds the newest coefficient from earlier ones, like eq. (7), so each determines its series, and the two recurrences are the steps below.

```text
# exponential, V[0] = 0
W[0] <- 1
for n from 1 to N-1:
    s <- 0
    for k from 1 to n:
        s <- s + k * V[k] * W[n-k]
    W[n] <- s / n

# logarithm, V[0] = 1
L[0] <- 0
for n from 1 to N-1:
    s <- 0
    for k from 1 to n-1:
        s <- s + k * L[k] * V[n-k]
    L[n] <- V[n] - s / n
```

For the exponential of $V=2z-z^2+3z^3$ with $N=5$: $W_1=1\cdot2\cdot1=2$. $W_2=\tfrac12(1\cdot2\cdot2+2(-1)\cdot1)=1$. $W_3=\tfrac13(1\cdot2\cdot1+2(-1)\cdot2+3\cdot3\cdot1)=\tfrac73$. $W_4=\tfrac14(1\cdot2\cdot\tfrac73+2(-1)\cdot1+3\cdot3\cdot2+4\cdot0)=\tfrac{31}6$. So $e^V=1+2z+z^2+\tfrac73z^3+\tfrac{31}6z^4+O(z^5)$. As a check, $V^5$ and higher powers start at $z^5$, so the partial sum $1+V+V^2/2+V^3/6+V^4/24$ must give the same series, and its degree-four terms are $\tfrac{13}2-2+\tfrac23=\tfrac{31}6$, from $V^2=4z^2-4z^3+13z^4+\cdots$, $V^3=8z^3-12z^4+\cdots$ and $V^4=16z^4+\cdots$. For the logarithm of $V=1+z+3z^2-z^3+2z^4$: $L_1=1$. $L_2=3-\tfrac12(1\cdot1\cdot1)=\tfrac52$. $L_3=-1-\tfrac13(1\cdot1\cdot3+2\cdot\tfrac52\cdot1)=-\tfrac{11}3$. $L_4=2-\tfrac14(1\cdot1\cdot(-1)+2\cdot\tfrac52\cdot3+3(-\tfrac{11}3)\cdot1)=\tfrac54$. So $\ln V=z+\tfrac52z^2-\tfrac{11}3z^3+\tfrac54z^4+O(z^5)$, and the exponential of this series is $1+z+3z^2-z^3+2z^4+O(z^5)$, which is $V$.

The invariant is that before the pass for $n$, the lists agree with the true series through $z^{n-1}$. The derivation above shows that each pass computes the coefficient of index $n$ from earlier ones, so the invariant holds after the pass, and the loops are finite.

The pass for $n$ has $n$ products and one scaling by $k$ in each term, and one division by $n$. The exponential costs $N(N-1)$ multiplications and $N-1$ divisions, the same as a power. The logarithm has one term fewer in each sum, so it costs $(N-1)(N-2)$ multiplications and $N-1$ divisions.

The same triangular structure serves for reversion. The next algorithm uses the formula of Lagrange together with Euler's rule.

**Algorithm C4.4.7.12 (Lagrangian reversion, TAOCP Algorithm 4.7L).** Input: the coefficients $V_2,V_3,\ldots$ of $z=t+V_2t^2+V_3t^3+\cdots$, one at a time. Output: the coefficients $W_2,W_3,\ldots$ of $t=z+W_2z^2+\cdots$, one at a time. Here $P(t)=1+V_2t+V_3t^2+\cdots$ and $W_n=\frac1n[t^{n-1}]P^{-n}$.

Node: Algorithm 4.7L · Lean: not yet stated

The list $U_0..U_{n-1}$ always holds the first $n$ coefficients of $P^{-n}$. Going from $n-1$ to $n$ divides the list by $P$, which fixes the old $n-1$ coefficients, and the new top coefficient comes from Euler's rule with $\alpha=-n$.

```text
U[0] <- 1
for n from 2 to N:
    read V[n]
    for k from 1 to n-2:              # divide the old list by P, in this order
        for j from 1 to k:
            U[k] <- U[k] - U[k-j] * V[j+1]
    s <- 0
    for j from 2 to n:                # the new coefficient U[n-1]
        s <- s - j * U[n-j] * V[j]
    U[n-1] <- s
    output U[n-1] / n                 # this is W[n]
```

Let $z=t+2t^2-t^3+3t^4+0t^5$ and $N=5$. The first coefficient is $W_1=1$.

| $n$ | $V_n$ | the list $U_0,\ldots,U_{n-1}$ after the pass | $W_n=U_{n-1}/n$ |
|---|---|---|---|
| $2$ | $2$ | $1,-4$ | $-2$ |
| $3$ | $-1$ | $1,-6,27$ | $9$ |
| $4$ | $3$ | $1,-8,44,-212$ | $-53$ |
| $5$ | $0$ | $1,-10,65,-355,1735$ | $347$ |

The pass for $n=4$ in detail: $U_1\leftarrow-6-1\cdot2=-8$. $U_2\leftarrow27-(-8)\cdot2-1\cdot(-1)=44$. Then $U_3\leftarrow-2\cdot44\cdot2-3(-8)(-1)-4\cdot1\cdot3=-176-24-12=-212$. So $W_4=-212/4=-53$. The pass for $n=5$: $U_1\leftarrow-8-2=-10$. $U_2\leftarrow44+20+1=65$. $U_3\leftarrow-212-65\cdot2-(-10)(-1)-1\cdot3=-355$. $U_4\leftarrow-2(-355)\cdot2-3\cdot65(-1)-4(-10)\cdot3-5\cdot1\cdot0=1420+195+120=1735$. So $W_5=347$ and the result is $t=z-2z^2+9z^3-53z^4+347z^5+O(z^6)$. Substituting this $t$ into $z=t+2t^2-t^3+3t^4$ returns $z+O(z^6)$, and the entry $1735=[t^4]P^{-5}$ with $1735/5=347$ is the formula of Lagrange for $n=5$.

The invariant is that at the start of the pass for $n$ (before the input), $U[0..n-2]$ holds the coefficients of $P^{-(n-1)}$ below $t^{n-1}$, and at the end $U[0..n-1]$ holds the coefficients of $P^{-n}$ below $t^n$. The proof has two parts. First, $P^{-n}=P^{-(n-1)}/P$, and the double loop is the quotient rule (3) with $V_0=1$ and the coefficients $P_j=V_{j+1}$, applied in place from $k=1$ upward so that $U_{k-j}$ is already new when it is read. It needs $V_2..V_{k+1}$ for $k\le n-2$, that is the inputs up to $V_{n-1}$, and it fixes $U_0..U_{n-2}$. Second, the top coefficient: Euler's rule with $\alpha=-n$ at the index $n-1$ has the factor $\frac{(\alpha+1)k}{n-1}-1=-(k+1)$, so $U_{n-1}=-\sum_{k=1}^{n-1}(k+1)P_kU_{n-1-k}=-\sum_{j=2}^njV_jU_{n-j}$ with $j=k+1$, which is the second loop. It uses $V_n$, which has just arrived, and the new $U_0..U_{n-2}$. Then $W_n=U_{n-1}/n$ by the theorem of Lagrange, and the loop ends after $N-1$ passes.

The pass for $n$ has $\sum_{k=1}^{n-2}k=\tfrac{(n-2)(n-1)}2$ products in the division and $n-1$ in the last sum, that is $\tfrac{n(n-1)}2$ in all, and one division by $n$. The total over $n=2..N$ is $\sum_{n=2}^N\binom n2=\binom{N+1}3=\tfrac{(N-1)N(N+1)}6$ products and $N-1$ divisions. For $N=5$ the total is $20$, the $1+3+6+10$ products of the run. For $N=10$ it is $165$ and for $N=40$ it is $10660$, against $N^3/6=166.7$ and $10666.7$, so $N^3/6$ is the leading term. The storage is the list $U$ of length $N$. Exercise 4.7-8 extends the algorithm to the general series $G(t)$.

Lagrange's method needs no table, but it recomputes the division by $P$ at every step. The matrix method keeps a table instead.

**Algorithm C4.4.7.13 (the matrix method of Thacher, TAOCP Algorithm 4.7T).** Input: $U_n$ and $V_n$ for $n=1,2,\ldots$ of the equation $U_1z+U_2z^2+\cdots=t+V_2t^2+\cdots$, with $V_1=1$, one pair at a time. Output: $W_1,W_2,\ldots$ with $t=W_1z+W_2z^2+\cdots$.

Node: Algorithm 4.7T · Lean: not yet stated

The algorithm keeps the triangle $T_{mn}=[z^n]t^m$ of Lemma C4.4.7.4. When the pair $(U_n,V_n)$ arrives, it fills column $n$ from the earlier columns and the finished row $1$; the row-1 entry $T_{1n}$ starts as $U_n$ and loses the terms $V_mT_{mn}$ for $m\ge2$.

```text
T[1][1] <- U[1]
output T[1][1]
for n from 2 to N:
    read U[n], V[n]
    T[1][n] <- U[n]
    for m from 2 to n:
        s <- 0
        for j from 1 to n-m+1:
            s <- s + T[1][j] * T[m-1][n-j]
        T[m][n] <- s
        T[1][n] <- T[1][n] - V[m] * s
    output T[1][n]
```

Take $U=2z+z^2-z^3+4z^4$ and $V=t+3t^2+2t^3-t^4$, $N=4$. The triangle, with columns $n$ and rows $m$, is the following.

| $m\backslash n$ | $1$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|
| $1$ | $2$ | $-11$ | $115$ | $-1459$ |
| $2$ | | $4$ | $-44$ | $581$ |
| $3$ | | | $8$ | $-132$ |
| $4$ | | | | $16$ |

Column $2$: $T_{22}=T_{11}T_{11}=4$, then $T_{12}=U_2-V_2T_{22}=1-12=-11$. Column $3$: $T_{23}=T_{11}T_{12}+T_{12}T_{11}=-44$. $T_{33}=T_{11}T_{22}=8$. $T_{13}=-1-3(-44)-2\cdot8=115$. Column $4$: $T_{24}=T_{11}T_{13}+T_{12}T_{12}+T_{13}T_{11}=230+121+230=581$. $T_{34}=T_{11}T_{23}+T_{12}T_{22}=-88-44=-132$. $T_{44}=T_{11}T_{33}=16$. $T_{14}=4-3\cdot581-2(-132)-(-1)\cdot16=-1459$. So $t=2z-11z^2+115z^3-1459z^4+O(z^5)$. Substituting this $t$ into $V$ returns $2z+z^2-z^3+4z^4+O(z^5)$, which is $U$.

The invariant is that after the pass for $n$, $T_{mk}=[z^k]t^m$ for $1\le m\le k\le n$, and $T_{1k}=W_k$. For $m\ge2$ Lemma C4.4.7.4 gives $T_{mn}=\sum_{j=1}^{n-m+1}T_{1j}T_{m-1,n-j}$. The sum reads only $T_{1j}$ with $j\le n-m+1\le n-1$, which is final, and $T_{m-1,n-j}$ from earlier columns, so each entry that the pass needs is final when it is read. The relation $U_n=\sum_{m=1}^nV_mT_{mn}$ with $V_1=1$ gives $T_{1n}=U_n-\sum_{m\ge2}V_mT_{mn}$, which the pass computes by subtracting as it goes. The loops are finite.

The pair $(m,n)$ costs $n-m+1$ products for $T_{mn}$ and one product $V_mT_{mn}$, that is $n-m+2$. The total for $N$ is $\sum_{n=2}^N\sum_{m=2}^n(n-m+2)=\tfrac{N(N+1)(N+2)}6-N$. For $N=4$ this is $16$; by columns, column $2$ has $2$, column $3$ has $3+2=5$ and column $4$ has $4+3+2=9$. For $N=8$ it is $112$ and for $N=32$ it is $5952$, against $N^3/6=85.3$ and $5461.3$. The storage is the triangle, $N(N+1)/2$ numbers, against $N$ for Algorithm L. Exercise 4.7-9 asks for the triangle of another input.

Both methods spend about $N^3/6$ multiplications. The third method looks for a lower exponent by a different route.

**Algorithm C4.4.7.14 (reversion by Newton's method, TAOCP Algorithm 4.7N).** Input: a bound $K\ge1$, and $U_n$ and $V_n$ for $1\le n<2K$ in batches for $2^k\le n<2^{k+1}$, with $V_1=1$. Output: $W_n$ in batches of the same ranges, up to $W_{2N-1}$, where $N$ is the largest power of $2$ with $N\le K$.

Node: Algorithm 4.7N · Lean: not yet stated

Suppose $X$ is a polynomial in $z$ with $X=t+O(z^N)$, where $V(t)=U(z)$. One step of Newton's method for the equation $V(x)-U(z)=0$ gives $X+\bigl(U-V(X)\bigr)/V'(X)$, which is correct to $z^{2N}$. Because $U-V(X)$ is divisible by $z^N$, only $N$ coefficients of it and of $V'(X)$ are needed.

```text
W[1] <- U[1]
N <- 1
while 2*N <= K:
    N <- 2*N
    X <- W[1] z + ... + W[N-1] z^(N-1)
    A <- (U[1] z + ... + U[2N-1] z^(2N-1)) - V(X)      # modulo z^(2N); coefficients below z^N are 0
    R <- the coefficients of A from z^N to z^(2N-1)      # R[0..N-1]
    Q <- V'(X) modulo z^N                                # Q[0..N-1], Q[0] = 1
    (W[N], ..., W[2N-1]) <- R / Q                        # series quotient modulo z^N
```

The input is that of the run of Algorithm T, with $K=4$: $U=2z+z^2-z^3+4z^4$ (with $U_n=0$ for $n\ge5$) and $V=t+3t^2+2t^3-t^4$. Start with $W_1=2$. The step with $N=2$ has $X=2z$. Then $V(X)=2z+12z^2+16z^3-16z^4$, so $A=(1-12)z^2+(-1-16)z^3+\cdots$ and $R=(-11,-17)$. Also $V'(X)=1+6X+\cdots=1+12z+O(z^2)$, so $Q=(1,12)$. The quotient $(-11-17z)/(1+12z)=-11+115z+O(z^2)$ gives $W_2=-11$ and $W_3=115$. The step with $N=4$ has $X=2z-11z^2+115z^3$, and the same computation gives $R=(-1459,3026,-69,-313558)$ and $Q=(1,12,-42,394)$. As a hand check of $Q$, it comes from $1+6X+6X^2-4X^3$, where $6X^2=24z^2-264z^3+\cdots$ and $-4X^3=-32z^3+\cdots$ give $Q_2=-66+24=-42$ and $Q_3=690-264-32=394$. The quotient is $W_4..W_7=-1459,20534,-307755,4816776$, and the first four of these are the entries that Algorithm T produced on the same input.

The invariant is that before the step for the new $N$, $X=t+O(z^N)$, where $t=W_1z+W_2z^2+\cdots$ is the exact solution. Put $\varepsilon=X-t$, which has order at least $N$. Then $V(X)-U=V(X)-V(t)=\varepsilon V'(t)+O(\varepsilon^2)$ and $O(\varepsilon^2)=O(z^{2N})$. Also $V'(X)=V'(t)+O(z^N)$, and $V'(t)$ has constant term $1$, so it is invertible. So $\dfrac{U-V(X)}{V'(X)}=-\dfrac{\varepsilon V'(t)+O(z^{2N})}{V'(t)+O(z^N)}=-\varepsilon+O(z^{2N})$, using $(1+O(z^N))^{-1}=1+O(z^N)$ and $\varepsilon\cdot O(z^N)=O(z^{2N})$. So $X+(U-V(X))/V'(X)=t+O(z^{2N})$. Since $U-V(X)=z^N(R+O(z^N))$, the correction modulo $z^{2N}$ is $z^N\cdot R/Q$ computed modulo $z^N$. The loop stops because $N$ doubles.

The cost of a doubling step is that of the composition $V(X)$ modulo $z^{2N}$, of $V'(X)$ modulo $z^N$, and of one series quotient. A direct composition by Horner's rule multiplies $2N-1$ times two series of length $2N$, and each multiplication has at most $N(2N+1)$ coefficient products. So the first composition costs at most $B(N)=(2N-1)N(2N+1)$ products, and $B(1),B(2),B(4),B(8)=3,30,252,2040$. The sum of $B$ over the steps $N,N/2,\ldots$ is at most $\tfrac87B(N)$, because $B(N/2)\le B(N)/8$. This is cubic in $N$, so with ordinary composition Algorithm N is slower than Algorithms L and T. The book cites a composition in $O((N\log N)^{3/2})$ operations of Brent and Kung and a fast division in Exercise 4.7-6, and these bring the cost of the doubling below the cubic; they are not reproduced here.

The cost of doubling is a recurrence, and the next result solves it in general.

**Analysis C4.4.7.15 (the recurrence of the doubling, TAOCP eq. 4.7-(17)).** If $T(N)$ is the time of Algorithm N up to $N=2^K$, then $T(2N)=T(N)+(\text{time of the step})+O(N)$.

Node: 4.7-(17) · Lean: not yet stated

The total time is the time of the last step plus the time of all earlier ones. If the step costs $c(2N)^3$, then $T(N)=\sum_jc(N/2^j)^3\le\tfrac87cN^3$, the same geometric sum as above. If the step costs $O(N\log N)^{3/2}$, the sum has the same order, which is the book's claim for fast composition.

Let the step for size $2N$ cost $(2N)^3$ and let $T(1)=1$. Then $T(2)=1+8=9$, $T(4)=9+64=73$ and $T(8)=73+512=585$. The quotient $T(8)/8^3\approx1.143$ is already near $8/7$, and the last step, $512$ of the $585$, is nearly all of the work.

The same doubling idea applies to Schröder's equation, with two recursive calls instead of one.

**Algorithm C4.4.7.16 (Schröder's equation by doubling, TAOCP eqs. 4.7-(22) to (25), the method of Brent and Traub).** Input: a series $U$ with $U(0)=0$, series $W$ and $S$ and a power $n$ of $2$. Output: the polynomial $V=V_0+\cdots+V_{n-1}z^{n-1}$ with $V(U(z))=W(z)V(z)+S(z)+O(z^n)$.

Node: 4.7-alg-brent-traub · Lean: not yet stated

Solve the problem for $n/2$, measure the error $-z^{n/2}R$ of the half solution, and solve a problem of the same form for the second half of the coefficients. The coefficients of the new problem are $\hat W=W(z/U)^{n/2}$ and $\hat S=R(z/U)^{n/2}$, and the two halves together give $V$. For the function of Schröder take $W=U_1$ and $S=0$.

```text
solve(n, W, S):                       # U is fixed, U[0] = 0
    if n = 1:
        if S[0] = 0 and W[0] = 1: return [1]
        return [ S[0] / (1 - W[0]) ]
    h <- n / 2
    V <- solve(h, W, S)
    D <- V(U) - W*V - S  modulo z^n   # D has no terms below z^h
    R <- -(D / z^h)  modulo z^h       # so that D = -z^h R + O(z^n)
    G <- (z/U)^h  modulo z^h          # z/U is the series 1/(U/z)
    V2 <- solve(h, W*G mod z^h, R*G mod z^h)
    return V followed by V2           # V + z^h V2
```

Take $U=4z+z^2$, $W=4$, $S=0$. For $n=2$: $\text{solve}(1,4,0)$ returns $[0]$, since $S_0=0$ and $W_0\ne1$ give $V_0=0/(1-4)=0$. Then $D=0$, $R=0$ and $G=1/4$, so the new problem is $\hat W=4\cdot\tfrac14=1$, $\hat S=0$ and $\text{solve}(1,1,0)=[1]$. So $V=[0,1]$. For $n=4$ (the call for $h=2$ gives $[0,1]$): $D=V(U)-4V=U-4z=z^2$, so $R=-1$. With $G=(z/U)^2=\tfrac1{(4+z)^2}=\tfrac1{16}-\tfrac z{32}+\cdots$ the new problem is $\hat W=\tfrac14-\tfrac z8$ and $\hat S=-\tfrac1{16}+\tfrac z{32}$. Its first coefficient is $\hat V_0=\hat S_0/(1-\hat W_0)=-\tfrac1{16}\big/\tfrac34=-\tfrac1{12}$, and the next one is $\tfrac1{90}$. So $V=z-\tfrac1{12}z^2+\tfrac1{90}z^3+O(z^4)$. For $n=8$ the recursion gives $z-\tfrac1{12}z^2+\tfrac1{90}z^3-\tfrac1{560}z^4+\tfrac1{3150}z^5-\tfrac1{16632}z^6+\tfrac1{84084}z^7$, which is the series that the triangular method of eq. (21) produces for the same $U$.

The invariant is that the call $\text{solve}(n,W,S)$ returns $V$ with $V(U)=WV+S+O(z^n)$. For $n=1$, the equation at $z^0$ reads $V_0=W_0V_0+S_0$ (since $U(0)=0$), which gives $V_0=S_0/(1-W_0)$ when $W_0\ne1$. If $W_0=1$ and $S_0=0$, every $V_0$ works and the algorithm picks $1$. If $W_0=1$ and $S_0\ne0$ there is no solution and the algorithm fails, which is the breakdown for a root of unity. For $n>1$ let $V$ be the result for $h=n/2$ and $D=V(U)-WV-S=-z^hR+O(z^n)$. Put $V^*=V+z^h\hat V$. Modulo $z^n$, $V^*(U)=V(U)+U^h\hat V(U)$, because $z^h$ becomes $U^h$ and $\hat V(U)$ is needed only modulo $z^h$. The goal $V^*(U)=WV^*+S$ becomes $-z^hR+U^h\hat V(U)=Wz^h\hat V$. Divide by $z^h$ and by $(U/z)^h$, which is invertible: $\hat V(U)=W(z/U)^h\hat V+R(z/U)^h$, that is $\hat V(U)=\hat W\hat V+\hat S$ modulo $z^h$. This is the call that the algorithm makes. The depth of recursion is $\log_2n$.

The calls double at every level, and the work at the top level is dominated by the composition $V(U)$. Analysis C4.4.7.17 turns this into a bound.

**Analysis C4.4.7.17 (the recurrence of the Brent and Traub method, TAOCP eq. 4.7-(26)).** The time $T(n)$ of the doubling method satisfies $T(2n)=2T(n)+C(n)$, where $C(n)$ is the time to compute $R$, $\hat W$ and $\hat S$.

Node: 4.7-(26) · Lean: not yet stated

There are two calls on half the size, plus the work at the top level. If $C$ is cubic the top level dominates, because the two calls on half the size cost a quarter of it. For $n=2^k$ the recurrence unfolds to $T(n)=nT(1)+\sum_{j=1}^{k}2^{j-1}C(n/2^j)$. With $C(n)=cn^3$ the term $j$ is $\tfrac12\cdot4^{-j}cn^3$, and the sum is at most $\tfrac12\cdot\tfrac13cn^3$, so $T(n)\approx\tfrac16cn^3$. If $C(n)=c(2n)^3$, the cubic in the length $2n$ of the composition that dominates $C(n)$, every term is $8$ times larger and $T(n)\approx\tfrac43cn^3$. In both cases $T(n)=O(C(n))$.

Let $C(n)=n^3$ and $T(1)=1$. Then $T(2)=2+1=3$, $T(4)=6+8=14$ and $T(8)=28+64=92$, and in general $T(n)=(n^3+5n)/6$ for $n=2^k$, so $T(64)/64^3\approx0.1669$ is near $\tfrac16$. With $C(n)=(2n)^3$ the values are $T(2)=10$, $T(4)=84$ and $T(8)=680$, and in general $T(n)=(4n^3-n)/3$, with $T(64)/64^3\approx1.3333$.

*Proof.* The closed forms follow by induction on $k$. For the first form, $T(1)=(1+5)/6=1$, and if $T(n)=(n^3+5n)/6$ then $T(2n)=2T(n)+n^3=\tfrac{2n^3+10n+6n^3}6=\tfrac{(2n)^3+5(2n)}6$. For the second form, $T(1)=(4-1)/3=1$, and if $T(n)=(4n^3-n)/3$ then $T(2n)=2T(n)+(2n)^3=\tfrac{8n^3-2n+24n^3}3=\tfrac{4(2n)^3-2n}3$. $\blacksquare$

A single series, reverted by all three methods, shows how the counts compare.

**Example C4.4.7.18 (the reversion of a small series by hand, added by C4).** Revert $z=t+3t^2+2t^3-t^4$ to seven terms by the three methods of the section.

Node: 4.7-ex-reversion-run · Lean: not yet stated

All three methods give $t=z-3z^2+16z^3-104z^4+750z^5-5768z^6+46348z^7+O(z^8)$. For the formula of Lagrange, $P=1+3t+2t^2-t^3$ and $W_5=\tfrac15[t^4]P^{-5}$. The coefficients of $P^{-5}$ are $1,-15,125,-760,3750$, so $W_5=3750/5=750$. Algorithm L with $N=7$ does $\binom83=56$ products. Algorithm T with $N=7$ does $\tfrac{7\cdot8\cdot9}6-7=77$ products and keeps $28$ table entries. Algorithm N takes two doubling rounds, $N=2$ and $N=4$, that give $W_2,W_3$ and then $W_4..W_7$. Composing $t$ with $V$ confirms the series. The counts of L and T are of the same size, T needs a triangle of storage, and N has no advantage at this size.

### The exercises

Exercises 1 to 5 are short questions on the basic rules: division when the constant term is zero, an integer recurrence for the quotient, the cases $\alpha=0$ and $\alpha=1$ of Euler's rule, the exponential and the logarithm, and the double reversion. Exercise 4 asks for the derivation that comes with Algorithm C4.4.7.11 and is worth trying before reading it, and Exercise 9 is a small run of the matrix method that tests the reader's hand computation against Algorithm T. Exercises 6 to 8 are the natural next step: Newton's method for the reciprocal, the reversion of $z=t-t^m$ by the formula of Lagrange, and the extension of the Lagrangian algorithm to a composed series. Exercise 16 is a second proof of the formula of Lagrange and the best test of the proof by residues. Exercise 10 reverts a series that starts at a power of the variable, and Exercises 11 to 13 treat composition of series, the link between polynomial and series division, and Padé approximation by the Euclidean algorithm. Exercises 14 and 15 fill in the doubling method for iterates and ask when its function has a simple form. Exercises 17 to 23 lead further: the power matrix, the poweroids, their convolution law and the induced functions, up to the work of Jabotinsky. Exercise 24 takes the logarithm of the power matrix of a series whose leading coefficient is not a root of unity, and uses it for fractional iterates and for the series that commute with the given one. Exercise 25 shows that two series $z+U_kz^k+\cdots$ and $z+V_lz^l+\cdots$ that commute under composition have $k=l$, and that the second is an iterate $U^{[\alpha]}$ of the first. Exercise 26 composes two series with coefficients $0$ and $1$ modulo $2$ in $O(N^{1+\epsilon})$ steps, Exercise 27 asks for a recurrence like eq. (9) for the product $V(z)V(qz)\cdots V(q^{m-1}z)$, and Exercise 28 asks for the rules of powers, exponentials and logarithms of Dirichlet series.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.7-1 | 10 | M | K1 | not yet stated | X2, Exercise 4.7-1 |
| 4.7-2 | 20 |  | K5 | not yet stated | X2, Exercise 4.7-2 |
| 4.7-3 | 15 | M | K2 | not yet stated | X2, Exercise 4.7-3 |
| 4.7-4 | 23 | ▶ HM | K1 | not yet stated | X2, Exercise 4.7-4 |
| 4.7-5 | 00 | M | K1 | not yet stated | X2, Exercise 4.7-5 |
| 4.7-6 | 21 | ▶ M | K5 | not yet stated | X2, Exercise 4.7-6 |
| 4.7-7 | 23 | M | K3 | not yet stated | X2, Exercise 4.7-7 |
| 4.7-8 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.7-8 |
| 4.7-9 | 11 |  | K3 | not yet stated | X2, Exercise 4.7-9 |
| 4.7-10 | 20 | M | K5 | not yet stated | X2, Exercise 4.7-10 |
| 4.7-11 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 4.7-11 |
| 4.7-12 | 20 | M | K1 | not yet stated | X2, Exercise 4.7-12 |
| 4.7-13 | 27 | M | K5 | not yet stated | X2, Exercise 4.7-13 |
| 4.7-14 | 30 | ▶ HM | K5 | not yet stated | X2, Exercise 4.7-14 |
| 4.7-15 | 20 | HM | K3 | not yet stated | X2, Exercise 4.7-15 |
| 4.7-16 | 21 | HM | K1 | not yet stated | X2, Exercise 4.7-16 |
| 4.7-17 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 4.7-17 |
| 4.7-18 | 22 | HM | K1 | not yet stated | X2, Exercise 4.7-18 |
| 4.7-19 | 25 | M | K1 | not yet stated | X2, Exercise 4.7-19 |
| 4.7-20 | 20 | HM | K1 | not yet stated | X2, Exercise 4.7-20 |
| 4.7-21 | 27 | ▶ HM | K1 | not yet stated | X2, Exercise 4.7-21 |
| 4.7-22 | 27 | ▶ HM | K1 | not yet stated | X2, Exercise 4.7-22 |
| 4.7-23 | 35 | HM | K1 | not yet stated | X2, Exercise 4.7-23 |
| 4.7-24 | 25 | HM | K1 | not yet stated | X2, Exercise 4.7-24 |
| 4.7-25 | 24 | M | K1 | not yet stated | X2, Exercise 4.7-25 |
| 4.7-26 | 22 | M | K5 | not yet stated | X2, Exercise 4.7-26 |
| 4.7-27 | 22 | M | K3 | not yet stated | X2, Exercise 4.7-27 |
| 4.7-28 | 26 | ▶ HM | K3 | not yet stated | X2, Exercise 4.7-28 |

### Lean

The project's Lean library has no files for Chapter 4, so the results above, apart from the rules (2) and (3), are not stated in Lean. What exists is the foundation in Mathlib: the ring of formal power series over a field, with the coefficient of a product (the convolution of eq. (2)), the inverse of a series with nonzero constant term, truncation, the derivative as a derivation with its rule for inverses and for substitution, the substitution of one series into another, and the exponential series with its addition law. Mathlib also has the compositional inverse of a series with zero constant term and invertible linear coefficient, together with proofs that composing with it on either side gives back $z$. That inverse is defined by solving for one coefficient at a time, so it carries no closed formula; the formula of Lagrange, Euler's rule, the Newton step on series and the function of Schröder would each need a new proof in Lean. A reader who wants to formalize the section can start with the truncated product and quotient of Algorithms C4.4.7.8 and C4.4.7.9, which are finite sums over lists and need nothing beyond the coefficient rule.

### Notes and history

The book credits Euler (1748) with the rule for powers, Lagrange (1768) with the inversion formula and Thacher (1966) with the matrix method of reversion. It credits Brent and Kung (1978) with the fast composition and the fast reversion, Bramhall and Chapple (1961) with the cost of the reversion, Schröder (1871) with his functional equation, and Brent and Traub (1980) with the doubling for iterates. The function of eq. (27) was considered by Kuczma (1968) and, before him, by Jabotinsky. For algebraic equations the book names Kung and Traub (1978) and Chudnovsky and Chudnovsky (1986, 1987).
