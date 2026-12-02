---
title: Big step semantics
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
## Big step semantics

### Statement

The small step relation tells how a program runs. The big step relation tells only what a run gives: it relates a program and a start state to the final state, with no mention of the steps in between. The price is that a program that never ends has no final state and is related to nothing; the section ends by showing that this is exactly the divergence of the small step relation.

**Definition P7.8.36 (the big step relation).** The relation $\langle S, \sigma \rangle \Downarrow \tau$ is the least relation that satisfies these rules. Rule 1 gives $E$ its result.

1. $\langle E, \sigma \rangle \Downarrow \sigma$ and $\langle \text{skip}, \sigma \rangle \Downarrow \sigma$.
2. $\langle x := e, \sigma \rangle \Downarrow \sigma[x \mapsto \llbracket e \rrbracket\sigma]$.
3. If $\langle S_1, \sigma \rangle \Downarrow \rho$ and $\langle S_2, \rho \rangle \Downarrow \tau$ then $\langle S_1 ; S_2, \sigma \rangle \Downarrow \tau$.
4. If $\llbracket b \rrbracket\sigma$ is true and $\langle S_1, \sigma \rangle \Downarrow \tau$ then $\langle \text{if } b \text{ then } S_1 \text{ else } S_2, \sigma \rangle \Downarrow \tau$.
5. If $\llbracket b \rrbracket\sigma$ is false and $\langle S_2, \sigma \rangle \Downarrow \tau$ then $\langle \text{if } b \text{ then } S_1 \text{ else } S_2, \sigma \rangle \Downarrow \tau$.
6. If $\llbracket b \rrbracket\sigma$ is false then $\langle \text{while } b \text{ do } S, \sigma \rangle \Downarrow \sigma$.
7. If $\llbracket b \rrbracket\sigma$ is true, $\langle S, \sigma \rangle \Downarrow \rho$ and $\langle \text{while } b \text{ do } S, \rho \rangle \Downarrow \tau$ then $\langle \text{while } b \text{ do } S, \sigma \rangle \Downarrow \tau$.

A *derivation* of $\langle S, \sigma \rangle \Downarrow \tau$ is a finite tree of rule instances with this conclusion at the root. Its *height* is the number of rules on its longest path from the root.

**Example P7.8.37.** Here $\langle x := 3 ; y := x + 1, (x = 0, y = 0) \rangle \Downarrow (x = 3, y = 4)$, by rule 3 from $\langle x := 3, \sigma \rangle \Downarrow (x = 3, y = 0)$ and $\langle y := x + 1, (x = 3, y = 0) \rangle \Downarrow (x = 3, y = 4)$, both by rule 2. The tree has height $2$.

**Example P7.8.38.** The derivation for $P_{\text{sum}}$ from $x = 1$ shows how rule 7 builds a loop out of its body and the rest of the loop. Write $W$ for the loop and $B$ for its body, and let $\sigma_0 = (x = 1, y = \cdot)$, $\sigma_1 = (x = 1, y = 0)$, $\sigma_2 = (x = 1, y = 1)$, $\sigma_3 = (x = 0, y = 1)$.

```
<y:=0; W, s0> ⇓ s3                                    rule 3
  <y:=0, s0> ⇓ s1                                     rule 2
  <W, s1> ⇓ s3                                        rule 7  (test true at s1)
    <B, s1> ⇓ s3                                      rule 3
      <y:=y+x, s1> ⇓ s2                               rule 2
      <x:=x-1, s2> ⇓ s3                               rule 2
    <W, s3> ⇓ s3                                      rule 6  (test false at s3)
```

The final state has $y = 1 = 1 \cdot 2 / 2$. The tree has height $4$.

A start state fixes the result.

**Theorem P7.8.39 (determinism).** If $\langle S, \sigma \rangle \Downarrow \tau_1$ and $\langle S, \sigma \rangle \Downarrow \tau_2$ then $\tau_1 = \tau_2$.

*Proof.* The last rule of a derivation is forced, so the premises can be compared one by one. The induction is on the height of the first derivation, for all $\tau_2$. The last rule of the first derivation is fixed by the shape of $S$ and, for an if or a while, by the value of the test. The second derivation ends with a rule that has the same shape and the same test value, so it ends with the same rule. For rules 1, 2 and 6 the result is the same state in both. For rule 3, the premises of the first derivation are $\langle S_1, \sigma \rangle \Downarrow \rho_1$ and $\langle S_2, \rho_1 \rangle \Downarrow \tau_1$, and those of the second are $\langle S_1, \sigma \rangle \Downarrow \rho_2$ and $\langle S_2, \rho_2 \rangle \Downarrow \tau_2$. By the hypothesis for the shorter derivation of the first premise, $\rho_1 = \rho_2$. Then the hypothesis for the second premise gives $\tau_1 = \tau_2$. Rules 4 and 5 have one premise each, and the hypothesis applies. Rule 7 is like rule 3 with the premises $\langle S, \sigma \rangle \Downarrow \rho$ and $\langle W, \rho \rangle \Downarrow \tau$. $\square$

**Example P7.8.40.** By the theorem, the relation is a partial function of $\langle S, \sigma \rangle$. For $P_{\text{sum}}$ and $x = 1$ the final state is the only one that a derivation can have: $(x = 0, y = 1)$.

The big step relation does not tell a loop from its unfolding by rule 6 of the small steps.

**Theorem P7.8.41 (a loop equals its unfolding).** For all $\sigma$ and $\tau$, $\langle \text{while } b \text{ do } S, \sigma \rangle \Downarrow \tau$ if and only if $\langle \text{if } b \text{ then } (S ; \text{while } b \text{ do } S) \text{ else skip}, \sigma \rangle \Downarrow \tau$.

*Proof.* Let $W$ be the loop. If the test is false in $\sigma$: the left side holds only by rule 6 with $\tau = \sigma$. The right side holds only by rule 5 with $\langle \text{skip}, \sigma \rangle \Downarrow \tau$, so $\tau = \sigma$ by rule 1. The two agree. If the test is true: the left side holds only by rule 7, that is, there is a $\rho$ with $\langle S, \sigma \rangle \Downarrow \rho$ and $\langle W, \rho \rangle \Downarrow \tau$. The right side holds only by rule 4 with $\langle S ; W, \sigma \rangle \Downarrow \tau$, and this is by rule 3 the same pair of premises. $\square$

**Example P7.8.42.** For $x = 0$ both sides give $\tau = \sigma$, since the test $\neg(x = 0)$ is false.

A variable that a program does not assign keeps its value.

**Theorem P7.8.43 (the variables that a program does not assign).** If $\langle S, \sigma \rangle \Downarrow \tau$ and $y \notin \text{change}(S)$, then $\tau(y) = \sigma(y)$.

*Proof.* By induction on the height of the derivation. Rules 1 and 6 give $\tau = \sigma$. Rule 2 gives $\tau = \sigma[x \mapsto v]$ with $x \in \text{change}(S)$, so $\tau(y) = \sigma(y)$ for $y \ne x$. For rule 3, $y \notin \text{change}(S_1) \cup \text{change}(S_2)$, so $\rho(y) = \sigma(y)$ and $\tau(y) = \rho(y)$. For rules 4 and 5, $\text{change}$ of the part that runs is in $\text{change}(S)$. For rule 7, $\text{change}(S) = \text{change}(W)$, and both premises give the claim. $\square$

**Example P7.8.44.** For $P_{\text{sum}}$, with $\text{change} = \{x, y\}$, a variable $z$ does not change: from $(x = 2, y = \cdot, z = 9)$ the final state is $(x = 0, y = 3, z = 9)$.

A step in front of a big step is absorbed.

**Lemma P7.8.45 (a step, then a big step).** If $\langle S, \sigma \rangle \to \langle S', \sigma' \rangle$ and $\langle S', \sigma' \rangle \Downarrow \tau$ then $\langle S, \sigma \rangle \Downarrow \tau$.

*Proof.* By induction on the derivation of the step, with one case for each rule of the small steps.

Rule 1 (skip): $S' = E$ and $\sigma' = \sigma$, and $\langle E, \sigma \rangle \Downarrow \tau$ gives $\tau = \sigma$. So $\langle \text{skip}, \sigma \rangle \Downarrow \sigma = \tau$.

Rule 2 (assign): $S' = E$, $\sigma' = \sigma[x \mapsto \llbracket e \rrbracket\sigma]$ and $\tau = \sigma'$, which is the result of rule 2 of the big step.

Rules 4 and 5 (if): $S'$ is the branch that the test selects, and $\langle S', \sigma \rangle \Downarrow \tau$ gives $\langle \text{if } \dots, \sigma \rangle \Downarrow \tau$ by rule 4 or 5 of the big step.

Rule 6 (while): $S' = \text{if } b \text{ then } (S_0 ; W) \text{ else skip}$ with $W = \text{while } b \text{ do } S_0$, and $\sigma' = \sigma$. The theorem on the unfolding gives $\langle W, \sigma \rangle \Downarrow \tau$.

Rule 3 (seq): $S = S_1 ; S_2$ and $\langle S_1, \sigma \rangle \to \langle S_1', \sigma' \rangle$. There are two cases. If $S_1' \ne E$ then $S' = S_1' ; S_2$, and the derivation of $\langle S', \sigma' \rangle \Downarrow \tau$ ends with rule 3 with the premises $\langle S_1', \sigma' \rangle \Downarrow \rho$ and $\langle S_2, \rho \rangle \Downarrow \tau$. By the induction hypothesis for the step of $S_1$, $\langle S_1, \sigma \rangle \Downarrow \rho$, and rule 3 gives $\langle S_1 ; S_2, \sigma \rangle \Downarrow \tau$. If $S_1' = E$ then $S' = S_2$, and $\langle S_2, \sigma' \rangle \Downarrow \tau$. Also $\langle E, \sigma' \rangle \Downarrow \sigma'$, so by the induction hypothesis $\langle S_1, \sigma \rangle \Downarrow \sigma'$, and rule 3 gives $\langle S_1 ; S_2, \sigma \rangle \Downarrow \tau$. $\square$

The two relations agree on the runs that end.

**Theorem P7.8.46 (the two semantics agree).** $\langle S, \sigma \rangle \Downarrow \tau$ if and only if $\langle S, \sigma \rangle \to^* \langle E, \tau \rangle$.

*Proof.* The direction ($\Rightarrow$) builds a run from a derivation, and ($\Leftarrow$) builds a derivation from a run with the lemma above. ($\Rightarrow$) By induction on the height of the derivation. Rule 1: $\text{skip} \to E$ in one step, and $E$ in zero. Rule 2: one step by the assign rule. Rule 3: by the hypothesis $\langle S_1, \sigma \rangle \to^* \langle E, \rho \rangle$, by the lemma on the first part $\langle S_1 ; S_2, \sigma \rangle \to^* \langle S_2, \rho \rangle$, and by the hypothesis $\langle S_2, \rho \rangle \to^* \langle E, \tau \rangle$. Rules 4 and 5: one step to the branch, and then the hypothesis. Rule 6: the steps $W \to I \to \text{skip} \to E$ with the test false (three steps). Rule 7: the steps $W \to I \to S ; W$ (two steps, the test being true), then $\langle S ; W, \sigma \rangle \to^* \langle W, \rho \rangle$ by the lemma on the first part, then $\langle W, \rho \rangle \to^* \langle E, \tau \rangle$ by the hypothesis.

($\Leftarrow$) By induction on the number $m$ of steps. For $m = 0$: $S = E$ and $\tau = \sigma$, and $\langle E, \sigma \rangle \Downarrow \sigma$ by rule 1. For $m > 0$ the first step is $\langle S, \sigma \rangle \to \langle S', \sigma' \rangle$ and the rest is $\langle S', \sigma' \rangle \to^{m-1} \langle E, \tau \rangle$. By the hypothesis $\langle S', \sigma' \rangle \Downarrow \tau$, and by the lemma $\langle S, \sigma \rangle \Downarrow \tau$. $\square$

**Example P7.8.47.** For $P_{\text{sum}}$ from $x = 2$ the small step run of the last section ends in $(x = 0, y = 3)$ after $12$ steps, and by the theorem the big step derivation from $x = 2$ ends in the same state.

The runs that do not end correspond to the programs without a derivation.

**Corollary P7.8.48 (divergence).** The following are equivalent: (a) there is no $\tau$ with $\langle S, \sigma \rangle \Downarrow \tau$; (b) the run of $\langle S, \sigma \rangle$ is infinite.

*Proof.* By determinism and the theorem on the stuck states, the run from $\langle S, \sigma \rangle$ is unique, and it is either finite, ending at some $\langle E, \tau \rangle$, or infinite. A finite run is the same as $\langle S, \sigma \rangle \to^* \langle E, \tau \rangle$ for some $\tau$, which by the theorem is $\langle S, \sigma \rangle \Downarrow \tau$. So (a) fails if and only if the run is finite. $\square$

**Example P7.8.49.** For $\text{while true do skip}$ no derivation exists: the only rule that could apply is rule 7, and since skip leaves the state unchanged, its second premise is the conclusion again, so a derivation would have an infinite path, but a derivation is finite. This agrees with the infinite run of the last section.

### Examples

**A conditional.** $\langle \text{if } x < y \text{ then } z := x \text{ else } z := y, (x = 6, y = 4, z = 0) \rangle \Downarrow (x = 6, y = 4, z = 4)$ by rule 5 with the premise $\langle z := y, \sigma \rangle \Downarrow (x = 6, y = 4, z = 4)$.

**Two programs with one result.** The statements $x := x + 1 ; x := x + 1$ and $x := x + 2$ have the same big step result in each state: from $x = v$ the first gives $x = v + 1$ and then $v + 2$, and the second gives $v + 2$. Two statements with the same results in all states are called *equivalent*. Their small step runs differ in length ($2$ and $1$).

**Associativity of sequence.** The statements $(S_1 ; S_2) ; S_3$ and $S_1 ; (S_2 ; S_3)$ are equivalent. The derivations differ in the tree and give the same final state, since both compute $\langle S_3, \rho_2 \rangle$ after $\langle S_2, \rho_1 \rangle$ after $\langle S_1, \sigma \rangle$.

### Exercises

Exercises 1 and 2 build derivations, and 3, 6 and 7 are cases of the proofs of the section. Exercises 4, 5, 9 and 10 are about equivalence of statements, defined in Exercise 9. Exercise 8 extends Theorem P7.8.13 to statements, and Exercise 12 compares the size of a derivation with the number of steps.

1. [10] Give the derivation of $\langle x := x + 1 ; x := x \cdot 2, (x = 3) \rangle \Downarrow (x = 8)$.
2. [15] Give the derivation tree of $P_{\text{sum}}$ from $x = 2$, with its states, and its height.
3. [M20] Write the case of rule 7 in the proof of determinism with all details.
4. [M20] Prove that $(S_1 ; S_2) ; S_3$ and $S_1 ; (S_2 ; S_3)$ are equivalent.
5. [20] Prove that $x := x + 1 ; x := x + 1$ and $x := x + 2$ are equivalent.
6. [M25] Prove the theorem on the variables that a program does not assign in the cases of rules 4 and 7 with all details.
7. [M25] Prove by induction on a derivation that no derivation of $\langle \text{while true do skip}, \sigma \rangle \Downarrow \tau$ exists.
8. [M25] Prove that if $\langle S, \sigma \rangle \Downarrow \tau$ and $\sigma$, $\sigma_1$ agree on $\text{vars}(S)$ (the variables that occur in $S$), then $\langle S, \sigma_1 \rangle \Downarrow \tau_1$ for a $\tau_1$ that agrees with $\tau$ on $\text{vars}(S)$.
9. [M25] Define $S_1 \sim S_2$ ($S_1$ and $S_2$ are equivalent) as: for all $\sigma, \tau$, $\langle S_1, \sigma \rangle \Downarrow \tau$ iff $\langle S_2, \sigma \rangle \Downarrow \tau$. Prove that $S_1 \sim S_1'$ implies $S_1 ; S_2 \sim S_1' ; S_2$ and $S_2 ; S_1 \sim S_2 ; S_1'$.
10. [M25] Prove that $\text{while } b \text{ do } S$ and $\text{if } b \text{ then } (S ; \text{while } b \text{ do } S) \text{ else skip}$ are equivalent.
11. [M30] Prove the case of the sequence rule in the lemma on a step and a big step in the form in which the first part ends: $S_1' = E$.
12. [M25] Show that the number of rule instances in a derivation of $P_{\text{sum}}$ from $x = n$ is $4n + 3$, and compare with the number of small steps $4n + 4$.

### Lean

Chapter 11 does not define the big step relation. Its evaluator `Com.exec` with fuel stands in for it: a value `some τ` for some amount of fuel means that the statement ends in $\tau$. Section 11.2 names the inductive predicate, with one constructor for each rule, as the second way to write the semantics, and Exercise 11.3-6 proves that the evaluator is monotone in the fuel, the first step towards the agreement of the two forms.

### Notes and history

The big step form is called natural semantics, and it is the form of the evaluation rules of the languages of the 1980s. For a language like this one, without nondeterminism or concurrency, the two forms give the same result. For a language with a parallel construct the two forms differ, and the small step form is the one that is used.
