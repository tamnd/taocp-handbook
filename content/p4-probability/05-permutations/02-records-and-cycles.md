---
title: Records and cycles
follows: "1.3.3"
sources: [GKP94, SeFl13, Knu97]
reads_with: [SeFl13:7.3, SeFl13:7.4, GKP94:8.2]
requires: [P2.8, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Records and cycles

### Statement

Two statistics of a permutation have appeared with the same answer. Chapter 4 found that the number of left-to-right maxima has the series $\frac{z(z+1)\cdots(z+n-1)}{n!}$, with the Stirling numbers of the first kind as coefficients (Theorem P4.4.31), and Section 8.2 of P2 found that the same numbers count the permutations with a given number of cycles (Definition P2.8.15). The coincidence has a reason: there is a way of rewriting a permutation, cycle by cycle, into another permutation, such that each cycle of the first becomes one left-to-right maximum of the second. This section proves it, uses it to carry the law of the maxima over to the cycles, and then studies the cycles on their own: the length of the cycle that contains a given element, and the expected number of cycles of each length.

**Definition P4.5.21 (left-to-right maximum and cycle).** In a permutation $w = w_1 \cdots w_n$ of $\{1, \dots, n\}$ a position $i$ is a left-to-right maximum when $w_i > w_k$ for all $k < i$; the first position always is one. A permutation $\sigma$ also acts as the map $i \mapsto \sigma(i) = \sigma_i$, and its cycle through $a$ is the list $a, \sigma(a), \sigma(\sigma(a)), \dots$ up to the first return to $a$ (Definition P2.8.12). The length of a cycle is its number of elements.

**Example P4.5.22 (maxima).** The permutation $w = 3\,1\,6\,7\,4\,5\,2$ has the left-to-right maxima $3, 6, 7$ at the positions $1, 3, 4$. The permutation $5\,2\,6\,1\,7\,3\,4$ has the maxima $5, 6, 7$.

**Example P4.5.23 (cycles).** The permutation $\sigma = 3\,7\,1\,5\,2\,6\,4$ sends $1 \to 3 \to 1$, $2 \to 7 \to 4 \to 5 \to 2$, and $6 \to 6$, so its cycles are $(1\ 3)$, $(2\ 7\ 4\ 5)$ and $(6)$, of the lengths $2, 4, 1$. The identity of $\{1, \dots, n\}$ has $n$ cycles, and the permutation $2\,3 \cdots n\,1$ has one.

A cycle can be written starting at any of its elements. Choosing the largest element as the start makes the list canonical, and ordering the cycles by their starts makes the whole word canonical.

**Theorem P4.5.24 (the fundamental correspondence).** Let $\sigma$ be a permutation of $\{1, \dots, n\}$. Write each cycle of $\sigma$ with its largest element first, put the cycles in increasing order of these largest elements, and remove the brackets. The result is a permutation $\Phi(\sigma) = w_1 \cdots w_n$. The map $\Phi$ is a bijection of the permutations of $\{1, \dots, n\}$ onto themselves, and the left-to-right maxima of $\Phi(\sigma)$ are exactly the first elements of the cycles. So the number of cycles of $\sigma$ is the number of left-to-right maxima of $\Phi(\sigma)$.

Lean: no statement in the project (not yet stated).

The map reads the cycles of $\sigma$ left to right, and a cycle that starts with its largest element and follows a cycle whose first element is smaller opens a new record; every later element of that cycle is smaller than its first, so it is not a record. The inverse cuts the word before each record.

*Proof.* Consider the word $w = \Phi(\sigma)$, which lists all elements once, so it is a permutation. The first element of the $t$-th cycle is the largest element of that cycle and exceeds the first elements of the earlier cycles, which are the largest elements of those cycles; it also exceeds every other element of the earlier cycles, each of which is at most its own cycle's largest element. So a first element of a cycle is larger than everything before it, which makes it a left-to-right maximum. Every other element of a cycle is smaller than the first element of its own cycle, which stands before it, so it is not a left-to-right maximum. Hence the maxima of $w$ are exactly the cycle starts, and their number is the number of cycles of $\sigma$.

Now the inverse. Given a permutation $w$, cut it before each of its left-to-right maxima. The pieces $B_1, B_2, \dots$ are consecutive blocks, and each starts with the largest element of the block, because a block runs from one maximum to the position before the next, and no element of it exceeds the maximum that opens it. Let $\tau$ be the permutation that sends each element of a block to the next element of the same block, and the last element to the first. Its cycles are the blocks, each starting with its largest element, and the blocks are in increasing order of their first elements, since each opening element is a record. So $\Phi(\tau) = w$. Conversely, applying the cutting to $\Phi(\sigma)$ recovers exactly the cycles of $\sigma$, because the cuts are at the cycle starts that were shown to be the maxima, so the cutting returns $\sigma$. The two constructions are inverse to each other, and $\Phi$ is a bijection. $\square$

**Example P4.5.25 (one run).** For $\sigma = 3\,7\,1\,5\,2\,6\,4$ the cycles with their largest element first are $(3\ 1)$, $(7\ 4\ 5\ 2)$ and $(6)$. In increasing order of the first elements they read $(3\ 1)(6)(7\ 4\ 5\ 2)$, and $\Phi(\sigma) = 3\,1\,6\,7\,4\,5\,2$. Its left-to-right maxima are $3, 6, 7$, three of them, as many as the cycles of $\sigma$.

**Example P4.5.26 (backwards).** Take $w = 5\,2\,6\,1\,7\,3\,4$ and cut before the maxima $5, 6, 7$: $(5\ 2)(6\ 1)(7\ 3\ 4)$. Read as cycles, this is the permutation with $5 \to 2 \to 5$, $6 \to 1 \to 6$ and $7 \to 3 \to 4 \to 7$, which is $\sigma = 6\,5\,4\,7\,2\,1\,3$. Applying $\Phi$ to it, the cycles are $(5\ 2)$, $(6\ 1)$ and $(7\ 3\ 4)$ with the largest element first, already in order, and the word is $w$ again.

The correspondence gives the law of the cycles at once.

**Theorem P4.5.27 (the number of cycles).** Let $C_n$ be the number of cycles of a uniform permutation of $\{1, \dots, n\}$. Then
$$\Pr(C_n = k) = \frac{1}{n!} {n \brack k}, \qquad G_{C_n}(z) = \prod_{m=1}^{n} \frac{z + m - 1}{m}.$$
The mean is $H_n$ and the variance is $H_n - H_n^{(2)}$.

Lean: Mathlib has the Stirling numbers of the first kind as `Nat.stirlingFirst`; the law of the number of cycles is not stated in the project.

The correspondence says that the number of cycles of a uniform permutation has the law of the number of left-to-right maxima, because $\Phi$ is a bijection and so sends the uniform measure to the uniform measure. Everything then rests on the law that Chapter 4 proved.

*Proof.* For each $k$ the bijection $\Phi$ maps the permutations with $k$ cycles onto the permutations with $k$ left-to-right maxima, so $C_n$ and the number $L_n$ of left-to-right maxima of a uniform permutation have the same law. By Theorem P4.4.31, $G_{L_n}(z) = \prod_{m=1}^n \frac{z + m - 1}{m}$, the mean is $H_n$ and the variance is $H_n - H_n^{(2)}$; the proof there writes $L_n$ as a sum of independent indicators $J_m$ with $\Pr(J_m = 1) = \frac1m$, so the mean is $\sum_m \frac1m$ and the variance is $\sum_m \frac1m(1 - \frac1m)$. The coefficient of $z^k$ in the series is $\frac1{n!}$ times the coefficient of $z^k$ in $z(z+1) \cdots (z + n - 1)$, which is ${n \brack k}$ by Theorem P2.8.19. $\square$

**Example P4.5.28 (five keys).** For $n = 5$ the numbers of permutations with $1, \dots, 5$ cycles are $24, 50, 35, 10, 1$, and the mean $H_5 = \frac{137}{60}$ is $\frac{24 + 100 + 105 + 40 + 5}{120} = \frac{274}{120}$. The variance is $H_5 - H_5^{(2)} = \frac{137}{60} - \frac{5269}{3600} = \frac{2951}{3600}$.

**Example P4.5.29 (a parity).** For $n = 4$ the counts $6, 11, 6, 1$ for $1, 2, 3, 4$ cycles show that $11 + 1 = 12$ permutations have an even number of cycles and $6 + 6 = 12$ an odd number. The series explains it: $G_{C_n}(-1) = \prod_m \frac{m-2}{m}$ contains the factor $0$ for $m = 2$, as soon as $n \ge 2$, and $G(-1)$ is $\Pr(C_n \text{ even}) - \Pr(C_n \text{ odd})$ (Theorem P4.4.16). So for every $n \ge 2$ exactly half of the permutations have an even number of cycles.

The number of cycles says little about their shape, so the next question is where a given element lies.

**Theorem P4.5.30 (the cycle of an element).** Let $\sigma$ be a uniform permutation of $\{1, \dots, n\}$ and $a$ an element. The length of the cycle that contains $a$ is uniform on $\{1, \dots, n\}$. In particular the probability that $a$ is a fixed point is $\frac1n$.

Lean: no statement in the project (not yet stated).

The proof counts the permutations in which the cycle of $a$ has length $\ell$ by describing the cycle element by element.

*Proof.* Take $a = 1$; for another element the proof is the same after renaming. A cycle of length $\ell$ through $1$ is the list $1, x_2, \dots, x_\ell$ with $x_{i+1} = \sigma(x_i)$ and $\sigma(x_\ell) = 1$. The list is an ordered choice of $\ell - 1$ distinct elements from the $n - 1$ other elements, so there are $(n-1)(n-2) \cdots (n - \ell + 1)$ lists. Each list fixes $\sigma$ on its $\ell$ elements, and the rest of $\sigma$ is an arbitrary permutation of the other $n - \ell$ elements, which gives $(n - \ell)!$ choices. The number of permutations is therefore $(n-1)(n-2) \cdots (n-\ell+1) \cdot (n - \ell)! = (n-1)!$, the same for every $\ell$ from $1$ to $n$. As the $n$ values of $\ell$ share the $n!$ permutations, each has probability $\frac{(n-1)!}{n!} = \frac1n$. $\square$

**Example P4.5.31 (n = 4).** The permutations of $\{1,2,3,4\}$ in which the cycle of $1$ has length $\ell$ number $3! = 6$ for each $\ell = 1, 2, 3, 4$. For $\ell = 2$ they are the choices of the partner of $1$ (three of them), times the two ways to arrange the other two elements, which is $6$.

**Example P4.5.32 (two elements in one cycle).** The probability that $1$ and $2$ lie in the same cycle is $\frac12$ for every $n \ge 2$. Given that the cycle of $1$ has length $\ell$, the other $\ell - 1$ members are a uniform subset of the other $n - 1$ elements (by the symmetry of the count above), so $2$ is among them with probability $\frac{\ell - 1}{n-1}$. Then $\sum_\ell \frac1n \cdot \frac{\ell - 1}{n - 1} = \frac{1}{n(n-1)} \cdot \frac{n(n-1)}{2} = \frac12$. For $n = 6$ a list of the $720$ permutations puts $360$ of them in this class.

The theorem counts cycles through one element, and summing over elements counts cycles of a given length.

**Theorem P4.5.33 (cycles of a given length).** Let $c_\ell$ be the number of cycles of length $\ell$ of a uniform permutation of $\{1, \dots, n\}$. For $1 \le \ell \le n$, $\mathrm{E}[c_\ell] = \frac1\ell$. Hence $\mathrm{E}[C_n] = \sum_{\ell=1}^n \frac1\ell = H_n$, which is the mean found above. If $\ell > \frac n2$, there is at most one cycle of length $\ell$, and $\Pr(c_\ell = 1) = \frac1\ell$.

Lean: no statement in the project (not yet stated).

*Proof.* Let $N_\ell$ be the number of elements that lie in a cycle of length $\ell$, so that $N_\ell = \ell c_\ell$. For each element $a$ the probability that the cycle of $a$ has length $\ell$ is $\frac1n$ by the last theorem, so $\mathrm{E}[N_\ell] = n \cdot \frac1n = 1$ by linearity of the mean (Theorem P4.3.23), and $\mathrm{E}[c_\ell] = \frac{1}{\ell}\mathrm{E}[N_\ell] = \frac1\ell$. Since $C_n = \sum_{\ell=1}^{n} c_\ell$, linearity gives $\mathrm{E}[C_n] = H_n$. When $\ell > \frac n2$, two disjoint cycles of length $\ell$ would need $2\ell > n$ elements, so $c_\ell \in \{0, 1\}$ and $\mathrm{E}[c_\ell] = \Pr(c_\ell = 1)$. $\square$

**Example P4.5.34 (fixed points).** For $\ell = 1$ the theorem gives $\mathrm{E}[c_1] = 1$, the mean number of fixed points found in Example P4.3.25, and it shows that the mean is $1$ for every $n$, not only for large ones. For $n = 5$ and $\ell = 3$ the probability that there is a $3$-cycle is $\frac13$: there are $\binom53 \cdot 2 = 20$ ways to choose the cycle, and $2$ ways to arrange the other two elements, so $40$ of the $120$ permutations.

**Example P4.5.35 (rearranging an array in place).** To apply a permutation to an array without a second array, follow each cycle once with one saved element, and skip fixed points. The extra work is one save per cycle of length at least $2$, so its mean is $\mathrm{E}[C_n - c_1] = H_n - 1$. For $n = 1000$ this is about $6.49$: a thousand elements are rearranged with about six and a half extra saves.

### Proof

The correspondence $\Phi$ scrambles a permutation, and it does not preserve its cycles as a structure, but it carries one statistic to another, and that is all that is wanted. In general a bijection of the permutations on itself that turns a statistic $X$ into a statistic $Y$ proves that the two have the same law. The proofs of the laws of $L_n$, of $C_n$ and, in Section 5.1, of the number of inversions each used a different bijection, and in each case the point of the bijection was the same: it replaced the permutation by a coding in which the statistic is simple. The cycle of an element, in contrast, was studied directly by counting.

### Examples

**Example P4.5.36 (a bijection for fixed points).** A fixed point of $\sigma$ is a cycle of length $1$, so in $\Phi(\sigma)$ it is a left-to-right maximum that is immediately followed by another left-to-right maximum, or that ends the word. For $\sigma = 2\,5\,3\,1\,4\,6$ with the cycles $(1\ 2\ 5\ 4)$, $(3)$ and $(6)$, the image is $3\,5\,4\,1\,2\,6$, with maxima $3, 5, 6$; the maximum $3$ is followed by the maximum $5$, and $6$ ends the word, so there are two fixed points, as there are.

**Example P4.5.37 (the law for six keys).** The product $\frac{z(z+1)(z+2)(z+3)(z+4)(z+5)}{720}$ has the numerator $z^6 + 15z^5 + 85z^4 + 225z^3 + 274z^2 + 120z$, so the permutations of six keys with $1, \dots, 6$ cycles number $120, 274, 225, 85, 15, 1$. The even counts $274 + 85 + 1 = 360$ and the odd counts $120 + 225 + 15 = 360$ are equal, as the parity example says.

### Exercises

Exercises 1 and 2 are done by hand from the definitions. Exercises 3 and 4 use the theorems on the cycle of an element and on cycles of a given length, and Exercise 5 reads fixed points in the image of $\Phi$. Exercise 6 asks for a direct proof of the law of $C_n$ that needs no correspondence, and Exercise 7 shows what the theorem on cycles of a given length does not give.

1. [10] Find $\Phi(\sigma)$ for $\sigma = 2\,5\,3\,1\,4\,6$, and find the permutation $\sigma$ with $\Phi(\sigma) = 4\,2\,7\,1\,5\,3\,6$.
2. [M15] Prove from the series that the number of permutations of $\{1, \dots, n\}$ with one cycle is $(n-1)!$, and that the number with $n - 1$ cycles is $\binom n2$. Find a direct argument for each.
3. [M20] Prove that the probability that $1$, $2$ and $3$ all lie in one cycle is $\frac13$ for $n \ge 3$, and check it for $n = 4$ by listing.
4. [M20] Prove that for $\ell > \frac n2$ the number of permutations of $\{1, \dots, n\}$ that have a cycle of length $\ell$ is $\frac{n!}{\ell}$, and find the number of permutations of $\{1, \dots, 7\}$ that have a cycle of length $4$.
5. [M20] Prove that the number of fixed points of $\sigma$ is the number of left-to-right maxima of $\Phi(\sigma)$ that are followed immediately by another maximum or end the word. Check it for the $24$ permutations of four keys, or for the six permutations of three.
6. [M30] Prove directly that $\Pr(C_n = k) = \frac1n \Pr(C_{n-1} = k - 1) + \frac{n-1}{n} \Pr(C_{n-1} = k)$ by inserting the element $n$ into a permutation of $\{1, \dots, n-1\}$, either as a fixed point or after one of the $n - 1$ elements in its cycle. Deduce the series $\prod \frac{z + m - 1}{m}$ and that $C_n$ is a sum of independent indicators with probabilities $1, \frac12, \dots, \frac1n$.
7. [M25] Find the variance of $c_\ell$ for $\ell > \frac n2$. Show that $c_1$ and $c_2$ are not independent for $n = 3$, by listing the six permutations and their values of $(c_1, c_2)$.
8. [M15] Find the mean and the variance of the number of cycles of a permutation of ten keys, as exact fractions, and the mean number of cycles of length at least two.

### Lean

Mathlib has the Stirling numbers of the first kind and the recurrence that defines them, and a type of permutations with cycle types. The project has the series, the mean and the variance of the number of changes of the maximum in Algorithm 1.2.10M, which is one less than the number of left-to-right maxima. The correspondence $\Phi$, the law of the number of cycles, the law of the length of the cycle of an element and the mean number of cycles of a given length are not stated in the project, so the proofs above are the only proofs of them here.

### Notes and history

The correspondence between cycles and records is due to Foata, and it is often called the fundamental transformation. The uniform law of the length of the cycle of an element is classical. TAOCP Section 1.3.3 uses the cycles of a permutation in the analysis of algorithms that rearrange an array in place, and Section 1.2.10 uses the left-to-right maxima. The text follows `SeFl13` Sections 7.3 and 7.4, with own examples.
