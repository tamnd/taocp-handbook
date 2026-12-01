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

Section 5.3.2 asks for the least number of comparisons that merge a sorted file of $m$ keys with a sorted file of $n$ keys. The ordinary two-way merge of Section 5.2.4 needs $m+n-1$ comparisons, and the information bound needs only $\lceil\lg\binom{m+n}{m}\rceil$. The two bounds meet when $m=1$ and are far apart when $m=n$. The section closes the gap by two tools: an adversary, which forces any method to make many comparisons, and a better method for files of unequal sizes, the binary merge of Hwang and Lin.

This part of the chapter proves the first bounds on $M(m,n)$ and the exact values $M(m,m)=2m-1$ and $M(m,m+1)=2m$ by an adversary. It states the theorem on $M(m,m+d)$ and the formula for $M(2,n)$, and it checks both against an exhaustive search of all comparison trees for small sizes. It gives the binary merge in its own pseudocode with two hand runs, proves that its worst case is $m+\lfloor n/2^t\rfloor-1+tm$, derives the asymptotic form of this cost from the exact formula, and compares it with the information bound. All tables are computed by python3.

### The ideas

**Merging is a comparison tree of a special kind.** The keys $A_1<\cdots<A_m$ and $B_1<\cdots<B_n$ are known to be sorted, so only the comparisons $A_i:B_j$ carry information. The number of possible outcomes is the number of ways to interleave the two files, which is $\binom{m+n}{m}$.

**An adversary names one hard input.** Fix an interleaving $W$ in which the two files alternate as much as possible. A method that is correct on $W$ must have compared every pair of neighbours of $W$ that come from different files, because swapping two such neighbours gives a different interleaving that all other comparisons cannot tell from $W$. The count of such neighbour pairs is a lower bound.

**Constrained adversaries.** For files of unequal size, one fixed $W$ is not enough. The section lets the adversary promise the answers of some comparisons in advance, in nine patterns, and counts the comparisons that remain forced. The handbook states the result and checks it by exhaustive search for small sizes.

**Binary merge.** When $n$ is much larger than $m$, compare $A_m$ with the key $B_{n+1-2^t}$, where $2^t$ is about $n/m$. A "less" answer throws away $2^t$ keys of $B$ at the price of one comparison. A "greater" answer lets a binary search of $t$ comparisons place $A_m$. The cost is $m+\lfloor n/2^t\rfloor-1+tm$ in the worst case.

### Definitions, results and proofs

**Definition C5.5.3.2.1 (merging and M(m,n), TAOCP Section 5.3.2).** Let $A_1<\cdots<A_m$ and $B_1<\cdots<B_n$ be two sorted files of $m+n$ different keys. A merging algorithm compares keys $A_i:B_j$ only. Comparisons inside one file are never needed, because their result is known. The tree of the algorithm has one leaf for each interleaving of the two files, which is a word of $m$ letters A and $n$ letters B, and so it has $\binom{m+n}{m}$ leaves. $M(m,n)$ is the least height of such a tree, which is the least number of comparisons in the worst case. Set $M(0,n)=M(m,0)=0$.

Node: 5.3.2-def-merging · Lean: not yet stated

*Explanation.* The tree ends at a leaf only when the order of all $m+n$ keys is fixed. Two interleavings that give the same answers on the whole path would reach the same leaf, so a correct tree separates them. This is why the number of leaves is exactly the number of interleavings.

*Example 1.* For $m=n=1$ the only test is $A_1:B_1$, which gives the two leaves AB and BA. So $M(1,1)=1$.

*Example 2.* For $m=1$ and $n=2$ there are three interleavings: ABB, BAB and BBA. One comparison has two outcomes, so $M(1,2)\ge2$. The tree that tests $A_1:B_1$ first, and then $A_1:B_2$ when $A_1>B_1$, has height 2. So $M(1,2)=2$.

**Theorem C5.5.3.2.2 (first bounds, TAOCP eqs. 5.3.2(9), (10), (11) and the information bound).** For $m,n\ge1$ the following hold. (a) $\lceil\lg\binom{m+n}{m}\rceil\le M(m,n)\le m+n-1$. (b) $M(m,n)=M(n,m)$. (c) $M(m,n)\le M(m,n+1)$. (d) $M(k+m,n)\le M(k,n)+M(m,n)$ for $k\ge1$.

Node: 5.3.2-(10) · Lean: not yet stated

*Plan.* (a) counts leaves and runs the two-way merge. (b) renames the files. (c) adds a key larger than all others. (d) cuts the file $A$ in two parts.

*Proof.* (a) A binary tree of height $h$ has at most $2^h$ leaves, and the tree has $\binom{m+n}{m}$ leaves, so $2^{M(m,n)}\ge\binom{m+n}{m}$. For the upper bound, compare the two smallest keys not yet output and output the smaller one. Each comparison puts one key in its final place, and when one file is empty the other file is output with no comparison. The last key is never placed by a comparison, so there are at most $m+n-1$ comparisons.

(b) A merging algorithm for $(m,n)$ becomes one for $(n,m)$ when the names $A$ and $B$ are exchanged, and the number of comparisons does not change.

(c) Given an algorithm for $m$ keys $A$ and $n+1$ keys $B$, run it on the files $A_1,\ldots,A_m$ and $B_1,\ldots,B_n$ with an imaginary key $B_{n+1}$ that is larger than every key. A comparison with $B_{n+1}$ has a known answer and costs nothing. The other comparisons are real. So the same tree, with the known branches cut, merges the real files in at most $M(m,n+1)$ comparisons.

(d) Let the file $A$ have $k+m$ keys. Merge $A_1,\ldots,A_k$ with the file $B$ by an optimal algorithm, and then $A_{k+1},\ldots,A_{k+m}$ with $B$ by another. After these, the place of every $A_i$ among the $B_j$ is known, and the order inside $A$ was known at the start. So the interleaving is known, after at most $M(k,n)+M(m,n)$ comparisons. $\square$

*Check.* From the exact table below, $M(3,4)=6\le M(3,5)=7$, and $M(3,6)=7\le M(2,6)+M(1,6)=6+3=9$.

**Theorem C5.5.3.2.3 (merging files of nearly equal size, TAOCP eqs. 5.3.2(5), (6) and Theorem M).** (a) $M(m,m)=2m-1$ for $m\ge1$. (b) $M(m,m+1)=2m$ for $m\ge0$. (c) $M(m,n)\ge2m$ for all $n>m$.

Node: Theorem 5.3.2M · Lean: not yet stated

*Plan.* The adversary fixes the interleaving $W=B_1A_1B_2A_2\ldots$ and answers every comparison as $W$ does. Part (c) is a count of the neighbour pairs of $W$ that come from different files. The upper bounds of (a) and (b) come from the two-way merge.

*Proof.* Let $n>m$, and let $W$ be the interleaving of the keys in the order $B_1<A_1<B_2<A_2<\cdots<B_m<A_m<B_{m+1}<\cdots<B_n$. Take any merging tree and follow the path of $W$, so every comparison is answered as $W$ answers it. Call two keys neighbours if they are next to each other in $W$.

Claim: if $X$ is a key $A_i$ and $Y$ is a key $B_j$, and they are neighbours in $W$, then the path of $W$ contains the comparison $X:Y$. Suppose it does not. Let $W'$ be the interleaving that is $W$ with the keys $X$ and $Y$ exchanged. $W'$ is a valid interleaving, because exchanging a key of $A$ with a key of $B$ that are neighbours keeps the order of the $A$ keys and the order of the $B$ keys. Every comparison $A_i:B_j$ on the path other than $X:Y$ has the same answer in $W$ and in $W'$, because the exchange changes the relation of $X$ and $Y$ only. So the tree gives the same path, and the same leaf, to the two different interleavings $W$ and $W'$. This is a contradiction, since a leaf names one interleaving. This proves the claim.

In $W$ the pairs of neighbours from different files are $(B_1,A_1),(A_1,B_2),(B_2,A_2),\ldots,(B_m,A_m),(A_m,B_{m+1})$. That is $2m$ pairs, and they are $2m$ different comparisons, so the path has length at least $2m$. This is (c). When $n=m$, the same word without $B_{m+1}$ has the $2m-1$ pairs $(B_1,A_1),\ldots,(B_m,A_m)$, so $M(m,m)\ge2m-1$. The upper bounds $M(m,m)\le2m-1$ and $M(m,m+1)\le2m$ are part (a) of the theorem on first bounds. $\square$

*Example 1.* For $m=n=3$ the word is $B_1<A_1<B_2<A_2<B_3<A_3$. The five neighbour pairs are $B_1{:}A_1$, $A_1{:}B_2$, $B_2{:}A_2$, $A_2{:}B_3$, $B_3{:}A_3$. Any correct method must make these five comparisons on the path of this input, so $M(3,3)=5$, which is the value of the exact table below. The information bound is $\lceil\lg20\rceil=5$ here, so both bounds agree at $m=3$.

*Example 2.* For $m=n=8$ the information bound is $\lceil\lg12870\rceil=14$ and the adversary gives $2m-1=15$. For $m=n=16$ the bound is $\lceil\lg601080390\rceil=30$ and the adversary gives 31. The gap in the bound is small at these sizes, but it grows without limit, since $\lg\binom{2m}{m}=2m-\tfrac12\lg m+O(1)$.

**Theorem C5.5.3.2.4 (merging files that differ by a few keys, TAOCP Theorem K).** $M(m,m+2)=2m+1$ for $m\ge2$, $M(m,m+3)=2m+2$ for $m\ge4$, and $M(m,m+4)=2m+3$ for $m\ge6$. In general $M(m,m+d)=2m+d-1$ for $m\ge2d-2$.

Node: Theorem 5.3.2K · Lean: not yet stated

*Proof outline.* The upper bound $2m+d-1=m+n-1$ is the two-way merge. The lower bound comes from the adversary of the section. After each comparison it gives an answer and promises that the rest of the input splits into two separate merges, one wholly below the other; some strategies add constraints at the cut. Write $L(m,n)$ for the bound it forces. A split costs at least the sum of the two parts, because the adversary plays the two smaller games side by side and a comparison across the cut has a known answer. So $L(m,n)\le M(m,n)$, and the section builds the adversary so that it reaches the values of Theorem C5.5.3.2.3: $L(m,m)=2m-1$ and $L(m,m+1)=2m$. The claim $L(m,m+d)\ge2m+d-1$ for $d\le4$ follows by induction. Let the first comparison be $A_i:B_j$. Reversing the order of all keys maps the problem to itself, so assume $i\le\lceil m/2\rceil$.

Case $j\le i$. The adversary answers $A_i>B_j$ and splits the input into the merge of $A_1,\ldots,A_{i-1}$ with $B_1,\ldots,B_i$ and the merge of $A_i,\ldots,A_m$ with $B_{i+1},\ldots,B_{m+d}$. The answer is consistent, since $B_j$ lies in the lower part. The sizes are $(i-1,i)$ and $(m',m'+d-1)$ with $m'=m+1-i$, so the bound is $1+(2i-2)+(2m'+d-2)=2m+d-1$, by Theorem C5.5.3.2.3 and induction on $d$.

Case $j>i$. The adversary answers $A_i<B_j$ and splits the input into the merge of $A_1,\ldots,A_i$ with $B_1,\ldots,B_i$ and the merge of $A_{i+1},\ldots,A_m$ with $B_{i+1},\ldots,B_{m+d}$. The sizes are $(i,i)$ and $(m-i,m-i+d)$, so the bound is $1+(2i-1)+(2(m-i)+d-1)=2m+d-1$, by Theorem C5.5.3.2.3 and induction on $m$.

The induction needs $m-i\ge2d-2$ in the second case and $m'\ge2d-4$ in the first. Both hold when $m\ge4d-4$, since $m-i\ge\lfloor m/2\rfloor$. The cases $2d-2\le m\le4d-5$ are settled by computing $L$ by machine. Stockmeyer and Yao proved the form $M(m,m+d)=2m+d-1$ for every $d$ and $m\ge2d-2$. Exercise 5.3.2-6 asks how to reduce the machine check.

*What the handbook checks.* The exhaustive search of Table 1 below gives $M(m,m+2)=2m+1$ for $m=2,\ldots,6$, the values 5, 7, 9, 11, 13. It gives $M(m,m+3)=2m+2$ for $m=4,5,6$, the values 10, 12, 14. It also shows that the lower limits on $m$ are needed: $M(1,3)=2<3$, $M(3,6)=7<8$, $M(5,9)=12<13$.

**Theorem C5.5.3.2.5 (one key and two keys, TAOCP eqs. 5.3.2(15) and (16)).** $M(1,n)=\lceil\lg(n+1)\rceil=1+\lfloor\lg n\rfloor$ for $n\ge1$, and $M(2,n)=\lceil\lg\tfrac{7}{12}(n+1)\rceil+\lceil\lg\tfrac{14}{17}(n+1)\rceil$ for $n\ge2$.

Node: 5.3.2-(16) · Lean: not yet stated

*Where the proof is.* The formula for $M(1,n)$ is Exercise 5.3.2-7. The formula for $M(2,n)$ comes from the recurrence of Exercise 5.3.2-12, which counts the comparisons that sort two keys with chains of known bounds, and from the solution of that recurrence. The handbook does not prove it.

*What the handbook checks.* A python3 program finds $M(2,n)$ for $2\le n\le30$ by a search over all comparison trees: for each set of interleavings that are still possible it tries every comparison $A_i:B_j$, and it asks whether both answers can be finished in the number of comparisons that remain. For $m=1$ and $n\le10$ it finds the values $1,2,2,3,3,3,3,4,4,4$, which equal $\lceil\lg(n+1)\rceil$. For $m=2$ it finds the values of Table 4 below, and the formula agrees with the search for every $n$ from 2 to 30.

### Algorithms and programs

**Algorithm C5.5.3.2.6 (binary merge, TAOCP Algorithm 5.3.2H, due to Hwang and Lin).** Input: two sorted files $A[1..m]$ and $B[1..n]$ of different keys. Output: all keys in sorted order.

Node: Algorithm 5.3.2H · Lean: not yet stated

*The idea.* Always work on the largest keys. If the file $A$ is the shorter one, compare its last key $A_m$ with the key $B_{n+1-2^t}$, where $t=\lfloor\lg(n/m)\rfloor$. If $A_m$ is smaller, the $2^t$ keys $B_{n+1-2^t},\ldots,B_n$ are all above every key of $A$, and they go to the output at the cost of one comparison. Otherwise $B_{n+1-2^t}<A_m$, and the place of $A_m$ lies among $2^t$ possible places, which a binary search finds in $t$ comparisons.

*The steps.*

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

*A worked run.* The input is $A=6,15,22$ and $B=1,3,4,8,9,12,13,16,17,19,20,24$, so $m=3$ and $n=12$.

| Round | $m$ | $n$ | $t$ | Comparison | Answer | Searches | Output added | Cost |
|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 12 | 2 | $22:B_9=17$ | greater | $20$, $24$ give $j=11$ | 22, 24 | 3 |
| 2 | 2 | 11 | 2 | $15:B_8=16$ | smaller | none | 16, 17, 19, 20 | 1 |
| 3 | 2 | 7 | 1 | $15:B_6=12$ | greater | $13$ gives $j=7$ | 15 | 2 |
| 4 | 1 | 7 | 2 | $6:B_4=8$ | smaller | none | 8, 9, 12, 13 | 1 |
| 5 | 1 | 3 | 1 | $6:B_2=3$ | greater | $4$ gives $j=3$ | 6 | 2 |

Then $m=0$, and the left keys $1,3,4$ of $B$ go to the output. The output read from the smallest is $1,3,4,6,8,9,12,13,15,16,17,19,20,22,24$, with $3+1+2+1+2=9$ comparisons. The information bound for $m=3$, $n=12$ is $\lceil\lg\binom{15}{3}\rceil=\lceil\lg455\rceil=9$, so this input is handled at the bound. The worst case for these sizes is $H(3,12)=3+3-1+2\cdot3=11$.

A second run has $A=2,4,7$ and $B=1,5,6$, so $m=n=3$ and $t=0$ in every round. Round 1 compares $7:B_3=6$, which is greater, and with $t=0$ there is no search, so 7 goes to the output and $m=2$. Round 2 compares $4:B_3=6$, smaller, so 6 goes out and $n=2$. Round 3 compares $4:B_2=5$, smaller, so 5 goes out and $n=1$. Now $m=2>n=1$, so the names are exchanged: the new $A$ is $(1)$ with $m=1$, and the new $B$ is $(2,4)$ with $n=2$, and $t=1$. Round 4 compares $1:B_1=2$, smaller, so the two keys 2 and 4 go out and $n=0$. The loop stops, and the left key 1 goes out. The cost is 4 comparisons for 6 keys, and the worst case $H(3,3)=5$.

*Correctness.* Invariant at the head of the loop: `out` holds the largest keys of the input in order, and every key of `out` is larger than every key of $A[1..m]$ and $B[1..n]$, and these two files are the other keys, sorted. At the start `out` is empty. In the first branch $A_m<B_p\le B_{p+1}\le\cdots\le B_n$, so the keys $B_p,\ldots,B_n$ are above $A_m$ and so above all keys of $A$, and also above the smaller keys of $B$, so they are the largest keys left. In the second branch $B_p<A_m$, so $j\ge p$, and the keys $B_{j+1},\ldots,B_n$ and $A_m$ are the largest: $A_m$ is above $B_1..B_j$ and above $A_1..A_{m-1}$, and below $B_{j+1}..B_n$. The binary search is over the $2^t$ values $p,p+1,\ldots,n$ of $j$, which needs exactly $t$ comparisons when it splits the range into halves, and no comparison when $t=0$. Each round removes at least one key from $A$ or $B$, so the loop stops. The final `put` moves keys that are all below the keys already in `out`.

*Cost.* Write $H(m,n)$ for the largest number of comparisons of BlockMerge on files of sizes $m\le n$. The following theorem gives it in closed form.

**Theorem C5.5.3.2.7 (cost of the binary merge, TAOCP eqs. 5.3.2(17) to (19)).** For $1\le m\le n$ and $t=\lfloor\lg(n/m)\rfloor$, BlockMerge makes at most $H(m,n)=m+\lfloor n/2^t\rfloor-1+tm$ comparisons. The worst case equals this value in all 84 cases $m\le8$, $m\le n\le14$ that the program ran over all $\binom{m+n}{m}$ interleavings. Also $H(m,2n+\epsilon)=H(m,n)+m$ for $m\le n$ and $\epsilon\in\{0,1\}$.

Node: 5.3.2-(19) · Lean: not yet stated

*Plan.* Induction on $m+n$ over the first round of the loop. A round either discards $2^t$ keys of $B$ at cost 1, or removes $A_m$ at cost $1+t$. In the first case the new $t$ is the old $t$ or one less. In the second case the new $t$ is the old $t$ or more. The check in both cases is an inequality between values of $H$.

*Proof.* Put $H(0,n)=H(m,0)=0$. Write $n=m2^t+r$ with $0\le r<m2^t$ and $q=\lfloor r/2^t\rfloor$, so $0\le q\le m-1$ and $H(m,n)=2m-1+q+tm$. First, $H(m,n)$ does not decrease when $n$ grows. Inside a range of one $t$ the term $\lfloor n/2^t\rfloor$ grows with $n$. When $n$ passes from $m2^{t+1}-1$ to $m2^{t+1}$, the value goes from $(m-1)+(2m-1)+tm$ to $(m-1)+m+(t+1)m$, that is from $3m-2+tm$ to $3m-1+tm$.

Case 1: $A_m<B_p$. The new sizes are $m$ and $n'=n-2^t$, with cost $1+H(m,n')$. If $q\ge1$, then $n'=m2^t+(r-2^t)$ has the same $t$ and $q'=q-1$, so $1+H(m,n')=H(m,n)$. If $q=0$ and $m=1$, then $n'<2^t$ and $H(1,n')\le(t-1)+1$, so $1+H(1,n')\le t+1=H(1,n)$. If $q=0$ and $m\ge2$, then $n'=(m-1)2^t+r\ge m2^{t-1}$, so the new $t$ is $t-1$, with $n'=m2^{t-1}+r'$ and $r'=(m-2)2^{t-1}+r$, $q'=\lfloor r'/2^{t-1}\rfloor=m-2+\lfloor r/2^{t-1}\rfloor\le m-1$ since $r<2^t$. Then $H(m,n')=2m-1+q'+(t-1)m\le2m-1+(m-1)+(t-1)m=2m-2+tm$, and $H(m,n)=2m-1+tm$ since $q=0$. So $1+H(m,n')\le H(m,n)$. The only case in which $n'<m$ is $t=0$ and $n=m$, and then the roles are exchanged and the cost is $1+H(m-1,m)=2m-1=H(m,m)$, as $H(m-1,m)=2m-2$.

Case 2: $B_p<A_m$. The cost is $1+t$ and the new sizes are $m-1$ and $n''$ with $n+1-2^t\le n''\le n$. Because $n\ge m2^t$, $n''\ge(m-1)2^t+1>m-1$, so no exchange occurs. By monotonicity it is enough to bound the case $n''=n$. Let $t''=\lfloor\lg(n/(m-1))\rfloor=t+k$ with $k\ge0$ (if $m=1$ the cost is $1+t=H(1,n)$ when $n<2^{t+1}$, which holds). The claim $1+t+H(m-1,n)\le H(m,n)$ is, after substituting (19) and cancelling, equal to $\lfloor n/2^{t+k}\rfloor+k(m-1)\le\lfloor n/2^t\rfloor$. Put $s=\lfloor n/2^{t+k}\rfloor$, so $s\ge m-1$ by the definition of $t''$, and $\lfloor n/2^t\rfloor\ge2^ks$. Then $2^ks-s=(2^k-1)s\ge(2^k-1)(m-1)\ge k(m-1)$, since $2^k-1\ge k$. This is the claim.

The last statement: if $n$ becomes $2n+\epsilon$, then $\lg$ of the ratio grows by 1 up to the floor, so $t$ becomes $t+1$, and $\lfloor(2n+\epsilon)/2^{t+1}\rfloor=\lfloor n/2^t\rfloor$, so $H$ grows by $m$. $\square$

*Check.* The program ran BlockMerge on all interleavings of every case $1\le m\le8$, $m\le n\le14$, checked that the output is sorted, and compared the largest cost with $H(m,n)$. All 84 cases agree.

*Example 1.* $H(3,12)=3+\lfloor12/4\rfloor-1+2\cdot3=11$, as above. Also $H(3,24)=H(3,12)+3=14$: here $t=3$ and $3+\lfloor24/8\rfloor-1+9=14$.

*Example 2.* $H(5,7)=5+\lfloor7/1\rfloor-1+0=11$, since $t=\lfloor\lg1.4\rfloor=0$. This is the same as the two-way merge value $m+n-1=11$.

**Corollary C5.5.3.2.8 (the asymptotic form, TAOCP eq. 5.3.2(20)).** Put $\theta=\lg(n/m)-\lfloor\lg(n/m)\rfloor$. Then $H(m,n)=m\,(1+2^\theta-\theta+\lg(n/m))-\delta$ with $1\le\delta<2$, where $\delta=1+n/2^t-\lfloor n/2^t\rfloor$. For $m=\alpha n$ this is $H(\alpha n,n)=\alpha n(1+2^\theta-\theta-\lg\alpha)+O(1)$.

Node: 5.3.2-(20) · Lean: not yet stated

*Proof.* The exact step: $2^t=(n/m)2^{-\theta}$, so $n/2^t=m2^\theta$ and $t=\lg(n/m)-\theta$. Substituting in (19) without the floor gives $m+m2^\theta+(\lg(n/m)-\theta)m=m(1+2^\theta-\theta+\lg(n/m))$. The floor loses a number in $[0,1)$, and the term $-1$ remains, so $H$ is this main term minus $\delta=1+(n/2^t-\lfloor n/2^t\rfloor)$, and $\delta\in[1,2)$. $\square$

*Asymptotic step.* The function $2^\theta-\theta$ has the value 1 at $\theta=0$, falls to the least value $0.9139\ldots$ at $\theta=\lg(1/\ln2)=0.5288\ldots$, and returns to $1$ at $\theta=1$. So the main term lies between $m(\lg(n/m)+1.9139)$ and $m(\lg(n/m)+2)$. The information bound is $\lg\binom{m+n}{m}$, which for $n\gg m$ is $m(\lg(n/m)+\lg e)+O(\log m)$ with $\lg e=1.4427\ldots$. So the binary merge is above the bound by about $0.47m$ to $0.56m$ for $n\gg m$, and Table 5 shows the excess for sample sizes.

**Theorem C5.5.3.2.9 (the excess of the binary merge over the information bound, TAOCP eq. 5.3.2(21)).** $H(m,n)<\lceil\lg\binom{m+n}{m}\rceil+\min(m,n)$ for $m,n\ge1$.

Node: 5.3.2-(21) · Lean: not yet stated

*Where the proof is.* The proof is Exercise 5.3.2-17. The handbook checks the inequality for $1\le m\le39$ and $m\le n<200$ and finds no counterexample. The largest value of $(H-\lceil\lg\binom{m+n}{m}\rceil)/m$ in that range is $0.8$, reached at $m=5$ for $n=80$ and for $n=160,161,162,163$.

### Tables

#### Table 1: exact values of M(m,n)

Rows 1 to 6 come from a search over all comparison trees, for $n\le10$. Row 7 is not from the search: the two theorems on files of nearly equal size give $M(7,7)=13$, $M(7,8)=14$, $M(7,9)=15$ and $M(7,10)=16$, and these are lower bounds that the two-way merge meets with $m+n-1$ comparisons. The entries with $n<m$ follow from $M(m,n)=M(n,m)$.

| $m \backslash n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| 2 |  | 3 | 4 | 5 | 5 | 6 | 6 | 6 | 7 | 7 |
| 3 |  |  | 5 | 6 | 7 | 7 | 8 | 8 | 9 | 9 |
| 4 |  |  |  | 7 | 8 | 9 | 10 | 10 | 11 | 11 |
| 5 |  |  |  |  | 9 | 10 | 11 | 12 | 12 | 13 |
| 6 |  |  |  |  |  | 11 | 12 | 13 | 14 | 15 |
| 7 |  |  |  |  |  |  | 13 | 14 | 15 | 16 |

Row 2 agrees with the formula for $M(2,n)$. The columns $n=m+1$, $m+2$ and $m+3$ show the two theorems above on files of nearly equal size: $M(m,m+1)=2m$, $M(m,m+2)=2m+1$ and, for $m\ge4$, $M(m,m+3)=2m+2$.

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

The pairs $(m,n)$ with $m\le n$ in Table 1 with $H(m,n)>M(m,n)$. In every other case with $m\le7$ and $m\le n\le10$ the two values are equal.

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

The two ceilings are computed in exact rational arithmetic. The column of the search is the least number of comparisons found by the exhaustive search.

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

$\theta=\lg(n/m)-t$. The main term is $m(1+2^\theta-\theta+\lg(n/m))$ and the difference is $H-$ main term, which lies in $(-2,-1]$ as the corollary says. The information bound is computed from log-gamma values.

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

The table lists the 25 exercises of Section 5.3.2. The ratings and markers come from the map, and the topic is given in one phrase. X3 has solutions of exercises 1 to 12.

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

A search of the `TAOCP` folder of the Lean project (server3) for merging and minimum comparison finds no file for Section 5.3.2. Mathlib defines `Nat.clog`, the ceiling of the logarithm, in `Mathlib/Data/Nat/Log.lean`, so $\lceil\lg n\rceil$ is `Nat.clog 2 n`. The bounds and the algorithm of this chapter are not in Lean yet.

### Notes and history

F. K. Hwang and S. Lin proved the first two parts of Theorem K in 1969, and P. Stockmeyer and F. Yao proved in 1980 that the pattern $M(m,m+d)=2m+d-1$ holds for $m\ge2d-2$ by the same adversaries. The binary merge is due to Hwang and Lin. R. L. Graham found the closed form of the recurrence for $M(2,n)$, which is Exercise 5.3.2-13. E. L. Lawler's variant of the binary merge is Exercise 5.3.2-24, and E. Reingold's set-equality bound is Exercise 5.3.2-23.
