---
title: The four parameters and the jump formula
follows: "3.2.1"
nodes: [3.2-def-fraction, 3.2.1-(1), 3.2.1-(2), 3.2.1-(4), 3.2.1-(5), 3.2.1-(6), 3.2.1-(8), 3.2.1-def-period, 3.2.1-thm-pure, 3.2.1-alg-jump]
sources: [Knu97]
reads_with: []
requires: [P2, P6, C3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The four parameters and the jump formula

### Overview

Chapter 3 aims at a sequence of integers $X_n$ between $0$ and $m-1$ whose fractions $U_n=X_n/m$ look like independent uniform numbers in $[0,1)$ (Section 3.2). The scheme of D. H. Lehmer reaches for this with the least possible machinery: the next number is $aX_n+c$ reduced mod $m$. Because the sequence lives on a finite set, the loop theorem of Section 3.1 applies, and the question of the whole chapter is how long the loop can be made. Two facts make the later analysis possible. The term $X_{n+k}$ follows from $X_n$ by one multiplication and one addition, and every sequence is a linear image of the simplest one, which has $c=1$ and $X_0=0$. The reader needs the mod function and sums of powers (P2), and the loop theorem of Section 3.1.

### The ideas

A computer holds integers. If $m$ is the word size, the integer $X_n$ in a word can be read with the radix point at the right end, as an integer, or at the left end, as the fraction $X_n/m$. The generator works with integers, and a program that wants a fraction divides by $m$ at the end or multiplies by $1/m$.

Four numbers fix the sequence. The modulus $m$ is the number of values, the multiplier $a$ and the increment $c$ are the rule, and the start $X_0$ picks the place. For $m=16$, $a=5$, $c=3$, $X_0=1$ the sequence is
$$1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1, 8, \ldots$$
It takes all $16$ values once and returns to $1$ at $n=16$. Change only the increment to $c=0$, and the sequence from $X_0=1$ is $1, 5, 9, 13, 1, 5, \ldots$, which uses just four values. A small change in one parameter can cut the period by a factor of four, and Section 3.2.1.2 explains when this happens.

Some choices are bad for an obvious reason. For $a=1$ the rule adds $c$ each time, so $X_n=(X_0+nc) \bmod m$; for $a=0$ it gives $c$ at once and then $c$ again for ever. With $m=10$, $a=1$, $c=4$, $X_0=3$ the sequence is $3, 7, 1, 5, 9, 3, 7, \ldots$, which has period $5$ and climbs by $4$ in a regular way. So the chapter assumes $a\ge2$, that is, $b\ge1$.

To see how the sequence behaves far out, compose the rule with itself. Two steps give $X_{n+2}=a(aX_n+c)+c=a^2X_n+(a+1)c$ (mod $m$), and three steps give $a^3X_n+(a^2+a+1)c$. The coefficient of $c$ is a geometric sum, and when $b=a-1\ne0$ it has the closed form $(a^k-1)/b$. This sum is an integer, so the formula needs no division mod $m$.

The same computation shows that one sequence stands for all. Let $Y_0=0$ and $Y_{n+1}=(aY_n+1) \bmod m$, so that $Y_n$ is the sum $1+a+\cdots+a^{n-1}$ mod $m$. Every sequence with the same $m$ and $a$ is $AY_n+X_0$ mod $m$ for a constant $A$, so a result about the period of $Y_n$ gives the result for all $c$ and $X_0$ that make $A$ a unit. Section 3.2.1.2 builds on this.

### Definitions, results and proofs

The fractions come first, since they are what the generator is for.

**Definition C3.3.2.1.1 (random fractions from random integers, TAOCP Section 3.2).** Let $m\ge1$ and let $X_0, X_1, \ldots$ be integers with $0\le X_n<m$. The fraction of $X_n$ is $U_n=X_n/m$, a number with $0\le U_n<1$.

Node: 3.2-def-fraction · Lean: not yet stated

The values $U_n$ lie on the grid $0, \tfrac1m, \tfrac2m, \ldots, \tfrac{m-1}m$ and cannot take every real value, so a generator is only as good as a grid of $m$ points allows. That is why $m$ is taken as large as the word size permits. The value $1$ never occurs. For $m=16$ and $X_n=11$ the fraction is $U_n=11/16=0.6875$, and for $m=10$ and $X_n=3$ it is $0.3$.

Now the four parameters, with the ranges that make each of them unique.

**Definition C3.3.2.1.2 (the four magic integers, TAOCP eq. 3.2.1(1)).** A linear congruential generator is given by four integers: the modulus $m>0$, the multiplier $a$ with $0\le a<m$, the increment $c$ with $0\le c<m$ and the start $X_0$ with $0\le X_0<m$.

Node: 3.2.1-(1) · Lean: not yet stated

The ranges lose no generality: a multiplier or an increment outside the range gives the same sequence as its remainder mod $m$, because only $aX_n+c \bmod m$ is used. The choice $m=16$, $a=5$, $c=3$, $X_0=1$ is allowed, while $a=21$ is outside the range for $m=16$ and gives the same sequence as $a=5$.

**Definition C3.3.2.1.3 (the linear congruential sequence, TAOCP eq. 3.2.1(2)).** The sequence of the four integers is $X_{n+1}=(aX_n+c) \bmod m$ for $n\ge0$. If $c=0$ it is called a multiplicative sequence, and if $c\ne0$ it is called a mixed sequence.

Node: 3.2.1-(2) · Lean: not yet stated

Each term is the remainder of one multiplication and one addition, so every term lies in $\{0,\ldots,m-1\}$. With $c=0$ the addition is saved, and the price is a shorter longest period (Section 3.2.1.2). A mixed example is $m=9$, $a=4$, $c=2$, $X_0=4$, whose terms are $4$, $18 \bmod 9=0$, $2$, $10 \bmod 9=1$, $6$, $26 \bmod 9=8$, $34 \bmod 9=7$, $30 \bmod 9=3$, $14 \bmod 9=5$, $22 \bmod 9=4$. The sequence is $4, 0, 2, 1, 6, 8, 7, 3, 5, 4, \ldots$, which has period $9$ and visits every residue. A multiplicative example, $m=16$, $a=5$, $c=0$, $X_0=3$, gives $3, 15, 75 \bmod 16=11, 55 \bmod 16=7, 35 \bmod 16=3$, so the period is only $4$.

How long a sequence runs before it closes is the quantity that the rest of the chapter studies, so it needs a name.

**Definition C3.3.2.1.4 (the loop and the period, TAOCP Section 3.2.1).** Let $\mu$ and $\lambda$ be the tail length and the loop length of the sequence $X_n$, as in the loop theorem of Section 3.1. The number $\lambda$ is the period of the sequence. The sequence is purely periodic if $\mu=0$.

Node: 3.2.1-def-period · Lean: not yet stated

A linear congruential sequence has the form $X_{n+1}=f(X_n)$ on the finite set $\{0,\ldots,m-1\}$, so the loop theorem gives $\lambda\le m$ and $\mu+\lambda\le m$. A useful sequence has a long period, and the best possible case is $\lambda=m$. The sequence $m=12$, $a=2$, $c=1$, $X_0=0$ is $0, 1, 3, 7, 15 \bmod 12=3, 7, 3, \ldots$, with $\mu=2$ and $\lambda=2$: two starting values are never seen again. The sequence $m=16$, $a=5$, $c=3$, $X_0=1$ above has $\mu=0$ and $\lambda=16=m$.

The theory asks over and over whether $a-1$ is divisible by a prime or by a power of a prime (Section 3.2.1.3), so the number $a-1$ gets a letter of its own.

**Definition C3.3.2.1.5 (the number $b$, TAOCP eq. 3.2.1(4)).** The letter $b$ stands for $a-1$ in the whole chapter.

Node: 3.2.1-(4) · Lean: not yet stated

For $a=5$ the number $b$ is $4$, and for $a=2^{10}+1$ it is $2^{10}$. The cases $a=0$ and $a=1$ are ruled out at once, so that $a\ge2$ and $b\ge1$ (eq. 3.2.1(5)); the next theorem says why.

**Theorem C3.3.2.1.6 (a multiplier of 0 or 1 is useless, TAOCP Section 3.2.1, eq. (5)).** If $a=1$ then $X_n=(X_0+nc) \bmod m$ for all $n$. If $a=0$ then $X_n=c$ for all $n\ge1$.

Node: 3.2.1-(5) · Lean: not yet stated

With $a=1$ the numbers form an arithmetic progression mod $m$, and a plot of $X_{n+1}$ against $X_n$ is a straight line. With $a=0$ there is no randomness after the first step. For $m=10$, $a=1$, $c=4$, $X_0=3$ the sequence is $3, 7, 1, 5, 9, 3$ and all the differences are $4$, and for $a=0$, $c=6$, $X_0=2$ it is $2, 6, 6, 6, \ldots$.

*Proof.* For $a=1$ use induction on $n$. For $n=0$ the claim is $X_0=X_0 \bmod m$, true since $0\le X_0<m$. If $X_n=(X_0+nc) \bmod m$, then $X_{n+1}=(X_n+c) \bmod m=(X_0+nc+c) \bmod m$, since adding a multiple of $m$ inside does not change the remainder. For $a=0$, $X_{n+1}=c \bmod m=c$ for each $n\ge0$ because $0\le c<m$. $\blacksquare$

The pattern of the compositions in the ideas can now be stated and proved for every number of steps.

**Theorem C3.3.2.1.7 (the jump formula, TAOCP eq. 3.2.1(6)).** Let $a\ge2$ and $b=a-1$. The terms $Z_j=X_{jk}$ (every $k$th term) form a linear congruential sequence with multiplier $a^k \bmod m$, increment $S_kc \bmod m$ and start $X_0$, where $S_k=(a^k-1)/b=1+a+\cdots+a^{k-1}$. Also, for all $n\ge0$ and $k\ge0$,
$$X_{n+k}=\bigl(a^kX_n+S_k\,c\bigr) \bmod m.$$

Node: 3.2.1-(6) · Lean: not yet stated

The formula says that $k$ steps of the rule are one step of a rule of the same kind. The sum $S_k$ is an integer, so the formula is a statement about integers, and the reduction mod $m$ is done once at the end. The case $n=0$ gives $X_k$ from $X_0$, and the jump is also the way to reach the $k$th term at once, for example to start a second stream far from the first.

Take $m=16$, $a=5$, $c=3$, $X_0=1$ and $k=4$. Then $a^4=625$, $S_4=624/4=156$, and $625\equiv1$, $156\cdot3=468\equiv4 \pmod{16}$, so $X_{n+4}=(X_n+4) \bmod 16$. The terms $X_0, X_4, X_8, X_{12}, X_{16}$ are $1, 5, 9, 13, 1$, which is the list of the sequence above at the places $0, 4, 8, 12, 16$. For $k=2$ the multiplier is $a^2 \bmod 16=9$ and the increment is $S_2c=6\cdot3=18\equiv2$, so $Z_0=1$, $Z_1=9\cdot1+2=11$, $Z_2=9\cdot11+2=101 \bmod 16=5$ and $Z_3=9\cdot5+2=47 \bmod 16=15$. These are $X_0, X_2, X_4, X_6$ of the sequence above: $1, 11, 5, 15$.

The proof is an induction on $k$ whose step is the rule itself; the closed form of $S_k$ only has to satisfy the recurrence $S_{k+1}=aS_k+1$.

*Proof.* The sum $S_k=\sum_{i=0}^{k-1}a^i$ is an integer, with $S_0=0$, and $bS_k=a^k-1$, which gives the closed form $S_k=(a^k-1)/b$ for $b\ne0$. Also $S_{k+1}=aS_k+1$, because $a(1+a+\cdots+a^{k-1})+1=1+a+\cdots+a^k$.

Fix $n$ and use induction on $k$. For $k=0$ the claim is $X_n=X_n \bmod m$, true. Assume $X_{n+k}\equiv a^kX_n+S_kc \pmod m$. Then $X_{n+k+1}\equiv aX_{n+k}+c\equiv a^{k+1}X_n+aS_kc+c=a^{k+1}X_n+S_{k+1}c \pmod m$. Both sides lie in $0\ldots m-1$ after the mod, so they are equal. For the subsequence, apply the formula with $jk$ in place of $n$ and keep $k$: $Z_{j+1}=X_{jk+k}\equiv a^kZ_j+S_kc$. The values $Z_j$ lie in $0\ldots m-1$, so $Z_{j+1}=(a^k Z_j+S_kc) \bmod m=((a^k\bmod m)Z_j+(S_kc\bmod m)) \bmod m$. The two reductions are allowed because the result is only used mod $m$. $\blacksquare$

The jump formula with $n=0$ is a statement about every sequence in terms of one fixed sequence, and that is the next result.

**Theorem C3.3.2.1.8 (reduction to $c=1$ and $X_0=0$, TAOCP eqs. 3.2.1(7) and (8)).** Let $Y_0=0$ and $Y_{n+1}=(aY_n+1) \bmod m$. Then $Y_n\equiv S_n \pmod m$. For the sequence $X_n$ of the four integers,
$$X_n=(AY_n+X_0) \bmod m,\qquad A=(X_0b+c) \bmod m.$$

Node: 3.2.1-(8) · Lean: not yet stated

The sequence $Y_n$ depends on $m$ and $a$ only, and the constant $A$ takes all the dependence on $c$ and $X_0$. In the case $c=1$ and $X_0=0$ the constant is $A=1$ and $X_n=Y_n$. If $A$ is prime to $m$, the map $y\mapsto Ay+X_0$ is a bijection of $\{0,\ldots,m-1\}$, so the period of $X_n$ equals the period of $Y_n$. Section 3.2.1.2 builds the proof of the full-period theorem on this reduction.

Take $m=16$, $a=5$, $c=3$, $X_0=1$. Then $A=(1\cdot4+3) \bmod 16=7$. The sequence $Y_n$ for $n=0,\ldots,16$ is $0, 1, 6, 15, 12, 13, 2, 11, 8, 9, 14, 7, 4, 5, 10, 3, 0$, and the values $7Y_n+1 \bmod 16$ are $1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1$, which is the sequence $X_n$. For $n=2$: $7\cdot6+1=43=2\cdot16+11$, so $X_2=11$.

*Proof.* The claim $Y_n\equiv S_n$ is the jump formula with the start $0$, $c=1$ and $n=0$. For the main claim, the jump formula with $n=0$ gives $X_n\equiv a^nX_0+S_nc \pmod m$. Now
$$AY_n+X_0\equiv(X_0b+c)S_n+X_0=X_0\,bS_n+cS_n+X_0=X_0(a^n-1)+cS_n+X_0=a^nX_0+cS_n \pmod m,$$
where the third step uses $bS_n=a^n-1$. The two sides agree mod $m$ and both lie in $0\ldots m-1$, so they are equal. $\blacksquare$

The earlier example with $m=12$ had a tail. The last theorem of the section says when that cannot happen.

**Theorem C3.3.2.1.9 (no tail when the multiplier is prime to the modulus, TAOCP Section 3.2.1, exercise 3.2.1-2).** If $\gcd(a,m)=1$, the sequence is purely periodic: $\mu=0$, so $X_0$ occurs again after $\lambda$ steps.

Node: 3.2.1-thm-pure · Lean: not yet stated

The case $\gcd(a,m)=1$ is the one that matters for two reasons. The sequence never has a tail, so no start is wasted, and, as exercise 3.2.1-3 argues, the values are handicapped when $a$ and $m$ share a factor. The proof rests on one fact: the step $g(x)=(ax+c) \bmod m$ is a bijection of $\{0,\ldots,m-1\}$ when $a$ is a unit mod $m$, and a bijection cannot lead into a loop from outside.

For $m=10$, $a=3$, $c=1$, $X_0=2$ the sequence $2, 7, 2, \ldots$ has $\mu=0$ and $\lambda=2$. The sequence $m=12$, $a=2$, $c=1$, $X_0=0$ of Definition C3.3.2.1.4 has $\gcd(2,12)=2$ and the tail $0, 1$, so the hypothesis cannot be dropped.

*Proof.* Since $\gcd(a,m)=1$ there is an integer $a'$ with $aa'\equiv1 \pmod m$ (P6). The map $h(y)=(a'(y-c)) \bmod m$ satisfies $h(g(x))=x$ for each $x$ in $0\ldots m-1$. So $g$ is injective. Suppose $\mu\ge1$. By the loop theorem $X_{\mu+\lambda}=X_\mu$, so $g(X_{\mu+\lambda-1})=g(X_{\mu-1})$, and $g$ injective gives $X_{\mu+\lambda-1}=X_{\mu-1}$. The indices $\mu-1$ and $\mu+\lambda-1$ are different and both are at most $\mu+\lambda-1$, but the values $X_0,\ldots,X_{\mu+\lambda-1}$ are all different. This is a contradiction, so $\mu=0$. $\blacksquare$

### Algorithms and programs

Section 3.2.1 states no algorithm, but the jump formula is already one in disguise.

**Algorithm C3.3.2.1.10 (jump ahead $k$ steps, TAOCP eq. 3.2.1(6) used as a program).** The input is $m$, $a$, $c$, $X_n$ and an integer $k\ge0$. The output is $X_{n+k}$, computed with at most $2\lceil\log_2(k+1)\rceil$ compositions of steps and without the $k$ intermediate terms.

Node: 3.2.1-alg-jump · Lean: not yet stated

A step is the map $x\mapsto(Px+Q) \bmod m$. Applying the map $(P_1,Q_1)$ and then $(P_2,Q_2)$ gives $x\mapsto P_2(P_1x+Q_1)+Q_2=(P_2P_1)x+(P_2Q_1+Q_2)$, which is again a map of the same kind. Powers of one map commute, so the order of composition does not matter, and $k$ steps can be made by repeated squaring of the map, as one computes a power.

```text
Jump(m, a, c, x, k):
  (R, S) := (1, 0)                      -- the map "no step"
  (P, Q) := (a mod m, c mod m)          -- the map "one step"
  while k > 0:
    if k is odd: (R, S) := ((P*R) mod m, (P*S + Q) mod m)
    (P, Q) := ((P*P) mod m, (P*Q + Q) mod m)
    k := floor(k / 2)
  return (R*x + S) mod m
```

Take $m=16$, $a=5$, $c=3$, $x=X_0=1$ and $k=11$, which is $1011$ in binary. The table gives the state at the start of each round and the update of that round.

| Round | $k$ | $(R,S)$ before | $(P,Q)$ before | $(R,S)$ after | $(P,Q)$ after |
|---|---|---|---|---|---|
| 1 | 11 | $(1,0)$ | $(5,3)$ | $(5,3)$ | $(9,2)$ |
| 2 | 5 | $(5,3)$ | $(9,2)$ | $(13,13)$ | $(1,4)$ |
| 3 | 2 | $(13,13)$ | $(1,4)$ | $(13,13)$ | $(1,8)$ |
| 4 | 1 | $(13,13)$ | $(1,8)$ | $(13,5)$ | $(1,0)$ |

In round 1 the map $(P,Q)=(5,3)$ squares to $(25 \bmod 16, 5\cdot3+3)=(9,18 \bmod 16)=(9,2)$. In round 2 the new $(R,S)$ is $(9\cdot5, 9\cdot3+2)=(45,29) \bmod 16=(13,13)$. The result is $(13\cdot1+5) \bmod 16=2$, and the list of the sequence above has $X_{11}=2$.

The correctness rests on an invariant. Let $g^r$ be $r$ steps. At the start of each round, $(R,S)$ is the map $g^{k_0 \bmod 2^t}$, $(P,Q)$ is $g^{2^t}$, and $k=\lfloor k_0/2^t\rfloor$, where $k_0$ is the input and $t$ is the number of rounds done. At $t=0$ this holds with $R=1$, $S=0$. In a round with odd $k$ the bit $2^t$ is in $k_0$, so composing $g^{2^t}$ into $(R,S)$ gives $g^{(k_0 \bmod 2^{t+1})}$. Squaring $(P,Q)$ gives $g^{2^{t+1}}$ by the composition rule. After the last round $k=0$, so $(R,S)=g^{k_0}$, and the formula $X_{n+k_0}=(Rx+S) \bmod m$ holds. This equals the jump formula, since $R\equiv a^{k_0}$ and $S\equiv S_{k_0}c$ (the second by induction with the same composition rule). The loop ends because $k$ is halved in each round.

For the cost, the number of rounds is $\lfloor\log_2k\rfloor+1$ for $k\ge1$. A squaring of the map needs two multiplications ($P\cdot P$ and $P\cdot Q$), and a composition into $(R,S)$ needs two ($P\cdot R$ and $P\cdot S$). So the total is at most $4(\lfloor\log_2k\rfloor+1)+1$ multiplications mod $m$, with the last one for $Rx$. For $k=11$ the table has $4$ rounds and $3$ odd rounds, so the algorithm uses $4\cdot2+3\cdot2+1=15$ multiplications, while the direct method uses $11$, one for each step. The jump pays off when $4(\lfloor\log_2k\rfloor+1)+1<k$, which first holds at $k=22$ ($4\cdot5+1=21$). Overflow needs care when $m$ is near the word size, because the product of two numbers below $m$ has twice the digits (see Section 3.2.1.1).

### The exercises

Exercise 1 asks for a sequence in which $X_0$ does not come back, and exercise 2, the theorem on tails, shows when that cannot happen; the two are best done together. Exercise 3 explains why $\gcd(a,m)>1$ is poor, and exercise 4 is the jump formula, proved above, so it is a check on the reader's own proof. Exercise 5 asks for a formula that goes backward in the sequence, and it is the one that leads beyond the section.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.1-1 | 10 |  | K3 | not yet stated | X2, Exercise 3.2.1-1 |
| 3.2.1-2 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.1-2 |
| 3.2.1-3 | 10 | M | K1 | not yet stated | X2, Exercise 3.2.1-3 |
| 3.2.1-4 | 11 |  | K1 | not yet stated | X2, Exercise 3.2.1-4 |
| 3.2.1-5 | 20 | M | K3 | not yet stated | X2, Exercise 3.2.1-5 |

### Lean

The results of this section are not formalized, so their Node lines name no Lean declarations. A formal version would work on the natural numbers or on the integers mod $m$ with the function $x\mapsto(ax+c) \bmod m$. The jump formula is then a statement about the iterates of this function, proved by induction on $k$ with $S_k$ as a sum, exactly as above. The theorem on tails says that the function is injective when $a$ is a unit, and then every point of the finite type lies on a loop. Such a model proves the congruences themselves, and it says nothing about word size or overflow, which matter in the algorithm above.

### Notes and history

D. H. Lehmer proposed the method in 1949, with $c=0$. Thomson (1958) and Rotenberg (1960) found, each on his own, that an increment $c\ne0$ can give a longer period. The sequences with $c=0$ and with $c\ne0$ are often called multiplicative and mixed.
