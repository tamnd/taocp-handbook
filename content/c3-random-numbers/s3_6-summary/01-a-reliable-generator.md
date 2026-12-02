---
title: A reliable generator and the rules of use
follows: "3.6"
nodes: [3.6-prog-lcg, 3.6-def-subtractive, 3.6-prog-array, 3.6-ana-rules]
sources: [Knu97]
reads_with: []
requires: [C3.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## A reliable generator and the rules of use

### Overview

Which generator should a program use? Section 3.6 of TAOCP gives two answers. The simplest is a linear congruential generator whose multiplier is chosen as in Chapter 3 and whose leading bits are used. When the modulus is a prime near the largest easy integer, the product is computed by a splitting method, and when higher quality is wanted the subtractive lagged generator is preferred. This file shows why the splitting method is exact and why the trailing bits of a power-of-two generator are poor, describes the lagged generator on a small modulus where every value can be checked, and states the rules of use. The long-lag generator of the section, with its start-up routine and test value, is described with the array generator below.

### The ideas

A generator that rounds in the product is a different generator, so arithmetic must be exact. When $aX$ does not fit in a word, it is split so that no intermediate value leaves the range.

The low bits of a modulus-$2^e$ generator have a short period. A decision should rest on $X/m$, and an integer in $[0,k)$ is $\lfloor kX/m\rfloor$.

The state of a lagged generator with lags $K$ and $L$ is the window of its last $K$ values, and a copy of the window restarts a run at the same point.

Using only part of each block of output, for example the first $100$ of every $1009$ values, gives up speed and removes the correlation between values at the lags.

No theory proves a generator good for a given Monte Carlo problem, so the same program should be run with two quite different sources.

### Definitions, results and proofs

**Theorem C3.3.6.1 (splitting method, TAOCP Section 3.6 and Exercise 3.2.1.1-9).** Let $m$ be a positive integer and $0<a<m$. Put $q=\lfloor m/a\rfloor$ and $r=m\bmod a$, and suppose $r<q$. For every integer $x$ with $0<x<m$ let $v=x\bmod q$ and $u=\lfloor x/q\rfloor$. Then $t=av-ru$ satisfies $-m<t<m$ and $ax\equiv t\pmod m$, so $ax\bmod m$ equals $t$ if $t\ge0$ and $t+m$ if $t<0$.

Node: none · Lean: not yet stated

Both terms $av$ and $ru$ are non-negative and below $m$, so no intermediate value leaves the range from $-m$ to $m$, while $ax$ itself can be as large as $m^2$. The condition $r<q$ keeps $ru$ below $m$. It restricts the pair $(a,m)$ and does not hold for every multiplier.

Take $m=31$ and $a=7$, so $q=4$ and $r=3<4$. For $x=20$ one has $v=0$, $u=5$, $t=7\cdot0-3\cdot5=-15$, and $-15+31=16=140\bmod31$. For $x=30$ one has $v=2$, $u=7$, $t=14-21=-7$, giving $24=210\bmod31$. For $a=17$ and $m=31$ one has $q=1$ and $r=14>q$, and $x=30$ gives $t=-420$, outside $(-31,31)$; for $28$ of the $30$ values of $x$ the value of $t$ is outside the range.

To prove the theorem, write $x=qu+v$ and $m=aq+r$. Then $ax$ and $t$ differ by a multiple of $m$, and the two terms of $t$ are bounded by $av<aq\le m$ and by $ru\le r(m-1)/q<m$, the second because $r<q$. This is the computation of Exercise 3.2.1.1-9, whose solution in X2, Exercise 3.2.1.1-9, treats the case $a^2\le m$, which implies $r<q$; the same bounds work under $r<q$ alone.

For $a=48271$ and $m=2^{31}-1$ one has $q=44488$ and $r=3399<q$. For the $2{,}000{,}000$ values $x=1,\ldots,10^6$ and $x=m-10^6,\ldots,m-1$ the value $t$ stayed in $(-m,m)$ and the formula agreed with the exact product modulo $m$, with $0$ mismatches.

**Proposition C3.3.6.2 (low bits, TAOCP principle on the least significant digits).** Let $X_{n+1}=(aX_n+c)\bmod2^e$. For every $k\le e$, the value $X_n\bmod2^k$ depends only on $X_{n-1}\bmod2^k$, so the sequence of its low $k$ bits has period at most $2^k$. If $a\equiv1\pmod 4$ and $c$ is odd, the period is exactly $2^k$ for $k\ge2$.

Node: none · Lean: not yet stated

This is why the section asks that decisions be based on the leading bits. The bound is a one-line argument. The exact statement uses the full-period theorem of Section 3.2.1.2, quoted here: a generator modulo $2^k$ with $c$ odd and $a\equiv1\pmod4$ has period $2^k$.

Take $m=256$, $a=69$ (which is $5\bmod8$ and $1\bmod4$) and $c=1$ from $X_0=1$. The first sixteen values are $70,223,28,141,2,139,120,89,254,119,20,101,58,163,240,177$. The low bit alternates $0,1,0,1,\ldots$ and the low two bits cycle $2,3,0,1$, while the top bit $\lfloor2X/256\rfloor$ gives $0,1,0,1,0,1,0,0,1,0,0,0,0,1,1,1$, with no short period. The low $1,2,3,4$ bits have periods $2,4,8,16$ and the full period is $256$.

*Proof.* Reducing the recurrence modulo $2^k$ gives $X_{n+1}\equiv aX_n+c\pmod{2^k}$, so the low $k$ bits evolve by themselves, as a map on $2^k$ states. The map is a generator of the same kind modulo $2^k$, and the exact period follows from the full-period theorem. $\blacksquare$

**Proposition C3.3.6.3 (the low bit of the lagged difference, TAOCP exercise 3.2.2-24 construction).** Let $X_j=(X_{j-K}-X_{j-L})\bmod2^w$. Then the low bit of $X_j$ equals the exclusive or of the low bits of $X_{j-K}$ and $X_{j-L}$, so the low bits form a linear recurrence over the field with two elements.

Node: none · Lean: not yet stated

Subtraction and addition agree modulo $2$, so the low bit of this generator is a pure linear feedback shift sequence, with the weaknesses of a linear sequence. Exercise 3.6-14 studies the low bits of the long-lag generator of the section, and Exercise 3.6-9 uses the same reduction modulo $2$ to explain its start-up routine.

With $K=5$, $L=2$, $w=4$ and the seed $1,3,5,7,9$ the sequence continues $10,10,11,13,14,13,12,14,1,0,12,12,2,5$, and the low bits $1,1,1,1,1,0,0,1,1,0,1,0,0,1,0,0,0,0,1$ satisfy $b_j=b_{j-5}\oplus b_{j-2}$ at every place.

*Proof.* The number $(x-y)\bmod2^w$ has the same parity as $x+y$, that is, as $x\oplus y$ for the low bits. $\blacksquare$

### Algorithms and programs

**Algorithm C3.3.6.4 (leading-bit linear congruential generator with splitting, TAOCP Section 3.6 and Exercise 3.2.1.1-9).** Input: a state $X$ with $0<X<m$ and constants $a,m$ with $r<q$. Output: the next state and a fraction $U=X/m$.

Node: 3.6-prog-lcg · Lean: not yet stated

Theorem C3.3.6.1 gives $aX\bmod m$ without a product above $m$, and the state divided by $m$ is the number.

```text
q <- floor(m / a) ; r <- m mod a        ( once, with r < q )
v <- X mod q ; u <- floor(X / q)
t <- a * v - r * u
if t < 0: t <- t + m
X <- t
return X, X / m
```

With $m=31$, $a=7$ and $X_0=20$ the states are $16,19,9,1,7,18,2,14,5,4,28,10,\ldots$. A random integer in $[0,k)$ is $\lfloor kX/m\rfloor$; for $k=6$ the values are $3,3,1,0,1,3,0,2,0,0,5,1$.

Correctness is Theorem C3.3.6.1. Each step costs one division and one remainder by the constant $q$, two multiplications, one subtraction and one conditional addition.

**Algorithm C3.3.6.5 (subtractive lagged generator, TAOCP Section 3.6, the recurrence of Exercise 3.2.2-24).** Input: lags $K>L\ge1$, a modulus $2^w$ and a state $S=(X_{j-K},\ldots,X_{j-1})$. Output: the next value and the new state.

Node: 3.6-def-subtractive · Lean: not yet stated

The next value is the difference of the values $K$ and $L$ places back, and the state is the window of the last $K$ values and nothing else.

```text
x <- (S[0] - S[K - L]) mod 2^w
S <- (S[1], ..., S[K-1], x)
return x
```

With $K=5$, $L=2$, $w=4$ and $S=(1,3,5,7,9)$ the first value is $S[0]-S[3]=1-7\equiv10$ and the state becomes $(3,5,7,9,10)$. The next value is $3-9\equiv10$, then $5-10\equiv11$, then $7-10\equiv13$, giving $10,10,11,13,\ldots$. The state returns to its start after $248$ steps, out of $16^5=1048576$ possible states.

The recurrence defines the value, and a copy of the state restarts the run at the same point. Each value costs one subtraction and one mask, and the state takes $K$ words; it is advanced by indexing and not by copying.

**Program C3.3.6.6 (the array generator and its start-up, TAOCP Section 3.6).** Input: the state $S$ of the lagged generator of lags $K>L$ and modulus $2^w$ (the last $K$ values) and a count $n\ge K$. Output: the next $n$ values of the sequence in an array, and the new state.

Node: 3.6-prog-array · Lean: not yet stated

One call extends the sequence by $n+K$ terms and hands back the first $n$ of them. The last $K$ become the new state, so consecutive calls produce one continuous sequence whatever the sizes $n$ of the calls. The section uses $K=100$, $L=37$, $w=30$ and recommends $n$ of about $1000$.

```text
fill(S, n):                      ( n >= K, S = the last K values )
    Y <- S
    for j from K to n + K - 1:
        Y[j] <- (Y[j - K] - Y[j - L]) mod 2^w
    S <- (Y[n], ..., Y[n + K - 1])
    return (Y[0], ..., Y[n - 1])
```

With $K=5$, $L=2$, $w=4$, $S=(1,3,5,7,9)$ and $n=6$ the call returns $1,3,5,7,9,10$ and leaves $S=(10,11,13,14,13)$. A second call with $n=6$ returns $10,11,13,14,13,12$ and leaves $S=(14,1,0,12,12)$. One call with $n=12$ returns the same twelve values and leaves the same state. The returned values are the sequence of Algorithm C3.3.6.5 with the state put in front.

Each $Y[j]$ with $j\ge K$ is the term of the recurrence that follows $Y[0],\ldots,Y[j-1]$, so $Y$ is a stretch of the sequence, and the new state is its last $K$ terms, which is all that the next call reads. A call does $n$ subtractions and masks, since the loop runs over $j=K,\ldots,n+K-1$, and uses $n+K$ words of work space.

The section seeds this generator from an integer seed $s$ with $0\le s\le2^{30}-3$. In outline, the start-up fills a buffer of $2K-1$ words from the seed by repeated doubling modulo $2^{30}-2$, makes exactly one word odd, and then runs one round for each binary digit of the seed, followed by a fixed number of further rounds. Each round spreads the first $K$ words over the even places of the buffer, with zeros between them, and folds the upper words back with the subtractions of the recurrence. On a round that reads a $1$ digit of the seed it also shifts the buffer by one place, with one more subtraction. The first $K$ words, rotated by $L$ places, become the state, and ten calls with $n=2K-1$ are thrown away. Why different seeds give separated streams is Exercise 3.6-9.

The section gives a test value for this routine together with the array generator. After seeding with $310952$ and making $2009$ calls with $n=1009$, the first word of the state must be $995235265$, and the same value must result after seeding again and making $1009$ calls with $n=2009$. The two runs agree because both consume $2009\cdot1009$ values, which is the property shown in the run above.

**Rules of use.** These are the rules of the section, each with its number.

Node: 3.6-ana-rules · Lean: not yet stated

Rule 1: keep the seed, and print it when a run may have to be repeated. Rule 2: choose the modulus at least $2^{30}$ and compute exactly; the splitting method does so for a prime near $2^{31}$. Rule 3: for a power-of-two modulus take $a\equiv5\pmod8$, so that together with Rule 5 all $m$ values occur. Rule 4: take the multiplier between $0.01m$ and $0.99m$ with no simple pattern in its digits, and check it with the spectral test. Rule 5: the increment must have no common factor with the modulus when the modulus is the word size, so $c$ is odd for $m=2^e$. Rule 6: use the leading bits, and for an integer in $[0,k)$ take $\lfloor kU\rfloor$; the example above shows the low bits cycling with periods $2,4,8,16$. Rule 7: the accuracy in $t$ dimensions is only about $m^{-1/t}$, so applications that need more should use the methods of Section 3.2.2. Rule 8: do not draw more than about $m/1000$ numbers from one generator; for $m=2^{31}-1$ this is about $2.1$ million. For the lagged generator the section adds a caution: it fails the birthday spacings test, and following Lüscher it suggests using only the first $100$ of every $1009$ values, a share of $9.91\%$. Finally, a Monte Carlo program whose answer matters should be run with two quite different sources.

A program that needs $3\times10^6$ numbers from a generator with $m=2^{31}-1$ breaks Rule 8, since $m/1000=2147483.647$, so it should change the multiplier or the generator after about two million numbers.

### The exercises

The table lists the 15 exercises of Section 3.6.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.6-1 | 21 |  | K6 | not yet stated | X2, Exercise 3.6-1 |
| 3.6-2 | 15 | ▶ | informal | not yet stated | X2, Exercise 3.6-2 |
| 3.6-3 | 32 |  | K6 | not yet stated | X2, Exercise 3.6-3 |
| 3.6-4 | 40 |  | K6 | not yet stated | X2, Exercise 3.6-4 |
| 3.6-5 | 46 |  | K9 | not yet stated | X2, Exercise 3.6-5 |
| 3.6-6 | 40 | ▶ | informal | not yet stated | X2, Exercise 3.6-6 |
| 3.6-7 | 40 | ▶ M | K5 | not yet stated | X2, Exercise 3.6-7 |
| 3.6-8 | 15 | M | K5 | not yet stated | X2, Exercise 3.6-8 |
| 3.6-9 | 32 | HM | K1 | not yet stated | X2, Exercise 3.6-9 |
| 3.6-10 | 22 |  | K6 | not yet stated | X2, Exercise 3.6-10 |
| 3.6-11 | 25 | ▶ M | K6 | not yet stated | X2, Exercise 3.6-11 |
| 3.6-12 | 21 | ▶ M | K5 | not yet stated | X2, Exercise 3.6-12 |
| 3.6-13 | 25 | M | K1 | not yet stated | X2, Exercise 3.6-13 |
| 3.6-14 | 35 | ▶ M | K1 | not yet stated | X2, Exercise 3.6-14 |
| 3.6-15 | 25 | ▶ | K6 | not yet stated | X2, Exercise 3.6-15 |

The solutions of all $15$ exercises are in X2, and the table links to each.

### Lean

No result of this file is proved in Lean. Theorem C3.3.6.1 is a finite arithmetic fact about integers and could be formalized directly.

### Notes and history

The splitting method is the technique of Exercise 3.2.1.1-9 and is often named after Schrage (ACM Trans. Math. Software 5, 1979). The lagged generator of the section is the one of Exercise 3.2.2-24, with the long lag $100$, the short lag $37$ and the modulus $2^{30}$. The section credits Brent and Gimeno (2001) with improvements to its start-up routine and Lüscher with the advice to use only part of each block of output. The independence of the streams of different seeds is quoted, and its proof is Exercise 3.6-9.