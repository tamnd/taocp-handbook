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
reviewed_by: []
---
## Finite sequences, complexity and statistical tests

### Overview

A computer produces finite sequences, so the last part of Section 3.5 of TAOCP turns to definitions for them. This file states the finite analogues Q1 and Q2 of the first and the sixth definitions with explicit tolerances, counts the binary sequences of length $16$ that satisfy them, proves a union bound that shows that sequences satisfying Q2 exist when the set of selection algorithms is small, and gives the complexity definition of Kolmogorov and Martin-Löf with the counting argument that most strings are incompressible. The last part is the theory of pseudorandom generators as sources of strings: Definition P, the reduction of an arbitrary statistical test to a prediction test (Lemma P1, proved here with a small exact example), and the lemmas, the algorithm and the theorem on the muddle-square generator, which are quoted without proof.

### The ideas

**Finite means tolerances.** For a string of length $N$ every frequency is a rational with denominator at most $N$, so equality with $b^{-k}$ is replaced by a tolerance $\epsilon$. The statement depends on $\epsilon$, and the number of strings that pass it can be counted.

**Only short windows can be tested.** A string of length $N$ has at most $N$ windows, so windows of length $k$ with $b^k>N$ cannot have every pattern. This is why Definition Q1 stops at $k\le\log_bN$.

**Few algorithms, many strings.** If the set of selection algorithms is small, almost every string is balanced along each of them, by a union bound over the algorithms.

**Incompressible strings.** A string is random if no program much shorter than the string prints it. There are few short programs, so most strings are incompressible. But the shortest-program length cannot be computed.

**Generators as sources.** A generator with a short seed gives a multiset of long strings. A test is an algorithm that outputs one bit. The generator is good when no fast test tells it from the multiset of all strings, and the central fact is that any such test can be turned into a predictor of one bit from the others.

### Definitions, results and proofs

**Definition C3.3.5.26 (finite equidistribution, TAOCP Definition Q1, with explicit tolerance).** Let $X_0,\ldots,X_{N-1}$ be a $b$-ary string, $1\le k\le N$, and for a word $x=x_1\ldots x_k$ let $f_k(x)$ be the number of $j$ with $0\le j\le N-k$ and $X_jX_{j+1}\ldots X_{j+k-1}=x$, divided by $N-k+1$. The string is $(k,\epsilon)$-distributed when $|f_k(x)-b^{-k}|\le\epsilon$ for every word $x$ of length $k$. The string is Q1-random with tolerance $\epsilon$ when it is $(k,\epsilon)$-distributed for every $k$ with $1\le k\le\log_bN$.

Node: Definition 3.5Q1 · Lean: not yet stated

*Explanation.* The book states the definition with the symbol $\approx$ and does not fix a tolerance. The handbook fixes one, since otherwise the number of random strings is not defined. A string may be $(k,\epsilon)$-distributed for some $k$ and not for a smaller $k$, since the windows of length $k$ do not determine those of smaller length when only $N-k+1$ of them are counted.

*Example.* For $b=2$ and $N=16$ the orders are $k=1,2,3,4$. Counting all $2^{16}=65536$ binary strings, $57782$ are Q1-random with tolerance $\frac14$, $46702$ with tolerance $\frac3{16}$ and $23048$ with tolerance $\frac18$ (checked by enumeration). The strings $0000000000000000$ and $0101010101010101$ fail at $k=1$ and at $k=2$ respectively for tolerance $\frac18$: the second has $f_1(0)=f_1(1)=\frac12$ and $f_2(01)=\frac8{15}$, $f_2(10)=\frac7{15}$, $f_2(00)=f_2(11)=0$ against $\frac14$.

**Definition C3.3.5.27 (relative randomness, TAOCP Definition Q2).** Let $\mathbf A$ be a finite set of selection algorithms, each of which given a $b$-ary string of length $N$ selects a subsequence $X_{t_1},\ldots,X_{t_m}$ in the way of Definition R5, that is, each term is selected or not by looking only at the terms before it. The string is $(n,\epsilon)$-random with respect to $\mathbf A$ when for every algorithm of $\mathbf A$, either the selected subsequence has $m<n$ terms or $|\nu_a/m-1/b|\le\epsilon$ for every $a$ with $0\le a<b$, where $\nu_a$ is the number of terms equal to $a$ in the subsequence.

Node: Definition 3.5Q2 · Lean: not yet stated

*Explanation.* Only subsequences with at least $n$ terms are tested, since a short subsequence cannot be balanced. The set $\mathbf A$ is the design choice: it should consist of simple algorithms, and its size may grow with $N$.

*Example.* Let $b=2$, $N=16$ and let $\mathbf A$ consist of three algorithms: the whole string, every third term starting with $X_0$, and the terms that follow two consecutive ones ($X_j$ with $j\ge2$ and $X_{j-1}=X_{j-2}=1$). Of the $65536$ binary strings $47616$ (about $72.7\%$) are $(4,\frac14)$-random with respect to $\mathbf A$, $14429$ (about $22.0\%$) are $(4,\frac18)$-random, and $49341$ are $(6,\frac14)$-random (checked by enumeration).

**Proposition C3.3.5.28 (union bound for relative randomness).** Let $\mathbf A$ have $s$ algorithms and let $N\ge n$ and $0<\epsilon$. If $2sNe^{-2n\epsilon^2}<1$, then there is a binary string of length $N$ that is $(n,\epsilon)$-random with respect to $\mathbf A$.

Node: none · Lean: not yet stated

*Explanation.* This is a version of the existence result of Kolmogorov quoted in the section, with a cruder bound; the exact bound of the book is not repeated here. The proof uses the Hoeffding inequality and the fact that the bits selected from a uniformly random string by an algorithm that does not look at the term it decides about are independent fair bits, which are quoted.

*Example.* For $N=1000$, $s=10$, $\epsilon=0.1$ the quantity $2sNe^{-2n\epsilon^2}$ is $6.7$ at $n=400$ and $0.0166$ at $n=700$, and the smallest $n$ for which it is below $1$ is $n=496$ (checked). So some string of length $1000$ is $(496,0.1)$-random with respect to any $10$ selection algorithms.

*Proof.* Take $X_0,\ldots,X_{N-1}$ uniformly at random. Fix an algorithm of $\mathbf A$ and a number $m\ge n$ of terms. The first $m$ selected bits, when there are that many, are independent and fair. By the Hoeffding inequality the probability that the share of ones among them differs from $\frac12$ by more than $\epsilon$ is at most $2e^{-2m\epsilon^2}\le2e^{-2n\epsilon^2}$; the share of zeros is the complement and deviates by the same amount. The subsequence has some length $m\in[n,N]$ at the end, so at most $N$ values of $m$ are possible, and a failure for the final subsequence is a failure for its first $m$ terms for $m$ equal to its length. By the union bound over the $s$ algorithms and at most $N$ lengths the probability of a failure is at most $2sNe^{-2n\epsilon^2}<1$. Some string has no failure. $\blacksquare$

**Definition C3.3.5.29 (program-length randomness, Kolmogorov and Martin-Löf, TAOCP discussion after Definition Q2).** Fix a universal machine. Let $K(x)$ be the length in bits of the shortest program that makes the machine print the binary string $x$. The string $x$ of length $N$ is $c$-incompressible when $K(x)\ge N-c$.

Node: none · Lean: not yet stated

*Explanation.* The book defines randomness of a finite sequence as the maximum of the program length, in the manner of Martin-Löf, and notes that Chaitin gave the same definition independently. The constant $c$ and the machine change $K$ by a bounded amount, and the notion is meaningful only for large $N$.

*Example.* A string of $N=10^6$ copies of $01$ has $K(x)$ of the order $\lg N$ plus the size of a loop, far below $N-c$ for any reasonable $c$. A string given by a long coin-tossing record is, with overwhelming probability, $c$-incompressible for small $c$.

**Proposition C3.3.5.30 (most strings are incompressible).** At least $2^N-2^{N-c}+1$ of the $2^N$ binary strings of length $N$ are $c$-incompressible. The function $K$ is not computable.

Node: none · Lean: not yet stated

*Explanation.* The first statement is a counting argument and is proved here. The second is a theorem of Kolmogorov and Chaitin, quoted without proof.

*Example.* For $N=32$ and $c=3$ there are at most $2^{29}-1=536870911$ programs shorter than $29$ bits, so at least $4294967296-536870911=3758096385$ strings, a share of at least $87.5\%$, are $3$-incompressible (checked). For $c=5$ the share is at least $96.88\%$, namely $4160749569$ strings.

*Proof of the first statement.* A string that is not $c$-incompressible has a program of fewer than $N-c$ bits. The number of binary programs of length less than $N-c$ is $\sum_{\ell=0}^{N-c-1}2^\ell=2^{N-c}-1$, and each program prints at most one string. So at most $2^{N-c}-1$ strings are compressible, and at least $2^N-2^{N-c}+1$ are not. $\blacksquare$

**Definition C3.3.5.31 (statistical test and source, TAOCP Definition P).** An $N$-source is a multiset $S$ of binary strings of length $N$. Let $S_N$ be the multiset of all $2^N$ strings. A test is an algorithm $A$ that reads a string $B$, may flip coins, and outputs $0$ or $1$. Let $P(A,S)$ be the probability that $A(B)=1$ when $B$ is a random element of $S$. The source $S$ passes the test $A$ with tolerance $\epsilon$ when $|P(A,S)-P(A,S_N)|<\epsilon$ and fails it when $|P(A,S)-P(A,S_N)|\ge\epsilon$. The running time $T(A)$ is the maximum over $B\in S_N$ of the expected number of steps.

Node: Definition 3.5P · Lean: not yet stated

*Explanation.* Any algorithm is a test. Every source of fewer than $2^N$ strings fails some test, namely the test that recognizes the elements of $S$, but that test may be too slow, and $T(A)$ measures that.

*Example.* Let $S$ be the $32$ strings of length $N=8$ produced from the seeds $x_0=0,\ldots,31$ by $x_{j+1}=(5x_j+1)\bmod32$ with the output bit $\lfloor x_{j+1}/16\rfloor$. The seeds $0$, $1$ and $7$ give the strings $00110001$, $01100011$ and $01010001$ (checked), and the $32$ strings are distinct. The test "is $B$ in $S$" outputs $1$ always on $S$ and with probability $\frac{32}{256}=\frac18$ on $S_N$, so $S$ fails it with tolerance $\frac78$. Its running time is a table lookup.

**Lemma C3.3.5.32 (from a test to a prediction, TAOCP Lemma P1).** Let $S$ be an $N$-source that fails the test $A$ with tolerance $\epsilon$. Then for some $k$ with $0\le k<N$ there is a prediction test, that is, an algorithm that reads $B_1\ldots B_k$ and guesses $B_{k+1}$, with running time at most $T(A)+O(N)$, which guesses correctly with probability at least $\frac12+\epsilon/N$ when $B$ is a random element of $S$.

Node: Lemma 3.5P1 · Lean: not yet stated

*Explanation.* The book states the conclusion as a failure with tolerance $\epsilon/N$ of the test that outputs $1$ when the guess is right, which is the same quantity since the guess is right with probability $\frac12$ on $S_N$. The proof here fills in the computation that the book leaves to an exercise.

*Example.* For the source of the example above and the test "is $B$ in $S$" the guessing algorithm that always predicts the more frequent next bit among the strings of $S$ with the given prefix has success rate $\frac12,\frac9{16},\frac9{16},\frac{11}{16},\frac{11}{16},\frac78,\frac{15}{16},1$ for $k=0,\ldots,7$ (checked). The best advantage over $\frac12$ is $\frac12$, at $k=7$, and the lemma promises at least $\epsilon/N=\frac{7/8}{8}=\frac7{64}\approx0.109$.

*Proof.* Replacing $A$ by $1-A$ if needed, assume $P(A,S)-P(A,S_N)\ge\epsilon$. For $0\le k\le N$ let $F_k$ be the algorithm that, on input $B_1\ldots B_N$, replaces $B_{k+1},\ldots,B_N$ by fresh fair coin flips and then runs $A$, and let $p_k=P(F_k,S)$. Then $F_N=A$ and $F_0$ ignores its input and acts as $A$ on $S_N$, so $p_N-p_0=P(A,S)-P(A,S_N)\ge\epsilon$. The sum $\sum_{k=0}^{N-1}(p_{k+1}-p_k)$ is at least $\epsilon$, so for some $k$, $p_{k+1}-p_k\ge\epsilon/N$. Consider the algorithm $G$ that reads $B_1\ldots B_k$, flips $r_{k+1},\ldots,r_N$, runs $A$ on $B_1\ldots B_kr_{k+1}\ldots r_N$ and guesses $r_{k+1}$ if the output is $1$ and $1-r_{k+1}$ if it is $0$. Let $a=A(B_1\ldots B_{k+1}r_{k+2}\ldots r_N)$ and $a'=A(B_1\ldots B_k(1-B_{k+1})r_{k+2}\ldots r_N)$. Then $p_{k+1}=P(a=1)$ and, since $r_{k+1}$ equals $B_{k+1}$ or $1-B_{k+1}$ with probability $\frac12$ each, $p_k=\frac12P(a=1)+\frac12P(a'=1)$. The guess is right when $r_{k+1}=B_{k+1}$ and the output is $1$, or when $r_{k+1}\ne B_{k+1}$ and the output is $0$, so $P(\text{right})=\frac12P(a=1)+\frac12(1-P(a'=1))=\frac12+p_{k+1}-p_k\ge\frac12+\epsilon/N$. $\blacksquare$

**Lemma C3.3.5.33 (shift-symmetric, iterative and one-way sources, TAOCP Lemmas P2, P3, P4).** An $N$-source is shift-symmetric when every window $B_i\ldots B_{i+k-1}$ of length $k$ has the same distribution for all valid $i$. It is iterative when it consists of the strings $f(g(X_0))f(g^{(2)}(X_0))\ldots f(g^{(N)}(X_0))$ for $X_0$ ranging over a set $X$, where $g$ is a permutation of $X$ and $f:X\to\{0,1\}$. (P2) If a shift-symmetric $N$-source fails a test with tolerance $\epsilon$, some algorithm with running time at most $T(A)+O(N)$ predicts $B_N$ from $B_1\ldots B_{N-1}$ with probability at least $\frac12+\epsilon/N$. (P3) For an iterative source the same holds for the prediction of $B_1$ from $B_2\ldots B_N$. (P4) For an iterative source corresponding to $f,g,X$ that fails a test with tolerance $\epsilon$, some algorithm guesses $f(x)$ from $g(x)$ with probability at least $\frac12+\epsilon/N$ for a random $x\in X$, with running time at most $T(A)+O(N(T(f)+T(g)))$.

Node: Lemma 3.5P2 · Lean: not yet stated

*Explanation.* These are quoted without proof. Lemma P3 follows from Lemma P2 applied to the reversed source, and Lemma P4 from Lemma P3 by computing $B_2,\ldots,B_N$ from $g(x)$. The point of P4 is that the generator is as secure as the statement that $f(x)$ is hard to guess from $g(x)$.

*Example.* The source of the example of Definition P is iterative: $g(x)=(5x+1)\bmod32$ is a permutation of $\{0,\ldots,31\}$ and $f$ is the top bit. Here $g$ is easy to invert, so $f(x)$ can be computed from $g(x)$ exactly, a guess with probability $1$, and Lemma P4 does not rule out a strong test, in agreement with the table of success rates below.

**Algorithm C3.3.5.34 (amplification of linear guesses, TAOCP Algorithm 3.5L and Theorem 3.5G).** Given an oracle $G$ for a Boolean function of $z\in\{0,1\}^R$ with the correlation $s=\mathrm E\big((-1)^{G(z)+z\cdot x}\big)>0$ to the parity of an unknown vector $x$, the algorithm outputs a list of $2^k$ candidate vectors, and $x$ is likely to be on the list. Theorem G says that if $2^k>\lfloor2R/s^2\rfloor$ then Algorithm L lists $x$ with probability at least $\frac12$, in time $O(k^2R)$ plus $2^kR$ evaluations of $G$.

Node: Algorithm 3.5L · Lean: not yet stated

*Explanation.* Both are quoted without proof, and the steps of Algorithm L are not given here. They are the tool by which a test that distinguishes the muddle-square source yields a method for taking square roots modulo a composite number.

*Example.* With $R=64$ and $s=\frac18$, the bound $\lfloor2R/s^2\rfloor=8192=2^{13}$, so $k=14$ suffices: the algorithm outputs $2^{14}=16384$ candidates (checked).

**Theorem C3.3.5.35 (the muddle-square generator, TAOCP Theorem 3.5P).** Let $M=PQ$ be an $R$-bit Blum integer, that is a product of two primes of the form $4k+3$ of the sizes stated in the book, let $S$ be the $N$-source of bit strings $x\bmod2$ of the successive values $x\leftarrow x^2\bmod M$ for random $x_0$ coprime to $M$ with a random mask, and suppose that $S$ fails a test $A$ with tolerance $\epsilon\ge2^{-N}$. Then there is an algorithm that factors random $R$-bit Blum integers with probability at least $\epsilon/(4N)$ and running time $O\big(N^2R^2\epsilon^{-2}T(A)+N^3R^4\epsilon^{-2}\big)$.

Node: Theorem 3.5P · Lean: not yet stated

*Explanation.* This is quoted without proof. It is a reduction: a fast test that tells the generator from random bits gives a fast factoring algorithm. Its value is the form, and it proves nothing unconditionally, since no fast factoring algorithm is excluded.

*Example.* For $N=10^3$, $R=1024$ and $\epsilon=\frac12$ the success probability is at least $\epsilon/(4N)=\frac1{8000}$, and the second term $N^3R^4\epsilon^{-2}$ of the cost is $4.4\times10^{21}$ steps (checked arithmetic). This is the form of a security statement and not a figure of merit.

### Algorithms and programs

**Algorithm C3.3.5.36 (best prefix predictor).** Input: an $N$-source $S$ given as a list of strings. Output: for each $k=0,\ldots,N-1$ the success rate of the best guess of $B_{k+1}$ from $B_1\ldots B_k$ on $S$.

Node: none · Lean: not yet stated

*The idea.* For each prefix the best guess is the more frequent next bit among the strings of $S$ with that prefix, and the success rate is the share of strings that agree with the guess.

*The steps.*

```text
for k from 0 to N-1:
    tally[w][c] <- 0 for every prefix w of length k and c in {0,1}
    for B in S: tally[B_1..B_k][B_{k+1}] <- tally[B_1..B_k][B_{k+1}] + 1
    rate[k] <- (sum over w of max(tally[w][0], tally[w][1])) / |S|
return rate
```

*A worked run.* On the $32$-string source of the example of Definition P, the rates are $\frac12,\frac9{16},\frac9{16},\frac{11}{16},\frac{11}{16},\frac78,\frac{15}{16},1$ (checked). At $k=0$ the guess is a constant bit, which is right half the time; at $k=7$ the first seven bits fix the seed, so the last bit is known.

*Correctness.* For a fixed prefix the guess that maximizes the number of agreeing strings is the majority bit.

*Cost.* $N$ passes over the source, so $O(N|S|)$ table operations.

### The exercises

The table lists the 44 exercises of Section 3.5.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.5-1 | 10 |  | K2 | not yet stated | X2, Exercise 3.5-1 |
| 3.5-2 | 10 |  | K2 | not yet stated | X2, Exercise 3.5-2 |
| 3.5-3 | 25 | M | K5 | not yet stated | X2, Exercise 3.5-3 |
| 3.5-4 | 14 | ▶ HM | K1 | not yet stated | X2, Exercise 3.5-4 |
| 3.5-5 | 22 | ▶ HM | K3 | not yet stated | X2, Exercise 3.5-5 |
| 3.5-6 | 23 | HM | K1 | not yet stated | X2, Exercise 3.5-6 |
| 3.5-7 | 27 | HM | K1 | not yet stated | X2, Exercise 3.5-7 |
| 3.5-8 | 15 | M | K1 | not yet stated | X2, Exercise 3.5-8 |
| 3.5-9 | 20 | HM | K1 | not yet stated | X2, Exercise 3.5-9 |
| 3.5-10 | 22 | ▶ HM | K3 | not yet stated | X2, Exercise 3.5-10 |
| 3.5-11 | 10 | M | K1 | not yet stated | X2, Exercise 3.5-11 |
| 3.5-12 | 20 | HM | K1 | not yet stated | X2, Exercise 3.5-12 |
| 3.5-13 | 27 | HM | K1 | not yet stated | X2, Exercise 3.5-13 |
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
| 3.5-43 | 26 |  | informal | not yet stated | X2, Exercise 3.5-43 |
| 3.5-44 | 16 | ▶ | informal | not yet stated | X2, Exercise 3.5-44 |

The solutions of all $44$ exercises are in X2, and the links are in the table.

### Lean

The project tamnd/taocp-lean has no file for Chapter 3 of Volume 2, so none of the results of this file is stated in Lean yet. The finite statements are good first targets: the counting bound for incompressible strings, and the hybrid argument of Lemma P1 for explicit finite sources.

### Notes and history

The definitions Q1 and Q2 are those of the section with the tolerance made explicit. The complexity definition is due to Kolmogorov, Martin-Löf and Chaitin. Definition P is the formulation of Yao (1982), the idea of a hard-core bit is due to Blum and Micali, and the section cites Goldreich for later analyses and Blum for the integers that bear his name. The proofs given here are the handbook's own for the counting bound, the union bound and Lemma P1. The results quoted without proof are the non-computability of $K$, the independence of selected bits and the Hoeffding inequality used in the union bound, Lemmas P2, P3 and P4, Algorithm L with Theorem G, and Theorem P.
