---
title: Short vectors
sources: [GaGe13, Knu97b]
reads_with: [GaGe13:16]
requires: [P1, P6.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Short vectors

### Statement

The lattice $\{(s_1, s_2) \in \mathbb{Z}^2 : s_1 + 12 s_2 \equiv 0 \pmod{101}\}$ has the basis $(101, 0), (-12, 1)$, with lengths $101$ and about $12.04$, and its shortest vector is $(5, 8)$, of length about $9.43$. The basis hides the short vector, because $(5, 8) = (101, 0) + 8 (-12, 1)$ is a combination with a large coefficient. Finding the shortest vector from a bad basis is the problem of this section, and it has three parts: a way to measure how far a basis is from orthogonal, a guarantee that a short vector exists, and an algorithm that finds it.

The measure is the Gram-Schmidt process, which replaces the vectors of a basis, one by one, by their components orthogonal to the earlier ones. It produces orthogonal vectors that do not lie in the lattice, but they carry the determinant and bound every lattice vector from below.

**Definition P6.10.25 (Gram-Schmidt vectors).** Let $b_1, \dots, b_n$ be a basis of a lattice. Put $b_1^* = b_1$, and for $i = 2, \dots, n$ put $b_i^* = b_i - \sum_{j<i} \mu_{ij} b_j^*$ with $\mu_{ij} = (b_i \cdot b_j^*) / (b_j^* \cdot b_j^*)$ for $j < i$.

Each $b_i^*$ is $b_i$ with its projection onto the span of the earlier vectors taken away. So the numbers $\mu_{ij}$ are the coordinates that measure how far $b_i$ leans along the earlier directions.

**Example P6.10.26 (a basis in three dimensions).** For $b_1 = (2, 1, 0)$, $b_2 = (1, 2, 1)$ and $b_3 = (0, 1, 3)$ the process gives $b_1^* = (2, 1, 0)$, then $\mu_{21} = 4/5$ and $b_2^* = (1, 2, 1) - \frac45 (2, 1, 0) = (-\frac35, \frac65, 1)$, then $\mu_{31} = 1/5$ and $\mu_{32} = (b_3 \cdot b_2^*)/|b_2^*|^2 = (\frac65 + 3)/(\frac{14}5) = \frac32$, and $b_3^* = (0, 1, 3) - \frac15 (2, 1, 0) - \frac32 (-\frac35, \frac65, 1) = (\frac12, -1, \frac32)$. The squared lengths are $5$, $\frac{14}5$ and $\frac72$.

**Example P6.10.27 (a plane).** For $b_1 = (101, 0)$ and $b_2 = (-12, 1)$ the formula gives $b_1^* = (101, 0)$, $\mu_{21} = -12/101$ and $b_2^* = (-12, 1) + \frac{12}{101} (101, 0) = (0, 1)$. The Gram-Schmidt vector is short because the basis vector is nearly parallel to the first.

**Theorem P6.10.28 (Gram-Schmidt).** The vectors $b_1^*, \dots, b_n^*$ are nonzero and pairwise orthogonal, and for each $k$ the span of $b_1^*, \dots, b_k^*$ equals the span of $b_1, \dots, b_k$. Further $\det L = |b_1^*| \cdots |b_n^*|$.

Node: none · Lean: `InnerProductSpace.gramSchmidt_orthogonal`, from Mathlib

*Proof.* The idea is that $b_i^*$ is $b_i$ minus a combination of earlier $b_j^*$, so triangular algebra gives both the spans and the determinant. Induction on $i$. Suppose $b_1^*, \dots, b_{i-1}^*$ are nonzero, pairwise orthogonal and span the same space as $b_1, \dots, b_{i-1}$. For $k < i$ the dot product $b_i^* \cdot b_k^* = b_i \cdot b_k^* - \sum_{j<i} \mu_{ij} (b_j^* \cdot b_k^*) = b_i \cdot b_k^* - \mu_{ik} |b_k^*|^2 = 0$ by orthogonality of the earlier vectors and the definition of $\mu_{ik}$. The vector $b_i^*$ is not zero, since otherwise $b_i$ would be a combination of $b_1^*, \dots, b_{i-1}^*$, so of $b_1, \dots, b_{i-1}$, against independence. The span of $b_1^*, \dots, b_i^*$ is that of $b_1, \dots, b_i$ since $b_i$ and $b_i^*$ differ by an element of the span of the earlier vectors.

For the determinant, let $B^*$ be the matrix with the rows $b_i^*$. The definition says $B = M B^*$ with the lower triangular matrix $M$ whose diagonal is $1$ and whose entries below the diagonal are $\mu_{ij}$. So $\det B = \det B^*$. The product $B^* (B^*)^T$ is the diagonal matrix with the entries $|b_i^*|^2$, by orthogonality, so $(\det B^*)^2 = \prod |b_i^*|^2$. $\square$

**Example P6.10.29 (the determinant in three dimensions).** For the basis above, $5 \cdot \frac{14}5 \cdot \frac72 = 49$, so $\det L = 7$. The matrix with the rows $(2, 1, 0), (1, 2, 1), (0, 1, 3)$ has the determinant $2 (6 - 1) - 1 (3 - 0) + 0 = 7$.

**Example P6.10.30 (a plane again).** For the basis $(101, 0), (-12, 1)$ the lengths $|b_1^*| = 101$ and $|b_2^*| = 1$ multiply to $101$, and the determinant of the matrix is $101$.

The lengths $|b_i^*|$ bound from below the length of every nonzero vector of the lattice, and that is the first guarantee of the section.

**Lemma P6.10.31 (a lower bound).** Let $v \ne 0$ be a vector of $L$. Then $|v| \ge \min_i |b_i^*|$. More precisely, if $v = \sum c_i b_i$ and $k$ is the largest index with $c_k \ne 0$, then $|v| \ge |c_k| \, |b_k^*|$.

Node: none · Lean: not yet stated

*Proof.* Take the dot product with $b_k^*$. For $i < k$ the vector $b_i$ lies in the span of $b_1^*, \dots, b_i^*$, which is orthogonal to $b_k^*$, so $b_i \cdot b_k^* = 0$, and $b_k \cdot b_k^* = |b_k^*|^2$. So $v \cdot b_k^* = c_k |b_k^*|^2$. By the inequality of Cauchy and Schwarz, $|v| |b_k^*| \ge |c_k| |b_k^*|^2$, hence $|v| \ge |c_k| |b_k^*| \ge |b_k^*|$. $\square$

**Example P6.10.32 (the bound is not sharp).** The basis $(5, 0), (2, 1)$ has $b_1^* = (5, 0)$ and $b_2^* = (0, 1)$, so the bound says that no nonzero vector is shorter than $1$. The shortest vectors are $\pm (2, 1)$ and $\pm (-1, 2)$, of squared length $5$.

**Example P6.10.33 (the bound for the plane of residues).** For $(101, 0), (-12, 1)$ the bound is $1$, while the shortest vector $(5, 8)$ has length $\sqrt{89}$. A basis that is far from orthogonal gives a poor bound, and the algorithms of this section improve the basis until the bound is close to the truth.

**Corollary P6.10.34 (finitely many short vectors).** A ball of radius $R$ around the origin contains only finitely many points of $L$. So a lattice has a shortest nonzero vector, and the length $\lambda_1(L)$ of a shortest nonzero vector is a minimum.

Node: none · Lean: not yet stated

*Proof.* If $v = \sum c_i b_i$ has $|v| \le R$, then $v \cdot b_k^* = c_k |b_k^*|^2 + \sum_{i>k} c_i \mu_{ik} |b_k^*|^2$, since $b_i \cdot b_k^* = \mu_{ik} |b_k^*|^2$ for $i > k$ and $b_i \cdot b_k^* = 0$ for $i < k$. Hence $c_k = (v \cdot b_k^*)/|b_k^*|^2 - \sum_{i>k} c_i \mu_{ik}$ with $|v \cdot b_k^*| \le R |b_k^*|$. Take $k = n, n-1, \dots, 1$ in this order: $c_n$ lies in an interval of length $2R/|b_n^*|$, so it takes finitely many integer values, and given the values of $c_{k+1}, \dots, c_n$ the number $c_k$ lies in an interval of length $2R/|b_k^*|$. So there are finitely many integer vectors $c$. $\square$

**Example P6.10.35 (a count in a ball).** For the basis $(5, 0), (2, 1)$ and $R = \sqrt5$ the proof allows $c_2 = (v \cdot b_2^*)/1$ with $|c_2| \le \sqrt5$, so $c_2 \in \{-2, \dots, 2\}$, and for each $c_2$ an interval of length $2\sqrt5/5 < 1$ for $c_1$ centred at $-c_2 \mu_{21} = -\frac25 c_2$. The candidates number $5$ or fewer, and the lattice points of length at most $\sqrt5$ are $0$ and the four shortest vectors.

**Example P6.10.36 (the enumeration of a ball in the plane of residues).** For the basis $(101, 0), (-12, 1)$ and $R = \sqrt{89}$ the integer $c_2$ lies in $[-9.43, 9.43]$, so there are $19$ values, and for each of them a short interval for $c_1$ of length $2R/101 < 0.2$ that contains at most one integer. The shortest vector is found among at most $19$ candidates.

How short can the shortest vector be? A counting argument bounds it in terms of the determinant. Think of a lattice of determinant $D$ as a set of density $1/D$: a ball of volume greater than $2^n D$ is too large to avoid it. Two lemmas make this exact. The first uses the tiling of the preceding section.

**Lemma P6.10.37 (Blichfeldt).** Let $S \subset \mathbb{R}^n$ be a measurable set of volume greater than $\det L$. Then there are two different points $x, y \in S$ with $x - y \in L$.

Node: none · Lean: not yet stated

*Proof.* Let $P$ be the fundamental box. By the tiling theorem $S$ is the disjoint union of the sets $S \cap (v + P)$ over $v \in L$, and $S_v = (S \cap (v + P)) - v$ is a subset of $P$. Since $L$ is countable, the volumes add: $\sum_v \operatorname{vol}(S_v) = \operatorname{vol}(S) > \operatorname{vol}(P)$. If the sets $S_v$ were pairwise disjoint subsets of $P$, the sum would be at most $\operatorname{vol}(P)$. So two of them, $S_v$ and $S_w$ with $v \ne w$, have a common point $z$. Then $x = z + v$ and $y = z + w$ lie in $S$, and $x - y = v - w \in L$ is not zero. $\square$

**Example P6.10.38 (a set in the plane).** Let $L = \mathbb{Z}^2$ and let $S$ be the open disc of radius $0.6$ around $(0.5, 0.5)$, of area $\pi \cdot 0.36 \approx 1.131 > 1$. The lemma gives two points of $S$ with an integer difference. Indeed $(0.0, 0.5)$ and $(1.0, 0.5)$ are at distance $0.5$ and $0.5 < 0.6$ from the centre, so both lie in $S$, and their difference is $(-1, 0)$.

**Example P6.10.39 (a set that is too small).** The open unit square $(0, 1)^2$ has volume $1 = \det \mathbb{Z}^2$, and no two of its points differ by a nonzero integer vector, since both coordinates would have to differ by an integer less than $1$ in absolute value. So the hypothesis of the lemma cannot be weakened to volume at least $\det L$.

**Theorem P6.10.40 (Minkowski's convex body theorem).** Let $K \subset \mathbb{R}^n$ be convex, measurable and symmetric ($x \in K$ implies $-x \in K$). If $\operatorname{vol}(K) > 2^n \det L$, then $K$ contains a nonzero point of $L$. If $K$ is compact, then $\operatorname{vol}(K) \ge 2^n \det L$ is enough.

Node: none · Lean: `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`, from Mathlib

*Proof.* The set $S = \frac12 K$ has the volume $2^{-n} \operatorname{vol}(K) > \det L$. By Blichfeldt's lemma there are $x \ne y$ in $S$ with $x - y \in L$. Then $2x \in K$ and $2y \in K$, so $-2y \in K$ by symmetry, and the midpoint $\frac12 (2x - 2y) = x - y$ lies in $K$ by convexity. It is a nonzero lattice point.

For compact $K$ with $\operatorname{vol}(K) \ge 2^n \det L$, the body $(1 + \varepsilon) K$ has the volume $(1+\varepsilon)^n \operatorname{vol}(K) > 2^n \det L$ for every $\varepsilon > 0$, so it contains a nonzero point of $L$. The set $F_\varepsilon = ((1 + \varepsilon) K) \cap L \setminus \{0\}$ is finite, by the corollary on finitely many short vectors, since $K$ is bounded. The sets $F_\varepsilon$ are nonempty and decrease as $\varepsilon$ decreases, so for $\varepsilon = 1, \frac12, \frac13, \dots$ they are eventually all equal and have a point $v$ in common. For every $\varepsilon$ in the list, $v / (1 + \varepsilon) \in K$, and since $K$ is closed $v \in K$. $\square$

**Example P6.10.41 (a box).** Let $L = \mathbb{Z}^2$ and $K = (-1, 1) \times (-2, 2)$. The area of $K$ is $8 > 4 = 2^2 \det \mathbb{Z}^2$, so $K$ contains a nonzero point, and it does: $(0, 1)$. The compact box $[-1, 1]^2$ has the area $4 = 2^2 \det \mathbb{Z}^2$ exactly, so only the compact form applies, and the box holds the nonzero points $(\pm 1, 0)$ and $(0, \pm 1)$, all on its boundary.

**Example P6.10.42 (the factor $2^n$ cannot be improved).** The open cube $(-1, 1)^n$ is convex and symmetric, has volume exactly $2^n = 2^n \det \mathbb{Z}^n$, and contains no nonzero point of $\mathbb{Z}^n$.

Applied to a ball, the theorem bounds the shortest vector. Let $V_n = \pi^{n/2} / \Gamma(n/2 + 1)$ be the volume of the unit ball in $\mathbb{R}^n$, so $V_2 = \pi$ and $V_3 = 4\pi/3$.

**Corollary P6.10.43 (a short vector exists).** Every lattice $L \subset \mathbb{R}^n$ has $\lambda_1(L) \le 2 (\det L / V_n)^{1/n}$, and $\lambda_1(L) \le \sqrt n \, (\det L)^{1/n}$.

Node: none · Lean: not yet stated

*Proof.* For $r > 2 (\det L / V_n)^{1/n}$ the open ball of radius $r$ is convex and symmetric with the volume $V_n r^n > 2^n \det L$, so it contains a nonzero lattice point, and $\lambda_1(L) < r$. Letting $r$ decrease to the bound gives the first inequality, since $\lambda_1$ is a minimum. For the second, the ball of radius $1$ contains the cube $[-1/\sqrt n, 1/\sqrt n]^n$, so $V_n \ge (2/\sqrt n)^n$ and $2 / V_n^{1/n} \le \sqrt n$. $\square$

**Example P6.10.44 (the plane).** For $n = 2$ the first bound reads $\lambda_1(L) \le 2 \sqrt{\det L / \pi} \approx 1.128 \sqrt{\det L}$. For the hexagonal lattice of Section 10.1 the determinant is $\sqrt3/2$, the bound is $1.0501$ and $\lambda_1 = 1$. For the lattice of residues with basis $(101, 0), (-12, 1)$ the bound is $2 \sqrt{101/\pi} \approx 11.34$ and $\lambda_1 = \sqrt{89} \approx 9.43$.

**Example P6.10.45 (dimension three).** For $L = \{s \in \mathbb{Z}^3 : s_1 + 12 s_2 + 144 s_3 \equiv 0 \pmod{101}\}$ the determinant is $101$, so $\lambda_1 \le 2 (101 \cdot 3 / (4\pi))^{1/3} \approx 5.78$, and $\lambda_1^2 \le 33.4$. The actual value is $\lambda_1^2 = 14$.

In the plane an algorithm turns a basis into a good one, and the good basis shows a shortest vector without a search. A good basis has two vectors that are as short and as nearly orthogonal as an integer change of basis allows, and two inequalities say this exactly.

**Definition P6.10.46 (reduced basis in the plane).** A basis $(b_1, b_2)$ of a lattice in $\mathbb{R}^2$ is reduced if $|b_1| \le |b_2|$ and $2 |b_1 \cdot b_2| \le |b_1|^2$.

**Example P6.10.47 (a reduced basis).** For the lattice of residues of the first example, $(5, 8), (-7, 9)$ has $|b_1|^2 = 89 \le 130 = |b_2|^2$ and $b_1 \cdot b_2 = -35 + 72 = 37$, so $2 \cdot 37 = 74 \le 89$.

**Example P6.10.48 (a basis that is not reduced).** The basis $(101, 0), (-12, 1)$ has $|b_1| = 101 > \sqrt{145} = |b_2|$, so the first condition fails. Exchanged, $(-12, 1), (101, 0)$ has the dot product $-1212$ and $2 \cdot 1212 = 2424 > 145 = |b_1|^2$, so the second condition fails.

**Algorithm P6.10.49 (Lagrange and Gauss).** The input is a basis $b_1, b_2$ of a lattice of integer vectors in the plane, and the output is a reduced basis of the same lattice.

Node: none · Lean: not yet stated

```text
gauss(b1, b2):
    if |b1|^2 > |b2|^2: swap b1, b2
    loop:
        k := nearest integer to (b1 . b2) / (b1 . b1)      # floor(x + 1/2)
        b2 := b2 - k b1
        if |b2|^2 >= |b1|^2: return (b1, b2)
        swap b1, b2
```

The step $b_2 \leftarrow b_2 - k b_1$ makes the projection of $b_2$ on $b_1$ as small as an integer multiple allows, which is Euclid's remainder step with the nearest integer in place of the floor. The swap restores the order of the lengths.

**Example P6.10.50 (the run for $m = 101$ and $a = 12$).** Start with $b_1 = (101, 0)$ and $b_2 = (-12, 1)$. The first test exchanges them: $b_1 = (-12, 1)$ and $b_2 = (101, 0)$. Then $b_1 \cdot b_2 = -1212$ and $|b_1|^2 = 145$, so $-1212/145 \approx -8.36$ and $k = -8$, $b_2 = (101, 0) + 8 (-12, 1) = (5, 8)$ with $|b_2|^2 = 89 < 145$, and the vectors are exchanged: $b_1 = (5, 8)$ and $b_2 = (-12, 1)$. Now $b_1 \cdot b_2 = -52$ and $|b_1|^2 = 89$, so $-52/89 \approx -0.58$ and $k = -1$, $b_2 = (-12, 1) + (5, 8) = (-7, 9)$ with $|b_2|^2 = 130 \ge 89$, and the algorithm returns $(5, 8), (-7, 9)$. The quotient $8$ of the first step is the quotient of Euclid's algorithm in $101 = 8 \cdot 12 + 5$.

**Example P6.10.51 (a longer run, $m = 256$ and $a = 101$).** Start with $(256, 0)$ and $(-101, 1)$ of squared lengths $65536$ and $10202$, and exchange. The quotient of the dot product $-25856$ by $10202$ is $-2.53$, so $k = -3$ and $b_2 = (256, 0) + 3 (-101, 1) = (-47, 3)$ of squared length $2218$, and the vectors are exchanged. Then $b_1 = (-47, 3)$, $b_2 = (-101, 1)$: the dot product is $4750$, the quotient is $2.14$, $k = 2$ and $b_2 = (-101, 1) - 2 (-47, 3) = (-7, -5)$ of squared length $74$, and the vectors are exchanged again. Then $b_1 = (-7, -5)$ and $b_2 = (-47, 3)$: the dot product is $314$, the quotient is $4.24$, $k = 4$, $b_2 = (-47, 3) - 4 (-7, -5) = (-19, 23)$ of squared length $890 \ge 74$, and the algorithm returns $(-7, -5), (-19, 23)$. The loop ran three times and exchanged the vectors twice, after the first exchange before the loop, and the shortest vector has squared length $74$.

**Theorem P6.10.52 (Lagrange and Gauss).** The algorithm stops and returns a reduced basis of the lattice. For a reduced basis $(b_1, b_2)$ of $L$ the following hold. (a) $|b_1| = \lambda_1(L)$. (b) Every vector of $L$ that is not a multiple of $b_1$ has length at least $|b_2|$, so $|b_2|$ is the shortest length of a vector independent of $b_1$. (c) $|b_1|^2 \le \frac{2}{\sqrt3} \det L$, and equality is possible.

Node: none · Lean: not yet stated

*Proof.* The idea for termination is that every exchange makes $|b_1|^2$ a smaller positive integer, and the idea for (a) and (b) is to write the squared length of $x b_1 + y b_2$ as a quadratic form and bound it with the two inequalities of a reduced basis.

Termination. The operations on the basis are exchanges and the addition of an integer multiple of one vector to the other, so the lattice does not change. All the vectors have integer coordinates, so $|b_1|^2$ is a positive integer. Each pass of the loop either returns or, since $|b_2|^2 < |b_1|^2$ after the subtraction, exchanges the vectors, so that the new $|b_1|^2$ is smaller than the old. A decreasing sequence of positive integers is finite.

The result is reduced. After the subtraction $|b_1 \cdot b_2| \le |b_1|^2 / 2$, since $k$ is the nearest integer to $(b_1 \cdot b_2)/|b_1|^2$ and the difference between the two is at most $\frac12$ in absolute value, and the dot product of the new $b_2$ with $b_1$ is $b_1 \cdot b_2 - k |b_1|^2$. The algorithm returns when $|b_2|^2 \ge |b_1|^2$. So the output is reduced.

Parts (a) and (b). Write $A = |b_1|^2$, $2B = 2 \, b_1 \cdot b_2$ and $C = |b_2|^2$, so $A \le C$ and $|2B| \le A$. For integers $x, y$ the squared length is $Q(x, y) = A x^2 + 2B xy + C y^2$. If $y = 0$ then $Q = A x^2$, which is at least $A$ for $x \ne 0$. Let $y \ne 0$. Since $2 B x y \ge -A |x| |y|$, $Q \ge A (x^2 - |x||y|) + C y^2$. If $|x| \ge |y|$, then $x^2 - |x||y| \ge 0$ and $Q \ge C y^2 \ge C$. If $|x| < |y|$ then $|y| \ge 1$, and $x^2 - |x||y| = -|x|(|y| - |x|) \ge -y^2/4$, since the product of the two numbers $|x|$ and $|y| - |x|$ of sum $|y|$ is at most $y^2/4$. So $Q \ge C y^2 - A y^2 / 4 \ge \frac34 C y^2$. For $|y| \ge 2$ this is at least $3C$. For $|y| = 1$ the condition $|x| < |y|$ forces $x = 0$ and $Q = C$. So $Q(x, y) \ge C$ whenever $y \ne 0$, and $Q(x, y) \ge A$ whenever $(x, y) \ne 0$. Since $A \le C$, the shortest nonzero vector has squared length $A$ and is $b_1$, which is (a). Every vector with $y \ne 0$, that is, every vector that is not a multiple of $b_1$, has squared length at least $C$, which is (b).

Part (c). By the theorem of Gram-Schmidt, $(\det L)^2 = |b_1|^2 |b_2^*|^2$, and $|b_2^*|^2 = |b_2|^2 - (b_1 \cdot b_2)^2 / |b_1|^2 \ge |b_2|^2 - |b_1|^2/4 \ge \frac34 |b_1|^2$. So $(\det L)^2 \ge \frac34 |b_1|^4$, and $|b_1|^2 \le \frac{2}{\sqrt3} \det L$. For the hexagonal lattice, the basis $(1, 0), (\frac12, \frac{\sqrt3}2)$ is reduced, with $|b_1|^2 = 1$ and $\det L = \sqrt3/2$, so $\frac2{\sqrt3} \det L = 1$. $\square$

**Example P6.10.53 (the constant of part (c)).** For $m = 101$ and $a = 12$ the reduced basis has $|b_1|^2 = 89$, and $\frac{2}{\sqrt3} \cdot 101 \approx 116.6$. For the run with $m = 256$ the squared length $74$ is below $\frac2{\sqrt3} \cdot 256 \approx 295.6$. The hexagonal lattice shows that the constant $\frac2{\sqrt3} \approx 1.155$ cannot be lowered, and it is smaller than the constant $\frac4\pi \approx 1.273$ that Minkowski's corollary gives for $\lambda_1^2 / \det L$ in the plane.

**Example P6.10.54 (a reduced basis found at once).** For the lattice $\{(s_1, s_2) : s_1 + 2 s_2 \equiv 0 \pmod{101}\}$ the basis $(101, 0), (-2, 1)$ goes through the algorithm in one pass: the first test exchanges the vectors, then $-202/5 = -40.4$ has the nearest integer $k = -40$ and $b_2 = (101, 0) + 40 (-2, 1) = (21, 40)$, with $|b_2|^2 = 2041 \ge 5$, and the output is $(-2, 1), (21, 40)$. The shortest vector $(-2, 1)$ was the second input vector, and its length $\sqrt5$ shows that the multiplier $2$ puts the points of the generator on lines about $1/\sqrt5 \approx 0.45$ apart, in the sense that Section 10.3 makes precise.

Euclid's algorithm and the algorithm above are close relatives. A vector $(s_1, s_2)$ of the lattice $\{s_1 + a s_2 \equiv 0 \pmod m\}$ has $s_1 = m k - a s_2$ for an integer $k$, so $|s_1| = m \, |s_2 a/m - k|$, and a short vector is a fraction $k/s_2$ that approximates $a/m$ well. The next lemma makes this precise and uses Section 4.2.

**Lemma P6.10.55 (convergents give vectors).** Let $p_i / q_i$ be the convergents of the fraction $a/m$ in the sense of Section 4.2. Then $(m p_i - a q_i, q_i)$ lies in $\{(s_1, s_2) \in \mathbb{Z}^2 : s_1 + a s_2 \equiv 0 \pmod m\}$, and $|m p_i - a q_i| = m \, |q_i (a/m) - p_i|$.

Node: none · Lean: not yet stated

*Proof.* The first coordinate plus $a$ times the second is $m p_i - a q_i + a q_i = m p_i$, a multiple of $m$. The second claim is the identity $m p_i - a q_i = -m (q_i (a/m) - p_i)$. $\square$

**Example P6.10.56 (the vectors of the convergents of $12/101$).** The convergents of $12/101 = [0; 8, 2, 2, 2]$ are $0/1$, $1/8$, $2/17$, $5/42$ and $12/101$, and the lemma gives the vectors $(0 - 12, 1) = (-12, 1)$, $(101 - 96, 8) = (5, 8)$, $(202 - 204, 17) = (-2, 17)$, $(505 - 504, 42) = (1, 42)$ and $(1212 - 1212, 101) = (0, 101)$.

**Example P6.10.57 (the shortest is a convergent vector).** Among the vectors $(-12, 1)$, $(5, 8)$, $(-2, 17)$, $(1, 42)$, $(0, 101)$ the squared lengths are $145$, $89$, $293$, $1765$ and $10201$, so the shortest is $(5, 8)$, which the algorithm found. The same happens much more widely: for every modulus $m$ with $3 \le m \le 299$ and every $a$ with $2 \le a < m$ and $\gcd(a, m) = 1$, a shortest nonzero vector of the lattice is one of the vectors of the convergents of $a/m$. The lemma alone does not prove this, since it only says that the convergents give vectors of the lattice, so the search of Section 10.3 remains the certificate in each case.

In three or more dimensions the reduction is no longer a single loop that ends at a shortest vector. The algorithm of Lenstra, Lenstra and Lovász (LLL) keeps a basis in which the vectors are nearly orthogonal in a precise sense, it runs in polynomial time, and its first vector is within a fixed factor of the shortest.

**Definition P6.10.58 (LLL-reduced basis).** A basis $b_1, \dots, b_n$ is LLL-reduced if $|\mu_{ij}| \le \frac12$ for all $j < i$ and $|b_i^*|^2 \ge (\frac34 - \mu_{i,i-1}^2) |b_{i-1}^*|^2$ for $i = 2, \dots, n$.

**Example P6.10.59 (the plane).** For $n = 2$ the first condition says $|b_1 \cdot b_2| \le \frac12 |b_1|^2$, and the second says $|b_2^*|^2 + \mu_{21}^2 |b_1|^2 = |b_2|^2 \ge \frac34 |b_1|^2$, so a reduced basis of the plane is LLL-reduced.

**Example P6.10.60 (dimension three).** The basis $(-3, -1, -2), (-2, 5, 1), (1, 1, -5)$ has the squared lengths $14$, $30$ and $27$, the Gram-Schmidt squared lengths $14$, $\frac{419}{14}$ and $\frac{10201}{419}$, and the coefficients $\mu_{21} = -\frac1{14}$, $\mu_{31} = \frac37$ and $\mu_{32} = -\frac{22}{419}$. All are at most $\frac12$ in absolute value, and $\frac{419}{14} \ge (\frac34 - \frac1{196}) \cdot 14$ and $\frac{10201}{419} \ge (\frac34 - (\frac{22}{419})^2) \cdot \frac{419}{14}$, which is $24.35 \ge 0.7472 \cdot 29.93 \approx 22.36$. So the basis is LLL-reduced.

**Algorithm P6.10.61 (LLL).** The input is a basis $b_1, \dots, b_n$ of a lattice of integer vectors. If the algorithm stops, its output is an LLL-reduced basis of the same lattice. That it does stop is a theorem stated below without proof.

Node: none · Lean: not yet stated

```text
lll(b_1, ..., b_n):
    k := 2
    while k <= n:
        for j := k-1 downto 1:
            b_k := b_k - round(mu_{kj}) b_j      # mu from the current basis
        if |b*_k|^2 >= (3/4 - mu_{k,k-1}^2) |b*_{k-1}|^2:
            k := k + 1
        else:
            swap b_k and b_{k-1}
            k := max(k - 1, 2)
```

The two halves of the claim are of different kinds. When the loop ends, $k = n + 1$, and every $b_i$ has passed both tests, so the output is LLL-reduced; the steps are exchanges and additions of integer multiples of one vector to another, so the lattice does not change. Termination is harder. Lenstra, Lenstra and Lovász proved that the loop stops after a number of exchanges bounded by a polynomial in $n$ and in the logarithm of the longest input vector. This chapter states that theorem without proving it. It needs the theorem only to know that the computation of Section 10.3 always finishes, and each run in its examples is carried to the end, so that no number of the chapter rests on it. The proof, which `GaGe13` Chapter 16 gives in full, tracks the product $\prod_{i} \prod_{j \le i} |b_j^*|^2$ of the Gram-Schmidt lengths, a positive integer for an integer basis that each exchange multiplies by less than $\frac34$. The quality of the output needs no such theorem: it follows from the definition alone and is proved now.

**Theorem P6.10.62 (the first vector of an LLL-reduced basis).** If $b_1, \dots, b_n$ is LLL-reduced, then $|b_1|^2 \le 2^{n-1} \lambda_1(L)^2$.

Node: none · Lean: not yet stated

*Proof.* The idea is that the second condition makes the Gram-Schmidt lengths decrease by a factor of at most $2$ at each step, so the last one is not much shorter than $|b_1|$, and the last one is a lower bound for $\lambda_1$ by the lemma on lower bounds. Since $\mu_{i,i-1}^2 \le \frac14$, the second condition gives $|b_i^*|^2 \ge (\frac34 - \frac14) |b_{i-1}^*|^2 = \frac12 |b_{i-1}^*|^2$. By induction $|b_j^*|^2 \ge 2^{-(j-1)} |b_1^*|^2 \ge 2^{-(n-1)} |b_1|^2$ for $1 \le j \le n$. By the lemma on lower bounds, $\lambda_1(L)^2 \ge \min_j |b_j^*|^2 \ge 2^{-(n-1)} |b_1|^2$. $\square$

**Example P6.10.63 (a run in three dimensions, $m = 101$ and $a = 12$).** The lattice of integer vectors $(s_1, s_2, s_3)$ with $s_1 + 12 s_2 + 144 s_3 \equiv 0 \pmod{101}$ has the basis $(101, 0, 0), (-12, 1, 0), (-43, 0, 1)$, since $144 = 101 + 43$. The algorithm performs $6$ exchanges and returns $(-3, -1, -2), (-2, 5, 1), (1, 1, -5)$, the basis of the example of dimension three above. The shortest vector is the first one, as the next example shows.

**Example P6.10.64 (a certificate that the first vector is shortest).** Let $v = c_1 b_1 + c_2 b_2 + c_3 b_3$ be a vector with $|v|^2 \le 14$ for this basis. By the proof of the corollary on finitely many short vectors, $|c_3| \le \sqrt{14 / (10201/419)} = \sqrt{0.575} < 1$, so $c_3 = 0$. Then $|c_2| \le \sqrt{14 / (419/14)} = \sqrt{0.468} < 1$, so $c_2 = 0$, and $|c_1| \le \sqrt{14/14} = 1$. The only vectors of squared length at most $14$ are $\pm b_1$. So $\lambda_1^2 = 14$, which is the value that the table of Section 10.3 gives for $m = 101$, $a = 12$ and $t = 3$.

### Examples

The factor $2^{n-1}$ of the theorem is far from what happens for the lattices of Section 10.3. Take the lattice $\{s \in \mathbb{Z}^t : s_1 + a s_2 + \cdots + a^{t-1} s_t \equiv 0 \pmod m\}$ with $\gcd(a, m) = 1$, and run the algorithm above on its basis of the vector $(m, 0, \dots, 0)$ and, for $j = 1, \dots, t - 1$, the vector with $-(a^j \bmod m)$ in the first place, $1$ in place $j + 1$ and $0$ elsewhere. Consider three families of cases: $m = 101$ with $a = 2, \dots, 100$ and $t = 2, \dots, 5$; $m = 256$ with the odd $a$ from $3$ to $255$ and $t = 2, 3, 4$; and $m = 256$ with the $18$ odd multiples of $7$ below $256$ and $t = 5$. In all $795$ of them the first vector of the output has a squared length at most $\frac{13}7 \approx 1.86$ times the true minimum, found by a search over all short vectors, and in $712$ of them the two are equal. The theorem allows the factors $2$, $4$, $8$ and $16$ for $t = 2, 3, 4, 5$. The worst ratio, $\frac{13}7$, occurs for $m = 256$, $a = 57$ and $t = 4$, where the first vector has squared length $26$ and the minimum is $14$.

### Exercises

Exercises 1 and 2 are hand computations with Gram-Schmidt and the algorithm of Gauss. Exercise 3 shows that the lower bound of the Gram-Schmidt lengths can be far from the truth. Exercise 4 connects the shortest vector to the best approximations of Chapter 4, and Exercise 5 derives the theorem of Dirichlet on approximations from Minkowski's theorem. Exercises 6 and 7 extend the proofs: the dependence of the LLL bound on the constant, and a product bound for a lattice and its dual. Exercise 8 compares Minkowski's bound with the hexagonal lattice.

1. [10] Compute the Gram-Schmidt vectors of $(1, 1, 0), (1, 0, 1), (0, 1, 1)$ and check that the product of their lengths is the absolute value of the determinant.
2. [M15] Run the algorithm of Lagrange and Gauss on $(89, 0), (-34, 1)$. Give $\nu_2^2$ for $m = 89$ and $a = 34$, and show that $34^2 \equiv -1 \pmod{89}$.
3. [M20] For the basis $(5, 0), (2, 1)$ of Section 10.2, apply the lower bound of the Gram-Schmidt lengths and compare it with $\lambda_1$. Find the lattice points of squared length at most $5$ by the method of the corollary on finitely many short vectors.
4. [M22] Let $a = 12$, $m = 101$. List the vectors $(m p_i - a q_i, q_i)$ for the convergents $p_i / q_i$ of $12/101$ and find the shortest. Use Theorem P6.4.42 to show that no integer pair $(s, k)$ with $1 \le s < q_{i+1}$ has $|a s - m k| < |a q_i - m p_i|$.
5. [M25] Use the compact form of Minkowski's theorem on a lattice of determinant $1$ to prove: for each real $\alpha$ and each integer $N \ge 2$ there are integers $p, q$ with $1 \le q \le N$ and $|q \alpha - p| \le 1/N$. Find all such $q$ for $\alpha = \sqrt2$ and $N = 12$.
6. [M22] For a number $\delta$ with $\frac14 < \delta \le 1$ define the LLL conditions with $\delta$ in place of $\frac34$. Prove that $|b_1|^2 \le (4 / (4 \delta - 1))^{n-1} \lambda_1(L)^2$ for such a basis. What constant does $\delta = 1$ give?
7. [M20] Use the corollary on a short vector, for $L$ and for $L^*$, to prove $\lambda_1(L) \lambda_1(L^*) \le n$. Check it for $L = \mathbb{Z}^2$ and for the hexagonal lattice with the basis $(1, 0), (\frac12, \frac{\sqrt3}2)$.
8. [M10] Show that the open ball of radius $1$ in $\mathbb{R}^2$ contains no point of the lattice with the basis $(1, 0), (\frac12, \frac{\sqrt3}2)$ other than the origin, and compare its area with $2^2 \det L$.

### Lean

Mathlib has `InnerProductSpace.gramSchmidt` for a family of vectors of an inner product space, with the theorem `InnerProductSpace.gramSchmidt_orthogonal`, which is the orthogonality in the theorem on Gram-Schmidt vectors. It has Minkowski's theorem for a symmetric convex set in a space with a Haar measure as `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`, which is the strict form of the theorem here. The compact form, the reduction in the plane and the algorithm of Lenstra, Lenstra and Lovász are not stated in Mathlib. The algorithms of this section work on integer vectors in a finite computation, and a Lean proof of them would be a statement about lists of integer vectors, not about measure.

### Notes and history

The reduction in the plane is due to Lagrange, in his work on binary quadratic forms of 1773, and Gauss gave it in the form used here in his Disquisitiones Arithmeticae of 1801. Minkowski proved the convex body theorem in the 1890s and built the geometry of numbers on it. The argument with the box is due to Blichfeldt, who gave it in 1914. The algorithm of Lenstra, Lenstra and Lovász appeared in 1982 and was first used to factor polynomials over the integers. `GaGe13` Chapter 16 treats the number of exchanges, and TAOCP Section 3.3.4 uses the plane algorithm and its generalizations for the spectral test. Here the lower bound by the Gram-Schmidt lengths is proved before the bound by Minkowski, so that the reduced basis can be used as a certificate.
