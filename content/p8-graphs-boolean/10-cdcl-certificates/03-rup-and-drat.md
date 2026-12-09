---
title: Reverse unit propagation and DRAT
follows: "7.2.2.2"
sources: [BHvMW21, Knu23]
reads_with: [BHvMW21:CDCL]
requires: [P1, P8.10]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Reverse unit propagation and DRAT

### Statement

A solver that answers "unsatisfiable" asks to be believed, and the answer is a claim that no assignment exists among $2^n$. A reader cannot check it by running the search again, and the search may have taken a week. A certificate is a short text that a much simpler program can check, and the natural text is the list of clauses that the solver learned, in the order in which it learned them. The question is what the checker must do with each clause of the list. It cannot test that the clause is entailed by the clauses before it, because that is as hard as the original problem. It can test something weaker that is cheap and that is true of every clause that conflict analysis produces.

The cheap test is to assume that the clause is false, to propagate unit clauses, and to see a conflict. The assumption makes every literal of the clause false, and the propagation is the same unit propagation that the solver uses, so the test runs in time that is linear in the size of the formula. The word *reverse* in the name says that the test runs the solver's own reasoning backwards: the solver propagated to a conflict and then derived a clause, and the checker starts from the clause and repeats the propagation.

Unit propagation was described in Section 10.1 as the way a trail grows. Here it is a relation between a formula and an assignment, and no search is involved.

**Definition P8.10.52 (unit propagation).** Let $F$ be a formula and $A$ a partial assignment. A *propagation step* chooses a clause of $F$ that is unit under $A$, with the unassigned literal $l$, and replaces $A$ by $A \cup \{l\}$. A *propagation sequence* from $A$ is a sequence $A = A_0, A_1, \dots, A_k$ of assignments, each obtained from the one before by a propagation step. The formula $F$ *refutes $A$ by unit propagation* if some propagation sequence from $A$ ends in an assignment $A_k$ under which some clause of $F$ is falsified (the case $k = 0$ is allowed).

Node: none · Lean: not yet stated

**Example P8.10.53 (a refutation by unit propagation).** Let $F = \{(\bar 1 \vee 2), (\bar 2 \vee 3), (\bar 1 \vee \bar 3)\}$ and $A = \{1\}$. The clause $(\bar 1 \vee 2)$ is unit, which gives $A_1 = \{1, 2\}$, then $(\bar 2 \vee 3)$ is unit, which gives $A_2 = \{1, 2, 3\}$, and now $(\bar 1 \vee \bar 3)$ is falsified. So $F$ refutes $\{1\}$ by unit propagation, with $k = 2$.

**Example P8.10.54 (no refutation).** For $F = \{(1 \vee 2), (\bar 1 \vee 2)\}$ and $A = \{\bar 2\}$ the clause $(1 \vee 2)$ is unit and gives $1$, and then $(\bar 1 \vee 2)$ is falsified. For $A = \{2\}$ no clause is unit or falsified, and the sequence has length 0 and ends without a conflict. So $F$ does not refute $\{2\}$ by unit propagation, and it does refute $\{\bar 2\}$.

The test depends on a choice of the order of propagation steps, and the next lemma shows that the choice does not matter: more assigned literals can only help.

**Lemma P8.10.55 (monotonicity).** Let $F \subseteq F'$ be formulas, and let $A \subseteq A'$ be partial assignments. If $F$ refutes $A$ by unit propagation, then $F'$ refutes $A'$ by unit propagation.

Node: none · Lean: not yet stated

**Corollary P8.10.56 (the order does not matter).** If $F$ refutes $A$ by unit propagation, then every propagation sequence from $A$ that cannot be continued, ends in an assignment under which some clause of $F$ is falsified.

Node: none · Lean: not yet stated

The soundness of the test is the next result. If unit propagation derives a conflict from the assumption that $C$ is false, then no assignment that satisfies $F$ can make $C$ false.

**Definition P8.10.57 (RUP clause).** A clause $C$ has the *reverse unit propagation property* for $F$, or is *RUP* for $F$, if $C$ contains a literal and its complement, or $F$ refutes $\bar C = \{\bar l : l \in C\}$ by unit propagation. The empty clause is RUP for $F$ exactly when $F$ refutes $\emptyset$ by unit propagation.

Node: none · Lean: not yet stated

**Example P8.10.58 (a RUP clause).** Let $F = \{(1 \vee 2), (\bar 1 \vee 3), (\bar 2 \vee 3)\}$. The clause $(3)$ is RUP for $F$: from $\bar C = \{\bar 3\}$ the second clause gives $\bar 1$, the third gives $\bar 2$, and the first is then falsified. The clause $(1 \vee 3)$ is RUP too, from $\{\bar 1, \bar 3\}$ by $\bar 2$ and the first clause.

**Example P8.10.59 (clauses that are not RUP).** For the same $F$ the clause $(\bar 3)$ is not RUP: from $\{3\}$ no clause is unit or falsified. It is not entailed either, since every assignment with $x_1 = x_3 = 1$ satisfies $F$ and falsifies $(\bar 3)$. A clause that is entailed need not be RUP: the formula $\{(1 \vee 2), (1 \vee \bar 2), (\bar 1 \vee 2), (\bar 1 \vee \bar 2)\}$ is unsatisfiable and so entails $(3)$, but from $\{\bar 3\}$ no clause is unit.

**Theorem P8.10.60 (RUP is sound).** If $C$ is RUP for $F$, then $F \models C$. A clause that is learned by the conflict analysis of Section 10.1 is RUP for the formula in which the conflict occurred.

Node: none · Lean: not yet stated

The second sentence is the reason for the format. A solver can write each learned clause to the proof without any extra information, and the checker finds the justification again by unit propagation.

Many solvers also use clauses that are not entailed. A clause that is introduced for the purpose of simplifying the formula keeps only the satisfiability of the formula, not its set of models. The checker must accept these too, and the rule that does so is a refinement of RUP.

**Definition P8.10.61 (RAT clause).** Let $C$ be a nonempty clause and $l \in C$ a literal, the *pivot*. Then $C$ is *RAT* (resolution asymmetric tautology) for $F$ on $l$ if for every clause $D \in F$ with $\bar l \in D$ the resolvent $(C \setminus \{l\}) \cup (D \setminus \{\bar l\})$ is RUP for $F$. If no clause of $F$ contains $\bar l$ the condition is empty.

Node: none · Lean: not yet stated

**Example P8.10.62 (a RAT clause that is not RUP).** Let $F = \{(1 \vee 2)\}$ and $C = (\bar 1 \vee \bar 2)$. The only clause of $F$ that contains $1$ is $(1 \vee 2)$, and its resolvent with $C$ on the pivot $\bar 1$ is $(\bar 2 \vee 2)$, a tautology and so RUP. Hence $C$ is RAT on $\bar 1$. It is not RUP, since from $\{1, 2\}$ there is no conflict, and $F \not\models C$.

**Example P8.10.63 (a definition of a new variable).** Let $F = \{(1 \vee 2)\}$ and let $x_3$ stand for $x_1 \wedge x_2$. The clause $(\bar 3 \vee 1)$ is RAT on $\bar 3$ because no clause contains $3$, and so is $(\bar 3 \vee 2)$. After both are added, the clause $(3 \vee \bar 1 \vee \bar 2)$ is RAT on $3$, since the clauses with $\bar 3$ are $(\bar 3 \vee 1)$ and $(\bar 3 \vee 2)$, and the resolvents $(\bar 1 \vee \bar 2 \vee 1)$ and $(\bar 1 \vee \bar 2 \vee 2)$ are tautologies.

**Theorem P8.10.64 (RAT preserves satisfiability).** If $C$ is RAT for $F$ on $l$, and $F$ is satisfiable, then $F \cup \{C\}$ is satisfiable.

Node: none · Lean: not yet stated

A proof is a sequence of such steps together with deletions. Deletions keep the formula of the checker small, and they are safe for a refutation because a smaller formula has at least the models of the larger one.

**Definition P8.10.65 (DRAT proof).** A *DRAT proof* is a sequence of steps, each of the form "add $C$" or "delete $C$". Starting with $F_0 = F$, step $i$ produces $F_i = F_{i-1} \cup \{C\}$ for an addition and $F_i = F_{i-1} \setminus \{C\}$ for a deletion. An addition is *legal* if $C$ is RUP for $F_{i-1}$ or RAT for $F_{i-1}$ on some literal of $C$. A DRAT proof is a *refutation of $F$* if every addition is legal and the empty clause is added at some step.

Node: none · Lean: not yet stated

In the file format, the pivot of a RAT addition is the first literal of the line, and a line that starts with the letter d is a deletion. The checker decides what a line means by this convention, and need not try all literals.

**Example P8.10.66 (a proof of the running formula).** The learned clauses of Section 10.2 form this proof of the formula $F$ of Section 10.1.

```text
-1 -4 -9 0
-1 4 0
-6 0
0
```

Each of the four lines is RUP, and each justification is a short unit propagation. For the first, the assumption $\{1, 4, 9\}$ gives $5$ by $c_4$, $6$ by $c_5$, $7$ by $c_6$, and $c_7$ is falsified. For the second, $\{1, \bar 4\}$ gives $\bar 3$ by $c_3$ and falsifies $c_{10}$. For the third, $\{6\}$ gives $\bar 7$ by $c_7$ and falsifies $c_9$. For the empty clause, $c_{13} = (\bar 6)$ gives $\bar 6$, then $c_5$ gives $\bar 4$, $c_8$ gives $1$, and the clause $(\bar 1 \vee 4)$ is falsified.

**Example P8.10.67 (a proof with deletions).** The proof above can be extended before its last line by two deletions, since the clause $(\bar 6)$ makes $c_7 = (\bar 6 \vee \bar 7)$ and $c_9 = (\bar 6 \vee 7)$ unnecessary for what follows.

```text
-1 -4 -9 0
-1 4 0
-6 0
d -6 -7 0
d -6 7 0
0
```

The last line is still RUP, since its propagation uses only $(\bar 6)$, $c_5$, $c_8$ and $(\bar 1 \vee 4)$, and none of these was deleted.

**Theorem P8.10.68 (DRAT is sound).** If a DRAT proof is a refutation of $F$, then $F$ is unsatisfiable.

Node: none · Lean: not yet stated

### Proof

The proofs run in the order of the statements. The first is the monotonicity of refutation by unit propagation.

*Proof.* (Lemma P8.10.55.) Let $A = A_0, \dots, A_k$ be a propagation sequence for $F$ with a clause of $F$ falsified under $A_k$. Build a propagation sequence for $F'$ from $A'$ that passes, for each $i$, through an assignment $B_i \supseteq A_i$, or stops with a falsified clause earlier. Take $B_0 = A'$. Let $B_i \supseteq A_i$ and let the step from $A_i$ to $A_{i+1}$ use the clause $R \in F$ with the unit literal $l$. All literals of $R$ other than $l$ are false under $A_i$, hence under $B_i$. There are three cases. If $l$ is true under $B_i$, then $B_{i+1} = B_i$ contains $A_{i+1}$. If $l$ is false under $B_i$, then $R \in F'$ is falsified under $B_i$ and the sequence stops with a conflict. If $l$ is unassigned, then $R$ is unit under $B_i$, and the step gives $B_{i+1} = B_i \cup \{l\} \supseteq A_{i+1}$. If the sequence has not stopped, then $B_k \supseteq A_k$, and the clause of $F$ that is falsified under $A_k$ is falsified under $B_k$. $\square$

*Proof.* (Corollary P8.10.56.) Let $A = A_0, \dots, A_m$ be a maximal propagation sequence from $A$, so that no clause is unit under $A_m$. By the lemma applied to $F' = F$ and $A' = A_m$, the formula $F$ refutes $A_m$ by unit propagation. The refuting sequence from $A_m$ cannot take a step, since no clause is unit under $A_m$, so it has length 0 and some clause is falsified under $A_m$. $\square$

The corollary says that a checker may propagate in any order, and that a checker that keeps propagating until nothing is unit finds the conflict exactly when one exists.

*Proof.* (Theorem P8.10.60.) Let $C$ be RUP for $F$. If $C$ has a literal and its complement, then every assignment satisfies $C$. Otherwise let $\alpha$ be a total assignment that satisfies $F$ and falsifies $C$, so that $\alpha \supseteq \bar C$, and let $A_0 = \bar C, \dots, A_k$ be a refuting propagation sequence. By induction, $A_i \subseteq \alpha$ for each $i$. If $A_i \subseteq \alpha$ and the step to $A_{i+1}$ uses the clause $R$ with the unit literal $l$, then all other literals of $R$ are false under $A_i$ and so under $\alpha$, and $\alpha$ satisfies $R$, so $l \in \alpha$. Finally a clause of $F$ is falsified under $A_k \subseteq \alpha$, so it is falsified under $\alpha$, which contradicts the choice of $\alpha$.

For the second sentence, let $C_0, C_1, \dots, C_s = C$ be the clauses of a run of Analyze, so that $C_0 \in F$ is the conflict clause and $C_{i+1} = (C_i \setminus \{\bar w_i\}) \cup (R_i \setminus \{w_i\})$, where $w_i$ is a propagated literal of the trail and $R_i \in F$ is its reason. The claim is that $F$ refutes $\bar C_i$ by unit propagation for $i = s, s-1, \dots, 0$, and the case $i = s$ is the statement. For $i = 0$ the clause $C_0 \in F$ is falsified under $\bar C_0$, so $k = 0$ works. Let the claim hold for $i$, and consider $\bar C_{i+1}$. Each literal $r \in R_i \setminus \{w_i\}$ lies in $C_{i+1}$, so $\bar r \in \bar C_{i+1}$ and $r$ is false under $\bar C_{i+1}$. So $R_i$ is, under $\bar C_{i+1}$, in one of three states. If $w_i$ is false, $R_i$ is falsified, which is a conflict. If $w_i$ is true, nothing is to be done. If $w_i$ is unassigned, $R_i$ is unit and a propagation step adds $w_i$. In the last two cases the resulting assignment $B$ contains $\bar C_{i+1}$ and $w_i$, and it contains $\bar C_i = \overline{C_i \setminus \{\bar w_i\}} \cup \{w_i\}$, because $C_i \setminus \{\bar w_i\} \subseteq C_{i+1}$. Lemma P8.10.55 and the induction hypothesis show that $F$ refutes $B$, hence $\bar C_{i+1}$. Thus $F$ refutes $\bar C$, and $C$ is RUP for $F$. $\square$

The proof of the second sentence reads the loop of Analyze backwards: each resolution step with a reason is one propagation step of the checker.

*Proof.* (Theorem P8.10.64.) Let $\alpha$ be a total assignment that satisfies $F$. If $\alpha$ satisfies $C$, then it satisfies $F \cup \{C\}$. Otherwise $\alpha$ falsifies every literal of $C$, in particular the pivot $l$. Let $\alpha'$ be $\alpha$ with the variable of $l$ changed so that $l$ is true. Then $\alpha'$ satisfies $C$, and it differs from $\alpha$ only in the value of the literal $\bar l$, which was true and is false. Let $D \in F$. If $\bar l \notin D$, then a literal of $D$ that is true under $\alpha$ is not $\bar l$ and stays true. If $l \in D$ and $\bar l \in D$, then $l$ satisfies $D$. If $\bar l \in D$ and $l \notin D$, let $R = (C \setminus \{l\}) \cup (D \setminus \{\bar l\})$. By hypothesis $R$ is RUP for $F$, so $F \models R$ by Theorem P8.10.60, and $\alpha$ satisfies $R$. The assignment $\alpha$ falsifies the literals of $C \setminus \{l\}$, so a literal $m$ of $D \setminus \{\bar l\}$ is true under $\alpha$. The set $D$ has no literal on the variable of $l$ other than $\bar l$, so $m$ is not on that variable and keeps its value in $\alpha'$, and $D$ is satisfied. So $\alpha'$ satisfies $F \cup \{C\}$. $\square$

*Proof.* (Theorem P8.10.68.) Suppose that $F$ is satisfiable. It is shown that each $F_i$ is satisfiable, by induction on $i$. The formula $F_0 = F$ is. If step $i$ is a deletion, then $F_i \subseteq F_{i-1}$, and every assignment that satisfies $F_{i-1}$ satisfies $F_i$. If it is a legal addition of a clause $C$ that is RUP for $F_{i-1}$, then $F_{i-1} \models C$ and every satisfying assignment of $F_{i-1}$ satisfies $F_i$. If $C$ is RAT for $F_{i-1}$, then $F_i$ is satisfiable by the theorem on RAT. In all cases $F_i$ is satisfiable. But some $F_i$ contains the empty clause, which no assignment satisfies, and this is a contradiction. $\square$

The proof shows what DRAT proves and what it does not: the formulas of the sequence need not have the same models, and they need not be equivalent to $F$. The statement is only that the empty clause cannot be reached from a satisfiable formula.

### Examples

**Example P8.10.69 (a clause that is RAT on one pivot and not on another).** Let $F = \{(1 \vee 2), (\bar 1 \vee 3)\}$ and $C = (\bar 2 \vee 3)$. On the pivot $3$ the condition is empty, since no clause of $F$ contains $\bar 3$, so $C$ is RAT on $3$. On the pivot $\bar 2$ the clause $(1 \vee 2)$ of $F$ gives the resolvent $(1 \vee 3)$, and this is not RUP for $F$, since from $\{\bar 1, \bar 3\}$ the clause $(1 \vee 2)$ gives $2$ and nothing is falsified. So $C$ is not RAT on $\bar 2$, and it is not RUP either. A checker that reads the first literal of a line as the pivot would accept the line "3 -2 0" and reject the line "-2 3 0".

**Example P8.10.70 (the check depends on what has been deleted).** In the proof of $F$, the clause $(\bar 6)$ is RUP only because of $c_7$ and $c_9$. If these two clauses had been deleted before it was added, the clause would not be RUP: from $\{6\}$ the remaining clauses give no conflict. A proof file must therefore delete a clause only after its last use.

**Example P8.10.71 (the checker and the solver).** The solver finds the first learned clause by analysing a conflict. The checker finds a unit propagation that gives a conflict from the negation of the clause, and the clauses that it uses are the ones the solver used, namely $c_4, c_5, c_6, c_7$. They need not agree on the order, and the corollary says that they need not.

### Exercises

Exercise 1 checks small clauses for the RUP and RAT properties by hand. Exercise 2 shows that RUP is strictly weaker than entailment and Exercise 3 that it is monotone in the clause. Exercises 4 and 5 are about RAT, including why its definition refers to $F$ and not to $F$ with $C$ added. Exercise 6 is about deletions, and Exercise 7 shows that a RUP clause has a resolution derivation.

1. [10] Let $F = \{(1 \vee 2), (\bar 1 \vee 3), (\bar 2 \vee 3)\}$. Which of the clauses $(3)$, $(\bar 3)$, $(1 \vee 3)$, $(2 \vee 3)$ and $(\bar 1 \vee \bar 2)$ are RUP for $F$? For each that is not, say whether it is entailed.
2. [M15] Show that $\{(1 \vee 2), (1 \vee \bar 2), (\bar 1 \vee 2), (\bar 1 \vee \bar 2)\}$ entails every clause but that its empty clause is not RUP, and say where a proof of unsatisfiability would have to begin.
3. [M20] Show that if $C$ is RUP for $F$ and $C \subseteq C'$, then $C'$ is RUP for $F$, and that if $C$ is RUP for $F$ and $F \subseteq F'$ then $C$ is RUP for $F'$.
4. [M22] Let $F = \{(1 \vee 2)\}$ and $C = (\bar 1 \vee \bar 2)$. Show that $C$ is RAT for $F$ on $\bar 1$ and on $\bar 2$, that $F \cup \{C\}$ is satisfiable, and find a model of $F$ that does not satisfy $C$ and the model of $F \cup \{C\}$ that the proof of the theorem on RAT constructs from it.
5. [M25] Suppose that the definition of RAT asked for the resolvents to be RUP for $F \cup \{C\}$ instead of for $F$. Show that then the theorem on RAT fails, using $F = \{(1)\}$ and $C = (\bar 1)$.
6. [M20] In the proof of the running formula, delete $c_7$ and $c_9$ before the third line and show that the third line is then not RUP. List the clauses of the original formula that occur in the unit propagations of the first three lines as the text gives them.
7. [M25] Let $C$ be RUP for $F$, and let the refuting propagation sequence have $k$ steps. Show that some clause $C' \subseteq C$ can be derived from clauses of $F$ by at most $k$ resolution steps.

### Lean

Mathlib has a checker for LRAT proofs in `Mathlib/Tactic/Sat/FromLRAT.lean`, whose proof steps are justified by unit propagation of the kind used here. It defines no RUP clause and no RAT clause as a predicate, so the theorems of this section are not yet stated in Lean.

### Notes and history

Reverse unit propagation was introduced by Goldberg and Novikov in 2003 for the verification of the proofs of unsatisfiability of a solver. The RAT rule is the property of the blocked clauses of Kullmann, put into the form used here by Järvisalo, Heule and Biere in 2012, and the deletion information of the DRAT format with the checker DRAT-trim is due to Wetzler, Heule and Hunt in 2014. The tests of this section were also run by machine: on all formulas of at most three clauses over three variables, every RUP clause was entailed and every RAT addition kept the satisfiability of the formula. The chapter of `BHvMW21` on proofs of unsatisfiability gives the formats and the comparison of the checkers.
