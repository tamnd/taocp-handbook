---
title: Partial orders and total orders
sources: [Vel19, LLM18]
reads_with: [Vel19:4.4, Vel19:4.5, LLM18:10.5, LLM18:10.6]
requires: [P1.4, P1.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Partial orders and total orders

### Statement

Numbers can be lined up, but many things that have an order cannot: of two divisors of $12$ such as $2$ and $3$ neither divides the other, and of two tasks neither may need to precede the other. An order that allows such incomparable pairs is the right model for dependencies, and it has the three laws of $\le$ without the demand that any two elements be compared.

**Definition P1.7.19 (partial order).** A relation $\preceq$ on a set $A$ is a *partial order* if it is reflexive, antisymmetric and transitive. The pair $(A, \preceq)$ is a *partially ordered set*, or *poset*. Write $a \prec b$ for $a \preceq b$ and $a \ne b$. A partial order is a *total order* (or *linear order*) if any two elements are comparable: $a \preceq b$ or $b \preceq a$ for all $a, b$.

Lean: `PartialOrder α` and `LinearOrder α` (Mathlib), with `le_refl`, `le_antisymm` and `le_trans` as the three laws.

**Example P1.7.20.** The relation $\le$ on $\mathbb Z$ is a total order. The relation "$a \mid b$" on the positive integers is a partial order that is not total, since $2 \nmid 3$ and $3 \nmid 2$. The inclusion $\subseteq$ on the subsets of a set is a partial order, and it is not total when the set has two elements or more. The relation "is a prefix of" on strings is a partial order.

**Example P1.7.21 (the order on the divisors).** The divisors of $12$ are $1, 2, 3, 4, 6, 12$, ordered by divisibility. The element $4$ is not comparable to $3$, nor to $6$, and the elements $2$ and $3$ are not comparable.

**Definition P1.7.22 (the diagram of Hasse).** In a finite poset, $b$ *covers* $a$ if $a \prec b$ and no $c$ has $a \prec c \prec b$. The *Hasse diagram* draws each element as a point and joins $a$ to $b$ by a line, with $b$ higher, when $b$ covers $a$. The order is recovered from the diagram: $a \preceq b$ iff one can go from $a$ up to $b$ along lines.

**Example P1.7.23.** For the divisors of $12$ under divisibility the covering pairs are $(1, 2)$, $(1, 3)$, $(2, 4)$, $(2, 6)$, $(3, 6)$, $(4, 12)$, $(6, 12)$, seven lines. The pair $(1, 4)$ is not drawn because $2$ lies between. For the divisors of $30$ there are $8$ elements and $12$ lines, the edges of a cube.

Without a first element, the notion of smallest splits in two, and the difference between the two is the main source of mistakes in this chapter. An element can be minimal, because nothing in the set lies below it, without being least, which requires it to lie below everything.

**Definition P1.7.24 (extreme elements).** Let $S \subseteq A$ in a poset. An element $m \in S$ is *minimal* in $S$ if no $s \in S$ has $s \prec m$, and *least* in $S$ if $m \preceq s$ for all $s \in S$. *Maximal* and *greatest* are defined in the same way for the reverse order.

Every least element is minimal, and a set has at most one least element. The converse fails.

**Example P1.7.25.** Let $S = \{2, 3, 4, 6\}$ under divisibility. The minimal elements are $2$ and $3$, and there is no least element, since neither divides the other. The maximal elements are $4$ and $6$, and there is no greatest element.

**Theorem P1.7.26 (a finite poset has a minimal element).** Every nonempty finite poset has a minimal element.

*Proof.* The idea is to descend until the descent must stop. Take $a_1 \in A$. If it is not minimal, there is $a_2 \prec a_1$, and so on. The elements $a_1, a_2, \dots$ are all different, since $a_j \prec a_i$ for $j > i$ by transitivity and $a_i \prec a_i$ is false. A finite set has no infinite list of different elements, so the process stops at a minimal element. $\square$

**Theorem P1.7.27 (linear extension, topological sorting).** Let $\preceq$ be a partial order on a finite set $A$. There is a total order $\le$ on $A$ that *extends* it: $a \preceq b$ implies $a \le b$. Equivalently, the elements of $A$ can be listed as $a_1, a_2, \dots, a_n$ so that $a_i \preceq a_j$ implies $i \le j$.

*Proof.* The proof is by induction on $n = |A|$, and the induction places a minimal element first. For $n = 0$ the list is empty. Let $n \ge 1$. By the previous theorem, $A$ has a minimal element $m$. The set $A \setminus \{m\}$ with the restricted order has $n - 1$ elements, and by the hypothesis it has a list $a_2, \dots, a_n$ that fits the order. Put $m$ first: $a_1 = m$. Let $a_i \preceq a_j$ with $i \ne j$. If $i, j \ge 2$, then $i \le j$ by the choice of the list. If $i = 1$, then $i \le j$ at once. If $j = 1$, then $a_i \prec m$, which contradicts the minimality of $m$. So $i \le j$ in every case. $\square$

The proof is an algorithm: repeat, choose a minimal element of what remains, write it down, and remove it. This is the topological sort of TAOCP Section 2.2.3, where the relation is "must come before" among the steps of a job.

**Example P1.7.28.** The order of divisibility on $\{1, \dots, 6\}$ has the linear extension $1, 2, 3, 4, 5, 6$ (the usual order) and also $1, 5, 2, 3, 4, 6$. Among the $6! = 720$ ways to list the six numbers, exactly $25$ have every divisor before its multiples. The divisors of $12$ have $5$ linear extensions, and those of $30$ have $48$.

**Example P1.7.29 (a schedule).** A job has the steps $a, b, c, d, e$ with the requirements: $a$ before $c$, $b$ before $c$, $c$ before $d$, $b$ before $e$. The minimal elements at the start are $a$ and $b$. One order that fits is $a, b, c, d, e$. Another is $b, e, a, c, d$. The relation has no cycle, which is why an order exists. If $d$ had to come before $a$ as well, the requirements $a, c, d, a$ would form a cycle, and no order would fit.

**Example P1.7.30 (counting partial orders).** The number of total orders on a set with $n$ elements is $n!$, since a total order is a list of the elements. Partial orders are far fewer than relations but far more than total orders. Listing all candidate sets of pairs on $1, 2, 3, 4$ elements and keeping those that are irreflexive, antisymmetric and transitive, which is the same as counting partial orders, gives $1, 3, 19, 219$ partial orders on the labeled sets, against $1, 2, 6, 24$ total orders.

**Definition P1.7.31 (product and lexicographic orders).** For posets $(A, \preceq_A)$ and $(B, \preceq_B)$, the *product order* on $A \times B$ is $(a, b) \preceq (a', b')$ iff $a \preceq_A a'$ and $b \preceq_B b'$. The *lexicographic order* is $(a, b) \preceq_{\mathrm{lex}} (a', b')$ iff $a \prec_A a'$, or $a = a'$ and $b \preceq_B b'$.

**Theorem P1.7.32 (the lexicographic order).** If $A$ and $B$ are totally ordered, the lexicographic order on $A \times B$ is a total order, and it extends the product order.

*Proof.* Each property is checked by splitting on whether the first coordinates are equal. Reflexive: $(a, b) \preceq_{\mathrm{lex}} (a, b)$ by the second case. Antisymmetric: suppose $(a, b) \preceq_{\mathrm{lex}} (a', b')$ and the reverse. Then $a \prec a'$ and $a' \prec a$ cannot both hold, and neither can hold together with $a = a'$, so $a = a'$; then both pairs fall under the second case, and $b \preceq b'$ and $b' \preceq b$ give $b = b'$. Transitive: let $(a, b) \preceq_{\mathrm{lex}} (a', b') \preceq_{\mathrm{lex}} (a'', b'')$. If $a \prec a'$ or $a' \prec a''$ (or both), then $a \prec a''$, by transitivity of $\prec$ if both hold and because the other pair of first coordinates is equal if only one holds, so the first case of the definition applies. Otherwise $a = a' = a''$, and $b \preceq b' \preceq b''$ gives $b \preceq b''$. Total: if $a \ne a'$ one of $a \prec a'$ and $a' \prec a$ holds, and if $a = a'$ compare $b$ and $b'$. Extension: if $a \preceq a'$ and $b \preceq b'$, then either $a = a'$ and $b \preceq b'$, or $a \prec a'$. $\square$

**Example P1.7.33.** On $\{0, 1, 2, 3\} \times \{0, 1, 2, 3\}$ the product order makes $84$ of the $16 \cdot 15 / 2 = 120$ pairs of different elements comparable, and the lexicographic order makes all $120$ comparable, which is what extending to a total order means. The words of a dictionary are ordered by the lexicographic order on strings: $\varepsilon < a < ab < abc < b < ba$.

### Proof

To prove that a relation is a partial order, check the three laws. To prove that it is total, take two elements and show that they are comparable, with cases. To prove that an element is minimal, assume that a smaller element exists and derive a contradiction. To prove that an element is least, compare it to each element of the set.

The *dual* of a poset has the reverse order, and each theorem about minimal elements has a dual for maximal elements. A proof of the second is the proof of the first with the order reversed, so that it need not be written twice.

The commonest mistake is to confuse minimal and least. A set with two minimal elements has no least element, as the example $\{2, 3, 4, 6\}$ shows. The linear extension theorem needs a minimal element, not a least one, and the poset of that example has the five linear extensions $2, 3, 4, 6$, $2, 3, 6, 4$, $2, 4, 3, 6$, $3, 2, 4, 6$ and $3, 2, 6, 4$, although it has no least element at all.

### Examples

**Example P1.7.34 (a poset of subsets).** The subsets of $\{1, 2, 3\}$ under inclusion form a poset with $8$ elements. The Hasse diagram is a cube with $12$ lines, with $\emptyset$ at the bottom and $\{1, 2, 3\}$ at the top. The minimal element of the whole set is $\emptyset$, which is also the least. The sets of one element are the minimal elements of the nonempty subsets, and there is no least element of them. The number of linear extensions is $48$, the same as for the divisors of $30$, because the two posets are the same cube under the correspondence $2 \leftrightarrow 1$, $3 \leftrightarrow 2$, $5 \leftrightarrow 3$.

**Example P1.7.35 (a chain and an antichain).** A *chain* is a set of pairwise comparable elements, and an *antichain* is a set of pairwise incomparable elements. In the divisors of $30$, the set $\{1, 2, 6, 30\}$ is a chain and $\{2, 3, 5\}$ is an antichain. In a poset of $n$ elements with the longest chain of $c$ elements, there is an antichain of size at least $n / c$. The proof partitions the poset into the sets of elements whose longest chain below ends at height $1, 2, \dots, c$. Each such set is an antichain, since two comparable elements would have different heights, and the $c$ sets share the $n$ elements, so one has at least $n / c$ of them.

**Example P1.7.36 (a relation that is not a partial order).** Let $a \sqsubseteq b$ mean $a \le b + 1$ on the integers. It is reflexive. It is not antisymmetric, since $1 \sqsubseteq 2$ and $2 \sqsubseteq 1$ and $1 \ne 2$. It is not transitive either: $3 \sqsubseteq 2 \sqsubseteq 1$ but $3 \not\sqsubseteq 1$.

### Exercises

Exercises 1 and 2 classify and draw, and Exercises 3 and 6 produce linear extensions by the method of the proof. Exercises 4 and 5 separate minimal from least elements and use the dual argument. Exercise 7 completes the proof for the lexicographic order, Exercises 8 and 9 turn the examples on chains and cycles into proofs, and Exercise 10 counts linear extensions.

1. [10] Decide which of the relations are partial orders, and which are total: "$a \mid b$" on the positive integers, "$a \le b$" on the reals, "$A \subseteq B$" on subsets of $\{1, 2\}$, "$a < b$" on the integers.
2. [12] Draw the Hasse diagram of the divisors of $12$ and list the minimal and maximal elements of the set $\{2, 3, 4, 6\}$ of them.
3. [14] Find a linear extension of the divisibility order on $\{1, \dots, 10\}$.
4. [14] Prove that a least element of a set is minimal, and that a least element is unique. Give an example of a minimal element that is not least.
5. [15] Prove that every nonempty finite poset has a maximal element, by the dual of the proof in the text.
6. [M18] A job has the steps $a, \dots, f$ with $a$ before $b$, $a$ before $c$, $b$ before $d$, $c$ before $d$, $d$ before $e$, and $c$ before $f$. List all topological orders.
7. [M20] Prove that the lexicographic order on pairs from two total orders is transitive.
8. [M22] Prove that in a finite poset with a longest chain of $c$ elements there is an antichain of at least $n / c$ elements, where $n$ is the number of elements.
9. [M25] Prove that a relation on a finite set that is irreflexive and transitive is a strict partial order that has no cycle, and that the relation "must precede" of a job can be extended to a total order iff it has no cycle.
10. [M25] Count the linear extensions of the poset on $\{a, b, c, d\}$ with $a \prec c$, $b \prec c$, $b \prec d$, and find a formula for the number of linear extensions of a poset that consists of $n$ elements with no relations.

### Lean

The library states the three laws of a partial order as the axioms of a class, and a linear order adds the comparison of any two elements; divisibility on the natural numbers satisfies the three laws. The theorems of this section about finite posets are proved by the inductions of the text, and the reader can state them in Lean as exercises.

### Notes and history

The diagram is named for Helmut Hasse, who used it in the 1920s although it is older. The existence of a linear extension is simple for a finite poset. For infinite posets it is the theorem of Szpilrajn (1930), which needs the axiom of choice in some form. The topological sort is in TAOCP Section 2.2.3, with the algorithm and its analysis.
