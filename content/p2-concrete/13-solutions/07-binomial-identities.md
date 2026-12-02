---
title: Solutions to Chapter 7
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 7: Binomial identities

### Section 7.1: Vandermonde's convolution

**Exercise 7.1-1.** The terms with $k = 0, 1, 2$ are $\binom40\binom32 = 3$, $\binom41\binom31 = 12$ and $\binom42\binom30 = 6$, and all other terms are zero. The sum is $21$, and Vandermonde's convolution with $r = 4$, $s = 3$ and $n = 2$ gives $\binom72 = 21$.

**Exercise 7.1-2.** Symmetry puts the sum in the form of a convolution. For the integer $n \ge 0$ and every integer $k$, $\binom{n}{k} = \binom{n}{n-k}$, so
$$\sum_k \binom{m}{k}\binom{n}{k} = \sum_k \binom{m}{k}\binom{n}{n-k} = \binom{m+n}{n},$$
by Vandermonde's convolution with $r = m$ and $s = n$, and $\binom{m+n}{n} = \binom{m+n}{m}$. For a real $s$, use the symmetry on the factor with the integer upper index $n$: $\sum_k \binom{n}{n-k}\binom{s}{k} = \binom{n+s}{n}$, again by the convolution. The symmetry may not be used on $\binom{s}{k}$, because $s$ need not be a nonnegative integer.

**Exercise 7.1-3.** Absorption removes the factor $k$ and reduces the sum to Exercise 2: $k\binom{n}{k} = n\binom{n-1}{k-1}$ for every integer $k$, so $k^2\binom{n}{k}^2 = n^2\binom{n-1}{k-1}^2$, and Exercise 2 with $m = n = n - 1$, after the shift $j = k - 1$, gives
$$\sum_k k^2\binom{n}{k}^2 = n^2\sum_j \binom{n-1}{j}^2 = n^2\binom{2n-2}{n-1}.$$
For $n = 2$ the terms are $1 \cdot 4 + 4 \cdot 1 = 8$ and the formula gives $4\binom21 = 8$. For $n = 3$ the terms are $1 \cdot 9 + 4 \cdot 9 + 9 \cdot 1 = 54$ and the formula gives $9\binom42 = 54$.

**Exercise 7.1-4.** Section 6.4 gives $\binom{1/2}{k} = \frac{(-1)^{k-1}}{4^k(2k-1)}\binom{2k}{k}$ for every integer $k \ge 0$; for $k = 0$ the right side is $\frac{-1}{-1} = 1$. So
$$\binom{1/2}{k}\binom{1/2}{n-k} = \frac{(-1)^n}{4^n}\,\frac{\binom{2k}{k}\binom{2n-2k}{n-k}}{(2k-1)(2n-2k-1)},$$
since $(-1)^{k-1}(-1)^{n-k-1} = (-1)^n$. Sum over $0 \le k \le n$ and use the convolution with $r = s = \frac12$: the left side becomes $\binom1n$. So the sum in the exercise is $(-1)^n4^n\binom1n$. It is $1$ for $n = 0$, $-4$ for $n = 1$ and $0$ for every $n \ge 2$. For $n = 1$ the two terms are $\frac{1 \cdot 2}{(-1)(1)} + \frac{2 \cdot 1}{(1)(-1)} = -4$.

**Exercise 7.1-5.** With $r = m = n = 0$ and $s = 1$ the left side has the one term $\binom00\binom10 = 1$, and the right side is $\binom{2}{1} = 2$. In the proof, $N = 2$ and the right side counts the sets $\{1\}$ and $\{2\}$. For $X = \{1\}$ the element of rank $1$ is $x = 1$, and $k = x - s - 1 = -1$. This value lies outside the range $0 \le k \le r$ of the sum. So the step that fails is the claim $k \ge n - s \ge 0$, which needs $n \ge s$: the set $\{1\}$ is not counted on the left.

**Exercise 7.1-6.** The index $k$ sits in an upper index with a minus sign, so reverse the order of summation; then it runs upward, and the sum is an instance of the negated form. Put $j = n - k$. Then $(-1)^k = (-1)^{n-j}$, $\binom{n}{k} = \binom{n}{j}$ and $\binom{2n-k}{n} = \binom{n+j}{n}$, so the sum is
$$\sum_j \binom{n}{j}\binom{n+j}{n}(-1)^{n-j}.$$
The negated form of Vandermonde's convolution with $r = n$, $s = n$ and the lower index $n$ gives $\binom{n}{n-n} = \binom{n}{0} = 1$.

**Exercise 7.1-7.** Apply the convolution twice. Group the terms by $m = i + j$. For a fixed $m$ the inner sum is $\sum_i \binom{r}{i}\binom{s}{m-i} = \binom{r+s}{m}$ by Vandermonde's convolution. Then the outer sum is $\sum_m \binom{r+s}{m}\binom{t}{n-m} = \binom{r+s+t}{n}$ by the convolution again. Each triple with $i + j + k = n$ appears once, as the term with $m = i + j$ and the given $i$. All sums are finite, because a term is zero unless $i$, $j$ and $k$ are nonnegative.

**Exercise 7.1-8.** The polynomial argument loses its force when one variable has only two values. Take $P(x, y) = y(y - 1) = y^2 - y$. It is not the zero polynomial, and $P(a, 0) = P(a, 1) = 0$ for every $a$. The polynomial argument needs infinite sets $T_1$ and $T_2$; here $T_2 = \{0, 1\}$ is finite, so the lemma does not apply. In its proof, the step in one variable fails: a nonzero polynomial in $y$ can have the two roots $0$ and $1$. For Vandermonde's convolution, the counting proof gives the identity at all pairs of nonnegative integers, and the difference of the two sides is a polynomial in $r$ and $s$. If only one variable ran over an infinite set and the other over a finite set, then a factor such as $s(s-1)$ could hide in the difference, as in $P$, and the identity would not follow for all real $s$.

### Section 7.2: Orthogonality and binomial inversion

**Exercise 7.2-1.** The theorem on derangements gives
$$D_6 = 720\left(1 - 1 + \frac12 - \frac16 + \frac1{24} - \frac1{120} + \frac1{720}\right) = 360 - 120 + 30 - 6 + 1 = 265.$$
The recurrence of Exercise 2 gives $D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$, $D_5 = 44$ and $D_6 = 6 \cdot 44 + 1 = 265$.

**Exercise 7.2-2.** Split off the last term of the sum in the theorem on derangements:
$$D_n = n \cdot (n-1)!\sum_{j=0}^{n-1}\frac{(-1)^j}{j!} + n!\,\frac{(-1)^n}{n!} = nD_{n-1} + (-1)^n.$$

**Exercise 7.2-3.** Sort the derangements $\pi$ of $\{1, \dots, n+1\}$ by the element $i$ with $\pi(i) = n + 1$, and then by whether $\pi(n+1) = i$. Here $i \le n$, so there are $n$ choices for $i$. Fix $i$. If $\pi(n+1) = i$, then $\pi$ swaps $i$ and $n + 1$ and is a derangement of the other $n - 1$ elements; there are $D_{n-1}$ such $\pi$. If $\pi(n+1) = j \ne i$, define $\sigma$ on $\{1, \dots, n\}$ by $\sigma(i) = j$ and $\sigma(a) = \pi(a)$ for $a \ne i$. Then $\sigma$ is a permutation of $\{1, \dots, n\}$ without fixed points, since $\sigma(i) = j \ne i$. Conversely, every derangement $\sigma$ of $\{1, \dots, n\}$ comes from exactly one such $\pi$: put $\pi(i) = n + 1$ and $\pi(n+1) = \sigma(i)$, and $\pi(a) = \sigma(a)$ for the other $a$. So there are $D_n$ such $\pi$. In total $D_{n+1} = n(D_n + D_{n-1})$. Check: $D_4 = 3(2 + 1) = 9$.

**Exercise 7.2-4.** Binomial inversion gives $f(k) = \sum_j \binom{k}{j}(-1)^{k-j}j^3$, which is $\Delta^k x^3$ at $x = 0$ by the difference formula. So $f(0) = 0$, $f(1) = 1$, $f(2) = 8 - 2 = 6$, $f(3) = 27 - 24 + 3 = 6$, and $f(k) = 0$ for $k \ge 4$ by the theorem on the difference of a polynomial. So $n^3 = \binom{n}{1} + 6\binom{n}{2} + 6\binom{n}{3}$. For $n = 2$: $2 + 6 = 8$. For $n = 3$: $3 + 18 + 6 = 27$.

**Exercise 7.2-5.** Each sum is an $r$th difference of a polynomial. The theorem on the difference of a polynomial with $r = 5$ and $p(k) = k^5$ gives $\sum_k \binom5k(-1)^{5-k}k^5 = 5! = 120$. Since $(-1)^k = -(-1)^{5-k}$, the first sum is $-120$. The polynomial $(k^2 + 1)^2$ has degree $4 < 5$, so $\Delta^5$ of it is zero, and the second sum is $0$.

**Exercise 7.2-6.** The function $p(k) = (a + bk)^r$ is a polynomial in $k$ of degree at most $r$, and the coefficient of $k^r$ is $b^r$. The theorem on the difference of a polynomial gives $\sum_k \binom{r}{k}(-1)^{r-k}p(k) = r!\,b^r$. Multiply by $(-1)^r$, and use $(-1)^{r-k}(-1)^r = (-1)^k$: the sum in the exercise is $(-1)^r r!\,b^r = (-b)^r r!$. The value does not depend on $a$.

**Exercise 7.2-7.** A permutation with exactly $j$ fixed points is determined by its set of fixed points, with $\binom{n}{j}$ choices, and by its action on the other $n - j$ elements, which must be a derangement of them, with $D_{n-j}$ choices. So there are $\binom{n}{j}D_{n-j}$ of them. Absorption gives $j\binom{n}{j} = n\binom{n-1}{j-1}$, so with $i = j - 1$
$$\sum_j j\binom{n}{j}D_{n-j} = n\sum_i \binom{n-1}{i}D_{n-1-i} = n \cdot (n-1)! = n!,$$
where the second sum is $(n-1)!$ by the theorem on derangements and the symmetry $\binom{n-1}{i} = \binom{n-1}{n-1-i}$. The left side is the total number of fixed points over all $n!$ permutations. So the average number of fixed points of a permutation is $1$ for every $n \ge 1$.

**Exercise 7.2-8.** The difference $D_n - n!/e$ is an alternating tail of a series. The series gives $n!/e = n!\sum_{j \ge 0}(-1)^j/j!$, so by the theorem on derangements
$$D_n - \frac{n!}{e} = -n!\sum_{j > n}\frac{(-1)^j}{j!} = (-1)^n\left(\frac{1}{n+1} - \frac{1}{(n+1)(n+2)} + \frac{1}{(n+1)(n+2)(n+3)} - \cdots\right).$$
The terms in the parentheses have alternating signs and strictly decrease in absolute value to $0$. Grouping the terms after the first in pairs shows that the value is less than $\frac{1}{n+1}$, and grouping from the first shows that it is positive. So $|D_n - n!/e| < \frac{1}{n+1}$. For $n \ge 1$ the bound is at most $\frac12$, so the integer $D_n$ is the integer nearest to $n!/e$. For $n = 0$ the bound is $1$, and indeed $D_0 = 1$ while $1/e \approx 0.37$ is nearer to $0$.

### Section 7.3: Abel's identity and convolutions

**Exercise 7.3-1.** The definition with $n = 3$ gives $A_3(x, t) = x(x - 3t - 1)(x - 3t - 2)/6$. So $A_3(x, 1) = x(x - 4)(x - 5)/6$ and $A_3(x, -1) = x(x + 2)(x + 1)/6 = \binom{x+2}{3}$. Then $A_3(5, 1) = 0$, because of the factor $x - 5$.

**Exercise 7.3-2.** For $n = 2$ the three terms are $y^2$ for $k = 0$, $2x(y + z)$ for $k = 1$, and $x(x - 2z)$ for $k = 2$. Their sum is $y^2 + 2xy + 2xz + x^2 - 2xz = (x + y)^2$.

**Exercise 7.3-3.** The sequences have length $r + un = 7$, with $n = 2$ terms equal to $1 - u = -2$ and $5$ terms equal to $1$. Each term $1$ raises the partial sums, so only a term $-2$ can spoil them. If the $j$th term $-2$ is at position $p$, then the partial sum there is $(p - j) - 2j = p - 3j$, and it is positive exactly when $p > 3j$. So the first $-2$ is at a position $4$, $5$ or $6$, and the second $-2$ is at position $7$. The good sequences are
$$1, 1, 1, -2, 1, 1, -2, \qquad 1, 1, 1, 1, -2, 1, -2, \qquad 1, 1, 1, 1, 1, -2, -2.$$
There are exactly $3$ of them, and $A_2(1, -3) = \frac{1}{7}\binom72 = 3$.

**Exercise 7.3-4.** The shift $3, -1$ has the partial sums $3, 2$, so it is good. The shift $-1, 3$ starts with $-1$, so it is not good. So exactly $1$ shift is good, but the sum is $2$. The cycle lemma needs $a_i \le 1$ for each $i$, and here $a_1 = 3$. In the proof, the step $s_{p(v)} = v$ uses steps of size at most $1$; with a step $3$ the partial sums skip the values $1$ and $2$ on the way up.

**Exercise 7.3-5.** With $y = 0$ and $z = 1$ Abel's identity becomes
$$\sum_k \binom{n}{k}\,x(x - k)^{k-1}k^{n-k} = x^n,$$
where the term with $k = 0$ is $0^n$, which is $0$ for $n \ge 1$. For $n = 3$ the terms with $k = 1, 2, 3$ are $3x$, $6x(x - 2) = 6x^2 - 12x$ and $x(x - 3)^2 = x^3 - 6x^2 + 9x$. The sum is $x^3$.

**Exercise 7.3-6.** Take $r = s = 1$ and $t = -2$ in the convolution of $A$ and $B$. Then $A_k(1, -2) = C_k$ by the second example after the definition, $B_{n-k}(1, -2) = \binom{1 + 2(n-k)}{n-k}$, and $B_n(2, -2) = \binom{2 + 2n}{n}$. So
$$\sum_k C_k\binom{2n-2k+1}{n-k} = \binom{2n+2}{n}.$$
For $n = 2$ the left side is $1 \cdot 10 + 1 \cdot 3 + 2 \cdot 1 = 15$, and $\binom62 = 15$.

**Exercise 7.3-7.** For $n = 0$, $A_0(0, t) = 1$. For $n \ge 1$ the definition of $A_n(x, t)$ has the factor $x$, so $A_n(0, t) = 0$. So $A_n(0, t) = [n = 0]$. The convolution of $A$ with $s = -r$ gives $\sum_k A_k(r, t)A_{n-k}(-r, t) = A_n(0, t) = [n = 0]$. So the sequences $A_n(r, t)$ and $A_n(-r, t)$ are inverse under convolution.

**Exercise 7.3-8.** Putting a $1$ in front of a balanced sequence makes it good. Let $b$ be a balanced sequence, and let $c$ be the sequence $1$ followed by $b$. The partial sums of $c$ are $1$ plus the partial sums of $b$, together with the first partial sum $1$. So $c$ has positive partial sums exactly when $b$ has nonnegative partial sums. Conversely, a good sequence $c$ starts with $1$, since its first partial sum is positive, and the rest of $c$ is balanced. So the balanced sequences of length $2n$ correspond one to one with the good sequences of length $2n + 1$ with $n + 1$ terms $1$ and $n$ terms $-1$. These are the good sequences with $r = 1$, $u = 2$ and $1 - u = -1$, and their number is $A_n(1, -2) = \frac{1}{2n+1}\binom{2n+1}{n} = C_n$.

**Exercise 7.3-9.** The convolution of $A$ with $r = s = 1$ and $t = -3$ gives
$$\sum_k T_kT_{n-k} = A_n(2, -3) = \frac{2}{3n+2}\binom{3n+2}{n},$$
where the closed form is the factorial form of $A_n$ for $x - nt = 3n + 2 \ne 0$. The first values are $T_0 = 1$, $T_1 = 1$, $T_2 = 3$ and $T_3 = 12$. For $n = 3$ the left side is $12 + 3 + 3 + 12 = 30$, and $\frac{2}{11}\binom{11}{3} = \frac{2 \cdot 165}{11} = 30$.

### Section 7.4: Multinomials, partial sums and q-binomials

**Exercise 7.4-1.** COMMITTEE has $9$ letters: C, O, I once each, and M, T, E twice each. By the theorem on words with given letters the number of words is
$$\binom{9}{1, 1, 1, 2, 2, 2} = \frac{9!}{2!\,2!\,2!} = \frac{362880}{8} = 45360.$$

**Exercise 7.4-2.** The multinomial theorem with $x_1 = 2x$, $x_2 = -y$ and $x_3 = z$ gives the term $\binom{9}{2, 3, 4}(2x)^2(-y)^3z^4$. Here $\binom{9}{2, 3, 4} = \frac{362880}{2 \cdot 6 \cdot 24} = 1260$, so the coefficient is $1260 \cdot 4 \cdot (-1) = -5040$.

**Exercise 7.4-3.** Put $x_1 = \cdots = x_m = 1$ in the multinomial theorem. The left side is $m^n$, and the right side is the sum of all $\binom{n}{k_1, \dots, k_m}$ with $k_1 + \cdots + k_m = n$. A count gives the same result: both sides count the words of length $n$ over an alphabet of $m$ letters, the right side sorted by the number of times each letter occurs.

**Exercise 7.4-4.** Count the words of length $n$ with $k_i$ letters $i$ by their last letter. If the last letter is $i$, then $k_i \ge 1$, and the first $n - 1$ letters form a word with $k_i - 1$ letters $i$ and $k_j$ letters $j$ for $j \ne i$. There are $\binom{n-1}{k_1, \dots, k_i - 1, \dots, k_m}$ such words. Sum over the $i$ with $k_i \ge 1$. The algebra gives the same: $\frac{(n-1)!}{k_1! \cdots (k_i - 1)! \cdots k_m!} = \frac{k_i}{n}\binom{n}{k_1, \dots, k_m}$, and the $k_i$ add up to $n$.

**Exercise 7.4-5.** Use induction on $n$. Negation of the upper index gives $\binom{-3}{k} = (-1)^k\binom{k+2}{2}$. For $n = 0$ both sides are $1$. For the step it is enough to show that the difference of the right sides for $n$ and $n - 1$ is the term $(-1)^n\binom{n+2}{2}$, that is,
$$\left\lfloor\frac{(n+2)^2}{4}\right\rfloor + \left\lfloor\frac{(n+1)^2}{4}\right\rfloor = \frac{(n+2)(n+1)}{2}.$$
Let $m = n + 2$. If $m = 2a$, the left side is $a^2 + (a^2 - a) = a(2a - 1) = m(m-1)/2$. If $m = 2a + 1$, the left side is $(a^2 + a) + a^2 = a(2a + 1) = m(m-1)/2$. In both cases the identity holds. The values for $n = 0, \dots, 4$ are $1, -2, 4, -6, 9$.

**Exercise 7.4-6.** Write $k = (k - \frac{2n+1}{2}) + \frac{2n+1}{2}$. The theorem with a linear factor with $m = 2n + 1$ gives
$$\sum_{k \le n}\binom{2n+1}{k}\Bigl(k - \frac{2n+1}{2}\Bigr) = -\frac{2n+1}{2}\binom{2n}{n}.$$
The corollary on half of an odd row gives $\sum_{k \le n}\binom{2n+1}{k} = 4^n$. Add $\frac{2n+1}{2}4^n$ to both sides:
$$\sum_{k=0}^{n}k\binom{2n+1}{k} = \frac{2n+1}{2}\left(4^n - \binom{2n}{n}\right).$$
For $n = 1$ the sum is $3$, and the formula gives $\frac32(4 - 2) = 3$. For $n = 2$ the sum is $5 + 20 = 25$, and the formula gives $\frac52(16 - 6) = 25$.

**Exercise 7.4-7.** The first $q$-Pascal rule gives $\binom52_q = \binom41_q + q^2\binom42_q$. Here $\binom41_q = 1 + q + q^2 + q^3$ and $\binom42_q = 1 + q + 2q^2 + q^3 + q^4$, so
$$\binom52_q = 1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6.$$
At $q = 1$ the coefficients add up to $10 = \binom52$.

**Exercise 7.4-8.** By the theorem on subset sums, the coefficient of $q^j$ in $\binom{n}{k}_q$ is the number of $k$-element subsets $S$ of $\{1, \dots, n\}$ with the sum $j + \binom{k+1}{2}$. The map $s \mapsto n + 1 - s$ is a one to one map of the $k$-element subsets onto themselves, and it sends a sum $\sigma$ to $k(n+1) - \sigma$. With $\sigma = j + \binom{k+1}{2}$ the new sum is $k(n+1) - j - \frac{k(k+1)}{2} = (k(n-k) - j) + \binom{k+1}{2}$. So the coefficients of $q^j$ and of $q^{k(n-k)-j}$ are equal. The largest sum is $k(n+1) - \binom{k+1}{2}$, so the degree of $\binom{n}{k}_q$ is $k(n-k)$, and the equality of these coefficients is the identity $q^{k(n-k)}\binom{n}{k}_{1/q} = \binom{n}{k}_q$. The definition gives a direct check: $1 - q^{-a} = -q^{-a}(1 - q^a)$, and the exponents in the numerator minus those in the denominator add up to $(kn - \binom{k}{2}) - \binom{k+1}{2} = k(n-k)$, while the $k$ signs above and below cancel.

**Exercise 7.4-9.** First way: the theorem of Section 7.4 with $b = -n$ and $c = 1$ gives
$$F(-n, -n; 1; 1) = \frac{(n+1)^{\overline{n}}}{1^{\overline{n}}} = \frac{(n+1)(n+2)\cdots(2n)}{n!} = \binom{2n}{n}.$$
Second way: $(-n)^{\overline{k}} = (-n)(-n+1)\cdots(-n+k-1) = (-1)^kn^{\underline{k}}$ and $1^{\overline{k}} = k!$. So the term with index $k$ is $\frac{(n^{\underline{k}})^2}{k!\,k!} = \binom{n}{k}^2$, and the corollary on the sum of squares of a row in Section 7.1 gives $\sum_k \binom{n}{k}^2 = \binom{2n}{n}$.
