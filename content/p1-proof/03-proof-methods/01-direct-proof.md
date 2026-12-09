---
title: Direct proof
sources: [Vel19, LLM18]
reads_with: [Vel19:3.1, Vel19:3.2, Vel19:3.3, LLM18:1.1, LLM18:1.2]
requires: [P1.1, P1.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Direct proof

### Statement

The simplest proof starts from what is given and walks, one justified step at a time, to what is wanted. A student who cannot write its first line is usually stuck on the form of the statement, not on its mathematics, and the form alone says what the first line must be.

The integers $\mathbb{Z}$ serve as the ground. That the sum, difference and product of integers are integers, and the usual laws of arithmetic, are taken as known. Everything else has to be defined, and two notions come first: parity, which sorts integers into two classes, and divisibility, which generalises it.

**Definition P1.3.1 (even, odd, divides).** An integer $n$ is *even* if $n = 2k$ for some integer $k$, and *odd* if $n = 2k + 1$ for some integer $k$. An integer $a$ *divides* an integer $b$, written $a \mid b$, if $b = ak$ for some integer $k$. Then $b$ is a *multiple* of $a$.

Lean: `Even n` is `∃ r, n = r + r`, `Odd n` is `∃ m, n = 2 * m + 1`, and `a ∣ b` is `∃ c, b = a * c` (Mathlib).

Both definitions say "there is an integer $k$ such that", so a proof that an integer is even must name the $k$. The first examples test them at the awkward values, negative numbers and zero.

**Example P1.3.2.** The integer $18 = 2 \cdot 9$ is even, and $-7 = 2 \cdot (-4) + 1$ is odd, so negative numbers fit the definition. Also $0 = 2 \cdot 0$ is even. The number $4 \mid 28$ since $28 = 4 \cdot 7$, and $5 \nmid 28$.

**Example P1.3.3.** Every integer divides $0$, since $0 = a \cdot 0$. The integer $0$ divides only $0$, since $0 \cdot k = 0$. This is why the sentence "$a \mid b$" keeps its meaning for $a = 0$, while "$b / a$" does not.

How does a proof begin? The answer depends only on the shape of the statement, and the list below pairs each shape, to be proved or to be used, with its line.

**The forms of a direct proof.** The shape of the statement decides the first line of the proof.

1. To prove $\forall x \in D\ P(x)$: write "let $x \in D$ be arbitrary" and prove $P(x)$. The letter $x$ must not have a value that was chosen earlier.
2. To prove $\exists x \in D\ P(x)$: give an element $a$ of $D$ and prove $P(a)$.
3. To prove $P \to Q$: write "suppose $P$" and prove $Q$.
4. To prove $P \leftrightarrow Q$: prove $P \to Q$ and $Q \to P$.
5. To prove $P \wedge Q$: prove $P$ and prove $Q$.
6. To prove $P \vee Q$: prove $\neg P \to Q$ (or $\neg Q \to P$), or split into cases and in each case prove one of the two.
7. To use $\forall x\ P(x)$: choose any element $a$ and conclude $P(a)$.
8. To use $\exists x\ P(x)$: write "let $a$ be such that $P(a)$" and continue with a new letter $a$.
9. To use $P \vee Q$: prove the claim in the case $P$ and in the case $Q$.

Lean: the forms are the tactics `intro` (forms 1 and 3), `use` or `exact ⟨a, h⟩` (form 2), `constructor` (forms 4 and 5), `left` and `right` (form 6), `obtain ⟨a, h⟩ := h` (form 8) and `rcases h with h | h` (form 9).

The labels in brackets show which form each sentence of the first example is.

**Example P1.3.4.** Claim: for all integers $n$, if $n$ is even then $n^2$ is even. The proof reads off the forms. Let $n$ be an arbitrary integer (form 1). Suppose $n$ is even (form 3). By the definition, $n = 2k$ for an integer $k$ (form 8). Then $n^2 = 4k^2 = 2(2k^2)$, and $2k^2$ is an integer, so $n^2$ is even.

An existence claim works differently: the work is in finding the witness.

**Example P1.3.5.** Claim: there is an integer $n$ with $n > 1$ and $n^2 = n + 6$. Form 2 asks for an element, so the work is to find one. Try $n = 3$: $3^2 = 9$ and $3 + 6 = 9$. So $n = 3$ works. The other solution of the equation, $n = -2$, fails the condition $n > 1$, so the condition matters.

The rules for combining parities are used so often that they deserve a statement of their own.

**Theorem P1.3.6 (parity).** For integers $a$ and $b$:

1. if $a$ and $b$ are even, then $a + b$ and $ab$ are even;
2. if $a$ is even and $b$ is odd, then $a + b$ is odd and $ab$ is even;
3. if $a$ and $b$ are odd, then $a + b$ is even and $ab$ is odd.

Lean: `Even.add`, `Even.mul_right`, `Odd.add_odd` and `Odd.mul` (Mathlib).

*Proof.* Write each number in the form its parity gives, and the result is visibly $2m$ or $2m + 1$ with $m$ an integer. Let $a = 2s$ or $2s + 1$ and $b = 2t$ or $2t + 1$, as the case needs. For rule 1, $a + b = 2(s + t)$ and $ab = 2(2st)$. For rule 2, let $a = 2s$ and $b = 2t + 1$; then $a + b = 2(s + t) + 1$ and $ab = 2(2st + s)$. For rule 3, let $a = 2s + 1$ and $b = 2t + 1$; then $a + b = 2(s + t + 1)$ and $ab = 4st + 2s + 2t + 1 = 2(2st + s + t) + 1$. In each case the number in brackets is an integer. $\square$

**Example P1.3.7.** For $a = 14$ and $b = 9$ rule 2 gives $a + b = 23 = 2 \cdot 11 + 1$ and $ab = 126 = 2 \cdot 63$. For $a = 7$ and $b = 5$ rule 3 gives $a + b = 12$ and $ab = 35 = 2 \cdot 17 + 1$, so two odd numbers add to an even number but multiply to an odd one. Oddness survives a product of odd numbers but not a sum.

**Example P1.3.8.** Two consequences follow with no new computation. The sum of two integers has the same parity as their difference, since $a - b = a + (-b)$ and $-b$ has the same parity as $b$. And $a + b$ is odd if and only if exactly one of $a$ and $b$ is odd, which is the exclusive or of Chapter 1.

Divisibility has its own rules: $\mid$ is transitive, it survives integer combinations, and a nonzero number has no divisor larger than itself in absolute value.

**Theorem P1.3.9 (properties of division).** For integers $a$, $b$, $c$:

1. if $a \mid b$ and $b \mid c$, then $a \mid c$;
2. if $a \mid b$ and $a \mid c$, then $a \mid (bx + cy)$ for all integers $x$ and $y$;
3. if $a \mid b$ and $b \ne 0$, then $|a| \le |b|$.

Lean: `dvd_trans` (rule 1), `dvd_add` and `Dvd.dvd.mul_right` (rule 2) (Mathlib), and `Int.le_of_dvd` and `Nat.le_of_dvd` for rule 3 in the case $b > 0$ (Lean core).

*Proof.* Unfold $\mid$ into an equation and collect the factor $a$. For rule 1, let $b = ak$ and $c = b\ell$; then $c = a(k\ell)$. For rule 2, let $b = ak$ and $c = a\ell$; then $bx + cy = a(kx + \ell y)$. For rule 3, let $b = ak$. Because $b \ne 0$, also $k \ne 0$, so $|k| \ge 1$ and $|b| = |a||k| \ge |a|$. $\square$

**Example P1.3.10.** Since $6 \mid 12$ and $12 \mid 60$, rule 1 gives $6 \mid 60$. Since $7 \mid 21$ and $7 \mid 56$, rule 2 gives $7 \mid 3 \cdot 21 - 2 \cdot 56 = 63 - 112 = -49$, and indeed $-49 = 7 \cdot (-7)$.

**Example P1.3.11.** Rule 2 is the basis of Euclid's algorithm. If $d$ divides $m$ and $n$ and $m = qn + r$, then $d \mid m - qn = r$. So every common divisor of $m$ and $n$ divides $r$ too. Chapter 5 completes the argument.

When the hypothesis offers an "or", or the claim concerns a quantity such as $|t|$ that is defined by two formulas, the proof splits into cases.

**Proof by cases.** To prove $R$ from $P \vee Q$ a proof treats the case $P$ and the case $Q$ apart. The cases must cover all possibilities. They need not be disjoint.

The triangle inequality is the standard example: two cases, but one pair of bounds serves both.

**Theorem P1.3.12 (the triangle inequality).** For real numbers $x$ and $y$, $|x + y| \le |x| + |y|$.

Lean: `abs_add_le` (Mathlib).

*Proof.* The idea is to bound $x + y$ from both sides at once, and then to let the two cases of the absolute value pick the side that is needed. Recall that $|t| = t$ for $t \ge 0$ and $|t| = -t$ for $t < 0$, and that $-|t| \le t \le |t|$ for all $t$. Add the two inequalities for $x$ and for $y$: $-(|x| + |y|) \le x + y \le |x| + |y|$. For $x + y \ge 0$ the value $|x + y|$ is $x + y$, and the right inequality is the claim. For $x + y < 0$ the value is $-(x + y)$, and the left inequality gives $-(x + y) \le |x| + |y|$. $\square$

**Example P1.3.13.** For $x = 3$ and $y = -5$ the inequality is strict: $|x + y| = 2 \le 8 = |x| + |y|$, because the two numbers pull in opposite directions. For $x = 4$ and $y = 9$ the two sides are equal, $13$, because the signs agree. So it is neither always strict nor always an equation.

**Example P1.3.14.** Cases also settle statements about integers. For all $n$, $n^2 + n$ is even. If $n$ is even, then $n^2$ and $n$ are even and the sum is even by rule 1. If $n$ is odd, then $n^2$ is odd by rule 3 of the parity theorem, so $n^2 + n$ is a sum of two odd numbers and is even. For $n = 0, \dots, 7$ the values of $n^2 + n$ are $0, 2, 6, 12, 20, 30, 42, 56$, all even, as the proof says they must be.

### Proof

The forms of a direct proof are not tricks. They come from the meaning of the quantifiers and connectives of Chapter 1, and a proof that follows them needs no clever idea at its first step. A reader who cannot start should write the statement in logical form, as in Chapter 1, and then write the first line that the form asks for.

The proof of "$n$ even implies $n^2$ even" also shows what a universal proof must not do: it never chooses a value for $n$. If a proof of a universal statement says "take $n = 4$" and checks the claim for $4$, it has proved a case, not the statement. Section 3 returns to this error.

### Examples

Three more examples combine the forms with the theorems above.

**Example P1.3.15 (a chain of divisors).** Prove that if $a \mid b$ and $a \mid (b + 1)$, then $a = \pm 1$. By rule 2 of the division theorem, $a \mid (b + 1) - b = 1$. By rule 3, $|a| \le 1$, and $a \ne 0$ since $0 \nmid 1$. So $a = 1$ or $a = -1$.

**Example P1.3.16 (the square mod 4).** For every integer $n$, $n^2 = 4q$ or $n^2 = 4q + 1$ for some $q$. If $n = 2k$, then $n^2 = 4k^2$. If $n = 2k + 1$, then $n^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$. For $n = 0, \dots, 99$ the remainder of $n^2$ modulo $4$ is always $0$ or $1$, but a hundred cases are only evidence; the proof says that no other remainder can occur for any integer.

**Example P1.3.17 (an inequality).** For real $x$ and $y$, $xy \le (x^2 + y^2) / 2$. The difference of the two sides is $(x^2 + y^2) / 2 - xy = (x - y)^2 / 2$, which is not negative, since a square of a real number is not negative. For $x = 3$ and $y = 5$ the two sides are $15$ and $17$. The same step, with $\sqrt{x}$ and $\sqrt{y}$ for $x, y \ge 0$, gives $\sqrt{xy} \le (x + y) / 2$.

### Exercises

Start with Exercises 1, 2 and 8, which need only the definitions and the first forms. Exercises 3 and 4 practise proof by cases. Exercises 5, 6 and 10 combine cases with the remainders of squares and cubes, and Exercise 7 asks for the two inequalities of Example P1.3.17 in full. Exercise 9 tests a claim that finite evidence seems to support.

1. [10] Prove that the sum of an odd integer and an even integer is odd.
2. [12] Prove that if $a \mid b$ and $a \mid c$, then $a \mid (b + c)$ and $a \mid bc$.
3. [15] Prove that $3n^2 + n$ is even for every integer $n$, by cases on the parity of $n$.
4. [15] Prove that $\max(x, y) = (x + y + |x - y|) / 2$ for real $x$ and $y$, by cases on $x \le y$ and $x > y$.
5. [M18] Prove that $n^2 \bmod 4$ is $0$ or $1$, and use it to show that no integer sum $a^2 + b^2$ has the form $4k + 3$. Show that $2023$ is not a sum of two squares.
6. [M20] Prove that the product of three consecutive integers is divisible by $6$.
7. [M20] Prove that $xy \le (x^2 + y^2) / 2$ for all reals, and that $\sqrt{xy} \le (x + y) / 2$ for $x, y \ge 0$.
8. [M22] Prove that if $a$ and $b$ are positive integers with $a \mid b$ and $b \mid a$, then $a = b$.
9. [M22] Show that the statement "for all $n \ge 0$, $n^2 + n + 41$ is prime" has its first failure at $n = 40$. Why does this not contradict the proof method of this section?
10. [M25] Prove that $n^3 - n$ is divisible by $3$ for every integer $n$, by cases on $n \bmod 3$, and use the product of three consecutive integers to show that it is divisible by $6$.

### Lean

In Lean a proof of a universal implication is a function: it takes an arbitrary $n$ and a proof of the hypothesis and returns a proof of the conclusion. So the even-square statement of Example P1.3.4 is two lines, one that unpacks the witness $k$ and one that supplies $2k^2$, the same two steps as on paper. A claim about a bounded range, such as the values of $n^2 + n$ for $n = 0, \dots, 7$, is checked by evaluation, which verifies those cases and nothing more; linear claims about integers, such as $2023 \bmod 4 = 3$, are decided by the tactic `omega`.

### Notes and history

The ancient Greek mathematicians gave the first proofs in this style, and the *Elements* of Euclid, around 300 BCE, uses the forms of direct proof and of proof by contradiction throughout. The prime-producing polynomial $n^2 + n + 41$ of Exercise 9 is a shift of a polynomial of Euler from 1772.

TAOCP Section 1.1 argues that Algorithm E stops with the greatest common divisor, and the argument rests on the rule that a common divisor of $m$ and $n$ divides $m - qn$ (rule 2 of the theorem on division). Section 1.2.1 proves its first claims by induction, and each claim has the shape "for all $n \ge 1$" of form 1 of this section.
