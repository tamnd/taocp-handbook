---
title: Solutions to Chapter 1
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 1: Machine words and number representations

### Section 1.1: Positional notation

**Exercise 1.1-1.** The remainders are $0,0,0,1,0,1,1,1,1,1$, so $1000 = 1111101000_2$. By threes from the right, $001\,111\,101\,000 = 1750_8$; by fours, $0011\,1110\,1000 = 3\mathrm{E}8_{16}$. Check: $3 \cdot 256 + 14 \cdot 16 + 8 = 1000$.

**Exercise 1.1-2.** Since $64^3 = 262144 < 10^6 < 16777216 = 64^4$, the width is $4$, and division gives the digits: $10^6 = 15625 \cdot 64 + 0$, $15625 = 244 \cdot 64 + 9$, $244 = 3 \cdot 64 + 52$, $3 = 0 \cdot 64 + 3$. The digits are $3, 52, 9, 0$. Check: $3 \cdot 262144 + 52 \cdot 4096 + 9 \cdot 64 = 786432 + 212992 + 576 = 1000000$.

**Exercise 1.1-3.** Modulo $b-1$ the radix is $1$, so every place weighs the same. Since $b \equiv 1 \pmod{b-1}$, each $b^i \equiv 1$, and $\sum d_i b^i \equiv \sum d_i \pmod{b - 1}$. For $b = 10$ this is the rule of casting out nines.

**Exercise 1.1-4.** Only the top digit is needed, because the other terms are not negative. The number is $\sum_{i \le k-1} d_i b^i \ge d_{k-1} b^{k-1} \ge b^{k-1}$, since $d_{k-1} \ge 1$.

**Exercise 1.1-5.** The question is how long the quotients stay positive. After $j$ divisions the number is $\lfloor n / b^j \rfloor$, which is positive exactly when $b^j \le n$, that is $j \le \lfloor \log_b n \rfloor$. So the divisions happen for $j = 0, \dots, \lfloor \log_b n \rfloor$, which is $\lfloor \log_b n \rfloor + 1$ of them.

**Exercise 1.1-6.** The invariant says what $v$ is after $m$ digits $d_{k-1}, \dots, d_{k-m}$ have been read: $v = \sum_{i=1}^{m} d_{k-i} b^{m-i}$. For $m = 0$ it holds, as $v = 0$ is the empty sum. One step replaces $v$ by $vb + d_{k-m-1}$, which is $\sum_{i=1}^{m} d_{k-i} b^{m+1-i} + d_{k-m-1} b^0$, the sum for $m + 1$. At the end $m = k$, and $v$ is the value of the row.

**Exercise 1.1-7.** Since $16 = 4^2$, each hexadecimal digit is a pair of radix $4$ digits. In binary $3 = 0011$, $\mathrm{A} = 1010$, $\mathrm{F} = 1111$, and the bits $0011\,1010\,1111$ in pairs are $00, 11, 10, 10, 11, 11$, the radix $4$ digits $0, 3, 2, 2, 3, 3$. So the row is $32233_4$. In decimal, $3 \cdot 256 + 10 \cdot 16 + 15 = 943$, and $3 \cdot 256 + 2 \cdot 64 + 2 \cdot 16 + 3 \cdot 4 + 3 = 943$.

**Exercise 1.1-8.** All rows of width $5$ number $64^5 = 1073741824$. The rows with most significant digit $0$ are followed by a row of width $4$, so there are $64^4$ of them, and the rows with a nonzero first digit number $64^5 - 64^4 = 63 \cdot 64^4 = 1056964608$.

**Exercise 1.1-9.** Exactness means that the remainder of the process vanishes. Put $x_0 = x$, $d_j = \lfloor b x_{j-1} \rfloor$ and $x_j = b x_{j-1} - d_j$, so $0 \le x_j < 1$. By induction $x = \sum_{i=1}^{j} d_i b^{-i} + x_j b^{-j}$: the step from $j-1$ to $j$ replaces $x_{j-1} b^{-(j-1)}$ by $d_j b^{-j} + x_j b^{-j}$. So the expansion is exact after $m$ steps when $x_m = 0$, and then $x b^m = \sum d_i b^{m-i}$ is an integer.

Conversely let $x b^m$ be an integer. Then $x_j b^{m-j}$ is an integer for each $j \le m$: for $j = 0$ it is $x b^m$, and $x_j b^{m-j} = x_{j-1} b^{m-j+1} - d_j b^{m-j}$ passes from $j-1$ to $j$. So $x_m$ is an integer in $[0, 1)$, hence $0$.

**Exercise 1.1-10.** With $d_0$ first, the value of a list is $d_0$ plus $b$ times the value of the rest, so the algorithm is a recursion. Write $v(L)$ for the list $L$ whose first element is $d_0$. Then $v([d]) = d$ and $v(d :: L) = d + b \cdot v(L)$. It must walk to the end of the list before the first addition, a recursion of depth $k$. For $k$ digits it uses $k - 1$ multiplications and $k - 1$ additions, the same as Horner evaluation on the reversed row.

### Section 1.2: Signed numbers and overflow

**Exercise 1.2-1.** Here $u = 255$. In twos complement the value is $255 - 256 = -1$; in ones complement it is $255 - 255 = 0$, the second zero.

**Exercise 1.2-2.** Negation is subtraction from $2^8$, so the row is $256 - 100 = 156 = 10011100$. Check: inverting $100 = 01100100$ gives $10011011 = 155$, and $155 + 1 = 156$.

**Exercise 1.2-3.** The row of $-x$ is $-u \bmod 2^n$, so $-x = x$ is a congruence. If $2u \equiv 0 \pmod{2^n}$ then $u \equiv 0 \pmod{2^{n-1}}$, and in the range $0 \le u < 2^n$ this gives $u = 0$ or $u = 2^{n-1}$. The value of the second row is $-2^{n-1}$, so the only fixed values are $0$ and $-2^{n-1}$. The integer $2^{n-1}$ is not in the range, which is why the negation of $-2^{n-1}$ overflows.

**Exercise 1.2-4.** Inverting sends $u$ to $u' = 2^n - 1 - u$, and the value of $u'$ must be compared with $-x$ in each case of the definition. If $u < 2^{n-1}$ then $x = u$ and $u' \ge 2^{n-1}$, since $u \le 2^{n-1} - 1$, so the value of $u'$ is $u' - (2^n - 1) = -u = -x$. If $u \ge 2^{n-1}$ then $x = u - (2^n - 1)$ and $u' \le 2^{n-1} - 1$, so the value of $u'$ is $u' = 2^n - 1 - u = -x$.

**Exercise 1.2-5.** The value is $u$ or $u - (2^n - 1)$, and the second differs from $u$ by $2^n - 1$, so either way it is congruent to $u$ modulo $2^n - 1$.

**Exercise 1.2-6.** The range is $-4$ to $3$, so an overflow needs $x + y \ge 4$ with $0 \le y \le x \le 3$. The pairs are $(2,2)$, $(3,1)$, $(3,2)$, $(3,3)$, with the sums $4, 4, 5, 6$.

**Exercise 1.2-7.** Let $a$ and $b$ be the top bits of the operands, $c$ the carry into the top bit, $r = a \oplus b \oplus c$ the top bit of the result, and let the carry out be $1$ when at least two of $a, b, c$ are $1$. If $a = b = 0$ the carry out is $0$, and the overflow happens when the result is negative, $r = c = 1$; so it holds iff $c \ne 0$, which is $c \ne$ carry out. If $a = b = 1$ the carry out is $1$, and the overflow happens when the result is not negative, $r = c = 0$; so it holds iff $c \ne 1$, which is $c \ne$ carry out. If $a \ne b$ there is no overflow, and the carry out equals $c$. In all cases the overflow holds iff the carry into the top bit differs from the carry out.

**Exercise 1.2-8.** Doubling the magnitude $m$ overflows when $2m \ge 64^5 = 2^{30}$, so there is no overflow iff $m \le 536870911$. For $m = 2^{29} = 536870912$ the sum is $2^{30} = 64^5$, so the magnitude of the result is $0$ and the flag is set. For $m = 10^9 < 64^5$ the sum $2 \cdot 10^9$ is at least $64^5$, and the magnitude of the result is $2 \cdot 10^9 - 64^5 = 926258176$.

**Exercise 1.2-9.** There are $2 \cdot 64^5 = 2147483648$ words. Each nonzero value has one word and the value $0$ has two, so there are $2147483648 - 1 = 2147483647$ values.

**Exercise 1.2-10.** The sign of $m_1 - m_2$ depends on which magnitude is larger. The sum of $+m_1$ and $-m_2$ has the magnitude $|m_1 - m_2|$ and the sign of the larger, so the adder must compare $m_1$ and $m_2$ to know which to subtract, or subtract and then repair a negative result. In twos complement the sum of the rows modulo $2^n$ is the answer for all sign combinations, by the theorem on arithmetic modulo $2^n$, so no comparison is needed.

### Section 1.3: Bytes and fields

**Exercise 1.3-1.** Apply $\ell = R + 1 - \max(L,1)$, $\sigma = 5 - R$ and $F = 8L + R$. The field $(1:1)$ has $\sigma = 4$, $\ell = 1$, $F = 9$. The field $(1:3)$ has $\sigma = 2$, $\ell = 3$, $F = 11$. The field $(2:5)$ has $\sigma = 0$, $\ell = 4$, $F = 21$. The field $(0:3)$ has $\sigma = 2$, $\ell = 3$, $F = 3$.

**Exercise 1.3-2.** The bytes of $(1:2)$ are $3, 7$, so the value is $3 \cdot 64 + 7 = 199$.

**Exercise 1.3-3.** The code $8L + R$ is a division with remainder by $8$, because $R \le 5 < 8$. If $8L + R = 8L' + R'$, then $R \equiv R' \pmod 8$ and $|R - R'| < 8$ force $R = R'$, and then $L = L'$.

**Exercise 1.3-4.** The store keeps the low bytes of the source. The field $(1:3)$ has $\ell = 3$, so the bytes $3, 4, 5$ fill the positions $1, 2, 3$. Since $L = 1$ the sign of the target stays, and the result is $-\,3\,4\,5\,9\,9$.

**Exercise 1.3-5.** The formula takes the sign of $s$ only when $L = 0$, so for $L \ge 1$ the sign of $d$ never changes.

**Exercise 1.3-6.** Disjoint fields without the sign touch disjoint bytes. By the theorem "store keeps the rest", a store into $\Phi$ changes the bytes at the positions of $\Phi$ and no others, and it puts the byte $s_j$ at position $j$ of $\Phi$ for the low bytes of the source. Neither field has the sign, so each store reads and writes only its own positions, and the first store does not touch the positions of the second, nor the second those of the first. The final word has the bytes of $\Phi$ from $s$, those of $\Phi'$ from $s'$ and the others from $d$, in either order.

**Exercise 1.3-7.** Let $T = \sigma + \ell \le 5$. The term $A = \lfloor m_d / b^{T} \rfloor b^{T}$ is a multiple of $b^{T}$ with $A \le m_d \le b^5 - 1$, and $b^T$ divides $b^5$, so $A \le b^5 - b^T$. The other two terms add up to $F b^{\sigma} + C \le (b^{\ell} - 1) b^{\sigma} + b^{\sigma} - 1 = b^{T} - 1$. So the sum is at most $b^5 - 1$.

**Exercise 1.3-8.** Only $(0:0)$ is empty, because $\ell = R + 1 - \max(L, 1) = 0$ needs $R = 0$ and then $L = 0$. For this field $\sigma = 5$, and the formula gives $A = \lfloor m_d / b^5 \rfloor b^5 = 0$, $F = m_s \bmod 1 = 0$ and $C = m_d \bmod b^5 = m_d$. The magnitude does not change, and the sign of $s$ replaces the sign of $d$.

**Exercise 1.3-9.** The store puts back the digits that the load cut out. Let $L \ge 1$. The load has magnitude $\varphi = \lfloor m_d / b^{\sigma} \rfloor \bmod b^{\ell}$, which is below $b^{\ell}$, so $\varphi \bmod b^{\ell} = \varphi$. The store gives $A + \varphi b^{\sigma} + C$ with $A = \lfloor m_d / b^{\sigma+\ell} \rfloor b^{\sigma+\ell}$ and $C = m_d \bmod b^{\sigma}$. Division of $m_d$ by $b^{\sigma}$ gives $m_d = b^{\sigma} \lfloor m_d / b^{\sigma} \rfloor + C$, and division of the quotient by $b^{\ell}$ gives $\lfloor m_d / b^{\sigma} \rfloor = b^{\ell} \lfloor m_d / b^{\sigma+\ell} \rfloor + \varphi$. So $m_d = A + \varphi b^{\sigma} + C$, and the store returns $m_d$ with the old sign. For $L = 0$ the load has the sign of $d$ and the store takes the sign of its source, so the sign is again that of $d$, and the same result holds.

**Exercise 1.3-10.** A half word keeps the last two bytes, so it is the sign and $b_4 b + b_5 = m \bmod b^2$. The word fits when $\lfloor m / b^2 \rfloor = 0$, which says $b_1 = b_2 = b_3 = 0$, because $\lfloor m / b^2 \rfloor = (b_1 b + b_2) b + b_3$.

**Exercise 1.3-11.** For each $R$ from $0$ to $5$ there are $R + 1$ values of $L$, so there are $1 + 2 + 3 + 4 + 5 + 6 = 21$ fields. Exactly one has $\ell = 0$, namely $(0:0)$, as in Exercise 1.3-8. The fields that contain the sign are those with $L = 0$, which are $6$.
