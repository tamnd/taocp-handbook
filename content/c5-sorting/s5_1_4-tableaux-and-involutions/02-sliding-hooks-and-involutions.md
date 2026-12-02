---
title: Sliding deletion, hook lengths and the involutions
follows: "5.1.4"
nodes: [5.1.4-alg-slide, 5.1.4-thm-slide, 5.1.4-def-dual, 5.1.4-thm-reversal, 5.1.4-lem-vandermonde, 5.1.4-thm-frobenius, 5.1.4-lem-hooks, 5.1.4-thm-hook, 5.1.4-cor-shapes, 5.1.4-thm-asymptotic, 5.1.4-alg-lis]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1.1, C5.5.1.2, C5.5.1.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Sliding deletion, hook lengths and the involutions

### Overview

The first part of the chapter built the correspondence between permutations and pairs of tableaux. This part uses it. A second way to delete the corner of a tableau, by sliding the entries, gives a dual tableau and explains why reading a permutation backwards transposes the tableau. The number of tableaux of a given shape has a closed form, first as a determinant quotient and then as the hook length formula, and both are proved here in full from the recurrence of Theorem C5.5.1.4.2. The last result is the asymptotic size of the number of involutions, as a proof plan with a table of the exact values beside it. One short algorithm computes the length of the longest increasing subsequence with the first row alone.

### The ideas

**Sliding.** Remove the entry in the cell $(1,1)$. The hole moves right or down, each time taking the smaller of the two entries next to it, until it reaches a corner. The removed entry is written in that corner, in a separate array. When all entries have been removed in this way, the separate array is a dual tableau, in which rows and columns decrease.

**Reading backwards.** If a permutation is reversed, the tableau $P$ is transposed. The other tableau $Q$ changes by the sliding operation, a complement and a transposition.

**Counting by shape.** Write $l_i=n_i+m-i$ for the shifted row lengths. The number of tableaux is $n!\,\Delta(l)/\prod l_i!$, with $\Delta$ the product of the differences. The recurrence of removing the largest entry holds for this formula because of one identity of polynomials.

**Hooks.** The hook of a cell is the cell, the cells to its right and the cells below it. The product of the hook lengths of a row is $l_i!$ divided by the differences $l_i-l_k$ for the rows below. So the determinant quotient becomes $n!$ divided by the product of all hook lengths.

**Involutions.** The number $t_n$ of involutions is the expected value of $X^n$ for a normal variable $X$ with mean 1 and variance 1. The integral is dominated by a narrow peak near $x=\sqrt n$, and Laplace's method gives the size.

### Definitions, results and proofs

#### Deletion by sliding

**Algorithm C5.5.1.4.13 (deletion of the corner entry by sliding, TAOCP Section 5.1.4).** Input: a tableau $P$ that is not empty. Output: a tableau on the entries of $P$ without the entry $x$ of the cell $(1,1)$, the number $x$, and the cell $(r,s)$ that left the shape.

Node: 5.1.4-alg-slide · Lean: not yet stated

*The idea.* Keep a hole that starts in the cell $(1,1)$. Fill the hole with the smaller of the entry to its right and the entry below it, which moves the hole to the cell the entry came from. When the hole has no neighbour to the right or below, it is a corner, and it leaves the shape.

*The steps.*

```text
procedure SlideDelete(P):
    x <- P[1][1];  r <- 1;  s <- 1
    loop:
        down  <- P[r+1][s]  if that cell exists, else infinity
        right <- P[r][s+1]  if that cell exists, else infinity
        if down = infinity and right = infinity: stop
        if down < right: P[r][s] <- down;  r <- r + 1
        else:            P[r][s] <- right; s <- s + 1
    remove the cell (r, s) from the shape
    return (x, r, s)
```

*A worked run.* Let $P$ have the rows $1\,2\,6\,9$, $3\,5\,7$ and $4\,8$. The hole starts at $(1,1)$ with $x=1$. The entry to the right is 2 and the entry below is 3, so 2 moves left and the hole is at $(1,2)$. There the entry to the right is 6 and the entry below is 5, so 5 moves up and the hole is at $(2,2)$. There the entry to the right is 7 and the entry below is 8, so 7 moves left and the hole is at $(2,3)$. This cell has no neighbour to the right or below, so it leaves the shape. The result has the rows $2\,5\,6\,9$, $3\,7$ and $4\,8$, and $(r,s)=(2,3)$.

*Correctness.* Invariant: at each time the entries outside the hole form a tableau of the shape with the hole as an ordinary cell, except that the hole is smaller than its right and lower neighbours and larger than nothing. Moving the smaller neighbour into the hole keeps the order of the row and the column of the hole, and the hole lands in a corner. See X3, Exercise 5.1.4-10 for the proof that the result is a tableau.

*Cost.* Each step moves the hole one cell to the right or down, so there are at most $n_1+m-2$ steps, with $n_1$ the length of row 1 and $m$ the number of rows.

**Definition C5.5.1.4.14 (dual tableau, TAOCP Section 5.1.4).** A dual tableau of shape $\lambda$ on a set $X$ of $n$ different numbers is a filling of the cells of $\lambda$ by the elements of $X$ in which every row and every column decreases. For a tableau $P$, let $P^S$ be the dual tableau of the same shape that is built as follows: apply Algorithm C5.5.1.4.13 to $P$ again and again until $P$ is empty, and write each removed entry $x$ in the cell $(r,s)$ that left the shape in that step. Let $P^T$ be the transpose of $P$, with the cell $(i,j)$ moved to $(j,i)$.

Node: 5.1.4-def-dual · Lean: not yet stated

*Explanation.* The cells $(r,s)$ that leave the shape are the cells of the original shape in some order, since the shape loses one cell each time, so each cell is filled exactly once. The tableau $P$ is recovered from $P^S$ by the same procedure, with the order of the numbers reversed. This is a consequence of Theorem D(c) in the book, and a program checked it on every tableau that comes from a permutation with $n\le7$.

*Example 1.* For the tableau with the rows $1\,2\,6\,9$, $3\,5\,7$, $4\,8$, the nine deletions are in the table. The dual tableau $P^S$ has the rows $9\,8\,5\,4$, $7\,3\,1$ and $6\,2$.

| Deletion | Entry removed | Cell that left | Tableau after the deletion |
|---|---|---|---|
| 1 | 1 | (2,3) | 2 5 6 9 \| 3 7 \| 4 8 |
| 2 | 2 | (3,2) | 3 5 6 9 \| 4 7 \| 8 |
| 3 | 3 | (2,2) | 4 5 6 9 \| 7 \| 8 |
| 4 | 4 | (1,4) | 5 6 9 \| 7 \| 8 |
| 5 | 5 | (1,3) | 6 9 \| 7 \| 8 |
| 6 | 6 | (3,1) | 7 9 \| 8 |
| 7 | 7 | (2,1) | 8 9 |
| 8 | 8 | (1,2) | 9 |
| 9 | 9 | (1,1) | empty |

*Example 2.* For the tableau with the rows $1\,3$ and $2\,4$, the entry 1 leaves at $(2,2)$, then 2 at $(1,2)$, then 3 at $(2,1)$ and 4 at $(1,1)$. So $P^S$ has the rows $4\,2$ and $3\,1$.

**Theorem C5.5.1.4.15 (the sliding deletion and the permutation, TAOCP Section 5.1.4, Theorem C).** Let $P$ be the tableau of the permutation $a_1\ldots a_n$ by Theorem C5.5.1.4.6, and let $a_i$ be the smallest of $a_1,\ldots,a_n$. Then Algorithm C5.5.1.4.13 changes $P$ into the tableau of the permutation $a_1\ldots a_{i-1}a_{i+1}\ldots a_n$.

Node: 5.1.4-thm-slide · Lean: not yet stated

*Explanation.* The sliding deletion of the entry 1 does what removing the entry 1 from the permutation does. No bumping order is involved.

*Proof.* The proof is long and uses a close study of the bumping paths. The book leaves it to exercise 13, and X3 has a solution, X3, Exercise 5.1.4-13. A program checked the theorem on every permutation with $n\le7$. $\square$

*Example 1.* For $a=3\,1\,5\,2\,4$ the tableau is $P$ with the rows $1\,2\,4$ and $3\,5$. The sliding deletion gives the rows $2\,4$ and $3\,5$, which is the tableau of $3\,5\,2\,4$ (insert 3 and 5, then 2 bumps 3, then 4 bumps 5: the rows are $2\,4$ and $3\,5$). In the run the hole moves right twice.

*Example 2.* For $a=2\,4\,1\,3$ the tableau has the rows $1\,3$ and $2\,4$. The sliding deletion moves 2 up first (2 is below, 3 is right: 2 is smaller) and then 4 left, and gives the rows $2\,3$ and $4$. This is the tableau of $2\,4\,3$ (insert 2, 4, then 3 bumps 4).

**Theorem C5.5.1.4.16 (reading a permutation backwards, TAOCP Section 5.1.4, Theorem D(a)).** Let the permutation $a_1\ldots a_n$ of $\{1,\ldots,n\}$ correspond to $(P,Q)$. Then the reversed permutation $a_n\ldots a_1$ corresponds to $(P^T,Q')$, where $Q'$ is the transpose of the tableau that comes from $Q^S$ by replacing each entry $k$ by $n+1-k$.

Node: 5.1.4-thm-reversal · Lean: not yet stated

*Explanation.* The part that concerns $P$ is the older half and is due to Schensted. The part that concerns $Q$ is due to Schützenberger.

*Proof.* No short proof is known. The book proves that $P$ is transposed by exercise 5 (X3, Exercise 5.1.4-5) and gets the other tableau from the symmetry of Theorem C5.5.1.4.9 and Theorem C5.5.1.4.15 by induction on $n$. A program checked the whole statement on every permutation with $n\le7$. $\square$

*Example 1.* The permutation $3\,1\,5\,2\,4$ has $P$ with the rows $1\,2\,4$, $3\,5$ and $Q$ with the rows $1\,3\,5$, $2\,4$. Then $Q^S$ has the rows $5\,4\,2$ and $3\,1$. Replacing $k$ by $6-k$ gives the rows $1\,2\,4$ and $3\,5$, and the transpose has the rows $1\,3$, $2\,5$ and $4$. The reversed permutation $4\,2\,5\,1\,3$ has the pair $P^T$ and $Q'$, both with the rows $1\,3$, $2\,5$, $4$.

*Example 2.* The permutation $3\,6\,1\,5\,2\,4$ (Example 1 of Theorem C5.5.1.4.6) has $P$ with the rows $1\,2\,4$, $3\,5$, $6$. Here $Q$ has the rows $1\,2\,6$, $3\,4$, $5$, and $Q^S$ has the rows $6\,5\,3$, $4\,1$, $2$. Replacing $k$ by $7-k$ gives the rows $1\,2\,4$, $3\,6$, $5$, and the transpose has the rows $1\,3\,5$, $2\,6$, $4$. The reversed permutation $4\,2\,5\,1\,6\,3$ has the pair $P^T$ with the rows $1\,3\,6$, $2\,5$, $4$ and $Q'$ with the rows $1\,3\,5$, $2\,6$, $4$.

#### The number of tableaux of a shape

**Lemma C5.5.1.4.17 (an identity for the Vandermonde product).** Let $\Delta(x_1,\ldots,x_m)=\prod_{1\le i<j\le m}(x_i-x_j)$, with $\Delta=1$ for $m\le1$. Then
$$\sum_{i=1}^m x_i\,\Delta(x_1,\ldots,x_i-1,\ldots,x_m)=\Bigl(x_1+\cdots+x_m-\binom m2\Bigr)\Delta(x_1,\ldots,x_m).$$

Node: 5.1.4-lem-vandermonde · Lean: not yet stated

*Explanation.* The left side is a sum over the ways to take one cell away from a diagram with the row ends $x_i$. The lemma is the algebra behind the recurrence of Theorem C5.5.1.4.2. Exercise 5.1.4-17 treats a related identity with one extra variable (X3, Exercise 5.1.4-17).

*Proof.* Let $F$ be the left side. Exchanging $x_a$ and $x_b$ changes the sign of each term with $i\notin\{a,b\}$, since $\Delta$ is antisymmetric. It exchanges the two terms $a$ and $b$ with a change of sign. So $F$ is antisymmetric. A polynomial that is antisymmetric in $x_a,x_b$ is zero when $x_a=x_b$, so $x_a-x_b$ divides it. The factors $x_a-x_b$ are different primes of the polynomial ring, so $\Delta$ divides $F$. Let $R=F/\Delta$. It is a polynomial, it is symmetric, because $F$ and $\Delta$ are both antisymmetric, and it has degree at most 1, because $F$ has degree at most $1+\binom m2$. So $R=a(x_1+\cdots+x_m)+b$. Write $\partial_i$ for the partial derivative with respect to $x_i$. By Taylor's formula $\Delta(x-e_i)=\Delta-\partial_i\Delta+(\text{terms of degree}\le\binom m2-2)$. So the part of $F$ of degree $1+\binom m2$ is $(\sum x_i)\Delta$, which gives $a=1$. The part of degree $\binom m2$ is $-\sum x_i\partial_i\Delta=-\binom m2\Delta$, by Euler's formula for the homogeneous polynomial $\Delta$ of degree $\binom m2$. On the other side it is $b\Delta$. So $b=-\binom m2$. $\square$

*Example 1.* For $m=2$ and $x=(5,2)$: the terms are $5\,\Delta(4,2)+2\,\Delta(5,1)=5\cdot2+2\cdot4=18$, and $(5+2-1)\Delta(5,2)=6\cdot3=18$.

*Example 2.* For $m=3$ and $x=(4,2,1)$: $4\,\Delta(3,2,1)+2\,\Delta(4,1,1)+1\,\Delta(4,2,0)=4\cdot2+0+1\cdot16=24$ (the middle term has two equal arguments), and $(4+2+1-3)\Delta(4,2,1)=4\cdot6=24$.

**Theorem C5.5.1.4.18 (the number of tableaux of a shape, TAOCP Section 5.1.4, eq. (34), Frobenius).** Let $\lambda=(n_1,\ldots,n_m)$ be a shape of size $n$ with $n_m\ge1$, and put $l_i=n_i+m-i$. Then the number of tableaux of shape $\lambda$ on $\{1,\ldots,n\}$ is
$$f(\lambda)=\frac{n!\,\Delta(l_1,\ldots,l_m)}{l_1!\,l_2!\cdots l_m!}.$$

Node: 5.1.4-thm-frobenius · Lean: not yet stated

*Explanation.* The numbers $l_1>l_2>\cdots>l_m\ge1$ are strictly decreasing, and the shape can be read from them. The formula works with $n_m=0$ too, which means a shape with a smaller number of rows. The proof checks that the formula satisfies the recurrence of Theorem C5.5.1.4.2.

*Proof.* Fix $m$ and allow $n_m=0$ (empty last rows are ignored when counting tableaux). For strictly decreasing integers $l_1>\cdots>l_m\ge0$ let $n(l)=\sum l_i-\binom m2$ and $G(l)=n(l)!\,\Delta(l)/\prod l_i!$. The claim is that $G(l)=f(\lambda)$ for the shape $\lambda$ with $n_i=l_i-m+i$. The proof is by induction on $n=n(l)$. For $n=0$ the only $l$ is $(m-1,\ldots,1,0)$, with $\Delta=\prod_{k=1}^{m-1}k!$ and $\prod l_i!=\prod_{k=0}^{m-1}k!$, so $G=1=f(\emptyset)$.

Let $n\ge1$. By Theorem C5.5.1.4.2, $f(\lambda)=\sum f(\lambda-c)$ over the corners $c$. The corner in row $i$ exists exactly when $l_i-1>l_{i+1}$ for $i<m$, and when $l_m\ge1$ for $i=m$, and it replaces $l_i$ by $l_i-1$. By the induction assumption $f(\lambda-c)=G(l-e_i)$. For the other values of $i$ the quantity $l_i\,\Delta(l-e_i)$ is zero: for $i<m$ with $l_i-1=l_{i+1}$ the two arguments are equal, and for $i=m$ with $l_m=0$ the factor $l_m$ is zero. Also $G(l-e_i)=(n-1)!\,l_i\,\Delta(l-e_i)/\prod l_j!$. Therefore
$$f(\lambda)=\frac{(n-1)!}{\prod l_j!}\sum_{i=1}^m l_i\,\Delta(l-e_i)=\frac{(n-1)!}{\prod l_j!}\Bigl(\sum l_i-\binom m2\Bigr)\Delta(l)=G(l),$$
by Lemma C5.5.1.4.17 and $n=\sum l_i-\binom m2$. $\square$

*Example 1.* For $\lambda=(3,2,1)$: $m=3$ and $l=(5,3,1)$, $n=6$, $\Delta=2\cdot4\cdot2=16$. So $f=720\cdot16/(120\cdot6\cdot1)=16$, as in Table 1 of the first part of this chapter.

*Example 2.* For $\lambda=(5,3,3,1)$: $m=4$, $l=(8,5,4,1)$, $n=12$, $\Delta=3\cdot4\cdot7\cdot1\cdot4\cdot3=1008$ and $\prod l_i!=8!\,5!\,4!\,1!=116121600$. So $f=12!\cdot1008/116121600=4158$. The recurrence of Theorem C5.5.1.4.2 gives the same number.

#### Hook lengths

The hook of the cell $(i,j)$ of a shape is the cell itself, the cells $(i,j')$ with $j'>j$ and the cells $(i',j)$ with $i'>i$. Its length is $h(i,j)=(n_i-j)+(c_j-i)+1$, where $c_j$ is the number of rows of length at least $j$.

**Lemma C5.5.1.4.19 (the hook lengths of a row).** Let $\lambda=(n_1,\ldots,n_m)$ with $n_m\ge1$ and $l_i=n_i+m-i$. The hook lengths of the cells of row $i$ are the numbers of $\{1,\ldots,l_i\}$ except the numbers $l_i-l_k$ for $k=i+1,\ldots,m$.

Node: 5.1.4-lem-hooks · Lean: not yet stated

*Explanation.* The set has $l_i-(m-i)=n_i$ numbers, one for each cell of the row.

*Proof.* For $j=1$ the hook length is $h(i,1)=n_i-1+m-i+1=l_i$. Let $r_j$ be the number of rows below row $i$ of length exactly $j$. Going from the column $j$ to $j+1$ in row $i$ (with $j<n_i$), the arm is one shorter and the leg shrinks by $r_j$, because the rows of length exactly $j$ are all below row $i$ when $j<n_i$. So $h(i,j+1)=h(i,j)-1-r_j$. Add a column $n_i+1$ with $h(i,n_i+1)=0$. The same rule holds there, because $h(i,n_i)=1+r_{n_i}$ (the leg of the last cell consists of the rows below with the same length). So the hook lengths of row $i$ go down from $l_i$ to 0, and between the values $h(i,j)$ and $h(i,j+1)$ there are exactly $r_j$ values that are not hook lengths, namely $h(i,j)-1,\ldots,h(i,j)-r_j$.

Let the rows of length exactly $j$ be $k_1<\cdots<k_r$ ($r=r_j$). They are consecutive, and $k_r=c_j$ is the last row of length at least $j$. For $k=k_r-t$ with $0\le t<r$, $l_i-l_k=n_i-j+k_r-t-i=h(i,j)-1-t$. So the values skipped after $h(i,j)$ are exactly the numbers $l_i-l_k$ for the rows $k$ of length $j$. Every row $k>i$ has a length $j$ with $1\le j\le n_i$, so each $k>i$ appears once. $\square$

*Example 1.* The shape $(5,3,3,1)$ has $l=(8,5,4,1)$. Row 1 has the hook lengths $8,6,5,2,1$, which are $\{1,\ldots,8\}$ without $8-5,8-4,8-1=3,4,7$.

*Example 2.* In the same shape, row 3 has the hook lengths $4,2,1$, which are $\{1,\ldots,4\}$ without $4-1=3$.

**Theorem C5.5.1.4.20 (the hook length formula, TAOCP Section 5.1.4, Theorem H).** For a shape $\lambda$ of size $n$, $f(\lambda)=n!/\prod h(i,j)$, with the product over all cells $(i,j)$ of $\lambda$.

Node: 5.1.4-thm-hook · Lean: `TAOCP.S5_1_4.HookLengthFormula` (stated only)

*Explanation.* The formula is easy to apply. The proof below derives it from Theorem C5.5.1.4.18. A second proof by a random walk over the hooks is given after it as a plan.

*Proof.* By Lemma C5.5.1.4.19 the product of the hook lengths in row $i$ is $l_i!/\prod_{k>i}(l_i-l_k)$. The product over all rows is $\prod l_i!/\prod_{i<k}(l_i-l_k)=\prod l_i!/\Delta(l)$. By Theorem C5.5.1.4.18, $f(\lambda)=n!\,\Delta(l)/\prod l_i!=n!/\prod h(i,j)$. $\square$

*Probabilistic proof plan.* This proof is due to Greene, Nijenhuis and Wilf, and X3, Exercise 5.1.4-38 has the details. Step 1 (reduction). Put $F(\lambda)=n!/\prod h(i,j)$, with $F$ of the empty shape equal to 1. By Theorem C5.5.1.4.2 and induction on $n$ it is enough to show $\sum_c F(\lambda-c)/F(\lambda)=1$, with the sum over the corners $c$ of $\lambda$. Step 2 (the walk). Choose a cell of $\lambda$ uniformly at random. While the current cell is not a corner, move to a cell chosen uniformly among the other cells of its hook. Each move goes right or down, so the walk stops, and it stops at a corner. Step 3 (the ratio). Removing the corner $c=(s,t)$ lowers by 1 the hook lengths of the cells $(i,t)$ with $i<s$ and $(s,j)$ with $j<t$, and changes no other hook. So $F(\lambda-c)/F(\lambda)=\frac1n\prod_{i<s}\bigl(1+\frac1{h(i,t)-1}\bigr)\prod_{j<t}\bigl(1+\frac1{h(s,j)-1}\bigr)$. Multiplied out, this is a sum over the sets $I$ of rows above $s$ and $J$ of columns left of $t$ of the terms $\frac1n\prod_{i\in I}\frac1{h(i,t)-1}\prod_{j\in J}\frac1{h(s,j)-1}$. Step 4 (the walk probabilities). By induction on $|I|+|J|$, the walk ends at $c$ and uses exactly the rows $I\cup\{s\}$ and the columns $J\cup\{t\}$ with the probability of the term for $(I,J)$. Summing over $I$ and $J$, the walk ends at $c$ with probability $F(\lambda-c)/F(\lambda)$. These probabilities add up to 1 over the corners, which is the claim of step 1.

*Example 1.* The shape $(5,3,3,1)$ has the hook lengths in the table, with the product $8\cdot6\cdot5\cdot2\cdot1\cdot5\cdot3\cdot2\cdot4\cdot2\cdot1\cdot1=115200$. So $f=12!/115200=479001600/115200=4158$, the number of Example 2 of Theorem C5.5.1.4.18.

| Row | Hook lengths |
|---|---|
| 1 | 8 6 5 2 1 |
| 2 | 5 3 2 |
| 3 | 4 2 1 |
| 4 | 1 |

*Example 2.* The shape $(4,2)$ has the hook lengths $5,4,2,1$ in row 1 and $2,1$ in row 2, with the product $80$. So $f=720/80=9$, as in Table 1 of the first part of this chapter.

**Corollary C5.5.1.4.21 (some shapes).** (a) The shapes $(n)$ and $(1,\ldots,1)$ have one tableau. (b) The hook shape $(n-k,1,\ldots,1)$ with $k$ rows of length 1 below the first row has $\binom{n-1}k$ tableaux. (c) The shape $(n,n)$ has $\frac1{n+1}\binom{2n}n$ tableaux, the Catalan number. Equivalently, it is the number of sequences of $n$ letters U and $n$ letters D in which no prefix has more D than U.

Node: 5.1.4-cor-shapes · Lean: `TAOCP.S5_1_4.numSYT_rectangle_one_left`, `TAOCP.S5_1_4.numSYT_rectangle_one_right`, `TAOCP.S5_1_4.numSYT_hookShape`, `TAOCP.S5_1_4.CatalanTwoRows` (partial)

*Explanation.* Part (c) is the ballot problem: a tableau of shape $(n,n)$ lists, for $k=1,\ldots,2n$, whether $k$ is in the first or in the second row.

*Proof.* (a) The hook lengths are $n,\ldots,1$, and $n!/n!=1$. (b) The first row has the hook lengths $n$ and $n-k-1,\ldots,1$. The column has $k,\ldots,1$. So $f=n!/(n\,(n-k-1)!\,k!)=\binom{n-1}k$. (c) Row 1 has the hook lengths $n+1,\ldots,2$, and row 2 has $n,\ldots,1$. So $f=(2n)!/((n+1)!\,n!)$. For the ballot form, write U if $k$ is in row 1 and D if it is in row 2. The rows are increasing when they are filled in the order of $k$. A column is increasing if and only if the entry in row 2, column $j$, is larger than the entry in row 1, column $j$, that is, if the $j$-th D comes after the $j$-th U. This is the same as saying that every prefix has at least as many U as D. $\square$

*Example 1.* For $n=4$ and $k=2$: $f(2,1,1)=\binom32=3$, as in Example 1 of Corollary C5.5.1.4.10.

*Example 2.* For $n=3$: the shape $(3,3)$ has $\frac14\binom63=5$ tableaux. The sequences are UUUDDD, UUDUDD, UUDDUD, UDUUDD and UDUDUD, which are the five ballot sequences.

#### The number of involutions

**Theorem C5.5.1.4.22 (the size of the number of involutions, TAOCP Section 5.1.4, eq. (53), Moser and Wyman).** As $n\to\infty$,
$$t_n=\frac1{\sqrt2}\,n^{n/2}\,e^{-n/2+\sqrt n-1/4}\Bigl(1+\frac7{24\sqrt n}+O(n^{-3/4})\Bigr).$$

Node: 5.1.4-thm-asymptotic · Lean: not yet stated

*Explanation.* The proof is a plan with an exact part and an asymptotic part. Step 1 is exact and fully proved: it gives the generating function and turns $t_n$ into an integral. Steps 2 and 3 are the asymptotic part: Laplace's method at the peak of the integrand, then the expansion of the peak value. Together they give the leading factor, with a relative error that tends to 0. The constant $7/24$ comes from the next order of the same expansion. It is not derived here, and the table checks it numerically.

*Proof plan.* Step 1 (exact). Let $X$ have the normal distribution with mean 1 and variance 1. Then $E\,e^{zX}=e^{z+z^2/2}$. The exponential generating function of the involutions is $\sum t_nz^n/n!=e^{z+z^2/2}$ (Corollary C5.5.1.4.10(c) gives the recurrence $t_n=t_{n-1}+(n-1)t_{n-2}$, and the series $g=e^{z+z^2/2}$ satisfies $g'=(1+z)g$, which is the same recurrence). Comparing the coefficients of $z^n$ gives
$$t_n=E\,X^n=\frac1{\sqrt{2\pi}}\int_{-\infty}^{\infty}x^n e^{-(x-1)^2/2}\,dx.$$
The part of the integral over $x<0$ is small: the integrand at $-y$ has the absolute value of the integrand at $y$ times $e^{-2y}$, and the mass at $y$ near $\sqrt n$ gets the factor $e^{-2y}\approx e^{-2\sqrt n}$.

Step 2 (Laplace). For $x>0$ write the integrand as $e^{\varphi(x)}$ with $\varphi(x)=n\ln x-(x-1)^2/2$. The derivative $\varphi'(x)=n/x-(x-1)$ is zero at $x_0=(1+\sqrt{1+4n})/2$, where $x_0(x_0-1)=n$. The second derivative is $\varphi''(x)=-n/x^2-1\le-1$, so $\varphi(x)\le\varphi(x_0)-(x-x_0)^2/2$ for all $x>0$. Take the window $|x-x_0|\le n^{1/8}$. Outside it the integral is at most $\sqrt{2\pi}\,e^{\varphi(x_0)}e^{-n^{1/4}/2}$. Inside it, $\varphi'''(x)=2n/x^3=O(n^{-1/2})$, so $\varphi$ differs from its quadratic Taylor polynomial at $x_0$ by $O(n^{-1/2}n^{3/8})=O(n^{-1/8})$. The Gaussian integral over the window differs from the one over the whole line by the same kind of tail. So $t_n=e^{\varphi(x_0)}\bigl(1+n/x_0^2\bigr)^{-1/2}\bigl(1+O(n^{-1/8})\bigr)$, the one-term Laplace value.

Step 3 (expansion). Here $x_0=\sqrt n+\frac12+\frac1{8\sqrt n}+O(n^{-3/2})$ and $1+n/x_0^2\to2$. Then $n\ln x_0=\frac n2\ln n+\frac{\sqrt n}2+O(n^{-1/2})$ and $(x_0-1)^2/2=\frac n2-\frac{\sqrt n}2+\frac14+O(n^{-1/2})$, so $\varphi(x_0)=\frac n2\ln n-\frac n2+\sqrt n-\frac14+O(n^{-1/2})$. With $(1+n/x_0^2)^{-1/2}\to1/\sqrt2$ this gives the leading factor of the theorem. $\square$

*Example 1.* The table lists $t_n$ (exact for $n=10,20$), the ratio of $t_n$ to the leading factor of the theorem, the ratio of $t_n$ to the one-term Laplace value of step 2, and the ratio to the leading factor times $1+7/(24\sqrt n)$. All the values were computed with 60 digit arithmetic from the exact numbers $t_n$.

| $n$ | $t_n$ | $t_n$ / leading factor | $t_n$ / Laplace value | $t_n$ / (leading factor $\cdot(1+\frac7{24\sqrt n})$) |
|---|---|---|---|---|
| 10 | 9496 | 1.08328 | 0.99433 | 0.99181 |
| 20 | 23758664096 | 1.06006 | 0.99635 | 0.99516 |
| 40 | 72682301192087742711233536 | 1.04349 | 0.99806 | 0.99749 |

For $n=80,160,320$ the first ratio is 1.03130, 1.02241 and 1.01598. The product of $\sqrt n$ and the excess of the first ratio over 1 is 0.263, 0.269, 0.275, 0.280, 0.283 and 0.286 for $n=10,20,40,80,160,320$, and it tends to $7/24=0.2917$.

*Example 2.* For $n=4$ the exact value is $t_4=10$, and the leading factor is $\frac1{\sqrt2}\,4^2e^{-2+2-1/4}=\frac{16}{\sqrt2}e^{-1/4}=8.81$. So the ratio is 1.135 for $n=4$.

### Algorithms and programs

**Algorithm C5.5.1.4.23 (the length of the longest increasing subsequence).** Input: a sequence $a_1\ldots a_n$ of different numbers. Output: the length of its longest increasing subsequence.

Node: 5.1.4-alg-lis · Lean: `TAOCP.S5_1_4.lis`, `TAOCP.S5_1_4.Schensted` (stated only)

*The idea.* Row 1 of the tableau of Theorem C5.5.1.4.6 can be kept without the other rows. By Lemma C5.5.1.4.7 row 1 has one entry for each class, and the number of classes is the length of the longest increasing chain. Only the first row is needed, so each number costs one search.

*The steps.*

```text
procedure LongestIncreasing(a, n):
    R <- empty list
    for k <- 1 to n:
        j <- the position of the first entry of R larger than a[k]
        if there is none: append a[k] to R
        else: R[j] <- a[k]
    return the length of R
```

*A worked run.* Take $a=5\,2\,8\,6\,3\,7\,1\,4$. The list $R$ after each step is: $5$; $2$; $2\,8$; $2\,6$; $2\,3$; $2\,3\,7$; $1\,3\,7$; $1\,3\,4$. So the answer is 3. The list is not a subsequence of $a$ in general. Here $1\,3\,4$ is not a subsequence, because 1 comes after 3.

*Correctness.* Invariant: after step $k$, $R$ is row 1 of the tableau of $a_1\ldots a_k$. Entry $R_t$ is the smallest last number of an increasing subsequence of length $t$ in $a_1\ldots a_k$. A program compared the answer and the list $R$ with Algorithm C5.5.1.4.11 on every permutation with $n\le7$.

*Cost.* One search in $R$ per number. With binary search the cost is $O(n\log n)$ comparisons.

### The exercises

The 44 exercises of Section 5.1.4 are listed with their ratings and markers in the table in the first part of this chapter. Exercises 10 to 14 go with the sliding deletion and Theorems C5.5.1.4.15 and C5.5.1.4.16. Exercises 15 to 24 and 33 go with the counts by shape and the Vandermonde product. Exercises 25, 26, 31 and 32 go with the involutions. Exercises 28 and 29, with exercises 7 to 9 of the first part, go with the longest increasing subsequence. Exercise 27 relates the tableau $Q$ to the descents, and exercise 30 extends the dual tableau to partial orders. Exercises 34 to 40 go with the hook lengths and the plane partitions, and exercises 41 to 44 with the disorder of a library and of a genome.

### Lean

The file `TAOCP/V3/S5_1_4.lean` of tamnd/taocp-lean at main (commit 978c0ec), described in the Lean paragraph of the first part, covers this part only in part. It states the hook length formula as `TAOCP.S5_1_4.HookLengthFormula`, the count of the two-row shapes by the Catalan number as `TAOCP.S5_1_4.CatalanTwoRows`, and the theorem on the longest increasing subsequence as `TAOCP.S5_1_4.Schensted`, with the length defined as `TAOCP.S5_1_4.lis`. These three are propositions with no proof in the file. The sliding deletion, the dual tableau, the Vandermonde lemma, the formula of Frobenius, the hook lemma and the asymptotics are not in Lean. Mathlib has `Matrix.det_vandermonde`, which is $\Delta$ up to the sign $(-1)^{\binom m2}$, and `catalan_eq_centralBinom_div`, which gives the count $\frac1{n+1}\binom{2n}n$ of Corollary C5.5.1.4.21(c).

### Notes and history

Frobenius found the count of tableaux by shape in 1900, in connection with a problem in group theory, and MacMahon gave a combinatorial proof in 1909. The product form with hook lengths is due to Frame, Robinson and Thrall in 1954. In 1963 Schützenberger gave the proof of Theorem C5.5.1.4.15, and of the half of Theorem C5.5.1.4.16 that concerns $Q$. The random walk proof of the hook formula is due to Greene, Nijenhuis and Wilf (1979). Moser and Wyman found the asymptotic series of the number of involutions in 1955 by a different method. Laplace described his method of integrals with a sharp peak in 1782.
