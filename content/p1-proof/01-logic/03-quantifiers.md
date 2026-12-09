---
title: Predicates and quantifiers
sources: [Vel19, LLM18]
reads_with: [Vel19:2.1, Vel19:2.2, Vel19:2.3, LLM18:3.3]
requires: [P1.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Predicates and quantifiers

### Statement

Truth tables handle statements about one fixed situation. Most statements of mathematics instead speak about all the elements of a set or about some element of it, and no finite table can list an infinite set. Two quantifiers say "for all" and "there exists"; with them a statement about infinitely many cases is still one statement with one truth value. Two questions about them cause many errors: how to deny a quantified statement, and what changes when two quantifiers trade places.

**Definition P1.1.35 (predicate).** Let $D$ be a set. A *predicate* $P(x)$ on $D$ is a sentence with a free variable $x$ such that $P(a)$ is a statement for each $a \in D$. The set $D$ is the *domain* of the variable. A predicate with two variables $P(x, y)$ is defined in the same way on a domain for each variable.

Lean: a predicate on `α` is a function `α → Prop` (Lean core).

**Example P1.1.36.** "$x$ is prime" is a predicate on the positive integers: $P(7)$ is true and $P(8)$ is false. The set $\{x \in D : P(x)\}$ of the values that make it true is the *truth set*, and for $D = \{1, \dots, 20\}$ it is $\{2, 3, 5, 7, 11, 13, 17, 19\}$.

**Example P1.1.37.** "$x + y = 10$" is a predicate on pairs of integers. $P(3, 7)$ is true and $P(3, 8)$ is false. If $x$ is held fixed, the sentence is a predicate in $y$ alone.

**Definition P1.1.38 (quantifiers).** The statement $\forall x \in D\ P(x)$ (for all $x$ in $D$, $P(x)$) is true when $P(a)$ is true for every $a \in D$. The statement $\exists x \in D\ P(x)$ (there exists $x$ in $D$ with $P(x)$) is true when $P(a)$ is true for at least one $a \in D$. The symbol $\forall$ is the *universal quantifier* and $\exists$ is the *existential quantifier*. The statement $\exists! x \in D\ P(x)$ (there is exactly one $x$) is true when $P(a)$ is true for exactly one $a \in D$.

Lean: `∀ x : α, P x`, `∃ x : α, P x` and `∃! x : α, P x` (Lean core and Mathlib).

**Example P1.1.39.** Over the integers, $\forall x\ (x^2 \ge x)$ is true, since $x^2 - x = x(x-1)$ is the product of two consecutive integers, and that is never negative. For the same reason $\exists x\ (x^2 < x)$ is false. Over the real numbers $x = 1/2$ has $x^2 < x$, so the second statement is true there and the first is false. The formula is the same and the truth value is not, because the domain is part of the statement.

**Example P1.1.40.** Not every quantified statement can be checked by listing cases. The statement $\forall n \in \mathbb{N}\ (1 + 3 + \cdots + (2n - 1) = n^2)$, with the empty sum $0$ for $n = 0$, has a universal quantifier over an infinite domain, so no table can check it; Chapter 4 proves it by induction. The statement $\exists! x \in \mathbb{N}\ (x^2 = 4)$ is true, since only $x = 2$ works, but over $\mathbb{Z}$ it is false, since $x = -2$ also works; the domain decides again.

A quantifier uses up its variable, and the difference between a variable that is used up and one that is not decides whether a sentence is a statement.

**Definition P1.1.41 (bound and free variables).** In $\forall x\ P(x, y)$ the variable $x$ is *bound* by the quantifier, and $y$ is *free*. A statement has no free variable. The name of a bound variable does not matter: $\forall x\ P(x)$ and $\forall t\ P(t)$ say the same.

**Example P1.1.42.** In $\exists k\ (n = 2k)$ over the integers, $k$ is bound and $n$ is free. For $n = 10$ the sentence is true and for $n = 7$ it is false, so it is a predicate in $n$ that says "$n$ is even".

**Example P1.1.43.** In $\forall x\ \exists y\ (y > x)$ over $\mathbb{N}$ there are two bound variables and no free one, so it is a statement, and it is true: for each $x$ the number $y = x + 1$ is larger.

To prove a statement false, a proof must deny it, and with nested quantifiers the denial is easy to get wrong unless it follows a rule.

**Theorem P1.1.44 (denial of a quantified statement).** For every predicate $P$ on a domain $D$:

1. $\neg \forall x \in D\ P(x) \equiv \exists x \in D\ \neg P(x)$;
2. $\neg \exists x \in D\ P(x) \equiv \forall x \in D\ \neg P(x)$.

The same laws hold for each quantifier in front of a longer statement, so $\neg\, \forall x\, \exists y\, P(x, y)$ is $\exists x\, \forall y\, \neg P(x, y)$.

Lean: `not_forall` and `not_exists` (Mathlib); `not_forall` needs classical logic, which Mathlib uses everywhere.

*Proof.* The idea is to read each quantifier as a statement about the elements of $D$ and to negate it.

Rule 1. The statement $\forall x\ P(x)$ is false exactly when $P(a)$ is false for at least one $a \in D$. That is the same as saying that $\neg P(a)$ is true for at least one $a$, which is $\exists x\ \neg P(x)$.

Rule 2. The statement $\exists x\ P(x)$ is false exactly when no element $a$ has $P(a)$ true, so $P(a)$ is false for every $a$, which is $\forall x\ \neg P(x)$.

For nested quantifiers apply the rule one quantifier at a time, from the outside. $\square$

**Example P1.1.45.** The denial of "every integer $n > 1$ has a divisor $d$ with $1 < d < n$" is "some integer $n > 1$ has no such divisor". The integer $n = 5$ shows that the original is false, so the denial is true: it says that a prime exists.

**Example P1.1.46.** The denial of "$\forall x\, \exists y\, (x + y = 0)$ over $\mathbb{Z}$" is "$\exists x\, \forall y\, (x + y \ne 0)$". The first is true: take $y = -x$. So the denial is false. Over $\mathbb{N}$ the first is false, since $x = 1$ has no $y$ with $1 + y = 0$, and the denial is true.

Next, what happens when the quantifiers of one statement are written in the other order? One order is stronger than the other.

**Theorem P1.1.47 (order of quantifiers).** For a predicate $P(x, y)$ on $D \times E$:

1. $\exists y \in E\ \forall x \in D\ P(x, y)$ implies $\forall x \in D\ \exists y \in E\ P(x, y)$;
2. The converse implication is false in general;
3. Two quantifiers of the same kind may be exchanged: $\forall x\, \forall y\, P \equiv \forall y\, \forall x\, P$ and $\exists x\, \exists y\, P \equiv \exists y\, \exists x\, P$.

Lean: `forall_comm` and `exists_comm` for rule 3 (Mathlib); rule 1 is `fun ⟨y, h⟩ x => ⟨y, h x⟩`, which is a term of the type (Lean core).

*Proof.* In rule 1 one witness serves every $x$, and so it serves each $x$ separately; in the other order the witness may change with $x$, and that freedom is all that rule 2 needs.

Rule 1. Let $b \in E$ be such that $P(a, b)$ holds for all $a \in D$. Take any $a \in D$. The element $b$ is a witness for $\exists y\ P(a, y)$, and $b$ does not depend on $a$.

Rule 2. Take $D = E = \{1, 2\}$ and $P(x, y)$ equal to "$x = y$". For each $x$ the element $y = x$ works, so $\forall x\, \exists y\, P$ is true. No single $y$ equals both $1$ and $2$, so $\exists y\, \forall x\, P$ is false.

Rule 3. Both sides of each equivalence say that $P(a, b)$ holds for all pairs, or for some pair, and the order of the pair is not part of the claim. $\square$

**Example P1.1.48.** Let $D = E = \{1, \dots, 6\}$ and $P(x, y)$ be "$x + y = 7$". For each $x$ the value $y = 7 - x$ lies in the domain, so $\forall x\, \exists y\, P$ is true. No single $y$ gives $x + y = 7$ for every $x$, so $\exists y\, \forall x\, P$ is false.

**Example P1.1.49.** On $\mathbb{N}$, "$\forall x\, \exists y\, (y > x)$" is true (take $y = x + 1$) and "$\exists y\, \forall x\, (y > x)$" is false, since $x = y$ breaks it. The first statement says that no largest number exists and the second says that one does.

Last, the quantifiers meet the connectives of Section 1. Some combinations are equivalences and some hold in one direction only, and a counterexample marks each place where a careless exchange fails.

**Theorem P1.1.50 (quantifiers with connectives).** For predicates $P$ and $Q$ on $D$:

1. $\forall x\ (P(x) \wedge Q(x)) \equiv \forall x\, P(x) \wedge \forall x\, Q(x)$;
2. $\exists x\ (P(x) \vee Q(x)) \equiv \exists x\, P(x) \vee \exists x\, Q(x)$;
3. $\forall x\, P(x) \vee \forall x\, Q(x)$ implies $\forall x\ (P(x) \vee Q(x))$, and the converse is false in general;
4. $\exists x\ (P(x) \wedge Q(x))$ implies $\exists x\, P(x) \wedge \exists x\, Q(x)$, and the converse is false in general;
5. if $x$ is not free in $R$, then $\forall x\ (P(x) \to R) \equiv (\exists x\, P(x)) \to R$.

Lean: `forall_and` (rule 1), `exists_or` (rule 2) and `exists_imp` (rule 5), in Mathlib or Lean core.

*Proof.* Each rule compares what the two sides require of one element and what they require of several. The two failures in rules 3 and 4 are shown by one example each, in which the quantifier of the left side cannot be moved.

Rule 1. Both sides say that for every $a$ both $P(a)$ and $Q(a)$ hold.

Rule 2. If $P(a) \vee Q(a)$ holds for some $a$, then $P(a)$ holds or $Q(a)$ holds, so one of the two existential statements is true. Conversely, the witness of a true existential statement on the right is a witness for the left side.

Rule 3. If $P$ holds for all $a$, then $P(a) \vee Q(a)$ holds for all $a$. The same holds for $Q$. For the converse, take $D = \mathbb{Z}$, $P(x)$ equal to "$x$ is even" and $Q(x)$ equal to "$x$ is odd": every integer is even or odd, but not every integer is even and not every integer is odd.

Rule 4. A witness for the conjunction is a witness for each part. For the converse take $P(x)$ equal to "$x$ is even", $Q(x)$ equal to "$x$ is odd": both parts of the right side hold, and no integer makes both true.

Rule 5. If the left side holds and some $a$ has $P(a)$, then $R$ holds, since $P(a) \to R$ is true. Conversely, if $(\exists x\, P(x)) \to R$ holds, then for each $a$ with $P(a)$ the hypothesis of the implication is true, so $R$ is true, and so $P(a) \to R$ is true for all $a$. $\square$

**Example P1.1.51.** Over the integers, let $P(x)$ be "$x^2 = 9$" and $R$ be "$9$ is a perfect square". Both $\forall x\, (x^2 = 9 \to R)$ and $(\exists x\, x^2 = 9) \to R$ are true. Rule 5, which needs $x$ not free in $R$ (Exercise 5), explains why a proof of "if some $x$ has $P(x)$ then $R$" may begin with "let $x$ be given with $P(x)$": that is how a proof uses an existential hypothesis.

**Example P1.1.52.** On $D = \{1, \dots, 10\}$, $\forall x\, (x \text{ is even} \vee x \text{ is odd})$ is true, and each of $\forall x\, (x \text{ is even})$ and $\forall x\, (x \text{ is odd})$ is false. This is the counterexample of rule 3 on a domain small enough to check by hand.

### Proof

The proofs of this section go back to the meaning of the two quantifiers, because a table does not help on a domain with infinitely many elements. Two facts do most of the work in the chapters that follow: one element refutes a statement with $\forall$, and one element proves a statement with $\exists$.

A domain can be empty, and then the two quantifiers behave in a way that needs care. The statement $\forall x \in \emptyset\ P(x)$ is true, since no element can break it, and $\exists x \in \emptyset\ P(x)$ is false, since there is no element to be the witness. The laws of denial still hold: $\neg \forall x \in \emptyset\ P(x)$ is false, and so is $\exists x \in \emptyset\ \neg P(x)$. A statement "for all $x$ in the empty set" is *vacuously* true. Section 3 of Chapter 2 uses this rule for the empty set and for the empty product.

### Examples

**Example P1.1.53 (a property of an algorithm).** TAOCP Section 1.1 asks that an algorithm stop after a finite number of steps for each admissible input. In quantifiers, with $I$ the set of inputs: $\forall x \in I\ \exists k \in \mathbb{N}\ (\text{the computation on } x \text{ stops after } k \text{ steps})$. The number $k$ may depend on $x$, as the order of the two quantifiers allows. The denial is $\exists x \in I\ \forall k \in \mathbb{N}\ (\text{the computation on } x \text{ is not finished after } k \text{ steps})$: some input runs forever. The statement $\exists k\, \forall x$ is much stronger, since it says that one bound works for all inputs, and it is false for Euclid's algorithm on the natural numbers, since the number of steps is not bounded when $n$ grows.

**Example P1.1.54 (the definition of a limit).** A sequence $a_0, a_1, \dots$ of real numbers has the limit $L$ when $\forall \varepsilon > 0\ \exists N \in \mathbb{N}\ \forall n \ge N\ (|a_n - L| < \varepsilon)$. The denial is $\exists \varepsilon > 0\ \forall N\ \exists n \ge N\ (|a_n - L| \ge \varepsilon)$, obtained by applying the denial rule three times. For $a_n = (-1)^n$ and $L = 0$ the value $\varepsilon = 1/2$ makes the denial true, since $|a_n - 0| = 1 \ge 1/2$ for all $n$. So the sequence $(-1)^n$ does not tend to $0$.

**Example P1.1.55 (counting relations).** Let $D = E = \{1, 2, 3\}$. A predicate $P(x, y)$ is a choice of T or F for each of the $9$ pairs, so there are $2^9 = 512$ of them. For $\forall x\, \exists y\, P(x, y)$ each of the three rows must have at least one T, and a row has $2^3 - 1 = 7$ such choices, so there are $7^3 = 343$ predicates. For $\exists y\, \forall x\, P(x, y)$ some column must be all T. Inclusion and exclusion over the three columns gives $3 \cdot 2^6 - 3 \cdot 2^3 + 1 = 192 - 24 + 1 = 169$. These $169$ are among the $343$, as Rule 1 of Theorem P1.1.47 requires, since a column that is all T puts a T in every row.

**Example P1.1.56 (the claims of Section 1.2.1).** Each claim that TAOCP Section 1.2.1 proves by induction has the form $\forall n \ge 1\ P(n)$. For eq. 1.2.1(1), $P(n)$ is the equation of Example P1.1.40 for the sum of the first $n$ odd numbers. For eq. 1.2.1(3), $P(n)$ is the bound $F_n \le \phi^{n-1}$ on the Fibonacci numbers, with $\phi = (1 + \sqrt 5)/2$. The denial of the second claim is $\exists n \ge 1\ (F_n > \phi^{n-1})$, so one value of $n$ would refute it. At $n = 6$ the claim reads $8 \le \phi^5 \approx 11.09$, which is true, so $n = 6$ is not a counterexample. The properties of an algorithm in Section 1.1 have the same shape with the inputs as the domain. The output property for Algorithm 1.1E reads $\forall m \ge 1\ \forall n \ge 1$ (the output on $(m, n)$ is $\gcd(m, n)$), and its denial names one bad pair of inputs.

### Exercises

Exercise 1 reads nested quantifiers over $\mathbb{Z}$, and Exercises 2 and 3 translate between English and quantifiers. Exercises 4 to 7 prove rules of Theorem P1.1.50 and of the denial theorem from the meaning of the quantifiers, including the empty domain. Exercise 8 counts predicates as in Example P1.1.55, with four elements in place of three. Exercises 9 and 10 write statements about sequences and algorithms with quantifiers and deny them.

1. [10] Decide the truth value of each statement over $\mathbb{Z}$: (a) $\forall x\, \exists y\, (x + y = 0)$; (b) $\exists y\, \forall x\, (x + y = 0)$; (c) $\forall x\, \exists y\, (xy = 1)$; (d) $\exists x\, \forall y\, (xy = y)$.
2. [12] Write the denial of "every even integer greater than $2$ is the sum of two primes", with a quantifier in front, and say which element would be a counterexample.
3. [12] Write with quantifiers: (a) "$m$ divides $n$", for integers; (b) "$d$ is the greatest common divisor of $m$ and $n$", for positive integers.
4. [15] Prove $\forall x\ (P(x) \wedge Q(x)) \equiv \forall x\, P(x) \wedge \forall x\, Q(x)$ in both directions.
5. [M18] Prove that $\forall x\ (P(x) \to R) \equiv (\exists x\, P(x)) \to R$ when $x$ is not free in $R$, and give an example where the rule fails if $x$ is free in $R$.
6. [M20] Let the domain be empty. Give the truth values of $\forall x\, P(x)$, $\exists x\, P(x)$, $\forall x\, (x \ne x)$ and $\exists x\, (x = x)$, and check that the laws of denial hold.
7. [M22] Write $\exists! x\, P(x)$ with $\exists$, $\forall$ and $=$ only. Show that $\exists! x\, P(x)$ implies $\exists x\, P(x)$, and that $\forall x\, \exists! y\, (y = 2x)$ is true over $\mathbb{N}$.
8. [M25] Let $D = E = \{1, 2, 3, 4\}$. Find how many predicates $P(x, y)$ make $\forall x\, \exists y\, P(x, y)$ true and how many make $\exists y\, \forall x\, P(x, y)$ true.
9. [M25] Write the statement "the sequence $a_n$ does not tend to any limit" with quantifiers and no negation sign in front of a quantifier, and show that $a_n = (-1)^n$ has this property.
10. [M25] The statement "Algorithm 1.1E ends for all positive integers $m$ and $n$" is a statement about a function $T(m, n)$, the number of steps. Write it with quantifiers over $m$, $n$ and the number of steps. Write the denial, and say how it differs from the statement that the number of steps is bounded by one number for all $m$ and $n$.

### Lean

Lean treats a predicate as a function `α → Prop` and writes the quantifiers as `∀ x, P x` and `∃ x, P x`. The shape of a proof follows the meaning of the quantifier. To prove `∀ x, P x`, start with `intro x` and prove `P x` for an arbitrary `x`. To prove `∃ x, P x`, give a witness with `exact ⟨a, h⟩` or `use a`. To use a hypothesis `h : ∃ x, P x`, write `obtain ⟨a, ha⟩ := h`, which is the step "let $a$ be given with $P(a)$". Over a finite type, `decide` checks a quantified statement by running through all the elements, for example `example : ∀ x : Fin 6, ∃ y : Fin 6, x.val + y.val = 5 := by decide`.

### Notes and history

Frege introduced the quantifiers in 1879 in a notation that is hard to read, and Peirce and Mitchell gave the form with $\Sigma$ and $\Pi$ in 1883. Peano wrote the symbol $\exists$ in 1897, and Gentzen wrote $\forall$ in 1935 by analogy with it. The definition of a limit with $\varepsilon$ and $N$ was fixed by Weierstrass in the 1860s.

TAOCP Section 1.2.1 uses a statement with a single universal quantifier, "for all $n \ge 1$, $P(n)$", for every result that it proves by induction. TAOCP Section 1.1 states the finiteness property of an algorithm as the statement of Example P1.1.53. The reader of the later chapters of TAOCP meets the order of quantifiers again in the definition of the O-notation in Section 1.2.11.1, where the constant $M$ may depend on the function but not on $n$.
