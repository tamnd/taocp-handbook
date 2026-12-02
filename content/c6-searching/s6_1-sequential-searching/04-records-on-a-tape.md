---
title: Records of different lengths on a tape
follows: "6.1"
nodes: ["6.1-(19)", "6.1-ex-two-programs", "6.1-(20)", "6.1-(21)", "6.1-alg-tape-order"]
sources: [Knu98]
reads_with: []
requires: [P4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Records of different lengths on a tape

### Overview

On a tape the time to pass a record depends on its length, so the number of comparisons is no longer the whole cost: a search for a record must read everything in front of it. The mean search time is then a sum of probabilities times lengths read, and the rule "likely records first" can fail, because a likely record that is very long delays every record behind it. Theorem C6.6.1.24 gives the right rule: an order is best if and only if the ratios $p_i/L_i$ of probability to length fall. The proof splits the cost into pairs of records, and a lemma that breaks ties by a small change of the probabilities completes the picture.

### The ideas

A search down a tape reads every record before the wanted one, so the time is about proportional to the total length read, including the wanted record. The cost of an order is therefore $\sum p_i X_i$, where $X_i$ is the length of the records up to and including record $i$.

A long record that is wanted only slightly more often than a short one makes all the records behind it wait. The right measure is the probability per unit of length, $p_i/L_i$, and the record with the larger ratio goes first.

The cost splits into a fixed part, $\sum p_kL_k$, plus one term for each unordered pair of records, and the term of a pair depends only on which of the two comes first. The best order makes every pair term as small as it can be, and the order by falling ratios does this for all pairs at once. That is the whole proof.

If two ratios are equal, the two orders of that pair cost the same, so many orders can be best. The theorem says that an order is best exactly when no pair is in the wrong order, and a pair with equal ratios is never in the wrong order. If all lengths are $1$, the ratio is $p_i$, the cost is the mean of the previous file, and the theorem reduces to the theorem of the best order there.

### Definitions, results and proofs

The cost must be written down before it can be minimised.

**Definition C6.6.1.22 (the mean search time on a tape).** Record $i$ has the length $L_i>0$ and the probability $p_i\ge0$, with $p_1+\cdots+p_N=1$. For an order $a=a_1a_2\ldots a_N$ of the records on the tape, the cost is
$$T(a)=p_{a_1}L_{a_1}+p_{a_2}(L_{a_1}+L_{a_2})+\cdots+p_{a_N}(L_{a_1}+\cdots+L_{a_N}).$$

Node: 6.1-(19) · Lean: not yet stated

The time to search for record $a_k$ is the time to read $a_1,\ldots,a_k$, which is proportional to $L_{a_1}+\cdots+L_{a_k}$, and $T(a)$ is the mean of this over the probabilities. For $L_i=1$ it is $\sum k\,p_{a_k}$, the mean of the previous file. Take three records $X,Y,Z$ with $(p,L)=(\frac12,5),\ (\frac3{10},2),\ (\frac15,1)$. For the order $XYZ$ the cost is $\frac12\cdot5+\frac3{10}\cdot7+\frac15\cdot8=\frac52+\frac{21}{10}+\frac85=\frac{31}5$, and for $ZYX$ it is $\frac15\cdot1+\frac3{10}\cdot3+\frac12\cdot8=\frac15+\frac9{10}+4=\frac{51}{10}$, so reversing the order saves more than a unit. For two records of length $1$ and $p=(0.7,0.3)$ the cost of the order $12$ is $0.7+0.6=1.3$.

The smallest case in which likely-first fails is worth seeing before the theorem.

**Example C6.6.1.23 (the likely record last).** A tape holds two programs. The program $A$ is wanted with probability $\frac35$ and has the length $6$. The program $B$ is wanted with probability $\frac25$ and has the length $1$. With $A$ first, the cost is $\frac35\cdot6+\frac25\cdot7=\frac{18}5+\frac{14}5=\frac{32}5=6.4$. With $B$ first it is $\frac25\cdot1+\frac35\cdot7=\frac25+\frac{21}5=\frac{23}5=4.6$. So the less likely program goes first, since $p_B/L_B=0.4$ is above $p_A/L_A=0.1$.

Node: 6.1-ex-two-programs · Lean: not yet stated

The record $A$ is one and a half times as likely as $B$ but six times as long. Putting $A$ first adds $L_A=6$ to the time of every search for $B$, a cost of $6\cdot\frac25=2.4$, while putting $B$ first adds only $L_B=1$ to every search for $A$, a cost of $\frac35=0.6$. The difference, $2.4-0.6=1.8$, is exactly $6.4-4.6$.

**Theorem C6.6.1.24 (the best order on a tape, TAOCP Theorem 6.1S).** An order $a_1\ldots a_N$ minimises $T$ if and only if
$$\frac{p_{a_1}}{L_{a_1}}\ge\frac{p_{a_2}}{L_{a_2}}\ge\cdots\ge\frac{p_{a_N}}{L_{a_N}}.$$

Node: 6.1-(20) · Lean: not yet stated

The condition says that no record stands behind a record with a smaller ratio. The proof writes $T(a)$ as a constant plus a sum over pairs, in which every pair has a smallest possible value that the order of the ratios reaches.

For $X,Y,Z$ above the ratios are $\frac1{10},\frac3{20},\frac15$, so the order by falling ratio is $ZYX$, with the cost $\frac{51}{10}$. The other five orders cost $\frac{31}5=6.2$ for $XYZ$, $\frac{61}{10}=6.1$ for $XZY$, $\frac{57}{10}=5.7$ for $YXZ$, $\frac{26}5=5.2$ for $YZX$ and $\frac{28}5=5.6$ for $ZXY$, so $ZYX$ is the least. The record $X$ has the largest probability and comes last.

*Proof.* Write $T(a)=\sum_kp_{a_k}\sum_{m\le k}L_{a_m}=\sum_kp_{a_k}L_{a_k}+\sum_{m<k}L_{a_m}\,p_{a_k}$. The first sum does not depend on $a$. In the second sum each unordered pair $\{x,y\}$ of records occurs once: it is $L_xp_y$ if $x$ is before $y$ on the tape and $L_yp_x$ if $y$ is before $x$. Let $m(x,y)=\min(L_xp_y,\,L_yp_x)$. Then $T(a)\ge\sum_kp_kL_k+\sum_{\{x,y\}}m(x,y)=:T_0$ for every order $a$. Now $L_xp_y\le L_yp_x$ if and only if $p_y/L_y\le p_x/L_x$, so the term of the pair $\{x,y\}$ equals $m(x,y)$ if and only if the record with the larger ratio comes first, or the two ratios are equal.

Suppose the ratios fall along $a$. Then in every pair the earlier record has the ratio at least that of the later one, so every pair term is $m(x,y)$ and $T(a)=T_0$. Since $T_0$ is a lower bound for all orders, $a$ is a minimum. Conversely suppose $a$ is a minimum. An order with falling ratios exists (sort the records), and it has cost $T_0$, so $T(a)=T_0$. Each pair term is at least $m(x,y)$ and the sum of the excesses is zero, so each pair term equals $m(x,y)$. For two records $a_k$ and $a_l$ with $k<l$ this says $L_{a_k}p_{a_l}\le L_{a_l}p_{a_k}$, that is $p_{a_k}/L_{a_k}\ge p_{a_l}/L_{a_l}$. This holds for all pairs, so the ratios fall along $a$. $\blacksquare$

When ratios tie, many orders are optimal. A small change of the probabilities removes the ties, and a lemma says that such a change exists.

**Lemma C6.6.1.25 (a generic perturbation of the probabilities).** Let $p$ be a probability vector and $\eta>0$. There is a vector $p'$ with $\sum p'_i=1$ and $|p'_i-p_i|<\eta$ for all $i$ such that the $N!$ costs $T(a)$ computed with $p'$ are pairwise different.

Node: 6.1-(21) · Lean: not yet stated

For such a $p'$ the best order is unique. The proof below does not need an explicit choice of the perturbation, but one is $p_i(\epsilon)=p_i+\epsilon^i-(\epsilon+\epsilon^2+\cdots+\epsilon^N)/N$ for a small $\epsilon>0$, Eq. 6.1-(21). Section 6.1 uses such a perturbation to get rid of equal ratios, so that one order is strictly best. The proof of Theorem C6.6.1.24 above handles equal ratios directly, because a pair of records with equal ratios contributes the same amount in either order, and so it does not need the lemma.

Take $N=2$, $L=(1,1)$ and $p=(\frac12,\frac12)$. Both orders cost $\frac32$, a tie. The vector $p'=(0.51,0.49)$ has the costs $0.51+0.98=1.49$ and $0.49+1.02=1.51$, which differ. For $N=3$ with $L=(1,1,1)$ and $p=(\frac13,\frac13,\frac13)$ all six costs are $2$, and the vector $p'=(0.35,0.33,0.32)$ gives the six costs $1.97,1.98,1.99,2.01,2.02,2.03$, all different.

*Proof.* The idea is that each equation $T(a)=T(b)$ cuts the plane of probability vectors in a thin set, and finitely many thin sets cannot fill a ball. Let $a\ne b$ be two orders. Put $X_i(a)=$ the sum of the lengths of the records up to and including $i$ on the tape $a$, and $d=X(a)-X(b)$. First, $d\ne0$. To see this, take the first position $k$ where $a_k\ne b_k$ and let $r=a_k$. In $b$ the record $r$ comes after position $k$, behind the record $b_k$, and the records before position $k$ are the same. So $X_r(b)\ge X_r(a)+L_{b_k}>X_r(a)$. Now $T(a)-T(b)=p'\cdot d$ for a vector $p'$ of the plane $\Pi=\{q:\sum q_i=1\}$. The function $q\mapsto q\cdot d$ is constant on $\Pi$ if and only if $d$ is a multiple $c\mathbf 1$ of the all-ones vector. If $d=c\mathbf 1$ then $c\ne0$ and $q\cdot d=c\ne0$ on $\Pi$, so the set $E_{a,b}=\{q\in\Pi:q\cdot d=0\}$ is empty. Otherwise $E_{a,b}$ is a proper affine subspace of $\Pi$, a closed set with no interior. There are finitely many pairs $a,b$, and a finite union of closed sets with no interior contains no ball of $\Pi$. So the ball of radius $\eta$ around $p$ in $\Pi$ has a point $p'$ outside all the sets $E_{a,b}$, and for this point all the costs differ. $\blacksquare$

### Algorithms and programs

The theorem is an algorithm in itself: compute the ratios and sort.

**Algorithm C6.6.1.26 (the order of a tape).** Input: the probabilities $p_i$ and the lengths $L_i>0$ of $N$ records. Output: the order of the records on the tape with the least cost.

Node: 6.1-alg-tape-order · Lean: not yet stated

```text
function tape_order(p, L):
    for i in 1..N:
        r[i] <- p[i] / L[i]
    return the records sorted by r[i], largest first
```

For the records $X,Y,Z$ with $(p,L)=(\frac12,5),(\frac3{10},2),(\frac15,1)$ the ratios are $r_X=\frac1{10}$, $r_Y=\frac3{20}$ and $r_Z=\frac15$. Sorted by falling ratio the order is $Z,Y,X$, and the table accumulates the cost.

| record | $p$ | $L$ | $r$ | prefix length | $p\cdot$prefix |
|---|---|---|---|---|---|
| $Z$ | $\frac15$ | 1 | $\frac15$ | 1 | $\frac15$ |
| $Y$ | $\frac3{10}$ | 2 | $\frac3{20}$ | 3 | $\frac9{10}$ |
| $X$ | $\frac12$ | 5 | $\frac1{10}$ | 8 | $4$ |

The cost is $\frac15+\frac9{10}+4=\frac{51}{10}$. After the sort the ratios fall along the output, so by Theorem C6.6.1.24 the output is a minimum. Every ratio is defined, since each $L_i$ is positive. The method needs $N$ divisions and a sort of $N$ numbers, so $O(N\log N)$ comparisons, and evaluating the cost $T$ of the result takes $N$ additions and products with the prefix sums.

The decomposition of the proof gives a second way to compute the same cost. For the order $ZYX$ the fixed part is $\sum p_kL_k=\frac52+\frac35+\frac15=3.3$, and the pair terms are $L_Zp_Y=0.3$, $L_Zp_X=0.5$ and $L_Yp_X=1.0$, so the total is $3.3+1.8=5.1$, as before.

### The exercises

Exercises 6.1-1 to 6.1-6 go with the first file, 6.1-7 to 6.1-10 with the second and 6.1-11 to 6.1-13 with the third. The rest grow out of Theorem C6.6.1.24, and the best start is with the two pure exchange arguments: Exercise 6.1-14, the rearrangement inequality, and Exercise 6.1-16, the order of tests by the ratio $T/(1-p)$. Exercise 6.1-15 puts subroutines on a tape with independent requests, so that a search reads up to the last wanted one, and Exercise 6.1-17 schedules jobs with deadlines so that the largest lateness is as small as possible. Exercises 6.1-18 to 6.1-20 turn to catenated searches, where the cost of the next search depends on where the last one ended: they lead to the organ-pipe order, to costs with $d(i,j)+d(j,i)$ constant, and to a circular list. Exercise 6.1-21 places numbers on the vertices of the $n$-cube, and Exercise 6.1-22, on the $1000$ nearest records, is a good occasion for a priority queue.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.1-1 | 20 | M | X3, Exercise 6.1-1 |
| 6.1-2 | 15 |  | X3, Exercise 6.1-2 |
| 6.1-3 | 16 |  | X3, Exercise 6.1-3 |
| 6.1-4 | 17 | ▶ | X3, Exercise 6.1-4 |
| 6.1-5 | 20 |  | X3, Exercise 6.1-5 |
| 6.1-6 | 20 | ▶ | X3, Exercise 6.1-6 |
| 6.1-7 | 20 | M | X3, Exercise 6.1-7 |
| 6.1-8 | 22 | HM | X3, Exercise 6.1-8 |
| 6.1-9 | 28 | ▶ HM | X3, Exercise 6.1-9 |
| 6.1-10 | 20 | M | X3, Exercise 6.1-10 |
| 6.1-11 | 30 | M | X3, Exercise 6.1-11 |
| 6.1-12 | 23 | M | X3, Exercise 6.1-12 |
| 6.1-13 | 27 | M | X3, Exercise 6.1-13 |
| 6.1-14 | 21 | M | X3, Exercise 6.1-14 |
| 6.1-15 | 22 | ▶ M | X3, Exercise 6.1-15 |
| 6.1-16 | 22 | M | X3, Exercise 6.1-16 |
| 6.1-17 | 23 | M | X3, Exercise 6.1-17 |
| 6.1-18 | 30 | M | X3, Exercise 6.1-18 |
| 6.1-19 | 20 | M | X3, Exercise 6.1-19 |
| 6.1-20 | 28 | M | X3, Exercise 6.1-20 |
| 6.1-21 | 28 | M | X3, Exercise 6.1-21 |
| 6.1-22 | 20 | ▶ | X3, Exercise 6.1-22 |

### Lean

The Lean file for Section 6.1 proves that testing in order of the ratio $T/(1-p)$ minimises the expected cost of a sequence of tests, but it has no statement of the tape order. Mathlib has the rearrangement inequality, but Theorem C6.6.1.24 weights each probability by a partial sum of lengths, so it is not a direct instance and would need the exchange argument above. The theorem of this file is therefore not stated in Lean.

### Notes and history

The exchange argument of Theorem C6.6.1.24 is the one used for the order of jobs on a single machine, and it applies to any cost that adds a term for each pair. The decomposition into pairs proves both directions of the theorem at once. The theorem is due to W. E. Smith (1956), who proved it for jobs on one machine, where each job has a weight and a processing time.
