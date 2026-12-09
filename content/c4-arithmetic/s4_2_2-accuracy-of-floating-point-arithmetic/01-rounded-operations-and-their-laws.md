---
title: Rounded operations, error bounds, exact error theorems, unnormalized and interval arithmetic
follows: "4.2.2"
nodes: [4.2.2-def-rounded-ops, 4.2.2-thm-commutative, 4.2.2-ex-no-assoc, 4.2.2-def-relations, 4.2.2-thm-relations, 4.2.2-def-ulp, 4.2.2-thm-A, 4.2.2-lemma-T, 4.2.2-thm-B, 4.2.2-thm-C, 4.2.2-thm-D, 4.2.2-alg-two-sum, 4.2.2-def-unnormalized, 4.2.2-def-interval, 4.2.2-thm-interval-ops, 4.2.2-ex-interval-trap, 4.2.2-note-errors, 4.2.2-note-history]
sources: [Knu97]
reads_with: []
requires: [P2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Rounded operations, error bounds, exact error theorems, unnormalized and interval arithmetic

### Overview

A floating point sum is the exact sum rounded to $p$ digits, and that one rule is enough to say precisely what a computer does and where school arithmetic stops being true. The setting is the ideal one: a base $b$, a precision $p$, no overflow and no underflow, and a rounding rule that is symmetric and decides a tie by the digits alone. The rounded sum, difference, product and quotient are written $\oplus$, $\ominus$, $\otimes$ and $\oslash$.

Four groups of results follow. The laws that survive are the commutative law, the sign laws and monotonicity. The relative error of every operation is below half of $b^{1-p}$, which gives approximate forms of the laws that fail. The relations $\prec$, $\sim$, $\succ$ and $\approx$ with a tolerance $\epsilon$ compare numbers the way a program should compare them. And Theorems A to D are exact: the rounding error of $u\oplus v$ is itself a floating point number, Theorem B computes it with five more operations in every base, and Theorem C computes it with two when $b\le3$.

The last part tracks the error through a calculation in two ways: unnormalized arithmetic, which keeps the leading zeros of a result as a sign of lost precision, and interval arithmetic, which keeps a rigorous lower and upper bound.

### The ideas

Round once. A rounded operation is the exact operation followed by one rounding, so every law comes from the properties of the rounding map: it fixes every floating point number, it is monotone, and it commutes with a change of sign and with a multiplication by $b$.

The first failures are small. The sum of three numbers depends on the order, but each order has a relative error of two roundings at most, so a law that fails exactly often holds in the sense of $\approx$ with a tolerance of a few units in the last place.

Comparisons need a tolerance that scales. The relations compare $|u-v|$ with $\epsilon$ times the scale of $u$ or $v$, where the scale is the power of $b$ above the number. They are the right tools for a test such as "has the iteration converged".

The rounding error of a sum is a floating point number: for all $u$ and $v$ in the format, $u+v-(u\oplus v)$ is in the format again. For $b\le3$ and $|u|\ge|v|$ it equals $(u\ominus(u\oplus v))\oplus v$, so two more operations recover the part that the rounded sum lost. This is the basis of double-length arithmetic.

An error bound for a whole calculation is only as good as the model of how the operands depend on each other. A method that treats each operation alone, as unnormalized and interval arithmetic do, gives a correct but pessimistic bound.

### Definitions, results and proofs

Everything rests on one definition, the set of floating point numbers and the map that rounds to it.

**Definition C4.4.2.2.1 (the rounded operations, TAOCP eq. 4.2.2-(9)).** Fix a base $b\ge2$ and a precision $p\ge1$. Let $F$ be the set that holds $0$ and every number $\pm f\,b^{e}$ with $e\in\mathbb Z$ and $f\in\{b^{p-1},\dots,b^p-1\}/b^p$. The map $\mathrm{round}:\mathbb R\to F$ sends $x$ to a nearest element of $F$. When $x$ is midway between two elements of $F$, the choice depends only on the digits of the two candidates, not on their sign or their exponent. For $u,v\in F$ put $u\oplus v=\mathrm{round}(u+v)$, $u\ominus v=\mathrm{round}(u-v)$, $u\otimes v=\mathrm{round}(uv)$ and, for $v\ne0$, $u\oslash v=\mathrm{round}(u/v)$.

Node: 4.2.2-def-rounded-ops · Lean: not yet stated

Every operation is exact when the exact result is in $F$. The tie rule of Section 4.2.1 makes the last digit even when $b/2$ is odd and odd when $b/2$ is even, so it is round to even for $b=2$ and $b=10$. Theorems A, B and C hold for every tie rule of the kind above; Theorem D needs round to even or round to odd. For an example take $b=10$ and $p=4$. Then $F$ holds $3.142$, $0.0001234$ and $-5000$, and it does not hold $3.1415$. So $\mathrm{round}(3.14159)=3.142$ and $3.142\oplus0.0004=3.142$, because the exact sum $3.1424$ rounds back to $3.142$.

The proofs use five properties of the rounding map. (R1) $\mathrm{round}(x)=x$ if and only if $x\in F$. (R2) If $x\le y$ then $\mathrm{round}(x)\le\mathrm{round}(y)$; this is eq. (11) of the book. (R3) $\mathrm{round}(-x)=-\mathrm{round}(x)$; this is eq. (10). (R4) $\mathrm{round}(bx)=b\,\mathrm{round}(x)$; this is eq. (13). (R5) $\mathrm{round}(x)=0$ if and only if $x=0$. (R1) is the definition of a nearest element. (R3) and (R4) hold because $F$ is closed under $x\mapsto-x$ and under $x\mapsto bx$, these maps keep distances in proportion, and they do not change the digits of the two candidates of a tie. For (R5), if $x\ne0$ choose $e$ with $b^{e-1}\le|x|<b^e$; the number $b^{e-1}$ is in $F$, so by (R2) and (R3) $|\mathrm{round}(x)|\ge b^{e-1}>0$. For (R2) suppose $x\le y$ and $c=\mathrm{round}(y)<a=\mathrm{round}(x)$. Nearest means $|x-a|\le|x-c|$ and $|y-c|\le|y-a|$, so $x\ge(a+c)/2\ge y$. Then $x=y$ is a midpoint of $c$ and $a$, and the rule gives one answer for it, so $a=c$, a contradiction.

With these five properties, the algebra of the four operations can be sorted into what survives and what does not.

**Theorem C4.4.2.2.2 (the laws that remain, TAOCP eqs. 4.2.2-(2) to (8) and (13)).** For all $u,v,w\in F$: (a) $u\oplus v=v\oplus u$ and $u\otimes v=v\otimes u$; (b) $u\ominus v=u\oplus(-v)$; (c) $-(u\oplus v)=(-u)\oplus(-v)$; (d) $u\oplus0=u$; (e) $u\oplus v=0$ if and only if $v=-u$; (f) $u\ominus v=-(v\ominus u)$; (g) if $u\le v$ then $u\oplus w\le v\oplus w$; (h) $(-u)\otimes v=-(u\otimes v)$, $1\otimes v=v$, $u\otimes v=0$ if and only if $u=0$ or $v=0$, and for $v\ne0$: $(-u)\oslash v=u\oslash(-v)=-(u\oslash v)$, $0\oslash v=0$, $u\oslash1=u$, $v\oslash v=1$; (i) if $u\le v$ and $w>0$ then $u\otimes w\le v\otimes w$ and $u\oslash w\le v\oslash w$, and if $0<u\le v$ then $w\oslash u\ge w\oslash v$; (j) $b\otimes(v\oplus w)=(b\otimes v)\oplus(b\otimes w)$.

Node: 4.2.2-thm-commutative · Lean: not yet stated

Each law holds in $\mathbb R$ for the exact operation, and the proof only checks that rounding carries it over, using (R1) to (R5).

*Proof.* (a) $u+v=v+u$ and $uv=vu$ in $\mathbb R$. (b) $u-v=u+(-v)$ in $\mathbb R$. (c) By (R3), $\mathrm{round}(-(u+v))=-\mathrm{round}(u+v)$. (d) $u+0=u\in F$ and (R1). (e) By (R5), $u\oplus v=0$ if and only if $u+v=0$. (f) $u-v=-(v-u)$ and (R3). (g) $u+w\le v+w$ and (R2). (h) The exact identities $(-u)v=-(uv)$, $1\cdot v=v$, $(-u)/v=u/(-v)=-(u/v)$, $0/v=0$, $u/1=u$, $v/v=1$ hold in $\mathbb R$, and (R1), (R3), (R5) carry them over. (i) For $w>0$ the maps $x\mapsto xw$ and $x\mapsto x/w$ are increasing, and $x\mapsto w/x$ is decreasing on $x>0$; then (R2). (j) $b\in F$, so $b\otimes x=\mathrm{round}(bx)=bx$ for $x\in F$ by (R1). Also $b(v+w)$ rounds to $b\,(v\oplus w)$ by (R4). So both sides equal $b\,(v\oplus w)$. $\square$

Two laws are missing from the list on purpose, the associative law and the distributive law. Both fail by one unit in the last place, as the next example shows.

**Example C4.4.2.2.3 (the associative and the distributive law fail, TAOCP eqs. 4.2.2-(1) and (12)).** Let $b=10$ and $p=4$ and take $u=1.000$, $v=w=0.0004$. Then $(u\oplus v)\oplus w=1.000\oplus0.0004=1.000$ because $1.0004$ rounds to $1.000$, but $u\oplus(v\oplus w)=1.000\oplus0.0008=1.001$ because the exact $v+w=0.0008$ is in $F$ and $1.0008$ rounds up. For the distributive law let $p=3$ and take $u=0.764$, $v=0.26$, $w=0.48$. Then $v\oplus w=0.74$ and $u\otimes0.74=0.56536\to0.565$, while $u\otimes v=0.19864\to0.199$ and $u\otimes w=0.36672\to0.367$ give $0.199\oplus0.367=0.566$. So $u\otimes(v\oplus w)=0.565\ne0.566=(u\otimes v)\oplus(u\otimes w)$.

Node: 4.2.2-ex-no-assoc · Lean: not yet stated

In both cases the two results differ in the last place only, which is the typical size of the failure. Part (j) of Theorem C4.4.2.2.2 shows that the distributive law does hold when the factor is the base.

A different kind of failure is more dangerous: a formula that is right in exact arithmetic can give a negative variance. The next theorem replaces the textbook formula by a recurrence whose terms are never negative.

**Theorem C4.4.2.2.4 (a stable recurrence for the mean and the variance, TAOCP eqs. 4.2.2-(15) and (16)).** For real numbers $x_1,\dots,x_n$ define $M_1=x_1$, $S_1=0$ and, for $2\le k\le n$, $M_k=M_{k-1}+(x_k-M_{k-1})/k$ and $S_k=S_{k-1}+(x_k-M_{k-1})(x_k-M_k)$. Then $M_k=\frac1k\sum_{j\le k}x_j$ and $S_k=\sum_{j\le k}(x_j-M_k)^2$. If the operations are done in $F$ with $p\ge2$, as $M_k=M_{k-1}\oplus((x_k\ominus M_{k-1})\oslash k)$ and $S_k=S_{k-1}\oplus((x_k\ominus M_{k-1})\otimes(x_k\ominus M_k))$, then every computed $S_k$ is at least $0$.

Node: 4.2.2-(16) · Lean: not yet stated

The formula $n\sum x_k^2-(\sum x_k)^2$ for $n(n-1)$ times the variance subtracts two large numbers that agree in most digits, and in floating point it can come out negative. The recurrence adds small nonnegative terms instead. The sample standard deviation is $\sqrt{S_n/(n-1)}$. For a case that fails, let $b=10$, $p=3$ and take the data $9.2$, $9.3$, $9.4$. The squares round to $84.6$, $86.5$, $88.4$, their rounded running sum is $171$ and then $259$, and $3\otimes259=777$. The sum of the data is $27.9$ and $27.9\otimes27.9=778$, so the formula gives $777\ominus778=-1$, a negative variance. The recurrence gives $M_2=9.2\oplus(0.1\oslash2)=9.25$, $S_2=0.1\otimes0.05=0.005$, then $M_3=9.25\oplus(0.15\oslash3)=9.3$ and $S_3=0.005\oplus(0.15\otimes0.1)=0.02$. The exact value of $\sum(x_j-9.3)^2$ is $0.02$, so the recurrence is exact here and the standard deviation is $0.1$.

The proof has two parts. The exact identity is a short computation with $T_k=\sum(x_j-M_k)^2$, and the sign of the rounded version follows from the error bound of Theorem C4.4.2.2.6 below.

*Proof.* The formula for $M_k$ follows by induction from $kM_k=(k-1)M_{k-1}+x_k$. For $S_k$ write $T_k=\sum_{j\le k}(x_j-M_k)^2=\sum_{j\le k}x_j^2-kM_k^2$. Then $T_k-T_{k-1}=x_k^2-kM_k^2+(k-1)M_{k-1}^2$. Substitute $x_k=kM_k-(k-1)M_{k-1}$ in $(x_k-M_{k-1})(x_k-M_k)=x_k^2-x_k(M_k+M_{k-1})+M_kM_{k-1}$. The middle term is $-kM_k^2-M_kM_{k-1}+(k-1)M_{k-1}^2$, so the product is $x_k^2-kM_k^2+(k-1)M_{k-1}^2$, the same as $T_k-T_{k-1}$. With $T_1=0$ this gives $S_k=T_k$.

For the rounded version let $m=M_{k-1}$, $x=x_k$ and suppose $x\ge m$; the other case follows by (R3). Then $d=x\ominus m\ge0$ by (R2). By Theorem C4.4.2.2.6 below, $d\le(x-m)(1+\tfrac12\epsilon_0)$ and $d\oslash k\le d\oslash2\le\tfrac d2(1+\tfrac12\epsilon_0)$, with $\epsilon_0=b^{1-p}\le\tfrac12$. So $m+(d\oslash k)\le m+(x-m)(1+\tfrac12\epsilon_0)^2/2\le x$, and by (R1), (R2) the new mean $M_k$ is at most $x$. Then $x\ominus M_k\ge0$, the added term is a product of two numbers that are at least $0$, and by (R2) the sum $S_k$ does not go below $S_{k-1}\ge0$. $\square$

The error bounds need a unit of measure, the size of the last place of a number.

**Definition C4.4.2.2.5 (the unit in the last place, TAOCP Section 4.2.2A).** For $x\ne0$ let $e$ be the integer with $b^{e-1}\le|x|<b^e$. The unit in the last place of $x$ is $\mathrm{ulp}(x)=b^{e-p}$. The number $\epsilon_0=b^{1-p}$ is one unit in the last place of a number in $[1,b)$.

Node: 4.2.2-def-ulp · Lean: not yet stated

With it, the error of one rounding is bounded both absolutely and relatively.

**Theorem C4.4.2.2.6 (the relative error of a rounded value, TAOCP eqs. 4.2.2-(17) and (18)).** For every real $x\ne0$, $|\mathrm{round}(x)-x|\le\tfrac12\mathrm{ulp}(x)\le\tfrac12\epsilon_0|x|$. So $\mathrm{round}(x)=x(1+\delta)$ with $|\delta|\le\tfrac12\epsilon_0/(1+\tfrac12\epsilon_0)<\tfrac12 b^{1-p}$, and each of $u\oplus v$, $u\ominus v$, $u\otimes v$, $u\oslash v$ equals the exact result times such a factor.

Node: 4.2.2-(18) · Lean: not yet stated

The proof is the spacing of $F$: floats between consecutive powers of $b$ are equally spaced, so a real number is never more than half a spacing from one of them.

*Proof.* Let $b^{e-1}\le|x|<b^e$. The elements of $F$ in $[b^{e-1},b^e]$ are the multiples of $b^{e-p}$ in that interval, and both ends are in $F$. So $|x|$ lies between two neighbours at a distance $b^{e-p}$, and the nearest one is at most half this distance away. Also $\mathrm{ulp}(x)=\epsilon_0b^{e-1}\le\epsilon_0|x|$. For the sharper bound let $\rho=\mathrm{round}(x)-x$. If $|x|$ is rounded down then $|x|=|\mathrm{round}(x)|+|\rho|\ge b^{e-1}+|\rho|$. If it is rounded up, the float below $|x|$ is at least $b^{e-1}$ and lies $b^{e-p}-|\rho|\ge|\rho|$ below $|x|$, so again $|x|\ge b^{e-1}+|\rho|$. Then $|\delta|=|\rho|/|x|\le|\rho|/(b^{e-1}+|\rho|)$, which grows with $|\rho|$, and $|\rho|\le\tfrac12b^{e-p}$ gives the bound. $\square$

With $b=10$, $p=4$ and $x=3.14159$ the exponent is $e=1$ and $\mathrm{ulp}(x)=0.001$. The error of $3.142$ is $0.00041$, below $0.0005$, and the relative error is $0.00013$, below $\tfrac12\epsilon_0=0.0005$.

Exact equality is the wrong test for numbers that carry rounding errors. The next definition replaces it by comparisons whose tolerance is a fraction of the size of the numbers.

**Definition C4.4.2.2.7 (comparison with a tolerance, TAOCP eqs. 4.2.2-(21) to (24)).** For a number $u=f\,b^{e}$ with $|f|<1$ let $s(u)=b^{e}$ be its scale, so that $|u|<s(u)$. For a normalized number $b^{-1}\le|f|$, and then $s(u)\le b|u|$; an unnormalized number has the scale of its written exponent. Let $\epsilon\ge0$ and $M=\max(s(u),s(v))$, $m=\min(s(u),s(v))$. Then $u\prec v$ $(\epsilon)$ means $v-u>\epsilon M$, $u\sim v$ $(\epsilon)$ means $|v-u|\le\epsilon M$, $u\succ v$ $(\epsilon)$ means $u-v>\epsilon M$, and $u\approx v$ $(\epsilon)$ means $|v-u|\le\epsilon m$.

Node: 4.2.2-def-relations · Lean: not yet stated

Let $b=10$ and $p=4$, with $u=0.630$ and $v=0.641$, both of scale $1$. Then $v-u=0.011$, so $u\prec v$ $(0.01)$ but $u\sim v$ $(0.02)$ and $u\approx v$ $(0.02)$. The scales matter when the numbers differ in size. Take $u=0.0999=.9990\cdot10^{-1}$, of scale $0.1$, and $v=0.1000=.1000\cdot10^{0}$, of scale $1$, so that $v-u=0.0001$. With $\epsilon=0.0005$ the bound $\epsilon M=0.0005\ge0.0001$ gives $u\sim v$, but $\epsilon m=0.00005<0.0001$, so $u\approx v$ fails. With $\epsilon=0.002$ the relation $u\approx v$ holds.

The relations behave like the usual order, with a margin, and the next theorem lists exactly what carries over.

**Theorem C4.4.2.2.8 (facts about the relations, TAOCP eqs. 4.2.2-(25) to (37)).** For all $u,v,w$ and $\epsilon,\epsilon_1,\epsilon_2\ge0$: (a) exactly one of $u\prec v$, $u\sim v$, $u\succ v$ holds; (b) $u\prec v$ if and only if $v\succ u$, and $u\sim v$ if and only if $v\sim u$; (c) if $u\approx v$ then $u\sim v$, and $u\approx u$; (d) if $u\prec v$ then $u<v$; (e) if $u\prec v$ $(\epsilon_1)$ and $\epsilon_1\ge\epsilon_2$ then $u\prec v$ $(\epsilon_2)$, and if $u\sim v$ $(\epsilon_1)$ or $u\approx v$ $(\epsilon_1)$ and $\epsilon_1\le\epsilon_2$ then the same relation holds for $\epsilon_2$; (f) if $u\prec v$ $(\epsilon_1)$ and $v\prec w$ $(\epsilon_2)$ then $u\prec w$ $(\min(\epsilon_1,\epsilon_2))$; (g) if $u\approx v$ $(\epsilon_1)$ and $v\approx w$ $(\epsilon_2)$ then $u\sim w$ $(\epsilon_1+\epsilon_2)$; (h) if $|u-v|\le\epsilon|u|$ and $|u-v|\le\epsilon|v|$ then $u\approx v$ $(\epsilon)$; (i) if $|u-v|\le\epsilon|u|$ or $|u-v|\le\epsilon|v|$ then $u\sim v$ $(\epsilon)$; (j) for nonzero normalized $u$ and $v$, $u\approx v$ $(\epsilon)$ implies $|u-v|\le b\epsilon|u|$ and $|u-v|\le b\epsilon|v|$, and $u\sim v$ $(\epsilon)$ implies $|u-v|\le b\epsilon|u|$ or $|u-v|\le b\epsilon|v|$.

Node: 4.2.2-thm-relations · Lean: not yet stated

Every part is a one-line inequality about the scales, because $|u|<s(u)$ and, for normalized numbers, $s(u)\le b|u|$.

*Proof.* (a) The three conditions are $v-u>\epsilon M$, $|v-u|\le\epsilon M$ and $u-v>\epsilon M$. They split the real line for $v-u$ into three parts. (b) Exchange $u$ and $v$. (c) $m\le M$, and $|u-u|=0$. (d) $v-u>\epsilon M\ge0$. (e) The conditions are monotone in $\epsilon$. (f) Let $\epsilon=\min(\epsilon_1,\epsilon_2)$. Then $w-u=(w-v)+(v-u)>\epsilon\max(s(v),s(w))+\epsilon\max(s(u),s(v))\ge\epsilon(s(w)+s(u))\ge\epsilon\max(s(u),s(w))$. (g) $|w-u|\le\epsilon_1\min(s(u),s(v))+\epsilon_2\min(s(v),s(w))\le\epsilon_1s(u)+\epsilon_2s(w)$, and both $s(u)$ and $s(w)$ are at most $\max(s(u),s(w))$. (h) $|u|<s(u)$ and $|v|<s(v)$ give $|u-v|\le\epsilon s(u)$ and $|u-v|\le\epsilon s(v)$, so $|u-v|\le\epsilon m$. (i) In the same way $|u-v|\le\epsilon\max(s(u),s(v))$. (j) For normalized $u$, $s(u)\le b|u|$. If $u\approx v$ then $|u-v|\le\epsilon m\le\epsilon s(u)\le b\epsilon|u|$, and the same with $v$. If $u\sim v$ then $|u-v|\le\epsilon M$, and $M$ is $s(u)\le b|u|$ or $s(v)\le b|v|$. $\square$

The relation $\approx$ is stronger than $\sim$, and (g) shows the cost: two steps of $\approx$ give only $\sim$. A test for the convergence of an iteration $x_{n+1}=f(x_n)$ should not wait for $x_{n+1}=x_n$, which may never happen because of the rounding. A test of the form $x_{n+1}\approx x_n$ $(\epsilon)$ has a tolerance that is a proportion of the scale, so it does not depend on the unit of the data.

Now the associative law can be recovered in the approximate sense. For multiplication the failure is at most a few units in the last place.

**Theorem C4.4.2.2.9 (the approximate associative law of multiplication, TAOCP eqs. 4.2.2-(19), (38) and (39)).** (a) For every real $x\ne0$, $x\approx\mathrm{round}(x)$ $(\tfrac12\epsilon_0)$, so $u\oplus v\approx u+v$ $(\tfrac12\epsilon_0)$ and the same for the other three operations. (b) For $u,v,w\in F$ with $uvw\ne0$, $(u\otimes v)\otimes w=(1+\delta)\,(u\otimes(v\otimes w))$ with $|\delta|<2\epsilon_0/(1-\tfrac12\epsilon_0)^2$. (c) So $(u\otimes v)\otimes w\approx u\otimes(v\otimes w)$ $(\epsilon)$ for every $\epsilon\ge2\epsilon_0/(1-\tfrac12\epsilon_0)^2$.

Node: 4.2.2-(39) · Lean: not yet stated

Each product carries a factor $1+\delta_j$ with $|\delta_j|<\tfrac12\epsilon_0$, and two products on each side give four such factors; the bound is the largest spread of a ratio of two such pairs.

*Proof.* (a) Let $b^{e-1}\le|x|<b^e$ and $\rho=\mathrm{round}(x)-x$. By Theorem C4.4.2.2.6, $|\rho|\le\tfrac12\epsilon_0b^{e-1}$. Both $|x|$ and $|\mathrm{round}(x)|$ are at least $b^{e-1}$, so $|\rho|\le\tfrac12\epsilon_0|x|$ and $|\rho|\le\tfrac12\epsilon_0|\mathrm{round}(x)|$. Theorem C4.4.2.2.8(h) gives the claim. (b) By Theorem C4.4.2.2.6, $(u\otimes v)\otimes w=uvw(1+\delta_1)(1+\delta_2)$ and $u\otimes(v\otimes w)=uvw(1+\delta_3)(1+\delta_4)$, with every $|\delta_j|<h=\tfrac12\epsilon_0$. The quotient $(1+\delta_1)(1+\delta_2)/((1+\delta_3)(1+\delta_4))$ lies strictly between $(1-h)^2/(1+h)^2$ and $(1+h)^2/(1-h)^2$. The upper end is $1+4h/(1-h)^2$ and the lower end is $1-4h/(1+h)^2$, and $4h/(1+h)^2<4h/(1-h)^2=2\epsilon_0/(1-\tfrac12\epsilon_0)^2$. (c) The bound of (b) holds also with the two products exchanged, so $|X-Y|\le\epsilon|Y|$ and $|X-Y|\le\epsilon|X|$ for the two results $X$ and $Y$, and Theorem C4.4.2.2.8(h) applies. $\square$

For $b=10$ and $p=4$, $\epsilon_0=0.001$ and $2\epsilon_0/(1-\tfrac12\epsilon_0)^2=0.0020020015\ldots$, so the two products of three numbers satisfy $\approx$ with $\epsilon=0.002003$, about two units in the last place.

The rest of the section is about sums, where the error is small and can also be computed exactly. The tool is a lemma about numbers that are close to a multiple of a power of $b$.

**Lemma C4.4.2.2.10 (tails and the error of a sum, TAOCP Lemma 4.2.2T).** Call $t$ a tail of $x$ modulo $b^e$ if $t\equiv x\pmod{b^e}$ and $|t|\le\tfrac12b^e$ (eq. (44) of the book). (a) If $x\in F$ and $t$ is a tail of $x$ modulo some $b^e$, then $x-t\in F$, so $x\ominus t=x-t$. (b) If $u,v\in F$ then $u+v-(u\oplus v)\in F$.

Node: 4.2.2-lemma-T · Lean: not yet stated

For every real $y$ the number $y-\mathrm{round}(y)$ is a tail of $y$ modulo the spacing of $F$ near $y$. Part (a) is the content of Exercise 4.2.2-11. Part (b) says that the rounding error of a sum can always be stored as one more float, and the three theorems below use it. The proof of (a) compares $e$ with the exponent of $x$, and the proof of (b) uses that both operands are multiples of the unit in the last place of the smaller one.

*Proof.* (a) If $x=0$ then $t$ is a multiple of $b^e$ with $|t|\le\tfrac12b^e$, so $t=0$. Let $x\ne0$ and $g=\mathrm{ulp}(x)=b^{e_x-p}$, where $b^{e_x-1}\le|x|<b^{e_x}$. If $b^e\le g$, then $x$ is a multiple of $g$ and so of $b^e$, the tail $t$ is a multiple of $b^e$, and again $t=0$. If $b^e>g$, then $e\ge e_x-p+1$. The number $y=x-t$ is a multiple of $b^e$, say $y=kb^e$, and $|y|\le|x|+\tfrac12b^e<b^{e_x}+\tfrac12b^e$. So $|k|<b^{e_x-e}+\tfrac12\le b^{p-1}+\tfrac12$, hence $|k|\le b^{p-1}<b^p$, and an integer below $b^p$ in magnitude times a power of $b$ is in $F$.

(b) Let $w=u\oplus v$ and $r=u+v-w$. By symmetry let $|u|\ge|v|$, and let $v\ne0$, since otherwise $r=0$. As $u\in F$ is a candidate for the nearest float to $u+v$, $|r|\le|u+v-u|=|v|$. Let $g=\mathrm{ulp}(v)=b^{e_v-p}$. Since $e_u\ge e_v$, both $u$ and $v$ are multiples of $g$, and so is $u+v$. If $|u+v|<b^{e_v}$, then $u+v=kg$ with $|k|<b^p$, so $u+v\in F$ and $r=0$. Otherwise $|u+v|\ge b^{e_v}$, and by (R2), (R3) also $|w|\ge b^{e_v}$, so $w$ is a multiple of $b^{e_v+1-p}$ and of $g$. Then $r$ is a multiple of $g$ with $|r|\le|v|<b^{e_v}$, so $r\in F$. $\square$

Now the first exact theorem: from $w=u\oplus v$ and two further operations one recovers each operand's share of $w$ exactly.

**Theorem C4.4.2.2.11 (the sum is the sum of its parts, TAOCP Theorem 4.2.2A, eqs. 4.2.2-(40) to (43)).** Let $u,v\in F$, $w=u\oplus v$, and put $u'=w\ominus v$, $v'=w\ominus u$, $u''=w\ominus v'$, $v''=w\ominus u'$. Then $w=u'+v''=u''+v'$ exactly, as real numbers. In one line, $(w\ominus u)+(w\ominus(w\ominus u))=w$. Rounding both sides gives the weaker form $w=u'\oplus v''=u''\oplus v'$.

Node: 4.2.2-thm-A · Lean: not yet stated

The second equality follows from the first when $u$ and $v$ trade places, because $u\oplus v=v\oplus u$ and the trade turns $u',v',u'',v''$ into $v',u',v'',u''$; the one-line form is the second equality written out. For the first, it is enough to show $w-u'\in F$, because then $v''=\mathrm{round}(w-u')=w-u'$. The proof scales $w$ to an integer and splits on the size of the unit in the last place of $u'$.

*Proof.* If $w=0$ then $v=-u$ by Theorem C4.4.2.2.2(e), and $u'=u$, $w-u'=v\in F$. Let $w\ne0$. By (R4) multiply $u$ and $v$ by a power of $b$, which multiplies all the derived numbers by the same power, so that $b^{p-1}\le|w|<b^p$. Then $w$ is an integer. Put $r=u+v-w$; then $|r|\le\tfrac12$. The exact difference $w-v$ equals $u-r$, so $u'=\mathrm{round}(u-r)$. Put $t=u-r-u'$, the rounding error of this step. Then $w-u'=v+t$, and the goal is $v+t\in F$. If $u'=0$ then $t=0$ by (R5) and $v+t=v$. Otherwise let $b^c=\mathrm{ulp}(u')$. Then $u'$ is a multiple of $b^c$, and $|t|\le\tfrac12\mathrm{ulp}(u-r)\le\tfrac12b^c$, because rounding never lowers the exponent. So $t$ is a tail of $u-r$ modulo $b^c$.

Case $c\le0$. The integer $w$ is a multiple of $b^c$, so $t\equiv u-r=w-v\equiv-v\pmod{b^c}$, and $t$ is a tail of $-v$. Part (a) of Lemma C4.4.2.2.10 gives $-v-t\in F$, so $v+t\in F$.

Case $c>0$. Then $|u'|\ge b^p$. Since $b^p-1\in F$ is the float just below $b^p$, the value $|u-r|$ is at least $b^p-\tfrac12$, and $|u|\ge b^p-1\ge b^{p-1}$. So $u$ is an integer, and $r=u+v-w\equiv v\pmod1$; thus $-r$ is a tail of $-v$ modulo $1$. If $u'=u$ then $t=-r$ and part (a) of the lemma, used modulo $1$, gives $-v+r\in F$. If $u'\ne u$, then $u-r$, which lies within $\tfrac12$ of $u$, is rounded away from $u$. Above $b^{p-1}$ the floats are at least $1$ apart, so this happens only when $|u-r|$ is a midpoint, $|r|=\tfrac12$, and the rounding moves from $u$ to the next float. As $|u'|\ge b^p$, this forces $|u|=b^p-1$ and $|u'|=b^p$, and then $t=r$. Since $r\equiv-r\equiv-v\pmod1$, the number $t$ is again a tail of $-v$ modulo $1$, and the lemma applies. $\square$

Take $b=10$, $p=3$, $u=0.537$, $v=8.91$. Then $w=9.45$, since $u+v=9.447$. Next $u'=9.45\ominus8.91=0.54$ and $v'=9.45\ominus0.537=8.913\to8.91$. Also $u''=9.45\ominus8.91=0.54$ and $v''=9.45\ominus0.54=8.91$. The identity holds: $u'+v''=0.54+8.91=9.45=w$. Note that $u'\ne u$: the estimate of $u$ is off by $0.003$, and that discrepancy is exactly what the next theorem measures.

**Theorem C4.4.2.2.12 (the error of a sum, TAOCP Theorem 4.2.2B, eqs. 4.2.2-(45) and (46)).** With the notation of Theorem C4.4.2.2.11, $u+v=(u\oplus v)+\bigl((u\ominus u')\oplus(v\ominus v'')\bigr)$. The two subtractions $u\ominus u'$ and $v\ominus v''$ and the addition between them are exact.

Node: 4.2.2-thm-B · Lean: not yet stated

The correction is the sum of how far $u'$ is from $u$ and how far $v''$ is from $v$. The proof shows that the three numbers $r$, $-t$ and $r+t$ are floats, which makes all three operations exact.

*Proof.* If $w=0$ then $u'=u$ and $v''=v$, and both sides are $0$. Otherwise scale as in the proof of Theorem C4.4.2.2.11, so that $b^{p-1}\le|w|<b^p$ and $w$ is an integer, and keep $r=u+v-w$ and $t=w-v-u'$. Then $u-u'=r+t$, and by Theorem C4.4.2.2.11 $v''=w-u'$, so $v-v''=-t$ and $(u-u')+(v-v'')=r$. So the claim is that $r$, $-t$ and $r+t$ are in $F$, for then the three operations are exact and $w+r=u+v$.

The number $r$ is in $F$ by part (b) of Lemma C4.4.2.2.10. The number $t$ is the rounding error of $w\ominus v=w\oplus(-v)$, so it is in $F$ by the same part. Also $|t|\le|r|\le\tfrac12$, since $u\in F$ is at distance $|r|$ from $u-r$.

First, at least one of $e_u,e_v$ is $p-1$ or more. Otherwise $|u|$ and $|v|$ are at most $b^{p-2}-b^{-2}$, the largest float below $b^{p-2}$, so $|u+v|\le2b^{p-2}-2b^{-2}\le b^{p-1}-b^{-1}$ (the difference of the two bounds is $(b-2)(b^{p-2}-b^{-2})\ge0$). The right side is in $F$, so (R2) gives $|w|<b^{p-1}$, which is false.

It remains to show $r+t\in F$. If $t=0$ this is $r\in F$. Let $t\ne0$. Then $u'\ne0$, because $u'=0$ means $w-v=0$ by (R5) and then $t=0$. Two facts follow.

1. $|u|\ge b^{-1}$. If not, then $e_u\le-1$, so $e_v\ge p-1$ and $v$ is a multiple of $b^{e_v-p}$, hence of $b^{-1}$. So $w-v$ is a multiple of $b^{-1}$ with $|w-v|=|u-r|<b^{-1}+\tfrac12\le1$. Such a number is $k/b$ with $|k|<b$, which is in $F$, so $u'=w-v$ and $t=0$.
2. $|u'|\ge b^{-1}$. If not, then $|w-v|<b^{-1}$ by (R2), because $b^{-1}\in F$. Then $|v|>b^{p-1}-b^{-1}\ge b^{p-2}$, so again $v$ is a multiple of $b^{-1}$, and $w-v$ is a multiple of $b^{-1}$ smaller than $b^{-1}$ in magnitude. So $w-v=0$ and $u'=0$, which was excluded.

A float of magnitude at least $b^{-1}$ is a multiple of $b^{-p}$. So $u-u'=r+t$ is a multiple of $b^{-p}$, and $|r+t|\le2|r|\le1$. A multiple $kb^{-p}$ with $|k|\le b^p$ is in $F$, so $r+t\in F$. $\square$

The theorem names the error of $\oplus$ with five more operations: $u'$, $v''$, the two exact subtractions and the exact addition. It works in any base and needs no comparison of magnitudes, and the proof covers all exponents at once, including the case $|e_u-e_v|\ge p$ of Exercise 4.2.2-12. In the example after Theorem C4.4.2.2.11, $u\ominus u'=0.537-0.54=-0.003$ and $v\ominus v''=8.91-8.91=0$, so the correction is $-0.003$, and $9.45-0.003=9.447=u+v$.

The rounding to nearest is essential. Let $\mathrm{trunc}(x)$ be the float nearest to $x$ toward $0$, and use it in place of round. With $b=10$ and $p=3$, take $u=456$ and $v=-0.0789$. The sum $455.9211$ becomes $455$, and the error $0.9211$ has four digits, so no float holds it. With $v=+0.0789$ the error $0.0789$ is a float, but the formula gives $u'=455$, $v''=1$, $u\ominus u'=1$, $v\ominus v''=-0.921$ and a correction of $0.079$, which is wrong.

If the larger operand is known, two operations are enough when $b\le3$.

**Theorem C4.4.2.2.13 (the exact error with two operations, TAOCP Theorem 4.2.2C, eq. 4.2.2-(47)).** If $b\le3$ and $|u|\ge|v|$ then $u+v=(u\oplus v)+\bigl((u\ominus(u\oplus v))\oplus v\bigr)$.

Node: 4.2.2-thm-C · Lean: not yet stated

*Proof.* Let $w=u\oplus v$ and $r=u+v-w$. If $w=0$ then $v=-u$, so $u\ominus w=u$ and $u\oplus v=0=r$. Let $w\ne0$ and scale so that $b^{p-1}\le|w|<b^p$. It is enough to show $w-u\in F$. Then $u\ominus w=u-w$ by Theorem C4.4.2.2.2(f) and (R1), and $(u-w)\oplus v=\mathrm{round}(r)=r$ by part (b) of Lemma C4.4.2.2.10.

From $|u|\ge|v|$ follows $e_u\ge e_v$, and by the first step of the proof of Theorem C4.4.2.2.12 one of the exponents is at least $p-1$, so $e_u\ge p-1$.

Case $e_u\ge p$. Then $u$ is an integer, so $r\equiv v\pmod1$ and $|r|\le\tfrac12$: $r$ is a tail of $v$ modulo $1$. Part (a) of Lemma C4.4.2.2.10 gives $v-r\in F$, and $v-r=w-u$.

Case $e_u=p-1$. Then $u$ is a multiple of $b^{-1}$ and $w$ is an integer, so $w-u$ is a multiple of $b^{-1}$. Also $e_v\le p-1$, so $|v|\le b^{p-1}-b^{-1}$, the largest float below $b^{p-1}$. So $|w-u|=|v-r|\le b^{p-1}-b^{-1}+\tfrac12$. For $b\le3$, $\tfrac12-b^{-1}<b^{-1}$, so $|w-u|<b^{p-1}+b^{-1}$, and as a multiple of $b^{-1}$ it is at most $b^{p-1}$. A multiple of $b^{-1}$ of magnitude at most $b^{p-1}$ is in $F$. $\square$

The proof uses only $e_u\ge e_v$, so the comparison $|u|\ge|v|$ can be replaced by a comparison of exponents. The bound $b\le3$ enters at one place: for $b\ge4$ the number $w-u$ can be $b^{p-1}+b^{-1}$, which has $p+1$ digits.

Let $b=2$ and $p=4$ with $u=\tfrac{15}2=111.1_2$ and $v=\tfrac{13}{16}=0.1101_2$. Then $u+v=8.3125$, which rounds to $w=8$. Next $u\ominus w=-\tfrac12$ and $(-\tfrac12)\oplus v=\tfrac5{16}$, and the error is $u+v-w=\tfrac5{16}$. A second run, with a negative operand: $u=5$, $v=-\tfrac9{16}$. The sum $4.4375$ rounds to $w=4.5$, then $u\ominus w=\tfrac12$, and $\tfrac12\oplus v=-\tfrac1{16}$, the exact error.

For larger bases the theorem fails. Take $b=10$, $p=2$, $u=0.98$, $v=0.97$. The sum $1.95$ is a tie and rounds to even, $w=2.0$. Then $u\ominus w=-1.02\to-1.0$ and $(-1.0)\oplus0.97=-0.03$, but the exact error is $1.95-2.0=-0.05$. Over the exponents $-1..3$, the format $(10,2)$ has $60$ failing pairs with $|u|\ge|v|$ under the tie rule to even and $40$ under the rule to odd. For $b=4$ the answer depends on the tie rule. With $p=2$, round to even and $u=v=3.75=3.3_4$, the sum $7.5$ rounds to $w=8$, then $u\ominus w=-4.25\to-4$, and $(-4)\oplus3.75=-0.25$, while the error is $-0.5$. With round to odd, which is the rule of Section 4.2.1 for $b=4$, the sum rounds to $7$, $u\ominus w=-3.25$ is exact, and the correction $0.5$ is right. The formats $(4,2)$ and $(4,3)$ with round to odd have no failing pair, so the bound $b\le3$ of the proof is not sharp for that rule.

The last of the four theorems is of another kind. It says that adding and subtracting the same number cannot make a value drift.

**Theorem C4.4.2.2.14 (no drift, TAOCP Theorem 4.2.2D).** If the tie rule is to even or to odd, then $\bigl(((u\oplus v)\ominus v)\oplus v\bigr)\ominus v=(u\oplus v)\ominus v$ for all $u,v\in F$.

Node: 4.2.2-thm-D · Lean: not yet stated

Adding $v$ and subtracting it again may change $u$ once, by the rounding of the first sum, but never a second time. The proof is a long case analysis by Reiser and Knuth and is not repeated here. In its place, small formats can be checked completely: in each format of the table, no ordered pair of floats, zero included, violates Theorem C4.4.2.2.14, Theorem C4.4.2.2.11, Theorem C4.4.2.2.12 or part (b) of Lemma C4.4.2.2.10.

| $(b,p)$ | exponents | tie rule | floats | ordered pairs |
|---|---|---|---|---|
| $(2,3)$ | $-2..4$ | even | $57$ | $3249$ |
| $(2,3)$ | $-2..4$ | odd | $57$ | $3249$ |
| $(2,4)$ | $-2..5$ | even | $129$ | $16641$ |
| $(3,2)$ | $-1..4$ | even | $73$ | $5329$ |
| $(4,2)$ | $-1..3$ | rule of Section 4.2.1 | $121$ | $14641$ |
| $(10,2)$ | $-1..3$ | even | $901$ | $811801$ |
| $(10,2)$ | $-1..3$ | odd | $901$ | $811801$ |

Theorem C4.4.2.2.13 holds on every pair with $|u|\ge|v|$ in the formats with $b\le3$.

A biased tie rule shows what the theorem excludes. Let $b=10$, $p=3$, $u=3.00$ and $v=0.045$, and let ties go up. The sum $3.045$ becomes $3.05$, and $3.05\ominus v=3.005$ becomes $3.01$. The next round gives $3.055\to3.06$ and $3.015\to3.02$, and the value grows by one unit in each round although the same number is added and subtracted. With the tie rule to even the first sum gives $3.04$, then $2.995\to3.00$, which is $u$ again, and every later round repeats $3.04$ and $3.00$. On positive numbers ties up and ties away from zero agree, but in general they differ. Take the $129$ floats of the format $(2,4)$ in the table above, with exponents $-2..5$, and round to the nearest element of $F$ with ties away from zero: then $532$ of the $16641$ ordered pairs $(u,v)$ break the identity, and with ties toward $+\infty$ the count is $615$.

### Algorithms and programs

Theorem C4.4.2.2.13 turns into a short algorithm, the basis of arithmetic with a double-length result.

**Algorithm C4.4.2.2.15 (the exact sum of two floating point numbers, TAOCP Theorem 4.2.2C).** Input: floats $u$ and $v$ in a format with $b\le3$. Output: floats $w$ and $r$ with $w=u\oplus v$ and $w+r=u+v$ exactly.

Node: 4.2.2-alg-two-sum · Lean: not yet stated

Put the number of larger magnitude first. Round the sum. Subtract the rounded sum from the larger number, which is exact, and add the smaller number back. What is left is the error of the sum.

```text
if |u| < |v|: swap u and v
w <- u (+) v
z <- u (-) w          # exact: z = u - w
r <- z (+) v          # exact: r = (u + v) - w
return (w, r)
```

Take $b=3$, $p=3$, $u=0.212_3=\tfrac{23}{27}$ and $v=22.1_3=\tfrac{25}3$. The test swaps them, so $u=\tfrac{25}3$ and $v=\tfrac{23}{27}$. The exact sum is $100.012_3=\tfrac{248}{27}$, and $w=100_3=9$. Then $z=-0.2_3=-\tfrac23$ and $r=-\tfrac23+\tfrac{23}{27}=0.012_3=\tfrac5{27}$, a float of three digits. Indeed $9+\tfrac5{27}=\tfrac{248}{27}$.

The invariant has four stages. After the first line $|u|\ge|v|$ and the pair $\{u,v\}$ is unchanged. After the second line $w=\mathrm{round}(u+v)$. After the third line $z=u-w$ as real numbers. After the fourth line $w+r=u+v$, and this last step is Theorem C4.4.2.2.13. Swapping does not change $u\oplus v$ by Theorem C4.4.2.2.2(a).

The cost is one comparison of magnitudes, at most one swap and three rounded additions or subtractions. Without the comparison, the form of Theorem C4.4.2.2.12 works for every $b$ and costs five operations after the sum.

The two remaining methods do not compute the error exactly. They bound it as the calculation goes, and the first does so by keeping track of leading zeros.

**Definition C4.4.2.2.16 (unnormalized arithmetic, TAOCP eqs. 4.2.2-(48) to (51)).** In unnormalized arithmetic a number $u=f_u\,b^{e_u}$ may have leading zeros in its fraction, and $l_u$ is the largest integer at most $p$ with $|f_u|<b^{-l_u}$. Addition and subtraction are done as in Section 4.2.1 but without any shift to the left, so the exponent of the result is $\max(e_u,e_v)$ or one more. A product or a quotient is scaled so that it has exactly $\max(l_u,l_v)$ leading zeros, which gives the exponent $e_u+e_v-\min(l_u,l_v)$ or one less for the product, and $e_u-e_v-l_u+l_v+\max(l_u,l_v)$ or one more for the quotient. A zero result is an unnormalized zero, which says that no digit of it is known. Put $\delta_u=\tfrac12b^{e_u-p}$, half a unit in the last written place of $u$.

Node: 4.2.2-def-unnormalized · Lean: not yet stated

Let $b=10$, $p=4$ and write a number as $(e,f)$ for $f\cdot10^{e}$. The difference $(0,.5772)\ominus(0,.5768)$ is $(0,.0004)$: the exponent stays $0$ and there are three leading zeros, so one significant digit is left. Normalized arithmetic gives $(-3,.4000)$, which shows four digits and hides that the three trailing ones are zeros by construction. Each digit of an unnormalized result that is not a leading zero is a digit that the operands could support.

The error of each operation is at most $\delta$ of its result: $|(u\oplus v)-(u+v)|\le\delta_{u\oplus v}$, and the same for the other three operations. This bound depends on the written exponent of the result, not only on its value, and the same bound holds for normalized arithmetic. The arithmetic does not cure all errors: it can report more accuracy than there is, for example in the sum of many small numbers of about the same size, and it often reports less accuracy than normalized arithmetic achieves. Exercises 4.2.2-14 and 4.2.2-18 are about the laws of the unnormalized operations. The approximate associative law, which fails for normalized addition, does hold here.

**Theorem C4.4.2.2.17 (the approximate associative law of unnormalized addition, TAOCP eq. 4.2.2-(52)).** In unnormalized arithmetic, $(u\oplus v)\oplus w\approx u\oplus(v\oplus w)$ $(\epsilon)$ for every $\epsilon\ge b^{2-p}+b^{-p}$, where the scale of a result is the power of $b$ of its written exponent.

Node: 4.2.2-(52) · Lean: not yet stated

The reason is that addition never shifts left, so the written exponent of a sum controls its error, and the two orders of addition produce exponents that differ by at most $2$.

*Proof.* Let $x=u\oplus v$ and $y=x\oplus w$. Addition never shifts left, so $e_y\ge e_x$ and $\delta_x\le\delta_y$. Then $|y-(u+v+w)|\le|y-(x+w)|+|x-(u+v)|\le\delta_y+\delta_x\le2\delta_y$. In the same way $z=u\oplus(v\oplus w)$ has $|z-(u+v+w)|\le2\delta_z$. Each addition raises the largest exponent by $0$ or $1$, so both $e_y$ and $e_z$ lie between $E=\max(e_u,e_v,e_w)$ and $E+2$, and they differ by at most $2$. Let $e=\min(e_y,e_z)$. Then $|y-z|\le2\delta_y+2\delta_z=b^{e_y-p}+b^{e_z-p}\le(b^{-p}+b^{2-p})\,b^{e}$, and $b^e$ is the smaller scale. $\square$

For $b=10$ and $p=4$ the law holds with $\epsilon=0.0101$. For normalized addition no fixed $\epsilon$ works, because a cancellation can make the exponent of one of the two results much smaller than that of the other.

Interval arithmetic gives a guarantee instead of an estimate. Every operation returns an interval that holds all results the exact operation could give.

**Definition C4.4.2.2.18 (interval arithmetic, TAOCP Section 4.2.2C).** An interval is a pair $[a\,..\,c]$ of floats with $a\le c$, and it stands for every real $x$ with $a\le x\le c$. Let $\bigtriangledown x$ be the largest float at most $x$ and $\bigtriangleup x$ the smallest float at least $x$. For intervals $X=[a_1\,..\,c_1]$ and $Y=[a_2\,..\,c_2]$ put $X+Y=[\bigtriangledown(a_1+a_2)\,..\,\bigtriangleup(c_1+c_2)]$ and $X-Y=[\bigtriangledown(a_1-c_2)\,..\,\bigtriangleup(c_1-a_2)]$. Let $P$ be the four products $a_1a_2,a_1c_2,c_1a_2,c_1c_2$, and put $XY=[\bigtriangledown\min P\,..\,\bigtriangleup\max P]$. If $0\notin Y$, let $Q$ be the four quotients $a_1/a_2,a_1/c_2,c_1/a_2,c_1/c_2$ and put $X/Y=[\bigtriangledown\min Q\,..\,\bigtriangleup\max Q]$. If $0\in Y$ the quotient signals a division by zero.

Node: 4.2.2-def-interval · Lean: not yet stated

That the definition does what it is meant to do is the content of a short theorem.

**Theorem C4.4.2.2.19 (the interval of an operation holds every result).** If $x\in X$ and $y\in Y$ then $x+y\in X+Y$, $x-y\in X-Y$, $xy\in XY$ and, if $0\notin Y$, $x/y\in X/Y$.

Node: 4.2.2-thm-interval-ops · Lean: not yet stated

*Proof.* For the sum, $a_1+a_2\le x+y\le c_1+c_2$, and rounding the lower end down and the upper end up keeps the inequalities. The difference is the same with $a_1-c_2\le x-y\le c_1-a_2$. For the product fix $y$: the function $x\mapsto xy$ is linear, so it takes its extremes at $a_1$ and $c_1$. Then fix $x\in\{a_1,c_1\}$: $y\mapsto xy$ is linear, so the extremes are at $a_2$ and $c_2$. So $\min P\le xy\le\max P$. For the quotient, $Y$ lies on one side of $0$, the function $1/y$ is monotone there, and the same two steps apply to $x\cdot(1/y)$. Rounding outward keeps the bounds. $\square$

An interval operation costs about twice a rounded operation. The enclosure is rigorous, but it is not tight when the two operands are not independent, as the following cases show.

**Example C4.4.2.2.20 (the width grows although the answer is a point).** Let $b=10$, $p=3$ and $X=[1.00\,..\,1.02]$. Then $X-X=[1.00-1.02\,..\,1.02-1.00]=[-0.02\,..\,0.02]$, although $x-x=0$ for every $x\in X$. The width is $0.04$ and the width of $X$ is $0.02$. For the product take $X=[-1.00\,..\,2.00]$. The four products are $1,-2,-2,4$, so $XX=[-2\,..\,4]$, but $x^2$ lies in $[0\,..\,4]$ on $X$. A dividing example: $[1.00\,..\,1.02]/[3.00\,..\,3.00]=[\bigtriangledown(1/3)\,..\,\bigtriangleup(0.34)]=[0.333\,..\,0.340]$.

Node: 4.2.2-ex-interval-trap · Lean: not yet stated

The result is correct and wide. A program that needs a tight bound has to rewrite the formula so that each variable occurs once, or split the interval.

### The exercises

Exercises 4.2.2-1 to 4.2.2-3 are proofs and a value about the laws of the rounded operations and are the first to try. Exercises 4.2.2-11 and 4.2.2-12 ask for the parts of Lemma C4.4.2.2.10 and Theorem C4.4.2.2.12 that the proofs above carry out, so try them before reading those proofs. Exercise 4.2.2-25 is about the loss of digits in a subtraction of near numbers. Exercises 4.2.2-16 and 4.2.2-30 ask for a computation by machine, and the long rows, such as 4.2.2-18, lead past the text.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.2.2-1 | 18 | M | K1 | not yet stated | X2, Exercise 4.2.2-1 |
| 4.2.2-2 | 20 | M | K1 | not yet stated | X2, Exercise 4.2.2-2 |
| 4.2.2-3 | 20 | M | K3 | not yet stated | X2, Exercise 4.2.2-3 |
| 4.2.2-4 | 10 |  | K2 | not yet stated | X2, Exercise 4.2.2-4 |
| 4.2.2-5 | 20 | M | K2 | not yet stated | X2, Exercise 4.2.2-5 |
| 4.2.2-6 | 22 | M | K2 | not yet stated | X2, Exercise 4.2.2-6 |
| 4.2.2-7 | 21 | M | K3 | not yet stated | X2, Exercise 4.2.2-7 |
| 4.2.2-8 | 20 | ▶ | K3 | not yet stated | X2, Exercise 4.2.2-8 |
| 4.2.2-9 | 22 | M | K1 | not yet stated | X2, Exercise 4.2.2-9 |
| 4.2.2-10 | 25 | ▶ M | K3 | not yet stated | X2, Exercise 4.2.2-10 |
| 4.2.2-11 | 20 | M | K1 | not yet stated | X2, Exercise 4.2.2-11 |
| 4.2.2-12 | 24 | M | K1 | not yet stated | X2, Exercise 4.2.2-12 |
| 4.2.2-13 | 25 | ▶ M | K1 | not yet stated | X2, Exercise 4.2.2-13 |
| 4.2.2-14 | 27 | M | K3 | not yet stated | X2, Exercise 4.2.2-14 |
| 4.2.2-15 | 24 | ▶ M | K2 | not yet stated | X2, Exercise 4.2.2-15 |
| 4.2.2-16 | 28 | M | K8 | not yet stated | X2, Exercise 4.2.2-16 |
| 4.2.2-17 | 28 |  | K6 | not yet stated | X2, Exercise 4.2.2-17 |
| 4.2.2-18 | 40 | M | K9 | not yet stated | X2, Exercise 4.2.2-18 |
| 4.2.2-19 | 30 | ▶ M | K1 | not yet stated | X2, Exercise 4.2.2-19 |
| 4.2.2-20 | 25 |  | K3 | not yet stated | X2, Exercise 4.2.2-20 |
| 4.2.2-21 | 35 | M | K5 | not yet stated | X2, Exercise 4.2.2-21 |
| 4.2.2-22 | 30 | M | K3 | not yet stated | X2, Exercise 4.2.2-22 |
| 4.2.2-23 | 26 | ▶ M | K2 | not yet stated | X2, Exercise 4.2.2-23 |
| 4.2.2-24 | 27 | M | K5 | not yet stated | X2, Exercise 4.2.2-24 |
| 4.2.2-25 | 15 | ▶ | informal | not yet stated | X2, Exercise 4.2.2-25 |
| 4.2.2-26 | 21 | M | K1 | not yet stated | X2, Exercise 4.2.2-26 |
| 4.2.2-27 | 27 | M | K1 | not yet stated | X2, Exercise 4.2.2-27 |
| 4.2.2-28 | 30 | HM | K1 | not yet stated | X2, Exercise 4.2.2-28 |
| 4.2.2-29 | 25 | ▶ M | K3 | not yet stated | X2, Exercise 4.2.2-29 |
| 4.2.2-30 | 30 | ▶ M | K8 | not yet stated | X2, Exercise 4.2.2-30 |
| 4.2.2-31 | 25 | M | informal | not yet stated | X2, Exercise 4.2.2-31 |
| 4.2.2-32 | 21 | M | K3 | not yet stated | X2, Exercise 4.2.2-32 |

### Lean

No rounded operation, relation or theorem of this chapter has a Lean statement. The results rest on the proofs above and, for Theorems A to D, on the enumeration of small formats in the table after Theorem C4.4.2.2.14, so they are not machine-checked proofs.

### Notes and history

A computed result has three kinds of error: the error of the input data, the rounding error of each operation, and the error of the method, such as the cut of an infinite series. This section treats the second kind and, with the two arithmetics above, a way to follow the first. Operands that depend on each other make the errors cancel or add in ways that no analysis of single operations can see: for every float $x$ the difference $x\ominus x$ is $0$, however bad the value $x$ is as an approximation. The loss of digits in a subtraction of near numbers is the subject of Exercise 4.2.2-25.

Node: 4.2.2-note-errors · Lean: not yet stated

Tannery in 1894 rounded a dropped digit $5$ up, and Scarborough in 1930 is the first known source of the rule to round to even in the ambiguous case. The first analysis of floating point arithmetic is by Bauer and Samelson in 1953, and Wilkinson applied such an analysis to large calculations in 1963. Welford gave the recurrence for the variance in 1962. The relations of near equality are close to ideas of van Wijngaarden from 1966. Theorems A and B were inspired by work of Møller in 1965, Theorem C is due to Dekker in 1971, and Linnainmaa extended the three theorems in 1974. Kahan introduced Theorem D in unpublished notes, and Reiser and Knuth proved it in 1975. Unnormalized arithmetic was proposed by Bauer and Samelson and used by Carr at the University of Michigan in 1953, and the MANIAC III computer had it in hardware. Early work on interval arithmetic includes papers of Gibb in 1961 and Chartres in 1966 and the book Interval Analysis of Moore in 1966.

Node: 4.2.2-note-history · Lean: not yet stated
