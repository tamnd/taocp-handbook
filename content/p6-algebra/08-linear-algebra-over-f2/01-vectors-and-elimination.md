---
title: Vectors and elimination
sources: [Sho09, Knu97b, Knu23]
reads_with: [Sho09:14]
requires: [P1, P6.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Vectors and elimination

### Statement

A word of $n$ bits, read as a list of $n$ coordinates, is a vector over the field $\mathbb{F}_2 = \mathbb{Z}/2$ of Chapter 3, and the xor of two words is their sum. Everything that follows is linear algebra in the usual sense, but the proofs get simpler than over $\mathbb{R}$, because a vector space over $\mathbb{F}_2$ with $k$ independent generators has exactly $2^k$ elements, and so a question about dimension becomes a question about counting. Even the elimination gets simpler: to find a basis of a pile of words it is enough to look at their leading bits.

A word is written $x = (x_{n-1} \dots x_1 x_0)_2$ with $x_j \in \{0, 1\}$, as in the treatment of bitwise operations in TAOCP Section 7.1.3, so that bit $j$ is coordinate $j$ and the leftmost coordinate is the most significant. The operations on words are $x \oplus y$ (xor), $x \mathbin{\&} y$ (and), $\lambda x = \lfloor \lg x \rfloor$, the position of the leading one bit of a nonzero word, and $\nu x$, the number of one bits. Words are written as strings of digits, so that $10110100$ has $\lambda = 7$ and $\nu = 4$.

**Definition P6.8.1 (the space $\mathbb{F}_2^n$).** The space $\mathbb{F}_2^n$ is the set of the $2^n$ words of $n$ bits. The sum of $x$ and $y$ is $x \oplus y$, the product of $x$ by the scalar $1$ is $x$, and by the scalar $0$ is the zero word $0$. The unit vector $e_j$ has a single one, at position $j$. The dot product of $x$ and $y$ is $x \cdot y = \nu(x \mathbin{\&} y) \bmod 2$, an element of $\mathbb{F}_2$.

**Example P6.8.2 (a sum and a dot product).** For $x = 10110110$ and $y = 01101011$ the xor is $x \oplus y = 11011101$, the and is $x \mathbin{\&} y = 00100010$, and $x \cdot y = \nu(00100010) \bmod 2 = 2 \bmod 2 = 0$. The two words are orthogonal, although neither is zero.

**Example P6.8.3 (a vector is its own negative).** Since $1 + 1 = 0$ in $\mathbb{F}_2$, $x \oplus x = 0$ for every word, so $-x = x$ and subtraction is the same as addition. Also $x \cdot x = \nu x \bmod 2$, so $10110100 \cdot 10110100 = 4 \bmod 2 = 0$, while $e_3 \cdot e_3 = 1$.

The dot product is the one place where $\mathbb{F}_2^n$ differs sharply from $\mathbb{R}^n$: a nonzero vector can be orthogonal to itself. The rules that survive are the ones that do not need positivity.

**Proposition P6.8.4 (the dot product).** For $x, y, z \in \mathbb{F}_2^n$: $x \cdot y = y \cdot x$, $x \cdot (y \oplus z) = x \cdot y \oplus x \cdot z$, and $x \cdot e_j = x_j$. In particular $x = 0$ if and only if $x \cdot y = 0$ for all $y$.

Node: none · Lean: not yet stated

*Proof.* The coordinates of $x \mathbin{\&} y$ are the products $x_j y_j$, so $x \cdot y = \bigoplus_j x_j y_j$ in $\mathbb{F}_2$. Symmetry and additivity in $y$ follow from the commutativity and distributivity of $\mathbb{F}_2$, and $x \cdot e_j = x_j$ is the case of one nonzero term. If $x \cdot y = 0$ for all $y$ then $x_j = x \cdot e_j = 0$ for each $j$. $\square$

The next definitions are the usual ones. Over $\mathbb{F}_2$ a scalar is $0$ or $1$, so they have a finite, concrete form.

**Definition P6.8.5 (subspace, span, independence, basis).** A subset $S \subseteq \mathbb{F}_2^n$ is a subspace when $0 \in S$ and $x \oplus y \in S$ for all $x, y \in S$. The span of $v_1, \dots, v_k$ is the set $\langle v_1, \dots, v_k \rangle$ of all sums $\bigoplus_{i \in I} v_i$ over subsets $I \subseteq \{1, \dots, k\}$. The vectors $v_1, \dots, v_k$ are independent when $\bigoplus_{i \in I} v_i = 0$ only for $I = \emptyset$. A basis of $S$ is a list of independent vectors with span $S$. The dimension $\dim S$ of a subspace is defined below.

**Example P6.8.6 (a subspace and a basis).** The set $S = \{0000, 0110, 1011, 1101\}$ is a subspace of $\mathbb{F}_2^4$, because $0110 \oplus 1011 = 1101$, and every other sum of two of its words is again in $S$. The words $0110$ and $1011$ are independent, since neither is $0$ and they are different, so they are a basis, and $S = \langle 0110, 1011 \rangle$.

**Example P6.8.7 (dependent vectors).** The words $1100$, $0110$ and $1010$ are dependent, because $1100 \oplus 0110 \oplus 1010 = 0000$. The span of the three has $4$ elements, not $8$: any two of them are a basis of it.

The whole theory of dimension over $\mathbb{F}_2$ rests on one counting remark.

**Lemma P6.8.8 (counting a span).** If $v_1, \dots, v_k$ are independent, the $2^k$ sums $\bigoplus_{i \in I} v_i$ are different, so $|\langle v_1, \dots, v_k \rangle| = 2^k$. In any case $|\langle v_1, \dots, v_k \rangle| \le 2^k$.

Node: none · Lean: not yet stated

*Proof.* The span consists of the sums over the $2^k$ subsets $I$, so it has at most $2^k$ elements. Suppose two sums over $I$ and $J$ are equal. Adding both sides by the sum over $J$ and using $x \oplus x = 0$ gives $\bigoplus_{i \in I \triangle J} v_i = 0$, where $I \triangle J$ is the set of the indices that lie in exactly one of $I$ and $J$. By independence $I \triangle J = \emptyset$, that is $I = J$. $\square$

**Theorem P6.8.9 (dimension).** Let $S$ be a subspace of $\mathbb{F}_2^n$. Then $S$ has a basis, all bases of $S$ have the same number $k$ of vectors, and $|S| = 2^k$; so $\dim S = k = \lg |S|$ is well defined. Each list of $k$ independent vectors of $S$ is a basis of $S$, every independent list of vectors of $S$ can be extended to a basis, and every spanning list contains a basis. If $S \subseteq T$ then $\dim S \le \dim T$, with equality only for $S = T$.

Node: none · Lean: `Module.card_eq_pow_finrank`, from Mathlib

The proof does not need the exchange argument of the usual courses. A basis of $S$ with $k$ vectors forces $|S| = 2^k$, and the size of $S$ does not depend on the basis.

*Proof.* An independent list in $\mathbb{F}_2^n$ has at most $n$ vectors, because the lemma gives $2^k$ different elements for $k$ vectors. So among the independent lists of vectors of $S$ there is one of maximal length, $v_1, \dots, v_k$ (the empty list is independent, so there is one). Take $v \in S$ and suppose $v \notin \langle v_1, \dots, v_k \rangle$. Then $v_1, \dots, v_k, v$ are independent: a vanishing sum that does not use $v$ is trivial by independence, and one that uses $v$ would give $v = \bigoplus_{i \in I} v_i$, a vector in the span. This contradicts the maximality, so $S = \langle v_1, \dots, v_k \rangle$ and $v_1, \dots, v_k$ is a basis. By the lemma $|S| = 2^k$, and the same holds for every basis, so all bases have $\lg |S|$ vectors.

Let $w_1, \dots, w_k$ be independent vectors of $S$ with $k = \lg |S|$. Their span lies in $S$ and has $2^k = |S|$ elements, so it is $S$. For the extension, start from an independent list in $S$ and add vectors of $S$ outside the span as long as that is possible; the argument above shows the list stays independent, and the process stops, since the length is at most $n$, at a list whose span is $S$. For a spanning list, choose in it a maximal independent sublist; each other member of the list is in the span of that sublist, by the same argument, so the sublist spans. Finally if $S \subseteq T$ then $2^{\dim S} = |S| \le |T| = 2^{\dim T}$, with equality exactly when $S = T$. $\square$

**Example P6.8.10 (counting by dimension).** The subspace $S = \{0000, 0110, 1011, 1101\}$ above has $|S| = 4 = 2^2$, so $\dim S = 2$, and the pair $\{0110, 1101\}$ is another basis of $S$. The three dependent words of the earlier example span a subspace of $4$ elements, so they contain a basis of two vectors.

**Example P6.8.11 (the whole space).** $\mathbb{F}_2^n$ has the basis $e_{n-1}, \dots, e_0$, because the word $x$ is the sum of the $e_j$ with $x_j = 1$. So $\dim \mathbb{F}_2^n = n$, and $|\mathbb{F}_2^n| = 2^n$.

The theorem says that bases exist and that all of them have the same length; the question now is how to find one for a given list of words. A basis is easy to read off when the words have different leading bits.

**Lemma P6.8.12 (distinct leading bits).** If nonzero words $b_1, \dots, b_r$ have different values of $\lambda b_i$, they are independent, and the sum over a nonempty set $I$ has $\lambda = \max_{i \in I} \lambda b_i$.

Node: none · Lean: not yet stated

*Proof.* Let $m = \max_{i \in I} \lambda b_i$ and let $i_0$ be the index at which it is attained. Only $b_{i_0}$ in the sum has a bit at position $m$ (the others have a smaller leading bit), and none has a bit above $m$. So the sum has bit $m$ set and no higher bit, hence it is nonzero with $\lambda = m$. $\square$

The table of the algorithm below keeps one word for each leading bit. An incoming word is reduced by the stored word with the same leading bit until its leading bit is new or the word vanishes.

**Algorithm P6.8.13 (the xor basis).** The input is a list of words $x_1, \dots, x_m$ of $n$ bits. The output is a table $B[0..n-1]$ whose nonzero entries are a basis of $\langle x_1, \dots, x_m \rangle$ with $\lambda B[j] = j$. The table starts with all entries $0$.

Node: none · Lean: not yet stated

```text
insert(x):
    while x != 0:
        j := lambda(x)
        if B[j] == 0:
            B[j] := x
            return true
        x := x xor B[j]
    return false

basis(x_1, ..., x_m):
    for i := 1 to m: insert(x_i)
    return the nonzero entries of B
```

A run on five words of eight bits shows both outcomes of `insert`. Insert the five rows $10110100$, $01101001$, $11011101$, $00111010$, $10001011$. The first two have leading bits $7$ and $6$ and are stored. The third has $\lambda = 7$, so it is replaced by $11011101 \oplus 10110100 = 01101001$, then by $01101001 \oplus B[6] = 0$: it is a combination of the first two, and `insert` returns false. The fourth has $\lambda = 5$ and is stored. The fifth has $\lambda = 7$ and becomes $10001011 \oplus 10110100 = 00111111$, then $00111111 \oplus B[5] = 00000101$, whose leading bit $2$ is free, so it is stored.

| step | word | reductions | result |
|---|---|---|---|
| 1 | $10110100$ | none | $B[7] = 10110100$ |
| 2 | $01101001$ | none | $B[6] = 01101001$ |
| 3 | $11011101$ | by $B[7]$, then $B[6]$ | $0$ |
| 4 | $00111010$ | none | $B[5] = 00111010$ |
| 5 | $10001011$ | by $B[7]$, then $B[5]$ | $B[2] = 00000101$ |

The table at the end holds $B[7], B[6], B[5], B[2]$, four words. The third row is the sum of the first two, which is why it left no trace.

**Theorem P6.8.14 (correctness of the xor basis).** After the words $x_1, \dots, x_m$ are inserted, the nonzero entries of $B$ have $\lambda B[j] = j$, they are independent, and their span is $\langle x_1, \dots, x_m \rangle$. A word $x$ lies in this span if and only if the loop of `insert(x)` on the final table ends with $x = 0$. Each insertion makes at most $n$ passes through the loop.

Node: none · Lean: not yet stated

*Proof.* The invariant is that $\lambda B[j] = j$ for each nonzero entry and that $\langle B \rangle$, the span of the nonzero entries, equals the span of the words inserted so far. It holds for the empty table. One loop pass replaces $x$ by $x \oplus B[j]$ with $j = \lambda x$. Both words have their leading one at position $j$, so the sum has a $0$ there and nothing above: $\lambda x$ strictly falls, or $x$ becomes $0$. So the loop ends after at most $n$ passes. At every pass $x$ differs from the inserted word by an element of $\langle B \rangle$. If the loop ends with $x = 0$, the inserted word is in $\langle B \rangle$, and the span is unchanged. Otherwise the final $x$ is stored in an empty slot $j = \lambda x$, so $\lambda B[j] = j$ holds; the new span is the old span together with the final $x$, and the inserted word is the final $x$ plus an element of the old span, so the new span is also the old span together with the inserted word. Hence the invariant is kept. Independence follows from the lemma on distinct leading bits. For the test of membership, the reduction of $x$ changes it only by elements of $\langle B \rangle$. If it ends at $0$, then $x \in \langle B \rangle$. If it stops at a nonzero word $x'$ whose leading bit $j$ has $B[j] = 0$, then $x' \notin \langle B \rangle$, because by the lemma every nonzero word of $\langle B \rangle$ has a leading bit $j$ with $B[j] \ne 0$; so $x \notin \langle B \rangle$ either. $\square$

**Definition P6.8.15 (rank).** The rank of a matrix with $m$ rows and $n$ columns over $\mathbb{F}_2$, whose rows are the words $A_1, \dots, A_m$, is the dimension of its row space $\langle A_1, \dots, A_m \rangle$.

So the algorithm computes the rank: it is the number of nonzero entries of the table. Since a basis has at most $n$ vectors and is contained in the span of $m$ rows, $\operatorname{rank} A \le \min(m, n)$. The matrix of the run has rank $4$, and the matrix $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ has rank $1$.

A basis from the table is not unique, and two different matrices with the same row space can give different tables. One more step makes the answer canonical.

**Definition P6.8.16 (reduced echelon form).** Let $R$ be a list of nonzero words $R_1, \dots, R_r$ with $\lambda R_1 > \dots > \lambda R_r$. Write $p_i = \lambda R_i$; the positions $p_i$ are the pivots. The list is in reduced echelon form when for each $i$ the bit $p_i$ is $0$ in all the words $R_k$ with $k \ne i$.

**Example P6.8.17 (a reduced form).** The words $R_1 = 10001011$, $R_2 = 01010011$, $R_3 = 00111010$, $R_4 = 00000101$ have the pivots $7, 6, 5, 2$. In the pivot columns they read $(1,0,0,0)$, $(0,1,0,0)$, $(0,0,1,0)$, $(0,0,0,1)$, so they are in reduced echelon form.

**Example P6.8.18 (a form that is not reduced).** The table of the run above, $B[7] = 10110100$, $B[6] = 01101001$, $B[5] = 00111010$, $B[2] = 00000101$, has the pivots $7, 6, 5, 2$ but is not reduced, because bit $5$ is set in $B[7]$ and $B[6]$, and bit $2$ is set in $B[7]$.

**Algorithm P6.8.19 (reduction of the table).** The input is the table $B$ of the algorithm above. The output is the same span in reduced echelon form.

Node: none · Lean: not yet stated

```text
reduce(B):
    for j := 0 to n-1, in increasing order:
        if B[j] != 0:
            for k := j+1 to n-1:
                if B[k] has bit j set: B[k] := B[k] xor B[j]
```

On the table of the run above the pivots are $2, 5, 6, 7$ in increasing order. At $j = 2$ only $B[7]$ has bit $2$ set: $B[7] = 10110100 \oplus 00000101 = 10110001$. At $j = 5$ the words $B[6]$ and $B[7]$ have bit $5$ set: $B[6] = 01101001 \oplus 00111010 = 01010011$ and $B[7] = 10110001 \oplus 00111010 = 10001011$. At $j = 6$ the word $B[7]$ has bit $6$ clear, so nothing changes. The result is the reduced form of the example above.

*Proof of correctness.* The order matters: when $j$ is handled, $B[j]$ has already been cleared at every pivot below $j$, because those pivots were handled earlier and $B[j]$ has an index larger than theirs. So xoring $B[j]$ into $B[k]$ clears bit $j$ of $B[k]$ and changes no bit at a lower pivot, while the leading bit of $B[k]$ stays $k$ (only bits at most $j < k$ change). Bits cleared at earlier steps are never set again, so after the last step each pivot bit is set in its own word only. The span is unchanged because each step adds one table word to another. $\square$

**Theorem P6.8.20 (uniqueness of the reduced form).** Each subspace $S$ of $\mathbb{F}_2^n$ has exactly one basis in reduced echelon form. In particular two lists of words span the same subspace if and only if the reduction of their tables gives the same words.

Node: none · Lean: not yet stated

*Proof.* Existence is the algorithm above. For uniqueness let $R_1, \dots, R_r$ be a reduced basis of $S$ with the pivots $p_1 > \dots > p_r$. By the lemma on distinct leading bits the nonzero word $\bigoplus_{i \in I} R_i$ has the leading bit $p_{\min I}$ (the largest pivot of $I$), so the set of the pivots equals $\{\lambda x : x \in S, x \ne 0\}$, a set determined by $S$. Next, a word $x = \bigoplus_{i \in I} R_i$ of $S$ has bit $p_k$ equal to $1$ if $k \in I$ and $0$ if not, because the other basis words have a $0$ at $p_k$. So $R_k$ is the only word of $S$ that has $1$ at the pivot $p_k$ and $0$ at the other pivots. This characterizes $R_k$ in terms of $S$ alone, so two reduced bases of $S$ coincide. The final claim follows: the reduction of a table produces the reduced basis of the span. $\square$

**Example P6.8.21 (the same space from different rows).** The pairs $\{1101, 0111\}$ and $\{1101, 1010\}$ span the same space. The first is a table with the pivots $3, 2$, and the reduction at the pivot $2$ turns $1101$ into $1101 \oplus 0111 = 1010$. The second inserts $1101$, and then $1010 \oplus 1101 = 0111$ is stored with the pivot $2$, so it gives the same table and the same reduction, $\{1010, 0111\}$. The pair $\{1010, 1001\}$ has the table $1010$, $0011$, which reduces to $1001, 0011$: a different space.

The uniqueness gives a way to count subspaces. A reduced basis is determined by its pivot set and by the free bits, that is, by the bits of each word that lie below its pivot at a position that is not a pivot.

**Theorem P6.8.22 (the number of subspaces).** For $0 \le k \le n$ the number of subspaces of $\mathbb{F}_2^n$ of dimension $k$ is
$$\binom{n}{k}_2 = \prod_{i=0}^{k-1} \frac{2^n - 2^i}{2^k - 2^i} = \prod_{i=0}^{k-1} \frac{2^{n-i} - 1}{2^{k-i} - 1}.$$
Each of the $\binom{n}{k}_2$ is an integer, and $\binom{n}{k}_2 = \binom{n}{n-k}_2$.

Node: none · Lean: not yet stated

The idea is to count in two ways the ordered lists of $k$ independent vectors of $\mathbb{F}_2^n$: once as a whole, and once as a choice of a subspace followed by a choice of a basis of it.

*Proof.* Choose the vectors $v_1, v_2, \dots, v_k$ one at a time. The vector $v_{i+1}$ must lie outside $\langle v_1, \dots, v_i \rangle$, which has $2^i$ elements, so there are $2^n - 2^i$ choices, and $v_1, \dots, v_{i+1}$ stay independent by the argument in the proof of the dimension theorem. So there are $\prod_{i=0}^{k-1} (2^n - 2^i)$ independent lists of length $k$. Each such list is a basis of exactly one $k$-dimensional subspace, its span, and a subspace of dimension $k$ has, by the same count with $n$ replaced by $k$ (the vectors of a basis lie in the subspace, which behaves like $\mathbb{F}_2^k$ for counting), exactly $\prod_{i=0}^{k-1} (2^k - 2^i)$ ordered bases: the vector $v_{i+1}$ must avoid the $2^i$ elements of the span so far, and it ranges over the $2^k$ elements of the subspace. Dividing the two counts gives the first form of the formula. Dividing numerator and denominator of each factor by $2^i$ gives $(2^{n-i} - 1)/(2^{k-i} - 1)$. The symmetry follows from $\prod_{i=0}^{k-1}(2^{n-i}-1) / \prod_{j=1}^{k}(2^j - 1)$, which is $\dfrac{[n]!}{[k]! \, [n-k]!}$ in the notation $[m]! = \prod_{j=1}^{m}(2^j - 1)$, and this expression is unchanged when $k$ is replaced by $n - k$. $\square$

**Example P6.8.23 (the subspaces of $\mathbb{F}_2^3$).** The formula gives $\binom{3}{1}_2 = 7$, $\binom{3}{2}_2 = (2^3 - 1)(2^2 - 1)/((2^2 - 1)(2 - 1)) = 7$, so $\mathbb{F}_2^3$ has $1 + 7 + 7 + 1 = 16$ subspaces. The seven one-dimensional ones are the seven nonzero words, each spanning a subspace $\{0, x\}$ of two elements, and the seven planes have four elements each. By the symmetry $\binom{3}{1}_2 = \binom{3}{2}_2$ there are as many planes as lines.

**Example P6.8.24 (a second count by reduced forms).** The theorem on uniqueness counts the $2$-dimensional subspaces of $\mathbb{F}_2^4$ again. A pivot set $\{p_1 > p_2\}$ among the positions $3, 2, 1, 0$ leaves, for each row, one free bit at every non-pivot position below its pivot. The pivot sets give $\{3, 2\}$: $2 + 2 = 4$ free bits and $16$ subspaces; $\{3, 1\}$: $2 + 1$ free bits, $8$; $\{3, 0\}$: $2 + 0$, $4$; $\{2, 1\}$: $1 + 1$, $4$; $\{2, 0\}$: $1 + 0$, $2$; $\{1, 0\}$: $0$ free bits, $1$ subspace. The total is $16 + 8 + 4 + 4 + 2 + 1 = 35$, and the formula gives $\frac{(16-1)(16-2)}{(4-1)(4-2)} = \frac{15 \cdot 14}{3 \cdot 2} = 35$.

For $n = 1, \dots, 6$ the formula gives the numbers of subspaces of each dimension below. For $n \le 5$ a list of all reduced echelon bases gives the same numbers, and among the $2^{16}$ subsets of the $16$ words of $\mathbb{F}_2^4$ exactly $67$ contain $0$ and are closed under xor.

| $n$ | $k = 0, 1, \dots, n$ | total |
|---|---|---|
| 1 | 1, 1 | 2 |
| 2 | 1, 3, 1 | 5 |
| 3 | 1, 7, 7, 1 | 16 |
| 4 | 1, 15, 35, 15, 1 | 67 |
| 5 | 1, 31, 155, 155, 31, 1 | 374 |
| 6 | 1, 63, 651, 1395, 651, 63, 1 | 2825 |

Finally the price of the elimination, counted in the operations of the machine. A vector of $n$ bits occupies $\lceil n/w \rceil$ words of $w$ bits, and the xor of two vectors costs that many word operations.

**Proposition P6.8.25 (cost of the xor basis).** Inserting $m$ rows of $n$ bits, with $r$ the final rank, takes at most $m \cdot r$ xors of whole vectors, that is, at most $m \cdot r \lceil n/w \rceil$ word operations, and also at most $\binom{m}{2}$ xors of whole vectors. The reduction of the table adds at most $\binom{r}{2}$ xors of whole vectors.

Node: none · Lean: not yet stated

*Proof.* In one insertion the leading bit falls at every pass, so each stored word is used at most once, and the number of stored words never exceeds $r$, nor the number $i - 1$ of the rows inserted before the $i$th. So the $i$th row takes at most $\min(r, i - 1)$ passes, and the sum over $i$ gives the bounds. In the reduction, the word $B[j]$ is xored at most into each of the $r - 1$ other words, and only into the ones with a larger pivot; over all pairs of pivots that is at most $\binom{r}{2}$ xors. $\square$

**Example P6.8.26 (a $64 \times 64$ matrix).** With $m = n = 64$ and $w = 64$ each row is one word. The rank is at most $64$, and the bound is $\binom{64}{2} = 2016$ xors. With $w = 32$ the same matrix needs at most $2 \cdot 2016 = 4032$ word xors, two for each xor of rows.

### Examples

**Example P6.8.27 (rank of a small matrix).** The rows $110101$, $011011$, $101110$, $000111$, $110010$ reduce as follows. The leading bits are $5, 4, 5, 2, 5$. The first two are stored. The third gives $101110 \oplus 110101 = 011011$, then $011011 \oplus 011011 = 0$. The fourth is stored at the pivot $2$. The fifth becomes $110010 \oplus 110101 = 000111$, whose leading bit $2$ is taken by $B[2] = 000111$, and $000111 \oplus 000111 = 0$. So the rank is $3$. The reduced echelon form has the pivots $5, 4, 2$ and the rows $101001$, $011011$, $000111$.

**Example P6.8.28 (a subspace in order).** The reduced basis $10001011, 01010011, 00111010, 00000101$ of the run has $16$ words in its span. If $k$ in binary is $k_3 k_2 k_1 k_0$, the xor of the rows $R_i$ with $k_{4-i} = 1$ is the $k$-th smallest word of the span, counting from $0$: the words are $0$, $5$, $58$, $63$, $83$, $86$, $105$, $108$, $139$, $142$, $177$, $180$, $216$, $221$, $226$, $231$ in this order. Exercise 6 proves it.

### Exercises

Exercises 1 and 3 are hand runs of the elimination, and Exercise 7 uses the reduced form to compare subspaces. Exercises 2 and 5 are short proofs about the counts, and Exercise 10 connects the sum of subspaces with the product formula of Proposition P6.1.59. Exercise 6 shows why the reduced form is a handy way to enumerate a span in order, and Exercise 8 shows that a few more vectors than the dimension make the span complete with high probability, which matters in practice.

1. [10] For $x = 10110110$ and $y = 01101011$ compute $x \oplus y$, $x \mathbin{\&} y$, $x \mid y$, $\nu x$ and $x \cdot y$.
2. [M18] Let $x \in \mathbb{F}_2^n$ be nonzero. Show that exactly $2^{n-1}$ words $y$ satisfy $x \cdot y = 0$ and exactly $2^{n-1}$ satisfy $x \cdot y = 1$.
3. [M20] Insert the rows $110101$, $011011$, $101110$, $000111$, $110010$ into the xor basis in this order, and give the rank and the reduced echelon form of the matrix with these rows. Name the rows that turn out to be combinations of earlier rows.
4. [M20] Find the numbers of subspaces of dimension $2$ in $\mathbb{F}_2^5$ and $\mathbb{F}_2^6$, and the number of subspaces of $\mathbb{F}_2^4$ of each dimension. Check that the two sums for $n = 4$ agree with the table.
5. [M20] Prove $\binom{n}{k}_2 = \binom{n-1}{k}_2 \cdot \dfrac{2^n - 1}{2^{n-k} - 1}$ for $1 \le k < n$, and use it to compute $\binom{6}{3}_2$ from $\binom{5}{3}_2$.
6. [M25] Let $R_1, \dots, R_r$ be a reduced echelon basis of $S$ with $\lambda R_1 > \dots > \lambda R_r$. For $0 \le k < 2^r$ with binary digits $k_{r-1} \dots k_0$, let $s(k) = \bigoplus_{i} k_{r-i} R_i$. Show that $s$ is increasing, and so $s(k)$ is the $k$-th smallest word of $S$ counting from $0$.
7. [M20] Decide with the reduced echelon form which of the pairs $\{0110, 1011\}$, $\{1101, 0110\}$, $\{1011, 1101\}$, $\{0110, 0101\}$ span the same subspace of $\mathbb{F}_2^4$.
8. [M30] Let $n$ and $k \ge 0$ be given and let $n + k$ words of $n$ bits be chosen independently and uniformly at random. Show that they fail to span $\mathbb{F}_2^n$ with probability less than $2^{-k}$. Hint: a proper subspace lies in a subspace of dimension $n - 1$, and such a subspace is the set of solutions of $a \cdot x = 0$ for some nonzero $a$.
9. [M20] Show that the bound $\binom{m}{2}$ on the number of xors of whole words is attained: find $m$ words of $m$ bits whose insertion takes exactly $\binom{m}{2}$ xors. Give the bound in word operations for $m = n = 128$ and $w = 64$.
10. [M20] For subspaces $S$ and $T$ of $\mathbb{F}_2^n$ let $S + T = \{s \oplus t\}$. Use the product formula of Proposition P6.1.59 (the order of a product of two subgroups) to show $\dim(S + T) + \dim(S \cap T) = \dim S + \dim T$. Check it for $S = \langle 1100, 0110 \rangle$ and $T = \langle 0110, 0011 \rangle$.

### Lean

Mathlib has the notions of this section for every field. For $\mathbb{F}_2$ it is `ZMod 2`, the dimension of a finite subspace is `Module.finrank`, and `Module.card_eq_pow_finrank` proves that a finite-dimensional space over a finite field with $q$ elements has $q^{\dim}$ elements, the counting form of the dimension theorem. The xor basis, the reduced echelon form and the count of subspaces are not in the project.

Lean: no statement in the project (not yet stated).

### Notes and history

Elimination goes back to Gauss and, in an earlier form, to the Chinese text of the Nine Chapters. The use of an array indexed by the leading bit, which makes the test of membership in a span and the insertion of a vector cost one xor per pass, is the standard idea of the xor basis of competitive programming, and the same table is the first step of the dependency search in the quadratic sieve of Section 8.3. The numbers $\binom{n}{k}_2$ are the Gaussian binomial coefficients, named after Gauss, and Theorem P6.8.22 is their meaning as counts of subspaces over a field of two elements. TAOCP Section 7.1.3 gives the operations on words and the notations $\lambda x$ and $\nu x$ used here. The proof of the dimension theorem by counting is special to finite fields. `Sho09` treats linear algebra over a general field in its chapter on vector spaces, with the exchange lemma in place of the count of elements.
