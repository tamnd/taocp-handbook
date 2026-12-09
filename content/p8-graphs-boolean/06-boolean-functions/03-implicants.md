---
title: Implicants and the minimal DNF
follows: "7.1.1"
sources: [CrHa11, Knu11]
reads_with: [CrHa11:2, CrHa11:3]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Implicants and the minimal DNF

### Statement

The canonical DNF of $x_1 \vee x_2 \vee x_3$ has seven terms of three literals, while a DNF of three terms of one literal each exists. Finding a short DNF is the problem of this section, and it has a clean structure: the terms of a short DNF can be taken from a fixed set, the prime implicants, which can be computed, and what remains is a covering problem in which a set of true points is to be covered by as few prime implicants as possible.

**Definition P8.6.58 (implicant and prime implicant).** A term $t$ without a clash is an *implicant* of $f$ if $t \le f$, that is, if every point at which $t$ is $1$ is a true point of $f$. An implicant is *prime* if deleting any one of its literals leaves a term that is not an implicant. For terms $s$ and $t$ say that $s$ *absorbs* $t$ if every literal of $s$ is a literal of $t$; then $t \le s$.

Node: none · Lean: not yet stated

In the picture of the previous section the implicants of $f$ are the subcubes that lie inside the set $T(f)$ of true points, and the prime implicants are the largest ones, those that lie in no larger subcube inside $T(f)$. Deleting a literal doubles the number of points of the term.

**Example P8.6.59.** For $\mathrm{maj}$ the term $x_1 x_2$ is a prime implicant, since it is true at $110$ and $111$, both true points, while deleting $x_1$ gives $x_2$, which is $1$ at the false point $010$, and deleting $x_2$ gives $x_1$, which is $1$ at $100$. The term $x_1 x_2 x_3$ is an implicant but not a prime one: deleting $x_3$ leaves the implicant $x_1 x_2$. Here $x_1 x_2$ absorbs $x_1 x_2 x_3$.

**Example P8.6.60.** For $x_1 \oplus x_2$ with $n = 2$ the true points are $01$ and $10$. The terms $\bar x_1 x_2$ and $x_1 \bar x_2$ are implicants, and they are prime because deleting a literal gives $x_2$, $\bar x_1$, $\bar x_2$ or $x_1$, each true at a false point. The function has no other prime implicant.

Every implicant lies inside a prime one, and then every function is the disjunction of its prime implicants.

**Theorem P8.6.61 (prime implicants).** Each implicant $t$ of $f$ is absorbed by a prime implicant of $f$. Hence $f$ is the disjunction of all its prime implicants.

Node: none · Lean: not yet stated

*Proof.* Delete literals from $t$ one at a time as long as the term remains an implicant. A term has finitely many literals, so the process stops, at an implicant from which no literal can be deleted. This is a prime implicant $p$, and every literal of $p$ is a literal of $t$, so $p$ absorbs $t$. Each prime implicant is at most $f$, so the disjunction of the prime implicants is at most $f$. Conversely, for a true point $q$ the minterm $m_q$ is an implicant, so a prime implicant absorbs it, and that prime implicant is $1$ at $q$. Hence the disjunction is $1$ at every true point of $f$. $\square$

**Example P8.6.62.** The function $\mathrm{ite}(x_1, x_2, x_3)$ has the prime implicants $x_1 x_2$, $\bar x_1 x_3$ and $x_2 x_3$. The last is true at $011$ and $111$; its two points lie in the first two terms, so the disjunction of all three is the same function as the disjunction of the first two. A prime implicant can be superfluous.

**Example P8.6.63.** The function $x_1 \oplus x_2 \oplus x_3$ has no implicant with fewer than three literals, since any term with fewer literals is true at two points that differ in an omitted variable and so at a point of each parity. So its four true points are its four prime implicants, the four minterms.

Given a DNF of $f$ the prime implicants can be found by a kind of resolution. When two terms clash in exactly one variable, $s = x A$ and $t = \bar x B$, their product $AB$ lies inside $s \vee t$: at a point where $A$ and $B$ are both $1$ either $x$ is $1$ and $s$ holds, or $x$ is $0$ and $t$ holds.

**Definition P8.6.64 (consensus).** Let $s = x_i A$ and $t = \bar x_i B$ be terms, where $A$ and $B$ contain no literal of the variable $x_i$ and no clash between them. The term $AB$ is the *consensus* of $s$ and $t$. Two terms that clash in no variable, or in two or more, have no consensus.

Node: none · Lean: not yet stated

**Example P8.6.65.** The consensus of $x_1 x_2$ and $\bar x_1 x_3$ is $x_2 x_3$, and the consensus of $x_1 x_2 \bar x_4$ and $\bar x_2 x_4$ does not exist, because the two terms clash in $x_2$ and in $x_4$.

**Example P8.6.66.** The consensus of $x_1 \bar x_3$ and $\bar x_1 \bar x_2$ is $\bar x_2 \bar x_3$, and the consensus of $x_1$ and $\bar x_1$ is the empty term $1$, which says that $x_1 \vee \bar x_1$ is the constant $1$.

The consensus is an implicant of the disjunction of the two terms, and absorption removes a term that another term makes superfluous. Applying the two operations as long as they apply computes the prime implicants.

**Theorem P8.6.67 (the method of consensus).** Let $F$ be a set of terms whose disjunction is $f$. Apply the following two operations in any order, until neither applies.

1. *Absorption.* If $s \ne t$ are in $F$ and $s$ absorbs $t$, delete $t$.
2. *Consensus.* If $s, t \in F$ have a consensus $c$ and no term of $F$ absorbs $c$, add $c$ to $F$.

The process stops after at most $3^n$ additions, and the final $F$ is the set of prime implicants of $f$.

Node: none · Lean: not yet stated

The proof has three parts: the disjunction never changes, the process stops, and when it stops every implicant is absorbed by a term of $F$. The last part is an induction on the number of variables that an implicant does not mention, and it is where the consensus is needed.

*Proof.* Both operations keep the disjunction of $F$ equal to $f$: a deleted term lies below the term that absorbs it, and the consensus of two terms lies below their disjunction. So each term of $F$ stays an implicant of $f$. For the stop, let $U$ be the set of terms that are absorbed by some term of $F$ (including the terms of $F$ themselves). Absorption does not change $U$, because the deleted term is absorbed by a term that stays, which absorbs everything that the deleted term absorbed. A consensus step adds a term $c$ that is not in $U$, and so makes $U$ larger. A set of terms without a clash has $3^n$ elements, so there are at most $3^n$ additions, and between additions absorption deletes at most as many terms as there are. Now let $F$ be the final set. It has no pair $s \ne t$ with $s$ absorbing $t$, and for each consensus $c$ of two terms of $F$ some term of $F$ absorbs $c$.

The heart of the proof is the claim that each implicant $t$ of $f$ is absorbed by a term of the final $F$. Induct on $n - |t|$, the number of variables that do not occur in $t$. If $|t| = n$, then $t = m_q$ for a point $q$ with $f(q) = 1$; since the disjunction of $F$ is $f$, some term $s \in F$ is $1$ at $q$, and then every literal of $s$ is a literal of $m_q$, so $s$ absorbs $t$. If $|t| < n$, choose a variable $x_i$ that does not occur in $t$. Then $t x_i$ and $t \bar x_i$ are implicants with more literals, so by induction there are $s_1, s_2 \in F$ absorbing them. If $s_1$ does not contain $x_i$, then all its literals are in $t$ and $s_1$ absorbs $t$, and likewise for $s_2$ and $\bar x_i$. Otherwise $s_1 = x_i A$ and $s_2 = \bar x_i B$ with all literals of $A$ and $B$ in $t$. These two terms have the consensus $AB$, whose literals are in $t$, and by the property of the final set some term of $F$ absorbs $AB$ and hence absorbs $t$.

Now let $p$ be a prime implicant. By the claim some $s \in F$ absorbs $p$. The term $s$ is an implicant, and if it had fewer literals than $p$, deleting a literal of $p$ that is not in $s$ would still leave a term absorbed by $s$ and below $f$, contradicting that $p$ is prime. So $s = p$ and $p \in F$. Conversely let $t \in F$. It is an implicant, so by Theorem P8.6.61 a prime implicant $p$ absorbs $t$, and by what was just shown $p \in F$. Since no term of $F$ absorbs another, $p = t$, and $t$ is prime. $\square$

**Example P8.6.68.** Take the function $f$ with the table $11011011$, true at $000, 001, 011, 100, 110, 111$, and start from the DNF $\bar x_1 \bar x_2 \vee x_1 \bar x_3 \vee x_2 x_3$ of three terms. The consensus of $\bar x_1 \bar x_2$ and $x_1 \bar x_3$ is $\bar x_2 \bar x_3$, that of $x_1 \bar x_3$ and $x_2 x_3$ is $x_1 x_2$, and that of $\bar x_1 \bar x_2$ and $x_2 x_3$ is $\bar x_1 x_3$. None of the three is absorbed, so all are added. Among the six terms every consensus that exists is already present: for instance $\bar x_2 \bar x_3$ and $\bar x_1 x_3$ give $\bar x_1 \bar x_2$. The process stops with six terms, and the function has exactly six prime implicants, each with two literals.

**Example P8.6.69.** For $\mathrm{ite}(x_1, x_2, x_3)$ the start $x_1 x_2 \vee \bar x_1 x_3$ has the consensus $x_2 x_3$, which is added. Then the three terms have no new consensus, since $x_1 x_2$ and $x_2 x_3$ do not clash, and likewise $\bar x_1 x_3$ and $x_2 x_3$. The process stops with the three prime implicants found before.

The prime implicants answer which terms may be used. To choose among them, observe that nothing is lost by using only prime implicants.

**Definition P8.6.70 (minimum DNF).** The *cost* of a DNF is its number of terms; among DNFs of equal cost the one with fewer literals is better. A *minimum DNF* of $f$ is a DNF of least cost.

Node: none · Lean: not yet stated

**Example P8.6.71.** The function $\mathrm{maj}$ has the minimum DNF $x_1 x_2 \vee x_1 x_3 \vee x_2 x_3$ with three terms, since a term with $k$ literals has $2^{3-k}$ points, so a term inside $T(\mathrm{maj})$ has at most two points, and the four true points $011, 101, 110, 111$ need at least two terms. Two terms would have to be two disjoint edges, and the edges inside $T(\mathrm{maj})$ are $-11$, $1{-}1$ and $11{-}$, which pairwise share a point.

**Example P8.6.72.** For $x_1 \oplus x_2$ the only DNF of two terms is $\bar x_1 x_2 \vee x_1 \bar x_2$, so it is the minimum DNF.

**Theorem P8.6.73 (minimum DNFs use prime implicants).** Every function $f$ has a minimum DNF all of whose terms are prime implicants. More exactly, if a DNF of $f$ has $m$ terms and $\ell$ literals, replacing each term by a prime implicant that absorbs it gives a DNF of $f$ with at most $m$ terms and at most $\ell$ literals.

Node: none · Lean: not yet stated

*Proof.* Each term $t$ of a DNF of $f$ is below the disjunction, which is $f$, so $t$ is an implicant. By Theorem P8.6.61 a prime implicant $p_t$ absorbs $t$, so it has at most as many literals as $t$, and $t \le p_t \le f$. The disjunction of the $p_t$ is therefore at least the disjunction of the $t$, which is $f$, and at most $f$. Dropping repeated terms cannot raise the number of terms or the number of literals. $\square$

**Example P8.6.74.** The canonical DNF of $\mathrm{maj}$ has four terms of three literals. Replacing each minterm by a prime implicant that absorbs it, for instance $x_1 x_2 \bar x_3$ and $x_1 x_2 x_3$ by $x_1 x_2$, $\bar x_1 x_2 x_3$ by $x_2 x_3$ and $x_1 \bar x_2 x_3$ by $x_1 x_3$, gives the three distinct terms $x_1 x_2$, $x_1 x_3$, $x_2 x_3$ after the repeated term is dropped.

**Example P8.6.75.** In the DNF $x_1 x_2 \vee \bar x_1 x_3$ of the multiplexer both terms are already prime, and the DNF is unchanged. The theorem does not say that a minimum DNF uses all prime implicants; $x_2 x_3$ is prime and is not needed.

What remains is the choice of a smallest set of prime implicants whose union contains $T(f)$, a covering problem.

**Definition P8.6.76 (covering table and essential prime implicant).** The *covering table* of $f$ has a row for each prime implicant and a column for each true point, with an entry $\times$ where the prime implicant is $1$ at the point. A DNF made of prime implicants is a *cover*: a set of rows with a $\times$ in every column. A prime implicant is *essential* if some column has a $\times$ in its row and in no other row.

Node: none · Lean: not yet stated

**Example P8.6.77.** For the multiplexer the true points are $001, 011, 110, 111$ and the table is the following.

| | 001 | 011 | 110 | 111 |
|---|---|---|---|---|
| $x_1 x_2$ | | | $\times$ | $\times$ |
| $\bar x_1 x_3$ | $\times$ | $\times$ | | |
| $x_2 x_3$ | | $\times$ | | $\times$ |

The column $001$ has a single $\times$, in the row $\bar x_1 x_3$, and the column $110$ has a single $\times$, in the row $x_1 x_2$, so these two prime implicants are essential. They cover all four columns, and the row $x_2 x_3$ is not needed.

**Example P8.6.78.** For $x_1 \oplus x_2$ both rows are essential, each with a column of its own.

**Theorem P8.6.79 (essential prime implicants).** Each cover contains every essential prime implicant. If the essential prime implicants cover all true points, they form the unique minimum DNF made of prime implicants.

Node: none · Lean: not yet stated

*Proof.* A column that has a $\times$ in only one row can be covered only by that row, so each cover contains the row. If the essential rows cover every column, each cover contains them and so has at least as many terms, and a set that is contained in every cover and is itself a cover is the only minimum cover. $\square$

**Example P8.6.80.** The theorem replaces the counting argument of Example P8.6.71. In the covering table of $\mathrm{maj}$ the column $011$ has its only $\times$ in the row $x_2 x_3$, the column $101$ in the row $x_1 x_3$ and the column $110$ in the row $x_1 x_2$. So all three prime implicants are essential, they also cover the column $111$, and $x_1 x_2 \vee x_1 x_3 \vee x_2 x_3$ is the only minimum DNF of $\mathrm{maj}$ made of prime implicants. For the multiplexer the same reasoning gives the unique minimum cover $\{x_1 x_2, \bar x_1 x_3\}$.

**Example P8.6.81.** When the essential rows leave some columns uncovered, the theorem says nothing about how to cover them, and the choice among the remaining rows becomes a genuine search. The run of Example P8.6.85 below meets this case after three essential rows, and the table of Example P8.6.86 has no essential row at all.

### Proof

The method of consensus needs a DNF to start from, and the method of Quine and McCluskey starts from the truth table. It builds the prime implicants level by level, from the cubes of one point to the cubes of two points, four points, and so on, and the correctness proof says that nothing is lost by doing this.

**Algorithm P8.6.82 (Quine and McCluskey).** The input is the set of true points of $f$, written as strings of $n$ bits. Put the strings in the list $L_0$. For $j = 0, 1, \dots$: for each pair in $L_j$ whose strings differ in exactly one place, where both have a bit and not a dash, put in $L_{j+1}$ the string with a dash in that place (listed once), and mark both strings of the pair as used. Stop when $L_{j+1}$ is empty. The prime implicants are the unmarked strings in all lists.

Node: none · Lean: not yet stated

Two strings that differ in one place have counts of ones that differ by exactly $1$, so only the strings in neighbouring groups of $L_j$, sorted by the count of ones, need to be compared.

**Theorem P8.6.83 (correctness of the tabular method).** The list $L_j$ consists of all implicants of $f$ with exactly $j$ dashes, and the unmarked strings are exactly the prime implicants.

Node: none · Lean: not yet stated

*Proof.* Induct on $j$. The list $L_0$ has the strings of the true points, which are the implicants without dashes. Let $L_j$ be all implicants with $j$ dashes. If two strings of $L_j$ are combined, the new string with $j + 1$ dashes is the union of two subcubes inside $T(f)$, so it is an implicant. Conversely let $t$ be an implicant with $j + 1$ dashes and let $i$ be a place of a dash. Replacing the dash by $0$ and by $1$ gives two implicants with $j$ dashes, which are in $L_j$ and differ only in place $i$, so they combine to $t$, which is in $L_{j+1}$. Now an implicant $t$ with $j$ dashes is not prime exactly when deleting a literal gives an implicant $t'$ with $j + 1$ dashes. Then $t$ is one of the two halves of $t'$ and is marked by the combination that produces $t'$. Conversely a marked string is a half of an implicant with one more dash and so is not prime. $\square$

**Example P8.6.84.** Let $f$ be the function of four variables whose true points are those of the indices $0, 2, 3, 4, 5, 9, 10, 11, 12, 14$. The list $L_0$, in groups by the count of ones, and the lists $L_1$ and $L_2$ with the pairs that produce each string are as follows.

| ones | $L_0$ | | $L_1$ | from |
|---|---|---|---|---|
| 0 | 0000 | | 00-0 | 0000, 0010 |
| 1 | 0010, 0100 | | 0-00 | 0000, 0100 |
| 2 | 0011, 0101, 1001, 1010, 1100 | | 001- | 0010, 0011 |
| 3 | 1011, 1110 | | -010 | 0010, 1010 |
| | | | -011 | 0011, 1011 |
| | | | 010- | 0100, 0101 |
| | | | -100 | 0100, 1100 |
| | | | 10-1 | 1001, 1011 |
| | | | 101- | 1010, 1011 |
| | | | 1-10 | 1010, 1110 |
| | | | 11-0 | 1100, 1110 |

The list $L_2$ has the single string $-01-$, which comes from the pair $-010, -011$ and also from the pair $001-, 101-$. The strings $-010, -011, 001-, 101-$ are marked, and so are all strings of $L_0$. The unmarked strings are the eight prime implicants $00{-}0$, $0{-}00$, $010{-}$, ${-}100$, $10{-}1$, $1{-}10$, $11{-}0$ and ${-}01{-}$.

**Example P8.6.85.** The covering table of this function has the eight rows and the ten columns.

| | 0 | 2 | 3 | 4 | 5 | 9 | 10 | 11 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|
| $00{-}0$ | $\times$ | $\times$ | | | | | | | | |
| $0{-}00$ | $\times$ | | | $\times$ | | | | | | |
| $010{-}$ | | | | $\times$ | $\times$ | | | | | |
| ${-}100$ | | | | $\times$ | | | | | $\times$ | |
| $10{-}1$ | | | | | | $\times$ | | $\times$ | | |
| $1{-}10$ | | | | | | | $\times$ | | | $\times$ |
| $11{-}0$ | | | | | | | | | $\times$ | $\times$ |
| ${-}01{-}$ | | $\times$ | $\times$ | | | | $\times$ | $\times$ | | |

The columns $3$, $5$ and $9$ have a single $\times$, so ${-}01{-}$, $010{-}$ and $10{-}1$ are essential. They cover the columns $2, 3, 4, 5, 9, 10, 11$, and the columns $0, 12, 14$ remain. Column $0$ is covered by $00{-}0$ or $0{-}00$ and no other row, and the columns $12$ and $14$ are both covered by $11{-}0$, which is the only row that covers both. No prime implicant covers $0$ together with $12$ or $14$, so at least two more rows are needed, and $11{-}0$ with either of the two rows for column $0$ is a cover with two. So the minimum DNFs have five terms, and there are exactly two:
$$\bar x_2 x_3 \vee \bar x_1 x_2 \bar x_3 \vee x_1 \bar x_2 x_4 \vee x_1 x_2 \bar x_4 \vee \bar x_1 \bar x_2 \bar x_4, \qquad \bar x_2 x_3 \vee \bar x_1 x_2 \bar x_3 \vee x_1 \bar x_2 x_4 \vee x_1 x_2 \bar x_4 \vee \bar x_1 \bar x_3 \bar x_4.$$
The prime implicant $11{-}0$ is in both minimum DNFs, though it is not essential in the table: the choice was forced only after the essential rows had been taken.

### Examples

**Example P8.6.86 (a covering table with no essential row).** The function with the table $11011011$ of the example of consensus has six prime implicants and six true points, and each true point lies in exactly two of the prime implicants.

| | 000 | 001 | 011 | 100 | 110 | 111 |
|---|---|---|---|---|---|---|
| $\bar x_1 \bar x_2$ | $\times$ | $\times$ | | | | |
| $\bar x_1 x_3$ | | $\times$ | $\times$ | | | |
| $x_2 x_3$ | | | $\times$ | | | $\times$ |
| $x_1 x_2$ | | | | | $\times$ | $\times$ |
| $x_1 \bar x_3$ | | | | $\times$ | $\times$ | |
| $\bar x_2 \bar x_3$ | $\times$ | | | $\times$ | | |

No row is essential. Choosing a row forces its neighbours in the cycle of the rows, in which each row has a column in common with the next. Two covers with three terms exist: the rows $\bar x_1 \bar x_2$, $x_2 x_3$, $x_1 \bar x_3$ and the rows $\bar x_1 x_3$, $x_1 x_2$, $\bar x_2 \bar x_3$. Fewer than three rows cannot cover six columns when each row has two $\times$. So the minimum DNF of this function is not unique, and here it has three terms while the function has six prime implicants.

**Example P8.6.87 (the cost of the canonical form).** A DNF for a function of $n$ variables has at most $2^n$ terms in the canonical form, but a minimum DNF may be far shorter, as for $x_1 \vee \cdots \vee x_n$, where the prime implicants are the $n$ variables and the canonical form has $2^n - 1$ minterms. And a minimum DNF may be as long as the canonical form: for the parity every prime implicant is a minterm, and a minimum DNF has $2^{n-1}$ terms by Theorem P8.6.40.

### Exercises

Exercises 1 to 3 run the methods of the section by hand. Exercises 4 and 7 test the proofs of Theorem P8.6.67 and of the correspondence between implicants and implicates, Exercise 6 shows what the cyclic covering table of the last example really is, and Exercise 5 gives a family of functions whose prime implicants are all essential.

1. [10] Find the prime implicants of the function with the truth table $10110111$ by the tabular method and give a minimum DNF.
2. [M15] Show that a term $t$ is an implicant of $f$ if and only if the restriction $f|_\rho$ is the constant $1$, where $\rho$ is the partial assignment that makes every literal of $t$ true.
3. [M20] Start from the DNF $x_1 x_2 \vee \bar x_2 x_3 \vee \bar x_1 \bar x_3 x_4$ and apply the method of consensus until it stops. List the prime implicants.
4. [M22] Show that the absorption steps of Theorem P8.6.67 may be postponed to the end: if only consensus steps are made, each adding a consensus that is not yet in $F$ (even if absorbed), and then absorption is applied once, the same prime implicants result.
5. [M20] Let $f_k$ be the function of $n$ variables that is $1$ when at least $k$ of the variables are $1$, with $1 \le k \le n$. Show that its prime implicants are the $\binom{n}{k}$ products of $k$ of the variables, that all are essential, and find the minimum DNF of $f_k$ for $n = 4$ and $k = 2$.
6. [M25] Suppose that every column of a covering table has exactly two $\times$. Show that choosing a cover is the same as choosing a set of vertices of a graph that meets every edge, where the rows are the vertices and the columns are the edges. Use this for the last example of the section and find the minimum covers of a cycle of $2m$ rows.
7. [M25] A clause $c$ is an *implicate* of $f$ if $f \le c$, and a *prime implicate* is one from which no literal can be deleted. Show that $c$ is an implicate of $f$ if and only if $\bar c$ is an implicant of $\bar f$, and describe how the prime implicants of $\bar f$ give a minimum CNF of $f$.

### Lean

The terms, implicants and the covering problem are not stated in Lean, in the project or in Mathlib. The order of functions used in the definition of an implicant is the order of the Boolean algebra of functions, `Pi.instBooleanAlgebra` in Mathlib, and the finite searches of the examples could be stated with `decide` for a fixed $n$.

### Notes and history

The consensus of two terms appeared in the thesis of Blake in 1937, under the name of the syllogistic result, as the way to find all the prime implicants of a function, and Quine proved the theorem on the consensus in 1952 and named the prime implicants. The tabular method is due to McCluskey in 1956, and the covering problem of the minimum DNF, which is hard in general, is the reason why exact minimisers for large functions are costly. TAOCP Section 7.1.1 treats prime implicants and the consensus, and gives the names of Blake and Quine. `CrHa11` Chapters 2 and 3 treat the same ground.
