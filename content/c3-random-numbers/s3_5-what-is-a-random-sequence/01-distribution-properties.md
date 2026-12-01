---
title: Equidistribution and k-distribution
follows: "3.5"
nodes: [Definition 3.5A, Definition 3.5B, Definition 3.5C, Theorem 3.5A, Theorem 3.5B, Corollary 3.5P, Corollary 3.5S, Theorem 3.5C, Lemma 3.5E, Theorem 3.5F, Lemma 3.5T]
sources: [Knu97]
reads_with: []
requires: [C3.3.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Equidistribution and k-distribution

### Overview

Section 3.5 of TAOCP begins with the properties that the terms of a sequence must have if they are to look like independent uniform samples: each range of values is hit with the right frequency, each pair of consecutive terms is hit with the right frequency, and so on for tuples of every length. This file gives the definitions with their exact quantifiers and proves what follows from them: the reduction to dyadic cells, the integral form, the permutation test and the serial correlation. It builds a sequence that is equidistributed at the best possible rate and shows that the same sequence is not $2$-distributed. Three results are quoted without proof: the theorem of Niven and Zuckerman on residue classes, the lemma on sums and sums of squares behind it, and Franklin's theorem on the existence of $\infty$-distributed sequences.

### The ideas

**A probability along a sequence is a limit of frequencies.** For a statement $S(n)$ about the index, count the $j<n$ for which it holds and divide by $n$. If the limit exists it is the probability of $S(n)$. The limit need not exist, and then the upper and lower limits are used.

**Distribution of tuples.** A sequence is $k$-distributed when every box in $k$ dimensions receives the points $(U_n,\ldots,U_{n+k-1})$ with the frequency equal to its volume. The case $k=1$ is equidistribution. A sequence can be equidistributed and still have an obvious pattern in pairs.

**Dyadic cells are enough.** A sequence is $k$-distributed once every dyadic cell has the right frequency, because every box is sandwiched between unions of dyadic cells whose volumes differ by little.

**The best possible rate.** Reversing the binary digits of $n$ gives values $V_n$ that put every dyadic interval at the count $n/2^r$ up to an error of $1$. Yet the pairs $(V_n,V_{n+1})$ have a strong pattern, so the sequence is not $2$-distributed.

**Integrals replace boxes.** A $k$-distributed sequence averages every Riemann integrable function of $k$ variables to its integral. This is what makes the permutation test and the serial correlation work.

### Definitions, results and proofs

**Definition C3.3.5.1 (probability along a sequence, TAOCP Definition 3.5A).** Let $S(n)$ be a statement about the integer $n\ge0$ and let $\nu(S,n)$ be the number of $j$ with $0\le j<n$ for which $S(j)$ is true. The statement $S(n)$ is true with probability $\lambda$, written $\Pr(S(n))=\lambda$, when $\lim_{n\to\infty}\nu(S,n)/n=\lambda$.

Node: Definition 3.5A · Lean: not yet stated

*Explanation.* The upper density $\limsup\nu(S,n)/n$ and the lower density $\liminf\nu(S,n)/n$ always exist, and $\Pr(S(n))$ exists exactly when they agree. The count uses the first $n$ terms in order, so a rearrangement of the indices can change the value.

*Example.* Let $S(n)$ say that $n$ is odd or $n$ is divisible by $3$. The odd numbers have density $\frac12$, the multiples of $3$ have density $\frac13$ and the numbers that are both (those $\equiv3\pmod 6$) have density $\frac16$, so $\Pr(S(n))=\frac12+\frac13-\frac16=\frac23$. Counting gives $\nu(S,600)=400=\frac23\cdot600$ (checked).

**Definition C3.3.5.2 (equidistributed and $k$-distributed, TAOCP Definitions 3.5B and 3.5D).** A sequence $U_0,U_1,\ldots$ with $0\le U_n<1$ is $k$-distributed when for all real numbers $u_j,v_j$ with $0\le u_j<v_j\le1$, $1\le j\le k$, $$\Pr\big(u_1\le U_n<v_1,\ \ldots,\ u_k\le U_{n+k-1}<v_k\big)=(v_1-u_1)\cdots(v_k-u_k).$$ A $1$-distributed sequence is called equidistributed. A $b$-ary sequence $X_0,X_1,\ldots$ of integers with $0\le X_n<b$ is $k$-distributed when $\Pr(X_n=x_1,\ldots,X_{n+k-1}=x_k)=b^{-k}$ for every $(x_1,\ldots,x_k)\in\{0,\ldots,b-1\}^k$.

Node: Definition 3.5B · Lean: not yet stated

*Explanation.* The window slides by one place, so the $k$-tuples overlap and every $n\ge0$ counts, not only the multiples of $k$. A binary sequence is $2$-distributed when each of $00,01,10,11$ has the limiting frequency $\frac14$.

*Example.* For the box $[0,\frac12)\times[\frac12,1)$ the definition asks for the frequency $\frac12\cdot\frac12=\frac14$. The sequence $V_n$ of Algorithm C3.3.5.12 below has the frequency $\frac12$ in this box, so it is not $2$-distributed (Proposition C3.3.5.13).

**Definition C3.3.5.3 (infinitely distributed, TAOCP Definition 3.5C).** A sequence is $\infty$-distributed when it is $k$-distributed for every integer $k\ge1$.

Node: Definition 3.5C · Lean: not yet stated

*Explanation.* The definition asks for countably many conditions at once. The conditions are not redundant: Proposition C3.3.5.13 gives a sequence that is $1$-distributed and not $2$-distributed.

*Example.* A finite example is not possible, since a statement about limits holds or fails for the whole sequence. Theorem C3.3.5.11 quotes the existence of such sequences.

**Proposition C3.3.5.4 (lower orders, TAOCP remark after Definition 3.5B).** A $k$-distributed sequence is $j$-distributed for $1\le j\le k$.

Node: none · Lean: not yet stated

*Explanation.* The windows of length $j$ are the first $j$ places of the windows of length $k$, and the last $k-j$ coordinates are unconstrained.

*Example.* A binary $3$-distributed sequence has each triple with frequency $\frac18$, so the pair $01$ has the frequency $\Pr(010)+\Pr(011)=\frac14$.

*Proof.* In the $b$-ary case, $\Pr(X_n=x_1,\ldots,X_{n+j-1}=x_j)$ is the sum of $\Pr(X_n=x_1,\ldots,X_{n+k-1}=x_k)$ over the $b^{k-j}$ choices of $x_{j+1},\ldots,x_k$. These events are disjoint and each frequency has a limit, so the limits add and the sum is $b^{k-j}b^{-k}=b^{-j}$. For real sequences take $(u_i,v_i)=(0,1)$ for $i>j$. $\blacksquare$

**Theorem C3.3.5.5 (from $b$-ary to real, TAOCP Theorem 3.5A).** A $[0,1)$ sequence $\langle U_n\rangle$ is $k$-distributed if and only if for every $r\ge1$ the $2^r$-ary sequence $\langle\lfloor2^rU_n\rfloor\rangle$ is $k$-distributed.

Node: Theorem 3.5A · Lean: not yet stated

*Explanation.* The book states the direction from the integer sequences to the real one, for the bases of any infinite increasing sequence $1<b_1<b_2<\cdots$. The powers $b_r=2^r$ are one such sequence, and with them the cells nest.

*Example.* Take $k=1$, the interval $[0.3,0.7)$ and $r=3$. The cells of width $\frac18$ inside it are $[\frac38,\frac48)$ and $[\frac48,\frac58)$, so $a=2$, and the cells that meet it are the four from $[\frac28,\frac38)$ to $[\frac58,\frac68)$, so $a'=4$. The frequency of the interval lies between $a/8=0.25$ and $a'/8=0.5$, and its volume is $0.4$ (checked).

*Proof.* If the real sequence is $k$-distributed, a tuple $(x_1,\ldots,x_k)$ of the $2^r$-ary sequence is the box $\prod[x_j2^{-r},(x_j+1)2^{-r})$, with volume $2^{-rk}$. Conversely, let $B=\prod[u_j,v_j)$ and fix $r$. Let $a$ be the number of cells of the grid of width $2^{-r}$ contained in $B$ and $a'$ the number of cells that meet $B$. A cell that meets $B$ and is not contained in it meets the boundary, so it lies in one of the $2k$ slabs of thickness $2^{-r}$ at the faces $x_j=u_j$ and $x_j=v_j$; the volume of all these slabs is at most $2k2^{-r}$. Hence $a'2^{-rk}-a2^{-rk}\le2k2^{-r}$ and $a2^{-rk}\le\mathrm{vol}(B)\le a'2^{-rk}$. By additivity over cells, $\liminf\nu/n\ge a2^{-rk}\ge\mathrm{vol}(B)-2k2^{-r}$ and $\limsup\nu/n\le a'2^{-rk}\le\mathrm{vol}(B)+2k2^{-r}$. Let $r\to\infty$. $\blacksquare$

**Theorem C3.3.5.6 (integrals, TAOCP Theorem 3.5B).** Let $\langle U_n\rangle$ be $k$-distributed and let $f(x_1,\ldots,x_k)$ be Riemann integrable on $[0,1]^k$. Then $$\lim_{N\to\infty}\frac1N\sum_{n=0}^{N-1}f(U_n,\ldots,U_{n+k-1})=\int_0^1\!\!\cdots\!\int_0^1f(x_1,\ldots,x_k)\,dx_1\cdots dx_k.$$

Node: Theorem 3.5B · Lean: not yet stated

*Explanation.* The theorem turns the box condition into an averaging statement and is the form in which the tests of Section 3.3 use $k$-distribution.

*Example.* Take $k=2$ and $f(x,y)=xy$. For a $2$-distributed sequence the mean of $U_nU_{n+1}$ tends to $\int\!\!\int xy=\frac14$.

*Proof.* A step function is a finite combination $\sum c_i\mathbf 1_{B_i}$ of indicators of boxes $B_i=\prod[u_j,v_j)$, and for it the claim is the definition, by additivity. For a Riemann integrable $f$ and $\varepsilon>0$ the lower and upper Darboux sums give step functions $g\le f\le h$ with $\int(h-g)<\varepsilon$ (the values on the faces $x_j=1$ are never used, since $U_n<1$). The averages of $g$ and $h$ converge to $\int g$ and $\int h$ and bracket the average of $f$, so $\limsup$ and $\liminf$ of the average of $f$ lie within $\varepsilon$ of $\int f$. $\blacksquare$

**Corollary C3.3.5.7 (permutation test, TAOCP Corollary 3.5P).** If $\langle U_n\rangle$ is $k$-distributed, each of the $k!$ relative orders of $U_n,\ldots,U_{n+k-1}$ has the limiting frequency $1/k!$.

Node: Corollary 3.5P · Lean: not yet stated

*Explanation.* The set $\{x_{p_1}<\cdots<x_{p_k}\}$ is a simplex; its boundary has volume zero, so its indicator is Riemann integrable.

*Example.* For $k=3$ each of the $6$ orders of three consecutive terms has the frequency $\frac16$, since the simplex $\{x<y<z\}$ has volume $\frac16$.

*Proof.* Apply Theorem C3.3.5.6 to the indicator of the simplex. The volume is $1/k!$ since the $k!$ simplices cover the cube and have equal volume by symmetry. $\blacksquare$

**Corollary C3.3.5.8 (serial correlation, TAOCP Corollary 3.5S).** If $\langle U_n\rangle$ is $(k+1)$-distributed, $k\ge1$, then the serial correlation coefficient $$C=\frac{N\sum_{j<N}U_jU_{j+k}-\sum_{j<N}U_j\sum_{j<N}U_{j+k}}{\sqrt{\big(N\sum U_j^2-(\sum U_j)^2\big)\big(N\sum U_{j+k}^2-(\sum U_{j+k})^2\big)}}$$ tends to $0$ as $N\to\infty$.

Node: Corollary 3.5S · Lean: not yet stated

*Explanation.* The pair $(U_j,U_{j+k})$ is a function of the window of length $k+1$, so the weaker order $2$ is not enough for a lag $k>1$ in general.

*Example.* The sequence $V_n$ below has $C=-0.714$ at lag $1$ and $C=0.572$ at lag $2$, computed over $4095$ and $4094$ pairs (checked). These values are far from $0$. The corollary does not predict this, since $V_n$ is not $2$-distributed (Proposition C3.3.5.13) and a sequence that fails the hypothesis may still have $C$ near $0$; it only says that a $(k+1)$-distributed sequence cannot show such values in the limit.

*Proof.* By Theorem C3.3.5.6 with $f=x_1x_{k+1}$, $f=x_1$, $f=x_{k+1}$, $f=x_1^2$, $f=x_{k+1}^2$ the averages tend to $\frac14,\frac12,\frac12,\frac13,\frac13$. Dividing numerator and denominator by $N^2$ the numerator tends to $\frac14-\frac14=0$ and the denominator to $\frac13-\frac14=\frac1{12}>0$. $\blacksquare$

**Theorem C3.3.5.9 (residue classes, Niven and Zuckerman, TAOCP Theorem 3.5C).** An $\infty$-distributed sequence is $(m,k)$-distributed for all positive integers $m$ and $k$, where $(m,k)$-distributed means that for every residue $j$ and every box $B$ as above, $\Pr(U_n,\ldots,U_{n+k-1}\in B\text{ and }n\equiv j\pmod m)=\mathrm{vol}(B)/m$.

Node: Theorem 3.5C · Lean: not yet stated

*Explanation.* The consequence is that the subsequence $U_{mn+j}$ of an $\infty$-distributed sequence is again $\infty$-distributed; deriving this is Exercise 3.5-11. The theorem is due to Niven and Zuckerman (Pacific J. Math. 1, 1951). It is quoted here without proof. The book proves a simplified form of their argument for $b$-ary sequences, and its key step is Lemma C3.3.5.10 below, applied to the frequencies of one block in the $m$ residue classes of the position.

*Example.* Take $m=3$, $k=1$, $j=1$ and the interval $[0,\frac12)$. For an $\infty$-distributed sequence the frequency of the terms $U_n<\frac12$ with $n\equiv1\pmod 3$ is $\frac12\cdot\frac13=\frac16$.

**Lemma C3.3.5.10 (sums and sums of squares, TAOCP Lemma 3.5E).** Let $y_{1n},\ldots,y_{mn}$, $n\ge0$, be $m$ real sequences and let $\alpha$ be real. If $\lim_{n\to\infty}(y_{1n}+\cdots+y_{mn})=m\alpha$ and $\limsup_{n\to\infty}(y_{1n}^2+\cdots+y_{mn}^2)\le m\alpha^2$, then $\lim_{n\to\infty}y_{jn}=\alpha$ for every $j$.

Node: Lemma 3.5E · Lean: not yet stated

*Explanation.* If $m$ numbers have the mean $\alpha$, their squares have the mean at least $\alpha^2$, with equality only when all of them equal $\alpha$. The lemma is the limit form of this fact. It is quoted here; its proof is Exercise 3.5-9, with the solution in X2, Exercise 3.5-9.

*Example.* Take $m=2$, $\alpha=\frac12$ and $y_{1n}=\frac12+c(-1)^n$, $y_{2n}=\frac12-c(-1)^n$. The sums are always $1=2\alpha$ and the sums of squares are $\frac12+2c^2$. The bound $\frac12+2c^2\le2\alpha^2=\frac12$ holds only for $c=0$, and indeed the two sequences converge only for $c=0$. The condition on the squares is what rules out the oscillation.

**Theorem C3.3.5.11 (existence, Franklin, TAOCP Theorem 3.5F).** The sequence $U_n=\theta^n\bmod1$ is $\infty$-distributed for almost all real $\theta>1$. In particular $\infty$-distributed $[0,1)$ sequences exist.

Node: Theorem 3.5F · Lean: not yet stated

*Explanation.* The theorem is due to J. N. Franklin (Math. Comp. 17, 1963). It is quoted here without proof; the book refers to Franklin's paper for the proof. The statement is about almost all $\theta$ and does not name one. For $\theta=2$ it fails, since $\{2^n\}=0$ for every $n$.

*Example.* The theorem says that the set of $\theta>1$ for which $\{\theta^n\}$ fails to be $\infty$-distributed has Lebesgue measure zero. It gives a sequence only after a $\theta$ is chosen at random.

### Algorithms and programs

**Algorithm C3.3.5.12 (reversal of the binary digits, TAOCP Lemma 3.5T).** Input: an integer $n\ge0$. Output: the number $V_n\in[0,1)$ obtained by writing $n=(b_r\ldots b_1b_0)_2$ and reading the bits backwards after the binary point, $V_n=(0.b_0b_1\ldots b_r)_2$.

Node: Lemma 3.5T · Lean: not yet stated

*The idea.* The low bit of $n$ becomes the highest bit of $V_n$, so consecutive $n$ alternate between the halves of $[0,1)$.

*The steps.*

```text
x <- 0 ; w <- 1/2
while n > 0:
    if n is odd: x <- x + w
    n <- floor(n / 2) ; w <- w / 2
return x
```

*A worked run.* The values for $n=0,\ldots,7$ are $0,\frac12,\frac14,\frac34,\frac18,\frac58,\frac38,\frac78$ (checked). For $n=13=(1101)_2$ the loop reads the bits $1,0,1,1$ and adds $\frac12$, $\frac18$ and $\frac1{16}$, so $V_{13}=\frac{11}{16}=0.6875$ (checked).

*Correctness.* Bit $i$ of $n$ adds $2^{-(i+1)}$. This is the definition.

*Cost.* $\lfloor\lg n\rfloor+1$ iterations.

**Proposition C3.3.5.13 (the reversed sequence, TAOCP Lemma 3.5T and the remark after it).** For $V_n$ as above, every dyadic cell $I$ of width $2^{-r}$ satisfies $\big|\nu(V\in I,n)-n/2^r\big|\le1$ for every $n\ge1$, so $\langle V_n\rangle$ is equidistributed. The sequence is not $2$-distributed.

Node: none · Lean: not yet stated

*Explanation.* The error of the count in every dyadic cell stays at most $1$ for every length $n$ of the prefix. The pairs have a pattern all the same.

*Example.* For every $n<5000$ and $r\le7$ the largest deviation $|\nu-n/2^r|$ is $\frac{127}{128}\le1$ (checked by exact counting). In the box $[0,\frac12)\times[\frac12,1)$ the pairs $(V_n,V_{n+1})$ lie $2048$ times among the first $4095$ pairs, the frequency $0.5001$ against $0.25$ (checked).

*Proof.* The cell with the binary prefix $b_1\ldots b_r$ contains $V_k$ exactly when the low $r$ bits of $k$ are $b_r\ldots b_1$, that is, when $k\equiv c\pmod{2^r}$ for one residue $c$. In $\{0,\ldots,n-1\}$ the number of such $k$ is $\lfloor n/2^r\rfloor$ or $\lfloor n/2^r\rfloor+1$, so the deviation from $n/2^r$ is less than $1$. Theorem C3.3.5.5 with $k=1$ gives equidistribution. For the pairs: $V_n<\frac12$ exactly when the low bit of $n$ is $0$, and then $n+1$ is odd, so $V_{n+1}\ge\frac12$. Thus $V_n<\frac12\le V_{n+1}$ for every even $n$ and for no odd $n$, and the frequency of the box $[0,\frac12)\times[\frac12,1)$ is $\frac12$, not $\frac14$. $\blacksquare$

### The exercises

The table of the $44$ exercises of Section 3.5 is at the end of the third file of this section, with the links to the solutions.

### Lean

The project tamnd/taocp-lean has no file for Chapter 3 of Volume 2, so none of the results of this file is stated in Lean yet. The first statements to try are the finite ones: the counting bound of Proposition C3.3.5.13 for each fixed $r$, and the sandwich step in the proof of Theorem C3.3.5.5.

### Notes and history

The definitions of probability along a sequence and of $k$-distribution are those of the section. The section credits the idea of an $(m,k)$-distributed sequence to Borel (1909), the notion of an $\infty$-distributed sequence, also called completely equidistributed, to Korobov (1948), and an independent study of such sequences to Franklin (1963). Theorem C3.3.5.9 is due to Niven and Zuckerman (1951). The binary reversal sequence is the one of van der Corput (1935) in the notation of the section. The statements and proofs here are the handbook's own wording; Theorem C3.3.5.9, Lemma C3.3.5.10 and Theorem C3.3.5.11 are quoted from the book and from the papers it cites.
