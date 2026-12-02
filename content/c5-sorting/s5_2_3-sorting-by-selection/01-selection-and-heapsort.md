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

Sorting by selection takes the largest key out of the file, then the largest of the rest, and so on. The methods of this section differ in how they find the next largest key. Straight selection scans the whole file each time. A tournament tree keeps the results of earlier comparisons, so one removal costs about $\lg N$ comparisons. A heap keeps the same information in the array itself, with no extra storage, and it gives heapsort. A leftist tree keeps it in linked nodes and also merges two queues fast.

This part of the chapter proves the lower bound of $n-1$ comparisons for the largest key, finds the exact mean cost of straight selection, and counts the heaps. It then proves two results on the heap build: the build costs at most $2N-2\nu(N)$ comparisons, and for a random input the build gives each heap with the same probability. The second result gives the exact mean number of promotions of the build. Every algorithm has a hand run. Table 1 comes from running straight selection on all permutations of up to eight keys, and Table 2 from running the heap build on all permutations of up to nine keys.

### The ideas

**The largest key.** Any method that finds the largest of $n$ keys by comparisons must make $n-1$ of them, because each other key must lose a comparison. Straight selection meets this bound in each pass, but it forgets what the pass learned.

**Remembering.** A tournament compares keys in pairs, then the winners in pairs, and so on up a binary tree. When the largest key leaves, only the comparisons on one path from its leaf to the root change. That path has $\lceil\lg N\rceil$ comparisons.

**The heap.** Store the tree in an array: the children of position $j$ are $2j$ and $2j+1$. Require every key to be at least as large as its two children. The largest key is then at position 1. To restore the order after a change at the root, move the new key down along the larger child, the sift. The same sift, applied from the middle of the array back to position 1, builds the heap. The cost of a sift from a node is at most twice the height of the node, and the heights add up to $N-\nu(N)$ (the number of ones in the binary form of $N$ is $\nu(N)$).

**Why the build is uniform.** If the keys are in random order, each heap on the keys is equally likely after the build. The reason is that a sift has exactly as many inputs for each output as the subtree has nodes.

**Leftist trees.** A leftist tree is a binary tree with a key at each node, each key at most the keys below it (a smallest-first queue), and a shape that keeps the right path short. Two trees merge by walking down the two right paths, so a merge costs $O(\log n)$. Insertion and deletion of the smallest key are merges.

### Definitions, results and proofs

**Definition C5.5.2.3.1 (heap order in an array, TAOCP eq. 5.2.3(3)).** Let $K_1,\ldots,K_N$ be keys in an array. The parent of position $j\ge2$ is $\lfloor j/2\rfloor$, and the children of position $j$ are $2j$ and $2j+1$, when they are at most $N$. The array is a heap if $K_{\lfloor j/2\rfloor}\ge K_j$ for $2\le j\le N$. The array of $N$ positions with these parent links is the heap-shaped tree of size $N$. The subtree of position $l$ has the positions $l$, its children, their children, and so on. Its size is written $s_l$, and its height is the number of edges on the longest path from $l$ down. The empty array and a single key are heaps.

Node: 5.2.3-def-heap · Lean: `TAOCP.S5_2_3.IsHeap`

*Explanation.* The tree is not stored with pointers. The position number gives the parent and the children by arithmetic. The largest key of a heap is at position 1. The keys of the subtree of any position $l$ are all at most $K_l$.

*Example 1.* The array $90,\ 63,\ 72,\ 54,\ 27,\ 36,\ 18,\ 9,\ 45$ is a heap of size 9. Position 4 holds 54, and its children are the positions 8 and 9 with the keys 9 and 45, both smaller. Position 3 holds 72, above 36 and 18.

*Example 2.* The array $63,\ 72,\ 18$ is not a heap, because $K_1=63<72=K_2$. The array $50,\ 40,\ 40,\ 10$ is a heap if equal keys are allowed, since the rule is "at least as large". The array $9,\ 3,\ 8,\ 5$ is not a heap: position 4 is a child of position 2, and $5>3$.

**Lemma C5.5.2.3.2 (the largest of n keys, TAOCP Lemma 5.2.3M).** A method that finds the largest of $n\ge1$ different keys using only comparisons of two keys makes at least $n-1$ comparisons.

Node: Lemma 5.2.3M · Lean: not yet stated

*Explanation.* The proof shows that every key except the largest must lose at least once. Straight selection is optimal for one pass in this sense.

*Proof.* Call a key undefeated at some moment if it has not lost any comparison so far. At the start all $n$ keys are undefeated. A comparison makes at most one key lose, so it removes at most one key from the undefeated set. Suppose that a method stops with two undefeated keys $x$ and $y$, and let $z$ be the key that it gives as the largest on some input. If $z\ne x$, raise the value of $x$ above all other keys and leave the order of the other keys as it was. Every comparison in which $x$ took part was won by $x$, and it is still won. Every other comparison has the same result. So the method makes the same comparisons and gives the same answer $z$, but now $x$ is the largest, and the answer is wrong. If $z=x$, raise $y$ in the same way. So a correct method cannot stop with two undefeated keys. It stops with one, since the largest key never loses. The undefeated set went from $n$ keys to 1 key, and each comparison removes at most one, so at least $n-1$ comparisons were made. $\square$

*Example 1.* For the keys $52,\ 17,\ 83$ the comparison $52:17$ defeats 17. The comparison $52:83$ defeats 52. Two comparisons leave 83 alone, which is $n-1=2$.

*Example 2.* For four keys, the knockout pairs $(a,b)$ and $(c,d)$, then the two winners, use 3 comparisons. The chain $a:b$, then the winner against $c$, then that winner against $d$, also uses 3. Both are optimal for the largest key. A method with 2 comparisons leaves at least two undefeated keys.

*Check.* Both methods of Example 2 cost $4-1=3$. The proof also shows that the tournament, in which every comparison defeats a new key, wastes none.

**Theorem C5.5.2.3.3 (the mean cost of straight selection, TAOCP eq. 5.2.3(1) and (2)).** Let straight selection (Algorithm C5.5.2.3.13) run on a random permutation of $N$ different keys. In the pass over the first $j$ keys, let an update be a step that replaces the running maximum by a larger key. (a) The first $j-1$ keys after the pass are in random order. (b) The pass makes on average $H_j-1$ updates, where $H_j=1+\frac12+\cdots+\frac1j$. (c) The total number of updates $B_N$ over all passes has the mean $(N+1)H_N-2N$. The number of comparisons is always $N(N-1)/2$.

Node: 5.2.3-(1) · Lean: `TAOCP.S5_2_3.ssort_cmp` (partial)

*Plan.* Part (a) is a count of preimages. Part (b) is a sum of probabilities. Part (c) adds the means with the sum of harmonic numbers.

*Proof.* (a) Take $j$ different keys in random order, and let the largest be at position $m$. The pass exchanges positions $m$ and $j$. Let $\sigma$ be any arrangement of the $j-1$ smaller keys. The inputs that the pass turns into $\sigma$ followed by the largest key are exactly those obtained from $\sigma$ by putting the largest key at a position $m\in\{1,\ldots,j\}$ and moving the key that was there to position $j$. For $m=j$ nothing moves. These $j$ inputs are different, and every input gives one pair $(\sigma,m)$. So each $\sigma$ has exactly $j$ preimages, and the result is uniform.

(b) The key at position $k$ ($k\ge2$) causes an update exactly when it is larger than all keys before it, that is when it is the largest of the first $k$ keys. In a random order this has probability $1/k$. The mean number of updates is $\sum_{k=2}^{j}1/k=H_j-1$.

(c) By part (a) every pass starts with a random order of its keys. So the mean total is $\sum_{j=2}^{N}(H_j-1)$. The sum $\sum_{j=1}^{N}H_j$ is $(N+1)H_N-N$ (swap the order of summation: the term $1/k$ occurs $N-k+1$ times). So $\sum_{j=2}^{N}H_j=(N+1)H_N-N-1$, and subtracting $N-1$ gives $(N+1)H_N-2N$. The comparisons per pass are $j-1$, and $\sum_{j=2}^{N}(j-1)=N(N-1)/2$. $\square$

*Example 1.* For $N=3$: $H_3=11/6$ and $(N+1)H_N-2N=4\cdot\frac{11}{6}-6=\frac43$. The totals of updates for the six orders $123,\ 132,\ 213,\ 231,\ 312,\ 321$ are $3,\ 2,\ 1,\ 1,\ 0,\ 1$. For the order $132$ the pass over 3 keys has one update (the key 3) and gives $1\,2\,3$, and the pass over 2 keys has one update (2 after 1), so the total is 2. The sum of the six totals is 8, and $8/6=\frac43$.

*Example 2.* For $N=4$ the formula gives $5\cdot\frac{25}{12}-8=\frac{29}{12}\approx2.417$. The mean number of comparisons is 6.

*Check.* Table 1 lists, for $N\le8$, the exact mean found by running the algorithm on all $N!$ permutations. It equals the formula in every row.

#### The heap: sizes, heights and the number of heaps

**Lemma C5.5.2.3.4 (heights in a heap-shaped tree, TAOCP Section 5.2.3).** In the heap-shaped tree of size $N$, the height of position $l$ is $\lfloor\lg(N/l)\rfloor$. The heights of all positions add up to $N-\nu(N)$.

Node: 5.2.3-lem-height · Lean: not yet stated

*Explanation.* The sum is the key to the build cost. It is also the number of times that a sift can move a key down in the whole build.

*Proof.* The descendants of $l$ at depth $j$ below $l$ are the positions $2^jl,\ldots,2^jl+2^j-1$ that are at most $N$. So $l$ has a descendant at depth $j$ exactly when $2^jl\le N$, and the height of $l$ is the largest $j$ with $2^jl\le N$, which is $\lfloor\lg(N/l)\rfloor$. The sum of heights is the number of pairs $(l,j)$ with $j\ge1$ and $2^jl\le N$ (a position of height $h$ is counted for $j=1,\ldots,h$). For a fixed $j$, the number of such $l$ is $\lfloor N/2^j\rfloor$. So the sum is $\sum_{j\ge1}\lfloor N/2^j\rfloor$, which is $N-\nu(N)$ by Legendre's formula for the power of 2 in $N!$. Directly: writing $N=\sum_i b_i2^i$, the sum is $\sum_ib_i(2^i-1)=N-\nu(N)$. $\square$

*Example 1.* For $N=9$ the heights of the positions $1,\ldots,9$ are $3,2,1,1,0,0,0,0,0$ (position 4 has the children 8 and 9, which are leaves). The sum is 7, and $9-\nu(9)=9-2=7$.

*Example 2.* For $N=8$: the heights are $3,2,1,1,0,0,0,0$, the sum is 7, and $8-\nu(8)=7$.

**Lemma C5.5.2.3.5 (subtree sizes, TAOCP eq. 5.2.3(14) and (15)).** In the heap-shaped tree of size $N$, let $h\ge0$. The positions of height $h$ are those $l$ with $N/2^{h+1}<l\le N/2^h$, and there are $\lfloor N/2^h\rfloor-\lfloor N/2^{h+1}\rfloor$ of them. The largest of them, $a_h=\lfloor N/2^h\rfloor$ (the ancestor of position $N$ at height $h$), has a subtree of size $2^h+(N\bmod2^h)$. Every other position of height $h$ has a subtree of size $2^{h+1}-1$.

Node: 5.2.3-lem-sizes · Lean: not yet stated

*Explanation.* All subtrees but one per height are perfect trees. The sizes enter the count of heaps and the mean cost of the build.

*Proof.* The count and the range of positions follow from Lemma C5.5.2.3.4, since $2^hl\le N<2^{h+1}l$. Take a position $l<a_h$ of height $h$. The positions at depth $h$ below $l$ are $2^hl,\ldots,2^hl+2^h-1$, and the largest is $2^h(l+1)-1\le2^ha_h-1<N$. The positions at smaller depth are smaller. So the levels $0,\ldots,h$ are full. The level $h+1$ is empty because $2^{h+1}l>N$. The size is $1+2+\cdots+2^h=2^{h+1}-1$. For $a_h$ the levels $0,\ldots,h-1$ are full, with $2^h-1$ positions. At depth $h$ the positions are $2^ha_h,\ldots,N$, which is $N-2^ha_h+1=(N\bmod2^h)+1$ of them. The size is $2^h+(N\bmod2^h)$. $\square$

*Example 1.* For $N=26$: the height 4 has only the root, $a_4=1$, of size $16+(26\bmod16)=26$. The height 3 has $\lfloor26/8\rfloor-\lfloor26/16\rfloor=3-1=2$ positions: $a_3=3$ with size $8+2=10$, and position 2 with size $15$. Check: $26=1+15+10$.

*Example 2.* For $N=9$ the sizes in position order are $9,5,3,3,1,1,1,1,1$. Height 1 has $\lfloor9/2\rfloor-\lfloor9/4\rfloor=2$ positions: $a_1=4$ with size $2+1=3$, and position 3 with size $3$. Height 2 has position 2 with size $4+1=5$.

**Theorem C5.5.2.3.6 (the number of heaps, TAOCP eq. 5.2.3(16)).** The number of heaps on $N$ different keys, which are the arrangements of the keys that satisfy Definition C5.5.2.3.1, is $N!/\prod_{l=1}^{N}s_l$.

Node: 5.2.3-thm-heapcount · Lean: not yet stated

*Explanation.* A heap is a way of labeling a tree so that each label exceeds the labels below it. The count is the hook length formula for trees.

*Proof.* Let $h(T)$ be the number of heaps on the heap-shaped tree $T$ with $n$ nodes, whose left subtree $L$ and right subtree $R$ are heap-shaped trees of sizes $n_L$ and $n_R$ ($n=1+n_L+n_R$). The largest key is at the root. The other $n-1$ keys split into $n_L$ for the left and $n_R$ for the right in $\binom{n-1}{n_L}$ ways, and each side is a heap on its own keys. So $h(T)=\binom{n-1}{n_L}h(L)h(R)$. Suppose $h(L)=n_L!/\prod_Ls$ and $h(R)=n_R!/\prod_Rs$. Then $h(T)=\frac{(n-1)!}{n_L!\,n_R!}\cdot\frac{n_L!\,n_R!}{\prod_Ls\prod_Rs}=\frac{(n-1)!}{\prod_Ls\prod_Rs}=\frac{n!}{n\prod_Ls\prod_Rs}$, and $n$ is the size of the root subtree. Induction on $n$ (the empty tree has $h=1$) proves the formula. $\square$

*Example 1.* $N=8$: the sizes are $8,4,3,2,1,1,1,1$ and the product is $192$. So the number of heaps is $40320/192=210$.

*Example 2.* $N=5$: the sizes are $5,3,1,1,1$, the product is 15, and $120/15=8$. Table 2 confirms both by listing all permutations that are heaps.

**Theorem C5.5.2.3.7 (the build gives each heap equally often, TAOCP Theorem 5.2.3H).** (a) Let a subtree of $n$ positions be an input of the sift if the subtrees of the two children of its root are heaps, and let the sift of Algorithm C5.5.2.3.16 move the root key down to a position $p$. The map from an input of the key set $S$ to the pair (output, $p$) is a bijection onto the pairs of a heap on $S$ and a position of the subtree. So each heap on $S$ comes from exactly $n$ inputs, and the number of promotions of the sift is the depth of $p$. (b) Run the build on a random permutation of $N$ different keys. Each of the $N!/\prod s_l$ heaps of the keys is the result with the same probability. (c) At each position $l$, the number of promotions of the sift at $l$ is the depth of a position chosen uniformly in the subtree of $l$.

Node: Theorem 5.2.3H · Lean: not yet stated

*Plan.* Prove (a) by writing the inverse map. Then induct on $l$ from $\lfloor N/2\rfloor$ down to 1.

*Proof.* (a) Let the sift on an input $I$ stop at $p$, with the path $\pi_0,\pi_1,\ldots,\pi_d=p$ from the root. Let $T$ be the output. The sift moved the key at $\pi_i$ up to $\pi_{i-1}$ for $i=1,\ldots,d$ and put the root key $x$ at $p$. So $T[p]=x$, $T[\pi_{i-1}]=I[\pi_i]$ for $1\le i\le d$, and $T=I$ elsewhere. The sift made $d$ promotions. The output is a heap: the subtrees of the root were heaps, and $x$ stopped at a position whose children hold smaller keys, below a parent $I[\pi_d]>x$.

Conversely take a heap $T$ and a position $p$ with the path $\pi_0,\ldots,\pi_d=p$. Define $I$ by $I[\pi_0]=T[p]$, $I[\pi_i]=T[\pi_{i-1}]$ for $1\le i\le d$, and $I=T$ elsewhere. The subtrees of the children of the root of $I$ are heaps. Indeed take $i\ge1$, and look at the children of $\pi_i$ in $I$. For $i<d$ one child is $\pi_{i+1}$, which holds $I[\pi_{i+1}]=T[\pi_i]<T[\pi_{i-1}]=I[\pi_i]$, and the other child holds its key of $T$, which is below $T[\pi_i]$. For $i=d$ both children of $p$ hold their keys of $T$, which are below $T[p]<T[\pi_{d-1}]=I[p]$. So every child of $\pi_i$ holds a smaller key than $\pi_i$. Also for $i\ge2$ the key $I[\pi_i]=T[\pi_{i-1}]$ is smaller than the key $I[\pi_{i-1}]=T[\pi_{i-2}]$ of its parent. Other pairs are unchanged. Now run the sift on $I$. The moving key is $T[p]$. At $\pi_i$ with $i<d$ the children hold $T[\pi_i]$ (at $\pi_{i+1}$) and the key of the other child, which is below $T[\pi_i]$. So the larger child is $\pi_{i+1}$, and $T[\pi_i]>T[p]$ because $p$ is below $\pi_i$ in the heap $T$. The sift promotes it. At $p$ both children hold keys below $T[p]$, and the sift stops. So the sift of $I$ gives $T$ and stops at $p$. The two maps undo each other, which proves (a).

(b) and (c) by induction on $l$. Take $l=\lfloor N/2\rfloor,\ldots,1$, and suppose that the subtrees of $2l$ and $2l+1$ hold uniform heaps on their own key sets, independent of each other, with the key at $l$ and the split of the keys uniform. The subtree of $l$ then holds a uniform input on its key set, because the number of inputs is $s_l\binom{s_l-1}{|L|}h(L)h(R)$ and each has the same chance. By (a) the output is a uniform heap, since each heap has $s_l$ preimages, and $p$ is uniform among the $s_l$ positions. Positions $l>\lfloor N/2\rfloor$ have no child and hold a trivial heap. At $l=1$ the whole array is a uniform heap. $\square$

*Example 1.* The subtree is a root with two leaves, and the keys are $1,2,3$. All 6 arrangements are inputs, and there are 2 heaps, $3\,2\,1$ and $3\,1\,2$. The heap $3\,1\,2$ has 3 preimages. With $p$ the root: $3\,1\,2$ itself. With $p$ the left leaf, the root gets $T[2]=1$ and the leaf gets $T[1]=3$: the input $1\,3\,2$, and the sift promotes 3 and stops at the left leaf, giving $3\,1\,2$. With $p$ the right leaf: the input $2\,1\,3$, and the sift promotes 3 and gives $3\,1\,2$. The other heap $3\,2\,1$ has the other 3 inputs. Together $3+3=6$.

*Example 2.* The heap $T=4\,2\,3\,1$ on four keys has four preimages. For $p=2$ the input is $2\,4\,3\,1$. For $p=3$ it is $3\,2\,4\,1$. For $p=4$ (path through the positions 1, 2, 4) it is $1\,4\,3\,2$. For $p=1$ it is $T$. The sift of $1\,4\,3\,2$ promotes 4, then 2, and puts 1 at position 4, giving $4\,2\,3\,1$ with 2 promotions, and the depth of position 4 is 2.

**Corollary C5.5.2.3.8 (the mean number of promotions of the build, TAOCP Section 5.2.3).** In the build on a random permutation of $N$ keys, the mean number of promotions (moves of a key one level up) is $\sum_{l=1}^{\lfloor N/2\rfloor}\frac1{s_l}\sum_{k=1}^{s_l}\lfloor\lg k\rfloor$.

Node: 5.2.3-cor-promotions · Lean: not yet stated

*Proof.* A sift at $l$ does as many promotions as the depth of the position $p$, and by Theorem C5.5.2.3.7 this position is uniform among the $s_l$ positions of the subtree. The subtree is a heap-shaped tree of size $s_l$, so its positions in the numbering of the array have the depths $\lfloor\lg k\rfloor$ for $k=1,\ldots,s_l$. The mean depth is $\frac1{s_l}\sum_{k\le s_l}\lfloor\lg k\rfloor$. Add over the sifts, and use that the mean of a sum is the sum of the means. $\square$

*Example 1.* $N=5$: the sizes at $l=1,2$ are $5$ and $3$. For $s=5$ the depths are $0,1,1,2,2$ with the sum 6. For $s=3$ the depths are $0,1,1$ with the sum 2. The mean is $6/5+2/3=28/15$.

*Example 2.* $N=4$: the sizes at $l=1,2$ are $4$ and $2$, with the depth sums $0+1+1+2=4$ and $0+1=1$. The mean is $4/4+1/2=\frac32$.

*Check.* Table 2 gives the mean promotions found by running the build on all $N!$ permutations, for $N\le9$. It equals the formula in every row. The sum of depths is also $\sum_{k\le s}\lfloor\lg k\rfloor=(s+1)m-2^{m+1}+2$ with $m=\lfloor\lg s\rfloor$, because the number of $k\le s$ with $\lfloor\lg k\rfloor\ge j$ is $s-2^j+1$ for $j=1,\ldots,m$.

**Theorem C5.5.2.3.9 (the build costs at most 2N minus 2 nu(N) comparisons, added in this handbook).** The build of Algorithm C5.5.2.3.16 on any array of $N$ keys uses at most $2N-2\nu(N)$ comparisons of keys and at most $N-\nu(N)$ promotions.

Node: 5.2.3-thm-build · Lean: `TAOCP.S5_2_3.heapify_heap`, `TAOCP.S5_2_3.heapifyAux_cmp_le` (partial)

*Plan.* Bound one sift by the height of its position, then sum with Lemma C5.5.2.3.4.

*Proof.* In the sift at $l$ with $r=N$, each time the loop starts at a position $j$ with a child, it makes one comparison between the two children (if there are two) and one comparison of the moving key with the larger child. So it makes at most 2 comparisons. The loop starts at positions along a downward path from $l$, and every position where it starts has a child. A path from $l$ has at most $\mathrm{height}(l)$ edges, so at most $\mathrm{height}(l)$ of its positions have a child below them on the path, so the loop starts at most $\mathrm{height}(l)$ times. The sift costs at most $2\,\mathrm{height}(l)$ comparisons and makes at most $\mathrm{height}(l)$ promotions. A position with no child has height 0 and is not sifted. The sum over $l=1,\ldots,\lfloor N/2\rfloor$ of the heights is the sum over all positions, which is $N-\nu(N)$ by Lemma C5.5.2.3.4. $\square$

*Example 1.* $N=9$: the bound is $18-4=14$. The array $27,63,18,45,90,36,72,9,54$ of the hand run below uses 10 comparisons, below the bound. The largest value over all permutations is 14 (Table 2), so the bound is reached.

*Example 2.* $N=8$: the bound is $16-2=14$, and the largest count over all $8!$ inputs is 11 (Table 2), so the bound is not always reached. Position 4 has one child, so its sift costs at most 1 comparison and not $2\cdot1$.

**Theorem C5.5.2.3.10 (the selection phase, TAOCP eq. 5.2.3(8)).** The selection phase of Algorithm C5.5.2.3.16 uses at most $2\sum_{m=1}^{N-1}\lfloor\lg m\rfloor=2\bigl(Nq-2^{q+1}+2\bigr)$ comparisons, where $q=\lfloor\lg(N-1)\rfloor$ for $N\ge2$. The whole heapsort uses at most $2N-2\nu(N)+2(Nq-2^{q+1}+2)\le2N\lg N+2N$ comparisons for $N\ge2$.

Node: 5.2.3-(8) · Lean: `TAOCP.S5_2_3.selAux_cmp_le`, `TAOCP.S5_2_3.heapsort_cmp_le` (partial)

*Proof.* The selection phase makes the sifts for the heap sizes $m=N-1,\ldots,1$ at position 1. The sift in a heap of $m$ positions costs at most $2\lfloor\lg m\rfloor$ comparisons, since the height of the root is $\lfloor\lg m\rfloor$ (Lemma C5.5.2.3.4 with $l=1$, and the proof of Theorem C5.5.2.3.9). Sum over $m$. For $n=N-1$ and $q=\lfloor\lg n\rfloor$, the number of $m\le n$ with $\lfloor\lg m\rfloor\ge j$ is $n-2^j+1$ for $1\le j\le q$, so $\sum_{m\le n}\lfloor\lg m\rfloor=\sum_{j=1}^{q}(n-2^j+1)=q(n+1)-(2^{q+1}-2)=Nq-2^{q+1}+2$. Since $q\le\lg N$ and $2^{q+1}\ge2$, this is at most $N\lg N$, and the whole heapsort uses at most $2N-2\nu(N)+2N\lg N$ comparisons. $\square$

*Check.* For $N=9$: $q=3$, so $2(27-16+2)=26$ and the bound with the build is $14+26=40$. The hand run used $29$ comparisons.

**Definition C5.5.2.3.11 (leftist tree, TAOCP Section 5.2.3).** A binary tree has a key at each node. Define $\mathrm{DIST}$ of the empty tree as 0, and $\mathrm{DIST}$ of a node as $1+\mathrm{DIST}(\text{right child})$. The tree is a leftist tree (for a smallest-first queue) if each key is at most the keys of its children, and $\mathrm{DIST}(\text{left child})\ge\mathrm{DIST}(\text{right child})$ at every node.

Node: 5.2.3-def-leftist · Lean: not yet stated

*Explanation.* DIST of a node is the number of nodes on the path from it that always goes to the right until it reaches an empty tree. The leftist rule says that the right path is the shortest path to an empty tree.

*Example 1.* The tree with the root 8, left child 15 and right child 27, where 15 has two leaf children 40 and 62, and 27 has two leaf children 51 and 33, has DIST 2 at 15 and 27, and DIST 3 at 8. It is a leftist tree.

*Example 2.* A single node has DIST 1. A path of nodes that all go to the left is a leftist tree with DIST 1 everywhere, since each right child is empty. A root with only a right child is not a leftist tree, because DIST of the empty left child is 0 and of the right child is at least 1.

**Lemma C5.5.2.3.12 (the right path of a leftist tree is short, TAOCP Section 5.2.3).** If a leftist tree has $n$ nodes and its root has $\mathrm{DIST}=d$, then $n\ge2^d-1$, so $d\le\lfloor\lg(n+1)\rfloor$.

Node: 5.2.3-lem-leftist · Lean: not yet stated

*Proof.* Induction on $d$. For $d=0$ the tree is empty and $n\ge0$. If $d\ge1$, the right child has DIST $d-1$ and the left child has DIST at least $d-1$. By induction each has at least $2^{d-1}-1$ nodes, so $n\ge1+2(2^{d-1}-1)=2^d-1$. $\square$

*Example 1.* In the tree of Example 1 of Definition C5.5.2.3.11, $n=7$ and $d=3$, and $2^3-1=7$: the bound is tight.

*Example 2.* A tree with $n=5$ nodes has $d\le\lfloor\lg6\rfloor=2$. The tree with root 1, left child 2, whose children are 3 and 4, and right child 5 has DIST 2 at the root.

### Algorithms and programs

**Algorithm C5.5.2.3.13 (straight selection, TAOCP Algorithm 5.2.3S).** Input: an array $K_1,\ldots,K_N$. Output: the array sorted into increasing order.

Node: Algorithm 5.2.3S · Lean: `TAOCP.S5_2_3.ssort`, `TAOCP.S5_2_3.ssort_sorted`, `TAOCP.S5_2_3.ssort_perm` (partial)

*The idea.* Find the largest of the first $j$ keys, exchange it with $K_j$, and then sort the first $j-1$ keys.

*The steps.*

```text
procedure StraightSelection(K, N):
    for j <- N down to 2:
        m <- 1
        for k <- 2 to j:
            if K[k] > K[m]: m <- k        # an update
        swap K[m], K[j]
```

*A worked run.* Take $K=52,\ 17,\ 83,\ 40,\ 66,\ 25$. Pass $j=6$: the running maximum goes $52$, then $83$ at position 3 (one update), and the keys $40,66,25$ do not change it. Exchange positions 3 and 6: $52,17,25,40,66,83$. Pass $j=5$: the scan finds 66 at position 5 (one update), and the exchange does nothing. Pass $j=4$ scans $52,17,25,40$, finds 52 at position 1 with no update, and the exchange gives $40,17,25,52$. Pass $j=3$ scans $40,17,25$, finds 40, and gives $25,17,40$. Pass $j=2$ scans $25,17$ and gives $17,25$. The result is $17,25,40,52,66,83$. The comparisons are $5+4+3+2+1=15$, and the updates are 2.

*Correctness.* Invariant: at the start of the pass for $j$, the keys $K_{j+1},\ldots,K_N$ are the largest $N-j$ keys in their final places, and the first $j$ keys are the others in some order. The scan finds the position of the largest of the first $j$ keys, and the exchange puts it at $K_j$. Ties go to the earlier position, because of the strict test.

*Cost.* The comparisons are $N(N-1)/2$ in all cases. The exchanges are $N-1$. The updates are $0$ in the best case and $N(N-1)/2$ for the input in increasing order, because each scan then updates at each step. The mean number of updates is $(N+1)H_N-2N$ (Theorem C5.5.2.3.3).

**Program C5.5.2.3.14 (the operation count of straight selection, TAOCP Program 5.2.3S).** This chapter counts operations and does not list a MIX program. Let a comparison, an exchange, and an update each cost one operation, and let the loops cost the number of their steps. The program of Algorithm C5.5.2.3.13 has these counts.

Node: Program 5.2.3S · Lean: not yet stated

| Quantity | Count |
|---|---|
| comparisons of two keys | $N(N-1)/2$ |
| exchanges | $N-1$ |
| updates of $m$ | mean $(N+1)H_N-2N$, at most $N(N-1)/2$ |
| steps of the inner loop | $N(N-1)/2$ |

*Check.* By Theorem C5.5.2.3.3 the mean number of updates grows like $N\ln N$, so the time of order $N^2$ comes from the scans. A MIX program with exact timing is in the book.

**Algorithm C5.5.2.3.15 (tournament selection sort for N a power of 2, TAOCP Section 5.2.3).** Input: $N=2^k$ keys. Output: the keys in decreasing order. The tree is in an array $T_1,\ldots,T_{2N-1}$ with the leaves at $T_N,\ldots,T_{2N-1}$.

Node: 5.2.3-alg-tournament · Lean: not yet stated

*The idea.* Fill the leaves with the keys, and let each inner node hold the larger of its two children. The root is the largest key. To output it, put a key smaller than all keys at its leaf, and recompute the nodes on the path to the root.

*The steps.*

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

*A worked run.* Take the keys $41,17,63,29,8,54,36,72$ ($N=8$, $k=3$). The first row of winners is $41,63,54,72$, the next row is $63,72$, and the root is $72$: 7 comparisons. Output 72. Its leaf becomes $-\infty$; the replay compares $-\infty$ with 36 (winner 36), then 54 with 36 (winner 54), then 63 with 54 (winner 63): 3 comparisons, and the new root is 63. Output 63. The next replays give the roots $54,\ 41,\ 36,\ 29,\ 17,\ 8$, each after 3 comparisons. The outputs are $72,63,54,41,36,29,17,8$. The total is $7+7\cdot3=28$ comparisons, because after the 7th output the root is the only key left and the 8th output needs no replay.

```text
level 0 (root):              72
level 1:               63          72
level 2:           41     63    54     72
leaves:           41 17  63 29  8 54  36 72
```

*Correctness.* Invariant: each inner node holds the larger of its two children, so the root holds the largest key that has not been output. The replay restores the invariant on the only path where a leaf changed.

*Cost.* The build uses $N-1$ comparisons. Each replay uses $k=\lg N$ comparisons, and the last output needs none. The total is $(N-1)(1+\lg N)$, which is 28 for $N=8$. The array has $2N-1$ places, twice the storage of a heap. For $N$ not a power of 2, pad the leaves with $-\infty$ to the next power of 2.

**Algorithm C5.5.2.3.16 (heapsort, TAOCP Algorithm 5.2.3H).** Input: an array $K_1,\ldots,K_N$. Output: the array sorted into increasing order.

Node: Algorithm 5.2.3H · Lean: `TAOCP.S5_2_3.heapsort`, `TAOCP.S5_2_3.heapsort_sorted`, `TAOCP.S5_2_3.heapsort_perm`

*The idea.* The procedure `SiftDown(l, r)` takes a key that may be too small at position $l$ and moves it down inside $K_l,\ldots,K_r$, so that the subtree of $l$ is a heap if the subtrees of $2l$ and $2l+1$ were heaps. The build calls it for $l=\lfloor N/2\rfloor,\ldots,1$. The selection phase exchanges the root with the last key of the heap and sifts the new root.

*The steps.*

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

*A worked run.* Take $K=27,63,18,45,90,36,72,9,54$ ($N=9$). Build: $l=4$ has the key 45 and the children 9 and 54 (positions 8 and 9). The sift compares the children, then 45 with 54, and moves 54 up: 2 comparisons. The arrays after each step of the build, with the comparisons used, are:

| $l$ | the array after the sift | comparisons |
|---|---|---|
| 4 | 27 63 18 54 90 36 72 9 45 | 2 |
| 3 | 27 63 72 54 90 36 18 9 45 | 2 |
| 2 | 27 90 72 54 63 36 18 9 45 | 2 |
| 1 | 90 63 72 54 27 36 18 9 45 | 4 |

The heap has 10 comparisons for the build (the bound is $18-4=14$). The selection phase exchanges the root with $K_r$ and sifts:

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

*Correctness.* Invariant of `SiftDown`: at the test of the loop, let $j$ be the current position. The key $x$ is held aside. Every pair of a parent and a child in the subtree of $l$ obeys heap order, except possibly the pairs with $j$ as the parent when $x$ is put at $j$, and $x$ is below $K[\mathrm{parent}(j)]$ whenever $j\ne l$ because the parent now holds a key that was larger than $x$. The loop ends when $j$ has no child in range or $x$ is at least the larger child, and then $x$ at $j$ gives heap order everywhere. Invariant of the build: before the sift at $l$, the subtrees of all positions greater than $l$ are heaps. Invariant of the selection phase: before the step for $r$, the first $r$ keys are a heap and $K_{r+1},\ldots,K_N$ are the largest $N-r$ keys in order.

*Cost.* The build uses at most $2N-2\nu(N)$ comparisons (Theorem C5.5.2.3.9) and at most $N-\nu(N)$ promotions. The selection phase uses at most $2\sum_{m<N}\lfloor\lg m\rfloor$ comparisons (Theorem C5.5.2.3.10). The mean number of promotions of the build is given by Corollary C5.5.2.3.8.

**Program C5.5.2.3.17 (the operation count of heapsort, TAOCP Program 5.2.3H).** As for straight selection, this chapter gives the counts of operations and no MIX listing. In the table, $P$ is the number of promotions.

Node: Program 5.2.3H · Lean: not yet stated

| Phase | Comparisons | Promotions |
|---|---|---|
| build | at most $2N-2\nu(N)$ | at most $N-\nu(N)$, mean in Corollary C5.5.2.3.8 |
| selection | at most $2\sum_{m<N}\lfloor\lg m\rfloor$ | one per level of each sift, at most $\sum_{m<N}\lfloor\lg m\rfloor$ |

The selection phase also makes $N-1$ exchanges of the root with $K_r$, and each sift makes one final store of the moving key.

*Check.* Table 2 lists the largest and the mean number of comparisons of the build for $N\le9$. The time of a program for this algorithm depends on the input through more than the promotions: it also depends on how many sifts stop at a position that has a child, how often the right child is the larger one, and how often a sift reaches a position with only one child. The book gives the MIX listing and the time in these quantities.

**Algorithm C5.5.2.3.18 (merging leftist trees, and the queue operations, TAOCP Section 5.2.3).** Input: two leftist trees $a$ and $b$. Output: one leftist tree with all the keys of both.

Node: 5.2.3-alg-leftist · Lean: not yet stated

*The idea.* The smaller of the two roots stays the root. Merge its right subtree with the other tree, and make this the right subtree. If the left subtree now has a smaller DIST than the right, swap them.

*The steps.*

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

*A worked run.* Insert the keys $40,15,62,8,27,51,33$ in this order into an empty tree. After 40 the tree is the node 40. Inserting 15: 15 becomes the root, and 40 goes to the left (the right is empty, so the swap puts it left). Inserting 62 gives the root 15 with the children 40 and 62, DIST 2. Inserting 8 puts 8 at the root with the old tree as the left child, DIST 1. Inserting 27 merges it into the right path: the root 8 has the left 15 (DIST 2) and the right 27, DIST 2. Inserting 51 merges 51 into the right child 27, which puts 51 as the left child of 27. Inserting 33 merges with the right path of 27, giving 27 the children 51 and 33. The final tree:

```text
            8 (3)
          /       \
      15 (2)     27 (2)
      /   \      /   \
    40    62   51    33
```

The right path $8,27,33$ has 3 nodes, and $\lfloor\lg(7+1)\rfloor=3$. Now `DeleteMin` returns 8 and merges the subtrees rooted at 15 and 27. Since $15<27$, the node 15 stays the root, and its right subtree (62) merges with the tree of 27: 27 is the smaller root, so it takes the right subtree 33 merged with 62: 33 is the smaller root, and 62 becomes its right child, then the swap makes 62 the left child. The tree of 27 has the children 51 and 33 (the 33 with 62 as the left child), with DIST 2. At 15, the left child 40 has DIST 1 and the right child, which is the tree of 27, has DIST 2, so they are swapped. The result has the root 15, the left child 27 (with the children 51 and 33, and 62 under 33) and the right child 40.

*Correctness.* Invariant: the result of the merge is a leftist tree, because the recursive call returns a leftist tree, and the swap and the update of DIST restore the leftist rule at the root. Heap order holds because the root is the smaller of the two roots and the rest are in the merged subtrees.

*Cost.* A call goes down the right paths of both trees, one step at a time on one of the two. The number of calls is at most $\mathrm{DIST}(a)+\mathrm{DIST}(b)\le\lfloor\lg(n_a+1)\rfloor+\lfloor\lg(n_b+1)\rfloor$ by Lemma C5.5.2.3.12. Insertion and `DeleteMin` cost $O(\log n)$.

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

The sizes are the numbers $s_l$ for $l=1,\ldots,N$. The heap count is $N!/\prod s_l$. The height sum is $N-\nu(N)$. The last three columns come from running the build on all $N!$ permutations: the largest number of comparisons, the mean number of comparisons, and the mean number of promotions, which equals the sum of Corollary C5.5.2.3.8.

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

The table lists the 38 exercises of Section 5.2.3. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has solutions of all 38 exercises.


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

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_2_3.lean`, in the namespace `TAOCP.S5_2_3`. Straight selection is run on a list compared through a key: `TAOCP.S5_2_3.ssort` returns the sorted list and the number of comparisons. The file proves that the result is sorted and a permutation of the input (`TAOCP.S5_2_3.ssort_sorted`, `TAOCP.S5_2_3.ssort_perm`), that the count is exactly $n(n-1)/2$ (`TAOCP.S5_2_3.ssort_cmp`), and that the method is not stable (`TAOCP.S5_2_3.ssort_not_stable`). Heapsort is run on an array, a function from the naturals read at the places $1$ to $n$. The heap order is `TAOCP.S5_2_3.IsHeap`, the sift is `TAOCP.S5_2_3.siftdown` with `TAOCP.S5_2_3.siftdown_spec`, the heap creation is `TAOCP.S5_2_3.heapify` with `TAOCP.S5_2_3.heapify_heap`, and the sort is `TAOCP.S5_2_3.heapsort` with `TAOCP.S5_2_3.heapsort_sorted` and `TAOCP.S5_2_3.heapsort_perm`. The comparisons are bounded by `TAOCP.S5_2_3.heapifyAux_cmp_le` for the build, `TAOCP.S5_2_3.selAux_cmp_le` for the selection phase and `TAOCP.S5_2_3.heapsort_cmp_le` for the whole sort, which is at most $3n(\lfloor\lg n\rfloor+1)$. These bounds are weaker than the ones in the book, and the Node lines say "partial". Insertion into a heap is `TAOCP.S5_2_3.heapInsert` with `TAOCP.S5_2_3.heapInsert_heap` and `TAOCP.S5_2_3.heapInsertMoves_le`. The file leaves out the operation counts of the programs, the mean cost of the passes, the number of heaps, the uniform build, tournament selection and leftist trees. The exercises 5.2.3-1, 16, 17 and 22 are stated in `TAOCP/Problems/S5_2_3/` as `TAOCP.S5_2_3.Ex1.statement`, `TAOCP.S5_2_3.Ex16.statement`, `TAOCP.S5_2_3.Ex17.statement` and `TAOCP.S5_2_3.Ex22.statement`, and all four are proved in `TAOCP/Solutions/S5_2_3/` as `TAOCP.S5_2_3.Ex1.solved` and so on. The Node lines that have no Lean name say "not yet stated". Mathlib has the harmonic numbers `harmonic` (file `Mathlib/NumberTheory/Harmonic/Defs.lean`) and the logarithms `Nat.log` and `Nat.clog` (file `Mathlib/Data/Nat/Log.lean`).

### Notes and history

Straight selection and the tournament are old. Williams introduced the heap as the structure of heapsort, and Floyd published the build from the middle of the array in 1964. Crane found the leftist tree in 1971 and reported it in 1972. Iverson described a tournament that keeps its winners in the array in 1962.
