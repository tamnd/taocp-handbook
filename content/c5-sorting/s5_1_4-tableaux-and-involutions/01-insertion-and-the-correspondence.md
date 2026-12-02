---
title: Tableaux, insertion and the correspondence
follows: "5.1.4"
nodes: [5.1.4-def-tableau, 5.1.4-thm-count-recurrence, 5.1.4-alg-insert, 5.1.4-alg-delete, 5.1.4-lem-inverse, 5.1.4-thm-correspondence, 5.1.4-lem-classes, 5.1.4-lem-bumped, 5.1.4-thm-symmetry, 5.1.4-cor-involutions, 5.1.4-alg-forward, 5.1.4-alg-backward]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Tableaux, insertion and the correspondence

### Overview

A Young tableau is a table of different numbers in rows of weakly decreasing length, with every row and every column increasing. It looks like a toy, yet the pairs of tableaux of one shape are in one-to-one correspondence with the permutations, and this has consequences far beyond the toy. Inverting a permutation swaps the two tableaux of its pair, and the permutations equal to their own inverses are the ones whose two tableaux coincide. That gives the number of involutions at once, and it connects the shape of the tableaux to the longest increasing subsequence, a quantity that every analysis of insertion sorting has to meet.

Two procedures carry the whole theory: insertion of a number into a tableau by bumping, and the deletion that undoes it. This chapter defines the tableau, counts the tableaux of a shape by a recurrence, builds the correspondence of Theorem C5.5.1.4.6 from the two procedures, and proves its symmetry, Theorem C5.5.1.4.9, by following the first row of each tableau and then handling the other rows by induction. The corollary that closes the proofs counts the involutions and shows that the squares of the numbers of tableaux of each shape add up to $n!$.

### The ideas

A shape is a list of row lengths $n_1\ge n_2\ge\cdots\ge n_m>0$, and a tableau of this shape is a filling of the cells by $n=n_1+\cdots+n_m$ different numbers that increase along each row to the right and down each column.

To insert a number $x$, put it in row 1 in place of the smallest entry that is larger than $x$. That entry is bumped down into row 2 and treated the same way. If a row has no entry larger than the number that arrives, the number goes to the end of the row, and the process stops. The rule is forced by the wish to keep rows increasing while changing as little as possible, and it adds exactly one cell to the shape, at the end of a row.

A procedure that adds a cell can be undone if the cell is known. Run the steps backwards: the entry in that cell moves up into the row above, where it replaces the largest entry that is smaller than it, and so on up to row 1. The entry that leaves row 1 is the number that was inserted.

Now insert $a_1,a_2,\ldots,a_n$ into an empty tableau in this order, and record in a second tableau the number $k$ in the cell that the insertion of $a_k$ added. The two tableaux have the same shape, and the process can be undone, because the cell that holds the largest recorded number is the cell to delete from. This is the correspondence.

Why does exchanging the two tableaux invert the permutation? The number that an element finds in row 1 depends only on the longest increasing chain that ends at it, and that chain length is symmetric in the two lines of the two-line array of the permutation. That is the heart of the symmetry, and it settles row 1; the other rows then follow because they are the same construction applied to the numbers that were bumped.

### Definitions, results and proofs

Everything rests on a precise notion of shape and tableau, so these come first.

**Definition C5.5.1.4.1 (tableau and shape, TAOCP Section 5.1.4).** A shape of size $n\ge0$ is a sequence of integers $\lambda=(n_1,\ldots,n_m)$ with $n_1\ge n_2\ge\cdots\ge n_m\ge1$ and $n_1+\cdots+n_m=n$. The cell $(i,j)$ lies in row $i$ and column $j$, and it belongs to the shape if $1\le i\le m$ and $1\le j\le n_i$. A tableau of shape $\lambda$ on a set $X$ of $n$ different numbers puts each element of $X$ in one cell of the shape, so that $T_{ij}<T_{i,j+1}$ and $T_{ij}<T_{i+1,j}$ whenever both cells belong to the shape. A cell of the shape is a corner if neither $(i,j+1)$ nor $(i+1,j)$ belongs to the shape. The empty shape has the empty tableau, and $n=0$ is allowed.

Node: 5.1.4-def-tableau · Lean: `TAOCP.S5_1_4.SYT`, `TAOCP.S5_1_4.numSYT`, `TAOCP.S5_1_4.IsStd`

The corners are the cells that can be removed, or added, without spoiling the staircase of row lengths: removing a corner cell from a shape gives a shape again, and adding a cell at the end of a row, so that the rows stay in order of length, gives a shape. The smallest entry of a tableau is in cell $(1,1)$, and the largest is in a corner, a fact that the next theorem exploits.

The array with rows $1\,4\,7$, $3\,6$ and $8$ is a tableau of shape $(3,2,1)$ on $\{1,3,4,6,7,8\}$: the rows increase, and so do the columns $1,3,8$ and $4,6$ and $7$. Its corners are the cells $(1,3)$, $(2,2)$ and $(3,1)$. Three arrays show how a filling can fail. The rows $1\,3$ and $2\,2$ use the number 2 twice; the rows $1\,5$ and $3\,2$ have a decreasing second row; but the rows $2\,5$ and $3\,4$ are a tableau of shape $(2,2)$ on $\{2,3,4,5\}$, since only the order matters and not which numbers are used.

How many tableaux does a shape have? The largest entry has to sit in a corner, and what remains is a smaller tableau, so the count satisfies a recurrence.

**Theorem C5.5.1.4.2 (counting tableaux by removing the largest, TAOCP Section 5.1.4).** Let $f(\lambda)$ be the number of tableaux of shape $\lambda$ on $\{1,\ldots,n\}$. Then $f(\emptyset)=1$, and for a shape $\lambda$ of size $n\ge1$, $f(\lambda)=\sum f(\lambda-c)$, where $c$ runs over the corners of $\lambda$ and $\lambda-c$ is the shape with the cell $c$ removed.

Node: 5.1.4-thm-count-recurrence · Lean: not yet stated

The recurrence builds a table of all the numbers $f(\lambda)$, one size at a time. The idea of the proof is to sort the tableaux of shape $\lambda$ by the position of the entry $n$.

*Proof.* In a tableau on $\{1,\ldots,n\}$ the entry $n$ has no larger entry to its right or below it, so no cell lies to its right or below it, and it sits in a corner $c$. Removing it leaves a tableau of shape $\lambda-c$ on $\{1,\ldots,n-1\}$. Conversely, putting $n$ in the cell $c$ of a tableau of shape $\lambda-c$ gives a tableau of shape $\lambda$, because $n$ is larger than all other entries. These two maps are inverses of each other, so tableaux of shape $\lambda$ with $n$ in the corner $c$ are in one-to-one correspondence with the tableaux of shape $\lambda-c$. Summing over the corners gives the claim. $\square$

The shape $(2,2)$ has one corner, so $f(2,2)=f(2,1)$, and $(2,1)$ has two corners, so $f(2,1)=f(1,1)+f(2)=1+1=2$. Hence $f(2,2)=2$, and the two tableaux are $\begin{smallmatrix}1&2\\3&4\end{smallmatrix}$ and $\begin{smallmatrix}1&3\\2&4\end{smallmatrix}$. A shape with two corners at the start, $(3,2)$ with corners $(1,3)$ and $(2,2)$, gives $f(3,2)=f(2,2)+f(3,1)=2+3=5$, where $f(3,1)=f(2,1)+f(3)=2+1=3$.

#### Insertion and deletion

The recurrence counts tableaux but does not connect them to permutations. For that a tableau must be able to absorb a new number, and the operation that does so is the one the correspondence is built on.

**Algorithm C5.5.1.4.3 (insertion into a tableau by bumping, TAOCP Section 5.1.4).** Input: a tableau $P$ and a number $x$ that is not in $P$. Output: a tableau that has the entries of $P$ and $x$, and a corner cell $(s,t)$ of its shape, the only cell that was added.

Node: 5.1.4-alg-insert · Lean: `TAOCP.S5_1_4.bump`, `TAOCP.S5_1_4.insertAt`

The idea is to put $x$ in row 1 in place of the smallest entry that is larger than $x$, and to send that entry to row 2 in the same way; the number bumped from a row is always larger than the number that bumped it.

```text
procedure Insert(P, x):
    i <- 1;  y <- x
    loop:
        if row i of P does not exist: start an empty row i
        if row i has an entry larger than y:
            j <- the column of the smallest entry larger than y
            swap y with P[i][j]          # y is now the bumped entry
            col[i] <- j;  i <- i + 1
        else:
            append y to the end of row i
            return (i, length of row i)
```

Let $P$ have the rows $1\,4\,7$, $3\,6$ and $8$, and insert $x=2$. Row 1 has the entries $1,4,7$, and the smallest entry larger than 2 is 4 in column 2. So 2 replaces 4: row 1 is $1\,2\,7$, and $y=4$. Row 2 is $3\,6$, and the smallest entry larger than 4 is 6 in column 2: row 2 becomes $3\,4$, and $y=6$. Row 3 is $8$, and 8 is larger than 6 in column 1: row 3 becomes $6$, and $y=8$. Row 4 does not exist, so it is started empty, it has no larger entry, and 8 is appended. The result has the rows $1\,2\,7$, $3\,4$, $6$, $8$, and the new cell is $(4,1)$. The inserted 2 and the bumped 4, 6, 8 moved, in the columns $2,2,1,1$; the bumped entries grow while the columns shrink, and both facts matter below.

The invariant is that, when the loop starts for row $i\ge2$, the number $y$ is larger than the entry above the column where it will land, and rows $1,\ldots,i-1$ are in their final form. Lemma C5.5.1.4.5 proves that the result is a tableau and that $(s,t)$ is a corner. The cost is one search of a row for each row visited: by scanning, the total length of the visited rows, and with binary search in each row at most $s\lceil\log_2(n+1)\rceil$ comparisons, where $s$ is the number of rows visited and $n$ the size of $P$.

**Algorithm C5.5.1.4.4 (deletion from a tableau at a corner, TAOCP Section 5.1.4).** Input: a tableau $P$ and a corner $(s,t)$ of its shape. Output: a tableau with the entry of the cell $(s,t)$ removed from the shape, and a number $x$, the number that Algorithm C5.5.1.4.3 would insert to add this cell.

Node: 5.1.4-alg-delete · Lean: not yet stated

To run insertion backwards, remove the entry of the corner and let it move up. In each row above, it replaces the largest entry that is smaller than it, and that entry moves up in turn. The entry that leaves row 1 is $x$.

```text
procedure Delete(P, s, t):
    y <- P[s][t];  remove the cell (s, t)
    for i <- s-1 down to 1:
        j <- the column of the largest entry of row i that is smaller than y
        swap y with P[i][j]
    return y
```

Take the result of the run above, with the rows $1\,2\,7$, $3\,4$, $6$, $8$, and delete the corner $(4,1)$. The entry 8 leaves, and $y=8$. In row 3, which is $6$, the largest entry smaller than 8 is 6: it is replaced by 8, and $y=6$. In row 2, which is $3\,4$, the largest entry smaller than 6 is 4: row 2 becomes $3\,6$, and $y=4$. In row 1, which is $1\,2\,7$, the largest entry smaller than 4 is 2: row 1 becomes $1\,4\,7$, and $y=2$. The result is the original tableau with the rows $1\,4\,7$, $3\,6$, $8$, and $x=2$, so the deletion has retraced the insertion step by step.

The invariant mirrors that of insertion: when the loop starts for row $i$, the entry $y$ is larger than the entry of $P$ above the cell where it will be placed, and the part below is already in its final form. The cost is one search per row above the corner, at most $s\lceil\log_2(n+1)\rceil$ comparisons with binary search. That the result is a tableau, and that the two procedures undo each other, is the content of the next lemma.

**Lemma C5.5.1.4.5 (insertion and deletion are inverse, TAOCP Section 5.1.4).** (a) If $P$ is a tableau and $x\notin P$, then the result $P'$ of Algorithm C5.5.1.4.3 is a tableau, and its cell $(s,t)$ is a corner. (b) If $(s,t)$ is a corner of a tableau $P'$, the result $P$ of Algorithm C5.5.1.4.4 is a tableau. (c) The two procedures undo each other: applying deletion at $(s,t)$ to the result of insertion of $x$ gives back $P$ and $x$, and applying insertion of the number $x$ that deletion returns to the result $P$ of a deletion gives back $P'$ and $(s,t)$.

Node: 5.1.4-lem-inverse · Lean: not yet stated

The proof turns on two facts about a run of insertion: the bumped numbers increase, $x=x_1<x_2<\cdots<x_s$, and the columns where they land do not increase, $c_1\ge c_2\ge\cdots\ge c_s=t$. The first makes each replacement respect the columns, and the second makes each respect the rows, so together they make the result a tableau, and they are also what lets deletion find its way back.

*Proof.* (a) Write $x_1=x$. In row $i$, if some entry is larger than $x_i$, let $c_i$ be the column of the smallest such entry, call that entry $x_{i+1}$, and replace it by $x_i$. Otherwise append $x_i$ to row $i$ (an empty row if row $i$ does not exist yet), and stop with $s=i$ and $t=c_s=$ the new length of row $s$. So $x_1<x_2<\cdots<x_s$.

First, $c_{i+1}\le c_i$ for $i<s$. If row $i+1$ has an entry in column $c_i$, that entry is below the old entry $x_{i+1}$ of row $i$, so it is larger than $x_{i+1}$, and the smallest entry larger than $x_{i+1}$ is in a column at most $c_i$. If row $i+1$ is shorter than $c_i$, then $x_{i+1}$ either replaces an entry of row $i+1$ or is appended after its last entry, so it lands in a column at most the length of row $i+1$ plus 1, which is at most $c_i$.

Now check the cell $(i,c_i)$ after the replacement, for $i<s$. Left: the entries are smaller than $x_i$, since $c_i$ is the first column with an entry larger than $x_i$. Right: the entries are larger than the old entry $x_{i+1}>x_i$. Above: if $i=1$ there is none. If $c_{i-1}=c_i$, the cell holds $x_{i-1}<x_i$. If $c_i<c_{i-1}$, the cell is an old entry left of column $c_{i-1}$ in row $i-1$, so it is smaller than $x_{i-1}<x_i$. Below: if $c_{i+1}=c_i$, the cell holds $x_{i+1}>x_i$. If $c_{i+1}<c_i$, the cell is an old entry below the old entry $x_{i+1}$, so larger than $x_{i+1}>x_i$.

For the appended cell $(s,t)$: all entries of row $s$ are smaller than $x_s$. If $s\ge2$, then $t\le c_{s-1}$ shows that the cell $(s-1,t)$ exists, and it holds $x_{s-1}$ or an entry smaller than $x_{s-1}$, so it is smaller than $x_s$. Row $s+1$, if it exists, has at most as many cells as the old row $s$, which is fewer than $t$. So the shape is valid and $(s,t)$ is a corner.

(b) Let $y_s$ be the entry of the corner $(s,t)$, and put $d_s=t$. For $i=s-1,\ldots,1$ let $d_i$ be the column of the largest entry of row $i$ smaller than $y_{i+1}$ (it exists, since the entry above the old cell of $y_{i+1}$ is smaller), call that entry $y_i$, and replace it by $y_{i+1}$. So $y_1<\cdots<y_s$ and $d_i\ge d_{i+1}$, because the entry of row $i$ in column $d_{i+1}$ is smaller than $y_{i+1}$. Check the cell $(i,d_i)$ after the replacement. Left: the entries are smaller than $y_i<y_{i+1}$. Right: the entries are not smaller than $y_{i+1}$ by the choice of $d_i$, and they are different from it, so they are larger. Above: if $d_{i-1}=d_i$ the cell holds $y_i<y_{i+1}$. Otherwise it is an old entry above the old entry $y_i$, so smaller than $y_i$. Below: if $d_{i+1}=d_i$ the cell holds $y_{i+2}>y_{i+1}$. If $d_{i+1}<d_i$, the cell is an old entry to the right of the old $y_{i+1}$, so larger than $y_{i+1}$. For $i=s-1$ the cell below $(s-1,d_{s-1})$ is the removed cell $(s,t)$ when $d_{s-1}=t$, and it does not exist when $d_{s-1}>t$, because row $s$ ends in column $t$. In both cases there is no entry below. Removing a corner leaves a shape.

(c) Take an insertion with the numbers $x_i$ and columns $c_i$ of part (a). After the replacement in row $i$, the largest entry smaller than $x_{i+1}$ is $x_i$ in column $c_i$: the entries to its left are smaller than $x_i$, and the entries to its right are larger than $x_{i+1}$. So a deletion at $(s,t)$ starts with $y_s=x_s$, finds $y_{s-1}=x_{s-1}$ in column $c_{s-1}$, and in general $y_i=x_i$ in column $c_i$, and it puts $x_{i+1}$ back in place. At the end the row $s$ is its old self and $y_1=x$. Conversely take a deletion with the numbers $y_i$ and columns $d_i$ of part (b). After it, the smallest entry of row 1 larger than $y_1$ is $y_2$ in column $d_1$, since the entries to its left are smaller than $y_1$ and $y_2>y_1$. So insertion of $y_1$ bumps $y_2$, then $y_3$ from row 2 in the same way, and so on, and $y_s$ is larger than every entry of the shortened row $s$, so it is appended in column $t$. The result is $P'$. $\square$

The run of Algorithm C5.5.1.4.3 above is an instance of the two facts: its bumped numbers $x_1,\ldots,x_4=2,4,6,8$ increase and its columns $2,2,1,1$ do not. A case where the process stops early shows the other ending. Insert 5 into the tableau with the rows $1\,4\,7$, $3\,6$, $8$. In row 1 the smallest entry larger than 5 is 7 in column 3, so row 1 becomes $1\,4\,5$ and 7 is bumped. Row 2 is $3\,6$ and has no entry larger than 7, so 7 is appended: row 2 is $3\,6\,7$, and the new cell $(2,3)$ is a corner. Deleting at $(2,3)$ takes 7 up; in row 1 the largest entry smaller than 7 is 5, which leaves and is the inserted number.

The two procedures give what is wanted: a way to pass from a permutation to a pair of tableaux and back.

**Theorem C5.5.1.4.6 (the correspondence between permutations and pairs of tableaux, TAOCP Section 5.1.4, Theorem A).** Consider the two-line arrays $\begin{pmatrix}q_1&\cdots&q_n\\p_1&\cdots&p_n\end{pmatrix}$ with $q_1<\cdots<q_n$ and with $p_1,\ldots,p_n$ different. These arrays are in one-to-one correspondence with the pairs $(P,Q)$ of tableaux of the same shape, where $P$ has the entries $\{p_i\}$ and $Q$ has the entries $\{q_i\}$. In particular (with $q_i=i$) the permutations of $\{1,\ldots,n\}$ are in one-to-one correspondence with the pairs of tableaux of the same shape on $\{1,\ldots,n\}$.

Node: 5.1.4-thm-correspondence · Lean: `TAOCP.S5_1_4.RSBijection` (stated only)

The first tableau $P$ is what the insertions produce, and $Q$ records in which order the cells appeared. The theorem carries the names of Robinson, who had it in a different form in 1938, and of Schensted, who found it again with insertion in 1961. The proof is the observation that Lemma C5.5.1.4.5 already says everything: forward steps and backward steps are inverse, so a pair of maps built from them is a pair of inverse maps.

*Proof.* Forward. Start with $P=Q=\emptyset$. For $k=1,\ldots,n$ insert $p_k$ into $P$ by Algorithm C5.5.1.4.3, which adds one corner cell $(s,t)$, and put $q_k$ into the cell $(s,t)$ of $Q$. By Lemma C5.5.1.4.5(a), $P$ is a tableau after each step. The shape of $Q$ is always the shape of $P$. $Q$ is a tableau: when $q_k$ is placed, its cell is a corner of the new shape, so its left and upper neighbours were placed before, and $q$ increases with $k$.

Backward. Given $(P,Q)$ of the same shape, let $q_n$ be the largest entry of $Q$. It is in a corner $(s,t)$. Apply Algorithm C5.5.1.4.4 to $P$ at $(s,t)$. This gives a tableau $P_{n-1}$ (Lemma C5.5.1.4.5(b)) and a number, which is $p_n$. Remove $q_n$ from $Q$ and repeat with the largest entry of the remaining tableau, which is still of the shape of $P_{n-1}$.

By Lemma C5.5.1.4.5(c) the backward step undoes the last forward step, and the forward step undoes the backward step. By induction on $n$ the two maps are inverse to each other. $\square$

Take $\pi=3\,6\,1\,5\,2\,4$. Each row of the table gives the number inserted, the new cell, the entries bumped and the tableau $P$ after the insertion, with its rows separated by a bar.

| Step $k$ | Inserted | New cell | Bumped | $P$ after the step |
|---|---|---|---|---|
| 1 | 3 | (1,1) | none | 3 |
| 2 | 6 | (1,2) | none | 3 6 |
| 3 | 1 | (2,1) | 3 | 1 6 \| 3 |
| 4 | 5 | (2,2) | 6 | 1 5 \| 3 6 |
| 5 | 2 | (3,1) | 5, 6 | 1 2 \| 3 5 \| 6 |
| 6 | 4 | (1,3) | none | 1 2 4 \| 3 5 \| 6 |

The result is $P$ with rows $1\,2\,4$, $3\,5$, $6$. In $Q$ the number $k$ is in the new cell of step $k$, so $Q$ has the rows $1\,2\,6$, $3\,4$, $5$. Both tableaux have the shape $(3,2,1)$, as the theorem says they must.

To see the backward direction work, start from $P=\begin{smallmatrix}1&3\\2&4\end{smallmatrix}$ and $Q=\begin{smallmatrix}1&2\\3&4\end{smallmatrix}$. The largest entry of $Q$ is 4 in the cell $(2,2)$. Deleting at $(2,2)$ from $P$ gives $y=4$, and in row 1 the largest entry smaller than 4 is 3, so row 1 is $1\,4$ and $p_4=3$. Now $P$ has the rows $1\,4$ and $2$, and $Q$ has $1\,2$ and $3$. The largest entry of $Q$ is 3 in $(2,1)$: $y=2$, and in row 1 the largest entry smaller than 2 is 1, so row 1 is $2\,4$ and $p_3=1$. Now $P$ is $2\,4$ and $Q$ is $1\,2$. The largest entry of $Q$ is 2 in $(1,2)$, which gives $p_2=4$, and the last entry is $p_1=2$. So the permutation is $2\,4\,1\,3$.

#### The first row and the classes

The correspondence is a bijection, but it is not yet clear why the two tableaux of a permutation play symmetric parts. The first row is the place to look, because there an insertion never touches anything but one row, and the column it lands in has a simple meaning.

**Lemma C5.5.1.4.7 (the first row, TAOCP Section 5.1.4).** Run the construction of Theorem C5.5.1.4.6 on an array with $q_1<\cdots<q_n$. For each $i$ let $c_i$ be the column of row 1 where the insertion of $p_i$ puts it. Then $c_i=1+\max\{c_j:j<i,\ p_j<p_i\}$, with $\max\emptyset=0$. Equivalently, $c_i$ is the largest $m$ for which there are indices $j_1<\cdots<j_m=i$ with $p_{j_1}<\cdots<p_{j_m}$. The elements with the same value $t$ of $c_i$ form the class $t$. In a class with indices $i_1<\cdots<i_k$ the numbers $p_{i_1}>\cdots>p_{i_k}$ decrease. At the end, $P_{1t}=p_{i_k}$ and $Q_{1t}=q_{i_1}$: the smallest $p$ and the smallest $q$ of class $t$.

Node: 5.1.4-lem-classes · Lean: not yet stated

The chain form is what matters. It depends on the columns of the array only through the relation "$q_j<q_i$ and $p_j<p_i$", and that relation does not change when the two lines of the array are exchanged; this is the fact that Theorem C5.5.1.4.9 uses. The number of classes is the length of row 1, so it is also the length of the longest increasing chain of $p$. The proof follows the first row as it evolves.

*Proof.* Induction on $i$. Suppose that after the insertions $1,\ldots,i-1$ the entry in column $c$ of row 1 is $R_c$, the latest inserted element of class $c$, and $R_1<\cdots<R_m$. A later element of a class lands in an occupied column and replaces a larger entry, so the elements of a class decrease in time. Now insert $p_i$. Let $m'$ be the number of entries $R_c$ smaller than $p_i$. Then $p_i$ lands in column $m'+1$, so $c_i=m'+1$. Let $j<i$ with $p_j<p_i$. Then $R_{c_j}\le p_j<p_i$, because $R_{c_j}$ is $p_j$ or a later, smaller element of its class. So $c_j\le m'$. If $m'\ge1$, then $R_{m'}$ is an element $j<i$ with $p_j<p_i$ and $c_j=m'$. So $\max\{c_j\}=m'$. The chain form follows by induction from the same recurrence. For the last claim: the first element of class $t$ appends a cell to row 1 and records its $q$ there, and later elements of the class add no cell to row 1. The entry that remains in column $t$ is the last element of the class, the smallest. $\square$

For $\pi=3\,6\,1\,5\,2\,4$ the classes of the entries, read off the run above, are $c=1,2,1,2,2,3$. Class 1 is $\{3,1\}$, class 2 is $\{6,5,2\}$, and class 3 is $\{4\}$. The first row of $P$ is the list of minima $1,2,4$, and the first row of $Q$ is the list of first positions $1,2,6$ of the classes. The formula for the class can be applied directly: for $p_5=2$ the earlier entries smaller than 2 are only $p_3=1$, of class 1, so $c_5=2$; for $p_6=4$ the earlier smaller entries are $3,1,2$ with classes $1,1,2$, so $c_6=3$.

Row 1 is settled. The remaining rows come from the numbers that row 1 pushed out, and the next lemma says that they are built by the same construction.

**Lemma C5.5.1.4.8 (the other rows, TAOCP Section 5.1.4).** Run the construction of Theorem C5.5.1.4.6 on an array with $q_1<\cdots<q_n$. Let the bumped array have, for every class with indices $i_1<\cdots<i_k$ and every $j=1,\ldots,k-1$, the column $(q_{i_{j+1}},p_{i_j})$, sorted by increasing top number. Then rows $2,3,\ldots$ of $P$ and of $Q$ are rows $1,2,\ldots$ of the pair that the construction gives for the bumped array.

Node: 5.1.4-lem-bumped · Lean: not yet stated

The bumped array lists the numbers that leave row 1, each with the $q$ of the insertion that pushed it out. It has fewer columns than the original array, by the number of classes, so an induction on the size is possible.

*Proof.* Insertion of $p_i$ into row 1 either appends it (the first element of a class, nothing leaves), or it replaces the previous element $p_{i_j}$ of its class, and that element is then inserted into row 2 by the same rule. Algorithm C5.5.1.4.3 treats row 2 and the rows below in the same way as row 1, and a cell added at row 2 or below is recorded in $Q$ with the number $q_i$ of the step. The numbers arrive in row 2 in the order of the steps, which is the order of $q$. So rows $2,3,\ldots$ of the pair are built by the construction from the columns $(q_i,\text{number bumped})$, which are the columns of the bumped array. $\square$

For $\pi=3\,6\,1\,5\,2\,4$ the bumped array has the columns $(3,3)$, $(4,6)$ and $(5,5)$: class 1 gives $(q_3,p_1)$, class 2 gives $(q_4,p_2)$ and $(q_5,p_4)$. Inserting 3, 6, 5 in this order gives the rows $3\,5$ and $6$, with $Q$ rows $3\,4$ and $5$, and these are rows 2 and 3 of the pair found above for the same permutation.

A longer permutation, $\pi=2\,7\,4\,1\,6\,3\,5$, shows a bumped array that is not already in order. Its classes are $1,2,2,1,3,2,3$ for the entries $2,7,4,1,6,3,5$: class 1 is $\{2,1\}$, class 2 is $\{7,4,3\}$ and class 3 is $\{6,5\}$. The bumped columns are $(4,2)$, $(3,7)$, $(6,4)$ and $(7,6)$ before sorting, so the array is $\begin{pmatrix}3&4&6&7\\7&2&4&6\end{pmatrix}$. Its pair has $P$ rows $2\,4\,6$ and $7$, and $Q$ rows $3\,6\,7$ and $4$, which are rows 2 and 3 of the pair of $\pi$, namely $2\,4\,6$, $7$ for $P$ and $3\,6\,7$, $4$ for $Q$.

Now both ingredients are in place: row 1 is described by chains, which are symmetric, and the lower rows by a smaller instance of the same problem.

**Theorem C5.5.1.4.9 (symmetry, TAOCP Section 5.1.4, Theorem B).** If the array $\begin{pmatrix}q_1&\cdots&q_n\\p_1&\cdots&p_n\end{pmatrix}$ with $q_1<\cdots<q_n$ corresponds to $(P,Q)$ by Theorem C5.5.1.4.6, then the array with the two lines exchanged and the columns sorted so that the top line increases corresponds to $(Q,P)$. In particular, if the permutation $a_1\ldots a_n$ corresponds to $(P,Q)$, then its inverse permutation corresponds to $(Q,P)$.

Node: 5.1.4-thm-symmetry · Lean: not yet stated

The two tableaux are made by very different processes, $P$ by bumping and $Q$ by recording, and nothing in the construction suggests that they could be exchanged. The theorem says that swapping the lines of the array does exactly that, and for a permutation the swap of the lines is the inverse.

*Proof.* Induction on $n$, treating row 1 by chains and the other rows by the bumped array. For $n=0$ there is nothing to prove. Let $A$ be the array and $A^-$ the array with the lines exchanged and the columns sorted. By the chain form of Lemma C5.5.1.4.7, the class of a column is the length of the longest chain of columns that increase in both lines, ending at that column, and this is the same in $A$ and in $A^-$. By the last claim of Lemma C5.5.1.4.7, the first row of $P$ for $A$ is the list of the smallest $p$ of each class, and the first row of $Q$ is the list of the smallest $q$ of each class. For $A^-$ the two roles are exchanged, so its first rows are the first row of $Q$ and the first row of $P$, in this order.

For the other rows, use Lemma C5.5.1.4.8. In $A$, a class with indices $i_1<\cdots<i_k$ has $q$ increasing and $p$ decreasing along the indices. It contributes the columns $(q_{i_{j+1}},p_{i_j})$ to the bumped array, $1\le j<k$. In $A^-$ the same class is ordered by the new top line, which is $p$, so its columns come in the order $i_k,i_{k-1},\ldots,i_1$. Consecutive columns are $i_{j+1}$ then $i_j$, and the rule of the lemma gives the column (top of the later one, bottom of the earlier one) $=(p_{i_j},q_{i_{j+1}})$. So the bumped array of $A^-$ is the bumped array of $A$ with its lines exchanged. It has fewer columns than $A$ (at least one class exists when $n\ge1$), so by the induction assumption its pair is the exchanged pair. By Lemma C5.5.1.4.8 the rows $2,3,\ldots$ of the pair for $A^-$ are the rows $2,3,\ldots$ of $(Q,P)$. $\square$

For $\pi=2\,7\,4\,1\,6\,3\,5$ the pair has $P$ with rows $1\,3\,5$, $2\,4\,6$, $7$ and $Q$ with rows $1\,2\,5$, $3\,6\,7$, $4$. The inverse permutation is $4\,1\,6\,3\,7\,5\,2$, and its pair is $(Q,P)$. The same holds for $\pi=3\,6\,1\,5\,2\,4$, whose pair is $P$ with the rows $1\,2\,4$, $3\,5$, $6$ and $Q$ with the rows $1\,2\,6$, $3\,4$, $5$: its inverse $3\,5\,1\,6\,4\,2$ has the tableau $P'$ with the rows $1\,2\,6$, $3\,4$, $5$ and $Q'$ with the rows $1\,2\,4$, $3\,5$, $6$, which is $(Q,P)$.

The symmetry has two immediate counting consequences, one from the bijection alone and one from the symmetry.

**Corollary C5.5.1.4.10 (involutions and the sum of squares, TAOCP Section 5.1.4, Corollary B).** For $n\ge0$ let $t_n$ be the number of permutations of $\{1,\ldots,n\}$ equal to their own inverse (involutions). Then: (a) $\sum_\lambda f(\lambda)^2=n!$, over the shapes $\lambda$ of size $n$. (b) $t_n=\sum_\lambda f(\lambda)$, the number of all tableaux on $\{1,\ldots,n\}$. (c) $t_0=t_1=1$ and $t_n=t_{n-1}+(n-1)t_{n-2}$ for $n\ge2$.

Node: 5.1.4-cor-involutions · Lean: `TAOCP.S5_1_4.SumSquares`, `TAOCP.S5_1_4.InvolutionCount` (stated only)

Part (a) counts the permutations in two ways, and it is a first check on the numbers $f(\lambda)$. Part (b) says that a permutation is its own inverse exactly when its two tableaux are equal, so involutions are counted by single tableaux. Part (c) is the usual recurrence for involutions, proved without tableaux, and it gives the numbers of the tables below.

*Proof.* (a) By Theorem C5.5.1.4.6 the permutations correspond to the pairs $(P,Q)$ of tableaux of the same shape, and for a shape $\lambda$ there are $f(\lambda)^2$ pairs. The number of permutations is $n!$.

(b) If $\pi=\pi^{-1}$ corresponds to $(P,Q)$, then Theorem C5.5.1.4.9 says that $\pi^{-1}$ corresponds to $(Q,P)$, so $(P,Q)=(Q,P)$ and $P=Q$ (the correspondence is one-to-one). Conversely, if $\pi$ corresponds to $(P,P)$, then $\pi^{-1}$ corresponds to $(P,P)$, so $\pi^{-1}=\pi$. So involutions correspond to the tableaux $P$ by $\pi\mapsto P$, and the number of tableaux of all shapes is $t_n$.

(c) Let $n\ge2$. An involution of $\{1,\ldots,n\}$ either fixes $n$, and the rest is an involution of $\{1,\ldots,n-1\}$: $t_{n-1}$ of them. Or it exchanges $n$ with some $j<n$ ($n-1$ choices), and the rest is an involution of the other $n-2$ numbers: $t_{n-2}$ of each. $\square$

For $n=4$ the shapes and their counts are $(4)$: 1, $(3,1)$: 3, $(2,2)$: 2, $(2,1,1)$: 3, $(1,1,1,1)$: 1. The squares add to $1+9+4+9+1=24=4!$, and the counts themselves add to $10=t_4$, which agrees with $t_4=t_3+3t_2=4+3\cdot2=10$. Three involutions show the equal pairs. The involution $3\,2\,1\,5\,4$ corresponds to the pair of equal tableaux with the rows $1\,4$, $2\,5$, $3$; the involution $2\,1\,4\,3$ to the pair with the rows $1\,3$, $2\,4$ twice; and the involution $1\,4\,3\,2$ to the pair with the rows $1\,2$, $3$, $4$ twice.

### Algorithms and programs

The two directions of the correspondence are now algorithms in their own right, and each is a loop around one of the procedures above.

**Algorithm C5.5.1.4.11 (the pair of tableaux of a permutation).** Input: a sequence $a_1\ldots a_n$ of different numbers. Output: the tableaux $P$ and $Q$ of Theorem C5.5.1.4.6.

Node: 5.1.4-alg-forward · Lean: `TAOCP.S5_1_4.rs`

The idea is to run Algorithm C5.5.1.4.3 for each number and to write the position $k$ in the cell that it adds.

```text
procedure PairOfTableaux(a, n):
    P <- empty;  Q <- empty
    for k <- 1 to n:
        (s, t) <- Insert(P, a[k])        # Algorithm 3
        put k in the cell (s, t) of Q
    return (P, Q)
```

The run on $3\,6\,1\,5\,2\,4$ is the table above. The cells added are $(1,1)$, $(1,2)$, $(2,1)$, $(2,2)$, $(3,1)$, $(1,3)$, so $Q$ has $1,2,6$ in row 1, $3,4$ in row 2 and $5$ in row 3.

The invariant is that after step $k$, $P$ is the tableau of the first $k$ numbers and $Q$ a tableau of $\{1,\ldots,k\}$ of the same shape; this is the forward half of the proof of Theorem C5.5.1.4.6. There are $n$ calls of Insert. With scanning, one call looks at each entry of $P$ at most once, so at most $n$ entries, and the total is $O(n^2)$ in the worst case. The length of row 1 of $P$ is the length of the longest increasing subsequence of $a$ (Lemma C5.5.1.4.7), so the algorithm computes that length along the way.

**Algorithm C5.5.1.4.12 (the permutation of a pair of tableaux).** Input: two tableaux $P$ and $Q$ of the same shape on $n$ numbers, with $Q$ on $\{1,\ldots,n\}$. Output: the permutation $a_1\ldots a_n$ with the pair $(P,Q)$.

Node: 5.1.4-alg-backward · Lean: not yet stated

The largest entry of $Q$ shows the corner to delete from $P$, and the number that deletion returns is the last entry of the permutation.

```text
procedure PermutationOfPair(P, Q, n):
    for k <- n down to 1:
        (s, t) <- the cell of Q that holds k      # a corner of the shape
        a[k] <- Delete(P, s, t)                   # Algorithm 4
        remove the cell (s, t) from Q
    return a
```

The input of the backward example above gives $a=2\,4\,1\,3$. The cells of $Q=\begin{smallmatrix}1&2\\3&4\end{smallmatrix}$ visited are $(2,2)$ for $k=4$, $(2,1)$ for $k=3$, $(1,2)$ for $k=2$, and $(1,1)$ for $k=1$.

The invariant is that before step $k$, $P$ and $Q$ are the pair of the permutation $a_1\ldots a_k$ (on the numbers still present); the step is the backward half of the proof of Theorem C5.5.1.4.6. The cost is like that of Algorithm C5.5.1.4.11: at most $n$ deletions with at most one search per row of $P$ each, in all $O(n^2)$ steps by scanning the rows, and fewer with a binary search.

The tables below hold the numbers that the theory predicts, so that the reader can test a program against them. The first fills the table of $f(\lambda)$ by Theorem C5.5.1.4.2, one size at a time, and shows all shapes for $n=5$ and $n=6$.

| $n$ | Shapes and the number $f(\lambda)$ of tableaux |
|---|---|
| 5 | $(5)$: 1, $(4,1)$: 4, $(3,2)$: 5, $(3,1,1)$: 6, $(2,2,1)$: 5, $(2,1,1,1)$: 4, $(1,1,1,1,1)$: 1 |
| 6 | $(6)$: 1, $(5,1)$: 5, $(4,2)$: 9, $(4,1,1)$: 10, $(3,3)$: 5, $(3,2,1)$: 16, $(3,1,1,1)$: 10, $(2,2,2)$: 5, $(2,2,1,1)$: 9, $(2,1,1,1,1)$: 5, $(1,1,1,1,1,1)$: 1 |

The squares of the entries add to $1+16+25+36+25+16+1=120=5!$ for $n=5$, and to $1+25+81+100+25+256+100+25+81+25+1=720=6!$ for $n=6$, as Corollary C5.5.1.4.10(a) requires.

The second table lists, for each $n$, the number of shapes, the sum of the numbers $f(\lambda)$ and the sum of their squares, and compares them with $t_n$ from the recurrence of Corollary C5.5.1.4.10(c) and with $n!$.

| $n$ | Shapes | Largest $f(\lambda)$ | $\sum f(\lambda)$ | $t_n$ | $\sum f(\lambda)^2$ | $n!$ |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 1 | 2 | 2 | 2 | 2 |
| 3 | 3 | 2 | 4 | 4 | 6 | 6 |
| 4 | 5 | 3 | 10 | 10 | 24 | 24 |
| 5 | 7 | 6 | 26 | 26 | 120 | 120 |
| 6 | 11 | 16 | 76 | 76 | 720 | 720 |
| 7 | 15 | 35 | 232 | 232 | 5040 | 5040 |
| 8 | 22 | 90 | 764 | 764 | 40320 | 40320 |
| 9 | 30 | 216 | 2620 | 2620 | 362880 | 362880 |
| 10 | 42 | 768 | 9496 | 9496 | 3628800 | 3628800 |

The columns $\sum f(\lambda)$ and $t_n$ agree, which is part (b), and so do $\sum f(\lambda)^2$ and $n!$, which is part (a). A reader can go further with a short program: build the pair for every permutation with $n\le7$, check that Algorithm C5.5.1.4.12 returns the permutation, that the inverse permutation gives $(Q,P)$, and that the two tableaux have the same shape; and test the formula of Lemma C5.5.1.4.7 for the class of each entry on all permutations with $n\le6$.

### The exercises

Start with Exercise 1, which carries out the correspondence on a nine-column array, and Exercise 2, which proves the chain description of the class of a column from Lemma C5.5.1.4.7; between them they test whether the insertion rule and the classes are understood. Exercises 5 and 7 test the symmetry: the reversed permutation gives the transposed tableau, so the first column measures the longest decreasing subsequence just as row 1 measures the longest increasing one. Exercise 6 asks what the odd columns of the tableau of an involution say about the permutation, and Exercises 8 and 9 use shapes to build permutations with no long monotone subsequence. Exercises 3 and 4 look at the correspondence from the side of a table of lines and of exchanges of neighbours, and Exercise 4, rated 30, is the hardest of this group. The exercises from 10 on belong with the next chapter and are guided there.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.1.4-1 | 16 |  | the pair of tableaux of a given two-line array of nine columns | `TAOCP.S5_1_4.Ex1.solved` | X3, Exercise 5.1.4-1 |
| 5.1.4-2 | 21 | M | the class of a column as the longest chain of columns that increase in both lines | not yet stated | X3, Exercise 5.1.4-2 |
| 5.1.4-3 | 24 | ▶ M | the correspondence built by a table of lines, each line made from the one above | not yet stated | X3, Exercise 5.1.4-3 |
| 5.1.4-4 | 30 | ▶ M | interchanges of neighbours that keep the tableau $P$, and the converse | not yet stated | X3, Exercise 5.1.4-4 |
| 5.1.4-5 | 22 | ▶ M | the tableau of the reversed permutation is the transpose | `TAOCP.S5_1_4.Ex5.statement` | X3, Exercise 5.1.4-5 |
| 5.1.4-6 | 26 | M | the number of odd columns of the tableau of an involution | `TAOCP.S5_1_4.Ex6.statement` | X3, Exercise 5.1.4-6 |
| 5.1.4-7 | 20 | M | the length of row 1 and of the first column as longest monotone subsequences | `TAOCP.S5_1_4.Ex7.statement` | X3, Exercise 5.1.4-7 |
| 5.1.4-8 | 18 | M | permutations of $n^2$ elements with no monotone subsequence longer than $n$ | `TAOCP.S5_1_4.Ex8.solved` | X3, Exercise 5.1.4-8 |
| 5.1.4-9 | 24 | M | the exact number of such permutations | not yet stated | X3, Exercise 5.1.4-9 |
| 5.1.4-10 | 20 | M | the sliding deletion leaves a tableau | not yet stated | X3, Exercise 5.1.4-10 |
| 5.1.4-11 | 20 |  | restoring the tableau from the two final indices of the sliding deletion | not yet stated | X3, Exercise 5.1.4-11 |
| 5.1.4-12 | 24 | M | the number of steps when the sliding deletion removes all elements | not yet stated | X3, Exercise 5.1.4-12 |
| 5.1.4-13 | 28 | M | a proof of Theorem C of the section | not yet stated | X3, Exercise 5.1.4-13 |
| 5.1.4-14 | 43 | M | a more direct proof of part (c) of Theorem D | not yet stated | X3, Exercise 5.1.4-14 |
| 5.1.4-15 | 20 | M | permutations of a multiset with ballot conditions on three letters | not yet stated | X3, Exercise 5.1.4-15 |
| 5.1.4-16 | 08 | M | the number of topological sorts of a given partial order | not yet stated | X3, Exercise 5.1.4-16 |
| 5.1.4-17 | 25 | HM | an identity for a sum of terms with the Vandermonde determinant | not yet stated | X3, Exercise 5.1.4-17 |
| 5.1.4-18 | 30 | HM | the sum of powers times the Vandermonde determinant, for all $m$ | not yet stated | X3, Exercise 5.1.4-18 |
| 5.1.4-19 | 40 | M | tableaux with both 1 and 2 in the first row | not yet stated | X3, Exercise 5.1.4-19 |
| 5.1.4-20 | 24 | ▶ M | labelings of a tree with every label below those of its descendants | not yet stated | X3, Exercise 5.1.4-20 |
| 5.1.4-21 | 31 | HM | shifted tableaux and their count | not yet stated | X3, Exercise 5.1.4-21 |
| 5.1.4-22 | 39 | M | fillings with repeated entries, rows nondecreasing and columns strictly increasing | not yet stated | X3, Exercise 5.1.4-22 |
| 5.1.4-23 | 30 | ▶ HM | the zigzag arrays of André and their generating function | not yet stated | X3, Exercise 5.1.4-23 |
| 5.1.4-24 | 28 | M | a sum of squared Vandermonde determinants with binomial weights | not yet stated | X3, Exercise 5.1.4-24 |
| 5.1.4-25 | 20 | M | the generating function of the involutions | not yet stated | X3, Exercise 5.1.4-25 |
| 5.1.4-26 | 21 | HM | the integral of $x^t\exp(-2x^2/\sqrt n)$ over the real line | not yet stated | X3, Exercise 5.1.4-26 |
| 5.1.4-27 | 24 | M | when one element lies above another in $Q$ | not yet stated | X3, Exercise 5.1.4-27 |
| 5.1.4-28 | 43 | M | the mean length of the longest increasing subsequence | not yet stated | X3, Exercise 5.1.4-28 |
| 5.1.4-29 | 25 | HM | the probability of a long increasing subsequence | `TAOCP.S5_1_4.Ex29.statement` | X3, Exercise 5.1.4-29 |
| 5.1.4-30 | 41 | M | the dual labeling of a partially ordered set | not yet stated | X3, Exercise 5.1.4-30 |
| 5.1.4-31 | 30 | HM | rook placements that are symmetric about both diagonals | not yet stated | X3, Exercise 5.1.4-31 |
| 5.1.4-32 | 21 | HM | the involution number as a moment of a normal variable | not yet stated | X3, Exercise 5.1.4-32 |
| 5.1.4-33 | 25 | M | whether a ratio of Vandermonde determinants is an integer | `TAOCP.S5_1_4.Ex33.statement` | X3, Exercise 5.1.4-33 |
| 5.1.4-34 | 25 |  | a shape with a hook of length $ab$ has a hook of length $a$ | `TAOCP.S5_1_4.Ex34.statement` | X3, Exercise 5.1.4-34 |
| 5.1.4-35 | 30 | ▶ | plane partitions and a correspondence with hook arrays | not yet stated | X3, Exercise 5.1.4-35 |
| 5.1.4-36 | 27 | HM | reverse plane partitions and the hook formula | not yet stated | X3, Exercise 5.1.4-36 |
| 5.1.4-37 | 20 | M | the generating function of all plane partitions | not yet stated | X3, Exercise 5.1.4-37 |
| 5.1.4-38 | 30 | ▶ M | the random walk on a hook graph and the hook formula | not yet stated | X3, Exercise 5.1.4-38 |
| 5.1.4-39 | 38 | M | a procedure on fillings of a shape, related to the hook formula | not yet stated | X3, Exercise 5.1.4-39 |
| 5.1.4-40 | 43 | HM | the shape of a random tableau and its limit | not yet stated | X3, Exercise 5.1.4-40 |
| 5.1.4-41 | 25 |  | the disorder of a library measured by moves of books | not yet stated | X3, Exercise 5.1.4-41 |
| 5.1.4-42 | 30 | ▶ | sorting a genome by flips of segments | not yet stated | X3, Exercise 5.1.4-42 |
| 5.1.4-43 | 35 |  | at most $n+1$ flips sort any genome | not yet stated | X3, Exercise 5.1.4-43 |
| 5.1.4-44 | 37 | M | the mean number of flips for a random genome | not yet stated | X3, Exercise 5.1.4-44 |

### Lean

The Lean file for this section takes shapes from Mathlib's `YoungDiagram` and works with standard tableaux, the fillings by the numbers $0,\ldots,n-1$, so statements about tableaux on an arbitrary set of numbers are not covered. It defines the tableaux of a shape and their number, the hook length, row insertion on tableaux written as lists of rows, and the pair of tableaux of a word. The correspondence, the sum of squares and the count of involutions appear as propositions only, with no proof, so Theorems C5.5.1.4.6 and C5.5.1.4.9 and Corollary C5.5.1.4.10 are not proved in Lean. What is proved is the count of tableaux for three small families of shapes: a single row, a single column and the shape $(2,1)$. The counting recurrence, the deletion, the inverse of insertion and the two lemmas on classes and the bumped array are not in the file.

Eight exercises (1, 5, 6, 7, 8, 29, 33 and 34) have statements in the problem files. Exercise 34 is stated for a hook of length $4b$ only, which is a special case of the exercise. Exercise 1 is solved by a checked computation of the tableaux, and Exercise 8 has a proof; the other six are statements alone.

### Notes and history

Robinson gave the correspondence in 1938 in a different form, as part of a problem in group theory, and stated the symmetry of Theorem C5.5.1.4.9 without a proof. Schensted found it again in 1961, described it by bumping, and used it for the longest increasing subsequence. Rothe devised the recurrence of Corollary C5.5.1.4.10(c) in 1800 to tabulate the numbers of involutions.
