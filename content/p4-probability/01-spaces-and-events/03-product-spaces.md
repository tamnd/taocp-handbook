---
title: Product spaces and independent trials
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.2]
requires: [P2.1, P2.6, P2.7, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Product spaces and independent trials

### Statement

A random experiment often has stages that do not influence each other: two dice, $n$ tosses of a coin, $n$ keys drawn at random from a table. The natural sample space for such an experiment is a product, and the natural weight of an outcome is the product of the weights of its parts. Once these product weights are shown to add to $1$, the binomial law and the probability that a sample has no repeated element come out by counting.

**Definition P4.1.37 (product space).** Let $(\Omega_1, \Pr_1)$ and $(\Omega_2, \Pr_2)$ be probability spaces. Their product is the space $\Omega_1 \times \Omega_2$ with the weight $\Pr(\omega_1, \omega_2) = \Pr_1(\omega_1) \Pr_2(\omega_2)$.

**Example P4.1.38.** Let $\Omega_1$ be a coin with $\Pr_1(H) = \frac13$ and $\Pr_1(T) = \frac23$, and let $\Omega_2 = \{1, 2, 3\}$ be a fair die with three faces. The product has six outcomes. The outcome $(H, 2)$ has the weight $\frac13 \cdot \frac13 = \frac19$, and each outcome $(T, k)$ has the weight $\frac23 \cdot \frac13 = \frac29$. The three weights $\frac19$ and the three weights $\frac29$ add to $\frac39 + \frac69 = 1$; the theorem below says this is no accident.

**Example P4.1.39.** The product of two uniform spaces is uniform. The two fair dice of Section 1.1 give $36$ outcomes, each with the weight $\frac16 \cdot \frac16 = \frac{1}{36}$.

**Theorem P4.1.40 (the product is a probability space).** The product of two probability spaces is a probability space. For events $A \subseteq \Omega_1$ and $B \subseteq \Omega_2$, the rectangle $A \times B$ has $\Pr(A \times B) = \Pr_1(A) \Pr_2(B)$. In particular $\Pr(A \times \Omega_2) = \Pr_1(A)$ and $\Pr(\Omega_1 \times B) = \Pr_2(B)$.

Lean: for the finite average, `Finset.sum_product` and `Finset.sum_mul_sum` in Mathlib give the identity of the proof (proved in Mathlib); Mathlib's `PMF` has the product as `PMF.bind` and `PMF.map`, and the project does not use them here.

The proof rests on the distributive law: a sum of products over a rectangle is a product of two sums.

*Proof.* The weights are not negative, because they are products of non-negative numbers. For the rectangle, the distributive law of P2 Chapter 1 gives
$$\sum_{(\omega_1, \omega_2) \in A \times B} \Pr_1(\omega_1) \Pr_2(\omega_2) = \Bigl(\sum_{\omega_1 \in A} \Pr_1(\omega_1)\Bigr) \Bigl(\sum_{\omega_2 \in B} \Pr_2(\omega_2)\Bigr).$$
With $A = \Omega_1$ and $B = \Omega_2$ the right side is $1 \cdot 1 = 1$, so the weights add to $1$. With $B = \Omega_2$ the right side is $\Pr_1(A)$, and with $A = \Omega_1$ it is $\Pr_2(B)$. $\square$

**Example P4.1.41.** In the product of the coin and the three-faced die, the event "heads and the face $2$" is the rectangle $\{H\} \times \{2\}$, with probability $\frac13 \cdot \frac13 = \frac19$. The event "tails" is $\{T\} \times \Omega_2$, with probability $\frac23$, the same as in the coin alone, as the last statement of the theorem says.

**Example P4.1.42.** The theorem gives the probability of a rectangle at once, but not every event is a rectangle. The event "the sum of two fair dice is $7$" is a union of six disjoint rectangles $\{r\} \times \{7 - r\}$, each with probability $\frac1{36}$, so its probability is $\frac16$.

Applied $n - 1$ times, the theorem shows that a product of $n$ spaces is again a probability space, with the product of the $n$ weights. Repeating one experiment $n$ times is the case in which all the factors are equal, and it is the case that the rest of the volume uses.

**Definition P4.1.43 (independent trials).** Let $(\Omega, \Pr)$ be a probability space and $n \ge 1$. The space of $n$ independent trials is the product of $n$ copies of $\Omega$. Its outcomes are the sequences $(\omega_1, \dots, \omega_n)$, and the weight of a sequence is $\Pr(\omega_1) \cdots \Pr(\omega_n)$. The case with two outcomes, called success with probability $p$ and failure with probability $q = 1 - p$, is the space of tosses of Section 1.1.

**Example P4.1.44.** Take $\Omega = \{1, 2, 3\}$ with $\Pr(1) = \frac12$, $\Pr(2) = \frac13$ and $\Pr(3) = \frac16$, and $n = 2$. The sequence $(1, 3)$ has the weight $\frac1{12}$ and the sequence $(2, 2)$ has the weight $\frac19$. The nine weights add to $\bigl(\frac12 + \frac13 + \frac16\bigr)^2 = 1$.

**Example P4.1.45.** For $n = 3$ trials of a fair coin the eight sequences have the weight $\frac18$ each. The event "$H$ at the first trial and $T$ at the last" has two sequences, $HHT$ and $HTT$, so its probability is $\frac14$. This equals $\frac12 \cdot \frac12$, the probability of the first trial times the probability of the last, since the middle trial is free.

The first question to ask about independent trials with two outcomes is how many successes occur.

**Theorem P4.1.46 (the binomial law).** In the space of $n$ trials with success probability $p$ and $q = 1 - p$, the probability of exactly $k$ successes is
$$b(n, k; p) = \binom nk p^k q^{n-k}, \qquad 0 \le k \le n.$$
The numbers $b(n, 0; p), \dots, b(n, n; p)$ add to $1$.

Lean: the sum is `add_pow` in Mathlib, which is the binomial theorem for a commutative semiring, and the count of the sequences is `Finset.card_powersetCard` (proved in Mathlib).

The weight of a sequence depends only on how many successes it has, not on where they are, so the proof counts the places.

*Proof.* A sequence with exactly $k$ successes has the weight $p^k q^{n-k}$, whatever the places of the successes. The places form a $k$-subset of $\{1, \dots, n\}$, and there are $\binom nk$ of them. So the event has the probability $\binom nk p^k q^{n-k}$. The events for $k = 0, \dots, n$ are disjoint and cover the space, so the probabilities add to $1$. This is also the binomial theorem of P2 Chapter 6: $\sum_k \binom nk p^k q^{n-k} = (p + q)^n = 1$. $\square$

**Example P4.1.47.** For $n = 4$ and $p = \frac13$, the numbers $b(4, k; \frac13)$ for $k = 0, \dots, 4$ are
$$\frac{16}{81}, \quad \frac{32}{81}, \quad \frac{24}{81}, \quad \frac{8}{81}, \quad \frac{1}{81},$$
and they add to $\frac{81}{81} = 1$. For instance $b(4, 2; \frac13) = 6 \cdot \frac19 \cdot \frac49 = \frac{24}{81} = \frac{8}{27}$. The table can be read off the sequences: $1, 4, 6, 4, 1$ of them have $k = 0, \dots, 4$ successes, each of weight $2^{4-k}/81$.

**Example P4.1.48.** For $n = 6$ and $p = \frac12$, the probability of exactly three heads is $\binom63 / 2^6 = \frac{20}{64} = \frac5{16}$. It is the largest of the seven values, and yet less than $\frac13$: even the most likely number of heads is far from certain.

A second use of independent trials is to draw $n$ items from a set of $m$, as keys are hashed into slots.

**Definition P4.1.49 (samples).** Let $M$ be a set with $m$ elements. A sample with replacement of size $n$ is a sequence $(x_1, \dots, x_n)$ of elements of $M$, and the space of these samples is the space of $n$ independent trials with the uniform law on $M$. A sample without replacement of size $n$ is such a sequence with all $x_i$ distinct. The uniform space on the sequences without repeats is the space of the samples without replacement.

**Example P4.1.50.** For $M = \{1, \dots, 5\}$ and $n = 3$ there are $5^3 = 125$ samples with replacement and $5 \cdot 4 \cdot 3 = 60$ samples without replacement. The sample $(2, 5, 2)$ is of the first kind only.

**Example P4.1.51.** A hash function sends each of $n$ keys independently to one of $m$ slots, each slot with probability $\frac1m$. The sequence of the $n$ slots is a sample with replacement from the slots, in the uniform space of $m^n$ sequences. The event "all keys go to different slots" is the set of samples without replacement.

**Theorem P4.1.52 (the probability of no repeat).** In the uniform space of the $m^n$ samples with replacement of size $n$ from an $m$-element set, the probability that no element occurs twice is
$$P_{m,n} = \frac{m (m-1) \cdots (m-n+1)}{m^n} = \prod_{i=0}^{n-1} \Bigl(1 - \frac im\Bigr).$$
This is $0$ for $n > m$.

Lean: the numerator is `Nat.descFactorial m n` in Mathlib, and `Fintype.card_embedding_eq` counts the injective maps (proved in Mathlib).

The count is by choices made one position at a time, each choice limited by those already made.

*Proof.* A sample with no repeat has $m$ choices for $x_1$, then $m - 1$ choices for $x_2$ since $x_2 \ne x_1$, and so on, with $m - i$ choices for $x_{i+1}$. By the product rule the count is $m (m-1) \cdots (m - n + 1)$. If $n > m$ the factor $m - m = 0$ occurs. Divide by $m^n$ by the counting rule. $\square$

**Example P4.1.53.** For $m = 10$ and $n = 4$ the probability of no repeat is $\frac{10 \cdot 9 \cdot 8 \cdot 7}{10^4} = \frac{5040}{10000} = \frac{63}{125}$, so the probability of a repeat is $\frac{62}{125} = 0.496$.

**Example P4.1.54 (the birthday problem).** For $m = 365$ the probability of a repeat among $n$ birthdays is $0.4757$ for $n = 22$ and $0.5073$ for $n = 23$, from the product of Theorem P4.1.52. So $23$ is the least $n$ for which a repeat is more likely than not.

The product is hard to read as a function of $n$ and $m$, but two simple bounds show how large $n$ must be, relative to $m$, before a repeat is likely.

**Theorem P4.1.55 (a bound for the birthday problem).** For $n \ge 1$, the probability of no repeat satisfies
$$1 - \frac{n(n-1)}{2m} \le P_{m,n} \le \exp\Bigl(-\frac{n(n-1)}{2m}\Bigr).$$
In particular, if $n(n-1) \ge 2m \ln 2$, then the probability of a repeat is at least $\frac12$.

Lean: not yet stated in the project. Mathlib has `Real.add_one_le_exp`, which is the inequality $1 + x \le e^x$ of the proof.

The left bound is the union bound of Section 1.2; the right bound replaces each factor $1 - \frac im$ of the product by the number $e^{-i/m}$, which is at least as large, so the product becomes one exponential.

*Proof.* For the left bound, let $A_{ij}$, for $i < j$, be the event $x_i = x_j$, so $\Pr(A_{ij}) = \frac1m$ by the product rule: after $x_i$ is fixed, $x_j$ has one value out of $m$. A repeat is the union of the $\binom n2$ events, so the probability of a repeat is at most $\binom n2 \frac1m = \frac{n(n-1)}{2m}$.

The right bound needs one inequality, $1 - x \le e^{-x}$ for all real $x$, which says that the tangent line at $0$ lies below the curve. To prove it, let $g(x) = e^{-x} - 1 + x$. Then $g(0) = 0$ and $g'(x) = 1 - e^{-x}$, which is at least $0$ for $x \ge 0$ and at most $0$ for $x \le 0$. So $g$ has its minimum $0$ at $x = 0$.

Now apply the inequality to each factor of the product, with $x = \frac im$, which lies in $[0, 1]$ for $i < m$, so each factor is not negative: $P_{m,n} \le \prod_{i=0}^{n-1} e^{-i/m} = \exp\bigl(-\frac{1}{m}\sum_{i=0}^{n-1} i\bigr) = \exp\bigl(-\frac{n(n-1)}{2m}\bigr)$. For $n > m$ the product is $0$ and the claim is clear. If $n(n-1) \ge 2m \ln 2$, the exponent is at most $-\ln 2$, so $P_{m,n} \le \frac12$. $\square$

**Example P4.1.56.** For $m = 365$ and $n = 23$ the upper bound is $\exp(-\frac{506}{730}) \approx 0.499998$, and the exact value is $P_{365,23} \approx 0.4927$, less than $0.008$ below it. The product $23 \cdot 22 = 506$ is just above $2 \cdot 365 \ln 2 \approx 505.997$, so the bound is below $\frac12$ and the theorem alone shows that $23$ people make a repeat more likely than not; that $22$ do not still needs the exact value of Example P4.1.54.

**Example P4.1.57.** For $m = 100$ the exact probability of a repeat is $0.4968$ for $n = 12$ and $0.5572$ for $n = 13$. The theorem needs $n(n-1) \ge 200 \ln 2 \approx 138.6$, which holds for $13 \cdot 12 = 156$ and not for $12 \cdot 11 = 132$. So the theorem proves that $13$ keys suffice, and the exact values show that $12$ do not; here the sufficient condition of the bound happens to give the exact threshold.

### Proof

Every proof of this section uses one idea: a weight that is a product splits a sum into a product of sums. The same idea gives independence in Chapter 2. Counting a set of sequences by the choices at each position, as in the theorem on samples without replacement, is the product rule of P2 Chapter 6.

### Examples

**Example P4.1.58 (the product of three spaces).** A byte is eight independent fair bits. The probability that the first bit is $1$ and the last two bits are $0$ is $\frac12 \cdot \frac14 = \frac18$ by the rectangle rule, since the middle five bits are free.

**Example P4.1.59 (a weighted count).** Independence does not need equal weights. Let each of $5$ independent bits be $1$ with probability $\frac13$. The probability that at least one bit is $1$ is $1 - \bigl(\frac23\bigr)^5 = \frac{211}{243}$. The binomial law gives the same, as the sum of $b(5, k; \frac13)$ over $k \ge 1$.

**Example P4.1.60 (the even number of successes).** The sum of $b(n, k; p)$ over even $k$ is $\frac12 \bigl(1 + (q - p)^n\bigr)$. The reason is that $(q + p)^n + (q - p)^n$ expands to twice the sum of the terms with even $k$ in $\binom nk p^k q^{n-k}$, in which the sign of $p^k$ is changed. For $n = 4$ and $p = \frac13$ the value is $\frac12 \bigl(1 + \frac{1}{81}\bigr) = \frac{41}{81}$, and the table above gives $\frac{16 + 24 + 1}{81} = \frac{41}{81}$.

### Exercises

Exercises 1 and 2 apply the binomial law to a fair coin, and Exercises 3 and 4 prove facts about $b(n,k;p)$ itself. Exercises 5 and 8 work with the collision probability and test the proof of Theorem P4.1.55; Exercises 6 and 7 are about samples and rectangles.

1. [10] A fair coin is tossed three times. Find the probability of the sequence $HHT$.
2. [M15] A fair coin is tossed five times. Find the probability of exactly two heads.
3. [M20] Prove that the probability of an even number of successes in $n$ trials is $\frac12 (1 + (q - p)^n)$, and use it to find the probability of an even number of heads in $7$ tosses of a coin with $p = \frac14$.
4. [M20] Prove that the probability that $2n$ tosses of a fair coin give exactly $n$ heads is $\binom{2n}{n} / 4^n$, and that this probability does not increase with $n$. Find its value for $n = 3$.
5. [M20] Find the least $n$ such that $n$ keys sent to $m = 100$ slots have a collision with probability above $\frac12$, and compare it with the threshold of the bound of this section.
6. [M22] Three elements are drawn in order without replacement from $\{1, \dots, 6\}$, with all $120$ ordered samples equally likely. Find the probability that $x_1 < x_2 < x_3$.
7. [M22] Show that a uniform space on $\Omega_1 \times \Omega_2$ is the product of the two uniform spaces. Then show that the event "$r + b = 7$" in the product of two dice is a union of disjoint rectangles but not a rectangle.
8. [M22] For $m = 365$ and $n = 23$, compute the lower bound $1 - \frac{n(n-1)}{2m}$, the exact value of $P_{m,n}$ and the upper bound $\exp(-\frac{n(n-1)}{2m})$ of the theorem, and say which bound is the better one.

### Lean

Mathlib has the pieces that the proofs use: the binomial theorem $(x + y)^n = \sum_{k} x^k y^{n-k} \binom nk$ for a commutative semiring, the number of $k$-subsets of a finite set, the sum over a product of two finite sets, the distributive law for two sums, and the inequality $1 + x \le e^x$. The project has no declaration for the binomial law or for the birthday bound. A statement in the finite form would take sequences of booleans with the weight $p^{h} q^{n-h}$, where $h$ is the number of true values, and would prove that the sequences with exactly $k$ true values have total weight $\binom nk p^k q^{n-k}$.

### Notes and history

The binomial law is due to Jacob Bernoulli, who proved it in his Ars Conjectandi (1713) in the study of repeated trials. The birthday problem is a standard example, and the method of the bound, a product of factors $1 - x$ turned into an exponential, is used throughout the analysis of hashing in TAOCP Section 6.4. TAOCP Section 3.3.2 uses the birthday problem in one of the empirical tests of a random sequence. `GKP94` Chapter 8 and `MiUp17` Chapter 5 give the same results in the language of balls and bins.
