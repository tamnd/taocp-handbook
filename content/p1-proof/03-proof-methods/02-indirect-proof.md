---
title: Indirect proof
sources: [Vel19, LLM18]
reads_with: [Vel19:3.4, Vel19:3.5, Vel19:3.6, LLM18:1.3]
requires: [P1.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Indirect proof

### Statement

Some statements resist a direct attack. The hypothesis may give too little to start from, as with "if $n^2$ is even then $n$ is even", or the claim may be a denial, as with "there is no integer whose square is $2$". In both cases the denial of the claim is the better starting point, because it hands the proof something definite to work with. Two methods use this, contrapositive and contradiction; two further kinds of statement, uniqueness and existence without an example, need forms of their own.

The contrapositive is the gentler method: it replaces the statement by an equivalent one and proves that directly.

**Definition P1.3.18 (the contrapositive method).** To prove $P \to Q$, prove $\neg Q \to \neg P$: suppose $Q$ is false and show that $P$ is false. The two implications are equivalent (Chapter 1, Section 1).

Lean: `not_imp_not` and the tactic `contrapose!` (Mathlib).

It pays when the conclusion is easier to use than the hypothesis.

**Example P1.3.19.** Claim: for an integer $n$, if $n^2$ is even then $n$ is even. A direct proof is stuck: the hypothesis $n^2 = 2k$ does not give $n$ at once. The contrapositive says: if $n$ is odd, then $n^2$ is odd. This is rule 3 of the parity theorem, since $n^2 = n \cdot n$ is a product of two odd numbers.

**Example P1.3.20.** Claim: for an integer $n$, if $3n + 2$ is even then $n$ is even. Here the hypothesis can be used directly but leads nowhere, whereas the contrapositive, that if $n$ is odd then $3n + 2$ is odd, is a computation. Let $n = 2k + 1$. Then $3n + 2 = 6k + 5 = 2(3k + 2) + 1$, which is odd.

Contradiction works for a statement of any form, by showing that its denial cannot be true.

**Definition P1.3.21 (the method of contradiction).** To prove a statement $P$, suppose $\neg P$ and derive a contradiction, that is, a statement and its denial. The rule is: if $\neg P \to (R \wedge \neg R)$ is true for some statement $R$, then $P$ is true. To prove $P \to Q$ by contradiction, suppose $P$ and $\neg Q$ together and derive a contradiction.

Lean: `by_contra h` and `absurd`; the rule is `by_contradiction` or `Classical.byContradiction` (Lean core and Mathlib).

The statement $R$ is not fixed in advance; it appears when the computation reaches it.

**Example P1.3.22.** Claim: there is no integer $n$ with $n^2 = 2$. Suppose $n^2 = 2$. Then $n^2$ is even, so $n$ is even by Example P1.3.19, and $n = 2k$ gives $4k^2 = 2$, so $2k^2 = 1$. But $2k^2$ is even and $1$ is odd. This is a contradiction.

**Example P1.3.23.** Claim: the sum of a rational number and an irrational number is irrational. Let $r$ be rational and $x$ be irrational, and suppose $r + x$ is rational. Then $x = (r + x) - r$ is the difference of two rational numbers, so it is rational. This contradicts the choice of $x$.

The next definition fixes the words rational and irrational.

**Definition P1.3.24 (rational, irrational).** A real number is *rational* if it equals $p/q$ for integers $p$ and $q$ with $q \ne 0$. A real number that is not rational is *irrational*.

Lean: `Rat` and the predicate `Irrational` (Mathlib); `irrational_sqrt_two` states that $\sqrt 2$ is irrational.

**Example P1.3.25.** The numbers $3/4$ and $-7$ and $0.125 = 1/8$ are rational, and so is $0.333\ldots = 1/3$. The next theorem shows that $\sqrt 2$ is not.

**Example P1.3.26.** The sum and the product of two rational numbers are rational, since $p/q + r/s = (ps + qr)/(qs)$ and $(p/q)(r/s) = (pr)/(qs)$, with $qs \ne 0$. Each rational number can be written in *lowest terms*, with $p$ and $q$ having no common factor larger than $1$, by dividing out a common factor.

Irrationality says that no fraction exists, so assume a fraction in lowest terms and show that it could not be in lowest terms.

**Theorem P1.3.27 (irrationality of $\sqrt 2$).** The real number $\sqrt 2$ is irrational.

Lean: `irrational_sqrt_two` (Mathlib).

*Proof.* The idea is that squaring turns the fraction into a statement about parity, which Example P1.3.19 pulls back to $p$ and then to $q$. Suppose $\sqrt 2 = p/q$ with integers $p$ and $q$, $q > 0$, in lowest terms. Squaring gives $p^2 = 2q^2$. So $p^2$ is even, and $p$ is even by Example P1.3.19. Write $p = 2k$. Then $4k^2 = 2q^2$ and $q^2 = 2k^2$, so $q^2$ is even and $q$ is even. Now $p$ and $q$ are both even, which contradicts the assumption that they have no common factor larger than $1$. $\square$

Where does the proof use the number $2$, and where does it fail for a square?

**Example P1.3.28.** The same proof shows that $\sqrt 3$ is irrational, with the fact "$3 \mid p^2$ implies $3 \mid p$" in place of the fact about parity. This fact has the same proof by contrapositive: if $p = 3k \pm 1$, then $p^2 = 9k^2 \pm 6k + 1$ is not a multiple of $3$.

**Example P1.3.29.** The argument must fail for $\sqrt 4$, since $\sqrt 4 = 2$ is rational, and it does fail. The step "$p^2 = 4q^2$ implies $p$ even" is true, but then $p = 2k$ gives $k^2 = q^2$, with no contradiction. For $\sqrt 2$ the same step gives $q^2 = 2k^2$, which forces $q$ even; here $q^2 = k^2$ says nothing about the parity of $q$.

The second classical result asks for a prime that any finite list of primes misses.

**Theorem P1.3.30 (infinitely many primes).** For every finite list of primes $p_1, \dots, p_n$ there is a prime that is not in the list. So there are infinitely many primes.

Lean: `Nat.exists_infinite_primes` (Mathlib).

*Proof.* The idea is to build from the list a number that none of the listed primes can divide, and to take a prime factor of it. Let $N = p_1 p_2 \cdots p_n + 1$. Then $N > 1$, and $N$ has a smallest divisor $q > 1$, which is a prime: a smaller divisor of $q$ would be a smaller divisor of $N$ above $1$. Suppose $q = p_i$ for some $i$. Then $q \mid p_1 \cdots p_n$ and $q \mid N$, so $q \mid N - p_1 \cdots p_n = 1$ by rule 2 of the division theorem. This is impossible, since $q > 1$. So $q$ is a prime that is not in the list. $\square$

The number $N$ need not itself be prime.

**Example P1.3.31.** For the list $2, 3, 5, 7, 11, 13$ the number $N = 30031 = 59 \cdot 509$ is not prime, but its smallest divisor $59$ is a prime outside the list. The proof gives a new prime, not a proof that $N$ is prime.

**Example P1.3.32.** For the list $2, 3, 5$ the number $N = 31$ is prime and is new. For the list $2, 3, 5, 7$ the number is $211$, which is prime. The number $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1$ is the first in this sequence that is not prime.

A different kind of statement says that exactly one object has a property. Such a statement is two claims.

**Definition P1.3.33 (uniqueness).** A statement "there is exactly one $x$ with $P(x)$" is proved in two parts: *existence*, an element with $P$, and *uniqueness*: if $P(x)$ and $P(y)$ then $x = y$.

Lean: `∃! x, P x`, with `ExistsUnique` and the constructor `⟨a, ha, fun y hy => ...⟩` (Lean core and Mathlib).

**Example P1.3.34.** The equation $3x + 5 = 11$ has exactly one real solution. Existence: $x = 2$ works. Uniqueness: if $3x + 5 = 11$ and $3y + 5 = 11$, then $3x = 3y$, so $x = y$.

**Example P1.3.35.** A binary operation $\ast$ on a set $S$ has at most one *identity* $e$, with $e \ast s = s = s \ast e$ for all $s$. If $e$ and $e'$ are both identities, then $e = e \ast e' = e'$, where the first equation uses that $e'$ is an identity and the second uses that $e$ is. Only uniqueness is claimed, since an operation need not have an identity.

The last form separates two meanings of existence: knowing that an object exists and being able to name it.

**Theorem P1.3.36 (a nonconstructive existence).** There are irrational numbers $a$ and $b$ such that $a^b$ is rational.

Lean: no name; the proof is by `by_cases` on the rationality of $\sqrt 2^{\sqrt 2}$.

*Proof.* The idea is a case split on a number whose status is unknown, with a conclusion that holds in both cases. The number $\sqrt 2$ is irrational. Consider $c = \sqrt 2^{\sqrt 2}$. If $c$ is rational, take $a = b = \sqrt 2$. If $c$ is irrational, take $a = c$ and $b = \sqrt 2$. Then $a^b = (\sqrt 2^{\sqrt 2})^{\sqrt 2} = \sqrt 2^{\sqrt 2 \cdot \sqrt 2} = \sqrt 2^2 = 2$, which is rational. In both cases a pair exists. $\square$

**Example P1.3.37.** The proof does not tell which pair works. A deeper theorem of Gelfond and Schneider shows that $\sqrt 2^{\sqrt 2}$ is irrational, so the pair is the second one. A proof that gives the element is *constructive*, and this proof is not.

**Example P1.3.38.** A proof of existence by the pigeonhole principle (Chapter 2) is also nonconstructive in the same sense: it proves that two boxes have the same content and does not find them.

### Proof

The form of the statement chooses the method. A statement that says "there is no" or "is not" has the form of a denial, and a proof by contradiction often starts easily: assume the object exists and examine it. A statement "if $P$ then $Q$" where $Q$ is a denial is easier by contraposition, and so is one where $P$ is complicated and $\neg Q$ is simple.

Each method has a target. A proof by contradiction must derive a contradiction, and a proof by contrapositive must reach the denial of the hypothesis. A "contradiction" that does not contradict the assumption, or a contrapositive that ends somewhere else, is an error; the next section lists such errors. The proof for $\sqrt 2$ is the model: derive a statement ($p$ and $q$ even) and its denial ($p$ and $q$ with no common factor).

### Examples

Three further examples use contradiction where no direct argument is in sight.

**Example P1.3.39 (a proof that cannot be direct).** Claim: there is no pair of integers $x, y$ with $x^2 - y^2 = 2$. Suppose there is a pair. Then $(x - y)(x + y) = 2$. The integers $x - y$ and $x + y$ have the same parity, since their difference is $2y$. If both are odd, the product is odd. If both are even, the product is a multiple of $4$. In neither case is the product $2$. A search over $-100 \le x, y \le 100$ finds no pair, and the proof shows that no larger values help.

**Example P1.3.40 ($\log_{10} 2$).** The number $\log_{10} 2$ is irrational. If $\log_{10} 2 = p/q$ with positive integers $p$ and $q$, then $10^{p/q} = 2$ and $10^p = 2^q$. The left side is $2^p 5^p$ and has a factor $5$, and the right side has no factor $5$. This is a contradiction. The proof uses the fact that each integer larger than $1$ has a prime factorization with the primes unique, which Chapter 5 proves.

**Example P1.3.41 (a prime above $n$).** For each $n \ge 2$, the number $n! + 1$ has a prime divisor larger than $n$. A prime divisor $q \le n$ would divide $n!$ and $n! + 1$, and so would divide $1$. For $n = 5$, $n! + 1 = 121 = 11^2$, and $11 > 5$. For $n = 4$, $n! + 1 = 25$ with the divisor $5 > 4$. For $n = 6$, $n! + 1 = 721 = 7 \cdot 103$, and $7 > 6$.

### Exercises

Exercises 1 and 2 are first uses of the two methods. Exercises 3, 4, 6 and 9 are irrationality proofs, and the second half of Exercise 9 needs more than the pattern of Theorem P1.3.27. Exercises 5, 7 and 10 carry the parity and prime arguments into new settings; Exercise 8 is a uniqueness proof like Example P1.3.35.

1. [10] Prove by the contrapositive that if $5n + 3$ is odd, then $n$ is even.
2. [12] Prove by contradiction that there is no largest integer.
3. [15] Prove that $\sqrt 3$ is irrational. First prove that if $3 \mid p^2$ then $3 \mid p$.
4. [15] Prove that if $r$ is rational and not zero, and $x$ is irrational, then $rx$ is irrational.
5. [M18] Prove that $x^2 - y^2 = 2$ has no integer solution, and decide whether $x^2 - y^2 = 4k + 2$ has solutions in general.
6. [M20] Prove that $\log_{10} 2$ is irrational.
7. [M20] Prove that for every $n \ge 2$ the number $n! + 1$ has a prime divisor larger than $n$.
8. [M22] Prove that an element $a$ of a set with an associative operation has at most one inverse for the identity $e$: if $ab = e = ba$ and $ac = e = ca$, then $b = c$.
9. [M25] Prove that $\sqrt 6$ is irrational and that $\sqrt 2 + \sqrt 3$ is irrational.
10. [M25] Prove that if $a$, $b$, $c$ are integers with $a^2 + b^2 = c^2$, then at least one of $a$ and $b$ is even.

### Lean

Lean has a tactic for each method: `contrapose!` turns a goal $P \to Q$ into $\neg Q \to \neg P$, and `by_contra h` adds the denial of the goal to the context and sets the goal to `False`. A statement of exact existence is proved by giving the element and then showing that any other solution equals it. Mathlib states the infinity of the primes as `Nat.exists_infinite_primes`: for every $n$ there is a prime $p \ge n$. A numerical case, such as the primality of $211$, is checked by `norm_num`, which confirms one instance only.

### Notes and history

The proof of the irrationality of $\sqrt 2$ is attributed to the school of Pythagoras, and the proof of the infinity of the primes is in Book IX of the *Elements*. Euclid's form says that, for any finite list of primes, there is another one, and it avoids the product of all primes. The theorem of Gelfond and Schneider is from 1934, and it shows that $a^b$ is transcendental for algebraic $a \ne 0, 1$ and irrational algebraic $b$, so $\sqrt 2^{\sqrt 2}$ is irrational.

The method of the least counterexample, which Chapter 5 teaches, is a form of proof by contradiction: suppose a counterexample exists, take the smallest one, and show that a smaller one exists.
