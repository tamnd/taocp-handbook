---
title: The rules
follows: "1.2.1"
sources: [Knu97]
reads_with: []
requires: [P1, P7.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The rules

### Statement

Nobody checks a long program by listing its runs. The rules of this section build a valid triple for a program from valid triples for its parts: one rule for each construct of the language, and one rule that changes the assertions. The assignment rule needs substitution, so that comes first.

**Definition P7.9.14 (substitution).** Let $P$ be an assertion, $x$ a variable and $e$ an expression. The assertion $P[e/x]$ is $P$ with $e$ in place of each free occurrence of $x$. A bound variable of $P$ that occurs in $e$ is renamed first, so that $e$ keeps its meaning.

**Example P7.9.15.** For $P = (x > y \wedge x + y = 10)$ and $e = x + 1$ the substitution gives $P[e/x] = (x + 1 > y \wedge x + 1 + y = 10)$. For the same $P$ and $e = y$ it gives $y > y \wedge 2y = 10$, which no state satisfies.

**Example P7.9.16.** Let $P = \exists k\,(x = 2k)$ and $e = k + 1$. The variable $k$ is bound in $P$ and occurs in $e$, so rename it: $P = \exists j\,(x = 2j)$. Then $P[e/x] = \exists j\,(k + 1 = 2j)$, which says that $k + 1$ is even. Without the renaming the result would be $\exists k\,(k + 1 = 2k)$, a different claim, and a true one, since $k = 1$ works.

Substitution describes the effect of an assignment on an assertion: substituting $e$ for $x$ and evaluating is the same as evaluating in the state where $x$ has the value of $e$.

**Lemma P7.9.17 (substitution).** For each state $\sigma$, $\sigma \models P[e/x]$ holds if and only if $\sigma[x \mapsto [\![e]\!]\sigma] \models P$.

*Proof.* Two inductions, first on expressions and then on assertions. For each expression $t$, $[\![t[e/x]]\!]\sigma = [\![t]\!]\,\sigma[x \mapsto [\![e]\!]\sigma]$, by induction on $t$. If $t$ is $x$, both sides are $[\![e]\!]\sigma$. If $t$ is another variable or a constant, both sides are $[\![t]\!]\sigma$, since the update does not touch it. If $t = t_1 + t_2$ (or another operator), the two sides are the sum of the values of the parts, and the induction hypothesis applies to each. Next, induct on $P$. A test compares two expressions, and the first step gives the result. The connectives follow from the hypothesis. For $\exists j\,P_1$, the renaming ensures that $j$ is not in $e$ and is not $x$. A state $\sigma[j \mapsto v]$ has $[\![e]\!]\sigma[j \mapsto v] = [\![e]\!]\sigma$, so the update of $x$ and the update of $j$ commute, and the hypothesis applies for each $v$. The case $\forall$ is the same. $\square$

**Definition P7.9.18 (the proof system).** A triple is *derivable*, written $\vdash \{P\}\,S\,\{Q\}$, when it follows from the six rules below.

1. *Skip.* $\vdash \{P\}\ \texttt{skip}\ \{P\}$.
2. *Assignment.* $\vdash \{P[e/x]\}\ x := e\ \{P\}$.
3. *Composition.* From $\vdash \{P\}\,S_1\,\{R\}$ and $\vdash \{R\}\,S_2\,\{Q\}$ infer $\vdash \{P\}\,S_1 ; S_2\,\{Q\}$.
4. *Conditional.* From $\vdash \{P \wedge B\}\,S_1\,\{Q\}$ and $\vdash \{P \wedge \neg B\}\,S_2\,\{Q\}$ infer $\vdash \{P\}\ \texttt{if } B \texttt{ then } S_1 \texttt{ else } S_2 \texttt{ fi}\ \{Q\}$.
5. *Loop.* From $\vdash \{I \wedge B\}\,S\,\{I\}$ infer $\vdash \{I\}\ \texttt{while } B \texttt{ do } S \texttt{ od}\ \{I \wedge \neg B\}$.
6. *Consequence.* From $P \Rightarrow P_1$, $\vdash \{P_1\}\,S\,\{Q_1\}$ and $Q_1 \Rightarrow Q$ infer $\vdash \{P\}\,S\,\{Q\}$.

The assertion $I$ of the loop rule is the *loop invariant*, the subject of Section 3. The assignment rule reads backwards: for $Q$ to hold after $x := e$, ask that $Q[e/x]$ holds before. The reason is the lemma: the state after the assignment is the old state with $x$ updated, and $Q$ is true in it exactly when $Q[e/x]$ is true in the old one.

**Example P7.9.19.** The assignment $x := x + 1$ with the postcondition $x \ge 5$ has the precondition $x + 1 \ge 5$, which is $x \ge 4$. The assignment $x := y$ with the postcondition $x = y$ has the precondition $y = y$, which is $\mathit{true}$.

**Example P7.9.20.** The assignment $y := 2 x$ with the postcondition $y > 6 \wedge x > 0$ has the precondition $2x > 6 \wedge x > 0$, which is equivalent to $x > 3$.

The rules are useful only if they never derive a false claim. The proof checks one rule at a time; the loop rule needs an induction on the number of passes.

**Theorem P7.9.21 (soundness).** Each derivable triple is valid.

*Proof.* The proof is by induction on the derivation, so it is enough to show that each rule takes valid premises to a valid conclusion. For each rule let $\sigma$ be a state with $\sigma \models P$, where $P$ is the precondition of the conclusion, and let $\tau$ be a state with $\langle S, \sigma \rangle \to \tau$.

For skip, the big step rule forces $\tau = \sigma$, and $\sigma \models P$.

For assignment, let $\sigma \models P[e/x]$. Then $\tau = \sigma[x \mapsto [\![e]\!]\sigma]$, and by the substitution lemma $\tau \models P$.

For composition, the big step rule gives a $\sigma'$ with $\langle S_1, \sigma \rangle \to \sigma'$ and $\langle S_2, \sigma' \rangle \to \tau$. The first premise gives $\sigma' \models R$, and the second gives $\tau \models Q$.

For the conditional, if $B$ is true in $\sigma$, then $\sigma \models P \wedge B$ and the run is the run of $S_1$, so the first premise gives $\tau \models Q$. If $B$ is false, the second premise is used in the same way.

For the loop, let $\sigma \models I$ and $\langle W, \sigma \rangle \to \tau$, with $W$ the loop. Induct on the number of uses of the rule for the true test in the derivation of this fact. If $B$ is false in $\sigma$, then $\tau = \sigma$ and $\tau \models I \wedge \neg B$. If $B$ is true in $\sigma$, there is a $\sigma'$ with $\langle S, \sigma \rangle \to \sigma'$ and $\langle W, \sigma' \rangle \to \tau$, the second with one use less. Since $\sigma \models I \wedge B$, the premise gives $\sigma' \models I$, and the hypothesis of the induction gives $\tau \models I \wedge \neg B$.

For consequence, this is part (e) of the theorem of Section 1. $\square$

The induction takes the place of the unknown number of passes. It also shows why soundness is for partial correctness only: it runs on a derivation of $\langle W, \sigma \rangle \to \tau$, and such a derivation exists only when the loop stops.

A *proof outline* writes the assertion before and after each statement.

**Example P7.9.22 (swap).** The program $t := x ; x := y ; y := t$ with the logical variables $x_0, y_0$ has this outline:

| line | assertion or statement | rule |
|---|---|---|
| 1 | $\{x = x_0 \wedge y = y_0\}$ | precondition |
| 2 | $\{y = y_0 \wedge x = x_0\}$ | consequence, the same assertion reordered |
| 3 | $t := x$ | |
| 4 | $\{y = y_0 \wedge t = x_0\}$ | assignment: line 2 is line 4 with $x$ in place of $t$ |
| 5 | $x := y$ | |
| 6 | $\{x = y_0 \wedge t = x_0\}$ | assignment: line 4 is line 6 with $y$ in place of $x$ |
| 7 | $y := t$ | |
| 8 | $\{x = y_0 \wedge y = x_0\}$ | assignment: line 6 is line 8 with $t$ in place of $y$ |

Read the table from the bottom: line 8 is the postcondition, each assignment gives the assertion above it by substitution, and line 2 is equivalent to line 1.

**Example P7.9.23 (absolute value).** The program $\texttt{if } x < 0 \texttt{ then } y := -x \texttt{ else } y := x \texttt{ fi}$ meets $\{\mathit{true}\}\ \cdot\ \{y \ge 0 \wedge (y = x \vee y = -x)\}$. In the first branch the assignment rule gives the precondition $-x \ge 0 \wedge (-x = x \vee -x = -x)$, which is $x \le 0$. The assertion $\mathit{true} \wedge x < 0$ implies it. In the second branch the precondition is $x \ge 0 \wedge (x = x \vee x = -x)$, which is $x \ge 0$, and $\mathit{true} \wedge \neg(x < 0)$ implies it. The conditional rule gives the triple.

The backward form is not a matter of taste: the forward form that looks natural is false.

**Example P7.9.24 (a rule that is not sound).** The rule $\vdash \{P\}\ x := e\ \{P[e/x]\}$, with the substitution in the postcondition, is wrong. Take $P = (x = 0)$ and the assignment $x := 1$. The rule gives $\{x = 0\}\ x := 1\ \{1 = 0\}$, and the postcondition is $\mathit{false}$. The state $x = 0$ satisfies the precondition and ends in $x = 1$, so the triple is not valid.

**Derived rule (the one armed conditional).** The program $\texttt{if } B \texttt{ then } S \texttt{ fi}$ stands for $\texttt{if } B \texttt{ then } S \texttt{ else skip fi}$. From $\vdash \{P \wedge B\}\,S\,\{Q\}$ and $P \wedge \neg B \Rightarrow Q$ it follows that $\vdash \{P\}\ \texttt{if } B \texttt{ then } S \texttt{ fi}\ \{Q\}$. For the second branch, skip has the triple $\{Q\}\,\texttt{skip}\,\{Q\}$ and consequence turns $P \wedge \neg B$ into $Q$.

**Example P7.9.25 (maximum).** Let $S$ be $\texttt{if } y > x \texttt{ then } x := y \texttt{ fi}$. The triple $\{x = x_0 \wedge y = y_0\}\,S\,\{x \ge x_0 \wedge x \ge y_0 \wedge (x = x_0 \vee x = y_0)\}$ is derivable. The branch $x := y$ has the precondition $y \ge x_0 \wedge y \ge y_0 \wedge (y = x_0 \vee y = y_0)$, and from $x = x_0 \wedge y = y_0 \wedge y > x$ this follows, since $y = y_0$ and $y > x = x_0$. For the case $y \le x$ the postcondition holds already, since $x = x_0 \ge y_0 = y$.

### Examples

Three short derivations, read from the bottom as the assignment rule asks. First, prove $\{x = 3\}\ y := x + 1 ; z := 2y\ \{z = 8\}$. The postcondition $z = 8$ with $z := 2y$ gives the precondition $2y = 8$. This with $y := x + 1$ gives $2(x + 1) = 8$, which is $x = 3$. It is the given precondition, so the triple is derivable, and the run from $x = 3$ indeed gives $y = 4$ and $z = 8$.

Second, a derivation that needs consequence: prove $\{x \ge 0\}\ y := x + 1\ \{y > 0\}$. The assignment rule gives $\{x + 1 > 0\}\ y := x + 1\ \{y > 0\}$. The implication $x \ge 0 \Rightarrow x + 1 > 0$ holds on the integers, so consequence gives the triple. This is where facts about the integers enter a derivation.

Third, part of the loop rule on $\mathrm{W}_1$. The body is $i := i + 1 ; s := s + i$. With the invariant $2s = i(i+1)$ as the postcondition of the body, the assignment rule gives, from the bottom, the assertion $2(s + i) = i(i+1)$ before $s := s + i$. Another step with $i := i + 1$ gives $2(s + i + 1) = (i+1)(i+2)$ before the body. The assertion $2s = i(i+1)$ implies it, because $(i+1)(i+2) = i(i+1) + 2(i+1)$ and so $2s + 2(i + 1) = (i+1)(i+2)$. Section 3 gives the full proof.

### Exercises

Exercises 1, 2, 3 and 7 practise substitution and the assignment rule. Exercises 4 and 8 ask why the forward rule and the renaming of bound variables are traps. Exercises 5, 6 and 9 derive new rules from the six and are the best preparation for Section 3. Exercise 10 shows that an assertion on variables that a program never assigns passes through it unchanged.

1. [10] Compute $P[e/x]$ for $P = (x \le y \wedge y < 2x)$ and $e = y - 1$, and for $e = x + y$.
2. [15] Derive $\{x = x_0 \wedge y = y_0\}\ x := x + y ; y := x - y ; x := x - y\ \{x = y_0 \wedge y = x_0\}$.
3. [15] Derive $\{\mathit{true}\}\ \texttt{if } x \ge y \texttt{ then } m := x \texttt{ else } m := y \texttt{ fi}\ \{m \ge x \wedge m \ge y \wedge (m = x \vee m = y)\}$.
4. [M20] Show that the rule $\vdash \{P\}\ x := e\ \{P[e/x]\}$ is not sound, with an example of your own, and find a program for which it is still true.
5. [M20] Prove the derived rule of the one armed conditional from the six rules.
6. [M22] Define $\texttt{repeat } S \texttt{ until } B$ as $S ; \texttt{while } \neg B \texttt{ do } S \texttt{ od}$. Derive the rule: from $\vdash \{P\}\,S\,\{Q\}$ and $Q \wedge \neg B \Rightarrow P$ infer $\vdash \{P\}\ \texttt{repeat } S \texttt{ until } B\ \{Q \wedge B\}$.
7. [15] Find the precondition of the assignment rule for $x := x \cdot x$ and the postcondition $x = 49$. For which start states does the run end with $x = 49$?
8. [M20] In the proof of the substitution lemma, give a state $\sigma$ for which $\sigma \models \exists k\,(k + 1 = 2k)$ differs from $\sigma \models \exists j\,(k + 1 = 2j)$, to show why the renaming is needed.
9. [M22] Derive the rule: from $\vdash \{I \wedge B\}\,S\,\{I\}$ and $I \wedge \neg B \Rightarrow Q$ infer $\vdash \{I\}\ \texttt{while } B \texttt{ do } S \texttt{ od}\ \{Q\}$.
10. [M25] Let $R$ be an assertion with no variable that $S$ assigns, and let $\{P\}\,S\,\{Q\}$ be valid. Show that $\{P \wedge R\}\,S\,\{Q \wedge R\}$ is valid. Say which line of the proof fails when $S$ assigns a variable of $R$.

### Lean

The Lean model of the machine MIX has composition, consequence (strengthening the precondition and weakening the postcondition) and the loop rule as theorems about its run function, and each also adds up the running time. The model also lists the rules as an inductive proof system and proves its soundness, the counterpart of the theorem above, again by induction on the derivation. Chapter 12 reads these theorems.

### Notes and history

The system descends from Hoare (1969), whose assignment axiom is already in the backward form used here. The forward rule of Floyd is harder to apply, since it needs an existential quantifier for the old value of the variable. The soundness proof follows the usual shape of Apt, de Boer and Olderog, with the induction on the derivation of the big step relation instead of a fixed point. Completeness is a different matter, and it holds only relative to the assertion language. By a theorem of Cook (1978), if that language is expressive, which means that for each assertion $P$ and program $S$ the strongest postcondition of $P$ under $S$ is again an assertion, and if every assertion true in the integers is taken as an axiom, so that the rule of consequence may use any true implication, then each valid triple is derivable. The rule of consequence of this section, whose premises are implications between assertions in the sense of Section 1, already uses all true implications, and the language of Section 1, with $+$, $\times$ and quantifiers over the integers, is expressive. This volume does not prove the theorem.
