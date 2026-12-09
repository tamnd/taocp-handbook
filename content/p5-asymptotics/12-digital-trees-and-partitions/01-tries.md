---
title: Random tries and Patricia trees
follows: "6.3"
sources: [Knu98, FlSe09, GrKn90, dBr81]
reads_with: [FlSe09:B.7, GrKn90:3, dBr81:6]
requires: [P3, P4.8, P5.4, P5.7, P5.8, P5.11]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Random tries and Patricia trees

### Statement

A trie finds a key by reading its bits, one bit at each node, until the key is alone in its subtree. Two quantities decide how good the structure is: the number of nodes, which is the storage, and the number of bits read, which is the time. For keys that are random bit strings both quantities are sums over the levels of the tree, because a node at level $d$ exists exactly when two keys agree on their first $d$ bits, and that event has a probability that is a simple function of $2^{-d}$. This section computes the two sums exactly, then finds their size for large $n$. The size is the surprising part: the mean depth is not $\log_2 n$ plus a constant, but $\log_2 n$ plus a constant plus a periodic function of $\log_2 n$ that never dies out.

The keys are infinite sequences of bits, so that two keys are equal with probability $0$ and no key is a prefix of another. A finite word $w$ over $\{0,1\}$ is a prefix of a key $\kappa$ when $\kappa$ begins with $w$. The empty word $\varepsilon$ is a prefix of every key.

**Definition P5.12.1 (the trie of a set of keys).** Let $K$ be a set of $n$ distinct keys. The trie $T(K)$ has an internal node $w$ for every word $w$ that is a prefix of at least two keys of $K$. The children of $w$ are $w0$ and $w1$, each an internal node if it is a prefix of at least two keys, a leaf holding the key if it is a prefix of exactly one key, and absent if it is a prefix of none. Its size $s(K)$ is the number of internal nodes. The depth $d(\kappa)$ of a key $\kappa\in K$ is the number of internal nodes that are prefixes of $\kappa$, which is the number of bits read when $\kappa$ is searched.

Node: none · Lean: `TAOCP.S6_3.Trie`

**Example P5.12.2 (two keys).** The keys $K = \{0110\ldots,\ 0101\ldots\}$ share the prefixes $\varepsilon$, $0$ and $01$ and differ at the third bit. The internal nodes are $\varepsilon$, $0$ and $01$, so $s(K)=3$, and $d(\kappa)=3$ for both keys: a search reads the first, second and third bit and then finds a leaf.

**Example P5.12.3 (three keys).** For $K=\{0001\ldots,\ 0010\ldots,\ 1\ldots\}$ the prefixes shared by at least two keys are $\varepsilon$, $0$ and $00$. So $s(K)=3$, the keys $0001\ldots$ and $0010\ldots$ have depth $3$, and the key $1\ldots$ has depth $1$, because below $\varepsilon$ it is alone.

For a random trie the $n$ keys are independent and every bit of every key is $0$ or $1$ with probability $\frac12$, independently of all others. By symmetry the keys are interchangeable.

**Definition P5.12.4 (mean size and mean depth).** Let $s_n$ be the mean of $s(K)$ and $D_n$ the mean of $d(\kappa)$ for a random trie with $n\ge1$ keys, where $\kappa$ is any one key. The mean total number of bits read in searching all keys is $nD_n$.

Node: none · Lean: not yet stated

**Example P5.12.5 ($n=2$).** The word $w$ of length $d$ is a prefix of both keys with probability $4^{-d}$, and there are $2^d$ such words, so the mean number of internal nodes at level $d$ is $2^{-d}$ and $s_2=\sum_{d\ge0}2^{-d}=2$. The depth of a key is the number of $d$ for which the other key shares the first $d$ bits, with mean $\sum_d2^{-d}=2$, so $D_2=2$.

**Example P5.12.6 ($n=3$).** A word of length $d$ is a prefix of at least two of three keys with probability $3q^2(1-q)+q^3=3q^2-2q^3$, $q=2^{-d}$. Hence $s_3=\sum_d2^d(3\cdot4^{-d}-2\cdot8^{-d})=3\cdot2-2\cdot\frac43=\frac{10}3$. A given key has depth at level $d$ when at least one of the other two shares its prefix, with probability $1-(1-q)^2=2q-q^2$, so $D_3=\sum_d(2\cdot2^{-d}-4^{-d})=4-\frac43=\frac83$.

The nodes with a single child waste space and time. The Patricia tree removes them.

**Definition P5.12.7 (the Patricia tree).** In $T(K)$ an internal node $w$ is a branching node when both $w0$ and $w1$ are prefixes of keys, and a one-way node when only one of them is. The Patricia tree $\mathrm{Pat}(K)$ keeps the branching nodes and the keys, and joins each branching node to the next branching node or key below it, so that a one-way node disappears together with the bit that it read. Its size is the number of branching nodes, and the Patricia depth of a key is the number of branching nodes that are prefixes of it.

Node: none · Lean: not yet stated

**Example P5.12.8 (two keys).** For $K=\{0110\ldots,0101\ldots\}$ the node $\varepsilon$ and the node $0$ have the single internal child $0$ and $01$ respectively, so they are one-way nodes, and the node $01$ has the children $010$ and $011$, so it is the only branching node. The Patricia tree has size $1$ and both keys have Patricia depth $1$, against the trie depth $3$.

**Example P5.12.9 (three keys).** For $K=\{0001\ldots,0010\ldots,1\ldots\}$ the node $\varepsilon$ is branching, the node $0$ is one-way, and the node $00$ is branching. The Patricia tree has size $2$, the key $1\ldots$ has Patricia depth $1$ and the other two keys have Patricia depth $2$.

The exact means are already known from P4 Chapter 8, where the random trie is studied with elementary probability: $s_n$ is the number $a_n$ of that chapter and $D_n$ is its $\mathrm{E}[D_n]$. They are collected here because every later step starts from them, and the rest of the section is about their size.

**Theorem P5.12.10 (level sums).** For $n\ge1$, with $p=2^{-d}$ in each term,
$$s_n=\sum_{d\ge0}2^d\Bigl(1-(1-p)^n-np(1-p)^{n-1}\Bigr),\qquad D_n=\sum_{d\ge0}\Bigl(1-(1-p)^{n-1}\Bigr).$$
Equivalently, for $n\ge2$,
$$s_n=\sum_{k=2}^n(-1)^k\binom nk\frac{k-1}{1-2^{1-k}},\qquad nD_n=\sum_{k=2}^n(-1)^k\binom nk\frac{k}{1-2^{1-k}}.$$

Node: none · Lean: not yet stated

**Theorem P5.12.11 (Patricia trees).** For $n\ge2$ the Patricia tree of $n$ keys has exactly $n-1$ nodes. The mean Patricia depth of a key is $D_n-1$. Hence a random trie has on the average $s_n-n+1$ one-way nodes, and a path from the root to a key has on the average exactly one.

Node: none · Lean: not yet stated

The sums are exact but say little about large $n$, because the alternating forms cancel enormously and the level sums hide their size in the transition near $d=\log_2n$. The tool that reads off the size is the Mellin transform: a harmonic sum has a transform that is a product, and the poles of the product give the expansion. Chapter 11 develops the method in general. Its converse mapping theorem, Theorem P5.11.20, moves the line of the inversion integral across the poles, and its Theorem P5.11.28 does this once and for all for the geometric harmonic sums $\sum_{k\ge0}\rho^{ak}g(x/\rho^k)$, which include the trie sums of this section; Example P5.11.31 is the size of a trie. The digital search tree of Section 12.2 has a transform of another shape, so the next lemma states Theorem P5.11.20 in the form used throughout this chapter, with hypotheses that are easy to check for a product of $\Gamma$ and factors periodic in $\operatorname{Im}s$.

**Lemma P5.12.12 (shifting the line).** Let $H:(0,\infty)\to\mathbb R$ be continuous and let $H^*(s)=\int_0^\infty H(x)x^{s-1}dx$ converge absolutely for $a<\operatorname{Re}s<b$. Suppose that $H^*$ extends to a meromorphic function on $\operatorname{Re}s>a$ with at most $K$ poles in each rectangle $\{\sigma+it:\sigma\in J,\ c\le t\le c+1\}$, for every compact interval $J\subset(a,\infty)$ and every real $c$, and that for every compact interval $J\subset(a,\infty)$ and every $\delta>0$ there are $A,B$ with $|H^*(\sigma+it)|\le A(1+|t|)^Be^{-\pi|t|/2}$ for all $\sigma\in J$ and all $t$, provided that $\sigma+it$ is at distance at least $\delta$ from every pole. Then for every $M>b$ such that the line $\operatorname{Re}s=M$ is at positive distance from all the poles,
$$H(x)=-\sum_{b\le\operatorname{Re}\rho<M}\operatorname{Res}_{s=\rho}\bigl(H^*(s)x^{-s}\bigr)+O(x^{-M})\qquad(x\to\infty),$$
where the sum, if it has infinitely many terms, is the limit of its parts with $|\operatorname{Im}\rho|<T_N$ along a sequence $T_N\in[N,N+1]$.

Node: none · Lean: `mellinInv_mellin_eq`, from Mathlib, for the inversion formula

**Example P5.12.13 (a function with one pole).** The function $H(x)=1-e^{-x}$ has $H^*(s)=-\Gamma(s)$ for $-1<\operatorname{Re}s<0$, and $-\Gamma(s)$ is meromorphic with the poles $0,-1,-2,\dots$ and the decay $e^{-\pi|t|/2}$. To the right of $b=0$ the only pole in $\operatorname{Re}s<\frac12$ is $s=0$, with the residue $-1$ of $-\Gamma(s)x^{-s}$. The lemma gives $H(x)=1+O(x^{-1/2})$, which is the true statement $1-e^{-x}\to1$, and the error is in fact smaller than every power of $x$.

**Example P5.12.14 (a harmonic sum).** A harmonic sum behaves differently from a single function, and this is what makes digital trees oscillate. Let $H(x)=\sum_{d\ge0}2^dg(x/2^d)$ with $g(x)=1-(1+x)e^{-x}$. Its transform, found in the proof of the theorem below, is $H^*(s)=-\Gamma(s+2)/(s(1-2^{1+s}))$ on $-2<\operatorname{Re}s<-1$. Besides the simple pole at $s=0$ it has a simple pole at every point $-1+2\pi ik/\ln2$, $k\in\mathbb Z$, a whole vertical line of them, because the factor $\sum_d2^{d(1+s)}$ that the levels contribute is periodic in $\operatorname{Im}s$. The lemma, with $b=-1$ and $M=\tfrac12$, turns the pole at $-1$ into the term $x/\ln2$ and the other poles of the line into $x$ times a Fourier series in $\log_2x$, which is the statement for the size below.

The size and the depth of a random trie have the Poissonized forms $F(x)=\sum_{d\ge0}2^dg(x/2^d)$ and $U(x)=\sum_{d\ge0}h(x/2^d)$, with $g(x)=1-(1+x)e^{-x}$ and $h(x)=1-e^{-x}$, and the Mellin transforms
$$F^*(s)=-\frac{\Gamma(s+2)}{s(1-2^{1+s})},\qquad U^*(s)=-\frac{\Gamma(s)}{1-2^{s}}.$$
With $\chi_k=2\pi ik/\ln2$, the poles $-1+\chi_k$ of $F^*$ and $\chi_k$ of $U^*$ produce the periodic functions
$$\delta_S(u)=\frac1{\ln2}\sum_{k\ne0}\frac{\Gamma(1+\chi_k)}{1-\chi_k}e^{-2\pi iku},\qquad \delta_D(u)=-\frac1{\ln2}\sum_{k\ne0}\Gamma(\chi_k)e^{-2\pi iku}.$$

**Theorem P5.12.15 (size and depth of a random trie).** With $\gamma$ Euler's constant, as $n\to\infty$,
$$s_n=\frac n{\ln2}+n\,\delta_S(\log_2n)+O(1),\qquad D_n=\log_2n+\frac\gamma{\ln2}+\frac12+\delta_D(\log_2n)+O\Bigl(\frac1n\Bigr).$$
The functions $\delta_S$ and $\delta_D$ are real, continuous, of period $1$ and mean $0$, and $|\delta_S|<1.6\cdot10^{-6}$ and $|\delta_D|<1.6\cdot10^{-6}$. Hence the Patricia tree has mean depth $\log_2n+\gamma/\ln2-\frac12+\delta_D(\log_2n)+O(1/n)$.

Node: none · Lean: not yet stated

The numbers are $1/\ln2=1.4426950$, $\gamma/\ln2+\frac12=1.3327462$ and $\gamma/\ln2-\frac12=0.3327462$. The trie of $n$ keys has about $1.4427\,n$ nodes, of which $0.4427\,n$ are one-way and are removed by the Patricia tree; a key is found after about $\log_2n+1.33$ bit inspections in the trie and $\log_2n+0.33$ in the Patricia tree.

### Proof

*Proof of the level sums.* For $n=1$ every term is $0$, and so are $s_1$ and $D_1$. For $n\ge2$ the sum for $s_n$ is Theorem P4.8.92 and its alternating form is Theorem P4.8.95; both count the internal nodes level by level, since a word of length $d$ is a prefix of a binomial number of keys with parameters $n$ and $p=2^{-d}$. The sum for $D_n$ is Theorem P4.8.100. Only the alternating form of $nD_n$ is new, and it comes from the sum for $D_n$ in the same way as the form of $s_n$ comes from its sum. By $n\binom{n-1}{k-1}=k\binom nk$,
$$n\bigl(1-(1-p)^{n-1}\bigr)=-n\sum_{j=1}^{n-1}(-1)^j\binom{n-1}jp^j=\sum_{k=2}^n(-1)^kk\binom nk\,p^{k-1},$$
with $k=j+1$. The sum over $k$ is finite, so it commutes with the sum over $d$, and $\sum_{d\ge0}2^{-d(k-1)}=1/(1-2^{1-k})$ for $k\ge2$. Therefore $nD_n$ is the stated sum. $\square$

*Proof of the theorem on Patricia trees.* Both statements are in P4 Chapter 8. The proof of Theorem P4.8.98 shows that the branching nodes of a trie of $n\ge2$ distinct keys are exactly $n-1$ in number, because contracting the one-way nodes leaves a tree in which every internal node has two children and the $n$ keys are the leaves. Theorem P4.8.109 gives the mean Patricia depth $D_n-1$, so the trie path of a key has on the average $D_n-(D_n-1)=1$ one-way node. The mean number of one-way nodes of the trie is $s_n$ minus the number $n-1$ of branching nodes. $\square$

*Proof of the lemma.* The idea is to check the three conditions of Theorem P5.11.20 for $f=H$, $F=H^*$, a line $\operatorname{Re}s=c$ with $a<c<b$ and the line $\operatorname{Re}s=d$ with $d=M$. The fundamental strip of $H$ contains $(a,b)$, and $H^*$ is integrable on $\operatorname{Re}s=c$ by the decay hypothesis with $J=\{c\}$, since there are no poles in $a<\operatorname{Re}s<b$. Condition (i): $H^*$ is meromorphic on $\operatorname{Re}s>a$, which is a neighbourhood of the closed strip $S$ between the two lines, and there is no pole on either line. Condition (ii): because there are at most $K$ poles with real part in $[c,M]$ in each rectangle of height $1$, the poles with imaginary part in $[N-1,N+2]$ number at most $3K$. The neighbourhoods of their heights of radius $\delta=1/(8K)$ have total length below $1$, so there is a height $T_N\in[N,N+1]$ such that the segments $\operatorname{Im}s=\pm T_N$ of $S$ stay at distance at least $\delta$ from all poles. On them the decay hypothesis with $J=[c,M]$ gives $|H^*(s)|\le A(1+T_N)^Be^{-\pi T_N/2}\to0$, and no pole has $|\operatorname{Im}\rho|=T_N$. Condition (iii): the line $\operatorname{Re}s=M$ keeps a distance $\delta_0>0$ from the poles, so the decay hypothesis with $J=\{M\}$ and $\delta=\delta_0$ makes $H^*$ integrable on it. Theorem P5.11.20, with the upper sign since $M>c$, gives $H(x)=-\sum_\rho\operatorname{Res}_{s=\rho}H^*(s)x^{-s}+R_M(x)$ with $|R_M(x)|\le\frac{x^{-M}}{2\pi}\int|H^*(M+it)|dt$, the sum being over the poles with $c<\operatorname{Re}\rho<M$, which are those with $b\le\operatorname{Re}\rho<M$, and taken over $|\operatorname{Im}\rho|<T_N$ with $N\to\infty$. $\square$

*Proof of the theorem on size and depth.* The level sums are awkward for the Mellin transform only because of the powers $(1-p)^n$, so the idea is to replace them by $e^{-np}$, which turns each level sum into a harmonic sum in the variable $x=n$, to expand the harmonic sums by the lemma, and at the end to show that the replacement costs only $O(1)$ and $O(1/n)$.

First the Poissonized sums. Let $g(x)=1-(1+x)e^{-x}$ and $F(x)=\sum_{d\ge0}2^dg(x/2^d)$. Each term is nonnegative, $g(x)\le x^2/2$ and $g\le1$, so $F$ converges and is continuous. In the same way $h(x)=1-e^{-x}$ and $U(x)=\sum_{d\ge0}h(x/2^d)$, with $h(x)\le x$.

Their Mellin transforms come from $g'(x)=xe^{-x}$ and $h'(x)=e^{-x}$ by integration by parts. For $-2<\operatorname{Re}s<0$ the boundary terms of $\int_0^\infty g(x)x^{s-1}dx=\bigl[g(x)x^s/s\bigr]_0^\infty-\frac1s\int_0^\infty x^{s+1}e^{-x}dx$ vanish, since $g(x)=O(x^2)$ at $0$ and $g(x)=O(1)$ at $\infty$, and $g^*(s)=-\Gamma(s+2)/s$. In the same way $h^*(s)=-\Gamma(s+1)/s=-\Gamma(s)$ for $-1<\operatorname{Re}s<0$. The substitution $x=2^dy$ gives $\int_0^\infty2^dg(x/2^d)x^{s-1}dx=2^{d(1+s)}g^*(s)$, and the terms are nonnegative functions of $x$ times $x^{\sigma-1}$ for a real $\sigma$, so the sum and the integral commute for $\operatorname{Re}s<-1$ by monotone convergence: $F^*(s)=g^*(s)\sum_d2^{d(1+s)}=-\Gamma(s+2)/(s(1-2^{1+s}))$ for $-2<\operatorname{Re}s<-1$. In the same way $U^*(s)=-\Gamma(s)/(1-2^s)$ for $-1<\operatorname{Re}s<0$.

The hypotheses of the lemma hold. Both transforms are meromorphic on all of $\mathbb C$. The factor $1/(1-2^{1+s})$ is periodic in $t=\operatorname{Im}s$ with period $2\pi/\ln2$, so it is bounded on the set of points at distance at least $\delta$ from its poles with $\sigma$ in a closed interval (a periodic continuous function on a compact set in one period). The factor $1/s$ is bounded by $1/\delta$ at distance $\delta$ from $0$. By Theorem P5.11.14 (d), $|\Gamma(s+2)|\le A(1+|t|)^{B}e^{-\pi|t|/2}$ uniformly for $\sigma$ in a closed interval. The poles with $\operatorname{Re}s>-2$ of $F^*$ are $s=0$ and $s=-1+\chi_k$, $k\in\mathbb Z$, with $\chi_k=2\pi ik/\ln2$, evenly spaced. So the lemma applies to $F$ with $a=-2$, $b=-1$, and to $U$ with $a=-1$, $b=0$. Equivalently, $F$ and $U$ are geometric harmonic sums with $\rho=2$ and $a=1$ and $a=0$, and Theorem P5.11.28 applies to them with $c=-\frac32$ and $c=-\frac12$: the kernels satisfy $g(y)\le\min(y^2/2,1)\le y^{3/2}$ and $h(y)\le\min(y,1)\le y^{1/2}$, and $g^*$, $h^*$ decay exponentially on vertical lines.

Now the residues. At $s=-1+\chi_k$ the factor $1-2^{1+s}=1-2^{\chi_k}=1-e^{2\pi ik}$ vanishes, with derivative $-\ln2\cdot2^{1+s}=-\ln2$, so the pole is simple with the residue $-\Gamma(1+\chi_k)/\bigl((-1+\chi_k)(-\ln2)\bigr)\cdot x^{1-\chi_k}=\Gamma(1+\chi_k)\,x^{1-\chi_k}/\bigl(\ln2\,(\chi_k-1)\bigr)$. Its negative is $x\,x^{-\chi_k}\Gamma(1+\chi_k)/(\ln2\,(1-\chi_k))$, and $x^{-\chi_k}=e^{-2\pi ik\log_2x}$. For $k=0$ this is $x/\ln2$. At $s=0$ the function $F^*(s)x^{-s}$ is $-\Gamma(2)/(s(1-2))=1/s$ near $0$, so the residue is $1$ and its negative is $-1$. Thus, by the lemma with $M=\frac12$,
$$F(x)=\frac x{\ln2}+x\,\delta_S(\log_2x)-1+O(x^{-1/2}).$$
For $U$ the pole at $s=\chi_k$, $k\ne0$, is simple with residue $-\Gamma(\chi_k)x^{-\chi_k}/(-\ln2)=\Gamma(\chi_k)x^{-\chi_k}/\ln2$, whose negative gives the term of $\delta_D$. At $s=0$ the pole is double. With $\Gamma(s)=\frac1s-\gamma+O(s)$ and $1-2^s=-s\ln2\,\bigl(1+\frac12s\ln2+O(s^2)\bigr)$,
$$U^*(s)x^{-s}=\frac{\frac1s-\gamma+O(s)}{s\ln2\,(1+\frac12s\ln2+O(s^2))}\,(1-s\ln x+O(s^2))=\frac1{s^2\ln2}\Bigl(1-\gamma s-\tfrac12s\ln2-s\ln x+O(s^2)\Bigr),$$
whose residue is $-\frac1{\ln2}\bigl(\gamma+\frac12\ln2+\ln x\bigr)$. The negative is $\log_2x+\gamma/\ln2+\frac12$. So $U(x)=\log_2x+\gamma/\ln2+\frac12+\delta_D(\log_2x)+O(x^{-M})$ for every $M>0$ not the real part of a pole.

The functions $\delta_S$ and $\delta_D$ are real, because the coefficient for $-k$ is the complex conjugate of the coefficient for $k$, as $\Gamma(\bar s)=\overline{\Gamma(s)}$. They have mean $0$ and period $1$ by the form of the series, which converges absolutely. For the size, $|\Gamma(1+iy)|^2=\pi y/\sinh\pi y$ and $|\Gamma(iy)|^2=\pi/(y\sinh\pi y)$ for real $y$: by $\Gamma(z)\Gamma(1-z)=\pi/\sin\pi z$ at $z=iy$ and $\Gamma(1-iy)=-iy\,\overline{\Gamma(iy)}$ one gets $-iy|\Gamma(iy)|^2=\pi/(i\sinh\pi y)$, and $\Gamma(1+iy)=iy\Gamma(iy)$. At $y=2\pi/\ln2=9.0647$ the terms $k=\pm1$ of $\delta_S$ and $\delta_D$ have the modulus $7.818\cdot10^{-7}$ and $7.866\cdot10^{-7}$, so they contribute at most $1.564\cdot10^{-6}$ and $1.574\cdot10^{-6}$. For $|k|\ge2$ one has $y=2\pi|k|/\ln2\ge18.1$ and $\sinh\pi y\ge e^{\pi y}/4$, so $|\Gamma(1+iy)|\le\sqrt{4\pi y}\,e^{-\pi y/2}$ and $|\Gamma(iy)|\le\sqrt{4\pi/y}\,e^{-\pi y/2}$, and the terms of both series are at most $10^{-12}$ in modulus for $k=\pm2$ and decrease faster than a geometric sequence of ratio $10^{-5}$. All the terms with $|k|\ge2$ add up to less than $10^{-11}$. This gives the two bounds.

Finally, the return to the integer $n$. The exact sums of the theorem on level sums differ from $F(n)$ and $U(n)$ term by term, and the difference of one term is controlled by an elementary inequality. For $0\le p\le1$ and $m\ge1$ one has $0\le1-p\le e^{-p}$, and $a^m-b^m\le ma^{m-1}(a-b)$ for $0\le b\le a$, so with $a=e^{-p}$, $b=1-p$ and $e^{-p}-1+p\le p^2/2$,
$$0\le e^{-mp}-(1-p)^m\le\tfrac12\,m\,p^2e^{-(m-1)p}.$$
Write $x=np$, so that $mp\le x$ and $e^{p}\le e$ for $m\in\{n-2,n-1,n\}$. For $s_n$ the term of level $d$ is $2^d$ times the difference of $(1-p)^n+np(1-p)^{n-1}$ and $(1+x)e^{-x}$. By the inequality, applied to $(1-p)^n$ and to $(1-p)^{n-1}$, that difference is at most $\frac12np^2e^{-(n-1)p}+np\bigl[\frac12(n-1)p^2e^{-(n-2)p}+pe^{-(n-1)p}\bigr]\le C\,p\,x(1+x)e^{-x}$ with an absolute constant $C$. Multiplied by $2^d=1/p$, it is at most $C\,x(1+x)e^{-x}\le C'\min(x,x^{-2})$ with $x=n2^{-d}$. The numbers $x=n2^{-d}$ form a geometric sequence of ratio $\frac12$, so the sum over $d$ is at most a constant, and $s_n=F(n)+O(1)$. For the depth, $\bigl|(1-p)^{n-1}-e^{-np}\bigr|\le\bigl|(1-p)^{n-1}-e^{-(n-1)p}\bigr|+e^{-(n-1)p}(1-e^{-p})\le C\,p\,(1+x)e^{-x}=C\,\frac xn(1+x)e^{-x}$, and the sum over the same geometric sequence is $O(1/n)$. Hence $D_n=U(n)+O(1/n)$. Taking $x=n$ in the expansions of $F$ and $U$ gives the two statements. The statement on Patricia trees is the theorem on Patricia trees. $\square$

### Examples

**Example P5.12.16 (a table).** The alternating forms give the exact values
$$\begin{array}{c|ccccc}n&2&3&4&5&6\\\hline s_n&2&\frac{10}3&\frac{100}{21}&\frac{652}{105}&\frac{24922}{3255}\\ D_n&2&\frac83&\frac{22}7&\frac{368}{105}&\frac{2470}{651}\end{array}$$
and for larger $n$ the level sums give $s_{100}=143.26928$, $D_{100}=7.969375$, $s_{1000}=1441.6962$ and $D_{1000}=11.29781$. The ratio $s_n/n$ is $1.4327$ at $n=100$, $1.4417$ at $n=1000$ and $1.44260$ at $n=10^4$, approaching $1/\ln2=1.44270$ from below.

**Example P5.12.17 (what the correction means).** The theorem predicts $s_n-n/\ln2-n\,\delta_S(\log_2n)=O(1)$, and in fact the difference is $-1.00035$, $-1.00010$, $-1.00008$ and $-1.00007$ for $n=10$, $50$, $100$ and $200$, which is the $-1$ that the pole at $s=0$ gives, up to a small remainder. For the depth, $D_n-\log_2n-\gamma/\ln2-\frac12-\delta_D(\log_2n)$ equals $-0.0734$, $-0.01448$, $-0.007226$ and $-0.003610$ at $n=10$, $50$, $100$ and $200$, so that $n$ times it is near $-0.72$, in agreement with the claim $O(1/n)$. The oscillation itself is invisible: $\delta_D(\log_2100)$ is of the order $10^{-6}$ and the term of order $1/n$ is $10^{-2}$.

**Example P5.12.18 (Patricia against trie).** For $n=1000$ the trie has $s_n=1441.70$ nodes and the Patricia tree $999$, so $442.70$ nodes, that is $0.4427\,n$, are one-way, in agreement with $1/\ln2-1=0.44270$. A key has mean trie depth $11.298$ and mean Patricia depth $10.298$ there.

### Exercises

Start with Exercises 1 to 3, which make the exact sums and one transform concrete. Exercise 4 shows that the oscillation survives every alphabet, because its source is the equal split of a node, and Exercise 7 explains why it is so small. Exercises 8 and 9 run the whole Mellin computation for two new costs, and Exercise 9, the cost of an unsuccessful search, is the best test of the proof. Exercise 10 shows that the Poissonized size has no error term of any power order, so that all the $O(1)$ of the theorem comes from the return to a fixed $n$.

1. [10] Compute $s_4$ and $D_4$ from the level sums, and the mean number of one-way nodes of a trie of $4$ keys.
2. [M20] Show that $s_n=\sum_{k=2}^n(-1)^k\binom nk(k-1)/(1-2^{1-k})$ gives $s_3=\frac{10}3$, and find $s_5$ from it.
3. [M20] Show that $g(x)=1-(1+x)e^{-x}$ has $\int_0^\infty g(x)x^{s-1}dx=-\Gamma(s+2)/s$ on $-2<\operatorname{Re}s<0$, and that at $s=-1$ the value is $1$, by direct integration.
4. [M25] The keys are random strings over an alphabet of $M\ge2$ letters, with equal probabilities. Show that the mean size of the trie is $n/\ln M+n\,\delta(\log_Mn)+O(1)$ for a periodic $\delta$ of period $1$ and mean $0$, and evaluate $1/\ln M$ for $M=3,4,16$.
5. [M20] Show that the mean number of one-way nodes in a trie of $n$ keys is $n(1/\ln2-1)+n\,\delta_S(\log_2n)+O(1)$, and that it is $\frac{37}{21}$ for $n=4$.
6. [M15] Show that $\delta_S$, $\delta_D$ are real with mean $0$, from the series.
7. [HM22] Prove $|\Gamma(1+iy)|^2=\pi y/\sinh\pi y$ and find, for $y=2\pi/\ln2$, the modulus of the coefficient of $e^{\mp2\pi iu}$ in $\delta_S$.
8. [HM24] Show that the mean number of internal nodes of the trie that have exactly two keys below them is $n/(2\ln2)+n\,\delta(\log_2n)+O(1)$, and that the mean number of such nodes is $0.72135\,n$ for $n=1000$.
9. [HM25] A new random key is searched in a trie of $n$ random keys, and the search reads one bit at each internal node on the path of the new key. Show that the mean number of bits read is $\log_2n+(\gamma-1)/\ln2+\frac12+\delta(\log_2n)+O(1/n)$ with a periodic $\delta$, and that $(\gamma-1)/\ln2+\frac12=-0.10995$.
10. [M22] Show that $F(x)=x/\ln2+x\,\delta_S(\log_2x)-1+O(x^{-M})$ for every $M>0$ that is not the real part of a pole, and find the difference at $x=10$ numerically.

### Lean

The project states the trie and the digital search tree of TAOCP Section 6.3 as the types `TAOCP.S6_3.Trie` and `TAOCP.S6_3.Dst`, with the search `TAOCP.S6_3.Trie.search_iff` proved correct, the bound `TAOCP.S6_3.Trie.depth_le` on the depth by the length of the longest key, and the internal path length `TAOCP.S6_3.Dst.ipl`. Nothing about the average case is stated: the level sums, the Patricia tree and the asymptotics of this section have no Lean statement. For the analysis Mathlib has the Mellin transform `mellin`, the convergence predicate `MellinConvergent`, the inversion theorem `mellinInv_mellin_eq`, the integral formula `Complex.Gamma_eq_integral` and the reflection formula `Complex.Gamma_mul_Gamma_one_sub`, which is the formula used for $|\Gamma(1+iy)|$. The decay of $\Gamma$ on vertical lines and the shift of contour are not in Mathlib in the form of the lemma.

### Notes and history

The trie was proposed by de la Briandais in 1959 and named by Fredkin in 1960, from the word retrieval. The Patricia tree is due to Morrison (1968). TAOCP Section 6.3 gives the sums of the first theorem and their size for large $n$, and P4 Chapter 8 derives the exact means by elementary probability, with bounds but without the oscillation. The treatment by Mellin transforms is the method of FlSe09 Section B.7, and it explains the oscillation: it comes from the equal spacing of the poles of $1/(1-2^{1+s})$ on a vertical line, so it is a property of the equal split of each node into two. Exercise 4 shows that over an alphabet of $M$ letters the period in $\log_Mn$ is still $1$. Section 12.2 applies the same method to radix exchange sorting and to digital search trees.
