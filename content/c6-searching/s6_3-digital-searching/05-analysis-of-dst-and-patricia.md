---
title: Analysis of digital search trees and Patricia
follows: "6.3"
nodes: ["6.3-def-random-dst", "6.3-def-random-patricia", "6.3-thm-dst-gf", "6.3-thm-dst-exact", "6.3-thm-dst-asymptotic", "6.3-thm-patricia-path", "6.3-thm-patricia-unsuccessful", "6.3-alg-dst-means", "6.3-alg-patricia-means"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Analysis of digital search trees and Patricia

### Overview

A successful search in a trie reads $\lg N+1.33$ digits. Does the digital search tree, which keeps a key in every node, do better, and does Patricia, which skips the bits that decide nothing? The answers are $\lg N-1.72$ bits for the digital search tree and $\lg N+0.33$ bit inspections for Patricia, and the failing searches have their own constants. The method is the one of the previous part: a generating function gives an exact alternating sum, and a contour integral gives the asymptotic form. What is new is a product. For the digital search tree the function $f$ in the sum is $f(n)=\prod_{j=1}^{n-2}(1-2^{-j})$, so the pole at $s=1$ is double as before, but the constant now contains the number $\alpha=\sum_{j\ge1}\frac1{2^j-1}$.

### The ideas

The digital search tree has a memory: its shape depends on the order of insertion, and the $(N+1)$-st key falls on an empty link at depth $d$ with probability $2^{-d}$. Averaged over the trees, this gives a recurrence for the generating function of the depths in one line.

After the coefficients are extracted, the sum has terms $\binom Nn\prod(1-2^{-j})$. The product tends to the constant $0.2888\ldots$ as $n$ grows, so the sum looks like the sum for tries with a correction, and that is why the main terms resemble those for tries.

Patricia is the trie with one bit inspection taken off each key: its total depth is that of the trie minus $n$, an identity between two recurrences that induction proves.

The failing search in Patricia needs a different tool. Its generating function satisfies an equation with the factor $e^z+1$, and the substitution $A(z)=(e^z-1)h(z)$ turns it into $h(2z)-h(z)=\tanh(z/2)$. The Bernoulli numbers come from the series of $\tanh$, and the constant comes from the Mellin transform of $\tanh$, which brings in the Riemann zeta function.

### Definitions, results and proofs

The first model is the digital search tree built by inserting random keys one after another.

**Definition C6.6.3.21 (random digital search tree).** A random digital search tree of $N$ keys is the digital search tree made by inserting $N$ keys in sequence into the empty tree, the keys having independent uniform bits; $g_N(z)$ is the mean of $a(z)=\sum z^{d(x)}$ over its nodes $x$, $\bar C_N=g_N'(1)$ is the mean internal path length, and $U^D_N=g_N(\frac12)$ is the mean number of bits read by a failing search for a further random key.

Node: 6.3-def-random-dst · Lean: not yet stated

The mean cost of a successful search is $\bar C_N/N$ bit reads and $1+\bar C_N/N$ equality tests, when the key searched for is one of the $N$ keys with equal probability. By Lemma C6.6.3.7, $U^D_N$ is also the mean depth of the $(N+1)$-st node. The model determines all of $g_0,g_1,\ldots$, with $g_0=0$ and $g_1=1$.

For $N=2$ the second key is the left or the right child of the root with equal probabilities, so both trees have the depths $0,1$, and $g_2(z)=1+z$, $\bar C_2=1$, $U^D_2=g_2(\frac12)=\frac32$. For $N=3$ the third key goes to the same side as the second with probability $\frac12$ and then lies at depth $2$, or to the other side and lies at depth $1$. So $g_3(z)=1+\frac32z+\frac12z^2$, $\bar C_3=\frac32+1=\frac52$ and $U^D_3=1+\frac34+\frac18=\frac{15}8$.

The computation for $N=3$ suggests the general rule, which is a recurrence for $g_N$ in which $N$ moves one step at a time.

**Theorem C6.6.3.22 (generating functions of the digital search tree).** For $N\ge0$ the functions of a random digital search tree satisfy $g_{N+1}(z)=g_N(z)+1+(z-1)g_N(z/2)$ and $g_N(z)=\sum_{k\ge0}\binom N{k+1}\prod_{j=0}^{k-1}(2^{-j}z-1)$.

Node: 6.3-thm-dst-gf · Lean: not yet stated

The first formula involves only the two values $z$ and $z/2$. The second is its solution, a finite sum for each $N$ in the products $P_k(z)=\prod_{j=0}^{k-1}(2^{-j}z-1)$.

From $g_3(z)=1+\frac32z+\frac12z^2$ the recurrence gives $g_4(z)=g_3(z)+1+(z-1)\bigl(1+\frac34z+\frac18z^2\bigr)=1+\frac74z+\frac98z^2+\frac18z^3$, and the values $g_4(1)=4$ and $g_4'(1)=\frac74+\frac94+\frac38=\frac{35}8$ are right: there are four nodes, and $\bar C_4=\frac{35}8$. The sum for $N=3$ has the terms $k=0$: $\binom31=3$; $k=1$: $\binom32(z-1)=3z-3$; $k=2$: $\binom33(z-1)(\frac z2-1)=\frac{z^2}2-\frac{3z}2+1$, and they add to $1+\frac32z+\frac12z^2=g_3(z)$.

The recurrence is Lemma C6.6.3.7 averaged over the trees. The closed form then follows by induction on $N$, using the relation $P_{k+1}(z)=(z-1)P_k(z/2)$ and Pascal's rule.

*Proof.* Let $a_N(z)$ be the level generating function of a tree of $N$ keys, and $b_N(z)$ that of its empty links. The $(N+1)$-st key is independent of the tree. By the lemma it falls on the empty link $e$ with probability $2^{-d(e)}$, and it adds the term $z^{d(e)}$. So for a given tree the mean of $a_{N+1}(z)-a_N(z)$ is $\sum_e2^{-d(e)}z^{d(e)}=b_N(z/2)=1+(z-1)a_N(z/2)$. Taking the mean over trees gives $g_{N+1}(z)-g_N(z)=1+(z-1)g_N(z/2)$.

For the formula, note $P_{k+1}(z)=(z-1)P_k(z/2)$, because the factor $j=0$ of $P_{k+1}(z)$ is $z-1$ and the factors $j\ge1$ are the factors $j-1$ of $P_k(z/2)$. The formula holds for $N=0$, where all the binomials vanish. Assume it for $N$. Then $g_N(z)+1+(z-1)g_N(z/2)=\sum_{k\ge0}\binom N{k+1}P_k(z)+1+\sum_{k\ge0}\binom N{k+1}P_{k+1}(z)$. In the last sum put $k+1\to k$, and write $1=\binom N0P_0$. The total is $\sum_{k\ge0}\bigl[\binom N{k+1}+\binom Nk\bigr]P_k(z)=\sum_{k\ge0}\binom{N+1}{k+1}P_k(z)=g_{N+1}(z)$. $\square$

Differentiating the closed form gives the means in the shape that the contour integral needs.

**Theorem C6.6.3.23 (exact values for the digital search tree).** For $N\ge0$, $\bar C_N=\sum_{n\ge2}(-1)^n\binom Nn\prod_{j=1}^{n-2}(1-2^{-j})$ and $U^D_N=\bar C_{N+1}-\bar C_N=\sum_{n\ge1}(-1)^{n-1}\binom Nn\prod_{j=1}^{n-1}(1-2^{-j})$.

Node: 6.3-thm-dst-exact · Lean: not yet stated

The empty product is $1$. The first sum has the shape of the sums for tries, with the factor $f(n)=\prod_{j=1}^{n-2}(1-2^{-j})$ in the place of a rational function of $n$ and $2^n$.

For $N=3$ the first sum is $\bar C_3=\binom32\cdot1-\binom33(1-\frac12)=3-\frac12=\frac52$, and for $N=4$ it is $\bar C_4=6-4\cdot\frac12+\frac12\cdot\frac34=\frac{35}8$, as in the previous theorem. The second sum gives $U^D_3=\binom31-\binom32\cdot\frac12+\binom33\cdot\frac12\cdot\frac34=3-\frac32+\frac38=\frac{15}8$, which equals $\bar C_4-\bar C_3=\frac{35}8-\frac{20}8$.

The proof differentiates the closed form at $z=1$ for the first formula and evaluates it at $z=\frac12$ for the second.

*Proof.* The factor $j=0$ of $P_k(z)$ is $z-1$. For $k\ge1$ the derivative at $z=1$ is the product of the other factors at $z=1$, which is $P_k'(1)=\prod_{j=1}^{k-1}(2^{-j}-1)$, and $P_0'=0$. So $\bar C_N=g_N'(1)=\sum_{k\ge1}\binom N{k+1}\prod_{j=1}^{k-1}(2^{-j}-1)$. Put $n=k+1$ and use $2^{-j}-1=-(1-2^{-j})$. The sign is $(-1)^{n-2}=(-1)^n$, and the product has $n-2$ factors. For the second statement, differentiate the recurrence of the previous theorem at $z=1$: $g_{N+1}'(1)-g_N'(1)=g_N(\frac12)$, since the derivative of $(z-1)g_N(z/2)$ at $1$ is $g_N(\frac12)$. So $U^D_N=\bar C_{N+1}-\bar C_N$. Evaluate the closed form at $z=\frac12$: $P_k(\frac12)=\prod_{j=0}^{k-1}(2^{-j-1}-1)=\prod_{j=1}^{k}(2^{-j}-1)$, and $n=k+1$ gives the stated sum. $\square$

The asymptotic form needs the poles of the product, and with them the number $\alpha$.

**Theorem C6.6.3.24 (asymptotic values for the digital search tree).** With $\alpha=\sum_{j\ge1}\frac1{2^j-1}=1.606695\ldots$, $s=\frac{\gamma-1}{\ln2}+\frac12-\alpha=-1.716644\ldots$ and $c=\frac52-\alpha+\frac{\gamma-1/2}{\ln2}=1.004704\ldots$, the means are $\bar C_N=N\lg N+sN+\lg N+c+N\delta_D(N)+\eta_D(N)$ with $\eta_D(N)$ bounded, and $U^D_N=\lg N+s+\frac1{\ln2}+\frac3{2N\ln2}+\delta_D'(N)+O(N^{-2})$, where $\delta_D$ and $\delta_D'$ are series of oscillating terms of period $1$ in $\lg N$, with the amplitudes $1.73\cdot10^{-7}$ and $1.57\cdot10^{-6}$.

Node: 6.3-thm-dst-asymptotic · Lean: not yet stated

A successful search in a digital search tree reads $\lg N-1.72$ bits on the average and makes one more equality test, and a failing search reads $\lg N-0.27$ bits. The trie reads $3.05$ digits more on the average for a successful search, which is the price of its leaves and of the comparison deferred to the end.

At $N=1000$ the theorem predicts $\bar C_N/N-\lg N-s=(\lg N+c)/N=0.01097$, and the table gives $\bar C_N/N=8.2601$ against $\lg N+s=8.2491$, a difference of $0.0110$. At $N=3000$ the failing search gives $U^D_N=11.2775$ against $\lg N+s+\frac1{\ln2}=11.2768$, and the difference $7.2\cdot10^{-4}$ is the term $\frac3{2N\ln2}$.

The proof follows the steps of Theorem C6.6.3.18 with a different function. It is $f(s)=\prod_{i\ge0}\bigl(1-2^{1-s-i}\bigr)^{-1}\prod_{j\ge1}(1-2^{-j})$, which equals $\prod_{j=1}^{n-2}(1-2^{-j})$ at the integers $s=n$. Its poles give the residues of $fB$ at the double poles $s=1$ and $s=0$, and the rest is bounded. For $U^D_N$ the formula for $\bar C_N$ must not be differenced, because the oscillating terms of $\bar C_N$ are not known to have small differences; the second sum of Theorem C6.6.3.23 gets a function of its own.

*Proof.* Steps 1 and 2 of the proof of Theorem C6.6.3.18 apply to any $f$ that is analytic except at poles and grows at most polynomially on a sequence of circles of radius tending to infinity that avoid the poles. Here $\prod_{j=1}^{n-2}(1-2^{-j})=Q/\prod_{i\ge0}(1-2^{1-n-i})$ with $Q=\prod_{j\ge1}(1-2^{-j})$, because $\prod_{i\ge0}(1-2^{1-n-i})=\prod_{j\ge n-1}(1-2^{-j})$. So take $f(s)=Q/\prod_{i\ge0}(1-2^{1-s-i})$. It is bounded for $\mathrm{Re}\,s\ge\frac32$ and decays to the left. Its poles are at $s=1-i+\chi_k$ for $i\ge0$ and $\chi_k=2\pi ik/\ln2$.

The pole at $s=1$. Put $s=1+\varepsilon$. The factor $i=0$ is $1-2^{-\varepsilon}=\varepsilon\ln2\bigl(1-\frac{\varepsilon\ln2}2+\cdots\bigr)$. The factors $i\ge1$ are $1-2^{-i}2^{-\varepsilon}$, whose product is $Q\bigl(1+\varepsilon\alpha\ln2+\cdots\bigr)$, since the derivative of the logarithm at $\varepsilon=0$ is $\ln2\sum_{i\ge1}\frac{2^{-i}}{1-2^{-i}}=\alpha\ln2$. So $f=\frac1{\varepsilon\ln2}+\bigl(\frac12-\alpha\bigr)+O(\varepsilon)$. With the kernel $B=\frac N\varepsilon\bigl(1+(\psi(N)+\gamma-1)\varepsilon+\cdots\bigr)$ of the proof for tries, the residue is $N\bigl[\frac{\psi(N)+\gamma-1}{\ln2}+\frac12-\alpha\bigr]=N\lg N+sN-\frac1{2\ln2}+O(1/N)$, since $N\psi(N)=N\ln N-\frac12+O(1/N)$.

The pole at $s=0$. Put $s=\varepsilon$. The factor $i=0$ of the denominator is $1-2^{1-\varepsilon}=-(1-2\varepsilon\ln2+\cdots)$, the factor $i=1$ is $1-2^{-\varepsilon}=\varepsilon\ln2\bigl(1-\frac{\varepsilon\ln2}2+\cdots\bigr)$, and the factors $i\ge2$ give $Q(1+\varepsilon\alpha\ln2+\cdots)$ as before. So $f=-\frac1{\varepsilon\ln2}-\bigl(\frac52-\alpha\bigr)+O(\varepsilon)$. The kernel is $B=N!\,\Gamma(-\varepsilon)/\Gamma(N+1-\varepsilon)=-\frac1\varepsilon\bigl(1+H_N\varepsilon+\cdots\bigr)$, because $\Gamma(-\varepsilon)=-\frac1\varepsilon(1+\gamma\varepsilon+\cdots)$ and $\gamma+\psi(N+1)=H_N$. The residue is $\frac{H_N}{\ln2}+\frac52-\alpha=\lg N+\frac\gamma{\ln2}+\frac52-\alpha+O(1/N)$. Together with the term $-\frac1{2\ln2}$ of the pole at $s=1$ this gives the constant $c$.

The poles with $k\ne0$ at $s=1+\chi_k$. Since $2^{-\chi_k}=e^{-2\pi ik}=1$, the other factors of $f$ at this point are the same as at $s=1$, and the residue of $f$ is $\frac1{\ln2}$ for all $k$. The terms are $\frac N{\ln2}\Gamma(-1-\chi_k)N^{\chi_k}$, with the amplitude $\frac{2|\Gamma(iy)|}{\ln2\sqrt{1+y^2}}=1.7\cdot10^{-7}$ for $y=2\pi/\ln2$ and $k=\pm1$. The poles at $s=\chi_k$ with $k\ne0$ give the terms $-\frac1{\ln2}\Gamma(-\chi_k)N^{\chi_k}$, of amplitude $\frac{2|\Gamma(iy)|}{\ln2}=1.57\cdot10^{-6}$ for the pair $k=\pm1$. At the poles with $\mathrm{Re}\,s\le-1$ the kernel is regular, $B(N+1,m)=O(N^{-m})$, so they give $O(1/N)$. The replacement of $B(N+1,-1-\chi_k)$ by $\Gamma(-1-\chi_k)N^{1+\chi_k}$ is uniform in $k$ by Step 5 of the proof for tries, and its error goes into $\eta_D$.

The failing search. Apply the method to the second sum of Theorem C6.6.3.23. There $U^D_N=-\sum_{n=1}^N(-1)^n\binom Nnu(n)$ with $u(s)=Q/\prod_{i\ge0}(1-2^{-s-i})$, which equals $\prod_{j=1}^{n-1}(1-2^{-j})$ at the integers $n\ge1$. The poles of $u$ are at $s=-i+\chi_k$. At $s=\varepsilon$ the factor $i=0$ is $\varepsilon\ln2\bigl(1-\frac{\varepsilon\ln2}2+\cdots\bigr)$ and the others give $Q(1+\varepsilon\alpha\ln2+\cdots)$, so $u=\frac1{\varepsilon\ln2}+\frac12-\alpha+O(\varepsilon)$. With $B=-\frac1\varepsilon(1+H_N\varepsilon+\cdots)$ the residue of $uB$ is $-\frac{H_N}{\ln2}-\frac12+\alpha$, and so this double pole contributes $\frac{H_N}{\ln2}+\frac12-\alpha=\lg N+s+\frac1{\ln2}+\frac1{2N\ln2}+O(N^{-2})$ to $U^D_N$. The pole at $s=-1$ has the residue $-\frac1{\ln2}$ of $u$ and the value $B(N+1,1)=\frac1{N+1}$, which adds $\frac1{(N+1)\ln2}$. The poles at $\chi_k$ give $\delta_D'$, with the terms $-\frac1{\ln2}\Gamma(-\chi_k)N^{\chi_k}$ and the amplitude $1.57\cdot10^{-6}$. The total is the formula of the theorem. $\square$

The constants are $s=-1.71664$ and $c=1.00470$, and for the failing search $s+\frac1{\ln2}=-0.27395$. Two checks on the proof can be read from the numbers. For $N$ from $100$ to $4000$, the quantity $N(\bar C_N-N\lg N-sN-\lg N-c-N\delta_D(N))$ stays between $1.05$ and $1.11$, so the remainder $\eta_D(N)$ is about $1.08/N$. And $N(U^D_N-\lg N-s-\frac1{\ln2})$ is $2.163$ at $N=1000$, against $\frac3{2\ln2}=2.1640$. The first table lists exact values, with a fraction wherever the denominator is at most $1000$.

| $N$ | $\bar C_N$ | $\bar C_N/N$ | $\lg N+s$ | $U^D_N$ | $\lg N+s+1/\ln2$ |
|---|---|---|---|---|---|
| 1 | 0 | 0.0000 | -1.7166 | 1.0000 | -0.2739 |
| 2 | 1 | 0.5000 | -0.7166 | 1.5000 | 0.7261 |
| 3 | 5/2 | 0.8333 | -0.1317 | 1.8750 | 1.3110 |
| 4 | 35/8 | 1.0938 | 0.2834 | 2.1719 | 1.7261 |
| 5 | 419/64 | 1.3094 | 0.6053 | 2.4170 | 2.0480 |
| 6 | 8.9639 | 1.4940 | 0.8683 | 2.6258 | 2.3110 |
| 7 | 11.5897 | 1.6557 | 1.0907 | 2.8079 | 2.5334 |
| 8 | 14.3976 | 1.7997 | 1.2834 | 2.9694 | 2.7261 |
| 9 | 17.3670 | 1.9297 | 1.4533 | 3.1146 | 2.8960 |
| 10 | 20.4816 | 2.0482 | 1.6053 | 3.2465 | 3.0480 |
| 11 | 23.7281 | 2.1571 | 1.7428 | 3.3672 | 3.1855 |
| 12 | 27.0953 | 2.2579 | 1.8683 | 3.4787 | 3.3110 |
| 16 | 41.6036 | 2.6002 | 2.2834 | 3.8540 | 3.7261 |
| 20 | 57.4848 | 2.8742 | 2.6053 | 4.1514 | 4.0480 |
| 25 | 78.8711 | 3.1548 | 2.9272 | 4.4534 | 4.3699 |
| 30 | 101.6543 | 3.3885 | 3.1902 | 4.7029 | 4.6329 |

For large $N$ the recurrences of all three structures, evaluated in floating point, show the same agreement.

| $N$ | $\bar C_N/N$ | $\lg N+s$ | $U^D_N$ | $\lg N+s+1/\ln2$ | $P_N/N$ | $\lg N+\kappa-1$ | $a_N$ | $\lg N-0.31875$ |
|---|---|---|---|---|---|---|---|---|
| 100 | 5.0038 | 4.9272 | 6.3913 | 6.3699 | 6.9694 | 6.9766 | 6.3323 | 6.3251 |
| 1000 | 8.2601 | 8.2491 | 9.6940 | 9.6918 | 10.2978 | 10.2985 | 9.6478 | 9.6470 |
| 3000 | 9.8383 | 9.8341 | 11.2775 | 11.2768 | 11.8833 | 11.8835 | 11.2322 | 11.2320 |

Patricia has its own model, with the root fixed by the first position at which the keys do not all agree.

**Definition C6.6.3.25 (random Patricia tree).** A random Patricia tree of $n$ keys is the Patricia tree of $n$ keys with independent uniform bits; $P_n$ is the mean sum over its keys of the number of branch nodes on the path of the key, and $a_n$ is the mean number of branch nodes on the path of a failing search for a further random key.

Node: 6.3-def-random-patricia · Lean: not yet stated

The sum $P_n$ is the external path length counted in branch nodes, so $P_n/n$ is the mean number of bits read by a successful search, and $a_n$ is the mean number of bits read by a failing search. Both are $0$ for $n\le1$. The recurrences follow from the choice of the root, which tests the first position at which the keys do not all agree. At this position the number $k$ of keys with the bit $0$ is any of $1,\ldots,n-1$, with the probability $\binom nk/(2^n-2)$.

For $n=2$ the two keys differ somewhere and the root splits them, so $P_2=2$ and $a_2=1$. For $n=3$ the split is $1+2$ or $2+1$ with probability $\frac36$ each, so by the recurrences below $P_3=3+\frac26(3P_1+3P_2)=5$ and $a_3=1+\frac16(3a_1+3a_2)=\frac32$.

The first claim about Patricia is the exact relation to the trie, which the recurrences make plain.

**Theorem C6.6.3.26 (the depth of Patricia).** The means satisfy $P_1=0$ and $P_n=n+\frac2{2^n-2}\sum_{k=1}^{n-1}\binom nkP_k$ for $n\ge2$, and $P_n=C_n-n$ for $n\ge2$, where $C_n$ is the mean of the trie of the previous part for $M=2$.

Node: 6.3-thm-patricia-path · Lean: not yet stated

For $n\ge2$ Patricia saves exactly one bit inspection per key, and so $P_n=n(\lg n+\kappa-1)+O(1)+n\delta_C$ with $\kappa-1=0.33275$. The relation fails for $n=1$, where $P_1=0$ and $C_1=0$.

For instance $C_3-3=8-3=5=P_3$ and $C_4-4=\frac{88}7-4=\frac{60}7=P_4$. The relation is about means over random keys and not about a single set: for the six keys of the third file the Patricia tree has the sum $16$ and the trie has $27$ digit inspections, and $27-6=21$ is not $16$.

The first formula is the choice of the root. The second is proved by induction, after the recurrence of the trie is rewritten so that $C_n$ stands alone.

*Proof.* Every key passes the root. After the root, the keys are in two subtrees that are random Patricia trees of $k$ and $n-k$ keys, with the probability $\binom nk/(2^n-2)$ for $1\le k\le n-1$. So $P_n=n+\sum_k\frac{\binom nk}{2^n-2}(P_k+P_{n-k})=n+\frac2{2^n-2}\sum_{k=1}^{n-1}\binom nkP_k$ by the symmetry $k\leftrightarrow n-k$.

For $M=2$ the recurrence for tries is $C_n=n+2^{1-n}\sum_{k=0}^n\binom nkC_k$ for $n\ge2$, and $C_0=C_1=0$. The term $k=n$ is moved to the left, and the equation is multiplied by $2^{n-1}$: $(2^{n-1}-1)C_n=n2^{n-1}+S_n$, with $S_n=\sum_{k=2}^{n-1}\binom nkC_k$. So $C_n=\dfrac{n2^n+2S_n}{2^n-2}$.

Now prove $P_n=C_n-n$ by induction on $n\ge2$. For $n=2$, $P_2=2$ and $C_2-2=2$. Let $n\ge3$ and assume it for $2\le k<n$. Since $P_1=0$, $\sum_{k=1}^{n-1}\binom nkP_k=\sum_{k=2}^{n-1}\binom nk(C_k-k)=S_n-\bigl(n2^{n-1}-2n\bigr)$, because $\sum_{k=0}^nk\binom nk=n2^{n-1}$ and the terms $k=1$ and $k=n$ are $n$ each. So $P_n=n+\dfrac{2S_n-n2^n+4n}{2^n-2}=\dfrac{2S_n+2n}{2^n-2}$. On the other side $C_n-n=\dfrac{n2^n+2S_n-n2^n+2n}{2^n-2}=\dfrac{2S_n+2n}{2^n-2}$. They are equal. $\square$

For the failing search no such relation with the trie is available, and the answer comes from the Bernoulli numbers and the zeta function.

**Theorem C6.6.3.27 (the failing search in Patricia).** The means satisfy $a_0=a_1=0$ and $a_n=1+\frac1{2^n-2}\sum_{k=1}^{n-1}\binom nka_k$ for $n\ge2$; for $n\ge2$ the Bernoulli numbers $B_k$ give $\dfrac{n\,a_{n-1}}2-n+2=\sum_{k=2}^{n-1}\binom nk\dfrac{B_k}{2^{k-1}-1}$; and $a_n=\lg n-0.31875+\delta_P(n)+O(1/n)$, where $0.31875=\frac{\ln\pi-\gamma}{\ln2}-\frac12=0.3187500$ to seven digits and $\delta_P$ has period $1$ in $\lg n$ and amplitude $5.1\cdot10^{-6}$.

Node: 6.3-thm-patricia-unsuccessful · Lean: not yet stated

The first equation is the choice of the root, the second an exact closed form, and the third the asymptotic form. The error term of the third is close to $\frac1{2n\ln2}$: it is $7.19\cdot10^{-4}$ at $n=1000$ against $7.21\cdot10^{-4}$, and $2.45\cdot10^{-4}$ at $n=3000$ against $2.40\cdot10^{-4}$. The gaps, $-2.6\cdot10^{-6}$ and $4.4\cdot10^{-6}$, are almost all oscillation: $\delta_P$ is $-2.4\cdot10^{-6}$ and $4.3\cdot10^{-6}$ at these two points.

The closed form can be tested by hand. For $n=3$, $\frac{3a_2}2-3+2=\frac32-1=\frac12$, and the sum is $\binom32\frac{B_2}{2^1-1}=3\cdot\frac16=\frac12$. For $n=4$, $\frac{4a_3}2-4+2=3-2=1$, and the sum is $\binom42\frac16+\binom43\frac{B_3}3=1+0=1$, since $B_3=0$. For $n=5$, $\frac{5a_4}2-3=\frac{65}{14}-3=\frac{23}{14}$, and the sum is $\binom52\frac16+\binom54\frac{B_4}{7}=\frac53-\frac1{42}=\frac{23}{14}$, since $B_4=-\frac1{30}$; the third case brings in a nonzero Bernoulli number of higher index.

The proof has four steps. The recurrence comes as for the successful search. The generating function then satisfies $A(2z)=(e^z+1)A(z)+(e^z-1)^2$, which the substitution $A(z)=(e^z-1)h(z)$ reduces to $h(2z)-h(z)=\tanh\frac z2$, and the Bernoulli series of $\tanh$ gives the closed form by a coefficient count. For the asymptotic form, $h(z)=\sum_{j\ge1}\tanh(z/2^{j+1})$ has a Mellin transform whose poles at $s=0$ and $s=\chi_k$ give $h(z)$ for large $z$. The last step passes from the Poisson mean at $z=n$ back to $a_n$.

*Proof.* Step 1, the recurrence. The root splits the keys into the part with the bit $0$ at the tested position, of size $k$, and the part with the bit $1$, of size $n-k$, with the probability $\binom nk/(2^n-2)$ for $1\le k\le n-1$. The argument has the bit $0$ or $1$ at that position with equal probabilities, so the part that it enters has the size $k$ with the probability $\binom nk/(2^n-2)$. The search passes the root, which is one branch node, and goes on in a random Patricia tree of $k$ keys, with $a_1=0$. So $a_n=1+\frac1{2^n-2}\sum_{k=1}^{n-1}\binom nka_k$.

Step 2, the closed form. Add $a_n$ to both sides of $(2^n-2)a_n=2^n-2+\sum_{k=1}^{n-1}\binom nka_k$ and use $a_0=0$: $2^na_n-\sum_{k=0}^n\binom nka_k=a_n+2^n-2$ for $n\ge1$, and both sides are $0$ for $n=0$ once $[n=0]$ is added on the right. In terms of $A(z)=\sum a_nz^n/n!$ this reads $A(2z)-e^zA(z)=A(z)+(e^z-1)^2$, that is, $A(2z)=(e^z+1)A(z)+(e^z-1)^2$. Put $A(z)=(e^z-1)h(z)$. Since $e^{2z}-1=(e^z-1)(e^z+1)$, division by $(e^z-1)(e^z+1)$ gives $h(2z)-h(z)=\frac{e^z-1}{e^z+1}=\tanh\frac z2$. From $\frac1{e^z+1}=\frac1{e^z-1}-\frac2{e^{2z}-1}$ and $\frac z{e^z-1}=\sum_kB_k\frac{z^k}{k!}$ one gets $\tanh\frac z2=\sum_{k\ge2}2(2^k-1)B_k\frac{z^{k-1}}{k!}$. Write $h(z)=\sum_mh_m\frac{z^m}{m!}$. The coefficient of $z^m/m!$ in $h(2z)-h(z)$ is $(2^m-1)h_m$, so $h_m=\frac{2(2^{m+1}-1)B_{m+1}}{(m+1)(2^m-1)}$ for $m\ge1$, and $h_0=a_1=0$. The coefficient of $z^{n-1}/(n-1)!$ in $(e^z-1)h(z)$ gives $a_{n-1}=\sum_{m=1}^{n-2}\binom{n-1}mh_m$. Multiply by $n$ and use $n\binom{n-1}m=(m+1)\binom n{m+1}$, then put $k=m+1$: $n\,a_{n-1}=\sum_{k=2}^{n-1}\binom nk\frac{2(2^k-1)B_k}{2^{k-1}-1}$. Now $\frac{2^k-1}{2^{k-1}-1}=2+\frac1{2^{k-1}-1}$, and $\sum_{k=2}^{n-1}\binom nkB_k=-B_0-nB_1=\frac n2-1$ by the recurrence $\sum_{k=0}^{n-1}\binom nkB_k=0$ for $n\ge2$. So $\frac{n\,a_{n-1}}2=\sum_{k=2}^{n-1}\binom nk\frac{B_k}{2^{k-1}-1}+n-2$, which is the closed form. As a check, $a_2=2h_1=1$ and $a_3=3h_1+3h_2=\frac32$ agree with the recurrence, since $h_1=\frac12$ and $h_2=0$.

Step 3, the harmonic sum. From $h(z)-h(z/2)=\tanh(z/4)$ and $h(0)=0$, $h(z)=\sum_{j\ge1}\tanh(z/2^{j+1})=\sum_{j\ge1}F(z/2^j)$ with $F(x)=\tanh(x/2)$. In the strip $-1<\mathrm{Re}\,s<0$ the Mellin transform of $F$ is $F^*(s)=-2(1-2^{1-s})\Gamma(s)\zeta(s)$, because $1-F(x)=\frac2{e^x+1}$ has the transform $2(1-2^{1-s})\Gamma(s)\zeta(s)$ for $\mathrm{Re}\,s>0$. So $h^*(s)=F^*(s)\frac{2^s}{1-2^s}$. Near $s=\varepsilon=0$, $F^*=-\frac1\varepsilon+I$ with $I=\ln2+\gamma-\ln\pi=0.125633$, from $\zeta(0)=-\frac12$ and $\zeta'(0)=-\frac12\ln2\pi$, and $\frac{2^s}{1-2^s}=-\frac1{\varepsilon\ln2}-\frac12+O(\varepsilon)$. Moving the line of the inverse transform to the right picks up minus the residues of $h^*(s)z^{-s}$. The double pole at $0$ gives $\lg z+\frac I{\ln2}-\frac12=\lg z-\frac{\ln\pi-\gamma}{\ln2}+\frac12$, and the simple poles at $\chi_k$ give $\frac2{\ln2}\Gamma(\chi_k)\zeta(\chi_k)z^{-\chi_k}$. The functional equation of $\zeta$ gives $|\zeta(iy)\Gamma(iy)|=\frac{|\zeta(1+iy)|}{2\cosh(\pi y/2)}$, and with $y=2\pi/\ln2$ and $|\zeta(1+iy)|=1.35106$ the pair $k=\pm1$ has the amplitude $\frac{2|\zeta(1+iy)|}{\ln2\cosh(\pi^2/\ln2)}=5.106\cdot10^{-6}$. The pair $k=\pm2$ is below $10^{-11}$. At $z=3000$ the sum $\sum_{j\ge1}\tanh(z/2^{j+1})$ is $11.232001$, against $11.231997$ from the main term, a difference of $4.3\cdot10^{-6}$, inside the amplitude of the oscillation.

Step 4, back to $a_n$. The Poisson mean is $e^{-z}A(z)=(1-e^{-z})h(z)$, which differs from $h(z)$ by an exponentially small amount. The passage from the Poisson mean at $z=n$ to $a_n$ is not carried out here. It is the analytic depoissonization of P. Jacquet and W. Szpankowski (Theoretical Computer Science 201 (1998), 1 to 62), which applies when the Poisson mean grows at most polynomially in a cone around the positive real axis and $|A(z)|\le e^{\alpha'|z|}$ for some $\alpha'<1$ outside the cone; the Mellin integral of Step 3 gives the growth $O(\log|z|)$ inside the cone. Its first correction is $-\frac n2\frac{d^2}{dz^2}h(z)$ at $z=n$, which is $\frac1{2n\ln2}+O(n^{-2})$, and this is the size of the error seen in the numbers above. The statement of the theorem with its $O(1/n)$ therefore rests on that theorem. $\square$

The constants of the table are $\kappa-1=0.33275$ for $P_N/N$ and $0.31875$ for $a_N$.

| $N$ | $P_N$ | $P_N/N$ | $\lg N+\kappa-1$ | $a_N$ | $\lg N-0.31875$ |
|---|---|---|---|---|---|
| 2 | 2 | 1.0000 | 1.3327 | 1.0000 | 0.6813 |
| 3 | 5 | 1.6667 | 1.9177 | 1.5000 | 1.2662 |
| 4 | 60/7 | 2.1429 | 2.3327 | 1.8571 | 1.6813 |
| 5 | 263/21 | 2.5048 | 2.6547 | 2.1429 | 2.0032 |
| 6 | 3638/217 | 2.7942 | 2.9177 | 2.3825 | 2.2662 |
| 7 | 5927/279 | 3.0348 | 3.1401 | 2.5887 | 2.4886 |
| 8 | 25.9268 | 3.2408 | 3.3327 | 2.7694 | 2.6813 |
| 9 | 30.7897 | 3.4211 | 3.5027 | 2.9299 | 2.8512 |
| 10 | 35.8131 | 3.5813 | 3.6547 | 3.0743 | 3.0032 |
| 11 | 40.9812 | 3.7256 | 3.7922 | 3.2054 | 3.1407 |
| 12 | 46.2807 | 3.8567 | 3.9177 | 3.3256 | 3.2662 |
| 16 | 68.5954 | 4.2872 | 4.3327 | 3.7258 | 3.6813 |
| 20 | 92.3662 | 4.6183 | 4.6547 | 4.0389 | 4.0032 |
| 25 | 123.6887 | 4.9475 | 4.9766 | 4.3538 | 4.3251 |
| 30 | 156.4638 | 5.2155 | 5.2396 | 4.6120 | 4.5881 |

### Algorithms and programs

The means that fill the tables come from two short computations, one for each model.

**Algorithm C6.6.3.28 (means for the digital search tree).** Input: $N_{\max}$. Output: $\bar C_N$ for $N\le N_{\max}$ as fractions.

Node: 6.3-alg-dst-means · Lean: not yet stated

The recurrence $\bar C_{N+1}=N+2^{1-N}\sum_k\binom Nk\bar C_k$ is explicit, so each value is a weighted sum of the earlier ones.

```text
C[0] <- 0;  C[1] <- 0
for N <- 1 to Nmax - 1:
    C[N+1] <- N + (2 / 2^N) * sum over k = 0..N of binom(N,k) * C[k]
```

After the pass for $N$, the entries $C[0..N+1]$ are the exact means. The recurrence says that the sum of the depths of the $N$ keys after the root is the sum of the depths in the two subtrees plus one for each key.

For $N=1$, $C[2]=1+\frac22\bigl(C[0]+C[1]\bigr)=1$. For $N=2$, $C[3]=2+\frac24\binom22C[2]=\frac52$. For $N=3$ the sum of $\binom3kC[k]$ is $3\cdot1+1\cdot\frac52=\frac{11}2$, so $C[4]=3+\frac28\cdot\frac{11}2=\frac{35}8$. The pass for $N$ has $N+1$ terms, so the whole table costs $O(N_{\max}^2)$ operations.

**Algorithm C6.6.3.29 (means for Patricia).** Input: $n_{\max}$. Output: $P_n$ and $a_n$ for $n\le n_{\max}$ as fractions.

Node: 6.3-alg-patricia-means · Lean: not yet stated

For Patricia the sums stop at $k=n-1$, because the split is proper, so the recurrences are explicit as they stand and need no step that moves a term to the other side.

```text
P[0] <- P[1] <- 0;  a[0] <- a[1] <- 0
for n <- 2 to nmax:
    P[n] <- n + (2 / (2^n - 2)) * sum over k = 1..n-1 of binom(n,k) * P[k]
    a[n] <- 1 + (1 / (2^n - 2)) * sum over k = 1..n-1 of binom(n,k) * a[k]
```

After the pass for $n$ the arrays hold the exact means for $0,\ldots,n$ keys.

For $n=2$, $P_2=2+\frac22\cdot2\cdot0=2$ and $a_2=1+\frac12\cdot2\cdot0=1$. For $n=3$, $P_3=3+\frac26(3\cdot0+3\cdot2)=5$ and $a_3=1+\frac16(0+3)=\frac32$. For $n=4$ the sum of $\binom4kP_k$ is $6\cdot2+4\cdot5=32$, so $P_4=4+\frac2{14}\cdot32=\frac{60}7$, and the sum of $\binom4ka_k$ is $6\cdot1+4\cdot\frac32=12$, so $a_4=1+\frac{12}{14}=\frac{13}7$. The cost is $O(n_{\max}^2)$ operations.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The Lean file for this section does not cover the mean costs of digital search trees or of Patricia. The recurrences, the exact sums and the asymptotic formulas have no Lean statement, so the numbers of this file rest on the proofs above and on the exact computations behind the tables.

### Notes and history

The digital search tree and its analysis are due to Coffman and Eve, and to Konheim and Newman. The constant $\alpha=\sum\frac1{2^j-1}=1.60669\ldots$ is the sum of the reciprocals of the numbers $2^j-1$, a number studied by Erdos and by Borwein. The saving of one bit inspection per successful search in Patricia, against the trie, is the content of Theorem C6.6.3.26. The variance and the higher moments of the failing search in Patricia were found by W. Szpankowski (JACM 37 (1990), 691 to 711).
