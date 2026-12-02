---
title: Markov chains and stationary distributions
sources: [MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:7.1, MiUp17:7.2, MiUp17:7.3]
requires: [P2.1, P2.6, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Markov chains and stationary distributions

### Statement

An algorithm that makes random choices is a process in time: after each step it is in some state, and the next state depends on the present one and on fresh random bits, not on how the present state was reached. A loop that retries until a coin shows heads, a memory allocator under a stream of requests, and a test that watches the gaps in a random sequence all have this shape. A Markov chain is the mathematical model of it, and its whole law is a square table of numbers, the transition matrix. What one wants from the table is of two kinds: the law of the state after $n$ steps, which is a matrix power, and the long run behaviour, which is a distribution that the step leaves unchanged.

**Definition P4.9.1 (a Markov chain).** Let $S$ be a finite set, the states. A transition matrix on $S$ is a table $P(s,t)$ with $P(s,t) \ge 0$ for all $s, t \in S$ and $\sum_{t} P(s,t) = 1$ for every $s$. An initial distribution is a table $\mu_0(s) \ge 0$ with $\sum_s \mu_0(s) = 1$. The chain with these data is the sequence $X_0, X_1, X_2, \dots$ on the space of paths $(s_0, s_1, \dots, s_n)$, where the path has the weight
$$\mu_0(s_0) \, P(s_0, s_1) \, P(s_1, s_2) \cdots P(s_{n-1}, s_n)$$
and $X_k$ is the $k$th coordinate.

For each $n$ the weights of the paths of length $n$ add up to $1$: sum over $s_n$ first, which gives $1$ by the row condition, then over $s_{n-1}$, and so on down to $\sum_{s_0} \mu_0(s_0) = 1$. Only paths of a given finite length are ever needed, so the spaces are the finite spaces of Chapter 1. A distribution is written as a row vector, so that $\mu P$ is the row vector $t \mapsto \sum_s \mu(s) P(s,t)$, and $P^n$ is the matrix power.

**Example P4.9.2 (idle and busy).** A printer queue is either idle or busy. From idle it becomes busy with probability $\frac14$ in the next minute and stays idle otherwise, and from busy it becomes idle with probability $\frac12$. With the states ordered (idle, busy) the matrix is
$$P = \begin{pmatrix} \tfrac34 & \tfrac14 \\ \tfrac12 & \tfrac12 \end{pmatrix}.$$
Starting idle, the path (idle, busy, busy, idle) has weight $1 \cdot \frac14 \cdot \frac12 \cdot \frac12 = \frac1{16}$.

**Example P4.9.3 (the gap chain).** Toss a fair coin repeatedly and let $Z_t$ be the number of tails since the last head, with every value of $3$ or more recorded as $3$. The states are $0, 1, 2, 3$. A head sends every state to $0$ with probability $\frac12$, a tail sends $z$ to $z + 1$ for $z < 3$ and sends $3$ to $3$. This is the chain behind the gap test of TAOCP Section 3.3.2, which looks at the lengths of the stretches between occurrences of a digit, shown here for a binary digit and cut off at $3$. The weight of the path $0, 1, 2, 0$ is $\frac18$.

The Markov property says that the past enters only through the present. It follows from the definition of the weights, and so does the formula for the law after $n$ steps.

**Theorem P4.9.4 (the law after n steps).** Let $X_0, X_1, \dots$ be a Markov chain with transition matrix $P$ and initial distribution $\mu_0$.

1. If $\Pr(X_0 = s_0, \dots, X_n = s_n) > 0$, then $\Pr(X_{n+1} = t \mid X_0 = s_0, \dots, X_n = s_n) = P(s_n, t)$.
2. $\Pr(X_n = t) = (\mu_0 P^n)(t)$ for every $t$.
3. If $\Pr(X_n = s) > 0$ and $k \ge 0$, then $\Pr(X_{n+k} = t \mid X_n = s) = P^k(s,t)$.

*Proof.* The idea is that summing the weight of a path over its free coordinates is exactly the expansion of a matrix product. For part 1 the conditional probability is a ratio of weights. The numerator is the weight of $(s_0, \dots, s_n, t)$ and the denominator is the weight of $(s_0, \dots, s_n)$, so the ratio is the extra factor $P(s_n, t)$. For part 2, add the weights of all paths that end in $t$:
$$\Pr(X_n = t) = \sum_{s_0, \dots, s_{n-1}} \mu_0(s_0) P(s_0, s_1) \cdots P(s_{n-1}, t).$$
Summing over $s_0$ first gives the row vector $\mu_0 P$, then summing over $s_1$ gives $\mu_0 P^2$, and the last sum gives $\mu_0 P^n$. For part 3, the paths with $X_n = s$ and $X_{n+k} = t$ have weights that split into a part up to time $n$ and a part after it. The first parts add up to $\Pr(X_n = s)$, and the second parts add up to $\sum P(s, s_{n+1}) \cdots P(s_{n+k-1}, t) = P^k(s,t)$. So $\Pr(X_n = s, X_{n+k} = t) = \Pr(X_n = s) P^k(s,t)$, and dividing by $\Pr(X_n = s)$ gives the claim. $\square$

Lean: no statement in the project (not yet stated). Mathlib has the kernels of a Markov process, `ProbabilityTheory.IsMarkovKernel`, but not the finite matrix form used here.

**Example P4.9.5 (idle and busy, two steps).** For the printer queue, $P^2 = \begin{pmatrix} \frac{11}{16} & \frac5{16} \\ \frac58 & \frac38 \end{pmatrix}$. A queue that starts idle is idle two minutes later with probability $\frac{11}{16}$, and one that starts busy is idle with probability $\frac58$, so the two starting states are already close to each other after two steps.

**Example P4.9.6 (the gap chain, three steps).** For the gap chain, the third power has all four rows equal to $\left(\frac12, \frac14, \frac18, \frac18\right)$. After three tosses the chain has forgotten where it started, because the last three tosses decide the state, so the table says that $\Pr(Z_t = 0)$ is $\frac12$, $\Pr(Z_t = 1)$ is $\frac14$, and the last two values $\frac18$, for every start and every $t \ge 3$.

The second example suggests the question of this section: when does the law of $X_n$ settle down, and to what? If $\mu_0 P^n$ converges to a distribution $\pi$, then $\pi P = \lim \mu_0 P^{n+1} = \pi$. So the limit is unchanged by a step.

**Definition P4.9.7 (stationary distribution).** A distribution $\pi$ on $S$ is stationary for $P$ when $\pi P = \pi$, that is, when $\sum_s \pi(s) P(s,t) = \pi(t)$ for every $t$.

A chain that starts in a stationary distribution has the same law at every time, since $\pi P^n = \pi$.

**Example P4.9.8 (idle and busy, stationary).** Solve $\pi P = \pi$ with $\pi = (x, y)$ and $x + y = 1$. The first coordinate gives $\frac34 x + \frac12 y = x$, so $y = \frac12 x$ and $\pi = \left(\frac23, \frac13\right)$. The queue is idle two thirds of the time in the long run, in the sense of the convergence theorem below.

**Example P4.9.9 (the gap chain, stationary).** The distribution $\left(\frac12, \frac14, \frac18, \frac18\right)$ is stationary: the entry for state $0$ receives $\frac12$ from every state, and $\frac12 (\frac12 + \frac14 + \frac18 + \frac18) = \frac12$; the entry for state $1$ receives $\frac12 \cdot \frac12 = \frac14$ from state $0$ only; state $2$ receives $\frac12 \cdot \frac14 = \frac18$ from state $1$; state $3$ receives $\frac12 \cdot \frac18 + \frac12 \cdot \frac18 = \frac18$ from states $2$ and $3$. This is the law of the length of a gap, $\Pr(\text{gap} = g) = 2^{-(g+1)}$, cut off at $3$.

Does a stationary distribution always exist? Yes, for every finite chain, and the proof does not need the chain to be well behaved.

**Theorem P4.9.10 (existence).** Every transition matrix on a finite set has a stationary distribution.

*Proof.* Take any initial distribution $\mu_0$ and average the first $n$ laws: $a_n = \frac1n \left( \mu_0 + \mu_0 P + \cdots + \mu_0 P^{n-1} \right)$. Each $a_n$ is a distribution. Further
$$a_n P - a_n = \frac1n \left( \mu_0 P^n - \mu_0 \right),$$
because the sum telescopes. Every entry of $\mu_0 P^n - \mu_0$ lies between $-1$ and $1$, so $a_n P - a_n \to 0$ entrywise. The distributions form a closed bounded subset of $\mathbb{R}^S$, so a subsequence $a_{n_j}$ converges to some distribution $\pi$ (Bolzano and Weierstrass). Multiplication by $P$ is continuous, so $\pi P - \pi = \lim (a_{n_j} P - a_{n_j}) = 0$. $\square$

Lean: no statement in the project (not yet stated). Mathlib defines invariance of a measure under a kernel, `ProbabilityTheory.Kernel.Invariant`, which for a finite set is the equation $\pi P = \pi$.

Existence says nothing about uniqueness or about convergence, and both can fail. The theorem below gives a hypothesis under which all three hold, and the examples after it show what goes wrong without it.

**Definition P4.9.11 (regular chain).** A transition matrix $P$ is regular when some power $P^m$ has all entries positive.

**Example P4.9.12 (idle and busy, regular).** All four entries of $P$ are positive, so $P$ is regular with $m = 1$.

**Example P4.9.13 (the gap chain, regular).** The matrix has zeros, but $P^3$ has all rows equal to $(\frac12, \frac14, \frac18, \frac18)$ and so is positive; the chain is regular with $m = 3$. It is not regular with $m = 2$, since two tosses cannot lead from state $0$ to state $3$.

To measure how far two distributions are apart, use the total variation distance $\|\mu - \nu\| = \frac12 \sum_s |\mu(s) - \nu(s)|$. It lies between $0$ and $1$ for distributions, because $\sum_s |\mu(s) - \nu(s)| \le \sum_s \mu(s) + \sum_s \nu(s) = 2$.

**Lemma P4.9.14 (a step brings distributions together).** Let $R$ be a transition matrix on $S$ with $m = |S|$ states and all entries at least $\delta \ge 0$. For distributions $\mu, \nu$ on $S$, $\|\mu R - \nu R\| \le (1 - m \delta) \|\mu - \nu\|$.

Node: none · Lean: not yet stated

*Proof.* Put $d = \mu - \nu$. Then $\sum_s d(s) = 0$, so $\sum_s d(s) \delta = 0$ and
$$(dR)(t) = \sum_s d(s) R(s,t) = \sum_s d(s) \left( R(s,t) - \delta \right).$$
Every $R(s,t) - \delta$ is at least $0$, so by the triangle inequality $|(dR)(t)| \le \sum_s |d(s)| (R(s,t) - \delta)$. Sum over $t$ and use $\sum_t R(s,t) = 1$:
$$\sum_t |(dR)(t)| \le \sum_s |d(s)| (1 - m\delta).$$
Halve both sides. $\square$

**Theorem P4.9.15 (convergence for regular chains).** Let $P$ be a regular transition matrix on a finite set $S$ with $|S| = m$, let $P^k$ have all entries at least $\delta > 0$, and let $c = 1 - m\delta$. Then $P$ has exactly one stationary distribution $\pi$, all entries of $\pi$ are positive, and for every initial distribution $\mu_0$ and every $n$,
$$\|\mu_0 P^n - \pi\| \le c^{\lfloor n/k \rfloor}.$$
In particular $\Pr(X_n = t) \to \pi(t)$ for every start.

*Proof.* The idea is to apply Lemma P4.9.14 to the matrix $P^k$ and use that a further step of $P$ never moves two distributions apart. Write $n = jk + r$ with $0 \le r < k$. Then $P^n = (P^k)^j P^r$. Applying Lemma P4.9.14 $j$ times with $R = P^k$ and once more with $R = P^r$ and $\delta = 0$ gives, for any two distributions,
$$\|\mu P^n - \nu P^n\| \le c^j \|\mu - \nu\| \le c^j.$$
Since $0 < m \delta \le \sum_t P^k(s,t) = 1$, the factor satisfies $0 \le c < 1$. Take $\nu = \mu P$: the distances $\|\mu P^n - \mu P^{n+1}\|$ are at most $c^{\lfloor n/k \rfloor}$, a series with finite sum. So for each $t$ the numbers $(\mu P^n)(t)$ form a Cauchy sequence, and there is a limit $\pi(t)$. The limit is a distribution, and $\pi P = \lim \mu P^{n+1} = \pi$. If $\rho$ is any stationary distribution, then $\rho = \rho P^n \to \pi$, so $\rho = \pi$, which is the uniqueness. Finally $\pi = \pi P^k$ gives $\pi(t) = \sum_s \pi(s) P^k(s,t) \ge \delta \sum_s \pi(s) = \delta > 0$. The bound is the displayed estimate with $\nu = \pi$, since $\pi P^n = \pi$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.16 (idle and busy, the rate).** Here $k = 1$ and $\delta = \frac14$, so $c = 1 - 2 \cdot \frac14 = \frac12$, and Theorem P4.9.15 says $\|\mu_0 P^n - \pi\| \le 2^{-n}$. The truth is faster: $P^n(\text{idle}, \text{idle}) = \frac23 + \frac13 \left( \frac14 \right)^n$, so the distance from $\pi$ for a queue that starts idle is $\frac13 4^{-n}$. The bound of Theorem P4.9.15 is safe and not sharp, which is typical, since it uses only the smallest entry.

**Example P4.9.17 (what fails without regularity).** The chain on $\{0, 1\}$ that always switches, with $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, has the stationary distribution $(\frac12, \frac12)$ and is not regular, since $P^n$ alternates between the identity matrix and $P$. A chain started at $0$ is at $0$ at every even time, so its law does not converge. The chain on $\{0, 1\}$ with $P = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ stays where it is, and every distribution is stationary, so uniqueness fails.

The two failures are the only ones. Many texts state the convergence theorem for a finite chain that is irreducible, meaning that every state can be reached from every state (Exercise 8), and aperiodic, meaning that for every state $s$ the times $n$ with $P^n(s,s) > 0$ have greatest common divisor $1$. For a finite chain these two conditions together are equivalent to regularity, a standard fact of number theory and graphs that this section states without proof and does not use: the switching chain is irreducible with period $2$, and the chain that stays put is aperiodic but not irreducible. Every chain of this chapter whose convergence is claimed is shown to be regular directly, by a positive power.

Theorem P4.9.15 identifies the long run law of a chain but not yet the probabilities of events that depend on the whole future. The next problem has such an event: a player bets one unit at a time and stops on reaching a goal or on going broke. The probability of reaching the goal is a limit of probabilities of finite paths, which is how the chain handles it.

**Definition P4.9.18 (gambler's ruin).** Fix an integer $N \ge 2$ and $0 < p < 1$, and put $q = 1 - p$. The gambler's ruin chain has states $0, 1, \dots, N$ and the transition matrix with $P(0,0) = P(N,N) = 1$ and, for $0 < i < N$, $P(i, i+1) = p$ and $P(i, i-1) = q$, all other entries $0$. The capital is $i$, each round wins a unit with probability $p$ and loses one with probability $q$, and the states $0$ and $N$ are absorbing.

**Example P4.9.19 (a fair game).** For $p = q = \frac12$ and $N = 4$, the rows of $P$ for states $1, 2, 3$ have the entries $\frac12$ on both sides of the diagonal. The gambler with capital $2$ reaches $4$ in two rounds with probability $\frac14$.

**Example P4.9.20 (an unfair game).** For $p = \frac35$ and $N = 10$ the gambler wins a round more often than not. Starting with capital $5$, the next two rounds both win with probability $\frac9{25}$.

**Theorem P4.9.21 (gambler's ruin).** Start the chain at $i$ with $0 \le i \le N$, and let $r = q/p$. Then $P^n(i, 0) + P^n(i, N) \to 1$, and $P^n(i, N)$ converges to
$$h(i) = \begin{cases} i/N & \text{if } p = q = \tfrac12, \\[1ex] \dfrac{1 - r^i}{1 - r^N} & \text{if } p \ne q. \end{cases}$$
In words, the game ends with probability $1$, and the gambler reaches $N$ with probability $h(i)$ and is ruined with probability $1 - h(i)$.

*Proof.* There are three steps: the game ends, the limit satisfies an equation, and the equation has one solution.

First, absorption. From any $i$ with $0 < i < N$ the gambler reaches $N$ by $N - i$ wins in a row, with probability $p^{N-i}$, and reaches $0$ by $i$ losses in a row, with probability $q^i$. Let $c = \min(p, q)^N > 0$. Then $\Pr(\text{absorbed by time } N) \ge c$ from every start. Let $a_n(i) = \sum_{0 < j < N} P^n(i,j)$ be the probability that the game is still running at time $n$. Since $P^{n+N} = P^n P^N$,
$$a_{n+N}(i) = \sum_{0 < j < N} P^n(i,j) \, a_N(j) \le (1 - c) \, a_n(i).$$
So $a_{jN}(i) \le (1 - c)^j \to 0$, and $a_n(i)$ is non-increasing in $n$ because absorbed mass stays absorbed, so $a_n(i) \to 0$.

Second, the equation. Since $N$ is absorbing, $P^{n+1}(i, N) = \sum_j P^n(i,j) P(j, N) \ge P^n(i,N)$, so $u_n(i) = P^n(i,N)$ does not decrease with $n$ and is at most $1$, and it has a limit $h(i)$. Write $P^{n+1} = P P^n$: for $0 < i < N$, $u_{n+1}(i) = p \, u_n(i+1) + q \, u_n(i-1)$. Let $n \to \infty$: $h(i) = p \, h(i+1) + q \, h(i-1)$, with $h(0) = 0$ and $h(N) = 1$.

Third, the solution. Use $p + q = 1$ to write the equation as $p (h(i+1) - h(i)) = q (h(i) - h(i-1))$. So $d_i = h(i) - h(i-1)$ satisfies $d_{i+1} = r d_i$ and $d_i = r^{i-1} d_1$. Then $h(i) = d_1 (1 + r + \cdots + r^{i-1})$. The condition $h(N) = 1$ fixes $d_1$: it is $\frac1N$ when $r = 1$, and $\frac{1 - r}{1 - r^N}$ otherwise. This gives the two formulas. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.22 (a fair game, solved).** For $p = q = \frac12$, $N = 10$ and capital $3$ the probability of reaching $10$ is $\frac3{10}$. The chance of success is proportional to the capital, the same as the share of the goal that the gambler already owns.

**Example P4.9.23 (an unfair game, solved).** For $p = \frac35$, $N = 10$ and capital $5$, $r = \frac23$ and $h(5) = \frac{1 - (2/3)^5}{1 - (2/3)^{10}} = \frac1{1 + (2/3)^5} = \frac{243}{275} \approx 0.8836$. A matrix power computed in exact fractions agrees: the entry $P^{400}(5, 10)$ of the $11 \times 11$ matrix differs from $\frac{243}{275}$ by less than $10^{-11}$. A small edge in each round becomes a large edge over the whole game, because the game is long.

### Proof

The three theorems with long proofs share one idea, that a statement about the future of the chain is a statement about the entries of a power of $P$, and a limit is a statement about what the powers do. Theorem P4.9.4 puts the weights of paths into the matrix product. Theorem P4.9.15 then uses only that every row of $P^k$ is a probability vector with entries bounded below, and Lemma P4.9.14 turns this into a contraction that shrinks all distances by a fixed factor. Theorem P4.9.21 replaces the infinite game by the limit of $P^n(i, N)$, and the first-step equation $h = P h$ is the same product written for the first step instead of the last.

### Examples

**Example P4.9.24 (a chain on three states).** Let $P = \begin{pmatrix} \frac12 & \frac12 & 0 \\ \frac14 & \frac14 & \frac12 \\ 0 & \frac12 & \frac12 \end{pmatrix}$. The matrix is not positive, but $P^2$ is, so the chain is regular with $k = 2$. The stationary equations are $\frac12 x + \frac14 y = x$, $\frac12 x + \frac14 y + \frac12 z = y$ and $\frac12 y + \frac12 z = z$. They give $y = 2x$ and $z = y$, so $\pi = \left( \frac15, \frac25, \frac25 \right)$. From state $0$ the law after two steps is $\left( \frac38, \frac38, \frac14 \right)$, and after ten steps, from every start, each entry of the law differs from the entry of $\pi$ by less than $10^{-3}$.

**Example P4.9.25 (a stationary distribution that is uniform).** A matrix is doubly stochastic when its columns also add to $1$. Then the uniform distribution on $m$ states is stationary: $\sum_s \frac1m P(s,t) = \frac1m$. A permutation matrix, which has one entry $1$ in each row and column, is the extreme case.

### Exercises

1. [10] For $P = \begin{pmatrix} \frac12 & \frac12 & 0 \\ \frac14 & \frac14 & \frac12 \\ 0 & \frac12 & \frac12 \end{pmatrix}$, find the law of $X_2$ for the start in state $0$, and the stationary distribution.
2. [M15] For the two-state matrix with $P(0,1) = a$ and $P(1,0) = b$, where $a, b \in [0, 1]$ are not both $0$, prove that $P^n(0,0) = \frac{b}{a+b} + \frac{a}{a+b} (1 - a - b)^n$, and find the stationary distribution.
3. [M20] In the move-to-front rule for a list of three records, the state is the order of the list, and each step picks a record at random, each with probability $\frac13$, and moves it to the front. Show that the transition matrix is doubly stochastic, and find the stationary distribution.
4. [M20] Give a $3 \times 3$ transition matrix that is not regular and has exactly one stationary distribution, and one that has a positive stationary distribution but whose powers do not converge.
5. [M22] A player stakes one unit on a roulette colour with $p = \frac{18}{37}$, starting with capital $10$ and playing until it is $20$ or $0$. Find the probability of reaching $20$ as an exact fraction and as a decimal, and compare it with the fair game.
6. [M25] Let $p > \frac12$. Show that the probability that the gambler starting at $i$ reaches $0$ before $N$ tends to $r^i$ as $N \to \infty$, with $r = q/p$, and interpret.
7. [M22] The gap chain with the cap $c$ has states $0, 1, \dots, c$. Prove that $\pi(z) = 2^{-(z+1)}$ for $z < c$ and $\pi(c) = 2^{-c}$ is stationary and that every row of $P^c$ equals $\pi$.
8. [M30] A transition matrix is irreducible when for every pair $s, t$ there is $n$ with $P^n(s,t) > 0$. Prove that an irreducible matrix on a finite set has exactly one stationary distribution, and that it is positive.

### Lean

The project states averages over finite sets and has no theory of Markov chains, so none of the results of this section has a Lean statement in it. Mathlib has the general notions: a Markov kernel, `ProbabilityTheory.IsMarkovKernel`, and the invariance of a measure under a kernel, `ProbabilityTheory.Kernel.Invariant`. On a finite state space these specialise to a transition matrix and to the equation $\pi P = \pi$, but Mathlib does not state the convergence theorem of this section or the formula for the gambler's ruin, and the finite statements above, with exact fractions, are the ones that a program can check by computing the matrix power.

### Notes and history

Markov introduced the chains that carry his name in 1906, to show that the law of large numbers does not need independence, and in 1913 he counted vowels and consonants in a poem as an example. The gambler's ruin is older: the problem of the division of the stake and its relatives were treated by Pascal and Fermat in 1654 and by Huygens in 1657, and the ruin problem with unequal chances, which Huygens posed, was solved in general by de Moivre and others early in the eighteenth century. The contraction argument for regular chains rests on the idea of Doeblin, that a lower bound on the entries of a power forces the chain to forget its start. The order follows `MiUp17` Sections 7.1 to 7.3, with different examples. The next section applies the same matrix methods to the expected time to reach a state.
