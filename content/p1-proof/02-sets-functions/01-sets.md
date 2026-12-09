---
title: Sets and their operations
sources: [Vel19, LLM18]
reads_with: [Vel19:1.3, Vel19:3.3, LLM18:4.1]
requires: [P1.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Sets and their operations

### Statement

Everything that follows speaks of collections: the keys in a file, the divisors of a number, the inputs of an algorithm. A set is the collection for which it is simplest to say when two are the same, since it is determined by its members and by nothing else. That is why one method proves nearly every equation between sets: follow an arbitrary element.

**Definition P1.2.1 (set, member).** A *set* is determined by the objects that belong to it, its *elements* or *members*. Write $x \in A$ when $x$ is an element of $A$, and $x \notin A$ when it is not. Two sets are equal when they have the same elements: $A = B$ means $\forall x\ (x \in A \leftrightarrow x \in B)$. A set is written by a list, $\{1, 2, 3\}$, or by a property, $\{x \in D : P(x)\}$. The order of a list and the repeats in it do not matter: $\{1, 2, 2, 3\} = \{3, 1, 2\}$.

Lean: the type `Set α`, with membership `x ∈ A`, and the lemma `Set.ext` for equality of two sets (Mathlib).

**Example P1.2.2.** The set $\{x \in \mathbb{Z} : x^2 < 20\}$ has the elements $-4, -3, \dots, 4$, nine of them, because $4^2 = 16 < 20 \le 25 = 5^2$. The set $\{n \in \mathbb{N} : n \text{ is a prime and } n < 30\}$ is $\{2, 3, 5, 7, 11, 13, 17, 19, 23, 29\}$, with ten.

**Example P1.2.3.** Braces inside braces change the set, and the difference is easy to miss. The sets $\{1, 2\}$ and $\{\{1\}, 2\}$ are different: the first has the elements $1$ and $2$, and the second has the elements $\{1\}$ and $2$. An element of a set may be a set, which is why $\{\emptyset\}$ has one element while $\emptyset$ has none.

Equality of sets is a statement about elements, so comparing two sets takes inclusion in each direction. The next definition names the inclusion.

**Definition P1.2.4 (subset, empty set).** The set $A$ is a *subset* of $B$, written $A \subseteq B$, when every element of $A$ is an element of $B$: $\forall x\ (x \in A \to x \in B)$. The *empty set* $\emptyset$ has no element. The set $A$ is a *proper subset* of $B$ when $A \subseteq B$ and $A \ne B$.

Lean: `A ⊆ B` and `∅` for `Set α`; `Set.Subset.antisymm` proves $A = B$ from the two inclusions, and `Set.empty_subset` proves $\emptyset \subseteq A$ (Mathlib).

**Example P1.2.5.** $\{2, 4\} \subseteq \{1, 2, 3, 4\}$, and $\{2, 4\} \not\subseteq \{1, 2, 3\}$ because $4$ is missing from the second set. Also $\{1, 2, 3, 4\} \subseteq \{1, 2, 3, 4\}$: each set is a subset of itself, so "subset" does not mean "smaller".

**Example P1.2.6.** The empty set is a subset of every set $A$. The statement $\forall x\ (x \in \emptyset \to x \in A)$ is true, since the hypothesis is false for every $x$ (Chapter 1, Section 1). The sets $\emptyset$ and $\{\emptyset\}$ are different: $\emptyset \subseteq \{\emptyset\}$ is true, $\emptyset \in \{\emptyset\}$ is true, and $\{\emptyset\} \subseteq \emptyset$ is false.

The two definitions fit together in the theorem that most of this chapter uses. It turns a proof of equality into two proofs of inclusion, each of which starts from "let $x \in A$".

**Theorem P1.2.7 (equality by two inclusions).** For sets $A$ and $B$, $A = B$ if and only if $A \subseteq B$ and $B \subseteq A$.

Lean: `Set.Subset.antisymm` and `Set.ext_iff` (Mathlib).

*Proof.* The idea is that the biconditional in the definition of equality splits into its two implications, and each implication is one inclusion. If $A = B$, then each element of $A$ is an element of $B$ and each element of $B$ is an element of $A$. Conversely, let $A \subseteq B$ and $B \subseteq A$. Take any $x$. If $x \in A$, then $x \in B$. If $x \in B$, then $x \in A$. So $x \in A \leftrightarrow x \in B$ for every $x$. $\square$

**Example P1.2.8.** To show $\{x \in \mathbb{Z} : x^2 = 4\} = \{-2, 2\}$, take an $x$ with $x^2 = 4$. Then $(x - 2)(x + 2) = 0$, so $x = 2$ or $x = -2$, which proves the inclusion $\subseteq$. For the other, $(-2)^2 = 4$ and $2^2 = 4$.

**Example P1.2.9.** The two inclusions can need different ideas. Over the integers let $A = \{n : 6 \mid n\}$ and $B = \{n : 2 \mid n \wedge 3 \mid n\}$. For $A \subseteq B$, $6 \mid n$ gives $n = 6k = 2(3k) = 3(2k)$. For $B \subseteq A$ let $n = 2a = 3b$. Then $n = 3n - 2n = 3(2a) - 2(3b) = 6(a - b)$, so $6 \mid n$.

Now the operations that build new sets from given ones. Each is defined by a connective of logic, which is what makes the laws of the next theorem easy to prove.

**Definition P1.2.10 (operations).** For sets $A$ and $B$ inside a universe $U$:

- the *union* $A \cup B = \{x : x \in A \vee x \in B\}$;
- the *intersection* $A \cap B = \{x : x \in A \wedge x \in B\}$;
- the *difference* $A \setminus B = \{x : x \in A \wedge x \notin B\}$;
- the *complement* $\overline{A} = U \setminus A$;
- the *power set* $\mathcal{P}(A) = \{S : S \subseteq A\}$.

Two sets with $A \cap B = \emptyset$ are *disjoint*.

Lean: `A ∪ B`, `A ∩ B`, `A \ B`, `Aᶜ` and `Set.powerset`, with `Set.mem_union`, `Set.mem_inter_iff`, `Set.mem_diff` and `Set.mem_powerset_iff` (Mathlib).

**Example P1.2.11.** Let $A = \{1, 2, 3, 4, 5, 6\}$ and $B = \{4, 5, 6, 7, 8\}$. Then $A \cup B = \{1, \dots, 8\}$, $A \cap B = \{4, 5, 6\}$, $A \setminus B = \{1, 2, 3\}$ and $B \setminus A = \{7, 8\}$. With $U = \{1, \dots, 8\}$ the complement of $A$ is $\{7, 8\}$.

**Example P1.2.12.** $\mathcal{P}(\{a, b, c\})$ has eight elements: $\emptyset$, $\{a\}$, $\{b\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{b, c\}$ and $\{a, b, c\}$. The set $\mathcal{P}(\emptyset)$ is $\{\emptyset\}$ and has one element, because the empty set is its only subset.

Each operation is defined by a connective of logic, so each law of sets is a law of logic in disguise.

**Theorem P1.2.13 (laws of sets).** For sets $A$, $B$ and $C$ in a universe $U$:

1. $A \cup B = B \cup A$ and $A \cap B = B \cap A$;
2. $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ and $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$;
3. $\overline{A \cup B} = \overline{A} \cap \overline{B}$ and $\overline{A \cap B} = \overline{A} \cup \overline{B}$;
4. $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$;
5. $\mathcal{P}(A) \cap \mathcal{P}(B) = \mathcal{P}(A \cap B)$.

Lean: `Set.union_comm`, `Set.inter_comm`, `Set.inter_union_distrib_left`, `Set.union_inter_distrib_left`, `Set.compl_union`, `Set.compl_inter` (Mathlib).

*Proof.* The method turns a statement about sets into a statement about an element $x$, and then applies the laws of logic of Chapter 1; every step is an equivalence, so the two sets have the same elements. Four of the rules show the pattern, and the others are the same proof with a different law of logic.

Rule 2, first part: $x \in A \cap (B \cup C)$ means $x \in A \wedge (x \in B \vee x \in C)$. The first distributive law of logic gives $(x \in A \wedge x \in B) \vee (x \in A \wedge x \in C)$, which means $x \in (A \cap B) \cup (A \cap C)$.

Rule 3, first part: $x \in \overline{A \cup B}$ means $\neg (x \in A \vee x \in B)$, which is $x \notin A \wedge x \notin B$ by the second law of De Morgan, and this means $x \in \overline{A} \cap \overline{B}$.

Rule 4: $x \in A \setminus (B \cup C)$ means $x \in A \wedge \neg (x \in B \vee x \in C)$, which is $x \in A \wedge x \notin B \wedge x \notin C$. This is the same as $(x \in A \wedge x \notin B) \wedge (x \in A \wedge x \notin C)$, since $x \in A$ may be said twice.

Rule 5: here the elements are sets, so take $S$. $S \in \mathcal{P}(A) \cap \mathcal{P}(B)$ means $S \subseteq A$ and $S \subseteq B$. This says that every element of $S$ is in $A$ and in $B$, which is $S \subseteq A \cap B$, that is $S \in \mathcal{P}(A \cap B)$.

Rule 1, the second part of rule 2 and the second part of rule 3 have the same proof, with the commutative laws, the second distributive law and the first De Morgan law of logic. $\square$

Two examples check rules 2 and 4 on data.

**Example P1.2.14.** For $A = \{1, \dots, 6\}$, $B = \{4, 5, 6, 7, 8\}$ and $C = \{2, 4, 6, 8\}$ the set $A \cap (B \cup C)$ is $A \cap \{2, 4, 5, 6, 7, 8\} = \{2, 4, 5, 6\}$, and $(A \cap B) \cup (A \cap C) = \{4, 5, 6\} \cup \{2, 4, 6\} = \{2, 4, 5, 6\}$. The two agree, as the distributive law says.

**Example P1.2.15.** For the same $A$, $B$ and $C$, $A \setminus (B \cup C) = \{1, 2, 3, 4, 5, 6\} \setminus \{2, 4, 5, 6, 7, 8\} = \{1, 3\}$, and $(A \setminus B) \cap (A \setminus C) = \{1, 2, 3\} \cap \{1, 3, 5\} = \{1, 3\}$, as rule 4 says.

Finally, sets can be combined into pairs, which is how a function, a relation and a point of the plane are all described.

**Definition P1.2.16 (ordered pair, product).** The *ordered pair* $(a, b)$ has the property $(a, b) = (c, d)$ if and only if $a = c$ and $b = d$. The *product* of two sets is $A \times B = \{(a, b) : a \in A, b \in B\}$. The product of $A$ with itself $n$ times is $A^n$, the set of lists $(a_1, \dots, a_n)$.

Lean: `Prod`, written `α × β`; for sets `Set.prod` and `Set.mem_prod` (Mathlib).

**Example P1.2.17.** $\{1, 2\} \times \{x, y, z\}$ has six elements: $(1, x), (1, y), (1, z), (2, x), (2, y), (2, z)$. The product $\{1, 2\} \times \emptyset$ is empty, since there is no second component to choose.

**Example P1.2.18.** $\{0, 1\}^3$ has eight elements, the bit strings $000, 001, \dots, 111$ of length $3$. The plane $\mathbb{R}^2$ is the set of pairs of real numbers, with $(1, 2) \ne (2, 1)$.

### Proof

The proofs of the section share one pattern, which this chapter calls a *proof by elements*. To prove $A = B$, take an arbitrary element and show two implications, or follow a chain of equivalences. To prove $A \subseteq B$, begin with "let $x \in A$" and end with "so $x \in B$". The laws of logic of Chapter 1 do the work inside each step, because a law of sets is a law of logic with the membership sign added.

The same method finds the falsity of a claimed law, since one element that is in one side and not in the other refutes it. The claim $A \cup (B \setminus C) = (A \cup B) \setminus C$ is false. Take $A = C = \{1\}$ and $B = \emptyset$: the left side is $\{1\}$ and the right side is $\emptyset$. The element $1$ is in the left set because $1 \in A$, and not in the right set because $1 \in C$.

### Examples

**Example P1.2.19 (the symmetric difference).** Let $A \triangle B = (A \setminus B) \cup (B \setminus A)$. For $A = \{1, \dots, 6\}$ and $B = \{4, \dots, 8\}$ the set is $\{1, 2, 3\} \cup \{7, 8\} = \{1, 2, 3, 7, 8\}$. An element is in $A \triangle B$ exactly when it is in one of the two sets and not in both, which is the exclusive or of Chapter 1, so $A \triangle A = \emptyset$ and $A \triangle \emptyset = A$.

**Example P1.2.20 (a product that is not a union).** The sets $\{1\} \times \{1, 2\}$ and $\{2\} \times \{1, 2\}$ have union $\{1, 2\} \times \{1, 2\}$, which has four elements. The union of $\{1, 2\} \times \{1\}$ and $\{1\} \times \{1, 2\}$ is $\{(1, 1), (2, 1), (1, 2)\}$ with three elements, and it is not a product of two sets, since a product with the elements $(2, 1)$ and $(1, 2)$ also has $(2, 2)$. So a union of products need not be a product.

**Example P1.2.21 (sets of divisors).** Let $D(n) = \{d \in \mathbb{N} : d \ge 1,\ d \mid n\}$. Then $D(12) = \{1, 2, 3, 4, 6, 12\}$ and $D(18) = \{1, 2, 3, 6, 9, 18\}$. The intersection $D(12) \cap D(18) = \{1, 2, 3, 6\}$ is the set of common divisors, and its greatest element is $6 = \gcd(12, 18)$. Chapter 5 shows that $D(m) \cap D(n) = D(\gcd(m, n))$ and uses it for Algorithm 1.1E.

### Exercises

Exercises 1 and 2 test the notation and the difference between $\in$ and $\subseteq$. Exercises 3 and 4 are proofs by elements, in the style of the proof of Theorem P1.2.13. Exercises 5 to 8 need a short argument of their own, with a counterexample wanted when an inclusion is proper or an equality fails. Exercise 9 is the paradox of Russell, and it explains why a set is given by a property on a set that is already known.

1. [10] List the elements of $\{x \in \mathbb{Z} : |x| \le 2\}$, of $\mathcal{P}(\{1, 2\})$ and of $\{1, 2\} \times \{a, b\}$.
2. [12] Decide which statements are true: (a) $\emptyset \in \{\emptyset\}$; (b) $\emptyset \subseteq \{\emptyset\}$; (c) $\{1\} \in \{1, 2\}$; (d) $\{1\} \subseteq \{1, 2\}$; (e) $\{1, 2\} \in \mathcal{P}(\{1, 2\})$.
3. [15] Prove by elements that $\overline{A \cap B} = \overline{A} \cup \overline{B}$.
4. [15] Prove by elements that $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$.
5. [M18] Show that the three statements $A \subseteq B$, $A \cup B = B$ and $A \cap B = A$ are equivalent.
6. [M20] Show that $\mathcal{P}(A) \cup \mathcal{P}(B) \subseteq \mathcal{P}(A \cup B)$, and give sets $A$ and $B$ for which the inclusion is proper.
7. [M22] Show that $A \triangle B = \emptyset$ if and only if $A = B$, and that $A \triangle (A \triangle B) = B$.
8. [M24] Show that $(A \times B) \cap (C \times D) = (A \cap C) \times (B \cap D)$, and find sets for which $(A \times B) \cup (C \times D) \ne (A \cup C) \times (B \cup D)$.
9. [M25] Show that there is no set $R$ with $R = \{x : x \notin x\}$, by asking whether $R \in R$.

### Lean

A set of elements of type `α` is a term of `Set α`, and the proof by elements of this section is a single tactic step, `ext x`, which turns the goal $A = B$ into $x \in A \leftrightarrow x \in B$. The lemmas on membership then rewrite it into logic, and `simp` or `tauto` closes the logical part. For example, `example (A B C : Set ℕ) : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by ext x; simp only [Set.mem_inter_iff, Set.mem_union]; tauto` proves the first distributive law exactly as the text does.

### Notes and history

Cantor created the theory of sets in the 1870s and 1880s. Russell found the paradox of Exercise 9 in 1901, and the axioms of Zermelo, with the repairs of Fraenkel, give a theory in which the collection $R$ is not a set. A reader of this volume needs only the rule that a set is given by a property on a set that is already known, as in $\{x \in D : P(x)\}$, and that rule is safe.

TAOCP uses sets in all its chapters, and Section 1.2.3 writes the sum over a set of indices as a sum over the elements of a finite set. The notation $\{x \in D : P(x)\}$ of this section is the form that P2 uses for the range of an index.
