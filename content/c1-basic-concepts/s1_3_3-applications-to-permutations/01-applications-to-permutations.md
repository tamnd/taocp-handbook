---
title: Applications to permutations, cycle products and inverses in place
follows: "1.3.3"
nodes: ["1.3.3-def-permutation", "1.3.3-(1)", "1.3.3-(2)", "1.3.3-(3)", "1.3.3-(4)", "1.3.3-(5)", "1.3.3-(6)", "Algorithm 1.3.3A", "Program 1.3.3A", "1.3.3-(7)", "1.3.3-(8)", "1.3.3-(9)", "1.3.3-(10)", "1.3.3-(11)", "1.3.3-(12)", "1.3.3-(13)", "1.3.3-(14)", "1.3.3-(15)", "1.3.3-(16)", "1.3.3-(17)", "1.3.3-(18)", "1.3.3-(19)", "Algorithm 1.3.3B", "Program 1.3.3B", "1.3.3-anal-progB", "1.3.3-def-inverse", "Algorithm 1.3.3I", "Program 1.3.3I", "Algorithm 1.3.3J", "Program 1.3.3J", "1.3.3-anal-progIJ", "1.3.3-(20)", "1.3.3-(21)", "1.3.3-(22)", "1.3.3-(23)", "1.3.3-(24)", "1.3.3-(25)", "1.3.3-(26)", "1.3.3-(27)", "1.3.3-(28)", "1.3.3-(29)"]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.5, C1.1.2.6, C1.1.2.7, C1.1.2.10, C1.1.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Applications to permutations, cycle products and inverses in place

### Overview

Section 1.3.3 of TAOCP has two aims. It gives four programs for MIX that are longer than those of Section 1.3.2, and it uses them to teach the structure of a permutation. A permutation can be seen as a rearrangement of objects, and then it falls apart into disjoint cycles. The section writes down this notation, defines the product of two permutations, and builds two algorithms that multiply a list of cycles. Algorithm A works like a person: it scans the input again and again, once for each step of each output cycle. Algorithm B works like a machine: it scans the input once from right to left and keeps the whole current permutation in a table. Then the section shows two ways to replace a permutation of $\{1, \ldots, n\}$ by its inverse inside the same array, Algorithm I (by cycles, with signs as marks) and Algorithm J (by a chain of positive links). The programs are analysed along the way. The last part of the section turns to random permutations. It counts the cycles of a random permutation with the Stirling numbers of the first kind, and it counts the fixed points with derangement numbers and with the principle of inclusion and exclusion.

The section uses Section 1.2.5 for permutations, Section 1.2.6 for binomial coefficients and for the Stirling numbers, Section 1.2.7 for the harmonic numbers, Section 1.2.10 for the mean and the deviation of a count with a generating function, and Section 1.3.2 for MIX programs with frequency counts. C1 proves every statement of the section on its own, with examples that C1 made and ran, and it fixes the meaning of each count by running the MIX programs of this chapter on a MIX simulator. The listings themselves are not printed here. The reader has them in the book, and the chapter describes the structure of each program and the work of each group of lines.

### The ideas

**A permutation has two pictures, a table and a set of cycles.** The table (two-line form) lists each object and its image. The cycle form follows an object to its image, to the image of the image, and so on until the chain returns. Each object lies on exactly one such closed chain. So a permutation is the same thing as a set of disjoint cycles. The cycle form is shorter, and it shows the structure: the lengths of the cycles, the fixed points, the order of the permutation.

**The product of permutations means one after the other, read from left to right.** The text writes $\pi_1\pi_2$ for the permutation that applies $\pi_1$ first. The product of a list of cycles is therefore found by following an object through the cycles from the left. The list does not have to be disjoint. The answer is a permutation, and the work of Algorithms A and B is to write the answer as disjoint cycles.

**Algorithm A tags symbols. Algorithm B keeps a table.** In Algorithm A, each symbol of the input formula that has been used is marked, and the algorithm builds each output cycle by repeated scans of the formula. In Algorithm B, the algorithm reads the formula from the right and keeps, for each name, its image under the part of the formula that it has read. The table needs one exchange for each symbol, plus a search for the name in a list when the names are not numbers. Algorithm A makes a pass over the whole formula for each name, while Algorithm B reads the formula once. This is why the two programs differ in time by a large factor.

**A MIX analysis is a puzzle about counts.** For each group of lines, name the number of executions. Kirchhoff's first law (flow in equals flow out) links the numbers. The remaining numbers have a meaning in the data, such as the number of cycles in the input. A few counts link in a way that only the structure of the problem shows, and one of them (the sum of the three scan steps) needs a special argument.

**Inverting in place is a rewiring of cycles.** To invert a permutation, point each arrow backwards. When the array may not grow, each cycle is rewired one entry at a time, and the algorithm needs a mark for the entries that it has already treated. Algorithm I marks with a minus sign. Algorithm J puts a minus sign on every entry first, and then it uses chains of positive entries as a stack of links. Algorithm I does a fixed amount of work per entry, and Algorithm J does work that grows like $n \ln n$ on average.

**Random permutations: cycles are left-to-right minima, and fixed points have the same statistics for all $n \ge 2$.** If the cycles are written in a fixed canonical order, the parentheses can be dropped without loss, and the cycles become the left-to-right minima of a linear arrangement. This turns the number of cycles into a quantity that Section 1.2.10 has already studied. The number of fixed points is a different problem. The answer is the sum of terms $(z - 1)^j / j!$, whose derivative is the same sum with one term less. This gives the mean $1$ and the variance $1$, for every $n \ge 2$.

C1 differs from the book in these points. It does not use the examples of the book: every example is new and was checked by a program. It proves the correctness of Algorithms A, B and J with explicit invariants, where the book leaves the proofs to the reader or to exercises. It derives the running time of Program B in full (the book leaves this to exercise 10), and it finds the average of the count $A$ of Algorithm J (the book leaves this to exercise 14), which shows the time $n \ln n$ of Algorithm J.

### Definitions, results and proofs

**Definition C1.1.3.3.1 (permutation, two-line form, cycle form, TAOCP Section 1.3.3).** A permutation of a finite set $S$ is a bijection of $S$ to itself. The two-line form of a permutation $\pi$ writes the elements of $S$ in any order in the top row and, under each element $x$, the image $\pi(x)$. A cycle $(x_1\, x_2 \ldots x_k)$ with distinct elements is the permutation that maps $x_1 \mapsto x_2 \mapsto \cdots \mapsto x_k \mapsto x_1$ and fixes all other elements. The cycle form of $\pi$ is a list of cycles with pairwise disjoint sets of elements whose product is $\pi$. The list leaves out the cycles with one element (the fixed points), and the empty list is written $()$ and stands for the identity.

Node: 1.3.3-def-permutation · Lean: not yet stated

*Explanation.* A permutation can be read in two ways. As a rearrangement, the object $x$ moves to the place where $\pi(x)$ stood. As a renaming, the object named $x$ gets the new name $\pi(x)$. The two-line form does not depend on the order of the columns, so a permutation of $n$ objects has $n!$ two-line forms. A cycle of one element is the identity on every element, which is why the cycle form can leave it out. The identity has no cycle of length $2$ or more, and the symbol $()$ marks this. The next result says that the cycle form always exists and that it is almost unique.

*Example.* Let $\mu$ be the map $x \mapsto 4x \bmod 9$ on $S = \{0, 1, \ldots, 8\}$. The images of $0, 1, \ldots, 8$ are $0, 4, 8, 3, 7, 2, 6, 1, 5$. They are distinct, so $\mu$ is a permutation. Follow $1$: $1 \to 4 \to 16 \bmod 9 = 7 \to 28 \bmod 9 = 1$, a cycle $(1\,4\,7)$. Follow $2$: $2 \to 8 \to 32 \bmod 9 = 5 \to 20 \bmod 9 = 2$, a cycle $(2\,8\,5)$. The elements $0$, $3$ and $6$ are fixed ($12 \bmod 9 = 3$ and $24 \bmod 9 = 6$). So the cycle form is $(1\,4\,7)(2\,8\,5)$. The two cycles of length $3$ and the three fixed points use $3 + 3 + 3 = 9$ elements, so no element is lost.

*Proof of the existence and the uniqueness of the cycle form.* Let $\pi$ be a permutation of a finite set $S$ and let $x_1 \in S$. Put $x_{i+1} = \pi(x_i)$. Since $S$ is finite, some value repeats. Let $x_{k+1}$ be the first value that equals an earlier one, say $x_{k+1} = x_r$ with $r \le k$. If $r > 1$, then $x_{k} \neq x_{r-1}$, because $x_1, \ldots, x_k$ are distinct and $r - 1 < k$ and $r - 1 \ge 1$. But $\pi(x_{r-1}) = x_r = \pi(x_k)$, which contradicts the injectivity of $\pi$. So $r = 1$, and $(x_1 \ldots x_k)$ is a cycle that agrees with $\pi$ on its elements. Call its element set the orbit of $x_1$. Two orbits are equal or disjoint: if they share an element, then the chain from that element is in both, and each chain contains the other starting point. Hence $S$ splits into disjoint orbits, and the product of the cycles of the orbits equals $\pi$ on each element. Dropping the orbits of size $1$ gives the cycle form. For uniqueness, take any cycle form. Each cycle lists an orbit of $\pi$, because the chain $x \mapsto \pi(x) \mapsto \cdots$ stays in the cycle that contains $x$. So each cycle of a cycle form is a rotation of the orbit cycle, and the orbit cycles are unique up to the order in which the cycles are written. The cycle form is thus unique up to the order of the cycles and the choice of the first element in each cycle. $\square$

**Example C1.1.3.3.2 (a permutation of six letters in two-line form, TAOCP eq. 1.3.3(1)).** The permutation $\rho$ of $\{a, b, c, d, e, f\}$ that sends $a \mapsto d$, $b \mapsto c$, $c \mapsto e$, $d \mapsto f$, $e \mapsto b$, $f \mapsto a$ has the two-line form

$$\rho = \begin{pmatrix} a & b & c & d & e & f \\ d & c & e & f & b & a \end{pmatrix}.$$

Node: 1.3.3-(1) · Lean: not yet stated

*Explanation.* Each column has an object above and its image below. Under the rearrangement reading, the object at place $a$ moves to place $d$ (first column). Under the renaming reading, the name $a$ becomes the name $d$. The bottom row is a rearrangement of the top row, which is what makes $\rho$ a permutation: no two columns have the same image.

*Example.* The same permutation can be written with the columns in the reverse order:

$$\begin{pmatrix} f & e & d & c & b & a \\ a & b & f & e & c & d \end{pmatrix}.$$

Each column is a column of the first table, so this is the same permutation. Altogether there are $6! = 720$ two-line forms of $\rho$, one for each order of the six columns.

*Proof.* The bottom row of the table above lists $d, c, e, f, b, a$. These are the six letters, each once, so $\rho$ is a bijection, hence a permutation. A two-line form is a choice of an order for the columns. Two different orders give different strings, and each order gives a valid form, so the number of forms is $6! = 720$. $\square$

**Example C1.1.3.3.3 (the same permutation in cycle form, TAOCP eq. 1.3.3(2)).** The permutation $\rho$ of eq. 1.3.3(1) is

$$(a\,d\,f)(b\,c\,e).$$

Node: 1.3.3-(2) · Lean: not yet stated

*Explanation.* Start at $a$: $a \mapsto d \mapsto f \mapsto a$. This closes the cycle $(a\,d\,f)$. The letter $b$ is not yet used: $b \mapsto c \mapsto e \mapsto b$ closes $(b\,c\,e)$. All six letters are used, so the list is complete. The cycle form shows that $\rho$ has two cycles of length $3$ and no fixed point.

*Example.* A fixed point does not appear in the cycle form. Take the permutation $\sigma$ with $a \mapsto d$, $d \mapsto a$, $b \mapsto b$, $c \mapsto e$, $e \mapsto f$, $f \mapsto c$. Its cycle form is $(a\,d)(c\,e\,f)$. The letter $b$ is a fixed point and does not appear.

*Proof.* Apply the existence argument of the definition to $\rho$ with $x_1 = a$ and then $x_1 = b$. It gives the two orbits $\{a, d, f\}$ and $\{b, c, e\}$, and the cycles above. $\square$

**Example C1.1.3.3.4 (other cycle forms of the same permutation, TAOCP eq. 1.3.3(3)).** The permutation $\rho$ of eq. 1.3.3(2) can also be written $(b\,c\,e)(a\,d\,f)$, $(d\,f\,a)(c\,e\,b)$ and $(f\,a\,d)(e\,b\,c)$. The string $(a\,f\,d)(b\,c\,e)$ is a different permutation. In all, $\rho$ has $18$ cycle forms without fixed points.

Node: 1.3.3-(3) · Lean: not yet stated

*Explanation.* A cycle may start at any of its elements, and the cycles may come in any order, because disjoint cycles do not interact. A cycle may not be reversed: $(a\,f\,d)$ sends $a$ to $f$, while $\rho$ sends $a$ to $d$. The reverse of a cycle is its inverse.

*Example.* The string $(a\,f\,d)(b\,c\,e)$ sends $a \mapsto f$, but $\rho(a) = d$, so the string is not $\rho$. The count $18$ is $2! \cdot 3 \cdot 3$: two orders of the two cycles, three starting points for each cycle. A permutation with one cycle of length $4$ and one of length $2$ has $2! \cdot 4 \cdot 2 = 16$ cycle forms.

*Proof of the count.* Suppose that the cycle form of $\pi$ has $k$ cycles of lengths $\ell_1, \ldots, \ell_k$ (all at least $2$). A way to write $\pi$ is an order of the $k$ cycles and, for each cycle, a choice of a starting element. By the uniqueness part of the definition, each such choice gives a valid form, and different choices give different strings (the strings differ in the order of their first symbols or in a first symbol of a cycle, since the elements are distinct). The number of choices is $k! \, \ell_1 \cdots \ell_k$. For $\rho$, $k = 2$ and $\ell_1 = \ell_2 = 3$, so the count is $2 \cdot 3 \cdot 3 = 18$. $\square$

**Definition C1.1.3.3.5 (the product of two permutations, TAOCP eq. 1.3.3(4)).** Let $\pi_1$ and $\pi_2$ be permutations of the same set $S$. The product $\pi_1\pi_2$ is the permutation that applies $\pi_1$ first and $\pi_2$ second:

$$(\pi_1\pi_2)(x) = \pi_2(\pi_1(x)) \qquad (x \in S).$$

Node: 1.3.3-(4) · Lean: not yet stated

*Explanation.* The product of permutations is the composition of the maps, written in the order in which the maps act. Two facts follow at once. The product is associative, so a product of many factors needs no parentheses. The product is not commutative. A reader who knows composition of functions will see that $\pi_1\pi_2$ here is the function $\pi_2 \circ \pi_1$. Many books on algebra use the other order, and so does Mathlib, where `Equiv.Perm.mul_apply` states $(f g)(x) = f(g(x))$. When C1 quotes a Lean result about products, C1 states the order.

*Example.* Let $\rho$ be as above and let $\tau = (a\,b\,c)$, that is $a \mapsto b \mapsto c \mapsto a$ with $d, e, f$ fixed. For $\rho\tau$ (first $\rho$, then $\tau$): $a \mapsto d \mapsto d$, $b \mapsto c \mapsto a$, $c \mapsto e \mapsto e$, $d \mapsto f \mapsto f$, $e \mapsto b \mapsto c$, $f \mapsto a \mapsto b$. In two-line form

$$\rho\tau = \begin{pmatrix} a & b & c & d & e & f \\ d & a & e & f & c & b \end{pmatrix}.$$

For $\tau\rho$ (first $\tau$, then $\rho$): $a \mapsto b \mapsto c$, $b \mapsto c \mapsto e$, $c \mapsto a \mapsto d$, $d \mapsto d \mapsto f$, $e \mapsto e \mapsto b$, $f \mapsto f \mapsto a$:

$$\tau\rho = \begin{pmatrix} a & b & c & d & e & f \\ c & e & d & f & b & a \end{pmatrix}.$$

The two products differ ($a$ goes to $d$ in one and to $c$ in the other).

*Proof.* The product is a bijection of $S$, because a composition of bijections is a bijection. The product is associative: for three permutations, $((\pi_1\pi_2)\pi_3)(x) = \pi_3(\pi_2(\pi_1(x))) = (\pi_1(\pi_2\pi_3))(x)$. The identity map is a unit on both sides. The example shows two permutations with $\rho\tau \neq \tau\rho$, so the product is not commutative in general. $\square$

**Example C1.1.3.3.6 (a product of permutations in cycle form, TAOCP eq. 1.3.3(5)).** With $\rho = (a\,d\,f)(b\,c\,e)$, the product of $\rho$ and the permutation $(a\,b)(d\,e)$ is

$$(a\,d\,f)(b\,c\,e)(a\,b)(d\,e) = (a\,e)(b\,c\,d\,f).$$

Node: 1.3.3-(5) · Lean: not yet stated

*Explanation.* A cycle form is itself a product of permutations: the disjoint cycles $(a\,d\,f)$ and $(b\,c\,e)$ commute, and their product is $\rho$. So a product of cycle forms is a longer list of cycles, and the notation does not need a multiplication sign. The list is not disjoint, because $a$ occurs in $(a\,d\,f)$ and in $(a\,b)$. The answer is found by following each letter through the four factors from left to right.

*Example.* The trace of each letter, with one column for each factor, is

| Letter | after $(a\,d\,f)$ | after $(b\,c\,e)$ | after $(a\,b)$ | after $(d\,e)$ |
|---|---|---|---|---|
| $a$ | $d$ | $d$ | $d$ | $e$ |
| $b$ | $b$ | $c$ | $c$ | $c$ |
| $c$ | $c$ | $e$ | $e$ | $d$ |
| $d$ | $f$ | $f$ | $f$ | $f$ |
| $e$ | $e$ | $b$ | $a$ | $a$ |
| $f$ | $a$ | $a$ | $b$ | $b$ |

The last column is the product: $a \mapsto e$, $b \mapsto c$, $c \mapsto d$, $d \mapsto f$, $e \mapsto a$, $f \mapsto b$. The cycles are $(a\,e)$ and $(b\,c\,d\,f)$.

*Proof.* A product of $r$ factors maps $x$ to $\pi_r(\cdots\pi_2(\pi_1(x)))$ by the definition of eq. 1.3.3(4) and induction on $r$. Each column of the table applies one factor to the entries of the column before. A cycle $(x_1 \ldots x_k)$ maps $x_i \mapsto x_{i+1}$ for $i < k$ and $x_k \mapsto x_1$, and it fixes every letter outside. Row $e$: $(a\,d\,f)$ fixes $e$, $(b\,c\,e)$ maps $e \mapsto b$, $(a\,b)$ maps $b \mapsto a$, $(d\,e)$ fixes $a$. The other rows follow in the same way. The cycle form of the final column is then read by the proof of the definition: $a \to e \to a$ and $b \to c \to d \to f \to b$. $\square$

**Example C1.1.3.3.7 (the product that the programs compute, TAOCP eq. 1.3.3(6)).** The input of Algorithms A and B is a formula, a list of cycles in which one letter may occur many times. For example, the formula

$$(a\,b\,c\,d)(b\,e)(c\,f\,a)(d\,e\,f)$$

has the value $(a\,f)(b\,d\,c\,e)$. The programs of this section take such a formula and produce the disjoint cycle form of its value.

Node: 1.3.3-(6) · Lean: not yet stated

*Explanation.* The hand method follows one letter at a time through the factors and writes the answer cycle by cycle: find the image of the first unused letter, then the image of that image, and so on until the chain returns to the first letter. The method needs only the rule of the product, but it scans the whole formula once for each step of each output cycle. This is the method that Algorithm A turns into a program.

*Example.* The trail of each letter through the four factors is:

| Letter | start | after $(a\,b\,c\,d)$ | after $(b\,e)$ | after $(c\,f\,a)$ | after $(d\,e\,f)$ |
|---|---|---|---|---|---|
| $a$ | $a$ | $b$ | $e$ | $e$ | $f$ |
| $b$ | $b$ | $c$ | $c$ | $f$ | $d$ |
| $c$ | $c$ | $d$ | $d$ | $d$ | $e$ |
| $d$ | $d$ | $a$ | $a$ | $c$ | $c$ |
| $e$ | $e$ | $e$ | $b$ | $b$ | $b$ |
| $f$ | $f$ | $f$ | $f$ | $a$ | $a$ |

So $a \mapsto f \mapsto a$, which is the cycle $(a\,f)$, and $b \mapsto d \mapsto c \mapsto e \mapsto b$, which is $(b\,d\,c\,e)$.

*Proof.* The table is computed with the rule of the product, as in the example above. Check one row: $a$ goes to $b$ in $(a\,b\,c\,d)$; $b$ goes to $e$ in $(b\,e)$; $e$ is not in $(c\,f\,a)$; $e$ goes to $f$ in $(d\,e\,f)$. A permutation of six letters in which $a \mapsto f \mapsto a$ and $b \mapsto d \mapsto c \mapsto e \mapsto b$ has the cycle form $(a\,f)(b\,d\,c\,e)$ by the definition of the cycle form. $\square$

### Algorithms and programs

**Algorithm C1.1.3.3.8 (multiplication of permutations in cycle form by repeated scans, TAOCP Algorithm 1.3.3A).** Input: a formula, that is a list of cycles over names, where a name may occur in several cycles and in one cycle at most once. Output: the cycle form of the product of the formula, with fixed points left out. The algorithm tags the symbols that it has used, and it writes the output cycles one at a time. For each output element it makes one pass from left to right over the whole formula.

Node: Algorithm 1.3.3A · Lean: not yet stated

*The idea.* To find the image of a name $x$ under the formula, carry a value $v$, start with $v = x$, and read the cycles from left to right. In each cycle that contains $v$, replace $v$ by the symbol that follows $v$ in the cycle (the first symbol of the cycle if $v$ is the last). At the end $v$ is the image of $x$. The algorithm does this for the elements of an output cycle one after the other. It marks each symbol that it uses. A symbol that no pass has used yet is the start of an output cycle that has not been written. This works because each name is the start of a path through the formula, and the paths of different names do not share a symbol (the proof below).

*The steps.* In the steps, a closing copy is the symbol that replaces the closing parenthesis of a cycle. It has the name of the first symbol of the cycle.

```text
A1. For each cycle, replace ")" by a closing copy of its first symbol.
    Mark every proper symbol (not "(", not a closing copy) as untagged.
    Set the output to empty.
A2. Find the leftmost untagged proper symbol. If none exists, go to A6.
    Else put START <- that name, append "(" and START to the output,
    tag that symbol, and set v <- the symbol that follows it.
    Set the pass position p to the cell after the one that holds v.
A3. Pass over the cells from p to the right end.
    For each cell c whose name equals v: tag c, set v <- the symbol in the cell
    that follows c, and continue after that cell.
A4. If v differs from START, append v to the output, set p <- first cell,
    and go to A3.
A5. Append ")" to the output. If the cycle just written has the form "(START)",
    delete it. Go to A2.
A6. Stop. The output is the answer. If it is empty, the answer is ().
```

*A worked run.* Let the formula be $\Phi = (a\,b\,c)(a\,b)(d\,e)$. After A1 the cells are (with $*$ for a closing copy) `( a b c a* ( a b a* ( d e d*`. Thirteen cells are in use. By the numbering of eq. 1.3.3(19), $X = 1$, $Y = 13$, $M = 3$, $N = 5$. The run is:

| Step | START | Cells tagged in this step | $v$ at the end of the pass | Output after the step |
|---|---|---|---|---|
| A2, A3 | $a$ | cell of $a$ in cycle 1, then $b$ in cycle 2 | $a$ | `(a` |
| A5 | | $v = $ START, so close; the cycle is $(a)$ and is deleted | | empty |
| A2, A3 | $b$ | $b$ in cycle 1 | $c$ | `(b` |
| A4, A3 | | $c$ in cycle 1, then $a$ in cycle 2 | $b$ | `(b c` |
| A5 | | close | | `(b c)` |
| A2, A3 | $d$ | $d$ in cycle 3 | $e$ | `(b c)(d` |
| A4, A3 | | $e$ in cycle 3 | $d$ | `(b c)(d e` |
| A5 | | close | | `(b c)(d e)` |

Then A2 finds no untagged proper cell (the proper cells are $a, b, c, a, b, d, e$ and all seven are tagged), and the answer is $(b\,c)(d\,e)$. Direct check with the rule of the product: in cycle 1, $a \mapsto b$, then in cycle 2, $b \mapsto a$, and cycle 3 fixes $a$, so $a \mapsto a$. For $b$: cycle 1 gives $c$, and the later cycles fix $c$, so $b \mapsto c$. For $c$: cycle 1 gives $a$, cycle 2 gives $b$, cycle 3 fixes $b$, so $c \mapsto b$. Only cycle 3 moves $d$ and $e$, so they exchange. The answer matches. The algorithm made five passes, one for each of the five names.

*Correctness.* For a name $y$, the path of $y$ is the sequence of cells that the value $v$ uses when $v$ starts as $y$ and the pass goes through the formula from the left. The pass tags each cell that matches $v$ and moves $v$ past it. Four facts prove the algorithm.

1. A closing copy never matches $v$ in a pass. Let a cycle be $(x_1 \ldots x_k)$ and let $c_k$ be its closing copy with the name $x_1$. A pass that has $v = x_1$ meets the cell of $x_1$ before $c_k$, matches it, and gets $v = x_2$ (or $v = x_1$ again only if $k = 1$, and then the match skips $c_k$ because it is the cell that follows). The names in a cycle are distinct, so no later cell of the cycle matches. If $v \ne x_1$ on arrival, the closing copy does not match. In all cases the closing copy is only read as the symbol that follows $x_k$.
2. The pass of $x$ gives $v = $ the image of $x$ at the end. This follows from the rule of the product and from fact 1, by induction on the number of cycles read.
3. Every proper cell lies on the path of exactly one name. The cell $q$ in cycle $c$ with name $s$ is matched when $v = s$ at cycle $c$, and $v$ at cycle $c$ is $\pi_{<c}(y)$ for the name $y$ whose path is followed (here $\pi_{<c}$ is the product of the cycles before $c$). So $q$ lies on the path of $y = \pi_{<c}^{-1}(s)$ and on no other.
4. A pass of the name $x$ starts at the first cell $q_1(x)$ of the formula that has the name $x$. No cycle before $q_1(x)$ contains $x$, so $v = x$ when the pass arrives at $q_1(x)$, and $q_1(x)$ lies on the path of $x$ by fact 3. The cells on the path of $x$ are tagged only by the pass of $x$.

The algorithm keeps this invariant: when A2 runs, the names of the closed output cycles form a union of orbits, and the pass of every such name has run, so all cells on their paths are tagged. Hence a name $s$ that is not in a closed cycle has the cell $q_1(s)$ untagged, and A2 does not stop while such a name exists. Let $q_0$ be the leftmost untagged proper cell and let $s$ be its name. The cell $q_1(s)$ is untagged, and it is not to the right of $q_0$, so $q_1(s) = q_0$. The pass of $s$ then starts exactly at $q_0$, and the cells to the left of $q_0$ do not change $v$ in this pass. So the first pass of the output cycle can start after $q_0$ with $v$ set to the symbol that follows $q_0$.

The passes of A3 and A4 follow $s, \pi(s), \pi^2(s), \ldots$ by fact 2 until $v$ returns to START. This closes an orbit of $\pi$, and the passes tag the paths of all its names. The orbits that the algorithm writes are disjoint, so each name is written once. A name of the formula that is not written has an untagged first cell, so A2 would not have stopped. A name with an orbit of length 1 gives the cycle $(\text{START})$, which A5 deletes. $\square$

*Termination.* Each execution of A2 tags at least one cell, and A3 and A4 tag more. The formula has finitely many cells. Each pass of A3 ends at the right end. Each execution of A4 starts a new pass only after A3 has output one more element of the cycle, and the orbit is finite, so the cycle closes after at most $N$ passes. Hence the algorithm stops.

*Cost.* Let $N$ be the number of distinct names. There are $N$ passes in A3 (one for each output element, including the singleton cycles) and $U + 1$ searches in A2, where $U$ is the number of output cycles with the singletons counted. Each pass costs a number of steps that is linear in the number $16X - 1$ of cells. So the work is of the order $N \cdot X$. Program A below makes this exact.

**Program C1.1.3.3.9 (MIX program for Algorithm A, TAOCP Program 1.3.3A).** The program reads $X$ cards of 16 fields into a table of $16X$ cells, one MIX word for each field. A field holds a name of up to five characters, a parenthesis or blanks. The last cell holds an equals sign that ends the input. The program runs Algorithm A on the first $16X - 1$ cells, removes the cycles of one name, writes the answer into an output area and prints it.

Node: Program 1.3.3A · Lean: not yet stated

*The structure.* The registers have fixed jobs. Register I3 is the cell pointer. Register I1 is the output pointer. Register X holds the value $v$ (the book calls it CURRENT) as a negative number. Register A holds the word "(" during the main work. The cell count $16X - 1$ is kept in a memory word. Cell tags are signs: after step A1 an untagged name cell holds its name as a positive number, and a tagged cell holds it as a negative number. The comparisons of the pass look only at bytes 1 to 5 of a cell, so a tagged cell still matches its name. The program has five parts.

1. Setup and tagging (step A1). A loop walks over all cells once. For a "(" cell it tags the parenthesis, steps to the first symbol of the cycle (blank cells are skipped) and keeps that symbol, tagged, in register X. For a ")" cell it stores the kept symbol in its place (the closing copy). Other cells pass unchanged.
2. The search of step A2. Register I3 is reset to the first cell, and the loop reads cells one at a time, looking for a cell that is untagged and not blank. If I3 reaches the end of the table, the program leaves the loop for the output.
3. The start of an output cycle. The program writes "(" and the first name, saves the name as START, and tags the cell. It then reads the symbol after it into register X. The pass continues from that point. This part runs once for each output cycle.
4. The pass (steps A3 and A4). A loop compares register X with the name in the current cell. A match tags the cell and loads the next cell into X, and the loop goes on two cells further. A mismatch moves on one cell. At the end of the table, X holds the new element. If X differs from START, the program writes it to the output, resets I3 to the first cell, and starts a new pass.
5. The closing (step A5). The program writes ")" and compares the word three places back in the output with "(". If they are equal, the cycle has one name, and the program moves I1 back three places. Then control goes back to the search.

After the end of the search, a short tail writes `()` if the output is empty, pads the output area with blanks, prints it and halts. When the answer fits on one printed line, the tail takes $57u$ before the halt, and $45u$ of this is a block move of 22 words ($1 + 2 \cdot 22 = 45$). Each further printed line adds $5u$, and an empty answer adds $5u$ for the move of `()`. The time formulas below leave this tail out, as they leave out input and output.

*The frequencies.* The book names the number of runs of each part of the program by a letter, and C1 uses the same letters. The table gives each letter, the work of one run and its time in $u$. The times use the standard MIX values: a load, a store or a comparison takes $2u$, a MOVE of $m$ words takes $(1 + 2m)u$, and the other instructions here take $1u$.

| Letter | Work of one run | Time |
|---|---|---|
| (once) | finish the cell count and store it, reset I3 before A1, load "(" into rA, point I1 at the output area | 7 |
| $A$ | A1: read a cell with its sign reversed and test it for "(" | 5 |
| $B$ | A1 at a "(": tag it, step to the next cell, load that symbol with its sign reversed into rX, test it for blank | 6 |
| $C$ | A1: test the cell for ")", step I3, test for the end of the table | 7 |
| $D$ | A1 at a ")": store the tagged first symbol in its place | 2 |
| $E$ | A2: reset I3 to the first cell | 1 |
| $F$ | A2: read a cell with its sign reversed and test for an untagged name | 3 |
| $G$ | A2: step I3, test for the end of the table | 4 |
| $H$ | open an output cycle: write "(" and the name, save START | 8 |
| $J$ | tag a cell, step I3, load the next symbol into rX as a negative magnitude, test it for blank | 6 |
| $K$ | A3: compare the magnitudes of rX and the cell, branch on a match | 3 |
| $L$ | A3: step I3, test for the end of the table | 4 |
| $P$ | end of a pass: compare rX with START | 3 |
| $Q$ | write the new element, step I1, reset I3 | 4 |
| $R$ | close a cycle: write ")" and test for a cycle of one name | 6 |
| $S$ | remove a cycle of one name from the output | 2 |

The jump after the blank test of $B$ and the jump that skips a blank cell after a match run only when blank cells stand inside the formula. As in the book, the analysis assumes that the blank cells are all at the right end, after the last ")".

*Correctness.* Each part does one step of Algorithm A on the table. The one point that needs care is the sign. The search of part 2 sees a cell as untagged when the cell is positive, and the tagging of A1 makes every "(" and every closing copy negative, so the search finds only name cells. The pass of part 4 ignores the sign, as the step A3 of the algorithm requires. By the correctness of Algorithm A, the output is the cycle form of the product. $\square$

**Analysis C1.1.3.3.10 (the time of Program A by its frequencies, TAOCP eq. 1.3.3(7)).** Leaving out input, output and the tail, Program A runs for

$$(7 + 5A + 6B + 7C + 2D + E + 3F + 4G + 8H + 6J + 3K + 4L + 3P + 4Q + 6R + 2S)u.$$

Node: 1.3.3-(7) · Lean: not yet stated

*Explanation.* Formula (7) is a weighted sum of 15 unknown counts. To use it, the counts must be tied to the data: the number of cards, the number of cycles in the input, and so on. Equations (8) to (17) make this tie with two tools. Kirchhoff's first law says that the number of times that control enters a part equals the number of times that control leaves it. The other tool is a direct reading of what a part does: a part that runs once for each "(" has a frequency equal to the number of cycles in the input. The constant 7 is the time of the five instructions that run once: $1u$, $2u$, $1u$, $2u$ and $1u$.

*Example.* C1 ran the program on the formula $\Phi = (a\,b\,c)(a\,b)(d\,e)$ (13 fields on one card, so $X = 1$, and the table has $16X - 1 = 15$ cells, the last two blank, and one more cell with "="). The measured frequencies are

| $A$ | $B$ | $C$ | $D$ | $E$ | $F$ | $G$ | $H$ | $J$ | $K$ | $L$ | $P$ | $Q$ | $R$ | $S$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 3 | 12 | 3 | 4 | 31 | 28 | 3 | 7 | 52 | 55 | 5 | 2 | 3 | 1 |

and (7) gives $7 + 60 + 18 + 84 + 6 + 4 + 93 + 112 + 24 + 42 + 156 + 220 + 15 + 8 + 18 + 2 = 869$. The run on the simulator took $869u$ before the tail and $926u$ before the halt, and $926 - 869 = 57$ is the tail. The output was `(BC)(DE)` (the names are upper case letters on the cards).

*Proof.* Each letter in the table counts the runs of a group of instructions that always run together, so the time of the group is its frequency times the time of one run. The sum of the 16 rows of the table is (7). $\square$

**Analysis C1.1.3.3.11 (the relations of Kirchhoff's law, TAOCP eq. 1.3.3(8)).** The frequencies of Program A satisfy

$$A = C, \qquad E = R + 1, \qquad F = R + G, \qquad H = R, \qquad K = L - R, \qquad Q = P - R.$$

Node: 1.3.3-(8) · Lean: not yet stated

*Explanation.* Each relation balances the flow of control into a part of the program against the flow out of it. The six relations remove six of the fifteen unknowns of (7).

*Example.* In the run on $\Phi$: $A = 12 = C$, $E = 4 = 3 + 1$, $F = 31 = 3 + 28$, $H = 3 = R$, $K = 52 = 55 - 3$ and $Q = 2 = 5 - 3$.

*Proof.* The loop of A1 enters part $A$ at its head and leaves through part $C$ at its end, with no other exit, so $A = C$. The search is entered once after A1 and once after each closing, so $E = 1 + R$. Each read $F$ of the search either finds an untagged name, which opens a cycle ($H$ times), or passes on to the step $G$. So $F = H + G$. A cycle that opens is closed once, and only an open cycle is closed, so $H = R$, and then $F = R + G$. The step $L$ of the pass is entered after each failed comparison, that is $K - (J - H)$ times (each match leads to $J$, and $J - H$ of the runs of $J$ come from a match, since $H$ of them come from the start of a cycle), and after each run of $J$. So $L = K - J + H + J = K + H$, which is $K = L - R$. A pass ends in $P$ and goes on either to $Q$ (a new element) or to $R$ (the closing), so $P = Q + R$. $\square$

**Analysis C1.1.3.3.12 (the number of cells, TAOCP eq. 1.3.3(9)).** The loop of A1 steps over every cell of the table once, so

$$B + C = 16X - 1.$$

Node: 1.3.3-(9) · Lean: not yet stated

*Explanation.* Each run of $C$ moves the cell pointer by one. A "(" moves it by one more in $B$, to step over the first symbol of the cycle. The table has $16X - 1$ cells before the final equals sign.

*Example.* $3 + 12 = 15 = 16 \cdot 1 - 1$.

*Proof.* In the loop of A1, the pointer I3 starts at $0$, and the loop stops when the pointer reaches the cell count $16X - 1$. The pointer grows only in $B$ and in $C$, by one each time, and $C$ compares it with the count after each step. Part $B$ never moves the pointer past the end, because the first symbol of a cycle lies before its ")". So the pointer moves $B + C$ cells in all, and this number is $16X - 1$. $\square$

**Analysis (the number of "(" cells, TAOCP eq. 1.3.3(10)).** $B$ is the number of "(" cells, which is $M$, the number of cycles of the input.

Node: 1.3.3-(10) · Lean: not yet stated

*Explanation.* Part $B$ runs once for each opening parenthesis that the loop of A1 meets, and each cycle of the input has one opening parenthesis.

*Example.* The formula $\Phi$ has $M = 3$ cycles, and $B = 3$.

*Proof.* The test before $B$ is true for exactly the cells that hold "(". The loop of A1 meets every "(" cell, because $B$ steps over the cell after a "(", and that cell is a name. Every cycle of the input has one such cell, and no other cell has the word "(". $\square$

**Analysis (the number of ")" cells, TAOCP eq. 1.3.3(11)).** $D$ is the number of ")" cells, which is also $M$.

Node: 1.3.3-(11) · Lean: not yet stated

*Explanation.* Part $D$ stores a closing copy in place of a ")", once for each cycle of the input.

*Example.* $D = 3 = M$ in the run on $\Phi$.

*Proof.* The test before $D$ is true for exactly the cells that hold ")". The loop of A1 meets every such cell, and each cycle of the input ends with one ")". $\square$

**Analysis C1.1.3.3.13 (the two counts of parentheses are equal, TAOCP eq. 1.3.3(12)).** $B = D$.

Node: 1.3.3-(12) · Lean: not yet stated

*Explanation.* This relation does not follow from Kirchhoff's law, which sees only the flow of control. It comes from the data: each cycle has one "(" and one ")".

*Example.* $B = 3 = D$ in the run on $\Phi$.

*Proof.* Both sides equal $M$ by eqs. (10) and (11). $\square$

**Analysis C1.1.3.3.14 (the number of output cycles, TAOCP eq. 1.3.3(13)).** $H = U$, the number of cycles of the output, with the cycles of one name counted.

Node: 1.3.3-(13) · Lean: not yet stated

*Explanation.* Part $H$ opens one output cycle each time it runs. By eq. (8), $R = H$, so the closing part runs $U$ times as well.

*Example.* $H = 3$, and the product of $\Phi$ has the three cycles $(a)(b\,c)(d\,e)$.

*Proof.* The algorithm writes one cycle for each orbit of the product, the fixed names included, before it removes the cycles of one name. There are $U$ orbits, and each one is opened once. $\square$

**Analysis C1.1.3.3.15 (the number of tags in the passes, TAOCP eq. 1.3.3(14)).** $J = Y - 2M$, the number of name cells of the input.

Node: 1.3.3-(14) · Lean: not yet stated

*Explanation.* The quantity $Y$ counts the nonblank fields of the input, the parentheses included. Each cycle has two parentheses, so the name cells number $Y - 2M$. Part $J$ tags one name cell each time it runs.

*Example.* $Y = 13$ and $M = 3$, so $J = 13 - 6 = 7$. Indeed $\Phi$ has seven name cells ($a, b, c, a, b, d, e$), and the run had $J = 7$.

*Proof.* The nonblank cells are the name cells and the $M + M$ parentheses (eqs. (10) and (11)), so there are $Y - 2M$ name cells. Part $J$ runs once at the start of each output cycle, to tag the first name, and once after each match of the pass. Every name cell lies on the path of exactly one name (fact 3 of the correctness proof of Algorithm A), and it is tagged once, when the pass of that name meets it. A closing copy is never matched (fact 1), and a "(" never equals a name. So $J$ is the number of name cells. $\square$

**Analysis C1.1.3.3.16 (the number of distinct names, TAOCP eq. 1.3.3(15)).** $P = H + Q = N$, the number of distinct names of the input.

Node: 1.3.3-(15) · Lean: not yet stated

*Explanation.* Each name is written to the output once, either as the first name of a cycle (in $H$) or as a later element (in $Q$). A pass ends in $P$ after each of these writes.

*Example.* $P = 5 = 3 + 2 = N$.

*Proof.* Each name of the input lies in exactly one orbit of the product, so it is written once, the fixed names included. The $H$ starts write $H$ names and $Q$ writes the others, so $H + Q = N$. By eq. (8), $Q = P - R$ and $R = H$, so $P = H + Q = N$. $\square$

**Analysis C1.1.3.3.17 (the cycles of one name, TAOCP eq. 1.3.3(16)).** $S = V$, the number of cycles of one name in the output.

Node: 1.3.3-(16) · Lean: not yet stated

*Explanation.* Part $S$ removes each cycle of one name from the output, once.

*Example.* $S = 1 = V$ for $\Phi$, because $a$ is fixed.

*Proof.* The test before $S$ compares the word three places before the output pointer with "(". After a ")" is written, this word is "(" exactly when the cycle just closed has one name. The test runs once for each closed cycle, and it is true for the $V$ cycles of one name. $\square$

**Analysis C1.1.3.3.18 (the total number of steps of the pointer, TAOCP eq. 1.3.3(17)).** The cell pointer moves $(B + C)(P + 1)$ cells in the search and the passes:

$$G + J + L = (B + C)(P + 1).$$

Node: 1.3.3-(17) · Lean: not yet stated

*Explanation.* After A1, the three parts $G$, $J$ and $L$ are the only places where the pointer I3 grows. Each run of a part adds one to the pointer. Kirchhoff's law cannot give this relation, because it does not see where the pointer is, and the proof uses the meaning of the pointer. By eqs. (9) and (15), the right side is $(16X - 1)(N + 1)$.

*Example.* $28 + 7 + 55 = 90 = 15 \cdot 6$.

*Proof.* The pointer is reset to the first cell in $E$ (at each search) and in $Q$ (at each new pass). After a reset, the pointer travels to the cell count $B + C$ before the next reset. The search and the pass compare it with the count after each step, and neither loop leaves early, except at a match. A search that finds a name goes on as a pass from the same place, and a match in a pass moves the pointer twice (once in $J$ and once in $L$). A match never moves the pointer past the end, because the last cell of each cycle is a closing copy, which a pass never matches (fact 1 of the correctness proof of Algorithm A). So each reset is followed by exactly $B + C$ unit steps. The number of resets is $E + Q = (R + 1) + (P - R) = P + 1$ by eq. (8). $\square$

**Analysis C1.1.3.3.19 (the running time of Program A, TAOCP eq. 1.3.3(18)).** With the data quantities of eq. (19), the time of Program A, exclusive of input and output, is

$$\bigl(112NX + 304X - 2M - Y + 11U + 2V - 11\bigr)u.$$

Node: 1.3.3-(18) · Lean: not yet stated

*Explanation.* The formula is linear in $X$, $M$, $Y$, $U$ and $V$, and it has one term in the product $NX$. This term dominates when the number of names and the number of cards both grow: the program makes a full pass over the table for each of the $N$ names, and the table has $16X - 1$ cells.

*Example.* For $\Phi$: $X = 1$, $N = 5$, $M = 3$, $Y = 13$, $U = 3$, $V = 1$. The formula gives $560 + 304 - 6 - 13 + 33 + 2 - 11 = 869$, the measured time. C1 also checked the formula against the simulator on 150 random formulas with up to 4 cards, with no difference.

*Proof.* Eqs. (8) to (16) give $A = C = 16X - 1 - M$, $B = D = M$, $H = R = U$, $E = U + 1$, $F = U + G$, $K = L - U$, $P = N$, $Q = N - U$, $S = V$ and $J = Y - 2M$. Put them into (7):

$$7 + 12(16X - 1 - M) + 8M + (U + 1) + 3(U + G) + 4G + 8U + 6J + 3(L - U) + 4L + 3N + 4(N - U) + 6U + 2V.$$

The terms in $U$ are $U + 3U + 8U - 3U - 4U + 6U = 11U$. So the time is $8 + 12(16X - 1) - 4M + 11U + 2V + 7N + 7(G + L) + 6J$. By eq. (17), $G + L = (16X - 1)(N + 1) - J$, so $7(G + L) + 6J = 7(16X - 1)(N + 1) - J$, and $-J = -Y + 2M$. The time becomes

$$8 + 12(16X - 1) + 7(16X - 1)(N + 1) + 7N - 2M - Y + 11U + 2V.$$

Now $7(16X - 1)(N + 1) + 7N = 112NX + 112X - 7$ and $8 + 12(16X - 1) = 192X - 4$. The sum is $112NX + 304X - 11 - 2M - Y + 11U + 2V$. $\square$

**Definition C1.1.3.3.20 (the data quantities, TAOCP eq. 1.3.3(19)).** For an input formula, $X$ is the number of cards, $Y$ is the number of nonblank fields (the final equals sign is not counted), $M$ is the number of cycles of the input, $N$ is the number of distinct names, $U$ is the number of cycles of the output with the cycles of one name counted, and $V$ is the number of cycles of one name in the output.

Node: 1.3.3-(19) · Lean: not yet stated

*Explanation.* These six numbers carry all the dependence of the running time on the data. The first four describe the input, and the last two describe the answer. The numbers $U$ and $V$ are known only after the work. A bound on the time uses the facts $U \le N$ and $V \le U$.

*Example.* Take the formula $(a\,b)(b\,c)(c\,d)(d\,e)$. It has 16 nonblank fields, and with the final equals sign it needs 17 fields, so $X = 2$, $Y = 16$, $M = 4$ and $N = 5$. Follow $a$: the first factor sends it to $b$, the second sends $b$ to $c$, the third sends $c$ to $d$, and the fourth sends $d$ to $e$. In the same way $e \mapsto d$, $d \mapsto c$, $c \mapsto b$ and $b \mapsto a$. The product is the single cycle $(a\,e\,d\,c\,b)$, so $U = 1$ and $V = 0$. Eq. (18) gives $1120 + 608 - 8 - 16 + 11 + 0 - 11 = 1704$. The simulator measured $1704u$ before the tail and printed `(AEDCB)`.

*Proof.* The definition is a list of names for counts. The bounds $U \le N$ and $V \le U$ hold because the orbits of the product partition the $N$ names and each cycle of one name is an orbit. $\square$

**Algorithm C1.1.3.3.21 (multiplication of permutations in cycle form with a table, TAOCP Algorithm 1.3.3B).** Input and output are those of Algorithm A. The algorithm reads the formula once from right to left. It keeps a list of the names that it has met, and for each name $j$ in the list a table entry $T[j]$. After the algorithm has read a suffix of the formula, $T[j]$ is the image of the name $j$ under the product of that suffix. A register $Z$ carries a value from one symbol to the next inside a cycle. When the whole formula has been read, $T$ is the product, and the algorithm writes its cycles.

Node: Algorithm 1.3.3B · Lean: not yet stated

*The idea.* Let $S$ be a suffix of the formula and let $(x_1\,x_2 \ldots x_k)$ be the cycle just before it. The product of the longer suffix is the cycle followed by $S$. A name $x_i$ with $i < k$ goes to $x_{i+1}$ in the cycle, and then to $T[x_{i+1}]$ in $S$. The name $x_k$ goes to $x_1$ and then to $T[x_1]$. The names outside the cycle are unchanged. So the new table is $T'[x_i] = T[x_{i+1}]$ for $i < k$, and $T'[x_k] = T[x_1]$. A right-to-left reading of the cycle can make this change with one pass and one register: read $x_k$, then $x_{k-1}$, down to $x_1$. At each name, put the old content of the register into the entry of the name and take the old entry into the register. The first entry that is changed (the entry of $x_k$) has no value to receive, so the algorithm puts a hole there and fills the hole at the end with the value of $x_1$.

*The steps.* In the steps, the list of names is $L$, with $L[1], L[2], \ldots$ in order of first arrival, and $s$ is the length of $L$. The symbol $0$ means "no value" ($T$ values are always at least $1$).

```text
B1. s <- 0. Set the reading position to the right end of the formula.
B2. Read the next symbol from the right. If the formula is exhausted, go to B6.
    If the symbol is ")", set Z <- 0 and hole <- 0 and repeat B2.
    If the symbol is "(", go to B5.
    Else the symbol is a name; go to B3.
B3. Find j with L[j] = name. If no j exists, set s <- s+1, L[s] <- name,
    T[s] <- s, and j <- s.
B4. Swap: t <- T[j], T[j] <- Z, Z <- t. If the old Z was 0, set hole <- j.
    Go to B2.
B5. T[hole] <- Z. Go to B2.
B6. For m = s, s-1, ..., 1: if m is unmarked and T[m] != m, write a cycle
    starting at m: follow m, T[m], T[T[m]], ... writing L[.] and marking
    each, until the start returns. Write "(" before and ")" after.
```

*A worked run.* The formula is $\Phi = (a\,b\,c)(a\,b)(d\,e)$ again. The algorithm reads from the right. The list $L$ grows as $e, d, b, a, c$ (so the names have the numbers $e = 1$, $d = 2$, $b = 3$, $a = 4$, $c = 5$). The rows show $T[1..5]$ (a `0` is a hole, and a blank is a name not yet in the list) and $Z$ after each symbol.

| Symbol read | $Z$ after | $T$ after |
|---|---|---|
| `)` | 0 | |
| $e$ | 1 | 0 |
| $d$ | 2 | 0, 1 |
| `(` | 2 | 2, 1 |
| `)` | 0 | 2, 1 |
| $b$ | 3 | 2, 1, 0 |
| $a$ | 4 | 2, 1, 0, 3 |
| `(` | 4 | 2, 1, 4, 3 |
| `)` | 0 | 2, 1, 4, 3 |
| $c$ | 5 | 2, 1, 4, 3, 0 |
| $b$ | 4 | 2, 1, 5, 3, 0 |
| $a$ | 3 | 2, 1, 5, 4, 0 |
| `(` | 3 | 2, 1, 5, 4, 3 |

Check the rows of the last cycle $(a\,b\,c)$. After `)`, the register is $Z = 0$. The name $c$ has number $5$. It is new, so $T[5] = 5$. The swap gives $Z = 5$ and $T[5] = 0$, and the hole is $5$. The name $b$ has number $3$ with $T[3] = 4$ (before this row, $T[3]$ held the image of $b$ under the suffix $(a\,b)(d\,e)$, which is $a$, number $4$). The swap puts $Z = 5$ into $T[3]$ and takes $4$ into $Z$. The name $a$ (number $4$) has $T[4] = 3$ before the swap (under the suffix, $a \mapsto b$, number $3$), and the swap puts $4$ into $T[4]$ and takes $3$ into $Z$. At `(`, $T[5] \leftarrow 3$. The final table is $T = [2, 1, 5, 4, 3]$. Its cycles, by the list $e, d, b, a, c$, are: $1 \leftrightarrow 2$ (that is $e \leftrightarrow d$), $3 \to 5 \to 3$ (that is $b \to c \to b$), and $4$ is fixed ($a$). The product is $(b\,c)(d\,e)$, the same as the answer of Algorithm A. The output step starts from $m = 5$ (the name $c$) and writes $(c\,b)$, skips $m = 4$ (fixed) and $m = 3$ (marked), starts at $m = 2$ and writes $(d\,e)$, and skips $m = 1$. The written form is $(c\,b)(d\,e)$.

*Correctness.* Claim: after B4 or B5 has handled all symbols of a suffix $S$, $T[j]$ is the image of $L[j]$ under the product of $S$ for every name $j$ in the list, except for the entries in the cycle that is being read, where the claim holds after B5. The proof is by induction on the number of symbols read. For a name not yet in the list, the product of the suffix is the identity on it, and B3 sets $T[s] = s$, which is the identity. For a cycle $(x_1 \ldots x_k)$ read from the right, the symbols are met in the order $x_k, x_{k-1}, \ldots, x_1$. Let $T_0$ be the table before the cycle. When $x_k$ is read, $Z = 0$, so B4 sets $T[x_k] = 0$, takes $Z = T_0[x_k]$ and records the hole $x_k$. When $x_i$ is read for $i < k$, B4 sets $T[x_i] = Z = T_0[x_{i+1}]$ (by induction on $i$ from $k - 1$ down) and takes $Z = T_0[x_i]$. At the "(", $Z = T_0[x_1]$, and B5 sets $T[x_k] = T_0[x_1]$. Hence the new table is $T'[x_i] = T_0[x_{i+1}]$ and $T'[x_k] = T_0[x_1]$, as the idea requires. Names outside the cycle are not touched. A name that is read for the first time inside the cycle gets $T_0[x] = x$ (the identity) in B3, which is the correct image under the empty suffix. One check is the case $k = 1$: $T[x_1] \leftarrow 0$, $Z \leftarrow T_0[x_1]$, then B5 sets $T[x_1] \leftarrow T_0[x_1]$, and nothing changes. At the end of the formula $T$ is the product of the whole formula, and the cycle writing of B6 is the construction of the proof of the cycle form from the table. $\square$

*Termination.* B2 reads one symbol each time and the formula is finite. B3 searches a finite list. B6 marks at least one entry in each cycle that it writes, and the loop on $m$ is finite.

*Cost.* The algorithm does a constant amount of work for each symbol, plus the search of B3. The search takes at most the length of the list. So the time is linear in the length of the formula when the names are small numbers (no search), and it is at most the length times $N$ when the names must be looked up. Program B has the exact count.

**Program C1.1.3.3.22 (MIX program for Algorithm B, TAOCP Program 1.3.3B).** The program takes the same card input as Program A. It reads the table of $16X - 1$ cells from the right end to the left end. A search of the list of names uses a sentinel at the head of the list so that the loop has only one test.

Node: Program 1.3.3B · Lean: not yet stated

*The structure.* Register I2 is the reading position and it counts down. Register X is $Z$ (a value carried in a cycle). Register I3 is $s$, the length of the list. Register I4 is the search index and, after the search, the number $j$ of the name. Register I1 is the hole. The list of names is the array `X` and the table is `T`. The five parts are as follows.

1. Fetch. The program decreases I2 and loads the cell. A blank cell ends the cycle part (it only advances the loop). A ")" resets register X to $0$. A "(" stores the register in the hole.
2. Search. For a name, the program stores it at the head of the list (the sentinel), and loops down the list from the top until the name matches. A match at the head means that the name is new.
3. Insert. A new name gets the next number, and its table entry is set to the number itself.
4. Rotate. The program loads the old table entry, stores register X in its place, and moves the old entry into register X (a rotation of rA and rX by five bytes does this swap in one instruction). If the old value of X was $0$, the program remembers the number as the hole.
5. Write. After the last cell, a loop on $m$ from $s$ down to $1$ writes the cycles by following $T$ and marks the written names in the list by changing their sign.

*The groups and their times.* As in Program A, the instructions are grouped by equal frequency. Let $W = 16X - 1$, let $E = Y - 2M$ be the number of names in the input, and let $F$ be the number of steps of the search loop. The table gives each group, its time in $u$ for one run and the frequency.

| Group | Work | Time | Frequency |
|---|---|---|---|
| setup | start | 2 | 1 |
| restart at ")" | $Z \leftarrow 0$ | 1 | $M + 1$ |
| fetch | decrease position, load cell, test blank | 4 | $W$ |
| test ")" | compare and branch | 3 | $Y$ |
| test "(" | compare and branch | 3 | $Y - M$ |
| search set up | set the index and the sentinel | 3 | $E$ |
| search step | one step of the loop | 4 | $F$ |
| search result | test whether found | 1 | $E$ |
| new name | increase $s$, store name and table entry | 6 | $N$ |
| rotate | swap of the table entry and $Z$ | 7 | $E$ |
| hole | remember the hole | 2 | $M$ |
| left parenthesis | store $Z$ at the hole | 2 | $M$ |
| continue | test the position | 1 | $W - Y + M$ |
| output set up | pointer and test for $s = 0$ | 2 | 1 |
| output loop test | load mark, test | 3 | $N$ |
| fixed test | compare $T[m]$ with $m$ | 3 | $U$ |
| cycle open and close | write "(" and ")" | 6 | $U - V$ |
| cycle body | one name written and marked | 10 | $N - V$ |
| step down | decrease $m$ and test | 2 | $N$ |

C1 ran the program on $\Phi = (a\,b\,c)(a\,b)(d\,e)$: $X = 1$, $W = 15$, $Y = 13$, $M = 3$, $N = 5$, $U = 3$, $V = 1$, and the search made $F = 20$ steps. The program wrote `(CB)(DE)`. It ran for $427u$ up to the end of the output loop, and for $485u$ up to and including the halt, since the output tail is the one of Program A ($57u$, then the halt). The sum of the table is $2 + 4 + 60 + 39 + 30 + 21 + 80 + 7 + 30 + 49 + 6 + 6 + 5 + 2 + 15 + 9 + 12 + 40 + 10 = 427$, as measured.

*Correctness.* The program follows the steps of Algorithm B. The sentinel makes the search loop safe: the name is stored at the head of the list before the loop, so the loop ends at the latest at the head, and a match at the head means "not found". The operations on registers do what the steps say, with the one instruction that swaps rA and rX. The output loop visits $m = s, s - 1, \ldots, 1$. It skips a name whose mark is set and a fixed name ($T[m] = m$). For a name that is neither, it writes the whole cycle that follows $m$ and marks each of its names, so a cycle is written once. By the correctness of Algorithm B, the output is the cycle form of the product. $\square$

**Analysis C1.1.3.3.23 (running time of Program B, TAOCP exercise 1.3.3-10 and the text of Program B).** The time of Program B, exclusive of input and output, is given below. The symbols are $X, Y, M, N, U, V$ from eq. 1.3.3(19), and $F$ is the number of steps of the search loop; the search steps satisfy $E \le F \le NE$ with $E = Y - 2M$. The time is

$$\bigl(80X + 16Y - 19M + 4F + 21N + 9U - 16V\bigr)u,$$

Node: 1.3.3-anal-progB · Lean: not yet stated

*Explanation.* The first part of the time is the fetch of every cell of the table and is proportional to the number of cards. The second part is the work for every name, and the term with $F$ is the cost of the search. If a program uses an index $j$ directly (the names are numbers), then $F$ is not needed. The $NX$ term is at most $64NX$, because $F \le NE \le N(16X - 1)$ gives $4F \le 64NX$. Program A has exactly $112NX$ as its leading term, so for large $N$ and $X$ Program B is faster by a factor of at least $112/64 = 1.75$ in the worst case, and the factor is much larger when the average search is short.

*Example.* On $\Phi$: $X = 1$, $Y = 13$, $M = 3$, $F = 20$, $N = 5$, $U = 3$, $V = 1$. The formula gives $80 + 208 - 57 + 80 + 105 + 27 - 16 = 427$, as measured. For the same formula, Program A takes $869u$. The relation $E \le F \le NE$ reads $7 \le 20 \le 35$.

*Proof.* The frequencies follow from the structure. Each of the $W = 16X - 1$ cells is fetched once. A cell is blank, ")" , "(" or a name. The nonblank cells number $Y$ and the test for ")" runs for each of them. The ")" cells number $M$, so the test for "(" runs $Y - M$ times. The "(" cells number $M$, so the names number $E = Y - 2M$. The search runs once for each name. A name is new once for each distinct name, which is $N$ times. The rotate group runs once for each name. The hole is recorded once for each cycle (the first name that is read after a ")" finds $Z = 0$), so it runs $M$ times, and the "(" group runs $M$ times. The continue group is reached from a blank cell ($W - Y$ times) and from a "(" ($M$ times). The output loop tests each of the $N$ names once (the loop on $m$ has one entry for each name). The test for a fixed name runs for each unmarked name, which is once for each cycle of $T$ (the number $U$ of cycles, singletons included). Of these, $V$ are fixed, so $U - V$ cycles are written. Each of the $N - V$ names in a written cycle is written once. Add the group times:

$$2 + (M + 1) + 4W + 3Y + 3(Y - M) + 3E + 4F + E + 6N + 7E + 2M + 2M + (W - Y + M) + 2 + 3N + 3U + 6(U - V) + 10(N - V) + 2N.$$

The constants are $2 + 1 + 2 = 5$. The terms in $M$: $M - 3M + 2M + 2M + M = 3M$. The terms in $W$: $4W + W = 5W$. The terms in $Y$: $3Y + 3Y - Y = 5Y$. The terms in $E$ are $3E + E + 7E = 11E = 11Y - 22M$. The terms in $N$: $6N + 3N + 10N + 2N = 21N$. The terms in $U$ and $V$: $3U + 6U = 9U$ and $-6V - 10V = -16V$. So the total is $5 + 5W + 16Y - 19M + 4F + 21N + 9U - 16V$. With $W = 16X - 1$, $5 + 5W = 80X$. For the bounds on $F$: a search for a name that sits at place $p$ of a list of length $s$ takes $s - p + 1$ steps, and a search for a new name takes $s + 1$ steps with $s \le N - 1$. Every search takes at least one step and at most $N$ steps, so $E \le F \le NE$. $\square$

**Definition C1.1.3.3.24 (the inverse of a permutation, TAOCP Section 1.3.3).** For a permutation $\pi$, its inverse $\pi^{-}$ is the unique permutation with $\pi^{-}(\pi(x)) = x$ for all $x$. In the two-line form, exchange the two rows. In the cycle form, reverse the order of the names in each cycle.

Node: 1.3.3-def-inverse · Lean: not yet stated

*Explanation.* The inverse undoes the permutation, so $\pi\pi^{-}$ (first $\pi$, then $\pi^{-}$) is the identity, and so is $\pi^{-}\pi$. The map $\pi \mapsto \pi^{-}$ is its own inverse. The inverse of a product reverses the order: $(\pi_1\pi_2)^{-} = \pi_2^{-}\pi_1^{-}$. In Mathlib the inverse of `σ : Equiv.Perm α` is `σ⁻¹`, and `Equiv.Perm.inv_def` says that it is the inverse equivalence `σ.symm`.

*Example.* The permutation $\rho = (a\,d\,f)(b\,c\,e)$ has the inverse $(f\,d\,a)(e\,c\,b)$, which is the same as $(a\,f\,d)(b\,e\,c)$. Check: $\rho(a) = d$ and the inverse sends $d$ to $a$. Also $\rho(b) = c$ and the inverse sends $c$ to $b$. For the array form on $\{1, \ldots, 4\}$, take the arrangement $[3, 1, 4, 2]$ (that is $X[1] = 3$, $X[2] = 1$, $X[3] = 4$, $X[4] = 2$). The inverse has $X^{-}[3] = 1$, $X^{-}[1] = 2$, $X^{-}[4] = 3$, $X^{-}[2] = 4$, which is $[2, 4, 1, 3]$. In cycle form, $[3, 1, 4, 2] = (1\,3\,4\,2)$ and $[2, 4, 1, 3] = (1\,2\,4\,3)$, the reversed cycle.

*Proof.* The inverse of a bijection is a bijection, and it exists and is unique. The two-line rule: the column $\binom{x}{\pi(x)}$ becomes $\binom{\pi(x)}{x}$. For the cycle rule, if $\pi$ has the cycle $(x_1 \ldots x_k)$, then $\pi^{-}(x_{i+1}) = x_i$ for $i < k$ and $\pi^{-}(x_1) = x_k$, which is the cycle $(x_k\,x_{k-1} \ldots x_1)$, the reversed one. For the product, $(\pi_2^{-}\pi_1^{-})$ applied after $\pi_1\pi_2$ gives $\pi_1^{-}(\pi_2^{-}(\pi_2(\pi_1(x)))) = x$. $\square$

**Algorithm C1.1.3.3.25 (inverse in place, with signs as marks, TAOCP Algorithm 1.3.3I).** Input: an array $X[1..n]$ that holds a permutation of $\{1, \ldots, n\}$ with $X[k] = \pi(k)$. Output: the same array with $X[k] = \pi^{-}(k)$. The algorithm needs only a constant number of extra variables. It marks the entries that belong to a cycle that has been treated by a negative sign.

Node: Algorithm 1.3.3I · Lean: not yet stated

*The idea.* The algorithm treats the cycles one at a time, starting each from its largest name (it uses $m = n, n - 1, \ldots, 1$ and a cycle is treated at its largest name, because the larger names have been treated before). Take a cycle $m_0 \to m_1 \to \cdots \to m_{k-1} \to m_0$. The inverse has $X[m_t] = m_{t-1}$. The algorithm walks the cycle once. At each name $m_t$, it replaces $X[m_t]$ by the previous name with a minus sign, so $X[m_t] = -m_{t-1}$. This is possible without losing information because the next name $m_{t+1}$ has been read into a variable before the entry is overwritten. At the end, the entry of $m_0$ gets its final value $m_{k-1}$ with a plus sign. The other entries of the cycle keep the minus sign, and the loop on $m$ flips the sign back to plus when it reaches each of them, because they are smaller than $m_0$.

*The steps.*

```text
I1. m <- n, j <- -1.
I2. i <- X[m]. If i < 0, go to I5.
I3. X[m] <- j, j <- -m, m <- i, i <- X[m].
I4. If i > 0, go to I3. Else i <- j.
I5. X[m] <- -i.
I6. m <- m - 1. If m > 0, go to I2.
```

*A worked run.* Let $\pi = [4, 7, 3, 1, 2, 5, 6]$ ($n = 7$), with the cycles $(1\,4)(2\,7\,6\,5)(3)$. The inverse is $[4, 5, 3, 1, 6, 7, 2]$. The table shows the array after each execution of I5 (the value of $m$ is the value when I5 runs; for $m = 7$ the cycle $(2\,7\,6\,5)$ is rewired).

| $m$ at I2 | Array after I5 | What happens |
|---|---|---|
| 7 | $[4, -5, 3, 1, -6, -7, 2]$ | the cycle of 7 is rewired; $X[7]$ gets 2 |
| 6 | $[4, -5, 3, 1, -6, 7, 2]$ | $X[6] < 0$, so the sign is flipped |
| 5 | $[4, -5, 3, 1, 6, 7, 2]$ | flip |
| 4 | $[-4, -5, 3, 1, 6, 7, 2]$ | the cycle $(1\,4)$ is rewired at its largest name 4 |
| 3 | $[-4, -5, 3, 1, 6, 7, 2]$ | the fixed point 3 gets $X[3] = 3$ again |
| 2 | $[-4, 5, 3, 1, 6, 7, 2]$ | flip |
| 1 | $[4, 5, 3, 1, 6, 7, 2]$ | flip |

The first row in detail: For $m = 7$: $i = X[7] = 6 > 0$. I3: $X[7] \leftarrow -1$, $j \leftarrow -7$, $m \leftarrow 6$, $i \leftarrow X[6] = 5$. I4: $i > 0$, so I3 again: $X[6] \leftarrow -7$, $j \leftarrow -6$, $m \leftarrow 5$, $i \leftarrow X[5] = 2$. Again: $X[5] \leftarrow -6$, $j \leftarrow -5$, $m \leftarrow 2$, $i \leftarrow X[2] = 7$. Again: $X[2] \leftarrow -5$, $j \leftarrow -2$, $m \leftarrow 7$, $i \leftarrow X[7] = -1$. I4: $i < 0$, so $i \leftarrow j = -2$. I5: $X[7] \leftarrow 2$. The array is $[4, -5, 3, 1, -6, -7, 2]$.

*Correctness.* Take the moment when the algorithm treats a cycle at its largest name $m_0$ (all names larger than $m_0$ belong to treated cycles and have final values with a plus sign, and the entries of the names smaller than $m_0$ in treated cycles have minus signs, or have been flipped to plus). Since $X[m_0] > 0$, the algorithm enters I3. In the pass through I3, the variables are as follows. At the first run, $X[m_0] \leftarrow j_0$ where $j_0$ is some negative value, $j \leftarrow -m_0$, $m \leftarrow m_1 = \pi(m_0)$, and $i \leftarrow X[m_1] = \pi(m_1) = m_2$. At the $t$-th run, $X[m_t] \leftarrow -m_{t-1}$, $j \leftarrow -m_t$, $m \leftarrow m_{t+1}$, $i \leftarrow m_{t+2}$. The run continues while $i > 0$. The entries $X[m_t]$ for $t \ge 1$ are positive until they are overwritten (names of the cycle that is not yet treated, never touched), and the entry of $m_0$ is the negative value $j_0$ after the first run, so the test $i > 0$ fails exactly when $m$ has come back to $m_0$ (the cycle is closed) and $i = X[m_0] = j_0 < 0$. At that point $j = -m_{k-1}$. So $i \leftarrow -m_{k-1}$, and I5 sets $X[m_0] \leftarrow m_{k-1} = \pi^{-}(m_0)$. The entries of $m_1, \ldots, m_{k-1}$ are $-m_0, \ldots, -m_{k-2}$, which are the negatives of their inverse values. The loop on $m$ meets each of them later (they are smaller than $m_0$) with $X[m] < 0$, and I5 sets $X[m] \leftarrow -X[m]$, the final value. For a fixed point $m_0$: I3 sets $X[m_0] \leftarrow j$, $j \leftarrow -m_0$, $m \leftarrow m_0$, $i \leftarrow X[m_0] = j_{\text{old}} < 0$; then $i \leftarrow j = -m_0$ and I5 gives $X[m_0] = m_0$. A name larger than all the others of the cycle is $m_0$ because the loop meets the names in decreasing order and every name of the cycle is untreated until its cycle is reached. At the end every cycle has been treated, so $X = \pi^{-}$. $\square$

*Termination.* The loop on $m$ goes from $n$ down to $1$. Each I3 run advances along a cycle, and the cycle is finite and closes by the sign test. Hence the algorithm stops.

*Cost.* The loop of I2 runs $n$ times. The run of I3 happens once for each name: each name is visited once on its cycle. I5 runs $n$ times. The algorithm does a constant amount of work for each name, plus a constant amount for each cycle (the step $i \leftarrow j$). The time is of the form $a n + b C$, where $C$ is the number of cycles.

**Program C1.1.3.3.26 (MIX program for Algorithm I, TAOCP Program 1.3.3I).** The program holds $m$ in rI1 and $j$ in rI3. Register I2 holds $-i$, not $i$: the program loads $X[m]$ with its sign reversed. Then the test $i < 0$ of I2 is a jump on a positive rI2, the test $i > 0$ of I4 is a jump on a negative rI2, and the store of I5 writes $-i$ with no extra work. The array is at `X` with $X[1]$ at `X+1`. The program has four parts: a loop head that loads $-X[m]$ and tests its sign; the body of I3 and I4 (one store, two enter instructions, one load with the sign reversed, and the jump of I4); the change $i \leftarrow j$, which is one enter instruction; and the store of I5 with the loop control of I6.

Node: Program 1.3.3I · Lean: not yet stated

*The groups and the time.* The groups are: setup ($2u$, once); load and test of I2 ($3u$, $n$ times); the body of I3 and I4 ($7u$, once for each name, so $n$ times in total); the change $i \leftarrow j$ ($1u$, once for each cycle, $C$ times); the store of I5 ($2u$, $n$ times); and the loop control ($2u$, $n$ times). So the time is

$$T_I = (14n + C + 2)u.$$

*Explanation.* The constant $14 = 3 + 7 + 2 + 2$ is the sum of the four groups that run $n$ times. The halt is not counted.

*Example.* For $\pi = [4, 7, 3, 1, 2, 5, 6]$, $n = 7$ and $C = 3$, so $T_I = 98 + 3 + 2 = 103u$. A MIX simulator gave $103u$ before the halt. C1 also ran the program on 300 random permutations of 1 to 9 names. In each case the array became the inverse and the time was exactly $14n + C + 2$.

*Proof.* The load-and-test group is the head of the loop, entered for each $m$, so $n$ times. The body of I3 runs once for each name of each cycle, which is $n$ times in all, because the cycles partition the names. The step $i \leftarrow j$ is made at I4 when the cycle closes, once for each cycle. The group of I5 and the loop control run once for each value of $m$. Add: $2 + 3n + 7n + C + 2n + 2n = 14n + C + 2$. $\square$

**Algorithm C1.1.3.3.27 (inverse in place by chains, TAOCP Algorithm 1.3.3J).** Input and output are those of Algorithm I. The algorithm first negates every entry. Then it treats the names from $n$ down to $1$. For each $m$ it follows a chain of positive entries until it finds a negative entry, and it uses the chain to put $m$ at the position $\pi(m)$ and to repair the link of the chain.

Node: Algorithm 1.3.3J · Lean: not yet stated

*The idea.* After a name $v$ has been treated, the entry at $\pi(v)$ must hold $v$ with a plus sign. The inverse of the permutation restricted to the names not yet treated is not a stored array, so the algorithm keeps it as a chain: a positive entry $X[k] = v$ says "the name $v$ comes before $k$" and links $k$ to $v$. The negative entries mark the heads of the chains. To treat $m$, the algorithm follows the chain that starts at $m$ until it finds a head, and then it splices the name $\pi(m)$ out of the heads, writing $m$ at $\pi(m)$.

*The steps.*

```text
J1. For k = 1..n: X[k] <- -X[k]. Set m <- n.
J2. j <- m.
J3. i <- X[j]. If i > 0, set j <- i and repeat J3.
J4. X[j] <- X[-i]. X[-i] <- m.
J5. m <- m - 1. If m >= 1, go to J2.
```

*A worked run.* Take the same $\pi = [4, 7, 3, 1, 2, 5, 6]$. After J1 the array is $[-4, -7, -3, -1, -2, -5, -6]$. The table gives the number $t$ of runs of J3 and the array after J4 for each $m$.

| $m$ | $t$ | Array after J4 |
|---|---|---|
| 7 | 1 | $[-4, -7, -3, -1, -2, 7, -5]$ |
| 6 | 2 | $[-4, -7, -3, -1, 6, 7, -2]$ |
| 5 | 3 | $[-4, 5, -3, -1, 6, 7, -7]$ |
| 4 | 1 | $[4, 5, -3, -4, 6, 7, -7]$ |
| 3 | 1 | $[4, 5, 3, -4, 6, 7, -7]$ |
| 2 | 4 | $[4, 5, 3, -4, 6, 7, 2]$ |
| 1 | 2 | $[4, 5, 3, 1, 6, 7, 2]$ |

Check the first rows. For $m = 7$: $j = 7$, $i = X[7] = -6 \le 0$ at once. J4: $X[7] \leftarrow X[6] = -5$ and $X[6] \leftarrow 7$. For $m = 6$: $j = 6$, $i = X[6] = 7 > 0$, so $j \leftarrow 7$, and $i = X[7] = -5 \le 0$. J4: $X[7] \leftarrow X[5] = -2$ and $X[5] \leftarrow 6$. The final array is the inverse $[4, 5, 3, 1, 6, 7, 2]$. The total number of runs of J3 is $1 + 2 + 3 + 1 + 1 + 4 + 2 = 14$.

*Correctness.* Let $\psi = \pi^{-}$ be the inverse (not stored). Let $D = \{m + 1, \ldots, n\}$ be the names that have been treated at the start of the iteration for $m$, let $P = \{1, \ldots, n\} \setminus \pi(D)$, and let $g: P \to P$ be the map that sends $k \in P$ to the first of $\pi(k), \pi^2(k), \ldots$ that lies in $P$. The map $g$ is a permutation of $P$ (it is the permutation $\pi$ with the names of $\pi(D)$ spliced out of its cycles). Invariant: at the start of the iteration for $m$, $X[\pi(v)] = v$ for every $v \in D$, and $X[k] = -g(k)$ for every $k \in P$.

The invariant holds at the start. When $m = n$, $D$ is empty, $P$ is the whole set, $g = \pi$, and J1 has made $X[k] = -\pi(k)$. Suppose that it holds for $m$. Names $k \in \pi(D)$ have positive entries. The names in $P$ have negative entries. In J3 the chain goes from $j = m$ to $\psi(j)$ as long as $j \in \pi(D)$, because then $X[j] = \psi(j) > 0$. The chain stops at the first $j \in P$. It stops, because the chain would return to $m$ only by passing through $\psi(j') = m$ with $m \in D$, which is false. Let $t$ be the number of steps, so $j = \psi^t(m)$. The names $\pi(j), \ldots, \pi^t(j) = m$ are in $\pi(D)$ for $t \ge 1$ (each is a step of the chain), except that $j = \psi^t(m) \in P$ itself. So the next name of the cycle after these that is in $P$ is $\pi^{t+1}(j) = \pi(m)$, which is in $P$ because $m \notin D$. Hence $g(j) = \pi(m)$. (For $t = 0$, $j = m \in P$ and $g(m) = \pi(m)$ directly.) At J3 the final $i = X[j] = -g(j) = -\pi(m)$, so $-i = \pi(m)$. J4 does two things. It sets $X[j] \leftarrow X[\pi(m)] = -g(\pi(m))$, and it sets $X[\pi(m)] \leftarrow m$. The new sets are $D' = D \cup \{m\}$ and $P' = P \setminus \{\pi(m)\}$, and $g'$ is $g$ with $\pi(m)$ spliced out: $g'(j) = g(\pi(m))$ and $g'(k) = g(k)$ for all other $k \in P'$. So $X[j] = -g'(j)$, the entries $X[k]$ of the other names of $P'$ are unchanged and equal to $-g'(k)$, and $X[\pi(m)] = m$ gives the new case $v = m$ of the first part. The case $j = \pi(m)$ (the chain ends at the name that is removed) is covered by the order of the two stores: the first store changes nothing and the second sets $X[\pi(m)] = m$. After the iteration for $m = 1$, $D$ is the full set, $P$ is empty, and $X[\pi(v)] = v$ for all $v$, which says $X = \pi^{-}$. $\square$

*Termination.* The chain of J3 stops after at most $n$ steps, as shown above. The loop on $m$ has $n$ iterations.

*Cost.* The loop of J3 has $t_m$ runs for the name $m$, and the total $A = \sum_m t_m$ is the unknown. The rest of the work is a constant for each name. Program J has the exact time, and the average of $A$ is derived below.

**Program C1.1.3.3.28 (MIX program for Algorithm J, TAOCP Program 1.3.3J).** The first loop negates the $n$ entries with a store of the sign field only. The second loop is the main loop on $m$ (in rI1). The chain loop of J3 has three instructions: a negation of the pointer, a load of the next entry with the sign reversed, and a test of the sign. The final part of the body of the main loop has three transfers (load, store, store) and the loop control.

Node: Program 1.3.3J · Lean: not yet stated

*The groups and the time.* The setup and the negation loop take $4n + 1$ units. The main loop has one setup ($1u$, once), a head ($1u$ for each $m$), the chain loop ($4u$ for each run, $A$ runs in all), a body of load, store, store ($6u$ for each $m$) and a loop control ($2u$ for each $m$). So

$$T_J = (13n + 4A + 2)u.$$

*Example.* For $\pi = [4, 7, 3, 1, 2, 5, 6]$, $n = 7$ and $A = 14$, so $T_J = 91 + 56 + 2 = 149u$. A MIX simulator gave $149u$ before the halt. On the same 300 random permutations as for Program I, the array became the inverse and the time was exactly $13n + 4A + 2$, with $A$ counted by the simulator.

*Proof.* The negation loop takes $(1 + 4n)u$: $1u$ to set the index, and for each entry $4u$ for its three instructions (a store of the sign, $2u$, an increment and a jump, $1u$ each). The main loop adds $1 + n \cdot (1 + 6 + 2) + 4A$. The sum is $13n + 4A + 2$. $\square$

**Analysis C1.1.3.3.29 (the running time of Programs I and J, TAOCP exercise 1.3.3-14 and the text).** With $C$ the number of cycles, the time of Program I is $(14n + C + 2)u$, and the time of Program J is $(13n + 4A + 2)u$. For a random permutation, the average of $C$ is $H_n$, and the average of $A$ is $(n + 1)H_n - n$. So the average times are

$$14n + H_n + 2 \qquad\text{and}\qquad 9n + 4(n + 1)H_n + 2.$$

Node: 1.3.3-anal-progIJ · Lean: not yet stated

*Explanation.* Program I runs in time that is linear in $n$ on average (and in the worst case, as $C \le n$). Program J has a term in $n \ln n$, because the chain of the name $m$ has average length about $n/m$, and the sum of $n/m$ is $n H_n$. Program J has the shorter loop body, but the chains are costly for large $n$.

*Example.* The average times for several $n$ are:

| $n$ | Program I | Program J | J / I |
|---|---|---|---|
| 10 | 144.93 | 220.87 | 1.52 |
| 100 | 1407.19 | 2997.70 | 2.13 |
| 1000 | 14009.49 | 38973.83 | 2.78 |
| 10000 | 140011.79 | 481545.39 | 3.44 |

For $n = 4$ the exact average of $A$ is $77/12$, found by running Algorithm J on all $24$ permutations. The formula gives $5 H_4 - 4 = 5 \cdot 25/12 - 4 = 77/12$. The exact averages for $n = 1, \ldots, 7$ from the complete enumeration are $1, 5/2, 13/3, 77/12, 87/10, 223/20, 481/35$, and they equal $(n + 1)H_n - n$.

*Proof.* The count for Program I is proved above, and the mean of $C$ is $H_n$ by eq. (21) below. For $A$: the name $m$ costs $t_m$ runs of J3, and $t_m = \min\{t \ge 1 : \psi^t(m) \le m\}$ (the chain stops at the first $j = \psi^{t-1}(m)$ with $\psi(j) \le m$, because $\psi(j) \in D$ means $\psi(j) > m$). For a uniform random $\pi$, $\psi$ is uniform. The event $t_m > r$ means that $\psi(m), \psi^2(m), \ldots, \psi^r(m)$ all exceed $m$. These values are distinct (a repeat would need $\psi^s(m) = m$, which is not greater than $m$), and they are $r$ names among the $n - m$ names above $m$. The number of such $\psi$ is $(n - m)^{\underline r}(n - r)!$: choose the ordered values, then complete the partial injection. So $P(t_m > r) = (n - m)^{\underline r}/n^{\underline r}$, which equals $\binom{n-m}{r}/\binom{n}{r}$. Put $q = n - m$. Then
$$E[t_m] = \sum_{r \ge 0} P(t_m > r) = \sum_{r=0}^{q} \frac{\binom{q}{r}}{\binom{n}{r}}.$$
Use $\binom{q}{r}\binom{n}{q} = \binom{n}{r}\binom{n-r}{q-r}$ (both sides equal $n!/(r!\,(q-r)!\,(n-q)!)$). The sum becomes $\binom{n}{q}^{-1}\sum_{r=0}^{q}\binom{n-r}{q-r}$. With $s = q - r$ the sum is $\sum_{s=0}^{q}\binom{n-q+s}{s} = \binom{n+1}{q}$ (parallel summation, eq. 1.2.6(10)). So $E[t_m] = \binom{n+1}{q}/\binom{n}{q} = (n+1)/(n+1-q) = (n+1)/(m+1)$. Then $E[A] = (n+1)\sum_{m=1}^{n} 1/(m+1) = (n+1)(H_{n+1} - 1) = (n+1)H_n - n$. Insert in $T_J$: $13n + 4(n+1)H_n - 4n + 2 = 9n + 4(n+1)H_n + 2$. $\square$

**Definition C1.1.3.3.30 (canonical cycle form, TAOCP eq. 1.3.3(20)).** The canonical cycle form of a permutation lists all cycles, the singletons included. Inside each cycle, the smallest name is written first. The cycles are written in decreasing order of their first names. Write a permutation of $\{1, \ldots, n\}$ in this form and delete the parentheses. The result is a linear arrangement of $\{1, \ldots, n\}$, and the map from permutations in cycle form to arrangements is a bijection. The cycles of the permutation correspond to the left-to-right minima of the arrangement.

Node: 1.3.3-(20) · Lean: not yet stated

*Explanation.* A left-to-right minimum of an arrangement is an entry that is smaller than all entries before it (the first entry is always one). In a canonical form the first name of each cycle is smaller than all names of the earlier cycles and of its own cycle, so it is a left-to-right minimum. The other names of a cycle are larger than the first name of their own cycle, and that name stands before them, so they are not minima. To go back, put a "(" before each left-to-right minimum and a ")" before each "(" except the first, and at the end.

*Example.* Take $(6\,2\,5)(3)(1\,7\,4)$. Rotate each cycle so that the smallest name comes first: $(2\,5\,6)(3)(1\,7\,4)$. Sort the cycles by decreasing first name ($3, 2, 1$): $(3)(2\,5\,6)(1\,7\,4)$. Delete the parentheses: $3\,2\,5\,6\,1\,7\,4$. The left-to-right minima of this arrangement are $3, 2, 1$: three cycles. To go back from $3\,2\,5\,6\,1\,7\,4$, put "(" before $3$, $2$ and $1$ and get $(3)(2\,5\,6)(1\,7\,4)$. A second example reads an arrangement as a permutation again: the arrangement $4\,6\,7\,2\,1\,3\,5$ has minima $4, 2, 1$, so it comes from $(4\,6\,7)(2)(1\,3\,5)$. As a permutation of $\{1, \ldots, 7\}$ ($X[1] = 4$, $X[2] = 6$, and so on) it has the cycle form $(1\,4\,2\,6\,3\,7\,5)$.

*Proof.* Let $\pi$ be written in canonical form. Take the first name $f$ of a cycle. Every name before it belongs to an earlier cycle. In an earlier cycle with first name $f'$, the name $f'$ is the smallest of its cycle, and $f' > f$ by the order of the cycles, so every name of the earlier cycle exceeds $f$. Hence $f$ is a left-to-right minimum. A name $y$ that is not first in its cycle is larger than the first name of its cycle, which stands before it, so $y$ is not a minimum. Hence the minima are exactly the first names, and the cycles can be recovered by cutting before each minimum. Conversely, take any arrangement and cut it before each minimum. Inside a piece, the first name is the running minimum and all other names are larger than it, so the first name is the smallest of the piece. The first names of the pieces decrease from left to right because each is a new running minimum. So the pieces form a canonical cycle form. The two maps are inverse to each other, so the correspondence is a bijection between the $n!$ permutations and the $n!$ arrangements. $\square$

**Theorem C1.1.3.3.31 (the number of cycles of a random permutation, TAOCP eq. 1.3.3(21)).** The number of cycles of a permutation of $n$ names (singletons counted) has the minimum $1$, the maximum $n$, the mean $H_n$ and the variance $H_n - H_n^{(2)}$, where $H_n^{(2)} = \sum_{r \le n} r^{-2}$. The number of permutations with $k$ cycles is the Stirling number of the first kind $\left[{n \atop k}\right]$, and $\sum_k \left[{n \atop k}\right] z^k = z(z + 1)\cdots(z + n - 1)$.

Node: 1.3.3-(21) · Lean: not yet stated

*Explanation.* By the bijection of (20), the number of cycles is the number of left-to-right minima of a random arrangement. Section 1.2.10 has the same statistic for the right-to-left maxima. The answer is a sum of $n$ independent random variables: the $r$-th is $1$ with probability $1/r$ and $0$ otherwise. So the mean is $\sum 1/r$, and the variance is $\sum (1/r)(1 - 1/r)$. The number of cycles has no large spread: its deviation is about $\sqrt{\ln n}$.

*Example.* The counts by exhaustive enumeration are:

| $n$ | $k = 1$ | $2$ | $3$ | $4$ | $5$ | $6$ | mean | variance |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 3 | 1 | | | | $11/6$ | $17/36$ |
| 4 | 6 | 11 | 6 | 1 | | | $25/12$ | $95/144$ |
| 5 | 24 | 50 | 35 | 10 | 1 | | $137/60$ | $2951/3600$ |
| 6 | 120 | 274 | 225 | 85 | 15 | 1 | $49/20$ | $3451/3600$ |

For $n = 4$, $H_4 = 25/12$ and $H_4 - H_4^{(2)} = 25/12 - 205/144 = 95/144$. The total number of cycles of the 24 permutations of 4 names is $6 \cdot 1 + 11 \cdot 2 + 6 \cdot 3 + 1 \cdot 4 = 50 = 24 \cdot 25/12$, which equals $n!H_n$.

*Proof.* Let $c(n, k)$ be the number of arrangements of $\{1, \ldots, n\}$ with $k$ left-to-right minima. Build an arrangement of $n$ names from one of $n - 1$ names by putting the name $n$ in one of the $n$ places. The name $n$ is a minimum only at the front, because it exceeds every other name. A name that is not $n$ keeps its status (it is a minimum or not) when $n$ is inserted, because $n$ is larger than all names and does not change any running minimum. So the front insertion gives $k + 1$ minima from $k$, and each of the other $n - 1$ insertions keeps $k$. Hence $c(n, k) = c(n - 1, k - 1) + (n - 1)c(n - 1, k)$, with $c(1, 1) = 1$. By the bijection of (20) the number of permutations with $k$ cycles obeys the same recurrence, which is the recurrence of the Stirling numbers of the first kind. For the generating function $g_n(z) = \sum_k c(n, k)z^k$ the recurrence says $g_n = (z + n - 1)g_{n-1}$ and $g_1 = z$, so $g_n(z) = z(z + 1)\cdots(z + n - 1)$. Dividing by $n!$, the probability generating function is $\prod_{r=1}^{n} \frac{z + r - 1}{r}$. The factor $\frac{r - 1}{r} + \frac{1}{r}z$ is the generating function of a variable that is $1$ with probability $1/r$ and $0$ otherwise. The mean of such a variable is $1/r$ and its variance is $\frac{1}{r}\left(1 - \frac{1}{r}\right)$. The product of generating functions is the generating function of the sum of independent variables, and means and variances add. So the mean is $\sum_{r \le n} 1/r = H_n$ and the variance is $\sum_{r \le n}(1/r - 1/r^2) = H_n - H_n^{(2)}$. The minimum is $1$ (the arrangement $1\,2 \ldots n$ has the one minimum $1$, and every arrangement has at least the first entry as a minimum) and the maximum is $n$ (the arrangement $n \ldots 2\,1$). $\square$

**Definition C1.1.3.3.32 (permutations with exactly $k$ fixed names, TAOCP eq. 1.3.3(22)).** For $0 \le k \le n$, the symbol $P_{nk}$ counts the permutations of $n$ names with exactly $k$ singleton cycles, that is, $k$ fixed names. The number $P_{m0}$ is the number of derangements of $m$ names. Then

$$P_{nk} = \binom{n}{k} P_{n-k,0}.$$

Node: 1.3.3-(22) · Lean: not yet stated

*Explanation.* A permutation with exactly $k$ fixed names is made in two steps. Choose the $k$ names that stay fixed. Then permute the other $n - k$ names with no fixed name.

*Example.* The counts $P_{nk}$ for $k = 0, \ldots, n$ are (by exhaustive enumeration) $n = 5$: $44, 45, 20, 10, 0, 1$; $n = 6$: $265, 264, 135, 40, 15, 0, 1$. Check $P_{51} = \binom{5}{1}P_{40} = 5 \cdot 9 = 45$ and $P_{62} = \binom{6}{2}P_{40} = 15 \cdot 9 = 135$.

*Proof.* A permutation with exactly the fixed set $K$ ($|K| = k$) is the identity on $K$ and a permutation with no fixed name on the rest. The map that restricts the permutation to the rest is a bijection from the permutations with fixed set $K$ to the permutations of the $n - k$ other names with no fixed name. There are $\binom{n}{k}$ sets $K$ and each gives $P_{n-k,0}$ permutations. The sets $K$ are different, so the permutations that they give are different. $\square$

**Equation (the sum rule, TAOCP eq. 1.3.3(23)).** Every permutation has some number of fixed names, so

$$n! = P_{nn} + P_{n,n-1} + P_{n,n-2} + \cdots + P_{n0}.$$

Node: 1.3.3-(23) · Lean: not yet stated

*Explanation.* The $n!$ permutations are sorted by their number of fixed names. Note that $P_{n,n-1} = 0$ for $n \ge 1$, because $n - 1$ fixed names force the last name to be fixed too.

*Example.* For $n = 5$: $1 + 0 + 10 + 20 + 45 + 44 = 120$. For $n = 6$: $1 + 0 + 15 + 40 + 135 + 264 + 265 = 720$.

*Proof.* Each permutation has exactly one number $k$ of fixed names, so it is counted in exactly one $P_{nk}$. $\square$

**Equation (the derangement identity, TAOCP eq. 1.3.3(24)).** Put $D_m = P_{m0}$. Then for every $n \ge 0$,

$$n! = \sum_{m=0}^{n} \binom{n}{m} D_m = D_0 + nD_1 + \frac{n(n-1)}{2!}D_2 + \cdots + D_n.$$

Node: 1.3.3-(24) · Lean: not yet stated

*Explanation.* This is eq. (23) after the substitution of eq. (22): $P_{nk} = \binom{n}{k}D_{n-k}$, and $\binom{n}{k} = \binom{n}{n-k}$. Written with falling powers, $n! = \sum_m n^{\underline m}D_m/m!$.

*Example.* With $D_0, \ldots, D_5 = 1, 0, 1, 2, 9, 44$: for $n = 5$, $1 + 5 \cdot 0 + 10 \cdot 1 + 10 \cdot 2 + 5 \cdot 9 + 44 = 1 + 0 + 10 + 20 + 45 + 44 = 120$.

*Proof.* In (23), put $m = n - k$ and use $P_{n,n-m} = \binom{n}{n-m}D_m = \binom{n}{m}D_m$. $\square$

**Equation (the number of derangements, TAOCP eq. 1.3.3(25)).** For every $m \ge 0$,

$$\frac{D_m}{m!} = 1 - \frac{1}{1!} + \frac{1}{2!} - \cdots + \frac{(-1)^m}{m!}.$$

Node: 1.3.3-(25) · Lean: not yet stated

*Explanation.* The probability that a random permutation of $m$ names has no fixed name is a partial sum of the series for $e^{-1}$. It converges to $1/e \approx 0.3679$ very fast: the error after $m$ terms is less than $1/(m+1)!$.

*Example.* $D_m$ for $m = 0, \ldots, 9$ is $1, 0, 1, 2, 9, 44, 265, 1854, 14833, 133496$. Check: $9!(1 - 1 + 1/2 - 1/6 + 1/24 - 1/120 + 1/720 - 1/5040 + 1/40320 - 1/362880) = 362880 - 362880 + 181440 - 60480 + 15120 - 3024 + 504 - 72 + 9 - 1 = 133496$.

*Proof.* Identity (24) determines the numbers $D_n$ one after the other: the term $m = n$ is $D_n$ and the other terms involve only $D_m$ with $m < n$. So there is at most one sequence that satisfies (24) for all $n$, and it is enough to check that $d_m = m!\sum_{l \le m}(-1)^l/l!$ satisfies it. Compute $\sum_{m=0}^{n}\binom{n}{m}d_m = n!\sum_{m=0}^{n}\frac{1}{(n-m)!}\sum_{l=0}^{m}\frac{(-1)^l}{l!}$, because $\binom{n}{m}m! = n!/(n-m)!$. Put $s = n - m$. The double sum runs over pairs $(s, l)$ with $s + l \le n$ and has the terms $\frac{(-1)^l}{s!\,l!}$. Group by $t = s + l$: $\frac{1}{s!\,l!} = \frac{1}{t!}\binom{t}{l}$. So the sum is $\sum_{t=0}^{n}\frac{1}{t!}\sum_{l=0}^{t}(-1)^l\binom{t}{l}$. The inner sum is $(1 - 1)^t$, which is $1$ for $t = 0$ and $0$ for $t \ge 1$. So the double sum is $1$ and the whole is $n!$. Hence $d_m = D_m$. $\square$

**Equation (the distribution of the fixed names, TAOCP eq. 1.3.3(26)).** The probability that a random permutation of $n$ names has exactly $k$ fixed names is

$$p_{nk} = \frac{P_{nk}}{n!} = \frac{1}{k!}\left(1 - \frac{1}{1!} + \cdots + \frac{(-1)^{n-k}}{(n-k)!}\right).$$

Node: 1.3.3-(26) · Lean: not yet stated

*Explanation.* For fixed $k$ and large $n$, $p_{nk} \to e^{-1}/k!$, the Poisson distribution with mean $1$.

*Example.* For $n = 5$: $p_{50} = 44/120 = 11/30$, $p_{51} = 45/120 = 3/8$, $p_{52} = 20/120 = 1/6$, $p_{53} = 10/120 = 1/12$, $p_{54} = 0$, $p_{55} = 1/120$. The formula gives for $k = 1$: $1 - 1 + 1/2 - 1/6 + 1/24 = 3/8$, and for $k = 2$: $\frac{1}{2}(1 - 1 + 1/2 - 1/6) = 1/6$.

*Proof.* By (22), $p_{nk} = \binom{n}{k}D_{n-k}/n! = \frac{1}{k!}\frac{D_{n-k}}{(n-k)!}$, and by (25) the last fraction is the partial sum. $\square$

**Equation (the generating function of the fixed names, TAOCP eq. 1.3.3(27)).** The generating function $G_n(z) = \sum_k p_{nk}z^k$ is

$$G_n(z) = \sum_{j=0}^{n}\frac{(z - 1)^j}{j!}.$$

Node: 1.3.3-(27) · Lean: not yet stated

*Explanation.* The sum is the start of the series of $e^{z-1}$, which is the generating function of the Poisson distribution with mean $1$.

*Example.* $G_2(z) = 1 + (z - 1) + (z - 1)^2/2 = \frac{1}{2} + \frac{z^2}{2}$. This says that of the two permutations of two names, one has no fixed name (probability $1/2$) and one has two (probability $1/2$), which is right. $G_3(z) = G_2(z) + (z - 1)^3/6 = \frac{1}{3} + \frac{z}{2} + \frac{z^3}{6}$, so $p_{30} = 1/3$, $p_{31} = 1/2$, $p_{32} = 0$, $p_{33} = 1/6$ (the counts $2, 3, 0, 1$ of 6).

*Proof.* Expand $(z - 1)^j/j! = \sum_{k \le j}\frac{z^k}{k!}\frac{(-1)^{j-k}}{(j-k)!}$ (the binomial theorem and $\binom{j}{k}/j! = 1/(k!(j-k)!)$). Sum over $j \le n$. The coefficient of $z^k$ is $\frac{1}{k!}\sum_{j=k}^{n}\frac{(-1)^{j-k}}{(j-k)!}$. With $l = j - k$ it is $\frac{1}{k!}\sum_{l=0}^{n-k}\frac{(-1)^l}{l!}$, which is $p_{nk}$ by (26). $\square$

**Equation (the statistics of the fixed names, TAOCP eq. 1.3.3(28)).** For $n \ge 2$, the number of fixed names has the minimum $0$, the mean $1$, the maximum $n$ and the variance $1$ (deviation $1$). For $n = 1$ the mean is $1$ and the variance is $0$.

Node: 1.3.3-(28) · Lean: not yet stated

*Explanation.* The mean and the variance do not depend on $n$ for $n \ge 2$. A random permutation has one fixed name on average, whatever its size.

*Example.* For $n = 5$: the counts are $44, 45, 20, 10, 0, 1$ for $k = 0, \ldots, 5$. The mean is $(45 + 40 + 30 + 0 + 5)/120 = 1$. The second moment is $(45 + 80 + 90 + 0 + 25)/120 = 2$, so the variance is $2 - 1 = 1$. For $n = 6$ the same computation from the counts of eq. (22) gives mean $1$ and variance $1$.

*Proof.* From (27), $G_n'(z) = \sum_{j=1}^{n}\frac{(z-1)^{j-1}}{(j-1)!} = G_{n-1}(z)$. The generating function of a probability distribution has $G(1) = 1$, $G'(1) = $ the mean and $G''(1) = E[K(K-1)]$. Hence $G_n(1) = 1$, the mean is $G_n'(1) = G_{n-1}(1) = 1$ for $n \ge 1$, and $G_n''(1) = G_{n-1}'(1) = G_{n-2}(1) = 1$ for $n \ge 2$. So $E[K^2] = G_n''(1) + G_n'(1) = 2$ and the variance is $2 - 1 = 1$. For $n = 1$, $G_1''(1) = G_0'(1) = 0$, since $G_0 = 1$, so $E[K^2] = 1$ and the variance is $0$. The minimum is $0$ for $n \ge 2$, because $D_n > 0$ (by (25), $D_n/n! > 0$, as the partial sums of the alternating series with decreasing terms are positive for $n \ge 2$; the example $(1\,2 \ldots n)$ is a derangement). The maximum is $n$ (the identity). $\square$

**Theorem C1.1.3.3.33 (the principle of inclusion and exclusion, TAOCP eq. 1.3.3(29)).** Let $S_1, \ldots, S_M$ be subsets of a set of $N$ elements. The number of elements that lie in none of the sets is

$$N - \sum_{j}|S_j| + \sum_{j<k}|S_j \cap S_k| - \sum_{i<j<k}|S_i \cap S_j \cap S_k| + \cdots + (-1)^M|S_1 \cap \cdots \cap S_M|.$$

Node: 1.3.3-(29) · Lean: not yet stated

*Explanation.* The first sum removes the elements in a set, but it removes twice the elements that lie in two sets. The second sum puts these back, and so on. Each term of the series adds or removes the elements that lie in a given number of sets.

*Example.* Count the permutations of $\{1, 2, 3\}$ with no fixed name. Let $S_j$ be the set of permutations that fix $j$. Then $N = 6$, $|S_j| = 2$ (three sets), $|S_j \cap S_k| = 1$ (three pairs), $|S_1 \cap S_2 \cap S_3| = 1$. The count is $6 - 3 \cdot 2 + 3 \cdot 1 - 1 = 2$, the two derangements $(1\,2\,3)$ and $(1\,3\,2)$. In general, $|S_{j_1} \cap \cdots \cap S_{j_k}| = (n - k)!$ and there are $\binom{n}{k}$ choices, so the number of derangements is $\sum_k(-1)^k\binom{n}{k}(n - k)! = n!\sum_k(-1)^k/k!$, in agreement with (25).

*Proof.* Take an element $x$ that lies in exactly $r$ of the sets. It is counted once in $N$. It is counted $\binom{r}{k}$ times in the sum of the intersections of $k$ sets, because it lies in exactly the intersections of $k$ sets chosen among its $r$ sets. So the total contribution of $x$ is $\sum_{k=0}^{r}(-1)^k\binom{r}{k} = (1 - 1)^r$, which is $1$ for $r = 0$ and $0$ for $r \ge 1$. So the sum counts the elements with $r = 0$ once, and no other element. $\square$

### The exercises

The table has the exercises of Section 1.3.3. The kind is the class of spec 06.3 that C1 proposes, and the indexer of S0 fixes it in the map.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.3.3-1 | 2 |  | K3 | not yet stated | X1, 1.3.3-1 |
| 1.3.3-2 | 10 |  | K5 | not yet stated | X1, 1.3.3-2 |
| 1.3.3-3 | 3 |  | K3 | not yet stated | X1, 1.3.3-3 |
| 1.3.3-4 | 10 |  | K3 | not yet stated | X1, 1.3.3-4 |
| 1.3.3-5 | 10 | ▶ M | K3 | not yet stated | X1, 1.3.3-5 |
| 1.3.3-6 | 28 | M | K7 | not yet stated | X1, 1.3.3-6 |
| 1.3.3-7 | 10 |  | K3 | not yet stated | X1, 1.3.3-7 |
| 1.3.3-8 | 23 | ▶ | K2 | not yet stated | X1, 1.3.3-8 |
| 1.3.3-9 | 10 |  | K2 | not yet stated | X1, 1.3.3-9 |
| 1.3.3-10 | 28 | ▶ M | K7 | not yet stated | X1, 1.3.3-10 |
| 1.3.3-11 | 15 |  | K5 | not yet stated | X1, 1.3.3-11 |
| 1.3.3-12 | 27 | M | K5 | not yet stated | X1, 1.3.3-12 |
| 1.3.3-13 | 24 | ▶ M | K1 | not yet stated | X1, 1.3.3-13 |
| 1.3.3-14 | 34 | ▶ M | K7 | not yet stated | X1, 1.3.3-14 |
| 1.3.3-15 | 12 | M | K3 | not yet stated | X1, 1.3.3-15 |
| 1.3.3-16 | 15 | M | K3 | not yet stated | X1, 1.3.3-16 |
| 1.3.3-17 | 24 | M | K1 | not yet stated | X1, 1.3.3-17 |
| 1.3.3-18 | 27 | ▶ M | K3 | not yet stated | X1, 1.3.3-18 |
| 1.3.3-19 | 21 | HM | K1 | not yet stated | X1, 1.3.3-19 |
| 1.3.3-20 | 20 | M | K3 | not yet stated | X1, 1.3.3-20 |
| 1.3.3-21 | 22 | M | K3 | not yet stated | X1, 1.3.3-21 |
| 1.3.3-22 | 34 | ▶ HM | K1 | not yet stated | X1, 1.3.3-22 |
| 1.3.3-23 | 42 | HM | K7 | not yet stated | X1, 1.3.3-23 |
| 1.3.3-24 | 41 | M | K7 | not yet stated | X1, 1.3.3-24 |
| 1.3.3-25 | 22 | M | K1 | not yet stated | X1, 1.3.3-25 |
| 1.3.3-26 | 24 | ▶ M | K3 | not yet stated | X1, 1.3.3-26 |
| 1.3.3-27 | 20 | M | K3 | not yet stated | X1, 1.3.3-27 |
| 1.3.3-28 | 21 | M | K3 | not yet stated | X1, 1.3.3-28 |
| 1.3.3-29 | 25 | M | K1 | not yet stated | X1, 1.3.3-29 |
| 1.3.3-30 | 24 | M | K3 | not yet stated | X1, 1.3.3-30 |
| 1.3.3-31 | 38 | HM | K1 | not yet stated | X1, 1.3.3-31 |
| 1.3.3-32 | 25 | M | K3 | not yet stated | X1, 1.3.3-32 |
| 1.3.3-33 | 33 | M | K1 | not yet stated | X1, 1.3.3-33 |
| 1.3.3-34 | 25 | ▶ M | K5 | not yet stated | X1, 1.3.3-34 |
| 1.3.3-35 | 30 | M | K5 | not yet stated | X1, 1.3.3-35 |
| 1.3.3-36 | 27 |  | K6 | not yet stated | X1, 1.3.3-36 |
| 1.3.3-37 | 26 | M | K1 | not yet stated | X1, 1.3.3-37 |

The order to do them: 1.3.3-1 to 5 first, to get used to cycle form and the product (exercise 2 does a rearrangement with exchanges instead of assignments). Exercises 1.3.3-6 and 7 train the cost analysis of Program A, and 1.3.3-10 does the same for Program B; the analysis of Program B above gives its formula. Exercises 1.3.3-8 and 9 compare Algorithms A and B: whether B can read from the left, and whether the two outputs agree exactly. Exercise 1.3.3-11 asks for the rule that inverts a permutation in cycle form, and 1.3.3-12 transposes a rectangular matrix in place. Exercise 1.3.3-13 is the proof of Algorithm J, which the chapter gives in full, 1.3.3-14 is the average of $A$, and 1.3.3-24 asks for its variance. Exercises 1.3.3-15 and 16 use the canonical form. Exercises 1.3.3-17 to 23 go further into the statistics of cycles and fixed names. Exercises 1.3.3-25 to 27 treat inclusion and exclusion. Exercises 1.3.3-28 to 31 study the Josephus permutation in cycle form, 1.3.3-32 and 33 build permutations from products of transpositions and of fixed sequences, 1.3.3-34 to 36 move blocks of data in place, and 1.3.3-37 is about even permutations.

### Lean

The Lean code of tamnd/taocp-lean at main has no declaration for the algorithms and programs of Section 1.3.3, so each Node line of this chapter says "not yet stated". Mathlib has the following objects.

- Permutations: `Equiv.Perm` with `Equiv.Perm.one_apply` and `Equiv.Perm.inv_def`. The theorem `Equiv.Perm.mul_apply` gives $(\sigma\tau)(x) = \sigma(\tau(x))$, so the product of Mathlib acts from right to left. The product of this chapter acts from left to right, so a Lean form of eq. 1.3.3(1) to (6) swaps the factors.
- Cycles: `Equiv.Perm.cycleType` records the cycles of length at least two, and `Equiv.Perm.cycleType_eq_zero` says that it is empty for the identity only. `Equiv.Perm.sum_cycleType` gives the sum of the lengths, `Equiv.Perm.cycleOf` the cycle through a point and `Equiv.Perm.SameCycle` the relation of lying in one cycle. `Equiv.Perm.card_fixedPoints` counts the fixed points.
- Derangements: `derangements`, `mem_derangements_iff_fixedPoints_eq_empty`, `numDerangements`, `numDerangements_add_two`, `numDerangements_succ`, `numDerangements_sum`, `card_derangements_eq_numDerangements` and `card_derangements_fin_eq_numDerangements`. They cover eq. 1.3.3(24) and (25).
- Stirling numbers: `Nat.stirlingFirst` and `Nat.stirlingFirst_succ_succ` in Mathlib, and `TAOCP.stirling1`, `TAOCP.stirling1_succ_succ` and `TAOCP.harmonicPow` in taocp-lean. Mathlib has no theorem that counts the permutations of $n$ points by their number of cycles, so eq. 1.3.3(21) has no Lean form yet.
- Inclusion and exclusion: `Finset.inclusion_exclusion_card_biUnion` and `Finset.inclusion_exclusion_card_inf_compl` for eq. 1.3.3(29), and `harmonic` for $H_n$.

### Notes and history

Cycle notation and the product of permutations are older than the machine algorithms of this section. The section uses them to show how a program can work on symbolic data with one pass or with a table. The two algorithms trade time for space: Algorithm A needs no table and runs in time proportional to the square of the input size in the worst case, and Algorithm B needs a table and runs faster.

The inverse in place has a long literature. The book credits Algorithm I to B.-C. Huang (1981) and Algorithm J to J. Boothroyd. The analysis of the chain length of Algorithm J gives $(n+1)H_n - n$, a case where a harmonic number appears from a simple expected value.

The numbers $\left[{n \atop k}\right]$ are named after J. Stirling, who studied them in the Methodus differentialis (1730). Inclusion and exclusion appears in the Doctrine of Chances of A. de Moivre (1718). The matching problem, which asks for the chance that a permutation has no fixed point, was studied by P. R. de Montmort a few years earlier.
