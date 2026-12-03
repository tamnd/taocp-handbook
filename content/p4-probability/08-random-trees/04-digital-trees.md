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

A binary search tree compares keys with each other. A digital tree looks at the bits of the keys instead. The trie of a set of binary strings sends each string left or right by its first bit, then splits each part by the second bit, and goes on until every part has at most one string. Its shape depends only on the set of strings and not on any order of insertion, so the randomness comes from the strings themselves. This section gives the model, a recurrence for the mean number of branching nodes, and an exact formula for it as a sum over the levels, an alternating sum in closed form, and the depth of a leaf and the height with explicit bounds. The sharp asymptotics need complex analysis and are quoted with the numbers they predict.

**Definition P4.8.83 (trie of a set of strings).** Let $S$ be a finite set of infinite binary strings, no two equal. The trie of $S$ has an internal node for each finite binary word $w$ that is a prefix of at least two strings of $S$. The node of the empty word is the root. The children of the node of $w$ are in the positions $w0$ and $w1$. A position is a leaf if exactly one string of $S$ begins with the word of the position, and it is absent if no string does. The depth of a node is the length of its word. The leaf of a string $x$ is the position of the shortest prefix of $x$ that is not a prefix of another string of $S$.

**Example P4.8.84 (four strings).** Let $S$ contain the strings that begin $0010$, $0011$, $0100$ and $1100$. The words that are prefixes of at least two strings are the empty word, $0$, $00$ and $001$. So the trie has four internal nodes. The strings $0010$ and $0011$ are separated at the node of $001$, the string $0100$ at the node of $0$, and the string $1100$ at the root.

**Example P4.8.85 (two strings).** For $S = \{0110\ldots, 0101\ldots\}$ the common prefix is $01$, so the internal nodes are the words $\varnothing$, $0$ and $01$, and the two strings are leaves at depth $3$, the children $010$ and $011$ of the node of $01$.

**Definition P4.8.86 (random trie).** A random trie of size $n$ is the trie of $n$ strings that are drawn independently, each with independent fair bits. Two drawn strings are equal with probability $0$, so almost surely the strings are distinct. Let $A_n$ be the number of internal nodes, and $a_n = \mathrm{E}[A_n]$, with $a_0 = a_1 = 0$. Let $D_n$ be the depth of the leaf of the first string, the number of internal nodes on the path from the root to it, and let $H_n$ be the largest number of internal nodes on a path from the root, which is $0$ for $n \le 1$.

**Example P4.8.87 (n = 2).** The two strings agree in their first $j$ bits and differ at the next one with probability $2^{-j-1}$, and then the trie has $j + 1$ internal nodes. So $A_2 = D_2 = H_2 = 1 + G$ with $\Pr(G = j) = 2^{-j-1}$, and $G$ has the mean $1$. Thus $a_2 = 2$.

**Example P4.8.88 (n = 3).** The three strings split at the root into $k$ and $3 - k$ strings, with the probabilities $\frac18, \frac38, \frac38, \frac18$ for $k = 0, 1, 2, 3$. The cases $k = 1$ and $k = 2$ leave a pair, which has the mean $a_2 = 2$ more nodes. The cases $k = 0$ and $k = 3$ leave the same problem again. This gives the recurrence below with $a_3 = \frac{10}{3}$.

**Theorem P4.8.89 (the recurrence).** For $n \ge 2$,
$$a_n = 1 + \frac{1}{2^n}\sum_{k=0}^{n} \binom nk (a_k + a_{n-k}).$$

Node: none · Lean: not yet stated

*Proof.* For $n \ge 2$ the root is an internal node, since the empty word is a prefix of all the strings. The first bits of the strings are independent and fair, so the number $k$ of strings that begin with $0$ has the probability $\binom nk 2^{-n}$. Given $k$, the remaining bits of the $k$ strings that begin with $0$ are independent fair bits, as are those of the other $n - k$ strings, and the two groups are independent. The internal nodes below the root are the internal nodes of the tries of the two groups, with the first bit removed. So $\mathrm{E}[A_n \mid k] = 1 + a_k + a_{n-k}$. Averaging over $k$ gives the recurrence. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.8.90 (the value for three strings).** In the recurrence for $n = 3$ the terms $k = 0$ and $k = 3$ each contain $a_3$, and $a_0 = a_1 = 0$, so $a_3 = 1 + \frac18\bigl(2a_3 + 3a_2 + 3a_2\bigr) = 1 + \frac{a_3}{4} + \frac{12}{8}$. So $\frac34 a_3 = \frac52$ and $a_3 = \frac{10}{3}$.

**Example P4.8.91 (four strings).** For $n = 4$ the terms $k = 0$ and $k = 4$ each contain $a_4$, and the terms $k = 1, 2, 3$ are $\binom41 (a_1 + a_3) = 4a_3$, $\binom42(a_2 + a_2) = 24$ and $\binom43(a_3 + a_1) = 4a_3$. So $16 a_4 = 16 + 2a_4 + 8a_3 + 24 = 40 + 2a_4 + \frac{80}{3}$, which gives $14 a_4 = \frac{200}{3}$ and $a_4 = \frac{100}{21}$.

The recurrence mixes all smaller values, and a different count solves it directly: count the internal nodes by their level.

**Theorem P4.8.92 (the sum over the levels).** For $n \ge 2$,
$$a_n = \sum_{l \ge 0} 2^l \Bigl(1 - (1 - 2^{-l})^n - n\,2^{-l}(1 - 2^{-l})^{n-1}\Bigr).$$

Node: none · Lean: not yet stated

*Proof.* The internal nodes at depth $l$ correspond to the words $w$ of length $l$ that are a prefix of at least two of the $n$ strings. There are $2^l$ such words. For a fixed word $w$, each string begins with $w$ with probability $2^{-l}$, independently, so the number of strings that begin with $w$ is binomial with the parameters $n$ and $p = 2^{-l}$, and it is at least two with probability $1 - (1-p)^n - np(1-p)^{n-1}$. By linearity of expectation, the mean number of internal nodes at depth $l$ is $2^l$ times this. Summing over $l$, which is allowed for non-negative terms, gives the claim. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.8.93 (two strings).** For $n = 2$ the level term is $2^l \cdot 4^{-l} = 2^{-l}$, since both strings begin with $w$ with probability $4^{-l}$. The sum is $\sum_{l \ge 0} 2^{-l} = 2$, the mean of $1 + G$.

**Example P4.8.94 (three strings).** For $n = 3$ the level term is $2^l(3p^2 - 2p^3)$ with $p = 2^{-l}$, because $1 - (1-p)^3 - 3p(1-p)^2 = 3p^2 - 2p^3$. The sum is $3\sum 2^{-l} - 2\sum 4^{-l} = 6 - \frac83 = \frac{10}3$, the value of the recurrence.

The sum has an exact form as a finite alternating sum.

**Theorem P4.8.95 (the closed form).** For $n \ge 2$,
$$a_n = \sum_{k=2}^{n} (-1)^k (k-1)\binom nk \frac{2^{k-1}}{2^{k-1} - 1}.$$

Node: none · Lean: not yet stated

*Proof.* For $0 \le p < 1$ and $n \ge 2$ the identity $1 - (1-p)^n - np(1-p)^{n-1} = \sum_{k=2}^n (-1)^k (k-1)\binom nk p^k$ holds. To see it, expand $(1-p)^n = \sum_k (-1)^k \binom nk p^k$. Differentiating this gives $-n(1-p)^{n-1} = \sum_k (-1)^k k \binom nk p^{k-1}$, so $np(1-p)^{n-1} = -\sum_k (-1)^k k\binom nk p^k$. Then
$$1 - (1-p)^n - np(1-p)^{n-1} = 1 + \sum_{k=0}^n (-1)^k (k-1)\binom nk p^k.$$
The term $k = 0$ is $-1$, which cancels the $1$, and the term $k = 1$ is $0$. This is the identity. Put $p = 2^{-l}$, multiply by $2^l$ and sum over $l$. Since the sum over $k$ is finite, it can be taken outside, and $\sum_{l \ge 0} 2^l 2^{-lk} = \sum_{l \ge 0} 2^{-l(k-1)} = \frac{1}{1 - 2^{-(k-1)}} = \frac{2^{k-1}}{2^{k-1}-1}$ for $k \ge 2$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.8.96 (small values).** The closed form gives $a_2 = 2$. For $n = 3$ it gives $3 \cdot 2 - 2 \cdot \frac43 = \frac{10}{3}$. For $n = 4$ it gives $6 \cdot 2 - 8 \cdot \frac{4}{3} + 3 \cdot \frac87 = 12 - \frac{32}3 + \frac{24}7 = \frac{100}{21}$. The next values are $a_5 = \frac{652}{105}$ and $a_6 = \frac{24922}{3255}$.

**Example P4.8.97 (cancellation).** The terms of the alternating sum are large, of the order $\binom nk$, while $a_n$ is of order $n$. For $n = 40$ the term for $k = 20$ is more than $10^{11}$ in size, so the formula needs exact arithmetic, and for large $n$ the sum over the levels is the practical form.

The number of internal nodes has a linear order that follows from two short bounds.

**Theorem P4.8.98 (linear order).** For $n \ge 2$, every trie of $n$ strings has at least $n - 1$ internal nodes, and the random trie has $n - 1 \le a_n < \frac92 n$.

Node: none · Lean: not yet stated

*Proof.* Call an internal node splitting if both of its child positions are nonempty, that is leaves or internal nodes, and unary if one of them is absent. A node of the trie is a prefix that is shared, and the strings of the node are those that begin with it. A splitting node divides its strings into two nonempty groups. Each string is the leaf of exactly one position, so there are $n$ leaves. In the tree formed by the splitting nodes and the leaves, with the unary nodes contracted, every internal node has exactly two children, and such a tree with $n$ leaves has exactly $n - 1$ internal nodes. So the trie has $n - 1$ splitting nodes, and $A = (n - 1) + U$ with $U \ge 0$ the number of unary nodes. This gives $A_n \ge n - 1$.

For the upper bound, there are at most $2^l$ internal nodes at depth $l$, and the mean number is at most $2^l \binom n2 4^{-l}$ by the union bound over the pairs of strings, since a given word of length $l$ is a prefix of both strings of a given pair with probability $4^{-l}$. Let $L$ be the integer with $2^{L-1} < n \le 2^L$. Then
$$a_n \le \sum_{l=0}^{L} 2^l + \sum_{l > L}\binom n2 2^{-l} < 2^{L+1} + \frac{n^2}{2}\,2^{-L} < 4n + \frac n2.$$
In the first sum $2^{L+1} < 4n$ because $2^{L-1} < n$, and in the second $\sum_{l > L} 2^{-l} = 2^{-L}$ and $n^2 2^{-L} \le n$ because $n \le 2^L$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.8.99 (a sample).** For $n = 10$ the bounds are $9 \le a_{10} < 45$, and the mean is $13.43$. For $n = 100$ it is $99 \le a_{100} < 450$, and $a_{100} = 143.27$.

The true order is $\frac{n}{\ln 2}$. The theory of Mellin transforms, in `SeFl13` Chapter 8 and in TAOCP Section 6.3, gives $a_n = \frac{n}{\ln 2} + n\,\delta(\log_2 n) - 1 + o(1)$, where $\delta$ is a periodic function of period $1$ whose values are tiny. This is not proved here. The exact means are $a_{10} = 13.4266$, $a_{100} = 143.269$ and $a_{1000} = 1441.70$, and the differences $a_n - \frac{n}{\ln 2}$ are $-1.0004$, $-1.0002$, $-0.9989$ and $-0.9946$ for $n = 10, 100, 1000, 10000$.

The depth of a leaf has a mean that is easier to find, and it is a good example of a mean that can be bounded to within an additive constant.

**Theorem P4.8.100 (the depth of a leaf).** For $n \ge 2$ the leaf of a given string has the mean depth
$$\mathrm{E}[D_n] = \sum_{l \ge 0}\Bigl(1 - (1 - 2^{-l})^{n-1}\Bigr), \qquad \log_2(n-1) - 0.53 < \mathrm{E}[D_n] \le \log_2(n-1) + 3.$$

Node: none · Lean: not yet stated

*Proof.* The leaf of the first string has depth equal to the number of internal nodes on its path, which is the number of $l \ge 0$ for which the prefix of length $l$ of the first string is also a prefix of another string. For a fixed $l$ the probability of this is $1 - (1 - 2^{-l})^{n-1}$, since each of the other $n - 1$ strings agrees with the first one in $l$ bits with probability $2^{-l}$, independently. The sum of the indicators over $l$ gives the formula for the mean.

Put $m = n - 1 \ge 1$. Since $1 - (1-p)^m \le \min(1, mp)$, with $L = \lceil \log_2 m \rceil$,
$$\mathrm{E}[D_n] \le \sum_{l < L} 1 + \sum_{l \ge L} m2^{-l} = L + m 2^{1-L} \le \log_2 m + 1 + 2,$$
since $L < \log_2 m + 1$ and $m 2^{-L} \le 1$.

For the lower bound, $1 - p \le e^{-p}$ gives $1 - (1-p)^m \ge 1 - e^{-mp}$. Let $L' = \lfloor \log_2 m \rfloor$. For $0 \le l \le L'$ and $j = L' - l$ we have $m 2^{-l} \ge 2^{L'-l} = 2^j$, so each term is at least $1 - e^{-2^j}$. Hence
$$\mathrm{E}[D_n] \ge \sum_{j=0}^{L'} \bigl(1 - e^{-2^j}\bigr) \ge (L' + 1) - \sum_{j \ge 0} e^{-2^j}.$$
The last sum is $e^{-1} + e^{-2} + e^{-4} + e^{-8} + \cdots < 0.5219$. Since $L' + 1 > \log_2 m$, the mean exceeds $\log_2 m - 0.53$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.8.101 (two and three strings).** For $n = 2$ the formula gives $\sum 2^{-l} = 2$, and the bounds read $-0.53 < 2 \le 3$. For $n = 3$ it gives $\sum (2 \cdot 2^{-l} - 4^{-l}) = 4 - \frac43 = \frac83$, and the bounds are $0.47 < \frac83 \le 4$.

**Example P4.8.102 (a thousand strings).** For $n = 1000$ the exact mean is $\mathrm{E}[D_{1000}] = 11.30$, and the bounds are $9.43 < 11.30 \le 12.96$, since $\log_2 999 = 9.9640$.

The height has a tail bound from the union bound over pairs of strings.

**Theorem P4.8.103 (the height).** For $n \ge 2$ and every integer $l \ge 0$, $\Pr(H_n \ge l + 1) \le \binom n2 2^{-l}$. Also $\mathrm{E}[H_n] < 2\log_2 n + 2$.

Node: none · Lean: not yet stated

*Proof.* A path with $l + 1$ internal nodes means that some word of length $l$ is a prefix of at least two strings, and then some pair $i < j$ of strings shares its first $l$ bits. A given pair does so with probability $2^{-l}$. The union bound over the $\binom n2$ pairs gives the tail bound. For the mean, $\mathrm{E}[H_n] = \sum_{j \ge 1} \Pr(H_n \ge j) = \sum_{l \ge 0} \Pr(H_n \ge l+1)$. Take $L = \lceil 2 \log_2 n - 1\rceil$, so that $2^L \ge \frac{n^2}{2} \ge \binom n2$. Bound the terms with $l < L$ by $1$ and the others by the tail bound:
$$\mathrm{E}[H_n] \le L + \sum_{l \ge L}\binom n2 2^{-l} = L + 2\binom n2 2^{-L} \le L + 2 < 2 \log_2 n + 2. \qquad \square$$

Lean: no statement in the project (not yet stated).

**Example P4.8.104 (a thousand strings).** For $n = 1000$ and $l = 40$ the bound is $\binom{1000}{2} 2^{-40} = 499500 \cdot 2^{-40} \approx 4.54 \cdot 10^{-7}$. So the probability that some path has more than $40$ internal nodes is less than $4.6 \cdot 10^{-7}$, while the mean height is less than $2\log_2 1000 + 2 < 21.93$.

**Example P4.8.105 (a small case).** For $n = 2$ the height is $1 + G$, $\Pr(H_2 \ge l + 1) = 2^{-l}$, and the bound $\binom22 2^{-l}$ is an equality.

### Proof

The proofs share one idea. A property of the trie at depth $l$ is a property of a binary word $w$ of length $l$, and the strings are independent, so the number of strings that begin with $w$ is binomial. Everything is then a sum over the levels $l$ of $2^l$ times a binomial probability. The alternating form comes from expanding the binomial probability in powers of $p = 2^{-l}$, after which each power sums as a geometric series. The bounds come from replacing the probability by its union bound $\min(1, \cdot)$ for the levels above $\log_2 n$ and below $\log_2 n$ separately.

### Examples

**Example P4.8.106 (a sorted view).** The $n$ strings, read as the binary expansions of $n$ independent uniform numbers in $[0,1)$, are in sorted order along the leaves of the trie from left to right. A trie is therefore a way to store the keys in sorted order without comparing them.

**Example P4.8.107 (comparison with the search tree).** A random binary search tree on $1000$ keys has the mean depth of a node $10.99$, about $1.39 \log_2 n$ to the first order, since $2 \ln n = 1.39 \log_2 n$. The random trie on $1000$ strings has the mean leaf depth $11.30$, which is $\log_2 n$ to the first order, and the height is at most $40$ except with a probability less than $4.6\cdot 10^{-7}$. The two depths are close at this size, but the leading constants differ, $2 \ln 2 = 1.39$ against $1$, so the trie is the shallower structure for large $n$.

### Exercises

Exercise 1 builds a trie. Exercises 2 and 3 use the recurrence and the distribution for small $n$. Exercise 4 uses the tail bound for the height, Exercise 5 the mean leaf depth, and Exercise 6 the one-child nodes.

1. [10] Draw the trie of the four strings of the first example. Give its internal nodes, the depth of each leaf, and the number of unary nodes.
2. [M15] Find $a_3$ from the recurrence and from the closed form, and then $a_4$ from the closed form, and check that $a_4$ satisfies the recurrence.
3. [M20] Show that for two strings $A_2 = 1 + G$ with $\Pr(G = j) = 2^{-j-1}$ for $j \ge 0$, and find the mean and the variance of $A_2$.
4. [M20] Use the height theorem to find a number $l$ such that a random trie of $n = 10^6$ strings has $H_n \le l$ with probability at least $0.999$.
5. [M22] Prove that for $n \ge 2$ the mean depth of a leaf is $\mathrm{E}[D_n] = \sum_{k=1}^{n-1} (-1)^{k+1}\binom{n-1}{k}\frac{2^k}{2^k - 1}$, and compute $\mathrm{E}[D_4]$.
6. [M22] Prove that the number of unary nodes is $U_n = A_n - (n-1)$, as in the proof of the theorem on the linear order, and find $\mathrm{E}[U_n]$ for $n = 2, 3, 4$.

### Lean

The project has no statement about tries or random strings. Mathlib has the binomial theorem and the derivative of a polynomial that the closed form uses, and the geometric series, but no statement of the alternating sum for the number of internal nodes.
### Notes and history

Tries were introduced by de la Briandais in 1959 and named by Fredkin in 1960. The analysis of their mean size by the prefix sum and the alternating sum is in TAOCP Volume 3, Section 6.3, where the oscillation of $\frac{a_n}{n}$ is also found, and the Mellin transform method is the subject of `SeFl13` Chapter 8 and of Flajolet and Sedgewick's papers on digital trees. The depth of a leaf and the height are also treated by Pittel (1985), who showed that the height is $2\log_2 n$ to the first order. The Patricia trie, which contracts the unary nodes, and the digital search tree, which stores a key in each node, are not covered here. The text follows `SeFl13` and TAOCP 6.3 in outline, with its own proofs and examples.
