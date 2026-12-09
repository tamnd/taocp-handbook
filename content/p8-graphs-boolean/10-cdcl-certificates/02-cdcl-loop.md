---
title: The CDCL loop, watched literals and restarts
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
## The CDCL loop, watched literals and restarts

### Statement

Conflict analysis turns one conflict into one clause and one level. A solver is the loop that repeats this, and the loop must satisfy two demands that conflict analysis alone does not meet. It must answer correctly, and it must stop. The first is easy once every clause is known to be entailed. The second is the point of the section, because a solver that learns clauses and jumps back could in principle cycle, and the proof that it cannot rests on a single fact: the clause learned at a conflict is never one that the solver already has.

The loop works on a formula $F$ that grows. Its clauses are the original clauses and the learned ones, and the proofs below do not need to tell them apart, so $F$ denotes the current set of all of them. The state of the search is a trail $\tau$ for $F$ in the sense of Section 10.1, and the loop keeps it closed up to the levels that it has finished.

**Algorithm P8.10.32 (conflict-driven clause learning).** The input is a formula $F$ on the variables $x_1, \dots, x_n$. The output is either a total assignment that satisfies $F$ or the answer "unsatisfiable".

Node: none · Lean: not yet stated

```text
CDCL(F):
    tau := empty trail, d := 0
    loop:
        propagate: while some clause of F is unit under A_tau:
            add its unassigned literal to tau at level d, with that clause as reason
        if some clause C0 of F is falsified under A_tau:
            if d = 0: return "unsatisfiable"
            (C, b) := Analyze(tau, C0)
            add C to F
            delete from tau every literal of level greater than b; d := b
            add the unassigned literal of C to tau at level b, with reason C
        else if every variable is assigned:
            return A_tau
        else:
            choose an unassigned variable and a sign, add the literal to tau
            as a decision at level d + 1; d := d + 1
```

The choice of the variable and of the sign is not specified, because the proofs below hold for every choice. A real solver chooses by a score that rises for variables seen in recent conflicts, and the choice affects the speed enormously and the correctness not at all. The same holds for the order in which unit clauses are found.

**Example P8.10.33 (the loop on the formula $F$ of Section 10.1).** Let the choice be the lowest unassigned variable, positive first, and let the unit clauses be found in the order of the trail and then of the clause numbers. The run has four conflicts: three at positive levels, each of which teaches a clause, and a last one at level 0, which ends the run.

| step | event | learned clause | jump to |
|---|---|---|---|
| 1 | decide $1$; $8$ by $c_1$ | | |
| 2 | decide $2$; $9$ by $c_2$ | | |
| 3 | decide $3$; $4, 5, 6, 7$ by $c_3, c_4, c_5, c_6$; $c_7$ is falsified | $c_{11} = (\bar 1 \vee \bar 4 \vee \bar 9)$ | level 2 |
| 4 | $\bar 4$ by $c_{11}$; $\bar 3$ by $c_3$; $c_{10}$ is falsified | $c_{12} = (\bar 1 \vee 4)$ | level 1 |
| 5 | $4, 5, 6$ by $c_{12}, c_4, c_5$; $\bar 9$ by $c_{11}$; $\bar 7$ by $c_7$; $c_9$ is falsified | $c_{13} = (\bar 6)$ | level 0 |
| 6 | $\bar 6$ by $c_{13}$; $\bar 4$ by $c_5$; $1$ by $c_8$; $\bar 3$ by $c_3$; $c_{10}$ is falsified at level 0 | | answer "unsatisfiable" |

The second learned clause is a resolution of $c_{10}$ and $c_3$ on $3$, as the loop of Analyze goes: $C_0 = c_{10} = (\bar 1 \vee 3 \vee 4)$ has two literals of level 2, namely $3$ and $4$, whose complements $\bar 3$ and $\bar 4$ are on the trail at level 2, and the later one, $\bar 3$, has the reason $c_3 = (\bar 3 \vee 4)$. The resolvent is $(\bar 1 \vee 4)$. The third is a resolvent of $c_9 = (\bar 6 \vee 7)$ and $c_7 = (\bar 6 \vee \bar 7)$ on $7$. The unit clause $(\bar 6)$ is the first clause of the run that does not depend on any decision, and level 0 then closes the proof.

**Example P8.10.34 (a satisfiable formula).** Let $F' = \{(\bar 1 \vee 2), (\bar 2 \vee 3)\}$. The loop decides $1$, and $2$ and $3$ follow by propagation. No clause is falsified and every variable is assigned, so the loop returns $\{1, 2, 3\}$ without a conflict.

The first claim says that the answers are right. A learned clause is a consequence of the formula, so adding it changes no satisfying assignment.

**Lemma P8.10.35 (learned clauses are harmless).** Let $F_0$ be the input formula, and let $F$ be the formula of the loop at any moment. Then $F_0$ and $F$ have the same satisfying total assignments, and $F_0 \models C$ for every clause $C$ of $F$.

Node: none · Lean: not yet stated

The next claim is the one on which termination rests. At a conflict the trail is closed up to the levels below the current one, so the jump goes to a level where the formula has no unit clause. The learned clause is unit at that level, so the formula cannot contain it.

**Lemma P8.10.36 (the learned clause is new).** Let $(\tau, C_0)$ be the conflict state at which the loop calls Analyze, and let $(C, b)$ be the result. Then $C$ is not a clause of $F$, $C$ is not empty, and $C$ contains no literal together with its complement.

Node: none · Lean: not yet stated

**Theorem P8.10.37 (correctness and termination of the loop).** The loop stops after at most $3^n$ conflicts, and it adds at most $n$ literals to the trail before the first conflict, between two consecutive conflicts and after the last. If it returns an assignment, the assignment satisfies $F_0$. If it returns "unsatisfiable", then $F_0$ has no satisfying assignment.

Node: none · Lean: not yet stated

Watched literals come next. The test "is some clause unit?" in the loop cannot afford to look at every clause, and a clause with many literals can change its state only when one of its literals becomes false. The idea is to watch two literals of each clause and to look at the clause only when one of the two becomes false.

**Definition P8.10.38 (watches).** A *watch assignment* for a formula $F$ chooses for each clause of $F$ with at least two literals two distinct literals of the clause, its *watches*. The assignment is *sound* for a trail $\tau$ if for each clause with watches $w_1, w_2$ and for each $i \in \{1, 2\}$: if $w_i$ is false under $A_\tau$, then the other watch $w_{3-i}$ is true under $A_\tau$ and $\lambda(w_{3-i}) \le \lambda(w_i)$.

Node: none · Lean: not yet stated

**Example P8.10.39 (a sound assignment).** Let the clause be $(1 \vee \bar 2 \vee 3)$ with the watches $1$ and $\bar 2$. On the trail with $\bar 1$ and $\bar 2$ both at level 1, the watch $1$ is false and the other watch $\bar 2$ is true at the same level, and the other watch is not false, so the assignment is sound. On the trail that has only $3$ at level 1 no watch is false, so it is sound as well.

**Example P8.10.40 (an unsound assignment).** Let the same clause and watches meet the trail with $\bar 1$ at level 1 and $2$ at level 2. The watch $1$ is false and the other watch $\bar 2$ is false too, so the assignment is unsound. The trail is not closed either, since the clause is unit with the literal $3$. The theorem below says that this is no accident: a sound assignment certifies closure.

A solver that uses watches keeps, besides the trail, a *queue*: the literals of the trail whose consequences have not been looked at yet. A literal enters the queue when it enters the trail, and it leaves the queue when the clauses that watch its complement have been visited.

**Theorem P8.10.41 (watched literals).** Let $F$ be a formula all of whose clauses have at least two literals, with a watch assignment that is sound for the trail $\tau$ of current level $d$.

1. No clause of $F$ is unit or falsified under $A_{\tau \le j}$ for any $j \le d$. In particular $\tau$ is closed up to level $d$.
2. For $b \le d$ the same watch assignment is sound for the trail $\tau_{\le b}$ that remains after a backjump to level $b$.
3. Suppose that the queue of $\tau$ is empty, that a literal $l$ is added to $\tau$ (as a decision at level $d$ or as the asserting literal after a jump), and that the following *visit* is applied, for each literal $l'$ taken from the queue, to every clause that has the watch $\bar l'$, until the queue is empty or a visit reports a conflict. Then, if no conflict is reported, the watch assignment is sound for the extended trail.

Node: none · Lean: not yet stated

A visit of a clause with the watches $\bar l'$ and $w$, when $l'$ is the literal that has just been taken from the queue, has four cases.

1. If $w$ is true, nothing is done.
2. Otherwise, if the clause has a literal other than $\bar l'$ and $w$ that is not false, it becomes a watch in place of $\bar l'$.
3. Otherwise, if $w$ is unassigned, $w$ is added to the trail and to the queue at the current level, with this clause as its reason.
4. Otherwise $w$ is false and the clause is falsified: a conflict is reported.

Only the clauses that watch $\bar l'$ are visited, and a clause that contains $\bar l'$ without watching it is never looked at. A formula may also contain unit clauses, which have no watches. A solver puts their literals on the trail at level 0 when it reads them, and the theorem concerns the other clauses. A learned clause $C$ with at least two literals needs watches too, and the right choice is its asserting literal $\bar u$ and a literal of level $b$. After the jump the first is true at level $b$ and the second is false at level $b$, so the condition of soundness holds for $C$, and the other literals of $C$ are never looked at until a later jump unassigns them.

Restarts are the second device, and the third is forgetting. Both throw away work, one the trail and the other clauses, to escape a bad region of the search, and both need a proof that the loop still stops.

**Definition P8.10.42 (restart).** A *restart* deletes every literal of level at least 1 from the trail, so that the search resumes at level 0 with all clauses of $F$ kept. A *restart schedule* is a sequence $r_1, r_2, \dots$ of positive integers, and the loop restarts after the conflicts number $r_1$, $r_1 + r_2$, $r_1 + r_2 + r_3$ and so on.

Node: none · Lean: not yet stated

**Example P8.10.43 (a restart).** With $r_i = 2$ the run of $F$ above restarts when its second conflict has been analysed. The restart deletes every literal of level at least 1, so the trail becomes empty, and $c_{11}$ and $c_{12}$ stay in $F$. The loop decides $1$ again, and now $8$ and $4$ follow at once at level 1 by $c_1$ and $c_{12}$, and then $5$ and $6$ by $c_4$ and $c_5$. The restart lost the decision $2$ and the literal $9$, but nothing that was learned.

**Example P8.10.44 (a schedule).** The schedule $r_i = 100$ for all $i$ is the simplest. The schedule $r_i = 100 \cdot 2^i$ grows geometrically.

Neither schedule suits every formula: a fixed interval that is too short never lets a hard search finish, and a geometric one soon stops restarting at all. The Luby sequence mixes short and long intervals in a fixed pattern. For the randomised search that it was made for, it is never worse than the best fixed interval by more than a logarithmic factor, without knowing that interval in advance.

**Definition P8.10.45 (Luby sequence).** The *Luby sequence* is $u_1, u_2, \dots$ with $u_i = 2^{k-1}$ if $i = 2^k - 1$ and $u_i = u_{i - 2^{k-1} + 1}$ if $2^{k-1} \le i < 2^k - 1$.

Node: none · Lean: not yet stated

**Example P8.10.46 (the first terms).** The first fifteen terms are $1, 1, 2, 1, 1, 2, 4, 1, 1, 2, 1, 1, 2, 4, 8$, with the sum $32$.

**Example P8.10.47 (the self-similar structure).** The terms $u_1, \dots, u_{2^k - 2}$ are two copies of the terms $u_1, \dots, u_{2^{k-1} - 1}$, and the next term is $2^{k-1}$. So the sequence is built by repeating everything so far and then appending a term twice as large as any before, and a long interval comes only after the shorter ones have all been tried again. A restart interval $r_i = 32 u_i$ gives the intervals $32, 32, 64, 32, 32, 64, 128$.

**Theorem P8.10.48 (restarts and forgetting).** Suppose that the loop restarts only after a conflict, and that it deletes from $F$ only learned clauses that are not the reason of a literal on the trail. Then its answers are still correct, every run with finitely many deletions is finite, and a run with no deletions has at most $3^n$ restarts.

Node: none · Lean: not yet stated

### Proof

The lemma of harmless clauses is first, since it is used by everything else.

*Proof.* (Lemma P8.10.35.) Induct on the number of conflicts. At the start $F = F_0$. A new clause enters $F$ only as the clause $C$ returned by Analyze. By Theorem P8.10.21 $F \models C$, and $F_0 \models F$ by the induction hypothesis, so $F_0 \models C$. Every satisfying total assignment of $F_0$ satisfies all of $F$, and conversely $F_0 \subseteq F$. $\square$

The second lemma depends on the closure of the trail, which the loop guarantees at the places where Analyze is called. The invariant that the proof keeps is the following.

(I) The trail is a trail for $F$ with current level $d$, and no clause of $F$ is unit or falsified under $A_{\tau \le j}$ for any $j < d$.

It holds at the start, with the empty trail and $d = 0$. Propagation adds literals of level $d$ and does not change $A_{\tau \le j}$ for $j < d$. A decision is made only when propagation has finished without a conflict, so that no clause is unit or falsified under $A_\tau$, and the old level $d$ becomes the new $d - 1$. A restart sets $d = 0$, where (I) says nothing about closure. A deletion removes clauses, and the clauses that are reasons stay. Finally a conflict at $d \ge 1$ is a conflict state, since $C_0$ is falsified, and after Analyze the loop deletes the literals of level above $b$ from the trail. What remains is a prefix, hence a trail, for the old clauses, and it is closed up to every $j < b$, since $b \le d - 1$. The new clause $C$ is neither unit nor falsified under $A_{\tau \le j}$ for $j < b$: if $b \ge 1$, then $C$ has a literal of level $b$ and the literal $\bar u$, both unassigned under $A_{\tau \le j}$, and if $b = 0$ there is no such $j$. The asserting literal $\bar u$ is added at level $b$ with the reason $C$, whose other literals are false with complements earlier on the trail. So (I) holds again with $d = b$.

*Proof.* (Lemma P8.10.36.) By Theorem P8.10.21 the clause $C$ is falsified under $A_\tau$ and has exactly one literal $\bar u$ of level $d$, so $C$ is not empty, and having only false literals it has no complementary pair. For $b < d$ the clause $C$ is unit under $A_{\tau \le b}$. By (I) no clause of $F$ is unit under $A_{\tau \le b}$, since $b \le d - 1$. So $C \notin F$. $\square$

*Proof.* (Theorem P8.10.37.) Suppose that the loop returns "unsatisfiable". Then a clause $C_0$ of $F$ is falsified under $A_\tau$ with $d = 0$. Every literal of $\tau$ has level 0, so by Lemma P8.10.13, with no decision to add, $F$ entails each literal of $\tau$. A total assignment that satisfies $F$ would therefore make true the complement of every literal of $C_0$, and so falsify $C_0$, which is a clause of $F$. No such assignment exists, and by Lemma P8.10.35 $F_0$ has none either. Suppose that the loop returns $A_\tau$. All variables are assigned, so $A_\tau$ is total, and no clause of $F$ is falsified. A clause that has no true literal has all its literals false, and so is falsified. Hence every clause has a true literal, and $A_\tau$ satisfies $F \supseteq F_0$.

For termination count the conflicts. By Lemma P8.10.36 each conflict adds to $F$ a clause that is not in $F$, is not empty and has no complementary pair, and nothing is deleted in this theorem. Such a clause is described by choosing, for each of the $n$ variables, whether it occurs positively, negatively or not at all, and the choice of "not at all" everywhere is the empty clause. So there are at most $3^n - 1$ such clauses, at most $3^n - 1$ conflicts occur at levels $d \ge 1$, and with the final conflict at level 0 at most $3^n$ in all. Between two conflicts there is no jump, and each decision or propagation adds a literal on a new variable to the trail, so at most $n$ literals are added; the same holds before the first conflict, and after a conflict the asserting literal is one of the $n$ literals the trail can hold. A run that is not stopped by a conflict at level 0 ends with a total assignment. $\square$

The count is crude, and real runs have far fewer conflicts than $3^n$. Its value is that it holds for every rule of choice and every order of propagation.

*Proof.* (Theorem P8.10.41.) (1) Fix $j \le d$ and a clause with the watches $w_1, w_2$. Suppose that a watch, say $w_1$, is false under $A_{\tau \le j}$. Then $w_1$ is false under $A_\tau$ with $\lambda(w_1) \le j$, so by soundness $w_2$ is true with $\lambda(w_2) \le \lambda(w_1) \le j$, and the clause is satisfied under $A_{\tau \le j}$. Otherwise no watch is false under $A_{\tau \le j}$. If one is true the clause is satisfied, and if both are unassigned the clause has two unassigned literals. In no case is the clause unit or falsified.

(2) Let $w_i$ be false under $A_{\tau \le b}$. It is false under $A_\tau$ with the same level, so $w_{3-i}$ is true under $A_\tau$ with a level at most $\lambda(w_i) \le b$, and so true under $A_{\tau \le b}$.

(3) All literals in the queue have the current level $d$, because the queue is empty when a level is left and each literal enters the queue when it enters the trail. Let $Q$ be the set of literals still in the queue. The claim to prove by induction over the visits is the following.

(*) For each clause with watches $w_1, w_2$ and each $i$ such that $w_i$ is false: either $\bar w_i \in Q$, or $w_{3-i}$ is true with $\lambda(w_{3-i}) \le \lambda(w_i)$.

Before $l$ is added, soundness gives (*) with the empty $Q$. Adding $l$ to the trail and to $Q$ makes false only the literal $\bar l$, and the watches that become false are then $\bar l$, whose complement $l$ is in $Q$, so (*) holds. Now let $l'$ be taken from $Q$ and let a clause have the watches $\bar l'$ and $w$. Only clauses of this kind need to be considered, since the visit changes only them and (*) held for all others before it. In case 1 the watch $w$ is true, and $\lambda(w) \le d = \lambda(\bar l')$ since all levels on the trail are at most $d$ and $l'$ has level $d$. In case 2 the watch $\bar l'$ is replaced by a literal that is not false, so the new watches can violate (*) only through $w$, if $w$ is false. In that case $\bar w \in Q$. Suppose the contrary: then $\bar w$ was taken from $Q$ earlier, and the clause, which watched $w$ at that moment (a literal that is false is never made a watch), was visited. Case 2 would have removed the watch $w$, and case 4 would have stopped the run, so it was case 1 or case 3, and in both the other watch $p$ was true afterwards. A true watch stays a watch while the trail only grows, so $p$ is still the other watch of the clause, but the other watch is now $\bar l'$, which is false. This contradiction gives $\bar w \in Q$, and (*) holds. In case 3 the literal $w$ is added at level $d$, so $\lambda(w) = d = \lambda(\bar l')$, and (*) holds for $\bar l'$; the new members of $Q$ and the clauses that watch the complement of $w$ are treated as for $l$ above. In case 4 the run stops. When $Q$ is empty, (*) says that the watch assignment is sound. $\square$

Part 2 is the useful one: a backjump needs no work on the watches at all. The literals that the jump deletes are those of the highest levels, a watch that stays false has a true partner of no higher level, and that partner stays. A solver therefore leaves the watches alone on a jump.

The last proof covers restarts and forgetting.

*Proof.* (Theorem P8.10.48.) A restart sets $d = 0$, and a deletion of a clause that is not a reason leaves a trail for the smaller formula, closed up to the same levels, since fewer clauses cannot make one of them unit or falsified. So (I) is kept. The proofs of the correctness above used (I) and the entailment of every clause of $F$ by $F_0$, which a deletion keeps. The answer "satisfiable" needs the original clauses, which are never deleted. A clause that is deleted is learned, and the answer "unsatisfiable" rests on a clause of the current $F$ as before.

Consider a run with finitely many deletions that is infinite. Let $t$ be the moment after the last deletion. From $t$ on, $F$ only grows. Each conflict after $t$ adds, by Lemma P8.10.36, a clause that is not in the current $F$, and so differs from all the clauses added since $t$. So at most $3^n$ conflicts occur after $t$. A restart is taken only after a conflict, so there are at most $3^n$ restarts after $t$, and between two conflicts, with or without a restart that follows the first of them, at most $n$ literals are added. So the run is finite after $t$, which contradicts the choice of an infinite run. For a run with no deletions $t$ is the start, and the number of restarts is at most the number of conflicts, hence at most $3^n$. $\square$

### Examples

**Example P8.10.49 (a clause that moves its watch).** In the run of $F$ the clause $c_6 = (\bar 5 \vee \bar 9 \vee 7)$ is given the watches $\bar 5$ and $\bar 9$. At level 2 the literal $9$ becomes true, so $\bar 9$ is false and the clause is visited. The other watch $\bar 5$ is unassigned, and the third literal $7$ is not false, so $7$ becomes a watch in place of $\bar 9$. At level 3 the literal $5$ becomes true, $\bar 5$ is false, the other watch $7$ is unassigned and there is no other literal, so $7$ is propagated with the reason $c_6$. A jump to level 2 deletes $5$ and $7$ and leaves the watches $\bar 5$ and $7$ both unassigned, with no change to them.

**Example P8.10.50 (a visit that reports a conflict).** The clause $c_7 = (\bar 6 \vee \bar 7)$ has the watches $\bar 6$ and $\bar 7$. In step 3 of the run the literal $6$ is taken from the queue after $7$ has been added. The visit of $c_7$ finds the other watch $\bar 7$ false and no other literal, so it is case 4, and the conflict is reported.

**Example P8.10.51 (locked clauses).** In step 5 of the run the clauses $c_{11}$ and $c_{12}$ are the reasons of $\bar 9$ and $4$ on the trail, so neither may be deleted. After the jump to level 0 the trail holds only $\bar 6$ with the reason $c_{13}$ and what follows from it, and $c_{11}$ and $c_{12}$ are no longer reasons, so they may be deleted.

### Exercises

Exercise 1 asks for a run on a small unsatisfiable formula. Exercises 2 and 3 are about the Luby sequence and the correctness. Exercise 4 shows why reasons are kept. Exercise 5 is a hand run of the watches. Exercises 6 and 7 count restarts and literals.

1. [15] Let $P$ have the six variables $1, \dots, 6$, where the variable $2(p-1)+h$ means that pigeon $p \in \{1,2,3\}$ sits in hole $h \in \{1,2\}$. Its clauses are, numbered $1, \dots, 9$, $(1 \vee 2)$, $(3 \vee 4)$, $(5 \vee 6)$, $(\bar 1 \vee \bar 3)$, $(\bar 1 \vee \bar 5)$, $(\bar 3 \vee \bar 5)$, $(\bar 2 \vee \bar 4)$, $(\bar 2 \vee \bar 6)$, $(\bar 4 \vee \bar 6)$. Run the loop with the lowest unassigned variable chosen positive first, with the literals of the trail taken from the queue in order, and with the clauses scanned in the order of their numbers. How many conflicts occur, and what is learned?
2. [M15] Show that among the first $2^k - 1$ terms of the Luby sequence the value $2^j$ occurs exactly $2^{k-1-j}$ times, for $0 \le j < k$, and deduce the sum of these terms. Show also that $u_i \le (i+1)/2$ for all $i$, with equality exactly when $i = 2^k - 1$.
3. [M10] Show that if $F_0$ has a satisfying assignment $\alpha$, then $\alpha$ satisfies every clause that the loop learns, and deduce that the loop never reaches a conflict at level 0.
4. [M15] In the run of $F$ in the text, say which clause is the reason of $\bar 4$ at level 2 in step 4, and show that deleting this clause at that moment makes the trail fail to be a trail for the remaining formula.
5. [10] The clause $(1 \vee \bar 2 \vee 3 \vee \bar 4)$ has the watches $1$ and $\bar 2$. The literals $2$, $4$ and $\bar 1$ become true in this order, at levels 1, 2 and 3, all three as decisions. Give the watches after each of them and the literal that is propagated, taking as the replacement the first non-false literal in the order of the clause, and say what a jump to level 2 does to the watches.
6. [M20] Give a loop that restarts after every decision, deletes nothing and never stops on the formula $\{(1 \vee 2)\}$, and say which step of the proof of Theorem P8.10.48 breaks down. Then show that a loop that restarts after every conflict ($r_i = 1$ for all $i$) and deletes nothing still stops on every formula, and that the number of decisions it makes in a whole run is at most $n(3^n + 1)$.
7. [M20] Show that the loop adds at most $n(3^n + 1)$ literals to the trail in a whole run, counting a literal each time it is added.

### Lean

Mathlib has a checker for LRAT proofs and the types `Sat.Literal`, `Sat.Clause` and `Sat.Fmla`, in `Mathlib/Tactic/Sat/FromLRAT.lean`. It has no trail, no watched literals and no search loop, so the theorems of this section are not yet stated in Lean.

### Notes and history

The two watched literals first appeared in the solver Chaff of Moskewicz, Madigan, Zhao, Zhang and Malik in 2001, and the Luby sequence is from a paper of Luby, Sinclair and Zuckerman on the restarts of randomised algorithms of 1993, applied to solvers by Huang in 2007. The chapters of the handbook `BHvMW21` on conflict-driven solvers and on their implementation give the variants of the loop. TAOCP Section 7.2.2.2 describes a solver of this kind in full detail.
