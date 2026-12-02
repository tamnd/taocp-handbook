---
title: Small step semantics
follows: "1.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Small step semantics

### Statement

To run a program is to repeat one small action. The step function of chapter 2 does this for a machine; here the same is done for the while language. A *configuration* records what is left to run and the current state, one step performs the first action of what is left, and a run is a sequence of steps.

**Definition P7.8.22 (configuration and step).** Let $E$ be the *empty program*, which stands for "nothing is left to run". A *configuration* is a pair $\langle S, \sigma \rangle$ of a statement or $E$ and a state. By convention $E ; S_2 = S_2$, so that a sequence whose first part has ended is the second part. The relation $\langle S, \sigma \rangle \to \langle S', \sigma' \rangle$ is the least relation that satisfies these rules.

1. (skip) $\langle \text{skip}, \sigma \rangle \to \langle E, \sigma \rangle$.
2. (assign) $\langle x := e, \sigma \rangle \to \langle E, \sigma[x \mapsto \llbracket e \rrbracket\sigma] \rangle$.
3. (seq) If $\langle S_1, \sigma \rangle \to \langle S_1', \sigma' \rangle$ then $\langle S_1 ; S_2, \sigma \rangle \to \langle S_1' ; S_2, \sigma' \rangle$.
4. (if true) If $\llbracket b \rrbracket\sigma$ is true then $\langle \text{if } b \text{ then } S_1 \text{ else } S_2, \sigma \rangle \to \langle S_1, \sigma \rangle$.
5. (if false) If $\llbracket b \rrbracket\sigma$ is false then $\langle \text{if } b \text{ then } S_1 \text{ else } S_2, \sigma \rangle \to \langle S_2, \sigma \rangle$.
6. (while) $\langle \text{while } b \text{ do } S, \sigma \rangle \to \langle \text{if } b \text{ then } (S ; \text{while } b \text{ do } S) \text{ else skip}, \sigma \rangle$.

Rule 6 does not run the loop; it unfolds it by one pass. There is no rule for $E$, so a configuration $\langle E, \sigma \rangle$ has no step.

**Example P7.8.23.** Here rule 3 lets the first part of a sequence move. First $\langle x := x + 1, (x = 3) \rangle \to \langle E, (x = 4) \rangle$ by rule 2. The statement $x := x + 1 ; y := x$ takes two steps from $(x = 3, y = 0)$: first $\langle y := x, (x = 4, y = 0) \rangle$ by rules 3 and 2, then $\langle E, (x = 4, y = 4) \rangle$ by rule 2.

**Example P7.8.24.** For $x := 1 ; \text{skip}$, the first step uses rule 3 with the premise of rule 2, and the result is $\langle E ; \text{skip}, \sigma[x \mapsto 1] \rangle = \langle \text{skip}, \sigma[x \mapsto 1] \rangle$.

**Definition P7.8.25 (run).** Write $\gamma \to^k \gamma'$ if there is a sequence of $k$ steps from the configuration $\gamma$ to $\gamma'$, and $\gamma \to^* \gamma'$ if $\gamma \to^k \gamma'$ for some $k \ge 0$. A configuration is *terminal* or in *normal form* if it has no step. A run *terminates* if it reaches a normal form, and it *diverges* if it is infinite.

**Example P7.8.26.** The table follows $P_{\text{sum}}$ from $x = 2$. Let $W$ be the loop $\text{while } \neg(x = 0) \text{ do } B$ with $B = (y := y + x ;\ x := x - 1)$ and let $I$ be $\text{if } \neg(x = 0) \text{ then } (B ; W) \text{ else skip}$. The table has the configuration after each step, and the state is $(x, y)$.

| step | statement left | state $(x, y)$ | rule |
|---|---|---|---|
| 0 | $y := 0 ; W$ | $(2, \cdot)$ | start |
| 1 | $W$ | $(2, 0)$ | assign |
| 2 | $I$ | $(2, 0)$ | while |
| 3 | $B ; W$ | $(2, 0)$ | if true |
| 4 | $x := x - 1 ; W$ | $(2, 2)$ | assign (in seq) |
| 5 | $W$ | $(1, 2)$ | assign (in seq) |
| 6 | $I$ | $(1, 2)$ | while |
| 7 | $B ; W$ | $(1, 2)$ | if true |
| 8 | $x := x - 1 ; W$ | $(1, 3)$ | assign |
| 9 | $W$ | $(0, 3)$ | assign |
| 10 | $I$ | $(0, 3)$ | while |
| 11 | skip | $(0, 3)$ | if false |
| 12 | $E$ | $(0, 3)$ | skip |

The run has $12$ steps and ends with $y = 3 = 1 + 2$. The symbol $\cdot$ stands for a value that no step reads.

**Example P7.8.27.** A run need not end. The run of $\text{while true do skip}$ from any state $\sigma$ is $\langle W_0, \sigma \rangle \to \langle I_0, \sigma \rangle \to \langle \text{skip} ; W_0, \sigma \rangle \to \langle W_0, \sigma \rangle \to \dots$, with $I_0 = \text{if true then (skip} ; W_0) \text{ else skip}$. The configuration $\langle W_0, \sigma \rangle$ comes back after $3$ steps, so the run is infinite.

Is the next configuration decided by the present one? It is.

**Theorem P7.8.28 (determinism).** If $\gamma \to \gamma_1$ and $\gamma \to \gamma_2$ then $\gamma_1 = \gamma_2$.

*Proof.* Let $\gamma = \langle S, \sigma \rangle$. The shape of $S$ nearly chooses the rule, and the only recursive rule is rule 3. The proof is by induction on the tree of $S$. At most one rule has the shape of $S$ in its conclusion, except for the rules 4 and 5, which have the same shape and different premises, and the premises exclude each other: $\llbracket b \rrbracket\sigma$ is true or it is false, not both. For skip, assign, if and while, the conclusion of the rule gives the result with no choice. For $S = S_1 ; S_2$ only rule 3 applies. The premise gives $\langle S_1, \sigma \rangle \to \langle S_1', \sigma_1 \rangle$ and $\langle S_1, \sigma \rangle \to \langle S_1'', \sigma_2 \rangle$ for the two steps. By the induction hypothesis for $S_1$, $S_1' = S_1''$ and $\sigma_1 = \sigma_2$. So the two results $\langle S_1' ; S_2, \sigma_1 \rangle$ and $\langle S_1'' ; S_2, \sigma_2 \rangle$ are equal. $\square$

**Example P7.8.29.** In the run of $P_{\text{sum}}$ above there is no choice at any step, since each configuration has one next configuration. By determinism, the same holds for every run.

A run stops only where it should.

**Theorem P7.8.30 (no stuck state).** A configuration $\langle S, \sigma \rangle$ with $S \ne E$ has a step. So the normal forms are exactly the configurations $\langle E, \sigma \rangle$.

*Proof.* Induction on the tree of $S$. For skip, assign and while, a rule applies at once, since the value of an expression and of a test exists in each state. For an if, the test is true or it is false, so one of the rules 4 and 5 applies. For $S = S_1 ; S_2$ with $S_1 \ne E$ (the form $E ; S_2$ is just $S_2$), the induction hypothesis gives a step of $\langle S_1, \sigma \rangle$, and rule 3 gives a step of $S$. The configuration $\langle E, \sigma \rangle$ has no rule. $\square$

**Example P7.8.31.** By the theorem, a run either ends in a configuration $\langle E, \tau \rangle$ or goes on for ever; it never stops in the middle, with a statement left and no step. A machine may fault, but the language has no fault, since the values are integers without a bound.

If the first part of a sequence runs to the end, the sequence takes as many steps to reach the second part.

**Lemma P7.8.32 (a run of the first part).** If $\langle S_1, \sigma \rangle \to^k \langle E, \tau \rangle$ then $\langle S_1 ; S_2, \sigma \rangle \to^k \langle S_2, \tau \rangle$.

*Proof.* By induction on $k$. If $k = 0$ then $S_1 = E$, and $E ; S_2 = S_2$. If $k > 0$, the first step is $\langle S_1, \sigma \rangle \to \langle S_1', \sigma' \rangle \to^{k-1} \langle E, \tau \rangle$. By rule 3, $\langle S_1 ; S_2, \sigma \rangle \to \langle S_1' ; S_2, \sigma' \rangle$, and by the induction hypothesis $\langle S_1' ; S_2, \sigma' \rangle \to^{k-1} \langle S_2, \tau \rangle$. $\square$

**Example P7.8.33.** Here $\langle x := 1, \sigma \rangle \to^1 \langle E, \sigma[x \mapsto 1] \rangle$, so $\langle x := 1 ; y := 2, \sigma \rangle \to^1 \langle y := 2, \sigma[x \mapsto 1] \rangle$.

The lemma gives the exact cost of $P_{\text{sum}}$.

**Theorem P7.8.34 (the steps of $P_{\text{sum}}$).** For $n \ge 0$, the run of $P_{\text{sum}}$ from a state with $x = n$ terminates in $4n + 4$ steps in a state with $x = 0$ and $y = n(n+1)/2$.

*Proof.* The claim on the loop is proved first, for every initial $y$, and the initial assignment is added at the end. Let $\sigma$ have $x = k$ and $y = m$. Claim: $\langle W, \sigma \rangle \to^{4k + 3} \langle E, \sigma' \rangle$ with $\sigma'(x) = 0$ and $\sigma'(y) = m + k(k+1)/2$, for each $k \ge 0$. Induction on $k$. For $k = 0$ the test $\neg(x = 0)$ is false, and the three steps are $W \to I$ (rule 6), $I \to \text{skip}$ (rule 5) and $\text{skip} \to E$. This is $4 \cdot 0 + 3 = 3$ steps, and the state is unchanged, with $y = m + 0$. For $k > 0$ the test is true. The steps $W \to I$ and $I \to B ; W$ take $2$ steps. The body $B = (y := y + x ; x := x - 1)$ takes $2$ steps, by the lemma on the first part, to $\langle W, \sigma'' \rangle$ with $x = k - 1$ and $y = m + k$ (the second assignment of the body is reached through rule 3 with the statement $W$ after it). The induction hypothesis for $k - 1$ and $m + k$ gives $4(k-1) + 3$ steps to a state with $x = 0$ and $y = m + k + (k-1)k/2 = m + k(k+1)/2$. The total is $4 + 4(k-1) + 3 = 4k + 3$. The first statement $y := 0$ takes $1$ step to $\langle W, \sigma[y \mapsto 0] \rangle$, so $P_{\text{sum}}$ takes $1 + 4n + 3 = 4n + 4$ steps and gives $y = n(n+1)/2$. $\square$

**Example P7.8.35.** For $n = 2$ the theorem gives $12$ steps and $y = 3$, as in the table. For $n = 5$ it gives $24$ steps and $y = 15$. For $n = 0$ it gives $4$ steps: $y := 0$, then the three steps of the test.

### Examples

**A conditional.** Let $S = \text{if } x < y \text{ then } z := x \text{ else } z := y$ and $\sigma = (x = 6, y = 4, z = 0)$. Step 1: the test $6 < 4$ is false, so $\langle z := y, \sigma \rangle$. Step 2: $\langle E, (x = 6, y = 4, z = 4) \rangle$. The result is the minimum, and the run takes $2$ steps in all.

**A loop with a count.** Let $S = \text{while } 0 < x \text{ do } x := x - 2$ from $x = 5$. The values of $x$ at the test are $5, 3, 1, -1$. Each pass takes $3$ steps (the loop rule, the if rule, the assignment), so $3$ passes take $9$ steps. The last test gives $x = -1$, which makes $0 < x$ false, and takes the $3$ steps of the false branch (rule 6, rule 5, skip). The total is $12$ steps, and the final state has $x = -1$.

**A count of the steps of a loop.** A loop whose test is true $p$ times and whose body takes $c$ steps runs $p(c + 2) + 3$ steps: each pass takes the loop rule, the if rule and the $c$ steps of the body, and the last test takes $3$ steps. For the example above, $c = 1$ and $p = 3$ give $3 \cdot 3 + 3 = 12$.

### Exercises

Exercises 1 to 3 and 11 count steps by hand. Exercises 4 and 6 write out the sequence cases of the two theorems, and 5, 9, 10 and 12 prove general properties of runs. Exercise 8 applies Theorem P7.8.34 to a second loop.

1. [10] Give all the steps of $x := x + 1 ; y := x \cdot 2$ from $(x = 3, y = 0)$.
2. [15] Run $\text{while } 0 < x \text{ do } x := x - 2$ from $x = 5$ and check that it takes $12$ steps.
3. [15] Run $\text{while } x < 10 \text{ do } x := x + 3$ from $x = 0$. How many steps? Give the final state.
4. [M20] Prove the case of the sequence in the theorem on determinism, as the induction step above, with the details of the two premises.
5. [M20] Prove that $\langle S_1, \sigma \rangle \to^k \langle S_1', \tau \rangle$ with $S_1' \ne E$ implies $\langle S_1 ; S_2, \sigma \rangle \to^k \langle S_1' ; S_2, \tau \rangle$.
6. [M25] Write the case of the sequence in the proof of the theorem on stuck states with all details, including the form $E ; S_2$.
7. [20] Show that $\text{while true do skip}$ has an infinite run from each state, and give the length of its period.
8. [M25] Prove that the program $y := 1 ;\ \text{while } \neg(x = 0) \text{ do } (y := y \cdot x ;\ x := x - 1)$ takes $4n + 4$ steps from $x = n$ and ends with $y = n!$. Give the number of steps and $y$ for $n = 4$.
9. [M20] Prove that if $\langle S, \sigma \rangle \to^* \langle E, \tau \rangle$ and also $\langle S, \sigma \rangle \to^* \langle E, \tau' \rangle$, then $\tau = \tau'$ and the two runs have the same length.
10. [M25] Let $\text{steps}(S, \sigma)$ be the length of the run that ends in $E$. Prove that $\text{steps}(S_1 ; S_2, \sigma) = \text{steps}(S_1, \sigma) + \text{steps}(S_2, \tau)$ if $\langle S_1, \sigma \rangle \to^* \langle E, \tau \rangle$.
11. [20] Give the number of steps of $\text{if } x < y \text{ then } z := x \text{ else } z := y$ and of $\text{while false do } S$ for each $S$.
12. [M20] Prove that a run never changes a variable that does not occur on the left of an assignment of the program: if $\langle S, \sigma \rangle \to^* \langle S', \sigma' \rangle$ and $y \notin \text{change}(S)$, then $\sigma'(y) = \sigma(y)$.

### Lean

Chapter 11 does not model the small steps. Its evaluator `Com.exec` runs a statement to its end, with a bound on the depth of the recursion, and gives the final state but not the configurations between. A step function from a configuration to an optional configuration would follow the six rules, one equation each, and determinism would then hold by definition, since a function has one value.

### Notes and history

The small step form is the structural operational semantics, which Plotkin put in this form for programming languages in 1981. The step function of a machine in chapter 2 is the same idea with a concrete state. Rule 6 is the only rule in which the statement that is left becomes larger than the statement that is run.
