---
title: Solutions to Chapter 9
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 9: Hoare logic and loop invariants

### Section 9.1: Assertions and triples

**Exercise 9.1-1.** A run that never ends costs nothing. (a) Valid: $x = 1$ gives $x = 2$. (b) Not valid: the state $x = 1$ satisfies $x > 0$ and ends with $x = 0$. (c) Valid. From $x \ge 0$ the loop stops with $x = 0$. From $x < 0$ it does not stop, so there is nothing to show. (d) Valid: every start with $x \ge 0$ stops with $x = 0$.

**Exercise 9.1-2.** The assertion is $\exists k\,(x = 3k) \wedge ((x \ge 5 \wedge y = x) \vee (x < 5 \wedge y = 5))$.

**Exercise 9.1-3.** Validity passes through a disjunction one way only. Let $\sigma \models P$ and $\langle S, \sigma \rangle \to \tau$. The first triple gives $\tau \models Q$, so $\tau \models Q \vee R$. The converse fails. Take $S = \texttt{skip}$, $P = \mathit{true}$, $Q = (x > 0)$ and $R = (x \le 0)$. The triple $\{\mathit{true}\}\,\texttt{skip}\,\{Q \vee R\}$ is valid, since $Q \vee R$ is $\mathit{true}$, but neither $\{\mathit{true}\}\,\texttt{skip}\,\{Q\}$ nor $\{\mathit{true}\}\,\texttt{skip}\,\{R\}$ is valid.

**Exercise 9.1-4.** From $x \ge 0$ and $y = 3$ it gives $y' = 3 + x$ and keeps $x$, so the strongest postcondition is $x \ge 0 \wedge y = 3 + x$. Equivalently, $y \ge 3$ and $x = y - 3$.

**Exercise 9.1-5.** It is enough to show that no final state exists. Let $W$ be the loop and suppose $\langle W, \sigma \rangle \to \tau$ has a derivation; take a smallest one. The test is $\mathit{true}$, so the rule for a false test does not apply. The rule for a true test needs a derivation of $\langle W, \sigma' \rangle \to \tau$ for some $\sigma'$, and that derivation is smaller, which contradicts the choice. So no $\tau$ exists, the condition of the definition is empty, and the triple is valid for all $P$ and $Q$.

**Exercise 9.1-6.** The variable $x_0$ is tied to the old $x$ only by the precondition. Let $\sigma(x) = x_0$. The assignment gives $\tau(x) = x_0 + 1$, so the first triple is valid. For the second take $\sigma(x) = 0$ and $\sigma(x_0) = 5$. The precondition $\mathit{true}$ holds, and the run ends with $x = 1 \ne 6 = x_0 + 1$.

**Exercise 9.1-7.** Work from the end. After $x := x + 1$ the new $x$ is $x + 1$. After $y := y + x$ the new $y$ is $y + x + 1$. So the final $y$ is $10$ if and only if $x + y = 9$, and the weakest $P$ is $x + y = 9$. The conditions $y + x + 1 = 10$ and $x + y = 9$ agree on all pairs with $-20 \le x, y < 20$.

**Exercise 9.1-8.** For $m = 0$, $n = 6$: the test $b \ne 0$ holds, $r = 0 \bmod 6 = 0$, $a = 6$, $b = 0$, and the loop stops with $a = 6$. For $m = 6$, $n = 0$: the loop does not run and $a = 6$. For $m = n = 0$: $a = 0$. In each case $a = \gcd(m_0, n_0)$, which is $6$, $6$ and $0$ by the convention $\gcd(0, 0) = 0$.

**Exercise 9.1-9.** Take for $Q^*$ exactly the states that the program can reach from $P$: the set of states $\tau$ such that $\langle S, \sigma \rangle \to \tau$ for some $\sigma \models P$. Then $\{P\}\,S\,\{Q^*\}$ is valid by the definition of $Q^*$. If $\{P\}\,S\,\{Q\}$ is valid, each state of $Q^*$ is a final state of a run from a state of $P$, so it satisfies $Q$. So $Q^*$ implies each valid postcondition, and it is the strongest. As a set it is the image of the set of $P$ under the partial function that the program defines. As an assertion of the language of Section 1 it may need quantifiers, but its existence as a set does not depend on that.

### Section 9.2: The rules

**Exercise 9.2-1.** For $e = y - 1$: $y - 1 \le y \wedge y < 2(y - 1)$. The first part is always true and the second is $y > 2$, so the result is equivalent to $y \ge 3$. For $e = x + y$: $x + y \le y \wedge y < 2(x + y)$, which is $x \le 0 \wedge 2x + y > 0$.

**Exercise 9.2-2.** Work backwards from the postcondition. After the last statement the assertion is $x = y_0 \wedge y = x_0$. Before $x := x - y$ it is $x - y = y_0 \wedge y = x_0$. Before $y := x - y$ it is $x - (x - y) = y_0 \wedge x - y = x_0$, which is $y = y_0 \wedge x - y = x_0$. Before $x := x + y$ it is $y = y_0 \wedge (x + y) - y = x_0$, which is $y = y_0 \wedge x = x_0$. This is the precondition, and the composition rule joins the three triples.

**Exercise 9.2-3.** Derive a triple for each branch. Let $Q$ be the postcondition. First branch: $m := x$ has the precondition $x \ge x \wedge x \ge y \wedge (x = x \vee x = y)$, which is $x \ge y$. The assertion $\mathit{true} \wedge x \ge y$ implies it. Second branch: $m := y$ has the precondition $y \ge x \wedge y \ge y \wedge (y = x \vee y = y)$, which is $y \ge x$. The assertion $\mathit{true} \wedge \neg(x \ge y)$ is $x < y$ and implies it. The conditional rule gives the triple.

**Exercise 9.2-4.** The substitution is on the wrong side. Take $P = (x > 5)$ and $x := 0$. The rule would give $\{x > 5\}\ x := 0\ \{0 > 5\}$, and the postcondition is false; the state $x = 6$ is a counterexample. The rule is true when $P$ does not contain $x$, because then $P[e/x] = P$ and an assignment to $x$ does not change the truth of $P$. It is also true for $x := x$.

**Exercise 9.2-5.** The else part may do nothing. The program $\texttt{if } B \texttt{ then } S \texttt{ fi}$ is $\texttt{if } B \texttt{ then } S \texttt{ else skip fi}$. The skip rule gives $\{Q\}\,\texttt{skip}\,\{Q\}$, and consequence with $P \wedge \neg B \Rightarrow Q$ gives $\{P \wedge \neg B\}\,\texttt{skip}\,\{Q\}$. This and $\{P \wedge B\}\,S\,\{Q\}$ are the two premises of the conditional rule.

**Exercise 9.2-6.** The invariant of the loop is $Q$. The premise $\{P\}\,S\,\{Q\}$ and $Q \wedge \neg B \Rightarrow P$ give, by consequence, $\{Q \wedge \neg B\}\,S\,\{Q\}$. The loop rule with the invariant $Q$ and the test $\neg B$ gives $\{Q\}\ \texttt{while } \neg B \texttt{ do } S \texttt{ od}\ \{Q \wedge \neg\neg B\}$, and $Q \wedge \neg\neg B$ implies $Q \wedge B$. Composition with $\{P\}\,S\,\{Q\}$ gives the claim.

**Exercise 9.2-7.** The assignment rule gives the precondition $x \cdot x = 49$, which is $x = 7 \vee x = -7$. The run ends with $x = 49$ exactly from the start states $x = 7$ and $x = -7$.

**Exercise 9.2-8.** The renaming prevents the free $k$ of $e$ from being captured. Take the state $\sigma$ with $\sigma(k) = 2$. The assertion $\exists k\,(k + 1 = 2k)$ does not depend on $\sigma(k)$, since $k$ is bound, and it is true with the witness $k = 1$. The assertion $\exists j\,(k + 1 = 2j)$ in $\sigma$ says that $3$ is even, and it is false. The second is the right $P[k+1/x]$ for $P = \exists k\,(x = 2k)$: the state after $x := k + 1$ has $x = 3$, which is not even.

**Exercise 9.2-9.** The loop rule gives $\{I\}\,W\,\{I \wedge \neg B\}$; consequence with $I \wedge \neg B \Rightarrow Q$ gives $\{I\}\,W\,\{Q\}$.

**Exercise 9.2-10.** The idea is that a variable that $S$ never assigns keeps its value. First a lemma: if $\langle S, \sigma \rangle \to \tau$, then $\tau(v) = \sigma(v)$ for each variable $v$ that $S$ does not assign. The proof is by induction on the derivation. Skip and the rules for the tests change nothing. An assignment changes only its own variable. Composition and the loop pass the claim from the parts to the whole, since a variable that $S_1 ; S_2$ does not assign is assigned by neither part. Now let $\sigma \models P \wedge R$ and $\langle S, \sigma \rangle \to \tau$. Since $\sigma \models P$, $\tau \models Q$. Since $R$ speaks only of variables that $S$ does not assign, $R$ has the same truth in $\sigma$ and $\tau$, so $\tau \models R$. If $S$ assigns a variable of $R$ the lemma fails for that variable. Example: $S = x := x + 1$, $P = \mathit{true}$, $Q = \mathit{true}$, $R = (x = 0)$. The state $x = 0$ ends with $x = 1$, so $R$ is false after.

### Section 9.3: Loop invariants

**Exercise 9.3-1.** The test keeps $i$ from passing $n$, so the invariant is $i \le n$. It holds at the start. If $i \le n$ and $i < n$, then $i + 1 \le n$. At the exit $i \ge n$ and $i \le n$ give $i = n$.

**Exercise 9.3-2.** The invariant is $f = (i-1)! \wedge 1 \le i \le n + 1$. Check 1: $f = 1 = 0!$, and $i = 1 \le n + 1$ since $n \ge 0$. Check 2: let $i \le n$. The body gives $f' = f \cdot i = (i-1)!\, i = i! = (i' - 1)!$ and $i' = i + 1 \le n + 1$. Check 3: $i > n$ and $i \le n + 1$ give $i = n + 1$, so $f = n!$. For each $n = 0, \dots, 9$ a run satisfies the invariant at every test of the loop.

**Exercise 9.3-3.** Take $i = 7$, $n = 5$, $s = 28$. It satisfies $2s = i(i+1)$ (both are $56$) and $i \ge n$, but $2s = 56 \ne 30 = n(n+1)$. The conjunct $i \le n$ together with $i \ge n$ gives $i = n$ and repairs it.

**Exercise 9.3-4.** The invariant is $r^2 \le n$. Check 1: $r = 0$ and $0 \le n$. Check 2: the test $(r + 1)^2 \le n$ gives $r'^2 = (r+1)^2 \le n$. Check 3: the failed test gives $n < (r+1)^2$, and the invariant gives $r^2 \le n$. For each $n$ with $0 \le n < 200$ a run satisfies the invariant at every test.

**Exercise 9.3-5.** What has been added plus what remains is constant: $z + xk = xy \wedge k \ge 0$. Check 1: $z = 0$ and $k = y$, so $z + xk = xy$, and $k = y \ge 0$. Check 2: $z' + xk' = z + x + x(k - 1) = z + xk$, and $k > 0$ gives $k' = k - 1 \ge 0$. Check 3: $k \ge 0$ and $k \le 0$ give $k = 0$, so $z = xy$. In T the cell $14$ holds $z$ and the cell $13$ holds $k$; the invariant of chapter 2, $M[14] = x(y_0 - r)$, is the same relation as $M[14] + x r = x y_0$.

**Exercise 9.3-6.** Subtraction keeps the common divisors. The invariant is $a > 0 \wedge b > 0 \wedge \gcd(a, b) = \gcd(m, n)$. Check 1 is the precondition. Check 2: let $a \ne b$. If $a > b$, the new $a$ is $a - b > 0$, and the pairs $(a, b)$ and $(a - b, b)$ have the same common divisors, so the gcd does not change. If $b > a$ the same holds for $(a, b - a)$. Check 3: $a = b$ gives $\gcd(a, a) = a$, so $a = \gcd(m, n)$.

**Exercise 9.3-7.** Check 3 fails. The exit gives only $k \le 0$. Without $k \ge 0$ the value of $k$ is not known to be $0$, and then $z x^k = a^n$ does not give $z = a^n$. Checks 1 and 2 still hold: the body is entered only when $k > 0$, which gives $k \ge 0$ for it, and the precondition $n \ge 0$ is not used by them.

**Exercise 9.3-8.** Since $x^2 + 2x + 1 = (x+1)^2$, the invariant is $y = x^2 \wedge 0 \le x \le n$. Check 1: $x = y = 0$ and $0 \le n$. Check 2: $y' = y + 2x + 1 = (x+1)^2 = x'^2$ and $x' = x + 1 \le n$ since $x < n$. Check 3: $x \ge n$ and $x \le n$ give $x = n$, so $y = n^2$.

**Exercise 9.3-9.** The table has the rows $(i, a, b)$: $(0,0,1)$, $(1,1,1)$, $(2,1,2)$, $(3,2,3)$, $(4,3,5)$, $(5,5,8)$, $(6,8,13)$, $(7,13,21)$, $(8,21,34)$. The columns are the Fibonacci numbers $a = F_i$ and $b = F_{i+1}$, so the invariant is $a = F_i \wedge b = F_{i+1} \wedge 0 \le i \le n$. Check 1: $F_0 = 0$ and $F_1 = 1$. Check 2: $t = F_i + F_{i+1} = F_{i+2}$, then $a' = F_{i+1}$, $b' = F_{i+2}$, $i' = i + 1 \le n$. Check 3: $i = n$ gives $a = F_n$. The last row has $a = 21 = F_8$.

**Exercise 9.3-10.** Equal sets of divisors have equal largest elements. Let $b > 0$ and $a = qb + r$ with $0 \le r < b$. If $d \mid a$ and $d \mid b$, then $d \mid a - qb = r$. If $d \mid b$ and $d \mid r$, then $d \mid qb + r = a$. So the two pairs have the same set of common divisors. The set is finite and not empty ($1$ is in it), because $b > 0$ bounds each divisor. Its largest element is the gcd of each pair, so the two gcds are equal. The proof uses the definition of the gcd as the largest common divisor and no algorithm.

### Section 9.4: Floyd's method and machine code

**Exercise 9.4-1.** LDA 13 is $113$, SUB 12 is $412$, JN 6 is $706$ and STA 12 is $212$. The word $610$ is JZ 10. With $A = 0$ it jumps to the cell $10$. With $A = 5$ it does not jump and the next cell is the one after it.

**Exercise 9.4-2.** The run takes $50$ units and ends with $M[12] = M[13] = 2 = \gcd(14, 6)$. The values of $a$ are $14, 8, 2$ and then the values of $b$ are $6, 4, 2$: the larger number is reduced twice ($14 - 6 = 8$, $8 - 6 = 2$) and then the smaller twice ($6 - 2 = 4$, $4 - 2 = 2$). So $p = 2$, $q = 2$, and $9 \cdot 2 + 13 \cdot 2 + 6 = 50$. At the first visit of the cell $4$ the state is $A = 8$, $M[12] = 14$, $M[13] = 6$, and $8 = 14 - 6 > 0$. At the first visit of the cell $8$ it is $A = 4$, $M[12] = 2$, $M[13] = 6$, and $4 = 6 - 2$ with $2 < 6$.

**Exercise 9.4-3.** The assertion at the cell $7$ is $K \wedge a < b \wedge A = b$. At the cell $6$, $A = a - b < 0$, so $a < b$. The instruction LDA 13 sets $A = M[13] = b$ and changes no cell, so $K$ stays true. From the cell $7$ to the cell $8$: SUB 12 gives $A = b - a$, and the cells are unchanged. So the assertion at the cell $8$, $K \wedge a < b \wedge A = b - a$, holds.

**Exercise 9.4-4.** The verification condition is: for all integers $a, b$ with $a > 0$, $b > 0$, $\gcd(a, b) = g$, $a - b \ne 0$ and $a - b > 0$, it follows that $a - b > 0$, $b > 0$ and $\gcd(a - b, b) = g$. The first two parts are in the hypothesis. For the third, a common divisor $d$ of $a$ and $b$ divides $a - b$, and a common divisor $d$ of $a - b$ and $b$ divides $(a - b) + b = a$. So the pairs have the same common divisors and the same gcd, which is $g$.

**Exercise 9.4-5.** Let $x = M[12]$ at the start. The assertions are: cell $1$: $A = x$. Cell $2$ (reached when $A \ge 0$): $A = x \wedge x \ge 0$. Cell $4$ (reached when $A < 0$): $A = x \wedge x < 0 \wedge M[12] = x$ and $M[11] = 0$. Cell $5$: $A = 0 \wedge x < 0$. Cell $6$: $A = -x \wedge x < 0$. Cell $3$: $M[13] = x \wedge x \ge 0$. Cell $7$: $M[13] = -x \wedge x < 0$. The steps: STA 13 at the cell $2$ gives $M[13] = A = x$. LDA 11 gives $A = 0$. SUB 12 gives $A = 0 - x = -x$. STA 13 gives $M[13] = -x$. At each HLT, $M[13] = |x|$, since $x \ge 0$ at the cell $3$ and $-x = |x|$ at the cell $7$. For each $x$ with $-60 \le x \le 60$ a run ends with $M[13] = |x|$. The times are $10$ for $x = -5$ and $6$ for $x = 0$ and $x = 7$.

**Exercise 9.4-6.** The paths from the cell $0$ to the cell $3$ are the sequences $0, 1, 2, (1, 2)^k, 3$ with $k \ge 0$. There is one for each $k$, so infinitely many. The path with $k$ turns executes LDA 12 and JN $k + 1$ times, and JN is taken $k$ times and not taken once. The proof of the theorem takes the part of the run between two visits of cut points as one path and uses its verification condition, and infinitely many paths give no finite list of conditions to check. For this program each turn of the cycle does the same thing, so a condition for $k = 0$ and one for the turn are enough in this case, but the theorem does not say it.

**Exercise 9.4-7.** Start with $M[13] = r \ge 1$, $M[14] = x(y_0 - r)$. After the eight instructions the values are: LDA 13: $A = r$. JZ: not taken since $r \ne 0$. SUB 15: $A = r - 1$. STA 13: $M[13] = r - 1$. LDA 14: $A = x(y_0 - r)$. ADD 12: $A = x(y_0 - r + 1)$. STA 14: $M[14] = x(y_0 - (r - 1))$. JMP 0: $p = 0$. The assertion at $0$ holds with $r - 1$. For $x = 7$, $y_0 = 2$ the visits of the cell $0$ are rows $1, 9, 17$ of the run. Row $1$: $M[13] = 2$, $M[14] = 0 = 7 \cdot 0$. Row $9$: $M[13] = 1$, $M[14] = 7 = 7 \cdot 1$. Row $17$: $M[13] = 0$, $M[14] = 14 = 7 \cdot 2$. Each agrees with $M[14] = x(y_0 - M[13])$.
