---
title: Running time
follows: "1.2.10"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2, P7.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Running time

### Statement

A correct program that stops may still run too long. This section counts the time of a run in two models. The first is the while language, where one basic action costs one unit. The second is the machine S8 of chapter 2, where each instruction has its own cost and the law of the flow gives the frequency of each instruction.

**Definition P7.10.29 (cost of a run).** In the while language the *time* $T(S, \sigma)$ of the run of $S$ from $\sigma$ is the number of basic actions: each execution of skip or of an assignment counts $1$, and each evaluation of a test counts $1$. The rules are

- $T(\texttt{skip}, \sigma) = T(x := e, \sigma) = 1$,
- $T(S_1 ; S_2, \sigma) = T(S_1, \sigma) + T(S_2, \sigma')$ with $\langle S_1, \sigma \rangle \to \sigma'$,
- $T(\texttt{if } B \dots, \sigma) = 1 + T(S_i, \sigma)$ where $S_i$ is the branch that is chosen,
- $T(\texttt{while } B \dots, \sigma) = 1$ if $B$ is false, and $1 + T(S, \sigma) + T(\texttt{while } B \dots, \sigma')$ if $B$ is true and $\langle S, \sigma \rangle \to \sigma'$.

**Example P7.10.30.** For $x := x + 1 ; y := y \cdot x$ the time is $2$. For $\texttt{if } x < 0 \texttt{ then } y := -x \texttt{ else } y := x \texttt{ fi}$ the time is $2$ in both branches.

**Example P7.10.31.** For $\texttt{while } i < n \texttt{ do } i := i + 1 \texttt{ od}$ from $i = 0$, $n = 3$: the tests are evaluated $4$ times and the body runs $3$ times, so $T = 4 + 3 = 7$.

**Theorem P7.10.32 (time of a loop).** Let the loop $\texttt{while } B \texttt{ do } S \texttt{ od}$ make $k$ passes from $\sigma_0$, with the states $\sigma_0, \sigma_1, \dots, \sigma_k$ at the head. Then $T = (k + 1) + \sum_{j < k} T(S, \sigma_j)$. If each pass of the body costs $c$, then $T = k(1 + c) + 1$.

*Proof.* The test is evaluated at each of the $k + 1$ heads. The body runs $k$ times, from the states $\sigma_0, \dots, \sigma_{k-1}$. Induction on $k$ with the last rule of the definition gives the sum: for $k = 0$ the time is $1$, and for $k + 1$ it is $1 + T(S, \sigma_0) + T(W, \sigma_1)$, and $T(W, \sigma_1)$ has the form for $k$. $\square$

Substituting the numbers of passes of Section 1 into this formula gives the times of the four loops of chapter 9.

**Theorem P7.10.33 (times of the four loops of chapter 9).** Let $p$ be the number of passes.

| program | time | passes $p$ |
|---|---|---|
| $\mathrm{W}_1$ | $3n + 3$ | $n$ |
| D | $3q + 3$ | $q = \lfloor m / n \rfloor$ |
| E | $4p + 3$ | the number of divisions, $p$ |
| P | $4p + 4$ | $\text{popcount}(n) + \text{bitlength}(n) - 1$ for $n \ge 1$, and $0$ for $n = 0$ |

*Proof.* Each program has initial assignments (the number is $2$ for $\mathrm{W}_1$, D and E, and $3$ for P) and then a loop of $p$ passes. By the theorem on the time of a loop it is enough to give $c$. $\mathrm{W}_1$ and D have two assignments in the body, so $c = 2$ and the time is $2 + 3p + 1$. E has three, so $c = 3$ and the time is $2 + 4p + 1$. In P each pass evaluates the test of the conditional ($1$) and runs two assignments in either branch, so $c = 3$ and the time is $3 + 4p + 1$. The numbers of passes are those of the table of Section 1. $\square$

**Example P7.10.34.** $\mathrm{W}_1$ with $n = 5$ takes $3 \cdot 5 + 3 = 18$. D with $m = 23$, $n = 5$ has $q = 4$ and takes $15$. E with $m = 119$, $n = 544$ has $p = 5$ and takes $23$. With the two inputs exchanged, $m = 544$, $n = 119$, E has $p = 4$ and takes $19$: the first pass of the first case only exchanges the numbers. P with $n = 11$ has $p = 6$ and takes $28$. Each number agrees with a direct count of the basic actions of the run.

**Theorem P7.10.35 (Lamé).** Let $m > n \ge 1$ and let the loop of E make $p$ passes from $a = m$, $b = n$. Then $n \ge F_{p+1}$ and $m \ge F_{p+2}$, where $F_1 = F_2 = 1$ and $F_{j+1} = F_j + F_{j-1}$.

*Proof.* Induct on $p$. For $p = 1$: $n \ge 1 = F_2$ and $m \ge 2 = F_3$ since $m > n$. Let $p \ge 2$. The first pass sets $r = m \bmod n$. If $r = 0$ the loop stops after this pass, so $p = 1$. So $r \ge 1$ and $r < n$. The next passes are the loop of E for the pair $(n, r)$ with $n > r \ge 1$, which makes $p - 1$ passes. By the hypothesis, $r \ge F_p$ and $n \ge F_{p+1}$. Then $m = \lfloor m / n \rfloor n + r \ge n + r \ge F_{p+1} + F_p = F_{p+2}$. $\square$

**Corollary P7.10.36.** If $m > n \ge 1$ and $m \le 999$, then E makes at most $14$ passes and takes at most $4 \cdot 14 + 3 = 59$ units of time.

*Proof.* $F_{p+2} \le m \le 999$ and $F_{16} = 987 \le 999 < 1597 = F_{17}$, so $p + 2 \le 16$ and $p \le 14$. $\square$

The bound is sharp. The pair $(F_{p+2}, F_{p+1})$ takes exactly $p$ passes, because each division gives the quotient $1$ and the remainder $F_p$, then $F_{p-1}$, and so on. The pairs for $p = 1, \dots, 9$ are $(2,1), (3,2), (5,3), (8,5), (13,8), (21,13), (34,21), (55,34), (89,55)$. Over all pairs $1 \le n < m \le 999$ the largest number of passes is $14$.

**Theorem P7.10.37 (flow law, recalled).** Take a halting run of a machine program. Let $N_c$ be the number of times that the instruction at the cell $c$ runs, and let $\tau_c$ be its time. The time of the run is $\sum_c N_c \tau_c$. For each cell $c$, $N_c$ is the sum of the numbers of times that control comes to $c$ from the other cells, plus $1$ if $c$ is the first cell. This count is the *law of the flow*, or Kirchhoff's law: what flows into a cell flows out of it.

The law combines Theorems P7.2.22 and P7.2.23 of chapter 2. It reduces the frequencies to a few equations on the cells, and the next two theorems apply it to the program T of chapter 2 and the program G of chapter 9.

**Theorem P7.10.38 (time of T).** The program T of chapter 2 has the frequencies and the time of the table, for $y \ge 0$.

| cell | instruction | $\tau$ | $N$ | $\tau N$ |
|---|---|---|---|---|
| 0 | LDA 13 | 2 | $y + 1$ | $2y + 2$ |
| 1 | JZ 8 | 1 | $y + 1$ | $y + 1$ |
| 2 | SUB 15 | 2 | $y$ | $2y$ |
| 3 | STA 13 | 2 | $y$ | $2y$ |
| 4 | LDA 14 | 2 | $y$ | $2y$ |
| 5 | ADD 12 | 2 | $y$ | $2y$ |
| 6 | STA 14 | 2 | $y$ | $2y$ |
| 7 | JMP 0 | 1 | $y$ | $y$ |
| 8 | HLT | 1 | $1$ | $1$ |

The sum is $14y + 4$.

*Proof.* Each frequency is read off the flow into its cell. The cell $0$ is entered once at the start and once from the cell $7$ at each pass, and each pass runs the cells $2$ to $7$ once. Let $y'$ be the number of passes. Then $N_0 = N_1 = 1 + y'$. The cell $1$ sends control to the cell $8$ once, and to the cell $2$ otherwise, so $N_2 = \dots = N_7 = y'$ and $N_8 = 1$. The counter takes the values $y, y - 1, \dots, 1$ at the passes, so $y' = y$. The sum of the last column is $(2 + 1)(y + 1) + (2 + 2 + 2 + 2 + 2 + 1) y + 1 = 14y + 4$. $\square$

This is the time of Theorem P7.2.17, now found without a run.

**Theorem P7.10.39 (time of G).** For the program G of chapter 9 on $(a, b)$, let $p$ be the number of subtractions $a := a - b$ and $q$ the number of subtractions $b := b - a$. The frequencies are in the table, and the time is $9p + 13q + 6$.

| cell | instruction | $\tau$ | $N$ | $\tau N$ |
|---|---|---|---|---|
| 0 | LDA 12 | 2 | $p + q + 1$ | $2(p+q+1)$ |
| 1 | SUB 13 | 2 | $p + q + 1$ | $2(p+q+1)$ |
| 2 | JZ 10 | 1 | $p + q + 1$ | $p+q+1$ |
| 3 | JN 6 | 1 | $p + q$ | $p+q$ |
| 4 | STA 12 | 2 | $p$ | $2p$ |
| 5 | JMP 0 | 1 | $p$ | $p$ |
| 6 | LDA 13 | 2 | $q$ | $2q$ |
| 7 | SUB 12 | 2 | $q$ | $2q$ |
| 8 | STA 13 | 2 | $q$ | $2q$ |
| 9 | JMP 0 | 1 | $q$ | $q$ |
| 10 | HLT | 1 | $1$ | $1$ |

*Proof.* Again the frequencies follow from the flow. Let $p$ be the number of times that the cell $4$ runs and $q$ the number of times that the cell $6$ runs. The cells $4, 5$ run together and so do $6, 7, 8, 9$. Control enters the cell $0$ once at the start, $p$ times from the cell $5$ and $q$ times from the cell $9$, so $N_0 = p + q + 1$. The cells $1$ and $2$ follow it, so they have the same $N$. The cell $2$ sends control to the cell $10$ once, the last time, so $N_3 = N_2 - 1 = p + q$. The cell $3$ sends control to the cell $4$ or to the cell $6$, which agrees with $N_3 = N_4 + N_6$. The sum of the last column is $5(p + q + 1) + (p + q) + 3p + 7q + 1 = 9p + 13q + 6$. $\square$

The numbers $p$ and $q$ depend on the data; the next theorem gives their sum.

**Theorem P7.10.40 (the number of subtractions).** For $a, b > 0$ let $s(a, b)$ be the sum of the quotients that Euclid's algorithm computes on $(a, b)$: $s(a, b) = \lfloor a/b \rfloor + s(b, a \bmod b)$ and $s(a, 0) = 0$. Then $p + q = s(a, b) - 1$.

*Proof.* The idea is that one division of Euclid's algorithm with quotient $Q$ is $Q$ subtractions of G, less one at the last step. The number $p + q$ does not change when $a$ and $b$ are exchanged. For $a < b$, $s(a, b) = 0 + s(b, a)$. So it is enough to take $a \ge b$. Induct on $a + b$. If $a = b$, then $s = 1 + s(b, 0) = 1$ and $p + q = 0$. Let $a > b$ and $a = Qb + r$ with $0 \le r < b$. If $r = 0$, then $s(a, b) = Q$, and G subtracts $b$ from $a$ for $Q - 1$ times to reach $(b, b)$, so $p + q = Q - 1$. If $r > 0$, then $a - kb > b$ for $k \le Q - 1$, so G subtracts $b$ from $a$ exactly $Q$ times and reaches $(r, b)$ with $r < b$. This pair has a smaller sum. By the hypothesis and the remark above, G makes $s(r, b) - 1 = s(b, r) - 1$ more subtractions. So $p + q = Q + s(b, r) - 1 = s(a, b) - 1$. $\square$

**Example P7.10.41.** For $(14, 6)$: $14 = 2 \cdot 6 + 2$, $6 = 3 \cdot 2$. The quotients are $2, 3$, so $s = 5$ and $p + q = 4$. The run has $p = 2$, $q = 2$, and the time is $9 \cdot 2 + 13 \cdot 2 + 6 = 50$. For $(89, 55)$ the quotients are eight times $1$ and then $2$, so $s = 10$ and $p + q = 9$. The run has $p = 5$, $q = 4$ and the time $45 + 52 + 6 = 103$. For $(5, 3)$ the run has $p = 2$, $q = 1$, with $s = 4$, and the time is $18 + 13 + 6 = 37$.

**Example P7.10.42 (worst cases).** For $(n, 1)$ the program subtracts $1$ from $a$ for $n - 1$ times, so $p = n - 1$, $q = 0$ and the time is $9n - 3$: for $n = 7$ it is $60$. For $(1, n)$ it is $q = n - 1$ and the time $13n - 7$: for $n = 7$ it is $84$. The second input is slower because the subtraction of $b$ costs $4$ more units than that of $a$. For $(100, 7)$ and $(7, 100)$ the sum is the same, $p + q = 18$, but the split is $p = 15$, $q = 3$ in the first and $p = 3$, $q = 15$ in the second, so the times are $180$ and $228$.

### Examples

**A time as part of an invariant.** The program T of chapter 2 reads the clock. Let $c$ be the clock at a visit of the cell $0$. The invariant of chapter 9 for T, with $c = 14(y_0 - r)$ added, holds at each visit: at the first visit $c = 0$ and $r = y_0$, and each pass takes $14$ units and lowers $r$ by $1$. At the exit, $r = 0$ and $c = 14 y_0$, and the last visit of the cell $0$ and the halt add $2 + 1 + 1 = 4$, so $c = 14 y_0 + 4$. The run of chapter 2 for $x = 7$, $y = 2$ has the clock values $0, 14, 28$ at the three visits of the cell $0$, and $32$ at the end.

**A run of G with frequencies.** The run of G for $(14, 6)$ has the frequencies $5, 5, 5, 4, 2, 2, 2, 2, 2, 2, 1$ for the cells $0$ to $10$, which are $p + q + 1 = 5$ three times, then $p + q = 4$, then $p = 2$ twice, $q = 2$ four times and $1$. They agree with the table, and the time is $50$.

### Exercises

Exercises 1 to 3 apply the formulas, 4 to 7 prove them and the bound of Lamé, and 8 to 10 use the quotients, the flow law and the clock.

1. [10] Give the time of $\mathrm{W}_1$ for $n = 0, 1, 10$, and the time of D for $m = 0$, $n = 7$ and $m = 100$, $n = 7$.
2. [15] Give the time of E for $(m, n) = (100, 7)$ and $(7, 100)$.
3. [15] Give $p$, $q$ and the time of G for $(a, b) = (5, 3)$, and the frequencies of the cells $0$ to $10$.
4. [M20] Prove the formulas $4p + 3$ for E and $4p + 4$ for P from the definition of the time.
5. [M20] Show that E on $(F_{p+2}, F_{p+1})$, $p \ge 1$, makes exactly $p$ passes.
6. [M22] Show that the running time of E on $m > n \ge 1$ is at most $4(1 + \log_\phi n) + 3$ for $\phi = (1 + \sqrt 5)/2$, using $F_j \ge \phi^{j-2}$.
7. [M22] Let $a, b > 0$. Show that the time of G is at least $6$ and equals $6$ if and only if $a = b$.
8. [M25] Find $p$ and $q$ and the time of G for $(a, b) = (100, 7)$ and $(7, 100)$ from the quotients of Euclid's algorithm, without running it.
9. [20] Use the flow law to find the frequencies of the program H of chapter 9 for $x < 0$ and for $x \ge 0$. Give the time in each case.
10. [M25] The clock of G at the cell $0$ is $9P + 13Q$ after $P$ passes through the cell $4$ and $Q$ passes through the cell $6$. Prove this by an assertion at the cell $0$ and check it on the run of $(14, 6)$.

### Lean

The triple of the Lean model of MIX carries the time of the code between its entry and its exit as a parameter, and the lemmas for sequence and loop add the times of the parts. For the maximum program of chapter 12 the time it proves is $6n + 3A$. There is no Lean model of S8, so the programs T and G are not covered, and chapter 11 builds the while language only.

### Notes and history

TAOCP counts the time of a program by the frequency of each step and the cost of each instruction, as this section does, and it uses the law of the flow to find the frequencies of the steps. The bound of Lamé on the number of divisions of Euclid's algorithm is of 1844, and it is the first known use of the Fibonacci numbers in the analysis of an algorithm. For every pair $1 \le a, b \le 199$ the run of G makes exactly $s(a, b) - 1$ subtractions and halts with the clock at $9p + 13q + 6$, and for all inputs below $50$ the four loops take the times of Theorem P7.10.33.
