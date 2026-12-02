---
title: Continuants, continued fractions and the number of division steps
follows: "4.5.3"
nodes: [4.5.3-def-cf, 4.5.3-def-continuant, 4.5.3-(5), 4.5.3-(8), 4.5.3-thm-expansion, 4.5.3-thm-euclid-cf, Theorem 4.5.3F, Corollary 4.5.3L, 4.5.3-(21), 4.5.3-(24), Theorem 4.5.3W, Lemma 4.5.3M, Theorem 4.5.3E, 4.5.3-(54), 4.5.3-alg-cf, 4.5.3-ex-hand-run]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C4.4.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Continuants, continued fractions and the number of division steps

### Overview

Run Euclid's algorithm on $(u,v)$ and write down the quotients. They are the numbers $A_1,\dots,A_n$ with $v/u=1/(A_1+1/(A_2+\cdots))$, and both the numerator and the denominator of this fraction are polynomials in the quotients. That is the link the section exploits. Because the polynomials increase with each quotient, the inputs that force the most steps are those with the smallest quotients, and these are consecutive Fibonacci numbers; a bound of the form $\log_\varphi N$ follows. For the average the polynomials are of no use, and the argument has four stages: a naive model that gives the wrong growth, a continuous model for random real numbers, the theorem of Gauss, Kuzmin and Wirsing on the distribution of the remainders, and a passage from the reals back to fractions. The proofs use Euclid's algorithm from Section 4.5.2, the Fibonacci numbers of Section 1.2.8 and the sum $\sum d^{-2}=\pi^2/6$ of Section 1.2.7. The notation $\mathrm{cf}(x_1,\dots,x_n)$ stands for the continued fraction that the book writes with double slashes.

### The ideas

A real number $X$ in $[0,1)$ is written as $1/(A_1+1/(A_2+\cdots))$ with positive integers $A_k$ that play the role of digits. For a rational $v/u$ they are exactly the quotients of Euclid's algorithm applied to $(u,v)$, and the expansion stops when the remainder is $0$. The numerator and denominator of a truncated expansion are polynomials in the $A_k$ with coefficients $0$ and $1$, and each variable occurs in them. Large quotients therefore make large numbers, and the smallest inputs that need $n$ steps are those whose quotients are as small as the rules allow, which are $1,\dots,1,2$. The polynomials then give the Fibonacci numbers $F_{n+2}$ and $F_{n+1}$.

For the average case one divides a random real $X$ and looks at the remainder $X_n$ after $n$ steps. Its distribution function $F_n(x)$ tends to $\lg(1+x)$ at the speed $2^{-n}$ or better. This is a statement about real numbers and Lebesgue measure, and a short lemma carries it to the fractions $k/n$. To read off the number of steps from it, take logarithms: if $U$ and $V$ are coprime, the product of the remainders $X_0X_1\cdots X_{t-1}$ equals $1/U$, so $\ln U$ is the sum of $t$ terms whose mean is $\pi^2/(12\ln2)$. This suggests $t\approx(12\ln2/\pi^2)\ln U$, but only suggests it, because the last remainders of a fraction are not random reals; the theorems of Heilbronn and Porter prove the estimate by other means and find its constant term.

### Definitions, results and proofs

Continued fractions come first, with a notation that puts the $1$ in every numerator, so that a fraction is described by the list of its denominators alone.

**Definition C4.4.5.3.1 (the continued fraction, TAOCP Eqs. 4.5.3-(2) and (3)).** For real numbers $x_1,\dots,x_n$ define $\mathrm{cf}()=0$, $\mathrm{cf}(x_1)=1/x_1$, and for $n\ge2$ $\mathrm{cf}(x_1,\dots,x_n)=1/(x_1+\mathrm{cf}(x_2,\dots,x_n))$, whenever no denominator is zero. So $\mathrm{cf}(x_1,x_2)=x_2/(x_1x_2+1)$.

Node: 4.5.3-def-cf · Lean: not yet stated

The value is a rational function of the $x_k$. As an example, $\mathrm{cf}(2,2,2,3)=1/(2+1/(2+1/(2+1/3)))=1/(2+1/(2+3/7))=1/(2+7/17)=17/41$.

The numerators and denominators that appear in such a computation are given by one family of polynomials, the continuants.

**Definition C4.4.5.3.2 (the continuant polynomials, TAOCP Eq. 4.5.3-(4)).** Put $K_0()=1$, $K_1(x_1)=x_1$ and for $n\ge2$ $K_n(x_1,\dots,x_n)=x_1K_{n-1}(x_2,\dots,x_n)+K_{n-2}(x_3,\dots,x_n)$.

Node: 4.5.3-def-continuant · Lean: `TAOCP.S4_5_3.cont`, `TAOCP.S4_5_3.cont_nil`, `TAOCP.S4_5_3.cont_single`, `TAOCP.S4_5_3.cont_cons_cons`

The first values are $K_2=x_1x_2+1$ and $K_3=x_1x_2x_3+x_1+x_3$, and they suggest a rule of Euler: $K_n(x_1,\dots,x_n)$ is the sum of all the products obtained from $x_1x_2\cdots x_n$ by striking out any number of disjoint pairs of neighbours $x_jx_{j+1}$. The number of terms is $F_{n+1}$, because a choice of struck pairs is a tiling of a row of $n$ cells by single cells and dominoes. The rule shows two things at once: all coefficients are $0$ or $1$, and every variable occurs, so $K_n$ increases in each variable. Exercise 4.5.3-32 states the same rule with Morse code sequences.

For $n=4$, $K_4(x_1,x_2,x_3,x_4)=x_1x_2x_3x_4+x_1x_2+x_1x_4+x_3x_4+1$ has five terms, and $F_5=5$. In numbers, $K_4(2,2,2,3)=2\cdot K_3(2,2,3)+K_2(2,3)=2\cdot17+7=41$, with $K_3(2,2,3)=12+2+3=17$.

*Proof of the rule.* Induction on $n$ with the recurrence: the terms of $K_n$ that keep $x_1$ come from $x_1K_{n-1}(x_2,\dots)$, and the terms that strike the pair $x_1x_2$ are $K_{n-2}(x_3,\dots)$. $\blacksquare$

The two definitions are linked by the following theorem, which says that a continued fraction is a ratio of continuants and records three identities used all through the section.

**Theorem C4.4.5.3.3 (continuants and continued fractions, TAOCP Eqs. 4.5.3-(5) to (9)).** For $n\ge1$: (a) $\mathrm{cf}(x_1,\dots,x_n)=K_{n-1}(x_2,\dots,x_n)/K_n(x_1,\dots,x_n)$. (b) $K_n(x_1,\dots,x_n)=K_n(x_n,\dots,x_1)$, and $K_n(x_1,\dots,x_n)=x_nK_{n-1}(x_1,\dots,x_{n-1})+K_{n-2}(x_1,\dots,x_{n-2})$ for $n\ge2$. (c) $K_n(x_1,\dots,x_n)K_n(x_2,\dots,x_{n+1})-K_{n+1}(x_1,\dots,x_{n+1})K_{n-1}(x_2,\dots,x_n)=(-1)^n$. (d) With $q_k=K_k(x_1,\dots,x_k)$: $\mathrm{cf}(x_1,\dots,x_n)=\frac1{q_0q_1}-\frac1{q_1q_2}+\cdots+\frac{(-1)^{n-1}}{q_{n-1}q_n}$.

Node: 4.5.3-(5) · Lean: `TAOCP.S4_5_3.cont_reverse`, `TAOCP.S4_5_3.cont_identity`, `TAOCP.S4_5_3.cont_cons_dropLast`

Part (b) says that the last variable can be added instead of the first. Part (c) says that when all $x_k$ are integers the numerator and denominator in (a) are coprime, since a common divisor divides $\pm1$. Part (d) writes the fraction as an alternating sum, and this gives the error bound in Definition C4.4.5.3.4 below.

For $x=(2,2,2,3)$, part (a) is $K_3(2,2,3)/K_4(2,2,2,3)=17/41$. Part (c) with $n=2$ and $(2,2,2)$ reads $K_2(2,2)K_2(2,2)-K_3(2,2,2)K_1(2)=5\cdot5-12\cdot2=1$. For part (d), $q_0,\dots,q_4=1,2,5,12,41$, and $\frac1{1\cdot2}-\frac1{2\cdot5}+\frac1{5\cdot12}-\frac1{12\cdot41}=\frac{17}{41}$.

*Proof.* The idea is induction on $n$ throughout, with (c) driving (d). (a) For $n=1$, $K_0()/K_1(x_1)=1/x_1$. For $n\ge2$, $\mathrm{cf}(x_1,\dots,x_n)=1/(x_1+K_{n-2}(x_3,\dots)/K_{n-1}(x_2,\dots))=K_{n-1}(x_2,\dots)/(x_1K_{n-1}(x_2,\dots)+K_{n-2}(x_3,\dots))$, which is the claim by Definition C4.4.5.3.2. (b) The set of terms of Euler's rule does not change if the variables are listed from the right, which gives the symmetry. Then the second form is the recurrence of the definition read on the reversed list. (c) Write $D_n(x_1,\dots,x_{n+1})$ for the left side. For $n=1$: $K_1(x_1)K_1(x_2)-K_2(x_1,x_2)K_0()=x_1x_2-(x_1x_2+1)=-1$. For $n\ge2$ expand $K_n(x_1,\dots,x_n)=x_1K_{n-1}(x_2,\dots,x_n)+K_{n-2}(x_3,\dots,x_n)$ and $K_{n+1}(x_1,\dots,x_{n+1})=x_1K_n(x_2,\dots,x_{n+1})+K_{n-1}(x_3,\dots,x_{n+1})$. The terms with the factor $x_1$ cancel in $D_n$, and what remains is $K_{n-2}(x_3,\dots,x_n)K_n(x_2,\dots,x_{n+1})-K_{n-1}(x_3,\dots,x_{n+1})K_{n-1}(x_2,\dots,x_n)$. This is $-D_{n-1}(x_2,\dots,x_{n+1})$. So $D_n=-D_{n-1}$ and $D_n=(-1)^n$. (d) By (a), $\mathrm{cf}(x_1,\dots,x_k)-\mathrm{cf}(x_1,\dots,x_{k-1})=\bigl(K_{k-1}(x_2,\dots,x_k)q_{k-1}-K_{k-2}(x_2,\dots,x_{k-1})q_k\bigr)/(q_{k-1}q_k)$, and the numerator is $D_{k-1}(x_1,\dots,x_k)=(-1)^{k-1}$ by (c). Also $\mathrm{cf}(x_1)=1/(q_0q_1)$. Adding the differences from $k=2$ to $n$ gives the alternating sum. $\blacksquare$

A real number has a continued fraction of its own, and the next definition produces its digits the way the decimal system does.

**Definition C4.4.5.3.4 (the regular continued fraction, TAOCP Eqs. 4.5.3-(10) to (12)).** For a real number $X$ with $0\le X<1$ put $X_0=X$. While $X_n\ne0$ define $A_{n+1}=\lfloor1/X_n\rfloor$ and $X_{n+1}=1/X_n-A_{n+1}$. The numbers $A_1,A_2,\dots$ are the partial quotients of $X$. The expansion stops at the first $n$ with $X_n=0$. Then: (a) every $A_k$ is a positive integer and $0\le X_k<1$; (b) $X=\mathrm{cf}(A_1,\dots,A_{n-1},A_n+X_n)$ for every $n$ for which $X_n$ is defined; (c) $\bigl|X-\mathrm{cf}(A_1,\dots,A_n)\bigr|\le1/\bigl(K_n(A_1,\dots,A_n)K_{n+1}(A_1,\dots,A_{n+1})\bigr)$, so an infinite expansion has the value $X=\lim_n\mathrm{cf}(A_1,\dots,A_n)$.

Node: 4.5.3-thm-expansion · Lean: not yet stated

The map $x\mapsto1/x-\lfloor1/x\rfloor$ plays the role that $x\mapsto10x-\lfloor10x\rfloor$ has for decimal digits. Part (c) says that the convergents approach $X$ fast: the error after $n$ steps is below $1/q_n^2$.

For $X=3/10$: $1/X=3.333\ldots$, so $A_1=3$ and $X_1=1/3$. Then $1/X_1=3$, $A_2=3$, $X_2=0$. So $3/10=\mathrm{cf}(3,3)$, and indeed $\mathrm{cf}(3,3)=1/(3+1/3)=3/10$. For $X=17/41$ the expansion is $\mathrm{cf}(2,2,2,3)$, the example of Definition C4.4.5.3.1: $1/X=41/17=2+7/17$, then $17/7=2+3/7$, then $7/3=2+1/3$, then $3=3+0$.

*Proof.* (a) $X_n<1$ gives $1/X_n>1$, so $A_{n+1}\ge1$, and the fractional part $X_{n+1}$ is in $[0,1)$. (b) By induction: $X=\mathrm{cf}(A_1+X_1)$ because $X_0=1/(A_1+X_1)$. If $X=\mathrm{cf}(A_1,\dots,A_{n-1},A_n+X_n)$ and $X_n\ne0$, replace $X_n$ by $1/(A_{n+1}+X_{n+1})$ to get the claim for $n+1$. (c) By (b), $X=\mathrm{cf}(A_1,\dots,A_n+X_n)=\mathrm{cf}(A_1,\dots,A_n,1/X_n)$. By Theorem C4.4.5.3.3(a) and (c), the difference with $\mathrm{cf}(A_1,\dots,A_n)$ is $\pm1/(K_n(A_1,\dots,A_n)K_{n+1}(A_1,\dots,A_n,1/X_n))$. Since $1/X_n\ge A_{n+1}$ and $K_{n+1}$ increases in its last variable, this is at most the bound shown. As $K_n\ge F_{n+1}$ the bound tends to $0$. $\blacksquare$

Now the two topics meet: the digits of $v/u$ are the quotients of Euclid's algorithm.

**Theorem C4.4.5.3.5 (Euclid's algorithm is the expansion, TAOCP Eqs. 4.5.3-(14) to (17)).** Let $u>v\ge0$ be integers, $d=\gcd(u,v)$, and let $A_1,\dots,A_n$ be the quotients $\lfloor U/V\rfloor$ of the $n$ division steps of Euclid's algorithm on $(u,v)$. Then $A_1,\dots,A_n$ are the partial quotients of $X=v/u$, the last one satisfies $A_n\ge2$ if $n\ge1$ and $v>0$, and $$u=K_n(A_1,\dots,A_n)\,d,\qquad v=K_{n-1}(A_2,\dots,A_n)\,d.$$ A rational number has a finite expansion and an irrational number an infinite one.

Node: 4.5.3-thm-euclid-cf · Lean: not yet stated

The step $(U,V)\to(V,U\bmod V)$ of Euclid's algorithm is the step $X_n=V_n/U_n\to X_{n+1}$ of the expansion, and both stop when the remainder is $0$. Take $u=78$ and $v=30$. Euclid's algorithm takes $4$ steps: $78=2\cdot30+18$, $30=1\cdot18+12$, $18=1\cdot12+6$, $12=2\cdot6+0$. The quotients are $2,1,1,2$ and $d=6$, so $30/78=\mathrm{cf}(2,1,1,2)=5/13$. The formula agrees: $K_4(2,1,1,2)=13$ and $K_3(1,1,2)=5$, and indeed $78=13\cdot6$ and $30=5\cdot6$.

*Proof.* The idea is to match the two processes step by step, and then to read off the numbers from Theorem C4.4.5.3.3. If $X_n=V_n/U_n\ne0$ then $A_{n+1}=\lfloor1/X_n\rfloor=\lfloor U_n/V_n\rfloor$ and $X_{n+1}=U_n/V_n-A_{n+1}=(U_n\bmod V_n)/V_n$. With $U_{n+1}=V_n$ and $V_{n+1}=U_n\bmod V_n$ the relation $X_{n+1}=V_{n+1}/U_{n+1}$ continues to hold. These are the numbers of Euclid's algorithm, so the quotients agree and the stopping times agree. If the last nonzero remainder $V_{n-1}$ is divided with the quotient $A_n$ and the remainder $0$, then $U_{n-1}>V_{n-1}$ forces $A_n\ge2$ (here $X_{n-1}<1$). By Theorem C4.4.5.3.3(a), $v/u=K_{n-1}(A_2,\dots,A_n)/K_n(A_1,\dots,A_n)$. The two continuants are coprime by (c) of that theorem, so the fraction is in lowest terms, and then $u/d$ and $v/d$ are these two continuants. Euclid's algorithm ends for all integers, so the expansion of a rational number ends. For irrational $X$ no $X_n$ is $0$, since $X_n=0$ would give $X=\mathrm{cf}(A_1,\dots,A_n)$ rational. $\blacksquare$

Since the continuant grows with its variables, the theorem gives the worst case at once.

**Theorem C4.4.5.3.6 (the worst case, TAOCP Theorem 4.5.3F).** Let $n\ge1$. Among the pairs of integers $u>v>0$ for which Euclid's algorithm needs exactly $n$ division steps, the smallest $u$ is $u=F_{n+2}$, and the pair is $(F_{n+2},F_{n+1})$.

Node: Theorem 4.5.3F · Lean: `TAOCP.S4_5_3.lame`, `TAOCP.S4_5_3.divSteps_fib`, `TAOCP.S4_5_3.isLeast_fib_dividend`, `TAOCP.S4_5_3.isLeast_fib_divisor`

The Fibonacci numbers are the worst inputs because every quotient is $1$, the smallest possible value, except the last, which must be at least $2$. For $n=5$, $F_7=13$, $F_6=8$, and Euclid's algorithm on $(13,8)$ has the quotients $1,1,1,1,2$ and $5$ steps. A search over all pairs with $u<60$ confirms the theorem for small $n$.

| $n$ | smallest $u$ | $v$ |
|---|---|---|
| 1 | 2 | 1 |
| 2 | 3 | 2 |
| 3 | 5 | 3 |
| 4 | 8 | 5 |
| 5 | 13 | 8 |
| 6 | 21 | 13 |

*Proof.* By Theorem C4.4.5.3.5, $u=K_n(A_1,\dots,A_n)\,d$ with positive integers $A_k$, $A_n\ge2$ and $d\ge1$. The continuant has nonnegative coefficients and contains every variable (Euler's rule), so it is smallest when all variables are as small as allowed: $A_1=\cdots=A_{n-1}=1$, $A_n=2$, and $d=1$. This choice is allowed, and the pair $(u,v)$ it gives needs $n$ steps. By form (b) of Theorem C4.4.5.3.3, read from the right, $K_n(1,\dots,1,2)=2K_{n-1}(1,\dots,1)+K_{n-2}(1,\dots,1)=2F_n+F_{n-1}=F_{n+2}$, since $K_m(1,\dots,1)=F_{m+1}$ by Euler's rule. In the same way $v=K_{n-1}(1,\dots,1,2)=F_{n+1}$. $\blacksquare$

A statement in terms of the size of the input is what an algorithm designer needs, and it is the same theorem turned around.

**Corollary C4.4.5.3.7 (the worst case in terms of $N$, TAOCP Corollary 4.5.3L).** If $0\le v<N$, Euclid's algorithm on $(u,v)$ needs at most $\log_\varphi\bigl((3-\varphi)N\bigr)$ division steps, where $\varphi=(1+\sqrt5)/2$. The bound is $2.078\ln N+0.672$ to three digits.

Node: Corollary 4.5.3L · Lean: `TAOCP.S4_5_3.divSteps_lt_logb`, `TAOCP.S4_5_3.divSteps_le_floor_logb`

The bound holds for all $u$, because only $v$ and $u\bmod v$ matter after the first step. For $N=100$ it is $\log_\varphi(1.382\cdot100)=10.24$, so at most $10$ steps. The pair $(144,89)$ has $v=89<100$ and needs exactly $10$ steps, with the quotients $1,1,1,1,1,1,1,1,1,2$, so the bound $10$ is reached. A search over all $v<100$ and $u<300$ gives the maximum $10$.

*Proof.* Let $n\ge1$ be the number of steps. After the first step the pair is $(v,r)$ with $r=u\bmod v<v$, and it needs $n-1$ steps. By Theorem C4.4.5.3.6, $v\ge F_{n+1}$ (for $n=1$ this says $v\ge1$). Since $v<N$ it follows that $F_{n+1}\le N-1$. Now $F_m$ is the integer nearest to $\varphi^m/\sqrt5$, so $\varphi^{n+1}/\sqrt5<F_{n+1}+\tfrac12<N$. Hence $\varphi^n<(\sqrt5/\varphi)N=(3-\varphi)N$, because $\sqrt5/\varphi=3-\varphi$. Take $\log_\varphi$. For $n=0$ the bound holds since $(3-\varphi)N>1$. The numbers: $1/\ln\varphi=2.0781$ and $\log_\varphi(3-\varphi)=0.6723$. $\blacksquare$

The average case needs a model of random inputs, and the first model one thinks of fails.

**Lemma C4.4.5.3.8 (Floyd's model is wrong, TAOCP Eqs. 4.5.3-(18) to (21)).** Let $T(m,n)$ count the division steps, with $T(m,0)=0$ and $T(m,n)=1+T(n,m\bmod n)$ for $n\ge1$, and let $T_n=\frac1n\sum_{0\le k<n}T(k,n)$. The model $T_n\approx1+\frac1n(T_0+\cdots+T_{n-1})$ gives the harmonic numbers $H_n$. The model overestimates, because $\frac1n\sum_{1\le k\le n}(n\bmod k)=(1-\pi^2/12)n+O(\log n)\approx0.1775\,n$ and not $n/4$.

Node: 4.5.3-(21) · Lean: not yet stated

Floyd's idea is that $n$ is a random residue modulo $k$ for every smaller $k$. The recurrence then has a short solution, which grows as $\ln n$; that is too fast, and the reason is that the mean of $n\bmod k$ is below $k/2$, since many values of $k$ divide $n$ into only a few parts.

For $n=12$ the values $T(k,12)$ for $k=0,\dots,11$ are $1,2,2,2,2,4,2,5,3,3,3,3$, with sum $32$ and $T_{12}=8/3$. The model $S_n=H_n$ gives $H_{12}=3.10$. Also $\tau_{12}=3.5$ (the units $k=1,5,7,11$ have $T=2,4,5,3$).

*Proof.* The model reads $S_0=0$ and $S_n=1+\frac1n(S_0+\cdots+S_{n-1})$. Then $S_{n+1}=1+\frac1{n+1}(n(S_n-1)+S_n)=S_n+\frac1{n+1}$, so $S_n=H_n$. For the mean of the remainders write $n\bmod k=n-k\lfloor n/k\rfloor$, so $\sum_{k\le n}(n\bmod k)=n^2-\sum_{k\le n}k\lfloor n/k\rfloor$. Count the pairs $(k,q)$ with $kq\le n$ by $q$: $\sum_{k\le n}k\lfloor n/k\rfloor=\sum_{q\le n}\tfrac12\lfloor n/q\rfloor(\lfloor n/q\rfloor+1)$. Now $\lfloor n/q\rfloor^2=n^2/q^2+O(n/q)$ and $\sum_q\lfloor n/q\rfloor=O(n\log n)$, so the sum is $\tfrac12n^2\sum_q q^{-2}+O(n\log n)=\frac{\pi^2}{12}n^2+O(n\log n)$ (Section 1.2.7). Divide by $n$. $\blacksquare$

A better model lets the starting number be a random real, so that the remainders have a distribution that can be computed.

**Definition C4.4.5.3.9 (the continuous model and the operator $S$, TAOCP Eqs. 4.5.3-(22) to (28)).** Let $X=X_0$ be uniform on $[0,1)$, and let $F_n(x)=\Pr(X_n\le x)$ for $0\le x\le1$. Then $F_0(x)=x$ and $F_{n+1}=SF_n$, where for a function $G$ on $[0,1]$ $$SG(x)=\sum_{k\ge1}\Bigl(G\bigl(\tfrac1k\bigr)-G\bigl(\tfrac1{k+x}\bigr)\Bigr).$$ So $F_n=S^nF_0$. A limit $F=\lim F_n$, if it exists, satisfies $F=SF$.

Node: 4.5.3-(24) · Lean: not yet stated

The event $X_{n+1}\le x$ means that $1/X_n$ lies in one of the intervals $[k,k+x]$, that is $1/(k+x)\le X_n\le1/k$, and the probability is the sum of $F_n(1/k)-F_n(1/(k+x))$ over $k\ge1$. The operator is linear, and it maps functions with a bounded derivative to such functions. The function $F(x)=\log_b(1+x)$ satisfies $F=SF$ for every base $b>1$ (Exercise 4.5.3-19), and $F(1)=1$ selects $b=2$. Gauss began to study the problem in 1799, and in a letter to Laplace of 1812 he stated the limit $\lg(1+x)$ and wrote that he could not bound the error.

Take $x=\tfrac13$. Then $F_0(\tfrac13)=0.33333$. Next $F_1(x)=\sum_k(1/k-1/(k+x))=H_x$, the harmonic number of real argument, and $F_1(\tfrac13)=H_{1/3}=3-\frac{\pi}{2\sqrt3}-\frac32\ln3=0.44518$. A numerical sum of the series $F_2(\tfrac13)=\sum_k(H_{1/k}-H_{1/(k+1/3)})$ gives $0.40650$, and the limit is $\lg\tfrac43=0.41504$. The errors are $+0.03014$ and $-0.00854$. They alternate in sign and their ratio is about $-0.283$, which anticipates the constant $\lambda$ below.

*Proof.* By definition. The formula for $SG$ is the sum of the probabilities of the disjoint events "$\lfloor1/X_n\rfloor=k$ and the fractional part is at most $x$". $\blacksquare$

The example already shows the error shrinking and alternating in sign. The next theorem proves it with explicit constants.

**Theorem C4.4.5.3.10 (Gauss, Kuzmin, Lévy, Wirsing, TAOCP Theorem 4.5.3W).** Let $0\le x\le1$, $n\ge0$ and $E_n(x)=(-1)^{n+1}\bigl(F_n(x)-\lg(1+x)\bigr)$. Then $$\tfrac5{16}\,5^{-n}\ln(1+x)\ln\tfrac2{1+x}\;\le\;E_n(x)\;\le\;\tfrac85\,2^{-n}\ln(1+x)\ln\tfrac2{1+x}.$$ So the error alternates in sign, and since $\ln(1+x)\ln\frac2{1+x}\le\frac14(\ln2)^2$, it satisfies $|F_n(x)-\lg(1+x)|\le\tfrac25(\ln2)^2\,2^{-n}$. In particular $F_n(x)=\lg(1+x)+O(2^{-n})$.

Node: Theorem 4.5.3W · Lean: not yet stated

After a few steps the remainder $X_n$ of a random real number has almost exactly the density $1/((1+x)\ln2)$ on $[0,1]$, and the error shrinks at least by the factor $2$ per step. Wirsing found the exact rate $\lambda=0.30366\,30028\,98732\ldots$: $F_n(x)=\lg(1+x)+(-\lambda)^n\Psi(x)+O((\lambda-0.031)^n)$ with an explicit function $\Psi$, and Babenko found the full expansion with eigenvalues $\lambda_j$ ($\lambda_2=-\lambda$, $\lambda_3\approx0.10088$, $\lambda_4\approx-0.03550$). These stronger results are quoted here without proof.

The uniform bound $\tfrac25(\ln2)^2\,2^{-n}$ for $n=1,2,3$ is $0.0961$, $0.0480$, $0.0240$. At $x=\tfrac13$ the factor $\ln\tfrac43\ln\tfrac32$ is $0.11664$. For $n=1$ the theorem puts $F_1(\tfrac13)-\lg\tfrac43$ between $0.0073$ and $0.0933$, and the value is $+0.03014$. For $n=2$ it puts $F_2(\tfrac13)-\lg\tfrac43$ between $-0.0467$ and $-0.0015$, and the value is $-0.00854$.

*Proof.* The idea is to differentiate twice, so that the error function is controlled by a positive operator $U$ that shrinks a fixed test function by a factor between $\tfrac15$ and $\tfrac12$, and then to integrate back.

Step 1 (derivatives). If $G$ has a bounded derivative, then $(SG)'(x)=\sum_k(k+x)^{-2}G'(1/(k+x))$ (differentiate term by term; the series of derivatives converges uniformly). Put $g(x)=(1+x)G'(x)$ and $h(x)=(1+x)(SG)'(x)$. A direct computation gives $h=Tg$ with $Tg(x)=\sum_{k\ge1}\bigl(\frac k{k+1+x}-\frac{k-1}{k+x}\bigr)g\bigl(\frac1{k+x}\bigr)$. Differentiating once more gives $(Tg)'=-U(g')$, where $U\phi(x)=\sum_{k\ge1}\Bigl[\frac k{(k+1+x)^2}\int_{1/(k+1+x)}^{1/(k+x)}\phi(t)\,dt+\frac{1+x}{(k+x)^3(k+1+x)}\phi\bigl(\frac1{k+x}\bigr)\Bigr]$. Every term of $U\phi$ is nonnegative when $\phi\ge0$, so $U$ is a positive operator: $\phi_1\le\phi_2$ implies $U\phi_1\le U\phi_2$.

Step 2 (the error function). Write $F_n(x)=\lg(1+x)+R_n(\lg(1+x))$ and $f_n(x)=(1+x)F_n'(x)$. The term $\lg(1+x)$ is a fixed point of $S$, so it drops out in the derivatives. This gives $f_{n+1}=Tf_n$, $f_n'=(-1)^nU^nf_0'$, and $f_n'(x)=R_n''(\lg(1+x))/((\ln2)^2(1+x))$. Since $f_0=1+x$ and $f_0'=1$, it follows that $(-1)^nR_n''(\lg(1+x))=(1+x)(\ln2)^2U^n\chi(x)$ with $\chi(x)=1$.

Step 3 (a function that $U$ can handle). If $Tg(x)=1/(1+x)$ then $g(x)=1+x-1/(1+x)$, and for $\phi=g'=1+1/(1+x)^2$ one finds $U\phi(x)=-(Tg)'(x)=1/(1+x)^2$. On $[0,1]$ the ratio $\phi/U\phi=(1+x)^2+1$ lies between $2$ and $5$, so $\tfrac15\phi\le U\phi\le\tfrac12\phi$. By positivity, induction gives $5^{-n}\phi\le U^n\phi\le2^{-n}\phi$. Also $\tfrac54\chi\le\phi\le2\chi$ on $[0,1]$, so $U^n\chi\le\tfrac45U^n\phi\le\tfrac85 2^{-n}\chi$ and $U^n\chi\ge\tfrac12U^n\phi\ge\tfrac58 5^{-n}\chi$. With $1\le1+x\le2$ this gives
$$\tfrac58(\ln2)^2\,5^{-n}\le(-1)^nR_n''(t)\le\tfrac{16}5(\ln2)^2\,2^{-n},\qquad0\le t\le1.$$

Step 4 (from $R_n''$ to $R_n$). Since $F_n(0)=0$ and $F_n(1)=1$, the function $R_n$ has $R_n(0)=R_n(1)=0$. The interpolation formula for a function with these two zeros gives $R_n(t)=-\tfrac12t(1-t)R_n''(\xi)$ for some $\xi\in[0,1]$ that depends on $t$. So $(-1)^{n+1}R_n(t)=\tfrac12t(1-t)\,(-1)^nR_n''(\xi)$ lies between $\tfrac5{16}(\ln2)^2\,5^{-n}t(1-t)$ and $\tfrac85(\ln2)^2\,2^{-n}t(1-t)$. Put $t=\lg(1+x)$. Then $R_n(t)=F_n(x)-\lg(1+x)$ and $(\ln2)^2t(1-t)=\ln(1+x)\bigl(\ln2-\ln(1+x)\bigr)=\ln(1+x)\ln\frac2{1+x}$, which gives the two bounds. The maximum of $t(1-t)$ is $\frac14$, which gives the uniform bound $\tfrac14\cdot\tfrac85(\ln2)^2\,2^{-n}=\tfrac25(\ln2)^2\,2^{-n}$. $\blacksquare$

Euclid's algorithm runs on rational numbers, which are a null set for a real random variable, so the theorem does not apply to it directly. A lemma of measure theory bridges the gap.

**Lemma C4.4.5.3.11 (from the real line to fractions, TAOCP Lemma 4.5.3M).** Let $I_1,I_2,\dots,J_1,J_2,\dots$ be pairwise disjoint intervals in $[0,1)$. Put $I=\bigcup I_k$, $J=\bigcup J_k$ and $K=[0,1]\setminus(I\cup J)$, and assume that $K$ has measure zero. Let $P_n=\{0/n,1/n,\dots,(n-1)/n\}$. Then $\lim_{n\to\infty}|I\cap P_n|/n=\mu(I)$, where $\mu(I)=\sum_k\mathrm{length}(I_k)$.

Node: Lemma 4.5.3M · Lean: not yet stated

The lemma says that a union of intervals whose complement has measure zero is approximated by the grid points, and Exercise 4.5.3-25 shows that the hypotheses cannot be dropped. Take $I=(\tfrac12,1)$ and $J=[0,\tfrac12]$, so that $K$ is the point $1$. Then $|I\cap P_n|/n\to\tfrac12=\mu(I)$. For $n=12$ the grid points $7/12,\dots,11/12$ lie in $I$, so the fraction is $5/12=0.4167$, and for $n=10000$ it is $0.4999$.

*Proof.* The idea is that an interval of length $\ell$ holds $n\ell$ grid points up to an error of $1$, so finitely many intervals cost a bounded error, and the rest has small measure. An interval of length $\ell$ contains between $n\ell-1$ and $n\ell+1$ points of $P_n$. Let $\epsilon>0$. Choose $N$ so that $\mu(I_N)+\mu(J_N)\ge1-\epsilon$, where $I_N=\bigcup_{k\le N}I_k$ and $J_N$ is defined in the same way, and let $K_N$ be the rest of $[0,1]$. Put $r_n=|I_N\cap P_n|$, $s_n=|J_N\cap P_n|$, $t_n=|K_N\cap P_n|$, so that $r_n+s_n+t_n=n$. Each of the $N$ intervals of $I_N$ gives an error of at most $1$, so $|r_n-n\mu(I_N)|\le N$, and in the same way for $s_n$. Since $I_N\subseteq I\subseteq I_N\cup K_N$, it follows that $r_n\le|I\cap P_n|\le r_n+t_n=n-s_n$. So $\mu(I)-N/n-\epsilon\le\mu(I_N)-N/n\le r_n/n\le|I\cap P_n|/n\le1-s_n/n\le1-\mu(J_N)+N/n\le\mu(I)+N/n+\epsilon$. The last step uses $1-\mu(J_N)\le\mu(I_N)+\epsilon\le\mu(I)+\epsilon$. Let $n\to\infty$ and then $\epsilon\to0$. $\blacksquare$

With the lemma in hand the law of the quotients for integers follows from the law for reals.

**Theorem C4.4.5.3.12 (the distribution of the quotients, TAOCP Theorem 4.5.3E).** Let $p_k(a,n)$ denote the probability that quotient number $k+1$ of Euclid's algorithm equals $a$, when $u=n$ and $v$ is uniform on $\{0,\dots,n-1\}$. Then $\lim_{n\to\infty}p_k(a,n)=F_k(1/a)-F_k(1/(a+1))$. In particular $\lim_{n\to\infty}p_k(a,n)=\lg\frac{(a+1)^2}{a(a+2)}+O(2^{-k})$.

Node: Theorem 4.5.3E · Lean: not yet stated

This is the law of the quotients. The probability of $1$ is $\lg\tfrac43=41.504$ percent, and the probabilities of $2,3,4$ are $16.993$, $9.311$, $5.889$ percent. The proof covers the $(k+1)$st quotient for each fixed $k$ as $n$ grows, not the quotients near the end of an expansion, and those do behave differently: the very last quotient is never $1$.

For $k=0$ the limit is $F_0(1)-F_0(\tfrac12)=\tfrac12$: for $n=1000$ the fraction of the $v$ in $0\le v<1000$ with $\lfloor n/v\rfloor=1$ is $499/1000$. For $k=1$ the limit is $1-F_1(\tfrac12)=1-0.6137=0.3863$ for the second quotient $A_2=1$, and for $n=20011$ the fraction of $v$ with $A_2=1$ is $0.3858$. For a small denominator the count is rougher. The expansions of $1/31,\dots,30/31$ have $101$ quotients in all: $36$ equal $1$ ($0.356$), $26$ equal $2$ ($0.257$), $10$ equal $3$, $8$ equal $4$, $4$ equal $5$, and the other $17$ are larger than $5$. The numbers differ from the limit law because $n=31$ is small, and because the last quotients are in the count.

*Proof.* The idea is to apply Lemma C4.4.5.3.11 to the sets of reals with $A_{k+1}=a$ and $A_{k+1}\ne a$. The set $I$ of the $X\in[0,1)$ with $A_{k+1}=a$ is a union of disjoint intervals (each interval is a set of $X$ with a given prefix $A_1,\dots,A_k$ and then $a$). The set $J$ of $X$ with $A_{k+1}\ne a$ is also a union of disjoint intervals. The set $K$ of the $X$ for which $A_{k+1}$ is undefined, the rationals with an expansion that is too short, is countable, so it has measure zero. Lemma C4.4.5.3.11 gives $\lim|I\cap P_n|/n=\mu(I)$. The set $P_n$ is the set of the fractions $v/n$, and $I\cap P_n$ is the set of the $v$ with $A_{k+1}=a$, so the left side is $p_k(a,n)$. By definition of $F_k$, $\mu(I)=\Pr(1/(a+1)<X_k\le1/a)=F_k(1/a)-F_k(1/(a+1))$. For the last statement apply Theorem C4.4.5.3.10, and $\lg(1+1/a)-\lg(1+1/(a+1))=\lg\frac{(a+1)^2}{a(a+2)}$. $\blacksquare$

The law of the quotients gives the average number of steps, once one sees how to turn a count of steps into a sum of logarithms.

**Theorem C4.4.5.3.13 (the average number of division steps, TAOCP Eqs. 4.5.3-(48) to (62)).** Let $\tau_n=\frac1{\varphi(n)}\sum_{0\le m<n,\ m\perp n}T(m,n)$ be the average number of steps for $v=n$ and $u$ coprime to $n$. Then: (a) $T_n=\frac1n\sum_{d\mid n}\varphi(d)\tau_d$. (b) If $U=N$ and $V=m<N$ are coprime and Euclid's algorithm takes $t$ steps, then $X_0X_1\cdots X_{t-1}=1/N$. (c) For a uniform random real $X_0$ the mean of $\ln X_n$ tends to $-\pi^2/(12\ln2)$ at the rate $O(2^{-n})$. (d) (Heilbronn, Porter; quoted.) $\tau_n=\frac{12\ln2}{\pi^2}\ln n+C+O(n^{-1/6+\epsilon})$ with $C=1.46707\,80794\ldots$, and $T_n=\frac{12\ln2}{\pi^2}\Bigl(\ln n-\sum_{d\mid n}\frac{\Lambda(d)}d\Bigr)+C+O(\ldots)$, where $\Lambda(p^r)=\ln p$ for a prime $p$ and $r\ge1$ and $\Lambda(n)=0$ otherwise.

Node: 4.5.3-(54) · Lean: not yet stated

Part (a) removes the effect of the gcd: $\gcd(u,n)=d$ means that Euclid's algorithm acts as on $(u/d,n/d)$. In part (d) the divisors of $n$ enter $T_n$ through the sum $\sum_{d\mid n}\Lambda(d)/d$, while $\tau_n$ has no such term and follows a straight line in $\ln n$. Parts (b) and (c) give the constant: if each $\ln X_k$ has mean $-\pi^2/(12\ln2)$ then $t\cdot\pi^2/(12\ln2)\approx\ln N$. This is a plan rather than a proof, since the $X_k$ with $k$ near $t$ are not covered by Theorem C4.4.5.3.10, and the proofs of part (d) work with integers throughout (Exercises 4.5.3-33 and 4.5.3-34) and are not given here. The constant $12\ln2/\pi^2$ is $0.842766$, so $T\approx0.843\ln n\approx1.94\log_{10}n$. For two random numbers below $N$ the average is $0.842766\ln N+0.0653$ (Norton), which explains the empirical constant $0.06$ of Eq. 4.5.3-(59).

For (a) take $n=12$: $\tau_1=1$, $\tau_2=2$, $\tau_3=\tau_4=\tau_6=2.5$, $\tau_{12}=3.5$ and $\varphi=1,1,2,2,2,4$. Then $\frac1{12}(1+2+5+5+5+14)=32/12=8/3=T_{12}$. For (d) take $n=84=2^2\cdot3\cdot7$: among the $12$ divisors only the prime powers $2,3,4,7$ contribute, and $\sum\Lambda(d)/d=\frac{\ln2}2+\frac{\ln3}3+\frac{\ln2}4+\frac{\ln7}7=1.1641$. The estimate is $0.8428(4.4308-1.1641)+1.467=4.22$. Exactly $T_{84}=356/84=4.238$, and $\tau_{84}=132/24=5.5$, well above $T_{84}$ because $84$ has many small divisors. The values of $\tau$ in the table below follow the line $0.8428\ln n+1.467$.

| $n$ | $\tau_n$ (exact) | $0.8428\ln n+1.467$ |
|---|---|---|
| 200 | 5.900 | 5.932 |
| 2000 | 7.920 | 7.873 |
| 20000 | 9.815 | 9.814 |

*Proof of (a) to (c).* (a) Split the $k$ in $0\le k<n$ by $d=\gcd(k,n)$ (with $\gcd(0,n)=n$). For $d\mid n$ there are $\varphi(n/d)$ values of $k$ with $\gcd(k,n)=d$, and for them $T(k,n)=T(k/d,n/d)$ since the quotients are the same. So $nT_n=\sum_{d\mid n}\varphi(n/d)\tau_{n/d}$, the same sum as in (a) after $d\to n/d$. For $n=1$ the residue $k=0$ has $T(0,1)=1$ and $\tau_1=1$. (b) By Equation (15) of the section $U_{k+1}=V_k$, so $\prod_{k<t}V_k/U_k=V_{t-1}/U_0$ telescopes. Since $\gcd=1$ the last nonzero remainder is $V_{t-1}=1$ and $U_0=N$. (c) Using $F_n'(x)=f_n(x)/(1+x)$ and $f_n=1/\ln2+O(2^{-n})$ (Exercise 4.5.3-23), the mean of $\ln X_n$ is $\int_0^1\ln x\,F_n'(x)\,dx=\frac1{\ln2}\int_0^1\frac{\ln x}{1+x}dx+O(2^{-n})$. The integral is $\int_0^1\frac{\ln x}{1+x}dx=\sum_{k\ge0}(-1)^k\int_0^1x^k\ln x\,dx=-\sum_{k\ge1}\frac{(-1)^{k-1}}{k^2}=-\frac{\pi^2}{12}$. So the mean is $-\pi^2/(12\ln2)$. $\blacksquare$

### Algorithms and programs

The expansion of a fraction is computed by Euclid's algorithm itself, with a little extra bookkeeping.

**Algorithm C4.4.5.3.14 (the continued fraction of a fraction, TAOCP Eqs. 4.5.3-(10), (14), (15)).** Input: integers $u>v\ge0$. Output: the list $A_1,\dots,A_n$ of partial quotients of $v/u$, the continuants $q_0,\dots,q_n$ and the numerators $p_0,\dots,p_n$ of the convergents $\mathrm{cf}(A_1,\dots,A_k)=p_k/q_k$.

Node: 4.5.3-alg-cf · Lean: `GenContFract.of`, `GenContFract.terminates_iff_rat`, from Mathlib

The algorithm runs Euclid's algorithm and keeps the quotients. It computes the continuants by the recurrence of form (b) in Theorem C4.4.5.3.3, which adds one variable at the right, so that the convergents come out in the order $k=1,2,\dots$.

```text
(U, V) <- (u, v);  k <- 0
(q_prev, q) <- (0, 1)        # K_{-1}, K_0 by convention: q_{-1}=0
(p_prev, p) <- (1, 0)        # numerators: p_{-1}=1, p_0=0
while V != 0:
    a <- floor(U / V);  k <- k + 1
    output a
    (q_prev, q) <- (q, a*q + q_prev)       # q_k = a_k q_{k-1} + q_{k-2}
    (p_prev, p) <- (p, a*p + p_prev)       # p_k = K_{k-1}(a_2..a_k)
    (U, V) <- (V, U mod V)
return the list of a, and (p, q)
```

On $u=41$ and $v=17$, the fraction of the earlier examples, the table shows the convergents closing in on $17/41$.

| $k$ | $U$ | $V$ | $a=\lfloor U/V\rfloor$ | $q_k$ | $p_k$ | convergent $p_k/q_k$ |
|---|---|---|---|---|---|---|
| 0 | 41 | 17 | | 1 | 0 | 0 |
| 1 | 41 | 17 | 2 | 2 | 1 | 1/2 |
| 2 | 17 | 7 | 2 | 5 | 2 | 2/5 |
| 3 | 7 | 3 | 2 | 12 | 5 | 5/12 |
| 4 | 3 | 1 | 3 | 41 | 17 | 17/41 |

The loop stops when $(U,V)=(1,0)$. The quotients are $2,2,2,3$, the last $q_4=41=u$ and $p_4=17=v$, as in Theorem C4.4.5.3.5, and the convergents alternate around $17/41=0.41463$: they are $0.5$, $0.4$, $0.41667$, $0.41463$.

The invariant after $k$ passes is $q_k=K_k(A_1,\dots,A_k)$ and $p_k=K_{k-1}(A_2,\dots,A_k)$ with $p_k/q_k=\mathrm{cf}(A_1,\dots,A_k)$, and $(U,V)=(U_k,V_k)$ of Equation (15) of the section. At the start $q_0=1$, $q_{-1}=0$, $p_0=0$, $p_{-1}=1$. A pass applies form (b) of Theorem C4.4.5.3.3 to $q$, and the same recurrence to $p$; this is right because $p_k=K_{k-1}(A_2,\dots,A_k)$ is a continuant of the list $A_2,\dots,A_k$, which form (b) also extends at the right, and the starting values $p_{-1}=1$, $p_0=0$ give $p_1=1=K_0()$ and $p_2=A_2=K_1(A_2)$. The loop ends because Euclid's algorithm ends. At the end $p_n/q_n=v/u$ with $\gcd(p_n,q_n)=1$ by Theorem C4.4.5.3.3(c), so $(q_n,p_n)=(u,v)/d$ with $d=\gcd(u,v)$. In the run $d=1$.

The cost is the $T$ divisions of Euclid's algorithm plus $2T$ multiplications and additions of numbers that do not exceed $u$.

**Example C4.4.5.3.15 (one denominator from expansion to count, added by C4).** The fractions with denominator $31$ and the facts of Theorems C4.4.5.3.3 and C4.4.5.3.5 on them.

Node: 4.5.3-ex-hand-run · Lean: not yet stated

One fraction is enough to see the theorems at work together. Euclid's algorithm on $u=31$, $v=12$ reads $31=2\cdot12+7$, $12=1\cdot7+5$, $7=1\cdot5+2$, $5=2\cdot2+1$, $2=2\cdot1+0$. The quotients are $2,1,1,2,2$ and $T=5$, so $12/31=\mathrm{cf}(2,1,1,2,2)$. The continuants are $K_5(2,1,1,2,2)=31$ and $K_4(1,1,2,2)=12$, as Theorem C4.4.5.3.5 says with $d=1$.

For the complement, $1-12/31=19/31$, and $\mathrm{cf}(1,1,1,1,2,2)=19/31$. This is the rule $1-\mathrm{cf}(x_1,\dots,x_n)=\mathrm{cf}(1,x_1-1,x_2,\dots,x_n)$ with $x_1=2$ (Exercise 4.5.3-9(d)).

For the mirror image, the reversed list $(2,2,1,1,2)$ is the expansion of $13/31$, since $K_4(2,1,1,2)=13$ and $K_5(2,2,1,1,2)=K_5(2,1,1,2,2)=31$ by the symmetry of continuants. The product is $12\cdot13=156=5\cdot31+1$. Both fractions are below $\tfrac12$, and Exercise 4.5.3-26 asks for the general fact: the expansions of the fractions $k/n$ with $1\le k\le n/2$ form a set that is closed under reversal. The restriction is needed. For $k>n/2$ the first quotient is $1$, and the reversed list ends in $1$, which no regular expansion does. For example $19/31=\mathrm{cf}(1,1,1,1,2,2)$, and the list $(2,2,1,1,1,1)$ is not an expansion.

For the count, take $v=31$ and $u=12$. The algorithm first divides $12$ by $31$ (quotient $0$), so $T(12,31)=1+T(31,12)=6$.

### The exercises

Exercises 4.5.3-2 to 4.5.3-9 are the place to start: they are about continuants, their symmetries, the convergence of infinite continued fractions and the uniqueness of the expansion, and they prepare Theorem C4.4.5.3.3. Exercises 4.5.3-10 to 4.5.3-18, 4.5.3-41, 4.5.3-42 and 4.5.3-47 study the expansions of reals: quadratic irrationals, Lagrange's method, doubling, Gosper's online algorithm, the series of Euler for $\tanh$ and $e$, best approximations, and the partial quotients of Euler's constant $\gamma$. Exercises 4.5.3-19 to 4.5.3-25 are on the distribution of the remainders and Lemma C4.4.5.3.11, and Exercises 4.5.3-26 to 4.5.3-29 and 4.5.3-33 to 4.5.3-35 on the counts for the fractions $k/n$, with the proof of Heilbronn. Exercises 4.5.3-1 and 4.5.3-30 to 4.5.3-31 concern programs and variants of Euclid's algorithm: a test for the quotient $1$, and the nearest-integer remainder with its worst case. Exercises 4.5.3-32 and 4.5.3-36 to 4.5.3-40 treat Morse code, the gcd of many numbers, the orders of the arguments of a continuant, a lower bound for the worst case, batting averages and the tree of Stern and Brocot. Exercises 4.5.3-48 to 4.5.3-51 treat the vectors of the extended algorithm, the least $n$ with $\alpha n\bmod1$ in a given interval, and rational reconstruction. Exercises 4.5.3-43 and 4.5.3-44 deal with the slash numbers of Section 4.5.1, and Exercises 4.5.3-45 and 4.5.3-46 with the bit complexity.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.5.3-1 | 20 | ▶ | K7 | not yet stated | X2, Exercise 4.5.3-1 |
| 4.5.3-2 | 21 | M | K3 | `TAOCP.S4_5_3.Ex2.solved` | X2, Exercise 4.5.3-2 |
| 4.5.3-3 | 21 | M | K3 | `TAOCP.S4_5_3.Ex3.statement` | X2, Exercise 4.5.3-3 |
| 4.5.3-4 | 20 | M | K1 | `TAOCP.S4_5_3.Ex4.solved` | X2, Exercise 4.5.3-4 |
| 4.5.3-5 | 25 | HM | K1 | not yet stated | X2, Exercise 4.5.3-5 |
| 4.5.3-6 | 23 | M | K1 | not yet stated | X2, Exercise 4.5.3-6 |
| 4.5.3-7 | 26 | M | K3 | not yet stated | X2, Exercise 4.5.3-7 |
| 4.5.3-8 | 20 | M | K1 | not yet stated | X2, Exercise 4.5.3-8 |
| 4.5.3-9 | 21 | M | K1 | not yet stated | X2, Exercise 4.5.3-9 |
| 4.5.3-10 | 28 | M | K1 | not yet stated | X2, Exercise 4.5.3-10 |
| 4.5.3-11 | 30 | M | K1 | not yet stated | X2, Exercise 4.5.3-11 |
| 4.5.3-12 | 30 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.3-12 |
| 4.5.3-13 | 40 | M | K6 | not yet stated | X2, Exercise 4.5.3-13 |
| 4.5.3-14 | 22 | M | K1 | not yet stated | X2, Exercise 4.5.3-14 |
| 4.5.3-15 | 31 | ▶ M | K5 | not yet stated | X2, Exercise 4.5.3-15 |
| 4.5.3-16 | 30 | HM | K1 | not yet stated | X2, Exercise 4.5.3-16 |
| 4.5.3-17 | 23 | ▶ M | K3 | not yet stated | X2, Exercise 4.5.3-17 |
| 4.5.3-18 | 25 | M | K1 | not yet stated | X2, Exercise 4.5.3-18 |
| 4.5.3-19 | 20 | M | K1 | not yet stated | X2, Exercise 4.5.3-19 |
| 4.5.3-20 | 20 | HM | K1 | not yet stated | X2, Exercise 4.5.3-20 |
| 4.5.3-21 | 29 | HM | K1 | not yet stated | X2, Exercise 4.5.3-21 |
| 4.5.3-22 | 46 | HM | K9 | not yet stated | X2, Exercise 4.5.3-22 |
| 4.5.3-23 | 23 | HM | K1 | not yet stated | X2, Exercise 4.5.3-23 |
| 4.5.3-24 | 22 | M | K3 | not yet stated | X2, Exercise 4.5.3-24 |
| 4.5.3-25 | 25 | HM | K3 | not yet stated | X2, Exercise 4.5.3-25 |
| 4.5.3-26 | 23 | M | K1 | not yet stated | not yet written |
| 4.5.3-27 | 21 | M | K1 | not yet stated | not yet written |
| 4.5.3-28 | 23 | M | K1 | `TAOCP.S4_5_3.Ex28.solved` | not yet written |
| 4.5.3-29 | 23 | M | K1 | not yet stated | not yet written |
| 4.5.3-30 | 32 | ▶ HM | K7 | not yet stated | not yet written |
| 4.5.3-31 | 35 | ▶ M | K7 | not yet stated | not yet written |
| 4.5.3-32 | 20 |  | K1 | `TAOCP.S4_5_3.Ex32.solved` | not yet written |
| 4.5.3-33 | 32 | M | K1 | not yet stated | not yet written |
| 4.5.3-34 | 40 | HM | K1 | not yet stated | not yet written |
| 4.5.3-35 | 41 | HM | K7 | not yet stated | not yet written |
| 4.5.3-36 | 25 | M | K3 | not yet stated | not yet written |
| 4.5.3-37 | 38 | M | K1 | not yet stated | not yet written |
| 4.5.3-38 | 25 | M | K1 | not yet stated | not yet written |
| 4.5.3-39 | 25 | ▶ M | K3 | `TAOCP.S4_5_3.Ex39.solved` | not yet written |
| 4.5.3-40 | 28 | ▶ M | K1 | not yet stated | not yet written |
| 4.5.3-41 | 40 | M | K9 | not yet stated | not yet written |
| 4.5.3-42 | 30 | M | K1 | not yet stated | not yet written |
| 4.5.3-43 | 30 | M | K1 | not yet stated | not yet written |
| 4.5.3-44 | 25 | M | K1 | not yet stated | not yet written |
| 4.5.3-45 | 25 | M | K7 | not yet stated | not yet written |
| 4.5.3-46 | 43 | M | K9 | not yet stated | not yet written |
| 4.5.3-47 | 40 | M | K5 | not yet stated | not yet written |
| 4.5.3-48 | 21 | M | K1 | not yet stated | not yet written |
| 4.5.3-49 | 33 | M | K1 | not yet stated | not yet written |
| 4.5.3-50 | 25 | ▶ M | K5 | not yet stated | not yet written |
| 4.5.3-51 | 30 | ▶ M | K1 | not yet stated | not yet written |

### Lean

The Lean file for this section works in the natural numbers for the step counts and in an arbitrary commutative ring for the continuants. It proves Lamé's theorem, the exact Fibonacci case, and the two halves of Theorem C4.4.5.3.6, namely that the Fibonacci numbers are the least dividend and the least divisor for a given number of steps. It also proves the two forms of Corollary C4.4.5.3.7, as a strict logarithmic bound and as a bound by the floor of the logarithm. For continuants it proves the symmetry, the determinant identity in two forms, the matrix product that Exercise 2 asks for, Euler's splitting rule and the Morse code sum. Of Theorem C4.4.5.3.3, the symmetry and the determinant identity are covered, but the expression of the continued fraction as a ratio of continuants and its alternating sum are not stated. Exercises 2, 4, 28, 32 and 39 are stated and proved, and Exercise 3 is stated only. The regular expansion of a real number, the lemma on grid points, the law of Gauss and Kuzmin, and the average-case theorems are not formalised. Mathlib has its own theory of continued fractions, which builds the regular expansion and proves that it ends exactly for rational numbers, and it supplies the facts on the gcd of Fibonacci numbers.

### Notes and history

Continued fractions are far older than the analysis of Euclid's algorithm. The step from Euclid's quotients to the Fibonacci numbers is due to de Lagny (1733), and the link between gcd calculations and Fibonacci numbers to Léger (1837). Finck proved in 1841 that Euclid's algorithm takes at most $2\lg v+1$ steps, and Lamé gave the bound $5\lceil\log_{10}(v+1)\rceil$ in 1844. Gauss began to study the distribution of $X_n$ in 1799 and stated the limit in a letter to Laplace of 1812; Kuzmin gave the first proof of convergence (1928) and Lévy improved it, and Wirsing found the exact rate in 1974. Babenko completed the solution in 1978 with the eigenvalue expansion of Equation (44) of the section. Lochs, Dixon and Heilbronn proved the leading term $12\pi^{-2}\ln2\,\ln n$ independently, and Porter proved the constant in $\tau_n$ with an error term. Norton confirmed that the empirical constant $0.06$ in the average over $u,v\le N$ is $0.0653$. Collins showed that Euclid's algorithm on multiple-precision numbers takes time of order $1+\log(\max/\gcd)\cdot\log\min$ with classical arithmetic, and Exercise 4.5.3-45 shows the $O(n^2)$ bound for $n$-bit inputs.

The treatment here differs from the book in several points. The notation $\mathrm{cf}$ replaces the double slash, the identity (c) of Theorem C4.4.5.3.3 and the bounds of Theorem C4.4.5.3.10 are proved in full, with the constant $\tfrac25(\ln2)^2$ derived in Step 4, and an example with $n=84$ shows how the divisors of $n$ pull $T_n$ below $\tau_n$. The statements of Wirsing and Babenko are quoted without proof, and so are those of Heilbronn and Porter (Theorem C4.4.5.3.13(d)).
