---
title: Random choices in programs and the input model
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.1, MiUp17:1.2]
requires: [P2.1, P2.6, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Random choices in programs and the input model

### Statement

An analysis of an algorithm starts from a probability space for its input, often "a uniformly random permutation" or "a uniformly random subset". A program that makes random choices has the reverse task: it must produce an object with the law that the analysis assumes, and one has to prove that it does. The way to do this is to take as outcome the sequence of the random choices. The result of the program is a function of this outcome, and its law follows from counting.

**Definition P4.1.61 (the law of a function).** Let $(\Omega, \Pr)$ be a probability space and let $f$ be a function from $\Omega$ to a finite set $Y$. The law of $f$ gives each $y \in Y$ the number $\Pr(f = y) = \Pr(\{\omega : f(\omega) = y\})$. The set $f^{-1}(y) = \{\omega : f(\omega) = y\}$ is the fibre of $y$.

**Example P4.1.62.** The law is a table of counts when $\Omega$ is uniform. Let $\Omega$ be the space of two fair dice and let $f(r, b) = r + b$. The fibres of the values $2, 3, \dots, 12$ have $1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ outcomes. So the law of $f$ is this list of counts divided by $36$. The probabilities add to $1$ because the fibres partition $\Omega$.

**Example P4.1.63.** Let $\Omega$ be the space of three fair coins and let $f$ be the number of heads. The fibres of $0, 1, 2, 3$ have $1, 3, 3, 1$ outcomes, and the law is $\frac18, \frac38, \frac38, \frac18$.

When is the law of a function uniform? When no value is favoured, that is, when all fibres have the same size.

**Theorem P4.1.64 (equal fibres).** Let $\Omega$ be uniform and let $f : \Omega \to Y$ be onto $Y$. If all fibres have the same size, then the law of $f$ is uniform on $Y$. In particular, a bijection from a uniform space gives a uniform law.

*Proof.* If each fibre has $s$ elements, then $|\Omega| = s |Y|$ because the fibres partition $\Omega$. By the counting rule, $\Pr(f = y) = s / |\Omega| = 1 / |Y|$. A bijection has fibres of size $1$. $\square$

**Example P4.1.65.** Reduce a uniform number $x \in \{0, \dots, 11\}$ modulo $4$. Each of the four residues has a fibre of three numbers, so the residue is uniform on $\{0, 1, 2, 3\}$, with probability $\frac14$. Reduce the same number modulo $5$. The fibres of $0, 1$ have three numbers and the others have two, so the residue is not uniform: $\Pr(0) = \Pr(1) = \frac{3}{12}$ and $\Pr(2) = \Pr(3) = \Pr(4) = \frac{2}{12}$.

**Example P4.1.66.** Read a pair of fair bits $(\omega_1, \omega_2)$ as the number $2 \omega_1 + \omega_2$, which is a binary numeral with two digits. The map from the four pairs onto $\{0, 1, 2, 3\}$ is a bijection, so the number is uniform on $\{0, 1, 2, 3\}$.

The standard tool for a uniform permutation is the shuffle. The pseudocode below uses an array $a[1..n]$ and the instruction $\texttt{choose } j \in \{1..i\}$, which draws $j$ uniformly and independently of all earlier draws.

**Algorithm P4.1.67 (the descending shuffle).** The input is an array $a[1..n]$ of distinct entries. The output is a rearrangement of the array.

```text
for i from n down to 2:
    choose j in {1..i}
    swap a[i] and a[j]
```

The choice sequence $(j_n, j_{n-1}, \dots, j_2)$ lies in $\{1..n\} \times \{1..n-1\} \times \cdots \times \{1..2\}$, which has $n!$ elements, and each sequence has the probability $\frac1{n!}$. For $j_i = i$ the swap does nothing.

Lean: not yet stated in the project.

Step $i$ fixes the entry that ends in position $i$, and no later step touches that position.

**Example P4.1.68 (a hand run).** Let $a = (\mathsf a, \mathsf b, \mathsf c, \mathsf d)$ and let the choices be $j_4 = 3$, $j_3 = 1$, $j_2 = 2$.

| step | $i$ | $j$ | array after the swap |
|---|---|---|---|
| start | | | $\mathsf a\, \mathsf b\, \mathsf c\, \mathsf d$ |
| 1 | 4 | 3 | $\mathsf a\, \mathsf b\, \mathsf d\, \mathsf c$ |
| 2 | 3 | 1 | $\mathsf d\, \mathsf b\, \mathsf a\, \mathsf c$ |
| 3 | 2 | 2 | $\mathsf d\, \mathsf b\, \mathsf a\, \mathsf c$ |

The result is $\mathsf d\, \mathsf b\, \mathsf a\, \mathsf c$. The $24$ choice sequences for $n = 4$ give $24$ different results.

**Example P4.1.69 (all runs for $n = 3$).** The six choice pairs $(j_3, j_2)$ give the results in the table.

| $(j_3, j_2)$ | $(1,1)$ | $(1,2)$ | $(2,1)$ | $(2,2)$ | $(3,1)$ | $(3,2)$ |
|---|---|---|---|---|---|---|
| result | $\mathsf{bca}$ | $\mathsf{cba}$ | $\mathsf{cab}$ | $\mathsf{acb}$ | $\mathsf{bac}$ | $\mathsf{abc}$ |

The table shows as many choice sequences as rearrangements, and no rearrangement twice.

**Theorem P4.1.70 (the shuffle is uniform).** The descending shuffle gives each of the $n!$ rearrangements of its input with the probability $\frac1{n!}$.

The idea is to show that different choice sequences give different results; then a count finishes the proof.

*Proof.* Call the result $R(j_n, \dots, j_2)$. The proof shows that $R$ is injective from the set of choice sequences, which has $n!$ elements, to the set of rearrangements of the input, which also has $n!$ elements. Then $R$ is a bijection, and the theorem on equal fibres finishes the proof.

Suppose two sequences $(j_n, \dots, j_2)$ and $(j'_n, \dots, j'_2)$ give the same result. The step with $i = n$ puts $a[j_n]$ in position $n$, and no later step touches position $n$. So the entry in position $n$ of the result is $a[j_n]$, and also $a[j'_n]$. The entries of the input are distinct, so $j_n = j'_n$. The two runs now have the same array after the first step. The remaining steps act only on the positions $1, \dots, n-1$ and form a shuffle of $n - 1$ entries. By induction on $n$, the remaining choices are equal. For $n = 1$ there is one sequence and one result. $\square$

The proof also gives the inverse map. From a result, read $j_n$ as the original position of the entry that now stands in position $n$, undo the swap, and continue with the shorter array.

A variant that looks just as natural is wrong, and shows why the proof needs the shrinking range of $j$.

**Algorithm P4.1.71 (the naive shuffle).** The input is an array $a[1..n]$.

```text
for i from 1 to n:
    choose j in {1..n}
    swap a[i] and a[j]
```

There are $n^n$ equally likely choice sequences.

**Example P4.1.72 ($n = 3$).** The $27$ choice sequences give the six rearrangements of $\mathsf{abc}$ with these counts.

| result | $\mathsf{abc}$ | $\mathsf{acb}$ | $\mathsf{bac}$ | $\mathsf{bca}$ | $\mathsf{cab}$ | $\mathsf{cba}$ |
|---|---|---|---|---|---|---|
| count | 4 | 5 | 5 | 5 | 4 | 4 |

The counts add to $27$, and $\frac{27}{6}$ is not an integer, so the six counts cannot all be equal. The probability of the identity arrangement is $\frac{4}{27} \approx 0.148$, not $\frac16 \approx 0.167$, and the probability of $\mathsf{acb}$ is $\frac5{27} \approx 0.185$.

**Example P4.1.73 ($n = 4$).** The $256$ choice sequences give the $24$ rearrangements with counts from $8$ to $15$. A uniform count would be $256 / 24 = 10 \frac23$, which is not an integer, so the counts cannot be equal; the next theorem makes this argument for all $n \ge 3$.

**Theorem P4.1.74 (the naive shuffle is not uniform).** For $n \ge 3$ the naive shuffle does not give each rearrangement the same probability.

The argument is divisibility: equal counts would make $n!$ divide $n^n$, and the factor $n-1$ of $n!$ has nothing in common with $n$.

*Proof.* Suppose all rearrangements had the same probability. Each then has the probability $\frac1{n!}$. It also has the probability $\frac{c}{n^n}$, where $c$ is the number of choice sequences that give it, so $n^n = c \cdot n!$ and $n! \mid n^n$. Let $d = n - 1$. Since $n \ge 3$, $d \ge 2$. The number $d$ divides $n!$, so it divides $n^n$. But $d$ and $n$ have no common divisor larger than $1$, because $\gcd(n - 1, n) = 1$, so $\gcd(d, n^n) = 1$. A number $d \ge 2$ cannot divide $n^n$ and be coprime to it, a contradiction. $\square$

**Example P4.1.75.** For $n = 5$ the count $5^5 = 3125$ is not a multiple of $120$, and $3125 / 120 = 26.04\dots$. For $n = 6$ the count $6^6 = 46656 = 2^6 \cdot 3^6$ is not a multiple of $720$, because it has no factor $5$.

### Proof

Two methods carry the section. To show that a program has a given law, count its choice sequences and compare them with the number of results: a bijection gives a uniform law, and a count that is not a multiple of $n!$ rules it out. To show that a sequential random choice has a given law, multiply the probabilities of the steps and see that the product depends only on the result. The theorem on the selection of a subset below uses the second method.

Selecting a random $k$-subset of $\{1, \dots, n\}$ in one pass needs a different idea, because the choice at step $t$ has to depend on how many items have been taken so far.

**Algorithm P4.1.76 (selection sampling).** The input is $n \ge k \ge 0$. The output is a $k$-subset of $\{1, \dots, n\}$, in increasing order.

```text
m := 0
for t from 1 to n:
    with probability (k - m) / (n - t + 1):
        select t; m := m + 1
```

The probability $\frac{k-m}{n-t+1}$ must lie between $0$ and $1$, and the output must have exactly $k$ items; both follow from an invariant. Let $m$ be the number of items selected before $t$. The invariant is $0 \le k - m \le n - t + 1$ at the start of step $t$. At $t = 1$ it reads $0 \le k \le n$. If $t$ is selected, which has a positive probability only when $k - m \ge 1$, then $k - m$ and $n - t + 1$ both fall by $1$, so the invariant holds at step $t + 1$. If $t$ is not selected, which has a positive probability only when $k - m < n - t + 1$, then $n - t + 1$ falls by $1$ and $k - m$ stays, and the invariant holds again. At the end $t = n + 1$, so $0 \le k - m \le 0$, and exactly $k$ items are selected.

**Theorem P4.1.77 (selection sampling is uniform).** Selection sampling gives each $k$-subset of $\{1, \dots, n\}$ with the probability $1 / \binom nk$.

The idea is that a subset determines the whole run, so its probability is a product of $n$ known factors, and the factors telescope into factorials.

*Proof.* Fix a subset $S$ with $k$ elements. The run that gives $S$ has a fixed state at each step, because $m$ is the number of elements of $S$ below $t$, so the probability of the run is a product of $n$ factors, one for each $t$. For $t \in S$ the factor is $\frac{k - m}{n - t + 1}$, and the values $k - m$ at the $k$ elements of $S$ are $k, k-1, \dots, 1$, so the numerators multiply to $k!$. For $t \notin S$ the factor is $1 - \frac{k - m}{n - t + 1} = \frac{n - t + 1 - k + m}{n - t + 1}$. Let $u$ be the number of elements outside $S$ below $t$. Then $t - 1 = m + u$, and the numerator is $n - k - u$. Over the $n - k$ elements outside $S$, the value of $u$ runs through $0, 1, \dots, n - k - 1$, so the numerators multiply to $(n - k)!$. The denominators $n - t + 1$ for $t = 1, \dots, n$ multiply to $n!$. So $\Pr(S) = \frac{k! (n-k)!}{n!} = 1 / \binom nk$. $\square$

**Example P4.1.78.** Take $n = 5$ and $k = 2$ and the subset $S = \{2, 4\}$. At $t = 1$ ($m = 0$), the item is not selected with probability $1 - \frac25 = \frac35$. At $t = 2$ it is selected with probability $\frac24 = \frac12$. At $t = 3$ ($m = 1$) it is not selected with probability $1 - \frac13 = \frac23$. At $t = 4$ it is selected with probability $\frac12$. At $t = 5$ ($m = 2$) it is not selected with probability $1$. The product is $\frac35 \cdot \frac12 \cdot \frac23 \cdot \frac12 \cdot 1 = \frac{1}{10} = 1 / \binom52$.

**Example P4.1.79.** The factors depend on the subset, but their product does not. For $S = \{1, 2\}$ the item $1$ is selected with probability $\frac25$ and the item $2$ with probability $\frac14$; then $k - m = 0$, so each of the items $3, 4, 5$ is rejected with probability $1$, and the product is $\frac25 \cdot \frac14 = \frac1{10}$ again. The same product $\frac1{10}$ comes out for each of the ten $2$-subsets of $\{1, \dots, 5\}$.

### Examples

**Example P4.1.80 (the input model).** TAOCP Section 1.2.10 analyses an algorithm on all $n!$ arrangements of its input, each with the same weight. In the language of this chapter, the average of a quantity $Q$ is $\frac{1}{n!}\sum_{\sigma \in \mathfrak{S}_n} Q(\sigma)$, which is the finite average of the project over the permutations. For $n = 3$ and $Q$ the number of inversions (pairs $i < j$ with $\sigma_i > \sigma_j$), the six permutations $123, 132, 213, 231, 312, 321$ have $0, 1, 1, 2, 2, 3$ inversions. The sum is $9$ and the average is $\frac96 = \frac32$.

**Example P4.1.81 (a random key for a table).** A table has $m$ slots, and the program chooses a slot by `choose j in {1..m}`. If $m$ is not a power of $2$, a fixed number of random bits cannot give a uniform slot: $s$ fair bits give outcomes with probabilities that are multiples of $2^{-s}$, and $\frac1m$ is one only when $m$ divides $2^s$. Rejection repairs this. For $m = 6$, draw $3$ bits and start again when the value is $6$ or $7$; the value is uniform in $\{0, \dots, 5\}$, so adding $1$ gives a uniform slot, and each round ends with probability $\frac34$.

### Exercises

Exercises 1 and 2 are hand runs of the two shuffles. Exercise 3 repeats the proof of Theorem P4.1.70 for a related shuffle and is the best test of it; Exercise 4 is selection sampling on one subset. Exercises 5 and 6 build uniform choices from fair bits and ask what no program can do. Exercises 7 and 8 use the input model.

1. [10] Run the descending shuffle on $(\mathsf a, \mathsf b, \mathsf c, \mathsf d)$ with the choices $j_4 = 3$, $j_3 = 1$, $j_2 = 2$ and give the array after each step.
2. [M20] Find the counts of the naive shuffle for $n = 3$ by listing all $27$ choice sequences, and find the probability of the identity arrangement.
3. [M20] Prove that the ascending shuffle, with $i$ from $1$ to $n - 1$ and $j$ chosen in $\{i, \dots, n\}$, gives a uniform permutation.
4. [M22] Compute by hand the probability that selection sampling with $n = 5$ and $k = 2$ outputs the subset $\{1, 5\}$.
5. [M22] Three fair bits give a number in $\{0, \dots, 7\}$. A program draws three bits again and again until the number is below $6$, and then outputs it plus $1$. Prove that the output is uniform on $\{1, \dots, 6\}$, and find the expected number of rounds.
6. [M25] Prove that no program that makes at most $s$ random choices of one fair bit each, in any way, can output one of three results with the probability $\frac13$ each.
7. [M22] Prove that the average number of inversions over $\mathfrak{S}_n$ is $\frac{n(n-1)}{4}$, using the reversal of the sequence.
8. [M25] Give each of $n$ items an independent key drawn uniformly from $\{1, \dots, K\}$ and sort the items by key. Prove that among the key assignments with distinct keys, each of the $n!$ orders of the items arises from the same number of assignments. What does this say about the order when the keys are distinct, and how likely is it that two keys are equal?

### Lean

The finite average of the project is the model of this section: a statement about an algorithm on a random permutation is a statement about the average over the permutations of $n$ objects, whose divisor is $n!$. From the generating function, the project also proves the mean and the variance of the number of changes of Algorithm 1.2.10M, which Chapter 4 uses.

Mathlib has the tools for the bijection arguments: equivalent finite types have the same cardinality, and the number of permutations is known. The uniform law of the shuffle has no declaration in the project; a statement would define the shuffle on sequences of choices and prove by the induction above that it is a bijection onto the permutations.

### Notes and history

The descending shuffle is the algorithm of Fisher and Yates (1938) in the form of Durstenfeld (1964), and TAOCP discusses it in Section 3.4.2 under the name Algorithm P. Selection sampling is TAOCP Algorithm 3.4.2S, with the same uniformity theorem. The wrong variant that swaps with an index in the whole range is a well known mistake, and the count of Theorem P4.1.74 is the shortest proof that it is one. The statement that a finite number of fair bits cannot make a uniform choice among three results is Exercise 6 above, and the rejection method of Exercise 5 is the standard answer. The model of a random permutation is also the model of the analyses in TAOCP Chapter 5 on sorting.
