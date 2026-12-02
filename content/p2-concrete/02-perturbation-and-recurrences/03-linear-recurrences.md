---
title: Linear recurrences with constant coefficients
sources: [GKP94, Knu97]
reads_with: [GKP94:1.1, GKP94:1.2, GKP94:1.3]
requires: [P1, P2.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Linear recurrences with constant coefficients

### Statement

Many recurrences in the analysis of algorithms give $x_n$ as a fixed linear combination of the last few values, plus a known term, and the Fibonacci numbers are the leading example. Such a recurrence can be solved by a procedure instead of a guess. Because solutions can be added and scaled, it suffices to find enough simple solutions and to match the initial values, and the simple solutions are the geometric sequences $r^n$ whose ratio $r$ is a root of a polynomial attached to the rule. This section carries out the procedure for recurrences of the first and the second order, and shows how a guessed closed form is proved by induction when the procedure does not apply. The numbers are complex numbers, so that every polynomial has its roots.

**Definition P2.2.31 (linear recurrence with constant coefficients).** Let $d \ge 1$ and let $c_1, \dots, c_d$ be numbers with $c_d \ne 0$. A *linear recurrence of order $d$ with constant coefficients* is a rule
$$x_n = c_1 x_{n-1} + c_2 x_{n-2} + \cdots + c_d x_{n-d} + f(n) \qquad (n \ge d),$$
with $d$ initial values $x_0, \dots, x_{d-1}$ and a given sequence $f$. It is *homogeneous* if $f(n) = 0$ for all $n$. Its *characteristic polynomial* is $\chi(z) = z^d - c_1 z^{d-1} - c_2 z^{d-2} - \cdots - c_d$.

Lean: Mathlib `LinearRecurrence` (a structure with `order` and `coeffs`), `LinearRecurrence.IsSolution` and `LinearRecurrence.charPoly`, for homogeneous recurrences; Mathlib indexes the coefficients in the order $x_n, \dots, x_{n+d-1}$.

**Example P2.2.32.** The *Fibonacci numbers* are defined by $F_0 = 0$, $F_1 = 1$ and $F_n = F_{n-1} + F_{n-2}$ for $n \ge 2$. This is a homogeneous recurrence of order $2$ with $c_1 = c_2 = 1$ and $\chi(z) = z^2 - z - 1$. The first values are $0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89$.

**Example P2.2.33.** A recurrence need not be homogeneous. The number of nodes of a full binary tree with levels $0$ to $n$ satisfies $N_0 = 1$ and $N_n = 2 N_{n-1} + 1$, because the tree is a root and two full trees with levels $0$ to $n - 1$. This is a recurrence of order $1$ with $c_1 = 2$ and $f(n) = 1$, so it is not homogeneous. Its characteristic polynomial is $z - 2$.

Homogeneous rules have the structure that makes the method work. Solutions can be added and scaled, and each is fixed by its initial values, so the set of all solutions is a space of dimension exactly $d$.

**Proposition P2.2.34 (the solutions of a homogeneous recurrence).** The sequences that satisfy a fixed homogeneous linear rule of order $d$ for all $n \ge d$ form a vector space under termwise addition and multiplication by numbers. A solution is fixed by its $d$ initial values, and for every choice of initial values there is exactly one solution. So the space has dimension $d$.

Lean: Mathlib `LinearRecurrence.solSpace`, `LinearRecurrence.eq_mk_of_is_sol_of_eq_init` and `LinearRecurrence.solSpace_rank` (proved in Mathlib).

*Proof.* The rule is linear, so combinations of solutions are solutions, and the map from a solution to its initial values is a bijection onto the $d$-tuples. If $x$ and $y$ satisfy the rule and $\lambda$, $\mu$ are numbers, then $\lambda x_n + \mu y_n = \sum_{i=1}^{d} c_i (\lambda x_{n-i} + \mu y_{n-i})$ by the distributive law, so $\lambda x + \mu y$ satisfies the rule too. Existence and uniqueness for given initial values are the theorem on one solution of Section 2.1. So the map from a solution to its initial values $(x_0, \dots, x_{d-1})$ is linear and bijective onto the space of $d$-tuples, which has dimension $d$. $\square$

It remains to find $d$ independent solutions. The natural candidates are geometric sequences, and the characteristic polynomial says which ratios work.

**Proposition P2.2.35 (geometric solutions).** Let $r \ne 0$. The sequence $x_n = r^n$ satisfies the homogeneous rule $x_n = \sum_{i=1}^{d} c_i x_{n-i}$ for all $n \ge d$ if and only if $\chi(r) = 0$.

Lean: Mathlib `LinearRecurrence.geom_sol_iff_root_charPoly` (proved in Mathlib).

*Proof.* Substitute $r^n$ into the rule and factor out a power of $r$. For $n \ge d$, $r^n - \sum_{i=1}^{d} c_i r^{n-i} = r^{n-d} \chi(r)$. Since $r^{n-d} \ne 0$, this is $0$ exactly when $\chi(r) = 0$. $\square$

**Theorem P2.2.36 (first order).** Let $x_n = c x_{n-1} + b$ for $n \ge 1$, with constants $b$ and $c \ne 0$. If $c \ne 1$, then with $p = b/(1 - c)$,
$$x_n = c^n (x_0 - p) + p.$$
If $c = 1$, then $x_n = x_0 + n b$.

Lean: not in Mathlib in this form; it is the case $d = 1$ of `LinearRecurrence` plus a constant, and a direct proof is an induction with `pow_succ` and `ring`.

*Proof.* Subtract the constant solution to make the recurrence homogeneous. The constant sequence $p$ satisfies the rule, since $c p + b = \frac{cb + b(1 - c)}{1 - c} = p$. So $y_n = x_n - p$ satisfies $y_n = c\, y_{n-1}$, and $y_n = c^n y_0$ by induction. For $c = 1$ the rule is $x_n = x_{n-1} + b$, and the proposition on sums of Section 2.1 gives $x_n = x_0 + nb$. $\square$

**Theorem P2.2.37 (second order, two distinct roots).** Let $x_n = c_1 x_{n-1} + c_2 x_{n-2}$ for $n \ge 2$, with $c_2 \ne 0$, and let $\chi(z) = z^2 - c_1 z - c_2$ have two distinct roots $r \ne s$. Then $x_n = A r^n + B s^n$ for all $n \ge 0$, with
$$A = \frac{x_1 - s x_0}{r - s}, \qquad B = \frac{r x_0 - x_1}{r - s}.$$

Lean: not in Mathlib in this form; it follows from `LinearRecurrence.geom_sol_iff_root_charPoly` and `LinearRecurrence.eq_mk_of_is_sol_of_eq_init`.

*Proof.* The combination $A r^n + B s^n$ is a solution with the right initial values, and uniqueness finishes. The roots are not $0$, since $\chi(0) = -c_2 \ne 0$. By the proposition on geometric solutions, $r^n$ and $s^n$ are solutions, and by the proposition on the solution space, so is $y_n = A r^n + B s^n$. Its initial values are $y_0 = A + B = \frac{(r - s) x_0}{r - s} = x_0$ and $y_1 = A r + B s = \frac{r x_1 - rs x_0 + rs x_0 - s x_1}{r - s} = x_1$. So $y = x$ by uniqueness. $\square$

For the Fibonacci numbers the roots are the golden ratio and its conjugate, and the theorem gives a closed form with a useful consequence: the second term is so small that rounding the first one gives the answer.

**Corollary P2.2.38 (Binet's formula).** Let $\phi = \frac{1 + \sqrt5}{2}$ and $\hat\phi = \frac{1 - \sqrt5}{2} = 1 - \phi$. Then for all $n \ge 0$,
$$F_n = \frac{\phi^n - \hat\phi^n}{\sqrt5},$$
and $F_n$ is the integer nearest to $\phi^n / \sqrt5$.

Lean: Mathlib `Real.coe_fib_eq` (proved in Mathlib) states $F_n = (\phi^n - \psi^n)/\sqrt5$ with `Real.goldenRatio` and `Real.goldenConj`, and `Real.one_sub_goldenConj` relates the two roots; TAOCP/Notation (tamnd/taocp-lean main) has `TAOCP.fibInt` for $F_n$ at all integers $n$.

*Proof.* Apply the previous theorem to $\chi(z) = z^2 - z - 1$, and bound the second term for the rounding claim. The roots of $z^2 - z - 1$ are $\phi$ and $\hat\phi$, and they are distinct, with $\phi - \hat\phi = \sqrt5$ and $\phi + \hat\phi = 1$. With $x_0 = 0$ and $x_1 = 1$ the theorem gives $A = \frac{1}{\sqrt5}$ and $B = -\frac{1}{\sqrt5}$. For the second claim, $|\hat\phi| = \frac{\sqrt5 - 1}{2} < 1$ since $\sqrt5 < 3$. So $\bigl|F_n - \phi^n/\sqrt5\bigr| = |\hat\phi|^n / \sqrt5 \le 1/\sqrt5 < \frac12$. $\square$

With a double root only one geometric solution exists, and a second one has to come from somewhere else. The extra factor $n$ supplies it.

**Theorem P2.2.39 (second order, one double root).** Let $x_n = c_1 x_{n-1} + c_2 x_{n-2}$ for $n \ge 2$, and let $\chi(z) = (z - r)^2$ with $r \ne 0$, that is, $c_1 = 2r$ and $c_2 = -r^2$. Then
$$x_n = (A + B n)\, r^n, \qquad A = x_0, \qquad B = \frac{x_1}{r} - x_0.$$

Lean: not in Mathlib in this form; the check that $n r^n$ is a solution is a computation with `ring` after `pow_succ`.

*Proof.* Show that $n r^n$ is a second solution, and then match the initial values. The sequence $r^n$ is a solution by the proposition on geometric solutions. The sequence $n r^n$ is a solution too: for $n \ge 2$,
$$2r (n-1) r^{n-1} - r^2 (n-2) r^{n-2} = \bigl(2(n - 1) - (n - 2)\bigr) r^n = n r^n.$$
So $y_n = (A + Bn) r^n$ is a solution, with $y_0 = A = x_0$ and $y_1 = (A + B) r = x_1$. By uniqueness $y = x$. $\square$

Recurrences with a forcing term $f(n)$ reduce to the homogeneous case once a single solution of the full rule is known.

**Proposition P2.2.40 (particular and homogeneous parts).** Let $p$ be one solution of the rule $x_n = \sum_{i=1}^{d} c_i x_{n-i} + f(n)$ for $n \ge d$. Then a sequence $x$ satisfies this rule if and only if $x - p$ satisfies the homogeneous rule with $f = 0$.

Lean: not in Mathlib in this form; it is the subtraction of two instances of the rule, a proof by `sub_eq` and `ring`.

*Proof.* The forcing term cancels when two instances of the rule are subtracted. Subtract the rule for $p$ from the rule for $x$: $x_n - p_n = \sum_{i=1}^{d} c_i (x_{n-i} - p_{n-i})$, since $f(n)$ cancels. Conversely, add the rule for $p$ to the homogeneous rule for $x - p$. $\square$

Not every recurrence comes from a linear rule. The last proposition counts the calls of a recursive program for $F_n$, and it shows the method that works when no theorem applies: compute the first values, guess a closed form, and prove it by induction.

**Proposition P2.2.41 (calls of a recursive program).** A program computes $F_n$ by the rule: if $n \le 1$ return $n$, else return the value for $n - 1$ plus the value for $n - 2$. Let $C_n$ be the number of calls, the first call included. Then $C_n = 2 F_{n+1} - 1$.

Lean: not in Mathlib; with `Nat.fib` the statement is an induction with `Nat.fib_add_two`.

*Proof.* The recurrence for $C_n$ is read off the program, the guess comes from a table of the first values, and induction confirms it. A call with $n \le 1$ makes no further call, so $C_0 = C_1 = 1$. A call with $n \ge 2$ makes one call for $n - 1$ and one for $n - 2$, so $C_n = 1 + C_{n-1} + C_{n-2}$. The first values are $1, 1, 3, 5, 9, 15$, and $F_{n+1}$ is $1, 1, 2, 3, 5, 8$, which suggests the guess $C_n = 2 F_{n+1} - 1$. Prove it by strong induction. For $n = 0$ and $n = 1$ both sides are $1$. For $n \ge 2$, the induction hypothesis and the Fibonacci rule give $C_n = 1 + (2F_n - 1) + (2F_{n-1} - 1) = 2(F_n + F_{n-1}) - 1 = 2F_{n+1} - 1$. $\square$

### Proof

Uniqueness fixes a solution of order $d$ by its $d$ initial values, and linearity makes sums and multiples of solutions of a homogeneous rule solutions. So the problem reduces to finding $d$ solutions of simple form: the geometric sequences $r^n$ with $\chi(r) = 0$ when the roots are distinct, and $n r^n$ as the second solution for a double root. A recurrence with a forcing term needs one particular solution, and the rest is homogeneous; a constant term suggests a constant when $1$ is not a root of $\chi$, and $b\,t^n$ suggests $p\,t^n$ when $t$ is not a root. The last proposition shows the method that always applies: compute the first values, guess, and prove by induction.

### Examples

**Example P2.2.42 (two roots of opposite sign).** Let $x_0 = 1$, $x_1 = 8$ and $x_n = x_{n-1} + 6 x_{n-2}$. Then $\chi(z) = z^2 - z - 6 = (z - 3)(z + 2)$, with $r = 3$ and $s = -2$. The theorem gives $A = \frac{8 + 2}{5} = 2$ and $B = \frac{3 - 8}{5} = -1$, so $x_n = 2 \cdot 3^n - (-2)^n$. The first values are $1, 8, 14, 62, 146$, and indeed $14 = 8 + 6$ and $62 = 14 + 48$.

**Example P2.2.43 (a double root).** Let $x_0 = 1$, $x_1 = 6$ and $x_n = 6 x_{n-1} - 9 x_{n-2}$. Then $\chi(z) = (z - 3)^2$. The theorem gives $A = 1$ and $B = 6/3 - 1 = 1$, so $x_n = (n + 1)\, 3^n$. The value $x_2 = 36 - 9 = 27 = 3 \cdot 9$ agrees.

**Example P2.2.44 (strings without two adjacent ones).** Let $W_n$ be the number of strings of $n$ bits with no two adjacent $1$s. Then $W_0 = 1$ (the empty string) and $W_1 = 2$. For $n \ge 2$, a good string ends in $0$, after a good string of length $n - 1$, or ends in $01$, after a good string of length $n - 2$. So $W_n = W_{n-1} + W_{n-2}$. Since $F_2 = 1$ and $F_3 = 2$, uniqueness gives $W_n = F_{n+2}$. For $n = 4$ there are $F_6 = 8$ such strings: $0000$, $0001$, $0010$, $0100$, $1000$, $0101$, $1010$, $1001$. Counting problems often reach the Fibonacci rule this way, by sorting the objects according to how they end.

**Example P2.2.45 (a full binary tree).** The recurrence $N_0 = 1$, $N_n = 2 N_{n-1} + 1$ of the second example of the definition is the first order case with $c = 2$ and $b = 1$. So $p = 1/(1 - 2) = -1$, and $N_n = 2^n (1 + 1) - 1 = 2^{n+1} - 1$. This agrees with the geometric sum of Section 2.2, since the tree has $2^k$ nodes on level $k$.

### Exercises

Exercises 1, 2 and 6 are routine applications of the distinct-root, double-root and particular-solution cases. Exercises 3, 5, 7 and 9 develop the Lucas and Fibonacci numbers from Binet's formula, and Exercise 7 gives a second route to Binet's formula through powers of $\phi$. Exercise 4 asks what the recurrence $A_n = A_{n-1} + A_{n-2} + 1$ counts in the recursive program, and Exercise 8 solves a recurrence whose characteristic roots are complex. Exercise 10 proves a determinant-like identity for every second order recurrence, with Cassini's identity as the Fibonacci case.

1. [M15] Solve $x_0 = 0$, $x_1 = 1$, $x_n = 5 x_{n-1} - 6 x_{n-2}$.
2. [M15] Solve $x_0 = 1$, $x_1 = 4$, $x_n = 4 x_{n-1} - 4 x_{n-2}$.
3. [M18] The *Lucas numbers* are $L_0 = 2$, $L_1 = 1$ and $L_n = L_{n-1} + L_{n-2}$. Prove that $L_n = \phi^n + \hat\phi^n$, and that $L_n = F_{n-1} + F_{n+1}$ for $n \ge 1$.
4. [M20] Let $A_0 = A_1 = 0$ and $A_n = A_{n-1} + A_{n-2} + 1$ for $n \ge 2$. Prove that $A_n = F_{n+1} - 1$, and explain the meaning of $A_n$ for the program of the proposition on calls.
5. [M15] Prove that $\sum_{k=0}^{n} F_k = F_{n+2} - 1$.
6. [M22] Solve $x_0 = x_1 = 0$, $x_n = x_{n-1} + 2 x_{n-2} + 3$ with a particular solution.
7. [M20] Prove that $\phi^n = F_n \phi + F_{n-1}$ for $n \ge 1$, and the same identity with $\hat\phi$ in place of $\phi$. Deduce Binet's formula a second time, and compute $\phi^{10}$ to three decimals with the identity.
8. [M25] Solve $x_0 = 0$, $x_1 = 1$, $x_n = 2 x_{n-1} - 2 x_{n-2}$ with the complex roots of $\chi$, and prove that $x_n = 2^{n/2} \sin(n \pi / 4)$.
9. [M25] Let $y_0 = 3$ and $y_{k+1} = y_k^2 - 2$. Prove that $y_k = L_{2^{k+1}}$, with the Lucas numbers of exercise 3.
10. [M28] Let $x_n = p x_{n-1} + q x_{n-2}$ for $n \ge 2$. Prove that $x_{n+1} x_{n-1} - x_n^2 = (-q)^{n-1} (x_2 x_0 - x_1^2)$ for $n \ge 1$, and deduce Cassini's identity $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$.

### Lean

Mathlib has a general theory of homogeneous linear recurrences: a recurrence is an order with coefficients, a predicate says that a sequence satisfies it, and each choice of initial values has a solution. It proves uniqueness, the space of solutions with dimension equal to the order, and Proposition P2.2.35 as an equivalence with the roots of the characteristic polynomial. The closed forms for two distinct roots and for a double root are not stated in general, so each is a short exercise using these pieces.

The Fibonacci numbers are there with their rule, also at integer indices, and Binet's formula is stated with the golden ratio and its conjugate. The project's notation file adds the Fibonacci numbers at all integers. The nearest-integer form of Binet's formula and the count of calls in Proposition P2.2.41 are not in the Lean library; the second is an induction that follows the proof above.

### Notes and history

TAOCP defines the Fibonacci numbers by eq. 1.2.8(2), names the second root in eq. 1.2.8(13) and states Binet's formula as eq. 1.2.8(14). Section 1.2.8 proves the formula with a generating function, a method of P3; this section proves it with the characteristic polynomial and uniqueness. Chapter 10 treats the Fibonacci numbers in full.

The formula for $F_n$ is named after Jacques Binet, who published it in 1843, but de Moivre and Daniel Bernoulli knew it about a century before. The solution of linear recurrences with constant coefficients by the roots of a polynomial is due to de Moivre and Euler, in the eighteenth century. The method of the last proposition, to guess a formula from small cases and prove it by induction, is the most common way to solve a recurrence in practice.

The results of Chapter 2 and the equations of TAOCP Section 1.2 that they prove:

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.3 eq. 14 | Theorem P2.2.20 |
| 1.2.3 eq. 15 | Theorem P2.2.22 |
| 1.2.5 eqs. 4 to 6 | Definition P2.2.5 |
| 1.2.5 eqs. 9, 10 | Definition P2.2.5 and Theorem P2.2.13 |
| 1.2.6 eq. 12 | Theorem P2.2.24 |
| 1.2.8 eq. 2 | Definition P2.2.31 and its first example |
| 1.2.8 eqs. 13, 14 | Corollary P2.2.38 |
