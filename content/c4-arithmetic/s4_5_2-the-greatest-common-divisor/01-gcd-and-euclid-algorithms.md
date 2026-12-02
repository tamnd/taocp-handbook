---
title: The gcd, Euclid's algorithm and its relatives
follows: "4.5.2"
nodes: [4.5.2-def-gcd, 4.5.2-(6), 4.5.2-thm-bezout, 4.5.2-(13), 4.5.2-(14), Theorem 4.5.2D, 4.5.2-thm-unique-cofactors, Algorithm 4.5.2E, Algorithm 4.5.2A, Program 4.5.2A, Algorithm 4.5.2B, Program 4.5.2B, 4.5.2-thm-binary-cost, Algorithm 4.5.2C, Algorithm 4.5.2X, 4.5.2-alg-linear-system, Algorithm 4.5.2L, 4.5.2-ex-hand-run]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.5.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The gcd, Euclid's algorithm and its relatives

### Overview

The gcd of two integers is defined by size, as the largest common divisor, yet the useful facts about it are of two other kinds: how it combines with the lcm through the exponents of the primes, and how it is computed without factoring anything. Section 4.5.2 proves the first kind and gives, for the second, Euclid's original subtractive method, the modern method with remainders, the binary method of Stein, a method for many numbers, the extended method with coefficients, the solution of linear equations in integers and Lehmer's method for numbers of many words. A long analysis at the end explains why the binary method makes about $0.7$ subtractions for each bit of its inputs. The proofs use the factorization of integers into primes (Section 1.2.4) and the sum of reciprocal squares (Section 1.2.7), and the programs are for MIX with a few binary instructions added. The section prepares Section 4.5.3, which counts the division steps, and Section 4.5.4, whose factoring methods all need the gcd.

### The ideas

A gcd is the largest common divisor, and it is also the smallest positive combination $ux+vy$ of the two numbers. The first description is the definition and the second is a theorem; it explains why an algorithm that carries coefficients along can solve $ux+vy=\gcd(u,v)$ at a small extra cost.

Computation rests on one observation: the pair $(u,v)$ and the pair $(v,u-qv)$ have the same common divisors, for every integer $q$. Euclid's method takes $q=\lfloor u/v\rfloor$, which makes the new number $u-qv$ smaller than $v$, so the numbers fall while the gcd stays, and when the second number is zero the first is the answer.

On a binary computer division by two is a shift, and three facts about parity give a method without division. If both numbers are even, the gcd has a factor $2$. If one is even and the other odd, the factor $2$ of the even number is not in the gcd. If both are odd, their difference is even. So subtraction, shifts and a parity test suffice; the method makes more steps than Euclid's, but each step is cheaper.

Two random integers are relatively prime with probability $6/\pi^2\approx0.6079$. This is why the method for $n$ numbers does well: a running gcd that reaches $1$ makes all later steps unnecessary.

The last idea concerns numbers too long for one word. A long division is costly, but the quotients of Euclid's method are almost always small, and the leading digits of $u$ and $v$ usually decide them. Lehmer's method runs Euclid's algorithm on the leading digits, records the combination that this run applies, and applies it once to the full numbers.

### Definitions, results and proofs

Every later statement uses the gcd, the lcm and the relation of being relatively prime, so they come first, with the conventions for zero.

**Definition C4.4.5.2.1 (the gcd and the lcm, TAOCP eqs. 4.5.2-(1) to (4)).** For integers $u$ and $v$ that are not both zero, $\gcd(u,v)$ is the largest integer that divides both. Put $\gcd(0,0)=0$. For $u,v\ne0$, $\operatorname{lcm}(u,v)$ is the smallest positive integer that both $u$ and $v$ divide, and $\operatorname{lcm}(u,0)=\operatorname{lcm}(0,v)=0$. The numbers are relatively prime, written $u\perp v$, if $\gcd(u,v)=1$. Then $\gcd(u,v)=\gcd(v,u)$, $\gcd(u,v)=\gcd(-u,v)$ and $\gcd(u,0)=|u|$.

Node: 4.5.2-def-gcd · Lean: not yet stated

The gcd exists because $1$ divides both numbers and, if $u\ne0$, no divisor of $u$ is larger than $|u|$. Two zeros need a rule of their own, because every integer divides $0$; the value $\gcd(0,0)=0$ keeps the law $\gcd(u,0)=|u|$ true for $u=0$. The three laws follow from the facts that the divisors of $u$ are the divisors of $-u$ and that every integer divides $0$. The lcm is the common denominator of two fractions: to add $u/u'$ and $v/v'$ the way it is done at school one uses $\operatorname{lcm}(u',v')$.

Take $u=3150=2\cdot3^2\cdot5^2\cdot7$ and $v=2520=2^3\cdot3^2\cdot5\cdot7$. The common divisors are the divisors of $630$, so $\gcd(3150,2520)=630$, and the lcm is $12600=2^3\cdot3^2\cdot5^2\cdot7$. Also $\gcd(-3150,2520)=630$ and $\gcd(3150,0)=3150$.

*Proof of the laws.* The set of common divisors of $u$ and $v$ does not depend on the order of the two numbers, which gives the first law. A number divides $u$ if and only if it divides $-u$, which gives the second. If $u\ne0$ the common divisors of $u$ and $0$ are the divisors of $u$, and the largest has size $|u|$, which gives the third. $\blacksquare$

Factorization gives a second description of the gcd and the lcm, one in which all the identities between them become identities between small integers.

**Theorem C4.4.5.2.2 (the gcd and the lcm by the exponents of the primes, TAOCP eqs. 4.5.2-(6) to (12)).** Let $u$, $v$, $w$ be positive integers and write $u=\prod_p p^{u_p}$, $v=\prod_p p^{v_p}$ in primes. Then $$\gcd(u,v)=\prod_p p^{\min(u_p,v_p)},\qquad \operatorname{lcm}(u,v)=\prod_p p^{\max(u_p,v_p)}.$$ For $w\ge0$ and $u,v\ge0$ these identities hold: $\gcd(u,v)\,w=\gcd(uw,vw)$ and $\operatorname{lcm}(u,v)\,w=\operatorname{lcm}(uw,vw)$; $u\cdot v=\gcd(u,v)\cdot\operatorname{lcm}(u,v)$; $\gcd(\operatorname{lcm}(u,v),\operatorname{lcm}(u,w))=\operatorname{lcm}(u,\gcd(v,w))$; and $\operatorname{lcm}(\gcd(u,v),\gcd(u,w))=\gcd(u,\operatorname{lcm}(v,w))$.

Node: 4.5.2-(6) · Lean: not yet stated

The formulas turn a question about divisors into a question about the exponents, which are ordinary integers with their order. The identity $uv=\gcd\cdot\operatorname{lcm}$ shows that the lcm costs one gcd, one division and one multiplication. The last two identities are the distributive laws of the lattice of divisors. Euclid's method never uses the factorization, and that is its point: factoring is the hard part (Section 4.5.4).

Take $u=12$, $v=18$, $w=30$. The exponent vectors for the primes $(2,3,5)$ are $(2,1,0)$, $(1,2,0)$ and $(1,1,1)$. Then $\operatorname{lcm}(u,v)=36$ and $\operatorname{lcm}(u,w)=60$, with $\gcd(36,60)=12$; on the other side $\gcd(v,w)=6$ and $\operatorname{lcm}(12,6)=12$. For the fourth identity, $\gcd(u,v)=6$ and $\gcd(u,w)=6$ with $\operatorname{lcm}(6,6)=6$, while $\operatorname{lcm}(v,w)=90$ and $\gcd(12,90)=6$. The product law gives $12\cdot18=216=6\cdot36$.

*Proof.* The idea is to work one prime at a time. A positive integer $d$ divides $u$ if and only if $d_p\le u_p$ for every prime $p$, because the factorization is unique. So $d$ is a common divisor of $u$ and $v$ if and only if $d_p\le\min(u_p,v_p)$ for all $p$; the number $\prod_pp^{\min(u_p,v_p)}$ is a common divisor and it is the largest, which proves the formula for the gcd. In the same way $d$ is a common multiple if and only if $d_p\ge\max(u_p,v_p)$ for all $p$, and the smallest one is $\prod_pp^{\max(u_p,v_p)}$. Now each identity becomes an identity between exponents. Put $a=u_p$, $b=v_p$, $c=w_p$. First, $\min(a+c,b+c)=\min(a,b)+c$, and the same for $\max$, which gives the first pair. Second, $\min(a,b)+\max(a,b)=a+b$, since the two numbers are $a,b$ in some order, which gives $uv=\gcd\cdot\operatorname{lcm}$. Third, $\min(\max(a,b),\max(a,c))=\max(a,\min(b,c))$. To see it, let $b\le c$ without loss of generality. Then $\max(a,b)\le\max(a,c)$, so the left side is $\max(a,b)$, and the right side is $\max(a,b)$ too, because $\min(b,c)=b$. The fourth identity is the same argument with $\min$ and $\max$ exchanged. If $w=0$ or if one of $u,v$ is zero, the identities follow at once from the definition: for example $\gcd(0,v)\,w=vw=\gcd(0,vw)$, and $0\cdot v=\gcd(0,v)\cdot\operatorname{lcm}(0,v)=v\cdot0$. $\blacksquare$

The next theorem is the one that makes the extended algorithm possible: the gcd is a combination of the two numbers.

**Theorem C4.4.5.2.3 (the gcd is the smallest positive combination, TAOCP Section 4.5.2, Eq. (15)).** Let $u$ and $v$ be integers that are not both zero. The set $S=\{ux+vy:x,y\in\mathbb Z\}$ contains a smallest positive element, and this element is $\gcd(u,v)$. Every common divisor of $u$ and $v$ divides $\gcd(u,v)$.

Node: 4.5.2-thm-bezout · Lean: `Nat.gcd_eq_gcd_ab`, `Int.gcd_eq_gcd_ab`, from Mathlib

This is Bézout's theorem. It says that the equation $ux+vy=d$ has an integer solution if and only if $\gcd(u,v)$ divides $d$. The proof uses no algorithm; the extended algorithm below finds the $x$ and $y$.

For $u=2310$ and $v=1001$ the gcd is $77$, and $-3\cdot2310+7\cdot1001=-6930+7007=77$. Every member of $S$ is a multiple of $77$, so $77$ is the smallest positive one. The equation $2310x+1001y=40$ has no solution because $77\nmid40$, while $2310x+1001y=154$ has the solution $(-6,14)$.

*Proof.* The key is division with remainder inside the set $S$. The set contains $u^2+v^2>0$, so it has a smallest positive element $g=ux_0+vy_0$. Divide $u$ by $g$: $u=qg+r$ with $0\le r<g$. Then $r=u-q(ux_0+vy_0)$ is in $S$ and is smaller than $g$, so $r=0$ and $g\mid u$. In the same way $g\mid v$, so $g$ is a common divisor. A common divisor $d$ of $u$ and $v$ divides $ux_0+vy_0=g$, hence $|d|\le g$, and $g$ is the largest common divisor. Every common divisor divides $g$, which is the second claim. $\blacksquare$

Euclid's algorithm needs only one more fact, and it is a small one.

**Lemma C4.4.5.2.4 (subtracting a multiple, TAOCP Eq. 4.5.2-(13)).** For all integers $u$, $v$ and $q$, $\gcd(u,v)=\gcd(v,u-qv)$.

Node: 4.5.2-(13) · Lean: `Nat.gcd_rec`, from the core library of Lean

This lemma is the whole reason why Euclid's algorithm is correct: any multiple of $v$ may be taken away from $u$, and the best choice is the one that leaves the smallest remainder.

With $u=5922$, $v=3374$ and $q=1$ the gcd is $\gcd(5922,3374)=\gcd(3374,2548)$. With $q=2$ the pair is $(3374,5922-6748)=(3374,-826)$, whose gcd is $\gcd(3374,826)$. Both equal $14$, and the second pair is smaller.

*Proof.* A common divisor of $u$ and $v$ divides $v$ and $u-qv$. Conversely, a common divisor of $v$ and $u-qv$ divides $(u-qv)+qv=u$ and $v$. So the two pairs have the same common divisors, and the same largest one. $\blacksquare$

A gcd of more than two numbers reduces to gcds of two.

**Lemma C4.4.5.2.5 (the gcd of $n$ numbers, TAOCP Eq. 4.5.2-(14)).** For $n\ge2$ and integers $u_1,\dots,u_n$, $\gcd(u_1,\dots,u_n)=\gcd(u_1,\gcd(u_2,\dots,u_n))$. Here $\gcd(u_1,\dots,u_n)$ is the largest integer that divides all of them, and $0$ if all are zero. If one of the numbers is $\pm1$, the gcd is $1$.

Node: 4.5.2-(14) · Lean: not yet stated

The lemma reduces the gcd of $n$ numbers to $n-1$ gcds of two numbers. The case of $\pm1$ is the reason for the early stop in the algorithm for $n$ numbers below.

For $\gcd(84,36,60,132)$: $\gcd(60,132)=12$, then $\gcd(36,12)=12$, then $\gcd(84,12)=12$. Another order gives the same value: $\gcd(36,12,84)=\gcd(36,\gcd(12,84))=\gcd(36,12)=12$.

*Proof.* The statement carries more than the identity: the common divisors of $u_1,\dots,u_n$ are exactly the divisors of $\gcd(u_1,\dots,u_n)$, and the induction needs that. For $n=2$ it is the last part of Theorem C4.4.5.2.3, and for $u_1=u_2=0$ it holds because every integer divides $0$. For $n>2$, an integer $d$ divides $u_1,\dots,u_n$ if and only if it divides $u_1$ and every one of $u_2,\dots,u_n$. By the induction hypothesis the second condition says that $d$ divides $g'=\gcd(u_2,\dots,u_n)$. So the common divisors of $u_1,\dots,u_n$ are the common divisors of $u_1$ and $g'$, which are the divisors of $\gcd(u_1,g')$ by the case $n=2$. The largest of them is $\gcd(u_1,g')$, which is the identity. If some $u_j=\pm1$, every common divisor divides $1$, so the gcd is $1$. $\blacksquare$

Before any algorithm, one fact about numbers explains why it pays to stop a gcd computation early: two random integers are usually relatively prime.

**Theorem C4.4.5.2.6 (Dirichlet: the chance that two integers are coprime, TAOCP Theorem 4.5.2D).** Let $q_n$ be the number of ordered pairs $(u,v)$ with $1\le u,v\le n$ and $u\perp v$. Then $q_n/n^2\to6/\pi^2\approx0.6079271$ as $n\to\infty$. More exactly $q_n=\sum_{k\ge1}\mu(k)\lfloor n/k\rfloor^2$, where $\mu$ is the function of Möbius ($\mu(1)=1$, $\mu(k)=(-1)^r$ if $k$ is the product of $r$ distinct primes, and $\mu(k)=0$ if a square of a prime divides $k$).

Node: Theorem 4.5.2D · Lean: not yet stated

The theorem makes "random integers" precise as the pairs in a large square. The proof below is Exercise 4.5.2-10, in the form of inclusion and exclusion with the Möbius function. A heuristic gives the number at once, without proof: suppose a probability $p$ that $u\perp v$ exists. Then $\gcd(u,v)=d$ if and only if $d\mid u$, $d\mid v$ and $u/d\perp v/d$, which has probability $\frac1d\cdot\frac1d\cdot p$. The probabilities for all $d$ add to $1$, so $p\sum_{d\ge1}d^{-2}=1$, and $p=6/\pi^2$ because $\sum d^{-2}=\pi^2/6$ (Section 1.2.7). The same argument says that the probability of $\gcd(u,v)=d$ is $6/(\pi^2d^2)$.

For $n=10$ the formula gives $q_{10}=100-25-9-4+1-1+1=63$. The terms are $\mu(k)\lfloor10/k\rfloor^2$ for $k=1,2,3,5,6,7,10$, and $k=4,8,9$ contribute nothing because $\mu=0$ there. A direct count of the pairs with $u\perp v$ also gives $63$, so $q_{10}/100=0.63$. For larger $n$ the ratio settles down quickly.

| $n$ | $q_n$ | $q_n/n^2$ |
|---|---|---|
| $10$ | $63$ | $0.6300$ |
| $100$ | $6087$ | $0.6087$ |
| $1000$ | $608383$ | $0.6084$ |
| $3000$ | $5472375$ | $0.6080$ |

The limit is $0.6079$ to four digits, and by $n=3000$ the ratio is within $0.00012$ of it, well inside the error bound $2(1+\ln n)/n$ of the proof below.

*Proof.* The idea is to detect $\gcd=1$ by the sum $\sum_{d\mid g}\mu(d)$ and to exchange the order of summation.

Step 1: for $g\ge1$, $\sum_{d\mid g}\mu(d)=1$ if $g=1$ and $0$ if $g>1$. Let $g$ have $r$ distinct prime factors. Only squarefree divisors $d$ count, and they correspond to the subsets of the $r$ primes, with $\mu(d)=(-1)^{|{\rm subset}|}$. So the sum is $\sum_{j=0}^r(-1)^j\binom rj=(1-1)^r$, which is $1$ for $r=0$ and $0$ otherwise.

Step 2: $q_n=\sum_{u,v\le n}\sum_{d\mid\gcd(u,v)}\mu(d)=\sum_{d\ge1}\mu(d)\,\#\{(u,v):d\mid u,\,d\mid v\}=\sum_d\mu(d)\lfloor n/d\rfloor^2$, where the terms with $d>n$ are zero.

Step 3: for $d\le n$, with $x=n/d$, $0\le x^2-\lfloor x\rfloor^2=(x-\lfloor x\rfloor)(x+\lfloor x\rfloor)<2x$. So $\bigl|q_n-n^2\sum_{d\le n}\mu(d)d^{-2}\bigr|\le\sum_{d\le n}2n/d\le2n(1+\ln n)$. Divide by $n^2$ and the error goes to $0$. The tail $\sum_{d>n}|\mu(d)|d^{-2}<1/n$ also goes to $0$. Hence $q_n/n^2\to M=\sum_{d\ge1}\mu(d)d^{-2}$, a convergent series.

Step 4: both series $\sum\mu(d)d^{-2}$ and $\sum m^{-2}$ converge absolutely, so their product is $\sum_{d,m}\mu(d)(dm)^{-2}=\sum_{N\ge1}N^{-2}\sum_{d\mid N}\mu(d)=1$ by Step 1, since only $N=1$ remains. So $M\cdot\pi^2/6=1$, and $M=6/\pi^2$. $\blacksquare$

The extended algorithm below returns one pair $(x,y)$ with $ux+vy=\gcd(u,v)$. The next theorem says how large the coefficients are and how to reach every other solution.

**Theorem C4.4.5.2.7 (the cofactors of the extended algorithm, TAOCP Section 4.5.2, with Exercise 4.5.2-15).** Let $u,v>0$, let $g=\gcd(u,v)$, and let Algorithm C4.4.5.2.11 below end after $T$ division steps with the vectors $(u_1,u_2,u_3)$ and $(v_1,v_2,v_3)$. Then:

- $uu_1+vu_2=u_3=g$, and $v_3=0$.
- $(v_1,v_2)=(-1)^{T+1}(v/g,\,-u/g)$.
- $|u_1|\le v/g$ and $|u_2|\le u/g$.
- Every integer solution of $ux+vy=g$ has the form $x=u_1+k\,v/g$, $y=u_2-k\,u/g$ with $k\in\mathbb Z$.

Node: 4.5.2-thm-unique-cofactors · Lean: `TAOCP.S4_5_2.extGcd_bezout`, `TAOCP.S4_5_2.extLoop_last`

The coefficients do not grow: in absolute value they stay below the inputs, so the algorithm needs no long arithmetic when the inputs are single precision. The pair left in the second vector at the end is a free by-product, the cofactor pair of the zero combination $u(v/g)-v(u/g)=0$. The last claim says that the algorithm returns one solution of the equation and that all others differ from it by a multiple of this pair.

For $u=1989$ and $v=867$ the algorithm below returns $(u_1,u_2,u_3)=(7,-16,51)$ and $(v_1,v_2,v_3)=(-17,39,0)$ after $T=4$ steps. Here $g=51$, $v/g=17$ and $u/g=39$, so $(-1)^5(17,-39)=(-17,39)$ as claimed, and $|7|\le17$, $|-16|\le39$. Other solutions of $1989x+867y=51$ come from other $k$: for $k=-1$, $x=7-17=-10$ and $y=-16+39=23$, and indeed $1989\cdot(-10)+867\cdot23=-19890+19941=51$.

*Proof.* Each claim has its own idea: the first is the invariant of the algorithm, the second a determinant that changes sign at every step, the third a sign pattern that makes the entries grow, and the fourth coprimality.

The first claim is the invariant $uu_1+vu_2=u_3$ of the algorithm, together with the fact that the third coordinates follow Algorithm C4.4.5.2.9 (Euclid's algorithm), so $u_3=g$ at the end. For the second claim look at the determinant $\Delta=u_1v_2-u_2v_1$ of the two coefficient pairs. At the start $\Delta=1\cdot1-0\cdot0=1$. A step replaces $(u_1,u_2)$ by $(v_1,v_2)$ and $(v_1,v_2)$ by $(u_1-qv_1,u_2-qv_2)$, and this changes $\Delta$ to $v_1(u_2-qv_2)-v_2(u_1-qv_1)=-\Delta$. So $\Delta=(-1)^T$ at the end. Also $uv_1+vv_2=v_3=0$, so $(v_1,v_2)$ is a multiple $c\,(v/g,-u/g)$ of the pair of coprime integers, with $c\in\mathbb Z$ (as $v/g\perp u/g$). Then $\Delta=u_1(-cu/g)-u_2(cv/g)=-c(uu_1+vu_2)/g=-c$. So $c=-(-1)^T=(-1)^{T+1}$.

For the third claim, show by induction on the steps that the two coefficient vectors have, in each coordinate, entries of opposite sign (zero counts as both signs). At the start the vectors are $(1,0)$ and $(0,1)$. If $a$ and $b$ are in the same coordinate with $ab\le0$, and $q\ge0$, then $a-qb$ has the sign of $a$ (or is zero) and $|a-qb|=|a|+q|b|$. The new pair is $(b,\,a-qb)$, and again the two entries have opposite signs. In particular a step with $q\ge1$ gives $|\text{new }v_1|=|u_1|+q|v_1|\ge|v_1|$, and the same for the second coordinate. The algorithm makes at least one step since $v>0$, and its last step has $q=u_3/v_3\ge1$ since $u_3>0$ at that time. The last step makes the new $(u_1,u_2)$ equal to the old $(v_1,v_2)$, and the new $(v_1,v_2)$ is at least as large in each coordinate. So at the end $|u_1|\le|v_1|=v/g$ and $|u_2|\le|v_2|=u/g$.

For the last claim, if $ux+vy=g$ then $u(x-u_1)+v(y-u_2)=0$, so $(u/g)(x-u_1)=-(v/g)(y-u_2)$. Since $u/g\perp v/g$, the number $v/g$ divides $x-u_1$; write $x-u_1=k\,v/g$. Then $y-u_2=-k\,u/g$. Conversely each such pair is a solution since $u(v/g)-v(u/g)=0$. $\blacksquare$

### Algorithms and programs

Lemma C4.4.5.2.4 drives most of the algorithms below, and they differ mainly in how they choose the multiple to subtract. Euclid's own method comes first.

**Algorithm C4.4.5.2.8 (Euclid's original method, TAOCP Algorithm 4.5.2E).** Input: integers $A,C>1$. Output: $\gcd(A,C)$.

Node: Algorithm 4.5.2E · Lean: not yet stated

Euclid did not accept $0$ or $1$ as a number. His method divides, and it stops when the division is exact (the gcd is the divisor) or when the remainder is $1$ (the numbers are relatively prime). In its oldest form it subtracts the smaller number from the larger again and again until one number divides the other, and a division is the same as many subtractions of one number.

```text
loop:
    if C divides A:  return C
    r <- A mod C
    if r = 1:        return 1        # relatively prime
    (A, C) <- (C, r)
```

Take $A=100$ and $C=37$.

| round | $A$ | $C$ | $A\bmod C$ | action |
|---|---|---|---|---|
| 1 | $100$ | $37$ | $26$ | $(A,C)\leftarrow(37,26)$ |
| 2 | $37$ | $26$ | $11$ | $(26,11)$ |
| 3 | $26$ | $11$ | $4$ | $(11,4)$ |
| 4 | $11$ | $4$ | $3$ | $(4,3)$ |
| 5 | $4$ | $3$ | $1$ | return $1$ |

So $100$ and $37$ are relatively prime. A run that ends the other way is $A=1547$, $C=1330$: the remainders are $217,28,21,7$ and the pairs $(1330,217),(217,28),(28,21),(21,7)$, and then $7\mid21$, so the answer is $7$.

The invariant is that $\gcd(A,C)$ equals the gcd of the input, with $A>C>1$ after the first round. By Lemma C4.4.5.2.4, $\gcd(A,C)=\gcd(C,A-qC)$ with $q=\lfloor A/C\rfloor$, and $A-qC=A\bmod C$. If $C\mid A$ the gcd is $C$. If $A\bmod C=1$ the gcd is $\gcd(C,1)=1$. Otherwise $r\ge2$, so the next value of $C$ is above $1$. The value of $C$ decreases strictly in every round because $r<C$, so the loop ends.

Each round has one division, and there are at most $C-1$ rounds; the better bounds come from Section 4.5.3. The subtractive form costs about $\lfloor A/C\rfloor$ subtractions in a round, so for the pair $(10^6+1,2)$ it needs $500000$ subtractions where the method with division needs one round.

**Algorithm C4.4.5.2.9 (Euclid's algorithm by remainders, TAOCP Algorithm 4.5.2A).** Input: integers $u,v\ge0$. Output: $\gcd(u,v)$. For arbitrary integers use $|u|$ and $|v|$.

Node: Algorithm 4.5.2A · Lean: `TAOCP.S4_5_2.euclid`, `TAOCP.S4_5_2.euclid_eq_gcd`, `TAOCP.S4_5_2.euclidSteps`

The modern form drops Euclid's dislike of $0$ and $1$ and replaces $(u,v)$ by $(v,u\bmod v)$ until the second number is zero.

```text
while v != 0:
    (u, v) <- (v, u mod v)
return u
```

Take $u=6188$ and $v=4709$. Each row is one pass of the loop, with $r=u\bmod v$.

| pass | $u$ | $v$ | $\lfloor u/v\rfloor$ | $r$ |
|---|---|---|---|---|
| 1 | $6188$ | $4709$ | $1$ | $1479$ |
| 2 | $4709$ | $1479$ | $3$ | $272$ |
| 3 | $1479$ | $272$ | $5$ | $119$ |
| 4 | $272$ | $119$ | $2$ | $34$ |
| 5 | $119$ | $34$ | $3$ | $17$ |
| 6 | $34$ | $17$ | $2$ | $0$ |

The loop ends with $u=17$ after $T=6$ divisions, and the check $6188=17\cdot364$, $4709=17\cdot277$ with $364\perp277$ confirms the gcd.

The invariant is $\gcd(u,v)=\gcd(u_0,v_0)$ for the inputs $(u_0,v_0)$. It holds at the start, and a pass keeps it by Lemma C4.4.5.2.4 with $q=\lfloor u/v\rfloor$. After the first pass $u>v\ge0$. The value of $v$ decreases strictly in each pass, since $u\bmod v<v$, and it stays a nonnegative integer, so the loop ends, with $v=0$ and $\gcd(u,0)=u$.

The cost is $T$ divisions, where $T$ is the number of passes. The worst case is a pair of consecutive Fibonacci numbers, and the average for random inputs up to $N$ is about $0.842766\ln N+0.06$ (Section 4.5.3). For random inputs below $2^{20}$ this formula gives $11.74$.

**Program C4.4.5.2.10 (Euclid's algorithm in MIX, TAOCP Program 4.5.2A).** Input: nonnegative integers $u$ and $v$ in the memory cells `U` and `V`, each in one word. Output: $\gcd(u,v)$ in register A.

Node: Program 4.5.2A · Lean: not yet stated

Division in MIX divides the pair $(\mathrm{rA},\mathrm{rX})$ by a memory word, so to compute $u\bmod v$ the program puts $u$ in rX and $0$ in rA and finds the remainder in rX. The columns below give the number of executions of each line; a load, a store or a `DIV` takes $2$, $2$ and $12$ cycles, and a jump, `ENTA` and the other instructions take $1$.

```text
GCD   LDA  V        1     rA <- v
      JAZ  DONE     1     if v = 0 the answer is u
LOOP  LDX  U        T     rX <- u
      ENTA 0        T     rA <- 0
      DIV  V        T     rA <- floor(u/v), rX <- u mod v
      LDA  V        T
      STA  U        T     u <- v
      STX  V        T     v <- u mod v
      JXNZ LOOP     T     repeat while the remainder is not 0
DONE  LDA  U        1     rA <- u
```

Let `U` hold $6188$ and `V` hold $4709$, with all other memory words zero. The loop runs $T=6$ times, as in the table of the previous algorithm. One pass costs $2+1+12+2+2+2+1=22$ cycles, the prologue $3$ and the last load $2$, so the total is $3+6\cdot22+2=137$ cycles, and rA holds $17$ at the end.

In each pass rA is $0$ and rX is $u\ge0$ before `DIV`. The divisor $v$ is positive because the test before the loop and the test `JXNZ` at the end of the previous pass guarantee $v\ne0$, and the quotient $\lfloor u/v\rfloor$ is a one-word number, so there is no overflow. The program is Algorithm C4.4.5.2.9 with $(u,v)\leftarrow(v,u\bmod v)$ written as two stores. When the loop ends the cell `U` holds the old $v$, which is the gcd. If $v=0$ at the start the program jumps to `DONE`, at a cost of $5$ cycles.

The running time is $22T+5$ cycles, where $T$ is the number of divisions. For random inputs below $2^{20}$, with $T\approx11.74$, this is about $263$ cycles.

**Algorithm C4.4.5.2.11 (the extended algorithm, TAOCP Algorithm 4.5.2X).** Input: integers $u,v\ge0$. Output: a triple $(u_1,u_2,u_3)$ with $uu_1+vu_2=u_3=\gcd(u,v)$.

Node: Algorithm 4.5.2X · Lean: `TAOCP.S4_5_2.extLoop`, `TAOCP.S4_5_2.extGcd`, `TAOCP.S4_5_2.extGcd_eq`, `TAOCP.S4_5_2.extGcd_bezout`

Run Algorithm C4.4.5.2.9 on the third coordinates, and keep with each number $u_3$ and $v_3$ the coefficients that write it as a combination of $u$ and $v$. When the algorithm subtracts $q$ times a number, it subtracts $q$ times the coefficients too.

```text
(a1, a2, a3) <- (1, 0, u)
(b1, b2, b3) <- (0, 1, v)
while b3 != 0:
    q <- floor(a3 / b3)
    (c1, c2, c3) <- (a1 - q*b1, a2 - q*b2, a3 - q*b3)
    (a1, a2, a3) <- (b1, b2, b3)
    (b1, b2, b3) <- (c1, c2, c3)
return (a1, a2, a3)
```

Take $u=1989$ and $v=867$. Each row shows the state after the pass with the quotient $q$.

| $q$ | $a_1$ | $a_2$ | $a_3$ | $b_1$ | $b_2$ | $b_3$ |
|---|---|---|---|---|---|---|
| start | $1$ | $0$ | $1989$ | $0$ | $1$ | $867$ |
| $2$ | $0$ | $1$ | $867$ | $1$ | $-2$ | $255$ |
| $3$ | $1$ | $-2$ | $255$ | $-3$ | $7$ | $102$ |
| $2$ | $-3$ | $7$ | $102$ | $7$ | $-16$ | $51$ |
| $2$ | $7$ | $-16$ | $51$ | $-17$ | $39$ | $0$ |

The result is $(7,-16,51)$, and $7\cdot1989-16\cdot867=13923-13872=51$ is the gcd.

The invariant is the three equations $ua_1+va_2=a_3$, $ub_1+vb_2=b_3$ and $uc_1+vc_2=c_3$. They hold at the start because $u\cdot1+v\cdot0=u$ and $u\cdot0+v\cdot1=v$. A pass subtracts $q$ times the second equation from the first, so the equation for $(c_1,c_2,c_3)$ holds, and the shift keeps the others. The third coordinates follow Algorithm C4.4.5.2.9 exactly, so the loop ends with $a_3=\gcd(u,v)$ and $b_3=0$. The size of the coefficients and the final second vector are the subject of the theorem on cofactors above.

The cost is the same $T$ divisions as Algorithm C4.4.5.2.9, plus $2T$ multiplications of a quotient by a coefficient. The second coordinate can be dropped and recovered at the end by $u_2=(u_3-uu_1)/v$; in the run, $(51-1989\cdot7)/867=-13872/867=-16$.

**Algorithm C4.4.5.2.12 (the gcd of $n$ numbers, TAOCP Algorithm 4.5.2C).** Input: integers $u_1,\dots,u_n$, $n\ge1$. Output: their gcd.

Node: Algorithm 4.5.2C · Lean: not yet stated

The algorithm folds the gcd from the right by Lemma C4.4.5.2.5 and stops when the running value reaches $1$. Two random numbers are coprime with probability $6/\pi^2$ (Theorem C4.4.5.2.6), so an early stop is common.

```text
d <- u[n]
k <- n - 1
while d != 1 and k > 0:
    d <- gcd(u[k], d)
    k <- k - 1
return d
```

Take $(u_1,\dots,u_5)=(2730,1155,1365,385,4290)$. Start with $d=4290$, $k=4$. The values of $d$ after each pass are $\gcd(385,4290)=55$, $\gcd(1365,55)=5$, $\gcd(1155,5)=5$ and $\gcd(2730,5)=5$, so the answer is $5$, after $4$ gcd calls. The early stop shows in the second run, $(210,1001,2431,1105,8,770)$. Start with $d=770$. Then $\gcd(8,770)=2$ and $\gcd(1105,2)=1$, and the loop stops with $d=1$ and $k=3$: the numbers $2431,1001,210$ are never read.

The invariant is $\gcd(u_1,\dots,u_n)=\gcd(u_1,\dots,u_k,d)$ with $d=\gcd(u_{k+1},\dots,u_n)$. At the start $k=n-1$ and $d=u_n$. A pass keeps it by the lemma on $n$ numbers. When $d=1$, the gcd of $\{u_1,\dots,u_k,1\}$ is $1$. When $k=0$, the invariant says that $d$ is the gcd of all. The value $k$ decreases, so the loop ends.

At most $n-1$ calls of the gcd for two numbers are made. The call $\gcd(u_k,d)$ with Euclid's method costs about $\ln\min(u_k,d)$ divisions, and $d$ falls fast in the first calls, so the later calls are short. The binary method profits less, because its time depends on the larger number, so $u_k$ should first be replaced by $u_k\bmod d$ when it is much larger than $d$.

**Algorithm C4.4.5.2.13 (integer solutions of linear equations, TAOCP Eqs. 4.5.2-(24) to (26); added by C4 as a block).** Input: a system of linear equations with integer coefficients. Output: all integer solutions, as functions of free integer parameters, or the answer that none exists.

Node: 4.5.2-alg-linear-system · Lean: not yet stated

Euclid's idea applies to the coefficients. Take the equation with a nonzero coefficient $c$ of least absolute value. If $c$ divides all other coefficients of the equation, solve it for its variable. If not, introduce a new variable that absorbs the quotients, so that the coefficients modulo $c$ remain; the least coefficient falls, as in Euclid's method.

```text
while an equation has a nonzero coefficient:
    take a nonzero coefficient c of least |c|, at variable x0;
    write the equation as  c*x0 + c1*x1 + ... + ck*xk = d,  with c > 0
    if c divides every c_i:
        if c does not divide d: return "no integer solution"
        x0 <- (d - c1*x1 - ... - ck*xk) / c
        replace x0 in all other equations; delete this equation
    else:
        introduce a new variable  t = x0 + floor(c1/c)*x1 + ... + floor(ck/c)*xk
        replace x0 by  t - floor(c1/c)*x1 - ... - floor(ck/c)*xk  in all equations
        the equation becomes  c*t + (c1 mod c)*x1 + ... + (ck mod c)*xk = d
if an equation has all zero coefficients and a nonzero right side: return "no solution"
return the original variables as functions of the remaining variables
```

Solve $3x+5y+7z=4$ and $2x-3y+4z=5$.

1. The least coefficient is $2$, at $x$ in the second equation, and $-3$ is not a multiple of $2$. Put $t=x+\lfloor-3/2\rfloor y+\lfloor4/2\rfloor z=x-2y+2z$, so that $x=t+2y-2z$. The second equation becomes $2t+(-3\bmod2)y+(4\bmod2)z=2t+y=5$, and the first becomes $3(t+2y-2z)+5y+7z=3t+11y+z=4$.
2. The least coefficient is now $1$, the variable $z$ in the first equation. Solve it: $z=4-3t-11y$. The other equation has no $z$.
3. The least coefficient is $1$ again, the variable $y$ in $2t+y=5$. Solve it: $y=5-2t$.
4. Substitute back. $z=4-3t-11(5-2t)=19t-51$, and $x=t+2(5-2t)-2(19t-51)=112-41t$.

The general solution is $x=112-41t$, $y=5-2t$, $z=19t-51$ for all integers $t$. For $t=1$ the triple $(71,3,-32)$ gives $213+15-224=4$ and $142-9-128=5$.

The invariant is that the set of integer solutions of the original system is the set of images of the integer solutions of the current system under the substitutions made so far. A substitution $x_0=t-\sum\lfloor c_i/c\rfloor x_i$ is a bijection between integer vectors $(x_0,x_1,\dots)$ and integer vectors $(t,x_1,\dots)$, since the formula for $t$ is its inverse. The case in which $c$ divides every $c_i$ is a solved equation. To see that the loop ends, order the pairs (number of equations, least nonzero absolute coefficient) lexicographically. Solving an equation deletes it and lowers the first part. In the other case $c$ does not divide some $c_i$, so after the substitution the equation has the coefficient $c$ at $t$ and the nonzero coefficient $c_i\bmod c$, which is below $c$; the least nonzero coefficient of the system, which was $c$, is now at most $c_i\bmod c$, so it falls while the number of equations stays the same.

For one equation $ux+vy=1$ the steps are those of Algorithm C4.4.5.2.11. Methods with better control of the growth of the coefficients exist in the literature.

**Algorithm C4.4.5.2.14 (the binary gcd, TAOCP Algorithm 4.5.2B).** Input: positive integers $u$ and $v$. Output: $\gcd(u,v)$. The method uses only subtraction, halving and a parity test.

Node: Algorithm 4.5.2B · Lean: `TAOCP.S4_5_2.binGcd`, `TAOCP.S4_5_2.binGcd_eq_gcd`

Four facts about positive integers drive the method. First, if $u$ and $v$ are both even then $\gcd(u,v)=2\gcd(u/2,v/2)$ (the identity of Theorem C4.4.5.2.2 with $w=2$). Second, if $u$ is even and $v$ is odd then $\gcd(u,v)=\gcd(u/2,v)$, because the gcd has no factor $2$. Third, $\gcd(u,v)=\gcd(u-v,v)$. Fourth, if both are odd then $u-v$ is even and $|u-v|<\max(u,v)$. So the method removes the common powers of $2$, counts them in $k$, and then replaces the larger of two odd numbers by the odd part of their difference. The variable $t$ is the difference with a sign: a negative $t$ replaces $v$ and a positive $t$ replaces $u$.

```text
k <- 0
while u even and v even:  u <- u/2;  v <- v/2;  k <- k + 1
if u is odd:  t <- -v   else:  t <- u
loop:
    while t is even:  t <- t/2
    if t > 0:  u <- t   else:  v <- -t
    t <- u - v
    if t = 0:  return u * 2^k
```

Let $u=4410$ and $v=1848$. Both are even, so $k=1$, $u=2205$, $v=924$. Now $u$ is odd, so $t=-924$.

| subtract | $t$ before | halvings | odd $t$ | new $u$ | new $v$ | $t=u-v$ |
|---|---|---|---|---|---|---|
| (start) | $-924$ | $2$ | $-231$ | $2205$ | $231$ | $1974$ |
| 1 | $1974$ | $1$ | $987$ | $987$ | $231$ | $756$ |
| 2 | $756$ | $2$ | $189$ | $189$ | $231$ | $-42$ |
| 3 | $-42$ | $1$ | $-21$ | $189$ | $21$ | $168$ |
| 4 | $168$ | $3$ | $21$ | $21$ | $21$ | $0$ |

The loop stops with $u=21$, and the answer is $21\cdot2^1=42$. The subtractions, counting the last one that gives $0$, are $5$, and the halvings are $9$.

The correctness proof needs an invariant that survives the change of roles between $u$ and $v$. Let $u_0,v_0$ be the inputs. After the first line, $\gcd(u_0,v_0)=2^k\gcd(u,v)$ by fact one, and $u$ or $v$ is odd. At the top of the loop call $w$ the number of the pair that $t$ is about to replace, so $w=v$ when $t<0$ and $w=u$ when $t>0$, and call $w'$ the other number. The invariant is $2^k\gcd(|t|,w')=\gcd(u_0,v_0)$ with $w'$ odd. At the start either $t=-v$ and $w'=u$ is odd, or $t=u$ and $w'=v$ is odd. Halving $t$ keeps $\gcd(|t|,w')$ by fact two, since $w'$ is odd. When $t$ is odd it replaces $w$, so both $u$ and $v$ are odd, and $2^k\gcd(u,v)=\gcd(u_0,v_0)$. Then $t\leftarrow u-v$ keeps the gcd by fact three, and $t$ is even or zero by fact four. The number that $t$ will replace next is the larger of the two, so the other one, $w'$, is odd again and the invariant holds. From the second pass on, the odd part of $|t|<\max(u,v)$ replaces the larger number, so $u+v$ falls in each pass and the loop ends. It ends with $t=0$, that is $u=v$, and $\gcd(u,u)=u$.

The cost is described by three numbers: $A=k$, $S$ (subtractions, including the last) and $H$ (halvings after the first loop). The number $S$ is never above $1+\lfloor\lg\max(u,v)\rfloor$ (equation (66) below), and the program and the analysis that follow turn the counts into cycles.

**Program C4.4.5.2.15 (the binary gcd in MIX, TAOCP Program 4.5.2B).** Input: positive integers $u$ and $v$ in the cells `U` and `V`. Output: $\gcd(u,v)$ in register A.

Node: Program 4.5.2B · Lean: not yet stated

MIX in its first form has no instructions to test the parity of a number or to shift in binary, so the program uses four that are added to it. `SRB m` shifts the magnitude of the pair (rA, rX) right by $m$ binary places, and `SLB m` shifts it left, in both cases without changing the signs of the registers (two cycles each). `JAE` and `JAO` jump if the magnitude in rA is even or odd (one cycle). Register A holds $t$, and register I1 holds $k$. The store with the field `(1:5)` writes the magnitude of rA without its sign.

```text
BGCD  ENT1 0           k <- 0
P1    LDA  U           rA <- u
      JAO  UODD        u odd: go on
      LDA  V
      JAO  VODD        u even and v odd: go on
      LDA  U           both even
      SRB  1
      STA  U           u <- u/2
      LDA  V
      SRB  1
      STA  V           v <- v/2
      INC1 1           k <- k + 1
      JMP  P1
UODD  LDAN V           t <- -v
      JMP  TEST
VODD  LDA  U           t <- u
HALF  SRB  1           t <- t/2
TEST  JAE  HALF        repeat while t is even
      JAN  NEG
      STA  U           t > 0:  u <- t
      SUB  V           t <- u - v
      JMP  CHK
NEG   STA  V(1:5)      t < 0:  v <- -t
      ADD  U           t <- u - v   (rA still holds -v)
CHK   JANZ HALF        repeat if t is not 0
      LDA  U
      ENTX 0
      SLB  0,1         rA <- u * 2^k
```

Take `U` $=4410$ and `V` $=1848$, all other memory words zero. The counts are $A=1$, $S=5$, $H=9$, $E=3$ (the number of subtractions with $t>0$) and $F=1$ ($u$ is odd after the first loop), and the cost is $14+20\cdot1+3\cdot9+6\cdot5+3-1=93$ cycles, with $42$ in rA at the end.

The program follows the steps of the previous algorithm. The first loop halves both words while both are even: it tests `U` first and then `V`. At `UODD` the word `U` is odd, so $t=-v$ as in the pseudocode, and the test `JAE` is the test "is $t$ even". At `VODD` the word `U` is even, so $t=u$ is even and the halving comes first. At `NEG` the word `V` gets $|t|$, and rA is still $t=-|t|$, so `ADD U` gives $u-v$. After a positive $t$ the instruction `SUB V` turns rA, which is $t=u$, into $u-v$. The final `SLB` multiplies by $2^k$. The shift `SRB` also changes rX, which holds no value that the program needs.

For the cost let $A=k$, let $S$ be the number of subtractions (including the last one, which gives $0$), $E$ the number of them with $t>0$, $H$ the number of `SRB` executed after the first loop, and $F=1$ if $u$ is odd when the first loop ends and $F=0$ otherwise. Take $2$ cycles for `LDA`, `LDAN`, `STA`, `ADD`, `SUB`, `SRB` and `SLB`, and $1$ cycle for `ENT1`, `INC1`, `ENTX` and all jumps. Then each pass of the first loop costs $20$ cycles, each halving with its `JAE` costs $3$, each subtraction costs $6$ cycles with an extra cycle when $t>0$, and the fixed parts add up to the total

$$\text{cycles}=14+20A+3H+6S+E-F.$$

The inputs $(1,1)$, $(3,3)$ and $(8,8)$ cost $19$, $19$ and $79$ cycles, which the reader can follow line by line on the program. For $5922$ and $3374$ the counts are $A=1$, $H=12$, $S=7$, $E=2$ and $F=1$, and the cost is $113$ cycles, against $137$ cycles for Program C4.4.5.2.10 on the same pair.

**Analysis C4.4.5.2.16 (the cost of the binary gcd, TAOCP Section 4.5.2, Eqs. (32) to (66)).** The model of Brent, the limits of the number of subtractions and of halvings for random inputs, and the worst case.

Node: 4.5.2-thm-binary-cost · Lean: `TAOCP.S4_5_2.binSteps`, `TAOCP.S4_5_2.binSteps_le`

The cost of Euclid's method is governed by the number of divisions, which Section 4.5.3 analyses completely; for the binary method the analysis is harder, and the section gives a model rather than a proof. Take two odd numbers $u>v$ with $\lfloor\lg u\rfloor=m$ and $\lfloor\lg v\rfloor=n$. A subtract-and-shift cycle forms $u-v$ and shifts it right until it is odd. The difference of two random odd numbers has random low bits, so it is an odd multiple of $2^k$ with probability $2^{-k}$ for $k\ge1$; in other words the test "is $t$ even" behaves as a fair coin. Brent's model takes this coin as exact and takes $u,v$ so large that the ratio $X=v/u$ is a real number with a continuous distribution.

Let $G_n(x)$ be the probability that $\min(u,v)/\max(u,v)\ge x$ after $n$ cycles. If $X=v/u<1$ and the shift is $k$, the new ratio is $X'=\min\bigl(2^kX/(1-X),\,(1-X)/(2^kX)\bigr)$. Then $X'\ge x$ if and only if
$$\frac1{1+2^k/x}\le X\le\frac1{1+2^kx},$$
and so
$$G_{n+1}(x)=\sum_{k\ge1}2^{-k}\Bigl(G_n\bigl(\tfrac1{1+2^k/x}\bigr)-G_n\bigl(\tfrac1{1+2^kx}\bigr)\Bigr),\qquad G_0(x)=1-x.$$
The limit $G(x)=\lim G_n(x)$ is assumed to exist: experiments show fast convergence, but no proof is given. The limit satisfies the same equation, with $G(0)=1$ and $G(1)=0$. With $S(x)=\sum_{k\ge1}2^{-k}G(1/(1+2^kx))$ one gets $G(x)=S(1/x)-S(x)$. The functions have expansions $G(x)=\alpha(x)\lg x+\beta(x)+\sum_m(\gamma_m(x)\cos2\pi m\lg x+\delta_m(x)\sin2\pi m\lg x)$ and $\rho(x)=G(1+x)=\rho_1x+\rho_2x^2+\cdots$. The relation $2S(x)=S(2x)-\rho(2x)$ shows that the coefficient of $\lg x$ in $S$ is linear, $-\lambda x$, with
$$\lambda=0.39792\,26811\,88316\,\ldots$$
and $\rho_1=-\lambda$. The function $\alpha$ is $\tfrac32\lambda\psi(x)$ with $\psi(z)=\tfrac12\bigl(z+\psi(z/2)+\psi(z/(2+z))\bigr)$, $\psi(0)=0$, $\psi'(0)=1$.

The constant that matters is the mean number of cycles. If $Y=uv$, one cycle changes $Y$ to $Y'=(u-v)v/2^k$, so $\lg(Y/Y')=k-\lg(1-X)$. The mean decrease of $\lg(uv)$ per cycle is
$$b=2+\int_0^1\frac{G(x)\,dx}{(1-x)\ln2},$$
because the mean of $k$ is $\sum_k k2^{-k}=2$. For numbers of $N$ bits, $\lg(uv)\approx2N$ at the start and $\approx0.98$ at the end, so the number of cycles is about $2N/b$, and the number of halvings is about $2$ per cycle, that is $4N/b$. Brent's computation gives
$$2/b=0.70597\,12461\,01916\,\ldots$$
Then $C\approx0.706N$ subtractions and $D\approx1.412N$ halvings. After Vallée, the section conjectures that $\lambda/b=2\ln2/\pi^2$. Both sides are $0.1404610$ to seven digits ($\lambda/b=0.39792268\cdot0.70597125/2=0.14046099$ and $2\ln2/\pi^2=0.14046099$), but there is no proof (Exercise 4.5.2-31 is rated research).

To see the model at work take $N=20$, with inputs below $2^{20}$. Section 4.5.2 reports fitted values from experiments with several million random inputs, $C=0.70N-0.5=13.5$, $D=1.41N-2.7=25.5$ and $E=0.35N-0.4=6.6$, with $A=1/3$ on the average (since $P(A\ge j)=4^{-j}$) and $F=2/3$ (since $u$ is odd with probability $\tfrac12$ against $\tfrac14$ for $u$ even and $v$ odd, and the case of both even starts over, so $\frac{1/2}{3/4}=\frac23$). Program C4.4.5.2.15 then costs $14+\tfrac{20}3+3\cdot25.5+6\cdot13.5+6.6-\tfrac23\approx184$ cycles, and Program C4.4.5.2.10 costs about $263$ cycles. On this model the binary program needs about $70$ percent of the time of Euclid's method, and the ratio depends on the cost of a `DIV` in the machine.

The worst case is easier. The number $C$ of subtractions is at most $\max(m,n)+1$ (Eq. (66)), and this bound is reached. For $u=7$ and $v=5$, with $m=n=2$, both numbers are odd, so $t=-5$ and $v=5$, and $t=7-5=2$; one halving gives $1$, so $u=1$ and $t=1-5=-4$; two halvings give $-1$, so $v=1$ and $t=0$. That makes $3=2+1$ subtractions. Running the algorithm on all inputs below $2^7$ gives the largest number of subtractions $k+1$ for each $k=\max(m,n)\le6$. The proof of the bound is Exercise 4.5.2-37, and the choice of worst inputs is Exercise 4.5.2-36.

The model is only a model, because its quantities come from the assumption of fair coins. Section 4.5.2 compares it with experiments and finds $C\approx\tfrac12m+0.203n+1.9-0.4(0.6)^{m-n}$ and $D\approx m+0.41n-0.5-0.7(0.6)^{m-n}$ for $m\ge n$ (Eq. (62)). The coefficients $\tfrac12$ and $1$ of $m$ are proved (Exercise 4.5.2-21). The model value $2/b-\tfrac12=0.206$ for the coefficient of $n$ in $C$ is close to the fitted $0.203$. Whether (36) and (37) have only one continuous solution $G$, and a rigorous proof that the model describes the algorithm, are research problems (Exercises 4.5.2-32 and 4.5.2-34).

**Algorithm C4.4.5.2.17 (Lehmer's method for large numbers, TAOCP Algorithm 4.5.2L).** Input: multiple-precision integers $u\ge v\ge0$ in radix $b$, and a single-precision size $p$ (digits). Output: $\gcd(u,v)$.

Node: Algorithm 4.5.2L · Lean: not yet stated

Euclid's quotients are decided by the leading digits. Take the $p$ leading digits $\hat u$ and $\hat v$ of $u$ and $v$ (the same shift for both). The ratio $u/v$ lies between $\hat u/(\hat v+1)$ and $(\hat u+1)/\hat v$. Run Euclid's algorithm on the two corner pairs; as long as both give the same quotient, that quotient is the true one. Record the steps as a matrix $\begin{pmatrix}A&B\\C&D\end{pmatrix}$ with single-precision entries, so that after $s$ steps the true pair is $(Au+Bv,\ Cu+Dv)$. When the quotients differ, apply the matrix once to the full numbers, and if no step was possible, do one full division.

```text
while v >= b^p:
    k <- the least integer with floor(u / b^k) < b^p
    uh <- floor(u / b^k);  vh <- floor(v / b^k)
    (A, B, C, D) <- (1, 0, 0, 1)
    loop:
        if vh + C = 0 or vh + D = 0:  leave the loop
        q <- floor((uh + A) / (vh + C))
        if q != floor((uh + B) / (vh + D)):  leave the loop
        (A, C) <- (C, A - q*C);  (B, D) <- (D, B - q*D);  (uh, vh) <- (vh, uh - q*vh)
    if B = 0:  (u, v) <- (v, u mod v)             # full division
    else:      (u, v) <- (A*u + B*v, C*u + D*v)   # two products of a long number by a short one
return gcd(u, v) by Algorithm C4.4.5.2.9
```

Let $b=10$, $p=4$, $u=87000319$ and $v=35177203$. The numbers have $8$ digits, so $k=4$, $\hat u=8700$ and $\hat v=3517$. The corner pairs are $(\hat u+B,\hat v+D)=(8700,3518)$ and $(\hat u+A,\hat v+C)=(8701,3517)$, and the true ratio $2.47320\ldots$ lies between $8700/3518=2.47300\ldots$ and $8701/3517=2.47398\ldots$. Euclid's method on the two corner pairs gives the following.

| $u'$ | $v'$ | $q'$ | $u''$ | $v''$ | $q''$ |
|---|---|---|---|---|---|
| $8700$ | $3518$ | $2$ | $8701$ | $3517$ | $2$ |
| $3518$ | $1664$ | $2$ | $3517$ | $1667$ | $2$ |
| $1664$ | $190$ | $8$ | $1667$ | $183$ | $9$ |

The first two quotients agree, so they are true. The third pair differs ($8\ne9$), so the loop stops with $A=1$, $B=-2$, $C=-2$, $D=5$. Then $u\leftarrow u-2v=16645913$ and $v\leftarrow-2u+5v=1885377$. The rounds that follow give these results.

| round | $u$ | $v$ | quotients | $(A,B,C,D)$ | new $(u,v)$ |
|---|---|---|---|---|---|
| 1 | $87000319$ | $35177203$ | $2,2$ | $(1,-2,-2,5)$ | $(16645913,\,1885377)$ |
| 2 | $16645913$ | $1885377$ | $8,1$ | $(1,-8,-1,9)$ | $(1562897,\,322480)$ |
| 3 | $1562897$ | $322480$ | $4,1,5$ | $(-1,5,6,-29)$ | $(49503,\,25462)$ |
| 4 | $49503$ | $25462$ | $1,1$ | $(1,-1,-1,2)$ | $(24041,\,1421)$ |

Now $v=1421<10^4$ and Algorithm C4.4.5.2.9 finishes in $4$ divisions: $24041\bmod1421=1305$, $1421\bmod1305=116$, $1305\bmod116=29$, $116\bmod29=0$. The answer is $29$. Euclid's method on the full numbers needs $13$ divisions, so the four rounds replace $9$ of them by single-precision steps, at the price of four products of a long number by a short one per round, $Au$, $Bv$, $Cu$ and $Dv$.

The invariant is about the matrix and the shadow values. Let $(u,v)$ be the pair at the start of a round and $\hat u,\hat v$ the leading digits as above. After $s$ steps of the inner loop, (i) the pair of Euclid's algorithm after $s$ steps on $(u,v)$ is $(Au+Bv,\ Cu+Dv)$, where $A,B,C,D$ are the entries of the product of the $s$ step matrices; (ii) the shadow values satisfy $\hat u_s=A\hat u+B\hat v$ and $\hat v_s=C\hat u+D\hat v$, since the same matrix acts on them. Let $\delta,\delta'$ in $[0,1)$ be the fractional parts of $u/b^k$ and $v/b^k$ at the start. Then $(Au+Bv)/b^k=\hat u_s+A\delta+B\delta'$. The entries $A$ and $B$ have opposite signs or are zero, and so do $C$ and $D$, so $A\delta+B\delta'$ lies between $B$ and $A$, and $C\delta+D\delta'$ between $D$ and $C$. Hence the true ratio after $s$ steps lies between the two corner ratios $(\hat u_s+B)/(\hat v_s+D)$ and $(\hat u_s+A)/(\hat v_s+C)$, in one order or the other according to the signs of the entries. If both corner ratios have the same floor $q$, the true ratio has this floor, because the floor is monotone. So each emulated quotient is a true quotient, and the matrix is the correct product. A round does at least one true step or else a full division, so the pair decreases, and the loop ends when $v<b^p$. The bounds $0\le\hat u+A\le b^p$ and the like follow from the formulas above and keep all values in single precision.

A round performs as many Euclid steps as the $p$ leading digits can decide, with one set of four long-by-short products. Since a Euclid step consumes about half a decimal digit on the average, and the corner pairs part company before all $p$ digits are used, a round makes somewhat fewer than $p$ steps: for random inputs of $100$ decimal digits and $p=10$ it makes about $8$. So the number of long operations falls by a factor of nearly $p$ against Euclid's method.

**Example C4.4.5.2.18 (the three methods on one pair, added by C4).** The pair $u=5922$ and $v=3374$ with the three algorithms.

Node: 4.5.2-ex-hand-run · Lean: not yet stated

The same pair gives a different picture under each method, though all end at $14$.

| method | steps | result |
|---|---|---|
| Euclid by remainders | quotients $1,1,3,11,1,4$ and remainders $2548,826,70,56,14,0$: $T=6$ divisions | $14$ |
| binary | common power $k=1$ (so $u=2961$, $v=1687$), then $S=7$ subtractions and $H=12$ halvings | $14$ |
| extended | $a_1,a_2$ at the end are $(49,-86)$ | $49\cdot5922-86\cdot3374=14$ |

The extended run uses the quotients $1,1,3,11,1,4$ of the first row. The second coefficient vector passes through $(1,-1),(-1,2),(4,-7),(-45,79),(49,-86)$ and ends at $(-241,423)$. The theorem on cofactors agrees: $T=6$ is even, so $(v_1,v_2)=(-1)^{7}(3374/14,-5922/14)=(-241,423)$. On MIX the cost is $137$ cycles for Program C4.4.5.2.10 and $113$ cycles for Program C4.4.5.2.15. As a check, $\gcd(5922,3374)=14$ with $5922=2\cdot3^2\cdot7\cdot47$ and $3374=2\cdot7\cdot241$.

### The exercises

Exercises 1 to 4 are the ones to do first: they treat the identities of the gcd and the lcm that the section uses everywhere. Exercise 9 is a hand calculation with the binary method and the extended method, and Exercise 5 is the balanced ternary variant of the binary method. Exercise 15, on the final vectors of Algorithm C4.4.5.2.11, is the best test of the proof of Theorem C4.4.5.2.7, and Exercises 16 to 19 extend that algorithm to division modulo $m$, the inverse modulo a power of $2$, Lehmer's method and linear equations. Exercise 10 is the proof of Theorem C4.4.5.2.6, and Exercises 11 to 14 go on to the mean of related functions. Exercises 6 to 8 give the statistics of the quantities in Program C4.4.5.2.15, and Exercises 20 to 30 and 35 to 37 carry the analysis of the binary method further: the exact probability of a cycle, the asymptotic mean, Brent's model, the longest path and the worst case. Exercises 31 to 34 are research problems. Exercises 38 to 40 are variants of Algorithm C4.4.5.2.14 for large numbers, with cofactors, and for hardware, and Exercises 41 and 42 are two closed forms with the gcd.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.5.2-1 | 21 | M | K1 | not yet stated | X2, Exercise 4.5.2-1 |
| 4.5.2-2 | 22 | M | K1 | `TAOCP.S4_5_2.Ex2.solved` | X2, Exercise 4.5.2-2 |
| 4.5.2-3 | 23 | M | K1 | `TAOCP.S4_5_2.Ex3.statement` | X2, Exercise 4.5.2-3 |
| 4.5.2-4 | 21 | M | K1 | `TAOCP.S4_5_2.Ex4.solved` | X2, Exercise 4.5.2-4 |
| 4.5.2-5 | 26 | ▶ M | K5 | not yet stated | X2, Exercise 4.5.2-5 |
| 4.5.2-6 | 22 | M | K7 | not yet stated | X2, Exercise 4.5.2-6 |
| 4.5.2-7 | 20 | M | K7 | not yet stated | X2, Exercise 4.5.2-7 |
| 4.5.2-8 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.2-8 |
| 4.5.2-9 | 18 |  | K3 | `TAOCP.S4_5_2.Ex9.solved` | X2, Exercise 4.5.2-9 |
| 4.5.2-10 | 24 | ▶ HM | K1 | `TAOCP.S4_5_2.Ex10.statement` | X2, Exercise 4.5.2-10 |
| 4.5.2-11 | 22 | M | K3 | `TAOCP.S4_5_2.Ex11.statement` | X2, Exercise 4.5.2-11 |
| 4.5.2-12 | 24 | M | K3 | not yet stated | X2, Exercise 4.5.2-12 |
| 4.5.2-13 | 23 | HM | K1 | not yet stated | X2, Exercise 4.5.2-13 |
| 4.5.2-14 | 25 | ▶ HM | K3 | not yet stated | X2, Exercise 4.5.2-14 |
| 4.5.2-15 | 21 | M | K3 | `TAOCP.S4_5_2.Ex15.solved` | X2, Exercise 4.5.2-15 |
| 4.5.2-16 | 22 | ▶ M | K5 | `TAOCP.S4_5_2.Ex16.solved` | X2, Exercise 4.5.2-16 |
| 4.5.2-17 | 20 | ▶ M | K5 | `TAOCP.S4_5_2.Ex17.solved` | X2, Exercise 4.5.2-17 |
| 4.5.2-18 | 24 | ▶ M | K5 | not yet stated | X2, Exercise 4.5.2-18 |
| 4.5.2-19 | 21 |  | K3 | not yet stated | X2, Exercise 4.5.2-19 |
| 4.5.2-20 | 37 | M | K3 | not yet stated | X2, Exercise 4.5.2-20 |
| 4.5.2-21 | 26 | HM | K1 | not yet stated | X2, Exercise 4.5.2-21 |
| 4.5.2-22 | 28 | M | K1 | not yet stated | not yet written |
| 4.5.2-23 | 20 | ▶ M | K3 | not yet stated | not yet written |
| 4.5.2-24 | 20 | M | K3 | not yet stated | not yet written |
| 4.5.2-25 | 21 | M | K1 | not yet stated | not yet written |
| 4.5.2-26 | 22 | M | K1 | not yet stated | not yet written |
| 4.5.2-27 | 22 | M | K1 | not yet stated | not yet written |
| 4.5.2-28 | 36 | HM | K4 | not yet stated | not yet written |
| 4.5.2-29 | 26 | ▶ HM | K3 | not yet stated | not yet written |
| 4.5.2-30 | 39 | HM | K3 | not yet stated | not yet written |
| 4.5.2-31 | 46 | HM | K9 | not yet stated | not yet written |
| 4.5.2-32 | 42 | HM | K2 | not yet stated | not yet written |
| 4.5.2-33 | 46 | M | K9 | not yet stated | not yet written |
| 4.5.2-34 | 49 | HM | K9 | not yet stated | not yet written |
| 4.5.2-35 | 23 | M | K3 | not yet stated | not yet written |
| 4.5.2-36 | 28 | ▶ M | K3 | not yet stated | not yet written |
| 4.5.2-37 | 32 | M | K1 | not yet stated | not yet written |
| 4.5.2-38 | 32 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.2-39 | 28 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.2-40 | 25 | ▶ M | K1 | not yet stated | not yet written |
| 4.5.2-41 | 22 | M | K3 | `TAOCP.S4_5_2.Ex41.solved` | not yet written |
| 4.5.2-42 | 30 | M | K3 | `TAOCP.S4_5_2.Ex42.solved` | not yet written |

### Lean

The Lean file for this section works with natural numbers. It proves that Euclid's algorithm by remainders computes the gcd of Mathlib, and it proves the Fibonacci bound on the number of division steps. The binary algorithm is proved to compute the same gcd, and its number of recursive calls is bounded by the sum of the bit lengths of the two numbers; that is far weaker than the analysis of Brent, so Analysis C4.4.5.2.16 is covered only by this crude bound. The extended algorithm is proved to return the gcd with the coefficients of Mathlib, and so to satisfy Bézout's identity. The theorem on the last cofactors gives them up to a sign, not the sign as a power of $-1$ in the number of steps, so Theorem C4.4.5.2.7 is covered only in part. Division modulo $m$ is defined and proved correct. Exercises 2, 4, 9, 15, 16, 17, 41 and 42 are stated and proved, and Exercises 3, 10 and 11 are stated only; the statement of Exercise 10 contains the limit $6/\pi^2$ of Theorem C4.4.5.2.6, but that theorem itself has no formal statement. Euclid's original method, the algorithm for $n$ numbers, the linear equations, Lehmer's method and the MIX programs are not formalised. Mathlib supplies the rest of the first half of the section: the gcd and the relation $\perp$, the recursion $\gcd(m,n)=\gcd(n\bmod m,m)$, and Bézout's identity over $\mathbb N$ and $\mathbb Z$.

### Notes and history

Euclid's method is Propositions 1 and 2 of Book 7 of the Elements (c. 300 B.C.), and it is probably older: Eudoxus (c. 375 B.C.) almost certainly knew it. Euclid also found the lcm (Proposition 34 of Book 7) by dividing $u$ by $\gcd(u,v)$ and multiplying by $v$, which is Eq. 4.5.2-(10). Josef Stein devised the binary method in 1961 and published it in 1967, and a rule of the Chinese text "Nine Chapters on Arithmetic" for reducing a fraction (halve if possible, else subtract the smaller number from the greater) is close to it. The extended method goes back to Aryabhata (A.D. 499), whose rule was later called the pulverizer, and Bhaskara I made it clear in the seventh century. Dirichlet proved the probability $6/\pi^2$ in 1849, and D. H. Lehmer published the method for large numbers in 1938. Gordon H. Bradley observed that Algorithm C4.4.5.2.11 can drop its second coordinate and recover it at the end. The analysis of the binary method is due to Brent, with later rigorous work by Vallée using dynamical systems. Section 4.5.2 also treats a hybrid of Euclid's method and the binary method by V. C. Harris (1970, Exercise 4.5.2-33), and the extension of Euclid's algorithm to the Gaussian integers.

The treatment here differs from TAOCP in a few places. The proof of Dirichlet's theorem is given in full, where the book leaves it to Exercise 10. The theorem on the cofactors is a form of the remark of the book on their size and of Exercise 15. The two MIX programs are written afresh: Program C4.4.5.2.10 tests $v=0$ first and costs $22T+5$ cycles, and Program C4.4.5.2.15 has the first loop and the final shift in a different order and costs $14+20A+3H+6S+E-F$ cycles, so the cycle counts differ from those of Programs 4.5.2A and 4.5.2B. The binary algorithm is written with an inner `while` loop, and its step counts $S$ and $H$ are the counts $C$ and $D$ of the book.
