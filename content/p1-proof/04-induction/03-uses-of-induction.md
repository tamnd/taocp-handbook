---
title: Induction on other quantities
sources: [Vel19, LLM18]
reads_with: [Vel19:6.1, Vel19:6.2, LLM18:6.1, LLM18:6.2]
requires: [P1.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Induction on other quantities

### Statement

Most of the claims that a programmer needs to prove by induction have no index $n$ in them. They are about finite sets, about boards, about lines in the plane, or about what a loop has done. The principle still applies, because each of these has a natural number attached to it: the number of elements, the side of the board, the number of lines, the number of passes. The method is the same: choose a *size* $n$ that is a natural number, prove the claim for the smallest size, and prove it for size $k + 1$ from size $k$.

**Definition P1.4.24 (induction on a size).** Let $\mathcal C$ be a class of objects, each with a size $|X| \in \mathbb N$. To prove that every object of $\mathcal C$ has a property, prove for each $n$ the statement $P(n)$: *every object of size $n$ has the property*. The proof by induction on $n$ has a base case, usually $n = 0$ or $n = 1$, and a step that builds an object of size $k + 1$ from one of size $k$, or *takes one apart*.

The step that takes an object apart has a hidden requirement: every object of size $k + 1$ must have a smaller piece to which the hypothesis applies. The proof must say why.

The first example counts subsets. Singling out one element splits the subsets into two equal families, and that is the whole step.

**Example P1.4.25 (the number of subsets).** Claim: a set with $n$ elements has $2^n$ subsets. Base: the empty set has one subset, itself, and $2^0 = 1$. Step: let $A$ have $k + 1$ elements and choose $a \in A$. The subsets of $A$ are of two kinds, those that do not contain $a$ and those that do. The first kind are the subsets of $A \setminus \{a\}$, which has $k$ elements, so there are $2^k$ of them. The second kind correspond one-to-one with the first kind: a subset $S$ that contains $a$ goes to $S \setminus \{a\}$. So there are $2^k$ of them too, and $2^k + 2^k = 2^{k+1}$ in all. For $n = 5$ the count is $2^5 = 32$.

Lean: `Finset.card_powerset : (Finset.powerset s).card = 2 ^ s.card` (Mathlib).

**Example P1.4.26 (the handshakes).** Claim: among $n$ people, if each two shake hands once, there are $n(n - 1)/2$ handshakes. Base: $n = 1$ has $0 = 1 \cdot 0/2$. Step: add a person to a group of $k$. The new person shakes hands with each of the $k$, so there are $k$ new handshakes, and $k(k - 1)/2 + k = (k + 1)k/2$. For $n = 10$ the count is $45$, and for $n = 20$ it is $190$.



**Example P1.4.27 (the regions of the plane).** Claim: $n$ lines in the plane, no two parallel and no three through a point, divide the plane into $(n^2 + n + 2)/2$ regions. Base: $n = 0$ gives $1$ region. Step: add a line $\ell$ to $k$ lines. The line $\ell$ meets each of the $k$ lines in a point, and these $k$ points are different, since no three lines are concurrent. They divide $\ell$ into $k + 1$ pieces, and each piece divides a region of the old picture in two. So the number of regions grows by $k + 1$: $(k^2 + k + 2)/2 + k + 1 = (k^2 + 3k + 4)/2 = ((k + 1)^2 + (k + 1) + 2)/2$. The numbers for $n = 0, \dots, 5$ are $1, 2, 4, 7, 11, 16$.

The tiling of a board is the best-known case where induction gives a construction and not only a count. The proof builds the tiling for side $2^{k+1}$ out of four tilings of side $2^k$, and the trick is to create the missing cells that the hypothesis needs.

**Theorem P1.4.28 (tiling).** For every $n \ge 0$, a square board of side $2^n$ with one cell removed can be covered without overlap by L-shaped pieces of three cells. The number of pieces is $(4^n - 1)/3$.

*Proof.* The idea is to cut the board into four quarters and to arrange that each quarter is again a board with one cell removed, so that the hypothesis applies to all four. Base: $n = 0$. The board has one cell, which is removed, and no piece is needed. Step: take a board of side $2^{k+1}$ with one cell removed. Cut it into four boards of side $2^k$. One quarter contains the removed cell. Place one L-piece at the center of the board so that it covers one cell of each of the three other quarters, the cell next to the center. Now each quarter is a board of side $2^k$ with one cell removed (the removed cell or the cell of the piece). By the hypothesis each can be tiled. The number of pieces is $4 \cdot (4^k - 1)/3 + 1 = (4^{k+1} - 1)/3$. $\square$

The counting formula is consistent, since $4^n - 1$ is divisible by $3$ (Exercise 3 of Section 1). The side $2^n$ cannot be replaced by an arbitrary side. For the side $3$ the board has $8$ cells after the removal, which is not a multiple of $3$, and the same holds for the side $6$, which leaves $35$. For the side $5$ the board has $24$ cells, a multiple of $3$, and yet an exhaustive search over all $25$ choices of the removed cell shows that only $9$ of them leave a board that can be tiled.

Loops are the case that matters most for the rest of the book. A loop does the same thing repeatedly, so its behavior is an induction on the number of repetitions.

**Definition P1.4.29 (a loop's passes).** A *pass* of a loop is one execution of its body. A claim about the state after $k$ passes is proved by induction on $k$: the base is the state before the first pass, and the step shows that one more pass takes a state with the property to a state with the property.

**Example P1.4.30 (the loop for the squares).** Consider the loop, with $s \gets 0$, $t \gets 1$ at the start, whose body is: $s \gets s + t$; $t \gets t + 2$. Claim: after $k$ passes, $s = k^2$ and $t = 2k + 1$. Base: $k = 0$, $s = 0$, $t = 1$. Step: if $s = k^2$ and $t = 2k + 1$ before a pass, then after it $s = k^2 + 2k + 1 = (k + 1)^2$ and $t = 2k + 3 = 2(k + 1) + 1$. After $10$ passes $s = 100$ and $t = 21$. The loop gives the squares by additions only, and it is the loop form of Example P1.4.3.

**Example P1.4.31 (the product by additions).** Let a loop start with $r \gets 0$, $j \gets 0$, and let its body be $r \gets r + a$; $j \gets j + 1$, repeated while $j < b$. Claim: after $k$ passes $r = ka$ and $j = k$. The proof is the same. When the loop stops, $j = b$, so $r = ab$. This is the first instance of the method of invariants of Chapter 8: a statement that holds after every pass, and with the exit test gives the result.

### Proof

An induction on a size has three data: the *class*, the *size* and the *decomposition*. The decomposition is the step. In the examples above it is: remove an element of a set, remove a person from a group, remove a line, cut a board in four, or take one pass of a loop. A decomposition must be *total*: every object of size $k + 1$ must have it. For the lines it is the removal of any line, and the picture of the $k$ remaining lines still satisfies the assumptions (no two parallel, no three concurrent). For the board it is the cutting in four equal parts, which needs the side to be even.

The usual source of false proofs is a mistake in the choice of the class. A proof for lines that adds a line to a picture of $k$ lines must be sure that every picture of $k + 1$ lines can be obtained in this way, and the order in which the lines are added must not matter.

### Examples



**Example P1.4.32 (a false proof: all points are on one line).** Claim: any $n$ points in the plane lie on one line. Base: $n = 1$ and $n = 2$ are true. Step: take $k + 1$ points, with the hypothesis for $k$. The first $k$ lie on a line $\ell$ and the last $k$ lie on a line $\ell'$. The two lines share $k - 1$ points, so they are equal if $k - 1 \ge 2$, and all the points are on one line. The error is at $k = 2$, with three points: the two lines share only one point, so they need not be equal. The proof has a gap at the first step beyond the base $n = 2$, and the claim is false for three points that are not collinear.

**Example P1.4.33 (the colored map).** Claim: the regions into which $n$ lines divide the plane can be colored with two colors so that regions that share a side have different colors. Base: no line, one region. Step: add a line $\ell$ to a picture that is colored. Reverse all the colors on one side of $\ell$. A side that lies on $\ell$ now separates regions of different colors (they had the same color before, as they were one region), and a side not on $\ell$ separates two regions on the same side of $\ell$, whose colors were different and are still different (both reversed or both kept).

**Example P1.4.34 (the sum of the digits).** Claim: a number written in base $10$ is congruent to the sum of its digits modulo $9$. Take the size to be the number of digits $n \ge 1$. Base: a number of one digit is its own digit sum. Step: a number with $k + 1$ digits has the form $10m + d$ with $m$ of $k$ digits and $d$ a digit. Since $10 \equiv 1 \pmod 9$, $10m + d \equiv m + d$, and $m$ is congruent to its digit sum. For $2024$: $2 + 0 + 2 + 4 = 8$ and $2024 = 9 \cdot 224 + 8$.

### Exercises

Exercises 1, 2, 6 and 8 are counts by induction on the size, 3 and 4 are loop traces, 5 and 9 return to the geometric examples, 7 uses the digit sum, and 10 asks which step of a false proof breaks.

1. [10] Prove by induction on $n$ that a set with $n$ elements has $2^n$ subsets, and find the number of subsets of $\{1, \dots, 8\}$ that have an even number of elements.
2. [12] Prove that among $n$ people there are $n(n - 1)/2$ pairs, by induction on $n$, and find the number of diagonals of a convex polygon with $n$ sides, $n(n - 3)/2$.
3. [14] Run by hand the loop of the example for the squares for $5$ passes and give $s$ and $t$ after each pass.
4. [15] A loop starts with $x \gets 1$ and does $x \gets 2x$ in each pass. Prove that after $k$ passes $x = 2^k$. Change the body to $x \gets x + x$ and prove again.
5. [15] Prove that $n$ lines in general position divide the plane into $(n^2 + n + 2)/2$ regions, and find the greatest number of regions for $20$ lines.
6. [M18] Prove that the number of integers of $n$ digits in base $10$ (the first digit not $0$) is $9 \cdot 10^{n-1}$ for $n \ge 1$, by induction on $n$.
7. [M20] Prove that every number of $n$ digits in base $10$ is congruent modulo $9$ to its digit sum. Use it to show that $9 \mid 123456789$, and to find the remainder of $2^{20} = 1048576$ modulo $9$.
8. [M22] Prove that a knockout tournament of $n \ge 1$ players ends with exactly $n - 1$ matches, by induction on $n$ (each match removes one player).
9. [M24] Show that the tiling theorem does not hold for a board with one cell removed of side $3$ or $6$, by counting cells. Describe the placement of the five pieces that tile a board of side $4$ with one corner cell removed.
10. [M25] Find the error in the following proof that every set of $n$ people have the same age: base $n = 1$; step: remove one person, apply the hypothesis; remove another person, apply it; the two groups of $k$ share people, so all have the same age. At which $k$ does the step fail?

### Lean

For a claim about a finite set, Mathlib's induction principle on finsets plays the role of induction on the number of elements: it gives the case of the empty set and the case of a set with one more element inserted. The count of subsets and the size of an insertion are lemmas of the library, and they carry the two steps of Example P1.4.25 in Lean. The tiling theorem is a geometric construction and is not proved in Lean here.

### Notes and history

The count of regions of the plane by lines is the first case of a family of results in the geometry of arrangements, and the tiling by L-pieces of a board with one cell removed is due to Golomb (1954), who used the problem to show how a proof by induction can give a construction. The false proof that all people have the same age is a variant of the horses of Chapter 3. Chapter 8 returns to the induction on the number of passes of a loop, which is the form that TAOCP Section 1.2.1 uses for its proofs of algorithms.
