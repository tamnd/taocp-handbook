---
title: Solutions to Chapter 8
sources: [Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 8: Operational semantics

### Section 8.1: The while language

**Exercise 8.1-1.** $x \cdot x - y = 9 - 5 = 4$.

**Exercise 8.1-2.** The test $x < y$ is $2 < 0$, which is false, so $\neg(x < y)$ is true. The test $y = 0$ is true. So the conjunction is true.

**Exercise 8.1-3.** The last update of $x$ wins, so $x = 4$, $y = 3$ and $z = 7$.

**Exercise 8.1-4.** Two states are equal when they agree at each $z$. If $z \ne x$ and $z \ne y$, both sides give $\sigma(z)$. If $z = x$, both give $v$, since $x \ne y$ means the update of $y$ does not touch $x$. If $z = y$, both give $w$. For the second claim, $\sigma[x \mapsto v][x \mapsto w]$ gives $w$ at $x$ and $\sigma(z)$ elsewhere, which is $\sigma[x \mapsto w]$.

**Exercise 8.1-5.** Induction on $b$. For $e_1 < e_2$ and $e_1 = e_2$ the value depends on the values of two expressions, and these depend only on their variables (the theorem on expressions, an induction on $e$ with the cases of a numeral, a variable and an operation). For $\neg b_1$ and $b_1 \wedge b_2$ the hypothesis gives the claim for $b_1$ and $b_2$, and $\text{vars}(b) = \text{vars}(b_1) \cup \text{vars}(b_2)$.

**Exercise 8.1-6.** $e[t/x] = (y - 1) \cdot y + (y - 1)$, which under $\sigma$ is $3 \cdot 4 + 3 = 15$. On the other side $\llbracket t \rrbracket\sigma = 3$, and $e$ under $\sigma[x \mapsto 3]$ is $3 \cdot 4 + 3 = 15$. The two agree.

**Exercise 8.1-7.** Induct on $e$. For a numeral, $e[t/x] = e$ and $\text{vars} = \emptyset$. For a variable $y \ne x$, $e[t/x] = y \in \text{vars}(e) \setminus \{x\}$. For $e = x$, $e[t/x] = t$ and $\text{vars}(t)$ is in the right side. For $e_1 \circ e_2$ the variables are the union of the two sets, and each lies in the right side by the hypothesis.

**Exercise 8.1-8.** The assignments are to $x$ and $y$, so $\text{change}(S) = \{x, y\}$. The statement reads $y$ (in $y + 1$ and in the body), $x$ and $z$ (in the test), so it reads $\{x, y, z\}$.

**Exercise 8.1-9.** Run $S$ once and then loop while $b$ is false: $S ; \text{while } \neg b \text{ do } S$.

**Exercise 8.1-10.** De Morgan's law gives $\text{if } \neg(\neg b_1 \wedge \neg b_2) \text{ then } S_1 \text{ else } S_2$, since $\neg(\neg b_1 \wedge \neg b_2)$ is true if and only if $b_1$ or $b_2$ is true.

**Exercise 8.1-11.** The order on the integers is total: exactly one of $e_1 < e_2$, $e_1 = e_2$ and $e_2 < e_1$ holds. So $e_1 \le e_2$ is true if and only if $e_2 < e_1$ is not.

**Exercise 8.1-12.** By the definition of the update, $\sigma[x \mapsto v](y) = \sigma(y)$ for $y \ne x$. If $x \notin \text{vars}(e)$, the two states agree on each variable of $e$, so by the theorem on the variables of an expression the two values are equal.

### Section 8.2: Small step semantics

**Exercise 8.2-1.** Two steps. $\langle x := x + 1 ; y := x \cdot 2, (3, 0) \rangle \to \langle y := x \cdot 2, (4, 0) \rangle$ (rules 3 and 2, with $E ; S_2 = S_2$), then $\to \langle E, (4, 8) \rangle$ (rule 2).

**Exercise 8.2-2.** The values of $x$ are $5, 3, 1, -1$, so there are three passes. Each pass takes $3$ steps (while, if true, and the assignment, which leaves $E ; W = W$), so $9$ steps. The last test takes while, if false, skip: $3$ steps. The total is $12$.

**Exercise 8.2-3.** The values of $x$ are $0, 3, 6, 9, 12$. Four passes take $12$ steps and the last test takes $3$, so $15$ steps. The final state has $x = 12$.

**Exercise 8.2-4.** Only rule 3 has the shape $S_1 ; S_2$, so the two steps of $\gamma = \langle S_1 ; S_2, \sigma \rangle$ come from two premises $\langle S_1, \sigma \rangle \to \langle S_1', \sigma' \rangle$ and $\langle S_1, \sigma \rangle \to \langle S_1'', \sigma'' \rangle$. The statement $S_1$ is smaller in the tree, so the induction hypothesis gives $S_1' = S_1''$ and $\sigma' = \sigma''$. Then the two results $\langle S_1' ; S_2, \sigma' \rangle$ and $\langle S_1'' ; S_2, \sigma'' \rangle$ are equal.

**Exercise 8.2-5.** Rule 3 applies at every step because no intermediate statement is $E$. Induction on $k$; for $k = 0$ the claim is the identity. For $k > 0$ the first step is $\langle S_1, \sigma \rangle \to \langle S_1^1, \sigma^1 \rangle$ with $S_1^1 \ne E$, since otherwise the run would stop there and end in $E$. By rule 3 the same step gives $\langle S_1 ; S_2, \sigma \rangle \to \langle S_1^1 ; S_2, \sigma^1 \rangle$, and the induction hypothesis gives the other $k - 1$ steps.

**Exercise 8.2-6.** If $S_1 = E$ the configuration is $\langle S_2, \sigma \rangle$ and the hypothesis for the smaller $S_2$ applies. Otherwise $S_1 \ne E$ and, by the hypothesis, $\langle S_1, \sigma \rangle$ has a step to $\langle S_1', \sigma' \rangle$. By rule 3 the sequence has the step to $\langle S_1' ; S_2, \sigma' \rangle$. If $S_1' = E$ the target is $\langle E ; S_2, \sigma' \rangle = \langle S_2, \sigma' \rangle$, which is still a configuration. So no sequence $S_1 ; S_2$ is stuck.

**Exercise 8.2-7.** Let $W = \text{while true do skip}$ and $I$ its if. The run is $W \to I \to (\text{skip} ; W) \to W$, since the step from $\text{skip} ; W$ gives $E ; W = W$. Each configuration has a step and the run returns to $W$, so it is infinite with period $3$.

**Exercise 8.2-8.** Prove the claim for the loop $F$ first, for every $y$. Claim: $\langle F, (x = k, y = m) \rangle \to^{4k + 3} \langle E, (0, m \cdot k!) \rangle$. For $k = 0$: while, if false, skip are $3$ steps. For $k > 0$: while, if true, then the body $y := y \cdot x ; x := x - 1$ takes $2$ steps, and it leaves $F$ with $x = k - 1$ and $y = m k$. That is $4$ steps, then $4(k-1) + 3$ steps, with $y = m k (k-1)! = m \cdot k!$. With the first assignment, the total is $4n + 4$ steps, with $y = n!$. For $n = 4$: $20$ steps, $y = 24$.

**Exercise 8.2-9.** By determinism each configuration has at most one step, so the run from $\gamma$ is one sequence. A run that ends in $E$ is a prefix of it that ends in a configuration with $E$. As $E$ has no step, the sequence stops there, so two such prefixes are equal: the same $\tau$ and the same length.

**Exercise 8.2-10.** Let $\langle S_1, \sigma \rangle \to^k \langle E, \tau \rangle$, with $k = \text{steps}(S_1, \sigma)$. By the lemma on a run of the first part, $\langle S_1 ; S_2, \sigma \rangle \to^k \langle S_2, \tau \rangle$, and the run of $S_2$ from $\tau$ to $E$ takes $\text{steps}(S_2, \tau)$ steps. The two together are a run of $S_1 ; S_2$ to $E$ of length $k + \text{steps}(S_2, \tau)$, and by Exercise 9 it is the only one.

**Exercise 8.2-11.** The if takes $2$ steps: the if rule and the assignment. The loop $\text{while false do } S$ takes $3$ steps: while, if false, skip. This holds for each $S$, since $S$ does not run.

**Exercise 8.2-12.** Prove the claim for one step, by induction on its derivation, and then induct on the length of the run. The claim for a step $\langle S, \sigma \rangle \to \langle S', \sigma' \rangle$ is that $\text{change}(S') \subseteq \text{change}(S)$ and $\sigma'(y) = \sigma(y)$ for $y \notin \text{change}(S)$. Rules 1, 4, 5 and 6 leave the state alone, and their $S'$ is $E$, a part of $S$, or the unfolding of the loop, whose assignments are those of the loop. Rule 2 changes only $x \in \text{change}(S)$ and gives $S' = E$. Rule 3 follows from the claim for its premise, since $\text{change}(S_1' ; S_2) = \text{change}(S_1') \cup \text{change}(S_2)$. So a variable outside $\text{change}(S)$ keeps its value in the first step and stays outside $\text{change}(S')$ for the rest of the run.

### Section 8.3: Big step semantics

**Exercise 8.3-1.** Rule 2 gives $\langle x := x + 1, (3) \rangle \Downarrow (4)$ and $\langle x := x \cdot 2, (4) \rangle \Downarrow (8)$. Rule 3 joins them: $\langle x := x + 1 ; x := x \cdot 2, (3) \rangle \Downarrow (8)$.

**Exercise 8.3-2.** Build the tree from the inside out. The states are $(2, \cdot)$, $(2, 0)$, $(2, 2)$, $(1, 2)$, $(1, 3)$, $(0, 3)$. The root is rule 3 with the premises $y := 0$ (rule 2, height $1$) and the loop. The loop at $x = 2$ is rule 7 with the body (rule 3 over two rule 2, height $2$) and the loop at $x = 1$, which is rule 7 with the body and the loop at $x = 0$, rule 6 (height $1$). The heights are $1$ for $x = 0$, $1 + \max(2, 1) = 3$ for $x = 1$, $1 + \max(2, 3) = 4$ for $x = 2$ and $1 + \max(1, 4) = 5$ for the root. The height is $5$.

**Exercise 8.3-3.** Let $W$ be the loop, with two derivations of rule 7: $\langle S, \sigma \rangle \Downarrow \rho_1$ and $\langle W, \rho_1 \rangle \Downarrow \tau_1$, and $\langle S, \sigma \rangle \Downarrow \rho_2$ and $\langle W, \rho_2 \rangle \Downarrow \tau_2$. The first premises are smaller than the root, so by the hypothesis $\rho_1 = \rho_2$. Then the second premises have the same start and are smaller than the root, and the hypothesis gives $\tau_1 = \tau_2$. Rule 6 cannot also apply, since its test is false and the test of rule 7 is true.

**Exercise 8.3-4.** Rule 3 is the only rule for a sequence, so it can be undone and redone. Let $\langle (S_1 ; S_2) ; S_3, \sigma \rangle \Downarrow \tau$. Rule 3 gives $\rho$ with $\langle S_1 ; S_2, \sigma \rangle \Downarrow \rho$ and $\langle S_3, \rho \rangle \Downarrow \tau$, and again $\rho_1$ with $\langle S_1, \sigma \rangle \Downarrow \rho_1$ and $\langle S_2, \rho_1 \rangle \Downarrow \rho$. Then rule 3 gives $\langle S_2 ; S_3, \rho_1 \rangle \Downarrow \tau$ and $\langle S_1 ; (S_2 ; S_3), \sigma \rangle \Downarrow \tau$. The converse takes the same steps in the other order.

**Exercise 8.3-5.** From $x = v$, rule 2 gives $x = v + 1$ and again $x = v + 2$, joined by rule 3. The second statement gives $x = v + 2$ by rule 2. No other variable changes, and by determinism each result is the only one, so the two relate each $\sigma$ to the same $\tau$.

**Exercise 8.3-6.** Induct on the height. Rule 4: $\langle S_1, \sigma \rangle \Downarrow \tau$ with $y \notin \text{change}(S_1)$, because $\text{change}(\text{if}) = \text{change}(S_1) \cup \text{change}(S_2)$, so $\tau(y) = \sigma(y)$ by the hypothesis. Rule 7: $y \notin \text{change}(S) = \text{change}(\text{while})$, so $\rho(y) = \sigma(y)$ for the body and $\tau(y) = \rho(y)$ for the loop (the second premise has a smaller height). So $\tau(y) = \sigma(y)$.

**Exercise 8.3-7.** A derivation of the loop would contain a smaller derivation of the same claim. Let $W = \text{while true do skip}$, and prove by induction on $h$ that no derivation of $\langle W, \sigma \rangle \Downarrow \tau$ has height $h$, for any $\sigma$ and $\tau$. Since the test is true, only rule 7 can end one. Its first premise gives $\rho = \sigma$, because skip does not change the state, so its second premise is a derivation of $\langle W, \sigma \rangle \Downarrow \tau$ of height below $h$, which the induction hypothesis excludes.

**Exercise 8.3-8.** Induct on the height of the derivation, for all $\sigma_1$. The difficulty is that a part of $S$ sees only some of the variables of $S$. Two facts deal with it: by Exercise 8.1-5 each expression and test of $S$ has the same value in $\sigma$ and in $\sigma_1$, so the same rule applies to both, and by Theorem P7.8.43 a part leaves alone every variable outside its change set. Rules 1 and 6 give $\tau_1 = \sigma_1$, and rule 2 writes the same value at $x$ in both states. For rule 3, the hypothesis for $S_1$ gives $\rho_1$ agreeing with $\rho$ on $\text{vars}(S_1)$, and a variable $y$ of $S_2$ not in $\text{vars}(S_1)$ is outside $\text{change}(S_1)$, so $\rho_1(y) = \sigma_1(y) = \sigma(y) = \rho(y)$. Hence the hypothesis for $S_2$ applies and gives $\tau_1$ agreeing with $\tau$ on $\text{vars}(S_2)$; a variable $y$ of $S_1$ not in $\text{vars}(S_2)$ is outside $\text{change}(S_2)$, so $\tau_1(y) = \rho_1(y) = \rho(y) = \tau(y)$. Rules 4, 5 and 7 go the same way: the part that runs agrees on its own variables by the hypothesis, and every other variable of $S$ is outside its change set.

**Exercise 8.3-9.** Let $\langle S_1 ; S_2, \sigma \rangle \Downarrow \tau$. The only rule is rule 3, so there is $\rho$ with $\langle S_1, \sigma \rangle \Downarrow \rho$ and $\langle S_2, \rho \rangle \Downarrow \tau$. By $S_1 \sim S_1'$, $\langle S_1', \sigma \rangle \Downarrow \rho$, and rule 3 gives $\langle S_1' ; S_2, \sigma \rangle \Downarrow \tau$. The other direction and the second claim use the same argument.

**Exercise 8.3-10.** Let $T$ be $\text{if } b \text{ then } (S ; W) \text{ else skip}$ with $W$ the loop. If $b$ is false in $\sigma$, $\langle W, \sigma \rangle \Downarrow \sigma$ by rule 6, and $\langle T, \sigma \rangle \Downarrow \sigma$ by rule 5 with $\langle \text{skip}, \sigma \rangle \Downarrow \sigma$. No other result exists for either, by determinism. If $b$ is true, $\langle W, \sigma \rangle \Downarrow \tau$ holds only by rule 7, and $\langle T, \sigma \rangle \Downarrow \tau$ only by rule 4 and then rule 3 for $S ; W$; both need exactly a $\rho$ with $\langle S, \sigma \rangle \Downarrow \rho$ and $\langle W, \rho \rangle \Downarrow \tau$.

**Exercise 8.3-11.** Let $\langle S_1 ; S_2, \sigma \rangle \to \langle S_2, \sigma' \rangle$ come from rule 3 with the premise $\langle S_1, \sigma \rangle \to \langle E, \sigma' \rangle$, and let $\langle S_2, \sigma' \rangle \Downarrow \tau$. Rule 1 gives $\langle E, \sigma' \rangle \Downarrow \sigma'$, so the hypothesis on the step of $S_1$ gives $\langle S_1, \sigma \rangle \Downarrow \sigma'$. Then rule 3 gives $\langle S_1 ; S_2, \sigma \rangle \Downarrow \tau$.

**Exercise 8.3-12.** Let $f(k)$ count the rule instances for the loop at $x = k$: $f(0) = 1$ (rule 6), and $f(k) = 1 + 3 + f(k - 1)$ (rule 7, and the body with one rule 3 and two rule 2). So $f(k) = 4k + 1$. The program adds the rule 3 at the root and the rule 2 for $y := 0$, so $4n + 3$ instances. The small step run has $1 + 4n + 3 = 4n + 4$ steps. Each pass is $4$ steps and $4$ instances. At the end the false test takes $3$ steps (while, if false, skip) but one instance of rule 6, which is $2$ more steps. The root rule 3 is one instance with no step of its own, which is $1$ less. The net difference is $1$.

### Section 8.4: From the machine to the language

**Exercise 8.4-1.** The words are $117, 419, 216$ at the addresses $5, 6, 7$. They do not change: none of the words of an assignment has an address of the code.

**Exercise 8.4-2.** Fix the addresses: $a_1 = 3 + 1 + 2 = 6$, $a_2 = 6 + 2 + 1 = 9$, $z = 11$. The words are $117, 706, 509, 118, 216, 511, 119, 216$ at the addresses $3$ to $10$.

**Exercise 8.4-3.** The code is $117, 703, 507, 117, 319, 217, 500$, followed by HLT at $7$. A pass takes $2 + 1 + 2 + 2 + 2 + 1 = 10$, so the arrivals at the address $0$ are at the times $0, 10, 20, 30$ with $n = -3, -2, -1, 0$. The last test ends at $35$, with HLT.

**Exercise 8.4-4.** The code has $\text{ld}(e)$ ($\ell(e)$ words), the two jumps, the body, and the jump back. That is $\ell(e) + 2 + \text{len}(S_1) + 1$ words. The first word after the code is at $s + \text{len}$, which is $a_1 + \text{len}(S_1) + 1 = z$ with $a_1 = s + \ell(e) + 2$.

**Exercise 8.4-5.** Induction on $S$, using $\ell(e) \le 2$. Skip has $0 \le 6$. An assignment has at most $3$. A sequence has $\text{len} \le 6 k_1 + 6 k_2 \le 6 (k_1 + k_2 + 1)$. A conditional has at most $2 + 3 + \text{len}(S_1) + \text{len}(S_2) \le 5 + 6(k_1 + k_2) \le 6(k_1 + k_2 + 1)$, and a loop is the same with one part.

**Exercise 8.4-6.** The statement $s := s + n$ takes LDA $2$, ADD $2$, STA $2$, so $6u$, and $n := n - 1$ takes $6u$. One pass of the loop takes LDA $2$, JZ $1$, JMP $1$, the body $12$ and JMP $1$, so $17u$. The run for $x = n$ takes $4 + 17n + 4 = 17n + 8$: the first assignment takes $4$, and the last test takes $2 + 1 + 1$ with HLT. For $n = 3$ it is $59$.

**Exercise 8.4-7.** Each value of the test sends the machine to one part, and the induction hypothesis runs that part. By the safety, $\text{ld}(e)$ gives $A = v$ without a fault. The test $e \ne 0$ is true when $v \ne 0$; then JZ is not taken and JMP $t_2 = a_1$ is, so $p = a_1$ and the state still matches $\sigma$. The hypothesis for $S_1$ takes the machine to $a_1 + \text{len}(S_1)$, where JMP $z$ takes it to $z$. The test is false when $v = 0$; then JZ is taken to $t_1 = a_2$, and the hypothesis for $S_2$ takes the machine to $a_2 + \text{len}(S_2) = z$.

**Exercise 8.4-8.** If a variable has a code cell, a STA changes an instruction. If it has the cell of a numeral, a STA changes that numeral. Example: $x := 5 ; y := y + 1$ with $\text{cell}(x) = \text{cell}(1)$. The first assignment makes the cell of the numeral $1$ hold $5$, so the second adds $5$ and not $1$.

**Exercise 8.4-9.** Take $x := x + x$ from $x = 600$. The value is $1200$ in the semantics. On S8 the ADD gives $A = 1200$, outside $[-999, 999]$, and the machine faults.

**Exercise 8.4-10.** The code of the first statement is $\text{ld}(e)$, JZ, JMP, $\text{code}(S_1)$, JMP $z$, $\text{code}(S_2)$. The code of the second is $\text{ld}(e)$, JZ, JMP, $\text{code}(S_2)$, JMP $z$, $\text{code}(S_1)$, with the targets $(a_2, a_1)$ of the test $e \ne 0$. Both lengths are $\ell(e) + 3 + \text{len}(S_1) + \text{len}(S_2)$. Let $T_e$ be the time of $\text{ld}(e)$ and $T_1$, $T_2$ the times of the two parts. For $e = 0$ both take JZ ($1u$) to $S_1$, and the time is $T_e + 1 + T_1 + 1$ in the first, where JMP $z$ follows $S_1$, and $T_e + 1 + T_1$ in the second, where $S_1$ comes last. For $e \ne 0$ both run JZ, not taken ($1u$), and JMP ($1u$) to $S_2$, and the time is $T_e + 2 + T_2$ in the first, where $S_2$ comes last, and $T_e + 3 + T_2$ in the second. The two codes have the same length, and each saves $1u$ in the case whose part comes last.

**Exercise 8.4-11.** For a sum of three operands, $\text{ld}(e)$ is LDA of $o_1$, then ADD of $o_2$ and of $o_3$, with $\ell(e) = 3$. A conditional or loop now has at most $3 + 3 = 6$ words besides its parts, so the induction of Exercise 5 still gives $\text{len}(S) \le 6k$. The theorem needs the safety condition for the partial sum too: $o_1 + o_2$ must be in $[-999, 999]$.

**Exercise 8.4-12.** Induction on the number $m \ge 1$ of arrivals at the address $s$ before the machine reaches $z = s + \text{len}(W)$. At the first arrival the machine runs $\text{ld}(e)$ and the jump. If the test is false, it goes to $z$ and halts with the state unchanged, and rule 6 gives $\langle W, \sigma \rangle \Downarrow \sigma$. If the test is true, it enters the body at $a_1$. The hypothesis on the body gives $\langle S_1, \sigma \rangle \Downarrow \rho$ for the state $\rho$ matched by the machine at the word JMP $s$. That jump takes the machine to $s$ again with $m - 1$ arrivals left, so the induction hypothesis gives $\langle W, \rho \rangle \Downarrow \tau$. Rule 7 joins the two.
