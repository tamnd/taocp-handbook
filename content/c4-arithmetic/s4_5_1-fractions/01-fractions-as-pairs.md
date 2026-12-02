---
title: Fractions as pairs in lowest terms
follows: "4.5.1"
nodes: [4.5.1-def-fraction, 4.5.1-thm-lowest-terms, 4.5.1-(1), 4.5.1-def-slash, 4.5.1-alg-mul, 4.5.1-alg-add, 4.5.1-alg-div, 4.5.1-ex-run]
sources: [Knu97]
reads_with: []
requires: [P2, P6]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Fractions as pairs in lowest terms

### Overview

Section 4.5 is a short text that argues for exact rational arithmetic, and Section 4.5.1 is its first working section. It fixes the representation of a rational number as a pair $(u/u')$ with $u'>0$ and $\gcd(u,u')=1$. Then it gives the formulas for the product, the quotient, the sum and the difference, in a form that keeps every gcd on small numbers. The section ends with fixed slash and floating slash numbers, a number system built on fractions with a bounded size, and with the mediant rounding rule that picks a representable neighbour. The text uses only the gcd of two integers. Section 4.5.2 computes it, and Section 4.5.3 counts the steps.

### The ideas

**One pair for one number.** Every rational number has many written forms: $\frac12=\frac24=\frac{-3}{-6}$. The convention of the section keeps one of them. The denominator is positive, the two parts have no common factor, and zero is $(0/1)$. Then two numbers are equal if and only if the two pairs are equal as pairs of integers. A test of equality costs two integer comparisons and no multiplication.

**Reduce before you multiply.** To multiply $(u/u')$ by $(v/v')$ the plain way is to form $uv$ and $u'v'$ and to divide both by their gcd. The better way finds the common factor of $u$ and $v'$ and the common factor of $v$ and $u'$ first. Those are the only factors that can cancel, because each fraction is already in lowest terms. The gcd calls then work on single numbers, not on products.

**Add over a common factor of the denominators.** For a sum, the only trouble is the common factor $d_1$ of the two denominators. If $d_1=1$ the plain formula is already in lowest terms. If $d_1>1$ the numerator $t$ of the sum over the denominator $d_1\cdot(u'/d_1)(v'/d_1)$ can share a factor with $d_1$ and with nothing else. So one more gcd, $\gcd(t,d_1)$, finishes the job. It can be done as $\gcd(t \bmod d_1,d_1)$, so $t$ need not even be a single-word number.

**Compare by cross products.** Since both denominators are positive, $u/u'<v/v'$ holds if and only if $uv'<u'v$. The two products are twice as long as the operands. A shortcut that compares rounded quotients $u/u'$ and $v/v'$ in floating point can give a wrong answer when the two fractions are close, so an exact test needs the long products or a few more bits of the quotients (Exercises 4.5.1-1 and 4.5.1-9).

**The cost of exactness.** The pair of an exact result can be twice as long as the pair of each operand, and the lengths add up over a long computation. The answer of a sum or a product needs about $2n$ bits when the operands have $n$ bits. A good test of a package of fraction routines is the inversion of a matrix whose inverse is known in closed form, such as a Cauchy matrix (Exercise 1.2.3-41). So an implementation checks for overflow, or it keeps the numbers in a form of unbounded length. Slash numbers are the other answer: they bound the length of the pair and round to a representable fraction, the way floating point does with the digits.

### Definitions, results and proofs

**Definition C4.4.5.1.1 (a fraction in lowest terms, TAOCP Section 4.5.1).** Two integers $u$ and $v$ are relatively prime, written $u\perp v$, if $\gcd(u,v)=1$. A rational number is written as the pair $(u/u')$ with $u'>0$ and $u\perp u'$. The number zero is written $(0/1)$. The notation $(u/u')$ is the pair, and $u/u'$ is its value.

Node: 4.5.1-def-fraction · Lean: `TAOCP.S4_5_1.reduce`, `TAOCP.S4_5_1.reduce_coprime`, `TAOCP.S4_5_1.reduce_value` (partial)

*Explanation.* Every pair $(a/b)$ with $b\ne0$ gives a rational number $a/b$. The definition picks one pair for each value. The reduced pair of $a/b$ is found by the rule of the next paragraph: change the signs if $b<0$, then divide both parts by $d=\gcd(a,b)$. The facts that this works are: the quotients $a/d$ and $b/d$ are relatively prime (the content of Exercise 4.5.1-2), and the pair with the property is unique.

*Example.* The value $\frac{24}{-36}$ has $b<0$, so change signs to get $\frac{-24}{36}$. Then $\gcd(24,36)=12$ and the reduced pair is $(-2/3)$. The value $\frac{0}{-5}$ becomes $\frac05$, with $\gcd(0,5)=5$, and the pair is $(0/1)$: the rule $\gcd(0,b)=b$ makes zero come out right. The pairs $(-2/3)$ and $(10/-15)$ denote the same value, but only the first one is a fraction in the sense of the definition.

*Proof of uniqueness and existence.* Existence. Let $b>0$ and $d=\gcd(a,b)$. If an integer $e\ge1$ divides both $a/d$ and $b/d$, then $ed$ divides both $a$ and $b$, so $ed\le d$ and $e=1$. Hence $a/d\perp b/d$, and the denominator $b/d$ is positive. For $a=0$ the gcd is $b$, and the pair is $(0/1)$. A negative denominator is changed to a positive one by multiplying both parts by $-1$.

Uniqueness. Let $(u/u')$ and $(v/v')$ be two fractions with the same value. Then $uv'=vu'$. The number $u'$ divides $vu'=uv'$ and $u'\perp u$, so $u'$ divides $v'$. By symmetry $v'$ divides $u'$. Both are positive, so $u'=v'$, and then $u=v$. $\blacksquare$

**Theorem C4.4.5.1.2 (the product, the sum and the quotient are in lowest terms, TAOCP Section 4.5.1).** Let $(u/u')$ and $(v/v')$ be fractions.

- (a) Put $d_1=\gcd(u,v')$ and $d_2=\gcd(u',v)$. Then $w=(u/d_1)(v/d_2)$ and $w'=(u'/d_2)(v'/d_1)$ satisfy $w'>0$, $w\perp w'$ and $w/w'=(u/u')(v/v')$.
- (b) Put $d_1=\gcd(u',v')$, $t=u(v'/d_1)+v(u'/d_1)$ and $d_2=\gcd(t,d_1)$. Then $w=t/d_2$ and $w'=(u'/d_1)(v'/d_2)$ satisfy $w'>0$, $w\perp w'$ and $w/w'=u/u'+v/v'$. If $d_1=1$ then $d_2=1$, $t=uv'+u'v$ and $w'=u'v'$.

Node: 4.5.1-thm-lowest-terms · Lean: `TAOCP.S4_5_1.mulF_value`, `TAOCP.S4_5_1.addF_value` (partial)

*Explanation.* The theorem says that the recommended formulas need no final reduction. Part (a) is the content of Exercise 4.5.1-3 with the second multiplication method of the section, and part (b) is the content of Exercise 4.5.1-6. The difference $u/u'-v/v'$ is the sum with $v$ replaced by $-v$. The quotient $(u/u')\div(v/v')$ with $v\ne0$ is the product of $(u/u')$ and the fraction $(\operatorname{sgn}(v)\,v'/|v|)$, so part (a) covers it. A zero factor is no problem: if $u=0$ then $u'=1$, so $d_1=\gcd(0,v')=v'$ and $d_2=\gcd(1,v)=1$, giving $w=0$ and $w'=v'/v'=1$.

*Example.* Take $(35/54)+(11/90)$. Here $d_1=\gcd(54,90)=18$, $t=35\cdot5+11\cdot3=208$, $d_2=\gcd(208,18)=2$. So $w=104$ and $w'=(54/18)(90/2)=3\cdot45=135$, and the sum is $(104/135)$. The plain method gives $3744/4860$ with $\gcd=36$, and $3744/36=104$, $4860/36=135$: the same pair. For a product take $(-14/45)\cdot(33/56)$: $d_1=\gcd(14,56)=14$, $d_2=\gcd(45,33)=3$, $w=(-1)(11)=-11$, $w'=(15)(4)=60$. The product is $(-11/60)$. If $d_1=1$ take $(3/10)+(1/7)$: $d_1=\gcd(10,7)=1$, so the sum is $(21+10)/70=(31/70)$ at once.

*Proof.* Part (a). Write $a=u/d_1$, $b=v'/d_1$, $c=v/d_2$, $a'=u'/d_2$. These are integers, and $w=ac$, $w'=a'b$. Dividing two numbers by their gcd gives relatively prime numbers (the existence part above), so $a\perp b$ (from $d_1=\gcd(u,v')$) and $c\perp a'$ (from $d_2=\gcd(u',v)$). Since $a\mid u$ and $a'\mid u'$ and $u\perp u'$, also $a\perp a'$. Since $c\mid v$ and $b\mid v'$ and $v\perp v'$, also $c\perp b$. So each of $a,c$ is prime to each of $a',b$, and a number prime to two numbers is prime to their product: $ac\perp a'b$. The value is $\frac{ac}{a'b}=\frac{(u/d_1)(v/d_2)}{(u'/d_2)(v'/d_1)}=\frac{uv}{u'v'}$ since the factors $d_1d_2$ cancel. The denominator $w'=a'b$ is positive because $u'>0$ and $v'>0$.

Part (b). Put $a'=u'/d_1$ and $b'=v'/d_1$. Then $a'\perp b'$, because $d_1$ is the gcd of $u'$ and $v'$. The numbers satisfy $uv'+u'v=d_1(ub'+va')=d_1t$ and $u'v'=d_1^2a'b'$. So the sum is $\dfrac{d_1t}{d_1^2a'b'}=\dfrac{t}{d_1a'b'}$, with $t=ub'+va'$. Now $t\equiv ub' \pmod{a'}$. The number $u$ is prime to $a'$ because $a'\mid u'$ and $u\perp u'$, and $b'\perp a'$. So $\gcd(t,a')=1$. In the same way $t\equiv va' \pmod{b'}$ and $\gcd(t,b')=1$. Hence $t\perp a'b'$. Since $t$ is prime to $m=a'b'$, $\gcd(t,d_1m)=\gcd(t,d_1)=d_2$. Dividing numerator and denominator of $t/(d_1a'b')$ by their gcd $d_2$ gives a pair in lowest terms: $w=t/d_2$ and $w'=d_1a'b'/d_2=a'\,(d_1b')/d_2=(u'/d_1)(v'/d_2)$. The denominator is positive. If $d_1=1$, then $d_2=\gcd(t,1)=1$ and the formulas give $t=uv'+vu'$ and $w'=u'v'$. For the quotient, $\operatorname{sgn}(v)v'/|v|$ is a fraction in lowest terms with positive denominator, and the product formula applies. $\blacksquare$

**Equation (mediant rounding, TAOCP eq. 4.5.1-(1)).** Let $(u/u')$ and $(v/v')$ be adjacent representable numbers, with $u/u'<v/v'$ and no representable number between them. For $u/u'\le x\le v/v'$ the rounded value is $\operatorname{round}(x)=(u/u')$ if $x<\frac{u+v}{u'+v'}$, and $\operatorname{round}(x)=(v/v')$ if $x>\frac{u+v}{u'+v'}$. If $x$ is exactly the mediant $\frac{u+v}{u'+v'}$, the result is the neighbour with the smaller denominator, or with the smaller numerator if the two denominators are equal.

Node: 4.5.1-(1) · Lean: not yet stated

*Explanation.* The mediant of two fractions with positive denominators lies strictly between them, because $\frac{u+v}{u'+v'}$ is a weighted average of $u/u'$ and $v/v'$ with weights $u'$ and $v'$. The rule cuts the gap at the mediant and not at the midpoint. The simpler neighbour (the one with the smaller parts) gets the larger share of the gap. This is the point of the rule: in practice, fractions with small numerator and denominator occur far more often than others.

*Example.* Take the system $S_6$ of all fractions $(u/u')$ with $|u|\le6$, $1\le u'\le6$ and $u\perp u'$ (the system is defined in the next block, and it is only a model). The representable numbers in $[0,1]$ are $0,\frac16,\frac15,\frac14,\frac13,\frac25,\frac12,\frac35,\frac23,\frac34,\frac45,\frac56,1$. For $x=\frac3{25}=0.12$ the neighbours are $0/1$ and $1/6$ with mediant $\frac17=0.1429$. So $\operatorname{round}(x)=0$, although $\frac16$ is nearer. For $x=\frac29$ the neighbours are $\frac15$ and $\frac14$ and the mediant is $\frac{1+1}{5+4}=\frac29$ exactly. The denominator $4$ is smaller than $5$, so $\operatorname{round}(x)=\frac14$, although $\frac15$ is nearer ($0.0222$ against $0.0278$). For $x=\frac5{13}=0.3846$ the neighbours are $\frac13$ and $\frac25$, with mediant $\frac{1+2}{3+5}=\frac38=0.375$. Since $x>0.375$, $\operatorname{round}(x)=\frac25$.

*Proof.* The mediant is $\frac{u+v}{u'+v'}=\frac{u'}{u'+v'}\cdot\frac u{u'}+\frac{v'}{u'+v'}\cdot\frac v{v'}$, a convex combination with positive weights. So it lies strictly between the two numbers when they differ, and the rule is a complete case split: every $x$ in the closed interval is below, above or at the mediant. The rule defines a function on the interval, so the only fact to prove is this position of the mediant. For adjacent fractions with $vu'-uv'=1$ the two parts of the gap have the lengths $1/(u'(u'+v'))$ and $1/(v'(u'+v'))$, so the neighbour with the smaller denominator gets the larger part. $\blacksquare$

**Definition C4.4.5.1.3 (fixed slash and floating slash numbers, TAOCP Section 4.5.1; added by C4 as a block).** In a fixed slash system with parameter $p$, the representable numbers are the fractions $(u/u')$ whose numerator and denominator each fit in $p$ bits, with the extra value $(1/0)$ for infinity. In a floating slash system with parameter $q$, the numerator and denominator together have at most $q$ bits, and another field tells how the bits are shared. The operations are $x\oplus y=\operatorname{round}(x+y)$, $x\ominus y=\operatorname{round}(x-y)$, and so on, where $\operatorname{round}(x)=x$ if $x$ is representable.

Node: 4.5.1-def-slash · Lean: not yet stated

*Explanation.* Floating point spreads its numbers evenly in the logarithmic scale. Slash numbers cluster near the rationals of small height. For a fixed denominator limit $N$ the representable fractions in $[0,1]$ are the Farey fractions of order $N$, and two neighbours $a/b<c/d$ in that list satisfy $cb-ad=1$. The number of fractions $(u/u')$ with $0<u\le M$, $0<u'\le N$ and $u\perp u'$ is close to $\frac6{\pi^2}MN$ by Theorem 4.5.2D, which is why the count of representable numbers in a slash system is a number theory question (Exercise 4.5.1-14).

*Example.* In $S_6$ the representable numbers in $[0,1]$ are $13$, the list of the previous block. All $12$ neighbouring pairs satisfy $cb-ad=1$. For instance $\frac15,\frac14$: $1\cdot5-1\cdot4=1$. The numbers adjacent to $0=(0/1)$ are $(\pm1/6)$ and, by the rule, $\operatorname{round}(x)=0$ if and only if $|x|\le\frac17$. The tie $|x|=\frac17$ gives $0$, since the denominator $1$ is smaller than $6$.

### Algorithms and programs

**Algorithm C4.4.5.1.4 (product of two fractions, TAOCP Section 4.5.1).** Input: fractions $(u/u')$ and $(v/v')$. Output: the fraction $(w/w')$ equal to their product.

Node: 4.5.1-alg-mul · Lean: `TAOCP.S4_5_1.mulF`, `TAOCP.S4_5_1.mulF_value` (partial)

*The idea.* Cross reduction. Only $u$ against $v'$ and $u'$ against $v$ can cancel.

*The steps.*

```text
d1 <- gcd(|u|, v')
d2 <- gcd(u', |v|)
w  <- (u / d1) * (v / d2)
w' <- (u' / d2) * (v' / d1)
return (w / w')
```

*A worked run.* $(-14/45)\cdot(33/56)$. The gcd of $14$ and $56$: Euclid takes the pairs $(14,56)\to(56,14)\to(14,0)$, two divisions, so $d_1=14$. The gcd of $45$ and $33$: $(45,33)\to(33,12)\to(12,9)\to(9,3)\to(3,0)$, four divisions, so $d_2=3$. Then $w=(-14/14)(33/3)=-11$ and $w'=(45/3)(56/14)=15\cdot4=60$. The result is $(-11/60)$, equal to $-462/2520$. The plain method takes $\gcd(462,2520)=42$ with four divisions on numbers of up to four digits.

*Correctness.* Invariant: after the two gcd steps, $d_1\mid u$, $d_1\mid v'$, $d_2\mid u'$, $d_2\mid v$, and $\frac{(u/d_1)(v/d_2)}{(u'/d_2)(v'/d_1)}=\frac{uv}{u'v'}$. This holds because all four divisions are exact and $d_1d_2$ appears once above and once below. The result is in lowest terms by part (a) of the theorem. The algorithm has no loop, and the gcd calls stop (Section 4.5.2).

*Cost.* Two gcd computations, four exact divisions and two multiplications. The number of division steps of a gcd is about proportional to the logarithm of its smaller input (Section 4.5.3), and $\ln|u|+\ln v'$ and $\ln u'+\ln|v|$ add up to the logarithms of the two products, so the two gcds together take about as many steps as one gcd of the products. Each step works on single-length numbers when the four inputs are single length. Only $w$ and $w'$ can be long, and then only if the true product needs it.

**Algorithm C4.4.5.1.5 (sum of two fractions, TAOCP Section 4.5.1).** Input: fractions $(u/u')$ and $(v/v')$. Output: the fraction $(w/w')$ equal to $u/u'+v/v'$. The difference is the same with $v$ negated.

Node: 4.5.1-alg-add · Lean: `TAOCP.S4_5_1.addF`, `TAOCP.S4_5_1.addF_value` (partial)

*The idea.* Take the gcd $d_1$ of the denominators. If it is $1$, the plain formula is in lowest terms. If not, form the numerator $t$ over the least common denominator and remove $\gcd(t,d_1)$.

*The steps.*

```text
d1 <- gcd(u', v')
if d1 = 1:
    return ((u*v' + u'*v) / (u'*v'))
t  <- u*(v'/d1) + v*(u'/d1)
d2 <- gcd(t mod d1, d1)        # the same as gcd(t, d1)
w  <- t / d2
w' <- (u'/d1) * (v'/d2)
return (w / w')
```

*A worked run.* Add $(35/54)+(11/90)$. First $d_1=\gcd(54,90)$: the pairs are $(54,90)\to(90,54)\to(54,36)\to(36,18)\to(18,0)$, four divisions, $d_1=18$. Then $t=35\cdot(90/18)+11\cdot(54/18)=35\cdot5+11\cdot3=175+33=208$, and $t\bmod d_1=208-11\cdot18=10$. Next $\gcd(10,18)$: $(10,18)\to(18,10)\to(10,8)\to(8,2)\to(2,0)$, four divisions, $d_2=2$. Finally $w=208/2=104$ and $w'=(54/18)(90/2)=3\cdot45=135$. The result is $(104/135)$.

| step | quantity | value |
|---|---|---|
| 1 | $d_1=\gcd(54,90)$ | $18$ |
| 2 | $t$ | $208$ |
| 3 | $t\bmod d_1$ | $10$ |
| 4 | $d_2=\gcd(10,18)$ | $2$ |
| 5 | $w$, $w'$ | $104$, $135$ |

*Correctness.* Invariant after the computation of $t$: the sum equals $\dfrac{t}{d_1\,(u'/d_1)(v'/d_1)}$, which the proof of part (b) of the theorem derives. The identity $\gcd(t,d_1)=\gcd(t\bmod d_1,d_1)$ is Eq. (13) of Section 4.5.2 with $q=\lfloor t/d_1\rfloor$. By part (b) the result is in lowest terms, and the program ends because it has no loop.

*Cost.* One gcd of the two denominators, and one gcd of two numbers below $d_1$. Both work on smaller numbers than the one gcd of $uv'+u'v$ and $u'v'$ in the plain method. On the run, the plain method needs $\gcd(3744,4860)$, seven divisions on four digit numbers. The recommended method needs $4+4=8$ divisions, all on numbers below $100$. So the count of divisions is not smaller here, but the numbers are, and a division costs more when its operands are longer. If the denominators are random, $d_1=1$ with probability $6/\pi^2\approx0.608$ (Theorem 4.5.2D), and the algorithm then does one gcd and no second one. The size of $t$ is the subject of Exercise 4.5.1-7.

**Algorithm C4.4.5.1.6 (quotient of two fractions, added by C4).** Input: fractions $(u/u')$ and $(v/v')$ with $v\ne0$. Output: the fraction equal to $u/u'$ divided by $v/v'$.

Node: 4.5.1-alg-div · Lean: not yet stated

*The idea.* Invert the divisor, keep the denominator positive by moving the sign to the numerator, then multiply. This is the content of Exercise 4.5.1-4.

*The steps.*

```text
s  <- sign(v)                 # +1 or -1
return product((u/u'), ((s*v') / |v|))
```

*A worked run.* $(7/12)\div(-35/18)$. Here $v=-35$, $v'=18$, $s=-1$, so the inverse is $(-18/35)$. In the product, $d_1=\gcd(7,35)=7$ and $d_2=\gcd(12,|-18|)=6$, so $w=(7/7)(-18/6)=-3$ and $w'=(12/6)(35/7)=2\cdot5=10$. The result is $(-3/10)$. Check: $\frac7{12}\cdot\frac{-18}{35}=\frac{-126}{420}=\frac{-3}{10}$.

*Correctness.* The inverse $(sv'/|v|)$ is a fraction in lowest terms with positive denominator, since $v\perp v'$, and it equals $v'/v$. The product theorem finishes the proof.

*Cost.* The same as a product.

**Example C4.4.5.1.7 (a sum, a product and a quotient by hand, added by C4).** The three operations on one pair of fractions, $x=(5/6)$ and $y=(-9/14)$, with the gcds of each.

Node: 4.5.1-ex-run · Lean: not yet stated

| operation | gcds | result |
|---|---|---|
| $x+y$ | $d_1=\gcd(6,14)=2$, $t=5\cdot7+(-9)\cdot3=8$, $d_2=\gcd(8,2)=2$ | $w=4$, $w'=(6/2)(14/2)=21$: $(4/21)$ |
| $x\cdot y$ | $d_1=\gcd(5,14)=1$, $d_2=\gcd(6,9)=3$ | $w=5\cdot(-3)=-15$, $w'=(6/3)\cdot14=28$: $(-15/28)$ |
| $x\div y$ | inverse of $y$ is $(-14/9)$, $d_1=\gcd(5,9)=1$, $d_2=\gcd(6,14)=2$ | $w=5\cdot(-7)=-35$, $w'=(6/2)\cdot9=27$: $(-35/27)$ |

Each row agrees with the rational value: $\frac56-\frac9{14}=\frac{35-27}{42}=\frac4{21}$, $\frac56\cdot\frac{-9}{14}=\frac{-45}{84}=\frac{-15}{28}$ and $\frac56\cdot\frac{-14}9=\frac{-70}{54}=\frac{-35}{27}$.

### The exercises

The table lists the 16 exercises of Section 4.5.1. The ratings come from the map. The kinds are those of the solutions in X2, and the Solution column links to them.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 4.5.1-1 | 15 |  | K1 | `TAOCP.S4_5_1.Ex1.solved` | X2, Exercise 4.5.1-1 |
| 4.5.1-2 | 15 | M | K1 | `TAOCP.S4_5_1.Ex2.solved` | X2, Exercise 4.5.1-2 |
| 4.5.1-3 | 20 | M | K1 | not yet stated | X2, Exercise 4.5.1-3 |
| 4.5.1-4 | 11 |  | K1 | not yet stated | X2, Exercise 4.5.1-4 |
| 4.5.1-5 | 10 |  | K1 | `TAOCP.S4_5_1.Ex5.solved` | X2, Exercise 4.5.1-5 |
| 4.5.1-6 | 23 | ▶ M | K1 | not yet stated | X2, Exercise 4.5.1-6 |
| 4.5.1-7 | 22 | M | K1 | not yet stated | X2, Exercise 4.5.1-7 |
| 4.5.1-8 | 22 | ▶ | K1 | not yet stated | X2, Exercise 4.5.1-8 |
| 4.5.1-9 | 23 | M | K1 | not yet stated | X2, Exercise 4.5.1-9 |
| 4.5.1-10 | 41 |  | K9 | not yet stated | X2, Exercise 4.5.1-10 |
| 4.5.1-11 | 23 | M | K1 | not yet stated | X2, Exercise 4.5.1-11 |
| 4.5.1-12 | 16 | M | K1 | not yet stated | X2, Exercise 4.5.1-12 |
| 4.5.1-13 | 20 |  | K1 | not yet stated | X2, Exercise 4.5.1-13 |
| 4.5.1-14 | 23 | M | K1 | not yet stated | X2, Exercise 4.5.1-14 |
| 4.5.1-15 | 42 |  | K9 | not yet stated | X2, Exercise 4.5.1-15 |
| 4.5.1-16 | 40 |  | K9 | not yet stated | X2, Exercise 4.5.1-16 |

Exercises 4.5.1-1 to 4.5.1-7 treat the formulas of the theorem: the comparison of two fractions (1), the facts that the proofs use (2 and 3), the division method (4 and 5), the proof of part (b) (6) and the size of $t$ (7). Exercises 4.5.1-8, 4.5.1-12 and 4.5.1-13 are about the representations of infinity and of floating slash numbers in a word. Exercise 4.5.1-9 shows that the first $2n$ bits of the binary expansions of two fractions with denominators below $2^n$ decide whether the fractions are equal. Exercise 4.5.1-11 extends the method to a field of the form $(u+u'\sqrt5)/u''$, and Exercise 4.5.1-14 counts the representable numbers of a slash system. Exercises 4.5.1-10, 4.5.1-15 and 4.5.1-16 are projects.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V2/S4_5_1.lean`, in the namespace `TAOCP.S4_5_1`. It has no `sorry`. It defines `reduce`, the division of a pair by the gcd of its entries, and proves `reduce_coprime` (the entries are then relatively prime) and `reduce_value` (the value is unchanged). It defines `mulF` and `addF`, the product and sum formulas with the gcds $d_1$ and $d_2$ of the theorem, and proves `mulF_value` and `addF_value`: each pair has the value of the product or the sum in $\mathbb{Q}$. These are partial. The Lean statements do not say that the denominator of the result is positive or that the result is in lowest terms, and the uniqueness of the lowest terms is not stated. The quotient method and the mediant rounding rule (1) are not stated. Exercises 4.5.1-1, 4.5.1-2 and 4.5.1-5 are stated in `TAOCP/Problems/S4_5_1/` and proved in `TAOCP/Solutions/S4_5_1/`, as `TAOCP.S4_5_1.Ex1.solved`, `TAOCP.S4_5_1.Ex2.solved` and `TAOCP.S4_5_1.Ex5.solved`. The other exercises are not stated. Lean core has the structure `Rat` with the fields `num`, `den`, `den_nz` and `reduced`, where `reduced` says `Nat.Coprime num.natAbs den`.

### Notes and history

The book credits the first discussion of exact fractions in a computer to P. Henrici (1956), and the fixed slash and floating slash systems to David W. Matula (1972), with later work by Matula and Kornerup. The mediant rule of Eq. (1) is the rule that the book recommends after experience with the other rounding rules, and Exercise 4.5.3-43 shows that it can be computed fast. The handbook proofs of the theorem differ from the book, which refers the reader to Exercises 3 and 6: the proofs here use the coprime pairs $a\perp b$, $c\perp a'$ and the congruence $t\equiv ub'\pmod{a'}$.
