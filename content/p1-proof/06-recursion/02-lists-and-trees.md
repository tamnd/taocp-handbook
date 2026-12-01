---
title: Lists and trees
sources: [Vel19, LLM18]
reads_with: [Vel19:6.3, LLM18:6.3, LLM18:7.1]
requires: [P1.4, P1.5, P1.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Lists and trees

### Statement

**Definition P1.6.12 (a recursively defined set).** A set is defined recursively by *constructors*: a list of rules of the form "this is an element" (base rules) and "if $x_1, \dots, x_k$ are elements, so is $c(x_1, \dots, x_k)$" (step rules), together with the clause that *nothing else is an element*. The elements are exactly the objects that are built by finitely many uses of the rules.

**Definition P1.6.13 (lists).** Let $A$ be a set (of *letters*). The set $A^*$ of *lists* over $A$ is defined by two rules: the *empty list* $\mathrm{nil}$ is a list, and if $a \in A$ and $x$ is a list then $\mathrm{cons}(a, x)$ is a list. Write $[a_1, \dots, a_n]$ for $\mathrm{cons}(a_1, \mathrm{cons}(a_2, \dots \mathrm{cons}(a_n, \mathrm{nil})))$.

Lean: the type `List α` with the constructors `List.nil` and `List.cons` (Lean core).

**Definition P1.6.14 (functions on lists).** A function on lists is defined by one case for each constructor.

- *Length*: $\mathrm{len}(\mathrm{nil}) = 0$ and $\mathrm{len}(\mathrm{cons}(a, x)) = 1 + \mathrm{len}(x)$.
- *Append*: $\mathrm{app}(\mathrm{nil}, y) = y$ and $\mathrm{app}(\mathrm{cons}(a, x), y) = \mathrm{cons}(a, \mathrm{app}(x, y))$.
- *Reverse*: $\mathrm{rev}(\mathrm{nil}) = \mathrm{nil}$ and $\mathrm{rev}(\mathrm{cons}(a, x)) = \mathrm{app}(\mathrm{rev}(x), [a])$.

Lean: `List.length`, `List.append` (written `++`) and `List.reverse`, with `List.length_append`, `List.reverse_append`, `List.reverse_reverse` and `List.append_assoc` for the laws below.

**Example P1.6.15.** $\mathrm{app}([1, 2], [3]) = [1, 2, 3]$ and $\mathrm{rev}([1, 2, 3]) = \mathrm{app}(\mathrm{rev}([2, 3]), [1]) = \mathrm{app}(\mathrm{app}(\mathrm{rev}([3]), [2]), [1]) = [3, 2, 1]$.

**Theorem P1.6.16 (the principle of structural induction for lists).** Let $P(x)$ be a statement about lists. If $P(\mathrm{nil})$ holds, and for all $a \in A$ and lists $x$ the statement $P(x) \to P(\mathrm{cons}(a, x))$ holds, then $P(x)$ holds for every list $x$.

Lean: the tactic `induction xs with | nil => ... | cons a xs ih => ...` (Lean core).

*Proof.* Every list has a length $n \ge 0$ (the number of uses of $\mathrm{cons}$). Prove by induction on $n$ that $P(x)$ holds for each list of length $n$. For $n = 0$ the list is $\mathrm{nil}$. A list of length $n + 1$ is $\mathrm{cons}(a, x)$ with $x$ of length $n$, for which $P(x)$ holds by the hypothesis of the induction, and the step gives $P(\mathrm{cons}(a, x))$. $\square$

**Theorem P1.6.17 (laws of lists).** For all lists $x, y, z$:

1. $\mathrm{app}(x, \mathrm{nil}) = x$;
2. $\mathrm{app}(\mathrm{app}(x, y), z) = \mathrm{app}(x, \mathrm{app}(y, z))$;
3. $\mathrm{len}(\mathrm{app}(x, y)) = \mathrm{len}(x) + \mathrm{len}(y)$;
4. $\mathrm{rev}(\mathrm{app}(x, y)) = \mathrm{app}(\mathrm{rev}(y), \mathrm{rev}(x))$;
5. $\mathrm{rev}(\mathrm{rev}(x)) = x$.

*Proof.* Each by structural induction on $x$, using the definitions.

1. For $x = \mathrm{nil}$: $\mathrm{app}(\mathrm{nil}, \mathrm{nil}) = \mathrm{nil}$. For $\mathrm{cons}(a, x)$: $\mathrm{app}(\mathrm{cons}(a, x), \mathrm{nil}) = \mathrm{cons}(a, \mathrm{app}(x, \mathrm{nil})) = \mathrm{cons}(a, x)$ by the hypothesis.
2. For $x = \mathrm{nil}$ both sides equal $\mathrm{app}(y, z)$. For $\mathrm{cons}(a, x)$ both sides are $\mathrm{cons}(a, \mathrm{app}(\mathrm{app}(x, y), z))$ and $\mathrm{cons}(a, \mathrm{app}(x, \mathrm{app}(y, z)))$, which are equal by the hypothesis.
3. For $\mathrm{nil}$: $\mathrm{len}(y) = 0 + \mathrm{len}(y)$. For $\mathrm{cons}(a, x)$: $1 + \mathrm{len}(\mathrm{app}(x, y)) = 1 + \mathrm{len}(x) + \mathrm{len}(y)$.
4. For $\mathrm{nil}$: $\mathrm{rev}(y) = \mathrm{app}(\mathrm{rev}(y), \mathrm{nil})$ by law 1. For $\mathrm{cons}(a, x)$: $\mathrm{rev}(\mathrm{cons}(a, \mathrm{app}(x, y))) = \mathrm{app}(\mathrm{rev}(\mathrm{app}(x, y)), [a]) = \mathrm{app}(\mathrm{app}(\mathrm{rev}(y), \mathrm{rev}(x)), [a])$, which by law 2 is $\mathrm{app}(\mathrm{rev}(y), \mathrm{app}(\mathrm{rev}(x), [a])) = \mathrm{app}(\mathrm{rev}(y), \mathrm{rev}(\mathrm{cons}(a, x)))$.
5. For $\mathrm{nil}$ it is immediate. For $\mathrm{cons}(a, x)$: $\mathrm{rev}(\mathrm{rev}(\mathrm{cons}(a, x))) = \mathrm{rev}(\mathrm{app}(\mathrm{rev}(x), [a])) = \mathrm{app}(\mathrm{rev}([a]), \mathrm{rev}(\mathrm{rev}(x))) = \mathrm{app}([a], x) = \mathrm{cons}(a, x)$, by law 4 and the hypothesis. $\square$

The order of the laws is the order of their proofs: law 4 uses laws 1 and 2, and law 5 uses law 4.

**Definition P1.6.18 (full binary trees).** The set of *binary trees* is defined by two rules: a *leaf* $\bullet$ is a tree, and if $L$ and $R$ are trees, then the *node* $\mathrm{node}(L, R)$ is a tree. A node is an *internal node*, and $L$ and $R$ are its *left* and *right subtrees*.

Lean: `inductive BTree | leaf : BTree | node : BTree → BTree → BTree`, with `induction t with` as the principle.

**Definition P1.6.19 (functions on trees).**

- *Leaves*: $\ell(\bullet) = 1$ and $\ell(\mathrm{node}(L, R)) = \ell(L) + \ell(R)$.
- *Internal nodes*: $i(\bullet) = 0$ and $i(\mathrm{node}(L, R)) = 1 + i(L) + i(R)$.
- *Height*: $h(\bullet) = 0$ and $h(\mathrm{node}(L, R)) = 1 + \max(h(L), h(R))$.

**Theorem P1.6.20 (structural induction for trees).** If $P(\bullet)$ holds, and $P(L) \wedge P(R) \to P(\mathrm{node}(L, R))$ for all trees $L$ and $R$, then $P(T)$ holds for every tree $T$.

*Proof.* By strong induction on the number of nodes (internal and leaves) of $T$: the subtrees $L$ and $R$ of $\mathrm{node}(L, R)$ have fewer nodes than the tree, so the strong hypothesis applies to both. $\square$

**Theorem P1.6.21 (counting in trees).** For every tree $T$: $\ell(T) = i(T) + 1$ and $\ell(T) \le 2^{h(T)}$.

*Proof.* By structural induction. For the leaf: $1 = 0 + 1$ and $1 \le 2^0$. For $\mathrm{node}(L, R)$ with the hypothesis for $L$ and $R$:

- $\ell = \ell(L) + \ell(R) = (i(L) + 1) + (i(R) + 1) = (1 + i(L) + i(R)) + 1 = i + 1$;
- $\ell = \ell(L) + \ell(R) \le 2^{h(L)} + 2^{h(R)} \le 2 \cdot 2^{\max(h(L), h(R))} = 2^{1 + \max(h(L), h(R))} = 2^h$. $\square$

**Example P1.6.22.** The tree $\mathrm{node}(\mathrm{node}(\bullet, \bullet), \bullet)$ has $3$ leaves, $2$ internal nodes and height $2$, and $3 = 2 + 1$ and $3 \le 2^2$. The number of trees with $n$ internal nodes is $1, 1, 2, 5, 14, 42, 132, 429$ for $n = 0, \dots, 7$ (the Catalan numbers, computed by a program that counts the choices of the sizes of the subtrees).

### Proof

A proof by structural induction has the plan: *name the principle and the statement; one case for each constructor; in the case of a constructor with subobjects, assume the statement for each subobject*. The base cases are the constructors without subobjects (nil, leaf). The proof is correct because every object is built in finitely many steps, and so the principle follows from the induction on the number of steps, as shown for lists.

The choice of the object of the induction matters. The laws above are proved by induction on $x$, the first argument of $\mathrm{app}$, and not on $y$, because the definition of $\mathrm{app}$ recurses on the first argument. An induction on $y$ would not unfold the definition. A rule: *induct on the argument that the function recurses on*.

An *auxiliary lemma* is often needed, as law 1 for law 4. If a proof by induction gets stuck on an expression that the definitions do not simplify, find the lemma that simplifies it and prove the lemma first.

### Examples

**Example P1.6.23 (the number of nodes).** A tree has $\ell + i = 2i + 1$ nodes in all. So a tree with $10$ leaves has $9$ internal nodes and $19$ nodes in all. Since $\ell \le 2^h$, a tree with $n$ leaves has height at least $\lceil \log_2 n \rceil$. For $n = 10$ the height is at least $4$.

**Example P1.6.24 (the reverse takes quadratic time).** The definition of $\mathrm{rev}$ calls $\mathrm{app}$ on a list of the length of $\mathrm{rev}(x)$, so the number of cons steps that $\mathrm{app}$ performs to reverse a list of $n$ elements is $0 + 1 + \cdots + (n - 1) = n(n - 1)/2$, by the formula of Chapter 4. For $n = 100$ it is $4950$. A better definition uses an *accumulator*: $\mathrm{rv}(\mathrm{nil}, y) = y$ and $\mathrm{rv}(\mathrm{cons}(a, x), y) = \mathrm{rv}(x, \mathrm{cons}(a, y))$, with $\mathrm{rev}(x) = \mathrm{rv}(x, \mathrm{nil})$. Its correctness is the statement $\mathrm{rv}(x, y) = \mathrm{app}(\mathrm{rev}(x), y)$ for all $x$ and $y$, a stronger claim in the sense of Chapter 4, Section 2: the plain claim $\mathrm{rv}(x, \mathrm{nil}) = \mathrm{rev}(x)$ cannot be proved by induction on $x$ since the second argument changes.

**Example P1.6.25 (arithmetic expressions).** The expressions built from numbers and the operations $+$ and $\times$ are a recursively defined set: a number is an expression, and if $e$ and $f$ are expressions so are $(e + f)$ and $(e \times f)$. Claim: each expression has an equal number of left and right brackets, and the number of operators is one less than the number of numbers. Both are proved by structural induction, as for trees: the second is the law $\ell = i + 1$ where the numbers are the leaves.

### Exercises

1. [10] Compute $\mathrm{app}([1, 2], [3, 4])$, $\mathrm{rev}([1, 2, 3, 4])$ and $\mathrm{len}([5, 6, 7])$ from the definitions.
2. [12] Prove law 1: $\mathrm{app}(x, \mathrm{nil}) = x$.
3. [14] Prove law 2, the associativity of the append.
4. [14] Prove law 3, the length of an append, and find the length of $\mathrm{rev}(x)$ in terms of the length of $x$.
5. [15] Prove that a tree with $i$ internal nodes has $2i + 1$ nodes in all, and find the number of nodes of a tree with $50$ leaves.
6. [M18] Prove law 4 and law 5 for the reverse.
7. [M20] Prove that a tree of height $h$ has at most $2^h$ leaves and at most $2^{h+1} - 1$ nodes in all.
8. [M22] Define $\mathrm{rv}(x, y)$ by the accumulator rule and prove that $\mathrm{rv}(x, y) = \mathrm{app}(\mathrm{rev}(x), y)$ for all lists. Deduce that $\mathrm{rv}(x, \mathrm{nil}) = \mathrm{rev}(x)$.
9. [M25] List the five trees with $3$ internal nodes and compute the height and the number of leaves of each.
10. [M25] Let the set $S$ of strings of brackets be defined by: the empty string is in $S$; if $u$ and $v$ are in $S$, so is $(u)v$. Prove that each string in $S$ has equally many left and right brackets, and that in each initial segment the number of left brackets is at least that of the right ones.

### Lean

For lists, `induction xs with | nil => simp | cons a xs ih => simp [ih]` proves many of the laws above, and `simp` knows `List.length_append`, `List.reverse_append` and `List.reverse_reverse`. For a new type of trees the statement `inductive BTree` with the two constructors produces the induction principle, and the proof of $\ell = i + 1$ is `induction t with | leaf => ... | node l r ihl ihr => ...` with the functions `leaves` and `internal` defined by the equations of the text. The exact script depends on the definitions, so write the two functions first and test the script in the version that you use.

### Notes and history

The definition of a set by constructors and the principle of structural induction were made precise in the work of Burstall (1969), who used it for proofs of programs. The type of lists with nil and cons is the base of the language Lisp (McCarthy, 1958). TAOCP treats lists and trees in Chapter 2 of Volume 1, and the identity $\ell = i + 1$ is the fact that an extended binary tree with $n$ internal nodes has $n + 1$ external nodes (Section 2.3).
