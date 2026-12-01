---
title: The definitions R1 to R6
follows: "3.5"
nodes: [Definition 3.5R1, Definition 3.5R2, Definition 3.5R3, Definition 3.5R4, Definition 3.5R5, Definition 3.5R6, Algorithm 3.5W, Theorem 3.5W, Theorem 3.5M]
sources: [Knu97]
reads_with: []
requires: [C3.3.5.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The definitions R1 to R6

### Overview

Section 3.5 of TAOCP offers six definitions of a random infinite sequence, each answering an objection to the one before. This file states them in full, proves which of them can have no sequence at all (R2 and R3), proves that the fifth implies infinite distribution, proves that no computable sequence satisfies the fifth, and proves a finite version of the construction of Wald, which builds a sequence whose subsequences along any chosen finite list of rules are equidistributed. The measure result (almost all binary sequences satisfy R6) and the infinite form of Wald's construction are quoted with the idea of the proof.

### The ideas

**Equidistribution is about limits.** A definition that looks only at limiting frequencies of tuples (R1) accepts sequences whose first million terms are all zero.

**Properties of almost all sequences.** A definition that demands every property that holds with probability one (R2) is too strong, because the property "this sequence is not the given sequence" holds with probability one.

**Subsequences.** Asking every infinite subsequence to be $\infty$-distributed (R3) is too strong, because every sequence of reals has a monotone subsequence. The cure is to let only subsequences chosen without looking at the term itself count (R4 to R6).

**Computable rules.** There are countably many algorithms and uncountably many sequences, so a sequence can pass all the computable tests. The price is that such a sequence cannot itself be computable.

**Waiting for the rules to show their hand.** Given finitely many rules, the next term can be chosen in the way that keeps every selected subsequence balanced: put it in the cell indicated by the rules and take the next value of a perfectly balanced sequence in that cell.

### Definitions, results and proofs

**Definition C3.3.5.14 (R1, TAOCP Definition R1).** A $[0,1)$ sequence is R1-random when it is $\infty$-distributed.

Node: Definition 3.5R1 · Lean: not yet stated

*Explanation.* Every statistical test in Section 3.3 that is a statement about frequencies of tuples is satisfied. The definition is only about limits, so changing a finite number of terms leaves a sequence R1-random.

*Example.* If $\langle U_n\rangle$ is R1-random, the sequence obtained by replacing the first $10^6$ terms by $0$ is also R1-random, although it begins with a run of a million equal terms.

**Definition C3.3.5.15 (R2, TAOCP Definition R2).** A $[0,1)$ sequence $\langle U_n\rangle$ is R2-random when every property $P$ that holds with probability one for a sequence of independent uniform random variables holds for $\langle U_n\rangle$.

Node: Definition 3.5R2 · Lean: not yet stated

*Explanation.* The probability is the product measure on sequences. The definition is a rendering of the idea that a random sequence has all the properties of a typical sequence.

*Example.* The property "the terms are pairwise distinct" has probability one, so an R2-random sequence has no repeated term. This is a reasonable demand, and Proposition C3.3.5.20 shows that the definition goes too far.

**Definition C3.3.5.16 (R3, TAOCP Definition R3).** A $[0,1)$ sequence is R3-random when each of its infinite subsequences is $\infty$-distributed.

Node: Definition 3.5R3 · Lean: not yet stated

*Explanation.* A subsequence is $\langle U_{n_j}\rangle$ for a strictly increasing sequence of indices, chosen in any way whatever.

*Example.* The subsequence of the even indices must be $\infty$-distributed, and so must the subsequence of the indices $n$ for which $U_n<\frac12$ (it is supposed to be uniform on $[0,1)$ but lies in $[0,\frac12)$). So no sequence is R3-random; this is Proposition C3.3.5.21.

**Definition C3.3.5.17 (R4, TAOCP Definition R4).** A $[0,1)$ sequence $\langle U_n\rangle$ is R4-random when for every effective algorithm that gives an infinite sequence of distinct nonnegative integers $s_0,s_1,\ldots$, the subsequence $U_{s_0},U_{s_1},\ldots$ is $\infty$-distributed.

Node: Definition 3.5R4 · Lean: not yet stated

*Explanation.* The algorithm gets only $n$ as input. It cannot look at the terms $U_k$, so it cannot select the terms that lie in $[0,\frac12)$.

*Example.* The algorithm with $s_n=2n$, or $s_n=n^2$, or $s_n=p_n$ (the $n$-th prime) is effective, and R4 requires $U_{p_n}$ to be $\infty$-distributed.

**Definition C3.3.5.18 (R5, TAOCP Definition R5).** A computable subsequence rule for $b$-ary sequences is a computable function $\mathcal R$ from the finite words over $\{0,\ldots,b-1\}$ to $\{0,1\}$; it selects the term $X_n$ when $\mathcal R(X_0\ldots X_{n-1})=1$. A $b$-ary sequence is R5-random when every infinite subsequence selected by a computable subsequence rule is $1$-distributed. A $[0,1)$ sequence $\langle U_n\rangle$ is R5-random when $\langle\lfloor bU_n\rfloor\rangle$ is R5-random for every integer $b\ge2$.

Node: Definition 3.5R5 · Lean: not yet stated

*Explanation.* The rule sees all earlier terms and not the term it decides about, and it knows $n$ as the length of its input. Only $1$-distribution is asked of the subsequences, and Proposition C3.3.5.22 shows that infinite distribution of the whole sequence follows.

*Example.* For binary sequences, "select $X_n$ when $X_{n-1}=1$" and "select $X_n$ when $X_{n-2}X_{n-1}=01$" are computable rules. R5 requires that the terms that follow a $1$ contain about half zeros, and the terms after $01$ also.

**Definition C3.3.5.19 (R6, TAOCP Definition R6).** A $b$-ary sequence $\langle X_n\rangle$ is R6-random when for every effective algorithm that picks an infinite sequence of distinct nonnegative integers $s_0,s_1,\ldots$ with $s_n$ computed from $n$ and the values $X_{s_0},\ldots,X_{s_{n-1}}$, the subsequence $\langle X_{s_n}\rangle$ is R5-random. A $[0,1)$ sequence $\langle U_n\rangle$ is R6-random when $\langle\lfloor bU_n\rfloor\rangle$ is R6-random for all $b\ge2$.

Node: Definition 3.5R6 · Lean: not yet stated

*Explanation.* The algorithm may now choose the next index after seeing the terms already chosen, but never the term at the index it picks. Taking $s_n=n$ shows that R6 implies R5.

*Example.* The algorithm that picks $s_0=0$ and then, depending on the value $X_{s_{n-1}}$ just seen, picks the index at distance $1$ or $2$ beyond the last index picked, defines a subsequence that must be R5-random in turn.

**Proposition C3.3.5.20 (R2 is empty, TAOCP discussion of Definition R2).** No sequence is R2-random.

Node: none · Lean: not yet stated

*Explanation.* The definition quantifies over all properties, including those that mention one particular sequence.

*Example.* For the sequence $0,0,0,\ldots$ the property "$V_n\ne0$ for some $n$" has probability one and fails.

*Proof.* Let $\langle U_n\rangle$ be any sequence and let $P(V)$ be the property that $V_n\ne U_n$ for some $n$. For independent uniform $V_n$ the event $V_n=U_n$ has probability $0$ for each $n$, and the event that $V_n=U_n$ for all $n$ is contained in each of these, so it has probability $0$. Hence $P$ holds with probability one and fails for $V=U$. $\blacksquare$

**Proposition C3.3.5.21 (R3 is empty, TAOCP discussion of Definition R3).** No sequence is R3-random.

Node: none · Lean: not yet stated

*Explanation.* The proof uses the infinite form of the Erdős and Szekeres lemma, in the easy version for infinite sequences.

*Example.* In the sequence $0.5,0.2,0.8,0.1,0.9,0.3,\ldots$ the subsequence $0.5,0.8,0.9,\ldots$ (each new term the first later term larger than the last) increases.

*Proof.* Every infinite sequence of reals has an infinite monotone subsequence: call an index $n$ a peak if $U_n\ge U_m$ for all $m>n$. If there are infinitely many peaks they form a non-increasing subsequence. Otherwise after the last peak every index $n$ has some later $m$ with $U_m>U_n$, and one builds a strictly increasing subsequence. A bounded monotone subsequence converges to a limit $L$. If it were $1$-distributed, the frequency of its terms in $[0,x)$ would be $x$ for every $x$; but for $x\ne L$ the terms are eventually all below $x$ or all at least $x$, so the frequency is $0$ or $1$, not $x$ for $0<x<1$. $\blacksquare$

**Proposition C3.3.5.22 (R5 gives infinite distribution, TAOCP remark after Definition R5).** An R5-random $b$-ary sequence is $k$-distributed for every $k$, and an R5-random $[0,1)$ sequence is $\infty$-distributed. Hence R6 implies R5 and R5 implies R1.

Node: none · Lean: not yet stated

*Explanation.* The proof builds the rule that looks at the $k-1$ terms before the position, so that $k$-distribution is a sequence of statements about one-term subsequences.

*Example.* To show that the pair $01$ has frequency $\frac14$ in a binary R5-random sequence, use the rule "select $X_n$ when $X_{n-1}=0$". The selected terms are $1$-distributed, so the share of selected terms that equal $1$ is $\frac12$, and the selected terms are about half of all terms (by $1$-distribution of the sequence itself), so the pair $01$ has frequency $\frac12\cdot\frac12=\frac14$.

*Proof.* Induction on $k$. For $k=1$ take the rule that selects every term. Assume the claim for $k-1$ and let $w=x_1\ldots x_{k-1}$. By the induction hypothesis the word $w$ occurs, at positions $n-k+1,\ldots,n-1$, with the frequency $b^{-(k-1)}>0$, so it occurs infinitely often. The rule that selects $X_n$ when the last $k-1$ terms before it equal $w$ is computable and selects an infinite subsequence, so by R5 the symbol $x_k$ has the frequency $\frac1b$ among the selected terms. The number of selected terms below $n$ is $b^{-(k-1)}n+o(n)$, so the number of $j<n$ with $X_j\ldots X_{j+k-1}=wx_k$ is $b^{-k}n+o(n)$. For a $[0,1)$ sequence apply this to $\lfloor2^rU_n\rfloor$ for each $r$ and use Theorem C3.3.5.5. $\blacksquare$

**Proposition C3.3.5.23 (no computable sequence is R5-random).** A binary sequence $\langle X_n\rangle$ given by an algorithm that computes $X_n$ from $n$ is not R5-random.

Node: none · Lean: not yet stated

*Explanation.* Passing every computable selection rule forces a sequence to be non-computable.

*Example.* The binary expansion of $\sqrt2-1$ begins $0,1,1,0,1,0,1,0,0,0,0,0,1,0,0,1$ (checked with $50$ digits). The ones occur at the positions $1,2,4,6,12,15$ of the first $16$ places, and the rule below selects exactly them.

*Proof.* The rule $\mathcal R(X_0\ldots X_{n-1})$ that computes $X_n$ from $n$ (it knows $n$ as the length of its input) and outputs $1$ iff $X_n=1$ is a computable subsequence rule. It selects exactly the terms equal to $1$. If infinitely many terms are $1$, the selected subsequence is $1,1,1,\ldots$ and is not $1$-distributed. If only finitely many are $1$, the rule that selects every term gives a subsequence whose frequency of zeros is $1$. $\blacksquare$

### Algorithms and programs

**Algorithm C3.3.5.24 (Wald's construction for finitely many rules, TAOCP Algorithm 3.5W).** Input: computable subsequence rules $\mathcal R_1,\ldots,\mathcal R_m$ for $[0,1)$ sequences of rationals and a length $N$. Output: $U_0,\ldots,U_{N-1}$. Run without the bound $N$, the procedure defines an infinite sequence in which the subsequence selected by each $\mathcal R_i$ is $1$-distributed whenever it is infinite.

Node: Algorithm 3.5W · Lean: not yet stated

*The idea.* The rules decide the membership of $U_n$ in each of the $m$ subsequences from the earlier terms. The $2^m$ possible answers form a cell. Each cell keeps its own counter, and the next term in the cell is the next reversed value $V_k$ of Algorithm C3.3.5.12.

*The steps.*

```text
count[c] <- 0 for every cell c in {0,1}^m
for n from 0 to N-1:
    for i from 1 to m: a[i] <- R_i(U_0 ... U_{n-1})
    c <- (a[1], ..., a[m])
    U_n <- V(count[c]) ; count[c] <- count[c] + 1
```

*A worked run.* Take $m=2$, the rule $\mathcal R_1$ "$n$ is even" and the rule $\mathcal R_2$ "$n\ge1$ and $U_{n-1}<\frac12$". The first twelve terms are $0,0,0,\frac12,\frac12,0,\frac12,\frac12,\frac14,\frac14,\frac14,\frac34$ and the cells are $(1,0),(0,1),(1,1),(0,1),(1,0),(0,0),(1,1),(0,0),(1,0),(0,1),(1,1),(0,1)$ (checked). Over $4000$ terms each of the four cells holds exactly $1000$ terms, each of the two subsequences has $2000$ terms with the largest deviation of any dyadic cell count up to $r=4$ equal to $1$, and the fraction below $\frac12$ is exactly $\frac12$ in both (checked).

*Correctness.* Theorem C3.3.5.25 below.

*Cost.* $m$ rule evaluations and one bit reversal per term. The rules may be expensive: this is the cost of the rules, not of the construction.

**Theorem C3.3.5.25 (Wald, finite form, TAOCP Theorem 3.5W).** Let $\langle U_n\rangle$ be the output of the algorithm for rules $\mathcal R_1,\ldots,\mathcal R_m$. If the subsequence selected by $\mathcal R_i$ has $M$ terms below $n$ (counted among the first $n$ terms of $U$), then for every dyadic interval $I$ of width $2^{-r}$ the number of its terms in $I$ differs from $M/2^r$ by less than $2^{m-1}$. Hence if the subsequence is infinite it is equidistributed.

Node: Theorem 3.5W · Lean: not yet stated

*Explanation.* The infinite form in the book handles countably many rules by making the cell structure deeper as $n$ grows and letting each cell of depth $r$ take a fixed quota of terms before the next rule is consulted. That form is quoted here without proof. The finite form covers any finite list of rules one cares to name.

*Example.* In the run above, $m=2$ and the bound is $2^{m-1}=2$. Over all prefixes of the $4000$ terms and all dyadic intervals with $r\le4$, the largest deviation is $\frac{15}8$ for each of the two selected subsequences; at the end of the run it is $1$ (checked). A second run uses three rules (all terms, even $n$, and $U_{n-1}<\frac12$) for $6000$ terms, with the bound $2^{3-1}=4$. With $r\le3$ the largest deviations over all prefixes are $\frac{27}8$, $\frac74$ and $\frac74$ for the three selected subsequences, and the deviations at the end of the run are $2$, $1$ and $1$ (checked).

*Proof.* Each term is placed in the cell given by the earlier terms, and the terms of one cell, in order, are $V_0,V_1,\ldots$. The subsequence selected by $\mathcal R_i$ is the union of the cells with $a_i=1$, which are $2^{m-1}$ cells. Among the first $n$ terms, the terms of one cell are its first $t$ values $V_0,\ldots,V_{t-1}$ for some $t$, and the proof of Proposition C3.3.5.13 shows that their count in $I$ differs from $t/2^r$ by less than $1$. Summing over the $2^{m-1}$ cells gives a deviation of less than $2^{m-1}$ from $M/2^r$. Dividing by $M\to\infty$ shows that the frequency of every dyadic interval is its width, and Theorem C3.3.5.5 gives equidistribution. $\blacksquare$

**Theorem C3.3.5.26 (almost all binary sequences are R6-random, TAOCP Theorem 3.5M).** Let the real number $x\in[0,1)$ correspond to the binary sequence of its expansion $(0.X_0X_1X_2\ldots)_2$. The set of $x$ whose sequence is not R6-random has Lebesgue measure zero.

Node: Theorem 3.5M · Lean: not yet stated

*Explanation.* This is the theorem that makes Definition R6 non-empty. It is quoted here with the idea only. Fix a computable subsequence rule and an index algorithm. For a uniformly random $x$ the selected bits behave like fair coin flips: the set of $x$ whose selected subsequence begins with a given word of $r$ bits has measure at most $2^{-r}$. A tail bound for the binomial distribution, summed over the lengths, then shows that the set of $x$ whose selected subsequence is infinite and not $1$-distributed has measure zero. There are countably many pairs of rule and index algorithm, since algorithms are finite texts, and a countable union of null sets is null.

*Example.* By the proposition on computable sequences the measure-one set contains no computable sequence. The computable sequences form a countable set, which is itself of measure zero.

### The exercises

The table of the $44$ exercises of Section 3.5 is at the end of the third file of this section.

### Lean

The project tamnd/taocp-lean has no file for Chapter 3 of Volume 2, so none of these results is stated in Lean yet. The finite form of Wald's construction is a good first target, since its bound $2^{m-1}$ is a statement about finite counts.

### Notes and history

The sequence of definitions follows the section, which presents R2 as a formal version of Franklin's idea of randomness. Von Mises (1919) proposed a definition in the spirit of R5 that was stated too strongly. Wald (1937) replaced it by a countable set of subsequence rules and gave the construction, Church (1940) made the rules effective, and Kolmogorov (1963) extended the definition to R6. Loveland (1966) showed that R5 does not imply R4. Kolmogorov (1963) and Martin-Löf (1966) gave the finite versions treated in the third file. The proofs of this file are the handbook's own; the infinite Wald construction and Theorem C3.3.5.26 are quoted. The result that R4 does not imply R5 is Exercise 3.5-37 and is not treated here.
