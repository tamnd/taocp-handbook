---
title: Finite sequences, complexity and statistical tests
follows: "3.5"
nodes: [Definition 3.5Q1, Definition 3.5Q2, Definition 3.5P, Lemma 3.5P1, Lemma 3.5P2, Lemma 3.5P3, Lemma 3.5P4, Algorithm 3.5L, Theorem 3.5G, Theorem 3.5P]
sources: [Knu97]
reads_with: []
requires: [C3.3.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Finite sequences, complexity and statistical tests

### Overview

A computer produces finite sequences, and Section 3.5 of TAOCP ends with definitions for them. The finite analogues Q1 and Q2 of the first and the sixth definitions come with explicit tolerances, and the binary strings of length $16$ that satisfy them are counted. A union bound shows that strings satisfying Q2 exist when the set of selection algorithms is small. The complexity definition of Kolmogorov and Martin-Löf follows, with the counting argument that most strings are incompressible. The last part treats pseudorandom generators as sources of strings: Definition P, the reduction of an arbitrary statistical test to a prediction test (Lemma P1, quoted with an outline of its proof and a small exact example), and the lemmas, the algorithm and the theorem on the muddle-square generator, which are quoted without proof.

### The ideas

For a string of length $N$ every frequency is a rational with denominator at most $N$, so equality with $b^{-k}$ gives way to a tolerance $\epsilon$. Whether a string passes depends on $\epsilon$, and the strings that pass can be counted.

Only short windows can be tested. A string of length $N$ has at most $N$ windows, so for $b^k>N$ the windows of length $k$ cannot show every pattern, and Definition Q1 stops at $k\le\log_bN$.

If the set of selection algorithms is small, almost every string is balanced along each of them, by a union bound over the algorithms.

A string is random in the sense of complexity when no program much shorter than the string prints it. There are few short programs, so most strings are incompressible, but the length of the shortest program cannot be computed.

A generator with a short seed yields a multiset of long strings. A test is an algorithm that outputs one bit. The generator is good when no fast test tells it from the multiset of all strings, and the central fact is that any such test can be turned into a predictor of one bit from the others.

### Definitions, results and proofs

**Definition C3.3.5.27 (finite equidistribution, TAOCP Definition Q1, with explicit tolerance).** Let $X_0,\ldots,X_{N-1}$ be a $b$-ary string, $1\le k\le N$, and for a word $x=x_1\ldots x_k$ let $f_k(x)$ be the number of $j$ with $0\le j\le N-k$ and $X_jX_{j+1}\ldots X_{j+k-1}=x$, divided by $N-k+1$. The string is $(k,\epsilon)$-distributed when $|f_k(x)-b^{-k}|\le\epsilon$ for every word $x$ of length $k$. The string is Q1-random with tolerance $\epsilon$ when it is $(k,\epsilon)$-distributed for every $k$ with $1\le k\le\log_bN$.

Node: Definition 3.5Q1 · Lean: not yet stated

The book takes the tolerance $1/\sqrt N$, which is $\frac14$ for $N=16$, and divides the counts by $N$. Here the count is divided by the number $N-k+1$ of windows, and $\epsilon$ stays a parameter, so that the effect of the tolerance on the number of random strings is visible. A string may be $(k,\epsilon)$-distributed for some $k$ and not for a smaller one, because only $N-k+1$ windows are counted and the windows of length $k$ do not determine those of smaller length.

For $b=2$ and $N=16$ the orders are $k=1,2,3,4$. Of the $2^{16}=65536$ binary strings, $57782$ are Q1-random with tolerance $\frac14$, $46702$ with tolerance $\frac3{16}$ and $23048$ with tolerance $\frac18$. With tolerance $\frac18$ the string $0000000000000000$ fails at $k=1$ and the string $0101010101010101$ fails at $k=2$: the second has $f_1(0)=f_1(1)=\frac12$ but $f_2(01)=\frac8{15}$, $f_2(10)=\frac7{15}$ and $f_2(00)=f_2(11)=0$, against $\frac14$.

**Definition C3.3.5.28 (relative randomness, TAOCP Definition Q2).** Let $\mathbf A$ be a finite set of selection algorithms, each of which given a $b$-ary string of length $N$ selects a subsequence $X_{t_1},\ldots,X_{t_m}$ by a selection-and-choice procedure in the way of Definition R6: it chooses distinct indices one at a time, each from the values at the indices already chosen, and it decides whether to keep the term at a chosen index by looking only at the terms chosen before it. The string is $(n,\epsilon)$-random with respect to $\mathbf A$ when for every algorithm of $\mathbf A$, either the selected subsequence has $m<n$ terms or $|\nu_a/m-1/b|\le\epsilon$ for every $a$ with $0\le a<b$, where $\nu_a$ is the number of terms equal to $a$ in the subsequence.

Node: Definition 3.5Q2 · Lean: not yet stated

Only subsequences with at least $n$ terms are tested, since a short subsequence cannot be balanced. The set $\mathbf A$ is the design choice. It should consist of simple algorithms, and its size may grow with $N$.

Take $b=2$, $N=16$, and let $\mathbf A$ consist of three algorithms: the whole string, every third term starting with $X_0$, and the terms that follow two consecutive ones ($X_j$ with $j\ge2$ and $X_{j-1}=X_{j-2}=1$). Of the $65536$ binary strings $47616$ (about $72.7\%$) are $(4,\frac14)$-random with respect to $\mathbf A$, $14429$ (about $22.0\%$) are $(4,\frac18)$-random, and $49341$ are $(6,\frac14)$-random.

**Proposition C3.3.5.29 (union bound for relative randomness).** Let $\mathbf A$ have $s$ algorithms and let $N\ge n$ and $0<\epsilon$. If $2sNe^{-2n\epsilon^2}<1$, then there is a binary string of length $N$ that is $(n,\epsilon)$-random with respect to $\mathbf A$.

Node: none · Lean: not yet stated

This is an existence result of the kind that Kolmogorov (Sankhyā A25, 1963) proved and the section quotes, with a different bound, which depends on $N$; Kolmogorov's own bound is not repeated here. The proof draws on two quoted facts: Hoeffding's inequality (1963), and the independence and fairness of the bits that an algorithm selects from a uniformly random string when it never looks at a term before deciding about it.

For $N=1000$, $s=10$ and $\epsilon=0.1$ the quantity $2sNe^{-2n\epsilon^2}$ is $6.7$ at $n=400$ and $0.0166$ at $n=700$, and $n=496$ is the smallest $n$ for which it is below $1$. So some string of length $1000$ is $(496,0.1)$-random with respect to any $10$ selection algorithms.

*Proof.* Take $X_0,\ldots,X_{N-1}$ uniformly at random. Fix an algorithm of $\mathbf A$ and a number $m\ge n$ of terms. The first $m$ selected bits, when there are that many, are independent and fair. By Hoeffding's inequality the probability that the share of ones among them differs from $\frac12$ by more than $\epsilon$ is at most $2e^{-2m\epsilon^2}\le2e^{-2n\epsilon^2}$, and the share of zeros is the complement and deviates by the same amount. A failure of the final subsequence is a failure of its first $m$ terms for $m$ equal to its length, and $m$ takes at most $N$ values in $[n,N]$. By the union bound over the $s$ algorithms and at most $N$ lengths, the probability of a failure is at most $2sNe^{-2n\epsilon^2}<1$. Some string has no failure. $\blacksquare$

**Definition C3.3.5.30 (program-length randomness, Kolmogorov, Martin-Löf and Chaitin, TAOCP discussion after Definition Q2).** Fix a universal machine. Let $K(x)$ be the length in bits of the shortest program that makes the machine print the binary string $x$. The string $x$ of length $N$ is $c$-incompressible when $K(x)\ge N-c$.

Node: none · Lean: not yet stated

Martin-Löf (1966) called random the strings of length $N$ whose shortest program is as long as possible, and Chaitin (1969) gave essentially the same definition independently; Kolmogorov (1965) had introduced program length as a measure of information. The threshold form $K(x)\ge N-c$ is used here. A change of universal machine changes $K$ by at most an additive constant, so the notion has meaning only for large $N$.

A string of $N=10^6$ copies of $01$ has $K(x)$ of the order $\lg N$ plus the size of a loop, far below $N-c$ for any reasonable $c$. A long coin-tossing record is, with overwhelming probability, $c$-incompressible for small $c$.

**Proposition C3.3.5.31 (most strings are incompressible).** At least $2^N-2^{N-c}+1$ of the $2^N$ binary strings of length $N$ are $c$-incompressible. The function $K$ is not computable.

Node: none · Lean: not yet stated

The first statement is a counting argument and is proved here. The second is a standard fact of the theory, quoted without proof; the book of Li and Vitányi (1993) treats it.

For $N=32$ and $c=3$ there are at most $2^{29}-1=536870911$ programs shorter than $29$ bits, so at least $4294967296-536870911=3758096385$ strings, a share of $\frac78+2^{-32}$, just above $87.5\%$, are $3$-incompressible. For $c=5$ the count is at least $4294967296-134217727=4160749569$, a share of $\frac{31}{32}+2^{-32}$, just above $96.875\%$.

*Proof.* For the first statement, a string that is not $c$-incompressible has a program of fewer than $N-c$ bits. The number of binary programs of length less than $N-c$ is $\sum_{\ell=0}^{N-c-1}2^\ell=2^{N-c}-1$, and each program prints at most one string. So at most $2^{N-c}-1$ strings are compressible, and at least $2^N-2^{N-c}+1$ are not. $\blacksquare$

**Definition C3.3.5.32 (statistical test and source, TAOCP Definition P).** An $N$-source is a multiset $S$ of binary strings of length $N$. Let $S_N$ be the multiset of all $2^N$ strings. A test is an algorithm $A$ that reads a string $B$, may flip coins, and outputs $0$ or $1$. Let $P(A,S)$ be the probability that $A(B)=1$ when $B$ is a random element of $S$. The source $S$ passes the test $A$ with tolerance $\epsilon$ when $|P(A,S)-P(A,S_N)|<\epsilon$ and fails it when $|P(A,S)-P(A,S_N)|\ge\epsilon$. The running time $T(A)$ is the maximum over $B\in S_N$ of the expected number of steps.

Node: Definition 3.5P · Lean: not yet stated

Any algorithm is a test. A source of fewer than $2^N$ strings fails the test that recognizes its elements, but that test may be too slow, and $T(A)$ measures the slowness.

Let $S$ be the $32$ strings of length $N=8$ produced from the seeds $x_0=0,\ldots,31$ by $x_{j+1}=(5x_j+1)\bmod32$ with the output bit $\lfloor x_{j+1}/16\rfloor$. The seeds $0$, $1$ and $7$ give the strings $00110001$, $01100011$ and $01010001$, and the $32$ strings are distinct. The test "is $B$ in $S$" outputs $1$ always on $S$ and with probability $\frac{32}{256}=\frac18$ on $S_N$, so $S$ fails it with tolerance $\frac78$. Its running time is that of a table lookup.

**Lemma C3.3.5.33 (from a test to a prediction, TAOCP Lemma P1).** Let $S$ be an $N$-source that fails the test $A$ with tolerance $\epsilon$. Then for some $k$ with $0\le k<N$ there is a prediction test, that is, an algorithm that reads $B_1\ldots B_k$ and guesses $B_{k+1}$, with running time at most $T(A)+O(N)$, which guesses correctly with probability at least $\frac12+\epsilon/N$ when $B$ is a random element of $S$.

Node: Lemma 3.5P1 · Lean: not yet stated

The book states the conclusion as a failure, with tolerance $\epsilon/N$, of the test that outputs $1$ when the guess is right. The two forms agree, since any guess is right with probability $\frac12$ on $S_N$. The lemma is quoted here with an outline of its proof.

For the source above and the test "is $B$ in $S$", the guesser that always predicts the more frequent next bit among the strings of $S$ with the given prefix has success rate $\frac12,\frac9{16},\frac9{16},\frac{11}{16},\frac{11}{16},\frac78,\frac{15}{16},1$ for $k=0,\ldots,7$. The best advantage over $\frac12$ is $\frac12$, at $k=7$, and the lemma promises at least $\epsilon/N=\frac{7/8}{8}=\frac7{64}\approx0.109$.

In outline the proof runs as follows. Assume $P(A,S)-P(A,S_N)\ge\epsilon$, complementing the output of $A$ if needed. For $0\le k\le N$ consider the hybrid test that keeps the first $k$ bits of its input, replaces the other $N-k$ bits by fresh coin flips and runs $A$. The hybrid with $k=N$ is $A$ on $S$, and the hybrid with $k=0$ behaves like $A$ on $S_N$. The $N$ steps between consecutive hybrids add up to at least $\epsilon$, so one step, from $k$ to $k+1$, is at least $\epsilon/N$. The predictor for $B_{k+1}$ flips its own bits for the positions $k+1,\ldots,N$, runs $A$, and keeps its flipped bit for position $k+1$ when $A$ outputs $1$ and complements it otherwise. Its advantage equals the step from $k$ to $k+1$; this is Exercise 3.5-40, and the solution is in X2, Exercise 3.5-40.

**Lemma C3.3.5.34 (shift-symmetric, iterative and one-way sources, TAOCP Lemmas P2, P3, P4).** An $N$-source is shift-symmetric when every window $B_i\ldots B_{i+k-1}$ of length $k$ has the same distribution for all valid $i$. It is iterative when it consists of the strings $f(g(X_0))f(g^{(2)}(X_0))\ldots f(g^{(N)}(X_0))$ for $X_0$ ranging over a set $X$, where $g$ is a permutation of $X$ and $f:X\to\{0,1\}$. (P2) If a shift-symmetric $N$-source fails a test with tolerance $\epsilon$, some algorithm with running time at most $T(A)+O(N)$ predicts $B_N$ from $B_1\ldots B_{N-1}$ with probability at least $\frac12+\epsilon/N$. (P3) For an iterative source the same holds for the prediction of $B_1$ from $B_2\ldots B_N$. (P4) For an iterative source corresponding to $f,g,X$ that fails a test with tolerance $\epsilon$, some algorithm guesses $f(x)$ from $g(x)$ with probability at least $\frac12+\epsilon/N$ for a random $x\in X$, with running time at most $T(A)+O(N(T(f)+T(g)))$.

Node: Lemma 3.5P2 · Lean: not yet stated

The three statements are quoted without proof. P3 follows from P2 applied to the reversed source, and P4 from P3 by computing $B_2,\ldots,B_N$ from $g(x)$. The content of P4 is that the generator is as secure as the statement that $f(x)$ is hard to guess from $g(x)$.

The source of the example of Definition P is iterative: $g(x)=(5x+1)\bmod32$ is a permutation of $\{0,\ldots,31\}$ and $f$ is the top bit. Since $g$ is easy to invert, $f(x)$ can be computed from $g(x)$ exactly, a guess with probability $1$, and P4 does not rule out a strong test, in agreement with the success rates listed above.

**Algorithm C3.3.5.35 (amplification of linear guesses, TAOCP Algorithm 3.5L and Theorem 3.5G).** Given an oracle $G$ for a Boolean function of $z\in\{0,1\}^R$ with the correlation $s=\mathrm E\big((-1)^{G(z)+z\cdot x}\big)>0$ to the parity of an unknown vector $x$, the algorithm outputs a list of $2^k$ candidate vectors, and $x$ is likely to be on the list. The book's Theorem G says that if $2^k>\lceil2R/s^2\rceil$ then its Algorithm L lists $x$ with probability at least $\frac12$, in time $O(k2^kR)$ plus the time of $2^kR$ evaluations of $G$.

Node: Algorithm 3.5L · Lean: not yet stated

Both are quoted without proof, and the steps of the book's algorithm are not given here. Together they turn a test that distinguishes the muddle-square source into a method for taking square roots modulo a composite number.

With $R=64$ and $s=\frac18$ the bound is $\lceil2R/s^2\rceil=8192=2^{13}$, so $k=14$ is the smallest $k$ allowed, and the algorithm outputs $2^{14}=16384$ candidates.

**Theorem C3.3.5.36 (the muddle-square generator, TAOCP Theorem 3.5P).** Let $M=PQ$ be an $R$-bit Blum integer, that is $2^{R-1}<M<2^R$ with primes $P\equiv Q\equiv3\pmod4$ in the ranges $2^{(R-2)/2}<P<2^{(R-1)/2}$ and $2^{R/2}<Q<2^{(R+1)/2}$. Choose $x_0$ at random with $0<x_0<M$ and $\gcd(x_0,M)=1$, and a random $R$-bit mask $z$. Let $S$ be the $N$-source whose string for $(x_0,z,M)$ is formed by the successive values $x\leftarrow x^2\bmod M$, each giving the bit $x\cdot z\bmod2$, the parity of the bitwise AND of $x$ and $z$. Suppose that $S$ fails a test $A$ with tolerance $\epsilon\ge2^{-N}$. Then there is an algorithm that factors random $R$-bit Blum integers with probability at least $\epsilon/(4N)$ and running time $O\big(N^2R^2\epsilon^{-2}T(A)+N^3R^4\epsilon^{-2}\big)$.

Node: Theorem 3.5P · Lean: not yet stated

The theorem is quoted without proof. It is a reduction: a fast test that tells the generator from random bits gives a fast factoring algorithm. Its value lies in this form, and it proves nothing unconditionally, since no fast factoring algorithm is excluded.

For $N=10^3$, $R=1024$ and $\epsilon=\frac12$ the success probability is at least $\epsilon/(4N)=\frac1{8000}$, and the second term $N^3R^4\epsilon^{-2}$ of the cost is $4.4\times10^{21}$ steps. The figure has the shape of a security statement and is not a measure of merit.

### Algorithms and programs

**Algorithm C3.3.5.37 (best prefix predictor).** Input: an $N$-source $S$ given as a list of strings. Output: for each $k=0,\ldots,N-1$ the success rate of the best guess of $B_{k+1}$ from $B_1\ldots B_k$ on $S$.

Node: none · Lean: not yet stated

For each prefix the best guess is the more frequent next bit among the strings of $S$ with that prefix, and the success rate is the share of strings that agree with the guess.

```text
for k from 0 to N-1:
    tally[w][c] <- 0 for every prefix w of length k and c in {0,1}
    for B in S: tally[B_1..B_k][B_{k+1}] <- tally[B_1..B_k][B_{k+1}] + 1
    rate[k] <- (sum over w of max(tally[w][0], tally[w][1])) / |S|
return rate
```

On the $32$-string source of the example of Definition P the rates are $\frac12,\frac9{16},\frac9{16},\frac{11}{16},\frac{11}{16},\frac78,\frac{15}{16},1$. At $k=0$ the guess is a constant bit, right half the time, and at $k=7$ the first seven bits fix the seed, so the last bit is known.

For a fixed prefix the guess that maximizes the number of agreeing strings is the majority bit, which proves correctness. The algorithm makes $N$ passes over the source, so it costs $O(N|S|)$ table operations.

### The exercises

The table lists the 44 exercises of Section 3.5.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.5-1 | 10 |  | K2 | not yet stated | X2, Exercise 3.5-1 |
| 3.5-2 | 10 |  | K2 | not yet stated | X2, Exercise 3.5-2 |
| 3.5-3 | 22 | M | K5 | not yet stated | X2, Exercise 3.5-3 |
| 3.5-4 | 14 | HM | K1 | not yet stated | X2, Exercise 3.5-4 |
| 3.5-5 | 22 | ▶ HM | K3 | not yet stated | X2, Exercise 3.5-5 |
| 3.5-6 | 23 | HM | K1 | not yet stated | X2, Exercise 3.5-6 |
| 3.5-7 | 27 | HM | K1 | not yet stated | X2, Exercise 3.5-7 |
| 3.5-8 | 15 | M | K1 | not yet stated | X2, Exercise 3.5-8 |
| 3.5-9 | 20 | HM | K1 | not yet stated | X2, Exercise 3.5-9 |
| 3.5-10 | 22 | ▶ HM | K3 | not yet stated | X2, Exercise 3.5-10 |
| 3.5-11 | 10 | M | K1 | not yet stated | X2, Exercise 3.5-11 |
| 3.5-12 | 20 | HM | K1 | not yet stated | X2, Exercise 3.5-12 |
| 3.5-13 | 27 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-13 |
| 3.5-14 | 25 | HM | K1 | not yet stated | X2, Exercise 3.5-14 |
| 3.5-15 | 30 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-15 |
| 3.5-16 | 38 | HM | K1 | not yet stated | X2, Exercise 3.5-16 |
| 3.5-17 | 50 | HM | K9 | not yet stated | X2, Exercise 3.5-17 |
| 3.5-18 | 22 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-18 |
| 3.5-19 | 35 | HM | K2 | not yet stated | X2, Exercise 3.5-19 |
| 3.5-20 | 36 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-20 |
| 3.5-21 | 40 | HM | K1 | not yet stated | X2, Exercise 3.5-21 |
| 3.5-22 | 30 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-22 |
| 3.5-23 | 32 | M | K1 | not yet stated | X2, Exercise 3.5-23 |
| 3.5-24 | 35 | ▶ M | K1 | not yet stated | X2, Exercise 3.5-24 |
| 3.5-25 | 20 | HM | K1 | not yet stated | X2, Exercise 3.5-25 |
| 3.5-26 | 34 | HM | K1 | not yet stated | X2, Exercise 3.5-26 |
| 3.5-27 | 48 | HM | K9 | not yet stated | X2, Exercise 3.5-27 |
| 3.5-28 | 21 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-28 |
| 3.5-29 | 34 | HM | K1 | not yet stated | X2, Exercise 3.5-29 |
| 3.5-30 | 39 | ▶ M | K1 | not yet stated | X2, Exercise 3.5-30 |
| 3.5-31 | 30 | M | K1 | not yet stated | X2, Exercise 3.5-31 |
| 3.5-32 | 24 | M | K1 | not yet stated | X2, Exercise 3.5-32 |
| 3.5-33 | 22 | HM | K1 | not yet stated | X2, Exercise 3.5-33 |
| 3.5-34 | 25 | ▶ M | K5 | not yet stated | X2, Exercise 3.5-34 |
| 3.5-35 | 35 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-35 |
| 3.5-36 | 30 | HM | K1 | not yet stated | X2, Exercise 3.5-36 |
| 3.5-37 | 37 | M | K1 | not yet stated | X2, Exercise 3.5-37 |
| 3.5-38 | 49 | M | K9 | not yet stated | X2, Exercise 3.5-38 |
| 3.5-39 | 45 | HM | K9 | not yet stated | X2, Exercise 3.5-39 |
| 3.5-40 | 28 | M | K1 | not yet stated | X2, Exercise 3.5-40 |
| 3.5-41 | 21 | M | K5 | not yet stated | X2, Exercise 3.5-41 |
| 3.5-42 | 28 | ▶ M | K1 | not yet stated | X2, Exercise 3.5-42 |
| 3.5-43 | 20 |  | informal | not yet stated | X2, Exercise 3.5-43 |
| 3.5-44 | 16 | ▶ | informal | not yet stated | X2, Exercise 3.5-44 |

The solutions of all $44$ exercises are in X2, and the table links to each.

### Lean

No result of this file is proved in Lean. The finite statements could be formalized by counting: the bound on incompressible strings, and the hybrid argument of Lemma P1 for explicit finite sources.

### Notes and history

The definitions Q1 and Q2 are those of the section with the tolerance made explicit, and the section credits Q2 to Kolmogorov (1963). The complexity definition goes back to Kolmogorov (1965), Martin-Löf (1966) and Chaitin (1969). Definition P is the formulation of Yao (1982). Blum and Micali (1982, 1984) introduced hard-core bits and built the first sequences proved to pass all feasible tests under a hardness assumption. Goldreich and Levin (1989) showed that a random mask yields hard-core bits, and Rackoff refined their method into the amplification algorithm. The Blum integers are named after Blum (1982). The counting bound and the union bound are proved here. The results quoted without proof are the non-computability of $K$, the independence of selected bits and Hoeffding's inequality used in the union bound, Lemma P1 (with an outline of its proof), Lemmas P2, P3 and P4, the book's Algorithm L with Theorem G, and Theorem P.
