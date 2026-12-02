---
title: Conditional probability
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.2]
requires: [P2.1, P2.6, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Conditional probability

### Statement

A probability measures what is known about an outcome before it is seen. When part of the truth is revealed, the weights must change: the outcomes that disagree with the new fact drop out, and the remaining weights are scaled so that they add to $1$ again. That rule is the definition below. The result is again a probability space, so nothing of Chapter 1 has to be proved a second time, and three rules follow that every later chapter uses: the multiplication rule, the law of total probability and the rule of Bayes.

**Definition P4.2.1 (conditional probability).** Let $(\Omega, \Pr)$ be a finite probability space and let $B$ be an event with $\Pr(B) > 0$. For an event $A$, the probability of $A$ given $B$ is
$$\Pr(A \mid B) = \frac{\Pr(A \cap B)}{\Pr(B)}.$$

**Example P4.2.2.** Throw two dice and let $B$ be "the sum is $7$". Six outcomes have the sum $7$, so $\Pr(B) = \frac{6}{36}$. Let $A$ be "the red die shows $6$". Only $(6, 1)$ is in $A \cap B$, so $\Pr(A \mid B) = \frac{1/36}{6/36} = \frac16$. Let $A'$ be "both dice show $6$". Then $A' \cap B$ is empty, and $\Pr(A' \mid B) = 0$.

**Example P4.2.3.** Let $\sigma$ be a uniform permutation of $\{1, 2, 3\}$ and let $B$ be "$\sigma_1 > \sigma_2$". The permutations in $B$ are $213$, $312$ and $321$, so $\Pr(B) = \frac12$. Of these, $312$ and $321$ have $\sigma_1 = 3$. So $\Pr(\sigma_1 = 3 \mid B) = \frac{2/6}{3/6} = \frac23$, while $\Pr(\sigma_1 = 3) = \frac13$. So the information that $\sigma_1>\sigma_2$ raises the probability of $\sigma_1=3$.

When the space is uniform, the definition reduces to $\Pr(A \mid B) = |A \cap B| / |B|$: the conditional probability counts inside $B$ only. The next theorem says that this counting is itself a probability space.

**Theorem P4.2.4 (the conditional space).** Let $\Pr(B) > 0$. The numbers $\Pr_B(\omega) = \Pr(\{\omega\} \mid B)$ are the weights of a probability space on $B$. For every event $A$, the sum of $\Pr_B(\omega)$ over $\omega \in A \cap B$ is $\Pr(A \mid B)$. So all rules of Chapter 1 hold for $\Pr(\cdot \mid B)$.

Dividing every weight in $B$ by the same number $\Pr(B)$ changes no ratio between weights, and makes the total $1$.

*Proof.* For $\omega \in B$ the weight is $\Pr_B(\omega) = \Pr(\omega) / \Pr(B)$, which is not negative. The sum over $\omega \in B$ is $\Pr(B) / \Pr(B) = 1$. For an event $A$, the sum of $\Pr(\omega) / \Pr(B)$ over $\omega \in A \cap B$ is $\Pr(A \cap B) / \Pr(B)$. A function that is defined by weights on a finite set obeys the rules of probability, so, for example, $\Pr(\overline{A} \mid B) = 1 - \Pr(A \mid B)$, and $\Pr(A \cup C \mid B) = \Pr(A \mid B) + \Pr(C \mid B) - \Pr(A \cap C \mid B)$. $\square$

Lean: Mathlib defines the conditional measure `ProbabilityTheory.cond` with notation `μ[t | s]`, and proves its value in `ProbabilityTheory.cond_apply` (proved in Mathlib).

**Example P4.2.5.** In the space of Example P4.2.3 the conditional weights are $\frac13$ on each of $213$, $312$ and $321$. Among the three permutations only $321$ has $\sigma_3 = 1$, so $\Pr(\sigma_3 = 1 \mid B) = \frac13$.

**Example P4.2.6.** Throw two dice and let $B$ be "the red die is even". The conditional space has $18$ outcomes with weight $\frac1{18}$ each. The probability that the sum is $8$ is $\frac{3}{18} = \frac16$, from $(2, 6)$, $(4, 4)$ and $(6, 2)$. The unconditional probability of sum $8$ is $\frac{5}{36}$.

The definition is mostly used the other way round: a joint event is built one step at a time, each step with its own conditional probability.

**Theorem P4.2.7 (the multiplication rule).** For events $A_1, \dots, A_n$ with $\Pr(A_1 \cap \cdots \cap A_{n-1}) > 0$,
$$\Pr(A_1 \cap \cdots \cap A_n) = \Pr(A_1) \Pr(A_2 \mid A_1) \Pr(A_3 \mid A_1 \cap A_2) \cdots \Pr(A_n \mid A_1 \cap \cdots \cap A_{n-1}).$$

The proof telescopes, because each conditional probability is a ratio of two consecutive intersections.

*Proof.* Write $E_k = A_1 \cap \cdots \cap A_k$. Then $\Pr(A_{k+1} \mid E_k) = \Pr(E_{k+1}) / \Pr(E_k)$ by the definition. The product of these ratios for $k = 1, \dots, n - 1$ telescopes to $\Pr(E_n) / \Pr(E_1)$, and $\Pr(E_1) = \Pr(A_1)$. All the $\Pr(E_k)$ are positive, because $E_k \supseteq E_{n-1}$. $\square$

**Example P4.2.8.** An urn holds $5$ red and $3$ black balls. Three balls are drawn one after the other without replacement. The probability that all three are red is $\frac58 \cdot \frac47 \cdot \frac36 = \frac{60}{336} = \frac{5}{28}$. After each red draw one red ball is gone, and one ball in all, so the next factor has the numerator and the denominator reduced by $1$. A count of subsets gives the same value: of the $\binom83 = 56$ subsets of three balls, $\binom53 = 10$ have only red balls, and $\frac{10}{56} = \frac5{28}$.

**Example P4.2.9.** A deck of $52$ cards is shuffled. The probability that the first three cards are not aces is $\frac{48}{52} \cdot \frac{47}{51} \cdot \frac{46}{50} = \frac{4324}{5525} \approx 0.783$.

When the first step is not known, one adds over its possible values; then one turns the question around and asks which first step was likely, given the outcome.

**Theorem P4.2.10 (total probability and Bayes).** Let $B_1, \dots, B_m$ be disjoint events with union $\Omega$ and $\Pr(B_i) > 0$. For every event $A$,
$$\Pr(A) = \sum_{i=1}^{m} \Pr(B_i) \Pr(A \mid B_i).$$
If $\Pr(A) > 0$, then for each $i$
$$\Pr(B_i \mid A) = \frac{\Pr(B_i) \Pr(A \mid B_i)}{\sum_{j} \Pr(B_j) \Pr(A \mid B_j)}.$$

The proof cuts $A$ into the pieces $A \cap B_i$.

*Proof.* The events $A \cap B_i$ are disjoint and their union is $A$, so $\Pr(A) = \sum_i \Pr(A \cap B_i)$. By the definition, $\Pr(A \cap B_i) = \Pr(B_i) \Pr(A \mid B_i)$. This is the first formula. For the second, $\Pr(B_i \mid A) = \Pr(A \cap B_i) / \Pr(A)$, and the numerator is $\Pr(B_i) \Pr(A \mid B_i)$ while the first formula gives the denominator. $\square$

Lean: the exchange of the two conditions is `ProbabilityTheory.cond_eq_inv_mul_cond_mul` in Mathlib, which says $\Pr(t \mid s) = \Pr(s)^{-1} \Pr(t) \Pr(s \mid t)$ (proved in Mathlib).

**Example P4.2.11.** Three machines make parts. Machine $1$ makes $50\%$ of the parts and $2\%$ of them are bad. Machine $2$ makes $30\%$ and $3\%$ are bad. Machine $3$ makes $20\%$ and $5\%$ are bad. A part is bad with probability $\frac12 \cdot \frac{2}{100} + \frac3{10} \cdot \frac{3}{100} + \frac15 \cdot \frac{5}{100} = \frac{29}{1000}$. Given that a part is bad, it came from machine $3$ with probability $\frac{1/100}{29/1000} = \frac{10}{29}$, although machine $3$ makes only a fifth of the parts, because its parts are bad so much more often.

**Example P4.2.12.** A test for a fault has the true positive rate $\frac9{10}$ and the false positive rate $\frac1{20}$. If $\frac1{100}$ of the items have the fault, a positive test means a fault with probability $\frac{0.01 \cdot 0.9}{0.01 \cdot 0.9 + 0.99 \cdot 0.05} = \frac{2}{13}$. If $\frac1{10}$ of the items have the fault, the same test gives $\frac23$. So a positive result is more likely wrong than right when the fault is rare, and the rate of the fault in the population matters as much as the quality of the test.

### Proof

Everything in this section comes from one product, $\Pr(A \cap B) = \Pr(B) \Pr(A \mid B)$, which is the definition with the denominator cleared. The multiplication rule applies the product again and again, the law of total probability adds it over a partition, and the rule of Bayes divides one use of it by the other. When a problem has several steps, draw a tree: each edge carries the conditional probability of the step, the probability of a leaf is the product along its path, and the probability of an event is the sum of its leaves.

### Examples

**Example P4.2.13 (a tree).** Pick one of two coins at random. Coin $F$ is fair and coin $D$ has two heads. Toss the chosen coin once. The leaves are: $F$ then head, with probability $\frac12 \cdot \frac12 = \frac14$; $F$ then tail, $\frac14$; $D$ then head, $\frac12$. So a head has probability $\frac34$. Given a head, the coin is $D$ with probability $\frac{1/2}{3/4} = \frac23$.

**Example P4.2.14 (the information in the order).** In a family with two children, take the four equally likely cases $BB$, $BG$, $GB$, $GG$ for the ages in order. Given "at least one child is a boy", the cases $BB$, $BG$, $GB$ remain, and $\Pr(BB) = \frac13$. Given "the older child is a boy", the cases $BB$ and $BG$ remain, and $\Pr(BB) = \frac12$. The second condition removes the case $GB$, which the first keeps, so the two give different answers.

### Exercises

Exercises 1 to 3 compute by listing and fix the definition, and Exercises 5 and 6 apply the multiplication rule and the rule of Bayes. Exercise 4 extends Theorem P4.2.4, and Exercise 8 repeats Example P4.2.13 after $k$ tosses.

1. [M10] Throw two dice. Find the probability that the sum is $8$ given that the red die is even, and check it by a list.
2. [M15] Let $\sigma$ be a uniform permutation of $\{1, 2, 3\}$. Find $\Pr(\sigma_2 < \sigma_3 \mid \sigma_1 < \sigma_2)$.
3. [M20] Show that the conditional probabilities of Example P4.2.14 are $\frac13$ and $\frac12$ by listing the cases, and explain in one sentence why they differ.
4. [M20] Prove from the definition that $\Pr(A \cup C \mid B) = \Pr(A \mid B) + \Pr(C \mid B) - \Pr(A \cap C \mid B)$, and that $\Pr(A \mid B) \le \Pr(A' \mid B)$ whenever $A \subseteq A'$.
5. [M22] Four cards are drawn from a deck of $52$. Use the multiplication rule to find the probability that they have four different suits, and check the value with a count of subsets.
6. [M20] A test has the true positive rate $\frac{19}{20}$ and the false positive rate $\frac1{10}$. One item in $50$ has the fault. Find the probability of the fault given a positive test.
7. [M25] Let $\Pr(A) > 0$ and $\Pr(B) > 0$. Prove that $\Pr(A \mid B) > \Pr(A)$ holds if and only if $\Pr(B \mid A) > \Pr(B)$.
8. [M25] One of two coins is chosen at random. Coin $F$ is fair and coin $D$ has two heads. The chosen coin is tossed $k$ times and all tosses are heads. Prove that the probability of coin $F$ is $\frac{1}{1 + 2^k}$, and evaluate it for $k = 3$.

### Lean

Mathlib defines the conditional measure `ProbabilityTheory.cond` and proves that for a measurable set $s$ the value $\mu[t \mid s]$ is $(\mu\, s)^{-1} \cdot \mu(s \cap t)$ (proved in Mathlib). That is Definition P4.2.1 for measures, and the exchange of the two conditions, which is the rule of Bayes for two events, is also in Mathlib. What is left out is the finite form of this section: the rule of Bayes for a partition of a finite uniform space is not stated in Lean.

### Notes and history

The rule of Bayes is the work of Thomas Bayes, published in 1763 after his death, and Laplace gave it its general form. The multiplication rule is the oldest of the three, and it is the basis of the probability trees in the first books on games of chance. The faulty test shows why it matters in practice: a person who ignores the base rate of the fault overstates the evidence of a positive test. The order of this section follows `GKP94` Section 8.1 and `MiUp17` Section 1.2, with different examples.
