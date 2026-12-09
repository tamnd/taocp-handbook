---
title: Digital trees
sources: [GKP94, SeFl13, Knu98]
reads_with: [SeFl13:8.1, SeFl13:8.2]
requires: [P2.7, P2.9, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Digital trees

### Statement

A binary search tree compares keys with each other. A digital tree looks at the bits of the keys instead. The trie of a set of binary strings sends each string left or right by its first bit, then splits each part by the second bit, and goes on until every part has at most one string. Its shape depends only on the set of strings and not on any order of insertion, so the randomness comes from the strings themselves. This section gives the model, a recurrence for the mean number of branching nodes, and an exact formula for it as a sum over the levels, an alternating sum in closed form, and the depth of a leaf and the height with explicit bounds. It then treats the two variants of the trie, the Patricia tree, which drops the nodes with one child, and the digital search tree, which stores a string in each node, and finds the exact mean depth of a leaf in the first and the exact mean path length of the second. The sharp asymptotics need complex analysis and are quoted with the numbers they predict.

**Definition P4.8.83 (trie of a set of strings).** Let $S$ be a finite set of infinite binary strings, no two equal. The trie of $S$ has an internal node for each finite binary word $w$ that is a prefix of at least two strings of $S$. The node of the empty word is the root. The children of the node of $w$ are in the positions $w0$ and $w1$. A position is a leaf if exactly one string of $S$ begins with the word of the position, and it is absent if no string does. The depth of a node is the length of its word. The leaf of a string $x$ is the position of the shortest prefix of $x$ that is not a prefix of another string of $S$.

**Example P4.8.84 (four strings).** Let $S$ contain the strings that begin $0010$, $0011$, $0100$ and $1100$. The words that are prefixes of at least two strings are the empty word, $0$, $00$ and $001$. So the trie has four internal nodes. The strings $0010$ and $0011$ are separated at the node of $001$, the string $0100$ at the node of $0$, and the string $1100$ at the root.

**Example P4.8.85 (two strings).** For $S = \{0110\ldots, 0101\ldots\}$ the common prefix is $01$, so the internal nodes are the words $\varnothing$, $0$ and $01$, and the two strings are leaves at depth $3$, the children $010$ and $011$ of the node of $01$.

**Definition P4.8.86 (random trie).** A random trie of size $n$ is the trie of $n$ strings that are drawn independently, each with independent fair bits. Two drawn strings are equal with probability $0$, so almost surely the strings are distinct. Let $A_n$ be the number of internal nodes, and $a_n = \mathrm{E}[A_n]$, with $a_0 = a_1 = 0$. Let $D_n$ be the depth of the leaf of the first string, the number of internal nodes on the path from the root to it, and let $H_n$ be the largest number of internal nodes on a path from the root, which is $0$ for $n \le 1$.

Each event used in this section depends on finitely many bits of the strings, such as the event that a word of length $l$ is a prefix of two of them, which depends on their first $l$ bits. Its probability is computed in the finite space of the first $l$ bits of the $n$ strings, with the $2^{ln}$ patterns equally likely, so the methods of Chapter 1 apply. A mean is then a sum over $l$ of such probabilities.

**Example P4.8.87 (n = 2).** The two strings agree in their first $j$ bits and differ at the next one with probability $2^{-j-1}$, and then the trie has $j + 1$ internal nodes. So $A_2 = D_2 = H_2 = 1 + G$ with $\Pr(G = j) = 2^{-j-1}$, and $G$ has the mean $1$. Thus $a_2 = 2$.

**Example P4.8.88 (n = 3).** The three strings split at the root into $k$ and $3 - k$ strings, with the probabilities $\frac18, \frac38, \frac38, \frac18$ for $k = 0, 1, 2, 3$. The cases $k = 1$ and $k = 2$ leave a pair, which has the mean $a_2 = 2$ more nodes. The cases $k = 0$ and $k = 3$ leave the same problem again. This gives the recurrence below with $a_3 = \frac{10}{3}$.

**Theorem P4.8.89 (the recurrence).** For $n \ge 2$,
$$a_n = 1 + \frac{1}{2^n}\sum_{k=0}^{n} \binom nk (a_k + a_{n-k}).$$

Lean: no statement in the project (not yet stated).

*Proof.* For $n \ge 2$ the root is an internal node, since the empty word is a prefix of all the strings. The first bits of the strings are independent and fair, so the number $k$ of strings that begin with $0$ has the probability $\binom nk 2^{-n}$. Given $k$, the remaining bits of the $k$ strings that begin with $0$ are independent fair bits, as are those of the other $n - k$ strings, and the two groups are independent. The internal nodes below the root are the internal nodes of the tries of the two groups, with the first bit removed. So $\mathrm{E}[A_n \mid k] = 1 + a_k + a_{n-k}$. Averaging over $k$ gives the recurrence. $\square$

**Example P4.8.90 (the value for three strings).** In the recurrence for $n = 3$ the terms $k = 0$ and $k = 3$ each contain $a_3$, and $a_0 = a_1 = 0$, so $a_3 = 1 + \frac18\bigl(2a_3 + 3a_2 + 3a_2\bigr) = 1 + \frac{a_3}{4} + \frac{12}{8}$. So $\frac34 a_3 = \frac52$ and $a_3 = \frac{10}{3}$.

**Example P4.8.91 (four strings).** For $n = 4$ the terms $k = 0$ and $k = 4$ each contain $a_4$, and the terms $k = 1, 2, 3$ are $\binom41 (a_1 + a_3) = 4a_3$, $\binom42(a_2 + a_2) = 24$ and $\binom43(a_3 + a_1) = 4a_3$. So $16 a_4 = 16 + 2a_4 + 8a_3 + 24 = 40 + 2a_4 + \frac{80}{3}$, which gives $14 a_4 = \frac{200}{3}$ and $a_4 = \frac{100}{21}$.

The recurrence mixes all smaller values, and a different count solves it directly: count the internal nodes by their level.

**Theorem P4.8.92 (the sum over the levels).** For $n \ge 2$,
$$a_n = \sum_{l \ge 0} 2^l \Bigl(1 - (1 - 2^{-l})^n - n\,2^{-l}(1 - 2^{-l})^{n-1}\Bigr).$$

Lean: no statement in the project (not yet stated).

*Proof.* The internal nodes at depth $l$ correspond to the words $w$ of length $l$ that are a prefix of at least two of the $n$ strings. There are $2^l$ such words. For a fixed word $w$, each string begins with $w$ with probability $2^{-l}$, independently, so the number of strings that begin with $w$ is binomial with the parameters $n$ and $p = 2^{-l}$, and it is at least two with probability $1 - (1-p)^n - np(1-p)^{n-1}$. By linearity of expectation, the mean number of internal nodes at depth $l$ is $2^l$ times this. Summing over $l$, which is allowed for non-negative terms, gives the claim. $\square$

**Example P4.8.93 (two strings).** For $n = 2$ the level term is $2^l \cdot 4^{-l} = 2^{-l}$, since both strings begin with $w$ with probability $4^{-l}$. The sum is $\sum_{l \ge 0} 2^{-l} = 2$, the mean of $1 + G$.

**Example P4.8.94 (three strings).** For $n = 3$ the level term is $2^l(3p^2 - 2p^3)$ with $p = 2^{-l}$, because $1 - (1-p)^3 - 3p(1-p)^2 = 3p^2 - 2p^3$. The sum is $3\sum 2^{-l} - 2\sum 4^{-l} = 6 - \frac83 = \frac{10}3$, the value of the recurrence.

The sum has an exact form as a finite alternating sum.

**Theorem P4.8.95 (the closed form).** For $n \ge 2$,
$$a_n = \sum_{k=2}^{n} (-1)^k (k-1)\binom nk \frac{2^{k-1}}{2^{k-1} - 1}.$$

Lean: no statement in the project (not yet stated).

*Proof.* For $0 \le p < 1$ and $n \ge 2$ the identity $1 - (1-p)^n - np(1-p)^{n-1} = \sum_{k=2}^n (-1)^k (k-1)\binom nk p^k$ holds. To see it, expand $(1-p)^n = \sum_k (-1)^k \binom nk p^k$. Differentiating this gives $-n(1-p)^{n-1} = \sum_k (-1)^k k \binom nk p^{k-1}$, so $np(1-p)^{n-1} = -\sum_k (-1)^k k\binom nk p^k$. Then
$$1 - (1-p)^n - np(1-p)^{n-1} = 1 + \sum_{k=0}^n (-1)^k (k-1)\binom nk p^k.$$
The term $k = 0$ is $-1$, which cancels the $1$, and the term $k = 1$ is $0$. This is the identity. Put $p = 2^{-l}$, multiply by $2^l$ and sum over $l$. Since the sum over $k$ is finite, it can be taken outside, and $\sum_{l \ge 0} 2^l 2^{-lk} = \sum_{l \ge 0} 2^{-l(k-1)} = \frac{1}{1 - 2^{-(k-1)}} = \frac{2^{k-1}}{2^{k-1}-1}$ for $k \ge 2$. $\square$

**Example P4.8.96 (small values).** The closed form gives $a_2 = 2$. For $n = 3$ it gives $3 \cdot 2 - 2 \cdot \frac43 = \frac{10}{3}$. For $n = 4$ it gives $6 \cdot 2 - 8 \cdot \frac{4}{3} + 3 \cdot \frac87 = 12 - \frac{32}3 + \frac{24}7 = \frac{100}{21}$. The next values are $a_5 = \frac{652}{105}$ and $a_6 = \frac{24922}{3255}$.

**Example P4.8.97 (cancellation).** The terms of the alternating sum are large, of the order $\binom nk$, while $a_n$ is of order $n$. For $n = 40$ the term for $k = 20$ is more than $10^{11}$ in size, so the formula needs exact arithmetic, and for large $n$ the sum over the levels is the practical form.

The number of internal nodes has a linear order that follows from two short bounds.

**Theorem P4.8.98 (linear order).** For $n \ge 2$, every trie of $n$ strings has at least $n - 1$ internal nodes, and the random trie has $n - 1 \le a_n < \frac92 n$.

Lean: no statement in the project (not yet stated).

*Proof.* Call an internal node splitting if both of its child positions are nonempty, that is leaves or internal nodes, and unary if one of them is absent. A node of the trie is a prefix that is shared, and the strings of the node are those that begin with it. A splitting node divides its strings into two nonempty groups. Each string is the leaf of exactly one position, so there are $n$ leaves. In the tree formed by the splitting nodes and the leaves, with the unary nodes contracted, every internal node has exactly two children, and such a tree with $n$ leaves has exactly $n - 1$ internal nodes. So the trie has $n - 1$ splitting nodes, and $A = (n - 1) + U$ with $U \ge 0$ the number of unary nodes. This gives $A_n \ge n - 1$.

For the upper bound, there are at most $2^l$ internal nodes at depth $l$, and the mean number is at most $2^l \binom n2 4^{-l}$ by the union bound over the pairs of strings, since a given word of length $l$ is a prefix of both strings of a given pair with probability $4^{-l}$. Let $L$ be the integer with $2^{L-1} < n \le 2^L$. Then
$$a_n \le \sum_{l=0}^{L} 2^l + \sum_{l > L}\binom n2 2^{-l} < 2^{L+1} + \frac{n^2}{2}\,2^{-L} < 4n + \frac n2.$$
In the first sum $2^{L+1} < 4n$ because $2^{L-1} < n$, and in the second $\sum_{l > L} 2^{-l} = 2^{-L}$ and $n^2 2^{-L} \le n$ because $n \le 2^L$. $\square$

**Example P4.8.99 (a sample).** For $n = 10$ the bounds are $9 \le a_{10} < 45$, and the mean is $13.43$. For $n = 100$ it is $99 \le a_{100} < 450$, and $a_{100} = 143.27$.

The true order is $\frac{n}{\ln 2}$. The theory of Mellin transforms, in `SeFl13` Chapter 8 and in TAOCP Section 6.3, gives $a_n = \frac{n}{\ln 2} + n\,\delta(\log_2 n) - 1 + o(1)$, where $\delta$ is a periodic function of period $1$ whose values are tiny. This is not proved here. The exact means are $a_{10} = 13.4266$, $a_{100} = 143.269$ and $a_{1000} = 1441.70$, and the differences $a_n - \frac{n}{\ln 2}$ are $-1.0004$, $-1.0002$, $-0.9989$ and $-0.9946$ for $n = 10, 100, 1000, 10000$.

The depth of a leaf has a mean that is easier to find, and it is a good example of a mean that can be bounded to within an additive constant.

**Theorem P4.8.100 (the depth of a leaf).** For $n \ge 2$ the leaf of a given string has the mean depth
$$\mathrm{E}[D_n] = \sum_{l \ge 0}\Bigl(1 - (1 - 2^{-l})^{n-1}\Bigr), \qquad \log_2(n-1) - 0.53 < \mathrm{E}[D_n] \le \log_2(n-1) + 3.$$

Lean: no statement in the project (not yet stated).

*Proof.* The leaf of the first string has depth equal to the number of internal nodes on its path, which is the number of $l \ge 0$ for which the prefix of length $l$ of the first string is also a prefix of another string. For a fixed $l$ the probability of this is $1 - (1 - 2^{-l})^{n-1}$, since each of the other $n - 1$ strings agrees with the first one in $l$ bits with probability $2^{-l}$, independently. The sum of the indicators over $l$ gives the formula for the mean.

Put $m = n - 1 \ge 1$. Since $1 - (1-p)^m \le \min(1, mp)$, with $L = \lceil \log_2 m \rceil$,
$$\mathrm{E}[D_n] \le \sum_{l < L} 1 + \sum_{l \ge L} m2^{-l} = L + m 2^{1-L} \le \log_2 m + 1 + 2,$$
since $L < \log_2 m + 1$ and $m 2^{-L} \le 1$.

For the lower bound, $1 - p \le e^{-p}$ gives $1 - (1-p)^m \ge 1 - e^{-mp}$. Let $L' = \lfloor \log_2 m \rfloor$. For $0 \le l \le L'$ and $j = L' - l$ the bound $m 2^{-l} \ge 2^{L'-l} = 2^j$ holds, so each term is at least $1 - e^{-2^j}$. Hence
$$\mathrm{E}[D_n] \ge \sum_{j=0}^{L'} \bigl(1 - e^{-2^j}\bigr) \ge (L' + 1) - \sum_{j \ge 0} e^{-2^j}.$$
The last sum is $e^{-1} + e^{-2} + e^{-4} + e^{-8} + \cdots < 0.5219$. Since $L' + 1 > \log_2 m$, the mean exceeds $\log_2 m - 0.53$. $\square$

**Example P4.8.101 (two and three strings).** For $n = 2$ the formula gives $\sum 2^{-l} = 2$, and the bounds read $-0.53 < 2 \le 3$. For $n = 3$ it gives $\sum (2 \cdot 2^{-l} - 4^{-l}) = 4 - \frac43 = \frac83$, and the bounds are $0.47 < \frac83 \le 4$.

**Example P4.8.102 (a thousand strings).** For $n = 1000$ the exact mean is $\mathrm{E}[D_{1000}] = 11.30$, and the bounds are $9.43 < 11.30 \le 12.96$, since $\log_2 999 = 9.9640$.

The height has a tail bound from the union bound over pairs of strings.

**Theorem P4.8.103 (the height).** For $n \ge 2$ and every integer $l \ge 0$, $\Pr(H_n \ge l + 1) \le \binom n2 2^{-l}$. Also $\mathrm{E}[H_n] < 2\log_2 n + 2$.

Lean: no statement in the project (not yet stated).

*Proof.* A path with $l + 1$ internal nodes means that some word of length $l$ is a prefix of at least two strings, and then some pair $i < j$ of strings shares its first $l$ bits. A given pair does so with probability $2^{-l}$. The union bound over the $\binom n2$ pairs gives the tail bound. For the mean, $\mathrm{E}[H_n] = \sum_{j \ge 1} \Pr(H_n \ge j) = \sum_{l \ge 0} \Pr(H_n \ge l+1)$. Take $L = \lceil 2 \log_2 n - 1\rceil$, so that $2^L \ge \frac{n^2}{2} \ge \binom n2$. Bound the terms with $l < L$ by $1$ and the others by the tail bound:
$$\mathrm{E}[H_n] \le L + \sum_{l \ge L}\binom n2 2^{-l} = L + 2\binom n2 2^{-L} \le L + 2 < 2 \log_2 n + 2. \qquad \square$$

**Example P4.8.104 (a thousand strings).** For $n = 1000$ and $l = 40$ the bound is $\binom{1000}{2} 2^{-40} = 499500 \cdot 2^{-40} \approx 4.54 \cdot 10^{-7}$. So the probability that some path has more than $40$ internal nodes is less than $4.6 \cdot 10^{-7}$, while the mean height is less than $2\log_2 1000 + 2 < 21.93$.

**Example P4.8.105 (a small case).** For $n = 2$ the height is $1 + G$, $\Pr(H_2 \ge l + 1) = 2^{-l}$, and the bound $\binom22 2^{-l}$ is an equality.

The bound of the theorem has the right leading term. Pittel proved in 1985 that $\frac{H_n}{\log_2 n} \to 2$ in probability, so the height is about twice the depth of a typical leaf. This is quoted here without proof.

Two variants of the trie use the same model of random strings. The first removes the unary nodes, which carry no information, since a search that reaches one goes on to its only nonempty child.

**Definition P4.8.106 (Patricia tree).** The *Patricia tree* of a finite set $S$ of distinct infinite binary strings is the trie of $S$ in which every unary node is removed and replaced by the subtree of its only nonempty child position. Each remaining internal node keeps the length $l$ of its word and tests the bit number $l + 1$ of a string that is searched. The depth of a leaf in the Patricia tree is the number of internal nodes on the path from the root to it.

By the proof of the theorem on the linear order, a Patricia tree of $n \ge 1$ strings has exactly $n - 1$ internal nodes, all of them splitting, and $n$ leaves. So its size is not random, and the question is the depth of its leaves.

**Example P4.8.107 (four strings).** In the trie of the strings that begin $0010$, $0011$, $0100$ and $1100$, the root and the nodes of $0$ and $001$ are splitting, and the node of $00$ is unary, because no string begins with $000$. The Patricia tree has the three internal nodes of the empty word, $0$ and $001$. The leaves of $1100$, $0100$, $0010$ and $0011$ have the depths $1, 2, 3, 3$ in the Patricia tree and $1, 2, 4, 4$ in the trie.

**Example P4.8.108 (two strings).** For two strings the Patricia tree is a root with two leaves, whatever the length $G$ of the common prefix. The trie has $1 + G$ internal nodes, all unary except the last.

**Theorem P4.8.109 (the depth of a leaf in a Patricia tree).** For $n \ge 2$ the leaf of a given string in the Patricia tree of $n$ random strings has the mean depth
$$\sum_{l \ge 1}\Bigl(1 - (1 - 2^{-l})^{n-1}\Bigr) = \mathrm{E}[D_n] - 1.$$
So the path of a given leaf in the trie has exactly one unary node on the average, and $\log_2(n-1) - 1.53$ and $\log_2(n-1) + 2$ bound the mean depth in the Patricia tree.

Lean: no statement in the project (not yet stated).

*Proof.* The idea is to say which nodes on the path of the given string $x$ are splitting. The node of the prefix $w$ of length $l$ of $x$ is an internal node when another string begins with $w$. It is splitting when, in addition, some string that begins with $w$ continues with the other bit than $x$, and this string agrees with $x$ in exactly $l$ bits. So the depth of the leaf of $x$ in the Patricia tree is the number of $l \ge 0$ for which some other string agrees with $x$ in exactly $l$ bits. A given other string agrees with $x$ in exactly $l$ bits with probability $2^{-l-1}$, and the other $n - 1$ strings are independent, so the probability that at least one does is $1 - (1 - 2^{-l-1})^{n-1}$. The sum of the indicators over $l \ge 0$ gives the mean $\sum_{l \ge 0}\bigl(1 - (1 - 2^{-l-1})^{n-1}\bigr)$, which is the sum of the theorem with $l + 1$ in place of $l$. The sum for $\mathrm{E}[D_n]$ in the theorem on the depth of a leaf has the same terms and in addition the term $l = 0$, which is $1$. The bounds follow from the bounds of that theorem. $\square$

**Example P4.8.110 (small values).** For $n = 2$ the mean depth is $1$, since both leaves are children of the root. For $n = 3$ it is $\frac83 - 1 = \frac53$. Indeed the Patricia tree of three strings always has a root with a leaf on one side and a node with two leaves on the other, so the depths are $1, 2, 2$, and by symmetry a given leaf has the mean depth $\frac53$. For $n = 4, 5, 6$ the mean depths are $\frac{15}{7}$, $\frac{263}{105}$ and $\frac{1819}{651}$, and a computation of the total depth of the leaves by the recurrence over the first bit gives the same values.

The second variant stores the strings in the nodes, like a binary search tree, and branches on the bits, like a trie.

**Definition P4.8.111 (digital search tree).** Let $x_1, x_2, \dots, x_n$ be distinct infinite binary strings. The *digital search tree* of the sequence stores one string in each node. The first string is the root. Each later string starts at the root, and at a node of depth $d$ it goes to the left child if its bit number $d + 1$ is $0$ and to the right child if it is $1$. It is stored in the first empty position that it reaches. A *random digital search tree* of size $n$ is the tree of $n$ strings drawn independently with independent fair bits, in the order in which they are drawn. Let $L_n$ be the mean of its internal path length, the sum of the depths of the $n$ nodes.

**Example P4.8.112 (two orders of the four strings).** Insert the strings that begin $0010$, $0011$, $0100$, $1100$ in this order. The first is the root. The second has first bit $0$ and goes to the empty left child, at depth $1$. The third has first bit $0$ and second bit $1$, so it passes the second string and goes to its right child, at depth $2$. The fourth has first bit $1$ and goes to the right child of the root, at depth $1$. The internal path length is $0 + 1 + 2 + 1 = 4$.

**Example P4.8.113 (the reverse order).** Insert the same strings in the order $1100$, $0100$, $0010$, $0011$. The second goes to the left of the root at depth $1$, the third has the bits $0, 0$ and goes to the left of the second at depth $2$, and the fourth has the bits $0, 0, 1$ and goes to the right of the third at depth $3$. The internal path length is $6$. Unlike the trie, the digital search tree depends on the order of insertion.

**Theorem P4.8.114 (the path length of a digital search tree).** Let $Q_m = \prod_{j=1}^m (1 - 2^{-j})$, with $Q_0 = 1$. Then $L_0 = 0$,
$$L_{m+1} = m + \frac{1}{2^m}\sum_{k=0}^m \binom mk (L_k + L_{m-k}) \quad (m \ge 0), \qquad L_n = \sum_{k=2}^n (-1)^k \binom nk Q_{k-2}.$$

Lean: no statement in the project (not yet stated).

*Proof.* The idea is to get the recurrence from the root, as for the trie, and to solve it with the exponential generating function, where the binomial sum becomes a product. The first string is the root, and the other $m$ strings go to the left or to the right by their first bit. The number $k$ of them that go to the left has the probability $\binom mk 2^{-m}$. Given $k$, the left subtree is the digital search tree of the $k$ strings that begin with $0$, in their order and with the first bit removed. Their remaining bits are independent fair bits, so it is a random digital search tree of size $k$, and the same holds on the right. Each of the $m$ strings below the root is one level deeper in the whole tree than in its subtree, so the mean path length given $k$ is $m + L_k + L_{m-k}$. Averaging over $k$ gives the recurrence.

Let $L(z) = \sum_{n \ge 0} L_n \frac{z^n}{n!}$. Multiply the recurrence by $\frac{z^m}{m!}$ and add over $m \ge 0$. The left side gives the derivative $L'(z)$. The term $m$ gives $\sum_m m \frac{z^m}{m!} = z e^z$. The binomial sum is a product of exponential series, as in P3 Chapter 4: $\sum_m \frac{z^m}{2^m m!}\sum_k \binom mk L_k = e^{z/2} L(z/2)$, and the terms with $L_{m-k}$ give the same. So
$$L'(z) = z e^z + 2 e^{z/2} L(z/2).$$
Write $L(z) = e^z M(z)$ with $M(z) = \sum_k \mu_k \frac{z^k}{k!}$, which means $L_n = \sum_k \binom nk \mu_k$. Then $L' = e^z(M + M')$ and $2e^{z/2}L(z/2) = 2e^z M(z/2)$, so
$$M'(z) + M(z) = z + 2M(z/2).$$
The coefficient of $\frac{z^k}{k!}$ gives $\mu_{k+1} + \mu_k = [k = 1] + 2^{1-k}\mu_k$. With $\mu_0 = L_0 = 0$ this gives $\mu_1 = \mu_0 = 0$ for $k = 0$, then $\mu_2 = 1$ for $k = 1$, and $\mu_{k+1} = -(1 - 2^{1-k})\mu_k$ for $k \ge 2$. By induction $\mu_k = (-1)^k Q_{k-2}$ for $k \ge 2$, since $-(1 - 2^{-(k-1)}) (-1)^k Q_{k-2} = (-1)^{k+1} Q_{k-1}$. So $L_n = \sum_{k=2}^n \binom nk (-1)^k Q_{k-2}$. $\square$

**Example P4.8.115 (small values).** For $n = 3$ the two strings after the root go to opposite sides with probability $\frac12$, with the path length $2$, and to the same side with probability $\frac12$, with the path length $3$. So $L_3 = \frac52$. The closed form gives $3 Q_0 - Q_1 = 3 - \frac12 = \frac52$, and for $n = 4$ it gives $6 - 4 \cdot \frac12 + \frac12 \cdot \frac34 = \frac{35}{8}$. The next values are $L_5 = \frac{419}{64}$ and $L_6 = \frac{9179}{1024}$.

**Example P4.8.116 (a thousand strings).** The recurrence gives $L_{1000} \approx 8260.11$, a mean depth of a node of $8.26$, against $11.30$ for the mean depth of a leaf of the trie and $10.99$ for a node of the random binary search tree.

The sharp forms of these means are quoted here without proof. With $\alpha = \sum_{k \ge 1} \frac{1}{2^k - 1} = 1.60670\ldots$, the mean depth of a node of the random digital search tree is
$$\frac{L_n}{n} = \log_2 n + \frac{\gamma - 1}{\ln 2} + \frac12 - \alpha + \delta_1(\log_2 n) + O\Bigl(\frac{\log n}{n}\Bigr),$$
and the mean depth of a leaf of the random trie is $\mathrm{E}[D_n] = \log_2 n + \frac{\gamma}{\ln 2} + \frac12 + \delta_2(\log_2 n) + o(1)$, where $\delta_1$ and $\delta_2$ are periodic functions of period $1$ with tiny values. The constants are $-1.71664$ and $1.33275$. For $n = 1000$ the exact values give $\frac{L_n}{n} - \log_2 n = -1.7057$ and $\mathrm{E}[D_n] - \log_2 n = 1.3320$. The proofs turn the alternating sums into complex integrals and use the Mellin transform, the method of P5 Chapters 11 and 12, and TAOCP Section 6.3 treats both trees in this way.

### Proof

The proofs share one idea. A property of the trie at depth $l$ is a property of a binary word $w$ of length $l$, and the strings are independent, so the number of strings that begin with $w$ is binomial. Everything is then a sum over the levels $l$ of $2^l$ times a binomial probability. The alternating form comes from expanding the binomial probability in powers of $p = 2^{-l}$, after which each power sums as a geometric series. The bounds come from replacing the probability by its union bound $\min(1, \cdot)$ for the levels above $\log_2 n$ and below $\log_2 n$ separately. The digital search tree does not fit this pattern, since the depth of a string depends on the order of insertion. Its mean is found from the recurrence at the root, as in Section 8.2, but the binomial split makes the exponential generating function the natural tool, and the factor $e^z$ that it carries reduces the equation to a first-order recurrence for the coefficients of $e^{-z}L(z)$.

### Examples

**Example P4.8.117 (a sorted view).** The $n$ strings, read as the binary expansions of $n$ independent uniform numbers in $[0,1)$, are in sorted order along the leaves of the trie from left to right. A trie is therefore a way to store the keys in sorted order without comparing them.

**Example P4.8.118 (comparison with the search tree).** A random binary search tree on $1000$ keys has the mean depth of a node $10.99$, about $1.39 \log_2 n$ to the first order, since $2 \ln n = 1.39 \log_2 n$. The random trie on $1000$ strings has the mean leaf depth $11.30$, which is $\log_2 n$ to the first order, and the height is at most $40$ except with a probability less than $4.6\cdot 10^{-7}$. The two depths are close at this size, but the leading constants differ, $2 \ln 2 = 1.39$ against $1$, so the trie is the shallower structure for large $n$.

### Exercises

Exercise 1 builds a trie by hand, and its unary node is the one that the Patricia tree removes. In Exercise 2 the recurrence contains the unknown on both sides, so solve for it before comparing with the closed form. Exercise 3 needs the mean and the second moment of a geometric law, which come from differentiating a geometric series. Exercise 4 is the tail bound of the height theorem solved for $l$. Exercise 5 expands the sum for the depth of a leaf in powers of $2^{-l}$, the step of the closed form for $a_n$. Exercise 6 counts the splitting nodes by contracting the unary ones. Exercise 7 checks the recurrence of the digital search tree against a list of the cases, and the cases are decided by the first few bits of the strings.

1. [10] Draw the trie of the four strings of the first example. Give its internal nodes, the depth of each leaf, and the number of unary nodes.
2. [M15] Find $a_3$ from the recurrence and from the closed form, and then $a_4$ from the closed form, and check that $a_4$ satisfies the recurrence.
3. [M20] Show that for two strings $A_2 = 1 + G$ with $\Pr(G = j) = 2^{-j-1}$ for $j \ge 0$, and find the mean and the variance of $A_2$.
4. [M20] Use the height theorem to find a number $l$ such that a random trie of $n = 10^6$ strings has $H_n \le l$ with probability at least $0.999$.
5. [M22] Prove that for $n \ge 2$ the mean depth of a leaf is $\mathrm{E}[D_n] = \sum_{k=1}^{n-1} (-1)^{k+1}\binom{n-1}{k}\frac{2^k}{2^k - 1}$, and compute $\mathrm{E}[D_4]$.
6. [M22] Prove that the number of unary nodes is $U_n = A_n - (n-1)$, as in the proof of the theorem on the linear order, and find $\mathrm{E}[U_n]$ for $n = 2, 3, 4$.
7. [M20] Find $L_4 = \frac{35}{8}$ for the random digital search tree directly: condition on the number of the last three strings whose first bit is $0$, and use $L_0, \dots, L_3$. Then find the probability that the tree of four strings is a path.

### Lean

The project defines the trie of a prefix-free set of words as `TAOCP.S6_3.Trie` and the digital search tree of binary words as `TAOCP.S6_3.Dst`, with their insertion and search, and proves that a search finds exactly the words that were inserted (`TAOCP.S6_3.Trie.search_ofList`, `TAOCP.S6_3.Dst.search_ofList`) and that words of at most $n$ letters give a trie of depth at most $n$ and a digital search tree with at most $n + 1$ levels (`TAOCP.S6_3.Trie.depth_le`, `TAOCP.S6_3.Dst.height_le`). It has no random strings, so none of the means of this section is stated. Mathlib has the binomial theorem and the derivative of a polynomial that the closed form uses, and the geometric series, but no statement of the alternating sum for the number of internal nodes.

### Notes and history

Tries were introduced by de la Briandais in 1959 and named by Fredkin in 1960. The analysis of their mean size by the prefix sum and the alternating sum is in TAOCP Volume 3, Section 6.3, where the oscillation of $\frac{a_n}{n}$ is also found, and the Mellin transform method is the subject of `SeFl13` Chapter 8 and of Flajolet and Sedgewick's papers on digital trees. The depth of a leaf and the height are also treated by Pittel (1985), who showed that the height is $2\log_2 n$ to the first order. The Patricia tree was introduced by Morrison in 1968, and the digital search tree by Coffman and Eve in 1970. The exact mean path length of the digital search tree was found by Konheim and Newman in 1973, and its asymptotic form, with the constant $\alpha$, is in TAOCP Section 6.3. The text follows `SeFl13` and TAOCP 6.3 in outline, with its own proofs and examples.
