---
title: Unit propagation and the easy classes
follows: "7.2.2.2"
sources: [BHvMW21, Knu23, BoMu08]
reads_with: [BHvMW21:complete-algorithms]
requires: [P1, P8.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Unit propagation and the easy classes

### Statement

A search for a model spends most of its time on moves that were never a choice. If a clause has one literal left, that literal must be true; if a literal occurs only with one sign, setting it true costs nothing. Such moves never lose a model, and for two natural classes of formulas, the Horn formulas and the formulas with clauses of width at most $2$, they are nearly the whole story: forced moves and one more simple device decide them in linear time.

Everything rests on the operation of fixing a literal and simplifying.

**Definition P8.9.43 (restriction).** Let $F$ be a formula and $\ell$ a literal. The *restriction* $F|\ell$ is the formula obtained from $F$ by deleting each clause that contains $\ell$ and deleting $\bar\ell$ from each remaining clause that contains it. For a set $S=\{\ell_1,\dots,\ell_k\}$ of literals that contains no complementary pair, $F|S$ is the result of restricting by $\ell_1,\dots,\ell_k$ in turn; the order does not matter.

Node: none · Lean: not yet stated

The restriction describes what is left to decide when $\ell$ has been made true. A clause that contains $\ell$ is satisfied and drops out, and a clause that contains $\bar\ell$ must be satisfied by its other literals. If $\bar\ell$ was the only literal of a clause, the clause becomes $\square$: setting $\ell$ true was a mistake.

**Example P8.9.44.** Let $F=\{x_1\lor x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_2\lor x_4,\ x_3\lor x_4\}$. Then $F|x_1=\{x_3,\ \bar x_2\lor x_4,\ x_3\lor x_4\}$, since the first clause is deleted, and $\bar x_1$ is deleted from the others. The formula $F|\bar x_1$ is $\{x_2,\ x_3\lor x_4\}$.

**Example P8.9.45.** For $F=\{x_1,\ \bar x_1\lor x_2,\ \bar x_2\}$ one has $F|x_1=\{x_2,\ \bar x_2\}$ and $F|\{x_1,x_2\}=\{\square\}$, and $F|\bar x_1=\{\square,\ \bar x_2\}$.

The two properties that the restriction needs are that it forgets nothing and that it invents nothing.

**Lemma P8.9.46 (restriction).** Let $\ell$ be a literal. An assignment $\alpha$ with $\alpha(\ell)=1$ satisfies $F$ if and only if it satisfies $F|\ell$. Hence $F$ has a model in which $\ell$ is true if and only if $F|\ell$ is satisfiable, and $F|\ell$ does not contain the variable of $\ell$.

Node: none · Lean: not yet stated

*Proof.* Let $\alpha(\ell)=1$ and take a clause $C$ of $F$. If $\ell\in C$, then $\alpha$ satisfies $C$, and $C$ has no counterpart in $F|\ell$. Otherwise $C|\ell=C\setminus\{\bar\ell\}$, and $\alpha$ satisfies $C$ if and only if it satisfies $C\setminus\{\bar\ell\}$, because $\bar\ell$ is false. So the clauses of $F$ and of $F|\ell$ correspond, and $\alpha$ satisfies one set if and only if it satisfies the other. For the second claim: a model of $F|\ell$ may be changed at the variable of $\ell$ without affecting $F|\ell$, since it does not contain that variable, so it can be made to give $\ell$ the value $1$. $\square$

**Example P8.9.47.** For the formula $F$ of the first example, the assignment $(x_1,\dots,x_4)=(1,0,1,0)$ satisfies $F$ and $F|x_1$, while $(1,1,0,0)$ falsifies the clause $\bar x_1\lor x_3$ of $F$ and the clause $x_3$ of $F|x_1$.

**Example P8.9.48.** The formula $F|x_1$ in the first example does not contain $x_1$, so an assignment of the three remaining variables is enough: $x_3=1$ satisfies the first and last clause, and $x_2=0$ the second. Then $x_1=1,x_2=0,x_3=1$ satisfies $F$ with any $x_4$.

A clause with one literal is the case of a forced move.

**Definition P8.9.49 (unit clause and unit propagation).** A *unit clause* is a clause of width $1$. *Unit propagation* on $F$ repeats the following step: if the current formula contains $\square$, stop with a *conflict*; otherwise, if it contains a unit clause $\{\ell\}$, replace it by its restriction by $\ell$ and record $\ell$; otherwise stop. The *outcome* is the conflict, or the set $S$ of recorded literals together with the final formula $F|S$, which has neither a unit clause nor $\square$.

Node: none · Lean: not yet stated

**Example P8.9.50.** Let $F$ consist of $x_1$, $\bar x_7$, $\bar x_1\lor x_2$, $\bar x_2\lor x_3\lor x_4$, $\bar x_2\lor\bar x_3$, $\bar x_4\lor x_5\lor x_6$, $\bar x_4\lor\bar x_5\lor x_7$, $x_3\lor x_6\lor x_8$, $x_8\lor x_9$, $\bar x_8\lor\bar x_9$. The recorded literals are $x_1$ and $\bar x_7$ at the start, then $x_2$ from $\bar x_1\lor x_2$, then $\bar x_3$ from $\bar x_2\lor\bar x_3$, then $x_4$ from $\bar x_2\lor x_3\lor x_4$ that became $x_3\lor x_4$ and then $x_4$, then $\bar x_5$ from $\bar x_4\lor\bar x_5\lor x_7$ that became $\bar x_5$ once $x_4$ was true and $\bar x_7$, and finally $x_6$ from $\bar x_4\lor x_5\lor x_6$ that became $x_6$. The last clause containing $x_6$, namely $x_3\lor x_6\lor x_8$, is satisfied, so $F|S=\{x_8\lor x_9,\ \bar x_8\lor\bar x_9\}$, which has no unit clause, and the outcome has seven recorded literals.

**Example P8.9.51.** On $F=\{x_1,\ \bar x_1\lor x_2,\ \bar x_2\}$ the propagation records $x_1$ and then $x_2$ and ends in a conflict.

Two questions arise at once: is it safe, and does the order of the unit clauses matter? Safety is the first lemma, and the order is the more interesting fact.

**Theorem P8.9.52 (the unit rule).** If $\{\ell\}\in F$, then $F$ is satisfiable if and only if $F|\ell$ is satisfiable. Hence unit propagation preserves satisfiability: $F$ is unsatisfiable if the outcome is a conflict, and otherwise $F$ and $F|S$ are both satisfiable or both unsatisfiable, where each model of $F|S$ extends by $S$ to a model of $F$.

Node: none · Lean: not yet stated

*Proof.* A model of $F$ satisfies the clause $\{\ell\}$, so $\ell$ is true in it, and the restriction lemma gives a model of $F|\ell$. Conversely the lemma turns a model of $F|\ell$ into one of $F$ with $\ell$ true. Apply this to each step of the propagation. A conflict ends with a formula that has the clause $\square$ and so is unsatisfiable, and by the equivalence at each step so is $F$. $\square$

**Theorem P8.9.53 (confluence of unit propagation).** Any two runs of unit propagation on $F$ either both end in a conflict or both end with the same set $S$ of literals and the same formula $F|S$.

Node: none · Lean: not yet stated

The order in which unit clauses are taken is a free choice in a program, so the theorem shows that it is only a choice of speed. The proof compares one run with the final state of the other, and the one fact that makes this possible is that a final state has no unit clause and no empty clause.

*Proof.* Let run 1 record $\ell_1,\dots,\ell_k$, ending with or without a conflict, and let run 2 end without a conflict at the set $S'$, so that $F|S'$ has no unit clause and no $\square$. Claim: each $\ell_i$ belongs to $S'$. Suppose that $\ell_1,\dots,\ell_{i-1}\in S'$. At the $i$th step of run 1 the clause $\{\ell_i\}$ is present in $F|\{\ell_1,\dots,\ell_{i-1}\}$, so $F$ has a clause $C$ that contains $\ell_i$, and all of whose other literals have their complements among $\ell_1,\dots,\ell_{i-1}$, hence in $S'$. Suppose that $\ell_i\notin S'$. No other literal of $C$ is in $S'$ either, since the complements are, and $S'$ has no complementary pair. If the variable of $\ell_i$ is not in $S'$, then $C|S'=\{\ell_i\}$, a unit clause; if $\bar\ell_i\in S'$, then $C|S'=\square$. Both are excluded, so $\ell_i\in S'$.

Now suppose that run 1 ends in a conflict. Then the formula $F|\{\ell_1,\dots,\ell_k\}$ contains $\square$, so $F$ has a clause all of whose literals have their complements among $\ell_1,\dots,\ell_k$, hence in $S'$. That clause becomes $\square$ in $F|S'$, which is excluded. So run 1 does not conflict. By symmetry a conflict in run 2 forces one in run 1, and the runs either both conflict or neither does. If neither does, the claim gives $S\subseteq S'$ for the two sets of recorded literals and by symmetry $S'\subseteq S$, so $S=S'$ and $F|S=F|S'$. $\square$

**Example P8.9.54.** In the first example, run in the other order: the two unit clauses $x_1$ and $\bar x_7$ may be taken in either order, and each later step is forced by the earlier ones; the run records the same seven literals $x_1,\bar x_7,x_2,\bar x_3,x_4,\bar x_5,x_6$ and ends with the same two clauses.

**Example P8.9.55.** Take $F=\{x_1,\ \bar x_1\lor x_2,\ x_3,\ \bar x_3\lor\bar x_2\}$. Taking $x_1$ and then $x_2$ first, the clause $\bar x_3\lor\bar x_2$ becomes $\bar x_3$, and the unit clauses $x_3$ and $\bar x_3$ together give $\square$. Taking $x_3$ first gives the clause $\bar x_2$ and the same conflict after $x_1$. Both runs conflict.

Unit propagation on the encodings of Section 9.1 is stronger than the formulas suggest. In the sequential encoding of at most one of $x_1,\dots,x_4$, setting $x_2=1$ forces $s_2=1$, then $s_3=1$, then $x_3=0$ and $x_4=0$ by the clauses $\bar x_3\lor\bar s_2$ and $\bar x_4\lor\bar s_3$, and $s_1=0$ by $\bar x_2\lor\bar s_1$, then $x_1=0$ by $\bar x_1\lor s_1$. So one true variable makes all the others false by unit propagation alone, as in the pairwise encoding, and with fewer clauses.

**Definition P8.9.56 (pure literal).** A literal $\ell$ is *pure* in $F$ if $\ell$ occurs in $F$ and $\bar\ell$ does not.

Node: none · Lean: not yet stated

**Example P8.9.57.** In $\{x_1\lor x_2,\ \bar x_2\lor x_3,\ x_2\lor\bar x_3\}$ the literal $x_1$ is pure, while $x_2$ and $x_3$ occur with both signs.

**Example P8.9.58.** In $\{x_1\lor\bar x_2,\ \bar x_1\lor\bar x_2\}$ the literal $\bar x_2$ is pure and $x_1$ is not.

**Theorem P8.9.59 (the pure literal rule).** If $\ell$ is pure in $F$, then $F|\ell$ is the set of clauses of $F$ that do not contain $\ell$, and $F$ is satisfiable if and only if $F|\ell$ is.

Node: none · Lean: not yet stated

*Proof.* No clause contains $\bar\ell$, so the restriction only deletes the clauses that contain $\ell$. If $F$ has a model, then so does the subset $F|\ell\subseteq F$. If $F|\ell$ has a model $\alpha$, change it so that $\ell$ is true. This keeps $F|\ell$ satisfied, since it does not contain the variable of $\ell$, and it satisfies every clause that contains $\ell$, so the result is a model of $F$. $\square$

**Example P8.9.60.** In the first of these examples $x_1$ is pure, and $F|x_1=\{\bar x_2\lor x_3,\ x_2\lor\bar x_3\}$. The remaining formula is satisfiable by $x_2=x_3=0$, so $F$ is, by $x_1=1,x_2=x_3=0$.

**Example P8.9.61.** A pure literal can appear once a clause has gone. In $\{x_1\lor x_2,\ \bar x_2\lor x_3,\ \bar x_3\lor x_4\}$ the literal $x_1$ is pure, and in $F|x_1=\{\bar x_2\lor x_3,\ \bar x_3\lor x_4\}$ the literal $\bar x_2$ is pure, and then $x_4$ in what is left of $\{\bar x_3\lor x_4\}$, which leaves the empty formula.

A weaker form of forced move is a lookahead: try a literal, propagate, and see what happens.

**Definition P8.9.62 (failed literal).** A literal $\ell$ is *failed* for $F$ if unit propagation on $F\cup\{\{\ell\}\}$ ends in a conflict.

Node: none · Lean: not yet stated

**Example P8.9.63.** For $F=\{\bar x_1\lor x_2,\ \bar x_1\lor\bar x_2,\ x_1\lor x_3,\ \bar x_3\lor x_4,\ \bar x_4\lor x_5\lor x_6\}$ the literal $x_1$ is failed: adding $\{x_1\}$ forces $x_2$ by the first clause and then $\bar x_2$ is a unit clause as well, and $\square$ appears. The formula has no unit clause, so unit propagation on $F$ alone does nothing.

**Example P8.9.64.** The literal $\bar x_1$ is not failed for $F$: adding $\{\bar x_1\}$ gives the unit $x_3$, then $x_4$, and then the clause $x_5\lor x_6$ remains, with no conflict.

**Theorem P8.9.65 (the failed literal rule).** If $\ell$ is failed for $F$, then $F\models\bar\ell$, and $F$ is satisfiable if and only if $F|\bar\ell$ is.

Node: none · Lean: not yet stated

*Proof.* By the unit rule the formula $F\cup\{\{\ell\}\}$ is unsatisfiable, since its propagation ends in a conflict. So no model of $F$ makes $\ell$ true, that is, $F\models\bar\ell$. Each model of $F$ then satisfies $\{\bar\ell\}$, so $F$ is satisfiable if and only if $F\cup\{\{\bar\ell\}\}$ is, and by the unit rule that holds if and only if $F|\bar\ell$ is satisfiable. $\square$

**Example P8.9.66.** For the formula of the previous example the theorem gives $F\models\bar x_1$, and $F|\bar x_1=\{x_3,\ \bar x_3\lor x_4,\ \bar x_4\lor x_5\lor x_6\}$. Propagation records $x_3$ and $x_4$ and leaves $\{x_5\lor x_6\}$, which is satisfiable, so $F$ is satisfiable.

**Example P8.9.67.** For $F=\{x_1\lor x_2,\ \bar x_1\lor x_3,\ \bar x_2\lor x_3\}$ the literal $\bar x_3$ is failed: it forces $\bar x_1$ and $\bar x_2$ and then the first clause is $\square$. So $F\models x_3$.

Forced moves alone decide two classes of formulas.

**Definition P8.9.68 (Horn formula).** A clause is a *Horn clause* if it contains at most one positive literal. A formula is a *Horn formula* if all its clauses are Horn clauses. In a Horn clause with a positive literal $p$ the variable $p$ is the *head* and the variables of the negative literals are the *body*; a Horn clause with no positive literal is *headless*.

Node: none · Lean: not yet stated

**Example P8.9.69.** The clause $\bar x_1\lor\bar x_2\lor x_3$ is a Horn clause with the head $x_3$ and the body $\{x_1,x_2\}$, and it reads as the implication $x_1\land x_2\to x_3$. A unit clause $\{x_4\}$ is a Horn clause with an empty body, a fact.

**Example P8.9.70.** The clause $x_1\lor x_2$ is not a Horn clause, and the clause $\bar x_1\lor\bar x_2$ is headless.

A Horn formula is a set of rules and facts, and the natural way to use it is by forward chaining: start from the facts, fire every rule whose body is complete, and see what is produced.

```text
HornSat(F):                                -- F a Horn formula
  T := empty set of variables; Q := empty queue
  for each clause C: count[C] := number of variables in the body of C
  for each clause C with count[C] = 0:
    if C is headless: return UNSAT
    put the head of C at the end of Q
  while Q is not empty
    p := remove the front of Q
    if p is not in T:
      T := T plus {p}
      for each clause C that has p in its body:
        count[C] := count[C] - 1
        if count[C] = 0:
          if C is headless: return UNSAT
          put the head of C at the end of Q
  return SAT with the model that makes the variables of T true and all others false
```

**Theorem P8.9.71 (Horn formulas).** The algorithm `HornSat` stops after $O(\|F\|)$ steps, where $\|F\|$ is the total width of the clauses. It returns UNSAT if and only if $F$ is unsatisfiable. If it returns SAT, then $T$ is contained in the set of true variables of every model of $F$, and the assignment that makes exactly the variables of $T$ true is a model of $F$, the least model.

Node: none · Lean: not yet stated

The counters make the algorithm linear, as in the algorithm for the topological order of Section 3.2: a clause is looked at only when one of its body variables becomes true, which happens once per variable. The correctness has two halves, that everything in $T$ is forced and that nothing else needs to be.

*Proof.* Each variable enters $T$ at most once, and when it does, the loop over the clauses with that variable in the body visits each such occurrence once. So the total number of steps is at most proportional to the sum of the widths. Claim 1: each variable put in $Q$ is true in every model of $F$. A head $p$ is put in $Q$ when $\mathrm{count}[C]=0$, that is, when every body variable of $C$ is in $T$, which are true in every model by induction (a clause with an empty body puts its head in $Q$ at once, and a unit clause is true in every model). Then $C$ forces $p$. So if UNSAT is returned, a headless clause has its whole body true in every model, and no model exists. Claim 2: if SAT is returned, then the assignment $\alpha_T$ that makes exactly the variables of $T$ true is a model. Take a clause $C$. If some body variable is not in $T$, then $\alpha_T$ satisfies the negative literal of that variable. Otherwise all body variables are in $T$, so $\mathrm{count}[C]$ reached $0$; $C$ has a head, since otherwise UNSAT would have been returned, and the head was put in $Q$ and ended up in $T$ (the queue is empty at the end), so $\alpha_T$ satisfies the head. By Claim 1 every model makes the variables of $T$ true, so $\alpha_T$ is the least model. $\square$

**Example P8.9.72.** Let $F$ consist of $x_1$, $\bar x_1\lor x_2$, $\bar x_2\lor x_3$, $\bar x_1\lor\bar x_3\lor x_4$, $\bar x_5\lor x_6$, $\bar x_4\lor\bar x_6$. All are Horn clauses. The counters start at $0,1,1,2,1,2$. The clause $x_1$ puts $x_1$ in $Q$. Taking $x_1$ lowers the counters of the second and fourth clauses to $0$ and $1$, and $x_2$ is queued. Taking $x_2$ lowers the third counter, and $x_3$ is queued. Taking $x_3$ lowers the fourth counter to $0$ and queues $x_4$. Taking $x_4$ lowers the last counter to $1$. So $T=\{x_1,x_2,x_3,x_4\}$ and $F$ is satisfiable, with the least model $(1,1,1,1,0,0)$.

**Example P8.9.73.** Add the clause $\bar x_4\lor x_5$ to $F$. Now taking $x_4$ queues $x_5$, then $x_5$ queues $x_6$, taking $x_6$ lowers the counter of the headless clause $\bar x_4\lor\bar x_6$ to $0$, and the algorithm returns UNSAT. Indeed $x_1,\dots,x_6$ are forced true in every model and the headless clause fails.

The second class has clauses of width at most $2$. A clause $a\lor b$ says that if $a$ is false then $b$ is true and if $b$ is false then $a$ is true, so each clause is a pair of implications, and chains of implications are paths in a digraph.

**Definition P8.9.74 (implication digraph).** Let $F$ be a formula whose clauses have width $1$ or $2$ and are not tautologies. Its *implication digraph* has the $2n$ literals as vertices. For each clause $a\lor b$ it has the arcs $\bar a\to b$ and $\bar b\to a$, and for each unit clause $\{a\}$ the arc $\bar a\to a$.

Node: none · Lean: not yet stated

**Example P8.9.75.** For $F=\{\bar x_3\lor x_1,\ \bar x_3\lor x_4,\ \bar x_1\lor x_2,\ x_1\lor x_4,\ x_3\lor x_4\}$ the arcs are $x_3\to x_1$, $\bar x_1\to\bar x_3$; $x_3\to x_4$, $\bar x_4\to\bar x_3$; $x_1\to x_2$, $\bar x_2\to\bar x_1$; $\bar x_1\to x_4$, $\bar x_4\to x_1$; $\bar x_3\to x_4$, $\bar x_4\to x_3$. Ten arcs on eight vertices.

**Example P8.9.76.** For $\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ the arcs include $\bar x_1\to x_2\to x_1$ and $x_1\to x_3\to\bar x_1$, so $x_1$ and $\bar x_1$ lie on a common directed cycle.

The digraph has a symmetry that the proof needs: an arc $u\to v$ is present if and only if the arc $\bar v\to\bar u$ is, because both come from the same clause.

**Theorem P8.9.77 (two-satisfiability).** A formula $F$ with clauses of width at most $2$ is satisfiable if and only if no variable $x$ has $x$ and $\bar x$ in the same strong component of its implication digraph. Hence satisfiability of such formulas is decided in time linear in the size of $F$.

Node: none · Lean: not yet stated

*Proof.* Let $\alpha$ be a model. Each arc $u\to v$ comes from a clause $\bar u\lor v$, so if $u$ is true under $\alpha$ then $v$ is true; along a directed path, truth passes forward. Suppose that $x$ and $\bar x$ are on a common cycle. If $\alpha(x)=1$, a path from $x$ to $\bar x$ makes $\bar x$ true, which is absurd; if $\alpha(x)=0$, then $\bar x$ is true and a path from $\bar x$ to $x$ makes $x$ true. Hence no such variable exists. Conversely, suppose that no variable has $x$ and $\bar x$ in one strong component. The condensation of the digraph is acyclic (Theorem P8.3.16), so it has a topological order (Theorem P8.3.38). Write $c(u)$ for the component of $u$ and say that $c(u)<c(v)$ when $c(u)$ comes before $c(v)$ in this order. Define $\alpha(x)=1$ if $c(\bar x)<c(x)$ and $\alpha(x)=0$ if $c(x)<c(\bar x)$; one of these holds because the two components differ. For a literal $a$ this says that $\alpha(a)=1$ if and only if $c(\bar a)<c(a)$. The arc $u\to v$ gives $c(u)\le c(v)$. To see that $\alpha$ satisfies every clause $a\lor b$ suppose that it does not: $\alpha(a)=\alpha(b)=0$, that is $c(a)<c(\bar a)$ and $c(b)<c(\bar b)$. The clause gives the arcs $\bar a\to b$ and $\bar b\to a$, so $c(\bar a)\le c(b)$ and $c(\bar b)\le c(a)$. Together $c(a)<c(\bar a)\le c(b)<c(\bar b)\le c(a)$, which is absurd. (For a unit clause $\{a\}$, take $b=a$.) The strong components of a digraph can be found in time linear in its size, and the digraph has $2n$ vertices and at most $2m$ arcs. $\square$

**Example P8.9.78.** Take $F=\{\bar x_3\lor x_1,\ \bar x_3\lor x_4,\ \bar x_1\lor x_2,\ x_1\lor x_4,\ x_3\lor x_4\}$, the formula of the example above. The ten arcs form an acyclic digraph, so all eight components are single vertices. One topological order is $\bar x_2,\bar x_4,\bar x_1,x_3,\bar x_3,x_1,x_4,x_2$, and the rule gives $x_1=1$ (since $\bar x_1$ comes earlier), $x_2=1$, $x_3=0$ (since $x_3$ comes before $\bar x_3$) and $x_4=1$. The assignment $(1,1,0,1)$ satisfies the five clauses.

**Example P8.9.79.** The unsatisfiable formula $\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ has $x_1$ and $\bar x_1$ in one strong component, by the cycle in the previous example, and the theorem says that it is unsatisfiable.

### Proof

The proof of the theorem on two-satisfiability uses a global construction, but there is also a local method that is closer to the search procedure of Section 9.4. Pick a literal $\ell$ and propagate. If a conflict arises, then $\ell$ is failed and $\bar\ell$ is forced. If no conflict arises, commit to the propagated literals, and nothing is lost.

**Theorem P8.9.80 (commit rule for $2$-clauses).** Let $F$ have clauses of width at most $2$, and let unit propagation on $F\cup\{\{\ell\}\}$ end without a conflict, with the set $S$ of recorded literals and the final formula $G=(F\cup\{\{\ell\}\})|S$. Then $G\subseteq F$ and $F$ is satisfiable if and only if $G$ is.

Node: none · Lean: not yet stated

The whole point is that a clause of width $2$ with one literal made false is a unit clause, so propagation cannot leave it behind half used.

*Proof.* Take a clause $C$ of $F$ that contains a variable of $S$, and suppose that no literal of $C$ is in $S$. Then $C$ contains the complement $\bar a$ of some $a\in S$. If $C=\{\bar a\}$, then $C|S=\square$. If $C=\{\bar a,b\}$, then $b\notin S$ by assumption, so $C|S=\square$ when $\bar b\in S$ and $C|S=\{b\}$ otherwise. Both are impossible, because the final formula of a propagation without conflict has neither $\square$ nor a unit clause. Hence each clause of $F$ that contains a variable of $S$ contains a literal of $S$ and is deleted, and so is the added clause $\{\ell\}$, since $\ell\in S$. So $G$ consists of the clauses of $F$ that contain no variable of $S$, which gives $G\subseteq F$. If $F$ is satisfiable, so is its subset $G$. If $G$ is satisfiable, then a model of $G$ together with the literals of $S$ satisfies $F$, because the clauses touched by $S$ are satisfied by $S$ and the others are in $G$. $\square$

**Example P8.9.81.** Take $F=\{x_1\lor x_2,\ \bar x_1\lor x_3,\ \bar x_2\lor x_4,\ x_5\lor\bar x_6\}$ and $\ell=x_1$. Propagation records $x_1$ and then $x_3$, with no conflict, and the clauses $x_1\lor x_2$ and $\bar x_1\lor x_3$ go. The rest is $\{\bar x_2\lor x_4,\ x_5\lor\bar x_6\}$, a subset of $F$. No clause touched by $S$ remains, so the choice of $x_1$ can be kept and nothing needs to be undone.

For the formulas of width $3$ this fails: the clause $\bar x_1\lor x_2\lor x_3$ becomes $x_2\lor x_3$ when $x_1$ is true, which is a new clause and a restriction on the other variables. That is why satisfiability of $3$-clauses needs a search, and why a branch that is wrong must be undone.

### Examples

The formula $\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ has no unit clause and no pure literal, since each variable occurs with both signs, so neither rule of this section applies at the start. Yet both $x_1$ and $\bar x_1$ are failed literals, since $x_1$ forces $x_3$ and $\bar x_3$, and $\bar x_1$ forces $x_2$ and $\bar x_2$, so the formula is unsatisfiable. For clauses of width $3$ the problem is NP-complete (Cook, 1971), and a program must in general choose a literal that is not forced. The next section is about how to make that choice and how to undo it.

### Exercises

Exercises 1 to 3 run the rules on small formulas by hand. Exercises 4, 5 and 7 concern Horn formulas, and Exercise 5 shows that unit propagation alone decides them. Exercise 6 ties the failed literals of a formula of width $2$ to the paths of its implication digraph, and Exercises 8 and 9 test the commit rule.

1. [10] Run unit propagation on $\{x_1,\ \bar x_1\lor x_2,\ \bar x_2\lor\bar x_3\lor x_4,\ x_3,\ \bar x_4\lor x_5,\ x_5\lor x_6\}$ and give the recorded literals and the final formula.
2. [M15] Apply the pure literal rule as often as possible to $\{x_1\lor x_2,\ \bar x_2\lor x_3,\ \bar x_3\lor x_4,\ x_1\lor\bar x_4\}$ and say what the rule decides.
3. [M20] Find a formula with no unit clause and no pure literal in which a failed literal exists, and a formula with no unit clause, no pure literal and no failed literal.
4. [M20] Run `HornSat` on $\{x_1,\ x_2,\ \bar x_1\lor\bar x_2\lor x_3,\ \bar x_3\lor x_4,\ \bar x_4\lor\bar x_5\lor x_6,\ \bar x_6\}$ and give $T$ at the end.
5. [M20] Show that a Horn formula with no unit clause and no empty clause is satisfied by the assignment that makes every variable false. Deduce that a Horn formula is unsatisfiable if and only if unit propagation on it ends in a conflict.
6. [M22] Let $F$ have clauses of width exactly $2$. Show that a literal $\ell$ is failed for $F$ if and only if the implication digraph of $F$ has a directed path from $\ell$ to $\bar\ell$. Deduce that $F$ is unsatisfiable if and only if some variable $x$ has both $x$ and $\bar x$ failed.
7. [M20] A formula is *dual Horn* if each clause has at most one negative literal. Show how to decide the satisfiability of a dual Horn formula by `HornSat`.
8. [M30] Let $F$ have clauses of width at most $2$. Give an algorithm that picks a variable $x$, propagates $x$, and on a conflict propagates $\bar x$, and otherwise commits as in the commit rule. Prove that it decides satisfiability and runs in time $O(nm)$ for $n$ variables and $m$ clauses.
9. [M25] Give a formula with clauses of width $3$ and a literal $\ell$ such that unit propagation on $F\cup\{\{\ell\}\}$ ends without a conflict but $F$ is satisfiable and the resulting formula is not. Explain which step of the proof of the commit rule fails.

### Lean

As Section 9.1 explains, Mathlib has no library of clauses outside the implementation of one tactic, so the restriction, the confluence of unit propagation, the pure literal rule, the failed literal rule and the theorems on Horn formulas and on two-satisfiability are not stated in Lean yet. The Horn functions and the quadratic functions themselves, with their closure properties of Section 6.4, are not stated in Lean either.

### Notes and history

The unit rule and the pure literal rule are the two simplifications in the paper of Davis and Putnam (1960). The procedure for Horn clauses that counts the unsatisfied premises is due to Dowling and Gallier (1984), and the linear algorithm for $2$-satisfiability by strong components is due to Aspvall, Plass and Tarjan (1979). The failed literal rule is a one-step lookahead. TAOCP Section 7.2.2.2 treats these rules and the digraph of implications. The closure of the models of a Horn formula under the meet, and of a formula of width $2$ under the majority, are Theorems P8.6.104 and P8.6.107. `BHvMW21` treats the complete algorithms.
