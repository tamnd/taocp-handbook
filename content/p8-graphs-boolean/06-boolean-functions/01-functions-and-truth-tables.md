---
title: Boolean functions and truth tables
follows: "7.1.1"
sources: [CrHa11, Knu11]
reads_with: [CrHa11:1]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Boolean functions and truth tables

### Statement

A Boolean function has no inside to look at: it is nothing more than its table of values, one bit for each way of choosing the input bits. Every device of the next chapters, whether a formula, a diagram, a chain of gates or a set of clauses, is a way of storing such a table in less than the $2^n$ entries it has. So the first things to settle are what the table is, how many tables there are, and what the usual operations do to them.

**Definition P8.6.1 (Boolean function).** Let $\mathbb{B} = \{0, 1\}$. A *Boolean function of $n$ variables* is a map $f : \mathbb{B}^n \to \mathbb{B}$ in the variables $x_1, \dots, x_n$, and $B_n$ is the set of these maps. An element of $\mathbb{B}^n$ is a *point*, written as a string such as $011$. The *index* of a point is the number whose binary expansion is the string, so $x_1$ is the leading bit and $011$ has index $3$. The *truth table* of $f$ is the string $f(\nu_0) f(\nu_1) \cdots f(\nu_{2^n - 1})$, where $\nu_k$ is the point of index $k$. A point $p$ with $f(p) = 1$ is a *true point* of $f$, and $T(f)$ is the set of true points.

Node: none · Lean: not yet stated

**Example P8.6.2.** For $n = 3$ the function $\mathrm{maj}(x_1, x_2, x_3)$, which is $1$ when at least two of the three bits are $1$, has the truth table $00010111$: its true points are $011, 101, 110, 111$, the points of indices $3, 5, 6, 7$.

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| point | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| $\mathrm{maj}$ | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |

**Example P8.6.3.** For $n = 0$ there is one point, the empty string, so $B_0$ has the two constants $0$ and $1$. For $n = 1$ the truth tables are $00, 01, 10, 11$, and the functions are $0$, $x_1$, $\bar x_1$ and $1$, where $\bar x$ is the complement $1 - x$.

Since a function and its truth table determine each other, counting functions is counting strings.

**Theorem P8.6.4 (the number of functions).** The set $B_n$ has $2^{2^n}$ elements, and for $0 \le k \le 2^n$ exactly $\binom{2^n}{k}$ of them have $k$ true points.

Node: none · Lean: `Fintype.card_fun` and `Fintype.card_bool`, from Mathlib

*Proof.* The map that sends $f$ to its truth table is a bijection from $B_n$ onto the strings of length $2^n$ over $\{0,1\}$. It is injective because every point has exactly one index, so the table lists the value at every point. It is surjective because any string $t_0 \cdots t_{2^n - 1}$ is the table of the function that takes the value $t_k$ at the point of index $k$. There are $2^{2^n}$ such strings. A function with $k$ true points has a table with $k$ ones, and the strings of length $2^n$ with $k$ ones are chosen by picking the $k$ positions of the ones. $\square$

**Example P8.6.5.** The sizes $|B_n|$ for $n = 0, \dots, 5$ are $2, 4, 16, 256, 65536$ and $4294967296$. Already for five variables the functions cannot be listed one by one, and for six there are $2^{64} = 18446744073709551616$ of them, so no scheme for writing functions can give every function of $n = 6$ a short name. Chapter 8 turns this into a lower bound on the size of circuits.

**Example P8.6.6.** The functions of three variables with exactly two true points number $\binom{8}{2} = 28$, one for each pair of the eight points. Among them is the function with the table $01000100$, true at the points $001$ and $101$, which is $\bar x_2 x_3$.

The operations on bits act on functions point by point. For $f, g \in B_n$ let $f \wedge g$, $f \vee g$, $\bar f$ and $f \oplus g$ be the functions whose value at $x$ is $\min(f(x), g(x))$, $\max(f(x), g(x))$, $1 - f(x)$ and $f(x) + g(x) \bmod 2$. Write $fg$ for $f \wedge g$ and let $\bar f$ bind tighter than $fg$, which binds tighter than $\vee$ and $\oplus$. The other operations are $f \to g = \bar f \vee g$ and $f \equiv g = \overline{f \oplus g}$. A function of two variables is a table of four bits, and all sixteen of them have a name.

**Theorem P8.6.7 (the sixteen functions of two variables).** The functions of $B_2$ are the following, listed by their truth tables $t_0 t_1 t_2 t_3$ for the points $00, 01, 10, 11$.

| table | formula | table | formula |
|---|---|---|---|
| 0000 | $0$ | 1000 | $\overline{x \vee y}$, nor |
| 0001 | $xy$ | 1001 | $x \equiv y$ |
| 0010 | $x \bar y$ | 1010 | $\bar y$ |
| 0011 | $x$ | 1011 | $y \to x$ |
| 0100 | $\bar x y$ | 1100 | $\bar x$ |
| 0101 | $y$ | 1101 | $x \to y$ |
| 0110 | $x \oplus y$ | 1110 | $\overline{xy}$, nand |
| 0111 | $x \vee y$ | 1111 | $1$ |

Node: none · Lean: not yet stated

*Proof.* Evaluate each formula at the four points $00, 01, 10, 11$ and write the four values in a row; for instance $y \to x = \bar y \vee x$ gives $1, 0, 1, 1$ and $x \bar y$ gives $0, 0, 1, 0$. The sixteen rows obtained are the sixteen different strings of length four, and by Theorem P8.6.4 $B_2$ has no other members. $\square$

Ten of the sixteen depend on both variables: the five $xy$, $x\bar y$, $\bar x y$, $x \oplus y$ and $x \vee y$ of the left column and their five complements. The other six are the two constants, $x$, $\bar x$, $y$ and $\bar y$. The two functions with the tables $1000$ and $1110$ are the complements of $x \vee y$ and $xy$, and Section 6.2 shows that each of them alone is enough to build every Boolean function. The operations obey the rules that follow, which are used constantly to rewrite formulas.

**Theorem P8.6.8 (laws of Boolean functions).** For all $f, g, h \in B_n$ the following equations hold.

1. $f \wedge g = g \wedge f$, $f \vee g = g \vee f$, $f \oplus g = g \oplus f$, and each of the three operations is associative.
2. $f \wedge 1 = f$, $f \vee 0 = f$, $f \oplus 0 = f$, $f \wedge 0 = 0$, $f \vee 1 = 1$.
3. $ff = f$, $f \vee f = f$, $f \oplus f = 0$, $f \bar f = 0$, $f \vee \bar f = 1$, $\bar{\bar f} = f$.
4. $f(g \vee h) = fg \vee fh$, $\; f \vee gh = (f \vee g)(f \vee h)$, $\; f(g \oplus h) = fg \oplus fh$.
5. $f \vee fg = f$ and $f(f \vee g) = f$.
6. $\overline{fg} = \bar f \vee \bar g$ and $\overline{f \vee g} = \bar f \bar g$.
7. $f \oplus g = f \bar g \vee \bar f g$, $\; f \vee g = f \oplus g \oplus fg$, $\; \bar f = f \oplus 1$.

Node: none · Lean: `compl_sup`, `compl_inf`, `inf_sup_left`, `sup_inf_left`, `Pi.instBooleanAlgebra` and `Bool.instBooleanAlgebra`, from Mathlib

Two functions are equal when they agree at every point, so each law is a statement about three bits $a = f(x)$, $b = g(x)$, $c = h(x)$. For bits the operations are ordinary arithmetic with one extra fact. Indeed $a \wedge b = ab$, $\bar a = 1 - a$, $a \vee b = a + b - ab$ and $a \oplus b = a + b - 2ab$, and every bit satisfies $a^2 = a$. The proof reduces each law to a polynomial identity in $a, b, c$ and uses $a^2 = a$ to remove squares.

*Proof.* Laws 1 and 2 follow from the formulas: $ab = ba$, $a + b - ab$ and $a + b - 2ab$ are symmetric in $a$ and $b$, and associativity holds because $(ab)c = a(bc)$ and, expanding both sides, $(a \vee b) \vee c$ and $a \vee (b \vee c)$ are both $a + b + c - ab - ac - bc + abc$, while $(a \oplus b) \oplus c$ and $a \oplus (b \oplus c)$ are both $a + b + c - 2ab - 2ac - 2bc + 4abc$. The rules of 2 are $a \cdot 1 = a$, $a + 0 - 0 = a$ and the like. For law 3, $a \cdot a = a$ is the fact $a^2 = a$, then $a \vee a = 2a - a^2 = a$, $a \oplus a = 2a - 2a^2 = 0$, $a(1 - a) = a - a^2 = 0$, $a \vee \bar a = a + 1 - a - a(1 - a) = 1$, and $1 - (1 - a) = a$. For law 4, the first equation is $a(b + c - bc) = ab + ac - abc$ against $ab \vee ac = ab + ac - a^2 bc = ab + ac - abc$. The second is the one that has no counterpart in ordinary arithmetic. The right side is $(a + b - ab)(a + c - ac)$, which expands to $a^2 + ac - a^2 c + ab + bc - abc - a^2 b - abc + a^2 bc$ and with $a^2 = a$ becomes $a + bc - abc$, which is $a \vee bc$. The third equation is $a(b + c - 2bc) = ab + ac - 2abc$, and $ab \oplus ac = ab + ac - 2a^2 bc$ is the same. Law 5 is $a + ab - a^2 b = a$ and $a(a + b - ab) = a + ab - ab = a$. For law 6, $(1 - a) + (1 - b) - (1 - a)(1 - b) = 1 - ab$, which is the first equation, and $1 - (a + b - ab) = (1 - a)(1 - b)$ is the second. For law 7, $a(1 - b) \vee (1 - a) b = a - ab + b - ab - 0 = a + b - 2ab$, because the two terms $a(1 - b)$ and $(1 - a)b$ have product $a(1-a)b(1-b) = 0$; then $a \oplus b \oplus ab = (a + b - 2ab) + ab - 2(a + b - 2ab)ab = a + b - ab$ after using $a^2 = a$ and $b^2 = b$ to get $(a + b - 2ab)ab = ab + ab - 2ab = 0$; finally $a \oplus 1 = a + 1 - 2a = 1 - a$. $\square$

**Example P8.6.9.** The rules turn a formula with many terms into a single variable: $(x \vee y)(x \vee \bar y) = x \vee y \bar y = x \vee 0 = x$, by the second equation of law 4, law 3 and law 2. It says that the value of $y$ does not matter when the other variable is $1$, and it does not matter either when the other variable is $0$, because then exactly one of the two factors is $1$ for each $y$.

**Example P8.6.10.** The three distributive equations of law 4 are not symmetric, and a fourth that looks similar is false. The function $x \oplus yz$ is not $(x \oplus y)(x \oplus z)$: at $x = 1$, $y = 1$, $z = 0$ the first is $1 \oplus 0 = 1$ and the second is $0 \cdot 1 = 0$. So the analogue of the second equation of law 4 with $\oplus$ in place of $\vee$ fails, and only the form $f(g \oplus h) = fg \oplus fh$ holds.

Fixing one variable of a function leaves a function of fewer variables, and this is the operation by which every decision diagram is built.

**Definition P8.6.11 (restriction and cofactor).** Let $f \in B_n$, $1 \le i \le n$ and $b \in \mathbb{B}$. The *restriction* $f|_{x_i = b}$ is the function
$$f|_{x_i = b}(x_1, \dots, x_n) = f(x_1, \dots, x_{i-1}, b, x_{i+1}, \dots, x_n).$$
It does not depend on the value of $x_i$, so it may also be read as a function of the other $n - 1$ variables; the two readings have the same table up to repeating each entry. More generally, a *partial assignment* $\rho$ fixes some variables, $x_{i_1} = b_1, \dots, x_{i_r} = b_r$, and $f|_\rho$ is obtained by fixing them one after the other; the order does not matter. A function $f|_\rho$ is a *subfunction* of $f$. The two functions $f|_{x_i = 0}$ and $f|_{x_i = 1}$ are the *cofactors* of $f$ with respect to $x_i$.

Node: none · Lean: not yet stated

**Example P8.6.12.** For $\mathrm{maj}$ the cofactors with respect to $x_1$ are $\mathrm{maj}|_{x_1 = 0} = x_2 x_3$ and $\mathrm{maj}|_{x_1 = 1} = x_2 \vee x_3$, since with $x_1 = 0$ both of the other bits are needed and with $x_1 = 1$ one of them is enough. Fixing a second variable gives the subfunction $\mathrm{maj}|_{x_1 = 1, x_2 = 0} = x_3$.

**Example P8.6.13.** For the parity $p = x_1 \oplus x_2 \oplus x_3$ the cofactors with respect to $x_3$ are $p|_{x_3 = 0} = x_1 \oplus x_2$ and $p|_{x_3 = 1} = 1 \oplus x_1 \oplus x_2 = \overline{x_1 \oplus x_2}$. Each cofactor is the complement of the other, which is the reason why a decision diagram for parity stays small.

The cofactors determine the function, because the variable $x_i$ chooses between them.

**Theorem P8.6.14 (Shannon expansion).** For $f \in B_n$ and each $i$,
$$f = \bar x_i \, f|_{x_i = 0} \vee x_i \, f|_{x_i = 1} = \bar x_i \, f|_{x_i = 0} \oplus x_i \, f|_{x_i = 1} = f|_{x_i = 0} \oplus x_i \bigl( f|_{x_i = 0} \oplus f|_{x_i = 1} \bigr).$$

Node: none · Lean: not yet stated

*Proof.* Compare the values at a point $x$. If $x_i = 0$, the first term of each right side is $f|_{x_i = 0}(x) = f(x)$ and the second term is $0$. If $x_i = 1$, the first term is $0$ and the second is $f|_{x_i = 1}(x) = f(x)$. The two terms are never $1$ together, so $\vee$ and $\oplus$ agree. For the third form, $x_i = 0$ leaves $f|_{x_i = 0}(x) = f(x)$, and $x_i = 1$ leaves $f|_{x_i = 0} \oplus f|_{x_i = 0} \oplus f|_{x_i = 1} = f|_{x_i = 1}$, which is $f(x)$. $\square$

The expansion is a selection, and it has a name of its own. For functions $g, h$ put $\mathrm{ite}(x, h, g) = x h \vee \bar x g$, "if $x$ then $h$ else $g$". The expansion says $f = \mathrm{ite}(x_i, f|_{x_i = 1}, f|_{x_i = 0})$. Chapter 7 draws each $\mathrm{ite}$ as a node with two outgoing edges, and uses the cofactors as the two subdiagrams.

**Example P8.6.15.** The multiplexer $\mathrm{ite}(x_1, x_2, x_3)$ passes $x_2$ when $x_1 = 1$ and $x_3$ when $x_1 = 0$. Its table is $01010011$: at the points $000, 010, 100, 101$ the value is $0$ and at $001, 011, 110, 111$ it is $1$. The cofactors with respect to $x_1$ are $x_3$ and $x_2$, as the expansion says.

**Example P8.6.16.** Expanding $\mathrm{maj}$ with respect to $x_1$ gives $\mathrm{maj} = \bar x_1 x_2 x_3 \vee x_1 (x_2 \vee x_3)$, and the third form of the theorem gives $\mathrm{maj} = x_2 x_3 \oplus x_1 (x_2 x_3 \oplus x_2 \vee x_3)$. Since $x_2 x_3 \oplus (x_2 \vee x_3) = x_2 \oplus x_3$, this is $x_2 x_3 \oplus x_1 (x_2 \oplus x_3)$, which has the same truth table $00010111$.

A function of $n$ variables may not use all of them, and the count of those that do is the first use of inclusion and exclusion in the chapter.

**Definition P8.6.17 (essential variable).** The function $f \in B_n$ *depends on* $x_i$, and $x_i$ is an *essential variable* of $f$, when $f|_{x_i = 0} \ne f|_{x_i = 1}$. Otherwise $f(x)$ is unchanged when $x_i$ is flipped.

Node: none · Lean: not yet stated

**Example P8.6.18.** The function $x_1 x_2 \vee x_1 \bar x_2$ has the cofactors $x_1$ and $x_1$ with respect to $x_2$, so it does not depend on $x_2$, and it is the function $x_1$. Its only essential variable is $x_1$.

**Example P8.6.19.** The parity of three variables depends on all three, since its cofactors for each variable are complements of each other. The two constants depend on no variable.

**Theorem P8.6.20 (functions that depend on all variables).** The number of $f \in B_n$ that depend on all $n$ variables is
$$e_n = \sum_{k=0}^{n} (-1)^{n-k} \binom{n}{k} 2^{2^k}.$$
The values for $n = 0, \dots, 5$ are $2, 2, 10, 218, 64594, 4294642034$.

Node: none · Lean: not yet stated

The idea is that functions which use only some of the variables are easy to count, and that a function is sorted by the set of variables that it uses.

*Proof.* For a subset $S \subseteq \{1, \dots, n\}$ let $g(S)$ be the number of $f \in B_n$ whose essential variables are exactly those of $S$, and let $G(S)$ be the number of $f$ whose essential variables lie in $S$. A function that does not depend on $x_j$ for $j \notin S$ is unchanged when these variables are flipped, so it takes the same value at all points that agree on $S$, and it is determined by its values on $\mathbb{B}^S$. Conversely each function of the variables in $S$ is such a function. So $G(S) = 2^{2^{|S|}}$. Also $G(S) = \sum_{R \subseteq S} g(R)$, because a function with essential variables in $S$ has its set of essential variables equal to exactly one $R \subseteq S$. Now
$$\sum_{R \subseteq S} (-1)^{|S| - |R|} G(R) = \sum_{Q \subseteq S} g(Q) \sum_{Q \subseteq R \subseteq S} (-1)^{|S| - |R|},$$
and the inner sum is $(1 - 1)^{|S \setminus Q|}$, which is $0$ unless $Q = S$, where it is $1$. Hence $g(S) = \sum_{R \subseteq S} (-1)^{|S| - |R|} 2^{2^{|R|}}$, and $e_n = g(\{1, \dots, n\})$ is the sum over $k = |R|$ with $\binom{n}{k}$ subsets of each size. $\square$

**Example P8.6.21.** For $n = 2$ the formula gives $16 - 2 \cdot 4 + 2 = 10$. These are the sixteen functions of the table of two variables, less the two constants and less the four functions $x, \bar x, y, \bar y$ that depend on one variable. The ten that remain are the five on the left of the table that depend on both variables and their five complements.

**Example P8.6.22.** For $n = 3$ the value is $256 - 3 \cdot 16 + 3 \cdot 4 - 2 = 218$. So of the $256$ functions of three variables only $38$ leave a variable unused, and nearly all functions of $n$ variables use all of them, because $e_n / 2^{2^n}$ tends to $1$.

### Examples

**Example P8.6.23 (the table by hand).** To write the table of $f = (x_1 \to x_2)(x_2 \to x_3)$ go through the eight points. The factor $x_1 \to x_2$ is $0$ only at $10 *$, the points $100$ and $101$, and $x_2 \to x_3$ is $0$ only at $*10$, the points $010$ and $110$. So $f$ is $0$ at indices $2, 4, 5, 6$ and $1$ at $0, 1, 3, 7$, and the table is $11010001$. The function is true exactly at the points $000, 001, 011, 111$, where the bits never decrease from left to right.

**Example P8.6.24 (a function that looks like it depends on three variables).** Let $f = x_1 x_2 \vee x_1 x_3 \vee \bar x_1 x_2 \vee \bar x_1 x_3$. Collecting terms with law 4 gives $f = x_1 (x_2 \vee x_3) \vee \bar x_1 (x_2 \vee x_3) = x_2 \vee x_3$. The cofactors of $f$ with respect to $x_1$ are both equal to $x_2 \vee x_3$, so $x_1$ is not essential. The definition decides this at once; the formula alone would not.

### Exercises

Exercises 1 and 3 practise the tables and the laws. Exercise 4 shows that composing an operation with itself never loses a variable that the operation uses, and Exercise 7 counts the functions that treat all variables alike. Exercises 5 and 6 test the Shannon expansion and the way a count of functions is reduced to a count of cofactors, and Exercise 8 reads the count of Theorem P8.6.20 backward.

1. [10] Write the truth table of $(x_1 \vee x_2) \oplus x_3$ and list its true points.
2. [M15] Show that exactly $\binom{2^n}{2^{n-1}}$ functions of $B_n$ are true at half of the points, and find this number for $n = 2, 3, 4$.
3. [M20] Use the arithmetic of bits to show that $f \oplus g = (f \vee g) \overline{fg}$, and show that $f \vee gh$ and $(f \vee g)(f \vee h)$ are equal while $f \oplus gh$ and $(f \oplus g)(f \oplus h)$ are not. At which values of the three bits $f$, $g$, $h$ do $f \oplus gh$ and $(f \oplus g)(f \oplus h)$ agree?
4. [M22] Write a function of $B_2$ as an operation, $a \circ b$. Show that if $\circ$ is one of the ten functions of two variables that depend on both variables, then $F(x, y, z) = (x \circ y) \circ z$ depends on all three of its variables. What are the essential variables of $F$ for the six other functions?
5. [M20] Prove the form $f = (x_i \vee f|_{x_i = 0})(\bar x_i \vee f|_{x_i = 1})$ of the Shannon expansion, and show that $\mathrm{ite}(x, h, g) = (\bar x \vee h)(x \vee g)$.
6. [M20] Show that the number of $f \in B_n$ with $f|_{x_1 = 0} \le f|_{x_1 = 1}$ at every point is $3^{2^{n-1}}$. Here $g \le h$ means $g(x) \le h(x)$ for all $x$.
7. [M25] A function is *symmetric* when its value depends only on the number of ones in the point. Show that $B_n$ has $2^{n+1}$ symmetric functions, and that all of them except the two constants depend on every variable.
8. [M22] Show that $\sum_{k=0}^{n} \binom{n}{k} e_k = 2^{2^n}$ and use it to compute $e_3$ from $e_0, e_1, e_2$.

### Lean

Mathlib states that the functions from a finite type to a finite type are counted by the exponent rule (`Fintype.card_fun`), which with `Fintype.card_bool` is the count $2^{2^n}$ of the first theorem for the type `(Fin n → Bool) → Bool`. It also makes `Bool` and every function type into a type of Boolean values a Boolean algebra (`Bool.instBooleanAlgebra`, `Pi.instBooleanAlgebra`), so that the laws of Boolean functions are instances of its lemmas such as `compl_sup` and `inf_sup_left`; the exclusive or of this algebra is the symmetric difference `symmDiff`. The restriction, the Shannon expansion and the count of the functions that depend on all variables are not stated in the project yet.

### Notes and history

Boole wrote the algebra of logic as an algebra of numbers in 1847 and 1854, with the rule $x^2 = x$ that the proof of the laws rests on; his sum was defined only for terms that exclude each other, and the inclusive or of law 1 became standard with Jevons in 1864. De Morgan stated his rules for the complement in 1847. Shannon applied the algebra to switching circuits in 1938, and the expansion bears his name although Boole had it already. The notation $f|_{x_i = b}$ and the word cofactor are common in the literature of logic design. TAOCP treats the sixteen functions of two variables and the laws of their algebra in Section 7.1.1. `CrHa11` Chapter 1 gives the same definitions.
