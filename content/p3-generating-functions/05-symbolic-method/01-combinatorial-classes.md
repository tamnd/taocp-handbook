---
title: Combinatorial classes and their constructions
sources: [GKP94, Knu97, FlSe09]
reads_with: [GKP94:7.5, GKP94:7.6]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Combinatorial classes and their constructions

### Statement

Every counting argument of the last four chapters had the same two parts: a description of the objects as built from smaller objects, and a translation of the description into a statement about series. Chapter 1 translated a pair into a product and a list into $1/(1-A)$; Chapter 4 translated a pair of structures on disjoint sets of labels into the product of exponential series. To see what the translations have in common, the objects have to be given a name and a size, and the ways of building have to be listed; the translations themselves can then be proved once for all, in Section 5.2.

The objects need nothing but a size and a finiteness condition, which is the weighted set of Section 1.3 under a name that suits constructions.

**Definition P3.5.1 (combinatorial class).** A *combinatorial class* is a set $\mathcal A$ of objects with a *size* $|x| \in \{0, 1, 2, \dots\}$ for each object $x$, such that for each $n$ only finitely many objects have size $n$. Write $\mathcal A_n$ for the set of objects of size $n$ and $a_n = |\mathcal A_n|$. The sequence $\langle a_n \rangle$ is the *counting sequence* and
$$A(z) = \sum_{n \ge 0} a_n z^n = \sum_{x \in \mathcal A} z^{|x|}$$
is the *generating function* of $\mathcal A$.

Lean: no statement in the project (not yet stated). The series is `PowerSeries.mk a` for the counting sequence `a`.

A calligraphic letter names the class and the same capital letter in italics names its series. The finiteness condition is what makes $a_n$ a number; without it the sum $\sum z^{|x|}$ has no meaning.

**Example P3.5.2.** The binary strings, with the size of a string equal to its length, form a class with $a_n = 2^n$ and $A(z) = 1/(1-2z)$. The same set with the size equal to the number of ones is not a class, since the single size $0$ is shared by all the strings $0, 00, 000, \dots$.

**Example P3.5.3.** The finite sets of positive integers, with the size of a set equal to the sum of its elements, form a class: a set of size $n$ has all its elements in $\{1, \dots, n\}$, so there are finitely many. The sets of size $n$ are the partitions of $n$ into distinct parts, and $a_n = 1, 1, 1, 2, 2, 3, 4, 5$ for $n = 0, \dots, 7$. For instance $a_6 = 4$ counts $\{6\}$, $\{1, 5\}$, $\{2, 4\}$ and $\{1, 2, 3\}$.

Counting does not care what the objects are, only how many there are of each size. That suggests a notion of equality for classes, and it also shows that the notion says less than it seems to.

**Definition P3.5.4 (isomorphism).** Two classes $\mathcal A$ and $\mathcal B$ are *isomorphic*, written $\mathcal A \cong \mathcal B$, if there is a bijection $\mathcal A \to \mathcal B$ that preserves the size.

Lean: no statement in the project (not yet stated).

**Example P3.5.5.** Cut a composition of $n$ at its partial sums. The composition $(2, 1, 3)$ of $6$ has the partial sums $2, 3$ before the end, and it corresponds to the set $\{2, 3\} \subseteq \{1, \dots, 5\}$. This is a bijection between the compositions of $n$ and the subsets of $\{1, \dots, n-1\}$, and it is size preserving if the subsets of $\{1, \dots, n-1\}$ are given the size $n$. Hence the compositions of $n$ number $2^{n-1}$.

**Example P3.5.6.** The class $\mathcal Z \times \mathrm{Seq}(\mathcal Z + \mathcal Z)$, an atom followed by a binary word, is isomorphic to the class of the nonempty binary words that begin with the letter $\mathsf a$: send $(\ast, w)$ to $\mathsf a w$. Both have $2^{n-1}$ objects of size $n \ge 1$.

**Proposition P3.5.7.** The classes $\mathcal A$ and $\mathcal B$ are isomorphic if and only if $A(z) = B(z)$.

Lean: no statement in the project (not yet stated).

One direction is a recount, and the other is a choice of one bijection for each $n$. So isomorphism carries exactly the information of the counting sequence, and nothing else. A bijection is worth finding only when it is natural, built from the constructions below; then it explains why a count comes out as it does, as the cut-point bijection explains $2^{n-1}$, and the series follows without any computation.

The constructions come in two families. The first is for objects without labels. The simplest classes are the neutral class $\mathcal E$ with one object of size $0$, and the atom $\mathcal Z$ with one object of size $1$; a *single object of size $k$* gives the series $z^k$. The constructions that combine classes are these.

**Definition P3.5.8 (the unlabelled constructions).** Let $\mathcal A$ and $\mathcal B$ be classes.

1. The *sum* $\mathcal A + \mathcal B$ consists of the objects $(0, x)$ with $x \in \mathcal A$ and $(1, y)$ with $y \in \mathcal B$, with the sizes of $x$ and $y$. This is the disjoint union, even if $\mathcal A$ and $\mathcal B$ share objects.
2. The *product* $\mathcal A \times \mathcal B$ consists of the pairs $(x, y)$ with $x \in \mathcal A$ and $y \in \mathcal B$, of size $|x| + |y|$.
3. If $\mathcal A$ has no object of size $0$, the *sequence class* $\mathrm{Seq}(\mathcal A)$ consists of the finite lists $(x_1, \dots, x_k)$ with $k \ge 0$ and each $x_i \in \mathcal A$, of size $|x_1| + \dots + |x_k|$. The lists of length exactly $k$ form $\mathrm{Seq}_k(\mathcal A)$, and the lists of length at least $1$ form $\mathrm{Seq}_{\ge 1}(\mathcal A)$.

Lean: no statement in the project (not yet stated). The product is `Prod` and the lists are `List`.

**Example P3.5.9.** The class $(\mathcal E + \mathcal Z) \times (\mathcal E + \mathcal Z) \times (\mathcal E + \mathcal Z)$ has $8$ objects, one for each choice of $\mathcal E$ or $\mathcal Z$ in each of the three places, and the number of $\mathcal Z$ chosen is the size. So the counting sequence is $1, 3, 3, 1$, the series $(1+z)^3$ of the subsets of a $3$-set by size.

**Example P3.5.10.** The class $\mathrm{Seq}(\mathcal Z)$ has one list of each length, so $a_n = 1$ and the series is $1/(1-z)$. The class $\mathrm{Seq}(\mathcal Z + \mathcal Z)$ is the class of the binary words, with $2^n$ words of length $n$. The class $\mathrm{Seq}_{\ge 1}(\mathcal Z)$ with the lists of atoms as objects gives, after one more $\mathrm{Seq}$, the class $\mathrm{Seq}(\mathrm{Seq}_{\ge 1}(\mathcal Z))$ of the compositions: a composition is a list of positive integers, and a positive integer $k$ is a list of $k$ atoms.

A list puts its components in order. In many problems the order is irrelevant: the parts of a partition of an integer are not listed, and the pieces of a molecule have no first piece. The corresponding constructions forget the order, and they are the ones that need care, because forgetting the order creates symmetry.

**Definition P3.5.11 (multisets, sets and cycles).** Let $\mathcal A$ be a class with no object of size $0$.

1. The *multiset class* $\mathrm{MSet}(\mathcal A)$ consists of the finite multisets of objects of $\mathcal A$, that is, the functions $m : \mathcal A \to \{0, 1, 2, \dots\}$ with $m(x) = 0$ for all but finitely many $x$. The size of $m$ is $\sum_x m(x)\,|x|$.
2. The *powerset class* $\mathrm{PSet}(\mathcal A)$ consists of those multisets in which $m(x) \le 1$ for every $x$, the finite sets of objects, with the same size.
3. The *cycle class* $\mathrm{Cyc}(\mathcal A)$ consists of the nonempty lists $(x_1, \dots, x_k)$ of objects of $\mathcal A$ taken up to rotation: two lists are the same object if one is $(x_{r+1}, \dots, x_k, x_1, \dots, x_r)$ for some $r$ when the other is $(x_1, \dots, x_k)$. The size is the sum of the sizes of the components, and the cycles with $k$ components form $\mathrm{Cyc}_k(\mathcal A)$.

Lean: Mathlib has `Multiset`, `Finset.powerset` and the type `Cycle` of lists up to rotation (proved in Mathlib); the project does not state the classes or their sizes.

**Example P3.5.12.** Let $\mathcal P = \mathrm{Seq}_{\ge 1}(\mathcal Z)$, in which the object $k$ (a list of $k$ atoms) has size $k$. A multiset of objects of $\mathcal P$ is a partition of an integer: the multiset $\{1, 1, 3\}$ has size $5$ and is the partition $3 + 1 + 1$. So $\mathrm{MSet}(\mathcal P)$ is the class of integer partitions, with $a_n = 1, 1, 2, 3, 5, 7, 11$, and $\mathrm{PSet}(\mathcal P)$ is the class of partitions into distinct parts of the previous example.

**Example P3.5.13.** Take two kinds of atom, $\mathcal A = \mathcal Z + \mathcal Z$, which is to say two objects $\mathsf a$ and $\mathsf b$ of size $1$. A multiset is a pair $(m(\mathsf a), m(\mathsf b))$ with sum $n$, so $\mathrm{MSet}(\mathcal A)$ has $n + 1$ objects of size $n$. A set is a subset of $\{\mathsf a, \mathsf b\}$, and $\mathrm{PSet}(\mathcal A)$ has the counting sequence $1, 2, 1$. The cycles of $\mathrm{Cyc}(\mathcal A)$ are the binary necklaces. Those of size $4$ are $\mathsf{aaaa}$, $\mathsf{aaab}$, $\mathsf{aabb}$, $\mathsf{abab}$, $\mathsf{abbb}$ and $\mathsf{bbbb}$; the necklace $\mathsf{abab}$ is the same object as $\mathsf{baba}$ and has only two distinct readings, unlike $\mathsf{aaab}$, which has four. That difference is the reason why unlabelled cycles are harder than unlabelled sequences.

The conditions on the size are not decoration. If $\mathcal A$ had an object $\epsilon$ of size $0$, then the lists $(\epsilon), (\epsilon, \epsilon), \dots$ would all have size $0$, and $\mathrm{Seq}(\mathcal A)$ would not be a class. The next theorem checks that with the condition the constructions do give classes, and that each object of size $n$ uses components of size at most $n$ only; the proofs of Section 5.2 rely on this.

The second family is for labelled objects. Recall from Chapter 4 that a labelled class $\mathcal A$ gives a finite set $\mathcal A[S]$ of structures for each finite set $S$ of labels, with the relabelling condition of Definition P3.4.21, and that the labelled product $\mathcal A \star \mathcal B$ of Theorem P3.4.24 shares the labels of a set between two structures. The sequence, set and cycle are defined in the same way, with the labels shared among $k$ components.

**Definition P3.5.14 (the labelled constructions).** Let $\mathcal A$ be a labelled class with no structure on the empty set, that is, $a_0 = 0$. For a finite set $S$ of labels:

1. $\mathrm{Seq}_k(\mathcal A)[S]$ is the set of lists $\bigl((S_1, \alpha_1), \dots, (S_k, \alpha_k)\bigr)$ in which $S_1, \dots, S_k$ are pairwise disjoint with union $S$ and $\alpha_i \in \mathcal A[S_i]$. The class $\mathrm{Seq}(\mathcal A)$ is the union over all $k \ge 0$; the case $k = 0$ contributes one structure on $S = \emptyset$ and none otherwise.
2. $\mathrm{Set}_k(\mathcal A)[S]$ is the set of the sets $\{(S_1, \alpha_1), \dots, (S_k, \alpha_k)\}$ of such pairs. The class $\mathrm{Set}(\mathcal A)$ is the union over all $k \ge 0$, and $\mathrm{Set}_{\ge 1}(\mathcal A)$ the union over all $k \ge 1$; in the same way $\mathrm{Seq}_{\ge 1}(\mathcal A)$ is the union of the $\mathrm{Seq}_k(\mathcal A)$ with $k \ge 1$.
3. For $k \ge 1$, $\mathrm{Cyc}_k(\mathcal A)[S]$ is the set of the lists of item 1 taken up to rotation, and $\mathrm{Cyc}(\mathcal A)$ is the union over all $k \ge 1$.

Lean: no statement in the project (not yet stated). Mathlib has `Cycle`, which models the rotation of the third item.

Because $a_0 = 0$ the sets $S_i$ are not empty, and since they are pairwise disjoint the $k$ pairs of a set in item 2 are different pairs, so a set of structures really has $k$ members. This remark is the hinge of the labelled theory.

**Example P3.5.15.** For the class $\mathcal Z$ of Example P3.4.23, a structure of $\mathrm{Seq}(\mathcal Z)$ on a set $S$ is a list of one-element sets covering $S$, that is, a linear order of $S$. A structure of $\mathrm{Set}(\mathcal Z)$ is the set of the singletons of $S$, one for each $S$. A structure of $\mathrm{Cyc}(\mathcal Z)$ on $S = \{1, 2, 3\}$ is a cyclic order of the three labels, and there are two: $(1\,2\,3)$ and $(1\,3\,2)$.

**Example P3.5.16.** The cycles of a permutation are labelled structures. A permutation $\sigma$ of $S$ is determined by the set of its cycles, each cycle being a cyclic arrangement of the labels it contains: for $S = \{1, \dots, 5\}$ the permutation with $\sigma(1) = 3$, $\sigma(3) = 1$, $\sigma(2) = 4$, $\sigma(4) = 5$, $\sigma(5) = 2$ is the set of the two cycles $(1\,3)$ and $(2\,4\,5)$. So the structures of $\mathrm{Set}(\mathrm{Cyc}(\mathcal Z))$ on $S$ are the permutations of $S$, and the class is isomorphic, as a labelled class, to the class of linear orders. This is the usual cycle notation, now seen as a construction.

The labelled constructions will be given with their series in Section 5.2. They have one property that the unlabelled ones lack, and it shows up already in the definition: no two components of a labelled structure are equal, because they live on different labels.

**Theorem P3.5.17 (the constructions give classes).**

1. If $\mathcal A$ and $\mathcal B$ are classes, then so are $\mathcal A + \mathcal B$ and $\mathcal A \times \mathcal B$.
2. If $\mathcal A$ is a class with no object of size $0$, then $\mathrm{Seq}(\mathcal A)$, $\mathrm{MSet}(\mathcal A)$, $\mathrm{PSet}(\mathcal A)$ and $\mathrm{Cyc}(\mathcal A)$ are classes. An object of size $n$ of any of them has at most $n$ components, each of size at most $n$.
3. If $\mathcal A$ and $\mathcal B$ are labelled classes with $a_0 = b_0 = 0$, then $\mathrm{Seq}_k(\mathcal A)$, $\mathrm{Set}_k(\mathcal A)$, $\mathrm{Cyc}_k(\mathcal A)$ and their unions $\mathrm{Seq}(\mathcal A)$, $\mathrm{Set}(\mathcal A)$, $\mathrm{Cyc}(\mathcal A)$ are labelled classes, and $\mathcal A \star \mathcal B$ is one for any labelled classes.

Lean: no statement in the project (not yet stated).

Counting classes by size needs finite sets, and relabelling needs a bijection of label sets to carry structures to structures; both are checked one construction at a time, and none of the checks is hard.

**Example P3.5.18.** For $\mathcal A = \mathcal Z + \mathcal Z$ the objects of $\mathrm{Seq}(\mathcal A)$ of size $3$ have at most $3$ components of size $1$, so they are the $2^3 = 8$ words of length $3$ over the two atoms; no list of length $4$ has size $3$.

**Example P3.5.19.** For $\mathcal A = \mathrm{Set}_{\ge 1}(\mathcal Z)$ the labelled structures on a $2$-set $S = \{1, 2\}$ in $\mathrm{Seq}(\mathcal A)$ are the lists of nonempty blocks covering $S$ in order: $(12)$, $(1)(2)$ and $(2)(1)$, three structures, each with the blocks of size at most $2$ and at most $2$ blocks.

### Proof

The proposition is a recount in one direction and a choice in the other. If $\mathcal A \cong \mathcal B$, the size preserving bijection maps $\mathcal A_n$ onto $\mathcal B_n$ for every $n$, so $a_n = b_n$. If $A(z) = B(z)$, then $a_n = b_n$ for every $n$, so there is a bijection $\mathcal A_n \to \mathcal B_n$ for each $n$ (two finite sets with the same number of elements), and the union of these bijections is a size preserving bijection $\mathcal A \to \mathcal B$. $\square$

The theorem is proved by bounding the number of components and then counting the finitely many candidates.

*Proof.* Part 1. The objects of size $n$ of $\mathcal A + \mathcal B$ number $a_n + b_n$. A pair $(x, y)$ has size $n$ only if $|x| = i$ and $|y| = n - i$ for some $i \in \{0, \dots, n\}$, so there are $\sum_{i=0}^{n} a_i b_{n-i}$ pairs, which is finite. This is Theorem P3.1.40.

Part 2. Let a list or multiset have size $n$. Each component has size at least $1$, because $\mathcal A$ has no object of size $0$, and the sizes of the components add to $n$. Hence there are at most $n$ components (counted with multiplicity), and each has size at most $n$, so each lies in the finite set $\mathcal A_1 \cup \dots \cup \mathcal A_n$. There are finitely many lists of length at most $n$ over a finite set, so $\mathrm{Seq}(\mathcal A)$ has finitely many objects of size $n$. A multiset is a function $m$ with support in the finite set $\mathcal A_1 \cup \dots \cup \mathcal A_n$ and values at most $n$, so there are finitely many; $\mathrm{PSet}(\mathcal A)$ is part of $\mathrm{MSet}(\mathcal A)$. A cycle is the class of a nonempty list under rotation, so each cycle of size $n$ is the image of a list of size $n$, and finitely many lists give finitely many cycles.

Part 3. Fix $S$ with $|S| = n$. A structure of $\mathrm{Seq}_k(\mathcal A)[S]$ has $k \le n$, because $a_0 = 0$ forces each $S_i$ to be nonempty and the $S_i$ are disjoint. For each $k \le n$ there are finitely many ordered partitions of $S$ into $k$ blocks, and each block $S_i$ carries the finite set $\mathcal A[S_i]$. So $\mathrm{Seq}(\mathcal A)[S]$ is finite, and $\mathrm{Set}(\mathcal A)[S]$ and $\mathrm{Cyc}(\mathcal A)[S]$ are images of it. Next let $\gamma : S \to T$ be a bijection. It carries the list $((S_i, \alpha_i))$ to $((\gamma(S_i), \gamma\alpha_i))$, where $\gamma\alpha_i \in \mathcal A[\gamma(S_i)]$ is the relabelled structure given by the condition of Definition P3.4.21. This is a bijection from $\mathrm{Seq}_k(\mathcal A)[S]$ to $\mathrm{Seq}_k(\mathcal A)[T]$, with inverse the same construction for $\gamma^{-1}$. It commutes with the reordering of the list and with its rotation, so it passes to the sets and to the cycles. For the product $\mathcal A \star \mathcal B$ this is the argument of Theorem P3.4.24. $\square$

### Examples

The first example is the class that Chapter 3 met as a recurrence, and it shows how a description of a class replaces a recurrence.

**Example P3.5.20 (binary trees as a specification).** A *binary tree* is either empty or a root together with a left subtree and a right subtree, each a binary tree. The size is the number of nodes. Writing $\mathcal B$ for the class, the description says
$$\mathcal B \cong \mathcal E + \mathcal Z \times \mathcal B \times \mathcal B,$$
because a tree is empty (an object of $\mathcal E$) or a triple (root, left, right). The description does not yet say that such a class exists or is unique, but it determines each $b_n$ from the smaller ones: the nonempty trees of size $n$ are the triples whose subtrees have sizes $i$ and $n-1-i$, so $b_n = \sum_{i=0}^{n-1} b_i b_{n-1-i}$ for $n \ge 1$ and $b_0 = 1$. These are the Catalan numbers $1, 1, 2, 5, 14$ of Definition P3.3.30. Section 5.3 reads the same description as an equation for the series, $B = 1 + zB^2$.

**Example P3.5.21 (a list of lists).** Let $\mathcal A = \mathrm{Seq}_{\ge 1}(\mathcal Z)$, with objects $1, 2, 3, \dots$ where $k$ has size $k$, and let $\mathcal C = \mathrm{Seq}(\mathcal A)$. The objects of $\mathcal C$ of size $3$ are $(3)$, $(2, 1)$, $(1, 2)$ and $(1, 1, 1)$, four objects, and the objects of size $4$ are the eight lists with sum $4$. In general $c_n = 2^{n-1}$ for $n \ge 1$, which is the cut-point count again. The point of the notation is that it separates two choices that the word composition runs together: what a part is ($\mathcal A$) and how parts are put together ($\mathrm{Seq}$). To count compositions into odd parts, only the class $\mathcal A$ changes.

**Example P3.5.22 (cycles and the number of components).** Let $\mathcal A = \mathcal Z + \mathcal Z$ and consider $\mathrm{Cyc}_k(\mathcal A)$, the binary necklaces with $k$ beads. The number of lists of length $4$ is $16$. The lists fall into six rotation classes with $1, 1, 2, 4, 4, 4$ lists, namely $\mathsf{aaaa}$, $\mathsf{bbbb}$, $\mathsf{abab}$ and the classes of $\mathsf{aaab}$, $\mathsf{aabb}$ and $\mathsf{abbb}$. Here $16/4 = 4$ is not the number of cycles, $6$, and the surplus $6 - 4 = 2$ comes from the two classes whose lists have fewer than four rotations. For prime $k$ only $\mathsf{aa\cdots a}$ and $\mathsf{bb\cdots b}$ are short, so $\mathrm{Cyc}_5(\mathcal A)$ has $(32 - 2)/5 + 2 = 8$ objects.

### Exercises

Exercises 1 and 2 are practice with the definitions. Exercise 3 is the proposition applied to a pair of classes that look unrelated, and exercises 4 and 5 show what goes wrong when a hypothesis of the definitions is dropped or when a cycle is counted as a list divided by its length; do them before Section 5.2. Exercise 6 is the first labelled count that distinguishes sequences from sets.

1. [10] Let $\mathcal P = \mathrm{Seq}_{\ge 1}(\mathcal Z)$, with the object $k$ of size $k$. Find the series of $\mathcal P \times \mathcal P$ and list its objects of size $5$.
2. [12] List the objects of size $7$ of $\mathrm{PSet}(\mathcal P)$, and the objects of size $5$ of $\mathrm{MSet}(\mathcal P)$.
3. [M22] A binary string is *sparse* if it has no two adjacent ones. Give a size preserving bijection between the compositions of $n$ into parts $1$ and $2$ and the sparse binary strings of length $n - 1$, and check it for $n = 4$.
4. [M15] The class $\mathcal A = \mathcal Z + \mathcal Z$ has $16$ lists of length $4$. Explain why the number of cycles $\mathrm{Cyc}_4(\mathcal A)$ is not $16/4$, and find the number of cycles $\mathrm{Cyc}_6(\mathcal A)$ by listing the lists of length $6$ with a period dividing $6$ that is less than $6$.
5. [M18] Let $\mathcal A$ be a class with exactly one object $\epsilon$ of size $0$ and no other object. Show that $\mathrm{Seq}(\mathcal A)$ and $\mathrm{MSet}(\mathcal A)$ are not classes, that $\mathrm{PSet}(\mathcal A)$ is, and find its series.
6. [M20] Count the structures of $\mathrm{Seq}_2(\mathrm{Cyc}(\mathcal Z))$ and of $\mathrm{Set}_2(\mathrm{Cyc}(\mathcal Z))$ on a $4$-set, by splitting the labels, and identify the second number with a count of permutations.

### Lean

The classes and constructions of this section are definitions, and the project has none of them: it proves the algebra of series that Section 5.2 relies on and nothing about classes. In Mathlib, the pieces exist separately. There are `Multiset`, the powerset of a finite set, and the type `Cycle α` of lists up to rotation, but no size function and no generating functions are attached to them, so a statement such as "the series of `Cycle` is the logarithm" has to be built from these parts.

### Notes and history

The words class, size and construction, and the viewpoint that a description of a family is a specification from which the series is read, are those of Flajolet and Sedgewick; their book names the method the symbolic method. The labelled constructions come from the theory of species of André Joyal (1981), which regards a labelled class as a rule that assigns a set of structures to each finite set and is stable under bijections, exactly as in Definition P3.4.21. The cycle class is the first place where the unlabelled and the labelled theories differ by more than a change of series, and Section 5.2 shows the difference.

The count of necklaces by the group of rotations is the first case of Pólya's theory of 1937, which Chapter 10 develops for general groups; Section 5.2 needs only the group of rotations of a cycle.
