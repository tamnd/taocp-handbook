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

Numbers are not the only things built one step at a time. A list is built by putting a new first item on a shorter list, and a tree by joining two smaller trees under a new node. The definition below says in general what such a construction is, and the clause that closes it is the one that makes proofs possible: an object belongs to the set only if finitely many uses of the rules produce it.

**Definition P1.6.12 (a recursively defined set).** A set is defined recursively by *constructors*: a list of rules of the form "this is an element" (base rules) and "if $x_1, \dots, x_k$ are elements, so is $c(x_1, \dots, x_k)$" (step rules), together with the clause that *nothing else is an element*. The elements are exactly the objects that are built by finitely many uses of the rules.

**Definition P1.6.13 (lists).** Let $A$ be a set (of *letters*). The set $A^*$ of *lists* over $A$ is defined by two rules: the *empty list* $\mathrm{nil}$ is a list, and if $a \in A$ and $x$ is a list then $\mathrm{cons}(a, x)$ is a list. Write $[a_1, \dots, a_n]$ for $\mathrm{cons}(a_1, \mathrm{cons}(a_2, \dots \mathrm{cons}(a_n, \mathrm{nil})))$.

Lean: the type `List α` with the constructors `List.nil` and `List.cons` (Lean core).

A function out of a recursively defined set is defined by giving one equation for each constructor, and the equations then cover every object exactly once. Three functions on lists show the pattern, and the third has a cost that the examples will return to.

**Definition P1.6.14 (functions on lists).** A function on lists is defined by one case for each constructor.

- *Length*: $\mathrm{len}(\mathrm{nil}) = 0$ and $\mathrm{len}(\mathrm{cons}(a, x)) = 1 + \mathrm{len}(x)$.
- *Append*: $\mathrm{app}(\mathrm{nil}, y) = y$ and $\mathrm{app}(\mathrm{cons}(a, x), y) = \mathrm{cons}(a, \mathrm{app}(x, y))$.
- *Reverse*: $\mathrm{rev}(\mathrm{nil}) = \mathrm{nil}$ and $\mathrm{rev}(\mathrm{cons}(a, x)) = \mathrm{app}(\mathrm{rev}(x), [a])$.

Lean: `List.length`, `List.append` (written `++`) and `List.reverse`, with `List.length_append`, `List.reverse_append`, `List.reverse_reverse` and `List.append_assoc` for the laws below.

**Example P1.6.15.** The equations are rewriting rules that peel one letter at a time: $\mathrm{app}([1, 2], [3]) = [1, 2, 3]$, and $\mathrm{rev}([1, 2, 3]) = \mathrm{app}(\mathrm{rev}([2, 3]), [1]) = \mathrm{app}(\mathrm{app}(\mathrm{rev}([3]), [2]), [1]) = [3, 2, 1]$, in which each letter in turn is moved to the end of what follows it.

**Theorem P1.6.16 (the principle of structural induction for lists).** Let $P(x)$ be a statement about lists. If $P(\mathrm{nil})$ holds, and for all $a \in A$ and lists $x$ the statement $P(x) \to P(\mathrm{cons}(a, x))$ holds, then $P(x)$ holds for every list $x$.

Lean: the tactic `induction xs with | nil => ... | cons a xs ih => ...` (Lean core).

*Proof.* Every list has a length $n \ge 0$ (the number of uses of $\mathrm{cons}$), so ordinary induction on $n$ is available. Prove by induction on $n$ that $P(x)$ holds for each list of length $n$. For $n = 0$ the list is $\mathrm{nil}$. A list of length $n + 1$ is $\mathrm{cons}(a, x)$ with $x$ of length $n$, for which $P(x)$ holds by the hypothesis of the induction, and the step gives $P(\mathrm{cons}(a, x))$. $\square$

With the principle in hand, the algebra of lists can be settled. The five laws below say that append is associative with an empty list at its end, that length counts, and that reversing twice does nothing. They are proved in an order in which each law is used by the next, and each proof follows the single idea that the induction runs on the first argument of $\mathrm{app}$, the argument that the definition takes apart.

**Theorem P1.6.17 (laws of lists).** For all lists $x, y, z$:

1. $\mathrm{app}(x, \mathrm{nil}) = x$;
2. $\mathrm{app}(\mathrm{app}(x, y), z) = \mathrm{app}(x, \mathrm{app}(y, z))$;
3. $\mathrm{len}(\mathrm{app}(x, y)) = \mathrm{len}(x) + \mathrm{len}(y)$;
4. $\mathrm{rev}(\mathrm{app}(x, y)) = \mathrm{app}(\mathrm{rev}(y), \mathrm{rev}(x))$;
5. $\mathrm{rev}(\mathrm{rev}(x)) = x$.

*Proof.* Each law is proved by structural induction on $x$, using the definitions; in each case the induction hypothesis is the law for the shorter list $x$.

1. For $x = \mathrm{nil}$: $\mathrm{app}(\mathrm{nil}, \mathrm{nil}) = \mathrm{nil}$. For $\mathrm{cons}(a, x)$: $\mathrm{app}(\mathrm{cons}(a, x), \mathrm{nil}) = \mathrm{cons}(a, \mathrm{app}(x, \mathrm{nil})) = \mathrm{cons}(a, x)$ by the hypothesis.
2. For $x = \mathrm{nil}$ both sides equal $\mathrm{app}(y, z)$. For $\mathrm{cons}(a, x)$ both sides are $\mathrm{cons}(a, \mathrm{app}(\mathrm{app}(x, y), z))$ and $\mathrm{cons}(a, \mathrm{app}(x, \mathrm{app}(y, z)))$, which are equal by the hypothesis.
3. For $\mathrm{nil}$: $\mathrm{len}(y) = 0 + \mathrm{len}(y)$. For $\mathrm{cons}(a, x)$: $1 + \mathrm{len}(\mathrm{app}(x, y)) = 1 + \mathrm{len}(x) + \mathrm{len}(y)$.
4. For $\mathrm{nil}$: $\mathrm{rev}(y) = \mathrm{app}(\mathrm{rev}(y), \mathrm{nil})$ by law 1. For $\mathrm{cons}(a, x)$: $\mathrm{rev}(\mathrm{cons}(a, \mathrm{app}(x, y))) = \mathrm{app}(\mathrm{rev}(\mathrm{app}(x, y)), [a]) = \mathrm{app}(\mathrm{app}(\mathrm{rev}(y), \mathrm{rev}(x)), [a])$, which by law 2 is $\mathrm{app}(\mathrm{rev}(y), \mathrm{app}(\mathrm{rev}(x), [a])) = \mathrm{app}(\mathrm{rev}(y), \mathrm{rev}(\mathrm{cons}(a, x)))$.
5. For $\mathrm{nil}$ it is immediate. For $\mathrm{cons}(a, x)$: $\mathrm{rev}(\mathrm{rev}(\mathrm{cons}(a, x))) = \mathrm{rev}(\mathrm{app}(\mathrm{rev}(x), [a])) = \mathrm{app}(\mathrm{rev}([a]), \mathrm{rev}(\mathrm{rev}(x))) = \mathrm{app}([a], x) = \mathrm{cons}(a, x)$, by law 4 and the hypothesis. $\square$

Law 4 uses laws 1 and 2, and law 5 uses law 4, which is why the laws stand in this order.

**Definition P1.6.18 (full binary trees).** The set of *binary trees* is defined by two rules: a *leaf* $\bullet$ is a tree, and if $L$ and $R$ are trees, then the *node* $\mathrm{node}(L, R)$ is a tree. A node is an *internal node*, and $L$ and $R$ are its *left* and *right subtrees*.

Lean: `inductive BTree | leaf : BTree | node : BTree → BTree → BTree`, with `induction t with` as the principle.

**Definition P1.6.19 (functions on trees).**

- *Leaves*: $\ell(\bullet) = 1$ and $\ell(\mathrm{node}(L, R)) = \ell(L) + \ell(R)$.
- *Internal nodes*: $i(\bullet) = 0$ and $i(\mathrm{node}(L, R)) = 1 + i(L) + i(R)$.
- *Height*: $h(\bullet) = 0$ and $h(\mathrm{node}(L, R)) = 1 + \max(h(L), h(R))$.

**Theorem P1.6.20 (structural induction for trees).** If $P(\bullet)$ holds, and $P(L) \wedge P(R) \to P(\mathrm{node}(L, R))$ for all trees $L$ and $R$, then $P(T)$ holds for every tree $T$.

*Proof.* The idea is strong induction on the number of nodes (internal and leaves) of $T$. The subtrees $L$ and $R$ of $\mathrm{node}(L, R)$ have fewer nodes than the tree, so the strong hypothesis applies to both, and the step of the statement then gives the result for the tree. A tree with one node is a leaf, the base. $\square$

**Theorem P1.6.21 (counting in trees).** For every tree $T$: $\ell(T) = i(T) + 1$ and $\ell(T) \le 2^{h(T)}$.

*Proof.* By structural induction. For the leaf: $1 = 0 + 1$ and $1 \le 2^0$. For $\mathrm{node}(L, R)$ with the hypothesis for $L$ and $R$, the first equation adds up the two parts, and the second uses that the larger height governs:

- $\ell = \ell(L) + \ell(R) = (i(L) + 1) + (i(R) + 1) = (1 + i(L) + i(R)) + 1 = i + 1$;
- $\ell = \ell(L) + \ell(R) \le 2^{h(L)} + 2^{h(R)} \le 2 \cdot 2^{\max(h(L), h(R))} = 2^{1 + \max(h(L), h(R))} = 2^h$. $\square$

**Example P1.6.22.** The tree $\mathrm{node}(\mathrm{node}(\bullet, \bullet), \bullet)$ has $3$ leaves, $2$ internal nodes and height $2$, and $3 = 2 + 1$ and $3 \le 2^2$. The number of trees with $n$ internal nodes is $1, 1, 2, 5, 14, 42, 132, 429$ for $n = 0, \dots, 7$. These are the Catalan numbers, and each is the sum over the possible sizes of the left subtree of the product of the counts for the two subtrees; for instance $5 = 1\cdot2 + 1\cdot1 + 2\cdot1$.

### Proof

A proof by structural induction has one case for each constructor, and in the case of a constructor with subobjects it assumes the statement for each subobject. The method is correct because every object is built in finitely many steps, as shown for lists.

The choice of the object of the induction matters. The laws above are proved by induction on $x$, the first argument of $\mathrm{app}$, and not on $y$, because the definition of $\mathrm{app}$ recurses on the first argument; an induction on $y$ would never unfold the definition. The rule is to induct on the argument that the function recurses on.

A proof that gets stuck usually lacks a lemma. In law 4 the base case needs $\mathrm{app}(\mathrm{rev}(y), \mathrm{nil}) = \mathrm{rev}(y)$, which the definitions do not give; when an expression refuses to simplify, find the lemma that simplifies it and prove the lemma first.

### Examples

**Example P1.6.23 (the number of nodes).** A tree has $\ell + i = 2i + 1$ nodes in all. So a tree with $10$ leaves has $9$ internal nodes and $19$ nodes in all. Since $\ell \le 2^h$, a tree with $n$ leaves has height at least $\lceil \log_2 n \rceil$; for $n = 10$ the height is at least $4$, because $2^3 = 8 < 10$.

**Example P1.6.24 (the reverse takes quadratic time).** The definition of $\mathrm{rev}$ calls $\mathrm{app}$ on the list $\mathrm{rev}(x)$ of the tail, so the number of cons steps that $\mathrm{app}$ performs to reverse a list of $n$ elements is $0 + 1 + \cdots + (n - 1) = n(n - 1)/2$, by the formula of Chapter 4. For $n = 100$ it is $4950$. An accumulator repairs this: $\mathrm{rv}(\mathrm{nil}, y) = y$ and $\mathrm{rv}(\mathrm{cons}(a, x), y) = \mathrm{rv}(x, \mathrm{cons}(a, y))$, with $\mathrm{rev}(x) = \mathrm{rv}(x, \mathrm{nil})$, and it takes one step for each element. Its correctness is the statement $\mathrm{rv}(x, y) = \mathrm{app}(\mathrm{rev}(x), y)$ for all $x$ and $y$, a stronger claim in the sense of Chapter 4, Section 2. The plain claim $\mathrm{rv}(x, \mathrm{nil}) = \mathrm{rev}(x)$ cannot be proved by induction on $x$, because the second argument changes from $\mathrm{nil}$ to something else after one step, and the hypothesis would not apply.

**Example P1.6.25 (arithmetic expressions).** The expressions built from numbers and the operations $+$ and $\times$ are a recursively defined set: a number is an expression, and if $e$ and $f$ are expressions so are $(e + f)$ and $(e \times f)$. Claim: each expression has an equal number of left and right brackets, and the number of operators is one less than the number of numbers. Both are proved by structural induction, as for trees: the second is the law $\ell = i + 1$ where the numbers are the leaves and the operators are the internal nodes.

### Exercises

Exercise 1 evaluates the definitions, and Exercises 2 to 4 and 6 prove the laws of lists in increasing difficulty. Exercises 5, 7 and 9 treat trees. Exercise 8 tests the idea of a stronger claim, and Exercise 10 asks for an induction whose hypothesis carries two properties at once.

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

Lean states the principle of structural induction for every inductive type, so a list or a tree needs only its declaration, and a law is proved by an induction with one case for each constructor. For lists the library knows the laws of length, append and reverse, so the simplifier finishes many cases. The exact script for the tree laws depends on the definitions, so write the functions first and test the script in the version in use.

### Notes and history

The definition of a set by constructors and the principle of structural induction were made precise in the work of Burstall (1969), who used it for proofs of programs. The type of lists with nil and cons is the base of the language Lisp (McCarthy, 1958). TAOCP treats lists and trees in Chapter 2 of Volume 1, and the identity $\ell = i + 1$ is the fact that an extended binary tree with $n$ internal nodes has $n + 1$ external nodes (Section 2.3).
