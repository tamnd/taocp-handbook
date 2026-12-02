---
title: Solutions to Chapter 2
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 2: The perturbation method and recurrences

### Section 2.1: Sums and recurrences

**Exercise 2.1-1.** The recurrence is the first example of the repertoire method with $\alpha = 1$, $\beta = 1$ and $\gamma = 2$. There $A(n) = 1$, $B(n) = n$ and $C(n) = n(n+1)/2$, so $R_n = 1 + n + n(n+1) = n^2 + 2n + 1 = (n+1)^2$. Indeed $R_1 = 1 + 3 = 4$ and $R_2 = 4 + 5 = 9$.

**Exercise 2.1-2.** The solution is $R_n = \alpha A(n) + \beta B(n) + \gamma C(n)$, and three easy sequences fix the three functions. The sequence $3^n$ solves the recurrence for $(1, 0, 0)$, so $A(n) = 3^n$. The constant sequence $1$ needs $1 = 3 + \beta$, so it solves the recurrence for $(1, -2, 0)$, and $A(n) - 2B(n) = 1$, so $B(n) = (3^n - 1)/2$. The sequence $n$ needs $\alpha = 0$ and $n = 3(n - 1) + \beta + \gamma n$, that is, $0 = (2 + \gamma) n + \beta - 3$. So it solves the recurrence for $(0, 3, -2)$, and $3B(n) - 2C(n) = n$. Hence $C(n) = \frac{3B(n) - n}{2} = \frac{3^{n+1} - 3 - 2n}{4}$. At $n = 1$ the recurrence gives $R_1 = 3\alpha + \beta + \gamma$, and $A(1) = 3$, $B(1) = 1$, $C(1) = (9 - 3 - 2)/4 = 1$ agree.

**Exercise 2.1-3.** Here $r_n = 3$, $d_n = 2$ and $P_n = 3^n$, so $T_n = 3^n \bigl(5 + 2 \sum_{k=1}^{n} 3^{-k}\bigr)$. The geometric sum gives $\sum_{k=1}^{n} 3^{-k} = \frac{1 - 3^{-n}}{2}$, so $T_n = 3^n (5 + 1 - 3^{-n}) = 6 \cdot 3^n - 1$. Indeed $T_0 = 5$ and $T_1 = 17 = 3 \cdot 5 + 2$.

**Exercise 2.1-4.** Divide by $n$: $T_n = \frac{n+1}{n} T_{n-1} + 1$. So $r_n = \frac{n+1}{n}$, $d_n = 1$, and $P_n = \prod_{k=1}^{n} \frac{k+1}{k} = n + 1$, a telescoping product. The summation factor gives
$$T_n = (n+1) \sum_{k=1}^{n} \frac{1}{k+1} = (n+1) (H_{n+1} - 1).$$
For $n = 1$ the rule gives $T_1 = 2 \cdot 0 + 1 = 1$, and the formula gives $2 \cdot \frac12 = 1$; for $n = 2$ the rule gives $2T_2 = 3 + 2 = 5$, and the formula gives $T_2 = 3(\frac12 + \frac13) = \frac52$.

**Exercise 2.1-5.** The solution is the product $D_n = \prod_{k=1}^{n} (2k - 1)$ of the odd numbers up to $2n - 1$; this is the summation factor theorem with $d_n = 0$. To reach $(2n)!$, split it into even and odd factors with the change of the domain of Section 1.2: $(2n)! = \prod_{k=1}^{n} (2k) \cdot \prod_{k=1}^{n} (2k - 1) = 2^n n! \cdot D_n$. Divide by $2^n n!$. For $n = 3$, $D_3 = 1 \cdot 3 \cdot 5 = 15 = 720/48$.

**Exercise 2.1-6.** By the theorem on the termial, $8 \cdot n? + 1 = 4n(n+1) + 1 = 4n^2 + 4n + 1 = (2n+1)^2$, and $n? + (n-1)? = \frac{n(n+1) + (n-1)n}{2} = \frac{2n^2}{2} = n^2$. The first identity shows that an integer $t \ge 0$ is a triangular number exactly when $8t + 1$ is an odd square, since $8t + 1 = (2n+1)^2$ gives $t = n(n+1)/2 = n?$. The second says that two consecutive triangles make a square.

**Exercise 2.1-7.** Subtracting the recurrence for $n - 1$ removes the sum. Multiply by $n$: $n T_n = n^2 + \sum_{k=0}^{n-1} T_k$. For $n \ge 2$ subtract the same equation for $n - 1$: $n T_n - (n-1) T_{n-1} = n^2 - (n-1)^2 + T_{n-1} = 2n - 1 + T_{n-1}$. So $n T_n = n T_{n-1} + 2n - 1$, and $T_n = T_{n-1} + 2 - \frac1n$. For $n = 1$ the rule gives $T_1 = 1 = T_0 + 2 - 1$, so the same equation holds. The proposition on sums gives $T_n = \sum_{k=1}^{n} (2 - \frac1k) = 2n - H_n$. Indeed $T_2 = 2 + \frac12 (0 + 1) = \frac52 = 4 - \frac32$.

**Exercise 2.1-8.** Here $r_n = 2$, $d_n = n$ and $P_n = 2^n$, so $T_n = 2^n \sum_{k=1}^{n} \frac{k}{2^k}$. The example with halves of Section 2.2 gives $\sum_{k=0}^{n} \frac{k}{2^k} = 2 - \frac{n+2}{2^n}$, and the term $k = 0$ is $0$. So $T_n = 2^{n+1} - n - 2$. This is $C(n)$ of the second example of the repertoire method, as it must be: the recurrence is its case $\alpha = \beta = 0$, $\gamma = 1$.

**Exercise 2.1-9.** Write $n!$ forwards and backwards and multiply. By the reflection $k \mapsto n + 1 - k$ of Section 1.2, $n! = \prod_{k=1}^{n} (n + 1 - k)$. The law for products gives $(n!)^2 = \prod_{k=1}^{n} k (n + 1 - k)$. For each $k$,
$$\Bigl(\frac{n+1}{2}\Bigr)^2 - k(n + 1 - k) = \Bigl(\frac{n+1}{2} - k\Bigr)^2 \ge 0.$$
So each factor is at most $\bigl(\frac{n+1}{2}\bigr)^2$, all factors are positive, and $(n!)^2 \le \bigl(\frac{n+1}{2}\bigr)^{2n}$. Take square roots. Equality holds only for $n = 1$: for $n \ge 2$ the factor with $k = 1$ is $n$, and $\bigl(\frac{n+1}{2}\bigr)^2 - n = \bigl(\frac{n-1}{2}\bigr)^2 > 0$.

**Exercise 2.1-10.** One more parameter needs one more sequence. The theorem on linearity extends to four parameters with the same proof: $R_n = \alpha A(n) + \beta B(n) + \gamma C(n) + \delta D(n)$. The sequence $1$ solves the recurrence for $(1, 0, 0, 0)$, so $A(n) = 1$. The sequence $n$ solves it for $(0, 1, 0, 0)$, so $B(n) = n$. The sequence $n^2$ needs $n^2 - (n-1)^2 = 2n - 1$, so it solves it for $(0, -1, 2, 0)$, and $C(n) = \frac{n^2 + n}{2}$. The sequence $n^3$ needs $n^3 - (n-1)^3 = 3n^2 - 3n + 1$, so it solves it for $(0, 1, -3, 3)$, and $B(n) - 3C(n) + 3D(n) = n^3$. So
$$D(n) = \frac{n^3 - n + \frac32 (n^2 + n)}{3} = \frac{2n^3 + 3n^2 + n}{6}.$$
The sum $\sum_{k=1}^{n} k^2$ solves the recurrence for $(0, 0, 0, 1)$, so it equals $D(n) = \frac{n(n+1)(2n+1)}{6}$.

### Section 2.2: The perturbation method

**Exercise 2.2-1.** The geometric sum with $a = 1$ and $x = 3$ gives $\frac{1 - 3^{n+1}}{1 - 3} = \frac{3^{n+1} - 1}{2}$. For $n = 2$, $1 + 3 + 9 = 13 = (27 - 1)/2$.

**Exercise 2.2-2.** The theorem on $\sum k x^k$ with $x = 3$ gives $(1 - x)^2 = 4$ and the numerator is $3 - (n+1) 3^{n+1} + n \cdot 3^{n+2} = 3 + 3^{n+1} (3n - n - 1) = 3 + (2n - 1) 3^{n+1}$. So the sum is $\frac{(2n-1) 3^{n+1} + 3}{4}$. For $n = 3$ the sum is $3 + 18 + 81 = 102$, and $\frac{5 \cdot 81 + 3}{4} = 102$.

**Exercise 2.2-3.** The same theorem with $x = -1$ gives $(1 - x)^2 = 4$ and the numerator is $-1 - (n+1)(-1)^{n+1} + n(-1)^{n+2} = -1 + (n+1)(-1)^n + n(-1)^n = (2n+1)(-1)^n - 1$. For $n = 3$ the sum is $0 - 1 + 2 - 3 = -2$, and $\frac{7 \cdot (-1) - 1}{4} = -2$.

**Exercise 2.2-4.** Perturbing $\sum k^2 x^k$ brings in $\sum k x^k$ and $\sum x^k$. Let $S = \sum_{k=0}^{n} k^2 x^k$, $K = \sum_{k=0}^{n} k x^k$ and $G = \sum_{k=0}^{n} x^k$. Since $(k + 1)^2 x^{k+1} = x \cdot k^2 x^k + 2x \cdot k x^k + x \cdot x^k$, the perturbation identity gives
$$S + (n+1)^2 x^{n+1} = 0 + x S + 2x K + x G.$$
So $(1 - x) S = 2xK + xG - (n+1)^2 x^{n+1}$. Multiply by $(1 - x)^2$ and insert the closed forms of $K$ and $G$:
$$(1 - x)^3 S = 2x\bigl(x - (n+1) x^{n+1} + n x^{n+2}\bigr) + x (1 - x^{n+1})(1 - x) - (n+1)^2 x^{n+1} (1 - x)^2.$$
Collect powers of $x$. The terms $x$ and $x^2$ have coefficients $1$ and $2 - 1 = 1$. The term $x^{n+1}$ has coefficient $-(n+1)^2$. The term $x^{n+2}$ has $-2(n+1) - 1 + 2(n+1)^2 = 2n^2 + 2n - 1$. The term $x^{n+3}$ has $2n + 1 - (n+1)^2 = -n^2$. So the right side is $x\bigl(1 + x - (n+1)^2 x^n + (2n^2 + 2n - 1) x^{n+1} - n^2 x^{n+2}\bigr)$, as claimed. For $x = 2$ and $n = 2$ the sum is $2 + 16 = 18$, and the formula gives $\frac{2(1 + 2 - 36 + 88 - 64)}{-1} = 18$.

**Exercise 2.2-5.** Since $(2k - 1)^2 = 4k^2 - 4k + 1$, the sum of two families gives
$$\sum_{k=1}^{n} (2k-1)^2 = \frac{2n(n+1)(2n+1)}{3} - 2n(n+1) + n = \frac{n\bigl(2(n+1)(2n+1) - 6(n+1) + 3\bigr)}{3} = \frac{n(4n^2 - 1)}{3},$$
and $4n^2 - 1 = (2n - 1)(2n + 1)$. For $n = 3$, $1 + 9 + 25 = 35 = 3 \cdot 5 \cdot 7 / 3$.

**Exercise 2.2-6.** The proposition on power sums with $m = 4$ gives $(n+1)^5 = S_0 + 5 S_1 + 10 S_2 + 10 S_3 + 5 S_4$, where $S_j = S_j(n)$. Insert $S_0 = n + 1$, $S_1 = \frac{n(n+1)}{2}$, $S_2 = \frac{n(n+1)(2n+1)}{6}$ and $S_3 = \frac{n^2(n+1)^2}{4}$. Since $(n+1)^5 - (n+1) = (n+1) n (n+2)(n^2 + 2n + 2)$, every term has the factor $n(n+1)$, and
$$5 S_4 = n(n+1) \Bigl(n^3 + 4n^2 + 6n + 4 - \frac52 - \frac{5(2n+1)}{3} - \frac{5n(n+1)}{2}\Bigr) = n(n+1) \frac{6n^3 + 9n^2 + n - 1}{6}.$$
Finally $6n^3 + 9n^2 + n - 1 = (2n + 1)(3n^2 + 3n - 1)$, so $S_4 = \frac{n(n+1)(2n+1)(3n^2 + 3n - 1)}{30}$. For $n = 3$, $1 + 16 + 81 = 98$, and $\frac{3 \cdot 4 \cdot 7 \cdot 35}{30} = 98$.

**Exercise 2.2-7.** For $n = 0$ both sides are $0$. Assume $\sum_{k=0}^{n} k^3 = (n?)^2$. Then $\sum_{k=0}^{n+1} k^3 = (n?)^2 + (n+1)^3$, and the claim for $n + 1$ is $((n+1)?)^2 - (n?)^2 = (n+1)^3$. The left side is $\bigl((n+1)? - n?\bigr)\bigl((n+1)? + n?\bigr) = (n + 1) \cdot (n+1)^2$, by the recurrence of the termial and by Exercise 2.1-6.

**Exercise 2.2-8.** For $|x| < 1$, $x \ne 1$, so the theorem on $\sum k x^k$ gives the partial sums
$$\sum_{k=0}^{n} k x^k = \frac{x}{(1-x)^2} - \frac{(n+1) x^{n+1} - n x^{n+2}}{(1-x)^2}.$$
It is enough to prove $n |x|^n \to 0$, since then both $(n+1) x^{n+1}$ and $n x^{n+2}$ tend to $0$. For $x = 0$ this is clear. Otherwise write $|x| = \frac{1}{1 + h}$ with $h > 0$. For $n \ge 2$ the binomial theorem gives $(1 + h)^n \ge \binom{n}{2} h^2 = \frac{n(n-1)}{2} h^2$, so $n |x|^n \le \frac{2}{(n - 1) h^2} \to 0$. So the partial sums tend to $\frac{x}{(1-x)^2}$. The terms with negative index are $0$, so this limit is the infinite sum of Section 1.1.

**Exercise 2.2-9.** Perturbing $\sum H_k$ cancels itself, but perturbing $\sum k H_k$ brings in $\sum H_k$. Let $S = \sum_{k=0}^{n} H_k$. Since $H_{k+1} = H_k + \frac{1}{k+1}$, the perturbation identity gives $S + H_{n+1} = H_0 + \sum_{k=0}^{n} H_k + \sum_{k=0}^{n} \frac{1}{k+1} = S + H_{n+1}$, which holds for every $S$ and so tells nothing. Now let $T = \sum_{k=0}^{n} k H_k$. Since $(k+1) H_{k+1} = (k+1) H_k + 1 = k H_k + H_k + 1$, the perturbation identity gives
$$T + (n+1) H_{n+1} = 0 + T + S + (n + 1).$$
So $S = (n+1) H_{n+1} - (n+1) = (n+1) H_n + 1 - (n+1) = (n+1) H_n - n$. For $n = 1$, $H_1 + H_2 = 1 + \frac32 = \frac52$, and $3 \cdot \frac32 - 2 = \frac52$.

**Exercise 2.2-10.** The first claim is the distributive law. By the distributive law, $M_n = \bigl(\sum_{i=1}^{n} i\bigr)\bigl(\sum_{j=1}^{n} j\bigr) = (n?)^2$. Split the square by the value $k = \max(i, j)$, with the change of the domain of Section 1.2. The pairs with $\max(i, j) = k$ are $(k, k)$, the pairs $(i, k)$ with $i < k$ and the pairs $(k, j)$ with $j < k$. Their products add up to
$$k^2 + 2k \sum_{i=1}^{k-1} i = k^2 + 2k \cdot \frac{(k-1)k}{2} = k^2 + k^3 - k^2 = k^3.$$
So $(n?)^2 = M_n = \sum_{k=1}^{n} k^3$.

### Section 2.3: Linear recurrences with constant coefficients

**Exercise 2.3-1.** Here $\chi(z) = z^2 - 5z + 6 = (z - 3)(z - 2)$, with $r = 3$ and $s = 2$. The theorem for two distinct roots gives $A = \frac{1 - 0}{1} = 1$ and $B = \frac{0 - 1}{1} = -1$. So $x_n = 3^n - 2^n$. Indeed $x_2 = 5 = 9 - 4$.

**Exercise 2.3-2.** Here $\chi(z) = (z - 2)^2$, with the double root $r = 2$. The theorem for a double root gives $A = 1$ and $B = 4/2 - 1 = 1$, so $x_n = (n + 1) 2^n$. Indeed $x_2 = 16 - 4 = 12 = 3 \cdot 4$.

**Exercise 2.3-3.** The Lucas numbers satisfy the Fibonacci rule, whose roots are $r = \phi$ and $s = \hat\phi$, with $r - s = \sqrt5$, and the theorem gives $A = \frac{1 - 2\hat\phi}{\sqrt5}$ and $B = \frac{2\phi - 1}{\sqrt5}$. Since $2\phi - 1 = \sqrt5$ and $1 - 2\hat\phi = \sqrt5$, both are $1$, and $L_n = \phi^n + \hat\phi^n$. For the second claim, the sequence $y_n = F_{n-1} + F_{n+1}$ for $n \ge 1$ satisfies the Fibonacci rule for $n \ge 3$, as a sum of two shifted solutions. Its first values are $y_1 = F_0 + F_2 = 1 = L_1$ and $y_2 = F_1 + F_3 = 3 = L_2$. By uniqueness, applied to the sequences that start at index $1$, $y_n = L_n$ for all $n \ge 1$.

**Exercise 2.3-4.** Adding $1$ turns the rule into the Fibonacci rule. The sequence $B_n = A_n + 1$ satisfies $B_n = B_{n-1} + B_{n-2}$, since $A_n + 1 = (A_{n-1} + 1) + (A_{n-2} + 1)$. Its initial values are $B_0 = B_1 = 1 = F_1 = F_2$. So $B_n = F_{n+1}$ by uniqueness, and $A_n = F_{n+1} - 1$. The number $A_n$ counts the additions that the program does: a call with $n \le 1$ does no addition, and a call with $n \ge 2$ does one addition plus those of its two calls. This agrees with the proposition on calls: the calls with $n \ge 2$ are the internal nodes of a binary tree with $C_n$ nodes, so their number is $(C_n - 1)/2 = F_{n+1} - 1$.

**Exercise 2.3-5.** The Fibonacci rule gives $F_k = F_{k+2} - F_{k+1}$ for $k \ge 0$, and the telescoping sum of Section 1.2 gives $\sum_{k=0}^{n} F_k = \sum_{k=0}^{n} (F_{k+2} - F_{k+1}) = F_{n+2} - F_1 = F_{n+2} - 1$.

**Exercise 2.3-6.** A constant particular solution removes the term $3$. Here $\chi(z) = z^2 - z - 2 = (z - 2)(z + 1)$. Since $\chi(1) = -2 \ne 0$, try a constant $p$: $p = p + 2p + 3$ gives $p = -\frac32$. By the proposition on particular and homogeneous parts, $y_n = x_n + \frac32$ satisfies the homogeneous rule, with $y_0 = y_1 = \frac32$. The theorem on two distinct roots with $r = 2$, $s = -1$ gives $A = \frac{3/2 + 3/2}{3} = 1$ and $B = \frac{3 - 3/2}{3} = \frac12$. So $x_n = 2^n + \frac{(-1)^n}{2} - \frac32$. Indeed $x_2 = 3$ and $4 + \frac12 - \frac32 = 3$; $x_3 = 3 + 0 + 3 = 6$ and $8 - \frac12 - \frac32 = 6$.

**Exercise 2.3-7.** Induct, multiplying by $\phi$ and using $\phi^2 = \phi + 1$. For $n = 1$, $\phi = F_1 \phi + F_0$. If $\phi^n = F_n \phi + F_{n-1}$, then with $\phi^2 = \phi + 1$,
$$\phi^{n+1} = F_n \phi^2 + F_{n-1} \phi = F_n (\phi + 1) + F_{n-1} \phi = (F_n + F_{n-1}) \phi + F_n = F_{n+1} \phi + F_n.$$
The proof uses only $\phi^2 = \phi + 1$, which $\hat\phi$ also satisfies. Subtract the two identities: $\phi^n - \hat\phi^n = F_n (\phi - \hat\phi) = F_n \sqrt5$, which is Binet's formula for $n \ge 1$; for $n = 0$ both sides are $0$. Finally $\phi^{10} = 55\phi + 34 = 55 \cdot 1.6180340 + 34 = 122.992$, to three decimals.

**Exercise 2.3-8.** The roots are complex, and their polar form turns the solution into a sine. Here $\chi(z) = z^2 - 2z + 2$, with the roots $r = 1 + i$ and $s = 1 - i$, and $r - s = 2i$. The theorem on two distinct roots holds for complex roots with the same proof, and gives $A = \frac{1}{2i}$, $B = -\frac{1}{2i}$. So $x_n = \frac{(1+i)^n - (1-i)^n}{2i}$. Write $1 \pm i = \sqrt2\, e^{\pm i\pi/4}$. Then $(1 + i)^n - (1 - i)^n = 2^{n/2} (e^{in\pi/4} - e^{-in\pi/4}) = 2^{n/2} \cdot 2i \sin(n\pi/4)$, and $x_n = 2^{n/2} \sin(n\pi/4)$. Indeed $x_2 = 2$ and $2 \sin(\pi/2) = 2$; $x_4 = 2x_3 - 2x_2 = 4 - 4 = 0$ and $\sin \pi = 0$.

**Exercise 2.3-9.** Squaring a Lucas number of even index gives the Lucas number of twice the index, plus $2$. By Exercise 2.3-3 and $\phi \hat\phi = -1$,
$$L_m^2 = (\phi^m + \hat\phi^m)^2 = \phi^{2m} + \hat\phi^{2m} + 2(\phi\hat\phi)^m = L_{2m} + 2(-1)^m.$$
So $L_{2m} = L_m^2 - 2$ for even $m$. Prove $y_k = L_{2^{k+1}}$ by induction on $k$. For $k = 0$, $y_0 = 3 = L_2$. If $y_k = L_{2^{k+1}}$, then $y_{k+1} = L_{2^{k+1}}^2 - 2 = L_{2^{k+2}}$, since $m = 2^{k+1}$ is even. Indeed $y_1 = 7 = L_4$ and $y_2 = 47 = L_8$.

**Exercise 2.3-10.** The quantity $D_n = x_{n+1} x_{n-1} - x_n^2$, for $n \ge 1$, is multiplied by $-q$ at every step. Use the rule for $x_{n+2}$ and for $x_{n+1}$:
$$D_{n+1} = x_{n+2} x_n - x_{n+1}^2 = (p x_{n+1} + q x_n) x_n - x_{n+1} (p x_n + q x_{n-1}) = q x_n^2 - q x_{n+1} x_{n-1} = -q D_n.$$
So $D_n = (-q)^{n-1} D_1$ by induction, and $D_1 = x_2 x_0 - x_1^2$. For the Fibonacci numbers $q = 1$ and $D_1 = F_2 F_0 - F_1^2 = -1$, so $F_{n+1} F_{n-1} - F_n^2 = (-1)^{n-1} (-1) = (-1)^n$.
