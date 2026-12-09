---
title: Inclusion and exclusion
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.2]
requires: [P2.1, P2.6, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Inclusion and exclusion

### Statement

Add the probabilities of two events and the outcomes in both are counted twice; Rule 5 of Theorem P4.1.9 subtracts them once. With three or more events the overlaps overlap, and the correction runs through all the intersections with alternating signs. That is the inclusion and exclusion formula. Cut short after one or two terms, it gives the union bound and the Bonferroni lower bound, which most analyses use; carried to the end, it gives the probability that a random permutation has no fixed point.

The formula runs over all the intersections, so they need a notation. Let $A_1, \dots, A_n$ be events of a probability space. For a set $J \subseteq \{1, \dots, n\}$, write $A_J = \bigcap_{j \in J} A_j$, with $A_\emptyset = \Omega$.

**Definition P4.1.21 (the sums $S_k$).** For $0 \le k \le n$, let $S_k = \sum_{|J| = k} \Pr(A_J)$, where the sum runs over the subsets $J$ of $\{1, \dots, n\}$ with $k$ elements. So $S_0 = 1$, the sum $S_1 = \sum_i \Pr(A_i)$, and $S_2 = \sum_{i < j} \Pr(A_i \cap A_j)$.

**Example P4.1.22.** Let a permutation $\sigma$ of $\{1, 2, 3, 4\}$ be uniform, and let $A_i$ be the event $\sigma_i = i$, so that $A_i$ means that $i$ is a fixed point. Each $A_i$ holds for $3! = 6$ of the $24$ permutations, so $\Pr(A_i) = \frac14$ and $S_1 = 4 \cdot \frac14 = 1$. For two positions, $A_i \cap A_j$ holds for $2! = 2$ permutations, so $S_2 = \binom42 \cdot \frac{2}{24} = \frac12$. For three positions only one permutation is left, so $S_3 = 4 \cdot \frac{1}{24} = \frac16$. The four positions give $S_4 = \frac{1}{24}$. So $S_k = \frac1{k!}$ for $k = 1, \dots, 4$, a pattern that Theorem P4.1.30 explains.

**Example P4.1.23.** Events of different kinds have intersections of different sizes. Throw two dice. Let $A$ be "the red die shows $6$", $B$ be "the blue die shows $6$" and $C$ be "the sum is at least $10$". Then $\Pr(A) = \Pr(B) = \Pr(C) = \frac{6}{36}$, so $S_1 = \frac{18}{36}$. The pairs give $\Pr(A \cap B) = \frac{1}{36}$, $\Pr(A \cap C) = \frac{3}{36}$ and $\Pr(B \cap C) = \frac{3}{36}$, so $S_2 = \frac{7}{36}$. The triple $A \cap B \cap C = \{(6,6)\}$ gives $S_3 = \frac{1}{36}$.

**Theorem P4.1.24 (inclusion and exclusion).** For events $A_1, \dots, A_n$,
$$\Pr(A_1 \cup \cdots \cup A_n) = S_1 - S_2 + S_3 - \cdots + (-1)^{n+1} S_n = \sum_{k=1}^{n} (-1)^{k+1} S_k.$$

Lean: Mathlib has the counting form for finite sets as `Finset.inclusion_exclusion_card_biUnion` (proved in Mathlib).

The proof works one outcome at a time: the indicator of "in no $A_i$" is the product $\prod_i (1 - [\omega \in A_i])$, and expanding this product produces the intersections with their alternating signs. So there are two steps, an identity for numbers and its use on indicators.

*Proof.* The first step is a product formula for numbers $x_1, \dots, x_n$:
$$\prod_{i=1}^{n} (1 - x_i) = \sum_{J \subseteq \{1, \dots, n\}} (-1)^{|J|} \prod_{j \in J} x_j.$$
For $n = 0$ both sides are $1$. For the step from $n$ to $n + 1$, multiply the formula for $n$ by $1 - x_{n+1}$. The terms of the sum over $J$ that are multiplied by $1$ are the terms of the subsets of $\{1, \dots, n+1\}$ that do not contain $n + 1$. The terms multiplied by $-x_{n+1}$ have the sign $(-1)^{|J|+1}$ and the product over $J \cup \{n+1\}$, so they are the terms of the subsets that contain $n + 1$. Every subset of $\{1, \dots, n+1\}$ occurs once, so the formula holds for $n + 1$.

The second step puts $x_i = [\omega \in A_i]$ for an outcome $\omega$. The product $\prod_{j \in J} [\omega \in A_j]$ is $[\omega \in A_J]$, by the rule that a product of brackets is the bracket of "and". The left side $\prod_i (1 - [\omega \in A_i])$ is $1$ when $\omega$ is in no $A_i$ and $0$ otherwise, so it is $1 - [\omega \in A_1 \cup \cdots \cup A_n]$. The term for $J = \emptyset$ on the right is $1$. So
$$[\omega \in A_1 \cup \cdots \cup A_n] = \sum_{J \ne \emptyset} (-1)^{|J|+1} [\omega \in A_J].$$
Multiply by $\Pr(\omega)$ and sum over $\omega$. The sum of $\Pr(\omega) [\omega \in B]$ over $\omega$ is $\Pr(B)$ for each event $B$. The sum on the right splits over $J$ by the law for a sum of two families, and the terms with $|J| = k$ add to $S_k$. $\square$

**Example P4.1.25.** For the three events of the dice, $\Pr(A \cup B \cup C) = \frac{18}{36} - \frac{7}{36} + \frac{1}{36} = \frac{12}{36} = \frac13$. Directly, the $36$ outcomes contain $12$ with a $6$ on one die or a sum of at least $10$, the $11$ outcomes with a $6$ on some die and the outcome $(5,5)$.

**Example P4.1.26.** In the uniform space of the permutations of $\{1, 2, 3, 4\}$, the probability that at least one fixed point exists is $S_1 - S_2 + S_3 - S_4 = 1 - \frac12 + \frac16 - \frac{1}{24} = \frac{15}{24} = \frac58$. So $24 - 15 = 9$ of the $24$ permutations have no fixed point.

The full formula has $2^n - 1$ intersections, which is too many for most uses, and a bound from its first terms is often enough. The two cheapest are the largest term and the first correction.

**Theorem P4.1.27 (the union bound and the Bonferroni inequalities).** For events $A_1, \dots, A_n$,
$$S_1 - S_2 \le \Pr(A_1 \cup \cdots \cup A_n) \le S_1.$$

Lean: the upper bound is `MeasureTheory.measure_biUnion_finset_le` in Mathlib for a measure, and `MeasureTheory.measure_union_le` for two sets (proved in Mathlib).

Again one outcome at a time reduces everything to an inequality between three numbers.

*Proof.* Fix an outcome $\omega$ and let $m$ be the number of indices $i$ with $\omega \in A_i$. The outcome adds $[m \ge 1]$ to $\Pr(A_1 \cup \cdots \cup A_n)$, adds $m$ to $S_1$ and adds $\binom m2$ to $S_2$, each with the weight $\Pr(\omega)$. So it is enough to show $m - \binom m2 \le [m \ge 1] \le m$ for each integer $m \ge 0$. For $m = 0$ all three terms are $0$. For $m \ge 1$ the right inequality is $1 \le m$. For the left inequality, $1 - m + \binom m2 = \frac{m^2 - 3m + 2}{2} = \frac{(m-1)(m-2)}{2}$, and this is not negative for an integer $m$, since $m - 1$ and $m - 2$ are two consecutive integers and have the same sign or one of them is $0$. Multiply by $\Pr(\omega)$ and add over all $\omega$. $\square$

**Example P4.1.28.** For the fixed points of a permutation of four elements, $S_1 = 1$ and $S_1 - S_2 = \frac12$. The probability of at least one fixed point is $\frac58$, and $\frac12 \le \frac58 \le 1$. The union bound is weak here, because the events overlap a great deal.

**Example P4.1.29.** The union bound is sharp when there is no overlap. A hash table has $20$ slots and a random key lands in each slot with probability $\frac{1}{20}$. The union bound says that the probability that a key lands in one of the $3$ marked slots is at most $3 \cdot \frac{1}{20} = \frac{3}{20}$. The slots are disjoint events, so this is the exact value; by the proof of the theorem, the union bound is attained exactly when no outcome of positive weight lies in two of the events.

The formula now settles a classical question: when $n$ letters are put at random into $n$ addressed envelopes, how likely is it that no letter reaches its own envelope?

**Theorem P4.1.30 (the probability of no fixed point).** In $\mathfrak{S}_n$, the probability that $\sigma$ has no fixed point is
$$p_n = \sum_{k=0}^{n} \frac{(-1)^k}{k!}.$$

Lean: not yet stated in the project. Mathlib counts the derangements with `card_derangements_eq_numDerangements`.

The events "$i$ is fixed" are symmetric: every intersection of $k$ of them has the same probability, so $S_k$ is one count times a binomial coefficient, and the formula does the rest.

*Proof.* Let $A_i$ be the event $\sigma_i = i$. The event "no fixed point" is the complement of $A_1 \cup \cdots \cup A_n$. For a set $J$ of $k$ positions, the permutations with $\sigma_j = j$ for all $j \in J$ are the permutations of the other $n - k$ numbers, so there are $(n-k)!$ of them, and $\Pr(A_J) = \frac{(n-k)!}{n!}$. There are $\binom nk$ sets $J$, so $S_k = \binom nk \frac{(n-k)!}{n!} = \frac{1}{k!}$. By the theorem on inclusion and exclusion and the complement rule, $p_n = 1 - \sum_{k=1}^{n} (-1)^{k+1} \frac{1}{k!} = \sum_{k=0}^{n} \frac{(-1)^k}{k!}$. $\square$

**Example P4.1.31.** The values for $n = 1, \dots, 7$ are $0$, $\frac12$, $\frac13$, $\frac38$, $\frac{11}{30}$, $\frac{53}{144}$ and $\frac{103}{280}$. For $n = 4$ the number of permutations without a fixed point is $24 \cdot \frac38 = 9$, and for $n = 5$ it is $120 \cdot \frac{11}{30} = 44$. For every $n \le 7$, exactly $0, 1, 2, 9, 44, 265, 1854$ of the $n!$ permutations have no fixed point, and each count divided by $n!$ is the value above.

**Example P4.1.32.** The terms $\frac{1}{k!}$ decrease and the signs alternate, so the sum $p_n$ differs from the infinite sum $\sum_{k \ge 0} \frac{(-1)^k}{k!} = e^{-1}$ by less than the first omitted term $\frac{1}{(n+1)!}$. For $n = 5$ the bound is $\frac1{720} \approx 0.00139$, and the actual difference is $|\frac{11}{30} - e^{-1}| \approx 0.00121$. A permutation of $7$ keys has no fixed point with probability $0.36786$, and $e^{-1} = 0.36788$ to five places; for any $n$ of practical size, about $37$ percent of the permutations have no fixed point.

The same method counts words: how many use every letter of the alphabet? Here the events are about missing letters, and the intersections are easy because deleting letters leaves a smaller alphabet.

**Corollary P4.1.33 (words that use every letter).** The number of words of length $m$ over an alphabet of $r$ letters in which every letter occurs is $\sum_{k=0}^{r} (-1)^k \binom rk (r - k)^m$.

*Proof.* Count the complement with inclusion and exclusion. In the uniform space of the $r^m$ words, let $A_i$ be "letter $i$ does not occur". For a set $J$ of $k$ letters, the words that avoid all letters of $J$ are the $(r - k)^m$ words over the other letters, so $S_k = \binom rk \frac{(r-k)^m}{r^m}$. The words with every letter form the complement of the union of the $A_i$, so by the theorem and rule 3 their probability is $1 - \sum_{k=1}^{r} (-1)^{k+1} S_k = \sum_{k=0}^{r} (-1)^k S_k$, since $S_0 = 1$. Multiply by $r^m$. $\square$

**Example P4.1.34.** For $r = 3$ and $m = 4$ the count is $81 - 3 \cdot 16 + 3 \cdot 1 - 0 = 36$, so $\frac{36}{81} = \frac49$ of the words use all three letters. Listing the $81$ words gives $36$. For $r = 6$ and $m = 8$ (eight throws of one die, all six faces seen) the count is $191520$ out of $6^8 = 1679616$, which is $\frac{665}{5832} \approx 0.114$, so eight throws show all six faces only about one time in nine.

### Proof

The method of this section is to replace each event by its indicator, do algebra on numbers, and sum over outcomes at the end: the formula is the expansion of a product of $n$ factors, and the two inequalities are inequalities between three numbers for one outcome at a time. The same approach proves the general Bonferroni inequalities of Exercise 7.

### Examples

**Example P4.1.35 (a union with a small intersection).** In the fixed-point problem every intersection of $k$ events is the same kind of event; here the pairs differ in kind. Four bits are chosen uniformly. Let $A_i$ be "bit $i$ equals bit $i+1$", for $i = 1, 2, 3$. Each $A_i$ has probability $\frac12$. The pairs $A_1 \cap A_2$ and $A_2 \cap A_3$ force three adjacent bits to be equal, which $2$ of their $8$ patterns do, while $A_1 \cap A_3$ asks for two separate equal pairs, $4$ words out of $16$; so each pair has probability $\frac14$ all the same. The three together require four equal bits, so $\Pr(A_1 \cap A_2 \cap A_3) = \frac{2}{16} = \frac18$. So the union has probability $\frac32 - \frac34 + \frac18 = \frac78$. Only the words $0101$ and $1010$ are not in the union.

**Example P4.1.36 (the bound of the exercise on rare events).** Ten events each have probability $\frac1{20}$. The union bound gives $\Pr(\text{some event}) \le \frac12$, so the probability that none occurs is at least $\frac12$, whatever the dependence between the events.

### Exercises

Exercise 1 applies the formula to given intersection sizes. Exercises 2 to 4 use it on permutations and on throws of a die, and Exercise 3 extends Theorem P4.1.30 to exactly $k$ fixed points. Exercises 5 and 6 use the union bound and a small uniform space. Exercise 7 generalizes the one-outcome argument of Theorem P4.1.27, and Exercise 8 asks how fast $p_n$ approaches its limit.

1. [M15] In a uniform space with $100$ outcomes, the events $A$, $B$, $C$ have $40$, $30$ and $25$ outcomes. The pairs $A \cap B$, $A \cap C$, $B \cap C$ have $12$, $10$ and $8$ outcomes, and $A \cap B \cap C$ has $5$. Find $\Pr(A \cup B \cup C)$.
2. [M20] Find the probability that a random permutation of $5$ elements has no fixed point, and the probability that it has exactly one.
3. [M22] Prove that the probability that a random permutation of $n$ elements has exactly $k$ fixed points is $\frac{1}{k!} \sum_{j=0}^{n-k} \frac{(-1)^j}{j!}$. Check the formula for $n = 4$ and $k = 1$.
4. [M22] Eight throws of a fair die are made. Find the probability that all six faces occur.
5. [M20] Let $A_1, \dots, A_n$ be events with $\Pr(A_i) \le \frac{1}{2n}$ for each $i$. Prove that $\Pr(\overline{A_1} \cap \cdots \cap \overline{A_n}) \ge \frac12$.
6. [M20] A word of four bits is chosen uniformly. Find the probability that it has two equal adjacent bits, by inclusion and exclusion and by a direct count.
7. [M25] Prove the Bonferroni inequalities for every $k$: the sum $\sum_{j=1}^{k} (-1)^{j+1} S_j$ is at least $\Pr(A_1 \cup \cdots \cup A_n)$ when $k$ is odd and at most this probability when $k$ is even.
8. [M25] Let $p_n$ be the probability of no fixed point. Prove that $|p_n - e^{-1}| < \frac{1}{(n+1)!}$ and find the least $n$ for which this bound is less than $10^{-6}$.

### Lean

Mathlib proves the inclusion and exclusion formula for the cardinality of a finite union, and the union bound for a measure. The permutations without a fixed point are the derangements; Mathlib defines their number by a recurrence and proves that it counts them. The project has no Lean statement of the derangement probability.

### Notes and history

The inclusion and exclusion formula is often named for Poincare, Sylvester and de Moivre, and the formula for the derangements is the problem of the coincidences of Montmort (1708), who solved it by this method. P2 Chapter 7 reaches the same count by binomial inversion. The inequalities of Bonferroni (1936) say that the truncations of the formula alternate around the exact value, and Exercise 7 proves this. The same chapter of `MiUp17` calls the union bound the simplest tool of the probabilistic method.
