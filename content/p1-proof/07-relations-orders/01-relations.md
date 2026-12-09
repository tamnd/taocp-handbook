---
title: Relations and equivalence relations
sources: [Vel19, LLM18]
reads_with: [Vel19:4.1, Vel19:4.2, Vel19:4.3, Vel19:4.5, LLM18:10.1, LLM18:10.2]
requires: [P1.2, P1.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Relations and equivalence relations

### Statement

One number divides another, one task precedes another. To reason about all such statements at once, forget what the relation means and keep only the pairs it holds for.

**Definition P1.7.1 (relation).** A *relation* from a set $A$ to a set $B$ is a subset $R \subseteq A \times B$. A relation *on* $A$ is a subset of $A \times A$. Write $a \mathrel{R} b$ for $(a, b) \in R$. A function $f : A \to B$ is a relation in which each $a$ has exactly one $b$ with $a \mathrel{R} b$.

Lean: `Set (α × β)` or the type `α → β → Prop`; `SetRel α β` in Mathlib.

**Example P1.7.2.** On $\{1, 2, 3, 4, 5, 6\}$ the relation "divides" is the set of pairs $(a, b)$ with $a \mid b$, and it has $14$ pairs: six with $a=1$, three with $a=2$, two with $a=3$ and one each for $4$, $5$ and $6$. The relation "$<$" on the same set has $15$ pairs. The relation "has the same parity" has $18$ pairs, nine on the odd numbers and nine on the even ones.

A few properties, each a rule about pairs, tell relations apart.

**Definition P1.7.3 (properties).** A relation $R$ on $A$ is

- *reflexive* if $a \mathrel{R} a$ for every $a \in A$;
- *irreflexive* if $a \mathrel{R} a$ for no $a$;
- *symmetric* if $a \mathrel{R} b$ implies $b \mathrel{R} a$;
- *antisymmetric* if $a \mathrel{R} b$ and $b \mathrel{R} a$ imply $a = b$;
- *transitive* if $a \mathrel{R} b$ and $b \mathrel{R} c$ imply $a \mathrel{R} c$.

Lean: the classes `Std.Refl`, `Std.Irrefl`, `Std.Symm` and `Std.Antisymm` (Lean core) and `IsTrans` (Mathlib), each a predicate on a relation `r : α → α → Prop`.

**Example P1.7.4.** Equality is reflexive, symmetric, antisymmetric and transitive. The relation $\le$ on numbers is reflexive, antisymmetric and transitive, and it is not symmetric. The relation $<$ is irreflexive and transitive. The relation "is a divisor of" on the positive integers is reflexive, antisymmetric and transitive. On the integers (with $0$ and negatives) it is not antisymmetric, since $2 \mid -2$ and $-2 \mid 2$ while $2 \ne -2$. The relation "differs by exactly $1$" on integers is symmetric and not transitive, since $1 \sim 2 \sim 3$ but $1 \not\sim 3$.

Antisymmetric is not the opposite of symmetric. The relation $=$ is both, and the empty relation is both, though on a nonempty set it is not reflexive.

How many relations are there? Each pair is a yes-or-no choice, and a property such as reflexivity fixes some choices or ties them together; the count is the number of free choices.

**Theorem P1.7.5 (counting relations).** On a set with $n$ elements there are $2^{n^2}$ relations, $2^{n^2 - n}$ reflexive relations and $2^{n(n+1)/2}$ symmetric relations.

*Proof.* A relation is a subset of the $n^2$ pairs, and a set with $n^2$ elements has $2^{n^2}$ subsets (Chapter 4). A reflexive relation contains the $n$ pairs $(a, a)$ and is free on the other $n^2 - n$. A symmetric relation is determined by one choice for each of the $n$ pairs $(a, a)$ and one for each of the $n(n - 1)/2$ unordered pairs $\{a, b\}$ with $a \ne b$, namely whether it is in. These are $n + n(n - 1)/2 = n(n + 1)/2$ choices. $\square$

For $n = 1, 2, 3, 4$ the numbers of relations are $2, 16, 512, 65536$, of reflexive relations $1, 4, 64, 4096$, and of symmetric relations $2, 8, 64, 1024$.

Relations can be turned round and chained, and chaining says what transitivity means without mentioning elements.

**Definition P1.7.6 (inverse and composition).** The *inverse* of $R \subseteq A \times B$ is $R^{-1} = \{(b, a) : (a, b) \in R\}$. The *composition* of $R \subseteq A \times B$ and $S \subseteq B \times C$ is $S \circ R = \{(a, c) : \text{there is } b \text{ with } a \mathrel{R} b \text{ and } b \mathrel{S} c\}$.

**Example P1.7.7.** Let $R = \{(1, 2), (2, 3)\}$ on $\{1, 2, 3\}$. The only chain of two steps is $1 \to 2 \to 3$, so $R \circ R = \{(1, 3)\}$, and turning the pairs round gives $R^{-1} = \{(2, 1), (3, 2)\}$. A relation $R$ is transitive iff $R \circ R \subseteq R$, because if $a \mathrel{R} b \mathrel{R} c$ then $(a, c) \in R \circ R$ and must be in $R$.

Congruence and "has the same parity" both say that two objects count as the same, and they share three properties.

**Definition P1.7.8 (equivalence relation).** A relation on $A$ is an *equivalence relation* if it is reflexive, symmetric and transitive. The *class* of $a$ is $[a] = \{x \in A : x \mathrel{R} a\}$.

**Example P1.7.9 (congruence).** Fix $n \ge 1$. The relation $a \equiv b \pmod n$, defined by $n \mid a - b$, is an equivalence relation on $\mathbb Z$. Reflexive: $n \mid 0$. Symmetric: $n \mid a - b$ gives $n \mid b - a$. Transitive: $n \mid a - b$ and $n \mid b - c$ give $n \mid a - c$ by Chapter 3. The classes are the $n$ sets of the numbers with the same remainder by the division theorem.

Lean: `Int.ModEq n a b` with the notation `a ≡ b [ZMOD n]`, and `Int.ModEq.refl`, `Int.ModEq.symm`, `Int.ModEq.trans` (Mathlib); `Setoid` is the structure of an equivalence relation.

**Example P1.7.10 (same gcd).** On $\{1, \dots, 12\}$ let $a \sim b$ iff $\gcd(a, 12) = \gcd(b, 12)$. The classes are $\{1, 5, 7, 11\}$, $\{2, 10\}$, $\{3, 9\}$, $\{4, 8\}$, $\{6\}$ and $\{12\}$, six classes, one for each divisor of $12$.

The classes in both examples cover the set without overlapping, which is no accident.

**Definition P1.7.11 (partition).** A *partition* of $A$ is a set of nonempty subsets of $A$, the *blocks*, that are pairwise disjoint and have union $A$.

**Theorem P1.7.12 (equivalence relations and partitions).** If $R$ is an equivalence relation on $A$, the classes of $R$ form a partition of $A$. If $\mathcal P$ is a partition of $A$, then "$a$ and $b$ lie in the same block" is an equivalence relation whose classes are the blocks.

*Proof.* The idea is that two classes cannot overlap without being equal, and that is where symmetry and transitivity enter. Let $R$ be an equivalence relation. Each class $[a]$ is nonempty since $a \in [a]$ by reflexivity, and so the union of the classes is $A$. It remains to show that two classes $[a]$ and $[b]$ are equal or disjoint. Suppose $c \in [a] \cap [b]$. Then $c \mathrel{R} a$ and $c \mathrel{R} b$, so $a \mathrel{R} b$ by symmetry and transitivity. For $x \in [a]$, $x \mathrel{R} a \mathrel{R} b$ gives $x \in [b]$, so $[a] \subseteq [b]$, and symmetrically $[b] \subseteq [a]$.

Conversely let $\mathcal P$ be a partition and define $a \sim b$ iff some block contains both. It is reflexive, since each $a$ lies in a block (the union is $A$), and symmetric by the definition. For transitivity let $a, b \in X$ and $b, c \in Y$ for blocks $X$ and $Y$. Then $b \in X \cap Y$, so $X = Y$ (blocks are disjoint or equal), and $a, c \in X$. The class of $a$ is the block that contains $a$. $\square$

So an equivalence relation and a partition are the same data, and counting one counts the other.

**Example P1.7.13.** The number of partitions of an $n$-element set is the *Bell number* $B_n$, with $B_0, \dots, B_6 = 1, 1, 2, 5, 15, 52, 203$. For $\{1, 2, 3\}$ the five partitions are three with one block of size $2$, one with all in one block, and one with three singletons, which is equality. So $\{1, 2, 3\}$ has $5$ equivalence relations.

A relation that is not transitive can be repaired by adding the missing pairs, and adding no more than needed gives its closure.

**Definition P1.7.14 (transitive closure).** The *transitive closure* of a relation $R$ on $A$ is the smallest transitive relation $R^+$ that contains $R$. It is $R^+ = R \cup R^2 \cup R^3 \cup \cdots$ with $R^{k+1} = R \circ R^k$, and $a \mathrel{R^+} b$ iff there is a path $a = x_0 \mathrel{R} x_1 \mathrel{R} \cdots \mathrel{R} x_k = b$ with $k \ge 1$.

**Example P1.7.15.** For $R = \{(1, 2), (2, 3), (3, 4)\}$, $R^+ = R \cup \{(1, 3), (2, 4)\} \cup \{(1, 4)\}$ has $6$ pairs: the pairs joined by paths of $1$, $2$ and $3$ steps. On a set with $n$ elements, $R^+ = R \cup R^2 \cup \cdots \cup R^n$, since a path without a repeated element has at most $n$ steps, and a path that repeats an element can be shortened.

### Proof

Proofs about relations mostly check the properties of Definition P1.7.3, each with its own opening move. For reflexivity take $a$ and show $a \mathrel{R} a$; for symmetry take $a \mathrel{R} b$ and show $b \mathrel{R} a$; for transitivity take $a \mathrel{R} b$ and $b \mathrel{R} c$ and show $a \mathrel{R} c$. To prove that a relation is not an equivalence relation, give a counterexample to one of the three.

A function defined on classes needs a further check. A rule that takes the class $[a]$ and computes with a representative $a$ defines a function of the class only if the value does not depend on the representative. For congruence mod $n$ the rule $[a] + [b] = [a + b]$ is well defined: if $a \equiv a'$ and $b \equiv b'$ then $a + b \equiv a' + b'$, since $n \mid (a - a') + (b - b')$. So is the rule "$[a]^2$". The rule that sends $[a]$ to the number of digits of $a$ is not, since $a$ and $a+n$ are in the same class and can have different numbers of digits.

### Examples

The first example shows a hypothesis that cannot be dropped.

**Example P1.7.16 (a false proof).** A tempting argument claims that symmetry and transitivity imply reflexivity: $a \mathrel{R} b$ gives $b \mathrel{R} a$, and then $a \mathrel{R} b \mathrel{R} a$ gives $a \mathrel{R} a$. The error is that some $a$ may have no $b$ with $a \mathrel{R} b$, and then the argument never starts. The empty relation on a nonempty set is symmetric and transitive and not reflexive. The argument is right for each $a$ that is related to something.

**Example P1.7.17 (the relation of a function).** For a function $f : A \to B$ the relation $a \sim a'$ iff $f(a) = f(a')$ is an equivalence relation on $A$. Its classes are the nonempty fibers $f^{-1}(\{b\})$. For $f(a) = \gcd(a, 12)$ these are the six classes above. For the function $f : \mathbb Z \to \mathbb Z$, $f(a) = a^2$, the classes are $\{0\}$ and $\{a, -a\}$.

**Example P1.7.18 (the closure of a cycle).** Let $R = \{(1, 2), (2, 3), (3, 1)\}$. Then $R^+$ contains all nine pairs: $R^2 = \{(1, 3), (2, 1), (3, 2)\}$ and $R^3 = \{(1, 1), (2, 2), (3, 3)\}$. The closure of a cycle is the whole relation on its elements, including the pairs $(a, a)$.

### Exercises

Exercises 1 and 2 are warm-ups on the properties and on the divisibility relation. Exercises 3 and 8 check the three laws for given relations, and Exercises 4 and 6 count relations on three elements by properties and by partitions. Exercises 5 and 7 are about composition and closure, and Exercises 9 and 10 ask what can be defined on classes.

1. [10] Decide which of reflexive, symmetric, antisymmetric and transitive hold for the relation "$a \mid b$" on the positive integers, on the nonzero integers, and the relation "$a < b$" on the real numbers.
2. [12] List the pairs of the relation "$a \mid b$" on $\{1, \dots, 6\}$ and check that it has $14$ pairs.
3. [14] Prove that $\equiv \pmod n$ is an equivalence relation on $\mathbb Z$ and list the classes for $n = 4$.
4. [14] Let $R$ be a relation on $\{1, 2, 3\}$. How many relations are reflexive, how many are symmetric and how many are both?
5. [15] Prove that a relation $R$ is transitive iff $R \circ R \subseteq R$.
6. [M18] List all equivalence relations on $\{1, 2, 3\}$ as partitions, and show that there are $5$.
7. [M20] Prove that $R^+$ is the smallest transitive relation that contains $R$, using the paths definition, and compute the closure for $R = \{(1, 2), (2, 3), (3, 4), (4, 2)\}$.
8. [M22] Prove that the relation "$a - b$ is an integer" on the real numbers is an equivalence relation, and describe the classes.
9. [M24] Show that the rule $[a] \cdot [b] = [ab]$ is well defined on the classes of $\equiv \pmod n$, and compute the table of multiplication of the classes for $n = 4$.
10. [M25] Let $R$ be reflexive and transitive on $A$ (a *preorder*). Prove that $a \sim b$ iff $a \mathrel{R} b$ and $b \mathrel{R} a$ is an equivalence relation, and that $R$ induces an antisymmetric relation on the classes.

### Lean

In Lean a relation on a type is a function from two elements to a statement, and each property is a predicate on it. An equivalence relation bundles the three proofs, and a type with an equivalence relation has a quotient type whose elements are the classes. The transitive closure is an inductive relation: a single step is a path, and a path may be extended by one step.

### Notes and history

The notion of a relation as a set of ordered pairs is from the logic of the nineteenth century, in the work of De Morgan, Peirce and Schroeder, and the equivalence relation and the partition are in the work of Gauss on congruences (1801). The Bell numbers are named for the mathematician E. T. Bell, who studied them in the 1930s. TAOCP uses relations in the study of partial orders in Section 2.2.3, which is the subject of the next section of this chapter.
