---
title: Writing proofs and common errors
sources: [Vel19, LLM18]
reads_with: [Vel19:3.5, Vel19:3.7, LLM18:1.1, LLM18:1.6]
requires: [P1.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Writing proofs and common errors

### Statement

A proof has two readers, the author and everyone else, and both must be able to see that it is right. A correct argument that hides its method, or that leaves a step without a reason, fails the second reader and often the first. Most false proofs are not wild; they contain one step that looks like a rule and is not. This section completes the list of forms with cases, symmetry, equivalence and the counterexample, and then turns to writing and to the common errors.

Proof by cases, already used for the triangle inequality, comes first.

**Definition P1.3.42 (proof by cases).** To prove $P$, find statements $C_1, \dots, C_k$ such that $C_1 \vee \cdots \vee C_k$ is true, and prove $C_i \to P$ for each $i$. The cases must cover all possibilities. They need not be disjoint.

Lean: `rcases h with h1 | h2` and `by_cases h : p` (Lean core and Mathlib).

The only thing a proof by cases can get wrong is the cover: a missing case is a gap, while an overlap costs nothing.

**Example P1.3.43.** Claim: for every real number $x$, $|x| \ge x$. Case $x \ge 0$: $|x| = x$. Case $x < 0$: $|x| = -x > 0 > x$. The cases cover all reals, since a real number is either at least $0$ or below it.

**Example P1.3.44.** Claim: for every integer $n$, the number $n^2 + n$ is even, as in Example P1.3.14. Case $n$ even: $n = 2k$ gives $4k^2 + 2k = 2(2k^2 + k)$. Case $n$ odd: $n = 2k + 1$ gives $n(n + 1)$ with $n + 1 = 2(k + 1)$, so the product is even. This time the cases are disjoint and cover all integers.

Sometimes two cases are copies of each other under a change of names. Then the proof may write one and say why the other is the same.

**Definition P1.3.45 (without loss of generality).** The phrase "without loss of generality" (abbreviated *wlog*) in a proof means that a case is omitted because it follows from another case by a symmetry. The symmetry must be real: the statement must be unchanged when the roles of two objects are exchanged.

Lean: `wlog h : a ≤ b with H` (Mathlib).

The next two examples show the symmetry holding and failing.

**Example P1.3.46.** Claim: for real numbers $a$ and $b$, $\max(a, b) + \min(a, b) = a + b$. Wlog $a \le b$, since the claim is unchanged when $a$ and $b$ are exchanged. Then $\max = b$ and $\min = a$, and the sum is $a + b$.

**Example P1.3.47 (a false use of wlog).** Claim: for real numbers $a$ and $b$, $a - b \ge 0$. A reader who writes "wlog $a \ge b$" proves a false claim from a true case. The statement changes when $a$ and $b$ are exchanged, so no symmetry exists.

An equivalence is two implications; for a list of equivalent statements, a cycle of implications is shorter than proving every pair.

**Definition P1.3.48 (proof of an equivalence).** To prove $P \leftrightarrow Q$, prove $P \to Q$ and $Q \to P$. To prove that statements $P_1, \dots, P_n$ are all equivalent, prove a cycle $P_1 \to P_2 \to \cdots \to P_n \to P_1$.

Lean: `Iff.intro`, written `constructor` for a goal `P ↔ Q`; for a list, `tfae_have` and `tfae_finish` (Mathlib).

**Example P1.3.49.** Claim: for an integer $n$, $n$ is odd iff $n^2$ is odd. If $n$ is odd, then $n^2$ is odd by the parity theorem. If $n^2$ is odd, then $n$ is odd by the contrapositive of the claim "$n$ even implies $n^2$ even".

**Example P1.3.50.** Claim: for sets $A$ and $B$ the three statements $A \subseteq B$, $A \cup B = B$ and $A \cap B = A$ are equivalent. The cycle of three implications in Chapter 2, Section 1 proves it, and it needs three proofs, not six.

The remaining form works against a statement. Proving a universal claim takes an argument for every element, but refuting it takes one element, and it is the first thing to try on a statement that looks doubtful.

**Definition P1.3.51 (a counterexample).** A *counterexample* to $\forall x\, P(x)$ is one element $a$ with $\neg P(a)$. One counterexample disproves a universal statement, and many examples do not prove it.

Lean: `push_neg` and `use a` for a goal `¬ ∀ x, P x` (Mathlib).

**Example P1.3.52.** The claim "for every integer $n \ge 0$, $n^2 + n + 41$ is prime" is true for $n = 0, 1, \dots, 39$ and false for $n = 40$: the number is $1681 = 41^2$. Forty correct cases do not make a proof.

**Example P1.3.53.** The claim "if $a \mid bc$ then $a \mid b$ or $a \mid c$" is false: $a = 6$, $b = 2$, $c = 3$ gives $6 \mid 6$ but $6 \nmid 2$ and $6 \nmid 3$. It is true when $a$ is a prime, which is a theorem of Chapter 5, so the counterexample must use a composite $a$.

### Proof

A proof is also a piece of writing, and a few rules of style prevent most of the trouble.

1. State what is to be proved, and say which method is in use at the start: "by contradiction", "by cases", "prove both directions".
2. Introduce each symbol before it is used, with its type: "let $n$ be an integer". Do not reuse a symbol for two objects.
3. Give a reason with each step, or make the reason clear from the step. "Since $n = 2k$" or "by rule 2 of the division theorem" are reasons.
4. Say what is assumed and what is proved. A line that is only assumed must not appear as if it were proved.
5. Use words between the formulas, such as "so", "then", "since", "because", "suppose". A column of formulas without words has no logic that the reader can check.
6. End with the statement that was to be proved, or a mark, and check that the last line is that statement.

The errors that occur most often have names, because a name makes an error easier to see, and most of them have a test.

The first is to *assume the conclusion*: the proof starts from the claim and derives a true statement, which proves nothing unless every step can be reversed. The test is to read it from the last line to the first, where each step must follow from the next.

Another is *dividing by zero*: dividing by an expression without showing that it is not zero. A third is the *conclusion from examples*, a finite list of cases offered as a proof of a claim for all $n$; the test is to ask which cases are not in the list.

*Confusing the converse with the statement* means concluding $P$ from $P \to Q$ and $Q$. The test is to write the implication with the letters and compare. A *hidden quantifier* reads "for every $x$ there is a $y$" as "there is a $y$ for every $x$" (Chapter 1, Section 3), and the test is to ask whether the $y$ may depend on $x$.

A *circular argument* proves $P$ by using $P$, or a statement equivalent to $P$, perhaps inside a lemma. Last, the *wrong negation* takes the denial of "for all $x$, $P$ and $Q$" to be "for all $x$, not $P$ and not $Q$"; the test is to apply the laws of Chapter 1, Section 3.

### Examples

Four examples show where a plausible argument goes wrong or stops short.

**Example P1.3.54 (a false proof that $1 = 2$).** Let $a = b$. Then $a^2 = ab$, so $a^2 - b^2 = ab - b^2$, and $(a + b)(a - b) = b(a - b)$. Divide by $a - b$ to get $a + b = b$, so $2b = b$ and $2 = 1$. The error is the division: $a - b = 0$ because $a = b$.

**Example P1.3.55 (an induction-like error, in advance of Chapter 4).** A false proof says that all horses have the same colour. The claim for one horse is true. For a set of $n + 1$ horses, remove one horse and use the claim for the other $n$, then remove another horse and do the same. The two sets of $n$ horses share horses, so all $n + 1$ have the same colour. The error is that for $n + 1 = 2$ the two sets of one horse share no horse, so the step fails there. The lesson is that every case of a step must be checked, including the smallest.

**Example P1.3.56 (a claim for small cases).** The claim "every positive integer is a sum of two squares of integers" holds for $1 = 1^2 + 0^2$, $2 = 1^2 + 1^2$, $4 = 2^2 + 0^2$ and $5 = 2^2 + 1^2$. It fails for $3$, since the squares up to $3$ are $0$ and $1$, and the sums of two of them are $0$, $1$ and $2$. Four successes and one counterexample: the counterexample decides.

**Example P1.3.57 (a check is not a proof).** The identity $(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$ gives, for $a = 1$, $b = 2$, $c = 3$, $d = 4$, the value $5 \cdot 25 = 125$ on the left and $(3 - 8)^2 + (4 + 6)^2 = 25 + 100 = 125$ on the right. The check agrees, and it proves the identity for these four numbers only. The proof is the expansion of both sides, which gives $a^2c^2 + a^2d^2 + b^2c^2 + b^2d^2$ each time.

### Exercises

Exercises 1, 2, 4, 6 and 9 practise cases, wlog and equivalence. Exercises 3, 7 and 10 ask for an error to be found or built, and Exercises 5 and 8 are counterexample searches.

1. [10] Prove by cases that $|x| \ge x$ for every real $x$, and that $|xy| = |x||y|$ for real $x$ and $y$.
2. [12] Prove that for every integer $n$ the number $n^2 + n$ is even, and that $n^3 - n$ is divisible by $3$.
3. [14] Find the error in the proof that $1 = 2$ above, and give a similar false proof that $0 = 1$ that has a division by zero in another form.
4. [15] Prove that for real numbers $a$ and $b$, $\max(a, b) = (a + b + |a - b|)/2$, with a wlog.
5. [16] Give a counterexample to each: (a) if $a \mid bc$ then $a \mid b$ or $a \mid c$; (b) if $n^2 > n$ then $n > 1$, for integers $n$; (c) if $a^2 = b^2$ then $a = b$, for real $a$ and $b$.
6. [18] Prove that for integers $n$ the three statements are equivalent: (i) $n$ is even; (ii) $n^2$ is even; (iii) $n^2$ is divisible by $4$.
7. [20] Find the error: "Claim: if $x$ is a real number with $x^2 = x$, then $x = 1$. Proof: divide both sides by $x$."
8. [M20] Find the smallest $n \ge 0$ for which $n^2 + n + 41$ is not prime, and prove that the number is not prime for that $n$. List all such $n \le 100$ with a computer.
9. [M22] Prove that for integers $a$ and $b$, $a + b$ is even iff $a$ and $b$ have the same parity.
10. [M25] The sentence "for every $x$ there is a $y$ with $y > x$" and the sentence "there is a $y$ such that for every $x$, $y > x$" differ. Give a domain in which the first is true and the second false, and a domain in which both are false. Say what the error is in a proof that goes from the first sentence to the second.

### Lean

A proof by cases is a case split on a disjunction, and an equivalence is two goals, one for each direction. A refutation of a universal claim by a counterexample instantiates the claim at one value, here $40$ for Euler's polynomial, and evaluates. Lean also resists the division by zero of the false proof that $1 = 2$: the lemma that cancels a factor asks for a proof that the factor is not zero, and for $a - b$ there is none when $a = b$.

### Notes and history

The rules for the text follow the practice of the two spine texts. Velleman treats the writing of a proof together with each method, and Lehman, Leighton and Meyer give a chapter on the first rules of proofs with a list of false proofs, of which the horses are the classic one (it is due to Polya). The polynomial $n^2 + n + 41$ is due to Euler.
