---
title: The intercalation product
follows: "5.1.2"
nodes: [5.1.2-def-multiset, 5.1.2-thm-count, 5.1.2-def-intercalation, 5.1.2-thm-laws, 5.1.2-def-cycle, 5.1.2-lem-left-factor, 5.1.2-lem-walk, 5.1.2-thm-canonical, 5.1.2-thm-pairs, 5.1.2-cor-strings, 5.1.2-def-prime, 5.1.2-lem-prime, 5.1.2-lem-two-primes, 5.1.2-thm-primes, 5.1.2-cor-columns, 5.1.2-thm-size, 5.1.2-alg-intercalation, 5.1.2-alg-canonical, 5.1.2-alg-from-word]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## The intercalation product

### Overview

A permutation of a set puts every letter once in a row. A permutation of a multiset may repeat a letter, and the same method that works for sets has to be redone. The product of two permutations of a set (apply one, then the other) has no meaning when the letters repeat, because the letter in a position does not tell which copy it is. The intercalation product replaces it. It joins two arrangements column by column and sorts the columns by their top letters, and it keeps the order of equal top letters.

With this product, the theory of cycles carries over. Every arrangement is a product of cycles, the product can be made unique by two rules on the last letter of each cycle, and the cycles with no repeated letter are the primes. Each of these facts gives a way to count arrangements, and each count can be done a second way by a different theorem. The agreement of the two counts is an identity between sums of binomial coefficients, and the handbook checks it by program.

The chapter keeps the order of the book and gives each result a proof. The only tool beyond the first chapters is a lemma that says which arrangements are left factors of a given arrangement. All other proofs are short once the lemma is known.

### The ideas

**Two-line form.** Fix a linear order on the letters. Write the multiset sorted on the top row, and write the arrangement under it. The columns are the pairs (top letter, bottom letter). The columns of a set permutation define the usual functional picture. For a multiset the bottom letters under one top letter keep their left to right order, and this order is the data that the product uses.

**Intercalation.** To multiply two arrangements, put their two-line forms side by side and sort the columns by the top letter without changing the order of equal tops. So for each letter, the bottom letters under it in the product are the bottom letters of the first factor, followed by those of the second. All the laws of the product follow from this one fact.

**Cycles and the walk.** A cycle is the arrangement whose columns are the steps $x_1\to x_2\to\cdots\to x_n\to x_1$. To find the shortest left factor of an arrangement that contains a given letter, start at that letter and follow the first unused bottom letter under each top letter until the walk returns. The walk uses each column once, and the columns it has used form a cycle.

**Three theorems.** The smallest letter of the multiset starts the walk. This gives the canonical factorization. Dropping the parentheses of that factorization gives another arrangement, and the columns of the first match the adjacent pairs of the second. The walks from different letters of a cycle with no repeated letter coincide, and this gives the unique factorization into primes.

**Counting.** The two-line form gives a count of arrangements with given columns by choosing, for each top letter, which bottom letters go under it. The primes give a second count, by arranging the prime factors of the right kinds. The two counts are equal.

### Definitions, results and proofs

**Definition C5.5.1.2.1 (multiset and its permutations, TAOCP Section 5.1.2).** A multiset $M$ is a collection of letters in which a letter may occur several times. Write $n_x$ for the number of times that the letter $x$ occurs in $M$, and $n=\sum_x n_x$ for the size. A permutation (also called an arrangement) of $M$ is a word of length $n$ in which each letter $x$ occurs exactly $n_x$ times. The null permutation $\epsilon$ is the word of length $0$, the arrangement of the empty multiset.

Node: 5.1.2-def-multiset · Lean: `TAOCP.S5_1_2.content`

*Explanation.* A set is a multiset with every $n_x=1$, and then the definition gives the usual permutations. The letters come from a set with a fixed linear order $<$. Two arrangements are equal when they are equal as words.

*Example 1.* Let $M=\{a,a,b,c,c,c\}$, with two a's, one b and three c's. The word `cabcca` has six letters with these counts, so it is an arrangement of $M$. The word `cabcc` is not, because it has only five letters, and `cabccb` is not, because it has two b's.

*Example 2.* The multiset $\{a,a,b,b\}$ has six arrangements: `aabb`, `abab`, `abba`, `baab`, `baba`, `bbaa`. The multiset $\{x,x,x\}$ has the single arrangement `xxx`.

**Theorem C5.5.1.2.2 (the number of arrangements, TAOCP Section 5.1.2, eq. (3)).** The number of arrangements of a multiset with $n$ letters, where the letter $x$ occurs $n_x$ times, is $\dfrac{n!}{\prod_x n_x!}$.

Node: 5.1.2-thm-count · Lean: `TAOCP.S5_1_2.card_words`

*Explanation.* The number is the multinomial coefficient. It is an integer, and it equals the number of ways to choose which positions hold the first letter, then which of the remaining positions hold the second, and so on.

*Example 1.* For $M=\{a,a,b,c,c,c\}$ the count is $6!/(2!\,1!\,3!)=720/12=60$.

*Example 2.* For $\{a,a,b,b\}$ the count is $4!/(2!\,2!)=6$, the six words listed in Example 2 of Definition C5.5.1.2.1. For a set of $n$ letters the count is $n!$.

*Proof.* Give each copy of a letter its own subscript, so that the $n$ letters become distinct. There are $n!$ words that use each subscripted letter once. Erasing the subscripts maps every such word to an arrangement of $M$. Take an arrangement. The words that map to it are found as follows: the $n_x$ subscripts of the letter $x$ are placed on the $n_x$ positions of $x$ in $n_x!$ ways, and the choices for different letters are independent. So every arrangement has exactly $\prod_x n_x!$ preimages, and $n!=(\text{number of arrangements})\cdot\prod_x n_x!$. $\blacksquare$

**Definition C5.5.1.2.3 (two-line form and intercalation, TAOCP Section 5.1.2, eqs. (4) to (5)).** Fix a linear order on the letters. Let $\pi=\pi_1\ldots\pi_n$ be an arrangement of $M$, and let $t_1\le\cdots\le t_n$ be the letters of $M$ in nondecreasing order. The two-line form of $\pi$ has the top row $t_1\ldots t_n$ and the bottom row $\pi_1\ldots\pi_n$. Its columns are the pairs $(t_i,\pi_i)$. For a letter $x$ the group $G_x(\pi)$ is the word of the bottom letters under the top letter $x$, read from left to right. The intercalation $\alpha\star\beta$ of an arrangement $\alpha$ of $M_1$ and an arrangement $\beta$ of $M_2$ is the arrangement whose two-line form is found by putting the columns of $\alpha$ and the columns of $\beta$ side by side and sorting them by the top letter, with equal top letters keeping their order (a stable sort).

Node: 5.1.2-def-intercalation · Lean: not yet stated

*Explanation.* The group $G_x(\pi)$ has $n_x$ letters, and $\pi$ is the word $G_{x_1}(\pi)G_{x_2}(\pi)\cdots$ for the letters $x_1<x_2<\cdots$ of $M$. So $\pi$ and its groups carry the same data. By the definition of the stable sort, $G_x(\alpha\star\beta)=G_x(\alpha)\,G_x(\beta)$ for every letter $x$: first the bottom letters of $\alpha$ under $x$, then those of $\beta$. The product is a permutation of the multiset union $M_1\cup M_2$, with the counts added.

*Example 1.* Take $\alpha=$ `cabc`, an arrangement of $\{a,b,c,c\}$, and $\beta=$ `dcad`, an arrangement of $\{a,c,d,d\}$, with $a<b<c<d$. The two-line forms are

$$\begin{array}{cccc}a&b&c&c\\c&a&b&c\end{array}\qquad\begin{array}{cccc}a&c&d&d\\d&c&a&d\end{array}$$

The groups of $\alpha$ are $G_a=c$, $G_b=a$, $G_c=bc$. The groups of $\beta$ are $G_a=d$, $G_c=c$, $G_d=ad$. The groups of $\alpha\star\beta$ are $G_a=cd$, $G_b=a$, $G_c=bcc$, $G_d=ad$. The product is `cd` `a` `bcc` `ad`, that is `cdabccad`. Its two-line form is

$$\begin{array}{cccccccc}a&a&b&c&c&c&d&d\\c&d&a&b&c&c&a&d\end{array}$$

*Example 2.* Take `ba` and `ab`, both arrangements of $\{a,b\}$. The groups of `ba` are $G_a=b$, $G_b=a$. The groups of `ab` are $G_a=a$, $G_b=b$. So `ba` $\star$ `ab` has $G_a=ba$, $G_b=ab$, and it is `baab`. The other order gives $G_a=ab$ and $G_b=ba$, so `ab` $\star$ `ba` is `abba`. The two products differ, so the intercalation is not commutative. For Example 1, the factors in the other order give `dcacbcad`.

**Theorem C5.5.1.2.4 (laws of the intercalation, TAOCP Section 5.1.2, eqs. (6) to (9)).** Let $\alpha,\beta,\gamma,\pi$ be arrangements of multisets. (a) The product $\alpha\star\beta$ is an arrangement of the multiset union, and its columns are the columns of $\alpha$ together with the columns of $\beta$. (b) $(\alpha\star\beta)\star\gamma=\alpha\star(\beta\star\gamma)$. (c) $\alpha\star\epsilon=\epsilon\star\alpha=\alpha$. (d) If $\pi\star\alpha=\pi\star\beta$ then $\alpha=\beta$. If $\alpha\star\pi=\beta\star\pi$ then $\alpha=\beta$. (e) If no letter occurs in both $\alpha$ and $\beta$, then $\alpha\star\beta=\beta\star\alpha$.

Node: 5.1.2-thm-laws · Lean: not yet stated

*Explanation.* Part (d) lets a common left or right factor be cancelled. Part (e) is the only case of commuting that the handbook uses.

*Example 1.* In Example 2 of Definition C5.5.1.2.3, cancel the left factor `ba` from `ba` $\star$ `ab` $=$ `baab`. The groups of the product are $ba$ and $ab$, the groups of `ba` are $b$ and $a$, so the remaining groups are $a$ and $b$, and the cancellation gives `ab`.

*Example 2.* The arrangements `ca` and `db` have no common letter. Their groups are $G_a=c$, $G_c=a$ and $G_b=d$, $G_d=b$. In both orders the product has the groups $G_a=c$, $G_b=d$, $G_c=a$, $G_d=b$, so `ca` $\star$ `db` $=$ `db` $\star$ `ca` $=$ `cdab`.

*Proof.* All parts use the rule $G_x(\alpha\star\beta)=G_x(\alpha)G_x(\beta)$, and the fact that an arrangement is determined by its groups.

(a) The product is formed from the columns of $\alpha$ and $\beta$, so it has these columns. The bottom row has the letters of $M_1$ and of $M_2$, and the top row has the same letters in sorted order. So the product is an arrangement of $M_1\cup M_2$.

(b) For each letter $x$, the group of the left side is $(G_x(\alpha)G_x(\beta))G_x(\gamma)$ and the group of the right side is $G_x(\alpha)(G_x(\beta)G_x(\gamma))$. These words are equal.

(c) The null arrangement has empty groups.

(d) For each $x$, $G_x(\pi)G_x(\alpha)=G_x(\pi)G_x(\beta)$ as words. Cancelling the common first part gives $G_x(\alpha)=G_x(\beta)$. The same argument with a common last part gives the second claim. Arrangements with equal groups are equal.

(e) For each letter $x$, at least one of $G_x(\alpha)$ and $G_x(\beta)$ is empty, so $G_x(\alpha)G_x(\beta)=G_x(\beta)G_x(\alpha)$. $\blacksquare$

**Definition C5.5.1.2.5 (cycle of a word, TAOCP Section 5.1.2, eqs. (10) and (11)).** Let $x_1x_2\ldots x_n$ be a word with $n\ge1$. The cycle $(x_1\,x_2\ldots x_n)$ is the arrangement of the multiset $\{x_1,\ldots,x_n\}$ whose columns are $(x_1,x_2),(x_2,x_3),\ldots,(x_{n-1},x_n),(x_n,x_1)$, sorted by the top letter with equal top letters in the order of their first index. In groups: $G_z$ lists the letters $x_{i+1}$ (with $x_{n+1}=x_1$) for the indices $i$ with $x_i=z$, in increasing order of $i$.

Node: 5.1.2-def-cycle · Lean: not yet stated

*Explanation.* When the letters $x_1,\ldots,x_n$ are all different, each group has one letter, and the cycle does not change when the word is rotated: $(x_1\ldots x_n)=(x_2\ldots x_nx_1)$. When a letter repeats, a rotation can give another arrangement. The cycle of one letter, $(y)$, is the word $y$.

*Example 1.* The cycle $(b\,c\,a\,d)$ has the columns $(b,c),(c,a),(a,d),(d,b)$. Sorted by the top letter they give the bottom row `dcab`. The rotation $(a\,d\,b\,c)$ gives the same word `dcab`.

*Example 2.* The cycle $(a\,b\,a)$ has the columns $(a,b),(b,a),(a,a)$. The two columns with top $a$ keep their order, so $G_a=ba$ and $G_b=a$, and the cycle is `baa`. The rotation $(b\,a\,a)$ has the columns $(b,a),(a,a),(a,b)$, so $G_a=ab$ and $G_b=a$, and the cycle is `aba`. The two rotations are different arrangements.

**Lemma C5.5.1.2.6 (left factors, added by C5).** Let $\pi$ be an arrangement of $M$ and let $\alpha$ be an arrangement of a multiset $M_1$. Call $\alpha$ a left factor of $\pi$ if $\pi=\alpha\star\beta$ for some arrangement $\beta$. Then $\alpha$ is a left factor of $\pi$ if and only if, for every letter $x$, the group $G_x(\alpha)$ is a first part (prefix) of the group $G_x(\pi)$.

Node: 5.1.2-lem-left-factor · Lean: not yet stated

*Explanation.* The lemma turns a question about factorizations into a question about prefixes of the groups. The factor $\beta$ is unique, by the cancellation law of Theorem C5.5.1.2.4.

*Example 1.* Let $\pi=$ `cdabccad`, with the groups $G_a=cd$, $G_b=a$, $G_c=bcc$, $G_d=ad$ (Example 1 of Definition C5.5.1.2.3). The arrangement $\alpha=$ `cabc` has the groups $c$, $a$, $bc$, which are prefixes of $cd$, $a$, $bcc$. So $\alpha$ is a left factor, and the remaining groups $d$, $c$, $ad$ give $\beta=$ `dcad`.

*Example 2.* The arrangement `ca` has $G_a=c$ and $G_c=a$. In $\pi$ above, $G_c=bcc$ does not start with $a$, so `ca` is not a left factor of `cdabccad`.

*Proof.* If $\pi=\alpha\star\beta$ then $G_x(\pi)=G_x(\alpha)G_x(\beta)$, so $G_x(\alpha)$ is a prefix. Conversely, let every $G_x(\alpha)$ be a prefix of $G_x(\pi)$, and write $G_x(\pi)=G_x(\alpha)B_x$. Let $\beta$ be the word whose top row is the letters $x$ repeated $|B_x|$ times in sorted order, and whose bottom row is the words $B_x$ in the same order. The bottom letters of $\beta$ are the bottom letters of $\pi$ without those of $\alpha$, that is $M\setminus M_1$ where $M$ is the multiset of $\pi$. Its top letters are the top letters of $\pi$ without those of $\alpha$, also $M\setminus M_1$. So $\beta$ is an arrangement of $M\setminus M_1$, and the groups of $\alpha\star\beta$ are $G_x(\alpha)B_x=G_x(\pi)$. Hence $\alpha\star\beta=\pi$. $\blacksquare$

**Lemma C5.5.1.2.7 (the walk from a letter, TAOCP Section 5.1.2, text before Theorem A).** Let $\pi$ be an arrangement and let $y$ be a letter that occurs in $\pi$. Start at $y$. At the current letter $z$, take the first group letter of $G_z(\pi)$ that has not been taken yet, move to it, and stop when that letter is $y$. The walk visits $y,x_1,x_2,\ldots,x_n,y$ with $n\ge0$ and $x_i\ne y$. Let $\gamma_y=(x_1\ldots x_n\,y)$. (a) The walk always can take a letter and it stops. (b) $\gamma_y$ is a left factor of $\pi$. (c) Every left factor $\alpha$ of $\pi$ in which $y$ occurs has $\gamma_y$ as a left factor. So $\gamma_y$ is the shortest left factor of $\pi$ that contains $y$. (d) If $(z_1\ldots z_m\,y)$ with all $z_i\ne y$ is a left factor of $\pi$, then it equals $\gamma_y$.

Node: 5.1.2-lem-walk · Lean: not yet stated

*Explanation.* The cycle $\gamma_y$ is the cycle of the letter $y$ in $\pi$. Each step of the walk uses one column of the two-line form of $\pi$, and the columns used are the columns of $\gamma_y$.

*Example 1.* Let $\pi=$ `bdcabcab`, an arrangement of $\{a,a,b,b,b,c,c,d\}$. Its groups are $G_a=bd$, $G_b=cab$, $G_c=ca$, $G_d=b$. The walk from $a$ takes $b$ (first of $G_a$), then $c$ (first of $G_b$), then $c$ (first of $G_c$), then $a$ (second of $G_c$), and stops. So $\gamma_a=(b\,c\,c\,a)=$ `bcca`. Its groups $b$, $c$, $ca$ are prefixes of $G_a$, $G_b$, $G_c$ and the group $G_d$ is empty, as the lemma says.

*Example 2.* The walk from $d$ in the same $\pi$ takes $b$, then $c$, $c$, $a$ (as before), then the first of $G_a$, which is $b$, then the second letter of $G_b$, which is $a$, then the second letter of $G_a$, which is $d$, and stops. So $\gamma_d=(b\,c\,c\,a\,b\,a\,d)=$ `bdcacab`, a cycle with repeated letters. It uses 7 of the 8 columns. The walk from $c$ takes $c$ at once, so $\gamma_c=(c)$.

*Proof.* Count with two numbers for each letter $z$: $a_z$, the number of times the walk has arrived at $z$, and $c_z$, the number of times it has left $z$. Each step uses a new column, that is, one more group letter. At a departure from $z$ after an arrival, $c_z=a_z-1$ (for $z\ne y$) and the arrivals at $z$ are $a_z$ different bottom letters of $\pi$ equal to $z$. There are $n_z=|G_z(\pi)|$ bottom letters equal to $z$ in all, so $a_z\le n_z$ and $c_z<n_z$: a letter is left in $G_z$. At the start $|G_y|\ge1$ because $y$ occurs. So the walk can always continue, and it stops because each step uses a new column.

(b) At the stop, $c_z=a_z$ for each $z\ne y$ (every arrival is followed by a departure) and $c_y=a_y=1$. Let $\alpha$ be the arrangement whose group $A_z$ is the first $c_z$ letters of $G_z(\pi)$, the letters used. The number of letters $z$ among all the groups $A$ is $a_z=c_z=|A_z|$, so the bottom row has the letters of the top row, and $\alpha$ is an arrangement. By Lemma C5.5.1.2.6, $\alpha$ is a left factor of $\pi$. The $k$th letter of $A_z$ is the letter that follows the $k$th occurrence of $z$ in the sequence $y,x_1,\ldots,x_n$, and this is the rule for the groups of the cycle $(x_1\ldots x_n\,y)$, read as a cycle of the sequence $y,x_1,\ldots,x_n$. So $\alpha=\gamma_y$.

(c) Let $\alpha$ be a left factor of $\pi$ in which $y$ occurs, and let $\ell_z=|G_z(\alpha)|$. Since $\alpha$ is an arrangement, $\ell_z$ is also the number of letters $z$ in its groups. The proof is by induction on the steps: the letter taken at each step lies in $G_z(\alpha)$. At the first step $\ell_y\ge1$ because $y$ occurs. At a later step, the walk is at $z\ne y$ and has arrived at $z$ for the $a_z$th time. The $a_z$ letters equal to $z$ that the walk has taken lie in the groups of $\alpha$ by the induction, and $\ell_z$ is the number of letters equal to $z$ in the groups of $\alpha$. So $\ell_z\ge a_z=c_z+1$, and the next letter of $G_z(\pi)$ is in $G_z(\alpha)$. Hence the groups of $\gamma_y$ are prefixes of the groups of $\alpha$, and $\gamma_y$ is a left factor of $\alpha$ by Lemma C5.5.1.2.6 applied to $\alpha$.

(d) Let $\delta=(z_1\ldots z_m\,y)$ be a left factor. The letter $y$ occurs once in $\delta$, so $G_y(\delta)=z_1$, and the first step of the walk goes to $z_1$. Suppose the walk has followed $z_1,\ldots,z_i$. The next letter is the first unused letter of $G_{z_i}(\pi)$. Since $G_{z_i}(\delta)$ is a prefix of $G_{z_i}(\pi)$ and the letters of $G_{z_i}(\delta)$ are the letters after the occurrences of $z_i$ in $\delta$, the walk takes the letter after the current occurrence, that is $z_{i+1}$ (or $y$ if $i=m$). So the walk is $y,z_1,\ldots,z_m,y$ and $\gamma_y=\delta$. $\blacksquare$

**Theorem C5.5.1.2.8 (the canonical factorization, TAOCP Section 5.1.2, Theorem A).** Let the letters be linearly ordered. Every arrangement $\pi$ has exactly one representation as an intercalation of cycles $\pi=(x_{11}\ldots x_{1n_1}\,y_1)\star\cdots\star(x_{t1}\ldots x_{tn_t}\,y_t)$ with $t\ge0$ such that $y_1\le y_2\le\cdots\le y_t$, and $y_i<x_{ij}$ for all $i$ and $j$. In words: the last letter of each cycle is smaller than the other letters of that cycle, and the last letters do not decrease.

Node: 5.1.2-thm-canonical · Lean: not yet stated

*Explanation.* The proof takes the smallest letter $y_1$ of $\pi$ and the cycle $\gamma_{y_1}$ of it, which is a left factor by Lemma C5.5.1.2.7, and repeats on what remains. The condition $y_i<x_{ij}$ holds because $y_1$ is smallest and the walk stops at its first return.

*Example 1.* Take $\pi=$ `bdcabcab` of Lemma C5.5.1.2.7. The smallest letter is $a$, and $\gamma_a=(b\,c\,c\,a)$. The remaining groups are $G_a=d$, $G_b=ab$, $G_d=b$, which give the arrangement `dabb` of $\{a,b,b,d\}$. Its smallest letter is $a$ and its walk from $a$ takes $d$, then $b$, then $a$, so the next cycle is $(d\,b\,a)$. What remains is $G_b=b$, the cycle $(b)$. So $\pi=(b\,c\,c\,a)\star(d\,b\,a)\star(b)$ with last letters $a\le a\le b$, and every other letter of a cycle is larger than its last letter.

*Example 2.* The arrangement `acab` of $\{a,a,b,c\}$ has the groups $G_a=ac$, $G_b=a$, $G_c=b$. The walk from $a$ takes $a$ at once, so the first cycle is $(a)$. Then the groups are $G_a=c$, $G_b=a$, $G_c=b$, and the walk from $a$ takes $c$, $b$, $a$: the cycle $(c\,b\,a)$. So `acab` $=(a)\star(c\,b\,a)$.

*Proof.* Existence, by induction on the length $n$. For $n=0$ take $t=0$. For $n>0$ let $y_1$ be the smallest letter of $\pi$ and let $\gamma=\gamma_{y_1}=(x_{11}\ldots x_{1n_1}\,y_1)$. By Lemma C5.5.1.2.7, $\gamma$ is a left factor, so $\pi=\gamma\star\rho$ with $\rho$ shorter. The letters $x_{1j}$ differ from $y_1$ and are not smaller than it, so $y_1<x_{1j}$. By the induction, $\rho$ has a representation with last letters $y_2\le\cdots\le y_t$. Every letter of $\rho$ is at least $y_1$, so $y_1\le y_2$ (if $t\ge2$). This gives the required form for $\pi$.

Uniqueness, by induction on $n$. For $n=0$ the only representation is the empty one. Let $\pi=\gamma_1\star\cdots\star\gamma_t$ be a representation with the stated conditions and $n>0$. All the letters of the product are at least $y_1$, because $y_1\le y_i$ and $y_i<x_{ij}$. So $y_1$ is the smallest letter of $\pi$. The first cycle is a left factor of $\pi$ of the form $(x_{11}\ldots x_{1n_1}\,y_1)$ with $x_{1j}\ne y_1$. By Lemma C5.5.1.2.7(d) it equals $\gamma_{y_1}$. By the left cancellation of Theorem C5.5.1.2.4(d), the product of the other cycles is the $\rho$ above, and the induction shows that its representation is unique. $\blacksquare$

**Theorem C5.5.1.2.9 (the columns and the adjacent pairs, TAOCP Section 5.1.2, Theorem B).** For an arrangement $\pi$ with the canonical factorization $\gamma_1\star\cdots\star\gamma_t$ of Theorem C5.5.1.2.8, let $\pi'$ be the word found by writing the cycles one after another, as words $x_{i1}\ldots x_{in_i}y_i$, with no parentheses and no product signs. Then $\pi\mapsto\pi'$ is a one-to-one map of the arrangements of a multiset $M$ onto the arrangements of $M$, and: (a) $\pi$ and $\pi'$ have the same first letter. (b) For all letters $x<y$, the number of columns with top letter $y$ and bottom letter $x$ in the two-line form of $\pi$ is equal to the number of positions $i$ with $\pi'_i=y$ and $\pi'_{i+1}=x$.

Node: 5.1.2-thm-pairs · Lean: not yet stated

*Explanation.* The theorem moves a condition on columns (a pair of letters at the same place of two rows) to a condition on adjacent letters of one word. Columns with the top letter not larger than the bottom letter are not controlled by the theorem.

*Example 1.* For $\pi=$ `bdcabcab`, the canonical factorization is $(b\,c\,c\,a)\star(d\,b\,a)\star(b)$, so $\pi'=$ `bccadbab`. Both words start with $b$. The columns of $\pi$ with the top letter larger than the bottom letter are $(b,a)$, $(c,a)$ and $(d,b)$, one each, because $G_b=cab$, $G_c=ca$, $G_d=b$. The adjacent pairs of $\pi'$ with the first letter larger than the second are `ca`, `db` and `ba`, one each.

*Example 2.* For $\pi=$ `acab` the factorization is $(a)\star(c\,b\,a)$ and $\pi'=$ `acba`. The columns of $\pi$ with top larger than bottom are $(c,b)$ and $(b,a)$. The pairs of $\pi'$ with the first letter larger are `cb` and `ba`.

*Proof.* One-to-one and onto. Let $\omega$ be any arrangement of $M$. Cut $\omega$ after the first occurrence of its smallest letter $y_1$, cut the rest after the first occurrence of its smallest letter, and so on. This gives words $w_1,\ldots,w_t$. In $w_i$ the smallest letter of the remaining word appears once, at the end, and the other letters are larger. The smallest letters do not decrease because the remaining word shrinks. So the cycles read from the words $w_i$ satisfy the conditions of Theorem C5.5.1.2.8, and their intercalation is an arrangement $\pi$ with $\pi'=\omega$. For the other direction, let $\pi'$ be formed from the canonical cycles. In the word $\pi'$, the first occurrence of $y_1$ is the end of the first cycle, because the other letters of the first cycle are larger than $y_1$ and every later letter is at least $y_2\ge y_1$. Removing the first cycle and repeating the argument shows that the cutting rule gives back the cycles. So $\pi'$ determines the cycles of $\pi$, and the cycles determine $\pi$.

(a) The first letter of $\pi$ is the first letter of $G_x(\pi)$ for the smallest letter $x$ of $\pi$, that is $x=y_1$. By the construction of the walk this letter is $x_{11}$, or $y_1$ if the first cycle is $(y_1)$. It is the first letter of $\pi'$.

(b) The columns of $\pi$ are the columns of the cycles (Theorem C5.5.1.2.4(a)). The cycle $x_{i1}\ldots x_{in_i}y_i$ has the columns $(x_{ij},x_{i,j+1})$ for $j<n_i$, the column $(x_{in_i},y_i)$ and the column $(y_i,x_{i1})$ (or $(y_i,y_i)$ if $n_i=0$). The first two kinds are in one-to-one correspondence with the adjacent pairs inside the word $x_{i1}\ldots x_{in_i}y_i$, and the pair has the same two letters in the same order. The last column has the top letter $y_i$ not larger than the bottom letter, so it does not count. The adjacent pairs of $\pi'$ across the border of two cycles are $(y_i,u)$ where $u$ is the first letter of the next word, and $u\ge y_{i+1}\ge y_i$, so these pairs do not count either. So the columns with top larger than bottom, and the adjacent pairs with first letter larger, are counted by the same pairs. $\blacksquare$

#### Tables for the canonical factorization

Table 1 lists the twelve arrangements of $\{a,a,b,c\}$ with $a<b<c$, the canonical factorization of each (Theorem C5.5.1.2.8) and the word $\pi'$ (Theorem C5.5.1.2.9). The twelve words $\pi'$ are different, and they are the twelve arrangements again, as the theorem says. The program that made the table also checked the conditions (a) and (b) of the theorem for every arrangement of $\{a,a,b,b,c,c\}$, $\{a,a,a,b,b,c,d\}$ and $\{a,a,b,b,b,c,c,d\}$ (90, 420 and 1680 arrangements).

Table 1. The arrangements of $\{a,a,b,c\}$.

| Arrangement $\pi$ | Canonical factorization | Word $\pi'$ |
|---|---|---|
| `aabc` | $(a) (a) (b) (c)$ | `aabc` |
| `aacb` | $(a) (a) (c b)$ | `aacb` |
| `abac` | $(a) (b a) (c)$ | `abac` |
| `abca` | $(a) (b c a)$ | `abca` |
| `acab` | $(a) (c b a)$ | `acba` |
| `acba` | $(a) (c a) (b)$ | `acab` |
| `baac` | $(b a) (a) (c)$ | `baac` |
| `baca` | $(b c a) (a)$ | `bcaa` |
| `bcaa` | $(b a) (c a)$ | `baca` |
| `caab` | $(c b a) (a)$ | `cbaa` |
| `caba` | $(c a) (a) (b)$ | `caab` |
| `cbaa` | $(c a) (b a)$ | `caba` |

When the multiset is a set, every group has one letter, so the canonical cycles are the usual disjoint cycles, each written with its smallest letter last and ordered by that letter. Then the number of arrangements with $t$ cycles is the unsigned Stirling number of the first kind, and the first row of Table 2 shows these numbers for $n=5$. The other rows show how repeated letters change the distribution. If the smallest letter occurs $m$ times, then $t\ge m$, because a cycle holds the smallest letter at most once: the other letters of a cycle are larger than its last letter. This is why the entries with $t<m$ are $0$.

Table 2. The number of arrangements with $t$ canonical cycles.

| Multiset | $t=1$ | $t=2$ | $t=3$ | $t=4$ | $t=5$ | $t=6$ | Total |
|---|---|---|---|---|---|---|---|
| $\{a,b,c,d,e\}$ | 24 | 50 | 35 | 10 | 1 | 0 | 120 |
| $\{a,a,b,b,b\}$ | 0 | 4 | 3 | 2 | 1 | 0 | 10 |
| $\{a,a,a,b,b,c\}$ | 0 | 0 | 30 | 21 | 8 | 1 | 60 |
| $\{a,a,b,b,c,c\}$ | 0 | 30 | 32 | 21 | 6 | 1 | 90 |

#### Counting by columns: the exact step

Plan. A condition on adjacent letters of a word is hard to count directly, and a condition on columns is easy: the choice of the bottom letters under each top letter is a choice of positions, and the choices under different top letters are independent. Theorem C5.5.1.2.9 turns the first kind of condition into the second. The count is then a product of binomial coefficients, and there is no generating function to expand. The next corollary does this for three letters.

**Corollary C5.5.1.2.10 (strings with given adjacent pairs, TAOCP Section 5.1.2, eqs. (18) to (20)).** Let $a<b<c$. The number of words with $A$ letters $a$, $B$ letters $b$, $C$ letters $c$, with exactly $k$ adjacent pairs `ca`, exactly $l$ adjacent pairs `cb` and exactly $m$ adjacent pairs `ba`, is

$$\binom{A}{A-k-m}\binom{B}{m}\binom{C}{k}\binom{B+k}{B-l}\binom{C-k}{l}.$$

Node: 5.1.2-cor-strings · Lean: not yet stated

*Explanation.* The binomials are zero when a lower index is negative or larger than the upper one. The formula counts all words, so the first letter is not fixed.

*Example 1.* Take $A=3$, $B=2$, $C=3$ and $(k,l,m)=(1,1,1)$. The five factors are $\binom31=3$, $\binom21=2$, $\binom31=3$, $\binom31=3$ and $\binom21=2$, and the count is $3\cdot2\cdot3\cdot3\cdot2=108$.

*Example 2.* For $A=3$, $B=2$, $C=3$ and $(k,l,m)=(3,0,0)$ the factors are $\binom30\binom20\binom33\binom{5}{2}\binom{0}{0}=10$. These words are the words that have the three pairs `ca` and no `cb` or `ba`: each $c$ is followed by $a$, so the word is a string of three blocks `ca` and the two letters $b$, in any order. There are $\binom52=10$ such words.

*Proof.* By Theorem C5.5.1.2.9 the number of words $\pi'$ with the three counts equals the number of arrangements $\pi$ whose two-line form has exactly $k$ columns $(c,a)$, $l$ columns $(c,b)$ and $m$ columns $(b,a)$. These are all the columns with the top letter larger than the bottom letter, since $a<b<c$. The top row has $A$ letters $a$, then $B$ letters $b$, then $C$ letters $c$. Choose the bottom row in three steps. The bottom row has $A$ letters $a$. Exactly $m$ of them stand under the letters $b$ of the top row and $k$ under the letters $c$, so $A-k-m$ stand under the letters $a$. The choices of the positions are $\binom{A}{A-k-m}$, $\binom Bm$ and $\binom Ck$ and they are independent. Now $k+m$ columns under the top letters $a$ and $B-m$ under the top letters $b$ are still free, in all $B+k$ columns. The bottom row has $B$ letters $b$, of which exactly $l$ stand under the letters $c$, so $B-l$ stand in the free columns under $a$ and $b$. This gives $\binom{B+k}{B-l}$ choices. The $C-k$ columns under the letters $c$ that do not hold an $a$ receive $l$ letters $b$ in $\binom{C-k}{l}$ ways. Every column still free gets the letter $c$. The bottom row then has $A$ letters $a$, $B$ letters $b$ and $C$ letters $c$, as required, and each choice gives a different arrangement. Hence the count is the product. $\blacksquare$

Table 3 gives the counts of all words with three letters $a$, two letters $b$ and three letters $c$ (560 words). A program counted the words by brute force and compared them with the formula for each triple $(k,l,m)$. The 23 triples that occur give the counts below (the table shows a selection of nine), and the counts of all 23 triples add to $560$. The formula gives $0$ for every other triple.

Table 3. The words with three $a$, two $b$ and three $c$, by the numbers $(k,l,m)$ of pairs `ca`, `cb`, `ba`.

| $(k,l,m)$ | $(0,0,0)$ | $(0,1,1)$ | $(0,2,2)$ | $(1,0,0)$ | $(1,1,1)$ | $(1,2,1)$ | $(2,0,0)$ | $(2,1,1)$ | $(3,0,0)$ |
|---|---|---|---|---|---|---|---|---|---|
| Count | 1 | 36 | 9 | 27 | 108 | 18 | 54 | 24 | 10 |

#### Primes and unique factorization

**Definition C5.5.1.2.11 (prime arrangement, TAOCP Section 5.1.2).** A nonnull arrangement $\pi$ is prime if every factorization $\pi=\alpha\star\beta$ has $\alpha=\epsilon$ or $\beta=\epsilon$. A factorization into primes of $\pi$ is a sequence $\sigma_1,\ldots,\sigma_t$ of primes with $\pi=\sigma_1\star\cdots\star\sigma_t$.

Node: 5.1.2-def-prime · Lean: not yet stated

*Explanation.* The definition is the one of a prime number, with the intercalation in place of the product. Lemma C5.5.1.2.12 says which arrangements are prime.

*Example 1.* The arrangement `dcab` $=(b\,c\,a\,d)$ is prime, by Lemma C5.5.1.2.12 below, because the cycle has four different letters.

*Example 2.* The arrangement `baa` is not prime. Its canonical factorization is $(b\,a)\star(a)$, with two nonnull factors. The arrangement `aa` $=(a)\star(a)$ is not prime either.

**Lemma C5.5.1.2.12 (the primes, TAOCP Section 5.1.2).** An arrangement is prime exactly when it is a cycle $(z_1\ldots z_m)$ with $m\ge1$ and different letters $z_1,\ldots,z_m$.

Node: 5.1.2-lem-prime · Lean: not yet stated

*Explanation.* So a prime is a cycle with no repeated letter, and by the explanation of Definition C5.5.1.2.5 it does not change when the word is rotated. The number of primes whose letters come from a set of $m$ letters is $\sum_{r=1}^{m}\binom mr(r-1)!$, because a subset of $r$ letters gives $(r-1)!$ different cycles. For $m=3$ this is $3+3+2=8$.

*Example 1.* The five primes with two or three of the letters $a,b,c$ are $(a\,b)$, $(a\,c)$, $(b\,c)$, $(a\,b\,c)$ and $(a\,c\,b)$. The cycles $(a\,b\,c)$ and $(a\,c\,b)$ are different arrangements: the groups are $G_a=b$, $G_b=c$, $G_c=a$ for the first and $G_a=c$, $G_b=a$, $G_c=b$ for the second.

*Example 2.* The cycle $(a\,b\,a)$ has the repeated letter $a$, so it is not prime. The walk from $a$ in `baa` takes $b$ and then $a$, so $\gamma_a=(b\,a)$ is a nonnull left factor that is not the whole arrangement, and indeed $(a\,b\,a)=$ `baa` $=(b\,a)\star(a)$.

*Proof.* Let $\pi=(z_1\ldots z_m)$ with different letters, and let $\pi=\alpha\star\beta$ with $\alpha\ne\epsilon$. Take a letter $y$ of $\alpha$. Every group of $\pi$ has one letter, and the walk from $y$ in $\pi$ follows $z_i\to z_{i+1}$ and visits all the letters of $\pi$ before it returns to $y$. So $\gamma_y$ has all the columns of $\pi$ and $\gamma_y=\pi$. By Lemma C5.5.1.2.7(c), $\gamma_y$ is a left factor of $\alpha$, so $\alpha$ has at least $m$ columns, and $\alpha$ is a left factor of $\pi$ with $m$ columns, hence $\alpha=\pi$ and $\beta=\epsilon$. So $\pi$ is prime.

Conversely, let $\pi$ be prime and let $y$ be a letter of $\pi$. The cycle $\gamma_y$ is a nonnull left factor, so $\gamma_y=\pi$ by the definition of a prime. If $y$ occurred twice in $\pi$, the cycle $\gamma_y$ would have $y$ only once (as its last letter, since the walk stops at its first return), so $\gamma_y\ne\pi$. Hence every letter of $\pi$ occurs once, and $\pi=\gamma_y=(x_1\ldots x_n\,y)$ has different letters. $\blacksquare$

**Lemma C5.5.1.2.13 (two different primes at the front, TAOCP Section 5.1.2, proof of Theorem C).** Let $\rho$ and $\sigma$ be different primes and let $\alpha,\beta$ be arrangements with $\rho\star\alpha=\sigma\star\beta$. Then $\rho$ and $\sigma$ have no letter in common, and there is an arrangement $\theta$ with $\alpha=\sigma\star\theta$ and $\beta=\rho\star\theta$.

Node: 5.1.2-lem-two-primes · Lean: not yet stated

*Explanation.* Two different primes that start the same arrangement commute, and after the exchange the rest is common. This is the step that gives the unique factorization.

*Example 1.* In the arrangement $(a\,b)\star(c\,d)\star(b\,e)\star(d\,f)=$ `baedcfbd`, take $\rho=(a\,b)$, $\sigma=(c\,d)$. Both are left factors. Then $\alpha=(c\,d)\star(b\,e)\star(d\,f)$, $\beta=(a\,b)\star(b\,e)\star(d\,f)$ and $\theta=(b\,e)\star(d\,f)$.

*Example 2.* The primes $(a\,b)$ and $(b\,c)$ have the letter $b$ in common. By the lemma, no arrangement has both of them as left factors: for such a $\pi$ the cycle $\gamma_b$ would be both $(a\,b)$ and $(c\,b)=(b\,c)$, and these are different cycles.

*Proof.* Let $\pi=\rho\star\alpha=\sigma\star\beta$. Suppose $\rho$ and $\sigma$ have a letter $y$ in common. Then $\rho$ and $\sigma$ are left factors of $\pi$ in which $y$ occurs. They are cycles of different letters, so each can be written with $y$ last, as $(x_1\ldots x_n\,y)$ with $x_i\ne y$. By Lemma C5.5.1.2.7(d) both equal $\gamma_y$, so $\rho=\sigma$, a contradiction. So $\rho$ and $\sigma$ have no letter in common.

Take a letter $x$ of $\rho$. The group $G_x(\pi)$ starts with $G_x(\rho)$, since $\pi=\rho\star\alpha$. Also $\pi=\sigma\star\beta$ and $\sigma$ has no letter $x$, so $G_x(\sigma)$ is empty and $G_x(\pi)=G_x(\beta)$. Hence $G_x(\rho)$ is a prefix of $G_x(\beta)$ for each letter $x$ of $\rho$, and it is empty (a prefix) for the other letters. By Lemma C5.5.1.2.6, $\beta=\rho\star\theta$ for some $\theta$. Then $\rho\star\alpha=\sigma\star\rho\star\theta=\rho\star\sigma\star\theta$, because $\sigma$ and $\rho$ commute (Theorem C5.5.1.2.4(e)). The left cancellation of Theorem C5.5.1.2.4(d) gives $\alpha=\sigma\star\theta$. $\blacksquare$

**Theorem C5.5.1.2.14 (factorization into primes, TAOCP Section 5.1.2, Theorem C).** Every arrangement of a multiset is a product $\sigma_1\star\cdots\star\sigma_t$ with $t\ge0$ of cycles that have no repeated letter. Any two such factorizations of the same arrangement can be changed into each other by a sequence of exchanges of two adjacent factors that have no letter in common.

Node: 5.1.2-thm-primes · Lean: not yet stated

*Explanation.* The factors are the primes of Lemma C5.5.1.2.12. The theorem says that the factorization is unique if the order of factors that commute is ignored. When any two primes of a factorization share a letter, there is only one order.

*Example 1.* The arrangement `baedcfbd` $=(a\,b)\star(c\,d)\star(b\,e)\star(d\,f)$ has six factorizations into primes. In each one $(a\,b)$ comes before $(b\,e)$, because both have the letter $b$, and $(c\,d)$ comes before $(d\,f)$, because both have $d$. All other pairs have no common letter. The six factorizations, found by interleaving the two chains, are

$(a\,b)(b\,e)(c\,d)(d\,f)$, $(a\,b)(c\,d)(b\,e)(d\,f)$, $(a\,b)(c\,d)(d\,f)(b\,e)$, $(c\,d)(a\,b)(b\,e)(d\,f)$, $(c\,d)(a\,b)(d\,f)(b\,e)$, $(c\,d)(d\,f)(a\,b)(b\,e)$.

Each can be changed into the next one by exchanges of adjacent factors with no common letter.

*Example 2.* The arrangement $(a\,b\,c)\star(c\,d)\star(a\,d)=$ `bdcadca` has only this factorization. The pairs of factors share the letters $c$, $d$ and $a$, so no exchange is possible.

*Proof.* Existence, by induction on the length of $\pi$. The null arrangement is the empty product. If $\pi\ne\epsilon$ is prime it is a product of one prime. If it is not prime, $\pi=\alpha\star\beta$ with $\alpha,\beta\ne\epsilon$, both shorter, and each has a factorization by the induction.

Uniqueness. Write $F\sim F'$ if two factorizations differ by exchanges of adjacent factors with no common letter. Use induction on the length of $\pi$. Let $F=(\sigma_1,\ldots,\sigma_t)$ and $G=(\tau_1,\ldots,\tau_s)$ be factorizations of $\pi$ with $\pi\ne\epsilon$. If $\sigma_1=\tau_1$, cancel it (Theorem C5.5.1.2.4(d)) and use the induction for the shorter arrangement. Otherwise, let $\alpha=\sigma_2\star\cdots\star\sigma_t$ and $\beta=\tau_2\star\cdots\star\tau_s$. By Lemma C5.5.1.2.13, $\sigma_1$ and $\tau_1$ have no common letter, and $\alpha=\tau_1\star\theta$, $\beta=\sigma_1\star\theta$. Let $(\theta_1,\ldots,\theta_u)$ be a factorization of $\theta$, which exists by the first part. Then $F'=(\sigma_1,\tau_1,\theta_1,\ldots,\theta_u)$ and $G'=(\tau_1,\sigma_1,\theta_1,\ldots,\theta_u)$ are factorizations of $\pi$ and $F'\sim G'$ by one exchange. Also $F$ and $F'$ start with $\sigma_1$ and, after cancelling it, they are two factorizations of the shorter arrangement $\alpha$, so $F\sim F'$ by the induction. In the same way $G\sim G'$. Hence $F\sim G$. $\blacksquare$

Table 4 uses Theorem C5.5.1.2.14 on a whole multiset. For each of the 90 arrangements of $\{a,a,b,b,c,c\}$ a program found all factorizations into primes (a factorization is a sequence of primes). It checked that any two factorizations of the same arrangement are joined by exchanges of adjacent primes with no common letter. The table shows how many arrangements have each number of factorizations. The arrangement $\mathtt{aabbcc}=(a)(a)(b)(b)(c)(c)$ has 90 factorizations, since the six primes are single letters and all $6!/(2!\,2!\,2!)=90$ orders are different sequences. The total number of factorizations over all 90 arrangements is $454$.

Table 4. The arrangements of $\{a,a,b,b,c,c\}$ by the number of factorizations into primes.

| Factorizations | 1 | 2 | 3 | 5 | 6 | 10 | 20 | 90 |
|---|---|---|---|---|---|---|---|---|
| Arrangements | 28 | 24 | 12 | 6 | 7 | 6 | 6 | 1 |

**Corollary C5.5.1.2.15 (arrangements with no equal column, two counts, TAOCP Section 5.1.2, eqs. (23) to (26)).** Write $N(A,B,C,m)$ for the number of arrangements of $\{A\cdot a,B\cdot b,C\cdot c\}$ whose two-line form has no column $(a,a)$, $(b,b)$ or $(c,c)$ and exactly $m$ columns $(a,b)$. Then $N(A,B,C,m)=\binom Am\binom{B}{C-A+m}\binom{C}{B-m}$ (1) and also $N(A,B,C,m)=\sum_{k}\frac{(C+m-k)!}{(m-k)!\,(C-A+m-k)!\,(C-B+m-k)!\,k!\,(A+B-C-2m+k)!}.$ (2) The sum runs over the integers $k$ for which all five factorial arguments are nonnegative.

Node: 5.1.2-cor-columns · Lean: not yet stated

*Explanation.* The first count chooses the columns. The second count uses the primes $(a\,b)$, $(a\,c)$, $(b\,c)$, $(a\,b\,c)$ and $(a\,c\,b)$, and Theorem C5.5.1.2.14. Their equality is an identity between sums of products of binomial coefficients.

*Example 1.* Take $(A,B,C)=(3,3,4)$ and $m=1$. Formula (1) gives $\binom31\binom{3}{2}\binom{4}{2}=3\cdot3\cdot6=54$. In formula (2), the term $k=0$ is $5!/(1!\,2!\,2!\,0!\,0!)=30$ and the term $k=1$ is $4!/(0!\,1!\,1!\,1!\,1!)=24$, and $30+24=54$.

*Example 2.* Take $(A,B,C)=(4,3,5)$ and $m=1$. Formula (1) gives $\binom41\binom{3}{2}\binom{5}{2}=4\cdot3\cdot10=120$. In formula (2), the term $k=0$ has $p=1$, $q=3$, $r=2$, $u=0$, $v=0$ and is $6!/(1!\,3!\,2!)=60$. The term $k=1$ has $p=0$, $q=2$, $r=1$, $u=1$, $v=1$ and is $5!/(2!\,1!\,1!\,1!)=60$. The sum is $120$.

*Proof.* Counts by columns. Let $\pi$ be an arrangement with no column $(x,x)$ and $m$ columns $(a,b)$. Write $n_{xy}$ for the number of columns $(x,y)$. The top letter $a$ occurs $A$ times, so $n_{ab}+n_{ac}=A$ and $n_{ab}=m$, hence $n_{ac}=A-m$. The bottom letter $b$ occurs $B$ times, so $n_{ab}+n_{cb}=B$, hence $n_{cb}=B-m$. Then $n_{ca}=C-n_{cb}=C-B+m$, from the top letter $c$. The bottom letter $a$ occurs $A$ times, so $n_{ba}=A-n_{ca}=A+B-C-m$. Finally $n_{bc}=B-n_{ba}=C-A+m$. So all nine counts are fixed by $A,B,C,m$. Under the top letters $a$ choose which of the $A$ columns have the bottom letter $b$ ($\binom Am$ ways, the others get $c$). Under the top letters $b$ choose which of the $B$ columns have the bottom letter $c$ ($\binom{B}{C-A+m}$ ways, the others get $a$). Under the top letters $c$ choose which of the $C$ columns have the bottom letter $b$ ($\binom{C}{B-m}$ ways, the others get $a$). The three choices are independent and different choices give different arrangements. This is formula (1).

Counts by primes. A prime factor of such an arrangement has no column $(x,x)$, because the columns of the product are the columns of the factors (Theorem C5.5.1.2.4(a)). So the prime factors are among the five primes above. Any two of them have a common letter, since two subsets of size at least two of a set with three letters meet. By Theorem C5.5.1.2.14 the factorization is a unique sequence. Let the numbers of the five primes in the sequence be $p$ for $(a\,b)$, $q$ for $(a\,c)$, $r$ for $(b\,c)$, $u$ for $(a\,b\,c)$ and $v$ for $(a\,c\,b)$. The column $(a,b)$ occurs in $(a\,b)$ and in $(a\,b\,c)$, so $p+u=m$. The column $(c,a)$ occurs in $(a\,c)$ and in $(a\,b\,c)$, so $q+u=n_{ca}=C-B+m$. The column $(b,c)$ occurs in $(b\,c)$ and in $(a\,b\,c)$, so $r+u=C-A+m$. The column $(a,c)$ occurs in $(a\,c)$ and in $(a\,c\,b)$, so $q+v=A-m$. With $u=k$ these give $p=m-k$, $q=C-B+m-k$, $r=C-A+m-k$ and $v=A+B-C-2m+k$. The two remaining column counts, $n_{ba}=p+v$ and $n_{cb}=r+v$, also hold for these values. The sequence has $p+q+r+u+v=C+m-k$ primes. Each arrangement of these primes gives an arrangement $\pi$, and different sequences give different arrangements. The number of sequences for the given $k$ is the multinomial coefficient in (2). Summing over $k$ gives (2). $\blacksquare$

Table 5 compares the three numbers for each $m$: a brute-force count over all arrangements, formula (1) and formula (2). For $(A,B,C)=(3,3,4)$ the program ran over the $10!/(3!\,3!\,4!)=4200$ arrangements, and for $(4,3,5)$ over the $12!/(4!\,3!\,5!)=27720$ arrangements. The three numbers agree in every row. For larger $m$ the count is $0$ in both rows.

Table 5. The number $N(A,B,C,m)$ of arrangements with no equal column and $m$ columns $(a,b)$.

| $(A,B,C)$ | $m=0$ | $m=1$ | $m=2$ | $m=3$ | Total |
|---|---|---|---|---|---|
| $(3,3,4)$ | 12 | 54 | 12 | 0 | 78 |
| $(4,3,5)$ | 30 | 120 | 30 | 0 | 180 |

#### The size of the count: the asymptotic step

Plan. The number of arrangements of a multiset with $k$ letters, each occurring $m$ times, is the multinomial coefficient $(km)!/(m!)^k$ of Theorem C5.5.1.2.2. For a fixed $k$ and a large $m$ the coefficient is close to $k^{km}$, the number of all words of length $km$ on $k$ letters, divided by a power of $m$. The proof inserts Stirling's formula with its first correction into the three factorials. There is no generating function in this step. The exact values come first from Theorem C5.5.1.2.2.

**Theorem C5.5.1.2.16 (the size of the multinomial coefficient, added by C5).** For a fixed $k\ge2$,

$$\frac{(km)!}{(m!)^k}=k^{km+1/2}(2\pi m)^{-(k-1)/2}\left(1-\frac{k^2-1}{12km}+O(m^{-2})\right)\qquad(m\to\infty).$$

Node: 5.1.2-thm-size · Lean: not yet stated

*Explanation.* The factor $k^{km}$ is the number of words of length $km$, and the rest is the share of the words that have every letter exactly $m$ times. This share is of order $m^{-(k-1)/2}$: each of the $k-1$ free counts must hit its mean $m$, and each is spread over a range of order $\sqrt m$.

*Example 1.* For $k=2$ the formula gives $\binom{2m}{m}\approx 2^{2m+1/2}(2\pi m)^{-1/2}=4^m/\sqrt{\pi m}$. The first correction factor is $1-3/(24m)=1-1/(8m)$, which is the known expansion of the central binomial coefficient.

*Example 2.* For $k=3$ and $m=4$: the exact value is $12!/(4!)^3=34650$, and the leading term is $3^{12.5}(8\pi)^{-1}\approx36624.8$. The ratio is $0.9461$, and the predicted ratio $1-2/(9\cdot4)=0.9444$ differs from it by $0.002$.

*Proof.* Stirling's formula with its first correction is $n!=\sqrt{2\pi n}\,(n/e)^n\,(1+1/(12n)+O(n^{-2}))$. Put $n=km$ in the numerator and $n=m$ in each of the $k$ factors of the denominator. The powers of $e$ cancel because $km=k\cdot m$. The powers of $m$ give $(km)^{km}/m^{km}=k^{km}$. The square roots give $\sqrt{2\pi km}/(2\pi m)^{k/2}=k^{1/2}(2\pi m)^{-(k-1)/2}$. So the leading term is $k^{km+1/2}(2\pi m)^{-(k-1)/2}$. The correction factor is $(1+\frac1{12km})(1+\frac1{12m})^{-k}=1+\frac1{12km}-\frac k{12m}+O(m^{-2})=1-\frac{k^2-1}{12km}+O(m^{-2})$. $\blacksquare$

Table 6 gives the exact numbers for $k=3$ and the two approximations. The ratio of the exact value to the leading term approaches $1$ as the theorem predicts, and it follows the factor $1-2/(9m)$ closely.

Table 6. The multinomial coefficient $(3m)!/(m!)^3$ and its approximation.

| $m$ | Exact value | Leading term | Exact / leading | $1-2/(9m)$ |
|---|---|---|---|---|
| 1 | 6 | 7.4 | 0.8061 | 0.7778 |
| 2 | 90 | 100.5 | 0.8957 | 0.8889 |
| 3 | 1680 | 1808.6 | 0.9289 | 0.9259 |
| 4 | 34650 | 36624.8 | 0.9461 | 0.9444 |
| 5 | 756756 | 791096.7 | 0.9566 | 0.9556 |
| 6 | 17153136 | 17799675.9 | 0.9637 | 0.9630 |
| 7 | 399072960 | 411935355.5 | 0.9688 | 0.9683 |
| 8 | 9465511770 | 9731972773.9 | 0.9726 | 0.9722 |

### Algorithms and programs

**Algorithm C5.5.1.2.17 (intercalation of two words in one pass, added by C5).** Input: two arrangements $\alpha$ and $\beta$ over the letters $1,\ldots,k$, as words. Output: the arrangement $\alpha\star\beta$.

Node: 5.1.2-alg-intercalation · Lean: not yet stated

*The idea.* By Definition C5.5.1.2.3, the group of a letter $z$ in the product is the group of $z$ in $\alpha$, followed by the group of $z$ in $\beta$. So the program builds the groups of each factor as queues, one queue for each letter, and then writes the queues out in the order of the letters, the queue of $\alpha$ first.

*The steps.*

```text
procedure Intercalate(alpha, beta):
    for z <- 1 to k: QA[z] <- empty queue; QB[z] <- empty queue
    top <- alpha sorted by counting sort            # top row of alpha
    for i <- 1 to |alpha|: append alpha[i] to QA[top[i]]
    top <- beta sorted by counting sort
    for i <- 1 to |beta|: append beta[i] to QB[top[i]]
    out <- empty word
    for z <- 1 to k:
        append the whole of QA[z] to out
        append the whole of QB[z] to out
    return out
```

*A worked run.* Let $k=3$ with $a=1$, $b=2$, $c=3$. Take $\alpha=$ `bcab` and $\beta=$ `cabb`. The top row of $\alpha$ is $a\,b\,b\,c$, so $QA[a]=b$, $QA[b]=c\,a$, $QA[c]=b$. The top row of $\beta$ is also $a\,b\,b\,c$, so $QB[a]=c$, $QB[b]=a\,b$, $QB[c]=b$. The output is, for $z=a$: $b$, $c$; for $z=b$: $c$, $a$, $a$, $b$; for $z=c$: $b$, $b$. The result is `bccaabbb`, which is $\alpha\star\beta$.

*Correctness.* Invariant: after the two loops that fill the queues, $QA[z]$ is the group $G_z(\alpha)$ and $QB[z]$ is $G_z(\beta)$ for every letter $z$. The loops visit the positions from left to right, and the queue of the top letter $top[i]$ receives the bottom letter $\alpha[i]$, so each queue keeps the order of the positions. By Definition C5.5.1.2.3 the word $G_1(\alpha\star\beta)G_2(\alpha\star\beta)\cdots$ with $G_z(\alpha\star\beta)=G_z(\alpha)G_z(\beta)$ is the product. The last loop writes this word.

*Cost.* The two counting sorts take $O(|\alpha|+k)$ and $O(|\beta|+k)$ steps. The loops that fill the queues take $|\alpha|$ and $|\beta|$ steps. The output loop takes $k+|\alpha|+|\beta|$ steps. The total is $O(|\alpha|+|\beta|+k)$, and for the run above it is $4+4$ letters and $3$ queues of each kind.

**Algorithm C5.5.1.2.18 (the canonical cycles by queues, added by C5).** Input: an arrangement $\pi$ over the letters $1,\ldots,k$. Output: the canonical cycles $\gamma_1,\ldots,\gamma_t$ of Theorem C5.5.1.2.8, as words, in order.

Node: 5.1.2-alg-canonical · Lean: not yet stated

*The idea.* Build the groups of $\pi$ as queues. Take the smallest letter $y$ that still has an unused group letter, and walk from $y$ as in Lemma C5.5.1.2.7: at the letter $z$ remove the first letter of the queue of $z$, write it down and move to it, until the letter written is $y$. The written word is the next cycle. Repeat until all queues are empty.

*The steps.*

```text
procedure CanonicalCycles(pi):
    for z <- 1 to k: Q[z] <- empty queue
    top <- pi sorted by counting sort
    for i <- 1 to n: append pi[i] to Q[top[i]]
    cycles <- empty list;  s <- 1;  left <- n
    while left > 0:
        while Q[s] is empty: s <- s + 1          # smallest letter still unused
        y <- s;  cur <- y;  word <- empty word
        repeat:
            w <- remove the first letter of Q[cur];  left <- left - 1
            append w to word;  cur <- w
        until w = y
        append word to cycles
    return cycles
```

*A worked run.* Let $\pi=$ `dbacbacd`, with $a<b<c<d$. The top row is $a\,a\,b\,b\,c\,c\,d\,d$, and the queues are $Q[a]=d\,b$, $Q[b]=a\,c$, $Q[c]=b\,a$, $Q[d]=c\,d$. First round: $s=a$. From $a$ remove $d$, from $d$ remove $c$, from $c$ remove $b$, from $b$ remove $a$, which is $y$. The cycle is `dcba`. The queues are now $Q[a]=b$, $Q[b]=c$, $Q[c]=a$, $Q[d]=d$ and $left=4$. Second round: $s=a$ again. From $a$ remove $b$, from $b$ remove $c$, from $c$ remove $a$. The cycle is `bca`, and $left=1$. Third round: the queues of $a$, $b$ and $c$ are empty, so $s$ moves to $d$. From $d$ remove $d$, which is $y$. The cycle is `d`. The result is $(d\,c\,b\,a)(b\,c\,a)(d)$, with last letters $a\le a\le d$, and $\pi'=$ `dcbabcad`.

*Correctness.* Invariant: at the start of each round, the queues hold the groups of the arrangement $\rho$ that remains, where $\pi$ is the intercalation of the cycles found so far and $\rho$. In the round, the walk is the walk of Lemma C5.5.1.2.7 in $\rho$ from its smallest letter $y$ (the letter $s$), and the removed letters are the columns of $\gamma_y$. By that lemma $\gamma_y$ is a left factor of $\rho$, so after the round the queues hold the groups of the new remainder. The letter $s$ is the smallest letter of $\rho$, because the queues of the smaller letters are empty and removing letters never fills a queue. By Theorem C5.5.1.2.8 the cycles found are the canonical ones.

*Cost.* Every pass of the inner loop removes one letter, so the loop runs $n$ times in all. The pointer $s$ never moves back, so it moves at most $k-1$ times. The counting sort and the queues take $O(n+k)$. The total is $O(n+k)$ steps. For the run above, $n=8$ and the inner loop runs $4+3+1=8$ times.

**Algorithm C5.5.1.2.19 (the arrangement from the word $\pi'$, added by C5).** Input: a word $\omega$ that is an arrangement of a multiset over $1,\ldots,k$. Output: the arrangement $\pi$ with $\pi'=\omega$, the inverse of the map of Theorem C5.5.1.2.9.

Node: 5.1.2-alg-from-word · Lean: not yet stated

*The idea.* Cut $\omega$ after the first occurrence of its smallest letter, cut the rest in the same way, and so on, to get the cycles. Then intercalate the cycles. Since the product is the stable merge of the columns, it is enough to add the columns of each cycle, in the order of the cycles, to the queue of their top letter.

*The steps.*

```text
procedure FromWord(omega):
    for z <- 1 to k: Q[z] <- empty queue
    rest <- omega
    while rest is not empty:
        y <- the smallest letter of rest;  j <- position of the first y in rest
        c <- rest[1..j];  rest <- rest[j+1..]
        for i <- 1 to j - 1: append c[i+1] to Q[c[i]]      # column c[i] over c[i+1]
        append c[1] to Q[c[j]]                             # closing column
    return Q[1] followed by Q[2] ... followed by Q[k]
```

*A worked run.* Let $\omega=$ `bccadbab`, with $a<b<c<d$. The smallest letter is $a$, first at position 4, so the first cycle is `bcca`. Its columns are $b\to c$, $c\to c$, $c\to a$ and the closing column $a\to b$: $Q[b]=c$, $Q[c]=c\,a$, $Q[a]=b$. The rest is `dbab`, the smallest letter is $a$ at position 3, so the cycle is `dba`. Its columns are $d\to b$, $b\to a$ and $a\to d$: $Q[d]=b$, $Q[b]=c\,a$, $Q[a]=b\,d$. The rest is `b`, the cycle `b` with the closing column $b\to b$: $Q[b]=c\,a\,b$. The output is $Q[a]Q[b]Q[c]Q[d]=bd\;cab\;ca\;b=$ `bdcabcab`. This is the arrangement of Example 1 of Theorem C5.5.1.2.9.

*Correctness.* Invariant: after the first $i$ cycles have been handled, the queues are the groups of the intercalation of these $i$ cycles, since appending to a queue puts the new column behind the earlier columns of the same top letter, which is the stable order of Definition C5.5.1.2.3. The cutting rule returns the cycles of the canonical factorization, as shown in the proof of Theorem C5.5.1.2.9. After the last cycle the queues are the groups of $\pi$. A program ran Algorithms C5.5.1.2.18 and C5.5.1.2.19 against each other on every arrangement of $\{a,a,b,b,c,c\}$, $\{a,a,b,b,b,c,c,d\}$, $\{a,b,c,d,e\}$ and $\{a,a,a,b\}$ and found $\mathrm{FromWord}(\pi')=\pi$ each time.

*Cost.* The cutting loop reads each letter of $\omega$ once, and the smallest letter of the rest can be found with a pointer over the letters in $O(n+k)$ steps in all, using the counts of the letters that remain. Each letter makes one append. The total is $O(n+k)$.

### The exercises

The table lists the 24 exercises of Section 5.1.2. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column says that X3 has no solution of these exercises yet. The exercises that bear on this chapter are 1 to 3 (the laws of the product), 4 and 5 (the canonical factorization and the theorem of the columns), 6 to 7 and 12 to 13 (counts by columns and pairs), 8 to 11 and 15 (factorizations and cycles), 14 (the inverse), 16 to 18 (the inversions of a multiset), and 19 to 24 (the Möbius function, the master theorem and further counts).

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.1.2-1 | 05 | M | whether the intercalation of two arrangements is an arrangement of the union | `TAOCP.S5_1_2.Ex1.solved` | not yet in X3 |
| 5.1.2-2 | 10 |  | the intercalation with the two factors in the other order | not yet stated | not yet in X3 |
| 5.1.2-3 | 13 | M | whether two arrangements that commute must have no common letter | not yet stated | not yet in X3 |
| 5.1.2-4 | 11 | M | the canonical factorization when the order of the letters is reversed | not yet stated | not yet in X3 |
| 5.1.2-5 | 23 | M | what remains of the theorem of the columns when the strict inequality is weakened | not yet stated | not yet in X3 |
| 5.1.2-6 | 15 | M | words of two letters with a given number of letters $a$ preceded by $b$ | `TAOCP.S5_1_2.Ex6.statement` | not yet in X3 |
| 5.1.2-7 | 21 | M | the words of the corollary on adjacent pairs, split by their first letter | not yet stated | not yet in X3 |
| 5.1.2-8 | 20 | ▶ | all factorizations of an arrangement into two factors | not yet stated | not yet in X3 |
| 5.1.2-9 | 33 |  | programs for the factorizations of the first and third theorems | not yet stated | not yet in X3 |
| 5.1.2-10 | 30 | ▶ M | a linear order on the primes that makes the factorization unique | not yet stated | not yet in X3 |
| 5.1.2-11 | 26 | ▶ M | factorizations into primes and topological sorting | not yet stated | not yet in X3 |
| 5.1.2-12 | 16 | M | the cycle counts of the four-letter case follow from the column counts | not yet stated | not yet in X3 |
| 5.1.2-13 | 21 | M | arrangements of six letters with two forbidden adjacent pairs | not yet stated | not yet in X3 |
| 5.1.2-14 | 30 | M | the inverse of an arrangement of a multiset by exchanging the rows | not yet stated | not yet in X3 |
| 5.1.2-15 | 25 | ▶ M | a digraph criterion for an arrangement to be a cycle | not yet stated | not yet in X3 |
| 5.1.2-16 | 35 | M | the generating function of the inversions of a multiset as a $z$-multinomial coefficient | `TAOCP.S5_1_2.Ex16.solved` | not yet in X3 |
| 5.1.2-17 | 24 | M | the mean and the deviation of the inversions of a multiset | `TAOCP.S5_1_2.Ex17.statement` | not yet in X3 |
| 5.1.2-18 | 30 | M | the index and the inversions of a multiset arrangement | `TAOCP.S5_1_2.Ex18.statement` | not yet in X3 |
| 5.1.2-19 | 28 | HM | the Möbius function of arrangements and its sum over left factors | not yet stated | not yet in X3 |
| 5.1.2-20 | 33 | ▶ HM | a proof of the master theorem of MacMahon by the Möbius function | not yet stated | not yet in X3 |
| 5.1.2-21 | 21 | M | arrangements in which each letter is at least the previous one minus $d$ | not yet stated | not yet in X3 |
| 5.1.2-22 | 30 | M | pairs of arrangements and a weight sum over a multiset | not yet stated | not yet in X3 |
| 5.1.2-23 | 23 | M | the strands of recombined bases, even against odd differences | `TAOCP.S5_1_2.Ex23.statement` | not yet in X3 |
| 5.1.2-24 | 27 |  | sorting two-line arrays with respect to a relation on unordered pairs | not yet stated | not yet in X3 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_1_2.lean`, in the namespace `TAOCP.S5_1_2`. It has no `sorry`. An arrangement of a multiset is a word `Fin n → Fin m`, and `content` counts the places that hold a letter. The file defines the number of inversions of a word (`inv`), the $q$-integers and $q$-factorials (`qInt`, `qFact`) and the generating function of the inversions over the words of a given content (`genFun`). Its main theorem is `genFun_mul_prod`, the $q$-multinomial theorem, which is the content of Exercise 5.1.2-16. From it follows `card_words`, which says that the number of words with a given content is the multinomial coefficient `Nat.multinomial`: this is Theorem C5.5.1.2.2. The intercalation product, the canonical factorization, the factorization into primes, the columns and adjacent pairs, the size of the multinomial coefficient and the three algorithms are not stated. Exercises 5.1.2-1 and 5.1.2-16 are stated in `TAOCP/Problems/S5_1_2/` and proved in `TAOCP/Solutions/S5_1_2/`, as `TAOCP.S5_1_2.Ex1.solved` and `TAOCP.S5_1_2.Ex16.solved`. Exercises 5.1.2-6, 5.1.2-17, 5.1.2-18 and 5.1.2-23 are only stated, as `statement` in the namespace `TAOCP.S5_1_2.Ex<n>`. The other exercises are not stated. Mathlib has the multinomial coefficient as `Nat.multinomial`, with `Nat.multinomial_spec`, and the Stirling numbers of the first kind as `Nat.stirlingFirst`. A search of Mathlib for the intercalation of multiset arrangements, for the canonical factorization and for the two-line form found nothing.

### Notes and history

The count of the arrangements of a multiset is old. It appears in the Lilavati of Bhaskara (about 1150), and Mersenne stated it without proof in 1636. Prestet (1675) and Wallis (1685) gave it for a general multiset. MacMahon proved the correspondence of Theorem C5.5.1.2.9 for two letters in his book of 1915, and with a nonconstructive argument for three letters. Foata proved the general case by a construction in 1964 and introduced the intercalation product in 1965. The unique factorization into primes up to the order of commuting factors is of the same kind as the theory of traces and of heaps of pieces, which came later.
