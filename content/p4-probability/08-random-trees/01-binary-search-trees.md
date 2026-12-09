---
title: The random binary search tree
sources: [GKP94, MiUp17, SeFl13, Knu98]
reads_with: [SeFl13:6.1, SeFl13:6.2, SeFl13:6.3, MiUp17:2.5]
requires: [P2.2, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The random binary search tree

### Statement

Insert the keys $1, 2, \dots, n$ into an empty search tree in increasing order and the tree is a path of depth $n - 1$: a search takes about $n/2$ comparisons on average. Insert the same keys in a uniformly random order and the average search takes about $1.39 \log_2 n$ comparisons, only 39 percent more than in the best tree there is. This section proves the exact version of that statement and the facts around it, the mean depth of every key, the variance of a depth, and a bound for the height.

The tree is built by the insertion of Algorithm T of TAOCP Section 6.2.2. Its keys are distinct numbers, and the order of insertion is a permutation.

**Definition P4.8.1 (the binary search tree of a sequence).** Let $\sigma = \sigma_1 \sigma_2 \cdots \sigma_n$ be a sequence of distinct numbers. The *binary search tree* $T(\sigma)$ is the empty tree for $n = 0$. For $n \ge 1$ it has the root $\sigma_1$, its left subtree is the tree of the subsequence of the entries smaller than $\sigma_1$, and its right subtree is the tree of the subsequence of the entries larger than $\sigma_1$, each subsequence in the order of $\sigma$.

Inserting $\sigma_1, \sigma_2, \dots$ in turn by Algorithm T gives this tree: the first key is the root, and each later key compares itself with the root, goes left or right, and from then on behaves as an insertion into the subtree on that side. The inorder of $T(\sigma)$ is the increasing order of the keys, so the tree of a permutation of $\{1, \dots, n\}$ is determined by its shape, and the key at each place can be read off.

**Example P4.8.2 (five keys).** For $\sigma = 3\,1\,4\,2\,5$ the root is $3$. The entries smaller than $3$ are $1, 2$ in this order, so the left subtree has the root $1$ with a right child $2$. The entries larger than $3$ are $4, 5$, so the right subtree has the root $4$ with a right child $5$. The tree has two levels of two nodes below the root.

**Example P4.8.3 (sorted keys).** For $\sigma = 1\,2\,3\,4\,5$ no entry is smaller than the root $1$, so every node has an empty left subtree. The tree is the path $1, 2, 3, 4, 5$ going to the right.

The costs of a search are read from the depths.

**Definition P4.8.4 (depth, path length, height).** In a tree $T$ the *ancestors* of a node $v$ are the nodes on the path from the root to $v$, other than $v$. The *depth* $d(v)$ is the number of ancestors, so the root has depth $0$. The *internal path length* $I(T)$ is the sum of the depths of all nodes, and the *height* $h(T)$ is the number of nodes on a longest path starting at the root, with $h = 0$ for the empty tree. For a node $v$ let $T_v$ be the subtree formed by $v$ and its descendants, with $|T_v|$ nodes.

A search for the key $v$ makes $d(v) + 1$ comparisons, so the average cost of a successful search is $1 + I(T)/n$ when the keys are equally likely.

**Example P4.8.5 (the two trees above).** The tree of $3\,1\,4\,2\,5$ has the depths $d(3) = 0$, $d(1) = d(4) = 1$, $d(2) = d(5) = 2$. So $I = 6$ and $h = 3$. The subtree sizes are $|T_3| = 5$, $|T_1| = 2$, $|T_2| = 1$, $|T_4| = 2$, $|T_5| = 1$.

**Example P4.8.6 (the path).** The path of $1\,2\,3\,4\,5$ has the depths $0, 1, 2, 3, 4$, so $I = 10$ and $h = 5$, and the subtree sizes are $5, 4, 3, 2, 1$.

The random model puts the uniform probability on the $n!$ permutations. A *random binary search tree* of $n$ keys is $T(\sigma)$ for a uniform permutation $\sigma$ of $\{1, \dots, n\}$. Different permutations can give the same tree, so the trees are not equally likely. For $n = 3$ the permutations $2\,1\,3$ and $2\,3\,1$ give the balanced tree, while each of the other four permutations gives a different path-like tree.

The tree of a sequence depends only on the order pattern of the entries. The *pattern* of a sequence of distinct numbers of length $m$ is the permutation of $\{1, \dots, m\}$ with the same relative order. For example the pattern of $7\,2\,9$ is $2\,1\,3$. Two sequences with the same pattern give trees of the same shape.

**Theorem P4.8.7 (the root and two independent subtrees).** Let $\sigma$ be a uniform permutation of $\{1, \dots, n\}$, $n \ge 1$. Then the root $\sigma_1$ is uniform on $\{1, \dots, n\}$. Given $\sigma_1 = r$, the pattern $\alpha$ of the subsequence of the entries smaller than $r$ and the pattern $\beta$ of the subsequence of the entries larger than $r$ are independent, and uniform on the permutations of $\{1, \dots, r - 1\}$ and of $\{1, \dots, n - r\}$. Hence the two subtrees of the root are independent random binary search trees of $r - 1$ and $n - r$ keys.

Lean: no statement in the project (not yet stated).

*Proof.* The idea is to code $\sigma$ by three independent pieces and count. Fix $r$. For a permutation $\sigma$ with $\sigma_1 = r$, record the word $w \in \{0, 1\}^{n-1}$ whose $i$th letter is $0$ if $\sigma_{i+1} < r$ and $1$ if $\sigma_{i+1} > r$, which has $r - 1$ zeros, together with the patterns $\alpha \in S_{r-1}$ and $\beta \in S_{n-r}$ of the two subsequences. The triple $(w, \alpha, \beta)$ determines $\sigma$: the word says where the small and the large entries stand, and the patterns say how each group is ordered. Every triple occurs, because the small entries $1, \dots, r - 1$ can be written in the order $\alpha$ and the large entries in the order $\beta$, and then placed in the positions given by $w$. So the map is a bijection from the permutations with $\sigma_1 = r$ to the triples, which are $\binom{n-1}{r-1}(r-1)!\,(n-r)! = (n-1)!$ in number. The uniform probability on the permutations with $\sigma_1 = r$ becomes the uniform probability on the triples, and this is the product of the three uniform probabilities. So $\alpha$ and $\beta$ are independent and uniform. Finally $\Pr(\sigma_1 = r) = (n-1)!/n! = \frac1n$. The subtrees of $T(\sigma)$ are the trees of the two subsequences, and these have the shapes of the trees of $\alpha$ and $\beta$. $\square$

**Example P4.8.8 (three keys).** For $n = 3$ the root $2$ occurs in $2\,1\,3$ and $2\,3\,1$, and both subtrees are single nodes. The root $1$ occurs in $1\,2\,3$ and $1\,3\,2$: the right subtree has the two keys $2, 3$ and its pattern $1\,2$ or $2\,1$ is each time equally likely.

**Example P4.8.9 (four keys, root two).** The six permutations of $\{1, 2, 3, 4\}$ that begin with $2$ are $2134$, $2143$, $2314$, $2341$, $2413$, $2431$. The entries larger than $2$ are in the order $3\,4$ in the first, third and fourth of these, and in the order $4\,3$ in the others. So the right subtree has the two possible shapes with probability $\frac12$ each, and the position of $1$ among the other entries takes each of its three places in one permutation of each kind.

The theorem fixes the probability of every shape.

**Theorem P4.8.10 (probability of a shape).** Let $S$ be a binary tree shape with $n$ nodes. The probability that the tree of a uniform permutation of $\{1, \dots, n\}$ has the shape $S$ is
$$\prod_{v \in S} \frac{1}{|S_v|}.$$
So exactly $n! / \prod_v |S_v|$ permutations give the shape $S$.

Lean: no statement in the project (not yet stated).

*Proof.* The proof is by induction on $n$. For $n = 0$ the product is empty and the probability is $1$. Let $n \ge 1$, and let $S$ have the left subtree $L$ with $r - 1$ nodes and the right subtree $R$ with $n - r$ nodes. The tree of $\sigma$ has the shape $S$ exactly when $\sigma_1 = r$ and the two subtrees have the shapes $L$ and $R$. By the theorem on the root, the probability is $\frac1n$ times the probability that a random tree of $r - 1$ keys has the shape $L$ times the probability that a random tree of $n - r$ keys has the shape $R$. By induction these are $\prod_{v \in L} |L_v|^{-1}$ and $\prod_{v \in R} |R_v|^{-1}$. The root of $S$ has $|S_{\mathrm{root}}| = n$, and the other nodes have the same subtrees in $S$ as in $L$ or $R$. This is the product of the theorem. $\square$

**Example P4.8.11 (three keys).** The balanced shape has the sizes $3, 1, 1$ and the probability $\frac13$, which is the two permutations $2\,1\,3$ and $2\,3\,1$ out of six. Each of the four paths has the sizes $3, 2, 1$ and the probability $\frac16$. The total is $\frac13 + \frac46 = 1$.

**Example P4.8.12 (four keys).** The $14$ shapes have three kinds of probability. The $8$ paths have the sizes $4, 3, 2, 1$ and the probability $\frac1{24}$. The $4$ shapes with a root that has a leaf on one side and a path of two nodes on the other, with sizes $4, 2, 1, 1$, have the probability $\frac18$. The $2$ shapes with a balanced tree of three nodes below a root that has one child have the sizes $4, 3, 1, 1$ and the probability $\frac1{12}$. The sum is $\frac{8}{24} + \frac48 + \frac2{12} = \frac13 + \frac12 + \frac16 = 1$.

The second description of the tree gives the depth of a key without any recursion. It is stated for two keys $i \ne j$, and the *interval* between them is the set of the keys that lie between $i$ and $j$, with $i$ and $j$ included.

**Theorem P4.8.13 (the ancestor rule).** In $T(\sigma)$ the key $i$ is an ancestor of the key $j$ if and only if $i$ comes first in $\sigma$ among all the keys of the interval between $i$ and $j$.

Lean: no statement in the project (not yet stated).

*Proof.* The proof is by induction on the length of $\sigma$, which is a permutation of any set of distinct numbers. Let $r = \sigma_1$. If $r$ is not in the interval of $i$ and $j$, then $i$ and $j$ lie on the same side of $r$, in the same subtree. The ancestors of $j$ in $T(\sigma)$ other than $r$ are those in this subtree, and the interval, with its order of appearance, is the same in the subsequence. So both sides of the claim are the same statement for the subsequence, and the induction hypothesis applies. If $r = i$, then $i$ is the root and an ancestor of $j$, and it is first in $\sigma$. If $r = j$, then $j$ is the root, so $i$ is not an ancestor of $j$, and $i$ is not first, because $j$ is. If $r$ lies strictly between $i$ and $j$, then $i$ and $j$ are in different subtrees, so $i$ is not an ancestor of $j$, and $i$ is not first, because $r$ comes before it. In every case the two sides agree. $\square$

**Example P4.8.14 (a permutation of five keys).** In $3\,1\,4\,2\,5$ the key $3$ is an ancestor of $2$ because $3$ is first among $2, 3$. The key $1$ is an ancestor of $2$ because $1$ comes before $2$ among the interval $1, 2$. The key $4$ is not an ancestor of $2$, because the interval $2, 3, 4$ is led by $3$. So the ancestors of $2$ are $3$ and $1$, and $d(2) = 2$, as in the tree.

**Example P4.8.15 (the far keys).** In the same permutation $5$ and $1$ have the interval $1, 2, 3, 4, 5$, which is led by $3$. So neither is an ancestor of the other, and indeed $1$ is in the left subtree of $3$ and $5$ in the right.

All $|i - j| + 1$ keys of the interval have the same chance to be first, so the rule gives
$$\Pr(i \text{ is an ancestor of } j) = \frac{1}{|i - j| + 1}.$$
The depth of $j$ is the number of its ancestors, that is, the sum of the indicator variables $[i \text{ is an ancestor of } j]$ over $i \ne j$. This gives the mean at once.

**Theorem P4.8.16 (the mean depth of a key).** In a random binary search tree of $n$ keys the key $j$ has
$$\mathrm{E}[d(j)] = H_j + H_{n+1-j} - 2.$$

Lean: no statement in the project (not yet stated). Mathlib defines the harmonic numbers as `harmonic`.

*Proof.* The mean of a sum of indicators is the sum of the probabilities. The keys $i < j$ with $a = j - i$ contribute $\sum_{a=1}^{j-1} \frac{1}{a+1} = H_j - 1$. The keys $i > j$ with $b = i - j$ contribute $\sum_{b=1}^{n-j} \frac{1}{b+1} = H_{n+1-j} - 1$. $\square$

**Example P4.8.17 (five keys).** The middle key has the mean depth $2 H_3 - 2 = \frac53$. The smallest key has $H_1 + H_5 - 2 = \frac{77}{60}$. A list of the $120$ permutations gives the same two values, and gives $\frac{19}{12}$ for the keys $2$ and $4$.

**Example P4.8.18 (a thousand keys).** The key $1$ has the mean depth $H_{1000} - 1 \approx 6.485$. The median key $500$ has $H_{500} + H_{501} - 2 \approx 11.59$. The keys in the middle are deeper than the extreme keys, but not by much.

Averaging over the keys gives the cost of a typical search.

**Theorem P4.8.19 (the mean path length).** In a random binary search tree of $n \ge 1$ keys,
$$\mathrm{E}[I_n] = 2(n+1)H_n - 4n.$$

Lean: the project proves this as `TAOCP.S6_2_2.BTree.meanIpl_eq`, for the tree `BTree.ofList σ` built by inserting $0, \dots, n - 1$ in each of the $n!$ orders, and the recurrence of Example P4.8.32 as `TAOCP.S6_2_2.BTree.meanIpl_recurrence`.

*Proof.* The path length is the sum of the depths, so by the theorem on the mean depth $\mathrm{E}[I_n] = \sum_{j=1}^n (H_j + H_{n+1-j} - 2) = 2 \sum_{j=1}^n H_j - 2n$, because $j \mapsto n + 1 - j$ permutes the indices. By Theorem P2.9.13, $\sum_{j=1}^n H_j = (n+1)H_n - n$. So the mean is $2(n+1)H_n - 2n - 2n$. $\square$

**Example P4.8.20 (small trees).** For $n = 1, 2, 3, 4, 5$ the mean is $0, 1, \frac83, \frac{29}{6}, \frac{37}{5}$. For $n = 3$ the four paths have $I = 3$ and the balanced tree has $I = 2$, so the mean is $\frac{4 \cdot 3 + 2 \cdot 2}{6} = \frac83$. For $n = 4$ the sum of the mean depths $\frac{13}{12}, \frac43, \frac43, \frac{13}{12}$ is $\frac{29}{6}$.

**Example P4.8.21 (a thousand keys).** The mean is $\mathrm{E}[I_{1000}] \approx 10985.91$, a mean depth of $10.99$. The best tree with $1000$ nodes has $I = 7987$: it has the levels $0$ to $8$ full, which is $511$ nodes with the depths adding to $7 \cdot 512 + 2 = 3586$, and $489$ nodes at the depth $9$. So a random tree costs $37.5$ percent more than the best one.

The cost of a search is $I_n$ with the corrections for the node itself and for the failures.

**Theorem P4.8.22 (the cost of a search).** In a random binary search tree of $n \ge 1$ keys let $S_n$ be the mean number of comparisons of a successful search for a uniformly chosen key and $U_n$ the mean number of comparisons of an unsuccessful search for a key that lies in one of the $n + 1$ gaps, each gap equally likely. Then
$$S_n = 2\Bigl(1 + \frac1n\Bigr)H_n - 3, \qquad U_n = 2H_{n+1} - 2.$$

Lean: the project proves the formula for $S_n$ as `TAOCP.S6_2_2.BTree.meanSuccessful_eq` and the identity $E(T) = I(T) + 2n$ as `TAOCP.S6_2_2.BTree.epl_eq`. The formula for $U_n$ is not stated.

*Proof.* A successful search for $v$ makes $d(v) + 1$ comparisons, so $S_n = 1 + \mathrm{E}[I_n]/n = 1 + \frac{2(n+1)H_n}{n} - 4$. An unsuccessful search ends at an external node, the place of an empty subtree, and makes as many comparisons as that external node has ancestors. The external path length $E(T)$ is the sum of the depths of the $n + 1$ external nodes, and $E(T) = I(T) + 2n$. This is proved by induction on $n$: for $n = 0$ both sides are $0$. A tree with subtrees $L$ and $R$ of $a$ and $b$ nodes, $a + b = n - 1$, has $I(T) = I(L) + I(R) + (n - 1)$, since each of the $n - 1$ other nodes is one level deeper, and $E(T) = E(L) + E(R) + (n + 1)$, since each of the $n + 1$ external nodes is one level deeper. Subtracting, $E(T) - I(T) = 2 + (E(L) - I(L)) + (E(R) - I(R)) = 2 + 2a + 2b = 2n$. So $U_n = \frac{\mathrm{E}[I_n] + 2n}{n+1} = 2H_n - \frac{2n}{n+1} = 2H_{n+1} - 2$. $\square$

**Example P4.8.23 (seven keys).** $S_7 = \frac{717}{245} \approx 2.927$ and $U_7 = 2 H_8 - 2 = \frac{481}{140} \approx 3.436$. The perfect tree with seven nodes needs $\frac{17}{7} \approx 2.429$ comparisons for a successful search and $3$ for an unsuccessful one.

**Example P4.8.24 (a thousand keys).** $S_{1000} \approx 11.986$ and $U_{1000} \approx 12.973$. The difference $U_{1000} - S_{1000}$ is $0.987$. Both costs are near $2 \ln 1000 \approx 13.82$, which is $1.39 \log_2 1000$, with the corrections $-1.83$ and $-0.84$.

The variance of a depth needs the covariances of the ancestor indicators.

**Theorem P4.8.25 (the variance of the depth of a key).** For $1 \le j \le n$ in a random binary search tree of $n$ keys,
$$\mathrm{Var}[d(j)] = \bigl(H_j - H_j^{(2)}\bigr) + \bigl(H_{n+1-j} - H_{n+1-j}^{(2)}\bigr) + 2 \sum_{a=1}^{j-1} \sum_{b=1}^{n-j} \frac{1}{(a+1)(b+1)(a+b+1)}.$$

Lean: no statement in the project (not yet stated).

*Proof.* Write $d(j) = \sum_{a=1}^{j-1} L_a + \sum_{b=1}^{n-j} R_b$, where $L_a$ is the indicator that the key $j - a$ is an ancestor of $j$ and $R_b$ the indicator for $j + b$. The variance of a sum is the sum of the variances plus twice the sum of the covariances over pairs (Theorem P4.3.44). The plan is to show that two indicators on the same side are independent and to compute the covariance of $L_a$ and $R_b$.

Let $\tau$ be the inverse permutation, so that $\tau(k)$ is the place of the key $k$ in $\sigma$. It is a uniform permutation. By the ancestor rule, $L_a = 1$ exactly when $\tau(j - a)$ is smaller than $\tau(j - a + 1), \dots, \tau(j)$. Put $u_0 = \tau(j)$, $u_1 = \tau(j - 1)$, and so on. Then $L_a = 1$ exactly when $u_a$ is the smallest of $u_0, \dots, u_a$, that is, when the relative rank of $u_a$ among the first $a + 1$ entries is $1$. By Theorem P4.3.51 the relative ranks are independent and the rank of $u_a$ is uniform on $\{1, \dots, a + 1\}$. So $L_1, L_2, \dots$ are independent with $\Pr(L_a = 1) = \frac1{a+1}$. The same argument with $\tau(j), \tau(j+1), \dots$ shows that $R_1, R_2, \dots$ are independent with $\Pr(R_b = 1) = \frac{1}{b+1}$. The covariances of two indicators on the same side are therefore $0$, and the variance of an indicator with probability $p$ is $p(1 - p)$, so the variances add up to
$$\sum_{a=1}^{j-1} \Bigl(\frac1{a+1} - \frac1{(a+1)^2}\Bigr) = (H_j - 1) - (H_j^{(2)} - 1),$$
and the same for the right side with $n + 1 - j$.

For the covariance consider the $a + b + 1$ keys of the interval from $j - a$ to $j + b$. By the ancestor rule, $L_a R_b = 1$ means that $j - a$ comes first among the keys from $j - a$ to $j$, and $j + b$ comes first among the keys from $j$ to $j + b$. Then the key that comes first in the whole interval is one of these two, since it lies in one of the two parts. So the event is the union of two disjoint events: the key $j - a$ is first in the whole interval and $j + b$ is first among its own $b + 1$ keys, or the key $j + b$ is first in the whole interval and $j - a$ is first among its own $a + 1$ keys. The relative order of the interval is uniform, the first of the interval is the key $j - a$ with probability $\frac{1}{a+b+1}$, and given this the order of the remaining keys is uniform, so the second condition has the probability $\frac1{b+1}$. Hence
$$\Pr(L_a R_b = 1) = \frac{1}{a+b+1}\Bigl(\frac1{b+1} + \frac1{a+1}\Bigr) = \frac{a + b + 2}{(a+b+1)(a+1)(b+1)}.$$
The covariance is this minus $\frac{1}{(a+1)(b+1)}$, which is $\frac{1}{(a+1)(b+1)} \cdot \frac{1}{a+b+1}$. Summing over all pairs $(a, b)$, with the factor $2$ of the variance of a sum, gives the double sum. $\square$

**Example P4.8.26 (three keys).** For $j = 2$ the single sum has $a = b = 1$ and the value $\frac1{12}$. The variance is $2 \bigl(\frac32 - \frac54\bigr) + \frac2{12} = \frac12 + \frac16 = \frac23$. The six permutations give the depths of the key $2$ as $1, 2, 0, 0, 2, 1$ for $1\,2\,3$, $1\,3\,2$, $2\,1\,3$, $2\,3\,1$, $3\,1\,2$, $3\,2\,1$, with the mean $1$ and the variance $\frac{10}{6} - 1 = \frac23$.

**Example P4.8.27 (four keys).** For $j = 1$ the double sum is empty and $\mathrm{Var} = H_4 - H_4^{(2)} = \frac{95}{144}$. For $j = 2$ it has the terms $\frac1{12} + \frac1{24} = \frac18$ and the variance is $\frac14 + \frac{17}{36} + \frac14 = \frac{35}{36}$. A list of the $24$ permutations gives both values.

The height is harder, since it is a maximum and not a sum. The recursion of the theorem on the root gives a good bound for an exponential of the height, and Markov's inequality turns this into a bound for the height.

**Theorem P4.8.28 (a bound for the height).** Let $h_n$ be the height of a random binary search tree of $n \ge 0$ keys. Then $\mathrm{E}[2^{h_n}] \le \binom{n+3}{3}$. Consequently, for every $k \ge 0$,
$$\Pr(h_n \ge k) \le \binom{n+3}{3} 2^{-k}, \qquad \mathrm{E}[h_n] < 3 \log_2 (n + 3).$$
For every tree with $n$ nodes $h \ge \lceil \log_2 (n+1) \rceil$.

Lean: no statement in the project (not yet stated). Mathlib has the hockey stick identity as `Nat.sum_Icc_choose`.

*Proof.* Put $Y_n = 2^{h_n}$ and $y_n = \mathrm{E}[Y_n]$. The height of a tree with subtrees $L$ and $R$ is $1 + \max(h(L), h(R))$, so $Y_n = 2 \max(Y_L, Y_R) \le 2 (Y_L + Y_R)$. Given the root $r$, the sizes are $r - 1$ and $n - r$, and by linearity of the mean (independence is not needed) $\mathrm{E}[Y_n \mid \sigma_1 = r] \le 2(y_{r-1} + y_{n-r})$. Averaging over the $n$ equally likely roots gives, for $n \ge 1$,
$$y_n \le \frac2n \sum_{r=1}^n (y_{r-1} + y_{n-r}) = \frac4n \sum_{k=0}^{n-1} y_k.$$
The claim is $y_n \le \binom{n+3}{3}$. For $n = 0$ the height is $0$ and $y_0 = 1 = \binom33$. Let $n \ge 1$ and assume the claim below $n$. The sum $\sum_{k=0}^{n-1} \binom{k+3}{3}$ equals $\binom{n+3}{4}$, by induction on $n$ with Pascal's rule $\binom{n+2}{4} + \binom{n+2}{3} = \binom{n+3}{4}$, and the sum is $0 = \binom{3}{4}$ for $n = 0$. Therefore $y_n \le \frac4n \binom{n+3}{4} = \frac4n \cdot \frac{n}{4} \binom{n+3}{3} = \binom{n+3}{3}$, since $\binom{n+3}{4} = \frac{n}{4}\binom{n+3}{3}$.

By Markov's inequality (Theorem P4.3.56), $\Pr(h_n \ge k) = \Pr(Y_n \ge 2^k) \le y_n 2^{-k}$. For the mean let $B = \binom{n+3}{3}$ and $m = \lceil \log_2 B \rceil$. Then $\mathrm{E}[h_n] = \sum_{k \ge 1} \Pr(h_n \ge k) \le m + \sum_{k > m} B 2^{-k} = m + B 2^{-m} \le m + 1 < \log_2 B + 2$. Since $B = \frac{(n+3)(n+2)(n+1)}{6} < \frac{(n+3)^3}{6}$ and $\log_2 6 > 2.58$, this is below $3 \log_2(n+3) - 0.58$. For the last statement, a tree of height $h$ has at most $2^i$ nodes at depth $i$, so at most $2^h - 1$ nodes, and $h \ge \log_2 (n + 1)$. $\square$

**Example P4.8.29 (small trees).** The exact values of $y_n$ for $n = 1, \dots, 8$ are $2, 4, \frac{20}{3}, \frac{32}{3}, \frac{232}{15}, \frac{328}{15}, \frac{1864}{63}, \frac{2444}{63}$, against the bounds $4, 10, 20, 35, 56, 84, 120, 165$. For $n = 3$ the trees have the heights $2$ for $2\,1\,3$ and $2\,3\,1$ and $3$ for the four others, so $y_3 = \frac{2 \cdot 4 + 4 \cdot 8}{6} = \frac{20}{3}$.

**Example P4.8.30 (a thousand keys).** $\binom{1003}{3} = 167\,668\,501$, so $\Pr(h \ge 40) \le 1.53 \cdot 10^{-4}$ and $\Pr(h \ge 50) \le 1.5 \cdot 10^{-7}$. A random tree of $1000$ keys has fewer than $40$ levels with probability at least $0.9998$, while a path has $1000$.

The constant $3$ in the bound is not the truth. The height of a random binary search tree is $\alpha \ln n$ plus lower terms, where $\alpha = 4.311\ldots$ is the root of $\alpha \ln (2e/\alpha) = 1$ with $\alpha > 2$, which is $2.988 \log_2 n$. This is the theorem of Pittel and Devroye, quoted here without proof. The bound above has the constant $3$ against the true $2.988$, so it is within half a percent of the growth rate.

### Proof

Two proof methods run through this section, and the choice between them is the main lesson.

The root decomposition (Theorem on the root, the shape probability and the height bound) turns a recursive quantity into a recurrence in $n$: the first key splits the problem into two independent problems of the same kind. It is the method for a quantity that is defined by a recursion on the tree, such as the height, and for one that has a toll at the root, such as the path length.

The ancestor rule turns a quantity of the tree into a sum of indicators of simple events about the order of the keys. It is the method for a quantity that is a sum over pairs, and it gives means and variances by linearity and the covariance of two indicators, without any recurrence. The covariance of two indicators needs a joint event, and in the variance theorem this event was decomposed by the first key of an interval, which is again the principle of the ancestor rule.

### Examples

**Example P4.8.31 (where the mean depth comes from).** For a random tree of $n$ keys, the mean of $d(j)$ is a sum of $j - 1 + n - j$ terms, one for each other key, of the size $\frac1{|i-j|+1}$. The terms with $|i - j|$ small dominate: the neighbours $j \pm 1$ are ancestors with probability $\frac12$ each, the keys at distance two with probability $\frac13$ each, and so on. The sum of the terms to the distance $m$ on both sides is about $2 \ln m$, which is why the depth grows like $2 \ln n$ and not like $n$.

**Example P4.8.32 (a recursion check).** Let $m_n = \mathrm{E}[I_n]$. The theorem on the root gives $m_n = (n - 1) + \frac2n \sum_{k=0}^{n-1} m_k$, because the subtrees have the sizes $r - 1$ and $n - r$ and each of their $n - 1$ nodes is one level deeper in $T$. For $n = 4$ the values $m_0, \dots, m_3 = 0, 0, 1, \frac83$ give $3 + \frac24 \cdot \frac{11}{3} = \frac{29}{6}$, which is the value of the closed form. Section 8.2 solves this recurrence in general.

**Example P4.8.33 (the keys at the ends).** The ancestors of the key $1$ are the keys $i$ that come first among $1, \dots, i$, and $1$ itself is counted for $i = 1$. So $d(1) + 1$ is the number of left-to-right minima of the inverse permutation, which by reversing the order of the values has the law of the number of left-to-right maxima in Theorem P4.3.52. Its mean is $H_n$ and its variance is $H_n - H_n^{(2)}$, and this agrees with the two theorems of this section for $j = 1$.

### Exercises

Start with Exercise 1 and check the answer against the ancestor rule: the depth of each key is the number of keys that come first in their interval with it. Exercises 2 and 3 count paths and leaves, and the leaf condition of Exercise 3 is an event about three neighbouring keys, so its probability comes from the ancestor rule and not from a recurrence. Exercise 4 refines the mean of the end key to its whole distribution with the independent relative ranks of the variance proof. Exercise 5 is the unsuccessful search seen gap by gap, a sum of indicators like the mean depth, and Exercise 6 is a careful use of the variance formula that a list of the permutations can confirm. Exercise 7 only needs the tail bound of the height theorem with a logarithm, and Exercise 8 counts the descendants with the ancestor rule read the other way.

1. [10] Build the binary search tree of $5\,3\,8\,1\,4\,7\,9\,2\,6$. List the depth of every key, the path length $I$, the height, and the subtree sizes of the keys $3$ and $8$.
2. [M15] Prove that exactly $2^{n-1}$ permutations of $\{1, \dots, n\}$ give a tree that is a path (no node has two children), so that the probability is $2^{n-1}/n!$.
3. [M20] Prove that the key $j$ is a leaf of $T(\sigma)$ exactly when $j - 1$ and $j + 1$ (those that exist) both come before $j$ in $\sigma$. Deduce that the mean number of leaves of a random tree of $n \ge 2$ keys is $\frac{n+1}{3}$.
4. [M20] Show that the depth of the key $1$ has the generating function $\prod_{k=2}^n \frac{k - 1 + z}{k}$, and find its variance. Explain why the key $1$ and the key $n$ have the same distribution of depth.
5. [M20] Let the gap $g$, $0 \le g \le n$, be the place for a new key between the keys $g$ and $g + 1$. Prove that an unsuccessful search for a key in the gap $g$ makes $H_g + H_{n-g}$ comparisons on average, and deduce the value of $U_n$ in the theorem on the cost of a search by averaging over the gaps.
6. [M20] Use the theorem on the variance of the depth to find $\mathrm{Var}[d(j)]$ for $n = 5$ and $j = 1, 2, 3$ as exact fractions.
7. [M25] Use the bound for the height to find a number $k$ such that a random binary search tree of $10^6$ keys has height at least $k$ with probability less than $10^{-3}$. How does $k$ compare with $\log_2 10^6$ and with the height of $10^6$ keys in a path?
8. [M25] Prove that the mean number of descendants of the key $j$, that is, $\mathrm{E}[|T_j|] - 1$, is $H_j + H_{n+1-j} - 2$, the same as the mean number of its ancestors. Deduce that $\sum_j \mathrm{E}[|T_j|] = \mathrm{E}[I_n] + n$ and explain why the sum of the depths equals the sum of the numbers of descendants for every tree.

### Lean

The project has the search tree of Algorithm T as `TAOCP.S6_2_2.BTree`, with the insertion `TAOCP.S6_2_2.BTree.insert`, the tree of a list `TAOCP.S6_2_2.BTree.ofList` and the $n!$ orders of insertion `TAOCP.S6_2_2.BTree.orders`. It proves the mean path length as `TAOCP.S6_2_2.BTree.meanIpl_eq`, the mean cost of a successful search as `TAOCP.S6_2_2.BTree.meanSuccessful_eq`, the identity $E = I + 2n$ as `TAOCP.S6_2_2.BTree.epl_eq`, and the growth of the path length by one insertion as `TAOCP.S6_2_2.BTree.ipl_insert`. Its proofs go by the last key inserted and not by the ancestor rule. The theorem on the root, the shape probability, the ancestor rule, the variance and the height bound are not stated. Mathlib has the harmonic numbers as `harmonic`, with the bound `harmonic_le_one_add_log`, and the hockey stick identity as `Nat.sum_Icc_choose`.

### Notes and history

The recursive and the insertion descriptions of the search tree are in TAOCP Section 6.2.2, with the mean cost of a search derived from the recurrence of Example P4.8.32 and the solution by generating functions. The description by the ancestors of a key is the standard route of the later literature, for instance in `SeFl13` Section 6.3, and it makes the mean a one-line sum. The bound for the exponential of the height is the standard argument of the analysis of algorithms. Pittel showed in 1984 that the height divided by $\ln n$ tends to a constant, and Devroye identified the constant as $\alpha = 4.311\ldots$ in 1986. Reed and Drmota proved in 2003 that the height has bounded variance. The text follows `SeFl13` Section 6.3 and `MiUp17` Section 2.5 in outline, with its own proofs and examples.
