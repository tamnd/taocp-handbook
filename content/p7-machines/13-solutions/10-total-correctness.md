---
title: Solutions to Chapter 10
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 10: Total correctness and running time

### Section 10.1: Termination

**Exercise 10.1-1.** The counter itself is the variant: take $I = \mathit{true}$ and $t = i$. When $i > 0$ the variant is positive, and each pass lowers it by $3$. The loop stops from each $i$: if $i \le 0$ it does not run, and if $i > 0$ the variant falls below $1$ after finitely many passes. From $i = 10$ the values are $10, 7, 4, 1, -2$, so the loop makes $4$ passes.

**Exercise 10.1-2.** Keep the invariant of exercise 9.3-2 and count the passes still to come. The invariant is $I = (f = (i-1)! \wedge 1 \le i \le n + 1)$ and the variant is $t = n + 1 - i$. Entry: after $f := 1 ; i := 1$, $f = 1 = 0!$ and $1 \le n + 1$ since $n \ge 0$. Body: from $I$ and $i \le n$, the new $f$ is $f i = i!$ and the new $i$ is $i + 1 \le n + 1$, so $f = (i'-1)!$. Exit: $I$ and $i > n$ give $i = n + 1$ and $f = n!$. Variant: $I \wedge i \le n$ gives $t \ge 1 \ge 0$, and $t$ falls by $1$ in each pass.

**Exercise 10.1-3.** The passes are $1, 2, 3, 5, 4, 7$ for $n = 1, 2, 3, 7, 8, 64$. The formula gives $1 + 1 - 1 = 1$, $1 + 2 - 1 = 2$, $2 + 2 - 1 = 3$, $3 + 3 - 1 = 5$, $1 + 4 - 1 = 4$ and $1 + 7 - 1 = 7$. They agree.

**Exercise 10.1-4.** The number $f(k)$ of passes from the counter value $k$ obeys a recurrence, and the formula must obey it too: $f(0) = 0$, $f(2m) = 1 + f(m)$ for $m \ge 1$, and $f(2m + 1) = 1 + f(2m)$. Let $g(k) = \text{popcount}(k) + \text{bitlength}(k) - 1$. Then $g(1) = 1 = f(1)$, since $f(1) = 1 + f(0)$. Induct on $k$. For $k = 2m$ with $m \ge 1$: $\text{popcount}(2m) = \text{popcount}(m)$ and $\text{bitlength}(2m) = \text{bitlength}(m) + 1$, so $g(2m) = g(m) + 1 = f(m) + 1 = f(2m)$. For $k = 2m + 1$ with $m \ge 1$: $f(2m+1) = 1 + f(2m) = 2 + f(m)$. Also $\text{popcount}(2m + 1) = \text{popcount}(m) + 1$ and $\text{bitlength}(2m+1) = \text{bitlength}(m) + 1$, so $g(2m+1) = g(m) + 2$. The two agree.

**Exercise 10.1-5.** Take the invariant $x > 0 \wedge y > 0$ and the variant $x + y$: each subtraction keeps the numbers positive and takes at least $1$ from their sum. If $x > y$, the pass sets $x' = x - y > 0$, so the sum falls by $y \ge 1$. If $x < y$ the pass sets $y' = y - x > 0$ and the sum falls by $x \ge 1$. The sum is positive, so condition 1 holds. The loop stops.

**Exercise 10.1-6.** The number $g(x, y)$ of passes from $(x, y)$ obeys a recurrence: $g(0, 0) = 0$, $g(x, y) = 1 + g(x, y - 1)$ for $y > 0$, and $g(x, 0) = 1 + g(x - 1, 4)$ for $x > 0$. Induct on $x$, and for each $x$ on $y$. For $x = 0$: $g(0, y) = y$. For $x > 0$ and $y = 0$: $g(x, 0) = 1 + g(x - 1, 4) = 1 + 4 + 5(x - 1) = 5x$. For $y > 0$: $g(x, y) = y + g(x, 0) = y + 5x$.

**Exercise 10.1-7.** Condition 1, which bounds $t$ below, is the one that matters. Take $\texttt{while } \mathit{true} \texttt{ do } x := x - 1 \texttt{ od}$ with $I = \mathit{true}$ and $t = x$. The expression $t$ falls by $1$ in each pass, and the loop does not stop. Condition 1 fails: in a state with $x = -5$ the expression is negative. An integer sequence can fall for ever; a natural number sequence cannot.

**Exercise 10.1-8.** An increasing function of $t$ falls when $t$ falls, and $-t$ rises. Let $I \wedge B$ hold. Then $t \ge 0$ gives $2t + 5 \ge 5 \ge 0$. If a pass takes the state with value $t_0$ to a state with $I$ and $t < t_0$, then $2t + 5 < 2t_0 + 5$. So $2t + 5$ is a variant. For $-t$, take a state with $I \wedge B$. Condition 2 for $t$ is a total triple, so the pass from this state stops, and it ends with $t' < t$, that is $-t' > -t$; so condition 2 fails for $-t$. Hence $-t$ is a variant only if no state satisfies $I \wedge B$, that is if the loop does not run, and then both conditions hold vacuously.

**Exercise 10.1-9.** Total triples compose because each part stops. For $W_1 ; W_2$, let $[P]\,W_1\,[R]$ and $[R]\,W_2\,[Q]$ be valid. From $\sigma \models P$, $W_1$ stops in some $\sigma' \models R$, and $W_2$ stops from $\sigma'$ in a state with $Q$; in the derivation this is the rule of composition for total triples, with a variant for each loop. In nested loops the outer body contains the inner loop. The inner loop needs a variant that is not negative and falls in each inner pass, and it may depend on variables that the outer body sets just before; it must stop in each outer pass so that the outer pass ends. The outer loop needs a variant that falls in each outer pass. Example: $\texttt{while } x > 0 \texttt{ do } y := N ; \texttt{while } y > 0 \texttt{ do } y := y - 1 \texttt{ od} ; x := x - 1 \texttt{ od}$. The inner variant is $y$, and the outer one is $x$.

### Section 10.2: Weakest preconditions

**Exercise 10.2-1.** $\text{wp}(x := 2x + 1,\ x > 9) = (2x + 1 > 9) = (x > 4)$. For the second program, wp of the last assignment is $y + 1 = y + 1$, that is $\mathit{true}$, and so is the wp of the whole program.

**Exercise 10.2-2.** By the law of the conditional the wp is $(x > y \wedge (x - y) + y \le 10) \vee (x \le y \wedge x + (y - x) \le 10)$. It is $(x > y \wedge x \le 10) \vee (x \le y \wedge y \le 10)$, which is $\max(x, y) \le 10$.

**Exercise 10.2-3.** $H_0 = (x \ge 10 \wedge x = 12) = (x = 12)$. $H_1 = H_0 \vee (x < 10 \wedge x + 3 = 12) = (x = 12 \vee x = 9)$. $H_2 = (x = 12) \vee (x = 9) \vee (x = 6)$, since $H_2 = H_0 \vee (x < 10 \wedge H_1[x + 3 / x])$ and $x + 3 = 9$ gives $x = 6$. By induction $H_k$ is $x = 12$ or $x = 12 - 3j$ for $1 \le j \le k$, with $x < 10$. So $\text{wp}(W, Q) = (x \le 12 \wedge x \equiv 0 \pmod 3)$. For $x = 15$ the loop stops at once with $x = 15 \ne 12$.

**Exercise 10.2-4.** The language is deterministic, so $\langle S, \sigma \rangle \to \tau$ has at most one $\tau$. Then $\sigma \in \text{wp}(S, Q_1 \wedge Q_2)$ if and only if $S$ stops from $\sigma$ in a state $\tau$ with $\tau \models Q_1$ and $\tau \models Q_2$. This holds if and only if $\sigma \in \text{wp}(S, Q_1)$ and $\sigma \in \text{wp}(S, Q_2)$. The direction from the two to the one uses that the final state of the two runs is the same. For a program that chooses between $x := 0$ and $x := 1$, with $Q_1 = (x = 0)$ and $Q_2 = (x = 1)$: each of $\text{wp}(S, Q_1)$ and $\text{wp}(S, Q_2)$ is $\mathit{true}$ in the definition above, since some run ends in the right state. But $\text{wp}(S, Q_1 \wedge Q_2) = \text{wp}(S, \mathit{false}) = \mathit{false}$.

**Exercise 10.2-5.** Split on whether $S$ stops from a state $\sigma$. Case 1: $S$ stops from $\sigma$ in the state $\tau$, which is unique. Then $\sigma \in \text{wlp}(S, Q)$ if and only if $\tau \models Q$, which is if and only if $\sigma \in \text{wp}(S, Q)$. Also $\sigma \in \text{wp}(S, \mathit{true})$, so the second term is false. Case 2: $S$ does not stop from $\sigma$. Then $\sigma \in \text{wlp}(S, Q)$ for each $Q$, $\sigma \notin \text{wp}(S, Q)$, and $\sigma \notin \text{wp}(S, \mathit{true})$, so the second term is true. In both cases the two sides agree.

**Exercise 10.2-6.** The loop $W = \texttt{while } \mathit{true} \texttt{ do skip od}$ has no final state at all: by exercise 9.1-5 there is no $\tau$ with $\langle W, \sigma \rangle \to \tau$. So the set in the definition of wp is empty, which is $\mathit{false}$, and the condition in the definition of wlp is empty, so it holds for each $\sigma$ and the set is $\mathit{true}$.

**Exercise 10.2-7.** Let $S$ be the guess with the else part $\texttt{skip}$, and let $Q$ be the postcondition. The wp of the then part is found backwards. The wp of $b := t$ is $a \le t \wedge ((a = a_0 \wedge t = b_0) \vee (a = b_0 \wedge t = a_0))$. The wp of $a := b$ is $b \le t \wedge ((b = a_0 \wedge t = b_0) \vee (b = b_0 \wedge t = a_0))$. The wp of $t := a$ is $b \le a \wedge ((b = a_0 \wedge a = b_0) \vee (b = b_0 \wedge a = a_0))$. The wp of the else part is $Q$. So $\text{wp}(S, Q) = (a > b \wedge \text{that}) \vee (a \le b \wedge Q)$. Let $a = a_0$ and $b = b_0$. If $a > b$, then $b \le a$ and the second alternative of the then part holds. If $a \le b$, then $Q$ holds with its first alternative. So the precondition implies the wp.

**Exercise 10.2-8.** Fix a state and look at the two cases of $B$. Let $A = \text{wp}(S_1, Q)$ and $C = \text{wp}(S_2, Q)$. If $B$ holds, then $(B \wedge A) \vee (\neg B \wedge C)$ is equivalent to $A$, and $(B \Rightarrow A) \wedge (\neg B \Rightarrow C)$ is equivalent to $A \wedge \mathit{true} = A$. If $B$ does not hold, both are equivalent to $C$. So they agree in each state.

**Exercise 10.2-9.** Take the body to be $q := q + 1 ; r := r - n$. The wp of $r := r - n$ for $I$ is $m = qn + r - n \wedge r - n \ge 0 \wedge n > 0$. The wp of $q := q + 1$ for this is $m = (q+1)n + r - n \wedge r - n \ge 0 \wedge n > 0$, which is $m = qn + r \wedge r \ge n \wedge n > 0$. This follows from $I \wedge r \ge n$: the first part is in $I$, and $n > 0$ is in $I$. In fact it is equivalent to $I \wedge r \ge n$ (note that $r \ge n$ and $n > 0$ give $r \ge 0$).

### Section 10.3: Running time

**Exercise 10.3-1.** Both loops have a body of two assignments, so each pass costs $3$. $\mathrm{W}_1$ takes $3n + 3$: that is $3$, $6$ and $33$ for $n = 0, 1, 10$. D takes $3q + 3$ with $q = \lfloor m/n \rfloor$. For $m = 0$, $n = 7$ the quotient is $0$ and the time is $3$. For $m = 100$, $n = 7$ it is $q = 14$ and the time is $45$.

**Exercise 10.3-2.** The time is $4p + 3$, so count the divisions. For $(100, 7)$ the divisions are $100 = 14 \cdot 7 + 2$, $7 = 3 \cdot 2 + 1$, $2 = 2 \cdot 1 + 0$, so $p = 3$ and the time is $4 \cdot 3 + 3 = 15$. For $(7, 100)$ the first pass exchanges the numbers, so $p = 4$ and the time is $19$.

**Exercise 10.3-3.** G on $(5, 3)$: $5 - 3 = 2$ (a pass of type $p$), then $3 - 2 = 1$ (type $q$), then $2 - 1 = 1$ (type $p$), and $a = b = 1$. So $p = 2$ and $q = 1$, and the time is $18 + 13 + 6 = 37$. The frequencies of the cells $0$ to $10$ are $4, 4, 4, 3, 2, 2, 1, 1, 1, 1, 1$.

**Exercise 10.3-4.** E has two initial assignments and a loop of $p$ passes with a body of three assignments. By the theorem on the time of a loop, the loop costs $p(1 + 3) + 1$, so the total is $4p + 3$. P has three initial assignments and a loop of $p$ passes. In each pass the conditional costs $1 + 2$, since it evaluates the test and runs two assignments. The pass costs $1 + 3 = 4$ with the test of the loop, so the loop costs $4p + 1$ and the total is $4p + 4$.

**Exercise 10.3-5.** One division takes the pair to the next smaller Fibonacci pair. Induct on $p$. For $p = 1$, the pair is $(2, 1)$: $2 \bmod 1 = 0$, so the loop makes one pass. For $p \ge 2$ the first division gives $F_{p+2} = 1 \cdot F_{p+1} + F_p$, with $0 < F_p < F_{p+1}$ since $F_{p+1} = F_p + F_{p-1}$ and $F_{p-1} \ge 1$. So the quotient is $1$, the remainder is $F_p$, and the loop goes on with $(F_{p+1}, F_p)$, which makes $p - 1$ passes by the hypothesis. The total is $p$.

**Exercise 10.3-6.** Bound the Fibonacci numbers below by powers of $\phi$. First, $F_j \ge \phi^{j-2}$ by induction: $F_1 = 1 \ge \phi^{-1}$, $F_2 = 1 = \phi^0$, and $F_{j+1} = F_j + F_{j-1} \ge \phi^{j-2} + \phi^{j-3} = \phi^{j-3}(\phi + 1) = \phi^{j-1}$, since $\phi^2 = \phi + 1$. By Lamé, $n \ge F_{p+1} \ge \phi^{p-1}$, so $p \le 1 + \log_\phi n$. The time is $4p + 3 \le 4(1 + \log_\phi n) + 3$.

**Exercise 10.3-7.** The time is $9p + 13q + 6 \ge 6$, with equality if and only if $p = q = 0$. The first test of G gives $a - b = 0$ if and only if $a = b$, and then G halts at once. If $a \ne b$ then $p + q \ge 1$.

**Exercise 10.3-8.** The quotients of Euclid's algorithm are the lengths of the runs of subtractions, which alternate between $a$ and $b$, except that the last run is one short. For $(100, 7)$ the quotients are $14, 3, 2$, so $s = 19$ and $p + q = 18$. The first quotient $14$ is the number of subtractions of $7$ from $a$, so $p \ge 14$. Then the pair is $(2, 7)$, where $b$ is reduced $3$ times to give $(2, 1)$, so $q = 3$, and $a$ is reduced once more to give $(1, 1)$. So $p = 15$, $q = 3$ and the time is $135 + 39 + 6 = 180$. For $(7, 100)$ the roles of $a$ and $b$ are exchanged, so $p = 3$, $q = 15$, and the time is $27 + 195 + 6 = 228$.

**Exercise 10.3-9.** The cells of H are $0$ (LDA, time $2$), $1$ (JN, $1$), $2$ (STA, $2$), $3$ (HLT, $1$), $4$ (LDA, $2$), $5$ (SUB, $2$), $6$ (STA, $2$), $7$ (HLT, $1$). For $x \ge 0$ the cell $1$ does not jump. The frequencies are $1, 1, 1, 1, 0, 0, 0, 0$ and the time is $2 + 1 + 2 + 1 = 6$. For $x < 0$ the cell $1$ jumps to the cell $4$. The frequencies are $1, 1, 0, 0, 1, 1, 1, 1$ and the time is $2 + 1 + 2 + 2 + 2 + 1 = 10$. The flow law at the cell $1$: one entry, and one exit, to the cell $2$ or to the cell $4$.

**Exercise 10.3-10.** Put the clock into the assertion at the cell $0$. The assertion is $K \wedge c = 9P + 13Q$, where $K$ is the assertion of chapter 9, $P$ counts the passes through the cell $4$ and $Q$ the passes through the cell $6$. At the start $c = 0 = P = Q$. The path $0, 1, 2, 3, 4, 5$ costs $2 + 2 + 1 + 1 + 2 + 1 = 9$ and adds $1$ to $P$. The path $0, 1, 2, 3, 6, 7, 8, 9$ costs $2 + 2 + 1 + 1 + 2 + 2 + 2 + 1 = 13$ and adds $1$ to $Q$. For $(14, 6)$ the clock at the successive visits of the cell $0$ is $0, 9, 18, 31, 44$, with $(P, Q) = (0, 0), (1, 0), (2, 0), (2, 1), (2, 2)$. The last visit adds $2 + 2 + 1$ for the cells $0, 1, 2$ and $1$ for HLT, so the time is $44 + 6 = 50$.

### Section 10.4: Refinement

**Exercise 10.4-1.** The assignment $y := 2 * x$ is a refinement by step 3, since $x \ge 0 \Rightarrow 2x = 2x$.

**Exercise 10.4-2.** Take the test $x \ge y$. Step 2 gives the holes $\langle x \ge y,\ z = \max(x, y) \rangle$ and $\langle x < y,\ z = \max(x, y) \rangle$. The first is refined by $z := x$ and the second by $z := y$, both by step 3.

**Exercise 10.4-3.** Replace the constant $n$ in $f = n!$ by a variable $i$. The invariant is $I = (f = (i - 1)! \wedge 1 \le i \le n + 1)$, the test is $i \le n$, and the variant is $t = n + 1 - i$. The program is $f := 1 ; i := 1 ; \texttt{while } i \le n \texttt{ do } f := f * i ; i := i + 1 \texttt{ od}$. The side conditions are those of exercise 10.1-2.

**Exercise 10.4-4.** The time is $2p + 2$, where $p$ counts the $r$ with $(r+1)^2 \le n$. For $n = 0$: no pass, $r = 0$, time $2$. For $n = 1$: one pass, since $1 \le 1$ and $4 > 1$, time $4$. For $n = 15$: $r = 0, 1, 2$, so $3$ passes and time $8$. For $n = 16$: $r = 0, 1, 2, 3$, so $4$ passes and time $10$.

**Exercise 10.4-5.** For $n = 15$ the rows $(l, h, m)$ are $(0, 16, 8)$, $(0, 8, 4)$, $(0, 4, 2)$, $(2, 4, 3)$, and the end is $(3, 4)$. The test $m^2 \le 15$ is false for $8$ and $4$ and true for $2$ and $3$. The invariant $l^2 \le 15 < h^2$ holds at each head: $0 \le 15 < 256$, $0 \le 15 < 64$, $0 \le 15 < 16$, $4 \le 15 < 16$, $9 \le 15 < 16$. The loop makes $4$ passes, the time is $4 \cdot 4 + 4 = 20$, and $r = 3$.

**Exercise 10.4-6.** For $n = 2^j - 1$ the start has $d = h - l = 2^j$. While $d$ is even, $m - l = h - m = d / 2$, so each pass halves $d$ exactly: after $k$ passes $d = 2^{j-k}$, and the loop stops when $d = 1$, after exactly $j$ passes. Since $2^{j-1} \le n < 2^j$ for $j \ge 1$, $\lfloor \log_2 n \rfloor + 1 = j$. The time is $4j + 4$. The check: $n = 15$ has $j = 4$ and time $20$.

**Exercise 10.4-7.** Keep the queue in a ring of $N$ cells. The array is $a[0..N-1]$, with the counters $f$ (the place of the front) and $c$ (the number of values). The abstraction function is $\alpha(a, f, c) = [a[f], a[(f+1) \bmod N], \dots, a[(f + c - 1) \bmod N]]$, and the coupling invariant is $0 \le f < N \wedge 0 \le c \le N$. The operation add $v$ needs $c < N$: it does $a[(f + c) \bmod N] := v ; c := c + 1$, and $\alpha$ of the result is $\alpha$ of the start followed by $v$. The operation remove needs $c > 0$: it does $f := (f + 1) \bmod N ; c := c - 1$, and $\alpha$ of the result is $\alpha$ of the start without its first value. Without the modulo, $f$ only grows. The cells before $f$ are free but out of reach, and after $N$ additions the array is full even if the queue is empty. With the modulo the cells are reused.

**Exercise 10.4-8.** Take the program that does push $v$ four times in a row. For the abstract stack it is correct and gives a list of four values. For the concrete stack with $N = 3$ the fourth push has $k = 3 = N$ and writes $a[3]$, which does not exist. Three pushes are fine, so the least number is $4$.
