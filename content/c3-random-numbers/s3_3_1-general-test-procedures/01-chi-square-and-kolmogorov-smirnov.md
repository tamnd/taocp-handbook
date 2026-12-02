---
title: The chi-square and the Kolmogorov-Smirnov tests
follows: "3.3.1"
nodes: [3.3.1-def-chisq, 3.3.1-(8), 3.3.1-thm-mean, 3.3.1-thm-chisq, 3.3.1-def-percentile, 3.3.1-table-chisq, 3.3.1-def-ks, 3.3.1-lem-uniform, 3.3.1-thm-ks, 3.3.1-table-ks, 3.3.1-thm-ks-law, 3.3.1-def-procedure, 3.3.1-alg-chisq, 3.3.1-alg-ks]
sources: [Knu97]
reads_with: []
requires: [P2, P4, C3.1, C3.2.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The chi-square and the Kolmogorov-Smirnov tests

### Overview

A generator is judged by what it does to statistics. A test takes a sample $X_1,\ldots,X_n$ of the generator, computes one number from it, and compares that number with the values the number takes when the sample is truly random. Two statistics underlie almost every test of Section 3.3.2. The chi-square statistic $V$ compares the counts of the sample in $k$ classes with their expected counts, and the Kolmogorov-Smirnov statistics $K_n^+$ and $K_n^-$ compare the empirical distribution function of the sample with a given continuous distribution function. The chapter finds the exact mean of $V$, its limit law and the limit law of $K_n^{\pm}$, derives the formulas that compute $K_n^{\pm}$ from sorted data, and ends with a procedure that applies a test to a generator and reads the answer.

### The ideas

A test statistic is a random variable, and for a truly random sample its law is known. A sample from a good generator must therefore give a value that is typical for that law. A value in the extreme tail is evidence against the generator, while a value near the middle is no evidence against it and no evidence for it.

For the chi-square statistic the law comes from geometry. Write $\xi_s=(Y_s-np_s)/\sqrt n$ for the scaled error of the count in class $s$. Then $V=\sum_s\xi_s^2/p_s$. The $k$ errors are tied by $\sum_s\xi_s=0$, so $V$ is the squared length of a vector in a space of dimension $k-1$, and the limit law is the sum of $k-1$ independent squared normal variables.

The Kolmogorov-Smirnov statistics are the largest signed gaps between two staircase-shaped graphs. The graph of the sample is a step function that rises by $1/n$ at each observation, so the largest gap occurs at a jump, and a sort of the data finds it.

One more fact makes all tests alike. If $F$ is continuous, then $F(X)$ is uniform on $[0,1]$, so a test of any continuous distribution is a test of the uniform one. Applied to the value of a statistic, the same fact gives a number that is uniform under the null hypothesis, and this allows a second level of testing.

### Definitions, results and proofs

The first question is how to measure the distance between observed and expected counts so that classes of different probability are weighed fairly.

**Definition C3.3.3.1.1 (the chi-square statistic, TAOCP eq. 3.3.1-(6)).** Let each of $n$ independent observations fall into one of $k$ classes, class $s$ with probability $p_s>0$, where $p_1+\cdots+p_k=1$. Let $Y_s$ be the number of observations in class $s$, so that $Y_1+\cdots+Y_k=n$. The chi-square statistic is
$$V=\sum_{s=1}^k\frac{(Y_s-np_s)^2}{np_s}.$$

Node: 3.3.1-def-chisq · Lean: not yet stated

The number $np_s$ is the expected count of class $s$, and the term $(Y_s-np_s)^2/np_s$ is the squared error of that count divided by the expected count. The division is the right scale, because the variance of $Y_s$ is $np_s(1-p_s)$, which is of the size $np_s$. So $V=0$ when every count equals its expectation, and $V$ grows with the error. A four-sided die is thrown $n=48$ times, the classes are the four faces and $p_s=\tfrac14$, so $np_s=12$. The counts $15,9,14,10$ give
$$V=\frac{3^2+(-3)^2+2^2+(-2)^2}{12}=\frac{26}{12}=\frac{13}{6}\approx2.167.$$

By hand the definition needs a subtraction in every class. A rearrangement saves them.

**Theorem C3.3.3.1.2 (the calculating form, TAOCP eq. 3.3.1-(8)).** With the notation of the definition, $V=\dfrac1n\displaystyle\sum_{s=1}^k\dfrac{Y_s^2}{p_s}-n$.

Node: 3.3.1-(8) · Lean: not yet stated

The right side needs one square and one division per class and one subtraction at the end. A program that keeps $Y_s^2/p_s$ avoids $k$ subtractions, and for $p_s=1/k$ it avoids the division as well: $V=\frac kn\sum Y_s^2-n$. For the die above, $\sum Y_s^2=225+81+196+100=602$, so $V=\frac{4}{48}\cdot602-48=\frac{602}{12}-48=\frac{26}{12}$, the same value. With unequal probabilities the form works equally well. For three classes with $p=(\frac12,\frac3{10},\frac15)$, $n=50$ and counts $22,19,9$,
$$\frac1{50}\left(\frac{484}{1/2}+\frac{361}{3/10}+\frac{81}{1/5}\right)-50=\frac{1}{50}\left(968+\frac{3610}{3}+405\right)-50=\frac{229}{150}\approx1.527,$$
and the definition gives $\frac{9}{25}+\frac{16}{15}+\frac{1}{10}=\frac{54+160+15}{150}=\frac{229}{150}$ as well.

*Proof.* Expand each square: $(Y_s-np_s)^2/(np_s)=Y_s^2/(np_s)-2Y_s+np_s$. Sum over $s$ and use $\sum Y_s=n$ and $\sum p_s=1$ to get $V=\frac1n\sum Y_s^2/p_s-2n+n$. $\blacksquare$

What value of $V$ should a truly random sample give? The mean can be found exactly, with no approximation at all.

**Theorem C3.3.3.1.3 (the exact mean of $V$, TAOCP Section 3.3.1).** Under the hypotheses of the definition, $\mathrm E\,V=k-1$.

Node: 3.3.1-thm-mean · Lean: not yet stated

The result holds for every $n$ and every $p$. It is the reason that the number of degrees of freedom of the chi-square test is $k-1$ and not $k$: a statistic made of $k$ free squared terms would have mean $k$, and the single relation $\sum Y_s=n$ removes one. It also gives a first check of every program that computes $V$, since the mean of many values of $V$ must be near $k-1$. For $k=3$, $p=(\frac12,\frac3{10},\frac15)$ and $n=12$, summing $V$ over all $91$ count vectors $(Y_1,Y_2,Y_3)$ with the multinomial weights gives exactly $2=k-1$.

*Proof.* The idea is linearity of expectation, class by class. The count $Y_s$ is binomial with parameters $n$ and $p_s$, so $\mathrm E Y_s=np_s$ and $\mathrm E(Y_s-np_s)^2=\mathrm{Var}\,Y_s=np_s(1-p_s)$. Hence $\mathrm E\,V=\sum_s np_s(1-p_s)/(np_s)=\sum_s(1-p_s)=k-1$. $\blacksquare$

The mean is only one number. For a table of percentage points the whole law is needed, and for large $n$ it does not depend on the $p_s$.

**Theorem C3.3.3.1.4 (the limit law of $V$, TAOCP Section 3.3.1).** Fix $k$ and the probabilities $p_1,\ldots,p_k>0$. As $n\to\infty$, the distribution function of $V$ tends at every $x$ to that of the chi-square law with $\nu=k-1$ degrees of freedom, the law of $\zeta_1^2+\cdots+\zeta_{\nu}^2$ with $\zeta_1,\ldots,\zeta_\nu$ independent standard normal. This law has the density $x^{\nu/2-1}e^{-x/2}/(2^{\nu/2}\Gamma(\nu/2))$ for $x>0$.

Node: 3.3.1-thm-chisq · Lean: not yet stated

This is why one table of percentage points serves for every experiment with $k$ classes, whatever the $p_s$. The statement is a limit. For a finite $n$ the law of $V$ is discrete, and the approximation is good when each $np_s$ is not small; the usual rule asks for $np_s\ge5$ in every class, and the tables below measure the error of the rule in a case with two classes. For $k=2$ the statement reads $V\to\chi^2_1$. The proof gives $V=(Y_1-np_1)^2/(np_1p_2)$ in this case, the square of a standardized binomial variable, and the de Moivre-Laplace theorem says that this variable is nearly standard normal. For $n=400$ and $p_1=\frac1{20}$, where the expectations are $20$ and $380$, the exact probability that $V\ge3.841$ is $0.0498$, and the chi-square law gives $0.0500$. The table after the definition of the percentage point shows the same for other $n$.

The proof goes through a quadratic form. Write $V$ as a quadratic form in the vector $\xi$ of the first $k-1$ scaled errors, with the inverse of their covariance matrix. The multivariate central limit theorem makes $\xi$ nearly normal with that covariance, and then the form is the squared length of a standard normal vector in $\mathbb R^{k-1}$.

*Proof.* Let $\xi_s=(Y_s-np_s)/\sqrt n$ for $1\le s\le k$. Since $\sum Y_s=n$ and $\sum p_s=1$, it follows that $\xi_k=-(\xi_1+\cdots+\xi_{k-1})$. Also $V=\sum_{s=1}^k\xi_s^2/p_s$. Put $\xi=(\xi_1,\ldots,\xi_{k-1})^T$, $D=\mathrm{diag}(p_1,\ldots,p_{k-1})$, $q=(p_1,\ldots,p_{k-1})^T$ and $\mathbf 1=(1,\ldots,1)^T$ of length $k-1$. Define the matrix $S=D-qq^T$ and $R=D^{-1}+p_k^{-1}\mathbf1\mathbf1^T$. Four steps follow.

Step 1 shows $V=\xi^TR\xi$. The right side is $\sum_{s<k}\xi_s^2/p_s+(\sum_{s<k}\xi_s)^2/p_k$, and $\sum_{s<k}\xi_s=-\xi_k$, so it is $\sum_{s\le k}\xi_s^2/p_s=V$.

Step 2 shows $SR=I$. Compute $SR=I+p_k^{-1}q\mathbf1^T-q\mathbf1^T-p_k^{-1}q(q^T\mathbf1)\mathbf1^T$, using $DD^{-1}=I$, $D\mathbf1=q$ and $q^TD^{-1}=\mathbf1^T$. Since $q^T\mathbf1=1-p_k$, the three terms with $q\mathbf1^T$ have the coefficient $\frac1{p_k}-1-\frac{1-p_k}{p_k}=0$. So $SR=I$ and $R=S^{-1}$; in particular $S$ is nonsingular.

Step 3 finds the covariance of $\xi$. The vector $(Y_1,\ldots,Y_{k-1})$ is the sum of $n$ independent vectors, each equal to a unit vector $e_s$ with probability $p_s$ (and to $0$ with probability $p_k$). One such vector has mean $q$ and covariance $\mathrm{E}(e_se_s^T)-qq^T=D-qq^T=S$. By the multivariate central limit theorem, $\xi$, which is the scaled sum of the centred vectors, converges in distribution to a normal vector $\zeta$ with mean $0$ and covariance $S$.

Step 4 takes the limit. The function $x\mapsto x^TS^{-1}x$ is continuous, so $V=\xi^TS^{-1}\xi$ converges in distribution to $\zeta^TS^{-1}\zeta$. The matrix $S$ is symmetric positive definite, being a nonsingular covariance matrix, so $w=S^{-1/2}\zeta$ is normal with mean $0$ and covariance $S^{-1/2}SS^{-1/2}=I$. Its $k-1$ entries are therefore independent standard normal, and $\zeta^TS^{-1}\zeta=w^Tw$ has the chi-square law with $k-1$ degrees of freedom. The limit law is continuous, so the distribution functions converge at every $x$. The density is the standard one for a sum of $\nu$ squares of independent standard normal variables. $\blacksquare$

To see the matrices at work, take $p=(\frac12,\frac3{10},\frac15)$. Then $S=\begin{pmatrix}\frac14&-\frac3{20}\\-\frac3{20}&\frac{21}{100}\end{pmatrix}$ and $R=\begin{pmatrix}2+5&5\\5&\frac{10}3+5\end{pmatrix}$, and the product $SR$ is the identity, as Step 2 says; the reader can multiply them out. The same identity holds for a four-class case such as $p=(0.5,0.3,0.15,0.05)$.

A value of $V$ means little until it is placed in its law, and the next definition says how that is done.

**Definition C3.3.3.1.5 (the percentage point of a statistic, TAOCP Section 3.3.1).** Let $G$ be the distribution function of a statistic $T$ under the null hypothesis. For $0<p<1$ the $p$-percentage point of $T$ is a number $t_p$ with $G(t_p)=p$ when $G$ is continuous and, in general, the least $t$ with $G(t)\ge p$. A value $T=t$ has the percentile $G(t)$.

Node: 3.3.1-def-percentile · Lean: not yet stated

A value at the $0.97$ point or above is exceeded with probability at most $0.03$ by a truly random sample. The usual reading has four grades. A percentile below $0.01$ or above $0.99$ rejects the sample. One in $[0.01,0.05)$ or in $(0.95,0.99]$ is suspect. One in $[0.05,0.10)$ or in $(0.90,0.95]$ is almost suspect. Anything between $0.10$ and $0.90$ is ordinary. Both tails count: a value of $V$ close to $0$ means that the counts are too regular to be random, and a generator that gives it every time is as bad as one that gives a huge value.

Three readings show the grades. For the four-sided die, $V=13/6$ with $\nu=3$, and $\Pr(\chi^2_3\le13/6)=0.4615$, so the percentile is $0.46$: ordinary. For the three-class example with counts $22,19,9$, $\nu=2$ and $\Pr(\chi^2_2\le229/150)=1-e^{-229/300}=0.534$: ordinary. Reverse the counts to $9,19,22$ with the same $p$ and $n$. Now $V=\frac{1928}{75}=25.71$ and $\Pr(\chi^2_2\ge V)=e^{-V/2}=2.6\cdot10^{-6}$, far beyond the $0.99$ point $9.21$, so the sample is rejected. The same three classes can thus give an ordinary or a hopeless sample, depending only on which class gets which count.

**Table (percentage points of the chi-square law, TAOCP Table 3.3.1-1).** The point $x_p$ of the chi-square law with $\nu$ degrees of freedom is the solution of $\Pr(\chi^2_\nu\le x_p)=p$, found from the regularized incomplete gamma function. Two rows can be checked in closed form. For $\nu=2$ the distribution function is $1-e^{-x/2}$, so the point is $-2\ln(1-p)$, which gives $5.991$ and $9.210$ at $p=0.95$ and $0.99$. For $\nu=1$ the point is the square of the normal point of level $(1+p)/2$, which gives $1.95996^2\approx3.84$ and $2.57583^2\approx6.63$.

Node: 3.3.1-table-chisq · Lean: not yet stated

| $\nu$ | 0.01 | 0.05 | 0.10 | 0.5 | 0.90 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0002 | 0.0039 | 0.016 | 0.45 | 2.71 | 3.84 | 6.63 |
| 2 | 0.02 | 0.10 | 0.21 | 1.39 | 4.61 | 5.99 | 9.21 |
| 3 | 0.11 | 0.35 | 0.58 | 2.37 | 6.25 | 7.81 | 11.34 |
| 5 | 0.55 | 1.15 | 1.61 | 4.35 | 9.24 | 11.07 | 15.09 |
| 9 | 2.09 | 3.33 | 4.17 | 8.34 | 14.68 | 16.92 | 21.67 |
| 15 | 5.23 | 7.26 | 8.55 | 14.34 | 22.31 | 25.00 | 30.58 |
| 25 | 11.52 | 14.61 | 16.47 | 24.34 | 34.38 | 37.65 | 44.31 |
| 40 | 22.16 | 26.51 | 29.05 | 39.34 | 51.81 | 55.76 | 63.69 |

Each row is the law of $V$ for $k=\nu+1$ classes, and the columns are the borders of the grades of the reading above. For $\nu=9$, ten classes as for decimal digits, the row gives $16.92$ and $21.67$ at $0.95$ and $0.99$. For large $\nu$ the points are close to $\nu+\sqrt{2\nu}\,z_p+\frac23z_p^2-\frac23$, where $z_p$ is the $p$-point of the standard normal law; this form is proved in Exercise 3.3.1-16. For $\nu=100$ and $p=(0.01,0.05,0.10,0.5,0.90,0.95,0.99)$ the exact points are $70.06,\ 77.93,\ 82.36,\ 99.33,\ 118.50,\ 124.34,\ 135.81$, and the form gives $70.04,\ 77.88,\ 82.30,\ 99.33,\ 118.55,\ 124.40,\ 135.84$, so the error is at most $0.06$ at these levels.

How good is the limit law at moderate $n$? The next table gives the exact probability $\Pr(V\ge x)$ for $k=2$ classes with $p_1=\frac1{20}$ and three values of $n$, then for $p_1=\frac3{10}$ and $n=50$, with the limit law in the last line. The entries are sums of binomial probabilities.

| $n$, $p_1$ | $np_1$ | $x=2.706$ | $x=3.841$ | $x=6.635$ |
|---|---|---|---|---|
| $20$, $\frac1{20}$ | $1$ | $0.0755$ | $0.0755$ | $0.0159$ |
| $100$, $\frac1{20}$ | $5$ | $0.1002$ | $0.0341$ | $0.0115$ |
| $400$, $\frac1{20}$ | $20$ | $0.0835$ | $0.0498$ | $0.0084$ |
| $50$, $\frac3{10}$ | $15$ | $0.0880$ | $0.0433$ | $0.0081$ |
| limit law | | $0.1000$ | $0.0500$ | $0.0100$ |

The error is not small even when $np_1=5$, the border of the rule: the exact value $0.0341$ against the limit $0.0500$ is off by almost a third. At $np_1=1$ the first two columns are equal, because no count gives a $V$ between the two points, so the law of $V$ is discrete with only a few values. The rule $np_s\ge5$ is thus a minimum, and a larger $n$ is better when it can be afforded.

The chi-square test needs classes. For a continuous distribution there is a test that uses the whole sample.

**Definition C3.3.3.1.6 (the empirical distribution function and $K_n^{\pm}$, TAOCP eqs. 3.3.1-(10) and (11)).** Let $X_1,\ldots,X_n$ be a sample and $F$ a distribution function. The empirical distribution function is $F_n(x)=\frac1n\#\{j: X_j\le x\}$. The Kolmogorov-Smirnov statistics are
$$K_n^+=\sqrt n\,\sup_x\bigl(F_n(x)-F(x)\bigr),\qquad K_n^-=\sqrt n\,\sup_x\bigl(F(x)-F_n(x)\bigr).$$

Node: 3.3.1-def-ks · Lean: not yet stated

The function $F_n$ is a staircase that climbs from $0$ to $1$ and rises by $1/n$ at each observation. Then $K_n^+$ is the largest height by which the staircase is above $F$, and $K_n^-$ the largest depth by which it is below, each multiplied by $\sqrt n$. A random sample from $F$ keeps both gaps at about $1/\sqrt n$, so the factor $\sqrt n$ brings them to the size $1$. A test should look at both: a generator that gives too many small numbers has a large $K^+$, and one that gives too few has a large $K^-$.

Take the five numbers $0.62,\,0.11,\,0.89,\,0.35,\,0.47$ and the uniform $F(x)=x$ on $[0,1]$, so $F_5(x)=\frac15\#\{X_j\le x\}$. At $x=0.35$ the staircase is at $\frac25=0.4$ and $F=0.35$, a difference of $0.05$. At $x=0.62$ it is $\frac45-0.62=0.18$, the largest of the differences above $F$. That the jump points suffice is the content of the theorem below.

A statistic that works for one continuous $F$ should work for all, and a change of variable shows that it does.

**Lemma C3.3.3.1.7 (the probability transform, TAOCP Section 3.3.1).** If $X$ has a continuous distribution function $F$, then $F(X)$ is uniform on $[0,1]$: $\Pr(F(X)\le u)=u$ for $0\le u\le1$. If $F$ has a jump, this can fail.

Node: 3.3.1-lem-uniform · Lean: not yet stated

The lemma says that a test of a sample against any continuous $F$ is the same as a test of the sample $F(X_1),\ldots,F(X_n)$ against the uniform distribution. The statistics $K_n^{\pm}$ are unchanged by the change of variable, because $F$ is nondecreasing, so that $F_n(x)$ and $F(x)$ are replaced by the empirical and the true distribution function of the new sample. Hence the tables for the uniform law serve for every continuous $F$. For the exponential distribution $F(x)=1-e^{-x}$ on $x\ge0$, the variable $1-e^{-X}$ is uniform when $X$ is exponential. The hypothesis of continuity matters: for the fair coin ($X=0$ or $1$ with probability $\frac12$ each), $F(X)$ is $\frac12$ or $1$, never uniform.

*Proof.* The idea is that for a continuous $F$ the event $F(X)\le u$ is the event $X\le c$ with $F(c)=u$. For $u=1$ the probability is $1$, since $F(X)\le1$ always. Let $0\le u<1$ and $A=\{x:F(x)\le u\}$. The set $A$ is bounded above because $F\to1$ at $+\infty$, it is closed because $F$ is continuous, and it is an interval $(-\infty,c]$ because $F$ is nondecreasing, unless it is empty. It is nonempty if $u>0$, because $F\to0$ at $-\infty$. If $A$ is empty, which can happen only for $u=0$, then $\Pr(F(X)\le0)=0=u$. Otherwise $F(c)=u$: if $F(c)<u$, then $F(c+\varepsilon)\le u$ for a small $\varepsilon$ by continuity, against the choice of $c$. Hence $\Pr(F(X)\le u)=\Pr(X\le c)=F(c)=u$. $\blacksquare$

The definition takes a supremum over all real $x$. The next theorem turns it into a maximum over $n$ points, which a program can compute.

**Theorem C3.3.3.1.8 (the statistics from sorted data, TAOCP eqs. 3.3.1-(13)).** Let $F$ be continuous and let the sample be sorted: $X_1\le X_2\le\cdots\le X_n$. Then
$$K_n^+=\sqrt n\max_{1\le j\le n}\Bigl(\frac jn-F(X_j)\Bigr),\qquad K_n^-=\sqrt n\max_{1\le j\le n}\Bigl(F(X_j)-\frac{j-1}n\Bigr).$$

Node: 3.3.1-thm-ks · Lean: not yet stated

After the sort, the computation costs $n$ evaluations of $F$ and about $2n$ comparisons, and the sort is the expensive part, with $O(n\log n)$ comparisons. For the sorted sample $0.11,0.35,0.47,0.62,0.89$ with $F(x)=x$ and $n=5$ the terms are as follows.

| $j$ | $X_j$ | $j/5-X_j$ | $X_j-(j-1)/5$ |
|---|---|---|---|
| 1 | $0.11$ | $0.09$ | $0.11$ |
| 2 | $0.35$ | $0.05$ | $0.15$ |
| 3 | $0.47$ | $0.13$ | $0.07$ |
| 4 | $0.62$ | $0.18$ | $0.02$ |
| 5 | $0.89$ | $0.11$ | $0.09$ |

The maxima are $0.18$ and $0.15$, so $K_5^+=\sqrt5\cdot0.18=0.4025$ and $K_5^-=\sqrt5\cdot0.15=0.3354$.

*Proof.* The idea is that between two observations $F_n$ is constant and $F$ is nondecreasing, so the extreme gaps occur at the ends of the intervals. Put $X_0=-\infty$ and $X_{n+1}=+\infty$. On $[X_j,X_{j+1})$ the staircase has the value $j/n$. There $F_n-F$ is largest at the left end, where it equals $j/n-F(X_j)$ (for $j=0$ it is $-F$ and at most $0$ as $x\to-\infty$). And $F-F_n$ is largest as $x$ approaches the right end $X_{j+1}$, where, $F$ being continuous, it tends to $F(X_{j+1})-j/n$ (for $j=n$ it is $F-1\le0$). Taking the maximum over $j$ gives the two formulas, with two remarks. The value $0$, which the supremum can also take as $x\to-\infty$ or $+\infty$, is never larger than the maxima in the formulas, since $n/n-F(X_n)\ge0$ and $F(X_1)-0\ge0$. When the sample has ties, the extra terms of the formulas are smaller than the ones for the first or last member of the tie, so the maxima do not change. This is exercise 3.3.1-13, whose solution is in X2. $\blacksquare$

Which law does $K_n^+$ follow? For large $n$ it has a surprisingly simple form.

**Theorem C3.3.3.1.9 (the limit law of the KS statistics, TAOCP Section 3.3.1).** For a continuous $F$ and every $x\ge0$, $\Pr(K_n^+\le x)\to1-e^{-2x^2}$ as $n\to\infty$, and the same holds for $K_n^-$.

Node: 3.3.1-thm-ks-law · Lean: not yet stated

This gives the last row of the table of percentage points, and a reasonable approximation for large $n$: the point $x_p=\sqrt{\frac12\ln\frac1{1-p}}$. The error is of the order $n^{-1/2}$, and the shift by $\frac1{6\sqrt n}$ that the book recommends for $n>30$ removes most of it. For $p=0.99$ the limit point is $\sqrt{\frac12\ln100}=1.5174$. For $n=50$ the exact point is $1.4897$, and the shifted limit point is $1.5174-\frac1{6\sqrt{50}}=1.4939$. For $n=100$ the exact point is $1.4987$ and the shifted point $1.5008$, so the uncorrected limit overshoots by about $0.02$ and the shift cuts the error to about $0.004$ and $0.002$.

The proof reduces to the uniform law by the lemma, then uses the invariance principle. Then $\sqrt n(F_n-F)$ is a process on $[0,1]$ which, by the theorem of Donsker, converges to the Brownian bridge $B$, and $K_n^+$ to $\sup B$. The law of $\sup B$ is found by the reflection principle for Brownian motion.

*Proof.* By the lemma $K_n^+$ is the same for the sample $U_j=F(X_j)$ and the distribution function of the uniform law, so let $F(x)=x$ on $[0,1]$. The theorem of Donsker, which is quoted here and not proved, says that the process $\sqrt n(F_n(t)-t)$, $0\le t\le1$, converges in distribution to the Brownian bridge $B$, the Brownian motion $W$ on $[0,1]$ conditioned on $W(1)=0$. The supremum is a continuous function on the path space, so $K_n^+\to\sup_tB(t)$ in distribution, and $\sup B$ has a continuous law, so the distribution functions converge.

For $a>0$ and $y<a$, the reflection principle says that, among the paths of $W$ ending at $y$, those that reach $a$ before time $1$ are in one-to-one correspondence with the paths ending at $2a-y$: reflect the path after its first visit to $a$. So $\Pr(\max W\ge a,\,W(1)\in dy)=\varphi(2a-y)\,dy$ for $y\le a$, where $\varphi$ is the standard normal density, and $\Pr(W(1)\in dy)=\varphi(y)\,dy$. Condition on $W(1)=0$: $\Pr(\sup B\ge a)=\varphi(2a)/\varphi(0)=e^{-2a^2}$. So $\Pr(\sup B\le a)=1-e^{-2a^2}$. The statement for $K_n^-$ follows because $K_n^-$ has the same law as $K_n^+$, which is exercise 3.3.1-18. $\blacksquare$

For finite $n$ the exact law is known, and it differs from the limit more than one might hope.

**Table (percentage points of $K_n^+$, TAOCP Table 3.3.1-2).** The point $x_p$ with $\Pr(K_n^+\le x_p)=p$ for the uniform law. For $n$ finite the values come from Smirnov's exact distribution
$$\Pr\bigl(K_n^+\le \sqrt n\,t\bigr)=1-t\sum_{j=0}^{\lfloor n(1-t)\rfloor}\binom nj\Bigl(t+\frac jn\Bigr)^{j-1}\Bigl(1-t-\frac jn\Bigr)^{n-j}\quad(0<t<1),$$
solved for $t$ by bisection. For $n=1$ the sum has the single term $j=0$ and the formula gives $\Pr(K_1^+\le t)=t$, because $K_1^+=1-U$ is uniform, and this explains why the row $n=1$ repeats the column headings. The last row is $\sqrt{\frac12\ln\frac1{1-p}}$.

Node: 3.3.1-table-ks · Lean: not yet stated

| $n$ | 0.01 | 0.05 | 0.10 | 0.5 | 0.90 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0100 | 0.0500 | 0.1000 | 0.5000 | 0.9000 | 0.9500 | 0.9900 |
| 2 | 0.0140 | 0.0675 | 0.1296 | 0.5176 | 0.9670 | 1.0980 | 1.2728 |
| 5 | 0.0215 | 0.0947 | 0.1675 | 0.5245 | 0.9995 | 1.1392 | 1.4024 |
| 10 | 0.0291 | 0.1147 | 0.1880 | 0.5426 | 1.0202 | 1.1658 | 1.4440 |
| 25 | 0.0411 | 0.1331 | 0.1974 | 0.5579 | 1.0395 | 1.1884 | 1.4758 |
| 50 | 0.0500 | 0.1376 | 0.2079 | 0.5664 | 1.0493 | 1.1992 | 1.4897 |
| 100 | 0.0570 | 0.1447 | 0.2137 | 0.5727 | 1.0563 | 1.2067 | 1.4987 |
| $\infty$ | 0.0709 | 0.1601 | 0.2295 | 0.5887 | 1.0730 | 1.2239 | 1.5174 |

The values for $K_n^-$ are the same, because the two statistics have the same law (exercise 3.3.1-18). For small $n$ the finite-$n$ points lie well below the limit: at $p=0.01$ the point is $0.0411$ for $n=25$ and $0.0570$ for $n=100$, and the limit is $0.0709$. So the limit row must not be used for small samples. For the five numbers above, $K_5^+=0.4025$ and $K_5^-=0.3354$, and the exact distribution gives the percentiles $0.349$ and $0.262$. Both are ordinary, since both values lie between the points $0.1675$ ($p=0.10$) and $0.5245$ ($p=0.5$) of the row $n=5$.

### Algorithms and programs

The two statistics are now ready to be computed by a program, and the cost of each is clear from the definitions.

**Algorithm C3.3.3.1.10 (the chi-square test of a sample, TAOCP Section 3.3.1).** Input: a sample of $n$ observations, a function that tells the class $c(x)\in\{1,\ldots,k\}$ of an observation, the probabilities $p_1,\ldots,p_k$, and a table of percentage points. Output: the value $V$ and its percentile.

Node: 3.3.1-alg-chisq · Lean: not yet stated

The algorithm counts the observations by class, forms $V$ with the calculating form, and reads the percentile from the chi-square table with $k-1$ degrees of freedom.

```text
set Y[1..k] <- 0
for each observation x in the sample:
    Y[c(x)] <- Y[c(x)] + 1
V <- (sum over s of Y[s]*Y[s]/p[s]) / n - n
return V and its percentile for nu = k-1
```

For the die of the first example, $k=4$, $p_s=\frac14$ and $n=48$, the loop ends with $Y=(15,9,14,10)$. The sum is $15^2\cdot4+9^2\cdot4+14^2\cdot4+10^2\cdot4=2408$, which divided by $48$ is $50.1\overline6$, and minus $48$ gives $2.1\overline6=\frac{13}6$, with the percentile $0.46$.

After the loop $Y[s]$ is the number of observations in class $s$, because each observation adds $1$ to the cell of its class and to no other, and $\sum Y[s]=n$. The value computed at the end is the calculating form, which equals $V$ by the first theorem. The percentile is $\Pr(\chi^2_{k-1}\le V)$ by the limit law, and the tables above show how far this can be from the exact percentile. The cost is $n$ evaluations of $c$ and $n$ increments, then $k$ squares and divisions, so the time is $O(n+k)$ and the space $O(k)$. The sample need not be stored: the loop runs as the generator produces the observations.

The second test needs a sort, but it uses every observation without choosing classes.

**Algorithm C3.3.3.1.11 (the Kolmogorov-Smirnov test of a sample, TAOCP Section 3.3.1).** Input: a sample $X_1,\ldots,X_n$, a continuous distribution function $F$. Output: $K_n^+$ and $K_n^-$.

Node: 3.3.1-alg-ks · Lean: not yet stated

The algorithm sorts, then scans once and keeps the two largest gaps of the formulas of the theorem.

```text
sort the sample into X[1] <= X[2] <= ... <= X[n]
plus <- -infinity; minus <- -infinity
for j from 1 to n:
    f <- F(X[j])
    plus  <- max(plus,  j/n - f)
    minus <- max(minus, f - (j-1)/n)
return sqrt(n)*plus and sqrt(n)*minus
```

On the sample $0.62,0.11,0.89,0.35,0.47$ with $F(x)=x$ the sort gives $0.11,0.35,0.47,0.62,0.89$. The values of `plus` after $j=1,\ldots,5$ are $0.09,\,0.09,\,0.13,\,0.18,\,0.18$, and of `minus` $0.11,\,0.15,\,0.15,\,0.15,\,0.15$. The result is $\sqrt5\cdot0.18=0.4025$ and $\sqrt5\cdot0.15=0.3354$.

The invariant is that after the iteration $j$, `plus` is the maximum of $i/n-F(X_i)$ over $i\le j$ and `minus` is the maximum of $F(X_i)-(i-1)/n$ over $i\le j$. It holds for $j=0$, since $-\infty$ is the maximum of the empty set, and each iteration takes the maximum with the term of index $j$. After $j=n$ the values are the maxima of the theorem. The cost is $O(n\log n)$ comparisons for the sort, then $n$ evaluations of $F$ and $O(n)$ arithmetic. When the $F(X_j)$ are uniformly distributed, the sort can be replaced by a bucket sort in $O(n)$ expected time, a point that Exercise 3.3.1-23 takes further.

Both tests are now available, so the remaining question is how to use them on a generator and how to read a single result.

**Definition C3.3.3.1.12 (the procedure to test a generator, TAOCP Section 3.3.1).** To test a generator, choose a statistic $T$ whose law is known for a random sample; run the generator to get a sample of size $n$; compute $T$ and its percentile; repeat on $r$ disjoint segments of the output; test the $r$ percentiles for uniformity with the KS test on $[0,1]$; read the second result with the same percentage points.

Node: 3.3.1-def-procedure · Lean: not yet stated

One percentile can be unlucky: a truly random generator gives a percentile below $0.05$ with probability $0.05$, and among $r=20$ independent values at least one below $0.05$ occurs with probability $1-0.95^{20}=0.6415$. So one extreme value is no reason to reject, and the right check is the distribution of the whole set. By the probability transform (the lemma, applied to the statistic with a continuous law) the $r$ percentiles are uniform and independent under the null hypothesis, so the KS test on them is legitimate. For a statistic with a discrete law, such as $V$ for small $n$, the percentiles are only nearly uniform, and the approximation of the table above applies.

Here is the procedure on two linear congruential generators, tested on the frequency of the leading digit. Generator 1 is $X_{j+1}=16807X_j \bmod(2^{31}-1)$ with $X_0=1$, and generator 2 is $X_{j+1}=65539X_j \bmod 2^{31}$ with $X_0=1$. The number $U_j=X_j/m$ lies in $[0,1)$ and its class is $\lfloor10U_j\rfloor$, so $k=10$ and $\nu=9$. Take $r=20$ consecutive blocks of $n=1000$, the first block being $X_1,\ldots,X_{1000}$. The values of $V$ for generator 1 are $7.66,4.70,18.50,8.18,2.46,5.98,3.10,6.22,5.94,5.54,15.44,5.56,11.02,10.08,12.60,9.38,6.76,3.74,18.88,11.70$, with the mean $8.67$. Their percentiles, from the chi-square law with $\nu=9$, tested with the KS test on the uniform law, give $K_{20}^+=0.750$ and $K_{20}^-=0.315$ with the percentiles $0.708$ and $0.215$. The values for generator 2 are $14.20,8.44,9.44,12.40,13.96,6.34,8.52,9.74,15.50,15.40,9.04,17.62,3.88,17.34,6.54,11.90,4.82,9.64,16.48,6.78$, with the mean $10.90$, and $K_{20}^+=0.178$ and $K_{20}^-=1.161$, with percentiles $0.084$ and $0.944$. Both percentiles of the second generator, a notorious one, are almost suspect, which alone is no reason to reject it: this test does not see its fault. The right reading of such a result is that the test finds no evidence against the generator, which says nothing about tests that look at other properties, such as the successive triples of Section 3.3.4.

The rule $np_s\ge5$ in each class is a minimum, and when a generator is expected to fail a test only slightly, a larger $n$ is needed. That a large enough $n$ detects every fixed deviation of the true class probabilities from the assumed ones, with probability tending to $1$, is exercise 3.3.1-12; the handbook does not prove it.

The chi-square test also applies to a continuous $F$. Divide the line into $k$ intervals and count the observations in each, with $p_s=F(b_s)-F(b_{s-1})$ for the interval $(b_{s-1},b_s]$. The test then looks at less than the KS test does, which uses all the information in the sample, but it works when $F$ is discrete and when the data are counts.

### Costs and comparisons

The two tests differ in what they need from the data, as the table shows.

| Test | Statistic | Cost for a sample of $n$ | Use |
|---|---|---|---|
| chi-square | $V$ | $O(n+k)$, no sort | discrete classes, or intervals of a continuous $F$ |
| KS | $K_n^{\pm}$ | $O(n\log n)$, one sort | continuous $F$, all of the data |
| KS on percentiles | $K_r^{\pm}$ | $O(r\log r)$ | the second level of the procedure |

### The exercises

Exercises 3 and 4 apply the chi-square test to data from loaded dice and ask what it can detect, so they are the first to try. Exercises 5 and 13 are the hand computation of $K_n^{\pm}$ and the proof of the sorted-data formulas. Exercises 14 and 15 lead to a proof of the chi-square limit law closer to first principles, and exercises 17 and 24 study the exact distributions of $K_n^{\pm}$ and of $V$. The rest follow the order of the table.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.3.1-1 | 00 |  | K3 | not yet stated | X2, Exercise 3.3.1-1 |
| 3.3.1-2 | 20 |  | K3 | not yet stated | X2, Exercise 3.3.1-2 |
| 3.3.1-3 | 23 | ▶ | K3 | not yet stated | X2, Exercise 3.3.1-3 |
| 3.3.1-4 | 23 | ▶ | K3 | not yet stated | X2, Exercise 3.3.1-4 |
| 3.3.1-5 | 22 |  | K3 | not yet stated | X2, Exercise 3.3.1-5 |
| 3.3.1-6 | 20 | M | K1 | not yet stated | X2, Exercise 3.3.1-6 |
| 3.3.1-7 | 15 | M | K1 | not yet stated | X2, Exercise 3.3.1-7 |
| 3.3.1-8 | 00 |  | K3 | not yet stated | X2, Exercise 3.3.1-8 |
| 3.3.1-9 | 20 | ▶ | informal | not yet stated | X2, Exercise 3.3.1-9 |
| 3.3.1-10 | 20 | ▶ | K1 | not yet stated | X2, Exercise 3.3.1-10 |
| 3.3.1-11 | 10 |  | K1 | not yet stated | X2, Exercise 3.3.1-11 |
| 3.3.1-12 | 28 | M | K1 | not yet stated | X2, Exercise 3.3.1-12 |
| 3.3.1-13 | 24 | M | K1 | not yet stated | X2, Exercise 3.3.1-13 |
| 3.3.1-14 | 26 | ▶ HM | K1 | not yet stated | X2, Exercise 3.3.1-14 |
| 3.3.1-15 | 24 | HM | K1 | not yet stated | X2, Exercise 3.3.1-15 |
| 3.3.1-16 | 35 | ▶ HM | K4 | not yet stated | X2, Exercise 3.3.1-16 |
| 3.3.1-17 | 26 | HM | K1 | not yet stated | X2, Exercise 3.3.1-17 |
| 3.3.1-18 | 20 | M | K1 | not yet stated | X2, Exercise 3.3.1-18 |
| 3.3.1-19 | 48 | HM | K9 | not yet stated | X2, Exercise 3.3.1-19 |
| 3.3.1-20 | 41 | HM | K7 | not yet stated | X2, Exercise 3.3.1-20 |
| 3.3.1-21 | 40 | M | K7 | not yet stated | X2, Exercise 3.3.1-21 |
| 3.3.1-22 | 46 | HM | K9 | not yet stated | X2, Exercise 3.3.1-22 |
| 3.3.1-23 | 22 | M | K5 | not yet stated | X2, Exercise 3.3.1-23 |
| 3.3.1-24 | 40 | ▶ | K7 | not yet stated | X2, Exercise 3.3.1-24 |
| 3.3.1-25 | 26 | HM | K1 | not yet stated | X2, Exercise 3.3.1-25 |

### Lean

None of the results of this section has a Lean statement. A Lean model of the limit laws would need the multivariate central limit theorem and the Brownian bridge, and neither is a short development. The two finite statements, the formulas for $K_n^{\pm}$ from sorted data and the calculating form of $V$, are identities about real numbers and are the natural first candidates to formalize. Until then every claim above rests on the proofs in the text, with Donsker's theorem quoted without proof.

### Notes and history

The chi-square test is due to Karl Pearson (1900), the statistic $\max(K_n^+,K_n^-)$ to Kolmogorov (1933), the one-sided statistics to Smirnov (1939), their exact distribution to Smirnov (1944), and a later derivation of it to Birnbaum and Tingey (1951). The book gives the shift $\frac1{6\sqrt n}$ for the percentage points of $K_n^{\pm}$ when $n>30$, and prints two tables, of the chi-square law and of the KS law. The tables of this chapter were recomputed, so they can differ from the printed ones in the last digit.

The handbook proves the exact mean of $V$ and its limit law by the multivariate central limit theorem, and the limit law of $K_n^{\pm}$ from Donsker's theorem and the reflection principle, which it quotes. It does not prove Smirnov's exact formula, which is easy to test for $n=1$ as above, and it does not prove the asymptotic form of the chi-square percentage points, which is exercise 3.3.1-16.
