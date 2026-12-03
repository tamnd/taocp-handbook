---
title: The spectral test
follows: "3.3.4"
sources: [GaGe13, Knu97b]
reads_with: [GaGe13:16]
requires: [P1, P6.1, P6.4, P6.5, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The spectral test

### Statement

A linear congruential generator is the sequence $x_{n+1} = (a x_n + c) \bmod m$. Its consecutive pairs $(x_n, x_{n+1})$ cannot fill the square: there are at most $m$ of them in a grid of $m^2$ cells. The question is how they are spread, and the answer is that they lie on a lattice. Take $m = 17$, $a = 5$, $c = 0$ and $x_0 = 1$. The pairs are $(1, 5), (5, 8), (8, 6), (6, 13), (13, 14), (14, 2), (2, 10), (10, 16), \dots$, and each satisfies $2x + 3y \equiv 0 \pmod{17}$, because $2 + 15 = 17$ and $2 \cdot 5 + 3 \cdot 8 = 34$. So the sixteen points lie on the lines $2x + 3y = 17k$ for $k = 1, 2, 3, 4$. The same holds in every dimension, and the proof is a congruence.

For $t \ge 2$ let $L_t$ be the lattice of Section 10.1: the integer vectors $(x_1, \dots, x_t)$ with $x_j \equiv a^{j-1} x_1 \pmod m$ for $j = 2, \dots, t$. Its basis is $v_1 = (1, a, \dots, a^{t-1})$ and $v_j = m e_j$ for $j \ge 2$, and $\det L_t = m^{t-1}$. A sequence with $c \ne 0$ is a shifted copy of this lattice, with the shift $w = (w_1, \dots, w_t)$, $w_1 = 0$ and $w_j = c (1 + a + \cdots + a^{j-2})$ for $j \ge 2$.

**Theorem P6.10.65 (the lattice structure of a congruential sequence).** Let $x_{n+1} \equiv a x_n + c \pmod m$ for all $n$, and let $p_n = (x_n, x_{n+1}, \dots, x_{n+t-1})$. Then $p_n - w \in L_t$ for each $n$. If further $0 \le x_n < m$ for all $n$ and the numbers $x_0, \dots, x_{m-1}$ are all different, so that the sequence has the period $m$, then the points $p_0, \dots, p_{m-1}$ are exactly the $m$ points of the set $(w + L_t) \cap \{0, \dots, m-1\}^t$.

Node: none · Lean: not yet stated

*Proof.* The idea is that each coordinate of $p_n$ is determined modulo $m$ by the first, and the lattice $L_t$ is the set of integer vectors with this property. Induction on $j$ gives $x_{n+j-1} \equiv a^{j-1} x_n + c (1 + a + \cdots + a^{j-2}) \pmod m$: this holds for $j = 1$, and if it holds for $j$ then $x_{n+j} \equiv a x_{n+j-1} + c \equiv a^j x_n + c (a + \cdots + a^{j-1}) + c$, which is the formula for $j + 1$. So the $j$-th coordinate of $p_n - w$ is $x_{n+j-1} - w_j \equiv a^{j-1} x_n = a^{j-1} (p_n - w)_1 \pmod m$, since $w_1 = 0$. Hence $p_n - w \in L_t$.

For the second claim let $S = (w + L_t) \cap \{0, \dots, m-1\}^t$. A point of $S$ is determined by its first coordinate $y \in \{0, \dots, m-1\}$, since the $j$-th coordinate is the residue of $w_j + a^{j-1} y$ modulo $m$. Each first coordinate occurs, so $|S| = m$. The points $p_0, \dots, p_{m-1}$ lie in $w + L_t$ by the first claim and have their coordinates in $\{0, \dots, m-1\}$, so they lie in $S$, and their first coordinates $x_0, \dots, x_{m-1}$ are all different, so they are $m$ different points of $S$. Hence they are all of $S$. $\square$

**Example P6.10.66 (the sixteen points for $m = 17$).** For $m = 17$, $a = 5$ and $c = 0$ the sequence $1, 5, 8, 6, 13, \dots$ is $x_n = 5^n \bmod 17$. Since $5^8 \equiv -1 \pmod{17}$, the residue $5$ has order $16$, so it generates the cyclic group $\mathbb{F}_{17}^\times$ of Theorem P6.7.26, and the sequence has period $16$ and omits only the residue $0$, so the second claim does not apply as stated. The first claim does: $w = 0$ and the sixteen pairs are the nonzero points of $L_2 \cap \{0, \dots, 16\}^2$, whose basis is $(1, 5), (0, 17)$. Among the $17$ points of this set the sequence uses all but $(0, 0)$.

**Example P6.10.67 (a full period, $m = 256$, $a = 101$ and $c = 1$).** Here $a \equiv 1 \pmod 4$ and $c$ is odd, and the numbers $x_0, \dots, x_{255}$ are all different. The theory of the period in Chapter 9 explains why, and listing the $256$ terms from $x_0 = 0$ shows it directly. The shift is $w = (0, 1, 102)$ for $t = 3$, because $w_3 = c (1 + a) = 102$. The second claim says that the $256$ triples $(x_n, x_{n+1}, x_{n+2})$ are exactly the $256$ vectors of $(w + L_3) \cap \{0, \dots, 255\}^3$. For example $x_0 = 0$ gives $(0, 1, 102)$, which is $w$ itself.

The points of a lattice lie on parallel lines in many ways, and the question is which family is the sparsest. The lattice $L_t$ has the dual $L_t^*$ of Section 10.1, and its multiple by $m$ is an integer lattice that contains the answer.

**Definition P6.10.68 (the lattice of the spectral test).** For a modulus $m$ and a multiplier $a$ prime to $m$ let $M_t = \{s \in \mathbb{Z}^t : s_1 + a s_2 + \cdots + a^{t-1} s_t \equiv 0 \pmod m\}$.

**Example P6.10.69 ($t = 2$, $m = 17$, $a = 5$).** The pairs $(s_1, s_2)$ with $s_1 + 5 s_2 \equiv 0 \pmod{17}$ include $(2, 3)$, since $2 + 15 = 17$, and $(-3, 4)$, since $-3 + 20 = 17$, and $(-5, 1)$ and $(17, 0)$. The basis $(17, 0), (-5, 1)$ has the determinant $17$.

**Example P6.10.70 ($t = 3$, $m = 101$, $a = 12$).** The vector $(-3, -1, -2)$ lies in $M_3$, since $-3 - 12 - 288 = -303 = -3 \cdot 101$, and so does $(101, 0, 0)$ and $(-12, 1, 0)$.

**Lemma P6.10.71 (the dual of $L_t$).** The set $M_t$ has the basis $u_1 = (m, 0, \dots, 0)$ and $u_j = (-a^{j-1}, 0, \dots, 0, 1, 0, \dots, 0)$ with the $1$ in place $j$, for $j = 2, \dots, t$. So $\det M_t = m$, and $M_t = m L_t^*$.

Node: none · Lean: not yet stated

*Proof.* Each $u_j$ lies in $M_t$: $-a^{j-1} + a^{j-1} = 0$ for $j \ge 2$, and $m \equiv 0$. For $s \in M_t$ the vector $s - \sum_{j \ge 2} s_j u_j$ has the zero entries in the places $2, \dots, t$ and the first entry $s_1 + \sum_{j \ge 2} s_j a^{j-1}$, which is a multiple of $m$ by the definition of $M_t$. So $s$ is an integer combination of $u_1, \dots, u_t$. The matrix of the $u_j$ is triangular with the diagonal $m, 1, \dots, 1$, so the vectors are independent and $\det M_t = m$.

For the dual, use the basis of $L_t$ of Section 10.1. Let $y \in L_t^*$. Then $y \cdot (m e_j) = m y_j \in \mathbb{Z}$, so $s = m y$ has integer entries, and $y \cdot v_1 = (s \cdot v_1)/m \in \mathbb{Z}$, so $s \in M_t$. Conversely let $s \in M_t$ and $y = s/m$. Each $x \in L_t$ is $x_1 v_1 + \sum_{j \ge 2} l_j m e_j$ with integers $l_j$, so $y \cdot x = x_1 (s \cdot v_1)/m + \sum_j l_j s_j \in \mathbb{Z}$. Hence $y \in L_t^*$. $\square$

**Example P6.10.72 (the dual basis for $t = 2$).** For $m = 101$ and $a = 12$ the lemma gives the basis $(101, 0), (-12, 1)$ of $M_2$, which is the basis that Section 10.1 got by inverting the matrix of $L_2$ and multiplying by $101$.

**Example P6.10.73 (a check of the determinant).** $\det L_t = m^{t-1}$ and $\det (m L_t^*) = m^t / \det L_t = m^t / m^{t-1} = m$, since multiplying a lattice in $\mathbb{R}^t$ by $m$ multiplies its determinant by $m^t$. This agrees with the determinant of $M_t$ from the basis.

Now the geometry. A single vector $y$ of the dual lattice cuts the lattice into slices, and the slices are the hyperplanes of a family.

**Theorem P6.10.74 (the distance between hyperplanes).** Let $\Lambda \subset \mathbb{R}^t$ be a lattice, let $w \in \mathbb{R}^t$, and let $y \in \Lambda^*$ be nonzero. For $c \in \mathbb{R}$ let $H_c = \{x \in \mathbb{R}^t : y \cdot x = c\}$. Then:

(a) every point of $w + \Lambda$ lies in one of the hyperplanes $H_c$ with $c \in y \cdot w + \mathbb{Z}$;

(b) the distance between $H_c$ and $H_{c+1}$ is $1/|y|$;

(c) if $y$ is not a multiple $\ell z$ of a vector $z \in \Lambda^*$ by an integer $\ell$ with $|\ell| \ge 2$, then each hyperplane $H_c$ with $c \in y \cdot w + \mathbb{Z}$ contains a point of $w + \Lambda$;

(d) conversely, if $u$ is a unit vector, $d > 0$, and every point of $w + \Lambda$ lies in one of the hyperplanes $\{x : u \cdot x = c_0 + k d\}$ with $k \in \mathbb{Z}$, then $u / d \in \Lambda^*$.

Node: none · Lean: not yet stated

*Proof.* The idea for (a) is that the dot product with $y$ takes integer values on the differences of lattice points, and for (c) and (d) that the values of $y \cdot x$ on the lattice form a subgroup of $\mathbb{Z}$.

(a) For $x \in \Lambda$, $y \cdot (w + x) = y \cdot w + y \cdot x$ and $y \cdot x \in \mathbb{Z}$ by the definition of the dual.

(b) The point $q = c \, y / |y|^2$ lies on $H_c$ and $q + y/|y|^2$ lies on $H_{c+1}$ and the distance between the points is $1/|y|$. No two points $p \in H_c$ and $q' \in H_{c+1}$ are closer, since $1 = y \cdot (q' - p) \le |y| |q' - p|$, so the distance between the two planes is exactly $1/|y|$.

(c) The set $\{y \cdot x : x \in \Lambda\}$ is a subgroup of $\mathbb{Z}$, so it is $g \mathbb{Z}$ for an integer $g \ge 1$, nonzero because $y \ne 0$ and $\Lambda$ spans $\mathbb{R}^t$. If $g \ge 2$, then $(y/g) \cdot x \in \mathbb{Z}$ for all $x \in \Lambda$, so $z = y/g \in \Lambda^*$ and $y = g z$ against the hypothesis. So $g = 1$, there is $x_1 \in \Lambda$ with $y \cdot x_1 = 1$, and $y \cdot (w + k x_1) = y \cdot w + k$ takes every value of $y \cdot w + \mathbb{Z}$.

(d) Let $x \in \Lambda$. Both $w$ and $w + x$ lie in the family, so $u \cdot w = c_0 + k_0 d$ and $u \cdot (w + x) = c_0 + k d$ for integers $k_0$ and $k$. Subtracting, $u \cdot x = (k - k_0) d$, so $(u/d) \cdot x \in \mathbb{Z}$ for every $x \in \Lambda$. $\square$

**Example P6.10.75 (the lines of the sixteen points).** Let $\Lambda = L_2$ for $m = 17$ and $a = 5$, and take the dual vector $\frac1{17} (2, 3)$, which lies in $\Lambda^*$ by the lemma. Its hyperplanes $H_c$ are the lines $2x + 3y = 17c$, and by (b) their distance is $17/\sqrt{13} \approx 4.71$. All sixteen points lie on the lines with $c = 1, 2, 3, 4$, and the numbers of points on them are $3, 5, 5, 3$.

**Example P6.10.76 (another family).** The vector $\frac1{17} (-3, 4)$ also lies in the dual, and it gives the lines $-3x + 4y = 17c$ at the distance $17/5 = 3.4$. The sixteen points occupy six of them, $c = -2, \dots, 3$, with the numbers $1, 3, 4, 4, 3, 1$ of points. The first family has fewer lines and a larger distance between them, so it is the worse family for the generator.

The quantity that controls the worst family is the length of the shortest vector. Let $\Lambda = \frac1m L_t$, the lattice of the points scaled to the unit cube. Its dual is $m L_t^* = M_t$, by the lemma. By the theorem a vector $s \in M_t$ gives the family of the hyperplanes $s \cdot x = c$ in the unit cube, at the distance $1/|s|$. The largest distance is the reciprocal of the shortest vector.

**Definition P6.10.77 (the figure $\nu_t$ and the merit $\mu_t$).** The number $\nu_t$ is the length of the shortest nonzero vector of $M_t$, so $\nu_t^2 = \min\{s_1^2 + \cdots + s_t^2 : s \in \mathbb{Z}^t \setminus \{0\}, \, s_1 + a s_2 + \cdots + a^{t-1} s_t \equiv 0 \pmod m\}$. The merit is $\mu_t = V_t \nu_t^t / m$, where $V_t = \pi^{t/2} / \Gamma(t/2 + 1)$ is the volume of the unit ball in $\mathbb{R}^t$.

The merit compares the shortest vector with the one that a random lattice of the same determinant would have. The lattice $M_t$ has one point per volume $m$, so the ball of radius $\nu_t$, which contains no nonzero point of $M_t$, would contain about $V_t \nu_t^t / m = \mu_t$ points if the lattice were spread evenly. A merit near $1$ is average, and a merit much below $1$ means that the hyperplanes are farther apart than the density of points allows for.

**Example P6.10.78 (the values for $m = 101$ and $a = 12$).** The squared lengths $\nu_t^2$ for $t = 2, \dots, 6$ are $89, 14, 3, 3, 3$, with the merits $\mu_t = 2.768, 2.172, 0.440, 0.812, 1.381$. For $t = 4$ the vector $(1, -1, 0, 1)$ is in $M_4$, since $1 - 12 + 12^3 = 1 - 12 + 1728 = 1717 = 17 \cdot 101$. That gives $\nu_4^2 \le 3$, and padding it with zeros gives $\nu_t^2 \le 3$ for every larger $t$.

**Example P6.10.79 (the merit of a bad multiplier).** For $a = 2$ and $m = 101$ the vector $(2, -1) \in M_2$ gives $\nu_2^2 = 5$, since $2 - 2 = 0$ and $5$ is the smallest possible value above $2$, and $\mu_2 = \pi \cdot 5 / 101 = 0.156$. The pairs $(x_n, x_{n+1})$ lie on the lines $2x - y = c$, at the distance $1/\sqrt5 \approx 0.447$ in the unit square. The values $\nu_t^2 = 5$ for $t = 2, \dots, 6$ and $\mu_t = 0.156, 0.464, 1.221, 2.913, 6.396$ tell the same story from a different angle: the vector $(2, -1, 0, \dots)$ persists, and the merits grow only because the unit ball grows in volume.

The reciprocal $1/\nu_t$ is then the number to estimate for a given generator. One point needs care before the theorem. The $m$ points in the cube are finitely many, and a family of hyperplanes that only has to contain them can be degenerate: for $a = 1$ and $c = 0$ the pairs $(x, x)/m$ all lie on the single line $x_1 = x_2$, so the lines $x_1 - x_2 = kd$ contain them for every spacing $d$. The points of a generator are read modulo $1$, as points of the torus, so the right object is the set $G = \frac1m (w + L_t)$ of the $m$ points together with all their translates by integer vectors, and the theorem speaks of families that contain all of $G$.

**Theorem P6.10.80 (the spectral test).** Let $\gcd(a, m) = 1$ and $t \ge 2$, let the $m$ points $p_n / m$ be all the points of $\frac1m (w + L_t) \cap [0,1)^t$, as in the theorem on the lattice structure, and let $G = \frac1m (w + L_t)$. Then $G$ is the set of the points $p_n / m + z$ with $0 \le n < m$ and $z \in \mathbb{Z}^t$. Each nonzero $s \in M_t$ gives a family of parallel hyperplanes $s \cdot x = k + s \cdot w / m$, $k \in \mathbb{Z}$, with the spacing $1/|s|$, that contains all of $G$. Every family of equally spaced parallel hyperplanes that contains all of $G$ arises this way, so its spacing is at most $1/\nu_t$. The spacing $1/\nu_t$ is attained by a family each of whose hyperplanes meets $G$.

Node: none · Lean: not yet stated

*Proof.* The idea is to apply the theorem on the distance to the lattice $\Lambda = \frac1m L_t$, whose dual is $M_t$. First the description of $G$. The lattice $L_t$ contains $m \mathbb{Z}^t$, so each $p_n/m + z$ lies in $G$. Conversely, for $x \in w + L_t$ let $x'$ be the vector of the residues of its coordinates modulo $m$. Then $x - x' \in m \mathbb{Z}^t \subseteq L_t$, so $x' \in (w + L_t) \cap \{0, \dots, m-1\}^t$, and $x'$ is one of the points $p_n$. Hence $x/m = p_n/m + (x - x')/m$ with $(x - x')/m \in \mathbb{Z}^t$.

Next $G = \frac wm + \Lambda$, and $\Lambda^* = m L_t^* = M_t$, since $(c\Lambda)^* = \frac1c \Lambda^*$ for $c \ne 0$, which is immediate from the definition, and since $m L_t^* = M_t$ by the lemma on the dual of $L_t$. By parts (a) and (b) of the theorem on the distance, each nonzero $s \in M_t$ gives a family that contains $G$, with the spacing $1/|s|$. By part (d), a family with unit normal $u$ and spacing $d$ that contains all of $G$ has $u/d \in M_t$, and the family is the family of $s = u/d$, so $d = 1/|s| \le 1/\nu_t$. Finally a shortest nonzero vector $s_0$ of $M_t$ is not $\ell z$ with $z \in M_t$ and $|\ell| \ge 2$, since then $z \ne 0$ and $|z| < |s_0|$. By part (c) each hyperplane of its family meets $G$. $\square$

**Example P6.10.81 (the two numbers for $m = 17$ and $a = 5$).** Here $\nu_2^2 = 13$, from $(2, 3)$, so the largest distance between the lines in the unit square is $1/\sqrt{13} \approx 0.277$, which in the grid $\{0, \dots, 16\}^2$ is $17/\sqrt{13} \approx 4.71$, the distance of the first example above. For $t = 3$ the shortest vector is $(-1, 0, -2)$ with $\nu_3^2 = 5$, since $-1 - 50 = -51 = -3 \cdot 17$, and so the planes in the unit cube are at most $1/\sqrt5 \approx 0.447$ apart.

**Example P6.10.82 (the full period, $m = 256$, $a = 101$).** The squared lengths $\nu_t^2$ for $t = 2, \dots, 6$ are $74, 18, 6, 6, 6$. The shortest vector for $t = 2$ is $(-7, -5)$, since $-7 - 505 = -512 = -2 \cdot 256$. The $256$ pairs $(x_n, x_{n+1})$ of the full period, with $c = 1$, all have $7x + 5y \equiv 5 \pmod{256}$, the value at the first pair $(0, 1)$, so they lie on the lines $7x + 5y = 5 + 256k$. Twelve of these lines meet the square, for $k = 0, \dots, 11$, and they carry $1, 7, 15, 22, 30, 36, 37, 36, 29, 21, 15, 7$ points. The lines are $256/\sqrt{74} \approx 29.8$ apart in the grid.

Three simple facts keep the numbers $\nu_t$ in perspective.

**Theorem P6.10.83 (properties of $\nu_t$).** Let $m \ge 2$ and $\gcd(a, m) = 1$. Then:

(a) $\nu_{t+1} \le \nu_t$ for $t \ge 2$;

(b) $\nu_t^2$ is an integer and $\nu_t^2 \ge 2$;

(c) $\nu_t \le 2 (m / V_t)^{1/t}$, so $\mu_t \le 2^t$, and $\nu_t^2 \le t \, m^{2/t}$;

(d) for $t = 2$, $\nu_2^2 \le \frac2{\sqrt3} m$.

Node: none · Lean: not yet stated

*Proof.* (a) If $s \in M_t$ is a nonzero vector then $(s_1, \dots, s_t, 0) \in M_{t+1}$ has the same length, because the condition has the same terms with a coefficient $0$ for $a^t$. So the minimum over $M_{t+1}$ is at most that over $M_t$.

(b) The squared length is the sum of the squares of integers. Suppose $\nu_t^2 = 1$. Then the shortest vector is $\pm e_j$, and the condition says $\pm a^{j-1} \equiv 0 \pmod m$, which is impossible for $m \ge 2$ and $\gcd(a, m) = 1$. So $\nu_t^2 \ge 2$.

(c) The lattice $M_t$ has the determinant $m$, so the corollary on a short vector gives $\nu_t \le 2 (m/V_t)^{1/t}$ and $\nu_t \le \sqrt t \, m^{1/t}$. Raising the first inequality to the power $t$ gives $V_t \nu_t^t \le 2^t m$, that is $\mu_t \le 2^t$. Squaring the second inequality gives $\nu_t^2 \le t \, m^{2/t}$.

(d) The plane case of the theorem of Lagrange and Gauss, part (c), for the lattice $M_2$ of determinant $m$. $\square$

**Example P6.10.84 (the bounds in numbers).** For $m = 101$ the bound (c) on $\nu_t^2$ is $4 (101 / V_t)^{2/t}$, which is $128.6, 33.4, 18.1, 13.0, 10.8$ for $t = 2, \dots, 6$. The multiplier $39$, with $\nu_t^2 = 74, 21, 4, 4, 4$, stays well below each bound. For $t = 6$ no multiplier at all can have $\nu_6^2 > 10.8$, and $\nu_6^2$ is an integer, so $\nu_6^2 \le 10$: for $m = 101$ every multiplier has a family of hyperplanes in six dimensions with the spacing at least $1/\sqrt{10} \approx 0.316$.

**Example P6.10.85 (a large modulus).** For $m = 2^{31} - 1$ and $t = 6$ the bound $\nu_6^2 \le 6 m^{1/3} = 7740.95$ gives $\nu_6^2 \le 7740$, so $\nu_6 \le 87.98$. Every generator with that modulus has a family of hyperplanes in six dimensions at the distance at least $1/87.98 \approx 0.01137$. The question for the spectral test is how close to this ceiling the multiplier is.

The last piece is the computation of $\nu_t$. The reduction of Section 10.2 gives a short vector, and a search over the integer combinations of a reduced basis finds the shortest. The search rests on a formula that rewrites the length of $\sum c_i b_i$ in the orthogonal coordinates of Gram-Schmidt.

**Lemma P6.10.86 (the length in orthogonal coordinates).** Let $b_1, \dots, b_n$ be a basis with the Gram-Schmidt data $b_k^*$ and $\mu_{ik}$. For $v = \sum_i c_i b_i$ put $\gamma_k = c_k + \sum_{i > k} c_i \mu_{ik}$. Then $v = \sum_k \gamma_k b_k^*$ and $|v|^2 = \sum_k \gamma_k^2 |b_k^*|^2$.

Node: none · Lean: not yet stated

*Proof.* Substitute $b_i = b_i^* + \sum_{k<i} \mu_{ik} b_k^*$ into $v = \sum_i c_i b_i$ and collect the coefficient of $b_k^*$: it is $c_k + \sum_{i>k} c_i \mu_{ik}$. The vectors $b_k^*$ are pairwise orthogonal, so the squared length is the sum of $\gamma_k^2 |b_k^*|^2$. $\square$

**Example P6.10.87 (the lengths in orthogonal coordinates).** For the basis $(-3, -1, -2), (-2, 5, 1), (1, 1, -5)$ of $M_3$ for $m = 101$, $a = 12$, the data of Section 10.2 are $|b_k^*|^2 = 14, 419/14, 10201/419$ and $\mu_{21} = -1/14$, $\mu_{31} = 3/7$, $\mu_{32} = -22/419$. The vector $v = b_1 + b_2 = (-5, 4, -1)$ has $\gamma_3 = 0$, $\gamma_2 = 1$ and $\gamma_1 = 1 + 1 \cdot (-1/14) = 13/14$, so $|v|^2 = (13/14)^2 \cdot 14 + 419/14 = 169/14 + 419/14 = 588/14 = 42$, and $25 + 16 + 1 = 42$.

**Example P6.10.88 (a different coefficient vector).** For $v = b_3$ the coefficients are $c = (0, 0, 1)$ and $\gamma_3 = 1$, $\gamma_2 = \mu_{32} = -22/419$, $\gamma_1 = \mu_{31} = 3/7$, and $|v|^2 = 10201/419 + (22/419)^2 \cdot 419/14 + (3/7)^2 \cdot 14$ equals $27$. Indeed $(22/419)^2 \cdot (419/14) = 484/(419 \cdot 14) = 0.0825$, $(9/49) \cdot 14 = 2.571$ and $24.346 + 0.0825 + 2.571 = 27.0$.

**Algorithm P6.10.89 (the spectral test).** The input is a modulus $m$, a multiplier $a$ prime to $m$ and a dimension $t \ge 2$. The output is $\nu_t^2$.

Node: none · Lean: not yet stated

```text
spectral(m, a, t):
    b := [u_1, ..., u_t]               # the basis of M_t of the lemma
    if t = 2: b := gauss(b)  else: b := lll(b)
    R := min over i of |b_i|^2         # a squared length that is attained
    compute b*_k, mu_{ik} for the new basis
    for k := t downto 1, choosing integers c_k in turn so that
            gamma_k = c_k + sum_{i>k} c_i mu_{ik} has gamma_k^2 |b*_k|^2 <= R
            minus the terms already chosen:
        when all c are chosen and c is not 0:
            R := min(R, |sum c_i b_i|^2)
    return R
```

The search is a depth first walk over the integer vectors $c$ in the order $c_t, c_{t-1}, \dots, c_1$. At each level the number $c_k$ must keep the partial sum $\sum_{j \ge k} \gamma_j^2 |b_j^*|^2$ at most $R$, so $c_k$ lies in an interval of length at most $2\sqrt R / |b_k^*|$. A reduced basis has the lengths $|b_k^*|$ not too small, so the intervals have few integers. The output is right for every basis: $R$ is always the squared length of a nonzero vector of $M_t$, and by the lemma every nonzero vector of squared length at most $R$ passes all the tests, so the search meets a shortest one. The reduction only makes the search short. That the call of `lll` returns is the theorem of Lenstra, Lenstra and Lovász that Section 10.2 states without proof; in the plane the algorithm of Lagrange and Gauss is used instead, and its termination is proved there.

**Example P6.10.90 (the run for $m = 101$, $a = 12$, $t = 3$).** The lemma gives $u_1 = (101, 0, 0)$, $u_2 = (-12, 1, 0)$ and $u_3 = (-144, 0, 1)$, and the algorithm of LLL turns this basis, after $6$ exchanges, into $(-3, -1, -2), (-2, 5, 1), (1, 1, -5)$. The first vector has the squared length $14$, so $R = 14$ at the start. The search over $c_3$ needs $c_3^2 \cdot 10201/419 \le 14$, so $c_3 = 0$, and then $c_2^2 \cdot 419/14 \le 14$ gives $c_2 = 0$, and $\gamma_1 = c_1$ with $c_1^2 \cdot 14 \le 14$ gives $c_1 = \pm 1$. No vector shorter than $b_1$ exists, so $\nu_3^2 = 14$.

**Example P6.10.91 (the run for $m = 17$, $a = 5$, $t = 3$).** The basis of $M_3$ reduces to $(-1, 2, 1), (-1, 0, -2), (3, 1, -1)$ with the squared lengths $6$, $5$ and $11$, so $R = 5$ at the start. The Gram-Schmidt squared lengths are $6$, $29/6$ and $289/29$, and $\mu_{21} = -1/6$. The search finds $c_3 = 0$, since $289/29 > 5$. Then $c_2 \in \{-1, 0, 1\}$ since $29/6 \le 5$. For $c_2 = 0$ the only nonzero choice $c_1 = \pm 1$ has the squared length $6 > 5$. For $c_2 = \pm 1$ the number $\gamma_1 = c_1 \mp \frac16$ must satisfy $6 \gamma_1^2 \le 5 - 29/6 = 1/6$, which allows only $c_1 = 0$ and gives the vectors $\pm b_2$ of squared length $5$. So $\nu_3^2 = 5$.

### Examples

The table collects $\nu_t^2$ and the merit $\mu_t = V_t \nu_t^t / m$ for five generators, for $t = 2, \dots, 6$, with the merits rounded to three places. Each value of $\nu_t^2$ is the minimum over all vectors of $M_t$ inside the box $|s_i| \le 20$, which contains every vector short enough to matter by the bounds of the theorem on the properties of $\nu_t$.

| $m$ | $a$ | $\nu_2^2, \dots, \nu_6^2$ | $\mu_2, \dots, \mu_6$ |
|---|---|---|---|
| 101 | 12 | 89, 14, 3, 3, 3 | 2.768, 2.172, 0.440, 0.812, 1.381 |
| 101 | 39 | 74, 21, 4, 4, 4 | 2.302, 3.991, 0.782, 1.668, 3.275 |
| 101 | 2 | 5, 5, 5, 5, 5 | 0.156, 0.464, 1.221, 2.913, 6.396 |
| 256 | 101 | 74, 18, 6, 6, 6 | 0.908, 1.250, 0.694, 1.813, 4.360 |
| 256 | 129 | 8, 2, 2, 2, 2 | 0.098, 0.046, 0.077, 0.116, 0.161 |

The multiplier $129 = 2^7 + 1$ is bad for $m = 256$. Here $129^2 \equiv 1 \pmod{256}$, so $(1, 0, -1)$ lies in $M_3$ and $\nu_t^2 = 2$ for $t \ge 3$, as in Exercise 10.3-3. For $t = 2$ the vector $(-2, 2)$ lies in $M_2$, since $-2 + 258 = 256$, and it has squared length $8$.

### Exercises

Exercise 1 and Exercise 2 are computations with small generators. Exercises 3 and 4 find symmetries of $\nu_t$ that save work in the search for a good multiplier. Exercise 5 counts the hyperplanes that meet the unit cube. Exercises 6 and 9 apply Minkowski's theorem to $M_t$, in the Euclidean norm and in the maximum norm. Exercise 7 certifies a value of $\nu_t$ by the search, and Exercise 8 handles a generator with $c \ne 0$ whose shift can be removed.

1. [10] Let $m = 19$ and $a = 14$. Find $\nu_2^2$ by the algorithm of Gauss, name the lines that carry the points $(x, 14 x \bmod 19)$ for $x = 1, \dots, 18$, and count the points on each line.
2. [M20] Show that $\nu_t^2 = 2$ for every $t \ge 2$ when $a = 1$ and when $a = m - 1$.
3. [M20] Let $a^k \equiv \pm 1 \pmod m$ for some $k \ge 1$. Show that $\nu_{k+1}^2 = 2$. Apply this to $m = 101$, $a = 10$, and compute $\nu_2^2$.
4. [M22] Let $\gcd(a, m) = 1$ and let $a'$ be the inverse of $a$ modulo $m$. Prove $\nu_t(a) = \nu_t(-a) = \nu_t(a')$ for each $t$. Check it for $m = 101$ with $a = 39$, and find all the multipliers that this identifies with $39$.
5. [M20] Let $s \in M_t$ be nonzero. Prove that the points of $\{0, \dots, m-1\}^t$ meet at most $|s_1| + \cdots + |s_t|$ hyperplanes $s \cdot x = km$ with $k \in \mathbb{Z}$. Test this for $m = 17$ and $s = (2, 3)$.
6. [M25] From the theorem of Minkowski prove that $\nu_t^2 \le t \, m^{2/t}$ and $\mu_t \le 2^t$, as in the properties of $\nu_t$, and then show that $\nu_5^2 \le 13$ for $m = 101$. A computation over all multipliers gives the true largest value, $7$.
7. [M25] The vectors $(-1, 2, 1), (-1, 0, -2), (3, 1, -1)$ form a basis of $M_3$ for $m = 17$ and $a = 5$. Run the search of the algorithm above on this basis and prove that $\nu_3^2 = 5$.
8. [M22] Let $m = 101$, $a = 12$ and $c = 5$. Find an integer $r$ such that $y_n = (x_n + r) \bmod 101$ satisfies $y_{n+1} \equiv 12 y_n$. Conclude that the points $p_n$ lie in the translate $L_t - r(1, \dots, 1)$ of $L_t$, and that $\nu_t$ is the same as for $c = 0$.
9. [M25] Prove that for all $m$ and $t$ there is a nonzero $s \in M_t$ with $\max_i |s_i| \le m^{1/t}$. Find such a vector for $m = 101$, $a = 12$ and $t = 3$.

### Lean

Mathlib has no statement of the lattice structure of a linear congruential sequence and no spectral test. The geometry that the proofs use is partly there: the covolume of a lattice is the determinant of a basis (`ZLattice.covolume_eq_det`), and Minkowski's theorem for convex symmetric sets is `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`, the strict form used here for the bound on $\nu_t$. The algorithm of the section is a computation on integer vectors, so a Lean version would be a function on lists with a proof that the search visits every vector of squared length at most $R$. That statement is not made in the project, and the numbers of the examples are certified in this text by the lemma on orthogonal coordinates and the corollary of Section 10.2, not by a Lean evaluation.

### Notes and history

The spectral test was introduced by Coveyou and MacPherson in 1967, who studied the sequence by Fourier analysis, and the name refers to the Fourier spectrum of the points. The lattice picture of the points was found by Marsaglia in 1968, who showed that the points of any multiplicative congruential generator lie on a small number of hyperplanes. The relation $\nu_t = $ the shortest vector of the dual lattice is the form of Section 3.3.4 of TAOCP, and the merit $\mu_t$ is a normalization of $\nu_t$ by the volume of a ball. `GaGe13` Chapter 16 treats the same lattices with reduction, and the algorithm of Fincke and Pohst of 1985 is the search of this section. Here the dual lattice is derived from the inverse transposed, and the families of hyperplanes are read from the dual lattice, which avoids the Fourier transform.
