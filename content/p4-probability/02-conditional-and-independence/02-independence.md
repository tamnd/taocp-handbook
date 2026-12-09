---
title: Independence
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.2]
requires: [P2.1, P2.6, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Independence

### Statement

Two events are independent when knowing one does not change the probability of the other. This is what lets an algorithm with several random choices be analysed choice by choice. The definition uses a product, so it needs no conditional probability and allows events of probability $0$. For a family the condition is subtler, because a family can have independent pairs and still not be independent as a whole.

**Definition P4.2.15 (independent events).** Two events $A$ and $B$ are independent if $\Pr(A \cap B) = \Pr(A) \Pr(B)$.

If $\Pr(B) > 0$, the condition says $\Pr(A \mid B) = \Pr(A)$: the information that $B$ occurred has no effect on $A$. Two examples show the condition holding and failing.

**Example P4.2.16.** Throw two dice. Let $A$ be "the red die is even" and $B$ be "the sum is even". Then $\Pr(A) = \Pr(B) = \frac12$. The event $A \cap B$ has the outcomes with both dice even, and $9$ of them, so $\Pr(A \cap B) = \frac{9}{36} = \frac14$. The events are independent, although $B$ depends on the red die.

**Example P4.2.17.** Let $\sigma$ be a uniform permutation of $\{1, 2, 3\}$. Let $A$ be "$\sigma_1 < \sigma_2$" and $B$ be "$\sigma_2 < \sigma_3$". Each has probability $\frac12$, but $A \cap B$ is only the permutation $123$, so $\Pr(A \cap B) = \frac16 \ne \frac14$. The events are not independent; indeed $\Pr(B \mid A) = \frac13$. Let $A'$ be "$\sigma_1 = 1$" and $B'$ be "$\sigma_2 = 2$". Then $\Pr(A') = \Pr(B') = \frac13$, and $\Pr(A' \cap B') = \frac16$, while $\frac19$ would be the product.

An algorithm makes many random choices, so the definition must reach families. The natural demand is the product rule for every subfamily.

**Definition P4.2.18 (independent family).** Events $A_1, \dots, A_n$ are mutually independent if $\Pr(A_J) = \prod_{j \in J} \Pr(A_j)$ for every set $J \subseteq \{1, \dots, n\}$, where $A_J = \bigcap_{j \in J} A_j$. They are pairwise independent if the condition holds for the sets $J$ with two elements.

For $n$ events the condition for mutual independence has $2^n - n - 1$ equations, one for each set $J$ with at least two elements. Could fewer suffice? The next two examples say no: the pairs do not imply the triple, and the triple does not imply the pairs.

**Example P4.2.19 (pairwise but not mutual).** Choose two bits $x$, $y$ uniformly, so there are four outcomes. Let $A$ be "$x = 1$", $B$ be "$y = 1$" and $C$ be "$x \ne y$". Each event has probability $\frac12$. Each pair, for example $A \cap C = \{10\}$, has probability $\frac14$. So the events are pairwise independent. But $A \cap B \cap C$ is empty, so $\Pr(A \cap B \cap C) = 0 \ne \frac18$. They are not mutually independent.

**Example P4.2.20 (the triple product holds, the pairs do not).** Let $\Omega = \{1, \dots, 8\}$ be uniform, with $A = \{1,2,3,4\}$, $B = \{1,5,6,7\}$ and $C = \{1,2,5,8\}$. Then $\Pr(A \cap B \cap C) = \Pr(\{1\}) = \frac18 = \frac12 \cdot \frac12 \cdot \frac12$. But $\Pr(A \cap B) = \frac18$ while the product is $\frac14$. The equation for the triple alone is not enough.

Independence should not depend on whether an event or its complement is named. The proof splits each intersection along the replaced event: one piece is known and the other follows by subtraction.

**Theorem P4.2.21 (complements).** Let $A_1, \dots, A_n$ be mutually independent. Then the events obtained by replacing any of them by its complement are also mutually independent.

*Proof.* It is enough to replace one event, say $A_n$, because the claim then follows by repeating the step. Let $J \subseteq \{1, \dots, n - 1\}$ and write $E = A_J$. The sets $E \cap A_n$ and $E \cap \overline{A_n}$ are disjoint with union $E$. So
$$\Pr(E \cap \overline{A_n}) = \Pr(E) - \Pr(E \cap A_n) = \prod_{j \in J} \Pr(A_j) - \prod_{j \in J} \Pr(A_j) \Pr(A_n) = \prod_{j \in J} \Pr(A_j) \cdot (1 - \Pr(A_n)).$$
The last factor is $\Pr(\overline{A_n})$. Sets $J$ that do not contain $n$ need no change, and sets that contain $n$ are the sets $J \cup \{n\}$ treated above. $\square$

**Example P4.2.22.** If $\Pr(A) = \frac13$ and $\Pr(B) = \frac14$ for independent $A$ and $B$, then $\Pr(A \cap \overline{B}) = \frac13 \cdot \frac34 = \frac14$, and $\Pr(\overline{A} \cap \overline{B}) = \frac23 \cdot \frac34 = \frac12$. So $\Pr(A \cup B) = 1 - \frac12 = \frac12$.

**Example P4.2.23.** Throw two dice. The events "red is $3$" and "blue is $5$" are independent, and so are "red is not $3$" and "blue is $5$". The probability of the second pair is $\frac56 \cdot \frac16 = \frac5{36}$. A list gives $5$ outcomes.

Whether at least one of several independent trials succeeds is a question about the event that none does, and that event has a product probability.

**Theorem P4.2.24 (at least one).** Let $A_1, \dots, A_n$ be mutually independent with $\Pr(A_i) = p_i$. Then
$$\Pr(A_1 \cup \cdots \cup A_n) = 1 - \prod_{i=1}^{n} (1 - p_i), \qquad \Pr(\overline{A_1} \cap \cdots \cap \overline{A_n}) \le e^{-(p_1 + \cdots + p_n)}.$$

The second formula trades the exact product for a bound in which the probabilities simply add.

*Proof.* The complements are mutually independent by Theorem P4.2.21, so the probability that none occurs is $\prod (1 - p_i)$. The union is the complement of this event. For the inequality, the key is $1 - p \le e^{-p}$ for every real $p$. The function $e^{-p} - 1 + p$ has the derivative $1 - e^{-p}$, which is negative for $p < 0$ and positive for $p > 0$, so the function has its minimum $0$ at $p = 0$. Each factor $1 - p_i$ is not negative and at most $e^{-p_i}$, so the product is at most $\prod e^{-p_i}$. $\square$

Lean: Mathlib proves `Real.add_one_le_exp`, which says $x + 1 \le e^x$ (proved in Mathlib). Put $x = -p$ for the inequality used above.

**Example P4.2.25.** Ten independent events have the probability $\frac1{20}$ each. The probability that at least one occurs is $1 - (\frac{19}{20})^{10} \approx 0.4013$. The union bound of Chapter 1 gives $\frac12$, valid without independence, and the bound $1 - e^{-1/2} \approx 0.3935$ from the theorem is a lower bound for the probability of the union. The exact value lies between the two bounds.

**Example P4.2.26.** Three fair coins are tossed. The probability of at least one head is $1 - (\frac12)^3 = \frac78$.

Sometimes independence holds only once some information is given.

**Definition P4.2.27 (conditional independence).** Events $A$ and $B$ are independent given $C$, with $\Pr(C) > 0$, if $\Pr(A \cap B \mid C) = \Pr(A \mid C) \Pr(B \mid C)$.

Two tosses of the same coin do not influence each other, yet they are linked through the coin.

**Example P4.2.28.** One of two coins is chosen at random. Coin $F$ is fair. Coin $G$ shows a head with probability $\frac34$. The chosen coin is tossed twice. Given the coin, the two tosses are independent. The probability of a head on the first toss is $\frac12 \cdot \frac12 + \frac12 \cdot \frac34 = \frac58$. The probability of two heads is $\frac12 \cdot \frac14 + \frac12 \cdot \frac9{16} = \frac{13}{32}$, while the product $\frac{25}{64}$ is smaller. So the two tosses are independent given the coin, but they are not independent. The first toss tells something about the coin, and the coin tells something about the second toss.

**Example P4.2.29.** In the coin example, given two heads the coin is $G$ with probability $\frac{1/2 \cdot 9/16}{13/32} = \frac{9}{13}$. A third head has then the probability $\frac{35/128}{13/32} = \frac{35}{52}$ given two heads. This is above $\frac58 = \frac{32.5}{52}$, because the evidence has raised the weight of coin $G$.

### Proof

The proof of Theorem P4.2.21 shows the method for a family: split the event along one factor and use the product rule for the rest. The examples of pairwise independence show why the definition of a family needs one equation for each subset. An algorithm that draws its random bits one after another needs the mutual form. A hashing scheme that needs only the pairs, as in Chapter 7, can use the weaker form and save random bits.

### Examples

The first example below is a symmetric form of Example P4.2.19; the second asks which events in a fixed pair of questions about dice are independent.

**Example P4.2.30 (three equalities).** Choose three bits uniformly. Let $A$ be "$x_1 = x_2$", $B$ be "$x_2 = x_3$" and $C$ be "$x_1 = x_3$". Each event has probability $\frac12$ and each pair has probability $\frac14$, since two equalities among three bits fix all three bits up to a common flip. So the events are pairwise independent. The triple has probability $\frac14$, because $A \cap B$ implies $C$. The product is $\frac18$, so the events are not mutually independent.

**Example P4.2.31 (the sum and the red die).** Throw two dice. The event "the sum is $7$" is independent of "the red die shows $3$": both $\frac16$, and the joint probability is $\frac1{36}$. For no other sum $s$ is "the sum is $s$" independent of "the red die shows $3$". The sums $4$ to $9$ have the joint probability $\frac1{36}$, but only the sum $7$ has $\Pr(\text{sum} = 7) = \frac16$.

### Exercises

Exercises 1 and 3 test the definition. Exercises 2, 5 and 6 are checks by listing. Exercises 4 and 7 use Theorems P4.2.21 and P4.2.24, and Exercise 8 continues Example P4.2.28.

1. [M10] The events $A$ and $B$ are independent with $\Pr(A) = \frac13$ and $\Pr(B) = \frac14$. Find $\Pr(A \cup B)$ and $\Pr(A \,\triangle\, B)$.
2. [M15] Prove that the three events of Example P4.2.30 are pairwise independent and not mutually independent, by listing the eight words.
3. [M20] Prove that an event with probability $0$ or $1$ is independent of every event, and that an event is independent of itself only if its probability is $0$ or $1$.
4. [M20] Let $A$, $B$, $C$ be mutually independent. Prove that $A \cup B$ is independent of $C$.
5. [M22] Let $\sigma$ be a uniform permutation of $\{1, 2, 3, 4\}$. Show by a list of the $24$ permutations that "$\sigma_1 < \sigma_2$" and "$\sigma_3 < \sigma_4$" are independent.
6. [M25] Throw two dice. Find all sums $s$ for which "the sum is $s$" is independent of "the red die shows $3$".
7. [M25] Let $A_1, \dots, A_n$ be mutually independent with $\Pr(A_i) = \frac1{n}$. Prove that the probability that at least one occurs is at least $1 - e^{-1}$ and less than $1$, and give the value for $n = 10$ to four places.
8. [M25] In the coin example P4.2.28, find the probability of coin $G$ after three heads, and the probability of a fourth head given three heads.

### Lean

Mathlib defines independence of two sets and of a family of sets for a measure. It proves that two measurable sets are independent exactly when the measure of the intersection is the product of the measures, which is Definition P4.2.15 for measures, and it has the inequality $x + 1 \le e^x$ used in Theorem P4.2.24 (proved in Mathlib). The finite form, with uniform weights on a finite type, is not stated in Lean.

### Notes and history

The definition by a product goes back to the early writers on chance; de Moivre used it in 1718. The distinction between pairwise and mutual independence is usually credited to Bernstein, whose textbook of 1927 gave an example with four outcomes, of the kind of Example P4.2.19. Conditional independence, as with the two coins, underlies many models of data in which observations are independent only given a hidden cause. The content follows `GKP94` Section 8.1 and `MiUp17` Section 1.2, with different examples.
