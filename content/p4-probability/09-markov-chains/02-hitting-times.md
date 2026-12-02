---
title: Hitting times and random walks
sources: [MiUp17, SeFl13, Knu97]
reads_with: [MiUp17:7.1, MiUp17:7.2, MiUp17:7.4]
requires: [P2.1, P2.6, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Hitting times and random walks

### Statement

The cost of a randomized algorithm is usually a waiting time: the number of steps until the process reaches a state that means success. The stationary distribution of Section 9.1 describes where a chain is after a long time, but it does not say how long the long time is. A waiting time has a mean that a short linear system determines, and this section proves that the system has one solution and that the solution is the mean. The random walks on a path and on a cycle give closed forms, and the walk of a simple algorithm for two-literal clauses gives a bound on a cost that matters.

**Definition P4.9.26 (hitting time).** Let $X_0, X_1, \dots$ be a Markov chain on the finite set $S$ and let $A \subseteq S$ be non-empty. The hitting time of $A$ is $T_A$, the least $n \ge 0$ with $X_n \in A$. For a state $s$ write $\Pr_s$ for the chain started at $s$. The event $\{T_A > n\}$ says $X_0, \dots, X_n \notin A$, so it concerns a path of finite length, and its probability is $\Pr_s(T_A > n)$. The expected hitting time is
$$E_s[T_A] = \sum_{n \ge 0} \Pr_s(T_A > n) \in [0, \infty].$$

This is the tail sum of Theorem P4.3.30, carried over to a waiting time that has no upper bound. When $T_A$ is finite with probability $1$ the sum is the limit of the means of $\min(T_A, N)$ as $N \to \infty$, and when it is not, the sum is infinite and the mean is infinite, which is the right answer. Let $Q$ be the part of $P$ outside $A$, the table $Q(s,t) = P(s,t)$ for $s, t \notin A$. The paths that stay outside $A$ for $n$ steps have the weight of $Q^n$, so
$$\Pr_s(T_A > n) = \sum_{t \notin A} Q^n(s,t).$$

**Example P4.9.27 (idle and busy).** In the printer queue of Section 9.1 let $A = \{\text{busy}\}$. From idle, $\Pr(T_A > n) = (\frac34)^n$, since the queue must stay idle $n$ times in a row. Then $E_{\text{idle}}[T_A] = \sum_n (\frac34)^n = 4$, the mean of a geometric waiting time with success probability $\frac14$ (Theorem P4.3.32).

**Example P4.9.28 (waiting for three tails).** In the gap chain of Section 9.1 let $A = \{3\}$ and start at $0$. The chain reaches $3$ when three tails come in a row, so $T_A$ is the waiting time for the pattern $\mathsf{TTT}$. Its mean is $14$, as Corollary P4.4.89 gives for a pattern of three equal tosses and as the theorem below recomputes.

The mean of $T_A$ is a sum over all times, but each step can be handled by looking one step ahead: from a state outside $A$ the chain makes one step and then waits the hitting time from the new state. This gives equations, and the work is to show that they have only one solution.

**Theorem P4.9.29 (hitting times by a linear system).** Let $A \subseteq S$ be non-empty and suppose that from every state $s \notin A$ some state of $A$ can be reached, that is, $P^n(s,t) > 0$ for some $n$ and some $t \in A$. Then:

1. there are numbers $c > 0$ and $\rho = 1 - c < 1$ with $\Pr_s(T_A > n) \le \rho^{\lfloor n/m \rfloor}$ for every $s$ and $n$, where $m = |S|$; in particular $E_s[T_A] \le m/c < \infty$;
2. the matrix $I - Q$ is invertible and its inverse is $\sum_{n \ge 0} Q^n$;
3. the numbers $h(s) = E_s[T_A]$ are the only solution of
$$h(s) = 0 \ (s \in A), \qquad h(s) = 1 + \sum_{t} P(s,t) \, h(t) \ (s \notin A).$$

*Proof.* The idea is that if $A$ can always be reached within $m$ steps with some fixed positive probability, then the chance of still waiting after $jm$ steps shrinks like a geometric sequence. A shortest path from $s \notin A$ to $A$ visits distinct states, so it has fewer than $m$ steps, and it has positive probability. Let $c$ be the least of these probabilities over the finitely many $s \notin A$. Then $\Pr_s(T_A \le m) \ge c$ for every $s \notin A$. Put $a_n(s) = \Pr_s(T_A > n) = \sum_{t \notin A} Q^n(s,t)$. Since $Q^{n+m} = Q^n Q^m$,
$$a_{n+m}(s) = \sum_{t \notin A} Q^n(s,t) \, a_m(t) \le (1 - c) \, a_n(s).$$
So $a_{jm}(s) \le (1-c)^j$, and since $a_n(s)$ does not increase with $n$, $a_n(s) \le (1-c)^{\lfloor n/m \rfloor}$. Summing, $E_s[T_A] \le m \sum_j (1-c)^j = m/c$. This is part 1.

For part 2, part 1 says that every row sum of $Q^n$ tends to $0$, hence every entry of $Q^n$ does, and the series $N = \sum_n Q^n$ converges since its row sums are the numbers $E_s[T_A]$. By telescoping, $(I - Q) \sum_{n < M} Q^n = I - Q^M$, and letting $M \to \infty$ gives $(I - Q) N = I$. A square matrix with a right inverse is invertible, so $I - Q$ is invertible and $N$ is its inverse.

For part 3, the vector $h = N \mathbf{1}$ has $h(s) = \sum_t \sum_n Q^n(s,t) = \sum_n a_n(s) = E_s[T_A]$. Also $(I - Q) h = \mathbf{1}$, which says $h(s) = 1 + \sum_{t \notin A} Q(s,t) h(t)$ for $s \notin A$; this is the displayed equation because $h$ is $0$ on $A$. Conversely, a solution of the equations restricted to $S \setminus A$ satisfies $(I - Q) h = \mathbf{1}$, so $h = N \mathbf{1}$ is determined. $\square$

Lean: no statement in the project (not yet stated).

The entry $N(s,t)$ of the inverse has a meaning of its own: it is the expected number of visits to $t$ before $A$ is reached, starting from $s$, since $Q^n(s,t)$ is the probability of being at $t$ at time $n$ without having visited $A$. Its row sums are the expected hitting times.

**Example P4.9.30 (waiting for three tails, solved).** Let $A = \{3\}$ in the gap chain. The states $0, 1, 2$ give the equations $h_0 = 1 + \frac12 h_0 + \frac12 h_1$, $h_1 = 1 + \frac12 h_0 + \frac12 h_2$, $h_2 = 1 + \frac12 h_0 + \frac12 \cdot 0$. The last gives $h_2 = 1 + \frac12 h_0$, then the second gives $h_1 = \frac32 + \frac34 h_0$, and the first gives $\frac12 h_0 = 1 + \frac12 h_1 = \frac74 + \frac38 h_0$, so $h_0 = 14$. The same system for a run of $k$ tails gives $2^{k+1} - 2$, and for $k = 1, \dots, 6$ an exact solution gives $2, 6, 14, 30, 62, 126$.

**Example P4.9.31 (a chain that cannot reach $A$).** Take three states, $A = \{0\}$, a chain that stays at $0$ once it is there and moves from $1$ to $2$ and from $2$ to $1$ with probability $1$. The hypothesis fails, and the equations $h_1 = 1 + h_2$ and $h_2 = 1 + h_1$ have no solution, which fits with the fact that the waiting time is infinite.

The first place where the system is solved in closed form is the gambler's ruin of Section 9.1. The game ends with probability $1$ there, and the number of rounds is the hitting time of $\{0, N\}$.

**Theorem P4.9.32 (the length of the gambler's ruin).** In the gambler's ruin chain with $0 < p < 1$ and $q = 1 - p$, the expected number $D(i)$ of rounds from capital $i$ until $0$ or $N$ is reached is
$$D(i) = \begin{cases} i (N - i) & \text{if } p = q = \tfrac12, \\[1ex] \dfrac{i - N h(i)}{q - p} & \text{if } p \ne q, \end{cases}$$
where $h(i) = \frac{1 - r^i}{1 - r^N}$ and $r = q/p$.

*Proof.* From every $i$ the set $\{0, N\}$ can be reached, so by part 3 of Theorem P4.9.29 it is enough to check that the formulas satisfy $D(0) = D(N) = 0$ and $D(i) = 1 + p D(i+1) + q D(i-1)$ for $0 < i < N$. For $p = q = \frac12$ the boundary values are $0$. Expanding gives $(i-1)(N-i+1) + (i+1)(N-i-1) = 2 i (N - i) - 2$, so $1 + \frac12 (D(i-1) + D(i+1)) = 1 + i(N-i) - 1 = D(i)$. For $p \ne q$, $h(0) = 0$ and $h(N) = 1$ make $D(0) = D(N) = 0$. The linear function $i/(q-p)$ gives $1 + \frac{p(i+1) + q(i-1)}{q - p} = 1 + \frac{i + (p - q)}{q - p} = \frac{i}{q - p}$, and $h$ satisfies $h(i) = p h(i+1) + q h(i-1)$ by Theorem P4.9.21, so the term $-N h(i)/(q-p)$ satisfies the equation without the $1$. The sum satisfies the equation with the $1$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.33 (a fair game).** With capital $3$ and goal $10$, $D(3) = 3 \cdot 7 = 21$. A solution of the linear system of order $9$ in exact fractions gives $D(3) = 21$, as the formula says. Two players with the same capital $50$ play, on average, $2500$ rounds: the length is the product of the two capitals, not their sum, so doubling the stakes quadruples the game.

**Example P4.9.34 (an unfair game).** With $p = \frac35$, $N = 10$ and capital $5$, $q - p = -\frac15$, $r = \frac23$ and $h(5) = \frac{243}{275}$, so $D(5) = \frac{5 - 10 \cdot 243/275}{-1/5} = \frac{211}{11} \approx 19.2$. An exact solution of the system gives the same fraction. The game is shorter than the fair one with capital $5$, which has $D = 25$, because the bias pushes the gambler to the goal.

A walk that cannot be ruined, because one end of the path bounces back, has a similar answer, and so does the walk on a cycle.

**Theorem P4.9.35 (the walk on a path and on a cycle).**

1. On the states $0, \dots, N$ let $P(0,1) = 1$ and $P(i, i \pm 1) = \frac12$ for $0 < i < N$. With $A = \{N\}$, $E_i[T_A] = N^2 - i^2$.
2. On the states $0, 1, \dots, n-1$, taken modulo $n$, let $P(k, k \pm 1) = \frac12$. With $A = \{0\}$, $E_k[T_A] = k (n - k)$ for $0 \le k < n$.

*Proof.* Both chains reach $A$ from everywhere, so Theorem P4.9.29 applies and it is enough to check the equations. In part 1 put $h(i) = N^2 - i^2$. Then $h(N) = 0$. For $i = 0$, $1 + h(1) = 1 + N^2 - 1 = h(0)$. For $0 < i < N$, $\frac12 (h(i-1) + h(i+1)) = N^2 - \frac12 ((i-1)^2 + (i+1)^2) = N^2 - i^2 - 1$, which is $h(i) - 1$. In part 2 put $h(k) = k(n-k)$, for which $h(0) = h(n) = 0$. For $1 \le k \le n-1$ the neighbours of $k$ are $k - 1$ and $k + 1$, where $k+1 = n$ is the state $0$ when $k = n - 1$; since $h(n) = 0$ equals the value at state $0$, the computation of the fair gambler's ruin applies word for word, and $h(k) = 1 + \frac12 (h(k-1) + h(k+1))$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.36 (the path).** For $N = 5$ the walk that starts at $0$ needs $25$ steps on average to reach $5$, and from $3$ it needs $25 - 9 = 16$. The cost to reach the far end is quadratic in the length of the path, not linear, because the walk wanders back as often as it moves ahead.

**Example P4.9.37 (the cycle).** For $n = 8$ the walk from $3$ needs $3 \cdot 5 = 15$ steps to reach $0$. From the antipode $4$ it needs $16$, the worst case, and from a neighbour of $0$ it needs $7$. After leaving $0$ the walk is at a neighbour, so the expected time to come back to $0$ is $1 + 7 = 8 = n$, which equals $1/\pi(0)$ for the uniform stationary distribution $\pi$ of the cycle.

The path walk is the cost model of a well known algorithm. A formula in which every clause has two literals is satisfied by a search that corrects one clause at a time, and the search is a walk on a path in disguise.

**Definition P4.9.38 (the random walk for two-literal clauses).** A formula in $n$ Boolean variables is a list of clauses, each of two literals; a literal is a variable or its negation, and the two literals of a clause may be equal, which makes a unit clause. An assignment is a vector $x \in \{0,1\}^n$. The walk starts at an arbitrary assignment. While some clause is false, it chooses a false clause by a fixed rule that depends only on the current assignment, picks one of the two literals of the clause with probability $\frac12$ each, and flips the variable of that literal. It stops at the first assignment that satisfies all clauses. This is the Markov chain on $\{0,1\}^n$ in which the satisfying assignments are the set $A$, made absorbing.

**Example P4.9.39 (two variables).** Take the clauses $(x_1 \vee x_2)$, $(\neg x_1 \vee x_2)$, $(x_1 \vee \neg x_2)$, with the rule that the first false clause in this order is used. The only satisfying assignment is $x_1 = x_2 = 1$. The assignment $00$ falsifies the first clause and goes to $10$ or $01$ with probability $\frac12$ each. The assignment $10$ falsifies the second clause and goes to $00$ or $11$. The assignment $01$ falsifies the third clause and goes to $11$ or $00$.

**Example P4.9.40 (a chain of implications).** For $n = 4$ take the clauses $(x_1 \vee x_1)$, $(\neg x_1 \vee x_2)$, $(\neg x_2 \vee x_3)$, $(\neg x_3 \vee x_4)$ in this order. The only satisfying assignment is $1111$.

**Theorem P4.9.41 (the cost of the walk for two-literal clauses).** If the formula is satisfiable, then the expected number of flips of the walk is at most $n^2$, from every starting assignment.

*Proof.* Fix a satisfying assignment $a^*$. The plan is to compare the walk with the walk on a path: the number $k(x)$ of variables on which $x$ and $a^*$ agree moves up with probability at least $\frac12$, and the function $n^2 - k^2$ of the path walk is large enough to bound the time.

Let $g(x) = n^2 - k(x)^2 \ge 0$. Take an assignment $x$ that is not satisfying, so $k(x) < n$, and let $u$ be the false clause chosen at $x$. The assignment $a^*$ satisfies $u$ and $x$ does not, so some literal of $u$ is true under $a^*$ and false under $x$, and the variable of that literal has different values in $x$ and $a^*$. The walk picks that literal with probability at least $\frac12$, and flipping the variable raises $k$ by $1$. Any other flip lowers $k$ by $1$. Write $k = k(x)$ and let $p_x \ge \frac12$ be the probability that $k$ goes up. If $k = 0$ every variable disagrees, so $p_x = 1$, and the next value of $g$ is $g(1) = n^2 - 1 = g(x) - 1$. If $k \ge 1$, the mean of $g$ after one step is $p_x g(k+1) + (1 - p_x) g(k-1)$, where $g$ is now read as a function of $k$. Since $g(k+1) \le g(k-1)$ and $p_x \ge \frac12$, this is at most $\frac12 (g(k+1) + g(k-1)) = n^2 - k^2 - 1 = g(x) - 1$. In both cases, because $g \ge 0$ also at the satisfying assignments,
$$g(x) \ge 1 + \sum_y P(x,y) \, g(y) \ge 1 + \sum_{y \notin A} Q(x,y) \, g(y) \quad (x \notin A).$$
Repeat the inequality $M$ times: $g \ge \sum_{j < M} Q^j \mathbf{1} + Q^M g \ge \sum_{j < M} Q^j \mathbf{1}$, because $Q^M g \ge 0$. The right side tends to $E_x[T_A]$ as $M \to \infty$ by part 2 of Theorem P4.9.29. The hypothesis of that theorem holds because from every $x \notin A$ the walk can flip, one after another, variables that disagree with $a^*$, which has positive probability, and it reaches $a^*$ or an earlier satisfying assignment. So $E_x[T_A] \le g(x) \le n^2$. $\square$

Lean: no statement in the project (not yet stated).

**Example P4.9.42 (two variables, solved).** With the first clause rule, let $h_{00}, h_{10}, h_{01}$ be the expected times. Then $h_{10} = 1 + \frac12 h_{00}$, $h_{01} = 1 + \frac12 h_{00}$ and $h_{00} = 1 + \frac12 h_{10} + \frac12 h_{01}$. So $h_{00} = 1 + h_{10} = 2 + \frac12 h_{00}$, and $h_{00} = 4 = n^2$, $h_{10} = h_{01} = 3$. The bound is reached.

**Example P4.9.43 (a chain of implications, solved).** The system for the $15$ assignments that falsify the formula, solved in exact fractions, gives the largest expected time $16 = n^2$ at the assignment $0000$ and $15$ at $1000$. So the bound $n^2$ cannot be improved in general, and the quadratic cost of the path walk is real.

### Proof

Theorem P4.9.29 is the one proof that all the results of the section use. Its core is that the waiting time has a geometric tail, which makes $\sum Q^n$ converge, and that a convergent series for $(I - Q)^{-1}$ turns the linear system into a statement with one solution. After that, every closed form of the section is checked by substitution, which is cheap, and the uniqueness gives the right to call the checked function the mean. The theorem on two-literal clauses uses the same tool in the other direction: the function $g$ is not the solution but a function that is at least as large as the right side of the equation, and iteration of the inequality bounds the series for the mean from above.

### Examples

**Example P4.9.44 (restarting the walk).** For the two-literal walk, Markov's inequality (Theorem P4.3.56) with the mean at most $n^2$ gives $\Pr_x(T_A \ge 2 n^2) \le \frac12$ for every starting $x$. For $n = 10$, the probability that the walk has not found a solution after $200$ flips is at most $\frac12$, and if it is restarted from its current state, which Theorem P4.9.41 allows because its bound holds from every state, the probability of failing after $200 j$ flips is at most $2^{-j}$.

**Example P4.9.45 (expected visits).** For the fair gambler's ruin with $N = 4$ the matrix $Q$ on the states $1, 2, 3$ has $\frac12$ in the entries next to the diagonal, and $(I - Q)^{-1}$ has the rows $\left(\frac32, 1, \frac12\right)$, $(1, 2, 1)$, $\left(\frac12, 1, \frac32\right)$. From capital $2$ the game visits state $2$ twice on average, including the first visit, and visits $1$ and $3$ once each. The row sum $4 = 2 \cdot 2$ is $D(2)$.

### Exercises

1. [10] A fair game starts with capital $2$ and ends at $0$ or $6$. Find the expected number of rounds.
2. [M22] For $p = \frac25$, $N = 6$ and capital $3$, find $D(3)$ as a fraction by the formula and by solving the linear system.
3. [M25] The walk on a cycle of $n = 12$ states moves to each neighbour with probability $\frac12$. Find the expected time to go from $0$ to $6$, and the expected time to return to $0$ after leaving it.
4. [M22] On the path $0, \dots, 10$ with a reflecting end at $0$, find the expected time from $4$ to $10$. If the walk instead stays at its place with probability $\frac12$ and moves to each neighbour with probability $\frac14$ (at $0$ it stays with probability $\frac12$ and moves to $1$ with probability $\frac12$), show that the time from $0$ to $N$ is $2N^2$.
5. [M20] For the formula $(x_1 \vee x_2)$, $(\neg x_1 \vee x_2)$, $(x_1 \vee \neg x_2)$, use the rule that the first false clause is used and solve the system for each assignment. Check the answer against the bound $n^2$.
6. [M25] For the walk of two-literal clauses on a satisfiable formula with $n = 20$ variables, how many flips guarantee that the failure probability is below $10^{-6}$, if the walk is restarted after each block of $2n^2$ flips?
7. [M20] Show that if some state $s \notin A$ cannot reach $A$, the matrix $I - Q$ is singular, and so the system of Theorem P4.9.29 has no unique solution.
8. [M22] Find $(I - Q)^{-1}$ for the fair gambler's ruin with $N = 5$ and verify that the row sums are $i (5 - i)$.
9. [M25] For the idle and busy chain, find the mean number of steps needed to come back to each state, starting from it, and compare with $1/\pi(s)$.

### Lean

The project has no theory of hitting times, and none of the statements of this section has a Lean statement in it. Mathlib has no finite theory of Markov chains either, but it has the tools that the proofs use for a function on a finite type: the geometric series, matrix powers, and the sum over a finite type. The statements above are of the type that Section 9.4 calls the finite form, with exact fractions, which a program can verify by solving the linear system on a small example, as the examples of this section do.

### Notes and history

The walk for two-literal clauses is due to Papadimitriou (1991), and the bound $n^2$ for the mean is the argument of this section. The closed forms for the gambler's ruin are classical. That the expected return time to a state is the reciprocal of its stationary probability is a theorem of Kac for irreducible chains. The order follows `MiUp17` Sections 7.1, 7.2 and 7.4, with different examples. The same linear system is used in Section 9.3 for the waiting time of an algorithm.
