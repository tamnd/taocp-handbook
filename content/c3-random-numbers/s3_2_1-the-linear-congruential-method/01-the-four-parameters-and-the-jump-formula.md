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

Section 3.2 sets the aim of Chapter 3: a sequence of integers $X_n$ between $0$ and $m-1$ whose fractions $U_n=X_n/m$ look like independent uniform numbers in $[0,1)$. Section 3.2.1 gives the scheme of D. H. Lehmer, in which the next number is $aX_n+c$ reduced mod $m$. It names the four parameters, says that every such sequence loops (this is the loop theorem of Section 3.1), and sets $b=a-1$. It then proves that the term $X_{n+k}$ follows from $X_n$ by one multiplication and one addition, and that every sequence is a linear image of the simplest one, which has $c=1$ and $X_0=0$. The section uses the mod function and sums of powers (P2), and the loop theorem of Section 3.1.

### The ideas

**Why fractions.** A computer holds integers. If $m$ is the word size, the integer $X_n$ in a word can be read with the radix point at the right end (an integer) or at the left end (the fraction $X_n/m$). The generator works with integers, and a program that wants a fraction divides by $m$ at the end, or multiplies by $1/m$.

**Four numbers fix the sequence.** The modulus $m$ is the number of values. The multiplier $a$ and the increment $c$ are the rule. The start $X_0$ picks the place. For $m=16$, $a=5$, $c=3$, $X_0=1$ the sequence is
$$1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1, 8, \ldots$$
It takes all $16$ values once and returns to $1$ at $n=16$. With the same $m$, $a=5$, $c=0$ and $X_0=1$ the sequence is $1, 5, 9, 13, 1, 5, \ldots$ and uses only four values. The two rules differ in $c$ only. Section 3.2.1.2 explains why.

**Easy cases are bad.** For $a=1$ the rule adds $c$ each time, so $X_n=(X_0+nc) \bmod m$. For $a=0$ the rule gives $c$ at once and then $c$ again for ever. For example, $m=10$, $a=1$, $c=4$, $X_0=3$ gives $3, 7, 1, 5, 9, 3, 7, \ldots$ with period $5$, and the numbers go up by $4$ in a regular way. So the book assumes $a\ge2$, that is, $b\ge1$.

**Jumping ahead.** Two steps of the rule are $X_{n+2}=a(aX_n+c)+c=a^2X_n+(a+1)c$ (mod $m$). Three steps give $a^3X_n+(a^2+a+1)c$. The pattern is a geometric sum, and the sum has the exact name $(a^k-1)/b$ when $b=a-1\ne0$. This sum is an integer, and so the formula needs no division mod $m$.

**One sequence for all.** The sequence $Y_n$ with $Y_0=0$ and $Y_{n+1}=(aY_n+1) \bmod m$ counts the sums $1+a+\cdots+a^{n-1}$ mod $m$. Every sequence with the same $m$ and $a$ is $AY_n+X_0$ mod $m$ for a constant $A$. So a result about the period of $Y_n$ (the case $c=1$, $X_0=0$) gives the result for all $c$ and $X_0$ that make $A$ a unit. Section 3.2.1.2 uses this.

### Definitions, results and proofs

**Definition C3.3.2.1.1 (random fractions from random integers, TAOCP Section 3.2).** Let $m\ge1$ and let $X_0, X_1, \ldots$ be integers with $0\le X_n<m$. The fraction of $X_n$ is $U_n=X_n/m$, a number with $0\le U_n<1$.

Node: 3.2-def-fraction · Lean: not yet stated

*Explanation.* The values $U_n$ lie on the grid $0, \tfrac1m, \tfrac2m, \ldots, \tfrac{m-1}m$. They cannot take every real value. A generator can only be as good as a grid of $m$ points allows, so $m$ is large (word size). The value $1$ never occurs.

*Example.* For $m=16$ and $X_n=11$ the fraction is $U_n=11/16=0.6875$. For $m=10$ and $X_n=3$ it is $0.3$.

**Definition C3.3.2.1.2 (the four magic integers, TAOCP eq. 3.2.1(1)).** A linear congruential generator is given by four integers: the modulus $m>0$, the multiplier $a$ with $0\le a<m$, the increment $c$ with $0\le c<m$ and the start $X_0$ with $0\le X_0<m$.

Node: 3.2.1-(1) · Lean: not yet stated

*Explanation.* The ranges are not a loss of generality. A multiplier or an increment outside the range gives the same sequence as its remainder mod $m$, because only $aX_n+c \bmod m$ is used.

*Example.* The choice $m=16$, $a=5$, $c=3$, $X_0=1$ is allowed. The value $a=21$ is outside the range for $m=16$, and it gives the same sequence as $a=5$.

**Definition C3.3.2.1.3 (the linear congruential sequence, TAOCP eq. 3.2.1(2)).** The sequence of the four integers is $X_{n+1}=(aX_n+c) \bmod m$ for $n\ge0$. If $c=0$ it is called a multiplicative sequence, and if $c\ne0$ it is called a mixed sequence.

Node: 3.2.1-(2) · Lean: not yet stated

*Explanation.* Each term is the remainder of one multiplication and one addition. Every term lies in $\{0,\ldots,m-1\}$ because a remainder mod $m$ does. With $c=0$ the addition is saved, and the price is a shorter longest period (Section 3.2.1.2).

*Example 1.* $m=9$, $a=4$, $c=2$, $X_0=4$: the terms are $4$, $18 \bmod 9=0$, $2$, $10 \bmod 9=1$, $6$, $26 \bmod 9=8$, $34 \bmod 9=7$, $30 \bmod 9=3$, $14 \bmod 9=5$, $22 \bmod 9=4$. So the sequence is $4, 0, 2, 1, 6, 8, 7, 3, 5, 4, \ldots$, which has period $9$ and visits every residue.

*Example 2.* $m=16$, $a=5$, $c=0$, $X_0=3$: $3, 15, 75 \bmod 16=11, 55 \bmod 16=7, 35 \bmod 16=3$. The period is $4$ and the sequence is multiplicative.

**Definition C3.3.2.1.4 (the loop and the period, TAOCP Section 3.2.1).** Let $\mu$ and $\lambda$ be the tail length and the loop length of the sequence $X_n$, as in the loop theorem of Section 3.1. The number $\lambda$ is the period of the sequence. The sequence is purely periodic if $\mu=0$.

Node: 3.2.1-def-period · Lean: not yet stated

*Explanation.* A linear congruential sequence is a sequence $X_{n+1}=f(X_n)$ on the finite set $\{0,\ldots,m-1\}$, so the loop theorem of Section 3.1 applies: $\lambda\le m$ and $\mu+\lambda\le m$. A useful sequence has a long period. The best possible case is $\lambda=m$.

*Example.* The sequence $m=12$, $a=2$, $c=1$, $X_0=0$ is $0, 1, 3, 7, 15 \bmod 12=3, 7, 3, \ldots$ with $\mu=2$ and $\lambda=2$. The sequence $m=16$, $a=5$, $c=3$, $X_0=1$ above has $\mu=0$ and $\lambda=16=m$.

**Definition C3.3.2.1.5 (the number $b$, TAOCP eq. 3.2.1(4)).** The letter $b$ stands for $a-1$ in the whole chapter.

Node: 3.2.1-(4) · Lean: not yet stated

*Explanation.* The theory of the period asks when $a-1$ is divisible by a prime, and it asks for the powers of $a-1$ (Section 3.2.1.3). So $b$ is more convenient than $a$. The book rules out $a=0$ and $a=1$ at once, so that $a\ge2$ and $b\ge1$ (eq. 3.2.1(5)).

*Example.* For $a=5$, $b=4$. For $a=2^{10}+1$, $b=2^{10}$.

**Theorem C3.3.2.1.6 (a multiplier of 0 or 1 is useless, TAOCP Section 3.2.1, eq. (5)).** If $a=1$ then $X_n=(X_0+nc) \bmod m$ for all $n$. If $a=0$ then $X_n=c$ for all $n\ge1$.

Node: 3.2.1-(5) · Lean: not yet stated

*Explanation.* With $a=1$ the numbers form an arithmetic progression mod $m$, and the plot of $X_{n+1}$ against $X_n$ is a straight line. With $a=0$ there is no randomness at all after the first step. This is why the chapter assumes $a\ge2$.

*Example.* $m=10$, $a=1$, $c=4$, $X_0=3$ gives $3, 7, 1, 5, 9, 3$, and the differences are all $4$. With $a=0$, $c=6$ and $X_0=2$ the sequence is $2, 6, 6, 6, \ldots$.

*Proof.* For $a=1$ the proof is by induction on $n$. For $n=0$ the claim is $X_0=X_0 \bmod m$, true since $0\le X_0<m$. If $X_n=(X_0+nc) \bmod m$, then $X_{n+1}=(X_n+c) \bmod m=(X_0+nc+c) \bmod m$, since adding a multiple of $m$ inside does not change the remainder. For $a=0$, $X_{n+1}=c \bmod m=c$ for each $n\ge0$ because $0\le c<m$. $\blacksquare$

**Theorem C3.3.2.1.7 (the jump formula, TAOCP eq. 3.2.1(6)).** Let $a\ge2$ and $b=a-1$. The terms $Z_j=X_{jk}$ (every $k$th term) form a linear congruential sequence with multiplier $a^k \bmod m$, increment $S_kc \bmod m$ and start $X_0$, where $S_k=(a^k-1)/b=1+a+\cdots+a^{k-1}$. Also, for all $n\ge0$ and $k\ge0$,
$$X_{n+k}=\bigl(a^kX_n+S_k\,c\bigr) \bmod m.$$

Node: 3.2.1-(6) · Lean: not yet stated

*Explanation.* The formula says that $k$ steps of the rule are one step of a rule of the same kind. The sum $S_k$ is an integer, so the formula is a statement about integers, and the reduction mod $m$ is done once at the end. The special case $n=0$ gives $X_k$ from $X_0$, which the book marks as worth noting. The jump is also the way to reach the $k$th term at once, for example to start a second stream far from the first.

*Example 1.* Take $m=16$, $a=5$, $c=3$, $X_0=1$ and $k=4$. Then $a^4=625$, $S_4=624/4=156$, and $625\equiv1$, $156\cdot3=468\equiv4 \pmod{16}$. So $X_{n+4}=(X_n+4) \bmod 16$. The terms $X_0, X_4, X_8, X_{12}, X_{16}$ are $1, 5, 9, 13, 1$, which is the list of the sequence above at the places $0, 4, 8, 12, 16$.

*Example 2.* For $k=2$ the multiplier is $a^2 \bmod 16=9$ and the increment is $S_2c=6\cdot3=18\equiv2$. So $Z_0=1$, $Z_1=9\cdot1+2=11$, $Z_2=9\cdot11+2=101 \bmod 16=5$, $Z_3=9\cdot5+2=47 \bmod 16=15$. These are $X_0, X_2, X_4, X_6$ of the sequence above: $1, 11, 5, 15$.

*Proof.* The sum $S_k=\sum_{i=0}^{k-1}a^i$ is an integer, with $S_0=0$, and $bS_k=a^k-1$, which gives the closed form $S_k=(a^k-1)/b$ for $b\ne0$. Also $S_{k+1}=aS_k+1$, because $a(1+a+\cdots+a^{k-1})+1=1+a+\cdots+a^k$.

Fix $n$ and use induction on $k$. For $k=0$ the claim is $X_n=X_n \bmod m$, true. Assume $X_{n+k}\equiv a^kX_n+S_kc \pmod m$. Then $X_{n+k+1}\equiv aX_{n+k}+c\equiv a^{k+1}X_n+aS_kc+c=a^{k+1}X_n+S_{k+1}c \pmod m$. Both sides lie in $0\ldots m-1$ after the mod, so they are equal. For the subsequence, apply the formula with $jk$ in place of $n$ and keep $k$: $Z_{j+1}=X_{jk+k}\equiv a^kZ_j+S_kc$. The values $Z_j$ lie in $0\ldots m-1$, so $Z_{j+1}=(a^k Z_j+S_kc) \bmod m=((a^k\bmod m)Z_j+(S_kc\bmod m)) \bmod m$. The two reductions are allowed because the result is only used mod $m$. $\blacksquare$

**Theorem C3.3.2.1.8 (reduction to $c=1$ and $X_0=0$, TAOCP eqs. 3.2.1(7) and (8)).** Let $Y_0=0$ and $Y_{n+1}=(aY_n+1) \bmod m$. Then $Y_n\equiv S_n \pmod m$. For the sequence $X_n$ of the four integers,
$$X_n=(AY_n+X_0) \bmod m,\qquad A=(X_0b+c) \bmod m.$$

Node: 3.2.1-(8) · Lean: not yet stated

*Explanation.* The sequence $Y_n$ depends on $m$ and $a$ only. The constant $A$ takes all the dependence on $c$ and $X_0$. In the case $c=1$ and $X_0=0$ the constant is $A=1$ and $X_n=Y_n$. If $A$ is prime to $m$, the map $y\mapsto Ay+X_0$ is a bijection of $\{0,\ldots,m-1\}$, so the period of $X_n$ equals the period of $Y_n$. Section 3.2.1.2 builds the proof of the full-period theorem on this reduction.

*Example.* Take $m=16$, $a=5$, $c=3$, $X_0=1$. Then $A=(1\cdot4+3) \bmod 16=7$. The sequence $Y_n$ for $n=0,\ldots,16$ is $0, 1, 6, 15, 12, 13, 2, 11, 8, 9, 14, 7, 4, 5, 10, 3, 0$. The values $7Y_n+1 \bmod 16$ are $1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7, 6, 1$, the sequence $X_n$. For $n=2$: $7\cdot6+1=43=2\cdot16+11$, so $X_2=11$.

*Proof.* The claim $Y_n\equiv S_n$ is the jump formula with the start $0$, $c=1$ and $n=0$. For the main claim, the jump formula with $n=0$ gives $X_n\equiv a^nX_0+S_nc \pmod m$. Now
$$AY_n+X_0\equiv(X_0b+c)S_n+X_0=X_0\,bS_n+cS_n+X_0=X_0(a^n-1)+cS_n+X_0=a^nX_0+cS_n \pmod m,$$
where the third step uses $bS_n=a^n-1$. The two sides agree mod $m$ and both lie in $0\ldots m-1$, so they are equal. $\blacksquare$

**Theorem C3.3.2.1.9 (no tail when the multiplier is prime to the modulus, TAOCP Section 3.2.1, exercise 3.2.1-2).** If $\gcd(a,m)=1$, the sequence is purely periodic: $\mu=0$, so $X_0$ occurs again after $\lambda$ steps.

Node: 3.2.1-thm-pure · Lean: not yet stated

*Explanation.* Two reasons make the case $\gcd(a,m)=1$ the one that matters. The sequence never has a tail, so no start is wasted, and, as exercise 3.2.1-3 argues, the values are handicapped when $a$ and $m$ share a factor. The proof uses that the step $g(x)=(ax+c) \bmod m$ is a bijection of $\{0,\ldots,m-1\}$ when $a$ is a unit mod $m$.

*Example.* $m=10$, $a=3$, $c=1$, $X_0=2$: $2, 7, 2, \ldots$ has $\mu=0$ and $\lambda=2$. But the sequence $m=12$, $a=2$, $c=1$, $X_0=0$ of Definition C3.3.2.1.4 has $\gcd(2,12)=2$ and the tail $0, 1$.

*Proof.* Since $\gcd(a,m)=1$ there is an integer $a'$ with $aa'\equiv1 \pmod m$ (P6). The map $h(y)=(a'(y-c)) \bmod m$ satisfies $h(g(x))=x$ for each $x$ in $0\ldots m-1$. So $g$ is injective. Suppose $\mu\ge1$. By the loop theorem $X_{\mu+\lambda}=X_\mu$, so $g(X_{\mu+\lambda-1})=g(X_{\mu-1})$, and $g$ injective gives $X_{\mu+\lambda-1}=X_{\mu-1}$. The indices $\mu-1$ and $\mu+\lambda-1$ are different and both are at most $\mu+\lambda-1$, but the values $X_0,\ldots,X_{\mu+\lambda-1}$ are all different. This is a contradiction, so $\mu=0$. $\blacksquare$

### Algorithms and programs

The section has no algorithm of its own. This chapter adds one, which uses the jump formula.

**Algorithm C3.3.2.1.10 (jump ahead $k$ steps, TAOCP eq. 3.2.1(6) used as a program).** The input is $m$, $a$, $c$, $X_n$ and an integer $k\ge0$. The output is $X_{n+k}$, computed with at most $2\lceil\log_2(k+1)\rceil$ compositions of steps and without the $k$ intermediate terms.

Node: 3.2.1-alg-jump · Lean: not yet stated

*The idea.* A step is the map $x\mapsto(Px+Q) \bmod m$. Applying the map $(P_1,Q_1)$ and then $(P_2,Q_2)$ gives $x\mapsto P_2(P_1x+Q_1)+Q_2=(P_2P_1)x+(P_2Q_1+Q_2)$, again of the same kind. Powers of one map commute, so the order of composition does not matter. The algorithm makes $k$ steps by repeated squaring of the map, as one computes a power.

*The steps.*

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

*A worked run.* Take $m=16$, $a=5$, $c=3$, $x=X_0=1$ and $k=11$, which is $1011$ in binary. The table gives the state at the start of each round and the update of that round.

| Round | $k$ | $(R,S)$ before | $(P,Q)$ before | $(R,S)$ after | $(P,Q)$ after |
|---|---|---|---|---|---|
| 1 | 11 | $(1,0)$ | $(5,3)$ | $(5,3)$ | $(9,2)$ |
| 2 | 5 | $(5,3)$ | $(9,2)$ | $(13,13)$ | $(1,4)$ |
| 3 | 2 | $(13,13)$ | $(1,4)$ | $(13,13)$ | $(1,8)$ |
| 4 | 1 | $(13,13)$ | $(1,8)$ | $(13,5)$ | $(1,0)$ |

Check of round 1: $(P,Q)=(5,3)$ squares to $(25 \bmod 16, 5\cdot3+3)=(9,18 \bmod 16)=(9,2)$. Check of round 2: $(R,S)=(9\cdot5, 9\cdot3+2)=(45,29) \bmod 16=(13,13)$. The result is $(13\cdot1+5) \bmod 16=2$. The list of the sequence above has $X_{11}=2$.

*Correctness.* Let $g^r$ be $r$ steps. The invariant at the start of each round is: $(R,S)$ is the map $g^{k_0 \bmod 2^t}$, $(P,Q)$ is $g^{2^t}$, and $k=\lfloor k_0/2^t\rfloor$, where $k_0$ is the input and $t$ is the number of rounds done. At $t=0$ this holds with $R=1$, $S=0$. In a round with odd $k$ the bit $2^t$ is in $k_0$, so composing $g^{2^t}$ into $(R,S)$ gives $g^{(k_0 \bmod 2^{t+1})}$. Squaring $(P,Q)$ gives $g^{2^{t+1}}$ by the composition rule. After the last round $k=0$, so $(R,S)=g^{k_0}$, and the formula $X_{n+k_0}=(Rx+S) \bmod m$ holds. This equals the jump formula, since $R\equiv a^{k_0}$ and $S\equiv S_{k_0}c$ (the second by induction with the same composition rule). The loop ends because $k$ is halved in each round.

*Cost.* The number of rounds is $\lfloor\log_2k\rfloor+1$ for $k\ge1$. A squaring of the map needs two multiplications ($P\cdot P$ and $P\cdot Q$), and a composition into $(R,S)$ needs two ($P\cdot R$ and $P\cdot S$). So the total is at most $4(\lfloor\log_2k\rfloor+1)+1$ multiplications mod $m$, with the last one for $Rx$. For $k=11$ the table has $4$ rounds and $3$ odd rounds, so the algorithm uses $4\cdot2+3\cdot2+1=15$ multiplications, and the direct method uses $11$ (one for each step). The jump pays off when $4(\lfloor\log_2k\rfloor+1)+1<k$, which first holds at $k=22$ ($4\cdot5+1=21$). Overflow needs care when $m$ is near the word size, because the product of two numbers below $m$ has twice the digits (see Section 3.2.1.1).

### The exercises

The table has the 5 exercises of Section 3.2.1.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.2.1-1 | 10 |  | K3 | not yet stated | X2, Exercise 3.2.1-1 |
| 3.2.1-2 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 3.2.1-2 |
| 3.2.1-3 | 10 | M | K1 | not yet stated | X2, Exercise 3.2.1-3 |
| 3.2.1-4 | 11 |  | K1 | not yet stated | X2, Exercise 3.2.1-4 |
| 3.2.1-5 | 20 | M | K3 | not yet stated | X2, Exercise 3.2.1-5 |

Exercise 1 asks for a sequence in which $X_0$ does not come back. Exercise 2 is the theorem on tails, and exercise 3 explains why $\gcd(a,m)>1$ is poor. Exercise 4 is the jump formula, proved above. Exercise 5 asks for a formula that goes backward in the sequence.

### Lean

The project tamnd/taocp-lean has no file for Volume 2 at the commit that the handbook reads. A Lean model uses `Nat` or `ZMod m` and the function `fun x => (a * x + c) % m`. The jump formula is a statement about iterates, `f^[k]`, proved by induction on $k$ with the closed form $S_k$ as a sum. The theorem on tails is a statement that this function is injective on `ZMod m` when `a` is a unit, and then every point of the finite type is periodic. This chapter names no Mathlib lemma for it, because no name was checked. Nothing is stated in Lean yet.

### Notes and history

D. H. Lehmer proposed the method in 1949, with $c=0$. Thomson (1958) and Rotenberg (1960) found, each on his own, that an increment $c\ne0$ can give a longer period. The sequences with $c=0$ and with $c\ne0$ are often called multiplicative and mixed.
