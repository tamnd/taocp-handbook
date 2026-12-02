---
title: The statement of an average
sources: [MiUp17, SeFl13, Knu97]
reads_with: [SeFl13:1, MiUp17:2.1]
requires: [P2.1, P2.6, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The statement of an average

### Statement

An analysis in TAOCP ends with a sentence such as "the number of changes has mean $H_n - 1$". The sentence is true or false only relative to a model: the set of inputs that is averaged over and the weight that each input carries. A reader who changes the model changes the number, and the two numbers can be far apart. This section fixes how a mean and a variance are stated, in the book and in Lean, and shows by exact examples that the model belongs to the statement.

The book reports the cost of an algorithm on a family of inputs by four numbers, the minimum, the average, the maximum and the standard deviation. The first and the third do not depend on any weights, and the other two do. The definition below says what is averaged.

**Definition P4.9.63 (the average over a finite model).** Let $\Omega$ be a finite set of inputs with weights $w(\omega) \ge 0$ that add up to $1$, and let $X : \Omega \to \mathbb{R}$ be a cost. The mean and the variance of $X$ are
$$\mathrm{E}[X] = \sum_{\omega} w(\omega) X(\omega), \qquad \mathrm{Var}(X) = \mathrm{E}\big[(X - \mathrm{E}[X])^2\big],$$
and the standard deviation is $\sqrt{\mathrm{Var}(X)}$. When all weights are equal to $\frac1{|\Omega|}$ the model is uniform, and then
$$\mathrm{E}[X] = \frac{1}{|\Omega|} \sum_{\omega \in \Omega} X(\omega).$$

**Example P4.9.64 (all permutations).** Let $\Omega$ be the $n!$ permutations of $\{1, \dots, n\}$ with equal weights, and let $X$ be the number of changes of the maximum when a permutation is scanned from left to right (the cost of the maximum-finding loop of TAOCP Section 1.2.10, which is Algorithm M). For $n = 3$ no change happens exactly when the first element is the largest. The values are $2, 1, 1, 1, 0, 0$ for $123, 132, 213, 231, 312, 321$, so $\mathrm{E}[X] = \frac56$ and $\mathrm{E}[X^2] = \frac{4 + 1 + 1 + 1}{6} = \frac76$, so $\mathrm{Var}(X) = \frac76 - \frac{25}{36} = \frac{17}{36}$.

**Example P4.9.65 (a model with weights).** A coin shows heads with probability $\frac23$, and three tosses are made. Let $\Omega$ be the $8$ words over $\{\mathsf H, \mathsf T\}$ with the weight $(\frac23)^h (\frac13)^{3-h}$, where $h$ is the number of heads. A word with $h$ heads has weight $\frac{2^h}{27}$, and so the number of heads has mean $\sum_h \binom3h \frac{2^h}{27} h = \frac{6 + 24 + 24}{27} = 2$. The same mean is the uniform average over $27$ equally likely outcomes, as Exercise 7 shows.

The mean can be written in three ways, and the distinction matters when the statement has to be proved or formalized.

**Theorem P4.9.66 (three forms of a mean).** Let $X$ be a cost on the finite model $(\Omega, w)$ and let $F_v = \{\omega : X(\omega) = v\}$ be the fibre over a value $v$. Then
$$\sum_{\omega} w(\omega) X(\omega) = \sum_{v} v \Pr(X = v).$$
If $X$ takes values in $\{0, 1, 2, \dots\}$, both sides also equal $\sum_{u \ge 1} \Pr(X \ge u)$.

*Proof.* The sum over $\omega$ is split by the value of $X$: the terms with $X(\omega) = v$ contribute $v \sum_{\omega \in F_v} w(\omega) = v \Pr(X = v)$, and the fibres cover $\Omega$ without overlap. For the last form, write $v = \sum_{u = 1}^{v} 1$, so that $\sum_v v \Pr(X = v) = \sum_v \sum_{1 \le u \le v} \Pr(X = v)$. Exchanging the finite sums, for each $u \ge 1$ the inner sum is $\sum_{v \ge u} \Pr(X = v) = \Pr(X \ge u)$. $\square$

Lean: no statement in the project (not yet stated).

The variance has a computational form and a bound, and both are used in every analysis.

**Theorem P4.9.67 (the variance).** Let $X$ be a cost on a finite model, with $\mathrm{E}[X] = \mu$ and with minimum $a$ and maximum $b$.

1. $\mathrm{Var}(X) = \mathrm{E}[X^2] - \mu^2$.
2. (Popoviciu) $\mathrm{Var}(X) \le \frac{(b - a)^2}{4}$, so the standard deviation is at most $\frac{b-a}2$. Equality holds if and only if $X$ takes only the values $a$ and $b$, each with probability $\frac12$.

*Proof.* Part 1: expand $(X - \mu)^2 = X^2 - 2 \mu X + \mu^2$ and take the mean, which is linear: $\mathrm{E}[X^2] - 2\mu \cdot \mu + \mu^2$. For part 2, the idea is that the mean square deviation from a point $c$ is smallest at $c = \mu$, and the point $c = \frac{a+b}2$ is easy to bound. By part 1 applied to $X - c$,
$$\mathrm{E}[(X - c)^2] = \mathrm{Var}(X) + (\mu - c)^2 \ge \mathrm{Var}(X).$$
Take $c = \frac{a+b}{2}$. Since $a \le X \le b$, $|X - c| \le \frac{b-a}2$ for every outcome, so $\mathrm{E}[(X - c)^2] \le \frac{(b-a)^2}4$. Hence $\mathrm{Var}(X) \le \frac{(b-a)^2}{4}$. Equality needs $(\mu - c)^2 = 0$ and $|X - c| = \frac{b-a}2$ with probability $1$, that is, $X \in \{a, b\}$ with mean $\frac{a+b}2$, so each has probability $\frac12$. Conversely such an $X$ has equality. $\square$

Lean: no statement in the project (not yet stated); Mathlib has the variance as `ProbabilityTheory.variance` and Chebyshev's inequality in the form `ProbabilityTheory.meas_ge_le_variance_div_sq`, but not Popoviciu's bound.

**Example P4.9.68 (equality).** For $n = 2$ the loop of Algorithm M changes the maximum with probability $\frac12$, so $X \in \{0, 1\}$ with equal weights, $\mathrm{Var}(X) = \frac14$, and the bound $\frac{(1-0)^2}{4}$ is attained.

**Example P4.9.69 (a loose bound).** For $n = 4$ the number of changes has the values $0, 1, 2, 3$ over the $24$ permutations with $6, 11, 6, 1$ permutations. The mean is $\frac{13}{12}$ and the variance is $\frac{95}{144} \approx 0.66$, against the bound $\frac94$.

An average over a large model is often computed by splitting the model into classes first. The rule is a theorem about the weights.

**Theorem P4.9.70 (total expectation over fibres).** Let $Y : \Omega \to T$ be any function on a finite model, with fibres $G_t = \{\omega : Y(\omega) = t\}$ of positive probability, and write $\mathrm{E}[X \mid Y = t] = \frac{1}{\Pr(G_t)} \sum_{\omega \in G_t} w(\omega) X(\omega)$. Then
$$\mathrm{E}[X] = \sum_{t} \Pr(Y = t) \, \mathrm{E}[X \mid Y = t].$$

*Proof.* The fibres of $Y$ partition $\Omega$, so $\sum_\omega w(\omega) X(\omega) = \sum_t \sum_{\omega \in G_t} w(\omega) X(\omega)$, and the inner sum is $\Pr(G_t) \, \mathrm{E}[X \mid Y = t]$ by the definition. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.71 (split by the first element).** Let $X$ be the number of left-to-right maxima of a permutation of $\{1, 2, 3\}$ and let $Y$ be its first element. Each value of $Y$ has probability $\frac13$ and the conditional means of $X$ are $\frac52$, $2$ and $1$, for $Y = 1, 2, 3$. So $\mathrm{E}[X] = \frac13(\frac52 + 2 + 1) = \frac{11}6$, which is $H_3$.

**Example P4.9.72 (a chain as a model).** Let $X_0, X_1, \dots$ be the chain with matrix $P$ and start $\mu_0$, and let $f$ be a function on the states. Splitting by the value of $X_n$ and using Theorem P4.9.4, $\mathrm{E}[f(X_n)] = \sum_s (\mu_0 P^n)(s) f(s)$, which is the matrix product $\mu_0 P^n f$ of a row, a power and a column. For the idle and busy chain of Section 9.1 started from $(\frac12, \frac12)$ and $f$ the indicator of the busy state this is $\frac13 + \frac16 4^{-n}$, which is $\frac{11}{32}$ for $n = 2$ and tends to $\pi(\text{busy}) = \frac13$.

The next theorem is the reason for the section: the same algorithm has different averages in different models, and the difference is the whole content of the statement.

**Theorem P4.9.73 (the model is part of the statement).** The following exact values hold.

1. For the binary search tree built by inserting the keys $1, 2, 3$ in an order, the mean internal path length is $\frac83$ when the $6$ orders are equally likely and $\frac{14}{5}$ when the $5$ tree shapes are equally likely. For $n = 4$ the means are $\frac{29}6$ over the $24$ orders and $\frac{37}7$ over the $14$ shapes.
2. The number of changes of the maximum in a sequence $(a_1, \dots, a_n)$, counted when $a_j$ is strictly larger than every earlier value, has mean $H_n - 1$ over the $n!$ permutations, but over the $n^n$ sequences with values in $\{1, \dots, n\}$ it has mean $\frac{14}{27}$ for $n = 3$ against $\frac56$, and $\frac{47}{64}$ for $n = 4$ against $\frac{13}{12}$.

*Proof.* Part 1 for $n = 3$: the internal path length of a tree is the sum of the depths of its nodes. A tree on three keys is a path with depths $0, 1, 2$ and path length $3$, or the balanced tree with root $2$ and path length $2$. The balanced tree arises from the orders $213$ and $231$ only, and each of the four paths from one order, so over orders the mean is $\frac{4 \cdot 3 + 2 \cdot 2}{6} = \frac{16}{6} = \frac83$. The $5$ shapes are four paths and one balanced tree, so over shapes the mean is $\frac{4 \cdot 3 + 2}{5} = \frac{14}5$. For $n = 4$ the $24$ orders give a path length $4$ for $12$ orders, $5$ for $4$ orders and $6$ for $8$ orders, with mean $\frac{48 + 20 + 48}{24} = \frac{29}{6}$; the $14$ shapes have path length $6$ for $8$ shapes (paths), $4$ for $4$ shapes and $5$ for $2$ shapes, with mean $\frac{48 + 16 + 10}{14} = \frac{37}7$. Part 2 for $n = 3$: of the $27$ sequences, $14$ have no change, $12$ have one change and $1$ has two, so the mean is $\frac{12 + 2}{27} = \frac{14}{27}$; the permutation value $\frac56 = H_3 - 1$ was computed above. For $n = 4$ the same count over the $256$ sequences gives $\frac{47}{64}$, and over the $24$ permutations $H_4 - 1 = \frac{13}{12}$. $\square$

Lean: no statement in the project (not yet stated).

The reason for the gap in part 2 is the following. A repeated value never counts as a change, so sequences that repeat values have fewer changes, and most sequences repeat. The reason in part 1 is that the permutation model gives more weight to bushy trees, since a bushy tree arises from many orders.

**Example P4.9.74 (fewer changes).** For $n = 3$ the sequences $(2, 2, 2)$ and $(1, 3, 3)$ have $0$ and $1$ changes. A permutation has no change only when it starts with the maximum, which is $2$ of $6$ permutations, but $14$ of $27$ sequences.

**Example P4.9.75 (the bushy tree).** For $n = 3$ the balanced tree has probability $\frac26 = \frac13$ over orders and $\frac15$ over shapes.

### Proof

The proofs above rest on one move, the splitting of a sum over outcomes by the fibres of a function. The results about the models are exact counts in small cases where every outcome can be listed, and the count changes with the weights.

### Examples

**Example P4.9.76 (Algorithm M for $n = 4$).** The number of changes is the number of left-to-right maxima minus one, and for $n = 4$ the values $0, 1, 2, 3$ occur $6, 11, 6, 1$ times. The mean is $\frac{6 \cdot 0 + 11 + 12 + 3}{24} = \frac{26}{24} = \frac{13}{12}$, which is $H_4 - 1$.

**Example P4.9.77 (the book's four numbers).** The statement "min $0$, ave $\frac{13}{12}$, max $3$, standard deviation $\frac{\sqrt{95}}{12}$" for $n = 4$ gives the four numbers of a cost on this model. Here $\frac{\sqrt{95}}{12} \approx 0.81$ is below the bound of Popoviciu, $\frac32$.

### Exercises

1. [M15] Find the distribution of the number of changes of the maximum for the $24$ permutations of $\{1,2,3,4\}$, and check that the mean is $H_4 - 1$ and the variance is $H_4 - H_4^{(2)}$.
2. [M20] Show that $\mathrm{Var}(X) \le (b - \mu)(\mu - a)$ for a cost with minimum $a$, maximum $b$ and mean $\mu$. Then give a cost with minimum $0$ and maximum $4$ on a uniform model of $8$ outcomes with variance $4$.
3. [M20] Let $X$ be the number of inversions of a uniform permutation of $\{1, 2, 3\}$ and let $Y$ be the last element. Find $\mathrm{E}[X \mid Y = t]$ for $t = 1, 2, 3$ and check the formula of total expectation.
4. [M22] Insert the keys $1, 2, 3, 4$ in the $24$ orders into a binary search tree, and find the number of orders for each of the $14$ tree shapes, or at least for the shapes of internal path length $4$ and $5$. Check the counts $12, 4, 8$ of the proof.
5. [M20] Sequences over $\{1, 2, 3\}$ of length $3$ are counted by the number of strict records. Find the numbers of sequences with $0$, $1$ and $2$ changes, and the variance of the number of changes.
6. [M25] Show that $\mathrm{E}[f(X_n)] = \mu_0 P^n f$ for a chain with matrix $P$, and use it to prove that the formula $\frac13 + \frac16 4^{-n}$ of the example for the idle and busy chain is right for all $n$.
7. [M25] Write the number of heads in three tosses of a coin with heads probability $\frac23$ as an average over the $27$ points of $\{1, 2, 3\}^3$, where $1$ and $2$ stand for heads. Find the variance.

### Lean

The project states an average over a finite type as a plain division. In `TAOCP/Notation/Average.lean`, `TAOCP.avg f` is the sum of `f x` over all `x` divided by `Fintype.card`, and `TAOCP.prob` is the average of an indicator. The lemmas about it are `TAOCP.avg_const`, `TAOCP.avg_add` and `TAOCP.avg_perm`, the last saying that an average over the permutations of $n$ elements is their sum divided by $n!$, which is the model of Algorithm M. This is the uniform form of the definition above. In the analysis of Section 1.2.10, the project states Algorithm M by the declarations `TAOCP.S1_2_10.changes`, `TAOCP.S1_2_10.prob`, `TAOCP.S1_2_10.eq9`, `TAOCP.S1_2_10.eq14` (the mean of the generating function is `harmonic n - 1`) and `TAOCP.S1_2_10.eq16_var` (the variance is `harmonic n - harmonicPow 2 n`). In Section 3.4.2 the project has `TAOCP.S3_4_2.prob` and `TAOCP.S3_4_2.expect`.

The weighted form is Mathlib's. `PMF.ofFintype` builds a law from its weights, the uniform law is `MeasureTheory.Measure.uniformOfFinset` (the older name `PMF.uniformOfFintype` is kept as a deprecated alias), `PMF.toMeasure` and `PMF.toMeasure_apply_fintype` turn it into a measure with the value of a set as a finite sum, and `PMF.integral_eq_sum` writes an integral as the weighted sum. The variance is `ProbabilityTheory.variance`, and `ProbabilityTheory.uniformOn_univ` identifies the uniform conditional measure on a finite type. For the chain, `ProbabilityTheory.IsMarkovKernel` is a transition kernel and `ProbabilityTheory.Kernel.Invariant` states that a measure is stationary. Independence of the choices is `ProbabilityTheory.iIndepFun`, and Markov's inequality is `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`. The project does not link its `TAOCP.avg` to these declarations, and it has no statement of the theorems of this chapter.

### Notes and history

The habit of reporting a cost by its minimum, average, maximum and standard deviation is Knuth's, and it is used throughout TAOCP. The comparison of the permutation model with the model that makes all tree shapes equally likely is a classical remark in the analysis of search trees. Popoviciu's inequality on variances is from 1935. Chebyshev's inequality, which uses the variance, is older. The role of the input model in an average-case statement is discussed in `SeFl13` Chapter 1, and the expectation of a discrete random variable in `MiUp17` Section 2.1.
