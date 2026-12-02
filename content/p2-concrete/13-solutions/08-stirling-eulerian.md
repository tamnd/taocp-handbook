---
title: Solutions to Chapter 8
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 8: Stirling numbers and Eulerian numbers

### Section 8.1: Stirling numbers of the second kind

**Exercise 8.1-1.** Each entry of row $7$ comes from row $6$, which is $0, 1, 31, 90, 65, 15, 1$. The recurrence ${7 \brace k} = k{6 \brace k} + {6 \brace k-1}$ gives ${7 \brace 1} = 1$, ${7 \brace 2} = 2 \cdot 31 + 1 = 63$, ${7 \brace 3} = 3 \cdot 90 + 31 = 301$, ${7 \brace 4} = 4 \cdot 65 + 90 = 350$, ${7 \brace 5} = 5 \cdot 15 + 65 = 140$, ${7 \brace 6} = 6 \cdot 1 + 15 = 21$ and ${7 \brace 7} = 1$. So the row $n = 7$ is $0, 1, 63, 301, 350, 140, 21, 1$, with the sum $877$.

**Exercise 8.1-2.** The explicit formula with $m = 3$ has four terms, and for $n \ge 1$ the last of them vanishes. The formula gives $6{n \brace 3} = 3^n - 3 \cdot 2^n + 3 \cdot 1^n - 0^n$. For $n \ge 1$ the last term is $0$, so ${n \brace 3} = \frac16(3^n - 3 \cdot 2^n + 3)$. For $n = 4$ this is $\frac16(81 - 48 + 3) = 6$, as in the table.

**Exercise 8.1-3.** An assignment is a function from the $5$ people to the $3$ rooms, and no room stays empty exactly when the function is onto. By the explicit formula there are $3!{5 \brace 3} = 6 \cdot 25 = 150$ such functions. The formula $3^5 - 3 \cdot 2^5 + 3 = 150$ gives the same number directly.

**Exercise 8.1-4.** Sort the partitions of $\{1, \dots, n+1\}$ by the block $B$ that contains $n + 1$. The set $B \setminus \{n+1\}$ is a subset of $\{1, \dots, n\}$; let $k$ be the number of elements outside it, so it has $n - k$ elements, with $\binom{n}{n-k} = \binom{n}{k}$ choices. The other blocks form an arbitrary partition of the $k$ remaining elements, with $\varpi_k$ choices. So $\varpi_{n+1} = \sum_k \binom{n}{k}\varpi_k$. Starting from $\varpi_0 = 1$ the recurrence gives $\varpi_1 = 1$, $\varpi_2 = 2$, $\varpi_3 = 1 + 2 + 2 = 5$, $\varpi_4 = 1 + 3 + 6 + 5 = 15$, $\varpi_5 = 1 + 4 + 12 + 20 + 15 = 52$ and $\varpi_6 = 1 + 5 + 20 + 50 + 75 + 52 = 203$. These are also the row sums of the table.

**Exercise 8.1-5.** Rewrite $x^4$ in falling powers and sum each. The row $n = 4$ gives $x^4 = x^{\underline{1}} + 7x^{\underline{2}} + 6x^{\underline{3}} + x^{\underline{4}}$. Sum over $0 \le x < N$ and use $\sum_{0 \le x < N}x^{\underline{k}} = N^{\underline{k+1}}/(k+1)$:
$$\sum_{0 \le x < N}x^4 = \frac{N^{\underline{2}}}{2} + \frac{7N^{\underline{3}}}{3} + \frac{6N^{\underline{4}}}{4} + \frac{N^{\underline{5}}}{5}.$$
For $N = 3$ the right side is $3 + 14 + 0 + 0 = 17$, and the left side is $0 + 1 + 16 = 17$.

**Exercise 8.1-6.** Count by the sizes of the blocks. A partition of $\{1, \dots, n\}$ into $n - 3$ blocks has the sum of $|B| - 1$ over its blocks equal to $n - (n - 3) = 3$, so its blocks with more than one element have one of the following size patterns: one block of $4$; one block of $3$ and one of $2$; three blocks of $2$. All other blocks have one element. Let $j$ be the number of elements in the large blocks, so $j = 4$, $5$ or $6$. Choose these $j$ elements in $\binom{n}{j}$ ways. There is $1$ way to make one block of $4$ from $4$ elements, $\binom53 = 10$ ways to split $5$ elements into blocks of $3$ and $2$, and $5 \cdot 3 \cdot 1 = 15$ ways to split $6$ elements into three pairs. So ${n \brace n-3} = \binom{n}{4} + 10\binom{n}{5} + 15\binom{n}{6}$. For $n = 6$ this is $15 + 60 + 15 = 90$.

**Exercise 8.1-7.** Put $x = -1$ in the theorem on powers in falling powers. The falling power is $(-1)^{\underline{k}} = (-1)(-2)\cdots(-k) = (-1)^kk!$, so $(-1)^n = \sum_k {n \brace k}(-1)^kk!$.

### Section 8.2: Stirling numbers of the first kind

**Exercise 8.2-1.** Row $7$ comes from row $6$, which is $0, 120, 274, 225, 85, 15, 1$. The recurrence ${7 \brack k} = 6{6 \brack k} + {6 \brack k-1}$ gives ${7 \brack 1} = 720$, ${7 \brack 2} = 6 \cdot 274 + 120 = 1764$, ${7 \brack 3} = 6 \cdot 225 + 274 = 1624$, ${7 \brack 4} = 6 \cdot 85 + 225 = 735$, ${7 \brack 5} = 6 \cdot 15 + 85 = 175$, ${7 \brack 6} = 6 + 15 = 21$ and ${7 \brack 7} = 1$. The sum is $5040 = 7!$, as it must be.

**Exercise 8.2-2.** Count by the lengths of the cycles. A permutation of $\{1, \dots, n\}$ with $n - 3$ cycles has the sum of (length $- 1$) over its cycles equal to $3$, so its cycles of length at least $2$ are one cycle of length $4$, or a cycle of length $3$ and one of length $2$, or three cycles of length $2$. Let $j$ be the number of elements that they move, so $j = 4$, $5$ or $6$, with $\binom{n}{j}$ choices of these elements. On $4$ given elements there are $3! = 6$ cycles of length $4$. On $5$ given elements there are $\binom53 \cdot 2 = 20$ ways to make a $3$-cycle and a $2$-cycle, since a set of $3$ elements carries $2$ cycles. On $6$ given elements there are $15$ ways to make three $2$-cycles. All other elements are fixed points. So ${n \brack n-3} = 6\binom{n}{4} + 20\binom{n}{5} + 15\binom{n}{6}$. For $n = 5$ this is $30 + 20 = 50$, and the table gives ${5 \brack 2} = 50$.

**Exercise 8.2-3.** Put $x = 2$ in $x^{\overline{n}} = \sum_k {n \brack k}x^k$. The left side is $2 \cdot 3 \cdots (n+1) = (n+1)!$.

**Exercise 8.2-4.** Put $x = -1$ in the same identity. The left side is $(-1)(-1+1)\cdots(-1+n-1)$, which has the factor $0$ when $n \ge 2$. So $\sum_k (-1)^k{n \brack k} = 0$ for $n \ge 2$. For $n = 0$ the sum is ${0 \brack 0} = 1$, and for $n = 1$ it is $-{1 \brack 1} = -1$. So for $n \ge 2$ the permutations with an even number of cycles and those with an odd number are equally many.

**Exercise 8.2-5.** The cycle lengths add up to $5$ over $3$ cycles, so the type is $(3, 1, 1)$ or $(2, 2, 1)$. For $(3, 1, 1)$ choose the $3$ elements of the long cycle in $\binom53 = 10$ ways, and make a cycle on them in $2$ ways: $20$ permutations. For $(2, 2, 1)$ choose the fixed point in $5$ ways and split the other $4$ elements into two pairs in $3$ ways: $15$ permutations. The total is $35 = {5 \brack 3}$.

**Exercise 8.2-6.** Read ${n+1 \brack 3}$ as a coefficient of a product. The coefficient of $x^3$ in $x^{\overline{n+1}} = x(x+1)\cdots(x+n)$ is ${n+1 \brack 3}$. This is the coefficient of $x^2$ in $(x+1)(x+2)\cdots(x+n)$, that is, the sum of the products $\prod_{k \notin \{i, j\}}k$ over the pairs $i < j$ in $\{1, \dots, n\}$. Each such product is $\frac{n!}{ij}$. So
$${n+1 \brack 3} = n!\sum_{1 \le i < j \le n}\frac{1}{ij} = \frac{n!}{2}\left(\Bigl(\sum_i \frac1i\Bigr)^2 - \sum_i \frac{1}{i^2}\right) = \frac{n!}{2}\left(H_n^2 - H_n^{(2)}\right).$$
For $n = 3$: $H_3 = \frac{11}{6}$ and $H_3^{(2)} = \frac{49}{36}$, so the right side is $3\left(\frac{121}{36} - \frac{49}{36}\right) = 6$, and ${4 \brack 3} = 6$. For $n = 0$ and $n = 1$ both sides are $0$.

**Exercise 8.2-7.** Put $x = n$ in $x^{\underline{n}} = \sum_k {n \brack k}(-1)^{n-k}x^k$. The left side is $n(n-1)\cdots1 = n!$.

### Section 8.3: Inversion and identities

**Exercise 8.3-1.** The second relation with $n = 4$ and $m = 2$ is $\sum_k {4 \brace k}{k \brack 2}(-1)^{4-k}$. The terms with $k = 2, 3, 4$ are $7 \cdot 1$, $-6 \cdot 3$ and $1 \cdot 11$; the others are zero. The sum is $7 - 18 + 11 = 0 = [2 = 4]$.

**Exercise 8.3-2.** Stirling inversion gives the unique solution. With $g(n) = 1$, the condition holds exactly for the sequence $f(n) = \sum_k {n \brack k}(-1)^{n-k}$. This sum is $x^{\underline{n}}$ at $x = 1$, which is $1$ for $n = 0$ and $n = 1$ and $0$ for $n \ge 2$, because of the factor $1 - 1$. So $f(k) = [k \le 1]$ is the only solution. Check: $\sum_k {n \brace k}[k \le 1] = {n \brace 0} + {n \brace 1} = 1$ for every $n \ge 0$.

**Exercise 8.3-3.** Use the second sum along a column, with $n = 5$ and $m = 2$:
$${6 \brace 3} = \sum_{k=0}^{5}{k \brace 2}3^{5-k} = 1 \cdot 27 + 3 \cdot 9 + 7 \cdot 3 + 15 \cdot 1 = 27 + 27 + 21 + 15 = 90.$$

**Exercise 8.3-4.** Only one term of the sum survives. For $m = 1$ the left side is $\sum_k \binom{1-n}{1+k}\binom{1+n}{n+k}{1+k \brace k}$. A term with $k \le -2$ has the lower index $1 + k < 0$ in the first factor, so it is $0$. For $k = -1$ and $k = 0$ the factor ${1+k \brace k}$ is ${0 \brace -1} = 0$ or ${1 \brace 0} = 0$. For $k \ge 2$ the second factor is $\binom{n+1}{n+k} = 0$, since $n + k > n + 1 \ge 0$. Only $k = 1$ remains, with the value $\binom{1-n}{2}\binom{n+1}{n+1}{2 \brace 1} = \frac{(1-n)(-n)}{2} = \binom{n}{2}$. The right side is ${n \brack n-1} = \binom{n}{2}$. The dual form with ${1+k \brack k}$ and ${n \brace n-1}$ works the same way, since ${2 \brack 1} = 1$ and ${n \brace n-1} = \binom{n}{2}$.

**Exercise 8.3-5.** The extended numbers trade places. By the definition, ${-3 \brace -5} = {5 \brack 3} = 35$ and ${-2 \brack -4} = {4 \brace 2} = 7$. The recurrence of the first kind at $n = -1$ and $k = -3$ says ${-1 \brack -3} = -2{-2 \brack -3} + {-2 \brack -4}$. Here ${-1 \brack -3} = {3 \brace 1} = 1$ and ${-2 \brack -3} = {3 \brace 2} = 3$, so the right side is $-6 + 7 = 1$, which agrees.

**Exercise 8.3-6.** The first sum along a column with $m = 1$ gives ${n+1 \brack 2} = \sum_{k=0}^{n}{k \brack 1}\frac{n!}{k!}$, where the term with $k = 0$ is $0$ and ${k \brack 1} = (k-1)!$ for $k \ge 1$. So
$${n+1 \brack 2} = \sum_{k=1}^{n}(k-1)!\,\frac{n!}{k!} = n!\sum_{k=1}^{n}\frac1k = n!\,H_n.$$

**Exercise 8.3-7.** Pass from rising powers to powers and then to falling powers. Expand $x^{\overline{n}}$ in powers by Section 8.2, and each power in falling powers by Section 8.1:
$$x^{\overline{n}} = \sum_j {n \brack j}x^j = \sum_j {n \brack j}\sum_k {j \brace k}x^{\underline{k}} = \sum_k L(n, k)x^{\underline{k}}.$$
For the closed form, let $n \ge 1$. Then $x^{\overline{n}}/n! = \binom{x+n-1}{n}$, and Vandermonde's convolution with $r = n - 1$ and $s = x$ gives
$$\binom{x+n-1}{n} = \sum_k \binom{n-1}{n-k}\binom{x}{k} = \sum_k \binom{n-1}{k-1}\frac{x^{\underline{k}}}{k!},$$
where the last step uses the symmetry of $\binom{n-1}{n-k}$, which is valid because $n - 1 \ge 0$. So $x^{\overline{n}} = \sum_k \binom{n-1}{k-1}\frac{n!}{k!}x^{\underline{k}}$. A polynomial has only one expansion in falling powers, so $L(n, k) = \binom{n-1}{k-1}\frac{n!}{k!}$. For $n = 4$ the values for $k = 1, \dots, 4$ are $24$, $36$, $12$ and $1$.

### Section 8.4: Eulerian numbers

**Exercise 8.4-1.** Row $6$ comes from row $5$, which is $1, 26, 66, 26, 1$. The recurrence $\left\langle {6 \atop k} \right\rangle = (k+1)\left\langle {5 \atop k} \right\rangle + (6-k)\left\langle {5 \atop k-1} \right\rangle$ gives $1$ for $k = 0$, $2 \cdot 26 + 5 \cdot 1 = 57$ for $k = 1$, $3 \cdot 66 + 4 \cdot 26 = 302$ for $k = 2$, $4 \cdot 26 + 3 \cdot 66 = 302$ for $k = 3$, $5 \cdot 1 + 2 \cdot 26 = 57$ for $k = 4$ and $0 + 1 \cdot 1 = 1$ for $k = 5$. The sum is $1 + 57 + 302 + 302 + 57 + 1 = 720 = 6!$.

**Exercise 8.4-2.** A permutation with exactly one ascent is a decreasing list followed by another decreasing list, with an ascent between them. The $11$ permutations are
$$1432,\ 2143,\ 2431,\ 3142,\ 3214,\ 3241,\ 3421,\ 4132,\ 4213,\ 4231,\ 4312.$$
In each of them the ascent is at one place: for example $3142$ has the ascent $1 < 4$ and the descents $3 > 1$ and $4 > 2$.

**Exercise 8.4-3.** The explicit formula with $k = 1$ gives $\left\langle {n \atop 1} \right\rangle = 2^n - \binom{n+1}{1}1^n = 2^n - n - 1$. A count gives the same result. For each subset $A$ of $\{1, \dots, n\}$, write the elements of $A$ in decreasing order and then the other elements in decreasing order. This gives $2^n$ lists, and each list has at most one ascent, at the join. A permutation with exactly one ascent comes from exactly one $A$, the set of entries before the ascent. The decreasing permutation $n \dots 21$ comes from the $n + 1$ sets $A = \{n, n-1, \dots, n-j+1\}$ with $0 \le j \le n$. So $\left\langle {n \atop 1} \right\rangle = 2^n - (n + 1)$.

**Exercise 8.4-4.** The row $n = 2$ is $\left\langle {2 \atop 0} \right\rangle = \left\langle {2 \atop 1} \right\rangle = 1$, so the corollary gives
$$\sum_{0 \le x < N}x^2 = \binom{N}{3} + \binom{N+1}{3} = \frac{N(N-1)\bigl((N-2) + (N+1)\bigr)}{6} = \frac{(N-1)N(2N-1)}{6}.$$
For $N = 4$ this is $4 + 10 = 14 = 0 + 1 + 4 + 9$.

**Exercise 8.4-5.** Count descents instead of runs. The runs end exactly at the descents and at the last entry, so a permutation with $r$ runs has $r - 1$ descents. The map $a \mapsto n + 1 - a$ of the proof of symmetry turns descents into ascents, so the number of permutations with $r - 1$ descents equals the number with $r - 1$ ascents, which is $\left\langle {n \atop r-1} \right\rangle$.

**Exercise 8.4-6.** Symmetry gives a second form of the sum, and adding the two forms removes $k$. By the symmetry, $\sum_k k\left\langle {n \atop k} \right\rangle = \sum_k (n-1-k)\left\langle {n \atop k} \right\rangle$. Add the two forms: $2\sum_k k\left\langle {n \atop k} \right\rangle = (n-1)\sum_k \left\langle {n \atop k} \right\rangle = (n-1)\,n!$. So the sum is $\frac{n!\,(n-1)}{2}$, and the mean number of ascents is $\frac{n-1}{2}$. Another way: each of the $n - 1$ places is an ascent in exactly half of the permutations, since the swap of the two entries at that place changes an ascent there into a descent.

**Exercise 8.4-7.** The second identity needs the values $m!{4 \brace m}$ for $m = 0, \dots, 4$, which are $0$, $1$, $14$, $36$ and $24$. The second identity with $n = 4$ and $k = 1$ is
$$\left\langle {4 \atop 1} \right\rangle = \sum_m m!{4 \brace m}\binom{4-m}{1}(-1)^{3-m} = 1 \cdot 3 - 14 \cdot 2 + 36 \cdot 1 - 24 \cdot 0 = 3 - 28 + 36 = 11.$$
