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

A hash function turns a key into the number of a cell, so that a search can start at that cell and never look at the other keys. To be of any use it must do two things: spread the keys of a real file about as evenly as a random choice would, and cost only a few instructions. Two functions are classical, the remainder modulo $M$ and the fractional part of a multiple of the key, and each has a failure that can be described exactly: a modulus that shares a factor with the gaps between keys, a multiplier that is not coprime to the word size. The multiplication method also has a theorem behind it, on the points $\{n\theta\}$, which explains why the golden ratio makes a good multiplier. For keys of several characters, a family of random tables gives collision probability exactly $1/M$, and the remainder of a polynomial over the field of two elements gives a guarantee for keys that differ in few bits. The later files of the section assume a perfectly random function, so this file is where real keys are dealt with.

### The ideas

A hashing method has two parts: a function $h$ that sends every key to one of $M$ cells, and a rule for two keys that land in the same cell, which is the business of the later files. For a fixed set of keys a function without collisions exists, but finding it is a search problem of its own, so a program uses a fast function that is good on average.

The remainder $K\bmod M$ is the obvious choice, and its failures come from the arithmetic of $M$. If $M$ has a large common factor with the gaps between keys, only a few cells are ever used. If $M$ divides $r\pm1$, where $r$ is the radix of the characters, the remainder merely adds up the characters, with alternating signs for $r+1$, so many permutations of a word land in its cell.

Multiplication avoids the division. Write $\{x\}$ for $x-\lfloor x\rfloor$. The function $\lfloor M\{AK/w\}\rfloor$, with a multiplier $A$ near $0.618w$, sends consecutive keys to points that are well apart, and the theorem on three gaps below explains why.

Both functions treat the key as one number. For a key of several characters there is a construction that needs no number theory at all: a table of random values for each position makes the collision probability of any two keys exactly $1/M$, whatever the keys are.

### Definitions, results and proofs

Everything in this section depends on two numbers, the table size and the number of keys, so the first definition fixes the words.

**Definition C6.6.4.1 (hash function, TAOCP eq. 6.4(1)).** Let $M\ge1$. A *hash function* is a map $h$ from the set of keys to $\{0,1,\ldots,M-1\}$. Two different keys $K\ne K'$ *collide* when $h(K)=h(K')$. A table with $M$ cells that holds $N$ keys has the *load factor* $\alpha=N/M$.

Node: 6.4-(1) · Lean: not yet stated

The load factor is the one parameter that the analyses of the next files use. For the open methods $\alpha$ stays below $1$, since the keys must fit in the cells; chaining allows $\alpha>1$.

With $M=9$ and $h(K)=K\bmod9$, the keys $20,31,47$ go to the cells $2,4,2$, so $20$ and $47$ collide, and the load factor is $3/9=1/3$. Collisions are not rare events. If five keys fall independently and uniformly into $M=7$ cells, the probability of no collision is $7\cdot6\cdot5\cdot4\cdot3/7^5=2520/16807\approx0.150$, so with a load factor of only $5/7$ a collision is already more than five times as likely as not, and every method needs a rule for it.

How good is the remainder, the simplest function? It is good unless the modulus is badly chosen, and the next result says exactly how it can be bad.

**Proposition C6.6.4.2 (the division method and its moduli, TAOCP eq. 6.4(2)).** Let $h(K)=K\bmod M$. Let $d\ge1$, let $g=\gcd(d,M)$, and let $K_j=K_0+jd$ for $j\ge0$. Then $h(K_0),h(K_1),\ldots$ has period $M/g$, the values of one period are different, and they are the $M/g$ numbers in $\{0,\ldots,M-1\}$ that are $\equiv K_0\pmod g$. Now let the key be a string of digits $x_{k-1}\ldots x_0$ in the radix $r$, so that $K=\sum x_ir^i$. If $r\equiv1\pmod M$, then $h(K)=(\sum x_i)\bmod M$. If $r\equiv-1\pmod M$, then $h(K)=(\sum(-1)^ix_i)\bmod M$.

Node: 6.4-(2) · Lean: not yet stated

The first claim says that if keys come in an arithmetic progression, a modulus that shares a factor $g$ with the step wastes a fraction $1-1/g$ of the table. The second says that a modulus dividing $r-1$ makes all permutations of the digits collide, and a modulus dividing $r+1$ all permutations that move each digit among the places of the same parity. A prime that divides neither $r^k-a$ nor $r^k+a$ for small $k$ and $a$ avoids both traps, which is why primes are the usual choice.

Take the ten keys $8,16,\ldots,80$, so $d=8$ and $K_0=8$. For $M=16$ the gcd is $g=8$ and $M/g=2$; the cells are $8,0,8,0,\ldots$ and only two of the sixteen are used. For $M=17$ the gcd is $g=1$, and the ten keys go to ten different cells, $8,16,7,15,6,14,5,13,4,12$. For the second claim, let $r=256$ and $M=17$, so $r\equiv1\pmod{17}$. The two-letter keys AB and BA have the codes $65\cdot256+66=16706$ and $66\cdot256+65=16961$, and both leave the remainder $12$. With $r=100$ and $M=101$, $r\equiv-1$, and the keys $1234$ and $2345$, with digit pairs $12\,34$ and $23\,45$, both have the remainder $22$, because $34-12=45-23$.

*Proof.* The idea is to turn the question about remainders into one about divisibility. For $j,j'\ge0$, $K_j\equiv K_{j'}\pmod M$ iff $M$ divides $(j-j')d$ iff $M/g$ divides $(j-j')\,d/g$. Since $\gcd(M/g,d/g)=1$, this holds iff $M/g$ divides $j-j'$. So the values repeat with period $M/g$ and are different inside a period. Each value is $\equiv K_0\pmod g$ because $g$ divides both $M$ and $d$. There are exactly $M/g$ numbers in $\{0,\ldots,M-1\}$ with this property, and a period has $M/g$ different values, so a period holds all of them. For the digits: if $r\equiv1$ then $r^i\equiv1$, and if $r\equiv-1$ then $r^i\equiv(-1)^i$; sum the congruences. $\square$

The remainder costs a division instruction, the slowest arithmetic operation on most machines, MIX among them. Multiplication is the alternative, and it needs a little care with the multiplier.

**Definition C6.6.4.3 (the multiplication method, TAOCP eq. 6.4(4)).** Let $w$ be the word size and let $A$ be an integer with $\gcd(A,w)=1$. The hash function with the table size $M$ is $h(K)=\lfloor M\{AK/w\}\rfloor=\lfloor M\,(AK\bmod w)/w\rfloor$. For $w=2^b$ and $M=2^m$ it is the number made by the $m$ leading bits of the $b$-bit number $AK\bmod w$.

Node: 6.4-(4) · Lean: not yet stated

The product $AK$ is computed in a word and the high part overflows and is lost; what remains is the fraction $\{AK/w\}$, and $h$ cuts the unit interval into $M$ equal parts. On a machine with fast multiplication this costs less than a division.

Let $w=1024$, $m=4$ (so $M=16$) and $A=633$, the odd integer nearest to $0.6180340\,w$. The table lists $AK$, its remainder modulo $1024$, and the leading four bits of the remainder, which is the quotient of the remainder by $64$.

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

The ten consecutive keys use nine cells, and only $K=101$ and $K=109$ collide, in the cell $6$. The condition $\gcd(A,w)=1$ cannot be dropped. With $w=1024$, $m=2$ and the even multiplier $A=632$, the keys $K=0,128,256,\ldots$ all have $AK\equiv0\pmod{1024}$, because $632\cdot128=80896=79\cdot1024$, so they all go to the cell $0$.

The role of the condition is clearest if the cut to $m$ bits is separated from the multiplication.

**Proposition C6.6.4.4 (the scrambling function, TAOCP eq. 6.4(6)).** Let $\gcd(A,w)=1$. The map $K\mapsto AK\bmod w$ is a bijection of $\{0,\ldots,w-1\}$. Its inverse is $K\mapsto A'K\bmod w$ where $AA'\equiv1\pmod w$. If $\gcd(A,w)>1$, the map is not injective.

Node: 6.4-(6) · Lean: not yet stated

A bijection loses no information before the cut to $m$ bits. Used alone it is a *scrambling function*, which makes keys look random, for instance before they are inserted in a binary tree (Section 6.2.2).

For $w=1024$ and $A=633$ the inverse multiplier is $A'=969$, because $633\cdot969=613377=599\cdot1024+1$. The key $100$ goes to $836$, and $969\cdot836\bmod1024=100$ returns it. For $A=632$ the gcd with $1024$ is $8$, and the keys $0$ and $128$ both go to $0$.

*Proof.* If $\gcd(A,w)=1$, the extended Euclidean algorithm gives $A'$ with $AA'\equiv1$. Then $A'(AK)\equiv K\pmod w$, so the map has a left inverse, and a map of a finite set to itself that has a left inverse is a bijection. If $g=\gcd(A,w)>1$, then $A\cdot(w/g)=(A/g)\,w\equiv0\pmod w$, so the keys $0$ and $w/g$ have the same image. $\square$

It remains to choose $A$. The reason for $A/w\approx0.618$ is a theorem about the points $\{\theta\},\{2\theta\},\ldots$, which says how evenly consecutive multiples of an irrational number fill the unit interval.

**Theorem C6.6.4.5 (the three gap theorem, TAOCP Theorem 6.4S).** Let $\theta$ be irrational and $n\ge0$. Place the points $\{\theta\},\{2\theta\},\ldots,\{n\theta\}$ in the segment $[0,1]$. The $n+1$ segments between neighbours (the ends $0$ and $1$ count as points) have at most three different lengths. The next point $\{(n+1)\theta\}$ falls in a segment of the largest length.

Node: Theorem 6.4S · Lean: not yet stated

For hashing, this says that the keys $K,K+1,K+2,\ldots$, hashed by the multiplication method with $A/w\approx\theta$, never leave a large hole and never crowd together. The golden ratio $\tau=(\sqrt5-1)/2$ is the best choice, because the gaps then stay as even as possible.

For $\theta=\tau\approx0.6180340$ the table lists, for each $n$, the lengths of the $n+1$ segments with their numbers, and the length of the segment that holds the next point $\{(n+1)\tau\}$.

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

Each row has at most three lengths, and the last column is the largest length of its row: the new point always splits a longest segment. The same holds far beyond the table: for every $n\le3000$ and each of $\theta=\sqrt2-1$, $\sqrt3-1$ and $\tau$ there are at most three lengths, and the next point falls in a longest segment.

The proof follows the neighbours of one point at a time; it is not the proof of the book. Wrap the segment into a circle $\mathbb R/\mathbb Z$ with the $n+1$ points $0,\theta,\ldots,n\theta$, which has the same $n+1$ segments. Two numbers decide everything: $\delta_p$, the smallest distance from $0$ to a point on its right (reached by $p\theta$), and $\delta_q$, the smallest distance on its left (reached by $q\theta$). The proof first shows $p+q>n$, and then finds the right neighbour of each $j\theta$ in three cases.

*Proof.* Let $n\ge1$. For $1\le m\le n$ the number $\{m\theta\}$ is the distance from $0$ to $m\theta$ on its right, and $1-\{m\theta\}$ is the distance on its left. All these numbers are positive and different, since an equality would make $\theta$ rational. Let $p$ be the index in $[1,n]$ of the smallest $\{m\theta\}$ and $q$ the index of the smallest $1-\{m\theta\}$. Put $\delta_p=\{p\theta\}$ and $\delta_q=1-\{q\theta\}$, so that $p\theta\equiv\delta_p$ and $q\theta\equiv-\delta_q\pmod1$.

First, $p+q>n$. If $p+q\le n$, then $(p+q)\theta\equiv\delta_p-\delta_q$. For $\delta_p>\delta_q$ this is a right distance smaller than $\delta_p$, and for $\delta_p<\delta_q$ it is a left distance smaller than $\delta_q$. Both contradict the choice of $p$ and $q$. The case $\delta_p=\delta_q$ gives $(p+q)\theta\in\mathbb Z$, which is impossible.

The right neighbour of the point $j\theta$ is at the distance
$$d_j=\min\Big(\min_{1\le m\le n-j}\{m\theta\},\ \min_{1\le s\le j}(1-\{s\theta\})\Big),$$
because the points to the right of $j\theta$ at distance $\{m\theta\}$ are the $k\theta$ with $k=j+m\le n$, and those at distance $1-\{s\theta\}$ are the $k\theta$ with $k=j-s\ge0$. There are three cases.

Case (a): $j\le n-p$. Then $j<q$, because $p+q>n$. The first minimum is $\delta_p$. Suppose $1-\{s\theta\}<\delta_p$ for some $s\le j$, and put $\varepsilon=1-\{s\theta\}$, so $s\theta\equiv-\varepsilon$. Then $(p+s)\theta\equiv\delta_p-\varepsilon$ is a right distance in $(0,\delta_p)$ with $p+s\le p+j\le n$, which contradicts the choice of $p$. So $d_j=\delta_p$.

Case (b): $j\ge q$. The second minimum is $\delta_q$. Suppose $\{m\theta\}<\delta_q$ for some $m\le n-j$. Then $(q+m)\theta\equiv\{m\theta\}-\delta_q$ is a left distance in $(0,\delta_q)$ with $q+m\le q+n-j\le n$, which contradicts the choice of $q$. So $d_j=\delta_q$.

Case (c): $n-p<j<q$. The point $k\theta$ with $k=j+p-q$ has $1\le k<p\le n$ and lies at the right distance $\delta_p+\delta_q$ from $j\theta$. A point in between would be of one of two kinds. It could come from some $m\le n-j<p$ with $\delta_p\le\{m\theta\}<\delta_p+\delta_q$ (the first bound holds because $\delta_p$ is the smallest); then $(p-m)\theta\equiv-(\{m\theta\}-\delta_p)$ is a left distance in $(0,\delta_q)$ with $p-m\le n$, which is impossible. Or it could come from some $s\le j<q$ with $\delta_q<1-\{s\theta\}<\delta_p+\delta_q$; then $(q-s)\theta\equiv(1-\{s\theta\})-\delta_q$ is a right distance in $(0,\delta_p)$ with $q-s\le n$, which is impossible. So $d_j=\delta_p+\delta_q$.

Every $j$ in $[0,n]$ falls in one case, so every segment has one of the three lengths $\delta_p,\delta_q,\delta_p+\delta_q$. The cases hold $n-p+1$, $n-q+1$ and $p+q-n-1$ segments, and these add up to $n+1$.

For the next point put $j=n+1-p$, so $(n+1)\theta\equiv j\theta+\delta_p$. If $p+q>n+1$, then $n-p<j<q$, so $j$ is in case (c); the segment on the right of $j\theta$ has the length $\delta_p+\delta_q>\delta_p$ and holds the new point, and this length is the largest. If $p+q=n+1$, there are no segments of case (c), and $j=q$ is in case (b), with a segment of length $\delta_q$ to its right. If $\delta_p<\delta_q$, the new point falls in this segment, which is the largest. If $\delta_p>\delta_q$, the new point at $q\theta+\delta_p$ is beyond the right end of that segment (the point $0$, at distance $\delta_q$), so it falls in the segment to the right of $0$, which has length $\delta_p$ (case (a) with $j=0$) and is the largest. $\square$

The theorem is exact for an irrational $\theta$, while $A/w$ is rational. So the use of $\tau$ in a real table is a design rule, and how well it works has to be measured on real keys.

**Definition C6.6.4.6 (Fibonacci hashing, TAOCP eq. 6.4(7)).** Let $A$ be the odd integer nearest to $\tau w$ (the integer nearest to $\tau w$ that is coprime to $w$). The multiplication method with this $A$ is *Fibonacci hashing*.

Node: 6.4-(7) · Lean: not yet stated

Keys $K,K+1,\ldots$ go to the points $\{x_0+j\,A/w\}$, which are the points of the theorem turned by $x_0$ on the circle, with $A/w$ near $\tau$.

To see how well this works, take $w=2^{16}$, $M=16$ and $A=40503$ (odd, $A/w=0.618027\ldots$), and count the different cells used by every window of $16$ consecutive keys $K,\ldots,K+15$ inside $[0,65535]$. The least count is $12$, the largest is $16$, and the mean over all windows is $13.79$. A random function sends $16$ keys to $16(1-(15/16)^{16})\approx10.30$ different cells on average, so consecutive keys are spread more evenly than chance would spread them.

The functions so far treat a key as one number. Keys with several characters invite a different construction.

**Definition C6.6.4.7 (a family of table sums, TAOCP eq. 6.4(9)).** Let a key have $l$ characters $x_1\ldots x_l$, each from an alphabet of $s$ symbols numbered $0,\ldots,s-1$. Let $T_1,\ldots,T_l$ be tables with $s$ entries each in $\{0,\ldots,M-1\}$. The function is $h(x_1\ldots x_l)=(T_1[x_1]+\cdots+T_l[x_l])\bmod M$.

Node: 6.4-(9) · Lean: not yet stated

The sum makes $h$ depend on every character, and with one table per position the computation needs no multiplication.

Let $M=5$, $s=3$ (the symbols $a,b,c$ are $0,1,2$), $l=2$, $T_1=(2,4,1)$ and $T_2=(3,0,4)$. The key $bc$ has $h=(T_1[1]+T_2[2])\bmod5=(4+4)\bmod5=3$, the key $ba$ has $(4+3)\bmod5=2$, and the key $ac$ has $(2+4)\bmod5=1$. The key $cb$ has $(1+0)\bmod5=1$, which collides with $ac$; so even with random tables collisions happen, and the question is how often.

**Theorem C6.6.4.8 (collisions of the table sums, TAOCP exercise 6.4-72).** Let the $ls$ entries of the tables be independent and uniform in $\{0,\ldots,M-1\}$. For two different keys $x\ne y$, the probability that $h(x)=h(y)$ is exactly $1/M$.

Node: TADH06GN8Q · Lean: not yet stated

The probability is over the choice of the tables and holds for every pair of keys. So for every file of $N$ different keys, however it was chosen, the expected number of colliding pairs is $\binom N2/M$, exactly as for a random function. This is the property of a universal family, due to Carter and Wegman.

For $M=5$, $s=3$, $l=2$ there are $5^6=15625$ choices of the tables, and each of the $\binom92=36$ pairs of different keys collides for exactly $3125=15625/5$ of them, as a count over all $36$ pairs shows. A pair that is easy to follow by hand is $x=bc$ and $y=bb$, which differ in the second position only. Fix $T_1$ and the entry $T_2[1]$; the keys collide iff $T_2[2]\equiv T_2[1]\pmod5$, which holds for one of the five values of $T_2[2]$.

*Proof.* The idea is to let one entry of the tables move while all the others stay fixed. The keys differ in some position $j$. Fix all the entries of the tables except $T_j[x_j]$. This entry appears in $h(x)$ and not in $h(y)$, since $y_j\ne x_j$ and the other positions use other tables. So $h(x)-h(y)\equiv T_j[x_j]-c\pmod M$, where $c$ is a constant made of the fixed entries. The entry $T_j[x_j]$ is uniform and independent of the fixed ones, and exactly one of its $M$ values gives $T_j[x_j]\equiv c$. So the probability is $1/M$ for each fixed choice of the other entries, and hence in total. $\square$

Tables are the software way. Hardware has another natural operation, the remainder of a polynomial over the field of two elements, and it gives a guarantee that no remainder by an integer can give.

**Definition C6.6.4.9 (the hash by a polynomial remainder, TAOCP eq. 6.4(10)).** Let $P(x)$ be a polynomial of degree $m$ over the field of two elements. An $n$-bit key $K=(k_{n-1}\ldots k_0)_2$ is the polynomial $K(x)=\sum k_ix^i$. The hash value is the $m$-bit number of the coefficients of $K(x)\bmod P(x)$, with the arithmetic modulo $2$. The table size is $M=2^m$.

Node: 6.4-(10) · Lean: not yet stated

Addition of polynomials is the exclusive or of the bit strings, and the remainder modulo $P$ is a linear map. So $h(K)=h(K')$ iff $P$ divides the polynomial of the bits where $K$ and $K'$ differ.

Let $P(x)=x^{10}+x^8+x^5+x^4+x^2+x+1$, as in eq. 6.4(10), and $n=15$. The key $K=101100111000101_2=22981$ is reduced by two exclusive ors: $K\oplus(P\ll4)=000101010110101_2$, then $\oplus(P\ll1)$ gives $000000011011011_2=219$, so $h(K)=219$. The key $K'$ that differs from $K$ in the bits $12$, $7$ and $2$ is $100100101000001_2$, and its remainder is $436=0110110100_2$, which differs from $219$.

**Theorem C6.6.4.10 (nearby keys do not collide, TAOCP exercise 6.4-7).** For the polynomial $P$ above and $n=15$, two different keys that differ in at most $6$ bit positions have different hash values.

Node: TADVF8YT03 · Lean: not yet stated

No division by an integer can promise this for every pair of keys that differ in a few bits, such as the keys that a noisy line produces. The price is that the function suits hardware better than software. The two keys above differ in $3$ bits and have the values $219\ne436$. The bound $6$ cannot be raised, because $K\oplus P$ differs from $K$ in exactly $7$ bits, as $P$ has $7$ terms, and $h(K\oplus P)=h(K)$.

The proof rests on the roots of $P$. Over the field of $16$ elements, $P$ vanishes at $\alpha,\alpha^2,\ldots,\alpha^6$, where $\alpha$ has order $15$. A nonzero polynomial with at most six terms, each of degree below $15$, cannot vanish at all six points, by a Vandermonde determinant.

*Proof.* Let $m_1=x^4+x+1$, which is irreducible and primitive, and let $\alpha$ be a root of $m_1$ in the field with $16$ elements, so that $\alpha$ has order $15$. Let $m_3=x^4+x^3+x^2+x+1$ and $m_5=x^2+x+1$. A direct multiplication over the field of two elements gives $m_1m_3m_5=P$. The roots of $m_1$ are $\alpha^j$ for $j\in\{1,2,4,8\}$, those of $m_3$ are $\alpha^j$ for $j\in\{3,6,12,9\}$ and those of $m_5$ are $\alpha^j$ for $j\in\{5,10\}$, because the map $z\mapsto z^2$ permutes the roots of an irreducible polynomial over the field of two elements. So $P(\alpha^j)=0$ for $j=1,\ldots,6$.

Suppose two keys differ in the positions $i_1<\cdots<i_t$ with $1\le t\le6$ and collide. Then $P$ divides $R(x)=x^{i_1}+\cdots+x^{i_t}$, so $R(\alpha^j)=0$ for $j=1,\ldots,6$, hence for $j=1,\ldots,t$. Put $z_a=\alpha^{i_a}$. These are $t$ different nonzero elements, because $0\le i_a<15$ and $\alpha$ has order $15$. The system $\sum_az_a^j=0$ for $j=1,\ldots,t$ has the coefficient matrix $(z_a^j)$ with the determinant $\prod_az_a\prod_{a<b}(z_b-z_a)\ne0$. A matrix with a nonzero determinant sends only the zero vector to zero, and here it sends the vector $(1,\ldots,1)$ to zero. This is a contradiction. $\square$

Each of the $9948=\sum_{w=1}^6\binom{15}w$ bit patterns of weight at most six leaves a nonzero remainder, so the theorem holds on every case it covers. Among the nonzero multiples of $P$ of length $15$ the least weight is $7$: there are $15$ of weight $7$, $15$ of weight $8$ and one of weight $15$.

### Algorithms and programs

Each of the four functions is a loop of a few lines, and its invariant says what part of the key has been absorbed so far.

**Algorithm C6.6.4.11 (the hash of a string by division).** Input: a string $x_1\ldots x_l$ of numbers in $[0,r)$ and a table size $M$. Output: $(\sum_i x_ir^{l-i})\bmod M$.

Node: 6.4-alg-string-division · Lean: not yet stated

Horner's rule with a reduction after each step keeps the numbers smaller than $Mr$.

```text
function hash_string(x, l, r, M):
    h <- 0
    for i from 1 to l:
        h <- (h * r + x[i]) mod M
    return h
```

After step $i$, $h=(x_1r^{i-1}+\cdots+x_i)\bmod M$. This holds for $i=0$ with $h=0$, and the step keeps it, because $(h\,r+x_{i+1})\bmod M$ is the reduction of $x_1r^{i}+\cdots+x_{i+1}$ when $h$ is the reduction of the earlier sum.

Take $r=32$, $M=13$ and the three letters D, E, C with the numbers $4,5,3$. The values of $h$ are $4$, then $(4\cdot32+5)\bmod13=133\bmod13=3$, then $(3\cdot32+3)\bmod13=99\bmod13=8$. The direct computation agrees: $4\cdot1024+5\cdot32+3=4259=327\cdot13+8$. The cost is $l$ multiplications and $l$ reductions; in MIX one step is a multiplication (10 units) and a division (12 units), plus the additions.

**Algorithm C6.6.4.12 (the hash by multiplication, TAOCP eq. 6.4(5)).** Input: a key $K$, a multiplier $A$ coprime to $w=2^b$, and $m\le b$. Output: the $m$ leading bits of $AK\bmod2^b$.

Node: 6.4-(5) · Lean: not yet stated

```text
function hash_multiply(K, A, b, m):
    p <- (A * K) mod 2^b           // the product, with the overflow dropped
    return p shifted right by (b - m) bits
```

Since $0\le p<2^b$, the result lies in $[0,2^m)$. The table of the multiplication method above is a run with $b=10$, $m=4$, $A=633$: for $K=102$, $p=64566\bmod1024=54$ and $54\gg6=0$. The cost is one multiplication and one shift; many machines multiply much faster than they divide, which is the point of the method.

**Algorithm C6.6.4.13 (the remainder by a polynomial).** Input: an $n$-bit key $K$ and a polynomial $P$ of degree $m$ as a bit string (with the bit $m$ set). Output: $K(x)\bmod P(x)$.

Node: 6.4-alg-poly-remainder · Lean: not yet stated

```text
function hash_polynomial(K, P, n, m):
    for i from n - 1 down to m:
        if bit i of K is 1:
            K <- K xor (P shifted left by (i - m))
    return K                        // now K < 2^m
```

After step $i$ the bits $n-1,\ldots,i$ of $K$ are zero, and $K(x)\equiv K_0(x)\pmod{P(x)}$ for the original key $K_0$. The exclusive or with $P\ll(i-m)$ adds a multiple of $P$ and clears the bit $i$ without changing the higher bits, since $P\ll(i-m)$ has its top bit at $i$.

For the key $K=101100111000101_2$ of the example above, the bit $14$ is $1$, so $K\leftarrow K\oplus(P\ll4)=000101010110101_2$. The bits $13$ and $12$ are zero. The bit $11$ is $1$, so $K\leftarrow K\oplus(P\ll1)=000000011011011_2$. The bit $10$ is $0$, and the result is $219$. The cost is at most $n-m$ exclusive ors and shifts, here at most $5$.

**Algorithm C6.6.4.14 (the hash by tables).** Input: a key $x_1\ldots x_l$ and the tables $T_1,\ldots,T_l$. Output: $(\sum T_i[x_i])\bmod M$.

Node: 6.4-alg-table-sum · Lean: not yet stated

```text
function hash_tables(x, l, T, M):
    h <- 0
    for i from 1 to l:
        h <- h + T[i][x[i]]
    return h mod M
```

After step $i$, $h=\sum_{j\le i}T_j[x_j]$. For the key $bc$ with $M=5$ the run gives $h=4+4=8$ and $8\bmod5=3$. The cost is $l$ table reads and additions and one reduction, with no multiplication; if $M$ is a power of $2$, the sum can be replaced by the exclusive or and the reduction dropped.

### The exercises

The table of all $78$ exercises of Section 6.4 is at the end of the last file of this chapter, together with a guide to the order in which to do them.

### Lean

The Lean file for Section 6.4 has no statement on hash functions, so nothing in this file is proved by machine: the results above rest on the proofs given here and on the exhaustive checks quoted with them. The Lean material of the section concerns open addressing, and the third file describes it.

### Notes and history

Arnold I. Dumey gave the first open description of hashing in 1956, and he was the first to suggest the remainder of the division by a prime. The book credits the ideas on good multipliers, such as the bytes that avoid each other's ranges, largely to R. W. Floyd. Hugo Steinhaus conjectured Theorem S, and Vera Turán Sós gave the first proof (1957 and 1958). The botanists Louis and Auguste Bravais had already seen in 1837 that the points $\{n\tau\}$ split the largest gap in the golden ratio. The family of tables (9) is due to J. L. Carter and M. N. Wegman (1977), and the book proves its collision bound in exercise 72. The book states the claim on the polynomial (10) and leaves it to exercise 7. The remainder by a polynomial is a cyclic code of the theory of error correction, and the proof above is the argument of the BCH bound.
