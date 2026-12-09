---
title: Resolution
follows: "7.2.2.2"
sources: [BHvMW21, Knu23]
reads_with: [BHvMW21:complete-algorithms]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Resolution

### Statement

A model is a short proof that a formula is satisfiable: anyone can check it clause by clause. What is the corresponding proof that a formula is unsatisfiable? Listing all $2^n$ assignments is a proof, but a long one. The rule of this section gives a better certificate. It takes two clauses that clash on one variable and produces a clause that must hold whenever both of them do, and a formula is unsatisfiable exactly when repeated use of the rule produces the empty clause. The rule is the basis of the algorithms of Section 9.4 and of the proofs of unsatisfiability in Chapter 10.

From now on a formula has no tautological clause. Deleting tautologies changes no model, as Section 9.1 observed, so this loses nothing.

**Definition P8.9.24 (resolvent).** Let $C$ and $D$ be clauses and $x$ a variable with $x\in C$ and $\bar x\in D$. The *resolvent of $C$ and $D$ on $x$* is the clause $(C\setminus\{x\})\cup(D\setminus\{\bar x\})$. It is *nontautological* if it contains no pair of complementary literals.

Node: none · Lean: not yet stated

**Example P8.9.25.** The clauses $x_1\lor x_2\lor\bar x_3$ and $\bar x_1\lor x_4$ have the resolvent $x_2\lor\bar x_3\lor x_4$ on $x_1$. They have no other resolvent, since $x_1$ is the only variable that occurs in them with opposite signs.

**Example P8.9.26.** The clauses $x_1\lor x_2$ and $\bar x_1\lor\bar x_2$ have the resolvent $x_2\lor\bar x_2$ on $x_1$ and the resolvent $x_1\lor\bar x_1$ on $x_2$; both are tautologies and say nothing. The clauses $x_1$ and $\bar x_1$ have the resolvent $\square$.

The reason for the rule is that a resolvent adds no information that the premises did not already contain.

**Lemma P8.9.27 (soundness of the resolvent).** Let $R$ be the resolvent of $C$ and $D$ on $x$. Each assignment that satisfies $C$ and $D$ satisfies $R$.

Node: none · Lean: not yet stated

*Proof.* Let $\alpha$ satisfy $C$ and $D$. If $\alpha(x)=1$, then $\bar x$ is false, so $\alpha$ satisfies $D$ by a literal other than $\bar x$, and this literal lies in $D\setminus\{\bar x\}\subseteq R$. If $\alpha(x)=0$, then in the same way $C$ is satisfied by a literal of $C\setminus\{x\}\subseteq R$. $\square$

Resolvents of resolvents give a chain of reasoning, and the next definition makes it precise. Two shapes are of interest: a sequence, in which a clause may be used many times, and a tree, in which each clause is used once.

**Definition P8.9.28 (derivation, refutation, tree refutation).** Let $F$ be a formula. A *derivation* of a clause $C$ from $F$ is a sequence of clauses $C_1,\dots,C_s=C$ in which each $C_i$ is either a clause of $F$ (an *initial* entry; an entry whose clause belongs to $F$ always counts as initial) or a nontautological resolvent of two earlier entries (a *resolution step*). A *refutation* of $F$ is a derivation of $\square$ from $F$, and its *size* is the number of its resolution steps. A *tree derivation* is a binary tree whose leaves carry clauses of $F$ and whose other nodes carry the resolvent of the clauses of their two children; its *size* is the number of its leaves, and a *tree refutation* is a tree derivation whose root carries $\square$.

Node: none · Lean: not yet stated

A tree derivation with $L$ leaves has $L-1$ resolution steps, because every inner node has exactly two children. Each tree derivation can be written as a sequence, but a sequence unfolds into a tree only at a possible cost in size, because the tree repeats a clause each time that the sequence uses it again.

**Example P8.9.29.** The formula $F=\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ has the refutation
$$C_1=x_1\lor x_2,\ C_2=x_1\lor\bar x_2,\ C_3=\bar x_1\lor x_3,\ C_4=\bar x_1\lor\bar x_3,\ C_5=x_1\ (C_1,C_2\text{ on }x_2),\ C_6=\bar x_1\ (C_3,C_4\text{ on }x_3),\ C_7=\square\ (C_5,C_6\text{ on }x_1),$$
of size $3$. It is a tree refutation with $4$ leaves.

**Example P8.9.30.** The formula $\{x_1,\ \bar x_1\lor x_2,\ \bar x_2\lor x_3,\ \bar x_3\}$ has the refutation $x_1,\ \bar x_1\lor x_2,\ x_2\ (\text{on }x_1),\ \bar x_2\lor x_3,\ x_3\ (\text{on }x_2),\ \bar x_3,\ \square\ (\text{on }x_3)$. The chain continues in the same way for $n$ variables, with $n$ steps.

The first property that a proof system must have is that it proves only what is true.

**Theorem P8.9.31 (soundness of resolution).** If $C$ has a derivation from $F$, then $F\models C$. In particular, a formula that has a refutation is unsatisfiable.

Node: none · Lean: not yet stated

*Proof.* Let $\alpha$ be a model of $F$. Each initial entry is satisfied by $\alpha$. If the entries before $C_i$ are satisfied by $\alpha$ and $C_i$ is a resolvent of two of them, then $C_i$ is satisfied by $\alpha$ by the lemma. By induction on $i$ every entry is satisfied, and so is $C$. For $C=\square$ no model of $F$ can exist. $\square$

The converse is the real content of the section: a refutation exists for every unsatisfiable formula. The proof deletes one variable at a time, and the deletion is itself a useful operation.

**Theorem P8.9.32 (elimination of a variable).** Let $F$ be a formula and $x$ a variable. Let $F_0$ be the clauses of $F$ that contain neither $x$ nor $\bar x$, let $F_+$ be those that contain $x$, and let $F_-$ be those that contain $\bar x$. Let $R_x(F)$ be the set of all nontautological resolvents on $x$ of a clause of $F_+$ and a clause of $F_-$. Then $F$ and $F'=F_0\cup R_x(F)$ are both satisfiable or both unsatisfiable, and $F'$ does not contain $x$.

Node: none · Lean: not yet stated

The clauses of $F_+$ say "$x$, unless the rest holds", and those of $F_-$ say "not $x$, unless the rest holds". A value for $x$ can fail only if both an $F_+$ clause and an $F_-$ clause have their rest false, and exactly that is excluded by their resolvent. So the proof must show that the resolvents are enough, which is the second half.

*Proof.* Let $\alpha$ be a model of $F$. It satisfies $F_0\subseteq F$, and by the lemma it satisfies each resolvent, so it satisfies $F'$. Conversely let $\alpha$ be an assignment of the variables other than $x$ that satisfies $F'$. For a clause $C\in F_+$ write $C^-=C\setminus\{x\}$ and for $D\in F_-$ write $D^+=D\setminus\{\bar x\}$. There are two cases.

Suppose $\alpha$ satisfies $C^-$ for each $C\in F_+$. Extend $\alpha$ by $x=0$. Then each $C\in F_+$ is satisfied through $C^-$, each $D\in F_-$ is satisfied by $\bar x$, and each clause of $F_0$ is satisfied because it is in $F'$.

Otherwise some $C_0\in F_+$ has $C_0^-$ falsified by $\alpha$. Extend $\alpha$ by $x=1$. Each clause of $F_+$ is now satisfied by $x$, and those of $F_0$ as before. Let $D\in F_-$ and let $R$ be the resolvent of $C_0$ and $D$ on $x$. If $R$ is nontautological, then $R\in F'$ is satisfied by $\alpha$, and since no literal of $C_0^-$ is true, a literal of $D^+$ is true, so $D$ is satisfied. If $R$ is a tautology, it holds a literal $y$ and its complement $\bar y$. The clauses $C_0$ and $D$ are not tautologies themselves, so $y\in C_0^-$ and $\bar y\in D^+$ (or the other way round, which is the same after renaming). The literal $y$ is false at $\alpha$, so $\bar y$ is true and $D$ is satisfied. In both cases $\alpha$ with $x=1$ satisfies $F$. $\square$

**Example P8.9.33.** Take $F=\{x_1\lor x_2,\ x_1\lor\bar x_3,\ \bar x_1\lor x_3\lor x_4,\ \bar x_1\lor\bar x_4,\ x_2\lor x_3\}$ and $x=x_1$. Here $F_0=\{x_2\lor x_3\}$, $F_+=\{x_1\lor x_2,\ x_1\lor\bar x_3\}$ and $F_-=\{\bar x_1\lor x_3\lor x_4,\ \bar x_1\lor\bar x_4\}$. The four pairs give $x_2\lor x_3\lor x_4$, $x_2\lor\bar x_4$, a tautology $\bar x_3\lor x_3\lor x_4$ that is dropped, and $\bar x_3\lor\bar x_4$. So $F'=\{x_2\lor x_3,\ x_2\lor x_3\lor x_4,\ x_2\lor\bar x_4,\ \bar x_3\lor\bar x_4\}$, which is satisfiable, for example by $x_2=1,x_3=0,x_4=0$, and then the proof gives $x_1$: the clauses $x_1\lor x_2$ and $x_1\lor\bar x_3$ have both $C^-$ true, so case one applies and $x_1=0$. The assignment $(0,1,0,0)$ satisfies $F$.

**Example P8.9.34.** Take $F=\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ and $x=x_3$. Then $F_0=\{x_1\lor x_2,\ x_1\lor\bar x_2\}$, and the single resolvent of $\bar x_1\lor x_3$ and $\bar x_1\lor\bar x_3$ is $\bar x_1$. So $F'=\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\}$. The theorem says that $F'$ is unsatisfiable too, and eliminating $x_2$ and then $x_1$ ends at $\square$.

A formula with no variable has only empty clauses, so it is either unsatisfiable, with the clause $\square$, or the empty formula. That is where the induction of the next theorem starts.

**Theorem P8.9.35 (completeness of resolution).** Each unsatisfiable formula $F$ has a refutation.

Node: none · Lean: not yet stated

*Proof.* Induct on the number $n$ of variables that occur in $F$. For $n=0$ each clause of $F$ is empty, and $F$ is unsatisfiable, so it has a clause, and $\square$ itself is a refutation of size $0$. Let $n\ge1$, take a variable $x$ that occurs in $F$, and form $F'=F_0\cup R_x(F)$. By the elimination theorem $F'$ is unsatisfiable, it has no tautologies, and it has at most $n-1$ variables. By the induction hypothesis it has a refutation $E_1,\dots,E_s=\square$. Write the clauses of $F$ first; then write the clauses of $R_x(F)$, each as a resolution step from two clauses of $F$; the clauses of $F_0$ are among the clauses of $F$. Now the sequence $E_1,\dots,E_s$ follows, where each initial entry of the refutation of $F'$ is a clause already written and each resolution step is allowed as before. The whole sequence is a refutation of $F$. $\square$

**Example P8.9.36.** In the refutation of the first example, $F$ has three variables and the proof first removes one of them. Removing $x_3$ gives $F'=\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\}$, then removing $x_2$ gives $\{x_1,\ \bar x_1\}$, and removing $x_1$ gives $\{\square\}$. The refutation read from these steps is the one with the three resolutions on $x_3$, $x_2$ and $x_1$.

**Example P8.9.37.** The order of elimination changes the size of the refutation that the proof builds. For the same $F$, eliminating $x_1$ first pairs each of the two clauses with $x_1$ against each of the two with $\bar x_1$, which gives the four clauses $x_2\lor x_3$, $x_2\lor\bar x_3$, $\bar x_2\lor x_3$, $\bar x_2\lor\bar x_3$, that is the formula $W_2$ of Example P8.9.40 below. Then $x_2$ gives $\{x_3,\bar x_3\}$ and $x_3$ gives $\square$. The refutation read from this order has $4+2+1=7$ steps, against the $3$ steps of the first order.

Soundness and completeness together say that resolution is a complete proof system for unsatisfiability, but they say nothing about the length of the proof. The next result shows that for some formulas every refutation is long, for a plain reason.

**Theorem P8.9.38 (a refutation needs every clause of a minimal formula).** Call an unsatisfiable formula $F$ *minimal* if every proper subset of $F$ is satisfiable. Each refutation of a minimal formula $F$ has at least $|F|-1$ resolution steps, and uses each clause of $F$ as an initial entry.

Node: none · Lean: not yet stated

The proof counts how many clauses can be tied together by $d$ binary steps, and the answer is at most $d+1$, as for the leaves of a binary tree.

*Proof.* Take a refutation $C_1,\dots,C_s=\square$ and call an entry *needed* if it is the last one or is a premise of a needed entry. The needed entries, with their premises, form a refutation of the clauses of $F$ that occur among them as initial entries. By soundness these clauses form an unsatisfiable formula $F_1\subseteq F$. Since $F$ is minimal, $F_1=F$, so each clause of $F$ occurs as a needed initial entry. Let $a$ be the number of needed initial entries and $d$ the number of needed resolution steps; then $a\ge|F|$. Each needed entry except the last is a premise of at least one needed resolution step, and a resolution step has two premises, so $a+d-1\le 2d$. Hence $d\ge a-1\ge|F|-1$. $\square$

**Example P8.9.39.** The formula $\{x_1,\ \bar x_1\lor x_2,\ \dots,\ \bar x_{n-1}\lor x_n,\ \bar x_n\}$ is minimal, since removing any clause leaves a satisfiable formula (set $x_i=1$ for $i<k$ and $x_i=0$ for $i\ge k$ when the clause number $k$ is removed). It has $n+1$ clauses, so each refutation has at least $n$ steps, and the chain refutation shows that this is exact.

**Example P8.9.40.** Let $W_n$ be the formula with all $2^n$ clauses of width $n$ over $x_1,\dots,x_n$, one for each sign pattern. A clause of width $n$ is false at exactly one assignment, so $W_n$ has no model, while $W_n$ without the clause $C_a$ has the model $a$. So $W_n$ is minimal, and each of its refutations has at least $2^n-1$ steps. This is attained: resolving the $2^n$ clauses in pairs that differ in $x_n$ gives the $2^{n-1}$ clauses of $W_{n-1}$, and induction gives $2^{n-1}+(2^{n-1}-1)=2^n-1$ steps. The formula is huge, so the bound says nothing about hardness, but it shows how a lower bound for refutations can arise.

### Proof

The proof of completeness is also a procedure, and it is the oldest algorithm for satisfiability. Eliminate the variables one after another, in any order, and stop when a clause $\square$ appears or no clause remains.

```text
Eliminate(F):                    -- F a formula without tautologies
  while F has a variable and does not contain the empty clause
    choose a variable x of F
    F := F0 ∪ Rx(F)               -- the theorem on the elimination of a variable
  if F contains the empty clause: return UNSAT
  else: return SAT
```

By the elimination theorem each pass keeps satisfiability and removes one variable, so the loop ends after at most $n$ passes with a correct answer. The model can be rebuilt backward, taking the variables in the opposite order of their elimination and using the two cases of the proof of the theorem at each variable.

**Example P8.9.41.** Run the procedure on the formula of the first example of the elimination theorem, in the order $x_1,x_4,x_2$. The first pass gives the four clauses computed there. For the second pass the variable $x_4$ has $F_+=\{x_2\lor x_3\lor x_4\}$ and $F_-=\{x_2\lor\bar x_4,\ \bar x_3\lor\bar x_4\}$. The first resolvent is $x_2\lor x_3$ and the second is the tautology $x_2\lor x_3\lor\bar x_3$, which is dropped, and $F_0=\{x_2\lor x_3\}$, so the formula is $\{x_2\lor x_3\}$. The variable $x_2$ occurs only positively, so $R_{x_2}$ is empty and the formula becomes $\emptyset$. The procedure says satisfiable. To rebuild a model, give $x_2$ and $x_3$ values that satisfy $x_2\lor x_3$, say $x_2=1,x_3=0$, then $x_4=0$ and $x_1=0$ by the first example of the theorem, which gives the model $(0,1,0,0)$ as before.

The procedure is correct but its cost is a warning. A variable that occurs $a$ times positively and $b$ times negatively is replaced by up to $ab$ resolvents, so the formula can grow by a square at each pass (Exercise 9.2-3). The method of Section 9.4 avoids this by never forming resolvents: it assigns a value to a variable and simplifies, and the clauses that it derives are only those that the search needs.

### Examples

A refutation can be found by hand on small formulas by searching for two clauses that clash on exactly one variable and have a short resolvent. The example below shows the search, and the closure of the formula under resolution shows how much more the rule can produce than a refutation needs.

**Example P8.9.42.** Let $F=\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ again. The resolvents of its pairs are: $x_1$ (from the first two), $\bar x_1$ (from the last two), $x_2\lor x_3$ (from $x_1\lor x_2$ and $\bar x_1\lor x_3$), $x_2\lor\bar x_3$, $\bar x_2\lor x_3$ and $\bar x_2\lor\bar x_3$. Closing $F$ under all nontautological resolvents produces $19$ clauses in all, among them $\square$, out of the $27$ nontautological clauses over three variables (counting $\square$). The closure can never be larger than the number $3^n$ of nontautological clauses, because each variable is absent, positive or negative in a clause, so the search for $\square$ by closure takes at most $3^n$ clauses (Exercise 9.2-5).

### Exercises

Exercise 1 computes resolvents and an elimination, and Exercise 2 shows why the rule resolves on one variable at a time. Exercises 3 and 6 show how the elimination procedure behaves, one with a blow up and one with an exact formula that gives the sizes in the parity chain of Section 9.1. Exercise 4 shows that a derivation reaches each consequence up to a subclause, Exercise 5 bounds the closure, and Exercise 7 shows what is lost by the restriction to using one clause from $F$ at each step. Exercise 8 reads the proof of the elimination theorem once more.

1. [10] Find all nontautological resolvents of the clauses $x_1\lor x_2$, $\bar x_1\lor x_3$, $\bar x_2\lor\bar x_3$, $\bar x_1\lor\bar x_3\lor x_4$, $\bar x_4\lor x_2$, and form the formula $F'$ of the elimination theorem for $x=x_1$.
2. [M15] Show that the following rule of resolving on two variables at once is unsound: from $C\lor x\lor y$ and $D\lor\bar x\lor\bar y$ conclude $C\lor D$.
3. [M20] Let $F$ consist of $x\lor a_i$ and $\bar x\lor b_i$ for $1\le i\le k$, with $2k+1$ distinct variables. Compute $F'$ for the elimination of $x$, and show that $F$ has $2k$ clauses while $F'$ has $k^2$.
4. [M25] Let $C$ be a nontautological clause with $F\models C$. Show that some clause $C'\subseteq C$ has a derivation from $F$. Is it true that $C$ itself has one?
5. [M20] Show that the closure of a formula under nontautological resolvents has at most $3^n$ clauses, and that $F$ is unsatisfiable if and only if $\square$ is in the closure.
6. [M28] Take the formulas of the Tseitin chain for the parity of $x_1,\dots,x_n$ without the unit clause, and eliminate $g_1,g_2,\dots,g_{n-2}$ in this order. Show that after eliminating $g_1,\dots,g_k$ the clauses that contain $g_{k+1}$ are the four gate clauses of $g_{k+2}$ (when $k+2\le n-1$) and the $2^{k+2}$ clauses of width $k+3$ that say that $g_{k+1}$ is the parity of $x_1,\dots,x_{k+2}$.
7. [M20] An *input resolution* uses in each step at least one clause of $F$. Show that $\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ is unsatisfiable but has no input resolution refutation.
8. [M25] In the proof of the elimination theorem, case two, find a formula in which $R$ is a tautology for some pair $C_0,D$, and check that the proof still produces a model.

### Lean

Mathlib has no resolution rule for clauses and no statement of soundness or completeness. Inside the `lrat_proof` tactic of Mathlib there is a consequence relation between a formula and a clause, used to replay the steps of a certificate from an external solver, but it is part of the implementation of the tactic and not a theorem of propositional logic that a reader can use. The resolvent, the soundness and the completeness of resolution, and the elimination of a variable are not stated in Lean yet.

### Notes and history

The rule is due to Robinson (1965), who used it in a more general form for the predicate calculus. The elimination of variables is the procedure of Davis and Putnam (1960), and the form that branches on a value instead, treated in Section 9.4, is that of Davis, Logemann and Loveland (1962). TAOCP Section 7.2.2.2 treats resolution and its uses in satisfiability solvers. The lower bound for formulas that are minimal is elementary; hard lower bounds for formulas of modest size come from the pigeonhole formula, which Section 9.4 describes. `BHvMW21` treats the complete algorithms.
