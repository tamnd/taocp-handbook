---
title: Clauses, satisfiability and encodings
follows: "7.2.2.2"
sources: [BHvMW21, Knu23]
reads_with: [BHvMW21:encodings, BHvMW21:history]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Clauses, satisfiability and encodings

### Statement

A satisfiability problem asks for truth values that make a condition true. The conditions that arise in practice (a timetable, a circuit, the colouring of a map) are written in many forms, but a solver wants one: a list of short alternatives, all of which must hold. Nothing is lost by insisting on that form, since every condition can be written in it, but the price can be high, and the price is what makes practical encodings introduce new variables.

A Boolean variable takes the value $0$ (false) or $1$ (true). The alternatives are built from literals, a variable or its negation, and a clause is a set of literals that is to be read as their disjunction.

**Definition P8.9.1 (literal, clause, formula, assignment).** Let $x_1,\dots,x_n$ be variables. A *literal* is a variable $x_i$ or its negation $\bar x_i$, and the literals $x_i$ and $\bar x_i$ are *complementary*; write $\bar{\bar x}_i=x_i$ and $\bar\ell$ for the complement of a literal $\ell$. A *clause* is a finite set of literals, read as their disjunction, and its *width* is the number of its literals. The clause with no literal is the *empty clause* $\square$. A clause that contains a literal and its complement is a *tautology*. A *formula* is a finite set of clauses, read as their conjunction, and it has the *empty formula* $\emptyset$ when it has no clause. An *assignment* gives each variable a value in $\{0,1\}$. It *satisfies* a literal $x_i$ if $x_i=1$, a literal $\bar x_i$ if $x_i=0$, a clause if it satisfies one of its literals, and a formula if it satisfies each of its clauses. A formula is *satisfiable* if some assignment, then called a *model*, satisfies it, and *unsatisfiable* otherwise.

Node: none · Lean: not yet stated

Because a clause is a set, repeated literals do not occur, and the order of the literals and of the clauses does not matter. The edge cases are forced by this reading and are worth knowing. No assignment satisfies $\square$, since it has no literal to satisfy, so a formula that contains $\square$ is unsatisfiable. Every assignment satisfies the empty formula, since it has no clause to fail. A tautology is satisfied by every assignment, so deleting it changes no model.

**Example P8.9.2.** Take $F=\{\,x_1\lor\bar x_2,\; x_2\lor x_3,\; \bar x_1\lor\bar x_3\,\}$. The assignment $(x_1,x_2,x_3)=(1,1,0)$ satisfies the three clauses by $x_1$, by $x_2$ and by $\bar x_3$. Exactly two assignments satisfy $F$, namely $(1,1,0)$ and $(0,0,1)$, which can be seen by trying the eight possibilities: $x_1=1$ forces $x_3=0$ by the third clause, then $x_2=1$ by the second, and the first clause holds; $x_1=0$ forces $x_2=0$ by the first clause and then $x_3=1$ by the second, and the third clause holds.

**Example P8.9.3.** The formula $\{\square\}$ has one clause and no model, while $\emptyset$ has no clause and every assignment is a model of it. The formula $\{x_1,\bar x_1\}$ is unsatisfiable although neither clause is empty: no assignment gives $x_1$ both values.

Two formulas are *equivalent* if they have the same models. A formula $F$ *implies* a clause $C$, written $F\models C$, if every model of $F$ satisfies $C$. Hence $F\models\square$ exactly when $F$ is unsatisfiable, and the question whether $F$ implies $C$ is a satisfiability question: $F\models C$ holds if and only if $F$ together with the unit clauses $\{\bar\ell\}$, one for each $\ell\in C$, is unsatisfiable (Exercise 9.1-7).

The clause form looks restrictive, so the first question is whether any function can be written in it. It can: the theorem below is the conjunctive canonical form of Theorem P8.6.34, a product of maxterms, repeated here in the language of clauses because its proof shows exactly which point each clause excludes.

**Theorem P8.9.4 (every Boolean function has a formula).** For each function $f:\{0,1\}^n\to\{0,1\}$ there is a formula $F_f$ over $x_1,\dots,x_n$ with at most $2^n$ clauses, each of width $n$, whose models are exactly the points $a$ with $f(a)=1$.

Node: none · Lean: not yet stated

The idea is to forbid every point where $f$ is false, one point per clause. A clause is false at exactly one assignment if it mentions every variable, and that assignment is easy to read off.

*Proof.* For a point $a\in\{0,1\}^n$ let $C_a$ be the clause that contains $x_i$ if $a_i=0$ and $\bar x_i$ if $a_i=1$. Then $C_a$ is false at $a$, because each of its literals is false there. At any other point $b\ne a$ some coordinate has $b_i\ne a_i$, and the literal of $C_a$ on $x_i$ is then true. So $a$ is the only point at which $C_a$ is false. Put $F_f=\{C_a : f(a)=0\}$. A point $b$ with $f(b)=0$ falsifies $C_b\in F_f$, so it is not a model. A point $b$ with $f(b)=1$ is different from every $a$ with $f(a)=0$, so it satisfies every clause of $F_f$. There are at most $2^n$ points, hence at most $2^n$ clauses. $\square$

**Example P8.9.5.** The majority function $f(a_1,a_2,a_3)$ is $1$ when at least two of the $a_i$ equal $1$. It is $0$ at $000,001,010,100$, so $F_f$ has the four clauses $x_1\lor x_2\lor x_3$, $x_1\lor x_2\lor\bar x_3$, $x_1\lor\bar x_2\lor x_3$ and $\bar x_1\lor x_2\lor x_3$. Its models are the four points $011,101,110,111$.

**Example P8.9.6.** The function $f$ that is $1$ exactly when $a_1\le a_2\le a_3$ is false at $010,100,101,110$, so $F_f$ has four clauses of width $3$. The two clauses $\bar x_1\lor x_2$ and $\bar x_2\lor x_3$ already have the same four models $000,001,011,111$, which shows that the theorem gives a formula but not a short one.

How long must such a formula be? For some functions the count $2^n$ cannot be improved by much, and the function that shows this is the parity function, which is $1$ when an odd number of variables are $1$.

**Theorem P8.9.7 (parity needs long formulas).** Let $f$ be the parity function on $n\ge1$ variables. Every formula over $x_1,\dots,x_n$ whose models are exactly the points with $f=1$ has at least $2^{n-1}$ clauses.

Node: none · Lean: not yet stated

The argument has two halves, and the first is the one that carries the theorem: a clause that leaves out a variable falsifies two points that differ in that variable, and those points have different parity.

*Proof.* Let $F$ be such a formula. Each point $a$ with an even number of ones has $f(a)=0$, so it is not a model, and some clause $C_a\in F$ is false at $a$. Such a clause is not a tautology. Suppose $C_a$ has no literal on the variable $x_i$. Flip the $i$th coordinate of $a$ to obtain $a'$. The truth values of the literals of $C_a$ are the same at $a'$ as at $a$, so $C_a$ is false at $a'$ as well. But $a'$ has an odd number of ones, so $f(a')=1$ and $a'$ is a model of $F$, which contradicts the falsity of the clause $C_a$ at $a'$. Hence $C_a$ has a literal on every variable, so it has width $n$ and is false at exactly one point, namely $a$. Different even points $a$ therefore give different clauses $C_a$. There are $2^{n-1}$ points with an even number of ones, so $F$ has at least $2^{n-1}$ clauses. $\square$

**Example P8.9.8.** For $n=3$ the even points are $000,011,101,110$, and a formula for parity must contain the four clauses $x_1\lor x_2\lor x_3$, $x_1\lor\bar x_2\lor\bar x_3$, $\bar x_1\lor x_2\lor\bar x_3$ and $\bar x_1\lor\bar x_2\lor x_3$; these four already have the right models.

**Example P8.9.9.** For $n=20$ the theorem asks for at least $2^{19}=524288$ clauses, although the function is the sum of twenty bits.

Parity is a plain function, so a formula that needs half a million clauses for it is a poor tool unless something is added. The addition is the subject of the next part.

### Proof

The remedy for parity is to let the formula talk about the intermediate values of the computation. A formula with extra variables $y_1,\dots,y_k$ that the user does not care about can be much shorter than any formula on the original variables alone, so long as the extra variables never change which values of the original variables are allowed.

**Definition P8.9.10 (encoding).** Let $S\subseteq\{0,1\}^n$ be a set of points, the *constraint*. A formula $G$ over $x_1,\dots,x_n$ and further variables $y_1,\dots,y_k$ *encodes* $S$ if for each $a\in\{0,1\}^n$ there is an assignment of the $y_j$ that, together with $a$, satisfies $G$ if and only if $a\in S$.

Node: none · Lean: not yet stated

The two simplest constraints show the idea. The constraint *at least one* of $x_1,\dots,x_n$ is the single clause $\{x_1,\dots,x_n\}$, with no new variable. The constraint *at most one* has an obvious encoding with no new variable either, and a cleverer one that uses $n-1$ new variables.

**Example P8.9.11.** The pairwise encoding of at most one of $x_1,\dots,x_n$ consists of the clauses $\bar x_i\lor\bar x_j$ for all $i<j$. It forbids each pair, so a point with two ones violates a clause, and a point with at most one $1$ violates none. It has $\binom n2$ clauses.

**Example P8.9.12.** Together with the clause $x_1\lor\dots\lor x_n$ the pairwise clauses encode *exactly one*. For $n=4$ this is one clause of width $4$ and six clauses of width $2$. The direct encoding of colouring in Section 5.4 is built from this pattern: an exactly-one constraint on the colours of each vertex, and one clause for each edge and each colour.

The pairwise encoding grows with the square of $n$. A chain of new variables brings the growth down to a multiple of $n$. Let $s_i$ say "some $x_j$ with $j\le i$ is true".

**Theorem P8.9.13 (the sequential encoding of at most one).** Let $n\ge2$ and let $s_1,\dots,s_{n-1}$ be new variables. The $3n-4$ clauses
$$\bar x_1\lor s_1,\qquad \bar x_i\lor s_i,\quad \bar s_{i-1}\lor s_i,\quad \bar x_i\lor\bar s_{i-1}\ \ (2\le i\le n-1),\qquad \bar x_n\lor\bar s_{n-1}$$
encode the constraint that at most one of $x_1,\dots,x_n$ is true. A point with all $x_i=0$ extends to exactly $n$ models, and a point with exactly one $x_j=1$ extends to exactly one.

Node: none · Lean: not yet stated

The clauses read as implications: $x_i\to s_i$ and $s_{i-1}\to s_i$ say that $s_i$ is true once any earlier variable is true, and $x_i\to\bar s_{i-1}$ says that $x_i$ may not be true when an earlier one was. So the proof has to show that the $s_i$ are forced upward from the first true $x$ and that a second true $x$ meets a true $s$.

*Proof.* The count of clauses is $1+3(n-2)+1=3n-4$. Let an assignment of all variables satisfy the clauses and suppose $x_j=1$ and $x_k=1$ with $j<k$. The clauses $\bar x_j\lor s_j$ and $\bar s_{i-1}\lor s_i$ give $s_j=1$ and then $s_{k-1}=1$ by following the chain $s_j\to s_{j+1}\to\dots\to s_{k-1}$ (empty if $k-1=j$). But the clause $\bar x_k\lor\bar s_{k-1}$ (for $k=n$ the last clause) then fails, which is absurd. So at most one $x$ is true. Now let $x$ have at most one true variable. If $x$ has exactly one, $x_j=1$, any model has $s_i=1$ for $i\ge j$ by the chain just described, and $s_{j-1}=0$ by the clause $\bar x_j\lor\bar s_{j-1}$ (nothing to show when $j=1$); then the chain clauses $\bar s_{i-1}\lor s_i$ read backward give $s_i=0$ for all $i<j$. Setting $s_i=1$ exactly for $i\ge j$ does satisfy all clauses, since each $x_i$ with $i\ne j$ is $0$ and satisfies its clauses, and the clauses for $x_j$ hold by $s_j=1$ and $s_{j-1}=0$. So the extension is unique. If all $x_i=0$, the clauses with $\bar x_i$ are satisfied, and the remaining ones are $\bar s_{i-1}\lor s_i$, which say $s_1\le s_2\le\dots\le s_{n-1}$. There are $n$ such sequences of bits, one for each position at which the sequence jumps from $0$ to $1$, or none. $\square$

**Example P8.9.14.** For $n=5$ the sequential encoding has $11$ clauses and $4$ new variables, while the pairwise encoding has $10$ clauses. For $n=6$ they have $14$ and $15$ clauses. So the sequential encoding is shorter exactly from $n=6$ on, and by $n=100$ it has $296$ clauses against $4950$. Section 9.3 shows that unit propagation on the sequential encoding still sets all the other variables false as soon as one is true.

**Example P8.9.15.** For $n=4$ the clauses are $\bar x_1\lor s_1$, $\bar x_2\lor s_2$, $\bar s_1\lor s_2$, $\bar x_2\lor\bar s_1$, $\bar x_3\lor s_3$, $\bar s_2\lor s_3$, $\bar x_3\lor\bar s_2$ and $\bar x_4\lor\bar s_3$. The point $x=(0,1,0,1)$ has no extension: $x_2=1$ forces $s_2=s_3=1$ and then $\bar x_4\lor\bar s_3$ fails.

For an arbitrary constraint, such as a whole circuit, the same idea gives the Tseitin transformation. Give a name to the output of each gate, and write one small group of clauses saying that the name has the value the gate would compute.

**Definition P8.9.16 (gate clauses).** Let $u$ and $v$ be literals and let $g$ be a variable different from their variables. The *gate clauses* of $g=u\land v$, of $g=u\lor v$ and of $g=u\oplus v$ are the following clauses, three, three and four in number.

- For $g=u\land v$: $\bar g\lor u$, $\bar g\lor v$, $g\lor\bar u\lor\bar v$.
- For $g=u\lor v$: $g\lor\bar u$, $g\lor\bar v$, $\bar g\lor u\lor v$.
- For $g=u\oplus v$: $\bar g\lor u\lor v$, $\bar g\lor\bar u\lor\bar v$, $g\lor\bar u\lor v$, $g\lor u\lor\bar v$.

Node: none · Lean: not yet stated

**Example P8.9.17.** Take $g=u\land v$. The first two clauses say that $g$ may be true only if both $u$ and $v$ are, and the third says that $g$ must be true if both are. For $u=1,v=0$ the second clause $\bar g\lor v$ forces $g=0$, and the other two clauses are then satisfied by $\bar g$ and by $\bar v$.

**Example P8.9.18.** Take $g=u\oplus v$ and $u=v=1$. The clause $\bar g\lor\bar u\lor\bar v$ forces $g=0$, and the other three clauses hold by $\bar g$, by $u$ and by $v$. The only assignment of $g$ is therefore $g=0=1\oplus1$.

These examples suggest the general fact: the gate clauses of a gate are satisfied exactly when the variable $g$ equals the value of the gate. This is checked by listing the eight rows once (Exercise 9.1-5 asks for the XOR rows). It leads to the theorem.

**Theorem P8.9.19 (the Tseitin encoding).** Let a circuit have the inputs $x_1,\dots,x_n$ and the gates $g_1,\dots,g_m$, where $g_j=u_j\ \circ_j\ v_j$ with $\circ_j\in\{\land,\lor,\oplus\}$ and $u_j,v_j$ literals on the inputs or on the earlier gates $g_1,\dots,g_{j-1}$. Let $T$ be the formula made of the gate clauses of all gates together with the unit clause $\{g_m\}$. Then for each point $a\in\{0,1\}^n$ the following holds: if the circuit outputs $1$ on $a$, there is exactly one assignment of $g_1,\dots,g_m$ that, with $a$, satisfies $T$, and if it outputs $0$ there is none. Hence $T$ encodes the set of inputs on which the circuit outputs $1$, the number of models of $T$ equals the number of such inputs, and $T$ has at most $4m+1$ clauses.

Node: none · Lean: not yet stated

The point of the theorem is the word *exactly*. The extension is unique because each gate variable has its value forced by the earlier ones, and that is what keeps the number of models the same: nothing is lost and nothing is multiplied.

*Proof.* Fix $a$. Suppose an assignment of the gates satisfies all gate clauses. The gate clauses of $g_1$ mention only $g_1$ and the inputs, and they are satisfied exactly when $g_1$ has the value of $u_1\circ_1v_1$ at $a$ (the rows of the three tables, which the examples show for $\land$ and $\oplus$; the case $\lor$ is the same with the roles of $0$ and $1$ exchanged). So $g_1$ has the value that the circuit computes. Suppose that $g_1,\dots,g_{j-1}$ have the values of the circuit. Then $u_j$ and $v_j$ have the values of the circuit, and the gate clauses of $g_j$ force $g_j$ to the value of $u_j\circ_jv_j$. By induction the assignment is the computation of the circuit, so it is unique, and it exists. The unit clause $\{g_m\}$ holds exactly when the output is $1$. Each gate contributes at most four clauses, which gives $4m+1$. $\square$

**Example P8.9.20.** Encode the circuit for $(x\land y)\lor(\bar x\land z)$, which outputs $y$ when $x=1$ and $z$ when $x=0$. The gates are $g_1=x\land y$, $g_2=\bar x\land z$ and $g_3=g_1\lor g_2$. The formula $T$ has $3+3+3+1=10$ clauses over $6$ variables:
$$\bar g_1\lor x,\ \bar g_1\lor y,\ g_1\lor\bar x\lor\bar y;\quad \bar g_2\lor\bar x,\ \bar g_2\lor z,\ g_2\lor x\lor\bar z;\quad g_3\lor\bar g_1,\ g_3\lor\bar g_2,\ \bar g_3\lor g_1\lor g_2;\quad g_3.$$
The inputs on which the circuit outputs $1$ are $001,011,110,111$, and $T$ has exactly four models, one over each of them.

**Example P8.9.21.** The parity of $x_1,\dots,x_n$ is the chain $g_1=x_1\oplus x_2$, $g_2=g_1\oplus x_3$, $\dots$, $g_{n-1}=g_{n-2}\oplus x_n$, so the theorem gives $4(n-1)+1=4n-3$ clauses and $n-1$ new variables, against the $2^{n-1}$ clauses that every formula without new variables needs. For $n=5$ the two counts are $17$ and $16$, and for $n=6$ they are $21$ and $32$, so the chain wins from $n=6$ on. For $n=20$ it uses $77$ clauses against $524288$.

### Examples

An encoding is easiest to trust when its models can be counted. The next two examples carry out the counts that the theorems promise.

**Example P8.9.22.** A café offers four set menus, and a table of guests must be served exactly one of the four. Let $x_i=1$ mean that menu $i$ is served. The constraint is exactly one of $x_1,\dots,x_4$, with the pairwise encoding: the clause $x_1\lor x_2\lor x_3\lor x_4$ and the six clauses $\bar x_i\lor\bar x_j$, seven in all and four models. With the sequential encoding for the at-most-one part, the constraint becomes $1+8=9$ clauses over $7$ variables, and the models are again four, since each point with one $1$ has one extension and the point $0000$ is excluded by the clause $x_1\lor\dots\lor x_4$.

**Example P8.9.23.** For $n=3$ the sequential encoding of at most one has $5$ clauses over $5$ variables. The $2^3=8$ points of $x$ split into the three points with one $1$, with one extension each, the point $000$ with $3$ extensions, and four points with two or more $1$s with none, so the encoding has $3+3=6=2n$ models. For every $n$ the theorem gives $n$ models over the zero point and $n$ more over the points with one $1$, so $2n$ models in all.

### Exercises

Exercises 1 and 2 use the definitions and the first theorem, and Exercise 2 is a counting fact that Section 9.2 puts to use. Exercise 3 is the best test of the proof of the sequential encoding: it makes the new variables exact, so that the count of models comes out as in the Tseitin theorem. Exercises 4 and 6 give another encoding of at-most-one and one of at-most-two. Exercises 5 and 8 test the Tseitin theorem, and Exercise 9 asks the reader to design a small encoding.

1. [10] Write the formula $F_f$ of the theorem for $f(a_1,a_2)=1$ exactly when $a_1\ne a_2$, and compare it with the formula for $a_1=a_2$.
2. [M20] Show that a nontautological clause of width $k$ over $n$ variables is false at exactly $2^{n-k}$ assignments. Deduce that a formula over $n$ variables with all clauses nontautological of width $k$ and fewer than $2^k$ clauses is satisfiable.
3. [M22] Add to the $3n-4$ clauses of the sequential encoding the clauses $\bar s_1\lor x_1$, $\bar s_i\lor s_{i-1}\lor x_i$ for $2\le i\le n-1$, and $s_{n-1}\lor x_n$. Show that in every model $s_i=1$ exactly when one of $x_1,\dots,x_i$ is true, that the $4n-4$ clauses encode exactly one of $x_1,\dots,x_n$ with clauses of width at most $3$, and that they have exactly $n$ models.
4. [M20] The bitwise encoding of at most one of $x_1,\dots,x_n$ uses $k=\lceil\log_2n\rceil$ new variables $b_1,\dots,b_k$ and the clauses $\bar x_i\lor b_t$ if bit $t$ of $i-1$ is $1$, and $\bar x_i\lor\bar b_t$ if it is $0$, for all $i$ and $t$. Show that it encodes at most one and count its clauses.
5. [M20] Check that the four gate clauses of $g=u\oplus v$ are satisfied exactly when $g=u\oplus v$, and show that no formula over $g,u,v$ with three clauses has the same models.
6. [M30] The counter encoding of at most two of $x_1,\dots,x_n$ uses variables $s_{i,j}$ for $1\le i\le n-1$ and $j=1,2$, where $s_{i,j}$ stands for "at least $j$ of $x_1,\dots,x_i$ are true". Write down clauses that make this precise, count them, and prove that they encode at most two.
7. [M15] Show that $F\models C$ if and only if the formula $F$ together with the unit clauses $\{\bar\ell\}$ for $\ell\in C$ is unsatisfiable.
8. [M25] Two circuits with the same inputs compute the same function if and only if a certain formula is unsatisfiable. Give the formula by using the Tseitin theorem and one more XOR gate.
9. [M25] A group of $k$ people must be placed into $r$ rooms, each person in exactly one room, and two named people must not share a room. Encode this with the variables $p_{ij}$, state the number of clauses, and give the number of models for $k=3,r=2$ with one forbidden pair.

### Lean

Neither Mathlib nor the project has a library of formulas in clause form. The file `Mathlib/Tactic/Sat/FromLRAT.lean` does contain literals, clauses as lists of literals and formulas as lists of clauses, but only as the internal machinery of the `lrat_proof` command, which turns a certificate from an external solver into a Lean proof; they are meta definitions of a tactic, not statements that a reader can cite, and they belong to the subject of Chapter 10 rather than to this section. The definitions of this section, the normal form, the lower bound for parity, the sequential encoding and the Tseitin encoding are not stated in Lean yet.

### Notes and history

Satisfiability as the central problem of the search for models is treated in TAOCP Section 7.2.2.2, which also contains the encodings and many examples of them. The transformation of a circuit to clauses by a name for each gate is due to Tseitin (1968, written in Russian and reprinted in English later). The lower bound for the length of the formulas of parity is classical and follows from the argument given above. The sequential encoding of at most one is one of a family of counter encodings; a sequential counter for at most $k$ was published by Sinz in 2005. `BHvMW21` has a chapter on encodings that compares the sizes and the propagation strength of the many encodings of the same constraint, and one on the early history of the problem.
