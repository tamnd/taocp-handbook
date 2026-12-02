---
title: Solutions to Chapter 6
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 6: Binomial coefficients

### Section 6.1: Permutations and factorials

**Exercise 6.1-1.** An award without repeats is a $3$-arrangement of the $10$ people, so there are $10^{\underline{3}} = 10 \cdot 9 \cdot 8 = 720$ awards. If one person may get several prizes, each prize goes to any of the $10$ people independently, and there are $10^3 = 1000$ awards. The difference, $280$, counts the awards in which some person gets at least two prizes.

**Exercise 6.1-2.** A word of four different letters is a $4$-arrangement of the $26$ letters. There are $26^{\underline{4}} = 26 \cdot 25 \cdot 24 \cdot 23 = 358800$ such words.

**Exercise 6.1-3.** The summand is a difference of factorials, so the sum telescopes. By the recurrence, $(n + 1)! - n! = (n + 1)\,n! - n! = n \cdot n!$. So $k \cdot k! = (k + 1)! - k!$ for each $k \ge 0$, and
$$\sum_{k=0}^{n-1} k \cdot k! = \sum_{k=0}^{n-1} \big( (k + 1)! - k! \big) = n! - 0! = n! - 1.$$
Check for $n = 4$: $0 + 1 + 4 + 18 = 23 = 24 - 1$. For $n = 10$ the sum is $3628799$.

**Exercise 6.1-4.** The values $n! = 1, 2, 6, 24$ and $2^n = 2, 4, 8, 16$ for $n = 1, 2, 3, 4$ show that $n! > 2^n$ first holds at $n = 4$. If $n! > 2^n$ for some $n \ge 4$, then $(n + 1)! = (n + 1)\,n! > 2 \cdot 2^n = 2^{n+1}$, since $n + 1 > 2$. So the inequality holds for all $n \ge 4$. For base $3$: $6! = 720 < 729 = 3^6$, but $7! = 5040 > 2187 = 3^7$, and the smaller cases fail too ($n! \le 3^n$ for $1 \le n \le 6$). The same step works with the factor $n + 1 \ge 8 > 3$, so $n! > 3^n$ holds exactly for $n \ge 7$.

**Exercise 6.1-5.** Separate the even and odd factors of $(2n)!$:
$$(2n)! = (2 \cdot 4 \cdots 2n) \cdot (1 \cdot 3 \cdots (2n - 1)) = 2^n\,n! \cdot (1 \cdot 3 \cdots (2n - 1)).$$
The even factors are $2 \cdot 1, 2 \cdot 2, \dots, 2 \cdot n$, with product $2^n n!$. Divide by $n!$: $(2n)!/n! = 2^n \cdot 1 \cdot 3 \cdots (2n - 1)$, a multiple of $2^n$, and the quotient by $2^n$ is the product of the first $n$ odd numbers. For $n = 3$: $720/6 = 120 = 8 \cdot 15$.

**Exercise 6.1-6.** Swapping the entries $1$ and $2$ pairs off the permutations. Let $A$ be the set of permutations in which $1$ comes before $2$, and $B$ the set in which $2$ comes before $1$. Each permutation is in exactly one of $A$ and $B$. The swap sends $A$ to $B$ and $B$ to $A$, and it is its own inverse. So $|A| = |B|$, and $|A| = n!/2$. For $n = 5$ this gives $60$, as enumeration confirms.

**Exercise 6.1-7.** The bounds of the theorem trap $n!$ between simple functions of $n$. The lower bound gives $n^{n/2} \le n!$, and the logarithm is increasing, so $\tfrac{n}{2}\lg n \le \lg n!$. For the second part, the upper bound $n! \le ((n + 1)/2)^n$ shows that $n! \le 10^{100}$ while $n \log_{10}((n + 1)/2) \le 100$, which holds for all $n \le 65$. The lower bound $n! \ge n^{n/2}$ shows that $n! > 10^{100}$ when $\tfrac{n}{2}\log_{10} n > 100$, which holds for $n \ge 101$. So the answer lies between $66$ and $101$. Direct computation gives $69! \approx 1.71 \cdot 10^{98}$ and $70! \approx 1.20 \cdot 10^{100}$, so the least $n$ is $70$.

### Section 6.2: Combinations and the definition of the binomial coefficient

**Exercise 6.2-1.** $\binom{10}{3} = 10 \cdot 9 \cdot 8/6 = 120$ and $\binom{10}{7} = 10 \cdot 9 \cdots 4/5040 = 604800/5040 = 120$, as symmetry predicts. $\binom{-3}{2} = (-3)(-4)/2 = 6$. $\binom{5/2}{3} = \tfrac52 \cdot \tfrac32 \cdot \tfrac12/6 = \tfrac{15}{8}/6 = \tfrac{5}{16}$.

**Exercise 6.2-2.** Choose the suit in $4$ ways, then $5$ of its $13$ cards in $\binom{13}{5} = 1287$ ways. That gives $4 \cdot 1287 = 5148$ hands. (This count includes the hands whose five cards are also consecutive in rank.)

**Exercise 6.2-3.** By the factorial form,
$$\frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n!}{(k + 1)!\,(n - k - 1)!} \cdot \frac{k!\,(n - k)!}{n!} = \frac{n - k}{k + 1}.$$
The ratio is greater than $1$ when $n - k > k + 1$, that is $k < (n - 1)/2$; it equals $1$ when $k = (n - 1)/2$; and it is less than $1$ when $k > (n - 1)/2$. So the row increases strictly up to $k = \lfloor n/2 \rfloor$ and then decreases strictly, with one tie between $k = (n - 1)/2$ and $k + 1 = (n + 1)/2$ when $n$ is odd. The largest entry is $\binom{n}{\lfloor n/2 \rfloor}$, which equals $\binom{n}{\lceil n/2 \rceil}$. Row $10$ has its largest entry $\binom{10}{5} = 252$; row $9$ has the two largest entries $\binom{9}{4} = \binom{9}{5} = 126$.

**Exercise 6.2-4.** A path through $(3, 2)$ splits there into two paths, which can be chosen independently. The first goes from $(0, 0)$ to $(3, 2)$ in $5$ steps, $2$ of them up, so there are $\binom{5}{2} = 10$ choices. The second goes from $(3, 2)$ to $(6, 4)$, $3$ steps right and $2$ up, again $\binom{5}{2} = 10$ choices. The product is $100$, which is less than half of all $210$ paths.

**Exercise 6.2-5.** Multiply out $\binom{r}{4} = r(r - 1)(r - 2)(r - 3)/24$: $r(r - 1) = r^2 - r$ and $(r - 2)(r - 3) = r^2 - 5r + 6$, so the product is $r^4 - 6r^3 + 11r^2 - 6r$, and
$$\binom{r}{4} = \frac{r^4 - 6r^3 + 11r^2 - 6r}{24}.$$
At $r = 4$: $(256 - 384 + 176 - 24)/24 = 1$. At $r = 5$: $(625 - 750 + 275 - 30)/24 = 5$. At $r = -1$: $(1 + 6 + 11 + 6)/24 = 1$, which agrees with $\binom{-1}{4} = (-1)^4 = 1$.

**Exercise 6.2-6.** The numerator is a product, and a product vanishes only through a zero factor. For $k \ge 0$, $\binom{r}{k} = r(r - 1) \cdots (r - k + 1)/k!$, and $k! \ne 0$. The factor $r - j$ is $0$ if and only if $r = j$, for $0 \le j \le k - 1$. So $\binom{r}{k} = 0$ if and only if $r \in \{0, 1, \dots, k - 1\}$. For $k = 0$ the set is empty, and indeed $\binom{r}{0} = 1$ for all $r$.

**Exercise 6.2-7.** Shifting the $i$th element down by $i - 1$ removes the gap condition. Write a $k$-subset as $a_1 < a_2 < \dots < a_k$. It has no two consecutive numbers if and only if $a_{i+1} \ge a_i + 2$ for each $i$. Put $b_i = a_i - (i - 1)$. Then $b_{i+1} - b_i = a_{i+1} - a_i - 1$, so the condition becomes $b_1 < b_2 < \dots < b_k$. Also $b_1 = a_1 \ge 1$ and $b_k = a_k - k + 1 \le n - k + 1$. So the map sends the subsets with no consecutive numbers to the $k$-subsets of $\{1, \dots, n - k + 1\}$. The inverse is $a_i = b_i + (i - 1)$, and it maps each $k$-subset of $\{1, \dots, n - k + 1\}$ to a subset of $\{1, \dots, n\}$ with gaps at least $2$. So the map is a bijection, and the count is $\binom{n - k + 1}{k}$. For $n = 12$ and $k = 4$ it is $\binom{9}{4} = 126$; of the $495$ subsets of size $4$, exactly $126$ have no two consecutive numbers.

### Section 6.3: The basic identities

**Exercise 6.3-1.** By absorption, $k\binom{8}{k} = 8\binom{7}{k-1}$ for all $k$, so $\sum_k k\binom{8}{k} = 8\sum_k \binom{7}{k - 1} = 8 \cdot 2^7 = 1024$. The direct sum is $0 + 8 + 56 + 168 + 280 + 280 + 168 + 56 + 8 = 1024$. In general $\sum_k k\binom{n}{k} = n\,2^{n-1}$ for $n \ge 1$.

**Exercise 6.3-2.** Upper summation with $m = 3$ and $n = 10$ gives $\binom{11}{4} = 330$. Check: $1 + 4 + 10 + 20 + 35 + 56 + 84 + 120 = 330$.

**Exercise 6.3-3.** Put $2x$ for $x$ and $-3$ for $y$ in the binomial theorem with $n = 4$:
$$(2x - 3)^4 = \sum_{k=0}^{4} \binom{4}{k}(2x)^k(-3)^{4-k} = 16x^4 - 96x^3 + 216x^2 - 216x + 81.$$
The coefficients are $1 \cdot 16$, $4 \cdot 8 \cdot (-3)$, $6 \cdot 4 \cdot 9$, $4 \cdot 2 \cdot (-27)$ and $1 \cdot 81$. Check at $x = 1$: $(-1)^4 = 1 = 16 - 96 + 216 - 216 + 81$.

**Exercise 6.3-4.** Since $\binom{k}{j} = 0$ for $0 \le k < j$, the values at $k = 1, 2, 3$ bring in one unknown at a time: they give $c = 1$, then $8 = b + 2c$, so $b = 6$, then $27 = a + 3b + 3c$, so $a = 6$. Both sides are polynomials of degree $3$ in $k$ that agree at $k = 0, 1, 2, 3$, so they are equal:
$$k^3 = 6\binom{k}{3} + 6\binom{k}{2} + \binom{k}{1}.$$
Sum over $0 \le k \le n$ with upper summation:
$$\sum_{k=0}^{n} k^3 = 6\binom{n + 1}{4} + 6\binom{n + 1}{3} + \binom{n + 1}{2}.$$
For $n = 3$ this is $6 + 24 + 6 = 36 = 1 + 8 + 27$. The right side simplifies to $(n(n + 1)/2)^2$.

**Exercise 6.3-5.** By absorption $k\binom{n}{k} = n\binom{n-1}{k-1}$, so
$$\sum_k (-1)^k k\binom{n}{k} = n\sum_k (-1)^k\binom{n - 1}{k - 1} = -n\sum_j (-1)^j\binom{n - 1}{j} = -n\,[n - 1 = 0],$$
by the row sums with $j = k - 1$. For $n \ge 2$ the value is $0$. For $n = 1$ it is $-1$: the sum is $0 \cdot 1 - 1 \cdot 1 = -1$.

**Exercise 6.3-6.** Eq. 1.2.6(18) with $r = 7$ and $n = 5$ gives $(-1)^5\binom{6}{5} = -6$. Directly: $1 - 7 + 21 - 35 + 35 - 21 = -6$.

**Exercise 6.3-7.** By trinomial revision, $\binom{n}{m}\binom{m}{k} = \binom{n}{k}\binom{n - k}{m - k}$. Sum over $m$; the factor $\binom{n}{k}$ does not depend on $m$, and $\sum_m \binom{n-k}{m-k} = 2^{n-k}$ by the row sums. So the sum is $\binom{n}{k}2^{n-k}$. By counting, the left side counts pairs (committee, subcommittee of size $k$). Choose the subcommittee first, in $\binom{n}{k}$ ways. Each of the other $n - k$ people is either in the committee or not, independently: $2^{n-k}$ ways. For $n = 4$ and $k = 2$: $\binom{4}{2} \cdot 1 + \binom{4}{3} \cdot 3 + \binom{4}{4} \cdot 6 = 6 + 12 + 6 = 24 = 6 \cdot 4$.

**Exercise 6.3-8.** From the definition, $\binom{-3}{4} = (-3)(-4)(-5)(-6)/24 = 360/24 = 15$. With the negation theorem, $\binom{-3}{4} = (-1)^4\binom{4 + 3 - 1}{4} = \binom{6}{4} = 15$.

### Section 6.4: Binomial coefficients with real arguments

**Exercise 6.4-1.** From the definition, $\binom{1/2}{3} = \tfrac12 \cdot (-\tfrac12) \cdot (-\tfrac32)/6 = \tfrac38/6 = \tfrac{1}{16}$ and $\binom{-1/2}{3} = (-\tfrac12)(-\tfrac32)(-\tfrac52)/6 = -\tfrac{15}{8}/6 = -\tfrac{5}{16}$. The theorem gives $\binom{1/2}{3} = (-1)^2\binom{6}{3}/(4^3 \cdot 5) = 20/320 = 1/16$ and $\binom{-1/2}{3} = (-1/4)^3\binom{6}{3} = -20/64 = -5/16$.

**Exercise 6.4-2.** By the theorem on a negative integer upper index, $\binom{-2}{k} = (-1)^k\binom{k + 1}{k} = (-1)^k(k + 1)$ and $\binom{-3}{k} = (-1)^k\binom{k + 2}{k} = (-1)^k(k + 1)(k + 2)/2$. So, for $|x| < 1$,
$$(1 + x)^{-3} = 1 - 3x + 6x^2 - 10x^3 + 15x^4 - \cdots,$$
with the triangular numbers as sizes of the coefficients.

**Exercise 6.4-3.** With $r = 1/3$: $\binom{1/3}{0} = 1$, $\binom{1/3}{1} = 1/3$, $\binom{1/3}{2} = \tfrac13 \cdot (-\tfrac23)/2 = -\tfrac19$, $\binom{1/3}{3} = \tfrac13 \cdot (-\tfrac23)(-\tfrac53)/6 = \tfrac{10}{27}/6 = \tfrac{5}{81}$, and $\binom{1/3}{4} = \binom{1/3}{3} \cdot (\tfrac13 - 3)/4 = \tfrac{5}{81} \cdot (-\tfrac{8}{3})/4 = -\tfrac{10}{243}$. So
$$(1 + x)^{1/3} = 1 + \frac{x}{3} - \frac{x^2}{9} + \frac{5x^3}{81} - \frac{10x^4}{243} + \cdots.$$

**Exercise 6.4-4.** With $x = 0.1$ the terms $t_k = \binom{1/2}{k}(0.1)^k$ are $t_0 = 1$, $t_1 = 0.05$, $t_2 = -0.00125$, $t_3 = 0.0000625$ and $t_4 = -0.00000390625$. The first four terms give $1.0488125$; the true value is $\sqrt{1.1} = 1.04880885\ldots$, so the error is about $3.65 \cdot 10^{-6}$. To prove that the error is less than $|t_4|$: for $k \ge 1$ the sign of $t_k$ is $(-1)^{k-1}$, so the terms alternate. Also $|t_{k+1}/t_k| = \tfrac{(k - 1/2)}{k + 1} \cdot 0.1 < 1$, so the sizes decrease to $0$. For an alternating series with decreasing terms, the remainder after a term has the sign of the next term and is smaller in size than that next term. Since the binomial series converges to $\sqrt{1.1}$, the error of the four term sum is less than $|t_4| \approx 3.9 \cdot 10^{-6}$, and the estimate is too large.

**Exercise 6.4-5.** The series of $\sqrt{1 + x}$ squares to $1 + x$. For $|x| < 1$ the binomial series $\sum_k \binom{1/2}{k}x^k$ converges absolutely to $\sqrt{1 + x}$ (P5). The product of two absolutely convergent series is the series of the Cauchy products of their coefficients (P5). So
$$1 + x = \sqrt{1 + x}\cdot\sqrt{1 + x} = \sum_{n \ge 0}\left(\sum_{k=0}^{n}\binom{1/2}{k}\binom{1/2}{n - k}\right)x^n.$$
A power series that converges on an interval about $0$ determines its coefficients, and the coefficients of $1 + x$ are $1, 1, 0, 0, \dots$, which are $\binom{1}{n}$. So the inner sum is $\binom{1}{n}$. Check for $n = 2$: $\binom{1/2}{0}\binom{1/2}{2} + \binom{1/2}{1}^2 + \binom{1/2}{2}\binom{1/2}{0} = -\tfrac18 + \tfrac14 - \tfrac18 = 0$. The identity is a special case of the Vandermonde convolution of Chapter 7.

**Exercise 6.4-6.** By the theorem on a half-integer upper index, $(-1)^{k-1}2^{2k-1}\binom{1/2}{k} = 2^{2k-1}\binom{2k}{k}/(4^k(2k - 1)) = \binom{2k}{k}/(2(2k - 1))$. Absorption twice gives $\binom{2k}{k} = \tfrac{2k}{k}\binom{2k-1}{k-1} = 2\binom{2k-1}{k-1}$ and $\binom{2k-1}{k-1} = \tfrac{2k - 1}{k}\binom{2k-2}{k-1}$ (eq. 1.2.6(8) with $r = 2k - 1$). So $\binom{2k}{k} = \tfrac{2(2k - 1)}{k}\binom{2k-2}{k-1}$, and the quotient is $\tfrac1k\binom{2k-2}{k-1}$. For $k = 1, \dots, 5$ the values are $1, 1, 2, 5, 14$. They are the Catalan numbers, which TAOCP meets in Section 2.3.4.4 as the numbers of binary trees.

**Exercise 6.4-7.** If $k < 0$, the value is $0$. Let $k \ge 0$. If $r \ge 0$, the value is the number of $k$-subsets of an $r$-set by Section 6.2 (it is $0$ for $k > r$), so it is an integer. If $r < 0$, the negation theorem gives $\binom{r}{k} = (-1)^k\binom{k - r - 1}{k}$. Here $k - r - 1 \ge k \ge 0$ is a natural number, so $\binom{k - r - 1}{k}$ is again a count of subsets, and $\binom{r}{k}$ is an integer. A consequence: for integers $r$ and $k \ge 0$, the product of $k$ consecutive integers $r(r - 1) \cdots (r - k + 1)$ is divisible by $k!$.
