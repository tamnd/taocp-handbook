---
title: Hints, the LRAT format and trusting a checker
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
## Hints, the LRAT format and trusting a checker

### Statement

A DRAT checker repeats the unit propagation of the solver for every line of the proof. The work is linear in the size of the formula for each line when the checker is careful, and the proofs of hard formulas have millions of lines, so that checking can take as long as solving. There is also a matter of trust. A checker that must run watched literals, find units and delete clauses with the speed of a solver is a large program, and a bug in it is as bad as a bug in the solver. The answer of the solver is worth no more than the checker that accepts it.

Both problems have the same remedy. The solver knows which clauses it used for the propagation, and it can write their numbers down after each learned clause. The checker then does not search: it follows the list, one clause after another, and every step of the list is a test that costs the length of one clause. This list is a *hint*, and the format that carries the hints is called LRAT, the L standing for linear-time checking. A program that does so little can be small enough to be proved correct once and for all, and the part of the chain of trust that remains outside it is short.

The clauses are numbered, so that a hint can name them. The numbers $1, \dots, m$ belong to the clauses of the formula, and every later clause receives a larger number.

**Definition P8.10.72 (hint chain).** Let $D$ be a set of numbered clauses, $C$ a clause, and $h_1, \dots, h_k$ with $k \ge 1$ numbers of clauses of $D$. The list is a *hint chain* for $C$ in $D$ if $C$ has no literal together with its complement and the sequence of assignments $A_0 = \bar C = \{\bar l : l \in C\}$, $A_j = A_{j-1} \cup \{l_j\}$ for $1 \le j < k$ is defined, where for each $j < k$ the clause $h_j$ is unit under $A_{j-1}$ with the unassigned literal $l_j$, and the clause $h_k$ is falsified under $A_{k-1}$.

Node: none · Lean: not yet stated

A hint chain is a propagation sequence in which the checker is told which clause to use at each step, and the last clause is the conflict.

**Example P8.10.73 (a chain).** Let $D$ consist of $1 : (1 \vee 2)$, $2 : (\bar 1 \vee 3)$ and $3 : (\bar 2 \vee 3)$, and let $C = (3)$. Then $A_0 = \{\bar 3\}$. The clause 2 is unit and gives $\bar 1$, the clause 3 is unit and gives $\bar 2$, and the clause 1 is falsified. So $2, 3, 1$ is a hint chain for $(3)$ in $D$. The list $3, 2, 1$ is also a chain, and the list $1, 2, 3$ is not, because the clause 1 is not unit under $A_0$.

**Example P8.10.74 (a chain that fails).** In the same $D$ the list $2, 1$ is not a chain for $(3)$: after the first step the clause 1 has the literal $2$ unassigned and $1$ false, so it is unit and not falsified, and the list ends before a conflict. The list $2, 3$ ends with the clause 3 that is unit and not falsified under $\{\bar 3, \bar 1\}$, and so is no chain either.

A proof file is a list of lines that say how the numbered set $D$ changes.

**Definition P8.10.75 (LRAT proof).** An *LRAT proof* of $F$, whose clauses are numbered $1, \dots, m$, is a sequence of lines, each of one of two forms.

- An *addition* line "$i\ C\ 0\ h_1 \dots h_k\ 0$" with a number $i$ larger than every number used so far, a clause $C$ and a list $h_1, \dots, h_k$.
- A *deletion* line "$j\ d\ i_1 \dots i_r\ 0$", in which $j$ is a number that is not used and $i_1, \dots, i_r$ are numbers of clauses of the current set.

Starting with $D_0 = F$, an addition line adds the clause $C$ under the number $i$ and a deletion line removes the clauses with the numbers $i_1, \dots, i_r$. The line is *valid* if the list of an addition is a hint chain for $C$ in the set before the line, and if the numbers of a deletion are present. The proof is a *refutation* if all lines are valid and some line adds the empty clause.

Node: none · Lean: not yet stated

In this definition the numbers are what a hint chain names, so that a hint that refers to a deleted clause or to a number that has not been used is an error.

**Example P8.10.76 (the proof of the running formula).** The formula $F$ of Section 10.1 has the numbers $1, \dots, 10$ for $c_1, \dots, c_{10}$, and the four learned clauses of Section 10.2 are numbered $11, \dots, 14$.

```text
11 -1 -4 -9 0 4 5 6 7 0
12 -1 4 0 3 10 0
13 -6 0 7 9 0
14 0 13 5 8 12 0
```

The first line says that under $\{1, 4, 9\}$ the clause 4 gives $5$, the clause 5 gives $6$, the clause 6 gives $7$ and the clause 7 is falsified. The second line says that under $\{1, \bar 4\}$ the clause 3 gives $\bar 3$ and the clause 10 is falsified. The third says that under $\{6\}$ the clause 7 gives $\bar 7$ and the clause 9 is falsified. The last says that the clause 13 gives $\bar 6$, the clause 5 gives $\bar 4$, the clause 8 gives $1$, and the clause 12 is falsified. The whole proof has 12 hints.

**Example P8.10.77 (a proof with a deletion).** After the third line one may insert the line "15 d 7 9 0". Then the fourth line is still valid, since it uses the numbers 13, 5, 8 and 12. If the deletion came before the third line, the hint list $7, 9$ of that line would name deleted clauses and the line would be invalid.

The next step is the one that makes the format useful, and it is the cost of a line.

**Algorithm P8.10.78 (checking a line).** The input is a numbered set $D$, an addition line with the clause $C$ and the list $h_1, \dots, h_k$, and an array that stores the value of each variable, empty at the start. The output is "valid" or "invalid".

Node: none · Lean: not yet stated

```text
CheckLine(D, C, h):
    if k = 0: return invalid
    for each literal l of C: if the value of l is true, return invalid
                              else set the value of l to false
    for j := 1 to k:
        scan the literals of the clause h_j; count the unassigned ones and
            note whether one is true
        if j < k:
            if one is true or the count is not 1, return invalid
            set the unassigned literal to true
        else:
            if one is true or the count is not 0, return invalid
    clear the values of the variables that were set
    return valid
```

The steps of the algorithm are the steps of the definition. The check "the value of $l$ is true" for a literal of $C$ finds a complementary pair, since an earlier literal of $C$ that made the complement of $l$ false makes $l$ true.

**Example P8.10.79 (the algorithm on line 12).** For the clause $(\bar 1 \vee 4)$ the algorithm sets $1$ true and $4$ false. The clause 3 is $(\bar 3 \vee 4)$: the literal $4$ is false and $\bar 3$ is unassigned, so $\bar 3$ is set true. The clause 10 is $(\bar 1 \vee 3 \vee 4)$: $\bar 1$ is false, $3$ is false, $4$ is false, the count is 0, and the line is valid.

**Example P8.10.80 (the cost of the whole proof).** The checker reads $3 + 10$ literals for line 11, $2 + 5$ for line 12, $1 + 4$ for line 13, and $0 + 7$ for line 14, which is $32$ literals in all, for a proof with four lines.

**Theorem P8.10.81 (a hint chain proves a clause).** If $h_1, \dots, h_k$ is a hint chain for $C$ in $D$, then $C$ is RUP for $D$, and so $D \models C$. The algorithm CheckLine returns "valid" exactly when the list is a hint chain, and it reads each literal of $C$ once and each literal of each hint clause at most once.

Node: none · Lean: not yet stated

The chain checks quickly and is easy to verify. The converse is what lets a solver produce it, or a converter produce it from a DRAT proof: every RUP clause has a chain.

**Theorem P8.10.82 (every RUP clause has a chain).** If $C$ is RUP for $D$ and $C$ is not tautological, then there is a hint chain for $C$ in $D$ whose clauses are distinct, so that its length is at most the number of clauses of $D$.

Node: none · Lean: not yet stated

The soundness of the format is the last statement. A checker that implements the algorithm accepts only refutations of unsatisfiable formulas.

**Theorem P8.10.83 (LRAT is sound).** If an LRAT proof of $F$ is a refutation, then $F$ is unsatisfiable. The check of the whole proof reads the literals of $F$ once and, for each addition line, the literals of the clause and of the clauses of its hints, and for each deletion line the numbers listed, so that its time is linear in the size of the file and of $F$.

Node: none · Lean: not yet stated

An answer "satisfiable" has a certificate of its own, and it is simpler: the assignment.

**Proposition P8.10.84 (a certificate of satisfiability).** Let $\alpha$ be a total assignment. One pass over the literals of $F$ decides whether $\alpha$ satisfies $F$, and when it does, $F$ is satisfiable.

Node: none · Lean: not yet stated

### Proof

*Proof.* (Theorem P8.10.81.) The sequence $A_0 = \bar C, \dots, A_{k-1}$ is a propagation sequence for $D$, since each $A_j$ for $j < k$ arises by a propagation step with the clause $h_j$, and the clause $h_k$ is falsified under $A_{k-1}$. So $D$ refutes $\bar C$ by unit propagation, and $C$ is RUP for $D$. By Theorem P8.10.60, $D \models C$.

For the algorithm, the first loop sets the literals of $C$ false, and it returns "invalid" exactly when $C$ has a pair $l, \bar l$: if the pair occurs, the later one of the two finds its own value true, since the earlier one made its complement false. Otherwise the array holds $\bar C$. Suppose that the array holds $A_{j-1}$ when $h_j$ is scanned. The scan classifies the clause $h_j$ under $A_{j-1}$: it has a true literal, or it has $c$ unassigned literals and all other literals false. For $j < k$ the clause must be unit, which is the case "no true literal and $c = 1$", and then the unassigned literal is set to true, so that the array holds $A_j$. For $j = k$ the clause must be falsified, "no true literal and $c = 0$". So the algorithm returns "valid" exactly when the definition is met. The time is as stated, because each clause $h_j$ is scanned once and each literal of $C$ is visited once, and the clearing at the end visits only variables that were set, at most one for each literal read. $\square$

*Proof.* (Theorem P8.10.82.) Let $A_0 = \bar C$, which is consistent. Since $C$ is RUP, $D$ refutes $A_0$ by unit propagation, and by Corollary P8.10.56 the following greedy sequence ends in a falsified clause: as long as no clause of $D$ is falsified under the current assignment $A$, choose a clause of $D$ that is unit under $A$ and propagate it. The sequence stops, because each step assigns a new variable, and at a stop no clause is unit. If no clause were falsified at the stop, this would contradict the corollary. The clause that is falsified at the end is $h_k$, and the clauses used for the steps are $h_1, \dots, h_{k-1}$. A clause that has been used for a step becomes satisfied, with its literal $l_j$ true, and stays satisfied under all later assignments of the sequence, so it is not unit nor falsified later, and no clause occurs twice. So the length is at most the number of clauses of $D$. $\square$

*Proof.* (Theorem P8.10.83.) Let $D_0 = F, D_1, \dots, D_N$ be the numbered sets after each line. An addition line is valid, so the list is a hint chain for $C$ in $D_{i-1}$, and $C$ is RUP for $D_{i-1}$ by Theorem P8.10.81. A deletion line removes clauses, as in DRAT. So the sequence of the sets, read as formulas, is a DRAT proof of $F$ in which every addition is legal, and it adds the empty clause. By Theorem P8.10.68, $F$ is unsatisfiable. The cost follows from the cost of one line. $\square$

*Proof.* (Proposition P8.10.84.) Visit the literals of each clause in turn, and compare the sign of each literal with the value of its variable in $\alpha$. A clause that has no literal that agrees with $\alpha$ is falsified, and then $\alpha$ does not satisfy $F$; otherwise each clause has a true literal and $\alpha$ satisfies $F$, so $F$ is satisfiable. $\square$

The checking time of the proposition and of the theorem on LRAT is linear in sizes that the checker reads, and that is the whole point. The checker needs no data structure beyond an array of values and a table from numbers to clauses. A checker of this size has been written and proved correct in proof assistants, and the proof of correctness is, in outline, the proof of the theorems above.

### Examples

**Example P8.10.85 (what a certificate buys).** Suppose that a solver has answered "unsatisfiable" for the running formula $F$ and a bug in the solver has changed the learned clause 11 to $(\bar 1 \vee \bar 4)$. The checker reads the line "11 -1 -4 0 4 5 6 7 0": under $\{1, 4\}$ the clause 4 gives $5$, the clause 5 gives $6$, and now the clause 6, $(\bar 5 \vee \bar 9 \vee 7)$, has the literal $9$ unassigned, so it is not unit, and the line is invalid. The error is found at the line where it occurred, and the checker rejects the proof. The clause $(\bar 1 \vee \bar 4)$ is itself RUP for $F$, with the chain $5, 7, 9$, so that the solver's clause was right and only its hints were wrong. A checker that follows hints still rejects the line, and the proof must be repaired before it is accepted. The checker examines the argument that the solver gives, and not only the clause.

**Example P8.10.86 (what is not certified).** The checker certifies that the formula in the file that it read is unsatisfiable. It does not certify that this file is the problem that the user meant. The translation of the problem to clauses is outside the proof, and the correctness of the checker is inside the trust. The trust is reduced to the translation and to a short program.

**Example P8.10.87 (a proof of the pigeon formula).** Let $P$ be the formula of Exercise 1 of Section 10.2, with the clauses numbered $1, \dots, 9$. The run there learns $(\bar 1)$ and then reaches a conflict at level 0, which gives the proof

```text
10 -1 0 4 5 2 3 9 0
11 0 10 1 7 8 2 3 6 0
```

In the first line, under $\{1\}$ the clauses 4 and 5 give $\bar 3$ and $\bar 5$, the clauses 2 and 3 give $4$ and $6$, and the clause 9 is falsified. In the second line, the clause 10 gives $\bar 1$, the clause 1 gives $2$, the clauses 7 and 8 give $\bar 4$ and $\bar 6$, the clauses 2 and 3 give $3$ and $5$, and the clause 6 is falsified.

### Exercises

Exercise 1 is a hand check of a chain, Exercise 2 asks for the shortest chains of the running proof, and Exercise 3 asks about deletions. Exercise 4 is the pruning of a chain, Exercise 5 compares the cost with that of a checker without hints, Exercise 6 turns resolution proofs into LRAT, and Exercise 7 is the case of a satisfiable formula.

1. [10] For $D = \{1: (1 \vee 2), 2: (\bar 1 \vee 3), 3: (\bar 2 \vee 3)\}$ decide which of the lists $3, 2, 1$ and $1, 2, 3$ and $2, 3, 1$ and $2, 3$ are hint chains for $(3)$, and for $(1 \vee 3)$ and $(\bar 3)$.
2. [M15] For line 12 of the running proof, the propagation that scans the clauses of $D$ in the order of their numbers and uses every clause that becomes unit gives a longer list than the one in the text. Find it, and say which of its clauses are not needed.
3. [10] In the running proof, delete the clauses 7 and 9 before the third line. Show that the third line has no chain at all, using the statement of Exercise 6 of Section 10.3.
4. [M22] Let $h_1, \dots, h_k$ be a hint chain for $C$ in $D$. Show that the sublist of the clauses that are needed, that is, the clause $h_k$ and, recursively, the clauses that gave a literal that occurs false in a needed clause, in the original order, is a hint chain.
5. [M20] The running proof has 12 hints and 32 literal visits. A naive checker finds each propagation step by scanning every clause of the current set once and reading its literals, and it makes one scan for each hint of the line. Count the literals that it reads for the four lines, and compare with 32.
6. [M20] Let $R$ be the resolvent of $A$ and $B$ on $l$ where $R$ is not tautological and $A, B \in D$. Show that $A, B$ is a hint chain for $R$ in $D$, and conclude that a refutation by resolution with $s$ resolution steps gives an LRAT refutation with at most $s$ lines of two hints each.
7. [M25] Let $F$ be satisfiable. Show that no LRAT proof of $F$ has all lines valid and adds the empty clause. For $F = \{(1 \vee 2)\}$ show that the line that adds $(\bar 1)$ has no valid list of hints at all.

### Lean

Mathlib has the command `lrat_proof` in `Mathlib/Tactic/Sat/FromLRAT.lean`. It takes a formula in the DIMACS format and a proof in the LRAT format and makes the Lean kernel check the proof, which gives a theorem about propositional formulas. The types `Sat.Literal`, `Sat.Clause` and `Sat.Fmla`, the relation `Sat.Valuation.satisfies_fmla` and the definition `Sat.Fmla.proof` are in the same file. The theorems of this section, as statements about hint chains and about the soundness of the format, are not yet stated in Lean in this form.

### Notes and history

The LRAT format was proposed by Cruz-Filipe, Heule, Hunt, Kaufmann and Schneider-Kamp in 2017, as an extension of the DRAT format with the hints of the propagation, and verified checkers for it were written in the proof assistants ACL2, Coq and Isabelle. The proof that a certain formula has no solution of a given kind, produced by a solver and checked by such a program, has become an accepted form of an argument in mathematics, and the checking time of the format is why it is practical. The handbook `BHvMW21` has a chapter on the formats of proofs and the checkers, and a chapter on the certification of the answers of solvers.
