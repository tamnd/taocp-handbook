---
title: Counting labelled structures
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2, GKP94:7.5]
requires: [P3.1, P3.2, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Counting labelled structures

### Statement

The product of exponential series is a binomial convolution. This section turns that fact into a method: describe a structure as built from smaller structures on disjoint label sets, and the series of the whole follows from the series of the parts. First the objects need a definition.

**Definition P3.4.21 (labelled class).** A *labelled class* $\mathcal A$ gives, for each finite set $S$ of labels, a finite set $\mathcal A[S]$ of structures built on $S$. A bijection $S \to T$ must carry the structures on $S$ to the structures on $T$, one to one. So $|\mathcal A[S]|$ depends on $|S|$ only. Write $a_n = |\mathcal A[S]|$ for $|S| = n$. The exponential generating function of $\mathcal A$ is the series $\widehat A(z) = \sum a_n z^n/n!$ of the sequence $\langle a_n \rangle$.

Lean: no statement in the project (not yet stated).

The size of a structure is the number of its labels, and the labels are only names of atoms. A structure may use the labels in any way, but it must not depend on the names: renaming the atoms gives another structure of the same kind. That is why the counts depend on $n$ only.

**Example P3.4.22.** Let $\mathcal W_3[S]$ be the set of functions from $S$ to $\{a, b, c\}$, the words with one letter for each label. A relabelling carries a function $f$ on $S$ to $f \circ \beta^{-1}$ on $T$. Here $a_n = 3^n$, and $\widehat W_3 = e^{3z}$.

**Example P3.4.23.** Three classes serve as building blocks. Let $\mathcal L[S]$ be the set of linear orders of $S$, written as lists that contain each label once. Here $a_n = n!$ and $\widehat L = 1/(1-z)$. The class $\mathcal Z$ with $\mathcal Z[S] = \{*\}$ for $|S| = 1$ and $\mathcal Z[S] = \emptyset$ otherwise has $\widehat Z = z$. The class $\mathcal E$ with one structure on each $S$ has $\widehat E = e^z$.

**Theorem P3.4.24 (the labelled product).** Let $\mathcal A$ and $\mathcal B$ be labelled classes. Let $(\mathcal A \star \mathcal B)[S]$ be the set of triples $(S_1, \alpha, \beta)$ where $S_1 \subseteq S$, $\alpha \in \mathcal A[S_1]$ and $\beta \in \mathcal B[S \setminus S_1]$. Then $\mathcal A \star \mathcal B$ is a labelled class, and its series is $\widehat A \widehat B$.

Lean: no statement in the project (not yet stated). The rule for the series is `TAOCP.S1_2_9.eq11` (proved in the Lean project).

This is the product rule of Section 4.1 with its combinatorial reading: the sum over $k$ counts the ways to choose the $k$ labels of the first part.

**Example P3.4.25.** Let $\mathcal A = \mathcal Z$ and $\mathcal B = \mathcal L$. A structure of $\mathcal Z \star \mathcal L$ on $S$ is an element $x \in S$ with a linear order of the other labels. The series is $z/(1-z)$, and the count is $n\,(n-1)! = n!$ for $n \ge 1$ and $0$ for $n = 0$.

**Example P3.4.26.** Let $\mathcal A = \mathcal B = \mathcal E$. A structure on $S$ is a set $S_1$ with its complement, that is, a subset of $S$. The count is $2^n$, and the series is $e^z e^z = e^{2z}$.

**Theorem P3.4.27 (words with conditions on the letters).** Let $K_1, \dots, K_m$ be sets of natural numbers. The number $w_n$ of words of length $n$ over an alphabet of $m$ letters, in which letter $i$ occurs a number of times that is in $K_i$, has the series
$$\widehat W(z) = \prod_{i=1}^{m} \Bigl(\sum_{k \in K_i} \frac{z^k}{k!}\Bigr).$$

Lean: no statement in the project (not yet stated).

A word of length $n$ is a function from the $n$ positions to the alphabet. The positions with letter $i$ form a set $S_i$; these sets are disjoint and their union is the set of all positions. Only the size $|S_i|$ matters for the count, so the structure "the set $S_i$ with $|S_i| \in K_i$" has the series $\sum_{k\in K_i} z^k/k!$.

**Example P3.4.28.** Words over $\{a, b, c\}$ in which each letter occurs an even number of times. Here $K_i$ is the set of even numbers, the factor is $\cosh z$, and $\widehat W = \cosh^3 z = \frac18(e^{3z} + 3e^{z} + 3e^{-z} + e^{-3z})$. So $w_n = \frac18(3^n + 3 + 3(-1)^n + (-3)^n)$. This is $0$ for odd $n$ and $(3^n + 3)/4$ for even $n$. The values are $1, 0, 3, 0, 21, 0, 183$. For $n = 2$ the words are $aa$, $bb$ and $cc$.

**Example P3.4.29.** A condition may be an inequality. Count words of length $n$ over $\{a, b, c\}$ with at most one $a$ and at least one $b$. The factors are $1 + z$ for $a$, $e^z - 1$ for $b$ and $e^z$ for $c$. So $\widehat W = (1+z)(e^{2z} - e^z)$, and $w_n = 2^n - 1 + n(2^{n-1} - 1)$. For $n = 3$: $7 + 3 \cdot 3 = 16$. The list: the words with no $a$ have letters from $\{b, c\}$ with at least one $b$, $2^3 - 1 = 7$; the words with one $a$ have $3$ places for the $a$ and a word of length $2$ over $\{b, c\}$ with a $b$, $3 \cdot 3 = 9$.

**Corollary P3.4.30 (surjections).** The number of functions from an $n$-element set onto an $m$-element set is
$$\sum_{j=0}^{m} (-1)^{m-j}\binom mj j^n,$$
and its series in $n$ is $(e^z - 1)^m$.

Lean: no statement in the project. Mathlib has the identity $x^n = \sum_k {n \brace k}\,x^{\underline k}$ as `Nat.pow_eq_sum_stirlingSecond_mul_descFactorial`, which is related to this count but is not the count of onto functions itself (not yet stated for surjections).

**Example P3.4.31.** Onto functions from a $4$-set to a $3$-set: $3^4 - 3\cdot 2^4 + 3\cdot 1 - 0 = 81 - 48 + 3 = 36$. A second count confirms it: the block sizes of the fibres are $2, 1, 1$ in some order, with $3$ choices for the large fibre and $4!/(2!\,1!\,1!) = 12$ words, which gives $36$.

**Example P3.4.32.** Onto functions from a $5$-set to a $3$-set: $243 - 3 \cdot 32 + 3 = 150$. By the fibre sizes: the shape $3,1,1$ gives $3 \cdot 20 = 60$ and the shape $2,2,1$ gives $3 \cdot 30 = 90$.

Sets of structures, such as partitions, raise a difficulty that words do not: the pieces come in no order. The smallest label removes it by naming one piece.

**Theorem P3.4.33 (the method of the first block).** Let $\mathcal A$ be a labelled class with $a_0 = 0$. Let $\mathcal F$ be a labelled class such that each structure on a non-empty set $S$ is made in exactly one way of a set $T \subseteq S$ that contains the smallest label of $S$, a structure of $\mathcal A$ on $T$, and a structure of $\mathcal F$ on $S \setminus T$, and that each such triple gives a structure. Let $f_0 = 1$. Then
$$f_{n+1} = \sum_{k=0}^{n} \binom nk a_{k+1} f_{n-k}, \qquad \widehat F\,' = \widehat A\,' \widehat F, \qquad \widehat F = e^{\widehat A}.$$

Lean: no statement in the project (not yet stated). The exponential of a series is `PowerSeries.exp` composed with the series, and the project has no statement of the composition (not yet stated).

A structure of $\mathcal F$ is a set of blocks, each with a structure of $\mathcal A$. The smallest label picks out one block without any choice, and that removes the question of the order of the blocks. Chapter 5 states the same fact as the set construction.

**Example P3.4.34 (the Bell numbers).** Let $\mathcal A = \mathcal E - \{\emptyset\}$, the class with one structure on every non-empty set. Then $\widehat A = e^z - 1$, and $\mathcal F$ is the class of the partitions of a set. The theorem gives $\widehat F = e^{e^z - 1}$ again, and the recurrence $B_{n+1} = \sum_k \binom nk B_{n-k}$ (the same as in Section 4.1 with $k \to n - k$).

**Example P3.4.35 (involutions).** An *involution* is a permutation $\sigma$ with $\sigma\sigma = \mathrm{id}$. Its cycles have length $1$ or $2$. The class $\mathcal A$ has one structure on a $1$-set and one on a $2$-set, and none on other sets. So $\widehat A = z + z^2/2$ and the series of the number $I_n$ of involutions is $e^{z + z^2/2}$. The recurrence $\widehat F\,' = (1 + z)\widehat F$ gives $I_{n+1} = I_n + n I_{n-1}$. The values are $1, 1, 2, 4, 10, 26, 76, 232, 764$. For $n = 4$ there are $1$ identity, $6$ transpositions and $3$ products of two transpositions, and $1 + 6 + 3 = 10$.

When the pieces come in order, the first piece is simply the first of the sequence.

**Theorem P3.4.36 (ordered blocks).** Let $\mathcal A$ be a labelled class with $a_0 = 0$. Let $\mathcal F$ be the class of the finite sequences of structures of $\mathcal A$ on disjoint label sets whose union is $S$. Then $f_0 = 1$ and
$$f_n = \sum_{k=1}^{n} \binom nk a_k f_{n-k}, \qquad \widehat F = \frac{1}{1 - \widehat A}.$$

Lean: no statement in the project (not yet stated).

**Example P3.4.37 (ordered partitions).** Take $\widehat A = e^z - 1$. The sequences of non-empty blocks of a set partition are the *ordered partitions*, and their series is $1/(2 - e^z)$. The numbers are $1, 1, 3, 13, 75, 541, 4683$. Check of $f_3$: $\binom31 f_2 + \binom32 f_1 + \binom33 f_0 = 3\cdot 3 + 3 \cdot 1 + 1 = 13$.

**Example P3.4.38 (blocks of even size).** Take $\widehat A = \cosh z - 1$. The ordered partitions of an $n$-set into blocks of even size have the series $1/(2 - \cosh z)$, with the values $1, 0, 1, 0, 7, 0, 121, 0, 3907$. For $n = 4$: one block of size $4$, and two blocks of size $2$ in $\binom42 = 6$ ways, so $7$.

### Proof

The labelled product is a count by the size of the first part. Relabelling a triple $(S_1, \alpha, \beta)$ by a bijection $\gamma : S \to T$ gives $(\gamma(S_1), \gamma\alpha, \gamma\beta)$, so the product is a labelled class. The number of triples with $|S_1| = k$ is $\binom nk a_k b_{n-k}$, since $S_1$ is chosen in $\binom nk$ ways. Summing over $k$ gives $\sum_k \binom nk a_k b_{n-k}$, the coefficient of the product of Section 4.1. $\square$

For words, the idea is to see a word as an ordered list of disjoint position sets, one for each letter, and to apply the labelled product once for each letter. A word of length $n$ on the position set $S$ is the same as an ordered list $(S_1, \dots, S_m)$ of disjoint sets with union $S$, where $S_i$ is the set of positions of letter $i$. By induction on $m$, with the labelled product, the series of the lists with $|S_i| \in K_i$ is the product of the series of the classes "the set $S_i$ with $|S_i| \in K_i$", and each one of them has $a_k = [k \in K_i]$. $\square$

A word over $m$ letters that uses every letter is a function onto the alphabet. Take $K_i = \{1, 2, 3, \dots\}$, and then the series is $(e^z - 1)^m$. Expand by the binomial theorem: $(e^z - 1)^m = \sum_j \binom mj (-1)^{m-j} e^{jz}$, and $n!\,[z^n]\,e^{jz} = j^n$. $\square$

The method of the first block turns the decomposition into a recurrence, and the recurrence into a differential equation that $e^{\widehat A}$ solves. Split a structure on $S_{n+1} = \{1, \dots, n+1\}$ by the block $T$ that contains $1$. If $T$ has $k+1$ elements, the $k$ elements besides $1$ are chosen in $\binom nk$ ways. This gives $a_{k+1}$ choices for the structure on $T$, and $f_{n-k}$ for the rest. By the hypothesis each structure is formed once. In series, $\widehat F\,'$ has the coefficient $f_{n+1}/n!$ at $z^n$. The product $\widehat A\,' \widehat F$ is the series of $\sum_k \binom nk a_{k+1} f_{n-k}$ by the product rule. Now let $E = e^{\widehat A}$. By Theorem P3.2.28, $E' = \widehat A\,' E$, and $E(0) = 1$ since $a_0 = 0$. The recurrence determines $f_{n+1}$ from $f_0, \dots, f_n$, so $\widehat F = E$. $\square$

For ordered blocks the same count works with the first block of the sequence in place of the block of the smallest label. Split a structure on $S_n$ at its first block $T$ with $|T| = k \ge 1$. The $k$ labels of $T$ are chosen in $\binom nk$ ways, then $a_k$ for the structure on $T$, then $f_{n-k}$ for the rest. This gives the recurrence, and in series it says $\widehat F = 1 + \widehat A\widehat F$ since the coefficient of $z^n/n!$ in $\widehat A\widehat F$ is $\sum_{k \ge 1}\binom nk a_k f_{n-k}$ (the term $k = 0$ is $0$). Then $(1 - \widehat A)\widehat F = 1$, and $1 - \widehat A$ has constant term $1$, so it is invertible. $\square$

### Examples

**Example P3.4.39 (involutions by the product of series).** The series $e^{z + z^2/2} = e^z e^{z^2/2}$ is a product, and the product rule gives $I_n = \sum_k \binom{n}{2k}\frac{(2k)!}{2^k k!}$, since $e^{z^2/2}$ is the series of the sequence that is $(2k)!/(2^kk!)$ at $n = 2k$ and $0$ at odd $n$. The number $(2k)!/(2^k k!) = 1 \cdot 3 \cdot 5 \cdots (2k - 1)$ is the number of ways to pair up $2k$ labels. For $n = 5$: $1 + \binom52 \cdot 1 + \binom54 \cdot 3 = 1 + 10 + 15 = 26$.

**Example P3.4.40 (blocks of size $1$ or $3$).** Partitions of an $n$-set into blocks of size $1$ or $3$ have the series $e^{z + z^3/6}$. The block of the last label has size $1$, or size $3$ with $\binom{n}{2}$ choices of the other two labels, so $f_{n+1} = f_n + \binom n2 f_{n-2}$. The values are $1, 1, 1, 2, 5, 11, 31, 106$. For $n = 4$: $f_5 = f_4 + \binom42 f_2 = 5 + 6 = 11$.

### Exercises

Exercises 1, 2 and 7 apply the word theorem and the surjection formula, each checked by listing or by fibre shapes. Exercises 3, 4 and 8 use the first-block method for involutions and for partitions with restricted block sizes, and 5, 6 and 9 concern ordered blocks and onto functions.

1. [M20] Words of length $n$ over $\{a, b, c, d\}$ have the letter $a$ an odd number of times and the letter $b$ an even number of times. Find the series, show that the count is $4^{n-1}$ for $n \ge 1$, and check $n = 2$ by listing the words.
2. [M20] Find the number of onto functions from a $6$-set to a $4$-set by the formula of the corollary, and by the shapes of the fibres.
3. [M22] Find $I_6$ by the recurrence $I_{n+1} = I_n + nI_{n-1}$ and by counting the involutions of $6$ points by the number of transpositions.
4. [M22] Find the series of the partitions of an $n$-set into blocks of size at least $2$. Check $n = 6$ by the shapes of the partitions.
5. [M22] Prove that the number $F_n$ of ordered partitions satisfies $F_n = \sum_{k=1}^{n}\binom nk F_{n-k}$ and compute $F_4$ and $F_5$.
6. [M24] Compute the number of ordered partitions of a $6$-set into blocks of even size by a recurrence, and check it with the series $1/(2 - \cosh z)$.
7. [M25] Words of length $n$ over a four-letter alphabet have the first letter an even number of times and the second letter at least once. Find the closed form of the count and check $n = 3$ by listing.
8. [M25] Partitions of an $n$-set into blocks of size $1$ or $4$. Find a recurrence, and compute the count for $n = 7$ by the recurrence and by the shapes.
9. [M22] Let $s(n, m)$ be the number of onto functions from an $n$-set to an $m$-set. Prove that $s(n+1, m) = m\,(s(n, m) + s(n, m-1))$ and check $s(5, 3)$.

### Lean

The project does not state labelled classes, the labelled product or the first-block theorem; it proves only the product rule for the series, the algebra behind the product. Mathlib provides the exponential series, its law of exponents and the Stirling identity for powers, but no count of onto functions or of involutions.

### Notes and history

TAOCP Section 1.2.9 gives the exponential series for the Stirling numbers, and Section 4.3 of this chapter proves it. The method of the first block is the reason why the exponential of a series appears whenever a structure is a set of connected pieces. Chapter 9 proves the general form under the name of the exponential formula.

The involution numbers $1, 1, 2, 4, 10, 26, 76, \dots$ are the numbers of the standard Young tableaux with $n$ cells, and TAOCP Section 5.1.4 proves this with a bijection. The ordered partitions are sometimes called the Fubini numbers.
