---
title: The principle of induction
sources: [Vel19, LLM18]
reads_with: [Vel19:6.1, Vel19:6.2, LLM18:6.1, LLM18:6.2]
requires: [P1.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The principle of induction

### Statement

The *natural numbers* are $0, 1, 2, \dots$, and every natural number is reached from $0$ by adding $1$ some number of times. Induction turns that fact into a method of proof: a property that holds for $0$ and passes from each number to the next holds for all of them.

**Theorem P1.4.1 (the principle of induction).** Let $P(n)$ be a statement about the natural number $n$. If $P(0)$ is true, and for every natural number $k$ the statement $P(k) \to P(k + 1)$ is true, then $P(n)$ is true for every natural number $n$.

Lean: `Nat.rec` is the principle, the tactic `induction n with | zero => ... | succ k ih => ...` is the way to use it, and `Nat.le_induction` is the form with a base $a$ (Lean core and Mathlib).

In most treatments the principle is an axiom of the natural numbers (the axiom of Peano), and Chapter 5 shows that it is equivalent to the well-ordering principle. In practice it fixes the shape of every proof that uses it, which has three parts.

1. The *statement*: say what $P(n)$ is, in a sentence that does not use the proof.
2. The *base case*: prove $P(0)$, or $P(a)$ for the first number $a$ of the claim.
3. The *step*: let $k$ be a natural number (with $k \ge a$) and assume $P(k)$, the *induction hypothesis*. Prove $P(k + 1)$.

Many claims begin at $1$ or at $4$, so the principle needs a form with a free starting point.

**Definition P1.4.2 (the form with a base $a$).** If $P(a)$ is true, and $P(k) \to P(k + 1)$ for every $k \ge a$, then $P(n)$ is true for every $n \ge a$. The form with base $a$ follows from the form with base $0$ applied to the statement $Q(m) = P(a + m)$.

In the first examples the step splits off the last term and applies the hypothesis to the rest.

**Example P1.4.3 (the odd numbers).** Claim: for $n \ge 1$, $1 + 3 + 5 + \cdots + (2n - 1) = n^2$. Base: for $n = 1$ both sides equal $1$. Step: assume $1 + 3 + \cdots + (2k - 1) = k^2$. Then $1 + 3 + \cdots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2$. This is the claim for $k + 1$. For $n = 10$ the sum is $100$.

**Example P1.4.4 (the sum of the first $n$ numbers).** Claim: for $n \ge 0$, $0 + 1 + 2 + \cdots + n = n(n + 1)/2$. Base: for $n = 0$ both sides are $0$. Step: assume the formula for $k$. Then the sum up to $k + 1$ is $k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2$, which is the formula for $k + 1$.

Lean: `Finset.sum_range_succ` is the lemma that peels the last term of a sum over `Finset.range`; with `induction n` and `simp [Finset.sum_range_succ]` it is the usual route to such a formula.

**Example P1.4.5 (the geometric sum).** Claim: for $n \ge 0$ and $r \ne 1$, $1 + r + r^2 + \cdots + r^n = (r^{n+1} - 1)/(r - 1)$. Base: $n = 0$ gives $1 = (r - 1)/(r - 1)$. Step: the sum up to $k + 1$ is $(r^{k+1} - 1)/(r - 1) + r^{k+1} = (r^{k+1} - 1 + r^{k+2} - r^{k+1})/(r - 1) = (r^{k+2} - 1)/(r - 1)$. For $r = 2$ and $n = 9$ the sum is $1023 = 2^{10} - 1$.



**Example P1.4.6 (a divisibility).** Claim: for $n \ge 0$, $5 \mid 2^{2n+1} + 3^{2n+1}$. Base: $2 + 3 = 5$. Step: if $2^{2k+1} + 3^{2k+1} = 5m$, then $2^{2k+3} + 3^{2k+3} = 4 \cdot 2^{2k+1} + 9 \cdot 3^{2k+1} = 4(2^{2k+1} + 3^{2k+1}) + 5 \cdot 3^{2k+1} = 5(4m + 3^{2k+1})$. For $n = 1$ the number is $8 + 27 = 35 = 5 \cdot 7$.



**Example P1.4.7 (an inequality with a base other than $0$).** Claim: for $n \ge 4$, $3^n > n^3$. Base: $81 > 64$. Step: assume $3^k > k^3$ with $k \ge 4$. Then $3^{k+1} > 3k^3$. Also $(k + 1)^3 = k^3 + 3k^2 + 3k + 1$, and $3k^2 + 3k + 1 \le 2k^3$ for $k \ge 4$, since $2k^3 \ge 8k^2 = 3k^2 + 5k^2$ and $5k^2 \ge 3k + 1$. So $3k^3 \ge (k + 1)^3$ and $3^{k+1} > (k + 1)^3$. The claim is true for $n = 0, 1, 2$ ($1 > 0$, $3 > 1$, $9 > 8$) and false for $n = 3$, where $27 = 27$. So the base cannot be moved below $4$: the step needs $k \ge 4$, and the claim fails at $3$, although it holds for every $n$ except $3$.

**Example P1.4.8 (Bernoulli's inequality).** Claim: for a real $x \ge -1$ and $n \ge 0$, $(1 + x)^n \ge 1 + nx$. Base: $1 \ge 1$. Step: $(1 + x)^{k+1} = (1 + x)(1 + x)^k \ge (1 + x)(1 + kx) = 1 + (k + 1)x + kx^2 \ge 1 + (k + 1)x$. The first inequality multiplies the hypothesis by $1 + x \ge 0$.

### Proof

The idea is to suppose that the property fails somewhere, look at the first failure, and see that the step contradicts it.

*Proof of the principle from the definition of $\mathbb N$.* Suppose $P(0)$ and all $P(k) \to P(k + 1)$ hold, and suppose $P(n)$ fails for some $n$. The proof is by the well-ordering principle of Chapter 5: let $m$ be the least $n$ with $P(n)$ false. Then $m \ne 0$, so $m = k + 1$ for a natural number $k$, and $P(k)$ is true since $k < m$. The step gives $P(k + 1) = P(m)$, a contradiction. $\square$

This is not a proof from nothing, because it uses the well-ordering principle. In a development from the axioms, one of the two is an axiom. Both are true, and each follows from the other (Chapter 5, Section 2).

A common worry is that the step assumes what it is to prove. The step of an induction is an implication, and the proof of an implication assumes the hypothesis, so the induction hypothesis $P(k)$ is *assumed*, not proved, in the step. This is not a circle: the proof of the step is valid for the general $k$, and the base case makes it a chain, as a row of dominoes falls when the first one is pushed and each one pushes the next.

### Examples



**Example P1.4.9 (sum of cubes).** Claim: $1^3 + 2^3 + \cdots + n^3 = (n(n + 1)/2)^2$ for $n \ge 1$. Base: $1 = 1$. Step: the sum up to $k + 1$ is $(k(k + 1)/2)^2 + (k + 1)^3 = (k + 1)^2 (k^2/4 + k + 1) = (k + 1)^2 (k + 2)^2 / 4$. The sum of the first $n$ cubes is the square of the sum of the first $n$ numbers. For $n = 3$: $1 + 8 + 27 = 36 = 6^2$.

**Example P1.4.10 (a divisibility by cases of the step).** Claim: for $n \ge 1$, $n^3 + 2n$ is divisible by $3$. Base: $3$. Step: $(k + 1)^3 + 2(k + 1) = k^3 + 2k + 3k^2 + 3k + 3$, which is the sum of the number $k^3 + 2k$ and the multiple $3(k^2 + k + 1)$ of $3$. For $n = 4$ the number is $72 = 3 \cdot 24$.

**Example P1.4.11 (a recurrence).** Let $a_0 = 0$ and $a_{n+1} = 2a_n + 1$. Then $a_n = 2^n - 1$. Base: $a_0 = 0 = 2^0 - 1$. Step: $a_{k+1} = 2(2^k - 1) + 1 = 2^{k+1} - 1$. The sequence begins $0, 1, 3, 7, 15, 31$.

### Pitfalls

An induction proof can fail in four places. Each gives a false proof of a false claim or an incomplete proof of a true one.

The first is a missing base case. Let $P(n)$ be "$n^2 + n + 1$ is even". The step is true: $(k + 1)^2 + (k + 1) + 1 = (k^2 + k + 1) + 2(k + 1)$ is even if $k^2 + k + 1$ is. But $P(0)$ is false, since $1$ is odd, and the claim is false for every $n$, since $n^2 + n$ is even and $n^2 + n + 1$ is odd. The step alone proves nothing.

The second is a step that fails at the first value. The claim "all horses have the same color" of Chapter 3 has a step that fails from $n = 1$ to $n = 2$. The step must hold for every $k \ge a$, including the smallest.

The third is a hypothesis used for the wrong $k$. The step may use $P(k)$, but it may not use $P(k + 1)$, and a proof of $P(k + 1)$ that uses $P(k + 1)$ is a circle.

The fourth is a claim with a variable that nobody has decided about. In "$n^2 + n$ is even for $n \ge 0$", the statement $P(n)$ is about one $n$. A claim with two variables, such as "$m + n = n + m$ for all $m$ and $n$", needs a decision: the induction runs over one of them, and the other is held fixed.

### Exercises

Exercises 1 to 8 are standard sums, divisibilities and inequalities in rising order of difficulty. Exercise 9 asks for the necessity of a hypothesis, and Exercise 10 for the broken step in an induction that looks complete.

1. [10] Prove by induction that $1 + 2 + \cdots + n = n(n + 1)/2$ for $n \ge 1$, and use it to find $1 + 2 + \cdots + 100$.
2. [10] Prove that $2 + 4 + \cdots + 2n = n(n + 1)$ for $n \ge 1$.
3. [12] Prove that $3 \mid 4^n - 1$ for $n \ge 0$ and that $5 \mid 6^n - 1$ for $n \ge 0$.
4. [12] Prove that $1 + 2 + 4 + \cdots + 2^n = 2^{n+1} - 1$ for $n \ge 0$, and use it to find the number of nodes in a complete binary tree with $10$ levels (levels $0$ to $9$).
5. [14] Prove that $2^n \ge n + 1$ for $n \ge 0$, and that $n! \ge 2^{n-1}$ for $n \ge 1$.
6. [15] Prove that $\sum_{k=1}^n k \cdot 2^k = (n - 1)2^{n+1} + 2$ for $n \ge 1$.
7. [M18] Prove that $\sum_{k=1}^n k(k + 1) = n(n + 1)(n + 2)/3$ for $n \ge 1$.
8. [M20] Prove that $7 \mid 8^n - 1$ for $n \ge 0$ and that $6 \mid n^3 - n$ for $n \ge 0$ by induction on $n$.
9. [M20] Prove Bernoulli's inequality $(1 + x)^n \ge 1 + nx$ for real $x \ge -1$ and $n \ge 0$, and show that the condition $x \ge -1$ cannot be dropped.
10. [M24] Find the error in this proof of "$3^n < 2^n + 10$ for all $n \ge 0$": base $3^0 = 1 < 11$; step $3^{k+1} = 3 \cdot 3^k < 3(2^k + 10) = 3 \cdot 2^k + 30$, "which is less than $2^{k+1} + 10$". Find the first $n$ for which the claim fails.

### Lean

The induction tactic produces two goals, the base case and the step with the hypothesis in the context. For a base other than $0$, the form with a base $a$ gives the goal at $a$ and the step for $n \ge a$. A sum over a range of naturals splits off its last term by one rewriting lemma, and applying it with the simplifier followed by ring normalization closes many formulas of this section.

### Notes and history

The method is old: it has forms in Pascal's treatise of 1654 on the arithmetic triangle, and in the work of Fermat on the method of descent, and the name *mathematical induction* is due to De Morgan in the nineteenth century. The axioms of Peano of 1889 take the principle as one of the axioms. TAOCP Section 1.2.1 states the principle and uses it for the first formulas of that section; the step from the formula to its proof is the part this chapter trains, and the next section shows what to do when the formula must first be found.
