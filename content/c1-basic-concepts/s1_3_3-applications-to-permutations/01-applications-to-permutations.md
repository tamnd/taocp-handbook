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

A permutation can be seen as a table of images or as a set of closed chains, and the second picture is the useful one for a program: it is short, and it shows at a glance the lengths of the cycles, the fixed points and the order of the permutation. Section 1.3.3 teaches this picture through four MIX programs, each longer than anything in Section 1.3.2. Algorithm A multiplies a list of cycles the way a person does, scanning the whole input again for every step of every output cycle. Algorithm B does the same job in one scan from right to left, keeping the current permutation in a table. Algorithms I and J then replace a permutation of $\{1,\ldots,n\}$ by its inverse inside the array that holds it, I by marking cycles with minus signs and J by chaining positive entries. Each program is analysed by counting how often each group of its instructions runs. The last part of the section turns from programs to random permutations: the number of cycles is studied through the Stirling numbers of the first kind, and the number of fixed points through derangement numbers and the principle of inclusion and exclusion.

The section uses permutations from Section 1.2.5, binomial coefficients and Stirling numbers from Section 1.2.6, harmonic numbers from Section 1.2.7, the mean and deviation of a count from its generating function in Section 1.2.10, and MIX programs with frequency counts from Section 1.3.2. The analyses below go through the listings of the book group by group of instructions, under the letters that the book gives the frequencies, so keep the listings at hand while reading them.

### The ideas

A permutation of a finite set has two natural pictures. The first lists each object and its image. The second follows an object to its image, then to the image of that, and so on until the chain closes; since a permutation never sends two objects to the same place, each object lies on exactly one closed chain, so a permutation is the same thing as a set of disjoint cycles. Writing only the cycles of length two or more is shorter, and the lengths of the cycles describe the permutation up to renaming.

Products are read from left to right: $\pi_1\pi_2$ means that $\pi_1$ acts first. A list of cycles that are not disjoint, such as $(a\,b\,c\,d)(b\,e)(c\,f\,a)(d\,e\,f)$, is then a product, and finding its value means following each letter through the cycles from the left. The programs of the section take such a list as input and write the value as disjoint cycles, which is the form from which the order and the cycle lengths can be read.

The two ways to do this differ in what they remember. Algorithm A remembers only which symbols of the input it has already used. To find where a letter goes it reads the list from the left, carrying a current value that changes whenever a cycle contains it, and it repeats this scan for the image of the image, and so on until the output cycle closes. Algorithm B reads the list once from the right and keeps, for each name, its image under the part already read; one exchange of two values updates the table for each symbol of a cycle. The first program makes a full scan for every name and the second makes one scan in all, which is where the large difference in running time comes from.

The analysis of a MIX program is a puzzle about counts. Each group of instructions that always run together has a frequency, and the running time is a weighted sum of these frequencies. Kirchhoff's first law, that the control entering a group equals the control leaving it, ties many of the frequencies to each other. Others have a meaning in the data, such as the number of cycles in the input, and a few need an argument about what the program does, such as the total distance travelled by a pointer. Once all are expressed through a handful of data quantities, the time is a short formula.

Inverting a permutation means pointing every arrow backwards. If the array may not grow, each cycle must be rewired entry by entry, and the program needs a way to remember which entries are done. Algorithm I marks them with a minus sign and treats each cycle at its largest name. Algorithm J negates every entry first and then treats the names from $n$ down to $1$, using chains of positive entries as links; its work depends on the lengths of these chains, whose mean turns out to be a harmonic sum, so it grows like $n\ln n$, while Algorithm I does a fixed amount of work per entry.

For random permutations the useful observation is that the parentheses of a suitably ordered cycle form can be erased without losing anything. The cycles then become the left-to-right minima of a linear arrangement, and the number of cycles becomes a quantity that Section 1.2.10 has already studied. The number of fixed points is a different problem, and its generating function $\sum_{j\le n}(z-1)^j/j!$ has as its derivative the same sum with one term fewer. Hence the mean and the variance of the number of fixed points are both $1$ for every $n\ge2$.

### Definitions, results and proofs

The first definition fixes what a cycle form is and why every permutation has one.

**Definition C1.1.3.3.1 (permutation, two-line form, cycle form, TAOCP Section 1.3.3).** A permutation of a finite set $S$ is a bijection of $S$ to itself. The two-line form of a permutation $\pi$ writes the elements of $S$ in any order in the top row and, under each element $x$, the image $\pi(x)$. A cycle $(x_1\, x_2 \ldots x_k)$ with distinct elements is the permutation that maps $x_1 \mapsto x_2 \mapsto \cdots \mapsto x_k \mapsto x_1$ and fixes all other elements. The cycle form of $\pi$ is a list of cycles with pairwise disjoint sets of elements whose product is $\pi$. The list leaves out the cycles with one element (the fixed points), and the empty list is written $()$ and stands for the identity.

Node: 1.3.3-def-permutation · Lean: not yet stated

A permutation can be read as a rearrangement, where the object at place $x$ moves to place $\pi(x)$, or as a renaming, where the object called $x$ gets the new name $\pi(x)$. The two-line form does not depend on the order of its columns, so a permutation of $n$ objects has $n!$ two-line forms. A cycle with one element is the identity on every element, which is why the cycle form may omit it, and the symbol $()$ is needed only to write the identity at all. What remains to show is that a cycle form always exists and that it is unique up to the order of the cycles and the starting point of each.

Take the map $x \mapsto 4x \bmod 9$ on $S = \{0, 1, \ldots, 8\}$. The images of $0, 1, \ldots, 8$ are $0, 4, 8, 3, 7, 2, 6, 1, 5$, which are distinct, so the map is a permutation. Following $1$ gives $1 \to 4 \to 16 \bmod 9 = 7 \to 28 \bmod 9 = 1$, the cycle $(1\,4\,7)$, and following $2$ gives $2 \to 8 \to 32 \bmod 9 = 5 \to 20 \bmod 9 = 2$, the cycle $(2\,8\,5)$. The elements $0$, $3$ and $6$ are fixed, since $12 \bmod 9 = 3$ and $24 \bmod 9 = 6$. So the cycle form is $(1\,4\,7)(2\,8\,5)$, and no element is missed: two cycles of length $3$ and three fixed points use $3+3+3=9$ elements.

*Proof of the existence and the uniqueness of the cycle form.* The idea is to follow one element until the chain closes, and to see that injectivity forces it to close at its starting point. Let $x_1 \in S$ and put $x_{i+1} = \pi(x_i)$. Since $S$ is finite, some value repeats. Let $x_{k+1}$ be the first value that equals an earlier one, say $x_{k+1} = x_r$ with $r \le k$. If $r > 1$, then $x_k \ne x_{r-1}$ because $x_1,\ldots,x_k$ are distinct and $1\le r-1<k$, yet $\pi(x_{r-1}) = x_r = \pi(x_k)$, which contradicts the injectivity of $\pi$. So $r = 1$, and $(x_1 \ldots x_k)$ is a cycle that agrees with $\pi$ on its own elements. Call its set of elements the orbit of $x_1$. Two orbits are equal or disjoint: if they share an element, the chain through that element lies in both, and each chain contains the starting point of the other. Hence $S$ splits into disjoint orbits, and the product of the cycles of the orbits agrees with $\pi$ on every element. Dropping the orbits of size $1$ gives a cycle form. For uniqueness, take any cycle form of $\pi$. Because its cycles are disjoint, $\pi$ acts on each element of a cycle exactly as that cycle does, so the chain $x \mapsto \pi(x) \mapsto \cdots$ stays in the cycle that contains $x$, and the cycle lists the orbit of $x$ in order, starting at some element of it. Every element moved by $\pi$ must lie in some cycle, so the cycles of the form are the orbits of size at least $2$, each written from some starting element. The cycle form is thus unique up to the order of the cycles and the choice of the first element of each. $\square$

The next example gives a permutation of six letters that serves for the rest of the section.

**Example C1.1.3.3.2 (a permutation of six letters in two-line form, TAOCP eq. 1.3.3(1)).** The permutation $\rho$ of $\{a, b, c, d, e, f\}$ that sends $a \mapsto d$, $b \mapsto c$, $c \mapsto e$, $d \mapsto f$, $e \mapsto b$, $f \mapsto a$ has the two-line form

$$\rho = \begin{pmatrix} a & b & c & d & e & f \\ d & c & e & f & b & a \end{pmatrix}.$$

Node: 1.3.3-(1) · Lean: not yet stated

Each column has an object above and its image below. As a rearrangement, the object at place $a$ moves to place $d$ (first column); as a renaming, the name $a$ becomes the name $d$. The bottom row is a rearrangement of the top row, and this is what makes $\rho$ a permutation, since no two columns have the same image.

The order of the columns carries no information. Written with the columns reversed, the same permutation is

$$\begin{pmatrix} f & e & d & c & b & a \\ a & b & f & e & c & d \end{pmatrix},$$

and each column of this table is a column of the first. Altogether $\rho$ has $6! = 720$ two-line forms, one for each order of its six columns.

*Proof.* The bottom row $d, c, e, f, b, a$ lists the six letters, each once, so $\rho$ is a bijection and hence a permutation. A two-line form is a choice of an order for the columns; two different orders give different strings, and every order gives a valid form, so the number of forms is $6! = 720$. $\square$

The two-line form hides the structure that the cycle form shows.

**Example C1.1.3.3.3 (the same permutation in cycle form, TAOCP eq. 1.3.3(2)).** The permutation $\rho$ of eq. 1.3.3(1) is

$$(a\,d\,f)(b\,c\,e).$$

Node: 1.3.3-(2) · Lean: not yet stated

Start at $a$: $a \mapsto d \mapsto f \mapsto a$ closes the cycle $(a\,d\,f)$. The letter $b$ is not yet used, and $b \mapsto c \mapsto e \mapsto b$ closes $(b\,c\,e)$. All six letters have been used, so the list is complete, and it shows that $\rho$ has two cycles of length $3$ and no fixed point.

A fixed point leaves no trace in the cycle form. Let $\sigma$ send $a \mapsto d$, $d \mapsto a$, $b \mapsto b$, $c \mapsto e$, $e \mapsto f$, $f \mapsto c$. Its cycle form is $(a\,d)(c\,e\,f)$, and the letter $b$, being fixed, does not appear.

*Proof.* Apply the existence argument of the definition to $\rho$ with $x_1 = a$ and then with $x_1 = b$. It gives the orbits $\{a, d, f\}$ and $\{b, c, e\}$, and these are the cycles above. $\square$

A cycle form can be written in many ways, and the count of the ways is the first use of the uniqueness statement.

**Example C1.1.3.3.4 (other cycle forms of the same permutation, TAOCP eq. 1.3.3(3)).** The permutation $\rho$ of eq. 1.3.3(2) can also be written $(b\,c\,e)(a\,d\,f)$, $(d\,f\,a)(c\,e\,b)$ and $(f\,a\,d)(e\,b\,c)$. The string $(a\,f\,d)(b\,c\,e)$ is a different permutation. In all, $\rho$ has $18$ cycle forms without fixed points.

Node: 1.3.3-(3) · Lean: not yet stated

A cycle may start at any of its elements, and the cycles may come in any order, because disjoint cycles do not interact. A cycle may not be reversed: $(a\,f\,d)$ sends $a$ to $f$, while $\rho$ sends $a$ to $d$; the reversed cycle is the inverse of the original. The count $18$ is $2!\cdot3\cdot3$, two orders for the two cycles and three starting points for each. Cycles of different lengths contribute different factors: a permutation with one cycle of length $4$ and one of length $2$ has $2!\cdot4\cdot2=16$ cycle forms.

*Proof of the count.* Suppose that the cycle form of $\pi$ has $k$ cycles of lengths $\ell_1, \ldots, \ell_k$, all at least $2$. A way to write $\pi$ is an order of the $k$ cycles together with a starting element for each. By the uniqueness part of the definition every such choice gives a valid form, and different choices give different strings, since the elements are distinct and the strings differ either in the order of their first symbols or in the first symbol of some cycle. So the number of forms is $k!\,\ell_1\cdots\ell_k$. For $\rho$, $k = 2$ and $\ell_1 = \ell_2 = 3$, which gives $2\cdot3\cdot3 = 18$. $\square$

Permutations are meant to be composed, and the order of composition needs a convention.

**Definition C1.1.3.3.5 (the product of two permutations, TAOCP eq. 1.3.3(4)).** Let $\pi_1$ and $\pi_2$ be permutations of the same set $S$. The product $\pi_1\pi_2$ is the permutation that applies $\pi_1$ first and $\pi_2$ second:

$$(\pi_1\pi_2)(x) = \pi_2(\pi_1(x)) \qquad (x \in S).$$

Node: 1.3.3-(4) · Lean: not yet stated

The product is composition of maps, written in the order in which the maps act, so $\pi_1\pi_2$ is the function $\pi_2 \circ \pi_1$ of a calculus course. Many books on algebra use the opposite order, with the right factor first, so a formula taken from such a book needs its factors swapped to match this section. The product is associative, so a product of many factors needs no parentheses, but it is not commutative.

Take $\rho$ as above and $\tau = (a\,b\,c)$, which sends $a \mapsto b \mapsto c \mapsto a$ and fixes $d, e, f$. For $\rho\tau$, first $\rho$ and then $\tau$, the images are $a \mapsto d \mapsto d$, $b \mapsto c \mapsto a$, $c \mapsto e \mapsto e$, $d \mapsto f \mapsto f$, $e \mapsto b \mapsto c$, $f \mapsto a \mapsto b$, so

$$\rho\tau = \begin{pmatrix} a & b & c & d & e & f \\ d & a & e & f & c & b \end{pmatrix}.$$

For $\tau\rho$, first $\tau$ and then $\rho$, the images are $a \mapsto b \mapsto c$, $b \mapsto c \mapsto e$, $c \mapsto a \mapsto d$, $d \mapsto d \mapsto f$, $e \mapsto e \mapsto b$, $f \mapsto f \mapsto a$, so

$$\tau\rho = \begin{pmatrix} a & b & c & d & e & f \\ c & e & d & f & b & a \end{pmatrix}.$$

The two products differ already at $a$, which goes to $d$ in one and to $c$ in the other, so the order of the factors matters.

*Proof.* The product is a bijection of $S$ because a composition of bijections is a bijection. It is associative because for three permutations $((\pi_1\pi_2)\pi_3)(x) = \pi_3(\pi_2(\pi_1(x))) = (\pi_1(\pi_2\pi_3))(x)$. The identity map is a unit on both sides. The example exhibits two permutations with $\rho\tau \ne \tau\rho$, so the product is not commutative in general. $\square$

A cycle form is itself a product, so products of cycle forms need no new notation.

**Example C1.1.3.3.6 (a product of permutations in cycle form, TAOCP eq. 1.3.3(5)).** With $\rho = (a\,d\,f)(b\,c\,e)$, the product of $\rho$ and the permutation $(a\,b)(d\,e)$ is

$$(a\,d\,f)(b\,c\,e)(a\,b)(d\,e) = (a\,e)(b\,c\,d\,f).$$

Node: 1.3.3-(5) · Lean: not yet stated

The disjoint cycles $(a\,d\,f)$ and $(b\,c\,e)$ commute, and their product is $\rho$, so juxtaposing cycle forms is multiplication and no sign is needed. The list is no longer disjoint, since $a$ occurs in $(a\,d\,f)$ and in $(a\,b)$. The value is found by following each letter through the four factors from the left, as in the table, where each column applies one factor to the entries of the column before.

| Letter | after $(a\,d\,f)$ | after $(b\,c\,e)$ | after $(a\,b)$ | after $(d\,e)$ |
|---|---|---|---|---|
| $a$ | $d$ | $d$ | $d$ | $e$ |
| $b$ | $b$ | $c$ | $c$ | $c$ |
| $c$ | $c$ | $e$ | $e$ | $d$ |
| $d$ | $f$ | $f$ | $f$ | $f$ |
| $e$ | $e$ | $b$ | $a$ | $a$ |
| $f$ | $a$ | $a$ | $b$ | $b$ |

The last column is the product: $a \mapsto e$, $b \mapsto c$, $c \mapsto d$, $d \mapsto f$, $e \mapsto a$, $f \mapsto b$. Its cycles are $(a\,e)$ and $(b\,c\,d\,f)$.

*Proof.* By the definition of eq. 1.3.3(4) and induction on $r$, a product of $r$ factors sends $x$ to $\pi_r(\cdots\pi_2(\pi_1(x)))$, so each column of the table is the previous column with one more factor applied. A cycle $(x_1 \ldots x_k)$ sends $x_i \mapsto x_{i+1}$ for $i < k$ and $x_k \mapsto x_1$, and it fixes every letter outside. In row $e$, for instance, $(a\,d\,f)$ fixes $e$, $(b\,c\,e)$ sends $e$ to $b$, $(a\,b)$ sends $b$ to $a$, and $(d\,e)$ fixes $a$. The other rows are filled in the same way. The cycles of the last column are read off as in the proof of the existence of the cycle form: $a \to e \to a$ and $b \to c \to d \to f \to b$. $\square$

The programs of the section solve this problem for a formula in which the factors are arbitrary cycles.

**Example C1.1.3.3.7 (the product that the programs compute, TAOCP eq. 1.3.3(6)).** The input of Algorithms A and B is a formula, a list of cycles in which one letter may occur many times. For example, the formula

$$(a\,b\,c\,d)(b\,e)(c\,f\,a)(d\,e\,f)$$

has the value $(a\,f)(b\,d\,c\,e)$. The programs of this section take such a formula and produce the disjoint cycle form of its value.

Node: 1.3.3-(6) · Lean: not yet stated

By hand one follows one letter at a time through the factors and writes the answer cycle by cycle: find the image of the first unused letter, then the image of that image, and so on until the chain returns to the first letter. This needs only the rule of the product, but it reads the whole formula once for every step of every output cycle, and this is the method that Algorithm A turns into a program. The trail of each letter through the four factors is

| Letter | start | after $(a\,b\,c\,d)$ | after $(b\,e)$ | after $(c\,f\,a)$ | after $(d\,e\,f)$ |
|---|---|---|---|---|---|
| $a$ | $a$ | $b$ | $e$ | $e$ | $f$ |
| $b$ | $b$ | $c$ | $c$ | $f$ | $d$ |
| $c$ | $c$ | $d$ | $d$ | $d$ | $e$ |
| $d$ | $d$ | $a$ | $a$ | $c$ | $c$ |
| $e$ | $e$ | $e$ | $b$ | $b$ | $b$ |
| $f$ | $f$ | $f$ | $f$ | $a$ | $a$ |

so $a \mapsto f \mapsto a$, which is the cycle $(a\,f)$, and $b \mapsto d \mapsto c \mapsto e \mapsto b$, which is $(b\,d\,c\,e)$.

*Proof.* The table is computed with the rule of the product, as in the previous example. As a spot check, $a$ goes to $b$ in $(a\,b\,c\,d)$; $b$ goes to $e$ in $(b\,e)$; $e$ does not occur in $(c\,f\,a)$; and $e$ goes to $f$ in $(d\,e\,f)$. A permutation of six letters with $a \mapsto f \mapsto a$ and $b \mapsto d \mapsto c \mapsto e \mapsto b$ has the cycle form $(a\,f)(b\,d\,c\,e)$ by the definition of the cycle form. $\square$

### Algorithms and programs

The first program is the hand method made mechanical: it finds the cycles of the product one element at a time, and to find each element it rereads the whole formula.

**Algorithm C1.1.3.3.8 (multiplication of permutations in cycle form by repeated scans, TAOCP Algorithm 1.3.3A).** Input: a formula, that is a list of cycles over names, where a name may occur in several cycles and in one cycle at most once. Output: the cycle form of the product of the formula, with fixed points left out. The algorithm tags the symbols that it has used, and it writes the output cycles one at a time. For each output element it makes one pass from left to right over the whole formula.

Node: Algorithm 1.3.3A · Lean: not yet stated

To find the image of a name $x$ under the formula, carry a value $v$ that starts as $x$, and read the cycles from left to right. In each cycle that contains $v$, replace $v$ by the symbol that follows $v$ in the cycle, which is the first symbol of the cycle if $v$ is the last. At the end $v$ is the image of $x$. The algorithm does this for the elements of an output cycle one after the other, tags each symbol that a pass uses, and takes a symbol that no pass has used as the start of a new output cycle. The proof below shows why this finds every orbit exactly once.

In the steps, a closing copy is the symbol that replaces the closing parenthesis of a cycle; it has the name of the first symbol of the cycle, so that the symbol following the last name is found in the same way as every other.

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

Take the formula $\Phi = (a\,b\,c)(a\,b)(d\,e)$. After A1 the cells are, with $*$ for a closing copy, `( a b c a* ( a b a* ( d e d*`, thirteen cells in use. In the notation of eq. 1.3.3(19) below, $X = 1$, $Y = 13$, $M = 3$ and $N = 5$. The run is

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

Then A2 finds no untagged proper cell, since the proper cells are $a, b, c, a, b, d, e$ and all seven are tagged, and the answer is $(b\,c)(d\,e)$. The rule of the product confirms it: in cycle 1, $a \mapsto b$, then in cycle 2, $b \mapsto a$, and cycle 3 fixes $a$, so $a$ is fixed; for $b$, cycle 1 gives $c$ and the later cycles fix $c$, so $b \mapsto c$; for $c$, cycle 1 gives $a$, cycle 2 gives $b$, and cycle 3 fixes $b$, so $c \mapsto b$; only cycle 3 moves $d$ and $e$, so they are exchanged. The algorithm made five passes, one for each of the five names, and the fixed name $a$ shows that a one-name cycle is written and then deleted.

The correctness proof rests on the trail of a name, the sequence of cells that a pass uses when it carries $v$ from the left end. Three facts describe trails.

First, a pass applies the cycles one after the other to $v$. Within a cycle $(x_1\ldots x_k)$, a pass that carries a value outside the cycle matches nothing, and a pass that carries $x_i$ matches the cell of $x_i$, takes $v = x_{i+1}$ (or $x_1$ when $i = k$, read from the closing copy), and resumes after the cell that follows. That cell is $x_{i+1}$ itself, or the closing copy, so it is not matched again, and the later cells of the cycle have names different from $x_{i+1}$ because names in a cycle are distinct and the closing copy has the name $x_1$. Hence a closing copy is never matched, and when the pass reaches the cycle numbered $j$ the value is $\pi_{<j}(y)$, where $y$ is the starting name and $\pi_{<j}$ is the product of the cycles before $j$.

Second, every proper cell lies on the trail of exactly one name. The cell of the cycle $j$ with name $s$ is matched exactly when the value on arrival at the cycle $j$ equals $s$, that is, when $\pi_{<j}(y) = s$, so it lies on the trail of $y = \pi_{<j}^{-1}(s)$ and of no other name.

Third, the first cell of the formula with the name $s$, call it $q_1(s)$, lies on the trail of $s$ itself: the pass of $s$ keeps $v = s$ until it meets a cell with that name, and by definition $q_1(s)$ is the first.

With these facts the algorithm follows from an invariant. When A2 runs, the passes that have been made are the passes of the names written so far, these names form a union of whole orbits of the product, and the tagged cells are exactly the cells on the trails of these names. This is true at the first execution of A2, when nothing is tagged. Suppose it holds when A2 finds the leftmost untagged proper cell $q_0$, in the cycle $j$ with name $s$. By the second fact, $q_0$ lies on the trail of a name $y$ whose pass has not been made. Every cell of this trail to the left of $q_0$ would be untagged and to the left of $q_0$, which is impossible, so the trail has no cell before the cycle $j$. Then the value carried by $y$ has not changed before the cycle $j$, so $y = s$, and no earlier cell has the name $s$, so $q_0 = q_1(s)$. The pass that A2 and A3 make for $s$ starts at $q_0$ with $v$ set to the symbol that follows it, which is what a pass from the left end would do. By the first fact, the successive passes of A3 and A4 compute $\pi(s), \pi^2(s), \ldots$ and stop when $v$ returns to START, so the output cycle is the whole orbit of $s$, and the passes tag the trails of exactly its names. These trails are disjoint from the earlier ones by the second fact, so the invariant holds again, with the orbit of $s$ added. When A2 finds no untagged cell, every name of the formula has a tagged first cell $q_1$, which lies on its own trail, so its pass has been made and its orbit is written. An orbit of one name appears as $(\text{START})$ and A5 deletes it. Names that do not occur in the formula are fixed by the product and are correctly left out. $\square$

The algorithm stops because each execution of A2 tags at least one more cell, the formula has finitely many cells, and the loop of A3 and A4 closes after at most as many passes as the orbit has elements, since the orbit is finite.

For the cost, let $N$ be the number of distinct names, $U$ the number of output cycles counted with the one-name cycles, and $16X - 1$ the number of cells. There are $N$ passes, one for each output element including the fixed names, and $U + 1$ searches of A2. A pass reads every cell in the worst case, so the work is of order $N\cdot X$, and Program A below makes this exact.

The program for MIX works on the same table, with signs standing for tags.

**Program C1.1.3.3.9 (MIX program for Algorithm A, TAOCP Program 1.3.3A).** The program reads $X$ cards of 16 fields into a table of $16X$ cells, one MIX word for each field. A field holds a name of up to five characters, a parenthesis or blanks. The last cell holds an equals sign that ends the input. The program runs Algorithm A on the first $16X - 1$ cells, removes the cycles of one name, writes the answer into an output area and prints it.

Node: Program 1.3.3A · Lean: not yet stated

The registers have fixed jobs. Register I3 is the cell pointer and register I1 is the output pointer. Register X holds the value $v$, called CURRENT in the book, as a negative number, and register A holds the word "(" during the main work. The cell count $16X - 1$ is kept in a memory word. Tags are signs: after step A1 an untagged name cell holds its name as a positive number and a tagged cell holds it as a negative number, and the comparisons of a pass look only at bytes 1 to 5 of a cell, so a tagged cell still matches its name. The program has five parts.

1. Setup and tagging (step A1). A loop walks over all cells once. At a "(" cell it tags the parenthesis, steps to the first symbol of the cycle (skipping blank cells) and keeps that symbol, tagged, in register X. At a ")" cell it stores the kept symbol in its place, which makes the closing copy. Other cells pass unchanged.
2. The search of step A2. Register I3 is reset to the first cell, and a loop reads cells one at a time, looking for a cell that is untagged and not blank. If I3 reaches the end of the table, the program leaves the loop for the output.
3. The start of an output cycle. The program writes "(" and the first name, saves the name as START, and tags the cell. It then reads the symbol after it into register X, and the pass continues from there. This part runs once for each output cycle.
4. The pass (steps A3 and A4). A loop compares register X with the name in the current cell. A match tags the cell and loads the next cell into X, and the loop goes on two cells further; a mismatch moves on one cell. At the end of the table, X holds the new element. If X differs from START, the program writes it to the output, resets I3 to the first cell, and starts a new pass.
5. The closing (step A5). The program writes ")" and compares the word three places back in the output with "(". If they are equal the cycle has one name, and the program moves I1 back three places. Control then goes back to the search.

After the search ends, a short tail writes `()` if the output is empty, pads the output area with blanks, prints it and halts. When the answer fits on one printed line, the tail takes $57u$ before the halt, of which $45u$ is a block move of 22 words ($1 + 2\cdot22 = 45$). Each further printed line adds $5u$, and an empty answer adds $5u$ for the move of `()`. The time formulas below leave out this tail, and input and output as well.

Each part of the program has a frequency, named by a letter as in the book. The table gives each letter, the work of one run, and its time in $u$, counted with the standard MIX values: a load, a store or a comparison takes $2u$, a MOVE of $m$ words takes $(1 + 2m)u$, and the other instructions here take $1u$.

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

The one point of the program that needs care is the sign. The search of part 2 sees a cell as untagged when it is positive, and the tagging of A1 makes every "(" and every closing copy negative, so the search finds only name cells. The pass of part 4 ignores the sign, as step A3 requires. Each part therefore does one step of Algorithm A on the table, and by the correctness of that algorithm the output is the cycle form of the product. $\square$

Everything about the time of the program is in the frequencies, and the next block sums them.

**Analysis C1.1.3.3.10 (the time of Program A by its frequencies, TAOCP eq. 1.3.3(7)).** Leaving out input, output and the tail, Program A runs for

$$(7 + 5A + 6B + 7C + 2D + E + 3F + 4G + 8H + 6J + 3K + 4L + 3P + 4Q + 6R + 2S)u.$$

Node: 1.3.3-(7) · Lean: not yet stated

Formula (7) is a weighted sum of 15 unknown counts, and to use it they must be tied to the data: the number of cards, the number of cycles in the input, and so on. Equations (8) to (17) do this with two tools. Kirchhoff's first law says that control enters a part of the program as often as it leaves it, and a direct reading of a part says what it counts: a part that runs once for each "(" has the frequency of the number of cycles of the input. The constant 7 is the time of the five instructions that run once, $1u + 2u + 1u + 2u + 1u$.

For the formula $\Phi = (a\,b\,c)(a\,b)(d\,e)$, which fills 13 fields of one card, so $X = 1$, the table has $16X - 1 = 15$ cells, the last two blank, and one more cell with "=". Tracing Program A on this input, with the run of Algorithm A above as a guide, gives the frequencies

| $A$ | $B$ | $C$ | $D$ | $E$ | $F$ | $G$ | $H$ | $J$ | $K$ | $L$ | $P$ | $Q$ | $R$ | $S$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 3 | 12 | 3 | 4 | 31 | 28 | 3 | 7 | 52 | 55 | 5 | 2 | 3 | 1 |

and (7) gives $7 + 60 + 18 + 84 + 6 + 4 + 93 + 112 + 24 + 42 + 156 + 220 + 15 + 8 + 18 + 2 = 869$. So the program spends $869u$ before the tail and $926u$ before the halt, the difference $57u$ being the tail, and it prints `(BC)(DE)`, since the names on the cards are upper case letters. The search, $F$ and $G$, costs $205u$ and the passes, $K$ and $L$, cost $376u$, so two thirds of the time goes into rereading the table even for this small input.

*Proof.* Each letter counts the runs of a group of instructions that always run together, so the time of the group is its frequency times the time of one run. The sum over the 16 rows of the table, the first being the constant 7, is (7). $\square$

The first relations come from Kirchhoff's law.

**Analysis C1.1.3.3.11 (the relations of Kirchhoff's law, TAOCP eq. 1.3.3(8)).** The frequencies of Program A satisfy

$$A = C, \qquad E = R + 1, \qquad F = R + G, \qquad H = R, \qquad K = L - R, \qquad Q = P - R.$$

Node: 1.3.3-(8) · Lean: not yet stated

Each relation balances the flow of control into a part of the program against the flow out of it, and together they remove six of the fifteen unknowns of (7). In the run on $\Phi$ they read $A = 12 = C$, $E = 4 = 3 + 1$, $F = 31 = 3 + 28$, $H = 3 = R$, $K = 52 = 55 - 3$ and $Q = 2 = 5 - 3$.

*Proof.* Each relation says that control enters a part as often as it leaves it. The loop of A1 enters part $A$ at its head and leaves through part $C$ at its end, with no other exit, so $A = C$. The search is entered once after A1 and once after each closing, so $E = R + 1$. Each read $F$ of the search either finds an untagged name, which opens a cycle ($H$ times), or goes on to the step $G$, so $F = H + G$. Every cycle that opens is closed once, and only an open cycle is closed, so $H = R$ and $F = R + G$. In the pass, part $L$ is entered after each failed comparison and after each run of $J$. Of the $J$ runs, $H$ come from the start of a cycle and the other $J - H$ from a match, so there are $J - H$ matches and $K - (J - H)$ failures, and $L = K - J + H + J = K + H$, that is, $K = L - R$. A pass ends in $P$ and goes on either to $Q$ (a new element) or to $R$ (the closing), so $P = Q + R$. $\square$

The next relations come from counting cells, which Kirchhoff's law cannot see.

**Analysis C1.1.3.3.12 (the number of cells, TAOCP eq. 1.3.3(9)).** The loop of A1 steps over every cell of the table once, so

$$B + C = 16X - 1.$$

Node: 1.3.3-(9) · Lean: not yet stated

Each run of $C$ moves the cell pointer by one, and a "(" moves it by one more in $B$, to step over the first symbol of the cycle. The table has $16X - 1$ cells before the final equals sign, and in the run on $\Phi$ the count is $3 + 12 = 15 = 16\cdot1 - 1$.

*Proof.* In the loop of A1, the pointer I3 starts at $0$, and the loop stops when the pointer reaches the cell count $16X - 1$. The pointer grows only in $B$ and in $C$, by one each time, and $C$ compares it with the count after each step. Part $B$ never moves the pointer past the end, because the first symbol of a cycle lies before its ")". So the pointer moves $B + C$ cells in all, and this number is $16X - 1$. $\square$

**Analysis (the number of "(" cells, TAOCP eq. 1.3.3(10)).** $B$ is the number of "(" cells, which is $M$, the number of cycles of the input.

Node: 1.3.3-(10) · Lean: not yet stated

Part $B$ runs once for each opening parenthesis that the loop of A1 meets, and each cycle of the input has one opening parenthesis. The formula $\Phi$ has $M = 3$ cycles, and $B = 3$.

*Proof.* The test before $B$ is true for exactly the cells that hold "(". The loop of A1 meets every "(" cell, because $B$ steps over the cell after a "(", and that cell is a name. Every cycle of the input has one such cell, and no other cell has the word "(". $\square$

**Analysis (the number of ")" cells, TAOCP eq. 1.3.3(11)).** $D$ is the number of ")" cells, which is also $M$.

Node: 1.3.3-(11) · Lean: not yet stated

Part $D$ stores a closing copy in place of a ")", once for each cycle of the input, and in the run on $\Phi$, $D = 3 = M$.

*Proof.* The test before $D$ is true for exactly the cells that hold ")". The loop of A1 meets every such cell, and each cycle of the input ends with one ")". $\square$

**Analysis C1.1.3.3.13 (the two counts of parentheses are equal, TAOCP eq. 1.3.3(12)).** $B = D$.

Node: 1.3.3-(12) · Lean: not yet stated

This relation does not follow from Kirchhoff's law, which sees only the flow of control. It comes from the data, since each cycle has one "(" and one ")". In the run on $\Phi$, $B = 3 = D$.

*Proof.* Both sides equal $M$ by eqs. (10) and (11). $\square$

**Analysis C1.1.3.3.14 (the number of output cycles, TAOCP eq. 1.3.3(13)).** $H = U$, the number of cycles of the output, with the cycles of one name counted.

Node: 1.3.3-(13) · Lean: not yet stated

Part $H$ opens one output cycle each time it runs, and by eq. (8), $R = H$, so the closing part runs $U$ times as well. The product of $\Phi$ has the three cycles $(a)(b\,c)(d\,e)$, and $H = 3$.

*Proof.* The algorithm writes one cycle for each orbit of the product, the fixed names included, before it removes the cycles of one name. There are $U$ orbits, and each one is opened once. $\square$

**Analysis C1.1.3.3.15 (the number of tags in the passes, TAOCP eq. 1.3.3(14)).** $J = Y - 2M$, the number of name cells of the input.

Node: 1.3.3-(14) · Lean: not yet stated

The quantity $Y$ counts the nonblank fields of the input, the parentheses included. Each cycle has two parentheses, so the name cells number $Y - 2M$, and part $J$ tags one name cell each time it runs. For $\Phi$, $Y = 13$ and $M = 3$, so $J = 13 - 6 = 7$; indeed $\Phi$ has seven name cells ($a, b, c, a, b, d, e$), and the run had $J = 7$.

*Proof.* The nonblank cells are the name cells and the $M + M$ parentheses by eqs. (10) and (11), so there are $Y - 2M$ name cells. Part $J$ runs once at the start of each output cycle, to tag the first name, and once after each match of a pass. Every name cell lies on the trail of exactly one name, and it is tagged once, when the pass of that name meets it. A closing copy is never matched and a "(" never equals a name, so $J$ counts the name cells, each once. $\square$

**Analysis C1.1.3.3.16 (the number of distinct names, TAOCP eq. 1.3.3(15)).** $P = H + Q = N$, the number of distinct names of the input.

Node: 1.3.3-(15) · Lean: not yet stated

Each name is written to the output once, either as the first name of a cycle, counted in $H$, or as a later element, counted in $Q$, and a pass ends in $P$ after each such write. For $\Phi$, $P = 5 = 3 + 2 = N$.

*Proof.* Each name of the input lies in exactly one orbit of the product, so it is written once, the fixed names included. The $H$ starts write $H$ names and $Q$ writes the others, so $H + Q = N$. By eq. (8), $Q = P - R$ and $R = H$, so $P = H + Q = N$. $\square$

**Analysis C1.1.3.3.17 (the cycles of one name, TAOCP eq. 1.3.3(16)).** $S = V$, the number of cycles of one name in the output.

Node: 1.3.3-(16) · Lean: not yet stated

Part $S$ removes each cycle of one name from the output, once. For $\Phi$, $S = 1 = V$, because $a$ is fixed.

*Proof.* The test before $S$ compares the word three places before the output pointer with "(". After a ")" is written, this word is "(" exactly when the cycle just closed has one name. The test runs once for each closed cycle, and it is true for the $V$ cycles of one name. $\square$

The last relation is the one that gives the program its large term.

**Analysis C1.1.3.3.18 (the total number of steps of the pointer, TAOCP eq. 1.3.3(17)).** The cell pointer moves $(B + C)(P + 1)$ cells in the search and the passes:

$$G + J + L = (B + C)(P + 1).$$

Node: 1.3.3-(17) · Lean: not yet stated

After A1, the three parts $G$, $J$ and $L$ are the only places where the pointer I3 grows, each run adding one. Kirchhoff's law cannot give this relation, because it does not see where the pointer is, and the proof uses the meaning of the pointer. By eqs. (9) and (15), the right side is $(16X - 1)(N + 1)$. In the run on $\Phi$, $28 + 7 + 55 = 90 = 15\cdot6$.

*Proof.* The pointer is reset to the first cell in $E$ at each search and in $Q$ at each new pass, and between two resets it travels the whole table: both loops compare it with the cell count after each step and leave only at the end. A search that finds a name continues as a pass from the same place, and a match in a pass moves the pointer twice, once in $J$ and once in $L$. A match never carries the pointer past the end, because the last cell of each cycle is a closing copy, which a pass never matches. So each reset is followed by exactly $B + C$ unit steps. The number of resets is $E + Q = (R + 1) + (P - R) = P + 1$ by eq. (8), which gives $(B+C)(P+1)$. $\square$

Now the relations can be put into (7).

**Analysis C1.1.3.3.19 (the running time of Program A, TAOCP eq. 1.3.3(18)).** With the data quantities of eq. (19), the time of Program A, exclusive of input and output, is

$$\bigl(112NX + 304X - 2M - Y + 11U + 2V - 11\bigr)u.$$

Node: 1.3.3-(18) · Lean: not yet stated

The formula is linear in $X$, $M$, $Y$, $U$ and $V$ and has one term in the product $NX$. This term dominates when the number of names and the number of cards both grow, because the program makes a full pass over the table for each of the $N$ names, and the table has $16X - 1$ cells. For $\Phi$, with $X = 1$, $N = 5$, $M = 3$, $Y = 13$, $U = 3$ and $V = 1$, the formula gives $560 + 304 - 6 - 13 + 33 + 2 - 11 = 869$, the time found from the frequencies above. The formula is exact, not an estimate: in 150 random formulas of up to four cards, a trace of Program A takes exactly the time that it predicts.

*Proof.* The idea is to substitute the relations for the frequencies until only data quantities remain. Eqs. (8) to (16) give $A = C = 16X - 1 - M$, $B = D = M$, $H = R = U$, $E = U + 1$, $F = U + G$, $K = L - U$, $P = N$, $Q = N - U$, $S = V$ and $J = Y - 2M$. Putting them into (7) gives

$$7 + 12(16X - 1 - M) + 8M + (U + 1) + 3(U + G) + 4G + 8U + 6J + 3(L - U) + 4L + 3N + 4(N - U) + 6U + 2V.$$

The terms in $U$ add up to $U + 3U + 8U - 3U - 4U + 6U = 11U$, so the time is $8 + 12(16X - 1) - 4M + 11U + 2V + 7N + 7(G + L) + 6J$. By eq. (17), $G + L = (16X - 1)(N + 1) - J$, so $7(G + L) + 6J = 7(16X - 1)(N + 1) - J$, and $-J = -Y + 2M$. The time becomes

$$8 + 12(16X - 1) + 7(16X - 1)(N + 1) + 7N - 2M - Y + 11U + 2V.$$

Now $7(16X - 1)(N + 1) + 7N = 112NX + 112X - 7$ and $8 + 12(16X - 1) = 192X - 4$, and the sum is $112NX + 304X - 11 - 2M - Y + 11U + 2V$. $\square$

The formula uses six data quantities, which the book collects in one definition.

**Definition C1.1.3.3.20 (the data quantities, TAOCP eq. 1.3.3(19)).** For an input formula, $X$ is the number of cards, $Y$ is the number of nonblank fields (the final equals sign is not counted), $M$ is the number of cycles of the input, $N$ is the number of distinct names, $U$ is the number of cycles of the output with the cycles of one name counted, and $V$ is the number of cycles of one name in the output.

Node: 1.3.3-(19) · Lean: not yet stated

These six numbers carry all the dependence of the running time on the data. The first four describe the input, and the last two describe the answer; $U$ and $V$ are known only after the work, so a bound on the time uses $U \le N$ and $V \le U$.

A second example shows the formula on an input of two cards with no fixed name in its product. Take $(a\,b)(b\,c)(c\,d)(d\,e)$, which has 16 nonblank fields and, with the final equals sign, needs 17, so $X = 2$, $Y = 16$, $M = 4$ and $N = 5$. The first factor sends $a$ to $b$, the second sends $b$ to $c$, the third sends $c$ to $d$ and the fourth sends $d$ to $e$, and in the same way $e \mapsto d$, $d \mapsto c$, $c \mapsto b$ and $b \mapsto a$. The product is the single cycle $(a\,e\,d\,c\,b)$, so $U = 1$ and $V = 0$, and eq. (18) gives $1120 + 608 - 8 - 16 + 11 + 0 - 11 = 1704$, and the program prints `(AEDCB)`. The input is only three fields longer than $\Phi$, yet the time is about twice as large, because the second card doubles the table that each of the $N$ passes reads: the term $112NX$ alone grows from $560$ to $1120$.

*Proof.* The definition names counts. The bounds $U \le N$ and $V \le U$ hold because the orbits of the product partition the $N$ names and each cycle of one name is an orbit. $\square$

Algorithm A pays for its simplicity with a full reading of the formula for every output element. The second algorithm trades memory for time.

**Algorithm C1.1.3.3.21 (multiplication of permutations in cycle form with a table, TAOCP Algorithm 1.3.3B).** Input and output are those of Algorithm A. The algorithm reads the formula once from right to left. It keeps a list of the names that it has met, and for each name $j$ in the list a table entry $T[j]$. After the algorithm has read a suffix of the formula, $T[j]$ is the image of the name $j$ under the product of that suffix. A register $Z$ carries a value from one symbol to the next inside a cycle. When the whole formula has been read, $T$ is the product, and the algorithm writes its cycles.

Node: Algorithm 1.3.3B · Lean: not yet stated

Let $S$ be a suffix of the formula and let $(x_1\,x_2 \ldots x_k)$ be the cycle just before it. The product of the longer suffix is the cycle followed by $S$, so a name $x_i$ with $i < k$ goes to $x_{i+1}$ in the cycle and then to $T[x_{i+1}]$ in $S$, and $x_k$ goes to $x_1$ and then to $T[x_1]$. Names outside the cycle are unchanged. The new table is therefore $T'[x_i] = T[x_{i+1}]$ for $i < k$ and $T'[x_k] = T[x_1]$. Reading the cycle from the right makes this change with one register: read $x_k$, then $x_{k-1}$, down to $x_1$, and at each name put the old content of the register into the entry of the name and take the old entry into the register. The first entry changed, that of $x_k$, has no value to receive, so the algorithm leaves a hole there and fills it at the end with the value that the register holds after $x_1$.

In the steps, the list of names is $L$, with $L[1], L[2], \ldots$ in order of first arrival, and $s$ is the length of $L$. The symbol $0$ means "no value", since the values of $T$ are always at least $1$.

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

Take the formula $\Phi = (a\,b\,c)(a\,b)(d\,e)$ again. The algorithm reads from the right, and the list $L$ grows as $e, d, b, a, c$, so the names have the numbers $e = 1$, $d = 2$, $b = 3$, $a = 4$, $c = 5$. The rows show $Z$ and $T[1..5]$ after each symbol, where a `0` is a hole and a missing entry is a name not yet in the list.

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

The rows of the last cycle $(a\,b\,c)$ show the mechanism. After `)`, the register is $Z = 0$. The name $c$ has the number $5$ and is new, so $T[5] = 5$; the swap gives $Z = 5$ and $T[5] = 0$, and the hole is $5$. The name $b$ has the number $3$ and $T[3] = 4$, because before this row $T[3]$ held the image of $b$ under the suffix $(a\,b)(d\,e)$, which is $a$, number $4$. The swap puts $Z = 5$ into $T[3]$ and takes $4$ into $Z$. The name $a$, number $4$, has $T[4] = 3$ before its swap, since $a \mapsto b$ under the suffix, and the swap puts $4$ into $T[4]$ and takes $3$ into $Z$. At `(`, $T[5] \leftarrow 3$. The final table is $T = [2, 1, 5, 4, 3]$. By the list $e, d, b, a, c$ its cycles are $1 \leftrightarrow 2$, that is $e \leftrightarrow d$, then $3 \to 5 \to 3$, that is $b \to c \to b$, and $4$ is fixed, which is $a$. The product is $(b\,c)(d\,e)$, the answer of Algorithm A. The output step starts from $m = 5$, the name $c$, and writes $(c\,b)$; it skips $m = 4$ (fixed) and $m = 3$ (marked), starts at $m = 2$ and writes $(d\,e)$, and skips $m = 1$. The written form is $(c\,b)(d\,e)$, which is the same permutation with a different starting point for the first cycle.

The proof of correctness is an invariant at the moments when the reading position stands between cycles: after a suffix $S$ made of whole cycles has been read, $T[j]$ is the image of $L[j]$ under the product of $S$ for every name $j$ in the list. At the start the suffix is empty and the list is empty. A name met for the first time does not occur in $S$, so its image under $S$ is itself, and B3 sets $T[s] = s$, which keeps the invariant for a new name. Now read a cycle $(x_1 \ldots x_k)$ from the right and let $T_0$ be the table before it. The symbols are met in the order $x_k, x_{k-1}, \ldots, x_1$. At $x_k$ the register holds $0$, so B4 sets $T[x_k] = 0$, takes $Z = T_0[x_k]$ and records the hole $x_k$. At $x_i$ with $i < k$, induction on $i$ from $k-1$ downwards shows that B4 finds $Z = T_0[x_{i+1}]$, stores it in $T[x_i]$, and takes $Z = T_0[x_i]$. At the "(", $Z = T_0[x_1]$ and B5 sets $T[x_k] = T_0[x_1]$. Hence the new table is $T'[x_i] = T_0[x_{i+1}]$ for $i < k$ and $T'[x_k] = T_0[x_1]$, which is the table of the longer suffix by the computation above, and the entries of names outside the cycle are not touched. The case $k = 1$ is consistent: $T[x_1] \leftarrow 0$, $Z \leftarrow T_0[x_1]$, and B5 sets $T[x_1] \leftarrow T_0[x_1]$, so nothing changes, as it should for a cycle of one name. At the end of the formula $T$ is the product of the whole formula, and B6 writes its cycles by the construction of the proof of the cycle form. $\square$

The algorithm stops because B2 reads one symbol each time and the formula is finite, B3 searches a finite list, and B6 marks at least one entry in each cycle that it writes.

Its cost is a constant for each symbol plus the search of B3. The search takes at most the length of the list, so the time is linear in the length of the formula when the names are small numbers and no search is needed, and at most that length times $N$ when the names must be looked up. Program B gives the exact count.

**Program C1.1.3.3.22 (MIX program for Algorithm B, TAOCP Program 1.3.3B).** The program takes the same card input as Program A. It reads the table of $16X - 1$ cells from the right end to the left end. A search of the list of names uses a sentinel at the head of the list so that the loop has only one test.

Node: Program 1.3.3B · Lean: not yet stated

Register I2 is the reading position, counting down. Register X is $Z$, the value carried in a cycle. Register I3 is $s$, the length of the list, and register I4 is the search index and, after the search, the number $j$ of the name. Register I1 is the hole. The list of names is the array `X` and the table is `T`. The program has five parts.

1. Fetch. The program decreases I2 and loads the cell. A blank cell is skipped, a ")" resets register X to $0$, and a "(" stores the register in the hole.
2. Search. For a name, the program stores it at the head of the list, as the sentinel, and loops down the list from the top until the name matches. A match at the head means that the name is new.
3. Insert. A new name gets the next number, and its table entry is set to the number itself.
4. Rotate. The program loads the old table entry, stores register X in its place, and moves the old entry into register X; a rotation of rA and rX by five bytes does this swap in one instruction. If the old value of X was $0$, the program remembers the number as the hole.
5. Write. After the last cell, a loop on $m$ from $s$ down to $1$ writes the cycles by following $T$, and marks the written names in the list by changing their sign.

As in Program A, the instructions are grouped by equal frequency. Let $W = 16X - 1$, let $E = Y - 2M$ be the number of name cells in the input, and let $F$ be the number of steps of the search loop. The table gives each group, the time of one run in $u$ and the frequency.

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

On $\Phi = (a\,b\,c)(a\,b)(d\,e)$ the quantities are $X = 1$, $W = 15$, $Y = 13$, $M = 3$, $N = 5$, $U = 3$ and $V = 1$, and the search made $F = 20$ steps. The program writes `(CB)(DE)`. The table gives $2 + 4 + 60 + 39 + 30 + 21 + 80 + 7 + 30 + 49 + 6 + 6 + 5 + 2 + 15 + 9 + 12 + 40 + 10 = 427$, so the program takes $427u$ up to the end of the output loop and $485u$ up to and including the halt, since the output tail is the one of Program A, $57u$ and then the halt.

The sentinel is what makes the search loop safe: the name is stored at the head of the list before the loop, so the loop ends at the latest at the head, and a match at the head means "not found". The register operations do what the steps say, with the one instruction that swaps rA and rX. The output loop visits $m = s, s - 1, \ldots, 1$; it skips a name whose mark is set and a fixed name, for which $T[m] = m$; and for any other name it writes the whole cycle that follows $m$ and marks each of its names, so every cycle is written once. By the correctness of Algorithm B, the output is the cycle form of the product. $\square$

The frequency table is all that the time of Program B needs.

**Analysis C1.1.3.3.23 (running time of Program B, TAOCP exercise 1.3.3-10 and the text of Program B).** The time of Program B, exclusive of input and output, is given below. The symbols are $X, Y, M, N, U, V$ from eq. 1.3.3(19), and $F$ is the number of steps of the search loop; the search steps satisfy $E \le F \le NE$ with $E = Y - 2M$. The time is

$$\bigl(80X + 16Y - 19M + 4F + 21N + 9U - 16V\bigr)u,$$

Node: 1.3.3-anal-progB · Lean: not yet stated

The first part of the time is the fetch of every cell of the table and is proportional to the number of cards. The second part is the work for every name, and the term with $F$ is the cost of the search; if the names are numbers that index the table directly, $F$ disappears. Since $F \le NE \le N(16X - 1)$, the term $4F$ is below $64NX$. Program A has $112NX$ as its leading term, so when the number of names grows, Program B is faster by a factor of at least $112/64 = 1.75$ even in the worst case, and by much more when the average search is short.

On $\Phi$, with $X = 1$, $Y = 13$, $M = 3$, $F = 20$, $N = 5$, $U = 3$ and $V = 1$, the formula gives $80 + 208 - 57 + 80 + 105 + 27 - 16 = 427$, the sum of the table above, where Program A takes $869u$ on the same input. The bounds on the search read $7 \le 20 \le 35$.

*Proof.* The idea is to read each frequency from the structure of the program and then add the group times. Each of the $W = 16X - 1$ cells is fetched once. A cell is blank, ")", "(" or a name. The nonblank cells number $Y$, and the test for ")" runs for each of them. There are $M$ cells with ")", so the test for "(" runs $Y - M$ times. There are $M$ cells with "(", so the name cells number $E = Y - 2M$. The search runs once for each name cell. A name is new once for each distinct name, so $N$ times. The rotate group runs once for each name cell. The hole is recorded once for each cycle, because the first name read after a ")" finds $Z = 0$, so it runs $M$ times, and the group of "(" also runs $M$ times. The continue group is reached from a blank cell, $W - Y$ times, and from a "(", $M$ times. The output loop tests each of the $N$ names once. The test for a fixed name runs for each unmarked name, which is once for each cycle of $T$ including the cycles of one name, so $U$ times; of these, $V$ are fixed, so $U - V$ cycles are written, and each of the $N - V$ names in a written cycle is written once. Adding the group times gives

$$2 + (M + 1) + 4W + 3Y + 3(Y - M) + 3E + 4F + E + 6N + 7E + 2M + 2M + (W - Y + M) + 2 + 3N + 3U + 6(U - V) + 10(N - V) + 2N.$$

The constants are $2 + 1 + 2 = 5$. The terms in $M$ are $M - 3M + 2M + 2M + M = 3M$, those in $W$ are $4W + W = 5W$, and those in $Y$ are $3Y + 3Y - Y = 5Y$. The terms in $E$ are $3E + E + 7E = 11E = 11Y - 22M$. The terms in $N$ are $6N + 3N + 10N + 2N = 21N$, and those in $U$ and $V$ are $3U + 6U = 9U$ and $-6V - 10V = -16V$. So the total is $5 + 5W + 16Y - 19M + 4F + 21N + 9U - 16V$, and $5 + 5W = 80X$ because $W = 16X - 1$. For the bounds on $F$, a search for a name at place $p$ of a list of length $s$ takes $s - p + 1$ steps, and a search for a new name takes $s + 1$ steps with $s \le N - 1$. Every search takes at least one step and at most $N$ steps, so $E \le F \le NE$. $\square$

The remaining programs of the section solve a different problem, the inverse of a permutation.

**Definition C1.1.3.3.24 (the inverse of a permutation, TAOCP Section 1.3.3).** For a permutation $\pi$, its inverse $\pi^{-}$ is the unique permutation with $\pi^{-}(\pi(x)) = x$ for all $x$. In the two-line form, exchange the two rows. In the cycle form, reverse the order of the names in each cycle.

Node: 1.3.3-def-inverse · Lean: not yet stated

The inverse undoes the permutation, so $\pi\pi^{-}$, first $\pi$ and then $\pi^{-}$, is the identity, and so is $\pi^{-}\pi$. Taking the inverse twice returns $\pi$, and the inverse of a product reverses the order of the factors: $(\pi_1\pi_2)^{-} = \pi_2^{-}\pi_1^{-}$.

The permutation $\rho = (a\,d\,f)(b\,c\,e)$ has the inverse $(f\,d\,a)(e\,c\,b)$, which is the same as $(a\,f\,d)(b\,e\,c)$. As a check, $\rho(a) = d$ and the inverse sends $d$ to $a$, and $\rho(b) = c$ while the inverse sends $c$ to $b$. In array form on $\{1, \ldots, 4\}$, the arrangement $[3, 1, 4, 2]$ has $X[1] = 3$, $X[2] = 1$, $X[3] = 4$, $X[4] = 2$. The inverse has $X^{-}[3] = 1$, $X^{-}[1] = 2$, $X^{-}[4] = 3$, $X^{-}[2] = 4$, which is $[2, 4, 1, 3]$. In cycle form, $[3, 1, 4, 2] = (1\,3\,4\,2)$ and $[2, 4, 1, 3] = (1\,2\,4\,3)$, the reversed cycle.

*Proof.* The inverse of a bijection exists, is unique and is again a bijection. For the two-line rule, the column $\binom{x}{\pi(x)}$ becomes $\binom{\pi(x)}{x}$. For the cycle rule, if $\pi$ has the cycle $(x_1 \ldots x_k)$, then $\pi^{-}(x_{i+1}) = x_i$ for $i < k$ and $\pi^{-}(x_1) = x_k$, which is the cycle $(x_k\,x_{k-1} \ldots x_1)$, the reversed one. For the product, applying $\pi_2^{-}\pi_1^{-}$ after $\pi_1\pi_2$ gives $\pi_1^{-}(\pi_2^{-}(\pi_2(\pi_1(x)))) = x$. $\square$

In array form the problem is to turn $X[k] = \pi(k)$ into $X[k] = \pi^{-}(k)$ with no second array.

**Algorithm C1.1.3.3.25 (inverse in place, with signs as marks, TAOCP Algorithm 1.3.3I).** Input: an array $X[1..n]$ that holds a permutation of $\{1, \ldots, n\}$ with $X[k] = \pi(k)$. Output: the same array with $X[k] = \pi^{-}(k)$. The algorithm needs only a constant number of extra variables. It marks the entries that belong to a cycle that has been treated by a negative sign.

Node: Algorithm 1.3.3I · Lean: not yet stated

Take a cycle $m_0 \to m_1 \to \cdots \to m_{k-1} \to m_0$, so that $X[m_t] = m_{t+1}$. The inverse needs $X[m_t] = m_{t-1}$, and the danger in rewriting is that overwriting $X[m_t]$ destroys the name $m_{t+1}$ that tells where to go next. The algorithm avoids this by reading the next name before it overwrites: at $m_t$ it saves $m_{t+1}$, stores $-m_{t-1}$ in $X[m_t]$, and moves on. The minus sign marks the entry as rewritten, and it also lets the walk know that it has come back to its start. When the walk returns to $m_0$, the entry of $m_0$ gets its final value $m_{k-1}$ with a plus sign, and the other entries of the cycle keep their minus signs until the outer loop, which counts $m$ down from $n$, reaches each of them and flips the sign. A cycle is treated when the loop first meets one of its names, and that name is the largest of the cycle, since the loop meets the names in decreasing order.

```text
I1. m <- n, j <- -1.
I2. i <- X[m]. If i < 0, go to I5.
I3. X[m] <- j, j <- -m, m <- i, i <- X[m].
I4. If i > 0, go to I3. Else i <- j.
I5. X[m] <- -i.
I6. m <- m - 1. If m > 0, go to I2.
```

Let $\pi = [4, 7, 3, 1, 2, 5, 6]$ with $n = 7$. Its cycles are $(1\,4)(2\,7\,6\,5)(3)$, and the inverse is $[4, 5, 3, 1, 6, 7, 2]$. The table shows the array after each execution of I5; the value of $m$ is the value at I2, and for $m = 7$ the cycle $(2\,7\,6\,5)$ is rewired.

| $m$ at I2 | Array after I5 | What happens |
|---|---|---|
| 7 | $[4, -5, 3, 1, -6, -7, 2]$ | the cycle of 7 is rewired; $X[7]$ gets 2 |
| 6 | $[4, -5, 3, 1, -6, 7, 2]$ | $X[6] < 0$, so the sign is flipped |
| 5 | $[4, -5, 3, 1, 6, 7, 2]$ | flip |
| 4 | $[-4, -5, 3, 1, 6, 7, 2]$ | the cycle $(1\,4)$ is rewired at its largest name 4 |
| 3 | $[-4, -5, 3, 1, 6, 7, 2]$ | the fixed point 3 gets $X[3] = 3$ again |
| 2 | $[-4, 5, 3, 1, 6, 7, 2]$ | flip |
| 1 | $[4, 5, 3, 1, 6, 7, 2]$ | flip |

The first row in detail: for $m = 7$, $i = X[7] = 6 > 0$. I3 sets $X[7] \leftarrow -1$, $j \leftarrow -7$, $m \leftarrow 6$, $i \leftarrow X[6] = 5$. Since $i > 0$, I3 runs again: $X[6] \leftarrow -7$, $j \leftarrow -6$, $m \leftarrow 5$, $i \leftarrow X[5] = 2$. Again: $X[5] \leftarrow -6$, $j \leftarrow -5$, $m \leftarrow 2$, $i \leftarrow X[2] = 7$. Again: $X[2] \leftarrow -5$, $j \leftarrow -2$, $m \leftarrow 7$, $i \leftarrow X[7] = -1$. Now I4 finds $i < 0$ and sets $i \leftarrow j = -2$, and I5 sets $X[7] \leftarrow 2$. The array is $[4, -5, 3, 1, -6, -7, 2]$.

The correctness proof states what is true when the outer loop reaches a value $m$ at I2: the entries at the positions above $m$ have their final values $\pi^{-}(k)$ with a plus sign; for each position $k \le m$ whose cycle contains a name above $m$, which is a treated cycle, $X[k] = -\pi^{-}(k)$; and for each position $k \le m$ in an untreated cycle, $X[k] = \pi(k) > 0$. At $m = n$ every cycle is untreated and the statement is the input. Suppose it holds at $m$. If $X[m] < 0$, the position $m$ belongs to a treated cycle, and I5 flips its sign to the final value, which keeps the statement for $m - 1$. If $X[m] > 0$, the cycle of $m$ is untreated, and $m$ is its largest name, since a larger name would have been reached earlier and would have caused the treatment of the cycle. Write the cycle as $m_0 = m, m_1 = \pi(m_0), \ldots, m_{k-1}$. In I3 the first run stores $j_0$ in $X[m_0]$, where $j_0 < 0$ is the current value of $j$, sets $j = -m_0$, moves to $m_1$, and reads $i = m_2$. The $t$-th run stores $-m_{t-1}$ in $X[m_t]$, sets $j = -m_t$, and moves to $m_{t+1}$. The entries $X[m_t]$ for $t \ge 1$ are still positive until the walk overwrites them, since the cycle is untreated, while $X[m_0]$ is negative after the first run, so the test $i > 0$ fails exactly when $m$ has come back to $m_0$. At that moment $j = -m_{k-1}$, so I4 sets $i = -m_{k-1}$ and I5 stores $X[m_0] = m_{k-1} = \pi^{-}(m_0)$. The other entries of the cycle are $X[m_t] = -m_{t-1} = -\pi^{-}(m_t)$, which is the statement for treated cycles, and for $k = 1$ the same computation gives $X[m_0] = m_0$. Then $m$ decreases by one and the statement holds at $m - 1$. After $m = 1$ every position holds $\pi^{-}(k)$. $\square$

The algorithm stops because the loop on $m$ runs from $n$ down to $1$ and each walk of I3 follows a finite cycle until the sign test closes it.

For the cost, the loop of I2 runs $n$ times, I3 runs once for each name since each name lies on one cycle, and I5 runs $n$ times. The work is a constant for each name plus a constant for each cycle, the step $i \leftarrow j$, so the time has the form $an + bC$ where $C$ is the number of cycles.

**Program C1.1.3.3.26 (MIX program for Algorithm I, TAOCP Program 1.3.3I).** The program holds $m$ in rI1 and $j$ in rI3. Register I2 holds $-i$, not $i$: the program loads $X[m]$ with its sign reversed. Then the test $i < 0$ of I2 is a jump on a positive rI2, the test $i > 0$ of I4 is a jump on a negative rI2, and the store of I5 writes $-i$ with no extra work. The array is at `X` with $X[1]$ at `X+1`. The program has four parts: a loop head that loads $-X[m]$ and tests its sign; the body of I3 and I4, with one store, two enter instructions, one load with the sign reversed, and the jump of I4; the change $i \leftarrow j$, which is one enter instruction; and the store of I5 with the loop control of I6.

Node: Program 1.3.3I · Lean: not yet stated

The groups, with their times and numbers of runs, are: setup ($2u$, once); load and test of I2 ($3u$, $n$ times); the body of I3 and I4 ($7u$, once for each name, so $n$ times in total); the change $i \leftarrow j$ ($1u$, once for each cycle, $C$ times); the store of I5 ($2u$, $n$ times); and the loop control ($2u$, $n$ times). So the time is

$$T_I = (14n + C + 2)u.$$

The constant $14 = 3 + 7 + 2 + 2$ is the sum of the four groups that run $n$ times, and the halt is not counted. For $\pi = [4, 7, 3, 1, 2, 5, 6]$, $n = 7$ and $C = 3$, so $T_I = 98 + 3 + 2 = 103u$ before the halt. In 300 random permutations of 1 to 9 names, Program I leaves the inverse in the array every time and runs for exactly $(14n + C + 2)u$; each cycle costs only one unit, so the time stays within $n + 2$ units of $14n$.

*Proof.* The load-and-test group is the head of the loop, entered for each $m$, so $n$ times. The body of I3 runs once for each name of each cycle, which is $n$ times in all because the cycles partition the names. The step $i \leftarrow j$ is made at I4 when the cycle closes, once for each cycle. The group of I5 and the loop control run once for each value of $m$. Adding gives $2 + 3n + 7n + C + 2n + 2n = 14n + C + 2$. $\square$

Algorithm I needs a mark for each entry, which it keeps in the sign. The second algorithm keeps a stack of links instead.

**Algorithm C1.1.3.3.27 (inverse in place by chains, TAOCP Algorithm 1.3.3J).** Input and output are those of Algorithm I. The algorithm first negates every entry. Then it treats the names from $n$ down to $1$. For each $m$ it follows a chain of positive entries until it finds a negative entry, and it uses the chain to put $m$ at the position $\pi(m)$ and to repair the link of the chain.

Node: Algorithm 1.3.3J · Lean: not yet stated

After a name $v$ has been treated, the entry at $\pi(v)$ must hold $v$ with a plus sign. The permutation obtained from $\pi$ by removing the names already placed is not stored anywhere, so the algorithm keeps it as a set of chains: a positive entry $X[k] = v$ means that $v$ is the name whose image is $k$, and so links $k$ back to $v$, while a negative entry stands for a name not yet placed. To treat $m$, follow the chain that starts at $m$ until it reaches a negative entry, and then put $m$ at the position $\pi(m)$, repairing the link that pointed to $\pi(m)$.

```text
J1. For k = 1..n: X[k] <- -X[k]. Set m <- n.
J2. j <- m.
J3. i <- X[j]. If i > 0, set j <- i and repeat J3.
J4. X[j] <- X[-i]. X[-i] <- m.
J5. m <- m - 1. If m >= 1, go to J2.
```

Take the same $\pi = [4, 7, 3, 1, 2, 5, 6]$. After J1 the array is $[-4, -7, -3, -1, -2, -5, -6]$. The table gives the number $t$ of runs of J3 and the array after J4 for each $m$.

| $m$ | $t$ | Array after J4 |
|---|---|---|
| 7 | 1 | $[-4, -7, -3, -1, -2, 7, -5]$ |
| 6 | 2 | $[-4, -7, -3, -1, 6, 7, -2]$ |
| 5 | 3 | $[-4, 5, -3, -1, 6, 7, -7]$ |
| 4 | 1 | $[4, 5, -3, -4, 6, 7, -7]$ |
| 3 | 1 | $[4, 5, 3, -4, 6, 7, -7]$ |
| 2 | 4 | $[4, 5, 3, -4, 6, 7, 2]$ |
| 1 | 2 | $[4, 5, 3, 1, 6, 7, 2]$ |

For $m = 7$, $j = 7$ and $i = X[7] = -6$ is already negative, so J4 sets $X[7] \leftarrow X[6] = -5$ and $X[6] \leftarrow 7$. For $m = 6$, $j = 6$ and $i = X[6] = 7 > 0$, so $j \leftarrow 7$ and then $i = X[7] = -5$; J4 sets $X[7] \leftarrow X[5] = -2$ and $X[5] \leftarrow 6$. The final array is the inverse $[4, 5, 3, 1, 6, 7, 2]$. The total number of runs of J3 is $1 + 2 + 3 + 1 + 1 + 4 + 2 = 14$.

The proof of correctness names what the array means at each stage. Write $\psi = \pi^{-}$, which is never stored. At the start of the iteration for $m$, let $D = \{m + 1, \ldots, n\}$ be the names already placed, let $P = \{1, \ldots, n\} \setminus \pi(D)$ be the positions still free, and let $g : P \to P$ send $k$ to the first of $\pi(k), \pi^2(k), \ldots$ that lies in $P$. The map $g$ is a permutation of $P$, namely $\pi$ with the positions of $\pi(D)$ spliced out of its cycles. The invariant is that $X[\pi(v)] = v$ for every $v \in D$, and $X[k] = -g(k)$ for every $k \in P$.

At the start, $m = n$, $D$ is empty, $P$ is the whole set, $g = \pi$, and J1 has made $X[k] = -\pi(k)$. Suppose the invariant holds for $m$. The positions in $\pi(D)$ hold positive entries, $X[k] = \psi(k)$, and the positions in $P$ hold negative entries. So J3 starts at $j = m$ and moves from $j$ to $\psi(j)$ as long as $j \in \pi(D)$, and stops at the first $j \in P$. It does stop: if all of $m, \psi(m), \psi^2(m), \ldots$ lay in $\pi(D)$, then since $\psi$ is a permutation the sequence would return to $m$, and the step before the return would give $\psi(\cdot) = m \in D$, which is false because $m \notin D$. Let $t$ be the number of steps, so that $j = \psi^t(m) \in P$. If $t \ge 1$, the names $\pi(j), \ldots, \pi^t(j) = m$ are the names $\psi^{t-1}(m), \ldots, m$ that the chain passed through, so they lie in $\pi(D)$, and the next name $\pi^{t+1}(j) = \pi(m)$ lies in $P$ because $m \notin D$. Hence $g(j) = \pi(m)$. If $t = 0$, then $j = m \in P$ and $g(m) = \pi(m)$ directly. So at the end of J3, $i = X[j] = -g(j) = -\pi(m)$ and $-i = \pi(m)$. J4 then does two things: it sets $X[j] \leftarrow X[\pi(m)] = -g(\pi(m))$ and it sets $X[\pi(m)] \leftarrow m$. The new sets are $D' = D \cup \{m\}$ and $P' = P \setminus \{\pi(m)\}$, and the new map $g'$ is $g$ with $\pi(m)$ spliced out: $g'(j) = g(\pi(m))$, and $g'(k) = g(k)$ for every other $k \in P'$, since $j$ is the only $k$ with $g(k) = \pi(m)$. So $X[j] = -g'(j)$, the entries of the other positions of $P'$ are unchanged and equal $-g'(k)$, and $X[\pi(m)] = m$ is the case $v = m$ of the first part of the invariant. If $j = \pi(m)$, the order of the two stores matters and is the right one: the first store reads $X[\pi(m)]$ and writes it into itself, and the second then sets it to $m$. After the iteration for $m = 1$, $D$ is the whole set, $P$ is empty, and $X[\pi(v)] = v$ for all $v$, which says $X = \pi^{-}$. $\square$

The chain of J3 stops after at most $n$ steps, as shown above, and the loop on $m$ has $n$ iterations, so the algorithm stops.

The cost of the algorithm is a constant for each name plus the runs of J3. If J3 runs $t_m$ times for the name $m$, the total $A = \sum_m t_m$ is the unknown. Program J gives the exact time in terms of $A$, and the mean of $A$ is derived below.

**Program C1.1.3.3.28 (MIX program for Algorithm J, TAOCP Program 1.3.3J).** The first loop negates the $n$ entries with a store of the sign field only. The second loop is the main loop on $m$, held in rI1. The chain loop of J3 has three instructions: a negation of the pointer, a load of the next entry with the sign reversed, and a test of the sign. The final part of the body of the main loop has three transfers (load, store, store) and the loop control.

Node: Program 1.3.3J · Lean: not yet stated

The setup and the negation loop take $4n + 1$ units. The main loop has one setup ($1u$, once), a head ($1u$ for each $m$), the chain loop ($4u$ for each run, $A$ runs in all), a body of load, store, store ($6u$ for each $m$) and a loop control ($2u$ for each $m$). So

$$T_J = (13n + 4A + 2)u.$$

For $\pi = [4, 7, 3, 1, 2, 5, 6]$, $n = 7$ and $A = 14$, so $T_J = 91 + 56 + 2 = 149u$ before the halt, against $103u$ for Program I on the same input. In the same 300 random permutations, Program J leaves the inverse in the array every time and runs for exactly $(13n + 4A + 2)u$, where $A$ is the number of runs of J3. Everything therefore depends on how large $A$ is on average.

*Proof.* The negation loop takes $(1 + 4n)u$: $1u$ to set the index, and for each entry $4u$ for its three instructions, a store of the sign ($2u$) and an increment and a jump ($1u$ each). The main loop adds $1 + n(1 + 6 + 2) + 4A$. The sum is $13n + 4A + 2$. $\square$

The two programs can now be compared, once the mean of $C$ and of $A$ over all permutations is known.

**Analysis C1.1.3.3.29 (the running time of Programs I and J, TAOCP exercise 1.3.3-14 and the text).** With $C$ the number of cycles, the time of Program I is $(14n + C + 2)u$, and the time of Program J is $(13n + 4A + 2)u$. For a random permutation, the average of $C$ is $H_n$, and the average of $A$ is $(n + 1)H_n - n$. So the average times are

$$14n + H_n + 2 \qquad\text{and}\qquad 9n + 4(n + 1)H_n + 2.$$

Node: 1.3.3-anal-progIJ · Lean: not yet stated

Program I runs in time linear in $n$ on average, and also in the worst case since $C \le n$. Program J has a term in $n \ln n$, because the chain of the name $m$ has mean length $(n+1)/(m+1)$, as the proof shows, and the sum of these is about $n\ln n$. Program J has the shorter loop body, but its chains cost more as $n$ grows. The average times are

| $n$ | Program I | Program J | J / I |
|---|---|---|---|
| 10 | 144.93 | 220.87 | 1.52 |
| 100 | 1407.19 | 2997.70 | 2.13 |
| 1000 | 14009.49 | 38973.83 | 2.78 |
| 10000 | 140011.79 | 481545.39 | 3.44 |

so J is already slower than I at $n = 10$, and the ratio keeps growing, as the logarithmic term predicts. The formula for the mean of $A$ is exact for every $n$, not only for large $n$. Over the $24$ permutations of four names the average of $A$ is $77/12$, and the formula gives $5H_4 - 4 = 5\cdot25/12 - 4 = 77/12$. Over all $n!$ permutations for $n = 1, \ldots, 7$ the averages are $1, 5/2, 13/3, 77/12, 87/10, 223/20, 481/35$, and they equal $(n + 1)H_n - n$.

*Proof.* The time of Program I was found above, and the mean of $C$ is $H_n$ by eq. (21) below. For $A$, the idea is to find the distribution of the number $t_m$ of runs of J3 for the name $m$, using the inverse permutation $\psi$ that the chain follows. The chain stops at the first $j = \psi^{t-1}(m)$ whose entry is negative, and a position $j$ is free exactly when $\psi(j) \le m$, because $\psi(j) \in D$ means $\psi(j) > m$. So $t_m = \min\{t \ge 1 : \psi^t(m) \le m\}$. For a uniform random $\pi$, $\psi$ is uniform. The event $t_m > r$ means that $\psi(m), \psi^2(m), \ldots, \psi^r(m)$ all exceed $m$. These values are distinct, since a repeat would need $\psi^s(m) = m$, which does not exceed $m$, so they are $r$ distinct names among the $n - m$ names above $m$. The number of such $\psi$ is $(n - m)^{\underline r}(n - r)!$: choose the ordered values, which fixes $\psi$ on the $r$ names $m, \psi(m), \ldots, \psi^{r-1}(m)$, and complete $\psi$ in $(n-r)!$ ways. So $P(t_m > r) = (n - m)^{\underline r}/n^{\underline r} = \binom{n-m}{r}/\binom{n}{r}$. Put $q = n - m$. Then
$$E[t_m] = \sum_{r \ge 0} P(t_m > r) = \sum_{r=0}^{q} \frac{\binom{q}{r}}{\binom{n}{r}}.$$
Both sides of $\binom{q}{r}\binom{n}{q} = \binom{n}{r}\binom{n-r}{q-r}$ equal $n!/(r!\,(q-r)!\,(n-q)!)$, so the sum is $\binom{n}{q}^{-1}\sum_{r=0}^{q}\binom{n-r}{q-r}$. With $s = q - r$ the sum is $\sum_{s=0}^{q}\binom{n-q+s}{s} = \binom{n+1}{q}$ by parallel summation, eq. 1.2.6(10). So $E[t_m] = \binom{n+1}{q}/\binom{n}{q} = (n+1)/(n+1-q) = (n+1)/(m+1)$. Then $E[A] = (n+1)\sum_{m=1}^{n} 1/(m+1) = (n+1)(H_{n+1} - 1) = (n+1)H_n - n$. Inserting this in $T_J$ gives $13n + 4(n+1)H_n - 4n + 2 = 9n + 4(n+1)H_n + 2$. $\square$

Section 1.3.3 ends with the statistics of random permutations. The first step is a bijection that turns cycles into something a probability argument can use.

**Definition C1.1.3.3.30 (canonical cycle form, TAOCP eq. 1.3.3(20)).** The canonical cycle form of a permutation lists all cycles, the singletons included. Inside each cycle, the smallest name is written first. The cycles are written in decreasing order of their first names. Write a permutation of $\{1, \ldots, n\}$ in this form and delete the parentheses. The result is a linear arrangement of $\{1, \ldots, n\}$, and the map from permutations in cycle form to arrangements is a bijection. The cycles of the permutation correspond to the left-to-right minima of the arrangement.

Node: 1.3.3-(20) · Lean: not yet stated

A left-to-right minimum of an arrangement is an entry that is smaller than all entries before it; the first entry is always one. In a canonical form, the first name of each cycle is smaller than all names of the earlier cycles and of its own cycle, so it is a left-to-right minimum. The other names of a cycle are larger than the first name of their own cycle, which stands before them, so they are not minima. To go back, put a "(" before each left-to-right minimum, and a ")" before each "(" except the first and at the end.

Take $(6\,2\,5)(3)(1\,7\,4)$. Rotate each cycle so that the smallest name comes first, which gives $(2\,5\,6)(3)(1\,7\,4)$. Sort the cycles by decreasing first name, $3, 2, 1$, to get $(3)(2\,5\,6)(1\,7\,4)$, and delete the parentheses to get $3\,2\,5\,6\,1\,7\,4$. The left-to-right minima of this arrangement are $3, 2, 1$, which is three cycles. Going back, a "(" before each of $3$, $2$ and $1$ restores $(3)(2\,5\,6)(1\,7\,4)$. The arrangement can also be read in the other way, as a permutation: the arrangement $4\,6\,7\,2\,1\,3\,5$ has minima $4, 2, 1$, so as a canonical cycle form it comes from $(4\,6\,7)(2)(1\,3\,5)$, whereas as a permutation of $\{1, \ldots, 7\}$, with $X[1] = 4$, $X[2] = 6$ and so on, it has the cycle form $(1\,4\,2\,6\,3\,7\,5)$. The two readings of an arrangement give different permutations, and the bijection uses only the first.

*Proof.* The argument shows that the first names of the cycles are exactly the left-to-right minima, and then that cutting before each minimum undoes the construction. Let $\pi$ be written in canonical form and let $f$ be the first name of a cycle. Every name before $f$ belongs to an earlier cycle with first name $f'$, and $f'$ is the smallest name of its cycle and exceeds $f$ by the order of the cycles, so every name of that earlier cycle exceeds $f$. Hence $f$ is a left-to-right minimum. A name $y$ that is not first in its cycle exceeds the first name of its cycle, which stands before it, so $y$ is not a minimum. Hence the minima are exactly the first names, and the cycles are recovered by cutting before each minimum. Conversely, take any arrangement and cut it before each minimum. Inside a piece, the first name is the running minimum and all later names are larger, so the first name is the smallest of the piece. The first names of the pieces decrease from left to right, because each is a new running minimum. So the pieces form a canonical cycle form. The two maps undo each other, so the correspondence is a bijection between the $n!$ permutations and the $n!$ arrangements. $\square$

With the bijection, the number of cycles of a random permutation is the number of left-to-right minima of a random arrangement, and the latter can be built one entry at a time.

**Theorem C1.1.3.3.31 (the number of cycles of a random permutation, TAOCP eq. 1.3.3(21)).** The number of cycles of a permutation of $n$ names (singletons counted) has the minimum $1$, the maximum $n$, the mean $H_n$ and the variance $H_n - H_n^{(2)}$, where $H_n^{(2)} = \sum_{r \le n} r^{-2}$. The number of permutations with $k$ cycles is the Stirling number of the first kind $\left[{n \atop k}\right]$, and $\sum_k \left[{n \atop k}\right] z^k = z(z + 1)\cdots(z + n - 1)$.

Node: 1.3.3-(21) · Lean: not yet stated

Section 1.2.10 studies the same statistic for the right-to-left maxima. The answer is the sum of $n$ independent random variables, the $r$-th being $1$ with probability $1/r$ and $0$ otherwise, so the mean is $\sum 1/r$ and the variance is $\sum (1/r)(1 - 1/r)$. The number of cycles has little spread: its deviation is about $\sqrt{\ln n}$ while its mean is about $\ln n$. For small $n$ the counts are the rows of the Stirling triangle, and the mean and the variance taken from them are $H_n$ and $H_n - H_n^{(2)}$:

| $n$ | $k = 1$ | $2$ | $3$ | $4$ | $5$ | $6$ | mean | variance |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 3 | 1 | | | | $11/6$ | $17/36$ |
| 4 | 6 | 11 | 6 | 1 | | | $25/12$ | $95/144$ |
| 5 | 24 | 50 | 35 | 10 | 1 | | $137/60$ | $2951/3600$ |
| 6 | 120 | 274 | 225 | 85 | 15 | 1 | $49/20$ | $3451/3600$ |

For $n = 4$, $H_4 = 25/12$ and $H_4 - H_4^{(2)} = 25/12 - 205/144 = 95/144$. The total number of cycles of the 24 permutations of 4 names is $6\cdot1 + 11\cdot2 + 6\cdot3 + 1\cdot4 = 50 = 24\cdot25/12$, which is $n!H_n$.

*Proof.* The idea is to insert the largest name into an arrangement of the smaller ones, and to see that it changes the number of minima only when it goes to the front. Let $c(n, k)$ be the number of arrangements of $\{1, \ldots, n\}$ with $k$ left-to-right minima. An arrangement of $n$ names is obtained from one of $n - 1$ names by putting $n$ in one of $n$ places. The name $n$ is a minimum only at the front, because it exceeds every other name, and it does not change the status of any other name, because it is larger than all of them and so changes no running minimum. So inserting $n$ at the front gives $k + 1$ minima from $k$, and each of the other $n - 1$ insertions keeps $k$. Hence $c(n, k) = c(n - 1, k - 1) + (n - 1)c(n - 1, k)$ with $c(1, 1) = 1$. By the bijection of (20) the number of permutations with $k$ cycles obeys the same recurrence, which is the recurrence of the Stirling numbers of the first kind. For the generating function $g_n(z) = \sum_k c(n, k)z^k$ the recurrence says $g_n = (z + n - 1)g_{n-1}$ with $g_1 = z$, so $g_n(z) = z(z + 1)\cdots(z + n - 1)$. Dividing by $n!$, the probability generating function is $\prod_{r=1}^{n} \frac{z + r - 1}{r}$. The factor $\frac{r - 1}{r} + \frac{1}{r}z$ is the generating function of a variable that is $1$ with probability $1/r$ and $0$ otherwise, with mean $1/r$ and variance $\frac{1}{r}\left(1 - \frac{1}{r}\right)$. A product of generating functions is the generating function of a sum of independent variables, and means and variances add. So the mean is $\sum_{r \le n} 1/r = H_n$ and the variance is $\sum_{r \le n}(1/r - 1/r^2) = H_n - H_n^{(2)}$. The minimum is $1$, since every arrangement has its first entry as a minimum and $1\,2 \ldots n$ has no other, and the maximum is $n$, attained by $n \ldots 2\,1$. $\square$

The fixed points need a different count, which starts from the number of permutations with a given number of them.

**Definition C1.1.3.3.32 (permutations with exactly $k$ fixed names, TAOCP eq. 1.3.3(22)).** For $0 \le k \le n$, the symbol $P_{nk}$ counts the permutations of $n$ names with exactly $k$ singleton cycles, that is, $k$ fixed names. The number $P_{m0}$ is the number of derangements of $m$ names. Then

$$P_{nk} = \binom{n}{k} P_{n-k,0}.$$

Node: 1.3.3-(22) · Lean: not yet stated

A permutation with exactly $k$ fixed names is made in two steps: choose the $k$ names that stay fixed, then permute the other $n - k$ names with no fixed name. Counted directly, the numbers $P_{nk}$ for $k = 0, \ldots, n$ are $44, 45, 20, 10, 0, 1$ for $n = 5$ and $265, 264, 135, 40, 15, 0, 1$ for $n = 6$. They agree with the formula: $P_{51} = \binom{5}{1}P_{40} = 5\cdot9 = 45$ and $P_{62} = \binom{6}{2}P_{40} = 15\cdot9 = 135$.

*Proof.* A permutation with exactly the fixed set $K$, where $|K| = k$, is the identity on $K$ together with a permutation with no fixed name on the rest. Restricting the permutation to the rest is therefore a bijection from the permutations with fixed set $K$ to the permutations of the $n - k$ other names with no fixed name. There are $\binom{n}{k}$ sets $K$ and each gives $P_{n-k,0}$ permutations, and different sets give different permutations. $\square$

The counts must add up to $n!$, and this gives an identity for the derangement numbers.

**Equation (the sum rule, TAOCP eq. 1.3.3(23)).** Every permutation has some number of fixed names, so

$$n! = P_{nn} + P_{n,n-1} + P_{n,n-2} + \cdots + P_{n0}.$$

Node: 1.3.3-(23) · Lean: not yet stated

The $n!$ permutations are sorted by their number of fixed names. One term is always zero: $P_{n,n-1} = 0$ for $n \ge 1$, because $n - 1$ fixed names force the last name to be fixed too. For $n = 5$ the sum is $1 + 0 + 10 + 20 + 45 + 44 = 120$, and for $n = 6$ it is $1 + 0 + 15 + 40 + 135 + 264 + 265 = 720$.

*Proof.* Each permutation has exactly one number $k$ of fixed names, so it is counted in exactly one $P_{nk}$. $\square$

**Equation (the derangement identity, TAOCP eq. 1.3.3(24)).** Put $D_m = P_{m0}$. Then for every $n \ge 0$,

$$n! = \sum_{m=0}^{n} \binom{n}{m} D_m = D_0 + nD_1 + \frac{n(n-1)}{2!}D_2 + \cdots + D_n.$$

Node: 1.3.3-(24) · Lean: not yet stated

This is eq. (23) after the substitution of eq. (22), $P_{nk} = \binom{n}{k}D_{n-k}$, together with $\binom{n}{k} = \binom{n}{n-k}$. With falling powers it reads $n! = \sum_m n^{\underline m}D_m/m!$. With $D_0, \ldots, D_5 = 1, 0, 1, 2, 9, 44$, the case $n = 5$ is $1 + 5\cdot0 + 10\cdot1 + 10\cdot2 + 5\cdot9 + 44 = 1 + 0 + 10 + 20 + 45 + 44 = 120$.

*Proof.* In (23), put $m = n - k$ and use $P_{n,n-m} = \binom{n}{n-m}D_m = \binom{n}{m}D_m$. $\square$

Identity (24) determines the $D_m$ one after another, and the next equation solves it in closed form.

**Equation (the number of derangements, TAOCP eq. 1.3.3(25)).** For every $m \ge 0$,

$$\frac{D_m}{m!} = 1 - \frac{1}{1!} + \frac{1}{2!} - \cdots + \frac{(-1)^m}{m!}.$$

Node: 1.3.3-(25) · Lean: not yet stated

The probability that a random permutation of $m$ names has no fixed name is a partial sum of the series for $e^{-1}$. It converges to $1/e \approx 0.3679$ very fast, because the error after $m$ terms is less than $1/(m+1)!$. The values $D_m$ for $m = 0, \ldots, 9$ are $1, 0, 1, 2, 9, 44, 265, 1854, 14833, 133496$, and for $m = 9$ the formula gives $9!(1 - 1 + 1/2 - 1/6 + 1/24 - 1/120 + 1/720 - 1/5040 + 1/40320 - 1/362880) = 362880 - 362880 + 181440 - 60480 + 15120 - 3024 + 504 - 72 + 9 - 1 = 133496$.

*Proof.* The idea is that (24) has at most one solution, so it is enough to check that the proposed numbers satisfy it. Identity (24) determines the numbers $D_n$ one after the other: the term $m = n$ is $D_n$ and the other terms involve only $D_m$ with $m < n$. So there is at most one sequence that satisfies (24) for all $n$, and it is enough to show that $d_m = m!\sum_{l \le m}(-1)^l/l!$ satisfies it. Since $\binom{n}{m}m! = n!/(n-m)!$,
$$\sum_{m=0}^{n}\binom{n}{m}d_m = n!\sum_{m=0}^{n}\frac{1}{(n-m)!}\sum_{l=0}^{m}\frac{(-1)^l}{l!}.$$
Put $s = n - m$. The double sum runs over the pairs $(s, l)$ with $s + l \le n$ and has the terms $\frac{(-1)^l}{s!\,l!}$. Group them by $t = s + l$ and use $\frac{1}{s!\,l!} = \frac{1}{t!}\binom{t}{l}$. The sum becomes $\sum_{t=0}^{n}\frac{1}{t!}\sum_{l=0}^{t}(-1)^l\binom{t}{l}$. The inner sum is $(1 - 1)^t$, which is $1$ for $t = 0$ and $0$ for $t \ge 1$. So the double sum is $1$ and the whole is $n!$. Hence $d_m = D_m$. $\square$

**Equation (the distribution of the fixed names, TAOCP eq. 1.3.3(26)).** The probability that a random permutation of $n$ names has exactly $k$ fixed names is

$$p_{nk} = \frac{P_{nk}}{n!} = \frac{1}{k!}\left(1 - \frac{1}{1!} + \cdots + \frac{(-1)^{n-k}}{(n-k)!}\right).$$

Node: 1.3.3-(26) · Lean: not yet stated

For fixed $k$ and large $n$, $p_{nk} \to e^{-1}/k!$, which is the Poisson distribution with mean $1$. For $n = 5$ the probabilities are $p_{50} = 44/120 = 11/30$, $p_{51} = 45/120 = 3/8$, $p_{52} = 20/120 = 1/6$, $p_{53} = 10/120 = 1/12$, $p_{54} = 0$ and $p_{55} = 1/120$. The formula gives for $k = 1$ the value $1 - 1 + 1/2 - 1/6 + 1/24 = 3/8$, and for $k = 2$ the value $\frac{1}{2}(1 - 1 + 1/2 - 1/6) = 1/6$.

*Proof.* By (22), $p_{nk} = \binom{n}{k}D_{n-k}/n! = \frac{1}{k!}\frac{D_{n-k}}{(n-k)!}$, and by (25) the last fraction is the partial sum. $\square$

**Equation (the generating function of the fixed names, TAOCP eq. 1.3.3(27)).** The generating function $G_n(z) = \sum_k p_{nk}z^k$ is

$$G_n(z) = \sum_{j=0}^{n}\frac{(z - 1)^j}{j!}.$$

Node: 1.3.3-(27) · Lean: not yet stated

The sum is the beginning of the series of $e^{z-1}$, the generating function of the Poisson distribution with mean $1$. For small $n$, $G_2(z) = 1 + (z - 1) + (z - 1)^2/2 = \frac{1}{2} + \frac{z^2}{2}$, which says that of the two permutations of two names one has no fixed name and one has two, each with probability $1/2$. Next, $G_3(z) = G_2(z) + (z - 1)^3/6 = \frac{1}{3} + \frac{z}{2} + \frac{z^3}{6}$, so $p_{30} = 1/3$, $p_{31} = 1/2$, $p_{32} = 0$ and $p_{33} = 1/6$, the counts $2, 3, 0, 1$ out of $6$.

*Proof.* By the binomial theorem and $\binom{j}{k}/j! = 1/(k!(j-k)!)$, $(z - 1)^j/j! = \sum_{k \le j}\frac{z^k}{k!}\frac{(-1)^{j-k}}{(j-k)!}$. Summing over $j \le n$, the coefficient of $z^k$ is $\frac{1}{k!}\sum_{j=k}^{n}\frac{(-1)^{j-k}}{(j-k)!}$, which with $l = j - k$ is $\frac{1}{k!}\sum_{l=0}^{n-k}\frac{(-1)^l}{l!}$, and this is $p_{nk}$ by (26). $\square$

The simple form of the derivative of $G_n$ gives the statistics at once.

**Equation (the statistics of the fixed names, TAOCP eq. 1.3.3(28)).** For $n \ge 2$, the number of fixed names has the minimum $0$, the mean $1$, the maximum $n$ and the variance $1$ (deviation $1$). For $n = 1$ the mean is $1$ and the variance is $0$.

Node: 1.3.3-(28) · Lean: not yet stated

The mean and the variance do not depend on $n$ for $n \ge 2$: a random permutation has one fixed name on average, whatever its size. For $n = 5$ the counts are $44, 45, 20, 10, 0, 1$ for $k = 0, \ldots, 5$, so the mean is $(45 + 40 + 30 + 0 + 5)/120 = 1$ and the second moment is $(45 + 80 + 90 + 0 + 25)/120 = 2$, which gives variance $2 - 1 = 1$. For $n = 6$ the same computation from the counts of eq. (22) gives mean $1$ and variance $1$.

*Proof.* The key is that differentiating (27) lowers $n$ by one. From (27), $G_n'(z) = \sum_{j=1}^{n}\frac{(z-1)^{j-1}}{(j-1)!} = G_{n-1}(z)$. For the generating function of a probability distribution, $G(1) = 1$, $G'(1)$ is the mean and $G''(1) = E[K(K-1)]$. Hence $G_n(1) = 1$, the mean is $G_n'(1) = G_{n-1}(1) = 1$ for $n \ge 1$, and $G_n''(1) = G_{n-1}'(1) = G_{n-2}(1) = 1$ for $n \ge 2$. So $E[K^2] = G_n''(1) + G_n'(1) = 2$ and the variance is $2 - 1 = 1$. For $n = 1$, $G_1''(1) = G_0'(1) = 0$ because $G_0 = 1$, so $E[K^2] = 1$ and the variance is $0$. The minimum is $0$ for $n \ge 2$ because $D_n > 0$: by (25), $D_n/n!$ is a partial sum of an alternating series with decreasing terms and is positive for $n \ge 2$, and the cycle $(1\,2 \ldots n)$ is an example of a derangement. The maximum is $n$, attained by the identity. $\square$

The last result of the section is the principle that underlies the count of derangements.

**Theorem C1.1.3.3.33 (the principle of inclusion and exclusion, TAOCP eq. 1.3.3(29)).** Let $S_1, \ldots, S_M$ be subsets of a set of $N$ elements. The number of elements that lie in none of the sets is

$$N - \sum_{j}|S_j| + \sum_{j<k}|S_j \cap S_k| - \sum_{i<j<k}|S_i \cap S_j \cap S_k| + \cdots + (-1)^M|S_1 \cap \cdots \cap S_M|.$$

Node: 1.3.3-(29) · Lean: not yet stated

The first sum removes the elements that lie in some set, but it removes twice the elements that lie in two sets, and the second sum puts these back, and so on; each term corrects the count for the elements that lie in a given number of sets. To count the permutations of $\{1, 2, 3\}$ with no fixed name, let $S_j$ be the set of permutations that fix $j$. Then $N = 6$, $|S_j| = 2$ for three sets, $|S_j \cap S_k| = 1$ for three pairs, and $|S_1 \cap S_2 \cap S_3| = 1$, so the count is $6 - 3\cdot2 + 3\cdot1 - 1 = 2$, the two derangements $(1\,2\,3)$ and $(1\,3\,2)$. In general $|S_{j_1} \cap \cdots \cap S_{j_k}| = (n - k)!$ and there are $\binom{n}{k}$ choices of the $k$ indices, so the number of derangements of $n$ names is $\sum_k(-1)^k\binom{n}{k}(n - k)! = n!\sum_k(-1)^k/k!$, in agreement with (25).

*Proof.* The idea is to compute the contribution of one element to the whole sum. Take an element $x$ that lies in exactly $r$ of the sets. It is counted once in $N$. It is counted $\binom{r}{k}$ times in the sum over the intersections of $k$ sets, because it lies in exactly those intersections that are formed from $k$ of its $r$ sets. So the total contribution of $x$ is $\sum_{k=0}^{r}(-1)^k\binom{r}{k} = (1 - 1)^r$, which is $1$ for $r = 0$ and $0$ for $r \ge 1$. So the sum counts each element that lies in no set once and every other element not at all. $\square$

### The exercises

The first five exercises are quick and fix the vocabulary: the cycle form, the product, and the number of ways to write a cycle form. Exercise 2 is a rearrangement by exchanges alone, which previews the cycle structure that Exercises 34 and 35 use. Exercises 6 and 7 train the analysis of Program A, and Exercise 10 does the same for Program B, with the formula of Analysis C1.1.3.3.23 as a check on the answer. Exercises 8 and 9 test the understanding of Algorithms A and B: whether the table method may scan in the other direction, and whether the two algorithms print the same thing. Exercise 11 asks for a simple rule that inverts a permutation given in cycle form, and Exercise 12 moves a rectangular matrix into its transpose in place. Exercise 13 is the proof of Algorithm J, to be compared with the invariant given above, Exercise 14 is the mean of $A$, and Exercise 24 asks for the variance of the same count, which needs the second moment that the argument above does not compute. Exercises 15 and 16 use the canonical form and its inverse map. Exercises 17 to 23 go further into the statistics of cycles and fixed points, and Exercise 23, rated 42, asks for the mean length of the longest cycle. Exercises 25 to 27 treat inclusion and exclusion: its proof, its extension to elements that lie in exactly $r$ sets, and an application to integers divisible by none of several coprime numbers. Exercises 28 to 31 study the Josephus permutation in cycle form, Exercises 32 and 33 build permutations from products of simple factors, Exercises 34 to 36 move blocks of data in place using the cycle structure of the shift, and Exercise 37 relates even permutations to products of two long cycles.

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

### Lean

No result of this section has a Lean statement, so every claim here rests on the proofs given above. Mathlib already has most of the material that statements would need: permutations of a finite type, the cycle type, which records the lengths of the cycles and so carries the information of the cycle form, the count of fixed points, the derangements with their number and its alternating sum, the Stirling numbers of the first kind, and the principle of inclusion and exclusion for finite sets. One point needs care: Mathlib multiplies permutations as functions, with the right factor acting first, while this section lets the left factor act first, so a Lean version of the products of eqs. 1.3.3(4) to (6) has to swap the factors. The library does not count the permutations of $n$ points by their number of cycles, so eq. 1.3.3(21) would first need the bijection with left-to-right minima of eq. 1.3.3(20). The MIX programs and their running times lie outside any formal model, and their time formulas rest on the counting arguments of the analyses.

### Notes and history

Cycle notation and the product of permutations are older than the machine algorithms of this section, and the section uses them to show how a program can work on symbolic data, with repeated scans in one case and with a table in the other. The two algorithms trade time for space: Algorithm A needs no table and takes time proportional to the product of the number of names and the number of cards, so quadratic in the size of the input in the worst case, while Algorithm B needs a table and is faster.

The in-place inversion has a long literature. The book credits Algorithm I to B.-C. Huang (1981) and Algorithm J to J. Boothroyd. The mean chain length of Algorithm J gives $(n+1)H_n - n$, an example in which a harmonic number comes out of a simple expected value.

The numbers $\left[{n \atop k}\right]$ are named after J. Stirling, who studied them in the Methodus differentialis (1730). Inclusion and exclusion appears in the Doctrine of Chances of A. de Moivre (1718). The matching problem, which asks for the chance that a permutation has no fixed point, was studied by P. R. de Montmort ten years earlier, in his essay on games of chance of 1708.
