---
title: The Prüfer code and the formula of Cayley
follows: "2.3.4.4"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:4]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The Prüfer code and the formula of Cayley

### Statement

How many trees are there on the vertex set $\{1, \dots, n\}$? The vertices carry names, so two trees with the same shape and different names are different trees. For $n = 3$ there are $3$: the path with the middle vertex $1$, $2$ or $3$. For $n = 4$ there are $16$, for $n = 5$ there are $125$. The pattern is $n^{n-2}$, and this section proves it by a code that turns a tree into a word of $n - 2$ letters and back, so that trees can be counted as words.

The code strips the tree one leaf at a time and records, at each step, the neighbour of the leaf that goes. The neighbour is what the word remembers, because the leaf itself is determined by the rule of taking the smallest.

**Definition P8.2.41 (Prüfer code).** Let $T$ be a tree on the vertices $\{1, \dots, n\}$ with $n \ge 2$. Its *Prüfer code* is the word $w_1 w_2 \cdots w_{n-2}$ built as follows. For $i = 1, \dots, n - 2$ take the leaf of the current tree with the smallest label, let $w_i$ be its neighbour, and delete the leaf. After $n - 2$ steps two vertices and one edge are left, and the code does not record them.

Lean: not yet defined in Mathlib.

**Example P8.2.42.** The tree $T$ of Section 2.1 has the edges $14, 24, 34, 45, 56, 67, 68$. The code is computed as follows.

| step | smallest leaf | neighbour written | tree left |
|---|---|---|---|
| 1 | 1 | 4 | vertices 2 to 8 |
| 2 | 2 | 4 | vertices 3 to 8 |
| 3 | 3 | 4 | vertices 4 to 8 |
| 4 | 4 | 5 | vertices 5 to 8 |
| 5 | 5 | 6 | vertices 6, 7, 8 |
| 6 | 7 | 6 | vertices 6, 8 |

The code is $4, 4, 4, 5, 6, 6$. The two vertices that remain, $6$ and $8$, form the last edge. Note that $4$ was a leaf by step $4$, since its three leaf neighbours were gone, and so it was deleted then.

**Example P8.2.43.** Computing the code of all $16$ trees on $\{1, 2, 3, 4\}$ gives each of the $16$ words of length $2$ over $\{1, 2, 3, 4\}$ exactly once, which is the theorem below for $n = 4$. The table lists each word with its tree.

| code | edges | code | edges |
|---|---|---|---|
| 11 | 12, 13, 14 | 31 | 13, 14, 23 |
| 12 | 12, 13, 24 | 32 | 13, 23, 24 |
| 13 | 12, 13, 34 | 33 | 13, 23, 34 |
| 14 | 12, 14, 34 | 34 | 13, 24, 34 |
| 21 | 12, 14, 23 | 41 | 13, 14, 24 |
| 22 | 12, 23, 24 | 42 | 14, 23, 24 |
| 23 | 12, 23, 34 | 43 | 14, 23, 34 |
| 24 | 12, 24, 34 | 44 | 14, 24, 34 |

The four words $11, 22, 33, 44$ give the four stars, and the other $12$ words give paths.

To decode a word one must know which vertices were leaves at the start, and the code tells this by the number of occurrences of each vertex.

**Lemma P8.2.44 (degrees from the code).** In the Prüfer code of a tree $T$ on $\{1, \dots, n\}$ each vertex $v$ occurs $d(v) - 1$ times. So the leaves are the vertices that do not occur.

Lean: not yet stated in Mathlib.

*Proof.* Each time $v$ is written, one of its edges goes, and all its edges but the last go this way. Each edge of $T$ is removed in one of the steps, as the edge of the deleted leaf, or it is the last edge. Consider a vertex $v$. If $v$ is deleted at step $i$, it is a leaf at that time. Its other edges went in earlier steps, and in each of them $v$ was the neighbour that was written. After step $i$ the vertex $v$ is gone and is not written again. So $v$ occurs $d(v) - 1$ times. If $v$ is not deleted in the steps $1, \dots, n - 2$, then it is one of the two vertices that remain, and its last edge is the final edge. Its other $d(v) - 1$ edges went earlier, with $v$ written each time. $\square$

**Example P8.2.45.** In Example P8.2.42 the code $4, 4, 4, 5, 6, 6$ has $4$ three times, $5$ once, $6$ twice. The degrees of $T$ are $d(4) = 4$, $d(5) = 2$, $d(6) = 3$, and all other vertices have degree $1$.

**Example P8.2.46.** In the path $1, 2, 3, 4$ the code is $2, 3$. The vertices $1$ and $4$ do not occur, and $2$ and $3$, of degree $2$, occur once.

The lemma is what lets the code be undone, which is the main claim.

**Theorem P8.2.47 (Prüfer).** For $n \ge 2$ the Prüfer code is a bijection from the trees on $\{1, \dots, n\}$ onto the words of length $n - 2$ over $\{1, \dots, n\}$.

Lean: not yet stated in Mathlib.

*Proof.* The smallest vertex missing from the word must be the first leaf deleted, so it decides the first edge and leaves a problem with one vertex fewer. Hence the proof is an induction on $n$, for any vertex set $V$ of $n$ integers. For $n = 2$ there is one tree and one empty word. Let $n \ge 3$ and let $w = w_1 \cdots w_{n-2}$ be a word over $V$. Let $\ell$ be the smallest element of $V$ that does not occur in $w$. It exists, since $w$ has $n - 2 < n$ letters.

First, there is at most one tree. Let $T$ be a tree with code $w$. By Lemma P8.2.44 the leaves of $T$ are the vertices that do not occur in $w$, so $\ell$ is the smallest leaf, and the first step deletes $\ell$ and writes $w_1$. So $\ell w_1$ is an edge of $T$, and $w_2 \cdots w_{n-2}$ is the code of the tree $T - \ell$ on $V \setminus \{\ell\}$. By induction there is at most one such tree, so $T$ is determined.

Second, there is at least one tree. The word $w_2 \cdots w_{n-2}$ is a word over $V \setminus \{\ell\}$, since $\ell$ does not occur in $w$. By induction it is the code of a tree $T'$ on $V \setminus \{\ell\}$. Let $T = T' + \ell w_1$, a tree on $V$. By Lemma P8.2.44 the leaves of $T'$ are the vertices of $V \setminus \{\ell\}$ that do not occur in $w_2 \cdots w_{n-2}$. The leaves of $T$ are $\ell$ and the leaves of $T'$ other than $w_1$, which are the vertices of $V$ that do not occur in $w$. So the smallest leaf of $T$ is $\ell$, the first step of the code deletes it and writes $w_1$, and the rest of the code is the code of $T'$, that is $w_2 \cdots w_{n-2}$. So $T$ has the code $w$. $\square$

The proof is an algorithm for the inverse, which keeps a table of the degrees.

**Algorithm D (decode).** Input: a word $w_1 \cdots w_{n-2}$ over $\{1, \dots, n\}$. Output: the tree.

D1. Put $c(v) = 1 + $ the number of occurrences of $v$ in $w$, for all $v$.

D2. For $i = 1, \dots, n - 2$: let $\ell$ be the smallest vertex with $c(\ell) = 1$. Output the edge $\ell w_i$. Put $c(\ell) = 0$ and decrease $c(w_i)$ by $1$.

D3. Two vertices have $c = 1$. Output the edge between them.

**Example P8.2.48.** Decode $3, 3, 1, 5, 5, 2$ with $n = 8$. The counts are $c(1) = 2$, $c(2) = 2$, $c(3) = 3$, $c(5) = 3$, and $1$ for $4, 6, 7, 8$.

| step | smallest vertex with $c = 1$ | edge | new counts |
|---|---|---|---|
| 1 | 4 | 4 3 | $c(3) = 2$ |
| 2 | 6 | 6 3 | $c(3) = 1$ |
| 3 | 3 | 3 1 | $c(1) = 1$ |
| 4 | 1 | 1 5 | $c(5) = 2$ |
| 5 | 7 | 7 5 | $c(5) = 1$ |
| 6 | 5 | 5 2 | $c(2) = 1$ |

At the end $c(2) = c(8) = 1$ and the last edge is $28$. The tree has the edges $34, 36, 13, 15, 57, 25, 28$. Encoding this tree again gives $3, 3, 1, 5, 5, 2$.

Algorithm D takes $O(n^2)$ steps if each smallest vertex is searched from the start. A single pointer $p$ that moves up gives $O(n)$: when the decrease makes $c(w_i) = 1$ for a vertex $w_i < p$, that vertex is smaller than all other vertices with $c = 1$, since the vertices below $p$ with $c = 1$ were used already, so it is the next vertex taken without a search. The same trick makes the encoding take $O(n)$ steps.

Since the code is a bijection, counting trees is counting words.

**Corollary P8.2.49 (Cayley).** The number of trees on $n$ labelled vertices is $n^{n-2}$ for $n \ge 2$.

Lean: not yet stated in Mathlib.

*Proof.* There are $n^{n-2}$ words of length $n - 2$ over an alphabet of $n$ letters. $\square$

The lemma on degrees refines the count: trees with prescribed degrees correspond to words with prescribed letter counts.

**Corollary P8.2.50 (trees with given degrees).** Let $d_1, \dots, d_n \ge 1$ with $\sum d_i = 2n - 2$. The number of trees on $\{1, \dots, n\}$ in which vertex $i$ has degree $d_i$ is $\dfrac{(n-2)!}{(d_1 - 1)! \cdots (d_n - 1)!}$.

Lean: not yet stated in Mathlib.

*Proof.* By Lemma P8.2.44 and Theorem P8.2.47 the trees correspond to the words in which $i$ occurs $d_i - 1$ times. The sum of the exponents is $n - 2$, so the number of words is the multinomial coefficient. $\square$

**Example P8.2.51.** For $n = 6$ and the degrees $(3, 2, 2, 1, 1, 1)$ the count is $4! / (2!\, 1!\, 1!) = 12$. Among the $1296$ trees on six vertices, exactly $12$ have these degrees. For the star at vertex $1$, $d = (n - 1, 1, \dots, 1)$ and the count is $(n-2)!/(n-2)! = 1$.

**Example P8.2.52.** As a check on $5^3$, sum the counts of Corollary P8.2.50 over the three shapes of tree on $5$ labelled vertices. The degrees of the path, in some order, are $(2, 2, 2, 1, 1)$ with count $3!/(1!\,1!\,1!) = 6$ for each of the $\binom{5}{2} = 10$ choices of the leaves, which gives $60$. The star gives $5$. The degrees $(3, 2, 1, 1, 1)$ have count $3!/(2!\,1!) = 3$ for each of the $5 \cdot 4 = 20$ choices of the places of $3$ and $2$, which gives $60$. The total is $60 + 5 + 60 = 125 = 5^3$.

### Proof

Corollary P8.2.50 can be packed into a single polynomial that records the degrees of all vertices at once.

**Corollary P8.2.53 (the tree polynomial).** Over all trees $T$ on $\{1, \dots, n\}$,
$$\sum_T \prod_{v} x_v^{d_T(v)} = x_1 x_2 \cdots x_n\,(x_1 + x_2 + \cdots + x_n)^{n-2}.$$

Lean: not yet stated in Mathlib.

*Proof.* By the lemma the monomial of $T$ is $x_1 \cdots x_n$ times the monomial $x_{w_1} \cdots x_{w_{n-2}}$ of its code, and the codes are all words. The sum over all words of $x_{w_1} \cdots x_{w_{n-2}}$ is $(x_1 + \cdots + x_n)^{n-2}$. $\square$

**Example P8.2.54.** For $n = 3$ the right side is $x_1 x_2 x_3 (x_1 + x_2 + x_3)$. The three trees are the paths with the middle vertex $v$, with the monomials $x_v^2 x_a x_b$. The sum of the three is the right side.

**Example P8.2.55.** Put all $x_v = 1$ in the corollary: the number of trees is $n^{n-2}$ again. Put $x_1 = x$ and the others $1$: the polynomial of the degree of vertex $1$ is $x (x + n - 1)^{n-2}$. For $n = 4$ this is $x(x + 3)^2 = x^3 + 6x^2 + 9x$: one tree with $\deg 1 = 3$, six with degree $2$ and nine with degree $1$.

### Examples

Two more counts follow from the bijection, one by restricting the word and one by symmetry.

**Example P8.2.56.** The trees on $\{1, \dots, n\}$ in which vertex $1$ is a leaf correspond to the words over $\{2, \dots, n\}$, so there are $(n-1)^{n-2}$ of them. For $n = 5$ this is $64$, and listing the $125$ trees confirms that $64$ of them have vertex $1$ as a leaf.

**Example P8.2.57.** Each tree has $n - 1$ edges and there are $\binom{n}{2}$ possible edges, all equivalent by symmetry. So each edge is in $(n-1) n^{n-2} / \binom{n}{2} = 2 n^{n-3}$ trees. For $n = 5$ this is $50$ and for $n = 6$ it is $432$, and listing the trees confirms both.

### Exercises

Exercises 1 and 2 run the code and its inverse by hand. Exercises 3 to 5 read leaves and degrees off the code. Exercises 6 to 9 apply the formula to edges, forests, isomorphism classes and rooted trees.

1. [10] Find the Prüfer code of the tree on $\{1, \dots, 7\}$ with the edges $12, 23, 34, 45, 56, 67$.
2. [10] Find the tree on $\{1, \dots, 7\}$ with the code $4, 4, 2, 6, 6$.
3. [M15] Which trees have a code in which all letters are equal? Which have a code in which all letters are different?
4. [M20] Show that the number of trees on $\{1, \dots, n\}$ in which vertex $1$ is a leaf is $(n-1)^{n-2}$, and that the number in which vertices $1$ and $2$ are both leaves is $(n-2)^{n-2}$. For $n = 4$ check the second number against the list in Example P8.2.43.
5. [M22] Show that the number of trees on $\{1, \dots, n\}$ in which vertex $1$ has degree $k$ is $\binom{n-2}{k-1} (n-1)^{n-k-1}$. Check that these numbers sum to $n^{n-2}$ for $n = 5$.
6. [M25] Show that the number of spanning trees of $K_n$ that contain a fixed edge is $2 n^{n-3}$, by counting pairs of an edge and a tree that contains it.
7. [M25] A *rooted forest* with roots $1, \dots, k$ is a forest on $\{1, \dots, n\}$ with $k$ trees, each containing exactly one of $1, \dots, k$. Show that the number of such forests is $k\, n^{n-k-1}$. Hint: join a new vertex $0$ to the roots.
8. [M20] Let $T$ be a tree on $n$ vertices. Show that the number of trees on $\{1, \dots, n\}$ that are isomorphic to $T$ is $n!/|\mathrm{Aut}(T)|$, where $\mathrm{Aut}(T)$ is the group of automorphisms. Use this to count the labelled paths and stars, and check that the three shapes of Example P8.2.52 give $125$.
9. [M15] A *rooted tree* on $\{1, \dots, n\}$ is a tree together with a chosen vertex, the root. Show that there are $n^{n-1}$ rooted trees, and give the number for $n = 4$.

### Lean

Mathlib has neither the formula of Cayley nor the Prüfer code, so the bijection, the correctness of Algorithm D and the refinements have no formal counterpart yet.

### Notes and history

Cayley stated the count $n^{n-2}$ in 1889, after Borchardt proved it in 1860 by a determinant. Prüfer gave the code in 1918, and it gives a short proof of the formula. The refinement with the degrees is old too. Many proofs are known, by codes, by bijections with functions, and by the matrix-tree theorem of Section 2.4. TAOCP Section 2.3.4.4 counts trees by generating functions, and Section 7.2.1.6 generates trees. `BoMu08` Chapter 4 treats trees and their counts.
