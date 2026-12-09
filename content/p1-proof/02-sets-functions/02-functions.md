---
title: Functions
sources: [Vel19, LLM18]
reads_with: [Vel19:5.1, Vel19:5.2, Vel19:5.3, LLM18:4.2]
requires: [P1.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Functions

### Statement

An algorithm turns inputs into outputs, a hash function turns keys into places, and a sum over an index turns each index into a term. All three are functions, and what a proof needs to know about them is whether two inputs can share an output and whether every output is reached. A function for which the answers are no and yes is exactly one that can be undone.

**Definition P1.2.22 (function).** Let $A$ and $B$ be sets. A *function* $f$ from $A$ to $B$, written $f : A \to B$, assigns to each $a \in A$ exactly one element $f(a) \in B$. The set $A$ is the *domain* and $B$ is the *codomain*. Two functions $f, g : A \to B$ are equal when $f(a) = g(a)$ for all $a \in A$. A function is a set of pairs: its *graph* is $\{(a, f(a)) : a \in A\} \subseteq A \times B$.

Lean: a function is a term of the type `α → β`, and `funext` proves the equality of two functions (Lean core).

**Example P1.2.23.** The rule $n \mapsto n \bmod 5$ is a function from $\{0, \dots, 19\}$ to $\{0, 1, 2, 3, 4\}$. The rule $n \mapsto \lfloor n / 3 \rfloor$ is a function from $\{0, \dots, 9\}$ to $\{0, 1, 2, 3\}$, with the values $0, 0, 0, 1, 1, 1, 2, 2, 2, 3$ for $n = 0, \dots, 9$.

**Example P1.2.24.** The words "exactly one" in the definition exclude two kinds of rule. The rule "$x \mapsto$ a number whose square is $x$" is not a function from $\mathbb{R}$ to $\mathbb{R}$, because $x = 4$ has two values and $x = -1$ has none. The rule "$x \mapsto \sqrt{x}$ for $x \ge 0$", with $\sqrt{x}$ the nonnegative root, repairs both faults: it is a function from $\{x \in \mathbb{R} : x \ge 0\}$ to $\mathbb{R}$.

Functions are useful because they can be chained, so the first operation is the composition of two of them.

**Definition P1.2.25 (composition, identity).** For $f : A \to B$ and $g : B \to C$ the *composition* $g \circ f : A \to C$ is $(g \circ f)(a) = g(f(a))$. The *identity* on $A$ is $\mathrm{id}_A : A \to A$, $\mathrm{id}_A(a) = a$.

Lean: `Function.comp`, written `g ∘ f`, with `Function.comp_apply` and `id` (Lean core).

**Example P1.2.26.** Let $f(n) = n + 1$ and $g(n) = n^2$ on $\mathbb{N}$. Then $(g \circ f)(n) = (n + 1)^2$ and $(f \circ g)(n) = n^2 + 1$. For $n = 0, \dots, 4$ the first is $1, 4, 9, 16, 25$ and the second is $1, 2, 5, 10, 17$. So composition is not commutative: the order in which two functions are applied matters.

**Example P1.2.27.** Composition is associative, $h \circ (g \circ f) = (h \circ g) \circ f$, since both send $a$ to $h(g(f(a)))$. And $f \circ \mathrm{id}_A = f = \mathrm{id}_B \circ f$.

The two questions of the introduction now get names.

**Definition P1.2.28 (injective, surjective, bijective).** A function $f : A \to B$ is *injective* when $f(a) = f(a')$ implies $a = a'$. It is *surjective* when each $b \in B$ has some $a \in A$ with $f(a) = b$. It is *bijective* when it is both.

Lean: `Function.Injective`, `Function.Surjective` and `Function.Bijective` (Mathlib).

**Example P1.2.29.** The function $n \mapsto 2n + 1$ from $\mathbb{N}$ to $\mathbb{N}$ is injective, since $2n + 1 = 2n' + 1$ gives $n = n'$, but it is not surjective, since no $n$ gives the value $0$. The function $x \mapsto x^2$ on $\mathbb{Z}$ fails both tests: it is not injective, since $f(-3) = f(3)$, and not surjective, since its values are $0, 1, 4, 9, \dots$ only.
**Example P1.2.30.** The function $n \mapsto n \bmod 5$ from $\{0, \dots, 19\}$ to $\{0, \dots, 4\}$ is surjective, since $r \bmod 5 = r$ for each $r < 5$, but not injective, since $0$ and $5$ have the same image. The function $x \mapsto 3x + 2 \bmod 7$ on $\{0, \dots, 6\}$ takes the values $2, 5, 1, 4, 0, 3, 6$ for $x = 0, \dots, 6$. They are all different, so it is injective, and since all seven elements of the codomain appear, it is a bijection.

Next, what survives composition, and what can be read backward from a composite? The answer is needed at once, because the size of a set is defined through a bijection and has to survive composing two of them.

**Theorem P1.2.31 (composition of maps).** Let $f : A \to B$ and $g : B \to C$.

1. If $f$ and $g$ are injective, then $g \circ f$ is injective.
2. If $f$ and $g$ are surjective, then $g \circ f$ is surjective.
3. If $g \circ f$ is injective, then $f$ is injective.
4. If $g \circ f$ is surjective, then $g$ is surjective.

Lean: `Function.Injective.comp`, `Function.Surjective.comp`, `Function.Injective.of_comp` and `Function.Surjective.of_comp` (Mathlib).

*Proof.* Each rule unwinds the definition one function at a time: the first function is peeled off from the inside, the second from the outside.

Rule 1. Let $g(f(a)) = g(f(a'))$. Since $g$ is injective, $f(a) = f(a')$, and since $f$ is injective, $a = a'$.

Rule 2. Let $c \in C$. Since $g$ is surjective there is $b \in B$ with $g(b) = c$, and since $f$ is surjective there is $a \in A$ with $f(a) = b$. Then $g(f(a)) = c$.

Rule 3. Let $f(a) = f(a')$. Apply $g$ to get $g(f(a)) = g(f(a'))$, and the injectivity of $g \circ f$ gives $a = a'$.

Rule 4. Let $c \in C$. Some $a \in A$ has $g(f(a)) = c$, so $b = f(a)$ is an element of $B$ with $g(b) = c$. $\square$

Rules 3 and 4 say nothing about the other function, and the example shows that nothing more can be said.

**Example P1.2.32.** Let $A = \{1\}$, $B = \{1, 2\}$, $C = \{1\}$, with $f(1) = 1$ and $g(1) = g(2) = 1$. Then $g \circ f$ is injective and surjective, $f$ is injective, and $g$ is surjective, in agreement with rules 3 and 4. But $g$ is not injective, and $f$ is not surjective, so the rules cannot be strengthened: from $g \circ f$ injective one cannot conclude that $g$ is injective, and from $g \circ f$ surjective one cannot conclude that $f$ is surjective.

**Example P1.2.33.** The functions $f(n) = n + 1$ and $g(n) = n^2$ on $\mathbb{N}$ are both injective, and $g \circ f(n) = (n + 1)^2$ is injective, in agreement with rule 1.

The central fact is that the functions that can be undone are exactly the bijections.

**Theorem P1.2.34 (the inverse).** A function $f : A \to B$ is bijective if and only if there is a function $g : B \to A$ with $g \circ f = \mathrm{id}_A$ and $f \circ g = \mathrm{id}_B$. The function $g$ is then unique. It is the *inverse* $f^{-1}$.

Lean: `Function.bijective_iff_has_inverse` and `Equiv.ofBijective` (Mathlib).

*Proof.* The idea is to build the inverse from the two properties: surjectivity says that each $b$ has a preimage, and injectivity says that the preimage is unique, so that choosing it defines a function. There are three parts.

First, let $f$ be bijective and construct $g$. For each $b \in B$ there is an $a$ with $f(a) = b$, by surjectivity, and this $a$ is unique, by injectivity. Define $g(b)$ to be this $a$. Then $f(g(b)) = b$ for all $b$. For $a \in A$, $f(g(f(a))) = f(a)$, and injectivity of $f$ gives $g(f(a)) = a$.

Second, let $g$ exist. If $f(a) = f(a')$, then $a = g(f(a)) = g(f(a')) = a'$, so $f$ is injective. For $b \in B$, $f(g(b)) = b$, so $f$ is surjective.

Third, for the uniqueness, if $g$ and $g'$ are both inverses, then $g = g \circ (f \circ g') = (g \circ f) \circ g' = g'$. $\square$

**Example P1.2.35.** The function $f(x) = 3x + 2 \bmod 7$ is a bijection of $\{0, \dots, 6\}$. Its inverse is $g(y) = 5(y - 2) \bmod 7$, since $3 \cdot 5 = 15 \equiv 1 \pmod 7$, so multiplying by $5$ undoes multiplying by $3$. Check: $g(f(4)) = g(0) = 5 \cdot (-2) \bmod 7 = 4$.

**Example P1.2.36.** The function $n \mapsto n + 1$ from $\mathbb{N}$ to $\{1, 2, 3, \dots\}$ is a bijection with inverse $m \mapsto m - 1$. It is the bijection behind a change of the index of a sum from $n = 0$ to $n = 1$, used in P2.

An inverse function exists only for a bijection, but a function can still be applied to a whole set at once, and the preimage can be read backward even when no inverse exists.

**Definition P1.2.37 (image and preimage).** For $f : A \to B$, $S \subseteq A$ and $T \subseteq B$, the *image* of $S$ is $f(S) = \{f(a) : a \in S\}$, and the *preimage* of $T$ is $f^{-1}(T) = \{a \in A : f(a) \in T\}$. The preimage is defined for every function, also when no inverse function exists.

Lean: `Set.image f S` (written `f '' S`) and `Set.preimage f T` (written `f ⁻¹' T`) (Mathlib).

**Example P1.2.38.** For $f(n) = \lfloor n / 3 \rfloor$ on $\{0, \dots, 9\}$, the image of $\{3, 4, 9\}$ is $\{1, 3\}$ and the preimage of $\{1, 2\}$ is $\{3, 4, 5, 6, 7, 8\}$.

**Example P1.2.39.** For $f(x) = x^2$ on $\mathbb{Z}$, the preimage of $\{4\}$ is $\{-2, 2\}$, the preimage of $\{2\}$ is $\emptyset$, and the image of $\{-3, \dots, 3\}$ is $\{0, 1, 4, 9\}$. Here $f$ has no inverse, yet its preimages are all defined.

How do image and preimage treat the operations of Section 1? The preimage respects all of them, while the image respects unions and only part of the intersection; the missing half is where injectivity enters.

**Theorem P1.2.40 (image and preimage of sets).** For $f : A \to B$:

1. $f(S \cup S') = f(S) \cup f(S')$ and $f^{-1}(T \cup T') = f^{-1}(T) \cup f^{-1}(T')$;
2. $f^{-1}(T \cap T') = f^{-1}(T) \cap f^{-1}(T')$;
3. $f(S \cap S') \subseteq f(S) \cap f(S')$, and equality holds for all $S$, $S'$ if $f$ is injective.

Lean: `Set.image_union`, `Set.preimage_union`, `Set.preimage_inter`, `Set.image_inter_subset` and `Set.image_inter` for injective `f` (Mathlib).

*Proof.* All rules are proofs by elements. Rules 1 and 2 are logic, and rule 3 is where a hypothesis does real work.

Rule 1 for images: $b \in f(S \cup S')$ if and only if $b = f(a)$ for some $a \in S$ or $a \in S'$, which says that $b \in f(S)$ or $b \in f(S')$. Rule 1 for preimages and rule 2: $a \in f^{-1}(T \cup T')$ if and only if $f(a) \in T$ or $f(a) \in T'$, and the same with "and" for the intersection.

Rule 3: if $b = f(a)$ with $a \in S \cap S'$, then $b \in f(S)$ and $b \in f(S')$. Now let $f$ be injective and $b \in f(S) \cap f(S')$. Then $b = f(a) = f(a')$ with $a \in S$ and $a' \in S'$, and injectivity gives $a = a'$, so $a \in S \cap S'$ and $b \in f(S \cap S')$. $\square$

The first example shows that the hypothesis of rule 3 cannot be dropped, and the second that rule 2 needs no such hypothesis.

**Example P1.2.41.** The inclusion in rule 3 may be proper. For $f(x) = x^2$, $S = \{-1\}$ and $S' = \{1\}$, the sets satisfy $S \cap S' = \emptyset$ and $f(S \cap S') = \emptyset$, but $f(S) \cap f(S') = \{1\}$. The proof breaks exactly where it used injectivity: $b = 1$ has two preimages, $-1 \in S$ and $1 \in S'$, which are not equal.

**Example P1.2.42.** For $f(n) = \lfloor n / 3 \rfloor$, $T = \{0, 1\}$ and $T' = \{1, 2\}$: $f^{-1}(T \cap T') = f^{-1}(\{1\}) = \{3, 4, 5\}$, and $f^{-1}(T) \cap f^{-1}(T') = \{0, \dots, 5\} \cap \{3, \dots, 8\} = \{3, 4, 5\}$. Rule 2 needs no injectivity, although this function is not injective.

### Proof

The proofs follow the definitions step by step. An argument about injectivity opens with "let $f(a) = f(a')$", and an argument about surjectivity opens with "let $b \in B$". These two openings are the openings of a proof of a statement with $\forall$, and the next chapters use them again.

The theorem on the inverse is the first place where a proof *builds* a function: it defines $g(b)$ as the unique $a$ with $f(a) = b$, and it needs both halves of bijectivity to do so.

### Examples

**Example P1.2.43 (a sequence).** A sequence $a_0, a_1, a_2, \dots$ of real numbers is a function $a : \mathbb{N} \to \mathbb{R}$, with $a_n$ written for $a(n)$, and a finite sequence $a_1, \dots, a_n$ is a function on $\{1, \dots, n\}$. The sum $\sum_{k=1}^{n} a_k$ of P2 is a sum of the values of such a function, and a change of index $k = j + 1$ is the use of a bijection from $\{0, \dots, n-1\}$ to $\{1, \dots, n\}$.

**Example P1.2.44 (the floor function).** The function $x \mapsto \lfloor x \rfloor$ from $\mathbb{R}$ to $\mathbb{Z}$ is surjective, since $\lfloor m \rfloor = m$ for an integer $m$, but not injective, since $\lfloor 1.2 \rfloor = \lfloor 1.7 \rfloor = 1$. The preimage of $\{3\}$ is the interval $[3, 4)$ and TAOCP Section 1.2.4 studies this function.

**Example P1.2.45 (a count of functions).** The number of functions from a set with $m$ elements to a set with $n$ elements is $n^m$, since each of the $m$ elements has $n$ choices. For $m = 4$ and $n = 6$ this is $6^4 = 1296$. Of these, $6 \cdot 5 \cdot 4 \cdot 3 = 360$ are injective: the first element has $6$ values, the second has $5$ that differ from the first, and so on. Listing all $1296$ functions and testing each for injectivity gives the same $360$. The number of surjections from $5$ elements onto $3$ is $150$, which Section 3 derives with the rule of inclusion and exclusion.

### Exercises

Exercises 1 to 3 apply the definitions to concrete functions. Exercises 4 and 5 extend Theorem P1.2.31 to bijections and ask for an example for a converse. Exercises 6 and 7 extend Theorem P1.2.40, and Exercise 8 asks which linear functions mod $7$ can be undone. Exercise 9 asks whether a function from a set to its set of subsets can reach every subset.

1. [10] For each function from $\mathbb{Z}$ to $\mathbb{Z}$ decide whether it is injective and whether it is surjective: $x \mapsto x + 3$, $x \mapsto x^2$, $x \mapsto 2x$, $x \mapsto \lfloor x / 2 \rfloor$.
2. [12] For $f(n) = n \bmod 5$ on $\{0, \dots, 19\}$, find $f(\{3, 8, 13\})$ and $f^{-1}(\{0\})$.
3. [15] Find $g \circ f$ and $f \circ g$ for $f(n) = 2n$ and $g(n) = n + 3$ on $\mathbb{Z}$, and show that they differ.
4. [15] Prove that the composition of two surjections is a surjection and that the composition of two bijections is a bijection, with $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
5. [M18] Show that if $g \circ f$ is injective, then $f$ is injective, and give an example where $g$ is not injective.
6. [M20] Show that $f(S \cap S') = f(S) \cap f(S')$ for all $S$ and $S'$ only if $f$ is injective. (Take $S$ and $S'$ with one element each.)
7. [M22] Prove that $f^{-1}(\overline{T}) = \overline{f^{-1}(T)}$, where the complements are in $B$ and in $A$.
8. [M22] Find the inverse of $x \mapsto 5x + 1$ on $\{0, \dots, 6\}$ with arithmetic mod $7$. Find all $a$ in $\{0, \dots, 6\}$ for which $x \mapsto ax + 1 \bmod 7$ is a bijection, and prove that your list is complete.
9. [M30] Let $A$ be a set and $f : A \to \mathcal{P}(A)$ a function. Show that $f$ is not surjective, by considering $\{a \in A : a \notin f(a)\}$.

### Lean

In Lean a function is a term, and a proof about it follows the definitions. To show that a function is injective, introduce two arguments and the hypothesis that their values agree; to show that it is surjective, introduce a value and give a witness. For finite types a concrete claim can be settled by computation, for example `example : Function.Injective (fun x : Fin 7 => 3 * x + 2) := by decide`, where the arithmetic on `Fin 7` is the arithmetic mod $7$ of the type.

### Notes and history

The idea of a function as a rule with a domain goes back to Euler and Dirichlet. The definition by sets of pairs is from the twentieth century. The words injective, surjective and bijective come from the Bourbaki group in the middle of the twentieth century. Exercise 9 is Cantor's theorem, and its proof by the set of elements that are not in their own image is the diagonal argument of Cantor, from 1891.

TAOCP uses bijections for the change of the index in a sum (Section 1.2.3) and for the correspondence between permutations and their inversion tables (Section 5.1.1). A table of a hash function is a function from keys to places, and the question of Section 3, whether it is injective, is the question of collisions.
