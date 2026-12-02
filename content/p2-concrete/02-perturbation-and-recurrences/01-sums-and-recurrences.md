---
title: Sums and recurrences
sources: [GKP94, Knu97]
reads_with: [GKP94:1.1, GKP94:1.2, GKP94:1.3, GKP94:2.2]
requires: [P1, P2.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Sums and recurrences

### Statement

Adding one more term to a sum is a step of a recurrence, and solving a first order recurrence is, more often than not, evaluating a sum. So a sum and a recurrence are two views of one object, and a method for one is a method for the other. This section makes the link exact and then gives two ways to solve a recurrence. The repertoire method handles a recurrence that has parameters, by solving it for a few simple sequences and combining the answers. The summation factor handles a linear recurrence of the first order, by changing the unknown until the recurrence becomes the rule of a sum.

**Definition P2.2.1 (recurrence).** A *recurrence* for a sequence $x_0, x_1, x_2, \dots$ gives some first values $x_0, \dots, x_{d-1}$, the *initial values*, and a rule that gives $x_n$ for $n \ge d$ from $n$ and the earlier values $x_0, \dots, x_{n-1}$. A *solution* is a sequence that satisfies the initial values and the rule. A *closed form* of the solution is a formula for $x_n$ that does not refer to earlier values, such as a polynomial in $n$ or a sum of powers $c^n$.

Lean: Mathlib defines sequences by recursion on `ℕ` with `Nat.rec` or with pattern matching; `LinearRecurrence` is the structure for linear recurrences with constant coefficients, and Section 2.3 uses it.

**Example P2.2.2.** The partial sums $S_n = \sum_{k=0}^{n} a_k$ satisfy the recurrence $S_0 = a_0$ and $S_n = S_{n-1} + a_n$ for $n \ge 1$. This is the recursive definition of the sum with limits of Section 1.1, read as a recurrence.

**Example P2.2.3.** The recurrence $x_0 = 1$, $x_n = 2 x_{n-1}$ has the solution $x_n = 2^n$. The recurrence $y_0 = 0$, $y_1 = 1$, $y_n = y_{n-1} + y_{n-2}$ for $n \ge 2$ has two initial values and a rule that looks two steps back; its solution is the sequence of Fibonacci numbers $0, 1, 1, 2, 3, 5, 8, \dots$, and Section 2.3 finds a closed form.

A recurrence is a definition, so it should define something. The next theorem says that the initial values and the rule fix the sequence completely, and that is the fact that all later checks rest on: to show that a sequence is the solution, it is enough to show that it has the right initial values and obeys the rule.

**Theorem P2.2.4 (one solution).** A recurrence with initial values $x_0, \dots, x_{d-1}$ and a rule $x_n = G_n(x_0, \dots, x_{n-1})$ for $n \ge d$, where each $G_n$ is a function defined for all arguments, has exactly one solution.

Lean: in Mathlib a definition by recursion on `ℕ` gives the existence, and the uniqueness is a proof by `Nat.strong_induction_on`; for linear recurrences it is `LinearRecurrence.eq_mk_of_is_sol_of_eq_init` (proved in Mathlib).

*Proof.* Existence is a definition by recursion, and uniqueness is a strong induction in which each value is forced by the earlier ones. For existence, define $x_0, \dots, x_{d-1}$ as given, and for $n \ge d$ define $x_n$ by the rule, from the values already defined; P1 justifies definitions by recursion. For uniqueness, let $x$ and $y$ be two solutions, and use strong induction on $n$ to prove $x_n = y_n$. For $n < d$ both are the given initial value. For $n \ge d$, the induction hypothesis gives $x_k = y_k$ for all $k < n$, so $x_n = G_n(x_0, \dots, x_{n-1}) = G_n(y_0, \dots, y_{n-1}) = y_n$. $\square$

**Definition P2.2.5 (factorial and termial).** For $n \ge 0$, the *factorial* is $n! = \prod_{k=1}^{n} k$ and the *termial* is $n? = \sum_{k=1}^{n} k$. By the definitions of the product and the sum with limits, they satisfy the recurrences $0! = 1$, $n! = (n-1)!\, n$ and $0? = 0$, $n? = (n-1)? + n$ for $n \ge 1$.

Lean: Mathlib `Nat.factorial` (notation `n !`), with `Nat.factorial_zero`, `Nat.factorial_succ` and `Finset.prod_range_add_one_eq_factorial` (proved in Mathlib); the termial has no own name and is `∑ i ∈ Finset.range (n + 1), i`.

**Example P2.2.6.** The first factorials are $1, 1, 2, 6, 24, 120, 720$ for $n = 0, \dots, 6$, and $10! = 3628800$. The factorial counts the orderings of $n$ objects: there are $n$ choices for the first object and $(n-1)!$ orderings of the rest, which is the recurrence $n! = n \cdot (n-1)!$ said in words.

**Example P2.2.7.** The first termials are $0, 1, 3, 6, 10, 15, 21$ for $n = 0, \dots, 6$. The termial counts the pairs $(i, j)$ with $1 \le i \le j \le n$, since for each $j$ there are $j$ choices of $i$. The example on pairs below the diagonal in Section 1.3 counted these pairs as $n(n+1)/2$, so $n? = n(n+1)/2$; the theorem on the termial below gives a second proof.

The link between the two views is a single equivalence: a first order recurrence whose rule only adds a term is the same as a sum.

**Proposition P2.2.8 (sums solve first order recurrences).** A sequence satisfies $x_n = x_{n-1} + a_n$ for all $n \ge 1$ if and only if $x_n = x_0 + \sum_{k=1}^{n} a_k$ for all $n \ge 0$.

Lean: Mathlib `Finset.sum_range_induction` (proved in Mathlib), which proves a closed form for a sum from its recurrence, and `Finset.eq_sum_range_sub`, which writes $x_n$ as $x_0$ plus the sum of the differences; `Finset.sum_range_succ` gives the other direction.

*Proof.* One direction is the definition of the sum, and the other is a telescoping sum. Let $x_n = x_0 + \sum_{k=1}^{n} a_k$. For $n \ge 1$ the recursive definition of the sum gives $x_n = x_0 + \sum_{k=1}^{n-1} a_k + a_n = x_{n-1} + a_n$. Conversely, if $x_n = x_{n-1} + a_n$ for $n \ge 1$, then $x_k - x_{k-1} = a_k$, and the telescoping sum of Section 1.2 gives $\sum_{k=1}^{n} a_k = x_n - x_0$. $\square$

Now to the methods. Suppose a recurrence has the shape $x_n = c_n x_{n-1} + (\text{an inhomogeneous part})$ and the inhomogeneous part has a few free parameters. Solving it afresh for each choice of the parameters is wasteful, since the answer depends on the parameters in a simple way. The repertoire method makes use of that: it solves the problem for a handful of easy sequences, and combines them.

**Definition P2.2.9 (repertoire method).** Consider a recurrence with parameters $\alpha, \beta, \gamma$ of the form $x_0 = \alpha$ and $x_n = c_n x_{n-1} + \beta f(n) + \gamma g(n)$ for $n \ge 1$, where $c_n$, $f$ and $g$ are given. The *repertoire method* solves it as follows. Choose simple sequences $x_n$, the *repertoire*, such as $1$, $n$, $n^2$ or $2^n$. For each, find the values of $\alpha, \beta, \gamma$ for which it is a solution. Each choice gives one linear equation for the functions $A$, $B$, $C$ of the theorem below. Enough equations determine $A$, $B$ and $C$.

Lean: not a Lean notion; each closed form that it finds is a statement proved by induction, for example with `Finset.sum_range_induction`.

**Example P2.2.10.** Take $x_0 = \alpha$, $x_n = x_{n-1} + \beta + \gamma n$. The sequence $x_n = 1$ is a solution for $(\alpha, \beta, \gamma) = (1, 0, 0)$. The sequence $x_n = n$ is a solution when $\alpha = 0$ and $n = (n - 1) + \beta + \gamma n$ for all $n$, that is, for $(0, 1, 0)$. The sequence $x_n = n^2$ needs $\alpha = 0$ and $n^2 = (n-1)^2 + \beta + \gamma n$, that is, $2n - 1 = \beta + \gamma n$, so $(\alpha, \beta, \gamma) = (0, -1, 2)$. These three facts give $A(n) = 1$, $B(n) = n$ and $-B(n) + 2C(n) = n^2$, so $C(n) = (n^2 + n)/2$. Here the repertoire has just enough members, and each new sequence supplies the one equation that is still missing.

**Example P2.2.11.** With a multiplier that is not $1$ the repertoire changes. For $x_0 = \alpha$, $x_n = 2 x_{n-1} + \beta + \gamma n$, the sequences $2^n$, $1$ and $n$ give three equations. The sequence $2^n$ solves the recurrence for $(1, 0, 0)$, so $A(n) = 2^n$. The sequence $1$ needs $1 = 2 + \beta$, so it solves it for $(1, -1, 0)$, and $A(n) - B(n) = 1$. The sequence $n$ needs $n = 2(n-1) + \beta + \gamma n$, so it solves it for $(0, 2, -1)$, and $2B(n) - C(n) = n$. So $B(n) = 2^n - 1$ and $C(n) = 2^{n+1} - n - 2$. For $\alpha = \beta = 0$ and $\gamma = 1$ the solution is $x_n = 2^{n+1} - n - 2$, and the first values $0, 1, 4, 11, 26$ agree with the recurrence.

The reason that combining solutions is legitimate is that the recurrence is linear in the parameters, and that the solution is unique.

**Theorem P2.2.12 (linearity in the parameters).** The solution of $x_0 = \alpha$, $x_n = c_n x_{n-1} + \beta f(n) + \gamma g(n)$ is $x_n = \alpha A(n) + \beta B(n) + \gamma C(n)$, where $A$, $B$ and $C$ are the solutions for $(\alpha, \beta, \gamma)$ equal to $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$. If a sequence $y$ solves the recurrence for some $(\alpha, \beta, \gamma)$, then $y_n = \alpha A(n) + \beta B(n) + \gamma C(n)$ for those values.

Lean: not in Mathlib in this form; Mathlib has the linear structure of the solutions of a homogeneous recurrence as `LinearRecurrence.solSpace`.

*Proof.* Check that the combination solves the recurrence, and then invoke uniqueness. Let $y_n = \alpha A(n) + \beta B(n) + \gamma C(n)$. Then $y_0 = \alpha \cdot 1 + \beta \cdot 0 + \gamma \cdot 0 = \alpha$. For $n \ge 1$,
$$c_n y_{n-1} + \beta f(n) + \gamma g(n) = \alpha\, c_n A(n-1) + \beta \bigl(c_n B(n-1) + f(n)\bigr) + \gamma \bigl(c_n C(n-1) + g(n)\bigr) = \alpha A(n) + \beta B(n) + \gamma C(n),$$
since $A$, $B$ and $C$ satisfy their recurrences. So $y$ is a solution, and by the theorem on one solution it is the solution. The second claim is the first one, applied to the given values of the parameters. $\square$

The first payoff is the closed form for the termial, which the repertoire of Example P2.2.10 has already computed.

**Theorem P2.2.13 (termial).** For $n \ge 0$, $n? = \sum_{k=1}^{n} k = \dfrac{n(n+1)}{2}$.

Lean: Mathlib `Finset.sum_range_id_mul_two` and `Finset.sum_range_id` (proved in Mathlib), in the form $\sum_{i=0}^{n-1} i = n(n-1)/2$.

*Proof.* The termial is the solution of one particular case of the recurrence of Example P2.2.10. It solves $x_0 = 0$, $x_n = x_{n-1} + n$, the recurrence of that example with $(\alpha, \beta, \gamma) = (0, 0, 1)$. By the theorem on linearity in the parameters, $n? = C(n) = n(n+1)/2$. The values of $A$, $B$ and $C$ found there are correct, because each repertoire sequence was checked to be a solution, and the theorem says that every solution has the form $\alpha A + \beta B + \gamma C$. $\square$

The repertoire method needs a choice of sequences to try. For a linear recurrence of the first order there is a systematic method that needs no choice: multiply by a factor that makes the recurrence look like a sum.

**Theorem P2.2.14 (summation factor).** Let $r_1, r_2, \dots$ be nonzero numbers and $d_1, d_2, \dots$ numbers, and let $T$ satisfy $T_n = r_n T_{n-1} + d_n$ for $n \ge 1$. Let $P_n = \prod_{k=1}^{n} r_k$, so $P_0 = 1$. Then
$$T_n = P_n \Bigl(T_0 + \sum_{k=1}^{n} \frac{d_k}{P_k}\Bigr).$$
A recurrence $a_n T_n = b_n T_{n-1} + c_n$ with $a_n, b_n \ne 0$ has this form with $r_n = b_n / a_n$ and $d_n = c_n / a_n$. The number $1/P_n$ is the *summation factor*.

Lean: not in Mathlib in this form; the closed form for a given recurrence is proved by induction, for example with `Finset.prod_range_succ` and `Finset.sum_range_succ`.

*Proof.* Divide by $P_n$ so that the multiplier disappears, and apply the proposition on sums. Each $P_n$ is a product of nonzero numbers, so it is nonzero. Dividing the recurrence by $P_n = P_{n-1} r_n$ gives $\frac{T_n}{P_n} = \frac{T_{n-1}}{P_{n-1}} + \frac{d_n}{P_n}$. So $U_n = T_n / P_n$ satisfies $U_n = U_{n-1} + d_n / P_n$ for $n \ge 1$, and $U_0 = T_0$. The proposition on sums that solve first order recurrences gives $U_n = T_0 + \sum_{k=1}^{n} d_k / P_k$. Multiply by $P_n$. $\square$

### Proof

The theorem on one solution turns every claim "the sequence $y$ is the solution" into a check of initial values and of the rule. The repertoire method guesses solutions of related recurrences and the theorem on linearity combines them; the summation factor changes the unknown so that the rule becomes the rule of a sum. The repertoire method needs a guess of simple sequences but not of the answer, and it succeeds whenever the sequences give as many independent equations as there are unknown functions.

### Examples

**Example P2.2.15 (a factorial recurrence).** Let $T_0 = 1$ and $T_n = n T_{n-1} + n!$ for $n \ge 1$. Here $r_n = n$ and $P_n = n!$, and $d_k / P_k = k!/k! = 1$. The summation factor gives $T_n = n! (1 + n) = (n+1)!$. The first values are $1, 2, 6, 24$, and indeed $T_2 = 2 \cdot 2 + 2 = 6$ and $T_3 = 3 \cdot 6 + 6 = 24$.

**Example P2.2.16 (random descent).** A counter starts at $n$. While its value $m$ is positive, a step replaces $m$ by an integer chosen at random from $0, 1, \dots, m - 1$, each with probability $1/m$. Let $T_n$ be the expected number of steps to reach $0$. Then $T_0 = 0$, and for $n \ge 1$ one step leads to each value $k < n$ with probability $1/n$, so
$$T_n = 1 + \frac1n \sum_{k=0}^{n-1} T_k.$$
This rule looks back at all earlier values, so no first order method applies directly. Subtracting the rule for $n - 1$ from the rule for $n$ makes the sum collapse. Multiply by $n$: $n T_n = n + \sum_{k=0}^{n-1} T_k$. For $n \ge 2$ the same equation for $n - 1$ is $(n-1) T_{n-1} = n - 1 + \sum_{k=0}^{n-2} T_k$. Subtract: $n T_n - (n-1) T_{n-1} = 1 + T_{n-1}$, so $n T_n = n T_{n-1} + 1$ and $T_n = T_{n-1} + 1/n$. The case $n = 1$ gives $T_1 = 1 + T_0 = 1$, which fits the same rule. By the proposition on sums, $T_n = \sum_{k=1}^{n} 1/k$, the harmonic number $H_n$ of Chapter 9. For $n = 3$ the value is $1 + \frac12 + \frac13 = \frac{11}{6}$, and the rule gives $T_2 = 1 + \frac12 (0 + 1) = \frac32$ and $T_3 = 1 + \frac13 (0 + 1 + \frac32) = \frac{11}{6}$, so the two computations agree.

**Example P2.2.17 (a loop).** The program fragment "for $i$ from $1$ to $n$, for $j$ from $1$ to $i$, do one step" does $\sum_{i=1}^{n} i = n?$ steps. Let $L_n$ be this number. The outer loop for $n$ is the loop for $n - 1$ followed by $n$ steps, so $L_0 = 0$ and $L_n = L_{n-1} + n$, and $L_n = n(n+1)/2$ by the theorem on the termial. For $n = 1000$ the fragment does $500500$ steps, about half of the $n^2 = 10^6$ steps of the loop over the full square.

**Example P2.2.18 (a summation factor that is not a power).** Let $T_0 = 1$ and $(n + 1) T_n = 2n\, T_{n-1}$ for $n \ge 1$. Here $r_n = 2n / (n+1)$, $d_n = 0$ and $P_n = 2^n n! / (n+1)! = 2^n / (n+1)$. So $T_n = 2^n / (n+1)$. For $n = 1$ the rule gives $2 T_1 = 2$, so $T_1 = 1 = 2/2$, and for $n = 2$ it gives $3 T_2 = 4$, so $T_2 = 4/3$.

### Exercises

Exercises 1 and 2 apply the repertoire method to recurrences with the shape of Examples P2.2.10 and P2.2.11, and Exercise 10 extends it to a cubic repertoire and uses it to find the sum of squares. Exercises 3, 4 and 8 ask for a summation factor, and Exercise 8 invites a comparison of the two methods on the same recurrence. Exercises 5, 6 and 9 are identities about the factorial and the termial, proved from the recurrences or by pairing factors. Exercise 7 is a descent recurrence like Example P2.2.16 and needs the same trick of subtracting two consecutive instances.

1. [M15] Solve $R_0 = 1$, $R_n = R_{n-1} + 2n + 1$ with the repertoire functions $A$, $B$, $C$ of the first example of the repertoire method.
2. [M20] Use the repertoire method to solve $R_0 = \alpha$, $R_n = 3 R_{n-1} + \beta + \gamma n$ for $n \ge 1$.
3. [M20] Solve $T_0 = 5$, $T_n = 3 T_{n-1} + 2$ with a summation factor.
4. [M22] Solve $T_0 = 0$, $n T_n = (n+1) T_{n-1} + n$ for $n \ge 1$, in terms of the sums $H_m = \sum_{k=1}^{m} 1/k$.
5. [M20] Let $D_0 = 1$ and $D_n = (2n - 1) D_{n-1}$ for $n \ge 1$. Prove that $D_n = \frac{(2n)!}{2^n\, n!}$.
6. [M18] Prove that $8 \cdot n? + 1 = (2n+1)^2$ and that $n? + (n-1)? = n^2$ for $n \ge 1$.
7. [M25] Let $T_0 = 0$ and $T_n = n + \frac1n \sum_{k=0}^{n-1} T_k$ for $n \ge 1$. Find a closed form in terms of $H_n = \sum_{k=1}^{n} 1/k$.
8. [M24] Solve $T_0 = 0$, $T_n = 2 T_{n-1} + n$ with a summation factor, and compare the answer with the second example of the repertoire method.
9. [M25] Prove that $n! \le \bigl(\frac{n+1}{2}\bigr)^n$ for $n \ge 1$, by pairing the factor $k$ with the factor $n + 1 - k$.
10. [M25] Solve $R_0 = \alpha$, $R_n = R_{n-1} + \beta + \gamma n + \delta n^2$ with the repertoire $1$, $n$, $n^2$, $n^3$, and deduce a closed form for $\sum_{k=1}^{n} k^2$.

### Lean

Mathlib has the factorial, with $0! = 1$, $(n+1)! = (n+1)\,n!$ and the product form, but no name for the termial. A closed form for a sum is proved in Lean directly from the recurrence: if $s_0 = 0$ and $s_{n+1} = s_n + f(n)$, then $\sum_{i < n} f(i) = s_n$. That is Proposition P2.2.8, and most closed forms of this chapter follow from it by a short algebraic computation. The harmonic numbers are available as rationals, and the project's notation file defines the generalized harmonic numbers. The repertoire method and the summation factor are methods, so Lean checks only the closed forms that they produce.

### Notes and history

TAOCP Section 1.2.5 defines the factorial as the product of eq. 1.2.5(4), with $0! = 1$ in eq. 1.2.5(5) and the recurrence of eq. 1.2.5(6). The termial and its closed form are eqs. 1.2.5(9) and 1.2.5(10), where the closed form also defines the termial for numbers that are not integers. Section 1.2.3 proves the arithmetic sum by a manipulation of sums, and Section 2.2 of this chapter does the same.

The spine text `GKP94` develops the repertoire method in its Chapter 1 for recurrences with several parameters. The summation factor is the discrete form of the integrating factor of a linear differential equation of the first order. The random descent of the examples is a model of several algorithms: the mean number of records in a random permutation of $n$ elements satisfies the same recurrence, so it is also $H_n$, and harmonic numbers also give the mean depth of a node in a random search tree, as TAOCP Sections 1.2.10 and 6.2.2 show.
