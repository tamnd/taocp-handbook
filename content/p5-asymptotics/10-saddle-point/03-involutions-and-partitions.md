---
title: Involutions and set partitions
follows: "5.1.4"
sources: [Knu98, FlSe09, dBr81, GrKn90]
reads_with: [FlSe09:B.4, dBr81:6, GrKn90:3]
requires: [P2, P3, P5.4, P5.5, P5.6, P5.7, P5.10]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Involutions and set partitions

### Statement

An involution is a permutation $\sigma$ with $\sigma\sigma=1$, so every cycle has length $1$ or $2$. Let $I_n$ be the number of involutions of $n$ letters, the number written $I(n)$ in Definition P5.6.55. Choosing $j$ two-cycles among $n$ letters can be done in $\frac{n!}{(n-2j)!\,2^jj!}$ ways, so
$$\frac{I_n}{n!}=\sum_{j\ge0}\frac1{(n-2j)!}\cdot\frac1{2^jj!}=[z^n]\,e^{z}e^{z^2/2}=[z^n]\,e^{z+z^2/2}.$$
The values are $1,1,2,4,10,26,76,232,764,2620,9496$ for $n=0,\ldots,10$, and they satisfy $I_n=I_{n-1}+(n-1)I_{n-2}$ (Theorem P5.6.58; Exercise 1 derives the recurrence from the generating function). The same numbers count the Young tableaux that can be formed with $n$ cells, by the correspondence of TAOCP Section 5.1.4 between permutations and pairs of tableaux of one shape: an involution corresponds to a pair with equal tableaux, so $I_n=\sum_\lambda f^\lambda$, where $f^\lambda$ is the number of tableaux of shape $\lambda$. For $n=4$ the shapes $(4),(3,1),(2,2),(2,1,1),(1^4)$ have $1,3,2,3,1$ tableaux, and the total is $10=I_4$.

Chapters 5 and 6 found the size of $I_n$ by the Laplace method, from a real integral whose peak moves with $n$ (Theorems P5.5.44 and P5.6.61). The generating function gives a second route that needs no such integral. The function $e^{z+z^2/2}$ is $e^h$ with $h=z+\frac12z^2$, and the test for $e^h$ of Section 10.2 applies to it. The function has $a(r)=r+r^2$ and $b(r)=r+2r^2$, so the saddle radius for $n$ is the positive root of $r^2+r=n$.

**Theorem P5.10.12 (involutions).** Let $r_n=\frac{\sqrt{1+4n}-1}2$. Then, as $n\to\infty$,
$$I_n=\frac{n!\,e^{r_n+r_n^2/2}}{r_n^{\,n}\sqrt{2\pi\,(r_n+2r_n^2)}}\bigl(1+o(1)\bigr)=\frac1{\sqrt2}\Bigl(\frac ne\Bigr)^{n/2}e^{\sqrt n-\frac14}\Bigl(1+\frac7{24\sqrt n}+O\bigl(\tfrac1n\bigr)\Bigr).$$

Node: none · Lean: not yet stated

For $n=10$ the saddle radius is $r=2.70156$ and $b=r+2r^2=17.298$, and the first form gives $9630.07$ against $I_{10}=9496$, a ratio of $0.98608$. For $n=20$ the radius is exactly $4$, $b=36$, the estimate is $2.394514\cdot10^{10}$ and $I_{20}=23758664096$, a ratio of $0.99221$. The ratio is $0.99677$ at $n=50$, $0.99837$ at $n=100$ and $0.999834$ at $n=1000$, so the deficit times $n$ is $0.139$, $0.156$, $0.162$, $0.163$ and $0.166$ at $n=10,20,50,100,1000$, which says that the error is of order $1/n$. The second form is simpler and slower. Without the correction $\frac7{24\sqrt n}$ it falls short of $I_n$: the ratio of $I_n$ to it is $1.0833$ at $n=10$, $1.0281$ at $n=100$ and $1.00912$ at $n=1000$, and $\sqrt n$ times the excess over $1$ is $0.2634$, $0.2812$ and $0.2884$, which tends to $\frac7{24}=0.29167$, as the correction says it must.

The set partitions of an $n$-set are counted by the Bell number $B_n$. A partition into $j$ blocks has the exponential generating function $(e^z-1)^j/j!$, because a block is a nonempty set and the blocks are unordered, so
$$\sum_{n\ge0}\frac{B_n}{n!}z^n=\sum_{j\ge0}\frac{(e^z-1)^j}{j!}=e^{e^z-1}.$$
The values begin $1,1,2,5,15,52,203,877,4140,21147,115975$, and $B_{20}=51724158235372$. Here $h=e^z-1$ has $a(r)=re^r$ and $b(r)=r(r+1)e^r$, so the saddle radius for $n$ is the solution of $re^r=n$, that is, the Lambert function $r=W(n)$.

**Theorem P5.10.13 (Bell numbers).** Let $r_n=W(n)$, the positive root of $re^r=n$. Then, as $n\to\infty$,
$$B_n=\frac{n!\,e^{e^{r_n}-1}}{r_n^{\,n}\sqrt{2\pi\,r_n(r_n+1)e^{r_n}}}\bigl(1+o(1)\bigr)=\frac{\exp\bigl(n(r_n-1+1/r_n)-1\bigr)}{\sqrt{r_n+1}}\bigl(1+o(1)\bigr).$$

Node: none · Lean: not yet stated

The two forms are the same by $e^{r}=n/r$ and Stirling's formula, as the proof shows. At $n=10$ the radius is $r=1.745528$, $e^r=5.72893$ and $b=27.455$; the first form gives $119079.8$, against $B_{10}=115975$, which is a ratio of $0.97393$. The ratio is $0.95555$ at $n=5$, $0.98490$ at $n=20$, $0.99281$ at $n=50$ and $0.99595$ at $n=100$, and $n$ times the deficit is $0.2607$ at $n=10$. The second form, which has used Stirling's formula once more, has the ratios $0.98207$ at $n=10$ and $0.99679$ at $n=100$.

The size of $B_n$ is dominated by the exponent: $\ln B_n=n(r-1+1/r)-1-\frac12\ln(r+1)+o(1)$, and at $n=100$ this is $266.3604$ against the true value $266.3572$. A cruder statement, $\ln B_n=n(\ln n-\ln\ln n-1+o(1))$, is true but converges so slowly that at $n=100$ its right side is $207.80$ (Exercise 7).

### Proof

Both theorems are applications of the lemma on $e^h$ of Section 10.2; the work is to verify its two hypotheses for the two functions, and to simplify the result.

*Proof of the Theorem (involutions).* For $h=z+\frac12z^2$ the three sums are $B(r)=r+2r^2$, $M(r)=r+4r^2$ and $D(r,\theta)=r(1-\cos\theta)+\frac{r^2}2(1-\cos2\theta)=r(1-\cos\theta)+r^2\sin^2\theta$. First, $M\le2B$, so $M=o(B^{5/4})$ since $B\to\infty$. Second, let $B^{-5/12}\le|\theta|\le\pi$. By symmetry take $\theta>0$. If $\theta\ge\frac\pi2$ then $1-\cos\theta\ge1$, so $D\ge r$. If $\theta<\frac\pi2$ then $\sin\theta\ge\frac{2\theta}\pi$, so $D\ge\frac{4r^2\theta^2}{\pi^2}\ge\frac4{\pi^2}r^2B^{-5/6}$. Since $B\le3r^2$ for $r\ge1$, this is at least $c\,r^{1/3}$ with $c=\frac4{\pi^2}3^{-5/6}>0$. In both cases $D\ge c\,r^{1/3}$ for $r\ge1$, and $\frac12\ln B\le\ln(2r)$ for $r\ge1$, so $D-\frac12\ln B\to\infty$. The lemma gives the first form of the theorem, with $e^{h(r)}=e^{r+r^2/2}$.

The second form, with its error term, is Theorem P5.6.61. The first form here is known only up to a factor $1+o(1)$, so it cannot prove the $O(\frac1n)$ by itself, but its expansion in $s=\sqrt n$ must produce the same correction, and it does. From $r^2+r=n$ one finds $r=s-\frac12+\frac1{8s}+O(s^{-3})$, and then $\ln\frac rs=-\frac1{2s}+\frac1{48s^3}+O(s^{-4})$, which gives $\ln r^n=n\ln s-\frac s2+\frac1{48s}+O(s^{-2})$. Since $r^2=n-r$, the exponent of the numerator is $r+\frac{r^2}2=\frac n2+\frac r2=\frac n2+\frac s2-\frac14+\frac1{16s}+O(s^{-2})$. The denominator contains $r+2r^2=2n-r=2n\bigl(1-\frac1{2s}+O(s^{-2})\bigr)$, whose square root in the denominator contributes the factor $1+\frac1{4s}$. Stirling's formula $n!=\sqrt{2\pi n}\,(n/e)^n\bigl(1+O(1/n)\bigr)$ gives the rest. Collecting, with $n^ns^{-n}=n^{n/2}$,
$$I_n=\frac{\sqrt{2\pi n}}{\sqrt{4\pi n}}\,n^{n/2}e^{-n}\,e^{n/2+s/2-1/4}\,e^{s/2}\,e^{(\frac1{16}-\frac1{48})/s}\Bigl(1+\frac1{4s}\Bigr)\bigl(1+O(\tfrac1n)\bigr),$$
which is $\frac1{\sqrt2}(n/e)^{n/2}e^{s-1/4}\bigl(1+\frac1{24s}+\frac1{4s}+O(s^{-2})\bigr)$, and $\frac1{24}+\frac14=\frac7{24}$. So the saddle point of the generating function and the moving peak of the real integral of Chapter 6 agree term by term as far as the correction $\frac7{24\sqrt n}$. $\square$

*Proof of the Theorem (Bell numbers).* For $h=e^z-1$ one has $B(r)=r(r+1)e^r$, $M(r)=\sum k^3r^k/k!=r(r^2+3r+1)e^r$, so $M/B=\frac{r^2+3r+1}{r+1}\le r+2$. Since $B\ge re^r\ge e^r$ for $r\ge1$, one has $r\le\ln B$, and $M\le(\ln B+2)B=o(B^{5/4})$. For the depth, $D(r,\theta)=\sum_k\frac{r^k}{k!}(1-\cos k\theta)=e^r-\operatorname{Re}e^{re^{i\theta}}=e^r\bigl(1-e^{-r(1-\cos\theta)}\cos(r\sin\theta)\bigr)\ge e^r\bigl(1-e^{-x}\bigr)$ with $x=r(1-\cos\theta)$. If $x\ge1$ then $D\ge(1-e^{-1})e^r$. If $x<1$ then $1-e^{-x}\ge x/2$, and $x\ge\frac{2r\theta^2}{\pi^2}$, so $D\ge\frac{r\theta^2}{\pi^2}e^r$. For $\theta\ge B^{-5/12}$ and $B\le(r+1)^2e^r$ this gives $D\ge\frac r{\pi^2}(r+1)^{-5/3}e^{r/6}$, which is at least $c\,e^{r/6}/r^{2/3}$, and that beats $\frac12\ln B\le r$. So the lemma applies, and it gives the first form with $e^{h(r)}=e^{e^r-1}$.

For the second form put $e^r=n/r$, so that $r(r+1)e^r=n(r+1)$ and $e^{e^r-1}=e^{n/r-1}$. Stirling's formula gives $n!=\sqrt{2\pi n}\,(n/e)^n(1+o(1))$, and $(n/e)^nr^{-n}=\bigl(\frac n{er}\bigr)^n=e^{n(r-1)}$. The factor $\sqrt{2\pi n}$ cancels against the same factor in $\sqrt{2\pi n(r+1)}$, leaving $\exp\bigl(n(r-1)+n/r-1\bigr)/\sqrt{r+1}$. $\square$

### Examples

The involution estimate at $n=20$ has the clean radius $4$: $e^{r+r^2/2}=e^{12}$, $b=36$, and the estimate is $20!\,e^{12}/(4^{20}\sqrt{72\pi})=2.394514\cdot10^{10}$. A second function of the same kind is the number of permutations with $\sigma^3=1$, whose exponential generating function is $e^{z+z^3/3}$; the saddle radius solves $r+r^3=n$, which is $r=2$ for $n=10$ and $r=3$ for $n=30$ (Exercise 3).

The fixed-point-free involutions are a case in which the method must be used with care. They have the exponential generating function $e^{z^2/2}$, so $I_n^{*}=0$ for odd $n$ and $I_{2m}^*=\frac{(2m)!}{2^mm!}$, and the exponents of $h=z^2/2$ have the common divisor $2$. The test for $e^h$ fails, since $D(r,\pi)=0$. The Gaussian formula gives $\frac{n!\,e^{n/2}n^{-n/2}}{\sqrt{4\pi n}}$, and the ratio of the true count to it is $1.96699$ at $n=10$, $1.98341$ at $n=20$ and $1.99667$ at $n=100$, so the true count is twice the formula, as in the case $e^{z^2}$ of Section 10.1 (Exercise 9).

### Exercises

Exercises 1, 2 and 4 are for the involutions: the recurrence, the estimate, and the second form with its correction. Exercise 3 applies the test for $e^h$ to a new function and Exercise 9 to a periodic one. Exercises 5 to 7 are for the Bell numbers, and Exercise 8 is about the tableaux. Exercise 10 gives the bound of Section 10.1 for the involutions.

1. [M15] Prove $I_n=I_{n-1}+(n-1)I_{n-2}$ by differentiating the generating function, and compute $I_{10}$.
2. [M18] Find the saddle radius and $b$ for $n=10$ and for $n=20$, and compute the estimate of the Theorem (involutions) and its ratio to $I_n$ at both values.
3. [M28] Let $c_n$ be the number of permutations of $n$ letters with $\sigma^3=1$. Show that $\sum c_nz^n/n!=e^{z+z^3/3}$ and that $c_n=c_{n-1}+(n-1)(n-2)c_{n-3}$. Show that the test for $e^h$ applies to $h=z+\frac{z^3}3$, and compare the estimate for $n=10$ and $n=30$ with $c_{10}=31041$ and $c_{30}=8887393720111842671121$.
4. [M26] Verify the expansion of the Theorem (involutions): show that $r=\sqrt n-\frac12+\frac1{8\sqrt n}+O(n^{-3/2})$, and show that the first form of the theorem, the expression multiplied by $1+o(1)$ there, equals $\frac1{\sqrt2}(n/e)^{n/2}e^{\sqrt n-1/4}\bigl(1+\frac7{24\sqrt n}+O(\frac1n)\bigr)$.
5. [M20] Use the saddle point bound to prove $B_n\le n!\,e^{e^r-1}/r^n$ for every $r>0$, with the best bound at $re^r=n$, and compute the bound and its ratio to $B_{10}$ and to $B_{20}$.
6. [M22] Prove the second form of the Theorem (Bell numbers) from the first, and compute its ratio to $B_n$ at $n=10$ and $n=100$.
7. [M30] Prove $\ln B_n=n(\ln n-\ln\ln n-1+o(1))$ from the second form, and compute the right side of that statement, the sharper $n(r-1+1/r)-1-\frac12\ln(r+1)$, and $\ln B_{100}$.
8. [M22] Use the correspondence between involutions and tableaux to list the shapes with $4$ and $5$ cells with their tableau counts, and show that $I_5=26$.
9. [M24] For the fixed-point-free involutions of $2m$ letters, compute the Gaussian formula of the saddle point at $n=2m$ and show that its ratio to the true count tends to $\frac12$. Explain this with the $\theta=\pi$ peak of the circle.
10. [M18] Use the bound of Section 10.1 to show $I_n\le n!\,e^{r+r^2/2}/r^n$ with $r^2+r=n$, and compute the ratio of this bound to $I_n$ at $n=10$ and $n=20$. Compare it with $\sqrt{2\pi b}$.

### Lean

The project states the correspondence of this section as the proposition `TAOCP.S5_1_4.InvolutionCount`, which says that the number of involutions of $n$ letters is the sum of the tableau counts over the shapes of $n$ cells; it is a statement and not a proof in the project. Mathlib has the Bell numbers as `Nat.bell`, with the recurrence `Nat.bell_succ`, $B_{n+1}=\sum_{i\le n}\binom ni B_{n-i}$. Neither the exponential generating functions of this section nor the saddle point estimates are formalized, so the two theorems are proved here on paper only.

### Notes and history

The asymptotic formula for the number of involutions was found by Chowla, Herstein and Moore in 1951, and the formula for the Bell numbers by Moser and Wyman in 1955. The identity $I_n=\sum_\lambda f^\lambda$ of TAOCP Section 5.1.4 is a consequence of the Robinson-Schensted correspondence, and it explains why the same numbers are counted by two different formulas, one by cycles and one by tableaux.
