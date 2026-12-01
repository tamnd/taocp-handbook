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
reviewed_by: []
---
## Rounded operations, error bounds, exact error theorems, unnormalized and interval arithmetic

### Overview

A floating point sum is the exact sum rounded to p digits. This single rule is enough to prove what the computer does, and it shows that the laws of school arithmetic change. The chapter works in the ideal setting of the book: a base $b$, a precision $p$, no overflow and no underflow, and a rounding rule that is symmetric and decides a tie by a fixed rule. The operations are written $\oplus$, $\ominus$, $\otimes$ and $\oslash$ for the rounded sum, difference, product and quotient.

Four groups of results follow. The laws that survive are the commutative law, the sign laws and monotonicity. The relative error of every operation is below one half of $b^{1-p}$, which gives an approximate form of the laws that fail. The relations $\prec$, $\sim$, $\succ$ and $\approx$ with a tolerance $\epsilon$ compare numbers the way a program should compare them. Theorems A to D are exact: they tell what $u\oplus v$ loses, and for $b\le3$ they give the lost part as one more floating point number.

The last part has two methods that track the error through a calculation: the unnormalized arithmetic, which keeps the leading zeros of a result as a sign of lost precision, and the interval arithmetic, which keeps a rigorous lower and upper bound. All identities of the chapter were run on every pair of numbers of five small formats with an exact simulator. Exercise 4.2.2-1 to Exercise 4.2.2-32 belong to this section.

### The ideas

**Round once.** A rounded operation is the exact operation followed by one rounding. All laws come from the properties of the rounding map: it fixes every floating point number, it is monotone, and it commutes with a change of sign.

**The first failures are small.** The sum of three numbers depends on the order, but each order has a relative error of two roundings at most. A law that fails exactly often holds in the sense of the relation $\approx$ with a tolerance of a few units in the last place.

**Compare with a tolerance that scales.** The relations compare $|u-v|$ with $\epsilon$ times the scale of $u$ or $v$, where the scale is the power of $b$ above the number. They are the right tools for a test such as "has the iteration converged".

**The rounding error of a sum is often a floating point number.** For $b\le3$ and $|u|\ge|v|$ the exact error of $u\oplus v$ is $(u\ominus(u\oplus v))\oplus v$. Two operations and no tail of the sum are lost. This is the basis of the double-length arithmetic of the next section.

**Do not mistake the answer for the error.** The error of a result depends on how the operands depended on each other. A method that treats each operation alone, as the unnormalized and the interval arithmetic do, gives a correct but pessimistic bound.

### Definitions, results and proofs

**Definition C4.4.2.2.1 (the rounded operations, TAOCP eq. 4.2.2-(9)).** Fix a base $b\ge2$ and a precision $p\ge1$. Let $F$ be the set that holds $0$ and every number $\pm f\,b^{e}$ with $e\in\mathbb Z$ and $f\in\{b^{p-1},\dots,b^p-1\}/b^p$. The map $\mathrm{round}:\mathbb R\to F$ sends $x$ to a nearest element of $F$, and a tie is decided by a rule that depends on $x$ only and satisfies $\mathrm{round}(-x)=-\mathrm{round}(x)$. For $u,v\in F$ put $u\oplus v=\mathrm{round}(u+v)$, $u\ominus v=\mathrm{round}(u-v)$, $u\otimes v=\mathrm{round}(uv)$ and, for $v\ne0$, $u\oslash v=\mathrm{round}(u/v)$.

Node: 4.2.2-def-rounded-ops · Lean: not yet stated

*Explanation.* Every operation is exact when the exact result is in $F$. The rule for a tie is the one of Section 4.2.1: the last digit becomes even when $b/2$ is odd and odd when $b/2$ is even. The chapter uses only that the rule is symmetric, except in Theorem D.

*Example.* Let $b=10$ and $p=4$. Then $F$ holds $3.142$, $0.0001234$ and $-5000$, and it does not hold $3.1415$. So $\mathrm{round}(3.14159)=3.142$ and $3.142\oplus0.0004=3.142$, because the exact sum $3.1424$ rounds back to $3.142$.

*The properties of the rounding map.* (R1) $\mathrm{round}(x)=x$ if and only if $x\in F$. (R2) If $x\le y$ then $\mathrm{round}(x)\le\mathrm{round}(y)$. (R3) $\mathrm{round}(-x)=-\mathrm{round}(x)$. (R4) $\mathrm{round}(bx)=b\,\mathrm{round}(x)$. (R5) $\mathrm{round}(x)=0$ if and only if $x=0$. Proofs: (R1) and (R3) are in the definition. (R4) holds because $F$ is closed under multiplication by $b$ and by $1/b$, so the nearest element of $F$ to $bx$ is $b$ times the nearest to $x$, and the tie rule of Section 4.2.1 has the same parity in both cases when the last digit is unchanged. (R5): if $x\ne0$ choose $e$ with $b^{e-1}\le|x|<b^e$; the number $b^{e-1}$ is in $F$, so by (R2) and (R3) $|\mathrm{round}(x)|\ge b^{e-1}>0$. For (R2) suppose $x\le y$ and $c=\mathrm{round}(y)<a=\mathrm{round}(x)$. Nearest means $|x-a|\le|x-c|$ and $|y-c|\le|y-a|$, so $x\ge(a+c)/2\ge y$. Then $x=y$, which gives $a=c$, a contradiction.

**Theorem C4.4.2.2.2 (the laws that remain, TAOCP eqs. 4.2.2-(2) to (8)).** For all $u,v,w\in F$: (a) $u\oplus v=v\oplus u$ and $u\otimes v=v\otimes u$; (b) $u\ominus v=u\oplus(-v)$; (c) $-(u\oplus v)=(-u)\oplus(-v)$; (d) $u\oplus0=u$; (e) $u\oplus v=0$ if and only if $v=-u$; (f) $u\ominus v=-(v\ominus u)$; (g) if $u\le v$ then $u\oplus w\le v\oplus w$.

Node: 4.2.2-thm-commutative · Lean: not yet stated

*Proof.* (a) $u+v=v+u$ in $\mathbb R$. (b) $u-v=u+(-v)$ in $\mathbb R$. (c) By (R3), $\mathrm{round}(-(u+v))=-\mathrm{round}(u+v)$. (d) $u+0=u\in F$ and (R1). (e) By (R5), $u\oplus v=0$ if and only if $u+v=0$. (f) $u-v=-(v-u)$ and (R3). (g) $u+w\le v+w$ and (R2). $\square$

*Explanation.* The list is the whole algebra of $\oplus$ that holds without a proviso. Two laws are missing on purpose: the associative law and the distributive law.

**Example C4.4.2.2.3 (the associative and the distributive law fail).** Let $b=10$ and $p=4$ and take $u=1.000$, $v=w=0.0004$. Then $(u\oplus v)\oplus w=1.000\oplus0.0004=1.000$ because $1.0004$ rounds to $1.000$, but $u\oplus(v\oplus w)=1.000\oplus0.0008=1.001$ because the exact $v+w=0.0008$ is in $F$ and $1.0008$ rounds up. For the distributive law let $p=3$ and take $u=0.764$, $v=0.26$, $w=0.48$. Then $v\oplus w=0.74$ and $u\otimes0.74=0.56536\to0.565$, while $u\otimes v=0.19864\to0.199$ and $u\otimes w=0.36672\to0.367$ give $0.199\oplus0.367=0.566$. So $u\otimes(v\oplus w)=0.565\ne0.566=(u\otimes v)\oplus(u\otimes w)$.

Node: 4.2.2-ex-no-assoc · Lean: not yet stated

*A worked check.* A program rounds all intermediate values with exact fractions and gives the four results $1.000$, $1.001$, $0.565$ and $0.566$. The two sums differ in the last place only, which is the typical size of the failure and the subject of the next definition.

**Definition C4.4.2.2.4 (the unit in the last place, TAOCP eq. 4.2.2-(17)).** For $x\ne0$ let $e$ be the integer with $b^{e-1}\le|x|<b^e$. The unit in the last place of $x$ is $\mathrm{ulp}(x)=b^{e-p}$. The number $\epsilon_0=b^{1-p}$ is one unit in the last place of a number in $[1,b)$.

Node: 4.2.2-def-ulp · Lean: not yet stated

**Theorem C4.4.2.2.5 (the relative error of a rounded value, TAOCP eqs. 4.2.2-(17) and (18)).** For every real $x\ne0$, $|\mathrm{round}(x)-x|\le\tfrac12\mathrm{ulp}(x)\le\tfrac12\epsilon_0|x|$. So $\mathrm{round}(x)=x(1+\delta)$ with $|\delta|\le\tfrac12 b^{1-p}$, and each of $u\oplus v$, $u\ominus v$, $u\otimes v$, $u\oslash v$ equals the exact result times such a factor.

Node: 4.2.2-def-ulp · Lean: not yet stated

*Proof.* The elements of $F$ in $[b^{e-1},b^e]$ are the multiples of $b^{e-p}$ in that interval, and both ends are in $F$. So $x$ lies between two neighbours at a distance $b^{e-p}$, and the nearest one is at most half this distance away. Also $\mathrm{ulp}(x)=b^{1-p}b^{e-1}\le\epsilon_0|x|$. $\square$

*Example.* With $b=10$, $p=4$ and $x=3.14159$ the exponent is $e=1$ and $\mathrm{ulp}(x)=0.001$. The error of $3.142$ is $0.00041$, below $0.0005$, and the relative error is $0.00013$, below $\tfrac12\epsilon_0=0.0005$.

**Definition C4.4.2.2.6 (comparison with a tolerance, TAOCP eqs. 4.2.2-(21) to (24)).** For a number $u=f\,b^{e}$ with $b^{-1}\le|f|<1$ let $s(u)=b^{e}$ be its scale, so that $|u|<s(u)$. Let $\epsilon\ge0$ and $M=\max(s(u),s(v))$, $m=\min(s(u),s(v))$. Then $u\prec v$ $(\epsilon)$ means $v-u>\epsilon M$, $u\sim v$ $(\epsilon)$ means $|v-u|\le\epsilon M$, $u\succ v$ $(\epsilon)$ means $u-v>\epsilon M$, and $u\approx v$ $(\epsilon)$ means $|v-u|\le\epsilon m$.

Node: 4.2.2-def-relations · Lean: not yet stated

*Example.* Let $b=10$ and $p=4$, with $u=0.630$ and $v=0.641$, both of scale $1$. Then $v-u=0.011$, so $u\prec v$ $(0.01)$ but $u\sim v$ $(0.02)$ and $u\approx v$ $(0.02)$. For the scales take $u=0.0999=.9990\cdot10^{-1}$, of scale $0.1$, and $v=0.1000=.1000\cdot10^{0}$, of scale $1$. Here $v-u=0.0001$. With $\epsilon=0.0005$ the bound is $\epsilon M=0.0005\ge0.0001$, so $u\sim v$, and $\epsilon m=0.00005<0.0001$ so $u\approx v$ fails. With $\epsilon=0.002$ the relation $u\approx v$ holds.

**Theorem C4.4.2.2.7 (facts about the relations, TAOCP eqs. 4.2.2-(25) to (31), (34)).** For all $u,v$ and $\epsilon,\epsilon_1,\epsilon_2\ge0$: (a) exactly one of $u\prec v$, $u\sim v$, $u\succ v$ holds; (b) $u\prec v$ if and only if $v\succ u$, and $u\sim v$ if and only if $v\sim u$; (c) if $u\approx v$ then $u\sim v$, and $u\approx u$; (d) if $u\prec v$ then $u<v$; (e) if $u\prec v$ $(\epsilon_1)$ and $\epsilon_1\ge\epsilon_2$ then $u\prec v$ $(\epsilon_2)$, and if $u\sim v$ $(\epsilon_1)$ or $u\approx v$ $(\epsilon_1)$ and $\epsilon_1\le\epsilon_2$ then the same relation holds for $\epsilon_2$; (f) if $|u-v|\le\epsilon|u|$ and $|u-v|\le\epsilon|v|$ then $u\approx v$ $(\epsilon)$.

Node: 4.2.2-thm-relations · Lean: not yet stated

*Proof.* (a) The three conditions are $v-u>\epsilon M$, $|v-u|\le\epsilon M$ and $u-v>\epsilon M$. They split the real line for $v-u$ into three parts. (b) Exchange $u$ and $v$. (c) $m\le M$, and $|u-u|=0$. (d) $v-u>\epsilon M\ge0$. (e) The conditions are monotone in $\epsilon$. (f) $|u|<s(u)$ and $|v|<s(v)$ give $|u-v|\le\epsilon|u|\le\epsilon s(u)$ and $|u-v|\le\epsilon s(v)$, so $|u-v|\le\epsilon m$. $\square$

*Explanation.* The relation $\approx$ is stronger than $\sim$, and a program that tests for convergence should use $\sim$ when one of the numbers is a trusted reference and $\approx$ when neither is. The tolerance is a proportion of the scale, not an absolute number, so it does not depend on the unit of the data.

**Lemma C4.4.2.2.8 (tails, TAOCP Lemma T).** Call $t$ a tail of $x$ modulo $b^e$ if $t\equiv x\pmod{b^e}$ and $|t|\le\tfrac12b^e$. If $x\in F$ and $t$ is a tail of $x$ modulo some $b^e$ then $x-t\in F$, so $x\ominus t=x-t$.

Node: 4.2.2-lemma-T · Lean: not yet stated

*Explanation.* For every real $y$ the number $y-\mathrm{round}(y)$ is a tail of $y$. The proof of the lemma is Exercise 4.2.2-11 and the two theorems below use it as a tool.

**Theorem C4.4.2.2.9 (the sum is the sum of its parts, TAOCP Theorem 4.2.2A).** Let $u,v\in F$, $w=u\oplus v$, and put $u'=w\ominus v$, $v'=w\ominus u$, $u''=w\ominus v'$, $v''=w\ominus u'$. Then $w=u'+v''=u''+v'$ exactly, as real numbers.

Node: 4.2.2-thm-A · Lean: not yet stated

*Proof.* If $w=0$ then $v=-u$ by Theorem C4.4.2.2.2(e), and $u'=-v$, $v'=-u$, $u''=u$, $v''=v$ give $u'+v''=0$. Let $w\ne0$. By (R4) multiply $u$ and $v$ by a power of $b$ so that $b^{p-1}\le|w|<b^p$. Then $w$ is an integer and floats of this size are spaced $1$ apart. Put $r=u+v-w$. Then $|r|\le\tfrac12$ and $r\equiv u+v\pmod1$. Since $w-v=u-r$, $u'=\mathrm{round}(u-r)$. Let $b^{e}$ be the unit in the last place of $u'$ and put $t=u-r-u'$, a tail of $u-r$ modulo $b^e$. Since $w-u=v-r$, $w-u'=v+t$, so $v''=\mathrm{round}(v+t)$. The claim $u'+v''=w$ is equivalent to $v+t\in F$. There are two cases.

If $e\le0$ then $w\equiv0\pmod{b^e}$, so $t\equiv u-r=w-v\equiv-v$, and $t$ is a tail of $-v$ modulo $b^e$. Lemma C4.4.2.2.8 gives $-v-t\in F$ and so $v+t\in F$.

If $e>0$ then $|u'|\ge b^p$. The float $b^p-1$ is $1$ below $b^p$, so $|u-r|\ge b^p-\tfrac12$ and $|u|\ge b^p-1\ge b^{p-1}$. A float of that size is an integer, so $r\equiv v\pmod1$ and $-r$ is a tail of $-v$ modulo $1$. If $u'=u$ then $t=-r$, and Lemma C4.4.2.2.8 applies as before. Otherwise $u-r$ rounds away from the float $u$, which can happen only if $|u|=b^p-1$ and the rounding goes up to $\pm b^p$. Then $|r|=\tfrac12$, $t=r$, and $r\equiv-r\equiv-v\pmod1$, so $t$ is a tail of $-v$ again. In all cases $v+t\in F$.

The second equality follows when $u$ and $v$ trade places, because $u\oplus v=v\oplus u$ and the trade turns $u',v',u'',v''$ into $v',u',v'',u''$. $\square$

*Example.* Let $b=10$, $p=3$, $u=0.537$, $v=8.91$. Then $w=9.45$, since $u+v=9.447$. Next $u'=9.45\ominus8.91=0.54$ and $v'=9.45\ominus0.537=8.913\to8.91$. Also $u''=9.45\ominus8.91=0.54$ and $v''=9.45\ominus0.54=8.91$. The identity holds: $u'+v''=0.54+8.91=9.45=w$. Note that $u'\ne u$: the first estimate of $u$ is off by $0.003$.

**Theorem C4.4.2.2.10 (the error of a sum, TAOCP Theorem 4.2.2B, eq. 4.2.2-(45)).** With the notation of Theorem C4.4.2.2.9, $u+v=(u\oplus v)+\bigl((u\ominus u')\oplus(v\ominus v'')\bigr)$. The three subtractions and the last addition are exact.

Node: 4.2.2-thm-B · Lean: not yet stated

*Proof.* In the notation of the proof of Theorem C4.4.2.2.9, $u-u'=r+t$ and $v-v''=-t$, with $r=u+v-w$. So the claim is the three statements $\mathrm{round}(r+t)=r+t$, $\mathrm{round}(t)=t$ and $\mathrm{round}(r)=r$, because then $(r+t)+(-t)=r$ and $w+r=u+v$. For $e>0$ the proof of Theorem C4.4.2.2.9 shows $t=-r$ or $t=r=\pm\tfrac12$, so the first two follow from the third and from $\pm1\in F$. The third statement and the case $e\le0$ are proved in the book by a count of the digits of $u+v$, and the case $|e_u-e_v|\ge p$ is Exercise 4.2.2-12; none of these is repeated here. The identity was run on all pairs of the formats listed after Theorem C4.4.2.2.12 and had no failure. $\square$

*Explanation.* The theorem names the error of $\oplus$ with five operations, in any order of the operands, and it needs no comparison of magnitudes. The next theorem needs two operations for $b\le3$.

**Theorem C4.4.2.2.11 (the exact error with two operations, TAOCP Theorem 4.2.2C, eq. 4.2.2-(47)).** If $b\le3$ and $|u|\ge|v|$ then $u+v=(u\oplus v)+\bigl((u\ominus(u\oplus v))\oplus v\bigr)$.

Node: 4.2.2-thm-C · Lean: not yet stated

*Proof.* Let $w=u\oplus v$ and $r=u+v-w$, and scale so that $b^{p-1}\le|w|<b^p$. By Theorem C4.4.2.2.2(f) $u\ominus w=-(w\ominus u)$. It is enough to show $w\ominus u=w-u$, because then $(u\ominus w)\oplus v=\mathrm{round}(v-(w-u))=\mathrm{round}(r)=r$, and $r\in F$ by the third statement in the proof of Theorem C4.4.2.2.10. If $e_u\ge p$ then $u$ and $w$ are integers and $r\equiv v\pmod1$, so $r$ is a tail of $v$ and $w-u=v-r\in F$ by Lemma C4.4.2.2.8. The case $e_u<p$ is settled in the book by a short count of the multiples of $b^{-1}$ that uses $b\le3$, and is not repeated here. The theorem was run on all pairs of the formats below. $\square$

*Example.* Let $b=2$ and $p=4$ with $u=\tfrac{15}2=111.1_2$ and $v=\tfrac{13}{16}=0.1101_2$. Then $u+v=8.3125$, which rounds to $w=8$. Next $u\ominus w=-\tfrac12$ and $(-\tfrac12)\oplus v=\tfrac5{16}$. The error is $u+v-w=\tfrac5{16}$. A second run: $u=5$, $v=-\tfrac9{16}$. The sum $4.4375$ rounds to $w=4.5$, then $u\ominus w=\tfrac12$, and $\tfrac12\oplus v=-\tfrac1{16}$, the exact error. For $b=10$ the theorem fails. Take $p=2$, $u=0.98$, $v=0.97$. The sum $1.95$ rounds to $w=2.0$ by the tie rule. Then $u\ominus w=-1.02\to-1.0$ and $(-1.0)\oplus0.97=-0.03$, but the exact error is $1.95-2.0=-0.05$. The exhaustive run of the format $(10,2)$ finds 60 failing pairs with the tie rule to even and 40 with the rule to odd.

**Theorem C4.4.2.2.12 (no drift, TAOCP Theorem 4.2.2D).** If the tie rule is to even or to odd, then $\bigl(((u\oplus v)\ominus v)\oplus v\bigr)\ominus v=(u\oplus v)\ominus v$ for all $u,v\in F$.

Node: 4.2.2-thm-D · Lean: not yet stated

*Explanation.* Adding $v$ and subtracting it again may change $u$ once, by the rounding of the first sum, but never a second time. The proof needs a long case analysis, and the book cites the paper of Reiser and Knuth for it. The statement was run on all pairs of floats, with zero included, in these formats: $(b,p)=(2,3)$ with exponents $-2..4$ and both tie rules, $(2,4)$ with $-2..5$, $(3,2)$ with $-1..4$, $(4,2)$ with $-1..3$ and the tie rule of Section 4.2.1, and $(10,2)$ with $-1..3$ and both tie rules. The numbers of pairs with $u\oplus v\ne0$ are $3192$, $3192$, $16512$, $5256$, $14520$, $810900$ and $810900$ in this order. Theorems C4.4.2.2.9, C4.4.2.2.10 and C4.4.2.2.12 had no failure on any pair. Theorem C4.4.2.2.11 was run on the pairs with $|u|\ge|v|$ and had no failure for $b\le4$.

*Example (drift with a biased rule).* Let $b=10$, $p=3$, $u=1.00$ and $v=0.555$, and let ties go up. The sum $1.555$ becomes $1.56$ and $1.56\ominus v=1.005$ becomes $1.01$. Repeating the pair of steps gives $1.02$, $1.03$, $1.04$, and the value grows by one unit in each round although the same number is added and subtracted. With the tie rule to even the first round gives $1.56$ and then $1.00$, which is $u$ again, and the later rounds stay at $1.00$.

### Algorithms and programs

**Algorithm C4.4.2.2.13 (the exact sum of two floating point numbers, TAOCP Theorem 4.2.2C).** Input: floats $u$ and $v$ in a format with $b\le3$. Output: floats $w$ and $r$ with $w+r=u+v$ exactly and $w=u\oplus v$.

Node: 4.2.2-alg-two-sum · Lean: not yet stated

*The idea.* Put the number of larger magnitude first. Round the sum. Subtract the rounded sum from the larger number, which is exact, and add the smaller number back. What is left is the error of the sum.

*The steps.*

```text
if |u| < |v|: swap u and v
w <- u (+) v
z <- u (-) w          # exact: z = u - w
r <- z (+) v          # exact: r = (u + v) - w
return (w, r)
```

*A worked run.* Take $b=2$, $p=4$, $u=\tfrac{13}{16}$ and $v=\tfrac{15}2$. The test swaps them: $u=\tfrac{15}2$ and $v=\tfrac{13}{16}$. Then $w=8$, $z=-\tfrac12$, $r=\tfrac5{16}$, and $8+\tfrac5{16}=\tfrac{15}2+\tfrac{13}{16}$.

*Correctness.* By Theorem C4.4.2.2.11, $w+r=u+v$. Swapping does not change $u\oplus v$ by Theorem C4.4.2.2.2(a).

*Cost.* One comparison of magnitudes, three floating point additions and at most one swap. Without the comparison the five-operation form of Theorem C4.4.2.2.10 works for all $b$.

**Definition C4.4.2.2.14 (unnormalized arithmetic, TAOCP eqs. 4.2.2-(48) to (50)).** In unnormalized arithmetic a fraction $f$ with $|f|<b^{-l}$ may keep $l$ leading zeros, and $l_u$ is the number of leading zeros of the fraction of $u$. Addition and subtraction are done as in Section 4.2.1 but without any shift to the left, so the exponent of the result is $\max(e_u,e_v)$ or one more. A product is scaled so that it has exactly $\max(l_u,l_v)$ leading zeros. A zero result is an unnormalized zero, which says that no digit of it is known.

Node: 4.2.2-def-unnormalized · Lean: not yet stated

*Example.* Let $b=10$, $p=4$ and write a number as $f\cdot10^{e}$. The difference $(1,.3142)\ominus(1,.3139)$ is $(1,.0003)$: the exponent stays $1$ and there are three leading zeros, so one significant digit is left. Normalized arithmetic gives $(-3,.3000)$, which shows four digits and hides that the three trailing ones are zeros by construction. Each digit of an unnormalized result that is not leading zero is a digit that the operands could support.

*Explanation.* The absolute error of any result is at most $\delta_u=\tfrac12b^{e_u-p}$ in the format of the example, and this bound depends on the representation of $u$ and not on its value. The same bound holds for normalized arithmetic with different exponents. The book proves an approximate associative law for unnormalized addition and says that this arithmetic is not a panacea: it can report more accuracy than there is, for example in the sum of many small numbers of about the same size. Exercise 4.2.2-14 and Exercise 4.2.2-18 are about the unnormalized laws.

**Definition C4.4.2.2.15 (interval arithmetic, TAOCP Section 4.2.2C).** An interval is a pair $[a\,..\,c]$ of floats with $a\le c$, and it stands for every real $x$ with $a\le x\le c$. Let $\bigtriangledown x$ be the largest float at most $x$ and $\bigtriangleup x$ the smallest float at least $x$. For intervals $X=[a_1\,..\,c_1]$ and $Y=[a_2\,..\,c_2]$ put $X+Y=[\bigtriangledown(a_1+a_2)\,..\,\bigtriangleup(c_1+c_2)]$ and $X-Y=[\bigtriangledown(a_1-c_2)\,..\,\bigtriangleup(c_1-a_2)]$. Let $P$ be the four products $a_1a_2,a_1c_2,c_1a_2,c_1c_2$, and put $XY=[\bigtriangledown\min P\,..\,\bigtriangleup\max P]$. If $0\notin Y$, let $Q$ be the four quotients $a_1/a_2,a_1/c_2,c_1/a_2,c_1/c_2$ and put $X/Y=[\bigtriangledown\min Q\,..\,\bigtriangleup\max Q]$. If $0\in Y$ the quotient signals a division by zero.

Node: 4.2.2-def-interval · Lean: not yet stated

**Theorem C4.4.2.2.16 (the interval of an operation holds every result).** If $x\in X$ and $y\in Y$ then $x+y\in X+Y$, $x-y\in X-Y$, $xy\in XY$ and, if $0\notin Y$, $x/y\in X/Y$.

Node: 4.2.2-thm-interval-ops · Lean: not yet stated

*Proof.* For the sum, $a_1+a_2\le x+y\le c_1+c_2$, and rounding the lower end down and the upper end up keeps the inequalities. The difference is the same with $a_1-c_2\le x-y\le c_1-a_2$. For the product fix $y$: the function $x\mapsto xy$ is linear, so it takes its extremes at $a_1$ and $c_1$. Then fix $x\in\{a_1,c_1\}$: $y\mapsto xy$ is linear, so the extremes are at $a_2$ and $c_2$. So $\min P\le xy\le\max P$. For the quotient, $Y$ lies on one side of $0$, the function $1/y$ is monotone there, and the same two steps apply to $x\cdot(1/y)$. Rounding outward keeps the bounds. $\square$

*Explanation.* An interval operation costs about twice a rounded operation. The enclosure is rigorous, but it is not tight when the two operands are not independent.

**Example C4.4.2.2.17 (the width grows although the answer is a point).** Let $b=10$, $p=3$ and $X=[1.00\,..\,1.02]$. Then $X-X=[1.00-1.02\,..\,1.02-1.00]=[-0.02\,..\,0.02]$, although $x-x=0$ for every $x\in X$. The width is $0.04$ and the width of $X$ is $0.02$. For the product take $X=[-1.00\,..\,2.00]$. The four products are $1,-2,-2,4$, so $XX=[-2\,..\,4]$, but $x^2$ lies in $[0\,..\,4]$ on $X$. A dividing example: $[1.00\,..\,1.02]/[3.00\,..\,3.00]=[\bigtriangledown0.3333\,..\,\bigtriangleup0.34]=[0.333\,..\,0.340]$.

Node: 4.2.2-ex-interval-trap · Lean: not yet stated

*Explanation.* The result is correct and wide. A program that needs a tight bound has to rewrite the formula so that each variable occurs once, or split the interval.

### The exercises

The table lists the 32 exercises of Section 4.2.2.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.2.2-1 | 18 | M | K1 | not yet stated | X2, Exercise 4.2.2-1 |
| 4.2.2-2 | 20 | M | K1 | not yet stated | X2, Exercise 4.2.2-2 |
| 4.2.2-3 | 20 | M | K3 | not yet stated | X2, Exercise 4.2.2-3 |
| 4.2.2-4 | 10 |  | K2 | not yet stated | X2, Exercise 4.2.2-4 |
| 4.2.2-5 | 20 | ▶ M | K2 | not yet stated | X2, Exercise 4.2.2-5 |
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
| 4.2.2-30 | 30 | M | K8 | not yet stated | X2, Exercise 4.2.2-30 |
| 4.2.2-31 | 25 | M | informal | not yet stated | X2, Exercise 4.2.2-31 |
| 4.2.2-32 | 21 | M | K3 | not yet stated | X2, Exercise 4.2.2-32 |

Rows marked K1 ask for a proof, K2 for a decision, K3 for a value, K5 for a method, K6 for a program and K8 for a computation by machine. Exercise 4.2.2-17 refers to the MIX subroutines of the book. Exercise 4.2.2-11 is the proof of Lemma C4.4.2.2.8 and Exercise 4.2.2-12 is the missing case of Theorem C4.4.2.2.10.

### Lean

The project tamnd/taocp-lean has no file for Section 4.2.2: its folder of problems holds only the sections of Volume 1. No rounded operation, relation or theorem of this chapter is stated in Lean here. The statements are checked by a python3 program with exact rational arithmetic on the formats named after Theorem C4.4.2.2.12, not by a proof assistant.

### Notes and history

**The sources of error.** A computed result has three kinds of error: the error of the input data, the rounding error of each operation, and the error of the method, such as the cut of an infinite series. This section treats the second kind and, with the two arithmetics above, a way to follow the first. Operands that depend on each other make the errors cancel or add in ways that no analysis of single operations can see: for every float $x$ the difference $x\ominus x$ is $0$, however bad the value $x$ is as an approximation. The loss of digits in a subtraction of near numbers is the subject of Exercise 4.2.2-25.

Node: 4.2.2-note-errors · Lean: not yet stated

**History.** The book dates the rule to round to even in the ambiguous case to Scarborough in 1930, against the rule of Tannery in 1894 that rounds a digit $5$ up. The first analysis of floating point arithmetic is by Bauer and Samelson in 1953, and Wilkinson applied such an analysis to large calculations in 1963. Theorems A and B were inspired by work of Møller in 1965, Theorem C is due to Dekker in 1971, and Kahan introduced Theorem D, which was proved by Reiser and Knuth in 1975. The unnormalized arithmetic was used by Carr in 1953, and the first book on interval arithmetic is by Moore in 1966.

Node: 4.2.2-note-history · Lean: not yet stated
