---
title: Conflict analysis and learned clauses
follows: "7.2.2.2"
sources: [BHvMW21, Knu23]
reads_with: [BHvMW21:CDCL]
requires: [P1, P8.9]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Conflict analysis and learned clauses

### Statement

A search for a satisfying assignment makes choices and draws consequences, and a conflict means that some of the choices were wrong. The plain method backs up one choice and tries the other value. The better method asks which choices were responsible, because the answer is a new clause that the formula already implied and that forbids the whole combination of choices at once. To make the question exact the search needs a record of what was chosen and what was forced, and a way to read the record backwards from the conflict.

The words come first. They are the usual ones, and a reader of Chapter 9 on satisfiability and resolution knows them, but the proofs below use them in exactly this form.

**Definition P8.10.1 (clause, formula, assignment, entailment).** A *literal* is a variable $x_i$ or its complement $\bar x_i$; the complement of a literal $l$ is written $\bar l$. A *clause* is a finite set of literals, read as their disjunction, and the *empty clause* $\Box$ is false. A *formula* is a finite set of clauses, read as their conjunction. A *partial assignment* is a set $A$ of literals that contains no literal together with its complement. A literal $l$ is *true* under $A$ if $l \in A$, *false* if $\bar l \in A$, and *unassigned* otherwise. A clause is *satisfied* by $A$ if some literal of it is true, *falsified* if all its literals are false (so $\Box$ is falsified by every $A$), and *unit* if exactly one of its literals is unassigned and all the others are false. A *total* assignment decides every variable. A formula $F$ *entails* a clause $C$, written $F \models C$, if every total assignment that satisfies all clauses of $F$ satisfies $C$.

Node: none · Lean: not yet stated

In the examples the variable $x_i$ is written $i$ and its complement $\bar x_i$ is written $\bar\imath$.

**Example P8.10.2 (the three states of a clause).** Let $C = (\bar 1 \vee 2 \vee 3)$. Under $A = \{1, \bar 2\}$ the literals $\bar 1$ and $2$ are false and $3$ is unassigned, so $C$ is unit, and making $3$ true would satisfy it. Under $A = \{1, \bar 2, \bar 3\}$ the clause is falsified, and under $A = \{1, 2\}$ it is satisfied.

**Example P8.10.3 (entailment).** The formula $\{(1), (\bar 1 \vee 2)\}$ entails $(2)$, because a total assignment that satisfies the first clause makes $1$ true, which falsifies $\bar 1$ in the second clause and leaves $2$ to satisfy it. It does not entail $(\bar 2)$. A formula entails $\Box$ exactly when no total assignment satisfies it, that is, when it is unsatisfiable.

Resolution is the one rule of inference that the chapter uses.

**Definition P8.10.4 (resolvent).** Let $A = A' \cup \{l\}$ and $B = B' \cup \{\bar l\}$ be clauses with $l \notin A'$ and $\bar l \notin B'$. The *resolvent* of $A$ and $B$ on $l$ is $A' \cup B'$.

Node: none · Lean: not yet stated

**Example P8.10.5 (a resolvent).** The clauses $(1 \vee 2)$ and $(\bar 1 \vee 3)$ have the resolvent $(2 \vee 3)$ on $1$.

**Example P8.10.6 (two special cases).** The clauses $(1)$ and $(\bar 1)$ have the resolvent $\Box$. The clauses $(1 \vee 2)$ and $(\bar 1 \vee \bar 2)$ have the resolvent $(2 \vee \bar 2)$ on $1$, a clause that every assignment satisfies.

**Lemma P8.10.7 (resolution is sound).** The resolvent $A' \cup B'$ of $A$ and $B$ is entailed by $\{A, B\}$.

Node: none · Lean: not yet stated

*Proof.* Let a total assignment $\alpha$ satisfy $A$ and $B$. If $l$ is true under $\alpha$, then $\bar l$ is false, so $B$ is satisfied by a literal of $B'$. If $l$ is false, then $A$ is satisfied by a literal of $A'$. In both cases $A' \cup B'$ is satisfied. $\square$

**Example P8.10.8 (using the lemma).** From $(1 \vee 2)$ and $(\bar 1 \vee 3)$ the lemma gives $(2 \vee 3)$. The assignment $\{1, \bar 2, 3\}$ satisfies both premises and the resolvent, through the literal $3$, and no assignment satisfies both premises and falsifies the resolvent.

One formula serves as the running example of the whole chapter. It has nine variables and ten clauses, and it was built so that its first conflict has a short and instructive explanation.

**Example P8.10.9 (the running formula $F$).** The clauses are numbered for reference.

| clause | literals | clause | literals |
|---|---|---|---|
| $c_1$ | $\bar 1 \vee 8$ | $c_6$ | $\bar 5 \vee \bar 9 \vee 7$ |
| $c_2$ | $\bar 2 \vee \bar 8 \vee 9$ | $c_7$ | $\bar 6 \vee \bar 7$ |
| $c_3$ | $\bar 3 \vee 4$ | $c_8$ | $1 \vee 6$ |
| $c_4$ | $\bar 4 \vee \bar 1 \vee 5$ | $c_9$ | $\bar 6 \vee 7$ |
| $c_5$ | $\bar 4 \vee 6$ | $c_{10}$ | $\bar 1 \vee 3 \vee 4$ |

The formula $F$ is unsatisfiable. Clauses $c_7$ and $c_9$ together force $\bar 6$, clause $c_8$ then forces $1$, and $c_5$ forces $\bar 4$. Now $c_{10}$ forces $3$, and $c_3$ forces $4$, which contradicts $\bar 4$. A search on $F$ must therefore end in a refutation, and the next sections follow one.

A search keeps its state in a trail. The trail lists the literals made true in the order in which they were made true, and with each literal the reason that made it true. A *decision* is a free choice. A literal that is *propagated* was forced by a clause all of whose other literals were already false, and that clause is its reason. The *level* of a literal counts the decisions made up to and including the one that opened its stretch of the trail.

**Definition P8.10.10 (trail).** Let $F$ be a formula. A *trail* for $F$ is a sequence $\tau = (t_1, \dots, t_k)$ of literals on distinct variables, each with a *level* $\lambda(t_i) \in \{0, 1, \dots, d\}$ and a *reason*, which is either "decision" or a clause of $F$, such that:

1. the levels do not decrease along $\tau$, every level $1, \dots, d$ occurs, the first literal of each level $j \ge 1$ is a decision, and every other literal has a clause as its reason;
2. if the reason of $t_i$ is a clause $R$, then $t_i \in R$, and for every other literal $q \in R$ the complement $\bar q$ is one of $t_1, \dots, t_{i-1}$.

The number $d$ is the *current level*, and $\delta$ denotes the decision of level $d$ (when $d \ge 1$). The set $A_\tau = \{t_1, \dots, t_k\}$ is the assignment of the trail, and $A_{\tau \le j}$ is its subset of literals of level at most $j$. A literal $q$ that is false under $A_\tau$ has the *level* $\lambda(q) = \lambda(\bar q)$. The trail is *closed up to level $j$* if no clause of $F$ is unit or falsified under $A_{\tau \le j}$.

Node: none · Lean: not yet stated

Closure up to level $j$ says that unit propagation had run to the end when the search left level $j$: nothing was left to propagate, and no conflict had been overlooked. A solver that works as Section 10.2 describes keeps this property, and the proofs below need it.

**Example P8.10.11 (a trail of $F$).** Decide $1$ at level 1. Clause $c_1$ is then unit, and $8$ is propagated with the reason $c_1$. Decide $2$ at level 2, and $c_2$ propagates $9$. Decide $3$ at level 3, and $c_3, c_4, c_5, c_6$ propagate $4, 5, 6, 7$ in this order.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| literal | $1$ | $8$ | $2$ | $9$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| level | 1 | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 3 |
| reason | dec | $c_1$ | dec | $c_2$ | dec | $c_3$ | $c_4$ | $c_5$ | $c_6$ |

This is a trail for $F$ with $d = 3$ and $\delta = 3$. It is closed up to levels $0$, $1$ and $2$, because under $\{1, 8\}$ and under $\{1, 8, 2, 9\}$ every clause has two unassigned literals or a true one. It is not closed up to level 3, because $c_7 = (\bar 6 \vee \bar 7)$ is falsified.

**Example P8.10.12 (two sequences that are not trails).** Exchange positions 6 and 7 in the table. Then $5$ stands before $4$ although its reason $c_4 = (\bar 4 \vee \bar 1 \vee 5)$ needs $4$ to come earlier, so condition 2 fails. The sequence consisting of the single decision $2$ at level 2 is not a trail either, since the level 1 does not occur.

A propagated literal is not an independent fact. It depends on the decisions that came before it, and the next lemma says exactly on which.

**Lemma P8.10.13 (what the trail implies).** Let $\tau$ be a trail for $F$. For every literal $t$ of $\tau$, the formula $F$ together with the unit clauses of the decisions of level at most $\lambda(t)$ entails $t$.

Node: none · Lean: not yet stated

*Proof.* Induct on the position of $t$. If $t$ is a decision, it is one of the unit clauses. Let $t$ have the reason $R \in F$ and let a total assignment $\alpha$ satisfy $F$ and the decisions of level at most $\lambda(t)$. For every other literal $q \in R$ the complement $\bar q$ stands earlier on $\tau$, so $\lambda(\bar q) \le \lambda(t)$ by condition 1, and $\alpha$ satisfies the decisions of level at most $\lambda(\bar q)$. By the induction hypothesis $\bar q$ is true under $\alpha$, so $q$ is false. Since $\alpha$ satisfies $R$, the remaining literal $t$ is true. $\square$

**Example P8.10.14 (what a level depends on).** Let $G = \{(\bar 1 \vee 2), (\bar 2 \vee \bar 3 \vee 4), (\bar 4 \vee 5)\}$ and decide $1$ at level 1, which propagates $2$, then $3$ at level 2, which propagates $4$ and $5$. The lemma says that $G$ with the decisions $1$ and $3$ entails $5$. The decision $1$ alone does not: the assignment $\{1, 2, \bar 3, \bar 4, \bar 5\}$ satisfies $G$.

**Example P8.10.15 (level 0).** A literal of level 0 depends on no decision, so $F$ alone entails it. If a formula has the clause $(\bar 1 \vee 2)$ and the unit clause $(1)$, the trail starts with $1$ and $2$ at level 0, and both are entailed by the formula.

The conflict itself is a falsified clause, and the arcs of the implication graph record which literals forced which.

**Definition P8.10.16 (conflict state, implication graph).** A *conflict state* is a trail $\tau$ for $F$ with current level $d \ge 1$, closed up to level $j$ for every $j < d$, together with a clause $C_0 \in F$ that is falsified under $A_\tau$, the *conflict clause*. Its *implication graph* has the literals of $\tau$ and one more vertex $\kappa$, the conflict, as vertices. For each propagated literal $t$ with the reason $R$ and each $q \in R \setminus \{t\}$ it has an arc from $\bar q$ to $t$, and for each $q \in C_0$ an arc from $\bar q$ to $\kappa$. The vertices that have an arc to a vertex $w$ are the *in-neighbours* of $w$, in a set $N(w)$.

Node: none · Lean: not yet stated

By condition 2 of the definition of a trail, each arc goes from an earlier literal of $\tau$ to a later one, and every arc into $\kappa$ comes from a literal of $\tau$, so a path never repeats a vertex.

**Example P8.10.17 (the first conflict of $F$).** Extend the trail of $F$ above by the conflict clause $C_0 = c_7$. The arcs are $1 \to 8$ ($c_1$), $8 \to 9$ and $2 \to 9$ ($c_2$), $3 \to 4$ ($c_3$), $4 \to 5$ and $1 \to 5$ ($c_4$), $4 \to 6$ ($c_5$), $5 \to 7$ and $9 \to 7$ ($c_6$), and $6 \to \kappa$ and $7 \to \kappa$ ($c_7$). The part at level 3 looks like this, with the arcs $1 \to 5$ and $9 \to 7$ entering from the lower levels.

```text
              +--> 5 --> 7 --+
   3 --> 4 --+               +--> kappa
              +--> 6 --------+
```

Every path from the decision $3$ to $\kappa$ goes through $4$, a fact that Theorem P8.10.27 turns into the learned clause.

**Example P8.10.18 (a conflict with a decision as its cause).** Let $H$ have the clauses $(\bar 1 \vee \bar 2 \vee \bar 3 \vee 7)$, $(\bar 4 \vee 5)$, $(\bar 4 \vee 6)$ and $(\bar 5 \vee \bar 6)$. Decide $1, 2, 3$ at levels 1, 2, 3, and $7$ is propagated at level 3. Decide $4$ at level 4; then $5$ and $6$ are propagated, and the last clause is falsified. The graph has the arcs $1, 2, 3 \to 7$, $4 \to 5$, $4 \to 6$, $5 \to \kappa$ and $6 \to \kappa$, and at level 4 it is the diamond $4 \to \{5, 6\} \to \kappa$.

### Proof

The conflict clause says that some assignment of the trail is impossible, and the graph says how the trail reached it. Reading the graph backwards from $\kappa$ means replacing a false literal of the clause by the reasons that made it false, which is a resolution step, and the only question is where to stop.

**Algorithm P8.10.19 (conflict analysis).** The input is a conflict state $(\tau, C_0)$ with current level $d$. The output is a clause $C$ and a level $b < d$.

Node: none · Lean: not yet stated

The clause $C$ starts as $C_0$. As long as it has two literals of level $d$, take the literal $q$ of $C$ whose complement $\bar q$ stands latest on $\tau$, and replace $C$ by its resolvent with the reason of $\bar q$. When one literal of level $d$ is left, the loop stops, and $b$ is the highest level among the other literals of $C$.

```text
Analyze(tau, C0):                       -- d is the current level
    C := C0
    while C has at least two literals of level d:
        q := the literal of C whose complement is latest on tau
        R := the reason of the complement of q
        C := (C without q) union (R without the complement of q)
    b := the largest level below d among the literals of C, or 0 if none
    return (C, b)
```

The test of a literal's level and the latest complement are cheap if the trail is stored as an array with the position of each literal, and each step reads one reason clause.

**Example P8.10.20 (a run on the first conflict of $F$).** The trail has $d = 3$, and five of its literals, $3, 4, 5, 6, 7$, have level 3.

| step | clause $C$ | literals of level 3 | latest complement | reason used |
|---|---|---|---|---|
| 0 | $\bar 6 \vee \bar 7$ | $\bar 6, \bar 7$ | $7$ | $c_6 = \bar 5 \vee \bar 9 \vee 7$ |
| 1 | $\bar 5 \vee \bar 6 \vee \bar 9$ | $\bar 5, \bar 6$ | $6$ | $c_5 = \bar 4 \vee 6$ |
| 2 | $\bar 4 \vee \bar 5 \vee \bar 9$ | $\bar 4, \bar 5$ | $5$ | $c_4 = \bar 4 \vee \bar 1 \vee 5$ |
| 3 | $\bar 1 \vee \bar 4 \vee \bar 9$ | $\bar 4$ | stop | none |

The result is $C = (\bar 1 \vee \bar 4 \vee \bar 9)$. The literal $\bar 9$ has level 2 and $\bar 1$ has level 1, so $b = 2$. After a jump back to level 2 the clause is unit and says $\bar 4$, a consequence that propagation at level 2 had not found.

The next claim lists what the output is good for, and the proof must verify each part at each step of the loop, since the loop changes the clause.

**Theorem P8.10.21 (conflict analysis).** Let $(\tau, C_0)$ be a conflict state of $F$ with current level $d$, and let $m$ be the number of literals of level $d$ on $\tau$. Then Analyze stops after at most $m - 1$ steps and returns $(C, b)$ with these properties.

1. $F \models C$.
2. $C$ is falsified under $A_\tau$.
3. $C$ has exactly one literal of level $d$, written $\bar u$ with $u$ on $\tau$ at level $d$, and all other literals of $C$ have level at most $d - 1$.
4. $b$ is the largest level of the literals of $C$ other than $\bar u$, or $0$ if there are none, so $b < d$, and $C$ is unit under $A_{\tau \le b}$ with the unit literal $\bar u$.

Node: none · Lean: not yet stated

The proof keeps three properties of the current clause $C$ true through the loop: it is entailed by $F$, it is falsified, and it has a literal of level $d$. The third is what closure up to level $d - 1$ buys, and it is why the loop never runs out of literals to resolve.

*Proof.* Call a clause *good* if it satisfies (a) $F \models C$, (b) $C$ is falsified under $A_\tau$, and (c) $C$ has at least one literal of level $d$. The clause $C_0$ is good: (a) and (b) hold by the definition of a conflict state, and for (c), if all literals of $C_0$ had level at most $d - 1$, then $C_0$ would be falsified under $A_{\tau \le d-1}$, which closure up to level $d - 1$ forbids.

Let $C$ be good with at least two literals of level $d$, and let $q$ be the literal of $C$ whose complement $w = \bar q$ stands latest on $\tau$. By condition 1 the level of $w$ is the largest level of a literal of $C$, which is $d$. The literal $w$ is not the decision $\delta$: the literal $\delta$ is the first of level $d$, so a second literal of level $d$ in $C$ has its complement after $\delta$ on $\tau$. Hence $w$ is propagated, with a reason $R \in F$, and the new clause $C' = (C \setminus \{q\}) \cup (R \setminus \{w\})$ is the resolvent of $C$ and $R$ on $q$. It satisfies (a) by the soundness of resolution and because $F \models C$ and $R \in F$. It satisfies (b), since the literals of $C \setminus \{q\}$ are false and each other literal $r$ of $R$ has its complement $\bar r$ on $\tau$ before $w$. It satisfies (c), since $C$ had at least two literals of level $d$ and only one of them was removed. So $C'$ is good.

The same argument shows that all complements of the literals of $C'$ stand strictly before $w$ on $\tau$, since $w$ was the latest complement in $C$ and $\bar r$ stands before $w$ for $r \in R \setminus \{w\}$. So the position of the chosen complement strictly decreases from one step to the next. Each chosen complement has level $d$ and is not $\delta$, so it is one of the $m - 1$ literals of level $d$ after $\delta$, and there are at most $m - 1$ steps.

At the end $C$ is good and has fewer than two literals of level $d$, hence exactly one, which gives properties 1, 2 and 3, because levels never exceed $d$. For property 4, all literals of $C$ other than $\bar u$ are false with levels at most $b$, so they are false under $A_{\tau \le b}$. The variable of $u$ has level $d > b$, so $\bar u$ is unassigned under $A_{\tau \le b}$, which makes $C$ unit with the unit literal $\bar u$. $\square$

**Example P8.10.22 (the bound on the steps).** On the first conflict of $F$ the number $m$ is $5$, so at most four steps are possible, and the run above took three. The literal $4$ was never resolved away, and it could not have been: it is the literal at which the loop stopped. In the conflict of $H$ the number $m$ is $3$ and the run of Example P8.10.29 below takes two steps, so there the bound is reached.

The clause $C$ is asserting, and that is the whole point: the solver learns a fact that tells it a literal to set at a lower level. The meaning of the stopping literal $u$ is a statement about paths in the graph. First, a fact about reachability, which uses closure up to level $d - 1$ once more.

**Lemma P8.10.23 (reachability).** In a conflict state with current level $d$, every literal of level $d$ on $\tau$ can be reached from $\delta$ by a path in the implication graph, the clause $C_0$ has a literal of level $d$, and $\kappa$ can be reached from $\delta$.

Node: none · Lean: not yet stated

*Proof.* Let $t$ be a propagated literal of level $d$ with the reason $R$. If every other literal of $R$ had a level at most $d - 1$, then $R$ would be unit under $A_{\tau \le d-1}$, since $t$ is unassigned there, and this contradicts closure. So $t$ has an in-neighbour of level $d$, standing earlier on $\tau$. Induction along $\tau$ from $\delta$ shows that every literal of level $d$ is reachable. The conflict clause $C_0$ has a literal of level $d$ by property (c) in the proof above, and its complement has an arc to $\kappa$. $\square$

**Definition P8.10.24 (unique implication point).** A *unique implication point* of a conflict state is a literal of level $d$ on $\tau$ through which every path from $\delta$ to $\kappa$ passes. The decision $\delta$ is always one.

Node: none · Lean: not yet stated

**Example P8.10.25 (the unique implication points of $F$).** In the graph of the first conflict the points are $3$ and $4$. The literal $5$ is passed by the path $3, 4, 6, \kappa$ and so is not a point, and $6$ is avoided by $3, 4, 5, 7, \kappa$, and $7$ by $3, 4, 6, \kappa$.

**Example P8.10.26 (the diamond of $H$).** In the conflict state of $H$ the only unique implication point is the decision $4$, because the paths $4, 5, \kappa$ and $4, 6, \kappa$ have no further vertex in common.

**Theorem P8.10.27 (the first unique implication point).** In a conflict state, the literal $u$ of Theorem P8.10.21 is a unique implication point, and it is the last one on $\tau$: no literal of $\tau$ after $u$ is a unique implication point.

Node: none · Lean: not yet stated

The idea is to follow the set $S$ of true literals whose complements make up the current clause. It is a cut of the graph, so each resolution step moves the cut backwards, and the loop stops at the first moment at which the cut has one vertex at level $d$. That vertex is passed by every path. A vertex after it was removed from the cut at some moment, and at that moment the rest of the cut gave a way around it.

*Proof.* For a clause $C$ of the run let $S(C) = \{\bar q : q \in C\}$, a set of literals of $\tau$. Let $C_0, C_1, \dots, C_s$ be the clauses of the run, $S_i = S(C_i)$, and let $w_i$ be the literal removed at step $i + 1$, that is, the complement of the chosen $q$. A step replaces $S_i$ by $S_{i+1} = (S_i \setminus \{w_i\}) \cup N(w_i)$, because the complements of the literals of $R \setminus \{w_i\}$ are exactly the in-neighbours of $w_i$. Also $S_0 = N(\kappa)$. By the proof of Theorem P8.10.21, each $w_i$ is propagated and has level $d$.

(a) *Every path from $\delta$ to $\kappa$ meets $S_i$ for each $i$.* For $i = 0$ the vertex before $\kappa$ on the path is in $N(\kappa)$. Suppose that the path meets $S_i$. If it meets $S_i \setminus \{w_i\}$, it meets $S_{i+1}$. Otherwise it meets $S_i$ only in $w_i$, which is not the first vertex $\delta$ of the path, so the vertex before $w_i$ lies in $N(w_i) \subseteq S_{i+1}$. At the end, $S_s$ has the single member $u$ at level $d$ and its other members have level less than $d$. Every vertex of a path from $\delta$ has level $d$, because arcs go forward on $\tau$ and $\delta$ is the first literal of level $d$. So the member of $S_s$ on the path is $u$, and $u$ is a unique implication point.

(b) Let $W_i = \{w_0, \dots, w_{i-1}\}$. First, $w_i$ is the latest member of $S_i$, and all members of $S_{i+1}$ stand before $w_i$, so the $w_i$ move strictly backward and are distinct. Second, *each member $m$ of $S_i$ has a path to $\kappa$ whose vertices after $m$ lie in $W_i \cup \{\kappa\}$.* For $i = 0$ the arc $m \to \kappa$ is such a path. If it holds for $S_i$, then the members of $S_i \setminus \{w_i\}$ keep their paths, and a new member $r \in N(w_i)$ has the path $r \to w_i$ followed by the path of $w_i$, whose vertices lie in $W_i \cup \{\kappa\} \subseteq W_{i+1} \cup \{\kappa\}$.

Now let $v$ be a literal after $u$ on $\tau$, so $v$ has level $d$. Suppose that some path from $\delta$ to $\kappa$ passes through $v$, say $v = v_0 \to v_1 \to \dots \to v_r \to \kappa$. Then $v_r \in N(\kappa) = S_0$. If $v_{j+1}$ was a member of some $S_i$ and was removed, say $v_{j+1} = w_{i'}$, then $v_j \in N(w_{i'}) \subseteq S_{i'+1}$. A literal that is a member of some $S_i$ and is never removed stays in $S_s$; the literals $v_j$ stand after $u$ and have level $d$, so none of them is $u$ and none stays in $S_s$. So by backward induction each $v_j$ was a member and was removed; in particular $v = w_i$ for some $i$.

At step $i$ the set $S_i$ has at least two members of level $d$, so it has a member $m \ne v$ of level $d$, and $m$ stands before $v$. By the Lemma on reachability there is a path from $\delta$ to $m$, and every vertex of it stands at or before $m$, so none is $v$. By the second fact of (b) there is a path from $m$ to $\kappa$ with all its vertices after $m$ in $W_i \cup \{\kappa\}$, and $v = w_i \notin W_i$. Joined, the two give a walk from $\delta$ to $\kappa$ that avoids $v$, and a walk contains a path. So $v$ is not a unique implication point. If no path from $\delta$ to $\kappa$ passes through $v$ at all, $v$ is not a point either, since such a path exists by the Lemma. $\square$

**Example P8.10.28 (the point found for $F$).** For the first conflict the loop stopped at the literal $4$, which is the later of the two points $3$ and $4$. The literals of level 3 after $4$ are $5$, $6$ and $7$, and the arcs that reach them from outside level 3 are $1 \to 5$ and $9 \to 7$. So the clause $(\bar 1 \vee \bar 4 \vee \bar 9)$ names the point $4$ together with the two lower literals that feed the part of the graph between $4$ and $\kappa$: once $1$, $4$ and $9$ are true, the conflict follows without any other help.

### Examples

**Example P8.10.29 (a unit clause from a decision).** In the conflict state of $H$ above, $C_0 = (\bar 5 \vee \bar 6)$ has two literals of level 4. The latest complement is $6$ with the reason $(\bar 4 \vee 6)$, which gives $(\bar 4 \vee \bar 5)$, and the latest complement is now $5$ with the reason $(\bar 4 \vee 5)$, which gives $(\bar 4)$. The learned clause is the unit clause $(\bar 4)$, the unique implication point is the decision itself, and $b = 0$. The solver jumps back to level 0, past the levels $1, 2, 3$ that had nothing to do with the conflict, and sets $4$ false there for good.

**Example P8.10.30 (the clause of the decisions).** Another clause that a conflict state entails is the clause of the decisions. By the lemma on what the trail implies with $\lambda(t) = d$, the decisions of all levels together entail every literal of $\tau$, and $C_0$ is falsified by these literals, so the decisions are jointly inconsistent with $F$, and $F \models (\bar\delta_1 \vee \dots \vee \bar\delta_d)$. For $H$ this is $(\bar 1 \vee \bar 2 \vee \bar 3 \vee \bar 4)$, which says much less than $(\bar 4)$: it is unit only at level 3, while $(\bar 4)$ sends the solver back to level 0. For $F$ it is $(\bar 1 \vee \bar 2 \vee \bar 3)$, and here both clauses send the solver back to level 2, but they force different literals there. The clause of the decisions forces $\bar 3$, the negation of the last guess, which is all that plain backtracking would do; the learned clause forces $\bar 4$, a literal that no decision mentioned and that also rules out every later attempt to make $4$ true while $1$ and $9$ hold.

**Example P8.10.31 (why the loop must not stop earlier).** The clause $C_0 = (\bar 6 \vee \bar 7)$ of the first conflict of $F$ is falsified and entailed, but it is a clause of $F$ already, and at level 2 both its literals are unassigned, so it tells the solver nothing there. The same holds after one step for $(\bar 5 \vee \bar 6 \vee \bar 9)$ and after two for $(\bar 4 \vee \bar 5 \vee \bar 9)$: each has two literals of level 3, so neither is unit at any lower level. The loop continues until the clause has a single literal of the last level, which is exactly when the clause says something at a lower level.

### Exercises

Exercise 1 runs the loop on a small conflict and Exercise 2 shows that closure forces at least one step. Exercises 3 and 4 show what else the loop can produce: a clause made of decisions only, and a shorter clause by dropping redundant literals. Exercise 5 shows why closure is a hypothesis of the theorem, Exercise 6 says how far the solver may jump back, and Exercise 7 compares the learned clause with the clause of the decisions.

1. [10] Let $G$ have the clauses $(\bar 1 \vee 3)$, $(\bar 2 \vee \bar 3 \vee 4)$, $(\bar 4 \vee 5)$, $(\bar 4 \vee 6)$, $(\bar 5 \vee \bar 6 \vee 7)$ and $(\bar 3 \vee \bar 6 \vee \bar 7)$. Decide $1$ at level 1 and $2$ at level 2, and propagate in the order of the clauses until the last clause is falsified. Give the trail with levels and reasons, run the loop, and give the learned clause, the literal $u$ and the level $b$.
2. [M15] Show that the loop of Analyze performs at least one step on every conflict state, so that the learned clause is never the conflict clause itself. Then give two conflict states with $m = 3$, one in which the loop performs exactly one step and one in which it performs exactly two.
3. [M20] Continue the loop after it has stopped, resolving each time on the literal of $C$ whose complement is latest on $\tau$, until every literal of $C$ is the complement of a decision. Show that this happens, that the result is entailed by $F$, and carry it out for the first conflict of $F$.
4. [M22] Let $C$ be the clause returned by Analyze, let $l \in C$ with $l \ne \bar u$, and suppose that $\bar l$ is propagated with a reason $R$ such that $R \setminus \{\bar l\} \subseteq C$. Show that $C \setminus \{l\}$ is entailed by $F$, falsified, and unit under $A_{\tau \le b}$ with the same unit literal. Give a conflict state in which this removes a literal.
5. [M20] Give a trail for a formula that satisfies all conditions of a conflict state except closure up to level $d - 1$, in which the loop of Analyze returns a clause with no literal of level $d$, and show which part of Theorem P8.10.21 fails.
6. [M25] Let $(C, b)$ be the result of Analyze at current level $d$. Show that $C$ is unit under $A_{\tau \le c}$ for each $c$ with $b \le c \le d - 1$, and that it is not unit under $A_{\tau \le c}$ for $0 \le c < b$. Which level should the solver choose, and why does a jump to a level $c > b$ spoil the closure that the loop of Section 10.2 keeps?
7. [M25] Give a conflict state with $d = 2$ in which the learned clause has four literals while the clause $(\bar\delta_1 \vee \bar\delta_2)$ of the decisions has two.

### Lean

Mathlib has a checker for LRAT proofs in `Mathlib/Tactic/Sat/FromLRAT.lean`, with the types `Sat.Literal`, `Sat.Clause` and `Sat.Fmla` and the satisfaction relation `Sat.Valuation.satisfies_fmla`; Section 10.4 says what the checker does. It is a tool that checks given proofs, not a theorem about solvers, and neither Mathlib nor the project has a trail, an implication graph, resolution as a rule or conflict analysis, so the theorems of this section are not yet stated in Lean.

### Notes and history

The learning of a clause from a conflict and the jump over several levels at once entered practice with the solver GRASP of Marques-Silva and Sakallah in 1996, and the use of the first unique implication point as the stopping rule became standard after the solver Chaff of 2001. TAOCP Section 7.2.2.2 gives the method with the data structures of a program. The handbook of satisfiability, `BHvMW21`, has a chapter on conflict-driven solvers with the history and the refinements that this section leaves out, among them the minimisation of the learned clause that Exercise 4 begins.
