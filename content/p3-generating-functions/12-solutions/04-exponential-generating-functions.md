---
title: Solutions to Chapter 4
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 4: Exponential generating functions

### Section 4.1: The exponential generating function

**Exercise 4.1-1.** Rule 2 of the dictionary gives $\sum_n n(n-1)\cdots(n-j+1)a_n z^n/n! = z^j \widehat A^{(j)}(z)$, since the coefficient of $z^{n-j}/(n-j)!$ in $\widehat A^{(j)}$ is $a_n$. With $\widehat A = e^z$ every derivative is $e^z$. Write $n^2 = n(n-1) + n$, so the series is $z^2 e^z + z e^z = (z^2 + z)e^z$. Write $n^3 = n(n-1)(n-2) + 3n(n-1) + n$, so the series is $(z^3 + 3z^2 + z)e^z$. For $n = 4$: $[z^4](z^2 + z)e^z = \frac12 + \frac16 = \frac23$ and $24 \cdot \frac23 = 16$. Also $[z^4](z^3 + 3z^2 + z)e^z = 1 + \frac32 + \frac16 = \frac83$ and $24 \cdot \frac83 = 64$.

**Exercise 4.1-2.** $\frac{1}{1 - 2z} = \sum 2^n z^n$, so $a_n = 2^n n!$, and $a_3 = 48$. $\frac{1}{(1-z)^2} = \sum (n+1)z^n$, so $a_n = (n+1)\,n! = (n+1)!$, and $a_3 = 24$.

**Exercise 4.1-3.** The sequence $(-1)^k a_k$ has the series $\widehat A(-z)$. By the product rule with $b_n = 1$, the series of $b_n = \sum_k \binom nk(-1)^k a_k$ is $\widehat B(z) = e^z \widehat A(-z)$. Replace $z$ by $-z$: $\widehat B(-z) = e^{-z}\widehat A(z)$, so $\widehat A(z) = e^{z}\widehat B(-z)$. The series $\widehat B(-z)$ belongs to $(-1)^k b_k$, so by the product rule $a_n = \sum_k \binom nk (-1)^k b_k$. For $a_n = 2^n$: $b_n = \sum_k \binom nk (-2)^k = (-1)^n$, and $\sum_k \binom nk(-1)^k(-1)^k = 2^n$.

**Exercise 4.1-4.** By the theorem, $D_n = nD_{n-1} + (-1)^n$ for $n \ge 1$. For $n \ge 2$ also $D_{n-1} = (n-1)D_{n-2} + (-1)^{n-1}$, so $(-1)^n = (n-1)D_{n-2} - D_{n-1}$. Substitute: $D_n = nD_{n-1} - D_{n-1} + (n-1)D_{n-2} = (n-1)(D_{n-1} + D_{n-2})$. For example $D_6 = 5(44 + 9) = 265$.

**Exercise 4.1-5.** The series is $\widehat B^2 = e^{2(e^z-1)}$, by $e^{H}e^{H} = e^{2H}$ (Theorem P3.2.28). Let $G = e^{2H}$ with $H = e^z - 1$. Then $G' = 2e^zG$, so $c_{n+1} = 2\sum_{k=0}^{n}\binom nk c_k$ with $c_0 = 1$. This gives $c_1 = 2$, $c_2 = 2(1 + 2) = 6$, $c_3 = 2(1 + 2\cdot 2 + 6) = 22$ and $c_4 = 2(1 + 3 \cdot 2 + 3 \cdot 6 + 22) = 94$. From the definition, $c_2 = B_0B_2 + 2B_1B_1 + B_2B_0 = 2 + 2 + 2 = 6$.

**Exercise 4.1-6.** The series of $2^{n-k}$ is $e^{2z}$ and the series of $D_k$ is $e^{-z}/(1-z)$. The product is $e^{z}/(1-z)$, and its coefficient at $z^n$ is $\sum_{k \le n}1/k!$. Multiply by $n!$: the sum is $\sum_{k=0}^n n!/k!$. For $n = 3$ the left side is $\binom30 \cdot 8 \cdot 1 + \binom31 \cdot 4 \cdot 0 + \binom32 \cdot 2 \cdot 1 + \binom33 \cdot 1 \cdot 2 = 8 + 0 + 6 + 2 = 16$, and the right side is $6 + 6 + 3 + 1 = 16$.

**Exercise 4.1-7.** The series satisfies $\widehat A\,' = 3\widehat A + ze^z$, because $n$ has the series $ze^z$. Write $\widehat A = e^{3z}U$. Then $e^{3z}U' = ze^z$, so $U' = ze^{-2z}$. Integrate with $U(0) = 0$: $U = \frac14 - \frac14 e^{-2z} - \frac12 ze^{-2z}$, whose derivative is $\frac12 e^{-2z} - \frac12 e^{-2z} + ze^{-2z}$, as needed. So $\widehat A = \frac14 e^{3z} - \frac14 e^{z} - \frac12 ze^{z}$, and $a_n = \frac{3^n - 1}{4} - \frac n2 = \frac{3^n - 1 - 2n}{4}$. The recurrence gives $a_1 = 0$, $a_2 = 1$, $a_3 = 3 + 2 = 5$, $a_4 = 15 + 3 = 18$, and the formula gives $a_4 = (81 - 1 - 8)/4 = 18$.

**Exercise 4.1-8.** The letter $0$ has $K = $ the even numbers, and the letters $1$ and $2$ have all numbers. So $\widehat A = \cosh z \cdot e^{2z} = \frac12 (e^{3z} + e^{z})$, and $a_n = (3^n + 1)/2$. For $n = 3$ it is $14$. The list: with no zero there are $2^3 = 8$ words over $\{1, 2\}$, and with two zeros there are $3$ places for the nonzero letter and $2$ letters, $6$ words. The sum is $8 + 6 = 14$.

**Exercise 4.1-9.** Expanding $k^n$ in falling factorials makes each term a tail of the series for $e$. By the identity $k^n = \sum_j {n \brace j}k^{\underline j}$ (valid for natural $k$),
$$\sum_{k \ge 0}\frac{k^n}{k!} = \sum_{k \ge 0}\sum_{j}{n \brace j}\frac{k^{\underline j}}{k!}.$$
For $k \ge j$ the quotient $k^{\underline j}/k!$ is $1/(k-j)!$, and for $k < j$ it is $0$. All terms are non-negative, and the sum over $j$ is finite ($0 \le j \le n$), so the sums can be exchanged. Then $\sum_j {n \brace j}\sum_{k \ge j}1/(k-j)! = \sum_j {n \brace j}\, e = e B_n$, since $\sum_j {n \brace j} = B_n$. Divide by $e$. For $n = 4$: $B_4 = 15$ and $\sum_k k^4/k! = 40.774\ldots = 15e$.

### Section 4.2: Counting labelled structures

**Exercise 4.2-1.** The letter $a$ has $K = $ the odd numbers, with the series $\sinh z$. The letter $b$ has $\cosh z$. The letters $c$ and $d$ have $e^z$ each. Since $\sinh z\cosh z = \frac12\sinh 2z = \frac14(e^{2z} - e^{-2z})$, the product is $\frac14(e^{2z} - e^{-2z})e^{2z} = \frac14(e^{4z} - 1)$. The coefficient of $z^n/n!$ is $4^{n-1}$ for $n \ge 1$, and $0$ for $n = 0$. For $n = 2$ the words have one $a$ and no $b$, so the other letter is $c$ or $d$: $ac$, $ca$, $ad$, $da$. This gives $4 = 4^1$.

**Exercise 4.2-2.** By the formula, $4^6 - 4\cdot 3^6 + 6 \cdot 2^6 - 4 \cdot 1 = 4096 - 2916 + 384 - 4 = 1560$. For the shapes, the fibre sizes sum to $6$ with four non-empty fibres. The shape $3,1,1,1$: choose the letter with the large fibre ($4$ ways), then the words are $6!/3! = 120$, total $480$. The shape $2,2,1,1$: choose the two letters with fibre $2$ ($\binom42 = 6$ ways), then the words are $6!/(2!\,2!) = 180$, total $1080$. The sum is $480 + 1080 = 1560$.

**Exercise 4.2-3.** The recurrence gives $I_0, \dots, I_6 = 1, 1, 2, 4, 10, 26, 76$, with $I_6 = I_5 + 5I_4 = 26 + 50 = 76$. By $t$: $t = 0$ gives $1$; $t = 1$ gives $\binom62 = 15$; $t = 2$ gives $\binom64 \cdot 3 = 45$ (choose the four points, then one of the $3$ pairings); $t = 3$ gives $15$ pairings of the $6$ points. The sum is $1 + 15 + 45 + 15 = 76$.

**Exercise 4.2-4.** A block has size at least $2$, so the class $\mathcal A$ has $\widehat A = e^z - 1 - z$, and the first-block theorem gives $e^{e^z - 1 - z}$. The values are $1, 0, 1, 1, 4, 11, 41$ for $n = 0, \dots, 6$. For $n = 6$ the shapes are $6$ (one partition), $4 + 2$ ($\binom62 = 15$), $3 + 3$ ($\frac12\binom63 = 10$) and $2 + 2 + 2$ ($15$ pairings). The sum is $1 + 15 + 10 + 15 = 41$.

**Exercise 4.2-5.** Apply the theorem on ordered blocks with $\widehat A = e^z - 1$, whose coefficients are $a_k = 1$ for $k \ge 1$. It gives $F_n = \sum_{k=1}^n \binom nk F_{n-k}$. Then $F_1 = 1$, $F_2 = 2 + 1 = 3$, $F_3 = 3 \cdot 3 + 3 \cdot 1 + 1 = 13$, $F_4 = 4 \cdot 13 + 6 \cdot 3 + 4 \cdot 1 + 1 = 75$ and $F_5 = 5 \cdot 75 + 10 \cdot 13 + 10 \cdot 3 + 5 \cdot 1 + 1 = 541$.

**Exercise 4.2-6.** Only even blocks are allowed, so $a_k = 1$ for even $k \ge 2$ and $0$ otherwise. The recurrence is $f_n = \sum_{k \text{ even},\,k \ge 2}\binom nk f_{n-k}$, with $f_0 = 1$. Then $f_2 = 1$, $f_4 = \binom42 f_2 + \binom44 f_0 = 7$, and $f_6 = \binom62 f_4 + \binom64 f_2 + \binom66 f_0 = 15 \cdot 7 + 15 + 1 = 121$. From the series, write $2 - \cosh z = 1 - u$ with $u = z^2/2 + z^4/24 + z^6/720 + \cdots$. Then $1/(2 - \cosh z) = 1 + u + u^2 + u^3 + \cdots$ has the coefficient $\frac1{24} + \frac14 = \frac7{24}$ at $z^4$ and $\frac1{720} + 2 \cdot \frac12 \cdot \frac1{24} + \frac18 = \frac{121}{720}$ at $z^6$, and $4! \cdot \frac{7}{24} = 7$, $6! \cdot \frac{121}{720} = 121$.

**Exercise 4.2-7.** The first letter has $K = $ the even numbers, with series $\cosh z$. The second letter has $K = \{1, 2, \dots\}$, with series $e^z - 1$. The other two have $e^z$. The product is $\cosh z\,(e^z - 1)e^{2z} = \frac12 (e^z + e^{-z})(e^{3z} - e^{2z}) = \frac12 (e^{4z} - e^{3z} + e^{2z} - e^{z})$. So $a_n = \frac12 (4^n - 3^n + 2^n - 1)$. For $n = 3$ it is $\frac12(64 - 27 + 8 - 1) = 22$. By counting: the words with an even number of the first letter number $\frac12(4^3 + 2^3) = 36$. Of these, the words with no second letter are words over three letters with an even number of the first, $\frac12(3^3 + 1) = 14$. The difference is $36 - 14 = 22$.

**Exercise 4.2-8.** The blocks have size $1$ or $4$. The block of the last label $n+1$ is a singleton, which leaves $f_n$, or it has size $4$ with $\binom n3$ choices of the other three labels, which leaves $f_{n-3}$. So $f_{n+1} = f_n + \binom n3 f_{n-3}$, with $f_0 = f_1 = f_2 = f_3 = 1$. This gives $f_4 = 1 + 1 = 2$, $f_5 = 2 + 4 = 6$, $f_6 = 6 + 10 = 16$ and $f_7 = 16 + \binom63 f_3 = 36$. By the shapes of $7$ points: all singletons, $1$ way, or one block of $4$ and three singletons, $\binom74 = 35$ ways. The sum is $36$.

**Exercise 4.2-9.** Take an onto function $g$ from $\{1, \dots, n+1\}$ to an $m$-set and restrict $g$ to $\{1, \dots, n\}$. If the restriction is onto, the value $g(n+1)$ is any of the $m$ elements, so there are $m\,s(n, m)$ cases. If the restriction misses exactly one element, then $g(n+1)$ is that element. The missing element is any of $m$, and the restriction is an onto function to the other $m - 1$ elements, so there are $m\,s(n, m-1)$ cases. Together $s(n+1, m) = m(s(n, m) + s(n, m-1))$. For $m = 3$: $s(4, 3) = 36$ and $s(4, 2) = 2^4 - 2 = 14$, so $s(5, 3) = 3 \cdot 50 = 150$.

### Section 4.3: Stirling numbers and Bernoulli numbers

**Exercise 4.3-1.** $(e^z - 1)^3 = e^{3z} - 3e^{2z} + 3e^z - 1$, so ${n \brace 3} = \frac{1}{3!}(3^n - 3 \cdot 2^n + 3) = \frac{3^{n-1} - 2^n + 1}{2}$ for $n \ge 1$. For $n = 5$: $\frac{81 - 32 + 1}{2} = 25$.

**Exercise 4.3-2.** Row $6$ of the second kind is $0, 1, 31, 90, 65, 15, 1$, with the sum $203 = B_6$. Row $6$ of the first kind is $0, 120, 274, 225, 85, 15, 1$, with the sum $120 + 274 + 225 + 85 + 15 + 1 = 720 = 6!$.

**Exercise 4.3-3.** Let $G_k = \sum_n {n \brace k}z^n$. The recurrence ${n \brace k} = k{n-1 \brace k} + {n-1 \brace k-1}$ for $n \ge 1$ and $k \ge 1$ gives, after multiplication by $z^n$ and summation, $G_k = kzG_k + zG_{k-1}$. The term $n = 0$ is $0$ on both sides for $k \ge 1$. So $G_k = \frac{z}{1 - kz}G_{k-1}$ and $G_0 = 1$. By induction $G_k = z^k/\bigl((1-z)(1-2z)\cdots(1-kz)\bigr)$. For $k = 3$ the series of $1/((1-z)(1-2z)(1-3z))$ has the coefficients $1, 6, 25, 90$ at $z^0, \dots, z^3$. The coefficient of $z^6$ in $G_3$ is the coefficient of $z^3$ in this series, so ${6 \brace 3} = 90$. The other three are ${3 \brace 3} = 1$, ${4 \brace 3} = 6$ and ${5 \brace 3} = 25$.

**Exercise 4.3-4.** In $x(x+1)\cdots(x+n-1) = \sum_k \bigl[{n \atop k}\bigr]x^k$ replace $x$ by $-x$. The left side becomes $(-x)(-x+1)\cdots(-x+n-1) = (-1)^n x(x-1)\cdots(x-n+1)$. The right side becomes $\sum_k (-1)^k\bigl[{n \atop k}\bigr]x^k$. Multiply both sides by $(-1)^n$. For $n = 4$ and $x = 5$ the left side is $5 \cdot 4 \cdot 3 \cdot 2 = 120$. Row $4$ is $0, 6, 11, 6, 1$, so the right side is $-6 \cdot 5 + 11 \cdot 25 - 6 \cdot 125 + 625 = -30 + 275 - 750 + 625 = 120$.

**Exercise 4.3-5.** Rule 1 at $n = 11$ determines $B_{10}$ from the lower Bernoulli numbers, because the odd ones above $B_1$ vanish. It reads $\sum_{k=0}^{10}\binom{11}{k}B_k = 0$. The terms $k = 3, 5, 7, 9$ are $0$, and the other terms with $k \le 9$ are $1 - \frac{11}{2} + 55 \cdot \frac16 + 330 \cdot (-\frac1{30}) + 462 \cdot \frac1{42} + 165 \cdot (-\frac1{30}) = 1 - \frac{11}2 + \frac{55}6 - 11 + 11 - \frac{11}{2} = -\frac56$. The last term is $11B_{10}$, so $11B_{10} = \frac56$ and $B_{10} = \frac5{66}$.

**Exercise 4.3-6.** Rule 3 with $m = 3$ has the coefficients $\binom4j B_j$: $1, -2, 1, 0$. So $\sum_{k<n}k^3 = \frac14(n^4 - 2n^3 + n^2) = \frac14 n^2(n-1)^2 = \bigl(n(n-1)/2\bigr)^2$. For $n = 7$: $21^2 = 441$, and $0 + 1 + 8 + 27 + 64 + 125 + 216 = 441$.

**Exercise 4.3-7.** The sum over $k = 0, \dots, 6$ is the sum over $k < 7$. Rule 3 with $m = 5$ has the coefficients $\binom6jB_j$: $1, -3, \frac52, 0, -\frac12, 0$. So $\sum_{k<n}k^5 = \frac16\bigl(n^6 - 3n^5 + \frac52 n^4 - \frac12 n^2\bigr)$. For $n = 7$: $\frac16(117649 - 50421 + 6002.5 - 24.5) = \frac{73206}{6} = 12201$. Direct addition: $1 + 32 + 243 + 1024 + 3125 + 7776 = 12201$.

**Exercise 4.3-8.** Differentiate $x(x+1)\cdots(x+n-1) = \sum_k \bigl[{n \atop k}\bigr]x^k$ and set $x = 1$. The right side gives $\sum_k k\bigl[{n \atop k}\bigr]$. By the product rule the left side gives $\sum_{j=0}^{n-1}\prod_{i \ne j}(1 + i) = \sum_{j=0}^{n-1}\frac{n!}{j+1} = n!\,H_n$. For $n = 4$: row $4$ is $0, 6, 11, 6, 1$, and $6 + 22 + 18 + 4 = 50 = 24 \cdot \frac{25}{12}$.

**Exercise 4.3-9.** For $m = 0$ the left side is $n$ and the right side is $B_0^{+}n = n$. Let $m \ge 1$. Rule 3 gives $\sum_{k<n}k^m = \frac{1}{m+1}\sum_{j=0}^m\binom{m+1}jB_jn^{m+1-j}$. Add the term $n^m$ to both sides. The sum on the left becomes $\sum_{k=0}^{n}k^m = \sum_{k=1}^n k^m$, because $0^m = 0$. On the right the term $j = 1$ is $\frac{1}{m+1}(m+1)(-\frac12)n^m = -\frac12 n^m$, and adding $n^m$ turns it into $+\frac12 n^m$, which is the term with $B_1^{+}$. The other terms are unchanged. For $m = 2$ and $n = 5$: $\frac13\bigl(125 + 3 \cdot \frac12 \cdot 25 + 3 \cdot \frac16 \cdot 5\bigr) = \frac{125 + 37.5 + 2.5}{3} = 55 = 1 + 4 + 9 + 16 + 25$.

**Exercise 4.3-10.** Let $g$ be an onto function from an $n$-set $X$ to a $k$-set $Y$. The fibres $g^{-1}(y)$ for $y \in Y$ are $k$ non-empty blocks that partition $X$. Conversely, a partition of $X$ into $k$ non-empty blocks and a bijection from the blocks to $Y$ define one onto function, and different pairs give different functions. There are ${n \brace k}$ partitions and $k!$ bijections, so $k!{n \brace k}$ onto functions. For $n = 5$ and $k = 4$: $4! \cdot {5 \brace 4} = 24 \cdot 10 = 240$. The formula of Section 4.2 gives $4^5 - 4 \cdot 3^5 + 6 \cdot 2^5 - 4 \cdot 1 = 1024 - 972 + 192 - 4 = 240$.

**Exercise 4.3-11.** By the first polynomial identity, $k^m = \sum_j {m \brace j}k^{\underline j}$ for every natural number $k$. Sum over $k < n$ and exchange the finite sums: $\sum_{k<n}k^m = \sum_j {m \brace j}\sum_{k<n}k^{\underline j}$. Now $k^{\underline j} = j!\binom kj$, and $\sum_{k<n}\binom kj = \binom{n}{j+1}$ (the sum over the upper index, also valid for $n = 0$). So $\sum_{k<n}k^{\underline j} = j!\binom n{j+1} = n^{\underline{j+1}}/(j+1)$. For $m = 3$ and $n = 5$ the values ${3 \brace j}$ are $0, 1, 3, 1$ for $j = 0, \dots, 3$, and $5^{\underline 2}/2 = 10$, $5^{\underline 3}/3 = 20$, $5^{\underline 4}/4 = 30$. The sum is $10 + 3 \cdot 20 + 30 = 100 = 0 + 1 + 8 + 27 + 64$.
