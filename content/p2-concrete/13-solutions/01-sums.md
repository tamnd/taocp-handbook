---
title: Solutions to Chapter 1
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## Solutions to Chapter 1: Sums and their manipulation

### Section 1.1: The notation for sums and products

**Exercise 1.1-1.** The first sum is $4 + 1 + 0 + 1 + 4 + 9 = 19$. The second sum has its upper limit $2$ below its lower limit $4$, so it is the empty sum, $0$. The product $\prod_{k=4}^{2} k$ is the empty product, $1$.

**Exercise 1.1-2.** Rule 3 of the algebra of brackets gives $[k \text{ odd or } 5 \mid k] = [k \text{ odd}] + [5 \mid k] - [k \text{ odd}][5 \mid k]$, and rule 1 turns the last product into $[k \text{ odd and } 5 \mid k]$. So the sum is $A + B - C$ with $A$ the sum of the odd $k \le 30$, $B$ the sum of the multiples of $5$ up to $30$, and $C$ the sum of the odd multiples of $5$ up to $30$. The odd numbers $1, 3, \dots, 29$ are fifteen numbers with sum $15^2 = 225$ (the arithmetic sum of Section 2.2 gives $\sum_{k=1}^{n} (2k - 1) = n(n+1) - n = n^2$; a direct addition also gives $225$). Next $B = 5 + 10 + \cdots + 30 = 105$ and $C = 5 + 15 + 25 = 45$. The sum is $225 + 105 - 45 = 285$. A direct sum by computer gives $285$ too.

**Exercise 1.1-3.** Expand the square and use rule 4: $([P] - [Q])^2 = [P]^2 - 2[P][Q] + [Q]^2 = [P] + [Q] - 2[P \text{ and } Q]$. By rule 3, $[P] + [Q] - [P \text{ and } Q] = [P \text{ or } Q]$, so the expression is $[P \text{ or } Q] - [P \text{ and } Q]$. This is $1$ when exactly one of $P$, $Q$ is true and $0$ when both or neither are true. A check of the four cases gives the same result: $(1 - 1)^2 = 0$, $(1 - 0)^2 = 1$, $(0 - 1)^2 = 1$ and $0^2 = 0$.

**Exercise 1.1-4.** A divisor $d$ of $36$ lies between $1$ and $36$, so $\sum_{d \mid 36} d = \sum_{k=1}^{36} k\, [k \mid 36]$. The bracket is $1$ for $k = 1, 2, 3, 4, 6, 9, 12, 18, 36$, and the sum is $1 + 2 + 3 + 4 + 6 + 9 + 12 + 18 + 36 = 91$.

**Exercise 1.1-5.** The bracket $[j^2 \le 50]$ is $1$ only for $-7 \le j \le 7$, so $a_j$ has finite support. The reflection $j \mapsto -j$ maps this range onto itself and changes $j^3$ into $-j^3$, so the sum $S$ of the $a_j$ satisfies $S = -S$ and $S = 0$. The family $b_j$ has $b_j = 2^{-j} \ne 0$ for all $j \ge 0$, so its support is infinite and $\sum_j b_j$ is not a sum with finite support; as an infinite sum it has the value $2$, by the example in Section 1.1. The family $c_j$ is $0$ for $|j| > 3$, so it has finite support. Its values for $j = 0, \pm 1, \pm 2, \pm 3$ are $-1$, $0$, $3$ and $8$, and $\sum_j c_j = -1 + 2 \cdot 0 + 2 \cdot 3 + 2 \cdot 8 = 21$.

**Exercise 1.1-6.** Use induction on the size of the finite set $F$ where $R$ is true. If $F$ is empty, the left side is the empty product $1$ and the right side is $c^0 = 1$. Otherwise take $x \in F$. By the proposition on disjoint relations, $\prod_F c^{a_j} = \prod_{F \setminus \{x\}} c^{a_j} \cdot c^{a_x}$. The induction hypothesis makes the first factor $c^{\sum_{F \setminus \{x\}} a_j}$, and the rule $c^u c^v = c^{u+v}$ gives $c^{\sum_F a_j}$. For $a_k = k$ and $R(k)$: $1 \le k \le n$, the result is $\prod_{k=1}^{n} 2^k = 2^{n(n+1)/2}$. For $n = 3$ this is $2 \cdot 4 \cdot 8 = 64 = 2^6$.

**Exercise 1.1-7.** Fix $i$ with $1 \le i \le n$. The inner sum $\sum_{j=1}^{n} \delta_{i,j+1}$ has at most one nonzero term, the term with $j = i - 1$, and this $j$ is in the range exactly when $2 \le i \le n + 1$. So the inner sum is $[i \ge 2]$ for $1 \le i \le n$, and the outer sum is $\sum_{i=1}^{n} [i \ge 2] = n - 1$. In the second sum, fix $i$. The term $\delta_{ij} a_i b_j$ is $0$ unless $j = i$, and $j = i$ is in the range, so the inner sum is $a_i b_i$. The outer sum is $\sum_{i=1}^{n} a_i b_i$. In matrix language, the second sum is $a^{\mathsf T} I b$ with the identity matrix $I$.

**Exercise 1.1-8.** For $n = 0$ the sum is empty and the right side is $\tfrac32 (1 - 1) = 0$. The step from $n$ to $n + 1$ adds $3^{-n}$ to the left side, and $\tfrac32 (1 - 3^{-n}) + 3^{-n} = \tfrac32 - \tfrac12 \cdot 3^{-n} = \tfrac32 (1 - 3^{-n-1})$, which is the right side for $n + 1$. As $n \to \infty$ the sum tends to $\tfrac32$. The negative part is $\sum_{-n \le j < 0} 3^{-|j|} = \sum_{k=1}^{n} 3^{-k} = \sum_{0 \le k < n+1} 3^{-k} - 1 = \tfrac32 (1 - 3^{-n-1}) - 1$, which tends to $\tfrac12$. So $\sum_j 3^{-|j|} = \tfrac32 + \tfrac12 = 2$.

**Exercise 1.1-9.** For $j \ne 0$ the terms $a_j = 1/j$ and $a_{-j} = -1/j$ cancel, and $a_0 = 0$. The range $-n \le j \le n$ is symmetric, so its sum is $0$. The definition of the infinite sum asks for the limit of $P_n = \sum_{0 \le j < n} a_j = \sum_{k=1}^{n-1} 1/k$. This sequence is not bounded. For each $m \ge 1$, $\sum_{k=m+1}^{2m} 1/k \ge m \cdot \tfrac{1}{2m} = \tfrac12$, since each of the $m$ terms is at least $1/(2m)$. So $\sum_{k=1}^{2^r} 1/k \ge 1 + r/2$, by adding the blocks $m = 1, 2, 4, \dots, 2^{r-1}$. So $P_n$ has no finite limit, and $\sum_j a_j$ has no value. The symmetric partial sums hide this; the definition with two separate limits detects it. Mathlib's `tsum` agrees: the family is not `Summable`.

### Section 1.2: The laws of sums

**Exercise 1.2-1.** For $k \ge 1$, $\frac{k}{(k+1)!} = \frac{(k+1) - 1}{(k+1)!} = \frac{1}{k!} - \frac{1}{(k+1)!}$. This is $f(k+1) - f(k)$ with $f(k) = -1/k!$. The theorem on the telescoping sum, with the range $1 \le k \le n$, gives $f(n+1) - f(1) = 1 - \frac{1}{(n+1)!}$. For $n = 0$ both sides are $0$; for $n = 2$ the sum is $\tfrac12 + \tfrac13 = \tfrac56 = 1 - \tfrac16$.

**Exercise 1.2-2.** The numerator is $k(k+1) - 1$, so the term is $1 - \frac{1}{k(k+1)}$. By the theorem on the sum of two families and the first example of the section, the sum is $n - \bigl(1 - \frac{1}{n+1}\bigr) = n - \frac{n}{n+1} = \frac{n^2}{n+1}$. For $n = 1$ the sum is $\tfrac12$, and $\tfrac{1}{2}$ agrees.

**Exercise 1.2-3.** Let $f(k) = -\frac{1}{2k(k+1)}$. Then
$$f(k+1) - f(k) = \frac{1}{2k(k+1)} - \frac{1}{2(k+1)(k+2)} = \frac{(k+2) - k}{2k(k+1)(k+2)} = \frac{1}{k(k+1)(k+2)}.$$
The telescoping sum gives $f(n+1) - f(1) = \frac14 - \frac{1}{2(n+1)(n+2)}$. For $n = 1$ both sides are $\tfrac16$.

**Exercise 1.2-4.** Let $S = \sum_{k=0}^{n} k\, a_k$. The reflection $k \mapsto n - k$ gives $S = \sum_{k=0}^{n} (n - k) a_{n-k} = \sum_{k=0}^{n} (n - k) a_k$, by the hypothesis. Add the two forms of $S$ with the theorem on the sum of two families: $2S = \sum_{k=0}^{n} n\, a_k = n \sum_{k=0}^{n} a_k$, by the distributive law. Divide by $2$. For $a_k = 1$ this gives $\sum_{k=0}^{n} k = n(n+1)/2$, the arithmetic sum of Section 2.2.

**Exercise 1.2-5.** Factor $k^3 - 1 = (k - 1)(k^2 + k + 1)$ and $k^3 + 1 = (k + 1)(k^2 - k + 1)$. Let $g(k) = k^2 + k + 1$. Then $k^2 - k + 1 = g(k - 1)$, so the factor is $\frac{k-1}{k+1} \cdot \frac{g(k)}{g(k-1)}$. By the laws for products the product splits into two products. The first is $\prod_{k=2}^{n} \frac{k-1}{k+1} = \frac{1 \cdot 2}{n (n+1)}$, since the numerators are $1, \dots, n - 1$ and the denominators are $3, \dots, n + 1$. The second telescopes to $g(n)/g(1) = (n^2 + n + 1)/3$. So the product is
$$\frac{2 (n^2 + n + 1)}{3 n (n+1)}.$$
For $n = 2$ this is $\tfrac{14}{18} = \tfrac79$, and indeed $\frac{8 - 1}{8 + 1} = \frac79$. As $n \to \infty$ the product tends to $\tfrac23$, since $(n^2 + n + 1)/(n^2 + n) \to 1$.

**Exercise 1.2-6.** Write $\Sigma_R$ for $\sum_{R(j)} a_j$, and so on. Let $U$ be "$R$ or $S$". The theorem on the change of the domain for $U$ and $T$ gives $\Sigma_{U \text{ or } T} = \Sigma_U + \Sigma_T - \Sigma_{U \text{ and } T}$. For $R$ and $S$ it gives $\Sigma_U = \Sigma_R + \Sigma_S - \Sigma_{R \text{ and } S}$. The relation "$U$ and $T$" is "($R$ and $T$) or ($S$ and $T$)", and the theorem for these two relations, whose conjunction is "$R$ and $S$ and $T$", gives $\Sigma_{U \text{ and } T} = \Sigma_{R \text{ and } T} + \Sigma_{S \text{ and } T} - \Sigma_{R \text{ and } S \text{ and } T}$. Substitute the last two equations into the first. A second proof uses brackets: $[R \text{ or } S \text{ or } T] = 1 - (1 - [R])(1 - [S])(1 - [T])$ by rules 1 and 2, and the expansion of the product, with rule 1, gives the seven terms.

**Exercise 1.2-7.** For each integer $k$, $(-1)^{k+1} = 1 - 2[k \text{ even}]$. By the sum of two families and the distributive law, the left side is $\sum_{k=1}^{2n} \frac1k - 2 \sum_{k=1}^{2n} \frac{[k \text{ even}]}{k}$. In the second sum the change of variable $k = 2j$ maps the range $1 \le j \le n$ onto the even $k$ in $1 \le k \le 2n$, so that sum is $\sum_{j=1}^{n} \frac{1}{2j}$, and twice it is $\sum_{j=1}^{n} \frac1j$. The left side is $\sum_{k=1}^{2n} \frac1k - \sum_{k=1}^{n} \frac1k$. Since $\sum_{k=1}^{2n} = \sum_{k=1}^{n} + \sum_{k=n+1}^{2n}$ by the proposition on disjoint relations, this is $\sum_{k=n+1}^{2n} \frac1k$. For $n = 2$ both sides are $\frac{7}{12}$.

**Exercise 1.2-8.** Here $p(0) = p(1) = 0$ and $p(2) = p(3) = 1$, so $\sum_{0 \le j \le 3} a_{p(j)} = 2a_0 + 2a_1$. This differs from $a_0 + a_1$ unless $a_0 + a_1 = 0$. For the general rule, write $a_{p(j)} = \sum_{R(i)} a_i [p(j) = i]$; the sum has the one term $i = p(j)$, which satisfies $R$ since $p$ maps into that set. Then
$$\sum_{S(j)} a_{p(j)} = \sum_{S(j)} \sum_{R(i)} a_i [p(j) = i] = \sum_{R(i)} a_i \sum_{S(j)} [p(j) = i] = \sum_{R(i)} a_i\, N(i),$$
by the interchange of the order and the distributive law. When $p$ is a bijection, $N(i) = 1$ for all $i$ and the rule is the theorem on the change of variable. In the example, $N(0) = N(1) = 2$.

**Exercise 1.2-9.** The corollary on the interchange in a triangle, read from right to left with $a_{ji} = i/j$, gives $\sum_{i=1}^{n} \sum_{j=i}^{n} \frac{i}{j} = \sum_{j=1}^{n} \frac1j \sum_{i=1}^{j} i$. The inner sum counts the pairs $1 \le i' \le i \le j$, which the example on pairs below the diagonal in Section 1.3 counts as $j(j+1)/2$. So the sum is $\sum_{j=1}^{n} \frac{j+1}{2} = \frac12 \bigl(\frac{n(n+1)}{2} + n\bigr) = \frac{n(n+3)}{4}$. For $n = 2$ the sum is $1 + \tfrac12 + \tfrac22 = \tfrac52$, which agrees.

**Exercise 1.2-10.** Let $f(k) = \sum_{j=m}^{k-1} a_j$ for $k \ge m$. Then $f(m) = 0$, and the recursive definition of the sum with limits gives $f(k+1) = f(k) + a_k$. Let $g$ be a second function with $g(k+1) - g(k) = a_k$ for $k \ge m$, and let $h = f - g$. Then $h(k+1) = h(k)$ for all $k \ge m$, and induction on $k$ gives $h(k) = h(m)$ for all $k \ge m$. So $f$ and $g$ differ by the constant $h(m)$. With $f$ the sum becomes a telescoping sum: $\sum_{k=m}^{n-1} a_k = f(n) - f(m)$. Chapter 3 calls $f$ an indefinite sum of $a$.

**Exercise 1.2-11.** With $f(k) = (k-1)k(k+1)/3$,
$$f(k+1) - f(k) = \frac{k(k+1)(k+2) - (k-1)k(k+1)}{3} = \frac{k(k+1)\bigl((k+2) - (k-1)\bigr)}{3} = k(k+1).$$
So $\sum_{k=1}^{n} k(k+1) = f(n+1) - f(1) = \frac{n(n+1)(n+2)}{3}$. In the same way $g(k) = (k-1)k(k+1)(k+2)/4$ has $g(k+1) - g(k) = k(k+1)(k+2) \cdot \frac{(k+3) - (k-1)}{4} = k(k+1)(k+2)$, and $\sum_{k=1}^{n} k(k+1)(k+2) = g(n+1) - g(1) = \frac{n(n+1)(n+2)(n+3)}{4}$. For $n = 2$ the sums are $2 + 6 = 8$ and $6 + 24 = 30$, and the formulas give $8$ and $30$. Chapter 3 explains the pattern with rising and falling powers.

### Section 1.3: Multiple sums

**Exercise 1.3-1.** Here $\sum_{k=1}^{4} k = 10$ and $\sum_{k=1}^{4} k^2 = 30$, so the second formula of the theorem on the square of a sum gives $\frac12 (100 - 30) = 35$. The six terms are $1 \cdot 2 + 1 \cdot 3 + 1 \cdot 4 + 2 \cdot 3 + 2 \cdot 4 + 3 \cdot 4 = 2 + 3 + 4 + 6 + 8 + 12 = 35$.

**Exercise 1.3-2.** Let $T = \sum_{j=1}^{n} \sum_{k=1}^{n} a_j / a_k$. The exchange of the names $j$ and $k$, with the interchange of the order, gives $T = \sum_{j,k} a_k / a_j$. So $2T = \sum_{j,k} \bigl(\frac{a_j}{a_k} + \frac{a_k}{a_j}\bigr)$. For $x > 0$, $x + 1/x - 2 = (x - 1)^2 / x \ge 0$. So each of the $n^2$ terms is at least $2$, and $2T \ge 2n^2$. Equality holds exactly when all $a_j$ are equal. The inequality says that the arithmetic mean of the $a_j$ times the arithmetic mean of the $1/a_j$ is at least $1$.

**Exercise 1.3-3.** For $1 \le i, j \le n$, $\min(i, j) = \sum_{m=1}^{n} [m \le i][m \le j]$, since the bracket product is $1$ exactly for $1 \le m \le \min(i, j)$. So
$$\sum_{i=1}^{n} \sum_{j=1}^{n} \min(i,j) = \sum_{m=1}^{n} \Bigl(\sum_{i=1}^{n} [m \le i]\Bigr) \Bigl(\sum_{j=1}^{n} [m \le j]\Bigr) = \sum_{m=1}^{n} (n - m + 1)^2,$$
by the interchange of the order and the distributive law. The reflection $m \mapsto n + 1 - m$ turns the last sum into $\sum_{m=1}^{n} m^2$. For $n = 2$ the four values of $\min$ are $1, 1, 1, 2$, with sum $5 = 1 + 4$.

**Exercise 1.3-4.** The map $(i, j) \mapsto (d, i)$ with $d = j - i$ is a bijection from the pairs with $1 \le i < j \le n$ onto the pairs with $1 \le d \le n - 1$ and $1 \le i \le n - d$; the inverse is $(d, i) \mapsto (i, i + d)$. The change of variable gives $\sum_{d=1}^{n-1} \sum_{i=1}^{n-d} d = \sum_{d=1}^{n-1} d (n - d)$. For $n = 5$ the value is $4 + 6 + 6 + 4 = 20$. Chapter 6 shows that the value is $\binom{n+1}{3}$ in general; for $n = 5$ this is $20$.

**Exercise 1.3-5.** The bijection of the proposition on the two forms of a partition maps $(4,0,0,0) \mapsto (0,0,0,1)$, $(3,1,0,0) \mapsto (1,0,1,0)$, $(2,2,0,0) \mapsto (0,2,0,0)$, $(2,1,1,0) \mapsto (2,1,0,0)$ and $(1,1,1,1) \mapsto (4,0,0,0)$. In each case $k_1 + 2k_2 + 3k_3 + 4k_4 = 4$. By the proposition on the number of solutions, the number of all lists $(j_1, \dots, j_4)$ of nonnegative integers with sum $4$ is $\binom{4 + 3}{3} = 35$. A listing by computer gives $35$ too.

**Exercise 1.3-6.** The domain is the set of pairs with $0 \le i \le n$ and $i \le j \le 2i$. Fix $j$ and solve for $i$. The conditions are $i \le j$, $i \ge j/2$ and $0 \le i \le n$. Since $j \ge i \ge 0$, $j$ is nonnegative. The set of $i$ is $\lceil j/2 \rceil \le i \le \min(j, n)$, and it is nonempty exactly when $\lceil j/2 \rceil \le n$, that is, when $0 \le j \le 2n$. So $S'(j)$ is $0 \le j \le 2n$, $R'(i, j)$ is $\lceil j/2 \rceil \le i \le \min(j, n)$, and
$$\sum_{i=0}^{n} \sum_{j=i}^{2i} a_{ij} = \sum_{j=0}^{2n} \sum_{\lceil j/2 \rceil \le i \le \min(j, n)} a_{ij}.$$
The general change of the order applies, since both bracket products are $[0 \le i \le n][i \le j \le 2i]$. A check by computer with random numbers $a_{ij}$ for $n \le 5$ confirms the identity.

**Exercise 1.3-7.** Fix $i$. The row $i$ has the two nonzero terms $a_{ii} = 1$ and $a_{i,i+1} = -1$, so its sum is $0$, and the outer sum over $i$ is $0$. Fix $j$. For $j = 0$ the column has the one nonzero term $a_{00} = 1$, since $i = -1$ is not allowed. For $j \ge 1$ the column has $a_{jj} = 1$ and $a_{j-1,j} = -1$, with sum $0$. So the outer sum over $j$ is $1$. The theorem on the interchange of the order assumes a finite domain; here infinitely many terms are nonzero, and the sum of the absolute values is infinite. P5 proves that the interchange is valid when $\sum_{i,j} |a_{ij}|$ is finite.

**Exercise 1.3-8.** By the distributive law, $\bigl(\sum a_i^2\bigr)\bigl(\sum b_j^2\bigr) - \bigl(\sum a_i b_i\bigr)^2 = \sum_{i,j} c_{ij}$ with $c_{ij} = a_i^2 b_j^2 - a_i b_i a_j b_j$. The exchange of the names $i$ and $j$ shows that this sum equals $\sum_{i,j} s_{ij}$ with $s_{ij} = \frac12 (c_{ij} + c_{ji}) = \frac12 (a_i b_j - a_j b_i)^2$. The family $s_{ij}$ is symmetric and $s_{ii} = 0$. The proposition on symmetric sums gives $\sum_{i,j} s_{ij} = 2 \sum_{i<j} s_{ij} = \sum_{i<j} (a_i b_j - a_j b_i)^2$. This proves the identity. The right side is a sum of squares of real numbers, so it is at least $0$, and $\bigl(\sum a_i b_i\bigr)^2 \le \bigl(\sum a_i^2\bigr)\bigl(\sum b_i^2\bigr)$, the inequality of Cauchy. Equality holds exactly when $a_i b_j = a_j b_i$ for all $i < j$, that is, when the two lists are proportional.

**Exercise 1.3-9.** Since $\sigma(n) = \sum_{e \mid n} e$, the left side is $\sum_{n=1}^{N} \sum_{e \mid n} e$. The change of the order in the example on divisors, with the term $e$ in place of $1$, gives $\sum_{e=1}^{N} e \sum_{1 \le n \le N,\ e \mid n} 1 = \sum_{e=1}^{N} e \lfloor N/e \rfloor$. For $N = 6$ the left side is $1 + 3 + 4 + 7 + 6 + 12 = 33$ and the right side is $6 + 6 + 6 + 4 + 5 + 6 = 33$.

**Exercise 1.3-10.** For a partition $\lambda$ of $n$ let $k_1(\lambda)$ be its number of parts equal to $1$. Then $k_1(\lambda) = \sum_{m=1}^{n} [k_1(\lambda) \ge m]$, since $0 \le k_1(\lambda) \le n$. The total is
$$\sum_{\lambda} k_1(\lambda) = \sum_{\lambda} \sum_{m=1}^{n} [k_1(\lambda) \ge m] = \sum_{m=1}^{n} \sum_{\lambda} [k_1(\lambda) \ge m].$$
The inner sum counts the partitions of $n$ with at least $m$ parts equal to $1$. Removing $m$ parts equal to $1$ maps them one to one onto the partitions of $n - m$; the inverse adds $m$ parts equal to $1$. So the inner sum is $p(n - m)$. For $n = 4$ the partitions $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ and $1 + 1 + 1 + 1$ have $0 + 1 + 0 + 2 + 4 = 7$ parts equal to $1$, and $p(3) + p(2) + p(1) + p(0) = 3 + 2 + 1 + 1 = 7$. A check by computer for $n \le 11$ agrees.

**Exercise 1.3-11.** Expand $S_1^3 = \sum_{i,j,k} a_i a_j a_k$, a sum over all $n^3$ ordered triples. Split the triples into three classes. The triples with all three indices equal give $S_3$. The triples with exactly two equal indices fall into three patterns, $i = j \ne k$, $i = k \ne j$ and $j = k \ne i$. Each pattern gives $\sum_{i \ne k} a_i^2 a_k = S_2 S_1 - S_3$, the sum over all pairs minus the diagonal. The triples with three different indices map onto the sets $\{i, j, k\}$ with $i < j < k$, and each set comes from $3! = 6$ triples, so by Exercise 1.2-8 they give $6 e_3$, where $e_3 = \sum_{i<j<k} a_i a_j a_k$. So $S_1^3 = S_3 + 3(S_1 S_2 - S_3) + 6 e_3$, and $e_3 = \frac16 (S_1^3 - 3 S_1 S_2 + 2 S_3)$. For $a = (1, 1, 1)$ this gives $\frac16 (27 - 27 + 6) = 1$, which is right.
