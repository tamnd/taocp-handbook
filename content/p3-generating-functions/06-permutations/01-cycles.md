---
title: Cycles
follows: "1.3.3"
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1]
requires: [P3.1, P3.2, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Cycles

### Statement

Follow one element of a permutation: send it where the permutation sends it, then send that image on, and so on. The path must come back to where it started, and the elements met on the way form a cycle. Everything in this section comes from one fact, that a permutation is nothing more than a set of cycles, and from reading that sentence as an equation between series.

Throughout, a permutation of $n$ objects is a bijection $\pi$ of $[n] = \{1, \dots, n\}$ onto itself, written as the word $\pi(1)\,\pi(2)\cdots\pi(n)$, and $S_n$ is the set of the $n!$ permutations. The notation $\bigl[{n \atop k}\bigr]$ for the Stirling numbers of the first kind is that of Definition P3.4.41.

**Definition P3.6.1 (cycle).** Let $\pi \in S_n$ and $x \in [n]$. The *cycle* of $x$ is the list $(x\ \pi(x)\ \pi^2(x) \cdots \pi^{m-1}(x))$ with $m \ge 1$ the least number such that $\pi^m(x) = x$; the number $m$ is its *length*. Cycles that differ only in the starting point, such as $(1\,3\,2)$ and $(3\,2\,1)$, are the same cycle. The *cycle form* of $\pi$ is the list of its distinct cycles, written one after the other, and $c(\pi)$ is the number of them. A cycle of length $1$ is a *fixed point*. If $\pi$ has $c_j$ cycles of length $j$ for each $j$, then $\sum_j j\,c_j = n$ and $1^{c_1}2^{c_2}\cdots$ is the *cycle type* of $\pi$.

Lean: `Equiv.Perm.cycleType` (proved in Mathlib), the multiset of the lengths of the cycles of length at least $2$; fixed points are left out of it.

**Example P3.6.2.** The word $\pi = 2\,5\,1\,4\,3$ sends $1 \mapsto 2 \mapsto 5 \mapsto 3 \mapsto 1$ and $4 \mapsto 4$. Its cycle form is $(1\,2\,5\,3)(4)$, so $c(\pi) = 2$ and the cycle type is $4^1 1^1$.

**Example P3.6.3.** The word $\pi = 3\,4\,1\,2\,6\,5$ has the cycles $(1\,3)$, $(2\,4)$ and $(5\,6)$, so $c(\pi) = 3$ and the type is $2^3$. The identity of $S_n$ has $c = n$ and type $1^n$, and the permutation $2\,3 \cdots n\,1$ has $c = 1$.

The first question is whether this decomposition always exists and how much freedom it leaves. Since a cycle is a cyclic arrangement, the count of arrangements decides everything that follows.

**Theorem P3.6.4 (permutations are sets of cycles).** Each permutation of $[n]$ has exactly one cycle form, up to the order of the cycles and the starting point of each cycle: the cycles of $\pi$ are disjoint and their union is $[n]$. Conversely, each partition of $[n]$ into blocks, together with a cyclic arrangement of each block, is the cycle form of exactly one permutation. A set of $m \ge 1$ elements has $(m-1)!$ cyclic arrangements.

Lean: `Equiv.Perm.cycleFactorsFinset` (proved in Mathlib) is the set of the cycles of a permutation, but with the fixed points omitted; the count $(m-1)!$ is not stated.

This is the structure theorem on which counting by cycles rests. It says that the objects $S_n$ are the labelled structures "set of cycles", and a cycle on $m$ labels is the labelled structure "cyclic arrangement", of which there are $(m-1)!$.

**Example P3.6.5.** The set $\{1, 2, 3\}$ has two cyclic arrangements, $(1\,2\,3)$ and $(1\,3\,2)$, so $2! = 2$. The six permutations of $[3]$ are the identity with three cycles, the three transpositions, with one $2$-cycle and one fixed point, and the two $3$-cycles.

A transposition $(i\ j)$ is the permutation that swaps $i$ and $j$. Composing a permutation with it, which swaps two entries of the word, has a precise effect on the cycles, and this effect is used for the sign in Section 6.2.

**Theorem P3.6.6 (multiplying by a transposition).** Let $\pi \in S_n$ and $i \ne j$ in $[n]$, and let $\pi'$ be the word obtained from $\pi$ by swapping the entries in the places $i$ and $j$, so that $\pi'(i) = \pi(j)$, $\pi'(j) = \pi(i)$ and $\pi'(x) = \pi(x)$ otherwise. If $i$ and $j$ lie in the same cycle of $\pi$, then $\pi'$ has one cycle more than $\pi$. If they lie in different cycles, then $\pi'$ has one cycle fewer. In both cases $c(\pi') = c(\pi) \pm 1$.

Lean: `Equiv.swap` and `Equiv.Perm.sign_swap` (proved in Mathlib) give the sign of a swap; the effect on the number of cycles is not stated.

The swap cuts the cycle between $i$ and $j$ into two pieces, or splices two cycles into one, and these two operations are inverse to each other.

**Example P3.6.7.** Take $\pi = 2\,5\,1\,4\,3$ with cycles $(1\,2\,5\,3)(4)$. Swapping the entries in the places $1$ and $2$, which lie in the same cycle, gives $5\,2\,1\,4\,3$, with the cycles $(1\,5\,3)(2)(4)$, three cycles instead of two. Swapping the places $1$ and $4$, which lie in different cycles, gives $4\,5\,1\,2\,3$, with the single cycle $(1\,4\,2\,5\,3)$.

Now the equation. Let $F_n$ be the sum over $S_n$ of a weight that multiplies a variable $u_j$ for each cycle of length $j$. The cycle containing the smallest label has $j-1$ other labels, chosen freely, and there are $(j-1)!$ ways to arrange them, as in the theorem above. The rest of the permutation is arbitrary. This is the method of the first block of Theorem P3.4.33, carried out with weights.

**Theorem P3.6.8 (the cycle series).** Let $u_1, u_2, \dots$ be variables, and for $\pi \in S_n$ let $u^{\pi} = \prod_j u_j^{c_j(\pi)}$. Let $F_n = \sum_{\pi \in S_n} u^{\pi}$, with $F_0 = 1$. Then
$$\sum_{n \ge 0} F_n \frac{z^n}{n!} = \exp\Bigl(\sum_{j \ge 1} u_j \frac{z^j}{j}\Bigr),$$
a series whose coefficients are polynomials in the $u_j$.

Lean: no statement in the project (not yet stated).

Each cycle of length $j$ has the series $z^j/j$, because $(j-1)!$ of them live on $j$ labels, and $(j-1)!\,z^j/j! = z^j/j$. A set of cycles is the exponential of the series of one cycle. The generating function in $u_j$ keeps track of every cycle length separately, and every later result of this section is a specialisation of it.

**Example P3.6.9.** With every $u_j = 1$ the series is $\exp(\sum_j z^j/j) = \exp\bigl(\ln\frac1{1-z}\bigr) = \frac{1}{1-z}$, whose coefficients $F_n/n! = 1$ say that $|S_n| = n!$. With $u_1 = x$ and every other $u_j = 0$ the series is $e^{xz}$, whose $z^n/n!$ coefficient $x^n$ says that only the identity has all its cycles of length $1$, and it has $c_1 = n$.

**Theorem P3.6.10 (counting by cycle type).** Let $c_1, c_2, \dots \ge 0$ be integers with $\sum_j j\,c_j = n$. The number of permutations of $[n]$ with exactly $c_j$ cycles of length $j$ for each $j$ is
$$\frac{n!}{1^{c_1}\,c_1!\ 2^{c_2}\,c_2!\ 3^{c_3}\,c_3!\cdots}.$$

Lean: `Equiv.Perm.card_of_cycleType` (proved in Mathlib), for the cycle type that leaves out the fixed points, so that the number $c_1$ of fixed points is $n$ minus the sum of the multiset and the factor $1^{c_1}c_1!$ becomes $(n - \text{sum})!$.

The formula can be seen without series: arrange the $n$ labels in a row in $n!$ ways, cut the row into pieces of the prescribed lengths and close each piece into a cycle. Each permutation arises $j$ times for each cycle of length $j$, from the choice of its starting point, and $c_j!$ times from the order of the cycles of one length. The proof by series gives the same result with no counting of overcounts.

**Example P3.6.11.** For $n = 7$ and the type $3^1 2^2$ the formula gives $7!/(3 \cdot 2^2 \cdot 2!) = 5040/24 = 210$. For $n = 5$ the seven types give the counts in the table below, which add up to $120$.

| type | $1^5$ | $2^1 1^3$ | $2^2 1^1$ | $3^1 1^2$ | $3^1 2^1$ | $4^1 1^1$ | $5^1$ |
|---|---|---|---|---|---|---|---|
| number | $1$ | $10$ | $15$ | $20$ | $20$ | $30$ | $24$ |

Setting every $u_j$ equal to one variable $u$ counts the permutations by their number of cycles, and the answer is the Stirling number of the first kind of Section 4.3 in a new form.

**Corollary P3.6.12 (the number of cycles).** For $n \ge 0$,
$$\sum_{\pi \in S_n} u^{c(\pi)} = u(u+1)(u+2)\cdots(u+n-1),$$
so the number of permutations of $[n]$ with $k$ cycles is $\bigl[{n \atop k}\bigr]$. The average of $c(\pi)$ over $S_n$ is $H_n = 1 + \frac12 + \cdots + \frac1n$ and its variance is $H_n - H_n^{(2)}$, where $H_n^{(2)} = 1 + \frac14 + \cdots + \frac1{n^2}$.

Lean: `TAOCP.S1_2_9.eq27` is the rising factorial in terms of $\bigl[{n \atop k}\bigr]$ (proved in the Lean project), and `Nat.stirlingFirst_succ_succ` is the recurrence (proved in Mathlib); the cycle count itself is not stated.

The product form says that the number of cycles behaves like a sum of $n$ independent counts: a number that is $1$ with probability $1/(j+1)$ and $0$ otherwise, for $j = 0, \dots, n-1$. That is why the mean is a harmonic number and why the variance is a sum of terms of the form $p(1-p)$.

**Example P3.6.13.** For $n = 4$, $u(u+1)(u+2)(u+3) = u^4 + 6u^3 + 11u^2 + 6u$, so there are $6$ permutations of four objects with one cycle, $11$ with two, $6$ with three and $1$ with four. The mean is $(6 + 22 + 18 + 4)/24 = 25/12 = H_4$, the second moment is $(6 + 44 + 54 + 16)/24 = 5$, and the variance is $5 - (25/12)^2 = 95/144 = H_4 - H_4^{(2)}$, since $H_4^{(2)} = 205/144$.

**Example P3.6.14.** For $n = 10$ the mean number of cycles is $H_{10} = 7381/2520 \approx 2.929$, so a permutation of ten objects usually has about three cycles, and the variance is $H_{10} - H_{10}^{(2)} \approx 2.929 - 1.550 = 1.380$.

The series with the $u_j$ also counts permutations whose cycles are restricted in length. Setting $u_j = 1$ for $j$ in a set $\Omega$ and $u_j = 0$ for the others kills every permutation with a forbidden cycle length.

**Theorem P3.6.15 (cycles of restricted length).** Let $\Omega$ be a set of positive integers. The number $a_n(\Omega)$ of permutations of $[n]$ all of whose cycle lengths lie in $\Omega$ satisfies
$$\sum_{n \ge 0} a_n(\Omega) \frac{z^n}{n!} = \exp\Bigl(\sum_{j \in \Omega} \frac{z^j}{j}\Bigr).$$
In particular:

1. The derangements ($\Omega = \{2, 3, 4, \dots\}$) have the series $e^{-z}/(1-z)$, as in Theorem P3.4.13.
2. The permutations with all cycles of length $1$ or $3$ number $a_n$, where $a_0 = a_1 = a_2 = 1$ and $a_{n+1} = a_n + n(n-1)a_{n-2}$.
3. The permutations with all cycles of odd length number $((2m-1)!!)^2$ for $n = 2m$ and $(2m+1)((2m-1)!!)^2$ for $n = 2m+1$, where $(2m-1)!! = 1 \cdot 3 \cdots (2m-1)$.
4. The permutations with all cycles of even length number $((2m-1)!!)^2$ for $n = 2m$ and $0$ for odd $n$.

Lean: `numDerangements` and `card_derangements_eq_numDerangements` (proved in Mathlib) for the first case; the others are not stated.

The general statement is the previous theorem with a choice of the $u_j$. The last two cases hold a surprise: for even $n$ the two classes have the same size, although they have no permutation in common. For $n = 4$ the permutations with odd cycles only are the identity and the eight of type $3^1 1^1$, and the permutations with even cycles only are the three of type $2^2$ and the six $4$-cycles; both families have $9$ members.

**Example P3.6.16.** For $\Omega = \{2, 3, 4, \dots\}$ the series is $\exp(\ln\frac{1}{1-z} - z)$ and the first values of $n!$ times its coefficients are $1, 0, 1, 2, 9, 44, 265$. For $n = 5$ the types are $5^1$ (24 permutations) and $3^1 2^1$ (20), and $24 + 20 = 44$.

**Example P3.6.17.** For all cycles odd and $n = 6$ the types $5^1 1^1$ (144), $3^2$ (40), $3^1 1^3$ (40) and $1^6$ (1) give $225 = (5!!)^2 = 15^2$; for $n = 7$ the count is $7 \cdot 225 = 1575$.

The last result of the section changes the point of view. Writing a permutation in cycle form and then forgetting the brackets gives a word, and a well chosen convention makes the brackets recoverable from the word. The records of that word, studied in Section 6.3, are the starts of the cycles.

**Definition P3.6.18 (the canonical cycle form).** The *canonical cycle form* of $\pi \in S_n$ is the cycle form in which each cycle is written beginning with its largest element, and the cycles are listed in increasing order of their first elements. The word $\hat\pi$ obtained by erasing the brackets is the *fundamental word* of $\pi$.

Lean: no statement in the project (not yet stated).

**Example P3.6.19.** For $\pi = 2\,5\,1\,4\,3$ the cycles $(1\,2\,5\,3)$ and $(4)$ are written $(5\,3\,1\,2)$ and $(4)$ and listed as $(4)(5\,3\,1\,2)$, so $\hat\pi = 4\,5\,3\,1\,2$.

**Example P3.6.20.** For $\pi = 3\,4\,1\,2\,6\,5$ the cycles become $(3\,1)$, $(4\,2)$ and $(6\,5)$, already in the right order, so $\hat\pi = 3\,1\,4\,2\,6\,5$.

An entry of a word is a *left-to-right maximum* when it is larger than every entry before it; the first entry always is. The next theorem is stated with this term, which Section 6.3 treats as the record.

**Theorem P3.6.21 (the fundamental correspondence).** The map $\pi \mapsto \hat\pi$ is a bijection of $S_n$ onto the set of words of $[n]$ with distinct letters, that is, onto $S_n$. The first elements of the cycles of the canonical form are exactly the left-to-right maxima of $\hat\pi$. Hence $c(\pi)$ is the number of left-to-right maxima of $\hat\pi$.

Lean: no statement in the project (not yet stated).

The inverse is easy to run: cut the word just before each left-to-right maximum and read the pieces as cycles. The reason it works is that, by the convention, the leaders of the cycles increase, so each of them beats everything that came before it, while no other element does.

**Example P3.6.22.** The word $3\,6\,1\,5\,2\,7\,4$ has the left-to-right maxima $3, 6, 7$. Cutting before them gives $(3)(6\,1\,5\,2)(7\,4)$. This is the permutation with $3 \mapsto 3$, $6 \mapsto 1 \mapsto 5 \mapsto 2 \mapsto 6$ and $7 \mapsto 4 \mapsto 7$, the word $\pi = 5\,6\,3\,7\,2\,1\,4$, with three cycles.

### Proof

Theorem (permutations are sets of cycles). The idea is that $\pi$ is injective, so the path of $x$ cannot enter a loop that does not contain $x$. Fix $x$ and consider $x, \pi(x), \pi^2(x), \dots$. The set $[n]$ is finite, so two of these are equal. Let $s < t$ be a pair with $\pi^s(x) = \pi^t(x)$ and $t$ least. If $s > 0$, then $\pi^{s-1}(x) = \pi^{t-1}(x)$ because $\pi$ is injective, which contradicts the choice of $t$. So $s = 0$, the path returns to $x$ at the step $m = t$, and $x, \pi(x), \dots, \pi^{m-1}(x)$ are distinct. Write $y \sim x$ when $y = \pi^i(x)$ for some $i \ge 0$. This relation is reflexive and transitive. It is symmetric as well, because $x = \pi^m(x) = \pi^{m-i}(y)$ for $y = \pi^i(x)$ with $0 \le i < m$. So $\sim$ partitions $[n]$, its classes are the cycles, and on each class $\pi$ acts as the cyclic shift. Conversely, a partition with a cyclic arrangement $(x_1 \cdots x_m)$ of each block defines $\pi(x_i) = x_{i+1}$ and $\pi(x_m) = x_1$, and $\pi$ is the only permutation with these cycles. Finally a cyclic arrangement of a block with $m$ elements is determined by listing it from the smallest element, followed by the other $m-1$ in any order, so there are $(m-1)!$. $\square$

Theorem (multiplying by a transposition). The idea is to follow the path in both words. Suppose first that $i$ and $j$ lie in one cycle of $\pi$, written $(i\ x_1 \cdots x_r\ j\ y_1 \cdots y_t)$ with $r, t \ge 0$, so that $\pi(i) = x_1$ (or $j$ if $r = 0$), $\pi(j) = y_1$ (or $i$ if $t = 0$). In $\pi'$ the image of $i$ is $\pi(j)$ and the image of $j$ is $\pi(i)$, so $\pi'$ has the two cycles $(i\ y_1 \cdots y_t)$ and $(j\ x_1 \cdots x_r)$ and agrees with $\pi$ elsewhere. This is one cycle more. Suppose now that $i$ and $j$ lie in different cycles $(i\ x_1 \cdots x_r)$ and $(j\ y_1 \cdots y_t)$. Then in $\pi'$ the path from $i$ is $i \mapsto y_1 \mapsto \cdots \mapsto y_t \mapsto j \mapsto x_1 \mapsto \cdots \mapsto x_r \mapsto i$, a single cycle, so the two cycles have merged and there is one cycle fewer. $\square$

Theorem (the cycle series). The idea is to find the equation $F' = \bigl(\sum_j u_j z^{j-1}\bigr)F$ by looking at the cycle of the smallest label and then to solve it. Let $n \ge 0$ and consider the permutations of $\{1, \dots, n+1\}$. The cycle that contains $1$ has some length $j$ with $1 \le j \le n+1$. Its other $j - 1$ elements are chosen from $\{2, \dots, n+1\}$ in $\binom{n}{j-1}$ ways and arranged after $1$ in $(j-1)!$ ways, and the remaining $n + 1 - j$ elements carry an arbitrary permutation. The weight of the whole is $u_j$ times the weight of the rest, so
$$F_{n+1} = \sum_{j=1}^{n+1} u_j \binom{n}{j-1}(j-1)!\,F_{n+1-j}.$$
Let $F(z) = \sum_n F_n z^n/n!$ and $U(z) = \sum_{j \ge 1} u_j z^j/j$. Then $U'(z) = \sum_{j \ge 1} u_j z^{j-1}$, and the coefficient of $z^n/n!$ in $U'F$ is $\sum_{j} u_j \frac{n!}{(j-1)!(n+1-j)!}\cdot (j-1)!\,F_{n+1-j}$, since $u_j z^{j-1}$ has the coefficient $u_j (j-1)!$ against $z^{j-1}/(j-1)!$. This is the sum above, so $F' = U'F$ by the rule of Theorem P3.4.4 for $\widehat A\,'$ and the product rule of Theorem P3.4.7. On the other side $\frac{d}{dz}e^{U} = U'e^{U}$ by Theorem P3.2.28 (the series have their coefficients in the ring of polynomials in the $u_j$, which contains $\mathbb Q$, and the rules of Chapter 2 hold over any such ring). Both $F$ and $e^U$ have constant term $1$. The relation $G' = U'G$ with $G(0) = 1$ determines the coefficients of $G$ one after the other, since $G'$ has the coefficient $g_{n+1}$ against $z^n/n!$ and $U'G$ has a coefficient that involves only $g_0, \dots, g_n$. Hence $F = e^U$. $\square$

Theorem (counting by cycle type). By the previous theorem, $F = \exp\bigl(\sum_j u_j z^j/j\bigr) = \prod_{j} \exp(u_j z^j/j)$ by Theorem P3.2.28, rule 2. Expand each factor: $\exp(u_jz^j/j) = \sum_{c \ge 0} \frac{u_j^c z^{jc}}{j^c\,c!}$. The coefficient of $u_1^{c_1}u_2^{c_2}\cdots$ in the product is the product of the coefficients $z^{jc_j}/(j^{c_j}c_j!)$, namely $z^{\sum jc_j}/\prod_j j^{c_j}c_j!$. On the other side, $F_n = \sum N(c)\,u_1^{c_1}u_2^{c_2}\cdots$ with $N(c)$ the number of permutations of the type $c$, so the coefficient of $u_1^{c_1}u_2^{c_2}\cdots z^n$ in $F$ is $N(c)/n!$. For $\sum jc_j = n$ comparison gives $N(c)/n! = 1/\prod_j j^{c_j}c_j!$. $\square$

Corollary (the number of cycles). Put $u_j = u$ for all $j$. Then $U = u\sum_j z^j/j = uL$ with $L = \ln\frac{1}{1-z}$. Now $U' = u/(1-z)$, so the equation $F' = U'F$ of the previous proof reads $(1-z)F' = uF$. The coefficient of $z^n/n!$ in $F'$ is $F_{n+1}$, in $zF'$ it is $nF_n$, so $F_{n+1} - nF_n = uF_n$, that is $F_{n+1} = (u+n)F_n$ with $F_0 = 1$. Induction on $n$ gives $F_n = u(u+1)\cdots(u+n-1)$. The coefficient of $u^k$ in $F_n$ is the number of permutations with $k$ cycles, which is $\bigl[{n \atop k}\bigr]$ by Definition P3.4.41, so the identity just proved is a combinatorial proof of the second identity of Theorem P3.4.50. For the moments let $P(u) = \prod_{j=0}^{n-1}(u+j)$. Then $P'/P = \sum_j 1/(u+j)$ and $(P'/P)' = -\sum_j 1/(u+j)^2$, valid as identities of rational functions, hence at $u = 1$. Since $P(1) = n!$, $P'(1)/n! = \sum_{j=0}^{n-1}\frac{1}{1+j} = H_n$ is the mean. The second factorial moment is $P''(1)/n!$, and $P''/P = (P'/P)' + (P'/P)^2$ gives $P''(1)/n! = -H_n^{(2)} + H_n^2$. The variance is $P''(1)/n! + H_n - H_n^2 = H_n - H_n^{(2)}$. $\square$

Theorem (cycles of restricted length). The displayed series is the theorem on the cycle series with $u_j = 1$ for $j \in \Omega$ and $u_j = 0$ otherwise, because a permutation with a cycle of forbidden length then has weight $0$ and the others have weight $1$. For the cases: (1) $\sum_{j \ge 2} z^j/j = L - z$, so the series is $e^{L - z} = e^{L}e^{-z} = e^{-z}/(1-z)$, by Theorem P3.2.28 and $e^L = 1/(1-z)$. (2) Here $U = z + z^3/3$, $U' = 1 + z^2$, and $F' = (1 + z^2)F$ gives $F_{n+1} = F_n + \binom{n}{2}\cdot 2!\,F_{n-2} = F_n + n(n-1)F_{n-2}$, since $z^2$ has the coefficient $2$ against $z^2/2!$. (3) and (4) are about square roots. For odd lengths, $\sum_{j \text{ odd}} z^j/j = \frac12\bigl(L(z) - L(-z)\bigr)$, where $L(-z) = \sum (-1)^j z^j/j$, because the terms with even $j$ cancel in the difference and the odd terms double. Let $S$ be the exponential of this series. Then $S^2 = e^{L(z)}e^{-L(-z)} = \frac{1}{1-z}\cdot(1+z)$, since $e^{L(-z)} = 1/(1+z)$. Consider $T = (1+z)B_{-1/2}(-z^2)$, with $B_r$ the binomial series of Definition P3.2.42. By the identity of Vandermonde, Theorem P3.2.45, $B_{-1/2}B_{-1/2} = B_{-1}$, so $T^2 = (1+z)^2/(1-z^2) = (1+z)/(1-z)$ and $T(0) = 1$. Two series with the same square and the same constant term $1$ are equal, because $S^2 - T^2 = (S - T)(S+T) = 0$ and $S + T$ has constant term $2$, hence an inverse. So $S = T$. Now $\binom{-1/2}{m} = \frac{(-1)(-3)\cdots(-(2m-1))}{2^m m!} = (-1)^m\frac{(2m)!}{4^m (m!)^2}$ (the odd numbers $1 \cdot 3 \cdots (2m-1) = (2m)!/(2^m m!)$), so $B_{-1/2}(-z^2) = \sum_m \binom{2m}{m}4^{-m}z^{2m}$. The coefficient of $z^{2m}$ in $T$ is $\binom{2m}{m}4^{-m}$, and the coefficient of $z^{2m+1}$ is the same. Multiply by $n!$: for $n = 2m$, $(2m)!\binom{2m}{m}4^{-m} = \bigl(\frac{(2m)!}{2^m m!}\bigr)^2 = ((2m-1)!!)^2$, and for $n = 2m+1$ it is $(2m+1)$ times this. For even lengths, $\sum_{j \text{ even}} z^j/j = \sum_m z^{2m}/(2m) = \frac12 L(z^2)$, and the exponential $T_0$ of it has $T_0^2 = e^{L(z^2)} = 1/(1-z^2)$ and $T_0(0) = 1$, so $T_0 = B_{-1/2}(-z^2)$ by the argument just given, with the coefficient $\binom{2m}{m}4^{-m}$ at $z^{2m}$ and $0$ at odd powers. $\square$

Theorem (the fundamental correspondence). The idea is that the left-to-right maxima of $\hat\pi$ are the leaders of the cycles, which marks where to cut. In the canonical form the first element of a cycle is its largest element, and the leaders increase from cycle to cycle. Consider a leader $a$. The entries before it in $\hat\pi$ belong to earlier cycles, each of which has its leader, smaller than $a$, as its largest element; so all of them are smaller than $a$, and $a$ is a left-to-right maximum. Consider an entry $b$ that is not a leader. It follows the leader of its own cycle, which is larger than $b$, so $b$ is not a left-to-right maximum. Hence the leaders are exactly the left-to-right maxima. To invert the map, let a word of $[n]$ be given, and cut it before each of its left-to-right maxima. Each piece begins with its largest element, because the next left-to-right maximum is the first entry to exceed the current one, and the leaders increase. So the pieces, read as cycles, form a canonical cycle form, and the permutation of this form maps to the given word. The canonical form is determined by $\pi$, and the cutting is determined by the word, so each construction undoes the other. $\square$

### Examples

**Example P3.6.23 (a permutation of order three).** A permutation $\pi$ satisfies $\pi^3 = \mathrm{id}$ exactly when each of its cycles has length $1$ or $3$, because $\pi^3 = \mathrm{id}$ forces the length of each cycle to divide $3$, and a cycle of length $1$ or $3$ is undone by three steps. By case 2 of the theorem on restricted lengths, $a_0 = a_1 = a_2 = 1$ (the identity is the only such permutation of at most two objects) and $a_3 = a_2 + 2\cdot 1\cdot a_0 = 3$, then $a_4 = a_3 + 3 \cdot 2 \cdot a_1 = 9$, $a_5 = a_4 + 4 \cdot 3 \cdot a_2 = 21$ and $a_6 = a_5 + 5 \cdot 4 \cdot a_3 = 81$. For $n = 6$ the cycle types $1^6$, $3^1 1^3$ and $3^2$ give $1 + 720/18 + 720/18 = 1 + 40 + 40 = 81$, as they should.

**Example P3.6.24 (a random permutation and its cycles).** In $S_n$ the average number of cycles of length exactly $j$ is $1/j$ for each $j \le n$. To see it, differentiate $F = \exp(\sum_i u_i z^i/i)$ with respect to $u_j$ and put every $u_i = 1$. On the side of the permutations this adds up the number of $j$-cycles over $S_n$, and on the side of the series it gives $\frac{z^j}{j}\cdot\frac{1}{1-z}$, which has the coefficient $1/j$ at $z^n$ for $n \ge j$. So the total over $S_n$ is $n!/j$ and the average is $1/j$. Check for $n = 4$ and $j = 2$: the types $2^1 1^2$ (six permutations, one $2$-cycle each) and $2^2$ (three permutations, two each) give $6 + 6 = 12 = 4!/2$.

### Exercises

Exercises 1 and 2 practise the cycle form and the fundamental correspondence, and Exercise 3 the formula for the cycle type. Exercises 5 and 7 are structural facts that are best proved without series, and Exercise 7 is the natural test of the transposition theorem. Exercises 4, 6, 8 and 9 choose the weights $u_j$ of the cycle series in new ways, and Exercise 6 shows that an identity of formal series can still decide a limit. Exercise 10 joins the mean number of $j$-cycles of Example P3.6.24 to a pigeonhole remark and finds the law of the longest cycle when it is longer than $n/2$.

1. [10] Find the cycle form, the cycle type and the canonical cycle form of the permutation $4\,7\,3\,1\,6\,2\,5$, and check that the number of its left-to-right maxima in the fundamental word is $c(\pi)$.
2. [10] Which permutation of $[7]$ has the fundamental word $2\,5\,1\,6\,4\,3\,7$? Write it as a word.
3. [M15] Find the number of permutations of $[8]$ with the cycle type $4^1 2^1 1^2$, and check the formula of the theorem for $n = 4$ by adding the counts of all five types.
4. [M20] Show that $\pi^4 = \mathrm{id}$ exactly when every cycle of $\pi$ has length $1$, $2$ or $4$. Find the exponential series of the number $a_n$ of such $\pi \in S_n$, a recurrence for $a_n$, and the values for $n \le 6$.
5. [M20] Show that for each $k$ with $1 \le k \le n$ exactly $(n-1)!$ permutations of $[n]$ have a cycle of length $k$ through the element $1$. What does this say about the probability that $1$ is a fixed point?
6. [M22] Fix $j \ge 1$. Show that the permutations of $[n]$ with no cycle of length $j$ have the exponential series $e^{-z^j/j}/(1-z)$, and that the fraction of such permutations in $S_n$ is $\sum_{0 \le i \le n/j} (-1)^i/(j^i\,i!)$. What is its limit as $n \to \infty$? Find the number for $j = 2$ and $n = 4$, and check it by listing the cycle types.
7. [M22] Use the theorem on multiplying by a transposition to show that for $n \ge 2$, exactly half of the permutations of $[n]$ have $1$ and $2$ in the same cycle.
8. [M25] Let $d_{n,k}$ be the number of permutations of $[n]$ with $k$ cycles, all of length at least $2$. Show that $\sum_n d_{n,k}z^n/n! = \frac{1}{k!}\bigl(\ln\frac{1}{1-z} - z\bigr)^k$, and compute $d_{5,2}$ and $d_{6,2}$.
9. [M25] Show that the number of permutations of $[n]$ whose cycle lengths are all different has the series $\prod_{j \ge 1}\bigl(1 + z^j/j\bigr)$, and find the counts for $n = 1, \dots, 6$.
10. [M28] A permutation of $[n]$ has at most one cycle of length greater than $n/2$. Use this and Example P3.6.24 to prove that the probability that a random permutation of $[n]$ has a cycle longer than $n/2$ is $\sum_{j > n/2} 1/j$, and evaluate the number of such permutations for $n = 5$ and $n = 6$.

### Lean

Mathlib has the cycle type of a permutation, the count of permutations of a given cycle type (with the fixed points left out of the type), the sign of a permutation as a product over its cycle type, and the count of derangements. The Lean project states the rising-factorial expansion in the Stirling numbers of the first kind. Neither has the theorem that a permutation is a set of cycles in the form of this section, the exponential series, the fundamental correspondence or the count $(m-1)!$ of cyclic arrangements, so the results of this section are not machine checked in the project.

### Notes and history

TAOCP treats the cycles of a permutation in Section 1.3.3, where the same correspondence between the cycle form and a word appears. The series $\exp(\sum u_jz^j/j)$ is the form in which the cycle index of the symmetric group enters Chapter 10; the weights $u_j$ are the variables of the cycle index. The correspondence of the last theorem, which turns cycles into records, is usually attributed to Foata and is called the fundamental transformation.

In Chapter 5 the exponential series of this section is the set construction applied to the class of cycles, whose series is $\ln\frac{1}{1-z}$; the proof above avoids the construction by using the first-block recurrence of Theorem P3.4.33, which is the same argument.
