---
title: Logical equivalence and the laws of logic
sources: [Vel19, LLM18]
reads_with: [Vel19:1.2, Vel19:1.5, LLM18:3.2]
requires: [P1.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Logical equivalence and the laws of logic

### Statement

A proof often replaces a statement by another that says the same thing and is easier to use: a hypothesis becomes a case distinction, a denial is pushed inside a bracket. Such a replacement is safe only if "says the same thing" has an exact meaning, and it is practical only if a short list of laws can do the work of a table.

**Definition P1.1.19 (logical equivalence).** Two statement forms $A$ and $B$ in the variables $P_1, \dots, P_n$ are *logically equivalent*, written $A \equiv B$, when they have the same truth value in each of the $2^n$ rows of the table. Equivalently, $A \leftrightarrow B$ is a tautology.

Lean: for `Prop` the relation `Iff`; a law is a theorem `A ↔ B` (Lean core).

**Example P1.1.20.** $P \to Q \equiv \neg P \vee Q$ by Rule 1 of Theorem P1.1.10. By contrast $P \wedge Q$ and $P \vee Q$ are not equivalent, because they differ in the rows TF and FT.

**Example P1.1.21.** The forms $P \to (Q \to R)$ and $(P \wedge Q) \to R$ are equivalent. Each is F in exactly one row of the eight, the row with $P$ = T, $Q$ = T and $R$ = F, and each is T in the other seven. This is the first instance of the exportation law below.

A proof cannot stop for a table at every step, so every later chapter uses the ten laws below without comment.

**Theorem P1.1.22 (the laws of logic).** For all statement forms $P$, $Q$ and $R$:

1. Double negation: $\neg\neg P \equiv P$.
2. Commutative laws: $P \wedge Q \equiv Q \wedge P$ and $P \vee Q \equiv Q \vee P$.
3. Associative laws: $(P \wedge Q) \wedge R \equiv P \wedge (Q \wedge R)$ and the same for $\vee$.
4. Distributive laws: $P \wedge (Q \vee R) \equiv (P \wedge Q) \vee (P \wedge R)$ and $P \vee (Q \wedge R) \equiv (P \vee Q) \wedge (P \vee R)$.
5. De Morgan laws: $\neg (P \wedge Q) \equiv \neg P \vee \neg Q$ and $\neg (P \vee Q) \equiv \neg P \wedge \neg Q$.
6. Idempotent laws: $P \wedge P \equiv P$ and $P \vee P \equiv P$.
7. Absorption: $P \vee (P \wedge Q) \equiv P$ and $P \wedge (P \vee Q) \equiv P$.
8. Identity and domination: $P \wedge \top \equiv P$, $P \vee \bot \equiv P$, $P \wedge \bot \equiv \bot$ and $P \vee \top \equiv \top$, where $\top$ is a true statement and $\bot$ a false one.
9. Complement: $P \vee \neg P \equiv \top$ and $P \wedge \neg P \equiv \bot$.
10. Exportation: $(P \wedge Q) \to R \equiv P \to (Q \to R)$.

Lean: `not_not`, `and_comm`, `or_comm`, `and_assoc`, `or_assoc`, `and_or_left`, `or_and_left`, `not_and_or`, `not_or`, `and_self`, `or_self`, `and_imp` (rule 10); each is in Mathlib or Lean core.

*Proof.* Every law is a comparison of two columns of a table with at most eight rows, so the proof is mechanical. Four cases with less obvious tables are written out: the first De Morgan law, the second distributive law, absorption and exportation. For the distributive law and absorption the idea is to split on the value of $P$ instead of listing rows, so that one case settles several rows at once.

For the first De Morgan law the four rows are enough. The form $\neg(P \wedge Q)$ has the values F, T, T, T in the rows TT, TF, FT, FF. The form $\neg P \vee \neg Q$ has the values F or F, F or T, T or F, T or T, which are F, T, T, T. The columns agree.

For the second distributive law, split on $P$. The form $P \vee (Q \wedge R)$ is T when $P$ is T, and when $P$ is F it has the value of $Q \wedge R$. The form $(P \vee Q) \wedge (P \vee R)$ is T when $P$ is T, since both parts are T, and when $P$ is F it equals $Q \wedge R$. So the two forms agree in every row. The first distributive law has the same argument with the roles of T and F, and of $\wedge$ and $\vee$, exchanged.

For absorption, split on $P$ again. When $P$ is T, $P \vee (P \wedge Q)$ is T. When $P$ is F, then $P \wedge Q$ is F, and the form is F. So the form has the value of $P$, and the second law is the same.

For exportation, look for the rows where a form can be false. Both forms are F in exactly the row $P$ = T, $Q$ = T, $R$ = F. In this row $(P \wedge Q) \to R$ has T hypothesis and F conclusion, and $P \to (Q \to R)$ has T hypothesis and the conclusion $T \to F$, which is F. In every other row both forms are T, since a false hypothesis anywhere in the chain gives T, and a true conclusion gives T. $\square$

**Example P1.1.23.** The De Morgan laws are the rules for denying a compound statement. The first law gives the denial of "$x > 0$ and $x < 10$" as "$x \le 0$ or $x \ge 10$", and the second gives the denial of "$n$ is even or $n > 100$" as "$n$ is odd and $n \le 100$".

**Example P1.1.24.** Exportation is the reason a proof of "if $A$ and $B$, then $C$" may assume $A$, then assume $B$, and then prove $C$. Take $A$: "$n$ is divisible by $4$", $B$: "$n > 0$", $C$: "$n \ge 4$". The proof assumes $4 \mid n$ and $n > 0$ and shows $n \ge 4$, since $n$ is a positive multiple of $4$.

A law is useful inside a larger statement only if the replacement can be made on a part. The next theorem says that it can.

**Theorem P1.1.25 (replacement).** Let $A \equiv B$. If $F$ is a statement form that contains $A$ as a part, and $F'$ is the form that results when this part is replaced by $B$, then $F \equiv F'$.

Lean: the tactic `rw` with a theorem of the form `A ↔ B` replaces `A` by `B` in a goal (Lean core).

*Proof.* The truth value of $F$ depends on its parts only through their truth values. Take any row of the table of $F$. In this row $A$ and $B$ have the same truth value, so replacing one by the other changes no input to the rest of $F$, and $F$ and $F'$ have the same value. $\square$

**Example P1.1.26.** To simplify $(P \to Q) \wedge (P \to \neg Q)$, remove the implications first. The rule $P \to Q \equiv \neg P \vee Q$ gives $(\neg P \vee Q) \wedge (\neg P \vee \neg Q)$. The second distributive law, read from right to left with $\neg P$ in the role of $P$, gives $\neg P \vee (Q \wedge \neg Q)$. The complement law gives $\neg P \vee \bot$, and the identity law gives $\neg P$. A table with four rows confirms it: both sides are F in the rows TT and TF, and T in the rows FT and FF.

**Example P1.1.27.** The form $\neg (P \to Q)$ is $\neg(\neg P \vee Q)$, which is $\neg\neg P \wedge \neg Q$ by the second De Morgan law, and so $P \wedge \neg Q$. This is Rule 3 of Theorem P1.1.10, now obtained from the laws with no table.

The laws rewrite one form into another by hand. A different question is whether every form can be brought to one standard shape, and the answer is yes: the shape is read directly from the table, and it shows that three connectives are enough.

**Definition P1.1.28 (disjunctive normal form).** A *literal* is a variable or the negation of a variable. A *conjunction of literals* with each variable once is a *minterm*. A form is in *disjunctive normal form* (DNF) when it is a disjunction of minterms.

Lean: no name; the form is built by hand, or by `Decidable` evaluation of a `Bool` function.

**Example P1.1.29.** The form $P \oplus Q$ is true in the rows TF and FT, and each true row gives a minterm, so its DNF is $(P \wedge \neg Q) \vee (\neg P \wedge Q)$. The form $P \leftrightarrow Q$ is true in the rows TT and FF, and its DNF is $(P \wedge Q) \vee (\neg P \wedge \neg Q)$.

**Example P1.1.30.** The majority of three statements, true when at least two of $P$, $Q$ and $R$ are true, holds in the rows TTF, TFT, FTT and TTT. Its DNF therefore has four minterms: $(P \wedge Q \wedge \neg R) \vee (P \wedge \neg Q \wedge R) \vee (\neg P \wedge Q \wedge R) \vee (P \wedge Q \wedge R)$.

Both examples follow one recipe, and the recipe works for every form that is true somewhere.

**Theorem P1.1.31 (normal form).** Every statement form with at least one row of value T is equivalent to a form in DNF. Every statement form is equivalent to a form built from $\neg$, $\wedge$ and $\vee$ alone.

Lean: no name; for a given form the tactic `tauto` proves the equivalence of the form and its DNF (Mathlib).

*Proof.* The idea is to read the table as a recipe, with one minterm for each row where the form is true. Let the form $A$ have the variables $P_1, \dots, P_n$. For each row where $A$ is T, write the minterm that is T in this row and F in every other row: take the literal $P_i$ when the row has T for $P_i$, and $\neg P_i$ when it has F. The disjunction of these minterms is T exactly in the rows where $A$ is T, so it is equivalent to $A$. For the second claim, a form with no row of value T is a contradiction, and $P_1 \wedge \neg P_1$ is equivalent to it. $\square$

### Proof

The list need not be memorized, since a table proves any law; it is better to see what each law does. The commutative, associative, idempotent and double negation laws only rearrange a form. The De Morgan and distributive laws move a negation or a connective across a bracket. Absorption, identity, domination and complement remove a part whose value is already known, and exportation, with Rule 1 of Theorem P1.1.10, handles the implication. A proof then reads as a calculation, each line equivalent to the line before, with the law named at each step.

A table is the safer check when the form shows no pattern, but its length doubles with each variable. A calculation by laws stays short when the form has structure, because replacement lets it change one part without looking at the whole.

### Examples

**Example P1.1.32 (a calculation).** Show that $(P \vee Q) \wedge (\neg P \vee R) \to (Q \vee R)$ is a tautology. The eight rows each give T, but cases on $P$ are shorter. Suppose the hypothesis is true. If $P$ is T, then $\neg P$ is F, so the part $\neg P \vee R$ forces $R$ to be T, and $Q \vee R$ is T; if $P$ is F, then the part $P \vee Q$ forces $Q$ to be T, and again $Q \vee R$ is T. This is the *resolution rule*; many programs that prove statements are built on it.

**Example P1.1.33 (the number of rows).** A DNF of a form with $n$ variables has at most $2^n$ minterms, one for each row. The form $P_1 \oplus P_2 \oplus P_3$ is T when an odd number of the three variables is T, which is the rows TFF, FTF, FFT and TTT, so $4$ of $8$ rows, and its DNF has four minterms.

**Example P1.1.34 (a form that does not simplify as expected).** Exportation does not extend to a left bracket. The forms $(P \to Q) \to R$ and $P \to (Q \to R)$ are not equivalent: in the rows with $P$ = F, $Q$ = F, $R$ = F and with $P$ = F, $Q$ = T, $R$ = F the first form is F and the second is T. So an expression with two implications needs brackets. Mathlib and Lean read $P \to Q \to R$ as $P \to (Q \to R)$.

### Exercises

Exercises 1 to 3 practise the rewriting of the implication, De Morgan and the normal form. Exercises 4 and 5 prove the rules of inference that every proof uses, modus ponens, the disjunctive syllogism and modus tollens; Exercise 4 asks for the proof with and without a table. Exercise 6 derives two laws from the others, Exercises 7 and 8 ask for equivalences to be proved and tested on an example, and Exercise 9 counts the forms without negation.

1. [10] Use the laws to show $\neg(P \to Q) \equiv P \wedge \neg Q$ and $\neg (P \wedge \neg Q) \equiv P \to Q$.
2. [12] Write the denial of each statement with no negation sign left in front of a bracket: (a) $x \ge 3$ and $y < 2$; (b) $n$ is prime or $n$ is a square; (c) if $a > 0$ then $a^2 > 0$.
3. [15] Write the DNF of $P \to Q$ and of $(P \to Q) \wedge (Q \to P)$.
4. [M16] Show by a table that $P \wedge (P \to Q) \to Q$ is a tautology. Give a one-line argument that does not use a table.
5. [M18] Show that $(P \vee Q) \wedge \neg P \to Q$ is a tautology (the rule of the disjunctive syllogism), and that $(P \to Q) \wedge \neg Q \to \neg P$ is a tautology (the rule of the modus tollens).
6. [M20] Prove the first distributive law and the second De Morgan law from the other laws of the theorem, with no table for them.
7. [M22] Show that $(P \to Q) \wedge (R \to Q) \equiv (P \vee R) \to Q$, and give an example with numbers.
8. [M24] Show that $P \leftrightarrow (Q \leftrightarrow R) \equiv (P \leftrightarrow Q) \leftrightarrow R$, so the connective $\leftrightarrow$ is associative, and find in how many of the eight rows the form is T.
9. [M28] Count the forms in the variables $P$ and $Q$ up to equivalence that are built only from $\wedge$ and $\vee$ with no negation and no constants, and give a list of them.

### Lean

Most laws of Theorem P1.1.22 are already lemmas of Mathlib or Lean core, listed under the theorem, so a Lean proof cites them instead of proving them again, and the theorem of replacement is the tactic `rw`. For a form of two or three variables over `Bool`, `decide` checks the table, and for a statement of `Prop`, `tauto` proves every propositional tautology.

### Notes and history

De Morgan stated his two laws in 1847. The algebra of Boole, from 1847 and 1854, treats $\wedge$ and $\vee$ as multiplication and addition of a two-element system, and the distributive law of $\vee$ over $\wedge$ is the law that has no counterpart in the algebra of numbers. The rule of resolution of Example P1.1.32 is due to Robinson, who used it in 1965 for a program that proves theorems.

The normal forms of this section appear in TAOCP in Volume 4, in the work on Boolean functions. This volume needs only the laws for the rewriting of conditions in a proof and in a program, such as the exit condition of a loop, which Chapter 8 negates.
