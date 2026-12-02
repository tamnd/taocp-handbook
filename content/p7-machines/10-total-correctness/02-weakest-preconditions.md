---
title: Weakest preconditions
follows: "1.2.10"
sources: [Knu97]
reads_with: []
requires: [P1, P7.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Weakest preconditions

### Statement

Chapter 9 and Section 1 take a program and a precondition, and ask if the triple is valid. This section asks the reverse question. Given a program and a postcondition, which preconditions work, and which one is the weakest? The answer is a function of the program and the postcondition, and it can be calculated.

**Definition P7.10.16 (weakest precondition).** For a program $S$ and an assertion $Q$ let

$$\text{wp}(S, Q) = \{\sigma \mid \text{there is } \tau \text{ with } \langle S, \sigma \rangle \to \tau \text{ and } \tau \models Q\},$$

$$\text{wlp}(S, Q) = \{\sigma \mid \text{for each } \tau \text{ with } \langle S, \sigma \rangle \to \tau,\ \tau \models Q\}.$$

The first is the *weakest precondition* and the second is the *weakest liberal precondition*. Both are used as assertions.

**Example P7.10.17.** For $S = x := x + 1$ and $Q = (x \ge 5)$, $\text{wp}(S, Q)$ is the set of states with $x + 1 \ge 5$, that is $x \ge 4$. Here wlp is the same set, since $S$ always stops.

**Example P7.10.18.** For $S = \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}$ and $Q = (x = 0)$, $\text{wp}(S, Q)$ is $x \ge 0$ and $\text{wlp}(S, Q)$ is $\mathit{true}$. The states with $x < 0$ do not stop, and they are in wlp since the condition on $\tau$ is empty, and not in wp since there is no $\tau$.

**Theorem P7.10.19 (the triple as an implication).** $[P]\,S\,[Q]$ is valid if and only if $P \Rightarrow \text{wp}(S, Q)$. $\{P\}\,S\,\{Q\}$ is valid if and only if $P \Rightarrow \text{wlp}(S, Q)$. Also $\text{wp}(S, Q) = \text{wlp}(S, Q) \wedge \text{wp}(S, \mathit{true})$.

*Proof.* The first two statements are the definitions of the sets written as implications. For the third: $\sigma \in \text{wp}(S, Q)$ means that the run stops and the final state satisfies $Q$. $\sigma \in \text{wp}(S, \mathit{true})$ says that the run stops. $\sigma \in \text{wlp}(S, Q)$ says that each final state satisfies $Q$. By determinism the final state is unique, so the conjunction of the last two is the first. $\square$

The weakest precondition is the weakest in this sense: if $[P]\,S\,[Q]$ is valid then $P \Rightarrow \text{wp}(S, Q)$, and $[\text{wp}(S,Q)]\,S\,[Q]$ is valid itself.

The definition speaks of the whole run, but wp can be found construct by construct: there is one law for each, and the laws compute a precondition backwards from a postcondition.

**Theorem P7.10.20 (the laws of wp).** For all assertions $Q, Q_1, Q_2$:

1. $\text{wp}(\texttt{skip}, Q) = Q$.
2. $\text{wp}(x := e, Q) = Q[e/x]$.
3. $\text{wp}(S_1 ; S_2, Q) = \text{wp}(S_1, \text{wp}(S_2, Q))$.
4. $\text{wp}(\texttt{if } B \texttt{ then } S_1 \texttt{ else } S_2 \texttt{ fi}, Q) = (B \wedge \text{wp}(S_1, Q)) \vee (\neg B \wedge \text{wp}(S_2, Q))$.
5. $\text{wp}(\texttt{while } B \texttt{ do } S \texttt{ od}, Q) = \exists k \ge 0\ H_k$, where $H_0 = \neg B \wedge Q$ and $H_{k+1} = H_0 \vee (B \wedge \text{wp}(S, H_k))$.

*Proof.* (1) The run of skip ends in the start state. (2) The run ends in $\sigma[x \mapsto [\![e]\!]\sigma]$, which satisfies $Q$ exactly when $\sigma \models Q[e/x]$, by the substitution lemma of chapter 9. (3) $\sigma \in \text{wp}(S_1 ; S_2, Q)$ if and only if $S_1$ ends in a $\sigma'$ and then $S_2$ ends in $\tau \models Q$. This is the same as: $S_1$ ends in a $\sigma'$ that is in $\text{wp}(S_2, Q)$. (4) If $B$ is true in $\sigma$ the run is the run of $S_1$, and if $B$ is false it is the run of $S_2$. (5) The idea is to sort the runs of the loop by their number of passes. Let $W$ be the loop. Show by induction on $k$: $\sigma \models H_k$ if and only if the run of $W$ from $\sigma$ stops after at most $k$ passes of the body and ends in a state of $Q$. For $k = 0$: at most $0$ passes means that $B$ is false at the start, and then the final state is $\sigma$, so $\sigma \models \neg B \wedge Q = H_0$. For $k + 1$: if $B$ is false the run stops with $0$ passes, which is the case $H_0$. If $B$ is true, one pass runs $S$ to a state $\sigma'$, and then $W$ from $\sigma'$ must stop within $k$ passes in $Q$, that is $\sigma' \models H_k$. This is $\sigma \in \text{wp}(S, H_k)$. A run that stops has a finite number of passes, so it is counted by some $k$. $\square$

The assertion $H_k$ is "the loop stops in $Q$ within $k$ passes". The existential quantifier over $k$ is the place where the termination enters: the run must have a finite number of passes. For a loop with an invariant and a variant, the next theorem gives a simpler sufficient condition.

**Theorem P7.10.21 (invariant and variant in wp form).** Let $I$ be an invariant of $\texttt{while } B \texttt{ do } S \texttt{ od}$, let $I \wedge B \Rightarrow \text{wp}(S, I)$, and let $t$ be a variant for $I$. Then $I \Rightarrow \text{wp}(\texttt{while } B \texttt{ do } S \texttt{ od}, I \wedge \neg B)$.

*Proof.* This is the rule of total correctness of Section 1, read with $P \Rightarrow \text{wp}(S, Q)$ in place of the triple. $\square$

**Theorem P7.10.22 (properties of wp).** For each program $S$ and assertions $Q, Q_1, Q_2$:

1. (*monotone*) If $Q_1 \Rightarrow Q_2$ then $\text{wp}(S, Q_1) \Rightarrow \text{wp}(S, Q_2)$.
2. (*excluded miracle*) $\text{wp}(S, \mathit{false}) = \mathit{false}$.
3. (*conjunction*) $\text{wp}(S, Q_1 \wedge Q_2) = \text{wp}(S, Q_1) \wedge \text{wp}(S, Q_2)$.
4. (*disjunction*) $\text{wp}(S, Q_1 \vee Q_2) = \text{wp}(S, Q_1) \vee \text{wp}(S, Q_2)$.
5. (*negation*) $\text{wp}(S, \neg Q) = \neg\,\text{wp}(S, Q) \wedge \text{wp}(S, \mathit{true})$.

*Proof.* Each is a statement about the unique final state $\tau$ of a run that stops. (1) $\tau \models Q_1$ gives $\tau \models Q_2$. (2) No $\tau$ satisfies $\mathit{false}$. (3) $\tau \models Q_1 \wedge Q_2$ iff both. (4) $\tau \models Q_1 \vee Q_2$ iff one of them; the existence of $\tau$ is the same on both sides. (5) The run stops and $\tau \not\models Q$ iff the run stops and it is not the case that it stops with $\tau \models Q$. $\square$

Items (3) and (5) use determinism. For a program with more than one final state and the definition above, the conjunction law holds only as an implication from left to right (exercise 4).

**Example P7.10.23 (calculation 1).** Let $S = x := x + 1 ; y := y \cdot x$ and $Q = (y \ge 10)$. Rule 3 then rule 2 twice: $\text{wp}(y := y \cdot x, y \ge 10) = (y x \ge 10)$, then $\text{wp}(x := x + 1, y x \ge 10) = (y (x + 1) \ge 10)$. For all pairs with $-6 \le x, y \le 6$, the state satisfies this assertion exactly when the run of $S$ ends with $y \ge 10$.

**Example P7.10.24 (calculation 2).** Let $S = \texttt{if } x < 0 \texttt{ then } y := -x \texttt{ else } y := x \texttt{ fi}$ and $Q = (y = 5)$. By rule 4 the result is $(x < 0 \wedge -x = 5) \vee (x \ge 0 \wedge x = 5)$, which is $x = -5 \vee x = 5$.

**Example P7.10.25 (calculation 3, a loop).** Let $W = \texttt{while } i < n \texttt{ do } i := i + 1 \texttt{ od}$ and $Q = (i = n)$. Then $H_0 = (i \ge n \wedge i = n) = (i = n)$. For $H_1$: $B$ is $i < n$ and $\text{wp}(i := i + 1, H_0) = (i + 1 = n)$, so $H_1 = (i = n) \vee (i < n \wedge i + 1 = n) = (n - 1 \le i \le n)$. By induction $H_k = (n - k \le i \le n)$: the step is $H_{k+1} = (i = n) \vee (i < n \wedge n - k \le i + 1 \le n)$, which is $n - k - 1 \le i \le n$. The union over $k$ is $i \le n$. So $\text{wp}(W, i = n) = (i \le n)$. For all $(i, n)$ with $-8 \le i, n \le 8$, the run stops with $i = n$ exactly when $i \le n$.

**Example P7.10.26 (calculation 4, wp and wlp).** For $W = \texttt{while } x \ne 0 \texttt{ do } x := x - 1 \texttt{ od}$ and $Q = (x = 0)$: $H_0 = (x = 0)$ and $H_k = (0 \le x \le k)$. The union is $x \ge 0$, so $\text{wp}(W, Q) = (x \ge 0)$, as in the first Example of this section. By exercise 5, $\text{wlp} = \text{wp} \vee \neg\,\text{wp}(W, \mathit{true})$, and $\text{wp}(W, \mathit{true}) = (x \ge 0)$ as well, so $\text{wlp}(W, Q) = (x \ge 0) \vee (x < 0) = \mathit{true}$.

**Definition P7.10.27 (a program as a solution of a specification).** To *solve* $[P]\ ?\ [Q]$ is to find a program $S$ with $P \Rightarrow \text{wp}(S, Q)$. A method of Gries is to compute $\text{wp}(S, Q)$ for a guess $S$ and to change the guess until the implication holds.

**Example P7.10.28.** Solve $[\mathit{true}]\ ?\ [m \ge x \wedge m \ge y \wedge (m = x \vee m = y)]$. Try $m := x$. Then $\text{wp} = (x \ge x \wedge x \ge y \wedge \mathit{true}) = (x \ge y)$. This is not implied by $\mathit{true}$. Try $m := y$: the result is $y \ge x$. Neither is implied by $\mathit{true}$, but the disjunction $x \ge y$ or $y \ge x$ is. So take the conditional with the two tests: $\texttt{if } x \ge y \texttt{ then } m := x \texttt{ else } m := y \texttt{ fi}$, and by rule 4 its wp is $(x \ge y \wedge x \ge y) \vee (x < y \wedge y \ge x)$, which is $\mathit{true}$. The guess was repaired by the shape of the failure.

### Examples

**A table of $H_k$.** For the loop $W$ of calculation 3 and the state $i = 2$, $n = 5$ the loop makes three passes. The assertions $H_0, H_1, H_2, H_3$ at this state are false, false, false, true: $H_k$ needs $n - k \le i$, which is $5 - k \le 2$, which is $k \ge 3$. So three passes are needed.

**The wp of a swap.** $\text{wp}(t := x ; x := y ; y := t,\ x = y_0 \wedge y = x_0)$. From the bottom: after $y := t$ the assertion becomes $x = y_0 \wedge t = x_0$. After $x := y$: $y = y_0 \wedge t = x_0$. After $t := x$: $y = y_0 \wedge x = x_0$. This is the precondition of chapter 9, and now it is not chosen but computed.

**Use of the excluded miracle.** The law $\text{wp}(S, \mathit{false}) = \mathit{false}$ says that a program cannot be forced to produce an impossible state. If the calculation of a wp for a postcondition that is $\mathit{false}$ gives anything but $\mathit{false}$, the calculation has an error. For $x := x + 1$ the wp of $\mathit{false}$ is $\mathit{false}[x + 1/x] = \mathit{false}$.

### Exercises

Exercises 1 to 3 compute wp for given programs, 4 to 6 and 8 prove laws and the role of determinism, and 7 and 9 use wp to design and to check a program.

1. [10] Compute $\text{wp}(x := 2x + 1,\ x > 9)$ and $\text{wp}(y := x ; x := y + 1,\ x = y + 1)$.
2. [15] Compute $\text{wp}(\texttt{if } x > y \texttt{ then } x := x - y \texttt{ else } y := y - x \texttt{ fi},\ x + y \le 10)$.
3. [15] Compute $H_0, H_1, H_2$ for $\texttt{while } x < 10 \texttt{ do } x := x + 3 \texttt{ od}$ with $Q = (x = 12)$. Find $\text{wp}(W, Q)$.
4. [M20] Prove the conjunction law for wp. Say where the proof uses that the language is deterministic. Give a program with a choice of two final states, for which the definition above makes the conjunction law fail.
5. [M20] Prove that $\text{wlp}(S, Q) = \text{wp}(S, Q) \vee \neg\,\text{wp}(S, \mathit{true})$.
6. [M22] Prove that for $S = \texttt{while } \mathit{true} \texttt{ do skip od}$, $\text{wp}(S, Q) = \mathit{false}$ and $\text{wlp}(S, Q) = \mathit{true}$ for each $Q$.
7. [20] Solve $[a = a_0 \wedge b = b_0]\ ?\ [a \le b \wedge ((a = a_0 \wedge b = b_0) \vee (a = b_0 \wedge b = a_0))]$. Compute the wp of the guess $\texttt{if } a > b \texttt{ then } t := a ; a := b ; b := t \texttt{ fi}$ and show that the precondition implies it.
8. [M25] Show that the conditional law can be written as $(B \Rightarrow \text{wp}(S_1, Q)) \wedge (\neg B \Rightarrow \text{wp}(S_2, Q))$ and that the two forms are equivalent.
9. [M25] For D, compute $\text{wp}(\text{body}, I)$ with $I = (m = qn + r \wedge r \ge 0 \wedge n > 0)$ and show $I \wedge r \ge n \Rightarrow \text{wp}(\text{body}, I)$.

### Lean

The Lean library has no definition of wp for the while language. The machine counterpart is the triple of the MIX model, which says that from each state in $P$ some number of steps leads to a state in $Q$. This is the form of $P \Rightarrow \text{wp}$ for the semantics of the machine. Chapter 11 defines the while language in Lean with an execution function bounded by fuel, but not wp, so the laws of this section are not stated there.

### Notes and history

The weakest precondition and the idea to calculate with it come from a paper of 1975 on guarded commands, and the development of the loop from the invariant and the variant is the main theme of Gries. The form of this section follows Gries in the laws and Apt, de Boer and Olderog in the use of the big step relation. The exclusion of a miracle, monotonicity, and the laws of conjunction and disjunction are the four healthiness conditions of that paper, with the law of disjunction in the stronger form that holds for a deterministic language.
