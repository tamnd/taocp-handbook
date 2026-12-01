---
title: A reliable generator and the rules of use
follows: "3.6"
nodes: [Theorem 3.6S, Algorithm 3.6S, Algorithm 3.6D]
sources: [Knu97]
reads_with: []
requires: [C3.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## A reliable generator and the rules of use

### Overview

Section 3.6 of TAOCP answers the practical question of the chapter: which generator should a program use? The answer has two parts. A linear congruential generator, with a multiplier chosen as in Chapter 3 and used by its leading bits, is the simplest choice. When the modulus is a prime near the largest easy integer, the product is computed by a splitting method, and when higher quality is wanted, a subtractive lagged generator is preferred. This file proves that the splitting method is exact, shows with a computed example why the trailing bits of a power-of-two generator are poor, describes the lagged generator on a small modulus where every value can be checked, and states the rules of use. The specific long-lag constants of the section and its test value are not reproduced and not verified here.

### The ideas

**Exact arithmetic is the first rule.** A generator that rounds in the product is a different generator. When the product $aX$ does not fit in a word, it is split so that no intermediate value leaves the range.

**Use the leading bits.** The low bits of a modulus-$2^e$ generator have a short period. A decision should rest on $X/m$, and an integer in $[0,k)$ is obtained by $\lfloor kX/m\rfloor$.

**A state is a window.** A generator of lags $K$ and $L$ keeps the last $K$ values. Copying them lets a run restart at the same point.

**Skipping decorrelates.** Using only part of each block of output, for example the first $100$ of every $1009$ values, gives up speed to remove the correlation between the values at the lags.

**A second source is a test.** No theory proves a generator good for a given Monte Carlo problem, so the same program should be run with two quite different sources.

### Definitions, results and proofs

**Theorem C3.3.6.1 (splitting method, TAOCP 3.6 and Exercise 3.2.1.1-9).** Let $m$ be a positive integer and $0<a<m$. Put $q=\lfloor m/a\rfloor$ and $r=m\bmod a$, and suppose $r<q$. For every integer $x$ with $0<x<m$ let $v=x\bmod q$ and $u=\lfloor x/q\rfloor$. Then $t=av-ru$ satisfies $-m<t<m$ and $ax\equiv t\pmod m$, so $ax\bmod m$ equals $t$ if $t\ge0$ and $t+m$ if $t<0$.

Node: Theorem 3.6S · Lean: not yet stated

*Explanation.* Both terms $av$ and $ru$ are non-negative and below $m$, so no intermediate value exceeds the range of integers from $-m$ to $m$, while $ax$ itself can be as large as $m^2$. The condition $r<q$ is what keeps $ru$ below $m$. It is a condition on the pair $(a,m)$ and is not true for every multiplier.

*Example.* Take $m=31$ and $a=7$. Then $q=4$, $r=3<4$. For $x=20$: $v=0$, $u=5$, $t=7\cdot0-3\cdot5=-15$, and $-15+31=16=140\bmod31$. For $x=30$: $v=2$, $u=7$, $t=14-21=-7$, giving $24=210\bmod31$ (checked). For $a=17$, $m=31$ one has $q=1$, $r=14>q$ and $x=30$ gives $t=-420$, outside $(-31,31)$; for $28$ of the $30$ values of $x$ the value of $t$ is outside the range (checked).

*Proof.* Write $x=qu+v$. Since $m=aq+r$, $ax=aqu+av=(m-r)u+av\equiv av-ru\pmod m$. The terms satisfy $0\le av\le a(q-1)<aq\le m$, and $0\le ru<qu\le x<m$ if $u>0$ (using $r<q$), and $ru=0$ if $u=0$. So $-m<av-ru<m$. If $t<0$ then $t+m\in(0,m)$ and if $t\ge0$ then $t\in[0,m)$. $\blacksquare$

*Remark on the constants of the section.* For $a=48271$ and $m=2^{31}-1$ one has $q=44488$ and $r=3399<q$ (checked). Over $10^6$ random values of $x$ and nine boundary values the formula agreed with the exact product modulo $m$ in every case (checked).

**Proposition C3.3.6.2 (low bits, TAOCP principle on the least significant digits).** Let $X_{n+1}=(aX_n+c)\bmod2^e$. For every $k\le e$, the value $X_n\bmod2^k$ depends only on $X_{n-1}\bmod2^k$, so the sequence of its low $k$ bits has period at most $2^k$. If $a\equiv1\pmod 4$ and $c$ is odd, the period is exactly $2^k$ for $k\ge2$.

Node: none · Lean: not yet stated

*Explanation.* This is why the section asks that decisions be based on the leading bits. The bound is a one-line argument. The exact statement uses the full-period theorem of Section 3.2.1.2, which is quoted here: a generator modulo $2^k$ with $c$ odd and $a\equiv1\pmod4$ has period $2^k$.

*Example.* Take $m=256$, $a=69$ (which is $5\bmod8$ and $1\bmod4$) and $c=1$ from $X_0=1$. The first sixteen values are $70,223,28,141,2,139,120,89,254,119,20,101,58,163,240,177$. The low bit alternates $0,1,0,1,\ldots$, the low two bits cycle $2,3,0,1$, while the top bit $\lfloor2X/256\rfloor$ gives $0,1,0,1,0,1,0,0,1,0,0,0,0,1,1,1$, with no short period. The periods of the low $1,2,3,4$ bits are $2,4,8,16$ and the full period is $256$ (checked).

*Proof.* Reducing the recurrence modulo $2^k$ gives $X_{n+1}\equiv aX_n+c\pmod{2^k}$, so the low $k$ bits evolve by themselves, a map on $2^k$ states. The map is a generator of the same kind modulo $2^k$, and the exact period follows from the full-period theorem. $\blacksquare$

**Proposition C3.3.6.3 (the low bit of the lagged difference, TAOCP exercise 3.2.2-24 construction).** Let $X_j=(X_{j-K}-X_{j-L})\bmod2^w$. Then the low bit of $X_j$ equals the exclusive or of the low bits of $X_{j-K}$ and $X_{j-L}$, so the low bits form a linear recurrence over the field with two elements.

Node: none · Lean: not yet stated

*Explanation.* Subtraction and addition agree modulo $2$. The low bit of this generator is therefore a pure linear feedback shift sequence, with the weaknesses that a linear sequence has, which is one reason that the section warns about the birthday spacings test for the generator.

*Example.* With $K=5$, $L=2$, $w=4$ and the seed $1,3,5,7,9$ the sequence continues $10,10,11,13,14,13,12,14,1,0,12,12,2,5$, and the low bits $1,1,1,1,1,0,0,1,1,0,1,0,0,1,0,0,0,0,1$ satisfy $b_j=b_{j-5}\oplus b_{j-2}$ at every place (checked).

*Proof.* $(x-y)\bmod2^w$ has the same parity as $x+y$, that is as $x\oplus y$ for the low bits. $\blacksquare$

### Algorithms and programs

**Algorithm C3.3.6.4 (leading-bit linear congruential generator with splitting, TAOCP Section 3.6 and Exercise 3.2.1.1-9).** Input: a state $X$ with $0<X<m$ and constants $a,m$ with $r<q$. Output: the next state and a fraction $U=X/m$.

Node: Algorithm 3.6S · Lean: not yet stated

*The idea.* Use Theorem C3.3.6.1 to get $aX\bmod m$ without a product above $m$, and use the state divided by $m$ as the number.

*The steps.*

```text
q <- floor(m / a) ; r <- m mod a        ( once, with r < q )
v <- X mod q ; u <- floor(X / q)
t <- a * v - r * u
if t < 0: t <- t + m
X <- t
return X, X / m
```

*A worked run.* With $m=31$, $a=7$, $X_0=20$: the states are $16,19,9,1,7,18,2,14,5,4,28,10,\ldots$ (checked with exact products). A random integer in $[0,k)$ is $\lfloor kX/m\rfloor$, for $k=6$ the values $3,3,1,0,1,3,0,2,0,0,5,1$.

*Correctness.* Theorem C3.3.6.1.

*Cost.* One division and one remainder by the constant $q$, two multiplications, one subtraction and one conditional addition.

**Algorithm C3.3.6.5 (subtractive lagged generator, TAOCP Section 3.6, recurrence for exercise 3.2.2-24).** Input: lags $K>L\ge1$, a modulus $2^w$ and a state $S=(X_{j-K},\ldots,X_{j-1})$. Output: the next value and the new state.

Node: Algorithm 3.6D · Lean: not yet stated

*The idea.* The next value is the difference of the values $K$ and $L$ places back. The state is the window of the last $K$ values, and nothing else.

*The steps.*

```text
x <- (S[0] - S[K - L]) mod 2^w
S <- (S[1], ..., S[K-1], x)
return x
```

*A worked run.* With $K=5$, $L=2$, $w=4$ and $S=(1,3,5,7,9)$ the first value is $S[0]-S[3]=1-7\equiv10$, then the state is $(3,5,7,9,10)$ and the next value is $3-9\equiv10$, then $5-10\equiv11$, then $7-10\equiv13$, giving $10,10,11,13,\ldots$ (checked). The state returns to its start after $248$ steps, out of $16^5=1048576$ possible states (checked).

*Correctness.* By definition of the recurrence. A copy of the state restarts the run at the same point.

*Cost.* One subtraction and one mask per value, and $K$ words of storage. The state window is moved by indexing, not by copying.

**Rules of use.** These are the rules of the section with the checked number behind each.

Node: none · Lean: not yet stated

*Explanation.* Rule 1: choose the modulus at least $2^{30}$ and compute exactly; the splitting method does so for a prime near $2^{31}$. Rule 2: keep the seed and print it when a run must be repeated. Rule 3: for a power-of-two modulus take $a\equiv5\pmod8$ and $c$ odd, so that all $m$ values occur. Rule 4: use the leading bits, for an integer in $[0,k)$ take $\lfloor kU\rfloor$; the example above shows the low bits cycle with period $2,4,8,16$. Rule 5: do not draw more than about $m/1000$ numbers from one generator; for $m=2^{31}-1$ this is about $2.1$ million, and for the lagged generator discard output as described. Rule 6: when high dimension matters, use the lagged generator and skip output, for example use the first $100$ of each $1009$ values (a share of $9.9\%$). Rule 7: run an important Monte Carlo program with two different sources.

*Example.* A program that needs $3\times10^6$ numbers from a generator with $m=2^{31}-1$ breaks Rule 5 since $m/1000=2147483.6$ (checked), so it should change the multiplier or the generator after about two million numbers.

### The exercises

The table lists the 15 exercises of Section 3.6.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.6-1 | 21 |  | K6 | not yet stated | X2, Exercise 3.6-1 |
| 3.6-2 | 15 | ▶ | informal | not yet stated | X2, Exercise 3.6-2 |
| 3.6-3 | 14 |  | K6 | not yet stated | X2, Exercise 3.6-3 |
| 3.6-4 | 25 |  | K6 | not yet stated | X2, Exercise 3.6-4 |
| 3.6-5 | 28 |  | K9 | not yet stated | X2, Exercise 3.6-5 |
| 3.6-6 | 40 | ▶ | informal | not yet stated | X2, Exercise 3.6-6 |
| 3.6-7 | 40 | ▶ M | K5 | not yet stated | X2, Exercise 3.6-7 |
| 3.6-8 | 15 | M | K5 | not yet stated | X2, Exercise 3.6-8 |
| 3.6-9 | 32 | HM | K1 | not yet stated | X2, Exercise 3.6-9 |
| 3.6-10 | 22 |  | K6 | not yet stated | X2, Exercise 3.6-10 |
| 3.6-11 | 25 | M | K6 | not yet stated | X2, Exercise 3.6-11 |
| 3.6-12 | 21 | ▶ M | K5 | not yet stated | X2, Exercise 3.6-12 |
| 3.6-13 | 25 | M | K1 | not yet stated | X2, Exercise 3.6-13 |
| 3.6-14 | 35 | ▶ M | K1 | not yet stated | X2, Exercise 3.6-14 |
| 3.6-15 | 25 |  | K6 | not yet stated | X2, Exercise 3.6-15 |

The solutions of all $15$ exercises are in X2, and the links are in the table.

### Lean

The project tamnd/taocp-lean has no file for Chapter 3 of Volume 2, so none of these results is stated in Lean yet. Theorem C3.3.6.1 is a good first statement: a finite arithmetic fact about integers.

### Notes and history

The splitting method is the technique of the section's reference exercise and is often named after Schrage. The lagged generator of the section is the one of its exercise 3.2.2-24, with the long lag $100$, the short lag $37$ and modulus $2^{30}$. Its start-up routine, its test value and its independence property are in the book and are not reproduced or checked here; they are quoted from it, and Exercise 3.6-9 is the place for the independence property. The statements about the low bits and the splitting method are proved here with the handbook's own examples.
