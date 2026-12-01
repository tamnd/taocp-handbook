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
reviewed_by: []
---
## Analysis of digital search trees and Patricia

### Overview

The trie of the previous part has $\lg N+1.33$ digit inspections per successful search. This part computes the same quantity for the digital search tree, where it is $\lg N-1.72$ bits, and for Patricia, where it is $\lg N+0.33$ bit inspections, and it computes the cost of a failing search for both. The structure is that of the previous part. The generating function step gives an exact alternating sum. The asymptotic step is a contour integral. The new feature for the digital search tree is that the function $f$ in the sum is a product, $f(n)=\prod_{j=1}^{n-2}(1-2^{-j})$, so the pole at $s=1$ is double and the constant contains the number $\alpha=\sum_{j\ge1}\frac1{2^j-1}$.

### The ideas

**The digital search tree has a memory.** The shape depends on the order of insertion, and the $N+1$-st key falls on an empty link with probability $2^{-d}$ for a link at depth $d$. This gives a recurrence for the generating function of the depths in one line.

**The exact sum has a product in it.** After the coefficients are extracted, the sum has the terms $\binom Nn\prod(1-2^{-j})$, and the product tends to a constant $0.2888\ldots$ as $n$ grows, so the sum looks like the sum for tries with a correction.

**Patricia is the trie with $n$ taken off.** The total depth of Patricia is that of the trie minus one per key. This is an identity of recurrences. It is proved by induction in this part.

**Failing searches in Patricia need a different tool.** The recurrence for the failing search has no digital form that the Poisson step solves. A closed form with Bernoulli numbers exists and is checked here for small $n$. The asymptotic constant is quoted, and the long proof is in an exercise of the section.

### Definitions, results and proofs

**Definition C6.6.3.21 (random digital search tree).** A random digital search tree of $N$ keys is the digital search tree made by inserting $N$ keys in sequence into the empty tree, the keys having independent uniform bits; $g_N(z)$ is the mean of $a(z)=\sum z^{d(x)}$ over its nodes $x$, $\bar C_N=g_N'(1)$ is the mean internal path length, and $U^D_N=g_N(\frac12)$ is the mean number of bits read by a failing search for a further random key.

Node: 6.3-def-random-dst · Lean: not yet stated

*Explanation.* The mean cost of a successful search is $\bar C_N/N$ bit reads and $1+\bar C_N/N$ equality tests, where the key searched for is one of the $N$ keys with equal probability. By the lemma of the second file, $U^D_N$ is also the mean depth of the $(N+1)$-st node. All of $g_0,g_1,\ldots$ are determined by the model, and $g_0=0$, $g_1=1$.

*Example.* For $N=2$ the second key is the left or the right child of the root with equal probabilities, so both trees have the depths $0,1$ and $g_2(z)=1+z$, $\bar C_2=1$, $U^D_2=g_2(\frac12)=\frac32$.

*Example.* For $N=3$ the second key has a side, and the third key goes to the same side with probability $\frac12$ and then lies at depth $2$, or to the other side and lies at depth $1$. So $g_3(z)=1+\frac32z+\frac12z^2$, $\bar C_3=\frac32+1=\frac52$ and $U^D_3=1+\frac34+\frac18=\frac{15}8$.

**Theorem C6.6.3.22 (generating functions of the digital search tree).** For $N\ge0$ the functions of a random digital search tree satisfy $g_{N+1}(z)=g_N(z)+1+(z-1)g_N(z/2)$ and $g_N(z)=\sum_{k\ge0}\binom N{k+1}\prod_{j=0}^{k-1}(2^{-j}z-1)$.

Node: 6.3-thm-dst-gf · Lean: not yet stated

*Explanation.* The first formula is a recurrence of one step in $N$, with only the two values $z$ and $z/2$. The second is its solution, a finite sum for each $N$ with the product $P_k(z)=\prod_{j=0}^{k-1}(2^{-j}z-1)$.

*Proof plan.* The first formula is the lemma of the second file, averaged. The second is proved by induction on $N$ with the identity $P_{k+1}(z)=(z-1)P_k(z/2)$ and Pascal's rule.

*Example.* From $g_3(z)=1+\frac32z+\frac12z^2$ the recurrence gives $g_4(z)=g_3(z)+1+(z-1)\bigl(1+\frac34z+\frac18z^2\bigr)=1+\frac74z+\frac98z^2+\frac18z^3$. The values $g_4(1)=4$ and $g_4'(1)=\frac74+\frac94+\frac38=\frac{35}8$ are right: there are four nodes.

*Example.* The sum for $N=3$ has the terms $k=0$: $\binom31=3$; $k=1$: $\binom32(z-1)=3z-3$; $k=2$: $\binom33(z-1)(\frac z2-1)=\frac{z^2}2-\frac{3z}2+1$. They add to $1+\frac32z+\frac12z^2=g_3(z)$.

*Proof.* Let $a_N(z)$ be the level generating function of a tree of $N$ keys, and let $b_N(z)$ be that of its empty links. The $(N+1)$-st key is independent of the tree. By the lemma of the second file it falls on the empty link $e$ with the probability $2^{-d(e)}$, and it adds the term $z^{d(e)}$. So the mean of $a_{N+1}(z)-a_N(z)$, for a given tree, is $\sum_e2^{-d(e)}z^{d(e)}=b_N(z/2)=1+(z-1)a_N(z/2)$. Taking the mean over trees gives $g_{N+1}(z)-g_N(z)=1+(z-1)g_N(z/2)$.

For the formula, note $P_{k+1}(z)=(z-1)P_k(z/2)$, because the factor $j=0$ of $P_{k+1}(z)$ is $z-1$ and the factors $j\ge1$ are the factors $j-1$ of $P_k(z/2)$. The formula holds for $N=0$, where all the binomials vanish. Assume it for $N$. Then $g_N(z)+1+(z-1)g_N(z/2)=\sum_{k\ge0}\binom N{k+1}P_k(z)+1+\sum_{k\ge0}\binom N{k+1}P_{k+1}(z)$. In the last sum put $k+1\to k$, and write $1=\binom N0P_0$. The total is $\sum_{k\ge0}\bigl[\binom N{k+1}+\binom Nk\bigr]P_k(z)=\sum_{k\ge0}\binom{N+1}{k+1}P_k(z)=g_{N+1}(z)$. $\square$

**Theorem C6.6.3.23 (exact values for the digital search tree).** For $N\ge0$, $\bar C_N=\sum_{n\ge2}(-1)^n\binom Nn\prod_{j=1}^{n-2}(1-2^{-j})$ and $U^D_N=\bar C_{N+1}-\bar C_N=\sum_{n\ge1}(-1)^{n-1}\binom Nn\prod_{j=1}^{n-1}(1-2^{-j})$.

Node: 6.3-thm-dst-exact · Lean: not yet stated

*Explanation.* The empty product is $1$. The first sum has the shape of the sums for tries, with the factor $f(n)=\prod_{j=1}^{n-2}(1-2^{-j})$ in the place of a rational function of $n$ and $2^n$.

*Proof plan.* Differentiate the formula of the previous theorem at $z=1$, and evaluate it at $z=\frac12$.

*Example.* $\bar C_3=\binom32\cdot1-\binom33(1-\frac12)=3-\frac12=\frac52$ and $\bar C_4=6-4\cdot\frac12+\frac12\cdot\frac34=\frac{35}8$, as in the examples of the previous theorem.

*Example.* $U^D_3=\binom31-\binom32\cdot\frac12+\binom33\cdot\frac12\cdot\frac34=3-\frac32+\frac38=\frac{15}8$, and $\bar C_4-\bar C_3=\frac{35}8-\frac{20}8=\frac{15}8$.

*Proof.* The factor $j=0$ of $P_k(z)$ is $z-1$. For $k\ge1$ the derivative at $z=1$ is the product of the other factors at $z=1$, which is $P_k'(1)=\prod_{j=1}^{k-1}(2^{-j}-1)$, and $P_0'=0$. So $\bar C_N=g_N'(1)=\sum_{k\ge1}\binom N{k+1}\prod_{j=1}^{k-1}(2^{-j}-1)$. Put $n=k+1$ and use $2^{-j}-1=-(1-2^{-j})$. The sign is $(-1)^{n-2}=(-1)^n$, and the product has $n-2$ factors. For the second statement, the recurrence of the previous theorem differentiated at $z=1$ gives $g_{N+1}'(1)-g_N'(1)=g_N(\frac12)$, since the derivative of $(z-1)g_N(z/2)$ at $1$ is $g_N(\frac12)$. So $U^D_N=\bar C_{N+1}-\bar C_N$. Evaluate the formula at $z=\frac12$: $P_k(\frac12)=\prod_{j=0}^{k-1}(2^{-j-1}-1)=\prod_{j=1}^{k}(2^{-j}-1)$, and $n=k+1$ gives the stated sum. $\square$

**Theorem C6.6.3.24 (asymptotic values for the digital search tree).** With $\alpha=\sum_{j\ge1}\frac1{2^j-1}=1.606695\ldots$ and $s=\frac{\gamma-1}{\ln2}+\frac12-\alpha=-1.71664\ldots$, the means are $\bar C_N=N\lg N+sN+\lg N+O(1)+N\delta_D(N)$ and $U^D_N=\lg N+s+\frac1{\ln2}+O(1/N)+\delta_D'(N)$, where $\delta_D$ and $\delta_D'$ are series of oscillating terms of period $1$ in $\lg N$ and amplitude below $2\cdot10^{-7}$ for $\delta_D$.

Node: 6.3-thm-dst-asymptotic · Lean: not yet stated

*Explanation.* A successful search in a digital search tree reads $\lg N-1.72$ bits on the average and makes one more equality test. A failing search reads $\lg N-0.27$ bits. The trie reads $3.05$ digits more on the average for a successful search.

*Proof plan.* The same steps as for tries. The function is now $f(s)=\prod_{i\ge0}\bigl(1-2^{1-s-i}\bigr)^{-1}\prod_{j\ge1}(1-2^{-j})$, which is $\prod_{j=1}^{s-2}(1-2^{-j})$ at the integers. Find its poles, compute the residue of $fB$ at the double pole $s=1$, and bound the rest.

*Example.* At $N=1000$, $\bar C_N/N=8.2601$ and $\lg N+s=8.2491$. The difference $0.0110$ is $(\lg N+1)/N=0.0110$, as the formula says.

*Example.* At $N=3000$, $U^D_N=11.8833$ and $\lg N+s+\frac1{\ln2}=11.8835$.

*Proof.* Steps 1 and 2 of the proof of the asymptotic theorem for tries apply to any $f$ that is analytic except at poles and grows at most polynomially on a sequence of circles of radius tending to infinity that avoid the poles. Here $\prod_{j=1}^{n-2}(1-2^{-j})=Q/\prod_{i\ge0}(1-2^{1-n-i})$ with $Q=\prod_{j\ge1}(1-2^{-j})$, because $\prod_{i\ge0}(1-2^{1-n-i})=\prod_{j\ge n-1}(1-2^{-j})$. So take $f(s)=Q/\prod_{i\ge0}(1-2^{1-s-i})$. It is bounded for $\mathrm{Re}\,s\ge1$ and decays to the left. Its poles are at $s=1-i+\chi_k$ for $i\ge0$ and $\chi_k=2\pi ik/\ln2$.

The pole at $s=1$. Put $s=1+\varepsilon$. The factor $i=0$ is $1-2^{-\varepsilon}=\varepsilon\ln2\bigl(1-\frac{\varepsilon\ln2}2+\cdots\bigr)$. The factors $i\ge1$ are $1-2^{-i}2^{-\varepsilon}$, whose product is $Q\bigl(1+\varepsilon\alpha\ln2+\cdots\bigr)$, since the derivative of the logarithm at $\varepsilon=0$ is $\ln2\sum_{i\ge1}\frac{2^{-i}}{1-2^{-i}}=\alpha\ln2$. So $f=\frac1{\varepsilon\ln2}+\bigl(\frac12-\alpha\bigr)+O(\varepsilon)$. With the kernel $B=\frac N\varepsilon\bigl(1+(\ln N+\gamma-1)\varepsilon+\cdots\bigr)$ of the proof for tries, the residue is $N\bigl[\frac{\ln N+\gamma-1}{\ln2}+\frac12-\alpha\bigr]=N\lg N+sN$.

The pole at $s=0$. The factor $i=1$ of the denominator is $1-2^{-\varepsilon}$ and the others are regular, with the product of the factors $i\ne1$ equal to $-Q$ at $\varepsilon=0$. So $f=-\frac1{\varepsilon\ln2}+O(1)$, and $B=-\frac1\varepsilon\bigl(1+(\gamma+\ln N)\varepsilon+\cdots\bigr)$. The residue is $\frac{\ln N}{\ln2}+O(1)=\lg N+O(1)$.

The poles with $k\ne0$ at $s=1+\chi_k$. Since $2^{-\chi_k}=e^{-2\pi ik}=1$, the other factors of $f$ at this point are the same as at $s=1$, and the residue of $f$ is $\frac1{\ln2}$ for all $k$. The terms are $\frac N{\ln2}\Gamma(-1-\chi_k)N^{\chi_k}$, with the amplitude $\frac{2|\Gamma(iy)|}{\ln2\sqrt{1+y^2}}=1.7\cdot10^{-7}$ for $y=2\pi/\ln2$ and $k=\pm1$. The poles at $s=\chi_k$ give terms of bounded size, and the poles with $\mathrm{Re}\,s\le-1$ give $O(1/N)$. The formula for $U^D_N=\bar C_{N+1}-\bar C_N$ follows from that for $\bar C_N$, because $(N+1)\lg(N+1)-N\lg N=\lg N+\frac1{\ln2}+O(1/N)$. $\square$

**The numbers.** The constant $s=-1.71664$, and for the failing search $s+\frac1{\ln2}=-0.27395$. The values are computed from the recurrence of the previous theorem with exact fractions, and the exact denominators up to $1000$ are shown.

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

For large $N$ the three structures are computed in floating point by their recurrences.

| $N$ | $\bar C_N/N$ | $\lg N+s$ | $U^D_N$ | $\lg N+s+1/\ln2$ | $P_N/N$ | $\lg N+\kappa-1$ | $a_N$ | $\lg N-0.31875$ |
|---|---|---|---|---|---|---|---|---|
| 100 | 5.0038 | 4.9272 | 6.9694 | 6.9766 | 6.3913 | 6.3699 | 6.3323 | 6.3251 |
| 1000 | 8.2601 | 8.2491 | 10.2978 | 10.2985 | 9.6940 | 9.6918 | 9.6478 | 9.6470 |
| 3000 | 9.8383 | 9.8341 | 11.8833 | 11.8835 | 11.2775 | 11.2768 | 11.2322 | 11.2320 |

**Definition C6.6.3.25 (random Patricia tree).** A random Patricia tree of $n$ keys is the Patricia tree of $n$ keys with independent uniform bits; $P_n$ is the mean sum over its keys of the number of branch nodes on the path of the key, and $a_n$ is the mean number of branch nodes on the path of a failing search for a further random key.

Node: 6.3-def-random-patricia · Lean: not yet stated

*Explanation.* The sum $P_n$ is the external path length counted in branch nodes, and $P_n/n$ is the mean number of bits read by a successful search. The number $a_n$ is the mean number of bits read by a failing search. Both are $0$ for $n\le1$. The recurrences follow from the choice of the root. The root tests the first position at which the keys do not all agree. At this position the number $k$ of the keys with the bit $0$ is $1,\ldots,n-1$ with the probability $\binom nk/(2^n-2)$.

*Example.* For $n=2$ the two keys differ somewhere, and the root splits them, so $P_2=2$ and $a_2=1$.

*Example.* For $n=3$ the split is $1+2$ or $2+1$ with the probabilities $\frac36$ each, so by the recurrences below $P_3=3+\frac26(3P_1+3P_2)=5$ and $a_3=1+\frac16(3a_1+3a_2)=\frac32$.

**Theorem C6.6.3.26 (the depth of Patricia).** The means satisfy $P_1=0$ and $P_n=n+\frac2{2^n-2}\sum_{k=1}^{n-1}\binom nkP_k$ for $n\ge2$, and $P_n=C_n-n$ for $n\ge2$, where $C_n$ is the mean of the trie of the previous part for $M=2$.

Node: 6.3-thm-patricia-path · Lean: not yet stated

*Explanation.* The relation is false for $n=1$, where $P_1=0$ and $C_1=0$. For $n\ge2$ it says that Patricia saves exactly one bit inspection per key, and it gives $P_n=n(\lg n+\kappa-1)+O(1)+n\delta_C$ with $\kappa-1=0.33275$.

*Proof plan.* The first formula is the choice of the root. The second is by induction on $n$, with the recurrence of the trie rewritten for $C_n$.

*Example.* $C_3-3=8-3=5=P_3$, and $C_4-4=\frac{88}7-4=\frac{60}7=P_4$.

*Example.* For the six keys of the third file, the Patricia tree has the sum $16$ and the trie has $27$ digit inspections, and $27-6=21$ is not $16$. The relation is for the means over random keys, not for one set.

*Proof.* Every key passes the root. After the root, the keys are in two subtrees that are random Patricia trees of $k$ and $n-k$ keys, with the probability $\binom nk/(2^n-2)$ for $1\le k\le n-1$. So $P_n=n+\sum_k\frac{\binom nk}{2^n-2}(P_k+P_{n-k})=n+\frac2{2^n-2}\sum_{k=1}^{n-1}\binom nkP_k$ by the symmetry $k\leftrightarrow n-k$.

For $M=2$ the recurrence for tries is $C_n=n+2^{1-n}\sum_{k=0}^n\binom nkC_k$ for $n\ge2$, and $C_0=C_1=0$. The term $k=n$ is moved to the left, and the equation is multiplied by $2^{n-1}$: $(2^{n-1}-1)C_n=n2^{n-1}+S_n$, with $S_n=\sum_{k=2}^{n-1}\binom nkC_k$. So $C_n=\dfrac{n2^n+2S_n}{2^n-2}$.

Now prove $P_n=C_n-n$ by induction on $n\ge2$. For $n=2$, $P_2=2$ and $C_2-2=2$. Let $n\ge3$ and assume it for $2\le k<n$. Since $P_1=0$, $\sum_{k=1}^{n-1}\binom nkP_k=\sum_{k=2}^{n-1}\binom nk(C_k-k)=S_n-\bigl(n2^{n-1}-2n\bigr)$, because $\sum_{k=0}^nk\binom nk=n2^{n-1}$ and the terms $k=1$ and $k=n$ are $n$ each. So $P_n=n+\dfrac{2S_n-n2^n+4n}{2^n-2}=\dfrac{2S_n+2n}{2^n-2}$. On the other side $C_n-n=\dfrac{n2^n+2S_n-n2^n+2n}{2^n-2}=\dfrac{2S_n+2n}{2^n-2}$. They are equal. $\square$

**Theorem C6.6.3.27 (the failing search in Patricia).** The means satisfy $a_0=a_1=0$ and $a_n=1+\frac1{2^n-2}\sum_{k=1}^{n-1}\binom nka_k$ for $n\ge2$, and for $n\ge2$ the Bernoulli numbers $B_k$ give $\dfrac{n\,a_{n-1}}2-n+2=\sum_{k=2}^{n-1}\binom nk\dfrac{B_k}{2^{k-1}-1}$, and $a_n=\lg n-0.31875$ up to a small oscillating term and terms that tend to $0$, where $0.31875=\frac{\ln\pi-\gamma}{\ln2}-\frac12$.

Node: 6.3-thm-patricia-unsuccessful · Lean: not yet stated

*Explanation.* The first equation is derived below. The second is a closed form, and it is proved in Exercise 6.3-33 of the section, which has a hint with the generating function $\sum a_nz^n/n!$. The third is the asymptotic form, whose proof is Exercise 6.3-34 and uses a Mellin transform of the Riemann zeta function times the gamma function. It is long. Here the formula is checked against the table, where the difference is below $10^{-3}$ for $n\ge1000$.

*Proof plan.* Derive the first equation as for the successful search. Check the closed form by direct computation for small $n$. Quote the proof of the constant.

*Example.* For $n=3$: $\frac{3a_2}2-3+2=\frac32-1=\frac12$, and the sum is $\binom32\frac{B_2}{2^1-1}=3\cdot\frac16=\frac12$. For $n=4$: $\frac{4a_3}2-4+2=3-2=1$, and the sum is $\binom42\frac16+\binom43\frac{B_3}3=1+0=1$ since $B_3=0$.

*Example.* For $n=5$: $\frac{5a_4}2-3=\frac{65}{14}-3=\frac{23}{14}$, and the sum is $\binom52\frac16+\binom54\frac{B_4}{7}=\frac53-\frac1{42}=\frac{23}{14}$, since $B_4=-\frac1{30}$.

*Proof.* The root splits the keys into the part with the bit $0$ at the tested position, of size $k$, and the part with the bit $1$, of size $n-k$, with the probability $\binom nk/(2^n-2)$ for $1\le k\le n-1$. The argument has the bit $0$ or $1$ at that position with equal probabilities, so the part that it enters has the size $k$ with the probability $\binom nk/(2^n-2)$. The search passes the root, which is one branch node, and goes on in a random Patricia tree of $k$ keys, with $a_1=0$. So $a_n=1+\frac1{2^n-2}\sum_{k=1}^{n-1}\binom nka_k$. The other two statements are proved in the exercises quoted. $\square$

**The numbers.** The columns are $\kappa-1=0.33275$ for $P_N/N$, and $0.31875$ for $a_N$.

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

**Algorithm C6.6.3.28 (means for the digital search tree).** Input: $N_{\max}$. Output: $\bar C_N$ for $N\le N_{\max}$ as fractions.

Node: 6.3-alg-dst-means · Lean: not yet stated

*The idea.* The recurrence $\bar C_{N+1}=N+2^{1-N}\sum_k\binom Nk\bar C_k$ is explicit, so each value is a weighted sum of the earlier ones.

*The steps.*

```text
C[0] <- 0;  C[1] <- 0
for N <- 1 to Nmax - 1:
    C[N+1] <- N + (2 / 2^N) * sum over k = 0..N of binom(N,k) * C[k]
```

*Invariant.* After the pass for $N$, $C[0..N+1]$ are the exact means. The recurrence is the sum of the depths of the $N$ keys after the root, which are the depths in the two subtrees plus one each.

*A worked run.* For $N=1$: $C[2]=1+\frac22\bigl(C[0]+C[1]\bigr)=1$. For $N=2$: $C[3]=2+\frac24\binom22C[2]=\frac52$. For $N=3$ the sum of $\binom3kC[k]$ is $3\cdot1+1\cdot\frac52=\frac{11}2$, so $C[4]=3+\frac28\cdot\frac{11}2=\frac{35}8$.

*Cost.* The pass for $N$ has $N+1$ terms, so $O(N_{\max}^2)$ operations.

**Algorithm C6.6.3.29 (means for Patricia).** Input: $n_{\max}$. Output: $P_n$ and $a_n$ for $n\le n_{\max}$ as fractions.

Node: 6.3-alg-patricia-means · Lean: not yet stated

*The idea.* The recurrences have $P_n$ and $a_n$ on the right through the term $k=n$ only in the trie, so they are explicit: the sums stop at $k=n-1$.

*The steps.*

```text
P[0] <- P[1] <- 0;  a[0] <- a[1] <- 0
for n <- 2 to nmax:
    P[n] <- n + (2 / (2^n - 2)) * sum over k = 1..n-1 of binom(n,k) * P[k]
    a[n] <- 1 + (1 / (2^n - 2)) * sum over k = 1..n-1 of binom(n,k) * a[k]
```

*Invariant.* After the pass for $n$ the arrays hold the exact means for $0,\ldots,n$ keys.

*A worked run.* $n=2$: $P_2=2+\frac22\cdot2\cdot0=2$ and $a_2=1+\frac12\cdot2\cdot0=1$. $n=3$: $P_3=3+\frac26(3\cdot0+3\cdot2)=5$ and $a_3=1+\frac16(0+3)=\frac32$. $n=4$: the sum of $\binom4kP_k$ is $6\cdot2+4\cdot5=32$, so $P_4=4+\frac2{14}\cdot32=\frac{60}7$, and the sum of $\binom4ka_k$ is $6\cdot1+4\cdot\frac32=12$, so $a_4=1+\frac{12}{14}=\frac{13}7$.

*Cost.* $O(n_{\max}^2)$ operations.

### The exercises

The table of the $45$ exercises of Section 6.3 is in the sixth file.

### Lean

The recurrences and the theorems of this part are not stated in Lean yet.

### Notes and history

The digital search tree and its analysis are due to Coffman and Eve, and to Konheim and Newman. The constant $\alpha=\sum\frac1{2^j-1}=1.60669\ldots$ is the sum of the reciprocals of the numbers $2^j-1$, a number studied by Erdos and by Borwein. The saving of one bit inspection per successful search in Patricia, against the trie, is the content of the theorem on the depth of Patricia.
