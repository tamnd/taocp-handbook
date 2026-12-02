---
title: Inversions
follows: "5.1.1"
nodes: [5.1.1-def-inversion, 5.1.1-thm-table-bijection, 5.1.1-alg-table, 5.1.1-alg-from-table, 5.1.1-def-inverse, 5.1.1-thm-rothe, 5.1.1-thm-rodrigues, 5.1.1-thm-recurrence, 5.1.1-thm-pentagonal-formula, 5.1.1-thm-moments, 5.1.1-thm-normal, 5.1.1-def-index, 5.1.1-alg-split, 5.1.1-thm-macmahon, 5.1.1-thm-foata, 5.1.1-thm-distance]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Inversions

### Overview

An inversion of a permutation is a pair of entries that are out of order: a larger entry stands to the left of a smaller one. The number of inversions is the amount of disorder that a sort has to remove. A sort that moves entries one step at a time needs at least one move for each inversion, and a method such as straight insertion needs about that many. So the distribution of the number of inversions over the $n!$ permutations is the first thing to know about the cost of such a method.

The section does three jobs. It codes a permutation by a table of $n$ small numbers, one for each value, so that the number of inversions is the sum of the table. It counts the permutations with exactly $k$ inversions, which gives an exact formula, a mean, a variance and a normal limit. It then compares the inversions with a second statistic, the index of MacMahon, and shows that the two have the same distribution and in fact a symmetric joint distribution.

The book prints one table, $I_n(k)$ for $n\le6$, and states the formulas without a long derivation. This chapter proves each formula, and the tables are longer.

### The ideas

**The inversion table.** For each value $j$, count the entries that are larger than $j$ and stand to the left of $j$. The list $b_1\ldots b_n$ of these counts is the inversion table. The entry $b_j$ lies between $0$ and $n-j$, since only $n-j$ values are larger than $j$. The sum of the entries is the number of inversions, because every inversion is counted once, at its smaller entry.

**One-to-one coding.** Every table with $0\le b_j\le n-j$ is the table of exactly one permutation. Insert the values in the order $n,n-1,\ldots,1$ and put $j$ behind $b_j$ entries. Since the $b_j$ are free, the generating function of the number of inversions is a product, and this product is the formula of Rodrigues.

**Two steps in the analysis.** The generating function step turns the product into exact numbers: the recurrence for $I_n(k)$, the formula by pentagonal numbers, the mean and the variance. The asymptotic step turns the same product into limits: a normal limit, which holds because the $b_j$ are independent and bounded, and the leading term of $I_n(k)$ for a fixed $k$.

**The index.** The index of a permutation is the sum of the positions $j$ with $a_j>a_{j+1}$. It looks unrelated to the inversions, but a stable sort of $n$-tuples of integers shows that the two statistics have the same generating function. The pair (inversions, index) has a joint distribution that is symmetric.

### Definitions, results and proofs

**Definition C5.5.1.1.1 (inversion and inversion table, TAOCP Section 5.1.1).** Let $a_1a_2\ldots a_n$ be a permutation of $\{1,\ldots,n\}$. An inversion is a pair of positions $i<k$ with $a_i>a_k$. The inversion table is the list $b_1b_2\ldots b_n$, where $b_j$ is the number of entries to the left of the entry $j$ that are larger than $j$. The number of inversions is $\operatorname{inv}(a)$.

Node: 5.1.1-def-inversion · Lean: `TAOCP.S5_1_1.inversions`, `TAOCP.S5_1_1.inv`, `TAOCP.S5_1_1.invTable`

*Explanation.* Each inversion $(a_i,a_k)$ with $i<k$ is counted in $b_{a_k}$ and in no other entry, so $\operatorname{inv}(a)=b_1+\cdots+b_n$. A permutation has no inversion if and only if it is the identity $12\ldots n$, and it has $\binom n2$ inversions if and only if it is $n\ldots21$.

*Example 1.* Take $a=4\,7\,2\,6\,1\,5\,3$. The entries left of $1$ are $4,7,2,6$, all larger, so $b_1=4$. Left of $2$: $4,7$, so $b_2=2$. Left of $3$: $4,7,6,5$ are all larger than $3$, so $b_3=4$. Left of $4$: nothing, so $b_4=0$. Left of $5$: $4,7,2,6,1$, of which $7$ and $6$ are larger, so $b_5=2$. Left of $6$: $7$ is larger, so $b_6=1$. Left of $7$: nothing, so $b_7=0$. The table is $4\,2\,4\,0\,2\,1\,0$ with sum $13$, and $a$ has $13$ inversions.

*Example 2.* Take $a=2\,5\,1\,4\,3$. Then $b_1=2$ (the entries $2,5$), $b_2=0$, $b_3=2$ (the entries $5,4$), $b_4=1$ (the entry $5$) and $b_5=0$. The table is $2\,0\,2\,1\,0$ with sum $5$. The inversions are $(2,1)$, $(5,1)$, $(5,4)$, $(5,3)$ and $(4,3)$.

**Theorem C5.5.1.1.2 (the table is a one-to-one code, TAOCP Section 5.1.1, eqs. (2) and (3)).** For $n\ge1$, the map from a permutation to its inversion table is a one-to-one map of the $n!$ permutations of $\{1,\ldots,n\}$ onto the $n!$ tuples $b_1\ldots b_n$ of integers with $0\le b_j\le n-j$.

Node: 5.1.1-thm-table-bijection · Lean: `TAOCP.S5_1_1.invTable_lt`, `TAOCP.S5_1_1.invTable_injective`, `TAOCP.S5_1_1.invTableEquiv`

*Explanation.* The theorem says that the $b_j$ can be chosen freely and independently inside their ranges. The count $\prod_{j=1}^{n}(n-j+1)=n!$ agrees with the number of permutations. For $n=3$ the six tables $000,010,100,200,110,210$ belong to the permutations $123,132,213,231,312,321$ in this order.

*Example 1.* The table $2\,0\,2\,1\,0$ of the permutation $2\,5\,1\,4\,3$ has $b_1=2\le4$, $b_2=0\le3$, $b_3=2\le2$, $b_4=1\le1$ and $b_5=0\le0$, so it is a legal table. The table $0\,0\,3\,1\,0$ is not legal for $n=5$, because $b_3=3>n-3=2$.

*Example 2.* The tuple $1\,1\,1\,1$ is not a table for $n=4$, because $b_4=1>0$. The tuple $1\,1\,1\,0$ is a table. Insert the values in the order $4,3,2,1$, each one behind $b_j$ of the entries present. Start with $4$. Put $3$ behind one entry: $4\,3$. Put $2$ behind one entry: $4\,2\,3$. Put $1$ behind one entry: $4\,1\,2\,3$. This permutation has the table $b_1=1$ (the entry $4$), $b_2=1$, $b_3=1$ and $b_4=0$, as required.

*Proof.* The entries of the table lie in the stated ranges: only $n-j$ values are larger than $j$, so $0\le b_j\le n-j$. For $1\le j\le n$, let $a^{(j)}$ be the subsequence of $a$ that keeps only the entries $\ge j$. In $a^{(j)}$ every entry other than $j$ is larger than $j$, so exactly $b_j$ entries stand before $j$ in $a^{(j)}$. Hence $a^{(j)}$ is the sequence $a^{(j+1)}$ with the entry $j$ inserted behind its first $b_j$ entries. This is possible because $a^{(j+1)}$ has $n-j\ge b_j$ entries.

The one-to-one property follows: $a^{(n)}$ is the single entry $n$, each $a^{(j)}$ is determined by $a^{(j+1)}$ and $b_j$, and $a^{(1)}=a$. For the onto property, take any tuple in the ranges. Build $a^{(n)},a^{(n-1)},\ldots,a^{(1)}$ by the insertion rule. The result is a permutation. Its table is the given tuple, because later insertions put only smaller values into the sequence, and these do not change the number of larger entries before $j$. $\blacksquare$

**Definition C5.5.1.1.3 (inverse of a permutation, TAOCP Section 5.1.1, eqs. (4) and (5)).** The inverse of the permutation $a_1\ldots a_n$ is the permutation $a'_1\ldots a'_n$ with $a'_j=k$ if and only if $a_k=j$. It is the permutation that the two-line form gives when the rows are exchanged and the columns are put in increasing order of the new top row.

Node: 5.1.1-def-inverse · Lean: not yet stated

*Explanation.* The inverse tells for each value where it stands: $a'_j$ is the position of the value $j$ in $a$. Hence the inverse of the inverse is $a$. The two statistics $b_j$ (an entry count by value) and $a'_j$ (a position by value) are both indexed by the value.

*Example 1.* For $a=4\,7\,2\,6\,1\,5\,3$ the value $1$ stands at position $5$, the value $2$ at position $3$, and so on. So $a'=5\,3\,7\,1\,6\,4\,2$. The inverse of $a'$ is $a$ again: the value $1$ stands at position $4$ of $a'$, the value $2$ at position $7$, the value $3$ at position $2$, and so on, which gives $4\,7\,2\,6\,1\,5\,3$.

*Example 2.* The permutation $2\,5\,1\,4\,3$ has the inverse $3\,1\,5\,4\,2$: the value $1$ is at position $3$, the value $2$ at position $1$, the value $3$ at position $5$, the value $4$ at position $4$ and the value $5$ at position $2$.

**Theorem C5.5.1.1.4 (Rothe: a permutation and its inverse have the same number of inversions, TAOCP Section 5.1.1).** For every permutation $a$ with inverse $a'$, $\operatorname{inv}(a')=\operatorname{inv}(a)$.

Node: 5.1.1-thm-rothe · Lean: `TAOCP.S5_1_1.inv_symm`

*Explanation.* The inversions of $a$ are pairs of positions, and those of $a'$ are pairs of values of $a$. The proof pairs the two kinds one for one. The permutations $4\,7\,2\,6\,1\,5\,3$ and $5\,3\,7\,1\,6\,4\,2$ both have $13$ inversions, and $2\,5\,1\,4\,3$ and $3\,1\,5\,4\,2$ both have $5$.



*Example 1.* The permutation $a=3\,1\,4\,2$ has the inversions at the position pairs $(1,2)$, $(1,4)$ and $(3,4)$, with the entries $(3,1)$, $(3,2)$ and $(4,2)$. Its inverse is $a'=2\,4\,1\,3$ with the inversions $(2,1)$, $(4,1)$ and $(4,3)$. The proof below maps the first inversion of $a$ to $(2,1)$, the second to $(4,1)$ and the third to $(4,3)$.

*Example 2.* The board of dots shows the same fact. Put a dot in row $i$ and column $a_i$, and put a cross in each square $(i,j)$ with $j<a_i$ that has a dot below it in column $j$. Each cross is an inversion, with the smaller entry $j$ at the dot below. For $a=3\,1\,4\,2$ the board is on the left, and for the inverse $a'=2\,4\,1\,3$ on the right. The right board is the left board with rows and columns exchanged, and both have $3$ crosses.

```text
  a = 3 1 4 2          a' = 2 4 1 3
  x x o .              x o . .
  o . . .              x . x o
  . x . o              o . . .
  . o . .              . . o .
```

*Proof.* Let $(i,k)$ be an inversion of $a$, so $i<k$ and $a_i>a_k$. Put $u=a_k$ and $v=a_i$, so that $u<v$. By the definition of the inverse, $a'_u=k$ and $a'_v=i$. Hence $u<v$ and $a'_u=k>i=a'_v$, and $(u,v)$ is an inversion of $a'$. The map $(i,k)\mapsto(a_k,a_i)$ is one to one, because $(i,k)$ is recovered as $(a'_v,a'_u)$. The same argument applied to $a'$ in place of $a$ gives a one-to-one map from the inversions of $a'$ to those of $a''=a$. So the two sets of inversions have the same size. $\blacksquare$

#### The generating function step

The plan of the analysis is as follows. First, the number $I_n(k)$ of permutations of $n$ elements with $k$ inversions is the coefficient of $z^k$ in a product of $n$ simple polynomials (the theorem of Rodrigues). Second, the product gives a recurrence for $I_n(k)$ and a symmetry. Third, a classical series for $\prod(1-z^m)$ turns the product into a sum of binomial coefficients with about $1.6\sqrt k$ terms. Fourth, the product form of the probability generating function gives the mean and the variance. Each step is an identity between power series, and no limit is taken. The limits come in the next heading.

**Theorem C5.5.1.1.5 (Rodrigues, TAOCP Section 5.1.1, eqs. (6) to (8)).** Let $I_n(k)$ be the number of permutations of $\{1,\ldots,n\}$ with $k$ inversions and $G_n(z)=\sum_kI_n(k)z^k$. Then $$G_n(z)=(1+z+\cdots+z^{n-1})\cdots(1+z)(1)=\prod_{m=1}^{n}\frac{1-z^m}{1-z},$$ and $I_n\!\left(\binom n2-k\right)=I_n(k)$ for all $k$.

Node: 5.1.1-thm-rodrigues · Lean: `TAOCP.S5_1_1.genFun_eq_prod` (partial)

*Explanation.* The product has $n$ factors, one for each entry of the inversion table, and the factor of $b_j$ is the sum of $z^{b}$ over its range $0\le b\le n-j$. The symmetry says that the list $I_n(0),I_n(1),\ldots$ reads the same from both ends.

*Example 1.* For $n=3$ the product is $(1+z+z^2)(1+z)(1)=1+2z+2z^2+z^3$. So $I_3(0),\ldots,I_3(3)$ are $1,2,2,1$, which is symmetric about $\binom32/2=1.5$.

*Example 2.* For $n=4$ the product is $(1+2z+2z^2+z^3)(1+z+z^2+z^3)$. The coefficients of $z^0,\ldots,z^6$ are $1$, $1+2=3$, $1+2+2=5$, $1+2+2+1=6$, $2+2+1=5$, $2+1=3$ and $1$. So $I_4=1,3,5,6,5,3,1$, and the sum is $24=4!$.

*Proof.* By Theorem C5.5.1.1.2 each permutation $a$ has exactly one table $b_1\ldots b_n$ in the ranges $0\le b_j\le n-j$, and $\operatorname{inv}(a)=\sum_jb_j$. So $G_n(z)=\sum_bz^{b_1+\cdots+b_n}$ over all legal tables, and the sum over the independent entries is the product of the sums $\sum_{b=0}^{n-j}z^b=1+z+\cdots+z^{n-j}$ for $j=1,\ldots,n$. Since $1+z+\cdots+z^{m-1}=(1-z^m)/(1-z)$, the second form follows. For the symmetry, the map $b_j\mapsto(n-j)-b_j$ is a one-to-one map of the set of legal tables onto itself. It changes the sum $\sum b_j$ to $\binom n2-\sum b_j$, since $\sum_j(n-j)=\binom n2$. So the permutations with $k$ inversions and those with $\binom n2-k$ inversions are equally many. $\blacksquare$

**Theorem C5.5.1.1.6 (the recurrence for $I_n(k)$, TAOCP Section 5.1.1, eq. (9)).** For $n\ge2$ and $0\le k<n$, $I_n(k)=I_n(k-1)+I_{n-1}(k)$, with $I_n(-1)=0$. For every $k\ge0$ the full relation is $I_n(k)=I_n(k-1)+I_{n-1}(k)-I_{n-1}(k-n)$, with $I_m(r)=0$ for $r<0$.

Node: 5.1.1-thm-recurrence · Lean: not yet stated

*Explanation.* Below the zigzag line of Table 1, each entry is the sum of the entry to its left and the entry above it. The line is the place where $k$ reaches $n$.

*Example 1.* For $n=6$ and $k=5<6$: $I_6(5)=I_6(4)+I_5(5)=49+22=71$, and Table 1 has $I_6(5)=71$.

*Example 2.* For $n=5$ and $k=5$ the short rule fails: $I_5(4)+I_4(5)=20+3=23$, but $I_5(5)=22$. The full relation subtracts $I_4(0)=1$ and gives $23-1=22$.

*Proof.* From the first form of Theorem C5.5.1.1.5, $G_n(z)=(1+z+\cdots+z^{n-1})G_{n-1}(z)$. Multiply by $1-z$: $(1-z)G_n(z)=(1-z^n)G_{n-1}(z)$. The coefficient of $z^k$ on the left is $I_n(k)-I_n(k-1)$, and on the right it is $I_{n-1}(k)-I_{n-1}(k-n)$. For $k<n$ the last term is zero, because the index is negative. $\blacksquare$

*Table 1.* The numbers $I_n(k)$ for $n\le8$, computed from the product of Theorem C5.5.1.1.5 and checked by listing all permutations. Each row lists $I_n(0),I_n(1),\ldots,I_n\!\left(\binom n2\right)$.

| $n$ | $I_n(0),I_n(1),\ldots$ | total |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1, 1 | 2 |
| 3 | 1, 2, 2, 1 | 6 |
| 4 | 1, 3, 5, 6, 5, 3, 1 | 24 |
| 5 | 1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1 | 120 |
| 6 | 1, 5, 14, 29, 49, 71, 90, 101, 101, 90, 71, 49, 29, 14, 5, 1 | 720 |
| 7 | 1, 6, 20, 49, 98, 169, 259, 359, 455, 531, 573, 573, 531, 455, 359, 259, 169, 98, 49, 20, 6, 1 | 5040 |
| 8 | 1, 7, 27, 76, 174, 343, 602, 961, 1415, 1940, 2493, 3017, 3450, 3736, 3836, 3736, 3450, 3017, 2493, 1940, 1415, 961, 602, 343, 174, 76, 27, 7, 1 | 40320 |

The formula of the next theorem needs one classical series. Euler found that $\prod_{m\ge1}(1-z^m)=\sum_{j\in\mathbb Z}(-1)^jz^{j(3j-1)/2}=1-z-z^2+z^5+z^7-z^{12}-z^{15}+z^{22}+z^{26}-\cdots$. The exponents $0,1,2,5,7,12,15,22,26,\ldots$ are the generalized pentagonal numbers $g_j=j(3j-1)/2$ for $j=0,1,-1,2,-2,\ldots$ taken in the order $0,1,2,5,7,\ldots$. The proof of Franklin pairs off the partitions of $m$ into distinct parts by the parity of the number of parts, and only the partitions with $m=g_j$ stay unpaired. The proof is long, and the book gives it as the hint of its exercise 14 of Section 5.1.1. The handbook states the series as a known fact and checks it by a program to degree $60$: the nonzero coefficients up to $z^{60}$ are $\pm1$ at exactly $13$ exponents, namely $0,1,2,5,7,12,15,22,26,35,40,51,57$, with the signs $+,-,-,+,+,-,-,+,+,-,-,+,+$.

*Table 2.* The numbers $f_k(m)$ of partitions of $m$ into $k$ distinct parts, and the signed sum $\sum_k(-1)^kf_k(m)$. The sum is $0$ unless $m$ is a generalized pentagonal number $g_j$, and then it is $(-1)^j$.

| $m$ | $f_1,f_2,\ldots$ | signed sum | reason |
|---|---|---|---|
| 10 | 1, 4, 4, 1 | $-1+4-4+1=0$ | $10$ is not pentagonal |
| 12 | 1, 5, 7, 2 | $-1+5-7+2=-1$ | $12=g_{3}$ |
| 15 | 1, 7, 12, 6, 1 | $-1+7-12+6-1=-1$ | $15=g_{-3}$ |

**Theorem C5.5.1.1.7 (the formula for $I_n(k)$ by pentagonal numbers, TAOCP Section 5.1.1, eq. (10)).** For $1\le k\le n$, $$I_n(k)=\sum_{j\in\mathbb Z,\ g_j\le k}(-1)^j\binom{n+k-g_j-1}{k-g_j},\qquad g_j=\frac{j(3j-1)}2.$$ The sum has about $1.6\sqrt k$ terms. For $k>n$ the formula can fail.

Node: 5.1.1-thm-pentagonal-formula · Lean: not yet stated

*Explanation.* The first two terms, for $g=0$ and $g=1$, add to $\binom{n+k-2}{k}$ by the rule of Pascal. So the sum starts $\binom{n+k-2}k-\binom{n+k-3}{k-2}+\binom{n+k-6}{k-5}+\binom{n+k-8}{k-7}-\cdots$. The count of terms is the number of generalized pentagonal numbers up to $k$. Since $g_j\approx3j^2/2$, the condition $g_j\le k$ holds for $|j|\lesssim\sqrt{2k/3}$, that is, for about $2\sqrt{2k/3}\approx1.63\sqrt k$ values of $j$.

*Example 1.* For $n=5$ and $k=4$ the generalized pentagonal numbers up to $4$ are $0,1,2$ with the signs $+,-,-$. So $I_5(4)=\binom84-\binom73-\binom62=70-35-15=20$, which agrees with Table 1.

*Example 2.* For $n=9$ and $k=7$ the numbers up to $7$ are $0,1,2,5,7$ with the signs $+,-,-,+,+$. So $I_9(7)=\binom{15}7-\binom{14}6-\binom{13}5+\binom{10}2+\binom80=6435-3003-1287+45+1=2191$. The same value comes from the product of Theorem C5.5.1.1.5 for $n=9$. The formula fails for $k>n$: for $n=3$ and $k=4$ it gives $15-10-6=-1$, but $I_3(4)=0$.

*Proof.* By Theorem C5.5.1.1.5, $G_n(z)=(1-z)^{-n}\prod_{m=1}^n(1-z^m)$. The factors $1-z^m$ with $m>n$ change only the coefficients of $z^{n+1},z^{n+2},\ldots$. So for $k\le n$ the coefficient of $z^k$ in $G_n$ is the same as in $(1-z)^{-n}\prod_{m\ge1}(1-z^m)$. By Euler's series this product is $(1-z)^{-n}\sum_j(-1)^jz^{g_j}$. The coefficient of $z^r$ in $(1-z)^{-n}$ is $\binom{n+r-1}{r}$. Taking $r=k-g_j$ gives the formula. $\blacksquare$

*Table 3.* The formula of Theorem C5.5.1.1.7 against the product, for four pairs $(n,k)$. All pairs with $1\le k\le n\le9$ agree. The last row shows the failure for $k>n$.

| $n$ | $k$ | terms, for $g=0,1,2,5,7$ in order | sum | $I_n(k)$ |
|---|---|---|---|---|
| 5 | 4 | 70, -35, -15 | 20 | 20 |
| 6 | 6 | 462, -252, -126, 6 | 90 | 90 |
| 9 | 7 | 6435, -3003, -1287, 45, 1 | 2191 | 2191 |
| 3 | 4 | 15, -10, -6 | -1 | 0 |

**Theorem C5.5.1.1.8 (mean and variance of the number of inversions, TAOCP Section 5.1.1, eqs. (11) to (13)).** For a random permutation of $n$ elements, with all $n!$ outcomes equally likely, the number of inversions has the generating function $g_n(z)=h_1(z)\cdots h_n(z)$ with $h_m(z)=(1+z+\cdots+z^{m-1})/m$. Its mean is $n(n-1)/4$ and its variance is $n(2n+5)(n-1)/72$.

Node: 5.1.1-thm-moments · Lean: `TAOCP.S5_1_1.mean_inv` (partial)

*Explanation.* The factor $h_m$ belongs to a number that is uniform on $\{0,1,\ldots,m-1\}$. The inversion table entry $b_j$ is uniform on $\{0,\ldots,n-j\}$ and the entries are independent, so the number of inversions is a sum of $n$ independent uniform numbers.

*Example 1.* For $n=3$ the mean is $3\cdot2/4=3/2$ and the variance is $3\cdot11\cdot2/72=11/12$. The direct computation from $I_3=1,2,2,1$: the mean is $(0+2+4+3)/6=3/2$, and $E[X^2]=(0+2+8+9)/6=19/6$, so the variance is $19/6-9/4=11/12$.

*Example 2.* For $n=4$ the mean is $3$ and the variance is $4\cdot13\cdot3/72=13/6$. From $I_4=1,3,5,6,5,3,1$: $E[X^2]=(0+3+20+54+80+75+36)/24=268/24=67/6$, and $67/6-9=13/6$.

*Proof.* The generating function $G_n(z)/n!$ is the product of the $h_m$, by Theorem C5.5.1.1.5. A uniform number on $\{0,\ldots,m-1\}$ has mean $(m-1)/2$ and variance $(m^2-1)/12$. The mean and the variance of a sum of independent numbers are the sums. So the mean is $\sum_{m=1}^n(m-1)/2=n(n-1)/4$, and the variance is $\sum_{m=1}^n(m^2-1)/12=\bigl(n(n+1)(2n+1)/6-n\bigr)/12=n(2n^2+3n-5)/72=n(2n+5)(n-1)/72$. $\blacksquare$

*Table 4.* Exact mean and variance of the number of inversions, computed from the lists of Table 1 with exact fractions. They equal the formulas of the theorem.

| $n$ | mean | variance | variance as a decimal |
|---|---|---|---|
| 3 | 3/2 | 11/12 | 0.9167 |
| 4 | 3 | 13/6 | 2.1667 |
| 5 | 5 | 25/6 | 4.1667 |
| 6 | 15/2 | 85/12 | 7.0833 |
| 8 | 14 | 49/3 | 16.3333 |

#### The asymptotic step

The generating function step is exact for each $n$. Two limits follow. The first is the normal law of the number of inversions for large $n$. The second is the size of $I_n(k)$ for a fixed $k$ and large $n$. The plan: for the first, the number of inversions is a sum of independent numbers, each bounded by $n$, and the standard deviation grows like $n^{3/2}$, which is much larger than $n$. This is the condition of Lindeberg, and it holds with an empty exceptional set. For the second, the first term of the formula of Theorem C5.5.1.1.7 dominates.

**Theorem C5.5.1.1.9 (normal limit and the size of $I_n(k)$, added by C5).** Let $X_n$ be the number of inversions of a random permutation of $n$ elements, with mean $\mu_n=n(n-1)/4$ and standard deviation $s_n=\sqrt{n(2n+5)(n-1)/72}$. Then for every real $x$, $P\bigl(X_n\le\mu_n+xs_n\bigr)\to\Phi(x)$ as $n\to\infty$, where $\Phi$ is the standard normal distribution function. Also $s_n\sim n^{3/2}/6$, and for each fixed $k$, $I_n(k)\sim n^k/k!$ as $n\to\infty$.

Node: 5.1.1-thm-normal · Lean: not yet stated

*Explanation.* The average number of inversions is about $n^2/4$ and the spread is about $n^{3/2}/6$. So the spread is small against the mean for large $n$, but large against the number of entries. For a fixed $k$ the number of permutations with $k$ inversions grows like a polynomial of degree $k$ in $n$.

*Example 1.* For $n=10$ the mean is $22.5$ and $s_{10}=\sqrt{10\cdot25\cdot9/72}=\sqrt{31.25}\approx5.590$. The exact value of $P(X_{10}\le18)$ is $0.2422$, and the normal value with the correction of one half is $\Phi\bigl((18.5-22.5)/5.590\bigr)=0.2371$.

*Example 2.* For $k=3$ and $n=100$ the exact count is $I_{100}(3)=\binom{101}3-100=166550$, and $100^3/3!=166666.7$. The ratio is $0.9993$.

*Proof.* The number $X_n$ is the sum of the $n$ independent numbers $b_1,\ldots,b_n$, where $b_j$ is uniform on $\{0,\ldots,n-j\}$. Each centered number satisfies $|b_j-Eb_j|\le n$. From Theorem C5.5.1.1.8, $s_n^2=n(2n+5)(n-1)/72=\frac{n^3}{36}\bigl(1+\frac3{2n}-\frac5{2n^2}\bigr)$, so $s_n\sim n^{3/2}/6$ and $s_n/n\to\infty$. Fix $\varepsilon>0$. For $n$ large, $\varepsilon s_n>n$, so the event $|b_j-Eb_j|>\varepsilon s_n$ is empty for all $j$. Hence the sum in the condition of Lindeberg is zero for large $n$, and the central limit theorem of Lindeberg for triangular arrays gives the normal limit. For the second claim, the formula of Theorem C5.5.1.1.7 holds for $n\ge k$. Its first term is $\binom{n+k-2}{k}=n^k/k!+O(n^{k-1})$. Every other term is $O(n^{k-2})$, and the number of terms does not depend on $n$. So $I_n(k)=n^k/k!+O(n^{k-1})$. $\blacksquare$

*Table 5.* Exact values against the asymptotic formulas. The first part compares $P(X_{10}\le m)$, computed exactly from the row $n=10$ of the product, with the normal value $\Phi\bigl((m+\tfrac12-22.5)/5.590\bigr)$. The second part compares $I_n(k)$ with $n^k/k!$.

| $m$ | exact $P(X_{10}\le m)$ | normal value |
|---|---|---|
| 10 | 0.0143 | 0.0159 |
| 15 | 0.1082 | 0.1052 |
| 18 | 0.2422 | 0.2371 |
| 22 | 0.5000 | 0.5000 |
| 26 | 0.7578 | 0.7629 |
| 30 | 0.9221 | 0.9238 |
| 35 | 0.9917 | 0.9900 |

| $n$ | $I_n(2)$ | ratio to $n^2/2$ | $I_n(3)$ | ratio to $n^3/6$ | $I_n(4)$ | ratio to $n^4/24$ |
|---|---|---|---|---|---|---|
| 10 | 44 | 0.8800 | 155 | 0.9300 | 440 | 1.0560 |
| 100 | 4949 | 0.9898 | 166550 | 0.9993 | 4244525 | 1.0187 |
| 1000 | 499499 | 0.9990 | 166665500 | 1.0000 | 41749457750 | 1.0020 |

The exact variance against $n^3/36$ has the ratio $1+3/(2n)-5/(2n^2)$, which is $1.1250$ for $n=10$, $1.0148$ for $n=100$ and $1.0015$ for $n=1000$.

#### The index and the second statistic

**Definition C5.5.1.1.10 (the index of a permutation, TAOCP Section 5.1.1).** A descent of the permutation $a_1\ldots a_n$ is a position $j$ with $1\le j<n$ and $a_j>a_{j+1}$. The index of $a$, written $\operatorname{ind}(a)$, is the sum of its descents. The generating function of the index is $H_n(z)=\sum_az^{\operatorname{ind}(a)}$, summed over the $n!$ permutations of $\{1,\ldots,n\}$.

Node: 5.1.1-def-index · Lean: not yet stated

*Explanation.* The index is the sum of the positions of the descents, not their number. The identity has index $0$ and $n\ldots21$ has index $\binom n2$. So the index and the number of inversions have the same range $0,\ldots,\binom n2$. The two numbers differ for most permutations.

*Example 1.* The permutation $2\,5\,1\,4\,3$ has the descents at the positions $2$ ($5>1$) and $4$ ($4>3$). So $\operatorname{ind}=2+4=6$, while $\operatorname{inv}=5$.

*Example 2.* The permutation $4\,7\,2\,6\,1\,5\,3$ has the descents at $2$, $4$ and $6$, so $\operatorname{ind}=12$, while $\operatorname{inv}=13$.

**Theorem C5.5.1.1.11 (MacMahon: the index and the inversions have the same distribution, TAOCP Section 5.1.1, eqs. (14) to (17)).** For every $n\ge1$ and every $k$, the number of permutations of $\{1,\ldots,n\}$ with index $k$ is $I_n(k)$. That is, $H_n(z)=G_n(z)$.

Node: 5.1.1-thm-macmahon · Lean: not yet stated

*Explanation.* The two statistics are not equal, but they have the same counts. For $n=3$ the six permutations $123,132,213,231,312,321$ have the indices $0,2,1,2,1,3$, so the counts for the indices $0,1,2,3$ are $1,2,2,1$, equal to $I_3(0),\ldots,I_3(3)$. The proof does not match a permutation with an inversion count. It counts the same set of integer tuples in two ways.

*Example 1.* For $n=3$ the counts above are $1,2,2,1$. The permutations of index $1$ are $213$ and $312$, and those of index $2$ are $132$ and $231$.

*Example 2.* For $n=4$ the counts of the index $0,\ldots,6$ are the column sums of Table 6: $1,3,5,6,5,3,1$. They equal row $n=4$ of Table 1.

*Proof.* The proof has three parts. The first part gives a one-to-one correspondence between tuples and pairs. The second finds the generating function on each side. The third compares the two.

Part 1. Let $Q$ be the set of all tuples $q=(q_1,\ldots,q_n)$ of nonnegative integers. Let $R$ be the set of all pairs $(a,p)$, where $a$ is a permutation of $\{1,\ldots,n\}$ and $p=(p_1,\ldots,p_n)$ has $p_1\ge p_2\ge\cdots\ge p_n\ge0$. Define $\Phi:Q\to R$ as follows (Algorithm C5.5.1.1.16 gives the steps). Let $a_1\ldots a_n$ list the indices $1,\ldots,n$ so that $q_{a_1}\ge q_{a_2}\ge\cdots\ge q_{a_n}$ and, whenever $q_{a_j}=q_{a_{j+1}}$, also $a_j<a_{j+1}$. This is the stable sort of $q$ into nonincreasing order, and $a$ is unique. Put $p'_j=q_{a_j}$ and $p_j=p'_j-c_j$, where $c_j$ is the number of descents $i$ of $a$ with $i\ge j$.

The pair $(a,p)$ lies in $R$. First, $p_j-p_{j+1}=(p'_j-p'_{j+1})-[j\text{ is a descent of }a]$, since $c_j-c_{j+1}$ is $1$ if $j$ is a descent and $0$ otherwise. If $j$ is a descent, then $a_j>a_{j+1}$, so $p'_j=p'_{j+1}$ is impossible by the tie rule, and $p'_j>p'_{j+1}$. So $p_j-p_{j+1}\ge0$ in both cases. Second, $c_n=0$, so $p_n=p'_n\ge0$. Hence $p$ is nonincreasing and nonnegative. Third, $\sum_jc_j=\sum_{i\text{ a descent}}i=\operatorname{ind}(a)$, since the descent $i$ is counted in $c_1,\ldots,c_i$. So $\sum_jq_j=\sum_jp'_j=\sum_jp_j+\operatorname{ind}(a)$.

The map $\Phi$ has an inverse. Given $(a,p)$ in $R$, put $p'_j=p_j+c_j$ and $q_{a_j}=p'_j$. Then $p'$ is nonincreasing, because $p'_j-p'_{j+1}=(p_j-p_{j+1})+[j\text{ is a descent}]\ge0$. If $p'_j=p'_{j+1}$, then $j$ is not a descent (a descent adds $1$ to a difference that is already $\ge0$), so $a_j<a_{j+1}$. So $a$ is the stable sorting order of the tuple $q$ just built, and $\Phi(q)=(a,p)$. In the other direction, if $\Phi(q)=(a,p)$, then the rebuilt tuple is $q$. So $\Phi$ is one to one and onto.

Part 2. The generating function of $Q$ by the sum is $\sum_qz^{q_1+\cdots+q_n}=(1-z)^{-n}$, since the $q_j$ are independent. For the second set, write $d_k=p_k-p_{k+1}\ge0$ for $1\le k\le n$, with $p_{n+1}=0$. The tuple $p$ is determined by $d_1,\ldots,d_n$, and any nonnegative $d_k$ is allowed. Also $\sum_jp_j=\sum_kkd_k$. So $\sum_pz^{\sum p}=\prod_{k=1}^n\sum_{d\ge0}z^{kd}=\prod_{k=1}^n(1-z^k)^{-1}$.

Part 3. By Part 1, $\sum_{(a,p)\in R}z^{\operatorname{ind}(a)+\sum p}=\sum_{q\in Q}z^{\sum q}$. The left side factors as $H_n(z)\prod_{k=1}^n(1-z^k)^{-1}$, and the right side is $(1-z)^{-n}$. Hence $H_n(z)=\prod_{k=1}^n(1-z^k)/(1-z)^n=\prod_{k=1}^n\dfrac{1-z^k}{1-z}$. By Theorem C5.5.1.1.5 this is $G_n(z)$. $\blacksquare$

*Table 6.* The joint distribution of the number of inversions (rows) and the index (columns) over the $24$ permutations of $4$ elements, computed by listing the permutations. The entry in row $r$ and column $s$ is the number of permutations with $r$ inversions and index $s$.

| inversions $\backslash$ index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | row sum |
|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 3 |
| 2 | 0 | 1 | 2 | 1 | 1 | 0 | 0 | 5 |
| 3 | 0 | 1 | 1 | 2 | 1 | 1 | 0 | 6 |
| 4 | 0 | 0 | 1 | 1 | 2 | 1 | 0 | 5 |
| 5 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 3 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

The table is symmetric about its diagonal. This is not a chance of small cases, as the next theorem says.

**Theorem C5.5.1.1.12 (Foata and Schützenberger: the pair (inversions, index) is symmetric, TAOCP Section 5.1.1).** For all $k$ and $l$, the number of permutations of $\{1,\ldots,n\}$ with $k$ inversions and index $l$ equals the number with $l$ inversions and index $k$.

Node: 5.1.1-thm-foata · Lean: not yet stated

*Explanation.* The theorem refines Theorem C5.5.1.1.11, whose statement is the sum over each row against the sum over each column of Table 6. The proof is long. The handbook gives the plan and the deduction, and it leaves the construction of the map $f$ of Step 1 to the book, where it is the content of the exercise 25 of Section 5.1.1.

*Example 1.* In Table 6 the entry for (1 inversion, index 3) is $1$, the permutation $1\,2\,4\,3$, and the entry for (3 inversions, index 1) is $1$, the permutation $4\,1\,2\,3$.

*Example 2.* The entry for (2 inversions, index 4) is $1$, the permutation $2\,1\,4\,3$, and the entry for (4 inversions, index 2) is $1$, the permutation $3\,4\,1\,2$.

*Proof plan.* Step 1 (cited, not proved here). There is a one-to-one map $f$ of the permutations of $\{1,\ldots,n\}$ onto themselves with two properties: (i) $\operatorname{ind}(f(a))=\operatorname{inv}(a)$, and (ii) for $1\le j<n$, the value $j$ stands to the left of the value $j+1$ in $f(a)$ if and only if it does so in $a$. Step 2 (proved here). The pair $(\operatorname{inv}(a),\operatorname{ind}(a^{-1}))$ over all $a$ has the same distribution as the pair $(\operatorname{ind}(b),\operatorname{ind}(b^{-1}))$ over all $b$. Step 3 (proved here). The second pair is symmetric, so the first pair is symmetric, and the first pair has the same distribution as (inversions, index).

Step 2. Let $a$ be a permutation and $a'$ its inverse. The position $j$ is a descent of $a'$ if and only if $a'_j>a'_{j+1}$, that is, if the value $j+1$ stands to the left of the value $j$ in $a$. By property (ii), the permutations $a$ and $f(a)$ have the same set of such $j$. So $\operatorname{ind}(a')=\operatorname{ind}(f(a)')$. By property (i), $\operatorname{ind}(f(a))=\operatorname{inv}(a)$. Hence $f$ carries the pair $(\operatorname{inv}(a),\operatorname{ind}(a'))$ to the pair $(\operatorname{ind}(b),\operatorname{ind}(b'))$ with $b=f(a)$. Since $f$ is one to one and onto, the two pairs have the same distribution.



Step 3. Let $D$ be the multiset of the pairs $(\operatorname{inv}(a),\operatorname{ind}(a))$ over all $a$, and let $S$ be the multiset of the pairs $(\operatorname{ind}(b),\operatorname{ind}(b'))$ over all $b$. Step 2 says that the multiset of the pairs $(\operatorname{inv}(a),\operatorname{ind}(a'))$ is $S$. Now change the summation variable from $a$ to $a'$. This is a one-to-one onto change, so the same multiset is the multiset of the pairs $(\operatorname{inv}(a'),\operatorname{ind}(a))$. By Theorem C5.5.1.1.4, $\operatorname{inv}(a')=\operatorname{inv}(a)$, so this multiset is $D$. Hence $D=S$. The multiset $S$ is symmetric, because the map $b\mapsto b'$ is one to one and onto and it exchanges the two entries of $(\operatorname{ind}(b),\operatorname{ind}(b'))$. So $D$ is symmetric, which is the claim. $\blacksquare$

A program checked the statement for $n\le8$ by listing all permutations. It also checked $D=S$ for $n\le8$.

**Theorem C5.5.1.1.13 (distance in the graph of adjacent exchanges, added by C5).** Let the graph $\mathcal G_n$ have the $n!$ permutations of $\{1,\ldots,n\}$ as vertices, with an edge between two permutations that differ by the exchange of two neighbouring entries. For two permutations $a$ and $b$, let $D(a,b)$ be the number of pairs of values $\{u,v\}$ that stand in different orders in $a$ and in $b$. Then the distance between $a$ and $b$ in $\mathcal G_n$ is $D(a,b)$. In particular, the number of vertices at distance $k$ from the identity is $I_n(k)$, and the greatest distance is $\binom n2$.

Node: 5.1.1-thm-distance · Lean: not yet stated

*Explanation.* A sort that moves only neighbouring entries is a walk in this graph from the input to the identity, and the shortest such walk has $\operatorname{inv}$ steps. The graph for $n=4$ is the truncated octahedron of Fig. 1 of the book, with $24$ vertices, each of degree $3$, and $36$ edges.

*Example 1.* The graph $\mathcal G_3$ is a hexagon.

```text
         123
        /   \
      213   132
       |     |
      231   312
        \   /
         321
```

The distance from $123$ to $321$ is $3=\binom32$, and $D(123,321)=3$, since all three pairs are reversed. The distance from $213$ to $312$ is $3$ in both ways round the hexagon, and $D(213,312)=3$: the value pairs $\{1,2\}$, $\{1,3\}$ and $\{2,3\}$ all stand in different orders.

*Example 2.* The permutations $213$ and $231$ are neighbours (exchange the last two entries). Only the pair $\{1,3\}$ changes its order, so $D=1$. For $n=4$ the number of vertices at the distances $0,1,\ldots,6$ from $1\,2\,3\,4$ is $1,3,5,6,5,3,1$, found by a breadth first search, and equal to row $n=4$ of Table 1.

*Proof.* An exchange of two neighbouring entries changes the relative order of exactly one pair of values, the two exchanged entries, and no other pair. So one edge changes $D(a,b)$ by $1$, and any walk from $a$ to $b$ has at least $D(a,b)$ edges. For the other direction, suppose $D(a,b)>0$. Then some two neighbouring entries $a_i,a_{i+1}$ of $a$ stand in the opposite order in $b$. If there were none, then $a_1$ would be before $a_2$ in $b$, $a_2$ before $a_3$, and so on, so $a_1,\ldots,a_n$ would stand in this order in $b$ and $b=a$, which gives $D=0$. Exchange such a pair. It lowers $D(a,b)$ by $1$. After $D(a,b)$ exchanges, $D$ is $0$ and the walk is at $b$. So the distance is $D(a,b)$. For $a$ the identity, $D(a,b)$ counts the pairs $u<v$ with $v$ before $u$ in $b$, which are the inversions of $b$. So the number of vertices at distance $k$ is $I_n(k)$, and the greatest value of $\operatorname{inv}$ is $\binom n2$. $\blacksquare$

### Algorithms and programs

**Algorithm C5.5.1.1.14 (the inversion table by merging, added by C5).** Input: a permutation $a_1\ldots a_n$ in a work array $w$. Output: the table $b_1\ldots b_n$, and $w$ sorted.

Node: 5.1.1-alg-table · Lean: not yet stated

*The idea.* Sort $w$ by merging, as in a merge sort. When a left run and a right run are merged, every entry $x$ of the right run has a number of entries of the left run that are larger than $x$. Each of these pairs is an inversion with $x$ as the smaller entry, so the number is added to $b_x$. Every pair of positions is split by exactly one merge, so every inversion is counted once.

*The steps.*

```text
procedure Count(lo, hi):
    if lo = hi: return
    mid <- floor((lo + hi) / 2)
    Count(lo, mid)
    Count(mid + 1, hi)
    i <- lo
    for r <- mid + 1 to hi:                 # right run, ascending
        while i <= mid and w[i] < w[r]: i <- i + 1
        b[w[r]] <- b[w[r]] + (mid - i + 1)  # left entries larger than w[r]
    merge w[lo..mid] and w[mid+1..hi] into ascending order

for j <- 1 to n: b[j] <- 0
Count(1, n)
```

*A worked run.* Take $w=4\,7\,2\,6\,1\,5\,3$, $n=7$. The first split is $[4\,7\,2\,6]$ and $[1\,5\,3]$. The left part splits into $[4\,7]$ and $[2\,6]$. The merge of $[4]$ with $[7]$ adds nothing, and the merge of $[2]$ with $[6]$ adds nothing. The merge of $[4\,7]$ with $[2\,6]$: for $x=2$ the left entries larger than $2$ are $4,7$, so $b_2$ becomes $2$. For $x=6$ the larger one is $7$, so $b_6$ becomes $1$. The result is $[2\,4\,6\,7]$. The right part $[1\,5\,3]$ splits into $[1\,5]$ and $[3]$. The merge of $[1]$ with $[5]$ adds nothing. The merge of $[1\,5]$ with $[3]$: for $x=3$ the larger entry is $5$, so $b_3$ becomes $1$. The result is $[1\,3\,5]$. The last merge joins $[2\,4\,6\,7]$ and $[1\,3\,5]$. For $x=1$ all four left entries are larger, so $b_1=4$. For $x=3$ the larger left entries are $4,6,7$, so $b_3=1+3=4$. For $x=5$ the larger ones are $6,7$, so $b_5=2$. The final table is $b=4\,2\,4\,0\,2\,1\,0$, as in Example 1 of Definition C5.5.1.1.1.

*Correctness.* Invariant: after the call $\mathrm{Count}(lo,hi)$, the segment $w[lo..hi]$ is sorted, and for every pair of positions inside $lo..hi$ that is an inversion of the original segment, the larger entry has been counted in the $b$ of the smaller one. The base case $lo=hi$ has no pair. In a call, the two recursive calls cover all pairs inside the two halves. Every other pair has one position in each half, with the left position first. After the two calls both halves are sorted, so the entries larger than $w[r]$ in the left half are those at $i,\ldots,mid$ for the first $i$ with $w[i]>w[r]$. Since the entries are different, $w[i]<w[r]$ fails exactly then. The pointer $i$ never moves back because $w[r]$ grows. So each cross pair is counted once, in $b_{w[r]}$.

*Cost.* The merge at one level of the recursion takes $O(hi-lo+1)$ steps for the pointer, the counting and the merge. There are $\lceil\lg n\rceil$ levels, and each level handles $n$ entries. The total is $O(n\log n)$ steps and $n$ extra words, for any input. For $n=7$ the recursion has $3$ levels.

**Algorithm C5.5.1.1.15 (the permutation from an inversion table by a linked list, added by C5).** Input: a legal table $b_1\ldots b_n$ with $0\le b_j\le n-j$. Output: the permutation with that table.

Node: 5.1.1-alg-from-table · Lean: not yet stated

*The idea.* Insert the values $n,n-1,\ldots,1$ in this order into a linked list. The value $j$ goes behind exactly $b_j$ entries. A list with a head cell makes each insertion a change of two links, after a walk of $b_j$ links.

*The steps.*

```text
head <- 0;  next[0] <- nil
for j <- n downto 1:
    p <- head
    repeat b[j] times: p <- next[p]
    next[j] <- next[p]
    next[p] <- j
output the list from next[head] to nil
```

*A worked run.* Take $n=7$ and $b=3\,0\,2\,1\,1\,0\,0$. The list after each step, with the number of links walked in brackets:

| $j$ | $b_j$ | list after the insertion | links walked |
|---|---|---|---|
| 7 | 0 | 7 | 0 |
| 6 | 0 | 6 7 | 0 |
| 5 | 1 | 6 5 7 | 1 |
| 4 | 1 | 6 4 5 7 | 1 |
| 3 | 2 | 6 4 3 5 7 | 2 |
| 2 | 0 | 2 6 4 3 5 7 | 0 |
| 1 | 3 | 2 6 4 1 3 5 7 | 3 |

The output is $2\,6\,4\,1\,3\,5\,7$, and the walks add to $7=\sum b_j$. A check: the entries left of $1$ are $2,6,4$, so $b_1=3$ as required, and the entries left of $3$ that are larger are $6,4$, so $b_3=2$.

*Correctness.* Invariant: after the step for $j$, the list holds the values $j,\ldots,n$, and for each $m\ge j$ exactly $b_m$ entries of the list stand before $m$ and are larger than $m$. This is the sequence $a^{(j)}$ of the proof of Theorem C5.5.1.1.2. The step for $j$ inserts $j$ behind $b_j$ entries, all larger than $j$, and the walk of $b_j$ links is possible because the list has $n-j\ge b_j$ entries. Later steps insert smaller values, which do not change the counts of larger entries.

*Cost.* The walks take $b_1+\cdots+b_n=\operatorname{inv}(a)$ link steps in all, and the insertions take $2n$ link changes. The worst case is $\binom n2$ walk steps, for the table $b_j=n-j$. The average over all permutations is $n(n-1)/4$ walk steps by Theorem C5.5.1.1.8. So the method is quadratic in the worst and the average case. The book asks in its exercise 5 of Section 5.1.1 for a faster method in the worst case.

**Algorithm C5.5.1.1.16 (the split of an $n$-tuple into a permutation and a partition, and its inverse, added by C5).** Input: a tuple $q_1\ldots q_n$ of nonnegative integers. Output: a permutation $a$ and a nonincreasing tuple $p_1\ge\cdots\ge p_n\ge0$ with $\sum q=\operatorname{ind}(a)+\sum p$.

Node: 5.1.1-alg-split · Lean: not yet stated

*The idea.* Sort the indices by decreasing $q$, with ties in increasing index. Take the sorted values as $p$, then lower each entry by the number of descents of $a$ at or after its position.

*The steps.*

```text
a <- the indices 1..n sorted by q descending, ties by index ascending
for j <- 1 to n: p[j] <- q[a[j]]
c <- 0
for j <- n downto 1:
    if j < n and a[j] > a[j+1]: c <- c + 1
    p[j] <- p[j] - c
```

The inverse takes $a$ and $p$. It runs the same loop with $p[j]\leftarrow p[j]+c$, and then sets $q[a[j]]\leftarrow p[j]$ for each $j$.

*A worked run.* Take $q=1\,4\,0\,4\,2\,1$, $n=6$. The indices by decreasing $q$ are $2,4$ (both $4$, in index order), then $5$ ($q=2$), then $1,6$ (both $1$), then $3$ ($q=0$). So $a=2\,4\,5\,1\,6\,3$ and the sorted values are $4\,4\,2\,1\,1\,0$. The descents of $a$ are at the positions $3$ ($5>1$) and $5$ ($6>3$), so $\operatorname{ind}(a)=8$. The loop runs from $j=6$ down. At $j=6$ and $j=5$: $c$ is $0$ at $j=6$, and becomes $1$ at $j=5$. So $p_6=0$ and $p_5=1-1=0$. At $j=4$: $c=1$, $p_4=1-1=0$. At $j=3$: $a_3>a_4$ gives $c=2$, so $p_3=2-2=0$. At $j=2$: $p_2=4-2=2$. At $j=1$: $p_1=4-2=2$. The result is $p=2\,2\,0\,0\,0\,0$, with $\sum q=12=8+4$. The inverse recovers $q$: with $c$ running $0,1,1,2,2,2$ for $j=6,\ldots,1$ the sorted values come back as $4\,4\,2\,1\,1\,0$, and $q_2=4$, $q_4=4$, $q_5=2$, $q_1=1$, $q_6=1$, $q_3=0$.

*Correctness.* Invariant: when the loop is at $j$, the counter $c$ holds the number of descents of $a$ at positions $\ge j$ and $<n$. The proof of Theorem C5.5.1.1.11 shows that the output has the stated properties and that the inverse is correct.

*Cost.* The sort takes $O(n\log n)$ steps by any comparison sort, or $O(n+\max q)$ steps by counting. The loop takes $n$ steps.

### The exercises

The table lists the 29 exercises of Section 5.1.1. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column names the place of the solution in X3. The exercises that bear on this chapter are 4 and 6 (the algorithms above), 1 to 3 and 7 to 9 (the inversion tables), 14 to 16 (the partition identities behind the series of Euler), 17 and 22 to 27 (the index and the correspondence of MacMahon), and 29 (inversions of a product).

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.1.1-1 | 10 |  | the table of a given permutation and the permutation of a given table | `TAOCP.S5_1_1.Ex1.solved` | X3, Exercise 5.1.1-1 |
| 5.1.1-2 | 20 | M | a recurrence for the inversion table of the Josephus order | not yet stated | X3, Exercise 5.1.1-2 |
| 5.1.1-3 | 18 |  | the table with entries $n-j-b_j$ | `TAOCP.S5_1_1.Ex3.solved` | X3, Exercise 5.1.1-3 |
| 5.1.1-4 | 20 | ▶ | building a permutation from an inversion table | not yet stated | X3, Exercise 5.1.1-4 |
| 5.1.1-5 | 35 |  | a construction faster than quadratic time | not yet stated | X3, Exercise 5.1.1-5 |
| 5.1.1-6 | 26 | ▶ | an $n\log n$ method for the inversion table | not yet stated | X3, Exercise 5.1.1-6 |
| 5.1.1-7 | 20 |  | three other inversion tables and their bounds | `TAOCP.S5_1_1.Ex7.solved` | X3, Exercise 5.1.1-7 |
| 5.1.1-8 | 24 | M | relations between the tables of a permutation and of its inverse | `TAOCP.S5_1_1.Ex8.solved` | X3, Exercise 5.1.1-8 |
| 5.1.1-9 | 21 | ▶ M | involutions in terms of two tables | `TAOCP.S5_1_1.Ex9.solved` | X3, Exercise 5.1.1-9 |
| 5.1.1-10 | 20 | HM | the diameter of the truncated octahedron | not yet stated | X3, Exercise 5.1.1-10 |
| 5.1.1-11 | 25 | M | inversion sets as transitive sets of pairs | `TAOCP.S5_1_1.Ex11.solved` | X3, Exercise 5.1.1-11 |
| 5.1.1-12 | 28 | M | the lattice of permutations by inversion sets | not yet stated | X3, Exercise 5.1.1-12 |
| 5.1.1-13 | 23 | M | inversions in a residue class modulo $m$ | `TAOCP.S5_1_1.Ex13.solved` | X3, Exercise 5.1.1-13 |
| 5.1.1-14 | 24 | M | Franklin's correspondence and the pentagonal numbers | `TAOCP.S5_1_1.Ex14.solved` | X3, Exercise 5.1.1-14 |
| 5.1.1-15 | 23 | M | partitions into at most $n$ parts | `TAOCP.S5_1_1.Ex15.solved` | X3, Exercise 5.1.1-15 |
| 5.1.1-16 | 25 | M | Euler's identities by partitions | not yet stated | X3, Exercise 5.1.1-16 |
| 5.1.1-17 | 20 |  | inverting the correspondence of MacMahon | not yet stated | X3, Exercise 5.1.1-17 |
| 5.1.1-18 | 30 | M | inversions in a sequence of biased random integers | not yet stated | X3, Exercise 5.1.1-18 |
| 5.1.1-19 | 28 | M | inversions of the multiples modulo $n$ and Dedekind sums | not yet stated | X3, Exercise 5.1.1-19 |
| 5.1.1-20 | 43 | M | a combinatorial proof of the identity of Jacobi | not yet stated | X3, Exercise 5.1.1-20 |
| 5.1.1-21 | 25 | ▶ M | stack-obtainable permutations by a table | not yet stated | X3, Exercise 5.1.1-21 |
| 5.1.1-22 | 26 | M | the index from a table of counts | not yet stated | X3, Exercise 5.1.1-22 |
| 5.1.1-23 | 27 | ▶ M | Russian roulette and the index | not yet stated | X3, Exercise 5.1.1-23 |
| 5.1.1-24 | 26 | M | a generalized index | not yet stated | X3, Exercise 5.1.1-24 |
| 5.1.1-25 | 30 | ▶ M | the correspondence of Foata and Schützenberger | not yet stated | X3, Exercise 5.1.1-25 |
| 5.1.1-26 | 25 | M | the correlation of the inversions and the index | not yet stated | X3, Exercise 5.1.1-26 |
| 5.1.1-27 | 37 | M | the joint generating function of inversions and index | not yet stated | X3, Exercise 5.1.1-27 |
| 5.1.1-28 | 25 | ▶ | total displacement against inversions | `TAOCP.S5_1_1.Ex28.statement` | X3, Exercise 5.1.1-28 |
| 5.1.1-29 | 28 |  | inversions of a product | `TAOCP.S5_1_1.Ex29.solved` | X3, Exercise 5.1.1-29 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_1_1.lean`, in the namespace `TAOCP.S5_1_1`. It has no `sorry`. A permutation is an element of `Equiv.Perm (Fin n)`, with places and values numbered from $0$. The file defines the inversions (`inversions`), their number (`inv`) and the inversion table (`invTable`), indexed by the values as in the book. It proves that the table lies in the box of the legal tables (`invTable_le`, `invTable_lt`) and determines the permutation (`invTable_injective`, `invTableEquiv`, a bijection onto the box). It proves that the number of inversions is the sum of the table (`inv_eq_sum_invTable`), Rothe's observation `inv_symm`, the generating function `genFun_eq_prod` and the mean `mean_inv`. Two nodes are partial. The generating function is stated in the product form $(1+\cdots+z^{n-1})\cdots(1+z)(1)$ over the natural numbers, not as a quotient of products of $1-z^k$. For the moments, the mean $n(n-1)/4$ is stated, and the variance is not. The recurrence for $I_n(k)$, the pentagonal formula, the normal limit, the index, MacMahon's theorem, the Foata and Schützenberger theorem, the distance in the graph of exchanges and the three algorithms are not stated. Exercises 5.1.1-1, 5.1.1-3, 5.1.1-7, 5.1.1-8, 5.1.1-9, 5.1.1-11, 5.1.1-13, 5.1.1-14, 5.1.1-15 and 5.1.1-29 are stated in `TAOCP/Problems/S5_1_1/` and proved in `TAOCP/Solutions/S5_1_1/`, as `solved` in the namespace `TAOCP.S5_1_1.Ex<n>`. Exercise 5.1.1-28 is only stated, as `TAOCP.S5_1_1.Ex28.statement`. The other exercises are not stated. Mathlib has no inversions of a permutation.

### Notes and history

The concept of an inversion, a pair out of order, goes back to Cramer (1750), who used it for determinants. Rothe (1800) noticed that a permutation and its inverse have the same number of inversions. The product form of the generating function is due to Rodrigues (1839). MacMahon found the equal distribution of Theorem C5.5.1.1.11 in 1913, and Foata and Schützenberger proved the symmetric form of Theorem C5.5.1.1.12 decades later. The series of Euler for $\prod(1-z^m)$ and the proof of Franklin by pairing partitions are classical.
