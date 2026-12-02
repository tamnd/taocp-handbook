---
title: Solutions to Chapter 10
sources: [GKP94, Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 10: Fibonacci numbers

### Section 10.1: Identities

**Exercise 10.1-1.** The recurrence gives $F_{21} = 10946$, $F_{22} = 17711$, $F_{23} = 28657$, $F_{24} = 46368$ and $F_{25} = 75025$. The addition law $F_{m+n} = F_mF_{n+1} + F_{m-1}F_n$ with $m = 12$ and $n = 13$ gives $F_{25} = F_{12}F_{14} + F_{11}F_{13} = 144 \cdot 377 + 89 \cdot 233 = 54288 + 20737 = 75025$.

**Exercise 10.1-2.** Induct on $n$. For $n = 1$: $F_1 = 1 = F_2$ and $F_2 = 1 = F_3 - 1$. If $F_1 + F_3 + \cdots + F_{2n-1} = F_{2n}$, then adding $F_{2n+1}$ gives $F_{2n} + F_{2n+1} = F_{2n+2}$. If $F_2 + \cdots + F_{2n} = F_{2n+1} - 1$, then adding $F_{2n+2}$ gives $F_{2n+1} + F_{2n+2} - 1 = F_{2n+3} - 1$.

**Exercise 10.1-3.** Run the recurrence backwards. The rule $F_{n-1} = F_{n+1} - F_n$ gives $F_{-1} = 1$, $F_{-2} = -1$, $F_{-3} = 2$, $F_{-4} = -3$. The claim $F_{-n} = (-1)^{n+1}F_n$ holds for $n = 0$ and $n = 1$. If it holds for $n - 1$ and $n$, then $F_{-(n+1)} = F_{-(n-1)} - F_{-n} = (-1)^nF_{n-1} - (-1)^{n+1}F_n = (-1)^n(F_{n-1} + F_n) = (-1)^{n+2}F_{n+1}$.

**Exercise 10.1-4.** Factor the difference. $F_{n+1}^2 - F_{n-1}^2 = (F_{n+1} - F_{n-1})(F_{n+1} + F_{n-1}) = F_n(F_{n+1} + F_{n-1})$. The addition law with $m = n$ gives the same number $F_{2n} = F_nF_{n+1} + F_{n-1}F_n$. For $n = 4$: $F_5^2 - F_3^2 = 25 - 4 = 21 = F_8$.

**Exercise 10.1-5.** The addition law writes $F_{3n}$ through three consecutive Fibonacci numbers, and then the single relation between them finishes the proof. Write $a = F_{n+1}$, $b = F_n$, $c = F_{n-1}$, so that $a = b + c$. The addition law gives $F_{2n} = b(a + c)$ and $F_{2n-1} = b^2 + c^2$. Then $F_{3n} = F_{2n}F_{n+1} + F_{2n-1}F_n = ba(a + c) + b^3 + bc^2$. The claim is $F_{3n} = a^3 + b^3 - c^3$. The difference is $(a^3 - c^3) - ba(a + c) - bc^2 = a^2(a - b) - c^3 - abc - bc^2 = a^2c - c^3 - abc - bc^2 = c(a^2 - c^2 - ab - bc) = c(a(a - b) - c(c + b)) = c(ac - ca) = 0$. For $n = 3$: $F_9 = 34 = 3^3 + 2^3 - 1^3 = 27 + 8 - 1 = 34$.

**Exercise 10.1-6.** Expand $Q^{2n}$ by the binomial theorem. From $Q^2 = Q + I$ it follows that $Q^{2n} = (Q + I)^n = \sum_k\binom nkQ^k$, since $Q$ and $I$ commute. By the matrix form, $Q^k = \begin{pmatrix}F_{k+1} & F_k\\ F_k & F_{k-1}\end{pmatrix}$. The top right entries give $F_{2n} = \sum_k\binom nkF_k$. For $n = 4$: $0 + 4 + 6 + 8 + 3 = 21 = F_8$.

**Exercise 10.1-7.** Apply the addition law, then Cassini's identity. If $m = n$ both sides are $0$. Let $m > n$. The addition law gives $F_m = F_{m-n}F_{n+1} + F_{m-n-1}F_n$ and $F_{m+1} = F_{m-n}F_{n+2} + F_{m-n-1}F_{n+1}$. So $F_mF_{n+1} - F_{m+1}F_n = F_{m-n}(F_{n+1}^2 - F_{n+2}F_n) + F_{m-n-1}(F_nF_{n+1} - F_{n+1}F_n)$. The last bracket is $0$, and the first is $(-1)^n$ by Cassini's identity $F_{n+2}F_n - F_{n+1}^2 = (-1)^{n+1}$. For $m = 8$ and $n = 4$: $F_8F_5 - F_9F_4 = 105 - 102 = 3 = F_4$.

**Exercise 10.1-8.** Count the compositions of $n$ into $1$s and $2$s by their number of $2$s. A composition with $k$ parts equal to $2$ has $n - 2k$ parts equal to $1$, so $n - k$ parts in all. Choosing which $k$ of these $n - k$ places hold the $2$s fixes the composition, so there are $\binom{n-k}{k}$ of them. Let $c_n$ be the number of all compositions of $n$. The last part is $1$ or $2$, and removing it leaves a composition of $n - 1$ or of $n - 2$, so $c_n = c_{n-1} + c_{n-2}$ for $n \ge 3$, with $c_1 = 1 = F_2$ and $c_2 = 2 = F_3$; hence $c_n = F_{n+1}$. Adding the counts over $k$ counts every composition once, so $\sum_k\binom{n-k}{k} = F_{n+1}$, the theorem on the shallow diagonals. For $n = 5$: $1 + 4 + 3 = 8 = F_6$.

**Exercise 10.1-9.** Follow the bits of $10 = 1010_2$, doubling $k$ with $c = F_k(2F_{k+1} - F_k)$ and $d = F_k^2 + F_{k+1}^2$. The start is $(0, 1)$. Bit $1$: $c = 0$, $d = 1$, the pair is $(d, c + d) = (1, 1)$ and $k = 1$. Bit $0$: $c = 1 \cdot (2 - 1) = 1$, $d = 2$, the pair is $(1, 2)$ and $k = 2$. Bit $1$: $c = 1 \cdot (4 - 1) = 3$, $d = 1 + 4 = 5$, the pair is $(5, 8)$ and $k = 5$. Bit $0$: $c = 5 \cdot (16 - 5) = 55$, $d = 25 + 64 = 89$, the pair is $(55, 89)$ and $k = 10$. So $F_{10} = 55$ and $F_{11} = 89$.

**Exercise 10.1-10.** Induct on $n$. For $n = 1$: $1 = 1 \cdot F_3 - F_4 + 2 = 2 - 3 + 2$. Assume the claim for $n$ and add $(n+1)F_{n+1}$. It remains to show $nF_{n+2} - F_{n+3} + 2 + (n+1)F_{n+1} = (n+1)F_{n+3} - F_{n+4} + 2$. The right side minus the left side is $(n+1)F_{n+3} - F_{n+4} - nF_{n+2} + F_{n+3} - (n+1)F_{n+1}$. With $F_{n+4} = F_{n+3} + F_{n+2}$ this is $(n+1)F_{n+3} - (n+1)F_{n+2} - (n+1)F_{n+1} = (n+1)(F_{n+3} - F_{n+2} - F_{n+1}) = 0$. For $n = 4$: $1 + 2 + 6 + 12 = 21$, and $4 \cdot 8 - 13 + 2 = 21$.

### Section 10.2: Divisibility and periodicity

**Exercise 10.2-1.** Use the gcd law. $\gcd(F_{24}, F_{36}) = F_{\gcd(24, 36)} = F_{12} = 144$. Indeed $46368 = 144 \cdot 322$, $14930352 = 144 \cdot 103683$ and $\gcd(322, 103683) = 1$.

**Exercise 10.2-2.** Find where the pair $(F_n, F_{n+1})$ repeats. Modulo $2$ the sequence is $0, 1, 1, 0, 1, 1, \dots$, since the pair returns to $(0, 1)$ after $3$ steps and then repeats. So $F_n$ is even if and only if $3 \mid n$. Modulo $4$ the sequence is $0, 1, 1, 2, 3, 1, 0, 1, \dots$, the pair $(0, 1)$ comes back at $n = 6$, and $0$ occurs only at $n \equiv 0 \pmod 6$. So $4 \mid F_n$ if and only if $6 \mid n$.

**Exercise 10.2-3.** Divide $n$ by $m$ and show that the remainder is $0$. Let $m \ge 3$ and $F_m \mid F_n$. If $n = 0$, then $m \mid n$; so let $n \ge 1$. Then $F_n \ge 1$, so $F_n \ge F_m$, and $n \ge m$ because the sequence increases strictly from $F_2$ on. Write $n = qm + r$ with $q \ge 1$ and $0 \le r < m$. The addition law gives $F_n = F_{qm}F_{r+1} + F_{qm-1}F_r$. Since $F_m \mid F_{qm}$ by Lemma P2.10.19, also $F_m \mid F_{qm-1}F_r$. The numbers $F_{qm}$ and $F_{qm-1}$ are coprime, and $F_m$ divides $F_{qm}$, so $\gcd(F_m, F_{qm-1}) = 1$. So $F_m \mid F_r$. But for $0 \le r < m$ and $m \ge 3$, $0 \le F_r \le F_{m-1} < F_m$. So $F_r = 0$ and $r = 0$, that is $m \mid n$. The condition $m \ge 3$ is needed, as $F_2 = F_1 = 1$.

**Exercise 10.2-4.** Use that consecutive Fibonacci numbers are coprime. Since $F_{n-1} + F_{n+1} = 2F_{n+1} - F_n$, it follows that $\gcd(F_n, F_{n-1} + F_{n+1}) = \gcd(F_n, 2F_{n+1})$. The numbers $F_n$ and $F_{n+1}$ are coprime, so this is $\gcd(F_n, 2)$. It is $2$ if $F_n$ is even, that is if $3 \mid n$, and $1$ otherwise. For $n = 6$: $\gcd(8, 5 + 13) = \gcd(8, 18) = 2$.

**Exercise 10.2-5.** Each division has quotient $1$ until the end. For $k \ge 3$, $F_{k+1} = 1 \cdot F_k + F_{k-1}$ with $0 < F_{k-1} < F_k$, so one division turns $(F_{k+1}, F_k)$ into $(F_k, F_{k-1})$. At $k = 2$ the pair is $(F_3, F_2) = (2, 1)$ and the division $2 = 2 \cdot 1 + 0$ ends the algorithm. The pairs for $k = n, \dots, 2$ number $n - 1$, so there are $n - 1$ divisions. For $n = 5$, $(8, 5)$: $8 = 5 + 3$, $5 = 3 + 2$, $3 = 2 + 1$, $2 = 2 \cdot 1$, which is $4$ divisions.

**Exercise 10.2-6.** List the sequence until $(0, 1)$ returns. Modulo $2$: $0, 1, 1$, period $3$, and $\alpha(2) = 3$. Modulo $3$: $0, 1, 1, 2, 0, 2, 2, 1$, then $0, 1$ again, period $8$, and $\alpha(3) = 4$ with $4 \mid 8$. Modulo $4$: $0, 1, 1, 2, 3, 1$, period $6$, and $\alpha(4) = 6$. Modulo $10$: the period is $60$, and $\alpha(10) = 15$ since $F_{15} = 610$ is the first multiple of $10$, with $60 = 4 \cdot 15$.

**Exercise 10.2-7.** Find the first multiple of $5$. The numbers $1, 1, 2, 3$ are not divisible by $5$ and $F_5 = 5$, so $\alpha(5) = 5$. By Theorem P2.10.25, $5 \mid F_n$ if and only if $5 \mid n$.

**Exercise 10.2-8.** Use the gcd law. $\gcd(F_n, F_{n+2}) = F_{\gcd(n, n+2)} = F_{\gcd(n, 2)}$, which is $F_1 = 1$ for odd $n$ and $F_2 = 1$ for even $n$. So it is $1$ for all $n \ge 1$.

**Exercise 10.2-9.** Expand with Binet's formula of Section 10.3 and $\phi\hat\phi = -1$.
$$5\bigl(F_n^2 - F_{n-r}F_{n+r}\bigr) = (\phi^n - \hat\phi^n)^2 - (\phi^{n-r} - \hat\phi^{n-r})(\phi^{n+r} - \hat\phi^{n+r}).$$
The terms $\phi^{2n}$ and $\hat\phi^{2n}$ cancel, and what is left is $-2(\phi\hat\phi)^n + (\phi\hat\phi)^{n-r}(\phi^{2r} + \hat\phi^{2r})$. This is $(\phi\hat\phi)^{n-r}\bigl(\phi^{2r} + \hat\phi^{2r} - 2(\phi\hat\phi)^r\bigr) = (-1)^{n-r}(\phi^r - \hat\phi^r)^2 = 5(-1)^{n-r}F_r^2$. For $n = 8$ and $r = 3$: $F_8^2 - F_5F_{11} = 441 - 445 = -4 = (-1)^5F_3^2$.

### Section 10.3: The golden ratio and Zeckendorf's theorem

**Exercise 10.3-1.** $F_n$ is the nearest integer to $\phi^n/\sqrt5$. Here $\phi^{10} = 122.9919$ and $\sqrt5 = 2.2361$, so $\phi^{10}/\sqrt5 = 55.0036$. The nearest integer is $55 = F_{10}$. The error is $\hat\phi^{10}/\sqrt5 = 0.0036$.

**Exercise 10.3-2.** The proof for $\phi$ uses only $\phi^2 = \phi + 1$, which $\hat\phi$ also satisfies. For $n = 1$: $\hat\phi = 1 \cdot \hat\phi + 0$. If $\hat\phi^n = F_n\hat\phi + F_{n-1}$, then $\hat\phi^{n+1} = F_n(\hat\phi + 1) + F_{n-1}\hat\phi = F_{n+1}\hat\phi + F_n$.

**Exercise 10.3-3.** Add the lemma for $\phi^n$ and $\hat\phi^n$. By the lemma, $\phi^n + \hat\phi^n = F_n(\phi + \hat\phi) + 2F_{n-1} = F_n + 2F_{n-1} = F_{n+1} + F_{n-1}$, and this is $L_n$. Next, $L_n^2 - 5F_n^2 = (\phi^n + \hat\phi^n)^2 - (\phi^n - \hat\phi^n)^2 = 4(\phi\hat\phi)^n = 4(-1)^n$. Finally $L_{12} = F_{11} + F_{13} = 89 + 233 = 322$, and $322^2 - 5 \cdot 144^2 = 103684 - 103680 = 4$.

**Exercise 10.3-4.** Factor Binet's formula. $F_{2n} = \frac{\phi^{2n} - \hat\phi^{2n}}{\sqrt5} = \frac{(\phi^n - \hat\phi^n)(\phi^n + \hat\phi^n)}{\sqrt5} = F_nL_n$. Next, $\sqrt5\,F_{n+1}L_n = (\phi^{n+1} - \hat\phi^{n+1})(\phi^n + \hat\phi^n) = \phi^{2n+1} - \hat\phi^{2n+1} + (\phi\hat\phi)^n(\phi - \hat\phi) = \sqrt5\,F_{2n+1} + (-1)^n\sqrt5$. So $F_{2n+1} = F_{n+1}L_n - (-1)^n$. For $n = 3$: $F_4L_3 + 1 = 3 \cdot 4 + 1 = 13 = F_7$.

**Exercise 10.3-5.** Subtract the largest Fibonacci number not above the target, and repeat. The Fibonacci numbers up to $200$ are $1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144$. Then $50 = 34 + 16$, $16 = 13 + 3$, so $50 = 34 + 13 + 3$. Next, $64 = 55 + 9$, $9 = 8 + 1$, so $64 = 55 + 8 + 1$. Finally $200 = 144 + 56$, $56 = 55 + 1$, so $200 = 144 + 55 + 1$. In each case the indices differ by at least $2$.

**Exercise 10.3-6.** The theorem on ratios gives the error exactly. $\frac{F_{n+1}}{F_n} - \phi = \frac{\hat\phi^n}{F_n}$. Since $F_n \to \infty$ and $|\hat\phi| < 1$, this tends to $0$. The bound $\frac{|\hat\phi|^n}{F_n} < \frac{1}{F_nF_{n+1}}$ is the same as $|\hat\phi|^nF_{n+1} < 1$, so it suffices to show this for $n \ge 1$. By Binet, $F_{n+1} \le \frac{\phi^{n+1} + |\hat\phi|^{n+1}}{\sqrt5}$, and $|\hat\phi|^n\phi^{n+1} = \phi$, because $|\hat\phi| = \phi^{-1}$. So $|\hat\phi|^nF_{n+1} \le \frac{\phi + |\hat\phi|^{2n+1}}{\sqrt5} \le \frac{1.62 + 0.24}{2.23} < 1$, using $|\hat\phi|^{2n+1} \le |\hat\phi|^3 < 0.24$. For $n = 5$: $\left|\frac85 - \phi\right| = 0.018 < \frac1{40}$.

**Exercise 10.3-7.** Take logarithms in Binet's formula. $\log_{10}F_{2000} = 2000\log_{10}\phi - \log_{10}\sqrt5 + \epsilon$ with $|\epsilon| < 10^{-400}$. With $\log_{10}\phi = 0.20898764$ and $\log_{10}\sqrt5 = 0.34948500$ this is $417.6258$. So $F_{2000}$ has $418$ digits, and its leading digits are given by $10^{0.6258} = 4.22$. The leading digit is $4$, and the exact number starts $42246963$.

**Exercise 10.3-8.** Count by a recurrence, then use Zeckendorf's theorem. Let $a_n$ be the number of the strings. A string of length $n \ge 2$ ends with $0$, and the rest is any good string of length $n - 1$, or it ends with $01$, and the rest is any good string of length $n - 2$. So $a_n = a_{n-1} + a_{n-2}$, with $a_0 = 1$ and $a_1 = 2$, and $a_n = F_{n+2}$. For the integers: if $0 \le m < F_{n+2}$, the Zeckendorf representation of $m$ uses only $F_{n+1}, \dots, F_2$, because $F_{n+2} > m$. As a string of $n$ digits at these places it has no two adjacent $1$s, and by uniqueness different $m$ give different strings. Both sets have $F_{n+2}$ elements, so this is a bijection with the good strings. For $n = 3$ the strings $000, 001, 010, 100, 101$ are the representations of $0, 1, 2, 3, 4$.

**Exercise 10.3-9.** Use the recurrence to get an equation for the sum $S$. Since $F_k < \phi^k$ and $\phi/2 < 1$, the series converges. Let $x = \frac12$. Then $S = x + x^2 + \sum_{k \ge 3}(F_{k-1} + F_{k-2})x^k = x + x^2 + x(S - x) + x^2S$. So $S(1 - x - x^2) = x$, and $S = \frac{x}{1 - x - x^2} = \frac{1/2}{1/4} = 2$.
