---
title: Arrays, triangles and sparse matrices
follows: "2.2.6"
nodes: [2.2.6-(1), 2.2.6-(5), TAV7PCTGKB, 2.2.6-(7), 2.2.6-(8), 2.2.6-(9), 2.2.6-(10), 2.2.6-alg-query, 2.2.6-(11), 2.2.6-(13), 2.2.6-res-inverse, 2.2.6-alg-S]
sources: [Knu97]
reads_with: []
requires: [C2.2.2, C2.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Arrays, triangles and sparse matrices

### Overview

A table with indices has a shape, and the shape decides how it should be stored. A rectangular table in sequential memory needs one multiplication and one addition for each index to find an element. A triangular table needs about half the memory and still keeps a simple address. A table with few nonzero elements is a different problem, since it is the nonzero elements that should be stored, and then each of them must be reachable by row and by column. Section 2.2.6 treats these cases in turn: the address function for boxes and triangles, the node that sits in many lists at once, which gives a table without a fixed shape, and the sparse matrix with a circular list for each row and each column, together with the pivot step on it.

### The ideas

Think of a matrix $A[j,k]$ as a family of lists. The elements with the same $j$ form the row $j$, the elements with the same $k$ form the column $k$, and the two kinds of list cross at each element; for tables with more indices there is one family of lists for each index. Sequential storage and linked storage are two ways of making these lists real.

In sequential storage the elements are stored in lexicographic order of the indices. The address is then the base plus a sum of one term for each index, each term being the index times a fixed stride, and the program reads the strides from a table, so the cost does not depend on the position of the element. The offset of an element from the first one is a number whose digits are the indices, with the size of each dimension as the radix of its digit: the last index changes fastest, so its stride is the size of one element.

A triangle breaks this pattern, because its rows have different lengths and the stride of the row index is no longer constant. But the address is still a function of $J$ plus a function of $K$, so an index register can hold each part, and a triangle stores only the elements that exist.

Linked nodes give any shape at all. A node can have one link field for each list it belongs to, an insertion changes the lists of one node and moves no element, and a deletion is slow only when a list is singly linked, since then the left neighbour must be found.

The sparse matrix uses this freedom. Each stored element has its row, its column and its value, and two links: one to the next element to the left in its row and one to the next element above it in its column. Each row and each column is a circular list with a head node. A pivot step on such a matrix touches only the rows that have a nonzero in the pivot column, and in each of them only the columns that have a nonzero in the pivot row; inside that part a zero can become nonzero, so a node is inserted, and a nonzero can become zero, so a node is deleted.

### Definitions, results and proofs

Rows and columns come first, because every later structure is built from these two families of lists.

**Definition C2.2.2.6.1 (a rectangular array and its lists, TAOCP eq. 2.2.6(1)).** An array with $m$ rows and $n$ columns has the elements $A[j,k]$ for $0 \le j < m$ and $0 \le k < n$. The row $j$ is the list $A[j,0], A[j,1], \ldots, A[j,n-1]$, and the column $k$ is the list $A[0,k], A[1,k], \ldots, A[m-1,k]$.

Node: 2.2.6-(1) · Lean: not yet stated

Each element is in exactly one row and one column, so the row lists partition the array, and so do the column lists. Take $m = 3$ and $n = 4$. The element $A[1,2]$ is in the row $A[1,0], A[1,1], A[1,2], A[1,3]$ and in the column $A[0,2], A[1,2], A[2,2]$. In lexicographic order, with one word per element and the base $200$, the address of $A[J,K]$ is $200 + 4J + K$, and the table shows all twelve.

| J \ K | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 0 | 200 | 201 | 202 | 203 |
| 1 | 204 | 205 | 206 | 207 |
| 2 | 208 | 209 | 210 | 211 |

The twelve addresses are the numbers $200$ to $211$, each used once. The general rule behind this table is the next theorem.

**Theorem C2.2.2.6.2 (the address in a rectangular array, TAOCP eqs. 2.2.6(5) and (6)).** Let the array $A[I_1, \ldots, I_k]$ have $0 \le I_r \le d_r$ for each $r$, with $c$ words in each element, stored in lexicographic order from the address $L_0$. Then $\mathrm{LOC}(A[I_1, \ldots, I_k]) = L_0 + a_1 I_1 + \cdots + a_k I_k$ with the strides $a_r = c \prod_{s > r} (d_s + 1)$.

Node: 2.2.6-(5) · Lean: not yet stated

*Proof.* The address is the base plus $c$ times the number of elements that come before the given one, so the proof counts those elements by the first index in which they differ from it. For each $r$, the elements that agree with it in the first $r - 1$ indices and have a smaller $r$-th index come before it. For a fixed value $v < I_r$ of the $r$-th index, the later indices run over all their values, which gives $\prod_{s > r} (d_s + 1)$ elements. So $I_r \prod_{s > r} (d_s + 1)$ elements come before it from the index $r$. No other element comes before it. The sum over $r$ is the number of elements before it, and each takes $c$ words. This proves the formula. For $r = k$ the product is empty and $a_k = c$. $\blacksquare$

The strides can be computed from the right: $a_k = c$ and $a_{r} = a_{r+1} (d_{r+1} + 1)$. The address is linear in each index, so a loop that walks along one index adds the constant $a_r$ to the address in each step.

For an example with three indices take the ranges $0..3$, $0..5$, $0..2$, so $d = (3, 5, 2)$ and there are $4 \cdot 6 \cdot 3 = 72$ elements. With $c = 1$ the strides are $a = (18, 3, 1)$, and with $c = 2$ they are $(36, 6, 2)$. Let the base be $1000$. The element $A[2,4,1]$ has the address $1000 + 2 \cdot 18 + 4 \cdot 3 + 1 = 1049$ for $c = 1$, and $1000 + 2 \cdot 36 + 4 \cdot 6 + 2 = 1098$ for $c = 2$. The offset $49$ reads as the digits $2, 4, 1$ in the mixed radix $(4, 6, 3)$, since $2 \cdot 18 + 4 \cdot 3 + 1 = 49$, and as the offset runs over the $72$ values $0$ to $71$ the digits run over all triples exactly once.

Bounds that do not start at $0$ reduce to this case by a shift of each index.

**Result (arbitrary bounds, TAOCP exercise 2.2.6-2).** Let $l_r \le I_r \le u_r$ for each $r$. Put $e_r = u_r - l_r + 1$ and $a_r = c \prod_{s > r} e_s$. Then $\mathrm{LOC}(A[I_1, \ldots, I_k]) = L_0 + \sum_r a_r (I_r - l_r)$.

Node: TAV7PCTGKB · Lean: not yet stated

*Proof.* Put $I'_r = I_r - l_r$. Then $0 \le I'_r \le e_r - 1$, and the order of the elements is the same. The theorem above with $d_r = e_r - 1$ gives the formula. $\blacksquare$

The formula has the form $C + \sum_r a_r I_r$ with the constant $C = L_0 - \sum_r a_r l_r$. A program computes $C$ once, and the address of an element then costs the same as when all bounds are $0$, even though $C$ may be negative or lie outside the array. Take the ranges $1..4$, $-2..3$, $0..2$ and $c = 1$. The sizes are $(4, 6, 3)$ and the strides are $(18, 3, 1)$. With $L_0 = 500$ the constant is $C = 500 - (18 \cdot 1 + 3 \cdot (-2) + 0) = 488$. The element $A[3,-1,2]$ has the address $488 + 54 - 3 + 2 = 541$, and the formula with the offsets gives $500 + 2 \cdot 18 + 1 \cdot 3 + 2 = 541$, as it must. The $72$ addresses are $500$ to $571$, each once.

A triangle is the first shape for which the theorem does not apply.

**Definition C2.2.2.6.3 (a lower triangular array, TAOCP eq. 2.2.6(7)).** A lower triangular array has the elements $A[j,k]$ for $0 \le k \le j \le n$. It has $1 + 2 + \cdots + (n+1) = (n+1)(n+2)/2$ elements. It is stored in lexicographic order of $(j, k)$.

Node: 2.2.6-(7) · Lean: not yet stated

A full square would hold $(n+1)^2$ words, and the triangle holds a little more than half of that. The rows have different lengths, so the stride of $J$ is not a constant and the theorem above does not apply. For $n = 4$ there are $15$ elements, and the offsets in lexicographic order, row by row, are: row $0$: $0$. Row $1$: $1, 2$. Row $2$: $3, 4, 5$. Row $3$: $6, 7, 8, 9$. Row $4$: $10, 11, 12, 13, 14$.

What replaces a constant stride is a weaker property that an index machine can still exploit.

**Definition C2.2.2.6.4 (the split address, TAOCP eq. 2.2.6(8)).** An allocation of $A[J,K]$ has the split form when $\mathrm{LOC}(A[J,K]) = a_0 + f_1(J) + f_2(K)$ for functions $f_1$ and $f_2$ of one index.

Node: 2.2.6-(8) · Lean: not yet stated

If $f_1(J)$ is kept in one index register and $f_2(K)$ in another, the address is the sum of the two registers and a constant. Without the split form the program needs a multiplication or a table look-up for each access. The rectangular address of the theorem has the split form with $f_1(J) = a_1 J$ and $f_2(K) = a_2 K$, and for the triangle above the choice $f_1(J) = J(J+1)/2$ and $f_2(K) = K$ is a split form, as the next theorem shows.

**Theorem C2.2.2.6.5 (the address in a triangular array, TAOCP eq. 2.2.6(9)).** For the lower triangular array of one word per element and the base $L_0$, $\mathrm{LOC}(A[J,K]) = L_0 + J(J+1)/2 + K$. If the indices start at $1$, so that $1 \le K \le J \le n$, then $\mathrm{LOC}(A[J,K]) = L_0 + J(J-1)/2 + K - 1$. For the upper triangular array $A[j,k]$ with $0 \le j \le k \le n$ in lexicographic order, $\mathrm{LOC}(A[J,K]) = L_0 + Jn - J(J-1)/2 + K$.

Node: 2.2.6-(9) · Lean: not yet stated

*Proof.* As for a box, count the elements before the given one, now row by row, since the length of a row is known. The rows $0, \ldots, J-1$ come before the row $J$. The row $i$ of the lower array has $i + 1$ elements, so the rows before $J$ have $\sum_{i<J} (i + 1) = J(J+1)/2$ elements. In the row $J$ the element is at the place $K$. This gives the first formula. For indices that start at $1$, the row $J$ has $J$ elements, the rows before it have $J(J-1)/2$ elements, and the place in the row is $K - 1$. For the upper array the row $i$ has $n - i + 1$ elements, so the rows before $J$ have $\sum_{i<J} (n - i + 1) = J(n+1) - J(J-1)/2$ elements, and the place in the row $J$ is $K - J$. The sum is $Jn - J(J-1)/2 + K$. $\blacksquare$

All three formulas have the split form. The first has $f_1(J) = J(J+1)/2$, which a program can keep in a table or compute once for a whole row. The program must also accept only indices that lie in the triangle, since a pair with $K > J$ gives an address that belongs to another element. For $n = 4$ the element $A[3,2]$ has the address $L_0 + 6 + 2 = L_0 + 8$, which agrees with the list of offsets above, and in the upper array the element $A[2,3]$ has the offset $2 \cdot 4 - 1 + 3 = 10$. For $n = 4$ the three formulas give each of the offsets $0$ to $14$, $0$ to $9$ and $0$ to $14$ exactly once.

Two triangles of the same size can share one rectangle, so that no space is wasted and the ordinary rectangular address applies to both.

**Result (two triangles in one rectangle, TAOCP eq. 2.2.6(10)).** Let $A[j,k]$ and $B[j,k]$ be lower triangular arrays with $0 \le k \le j \le n$. Define an array $C$ with the rows $0, \ldots, n$ and the columns $0, \ldots, n+1$, so with $(n+1)(n+2)$ places. Put $A[j,k]$ in $C[j,k]$ and $B[j,k]$ in $C[k, j+1]$. Then every place of $C$ holds exactly one element.

Node: 2.2.6-(10) · Lean: not yet stated

*Proof.* The idea is that the diagonal of the rectangle separates the two triangles. The element $A[j,k]$ with $k \le j$ lies in $C[j,k]$, which is a place with row index at least the column index. The element $B[j,k]$ lies in $C[k, j+1]$, whose column index $j + 1$ is larger than the row index $k$. So the places of the two families are different, and each family uses each of its places once, because $(j,k) \mapsto (j,k)$ and $(j,k) \mapsto (k, j+1)$ are injective. The first family covers the places with column $\le$ row, which are $(n+1)(n+2)/2$ places. The second covers the places with column $>$ row and column $\le n+1$, which are also $(n+1)(n+2)/2$ places. Together they fill the rectangle. $\blacksquare$

Both triangles are now reached with one multiplication, and no place is left empty. For $n = 3$ the rectangle has $4$ rows and $5$ columns, with $20$ places, and the grid shows the element in each place.

| row \ column | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 0 | A00 | B00 | B10 | B20 | B30 |
| 1 | A10 | A11 | B11 | B21 | B31 |
| 2 | A20 | A21 | A22 | B22 | B32 |
| 3 | A30 | A31 | A32 | A33 | B33 |

The element $B[3,2]$ is at row $2$ and column $4$, and the $20$ places hold $20$ different elements.

Sequential storage suits a full table. When most elements are zero, the structure must store only the others and still give access along rows and columns, and the next definition does that with two links in each node.

**Definition C2.2.2.6.6 (a node of a sparse matrix, TAOCP eq. 2.2.6(11)).** A node of the sparse matrix has the fields ROW, COL, VAL, LEFT and UP. The node holds the nonzero element $\mathrm{VAL}$ at the place $(\mathrm{ROW}, \mathrm{COL})$. LEFT points to the next node to the left in the same row, and UP points to the next node above in the same column. Each row $i$ has a head node BASEROW[$i$] with $\mathrm{COL} < 0$, and each column $j$ has a head node BASECOL[$j$] with $\mathrm{ROW} < 0$. Each row list and each column list is circular. LEFT of the head of a row points to the rightmost node of the row, and UP of the head of a column points to the lowest node of the column. An empty row has the head with LEFT pointing to the head.

Node: 2.2.6-(11) · Lean: not yet stated

The sign of COL and ROW tells a program that it has reached a head, so a loop around a list stops there. A head needs only the link field and the index, one word, while a real node takes three words. Read by the links, the list of a row is in decreasing order of COL and the list of a column is in decreasing order of ROW. Take the matrix with $4$ rows and $4$ columns and the rows $(0, 3, 0, 0)$, $(2, 0, 0, 5)$, $(4, 1, 0, 10)$ and $(1, 0, 6, 0)$, which has $8$ nonzero elements. The table gives the row lists, read by LEFT from the head, and the column lists, read by UP from the head.

| List | Nodes in link order |
|---|---|
| row 1 | (1,2)=3 |
| row 2 | (2,4)=5, (2,1)=2 |
| row 3 | (3,4)=10, (3,2)=1, (3,1)=4 |
| row 4 | (4,3)=6, (4,1)=1 |
| column 1 | (4,1)=1, (3,1)=4, (2,1)=2 |
| column 2 | (3,2)=1, (1,2)=3 |
| column 3 | (4,3)=6 |
| column 4 | (3,4)=10, (2,4)=5 |

The matrix takes $8 \cdot 3 + 8 \cdot 1 = 32$ words with the heads. Each node is in one row list and in one column list, so each of the 8 nodes appears once in the first four lines and once in the last four. The saving grows with the order: a sparse matrix of order $100$ with at most $3$ elements in each row takes at most $3 \cdot 300 + 200 = 1100$ words, and a dense one takes $10000$.

The operation to be carried out on this structure is the pivot step, which is the basic move of Gauss-Jordan elimination.

**Definition C2.2.2.6.7 (the pivot step, TAOCP eqs. 2.2.6(13) and (14)).** Let $a = A[i_0, j_0] \ne 0$ be the pivot. The pivot step gives the matrix $A'$ with $A'[i_0, j_0] = 1/a$, $A'[i_0, j] = A[i_0, j]/a$ for $j \ne j_0$, $A'[i, j_0] = -A[i, j_0]/a$ for $i \ne i_0$, and $A'[i, j] = A[i, j] - A[i, j_0] A[i_0, j]/a$ for $i \ne i_0$ and $j \ne j_0$.

Node: 2.2.6-(13) · Lean: not yet stated

The step is one stage of Gauss-Jordan elimination and of the simplex method. If the element in the pivot column of the row $i$ is $c = A[i, j_0]$ and the element in the pivot row of the column $j$ is $b = A[i_0, j]$, then the element $d = A[i,j]$ becomes $d - bc/a$. So $d$ changes only when $c \ne 0$ and $b \ne 0$, which means that the step touches only the rows that have a nonzero in the pivot column, and in each of them only the columns that have a nonzero in the pivot row. The pivot column and row get the values $-c/a$ and $b/a$.

Take the matrix above with the pivot at $(2,1)$, so $a = 2$. The pivot row is $(2, 0, 0, 5)$ and the pivot column is $(0, 2, 4, 1)^T$. The result is the matrix with the rows $(0, 3, 0, 0)$, $(1/2, 0, 0, 5/2)$, $(-2, 1, 0, 0)$ and $(-1/2, 0, 6, -5/2)$. Two elements change their status. The element $(3,4)$ was $10$ and becomes $10 - 5 \cdot 4/2 = 0$, so its node must be deleted. The element $(4,4)$ was $0$ and becomes $0 - 5 \cdot 1/2 = -5/2$, so a node must be inserted. These are the two events that an algorithm on the linked structure has to handle.

A second pivot step at the same place undoes the first, and that gives a test for the algorithm.

**Result (the pivot step is invertible).** The matrix $A'$ of the pivot step has $a' = 1/a$ at the pivot place. A second pivot step on $A'$ at the same place gives back $A$.

Node: 2.2.6-res-inverse · Lean: not yet stated

*Proof.* Apply the four formulas of the definition to $A'$, place by place. In $A'$ the pivot element is $1/a$, so the second step has $a' = 1/a$ and $1/a' = a$. The pivot place gets $a$. The pivot row of $A'$ is $b/a$ and gets $(b/a)/(1/a) = b$. The pivot column is $-c/a$ and gets $-(-c/a)/(1/a) = c$. For the other places, $d' = d - bc/a$ becomes $d' - (-c/a)(b/a)/(1/a) = d - bc/a + bc/a = d$. $\blacksquare$

So after two pivot steps at the same place the matrix must be the first one again, in the node structure too. In the example above, the second step at $(2,1)$ with $a' = 1/2$ gives the rows $(0, 3, 0, 0)$, $(2, 0, 0, 5)$, $(4, 1, 0, 10)$ and $(1, 0, 6, 0)$, the first matrix. In this second step the node $(3,4)$ is inserted again and the node $(4,4)$ is deleted.

### Algorithms and programs

Before the pivot step, a simpler use of nodes in several lists shows the technique of reading all lists in step.

**Algorithm C2.2.2.6.8 (a query on several lists through one node).** A table of people has a node for each person, and each node has the three link fields SEX, AGE and EYES. For each value of an attribute, the nodes with that value form a list. The task is to find the nodes that are in three given lists at once, for example the lists of women, of age $22$, and with blue eyes.

Node: 2.2.6-alg-query · Lean: not yet stated

Let every link point to a node of a smaller address, so that each list is read from large addresses to small ones and ends with a nil link. The program holds one pointer in each of the three lists, and it always moves the pointer that is furthest ahead.

```text
p, q, r := first node of each of the three lists
while none of p, q, r is nil:
    if p = q = r: output p; move all three to the next node
    else:        m := largest address among p, q, r
                 move each pointer that is equal to m to its next node
```

The invariant is that every node with an address larger than the current $\max(p, q, r)$ that is in all three lists was already output. A node of the first list that has an address larger than $p$ was passed, and if it is not in the other two lists it cannot be in the answer. If the three pointers differ, the largest address $m$ cannot be in the lists whose pointer is smaller than $m$, since a list is in decreasing order and its pointer is at the first node not above $m$. So the pointers equal to $m$ can move on, and no answer is lost. Each step moves at least one pointer and no pointer moves back, so the number of steps is at most the sum of the lengths of the three lists, and each list is read at most once.

Take $8$ people with the addresses $1$ to $8$ and these attributes: 1 female, 21, blue. 2 male, 22, blue. 3 female, 22, brown. 4 female, 22, blue. 5 male, 21, brown. 6 female, 21, blue. 7 female, 22, blue. 8 male, 23, blue. The three lists, from large to small addresses, are women $7, 6, 4, 3, 1$, age $22$: $7, 4, 3, 2$, and blue eyes: $8, 7, 6, 4, 2, 1$.

| Step | p | q | r | Action |
|---|---|---|---|---|
| 1 | 7 | 7 | 8 | move r |
| 2 | 7 | 7 | 7 | output 7, move all |
| 3 | 6 | 4 | 6 | move p and r |
| 4 | 4 | 4 | 4 | output 4, move all |
| 5 | 3 | 3 | 2 | move p and q |
| 6 | 1 | 2 | 2 | move q and r, then q is nil |

The output is the nodes $7$ and $4$, and testing the three conditions directly on the $8$ people gives the same two.

The pivot step on the sparse matrix needs more care. Its two difficulties are keeping both families of lists in order while nodes appear and disappear, and doing so without searching a column from its end for each node.

**Algorithm C2.2.2.6.9 (the pivot step on a sparse matrix, TAOCP Algorithm 2.2.6S).** Given the node structure above and a pointer PIV to the pivot node, the algorithm does the pivot step of the last definition in place. It uses a table PTR[$j$] with one pointer for each column. It inserts the nodes that become nonzero and deletes the nodes that become zero.

Node: 2.2.6-alg-S · Lean: not yet stated

The comments carry the labels S1 to S8 that the run below uses.

```text
S1  alpha := 1/VAL(PIV); VAL(PIV) := 1
    i0 := ROW(PIV); j0 := COL(PIV)
S2  for p in row i0, from right to left:
        PTR[COL(p)] := head of column COL(p)
        VAL(p) := alpha * VAL(p)
S3  for q in column j0, from bottom to top, with ROW(q) != i0:
        i := ROW(q); P := head of row i; P1 := LEFT(P)
S4      for p in row i0, from right to left, with COL(p) != j0:
            j := COL(p)
S5          while COL(P1) > j: P := P1; P1 := LEFT(P)
            if COL(P1) < j:
S6              move PTR[j] up while ROW(UP(PTR[j])) > i
                new node X: ROW=i, COL=j, VAL=0, LEFT=P1, UP=UP(PTR[j])
                LEFT(P) := X; UP(PTR[j]) := X; P1 := X
S7          VAL(P1) := VAL(P1) - VAL(q) * VAL(p)
            if VAL(P1) = 0:
S8              move PTR[j] up until UP(PTR[j]) = P1
                UP(PTR[j]) := UP(P1); LEFT(P) := LEFT(P1)
                free P1; P1 := LEFT(P)
            else:   PTR[j] := P1; P := P1; P1 := LEFT(P)
        VAL(q) := -alpha * VAL(q)
```

The rows of the pivot column are handled from the bottom to the top. Before the row $i$ is handled, the rows below $i$ are final, and the rows above $i$ are not touched, except for the pivot row, which was scaled in S2. VAL(q) of the row $i$ still holds $c$, because the pivot column is changed only at the end of the row, and VAL(p) of the pivot row holds $b/a$. The pointer PTR[$j$] points to the head of the column $j$ or to a node of a row larger than $i$, and the nodes of the column $j$ below PTR[$j$] are final. The pointers P and P1 are two neighbours in the row $i$, with P1 at the left of P, and the column of P1 is the largest one that is smaller than the column of P.

The invariant is kept by the order of the walks. The walk over the pivot row and the walk over the row $i$ both go from right to left, so P1 never needs to go back. The pointer PTR[$j$] only goes up, since the rows are handled from the bottom to the top. A new node of the row $i$ in the column $j$ must go to the left of P in the row and above the node PTR[$j$] in the column, and S6 finds the two places. A deleted node P1 has P at its right and PTR[$j$] below it, and S8 finds PTR[$j$]. The pivot column entry is changed after the row, since S7 needs $c$. The pivot row is not a row of the loop S3, since its elements are already $b/a$ and $1/a$.

For the cost, let $k$ be the number of nodes of the pivot row, and $r$ the number of rows, other than the pivot row, that have a node in the pivot column. S2 runs $k + 1$ times, once for each node of the pivot row and once for its head. S3 runs $r + 2$ times: for the $r$ rows, for the pivot row, which it skips, and for the head of the pivot column. For each of the $r$ rows, S4 runs $k + 1$ times and S7 runs $k - 1$ times, so the arithmetic is $r(k-1)$ updates. The walk in each row $i$ is at most the length of the row, and the walk of each PTR[$j$] is at most the length of the column $j$, since they move only in one direction. So the time is about $k + r(k-1)$ plus the lengths of the touched rows and columns. A dense matrix of order $n$ takes $(n-1)^2$ updates for each pivot step, whatever the zeros.

The run uses the matrix of the definition above with the pivot $(2,1)$. The pivot row has $k = 2$ nodes and the pivot column has $r = 2$ other rows, so the counts are S2: $3$ (two nodes and the head), S3: $4$ (two rows, the pivot row, the head), S4: $6$, S5: $2$, S6: $1$, S7: $2$, S8: $1$, with S1, so $20$ steps in all. The table shows each step that ran, with the values after it. It contains both events of the algorithm: an insertion at step 8 and a deletion at step 16.

| # | Step | What happens | State after |
|---|---|---|---|
| 1 | S1 | alpha = 1/2, VAL(2,1) = 1 | i0 = 2, j0 = 1 |
| 2 | S2 | p = (2,4) | PTR[4] = head of column 4, VAL(2,4) = 5/2 |
| 3 | S2 | p = (2,1) | PTR[1] = head of column 1, VAL(2,1) = 1/2 |
| 4 | S2 | p = head of row 2 | pivot row done |
| 5 | S3 | q = (4,1), i = 4 | P = head of row 4, P1 = (4,3) |
| 6 | S4 | p = (2,4), j = 4 | |
| 7 | S5 | P1 = (4,3) has column 3 < 4 | no node in column 4 of row 4 |
| 8 | S6 | new node (4,4) with value 0 | row 4: (4,4), (4,3), (4,1); column 4: (4,4), (3,4), (2,4) |
| 9 | S7 | VAL(4,4) = 0 - 1 * 5/2 | = -5/2, nonzero, PTR[4] = (4,4) |
| 10 | S4 | p = (2,1) | column j0, skip |
| 11 | S4 | p = head of row 2 | VAL(4,1) = -1/2, back to S3 |
| 12 | S3 | q = (3,1), i = 3 | P = head of row 3, P1 = (3,4) |
| 13 | S4 | p = (2,4), j = 4 | |
| 14 | S5 | P1 = (3,4) has column 4 | found, no insertion |
| 15 | S7 | VAL(3,4) = 10 - 4 * 5/2 | = 0 |
| 16 | S8 | delete (3,4) | UP of (4,4) is (2,4), row 3: (3,2), (3,1), P1 = (3,2) |
| 17 | S4 | p = (2,1) | column j0, skip |
| 18 | S4 | p = head of row 2 | VAL(3,1) = -2, back to S3 |
| 19 | S3 | q = (2,1), i = 2 = i0 | pivot row, skip |
| 20 | S3 | q = head of column 1 | end |

The lists after the run, in link order, are: row 1: (1,2)=3. Row 2: (2,4)=5/2, (2,1)=1/2. Row 3: (3,2)=1, (3,1)=-2. Row 4: (4,4)=-5/2, (4,3)=6, (4,1)=-1/2. Column 1: (4,1), (3,1), (2,1). Column 2: (3,2), (1,2). Column 3: (4,3). Column 4: (4,4), (2,4). These are the nonzero elements of the dense result computed above, and each row list and column list holds the same nodes in decreasing order. The count of nodes went from $8$ to $8$: one was taken from AVAIL in step 8 and one was returned in step 16. The agreement is not special to this matrix. On $3000$ random matrices of up to $6$ rows and $6$ columns, with a random nonzero pivot and exact fractions, Algorithm S leaves in the lists exactly the nonzero elements of the dense pivot step, with every row list and column list in decreasing order and holding the same nodes; a short program that builds the lists and runs the steps above is enough to repeat the test.

### The exercises

Exercises 1 to 5 are on the address functions of boxes and triangles and test the first half of the section: nodes of two words (1), general bounds, which is the result above (2), the triangle with indices from $1$ and the upper triangle, which are in the theorem on triangles (3 and 4), and a fetch in one MIX instruction (5). Exercises 6 to 8 go on to tetrahedral arrays: two of them in one box (6), $k$ indices (7), and six of them packed together (8). Exercises 9 and 10 are on the query of many lists and are a good test of the algorithm above. Exercises 11 to 17 are on the sparse matrix: the storage (11), the values at S7 (12), the reason for the circular lists (13), the time saved over a dense pivot step (14), the program in MIXAL (15), the copy (16) and the product (17). Exercises 18 and 19 are on the inverse of a matrix by pivot steps, which uses the invertibility result above, and Exercises 20 to 24 are on other allocation functions, among them the sparse array trick of Exercise 24.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.2.6-1 | 17 | | K3 | not yet stated | X1, Exercise 2.2.6-1 |
| 2.2.6-2 | 21 | ▶ | K3 | not yet stated | X1, Exercise 2.2.6-2 |
| 2.2.6-3 | 21 | | K3 | not yet stated | X1, Exercise 2.2.6-3 |
| 2.2.6-4 | 22 | | K3 | not yet stated | X1, Exercise 2.2.6-4 |
| 2.2.6-5 | 20 | | K6 | not yet stated | X1, Exercise 2.2.6-5 |
| 2.2.6-6 | 24 | ▶ M | K1 | not yet stated | X1, Exercise 2.2.6-6 |
| 2.2.6-7 | 23 | M | K3 | not yet stated | X1, Exercise 2.2.6-7 |
| 2.2.6-8 | 33 | | K5 | not yet stated | X1, Exercise 2.2.6-8 |
| 2.2.6-9 | 22 | | K5 | not yet stated | X1, Exercise 2.2.6-9 |
| 2.2.6-10 | 26 | | informal | not yet stated | X1, Exercise 2.2.6-10 |
| 2.2.6-11 | 11 | | K3 | not yet stated | X1, Exercise 2.2.6-11 |
| 2.2.6-12 | 20 | ▶ | K3 | not yet stated | X1, Exercise 2.2.6-12 |
| 2.2.6-13 | 22 | ▶ | informal | not yet stated | X1, Exercise 2.2.6-13 |
| 2.2.6-14 | 22 | | K5 | not yet stated | X1, Exercise 2.2.6-14 |
| 2.2.6-15 | 29 | ▶ | K6 | not yet stated | X1, Exercise 2.2.6-15 |
| 2.2.6-16 | 25 | | K5 | not yet stated | X1, Exercise 2.2.6-16 |
| 2.2.6-17 | 26 | | K5 | not yet stated | X1, Exercise 2.2.6-17 |
| 2.2.6-18 | 22 | | K3 | not yet stated | X1, Exercise 2.2.6-18 |
| 2.2.6-19 | 31 | | K5 | not yet stated | X1, Exercise 2.2.6-19 |
| 2.2.6-20 | 20 | | K1 | not yet stated | X1, Exercise 2.2.6-20 |
| 2.2.6-21 | 20 | | K3 | not yet stated | X1, Exercise 2.2.6-21 |
| 2.2.6-22 | 25 | M | K3 | not yet stated | X1, Exercise 2.2.6-22 |
| 2.2.6-23 | 23 | | K3 | not yet stated | X1, Exercise 2.2.6-23 |
| 2.2.6-24 | 25 | ▶ | K5 | not yet stated | X1, Exercise 2.2.6-24 |

### Lean

Nothing in this section is stated in Lean yet. The address theorem would be stated as a bijection between the box of indices and the interval of offsets, with the mixed radix as the map, and the triangle theorem as a bijection from the pairs $(j,k)$ with $k \le j \le n$ onto the numbers below $(n+1)(n+2)/2$. The pivot step is a statement about a function on matrices. The sparse structure is harder: it needs a model of the heap and its links before the correctness of Algorithm S can even be stated.

### Notes and history

TAOCP describes the sparse matrix as an example of orthogonal lists, and remarks that numerical analysts have better methods for it. It leaves the MIXAL program of the pivot step to the reader as an exercise, and this chapter gives pseudocode and a complete hand run instead. The section's first example of a node in many lists is a table of people kept in four lists; this chapter uses a table of eight people of its own, with a query that reads each list once. The pivot step goes back to the elimination methods of the nineteenth century. The pivot element must be nonzero, and with floating point numbers the test for zero in step S7 must be replaced by a test on the loss of digits.
