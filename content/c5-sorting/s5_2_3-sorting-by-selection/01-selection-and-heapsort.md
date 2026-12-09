---
title: Straight selection, tournaments, heaps and leftist trees
follows: "5.2.3"
nodes: [5.2.3-def-heap, Lemma 5.2.3M, 5.2.3-(1), 5.2.3-lem-height, 5.2.3-lem-sizes, 5.2.3-thm-heapcount, Theorem 5.2.3H, 5.2.3-cor-promotions, 5.2.3-thm-build, 5.2.3-(8), 5.2.3-def-leftist, 5.2.3-lem-leftist, Algorithm 5.2.3S, Program 5.2.3S, 5.2.3-alg-tournament, Algorithm 5.2.3H, Program 5.2.3H, 5.2.3-alg-leftist]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Straight selection, tournaments, heaps and leftist trees

### Overview

Sorting by selection takes the largest key out of the file, then the largest of the rest, and so on, so everything depends on how the next largest key is found. Straight selection scans the whole file each time and forgets what the scan learned. A tournament tree keeps the results of earlier comparisons, so that one removal costs about $\lg N$ comparisons. A heap keeps the same information in the array itself, with no extra storage, and it gives heapsort. A leftist tree keeps it in linked nodes and has the further property that two queues can be merged fast. The section uses the harmonic numbers and sums of binary logarithms from Chapter 1, and a little probability.

### The ideas

One pass of selection cannot be cheaper than $n-1$ comparisons: every key except the largest has to lose at least once, and one comparison produces at most one loser. Straight selection meets this bound in each pass, so any saving over $N^2/2$ comparisons for the whole sort must come from not starting each pass afresh.

A tournament does that. Compare the keys in pairs, then the winners in pairs, and so on up a binary tree. When the largest key leaves, only the comparisons on the path from its leaf to the root change, and that path has $\lceil\lg N\rceil$ of them.

A heap is the same tree stored in an array, with the children of position $j$ at positions $2j$ and $2j+1$, and with the rule that every key is at least as large as its two children. The largest key sits at position 1. After a change at the root, the order is restored by moving the new key down along the larger child; call this the sift. The same sift, applied from the middle of the array back to position 1, builds the heap. A sift from a node costs at most twice the height of the node, and the heights add up to $N-\nu(N)$, where $\nu(N)$ is the number of ones in the binary form of $N$. That gives a build that is linear in $N$.

For random input, the build has a clean probabilistic description: each heap on the keys is equally likely afterwards. The reason is that a sift has exactly as many inputs for each output as the subtree has nodes, so the sift never favors one heap over another. This is what makes the mean cost of the build computable.

A leftist tree is a binary tree with a key at each node, each key at most the keys below it (a smallest-first queue), and a shape that keeps the right path short. Two such trees merge by walking down their right paths, so a merge costs $O(\log n)$, and both insertion and deletion of the smallest key are merges.

### Definitions, results and proofs

The heap is the central structure, so it comes first. A tree stored in an array needs no pointers, because the position number gives the parent and the children by arithmetic.

**Definition C5.5.2.3.1 (heap order in an array, TAOCP eq. 5.2.3(3)).** Let $K_1,\ldots,K_N$ be keys in an array. The parent of position $j\ge2$ is $\lfloor j/2\rfloor$, and the children of position $j$ are $2j$ and $2j+1$, when they are at most $N$. The array is a heap if $K_{\lfloor j/2\rfloor}\ge K_j$ for $2\le j\le N$. The array of $N$ positions with these parent links is the heap-shaped tree of size $N$. The subtree of position $l$ has the positions $l$, its children, their children, and so on. Its size is written $s_l$, and its height is the number of edges on the longest path from $l$ down. The empty array and a single key are heaps.

Node: 5.2.3-def-heap · Lean: `TAOCP.S5_2_3.IsHeap`

The largest key of a heap is at position 1, and the keys of the subtree of any position $l$ are all at most $K_l$. The array $90,\ 63,\ 72,\ 54,\ 27,\ 36,\ 18,\ 9,\ 45$ is a heap of size 9: position 4 holds 54 and its children, at positions 8 and 9, hold 9 and 45; position 3 holds 72, above 36 and 18. The array $63,\ 72,\ 18$ is not a heap, because $K_1=63<72=K_2$. The array $9,\ 3,\ 8,\ 5$ fails more quietly, since position 4 is a child of position 2 and $5>3$, although the root is the largest key. Equal keys are allowed, because the rule is "at least as large": $50,\ 40,\ 40,\ 10$ is a heap.

Before improving on straight selection, it is worth knowing how much room there is for improvement in a single pass.

**Lemma C5.5.2.3.2 (the largest of n keys, TAOCP Lemma 5.2.3M).** A method that finds the largest of $n\ge1$ different keys using only comparisons of two keys makes at least $n-1$ comparisons.

Node: Lemma 5.2.3M · Lean: not yet stated

The idea is that every key except the largest must lose at least once, and a comparison has only one loser. A key that has not yet lost a comparison is called undefeated.

*Proof.* At the start all $n$ keys are undefeated, and a comparison removes at most one key from the undefeated set. Suppose that a method stops with two undefeated keys $x$ and $y$, and let $z$ be the key that it gives as the largest on some input. If $z\ne x$, raise the value of $x$ above all other keys and leave the order of the other keys as it was. Every comparison in which $x$ took part was won by $x$, and it is still won. Every other comparison has the same result. So the method makes the same comparisons and gives the same answer $z$, but now $x$ is the largest, and the answer is wrong. If $z=x$, raise $y$ in the same way. So a correct method cannot stop with two undefeated keys. It stops with one, since the largest key never loses. The undefeated set went from $n$ keys to one, and each comparison removes at most one, so at least $n-1$ comparisons were made. $\square$

For the keys $52,\ 17,\ 83$, the comparison $52:17$ defeats 17 and $52:83$ defeats 52, so two comparisons leave 83 alone, which is $n-1$. For four keys, the knockout pairs $(a,b)$ and $(c,d)$ followed by the two winners use 3 comparisons, and so does the chain $a:b$, then the winner against $c$, then that winner against $d$. Both are optimal, since every comparison defeats a new key, while a method with 2 comparisons leaves at least two undefeated keys.

So one pass of straight selection is as cheap as a pass can be. The question is what the whole sort costs, and the interesting quantity is the number of updates of the running maximum, because the comparisons are fixed.

**Theorem C5.5.2.3.3 (the mean cost of straight selection, TAOCP eq. 5.2.3(1) and (2)).** Let straight selection (Algorithm C5.5.2.3.13) run on a random permutation of $N$ different keys. In the pass over the first $j$ keys, let an update be a step that replaces the running maximum by a larger key. (a) The first $j-1$ keys after the pass are in random order. (b) The pass makes on average $H_j-1$ updates, where $H_j=1+\frac12+\cdots+\frac1j$. (c) The total number of updates $B_N$ over all passes has the mean $(N+1)H_N-2N$. The number of comparisons is always $N(N-1)/2$.

Node: 5.2.3-(1) · Lean: `TAOCP.S5_2_3.ssort_cmp`

Part (a) is what lets the passes be analyzed one at a time: it is a count of preimages, showing that the pass maps each arrangement of the remaining keys from the same number of inputs. Part (b) is a sum of probabilities, and part (c) adds the means with a sum of harmonic numbers.

*Proof.* (a) Take $j$ different keys in random order, and let the largest be at position $m$. The pass exchanges positions $m$ and $j$. Let $\sigma$ be any arrangement of the $j-1$ smaller keys. The inputs that the pass turns into $\sigma$ followed by the largest key are exactly those obtained from $\sigma$ by putting the largest key at a position $m\in\{1,\ldots,j\}$ and moving the key that was there to position $j$. For $m=j$ nothing moves. These $j$ inputs are different, and every input gives one pair $(\sigma,m)$. So each $\sigma$ has exactly $j$ preimages, and the result is uniform.

(b) The key at position $k$ ($k\ge2$) causes an update exactly when it is larger than all keys before it, that is when it is the largest of the first $k$ keys. In a random order this has probability $1/k$. The mean number of updates is $\sum_{k=2}^{j}1/k=H_j-1$.

(c) By part (a) every pass starts with a random order of its keys. So the mean total is $\sum_{j=2}^{N}(H_j-1)$. The sum $\sum_{j=1}^{N}H_j$ is $(N+1)H_N-N$ (swap the order of summation: the term $1/k$ occurs $N-k+1$ times). So $\sum_{j=2}^{N}H_j=(N+1)H_N-N-1$, and subtracting $N-1$ gives $(N+1)H_N-2N$. The comparisons per pass are $j-1$, and $\sum_{j=2}^{N}(j-1)=N(N-1)/2$. $\square$

The case $N=3$ can be done by hand. Here $H_3=11/6$, so the formula gives $4\cdot\frac{11}{6}-6=\frac43$. The totals of updates for the six orders $123,\ 132,\ 213,\ 231,\ 312,\ 321$ are $3,\ 2,\ 1,\ 1,\ 0,\ 1$, with sum 8 and mean $8/6=\frac43$. For the order $132$ the pass over 3 keys has one update (the key 3) and gives $1\,2\,3$, and the pass over 2 keys has one update (2 after 1), so the total is 2. For $N=4$ the formula gives $5\cdot\frac{25}{12}-8=\frac{29}{12}\approx2.417$, so the updates are a small part of the work: they grow like $N\ln N$, while the comparisons number $N(N-1)/2=6$. Table 1 below lists the exact means for $N\le8$, found by running the algorithm on all $N!$ permutations, and each agrees with the formula.

#### The heap: sizes, heights and the number of heaps

The cost of building a heap depends on how deep the sifts can go, so the next two lemmas study the shape of the tree.

**Lemma C5.5.2.3.4 (heights in a heap-shaped tree, TAOCP Section 5.2.3).** In the heap-shaped tree of size $N$, the height of position $l$ is $\lfloor\lg(N/l)\rfloor$. The heights of all positions add up to $N-\nu(N)$.

Node: 5.2.3-lem-height · Lean: not yet stated

The sum is the key to the build cost, because it bounds the number of steps down in the whole build.

*Proof.* The descendants of $l$ at depth $j$ below $l$ are the positions $2^jl,\ldots,2^jl+2^j-1$ that are at most $N$. So $l$ has a descendant at depth $j$ exactly when $2^jl\le N$, and the height of $l$ is the largest $j$ with $2^jl\le N$, which is $\lfloor\lg(N/l)\rfloor$. The sum of heights is the number of pairs $(l,j)$ with $j\ge1$ and $2^jl\le N$ (a position of height $h$ is counted for $j=1,\ldots,h$). For a fixed $j$, the number of such $l$ is $\lfloor N/2^j\rfloor$. So the sum is $\sum_{j\ge1}\lfloor N/2^j\rfloor$, which is $N-\nu(N)$ by Legendre's formula for the power of 2 in $N!$. Directly: writing $N=\sum_i b_i2^i$, the sum is $\sum_ib_i(2^i-1)=N-\nu(N)$. $\square$

For $N=9$ the heights of the positions $1,\ldots,9$ are $3,2,1,1,0,0,0,0,0$, since position 4 has the children 8 and 9, which are leaves, and the sum is $7=9-\nu(9)$. For $N=8$ the heights are $3,2,1,1,0,0,0,0$ with the same sum $7=8-\nu(8)$; the extra position 9 adds nothing, because it becomes a leaf under an already existing parent.

The sum of heights bounds the cost of the build. The sizes of the subtrees, which the next lemma gives, decide how many heaps there are and what the build does on average.

**Lemma C5.5.2.3.5 (subtree sizes, TAOCP eq. 5.2.3(14) and (15)).** In the heap-shaped tree of size $N$, let $h\ge0$. The positions of height $h$ are those $l$ with $N/2^{h+1}<l\le N/2^h$, and there are $\lfloor N/2^h\rfloor-\lfloor N/2^{h+1}\rfloor$ of them. The largest of them, $a_h=\lfloor N/2^h\rfloor$ (the ancestor of position $N$ at height $h$), has a subtree of size $2^h+(N\bmod2^h)$. Every other position of height $h$ has a subtree of size $2^{h+1}-1$.

Node: 5.2.3-lem-sizes · Lean: not yet stated

In words: all subtrees but one per height are perfect trees, and the one exceptional subtree lies on the path from the root to the last position. The proof checks which levels of the subtree are full.

*Proof.* The count and the range of positions follow from Lemma C5.5.2.3.4, since $2^hl\le N<2^{h+1}l$. Take a position $l<a_h$ of height $h$. The positions at depth $h$ below $l$ are $2^hl,\ldots,2^hl+2^h-1$, and the largest is $2^h(l+1)-1\le2^ha_h-1<N$. The positions at smaller depth are smaller. So the levels $0,\ldots,h$ are full. The level $h+1$ is empty because $2^{h+1}l>N$. The size is $1+2+\cdots+2^h=2^{h+1}-1$. For $a_h$ the levels $0,\ldots,h-1$ are full, with $2^h-1$ positions. At depth $h$ the positions are $2^ha_h,\ldots,N$, which is $N-2^ha_h+1=(N\bmod2^h)+1$ of them. The size is $2^h+(N\bmod2^h)$. $\square$

Take $N=26$. Height 4 has only the root, $a_4=1$, of size $16+(26\bmod16)=26$. Height 3 has $\lfloor26/8\rfloor-\lfloor26/16\rfloor=3-1=2$ positions: $a_3=3$ with size $8+2=10$, and position 2 with size $15$. The sizes add up correctly, since $26=1+15+10$. For $N=9$ the sizes in position order are $9,5,3,3,1,1,1,1,1$; height 1 has $\lfloor9/2\rfloor-\lfloor9/4\rfloor=2$ positions, $a_1=4$ with size $2+1=3$ and position 3 with size $3$, and height 2 has position 2 with size $4+1=5$.

With the sizes in hand, the heaps can be counted. A heap is a labeling of the tree in which every label exceeds the labels below it, and such labelings are counted by a formula like the hook length formula.

**Theorem C5.5.2.3.6 (the number of heaps, TAOCP eq. 5.2.3(16)).** The number of heaps on $N$ different keys, which are the arrangements of the keys that satisfy Definition C5.5.2.3.1, is $N!/\prod_{l=1}^{N}s_l$.

Node: 5.2.3-thm-heapcount · Lean: not yet stated

The proof puts the largest key at the root and splits the others between the two subtrees, so that the count obeys a recurrence that the formula satisfies.

*Proof.* Let $h(T)$ be the number of heaps on the heap-shaped tree $T$ with $n$ nodes, whose left subtree $L$ and right subtree $R$ are heap-shaped trees of sizes $n_L$ and $n_R$ ($n=1+n_L+n_R$). The largest key is at the root. The other $n-1$ keys split into $n_L$ for the left and $n_R$ for the right in $\binom{n-1}{n_L}$ ways, and each side is a heap on its own keys. So $h(T)=\binom{n-1}{n_L}h(L)h(R)$. Suppose $h(L)=n_L!/\prod_Ls$ and $h(R)=n_R!/\prod_Rs$. Then $h(T)=\frac{(n-1)!}{n_L!\,n_R!}\cdot\frac{n_L!\,n_R!}{\prod_Ls\prod_Rs}=\frac{(n-1)!}{\prod_Ls\prod_Rs}=\frac{n!}{n\prod_Ls\prod_Rs}$, and $n$ is the size of the root subtree. Induction on $n$ (the empty tree has $h=1$) proves the formula. $\square$

For $N=8$ the sizes are $8,4,3,2,1,1,1,1$ with product $192$, so there are $40320/192=210$ heaps. For $N=5$ the sizes are $5,3,1,1,1$, the product is 15, and there are $120/15=8$. Table 2 below confirms the counts for $N\le9$ by listing all permutations that are heaps.

The count of heaps is more than a curiosity. It is the denominator of the next theorem, which says that the build treats all heaps alike.

**Theorem C5.5.2.3.7 (the build gives each heap equally often, TAOCP Theorem 5.2.3H).** (a) Let a subtree of $n$ positions be an input of the sift if the subtrees of the two children of its root are heaps, and let the sift of Algorithm C5.5.2.3.16 move the root key down to a position $p$. The map from an input of the key set $S$ to the pair (output, $p$) is a bijection onto the pairs of a heap on $S$ and a position of the subtree. So each heap on $S$ comes from exactly $n$ inputs, and the number of promotions of the sift is the depth of $p$. (b) Run the build on a random permutation of $N$ different keys. Each of the $N!/\prod s_l$ heaps of the keys is the result with the same probability. (c) At each position $l$, the number of promotions of the sift at $l$ is the depth of a position chosen uniformly in the subtree of $l$.

Node: Theorem 5.2.3H · Lean: not yet stated

The heart of the proof is part (a), and it is proved by writing the inverse map: given a heap and the place where the moving key came to rest, undo the sift by moving the keys on the path back down. Parts (b) and (c) then follow by induction from the bottom of the array upward.

*Proof.* (a) Let the sift on an input $I$ stop at $p$, with the path $\pi_0,\pi_1,\ldots,\pi_d=p$ from the root. Let $T$ be the output. The sift moved the key at $\pi_i$ up to $\pi_{i-1}$ for $i=1,\ldots,d$ and put the root key $x$ at $p$. So $T[p]=x$, $T[\pi_{i-1}]=I[\pi_i]$ for $1\le i\le d$, and $T=I$ elsewhere. The sift made $d$ promotions. The output is a heap: the subtrees of the root were heaps, and $x$ stopped at a position whose children hold smaller keys, below a parent $I[\pi_d]>x$.

Conversely take a heap $T$ and a position $p$ with the path $\pi_0,\ldots,\pi_d=p$. Define $I$ by $I[\pi_0]=T[p]$, $I[\pi_i]=T[\pi_{i-1}]$ for $1\le i\le d$, and $I=T$ elsewhere. The subtrees of the children of the root of $I$ are heaps. Indeed take $i\ge1$, and look at the children of $\pi_i$ in $I$. For $i<d$ one child is $\pi_{i+1}$, which holds $I[\pi_{i+1}]=T[\pi_i]<T[\pi_{i-1}]=I[\pi_i]$, and the other child holds its key of $T$, which is below $T[\pi_i]$. For $i=d$ both children of $p$ hold their keys of $T$, which are below $T[p]<T[\pi_{d-1}]=I[p]$. So every child of $\pi_i$ holds a smaller key than $\pi_i$. Also for $i\ge2$ the key $I[\pi_i]=T[\pi_{i-1}]$ is smaller than the key $I[\pi_{i-1}]=T[\pi_{i-2}]$ of its parent. Other pairs are unchanged. Now run the sift on $I$. The moving key is $T[p]$. At $\pi_i$ with $i<d$ the children hold $T[\pi_i]$ (at $\pi_{i+1}$) and the key of the other child, which is below $T[\pi_i]$. So the larger child is $\pi_{i+1}$, and $T[\pi_i]>T[p]$ because $p$ is below $\pi_i$ in the heap $T$. The sift promotes it. At $p$ both children hold keys below $T[p]$, and the sift stops. So the sift of $I$ gives $T$ and stops at $p$. The two maps undo each other, which proves (a).

(b) and (c) by induction on $l$. Take $l=\lfloor N/2\rfloor,\ldots,1$, and suppose that the subtrees of $2l$ and $2l+1$ hold uniform heaps on their own key sets, independent of each other, with the key at $l$ and the split of the keys uniform. The subtree of $l$ then holds a uniform input on its key set, because the number of inputs is $s_l\binom{s_l-1}{|L|}h(L)h(R)$ and each has the same chance. By (a) the output is a uniform heap, since each heap has $s_l$ preimages, and $p$ is uniform among the $s_l$ positions. Positions $l>\lfloor N/2\rfloor$ have no child and hold a trivial heap. At $l=1$ the whole array is a uniform heap. $\square$

Take the subtree that is a root with two leaves, and the keys $1,2,3$. All 6 arrangements are inputs, and there are 2 heaps, $3\,2\,1$ and $3\,1\,2$, each with 3 preimages. The heap $3\,1\,2$ comes from $3\,1\,2$ itself (the key stays at the root); from $1\,3\,2$, where the sift promotes 3 and stops at the left leaf; and from $2\,1\,3$, where the sift promotes 3 and stops at the right leaf. The other heap has the other three inputs, and $3+3=6$.

A larger case shows the inverse map at work. The heap $T=4\,2\,3\,1$ has four preimages, one for each position $p$. For $p=1$ the input is $T$. For $p=2$ it is $2\,4\,3\,1$, and for $p=3$ it is $3\,2\,4\,1$. For $p=4$ the path runs through the positions 1, 2, 4 and the input is $1\,4\,3\,2$; the sift of this input promotes 4, then 2, and puts 1 at position 4, giving $4\,2\,3\,1$ with 2 promotions, and the depth of position 4 is 2.

Theorem C5.5.2.3.7 turns the mean cost of the build into an average over positions.

**Corollary C5.5.2.3.8 (the mean number of promotions of the build, TAOCP Section 5.2.3).** In the build on a random permutation of $N$ keys, the mean number of promotions (moves of a key one level up) is $\sum_{l=1}^{\lfloor N/2\rfloor}\frac1{s_l}\sum_{k=1}^{s_l}\lfloor\lg k\rfloor$.

Node: 5.2.3-cor-promotions · Lean: not yet stated

*Proof.* A sift at $l$ does as many promotions as the depth of the position $p$, and by Theorem C5.5.2.3.7 this position is uniform among the $s_l$ positions of the subtree. The subtree is a heap-shaped tree of size $s_l$, so its positions in the numbering of the array have the depths $\lfloor\lg k\rfloor$ for $k=1,\ldots,s_l$. The mean depth is $\frac1{s_l}\sum_{k\le s_l}\lfloor\lg k\rfloor$. Add over the sifts, and use that the mean of a sum is the sum of the means. $\square$

For $N=5$ the sizes at $l=1,2$ are $5$ and $3$. For $s=5$ the depths are $0,1,1,2,2$ with sum 6, and for $s=3$ they are $0,1,1$ with sum 2, so the mean is $6/5+2/3=28/15$. For $N=4$ the sizes are $4$ and $2$, with depth sums $0+1+1+2=4$ and $0+1=1$, so the mean is $4/4+1/2=\frac32$. Table 2 gives the means found by running the build on all $N!$ permutations for $N\le9$, and they agree with the formula. The depth sum has a closed form, $\sum_{k\le s}\lfloor\lg k\rfloor=(s+1)m-2^{m+1}+2$ with $m=\lfloor\lg s\rfloor$, because the number of $k\le s$ with $\lfloor\lg k\rfloor\ge j$ is $s-2^j+1$ for $j=1,\ldots,m$.

The corollary gives a mean; the next theorem gives a bound that holds for every input, and it is the reason why heapsort is a good method.

**Theorem C5.5.2.3.9 (the build costs at most 2N minus 2 nu(N) comparisons, added in this handbook).** The build of Algorithm C5.5.2.3.16 on any array of $N$ keys uses at most $2N-2\nu(N)$ comparisons of keys and at most $N-\nu(N)$ promotions.

Node: 5.2.3-thm-build · Lean: `TAOCP.S5_2_3.heapify_heap`, `TAOCP.S5_2_3.heapifyAux_cmp_le`

The idea is to bound one sift by the height of its position, and then to add the bounds with Lemma C5.5.2.3.4.

*Proof.* In the sift at $l$ with $r=N$, each time the loop starts at a position $j$ with a child, it makes one comparison between the two children (if there are two) and one comparison of the moving key with the larger child. So it makes at most 2 comparisons. The loop starts at positions along a downward path from $l$, and every position where it starts has a child. A path from $l$ has at most $\mathrm{height}(l)$ edges, so at most $\mathrm{height}(l)$ of its positions have a child below them on the path, so the loop starts at most $\mathrm{height}(l)$ times. The sift costs at most $2\,\mathrm{height}(l)$ comparisons and makes at most $\mathrm{height}(l)$ promotions. A position with no child has height 0 and is not sifted. The sum over $l=1,\ldots,\lfloor N/2\rfloor$ of the heights is the sum over all positions, which is $N-\nu(N)$ by Lemma C5.5.2.3.4. $\square$

For $N=9$ the bound is $18-4=14$. The array $27,63,18,45,90,36,72,9,54$ of the hand run below uses 10 comparisons, but some other input uses all 14, so the bound is reached (Table 2). For $N=8$ the bound is $16-2=14$ while the largest count over all $8!$ inputs is 11, so here it is not reached; the reason is that position 4 has only one child, and its sift costs at most 1 comparison, not $2\cdot1$.

Once the heap is built, the selection phase repeats one sift at the root, in heaps of decreasing size.

**Theorem C5.5.2.3.10 (the selection phase, TAOCP eq. 5.2.3(8)).** The selection phase of Algorithm C5.5.2.3.16 uses at most $2\sum_{m=1}^{N-1}\lfloor\lg m\rfloor=2\bigl(Nq-2^{q+1}+2\bigr)$ comparisons, where $q=\lfloor\lg(N-1)\rfloor$ for $N\ge2$. The whole heapsort uses at most $2N-2\nu(N)+2(Nq-2^{q+1}+2)\le2N\lg N+2N$ comparisons for $N\ge2$.

Node: 5.2.3-(8) · Lean: `TAOCP.S5_2_3.selAux_cmp_le`, `TAOCP.S5_2_3.heapsort_cmp_le`

*Proof.* The selection phase makes the sifts for the heap sizes $m=N-1,\ldots,1$ at position 1. The sift in a heap of $m$ positions costs at most $2\lfloor\lg m\rfloor$ comparisons, since the height of the root is $\lfloor\lg m\rfloor$ (Lemma C5.5.2.3.4 with $l=1$, and the proof of Theorem C5.5.2.3.9). Sum over $m$. For $n=N-1$ and $q=\lfloor\lg n\rfloor$, the number of $m\le n$ with $\lfloor\lg m\rfloor\ge j$ is $n-2^j+1$ for $1\le j\le q$, so $\sum_{m\le n}\lfloor\lg m\rfloor=\sum_{j=1}^{q}(n-2^j+1)=q(n+1)-(2^{q+1}-2)=Nq-2^{q+1}+2$. Since $q\le\lg N$ and $2^{q+1}\ge2$, this is at most $N\lg N$, and the whole heapsort uses at most $2N-2\nu(N)+2N\lg N$ comparisons. $\square$

For $N=9$ one has $q=3$, so the selection phase costs at most $2(27-16+2)=26$ comparisons, and with the build the bound is $14+26=40$. The hand run below used 29, well inside it.

The last structure of the section answers a different need. A heap cannot merge two queues without copying one of them, and the leftist tree is designed so that it can.

**Definition C5.5.2.3.11 (leftist tree, TAOCP Section 5.2.3).** A binary tree has a key at each node. Define $\mathrm{DIST}$ of the empty tree as 0, and $\mathrm{DIST}$ of a node as $1+\mathrm{DIST}(\text{right child})$. The tree is a leftist tree (for a smallest-first queue) if each key is at most the keys of its children, and $\mathrm{DIST}(\text{left child})\ge\mathrm{DIST}(\text{right child})$ at every node.

Node: 5.2.3-def-leftist · Lean: not yet stated

DIST of a node is the number of nodes on the path that goes always to the right until it reaches an empty tree, and the leftist rule says that this right path is the shortest path from the node to an empty tree. The tree with the root 8, left child 15 and right child 27, where 15 has two leaf children 40 and 62, and 27 has two leaf children 51 and 33, has DIST 2 at 15 and 27 and DIST 3 at 8, so it is a leftist tree. A single node has DIST 1, and a path of nodes that all go to the left is a leftist tree with DIST 1 everywhere, since each right child is empty. A root with only a right child is not a leftist tree: DIST of the empty left child is 0 and of the right child at least 1.

The rule pays off because it keeps the right path short, and merging walks only down right paths.

**Lemma C5.5.2.3.12 (the right path of a leftist tree is short, TAOCP Section 5.2.3).** If a leftist tree has $n$ nodes and its root has $\mathrm{DIST}=d$, then $n\ge2^d-1$, so $d\le\lfloor\lg(n+1)\rfloor$.

Node: 5.2.3-lem-leftist · Lean: not yet stated

*Proof.* Induction on $d$. For $d=0$ the tree is empty and $n\ge0$. If $d\ge1$, the right child has DIST $d-1$ and the left child has DIST at least $d-1$. By induction each has at least $2^{d-1}-1$ nodes, so $n\ge1+2(2^{d-1}-1)=2^d-1$. $\square$

In the tree above, $n=7$ and $d=3$, and $2^3-1=7$, so the bound is tight. A tree with $n=5$ nodes has $d\le\lfloor\lg6\rfloor=2$; the tree with root 1, left child 2 with children 3 and 4, and right child 5 reaches $d=2$ at the root.

### Algorithms and programs

**Algorithm C5.5.2.3.13 (straight selection, TAOCP Algorithm 5.2.3S).** Input: an array $K_1,\ldots,K_N$. Output: the array sorted into increasing order.

Node: Algorithm 5.2.3S · Lean: `TAOCP.S5_2_3.ssort`, `TAOCP.S5_2_3.ssort_sorted`, `TAOCP.S5_2_3.ssort_perm`

Find the largest of the first $j$ keys, exchange it with $K_j$, and then sort the first $j-1$ keys; the largest keys collect at the right end in their final places.

```text
procedure StraightSelection(K, N):
    for j <- N down to 2:
        m <- 1
        for k <- 2 to j:
            if K[k] > K[m]: m <- k        # an update
        swap K[m], K[j]
```

Take $K=52,\ 17,\ 83,\ 40,\ 66,\ 25$. In pass $j=6$ the running maximum goes $52$, then $83$ at position 3 (one update), and the keys $40,66,25$ do not change it; exchanging positions 3 and 6 gives $52,17,25,40,66,83$. In pass $j=5$ the scan finds 66 at position 5 (one update), and the exchange does nothing. Pass $j=4$ scans $52,17,25,40$, finds 52 at position 1 with no update, and the exchange gives $40,17,25,52$. Pass $j=3$ scans $40,17,25$, finds 40, and gives $25,17,40$. Pass $j=2$ scans $25,17$ and gives $17,25$. The result is $17,25,40,52,66,83$, after $5+4+3+2+1=15$ comparisons and 2 updates.

The invariant is that at the start of the pass for $j$, the keys $K_{j+1},\ldots,K_N$ are the largest $N-j$ keys in their final places, and the first $j$ keys are the others in some order. The scan finds the position of the largest of the first $j$ keys, and the exchange puts it at $K_j$, which restores the invariant for $j-1$. Ties go to the earlier position, because of the strict test, and the loops are finite, so the algorithm stops.

The comparisons are $N(N-1)/2$ in all cases and the exchanges are $N-1$. The updates are $0$ at best, and $N(N-1)/2$ for the input in increasing order, because each scan then updates at each step. The mean number of updates is $(N+1)H_N-2N$ (Theorem C5.5.2.3.3).

**Program C5.5.2.3.14 (the operation count of straight selection, TAOCP Program 5.2.3S).** The costs are counted here as operations, not as MIX time. Let a comparison, an exchange, and an update each cost one operation, and let the loops cost the number of their steps. The program of Algorithm C5.5.2.3.13 has these counts.

Node: Program 5.2.3S · Lean: not yet stated

| Quantity | Count |
|---|---|
| comparisons of two keys | $N(N-1)/2$ |
| exchanges | $N-1$ |
| updates of $m$ | mean $(N+1)H_N-2N$, at most $N(N-1)/2$ |
| steps of the inner loop | $N(N-1)/2$ |

The mean number of updates grows like $N\ln N$, so the time of order $N^2$ comes from the scans, not from the updates. A heap or a tournament removes the scans.

**Algorithm C5.5.2.3.15 (tournament selection sort for N a power of 2, TAOCP Section 5.2.3).** Input: $N=2^k$ keys. Output: the keys in decreasing order. The tree is in an array $T_1,\ldots,T_{2N-1}$ with the leaves at $T_N,\ldots,T_{2N-1}$.

Node: 5.2.3-alg-tournament · Lean: not yet stated

Fill the leaves with the keys, and let each inner node hold the larger of its two children, so that the root is the largest key. To output it, put a key smaller than all keys at its leaf, and recompute the nodes on the path to the root, which are the only ones that can have changed.

```text
procedure TournamentSort(K, N):                 # N = 2^k
    T[N .. 2N-1] <- K[1 .. N]
    for i <- N-1 down to 1:
        T[i] <- max(T[2i], T[2i+1])             # N-1 comparisons
    for t <- 1 to N:
        output T[1]
        if t = N: stop                          # the last key needs no replay
        i <- the leaf that holds T[1]           # follow the equal key down
        T[i] <- -infinity
        while i > 1:
            i <- floor(i/2);  T[i] <- max(T[2i], T[2i+1])
```

Take the keys $41,17,63,29,8,54,36,72$ ($N=8$, $k=3$). The first row of winners is $41,63,54,72$, the next row is $63,72$, and the root is $72$, after 7 comparisons. Output 72. Its leaf becomes $-\infty$, and the replay compares $-\infty$ with 36 (winner 36), then 54 with 36 (winner 54), then 63 with 54 (winner 63): 3 comparisons, and the new root is 63. Output 63. The next replays give the roots $54,\ 41,\ 36,\ 29,\ 17,\ 8$, each after 3 comparisons. The outputs are $72,63,54,41,36,29,17,8$. The total is $7+7\cdot3=28$ comparisons, because after the 7th output the root is the only key left and the 8th output needs no replay.

```text
level 0 (root):              72
level 1:               63          72
level 2:           41     63    54     72
leaves:           41 17  63 29  8 54  36 72
```

The invariant is that each inner node holds the larger of its two children, so the root holds the largest key that has not been output; the replay restores it on the only path where a leaf changed. The build uses $N-1$ comparisons and each replay uses $k=\lg N$, with none after the last output, so the total is $(N-1)(1+\lg N)$, which is 28 for $N=8$. The array has $2N-1$ places, twice the storage of a heap. For $N$ not a power of 2, pad the leaves with $-\infty$ to the next power of 2.

The heap keeps the same information in half the space, and its sift is the replay of the tournament along a single path.

**Algorithm C5.5.2.3.16 (heapsort, TAOCP Algorithm 5.2.3H).** Input: an array $K_1,\ldots,K_N$. Output: the array sorted into increasing order.

Node: Algorithm 5.2.3H · Lean: `TAOCP.S5_2_3.heapsort`, `TAOCP.S5_2_3.heapsort_sorted`, `TAOCP.S5_2_3.heapsort_perm`

The procedure `SiftDown(l, r)` takes a key that may be too small at position $l$ and moves it down inside $K_l,\ldots,K_r$, so that the subtree of $l$ is a heap if the subtrees of $2l$ and $2l+1$ were heaps. The build calls it for $l=\lfloor N/2\rfloor,\ldots,1$, so that each call finds the subtrees below it already in heap order. The selection phase exchanges the root with the last key of the heap and sifts the new root.

```text
procedure SiftDown(K, l, r):
    x <- K[l];  j <- l
    while 2j <= r:
        c <- 2j
        if c < r and K[c] < K[c+1]: c <- c + 1     # the larger child
        if x >= K[c]: break
        K[j] <- K[c];  j <- c                      # a promotion
    K[j] <- x

procedure Heapsort(K, N):
    for l <- floor(N/2) down to 1:  SiftDown(K, l, N)      # the build
    for r <- N down to 2:                                   # the selection phase
        swap K[1], K[r]
        SiftDown(K, 1, r - 1)
```

Take $K=27,63,18,45,90,36,72,9,54$ ($N=9$). In the build, $l=4$ has the key 45 and the children 9 and 54 (positions 8 and 9); the sift compares the children, then 45 with 54, and moves 54 up, using 2 comparisons. The table gives the array after each step of the build, with the comparisons used.

| $l$ | the array after the sift | comparisons |
|---|---|---|
| 4 | 27 63 18 54 90 36 72 9 45 | 2 |
| 3 | 27 63 72 54 90 36 18 9 45 | 2 |
| 2 | 27 90 72 54 63 36 18 9 45 | 2 |
| 1 | 90 63 72 54 27 36 18 9 45 | 4 |

The build uses 10 comparisons, against the bound $18-4=14$. The selection phase exchanges the root with $K_r$ and sifts, with the sorted tail growing at the right.

| $r$ | the array after the step (the sorted tail is at the right) | comparisons |
|---|---|---|
| 9 | 72 63 45 54 27 36 18 9 \| 90 | 4 |
| 8 | 63 54 45 9 27 36 18 \| 72 90 | 4 |
| 7 | 54 27 45 9 18 36 \| 63 72 90 | 4 |
| 6 | 45 27 36 9 18 \| 54 63 72 90 | 2 |
| 5 | 36 27 18 9 \| 45 54 63 72 90 | 2 |
| 4 | 27 9 18 \| 36 45 54 63 72 90 | 2 |
| 3 | 18 9 \| 27 36 45 54 63 72 90 | 1 |
| 2 | 9 \| 18 27 36 45 54 63 72 90 | 0 |

The selection phase uses 19 comparisons, so the heapsort uses 29.

Three invariants carry the proof. For `SiftDown`, at the test of the loop let $j$ be the current position and $x$ the key held aside. Every pair of a parent and a child in the subtree of $l$ obeys heap order, except possibly the pairs with $j$ as the parent when $x$ is put at $j$, and $x$ is below $K[\mathrm{parent}(j)]$ whenever $j\ne l$, because the parent now holds a key that was larger than $x$. The loop ends when $j$ has no child in range or $x$ is at least the larger child, and then $x$ at $j$ gives heap order everywhere; it ends after at most height steps, since $j$ at least doubles. For the build: before the sift at $l$, the subtrees of all positions greater than $l$ are heaps. For the selection phase: before the step for $r$, the first $r$ keys are a heap and $K_{r+1},\ldots,K_N$ are the largest $N-r$ keys in order.

The build uses at most $2N-2\nu(N)$ comparisons and at most $N-\nu(N)$ promotions (Theorem C5.5.2.3.9), and its mean number of promotions is given by Corollary C5.5.2.3.8. The selection phase uses at most $2\sum_{m<N}\lfloor\lg m\rfloor$ comparisons (Theorem C5.5.2.3.10).

**Program C5.5.2.3.17 (the operation count of heapsort, TAOCP Program 5.2.3H).** As for straight selection, the costs are counted as operations, not as a MIX listing. In the table, $P$ is the number of promotions.

Node: Program 5.2.3H · Lean: not yet stated

| Phase | Comparisons | Promotions |
|---|---|---|
| build | at most $2N-2\nu(N)$ | at most $N-\nu(N)$, mean in Corollary C5.5.2.3.8 |
| selection | at most $2\sum_{m<N}\lfloor\lg m\rfloor$ | one per level of each sift, at most $\sum_{m<N}\lfloor\lg m\rfloor$ |

The selection phase also makes $N-1$ exchanges of the root with $K_r$, and each sift makes one final store of the moving key. Table 2 lists the largest and the mean number of comparisons of the build for $N\le9$. The time of a program for heapsort depends on the input through more than the promotions: it also depends on how many sifts stop at a position that has a child, how often the right child is the larger one, and how often a sift reaches a position with only one child.

**Algorithm C5.5.2.3.18 (merging leftist trees, and the queue operations, TAOCP Section 5.2.3).** Input: two leftist trees $a$ and $b$. Output: one leftist tree with all the keys of both.

Node: 5.2.3-alg-leftist · Lean: not yet stated

The smaller of the two roots stays the root. Merge its right subtree with the other tree, and make the result the right subtree. If the left subtree now has a smaller DIST than the right, swap them; this keeps the leftist rule, and it is the only repair needed.

```text
function Merge(a, b):
    if a is empty: return b
    if b is empty: return a
    if key(b) < key(a): swap a, b
    right(a) <- Merge(right(a), b)
    if DIST(left(a)) < DIST(right(a)): swap left(a), right(a)
    DIST(a) <- DIST(right(a)) + 1
    return a

Insert(q, x):  q <- Merge(q, new node with key x)
DeleteMin(q):  m <- key(q);  q <- Merge(left(q), right(q));  return m
```

Insert the keys $40,15,62,8,27,51,33$ in this order into an empty tree. After 40 the tree is the node 40. Inserting 15 makes 15 the root, and 40 goes to the left, since the merge first puts it on the right and the swap moves it. Inserting 62 gives the root 15 with the children 40 and 62, DIST 2. Inserting 8 makes 8 the root with the old tree as its left child, DIST 1. Inserting 27 merges it into the right path: the root 8 has the left child 15 (DIST 2) and the right child 27 (DIST 1), and DIST 2. Inserting 51 merges it into the right child 27, which puts 51 as the left child of 27. Inserting 33 merges with the right path of 27, giving 27 the children 51 and 33. The final tree is the following; the number in brackets is DIST.

```text
            8 (3)
          /       \
      15 (2)     27 (2)
      /   \      /   \
    40    62   51    33
```

The right path $8,27,33$ has 3 nodes, and $\lfloor\lg(7+1)\rfloor=3$, so the bound of Lemma C5.5.2.3.12 is met. Now `DeleteMin` returns 8 and merges the subtrees rooted at 15 and 27. Since $15<27$, the node 15 stays the root, and its right subtree (62) is merged with the tree of 27. There 27 is the smaller root, so it takes the right subtree 33 merged with 62: 33 is the smaller root, 62 becomes its right child, and the swap makes 62 the left child. The tree of 27 then has the children 51 and 33 (the 33 with 62 as the left child), with DIST 2. At 15, the left child 40 has DIST 1 and the right child, the tree of 27, has DIST 2, so they are swapped. The result has the root 15, the left child 27 (with the children 51 and 33, and 62 under 33) and the right child 40.

The result of a merge is a leftist tree by induction on the recursion: the recursive call returns a leftist tree, and the swap and the update of DIST restore the leftist rule at the root. Heap order holds because the root is the smaller of the two roots and the rest are in the merged subtrees. The recursion stops because each call goes one step down a right path.

A call goes down the right paths of both trees, one step at a time on one of the two. The number of calls is at most $\mathrm{DIST}(a)+\mathrm{DIST}(b)\le\lfloor\lg(n_a+1)\rfloor+\lfloor\lg(n_b+1)\rfloor$ by Lemma C5.5.2.3.12. So insertion and `DeleteMin` cost $O(\log n)$.

#### Table 1: straight selection for $N\le8$

Each row runs Algorithm C5.5.2.3.13 on all $N!$ permutations of $\{1,\ldots,N\}$ and counts the updates of $m$.

| $N$ | comparisons | least updates | mean updates | mean (decimal) | most updates |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0.000 | 0 |
| 2 | 1 | 0 | 1/2 | 0.500 | 1 |
| 3 | 3 | 0 | 4/3 | 1.333 | 3 |
| 4 | 6 | 0 | 29/12 | 2.417 | 6 |
| 5 | 10 | 0 | 37/10 | 3.700 | 10 |
| 6 | 15 | 0 | 103/20 | 5.150 | 15 |
| 7 | 21 | 0 | 236/35 | 6.743 | 21 |
| 8 | 28 | 0 | 2369/280 | 8.461 | 28 |

#### Table 2: heaps and the build for $N\le9$

The sizes are the numbers $s_l$ for $l=1,\ldots,N$, the heap count is $N!/\prod s_l$, and the height sum is $N-\nu(N)$. The last three columns come from running the build on all $N!$ permutations: the largest number of comparisons, the mean number of comparisons, and the mean number of promotions, which equals the sum of Corollary C5.5.2.3.8.

| $N$ | sizes $s_1\ldots s_N$ | heaps | height sum | most comparisons | bound $2N-2\nu(N)$ | mean comparisons | mean promotions |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 1 | 1 | 1 | 1 | 2 | 1 | 1/2 |
| 3 | 3 1 1 | 2 | 1 | 2 | 2 | 2 | 2/3 |
| 4 | 4 2 1 1 | 3 | 3 | 4 | 6 | 7/2 | 3/2 |
| 5 | 5 3 1 1 1 | 8 | 3 | 6 | 6 | 26/5 | 28/15 |
| 6 | 6 3 2 1 1 1 | 20 | 4 | 7 | 8 | 19/3 | 5/2 |
| 7 | 7 3 3 1 1 1 1 | 80 | 4 | 8 | 8 | 54/7 | 58/21 |
| 8 | 8 4 3 2 1 1 1 1 | 210 | 7 | 11 | 14 | 19/2 | 91/24 |
| 9 | 9 5 3 3 1 1 1 1 1 | 896 | 7 | 14 | 14 | 524/45 | 194/45 |

### The exercises

Exercises 1, 2 and 5 are the place to start: they ask about the stability of straight selection, why it takes the largest key first, and what the input in decreasing order does, and they need nothing beyond the algorithm. Exercises 3, 4, 6 and 7 are the analysis of the updates, and they test Theorem C5.5.2.3.3, from the mean in Exercise 3 to the variance in Exercise 7. Exercises 10 to 13 are small hand runs of tournaments and sifts, and Exercises 14 and 15 show what a priority queue is good for. Insertion into a heap and deletion from it (Exercises 16, 17 and 19) and the hand count of which inputs the build turns into a given heap (Exercise 22) are the best test of Theorem C5.5.2.3.7. Exercises 20, 21 and 23 to 26 refine the lemmas on heights and sizes and the cost of the build and of the first sift of the selection phase. Exercises 28, 30, 32 and 37 lead further, to ternary heaps, to the distribution of promotions and to lower bounds, and Exercises 33 to 36 are about leftist trees. The solutions of all 38 are in X3.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.3-1 | 10 |  | whether straight selection is stable | `TAOCP.S5_2_3.Ex1.solved` | X3, Exercise 5.2.3-1 |
| 5.2.3-2 | 15 |  | why the largest key is selected first, not the smallest | not yet stated | X3, Exercise 5.2.3-2 |
| 5.2.3-3 | 21 | M | the first pass leaves a random permutation, and the mean number of updates | not yet stated | X3, Exercise 5.2.3-3 |
| 5.2.3-4 | 25 | ▶ M | skipping the test of equal positions, and how often the positions are equal | not yet stated | X3, Exercise 5.2.3-4 |
| 5.2.3-5 | 20 |  | the number of updates for the input in decreasing order | not yet stated | X3, Exercise 5.2.3-5 |
| 5.2.3-6 | 29 | M | a bound on the updates by inversions and cycles, and the maximum $\lfloor N^2/4\rfloor$ | not yet stated | X3, Exercise 5.2.3-6 |
| 5.2.3-7 | 41 | M | the variance of the number of updates | not yet stated | X3, Exercise 5.2.3-7 |
| 5.2.3-8 | 24 | ▶ | scanning from the left to save comparisons on the next pass, and a MIX program | not yet stated | X3, Exercise 5.2.3-8 |
| 5.2.3-9 | 25 | M | the average number of comparisons of the method of Exercise 5.2.3-8 | not yet stated | X3, Exercise 5.2.3-9 |
| 5.2.3-10 | 12 |  | the tree of a sixteen-item tournament after fourteen items are output | not yet stated | X3, Exercise 5.2.3-10 |
| 5.2.3-11 | 10 |  | the tournament tree of a second figure after one named item is output | not yet stated | X3, Exercise 5.2.3-11 |
| 5.2.3-12 | 20 | M | how often a tournament of $2^n$ items compares the sentinel with itself | not yet stated | X3, Exercise 5.2.3-12 |
| 5.2.3-13 | 20 |  | a two-way branch in the sift when a sentinel key lies behind the heap | not yet stated | X3, Exercise 5.2.3-13 |
| 5.2.3-14 | 10 |  | queues and stacks as special priority queues | not yet stated | X3, Exercise 5.2.3-14 |
| 5.2.3-15 | 22 | ▶ M | a table of primes made with a priority queue and no division | not yet stated | X3, Exercise 5.2.3-15 |
| 5.2.3-16 | 20 |  | inserting a key into a heap | `TAOCP.S5_2_3.Ex16.solved` | X3, Exercise 5.2.3-16 |
| 5.2.3-17 | 20 |  | whether insertion and the build by sifting create the same heap | `TAOCP.S5_2_3.Ex17.solved` | X3, Exercise 5.2.3-17 |
| 5.2.3-18 | 21 | ▶ | a sift that does not compare the moving key in the main loop | not yet stated | X3, Exercise 5.2.3-18 |
| 5.2.3-19 | 21 |  | deleting a given element of a heap | not yet stated | X3, Exercise 5.2.3-19 |
| 5.2.3-20 | 20 | M | the sizes of the special subtrees of a heap | not yet stated | X3, Exercise 5.2.3-20 |
| 5.2.3-21 | 24 | M | the sizes of the nonspecial subtrees of a heap | not yet stated | X3, Exercise 5.2.3-21 |
| 5.2.3-22 | 20 | ▶ | which permutations of five keys the heap build changes to a given arrangement | `TAOCP.S5_2_3.Ex22.solved` | X3, Exercise 5.2.3-22 |
| 5.2.3-23 | 28 | M | the length of a sift is at most $\lfloor\lg(r/l)\rfloor$, and the maximum total scan | not yet stated | X3, Exercise 5.2.3-23 |
| 5.2.3-24 | 24 | M | the standard deviation of the total scan of the heap build | not yet stated | X3, Exercise 5.2.3-24 |
| 5.2.3-25 | 20 | M | the mean cost of the first sift of the selection phase when $N=2^{n+1}-1$ | not yet stated | X3, Exercise 5.2.3-25 |
| 5.2.3-26 | 30 | M | the same mean for $N=26$ and for general $N$ | not yet stated | X3, Exercise 5.2.3-26 |
| 5.2.3-27 | 25 | M | an identity of Clausen for a series | not yet stated | X3, Exercise 5.2.3-27 |
| 5.2.3-28 | 35 |  | ternary heaps compared with binary heaps | not yet stated | X3, Exercise 5.2.3-28 |
| 5.2.3-29 | 26 |  | multiplying polynomials with a priority queue | not yet stated | X3, Exercise 5.2.3-29 |
| 5.2.3-30 | 35 | ▶ HM | the number of heaps that need exactly $m$ promotions, and the mean $N\lg N+O(N\log\log N)$ | not yet stated | X3, Exercise 5.2.3-30 |
| 5.2.3-31 | 37 |  | two heaps back to back as a double-ended priority queue | not yet stated | X3, Exercise 5.2.3-31 |
| 5.2.3-32 | 28 | M | a lower bound $\frac12N\lg N+O(N)$ for the promotions of heapsort | not yet stated | X3, Exercise 5.2.3-32 |
| 5.2.3-33 | 21 |  | merging two leftist trees | not yet stated | X3, Exercise 5.2.3-33 |
| 5.2.3-34 | 41 | M | the number of leftist tree shapes and its growth | not yet stated | X3, Exercise 5.2.3-34 |
| 5.2.3-35 | 26 |  | deleting an arbitrary node of a leftist tree with up links | not yet stated | X3, Exercise 5.2.3-35 |
| 5.2.3-36 | 18 |  | a structure that finds the least recently used node | not yet stated | X3, Exercise 5.2.3-36 |
| 5.2.3-37 | 32 | HM | the mean distance of the $k$th largest key from the root of a random heap | not yet stated | X3, Exercise 5.2.3-37 |
| 5.2.3-38 | 21 | M | a recurrence for the multiset of subtree sizes | not yet stated | X3, Exercise 5.2.3-38 |

### Lean

The Lean file for this section proves that straight selection, run on a list compared through a key, returns a sorted permutation of its input and makes exactly $n(n-1)/2$ comparisons, and that it is not stable. Heapsort is modeled on an array read at the places $1$ to $n$, and the file proves that the sift and the build produce heaps and that the whole sort returns a sorted permutation. Its bounds on the comparisons of the build, the selection phase and the whole sort are weaker than the ones proved above: the whole sort is bounded by $3n(\lfloor\lg n\rfloor+1)$ comparisons, which has the right order of growth but not the constants of Theorems C5.5.2.3.9 and C5.5.2.3.10. Insertion into a heap is also proved correct, with a bound on its moves. The file says nothing about the operation counts of the programs, the mean cost of the passes, the number of heaps, the uniform build, the tournament or leftist trees, so the statements of those sections of the text rest on the proofs and on the computations behind the tables. Four exercises, 1, 16, 17 and 22, are stated and proved in the problem files, as the table shows. The harmonic numbers and the integer logarithms that the statements need exist in Mathlib.

### Notes and history

Straight selection and the tournament are old. Iverson described a tournament that keeps its winners in the array in 1962. Williams introduced the heap as the structure of heapsort, and Floyd published the build from the middle of the array in 1964. Crane found the leftist tree in 1971 and reported it in 1972.
