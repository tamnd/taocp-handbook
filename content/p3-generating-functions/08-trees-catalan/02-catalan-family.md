---
title: The Catalan family and its bijections
follows: "2.2.1"
sources: [GKP94, Knu97]
reads_with: [GKP94:5.4, GKP94:7.5]
requires: [P2.1, P3.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The Catalan family and its bijections

### Statement

Theorem B of Section 3.3 shows that Dyck paths, triangulations and binary trees are counted by the same numbers, because each satisfies the same recurrence. A recurrence gives equal counts but no map from one set to the other, and a map is what a programmer needs: an algorithm that generates triangulations can be driven by a generator of Dyck paths only if there is a way to turn one into the other. Every map below comes from the same device, the decomposition at the root of a tree, and so every proof that a map is one to one and onto is the same induction on the size.

The paths come first, because they are the easiest to handle by hand. Write $U$ for a step up and $D$ for a step down.

**Definition P3.8.38 (Dyck word).** A *Dyck word* of *semilength* $n$ is a word of $n$ letters $U$ and $n$ letters $D$ such that every prefix has at least as many $U$'s as $D$'s. The *height* after $j$ steps is the number of $U$'s minus the number of $D$'s among the first $j$ letters.

Lean: Mathlib has `DyckWord`, with `DyckWord.semilength` (proved in Mathlib).

A Dyck word is a path from height $0$ to height $0$ that never goes below $0$. It is also a well-formed string of brackets, with $U$ for an opening and $D$ for a closing bracket.

**Example P3.8.39.** The Dyck words of semilength $2$ are $UDUD$ and $UUDD$. The word $UDDU$ has two $U$'s and two $D$'s but is not a Dyck word, since its height is $-1$ after three steps.

**Example P3.8.40.** The five Dyck words of semilength $3$ are $UDUDUD$, $UDUUDD$, $UUDDUD$, $UUDUDD$ and $UUUDDD$. With $U$ for an opening and $D$ for a closing bracket these are $()()()$, $()(())$, $(())()$, $(()())$ and $((()))$.

Every non-empty Dyck word has a first return to height $0$, and cutting there splits it into two Dyck words. This is the cutting at the root that all the correspondences use.

**Lemma P3.8.41 (the first return).** Every non-empty Dyck word $w$ can be written in exactly one way as $w = U\,x\,D\,y$ with Dyck words $x$ and $y$. The $D$ shown is the first letter of $w$ that brings the height back to $0$, and $\operatorname{semilength}(w) = 1 + \operatorname{semilength}(x) + \operatorname{semilength}(y)$.

Lean: Mathlib has the first return and the two parts, `DyckWord.firstReturn`, `DyckWord.insidePart` and `DyckWord.outsidePart`, with `DyckWord.nest_insidePart_add_outsidePart` (proved in Mathlib).

**Example P3.8.42.** For $UUDUDD\,UD$ the height first returns to $0$ after six steps, so $x = UDUD$ and $y = UD$.

**Example P3.8.43.** For $UDUUDD$ the first return is at step $2$, so $x$ is empty and $y = UUDD$.

Now the first correspondence, between the trees of Section 8.1 and the words.

**Theorem P3.8.44 (binary trees and Dyck words).** Define $\varphi$ on binary trees by $\varphi(\varnothing) = \varepsilon$, the empty word, and $\varphi(L, R) = U\,\varphi(L)\,D\,\varphi(R)$. Then $\varphi$ is a one-to-one map of the binary trees of size $n$ onto the Dyck words of semilength $n$.

Lean: Mathlib has `DyckWord.equivTreesOfNumNodesEq`, a bijection of the Dyck words of semilength $n$ with the binary trees with $n$ nodes, built by the same first-return decomposition (proved in Mathlib); the project does not state it.

In words, $\varphi$ writes $U$ when a node is entered, goes through its left subtree, writes $D$, and goes through its right subtree. The right subtree is the part that follows the first return.

**Example P3.8.45.** For $(\bullet, \bullet)$ with $\varphi(\bullet) = UD$ the word is $U\,UD\,D\,UD = UUDDUD$. For the chain $((\bullet, \varnothing), \varnothing)$ the word is $UUUDDD$, and for the chain $(\varnothing, (\varnothing, \bullet))$ it is $UDUDUD$.

**Example P3.8.46.** The word $UUDUDD$ has $x = UDUD$ and an empty $y$, so $x$ corresponds to the tree with $\varphi = UDUD$, which is $(\varnothing, \bullet)$, and the tree of the word is $((\varnothing, \bullet), \varnothing)$.

Products need parentheses once there are three factors, and the number of ways is again $C_n$.

**Definition P3.8.47 (bracketing).** A *bracketing* of the product $x_0x_1\cdots x_n$ of $n + 1$ factors is defined as follows. A single factor is a bracketing. If $A$ is a bracketing of $x_0\cdots x_k$ and $B$ is a bracketing of $x_{k+1}\cdots x_n$, then $(A\,B)$ is a bracketing of $x_0 \cdots x_n$. The order of the factors never changes.

**Example P3.8.48.** The bracketings of $abc$ are $((ab)c)$ and $(a(bc))$.

**Example P3.8.49.** The bracketings of $abcd$ are $(((ab)c)d)$, $((a(bc))d)$, $((ab)(cd))$, $(a((bc)d))$ and $(a(b(cd)))$, five in all. The outermost pair of brackets is always written.

**Theorem P3.8.50 (binary trees and bracketings).** Define $\beta$ on binary trees by $\beta(\varnothing) = $ a single factor and $\beta(L, R) = (\beta(L)\,\beta(R))$, where the factors are $x_0, x_1, \dots$ in order from left to right. Then $\beta$ is a one-to-one map of the binary trees of size $n$ onto the bracketings of $n + 1$ factors.

Lean: no statement in the project (not yet stated).

The empty subtrees are the factors, read from left to right, and the nodes are the multiplications. The leaves of the extended tree of Section 8.1 carry the letters.

**Example P3.8.51.** The tree $((\bullet, \varnothing), \varnothing)$ has four empty subtrees, from left to right, and $\beta$ gives $(((ab)c)d)$. The tree $(\bullet, \bullet)$ gives $((ab)(cd))$.

**Example P3.8.52.** The tree $(\varnothing, ((\varnothing, \bullet), \varnothing))$ has the size $4$ and gives a bracketing of five factors, namely $(a((b(cd))e))$.

For a polygon the objects are cuttings into triangles. Number the vertices of a convex polygon $0, 1, \dots, n+1$ in order, so that the polygon has $n + 2$ vertices and $n \ge 1$. A *diagonal* joins two vertices that are not neighbours. Two diagonals $\{a, b\}$ and $\{c, d\}$ with $a < b$ and $c < d$ *cross* if $a < c < b < d$ or $c < a < d < b$; diagonals that share a vertex do not cross.

**Definition P3.8.53 (triangulation).** A *triangulation* of the polygon is a set of pairwise non-crossing diagonals that is not contained in a larger such set.

Lean: no statement in the project (not yet stated).

The diagonals of a triangulation cut the polygon into triangles. This is the usual picture, and the theorem on triangulations and binary trees below shows that the definition by maximal sets gives the same count, $n - 1$ diagonals and $n$ triangles.

**Example P3.8.54.** The square has two triangulations, $\{\{0,2\}\}$ and $\{\{1,3\}\}$. The set $\{\{0,2\},\{1,3\}\}$ has crossing diagonals, and the empty set is not maximal.

**Example P3.8.55.** The pentagon has five triangulations, $\{\{0,2\},\{0,3\}\}$, $\{\{0,2\},\{2,4\}\}$, $\{\{1,3\},\{1,4\}\}$, $\{\{1,3\},\{0,3\}\}$ and $\{\{2,4\},\{1,4\}\}$, each a pair of diagonals from one vertex, the vertex $0$, $2$, $1$, $3$ and $4$ in turn. So every triangulation of the pentagon is a fan of two diagonals from one vertex, and there is one for each vertex.

**Theorem P3.8.56 (binary trees and triangulations).** Let a triangulation $D$ of the polygon with vertices $i < i+1 < \dots < j$ be given, with base $\{i, j\}$. If $j = i + 1$ the polygon is a single side and $\psi(D) = \varnothing$. Otherwise there is exactly one vertex $k$ with $i < k < j$ such that each of $\{i, k\}$ and $\{k, j\}$ is a side of the polygon or a diagonal of $D$. Let $D'$ be the diagonals of $D$ with both ends in $\{i, \dots, k\}$ and $D''$ those with both ends in $\{k, \dots, j\}$, in both cases leaving out $\{i,k\}$ and $\{k,j\}$, and put $\psi(D) = (\psi(D'), \psi(D''))$. Then $\psi$ is a one-to-one map of the triangulations of the $(n+2)$-gon onto the binary trees of size $n$, and every such triangulation has $n - 1$ diagonals.

Lean: no statement in the project (not yet stated).

The side $\{0, n+1\}$ is the root edge. Every triangulation has a triangle on it, with a third vertex $k$, and the two polygons that remain on its two sides are triangulated independently. The vertex $k$ plays the part of the root, the left polygon is the left subtree and the right polygon is the right subtree.

**Example P3.8.57.** For the pentagon and $D = \{\{0,2\},\{0,3\}\}$ the base is $\{0, 4\}$ and $k = 3$, since $\{0,3\}$ is a diagonal and $\{3,4\}$ a side. The left polygon $0, 1, 2, 3$ has base $\{0,3\}$ and the diagonal $\{0,2\}$, which gives $k = 2$, a left polygon $0, 1, 2$ with the tree $\bullet$ and a right polygon that is the side $\{2,3\}$. The right polygon of the first step is the side $\{3,4\}$. So $\psi(D) = ((\bullet, \varnothing), \varnothing)$.

**Example P3.8.58.** For $D = \{\{1,3\},\{1,4\}\}$ the base $\{0,4\}$ has $k = 1$, since $\{0,1\}$ is a side and $\{1,4\}$ is a diagonal, and the left polygon is the side $\{0,1\}$. The right polygon $1, 2, 3, 4$ has base $\{1,4\}$ and $k = 3$, since $\{1,3\}$ is a diagonal and $\{3,4\}$ a side; its left polygon $1, 2, 3$ gives $\bullet$. So $\psi(D) = (\varnothing, (\bullet, \varnothing))$.

The last family, the permutations that one stack can sort, comes from a machine, and the count of the permutations that it can handle is again $C_n$. A *stack* holds numbers; *pushing* puts the next number of the input on the top, and *popping* moves the top number to the output.

**Definition P3.8.59 (stack-sortable permutation).** A permutation $\pi = \pi_1\pi_2\cdots\pi_n$ of $\{1, \dots, n\}$ is *stack-sortable* if there is a sequence of $n$ pushes of $\pi_1, \dots, \pi_n$ in this order, interleaved with pops, that empties the stack and produces the output $1, 2, \dots, n$. Writing $U$ for a push and $D$ for a pop, the sequence is the *sorting word* of $\pi$.

Lean: no statement in the project (not yet stated).

**Example P3.8.60.** The permutation $312$ is stack-sortable: push $3$, push $1$, pop $1$, push $2$, pop $2$, pop $3$, with the sorting word $UUDUDD$. The permutation $231$ is not: push $2$, push $3$, and now $1$ cannot be reached without popping $3$, which would come out before $1$.

**Example P3.8.61.** The identity $12\cdots n$ has the sorting word $(UD)^n$: each number is pushed and popped at once. The reversal $n\cdots 21$ has the word $U^nD^n$.

The sorting word of a stack-sortable permutation is unique, and every Dyck word is the sorting word of one permutation. To see the permutation of a word, match each $D$ with the nearest unmatched $U$ before it, as in brackets.

**Theorem P3.8.62 (Dyck words and stack-sortable permutations).** For a Dyck word $w$ of semilength $n$ let $\sigma(w)$ be the permutation whose $i$th entry is $k$ if the $i$th $U$ of $w$ is matched with the $k$th $D$ of $w$. Then $\sigma$ is a one-to-one map of the Dyck words of semilength $n$ onto the stack-sortable permutations of $\{1, \dots, n\}$, and $w$ is the sorting word of $\sigma(w)$. So there are $C_n$ stack-sortable permutations of $n$ numbers.

Lean: no statement in the project (not yet stated).

The stack makes the matching: a pop removes the most recent push that is still on the stack, which is exactly what bracket matching does. The only thing to prove is that the sorting word cannot be chosen in two ways.

**Example P3.8.63.** For $w = UUDUDD$ the $D$'s match the $U$'s as follows: the first $D$ matches the second $U$, the second $D$ matches the third $U$, and the third $D$ matches the first $U$. The entries are $3, 1, 2$, so $\sigma(w) = 312$, as in the example above.

**Example P3.8.64.** For $w = UDUUDD$ the first $D$ matches the first $U$, the second $D$ the third $U$, and the third $D$ the second $U$. The entries are $1, 3, 2$ and $\sigma(w) = 132$.

Which permutations can be sorted is easier to read from the permutation than from the word. A permutation *contains the pattern $231$* if it has three entries $\pi_i, \pi_j, \pi_k$ with $i < j < k$ and $\pi_k < \pi_i < \pi_j$, and otherwise it *avoids* $231$.

**Theorem P3.8.65 (stack-sortable permutations avoid 231).** A permutation is stack-sortable if and only if it avoids the pattern $231$.

Lean: no statement in the project (not yet stated).

A pattern $231$ means that the entry $b$ is followed by a larger entry $c$ and then by a smaller entry $a$. The machine needs $a$ out first, then $b$, then $c$, and $c$ sits on top of $b$ when $a$ comes in.

**Example P3.8.66.** The permutations of $\{1, 2, 3\}$ are the six words $123, 132, 213, 231, 312, 321$, and only $231$ contains the pattern, so five are stack-sortable.

**Example P3.8.67.** The permutation $4\,1\,3\,2$ avoids $231$: its entry $4$ has nothing larger after it, and $1$ has nothing smaller after it, and $3\,2$ is a descent. Its sorting word is $UUDUUDDD$.

Section 2.2.1 of TAOCP asks the inverse question: which permutations does a stack *produce* from the input $1, 2, \dots, n$? The answer is again $C_n$, and the permutations are the inverses of those above.

**Corollary P3.8.68 (the permutations produced by a stack).** The permutations that a stack produces from the input $1, 2, \dots, n$ are the inverses of the stack-sortable permutations, and they are those that avoid the pattern $312$. There are $C_n$ of them.

Lean: no statement in the project (not yet stated).

Sorting a permutation and producing one are the same machine run with the words fixed and the data exchanged.

**Example P3.8.69.** From the input $1, 2, 3$ the word $UUDUDD$ produces the output $2\,3\,1$: push $1$, push $2$, pop $2$, push $3$, pop $3$, pop $1$. It is the inverse of $312$, the permutation that this word sorts.

**Example P3.8.70.** The permutation $3\,1\,2$ contains the pattern $312$, and no stack can produce it: $3$ would have to come out first, so $1$ and $2$ are on the stack with $2$ above $1$ and they come out as $2, 1$.

The five families are now linked, and the table for $n = 3$ lists the same five objects in each of them.

**Example P3.8.71 (the family for $n = 3$).** In the order of the first column the objects correspond under $\varphi$, $\beta$, $\psi$ and $\sigma$.

| tree | Dyck word | bracketing | triangulation of the pentagon | sortable permutation |
|---|---|---|---|---|
| $(\varnothing, (\varnothing, \bullet))$ | $UDUDUD$ | $(a(b(cd)))$ | $\{1,4\},\{2,4\}$ | $123$ |
| $(\varnothing, (\bullet, \varnothing))$ | $UDUUDD$ | $(a((bc)d))$ | $\{1,3\},\{1,4\}$ | $132$ |
| $(\bullet, \bullet)$ | $UUDDUD$ | $((ab)(cd))$ | $\{0,2\},\{2,4\}$ | $213$ |
| $((\varnothing, \bullet), \varnothing)$ | $UUDUDD$ | $((a(bc))d)$ | $\{0,3\},\{1,3\}$ | $312$ |
| $((\bullet, \varnothing), \varnothing)$ | $UUUDDD$ | $(((ab)c)d)$ | $\{0,2\},\{0,3\}$ | $321$ |

**Corollary P3.8.72 (the Catalan family).** For every $n \ge 0$ the following sets have $C_n$ elements and are in one-to-one correspondence by the maps above: the binary trees of size $n$, the Dyck words of semilength $n$, the bracketings of $n + 1$ factors, the triangulations of the polygon with $n + 2$ vertices (for $n \ge 1$) and the stack-sortable permutations of $\{1, \dots, n\}$.

Lean: for the trees and the Dyck words see `DyckWord.card_dyckWord_semilength_eq_catalan` (proved in Mathlib); the other families are not yet stated.

**Example P3.8.73.** For $n = 4$ each of the five sets has $C_4 = 14$ elements: $14$ trees, $14$ Dyck words of length $8$, $14$ bracketings of five factors, $14$ triangulations of a hexagon and $14$ permutations of $\{1,2,3,4\}$ that avoid $231$.

**Example P3.8.74.** The identity word $(UD)^n$, the tree $(\varnothing, (\varnothing, \cdots))$ with all subtrees on the right, the bracketing $(x_0(x_1(\cdots)))$ and the identity permutation are all the same object, the one in which nothing is ever stored.

### Proof

The first-return lemma: let $w$ be a non-empty Dyck word. The first letter is $U$, since otherwise the height would be $-1$ after one step. The word ends at height $0$ after $2n$ steps with $n \ge 1$, so the height returns to $0$ at some step; let it be the first time, after $j$ steps, and let $y$ be the rest. The letter at step $j$ is $D$, since the height came down to $0$. Write $w = U\,x\,D\,y$ with $x$ the letters from step $2$ to step $j - 1$. The heights of $w$ are $\ge 1$ at steps $1, \dots, j - 1$, so the heights of $x$, counted from the height $1$ after the $U$, are $\ge 0$ and end at $0$, which makes $x$ a Dyck word. The word $y$ starts at height $0$, and its heights are those of $w$, hence $\ge 0$, so it is a Dyck word. For uniqueness, if $w = U\,x'\,D\,y'$ with Dyck words $x'$ and $y'$, then the heights of $w$ inside $U\,x'\,D$ are $1$ plus a height of $x'$, so they are $\ge 1$ before the $D$ and $0$ at it, so this $D$ is the first return and $x' = x$, $y' = y$. The semilength is $1 + |x| + |y|$ by counting $U$'s. $\square$

For the theorem on trees and Dyck words, the proof is an induction on the size, and each step is the first-return lemma. First, $\varphi(T)$ is a Dyck word of semilength $\operatorname{size}(T)$: this is clear for $\varnothing$, and if $\varphi(L)$ and $\varphi(R)$ are Dyck words then the heights of $U\varphi(L)D\varphi(R)$ are $1$ plus a height of $\varphi(L)$ inside the first part, $0$ at the $D$, and the heights of $\varphi(R)$ after it, all $\ge 0$ and ending at $0$. Next, $\varphi$ is onto the Dyck words of semilength $n$ and one to one, by induction on $n$. For $n = 0$ the only Dyck word is $\varepsilon = \varphi(\varnothing)$ and the only tree is $\varnothing$. For $n > 0$ a Dyck word $w$ is $U\,x\,D\,y$ in exactly one way with $|x| + |y| = n - 1$. By the induction hypothesis there is exactly one tree $L$ with $\varphi(L) = x$ and exactly one tree $R$ with $\varphi(R) = y$, so $(L, R)$ is the only tree with $\varphi(L, R) = w$: if $\varphi(L', R') = w$ then $U\varphi(L')D\varphi(R') = U\,x\,D\,y$ is a decomposition of the kind in the lemma, so $\varphi(L') = x$ and $\varphi(R') = y$. $\square$

The bracketings are handled in the same way. The map $\beta$ gives to a tree of size $n$ a bracketing of $n + 1$ factors, since the number of empty subtrees of a tree of size $n$ is $n + 1$ by Theorem P3.8.10. A bracketing of $x_0 \cdots x_n$ with $n \ge 1$ is $(A\,B)$ for exactly one $k$ and exactly one pair $(A, B)$ of bracketings of $x_0\cdots x_k$ and $x_{k+1}\cdots x_n$: after the opening bracket, $A$ is a single letter if a letter comes next, and otherwise the block that ends where the brackets opened after the first one balance for the first time, so $A$, and with it $k$ and $B$, can be read off the string. So the bracketings of $n+1$ factors correspond to the pairs of bracketings of $k + 1$ and $n - k$ factors, $0 \le k < n$, that is, to pairs of trees of sizes $k$ and $n - 1 - k$, and the induction on $n$ is as for $\varphi$. A single factor is the tree $\varnothing$. $\square$

For triangulations the central step is the apex of the base. Let the polygon have the vertices $i < \dots < j$ with $j \ge i + 2$, and let $D$ be a triangulation of it. Call a pair $\{a, b\}$ *present* if it is a side of the polygon other than the base, or a diagonal in $D$. The pairs $\{i, i+1\}$ and $\{j-1, j\}$ are sides. Let $K$ be the set of $k$ with $i < k < j$ for which $\{i, k\}$ is present; it contains $i + 1$. Let $k$ be the largest element of $K$. The pair $\{k, j\}$ is present. If $k = j - 1$ it is a side. Otherwise it is a diagonal, and suppose that it is not in $D$. By maximality of $D$ the set $D \cup \{\{k, j\}\}$ has a crossing, so some $\{a, b\} \in D$ crosses $\{k, j\}$, and since $b \le j$ this means $a < k < b < j$. If $a = i$ then $b \in K$ and $b > k$, contrary to the choice of $k$. If $a > i$ then $k \ge i + 2$, so $\{i, k\}$ is a diagonal in $D$, and it crosses $\{a, b\}$ because $i < a < k < b$, which is impossible. So $\{k, j\}$ is present. The vertex is unique: if $k < k'$ both had the property, then $\{i, k'\}$ and $\{k, j\}$ would be diagonals of $D$ (as $k' \ge i + 2$ and $k \le j - 2$) with $i < k < k' < j$, and they cross.

Next the two parts. Let $D$ be a triangulation and $k$ its apex. A diagonal $\{a, b\}$ of $D$ other than $\{i, k\}$ and $\{k, j\}$ has both ends in $\{i, \dots, k\}$ or both in $\{k, \dots, j\}$. Otherwise $a < k < b$ and $\{a, b\} \ne \{i, j\}$, so $a > i$ or $b < j$, and the diagonal crosses $\{i, k\}$ in the first case and $\{k, j\}$ in the second, and both of those are sides or lie in $D$. So $D$ is the union of $D'$, $D''$ and those of $\{i,k\}$, $\{k,j\}$ that are diagonals. The set $D'$ is a triangulation of the polygon $i, \dots, k$ with base $\{i, k\}$. It is non-crossing. If a diagonal $e$ of that polygon could be added to it, then $e$ could be added to $D$, since $e$ lies in $\{i, \dots, k\}$ and so crosses nothing in $D''$, nor $\{i,k\}$, nor $\{k,j\}$. The same holds for $D''$. Conversely let $k$ and triangulations $D'$, $D''$ of the two polygons be given and let $D$ be the union of $D'$, $D''$ and the pairs $\{i,k\}$, $\{k,j\}$ that are diagonals. Diagonals inside $\{i, \dots, k\}$ and inside $\{k, \dots, j\}$ cannot cross, and $\{i,k\}$, $\{k,j\}$ cross no diagonal of either polygon, so $D$ is non-crossing. It is maximal: a diagonal $\{a, b\}$ of the large polygon that crosses nothing in $D$ cannot have $a < k < b$, since it would cross $\{i,k\}$ if $a > i$ and $\{k,j\}$ if $b < j$, and $\{a, b\} \ne \{i, j\}$. So it lies inside one of the two vertex sets, and it is $\{i,k\}$ or $\{k,j\}$, which are in $D$, or a diagonal of a sub-polygon and then in $D'$ or $D''$ by their maximality. In the triangulation $D$ so built, both $\{i, k\}$ and $\{k, j\}$ are present, so its apex is $k$ by the uniqueness of the apex, and its two parts are $D'$ and $D''$ again. So $D \mapsto (k, D', D'')$ and this construction undo each other, and $D \mapsto (k, D', D'')$ is a bijection of the triangulations of the polygon onto the triples. Induction on $j - i$, as for $\varphi$, shows that $\psi$ is a one-to-one map onto the binary trees of size $j - i - 1$, the single side giving $\varnothing$.

For the count of diagonals let $x(s)$ be the number of diagonals of a triangulation of an $s$-gon, $s \ge 3$, and $x(2) = 0$ for a single side. The sub-polygons have $a = k - i + 1$ and $b = j - k + 1$ vertices, with $a + b = m + 1$ for the $m$-gon, and the diagonals of $D$ are those of $D'$ and $D''$ together with $\{i,k\}$ if $a \ge 3$ and $\{k,j\}$ if $b \ge 3$. If $a, b \ge 3$ the count is $(a - 3) + (b - 3) + 2 = m - 3$ by induction. If $a = 2$ and $b \ge 3$ it is $0 + (b - 3) + 1 = b - 2 = m - 3$, and the case $b = 2$ is the same. If $a = b = 2$ then $m = 3$ and the count is $0$. So $x(m) = m - 3$, which is $n - 1$ for $m = n + 2$. $\square$

The stack-sortable permutations come in three steps. First, a pop always removes the most recent push still on the stack, so in the word $w$ the $D$ that removes an element is the $D$ matched with the $U$ that pushed it. So if $w$ is run on the input $\sigma(w)$, the $k$th $D$ removes the element pushed by the $U$ it is matched with, which is the entry $k$ of $\sigma(w)$ by the definition. The output is $1, 2, \dots, n$, and the stack is empty at the end since the word is a Dyck word, so the stack is never popped when empty and the number of pops equals the number of pushes. So $\sigma(w)$ is a permutation (each $U$ is matched with one $D$ and the matching is one to one) that is stack-sortable with the word $w$. Second, the sorting word of a permutation is unique. Look at a moment of a sorting run, when the next number to be output is $m$. If the top of the stack is $m$ the next letter must be $D$: a push would put another number $x \ne m$ above $m$, and $x$ would have to leave first, but then $x$ is output before $m$, which is wrong. If the top is not $m$, the next letter must be $U$, since a pop would output a number other than $m$. So each step of a run is forced by the stack and by $m$, and there is at most one sorting word. Third, the map $\sigma$ is onto and one to one. If $\pi$ is stack-sortable with the word $w$, then by the first step $\sigma(w)$ is run with the word $w$ to the output $1, \dots, n$, and the $k$th $D$ removes the entry $k$; for $\pi$ the same is true, so for every $i$ the $i$th push in $\pi$ is the number $k$ that the matched $D$ pops, which is $\sigma(w)_i$. So $\pi = \sigma(w)$, and $\sigma$ is onto. If $\sigma(w) = \sigma(w')$ then both $w$ and $w'$ are sorting words of the same permutation, so $w = w'$ by uniqueness. $\square$

For the pattern theorem, suppose first that a stack-sortable $\pi$ contains the pattern, with $\pi_i = b$, $\pi_j = c$, $\pi_k = a$, $i < j < k$ and $a < b < c$. The output has $a$ before $b$ before $c$. When $a$ is pushed, $b$ and $c$ have been pushed and have not left, since both are output after $a$, and $c$ is above $b$ because it was pushed later. Then $c$ must leave before $b$, but $b$ is output before $c$. So a permutation with the pattern is not stack-sortable.

For the other direction let $\pi$ avoid the pattern, and run the forced rule: if the stack is not empty and its top is the smallest number $m$ not yet output, pop; otherwise push the next input number. Claim: in this run, every push puts a number on a larger one, so the stack always increases from the top down. Suppose that $x$ is pushed onto the top $t$. Then $t \ne m$, and $t > m$ since $m$ is the smallest number not yet output. The number $m$ is not on the stack, since it would lie below $t$, but the stack increases from the top down by induction and so $t < m$ would follow. So $m$ is in the input, at $x$ or after it. If $x = m$ then $x < t$. Otherwise, if $x > t$, then $t, x, m$ occur in this order in $\pi$ with $m < t < x$, which is the pattern. So $x < t$, and the claim holds. Each step of the run moves one number, so the run stops. It cannot stop with the input empty and a number left on the stack: the smallest number not yet output is then on the stack, and by the claim it is the top, so the rule pops. So the run outputs $1, 2, \dots, n$, and $\pi$ is stack-sortable. $\square$

For the permutations produced by a stack, run a Dyck word $w$ on the input $1, 2, \dots, n$ and let $\tau(w)$ be the output. The $i$th push puts the number $i$ on the stack. The $k$th pop removes the number pushed by the matched $U$, which is the $i$th $U$ with $\sigma(w)_i = k$, that is $i = \sigma(w)^{-1}(k)$. So $\tau(w) = \sigma(w)^{-1}$, and the permutations produced are the inverses of the stack-sortable ones. If $\pi_i = b$, $\pi_j = c$, $\pi_k = a$ with $i < j < k$ and $a < b < c$, then $\pi^{-1}$ has the values $k, i, j$ in the positions $a < b < c$, and $i < j < k$ makes this the pattern $312$. The same reading backwards turns a $312$ of $\pi^{-1}$ into a $231$ of $\pi$. So $\pi$ avoids $231$ if and only if $\pi^{-1}$ avoids $312$. $\square$

For the corollary on the family: the maps $\varphi$, $\beta$, $\psi$ and $\sigma \circ \varphi$ are one to one and onto, so all five sets have as many elements as the binary trees of size $n$, which is $C_n$ by Theorem P3.8.4. $\square$

### Examples

**Example P3.8.75 (the objects of one Dyck word).** Take $w = UUDUUDDD$, of semilength $4$. Its first return is at the last step, so $x = UDUUDD$ and $y = \varepsilon$. The word $x$ is $U\,\varepsilon\,D\,UUDD$ and $UUDD$ is $U\,UD\,D$, so the tree is $((\varnothing, (\bullet, \varnothing)), \varnothing)$ and the bracketing is $((a((bc)d))e)$. In the matching the first $D$ closes the second $U$, the second $D$ closes the fourth $U$, the third $D$ the third $U$ and the fourth $D$ the first $U$, so the entries in the order of the $U$'s are $4, 1, 3, 2$ and $\sigma(w) = 4132$, which avoids $231$. Undoing the apex rule on the hexagon with the base $\{0, 5\}$ gives $k = 4$ for the left tree of size $3$, so $\{0,4\}$ is a diagonal; on $0, \dots, 4$ the apex is $1$, the right polygon $1, \dots, 4$ has the diagonal $\{1, 4\}$, and its apex is $3$, which gives $\{1, 3\}$. The triangulation is $\{\{0,4\},\{1,4\},\{1,3\}\}$.

**Example P3.8.76 (a permutation that fails).** The permutation $2413$ contains $231$ in its entries $2, 4, 1$, so no sorting word exists. In the run of the forced rule the stack holds $2, 4$ (top last) after $1$ has been pushed and popped, the next number to output is $2$, and the top is $4$: a pop would output $4$, and pushing $3$ puts it on $4$, so $3$ would leave before $2$. The permutation $2143$ avoids $231$, and the run is push $2$, push $1$, pop, pop, push $4$, push $3$, pop, pop, with the word $UUDDUUDD$.

**Example P3.8.77 (the count for $n = 4$).** The $24$ permutations of $\{1,2,3,4\}$ contain $231$ in exactly $10$ cases, and the $14$ that avoid it have the sorting words that are the $14$ Dyck words of semilength $4$. The permutation $1432$ has the word $UDUUUDDD$, with the height $3$ after six steps; the permutation $4321$ has $UUUUDDDD$ and the height $4$.

### Exercises

Exercise 1 reads the objects off a word. Exercises 2 and 8 count words by shape. Exercises 3 and 4 find the recurrence of the Catalan numbers again by the first entry of a permutation. Exercise 5 counts triangulations of a special kind, exercise 6 the non-crossing partitions of a set, and exercise 7 asks which triangulations of a hexagon are the same after turning it.

1. [10] For $w = UDUUDUDD$ find the binary tree, the bracketing of five factors and the permutation $\sigma(w)$, and check that $\sigma(w)$ avoids $231$.
2. [M18] Show that the number of Dyck words of semilength $n \ge 1$ whose height never exceeds $2$ is $2^{n-1}$. In terms of the stack, these are the permutations that can be sorted when the stack holds at most two numbers.
3. [M20] Let $\pi$ be a permutation of $\{1, \dots, n\}$ that avoids $231$ and has $\pi_1 = k$. Show that the entries smaller than $k$ come before all entries larger than $k$, and deduce that the number of such $\pi$ is $C_{k-1}C_{n-k}$. Check the sum over $k$ for $n = 4$.
4. [M20] Show that the number of permutations of $\{1, \dots, n\}$ that avoid $132$ is $C_n$, by looking at the position of $n$.
5. [M20] Call a triangulation a *fan* if some vertex lies on all of its diagonals. Show that the $(n+2)$-gon has exactly $n + 2$ fans if $n \ge 3$, and find the number for $n = 1, 2$.
6. [M25] A *non-crossing partition* of $\{1, \dots, n\}$ is a partition into blocks such that no two blocks $A$ and $B$ have elements $a < b < c < d$ with $a, c \in A$ and $b, d \in B$. Show that the number of these is $C_n$ by splitting off the block of $1$.
7. [M28] Rotating a regular hexagon by a multiple of $60$ degrees turns a triangulation into a triangulation. Show that the $14$ triangulations form exactly $4$ classes under these rotations, and give the sizes of the classes.
8. [08] Show that the number of Dyck words of semilength $n \ge 1$ that begin with $UU$ is $C_n - C_{n-1}$, and list them for $n = 3$.

### Lean

Mathlib defines `DyckWord` with `DyckWord.semilength` and the first return, defines `BinaryTree`, and proves the bijection `DyckWord.equivTreesOfNumNodesEq` between Dyck words of semilength $n$ and binary trees with $n$ nodes; the count is `DyckWord.card_dyckWord_semilength_eq_catalan`. The project states none of this, and the bracketings, the triangulations, the stack-sortable permutations and the pattern theorem are not formalised in Mathlib or in the project.

### Notes and history

Section 2.2.1 of TAOCP poses the stack problem, and its exercises give the count of the permutations that a stack produces and the pattern $312$ for them. Section 2.3.4.4 and the exercises of Section 2.3.1 give the other correspondences. The bracketings were counted by Catalan in 1838. Euler found the numbers for triangulations in a letter of 1751, and Segner gave the recurrence a few years later.

The characterisation of the sortable permutations by the forbidden pattern $231$ is the first case of the study of permutations that avoid a pattern. The other patterns of length three also have $C_n$ avoiders, and Exercise 4 is one case.
