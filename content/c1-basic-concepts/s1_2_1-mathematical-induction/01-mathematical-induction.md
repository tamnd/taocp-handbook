---
title: Proof by induction and proofs of algorithms
follows: "1.2.1"
nodes: [1.2.1-thm-induction, TADCCDXQPR, TAV92J4EQX, TAY3BR964P, TAH47VRQWJ, TA3K7PC743, TA93Q8DJED, TAE9RB7VFA, 1.2.1-thm-assertions, 1.2.1-thm-well-order, TAJS0SHNZM, TAEDPXG0VB]
sources: []
reads_with: []
requires: [P1, P7, C1.1.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Proof by induction and proofs of algorithms

### Overview

Section 1.2.1 of TAOCP states the principle of proof by induction in the form where the step from $n$ to $n + 1$ may use all the cases $1, \ldots, n$, and proves two facts with it: the sum of the first $n$ odd numbers is $n^2$, and the Fibonacci number $F_n$ is at most $\phi^{n-1}$. It writes induction as an algorithm, Algorithm 1.2.1I, and shows with the numbers of partitions that a pattern in small cases is not a proof. Then the section turns to algorithms. It extends Euclid's algorithm of Section 1.1 so that it also finds integers $a$ and $b$ with $am + bn = \gcd(m, n)$, and proves this Algorithm 1.2.1E by an invariant. The proof becomes a general method: put an assertion on each arrow of a flow chart and check each box. Two things complete the picture. A proof of the assertions does not prove that the algorithm stops, and the principle of induction is the same as the fact that each nonempty set of positive integers has a least member. The reader needs Section 1.1, Algorithm 1.1E and the idea of a computational method.

### The ideas

To prove a statement $P(n)$ for all positive integers $n$ one cannot check infinitely many cases, but one can give two proofs. Prove $P(1)$, and prove that $P(1), \ldots, P(n)$ together give $P(n + 1)$. Then $P(1)$ gives $P(2)$, these two give $P(3)$, and so on, so that each single case has a proof of finite length. The second part may use all the earlier cases, not only $P(n)$: the Fibonacci bound below needs two earlier cases, and many proofs in the book need more.

A guess is not a proof. In the sciences "induction" means a general rule found from many cases; in mathematics a rule that holds for $n = 1, \ldots, 6$ can fail at $n = 7$, and the numbers of partitions show it (Example C1.1.2.1.7 below). Here "induction" always means proof by induction.

The same idea proves algorithms correct. To show that an algorithm gives the right answer, find a relation among its variables that is true at the start and that each step keeps true. Then it is true after any number of steps, by induction on the number of steps, and at the end the relation together with the stop condition gives the answer. For the extended Euclid algorithm the relations are two linear equations: each of the two current numbers is a combination of $m$ and $n$ with integer coefficients, and the algorithm keeps the coefficients up to date.

To make this a method for any algorithm, write a property of the state on each arrow of the flow chart. If the property on the first arrow holds for each input, and each box turns a true property on an arrow in into a true property on the arrow out, then each property holds in each run. The hard part is to find the right properties; once they are found, the proof is a list of small checks, one for each box.

The assertions say what is true if the run comes to a given arrow, and they do not say that it comes to the end. Algorithm 1.2.1E with real numbers in place of integers keeps all its linear invariants and can run for ever. A proof that an algorithm stops needs a quantity that gets smaller at each step in a set with no infinite decreasing sequence, such as the nonnegative integers.

The chapter also proves the principle of induction from the well-ordering of the positive integers, and the well-ordering from induction, to show that the two are the same axiom. The book takes induction as the axiom and does not give the first proof. The proof of Algorithm 1.2.1E here uses the invariant of eq. 1.2.1(6) and a separate proof of termination, where the book also gives a second proof by induction on $n$.

### Definitions, results and proofs

The principle comes first, since everything else rests on it.

**Theorem C1.1.2.1.1 (the principle of induction, TAOCP Section 1.2.1).** Let $P(n)$ be a statement for each positive integer $n$. Suppose that (a) $P(1)$ is true, and (b) for each $n \ge 1$, if $P(1), P(2), \ldots, P(n)$ are all true, then $P(n + 1)$ is true. Then $P(n)$ is true for each positive integer $n$.

Node: 1.2.1-thm-induction · Lean: not yet stated

Part (a) is the base and part (b) is the step. In the simple form of induction the step uses only $P(n)$; the form here, often called strong induction, lets it use all the earlier cases. The two forms prove the same statements, for the strong form follows from the simple one applied to the statement $Q(n)$ = "$P(1), \ldots, P(n)$ are all true". The book uses induction on $n \ge 0$ as often as on $n \ge 1$, and the only change is to start the base at $0$ (exercise 1.2.1-1 is about this). Lean has the simple form as the recursor on the natural numbers and the strong form as `Nat.strong_induction_on` of Mathlib.

The strong form is needed when the step reaches back a long way. Each positive integer is a sum of distinct powers of $2$; let $P(n)$ be this statement. $P(1)$ is true, since $1 = 2^0$. For the step, let $n \ge 1$, suppose that $P(1), \ldots, P(n)$ are true, and let $2^j$ be the largest power of $2$ with $2^j \le n + 1$. If $n + 1 = 2^j$, then $P(n + 1)$ is true. If not, then $1 \le n + 1 - 2^j < 2^j$, since $n + 1 < 2^{j+1}$. By $P(n + 1 - 2^j)$, the number $n + 1 - 2^j$ is a sum of distinct powers of $2$, and each of them is less than $2^j$. Add $2^j$ to get $n + 1$. For $n + 1 = 13$ the largest power is $8$, the case $13 - 8 = 5$ gives $5 = 4 + 1$, and so $13 = 8 + 4 + 1$. The step from $12$ to $13$ uses $P(5)$ and not $P(12)$, and that is what the strong form allows; a proof by the simple form exists too, but it would have to say how adding $1$ carries through the powers of $2$.

The proof of the principle itself is an argument about a least counterexample, and it uses the well-ordering of the positive integers (Theorem C1.1.2.1.12 below).

*Proof.* Suppose that $P(n)$ is false for some $n$, and let $S$ be the set of the positive integers $n$ for which $P(n)$ is false. Then $S$ is not empty, so it has a least member $n_0$. By (a), $n_0 \ne 1$, so $n_0 \ge 2$. Each of $1, \ldots, n_0 - 1$ is less than $n_0$, so it is not in $S$, and $P(1), \ldots, P(n_0 - 1)$ are true. By (b) with $n = n_0 - 1$, $P(n_0)$ is true, which contradicts $n_0 \in S$. So $S$ is empty, and $P(n)$ is true for each $n$. $\square$

Now for a first use. The sums of the first few odd numbers invite a guess.

**Example C1.1.2.1.2 (the first sums of odd numbers, TAOCP eq. 1.2.1(1)).** The sums of the first few odd numbers are squares:

$$1 = 1^2, \quad 1 + 3 = 4 = 2^2, \quad 1 + 3 + 5 = 9 = 3^2, \quad 1 + 3 + 5 + 7 = 16 = 4^2, \quad 1 + 3 + 5 + 7 + 9 = 25 = 5^2.$$

Node: TADCCDXQPR · Lean: not yet stated

The next one is $25 + 11 = 36 = 6^2$. Each line is a fact that a person can check, and together the five lines suggest the rule of eq. 1.2.1(2), but they do not prove it. Proof is the job of the next theorem.

**Theorem C1.1.2.1.3 (the sum of the odd numbers, TAOCP eq. 1.2.1(2)).** For each positive integer $n$,

$$1 + 3 + 5 + \cdots + (2n - 1) = \sum_{k=1}^{n} (2k - 1) = n^2.$$

Node: TAV92J4EQX · Lean: not yet stated

A picture suggests why. An $n \times n$ square of cells is a $1 \times 1$ square with $n - 1$ L-shaped layers around it, and the layer that turns the $(k-1) \times (k-1)$ square into the $k \times k$ square has $2k - 1$ cells. The picture is a proof only if it is drawn for each $n$, and that is what the induction does. This is the first example of the simple form, where the step uses only $P(n)$. For $n = 7$ the sum is $1 + 3 + 5 + 7 + 9 + 11 + 13 = 49 = 7^2$, and for $n = 10$ the last term is $19$ and the sum is $100$.

*Proof.* Let $P(n)$ be the statement. For $n = 1$, the sum is $1 = 1^2$. Suppose $P(n)$ for some $n \ge 1$. The sum of the first $n + 1$ odd numbers is the sum of the first $n$, plus $2(n + 1) - 1 = 2n + 1$. By $P(n)$ this is $n^2 + 2n + 1 = (n + 1)^2$, which is $P(n + 1)$. By the principle of induction, $P(n)$ is true for each $n \ge 1$. $\square$

There is a second proof that avoids induction on the number of terms. Write the sum $S$ forwards and backwards and add the two. The term $2k - 1$ meets the term $2(n + 1 - k) - 1$, and the sum of the two is $2n$. There are $n$ such pairs, so $2S = n \cdot 2n$ and $S = n^2$. Induction is still hidden here, since the rule that lets a finite sum be written in a different order is itself proved by induction (Section 1.2.3).

The next theorem needs the strong form, because each Fibonacci number depends on two earlier ones.

**Theorem C1.1.2.1.4 (an upper bound of the Fibonacci numbers, TAOCP eq. 1.2.1(3)).** Let $F_0 = 0$, $F_1 = 1$ and $F_{n+1} = F_n + F_{n-1}$ for $n \ge 1$, and let $\phi = (1 + \sqrt5)/2$. Then

$$F_n \le \phi^{n-1} \qquad \text{for each integer } n \ge 1.$$

Node: TAY3BR964P · Lean: not yet stated

The Fibonacci numbers grow, but not faster than the powers of the golden ratio $\phi \approx 1.618$. This bound is the first of many facts of the book about $F_n$ and $\phi$: Section 1.2.8 proves the exact formula $F_n = (\phi^n - \hat\phi^n)/\sqrt5$, and Section 4.5.3 uses the bound to find the worst case of Euclid's algorithm. The values for $n = 1, \ldots, 10$, with $\phi^{n-1}$ to three decimals, are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $F_n$ | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 |
| $\phi^{n-1}$ | 1 | 1.618 | 2.618 | 4.236 | 6.854 | 11.090 | 17.944 | 29.034 | 46.979 | 76.013 |

The bound is an equality only at $n = 1$, and the ratio $F_n/\phi^{n-1}$ tends to $\phi/\sqrt5 \approx 0.724$, so the bound is off by a constant factor and not by a growing one.

The proof adds two inequalities, and the golden-ratio equation turns the sum back into a power of $\phi$.

*Proof.* Let $P(n)$ be the statement $F_n \le \phi^{n-1}$. For $n = 1$: $F_1 = 1 = \phi^0$. For the step, let $n \ge 1$ and suppose that $P(1), \ldots, P(n)$ are true. If $n = 1$, then $P(n + 1)$ is $F_2 = 1 \le \phi$, which is true since $\phi > 1$. If $n \ge 2$, then $P(n - 1)$ and $P(n)$ give the bound $F_{n+1} \le \phi^{n-2}(1 + \phi)$ of eq. 1.2.1(4), and $1 + \phi = \phi^2$ by eq. 1.2.1(5). So $F_{n+1} \le \phi^{n-2}\phi^2 = \phi^n$, which is $P(n + 1)$. By the principle of induction, $P(n)$ holds for each $n \ge 1$. $\square$

The two items used in the step have statements of their own. First the inequality.

**Theorem C1.1.2.1.5 (the step of the Fibonacci bound, TAOCP eq. 1.2.1(4)).** Let $n \ge 2$. If $F_{n-1} \le \phi^{n-2}$ and $F_n \le \phi^{n-1}$, then

$$F_{n+1} = F_{n-1} + F_n \le \phi^{n-2} + \phi^{n-1} = \phi^{n-2}(1 + \phi).$$

Node: TAH47VRQWJ · Lean: not yet stated

This is the core of the step in the proof of eq. 1.2.1(3). It uses two earlier cases, which is why the base needs the two cases $n = 1$ and $n = 2$: the case $n = 1$ alone would send the step from $1$ to $2$ through $F_0 \le \phi^{-1}$, which is true but is not part of the statement. For $n = 5$ the hypotheses are $F_4 = 3 \le \phi^3 \approx 4.236$ and $F_5 = 5 \le \phi^4 \approx 6.854$, so $F_6 = 8 \le 4.236 + 6.854 = 11.090$, and indeed $\phi^3(1 + \phi) \approx 4.236 \times 2.618 \approx 11.090$.

*Proof.* The equation $F_{n+1} = F_{n-1} + F_n$ is the rule of the sequence. Add the two given inequalities to get $F_{n-1} + F_n \le \phi^{n-2} + \phi^{n-1}$. The last equation is the distributive law, $\phi^{n-2} + \phi^{n-1} = \phi^{n-2} \cdot 1 + \phi^{n-2} \cdot \phi$. $\square$

The step ends by recognising $1 + \phi$ as $\phi^2$, which is the defining equation of the golden ratio.

**Theorem C1.1.2.1.6 (the equation of the golden ratio, TAOCP eq. 1.2.1(5)).** The number $\phi = (1 + \sqrt5)/2$ satisfies

$$\phi^2 = \phi + 1.$$

Node: TA3K7PC743 · Lean: not yet stated

The golden ratio is the positive root of $x^2 = x + 1$, and the other root is $\hat\phi = (1 - \sqrt5)/2 \approx -0.618$. The equation is the reason why powers of $\phi$ behave like Fibonacci numbers: multiply it by $\phi^{n-1}$ to get $\phi^{n+1} = \phi^n + \phi^{n-1}$, the rule of the Fibonacci sequence. Numerically, with $\phi \approx 1.6180340$, $\phi^2 \approx 2.6180340$ and $\phi + 1 \approx 2.6180340$; dividing the equation by $\phi$ gives $1/\phi = \phi - 1 \approx 0.6180340$. In Mathlib the number is `Real.goldenRatio` and the equation is `Real.goldenRatio_sq`.

*Proof.* $\phi^2 = (1 + 2\sqrt5 + 5)/4 = (6 + 2\sqrt5)/4 = (3 + \sqrt5)/2 = 1 + (1 + \sqrt5)/2 = 1 + \phi$. $\square$

Before the algorithms, one more warning about guesses. The small cases of a count can look like a famous sequence, and then fail.

**Example C1.1.2.1.7 (the numbers of partitions, TAOCP Section 1.2.1).** Let $p(n)$ be the number of ways to write $n$ as a sum of positive integers when the order of the terms does not count. The first values are

$$p(1) = 1, \quad p(2) = 2, \quad p(3) = 3, \quad p(4) = 5, \quad p(5) = 7, \quad p(6) = 11, \quad p(7) = 15.$$

The values $p(2), \ldots, p(6)$ are the first five primes, $2, 3, 5, 7, 11$, so a guess from these cases is "$p(n + 1)$ is the $n$-th prime". The value $p(7)$ breaks the guess: $15 = 3 \cdot 5$ is not prime, and the sixth prime is $13$. To check $p(6) = 11$, here are the partitions of $6$:

$$6,\ 5{+}1,\ 4{+}2,\ 4{+}1{+}1,\ 3{+}3,\ 3{+}2{+}1,\ 3{+}1{+}1{+}1,\ 2{+}2{+}2,\ 2{+}2{+}1{+}1,\ 2{+}1{+}1{+}1{+}1,\ 1{+}1{+}1{+}1{+}1{+}1.$$

Five correct cases make a good guess and a reason to look for a proof, but only a proof for all $n$, by induction or another method, makes the guess a theorem. Section 7.2.1.4 of the book lists all the partitions of $n$ and has much more on $p(n)$.

With induction in hand, the section turns to algorithms. The extended Euclid algorithm is the first case, and its proof rests on two equations.

**Theorem C1.1.2.1.8 (the two invariants of the extended Euclid algorithm, TAOCP eq. 1.2.1(6)).** In Algorithm 1.2.1E (in the part Algorithms and programs below), each time a pass of the loop starts,

$$x m + y n = u, \qquad s m + t n = v.$$

Node: TA93Q8DJED · Lean: `TAOCP.S1_2_1.Eq6`

The algorithm keeps two numbers $u$ and $v$, the pair of Euclid's algorithm: they start as $m$ and $n$, and each pass replaces $(u, v)$ by $(v, u \bmod v)$. With each of them it keeps two integer coefficients that write it as a combination of $m$ and $n$. At the end $v = \gcd(m, n)$, and the coefficients $s$ and $t$ of $v$ are the integers $a$ and $b$ that the algorithm must find. In the notation of the book $u$ and $v$ are $c$ and $d$, $(x, y)$ is $(a', b')$ and $(s, t)$ is $(a, b)$, so the two equations are eq. 1.2.1(6). In the worked run on $m = 99$, $n = 78$ below, at the start of the third pass, $(u, x, y) = (21, 1, -1)$ and $(v, s, t) = (15, -3, 4)$. The first invariant reads $1 \cdot 99 - 1 \cdot 78 = 21$, and the second reads $-3 \cdot 99 + 4 \cdot 78 = -297 + 312 = 15$.

The proof is an induction on the number of passes, and the step is a one-line computation, because the update is linear.

*Proof.* At the start of the first pass, $(u, x, y) = (m, 1, 0)$ and $(v, s, t) = (n, 0, 1)$, so the equations are $1 \cdot m + 0 \cdot n = m$ and $0 \cdot m + 1 \cdot n = n$, which are true. Suppose the equations hold at the start of a pass that does not return, with $q = \lfloor u/v \rfloor$ and $r = u - qv$. The pass sets the new $(u, x, y)$ to the old $(v, s, t)$, so the new first equation is the old second equation. It sets the new $(v, s, t)$ to $(r, x - qs, y - qt)$, and

$$(x - qs)m + (y - qt)n = (xm + yn) - q(sm + tn) = u - qv = r.$$

So both equations hold at the start of the next pass. $\square$

This proof is exercise 1.2.1-6, written in the notation of this chapter. It uses only that $q$ is an integer and never that $r$ is a remainder, a fact that matters in Example C1.1.2.1.11 below.

The two equations are one of several assertions needed for the whole proof, so a general language for assertions comes next.

**Definition C1.1.2.1.9 (the condition on a box of a flow chart, TAOCP eq. 1.2.1(7)).** Let a flow chart have an assertion $A_e$, a property of the state, on each arrow $e$. A box of the flow chart *satisfies the condition* when, for each arrow $e$ into the box and each state $\sigma$ for which $A_e$ is true, the box, run on $\sigma$, gives a state $\sigma'$ and leaves along an arrow $e'$ for which $A_{e'}(\sigma')$ is true.

Node: TAE9RB7VFA · Lean: not yet stated

The condition is local: it concerns one box and its arrows, not the whole run, so it can be checked one box at a time by algebra on the operation of the box. The arrows out of a test box have different assertions, and the condition asks for the assertion of the arrow that the test takes. A box with two arrows in has two checks, or one check with the weaker of the two assertions.

As an example, take the division box of Algorithm 1.2.1E, which sets $q \gets \lfloor u/v \rfloor$ and $r \gets u \bmod v$. Let the assertion into it be "the invariants of eq. 1.2.1(6) hold, $u \ge 1$, $v \ge 1$ and $\gcd(u, v) = \gcd(m, n)$", and let the assertion out of it be the same, plus "$u = qv + r$ and $0 \le r < v$". The box changes only $q$ and $r$, so the first part stays true. Since $v \ge 1$, the division is defined and gives $u = qv + r$ with $0 \le r < v$, so the box satisfies the condition. The part $v \ge 1$ of the assertion in cannot be dropped: without it the division by $v$ has no meaning.

The checks can now be assembled into a theorem that holds for every flow chart.

**Theorem C1.1.2.1.10 (the method of assertions, TAOCP Section 1.2.1).** Let a flow chart have an assertion on each arrow. Suppose that the assertion on the arrow from the start is true for each input, and that each box satisfies the condition of eq. 1.2.1(7). Then in each run, each time the run goes along an arrow, the assertion on that arrow is true of the state at that time.

Node: 1.2.1-thm-assertions · Lean: not yet stated

This reduces a statement about all runs, which can be long, to one check for each box, which is short. The assertion on the arrow into the stop box gives the correctness: if it says "the output is the right answer", then the algorithm is correct whenever it stops. The theorem says nothing about the stop itself (see Example C1.1.2.1.11). The method is due to R. W. Floyd (see the notes), and it is the base of the logic of programs that P7 teaches.

For Algorithm 1.2.1E the flow chart has an initial box, a division box, a test and an update box. Let $J$ be the assertion "$xm + yn = u$, $sm + tn = v$, $u \ge 1$, $v \ge 1$ and $\gcd(u, v) = \gcd(m, n)$". Put these assertions on the arrows:

1. start to the initial box: $m \ge 1$ and $n \ge 1$;
2. the initial box to the division box, and the update box to the division box: $J$;
3. the division box to the test: $J$, $u = qv + r$ and $0 \le r < v$;
4. the test to the stop, when $r = 0$: $J$ and $v$ divides $u$;
5. the test to the update box, when $r > 0$: $J$, $u = qv + r$ and $0 < r < v$;
6. the stop: $v = \gcd(m, n)$ and $sm + tn = v$.

The boxes check as follows. The initial box sets $(u, x, y) = (m, 1, 0)$ and $(v, s, t) = (n, 0, 1)$, and then $J$ holds by the base of the proof of eq. 1.2.1(6). The division box is the example of eq. 1.2.1(7). The test with $r = 0$ gives $u = qv$, so $v$ divides $u$; with $r > 0$ it gives assertion 5. The update box gives $J$ for the new values by the step of the proof of eq. 1.2.1(6), by $r \ge 1$, and by the lemma $\gcd(u, v) = \gcd(v, r)$ of Algorithm 1.1E. At the stop, $v$ divides $u$, so $\gcd(u, v) = v$, and $J$ gives $v = \gcd(m, n)$ and $sm + tn = v$. By the theorem, assertion 6 is true each time the run stops.

The theorem is again an induction, now over the arrows of one run.

*Proof.* Number the arrows of a run $e_1, e_2, e_3, \ldots$ in the order in which the run goes along them, and let $\sigma_i$ be the state when it goes along $e_i$. Let $P(i)$ be the statement "$A_{e_i}(\sigma_i)$ is true". The arrow $e_1$ is the arrow from the start, and its assertion is true for each input, so $P(1)$ is true. Suppose $P(i)$. The run goes from $e_i$ into a box, the box runs on $\sigma_i$, and the run leaves along $e_{i+1}$ with the state $\sigma_{i+1}$. Since the box satisfies the condition of eq. 1.2.1(7) and $A_{e_i}(\sigma_i)$ is true, $A_{e_{i+1}}(\sigma_{i+1})$ is true. This is $P(i + 1)$. By induction, $P(i)$ is true for each $i$ for which the run has an $i$-th arrow. $\square$

The theorem proves what is true if the run stops. The next example shows that this "if" cannot be removed.

**Example C1.1.2.1.11 (a run that keeps its assertions and never stops, TAOCP Section 1.2.1).** The steps of Algorithm 1.2.1E make sense when $m$ and $n$ are positive real numbers and $q = \lfloor u/v \rfloor$ is still an integer. Take $m = \phi = (1 + \sqrt5)/2$ and $n = 1$. Since $u/v = \phi$ at each pass, $q = 1$ at each pass, and the remainders are the powers $\phi^{-1}, \phi^{-2}, \phi^{-3}, \ldots$:

| Pass | $u$ | $v$ | $q$ | $r = u - qv$ | new $(v, s, t)$ |
|---|---|---|---|---|---|
| 1 | $\phi$ | $1$ | 1 | $\phi - 1 = \phi^{-1} \approx 0.618$ | $(\phi^{-1}, 1, -1)$ |
| 2 | $1$ | $\phi^{-1}$ | 1 | $1 - \phi^{-1} = \phi^{-2} \approx 0.382$ | $(\phi^{-2}, -1, 2)$ |
| 3 | $\phi^{-1}$ | $\phi^{-2}$ | 1 | $\phi^{-3} \approx 0.236$ | $(\phi^{-3}, 2, -3)$ |
| 4 | $\phi^{-2}$ | $\phi^{-3}$ | 1 | $\phi^{-4} \approx 0.146$ | $(\phi^{-4}, -3, 5)$ |

Each step uses $\phi^{-k+1} - \phi^{-k} = \phi^{-k}(\phi - 1) = \phi^{-k-1}$, which is eq. 1.2.1(5) divided by $\phi$ and multiplied by $\phi^{-k}$. The remainder is never $0$, so the run never stops. Yet the proof of eq. 1.2.1(6) holds word for word, since it uses only that $q$ is an integer: for example $2\phi - 3 \approx 0.236 = \phi^{-3}$, and the coefficients after pass $k$ are $s = (-1)^{k+1}F_k$ and $t = (-1)^k F_{k+1}$. So the invariants hold at each pass of a run that does not stop. A proof of assertions proves that the answer is right if the algorithm stops, and the stop needs its own proof. For integers the stop comes from the fact that $v$ is a positive integer that gets smaller at each pass; here $v$ is a positive real number that gets smaller at each pass, and the positive real numbers have no least member. The book gives a case of the same kind with numbers $u + v\sqrt2$, and exercise 1.2.1-12 asks for the details of that case.

That last sentence leads to the principle behind every proof of termination, which is also the principle behind induction itself.

**Theorem C1.1.2.1.12 (the well-ordering of the positive integers, TAOCP Section 1.2.1).** Each nonempty set of positive integers has a least member.

Node: 1.2.1-thm-well-order · Lean: not yet stated

The book takes as an axiom of the positive integers that each of them is $1$ or is reached from $1$ by adding $1$ again and again, which is the principle of induction, and it names the well-ordering as an equivalent form. The proof below gets the well-ordering from the principle of induction, and the proof of the principle above gets the principle from the well-ordering, so the two are indeed equivalent. Well-ordering is the tool for termination: if each step of an algorithm makes a positive integer smaller, the values form a set with a least member, and the run cannot go on for ever. In Lean the least member is `Nat.find`, with `Nat.find_spec` (it is in the set) and `Nat.find_min'` (it is at most each member).

Here is a use that connects with the extended Euclid algorithm. Let $S$ be the set of the positive values of $99a + 78b$ for integers $a$ and $b$. It is not empty ($99 \in S$), so it has a least member. The extended Euclid run below gives $-11 \cdot 99 + 14 \cdot 78 = 3$, so the least member is at most $3$. Each value $99a + 78b$ is a multiple of $3 = \gcd(99, 78)$, so no positive value is less than $3$, and the least member of $S$ is $3$. The same argument for any $m$ and $n$ shows that the least positive value of $am + bn$ is $\gcd(m, n)$.

The proof argues by contradiction, and it shows that a set with no least member is empty, by induction on the numbers that it cannot contain.

*Proof.* Let $S$ be a set of positive integers with no least member. Let $P(n)$ be the statement "none of $1, \ldots, n$ is in $S$". $P(1)$ is true: if $1 \in S$, then $1$ is the least member of $S$, since no positive integer is less than $1$. Suppose $P(n)$. If $n + 1 \in S$, then $n + 1$ is the least member of $S$, since no smaller positive integer is in $S$ by $P(n)$. So $n + 1 \notin S$, and $P(n + 1)$ is true. By induction, $P(n)$ is true for each $n$, so no positive integer is in $S$, and $S$ is empty. So each nonempty set of positive integers has a least member. $\square$

### Algorithms and programs

Induction can itself be written as a procedure, and doing so shows what the principle promises and what it does not.

**Algorithm C1.1.2.1.13 (induction as a procedure, TAOCP Algorithm 1.2.1I).** The input is a positive integer $n$, a proof of $P(1)$, and a method that turns proofs of $P(1), \ldots, P(k)$ into a proof of $P(k + 1)$. The output is a proof of $P(n)$.

Node: TAJS0SHNZM · Lean: not yet stated

The principle of induction is a promise that for each $n$ a proof of $P(n)$ exists, and the algorithm makes the promise concrete: it writes the proof of $P(1)$, then uses the step to write the proofs of $P(2), P(3), \ldots$, and stops at $P(n)$.

```text
InductionProof(n):                    -- n >= 1
  write a proof of P(1)
  k := 1
  while k < n:
    write a proof of P(k+1) from the proofs of P(1), ..., P(k)
    k := k + 1
  return the last proof               -- a proof of P(n)
```

Take $P(n)$ to be eq. 1.2.1(2) and $n = 4$. The step from $P(k)$ is "add $2k + 1$ to both sides, and use $k^2 + 2k + 1 = (k + 1)^2$".

| $k$ | Proof written | Statement proved |
|---|---|---|
| 1 | $1 = 1^2$ | $P(1)$ |
| 2 | $1 + 3 = 1^2 + 3 = 4 = 2^2$ | $P(2)$ |
| 3 | $1 + 3 + 5 = 2^2 + 5 = 9 = 3^2$ | $P(3)$ |
| 4 | $1 + 3 + 5 + 7 = 3^2 + 7 = 16 = 4^2$ | $P(4)$, then stop |

The invariant at the test of the loop is "$1 \le k \le n$, and proofs of $P(1), \ldots, P(k)$ are written". It holds the first time, with $k = 1$. If it holds and $k < n$, the body writes a proof of $P(k + 1)$ from the proofs that are written and then increases $k$, so it holds again. When the loop ends, $k = n$, so a proof of $P(n)$ is written, and it is the last one. The loop stops because $n - k$ is a nonnegative integer that gets smaller by $1$ at each pass, so it runs exactly $n - 1$ times.

The step method therefore runs $n - 1$ times. If each step adds a proof of bounded length, the proof of $P(n)$ has length $O(n)$. So induction gives a proof of finite length for each single case, and a short proof (the base and the step) for all cases at once. The book remarks that to prove that the algorithm itself works for each $n$ needs induction again, so the principle cannot be proved from nothing, and that is why it is an axiom. In Lean the procedure is the recursor on the natural numbers: given the base and the step, it gives a proof of $P(n)$ for each $n$, and its computation applies the step $n$ times. The recursor starts at $0$ and not at $1$.

The second algorithm is Euclid's, extended by the coefficients that the two equations of eq. 1.2.1(6) keep up to date.

**Algorithm C1.1.2.1.14 (the extended Euclid algorithm, TAOCP Algorithm 1.2.1E).** The input is two positive integers $m$ and $n$. The output is $d = \gcd(m, n)$ and two integers $a$ and $b$ with $am + bn = d$.

Node: TAEDPXG0VB · Lean: `TAOCP.S1_2_1.algorithmE`

Run Euclid's algorithm on the pair $(u, v)$, which starts as $(m, n)$, and keep with each of $u$ and $v$ integers that write it as a combination of $m$ and $n$. Each new number of Euclid's algorithm is $r = u - qv$, so its coefficients are the coefficients of $u$ minus $q$ times the coefficients of $v$. At the end $v = \gcd(m, n)$, and its coefficients are the answer. The pseudocode works with two triples: $(u, x, y)$ means "$u = xm + yn$", and $(v, s, t)$ means "$v = sm + tn$".

```text
ExtendedEuclid(m, n):                  -- m >= 1, n >= 1
  (u, x, y) := (m, 1, 0)
  (v, s, t) := (n, 0, 1)
  loop
    q := floor(u / v);  r := u - q*v   -- divide
    if r = 0: return (v, s, t)         -- d = v, a = s, b = t
    (u, x, y), (v, s, t) := (v, s, t), (r, x - q*s, y - q*t)
```

The last line makes both assignments at once, from the old values. The form in the book has four steps and six variables for the coefficients, with a temporary variable for the update, and the triples here hold the same values.

Take $m = 99$ and $n = 78$. Each row is the state at the start of a pass, with the $q$ and $r$ of that pass.

| Pass | $(u, x, y)$ | $(v, s, t)$ | $q$ | $r$ |
|---|---|---|---|---|
| 1 | $(99, 1, 0)$ | $(78, 0, 1)$ | 1 | 21 |
| 2 | $(78, 0, 1)$ | $(21, 1, -1)$ | 3 | 15 |
| 3 | $(21, 1, -1)$ | $(15, -3, 4)$ | 1 | 6 |
| 4 | $(15, -3, 4)$ | $(6, 4, -5)$ | 2 | 3 |
| 5 | $(6, 4, -5)$ | $(3, -11, 14)$ | 2 | 0 |

The fifth pass returns $(d, a, b) = (3, -11, 14)$, and $-11 \cdot 99 + 14 \cdot 78 = -1089 + 1092 = 3$. Mathlib's `Nat.xgcd` computes coefficients of the same kind, and on this input it gives the same pair:

```lean
#eval Nat.gcd 99 78    -- 3
#eval Nat.xgcd 99 78   -- (-11, 14)
```

For correctness, let $J$ be "$xm + yn = u$, $sm + tn = v$, $u \ge 1$, $v \ge 1$ and $\gcd(u, v) = \gcd(m, n)$". Then $J$ holds at the start of each pass. The two equations are eq. 1.2.1(6), proved above. The rest holds at the first pass since $u = m$ and $v = n$. At a pass that does not return, the new pair is $(v, r)$ with $r \ge 1$, and $\gcd(v, r) = \gcd(u, v)$ by the lemma of Algorithm 1.1E, so the rest holds at the next pass. When a pass returns, $r = 0$, so $v$ divides $u$ and $\gcd(u, v) = v$. By $J$, $v = \gcd(m, n)$ and $sm + tn = v$, so the output $(v, s, t)$ is right. Theorem C1.1.2.1.10 sets out the same proof as assertions on the flow chart.

The algorithm stops because the pair $(u, v)$ goes through the same values as the pair $(m, n)$ of Algorithm 1.1E on the same input. At each pass that does not return, $v$ is replaced by $r$ with $0 < r < v$, so $v$ is a positive integer that gets smaller at each pass, and the algorithm stops after at most $n$ passes.

Let $k$ be the number of passes. It is the number of divisions of Algorithm 1.1E on $(m, n)$, so $k \le 2 \lg n + 2$ when $m \ge n$, by the cost bound of Section 1.1. On $(99, 78)$, $k = 5$, and the bound is $2 \lg 78 + 2 \approx 14.6$. Each pass has one division with remainder and one test, and each pass that does not return also has two multiplications and two subtractions for the coefficients. So the extended algorithm costs a constant factor more than Algorithm 1.1E and has the same order of growth. Section 4.5.2 of the book studies it again.

### The exercises

Exercises 1.2.1-1, 2 and 3 come first. They are about the form of a proof by induction, and 2 and 3 ask where a wrong proof fails. Then come 1.2.1-9 and 10, which are short inductions on inequalities, and 1.2.1-4, the lower bound that goes with eq. 1.2.1(3). Exercise 1.2.1-6 is the step of the proof of eq. 1.2.1(6) in this chapter, in the notation of the book. Exercises 1.2.1-12 and 13 go with the run that does not stop: 12 is the case of numbers $u + v\sqrt2$, and 13 adds a clock to the assertions so that they also prove the stop. Exercise 1.2.1-15 studies well-ordered sets in general and extends the last theorem of this chapter. Exercise 1.2.1-14, rated 50, is a research project.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.1-1 | 05 | | informal | `TAOCP.S1_2_1.Ex1.solved` | X1, 1.2.1-1 |
| 1.2.1-2 | 15 | ▶ | informal | `TAOCP.S1_2_1.Ex2.solved` | X1, 1.2.1-2 |
| 1.2.1-3 | 18 | | informal | `TAOCP.S1_2_1.Ex3.solved` | X1, 1.2.1-3 |
| 1.2.1-4 | 20 | | K1 | `TAOCP.S1_2_1.Ex4.solved` | X1, 1.2.1-4 |
| 1.2.1-5 | 21 | | K1 | `TAOCP.S1_2_1.Ex5.solved` | X1, 1.2.1-5 |
| 1.2.1-6 | 20 | | K1 | `TAOCP.S1_2_1.Ex6.solved` | X1, 1.2.1-6 |
| 1.2.1-7 | 23 | | K3 | `TAOCP.S1_2_1.Ex7.solved` | X1, 1.2.1-7 |
| 1.2.1-8 | 25 | ▶ | K1 | `TAOCP.S1_2_1.Ex8.a.solved`, `TAOCP.S1_2_1.Ex8.b.solved` | X1, 1.2.1-8 |
| 1.2.1-9 | 20 | | K1 | `TAOCP.S1_2_1.Ex9.solved` | X1, 1.2.1-9 |
| 1.2.1-10 | 22 | M | K1 | `TAOCP.S1_2_1.Ex10.solved` | X1, 1.2.1-10 |
| 1.2.1-11 | 30 | M | K3 | `TAOCP.S1_2_1.Ex11.solved` | X1, 1.2.1-11 |
| 1.2.1-12 | 25 | M | K5 | `TAOCP.S1_2_1.Ex12.solved` | X1, 1.2.1-12 |
| 1.2.1-13 | 23 | ▶ M | K1 | `TAOCP.S1_2_1.Ex13.solved` | X1, 1.2.1-13 |
| 1.2.1-14 | 50 | | K9 | not yet stated | X1, 1.2.1-14 |
| 1.2.1-15 | 28 | ▶ HM | K1 | `TAOCP.S1_2_1.Ex15.a.statement`, `TAOCP.S1_2_1.Ex15.b.statement`, `TAOCP.S1_2_1.Ex15.c.statement`, `TAOCP.S1_2_1.Ex15.d.statement`, `TAOCP.S1_2_1.Ex15.e.statement`, `TAOCP.S1_2_1.Ex15.f.statement`, `TAOCP.S1_2_1.Ex15.g.statement` | X1, 1.2.1-15 |

### Lean

The Lean file for this section defines the extended algorithm in the step format of Section 1.1 and checks the example run of the book, on $99$ and $78$. It also states the two equations of eq. 1.2.1(6) as a predicate on the state. It does not prove that the equations hold at every pass, so the invariant is stated in Lean but its proof, given above, is not. The solutions of exercises 1.2.1-1 to 13 are proved in Lean, and exercise 1.2.1-15 has statements. The other items of this chapter, the principle of induction, the Fibonacci bound, the method of assertions and the well-ordering, have no Lean statement of their own, and they would be stated with the library results on induction, on least members of sets of natural numbers, on the Fibonacci numbers and the golden ratio, and on the extended Euclid algorithm. Mathlib's coefficients for the extended algorithm are a reference point and not the algorithm itself, because the library does not say that they are the ones that Algorithm 1.2.1E returns.

Once the algorithm is a step function, the method of assertions is a theorem about computations: if a property holds at the input and the step function keeps it, then it holds at each state of the run, and the proof is the proof of Theorem C1.1.2.1.10. Eq. 1.2.1(6) would then be an invariant of the step function of Algorithm 1.2.1E. The Lean recursor starts at $0$, so a statement for positive integers shifts the index by one.

### Notes and history

Proofs that are induction in all but name are in the work of Francesco Maurolico (1575), and Blaise Pascal used the method in his treatise on the arithmetic triangle (written in 1654). Pierre de Fermat's method of infinite descent is the well-ordering form: a positive integer solution would give a smaller one, and there is no least one. The name "mathematical induction" is due to A. De Morgan (1838). R. Dedekind (1888) and G. Peano (1889) made induction one of the axioms of the integers.

The method of assertions has a long history. H. H. Goldstine and J. von Neumann (1947) put assertion boxes in their flow diagrams, and A. M. Turing (1949) gave a short proof of a program in the same spirit. P. Naur (1966) and R. W. Floyd (1967) made it a general method, and C. A. R. Hoare (1969) turned Floyd's method into a logic of programs, the base of the logics of program correctness that P7 teaches. Floyd's paper also gave the method of proof of termination by a quantity in a well-ordered set.

The partitions $p(n)$ are the subject of a famous theory. G. H. Hardy and S. Ramanujan (1918) found the growth of $p(n)$, and H. Rademacher (1937) found an exact series. The extended form of Euclid's algorithm is old: the kuttaka of the Indian mathematician Aryabhata (about 499) solves the equation $ax + by = c$ by a process of the same kind.
