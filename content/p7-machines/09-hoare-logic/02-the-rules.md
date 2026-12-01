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

Section 1 defined the validity of a triple through all runs. To check a triple of a long program, nobody lists the runs. The rules of this section build a valid triple of a program from valid triples of its parts. There is one rule for each construct of the language, and one rule that changes the assertions.

**Definition P7.9.14 (substitution).** Let $P$ be an assertion, $x$ a variable and $e$ an expression. The assertion $P[e/x]$ is $P$ with $e$ in place of each free occurrence of $x$. A bound variable of $P$ that occurs in $e$ is renamed first, so that $e$ keeps its meaning.

**Example P7.9.15.** For $P = (x > y \wedge x + y = 10)$ and $e = x + 1$ the substitution gives $P[e/x] = (x + 1 > y \wedge x + 1 + y = 10)$. For the same $P$ and $e = y$ it gives $y > y \wedge 2y = 10$, which no state satisfies.

**Example P7.9.16.** Let $P = \exists k\,(x = 2k)$ and $e = k + 1$. The variable $k$ is bound in $P$ and occurs in $e$. Rename it: $P = \exists j\,(x = 2j)$. Then $P[e/x] = \exists j\,(k + 1 = 2j)$. Without the renaming the result would be $\exists k\,(k + 1 = 2k)$, which is a different claim: it is true, since $k = 1$ works, while the first says that $k + 1$ is even.

**Lemma P7.9.17 (substitution).** For each state $\sigma$, $\sigma \models P[e/x]$ holds if and only if $\sigma[x \mapsto [\![e]\!]\sigma] \models P$.

*Proof.* First, for each expression $t$, $[\![t[e/x]]\!]\sigma = [\![t]\!]\,\sigma[x \mapsto [\![e]\!]\sigma]$. This is by induction on $t$. If $t$ is $x$, both sides are $[\![e]\!]\sigma$. If $t$ is another variable or a constant, both sides are $[\![t]\!]\sigma$, since the update does not touch it. If $t = t_1 + t_2$ (or another operator), the two sides are the sum of the values of the parts, and the induction hypothesis applies to each. Next, induct on $P$. A test compares two expressions, and the first step gives the result. The connectives follow from the hypothesis. For $\exists j\,P_1$, the renaming ensures that $j$ is not in $e$ and is not $x$. A state $\sigma[j \mapsto v]$ has $[\![e]\!]\sigma[j \mapsto v] = [\![e]\!]\sigma$, so the update of $x$ and the update of $j$ commute, and the hypothesis applies for each $v$. The case $\forall$ is the same. $\square$

**Definition P7.9.18 (the proof system).** A triple is *derivable*, written $\vdash \{P\}\,S\,\{Q\}$, when it follows from the six rules below.

1. *Skip.* $\vdash \{P\}\ \texttt{skip}\ \{P\}$.
2. *Assignment.* $\vdash \{P[e/x]\}\ x := e\ \{P\}$.
3. *Composition.* From $\vdash \{P\}\,S_1\,\{R\}$ and $\vdash \{R\}\,S_2\,\{Q\}$ infer $\vdash \{P\}\,S_1 ; S_2\,\{Q\}$.
4. *Conditional.* From $\vdash \{P \wedge B\}\,S_1\,\{Q\}$ and $\vdash \{P \wedge \neg B\}\,S_2\,\{Q\}$ infer $\vdash \{P\}\ \texttt{if } B \texttt{ then } S_1 \texttt{ else } S_2 \texttt{ fi}\ \{Q\}$.
5. *Loop.* From $\vdash \{I \wedge B\}\,S\,\{I\}$ infer $\vdash \{I\}\ \texttt{while } B \texttt{ do } S \texttt{ od}\ \{I \wedge \neg B\}$.
6. *Consequence.* From $P \Rightarrow P_1$, $\vdash \{P_1\}\,S\,\{Q_1\}$ and $Q_1 \Rightarrow Q$ infer $\vdash \{P\}\,S\,\{Q\}$.

The assertion $I$ of the loop rule is the *loop invariant*. Section 3 studies it. The assignment rule reads backwards: to know that $Q$ holds after $x := e$, ask that $Q$ with $e$ in place of $x$ holds before. The reason is the lemma above: the state after the assignment is the old state with $x$ updated, and $Q$ is true in it exactly when $Q[e/x]$ is true in the old one.

**Example P7.9.19.** The assignment $x := x + 1$ with the postcondition $x \ge 5$ has the precondition $x + 1 \ge 5$, which is $x \ge 4$. The assignment $x := y$ with the postcondition $x = y$ has the precondition $y = y$, which is $\mathit{true}$.

**Example P7.9.20.** The assignment $y := 2 x$ with the postcondition $y > 6 \wedge x > 0$ has the precondition $2x > 6 \wedge x > 0$, which is equivalent to $x > 3$.

**Theorem P7.9.21 (soundness).** Each derivable triple is valid.

*Proof.* The proof is by induction on the derivation. It is enough to show that each rule takes valid premises to a valid conclusion. For the rules 1 to 6 write $\sigma$ for a state with $\sigma \models P$, where $P$ is the precondition of the conclusion.

*Skip.* $\langle \texttt{skip}, \sigma \rangle \to \tau$ forces $\tau = \sigma$, and $\sigma \models P$.

*Assignment.* Let $\sigma \models P[e/x]$ and $\langle x := e, \sigma \rangle \to \tau$. Then $\tau = \sigma[x \mapsto [\![e]\!]\sigma]$. By the substitution lemma $\tau \models P$.

*Composition.* Let $\sigma \models P$ and $\langle S_1 ; S_2, \sigma \rangle \to \tau$. By the rule of the big step there is a $\sigma'$ with $\langle S_1, \sigma \rangle \to \sigma'$ and $\langle S_2, \sigma' \rangle \to \tau$. The first premise gives $\sigma' \models R$, and the second gives $\tau \models Q$.

*Conditional.* Let $\sigma \models P$. If $B$ is true in $\sigma$, then $\sigma \models P \wedge B$ and the run is the run of $S_1$, so the first premise gives $\tau \models Q$. If $B$ is false, the second premise is used in the same way.

*Loop.* Let $\sigma \models I$ and $\langle W, \sigma \rangle \to \tau$, with $W$ the loop. Induct on the number of uses of the rule for the true test in the derivation of this fact. If $B$ is false in $\sigma$, then $\tau = \sigma$ and $\tau \models I \wedge \neg B$. If $B$ is true in $\sigma$, there is a $\sigma'$ with $\langle S, \sigma \rangle \to \sigma'$ and $\langle W, \sigma' \rangle \to \tau$, the second with one use less. Since $\sigma \models I \wedge B$, the premise gives $\sigma' \models I$, and the hypothesis of the induction gives $\tau \models I \wedge \neg B$.

*Consequence.* This is part (e) of the theorem of Section 1. $\square$

The proof of the loop rule is the one place where an induction is needed. The number of passes of a run is not known, and the induction takes the place of the unknown count. The soundness holds for partial correctness only: the induction runs on a derivation of $\langle W, \sigma \rangle \to \tau$, and such a derivation exists only when the loop stops.

**Example P7.9.22 (swap).** The program $t := x ; x := y ; y := t$ with the logical variables $x_0, y_0$.

A *proof outline* writes the assertion before and after each statement. The outline of the swap is:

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

Read the table from the bottom. Line 8 is the postcondition. Each assignment gives the assertion above it by substitution. Line 2 is then equivalent to line 1.

**Example P7.9.23 (absolute value).** The program $\texttt{if } x < 0 \texttt{ then } y := -x \texttt{ else } y := x \texttt{ fi}$ meets $\{\mathit{true}\}\ \cdot\ \{y \ge 0 \wedge (y = x \vee y = -x)\}$. In the first branch the assignment rule gives the precondition $-x \ge 0 \wedge (-x = x \vee -x = -x)$, which is $x \le 0$. The assertion $\mathit{true} \wedge x < 0$ implies it. In the second branch the precondition is $x \ge 0 \wedge (x = x \vee x = -x)$, which is $x \ge 0$, and $\mathit{true} \wedge \neg(x < 0)$ implies it. The rule of the conditional gives the triple.

**Example P7.9.24 (a rule that is not sound).** The rule that looks natural, $\vdash \{P\}\ x := e\ \{P[e/x]\}$, with the substitution in the postcondition, is wrong. Take $P = (x = 0)$ and the assignment $x := 1$. The rule gives $\{x = 0\}\ x := 1\ \{1 = 0\}$, and the postcondition is $\mathit{false}$. The state $x = 0$ satisfies the precondition and ends in $x = 1$, so the triple is not valid. The same example shows that the assignment rule cannot be used forwards by merely replacing the variable.

**Derived rule (the one armed conditional).** The program $\texttt{if } B \texttt{ then } S \texttt{ fi}$ stands for $\texttt{if } B \texttt{ then } S \texttt{ else skip fi}$. From $\vdash \{P \wedge B\}\,S\,\{Q\}$ and $P \wedge \neg B \Rightarrow Q$ it follows that $\vdash \{P\}\ \texttt{if } B \texttt{ then } S \texttt{ fi}\ \{Q\}$. For the second branch, skip has the triple $\{Q\}\,\texttt{skip}\,\{Q\}$ and consequence turns $P \wedge \neg B$ into $Q$.

**Example P7.9.25 (maximum).** Let $S$ be $\texttt{if } y > x \texttt{ then } x := y \texttt{ fi}$. The triple $\{x = x_0 \wedge y = y_0\}\,S\,\{x \ge x_0 \wedge x \ge y_0 \wedge (x = x_0 \vee x = y_0)\}$ is derivable. The branch $x := y$ has the precondition $y \ge x_0 \wedge y \ge y_0 \wedge (y = x_0 \vee y = y_0)$, and from $x = x_0 \wedge y = y_0 \wedge y > x$ this follows, since $y = y_0$ and $y > x = x_0$. For the case $y \le x$ the postcondition holds already, since $x = x_0 \ge y_0 = y$.

### Examples

**A proof of a short program with a table.** Prove $\{x = 3\}\ y := x + 1 ; z := 2y\ \{z = 8\}$. Read from the bottom. The postcondition $z = 8$ with $z := 2y$ gives the precondition $2y = 8$. This with $y := x + 1$ gives $2(x + 1) = 8$, which is $x = 3$. It is the given precondition, so the triple is derivable. The run from $x = 3$ gives $y = 4$ and $z = 8$.

**A derivation that needs consequence.** Prove $\{x \ge 0\}\ y := x + 1\ \{y > 0\}$. The assignment rule gives $\{x + 1 > 0\}\ y := x + 1\ \{y > 0\}$. The implication $x \ge 0 \Rightarrow x + 1 > 0$ holds on the integers, so consequence gives the triple. The rule of consequence is the place where facts about the integers enter.

**The loop rule on $\mathrm{W}_1$ in part.** The body of $\mathrm{W}_1$ is $i := i + 1 ; s := s + i$. With the invariant $2s = i(i+1)$ and the postcondition of the body the same, the assignment rule gives, from the bottom, the assertion $2(s + i) = i(i+1)$ before $s := s + i$. Another step with $i := i + 1$ gives $2(s + i + 1) = (i+1)(i+2)$ before the body. The assertion $2s = i(i+1)$ implies it, because $(i+1)(i+2) = i(i+1) + 2(i+1)$ and so $2s + 2(i + 1) = (i+1)(i+2)$. Section 3 gives the full proof with the exit and the entry.

### Exercises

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

The Lean model of the machine MIX has the rules of this section as theorems about `State.run`. The composition rule is `TAOCP.MIX.Triple.seq`, the rule of consequence is `TAOCP.MIX.Triple.conseq` (with `Triple.pre` and `Triple.post` for the two halves), and the loop rule is `TAOCP.MIX.Triple.loop`. Each rule also adds up the time. The inductive `TAOCP.MIX.Derives` lists the rules as a proof system, and `TAOCP.MIX.Derives.sound` is the soundness theorem. It is the counterpart of the theorem of this section, with the same proof by induction on the derivation. Chapter 12 reads them.

### Notes and history

The system of six rules is the one of Hoare (1969), with the assignment rule in the backward form that Gries and others prefer, since it is a rule that can be applied by a machine. The forward rule of Floyd needs an existential quantifier for the old value and is harder to use by hand. The soundness proof here follows the usual shape of Apt, de Boer and Olderog, with the induction on the derivation of the big step relation instead of a fixed point. The completeness of the system, in the sense of Cook (1978), says that each valid triple is derivable when the assertions can express all of the facts about the integers that the rule of consequence needs. This is not proved in this volume.
