---
title: Merging bounds, adversaries and the binary merge
follows: "5.3.2"
nodes: [5.3.2-def-merging, 5.3.2-(10), Theorem 5.3.2M, 5.3.2-(16), Theorem 5.3.2K, Algorithm 5.3.2H, 5.3.2-(19), 5.3.2-(20), 5.3.2-(21)]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.4, C5.5.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Merging bounds, adversaries and the binary merge

### Overview

Section 5.3.2 asks for the least number of comparisons that merge a sorted file of $m$ keys with a sorted file of $n$ keys. The ordinary two-way merge of Section 5.2.4 needs $m+n-1$ comparisons, and the information bound needs only $\lceil\lg\binom{m+n}{m}\rceil$. The two meet when $m=1$ and are far apart when $m=n$, so the section has to decide which is nearer the truth. It does so with two tools: an adversary, which forces any method to make many comparisons, and a better method for files of unequal size, the binary merge of Hwang and Lin. The section relies on the comparison trees of Section 5.3.1 and on the merge of Section 5.2.4.

### The ideas

Merging is a comparison tree of a special kind. The keys $A_1<\cdots<A_m$ and $B_1<\cdots<B_n$ are known to be sorted, so only comparisons $A_i:B_j$ carry information, and the possible outcomes are the ways to interleave the two files, of which there are $\binom{m+n}{m}$.

To prove that many comparisons are needed, let an adversary choose the input while the method is running. Fix an interleaving $W$ in which the two files alternate as much as possible. A method that is correct on $W$ must have compared every pair of neighbours of $W$ that come from different files, because exchanging two such neighbours gives a different interleaving that all other comparisons cannot tell from $W$. The number of such neighbour pairs is then a lower bound. For files of unequal size one fixed $W$ is not enough, and the adversary has to promise in advance that the remaining input splits into two independent merges; the section does this with a set of patterns, and the handbook states the result and checks it by exhaustive search for small sizes.

When $n$ is much larger than $m$ the alternation is wasted on the long file, and a different method pays. Compare $A_m$ with the key $B_{n+1-2^t}$, where $2^t$ is about $n/m$. A "smaller" answer throws away $2^t$ keys of $B$ for the price of one comparison. A "greater" answer places $A_m$ among $2^t$ possible positions, and a binary search of $t$ comparisons finds the right one. The worst case is $m+\lfloor n/2^t\rfloor-1+tm$ comparisons.

### Definitions, results and proofs

Everything below depends on how a merging algorithm is modelled, since the definition fixes which comparisons exist and how many leaves a tree needs.

**Definition C5.5.3.2.1 (merging and M(m,n), TAOCP Section 5.3.2).** Let $A_1<\cdots<A_m$ and $B_1<\cdots<B_n$ be two sorted files of $m+n$ different keys. A merging algorithm compares keys $A_i:B_j$ only. Comparisons inside one file are never needed, because their result is known. The tree of the algorithm has one leaf for each interleaving of the two files, which is a word of $m$ letters A and $n$ letters B, and so it has $\binom{m+n}{m}$ leaves. $M(m,n)$ is the least height of such a tree, which is the least number of comparisons in the worst case. Set $M(0,n)=M(m,0)=0$.

Node: 5.3.2-def-merging · Lean: not yet stated

The tree ends at a leaf only when the order of all $m+n$ keys is fixed. Two interleavings that give the same answers on a whole path would reach the same leaf, so a correct tree separates them, and that is why the number of leaves is exactly the number of interleavings. For $m=n=1$ the only test is $A_1:B_1$, with the two leaves AB and BA, so $M(1,1)=1$. For $m=1$ and $n=2$ there are three interleavings, ABB, BAB and BBA; one comparison has only two outcomes, so $M(1,2)\ge2$, and the tree that tests $A_1:B_1$ and then $A_1:B_2$ when $A_1>B_1$ has height 2, so $M(1,2)=2$. Here a lower bound from counting and an upper bound from a tree agree.

The next theorem collects the simple bounds of this kind. Counting leaves gives a lower bound and the ordinary merge an upper bound, and three easy symmetries relate neighbouring sizes.

**Theorem C5.5.3.2.2 (first bounds, TAOCP eqs. 5.3.2(9), (10), (11) and the information bound).** For $m,n\ge1$ the following hold. (a) $\lceil\lg\binom{m+n}{m}\rceil\le M(m,n)\le m+n-1$. (b) $M(m,n)=M(n,m)$. (c) $M(m,n)\le M(m,n+1)$. (d) $M(k+m,n)\le M(k,n)+M(m,n)$ for $k\ge1$.

Node: 5.3.2-(10) · Lean: not yet stated

Part (a) is the pair of bounds that the section tries to close. Parts (c) and (d) are tools for the rest of the section: (c) says that adding keys never makes merging easier, and (d) says that a long file can be merged in pieces. For example, the exact table below has $M(3,4)=6\le M(3,5)=7$, and $M(3,6)=7\le M(2,6)+M(1,6)=6+3=9$, so (d) is far from tight there.

*Proof.* (a) A binary tree of height $h$ has at most $2^h$ leaves, and the merging tree has $\binom{m+n}{m}$ of them, so $2^{M(m,n)}\ge\binom{m+n}{m}$. For the upper bound, compare the two smallest keys not yet output and output the smaller one. Each comparison puts one key in its final place, and when one file is empty the other is output with no comparison. The last key is never placed by a comparison, so there are at most $m+n-1$ comparisons.

(b) A merging algorithm for $(m,n)$ becomes one for $(n,m)$ when the names $A$ and $B$ are exchanged, and the number of comparisons does not change.

(c) Given an algorithm for $m$ keys $A$ and $n+1$ keys $B$, run it on $A_1,\ldots,A_m$ and $B_1,\ldots,B_n$ with an imaginary key $B_{n+1}$ larger than every key. A comparison with $B_{n+1}$ has a known answer and costs nothing, and the other comparisons are real. So the same tree with the known branches cut merges the real files in at most $M(m,n+1)$ comparisons.

(d) Let the file $A$ have $k+m$ keys. Merge $A_1,\ldots,A_k$ with $B$ by an optimal algorithm, and then $A_{k+1},\ldots,A_{k+m}$ with $B$ by another. The place of every $A_i$ among the $B_j$ is then known, and the order inside $A$ was known at the start, so the interleaving is known after at most $M(k,n)+M(m,n)$ comparisons. $\square$

Part (a) leaves a gap, and the adversary closes it for files of nearly equal size. The idea is to choose the input after seeing how the method behaves, and the best choice is the interleaving that alternates as much as possible.

**Theorem C5.5.3.2.3 (merging files of nearly equal size, TAOCP eqs. 5.3.2(5), (6) and Theorem M).** (a) $M(m,m)=2m-1$ for $m\ge1$. (b) $M(m,m+1)=2m$ for $m\ge0$. (c) $M(m,n)\ge2m$ for all $n>m$.

Node: Theorem 5.3.2M · Lean: not yet stated

The upper bounds in (a) and (b) are the ordinary merge, so the work is in the lower bounds. These say that for $m=n$ the ordinary merge cannot be improved at all, however clever the method, which is a much stronger statement than the information bound $\lceil\lg\binom{2m}{m}\rceil$, about $2m-\frac12\lg m$.

*Proof.* The adversary fixes the interleaving $W$ and answers every comparison as $W$ does, so the proof counts the comparisons on the path of $W$. Let $n>m$ and let $W$ be the interleaving $B_1<A_1<B_2<A_2<\cdots<B_m<A_m<B_{m+1}<\cdots<B_n$. Take any merging tree and follow the path of $W$. Call two keys neighbours if they are next to each other in $W$.

The key claim is this: if $X$ is a key $A_i$ and $Y$ is a key $B_j$ and they are neighbours in $W$, then the path of $W$ contains the comparison $X:Y$. Suppose it does not, and let $W'$ be $W$ with $X$ and $Y$ exchanged. This is a valid interleaving, because exchanging a key of $A$ with a neighbouring key of $B$ keeps the order of the $A$ keys and the order of the $B$ keys. Every comparison $A_i:B_j$ on the path other than $X:Y$ has the same answer in $W$ and in $W'$, because the exchange changes the relation of $X$ and $Y$ only. So the tree sends $W$ and $W'$ to the same leaf, which is impossible, since a leaf names one interleaving. This proves the claim.

In $W$ the pairs of neighbours from different files are $(B_1,A_1),(A_1,B_2),(B_2,A_2),\ldots,(B_m,A_m),(A_m,B_{m+1})$. That is $2m$ pairs, and they give $2m$ different comparisons, so the path has length at least $2m$, which is (c). When $n=m$, the same word without $B_{m+1}$ has the $2m-1$ pairs $(B_1,A_1),\ldots,(B_m,A_m)$, so $M(m,m)\ge2m-1$. The upper bounds $M(m,m)\le2m-1$ and $M(m,m+1)\le2m$ are part (a) of the theorem on first bounds. $\square$

For $m=n=3$ the word is $B_1<A_1<B_2<A_2<B_3<A_3$, and its five neighbour pairs are $B_1{:}A_1$, $A_1{:}B_2$, $B_2{:}A_2$, $A_2{:}B_3$, $B_3{:}A_3$. Any correct method makes these five comparisons on this input, so $M(3,3)=5$, the value of the exact table below. Here the information bound $\lceil\lg20\rceil=5$ is also exact, so the adversary and the counting agree. At larger sizes they do not: for $m=n=8$ the information bound is $\lceil\lg12870\rceil=14$ but the adversary gives $2m-1=15$, and for $m=n=16$ the bound is $\lceil\lg601080390\rceil=30$ and the adversary gives 31. The difference stays small at these sizes but grows without limit, since $\lg\binom{2m}{m}=2m-\tfrac12\lg m+O(1)$.

The adversary proves more as the sizes drift apart, but one fixed word no longer suffices.

**Theorem C5.5.3.2.4 (merging files that differ by a few keys, TAOCP Theorem K).** $M(m,m+2)=2m+1$ for $m\ge2$, $M(m,m+3)=2m+2$ for $m\ge4$, and $M(m,m+4)=2m+3$ for $m\ge6$. In general $M(m,m+d)=2m+d-1$ for $m\ge2d-2$.

Node: Theorem 5.3.2K · Lean: not yet stated

So the ordinary merge stays optimal as long as the shorter file is at least about twice as long as the difference of the sizes; the limits on $m$ cannot be dropped, as the examples after the proof show. The upper bound $2m+d-1=m+n-1$ is the ordinary merge. The lower bound has a longer argument, and only its structure is given here.

*Proof outline.* After each comparison the adversary gives an answer and promises that the rest of the input splits into two separate merges, one wholly below the other. A split costs at least the sum of the two parts, because the adversary plays the two smaller games side by side and a comparison across the cut has a known answer. Write $L(m,n)$ for the bound that this adversary forces. Then $L(m,n)\le M(m,n)$, and the adversary is built so that $L(m,m)=2m-1$ and $L(m,m+1)=2m$, as in the previous theorem. The claim $L(m,m+d)\ge2m+d-1$ for $d\le4$ follows by induction. Let the first comparison be $A_i:B_j$. Reversing the order of all keys maps the problem to itself, so assume $i\le\lceil m/2\rceil$.

If $j\le i$, the adversary answers $A_i>B_j$ and splits the input into the merge of $A_1,\ldots,A_{i-1}$ with $B_1,\ldots,B_i$ and the merge of $A_i,\ldots,A_m$ with $B_{i+1},\ldots,B_{m+d}$. The answer is consistent, since $B_j$ lies in the lower part. The sizes are $(i-1,i)$ and $(m',m'+d-1)$ with $m'=m+1-i$, so the bound is $1+(2i-2)+(2m'+d-2)=2m+d-1$, by Theorem C5.5.3.2.3 and induction on $d$.

If $j>i$, the adversary answers $A_i<B_j$ and splits the input into the merge of $A_1,\ldots,A_i$ with $B_1,\ldots,B_i$ and the merge of $A_{i+1},\ldots,A_m$ with $B_{i+1},\ldots,B_{m+d}$. The sizes are $(i,i)$ and $(m-i,m-i+d)$, so the bound is $1+(2i-1)+(2(m-i)+d-1)=2m+d-1$, by Theorem C5.5.3.2.3 and induction on $m$.

The induction needs $m-i\ge2d-2$ in the second case and $m'\ge2d-4$ in the first. Both hold when $m\ge4d-4$, since $m-i\ge\lfloor m/2\rfloor$. The cases $2d-2\le m\le4d-5$ are settled by computing $L$ by machine; Stockmeyer and Yao proved the form $M(m,m+d)=2m+d-1$ for every $d$ and $m\ge2d-2$, and Exercise 5.3.2-6 asks how to reduce the machine check. $\square$

The exhaustive search of Table 1 below confirms the values: $M(m,m+2)=2m+1$ for $m=2,\ldots,6$, which is 5, 7, 9, 11, 13, and $M(m,m+3)=2m+2$ for $m=4,5,6$, which is 10, 12, 14. It also shows that the lower limits on $m$ are needed, since $M(1,3)=2<3$, $M(3,6)=7<8$ and $M(5,9)=12<13$. In each of these three cases the shorter file is too short for the adversary, and a cleverer method saves a comparison.

At the other extreme, when one file is very short, exact formulas exist, and they are far below $m+n-1$.

**Theorem C5.5.3.2.5 (one key and two keys, TAOCP eqs. 5.3.2(15) and (16)).** $M(1,n)=\lceil\lg(n+1)\rceil=1+\lfloor\lg n\rfloor$ for $n\ge1$, and $M(2,n)=\lceil\lg\tfrac{7}{12}(n+1)\rceil+\lceil\lg\tfrac{14}{17}(n+1)\rceil$ for $n\ge2$.

Node: 5.3.2-(16) · Lean: not yet stated

Merging one key is binary search, which explains the first formula; its proof is Exercise 5.3.2-7. The formula for $M(2,n)$ comes from the recurrence of Exercise 5.3.2-12, which counts the comparisons that sort two keys with chains of known bounds, and from the solution of that recurrence; the handbook does not prove it but checks it. A short program finds $M(2,n)$ for $2\le n\le30$ by searching all comparison trees: for each set of interleavings still possible it tries every comparison $A_i:B_j$ and asks whether both answers can be finished in the number of comparisons that remain. For $m=1$ and $n\le10$ it finds $1,2,2,3,3,3,3,4,4,4$, which equals $\lceil\lg(n+1)\rceil$, and for $m=2$ it finds the values of Table 4 below, which agree with the formula for every $n$ from 2 to 30.

### Algorithms and programs

For unequal sizes the ordinary merge wastes comparisons, since it examines the long file key by key. The next method steps through the long file in blocks.

**Algorithm C5.5.3.2.6 (binary merge, TAOCP Algorithm 5.3.2H, due to Hwang and Lin).** Input: two sorted files $A[1..m]$ and $B[1..n]$ of different keys. Output: all keys in sorted order.

Node: Algorithm 5.3.2H · Lean: not yet stated

The method always works on the largest keys. If $A$ is the shorter file, compare its last key $A_m$ with the key $B_{n+1-2^t}$, where $t=\lfloor\lg(n/m)\rfloor$. If $A_m$ is smaller, the $2^t$ keys $B_{n+1-2^t},\ldots,B_n$ lie above every key of $A$, and they go to the output at the cost of one comparison. Otherwise $B_{n+1-2^t}<A_m$, and the place of $A_m$ is one of $2^t$ positions, which a binary search finds in $t$ comparisons. The choice of $t$ balances the two cases, so that neither a long run of cheap block moves nor a long run of searches can be forced too often.

```text
procedure BlockMerge(A[1..m], B[1..n]):
    out <- empty list, filled from the largest key down
    while m > 0 and n > 0:
        if m > n: exchange the names A and B, and exchange m and n
        t <- 0
        while m * 2^(t+1) <= n:  t <- t + 1            # t = floor(lg(n/m))
        p <- n + 1 - 2^t
        if A[m] < B[p]:
            put B[p..n] on out;  n <- p - 1             # 1 comparison
        else:
            j <- the number of keys of B below A[m], found by binary
                 search among p <= j <= n                # t more comparisons
            put A[m] and B[j+1..n] on out;  m <- m - 1;  n <- j
    put what is left of A and of B on out
    return out
```

Take $A=6,15,22$ and $B=1,3,4,8,9,12,13,16,17,19,20,24$, so $m=3$ and $n=12$. Each row of the table is one round of the loop.

| Round | $m$ | $n$ | $t$ | Comparison | Answer | Searches | Output added | Cost |
|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 12 | 2 | $22:B_9=17$ | greater | $20$, $24$ give $j=11$ | 22, 24 | 3 |
| 2 | 2 | 11 | 2 | $15:B_8=16$ | smaller | none | 16, 17, 19, 20 | 1 |
| 3 | 2 | 7 | 1 | $15:B_6=12$ | greater | $13$ gives $j=7$ | 15 | 2 |
| 4 | 1 | 7 | 2 | $6:B_4=8$ | smaller | none | 8, 9, 12, 13 | 1 |
| 5 | 1 | 3 | 1 | $6:B_2=3$ | greater | $4$ gives $j=3$ | 6 | 2 |

Then $m=0$, and the keys $1,3,4$ left in $B$ go to the output. Read from the smallest, the output is $1,3,4,6,8,9,12,13,15,16,17,19,20,22,24$, and the cost is $3+1+2+1+2=9$ comparisons. The information bound for $m=3$, $n=12$ is $\lceil\lg\binom{15}{3}\rceil=\lceil\lg455\rceil=9$, so this input is handled at the bound, whereas the worst case for these sizes is $H(3,12)=3+3-1+2\cdot3=11$.

A second run shows what happens when the files have equal length, where $t=0$ and the method degenerates into the ordinary merge, and where the exchange of names occurs. Let $A=2,4,7$ and $B=1,5,6$. Round 1 compares $7:B_3=6$, which is greater, and since $t=0$ there is no search, so 7 goes to the output and $m=2$. Round 2 compares $4:B_3=6$, smaller, so 6 goes out and $n=2$. Round 3 compares $4:B_2=5$, smaller, so 5 goes out and $n=1$. Now $m=2>n=1$, so the names are exchanged: the new $A$ is $(1)$ with $m=1$, the new $B$ is $(2,4)$ with $n=2$, and $t=1$. Round 4 compares $1:B_1=2$, smaller, so the two keys 2 and 4 go out and $n=0$. The loop stops, and the key 1 left in $A$ goes out. The cost is 4 comparisons for 6 keys, below the worst case $H(3,3)=5$.

The invariant at the head of the loop is that `out` holds the largest keys of the input in order, that every key of `out` is larger than every key of $A[1..m]$ and $B[1..n]$, and that these two files are the remaining keys, still sorted. At the start `out` is empty. In the first branch $A_m<B_p\le B_{p+1}\le\cdots\le B_n$, so the keys $B_p,\ldots,B_n$ are above $A_m$ and hence above all keys of $A$, and also above the smaller keys of $B$, so they are the largest keys left. In the second branch $B_p<A_m$, so $j\ge p$, and the keys $B_{j+1},\ldots,B_n$ and $A_m$ are the largest: $A_m$ is above $B_1,\ldots,B_j$ and above $A_1,\ldots,A_{m-1}$, and below $B_{j+1},\ldots,B_n$. The binary search is over the $2^t$ values $p,p+1,\ldots,n$ of $j$, which takes exactly $t$ comparisons when each comparison halves the range, and none when $t=0$. Each round removes at least one key from $A$ or $B$, so the loop stops, and the final `put` moves keys that are all below the keys already in `out`.

It remains to count the comparisons. Write $H(m,n)$ for the largest number of comparisons that BlockMerge makes on files of sizes $m\le n$. The next theorem gives it in closed form, and the proof is an induction on one round of the loop: a round either discards $2^t$ keys of $B$ at cost 1, or removes $A_m$ at cost $1+t$, and in each case the new $t$ is related to the old one in a way that makes the check an inequality between values of $H$.

**Theorem C5.5.3.2.7 (cost of the binary merge, TAOCP eqs. 5.3.2(17) to (19)).** For $1\le m\le n$ and $t=\lfloor\lg(n/m)\rfloor$, BlockMerge makes at most $H(m,n)=m+\lfloor n/2^t\rfloor-1+tm$ comparisons. The worst case equals this value in all 84 cases $m\le8$, $m\le n\le14$ that the program ran over all $\binom{m+n}{m}$ interleavings. Also $H(m,2n+\epsilon)=H(m,n)+m$ for $m\le n$ and $\epsilon\in\{0,1\}$.

Node: 5.3.2-(19) · Lean: not yet stated

For $H(3,12)=3+\lfloor12/4\rfloor-1+2\cdot3=11$, as in the run above, and $H(3,24)=H(3,12)+3=14$, since $t=3$ and $3+\lfloor24/8\rfloor-1+9=14$; doubling the long file costs exactly one more comparison for each key of the short file. When the files are nearly equal the method is no better than the ordinary merge: $H(5,7)=5+\lfloor7/1\rfloor-1+0=11$, because $t=\lfloor\lg1.4\rfloor=0$, and this is $m+n-1$.

*Proof.* Put $H(0,n)=H(m,0)=0$. Write $n=m2^t+r$ with $0\le r<m2^t$ and $q=\lfloor r/2^t\rfloor$, so that $0\le q\le m-1$ and $H(m,n)=2m-1+q+tm$. First, $H(m,n)$ does not decrease when $n$ grows. Inside a range of one $t$ the term $\lfloor n/2^t\rfloor$ grows with $n$, and when $n$ passes from $m2^{t+1}-1$ to $m2^{t+1}$ the value goes from $3m-2+tm$ to $3m-1+tm$.

Case 1: $A_m<B_p$. The new sizes are $m$ and $n'=n-2^t$, with cost $1+H(m,n')$. If $q\ge1$, then $n'=m2^t+(r-2^t)$ has the same $t$ and $q'=q-1$, so $1+H(m,n')=H(m,n)$. If $q=0$ and $m=1$, then $n'<2^t$ and $H(1,n')\le(t-1)+1$, so $1+H(1,n')\le t+1=H(1,n)$. If $q=0$ and $m\ge2$, then $n'=(m-1)2^t+r\ge m2^{t-1}$, so the new $t$ is $t-1$, with $n'=m2^{t-1}+r'$ and $r'=(m-2)2^{t-1}+r$, and $q'=\lfloor r'/2^{t-1}\rfloor=m-2+\lfloor r/2^{t-1}\rfloor\le m-1$ since $r<2^t$. Then $H(m,n')=2m-1+q'+(t-1)m\le2m-1+(m-1)+(t-1)m=2m-2+tm$, while $H(m,n)=2m-1+tm$ since $q=0$, so $1+H(m,n')\le H(m,n)$. The only case in which $n'<m$ is $t=0$ and $n=m$, and then the roles are exchanged and the cost is $1+H(m-1,m)=2m-1=H(m,m)$, as $H(m-1,m)=2m-2$.

Case 2: $B_p<A_m$. The cost is $1+t$ and the new sizes are $m-1$ and $n''$ with $n+1-2^t\le n''\le n$. Because $n\ge m2^t$, $n''\ge(m-1)2^t+1>m-1$, so no exchange occurs. By monotonicity it is enough to bound the case $n''=n$. Let $t''=\lfloor\lg(n/(m-1))\rfloor=t+k$ with $k\ge0$ (if $m=1$ the cost is $1+t=H(1,n)$ when $n<2^{t+1}$, which holds). The claim $1+t+H(m-1,n)\le H(m,n)$ becomes, after substituting the formula for $H$ and cancelling, $\lfloor n/2^{t+k}\rfloor+k(m-1)\le\lfloor n/2^t\rfloor$. Put $s=\lfloor n/2^{t+k}\rfloor$, so $s\ge m-1$ by the definition of $t''$, and $\lfloor n/2^t\rfloor\ge2^ks$. Then $2^ks-s=(2^k-1)s\ge(2^k-1)(m-1)\ge k(m-1)$, since $2^k-1\ge k$. This is the claim.

For the last statement, if $n$ becomes $2n+\epsilon$ then $\lg(n/m)$ grows by 1 up to the floor, so $t$ becomes $t+1$, and $\lfloor(2n+\epsilon)/2^{t+1}\rfloor=\lfloor n/2^t\rfloor$, so $H$ grows by $m$. $\square$

To test the theorem, a program ran BlockMerge on all interleavings of every case $1\le m\le8$, $m\le n\le14$, checked that each output is sorted, and compared the largest cost with $H(m,n)$. All 84 cases agree.

The closed form is hard to read, so the next result rewrites it in terms of $\lg(n/m)$ and shows that it is nearly a smooth function.

**Corollary C5.5.3.2.8 (the asymptotic form, TAOCP eq. 5.3.2(20)).** Put $\theta=\lg(n/m)-\lfloor\lg(n/m)\rfloor$. Then $H(m,n)=m\,(1+2^\theta-\theta+\lg(n/m))-\delta$ with $1\le\delta<2$, where $\delta=1+n/2^t-\lfloor n/2^t\rfloor$. For $m=\alpha n$ this is $H(\alpha n,n)=\alpha n(1+2^\theta-\theta-\lg\alpha)+O(1)$.

Node: 5.3.2-(20) · Lean: not yet stated

*Proof.* The point is to remove the floor. Since $2^t=(n/m)2^{-\theta}$, it follows that $n/2^t=m2^\theta$ and $t=\lg(n/m)-\theta$. Substituting in the formula for $H$ without the floor gives $m+m2^\theta+(\lg(n/m)-\theta)m=m(1+2^\theta-\theta+\lg(n/m))$. The floor loses a number in $[0,1)$ and the term $-1$ remains, so $H$ is this main term minus $\delta=1+(n/2^t-\lfloor n/2^t\rfloor)$, and $\delta\in[1,2)$. $\square$

How does this compare with the information bound? The function $2^\theta-\theta$ has the value 1 at $\theta=0$, falls to its least value $0.9139\ldots$ at $\theta=\lg(1/\ln2)=0.5288\ldots$, and returns to $1$ at $\theta=1$. So the main term lies between $m(\lg(n/m)+1.9139)$ and $m(\lg(n/m)+2)$. The information bound is $\lg\binom{m+n}{m}$, which for $n\gg m$ is $m(\lg(n/m)+\lg e)+O(\log m)$ with $\lg e=1.4427\ldots$. So for $n\gg m$ the binary merge is above the bound by about $0.47m$ to $0.56m$, a fixed fraction of a comparison per key of the short file, and Table 5 shows the excess for sample sizes. The next statement says that the excess never exceeds $m$.

**Theorem C5.5.3.2.9 (the excess of the binary merge over the information bound, TAOCP eq. 5.3.2(21)).** $H(m,n)<\lceil\lg\binom{m+n}{m}\rceil+\min(m,n)$ for $m,n\ge1$.

Node: 5.3.2-(21) · Lean: not yet stated

The proof is Exercise 5.3.2-17. A program checked the inequality for $1\le m\le39$ and $m\le n<200$ and found no counterexample. The largest value of $(H-\lceil\lg\binom{m+n}{m}\rceil)/m$ in that range is $0.8$, reached at $m=5$ for $n=80$ and for $n=160,161,162,163$, so the bound with $\min(m,n)$ has some room but not much.

### Tables

The tables compare the exact values, the binary merge and the formulas for small sizes. All were computed by program.

#### Table 1: exact values of M(m,n)

Rows 1 to 5 come from a search over all comparison trees, for $n\le10$. Rows 6 and 7 are given by the theorems on files of nearly equal size: $M(6,n)$ for $n=6,\ldots,10$ and $M(7,n)$ for $n=7,\ldots,10$ are lower bounds that the ordinary merge meets with $m+n-1$ comparisons. The entries with $n<m$ follow from $M(m,n)=M(n,m)$.

| $m \backslash n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| 2 |  | 3 | 4 | 5 | 5 | 6 | 6 | 6 | 7 | 7 |
| 3 |  |  | 5 | 6 | 7 | 7 | 8 | 8 | 9 | 9 |
| 4 |  |  |  | 7 | 8 | 9 | 10 | 10 | 11 | 11 |
| 5 |  |  |  |  | 9 | 10 | 11 | 12 | 12 | 13 |
| 6 |  |  |  |  |  | 11 | 12 | 13 | 14 | 15 |
| 7 |  |  |  |  |  |  | 13 | 14 | 15 | 16 |

Row 2 agrees with the formula for $M(2,n)$. The columns $n=m+1$, $m+2$ and $m+3$ show the theorems on nearly equal files: $M(m,m+1)=2m$, $M(m,m+2)=2m+1$ and, for $m\ge4$, $M(m,m+3)=2m+2$.

#### Table 2: the worst case H(m,n) of the binary merge

$H(m,n)=m+\lfloor n/2^t\rfloor-1+tm$ with $t=\lfloor\lg(n/m)\rfloor$, and each value was also the largest cost found by running BlockMerge on all interleavings for $m\le8$, $n\le14$.

| $m \backslash n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| 2 |  | 3 | 4 | 5 | 5 | 6 | 6 | 7 | 7 | 7 |
| 3 |  |  | 5 | 6 | 7 | 8 | 8 | 9 | 9 | 10 |
| 4 |  |  |  | 7 | 8 | 9 | 10 | 11 | 11 | 12 |
| 5 |  |  |  |  | 9 | 10 | 11 | 12 | 13 | 14 |
| 6 |  |  |  |  |  | 11 | 12 | 13 | 14 | 15 |
| 7 |  |  |  |  |  |  | 13 | 14 | 15 | 16 |

#### Table 3: where the binary merge is not optimal

Comparing Tables 1 and 2 shows that the binary merge is optimal in most small cases, and it fails in the following pairs $(m,n)$ with $m\le n$, where $H(m,n)>M(m,n)$. In every other case with $m\le7$ and $m\le n\le10$ the two values are equal. In each failure $M(m,n)$ is equal to the information bound or exceeds it by one, so the loss is a single comparison.

| $m$ | $n$ | $\lceil\lg\binom{m+n}{m}\rceil$ | $M(m,n)$ | $H(m,n)$ |
|---|---|---|---|---|
| 2 | 8 | 6 | 6 | 7 |
| 3 | 6 | 7 | 7 | 8 |
| 3 | 8 | 8 | 8 | 9 |
| 3 | 10 | 9 | 9 | 10 |
| 4 | 8 | 9 | 10 | 11 |
| 4 | 10 | 10 | 11 | 12 |
| 5 | 9 | 11 | 12 | 13 |
| 5 | 10 | 12 | 13 | 14 |

#### Table 4: the formula for M(2,n)

The two ceilings are computed in exact rational arithmetic, and the column of the search is the least number of comparisons that the exhaustive search found. The last column shows that for $m=2$ the binary merge loses one comparison at $n=8,12,16,17,18,24,25,26$, always just before the formula steps up.

| $n$ | $\lceil\lg\frac{7}{12}(n+1)\rceil$ | $\lceil\lg\frac{14}{17}(n+1)\rceil$ | sum | $M(2,n)$ by search | $H(2,n)$ |
|---|---|---|---|---|---|
| 2 | 1 | 2 | 3 | 3 | 3 |
| 3 | 2 | 2 | 4 | 4 | 4 |
| 4 | 2 | 3 | 5 | 5 | 5 |
| 5 | 2 | 3 | 5 | 5 | 5 |
| 6 | 3 | 3 | 6 | 6 | 6 |
| 7 | 3 | 3 | 6 | 6 | 6 |
| 8 | 3 | 3 | 6 | 6 | 7 |
| 9 | 3 | 4 | 7 | 7 | 7 |
| 10 | 3 | 4 | 7 | 7 | 7 |
| 11 | 3 | 4 | 7 | 7 | 7 |
| 12 | 3 | 4 | 7 | 7 | 8 |
| 13 | 4 | 4 | 8 | 8 | 8 |
| 14 | 4 | 4 | 8 | 8 | 8 |
| 15 | 4 | 4 | 8 | 8 | 8 |
| 16 | 4 | 4 | 8 | 8 | 9 |
| 17 | 4 | 4 | 8 | 8 | 9 |
| 18 | 4 | 4 | 8 | 8 | 9 |
| 19 | 4 | 5 | 9 | 9 | 9 |
| 20 | 4 | 5 | 9 | 9 | 9 |
| 21 | 4 | 5 | 9 | 9 | 9 |
| 22 | 4 | 5 | 9 | 9 | 9 |
| 23 | 4 | 5 | 9 | 9 | 9 |
| 24 | 4 | 5 | 9 | 9 | 10 |
| 25 | 4 | 5 | 9 | 9 | 10 |
| 26 | 4 | 5 | 9 | 9 | 10 |
| 27 | 5 | 5 | 10 | 10 | 10 |
| 28 | 5 | 5 | 10 | 10 | 10 |
| 29 | 5 | 5 | 10 | 10 | 10 |
| 30 | 5 | 5 | 10 | 10 | 10 |

#### Table 5: the binary merge against its asymptotic form and the information bound

Here $\theta=\lg(n/m)-t$, the main term is $m(1+2^\theta-\theta+\lg(n/m))$, and the difference is $H$ minus the main term, which lies in $(-2,-1]$ as the corollary says. The information bound is computed from log-gamma values. The last column is the excess per key of the short file, and it stays between $0.03$ and $0.54$ in these samples, well below the bound of $1$.

| $m$ | $n$ | $t$ | $\theta$ | $H(m,n)$ | $m(1+2^\theta-\theta+\lg(n/m))$ | difference | $\lg\binom{m+n}{m}$ | $(H-\lg\binom{m+n}{m})/m$ |
|---|---|---|---|---|---|---|---|---|
| 100 | 100 | 0 | 0.000 | 199 | 200.00 | -1.00 | 195.85 | 0.031 |
| 100 | 150 | 0 | 0.585 | 249 | 250.00 | -1.00 | 238.46 | 0.105 |
| 100 | 230 | 1 | 0.202 | 314 | 315.00 | -1.00 | 287.65 | 0.264 |
| 100 | 400 | 2 | 0.000 | 399 | 400.00 | -1.00 | 356.48 | 0.425 |
| 100 | 1000 | 3 | 0.322 | 524 | 525.00 | -1.00 | 478.87 | 0.451 |
| 100 | 3000 | 4 | 0.907 | 686 | 687.50 | -1.50 | 632.71 | 0.533 |
| 100 | 10000 | 6 | 0.644 | 855 | 856.25 | -1.25 | 804.73 | 0.503 |
| 1000 | 100000 | 6 | 0.644 | 8561 | 8562.50 | -1.50 | 8087.44 | 0.474 |

### The exercises

Exercise 1 relates $M(m,n)$ to sorting, and Exercise 7 proves the formula for $M(1,n)$, so both are good first steps; Exercises 2 and 3 connect merging one key to binary trees and to the adversary. Exercises 5 and 19 prove monotonicity and halving properties of $M$ in the style of the proof of the first bounds, and Exercise 6 tests whether the proof outline of Theorem C5.5.3.2.4 can be shortened. The three exercises 8, 9 and 10 ask for explicit merging methods for $(2,8)$, $(3,6)$ and $(5,9)$ that beat the binary merge, and they show concretely what Table 3 records. Exercise 12 sets up the recurrence behind $M(2,n)$ and Exercise 17 proves the bound of Theorem C5.5.3.2.9. The rest are research problems or variations: average cases (18, 22), a variant of the binary merge (24) and the matrix search of Exercise 25. X3 has solutions of Exercises 1 to 12.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.3.2-1 | 15 |  | Relation between M(m,n) and S(m+n) | not yet stated | X3, Exercise 5.3.2-1 |
| 5.3.2-2 | 22 | ▶ | Merging with one element and extended binary trees with n+1 leaves | not yet stated | X3, Exercise 5.3.2-2 |
| 5.3.2-3 | 24 | M | The constrained adversary value for m=1 equals M(1,n) | not yet stated | X3, Exercise 5.3.2-3 |
| 5.3.2-4 | 42 | M | Whether the adversary value reaches the information bound | not yet stated | X3, Exercise 5.3.2-4 |
| 5.3.2-5 | 30 | M | The adversary value is nondecreasing in n | not yet stated | X3, Exercise 5.3.2-5 |
| 5.3.2-6 | 26 | M | Fewer cases in the computer check of the Hwang-Lin theorem on M(m,m+d) | not yet stated | X3, Exercise 5.3.2-6 |
| 5.3.2-7 | 21 |  | Proof of the formula for M(1,n) | not yet stated | X3, Exercise 5.3.2-7 |
| 5.3.2-8 | 24 | ▶ | An algorithm that merges two keys with eight in six comparisons | not yet stated | X3, Exercise 5.3.2-8 |
| 5.3.2-9 | 27 |  | Merging three keys with six in seven steps | not yet stated | X3, Exercise 5.3.2-9 |
| 5.3.2-10 | 33 |  | Merging five keys with nine in twelve steps | not yet stated | X3, Exercise 5.3.2-10 |
| 5.3.2-11 | 40 | M | Hwang and Lin: the exact values of M(2,n) from the sequence g_t | not yet stated | X3, Exercise 5.3.2-11 |
| 5.3.2-12 | 21 | M | The recurrence for sorting two keys with chains and bounds, R_n(i,j) | not yet stated | X3, Exercise 5.3.2-12 |
| 5.3.2-13 | 42 | M | Graham's closed form for the recurrence R_n(i,j) | not yet stated | not yet in X3 |
| 5.3.2-14 | 41 |  | Hwang: the exact values of M(3,n) from the sequence h_t | not yet stated | not yet in X3 |
| 5.3.2-15 | 12 |  | Computing floor(lg(n/m)) without division or a logarithm | not yet stated | not yet in X3 |
| 5.3.2-16 | 18 |  | For which m and n with 1 <= m <= n <= 10 the binary merge is optimal | not yet stated | not yet in X3 |
| 5.3.2-17 | 25 | M | Proof of the bound H(m,n) < ceil(lg C(m+n,m)) + min(m,n) | not yet stated | not yet in X3 |
| 5.3.2-18 | 40 | M | The average number of comparisons of the binary merge | not yet stated | not yet in X3 |
| 5.3.2-19 | 23 | ▶ | Proof that M(m,n) <= M(m,floor(n/2)) + m | not yet stated | not yet in X3 |
| 5.3.2-20 | 20 |  | M(m,n+1) <= M(m+1,n) for all m <= n implies M(m,n+1) <= 1 + M(m,n) | not yet stated | not yet in X3 |
| 5.3.2-21 | 47 | M | Prove or disprove the two conjectured inequalities for M(m+1,n) and M(m+1,n+1) | not yet stated | not yet in X3 |
| 5.3.2-22 | 43 | M | The least average number of comparisons that merge m keys with n | not yet stated | not yet in X3 |
| 5.3.2-23 | 31 | M | Equality of two sets by equality tests needs n(n+1)/2 tests | not yet stated | not yet in X3 |
| 5.3.2-24 | 22 |  | The worst case of the merge that first merges with every $2^t$-th key of the longer file | not yet stated | not yet in X3 |
| 5.3.2-25 | 25 | ▶ | Searching a matrix with sorted rows and columns and M(m,n) | not yet stated | not yet in X3 |

### Lean

None of the results of this section is stated in Lean yet, so every Node line above reads "not yet stated". The one piece of Lean that applies is the logarithm: Mathlib defines the ceiling of a binary logarithm as `Nat.clog 2`, which is the form that the information bound $\lceil\lg\binom{m+n}{m}\rceil$ would take. A Lean statement would have to model merging as a tree of comparisons between elements of two sorted lists, and then the bounds of this section would be statements about the height of such trees.

### Notes and history

F. K. Hwang and S. Lin proved the first two parts of Theorem K in 1969, and P. Stockmeyer and F. Yao proved in 1980 that the pattern $M(m,m+d)=2m+d-1$ holds for $m\ge2d-2$ by the same adversaries. The binary merge is due to Hwang and Lin. R. L. Graham found the closed form of the recurrence for $M(2,n)$, which is Exercise 5.3.2-13. E. L. Lawler's variant of the binary merge is Exercise 5.3.2-24, and E. Reingold's set-equality bound is Exercise 5.3.2-23.
