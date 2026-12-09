---
title: Statements and connectives
sources: [Vel19, LLM18]
reads_with: [Vel19:1.1, Vel19:1.2, LLM18:3.1]
requires: [P0]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Statements and connectives

### Statement

A proof can only speak about sentences that are definitely true or definitely false, so the first task is to say which sentences those are and how simple ones combine into compound ones. The five connectives do the combining, and the implication among them is the one a proof uses most and a beginner misreads most.

**Definition P1.1.1 (statement).** A *statement* is a sentence that is either true or false, and never both. Its *truth value* is T when it is true and F when it is false. A sentence with a free variable, such as "$x + 1 = 5$", is not a statement until a value is given to $x$.

Lean: the type `Prop` holds the statements of Lean, and `True` and `False` are the two constant statements (Lean core).

**Example P1.1.2.** "$17$ is prime" is a statement, and its truth value is T. "$2^{10} = 1000$" is a statement with truth value F, since $2^{10} = 1024$. A false statement is still a statement: the definition asks for a definite truth value, not for T.

**Example P1.1.3.** "Close the door" is not a statement, and neither is "$n$ is even" while $n$ has no value. Give $n$ the value $6$ and the sentence becomes the true statement "$6$ is even". Sentences of this kind are the predicates of Section 3.

A connective must fix the truth value of the compound from the truth values of its parts alone, so each one is defined by a table.

**Definition P1.1.4 (connectives).** Let $P$ and $Q$ be statements. The statement $\neg P$ (not $P$) is true when $P$ is false. The statement $P \wedge Q$ ($P$ and $Q$) is true when both are true. The statement $P \vee Q$ ($P$ or $Q$) is true when at least one is true. The statement $P \to Q$ ($P$ implies $Q$, or if $P$ then $Q$) is false exactly when $P$ is true and $Q$ is false. The statement $P \leftrightarrow Q$ ($P$ if and only if $Q$) is true exactly when $P$ and $Q$ have the same truth value. The table gives all five.

| $P$ | $Q$ | $\neg P$ | $P \wedge Q$ | $P \vee Q$ | $P \to Q$ | $P \leftrightarrow Q$ |
|---|---|---|---|---|---|---|
| T | T | F | T | T | T | T |
| T | F | F | F | T | F | F |
| F | T | T | F | T | T | F |
| F | F | T | F | F | T | T |

Lean: `Not`, `And` (written `∧`), `Or` (`∨`), implication as the arrow `→`, and `Iff` (`↔`) (Lean core).

**Example P1.1.5.** Let $P$ be "$5 > 3$" (true) and $Q$ be "$5$ is even" (false). Row TF of the table gives $P \wedge Q$ false, $P \vee Q$ true and $P \to Q$ false, while the reversed implication $Q \to P$ is true, because its hypothesis is false. So one pair of statements gives an implication and its converse opposite truth values. The statement $\neg Q$ is T, so $P \wedge \neg Q$ is T.

**Example P1.1.6.** In daily speech "or" often means "one or the other, but not both". The connective $\vee$ does not: it is the *inclusive* or, true also when both parts are true, so "$3 < 5$ or $4 < 6$" is true. The exclusive or $P \oplus Q$ is the statement $(P \vee Q) \wedge \neg (P \wedge Q)$, and it is true exactly when $P$ and $Q$ have different truth values.

Proofs constantly turn an implication around, so the three statements that can be built from $P \to Q$ by exchanging or negating its parts need names.

**Definition P1.1.7 (converse, contrapositive, negation of an implication).** For the implication $P \to Q$, the *converse* is $Q \to P$, the *contrapositive* is $\neg Q \to \neg P$, and the *inverse* is $\neg P \to \neg Q$. In $P \to Q$, the statement $P$ is the *hypothesis* and $Q$ is the *conclusion*.

**Example P1.1.8.** Take "if $n$ is divisible by $4$, then $n$ is even". Its converse is "if $n$ is even, then $n$ is divisible by $4$", and its contrapositive is "if $n$ is odd, then $n$ is not divisible by $4$". The original and the contrapositive are true for every integer $n$. The converse is false: $n = 6$ is even and $4 \nmid 6$. So one true implication can have a false converse, and a proof must never swap the two.

**Example P1.1.9.** Take "if $x > 2$, then $x^2 > 4$" for real $x$. The contrapositive is "if $x^2 \le 4$, then $x \le 2$", which is true. The converse is "if $x^2 > 4$, then $x > 2$", which is false for $x = -3$. Again the contrapositive, and not the converse, is the statement that can stand in for the original.

The examples show that an implication, its contrapositive and its converse behave differently. The next theorem says exactly how: rules 1 to 4 let a proof replace $P \to Q$ by a statement of another shape, and rule 5 warns against the one replacement that is not allowed.

**Theorem P1.1.10 (the implication).** For all statements $P$ and $Q$:

1. $P \to Q$ has the same truth value as $\neg P \vee Q$;
2. $P \to Q$ has the same truth value as its contrapositive $\neg Q \to \neg P$;
3. $\neg (P \to Q)$ has the same truth value as $P \wedge \neg Q$;
4. $P \leftrightarrow Q$ has the same truth value as $(P \to Q) \wedge (Q \to P)$;
5. $P \to Q$ and its converse $Q \to P$ do not always have the same truth value.

Lean: `imp_iff_not_or` (rule 1), `not_imp_not` (rule 2), `Classical.not_imp` or `not_imp` (rule 3) and `iff_def` (rule 4); each is in Mathlib or Lean core.

*Proof.* The truth value of a statement built from $P$ and $Q$ is fixed by the values of $P$ and $Q$, so four rows settle everything, and each rule is a comparison of two columns. Take the rows in the order TT, TF, FT, FF.

Rule 1. The statement $P \to Q$ is T, F, T, T. The form $\neg P \vee Q$ is F or T, F or F, T or T, T or F, that is T, F, T, T. The two columns agree.

Rule 2. The pair $(\neg Q, \neg P)$ is (F, F), (T, F), (F, T), (T, T), so $\neg Q \to \neg P$ is T, F, T, T, and again the columns agree.

Rule 3. The statement $\neg(P \to Q)$ is F, T, F, F, and so is $P \wedge \neg Q$.

Rule 4. The form $(P \to Q) \wedge (Q \to P)$ is T, F, F, T, which is the column of $P \leftrightarrow Q$.

Rule 5 needs only one row where the two differ, since a claim that something does not always hold is refuted by a single case: for $P$ = F and $Q$ = T the implication $P \to Q$ is T and the converse $Q \to P$ is F. $\square$

**Example P1.1.11.** Rule 3 says how to deny an implication, and a denial tells what a counterexample must look like: the denial of "if $n$ is prime, then $n$ is odd" is "$n$ is prime and $n$ is even". The number $n = 2$ makes the denial true, so $n = 2$ is a counterexample and the implication is false.

**Example P1.1.12.** Rule 1 turns a hypothesis into a case distinction. "If $x \ne 0$ then $x^2 > 0$" says the same as "$x = 0$ or $x^2 > 0$", and the second form is plainly true for every real $x$: either $x = 0$, or $x \ne 0$ and the square is positive.

A statement form that is true in every row is true whatever its parts say, so it is a law of reasoning and not a fact about any particular statement.

**Definition P1.1.13 (tautology and contradiction).** A statement form is a *tautology* when it is true in every row of its truth table, and a *contradiction* when it is false in every row.

**Example P1.1.14.** $P \vee \neg P$ is a tautology: the row with $P$ = T gives T, and the row with $P$ = F gives T, so the form is true whatever $P$ says. In the same way $P \wedge \neg P$ is a contradiction.

**Example P1.1.15.** The form $(P \to Q) \wedge (Q \to R) \to (P \to R)$ has three variables and so eight rows, but a short argument avoids the table. A row can make the whole form false only if $P \to R$ is false, that is $P$ = T and $R$ = F. Then $Q$ is T or F. If $Q$ = T, then $Q \to R$ is F, and if $Q$ = F, then $P \to Q$ is F. In both cases the hypothesis of the whole form is F, so the whole implication is T and the form is a tautology.

### Proof

Every proof in this section checks all the rows of a table, and the method is complete: since a form with $n$ variables has $2^n$ rows and it is a tautology exactly when no row gives F. But it is slow as $n$ grows, which is why the next section replaces the table by laws that change one form into another step by step.

The rows of the implication that surprise a beginner are the two with a false hypothesis, where it is true. The reason lies in what an implication is for. "If $P$ then $Q$" is a promise about the case where $P$ holds, and when $P$ does not hold the promise cannot be broken. Consider "for all $n$, if $n > 3$ then $n^2 > 9$". It must be true at $n = 1$, where the hypothesis is false, or it would not be a statement about all $n$; the table gives exactly that value.

### Examples

**Example P1.1.16 (a puzzle with a table).** Three people $A$, $B$ and $C$ each say one sentence. $A$ says "$B$ lies", $B$ says "$C$ lies", and $C$ says "$A$ and $B$ both lie". Let $a$, $b$ and $c$ be T when the person tells the truth. The idea is to turn each sentence into an equation between truth values and to solve the equations. The sentences give $a \leftrightarrow \neg b$, $b \leftrightarrow \neg c$ and $c \leftrightarrow (\neg a \wedge \neg b)$. The second equation gives $b = \neg c$ and the first gives $a = \neg b = c$. The third becomes $c \leftrightarrow (\neg c \wedge c)$, and the right side is F, so $c$ = F. Then $b$ = T and $a$ = F, and a check of the three sentences with these values confirms them. $B$ tells the truth, and $A$ and $C$ lie.

**Example P1.1.17 (counting rows).** Two statements $P$ and $Q$ give four rows. The table can also be counted. A *connective* of two variables is a choice of T or F for each row, so there are $2^4 = 16$ of them, and the five of the definition are only five of the sixteen. Among the sixteen, exactly $\binom{4}{3} = 4$ are true in exactly three rows, because the three rows can be chosen in $\binom{4}{3}$ ways: they are $P \to Q$, $Q \to P$, $P \vee Q$ and $\neg(P \wedge Q)$. For $n$ statements there are $2^{2^n}$ connectives, which is $256$ for $n = 3$.

**Example P1.1.18 (a chain of implications).** Let $P$ be "$n > 5$", $Q$ be "$n > 3$" and $R$ be "$n > 0$" for an integer $n$. The statements $P \to Q$ and $Q \to R$ are true for all integers $n$, so Example P1.1.15 gives that $P \to R$ is true, that is "$n > 5$ implies $n > 0$". A proof often passes through a chain with many links in this way.

### Exercises

Exercises 1 to 4 practice the tables and the vocabulary of the implication. Exercises 5 to 7 ask how much the connectives can express: the connectives true in one row, a single connective that generates the others, and the implication with a constant. Exercises 8 and 9 apply the tables to a puzzle and to a statement about proofs of $P$.

1. [10] Write the truth table of $P \wedge \neg Q$ and of $\neg (P \vee Q)$.
2. [10] Decide the truth value of each statement: (a) if $3$ is even then $4$ is odd; (b) if $4$ is even then $3$ is odd; (c) $7 < 5$ or $5 < 7$; (d) $2 + 2 = 5$ if and only if $3 + 3 = 7$.
3. [12] Write the converse, the contrapositive and the denial of "if $n$ is prime and $n > 2$, then $n$ is odd". Say which of the three are true for all integers $n > 1$.
4. [15] Show by a table that $(P \to Q) \wedge (Q \to P)$ has the same truth value as $P \leftrightarrow Q$ and that $\neg(P \leftrightarrow Q)$ has the same truth value as $P \oplus Q$.
5. [M18] Show that every connective of two variables that is true in exactly one row is a conjunction of $P$ or $\neg P$ with $Q$ or $\neg Q$. Say how this gives each of the sixteen connectives from $\neg$, $\wedge$ and $\vee$.
6. [M20] The *Sheffer stroke* $P \mid Q$ is $\neg (P \wedge Q)$. Show that $\neg P$ has the same truth value as $P \mid P$, that $P \wedge Q$ has the same value as $(P \mid Q) \mid (P \mid Q)$, and find a form with $\mid$ alone for $P \vee Q$.
7. [M22] A form with the implication as its only connective and with the constant F is written with $\to$ and $\bot$. Show that $\neg P$, $P \vee Q$ and $P \wedge Q$ can each be written with $\to$ and $\bot$ alone.
8. [M25] Three people each say one sentence: $A$ says "exactly one of $B$ and $C$ lies", $B$ says "$A$ lies", and $C$ says "$B$ lies or $A$ tells the truth". Find who tells the truth.
9. [M25] Show that $(P \to Q) \to P$ is true exactly when $P$ is true. Give a plain-language example, and say what the result tells about a proof of $P$.

### Lean

Lean states a proposition as a term of `Prop`, and for statements about finitely many truth values the tactic `decide` does what this section does by hand: it runs through every row of the table. For example, `example : ∀ P Q : Bool, (P && Q) = (Q && P) := by decide` checks all four rows. For statements of type `Prop` Mathlib proves the rules of Theorem P1.1.10 once and for all, and Chapter 9 shows how to prove them directly with `intro`, `by_cases` and `simp`.

### Notes and history

The truth table in its present form is due to Wittgenstein and to Post, who both published it in 1921, but the idea of connectives with fixed truth values goes back to Frege and to Boole. The Sheffer stroke of Exercise 6 is named for Sheffer, who showed in 1913 that one connective is enough; Peirce had found the same fact earlier in unpublished notes.

TAOCP Section 1.1 uses these connectives in the conditions of its steps, and the "if" of a step is an implication that the algorithm acts on only when the hypothesis is true. Velleman, *How to Prove It*, Chapter 1, and Lehman, Leighton and Meyer, *Mathematics for Computer Science*, Chapter 3, treat the same material with other examples.
