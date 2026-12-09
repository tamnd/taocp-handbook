---
title: Solutions to Chapter 1
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 1: Formal power series and ordinary generating functions

### Section 1.1: Formal power series

**Exercise 1.1-1.** A product of polynomials is a convolution, so each coefficient is a sum $\sum_{i + j = n} a_i b_j$. The coefficients are $c_0 = 1 \cdot 2 = 2$, $c_1 = 1 \cdot (-1) + 2 \cdot 2 = 3$, $c_2 = 1 \cdot 1 + 2 \cdot (-1) + 3 \cdot 2 = 5$, $c_3 = 2 \cdot 1 + 3 \cdot (-1) = -1$, $c_4 = 3 \cdot 1 = 3$. So the product is $2 + 3z + 5z^2 - z^3 + 3z^4$. For $c_2$ the sum has the three terms $a_0 b_2 + a_1 b_1 + a_2 b_0 = 1 + (-2) + 6 = 5$.

**Exercise 1.1-2.** The inverse comes one coefficient at a time, and induction solves the recurrence. Write $G = 1 - z - 2z^2$, so $a_0 = 1$, $a_1 = -1$, $a_2 = -2$. The recurrence for the inverse gives $b_0 = 1$, $b_1 = b_0 = 1$, and $b_n = b_{n-1} + 2 b_{n-2}$ for $n \ge 2$. The values are $1, 1, 3, 5, 11, 21, 43, 85$, and they fit $b_n = (2^{n+1} + (-1)^n)/3$: for $n = 0$ it gives $(2 + 1)/3 = 1$ and for $n = 1$ it gives $(4 - 1)/3 = 1$. Assume the formula for $n - 1$ and $n - 2$. Then $b_n = b_{n-1} + 2 b_{n-2} = \frac{2^n + (-1)^{n-1} + 2^n + 2(-1)^{n-2}}{3} = \frac{2^{n+1} + (-1)^n}{3}$, because $(-1)^{n-1} + 2(-1)^{n-2} = (-1)^n (-1 + 2) = (-1)^n$. This is the formula for $n$. It is also what the partial fractions of $1/((1-2z)(1+z))$ give in Chapter 3.

**Exercise 1.1-3.** The lowest terms multiply to the lowest term, and a field has no zero divisors. Let $G$ have order $r$ and $H$ have order $s$. Then $G = z^r G_1$ and $H = z^s H_1$, where $G_1$ and $H_1$ are series with the nonzero constant terms $a_r$ and $b_s$. The product is $GH = z^{r+s} G_1 H_1$. The constant term of $G_1 H_1$ is $a_r b_s$, which is not $0$. So $[z^{r+s}] GH = a_r b_s \ne 0$, and all lower coefficients are $0$. Hence $GH \ne 0$ and its order is $r + s$.

**Exercise 1.1-4.** The orders add under multiplication (Exercise 1.1-3), so powers multiply the order. Induct on $k$: $G^1$ has order $r$, and if $G^{k-1}$ has order $(k-1)r$, then $G^k = G^{k-1} G$ has order $(k-1)r + r = kr$. The coefficients below the order are $0$ by the definition of the order.

**Exercise 1.1-5.** The recurrence for the inverse divides only by $a_0 = \pm 1$, so everything stays in $\mathbb{Z}$. Let $G = \sum a_n z^n$ with $a_n \in \mathbb{Z}$ and $a_0 = \pm 1$. Then $1/a_0 = a_0$ is an integer. The recurrence of the inverse is $b_0 = a_0$ and $b_n = -a_0 \sum_{k=1}^{n} a_k b_{n-k}$. Use strong induction on $n$: if $b_0, \dots, b_{n-1}$ are integers, then $b_n$ is an integer, because it is a product and a sum of integers.

**Exercise 1.1-6.** The theorem gives $[z^6] (1-z)^{-4} = \binom{6 + 3}{3} = \binom{9}{3} = 84$. The lists $(j_1, j_2, j_3, j_4)$ of nonnegative integers with sum $6$ are counted by placing $6$ stars and $3$ bars in a row of $9$ symbols: the row is determined by the choice of the $3$ places of the bars among $9$, so there are $\binom{9}{3} = 84$ of them. Listing them gives $84$ too.

**Exercise 1.1-7.** Each kind contributes its multiplicity independently and the sizes add, so the product rule applies. A multiset of size $n$ from $m$ kinds is a list $(j_1, \dots, j_m)$ of the multiplicities, with $j_i \ge 0$ and $j_1 + \cdots + j_m = n$. For one kind the multiplicities $j = 0, 1, 2, \dots$ have the generating function $\sum_j z^j = 1/(1 - z)$. So the generating function for $m$ kinds is $(1 - z)^{-m}$, and the number of multisets of size $n$ is $[z^n] (1-z)^{-m} = \binom{n + m - 1}{m - 1}$. For $m = 2$ kinds $a, b$ and $n = 3$ the multisets are $aaa$, $aab$, $abb$, $bbb$, and $\binom{4}{1} = 4$.

**Exercise 1.1-8.** The equation $S^2 = G$ determines $s_n$ from the earlier coefficients. Let $G = \sum g_n z^n$ with $g_0 = 1$. The constant term of $S^2$ is $s_0^2 = 1$, which holds for $s_0 = 1$. For $n \ge 1$ the coefficient is $\sum_{i + j = n} s_i s_j = 2 s_0 s_n + \sum_{k=1}^{n-1} s_k s_{n-k} = 2 s_n + \sum_{k=1}^{n-1} s_k s_{n-k}$. The equation $[z^n] S^2 = g_n$ therefore says $s_n = \frac12 \bigl(g_n - \sum_{k=1}^{n-1} s_k s_{n-k}\bigr)$. The right side uses only $s_1, \dots, s_{n-1}$, so the recursion defines one sequence $s_n$, and no other choice satisfies the equation with $s_0 = 1$. For $G = 1 + z$, $g_1 = 1$ and $g_n = 0$ for $n \ge 2$. Then $s_1 = \frac12$, $s_2 = \frac12 (0 - s_1^2) = -\frac18$, $s_3 = \frac12 (0 - 2 s_1 s_2) = \frac1{16}$, $s_4 = \frac12 (0 - 2 s_1 s_3 - s_2^2) = \frac12(-\frac1{16} - \frac1{64}) = -\frac5{128}$. So $\sqrt{1+z} = 1 + \frac12 z - \frac18 z^2 + \frac1{16} z^3 - \frac5{128} z^4 + \cdots$.

### Section 1.2: The generating function of a sequence

**Exercise 1.2-1.** Two geometric series combine over a common denominator. The generating function is $\frac{3}{1 - 2z} - \frac{5}{1 + z} = \frac{3(1 + z) - 5(1 - 2z)}{(1 - 2z)(1 + z)} = \frac{-2 + 13z}{1 - z - 2z^2}$. The coefficients confirm it: the sequence is $-2, 11, 7, 29, \dots$, and the product $(1 - z - 2z^2)(-2 + 11z + 7z^2 + 29z^3 + \cdots)$ has the coefficients $-2$, $11 + 2 = 13$, $7 - 11 + 4 = 0$ and $29 - 7 - 22 = 0$, which is the numerator $-2 + 13z$.

**Exercise 1.2-2.** Since $\binom{n}{k}$ has the generating function $z^k/(1-z)^{k+1}$, write $n^3 = 6\binom{n}{3} + 6\binom{n}{2} + \binom{n}{1}$. For $n = 4$ the right side is $6 \cdot 4 + 6 \cdot 6 + 4 = 64$, and for $n = 3$ it is $6 + 18 + 3 = 27$. The generating function is then $\frac{6z^3}{(1-z)^4} + \frac{6z^2}{(1-z)^3} + \frac{z}{(1-z)^2} = \frac{6z^3 + 6z^2 (1 - z) + z (1-z)^2}{(1-z)^4} = \frac{z + 4z^2 + z^3}{(1-z)^4}$. The expansion is $z + 8z^2 + 27z^3 + 64z^4 + \cdots$.

**Exercise 1.2-3.** The first sequence repeats the block $1, 2, 0$: one period has the generating function $1 + 2z$, and repeating with the period $3$ multiplies by $1 + z^3 + z^6 + \cdots$. So the generating function is $(1 + 2z)/(1 - z^3)$, and its expansion is $1 + 2z + z^3 + 2z^4 + \cdots$. The second sequence has the generating function $1/(1 - z^3)$.

**Exercise 1.2-4.** By the example of Section 1.2, $1/(1 - 3z)^2 = \sum 3^n (n + 1) z^n$. Multiplication by $z^2$ gives $[z^n] z^2/(1-3z)^2 = 3^{n-2}(n - 1)$ for $n \ge 2$ and $0$ for $n \in \{0, 1\}$. The values for $n = 0, \dots, 7$ are $0, 0, 1, 6, 27, 108, 405, 1458$.

**Exercise 1.2-5.** Division by $1 - z$ forms partial sums, so two divisions give a double partial sum. The generating function of $a_n = n$ is $z/(1-z)^2$. Two divisions give $z/(1-z)^4$, whose coefficient of $z^n$ is $[z^{n-1}] (1-z)^{-4} = \binom{n + 2}{3}$. The values are $0, 1, 4, 10, 20, 35, 56, 84$. The sequence is the double partial sum $\sum_{j \le k \le n} j$: for $n = 3$ it is $1 + (1 + 2) + (1 + 2 + 3) = 10$.

**Exercise 1.2-6.** Multiplying by $1 - z$ takes a difference, so twice takes the second difference. It gives $(1-z)^2 \cdot z(1+z)/(1-z)^3 = z(1+z)/(1-z) = z + 2z^2 + 2z^3 + 2z^4 + \cdots$. The second differences are $a_n - 2a_{n-1} + a_{n-2}$ with $a_{-1} = a_{-2} = 0$: they are $0$, $1$, $4 - 2 = 2$, $9 - 8 + 1 = 2$, $16 - 18 + 4 = 2$. So the generating function of the second differences is $z(1 + z)/(1 - z)$.

**Exercise 1.2-7.** By the table, $(1-z)^{-3}$ has the coefficient $\binom{n+2}{2}$. Replacing $z$ by $-z$ multiplies the coefficient of $z^n$ by $(-1)^n$, so $1/(1+z)^3$ has the coefficient $(-1)^n \binom{n+2}{2}$. The values for $n = 0, \dots, 6$ are $1, -3, 6, -10, 15, -21, 28$.

**Exercise 1.2-8.** Division by $1 - z$ forms partial sums. The generating function of $n^2$ is $z(1+z)/(1-z)^3$. Division by $1-z$ gives $z(1 + z)/(1-z)^4$ for the partial sums $s_n = \sum_{k=0}^{n} k^2$. Its coefficient is $\binom{n+2}{3} + \binom{n+1}{3} = \frac{(n+1)n}{6}\bigl((n+2) + (n-1)\bigr) = \frac{n(n+1)(2n+1)}{6}$, as in the example of Section 1.2. For the cubes, the generating function of $n^3$ is $z(1 + 4z + z^2)/(1-z)^4$ (Exercise 1.2-2), and the partial sums have $z(1 + 4z + z^2)/(1-z)^5$. The coefficient is $\binom{n+3}{4} + 4\binom{n+2}{4} + \binom{n+1}{4}$. The three terms share the factor $(n+1)n/24$, and what remains is $(n+3)(n+2) + 4(n+2)(n-1) + (n-1)(n-2) = 6n^2 + 6n$, so the sum is $\bigl(n(n+1)/2\bigr)^2$. The values for $n = 0, \dots, 7$ are $0, 1, 9, 36, 100, 225, 441, 784$, which are the squares of the triangular numbers $0, 1, 3, 6, 10, 15, 21, 28$.

**Exercise 1.2-9.** By definition $F(z) (1 - z - z^2) = z$, so $F = z + zF + z^2 F$, and comparing coefficients gives the recurrence. For $n = 1$ the coefficient of $z^n$ says $F_1 = 1 + F_0$ with $F_0 = 0$, so $F_1 = 1$. For $n \ge 2$ it says $F_n = F_{n-1} + F_{n-2}$, which is the recurrence of the Fibonacci numbers.

### Section 1.3: Counting with series

**Exercise 1.3-1.** Shift each die to the values $0$ to $5$, and the factor $1 - z^6$ cuts off the excess. The count is $[z^{12}] (z + \cdots + z^6)^3 = [z^9] (1 - z^6)^3 (1 - z)^{-3}$. Only $1$ and $-3z^6$ of the first factor matter, so the count is $\binom{11}{2} - 3\binom{5}{2} = 55 - 30 = 25$, and listing the $216$ throws gives $25$ too. The count is the same for the sum $9$, because $x \mapsto 7 - x$ on each die maps the sum $s$ to the sum $21 - s$.

**Exercise 1.3-2.** Each of the three parts has the generating function $z/(1-z)$, so the generating function is $(z/(1-z))^3$, and the count is $[z^3] (1-z)^{-3} = \binom{5}{2} = 10$. Four of the compositions are $1 + 1 + 4$, $1 + 4 + 1$, $2 + 2 + 2$ and $1 + 2 + 3$. The ten compositions are the three arrangements of $\{1, 1, 4\}$, the six of $\{1, 2, 3\}$ and the single $2 + 2 + 2$.

**Exercise 1.3-3.** The parts $2$ and $3$ give $A(z) = z^2 + z^3$, so the generating function is $1/(1 - z^2 - z^3)$. Multiplying out $(1 - z^2 - z^3) \sum c_n z^n = 1$ and reading the coefficient of $z^n$ gives the recurrence $c_n = c_{n-2} + c_{n-3}$ for $n \ge 3$, and with $c_0 = 1$, $c_1 = 0$, $c_2 = 1$ it gives for $n = 0, \dots, 11$: $1, 0, 1, 1, 1, 2, 2, 3, 4, 5, 7, 9$. Hence for $n = 1, \dots, 11$ the counts are $0, 1, 1, 1, 2, 2, 3, 4, 5, 7, 9$. For $n = 5$ the compositions are $2 + 3$ and $3 + 2$.

**Exercise 1.3-4.** Each coin value $c$ contributes the factor $1/(1 - z^c)$. The series is $1/((1-z)(1-z^2)(1-z^5)(1-z^{10}))$. Its coefficient of $z^{50}$ is $341$. The dynamic program that adds one kind of coin at a time, $w[i] \mathrel{+}= w[i - c]$ for $i = c, \dots, 50$, gives $341$.

**Exercise 1.3-5.** A string with no three consecutive $1$'s is a list of blocks $0$, $10$, $110$, with weights $1$, $2$, $3$, followed by a tail that is empty, $1$ or $11$ (weights $0$, $1$, $2$); the string is cut after each $0$, and the tail is what follows the last $0$. The generating function is $(1 + z + z^2)/(1 - z - z^2 - z^3)$. Its coefficients for $n = 0, \dots, 8$ are $1, 2, 4, 7, 13, 24, 44, 81, 149$, and for every length $n \le 8$ they equal the number of such strings. For $n = 3$, only $111$ is excluded among $8$ strings, and $8 - 1 = 7$.

**Exercise 1.3-6.** The series is $1/((1-z)(1-z^2)(1-z^3))$, and the dynamic program of Exercise 1.3-4 gives its coefficients for $n = 0, \dots, 12$: $1, 1, 2, 3, 4, 5, 7, 8, 10, 12, 14, 16, 19$. The nearest integer to $(n + 3)^2 / 12$ gives the same list, for example $n = 12$: $225/12 = 18.75$ rounds to $19$, and $n = 6$: $81/12 = 6.75$ rounds to $7$.

**Exercise 1.3-7.** Parts at least $2$ have the generating function $A(z) = z^2 + z^3 + \cdots = z^2/(1 - z)$, so the generating function is $1/(1 - A) = (1 - z)/(1 - z - z^2)$. Section 1.1 gives $1/(1 - z - z^2) = \sum F_{n+1} z^n$, and multiplication by $1 - z$ gives the coefficient $F_{n+1} - F_n = F_{n-1}$ for $n \ge 1$. The compositions of $6$ are $6$, $4 + 2$, $2 + 4$, $3 + 3$ and $2 + 2 + 2$, five of them, and $F_5 = 5$.

**Exercise 1.3-8.** Marking each part with $u$ separates the compositions by their number of parts. The generating function is $1/(1 - u A(z))$ with $A(z) = z/(1 - z)$. The coefficient of $u^k$ is $A(z)^k = z^k (1-z)^{-k}$, and the coefficient of $z^n$ in it is $[z^{n-k}] (1-z)^{-k} = \binom{n - k + k - 1}{k - 1} = \binom{n-1}{k-1}$. For $n = 7$, $k = 3$ the count is $\binom{6}{2} = 15$. The sum over $k$ of $\binom{n-1}{k-1}$ is $2^{n-1}$, which is the total number of compositions.

**Exercise 1.3-9.** The generating function of one die is $z(1 - z^6)/(1 - z)$, and the binomial theorem expands its $m$th power. For $m$ dice, $[z^n] \bigl(z (1 - z^6)/(1 - z)\bigr)^m = [z^{n - m}] (1 - z^6)^m (1-z)^{-m}$. By the binomial theorem $(1 - z^6)^m = \sum_j (-1)^j \binom{m}{j} z^{6j}$, and $[z^{r}] (1-z)^{-m} = \binom{r + m - 1}{m - 1}$ for $r \ge 0$ and $0$ for $r < 0$. So the count is $\sum_{j} (-1)^j \binom{m}{j} \binom{n - m - 6j + m - 1}{m - 1} = \sum_j (-1)^j \binom{m}{j} \binom{n - 6j - 1}{m - 1}$, where the term is $0$ if $n - m - 6j < 0$, that is if $n - 6j - 1 < m - 1$. For $m = 3$, $n = 10$: $j = 0$ gives $\binom{9}{2} = 36$, $j = 1$ gives $-3 \binom{3}{2} = -9$, and $j = 2$ gives $0$. The total is $27$. For $m = 1, \dots, 4$ and every $n$ the formula equals the number of the $6^m$ outcomes with sum $n$. For $m = 2$, $n = 7$ the formula gives $\binom{6}{1} = 6$, because the term for $j = 1$ has $n - 6j - 1 = 0 < 1$ and is $0$.
