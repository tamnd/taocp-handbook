---
title: The optimum binary search tree
follows: "6.2.2"
nodes: ["6.2.2-def-weights", "6.2.2-lem-cost-recurrence", "Algorithm 6.2.2K", "6.2.2-lem-quadrangle", "6.2.2-thm-monotone-roots", "6.2.2-ex-optimum"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The optimum binary search tree

### Overview

When the keys are not equally likely, the best tree is not the balanced one: a key that is asked for often should stand near the root, even at the price of deeper leaves elsewhere. To make this precise, give each key and each gap a weight and define the cost of a tree as the weighted number of comparisons. The best tree of a range of keys is built from best trees of two smaller ranges, and this recurrence gives a dynamic program of cubic time. A further fact, that the best roots move to the right as the range grows, cuts the time to quadratic. The part ends with a table of costs and roots for five keys, worked out by hand.

### The ideas

The key $k$ is asked for with the weight $p_k$. A search that fails in the gap $j$, between the keys $j$ and $j+1$, has the weight $q_j$. The weights are not forced to add up to $1$. The cost of a tree is the sum of the weights times the number of comparisons: a key on level $l$ takes $l+1$ comparisons, and a gap on level $l$ takes $l$.

The tree of a range of the table, from the gap $i$ to the gap $j$ with the keys $i+1,\ldots,j$ between them, has a root $k$ and two subtrees on the smaller ranges $i..k-1$ and $k..j$. If the whole tree is best, so is each subtree, because the two choices do not interact; this is the recurrence that makes dynamic programming possible.

Looking at all roots of every range costs too much. But if a range grows by a gap on the right, a best root does not move to the left, and likewise for a gap added on the left it does not move right. So the roots to test in a range lie between the best roots of the two ranges that are one shorter, and the program has far fewer roots to look at.

### Definitions, results and proofs

The definitions fix the weights of a range and the cost of a tree on it.

**Definition C6.6.2.2.14 (weights and cost).** Let $n\ge0$. Let there be given nonnegative numbers $p_1,\ldots,p_n$ and $q_0,\ldots,q_n$. For $0\le i\le j\le n$ let $w(i,j)=q_i+p_{i+1}+q_{i+1}+\cdots+p_j+q_j$. For a binary search tree $T$ on the keys $1,\ldots,n$ let $\ell(k)$ be the level of the node $k$ and let $\ell'(j)$ be the level of the external node of the gap $j$ (between the keys $j$ and $j+1$). A tree with the least cost is optimum, and $c(i,j)$ is the least cost of a tree on the keys $i+1,\ldots,j$ with the weights $p_{i+1},\ldots,p_j$ and $q_i,\ldots,q_j$. The cost of $T$ is
$$C(T)=\sum_{k=1}^np_k(\ell(k)+1)+\sum_{j=0}^nq_j\,\ell'(j).$$

Node: 6.2.2-def-weights · Lean: not yet stated

If all $q_j=0$ and all $p_k=\frac1n$, the cost is the mean number of comparisons of a successful search; if all $p_k=0$ and all $q_j=\frac1{n+1}$, it is the mean of a failed search; the general cost mixes the two. As a small case, let $n=2$, $p=(4,1)$ and $q=(1,0,2)$. The tree with the root $1$ and the right child $2$ has the levels $\ell(1)=0$, $\ell(2)=1$, $\ell'(0)=1$, $\ell'(1)=2$, $\ell'(2)=2$, so its cost is $4\cdot1+1\cdot2+1\cdot1+0\cdot2+2\cdot2=11$. The tree with the root $2$ and the left child $1$ has $\ell(2)=0$, $\ell(1)=1$, $\ell'(0)=2$, $\ell'(1)=2$, $\ell'(2)=1$, so its cost is $1\cdot1+4\cdot2+1\cdot2+0\cdot2+2\cdot1=13$. The first tree is the better one, and $c(0,2)=11$.

An edge case is the range with no key: for $i=j$ the tree has no key and one gap on level $0$, so $c(i,i)=0$, although $w(i,i)=q_i$. For $n=1$ with $p_1=3$ and $q_0=q_1=1$ the only tree has the cost $3\cdot1+1\cdot1+1\cdot1=5=w(0,1)$, so $c(0,1)=5$.

The cost of a tree is easy to state but hard to minimize directly. The next lemma shows how it splits at the root.

**Lemma C6.6.2.2.15 (the recurrence of the cost).** Let $c(i,i)=0$. For $0\le i<j\le n$ a root $k$ gives a best tree exactly when it reaches the minimum in
$$c(i,j)=w(i,j)+\min_{i<k\le j}\bigl(c(i,k-1)+c(k,j)\bigr).$$

Node: 6.2.2-lem-cost-recurrence · Lean: not yet stated

The cost of a tree is the weight of the whole range plus the costs of the two subtrees, because every node and every gap lies one level lower in the tree than in its subtree, and each level costs the weight once. Take $p=(4,1)$ and $q=(1,0,2)$ again, with $i=0$ and $j=2$. Here $w(0,2)=1+4+0+1+2=8$. For the root $k=1$ the right range is $1..2$ with the one key $2$, and $c(1,2)=w(1,2)=0+1+2=3$, so $c(0,0)+c(1,2)=3$ and the total is $8+3=11$. For the root $k=2$ the left range is $0..1$ with the key $1$, and $c(0,1)=w(0,1)=1+4+0=5$, so the total is $8+5=13$. These are the two costs found above. For $n=1$ the recurrence gives $c(0,1)=w(0,1)+c(0,0)+c(1,1)=5+0+0=5$.

The proof is a bookkeeping of levels: moving a subtree under a root adds one to the level of each of its nodes and gaps, which adds its total weight to its cost.

*Proof.* Let $T$ be a tree on the keys $i+1,\ldots,j$ with the root $k$, the left subtree $A$ on the keys $i+1,\ldots,k-1$ and the right subtree $B$ on the keys $k+1,\ldots,j$. The gaps of $A$ are $i,\ldots,k-1$ and the gaps of $B$ are $k,\ldots,j$. The root takes one comparison, so it costs $p_k$. Each key and each gap of $A$ or $B$ lies one level deeper in $T$ than in the subtree, so it costs its weight more than in the subtree. Hence $C(T)=p_k+C(A)+w(i,k-1)+C(B)+w(k,j)$. The weights $p_k$, $w(i,k-1)$ and $w(k,j)$ cover the keys $i+1,\ldots,j$ and the gaps $i,\ldots,j$ once each, so their sum is $w(i,j)$. So $C(T)=w(i,j)+C(A)+C(B)$. The choices of $A$ and $B$ are independent, so for a fixed root $k$ the least cost is $w(i,j)+c(i,k-1)+c(k,j)$, reached when $A$ and $B$ are best trees of their ranges. The least over $k$ is $c(i,j)$. A root $k$ belongs to a best tree exactly when its value is the least. For $i=j$ the tree has only a gap on level $0$, so the cost is $0$. $\square$

To speed up the program, the structure of $c$ itself is needed. The inequality below is the one property of $c$ that the next theorem uses.

**Lemma C6.6.2.2.16 (the quadrangle inequality).** For $0\le i\le i'\le j\le j'\le n$,
$$c(i,j)+c(i',j')\le c(i,j')+c(i',j).$$

Node: 6.2.2-lem-quadrangle · Lean: not yet stated

The range $i'..j$ lies inside the range $i..j'$, and the inequality says that two ranges that overlap cost no more together than the long range and the short range inside it. In the worked run below, take $(i,i',j,j')=(0,1,2,3)$. Then $c(0,2)+c(1,3)=15+18=33$ and $c(0,3)+c(1,2)=33+5=38$, so $33\le38$. Take $(1,2,4,5)$: $c(1,4)+c(2,5)=24+31=55$ and $c(1,5)+c(2,4)=42+14=56$. The inequality can also be an equality. For $(0,1,3,5)$: $c(0,3)+c(1,5)=33+42=75$ and $c(0,5)+c(1,3)=57+18=75$. For $i'=j$ the inequality reads $c(i,j)+c(j,j')\le c(i,j')$, and for $(0,2,2,4)$ it gives $15+14=29\le39$.

The weights $w$ need two facts. First, $w$ obeys the same relation with equality: with $U(m)=q_0+\sum_{t=1}^m(p_t+q_t)$ one has $w(i,j)=U(j)-U(i)+q_i$, so for $i\le i'\le j\le j'$
$$w(i,j)+w(i',j')=U(j)-U(i)+q_i+U(j')-U(i')+q_{i'}=w(i,j')+w(i',j).$$

Call this fact W1. Second, $w(a,b)\le w(a',b')$ when $a'\le a$ and $b\le b'$, because $w(a',b')$ is a sum of all the weights of $w(a,b)$ and of more nonnegative weights (W2).

The proof is an induction on the outer length $j'-i$ that exchanges best roots. Take a best root of each of the two long ranges, and try each one as a root of the other range; the induction hypothesis on smaller quadruples then closes the gap that the exchange leaves.

*Proof.* Use induction on $j'-i$. Use the lemma on the cost: $c(a,b)=w(a,b)+\min_{a<k\le b}\bigl(c(a,k-1)+c(k,b)\bigr)$.

If $i=i'$ or $j=j'$, both sides are the same sum, so the inequality holds. If $j'-i=0$ this is the case. So let $i<i'$ and $j<j'$, and assume the inequality for every quadruple whose outer length is less than $j'-i$.

*Case $i'=j$.* Here $c(j,j)=0$, and the claim is $c(i,j)+c(j,j')\le c(i,j')$ with $i<j<j'$. Let $k$ be a best root of the range $i..j'$, so $i<k\le j'$ and $c(i,j')=w(i,j')+c(i,k-1)+c(k,j')$.

If $k\le j$: the induction gives, for the quadruple $(k,j,j,j')$ of outer length $j'-k<j'-i$, that $c(k,j)+c(j,j')\le c(k,j')$. The root $k$ is allowed in the range $i..j$, so $c(i,j)\le w(i,j)+c(i,k-1)+c(k,j)$. Then
$$c(i,j)+c(j,j')\le w(i,j)+c(i,k-1)+c(k,j)+c(j,j')\le w(i,j')+c(i,k-1)+c(k,j')=c(i,j'),$$
where W2 gives $w(i,j)\le w(i,j')$.

If $k>j$: the induction for $(i,j,j,k-1)$, of outer length $k-1-i<j'-i$, gives $c(i,j)+c(j,k-1)\le c(i,k-1)$. The root $k$ is allowed in the range $j..j'$, so $c(j,j')\le w(j,j')+c(j,k-1)+c(k,j')$. Then
$$c(i,j)+c(j,j')\le w(j,j')+c(i,j)+c(j,k-1)+c(k,j')\le w(i,j')+c(i,k-1)+c(k,j')=c(i,j'),$$
where W2 gives $w(j,j')\le w(i,j')$.

*Case $i<i'<j<j'$.* Let $x$ be a best root of the range $i..j'$ and $y$ a best root of the range $i'..j$. So $c(i,j')=w(i,j')+c(i,x-1)+c(x,j')$ and $c(i',j)=w(i',j)+c(i',y-1)+c(y,j)$.

If $x\le y$: the root $x$ is allowed in the range $i..j$, because $x\le y\le j$, and the root $y$ is allowed in the range $i'..j'$. So
$$c(i,j)+c(i',j')\le w(i,j)+w(i',j')+c(i,x-1)+c(x,j)+c(i',y-1)+c(y,j').$$
The induction for $(x,y,j,j')$, of outer length $j'-x<j'-i$, gives $c(x,j)+c(y,j')\le c(x,j')+c(y,j)$. With W1 the right side is at most $w(i,j')+w(i',j)+c(i,x-1)+c(x,j')+c(i',y-1)+c(y,j)=c(i,j')+c(i',j)$.

If $x>y$: the root $y$ is allowed in the range $i..j$, because $i<i'<y\le j$, and the root $x$ is allowed in the range $i'..j'$, because $i'<y<x\le j'$. So
$$c(i,j)+c(i',j')\le w(i,j)+w(i',j')+c(i,y-1)+c(y,j)+c(i',x-1)+c(x,j').$$
The induction for $(i,i',y-1,x-1)$, which holds because $i\le i'\le y-1\le x-1$ and has outer length $x-1-i<j'-i$, gives $c(i,y-1)+c(i',x-1)\le c(i,x-1)+c(i',y-1)$. With W1 the right side is at most $w(i,j')+w(i',j)+c(i,x-1)+c(x,j')+c(i',y-1)+c(y,j)=c(i,j')+c(i',j)$. $\square$

The inequality is what makes best roots monotone, and that is the fact that speeds up the program.

**Theorem C6.6.2.2.17 (the roots move right).** For $0\le i<j\le n$ let $r(i,j)$ be the smallest root of a best tree for the range $i..j$. Then
$$r(i,j-1)\le r(i,j)\le r(i+1,j)\qquad(j-i\ge2).$$

Node: 6.2.2-thm-monotone-roots · Lean: not yet stated

The theorem lets the program of the next part test only the roots between $r(i,j-1)$ and $r(i+1,j)$. The sizes of these intervals add up to the order of $n^2$ over all ranges, while testing every root of every range takes the order of $n^3$. In the worked run below, $r(1,4)=3$ lies between $r(1,3)=3$ and $r(2,4)=3$, and $r(0,5)=3$ lies between $r(0,4)=3$ and $r(1,5)=3$. The interval can also be wide: $r(2,5)=5$ lies between $r(2,4)=3$ and $r(3,5)=5$, and $r(0,3)=3$ lies between $r(0,2)=1$ and $r(1,3)=3$.

Each inequality is a contradiction argument: if a root to the left of the old best root became best for the longer range, the quadrangle inequality would make it already best for the shorter one.

*Proof.* Write $g(k)=c(i,k-1)+c(k,j)$ for the root test of the range $i..j$, so a root $k$ is best exactly when $g(k)$ is least.

*The left inequality.* Let $i<m$, $x=r(i,m)$ and let $y<x$ with $y>i$. The root $y$ is not best for $i..m$, because $x$ is the smallest best root. So $c(i,y-1)+c(y,m)>c(i,x-1)+c(x,m)$. The quadrangle inequality for $(y,x,m,m+1)$ is allowed, since $y<x\le m$, and it gives $c(y,m)+c(x,m+1)\le c(y,m+1)+c(x,m)$. So
$$\bigl(c(i,y-1)+c(y,m+1)\bigr)-\bigl(c(i,x-1)+c(x,m+1)\bigr)\ge\bigl(c(i,y-1)+c(y,m)\bigr)-\bigl(c(i,x-1)+c(x,m)\bigr)>0.$$
So the root $y$ is worse than the root $x$ for the range $i..m+1$. No root less than $x$ is best for $i..m+1$, so $r(i,m+1)\ge x=r(i,m)$. Put $m=j-1$.

*The right inequality.* Let $j-i\ge2$, $z=r(i+1,j)$ and suppose that $s=r(i,j)>z$. Then $z\ge i+2$ and $s\le j$. The root $z$ is not best for $i..j$, because $s$ is the smallest best root and $z<s$. So $c(i,z-1)+c(z,j)>c(i,s-1)+c(s,j)$. The quadrangle inequality for $(i,i+1,z-1,s-1)$ is allowed, since $i\le i+1\le z-1\le s-1$, and it gives $c(i,z-1)+c(i+1,s-1)\le c(i,s-1)+c(i+1,z-1)$. So
$$\bigl(c(i+1,z-1)+c(z,j)\bigr)-\bigl(c(i+1,s-1)+c(s,j)\bigr)\ge\bigl(c(i,z-1)+c(z,j)\bigr)-\bigl(c(i,s-1)+c(s,j)\bigr)>0.$$
So $z$ is worse than $s$ for the range $i+1..j$, which contradicts that $z$ is a best root there ($s$ is allowed there, since $z<s\le j$). So $r(i,j)\le z$. $\square$

The proof works for the smallest best root, and the same argument with the largest best root gives the same two inequalities.

### Algorithms and programs

The theorem turns the recurrence into a program that fills a table by the length of the range.

**Algorithm C6.6.2.2.18 (the optimum tree by dynamic programming).** Input: $n\ge1$ and the weights $p_1,\ldots,p_n$, $q_0,\ldots,q_n$. Output: the costs $c(i,j)$ and the smallest best roots $r(i,j)$ for all ranges, so the optimum tree for $0..n$.

Node: Algorithm 6.2.2K · Lean: not yet stated

Fill the table by the length $d=j-i$ of the range. For $d=1$ the only root is $i+1$. For $d\ge2$ test only the roots from $r(i,j-1)$ to $r(i+1,j)$, which are known because those ranges have the length $d-1$.

```text
function optimum_tree(p[1..n], q[0..n]):
    for i <- 0 to n: c[i,i] <- 0; w[i,i] <- q[i]
    for d <- 1 to n:
        for i <- 0 to n - d:
            j <- i + d
            w[i,j] <- w[i,j-1] + p[j] + q[j]
            if d = 1: lo <- j; hi <- j
            else: lo <- r[i,j-1]; hi <- r[i+1,j]
            best <- infinity
            for k <- lo to hi:
                if c[i,k-1] + c[k,j] < best:
                    best <- c[i,k-1] + c[k,j]; r[i,j] <- k
            c[i,j] <- w[i,j] + best
    return c, r
```

After the pass of the length $d$, $c(i,j)$ and $r(i,j)$ are right for all ranges with $j-i\le d$. The inner loop uses only $c$ of shorter ranges and $r$ of ranges of the length $d-1$, which are right by this invariant. The loop keeps the first root that reaches the least value, which is the smallest. By the lemma on the cost and the theorem on the roots, the smallest best root lies in $[r(i,j-1),r(i+1,j)]$, so the test finds the least cost and the smallest best root. The tree is read from $r$: the root of $i..j$ is $r(i,j)$, the left subtree is $i..r(i,j)-1$ and the right subtree is $r(i,j)..j$.

For a run by hand take $n=5$, $p=(4,2,6,1,5)$ and $q=(1,3,0,2,1,2)$. The weights $w(i,j)$ are in the first table, the costs $c(i,j)$ and the roots $r(i,j)$ in the second. In both tables the row is $i$ and the column is $j$.

Node: 6.2.2-ex-optimum · Lean: not yet stated

| $w(i,j)$ | $j=0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|---|
| $i=0$ | 1 | 8 | 10 | 18 | 20 | 27 |
| $1$ | | 3 | 5 | 13 | 15 | 22 |
| $2$ | | | 0 | 8 | 10 | 17 |
| $3$ | | | | 2 | 4 | 11 |
| $4$ | | | | | 1 | 8 |
| $5$ | | | | | | 2 |

| $c(i,j)$ and $r(i,j)$ | $j=1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $i=0$ | 8 (1) | 15 (1) | 33 (3) | 39 (3) | 57 (3) |
| $1$ | | 5 (2) | 18 (3) | 24 (3) | 42 (3) |
| $2$ | | | 8 (3) | 14 (3) | 31 (5) |
| $3$ | | | | 4 (4) | 15 (5) |
| $4$ | | | | | 8 (5) |

Each entry is $c(i,j)$ followed by $r(i,j)$ in brackets. Consider $c(0,3)$ with $w(0,3)=18$. The roots are tested from $r(0,2)=1$ to $r(1,3)=3$. The root $1$ gives $c(0,0)+c(1,3)=0+18=18$. The root $2$ gives $c(0,1)+c(2,3)=8+8=16$. The root $3$ gives $c(0,2)+c(3,3)=15+0=15$. The least is $15$, so $c(0,3)=18+15=33$ and $r(0,3)=3$. For the last entry, $w(0,5)=27$ and the range of roots is $r(0,4)=3$ to $r(1,5)=3$, so only the root $3$ is tested: $c(0,2)+c(3,5)=15+15=30$ and $c(0,5)=27+30=57$.

The optimum tree has the root $3$. Its left subtree is the range $0..2$ with the root $1$, and then the key $2$ on the right of $1$. Its right subtree is the range $3..5$ with the root $5$, and then the key $4$ on the left of $5$. The levels give the cost $57$: the keys $3,1,2,5,4$ cost $6\cdot1+4\cdot2+2\cdot3+5\cdot2+1\cdot3=33$ and the gaps $0,\ldots,5$ on the levels $2,3,3,3,3,2$ cost $1\cdot2+3\cdot3+0\cdot3+2\cdot3+1\cdot3+2\cdot2=24$, and $33+24=57$. To see how much the weights matter, list all $42$ trees on five keys with a short program: the least cost is $57$ and the largest is $86$. A path built by inserting $1,2,3,4,5$ in this order costs $85$, nearly the worst, and the order $2,4,1,3,5$ gives a tree of cost $68$, still $11$ above the optimum.

The cubic form tests all roots of every range, which is $\sum_{d=1}^nd(n-d+1)=\binom{n+2}3$ tests: $35$ for $n=5$. With the bounds of the theorem the run above makes $25$ tests. In general, put $a_i=r(i,i+d-1)$. The tests for the ranges of the length $d$ number $\sum_{i=0}^{n-d}(a_{i+1}-a_i+1)=a_{n-d+1}-a_0+n-d+1\le2n$, because the sum telescopes. So all $d\ge2$ together need at most $2n^2$ tests, plus $n$ tests for $d=1$. The time is $O(n^2)$ and the tables take $O(n^2)$ space.

### The exercises

Exercises 6.2.2-18 to 6.2.2-33 of the table in the third file concern the weights and the optimum tree. The best preparation is to repeat the hand run above with five weights of your own: fill the two tables, count the tests that the bounds of the theorem save, and read off the tree.

### Lean

The Lean file does not treat optimum trees. The weights, the cost, the recurrence and the dynamic program are not stated in it, so the proofs of this part rest on the text alone, and the numbers of the hand run can be confirmed by a short program that tries all trees.

### Notes and history

The entropy bounds on the cost are in the next file, and the tree for external weights only is in the file after it. The notes of Section 6.2.2 of TAOCP give the history of the root bounds.
