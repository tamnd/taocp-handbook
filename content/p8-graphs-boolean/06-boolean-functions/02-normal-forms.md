---
title: Normal forms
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
## Normal forms

### Statement

The table of a function has $2^n$ entries, while the formula $x_1 x_2 \vee x_1 x_3 \vee x_2 x_3$ gives the table of $\mathrm{maj}$ in three short terms. A formula is a compressed table, and it helps to compress in a fixed way, so that two people who write the same function in the same shape can compare their work. The shapes of this section are the disjunctive and conjunctive normal forms, which exist for every function and are the input of the satisfiability solvers of Chapter 9, and the algebraic normal form, which exists for every function in exactly one way.

**Definition P8.6.25 (literal, term, clause).** A *literal* is a variable $x_i$ or its complement $\bar x_i$. A *term* is a product of literals, and a *clause* is a disjunction of literals. The empty term is $1$ and the empty clause is $0$. A term that contains both $x_i$ and $\bar x_i$ *clashes* and equals $0$. A term $t$ without a clash is written as a string $c_1 \cdots c_n$ with $c_i = 1$ when $x_i$ occurs in $t$, $c_i = 0$ when $\bar x_i$ occurs and $c_i = {-}$ when neither occurs. It is true exactly at the points that agree with the string in the places where $c_i \ne {-}$; these points form a *subcube*, and a term of $k$ literals is true at $2^{n-k}$ points.

Node: none · Lean: not yet stated

**Example P8.6.26.** With $n = 4$ the term $x_1 \bar x_3$ is the string $1{-}0{-}$. It is true at the four points $1000, 1001, 1100, 1101$, and $4 = 2^{4-2}$.

**Example P8.6.27.** The clause $\bar x_1 \vee x_2$ is false exactly when $x_1 = 1$ and $x_2 = 0$, and it is the complement of the term $x_1 \bar x_2$. Complementing turns each clause into a term and each term into a clause, by the second law of de Morgan in Theorem P8.6.8, and so a clause of $k$ literals is false at $2^{n-k}$ points.

**Definition P8.6.28 (DNF and CNF).** A *disjunctive normal form* (DNF) is a disjunction of terms. A *conjunctive normal form* (CNF) is a conjunction of clauses. A DNF or CNF of $f$ is one that has $f$ as its function.

Node: none · Lean: not yet stated

**Example P8.6.29.** The function $\mathrm{maj}$ has the DNF $x_1 x_2 \vee x_1 x_3 \vee x_2 x_3$, which says that some two of the three bits are $1$.

**Example P8.6.30.** It also has the CNF $(x_1 \vee x_2)(x_1 \vee x_3)(x_2 \vee x_3)$, which says that among any two of the three bits at least one is $1$. These are the same function because "some pair is all ones" and "every pair contains a one" both mean that at least two bits are $1$.

Each function has a DNF and a CNF that can be written down without thought, one term for each true point and one clause for each false point.

**Definition P8.6.31 (minterm and maxterm).** For a point $\nu = \nu_1 \cdots \nu_n$ let $x^1 = x$ and $x^0 = \bar x$. The *minterm* of $\nu$ is $m_\nu = x_1^{\nu_1} \cdots x_n^{\nu_n}$ and the *maxterm* is $M_\nu = x_1^{1 - \nu_1} \vee \cdots \vee x_n^{1 - \nu_n}$.

Node: none · Lean: not yet stated

**Example P8.6.32.** For $\nu = 101$ the minterm is $x_1 \bar x_2 x_3$, true only at $101$, and the maxterm is $\bar x_1 \vee x_2 \vee \bar x_3$, false only at $101$.

**Example P8.6.33.** For $n = 1$ the minterms are $\bar x$ and $x$, the maxterms are $x$ and $\bar x$, and the minterm of $\nu$ is the complement of the maxterm of $\nu$.

A minterm is true at one point and a maxterm is false at one point, and that is the whole proof of the next theorem.

**Theorem P8.6.34 (canonical forms).** For each $f \in B_n$,
$$f = \bigvee_{\nu \in T(f)} m_\nu = \bigwedge_{\nu \notin T(f)} M_\nu,$$
where the empty disjunction is $0$ and the empty conjunction is $1$. The first is the *canonical DNF* and the second is the *canonical CNF*.

Node: none · Lean: not yet stated

*Proof.* Compare the three functions at a point $p$. If $f(p) = 1$, then $m_p$ is a term of the disjunction and equals $1$ at $p$. If $f(p) = 0$, every term $m_\nu$ of the disjunction has $\nu \ne p$, so $m_\nu(p) = 0$, and the disjunction is $0$. For the conjunction, if $f(p) = 0$ then $M_p$ is a factor and equals $0$ at $p$, and if $f(p) = 1$ then every factor $M_\nu$ has $\nu \ne p$, so $M_\nu(p) = 1$, and the conjunction is $1$. $\square$

**Example P8.6.35.** The canonical DNF of $\mathrm{maj}$ has the four minterms of its true points, $\bar x_1 x_2 x_3 \vee x_1 \bar x_2 x_3 \vee x_1 x_2 \bar x_3 \vee x_1 x_2 x_3$. The canonical CNF has the four maxterms of its false points $000, 001, 010, 100$, namely $(x_1 \vee x_2 \vee x_3)(x_1 \vee x_2 \vee \bar x_3)(x_1 \vee \bar x_2 \vee x_3)(\bar x_1 \vee x_2 \vee x_3)$.

**Example P8.6.36.** The canonical forms are unique but long: the function $x_1 \vee x_2 \vee x_3$ has seven minterms, although $x_1 \vee x_2 \vee x_3$ itself is a DNF of three one-literal terms. The gap between the canonical form and a shortest form is the subject of Section 6.3.

Since every function is a disjunction of products of the variables and their complements, the three operations $\wedge, \vee, \bar{\ }$ are enough to express every function. One operation is enough as well.

**Corollary P8.6.37 (single operations that suffice).** Let $x \uparrow y = \overline{xy}$ (nand) and $x \downarrow y = \overline{x \vee y}$ (nor). Every function of $B_n$ with $n \ge 1$ can be written with $\uparrow$ alone, and also with $\downarrow$ alone.

Node: none · Lean: not yet stated

*Proof.* By the theorem each function is built from $\wedge$, $\vee$ and $\bar{\ }$ applied to the variables, and a constant is $x \bar x$ or $x \vee \bar x$. It is enough to build these three operations. With $\uparrow$: $\bar x = x \uparrow x$, because $\overline{xx} = \bar x$; $xy = \overline{x \uparrow y} = (x \uparrow y) \uparrow (x \uparrow y)$; and $x \vee y = \overline{\bar x \bar y} = \bar x \uparrow \bar y = (x \uparrow x) \uparrow (y \uparrow y)$. With $\downarrow$ the roles of the two operations exchange: $\bar x = x \downarrow x$, $x \vee y = \overline{x \downarrow y} = (x \downarrow y) \downarrow (x \downarrow y)$ and $xy = \overline{\bar x \vee \bar y} = \bar x \downarrow \bar y = (x \downarrow x) \downarrow (y \downarrow y)$. $\square$

**Example P8.6.38.** The construction of the proof is not the cheapest one, and the exclusive or shows how much a direct formula can save: four nand operations build it. With $u = x \uparrow y$ the expression $(x \uparrow u) \uparrow (y \uparrow u)$ equals $\overline{\overline{x \bar y} \cdot \overline{\bar x y}} = x \bar y \vee \bar x y$, since $x \uparrow u = \overline{x \overline{xy}} = \overline{x \bar y}$ and in the same way $y \uparrow u = \overline{\bar x y}$.

**Example P8.6.39.** Not every pair of operations suffices. The operations $\wedge$ and $\vee$ cannot make $\bar x$: a formula built from the variables with $\wedge$ and $\vee$ is $1$ at the point $11 \cdots 1$, while $\bar x$ is $0$ there. Section 6.4 gives the general reason, that these functions are monotone.

The canonical forms use $2^{n-1}$ or more terms for functions like parity, and the next result shows that this size cannot be avoided by a cleverer choice of the DNF or CNF.

**Theorem P8.6.40 (parity has long normal forms).** Let $n \ge 1$ and $p = x_1 \oplus \cdots \oplus x_n$. Each DNF of $p$ has at least $2^{n-1}$ terms, and each CNF of $p$ has at least $2^{n-1}$ clauses.

Node: none · Lean: not yet stated

The point is that flipping any single bit of a point changes the value of $p$, so a term that does not mention a variable would be true at two points that differ in the value of that variable.

*Proof.* Let a DNF of $p$ be given and delete its clashing terms, which equal $0$. Suppose that a term $t$ does not contain the variable $x_i$. The term $t$ is true at some point $q$, and it is true at the point $q'$ that differs from $q$ only in the bit $i$, because $t$ does not look at that bit. Both points are true points of the DNF, so $p(q) = p(q') = 1$. But the parity of $q'$ differs from that of $q$, a contradiction. So each term contains all $n$ variables, and is true at exactly one point. Exactly half of the $2^n$ points have an odd number of ones, so $p$ has $2^{n-1}$ true points, and each of them needs a term of its own. For a CNF $c_1 \cdots c_m$ of $p$, the second law of de Morgan gives $\bar p = \bar c_1 \vee \cdots \vee \bar c_m$, and each $\bar c_j$ is a term, so this is a DNF of $\bar p = p \oplus 1$. Flipping a bit changes $p \oplus 1$ as well, and $p \oplus 1$ has $2^{n-1}$ true points, so the argument just given shows $m \ge 2^{n-1}$. $\square$

**Example P8.6.41.** For $n = 3$ the parity has the four true points $001, 010, 100, 111$, and each DNF of the parity has at least four terms; the canonical DNF is the shortest. The CNF is similarly forced to the four maxterms of the points $000, 011, 101, 110$.

**Example P8.6.42.** For $n = 10$ the bound is $512$ terms, for the function that the ten-term formula $x_1 \oplus \cdots \oplus x_{10}$ writes at once. The ANF below writes the same function with ten monomials of one variable.

The bits form the field $\mathbb{F}_2$ with the exclusive or as addition and the product as multiplication; Chapter 7 of P6 treats finite fields in general, and here only the four rules of arithmetic modulo $2$ are needed. A Boolean function is then a function from $\mathbb{F}_2^n$ to $\mathbb{F}_2$, and one expects it to be a polynomial. Since $x^2 = x$ for a bit, the polynomials can be taken to have no square.

**Definition P8.6.43 (algebraic normal form).** For $S \subseteq \{1, \dots, n\}$ the *monomial* $x^S$ is the product of the $x_i$ with $i \in S$, and $x^\emptyset = 1$. An *algebraic normal form* (ANF) is a sum $\bigoplus_{S \in \mathcal{A}} x^S$ over a family $\mathcal{A}$ of subsets. Its *degree* is the largest $|S|$ with $S \in \mathcal{A}$. For $T \subseteq \{1, \dots, n\}$ let $1_T$ be the point with $x_i = 1$ exactly for $i \in T$.

Node: none · Lean: not yet stated

**Example P8.6.44.** The function $x \vee y$ has the ANF $x \oplus y \oplus xy$ by law 7 of Theorem P8.6.8, and its degree is $2$. The complement $\bar x$ has the ANF $1 \oplus x$ of degree $1$.

**Example P8.6.45.** The function $\mathrm{maj}$ has the ANF $x_1 x_2 \oplus x_1 x_3 \oplus x_2 x_3$, since at $110$ the sum is $1 \oplus 0 \oplus 0 = 1$, at $111$ it is $1 \oplus 1 \oplus 1 = 1$, at $100$ it is $0$ and at every other point with at most one $1$ it is $0$.

**Theorem P8.6.46 (the algebraic normal form).** Every $f \in B_n$ has exactly one ANF $\bigoplus_{S} a_S x^S$, and its coefficients are given by
$$a_S = \bigoplus_{T \subseteq S} f(1_T), \qquad f(1_T) = \bigoplus_{S \subseteq T} a_S.$$
In particular the number of ANFs equals $|B_n| = 2^{2^n}$.

Node: none · Lean: not yet stated

The two formulas are the same transform, and each undoes the other, because the number of sets squeezed between two sets is a power of $2$ and so is even unless the two sets coincide.

*Proof.* Let $a_S$ be any coefficients and $p(x) = \bigoplus_S a_S x^S$. The monomial $x^S$ is $1$ at $1_T$ exactly when $S \subseteq T$, so $p(1_T) = \bigoplus_{S \subseteq T} a_S$, and every point is $1_T$ for exactly one $T$. For existence, define $a_S$ by the first formula. Then
$$p(1_T) = \bigoplus_{S \subseteq T} \bigoplus_{R \subseteq S} f(1_R) = \bigoplus_{R \subseteq T} f(1_R) \cdot N(R, T),$$
where $N(R, T)$ is the number of sets $S$ with $R \subseteq S \subseteq T$, counted modulo $2$. Such a set is $R$ together with any subset of $T \setminus R$, so $N(R, T) = 2^{|T \setminus R|}$, which is even unless $R = T$. So $p(1_T) = f(1_T)$ for all $T$, and $p = f$. For uniqueness, let $p = f$. Then $f(1_T) = \bigoplus_{S \subseteq T} a_S$ for every $T$, and
$$\bigoplus_{T \subseteq S} f(1_T) = \bigoplus_{T \subseteq S} \bigoplus_{R \subseteq T} a_R = \bigoplus_{R \subseteq S} a_R \cdot N(R, S) = a_S$$
by the same count, so the coefficients are given by the first formula and nothing else. The number of ANFs is the number of families of subsets, $2^{2^n}$. $\square$

**Example P8.6.47.** For $x \vee y$ the values are $f(1_\emptyset) = 0$, $f(1_{\{1\}}) = f(1_{\{2\}}) = f(1_{\{1,2\}}) = 1$. The formula gives $a_\emptyset = 0$, $a_{\{1\}} = 0 \oplus 1 = 1$, $a_{\{2\}} = 1$ and $a_{\{1,2\}} = 0 \oplus 1 \oplus 1 \oplus 1 = 1$, which is the ANF $x \oplus y \oplus xy$ of the previous example.

**Example P8.6.48.** The disjunction of all $n$ variables has the ANF $\bigoplus_{S \ne \emptyset} x^S$ with $2^n - 1$ monomials. Indeed $x_1 \vee \cdots \vee x_n = 1 \oplus \prod_i (1 \oplus x_i)$ by law 6, and expanding the product gives $\bigoplus_{S} x^S$, so removing the $S = \emptyset$ term cancels the $1$. A DNF of the same function has $n$ terms.

The top coefficient has a meaning of its own.

**Corollary P8.6.49 (the degree).** The coefficient of $x_1 x_2 \cdots x_n$ in the ANF of $f$ is $\bigoplus_{x} f(x)$, which is $1$ exactly when $f$ has an odd number of true points. Hence $2^{2^n - 1}$ of the functions in $B_n$ have degree $n$, and the same number have degree at most $n - 1$.

Node: none · Lean: not yet stated

*Proof.* For $S = \{1, \dots, n\}$ the first formula sums $f(1_T)$ over all subsets $T$, which is all the points. The truth tables with an odd number of ones are half of all the strings of length $2^n$, since the strings with an even number of ones correspond to them by flipping the first bit. $\square$

**Example P8.6.50.** The parity of $n \ge 1$ variables has $2^{n-1}$ true points, which is odd only for $n = 1$, so its degree is $n$ only for $n = 1$; for $n \ge 2$ it has the ANF $x_1 \oplus \cdots \oplus x_n$ of degree $1$. In contrast $\mathrm{maj}$ has $4$ true points and degree $2 < 3$, as the ANF above shows.

**Example P8.6.51.** The conjunction $x_1 \cdots x_n$ has one true point, an odd number, and the ANF is the monomial $x_1 \cdots x_n$ of degree $n$.

### Proof

The coefficients of the ANF are the sums over subsets, and the sums over all subsets of all sets can be computed together, bit by bit, in the way of a fast Fourier transform.

**Algorithm P8.6.52 (the fast transform to the ANF).** The input is the truth table $t[0..2^n - 1]$ of $f$, with $x_1$ as the highest bit of the index. The output is the table $a$ with $a[k] = a_S$, where $S$ is the set of $x_i$ whose bit in $k$ is $1$.

Node: none · Lean: not yet stated

```text
Anf(n, t):
  a := a copy of t
  for b := 0 to n - 1
    for k := 0 to 2^n - 1
      if bit b of k is 1: a[k] := a[k] xor a[k - 2^b]
  return a
```

The monomial that the entry $k$ stands for has a variable $x_i$ when the bit $n - i$ of $k$ is $1$; so the index $3 = 011$ stands for $x_2 x_3$, and $5 = 101$ for $x_1 x_3$.

**Example P8.6.53.** The run on the table $00010111$ of $\mathrm{maj}$ gives the tables below, after each value of $b$.

| step | $a[0]$ | $a[1]$ | $a[2]$ | $a[3]$ | $a[4]$ | $a[5]$ | $a[6]$ | $a[7]$ |
|---|---|---|---|---|---|---|---|---|
| start | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |
| $b = 0$ | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| $b = 1$ | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |
| $b = 2$ | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |

The ones at the indices $3, 5, 6$ are the monomials $x_2 x_3, x_1 x_3, x_1 x_2$, the ANF found above.

**Theorem P8.6.54 (correctness and cost of the transform).** The algorithm returns $a[k] = \bigoplus_{T \subseteq k} t[T]$, where $T$ and $k$ are read as sets of bit positions, and this is the coefficient of the previous theorem. It makes $n 2^{n-1}$ exclusive ors. Applied to the table $a$ it returns the table $t$.

Node: none · Lean: not yet stated

The invariant records which entries have been added into $a[k]$ after the bit positions in a set $P$ have been processed.

*Proof.* Claim: after the passes for the positions of a set $P$, $a[k] = \bigoplus t[T]$ over the sets $T \subseteq k$ that agree with $k$ outside $P$. At the start $P = \emptyset$ and the only such $T$ is $k$. Suppose the claim holds for $P$ and the pass for $b \notin P$ is made. For $k$ with bit $b$ equal to $0$ the new set of $T$ is the same as the old one, because a set $T \subseteq k$ has bit $b$ equal to $0$, and the entry is not changed. For $k$ with bit $b$ equal to $1$ the new sets are those $T \subseteq k$ that agree with $k$ outside $P \cup \{b\}$; they split by the bit $b$ of $T$. Those with bit $b$ equal to $1$ form the old set of $k$, and those with bit $b$ equal to $0$ are the old set of $k - 2^b$, which is the entry that the pass adds. The entry $a[k - 2^b]$ has bit $b$ equal to $0$, so it is not changed during the pass, and the update is the same whatever the order of the $k$. After all $n$ positions the sets $T$ range over all subsets of $k$. The count of exclusive ors is $2^{n-1}$ values of $k$ with bit $b$ set, for each of the $n$ values of $b$. The last claim is the second formula of the theorem on the ANF, which is the same sum. $\square$

**Example P8.6.55.** Applied to the table $a = 00010110$ of the previous run, the algorithm returns the table $00010111$ of $\mathrm{maj}$ and gives back the function.

### Examples

**Example P8.6.56 (the multiplexer).** The multiplexer $\mathrm{ite}(x_1, x_2, x_3)$ has the DNF $x_1 x_2 \vee \bar x_1 x_3$. The two terms are never $1$ together, so $\vee$ may be replaced by $\oplus$, and with $\bar x_1 = 1 \oplus x_1$ the product expands to the ANF $x_1 x_2 \oplus x_3 \oplus x_1 x_3$. The transform of the table $01010011$ gives the table $01000110$, whose ones at the indices $1, 5, 6$ are the monomials $x_3$, $x_1 x_3$ and $x_1 x_2$.

**Example P8.6.57 (the three forms side by side).** The three kinds of form are good at different functions. For $n = 4$ the parity $x_1 \oplus x_2 \oplus x_3 \oplus x_4$ has the ANF of $4$ monomials and needs at least $8$ terms in a DNF. The disjunction $x_1 \vee x_2 \vee x_3 \vee x_4$ has a DNF of $4$ terms and a CNF of $1$ clause, and its ANF has $15$ monomials. The conjunction has a DNF of $1$ term, a CNF of $4$ clauses and an ANF of $1$ monomial.

### Exercises

Exercises 1 to 3 are practice with the forms. Exercises 4 and 7 test the proofs of the ANF theorem and of the corollary on sufficient operations, Exercise 6 shows that the affine functions are the ones that the ANF makes visible, and Exercise 8 is the example to remember: a function with a CNF of $m$ clauses whose DNF and ANF are exponentially long in $m$.

1. [10] Write the canonical DNF and the canonical CNF of the function with the table $11010100$.
2. [M15] How many terms of $n$ variables are there, counting the empty term and not counting the clashing terms? How many of them have exactly $k$ literals?
3. [M20] Compute by the fast transform the ANF of the functions $x_1 \to x_2$, $x_1 \equiv x_2$ and $x_1 \vee x_2 \vee x_3$, and check the last one against the example of the disjunction.
4. [M22] Show that the ANF of the product $fg$ is obtained from those of $f$ and $g$ by multiplying out and using $x_i^2 = x_i$, and compute the ANF of $(x_1 \oplus x_2)(x_2 \oplus x_3)$.
5. [M20] Show directly, without complementing, that in every CNF of the parity $p$ that has no clause containing both $x_j$ and $\bar x_j$, each clause contains all $n$ variables.
6. [M25] A function is *affine* when its ANF has degree at most $1$. Show that $f$ is affine if and only if $f(x \oplus y \oplus z) = f(x) \oplus f(y) \oplus f(z)$ for all points $x, y, z$, where $\oplus$ acts bit by bit, and count the affine functions of $B_n$.
7. [M25] Show that $\{\wedge, \oplus\}$ together with the constant $1$ is enough to build every function of $B_n$, and that $\{\wedge, \oplus\}$ alone is not. Show also that no single function of $B_2$ other than $\uparrow$ and $\downarrow$ is enough.
8. [M30] Split $n = km$ variables into $m$ blocks of $k$ variables each, and let $f_{m,k}$ be the conjunction of the $m$ clauses $c_1, \dots, c_m$, where $c_j$ is the disjunction of the $k$ variables of block $j$. Show that every DNF of $f_{m,k}$ has at least $k^m$ terms, and that the ANF of $f_{m,k}$ has exactly $(2^k - 1)^m$ monomials. Show also that the bound on the DNF is reached, and write the shortest DNF of $f_{2,3}$.

### Lean

Mathlib has the Boolean algebra of the functions from `Fin n → Bool` to `Bool`, so the laws used in the proofs are instances of its lemmas. It has the field `ZMod 2` and the polynomial ring `MvPolynomial`, but the squarefree polynomial form of a Boolean function, the canonical forms, and the fast transform are not stated in the project or in Mathlib yet.

### Notes and history

The canonical forms are as old as the algebra of logic, and the theorem that a single operation suffices was proved for the stroke by Sheffer in 1913. The algebraic normal form is due to Zhegalkin, who gave the polynomial form of a Boolean function in 1927; it is called the Reed-Muller or Zhegalkin form in the literature of codes and circuits. The fast transform is the Möbius transform on the lattice of subsets, and TAOCP Section 7.1.1 treats the normal forms and the algebraic form. `CrHa11` Chapters 1 and 2 treat the same forms.
