---
title: Special classes of Boolean functions
follows: "7.1.1"
sources: [CrHa11, Knu11]
reads_with: [CrHa11:1, CrHa11:2]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Special classes of Boolean functions

### Statement

Most Boolean functions of $n$ variables are shapeless, and the interesting ones come in classes defined by a restriction on the formula or on the set of true points. Four of these classes come back again and again in the later chapters. A function is *monotone* if raising an input never lowers the output. It is *Horn* if it has a CNF in which every clause has at most one positive literal, and *quadratic* if it has a CNF in which every clause has at most two literals. It is *self-dual* if complementing all inputs complements the output. Each of the last three has a second description by a closure property of the set $T(f)$ of true points, and the closure property is the form that is easy to test and to count.

Points of $\{0,1\}^n$ are compared and combined place by place. For points $a$ and $b$ write $a \le b$ if $a_i \le b_i$ for all $i$, write $a \wedge b$ for the point with places $a_i \wedge b_i$, and write $a \vee b$ and $\bar a$ in the same way. The *majority* $\langle abc \rangle$ of three points is the point whose $i$-th place is $\mathrm{maj}(a_i, b_i, c_i)$, that is, $(a \wedge b) \vee (a \wedge c) \vee (b \wedge c)$.

**Definition P8.6.88 (monotone function).** A function $f$ is *monotone* if $a \le b$ implies $f(a) \le f(b)$, that is, if $T(f)$ is closed upward: $a \in T(f)$ and $a \le b$ imply $b \in T(f)$.

Node: none · Lean: not yet stated

**Example P8.6.89.** The functions $x_1 \wedge x_2$, $x_1 \vee x_2$ and $\mathrm{maj}(x_1, x_2, x_3)$ are monotone, and $\bar x_1$ and $x_1 \oplus x_2$ are not. For $n = 2$ there are six monotone functions: $0$, $1$, $x_1$, $x_2$, $x_1 \wedge x_2$ and $x_1 \vee x_2$.

**Example P8.6.90.** A monotone function that is not constant has $f(0 \dots 0) = 0$ and $f(1 \dots 1) = 1$, since every point lies between these two.

A monotone function is determined by the least points of $T(f)$. A set of points no two of which are comparable is an *antichain*. The minimal points of $T(f)$ form an antichain, and every antichain arises in this way.

**Theorem P8.6.91 (monotone functions).** Let $f$ be monotone and let $M$ be the set of minimal points of $T(f)$, the true points that have no smaller true point. Then
$$f = \bigvee_{a \in M} \; \bigwedge_{a_i = 1} x_i ,$$
a DNF with no negated literal, and its terms are exactly the prime implicants of $f$. The map $f \mapsto M$ is a bijection from the monotone functions of $n$ variables to the antichains of $\{0,1\}^n$, so the number $D(n)$ of monotone functions is the number of antichains.

Node: none · Lean: not yet stated

*Proof.* The term $t_a = \bigwedge_{a_i = 1} x_i$ is $1$ at $b$ exactly when $a \le b$. If $a \in T(f)$, then by closure upward $t_a \le f$. Each true point $b$ lies above some minimal true point (a descending chain of true points is finite), so $f(b) = 1$ gives some $t_a$ with $a \in M$ equal to $1$ at $b$. Hence the displayed formula holds. If a term $t_a$ with $a \in M$ lost a literal $x_i$, the new term would be $1$ at the point $a'$ obtained from $a$ by setting $a_i = 0$, and $a'$ is below $a$, so is not a true point; so each $t_a$ is a prime implicant. Conversely let $p$ be a prime implicant of $f$ and let $a$ be the point with $a_i = 1$ exactly for the positive literals $x_i$ of $p$. The point $a$ makes every literal of $p$ true, so $f(a) = 1$, and by closure upward $t_a \le f$. Now $t_a$ is an implicant that absorbs $p$, so $p = t_a$ by primeness. If some $a' < a$ were true, then $t_{a'}$ would be an implicant absorbing $t_a$ with fewer literals, which is impossible; so $a \in M$. Finally, if $M$ is an antichain, the function defined by the formula is monotone with minimal true points $M$, since $a \in M$ is minimal because no other member of $M$ lies below it. So the map is onto, and it is one-to-one by the formula. $\square$

**Example P8.6.92.** For $n = 3$ the antichains of the subsets of $\{1,2,3\}$ number $20$, and so $D(3) = 20$. They are the empty antichain (the function $0$), the antichain $\{\emptyset\}$ (the function $1$), the $7$ singletons $\{S\}$ with $S \ne \emptyset$, which give the products $x_S$, and $11$ antichains with two or three members, such as $\{\{1\}, \{2\}\}$ for $x_1 \vee x_2$ and $\{12, 13, 23\}$ for $\mathrm{maj}$.

**Example P8.6.93.** The numbers $D(0), D(1), \dots$ are the Dedekind numbers, $2, 3, 6, 20, 168, 7581, \dots$. Here $D(4) = 168$ and $D(5) = 7581$. A function is monotone exactly when its restrictions $g = f|_{x_1 = 0}$ and $h = f|_{x_1 = 1}$ are monotone with $g \le h$. So $D(n)$ is the number of pairs $g \le h$ of monotone functions of $n - 1$ variables, and this gives a way to compute the numbers: the $168^2$ pairs of monotone functions of four variables contain exactly $7581$ pairs with $g \le h$.

Any subset of the $\binom{n}{\lfloor n/2 \rfloor}$ points of weight $\lfloor n/2 \rfloor$ is an antichain, so $D(n) \ge 2^{\binom{n}{\lfloor n/2 \rfloor}}$ (Exercise 8), and this lower bound is close to the truth in the exponent: no simple closed formula is known for $D(n)$.

Monotone functions have a second symmetry, and it leads to the next class. Complementing every input and then the output turns a function into another one with a close tie to the first; for a monotone function the new function is again monotone, and the functions that come back to themselves form a class of their own.

**Definition P8.6.94 (dual).** The *dual* of $f$ is $f^d(x_1, \dots, x_n) = \overline{f(\bar x_1, \dots, \bar x_n)}$. A function is *self-dual* if $f^d = f$.

Node: none · Lean: not yet stated

**Example P8.6.95.** The dual of $x_1 \wedge x_2$ is $\overline{\bar x_1 \wedge \bar x_2} = x_1 \vee x_2$, and the dual of $\mathrm{ite}(x_1, x_2, x_3)$ is $\mathrm{ite}(x_1, x_3, x_2)$, as one finds by computing its table. The dual of $\mathrm{maj}$ is $\mathrm{maj}$, so maj is self-dual, and $x_1 \oplus x_2 \oplus x_3$ and each $x_i$ are self-dual.

**Example P8.6.96.** The dual of the parity of four variables is the complement of the parity, because complementing four inputs does not change the parity. So the parity of an even number of variables is not self-dual, and for an odd number $n$ complementing the $n$ inputs complements the parity, so it is self-dual.

**Theorem P8.6.97 (properties of the dual).** The dual satisfies $f^{dd} = f$, $(\bar f)^d = \overline{f^d}$, $(f \wedge g)^d = f^d \vee g^d$ and $(f \vee g)^d = f^d \wedge g^d$. If $f$ is given by a formula in $\wedge$, $\vee$ and negation, then $f^d$ is given by the formula in which $\wedge$ and $\vee$ are exchanged and $0$ and $1$ are exchanged. In particular the dual of a DNF is a CNF with the same literals, and $f$ is monotone if and only if $f^d$ is.

Node: none · Lean: not yet stated

*Proof.* Write $\sigma(x) = \bar x$ for the complement of all places. Then $f^d = \neg \circ f \circ \sigma$, and $f^{dd} = \neg \neg f \sigma \sigma = f$. The identities for $\wedge$ and $\vee$ are De Morgan's laws applied to $\overline{f(\sigma x) \wedge g(\sigma x)}$ and the like. A formula is then dualised by induction on its structure: a variable $x_i$ becomes $\overline{\bar x_i} = x_i$, the negation $\bar g$ becomes $\overline{g^d}$, and the connectives are exchanged by the identities. If $a \le b$ then $\sigma b \le \sigma a$, so $f$ monotone gives $f(\sigma b) \le f(\sigma a)$ and hence $f^d(a) \le f^d(b)$. The reverse follows from $f^{dd} = f$. $\square$

A self-dual function takes opposite values at the two points of each pair $\{x, \bar x\}$, so it is determined by its values at one point of each pair.

**Theorem P8.6.98 (self-dual functions).** A function $f$ is self-dual if and only if $f(\bar x) = \overline{f(x)}$ for all $x$. For $n \ge 1$ the number of self-dual functions is $2^{2^{n-1}}$, and their truth tables are the strings $w \bar w^R$, where $w$ has $2^{n-1}$ bits, $\bar w^R$ is $w$ reversed and complemented. Each self-dual function has the form $x_1 h \vee \bar x_1 \bar h'$, where $h = f|_{x_1 = 1}$ and $h'$ is $h$ with all inputs complemented.

Node: none · Lean: not yet stated

*Proof.* The first sentence is the definition. The points $x$ and $\bar x$ are the points with indices $k$ and $2^n - 1 - k$, so they pair the first half $0 \le k < 2^{n-1}$ (where $x_1 = 0$) with the second half, in reverse order. A self-dual $f$ is given by any choice of the $2^{n-1}$ values on the first half, and each choice defines one by $f(2^n - 1 - k) = 1 - f(k)$; the table has the shape $w \bar w^R$. There are $2^{2^{n-1}}$ choices. For the last form, $f|_{x_1 = 1}(y) = f(1, y) = \overline{f(0, \bar y)}$, so $f|_{x_1 = 0}(y) = \overline{h(\bar y)}$, and Shannon's expansion gives the form. $\square$

**Example P8.6.99.** For $n = 2$ the four self-dual functions have the tables $0011$, $0101$, $1010$, $1100$, namely $x_1$, $x_2$, $\bar x_2$ and $\bar x_1$. For $n = 3$ there are $16$, among them the three variables, their complements, $\mathrm{maj}$, its complement, and $x_1 \oplus x_2 \oplus x_3$ and its complement.

**Example P8.6.100.** A self-dual function is never constant, and of each pair of complementary points exactly one is true. The numbers of monotone self-dual functions for $n = 1, \dots, 5$ are $1, 2, 4, 12, 81$; for $n = 3$ they are $x_1$, $x_2$, $x_3$ and $\mathrm{maj}$.

The two remaining classes are defined by the shape of a CNF, not by a property of the table, and they are the classes of formulas whose satisfiability is easy to decide. The work is to find the property of the true points that the shape forces, since a CNF of the right shape may be hard to see in a given formula.

**Definition P8.6.101 (Horn and quadratic).** A clause is a *Horn clause* if it has at most one positive literal. A function is *Horn* if it has a CNF whose clauses are all Horn clauses. A function is *quadratic* if it has a CNF whose clauses have at most two literals each.

Node: none · Lean: not yet stated

**Example P8.6.102.** The clause $\bar x_1 \vee \bar x_2 \vee x_3$ is Horn. It says that $x_1 \wedge x_2$ implies $x_3$. A clause with no positive literal, such as $\bar x_1 \vee \bar x_2$, is a Horn clause, and so is the unit clause $x_3$.

**Example P8.6.103.** The function $x_1 \vee x_2$ is quadratic with the single clause $x_1 \vee x_2$, but it is not Horn. By the theorem that follows, it is enough to see that $01$ and $10$ are true and that their meet $00$ is false.

The point is that a Horn function can be recognised by its true points alone.

**Theorem P8.6.104 (Horn functions).** A function $f$ is Horn if and only if $T(f)$ is closed under $\wedge$: $a, b \in T(f)$ implies $a \wedge b \in T(f)$. A nonempty $T(f)$ of a Horn function has a least element, the meet of all its points.

Node: none · Lean: not yet stated

*Proof.* Suppose first that $f$ is a conjunction of Horn clauses and $a, b \in T(f)$. Let $c$ be a clause of $f$. If $c$ has a negated literal $\bar x_i$ with $a_i = 0$ or $b_i = 0$, then $(a \wedge b)_i = 0$ and $c$ holds at $a \wedge b$. Otherwise both $a$ and $b$ satisfy $c$ by its positive literal $x_j$, which exists, so $a_j = b_j = 1$ and $(a \wedge b)_j = 1$. So $a \wedge b$ satisfies every clause.

Now suppose $T = T(f)$ is closed under $\wedge$. The claim is that $f$ is the conjunction of those Horn clauses that are implicates of $f$ (clauses $c$ with $f \le c$). Each such clause is implied by $f$, so $f$ lies below the conjunction. For the other inequality it is enough to find, for each point $q$ that is not in $T$, a Horn implicate that is $0$ at $q$. Let $Q = \{i : q_i = 1\}$ and let $A$ be the set of points $a \in T$ with $a \ge q$.

If $A$ is empty, the clause $\bigvee_{i \in Q} \bar x_i$ is an implicate: every $a \in T$ has $a \not\ge q$, so $a_i = 0$ for some $i \in Q$. It is a Horn clause with no positive literal, and it is $0$ at $q$.

If $A$ is nonempty, let $m$ be the meet of all points of $A$. By closure $m \in T$, and $m \ge q$; since $q \notin T$, $m \ne q$, so there is $j$ with $m_j = 1$ and $q_j = 0$. The clause $c = x_j \vee \bigvee_{i \in Q} \bar x_i$ is a Horn clause, and it is $0$ at $q$. It is an implicate: if $a \in T$ and $a \not\ge q$, some $\bar x_i$ with $i \in Q$ holds; if $a \ge q$ then $a \in A$, so $a \ge m$ and $a_j = 1$. Hence the conjunction of the Horn implicates is $0$ at each point outside $T$, so equals $f$.

The last statement is closure applied to all points of $T(f)$. $\square$

**Example P8.6.105.** The function $\mathrm{maj}$ is not Horn: the points $011$ and $101$ are true, and their meet $001$ is false. But the set $\{x : \text{at most one place is } 1\}$ is closed under meets, since the meet of two points of weight at most $1$ is $0 \dots 0$ or one of them. So "at most one of $x_1, \dots, x_n$" is Horn, with the clauses $\bar x_i \vee \bar x_j$ for $i < j$.

**Example P8.6.106.** The function with the clauses $\bar x_1 \vee x_2$, $\bar x_2 \vee x_3$ and $x_1$ has the single true point $111$ among the points of three bits: from $x_1$ the rest follows. The least element of $T(f)$ is $111$, and one reaches it by forward chaining: set $x_j$ to $1$ whenever a clause $x_j \vee \bar x_{i_1} \vee \cdots \vee \bar x_{i_r}$ has all of $x_{i_1}, \dots, x_{i_r}$ already $1$, and repeat. A clause with no positive literal that is falsified at the end shows that the function has no true point.

A function is *dual Horn* if $T(f)$ is closed under $\vee$, and these have the same counts by complementing the inputs. The analogous theorem for two literals uses the three-fold majority.

**Theorem P8.6.107 (quadratic functions).** A function $f$ is quadratic if and only if $T(f)$ is closed under majority: $a, b, c \in T(f)$ implies $\langle abc \rangle \in T(f)$.

Node: none · Lean: not yet stated

*Proof.* Suppose $f$ is a conjunction of clauses of at most two literals, and let $a, b, c \in T(f)$, $m = \langle abc \rangle$. A clause with the literals $u$ and $v$ (or one literal, and then take $v = u$): suppose $m$ falsifies it. The literal $u$ is $0$ at $m$, which means it is $0$ at two of the three points $a, b, c$, and likewise $v$ is $0$ at two of them. Two pairs out of three points share a point, and that point falsifies both $u$ and $v$ and so falsifies the clause, but the three points satisfy $f$. This is a contradiction, so $m$ satisfies every clause.

Now suppose $T = T(f)$ is closed under majority. Let $q$ be a point such that every implicate of $f$ with at most two literals is satisfied at $q$. It is enough to show that $q \in T$, for then $f$ is the conjunction of its implicates of at most two literals. The idea is to find true points that agree with $q$ on more and more places, and to let the majority of three such points repair the places where each of them is wrong. For a set $S$ of places, call a point $a$ an *agreement* of $q$ on $S$ if $a \in T$ and $a_i = q_i$ for $i \in S$. The proof goes by induction on $|S|$: $q$ has an agreement on each set $S$ of places. For $S = \emptyset$ this says $T \ne \emptyset$, which holds because the empty clause would be an implicate and would be falsified at $q$ otherwise. For $|S| = 1$ and $|S| = 2$: if there were no agreement on $S = \{i, j\}$ then the clause that is false exactly when $x_i = q_i$ and $x_j = q_j$ (with $i = j$ allowed, giving one literal) would be an implicate with at most two literals falsified at $q$, contrary to the choice of $q$. Now let $|S| \ge 3$, and choose three places $i, j, l \in S$. By induction there are agreements $a$ on $S \setminus \{i\}$, $b$ on $S \setminus \{j\}$ and $c$ on $S \setminus \{l\}$. The point $m = \langle abc \rangle$ is in $T$. At a place of $S$ other than $i, j, l$ all three of $a, b, c$ equal $q$. At place $i$ the points $b$ and $c$ equal $q_i$, and the majority is $q_i$; likewise at $j$ and at $l$. So $m$ is an agreement on $S$. For $S$ equal to all places, the agreement is $q$ itself, so $q \in T$. $\square$

**Example P8.6.108.** The function $\mathrm{maj}$ is quadratic, with the clauses $x_1 \vee x_2$, $x_1 \vee x_3$, $x_2 \vee x_3$; it is not Horn, as shown above. The two classes overlap without either containing the other: the function "at most one of $x_1, \dots, x_n$" of Example P8.6.105 is both Horn and quadratic, and the Horn clause $\bar x_1 \vee \bar x_2 \vee x_3$ is not quadratic, since it is true at $100$, $010$ and $111$ and false at their majority $110$.

**Example P8.6.109.** The function that is $1$ when exactly one of $x_1, x_2, x_3$ is $1$ has the true points $001$, $010$, $100$. Their majority is $000$, which is false, so it is not quadratic. Likewise $x_1 \oplus x_2 \oplus x_3$ is not quadratic, since the same three points are among its true points and their majority has even weight.

Quadratic functions are the 2-satisfiability functions: the satisfiability of a conjunction of clauses of two literals is decided in linear time by a search through implications.

### Examples

For $n \le 4$ the classes can be counted by running through all $2^{2^n}$ functions and testing the closure property of the true points, which is quick for $2^{16} = 65536$ functions.

| $n$ | all | monotone | Horn | quadratic | self-dual |
|---|---|---|---|---|---|
| 1 | 4 | 3 | 4 | 4 | 2 |
| 2 | 16 | 6 | 14 | 16 | 4 |
| 3 | 256 | 20 | 122 | 166 | 16 |
| 4 | 65536 | 168 | 4960 | 4170 | 256 |

For $n = 0$ there are $2$ functions, and all are monotone, Horn and quadratic, and none is self-dual. The Horn count for $n = 2$ is $14$: the true sets $\{01, 10\}$ and $\{01, 10, 11\}$ are the only two that are not closed under $\wedge$, the functions $x_1 \oplus x_2$ and $x_1 \vee x_2$. Every function of two variables is quadratic, since every clause of the CNF has at most two literals.

**Example P8.6.110.** For $n = 3$, $256 - 166 = 90$ functions are not quadratic. A function that is not quadratic has three true points whose majority is false. So the table also says that a random function of three variables is quadratic with probability a little under two thirds, and for $n = 4$ with probability $4170 / 65536 \approx 0.064$.

**Example P8.6.111.** A function that is both monotone and Horn is $0$ or a product $x_S$ of variables, since $T(f)$ is closed upward and closed under $\wedge$ and, when nonempty, equals the set of points above its least element. So there are $2^n + 1$ such functions: $3, 5, 9, 17$ for $n = 1, \dots, 4$. So of the $20$ monotone functions of three variables only $9$ are Horn, and of the $168$ of four variables only $17$: the two closure conditions together leave almost nothing.

### Exercises

Exercises 1, 2 and 3 apply the definitions to small cases, Exercises 4 and 5 count, Exercise 6 relates Horn and dual Horn functions, Exercise 7 shows that a quadratic function stays quadratic when a variable is fixed, and Exercise 8 gives the lower bound on the number of monotone functions.

1. [10] Which of the sixteen functions of two variables are not Horn? Which are not monotone?
2. [M15] Compute the dual of $\mathrm{ite}(x_1, x_2, x_3)$ and of $x_1 \wedge (x_2 \vee x_3)$, and decide whether each is self-dual.
3. [M20] Show that the dual of a function given by a DNF with the terms $t_1, \dots, t_m$ is given by the CNF with the clauses $c_1, \dots, c_m$, where $c_k$ is the clause on the same literals as $t_k$, and use this to find a CNF of $\mathrm{maj}$.
4. [M20] Show that for $n \ge 1$ the number of functions with $f^d = \bar f$ is $2^{2^{n-1}}$ as well. Describe their truth tables, and name the four for $n = 2$.
5. [M22] Find the twelve monotone self-dual functions of four variables, by describing the minimal true points of each.
6. [M15] Show that $f$ is Horn if and only if $g(x) = f(\bar x)$ is dual Horn, and conclude that the numbers of Horn and of dual Horn functions of $n$ variables are equal.
7. [M25] Prove that if $f$ is quadratic (Horn) then each restriction $f|_{x_i = b}$ is quadratic (Horn), and that the converse fails: give a function of three variables with all six restrictions $f|_{x_i = b}$ quadratic that is not quadratic.
8. [M20] Show that $D(n) \ge 2^{\binom{n}{\lfloor n/2 \rfloor}}$, and check for $n \le 4$ how close this is to the numbers $2, 3, 6, 20, 168$.

### Lean

Self-duality and the order on functions are statements about the Boolean algebra `Pi.instBooleanAlgebra`, and the dual is `fun f x => !(f (fun i => !(x i)))` there. Monotone functions are `Monotone` for the order on `Fin n → Bool`, and their number for small $n$ can be stated with `decide`, but none of the classes, Horn, quadratic or self-dual, is stated in the project or in Mathlib.

### Notes and history

The Dedekind numbers are named for Richard Dedekind, who asked for the number of monotone functions in 1897. The value $D(5) = 7581$ was found by Church in 1940, and $D(8)$ was found only in 1991. Horn clauses are named for Alfred Horn, who studied them in 1951, and their use in programming comes from the study of logic programs. The linear-time algorithm for quadratic functions is due to Aspvall, Plass and Tarjan in 1979. Schaefer's classification of 1978 of the satisfiability problems by closure properties of the true points includes the closure of the Horn and of the quadratic functions; the proof given here goes by induction on the size of the set of places. TAOCP Section 7.1.1 treats the monotone, Horn, quadratic and self-dual functions, and `CrHa11` treats them at greater length.
