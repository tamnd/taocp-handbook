---
title: The exponential formula
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2, GKP94:7.5]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The exponential formula

### Statement

Many structures fall apart into connected pieces: a graph into its components, a permutation into its cycles, a function into its connected parts. Counting the connected pieces is usually the hard part, and counting all the structures is usually easy, so one wants to get the first from the second. Section 4.2 showed that when a structure is a set of pieces, with the pieces tied to the blocks of a partition of the labels, the exponential generating function of the whole is the exponential of the series of the pieces, under a hypothesis phrased with the smallest label. The exponential formula is the general statement. It allows a weight on each block, and a structure on the set of blocks as a whole, and its proof does not use the smallest label at all.

Everything is stated for sums over the partitions of $\{1, \dots, n\}$. A *partition* of this set is a set of non-empty disjoint subsets, the *blocks*, with union the whole set; for $n = 0$ the only partition is the empty one, with no blocks. The weights lie in a commutative ring that contains the rational numbers, for instance the numbers themselves, or polynomials with rational coefficients in some variables. Every rule for series that Chapters 1 to 4 prove by operating on coefficients with sums, products and division by integers holds in such a ring, and the proofs below use nothing else.

**Definition P3.9.38 (a sum over partitions).** Let $a_1, a_2, \dots$ and $b_0, b_1, \dots$ be elements of such a ring. For $n \ge 0$ let
$$f_n = \sum_{\pi}\, b_{|\pi|}\prod_{P \in \pi}a_{|P|},$$
where the sum runs over the partitions $\pi$ of $\{1, \dots, n\}$, $|\pi|$ is the number of blocks and $|P|$ the number of elements of the block $P$. The empty product is $1$, so $f_0 = b_0$.

Lean: no statement in the project (not yet stated).

The weight $a_j$ belongs to a block of size $j$, and the weight $b_k$ belongs to the partition as a whole, according to how many blocks it has. When $a_j$ counts the connected structures on a $j$-set, the sum counts the structures made of connected pieces; $b_k$ is the number of structures on the set of the $k$ pieces.

**Example P3.9.39.** Take $a_j = 1$ for all $j$ and $b_k = 1$. Then $f_n$ is the number of partitions of an $n$-set, the Bell number, and $f_3 = 5$ as the partitions of $\{1,2,3\}$ are $\{123\}$, three of the form $\{ij\}\{k\}$, and $\{1\}\{2\}\{3\}$.

**Example P3.9.40.** Take $a_j = (j-1)!$ and $b_k = 1$. A block of size $j$ has $(j-1)!$ cyclic arrangements, so $f_n$ counts the permutations of an $n$-set, by the partition into the supports of their cycles, and $f_n = n!$. For $n = 3$ the partition $\{123\}$ gives $2$, the three partitions $\{ij\}\{k\}$ give $1$ each, and $\{1\}\{2\}\{3\}$ gives $1$, so $2 + 3 + 1 = 6$.

**Theorem P3.9.41 (the exponential formula).** With the notation above let $A(z) = \sum_{j \ge 1}a_jz^j/j!$ and $F(z) = \sum_{n \ge 0}f_nz^n/n!$. Then
$$F(z) = \sum_{k \ge 0}b_k\,\frac{A(z)^k}{k!}.$$
In particular, if every $b_k = 1$, then $F = e^{A}$.

Lean: no statement in the project (not yet stated).

The series $\sum b_kA^k/k!$ is the composition $B(A(z))$ with $B(w) = \sum b_kw^k/k!$, the exponential generating function of the $b_k$; so the theorem says that the exponential generating function of a structure of the kind "connected pieces, arranged by a structure on the set of pieces" is the composition of the two exponential generating functions. For $b_k \equiv 1$ the pieces are not arranged at all, and the composition is the exponential.

**Example P3.9.42.** For the Bell numbers, $A = e^z - 1$ and $F = e^{e^z - 1}$, as in Section 4.1.

**Example P3.9.43.** For permutations, $A = \sum_{j \ge 1}z^j/j = \ln\frac1{1-z}$ and $F = e^A = \frac1{1-z}$, whose coefficients are $n!/n! = 1$, so $f_n = n!$ again. For $b_k = k!$ and $a_j = 1$ the sum counts the ordered partitions, a sequence of blocks, and $F = \sum_kA^k = \frac1{1-A} = \frac{1}{2 - e^z}$, the series of ordered set partitions from Chapter 4.

In the language of labelled classes, the theorem reads as follows. Let $\mathcal A$ be a labelled class of connected structures with no structure on the empty set, and let $\mathcal F$ be a class in which each structure on $S$ is, in exactly one way, a partition of $S$ together with a structure of $\mathcal A$ on each block. Then $\widehat F = e^{\widehat A}$, and the structures with exactly $k$ blocks have the series $\widehat A^k/k!$. This is the statement of Section 4.2 without its hypothesis on the smallest label, and it is the form used below for graphs and for permutations.

The theorem has an inverse reading. If the series $F$ of all the structures is known, then $A = \ln F$ is the series of the connected ones, and its coefficients follow from a recurrence.

**Theorem P3.9.44 (connected pieces from the whole).** Let $f_0 = 1$ and $F = e^{A}$ with $A(0) = 0$. Then for $n \ge 1$
$$f_n = \sum_{k=1}^n\binom{n-1}{k-1}a_kf_{n-k}, \qquad a_n = f_n - \sum_{k=1}^{n-1}\binom{n-1}{k-1}a_kf_{n-k}.$$
In particular $A$ is determined by $F$: $a_n$ depends on $f_1, \dots, f_n$ only.

Lean: no statement in the project (not yet stated).

The recurrence says that the block of the label $n$ has some size $k$, that its other $k - 1$ labels are chosen among the $n - 1$ labels in $\binom{n-1}{k-1}$ ways, and that the rest is an arbitrary structure on the remaining $n - k$ labels. It is the method of the first block with the block of the last label in place of the first.

**Example P3.9.45.** For the Bell numbers, $a_k = 1$ and $f_n = \sum_{k=1}^n\binom{n-1}{k-1}f_{n-k}$. Then $f_5 = f_4 + 4f_3 + 6f_2 + 4f_1 + f_0 = 15 + 20 + 12 + 4 + 1 = 52$, and $f_6 = 52 + 5\cdot15 + 10\cdot5 + 10\cdot2 + 5\cdot1 + 1 = 203$.

**Example P3.9.46.** The second formula recovers the connected graphs from all graphs. On $1$, $2$ and $3$ labels there are $f_1 = 1$, $f_2 = 2$ and $f_3 = 8$ graphs. The second formula gives $a_1 = 1$, $a_2 = 2 - \binom10a_1f_1 = 2 - 1 = 1$ and $a_3 = 8 - \binom20a_1f_2 - \binom21a_2f_1 = 8 - 2 - 2 = 4$. These are the numbers of connected graphs: the single vertex, the single edge, and the three paths and the triangle.

Graphs are the classic case: all graphs are trivial to count, one choice per pair of vertices, and the connected ones are not.

**Theorem P3.9.47 (connected graphs).** Let $g_n = 2^{\binom n2}$ be the number of graphs on $\{1, \dots, n\}$ and $c_n$ the number of connected ones. Then $\sum g_nz^n/n! = \exp\bigl(\sum_{n \ge 1}c_nz^n/n!\bigr)$, and
$$c_n = g_n - \sum_{k=1}^{n-1}\binom{n-1}{k-1}c_k\,g_{n-k}.$$
The values for $n = 1, \dots, 8$ are $1, 1, 4, 38, 728, 26704, 1866256, 251548592$.

Lean: no statement in the project (not yet stated).

The ratio $c_n/g_n$ is $1, \frac12, \frac12, \frac{38}{64}, \frac{728}{1024}$ for $n = 1, \dots, 5$.

**Example P3.9.48.** For $n = 4$: $g_4 = 64$, and
$$c_4 = 64 - \binom30c_1g_3 - \binom31c_2g_2 - \binom32c_3g_1 = 64 - 8 - 6 - 12 = 38.$$
The $26$ graphs that are removed are the disconnected ones: $8$ in which vertex $4$ is isolated, $6$ in which its component is a single edge, and $12$ in which its component has three vertices and is connected.

**Example P3.9.49.** The weights may be polynomials. Give a graph the weight $y^e$ with $e$ its number of edges, so that all graphs on $n$ labels have the weight $(1+y)^{\binom n2}$, and let $c_n(y)$ be the polynomial of the connected ones. The same recurrence holds, with $g_n = (1+y)^{\binom n2}$. With $c_1 = 1$ and $c_2 = y$, it gives $c_3 = g_3 - c_1g_2 - 2c_2g_1 = (1 + 3y + 3y^2 + y^3) - (1+y) - 2y = 3y^2 + y^3$, the three paths and the triangle. The coefficient of $y^3$ in $c_4(y)$ is $16$, the number of trees on $4$ labels, because a connected graph on $4$ vertices with $3$ edges is a tree.

Permutations also fall into pieces, the cycles, and the sizes of the cycles can be tracked.

**Theorem P3.9.50 (permutations by cycle type).** Let $u_1, u_2, \dots$ be variables, and give a permutation $\sigma$ the weight $\prod u_{\ell}$ over its cycles of length $\ell$. Then
$$\sum_{n \ge 0}\frac{z^n}{n!}\sum_{\sigma \in S_n}\prod_{\text{cycles of }\sigma}u_{\ell} = \exp\Bigl(\sum_{j \ge 1}u_j\frac{z^j}j\Bigr).$$
Consequently, for $c_1, c_2, \dots \ge 0$ with $\sum jc_j = n$, the number of permutations of $\{1, \dots, n\}$ with exactly $c_j$ cycles of length $j$ for each $j$ is
$$\frac{n!}{\prod_j j^{c_j}\,c_j!}.$$

Lean: no statement in the project (not yet stated). Mathlib has `Equiv.Perm.card_of_cycleType` for the count by cycle type.

Putting all $u_j = 1$ recovers $\frac1{1-z}$. Putting $u_j = u$ for all $j$ marks the number of cycles. Putting $u_j = 1$ for $j$ in a set $J$ and $u_j = 0$ otherwise counts the permutations all of whose cycles have lengths in $J$.

**Example P3.9.51.** The number of permutations of $\{1, \dots, 6\}$ with two fixed points and two $2$-cycles is $\frac{720}{(1^2\,2!)(2^2\,2!)} = \frac{720}{2\cdot8} = 45$: choose the $2$ fixed points in $15$ ways, and pair up the other four in $3$ ways.

**Example P3.9.52.** For $u_j = u$ the series is $\exp\bigl(u\ln\frac1{1-z}\bigr) = (1-z)^{-u}$, whose coefficient of $z^n$ is $\binom{u+n-1}{n} = \frac{u(u+1)\cdots(u+n-1)}{n!}$. So the number $s(n,k)$ of permutations of $n$ points with $k$ cycles has the polynomial $\sum_ks(n,k)u^k = u(u+1)\cdots(u+n-1)$. For $n = 4$ the product is $u^4 + 6u^3 + 11u^2 + 6u$, so there are $6$ permutations with $3$ cycles, $11$ with $2$ cycles and $6$ with $1$.

### Proof

The idea of the proof of the exponential formula is that a partition with $k$ blocks is the same as an ordered list of $k$ disjoint blocks, up to the order, and ordered lists are counted by the product rule of series.

*Proof of the exponential formula.* Group the sum for $f_n$ by the number $k$ of blocks:
$$f_n = \sum_{k \ge 0}b_k\,w_{n,k}, \qquad w_{n,k} = \sum_{|\pi| = k}\ \prod_{P \in \pi}a_{|P|}.$$
Only $k \le n$ occurs, and for $n \ge 1$ also $k \ge 1$. Let $L_{n,k}$ be the set of ordered lists $(P_1, \dots, P_k)$ of non-empty disjoint subsets of $\{1, \dots, n\}$ with union $\{1, \dots, n\}$. A partition with $k$ blocks gives exactly $k!$ lists, because its blocks are distinct and can be put in order in $k!$ ways, and every list comes from one partition. So
$$k!\,w_{n,k} = \sum_{(P_1,\dots,P_k) \in L_{n,k}}\ \prod_{i=1}^ka_{|P_i|}.$$
The number of lists with $|P_i| = j_i$ for each $i$ is the multinomial coefficient $\frac{n!}{j_1!\cdots j_k!}$, with $j_i \ge 1$ and $j_1 + \cdots + j_k = n$. Hence
$$k!\,w_{n,k} = n!\sum_{\substack{j_1+\cdots+j_k = n\\ j_i \ge 1}}\ \prod_{i=1}^k\frac{a_{j_i}}{j_i!} = n!\,[z^n]\,A(z)^k.$$
Therefore $w_{n,k} = n!\,[z^n]\,A^k/k!$, also for $k = 0$ and $n = 0$, where both sides are $1$ if $n = 0$ and $0$ if $n \ge 1$. Then
$$\frac{f_n}{n!} = \sum_kb_k\,[z^n]\frac{A^k}{k!} = [z^n]\sum_kb_k\frac{A^k}{k!},$$
and the sum on the right is a series because $A^k$ has order at least $k$. For $b_k = 1$ the sum is $\sum A^k/k! = e^A$. $\square$

*Proof of the theorem on connected pieces.* Since $F = e^A$, the rule for the derivative of an exponential series gives $F' = A'F$. Compare the coefficients of $z^{n-1}$, with $n \ge 1$. On the left, $[z^{n-1}]F' = f_n/(n-1)!$. On the right, $A' = \sum_{k \ge 1}a_kz^{k-1}/(k-1)!$, so
$$[z^{n-1}]A'F = \sum_{k=1}^n\frac{a_k}{(k-1)!}\cdot\frac{f_{n-k}}{(n-k)!}.$$
Multiply by $(n-1)!$ and use $\frac{(n-1)!}{(k-1)!\,(n-k)!} = \binom{n-1}{k-1}$ to get the first formula. The term $k = n$ is $a_nf_0 = a_n$, and moving the other terms to the left gives the second. $\square$

*Proof of the theorem on connected graphs.* A graph on $\{1, \dots, n\}$ is the same as a partition of the vertex set into the vertex sets of its components, together with a connected graph on each. This is the structure of the theorem with $a_j = c_j$ and $b_k = 1$, so $f_n$ is the number of graphs, $g_n$, and the exponential formula applies. The recurrence is the second formula of the previous theorem with $f_n = g_n$. The values come from the recurrence. $\square$

The weighted form holds because the exponential formula and the recurrence hold in the ring $\mathbb Q[y]$, where the weight of a graph is the power $y^e$: the weight of a graph is the product of the weights of its components, and the total weight on a vertex set of size $n$ is $(1+y)^{\binom n2}$.

*Proof of the theorem on permutations.* Every permutation of $\{1, \dots, n\}$ is determined by the partition of the set into the supports of its cycles and a cyclic arrangement of each block; a block of size $j$ has $(j-1)!$ cyclic arrangements, and the cycles have length $j$. So $\sum_{\sigma\in S_n}\prod u_\ell$ is the sum of the theorem with $a_j = (j-1)!\,u_j$ and $b_k = 1$, and then $A = \sum_ju_j(j-1)!z^j/j! = \sum_ju_jz^j/j$.

For the count, expand $F = \sum_kA^k/k!$ by the multinomial theorem. The power $A^k$ is a sum over the numbers $c_j \ge 0$ with $\sum c_j = k$ of $\frac{k!}{\prod c_j!}\prod_j(u_jz^j/j)^{c_j}$, so the coefficient of $\prod u_j^{c_j}$ in $A^k/k!$ is $\prod_jz^{jc_j}/(j^{c_j}c_j!)$. Then $F$ has the coefficient $z^n/\prod(j^{c_j}c_j!)$ at $\prod u_j^{c_j}$ when $\sum jc_j = n$. On the other side the coefficient of $\prod u_j^{c_j}$ in $\sum_{\sigma}\prod u_\ell$ is the number of permutations with $c_j$ cycles of length $j$. Multiply by $n!$. $\square$

### Examples

Restricting the cycle lengths to a set $J$ turns the theorem into a closed series for many classical families of permutations.

The permutations with no fixed point, the derangements, have $J = \{2, 3, \dots\}$ and the series $\exp\bigl(\ln\frac1{1-z} - z\bigr) = \frac{e^{-z}}{1-z}$ of Section 4.1. The permutations with all cycles of odd length have $J = \{1, 3, 5, \dots\}$ and $\sum_{j\text{ odd}}z^j/j = \frac12\ln\frac{1+z}{1-z}$, so the series is $\sqrt{(1+z)/(1-z)}$. Its coefficients times $n!$ are $1, 1, 1, 3, 9, 45, 225, 1575, 11025$ for $n = 0, \dots, 8$. For $n = 4$ these are the identity and the eight $3$-cycles, $1 + 8 = 9$; for $n = 3$ they are the identity and the two $3$-cycles, $3$.

The permutations whose order divides $2$ are the involutions of Section 4.2, with $J = \{1, 2\}$ and the series $e^{z + z^2/2}$. The same step with $J = \{1, 3\}$ gives the permutations with $\sigma^3 = \mathrm{id}$, with the series $e^{z + z^3/3}$ (Exercise 5).

The weights $b_k$ have their best use when the pieces themselves are arranged. A function from $\{1, \dots, n\}$ to itself is a set of connected pieces, and a connected piece has a single cycle in its graph, with a rooted tree attached at each vertex of the cycle. The cycle is a cyclic arrangement of $k$ rooted trees, and a cyclic arrangement of $k$ objects has $(k-1)!$ ways, so the exponential formula with $a_j = r_j$ and $b_k = (k-1)!$ gives the series $\sum_k(k-1)!R^k/k! = \ln\frac1{1-R}$ of the connected functions. A second use, with $b_k = 1$ and the connected functions as pieces, gives $\exp\bigl(\ln\frac1{1-R}\bigr) = \frac1{1-R}$ for all functions. This is the series of Section 9.2, and it explains why $n^n$ is also the number of sequences of rooted trees. For $n = 3$ the connected functions have the series $R + \frac12R^2 + \frac13R^3$ with $R = z + z^2 + \frac32z^3 + \cdots$, whose coefficient of $z^3$ is $\frac32 + 1 + \frac13 = \frac{17}6$, so there are $17$ connected functions on $3$ points.

### Exercises

Exercises 1 to 3 are routine uses of the recurrence and of the series by number of components. Exercises 4 to 6 and 10 use the theorem on permutations, with weights in three different ways. Exercises 7 to 9 combine the exponential formula with the counts of trees of Section 9.2, and they are the ones to try after the proofs of the section have been read: Exercise 7 builds all forests from the trees, and Exercise 9 builds all functions from connected ones.

1. [10] Use the recurrence for the Bell numbers to compute $B_7$ from $B_0, \dots, B_6 = 1, 1, 2, 5, 15, 52, 203$.
2. [M20] Compute $c_5$ from the recurrence for the connected graphs, using $c_1, \dots, c_4 = 1, 1, 4, 38$.
3. [M20] Show that the number of graphs on $\{1, \dots, n\}$ with exactly $k$ components has the series $C(z)^k/k!$, where $C = \sum c_nz^n/n!$. For $n = 4$ find the numbers for $k = 1, 2, 3, 4$ by this and check that they add to $64$.
4. [M22] Show that the series of the permutations whose cycles all have even length is $(1 - z^2)^{-1/2}$, and that the number of them for $n = 2m$ is $\bigl(1 \cdot 3 \cdots (2m-1)\bigr)^2$ and for odd $n$ is $0$. Check $n = 4$ by listing the cycle types.
5. [M22] Show that the number $f_n$ of permutations of $\{1, \dots, n\}$ with $\sigma^3 = \mathrm{id}$ satisfies $f_{n+1} = f_n + n(n-1)f_{n-2}$, and compute $f_6$ by this and by the cycle types.
6. [M25] Prove that $\sum_k s(n,k)u^k = u(u+1)\cdots(u+n-1)$, where $s(n,k)$ is the number of permutations of $n$ points with $k$ cycles. Compute $s(5,2)$ from the product.
7. [M25] The series of all labelled forests (unrooted) is $\exp(U)$, where $U = R - R^2/2$ is the series of trees from Exercise 4 of Section 9.2. Find a recurrence for the number $\varphi_n$ of forests on $n$ labels, and compute $\varphi_1, \dots, \varphi_4$, which should be $1, 2, 7, 38$.
8. [M25] Use the weighted form to find $c_4(y)$, the polynomial in $y$ that counts the connected graphs on $4$ vertices by their number of edges, and explain the coefficient of $y^3$.
9. [M30] Show that the series of the connected functions is $\ln\frac1{1-R}$ by the argument in the text, and compute the numbers of connected functions on $1, 2, 3, 4$ points; the numbers should be $1, 3, 17, 142$.
10. [M20] For $n \ge 2$ show that exactly half the permutations of $\{1, \dots, n\}$ have an even number of cycles, by setting $u = -1$ in the polynomial of Exercise 6.

### Lean

The Lean project has no statement of the exponential formula or of the sums over set partitions. Mathlib has the exponential series `PowerSeries.exp` and the count of permutations of a given cycle type, `Equiv.Perm.card_of_cycleType`, which lists only the cycles of length at least $2$. The count of connected graphs is not stated in the project.

### Notes and history

The recurrence for the connected graphs is due to Gilbert, who published the counts in 1956. The passage from the series of all structures to the series of the connected ones by a logarithm is the same in many fields; in statistical mechanics it is the cluster expansion.

The exponential formula needs labels. For unlabelled structures, two components can be isomorphic, and a set of such components is counted once, not $k!$ times, so the factor $1/k!$ in $A^k/k!$ is wrong. The correction is the subject of Chapter 10, on Pólya counting. For the labelled case the formula and its proof are the ones of this section; Section 4.2 gave the special case in which the structure is chosen by the block of the smallest label, and the proof here is by the product rule alone, which is why it allows the structure $b_k$ on the set of blocks.
