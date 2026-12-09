---
title: The DPLL method
follows: "7.2.2.2"
sources: [BHvMW21, Knu23]
reads_with: [BHvMW21:complete-algorithms]
requires: [P1, P8.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The DPLL method

### Statement

The forced moves of Section 9.3 settle some formulas and leave the rest with a choice. The DPLL method makes the choice by branching on a variable, searches the two halves in turn, and uses the forced moves to prune each half. It is an early complete method for satisfiability and the base of the modern solvers. Two questions come with it, whether it is right and how large its search can be, and the second has a sharp answer: the search tree of an unsatisfiable formula is a resolution refutation of Section 9.2 in disguise, so no search can be smaller than the smallest refutation of the right kind.

Throughout, a formula has no tautological clause, as in Section 9.2, and $F|\ell$ is the restriction of Section 9.3.

**Algorithm P8.9.82 (DPLL).** The procedure `DPLL(F)` takes a formula $F$ and returns either UNSAT or SAT together with an assignment to the variables of $F$ that satisfies it.

```text
DPLL(F):
  1. If the empty clause is in F, return UNSAT.
  2. If F has no clause, return SAT with the empty assignment.
  3. If F has a unit clause {l}: run DPLL(F|l); on SAT add l to the assignment.
  4. If F has a pure literal l: run DPLL(F|l); on SAT add l to the assignment.
  5. Otherwise choose a variable x that occurs in F.
     Run DPLL(F|x). If it returns SAT, add x to its assignment and return SAT.
     Otherwise run DPLL(F|~x); on SAT add ~x, and return its answer.
```

Node: none · Lean: not yet stated

Step 5 leaves the variable $x$ to a *branching rule*, which names a variable of the current formula each time a call reaches step 5; the choice may depend on the formula and on the course of the search so far. Steps 3 and 4 may use any unit clause or pure literal, and by the confluence theorem of Section 9.3 the choice among the unit clauses changes the order of the work only. The run of the procedure is a tree.

**Definition P8.9.83 (search tree).** The *search tree* of `DPLL(F)` has one node for each call. A call that stops at step 1 is a *conflict leaf*, and a call that stops at step 2 is a *success leaf*. A call that stops at step 3 is a *unit node* with one child, a call that stops at step 4 is a *pure node* with one child, and a call that stops at step 5 is a *branch node*, with a child for $F|x$ and, if that call returned UNSAT, a second child for $F|\bar x$. Write $L(T)$ for the number of conflict leaves, $U(T)$ for the number of unit nodes and $B(T)$ for the number of branch nodes of the tree $T$.

Node: none · Lean: not yet stated

**Example P8.9.84.** Let $F$ consist of $x_1\lor x_2$, $\bar x_1\lor x_3$, $\bar x_1\lor x_4$, $\bar x_3\lor\bar x_4$, $\bar x_2\lor x_5\lor x_6$, $\bar x_5\lor x_6$, $\bar x_6\lor x_2$ and $\bar x_2\lor\bar x_6\lor x_3$. Take steps 3 and 4 with the unit rule only, and branch on the least variable. The formula has no unit clause, so the root branches on $x_1$. In the call for $x_1=1$ the clauses $\bar x_1\lor x_3$ and $\bar x_1\lor x_4$ become the units $x_3$ and $x_4$. The unit step for $x_3$ turns $\bar x_3\lor\bar x_4$ into the unit $\bar x_4$, and the unit step for $\bar x_4$ turns the clause $x_4$ into $\square$, so this call ends in a conflict after two unit steps. In the call for $x_1=0$ the clause $x_1\lor x_2$ gives the unit $x_2$, and the formula that remains is $\{\bar x_3\lor\bar x_4,\ x_5\lor x_6,\ \bar x_5\lor x_6,\ \bar x_6\lor x_3\}$. It has no unit clause, so the call branches on $x_3$. For $x_3=1$ the unit $\bar x_4$ appears and then the formula is $\{x_5\lor x_6,\ \bar x_5\lor x_6\}$, which branches on $x_5$. For $x_5=1$ the unit $x_6$ empties the formula. The answer is SAT with $(x_1,\dots,x_6)=(0,1,1,0,1,1)$, which satisfies all eight clauses. The tree has three branch nodes, five unit nodes, one conflict leaf and one success leaf; the whole formula has exactly two models, $(0,1,1,0,0,1)$ and $(0,1,1,0,1,1)$.

**Example P8.9.85.** For the unsatisfiable formula $F_A=\{x_1\lor x_2,\ x_1\lor\bar x_2,\ \bar x_1\lor x_3,\ \bar x_1\lor\bar x_3\}$ there is no unit clause and no pure literal, so the root branches on $x_1$. The formula $F_A|x_1=\{x_3,\ \bar x_3\}$ gives the unit $x_3$ and then $\square$, and $F_A|\bar x_1=\{x_2,\ \bar x_2\}$ gives the unit $x_2$ and then $\square$. The tree has $B=1$, $U=2$ and $L=2$.

The tree of an unsatisfiable formula is a binary tree in which the unit nodes and the pure nodes lie on the edges, so $L(T)=B(T)+1$ for it. Correctness comes first.

**Theorem P8.9.86 (correctness of DPLL).** For each formula $F$ in $n$ variables, `DPLL(F)` stops, and its search tree has at most $2^n$ conflict and success leaves. It returns SAT if and only if $F$ is satisfiable, and then the assignment that it returns satisfies $F$.

Node: none · Lean: not yet stated

*Proof.* Induction on the number $n$ of variables that occur in $F$. For $n=0$ the formula is empty or is $\{\square\}$, a leaf in either case, and the answer is right. For $n>0$, if step 1 or 2 applies the call is a leaf and its answer is right. Otherwise a restriction by a literal removes its variable, so each recursive call is on a formula with at most $n-1$ variables, and by induction it stops and has at most $2^{n-1}$ leaves; a call at step 3 or 4 has one such child, a call at step 5 has two, so the call has at most $2^n$ leaves. In step 3 the unit rule of Section 9.3 says that $F$ is satisfiable if and only if $F|\ell$ is, and that each model of $F|\ell$ together with $\ell$ is a model of $F$, and step 4 is the same by the pure literal rule. In step 5, a model of $F$ gives $x$ the value $1$ or $0$, so by the restriction lemma $F$ is satisfiable if and only if $F|x$ or $F|\bar x$ is, and the model returned from either call extends by $x$ or $\bar x$ to a model of $F$. $\square$

The search tree is also a proof. When the answer is UNSAT, the tree records why, and the next result turns it into a refutation of Section 9.2. Restriction by a literal $\ell$ takes a clause $C$ of $F$ to $C\setminus\{\bar\ell\}$, so a derivation from $F|\ell$ can be copied into one from $F$ if the literal $\bar\ell$ is put back where it was taken out.

**Lemma P8.9.87 (lifting).** Let $\ell$ be a literal, and let $D$ be a clause with a tree derivation from $F|\ell$ with $k$ leaves. Then $F$ has a tree derivation, with at most $k$ leaves, of a clause $E$ with $E\subseteq D\cup\{\bar\ell\}$.

Node: none · Lean: not yet stated

*Proof.* Induction on the tree. For a leaf, $D$ is a clause of $F|\ell$, so $D=C\setminus\{\bar\ell\}$ for a clause $C$ of $F$ with $\ell\notin C$. Take $E=C$, a tree with one leaf. For an inner node, $D$ is the resolvent on a variable $y$ of clauses $D_1\ni y$ and $D_2\ni\bar y$, derived by trees with $k_1$ and $k_2$ leaves, $k=k_1+k_2$. By induction there are trees from $F$ for $E_1\subseteq D_1\cup\{\bar\ell\}$ and $E_2\subseteq D_2\cup\{\bar\ell\}$ with at most $k_1$ and $k_2$ leaves. If $y\notin E_1$, then $E_1\subseteq(D_1\setminus\{y\})\cup\{\bar\ell\}\subseteq D\cup\{\bar\ell\}$, and the tree of $E_1$ will do. If $\bar y\notin E_2$, use $E_2$ in the same way. Otherwise $y\in E_1$ and $\bar y\in E_2$, and let $E$ be the resolvent of $E_1$ and $E_2$ on $y$. Then $E\subseteq (D_1\setminus\{y\})\cup(D_2\setminus\{\bar y\})\cup\{\bar\ell\}=D\cup\{\bar\ell\}$, and $E$ has a tree with at most $k_1+k_2=k$ leaves. It remains to see that $E$ is not tautological, as a resolution step must be. Both $E_1$ and $E_2$ are not tautological, so a pair $z,\bar z$ in $E$ has $z\in E_1\setminus\{y\}$ and $\bar z\in E_2\setminus\{\bar y\}$. If $z=\bar\ell$, then $\ell=\bar z\in D_2\cup\{\bar\ell\}$ forces $\ell\in D_2$, which is impossible, since $D_2$ is a clause of a derivation from $F|\ell$ and does not contain the variable of $\ell$ (the clauses of $F|\ell$ do not, and a resolvent has literals of its premises). The case $\bar z=\bar\ell$ is the same. Otherwise $z\in D_1\setminus\{y\}$ and $\bar z\in D_2\setminus\{\bar y\}$, and then $D$ would be tautological. $\square$

**Theorem P8.9.88 (DPLL gives tree resolution).** If `DPLL(F)` returns UNSAT with the search tree $T$, then $F$ has a tree refutation with at most $L(T)+U(T)$ leaves, and hence a refutation with fewer than $L(T)+U(T)$ resolution steps.

Node: none · Lean: not yet stated

*Proof.* Induction on the recursion. If step 1 applies, then $\square\in F$ and the one-leaf tree is a refutation, with $L+U=1$. In step 3 the tree of the call for $F|\ell$ has $L'$ and $U'$ with $L'+U'$ at least the number $b'$ of leaves of a tree refutation of $F|\ell$, by induction. By the lemma $F$ has a tree derivation of a clause $E\subseteq\{\bar\ell\}$ with at most $b'$ leaves. If $E=\square$ that is a refutation. If $E=\{\bar\ell\}$, resolve it on $\ell$ with the leaf $\{\ell\}$, a clause of $F$. The result is $\square$ with at most $b'+1\le L'+U'+1=L+U$ leaves, since this node is a unit node. In step 4 the formula $F|\ell$ is a subset of $F$ by the pure literal rule, so a tree refutation of $F|\ell$ is one of $F$, with the same leaves, and the pure node adds nothing to $L+U$. In step 5 both calls returned UNSAT, with trees $T_1,T_2$ and tree refutations of $F|x$ and $F|\bar x$ with at most $b_1\le L_1+U_1$ and $b_2\le L_2+U_2$ leaves. The lemma gives trees from $F$ for $E_1\subseteq\{\bar x\}$ and $E_2\subseteq\{x\}$ with at most $b_1$ and $b_2$ leaves. If one of them is $\square$, it is a refutation. Otherwise $E_1=\{\bar x\}$ and $E_2=\{x\}$, and the resolvent on $x$ is $\square$ with at most $b_1+b_2\le L+U$ leaves. A tree derivation with $m$ leaves has $m-1$ inner nodes, so the number of resolution steps is below $L+U$. $\square$

**Example P8.9.89.** For $F_A$ the tree has $L+U=4$. The construction gives for $F|x_1=\{x_3,\bar x_3\}$ the refutation with leaves $x_3$, $\bar x_3$, which lifts to the derivation of $\{\bar x_1\}$ from the leaves $\bar x_1\lor x_3$, $\bar x_1\lor\bar x_3$. The other half gives $\{x_1\}$ from the leaves $x_1\lor x_2$, $x_1\lor\bar x_2$. Resolving the two gives $\square$, a tree refutation with the four clauses of $F_A$ as leaves.

**Example P8.9.90.** A pure node costs nothing. The formula $F=\{x_1\lor x_2,\ x_2\lor x_3,\ x_2\lor\bar x_3,\ \bar x_2\lor x_3,\ \bar x_2\lor\bar x_3\}$ has the pure literal $x_1$, and $F|x_1$ is the formula $W_2$ on $x_2,x_3$ with the four clauses of width $2$. It has a tree refutation with four leaves: $x_2\lor x_3$ and $x_2\lor\bar x_3$ give $x_2$, the last two clauses give $\bar x_2$, and these give $\square$. This is also a tree refutation of $F$, with four leaves, that does not use the clause $x_1\lor x_2$.

The converse says that nothing is lost by moving from refutations to searches, as long as the branching variable can be chosen well.

**Theorem P8.9.91 (tree resolution is a search).** Suppose that $F$ has a tree refutation with $L$ leaves. Then there is a branching rule for which `DPLL(F)`, run without steps 3 and 4, returns UNSAT and has a search tree with at most $L$ conflict leaves.

Node: none · Lean: not yet stated

The proof carries a partial assignment along the tree, and the point is that the assignment always falsifies the clause of the node where the search currently is.

*Proof.* Let $\rho$ be a set of literals without a complementary pair. Say that $\rho$ *falsifies* a clause $C$ if $\bar\ell\in\rho$ for each $\ell\in C$. Claim: if $F$ has a tree derivation of $C$ with $m$ leaves and $\rho$ falsifies $C$, then `DPLL` run on $F|\rho$ without steps 3 and 4, with suitable branching variables, has at most $m$ leaves. Taking $C=\square$ and $\rho=\emptyset$ gives the theorem. If $\square\in F|\rho$ the run is one leaf, and $m\ge1$. This covers a derivation with one leaf, for then $C\in F$, and $\rho$ falsifies $C$, so $C|\rho=\square$. Otherwise the tree has an inner root, the resolvent on $y$ of $D_1\ni y$ and $D_2\ni\bar y$ with derivations of $m_1$ and $m_2$ leaves, $m=m_1+m_2$, and $C=(D_1\setminus\{y\})\cup(D_2\setminus\{\bar y\})$, so $\rho$ falsifies $D_1\setminus\{y\}$ and $D_2\setminus\{\bar y\}$. If $\bar y\in\rho$, then $\rho$ falsifies $D_1$, and the claim for $D_1$ gives at most $m_1\le m$ leaves. If $y\in\rho$, use $D_2$ in the same way. If neither is in $\rho$ and $y$ does not occur in $F|\rho$, then $F|(\rho\cup\{\bar y\})=F|\rho$, and $\rho\cup\{\bar y\}$ falsifies $D_1$, so again at most $m_1$ leaves. Otherwise branch on $y$. The call for $F|y$ is the run on $F|(\rho\cup\{y\})$, and $\rho\cup\{y\}$ falsifies $D_2$, so it has at most $m_2$ leaves. The call for $F|\bar y$ has at most $m_1$ leaves, since $\rho\cup\{\bar y\}$ falsifies $D_1$. Together there are at most $m_1+m_2=m$ leaves. $\square$

**Corollary P8.9.92 (the size of a search).** For an unsatisfiable formula $F$ let $s(F)$ be the least number of leaves of a tree refutation of $F$. Then the least number of conflict leaves of a search tree of `DPLL(F)` without steps 3 and 4, over all branching rules, equals $s(F)$, and each search tree $T$ of `DPLL(F)`, for each branching rule and with all four steps, has $L(T)+U(T)\ge s(F)$. If $F$ is minimal in the sense of Section 9.2, then $s(F)\ge|F|$.

Node: none · Lean: not yet stated

*Proof.* Without steps 3 and 4, $U=0$, so the theorem that DPLL gives tree resolution yields $L(T)\ge s(F)$ for each such tree, and the theorem that tree resolution is a search gives a tree with $L\le s(F)$. The second claim is again the theorem that DPLL gives tree resolution. In a minimal formula each refutation uses each clause as an initial entry, and a tree refutation is a refutation when it is written as a sequence, with a leaf for each initial entry that it contains, so it has at least $|F|$ leaves. $\square$

**Example P8.9.93.** For $W_n$, the formula of the $2^n$ clauses of width $n$ over $x_1,\dots,x_n$, the corollary gives $L+U\ge2^n$ for each branching rule. Indeed $W_n$ is minimal. In fact the value is exactly $2^n$ for each rule, because $W_n|\ell$ is $W_{n-1}$ on the other variables for each literal $\ell$ of $W_n$, no clause of $W_n$ has width below $n$, and no literal is pure. For $n\ge2$ the first step is a branching, and for $n=1$ the formula $\{x_1,\bar x_1\}$ has $L=U=1$. By induction $L+U=2\cdot2^{n-1}=2^n$.

**Example P8.9.94.** For the formula $G=\{x_1\lor x_2,\ \bar x_1\lor x_3,\ \bar x_2\lor x_3,\ \bar x_3\lor x_4,\ \bar x_3\lor\bar x_4\}$ the clauses $\bar x_3\lor x_4$ and $\bar x_3\lor\bar x_4$ give $\bar x_3$, the first two give $x_2\lor x_3$, which with $\bar x_2\lor x_3$ gives $x_3$, and so $\square$ with five leaves. The formula is minimal, since deleting a clause leaves a satisfiable formula, so $s(G)=5$, and no branching rule and no choice of steps gives a search tree with fewer than five units of $L+U$.

A branching rule can lose or gain an exponential factor, even when the formula has a small refutation. The next example is a formula that has a refutation of four leaves, and that a naive rule searches in exponential time.

**Definition P8.9.95 (branching rule, shortest clause rule).** A *branching rule* picks the variable of step 5 of `DPLL`. The *index rule* picks the variable with the least index. The *shortest clause rule* picks the least variable of a clause of least width.

Node: none · Lean: not yet stated

The shortest clause rule has a reason behind it: after the branch that falsifies a literal of a clause of width $2$, the clause is a unit clause, and propagation starts at once. Practical rules refine it by counting how often each variable occurs in the clauses of least width and choosing one that occurs most often, so that both branches produce many unit clauses; the examples below show how much the choice can matter.

**Example P8.9.96.** The index rule on $F_A$ picks $x_1$, and so does the shortest clause rule, since the clauses all have width $2$ and $x_1$ is the least variable of the first.

**Example P8.9.97.** Take $x_1,\dots,x_m$ and $a=x_{m+1}$, $b=x_{m+2}$. Let $H_m$ consist of the $2(m-2)$ clauses $x_i\lor x_{i+1}\lor x_{i+2}$ and $\bar x_i\lor\bar x_{i+1}\lor\bar x_{i+2}$ for $1\le i\le m-2$, and the four clauses $a\lor b$, $a\lor\bar b$, $\bar a\lor b$, $\bar a\lor\bar b$. The last four clauses form an unsatisfiable formula by themselves. The shortest clause rule picks $a$, and then $H_m|a$ has the units $b$ and $\bar b$ among its clauses, and the first unit step reaches $\square$; the same happens for $H_m|\bar a$. For every $m\ge3$ the tree has $B=1$, $U=2$ and $L=2$. The index rule, with the unit rule and without the pure literal step, branches first on $x_1,x_2,\dots$ and works through the chain of $x_i$ before it reaches the four clauses, which it then refutes once for every way of getting through the chain. For every $m$ from $3$ to $14$ its search tree has exactly $4F_m$ conflict leaves, for the Fibonacci numbers $F_m$ with $F_1=F_2=1$; for $m=4,6,\dots,14$ that is $12,32,84,220,576,1508$ conflict leaves, with $16,46,124,328,862,2260$ unit nodes. So a refutation of four leaves is hidden behind a search that grows like $1.618^m$.

Branching on a clause rather than a variable gives a cleaner bound for formulas of width $3$.

**Definition P8.9.98 (clause branching).** Let $C=\ell_1\lor\dots\lor\ell_k$ be a clause of $F$. The *branches* of $F$ on $C$ are the $k$ formulas $F_j=F|\{\bar\ell_1,\dots,\bar\ell_{j-1},\ell_j\}$ for $1\le j\le k$. The *clause branching search* of $F$ stops with $\square\in F$ (a conflict leaf) or with no clause in $F$ (a success leaf), and otherwise takes a clause of least width and searches its branches in turn.

Node: none · Lean: not yet stated

**Example P8.9.99.** Let $F=\{x_1\lor x_2\lor x_3,\ \bar x_1\lor\bar x_2,\ \bar x_2\lor\bar x_3,\ \bar x_1\lor\bar x_3\}$, which says that exactly one of three variables is true. Branching on the first clause gives $F_1=F|x_1=\{\bar x_2,\ \bar x_3,\ \bar x_2\lor\bar x_3\}$, $F_2=F|\{\bar x_1,x_2\}=\{\bar x_3\}$ and $F_3=F|\{\bar x_1,\bar x_2,x_3\}=\emptyset$. The three branches contain the three models, $(1,0,0)$, $(0,1,0)$ and $(0,0,1)$, one in each.

**Example P8.9.100.** For $F_A$ the shortest clause is $x_1\lor x_2$. Its branches are $F_A|x_1=\{x_3,\bar x_3\}$ and $F_A|\{\bar x_1,x_2\}=\{\square\}$. The second is a conflict leaf. In the first, the shortest clause is $x_3$, with the single branch $\{\square\}$. So the search tree has two leaves.

**Theorem P8.9.101 (clause branching).** Let $\lambda\approx1.8393$ be the positive root of $\lambda^3=\lambda^2+\lambda+1$. If each clause of $F$ has width at most $3$ and $F$ has $n$ variables, then the clause branching search of $F$ has at most $\lambda^n$ leaves, and it finds a model of $F$ if there is one.

Node: none · Lean: not yet stated

*Proof.* The polynomial $p(\lambda)=\lambda^3-\lambda^2-\lambda-1$ satisfies $p(\lambda)\le-\lambda-1<0$ for $0<\lambda\le1$, since then $\lambda^3\le\lambda^2$, and $p'(\lambda)=(3\lambda+1)(\lambda-1)>0$ for $\lambda>1$, with $p(2)=1>0$. So $p$ has exactly one positive root, and $1<\lambda<2$. Evaluating gives $p(1.839)<0<p(1.840)$, so $\lambda\approx1.839$. Correctness: if $\alpha$ is a model of $F$ and $C=\ell_1\lor\dots\lor\ell_k$ is a clause of $F$, take the least $j$ with $\alpha(\ell_j)=1$. Then $\alpha$ makes $\bar\ell_1,\dots,\bar\ell_{j-1},\ell_j$ true and is a model of $F_j$, by the restriction lemma. Conversely, a model of $F_j$ is a model of $F$ with the literals of the branch added. For the bound, induction on $n$. For $n=0$ the formula is empty or is $\{\square\}$, one leaf, and $1=\lambda^0$. For $n>0$ and a formula with a clause of width $k\ge1$, the clause has $k\le\min(3,n)$ literals on distinct variables, as it is not tautological. In the branch $F_j$ exactly $j$ variables have been fixed, so at most $n-j$ occur. By induction the number of leaves is at most $\sum_{j=1}^k\lambda^{n-j}\le\lambda^{n-1}+\lambda^{n-2}+\lambda^{n-3}=\lambda^{n-3}(\lambda^2+\lambda+1)=\lambda^n$. The first inequality adds the terms with $k<j\le3$, which are positive real numbers even if the exponent $n-j$ is negative. $\square$

The bound $1.84^n$ is much below $2^n$, but it is still exponential. The theorem for $3$-clauses is a typical statement about a branching rule: the work is bounded by the number of leaves, which is controlled by a recurrence on the number of variables that each branch removes.

The last example of this section is a formula for which every search is large, and the proof of that is not a matter of one branching rule.

**Definition P8.9.102 (pigeonhole formula).** For $n\ge1$ the *pigeonhole formula* $\mathrm{PHP}_n$ has the variables $p_{ij}$ for $1\le i\le n+1$ and $1\le j\le n$, where $p_{ij}$ means that pigeon $i$ sits in hole $j$. Its clauses are $p_{i1}\lor\dots\lor p_{in}$ for each pigeon $i$ and $\bar p_{ij}\lor\bar p_{kj}$ for each hole $j$ and each pair $i<k$ of pigeons.

Node: none · Lean: not yet stated

**Example P8.9.103.** For $n=1$ the formula has the variables $p_{11},p_{21}$ and the clauses $p_{11}$, $p_{21}$, $\bar p_{11}\lor\bar p_{21}$. It has three clauses and is unsatisfiable.

**Example P8.9.104.** For $n=2$ the formula has six variables and the nine clauses $p_{11}\lor p_{12}$, $p_{21}\lor p_{22}$, $p_{31}\lor p_{32}$, and $\bar p_{1j}\lor\bar p_{2j}$, $\bar p_{1j}\lor\bar p_{3j}$, $\bar p_{2j}\lor\bar p_{3j}$ for $j=1,2$. In general there are $(n+1)+n\binom{n+1}{2}$ clauses.

**Theorem P8.9.105 (the pigeonhole formula).** $\mathrm{PHP}_n$ is unsatisfiable.

Node: none · Lean: not yet stated

*Proof.* A model $\alpha$ would give each pigeon $i$ a hole $h(i)$ with $\alpha(p_{i,h(i)})=1$, by the first clauses. The second clauses say that two pigeons never have the same hole, so $h$ is an injective map from $n+1$ pigeons to $n$ holes, which is absurd. $\square$

The proof uses the meaning of the variables, and a resolution refutation cannot: it has to reach $\square$ from the clauses alone. The first thing that can be said about its size comes from Section 9.2.

**Corollary P8.9.106 (a first lower bound for the pigeonhole formula).** $\mathrm{PHP}_n$ is minimal. Hence every refutation of $\mathrm{PHP}_n$ uses all its $(n+1)+n\binom{n+1}2$ clauses, every tree refutation has at least that many leaves, and every search tree $T$ of `DPLL` for $\mathrm{PHP}_n$ has $L(T)+U(T)\ge(n+1)+n\binom{n+1}2$.

Node: none · Lean: not yet stated

*Proof.* Delete the pigeon clause of pigeon $i$. Send the other $n$ pigeons to the $n$ holes, one to each, and make all other variables false; every remaining pigeon clause holds, and every hole clause holds because no hole has two pigeons. Delete instead the hole clause $\bar p_{ij}\lor\bar p_{kj}$. Send pigeons $i$ and $k$ to hole $j$ and the other $n-1$ pigeons to the other $n-1$ holes, one to each; every pigeon clause holds, and the only hole with two pigeons is $j$, whose only violated clause is the deleted one. So every proper subset of $\mathrm{PHP}_n$ is satisfiable, while $\mathrm{PHP}_n$ itself is not, by Theorem P8.9.105. The rest is Theorem P8.9.38 and Corollary P8.9.92. $\square$

The bound grows like $n^3/2$, and it is far from the truth. For the index rule on the variables in the order $p_{11},\dots,p_{1n},p_{21},\dots,p_{n+1,n}$, with the unit rule, no pure literal step, and at each unit step the unit clause that comes first when the clauses are listed with the pigeon clauses by $i$ and then the hole clauses by $j$, $i$ and $k$, the search trees for $n=1,\dots,5$ have $1,2,9,52,375$ conflict leaves and $L+U=3,11,58,359,2666$, against the bounds $3,9,22,45,81$ of the corollary. Taking the last unit clause instead gives $L+U=3,11,61,391,3001$ with the same $L$. The growth is not a property of the index rule. The fact behind it is a theorem of Haken (1985), stated here without proof: there is a constant $c>0$ such that every resolution refutation of $\mathrm{PHP}_n$ has at least $2^{cn}$ clauses. A tree refutation with $L+U$ leaves, written as a sequence, has fewer than $2(L+U)$ entries, so by Theorem P8.9.88 every search tree of `DPLL` for $\mathrm{PHP}_n$, for each branching rule, has $L+U>2^{cn-1}$.

### Proof

The proof of Haken's theorem is long, and only its shape is described here. Call an assignment *critical* if it sends $n$ of the $n+1$ pigeons to distinct holes, leaves one pigeon out, and makes all other variables false. A critical assignment satisfies every clause of $\mathrm{PHP}_n$ except the pigeon clause of the pigeon that is left out. The empty clause is falsified by all of them, a pigeon clause by the fraction $1/(n+1)$ of them and a hole clause by none. By Lemma P8.9.27, an assignment that falsifies a resolvent falsifies one of its two premises, so each critical assignment can be followed from $\square$ back through the refutation, along clauses that it falsifies, to the pigeon clause of its missing pigeon. Haken's argument shows that every such path passes through a clause of a certain complex kind, and that each complex clause is falsified by only an exponentially small fraction of the critical assignments. Since every critical assignment needs a complex clause of its own path, there must be exponentially many complex clauses.

### Examples

The formulas of this section show three different costs. The formula $F_A$ has a search tree with four units of work and a tree refutation with four leaves, and each formula $W_n$ has a search of size $2^n$ that no rule improves. The formula $H_m$ has a refutation of four leaves, and the index rule needs $4F_m$ conflict leaves for $3\le m\le14$, a factor of about $2.6$ for each two variables added, so there the rule alone makes the search large. The formulas $\mathrm{PHP}_n$ need exponential size by Haken's theorem, whatever the rule, although Corollary P8.9.106 can only prove a bound of order $n^3$ for them.

### Exercises

Exercise 1 is a hand run. Exercise 2 counts the nodes of the tree, and Exercise 3 shows that the shortest clause rule is optimal on the formulas $H_m$, and Exercises 4 and 5 run the two constructions between trees and refutations on a small formula. Exercise 6 asks for the clause branching constants, Exercise 7 shows that Horn formulas are searched without backtracking, and Exercise 8 reduces $\mathrm{PHP}_n$ to $\mathrm{PHP}_{n-1}$.

1. [10] Run `DPLL` with the unit rule and the index rule on $\{x_1\lor x_2,\ \bar x_1\lor x_3,\ \bar x_2\lor x_3,\ \bar x_3\lor x_4,\ \bar x_3\lor\bar x_4\}$, with no pure literal step, and give $L$, $U$ and $B$.
2. [M15] Show that for an unsatisfiable formula and any run of `DPLL`, the search tree has $B=L-1$ and $L+B+U+P$ nodes, where $P$ is the number of pure nodes.
3. [M20] Show that a tree refutation of a formula with no unit clause and no empty clause has at least four leaves. Deduce that $s(H_m)=4$ for the formulas $H_m$ of Example P8.9.97, and that no search tree of `DPLL` for $H_m$ has $L+U<4$.
4. [M20] Apply the construction in the proof of the theorem that DPLL gives tree resolution to the tree of Exercise 1, and write the tree refutation that results.
5. [M22] Apply the construction in the proof of the theorem that tree resolution is a search to the tree refutation of the formula of Exercise 1 with five leaves, and give the branching variables and the search tree that it yields.
6. [M20] Let $\lambda_k$ be the positive root of $\lambda^k=\lambda^{k-1}+\dots+\lambda+1$. Show that $\lambda_k^k(2-\lambda_k)=1$ and so $1<\lambda_k<2$, and that clause branching on a formula of width at most $k$ has at most $\lambda_k^n$ leaves. Find $\lambda_2$ and $\lambda_4$ to three places.
7. [M25] Let $F$ be a satisfiable Horn formula. Show that `DPLL` with the unit rule and with step 5 trying $\bar x$ before $x$ never backtracks on $F$: each call that it makes is on a satisfiable formula.
8. [M20] Let $S=\{p_{n+1,n},\bar p_{1,n},\dots,\bar p_{n,n}\}$. Show that $\mathrm{PHP}_n|S$ contains, after renaming, all clauses of $\mathrm{PHP}_{n-1}$, and use this, with the fact that the clauses of $\mathrm{PHP}_n$ are unchanged by a permutation of the holes, to prove by induction that $\mathrm{PHP}_n$ is unsatisfiable. Here $\mathrm{PHP}_0$ is the formula $\{\square\}$, with one pigeon and no hole.

### Lean

The combinatorial fact behind Theorem P8.9.105 is in Mathlib as the pigeonhole principle for maps, `Fintype.exists_ne_map_eq_of_card_lt`: a map from a finite type to a smaller one sends two different elements to the same value. The step from it to the formula $\mathrm{PHP}_n$, which needs formulas and models, is not stated, since neither Mathlib nor the project has a library of clauses (Section 9.1). The DPLL procedure, its correctness, the lifting lemma, the correspondence between searches and tree refutations, the clause branching bound and the lower bounds for the pigeonhole formula are not stated in Lean yet.

### Notes and history

The method is named for Davis, Putnam, Logemann and Loveland. Davis and Putnam (1960) gave the rules of unit propagation and pure literals together with the elimination of a variable of Section 9.2, and Davis, Logemann and Loveland (1962) replaced the elimination by the branching that this section describes, which uses space in proportion to the depth of the search. That the search tree of the method is a tree resolution refutation is a standard observation of proof complexity. The theorem of Haken is from "The intractability of resolution", Theoretical Computer Science 39 (1985). The recurrence for clause branching is the usual way to analyse such searches. TAOCP Section 7.2.2.2 treats the method, and `BHvMW21` has the account of complete solvers.
