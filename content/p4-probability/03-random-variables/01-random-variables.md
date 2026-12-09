---
title: Random variables
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.2, MiUp17:2.1]
requires: [P2.1, P2.6, P4.1, P4.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Random variables

### Statement

When the input of an algorithm is an outcome of a probability space, the cost of a run is a function on that space, and the questions one asks about it are questions about a function, not about events. This section names that function, the random variable, and gives three tools: the distribution, which records how likely each value is; the indicator, which turns a yes or no question into a variable; and independence, which later makes the variance of a sum simple.

**Definition P4.3.1 (random variable).** A random variable on a finite probability space $(\Omega, \Pr)$ is a function $X : \Omega \to \mathbb{R}$. For a real number $v$, the event $\{X = v\}$ is the set $\{\omega : X(\omega) = v\}$, and $\Pr(X = v)$ is its probability. The distribution of $X$ is the table of the numbers $\Pr(X = v)$ for the values $v$ that $X$ takes.

The sets $\{X = v\}$ cut $\Omega$ into disjoint cells, and the distribution lists the weight of each cell.

**Example P4.3.2.** Throw two dice and let $S$ be the sum. The values $2, 3, \dots, 12$ have the probabilities $\frac1{36}, \frac2{36}, \frac3{36}, \frac4{36}, \frac5{36}, \frac6{36}, \frac5{36}, \frac4{36}, \frac3{36}, \frac2{36}, \frac1{36}$. They add to $1$, because the events $\{S = v\}$ are disjoint and cover $\Omega$.

**Example P4.3.3.** Let $\sigma$ be a uniform permutation of $\{1, 2, 3\}$ and let $L$ be the number of left-to-right maxima: the positions $k$ with $\sigma_k > \sigma_j$ for all $j < k$. The permutations $123, 132, 213, 231, 312, 321$ have $L = 3, 2, 2, 2, 1, 1$. So $\Pr(L = 1) = \frac26$, $\Pr(L = 2) = \frac36$ and $\Pr(L = 3) = \frac16$.

Often the quantity of interest is a function of a variable whose distribution is known, such as the square of a deviation, and its distribution follows by merging cells.

**Theorem P4.3.4 (the law of a function).** Let $X$ be a random variable and let $f : \mathbb{R} \to \mathbb{R}$. Then $f(X)$ is a random variable and $\Pr(f(X) = w) = \sum_{v : f(v) = w} \Pr(X = v)$.

*Proof.* The event $\{f(X) = w\}$ is a union of cells of $X$, namely those with $f(v) = w$, and the cells are disjoint. The sum rule for disjoint events gives the formula. $\square$

**Example P4.3.5.** Let $X$ be uniform on $\{-1, 0, 1\}$ and $f(v) = v^2$. The function is not injective, so two cells merge: $\Pr(f(X) = 1) = \Pr(X = -1) + \Pr(X = 1) = \frac23$, and $\Pr(f(X) = 0) = \frac13$. So $X$ is uniform but $X^2$ is not.

**Example P4.3.6.** Throw two dice. The minimum of the two numbers is $1, 2, \dots, 6$ with the probabilities $\frac{11}{36}, \frac9{36}, \frac7{36}, \frac5{36}, \frac3{36}, \frac1{36}$. The reason is that the minimum is at least $k$ exactly when both numbers are at least $k$, which has $(7 - k)^2$ outcomes, and the difference $(7 - k)^2 - (6 - k)^2 = 13 - 2k$ counts the outcomes with minimum $k$. The maximum has the probabilities $\frac1{36}, \frac3{36}, \dots, \frac{11}{36}$ in the reverse order.

The simplest random variables answer a yes or no question.

**Definition P4.3.7 (indicator).** For an event $A$, the indicator is the random variable $I_A$ with $I_A(\omega) = [\omega \in A]$.

**Example P4.3.8.** For the event "the sum of two dice is $7$" the indicator takes the value $1$ with probability $\frac16$ and the value $0$ with probability $\frac56$.

**Example P4.3.9.** A count is a sum of indicators. In the space of the permutations of $\{1, \dots, n\}$, let $A_i$ be "$\sigma_i = i$". The number of fixed points is the sum $I_{A_1} + \cdots + I_{A_n}$, which Section 3.2 studies one term at a time.

Next, how indicators combine under the operations on events.

**Theorem P4.3.10 (rules for indicators).** For events $A$ and $B$: $I_{A \cap B} = I_A I_B$, $I_{\overline{A}} = 1 - I_A$ and $I_{A \cup B} = I_A + I_B - I_A I_B$.

*Proof.* Indicators are functions, so an identity between them need only be checked at each outcome $\omega$, where every indicator is $0$ or $1$. The product $[\omega \in A][\omega \in B]$ is $1$ exactly when both brackets are $1$. The complement rule is $[\omega \notin A] = 1 - [\omega \in A]$. The third formula follows from the first two by De Morgan's law: $I_{A \cup B} = 1 - (1 - I_A)(1 - I_B)$. $\square$

The sums of Sections 3.2 and 3.3 simplify when two variables do not influence each other. The definition asks that their cells multiply.

**Definition P4.3.11 (independent variables).** Random variables $X$ and $Y$ on the same space are independent if $\Pr(X = a, Y = b) = \Pr(X = a) \Pr(Y = b)$ for all real numbers $a$ and $b$. Here $\Pr(X = a, Y = b)$ is the probability of the event $\{X = a\} \cap \{Y = b\}$.

**Example P4.3.12.** The numbers $R$ and $B$ on the red die and the blue die are independent, because $\Pr(R = a, B = b) = \frac1{36} = \frac16 \cdot \frac16$ for all $a, b \in \{1, \dots, 6\}$.

**Example P4.3.13.** The number $R$ of the red die and the sum $S$ are not independent, and a single pair of values shows it. The event $\{R = 1, S = 12\}$ is empty, so its probability is $0$, while $\Pr(R = 1) \Pr(S = 12) = \frac16 \cdot \frac1{36} \ne 0$. Knowing $R$ changes what $S$ can be.

Independence is a property of cells, so it should survive any recoding of the values.

**Theorem P4.3.14 (functions of independent variables).** If $X$ and $Y$ are independent, then $f(X)$ and $g(Y)$ are independent for all functions $f$ and $g$.

*Proof.* The idea is that a function merges cells, and merging cells that multiply gives cells that multiply. For numbers $c$ and $e$, the event $\{f(X) = c\}$ is the disjoint union of the events $\{X = a\}$ over the $a$ with $f(a) = c$, and the same holds for $g(Y)$ with $e$. So $\Pr(f(X) = c, g(Y) = e) = \sum_{a, b} \Pr(X = a, Y = b)$ over the pairs with $f(a) = c$ and $g(b) = e$. By independence each term is $\Pr(X = a) \Pr(Y = b)$, and the double sum factors into $\Pr(f(X) = c) \Pr(g(Y) = e)$. $\square$

**Example P4.3.15.** The indicator of "the red die is even" is a function of $R$, and the indicator of "the blue die is odd" is a function of $B$. Since $R$ and $B$ are independent, the two indicators are independent. Each has the value $1$ with probability $\frac12$, and both have the value $1$ with probability $\frac14$.

**Example P4.3.16.** Let $X$ and $Y$ be independent and uniform on $\{0, 1, 2, 3, 4\}$. The variable $Z = (X + Y) \bmod 5$ is uniform on the same set and is independent of $X$. The reason: $\Pr(X = a, Z = c) = \Pr(X = a, Y = (c - a) \bmod 5) = \frac1{25} = \frac15 \cdot \frac15$. A list of the $25$ pairs agrees.

### Proof

Each proof reads a statement about a random variable as one about the partition of $\Omega$ into the sets $\{X = v\}$; the sum rule for disjoint events turns a sum over values into a sum over outcomes and back. Independence is a product rule on the cells of two partitions, and Theorem P4.3.14 shows that merging cells keeps it.

### Examples

**Example P4.3.17 (the product of two dice).** The product $R B$ of two dice takes $18$ different values. The value $12$ has the pairs $(2, 6)$, $(3, 4)$, $(4, 3)$, $(6, 2)$, so $\Pr(R B = 12) = \frac4{36} = \frac19$.

**Example P4.3.18 (minimum and maximum).** The minimum $M_1$ and the maximum $M_2$ of two dice are not independent. The pair $(M_1, M_2) = (2, 5)$ has the two outcomes $(2, 5)$ and $(5, 2)$, so its probability is $\frac2{36} = \frac1{18}$. The product $\Pr(M_1 = 2) \Pr(M_2 = 5) = \frac9{36} \cdot \frac9{36} = \frac1{16}$ is different. The inequality $M_1 \le M_2$ ties the two together.

### Exercises

Start with Exercises 1, 5 and 8, which find distributions of dice by counting outcomes; Exercises 2 and 6 do the same for permutations, and Sections 3.2 and 3.3 use their data as checks. Exercise 3 extends the rules for indicators to three events, Exercise 4 restates independence with sets of values and tests the idea behind Theorem P4.3.14, and Exercise 7 generalizes Example P4.3.16.

1. [M10] Find $\Pr(R B = 12)$ for two dice and the number of different values of $R B$.
2. [M20] Find the distribution of the number of inversions of a uniform permutation of $\{1, 2, 3, 4\}$, and check that the probabilities add to $1$.
3. [M15] Prove the three rules for indicators of Theorem P4.3.10 at one outcome, and derive $I_{A \cup B \cup C}$ as a polynomial in $I_A$, $I_B$, $I_C$.
4. [M20] Prove that $X$ and $Y$ are independent if and only if $\Pr(X \in U, Y \in V) = \Pr(X \in U) \Pr(Y \in V)$ for all sets $U, V$ of real numbers.
5. [M15] For two dice, find $\Pr(M_1 = 2, M_2 = 5)$ and compare it with $\Pr(M_1 = 2) \Pr(M_2 = 5)$.
6. [M20] Find the distribution of the number of left-to-right maxima of a uniform permutation of $\{1, 2, 3, 4\}$.
7. [M22] Let $X$ and $Y$ be independent and uniform on $\{0, \dots, m - 1\}$. Prove that $(X + Y) \bmod m$ is uniform and independent of $X$.
8. [M22] Find the distribution of the sum of three dice by combining the distribution of the sum of two dice with the third die, and find $\Pr(\text{sum} = 10)$.

### Lean

The Lean files use the simplest model: a finite probability space is a finite type with uniform weights, a random variable is a function to the rationals, its average is the plain mean of its values, and the probability of an event is the average of its indicator. For a general measure, Mathlib defines independence of two random variables. The law of a function, Theorem P4.3.4, has no statement in Lean.

### Notes and history

The idea of a random variable and its distribution grew out of the work of Chebyshev, Markov and Lyapunov on sums of independent variables, around the turn of the twentieth century. The indicator is the Iverson bracket of P2 Chapter 1 applied to an event, and it turns most counts in the analysis of algorithms into sums. The definition of independence by cells is the one in `GKP94` Section 8.2.
