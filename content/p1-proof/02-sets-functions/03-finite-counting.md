---
title: Finite sets and counting
sources: [Vel19, LLM18]
reads_with: [Vel19:5.3, Vel19:6.2, LLM18:4.4, LLM18:15]
requires: [P1.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Finite sets and counting

### Statement

To count the elements of a set without listing them, a proof compares the set with one whose size is known, and the comparison is a bijection. The three rules of counting that every later chapter uses come from this one idea, and so does the pigeonhole principle: a set cannot be mapped into a smaller set with no repeat.

**Definition P1.2.46 (finite set, size).** A set $A$ is *finite* with *size* $n$, written $|A| = n$, when there is a bijection from $\{1, 2, \dots, n\}$ onto $A$. The empty set has size $0$. A set that is not finite is *infinite*.

Lean: `Finset` with `Finset.card`, and `Fintype.card` for a finite type (Mathlib).

**Example P1.2.47.** $|\{a, b, c\}| = 3$, with the bijection $1 \mapsto a$, $2 \mapsto b$, $3 \mapsto c$. The set $\{x \in \mathbb{Z} : x^2 < 20\}$ has size $9$.

**Example P1.2.48.** The set $\mathbb{N}$ is infinite. Exercise 10 shows that no function from a finite set into itself is injective without being surjective, while $n \mapsto n + 1$ maps $\mathbb{N}$ into itself, injectively and not onto.

Size is defined through one bijection, so the first thing to check is that any other bijection gives the same answer.

**Theorem P1.2.49 (the bijection rule).** If $A$ and $B$ are finite and there is a bijection $f : A \to B$, then $|A| = |B|$.

Lean: `Finset.card_bij` and `Finset.card_nbij` (Mathlib).

*Proof.* The idea is to follow the bijection from $\{1, \dots, n\}$ to $A$ by $f$. Let $|A| = n$ with the bijection $h : \{1, \dots, n\} \to A$. Then $f \circ h$ is a bijection from $\{1, \dots, n\}$ onto $B$, by the theorem on composition of maps in Section 2. So $|B| = n$. $\square$

**Example P1.2.50.** The bijection $n \mapsto n + 4$ maps $\{1, \dots, 6\}$ onto $\{5, \dots, 10\}$, so the second set has $6$ elements. The map $S \mapsto \{1, \dots, 4\} \setminus S$ is a bijection from the set of subsets of $\{1, 2, 3, 4\}$ of size $1$ onto those of size $3$, so there are as many of one as of the other.

**Example P1.2.51.** The map that sends a subset $S$ of $\{1, \dots, n\}$ to the bit string $b_1 \dots b_n$ with $b_i = [i \in S]$ is a bijection from $\mathcal{P}(\{1, \dots, n\})$ onto $\{0, 1\}^n$. Its inverse sends a string to the set of the positions of its ones.

The bijection rule lets a hard count be replaced by an easy one. The sum rule is the first count that it makes possible: it splits a set into disjoint parts.

**Theorem P1.2.52 (the sum rule).** Let $A$ and $B$ be finite and disjoint. Then $A \cup B$ is finite and $|A \cup B| = |A| + |B|$. More generally, for pairwise disjoint finite sets $A_1, \dots, A_k$, $|A_1 \cup \dots \cup A_k| = |A_1| + \dots + |A_k|$.

Lean: `Finset.card_union_of_disjoint` and `Finset.card_biUnion` (Mathlib).

*Proof.* The idea is to number the elements of $A$ first and then those of $B$. Let $h : \{1, \dots, m\} \to A$ and $g : \{1, \dots, n\} \to B$ be bijections. Define $u : \{1, \dots, m + n\} \to A \cup B$ by $u(i) = h(i)$ for $i \le m$ and $u(i) = g(i - m)$ for $i > m$.

The function $u$ is injective: two values from the same part are different since $h$ and $g$ are injective, and a value of $A$ never equals a value of $B$, since $A$ and $B$ are disjoint. It is surjective, since each element of $A \cup B$ is in $A$ or in $B$. So $|A \cup B| = m + n$.

The case of $k$ sets follows by repeated use of the case of two sets, since $A_1 \cup \dots \cup A_{k-1}$ is disjoint from $A_k$ (Chapter 4 makes this induction precise). $\square$

**Example P1.2.53.** The integers from $1$ to $20$ split into three disjoint parts: the primes $\{2, 3, 5, 7, 11, 13, 17, 19\}$ with $8$ elements, the number $1$, and the composites, which are $20 - 8 - 1 = 11$ in number: $4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20$. Counting the parts that are easy to list gives the one that is not.

**Example P1.2.54.** The bit strings of length $4$ with at most one $1$ are the string $0000$ and the four strings with one $1$. By the sum rule there are $1 + 4 = 5$.

The sum rule adds counts when a choice is made once. When a choice is made at each of two stages, the counts multiply, and the product rule says so.

**Theorem P1.2.55 (the product rule).** If $A$ and $B$ are finite, then $|A \times B| = |A| \cdot |B|$. If $|A| = m$, then $|A^n| = m^n$.

Lean: `Finset.card_product` and `Fintype.card_prod` (Mathlib).

*Proof.* The product is a union of $|A|$ disjoint copies of $B$, one for each first coordinate, and the sum rule adds them. For each $a \in A$ let $B_a = \{(a, b) : b \in B\}$. The map $b \mapsto (a, b)$ is a bijection from $B$ onto $B_a$, so $|B_a| = |B|$. The sets $B_a$ for different $a$ are disjoint, and their union is $A \times B$. By the sum rule, $|A \times B|$ is the sum of $|A|$ numbers, each equal to $|B|$, so it is $|A| \cdot |B|$.

The second claim follows by repeated use, since $A^n = A^{n-1} \times A$ up to the bijection $((a_1, \dots, a_{n-1}), a_n) \mapsto (a_1, \dots, a_n)$. $\square$

**Example P1.2.56.** A code has three letters from $\{A, \dots, Z\}$, then three digits. There are $26^3 \cdot 10^3 = 17{,}576{,}000$ codes.

**Example P1.2.57.** The number of functions from an $m$-set $A$ to an $n$-set $B$ is $n^m$. A function is the list $(f(a_1), \dots, f(a_m)) \in B^m$, and the map from the function to the list is a bijection, so the product rule applies. For $m = 3$ and $n = 2$ the count is $8$.

The bit strings of Example P1.2.51 and the product rule together count all the subsets of a set.

**Theorem P1.2.58 (subsets).** A set with $n$ elements has $2^n$ subsets.

Lean: `Finset.card_powerset` (Mathlib).

*Proof.* The map of Example P1.2.51 is a bijection from $\mathcal{P}(A)$ onto $\{0, 1\}^n$, once the elements of $A$ are written as $a_1, \dots, a_n$. By the product rule $|\{0, 1\}^n| = 2^n$, and by the bijection rule $|\mathcal{P}(A)| = 2^n$. $\square$

**Example P1.2.59.** $\{1, 2, 3\}$ has $2^3 = 8$ subsets, as the list in Section 1 shows. The set $\{1, \dots, 10\}$ has $1024$ subsets, and $\binom{10}{4} = 210$ of them have four elements.

The sum rule needs the parts to be disjoint. When two sets overlap, it counts the overlap twice, and inclusion and exclusion corrects for it.

**Theorem P1.2.60 (inclusion and exclusion).** For finite sets $A$, $B$ and $C$:

1. $|A \cup B| = |A| + |B| - |A \cap B|$;
2. $|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|$.

Lean: `Finset.card_union_add_card_inter` for rule 1; rule 2 follows from it used twice, as in the proof (Mathlib).

*Proof.* Rule 1 comes from cutting $A \cup B$ into disjoint pieces, and rule 2 from applying rule 1 twice.

Rule 1. The sets $A$ and $B \setminus A$ are disjoint with union $A \cup B$, so $|A \cup B| = |A| + |B \setminus A|$. The sets $B \setminus A$ and $A \cap B$ are disjoint with union $B$, so $|B \setminus A| = |B| - |A \cap B|$. Combine.

Rule 2. Use rule 1 for $A \cup B$ and $C$: $|A \cup B \cup C| = |A \cup B| + |C| - |(A \cup B) \cap C|$. Now $(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$, and rule 1 gives $|(A \cap C) \cup (B \cap C)| = |A \cap C| + |B \cap C| - |A \cap B \cap C|$. Substitute $|A \cup B|$ from rule 1 and collect the terms. $\square$

**Example P1.2.61.** Among the integers $1, \dots, 200$, let $A$ be the multiples of $3$ and $B$ the multiples of $7$. Then $|A| = 66$, $|B| = 28$ and $|A \cap B| = 9$, the multiples of $21$. The count of multiples of $3$ or $7$ is $66 + 28 - 9 = 85$. Without the correction the sum $94$ would count each of the $9$ multiples of $21$ twice.

**Example P1.2.62.** Among $1, \dots, 100$, the multiples of $2$, $3$ or $5$ number $50 + 33 + 20 - 16 - 10 - 6 + 3 = 74$, with $16$, $10$, $6$ and $3$ the numbers of multiples of $6$, $10$, $15$ and $30$. A direct count over $1, \dots, 100$ also gives $74$. The remaining $26$ numbers up to $100$ include $1$ and the primes above $5$.

Counting also proves that something exists without producing it, and the pigeonhole principle is the simplest such argument.

**Theorem P1.2.63 (the pigeonhole principle).** Let $f : A \to B$ be a function between finite sets with $|A| > |B|$. Then $f$ is not injective: there are $a \ne a'$ in $A$ with $f(a) = f(a')$. More generally, if $|A| > k |B|$, then some $b \in B$ has at least $k + 1$ elements in its preimage.

Lean: `Finset.exists_ne_map_eq_of_card_lt_of_maps_to` and `Fintype.exists_ne_map_eq_of_card_lt` (Mathlib).

*Proof.* The first claim is proved by induction on $n = |B|$, removing one element from each side: an injective map into $B$ leaves an injective map into the smaller set that remains. The statement to prove is that for each $n \ge 0$, no injective function maps a set with more than $n$ elements into a set with $n$ elements.

For $n = 0$, a set with at least one element has no function into the empty set at all. Let $n \ge 1$ and suppose the claim for $n - 1$. Let $f : A \to B$ be injective with $|B| = n$ and $|A| > n$. Pick $a_0 \in A$ and put $b_0 = f(a_0)$. Let $A' = A \setminus \{a_0\}$ and $B' = B \setminus \{b_0\}$. For $a \in A'$, $f(a) \ne b_0$, since $f$ is injective and $a \ne a_0$. So $f$ maps $A'$ into $B'$, and it is still injective. But $|A'| = |A| - 1 > n - 1 = |B'|$, which contradicts the claim for $n - 1$.

For the general claim, suppose every $b$ has at most $k$ elements in its preimage. The preimages $f^{-1}(\{b\})$ for $b \in B$ are disjoint with union $A$. By the sum rule $|A| \le k |B|$, a contradiction. $\square$

**Example P1.2.64.** Among any $13$ people, two were born in the same month: $13 > 12$, with the function "month of birth". Among any $25$ people, three share a month, since $25 > 2 \cdot 12$ and the general claim applies with $k = 2$.

**Example P1.2.65.** Choose $6$ numbers from $\{1, \dots, 10\}$. Two of them add up to $11$. The five sets $\{1, 10\}, \{2, 9\}, \{3, 8\}, \{4, 7\}, \{5, 6\}$ are the boxes. The function from the six chosen numbers to the five boxes has a repeat, and two numbers in one box sum to $11$. The bound is sharp: the five numbers $1, 2, 3, 4, 5$ have no pair with sum $11$. Among all $\binom{10}{6} = 210$ choices of six numbers, every one contains such a pair.

### Proof

One idea runs through the section: a count is a bijection with a standard set. The sum rule adds disjoint parts, the product rule is a sum of $|A|$ equal parts, and every count in this volume and in TAOCP Section 1.2.6, which counts combinations, uses one of the three rules or a bijection.

The pigeonhole principle is different, because it constructs no pair $(a, a')$. It shows only that a pair exists, which is typical of an *existence proof*. Its induction uses the method of Chapter 4 in its simplest form, and a reader may return to it after Chapter 4.

### Examples

**Example P1.2.66 (hashing).** A table has $m$ places and $m + 1$ keys are stored. The map from keys to places has a repeat, so two keys collide. This is the reason that every scheme of hashing needs a way to resolve a collision, a topic of TAOCP Section 6.4.

**Example P1.2.67 (a difference divisible by $n$).** Among any $n + 1$ integers, two have a difference divisible by $n$. The function $a \mapsto a \bmod n$ goes from the $n + 1$ integers to the $n$ remainders $\{0, \dots, n - 1\}$, so it has a repeat, and two integers with the same remainder differ by a multiple of $n$. For $n = 10$ and the 11 integers $3, 17, 29, 41, 52, 66, 78, 80, 95, 101, 117$, the remainders are $3, 7, 9, 1, 2, 6, 8, 0, 5, 1, 7$, so $41$ and $101$ have remainder $1$ and $101 - 41 = 60$.

**Example P1.2.68 (surjections).** The number of surjections from a $5$-set onto a $3$-set is found by the rule of inclusion and exclusion, applied to the functions that miss some element of the target. Let $U$ be the set of all $3^5 = 243$ functions. For each $b$ in the target, the set $U_b$ of functions that miss $b$ has $2^5 = 32$ elements. Two targets missed leave one place, so $1$ function, and all three missed leave none. The surjections are the functions that miss no $b$: $243 - 3 \cdot 32 + 3 \cdot 1 - 0 = 150$. For $4$ elements onto $3$ the same count is $81 - 3 \cdot 16 + 3 = 36$, and listing all $81$ functions gives $36$ surjections.

### Exercises

Exercises 1 to 4 apply the sum rule, the product rule and the count of subsets to small cases. Exercise 5 has three overlapping classes, the setting of the three-set formula. Exercises 6 to 8 are pigeonhole arguments, and in each the work is to find the boxes. Exercise 9 counts surjections by inclusion and exclusion, and Exercise 10 compares injective and surjective functions on a finite set with those on an infinite one.

1. [10] How many subsets has $\{1, \dots, 8\}$? How many have at most one element? How many bit strings of length $8$ have at most one $1$?
2. [12] Count the integers in $1, \dots, 200$ that are multiples of $3$ or of $7$, and the integers that are multiples of neither.
3. [15] A code has three letters and then three digits. Count the codes that have three different letters.
4. [15] Prove that $|A \setminus B| = |A| - |A \cap B|$ for finite sets.
5. [M18] In a class of $80$, $40$ take mathematics, $35$ take physics, $30$ take chemistry, $15$ take mathematics and physics, $12$ take mathematics and chemistry, $10$ take physics and chemistry, and $5$ take all three. How many take none of the three?
6. [M20] Show that among any five numbers chosen from $\{1, \dots, 8\}$ two have the sum $9$.
7. [M22] Show that among any $n + 1$ integers two have a difference divisible by $n$, and use it to show that among $7$ integers two have a sum or a difference divisible by $10$.
8. [M22] Ten points lie in a square of side $3$. Show that two of them are at distance at most $\sqrt 2$.
9. [M25] Show that the number of surjections from an $n$-set onto a $2$-set is $2^n - 2$, and that the number onto a $3$-set is $3^n - 3 \cdot 2^n + 3$. Check the second for $n = 3$.
10. [M25] Let $A$ be finite and $f : A \to A$. Show that $f$ is injective if and only if it is surjective. Give a function on $\mathbb{N}$ for which this fails.

### Lean

A finite set is a `Finset α`, and its size is `Finset.card`. Mathlib has the sum rule, the product rule, the count of subsets and the pigeonhole principle as lemmas, the last in the form `Fintype.card β < Fintype.card α → ∃ x y, x ≠ y ∧ f x = f y`. For a small finite claim, computation settles the count, for example `example : (Finset.range 10).powerset.card = 1024 := by simp`.

### Notes and history

The pigeonhole principle is named for Dirichlet, who stated it in 1834 and used it in 1842 for a result on the approximation of real numbers by fractions. The rule of inclusion and exclusion for several sets is in the work of De Moivre, from 1718, and its form for a general sum is due to Sylvester in the 1880s.

TAOCP Section 1.2.6 counts combinations by the same rules, and Section 1.2.3 uses a bijection of index sets for the change of the summation index.
