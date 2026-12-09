---
title: Urns and sampling
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.2]
requires: [P2.1, P2.6, P2.7, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Urns and sampling

### Statement

Many analyses draw a sample from a finite set without putting items back: the first cards of a shuffled deck, the keys that a program reads from a file, the numbers of a lottery. The standard model is the urn. Sequences of draws are easy to describe, but most questions ignore their order; counting subsets instead gives the hypergeometric law, and the rule of Bayes then decides between two urns from a sample.

An urn holds $n$ balls with distinct labels $1, \dots, n$. Of them, $r$ are red and $b = n - r$ are black. A sample of size $m \le n$ is drawn without replacement. Write $n^{\underline m} = n (n - 1) \cdots (n - m + 1)$.

Drawing one ball after another gives sequences, so the space is a space of sequences.

**Definition P4.2.48 (ordered sample).** The ordered sample space is the set of sequences $(u_1, \dots, u_m)$ of distinct labels, with the uniform weights. It has $n^{\underline m}$ outcomes. An unordered sample is the set $\{u_1, \dots, u_m\}$.

**Example P4.2.49.** For $n = 4$ and $m = 2$ there are $4 \cdot 3 = 12$ ordered samples and $\binom42 = 6$ unordered samples. Each unordered sample, for example $\{1, 3\}$, comes from the two ordered samples $(1, 3)$ and $(3, 1)$.

**Example P4.2.50.** A deck of $52$ cards and $m = 5$ give $52^{\underline 5} = 311\,875\,200$ ordered hands and $\binom{52}{5} = 2\,598\,960$ unordered hands. The ratio is $5! = 120$.

Every unordered sample arises from the same number of ordered ones, so forgetting the order costs nothing.

**Theorem P4.2.51 (the unordered sample is uniform).** Each of the $\binom nm$ subsets of size $m$ is the unordered sample with probability $1 / \binom nm$.

*Proof.* A subset of size $m$ comes from exactly $m!$ ordered samples, which are its orderings. So its probability is $m! / n^{\underline m}$. The relation $n^{\underline m} = m! \binom nm$ gives $1 / \binom nm$. $\square$

The first ball is red with probability $\frac rn$. Is the second also, though the first draw has changed the urn? By symmetry it is.

**Theorem P4.2.52 (the position does not matter).** For each position $j$ with $1 \le j \le m$, the probability that the $j$-th ball is red is $\frac rn$.

*Proof.* The idea is to count the samples with a fixed ball at position $j$; the count depends on neither. Fix a ball $u$. The ordered samples with $u_j = u$ are the sequences of $m - 1$ distinct labels chosen from the other $n - 1$ balls, and there are $(n - 1)^{\underline{m-1}}$ of them. There are $r$ red balls, so the number of ordered samples with a red ball at $j$ is $r (n - 1)^{\underline{m-1}}$. Divide by $n^{\underline m} = n (n - 1)^{\underline{m-1}}$ to get $\frac rn$. $\square$

**Example P4.2.53.** An urn holds $5$ red and $3$ black balls. A list of the $8 \cdot 7 \cdot 6 = 336$ ordered samples of size $3$ shows that the first, second and third balls are red in $210$ of them each, which is $\frac{210}{336} = \frac58$. Yet the events "the first ball is red" and "the second ball is red" are not independent: the probability that the first two are red is $\frac58 \cdot \frac47 = \frac5{14}$, and not $\frac{25}{64}$.

**Example P4.2.54.** A shuffled deck has the ace of spades at each of the $52$ positions with probability $\frac1{52}$. The probability that the $20$-th card is an ace of some suit is $\frac{4}{52} = \frac1{13}$.

The number of red balls in a sample does not depend on order, so the uniform space of subsets answers it.

**Theorem P4.2.55 (the hypergeometric law).** Let $X$ be the number of red balls in an unordered sample of size $m$. Then for $0 \le k \le m$,
$$\Pr(X = k) = \frac{\binom rk \binom b{m-k}}{\binom nm}.$$
These numbers add to $1$ over $k$.

*Proof.* By Theorem P4.2.51 the sample is a uniform subset of size $m$. A subset with exactly $k$ red balls is a choice of $k$ of the $r$ red balls and of $m - k$ of the $b$ black balls, independent of each other, so there are $\binom rk \binom b{m-k}$ of them. The sets for different $k$ are disjoint and cover all subsets, so the sum is $1$. $\square$

That the probabilities add to $1$ is a counting identity.

**Corollary P4.2.56 (Vandermonde).** $\sum_k \binom rk \binom b{m-k} = \binom{r + b}{m}$.

*Proof.* Multiply the sum of the theorem by $\binom nm$. $\square$

P2 Chapter 7 proves this identity by generating functions; here it comes from counting subsets by their red members.

**Example P4.2.57.** For $r = 5$, $b = 3$, $m = 3$ the probabilities of $k = 0, 1, 2, 3$ red balls are $\frac1{56}$, $\frac{15}{56}$, $\frac{15}{28}$ and $\frac5{28}$. They add to $1$. The value for $k = 3$ agrees with Example P4.2.8.

**Example P4.2.58 (a lottery).** A lottery draws $6$ numbers out of $49$. A player holds $6$ numbers. The probability that exactly $3$ of them are drawn is $\binom63 \binom{43}{3} / \binom{49}{6} = \frac{20 \cdot 12341}{13\,983\,816} = \frac{8815}{499\,422} \approx 0.0177$, about once in $57$ tickets.

Counting subsets also answers questions about the labels.

**Theorem P4.2.59 (the largest label of a sample).** Draw an unordered sample of size $m$ from the labels $1, \dots, n$. For $m \le t \le n$, the probability that its largest label is $t$ equals $\binom{t-1}{m-1} / \binom nm$. Hence $\sum_{t=m}^{n} \binom{t-1}{m-1} = \binom nm$.

*Proof.* The subsets with largest element $t$ consist of $t$ and a subset of size $m - 1$ of $\{1, \dots, t - 1\}$, which gives $\binom{t-1}{m-1}$ subsets. Divide by $\binom nm$. The largest label takes one of the values $m, \dots, n$, so the probabilities add to $1$. $\square$

**Example P4.2.60.** For $n = 10$ and $m = 4$ the probabilities of the largest label $t = 4, \dots, 10$ are $\frac1{210}$, $\frac4{210}$, $\frac{10}{210}$, $\frac{20}{210}$, $\frac{35}{210}$, $\frac{56}{210}$ and $\frac{84}{210}$. They add to $\frac{210}{210}$. The most likely largest label is $10$, with probability $\frac25$, since $\binom{t-1}{3}$ grows with $t$.

A sample can also be evidence about the urn, which brings back the rule of Bayes.

**Example P4.2.61 (a sample from one of two urns).** Urn $U_1$ holds $5$ red and $3$ black balls. Urn $U_2$ holds $2$ red and $6$ black balls. An urn is chosen with equal probability and $3$ balls are drawn from it. The probability of exactly $2$ red balls is $\frac{\binom52 \binom31}{56} = \frac{30}{56} = \frac{15}{28}$ for $U_1$ and $\frac{\binom22 \binom61}{56} = \frac{6}{56} = \frac3{28}$ for $U_2$. By the rule of Bayes, the probability of $U_1$ given the sample is $\frac{15/28}{15/28 + 3/28} = \frac56$.

### Proof

The method is to count subsets, not sequences. The ordered outcomes have a common factor $m!$ that cancels, and the unordered space is uniform by Theorem P4.2.51, so every probability is a ratio of two counts of subsets. For a question about a single position, the symmetry of Theorem P4.2.52 is shorter than any sum. With replacement the draws are independent, and the number of red balls has the binomial law of Chapter 1, whose values differ from the hypergeometric ones, as Exercise 7 shows.

### Examples

**Example P4.2.62 (with and without replacement).** From the urn of $5$ red and $3$ black balls, three balls are drawn. With replacement the probability of three red balls is $\left(\frac58\right)^3 = \frac{125}{512} \approx 0.244$. Without replacement it is $\frac5{28} \approx 0.179$. Without replacement each red ball drawn makes the next red draw less likely.

**Example P4.2.63 (the hypergeometric law is exact for any order).** Symmetry covers pairs of positions as well. In the urn of $5$ red and $3$ black balls, the probability that the second and the third balls are both red is $\frac{5 \cdot 4}{8 \cdot 7} = \frac5{14}$, the same as for the first and the second. A list of the $336$ ordered samples gives $120$ with red balls at positions $2$ and $3$, and $\frac{120}{336} = \frac5{14}$.

### Exercises

Exercises 1 to 3 compute with the multiplication rule or the hypergeometric law, and Exercise 7 compares draws with and without replacement. Exercises 4 and 5 reprove results of the section by counting subsets, Exercise 6 extends Theorem P4.2.52 to pairs of positions, and Exercise 8 applies the rule of Bayes to two kinds of evidence.

1. [M10] An urn holds $4$ red and $6$ black balls. Two balls are drawn without replacement. Find the probability that both are red.
2. [M15] A deck is shuffled. Find the probability that the first two cards are both aces, and the probability that the $j$-th card is an ace for each $j$.
3. [M20] Find the probability that a hand of $5$ cards from a deck of $52$ has exactly two aces.
4. [M22] Use the hypergeometric law to prove Vandermonde's convolution, and evaluate $\sum_k \binom5k \binom7{4-k}$.
5. [M22] Prove the formula of Theorem P4.2.59 for the largest label, and use it for $n = 10$ and $m = 4$ to find the probability that the largest label is at most $8$.
6. [M25] For distinct positions $j \ne j'$ in an ordered sample, prove that the probability that both balls are red is $\frac{r (r - 1)}{n (n - 1)}$. Evaluate it for $r = 5$ and $n = 8$.
7. [M25] An urn holds $40$ red and $60$ black balls. Three balls are drawn. Find the probability of three red balls with and without replacement, and compare.
8. [M25] Urn $A$ holds $3$ red and $1$ black ball. Urn $B$ holds $1$ red and $3$ black balls. An urn is chosen with equal probability. Find the probability of urn $A$ given that two balls drawn without replacement are both red, and given that one ball drawn is red.

### Lean

Mathlib has the counts the proofs need: subsets of a given size, the falling factorial, and sequences of distinct elements as embeddings of $m$ positions into $n$ balls (all proved in Mathlib). The hypergeometric law itself is not stated in Lean. A statement would take the subsets of size $m$ with uniform weights and prove that those with $k$ red members have the weight of Theorem P4.2.55.

### Notes and history

The urn as a model of sampling goes back to Jacob Bernoulli and de Moivre. The hypergeometric law takes its name from the hypergeometric series, because the ratio of two consecutive probabilities is a rational function of $k$, as for the terms of that series. Vandermonde stated his convolution in 1772. TAOCP Section 3.3.2 uses the law to test whether a sample of numbers behaves like a random sample, and `MiUp17` Section 1.2 and `GKP94` Section 8.1 have related exercises.
