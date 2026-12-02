---
title: Set partitions
follows: "7.2.1.5"
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1, GKP94:7.2]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Set partitions

### Statement

Chapter 4 counted the partitions of an $n$-element set altogether (the Bell number $B_n$) and by the number of blocks (the Stirling number ${n \brace k}$). Both counts forget how large the blocks are. A third count remembers it, and it is the one that connects set partitions to the partitions of numbers in the next section: how many partitions of $\{1, \dots, n\}$ have two blocks of size $3$, one of size $2$, and nothing else?

**Definition P3.7.1 (the type of a set partition).** Let $\pi$ be a partition of an $n$-element set into non-empty blocks. For $j \ge 1$ let $m_j$ be the number of blocks of $\pi$ with exactly $j$ elements. The *type* of $\pi$ is the list of the block sizes in weakly decreasing order, in which $j$ occurs $m_j$ times. Since $\sum_j j\,m_j = n$, the type is a way of writing $n$ as an unordered sum of positive integers.

Lean: no statement in the project (not yet stated).

**Example P3.7.2.** The partition $\{1, 4\} \mid \{2\} \mid \{3, 5, 6\}$ of $\{1, \dots, 6\}$ has the blocks of sizes $2, 1, 3$, so its type is $(3, 2, 1)$ and $m_1 = m_2 = m_3 = 1$.

**Example P3.7.3.** For $n = 4$ the seven partitions into two blocks (Example P3.4.42) have two types: $1|234$, $2|134$, $3|124$, $4|123$ have type $(3, 1)$, and $12|34$, $13|24$, $14|23$ have type $(2, 2)$.

The seven partitions of the second example split as $4 + 3$, which is a hint that a formula in the sizes exists. The formula comes from counting the ways to lay the elements out in a row.

**Theorem P3.7.4 (partitions of a given type).** Let $m_1, m_2, \dots$ be non-negative integers with $\sum_j j\,m_j = n$. The number of partitions of an $n$-element set with exactly $m_j$ blocks of size $j$, for each $j$, is
$$\frac{n!}{\prod_{j \ge 1} (j!)^{m_j}\, m_j!}.$$

Lean: no statement in the project. Mathlib defines the number as `Multiset.bell` of the multiset of block sizes, by a product of binomial coefficients, and `Multiset.bell_eq` proves that it equals the quotient above; that it counts set partitions is not proved there.

Write the elements of the set in some order, cut the row into consecutive pieces of the prescribed lengths, and let each piece be a block. Every partition of the right type arises from the same number of rows, so dividing $n!$ by that number gives the count.

**Example P3.7.5.** For $n = 6$ and the type $(3, 2, 1)$: $m_1 = m_2 = m_3 = 1$, so the count is $6!/(6 \cdot 2 \cdot 1) = 720/12 = 60$. For the type $(2, 2, 2)$: $m_2 = 3$, so the count is $6!/(2^3 \cdot 3!) = 720/48 = 15$, the number of ways to split six people into three pairs.

**Example P3.7.6.** The rows of the table are the types of $n = 5$ in the order $(5), (4,1), (3,2), (3,1,1), (2,2,1), (2,1,1,1), (1^5)$. The counts are $1, 5, 10, 10, 15, 10, 1$, and they add to $52 = B_5$. This is the Bell number of Example P3.4.17 split by type, as the next corollary says it must be.

**Corollary P3.7.7 (the Bell and Stirling numbers by type).** The sum of the counts of the theorem over all types of $n$ is $B_n$, and the sum over the types with exactly $k$ blocks is ${n \brace k}$.

Lean: for the first statement, `Nat.bell_eq_sum_partition` (proved in Mathlib), with the caveat of the theorem about `Multiset.bell`.

The theorem has a generating function that carries all the types at once. Give each block of size $j$ a weight $x_j$, where $x_1, x_2, \dots$ are independent variables, and give the partition the product of the weights of its blocks.

**Theorem P3.7.8 (the series of the block types).** Let $x_1, x_2, \dots$ be variables, and let $w(\pi) = \prod_{b \in \pi} x_{|b|}$ for a partition $\pi$. Let $W_n = \sum_\pi w(\pi)$ over the partitions of $\{1, \dots, n\}$. Then in the ring of series with coefficients in $\mathbb Q[x_1, x_2, \dots]$,
$$\sum_{n \ge 0} W_n \frac{z^n}{n!} = \exp\Bigl(\sum_{j \ge 1} x_j\frac{z^j}{j!}\Bigr).$$

Lean: no statement in the project (not yet stated).

Setting $x_j = u$ for every $j$ gives $e^{u(e^z - 1)}$ with $u$ marking the blocks, which is the series of Theorem P3.4.47 summed over $k$ with the factor $u^k$. Setting $x_j = 1$ for $j \in S$ and $x_j = 0$ otherwise gives the series $\exp\bigl(\sum_{j \in S} z^j/j!\bigr)$ of the partitions with all block sizes in $S$ that Section 4.2 obtained by the method of the first block.

**Example P3.7.9.** Take $x_1 = 1$, $x_2 = 1$ and all other $x_j = 0$. The series is $e^{z + z^2/2}$, and $W_n$ is the number of partitions into blocks of size at most $2$, the involution numbers $1, 1, 2, 4, 10, 26$ of Example P3.4.35. For $n = 4$ the types are $(1^4), (2,1,1), (2,2)$ with $1 + 6 + 3 = 10$ partitions.

**Example P3.7.10.** Take $x_j = u$ for $j \ge 2$ and $x_1 = 0$: the series $e^{u(e^z - 1 - z)}$ counts the partitions with no singleton by their number of blocks. The coefficient of $u^2$ is $(e^z - 1 - z)^2/2$, whose coefficient of $z^6/6!$ is $25$: the partitions of six elements into two blocks of size at least $2$ have types $(4,2)$ and $(3,3)$, with $15 + 10 = 25$.

A set partition can also be recorded by a string of digits, which is how a computer lists them and how the recurrence of the Stirling numbers becomes a statement about words.

**Definition P3.7.11 (restricted growth string).** A *restricted growth string* of length $n$ is a sequence $a_1 a_2 \cdots a_n$ of non-negative integers with $a_1 = 0$ and $a_{i+1} \le 1 + \max(a_1, \dots, a_i)$ for $1 \le i < n$. Each digit is either a repeat of a value already used or the next unused value.

Lean: no statement in the project (not yet stated).

**Example P3.7.12.** $0\,1\,0\,2\,1$ is a restricted growth string. $0\,2\,1$ is not, because the second digit skips the value $1$. $0\,0\,1\,0\,1\,2$ is one, and so is $0\,1\,2\,3$.

**Example P3.7.13.** For $n = 3$ there are five strings: $000, 001, 010, 011, 012$. The count $5$ is $B_3$, and the theorem below explains why.

**Theorem P3.7.14 (partitions as strings).** Number the blocks of a partition $\pi$ of $\{1, \dots, n\}$ by $0, 1, 2, \dots$ in the increasing order of their smallest elements, and let $a_i$ be the number of the block that contains $i$. Then $\pi \mapsto a_1 \cdots a_n$ is a bijection from the partitions of $\{1, \dots, n\}$ onto the restricted growth strings of length $n$, and $\pi$ has $k$ blocks exactly when the largest digit of its string is $k - 1$.

Lean: no statement in the project (not yet stated).

The point is that the numbering by smallest elements is forced by $\pi$, and it is exactly the numbering that makes each new digit at most one more than the largest so far.

**Example P3.7.15.** The partition $\{1,3\} \mid \{2,5\} \mid \{4\}$ has the blocks numbered $0, 1, 2$ by their minima $1, 2, 4$, so its string is $0\,1\,0\,2\,1$. Reading $0\,1\,0\,2\,1$ back, the level sets of the digits are the blocks $\{1,3\}, \{2,5\}, \{4\}$.

**Example P3.7.16.** All fifteen partitions of $\{1,2,3,4\}$ are the strings $0000, 0001, 0010, 0011, 0012, 0100, 0101, 0102, 0110, 0111, 0112, 0120, 0121, 0122, 0123$. By largest digit $0, 1, 2, 3$ the strings are $1, 7, 6, 1$ in number, which is row $4$ of the table of ${n \brace k}$ in Example P3.4.45.

The third tool concerns the row sums of the Stirling numbers weighted by powers of a variable.

**Definition P3.7.17 (the Touchard polynomials).** The *Touchard polynomial* of index $n$ is $T_n(x) = \sum_{k} {n \brace k} x^k$.

Lean: no statement in the project (not yet stated).

**Example P3.7.18.** From the rows of Example P3.4.45: $T_3(x) = x + 3x^2 + x^3$ and $T_4(x) = x + 7x^2 + 6x^3 + x^4$.

**Example P3.7.19.** $T_n(1) = B_n$, so $T_4(1) = 1 + 7 + 6 + 1 = 15$. At $x = 2$ the same polynomial gives $T_4(2) = 2 + 28 + 48 + 16 = 94$, which counts the partitions of $\{1,2,3,4\}$ with each block painted one of two colours.

**Theorem P3.7.20 (series and recurrence of the Touchard polynomials).** $\sum_{n \ge 0} T_n(x)\,z^n/n! = e^{x(e^z - 1)}$, and $T_0 = 1$,
$$T_{n+1}(x) = x\sum_{k=0}^{n}\binom nk T_k(x).$$

Lean: no statement in the project (not yet stated).

The recurrence is the one of the Bell numbers (Theorem P3.4.16) with a factor $x$ for the block of the new element. So $T_n(x)$ is to $B_n$ what the generating polynomial of the number of blocks is to the plain count.

**Example P3.7.21.** $T_4(x) = x(T_0 + 3T_1 + 3T_2 + T_3) = x\bigl(1 + 3x + 3(x + x^2) + (x + 3x^2 + x^3)\bigr) = x(1 + 7x + 6x^2 + x^3)$, with $T_2 = x + x^2$.

**Example P3.7.22.** At $x = 2$: $T_5(2) = 2(T_0(2) + 4T_1(2) + 6T_2(2) + 4T_3(2) + T_4(2)) = 2(1 + 8 + 36 + 88 + 94) = 454$, since $T_1(2) = 2$, $T_2(2) = 6$, $T_3(2) = 22$ and $T_4(2) = 94$.

The Bell numbers have one property that no earlier recurrence shows: they repeat modulo every prime.

**Theorem P3.7.23 (Touchard's congruence).** For each prime $p$ and each $n \ge 0$,
$$B_{n+p} \equiv B_n + B_{n+1} \pmod p.$$

Lean: no statement in the project (not yet stated).

The idea is to replace $B_n$ by a linear functional $L$ on polynomials, $L(x^n) = B_n$, which the Stirling expansion of Theorem P3.4.50 provides, and to use two facts about $L$: it ignores a shift in the presence of a falling factorial, and modulo $p$ the falling factorial $x^{\underline p}$ is $x^p - x$.

**Example P3.7.24.** For $p = 3$ the congruence says $B_{n+3} \equiv B_n + B_{n+1}$. With $B_0, \dots, B_6 = 1, 1, 2, 5, 15, 52, 203$: $B_3 = 5 \equiv 2 = B_0 + B_1$, $B_4 = 15 \equiv 0 \equiv 1 + 2 = B_1 + B_2 \pmod 3$ and $B_5 = 52 \equiv 1 \equiv 2 + 5 \pmod 3$.

**Example P3.7.25.** For $n = 0$ the congruence gives $B_p \equiv B_0 + B_1 = 2 \pmod p$, so $B_5 = 52 \equiv 2 \pmod 5$ and $B_7 = 877 \equiv 2 \pmod 7$. Mod $2$ the sequence $B_n$ is $1, 1, 0, 1, 1, 0, \dots$ with period $3$, because $B_{n+2} \equiv B_n + B_{n+1}$ is the Fibonacci rule mod $2$.

### Proof

The theorem on types is a double count of rows of elements. Fix $n$ and the numbers $m_j$ with $\sum_j j\,m_j = n$. Let $\ell_1 \ge \ell_2 \ge \dots \ge \ell_k$ be the list of block sizes in which $j$ occurs $m_j$ times. Let $R$ be the set of all $n!$ orderings $w_1 w_2 \cdots w_n$ of $\{1, \dots, n\}$, and cut each ordering into $k$ consecutive pieces of lengths $\ell_1, \dots, \ell_k$; the sets of letters in the pieces form a partition of the right type. It remains to count the orderings that give a fixed partition $\pi$ of the right type. Such an ordering lists the blocks of $\pi$ in some order, each block in some internal order, and the piece number $i$ must be a block of size $\ell_i$. For each $j$ the $m_j$ blocks of size $j$ go into the $m_j$ pieces of length $j$ in $m_j!$ ways, and each such block is written in $j!$ internal orders. So $\pi$ arises from $\prod_j (j!)^{m_j} m_j!$ orderings, the same number for every $\pi$, and the number of partitions is $n!$ divided by it. $\square$

The corollary is a regrouping of the partitions of an $n$-set by type, and the number of blocks of a partition of type $(m_j)$ is $\sum_j m_j$. The sum of the counts over all types is the number of all partitions, $B_n$, and the sum over the types with $\sum_j m_j = k$ is ${n \brace k}$. $\square$

For the series of the types, the idea is to split the exponential into a product with one factor for each size $j$, and to read the coefficient of $z^n$ as a sum over types. Only finitely many sizes matter for a fixed $n$, so the proof works with a finite sum.

*Proof.* Fix $n$ and let $\equiv$ mean equality of the coefficients of $z^0, \dots, z^n$. Put $H = \sum_{j \ge 1} x_j z^j/j!$ and $H_n = \sum_{j=1}^{n} x_j z^j/j!$. Then $H - H_n$ has no term of degree below $n + 1$, so $H^k \equiv H_n^k$ for every $k$, and $e^H = \sum_k H^k/k! \equiv e^{H_n}$. The exponential of a sum of two series is the product of the exponentials (Theorem P3.2.28; its proof uses only the ring operations and division by integers, so it holds for coefficients in $\mathbb Q[x_1, x_2, \dots]$), and $n - 1$ uses of it give
$$e^{H_n} = \prod_{j=1}^{n}\exp\Bigl(x_j\frac{z^j}{j!}\Bigr) = \prod_{j=1}^{n}\sum_{m \ge 0}\frac{x_j^m z^{jm}}{(j!)^m m!}.$$
A term of degree $n$ in this finite product picks a power $m_j$ from each factor, with $\sum_j j\,m_j = n$, and has the coefficient $\prod_j x_j^{m_j}/((j!)^{m_j} m_j!)$. Each choice of $(m_j)$ is a type of $n$, and each type of $n$ arises once, since no part of it exceeds $n$. By the theorem on types, $n!$ times this coefficient is $\prod_j x_j^{m_j}$ times the number of partitions of that type, and $\prod_j x_j^{m_j}$ is the weight $w(\pi)$ of each of them. Summing over the types, the coefficient of $z^n/n!$ in $e^H$ is $W_n$. $\square$

The two special cases follow by substitution. For $x_j = u$ the series becomes $\exp(u\sum_{j \ge 1} z^j/j!) = e^{u(e^z - 1)}$, and the coefficient of $u^k$ in $e^{u H} = \sum_k u^k H^k/k!$ is $H^k/k!$ with $H = e^z - 1$, the series of Theorem P3.4.47. $\square$

For the strings, the idea is that the order of the minima fixes the numbering of the blocks, and a string that grows slowly numbers its values in the order of their first appearance.

*Proof.* Let $\pi$ be a partition and $a_1 \cdots a_n$ its string. First $a_1 = 0$, since $1$ is the smallest element of its block, which has the smallest minimum. Now fix $i < n$, let $M = \max(a_1, \dots, a_i)$ and $t = a_{i+1}$. If $i + 1$ is not the smallest element of its block, then the block has a smaller element, which is at most $i$, so $t \le M$. If $i + 1$ is the smallest element of the block $t$, then each of the blocks $0, \dots, t - 1$ has a smaller minimum, hence an element at most $i$, so the values $0, \dots, t-1$ all occur among $a_1, \dots, a_i$ and $M \ge t - 1$. In both cases $t \le M + 1$, so the string is a restricted growth string.

Conversely, let $a_1 \cdots a_n$ be a restricted growth string, and let $\pi$ be the partition whose blocks are the sets $\{i : a_i = t\}$ for the values $t$ that occur. The first occurrence of a value $t \ge 1$ is at a position $i + 1$ where $t \le 1 + \max(a_1, \dots, a_i)$ and $t$ is larger than every earlier digit, so $\max(a_1, \dots, a_i) = t - 1$, and the value $t - 1$ occurred earlier. By induction the values that occur are $0, 1, \dots, M$ with no gap, and their first occurrences come in this order. So numbering the blocks of $\pi$ by their minima gives the block of the value $t$ the number $t$, and the string of $\pi$ is $a_1 \cdots a_n$ again. This shows that the map from strings to partitions followed by the map from partitions to strings is the identity. The other composition is the identity as well: a partition has the same blocks as the level sets of its own string. The number of blocks is the number of distinct values, which is $1 + \max$. $\square$

For the Touchard polynomials the series comes from Theorem P3.4.47 and the recurrence from the first-block argument.

*Proof.* By the series of Theorem P3.4.47, $\sum_n T_n(x) z^n/n! = \sum_k x^k (e^z-1)^k/k! = \exp\bigl(x(e^z - 1)\bigr)$. For the recurrence, put $G = e^{x(e^z-1)}$. By rule 1 of Theorem P3.2.28, $G' = x e^z G$. The coefficient of $z^n/n!$ in $G'$ is $T_{n+1}(x)$, and in $xe^zG$ it is $x\sum_k \binom nk T_k(x)$ by the product rule for exponential series (Section 4.1). $\square$

Touchard's congruence has three steps. Let $L : \mathbb Z[x] \to \mathbb Z$ be the linear map with $L(x^{\underline k}) = 1$ for every $k \ge 0$, where $x^{\underline k} = x(x-1)\cdots(x-k+1)$. The falling factorials form a basis of $\mathbb Z[x]$ (they are monic of degree $k$), so $L$ is well defined, and it takes integer values on integer polynomials.

*Proof.* Step 1: $L(x^n) = B_n$. By Theorem P3.4.50, $x^n = \sum_k {n \brace k} x^{\underline k}$, so $L(x^n) = \sum_k {n \brace k} = B_n$.

Step 2: for each $k \ge 0$ and each polynomial $g$, $L\bigl(x^{\underline k}\, g(x - k)\bigr) = L(g(x))$. Both sides are linear in $g$, so it is enough to take $g = x^{\underline j}$. Then $x^{\underline k}(x-k)^{\underline j} = x(x-1)\cdots(x-k+1)\cdot(x-k)(x-k-1)\cdots(x-k-j+1) = x^{\underline{k+j}}$, and $L$ of it is $1 = L(x^{\underline j})$.

Step 3: modulo $p$, $x^{\underline p} \equiv x^p - x$ as polynomials, that is, coefficient by coefficient. In the field $\mathbb F_p$ the monic polynomial $x^p - x$ of degree $p$ vanishes at the $p$ distinct elements $0, 1, \dots, p-1$ (Fermat's little theorem), so it is divisible by each $x - a$, hence by their product, and since both have degree $p$ and are monic it equals $\prod_{a=0}^{p-1}(x - a) = x^{\underline p}$.

Now let $\equiv$ mean congruence mod $p$ of the coefficients. From step 3, $x^{n+p} = x^n x^p \equiv x^{n+1} + x^n x^{\underline p}$. Since $L$ maps $p\,\mathbb Z[x]$ into $p\,\mathbb Z$, applying $L$ preserves congruences, and step 1 gives $B_{n+p} \equiv B_{n+1} + L(x^n x^{\underline p})$. Since $(x - p)^n \equiv x^n$, also $x^{\underline p} x^n \equiv x^{\underline p}(x - p)^n$, and by step 2 with $k = p$ and $g = x^n$, $L\bigl(x^{\underline p}(x-p)^n\bigr) = L(x^n) = B_n$. So $B_{n+p} \equiv B_{n+1} + B_n \pmod p$. $\square$

### Examples

**Example P3.7.26 (a count by type that is not a Stirling number).** Count the partitions of an $8$-element set into blocks of sizes $4$, $2$ and $2$. The type has $m_4 = 1$ and $m_2 = 2$, so the count is $8!/(4! \cdot 2^2 \cdot 2!) = 40320/192 = 210$. By hand: choose the block of size $4$ in $\binom84 = 70$ ways, then split the remaining four elements into two pairs in $3$ ways, and $70 \cdot 3 = 210$. The division by $m_2! = 2$ in the formula is what makes the two pairs unordered.

**Example P3.7.27 ($T_5$ from the recurrence).** From $T_5(x) = x(T_0 + 4T_1 + 6T_2 + 4T_3 + T_4)$: $T_0 + 4T_1 + 6T_2 + 4T_3 + T_4 = 1 + 4x + 6(x + x^2) + 4(x + 3x^2 + x^3) + (x + 7x^2 + 6x^3 + x^4) = 1 + 15x + 25x^2 + 10x^3 + x^4$. So $T_5(x) = x + 15x^2 + 25x^3 + 10x^4 + x^5$, which is row $5$ of Example P3.4.45, and the coefficients add to $B_5 = 52$.

**Example P3.7.28 (period of the Bell numbers mod 3).** By Touchard's congruence the sequence $B_n \bmod 3$ is determined by its first three terms $1, 1, 2$ and the rule $b_{n+3} = b_n + b_{n+1}$. It runs $1, 1, 2, 2, 0, 1, 2, 1, 0, 0, 1, 0, 1, 1, 1, 2, \dots$, and the triple $1, 1, 2$ comes back at $n = 13$. A sequence that obeys a rule of this kind repeats as soon as one triple repeats, so the Bell numbers have period $13$ mod $3$, and $13 = (3^3 - 1)/(3 - 1)$. For the first sixty Bell numbers the triple $1, 1, 2$ occurs at $n = 0$, $13$, $26$, $39$ and $52$ and nowhere else.

### Exercises

1. [10] List the types of the partitions of a $5$-element set and the number of partitions of each type, and check that the sum is $52$.
2. [M15] Prove that the number of partitions of a $3m$-element set into blocks that all have $3$ elements is $(3m)!/(6^m m!)$, and check $m = 2$ and $m = 3$ (the values are $10$ and $280$).
3. [M20] Use the types of $6$ to compute $B_6$ as a sum of eleven terms, and the number of partitions of a $6$-set into $3$ blocks as a sum over types.
4. [M20] List the restricted growth strings of length $5$ with largest digit $2$, and check that there are ${5 \brace 3} = 25$ of them. Prove that the number of restricted growth strings of length $n+1$ and largest digit $k$ is $(k+1)$ times the number of length $n$ and largest digit $k$, plus the number of length $n$ and largest digit $k-1$.
5. [M22] Prove that $T_n(x)$ satisfies $T_{n+1}(x) = x\bigl(T_n(x) + T_n'(x)\bigr)$. Check $T_4$ from $T_3$.
6. [M25] The *Bell triangle* has the rows $r_0 = (1)$ and, for $n \ge 1$, $r_n(0) = r_{n-1}(n-1)$ and $r_n(k) = r_n(k-1) + r_{n-1}(k-1)$. Prove that $r_n(k) = \sum_j \binom kj B_{n-k+j}$ for $0 \le k \le n$, and conclude that row $n$ begins with $B_n$ and ends with $B_{n+1}$. Write rows $0$ to $4$.
7. [M20] Use Touchard's congruence to find the period of $B_n \bmod 2$. Then check the case $p = 3$, $B_{n+3} \equiv B_n + B_{n+1} \pmod 3$, for $n = 0, \dots, 4$ against the values $B_0, \dots, B_7 = 1, 1, 2, 5, 15, 52, 203, 877$.
8. [M28] Prove that $L(x^p f) \equiv L((x+1)f) \pmod p$ for every integer polynomial $f$, and deduce that $B_{n+p^m} \equiv m B_n + B_{n+1} \pmod p$ for $m \ge 1$. Check $p = 3$, $m = 2$, $n = 0, 1$ with $B_9 = 21147$ and $B_{10} = 115975$.
9. [M25] Let $s_n$ be the number of partitions of an $n$-set with no block of size $1$. Prove that $s_n + s_{n+1} = B_n$ for $n \ge 0$ by differentiating $e^{e^z - 1 - z}$, and check it for $n = 4, 5$.
10. [M30] Let $N_n$ be the number of partitions of $\{1, \dots, n\}$ in which no block contains two consecutive integers $i$ and $i+1$. Prove that $N_n = B_{n-1}$ for $n \ge 1$. Hint: count partitions in which a chosen set of consecutive pairs is forced together, apply inclusion and exclusion, and invert the recurrence of Theorem P3.4.16 by binomial inversion.

### Lean

Mathlib defines the Bell numbers, `Nat.bell`, by the recurrence of Theorem P3.4.16, and proves it, together with the formula for a sum over the types of $n$; the claim that `Nat.bell` counts set partitions is still a note in the file and not a theorem. The project has nothing on partitions of sets, restricted growth strings, Touchard polynomials or the congruence; the expansion of $x^n$ in falling factorials, on which the congruence rests, is `Nat.pow_eq_sum_stirlingSecond_mul_descFactorial` in Mathlib, for natural $x$. So the formulas of this section are available in Lean as arithmetic identities, not as counting theorems about partitions of a set.

### Notes and history

The type count is the multinomial formula for counting partitions by shape, and it is the bridge between the exponential and the ordinary worlds: it is why the Bell number can be written as a sum over the partitions of the integer $n$. The series of the types is the first case of the exponential formula of Chapter 9, in which blocks are replaced by connected pieces of any kind.

TAOCP Section 7.2.1.5 generates all partitions of a set through restricted growth strings, and the correspondence of this section is the first step of that treatment. The Bell numbers carry the name of E. T. Bell, who studied them, and the congruence of this section carries the name of Touchard. The proof here, with the functional $L$ that sends $x^{\underline k}$ to $1$, is a proof in the style of the umbral calculus; Exercise 8 pushes the same functional to the congruences for the shifts $p^m$.
