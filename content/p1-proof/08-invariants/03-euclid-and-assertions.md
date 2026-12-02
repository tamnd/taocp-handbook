---
title: Euclid's algorithm and numbered assertions
sources: [Vel19, LLM18]
reads_with: [LLM18:6.1, LLM18:6.2, Vel19:6.4]
requires: [P1.5, P1.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Euclid's algorithm and numbered assertions

### Statement

Euclid's algorithm is the first algorithm of TAOCP and the first test of the method of this chapter. Algorithm 1.1E takes positive integers $m$ and $n$. In the pseudocode of this handbook it is the following loop, with three lines in its body: the division, the test and the exchange.

```text
Euclid(m, n):                  -- m >= 1, n >= 1
  loop
    r := m mod n               -- the division
    if r = 0: return n         -- the test
    (m, n) := (n, r)           -- the exchange
```

Since $m$ and $n$ change, let $M$ and $N$ stand for the values of the inputs.

The invariant must say that the gcd of the current pair is the gcd of the original pair, and it must also keep $n$ away from $0$, so that the division can run. The variant is $n$, which the remainder strictly lowers.

**Theorem P1.8.25 (Algorithm 1.1E is totally correct).** For positive integers $M$ and $N$ the algorithm stops, and the answer is $\gcd(M, N)$.

*Proof.* The loop runs from the division back to the division, and the invariant is taken at the moment when the division is about to run:
$$I:\quad m \ge 1,\ n \ge 1,\ \gcd(m, n) = \gcd(M, N).$$
At the start $m = M$ and $n = N$, so the first two parts hold, and the third is an equality. For maintenance, a pass computes $r$ with $m = qn + r$ and $0 \le r < n$. If $r \ne 0$, the new values are $m' = n \ge 1$ and $n' = r \ge 1$, and by the key lemma of Chapter 5, $\gcd(n, r) = \gcd(m, n) = \gcd(M, N)$. At the exit $r = 0$, so $n \mid m$ and $\gcd(m, n) = n$, and the answer $n$ is $\gcd(M, N)$ by the invariant. For termination, the quantity $n$ is a natural number, and a pass that does not stop replaces $n$ by $r < n$, so it falls. By the termination theorem of Section 2, the algorithm stops. $\square$

**Example P1.8.26.** For $M = 1147$ and $N = 851$ the values of $(m, n, r)$ at the successive passes are $(1147, 851, 296)$, $(851, 296, 259)$, $(296, 259, 37)$, $(259, 37, 0)$. The algorithm stops with the answer $37$ after $4$ divisions. At each row $\gcd(m, n) = 37$.

The proof above uses one assertion, at the head of the loop. For a longer algorithm the usual remedy is an assertion on every arrow of the flow chart, which is the form in which TAOCP states the method in Section 1.2.1.

**Definition P1.8.27 (assertion on an arrow).** Draw the algorithm as boxes joined by arrows. An *assertion* is a statement about the values of the variables that is attached to an arrow. A set of assertions, one on each arrow, is *consistent* if three conditions hold. The entry condition: the assertion on the arrow that enters the algorithm follows from the precondition. The step condition: for each box, and for each state in which the assertion on an arrow into the box holds, the state after the box has run satisfies the assertion on the arrow that is followed (a box that tests a condition has two exits, and the assertion on each exit may use the result of the test). The exit condition: the assertion on the arrow that leaves the algorithm implies the postcondition.

Each condition is local, a statement about one box, and together they give a statement about the whole run.

**Theorem P1.8.28 (the method of assertions).** If a set of assertions is consistent, then whenever a computation passes an arrow, the assertion on that arrow is true. In particular, if the computation stops, the postcondition is true.

*Proof.* Let $x_0, x_1, x_2, \dots$ be the successive states with the arrow on which the computation stands. Induct on $k$: the assertion on the arrow of $x_k$ holds in the state of $x_k$. For $k = 0$ it is the entry condition. For the step from $k$ to $k + 1$, the box that runs is the box after the arrow of $x_k$, and the step condition for this box gives the assertion on the next arrow. The exit condition then gives the postcondition at the last state. $\square$

The proof is the invariant principle with one invariant for each arrow, and the invariant of a loop is the assertion at one arrow of the loop. A loop needs an assertion on at least one arrow that cuts it, and many authors put assertions on the arrows of each box so that each step condition is one small calculation.

The theorem gives partial correctness only. To show that the computation stops, find a variant on the cutting arrows, as in Section 2.

Euclid's algorithm has an extended form that also finds the coefficients of Bezout, and its proof needs the method in full, because the loop carries six variables. Algorithm 1.2.1E finds numbers $a$ and $b$ with $am + bn = \gcd(m, n)$ as well as the gcd. In the pseudocode of this handbook it reads as follows.

```text
ExtEuclid(m, n):                         -- m >= 1, n >= 1
  (a', b', a, b, c, d) := (1, 0, 0, 1, m, n)
  loop                                   -- the head of the loop
    (q, r) := (c div d, c mod d)         -- the division
    if r = 0: return (d, a, b)           -- the test
    (c, d) := (d, r)                     -- the update
    (a', a) := (a, a' - q*a)
    (b', b) := (b, b' - q*b)
```

The names $a'$ and $b'$ are two more variables. Each assignment to a tuple is simultaneous, so the right side uses the old values. The three assignments after the test form one box, the update.

The idea of the proof is that $a$ and $b$ are kept so that $d$ is always a combination of $m$ and $n$, and $a'$, $b'$ do the same for $c$. When the update replaces $(c, d)$ by $(d, r)$ it must find the combination for $r = c - qd$, and that is the combination for $c$ minus $q$ times the combination for $d$, which is the recurrence in the last two lines.

**Theorem P1.8.29 (the extended algorithm is totally correct).** For positive integers $m$ and $n$ the algorithm stops, with $d = \gcd(m, n)$ and $am + bn = d$.

*Proof.* Put the following assertions on the arrows. On entry, $m$ and $n$ are the inputs and $n > 0$. At the head of the loop, which is the cutting arrow, $a'm + b'n = c$, $am + bn = d$, $d > 0$, and $\gcd(c, d) = \gcd(m, n)$. After the division the same four facts hold, with $q = \lfloor c / d \rfloor$ and $r = c - qd$, so $0 \le r < d$. Before the update the same holds, with $r \ne 0$. At the exit, $am + bn = d = \gcd(m, n)$.

Entry: after the first assignment, $a'm + b'n = m = c$, $am + bn = n = d$, $d = n > 0$ and $\gcd(c, d) = \gcd(m, n)$. The division only sets $q$ and $r$, which keeps the first four facts and adds the last. The test sends the state to the exit if $r = 0$, and to the update otherwise. At the exit $r = 0$ gives $c = qd$, so $\gcd(c, d) = d$, and with the fourth fact $d = \gcd(m, n)$. For the update, let the new values be marked by a bar. Then $\bar c = d$ and $\bar d = r$, and $\bar a' m + \bar b' n = am + bn = d = \bar c$. Next $\bar a m + \bar b n = (a' - qa) m + (b' - qb) n = c - q d = r = \bar d$. Also $\bar d = r > 0$ since $r \ne 0$ and $r \ge 0$. Finally $\gcd(\bar c, \bar d) = \gcd(d, r) = \gcd(c, d) = \gcd(m, n)$ by the key lemma. So the assertion at the head of the loop holds again. For termination the variant is $d$: it is a natural number and the update replaces it by $r < d$. By the theorem of Section 2 the algorithm stops. $\square$

**Example P1.8.30.** For $m = 1147$ and $n = 851$ the values $(a', b', a, b, c, d)$ at the head of the loop are
$$(1, 0, 0, 1, 1147, 851),\ (0, 1, 1, -1, 851, 296),\ (1, -1, -2, 3, 296, 259),\ (-2, 3, 3, -4, 259, 37).$$
The quotients are $1, 2, 1, 7$. In the last row $q = 7$ and $r = 0$. The algorithm stops with $d = 37$, $a = 3$, $b = -4$, and $3 \cdot 1147 - 4 \cdot 851 = 3441 - 3404 = 37$. In each row $a'm + b'n = c$ and $am + bn = d$ can be checked.

### Proof

Both proofs follow the pattern of the chapter: choose the assertion at the cutting arrow and make it strong enough, then check initialization, maintenance and the use at exit, and last the fall of the variant. The strength is the delicate point in the extended algorithm. It needs *both* equations $a'm + b'n = c$ and $am + bn = d$. With only the second, the update cannot be checked, since the new value of $a$ uses $a'$. This is the strengthening of Chapter 4 again.

An assertion is also a design tool: starting from the two equations and asking what the step must do to keep them true leads to the recurrence $\bar a = a' - qa$, which is the recurrence of the remainders applied to the coefficients.

A second algorithm for the gcd replaces division by halving, which is cheap on a binary machine. Its loop is: $k \gets 0$; while $u$ and $v$ are both even, $u \gets u/2$, $v \gets v/2$, $k \gets k + 1$. Then: while $u \ne v$: if $u$ is even, $u \gets u/2$; else if $v$ is even, $v \gets v/2$; else if $u > v$, $u \gets u - v$; else $v \gets v - u$. The answer is $2^k u$. Its proof needs an invariant that remembers the powers of $2$ already removed. With $U$ and $V$ the inputs, the invariant of the second loop is
$$J:\quad u \ge 1,\ v \ge 1,\ \text{at least one of } u, v \text{ is odd},\ \gcd(U, V) = 2^k \gcd(u, v).$$

For initialization, one of $u$ and $v$ is odd after the first loop, and each pass of the first loop divides both by $2$ and takes a factor $2$ out of the gcd, since $\gcd(2u, 2v) = 2 \gcd(u, v)$. So $\gcd(U, V) = 2^k \gcd(u, v)$ after the first loop. For maintenance, if $u$ is even, then $v$ is odd, so $\gcd(u/2, v) = \gcd(u, v)$, because a common divisor of $u$ and $v$ is odd and so divides $u / 2$. The case of $v$ even is the same. If both are odd and $u > v$, then $\gcd(u - v, v) = \gcd(u, v)$, the new $u - v$ is positive, and $v$ is still odd. The case $v > u$ is the same. At the exit $u = v$, so $\gcd(u, v) = u$ and $\gcd(U, V) = 2^k u$. For termination, the quantity $u + v$ is a positive natural number, and each pass lowers it: halving an even number lowers it by half of that number, and subtraction lowers it by the smaller number. So the loop stops.

**Example P1.8.31.** For $(1147, 851)$ both numbers are odd, so $k = 0$, and the second loop makes $11$ passes and gives $37$. For $(48, 36)$ the first loop makes $2$ passes and gives $(12, 9)$ with $k = 2$, and the second loop makes $4$ passes: $(12, 9) \to (6, 9) \to (3, 9) \to (3, 6) \to (3, 3)$. The answer is $2^2 \cdot 3 = 12$. For $(544, 119)$ the loop makes $9$ passes and gives $17$.

### Examples

**Example P1.8.32 (a missing condition).** Suppose that one writes the invariant $\gcd(m, n) = \gcd(M, N)$ for Algorithm 1.1E and leaves out $n \ge 1$. The equation is still maintained, but the division divides by $n$, and the proof that it can run needs $n \ne 0$. A condition of this kind is found when one tries to prove the step condition for the division: the proof does not go through until the condition is added.

**Example P1.8.33 (the numbers of Bezout are not unique).** For $(1147, 851)$ the algorithm gives $a = 3$ and $b = -4$. With $851 = 23 \cdot 37$ and $1147 = 31 \cdot 37$, the numbers $a = 3 + 23 = 26$ and $b = -4 - 31 = -35$ also work: $26 \cdot 1147 - 35 \cdot 851 = 29822 - 29785 = 37$. The assertion $am + bn = d$ says only that the numbers work. A further assertion is needed to say more about them, such as the signs of Exercise 8.

**Example P1.8.34 (the number of steps).** Algorithm 1.1E on $(m, n)$ makes $T$ divisions. Counted by the lines of the loop body, it runs $3T - 1$ lines in all: $T$ divisions, $T$ tests and $T - 1$ exchanges. For $(1147, 851)$ it makes $T = 4$ divisions and runs $11$ lines.

### Exercises

Exercises 1 and 2 run the two Euclid algorithms with a check of the invariant at each row, and Exercises 3 and 4 repeat one step of the proofs by hand. Exercises 5 and 6 are about the binary algorithm. Exercise 7 asks for a failure of the method: assertions that meet the entry and exit conditions and still lie. Exercise 8 is an induction on the coefficients, Exercise 9 asks for assertions for a new loop, and Exercise 10 bounds the number of divisions with the variant.

1. [10] Run Algorithm 1.1E on $(2024, 1024)$, writing $(m, n, r)$ at each pass, and check that $\gcd(m, n)$ is the same in each row.
2. [12] Run the extended algorithm on $(391, 299)$ and write the six variables at the head of the loop at each pass. Check both equations in each row.
3. [14] State the invariant of Algorithm 1.1E, and prove it is true after one pass by the key lemma.
4. [14] In the proof of the extended algorithm, check the update for the second row of Example P1.8.30, with $q = 2$.
5. [15] Run the binary algorithm on $(48, 36)$ and on $(100, 75)$, and give the final answer in each case.
6. [M18] Prove that the binary algorithm stops, with the variant $u + v$, and that the variant falls at each of the four cases of the second loop.
7. [M20] Give a flow chart with a set of assertions that satisfies the entry and the exit condition but not the step condition for one box, and in which the assertion on some arrow is false in a run.
8. [M20] Prove by induction on the passes that at the head of the loop of the extended algorithm $a' a \le 0$ and $b' b \le 0$ (the coefficients alternate in sign), and check this for $(1147, 851)$.
9. [M25] Give the assertions for a loop that computes the sum of the digits of a natural number, in the form of the method of this section (one assertion for each arrow), and prove the step condition for each box.
10. [M25] Prove that Algorithm 1.1E makes at most $n$ divisions on the input $(m, n)$, using the variant. Find inputs for which the number of divisions equals $n$ when $n = 1$, $2$ and $3$, and compare with the $4$ divisions for $(1147, 851)$, where $n = 851$.

### Lean

The project proves these results in Lean. For Algorithm 1.1E the file for Section 1.1 proves that the algorithm stops for all positive inputs (`TAOCP.S1_1.E.terminates`), that its output is `Nat.gcd m n` (`TAOCP.S1_1.E.correct`), and that the number of divisions is at most `n` (`TAOCP.S1_1.E.euclidSteps_le`), which is Exercise 10. For the extended algorithm the file for Section 1.2.1 turns the numbered assertions into a predicate `AlgInv` with one clause for each label, proves that each box preserves it (`algInv_step`, the step condition), and gives a variant `phi` into the natural numbers that falls at each step (`phi_step_lt`). From these, `halts_of_algInv` shows that the algorithm stops from every state that satisfies the assertions. Chapter 9 reads these files.

### Notes and history

The method of attaching assertions to the arrows of a flow chart is due to Goldstine and von Neumann (1947) and, in the form with the proof by induction, to Floyd (1967). TAOCP Section 1.2.1 uses it for Algorithm E, with the assertions numbered in a figure, and states the induction as the single condition that makes the assertions consistent. The binary algorithm for the gcd has an early form in ancient Chinese mathematics, and it was described for computers in the 1960s, which is why it is also called the algorithm of Stein. TAOCP studies it in Section 4.5.2.
