---
title: The generating function of a sequence
sources: [GKP94, Knu97]
reads_with: [GKP94:7.1, GKP94:7.2]
requires: [P2.6, P3.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The generating function of a sequence

### Statement

A sequence $\langle a_n \rangle$ and the series $\sum a_n z^n$ of Section 1.1 carry exactly the same information, while the operations of the ring have meanings for sequences. A problem about a sequence, such as a recurrence or a sum, then becomes algebra on a single object. The first task is to name the object.

**Definition P3.1.24 (generating function).** The *generating function* (the *ordinary generating function*) of a sequence $\langle a_n \rangle = a_0, a_1, a_2, \dots$ is the series $G(z) = \sum_{n \ge 0} a_n z^n$. A finite sequence $a_0, \dots, a_N$ is a sequence with $a_n = 0$ for $n > N$, and its generating function is a polynomial. When $G(z)$ is written as a closed expression, such as $1/(1 - z)$, the expression stands for the series that the rules of Section 1.1 give.

Lean: `TAOCP.ogf a` for `a : ℕ → R`, with `TAOCP.S1_2_9.eq1` for the coefficient (proved in the Lean project); Mathlib has `PowerSeries.mk`.

**Example P3.1.25.** The generating function of the constant sequence $1, 1, 1, \dots$ is $1/(1-z)$. The generating function of the sequence $1, 0, 1, 0, 1, \dots$ is $1/(1 - z^2)$, since $\sum z^{2k} = 1/(1 - z^2)$ by the geometric series applied to the series $z^2$.

**Example P3.1.26.** The generating function of the Fibonacci numbers $F_0, F_1, F_2, \dots = 0, 1, 1, 2, 3, 5, \dots$ is $z/(1 - z - z^2)$. Section 1.1 showed that $1/(1 - z - z^2)$ has the coefficients $F_{n+1}$, and the factor $z$ shifts them by one place.

These two examples built a series by hand from a known one. To do that systematically, each way of building a new sequence from old ones should correspond to a way of building a series, and the next theorem gives the first entries of this dictionary.

**Theorem P3.1.27 (the first operations).** Let $G(z) = \sum a_n z^n$ and $H(z) = \sum b_n z^n$. Let $\alpha, \beta, c$ be numbers and $m \ge 0$ an integer.

1. (Addition.) $\alpha G(z) + \beta H(z)$ is the generating function of $\langle \alpha a_n + \beta b_n \rangle$.
2. (Shift right.) $z^m G(z)$ is the generating function of $0, \dots, 0, a_0, a_1, \dots$, with $m$ zeros, that is of $\langle a_{n-m} \rangle$ with $a_k = 0$ for $k < 0$.
3. (Shift left.) $\bigl(G(z) - a_0 - a_1 z - \cdots - a_{m-1} z^{m-1}\bigr) / z^m$ is the generating function of $\langle a_{n+m} \rangle$.
4. (Scaling.) $G(cz)$ is the generating function of $\langle c^n a_n \rangle$.
5. (Partial sums.) $G(z)/(1 - z)$ is the generating function of $\langle a_0 + a_1 + \cdots + a_n \rangle$.
6. (Differences.) $(1 - z) G(z)$ is the generating function of $\langle a_n - a_{n-1} \rangle$, with $a_{-1} = 0$.
7. (Convolution.) $G(z) H(z)$ is the generating function of $\langle \sum_{k=0}^{n} a_k b_{n-k} \rangle$.

Lean: `TAOCP.S1_2_9.eq2` (addition), `TAOCP.S1_2_9.eq3` and `TAOCP.S1_2_9.eq4` (the shifts), `TAOCP.S1_2_9.opD` (scaling), `TAOCP.S1_2_9.eq7` (partial sums), `TAOCP.S1_2_9.eq6` (convolution) (proved in the Lean project).

Rule 5 is why generating functions solve problems about sums: the sum $\sum_{k \le n} a_k$ becomes a division by $1 - z$. Rule 6 undoes it, so summation and differencing are inverse operations on series, just as in the finite calculus of P2 Chapter 3. In rule 3 the first $m$ terms must be subtracted before the division, because $G(z)/z$ is not a series when $a_0 \ne 0$: for $G = 1/(1-z)$ the division by $z$ would leave the term $1/z$.

**Example P3.1.28.** Take $a_n = 1$. Rule 5 gives the partial sums $1, 2, 3, \dots$, with the generating function $1/(1-z)^2$, as in the previous section. Now take $a_n = 2^n$, with $G = 1/(1 - 2z)$. Rule 6 gives $2^n - 2^{n-1} = 2^{n-1}$ for $n \ge 1$ and $1$ for $n = 0$, and $(1 - z)/(1 - 2z) = 1 + z + 2z^2 + 4z^3 + \cdots$.

**Example P3.1.29.** Addition and scaling together handle a sum of geometric sequences. The sequence $3 \cdot 2^n - 5 (-1)^n$ has the generating function $3/(1 - 2z) - 5/(1 + z)$. The first terms are $-2, 11, 7, 29, 43, 101$, which agree with the direct values $3 \cdot 1 - 5 = -2$, $6 + 5 = 11$, $12 - 5 = 7$, $24 + 5 = 29$.

The rules need a stock of basic series to act on. A short table supplies it, and with the rules it yields many generating functions without any expansion.

**Theorem P3.1.30 (known series).** The following series are the generating functions of the sequences on the right. Here $r$ is a natural number, and $m \ge 1$.

| Closed form | Coefficient of $z^n$ |
|---|---|
| $1/(1 - cz)$ | $c^n$ |
| $1/(1 - z)^m$ | $\binom{n + m - 1}{m - 1}$ |
| $(1 + z)^r$ | $\binom{r}{n}$ |
| $1/(1 + z)^m$ | $(-1)^n \binom{n + m - 1}{m - 1}$ |
| $z^k / (1 - z)^{k+1}$ | $\binom{n}{k}$ |
| $e^z = \sum_{n \ge 0} z^n / n!$ | $1/n!$ |
| $\ln \dfrac{1}{1 - z} = \sum_{n \ge 1} z^n / n$ | $1/n$ for $n \ge 1$, and $0$ for $n = 0$ |
| $\dfrac{1}{1 - z^k}$ | $1$ if $k \mid n$, and $0$ otherwise |

The functions $e^z$ and $\ln \frac{1}{1-z}$ in the table are defined by the series on the right. Chapter 2 shows that they obey the rules of the exponential and of the logarithm.

Lean: `TAOCP.S1_2_9.eq5`, `TAOCP.S1_2_9.eq16`, `TAOCP.S1_2_9.eq19` (for a natural exponent), `TAOCP.S1_2_9.eq20`, `TAOCP.S1_2_9.eq22` and `TAOCP.S1_2_9.eq17`; Mathlib has `PowerSeries.exp` and the binomial theorem `add_pow` (proved in the Lean project and in Mathlib).

This is the list of known series of TAOCP Section 1.2.9. The row for $z^k / (1-z)^{k+1}$ deserves a remark: its coefficient is the number of $k$-subsets of an $n$-set with $k$ fixed and $n$ varying, so it is the counterpart of the binomial theorem, where $n$ is fixed and $k$ varies. It is also the row that handles polynomials in $n$, as the next example shows.

**Example P3.1.31.** To find the generating function of $a_n = n^2$, write $n^2$ in the binomial basis as $n^2 = 2\binom{n}{2} + \binom{n}{1}$ (for $n = 4$ this is $12 + 4 = 16$). By the known series, $\sum n^2 z^n = 2 z^2/(1-z)^3 + z/(1-z)^2 = z(1 + z)/(1 - z)^3$. The expansion starts $z + 4z^2 + 9z^3 + 16z^4 + \cdots$.

**Example P3.1.32.** The same method applies to cubes: $n^3 = 6\binom{n}{3} + 6\binom{n}{2} + \binom{n}{1}$. The generating function is $6z^3/(1-z)^4 + 6z^2/(1-z)^3 + z/(1-z)^2 = z(1 + 4z + z^2)/(1-z)^4$, with the expansion $z + 8z^2 + 27z^3 + 64z^4 + \cdots$.

### Proof

Every rule of Theorem P3.1.27 is checked on the coefficient of $z^n$. Rules 1 to 4 and 7 come straight from the definitions, and rules 5 and 6 are rule 7 and rule 2 applied to $1/(1-z)$ and $1-z$.

*Proof.* Rules 1 and 4 follow from the definitions: the coefficient of $z^n$ in $G(cz) = \sum a_k c^k z^k$ is $c^n a_n$. For rule 2, $z^m G(z) = \sum a_k z^{k+m}$, and the coefficient of $z^n$ is $a_{n-m}$ for $n \ge m$ and $0$ below. For rule 3, the numerator is $\sum_{k \ge m} a_k z^k$, and division by $z^m$ removes $m$ from each exponent, so the coefficient of $z^n$ is $a_{n+m}$. The division is exact, because the numerator has the factor $z^m$. Rule 7 is the definition of the product.

For rule 5, use rule 7 with $H = 1/(1-z)$, whose coefficients are all $1$: the coefficient of $z^n$ in $G H$ is $\sum_{k=0}^{n} a_k \cdot 1$. For rule 6, $(1 - z) G = G - zG$, and rule 2 gives the coefficient $a_n - a_{n-1}$. $\square$

The table of Theorem P3.1.30 is assembled, row by row, from the theorems of Section 1.1, the binomial theorem of P2 and the rules just proved, so no row needs a new computation.

*Proof.* The first row is the theorem on the geometric series of Section 1.1. The second row is the theorem on negative powers there. The third row is the binomial theorem $(1 + z)^r = \sum_n \binom{r}{n} z^n$, which is proved in P2 Chapter 6 and which has $\binom{r}{n} = 0$ for $n > r$. The fourth row follows from the second by rule 4 with $c = -1$.

For the fifth row, the second row with $m = k+1$ has the coefficient $\binom{n + k}{k}$ for $z^n$. Multiplication by $z^k$ moves it to $z^{n+k}$, so the coefficient of $z^n$ in $z^k/(1-z)^{k+1}$ is $\binom{n}{k}$.

The sixth and seventh rows are definitions. The eighth row is the geometric series for the series $z^k$: $1/(1 - z^k) = \sum_j z^{kj}$, which has the coefficient $1$ at the multiples of $k$. $\square$

### Examples

The examples run the dictionary in both directions, from a sequence to a closed form and back, and then use partial sums and differences.

**Example P3.1.33 (a closed form for a sequence).** Find the generating function of $\langle 3^n n \rangle$. Start from $n = \binom{n}{1}$ with the generating function $z/(1-z)^2$. By rule 4 with $c = 3$, the sequence $3^n n$ has the generating function $3z/(1 - 3z)^2$. To check, expand directly: $3z (1 + 6z + 27z^2 + \cdots) = 3z + 18z^2 + 81z^3 + \cdots$, and $3 \cdot 1 = 3$, $9 \cdot 2 = 18$, $27 \cdot 3 = 81$.

**Example P3.1.34 (a sequence from a closed form).** Find the sequence with the generating function $z^2/(1 - 3z)^2$. By rule 4 the series $1/(1-3z)^2$ has the coefficients $3^n (n + 1)$. Multiplication by $z^2$ shifts by two places, so the coefficient of $z^n$ is $3^{n-2}(n - 1)$ for $n \ge 2$ and $0$ for $n < 2$. The values are $0, 0, 1, 6, 27, 108, 405, 1458$.

**Example P3.1.35 (the partial sums of the squares).** The generating function of $n^2$ is $z(1+z)/(1-z)^3$. By rule 5 the partial sums $\sum_{k \le n} k^2$ have the generating function $z(1 + z)/(1 - z)^4$. The coefficient of $z^n$ is $\binom{n+2}{3} + \binom{n+1}{3}$. Since $\binom{n+2}{3} + \binom{n+1}{3} = \frac{(n+1)n}{6}\bigl((n+2) + (n-1)\bigr) = \frac{n(n+1)(2n+1)}{6}$, the result is the known sum of squares. The values are $0, 1, 5, 14, 30, 55, 91, 140$.

**Example P3.1.36 (the first differences).** Take $a_n = n^2$. Rule 6 gives the generating function $(1-z) z(1+z)/(1-z)^3 = z(1 + z)/(1-z)^2$ for $a_n - a_{n-1}$. The coefficient of $z^n$ in it is $2n - 1$ for $n \ge 1$, the sequence $1, 3, 5, 7, \dots$, and this agrees with $n^2 - (n-1)^2 = 2n - 1$.

### Exercises

Exercises 1, 3 and 7 apply the table and the rules directly. Exercises 2, 4, 5 and 6 ask for a closed form or a sequence in the manner of the examples, and Exercise 6 adds a second differencing. Exercise 8 turns the rule for partial sums into a method for power sums, and Exercise 9 reads a recurrence off a generating function, the reverse of the way the Fibonacci series was found.

1. [M10] Find the generating function of $\langle 3 \cdot 2^n - 5(-1)^n \rangle$, as one fraction, and check three coefficients.
2. [M15] Find the generating function of $\langle n^3 \rangle$ and check it for $n \le 4$.
3. [M15] Find the generating functions of the sequence $1, 2, 0, 1, 2, 0, 1, 2, 0, \dots$ and of the sequence $1, 0, 0, 1, 0, 0, 1, \dots$.
4. [M18] Find a formula for the coefficient of $z^n$ in $z^2/(1-3z)^2$ and compute the values for $n \le 7$.
5. [M20] Find the sequence with the generating function $G(z)/(1-z)^2$ when $a_n = n$. Give a closed form.
6. [M20] The sequence $a_n = n^2$ has the first differences $2n - 1$. Find the generating function of the sequence of the second differences $a_n - 2a_{n-1} + a_{n-2}$.
7. [M22] Find the coefficient of $z^n$ in $1/(1+z)^3$, and compute its values for $n \le 6$.
8. [M24] Use the generating function of $n^2$ and the rule for partial sums to derive the value of $\sum_{k=0}^{n} k^2$, and do the same for $\sum_{k=0}^{n} k^3$.
9. [M20] Let $F(z) = z/(1 - z - z^2)$. Show that $F(z) = z + zF(z) + z^2 F(z)$, and read off the recurrence for the coefficients.

### Lean

The project proves the rules for the sum, the shifts, scaling, partial sums and convolution, and the known series of the table, in a field of characteristic $0$ where a series needs division by $n!$ or by $n$; it also proves the series of $\ln(1+z)$. The row for $z^k/(1-z)^{k+1}$ has no statement of its own, since it follows from the series of $1/(1-z)^{k+1}$.

### Notes and history

TAOCP states the operations A to D in eqs. 1.2.9(2) to 1.2.9(7) and eq. 1.2.9(11), and the known series in eqs. 1.2.9(16) to 1.2.9(24). The handbook merges the partial sums and the differences into one theorem, because they are the two sides of one correspondence. De Moivre used series in this way in the first half of the eighteenth century, Laplace gave them the name "generating function", and Euler used them for the partitions in the 1740s. Chapter 3 returns to the closed form of the Fibonacci numbers, and Chapter 7 to the partitions.
