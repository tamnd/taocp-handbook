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
reviewed_by: []
---
## The chi-square and the Kolmogorov-Smirnov tests

### Overview

A generator is judged by what it does to statistics. A test takes a sample $X_1,\ldots,X_n$ of the generator, computes one number from it, and compares that number with the values the number takes when the sample is truly random. Section 3.3.1 of TAOCP has the two statistics from which almost every test of Section 3.3.2 is built. The chi-square statistic $V$ compares the counts of the sample in $k$ classes with their expected counts. The Kolmogorov-Smirnov statistics $K_n^+$ and $K_n^-$ compare the empirical distribution function of the sample with a given continuous distribution function. This chapter proves the exact mean of $V$, its limit law, the formulas by which $K_n^{\pm}$ are computed from sorted data, and the limit law of $K_n^{\pm}$. It computes the tables of percentage points by program, and it ends with a procedure to apply a test to a generator.

### The ideas

**A test statistic is a random variable.** For a truly random sample the statistic has a known law. A sample of a good generator must give a value that is typical for that law. A value in the extreme tail of the law is evidence against the generator, and a value near the middle is no evidence against it and no evidence for it.

**The chi-square statistic is a squared distance.** Write $\xi_s=(Y_s-np_s)/\sqrt n$ for the scaled error of the count in class $s$. Then $V=\sum_s\xi_s^2/p_s$. The $k$ errors are tied by $\sum_s\xi_s=0$, so $V$ is the squared length of a vector in a space of dimension $k-1$, and the limit law is the sum of $k-1$ independent squared normal variables.

**The KS statistics are the largest gap.** They are the largest signed gaps between two staircase-shaped graphs. The graph of the sample is a step function that rises by $1/n$ at each observation, so the largest gap is found at a jump, and a sort of the data finds it.

**A probability transform makes all tests alike.** If $F$ is continuous, then $F(X)$ is uniform on $[0,1]$. So a test of any continuous distribution is a test of the uniform one. The same fact applied to the value of a statistic gives a number that is uniform under the null hypothesis, and this allows a second level of testing.

### Definitions, results and proofs

**Definition C3.3.3.1.1 (the chi-square statistic, TAOCP eq. 3.3.1-(6)).** Let each of $n$ independent observations fall into one of $k$ classes, class $s$ with probability $p_s>0$, where $p_1+\cdots+p_k=1$. Let $Y_s$ be the number of observations in class $s$, so that $Y_1+\cdots+Y_k=n$. The chi-square statistic is
$$V=\sum_{s=1}^k\frac{(Y_s-np_s)^2}{np_s}.$$

Node: 3.3.1-def-chisq · Lean: not yet stated

*Explanation.* The number $np_s$ is the expected count of class $s$. The term $(Y_s-np_s)^2/np_s$ is the squared error of the count in class $s$, divided by the expected count. The division is the right scale: the variance of $Y_s$ is $np_s(1-p_s)$, which is of the size $np_s$. $V=0$ when every count equals its expectation, and $V$ grows with the error.

*Example.* A four-sided die is thrown $n=48$ times. The classes are the four faces and $p_s=\tfrac14$, so $np_s=12$. The counts are $15,9,14,10$. Then
$$V=\frac{3^2+(-3)^2+2^2+(-2)^2}{12}=\frac{26}{12}=\frac{13}{6}\approx2.167.$$

**Theorem C3.3.3.1.2 (the calculating form, TAOCP eq. 3.3.1-(8)).** With the notation of the definition, $V=\dfrac1n\displaystyle\sum_{s=1}^k\dfrac{Y_s^2}{p_s}-n$.

Node: 3.3.1-(8) · Lean: not yet stated

*Explanation.* The left side needs a subtraction in every class. The right side needs one square and one division per class, and one subtraction at the end. A program that keeps $Y_s^2/p_s$ avoids $k$ subtractions, and for $p_s=1/k$ it avoids the division as well: $V=\frac kn\sum Y_s^2-n$.

*Example.* For the four-sided die above: $\sum Y_s^2=225+81+196+100=602$, so $V=\frac{4}{48}\cdot602-48=\frac{602}{12}-48=\frac{26}{12}$, the same value. For the three classes with $p=(\frac12,\frac3{10},\frac15)$, $n=50$ and counts $22,19,9$: $\frac1{50}\left(\frac{484}{1/2}+\frac{361}{3/10}+\frac{81}{1/5}\right)-50=\frac{1}{50}\left(968+\frac{3610}{3}+405\right)-50=\frac{229}{150}\approx1.527$, and the definition gives $\frac{9}{25}+\frac{16}{15}+\frac{1}{10}=\frac{54+160+15}{150}=\frac{229}{150}$ as well (a program checked it).

*Proof.* Expand each square: $(Y_s-np_s)^2/(np_s)=Y_s^2/(np_s)-2Y_s+np_s$. Sum over $s$ and use $\sum Y_s=n$ and $\sum p_s=1$: $V=\frac1n\sum Y_s^2/p_s-2n+n$. $\blacksquare$

**Theorem C3.3.3.1.3 (the exact mean of $V$, TAOCP 3.3.1-thm-mean).** Under the hypotheses of the definition, $\mathrm E\,V=k-1$.

Node: 3.3.1-thm-mean · Lean: not yet stated

*Explanation.* This holds for every $n$ and every $p$, with no approximation. It is the reason that the number of degrees of freedom of the chi-square test is $k-1$ and not $k$: a statistic with $k$ free squared terms would have mean $k$. The result also gives a first check of every program that computes $V$: the mean of many values of $V$ must be near $k-1$.

*Example.* Take $k=3$, $p=(\frac12,\frac3{10},\frac15)$, $n=12$. A program summed $V$ over all $91$ count vectors $(Y_1,Y_2,Y_3)$ with the multinomial weights and got $2.000000$ up to rounding, and $k-1=2$.

*Proof.* The count $Y_s$ is binomial with parameters $n$ and $p_s$, so $\mathrm E Y_s=np_s$ and $\mathrm E(Y_s-np_s)^2=\mathrm{Var}\,Y_s=np_s(1-p_s)$. Hence $\mathrm E\,V=\sum_s np_s(1-p_s)/(np_s)=\sum_s(1-p_s)=k-1$. $\blacksquare$

**Theorem C3.3.3.1.4 (the limit law of $V$, TAOCP 3.3.1-thm-chisq).** Fix $k$ and the probabilities $p_1,\ldots,p_k>0$. As $n\to\infty$, the distribution function of $V$ tends at every $x$ to that of the chi-square law with $\nu=k-1$ degrees of freedom, the law of $\zeta_1^2+\cdots+\zeta_{\nu}^2$ with $\zeta_1,\ldots,\zeta_\nu$ independent standard normal. This law has the density $x^{\nu/2-1}e^{-x/2}/(2^{\nu/2}\Gamma(\nu/2))$ for $x>0$.

Node: 3.3.1-thm-chisq · Lean: not yet stated

*Explanation.* This is why one table of percentage points serves for every experiment with $k$ classes, whatever the $p_s$. The statement is a limit. For a finite $n$ the law of $V$ is discrete, and the approximation is good when each $np_s$ is not small. The usual rule asks for $np_s\ge5$ in every class. The tables below measure the error of the rule in a case with two classes.

*Example.* For $k=2$ the statement reads $V\to\chi^2_1$. The proof below gives $V=(Y_1-np_1)^2/(np_1p_2)$ in this case, the square of a standardized binomial variable, and the de Moivre-Laplace theorem says that this variable is nearly standard normal. For $n=400$ and $p_1=\frac1{20}$ (the expectations are $20$ and $380$) the exact probability that $V\ge3.841$ is $0.0498$, and the chi-square law gives $0.0500$. The table after the definition of the percentage point shows the same for other $n$.

*Proof plan.* Write $V$ as a quadratic form in the vector $\xi$ of the first $k-1$ scaled errors, with the inverse of their covariance matrix. The multivariate central limit theorem makes $\xi$ nearly normal with that covariance, and then the form is the squared length of a standard normal vector in $\mathbb R^{k-1}$.

*Proof.* Let $\xi_s=(Y_s-np_s)/\sqrt n$ for $1\le s\le k$. Since $\sum Y_s=n$ and $\sum p_s=1$, it follows that $\xi_k=-(\xi_1+\cdots+\xi_{k-1})$. Also $V=\sum_{s=1}^k\xi_s^2/p_s$. Put $\xi=(\xi_1,\ldots,\xi_{k-1})^T$, $D=\mathrm{diag}(p_1,\ldots,p_{k-1})$, $q=(p_1,\ldots,p_{k-1})^T$ and $\mathbf 1=(1,\ldots,1)^T$ of length $k-1$. Define the matrix $S=D-qq^T$ and $R=D^{-1}+p_k^{-1}\mathbf1\mathbf1^T$.

*Step 1: $V=\xi^TR\xi$.* The right side is $\sum_{s<k}\xi_s^2/p_s+(\sum_{s<k}\xi_s)^2/p_k$, and $\sum_{s<k}\xi_s=-\xi_k$, so it is $\sum_{s\le k}\xi_s^2/p_s=V$.

*Step 2: $SR=I$.* Compute $SR=I+p_k^{-1}q\mathbf1^T-q\mathbf1^T-p_k^{-1}q(q^T\mathbf1)\mathbf1^T$, using $DD^{-1}=I$, $D\mathbf1=q$ and $q^TD^{-1}=\mathbf1^T$. Since $q^T\mathbf1=1-p_k$, the three terms with $q\mathbf1^T$ have the coefficient $\frac1{p_k}-1-\frac{1-p_k}{p_k}=0$. So $SR=I$ and $R=S^{-1}$; in particular $S$ is nonsingular.

*Step 3: the covariance of $\xi$.* The vector $(Y_1,\ldots,Y_{k-1})$ is the sum of $n$ independent vectors, each equal to a unit vector $e_s$ with probability $p_s$ (and to $0$ with probability $p_k$). One such vector has mean $q$ and covariance $\mathrm{E}(e_se_s^T)-qq^T=D-qq^T=S$. By the multivariate central limit theorem, $\xi$, which is the scaled sum of the centred vectors, converges in distribution to a normal vector $\zeta$ with mean $0$ and covariance $S$.

*Step 4: the limit.* The function $x\mapsto x^TS^{-1}x$ is continuous, so $V=\xi^TS^{-1}\xi$ converges in distribution to $\zeta^TS^{-1}\zeta$. The vector $w=S^{-1/2}\zeta$ ($S$ is symmetric positive definite, being a covariance matrix that is nonsingular) is normal with mean $0$ and covariance $S^{-1/2}SS^{-1/2}=I$, so its $k-1$ entries are independent standard normal, and $\zeta^TS^{-1}\zeta=w^Tw$ has the chi-square law with $k-1$ degrees of freedom. The limit law is continuous, so the distribution functions converge at every $x$. The density is the standard one for a sum of $\nu$ squares of independent standard normal variables. $\blacksquare$

*Example of the proof.* For $p=(\frac12,\frac3{10},\frac15)$, $S=\begin{pmatrix}\frac14&-\frac3{20}\\-\frac3{20}&\frac{21}{100}\end{pmatrix}$ and $R=\begin{pmatrix}2+5&5\\5&\frac{10}3+5\end{pmatrix}$. A program checked $SR=I$ for a four-class case with $p=(0.5,0.3,0.15,0.05)$.

**Definition C3.3.3.1.5 (the percentage point of a statistic, TAOCP 3.3.1-def-percentile).** Let $G$ be the distribution function of a statistic $T$ under the null hypothesis. For $0<p<1$ the $p$-percentage point of $T$ is a number $t_p$ with $G(t_p)=p$ when $G$ is continuous and, in general, the least $t$ with $G(t)\ge p$. A value $T=t$ has the percentile $G(t)$.

Node: 3.3.1-def-percentile · Lean: not yet stated

*Explanation.* A value at the $0.97$ point or above is exceeded with probability at most $0.03$ by a truly random sample. The usual reading is: a percentile below $0.01$ or above $0.99$ is suspect, one between $0.01$ and $0.05$ or between $0.95$ and $0.99$ is almost suspect, and anything else is ordinary. Both tails count. A value of $V$ close to $0$ means that the counts are too regular to be random, and a generator that gives it every time is as bad as one that gives a huge value.

*Example.* In the four-sided die above, $V=13/6$ with $\nu=3$. A program found $\Pr(\chi^2_3\le13/6)=0.4615$, so the percentile is $0.46$: ordinary. For the three-class example with counts $22,19,9$, $\nu=2$, and $\Pr(\chi^2_2\le229/150)=1-e^{-229/300}=0.534$: ordinary. For the counts $9,19,22$ with the same $p$ and $n$, $V=\frac{1928}{75}=25.71$, and $\Pr(\chi^2_2\ge V)=e^{-V/2}=2.6\cdot10^{-6}$: far beyond the $0.99$ point $9.21$.

**Table (percentage points of the chi-square law, TAOCP Table 3.3.1-1).** The point $x_p$ of the chi-square law with $\nu$ degrees of freedom, computed by a program with the regularized incomplete gamma function. Two rows were checked against closed forms: for $\nu=2$ the point is $-2\ln(1-p)$, which gives $5.991$ and $9.210$ at $p=0.95$ and $0.99$, and for $\nu=1$ it is the square of the normal point of level $(1+p)/2$, which gives $1.96^2=3.84$ and $2.576^2=6.63$.

Node: 3.3.1-table-chisq · Lean: not yet stated

| $\nu$ | 0.01 | 0.05 | 0.25 | 0.5 | 0.75 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0002 | 0.0039 | 0.10 | 0.45 | 1.32 | 3.84 | 6.63 |
| 2 | 0.02 | 0.10 | 0.58 | 1.39 | 2.77 | 5.99 | 9.21 |
| 3 | 0.11 | 0.35 | 1.21 | 2.37 | 4.11 | 7.81 | 11.34 |
| 5 | 0.55 | 1.15 | 2.67 | 4.35 | 6.63 | 11.07 | 15.09 |
| 10 | 2.56 | 3.94 | 6.74 | 9.34 | 12.55 | 18.31 | 23.21 |
| 15 | 5.23 | 7.26 | 11.04 | 14.34 | 18.25 | 25.00 | 30.58 |
| 20 | 8.26 | 10.85 | 15.45 | 19.34 | 23.83 | 31.41 | 37.57 |
| 30 | 14.95 | 18.49 | 24.48 | 29.34 | 34.80 | 43.77 | 50.89 |
| 50 | 29.71 | 34.76 | 42.94 | 49.33 | 56.33 | 67.50 | 76.15 |

*Explanation.* Each row is the law of $V$ for $k=\nu+1$ classes. For $\nu=9$ (ten classes) the $0.95$ point is $16.92$ and the $0.99$ point is $21.67$ (program values). For large $\nu$ the points are close to $\nu+\sqrt{2\nu}\,z_p+\frac23z_p^2-\frac23$, where $z_p$ is the $p$-point of the standard normal law; this form is proved in Exercise 3.3.1-16. A program found, for $\nu=100$ and $p=(0.01,0.05,0.25,0.5,0.75,0.95,0.99)$, the exact points $70.06,\ 77.93,\ 90.13,\ 99.33,\ 109.14,\ 124.34,\ 135.81$, and from the form $70.04,\ 77.87,\ 90.10,\ 99.33,\ 109.18,\ 124.40,\ 135.84$.

*The size of the error of the approximation.* The next table is the exact probability $\Pr(V\ge x)$ for $k=2$ classes with $p_1=\frac1{20}$, for three values of $n$, and for $p_1=\frac3{10}$ and $n=50$; the last line is the limit law. The values are computed by summing the binomial probabilities.

| $n$, $p_1$ | $np_1$ | $x=2.706$ | $x=3.841$ | $x=6.635$ |
|---|---|---|---|---|
| $20$, $\frac1{20}$ | $1$ | $0.0755$ | $0.0755$ | $0.0159$ |
| $100$, $\frac1{20}$ | $5$ | $0.1002$ | $0.0341$ | $0.0115$ |
| $400$, $\frac1{20}$ | $20$ | $0.0835$ | $0.0498$ | $0.0084$ |
| $50$, $\frac3{10}$ | $15$ | $0.0880$ | $0.0433$ | $0.0081$ |
| limit law | | $0.1000$ | $0.0500$ | $0.0100$ |

The error of the approximation is not small even when $np_1=5$, the border of the rule. At $np_1=1$ the first two columns are equal, because no count gives a $V$ between the two points: the law of $V$ is discrete and has only a few values. The rule $np_s\ge5$ is thus a minimum, and a larger $n$ is better when it can be afforded.

**Definition C3.3.3.1.6 (the empirical distribution function and $K_n^{\pm}$, TAOCP eqs. 3.3.1-(10) and (11)).** Let $X_1,\ldots,X_n$ be a sample and $F$ a distribution function. The empirical distribution function is $F_n(x)=\frac1n\#\{j: X_j\le x\}$. The Kolmogorov-Smirnov statistics are
$$K_n^+=\sqrt n\,\sup_x\bigl(F_n(x)-F(x)\bigr),\qquad K_n^-=\sqrt n\,\sup_x\bigl(F(x)-F_n(x)\bigr).$$

Node: 3.3.1-def-ks · Lean: not yet stated

*Explanation.* $F_n$ is a staircase that climbs from $0$ to $1$ and rises by $1/n$ at each observation. $K_n^+$ is the largest height by which the staircase is above $F$, and $K_n^-$ the largest depth by which it is below. A random sample from $F$ gives both about the size $1/\sqrt n$ before scaling, so that the factor $\sqrt n$ brings them to the size $1$. A test should look at both: a generator that gives too many small numbers has a large $K^+$, and one that gives too few has a large $K^-$.

*Example.* For the five numbers $0.62,\,0.11,\,0.89,\,0.35,\,0.47$ and the uniform $F(x)=x$ on $[0,1]$, $F_5(x)=\frac15\#\{X_j\le x\}$. At $x=0.35$ the staircase is at $\frac25=0.4$ and $F=0.35$: the difference is $0.05$. At $x=0.62$ it is $\frac45-0.62=0.18$, which is the largest of the differences above $F$ (the next theorem proves that the jump points suffice).

**Lemma C3.3.3.1.7 (the probability transform, TAOCP 3.3.1-lem-uniform).** If $X$ has a continuous distribution function $F$, then $F(X)$ is uniform on $[0,1]$: $\Pr(F(X)\le u)=u$ for $0\le u\le1$. If $F$ has a jump, this can fail.

Node: 3.3.1-lem-uniform · Lean: not yet stated

*Explanation.* This says that a test of a sample against any continuous $F$ is the same as a test of the sample $F(X_1),\ldots,F(X_n)$ against the uniform distribution. The statistics $K_n^{\pm}$ are unchanged by this change of variable, because $F$ is nondecreasing and so $F_n(x)$ and $F(x)$ are replaced by the empirical and the true distribution function of the new sample. So the tables for the uniform law serve for every continuous $F$.

*Example.* The exponential distribution $F(x)=1-e^{-x}$ for $x\ge0$. If $X$ is exponential, then $1-e^{-X}$ is uniform. For the fair coin ($X=0$ or $1$ with probability $\frac12$ each) $F(X)$ is $\frac12$ or $1$, never uniform.

*Proof.* The cases $u=0$ and $u=1$ are clear (as $F(X)\le1$ always, and $\Pr(F(X)\le0)=\Pr(X\le c)$ with $F(c)=0$ gives $0$ by the argument below). Let $0<u<1$. The set $\{x:F(x)\le u\}$ is nonempty because $F\to0$ at $-\infty$, bounded above because $F\to1$ at $+\infty$, and closed because $F$ is continuous. It is an interval $(-\infty,c]$, as $F$ is nondecreasing. By continuity $F(c)=u$: if $F(c)<u$, then $F(c+\varepsilon)\le u$ for a small $\varepsilon$, against the choice of $c$. Hence $\Pr(F(X)\le u)=\Pr(X\le c)=F(c)=u$. $\blacksquare$

**Theorem C3.3.3.1.8 (the statistics from sorted data, TAOCP eqs. 3.3.1-(13)).** Let $F$ be continuous and let the sample be sorted: $X_1\le X_2\le\cdots\le X_n$. Then
$$K_n^+=\sqrt n\max_{1\le j\le n}\Bigl(\frac jn-F(X_j)\Bigr),\qquad K_n^-=\sqrt n\max_{1\le j\le n}\Bigl(F(X_j)-\frac{j-1}n\Bigr).$$

Node: 3.3.1-thm-ks · Lean: not yet stated

*Explanation.* The supremum over all real $x$ becomes a maximum over $n$ points. After the sort, the whole computation costs $n$ evaluations of $F$ and about $2n$ comparisons. The sort is the expensive part: $O(n\log n)$ comparisons.

*Example.* The sorted sample $0.11,0.35,0.47,0.62,0.89$ with $F(x)=x$ and $n=5$:

| $j$ | $X_j$ | $j/5-X_j$ | $X_j-(j-1)/5$ |
|---|---|---|---|
| 1 | $0.11$ | $0.09$ | $0.11$ |
| 2 | $0.35$ | $0.05$ | $0.15$ |
| 3 | $0.47$ | $0.13$ | $0.07$ |
| 4 | $0.62$ | $0.18$ | $0.02$ |
| 5 | $0.89$ | $0.11$ | $0.09$ |

The maxima are $0.18$ and $0.15$, so $K_5^+=\sqrt5\cdot0.18=0.4025$ and $K_5^-=\sqrt5\cdot0.15=0.3354$.

*Proof.* Let $X_0=-\infty$ and $X_{n+1}=+\infty$. On each interval $[X_j,X_{j+1})$ with $0\le j\le n$ the function $F_n$ is constant, equal to $j/n$ (for $j=0$: $F_n=0$ on $(-\infty,X_1)$; for $j=n$: $F_n=1$ on $[X_n,\infty)$). If the interval is empty because of a tie, nothing is to be shown.

For $K_n^+$: on $[X_j,X_{j+1})$ with $1\le j\le n$ the difference $F_n(x)-F(x)=j/n-F(x)$ is largest where $F$ is smallest, and since $F$ is nondecreasing, that is at $x=X_j$ (attained). So the supremum over this interval is $j/n-F(X_j)$. On $(-\infty,X_1)$ the difference is $-F(x)\le0$ and it tends to $0$ at $-\infty$, so the contribution is $0$. The term $j=n$ is $1-F(X_n)\ge0$, so the maximum over $j$ is at least $0$ and the zero of the left tail does not matter. If $X_j=X_{j+1}$ the interval $[X_j,X_{j+1})$ is empty, and its term $j/n-F(X_j)$ is smaller than the term $(j+1)/n-F(X_{j+1})$ of the next index, so it does not change the maximum.

For $K_n^-$: on $[X_j,X_{j+1})$ with $0\le j\le n-1$ the difference $F(x)-F_n(x)=F(x)-j/n$ is largest where $F$ is largest, near the right end. As $x\to X_{j+1}$ from the left, $F(x)\to F(X_{j+1})$ because $F$ is continuous, so the supremum over the interval is $F(X_{j+1})-j/n$, which is the term with index $j+1$ in the formula (not attained, but the supremum is what is needed). On $[X_n,\infty)$ the difference $F(x)-1\le0$ tends to $0$ at $+\infty$. The term $j+1=1$ is $F(X_1)\ge0$. If $X_{j}=X_{j+1}$ the term $F(X_{j+1})-j/n$ is smaller than the term $F(X_j)-(j-1)/n$ of the previous index, so a tie does not change the maximum. Taking the maximum over the $n$ intervals gives the formula. $\blacksquare$

**Theorem C3.3.3.1.9 (the limit law of the KS statistics, TAOCP 3.3.1-thm-ks-law).** For a continuous $F$ and every $x\ge0$, $\Pr(K_n^+\le x)\to1-e^{-2x^2}$ as $n\to\infty$, and the same holds for $K_n^-$.

Node: 3.3.1-thm-ks-law · Lean: not yet stated

*Explanation.* This gives the last row of the table of percentage points, and a reasonable approximation for large $n$: the point $x_p=\sqrt{\frac12\ln\frac1{1-p}}$. The error is of the order $n^{-1/2}$, and the table below shows that the shift by $\frac1{6\sqrt n}$ recommended in the book for $n>30$ removes most of it.

*Example.* For $p=0.99$ the limit point is $\sqrt{\frac12\ln100}=1.5174$. For $n=30$ the exact point is $1.4801$, and the shifted limit point is $1.5174-\frac1{6\sqrt{30}}=1.4870$. For $n=100$ the exact point is $1.4987$ and the shifted point $1.5008$ (program values).

*Proof plan.* By the lemma, assume that the sample is uniform. Then $\sqrt n(F_n-F)$ is a process on $[0,1]$ which, by the theorem of Donsker, converges to the Brownian bridge $B$, and $K_n^+$ to $\sup B$. The law of $\sup B$ is found by the reflection principle for Brownian motion.

*Proof.* By the lemma $K_n^+$ is the same for the sample $U_j=F(X_j)$ and the distribution function of the uniform law, so let $F(x)=x$ on $[0,1]$. The theorem of Donsker, which is quoted here and not proved, says that the process $\sqrt n(F_n(t)-t)$, $0\le t\le1$, converges in distribution to the Brownian bridge $B$, the Brownian motion $W$ on $[0,1]$ conditioned on $W(1)=0$. The supremum is a continuous function on the path space, so $K_n^+\to\sup_tB(t)$ in distribution; and $\sup B$ has a continuous law, so the distribution functions converge.

For $a>0$ and $y<a$, the reflection principle says that, among the paths of $W$ ending at $y$, those that reach $a$ before time $1$ are in one-to-one correspondence (reflect the path after its first visit to $a$) with the paths ending at $2a-y$. So $\Pr(\max W\ge a,\,W(1)\in dy)=\varphi(2a-y)\,dy$ for $y\le a$, where $\varphi$ is the standard normal density, and $\Pr(W(1)\in dy)=\varphi(y)\,dy$. Condition on $W(1)=0$: $\Pr(\sup B\ge a)=\varphi(2a)/\varphi(0)=e^{-2a^2}$. So $\Pr(\sup B\le a)=1-e^{-2a^2}$. The statement for $K_n^-$ follows by applying the result to the sample $1-U_j$, which exchanges the two. $\blacksquare$

**Table (percentage points of $K_n^+$, TAOCP Table 3.3.1-2).** The point $x_p$ with $\Pr(K_n^+\le x_p)=p$ for the uniform law. For $n$ finite, a program evaluated Smirnov's exact distribution
$$\Pr\bigl(K_n^+\le \sqrt n\,t\bigr)=1-t\sum_{j=0}^{\lfloor n(1-t)\rfloor}\binom nj\Bigl(t+\frac jn\Bigr)^{j-1}\Bigl(1-t-\frac jn\Bigr)^{n-j}\quad(0<t<1)$$
and solved for $t$ by bisection. The formula was checked in exact rational arithmetic against an independent count of the sorted samples (a dynamic program over the $n$ cells $[i/n,(i+1)/n)$) for every $t=c/n$, $1\le c<n$, and $n\in\{1,2,3,5,8\}$: the two values agreed in every case. The last row is $\sqrt{\frac12\ln\frac1{1-p}}$.

Node: 3.3.1-table-ks · Lean: not yet stated

| $n$ | 0.01 | 0.05 | 0.25 | 0.5 | 0.75 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0100 | 0.0500 | 0.2500 | 0.5000 | 0.7500 | 0.9500 | 0.9900 |
| 2 | 0.0140 | 0.0675 | 0.2929 | 0.5176 | 0.7071 | 1.0980 | 1.2728 |
| 5 | 0.0215 | 0.0947 | 0.3249 | 0.5245 | 0.7674 | 1.1392 | 1.4024 |
| 10 | 0.0291 | 0.1147 | 0.3297 | 0.5426 | 0.7845 | 1.1658 | 1.4440 |
| 20 | 0.0381 | 0.1298 | 0.3461 | 0.5547 | 0.7975 | 1.1839 | 1.4698 |
| 30 | 0.0435 | 0.1351 | 0.3509 | 0.5605 | 0.8036 | 1.1916 | 1.4801 |
| $\infty$ | 0.0709 | 0.1601 | 0.3793 | 0.5887 | 0.8326 | 1.2239 | 1.5174 |

*Explanation.* The values for $K_n^-$ are the same, by the symmetry just used. For small $n$ the finite-$n$ points are well below the limit (at $p=0.01$ the point for $n=30$ is $0.0435$, and the limit is $0.0709$), so the limit row must not be used for small samples.

*Example.* For the five numbers above $K_5^+=0.4025$ and $K_5^-=0.3354$. The exact distribution gives the percentiles $0.349$ and $0.262$. Both are ordinary: the first value lies between the points $0.3249$ ($p=0.25$) and $0.5245$ ($p=0.5$) of the row $n=5$, and the second, $0.3354$, lies just above the $0.25$ point.

### Algorithms and programs

**Algorithm C3.3.3.1.10 (the chi-square test of a sample, TAOCP 3.3.1-def-procedure).** Input: a sample of $n$ observations, a function that tells the class $c(x)\in\{1,\ldots,k\}$ of an observation, the probabilities $p_1,\ldots,p_k$, and a table of percentage points. Output: the value $V$ and its percentile.

Node: 3.3.1-alg-chisq · Lean: not yet stated

*The idea.* Count the observations by class, form $V$ with the calculating form, and read the percentile from the chi-square table with $k-1$ degrees of freedom.

*The steps.*

```text
set Y[1..k] <- 0
for each observation x in the sample:
    Y[c(x)] <- Y[c(x)] + 1
V <- (sum over s of Y[s]*Y[s]/p[s]) / n - n
return V and its percentile for nu = k-1
```

*A worked run.* The die of the first example: $k=4$, $p_s=\frac14$, $n=48$. After the loop $Y=(15,9,14,10)$. The sum is $15^2\cdot4+9^2\cdot4+14^2\cdot4+10^2\cdot4=2408$, divided by $48$ is $50.1\overline6$, minus $48$ is $2.1\overline6=\frac{13}6$, with the percentile $0.46$.

*Correctness.* After the loop $Y[s]$ is the number of observations in class $s$, since each observation adds $1$ to the cell of its class and to no other, and $\sum Y[s]=n$. The value computed at the end is the calculating form, which equals $V$ by the first theorem. The percentile is $\Pr(\chi^2_{k-1}\le V)$, by the limit law, and the tables above give how far it is from the exact one.

*Cost.* $n$ evaluations of $c$ and $n$ increments, then $k$ squares and divisions. So the time is $O(n+k)$ and the space $O(k)$. The sample need not be stored: the loop is done as the generator produces the observations.

**Algorithm C3.3.3.1.11 (the Kolmogorov-Smirnov test of a sample, TAOCP 3.3.1-def-procedure).** Input: a sample $X_1,\ldots,X_n$, a continuous distribution function $F$. Output: $K_n^+$ and $K_n^-$.

Node: 3.3.1-alg-ks · Lean: not yet stated

*The idea.* Sort, then scan once and keep the two largest gaps of the formulas of the theorem.

*The steps.*

```text
sort the sample into X[1] <= X[2] <= ... <= X[n]
plus <- 0; minus <- 0
for j from 1 to n:
    f <- F(X[j])
    plus  <- max(plus,  j/n - f)
    minus <- max(minus, f - (j-1)/n)
return sqrt(n)*plus and sqrt(n)*minus
```

*A worked run.* On the sample $0.62,0.11,0.89,0.35,0.47$ with $F(x)=x$ the sort gives $0.11,0.35,0.47,0.62,0.89$. The values of `plus` after $j=1,\ldots,5$ are $0.09,\,0.09,\,0.13,\,0.18,\,0.18$, and of `minus` $0.11,\,0.15,\,0.15,\,0.15,\,0.15$. The result is $\sqrt5\cdot0.18=0.4025$ and $\sqrt5\cdot0.15=0.3354$.

*Correctness.* Invariant: after the iteration $j$, `plus` is the maximum of $i/n-F(X_i)$ over $i\le j$ and `minus` is the maximum of $F(X_i)-(i-1)/n$ over $i\le j$, both with the starting value $0$. The initial value $0$ is correct because the theorem showed that both maxima are at least $0$ ($j=n$ and $j=1$ respectively). After $j=n$ the values are the maxima of the theorem.

*Cost.* $O(n\log n)$ comparisons for the sort, then $n$ evaluations of $F$ and $O(n)$ arithmetic. For uniformly distributed $F(X_j)$ the sort can be replaced by a bucket sort in $O(n)$ expected time, a point that Exercise 3.3.1-23 takes further.

**Definition C3.3.3.1.12 (the procedure to test a generator, TAOCP 3.3.1-def-procedure).** To test a generator, choose a statistic $T$ whose law is known for a random sample; run the generator to get a sample of size $n$; compute $T$ and its percentile; repeat on $r$ disjoint segments of the output; test the $r$ percentiles for uniformity with the KS test on $[0,1]$; read the second result with the same percentage points.

Node: 3.3.1-def-procedure · Lean: not yet stated

*Explanation.* One value of the percentile can be unlucky: a truly random generator gives a percentile below $0.05$ with probability $0.05$, and among $r=20$ independent values at least one below $0.05$ occurs with probability $1-0.95^{20}=0.6415$. So one extreme value is no reason to reject, and the right check is the distribution of the whole set. By the probability transform (the lemma, applied to the statistic with a continuous law) the $r$ percentiles are uniform and independent under the null hypothesis, so the KS test on them is legitimate. For a statistic with a discrete law, such as $V$ for small $n$, the percentiles are only nearly uniform, and the approximation of the table above applies.

*Example.* Two generators of Section 3.2.1 were tested on the frequency of the leading digit. Generator 1 is $X_{j+1}=16807X_j \bmod(2^{31}-1)$ with $X_0=1$; generator 2 is $X_{j+1}=65539X_j \bmod 2^{31}$ with $X_0=1$. The number $U_j=X_j/m$ is taken in $[0,1)$ and the class of $U_j$ is $\lfloor10U_j\rfloor$, so $k=10$ and $\nu=9$. There are $r=20$ consecutive blocks of $n=1000$. The values of $V$ of generator 1 are $7.66,4.70,18.50,8.18,2.46,5.98,3.10,6.22,5.94,5.54,15.44,5.56,11.02,10.08,12.60,9.38,6.76,3.74,18.88,11.70$ with the mean $8.67$. Their percentiles (from the chi-square law with $\nu=9$) were tested with the KS test on the uniform law: $K_{20}^+=0.750$ and $K_{20}^-=0.315$ with the percentiles $0.708$ and $0.215$. The values for generator 2 are $14.20,8.44,9.44,12.40,13.96,6.34,8.52,9.74,15.50,15.40,9.04,17.62,3.88,17.34,6.54,11.90,4.82,9.64,16.48,6.78$ with the mean $10.90$ and the values $K_{20}^+=0.178$, $K_{20}^-=1.161$, percentiles $0.084$ and $0.944$. The second generator, a notorious one, is on the border of the almost suspect region for $K^-$ but passes: this test does not see its fault. The reading of such a result is that the test finds no evidence against the generator, which says nothing about tests that look at other properties, such as the successive triples of Section 3.3.4.

*The sample size.* The rule $np_s\ge5$ in each class is a minimum. When the generator is expected to fail a test slightly, a larger $n$ is needed: for $n$ large enough every fixed deviation of the true class probabilities from the assumed ones is detected, because $V$ grows like $n$ times a positive constant; this is exercise 3.3.1-12 in general. The handbook does not prove it.

*Use of the discrete tests on a continuous distribution.* The chi-square test can be applied to a continuous $F$ by dividing the line into $k$ intervals and counting the observations in each, with $p_s=F(b_s)-F(b_{s-1})$ for the interval $(b_{s-1},b_s]$. It tests less than the KS test, which uses all the information in the sample, but it has the advantage of working when $F$ is discrete or when the data are counts.

### Costs and comparisons

| Test | Statistic | Cost for a sample of $n$ | Use |
|---|---|---|---|
| chi-square | $V$ | $O(n+k)$, no sort | discrete classes, or intervals of a continuous $F$ |
| KS | $K_n^{\pm}$ | $O(n\log n)$, one sort | continuous $F$, all of the data |
| KS on percentiles | $K_r^{\pm}$ | $O(r\log r)$ | the second level of the procedure |

### The exercises

The table lists the 25 exercises of Section 3.3.1.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.3.1-1 | 00 |  | K3 | not yet stated | X2, Exercise 3.3.1-1 |
| 3.3.1-2 | 20 |  | K3 | not yet stated | X2, Exercise 3.3.1-2 |
| 3.3.1-3 | 23 | ▶ | K3 | not yet stated | X2, Exercise 3.3.1-3 |
| 3.3.1-4 | 23 | ▶ | K3 | not yet stated | X2, Exercise 3.3.1-4 |
| 3.3.1-5 | 22 |  | K3 | not yet stated | X2, Exercise 3.3.1-5 |
| 3.3.1-6 | 20 | M | K1 | not yet stated | X2, Exercise 3.3.1-6 |
| 3.3.1-7 | 16 | M | K1 | not yet stated | X2, Exercise 3.3.1-7 |
| 3.3.1-8 | 00 |  | K3 | not yet stated | X2, Exercise 3.3.1-8 |
| 3.3.1-9 | 28 | ▶ | informal | not yet stated | X2, Exercise 3.3.1-9 |
| 3.3.1-10 | 20 |  | K1 | not yet stated | X2, Exercise 3.3.1-10 |
| 3.3.1-11 | 10 |  | K1 | not yet stated | X2, Exercise 3.3.1-11 |
| 3.3.1-12 | 28 | M | K1 | not yet stated | X2, Exercise 3.3.1-12 |
| 3.3.1-13 | 24 | M | K1 | not yet stated | X2, Exercise 3.3.1-13 |
| 3.3.1-14 | 36 | ▶ HM | K1 | not yet stated | X2, Exercise 3.3.1-14 |
| 3.3.1-15 | 24 | HM | K1 | not yet stated | X2, Exercise 3.3.1-15 |
| 3.3.1-16 | 35 | ▶ HM | K4 | not yet stated | X2, Exercise 3.3.1-16 |
| 3.3.1-17 | 26 | HM | K1 | not yet stated | X2, Exercise 3.3.1-17 |
| 3.3.1-18 | 20 | M | K1 | not yet stated | X2, Exercise 3.3.1-18 |
| 3.3.1-19 | $\infty$ | HM | K9 | not yet stated | X2, Exercise 3.3.1-19 |
| 3.3.1-20 | $\infty$ | HM | K7 | not yet stated | X2, Exercise 3.3.1-20 |
| 3.3.1-21 | 40 | M | K7 | not yet stated | X2, Exercise 3.3.1-21 |
| 3.3.1-22 | 46 | HM | K9 | not yet stated | X2, Exercise 3.3.1-22 |
| 3.3.1-23 | 22 | M | K5 | not yet stated | X2, Exercise 3.3.1-23 |
| 3.3.1-24 | 40 | ▶ | K7 | not yet stated | X2, Exercise 3.3.1-24 |
| 3.3.1-25 | 36 | HM | K1 | not yet stated | X2, Exercise 3.3.1-25 |


Do the exercises in the order of the table. Exercises 3 and 4 apply the chi-square test to data from loaded dice and ask what it can detect. Exercises 5 and 13 are the hand computation of $K_n^{\pm}$ and the proof of the sorted-data formulas. Exercises 14 and 15 prove the limit law from first principles. Exercises 17 and 24 study the exact distributions of $K_n^{\pm}$ and of $V$. The rating of exercises 19 and 20 is $\infty$ in the book (open research), and no solution exists.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section. A Lean model would need the multivariate central limit theorem and the Brownian bridge, neither of which is a short development. The sorted-data formula (Theorem for $K_n^{\pm}$) and the calculating form of $V$ are finite statements about real numbers and could be stated first. Nothing of this section is stated in Lean yet.

### Notes and history

The book credits the chi-square test to Karl Pearson (1900), the statistic $\max(K_n^+,K_n^-)$ to Kolmogorov (1933), and the one-sided statistics and their exact distribution to Smirnov (1939 and 1941), with a later derivation by Birnbaum and Tingey. Its text gives the shift $\frac1{6\sqrt n}$ for the percentage points of $K_n^{\pm}$ when $n>30$. The book has two tables, of the chi-square law and of the KS law, and the tables of this chapter were recomputed by program, so they can differ from the printed ones in the last digit.

The handbook proves the exact mean of $V$ and its limit law by the multivariate central limit theorem, and the limit law of $K_n^{\pm}$ from Donsker's theorem and the reflection principle, which it quotes. It does not prove Smirnov's exact formula: it checked it by program against an independent count for small $n$. It does not prove the asymptotic form of the chi-square percentage points.
