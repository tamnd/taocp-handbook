---
title: Well-founded relations and termination
sources: [Vel19, LLM18]
reads_with: [Vel19:6.1, LLM18:9.1, LLM18:6.3]
requires: [P1.5, P1.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Well-founded relations and termination

### Statement

Why does induction on the natural numbers work? Because one cannot descend through the naturals for ever. The same reason would justify an induction on any set with a relation of the same kind, and it would also show that a process ends if each step goes down in such a set. The relations that have this property are the well-founded ones.

**Definition P1.7.37 (well-founded relation).** A relation $\prec$ on a set $A$ is *well-founded* if there is no infinite sequence $a_0, a_1, a_2, \dots$ in $A$ with $a_{i+1} \prec a_i$ for all $i$. Such a sequence is an *infinite descending chain*.

Lean: `WellFounded r` and `WellFoundedLT α` (Lean core and Mathlib), and `WellFounded.induction` for the principle of this section.

**Example P1.7.38.** The relation $<$ on $\mathbb N$ is well-founded: a descending chain of naturals has at most $a_0$ steps. The relation $<$ on $\mathbb Z$ and on the positive reals is not, since $0 > -1 > -2 > \cdots$ and $1 > 1/2 > 1/4 > \cdots$ go down for ever. The relation "$a$ is a proper divisor of $b$" on the positive integers is well-founded, since a proper divisor is smaller. The relation "$x$ is a proper substring of $y$" on strings is well-founded, since it makes the length smaller.

**Theorem P1.7.39 (the minimal element form).** A relation $\prec$ on $A$ is well-founded iff every nonempty subset $S \subseteq A$ has a *minimal element*, an $m \in S$ such that no $s \in S$ has $s \prec m$.

*Proof.* Each direction is a contrapositive in which a missing minimal element is traded for a chain, or a chain for a missing minimal element. Let $\prec$ be well-founded, and suppose that a nonempty $S$ has no minimal element. Choose $a_0 \in S$. Since $a_0$ is not minimal, there is $a_1 \in S$ with $a_1 \prec a_0$, and so on. This is an infinite descending chain, a contradiction. (The choices are made one after the other, the step that the principle of dependent choice allows.) Conversely, let every nonempty subset have a minimal element, and let $a_0, a_1, \dots$ be a descending chain. The set $\{a_0, a_1, \dots\}$ has a minimal element $a_k$, but $a_{k+1} \prec a_k$ lies in the set, a contradiction. $\square$

For the relation $<$ on $\mathbb N$ this is the well-ordering principle of Chapter 5.

**Theorem P1.7.40 (well-founded induction).** Let $\prec$ be well-founded on $A$ and let $P$ be a property. If for every $a \in A$
$$\bigl(\text{for all } b \prec a,\ P(b)\bigr) \implies P(a),$$
then $P(a)$ holds for all $a \in A$.

*Proof.* The idea is the minimal counterexample. Suppose that the set $S$ of $a$ for which $P(a)$ is false is nonempty. Let $m$ be a minimal element of $S$. Then $P(b)$ is true for all $b \prec m$, and by the hypothesis $P(m)$ is true, so $m \notin S$, a contradiction. $\square$

Strong induction on $\mathbb N$ is the case $\prec\ = <$, and structural induction of Chapter 6 is the case where $b \prec a$ means that $b$ is a part of $a$. The induction step has no separate base case to write: an element with no $b \prec a$ is handled by the same step, with the condition on $b$ empty.

**Definition P1.7.41 (lexicographic product).** For relations $\prec_A$ on $A$ and $\prec_B$ on $B$, define $(a, b) \prec_{\mathrm{lex}} (a', b')$ iff $a \prec_A a'$, or $a = a'$ and $b \prec_B b'$.

**Theorem P1.7.42.** If $\prec_A$ and $\prec_B$ are well-founded, so is $\prec_{\mathrm{lex}}$ on $A \times B$.

*Proof.* The proof uses the minimal element form twice, once for each coordinate. Let $S \subseteq A \times B$ be nonempty. The set of first coordinates of $S$ is nonempty, so it has a minimal element $a$. The set $\{b : (a, b) \in S\}$ is nonempty, so it has a minimal element $b$. Then $(a, b)$ is minimal in $S$: if $(a', b') \prec_{\mathrm{lex}} (a, b)$ lies in $S$, then either $a' \prec a$, which contradicts the choice of $a$, or $a' = a$ and $b' \prec b$, which contradicts the choice of $b$. $\square$

The same proof works for the triples and for the $k$-tuples, by induction on $k$. Note that the lexicographic order does not need the descent in $b$ to be bounded: from $(1, 0)$ one can go to $(0, 1000000)$ in one step. The steps are finite in number, but there is no bound that depends on the start alone.

**Example P1.7.43.** On $\mathbb N \times \mathbb N$ the pair $(2, 5)$ is above $(2, 4)$, $(1, 100)$ and $(0, 7)$, and each descending chain is finite. The pair $(1,100)$ lies below $(2,5)$ although its second coordinate is far larger, because only the first coordinates count when they differ.

### Proof

**Termination by a measure.** To prove that a process ends, find a well-founded set $(A, \prec)$ and a *measure* $\mu$ that maps each state of the process to an element of $A$, so that each step takes a state $s$ to a state $s'$ with $\mu(s') \prec \mu(s)$. An infinite run would give an infinite descending chain, so the process ends. For many processes the set is $(\mathbb N, <)$, and the measure is a quantity that is a natural number and falls at each step. The variant of a loop in Chapter 8 is this measure. The examples below show how to choose the set when no single number falls.

**Example P1.7.44 (Euclid).** For Algorithm 1.1E on $(m, n)$ the measure is $n$. A pass takes $(m, n)$ with $n \ge 1$ to $(n, m \bmod n)$, and $m \bmod n < n$.

**Example P1.7.45 (a process on strings).** Start with a string over $\{a, b\}$. A step replaces one letter $b$ by the two letters $aa$, or deletes one letter $a$. Take the measure $\mu(w) = (\text{number of } b,\ \text{length of } w)$ in the lexicographic order on $\mathbb N \times \mathbb N$. Replacing $b$ by $aa$ lowers the first coordinate and raises the second, so the pair goes down. Deleting $a$ keeps the first and lowers the second. So every sequence of steps is finite. The plain sum of the two coordinates would not work, since the first kind of step leaves it unchanged. The weighted sum $2 \cdot (\text{number of } b) + \text{length}$ falls by $1$ at each step and also works, but the pair needs no such search for weights.

**Example P1.7.46 (the Ackermann function).** Define $A(0, n) = n + 1$, $A(m + 1, 0) = A(m, 1)$ and $A(m + 1, n + 1) = A(m, A(m + 1, n))$. Each call is on a pair, and each recursive call is on a pair that is smaller in the lexicographic order of $\mathbb N \times \mathbb N$: $(m, 1) \prec (m + 1, 0)$ and $(m, \cdot) \prec (m + 1, n + 1)$ by the first coordinate, and $(m + 1, n) \prec (m + 1, n + 1)$ by the second. For the inner call the second argument is large, but the first coordinate fell. By the theorem of the lexicographic product, the recursion ends for every input, so $A$ is a total function. The values are $A(1, n) = n + 2$, $A(2, n) = 2n + 3$, $A(3, n) = 2^{n+3} - 3$, and $A(2, 3) = 9$, $A(3, 3) = 61$, $A(3, 4) = 125$. The evaluation of $A(2, 3)$ takes $44$ calls and that of $A(3, 3)$ takes $2432$.

**Example P1.7.47 (a process with no known measure).** Collatz: replace $n$ by $n / 2$ if $n$ is even and by $3n + 1$ if $n$ is odd, and stop at $1$. No measure into a well-founded set is known that proves that this ends for all $n$. For $n = 27$ it takes $111$ steps. The process is a reminder that the existence of a measure is the whole content of a termination proof.

### Examples

**Example P1.7.48 (a relation that is not well-founded).** Let $a \prec b$ iff $a > b$ on $\mathbb N$. Then $a_{i+1} \prec a_i$ means $a_{i+1} > a_i$, and $0, 1, 2, \dots$ is an infinite descending chain. The subset $\mathbb N$ has no minimal element for this relation. By contrast, "$a$ is a proper divisor of $b$" is well-founded.

**Example P1.7.49 (the shortlex order).** Order the strings over a finite alphabet first by length and then by the dictionary order. This is the lexicographic product of $(\mathbb N, <)$ with a total order on the strings of the same length, so it is well-founded by the theorem for products, and the second factor is finite. There are finitely many strings of each length, so every string has finitely many predecessors, which is the property that a dictionary of the strings needs. Over $\{a, b\}$ there are $1 + 2 + 4 + 8 = 15$ strings of length at most $3$.

**Example P1.7.50 (the dictionary order is not well-founded).** The pure lexicographic order on strings over $\{a, b\}$, with $a < b$, has the infinite descending chain $b > ab > aab > aaab > \cdots$. Each string in the chain is longer than the one before, so a fall in the order does not mean a fall in the length. This is why the shortlex order, and not the dictionary order, is used for a proof by induction on strings.

### Exercises

Exercises 1 and 2 concern the definition. Exercise 3 asks for a loop and a measure of the reader's own, and Exercises 4, 5 and 8 take the Ackermann function from hand evaluation to a general proof. Exercises 6, 7 and 10 prove well-foundedness from the theorems of the text, and Exercise 9 shows that the lexicographic order gives no bound on the length of a run.

1. [10] Decide which of the relations are well-founded: $<$ on $\mathbb N$, $>$ on $\mathbb N$, $<$ on the non-negative reals, $\mid$ (proper divisor) on the positive integers.
2. [12] Prove that a subset of a well-founded set with the restricted relation is well-founded.
3. [14] Show with a measure that the loop "while $n > 0$: $n \gets n - 3$ or $n \gets n - 1$" ends for $n \in \mathbb N$ when the loop stops at $n \le 0$ (state the loop and the measure).
4. [14] Evaluate $A(2, 2)$ and $A(3, 2)$ for the function of Ackermann by hand and check against the formulas in the text.
5. [15] Prove that $A(1, n) = n + 2$ and $A(2, n) = 2n + 3$ by induction on $n$.
6. [M18] Prove that the relation "$x$ is a proper prefix of $y$" on strings is well-founded, and so is "$x$ is a proper suffix of $y$".
7. [M20] Prove that the lexicographic product of three well-founded sets is well-founded, using the theorem for two.
8. [M22] Prove that $A(3, n) = 2^{n+3} - 3$, and that $A(m, n) > n$ for all $m$ and $n$.
9. [M25] A process has a state $(a, b)$ of two naturals. A step takes $(a, b)$ with $b \ge 1$ to $(a, b - 1)$, or takes $(a, b)$ with $a \ge 1$ to $(a - 1, c)$ for any natural $c$ that the step chooses. Show that every run ends, and that there is no bound on the length of a run that depends on the start $(1, 0)$ alone.
10. [M25] Prove that a relation $\prec$ on $A$ is well-founded iff well-founded induction holds for it, in the sense that every property that passes the induction step holds for all $a$.

### Lean

In Lean, being well-founded is a property of a relation, and a theorem turns it into the induction principle of this section. A recursive function that ends by a measure is written with a clause that names the measure, and a second clause proves the decrease when Lean cannot. The Ackermann function is the standard test, with the pair of arguments as the measure. Lean will not accept a termination claim that has no proof, as for the Collatz rule.

### Notes and history

Ackermann (1928) gave a function of two arguments that grows faster than every function defined by the plain recursion of the primitive recursive kind, and the form in the text is a later simplification. TAOCP proves each algorithm correct with the aid of a quantity that falls, as Chapter 8 shows. The Collatz process is an open problem.
