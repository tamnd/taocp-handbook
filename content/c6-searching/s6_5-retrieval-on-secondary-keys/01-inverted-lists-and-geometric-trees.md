---
title: Inverted lists, compound attributes and geometric trees
follows: "6.5"
nodes: ["6.5-def-queries", "6.5-def-inverted", "6.5-thm-compound", "6.5-def-grid", "6.5-def-kdtree", "6.5-thm-kd-random", "6.5-def-quadtree", "6.5-(3)", "6.5-alg-inverted", "6.5-alg-kd"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Inverted lists, compound attributes and geometric trees

### Overview

A file ordered by its primary key answers a question about that key quickly and every other question slowly, since a query on a secondary attribute has to look at every record. The remedy is a structure indexed by the attribute itself. This file starts with the inverted list, which is such a structure, and with the merge that combines two lists for an AND query. It goes on to compound attributes, where a family of orderings of the attributes is shown to serve every partial query, and ends with the structures for points: the grid file, the k-d tree and the quadtree, each with a hand run of a range query. It uses the binary search trees of Section 6.2.2 and the B-trees of Section 6.2.4.

### The ideas

The first idea is to reverse the roles. The file lists the attributes of each record; the inverted file lists the records of each attribute value. A simple query is then one lookup, and an AND query is the intersection of two ordered lists, made in one pass over both.

An AND query on two attributes would be one lookup if the two were stored as a single compound attribute. The price is storage, because a record then appears in more lists, and Theorem C6.6.5.3 shows how few orderings are needed if every combination of attributes is to be covered.

For points with $k$ coordinates the attributes are numbers, and a query asks for a box. A grid cuts each coordinate into ranges and reads only the cells that meet the box. A tree that branches on the coordinates does the same adaptively, and visits only the nodes whose region meets the box.

### Definitions, results and proofs

Each structure below serves some kinds of question and not others, so the kinds come first.

**Definition C6.6.5.1 (queries on secondary keys).** A record has several attributes. A simple query gives one value of one attribute. A range query gives an interval of values of one attribute. A Boolean query combines simple and range queries with AND, OR and NOT. When every attribute has the two values $0$ and $1$, a basic query is a string of $0$, $1$ and $*$, one symbol for each attribute, and it asks for the records that agree with it in every position that is not $*$. A basic query with no $0$ is an inclusive query. A query that gives exact values for some attributes and leaves the others free is a partial match query.

Node: 6.5-def-queries · Lean: not yet stated

The section keeps to these kinds. A query that needs a computed quantity, such as the distance from a fixed point, is outside its scope unless that quantity is stored as an attribute.

In a file of books with the attributes LANGUAGE and YEAR, "LANGUAGE = Dutch" is a simple query, "$1990\le\text{YEAR}\le1999$" is a range query, and "(LANGUAGE = Dutch) AND NOT ($\text{YEAR}<1950$)" is a Boolean query. Binary attributes give the other family. With four of them, the basic query $1{*}0{*}$ asks for a $1$ in position $1$ and a $0$ in position $3$, and of the $16$ possible records $4$ match it: $1000$, $1001$, $1100$, $1101$. The query ${*}1{*}1$ is inclusive, and it is also a partial match query that gives positions $2$ and $4$.

**Definition C6.6.5.2 (inverted list).** For an attribute $A$ and a value $v$, the inverted list $L(A,v)$ is the increasing sequence of the numbers of the records whose attribute $A$ has the value $v$. The inverted file is the family of all these lists.

Node: 6.5-def-inverted · Lean: not yet stated

An AND query on $(A,v)$ and $(B,w)$ asks for the common entries of $L(A,v)$ and $L(B,w)$, an OR query for the merge of the two, and the query $(A,v)$ with NOT $(B,w)$ for the entries of the first list that are not in the second. For an attribute with two values a bit string with one bit per record is a shorter form of the list, and the Boolean operations become operations on words.

Take five records numbered $1$ to $5$ with the attributes (colour, size): $(r,s)$, $(g,l)$, $(r,l)$, $(b,s)$, $(r,s)$. Then $L(\text{colour},r)=(1,3,5)$ and $L(\text{size},s)=(1,4,5)$, and the AND query reads both lists once, with $3+3$ reads, and gives $(1,5)$. For the same file $L(\text{size},l)=(2,3)$, so colour $=r$ AND NOT size $=l$ keeps the entries of $(1,3,5)$ that are not in $(2,3)$ and gives $(1,5)$ again. As bit strings over the records $1$ to $5$ the two lists are $10101$ and $01100$, and $10101$ AND NOT $01100$ is $10001$, the same answer in one word operation.

Inverted lists serve one attribute at a time. If the queries specify any subset of the attributes, one can keep the file sorted on a compound attribute, and the question is how many sorted copies are needed.

**Theorem C6.6.5.3 (compound attributes for all partial queries, added by C6).** Let $n\ge1$. There are $\binom{n}{\lfloor n/2\rfloor}$ orderings of the attributes $\{1,\dots,n\}$ such that for every subset $S$ of the attributes some ordering has the elements of $S$ as its first $|S|$ entries. No smaller number of orderings has this property.

Node: 6.5-thm-compound · Lean: not yet stated

If the records are sorted lexicographically by the compound attribute that an ordering defines, the records with given values on its first $|S|$ attributes are consecutive. So these $\binom n{\lfloor n/2\rfloor}$ sorted copies of the file answer, by one binary search, every query that specifies exactly the attributes of some $S$. The book states the count and leaves a construction to exercise 6.5-1, which builds the orderings from lattice paths and also covers the case where every subset size $s$ satisfies $s\le k$ or $s\ge n-k$ for a smaller $k$. The proof below uses symmetric chains instead.

For $n=2$ the two orderings $(1,2)$ and $(2,1)$ have the prefixes $\emptyset,\{1\},\{1,2\}$ and $\emptyset,\{2\},\{1,2\}$, so all four subsets occur; one ordering would not do, because its only prefix of size $1$ covers one of the two subsets $\{1\}$, $\{2\}$. For $n=5$ the construction of the proof gives $\binom52=10$ chains and orderings:

| Chain | Ordering |
|---|---|
| $\emptyset\subset\{1\}\subset\{1,2\}\subset\{1,2,3\}\subset\{1,2,3,4\}\subset\{1,2,3,4,5\}$ | $12345$ |
| $\{5\}\subset\{1,5\}\subset\{1,2,5\}\subset\{1,2,3,5\}$ | $51234$ |
| $\{4\}\subset\{1,4\}\subset\{1,2,4\}\subset\{1,2,4,5\}$ | $41253$ |
| $\{4,5\}\subset\{1,4,5\}$ | $45123$ |
| $\{3\}\subset\{1,3\}\subset\{1,3,4\}\subset\{1,3,4,5\}$ | $31452$ |
| $\{3,5\}\subset\{1,3,5\}$ | $35124$ |
| $\{3,4\}\subset\{3,4,5\}$ | $34512$ |
| $\{2\}\subset\{2,3\}\subset\{2,3,4\}\subset\{2,3,4,5\}$ | $23451$ |
| $\{2,5\}\subset\{2,3,5\}$ | $25314$ |
| $\{2,4\}\subset\{2,4,5\}$ | $24513$ |

The chains hold $6+4+4+2+4+2+2+4+2+2=32=2^5$ subsets, each once. So the query that specifies attributes $3$ and $5$ uses the sorted copy for $35124$, and the query on $\{1,4,5\}$ uses the copy for $45123$.

The idea of the proof is to cut the subsets of $\{1,\dots,n\}$ into chains that grow one element at a time and are symmetric about the middle size; a chain is an ordering, because the elements added in turn are the order, and every chain passes through the middle size, which gives the lower bound.

*Proof.* Call a chain $A_0\subset A_1\subset\dots\subset A_r$ of subsets of $\{1,\dots,n\}$ with $|A_{i+1}|=|A_i|+1$ symmetric if $|A_0|+|A_r|=n$. Claim: the subsets of $\{1,\dots,n\}$ are partitioned into symmetric chains. For $n=0$ the one chain $(\emptyset)$ works. Given the partition for $n-1$, replace each chain $A_0\subset\dots\subset A_r$ by the two chains $A_0\subset\dots\subset A_r\subset A_r\cup\{n\}$ and, if $r\ge1$, $A_0\cup\{n\}\subset\dots\subset A_{r-1}\cup\{n\}$. Each is a chain of single steps. The first has $|A_0|+|A_r|+1=n$, so it is symmetric for $n$. The second has $|A_0|+1+|A_{r-1}|+1=|A_0|+|A_r|+1=n$ (as $|A_{r-1}|=|A_r|-1$ and $|A_0|+|A_r|=n-1$), so it is symmetric. Every subset of $\{1,\dots,n\}$ without $n$ is in the first new chain of its old chain. A subset $A_i\cup\{n\}$ is in the first new chain if $i=r$ and in the second if $i<r$, so it is in exactly one new chain. In a symmetric chain the sizes run through every integer from $|A_0|$ to $n-|A_0|$, and $|A_0|\le n/2$, so each chain contains exactly one subset of size $\lfloor n/2\rfloor$. Hence there are $\binom n{\lfloor n/2\rfloor}$ chains. Write each chain as the ordering that lists the elements of $A_0$ in increasing order, then the single elements of $A_1\setminus A_0,\dots,A_r\setminus A_{r-1}$ in turn, then the remaining attributes. The prefixes of this ordering include $A_0,\dots,A_r$, so every subset is a prefix of some ordering. For the lower bound, an ordering has exactly one prefix of size $\lfloor n/2\rfloor$, and each of the $\binom n{\lfloor n/2\rfloor}$ subsets of that size must be such a prefix. $\square$

Now to numerical attributes. Points in the plane or in space ask for boxes, and the first structure to answer them cuts the space into cells.

**Definition C6.6.5.4 (grid file, TAOCP eqs. 6.5(1) and 6.5(2)).** Points have $k$ coordinates. For each coordinate $i$, boundaries $-\infty=g_{i0}<g_{i1}<\dots<g_{ir_i}=+\infty$ cut the axis into $r_i$ ranges. The cell of a point $x$ is the vector $(j_1,\dots,j_k)$ with $0\le j_i<r_i$ and $g_{ij_i}\le x_i<g_{i(j_i+1)}$. The records of the points of one cell, or of a box of adjacent cells, are kept in one bucket.

Node: 6.5-def-grid · Lean: not yet stated

A range query on all coordinates becomes a list of cells: for each coordinate, the ranges that meet the query interval. Only the buckets of those cells are read, and the points in them are then tested one by one.

Take $k=2$ with the boundaries $-\infty<0<10<+\infty$ on the first axis ($r_1=3$) and $-\infty<5<+\infty$ on the second ($r_2=2$). The point $(3,7)$ has $0\le3<10$ and $5\le7$, so its cell is $(1,1)$. The point $(10,5)$ lies on two boundaries, and the rule $g_{ij_i}\le x_i$ puts it in the cell $(2,1)$. The query $2\le x_1\le12$, $x_2\le4$ meets the ranges $j_1\in\{1,2\}$ on the first axis and $j_2=0$ on the second, so it reads the $2$ buckets of the cells $(1,0)$ and $(2,0)$ out of $6$.

A grid has fixed boundaries, which suits evenly spread points. A tree adapts to the data, and the simplest one compares a single coordinate at each level.

**Definition C6.6.5.5 (k-d tree).** A $k$-d tree stores points of $\mathbb R^k$ with the coordinates $x_1,\dots,x_k$. A node on level $d$ (the root has level $0$) holds a point $p$ and compares the coordinate number $c=(d\bmod k)+1$: a new point $x$ goes to the left subtree if $x_c<p_c$ and to the right subtree otherwise.

Node: 6.5-def-kdtree · Lean: not yet stated

For $k=1$ this is the binary search tree of Section 6.2.2. The region of a node is the box cut out by the comparisons on the way from the root. The book also allows a tie-breaking rule by the serial number of a record, so that no two points share a coordinate value.

Insert the points $(5,4),(2,6),(8,1),(3,3),(7,7),(1,5),(9,8)$ in this order, with $k=2$. The root $(5,4)$ compares $x_1$. The point $(2,6)$ goes left ($2<5$), and $(8,1)$ goes right. The point $(3,3)$ goes left of the root, then compares $x_2$ with $(2,6)$: $3<6$, so it is the left child of $(2,6)$. The point $(7,7)$ goes right, then compares $x_2$ with $(8,1)$: $7\ge1$, so it is the right child. The point $(1,5)$ goes left of the root, then left of $(2,6)$ because $5<6$, then meets $(3,3)$ on level $2$ and compares $x_1$: $1<3$, so it is the left child of $(3,3)$. The point $(9,8)$ goes right of the root, right of $(8,1)$ because $8\ge1$, then meets $(7,7)$ on level $2$ and compares $x_1$: $9\ge7$, so it is the right child. A tie goes to the right: the point $(4,9)$ inserted into a tree whose root is $(4,4)$ compares $4$ with $4$ and goes to the right subtree.

How deep do such trees grow? For random points the answer is the one already known for binary search trees, because each comparison looks at a single coordinate.

**Theorem C6.6.5.6 (random k-d trees have the shape of random binary search trees, added by C6).** Let the points be independent and identically distributed, and let each coordinate have a continuous distribution. Then the shape of the $k$-d tree built from $N$ points has the same distribution as the shape of the binary search tree built from a random permutation of $N$ keys. In particular, the depth of the $N$-th insertion has the same distribution in both.

Node: 6.5-thm-kd-random · Lean: not yet stated

At each node only one coordinate is compared, and that comparison sees the same pattern of ranks as a comparison of keys in a binary search tree. The coordinates of a point may even depend on each other.

For $N=3$ the root is the first point. The other two points go to the same side when the coordinate $x_1$ of the root is the smallest or the largest of the three values of $x_1$, which has probability $2/3$, and to different sides with probability $1/3$; this is the same as for the binary search tree on $3$ keys. So the mean depth of the third insertion is $\frac13\cdot1+\frac23\cdot2=\frac53$ for every $k$, which agrees with the value $2(H_3-1)=2\cdot\frac56=\frac53$ for the binary search tree.

The proof is a recursion on the root: the rank of the root in its coordinate is uniform, and what falls on each side is again a sample from a continuous law, so the subtrees repeat the argument.

*Proof.* Claim: for every $m\ge0$, every starting level $d$ and every law of a point whose coordinates have continuous distributions, the shape of the tree built from $m$ independent points with that law, with the root on level $d$, has the law of the shape of a random binary search tree on $m$ keys. For $m\le1$ there is one shape. Let $m\ge2$ and $c=(d\bmod k)+1$. The first point $x$ is the root. The $m$ values of the coordinate $c$ are independent with one continuous law, so they are distinct with probability $1$, and the rank $\rho$ of $x_c$ among them is uniform on $1,\dots,m$. The left subtree gets the $\rho-1$ points with $y_c<x_c$ and the right subtree gets the other $m-\rho$ points. Given $x$ and the set of points that go left, the left points are independent with the law of a point conditioned on $y_c<x_c$, the right points are independent with the law conditioned on $y_c\ge x_c$, and the two groups are independent. Each conditioned law still has continuous coordinates, because an event of probability $0$ keeps probability $0$ after conditioning on an event of positive probability. By the claim for $\rho-1$ and $m-\rho$ points with the root on level $d+1$, the two subtrees are independent random binary search tree shapes of these sizes. A uniform root rank and two independent random subtrees of the resulting sizes is exactly the recursive description of the random binary search tree. This proves the claim, and the theorem is the case $d=0$. $\square$

A k-d tree makes a two-way choice by one coordinate. The quadtree uses all the coordinates at once.

**Definition C6.6.5.7 (quadtree).** In the plane, a node holds a point $p$, and a new point $x$ goes to one of four children according to the pair of signs of $x_1-p_1$ and $x_2-p_2$, where a difference of $0$ counts as non-negative. In $k$ dimensions a node has $2^k$ children.

Node: 6.5-def-quadtree · Lean: not yet stated

The choice by all coordinates makes the tree lower and each node larger. Insert the seven points of the k-d tree example in the same order, and number the child $i=[x_1\ge p_1]+2[x_2\ge p_2]$. The root $(5,4)$ gets $(2,6)$ as child $2$, $(8,1)$ as child $1$, $(3,3)$ as child $0$ and $(7,7)$ as child $3$. Then $(1,5)$ goes to child $2$ of the root and becomes child $0$ of $(2,6)$, and $(9,8)$ goes to child $3$ of the root and becomes child $3$ of $(7,7)$. The depths of the seven insertions are $0,1,1,1,1,2,2$, against $0,1,1,2,2,3,3$ in the k-d tree.

A range query shows the price of the larger node. In this tree the box $3\le x_1\le8$, $2\le x_2\le6$ meets all four quadrants of the root, so the search visits the root, $(3,3)$, $(8,1)$, $(2,6)$ and $(7,7)$, and it reports $(5,4)$ and $(3,3)$. Below $(2,6)$, child $0$ has the region $x_1<2$, which misses the box, so $(1,5)$ is not visited. Below $(7,7)$, child $3$ has the region $x_2\ge7$, which misses the box, so $(9,8)$ is not visited.

**Theorem C6.6.5.8 (mean insertion depth of a random quadtree, TAOCP eq. 6.5(3)).** For $N$ points drawn independently and uniformly from $[0,1]^k$, the mean depth of the $N$-th insertion into the $k$-dimensional quadtree is $\frac2k\ln N+O(1)$.

Node: 6.5-(3) · Lean: not yet stated

For $k=1$ the quadtree is the binary search tree, and the formula becomes $2\ln N+O(1)$, the cost of an unsuccessful search of Section 6.2.2. Each extra dimension divides the depth, because a node splits its region into $2^k$ parts instead of $2$. The book states the result without proof and cites the two papers named in the notes, and this file does not prove it either.

The first case that differs from the k-d tree is the third insertion, and it can be done exactly. The second and third points fall in the same quadrant of the root $p$ with probability $\sum_{\text{quadrants}}E[\text{volume}^2]=\prod_{i=1}^kE[p_i^2+(1-p_i)^2]=\left(\frac13+\frac13\right)^k=\left(\frac23\right)^k$. So the third point has depth $2$ with that probability and depth $1$ otherwise, and its mean depth is $1+(2/3)^k$: $5/3$ for $k=1$, $13/9$ for $k=2$ and $35/27$ for $k=3$. In the k-d tree the value is $5/3$ for every $k$, so the quadtree is already shallower for $k\ge2$.

For $k=1$ the mean depth of the $N$-th insertion is exactly $2(H_N-1)$, so the difference from $2\ln N$ is $2H_N-2-2\ln N$, which tends to $2\gamma-2\approx-0.8456$. The table gives this difference for $k=1$ exactly, and for $k=2$ and $k=3$ from a simulation (4000 random trees for each $k$, seed $20261202$; the standard error is about $0.05$). The simulated differences hardly change between $N=100$ and $N=1000$, within the error, which is what a constant term $O(1)$ looks like.

| $k$ | $N=100$ | $N=1000$ | source |
|---|---|---|---|
| 1 | $-0.836$ | $-0.845$ | exact |
| 2 | $0.396$ | $0.397$ | simulated |
| 3 | $0.661$ | $0.645$ | simulated |

### Algorithms and programs

An inverted file is only useful with a fast way to combine its lists, and the next algorithm is the merge that does it.

**Algorithm C6.6.5.9 (intersection of two ordered lists, added by C6).** Input: increasing lists $a_1<\dots<a_p$ and $b_1<\dots<b_q$. Output: the common entries, in increasing order.

Node: 6.5-alg-inverted · Lean: not yet stated

Keep one position in each list and advance the one that holds the smaller value, since that value cannot occur in the other list any more; when the two values are equal, output the value and advance both.

```text
function intersect(a, b):
    i <- 1; j <- 1; out <- empty
    while i <= p and j <= q:
        if a[i] = b[j]: append a[i] to out; i <- i + 1; j <- j + 1
        else if a[i] < b[j]: i <- i + 1
        else: j <- j + 1
    return out
```

Take $a=(1,3,5,8)$ and $b=(2,3,4,8,9)$. The pairs $(a_i,b_j)$ that the loop compares are $(1,2)$, $(3,2)$, $(3,3)$ found, $(5,4)$, $(5,8)$, $(8,8)$ found, and then $a$ is used up. The output is $(3,8)$ after $6$ turns of the loop.

For correctness, the invariant is that `out` holds, in increasing order, exactly the common entries that are smaller than $\min(a_i,b_j)$. It holds at the start, when `out` is empty. If $a_i<b_j$, then $a_i$ is smaller than every $b_{j'}$ with $j'\ge j$, and it is larger than every $b_{j'}$ with $j'<j$ that was passed, so $a_i$ is not common and can be skipped. The case $a_i>b_j$ is the same with the roles changed. If $a_i=b_j$, the value is common and it is larger than every entry in `out`. When one list is used up, no later entry of the other list can be common. Each turn increases $i+j$, so the loop stops.

Each turn advances at least one position, and the loop stops when one list is used up, so it makes at most $p+q-1$ turns. The other method, to look up each entry of the shorter list in the longer one, costs about $\min(p,q)\lg\max(p,q)$ comparisons. It wins when one list is much shorter, but it does not serve an OR query.

For points, the corresponding operation is the range query, which the k-d tree answers by pruning.

**Algorithm C6.6.5.10 (range query in a k-d tree, added by C6).** Input: the root of a $k$-d tree and a box $\prod_{i=1}^k[lo_i,hi_i]$. Output: the points of the tree that lie in the box.

Node: 6.5-alg-kd · Lean: not yet stated

At a node on level $d$ with $c=(d\bmod k)+1$, go left only if the box reaches below the coordinate $c$ of the node, and go right only if the box reaches that value or above.

```text
function range(node, d, lo, hi):
    if node = nil: return
    if lo[i] <= node.p[i] <= hi[i] for all i: report node.p
    c <- (d mod k) + 1
    if lo[c] < node.p[c]: range(node.left,  d + 1, lo, hi)
    if hi[c] >= node.p[c]: range(node.right, d + 1, lo, hi)
```

On the tree of the k-d tree example, take the box $3\le x_1\le8$, $2\le x_2\le6$.

| Node | Level, $c$ | In the box? | Go left? | Go right? |
|---|---|---|---|---|
| $(5,4)$ | $0$, $1$ | yes, reported | $3<5$, yes | $8\ge5$, yes |
| $(2,6)$ | $1$, $2$ | no ($x_1=2$) | $2<6$, yes | $6\ge6$, yes (nil) |
| $(3,3)$ | $2$, $1$ | yes, reported | $3<3$, no | yes (nil) |
| $(8,1)$ | $1$, $2$ | no ($x_2=1$) | $2<1$, no | $6\ge1$, yes |
| $(7,7)$ | $2$, $1$ | no ($x_2=7$) | $3<7$, yes (nil) | $8\ge7$, yes |
| $(9,8)$ | $3$, $2$ | no | (nil) | (nil) |

The answer is $\{(5,4),(3,3)\}$, found after visiting six of the seven nodes. The node $(1,5)$ is cut off, because its region lies in $x_1<3$.

The invariant is that every point in the subtree of a node lies in the region of the node. A point of the left subtree has $x_c<p_c$, so if $lo_c\ge p_c$ no point of the left subtree is in the box. A point of the right subtree has $x_c\ge p_c$, so if $hi_c<p_c$ no point of the right subtree is in the box. So the two tests skip only subtrees with no answer, and every visited node is tested. Each call goes one level down, so the recursion stops.

The cost is one visit for each node whose region meets the box and whose parent was visited. For a balanced tree and a query that fixes $t$ of the $k$ coordinates exactly, Bentley proved that the search takes $O(N^{1-t/k})$ steps; the book quotes this bound and other bounds for boxes and nearest neighbours.

### The exercises

The table of the 20 exercises of Section 6.5 is in the second file of this chapter. Exercise 6.5-1 gives the book's construction of the orderings of Theorem C6.6.5.3, so it is worth comparing with the proof above, and exercise 6.5-14 asks about deletion in quadtrees and k-d trees, which none of the algorithms here handles.

### Lean

The results of this file are checked by hand and by short programs, not in Lean. A formal version would model inverted lists as lists of natural numbers, and the intersection algorithm, with its correctness and its bound of $p+q-1$ turns, would be the first thing to state. The probabilistic theorems on trees need a measure-theoretic setting, and the quadtree depth is quoted without proof, so both lie outside such a treatment.

### Notes and history

The first published method for secondary keys is by L. R. Johnson (1961), and the multilist system was developed at about the same time by N. S. Prywes and his coworkers. The compound attributes with permuted orderings are due to V. Y. Lum (1970). The grid file is due to Nievergelt, Hinterberger and Sevcik (1984). The quadtree is due to Finkel and Bentley (1974), and the k-d tree to Bentley (1975). The mean insertion depth of random quadtrees was found in 1988 by Devroye and Laforest and, independently, by Flajolet, Gonnet, Puech and Robson. For random k-d trees, Flajolet and Puech showed that a partial match query costs a little more than in a balanced tree; eqs. 6.5(5) and 6.5(6) give the small extra exponent.
