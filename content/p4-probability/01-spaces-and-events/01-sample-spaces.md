---
title: Sample spaces, events and probability
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.1]
requires: [P2.1, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Sample spaces, events and probability

### Statement

To say how likely something is, one first has to say what can happen and how much weight each possibility carries. A random experiment has a set of possible outcomes, and a weight on each outcome says how likely it is. Everything in this volume rests on two facts about the weights: they are not negative, and they add to $1$. All sets in this chapter are finite.

**Definition P4.1.1 (probability space).** A probability space is a pair $(\Omega, \Pr)$. The set $\Omega$ is finite and not empty, and it is the sample space. Its elements are the outcomes. The function $\Pr$ gives each outcome $\omega$ a real number $\Pr(\omega) \ge 0$, and $\sum_{\omega \in \Omega} \Pr(\omega) = 1$. An event is a subset $A$ of $\Omega$. Its probability is $\Pr(A) = \sum_{\omega \in A} \Pr(\omega)$.

**Example P4.1.2.** Throw two dice, one red and one blue. The outcomes are the $36$ pairs $(r, b)$ with $1 \le r, b \le 6$, and each pair has the weight $\frac{1}{36}$. The event "the sum is $7$" is $\{(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)\}$, so its probability is $\frac{6}{36} = \frac16$. The event "the sum is at least $10$" has the six outcomes $(4,6), (5,5), (6,4), (5,6), (6,5), (6,6)$, so its probability is also $\frac16$.

**Example P4.1.3.** The weights need not be equal. A coin shows heads with probability $\frac13$ and tails with probability $\frac23$, and three throws give the eight outcomes $HHH, HHT, \dots, TTT$. The weight of an outcome is the product of the weights of its throws, so $\Pr(HHT) = \frac13 \cdot \frac13 \cdot \frac23 = \frac{2}{27}$. The eight weights add to $\bigl(\frac13 + \frac23\bigr)^3 = 1$. The event "exactly two heads" is $\{HHT, HTH, THH\}$, and each of its outcomes has the weight $\frac{2}{27}$, so the probability is $\frac{6}{27} = \frac29$. Section 1.3 proves that a product of weights always gives a probability space.

Events are sets, so the operations on sets have a meaning for events. The set of all events of $\Omega$ is the power set of $\Omega$, and it has $2^{|\Omega|}$ elements. The empty set is the impossible event and $\Omega$ is the certain event. For events $A$ and $B$, the event $A \cup B$ is "$A$ or $B$ occurs", the event $A \cap B$ is "both occur", and the event $\overline{A} = \Omega \setminus A$ is "$A$ does not occur". Two events are disjoint when $A \cap B = \emptyset$.

Dice, fair coins and well shuffled cards have a common feature: nothing favours one outcome over another. In that case probability reduces to counting.

**Definition P4.1.4 (uniform space).** A probability space is uniform when all outcomes have the same weight. Then $\Pr(\omega) = 1/|\Omega|$ for each $\omega$.

**Example P4.1.5.** The space of the two dice is uniform, with $|\Omega| = 36$. The set of the six faces $\{1, 2, 3, 4, 5, 6\}$ with $\Pr(k) = \frac16$ is uniform with $|\Omega| = 6$.

**Example P4.1.6.** The next space is not uniform. Let $\Omega = \{1, 2, 3, 4, 5, 6\}$ and $\Pr(k) = k/21$. The weights are different, yet they add to $\frac{1 + 2 + \cdots + 6}{21} = 1$, so this is a probability space. The event "$k$ is even" has the probability $\frac{2 + 4 + 6}{21} = \frac{12}{21} = \frac47$.

**Theorem P4.1.7 (counting rule).** In a uniform space, $\Pr(A) = |A| / |\Omega|$ for each event $A$.

The theorem holds because every outcome of $A$ contributes the same amount.

*Proof.* Each outcome of $A$ has the weight $1/|\Omega|$, and $A$ has $|A|$ outcomes. The sum of $|A|$ equal terms is $|A| / |\Omega|$. $\square$

Lean: `TAOCP.prob` is defined as the average of the indicator of the property, so the counting rule is its definition. For the uniform law on a finite type, Mathlib has `PMF.uniformOfFintype`, which later versions of Mathlib rename `PMF.uniformOfFinset` and keep as a deprecated alias.

The counting rule turns a question about probability into a question about counting. In a uniform space most of the work is counting the outcomes of an event, and P2 Chapters 6 and 7 supply the tools for it.

**Example P4.1.8.** Choose a $2$-subset of $\{1, \dots, 10\}$ with equal probability from the $\binom{10}{2} = 45$ subsets. It has two consecutive elements $\{k, k+1\}$ for nine values of $k$, so the probability of consecutive elements is $\frac{9}{45} = \frac15$. The sum is even exactly when the two elements have the same parity, which happens for $\binom52 + \binom52 = 20$ pairs, so that probability is $\frac{20}{45} = \frac49$.

Computing $\Pr(A)$ from the definition means adding up weights, and often the weights of a related event are already known: the complement, a larger event, an overlapping one. Five rules say how the probability of such events fit together. They hold in every probability space, uniform or not, because they use only three facts: the weights are not negative, they add to $1$, and the probability is additive over disjoint sets.

**Theorem P4.1.9 (the rules of probability).** Let $(\Omega, \Pr)$ be a probability space and let $A$ and $B$ be events.

1. $\Pr(\emptyset) = 0$ and $\Pr(\Omega) = 1$, and $0 \le \Pr(A) \le 1$.
2. If $A$ and $B$ are disjoint, then $\Pr(A \cup B) = \Pr(A) + \Pr(B)$.
3. $\Pr(\overline{A}) = 1 - \Pr(A)$.
4. If $A \subseteq B$, then $\Pr(B \setminus A) = \Pr(B) - \Pr(A)$, and so $\Pr(A) \le \Pr(B)$.
5. $\Pr(A \cup B) = \Pr(A) + \Pr(B) - \Pr(A \cap B)$.

Lean: `TAOCP.avg_add` for the additivity of the finite average, and Mathlib `Finset.card_union_add_card_inter` for the counting form of rule 5 (proved).

Every rule is proved by cutting the events into disjoint pieces and adding the weights of the pieces, so the first step is rules 1 and 2, which carry the others.

*Proof.* Rule 1: the sum over the empty set is $0$, the sum over $\Omega$ is $1$ by definition, and a sum of non-negative terms that is part of a sum equal to $1$ lies between $0$ and $1$. Rule 2: for disjoint sets, the sum over $A \cup B$ is the sum over $A$ plus the sum over $B$, by the law for disjoint relations in P2 Chapter 1.

Now rules 3 and 4 cut a set into two disjoint pieces. Rule 3: $A$ and $\overline{A}$ are disjoint with union $\Omega$, so $\Pr(A) + \Pr(\overline{A}) = 1$ by rules 1 and 2. Rule 4: $A$ and $B \setminus A$ are disjoint with union $B$, so $\Pr(B) = \Pr(A) + \Pr(B \setminus A)$. The last term is not negative, which gives the inequality.

Rule 5 cuts the union into three pieces. The sets $A \setminus B$, $A \cap B$ and $B \setminus A$ are disjoint, and their unions are $A$, $B$ and $A \cup B$ in the obvious way. By rule 2, $\Pr(A \cup B) = \Pr(A \setminus B) + \Pr(A \cap B) + \Pr(B \setminus A)$, while $\Pr(A) + \Pr(B) = \Pr(A \setminus B) + 2\Pr(A \cap B) + \Pr(B \setminus A)$. The difference of the two is $\Pr(A \cap B)$. $\square$

**Example P4.1.10.** Rule 5 corrects for outcomes counted twice. In the space of the two dice, let $A$ be "the red die shows $6$" and $B$ be "the sum is at least $10$". Then $\Pr(A) = \frac{6}{36}$, $\Pr(B) = \frac{6}{36}$ and $A \cap B = \{(6,4), (6,5), (6,6)\}$ has the probability $\frac{3}{36}$. Rule 5 gives $\Pr(A \cup B) = \frac{6 + 6 - 3}{36} = \frac14$. Counting the union directly gives $6 + 3 = 9$ outcomes, the six of $A$ and the three of $B$ that are not in $A$, and $\frac{9}{36} = \frac14$.

**Example P4.1.11.** Rule 3 is useful when the complement is easier to count. Take the event "the product of the two dice is odd". Both dice must show an odd number, so there are $3 \cdot 3 = 9$ outcomes and the probability is $\frac14$. The product is even with probability $1 - \frac14 = \frac34$, and no direct count of the $27$ outcomes with an even product is needed.

With the rules in hand, two spaces deserve names, because nearly every later chapter works in one of them: $n$ distinct keys in random order, and a sequence of coin tosses.

**Definition P4.1.12 (the space of permutations).** For $n \ge 1$, the space $\mathfrak{S}_n$ has as outcomes the $n!$ permutations $\sigma = (\sigma_1, \dots, \sigma_n)$ of the numbers $1, \dots, n$, each with the weight $\frac{1}{n!}$. This is the model of TAOCP Section 1.2.10, in which $n$ distinct keys arrive in random order. Only the relative order of the keys matters, so the keys are the numbers $1, \dots, n$.

**Example P4.1.13.** For $n = 3$ the six outcomes are $123, 132, 213, 231, 312, 321$. The event "$\sigma_1 < \sigma_2$" holds for $123, 132, 231$, so its probability is $\frac36 = \frac12$. The event "$\sigma_1 = 3$" holds for $312$ and $321$, so its probability is $\frac13$.

**Example P4.1.14.** Counting by hand stops being practical quickly, so count by structure. For $n = 4$ the space has $24$ outcomes. The event "$\sigma_1 < \sigma_2 < \sigma_3$" asks that the first three entries be in increasing order. Once the set of the first three entries is chosen, in one of $\binom43 = 4$ ways, their order is forced and the last entry is determined, so the event has $4$ outcomes and probability $\frac16$.

**Definition P4.1.15 (the space of tosses).** For $n \ge 0$ and $0 < p < 1$, the space of $n$ tosses of a coin with success probability $p$ has as outcomes the $2^n$ words $x_1 \dots x_n$ over $\{H, T\}$. The weight of a word is $p^{h} (1-p)^{n-h}$, where $h$ is its number of letters $H$. For $p = \frac12$ the space is uniform. Section 1.3 shows that the weights add to $1$.

**Example P4.1.16.** For $n = 4$ and $p = \frac12$, consider the event "no two consecutive letters are $H$", the words that avoid $HH$. The words that avoid $HH$ are $TTTT$, $HTTT$, $THTT$, $TTHT$, $TTTH$, $HTHT$, $HTTH$ and $THTH$, which makes $8$ of the $16$, so the probability is $\frac12$.

**Example P4.1.17.** For $n = 2$ and $p = \frac13$ the weights are $\Pr(HH) = \frac19$, $\Pr(HT) = \Pr(TH) = \frac29$ and $\Pr(TT) = \frac49$, and they add to $1$. The probability that the first toss is $H$ is $\frac19 + \frac29 = \frac13$, which is $p$.

### Proof

Every proof in this section is a statement about sums over subsets. Each uses only two laws of P2 Chapter 1: a sum over two disjoint sets is the sum of the two sums, and the order of the terms does not matter. All later rules of the chapter follow from non-negativity, additivity over disjoint sets and the total $1$.

### Examples

**Example P4.1.18 (a probability from a table).** The definition applies to any list of weights, not only to dice. A program reads one of the keys $\{10, 20, 30\}$ with the weights $\frac12$, $\frac13$ and $\frac16$. The weights add to $1$. The probability that the key is at most $20$ is $\frac12 + \frac13 = \frac56$, and the probability that it is $30$ is $\frac16 = 1 - \frac56$, as rule 3 requires.

**Example P4.1.19 (events in the space of permutations).** Rule 5 also works in $\mathfrak{S}_3$, where the overlap must be found by listing. Let $A$ be "$\sigma_1 < \sigma_2$" and $B$ be "$\sigma_2 < \sigma_3$". The event $A$ holds for $123, 132, 231$, and $B$ holds for $123, 213, 312$, so $A \cap B = \{123\}$. Each of $A$ and $B$ has probability $\frac12$ and $\Pr(A \cap B) = \frac16$, so $\Pr(A \cup B) = \frac12 + \frac12 - \frac16 = \frac56$. The only permutation outside the union is $321$.

**Example P4.1.20 (a count by complement).** In the space of three fair dice, with $216$ outcomes, the event "at least one die shows $6$" is awkward to count, because the dice can show several sixes, but its complement "no die shows $6$" has $5^3 = 125$ outcomes. So the probability is $1 - \bigl(\frac56\bigr)^3 = \frac{216-125}{216} = \frac{91}{216}$.

### Exercises

Exercises 1 and 3 apply the definitions to dice and to a weighted space, and Exercise 2 derives a new rule from the rules of Theorem P4.1.9 rather than by counting. Exercises 4 and 5 use the two models of this section, and Exercises 6 and 7 are counting problems in a uniform space. Exercise 8 turns an increasing chain of events into a sum of disjoint pieces.

1. [10] Two fair dice are thrown. Find the probability that the product of the two numbers is even.
2. [M15] Show that $\Pr(A \mathbin{\triangle} B) = \Pr(A) + \Pr(B) - 2\Pr(A \cap B)$ for events $A$ and $B$, where $A \mathbin{\triangle} B$ is the set of outcomes in exactly one of the two events.
3. [M18] Let $\Omega = \{1, \dots, 6\}$ with $\Pr(k) = k/21$. Find the probability that $k \ge 5$ and the probability that $k$ is a multiple of $3$.
4. [M20] A fair coin is tossed $4$ times. Find the probability that no two consecutive tosses are both heads. Then let $a_n$ be the number of words of length $n$ over $\{H, T\}$ without $HH$, and prove that $a_n = a_{n-1} + a_{n-2}$ for $n \ge 2$.
5. [M20] In $\mathfrak{S}_n$, let $i \ne j$ be two positions. Prove that $\Pr(\sigma_i < \sigma_j) = \frac12$.
6. [M20] Three fair dice are thrown. Find the probability that the sum is $10$.
7. [M20] Prove that an event of probability $\frac12$ in a uniform space with $|\Omega| = 6$ is a set of three outcomes, and find the number of such events.
8. [M22] Let $A_1 \subseteq A_2 \subseteq \cdots \subseteq A_m$ be events. Prove that $\Pr(A_m) = \Pr(A_1) + \sum_{k=2}^{m} \Pr(A_k \setminus A_{k-1})$. Use it to find $\Pr(\sigma_1 \ge n - k + 1)$ in $\mathfrak{S}_n$ for $0 \le k \le n$ from the events "$\sigma_1 = n$", "$\sigma_1 = n - 1$" and so on.

### Lean

The finite probability of the project is defined for a property on a finite type as the average of its indicator, and the average is the sum of the values divided by the number of elements. So it models exactly the uniform space of this section.

A space with unequal weights, such as $\Pr(k) = k/21$ above, is a probability mass function in Mathlib, which also has the uniform one under the name the project uses (see the note above for the later name). The rules of the theorem hold for any such function, and Mathlib proves them in the language of measures, as the union rule with the intersection and the rule of the complement; both need the set to be measurable, which is automatic for every set when the space is finite with the discrete structure. The handbook proves them here for finite sums, which is the form in which an analysis in TAOCP uses them.

### Notes and history

TAOCP Section 1.2.10 uses the model of this section without a definition: the average of a quantity over all $n!$ orders of the input. The definition of a probability space as a set with weights that add to $1$ is the finite form of the axioms of Kolmogorov (1933), and `GKP94` Chapter 8 starts from it in the same way. The rules of the theorem go back to the first work of Pascal, Fermat and Bernoulli on games of chance, where they were used as counting arguments. A finite sample space is enough for every algorithm in this volume, because a program that runs for a bounded time makes a bounded number of random choices. A countable space appears in Chapter 4, in the waiting time for a success, and then the sums become infinite series.
