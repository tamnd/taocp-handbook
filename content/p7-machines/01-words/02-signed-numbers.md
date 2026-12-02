---
title: Signed numbers and overflow
sources: [Knu97]
reads_with: []
requires: [P1, P7.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Signed numbers and overflow

### Statement

A word of $k$ places holds $b^k$ rows, and a program wants some of them to mean negative numbers. Three readings are in use; they differ at the edge of the range, where an addition can fail, so the section also finds when a sum leaves the range.

**Definition P7.1.9 (sign and magnitude).** A word is a sign $s \in \{+, -\}$ and a row of $k$ digits that represents a magnitude $m$ with $0 \le m \le b^k - 1$. Its value is $m$ for $s = +$ and $-m$ for $s = -$. The values $+0$ and $-0$ are two words with the same value $0$.

**Definition P7.1.10 (twos complement).** Let $b = 2$. A row of $n$ bits represents the number $u$ with $0 \le u \le 2^n - 1$. Its twos complement value is $u$ when $u < 2^{n-1}$ and $u - 2^n$ when $u \ge 2^{n-1}$.

**Definition P7.1.11 (ones complement).** With the same row, the ones complement value is $u$ when $u < 2^{n-1}$ and $u - (2^n - 1)$ when $u \ge 2^{n-1}$.

Lean: Mathlib has `Int.toNat`, `Int.natAbs`, and the type `Fin (2 ^ n)` with the arithmetic modulo $2^n$; the bit vector `BitVec n` has `BitVec.toInt`, the twos complement value (proved in Mathlib). The project defines the sign and magnitude word as `TAOCP.MIX.Word` with `TAOCP.MIX.Word.value`.

**Theorem P7.1.12 (ranges).** In sign and magnitude with $k$ digits the values are the integers from $-(b^k - 1)$ to $b^k - 1$. In ones complement with $n$ bits they are the integers from $-(2^{n-1} - 1)$ to $2^{n-1} - 1$, and the value $0$ has two rows. In twos complement with $n$ bits they are the integers from $-2^{n-1}$ to $2^{n-1} - 1$, and each has one row.

*Proof.* The first claim is the definition. For the twos complement, the rows with $u < 2^{n-1}$ give $0, \dots, 2^{n-1} - 1$, and the rows with $u \ge 2^{n-1}$ give $u - 2^n$ from $-2^{n-1}$ to $-1$. These $2^n$ values are distinct, so each has one row. For the ones complement, $u < 2^{n-1}$ gives $0, \dots, 2^{n-1} - 1$ and $u \ge 2^{n-1}$ gives $u - 2^n + 1$ from $-(2^{n-1} - 1)$ to $0$. The row of all zeros and the row of all ones both have value $0$. $\square$

Twos complement has one zero but is asymmetric, since $-2^{n-1}$ has no positive partner. What it buys is that addition of rows is addition modulo $2^n$, with no case on the signs.

**Theorem P7.1.13 (twos complement is arithmetic modulo $2^n$).** Let $x$ and $y$ be integers in the twos complement range, with rows $u_x \equiv x$ and $u_y \equiv y \pmod{2^n}$. The row $(u_x + u_y) \bmod 2^n$ has the twos complement value $x + y$ when $x + y$ is in the range. When $x + y$ is out of the range, the value of this row is $x + y \pm 2^n$, the one that falls in the range.

*Proof.* Only the class of the sum modulo $2^n$ matters, because a value is fixed by its class. The row $u$ of an integer $x$ in the range satisfies $u \equiv x \pmod{2^n}$, since $u = x$ or $u = x + 2^n$. So $(u_x + u_y) \bmod 2^n \equiv x + y \pmod{2^n}$. The value of a row is the unique integer in the range $[-2^{n-1}, 2^{n-1} - 1]$ that is congruent to it modulo $2^n$. If $x + y$ is in the range, it is this integer. The sum $x + y$ is between $-2^n$ and $2^n - 2$, so if it is out of the range, adding or subtracting $2^n$ brings it into the range. $\square$

**Definition P7.1.14 (overflow).** The sum of two words *overflows* when the integer $x + y$ is not a value of the word.

**Theorem P7.1.15 (the sign rule of the overflow).** In twos complement, the sum of $x$ and $y$ overflows if and only if $x$ and $y$ have the same sign and the row of the result has the other sign. The sign here is the top bit of the row.

Operands of opposite signs cannot overflow, since the sum lies between them; for equal signs, wrapping past the edge flips the top bit.

*Proof.* Let $x \ge 0$ and $y < 0$. Then $-2^{n-1} \le x + y \le 2^{n-1} - 2$, so there is no overflow, and the rule says the same because the signs differ. Let $x, y \ge 0$. The sum is between $0$ and $2^n - 2$. It overflows exactly when $x + y \ge 2^{n-1}$. Then the row of the result is $x + y$ with $x + y \ge 2^{n-1}$, so its top bit is $1$, and the signs differ. Without overflow the row is $x + y < 2^{n-1}$ with top bit $0$. The case $x, y < 0$ is the same: the sum is between $-2^n$ and $-2$, it overflows exactly when it is below $-2^{n-1}$, and then the result $x + y + 2^n$ is at least $0$, with the top bit $0$. $\square$

**Theorem P7.1.16 (negation).** In twos complement, the row of $-x$ is the row of $x$ with each bit inverted, plus one, modulo $2^n$.

*Proof.* Inverting each bit of $u$ gives $2^n - 1 - u$. Adding $1$ gives $2^n - u \equiv -u \pmod{2^n}$. The one case where $-x$ is out of the range is $x = -2^{n-1}$, and the rule maps this row to itself. $\square$

**Definition P7.1.17 (a MIX word).** A MIX word has a sign and five bytes $b_1, \dots, b_5$ of radix $b$ (with $b = 64$ or $b = 100$ in the book). Its magnitude is $((((b_1 b + b_2) b + b_3) b + b_4) b + b_5)$ and it is below $b^5$. Its value is the magnitude with the sign. The addition of an integer $v$ to a word with sign $s$ has the *result* of magnitude $|w + v| \bmod b^5$, with the sign of $w + v$, or the sign $s$ when $w + v = 0$, and the *overflow flag* set when $|w + v| \ge b^5$.

Lean: `TAOCP.MIX.Word` (the structure with `sign`, `b1` to `b5`), `TAOCP.MIX.Word.mag`, `TAOCP.MIX.Word.value`, `TAOCP.MIX.Sign.ofInt` and `TAOCP.MIX.Word.addInt`, which returns the pair of the result and the flag.

### Examples

With 8 bits, the row $10110100$ has $u = 180 \ge 128$, so its twos complement value is $180 - 256 = -76$, and in ones complement the same row has the value $180 - 255 = -75$. The two readings differ by one on every row whose top bit is $1$. The row of $-77$ is $256 - 77 = 179 = 10110011$, and the rule gives the same: the inversion of $77 = 01001101$ is $10110010 = 178$, and $178 + 1 = 179$.

The table for 4 bits, whose range is $-8$ to $7$, lists the sum of the values, the row of the result and its value.

| $x$ | $y$ | $x + y$ | value of the result row | overflow |
|---|---|---|---|---|
| 5 | 3 | 8 | $-8$ | yes |
| 5 | 4 | 9 | $-7$ | yes |
| $-6$ | $-3$ | $-9$ | 7 | yes |
| $-6$ | $-2$ | $-8$ | $-8$ | no |
| 7 | 1 | 8 | $-8$ | yes |
| $-8$ | $-1$ | $-9$ | 7 | yes |
| 3 | $-5$ | $-2$ | $-2$ | no |

In each row with overflow the two operands have the same sign and the result has the other sign. The row $-6 + (-2)$ is the edge case: the sum is exactly $-8$, which is in the range, so there is no overflow.

The sum $100 + 50 = 150$ is out of the range $-128$ to $127$. The row of the result is $150 \bmod 256 = 150$, with the value $150 - 256 = -106$, and the overflow rule agrees: both operands are positive and the result is negative.

For MIX overflow take $b = 64$ and the word with sign $+$ and all five bytes $63$, so its value is $64^5 - 1 = 1073741823$. Adding $5$ gives $1073741828 \ge 64^5$. The magnitude of the result is $1073741828 \bmod 1073741824 = 4$, the sign is $+$, and the flag is set, so the result is the word $+\,0\,0\,0\,0\,4$ with overflow. Sign and magnitude has a case of its own: in the same radix, the word $-0$ plus the integer $0$ gives the sum $0$, which has no sign, so the result keeps the old sign $-$ and the flag is clear.

### Exercises

Exercises 1, 2 and 6 are drills. Exercises 3 to 5 test the ranges and the negation rule, exercise 7 gives the carry form of the sign rule, and exercises 8 to 10 turn to MIX.

1. [10] What are the twos complement and the ones complement values of the 8 bit row $11111111$?
2. [10] Write $-100$ as an 8 bit twos complement row.
3. [M15] Show that in twos complement with $n$ bits the negation of $-2^{n-1}$ is itself, and that this is the only such case apart from $0$.
4. [M20] Prove that in ones complement the row of $-x$ is the row of $x$ with each bit inverted.
5. [M20] Show that the ones complement value of $u$ is congruent to $u$ modulo $2^n - 1$, for $0 \le u < 2^n - 1$.
6. [15] List the pairs $(x, y)$ of 3 bit twos complement values with $x + y$ out of range, for $x \ge y \ge 0$.
7. [M22] Prove that in twos complement the overflow of a sum $x + y$ holds if and only if the carry into the top bit differs from the carry out of the top bit.
8. [M25] Let $b = 64$. A MIX word of sign $+$ is added to itself. Find the largest magnitude for which there is no overflow, and the magnitude of the result for the magnitudes $2^{29}$ and $10^9$.
9. [20] How many different words does MIX have with $b = 64$, and how many different values?
10. [M24] Show that sign and magnitude addition needs a comparison of magnitudes when the signs differ, and explain why twos complement does not.

### Lean

The core library defines the twos complement value of a bit vector, and the sum of bit vectors as the sum modulo $2^n$; the project does not state the overflow rule. For MIX it proves that a word has absolute value below $b^5$ and that an integer $r$ with $|r| < b^5$ converts to a word of value $r$. The overflow flag of an addition is computed as the test $b^5 \le |w + v|$.

### Notes and history

Sign and magnitude is the form of the decimal calculator and of MIX. Twos complement became the standard form in the 1960s and 1970s, because it has one zero and its adder needs no comparison. TAOCP Section 4.1 of Volume 2 treats the signed number systems, and the MIX description in 1.3.1 uses sign and magnitude with a sign that stays on a zero result. A hardware designer builds the sign rule of the overflow as a gate on the three sign bits.
