---
title: Algorithms as Markov chains
sources: [MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:7.1, MiUp17:7.3]
requires: [P2.1, P2.6, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Algorithms as Markov chains

### Statement

To analyse a randomized algorithm as a chain, decide what the algorithm must remember. It is a chain only if the next step is a function of the present state and of fresh random choices, so the state has to contain everything that the next step reads. The art lies in choosing the state small enough to solve and large enough to be honest. Once it is chosen, the questions of the last two sections apply: how long until the state means success, and what the process does in the long run.

**Definition P4.9.46 (the chain of a randomized step).** Let $S$ be a finite set of states and let $(R, w)$ be a finite probability space of random choices. A randomized step is a function $\mathrm{next} : S \times R \to S$. The chain of the step has the transition matrix
$$P(s,t) = \sum_{r : \, \mathrm{next}(s,r) = t} w(r),$$
and an algorithm that repeats the step, drawing a fresh $r$ each time independently of the past, produces a Markov chain with this matrix.

Each row of $P$ adds up to $\sum_r w(r) = 1$, so $P$ is a transition matrix in the sense of Section 9.1. The independence of the fresh choices from the past is what the Markov property says.

**Example P4.9.47 (waiting for a run of heads).** A loop tosses a fair coin until it has seen $k$ heads in a row. Its state is the length $j$ of the present run, $0 \le j \le k$, and the loop stops at $k$. The random choice is the toss, $R = \{\mathrm{H}, \mathrm{T}\}$ with $w = \frac12$ each, and $\mathrm{next}(j, \mathrm{H}) = \min(j+1, k)$, $\mathrm{next}(j, \mathrm{T}) = 0$ for $j < k$, with $k$ absorbing. For $k = 2$ the matrix has rows $(\frac12, \frac12, 0)$, $(\frac12, 0, \frac12)$, $(0, 0, 1)$.

**Example P4.9.48 (a first-fit allocator).** A memory has $M$ cells in a row. At each time step one of three things happens: with probability $\frac14$ a request for one cell arrives, with probability $\frac14$ a request for two adjacent cells arrives, and with probability $\frac12$ a release arrives. A request is served by first fit, which gives it the leftmost place of the free cells that is large enough, and a request that does not fit is refused and changes nothing. A release frees one of the blocks in use, chosen uniformly, and does nothing if no block is in use. The state is the contents of the cells in the row: free, a block of one cell, or the two cells of a block of two. For $M = 2$ the states are $\cdot\cdot$, $\mathrm{a}\cdot$, $\cdot\mathrm{a}$, $\mathrm{aa}$ and $\mathrm{LR}$ (a block of two, with halves L and R).

The first example is a hitting time problem. The second is a stationary distribution problem, where the question is how the memory looks after a long run. The hitting time comes first.

**Theorem P4.9.49 (waiting for a run of heads).** The expected number of tosses until a fair coin has shown $k$ heads in a row is $2^{k+1} - 2$.

*Proof.* Let $h_j$ be the expected number of tosses still to come when the run has length $j$, so $h_k = 0$. The chain reaches state $k$ from every state, so Theorem P4.9.29 gives that $h_0, \dots, h_{k-1}$ are the unique solution of the one-step equations. A toss either extends the run or sets it to $0$, so
$$h_j = 1 + \tfrac12 h_{j+1} + \tfrac12 h_0 \qquad (0 \le j < k).$$
The idea is to look at the differences $e_j = h_j - h_{j+1}$ for $0 \le j < k$, because the term $h_0$ drops out of them. Subtract the equation for $j + 1$ from the equation for $j$, where $0 \le j \le k - 2$:
$$h_j - h_{j+1} = \tfrac12 (h_{j+1} - h_{j+2}), \qquad\text{that is, } e_j = \tfrac12 e_{j+1}.$$
So $e_{j+1} = 2 e_j$. For $j = 0$, the equation $h_0 = 1 + \frac12 h_1 + \frac12 h_0$ gives $h_0 - h_1 = 2$, so $e_0 = 2$ and $e_j = 2^{j+1}$. Since $h_k = 0$, $h_0 = \sum_{j<k} e_j = 2 + 4 + \cdots + 2^k = 2^{k+1} - 2$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.50 (three heads, and a check).** For $k = 3$ the differences are $e_0 = 2$, $e_1 = 4$, $e_2 = 8$, so $h_0 = 14$, $h_1 = 12$, $h_2 = 8$, and $h_3 = 0$. The values satisfy $h_2 = 1 + \frac12 \cdot 0 + \frac12 \cdot 14 = 8$. The generating function of Section 4.4 gives the same mean for the pattern $\mathsf{HHH}$ (Theorem P4.4.86), and an exact solution of the linear system for $k = 1, \dots, 6$ gives $2, 6, 14, 30, 62, 126$.

**Example P4.9.51 (a loaded coin).** If the coin shows heads with probability $p$, the same argument gives $h_j = 1 + p h_{j+1} + (1-p) h_0$ and $h_0 - h_1 = \frac1p$, and the differences satisfy $e_{j+1} = e_j / p$. For $p = \frac23$ and $k = 2$ this gives $e_0 = \frac32$, $e_1 = \frac94$ and $h_0 = \frac{15}4$. The loaded coin makes a run of two heads easier, from $6$ to $\frac{15}4$.

The allocator has no absorbing state, and the question of the long run is a different one: it asks for a distribution that the step leaves unchanged and that the chain approaches. Theorem P4.9.15 answers it when the matrix is regular. For the smallest memory the answer can be found and checked by hand.

**Theorem P4.9.52 (the first-fit allocator for two cells).** For $M = 2$ the chain has the transition matrix, in the order $\cdot\cdot$, $\mathrm{a}\cdot$, $\cdot\mathrm{a}$, $\mathrm{aa}$, $\mathrm{LR}$,
$$P = \begin{pmatrix} \frac12 & \frac14 & 0 & 0 & \frac14 \\ \frac12 & \frac14 & 0 & \frac14 & 0 \\ \frac12 & 0 & \frac14 & \frac14 & 0 \\ 0 & \frac14 & \frac14 & \frac12 & 0 \\ \frac12 & 0 & 0 & 0 & \frac12 \end{pmatrix}.$$
The matrix $P^4$ has all entries positive. The unique stationary distribution is $\pi = \left( \frac49, \frac5{27}, \frac1{27}, \frac19, \frac29 \right)$, and $\Pr(X_n = s) \to \pi(s)$ for every start.

*Proof.* First the matrix. From $\cdot\cdot$: a request for one cell gives $\mathrm{a}\cdot$, a request for two gives $\mathrm{LR}$, and a release does nothing. From $\mathrm{a}\cdot$ or $\cdot\mathrm{a}$ a request for one cell gives $\mathrm{aa}$, a request for two is refused, and the release frees the only block. From $\mathrm{aa}$ both requests are refused, and the release frees the left block with probability $\frac14$ (giving $\cdot\mathrm{a}$) or the right block with probability $\frac14$ (giving $\mathrm{a}\cdot$). From $\mathrm{LR}$ both requests are refused and the release frees the block. Next the stationary equations, taking the coordinates of $\pi P$ one at a time:
$$\begin{aligned} (\pi P)(\cdot\cdot) &= \tfrac12 \left( \tfrac49 + \tfrac5{27} + \tfrac1{27} + \tfrac29 \right) = \tfrac12 \cdot \tfrac{24}{27} = \tfrac49, & (\pi P)(\mathrm{a}\cdot) &= \tfrac14 \left( \tfrac49 + \tfrac5{27} + \tfrac19 \right) = \tfrac5{27}, \\ (\pi P)(\cdot\mathrm{a}) &= \tfrac14 \left( \tfrac1{27} + \tfrac19 \right) = \tfrac1{27}, & (\pi P)(\mathrm{aa}) &= \tfrac14 \left( \tfrac5{27} + \tfrac1{27} \right) + \tfrac12 \cdot \tfrac19 = \tfrac19, \\ (\pi P)(\mathrm{LR}) &= \tfrac14 \cdot \tfrac49 + \tfrac12 \cdot \tfrac29 = \tfrac29. \end{aligned}$$
So $\pi P = \pi$, and the entries add up to $\frac{12 + 5 + 1 + 3 + 6}{27} = 1$. The entries of $P^4$ are all positive, with the smallest equal to $\frac1{128}$, as one finds by multiplying the matrix out in exact fractions; so $P$ is regular, and Theorem P4.9.15 gives uniqueness and the convergence. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.53 (what the stationary distribution says).** In the long run the two-cell memory is completely free with probability $\frac49$ and completely taken by one block of two with probability $\frac29$. A request for two cells is refused whenever the memory is not empty, so with probability $\frac59$; a request for one cell is refused when the memory is full, which is the states $\mathrm{aa}$ and $\mathrm{LR}$, with probability $\frac19 + \frac29 = \frac13$.

**Example P4.9.54 (three cells, fragmentation).** For $M = 3$ the chain has $12$ states, and $P^5$ is positive, so Theorem P4.9.15 applies. An exact solution of the stationary equations gives the following weights, each to be divided by $11845$:

| state | $\cdot\cdot\cdot$ | $\mathrm{a}\cdot\cdot$ | $\mathrm{LR}\cdot$ | $\cdot\mathrm{a}\cdot$ | $\mathrm{aa}\cdot$ | $\mathrm{a}\mathrm{LR}$ |
|---|---|---|---|---|---|---|
| weight | $4156$ | $1500$ | $1732$ | $276$ | $710$ | $900$ |

| state | $\cdot\cdot\mathrm{a}$ | $\mathrm{a}\cdot\mathrm{a}$ | $\cdot\mathrm{LR}$ | $\mathrm{LR}\mathrm{a}$ | $\cdot\mathrm{aa}$ | $\mathrm{aaa}$ |
|---|---|---|---|---|---|---|
| weight | $348$ | $234$ | $300$ | $1040$ | $118$ | $531$ |

The memory is full in the states $\mathrm{a}\mathrm{LR}$, $\mathrm{LR}\mathrm{a}$ and $\mathrm{aaa}$, with probability $\frac{900 + 1040 + 531}{11845} = \frac{2471}{11845} \approx 0.209$, which is also the probability that a request for one cell is refused. A request for two cells is refused in nine states, with probability $\frac{5841}{11845} \approx 0.493$. Of these, the state $\cdot\mathrm{a}\cdot$ has two free cells that are not adjacent, so a request for two is refused although two cells are free; this is fragmentation, and it has probability $\frac{276}{11845} \approx 0.023$ in the long run.

The last system of the section has no randomness inside the step, and its chain is a table with one entry $1$ in each row. The generator of a linear congruential sequence, TAOCP Section 3.2.1, is such a chain: the state is the last value $x$, and the step is $x \mapsto (a x + c) \bmod m$.

**Definition P4.9.55 (the chain of a map).** Let $f : S \to S$ be a function on a finite set. The chain of $f$ has the transition matrix $P_f(s,t) = [f(s) = t]$. For the linear congruential generator with modulus $m$, multiplier $a$ and increment $c$, $S = \{0, \dots, m-1\}$ and $f(x) = (a x + c) \bmod m$. The chain started at $x_0$ is the sequence $x_0, f(x_0), f(f(x_0)), \dots$ with probability $1$.

**Example P4.9.56 (a full cycle).** For $m = 16$, $a = 5$, $c = 3$ and $x_0 = 0$ the sequence is $0, 3, 2, 13, 4, 7, 6, 1, 8, 11, 10, 5, 12, 15, 14, 9$ and then $0$ again. All $16$ residues appear once in a period.

**Example P4.9.57 (several cycles).** For $m = 10$, $a = 3$, $c = 0$ the map $f(x) = 3x \bmod 10$ has four cycles: $(0)$, $(5)$, $(1\ 3\ 9\ 7)$ and $(2\ 6\ 8\ 4)$. The sequence from $x_0 = 1$ never leaves the third cycle.

When $f$ is a bijection, the chain has a stationary distribution that is easy to describe, and the answer shows what a stationary distribution does not mean.

**Theorem P4.9.58 (the chain of a permutation).** Let $f$ be a permutation of the finite set $S$.

1. A distribution $\pi$ is stationary for $P_f$ if and only if $\pi(f(s)) = \pi(s)$ for every $s$, that is, if and only if $\pi$ is constant on each cycle of $f$. In particular the uniform distribution is stationary.
2. $P_f$ is irreducible, in the sense that every state can be reached from every state, if and only if $f$ has a single cycle, and then the uniform distribution is the only stationary distribution.
3. If $X_0$ is uniform on $S$, then every $X_n$ is uniform, but the pair $(X_0, X_1)$ is uniform on the $|S|$ pairs $(s, f(s))$ and not on $S \times S$ when $|S| \ge 2$.

*Proof.* For part 1, $(\pi P_f)(t) = \sum_s \pi(s) [f(s) = t] = \pi(f^{-1}(t))$, since exactly one $s$ has $f(s) = t$. So $\pi P_f = \pi$ means $\pi(f^{-1}(t)) = \pi(t)$ for all $t$, which is $\pi(s) = \pi(f(s))$ with $s = f^{-1}(t)$. A function with $\pi(f(s)) = \pi(s)$ is constant along each cycle, and conversely. For part 2, $P_f^n(s,t) > 0$ exactly when $f^n(s) = t$, so $t$ can be reached from $s$ exactly when $t$ lies on the cycle of $s$; this holds for all pairs exactly when there is one cycle. In that case part 1 says that $\pi$ is constant on $S$, so it is uniform. For part 3, the uniform distribution is stationary by part 1. The pair $(X_0, X_1)$ equals $(s, f(s))$ with probability $\frac1{|S|}$ for each $s$ and no other pair has positive probability, and there are $|S|^2 > |S|$ pairs when $|S| \ge 2$. $\square$

Lean: no statement in the project (not yet stated).

For the linear congruential generator the theorem has a clear reading, together with the conditions for a full period of TAOCP Theorem 3.2.1.2A: $c$ is prime to $m$, $a - 1$ is a multiple of every prime factor of $m$, and of $4$ when $4 \mid m$. Under these conditions the period is $m$ from every start, so $f$ is a permutation whose cycle through $x_0$ has $m$ elements, hence a single cycle. The chain is then irreducible and has the uniform distribution as its only stationary distribution. In the language of the book, a full period is the statement that the generator visits all residues equally often, and the third part of the theorem says that this is the only kind of randomness that the generator promises. A test such as the serial test of Section 3.3.2, which looks at pairs of consecutive values, sees at once that only $m$ of the $m^2$ pairs occur.

Lean: Theorem 3.2.1.2A has its sufficiency half in the project: the sequence is `TAOCP.S3_2_1_2.lcg`, its period `TAOCP.S3_2_1_2.lcgPeriod`, the three conditions are `TAOCP.S3_2_1_2.TheoremAConditions`, and `TAOCP.S3_2_1_2.lcgPeriod_eq_of_conditions` proves that under them the period is `m` for every start below `m`. The whole theorem, the converse included, is stated as the proposition `TAOCP.S3_2_1_2.theoremA` and is not yet proved. The project has nothing on the chain of the generator.

**Example P4.9.59 (the full cycle).** For $m = 16$, $a = 5$, $c = 3$: $c$ is prime to $16$, $a - 1 = 4$ is a multiple of $2$ and of $4$, so the conditions hold and the chain is irreducible with the uniform stationary distribution. The $16$ pairs $(x, 5x + 3 \bmod 16)$ are the only pairs of consecutive values.

**Example P4.9.60 (the family of stationary distributions).** For $m = 10$, $a = 3$, $c = 0$ the map is a permutation with $4$ cycles, so the stationary distributions are the distributions that are constant on the cycles: $\pi(0) = \alpha$, $\pi(5) = \beta$, $\pi(1) = \pi(3) = \pi(9) = \pi(7) = \gamma$, $\pi(2) = \pi(6) = \pi(8) = \pi(4) = \delta$ with $\alpha + \beta + 4 \gamma + 4 \delta = 1$. This is a family with three free parameters, and the uniform distribution is only one of them.

### Proof

The three results of the section have one thing in common: the structure of the algorithm settles a question about the chain at once. For the loop that waits for a run, the structure is that every toss either extends the run by one or erases it, and this makes the differences $h_j - h_{j+1}$ double, so that a linear system of order $k$ is solved by a geometric sum. For the allocator, the structure is that the matrix is a given table, and the work is to check the table and to solve a small system. For the generator, the structure is that a bijection has columns that add to $1$, and so stationarity reduces to a statement about cycles.

### Examples

**Example P4.9.61 (a loop with a restart).** A program draws a random bit and, if it is $1$, increments a counter; if it is $0$ it resets the counter to $0$, and it stops when the counter reaches $3$. Its state is the counter, and its expected number of draws is $14$, the value for $k = 3$ of Theorem P4.9.49. The conclusion for the programmer is that the expected cost of a restart rule that is as harsh as this one roughly doubles with each additional required success, since $2^{k+2} - 2$ is a little more than twice $2^{k+1} - 2$.

**Example P4.9.62 (a short period).** For $m = 12$, $a = 5$, $c = 0$ the map $x \mapsto 5x \bmod 12$ has eight cycles: $(0)$, $(1\ 5)$, $(2\ 10)$, $(3)$, $(4\ 8)$, $(6)$, $(7\ 11)$ and $(9)$. The conditions of Theorem 3.2.1.2A fail, since $c = 0$ is not prime to $12$, and from $x_0 = 1$ the generator has the period $2$.

### Exercises

1. [M15] A fair coin is tossed until it shows $4$ heads in a row. Find the expected number of tosses, and the expected number of further tosses after a run of $2$ heads.
2. [M22] A coin shows heads with probability $\frac13$. Find the expected number of tosses until $2$ heads in a row.
3. [M25] Change the allocator of two cells so that the probabilities are $\frac13$ for a request of one cell, $\frac13$ for a request of two cells and $\frac13$ for a release. Find the stationary distribution.
4. [10] Use the table for three cells to find the probability that the memory contains no block in the long run, and the probability that it holds exactly one block of two cells.
5. [M20] List the cycles of $x \mapsto (7x + 2) \bmod 12$. How many stationary distributions does the chain have?
6. [M25] Let $f$ be any map of a finite set $S$ to itself, not necessarily a permutation. Prove that every stationary distribution of $P_f$ is zero outside the points that lie on cycles of $f$, and that for each cycle the uniform distribution on it is stationary.
7. [M25] A generator uses a uniform random seed $x_0$ on $\{0, \dots, 15\}$ and the rule $x \mapsto (5x + 3) \bmod 16$. Find the exact probability that the pair $(X_0, X_1)$ has $X_1 = X_0 + 3$, and compare it with the probability for two independent uniform values.

### Lean

The project proves part of the theory of the linear congruential sequence of TAOCP Section 3.2.1.2 as functions on the naturals and has no probability on top of it, so the results of this section about the chain have no Lean statement. What it does have is the object of the chain: the map $x \mapsto (a x + c) \bmod m$ and the period, with the proof that the three conditions give the full period. That is the input that Theorem P4.9.58 needs to say that the chain is a single cycle. The rest, the transition matrix and the stationary distribution, would be statements about a function on `ZMod m`, with the uniform average of Section 9.4, and they are not yet stated. The loop for a run of heads and the allocator have no Lean definition either, since a Lean statement would first need a model of the random choices, which is the subject of Section 9.4.

### Notes and history

The question of the expected waiting time for a run of heads is classical and appears in many forms; the formula $2^{k+1} - 2$ is the case of equal tosses of the theory of patterns of Chapter 4. The model of the allocator is a small, solvable case in the spirit of the analysis of first fit in TAOCP Section 2.5, which asks the same questions of a memory that is much larger. The linear congruential generator is due to Lehmer (1949), and the theorem on the full period is due to Hull and Dobell (1962).
