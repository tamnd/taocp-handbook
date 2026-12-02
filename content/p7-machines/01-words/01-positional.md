---
title: Positional notation
sources: [Knu97]
reads_with: []
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Positional notation

### Statement

A machine word is a row of places, each holding one digit. To say what a word contains, the row needs a meaning as a number, and each number in range should have exactly one row.

**Definition P7.1.1 (radix representation).** Let $b \ge 2$ be an integer, the *radix*. A row of digits $d_{k-1} d_{k-2} \dots d_0$ with $0 \le d_i < b$ for each $i$ represents the number $\sum_{i=0}^{k-1} d_i b^i$. The digit $d_0$ is the *least significant* digit and $d_{k-1}$ is the *most significant* digit. The row has *width* $k$.

Lean: Mathlib `Nat.ofDigits`, which takes the digits with the least significant first (proved in Mathlib).

**Example P7.1.2.** In radix $7$ the row $5\,6\,2\,1$ represents $5 \cdot 343 + 6 \cdot 49 + 2 \cdot 7 + 1 = 2024$. In radix $2$ the row $1\,0\,1\,1$ represents $8 + 0 + 2 + 1 = 11$.

**Example P7.1.3.** In radix $64$ the row $15\,40$ represents $15 \cdot 64 + 40 = 1000$. A digit of this radix is a number from $0$ to $63$, so a digit is written as a number and not as a letter.

How many numbers fit in a word of width $k$, and can two rows mean the same number?

**Theorem P7.1.4 (the range of a word).** A row of width $k$ in radix $b$ represents a number $n$ with $0 \le n \le b^k - 1$. Each integer $n$ in this range has exactly one row of width $k$ that represents it.

Lean: Mathlib `Nat.ofDigits_lt_base_pow_length` for the bound; the project states the bound for a MIX word as `TAOCP.MIX.Word.mag_lt` (`w.mag < b ^ 5`).

The bound is a geometric sum; uniqueness and existence follow by splitting off the last digit with division by $b$, which lowers the width from $k$ to $k-1$.

*Proof.* The bound. Each digit is at most $b - 1$, so the number is at most $(b-1) \sum_{i=0}^{k-1} b^i = b^k - 1$, by the sum of a geometric series. It is at least $0$.

Uniqueness and existence together, by induction on $k$. For $k = 0$ the only row is the empty row, and the only number in the range $0 \le n \le 0$ is $0$. Let $k \ge 1$ and let $0 \le n \le b^k - 1$. Write $n = qb + r$ with $0 \le r < b$ (division with remainder). Then $q \le (b^k - 1)/b < b^{k-1}$, so $q \le b^{k-1} - 1$. Any row for $n$ has the form $d_{k-1} \dots d_1 d_0$ with $n = b \cdot \sum_{i \ge 1} d_i b^{i-1} + d_0$. Since $0 \le d_0 < b$, the uniqueness of the division gives $d_0 = r$ and $\sum_{i \ge 1} d_i b^{i-1} = q$. The row $d_{k-1} \dots d_1$ has width $k - 1$ and represents $q$, and by the induction hypothesis there is exactly one such row. So there is exactly one row for $n$. $\square$

**Corollary P7.1.5 (number of digits).** A positive integer $n$ needs exactly $\lfloor \log_b n \rfloor + 1$ digits, when its most significant digit must not be $0$.

*Proof.* The width $k$ is the least integer with $n \le b^k - 1$, that is, $n < b^k$. The least $k$ with $b^k > n$ is $\lfloor \log_b n \rfloor + 1$. $\square$

The same splitting is a method: the last digit is the remainder, and the rest of the number is the quotient.

**Algorithm P7.1.6 (conversion by division).** Input: $n \ge 0$ and the radix $b$. Output: the digits of $n$.

1. Set $i \leftarrow 0$.
2. While $n > 0$: set $d_i \leftarrow n \bmod b$, then $n \leftarrow \lfloor n / b \rfloor$, then $i \leftarrow i + 1$.
3. The digits $d_{i-1} \dots d_0$ are the row. For $n = 0$ the row is empty, and the number is written with one digit $0$.

The invariant of the loop is that the original number equals $n b^i + \sum_{j < i} d_j b^j$. It holds at the start with $i = 0$. One step replaces $n$ by $q$ with $n = qb + r$, and $n b^i + \dots = q b^{i+1} + r b^i + \dots$, so it holds again. The loop stops because $n$ falls strictly while it is positive. At the end $n = 0$ and the invariant says that the original number equals $\sum d_j b^j$.

From digits back to the number, powers of $b$ can be avoided.

**Algorithm P7.1.7 (Horner evaluation).** The value of a row is computed by $v \leftarrow 0$, then $v \leftarrow v b + d$ for each digit $d$ from the most significant to the least significant. After $m$ digits, $v$ is the number that the first $m$ digits represent. This is the form that a machine uses: it needs $k$ multiplications and $k$ additions, and no powers.

Lean: the project defines the value of a five-byte magnitude in this form as `TAOCP.MIX.horner5`, with `TAOCP.MIX.horner_lt` as the proof that a Horner step keeps the bound.

When one radix is a power of another, conversion needs no arithmetic.

**Proposition P7.1.8 (change of radix by grouping).** Let $c = b^m$. A row in radix $b$ of width $k = mt$ represents the same number as the row of width $t$ in radix $c$ whose digits are the groups of $m$ consecutive digits of the first row.

*Proof.* Put the groups $G_j = \sum_{i=0}^{m-1} d_{jm+i} b^i$ for $0 \le j < t$. Each $G_j$ is between $0$ and $b^m - 1$, so it is a digit of radix $c$. Then $\sum_{l=0}^{k-1} d_l b^l = \sum_{j=0}^{t-1} \sum_{i=0}^{m-1} d_{jm+i} b^{jm+i} = \sum_j G_j c^j$. $\square$

### Examples

For conversion by division take $n = 2024$ and $b = 7$. The steps are $2024 = 289 \cdot 7 + 1$, $289 = 41 \cdot 7 + 2$, $41 = 5 \cdot 7 + 6$, $5 = 0 \cdot 7 + 5$. The remainders are $1, 2, 6, 5$ from the first step to the last, so the row is $5\,6\,2\,1$, with the last remainder most significant. The last column of the table is the invariant.

| step | $n$ before | $q$ | $r$ | $i$ after | $q \cdot 7^{i} + \sum d_j 7^j$ |
|---|---|---|---|---|---|
| 1 | 2024 | 289 | 1 | 1 | $289 \cdot 7 + 1 = 2024$ |
| 2 | 289 | 41 | 2 | 2 | $41 \cdot 49 + 2 \cdot 7 + 1 = 2024$ |
| 3 | 41 | 5 | 6 | 3 | $5 \cdot 343 + 6 \cdot 49 + 2 \cdot 7 + 1 = 2024$ |
| 4 | 5 | 0 | 5 | 4 | $0 + 5 \cdot 343 + 6 \cdot 49 + 2 \cdot 7 + 1 = 2024$ |

Grouping needs a width that is a multiple of $m$, so a row may need padding. The number $215$ in radix $2$ is $1\,1\,0\,1\,0\,1\,1\,1$, width $8$. To use radix $8 = 2^3$, pad the row on the left to width $9$: $0\,1\,1\,0\,1\,0\,1\,1\,1$. The groups of three digits are $011$, $010$, $111$, which are $3$, $2$, $7$. So $215 = 3\,2\,7$ in radix $8$, and $3 \cdot 64 + 2 \cdot 8 + 7 = 215$.

The theorem gives the size of a MIX word. With $b = 64$ and $k = 5$ the magnitudes are $0$ to $64^5 - 1 = 1073741823$. With $b = 100$ they are $0$ to $10^{10} - 1$. An index register has two bytes, so its magnitude is at most $64^2 - 1 = 4095$ with $b = 64$, and $99 \cdot 100 + 99 = 9999$ with $b = 100$. The number $4096$ in radix $64$ is $1\,0\,0$, three digits, so it does not fit in two bytes.

For the number of digits, $1024 = 2^{10}$ has $\lfloor \log_2 1024 \rfloor + 1 = 11$ binary digits, while $1023$ has $10$: the extra digit appears exactly at a power of the radix.

### Exercises

Exercises 1, 2 and 7 are drills. Exercises 3 to 6 test the proofs above, and exercise 9 takes the ideas to fractions.

1. [10] Write $1000$ in radix $2$, radix $8$ and radix $16$.
2. [10] What is the least width in radix $64$ for the number $10^6$? Give its digits.
3. [M15] Show that the sum of the digits of $n$ in radix $b$ is congruent to $n$ modulo $b - 1$.
4. [M20] Prove that a row of width $k$ whose most significant digit is not $0$ represents a number that is at least $b^{k-1}$.
5. [M20] Show that the conversion by division of $n$ takes $\lfloor \log_b n \rfloor + 1$ divisions for $n \ge 1$.
6. [M22] Prove that Horner evaluation gives the value of the row, by an invariant for the loop.
7. [15] Convert the radix $16$ row $3\,\mathrm{A}\,\mathrm{F}$ to radix $4$ by grouping, then to radix $10$.
8. [M25] Let $b = 64$. Find the number of rows of width $5$, and the number of these rows with a nonzero most significant digit.
9. [M23] Prove that the conversion of a fraction $0 \le x < 1$ to radix $b$ by repeated multiplication is exact in radix $b$ after $m$ steps if and only if $x b^m$ is an integer.
10. [20] The row $d_{k-1} \dots d_0$ is stored with $d_0$ first in a list. Write the Horner algorithm for this order of the digits, and say what it costs in additions and multiplications.

### Lean

Mathlib already has the digits of a number, least significant first, and the value of a list of digits; it proves that the value of the digits of $n$ is $n$ and that each digit is below the radix, so the project restates neither. The project adds the MIX word, whose magnitude is computed in Horner form and proved below $b^5$ for a general radix $b$.

### Notes and history

Positional notation came to Europe from India through the Arabic books, and its wide use for calculation dates from the thirteenth century. TAOCP Section 1.3.1 uses a radix that a MIX byte can take, between 64 and 100, and Section 4.1 of Volume 2 treats the positional systems in full. In nearly all real machines the radix of a word is a power of $2$, and then the grouping of the proposition above converts between binary and hexadecimal by eye.
