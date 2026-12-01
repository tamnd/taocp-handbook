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

**Exercise 1.1-1.** Repeated division by $2$ gives the remainders $0,0,0,1,0,1,1,1,1,1$, so $1000 = 1111101000_2$. Grouping by threes from the right gives $001\,111\,101\,000 = 1750_8$. Grouping by fours gives $0011\,1110\,1000 = 3\mathrm{E}8_{16}$. Check: $3 \cdot 256 + 14 \cdot 16 + 8 = 1000$.

**Exercise 1.1-2.** The number $10^6$ is below $64^4 = 16777216$ and above $64^3 = 262144$, so the width is $4$. The divisions are $10^6 = 15625 \cdot 64 + 0$, $15625 = 244 \cdot 64 + 9$, $244 = 3 \cdot 64 + 52$, $3 = 0 \cdot 64 + 3$. The digits are $3, 52, 9, 0$. Check: $3 \cdot 262144 + 52 \cdot 4096 + 9 \cdot 64 = 786432 + 212992 + 576 = 1000000$.

**Exercise 1.1-3.** Since $b \equiv 1 \pmod{b-1}$, each $b^i \equiv 1$, so $\sum d_i b^i \equiv \sum d_i \pmod{b - 1}$. For $b = 10$ this is the rule of casting out nines.

**Exercise 1.1-4.** The number is $\sum_{i \le k-1} d_i b^i \ge d_{k-1} b^{k-1} \ge b^{k-1}$, because the other terms are not negative and $d_{k-1} \ge 1$.

**Exercise 1.1-5.** Each division reduces $n$ to $\lfloor n/b \rfloor$. After $j$ divisions the number is $\lfloor n / b^j \rfloor$, which is positive exactly when $b^j \le n$, that is $j \le \lfloor \log_b n \rfloor$. So the loop runs for $j = 0, \dots, \lfloor \log_b n \rfloor$, which is $\lfloor \log_b n \rfloor + 1$ divisions.

**Exercise 1.1-6.** After the first $m$ digits $d_{k-1}, \dots, d_{k-m}$ have been read, the invariant is $v = \sum_{i=1}^{m} d_{k-i} b^{m-i}$. For $m = 0$, $v = 0$, the empty sum. One step replaces $v$ by $vb + d_{k-m-1}$, which is $\sum_{i=1}^{m} d_{k-i} b^{m+1-i} + d_{k-m-1} b^0$, the sum for $m + 1$. At the end $m = k$ and $v$ is the value of the row.

**Exercise 1.1-7.** In binary $3 = 0011$, $\mathrm{A} = 1010$, $\mathrm{F} = 1111$. The bits $0011\,1010\,1111$ in pairs are $00, 11, 10, 10, 11, 11$, which are the radix $4$ digits $0, 3, 2, 2, 3, 3$. So the row is $32233_4$. In decimal, $3 \cdot 256 + 10 \cdot 16 + 15 = 943$, and $3 \cdot 256 + 2 \cdot 64 + 2 \cdot 16 + 3 \cdot 4 + 3 = 943$.

**Exercise 1.1-8.** All rows of width $5$ number $64^5 = 1073741824$. The rows with the most significant digit $0$ have a row of width $4$ after it, so there are $64^4$ of them. The rows with a nonzero first digit number $64^5 - 64^4 = 63 \cdot 64^4 = 1056964608$.

**Exercise 1.1-9.** Let $x = \sum_{i=1}^{m} d_i b^{-i}$ be the first $m$ digits of the expansion by repeated multiplication, with the exact value $x$. Then $x b^m = \sum d_i b^{m-i}$ is an integer. Conversely, suppose $x b^m = N$ is an integer with $0 \le N < b^m$. Write $N$ in radix $b$ with $m$ digits $d_1 \dots d_m$. Then $x = N / b^m = \sum d_i b^{-i}$. Each multiplication step takes the integer part of $b x_{j-1}$ as the digit $d_j$ and keeps the fraction $x_j$, with $x_j b^{m - j} = $ the integer made of the rest of the digits. So $x_m = 0$ after $m$ steps.

**Exercise 1.1-10.** Write $v(L)$ for the list $L$ whose first element is $d_0$. The recursion is $v([d]) = d$ and $v(d :: L) = d + b \cdot v(L)$. It reads the digits from the least significant, and it must walk to the end of the list before the first addition, by a recursion of depth $k$. For $k$ digits it uses $k - 1$ multiplications and $k - 1$ additions, the same as Horner evaluation on the reversed row.

### Section 1.2: Signed numbers and overflow

**Exercise 1.2-1.** The row $11111111$ has $u = 255$. In twos complement the value is $255 - 256 = -1$. In ones complement it is $255 - 255 = 0$, the second zero.

**Exercise 1.2-2.** The row is $256 - 100 = 156 = 10011100$. Check: inverting $100 = 01100100$ gives $10011011 = 155$, and $155 + 1 = 156$.

**Exercise 1.2-3.** The row of $-x$ is $-u \bmod 2^n$. If $-x = x$ as a value, then $2u \equiv 0 \pmod{2^n}$, so $u \equiv 0 \pmod{2^{n-1}}$. In the range $0 \le u < 2^n$ this gives $u = 0$ or $u = 2^{n-1}$. The value of the second row is $-2^{n-1}$. So the only fixed values are $0$ and $-2^{n-1}$. The integer $2^{n-1}$ is not in the range, which is why the negation of $-2^{n-1}$ overflows.

**Exercise 1.2-4.** Let $u$ be a row with the ones complement value $x$. The inverted row is $u' = 2^n - 1 - u$. If $u < 2^{n-1}$ then $x = u$, and $u' \ge 2^{n-1}$ since $u \le 2^{n-1} - 1$. The value of $u'$ is $u' - (2^n - 1) = -u = -x$. If $u \ge 2^{n-1}$ then $x = u - (2^n - 1)$ and $u' \le 2^{n-1} - 1$, so the value of $u'$ is $u' = 2^n - 1 - u = -x$.

**Exercise 1.2-5.** The value is $u$ or $u - (2^n - 1)$, and the second differs from $u$ by a multiple of $2^n - 1$.

**Exercise 1.2-6.** The range is $-4$ to $3$. The sum $x + y \ge 4$ with $x \ge y \ge 0$ and $x \le 3$ gives the pairs $(2,2)$, $(3,1)$, $(3,2)$, $(3,3)$ with the sums $4, 4, 5, 6$. These are four pairs.

**Exercise 1.2-7.** Let $a$ and $b$ be the top bits of the operands, $c$ the carry into the top bit, and $r = a \oplus b \oplus c$ the top bit of the result. The carry out is $1$ when at least two of $a, b, c$ are $1$. If $a = b = 0$ the carry out is $0$, and the overflow happens when the result is negative, $r = c = 1$, so the overflow holds iff $c \ne 0$, which is $c \ne$ carry out. If $a = b = 1$ the carry out is $1$, and the overflow happens when the result is not negative, $r = c = 0$, so the overflow holds iff $c \ne 1$, which is $c \ne$ carry out. If $a \ne b$ there is no overflow, and the carry out equals $c$, so the two carries agree. In all cases the overflow holds iff the carry into the top bit differs from the carry out.

**Exercise 1.2-8.** The sum $w + w$ is $2m$ for the magnitude $m$, with no overflow iff $2m < 64^5$, that is, $m \le 536870911$. For $m = 2^{29} = 536870912$ the sum is $2^{30} = 64^5$, so the magnitude of the result is $0$ and the flag is set. For $m = 10^9 < 64^5$ the sum is $2 \cdot 10^9 \ge 64^5$, and the magnitude of the result is $2 \cdot 10^9 - 64^5 = 926258176$.

**Exercise 1.2-9.** There are $2$ signs and $64^5$ rows of bytes, so $2 \cdot 64^5 = 2147483648$ words. Each nonzero value has one word and the value $0$ has two, so there are $2147483648 - 1 = 2147483647$ values.

**Exercise 1.2-10.** The sum of $+m_1$ and $-m_2$ has the magnitude $|m_1 - m_2|$ and the sign of the larger. The adder must compare $m_1$ and $m_2$ to know which to subtract from which, or it must subtract and then repair a negative result. In twos complement the sum of the rows modulo $2^n$ is the answer for all sign combinations, by the theorem on arithmetic modulo $2^n$. The adder needs no comparison.

### Section 1.3: Bytes and fields

**Exercise 1.3-1.** The field $(1:1)$ has $\sigma = 4$, $\ell = 1$, $F = 9$. The field $(1:3)$ has $\sigma = 2$, $\ell = 3$, $F = 11$. The field $(2:5)$ has $\sigma = 0$, $\ell = 4$, $F = 21$. The field $(0:3)$ has $\sigma = 2$, $\ell = 3$, $F = 3$.

**Exercise 1.3-2.** The bytes of $(1:2)$ are $3, 7$ and the sign of the field is $+$, so the value is $3 \cdot 64 + 7 = 199$.

**Exercise 1.3-3.** If $8L + R = 8L' + R'$ with $0 \le R, R' \le 5$, then $R \equiv R' \pmod 8$ and $|R - R'| < 8$ force $R = R'$, and then $L = L'$.

**Exercise 1.3-4.** The field $(1:3)$ has $\ell = 3$. The three low bytes of the source are $3, 4, 5$. They fill the positions $1, 2, 3$. As $L = 1$ the sign of the target stays. The result is $-\,3\,4\,5\,9\,9$.

**Exercise 1.3-5.** By the definition of the store, the sign is the sign of $d$ unless $L = 0$.

**Exercise 1.3-6.** By the theorem "store keeps the rest", the store into a field $\Phi$ changes the bytes at the positions of $\Phi$ and no others, and it puts the byte $s_j$ at position $j$ of $\Phi$ for the low bytes of the source. The two fields are disjoint and neither has the sign, so each store reads and writes only its own positions. The first store does not touch the positions of the second, and the second does not touch those of the first. The final word has the bytes of $\Phi$ from $s$, the bytes of $\Phi'$ from $s'$ and the other bytes from $d$, in either order.

**Exercise 1.3-7.** Let $T = \sigma + \ell \le 5$. The first term $A = \lfloor m_d / b^{T} \rfloor b^{T}$ is a multiple of $b^{T}$ with $A \le m_d \le b^5 - 1$. Since $b^T$ divides $b^5$, $A \le b^5 - b^T$. The other two terms add up to $F b^{\sigma} + C \le b^{T} - 1$. So the sum is at most $b^5 - 1$.

**Exercise 1.3-8.** Only the field $(0:0)$ has $\ell = 0$, because $\ell = R + 1 - \max(L, 1) = 0$ needs $R = 0$ and $L = 0$. For this field $\sigma = 5$, and the store formula gives $A = \lfloor m_d / b^5 \rfloor b^5 = 0$, $F = m_s \bmod 1 = 0$ and $C = m_d \bmod b^5 = m_d$. The magnitude does not change, and the sign of $s$ replaces the sign of $d$.

**Exercise 1.3-9.** Let $L \ge 1$. The magnitude of the load is $\varphi = \lfloor m_d / b^{\sigma} \rfloor \bmod b^{\ell}$, and it is below $b^{\ell}$, so $\varphi \bmod b^{\ell} = \varphi$. The store gives $A + \varphi b^{\sigma} + C$ with $A = \lfloor m_d / b^{\sigma+\ell} \rfloor b^{\sigma+\ell}$ and $C = m_d \bmod b^{\sigma}$. Division of $m_d$ by $b^{\sigma}$ gives $m_d = b^{\sigma} \lfloor m_d / b^{\sigma} \rfloor + C$, and division of the quotient by $b^{\ell}$ gives $\lfloor m_d / b^{\sigma} \rfloor = b^{\ell} \lfloor m_d / b^{\sigma+\ell} \rfloor + \varphi$. So $m_d = A + \varphi b^{\sigma} + C$ and the store gives $m_d$ back, with the old sign. For $L = 0$ the load has the sign of $d$, and the store takes the sign of its source, so the sign is also $d$'s. The same result holds.

**Exercise 1.3-10.** The half word is the sign and $b_4 b + b_5 = m \bmod b^2$. The test is $\lfloor m / b^2 \rfloor = 0$, which says that $b_1 = b_2 = b_3 = 0$, because $\lfloor m / b^2 \rfloor = (b_1 b + b_2) b + b_3$.

**Exercise 1.3-11.** For each $R$ from $0$ to $5$ there are $R + 1$ values of $L$, so the number of fields is $1 + 2 + 3 + 4 + 5 + 6 = 21$. The fields with $\ell = 0$ are the fields with $R = 0$ and $L = 0$ and none other, one field. The fields that contain the sign are those with $L = 0$, which are $6$.
