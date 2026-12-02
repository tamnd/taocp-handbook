---
title: Continuant polynomials and Euler's rule
sources: [GKP94, Knu97]
reads_with: [GKP94:6.7]
requires: [P1, P2.6, P2.10]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Continuant polynomials and Euler's rule

### Statement

The Fibonacci numbers obey $F_{n} = F_{n-1} + F_{n-2}$. Give each step its own multiplier and the recurrence becomes the continuant. A recurrence hides which terms the polynomial contains. Euler's rule shows them, as a sum over a code of dots and dashes, and every identity of the chapter follows from it.

**Definition P2.12.1 (the continuant).** The continuant $K(x_1, \dots, x_n)$ is a polynomial in $x_1, \dots, x_n$ with integer coefficients, defined for $n \ge 0$ by
$$K() = 1, \qquad K(x_1) = x_1, \qquad K(x_1, \dots, x_n) = K(x_1, \dots, x_{n-1})\,x_n + K(x_1, \dots, x_{n-2}) \quad (n \ge 2).$$
It is useful to set $K$ of a list of length $-1$ equal to $0$. Then the recurrence also holds for $n = 1$. The list $x_j, \dots, x_k$ with $k = j - 1$ is empty, and with $k = j - 2$ it has length $-1$.

**Example P2.12.2.** $K(x_1, x_2) = x_1x_2 + 1$ and $K(x_1, x_2, x_3) = (x_1x_2 + 1)x_3 + x_1 = x_1x_2x_3 + x_1 + x_3$. For $x_1 = 2$, $x_2 = 3$ and $x_3 = 4$ the value is $K(2, 3, 4) = 24 + 2 + 4 = 30$.

**Example P2.12.3.** $K(x_1, x_2, x_3, x_4) = x_1x_2x_3x_4 + x_1x_2 + x_1x_4 + x_3x_4 + 1$. With all variables equal to $1$ the values are $K(1) = 1$, $K(1, 1) = 2$, $K(1, 1, 1) = 3$, $K(1, 1, 1, 1) = 5$, the Fibonacci numbers $F_2, F_3, F_4, F_5$.

For numbers, the recurrence is a loop that keeps the last two values.

**Method (the value of a continuant by the recurrence).** To find $K(x_1, \dots, x_n)$ for numbers $x_i$, keep two numbers $(u, v)$, start with $(u, v) = (1, 0)$ for $K()$ and $K$ of length $-1$, and for $i = 1, \dots, n$ replace $(u, v)$ by $(ux_i + v, u)$. Then $u = K(x_1, \dots, x_i)$ after step $i$. The method uses $n$ multiplications.

Here is the run for $(3, 1, 4, 1, 5)$.
$$\begin{array}{c|cccccc} i & 0 & 1 & 2 & 3 & 4 & 5 \\ \hline x_i & & 3 & 1 & 4 & 1 & 5 \\ u & 1 & 3 & 4 & 19 & 23 & 134 \\ v & 0 & 1 & 3 & 4 & 19 & 23 \end{array}$$
In step $3$, for example, the new $u$ is $4 \cdot 4 + 3 = 19$. So $K(3, 1, 4, 1, 5) = 134$.

The terms in Example P2.12.3 are what remains of $x_1x_2x_3x_4$ when disjoint neighbouring pairs are struck out. A struck pair is a dash and a single index a dot.

**Definition P2.12.4 (Morse code of a list).** A *Morse code of length $n$* is a way to cut the list $1, 2, \dots, n$ into blocks, where each block is a single index (a dot) or a pair of neighbours $j, j + 1$ (a dash). The *weight* of the code is the product of $x_i$ over the dots. A code with $k$ dashes has $n - 2k$ dots.

**Example P2.12.5.** For $n = 4$ there are five codes. They are four dots with weight $x_1x_2x_3x_4$, a dash on $(1, 2)$ with weight $x_3x_4$, a dash on $(2, 3)$ with weight $x_1x_4$, a dash on $(3, 4)$ with weight $x_1x_2$, and two dashes with weight $1$.

**Example P2.12.6.** For $n = 5$ the code "dot, dash, dash" strikes out $(2, 3)$ and $(4, 5)$ and has weight $x_1$. There are $8$ codes for $n = 5$ and $13$ for $n = 6$.

The five codes of length $4$ give the five terms of $K(x_1, \dots, x_4)$, and the same holds for every length.

**Theorem P2.12.7 (Euler's rule).** For every $n \ge 0$, $K(x_1, \dots, x_n)$ is the sum of the weights of all Morse codes of length $n$.

Lean: not stated.

*Proof.* Sort the codes by their last block: the two classes are the two terms of the recurrence. Induct on $n$. For $n = 0$ there is one code, the empty one, with weight $1$. For $n = 1$ there is one code, a dot, with weight $x_1$. Let $n \ge 2$. If the last block is a dot on $n$, the rest is a code of length $n - 1$, and the weight is $x_n$ times the weight of the rest. By the induction hypothesis these codes give $x_nK(x_1, \dots, x_{n-1})$. If the last block is a dash on $(n - 1, n)$, the rest is a code of length $n - 2$ and the weight is the weight of the rest. These codes give $K(x_1, \dots, x_{n-2})$. The sum is the recurrence of the definition. $\square$

Reversing a code gives a code, so the rule treats the two ends of the list alike. This gives the symmetry of $K$ and a recurrence at the front.

**Corollary P2.12.8 (symmetry and the recurrence from the front).** For every $n \ge 0$,
$$K(x_1, \dots, x_n) = K(x_n, \dots, x_1),$$
$$K(x_1, \dots, x_n) = x_1K(x_2, \dots, x_n) + K(x_3, \dots, x_n) \quad (n \ge 1).$$

Lean: not stated.

*Proof.* Reversing a code of length $n$, which maps the index $i$ to $n + 1 - i$, gives a code of length $n$ again, and it maps dots to dots and dashes to dashes. The weight of the reversed code in the variables $x_n, \dots, x_1$ is the weight of the first code in $x_1, \dots, x_n$. So the two sums are equal. The second identity is the recurrence of the definition applied to the reversed list. $\square$

**Example P2.12.9.** $K(1, 2, 3, 4) = 43$, and $K(4, 3, 2, 1) = 43$. By the recurrence from the front, $K(1, 2, 3, 4) = 1 \cdot K(2, 3, 4) + K(3, 4) = 30 + 13 = 43$.

Counting the codes, with weights ignored, gives Fibonacci numbers, and counting by dashes gives binomial coefficients.

**Corollary P2.12.10 (the number of terms).** The number of Morse codes of length $n$ is $F_{n+1}$. The number of codes with exactly $k$ dashes is $\binom{n-k}{k}$. So
$$K(1, \dots, 1) = F_{n+1}, \qquad K(\underbrace{x, \dots, x}_{n}) = \sum_{k \ge 0}\binom{n-k}{k}x^{n-2k}.$$

Lean: not stated.

*Proof.* Let $c_n$ be the number of codes. The last block is a dot or a dash, so $c_n = c_{n-1} + c_{n-2}$, with $c_0 = 1$ and $c_1 = 1$. This is the recurrence of $F_{n+1}$ with $F_1 = F_2 = 1$. A code with $k$ dashes is a row of $n - k$ blocks, of which $k$ are dashes. The row is fixed by the places of the dashes, and there are $\binom{n-k}{k}$ choices. A code with $k$ dashes has weight $x^{n-2k}$ when all variables equal $x$. $\square$

**Example P2.12.11.** For $n = 6$ the numbers of codes with $0, 1, 2, 3$ dashes are $1, 5, 6, 1$, the binomial coefficients $\binom60, \binom51, \binom42, \binom33$, and the sum is $13 = F_7$. So $K(x, x, x, x, x, x) = x^6 + 5x^4 + 6x^2 + 1$.

A code can also be cut in the middle. Either a dash straddles the cut or none does, and the two cases give the addition law.

**Theorem P2.12.12 (the addition law).** For $m \ge 1$ and $n \ge 1$,
$$K(x_1, \dots, x_{m+n}) = K(x_1, \dots, x_m)\,K(x_{m+1}, \dots, x_{m+n}) + K(x_1, \dots, x_{m-1})\,K(x_{m+2}, \dots, x_{m+n}).$$

Lean: not stated.

*Proof.* Look at the cut between the places $m$ and $m + 1$ in a code of length $m + n$. Either no dash covers both $m$ and $m + 1$, or the dash $(m, m + 1)$ is present. In the first case the code is a code of the places $1, \dots, m$ followed by a code of the places $m + 1, \dots, m + n$, and the weight is the product of the two weights. The sum of these products is $K(x_1, \dots, x_m)K(x_{m+1}, \dots, x_{m+n})$. In the second case the code is a code of the places $1, \dots, m - 1$, the dash, and a code of the places $m + 2, \dots, m + n$. The sum of these weights is $K(x_1, \dots, x_{m-1})K(x_{m+2}, \dots, x_{m+n})$. $\square$

**Example P2.12.13.** Take the list $(3, 1, 4, 1, 5)$ and cut after $m = 2$. Then $K(3, 1)K(4, 1, 5) + K(3)K(1, 5) = 4 \cdot 29 + 3 \cdot 6 = 116 + 18 = 134$, with $K(4, 1, 5) = 20 + 4 + 5 = 29$ and $K(1, 5) = 6$.

**Example P2.12.14.** With all $x_i = 1$ the addition law is the addition law of the Fibonacci numbers, $F_{m+n+1} = F_{m+1}F_{n+1} + F_mF_n$. For $m = 3$ and $n = 4$: $F_8 = 21 = 3 \cdot 5 + 2 \cdot 3 = 15 + 6$.

### Proof

Every proof counts Morse codes. The recurrence splits them by the last block, the addition law by a cut between two places, and the symmetry holds because reversal maps codes to codes. Since the number of codes is a Fibonacci number, a statement on continuants with all variables equal to $1$ is a statement on the Fibonacci numbers of Chapter 10.

### Examples

**Example P2.12.15.** Give each dot the weight $2$, so that the weighted count of the codes of length $3$ is $K(2, 2, 2)$. The codes for $n = 3$ are three dots with weight $8$, a dash on $(1, 2)$ with weight $2$, and a dash on $(2, 3)$ with weight $2$. The sum is $12$, and the recurrence gives $K(2, 2) = 5$, $K(2, 2, 2) = 2 \cdot 5 + 2 = 12$.

**Example P2.12.16.** The polynomial $K(x, x, x, x, x)$ is $x^5 + 4x^3 + 3x$, with the coefficients $\binom50, \binom41, \binom32 = 1, 4, 3$. At $x = 1$ it is $8 = F_6$.

### Exercises

Exercises 1 and 2 are hand computations with the recurrence and with the codes, and Exercise 3 is a first proof from the definition. Exercises 4, 5 and 7 prove properties of $K$ by the recurrence, Exercises 6 and 8 bound and test the parity of its values, and Exercise 9 builds Fibonacci polynomials from $K$.

1. [10] Compute $K(1, 2, 3, 4)$ by the recurrence and as the sum of the weights of the five Morse codes.
2. [15] List the eight Morse codes of length $5$ by the blocks they strike out, and write $K(x_1, x_2, x_3, x_4, x_5)$.
3. [M15] Prove that $K(-x_1, \dots, -x_n) = (-1)^nK(x_1, \dots, x_n)$.
4. [M20] Prove the formula $K(x, \dots, x) = \sum_k\binom{n-k}{k}x^{n-2k}$ for the continuant with $n$ equal variables from the recurrence, without the Morse codes, and deduce $\sum_k\binom{n-k}{k} = F_{n+1}$.
5. [M20] Prove that $\partial K(x_1, \dots, x_n)/\partial x_i = K(x_1, \dots, x_{i-1})\,K(x_{i+1}, \dots, x_n)$ for $1 \le i \le n$.
6. [M20] Let $x_1, \dots, x_n$ be positive integers. Prove that $F_{n+1} \le K(x_1, \dots, x_n) \le (1 + x_1)(1 + x_2)\cdots(1 + x_n)$.
7. [M20] Prove that $K(x_1, \dots, x_n) = x_n\,K(x_1, \dots, x_{n-2}, x_{n-1} + 1/x_n)$ for $n \ge 2$ and $x_n \ne 0$.
8. [M20] Let all $x_i$ be odd integers. Prove that $K(x_1, \dots, x_n)$ is even if and only if $n \equiv 2 \pmod 3$.
9. [M25] Define the Fibonacci polynomials $F_0(x) = 0$ and $F_n(x) = K(x, \dots, x)$ with $n - 1$ variables, so that $F_1(x) = 1$ and $F_2(x) = x$. Prove that $F_{m+n}(x) = F_m(x)F_{n+1}(x) + F_{m-1}(x)F_n(x)$ for $m \ge 2$ and $n \ge 1$, and that $F_m(x)$ divides $F_{km}(x)$ for all $m, k \ge 1$.

### Lean

The continuant polynomials and Euler's rule have no Lean statement in this form. The Fibonacci numbers that occur for $x_i = 1$ are in Mathlib, as Chapter 10 describes.

### Notes and history

The rule is named for Euler, who studied continued fractions in the 1730s. The name continuant is older than TAOCP and comes from the 19th century. The picture of the dots and dashes is a device of exposition and has no relation to Morse's telegraph, except for the shape of the codes.

TAOCP defines $K$ by the recurrence in Section 4.5.3. With all $x_i = 1$ the addition law is the addition law of the Fibonacci numbers, eq. 1.2.8(6), which Chapter 10 proves. The proofs here count codes, where the book argues differently. The solutions of the exercises of 1.2.8 are in X1.
