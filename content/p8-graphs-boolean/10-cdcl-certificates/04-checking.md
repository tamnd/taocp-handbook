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

**Definition P8.10.72 (hint chain).** Let $D$ be a set of numbered clauses, $A$ a consistent partial assignment, and $h_1, \dots, h_k$ with $k \ge 1$ numbers of clauses of $D$. The list is a *hint chain from* $A$ in $D$ if the sequence of assignments $A_0 = A$, $A_j = A_{j-1} \cup \{l_j\}$ for $1 \le j < k$ is defined, where for each $j < k$ the clause $h_j$ is unit under $A_{j-1}$ with the unassigned literal $l_j$, and the clause $h_k$ is falsified under $A_{k-1}$. The list is a *hint chain for* a clause $C$ in $D$ if $C$ has no literal together with its complement and the list is a hint chain from $\bar C = \{\bar l : l \in C\}$.

Node: none · Lean: not yet stated

A hint chain is a propagation sequence in which the checker is told which clause to use at each step, and the last clause is the conflict.

**Example P8.10.73 (a chain).** Let $D$ consist of $1 : (1 \vee 2)$, $2 : (\bar 1 \vee 3)$ and $3 : (\bar 2 \vee 3)$, and let $C = (3)$. Then $A_0 = \{\bar 3\}$. The clause 2 is unit and gives $\bar 1$, the clause 3 is unit and gives $\bar 2$, and the clause 1 is falsified. So $2, 3, 1$ is a hint chain for $(3)$ in $D$. The list $3, 2, 1$ is also a chain, and the list $1, 2, 3$ is not, because the clause 1 is not unit under $A_0$.

**Example P8.10.74 (a chain that fails).** In the same $D$ the list $2, 1$ is not a chain for $(3)$: after the first step the clause 1 has the literal $2$ unassigned and $1$ false, so it is unit and not falsified, and the list ends before a conflict. The list $2, 3$ ends with the clause 3 that is unit and not falsified under $\{\bar 3, \bar 1\}$, and so is no chain either.

A proof file is a list of lines that say how the numbered set $D$ changes.

**Definition P8.10.75 (LRAT proof).** An *LRAT proof* of $F$, whose clauses are numbered $1, \dots, m$, is a sequence of lines, each of one of two forms.

- An *addition* line "$i\ C\ 0\ h_1 \dots h_k\ 0$" with a number $i$ larger than every number used so far, a clause $C$ and a list $h_1, \dots, h_k$.
- A *deletion* line "$j\ d\ i_1 \dots i_r\ 0$", in which $i_1, \dots, i_r$ are numbers of clauses of the current set. The checker ignores $j$, and by custom it is the number of the last clause added.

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

**Example P8.10.77 (a proof with a deletion).** After the third line one may insert the line "13 d 7 9 0", whose first number is that of the last clause added. Then the fourth line is still valid, since it uses the numbers 13, 5, 8 and 12. If the deletion came before the third line, the hint list $7, 9$ of that line would name deleted clauses and the line would be invalid.

The next step is the one that makes the format useful, and it is the cost of a line.

**Algorithm P8.10.78 (checking a line).** The input is a numbered set $D$, an addition line with the clause $C$ and the list $h_1, \dots, h_k$, and an array that stores the value of each variable, empty at the start. The output is "valid" or "invalid".

Node: none · Lean: not yet stated

```text
CheckLine(D, C, h):
    answer := valid
    if k = 0: answer := invalid
    for each literal l of C, as long as answer = valid:
        if the value of l is true: answer := invalid
        else: set the value of l to false
    for j := 1 to k, as long as answer = valid:
        scan the literals of the clause h_j; count the unassigned ones and
            note whether one is true
        if j < k:
            if one is true or the count is not 1: answer := invalid
            else: set the unassigned literal to true
        else:
            if one is true or the count is not 0: answer := invalid
    clear the values of the variables that were set
    return answer
```

The steps of the algorithm are the steps of the definition. The values are cleared on both answers, so that the array is empty again for the next line. The check "the value of $l$ is true" for a literal of $C$ finds a complementary pair, since an earlier literal of $C$ that made the complement of $l$ false makes $l$ true.

**Example P8.10.79 (the algorithm on line 12).** For the clause $(\bar 1 \vee 4)$ the algorithm sets $1$ true and $4$ false. The clause 3 is $(\bar 3 \vee 4)$: the literal $4$ is false and $\bar 3$ is unassigned, so $\bar 3$ is set true. The clause 10 is $(\bar 1 \vee 3 \vee 4)$: $\bar 1$ is false, $3$ is false, $4$ is false, the count is 0, and the line is valid.

**Example P8.10.80 (the cost of the whole proof).** The checker reads $3 + 10$ literals for line 11, $2 + 5$ for line 12, $1 + 4$ for line 13, and $0 + 7$ for line 14, which is $32$ literals in all, for a proof with four lines.

**Theorem P8.10.81 (a hint chain proves a clause).** If $h_1, \dots, h_k$ is a hint chain for $C$ in $D$, then $C$ is RUP for $D$, and so $D \models C$. More generally, if there is a hint chain from a consistent assignment $A$ in $D$, then no total assignment that satisfies $D$ contains $A$. The algorithm CheckLine returns "valid" exactly when the list is a hint chain, and it reads each literal of $C$ once and each literal of each hint clause at most once.

Node: none · Lean: not yet stated

The chain checks quickly and is easy to verify. The converse is what lets a solver produce it, or a converter produce it from a DRAT proof: every RUP clause has a chain.

**Theorem P8.10.82 (every RUP clause has a chain).** If $D$ refutes a consistent assignment $A$ by unit propagation, then there is a hint chain from $A$ in $D$ whose clauses are distinct, so that its length is at most the number of clauses of $D$. In particular, if $C$ is RUP for $D$ and $C$ is not tautological, then $C$ has such a hint chain in $D$.

Node: none · Lean: not yet stated

A DRAT proof may also add RAT clauses, and the LRAT format carries them as well. The test of a RAT clause on the pivot $l$ looks at every clause that contains $\bar l$, so a RAT line gives a hint chain for each such clause, and a negative number in the list names the clause that the next chain is for.

**Definition P8.10.83 (RAT line).** Let $D$ be a set of numbered clauses and $C$ a nonempty clause with no literal together with its complement, whose first literal $l$ is called the pivot. A *RAT line* for $C$ is an addition line "$i\ C\ 0\ h_1 \dots h_k\ {-j_1}\ G_1 \dots {-j_r}\ G_r\ 0$" with $k \ge 0$ and $r \ge 0$, in which $h_1, \dots, h_k$ are positive numbers and each $G_s$ is a list of positive numbers. It is *valid* for $D$ if three conditions hold.

1. The clauses $h_1, \dots, h_k$ give assignments $A_0 = \bar C$ and $A_t = A_{t-1} \cup \{l_t\}$, where $h_t$ is unit under $A_{t-1}$ with the unassigned literal $l_t$.
2. The numbers $j_1, \dots, j_r$ are distinct, and they are the numbers of exactly those clauses $E$ of $D$ that contain $\bar l$ and have no literal of $E \setminus \{\bar l\}$ true under $A_k$.
3. For each $s$, with $E_s$ the clause numbered $j_s$, the assignment $A_k \cup \overline{E_s \setminus \{\bar l\}}$ is consistent and $G_s$ is a hint chain from it in $D$.

From now on an addition line of an LRAT proof is valid if its list is a hint chain for its clause or if the line is a valid RAT line.

Node: none · Lean: not yet stated

The units $h_1, \dots, h_k$ are shared by all the chains, and a clause that the units already satisfy needs no chain at all.

**Example P8.10.84 (two RAT lines for one clause).** Let $D$ consist of $1 : (1 \vee 2)$, $2 : (1 \vee \bar 2)$, $3 : (\bar 1 \vee 3)$ and $4 : (\bar 2 \vee 3)$, and let $C = (2 \vee 4)$ with the pivot $2$. The clause is not RUP: from $\{\bar 2, \bar 4\}$ the clause 1 gives $1$, the clause 3 gives $3$, and no clause is falsified. It is not entailed either, since the assignment $1, \bar 2, 3, \bar 4$ satisfies $D$ and falsifies $C$. The clauses that contain $\bar 2$ are 2 and 4, and the line

```text
5 2 4 0 -2 1 -4 3 1 0
```

is a valid RAT line with $k = 0$. Under $\{\bar 2, \bar 4, \bar 1\}$ the clause 1 is falsified, which is the chain for the clause 2. Under $\{\bar 2, \bar 4, \bar 3\}$ the clause 3 gives $\bar 1$ and the clause 1 is falsified, which is the chain for the clause 4. The shorter line

```text
5 2 4 0 1 -4 3 0
```

is valid too. Its unit hint 1 gives $1$, which makes the literal $1$ of the clause 2 true, so the clause 2 needs no chain. Under $\{\bar 2, \bar 4, 1, \bar 3\}$ the clause 3 is falsified, and that is the chain for the clause 4.

**Example P8.10.85 (RAT lines with empty lists).** For $F = \{1 : (1 \vee 2)\}$ the three clauses of Example P8.10.63 are added by the lines

```text
2 -3 1 0 0
3 -3 2 0 0
4 3 -1 -2 0 0
```

with the pivot written first. In the first two lines no clause of the set contains $3$, so condition 2 asks for no chain. In the third line the pivot is $3$, the clauses that contain $\bar 3$ are 2 and 3, and under $\bar C = \{\bar 3, 1, 2\}$ the literal $1$ of the clause 2 and the literal $2$ of the clause 3 are true. So no chain is needed, and the list is empty again, although the clause $(3 \vee \bar 1 \vee \bar 2)$ is not RUP for the set: under $\{\bar 3, 1, 2\}$ every clause of the set has a true literal.

**Theorem P8.10.86 (a valid RAT line keeps satisfiability).** If a RAT line for $C$ is valid for $D$ and $D$ is satisfiable, then $D \cup \{C\}$ is satisfiable. If neither $C$ nor any clause of $D$ is tautological and $C$ is RAT for $D$ on its first literal in the sense of Definition P8.10.61, then $C$ has a valid RAT line with $k = 0$.

Node: none · Lean: not yet stated

The second sentence is how a converter turns the RAT steps of a DRAT proof into LRAT lines. When $k = 0$, a chain for $E_s$ is a hint chain for the clause $C \cup (E_s \setminus \{\bar l\})$, which contains the resolvent of Definition P8.10.61, and by Exercise 3 of Section 10.3 a clause that contains a RUP clause is RUP. So a RAT line asks less than a RAT clause does, and it still asks enough for the first sentence.

The soundness of the format is the last statement. A checker that implements the algorithm accepts only refutations of unsatisfiable formulas.

**Theorem P8.10.87 (LRAT is sound).** If an LRAT proof of $F$ is a refutation, then $F$ is unsatisfiable. The check of a proof without RAT lines reads the literals of $F$ once and, for each addition line, the literals of the clause and of the clauses of its hints, and for each deletion line the numbers listed, so that its time is linear in the size of the file and of $F$. A RAT line costs in addition the search for the clauses that contain the complement of the pivot.

Node: none · Lean: not yet stated

An answer "satisfiable" has a certificate of its own, and it is simpler: the assignment.

**Proposition P8.10.88 (a certificate of satisfiability).** Let $\alpha$ be a total assignment. One pass over the literals of $F$ decides whether $\alpha$ satisfies $F$, and when it does, $F$ is satisfiable.

Node: none · Lean: not yet stated

### Proof

*Proof.* (Theorem P8.10.81.) The sequence $A_0 = \bar C, \dots, A_{k-1}$ is a propagation sequence for $D$, since each $A_j$ for $j < k$ arises by a propagation step with the clause $h_j$, and the clause $h_k$ is falsified under $A_{k-1}$. So $D$ refutes $\bar C$ by unit propagation, and $C$ is RUP for $D$. By Theorem P8.10.60, $D \models C$.

For the general sentence, let $A_0 = A, \dots, A_{k-1}$ be the assignments of the chain, and let $\alpha$ be a total assignment that satisfies $D$ and contains $A_0$. If $\alpha$ contains $A_{j-1}$ for some $j < k$, then the clause $h_j$ has a true literal under $\alpha$, and all its literals other than $l_j$ are false under $A_{j-1}$, hence under $\alpha$. So $l_j$ is true under $\alpha$, and $\alpha$ contains $A_j$. By induction $\alpha$ contains $A_{k-1}$, under which $h_k$ is falsified, so $\alpha$ falsifies $h_k$, which contradicts the choice of $\alpha$.

For the algorithm, the first loop sets the literals of $C$ false, and it returns "invalid" exactly when $C$ has a pair $l, \bar l$: if the pair occurs, the later one of the two finds its own value true, since the earlier one made its complement false. Otherwise the array holds $\bar C$. Suppose that the array holds $A_{j-1}$ when $h_j$ is scanned. The scan classifies the clause $h_j$ under $A_{j-1}$: it has a true literal, or it has $c$ unassigned literals and all other literals false. For $j < k$ the clause must be unit, which is the case "no true literal and $c = 1$", and then the unassigned literal is set to true, so that the array holds $A_j$. For $j = k$ the clause must be falsified, "no true literal and $c = 0$". So the algorithm returns "valid" exactly when the definition is met. The time is as stated, because each clause $h_j$ is scanned once and each literal of $C$ is visited once, and the clearing at the end visits only variables that were set, at most one for each literal read. $\square$

*Proof.* (Theorem P8.10.82.) Let $A_0 = A$. Since $D$ refutes $A_0$ by unit propagation, Corollary P8.10.56 shows that the following greedy sequence ends in a falsified clause: as long as no clause of $D$ is falsified under the current assignment $A$, choose a clause of $D$ that is unit under $A$ and propagate it. The sequence stops, because each step assigns a new variable, and at a stop no clause is unit. If no clause were falsified at the stop, this would contradict the corollary. The clause that is falsified at the end is $h_k$, and the clauses used for the steps are $h_1, \dots, h_{k-1}$. A clause that has been used for a step becomes satisfied, with its literal $l_j$ true, and stays satisfied under all later assignments of the sequence, so it is not unit nor falsified later, and no clause occurs twice. So the length is at most the number of clauses of $D$. For a RUP clause $C$ that is not tautological, $A = \bar C$ is consistent and $D$ refutes it, which gives the last sentence. $\square$

*Proof.* (Theorem P8.10.86.) Let $\alpha$ be a total assignment that satisfies $D$. If $\alpha$ satisfies $C$, there is nothing to prove, so let $\alpha$ falsify $C$. Then $\alpha$ contains $A_0 = \bar C$, and as in the proof of Theorem P8.10.81 it contains $A_k$, since each $h_t$ has a true literal under $\alpha$ and all its literals other than $l_t$ are false. Let $\alpha'$ agree with $\alpha$ except that the pivot $l$ is true. Then $\alpha'$ satisfies $C$. The only literal that is true under $\alpha$ and false under $\alpha'$ is $\bar l$, so every clause of $D$ that has a true literal other than $\bar l$ under $\alpha$ is satisfied by $\alpha'$. This covers the clauses that do not contain $\bar l$. Let $E$ contain $\bar l$, and let $E' = E \setminus \{\bar l\}$. If some literal of $E'$ is true under $A_k$, it is true under $\alpha$. Otherwise $E$ is one of the clauses $E_s$, and if no literal of $E'$ were true under $\alpha$, then $\alpha$ would contain the assignment $A_k \cup \overline{E'}$, from which $G_s$ is a hint chain, against the general sentence of Theorem P8.10.81. So in both cases $E'$ has a literal that is true under $\alpha$, and it is not $\bar l$, which is not in $E'$, so $\alpha'$ satisfies $E$. Hence $\alpha'$ satisfies $D \cup \{C\}$.

For the second sentence take $k = 0$, so that $A_0 = \bar C$, and let $E \in D$ contain $\bar l$ with no literal of $E' = E \setminus \{\bar l\}$ true under $\bar C$. The assignment $B = \bar C \cup \overline{E'}$ is consistent: $\bar C$ and $\overline{E'}$ are consistent because $C$ and $E$ are not tautological, and a literal of $\bar C$ whose complement lies in $\overline{E'}$ would be a literal of $E'$ that is true under $\bar C$. For the same reason the resolvent $R = (C \setminus \{l\}) \cup E'$ is not tautological, so $D$ refutes $\bar R$ by unit propagation. Since $\bar R \subseteq B$, Lemma P8.10.55 shows that $D$ refutes $B$, and Theorem P8.10.82 gives a hint chain from $B$ in $D$. These chains, one for each such $E$, make a valid RAT line. $\square$

*Proof.* (Theorem P8.10.87.) Let $D_0 = F, D_1, \dots, D_N$ be the numbered sets after each line, and suppose that $F$ is satisfiable. Then every $D_i$ is satisfiable, by induction on $i$. A line whose list is a hint chain adds a clause $C$ that is RUP for $D_{i-1}$ by Theorem P8.10.81, so that $D_{i-1} \models C$ and every model of $D_{i-1}$ is a model of $D_i$. A valid RAT line keeps a model by Theorem P8.10.86. A deletion line removes clauses, and a model of the larger set is a model of the smaller one. But the refutation adds the empty clause, and a set that contains it is not satisfiable, a contradiction. The cost follows from the cost of one line, Theorem P8.10.81. $\square$

*Proof.* (Proposition P8.10.88.) Visit the literals of each clause in turn, and compare the sign of each literal with the value of its variable in $\alpha$. A clause that has no literal that agrees with $\alpha$ is falsified, and then $\alpha$ does not satisfy $F$; otherwise each clause has a true literal and $\alpha$ satisfies $F$, so $F$ is satisfiable. $\square$

The checking time of the proposition and of the theorem on LRAT is linear in sizes that the checker reads, and that is the whole point. For a proof without RAT lines the checker needs no data structure beyond an array of values and a table from numbers to clauses, and a RAT line needs in addition a list, for each literal, of the clauses that contain it. A checker of this size has been written and proved correct in proof assistants, and the proof of correctness is, in outline, the proof of the theorems above.

### Examples

**Example P8.10.89 (what a certificate buys).** Suppose that a bug in the solver has changed the learned clause 11 of the running proof to $(\bar 1 \vee \bar 4)$ and kept its hints. The checker reads the line "11 -1 -4 0 4 5 6 7 0": under $\{1, 4\}$ the clause 4 gives $5$, the clause 5 gives $6$, and now the clause 6, $(\bar 5 \vee \bar 9 \vee 7)$, has two unassigned literals, $\bar 9$ and $7$, so it is not unit, and the line is invalid. The checker rejects the proof at the line where the error occurred. The clause $(\bar 1 \vee \bar 4)$ is in fact RUP for $F$, with the chain $5, 7, 9$, and since $F$ is unsatisfiable it entails every clause, so the clause itself is true of $F$. What is wrong is the argument written for it. The checker tests the argument that the solver gives, not the truth of the clause, and a proof is accepted only when every line carries a correct argument.

**Example P8.10.90 (what is not certified).** The checker certifies that the formula in the file that it read is unsatisfiable. It does not certify that this file is the problem that the user meant. The translation of the problem to clauses is outside the proof, and the correctness of the checker is inside the trust. The trust is reduced to the translation and to a short program.

**Example P8.10.91 (a proof of the pigeon formula).** Let $P$ be the formula of Exercise 1 of Section 10.2, with the clauses numbered $1, \dots, 9$. The run there learns $(\bar 1)$ and then reaches a conflict at level 0, which gives the proof

```text
10 -1 0 4 5 2 3 9 0
11 0 10 1 7 8 2 3 6 0
```

In the first line, under $\{1\}$ the clauses 4 and 5 give $\bar 3$ and $\bar 5$, the clauses 2 and 3 give $4$ and $6$, and the clause 9 is falsified. In the second line, the clause 10 gives $\bar 1$, the clause 1 gives $2$, the clauses 7 and 8 give $\bar 4$ and $\bar 6$, the clauses 2 and 3 give $3$ and $5$, and the clause 6 is falsified.

### Exercises

Exercise 1 is a hand check of a chain, Exercise 2 asks for the shortest chains of the running proof, and Exercise 3 asks about deletions. Exercise 4 is the pruning of a chain, Exercise 5 compares the cost with that of a checker without hints, Exercise 6 turns resolution proofs into LRAT, Exercise 7 is the case of a satisfiable formula, and Exercise 8 shows why a RAT line must give a chain for every clause that contains the complement of the pivot.

1. [10] For $D = \{1: (1 \vee 2), 2: (\bar 1 \vee 3), 3: (\bar 2 \vee 3)\}$ decide which of the lists $3, 2, 1$ and $1, 2, 3$ and $2, 3, 1$ and $2, 3$ are hint chains for $(3)$, and for $(1 \vee 3)$ and $(\bar 3)$.
2. [M15] For line 12 of the running proof, the propagation that scans the clauses of $D$ in the order of their numbers and uses every clause that becomes unit gives a longer list than the one in the text. Find it, and say which of its clauses are not needed.
3. [10] In the running proof, delete the clauses 7 and 9 before the third line. Show that the third line has no chain at all, using the statement of Exercise 6 of Section 10.3.
4. [M22] Let $h_1, \dots, h_k$ be a hint chain for $C$ in $D$. Show that the sublist of the clauses that are needed, that is, the clause $h_k$ and, recursively, the clauses that gave a literal that occurs false in a needed clause, in the original order, is a hint chain.
5. [M20] The running proof has 12 hints and 32 literal visits. A checker without hints reads the literals of $C$ and then passes over the clauses of the current set in the order of their numbers, again and again. It reads every literal of each clause it meets, propagates a clause that is unit when it is read, and stops at the first falsified clause. Count the literals that it reads for each of the four lines, and compare the total with 32.
6. [M20] Let $A, B \in D$ be clauses that are not tautological, and let $R$ be their resolvent on $l$, also not tautological. Show that $A, B$ is a hint chain for $R$ in $D$, and conclude that a refutation by resolution with $s$ resolution steps, in which no clause is tautological, gives an LRAT refutation with $s$ lines of two hints each.
7. [M25] Let $F$ be satisfiable. Show that no LRAT proof of $F$ has all lines valid and adds the empty clause. For $F = \{(1 \vee 2)\}$ show that the line that adds $(\bar 1)$ is valid for no list of hints, neither with a hint chain nor as a RAT line.
8. [M15] Let $D = \{1 : (1 \vee 2), 2 : (\bar 1 \vee 2)\}$. Show that the clause $(\bar 2)$ has no valid RAT line and that $D \cup \{(\bar 2)\}$ is unsatisfiable. If a checker accepted the line "3 -2 0 0", which step of the proof of the theorem on RAT lines would break down?

### Lean

Mathlib has the command `lrat_proof`, with the term form `from_lrat`, in `Mathlib/Tactic/Sat/FromLRAT.lean`. It is a checker and not a theorem. Given a formula in the DIMACS format and a proof in the LRAT format, it has the Lean kernel check the proof line by line and then states, as a theorem about propositions, that the formula cannot be satisfied. It accepts lines with hint chains only: a line with a negative hint, that is a RAT line, is refused as not implemented. The types `Sat.Literal`, `Sat.Clause` and `Sat.Fmla`, the relation `Sat.Valuation.satisfies_fmla` and the definition `Sat.Fmla.proof` are in the same file. The theorems of this section, on hint chains, on RAT lines and on the soundness of the format, are stated neither in Mathlib nor in the Lean library of the project. The project plans to prove that certain objects do not exist by this route: the question becomes a formula, with a proved theorem that the formula is satisfiable exactly when such an object exists, and the LRAT proof that the formula is unsatisfiable is checked in Lean (spec 13.5).

### Notes and history

The LRAT format was proposed by Cruz-Filipe, Heule, Hunt, Kaufmann and Schneider-Kamp in 2017, as an extension of the DRAT format with the hints of the propagation, and verified checkers for it were written in the proof assistants ACL2 and Coq. The proof that a certain formula has no solution of a given kind, produced by a solver and checked by such a program, has become an accepted form of an argument in mathematics, and the checking time of the format is why it is practical. The handbook `BHvMW21` has a chapter on the formats of proofs and the checkers, and a chapter on the certification of the answers of solvers.
