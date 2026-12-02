---
title: Applications of the dictionary
sources: [GKP94, Knu97, FlSe09]
reads_with: [GKP94:7.5, GKP94:7.6]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Applications of the dictionary

### Statement

The dictionary of Section 5.2 is used in one way: describe the objects as a combination of the constructions, then replace each construction by its formula. The families below need more of the dictionary one after the other: compositions, where the description is a list of lists; words that avoid a pattern, where the description is an equation between classes that has to be found; binary strings, counted by runs and by ones; and trees, where the description refers to the class itself and the series is a solution of an equation.

Start with compositions, which Chapter 1 counted by a product of series. The description is a list of parts, each part a nonempty list of atoms; the parts may be restricted, and a variable $u$ marks their number.

**Theorem P3.5.46 (compositions).** Let $S$ be a set of positive integers. The compositions of $n$ whose parts all lie in $S$ have the series
$$\frac{1}{1 - \sum_{s \in S} z^s},$$
and with $u$ marking the number of parts, $\dfrac{1}{1 - u\sum_{s \in S}z^s}$. For $S$ equal to all positive integers the series is $\dfrac{1-z}{1-2z}$; the number of compositions of $n \ge 1$ is $2^{n-1}$, and the number with exactly $k$ parts is $\binom{n-1}{k-1}$.

Lean: no statement in the project (not yet stated).

The reading of the formula is the reading of the dictionary: a composition is a list, a part is an object of size equal to its value, and the class of parts has the series $\sum_{s \in S}z^s$. No recurrence needs to be set up to count the compositions, and the restriction on the parts changes only the inner series.

**Example P3.5.47.** Take $S = \{1, 2\}$. The series is $1/(1 - z - z^2)$, so the number of compositions of $n$ into ones and twos is the Fibonacci number $F_{n+1}$: $1, 1, 2, 3, 5, 8, 13, 21, 34$ for $n = 0, \dots, 8$. For $n = 4$ the five compositions are $1111$, $112$, $121$, $211$, $22$.

**Example P3.5.48.** Take $S$ equal to the odd positive integers. The series of the parts is $z/(1 - z^2)$ and the series of the compositions is
$$\frac{1}{1 - z/(1 - z^2)} = \frac{1 - z^2}{1 - z - z^2},$$
whose coefficients are $1, 1, 1, 2, 3, 5, 8, 13, 21$. For $n \ge 1$ the number of compositions of $n$ into odd parts is $F_n$, the same as the number of compositions of $n - 1$ into ones and twos. For $n = 5$ they are $5$, $311$, $131$, $113$, $11111$.

Words are the next family. A word over an alphabet of $m$ letters *avoids* a word $p$ if $p$ does not occur as a block of consecutive letters. The number of words of length $n$ that avoid $p$ depends on $p$ through one polynomial, which records how $p$ can overlap itself.

**Definition P3.5.49 (autocorrelation polynomial).** For a word $p = p_1p_2\cdots p_k$ let $c_i = 1$ if $p_{i+1}\cdots p_k = p_1\cdots p_{k-i}$ (the last $k - i$ letters of $p$ equal its first $k - i$ letters), for $0 \le i \le k - 1$, and $c_i = 0$ otherwise. The *autocorrelation polynomial* of $p$ is $c(z) = \sum_{i=0}^{k-1}c_iz^i$.

Lean: no statement in the project (not yet stated).

Always $c_0 = 1$, because a word equals itself. The value $c_i = 1$ means that two copies of $p$ can be laid down so that the second starts $i$ places after the first, and agree where they overlap.

**Example P3.5.50.** For $p = 1011$ over $\{0, 1\}$ the overlaps are: shift $1$ asks whether $011 = 101$ (no), shift $2$ whether $11 = 10$ (no), shift $3$ whether $1 = 1$ (yes). So $c(z) = 1 + z^3$. For $p = 1010$ shift $2$ gives $10 = 10$, and shift $1$ gives $010 \ne 101$, shift $3$ gives $0 \ne 1$, so $c(z) = 1 + z^2$.

**Example P3.5.51.** For $p = 1111$ every shift works, so $c(z) = 1 + z + z^2 + z^3$. For a word without any repeated border such as $p = 001$, $c(z) = 1$.

**Theorem P3.5.52 (forbidden pattern).** Let $p$ be a word of length $k$ over an alphabet of $m$ letters, with autocorrelation polynomial $c(z)$, and let $S(z) = \sum_n s_nz^n$, where $s_n$ is the number of words of length $n$ that avoid $p$. Then
$$S(z) = \frac{c(z)}{z^k + (1 - mz)\,c(z)}.$$

Lean: no statement in the project (not yet stated).

The proof finds two descriptions of the same class, the words that contain $p$ for the first time at their last letter. A word $w$ with an appended letter either still avoids $p$, or is a word in which $p$ occurs for the first time at the end; and a word with $p$ appended is a first occurrence with an overlap. Each description gives an equation between series, and the two equations determine $S$.

**Example P3.5.53.** For $p = 11$ over two letters, $c(z) = 1 + z$ and the denominator is $z^2 + (1 - 2z)(1 + z) = 1 - z - z^2$, so $S = (1 + z)/(1 - z - z^2)$. The coefficients are $1, 2, 3, 5, 8, 13, \dots$: the Fibonacci numbers, which count the words with no two adjacent ones.

**Example P3.5.54.** For $p = 10$, $c(z) = 1$ and the denominator is $z^2 + 1 - 2z = (1 - z)^2$, so $s_n = n + 1$. The words that avoid $10$ are the words $0^a1^b$, one for each $a$ with $0 \le a \le n$.

The patterns $1011$ and $1010$ of the last examples have the same length and the same alphabet, and give different series, because $1010$ overlaps itself at the shift $2$ and $1011$ only at the shift $3$: the counts agree up to length $5$, but $53$ words of length $6$ avoid $1010$ and only $52$ avoid $1011$. Occurrences of a pattern that overlaps itself tend to come in clusters, so for the same total number of occurrences fewer words contain one, and Exercise 10 turns this into a longer expected wait for $1010$. Exercise 5 compares two patterns of length $3$.

Binary strings come next, counted by the number of runs (maximal blocks of equal letters) and by the number of ones.

**Theorem P3.5.55 (binary strings).**

1. The number of binary words of length $n \ge 1$ with exactly $k$ runs is $2\binom{n-1}{k-1}$.
2. The number of binary words of length $n$ with no two adjacent ones and exactly $k$ ones is $\binom{n-k+1}{k}$, and the number with no two adjacent ones is the Fibonacci number $F_{n+2}$.

Lean: no statement in the project (not yet stated).

The first count is the theorem on compositions in another dress, since the lengths of the runs form a composition. The second one comes from a description of the words by blocks, with $u$ marking the ones.

**Example P3.5.56.** For $n = 4$ and $k = 2$ the words with two runs are $0001$, $0011$, $0111$, $1000$, $1100$, $1110$, and $2\binom31 = 6$. For $n = 6$ and $k = 2$ ones the words with no two adjacent ones are the choices of two non-adjacent positions of $6$, and $\binom{5}{2} = 10$.

**Example P3.5.57.** For $n = 5$ the numbers of words with no two adjacent ones are, by the number of ones, $1, 5, 6, 1$ (for $k = 0, 1, 2, 3$), and their sum is $13 = F_7$.

The last family is the trees. Two kinds are needed: binary trees, in which each node has a left and a right subtree that may be empty, and plane trees, in which each node has an ordered list of subtrees.

**Definition P3.5.58 (binary tree and plane tree).** A *binary tree* is either empty, or a root with an ordered pair of binary trees, the left and the right subtree. Its size is the number of its nodes. A *plane tree* is a root together with a list, possibly empty, of plane trees, the subtrees of the root in their order; its size is the number of its nodes.

Lean: no statement in the project (not yet stated).

**Example P3.5.59.** There are five binary trees with $3$ nodes: a left path, a right path, a root with two children, and the two shapes in which a node has a single child that itself has a child on the other side. There are five plane trees with $4$ nodes: a path; a root with three leaves; a root with two children of which the first has a child; a root with two children of which the second has a child; and a root with one child that has two leaves.

**Example P3.5.60.** A plane tree with one node is the root alone, with the empty list of subtrees. A plane tree with two nodes is the root with one child, and no other tree has size $2$, so there is one.

**Theorem P3.5.61 (trees).** Let $B(z) = \sum b_nz^n$ count the binary trees, $T(z) = \sum t_nz^n$ the plane trees, and $C(z)$ the series of the Catalan numbers.

1. $B = 1 + zB^2$, so $B = C$ and $b_n = \dfrac1{n+1}\dbinom{2n}{n}$.
2. $T = \dfrac{z}{1 - T}$, so $T = zC$ and $t_n = C_{n-1} = \dfrac1n\dbinom{2n-2}{n-1}$ for $n \ge 1$.

Lean: no statement in the project (not yet stated). Mathlib has `catalan` and `PowerSeries.catalanSeries`, with the equation $C^2z + 1 = C$ as `PowerSeries.catalanSeries_sq_mul_X_add_one` (proved in Mathlib).

The description of a binary tree is a recursion, and so the series satisfies an equation instead of being given by a formula. The equation is the one that Chapter 3 derived from a recurrence by cutting at the root; here it is written down at once from the description.

**Example P3.5.62.** For $n = 4$ the binary trees number $\frac15\binom84 = 14$, and the plane trees with $5$ nodes number $C_4 = 14$ as well. The values of $t_n$ for $n = 1, \dots, 6$ are $1, 1, 2, 5, 14, 42$.

**Example P3.5.63.** The plane trees with $n$ nodes in which the root has exactly $k$ subtrees have the series $zT^k$, since the root is an atom followed by $k$ trees. For $n = 5$ and $k = 1, 2, 3, 4$ the numbers are $5, 5, 3, 1$, which sum to $14 = t_5$.

### Proof

The proof of the theorem on compositions is the description of a composition as a list.

*Proof.* A composition of $n$ with parts in $S$ is a list of parts. Let $\mathcal S$ be the class of the integers in $S$, where the object $s$ has size $s$. The series of $\mathcal S$ is $\sum_{s \in S}z^s$, which has no constant term because $S$ consists of positive integers. By item 2 of Theorem P3.5.29 the list class $\mathrm{Seq}(\mathcal S)$ has the series $1/(1 - \sum_{s \in S}z^s)$, and with $u$ marking the number of parts, $1/(1 - u\sum_{s \in S}z^s)$. For $S$ the set of all positive integers, $\sum_sz^s = z/(1 - z)$, so the series is $1/(1 - z/(1-z)) = (1-z)/(1-2z)$. Since $\frac{1-z}{1-2z} = 1 + \frac{z}{1 - 2z}$, the coefficient of $z^n$ is $2^{n-1}$ for $n \ge 1$. With $u$ the series is $\frac{1}{1 - uz/(1-z)} = \frac{1 - z}{1 - z - uz}$, which is $1 + \frac{uz}{1 - z - uz}$, and
$$\frac{uz}{1 - z(1 + u)} = uz\sum_{j \ge 0}z^j(1 + u)^j.$$
The coefficient of $u^kz^n$ is the coefficient of $u^{k-1}$ in $(1+u)^{n-1}$, namely $\binom{n-1}{k-1}$. $\square$

The proof for forbidden patterns is longer. Let $T(z)$ be the series of the words that contain $p$ only once, as their last $k$ letters: a word $t$ is in the class $\mathcal T$ if $p$ is a suffix of $t$ and $p$ occurs nowhere else in $t$ (an occurrence ending before the last letter is not allowed).

*Proof.* Two identities between classes of words will be proved. Write $\mathcal S$ for the words that avoid $p$, $\mathcal T$ as above, and $\mathcal L$ for the set of the $m$ one-letter words.

First identity: $\mathcal S \cdot \mathcal L = (\mathcal S \setminus \{\varepsilon\}) \cup \mathcal T$ as a disjoint union, where $\mathcal S \cdot \mathcal L$ is the class of the words $wa$ with $w \in \mathcal S$ and $a$ a letter, and $\varepsilon$ is the empty word. Take $w \in \mathcal S$ and a letter $a$. If $wa$ avoids $p$, then $wa$ is a nonempty word of $\mathcal S$, and every nonempty word of $\mathcal S$ arises in this way, from its prefix and last letter, in exactly one way. If $wa$ does not avoid $p$, then an occurrence of $p$ in $wa$ must use the last letter, because $w$ avoids $p$; so it is a suffix of $wa$, and it is the only occurrence, because any other would end earlier and lie in $w$. So $wa \in \mathcal T$. Conversely a word $t \in \mathcal T$ has the form $wa$, and $w$ avoids $p$ because $t$ has no earlier occurrence. The word of $\mathcal T$ has length at least $k \ge 1$, so it is nonempty, and it is not in $\mathcal S$. This proves the identity, and the corresponding identity of series is
$$S(z)\cdot mz = S(z) - 1 + T(z).$$

Second identity: $z^kS(z) = c(z)T(z)$. Consider the words $wp$ with $w \in \mathcal S$, which are in bijection with $\mathcal S$ (the series of the class is $z^kS$). In $x = wp$ the word $p$ occurs, as a suffix, so there is a first occurrence of $p$. It is not contained in $w$. Let it end $i$ letters before the end of $x$, so that $i \ge 0$; since it is not contained in $w$ and has length $k$, it ends after the end of $w$, hence $i \le k - 1$. Let $t$ be the prefix of $x$ that ends with this first occurrence; then $t \in \mathcal T$. The word $x$ is $t$ followed by the last $i$ letters of $p$. The suffix $p$ of $x$ and the occurrence of $p$ at the end of $t$ are two copies of $p$ whose starting points differ by $i$ and which overlap in $k - i$ letters, so the last $k - i$ letters of $p$ equal its first $k - i$, which says $c_i = 1$. So $x \mapsto (t, i)$ is a map from $\{wp : w \in \mathcal S\}$ to the pairs $(t, i)$ with $t \in \mathcal T$ and $c_i = 1$, and the length of $x$ is $|t| + i$. The map is a bijection. Given $(t, i)$ with $c_i = 1$ let $x$ be $t$ followed by the last $i$ letters of $p$. The last $k - i$ letters of $t$ are the last $k - i$ letters of $p$, which by $c_i = 1$ are the first $k - i$ letters of $p$; with the last $i$ letters of $p$ appended they form a copy of $p$ that ends at the end of $x$, so $x = wp$ for a word $w$ of length $|t| + i - k$. This $w$ is a prefix of $t$ shorter than $t$, so it avoids $p$, because $t$ has no occurrence of $p$ other than its suffix. The first occurrence of $p$ in $x$ is the one at the end of $t$, because $t$ has no earlier one, and so the map takes $x$ to $(t, i)$ again. The two maps are inverse to each other. Hence the series of $\{wp\}$, which is $z^kS$, equals $\sum_i c_iz^iT = c(z)T(z)$.

Solve: the second identity gives $T = z^kS/c$, valid because $c$ has constant term $1$ and so is invertible. Substituting in the first,
$$mzS = S - 1 + \frac{z^k}{c}S, \qquad S\Bigl(1 - mz + \frac{z^k}{c}\Bigr) = 1,$$
and multiplying by $c$ gives $S\,(c(1 - mz) + z^k) = c$. The factor $c(1 - mz) + z^k$ has constant term $1$, so it is invertible, which gives the stated formula. $\square$

The count for binary strings reuses the compositions and the first-block decomposition of Chapter 4.

*Proof.* For item 1, a binary word of length $n \ge 1$ with $k$ runs is determined by its first letter and the lengths of the runs in order, because the letters of the runs alternate. The lengths are positive and add up to $n$, so they form a composition of $n$ into $k$ parts. Conversely every choice of a first letter and of a composition into $k$ parts gives a word with exactly $k$ runs, since consecutive runs have different letters. This is a bijection between the words and the pairs of (a letter, a composition), so by the theorem on compositions the number is $2\binom{n-1}{k-1}$.

For item 2, read a word with no two adjacent ones from left to right. Each $1$ that is not the last letter is followed by a $0$. So the word is a list of blocks $0$ and $10$, followed by either nothing or a single final $1$, and the decomposition is unique: the blocks are read off from the left, starting a new block at each letter. Conversely every such list gives a word with no two adjacent ones, because the blocks $0$ and $10$ never end in a one and the final $1$ follows a block that ends in $0$ or begins the word. The class of blocks is $\mathcal Z + \mathcal Z^2$ with the marking $u$ for ones, so with the series $z + uz^2$. By the dictionary the words have the series
$$\frac{1 + uz}{1 - z - uz^2}.$$
Expand $\frac1{1 - z(1 + uz)} = \sum_{j \ge 0}z^j(1 + uz)^j$. The coefficient of $u^kz^n$ in $\sum_jz^j(1+uz)^j$ comes from $j = n - k$ and the term $\binom jk(uz)^k$, giving $\binom{n-k}{k}$. The numerator term $uz$ shifts $u^kz^n$ to $u^{k-1}z^{n-1}$, which gives $\binom{n-k}{k-1}$. By Pascal's rule $\binom{n-k}{k} + \binom{n-k}{k-1} = \binom{n-k+1}{k}$. Putting $u = 1$ gives $(1 + z)/(1 - z - z^2)$, which is $1 + 2z + 3z^2 + 5z^3 + \cdots$; the denominator makes the coefficients satisfy $s_n = s_{n-1} + s_{n-2}$ for $n \ge 2$, with $s_0 = 1$, $s_1 = 2$, so $s_n = F_{n+2}$. $\square$

The trees need two facts about solving equations. A series solution of $B = 1 + zB^2$ is determined by its coefficients through the recursion $b_{n+1} = \sum_{i+j=n}b_ib_j$ with $b_0 = 1$, so there is at most one, and a series that satisfies the same equation as $C$ is $C$.

*Proof.* A binary tree is empty, or it is a root followed by a left and a right subtree: $\mathcal B \cong \mathcal E + \mathcal Z \times \mathcal B \times \mathcal B$, as in Example P3.5.20. By the sum and product rules, $B = 1 + zB^2$. The coefficient of $z^{n+1}$ gives $b_{n+1} = \sum_{i+j=n}b_ib_j$, with $b_0 = 1$, which is the recurrence of the Catalan numbers (Definition P3.3.30), so $b_n = C_n$, and Theorem A of Section 3.3 gives the formula.

A plane tree is a root, which is an atom, followed by a list of plane trees: $\mathcal T \cong \mathcal Z \times \mathrm{Seq}(\mathcal T)$. Trees have at least one node, so $T$ has no constant term and item 2 of Theorem P3.5.29 applies. It gives $T = z\cdot\frac1{1 - T}$. Put $U = zC$. Then $U(1 - U) = zC - z^2C^2 = z(C - zC^2) = z$, since $C = 1 + zC^2$. So $U = z/(1 - U)$: the series $U$ satisfies the equation of $T$. That equation, written $T = z + T^2$, determines the coefficients: $t_1 = 1$ and $t_n = \sum_{i+j=n}t_it_j$ for $n \ge 2$, where $t_0 = 0$. So $T = U = zC$ and $t_n = C_{n-1}$. $\square$

### Examples

Four more descriptions, each leading to an equation or a formula that Chapters 1 to 3 would have needed a special argument for.

**Example P3.5.64 (compositions with parts at least 2).** The class of the parts has the series $z^2/(1 - z)$, so the compositions have $\frac1{1 - z^2/(1-z)} = \frac{1 - z}{1 - z - z^2}$. Its coefficients $1, 0, 1, 1, 2, 3, 5, 8, 13, 21$ are $F_{n-1}$ for $n \ge 2$. The series is $1 - z$ times the series for ones and twos, so the coefficient is $F_{n+1} - F_n = F_{n-1}$ for $n \ge 2$.

**Example P3.5.65 (the pattern 000 over two letters).** Here $c(z) = 1 + z + z^2$, and the formula gives
$$S = \frac{1 + z + z^2}{z^3 + (1 - 2z)(1 + z + z^2)} = \frac{1 + z + z^2}{1 - z - z^2 - z^3},$$
because $(1 - 2z)(1 + z + z^2) = 1 - z - z^2 - 2z^3$. The coefficients are $1, 2, 4, 7, 13, 24, 44, 81, 149, 274$, and each coefficient after the first three is the sum of the three before it. The words of length $4$ that avoid $000$ are the $16$ words minus $0000$, $0001$, $1000$: $13$ words.

**Example P3.5.66 (three letters, the pattern aa).** With $m = 3$ and $c(z) = 1 + z$ the series is $S = \frac{1 + z}{z^2 + (1 - 3z)(1 + z)} = \frac{1 + z}{1 - 2z - 2z^2}$, with coefficients $1, 3, 8, 22, 60, 164, 448$. These count the words over three letters in which the letter $a$ is never immediately repeated. The check for $n = 2$ is that $8 = 9 - 1$, and for $n = 3$ that $22 = 27 - 5$ since $aaa$, $aab$, $aac$, $baa$, $caa$ are the five words that contain $aa$.

**Example P3.5.67 (counting with $u = -1$).** Putting $u = -1$ in the series of compositions with $k$ parts gives $\frac{1 - z}{1 - z + z} = 1 - z$. So the number of compositions of $n$ into an even number of parts equals the number into an odd number of parts, for every $n \ge 2$. For $n = 4$ the compositions with $1$, $2$, $3$, $4$ parts number $1, 3, 3, 1$.

### Exercises

Exercises 1 and 2 count compositions, and 3 to 6 apply the theorem on forbidden patterns; 7 refines the count of runs, 8 and 9 count trees, 10 turns the series of a pattern into an expected waiting time, and 11 proves one fact about compositions in two ways.

1. [10] Find the series for the compositions of $n$ into parts $1$ and $3$ and the values for $n = 0, \dots, 8$.
2. [M15] Prove that for $n \ge 2$ the number of compositions of $n$ with all parts at least $2$ is $F_{n-1}$, and give a bijection with the compositions of $n - 2$ into ones and twos. Hint: replace each part $c$ by $c - 2$ ones followed by a $2$.
3. [M20] Show that for $p = a^k$ (the letter $a$ repeated $k$ times) over $m$ letters, $S = \dfrac{1 - z^k}{1 - mz + (m-1)z^{k+1}}$. For $m = 2$ and $k = 3$ show that $S = (1 + z + z^2)/(1 - z - z^2 - z^3)$, and compute the values for $n = 0, \dots, 6$.
4. [M20] For letters $a \ne b$ and the pattern $p = ab$ over $m$ letters show that $S = 1/(1 - mz + z^2)$. Find the number of words over $3$ letters of length $n$ avoiding $ab$ for $n = 0, \dots, 6$ and show that it is $F_{2n+2}$.
5. [M22] The patterns $001$ and $101$ have the same length. Find the series for both over $\{0, 1\}$ and the numbers of words of length $3, 4, 5, 6$ that avoid each. Explain why the numbers differ from $n = 5$ on, by listing the words of length $5$ that contain one pattern but not the other.
6. [M20] Count the binary words with no three consecutive ones from a block decomposition (blocks $0$, $10$, $110$, and a tail), and check that the result agrees with the theorem on forbidden patterns for $p = 111$.
7. [M25] Let a binary word of length $n$ start with $1$, have $j$ ones and $2r$ runs. Prove that there are $\binom{j-1}{r-1}\binom{n-j-1}{r-1}$ such words. Sum over $j$ and compare with item 1 of the theorem on binary strings, using the identity $\sum_j\binom{j-1}{r-1}\binom{n-j-1}{r-1} = \binom{n-1}{2r-1}$.
8. [M20] Find the number of plane trees with $6$ nodes whose root has $k$ subtrees, for $k = 1, \dots, 5$, from the series $zT^k$ and from the first coefficients of $C^k$, and check that the sum is $42$.
9. [M22] A ternary tree is empty or a root with three subtrees. Show that the series satisfies $B_3 = 1 + zB_3^3$, find the values for $n = 0, \dots, 5$, and compare with the number of binary trees.
10. [M30] A random word is built letter by letter, each letter chosen independently and uniformly from $m$ letters. Let $W$ be the length of the shortest prefix that contains the pattern $p$. Prove that the expected value of $W$ is $m^kc(1/m)$. Compute it for $p = 11$, $p = 10$ and $p = 1010$ over two letters. Hint: $\Pr(W > n) = s_n/m^n$, and $S$ is analytic in a disc that contains $1/m$.
11. [M20] For $n \ge 2$ prove that there are as many compositions of $n$ into an even number of parts as into an odd number, in two ways: from the series with $u = -1$, and by an involution on the compositions of $n$ that changes the number of parts by one.

### Lean

None of the statements of this section is in the project. Mathlib has `catalan` with the closed form `catalan_eq_centralBinom_div` and the series `PowerSeries.catalanSeries`, together with the equation $C^2z + 1 = C$ that the proof of the theorem on trees uses, `PowerSeries.catalanSeries_sq_mul_X_add_one`. The compositions have no counterpart in the project.

### Notes and history

The method of the forbidden pattern is due to Guibas and Odlyzko (1981), who gave the formula with the autocorrelation polynomial. The expected waiting time of exercise 10 follows from it, and since the waiting time depends on how the pattern overlaps itself, the patterns $11$ and $10$, each of which occurs at a given place with probability $1/4$, have the waiting times $6$ and $4$ in a fair sequence of coin tosses.

The identity $t_n = C_{n-1}$ is the statement that the plane trees with $n$ nodes and the binary trees with $n - 1$ nodes are equinumerous, and Chapter 8 treats the Catalan family. TAOCP Section 2.3.4.4 counts trees by series in the same spirit; the equation $T = z\,e^T$ for labelled trees, and the method of Lagrange inversion that solves it, come in Chapter 9.
