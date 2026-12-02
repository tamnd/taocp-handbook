---
title: Hash functions
follows: "6.4"
nodes: ["6.4-(1)", "6.4-(2)", "6.4-(4)", "6.4-(6)", "Theorem 6.4S", "6.4-(7)", "6.4-(9)", "TADH06GN8Q", "6.4-(10)", "TADVF8YT03", "6.4-alg-string-division", "6.4-(5)", "6.4-alg-poly-remainder", "6.4-alg-table-sum"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Hash functions

### Overview

A hash function turns a key into the number of a cell. A good one spreads the keys of a real file nearly as well as a random choice would, and it costs a few instructions. This part defines the function and its collisions, studies the two classical functions (the remainder modulo $M$ and the fractional part of a multiple), and proves the theorem on the points $\{n\theta\}$ that explains why the golden ratio is a good multiplier. It then treats keys with several characters, with a family of random tables whose collision probability is exactly $1/M$, and with the remainder of a polynomial over the field of two elements. The next files use only the model of a random function, so this part is the only place where the real keys appear.

### The ideas

**A function and a rule.** The function $h$ maps every key to one of $M$ cells. The rule for two keys in the same cell is the topic of the other files. The best function for a fixed set of keys has no collision, but it needs a search of its own, so a program uses a fast function that is good on average.

**Bad moduli.** The remainder $K\bmod M$ keeps only what $M$ lets through. If $M$ has a large common factor with the gaps between the keys, only a few cells are used. If $M$ divides $r\pm1$ for the radix $r$ of the characters, the remainder only adds up the characters.

**Multiplication.** Write $\{x\}$ for $x-\lfloor x\rfloor$. The function $\lfloor M\{AK/w\}\rfloor$ with a multiplier $A$ near $0.618w$ sends consecutive keys to points that are well apart. This is the theorem on the three gaps.

**Tables.** For a key of several characters, a table of random values for each position gives a collision probability of exactly $1/M$ for each pair of keys, whatever the keys are.

### Definitions, results and proofs

**Definition C6.6.4.1 (hash function, TAOCP eq. 6.4(1)).** Let $M\ge1$. A *hash function* is a map $h$ from the set of keys to $\{0,1,\ldots,M-1\}$. Two different keys $K\ne K'$ *collide* when $h(K)=h(K')$. A table with $M$ cells that holds $N$ keys has the *load factor* $\alpha=N/M$.

Node: 6.4-(1) · Lean: not yet stated

*Explanation.* The load factor is the one number that the analysis of the next files uses. A table is never full in the sense $\alpha=1$ for the open methods, and it can have $\alpha>1$ for chaining.

*Example.* Take $M=9$ and $h(K)=K\bmod9$. The keys $20,31,47$ go to the cells $2,4,2$. The keys $20$ and $47$ collide, and the load factor is $3/9=1/3$.

*Example.* Let five keys fall in a table of $M=7$ cells, each cell with probability $1/7$ and independently. The probability of no collision is $7\cdot6\cdot5\cdot4\cdot3/7^5=2520/16807\approx0.150$. So a collision is likely already at $\alpha=5/7$, and every method needs a rule for it.

**Proposition C6.6.4.2 (the division method and its moduli, TAOCP eq. 6.4(2)).** Let $h(K)=K\bmod M$. Let $d\ge1$, let $g=\gcd(d,M)$, and let $K_j=K_0+jd$ for $j\ge0$. Then $h(K_0),h(K_1),\ldots$ has period $M/g$, the values of one period are different, and they are the $M/g$ numbers $\equiv K_0\pmod g$ in $\{0,\ldots,M-1\}$. Now let the key be a string of digits $x_{k-1}\ldots x_0$ in the radix $r$, and let $K=\sum x_ir^i$. If $r\equiv1\pmod M$, then $h(K)=(\sum x_i)\bmod M$. If $r\equiv-1\pmod M$, then $h(K)=(\sum(-1)^ix_i)\bmod M$.

Node: 6.4-(2) · Lean: not yet stated

*Explanation.* The first claim says that a modulus with a common factor with the step of an arithmetic progression of keys loses a factor $g$ of the table. The second says that a modulus that divides $r-1$ or $r+1$ makes all permutations of the digits collide. So a prime that divides neither $r^k-a$ nor $r^k+a$ for small $k$ and $a$ is a safe choice.

*Example.* Let $d=8$ and $K_0=8$, with the ten keys $8,16,\ldots,80$. For $M=16$ the gcd is $g=8$ and $M/g=2$, and the cells are $8,0,8,0,\ldots$: only the two cells $0$ and $8$ are used. For $M=17$ we have $g=1$, and the ten keys fall into ten different cells ($8,16,7,15,6,14,5,13,4,12$).

*Example.* Let $r=256$ and $M=17$, so $r\equiv1\pmod{17}$. The two-letter keys AB and BA have the codes $65\cdot256+66=16706$ and $66\cdot256+65=16961$. Both have the remainder $12$. Let $r=100$ and $M=101$, so $r\equiv-1$. The keys with the digit pairs $12\,34$ and $23\,45$ are $1234$ and $2345$, and both have the remainder $22$, because $34-12=45-23$.

*Proof.* Let $j,j'\ge0$. Then $K_j\equiv K_{j'}\pmod M$ iff $M$ divides $(j-j')d$ iff $M/g$ divides $(j-j')\,d/g$. Since $\gcd(M/g,d/g)=1$, this holds iff $M/g$ divides $j-j'$. So the values repeat with the period $M/g$ and are different inside a period. Each value is $\equiv K_0\pmod g$ because $g$ divides $M$ and $d$. There are exactly $M/g$ numbers in $\{0,\ldots,M-1\}$ with this property, and a period has $M/g$ different values, so a period holds all of them. For the digits: if $r\equiv1$ then $r^i\equiv1$, and if $r\equiv-1$ then $r^i\equiv(-1)^i$. Sum the congruences. $\square$

**Definition C6.6.4.3 (the multiplication method, TAOCP eq. 6.4(4)).** Let $w$ be the word size and let $A$ be an integer with $\gcd(A,w)=1$. The hash function with the table size $M$ is $h(K)=\lfloor M\{AK/w\}\rfloor=\lfloor M\,(AK\bmod w)/w\rfloor$. For $w=2^b$ and $M=2^m$ it is the number made by the $m$ leading bits of the $b$-bit number $AK\bmod w$.

Node: 6.4-(4) · Lean: not yet stated

*Explanation.* The product $AK$ is computed in a word, and the high part overflows. What remains is the fraction $\{AK/w\}$, and $h$ cuts the unit interval into $M$ equal parts. On a computer with a fast multiplication the function costs less than a division.

*Example.* Let $w=1024$, $m=4$ (so $M=16$) and $A=633$, which is the nearest integer to $0.6180340\,w$ and is odd. The table lists $AK$, the remainder modulo $1024$ and its leading four bits, that is, the quotient of the remainder by $64$.

| $K$ | $AK$ | $AK\bmod1024$ | $h(K)$ |
|---|---|---|---|
| 100 | 63300 | 836 | 13 |
| 101 | 63933 | 445 | 6 |
| 102 | 64566 | 54 | 0 |
| 103 | 65199 | 687 | 10 |
| 104 | 65832 | 296 | 4 |
| 105 | 66465 | 929 | 14 |
| 106 | 67098 | 538 | 8 |
| 107 | 67731 | 147 | 2 |
| 108 | 68364 | 780 | 12 |
| 109 | 68997 | 389 | 6 |

The ten consecutive keys use nine cells. Only $K=101$ and $K=109$ collide, in the cell $6$.

*Example.* With the same $w$ and $m=2$ (so $M=4$) and $A=632$, which is even, the keys $K=0,128,256,\ldots$ all have $AK\equiv0\pmod{1024}$, because $632\cdot128=80896=79\cdot1024$. The condition $\gcd(A,w)=1$ is needed.

**Proposition C6.6.4.4 (the scrambling function, TAOCP eq. 6.4(6)).** Let $\gcd(A,w)=1$. The map $K\mapsto AK\bmod w$ is a bijection of $\{0,\ldots,w-1\}$. Its inverse is $K\mapsto A'K\bmod w$ where $AA'\equiv1\pmod w$. If $\gcd(A,w)>1$, the map is not injective.

Node: 6.4-(6) · Lean: not yet stated

*Explanation.* The bijection loses no information before the cut to $m$ bits. It is useful alone as a *scrambling function* that makes the keys look random, for example before the insertion in a binary tree of 6.2.2.

*Example.* For $w=1024$ and $A=633$ the inverse is $A'=969$, because $633\cdot969=613377=599\cdot1024+1$. The key $100$ goes to $836$, and $969\cdot836\bmod1024=100$.

*Example.* For $A=632$ and $w=1024$ the gcd is $8$, and the keys $0$ and $128$ both go to $0$.

*Proof.* If $\gcd(A,w)=1$, the extended Euclid algorithm gives $A'$ with $AA'\equiv1$. Then $A'(AK)\equiv K\pmod w$, so the map has a left inverse, and a map of a finite set to itself with a left inverse is a bijection. If $g=\gcd(A,w)>1$, then $A\cdot(w/g)=(A/g)\,w\equiv0\pmod w$, so the keys $0$ and $w/g$ have the same image. $\square$

**Theorem C6.6.4.5 (the three gap theorem, TAOCP Theorem 6.4S).** Let $\theta$ be irrational and $n\ge0$. Place the points $\{\theta\},\{2\theta\},\ldots,\{n\theta\}$ in the segment $[0,1]$. The $n+1$ segments between neighbours (the ends $0$ and $1$ count as points) have at most three different lengths. The next point $\{(n+1)\theta\}$ falls in a segment of the largest length.

Node: Theorem 6.4S · Lean: not yet stated

*Explanation.* The theorem says that the keys $K,K+1,K+2,\ldots$, hashed by the multiplication method with $A/w\approx\theta$, are spread without a large hole or a crowd. The golden ratio $\tau=(\sqrt5-1)/2$ is the best choice, because the gaps then stay as even as possible.

*Example.* Take $\theta=\tau\approx0.6180340$. The table lists, for each $n$, the lengths of the $n+1$ segments with their numbers, and the length of the segment that holds the point $\{(n+1)\tau\}$.

| $n$ | segments (length $\times$ number) | segment of the next point |
|---|---|---|
| 0 | 1.0000 $\times$ 1 | 1.0000 |
| 1 | 0.6180 $\times$ 1, 0.3820 $\times$ 1 | 0.6180 |
| 2 | 0.3820 $\times$ 2, 0.2361 $\times$ 1 | 0.3820 |
| 3 | 0.3820 $\times$ 1, 0.2361 $\times$ 2, 0.1459 $\times$ 1 | 0.3820 |
| 4 | 0.2361 $\times$ 3, 0.1459 $\times$ 2 | 0.2361 |
| 5 | 0.2361 $\times$ 2, 0.1459 $\times$ 3, 0.0902 $\times$ 1 | 0.2361 |
| 6 | 0.2361 $\times$ 1, 0.1459 $\times$ 4, 0.0902 $\times$ 2 | 0.2361 |
| 7 | 0.1459 $\times$ 5, 0.0902 $\times$ 3 | 0.1459 |
| 8 | 0.1459 $\times$ 4, 0.0902 $\times$ 4, 0.0557 $\times$ 1 | 0.1459 |

Each row has at most three lengths, and the last column is the largest length of the row.

*Example.* A check by a program for $n\le3000$ and for $\theta=\sqrt2-1$, $\sqrt3-1$ and $\tau$ finds at most three lengths for every $n$, and finds the next point in a segment of the largest length every time.

*Plan of the proof.* Work on the circle $\mathbb R/\mathbb Z$ with the $n+1$ points $0,\theta,\ldots,n\theta$, which has the same $n+1$ segments. Let $\delta_p$ be the smallest distance from $0$ to a point on its right (reached by the point $p\theta$), and $\delta_q$ the smallest distance on its left (reached by $q\theta$). Show that $p+q>n$, then find the right neighbour of each point $j\theta$ in three cases.

*Proof.* Let $n\ge1$. For $1\le m\le n$ the number $\{m\theta\}$ is the distance from $0$ to $m\theta$ on its right, and $1-\{m\theta\}$ is the distance on its left. All these numbers are positive and different (an equality would make $\theta$ rational). Let $p$ be the index in $[1,n]$ of the smallest $\{m\theta\}$, and $q$ the index of the smallest $1-\{m\theta\}$. Put $\delta_p=\{p\theta\}$ and $\delta_q=1-\{q\theta\}$. Then $p\theta\equiv\delta_p$ and $q\theta\equiv-\delta_q\pmod1$.

First, $p+q>n$. If $p+q\le n$, then $(p+q)\theta\equiv\delta_p-\delta_q$. For $\delta_p>\delta_q$ this is a right distance smaller than $\delta_p$, and for $\delta_p<\delta_q$ it is a left distance smaller than $\delta_q$. Both contradict the choice of $p$ and $q$. The case $\delta_p=\delta_q$ gives $(p+q)\theta\in\mathbb Z$, which is impossible.

The right neighbour of the point $j\theta$ is at the distance
$$d_j=\min\Big(\min_{1\le m\le n-j}\{m\theta\},\ \min_{1\le s\le j}(1-\{s\theta\})\Big),$$
because the points to the right of $j\theta$ at distance $\{m\theta\}$ are the $k\theta$ with $k=j+m\le n$, and those at distance $1-\{s\theta\}$ are the $k\theta$ with $k=j-s\ge0$. There are three cases.

Case (a): $j\le n-p$. Then $j<q$, because $p+q>n$. The first minimum is $\delta_p$. Suppose $1-\{s\theta\}<\delta_p$ for some $s\le j$. Put $\varepsilon=1-\{s\theta\}$, so $s\theta\equiv-\varepsilon$. Then $(p+s)\theta\equiv\delta_p-\varepsilon$ is a right distance in $(0,\delta_p)$ with $p+s\le p+j\le n$. This contradicts the choice of $p$. So $d_j=\delta_p$.

Case (b): $j\ge q$. The second minimum is $\delta_q$. Suppose $\{m\theta\}<\delta_q$ for some $m\le n-j$. Then $(q+m)\theta\equiv\{m\theta\}-\delta_q$ is a left distance in $(0,\delta_q)$ with $q+m\le q+n-j\le n$. This contradicts the choice of $q$. So $d_j=\delta_q$.

Case (c): $n-p<j<q$. The point $k\theta$ with $k=j+p-q$ has $1\le k<p\le n$ and lies at the right distance $\delta_p+\delta_q$ from $j\theta$. A point in between would give, for some $m\le n-j<p$, a value $\delta_p\le\{m\theta\}<\delta_p+\delta_q$ (the first bound holds because $\delta_p$ is the smallest), so $(p-m)\theta\equiv-(\{m\theta\}-\delta_p)$ is a left distance in $(0,\delta_q)$ with $p-m\le n$, which is impossible; or, for some $s\le j<q$, a value $\delta_q<1-\{s\theta\}<\delta_p+\delta_q$, so $(q-s)\theta\equiv(1-\{s\theta\})-\delta_q$ is a right distance in $(0,\delta_p)$ with $q-s\le n$, which is impossible. So $d_j=\delta_p+\delta_q$.

Every $j$ in $[0,n]$ is in one case, so every segment has one of the three lengths $\delta_p,\delta_q,\delta_p+\delta_q$. The cases hold $n-p+1$, $n-q+1$ and $p+q-n-1$ segments, and these add up to $n+1$.

For the next point put $j=n+1-p$, so $(n+1)\theta\equiv j\theta+\delta_p$. If $p+q>n+1$, then $n-p<j<q$, so $j$ is in case (c), the segment on the right of $j\theta$ has the length $\delta_p+\delta_q>\delta_p$, and it holds the new point. This length is the largest. If $p+q=n+1$, there are no segments of case (c), and $j=q$ is in case (b), with the segment of length $\delta_q$ to its right. If $\delta_p<\delta_q$, the new point falls in this segment, which is the largest. If $\delta_p>\delta_q$, the new point at $q\theta+\delta_p$ is beyond the right end of that segment (the point $0$, at the distance $\delta_q$), and it falls in the segment of the point $0$ on its right, which has the length $\delta_p$ (case (a) with $j=0$) and is the largest. $\square$

*Remark.* The proof is not the proof of the book. It follows the neighbours of one point at a time.

**Definition C6.6.4.6 (Fibonacci hashing, TAOCP eq. 6.4(7)).** Let $A$ be the odd integer nearest to $\tau w$ (the integer nearest to $\tau w$ that is coprime to $w$). The multiplication method with this $A$ is *Fibonacci hashing*.

Node: 6.4-(7) · Lean: not yet stated

*Explanation.* Keys $K,K+1,\ldots$ map to the points $\{x_0+j\,A/w\}$, which are the points of the theorem turned by $x_0$ on the circle, with $A/w$ near $\tau$. The theorem is exact for an irrational number, and $A/w$ is rational, so the claim for real tables is an observation, and the program below measures it.

*Example.* Let $w=2^{16}$, $M=16$ and $A=40503$ (odd, $A/w=0.618027\ldots$). For every window of $16$ consecutive keys $K,\ldots,K+15$ inside $[0,65535]$ the program counts the number of different cells. The least count is $12$ and the largest is $16$, and the mean over all windows is $13.79$. A random function sends $16$ keys to $16(1-(15/16)^{16})\approx10.30$ different cells on average, so the multiplier is more even than chance.

**Definition C6.6.4.7 (a family of table sums, TAOCP eq. 6.4(9)).** Let a key have $l$ characters $x_1\ldots x_l$, each from an alphabet of $s$ symbols numbered $0,\ldots,s-1$. Let $T_1,\ldots,T_l$ be tables with $s$ entries each in $\{0,\ldots,M-1\}$. The function is $h(x_1\ldots x_l)=(T_1[x_1]+\cdots+T_l[x_l])\bmod M$.

Node: 6.4-(9) · Lean: not yet stated

*Explanation.* The sum of independent functions of the single characters makes the sum depend on every character. With one table per position the computation needs no multiplication.

*Example.* Let $M=5$, $s=3$ (the symbols $a,b,c$ are $0,1,2$), $l=2$, $T_1=(2,4,1)$ and $T_2=(3,0,4)$. The key $bc$ has $h=(T_1[1]+T_2[2])\bmod5=(4+4)\bmod5=3$. The key $ba$ has $(4+3)\bmod5=2$. The key $ac$ has $(2+4)\bmod5=1$.

*Example.* With the same tables the key $cb$ has $(1+0)\bmod5=1$, which is a collision with $ac$.

**Theorem C6.6.4.8 (collisions of the table sums, TAOCP exercise 6.4-72).** Let the $ls$ entries of the tables be independent and uniform in $\{0,\ldots,M-1\}$. For two different keys $x\ne y$, the probability that $h(x)=h(y)$ is exactly $1/M$.

Node: TADH06GN8Q · Lean: not yet stated

*Explanation.* The probability is over the choice of the tables and holds for every pair of keys, so no file can be bad for all the choices. The book states this as the Carter and Wegman property.

*Example.* For $M=5$, $s=3$, $l=2$ there are $5^6=15625$ choices of the tables. Each of the $\binom92=36$ pairs of different keys collides for exactly $3125=15625/5$ of them (a program counted all $36$ pairs).

*Example.* Let $x=bc$ and $y=bb$, which differ in the second position. Fix $T_1$ and the entry $T_2[1]$. The keys collide iff $T_2[2]=T_2[1]$ modulo $5$, which holds for one of the five values of $T_2[2]$.

*Proof.* The keys differ in a position $j$. Fix all the entries of the tables except $T_j[x_j]$. Then $h(x)-h(y)\equiv T_j[x_j]-c\pmod M$ with a constant $c$ made of the fixed entries, because the entries that are used by both keys in the other positions cancel or are fixed, and the entry $T_j[y_j]$ is fixed. The entry $T_j[x_j]$ is distinct from $T_j[y_j]$ as a cell of the table, so it is uniform and independent of the fixed ones. Exactly one of its $M$ values gives $T_j[x_j]\equiv c$. So the probability is $1/M$ for each fixed choice of the other entries, and hence in total. $\square$

**Definition C6.6.4.9 (the hash by a polynomial remainder, TAOCP eq. 6.4(10)).** Let $P(x)$ be a polynomial of degree $m$ over the field of two elements. An $n$-bit key $K=(k_{n-1}\ldots k_0)_2$ is the polynomial $K(x)=\sum k_ix^i$. The hash value is the $m$-bit number of the coefficients of $K(x)\bmod P(x)$, with the arithmetic modulo $2$. The table size is $M=2^m$.

Node: 6.4-(10) · Lean: not yet stated

*Explanation.* The addition of polynomials is the exclusive or of the bit strings. A remainder modulo $P$ is a linear map. So $h(K)=h(K')$ iff $P$ divides the polynomial $K\oplus K'$ of the bits where the keys differ.

*Example.* Let $P(x)=x^{10}+x^8+x^5+x^4+x^2+x+1$, the polynomial of the book's equation 6.4-(10), and $n=15$. The key $K=101100111000101_2=22981$ is reduced by two exclusive ors: $K\oplus(P\ll4)=000101010110101_2$, then $\oplus(P\ll1)$ gives $000000011011011_2=219$. So $h(K)=219$.

*Example.* The key $K'$ that differs from $K$ in the bits $12$, $7$ and $2$ is $100100101000001_2$. Its remainder is $436=0110110100_2$, different from $219$.

**Theorem C6.6.4.10 (nearby keys do not collide, TAOCP exercise 6.4-7).** For the polynomial $P$ above and $n=15$, two different keys that differ in at most $6$ bit positions have different hash values.

Node: TADVF8YT03 · Lean: not yet stated

*Explanation.* The guarantee is stronger than any guarantee of the division by an integer: it holds for every pair of keys that differ in a few bits, such as the keys that a noisy line produces. The cost is that the function suits hardware better than software.

*Example.* The two keys of the last example differ in $3$ bits and have the hash values $219\ne436$.

*Example.* The key $K\oplus P$ differs from $K$ in at least seven bits, as the theorem requires, because $P$ has $7$ terms. Indeed $h(K\oplus P)=h(K)$.

*Plan of the proof.* Factor $P$ over the field of $16$ elements. All of $\alpha,\alpha^2,\ldots,\alpha^6$ are roots, where $\alpha$ has order $15$. A nonzero polynomial with at most six terms cannot vanish at these six points, by a Vandermonde determinant.

*Proof.* Let $m_1=x^4+x+1$, which is irreducible and primitive, and let $\alpha$ be a root of $m_1$ in the field with $16$ elements, so that $\alpha$ has order $15$. Let $m_3=x^4+x^3+x^2+x+1$ and $m_5=x^2+x+1$. A direct multiplication over the field of two elements gives $m_1m_3m_5=P$. The roots of $m_1$ are $\alpha^j$ for $j\in\{1,2,4,8\}$, those of $m_3$ are $\alpha^j$ for $j\in\{3,6,12,9\}$ and those of $m_5$ are $\alpha^j$ for $j\in\{5,10\}$. (The map $z\mapsto z^2$ permutes the roots of an irreducible polynomial over the field of two elements.) So $P(\alpha^j)=0$ for $j=1,\ldots,6$.

Suppose two keys differ in the positions $i_1<\cdots<i_t$ with $1\le t\le6$ and collide. Then $P$ divides $R(x)=x^{i_1}+\cdots+x^{i_t}$, so $R(\alpha^j)=0$ for $j=1,\ldots,6$, hence for $j=1,\ldots,t$. Put $z_a=\alpha^{i_a}$. These are $t$ different nonzero elements, because $0\le i_a<15$ and $\alpha$ has order $15$. The system $\sum_az_a^j=0$ for $j=1,\ldots,t$ has the coefficient matrix $(z_a^j)$ with the determinant $\prod_az_a\prod_{a<b}(z_b-z_a)\ne0$. A square matrix with a nonzero determinant has only the zero solution for the unknowns that multiply the entries, and the vector $(1,\ldots,1)$ is such a solution of $\sum_a 1\cdot z_a^j=0$, which is a contradiction. $\square$

*Remark.* The polynomial $P$ has the roots $\alpha,\ldots,\alpha^6$, and this is the property that the proof uses. A run over all $9948=\sum_{w=1}^6\binom{15}w$ patterns of at most six bits checks the theorem again, and the least weight of a nonzero multiple of $P$ among the patterns of length $15$ is $7$ (there are $15$ of weight $7$, $15$ of weight $8$ and one of weight $15$).

### Algorithms and programs

**Algorithm C6.6.4.11 (the hash of a string by division).** Input: a string $x_1\ldots x_l$ of numbers in $[0,r)$ and a table size $M$. Output: $(\sum_i x_ir^{l-i})\bmod M$.

Node: 6.4-alg-string-division · Lean: not yet stated

*The idea.* Horner's rule with a reduction after each step keeps the numbers smaller than $Mr$.

*The steps.*

```text
function hash_string(x, l, r, M):
    h <- 0
    for i from 1 to l:
        h <- (h * r + x[i]) mod M
    return h
```

*Invariant.* After the step $i$, $h=(x_1r^{i-1}+\cdots+x_i)\bmod M$. The invariant holds for $i=0$ with $h=0$. The step keeps it, because $(h\,r+x_{i+1})\bmod M$ is the reduction of $(x_1r^{i}+\cdots+x_{i+1})$ when $h$ is the reduction of the earlier sum.

*A worked run.* Take $r=32$, $M=13$ and the three letters D, E, C with the numbers $4,5,3$. The values of $h$ are $4$, then $(4\cdot32+5)\bmod13=133\bmod13=3$, then $(3\cdot32+3)\bmod13=99\bmod13=8$. The direct computation gives $4\cdot1024+5\cdot32+3=4259=327\cdot13+8$.

*Cost.* $l$ multiplications and $l$ reductions. In MIX one step is a multiplication (10 units) and a division (12 units), plus the additions.

**Algorithm C6.6.4.12 (the hash by multiplication, TAOCP eq. 6.4(5)).** Input: a key $K$, a multiplier $A$ coprime to $w=2^b$, and $m\le b$. Output: the $m$ leading bits of $AK\bmod2^b$.

Node: 6.4-(5) · Lean: not yet stated

*The steps.*

```text
function hash_multiply(K, A, b, m):
    p <- (A * K) mod 2^b           // the product, with the overflow dropped
    return p shifted right by (b - m) bits
```

*Invariant.* $0\le p<2^b$, so the result is in $[0,2^m)$.

*A worked run.* This is the table of the example in this file with $b=10$, $m=4$, $A=633$: for $K=102$, $p=64566\bmod1024=54$ and $54\gg6=0$.

*Cost.* One multiplication and one shift. The multiplication of MIX takes $10$ units and the division $12$ units, and many machines make the multiplication much faster than the division.

**Algorithm C6.6.4.13 (the remainder by a polynomial).** Input: an $n$-bit key $K$ and a polynomial $P$ of degree $m$ as a bit string (with the bit $m$ set). Output: $K(x)\bmod P(x)$.

Node: 6.4-alg-poly-remainder · Lean: not yet stated

*The steps.*

```text
function hash_polynomial(K, P, n, m):
    for i from n - 1 down to m:
        if bit i of K is 1:
            K <- K xor (P shifted left by (i - m))
    return K                        // now K < 2^m
```

*Invariant.* After the step $i$ the bits $n-1,\ldots,i$ of $K$ are zero, and $K(x)\equiv K_0(x)\pmod{P(x)}$ for the original key $K_0$. The exclusive or with $P\ll(i-m)$ adds a multiple of $P$ and clears the bit $i$ without changing the higher bits, since $P\ll(i-m)$ has its top bit at $i$.

*A worked run.* The run of the example above: the bit $14$ of $K=101100111000101_2$ is $1$, so $K\leftarrow K\oplus(P\ll4)=000101010110101_2$. The bits $13$ and $12$ are zero. The bit $11$ is $1$, so $K\leftarrow K\oplus(P\ll1)=000000011011011_2$. The bit $10$ is $0$. The result is $219$.

*Cost.* At most $n-m$ exclusive ors and shifts; here at most $5$.

**Algorithm C6.6.4.14 (the hash by tables).** Input: a key $x_1\ldots x_l$ and the tables $T_1,\ldots,T_l$. Output: $(\sum T_i[x_i])\bmod M$.

Node: 6.4-alg-table-sum · Lean: not yet stated

*The steps.*

```text
function hash_tables(x, l, T, M):
    h <- 0
    for i from 1 to l:
        h <- h + T[i][x[i]]
    return h mod M
```

*Invariant.* After the step $i$, $h=\sum_{j\le i}T_j[x_j]$.

*A worked run.* The run of the example with $M=5$: the key $bc$ gives $h=4+4=8$ and $8\bmod5=3$.

*Cost.* $l$ table reads and additions, one reduction, and no multiplication. If $M$ is a power of $2$, replace the sum by the exclusive or and drop the reduction.

### The exercises

The table of all $78$ exercises of Section 6.4 is in the last file of this chapter.

### Lean

The file `TAOCP/V3/S6_4.lean` of tamnd/taocp-lean at main (commit 978c0ec) has no statement on hash functions. The hash functions, Theorem 6.4S and the family of tables of this part are not stated in Lean yet. The third file of the section describes what the file has on open addressing.

### Notes and history

Arnold I. Dumey gave the first open description of hashing in 1956, and he was the first to suggest the remainder of the division by a prime. The book credits the ideas on good multipliers, such as the bytes that avoid each other's ranges, largely to R. W. Floyd. Hugo Steinhaus conjectured Theorem S, and Vera Turán Sós gave the first proof (1957 and 1958). The botanists Louis and Auguste Bravais had already seen in 1837 that the points $\{n\tau\}$ split the largest gap in the golden ratio. The family of tables (9) is due to J. L. Carter and M. N. Wegman (1977), and the book proves its collision bound in exercise 72. The book states the claim on the polynomial (10) and leaves it to exercise 7. The remainder by a polynomial is a cyclic code of the theory of error correction, and the proof above is the argument of the BCH bound.
